"""Mode hybride : l'image est déposée par FTP sur un hébergement web, et seule
une courte trame radio (indicatif, taille, CRC32, lien public http/https) est
émise. Les stations qui reçoivent la trame téléchargent l'image et vérifient
qu'elle est identique (taille + CRC32) avant de l'afficher.

Aucun identifiant de serveur n'est transmis par radio.
"""
import base64
import ftplib
import io
import re
import ipaddress
import socket
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib

MAX_DOWNLOAD = 200 * 1024 * 1024          # réglable (Réglages → Mode hybride) ; 0 dans les réglages = sans limite
UNLIMITED = 1 << 40


def set_max_download(mb):
    """Taille maximale d'un fichier hybride reçu, en Mo (0 ou moins : sans limite)."""
    global MAX_DOWNLOAD
    MAX_DOWNLOAD = UNLIMITED if not mb or mb <= 0 else int(mb * 1024 * 1024)
USER_AGENT = "HFImage-F4GOP"


# ---------------------------------------------------------------- mot de passe
def protect(secret: str) -> str:
    """Chiffre le mot de passe pour le fichier de réglages (DPAPI sous Windows :
    seul ce compte Windows peut le relire)."""
    if not secret:
        return ""
    raw = secret.encode("utf-8")
    if sys.platform.startswith("win"):
        try:
            return "dpapi:" + base64.b64encode(_dpapi(raw, True)).decode()
        except Exception:
            pass
    return "b64:" + base64.b64encode(raw).decode()


def unprotect(stored: str) -> str:
    if not stored:
        return ""
    try:
        kind, _, data = stored.partition(":")
        raw = base64.b64decode(data)
        if kind == "dpapi":
            return _dpapi(raw, False).decode("utf-8")
        if kind == "b64":
            return raw.decode("utf-8")
    except Exception:
        return ""
    return stored


def _dpapi(data: bytes, encrypt: bool) -> bytes:
    import ctypes
    from ctypes import wintypes

    class BLOB(ctypes.Structure):
        _fields_ = [("cbData", wintypes.DWORD), ("pbData", ctypes.POINTER(ctypes.c_char))]

    buf = ctypes.create_string_buffer(data, len(data))
    src = BLOB(len(data), ctypes.cast(buf, ctypes.POINTER(ctypes.c_char)))
    dst = BLOB()
    crypt32, kernel32 = ctypes.windll.crypt32, ctypes.windll.kernel32
    fn = crypt32.CryptProtectData if encrypt else crypt32.CryptUnprotectData
    if not fn(ctypes.byref(src), None, None, None, None, 0, ctypes.byref(dst)):
        raise OSError("DPAPI")
    try:
        return ctypes.string_at(dst.pbData, dst.cbData)
    finally:
        kernel32.LocalFree(dst.pbData)


# ---------------------------------------------------------------- envoi
def remote_name(callsign: str, fmt: str, filename: str = "") -> str:
    """Nom sur le serveur : INDICATIF_date_heure.ext ; un fichier garde son nom d'origine
    (INDICATIF_date_heure_TEST.mp4) : le lien public s'ouvre directement dans un navigateur."""
    call = "".join(c for c in callsign.upper() if c.isalnum()) or "NOCALL"
    stamp = time.strftime('%Y%m%d_%H%M%S', time.gmtime())
    if filename:
        return f"{call}_{stamp}_{safe_name(filename)}"
    return f"{call}_{stamp}.{fmt}"


def safe_name(filename: str) -> str:
    """Nom de fichier sans risque pour un serveur web (lettres, chiffres, . _ -), extension gardée."""
    import os
    import unicodedata
    base = os.path.basename(filename or "").strip()
    base = unicodedata.normalize("NFKD", base).encode("ascii", "ignore").decode()   # été -> ete
    out = "".join(c if (c.isascii() and (c.isalnum() or c in "._-")) else "_" for c in base).strip("._")
    stem, ext = os.path.splitext(out)
    return (stem[:60] or "fichier") + ext[:10]


def name_from_url(url: str) -> str:
    """Fichier hybride reçu : nom d'origine repris dans le lien (sans INDICATIF_date_heure_)."""
    name = urllib.parse.unquote((url or "").split("?", 1)[0].rstrip("/").rsplit("/", 1)[-1])
    m = re.match(r"[A-Za-z0-9]+_\d{8}_\d{6}_(.+)$", name)
    return (m.group(1) if m else name) or "fichier.bin"


def public_url(base: str, name: str) -> str:
    return base.rstrip("/") + "/" + urllib.parse.quote(name)


UPLOAD_TIMEOUT = 60       # 2.47 (Keith Woodley) : 20 s coupaient l'envoi d'une image de 1 Mo sur une liaison lente
BLOCK = 64 * 1024         # 2.85 : blocs de 64 ko (8 ko avant : 8 fois plus d'appels, et d'enregistrements TLS)
TLS_CLOSE_WAIT = 5        # 2.85 : fin de transfert FTPS, attente maximale de la réponse du serveur


def _kb(n):
    return f"{n / 1024:.0f} ko" if n < 1024 * 1024 else f"{n / (1024 * 1024):.1f} Mo"


def _stor(ftp, cmd, fp, blocksize=BLOCK, callback=None):
    """storbinary de ftplib, sauf la fin de transfert FTPS : ftplib attend sans limite (jusqu'au
    délai de 60 s) que le serveur confirme la fermeture TLS du canal de données, ce que certains
    serveurs ne font jamais (envoi qui « traîne » à 100 %). Ici, 5 s au plus, puis on ferme."""
    if not hasattr(ftp, "transfercmd"):                 # objet de test (ou autre client) : son propre envoi
        return ftp.storbinary(cmd, fp, blocksize, callback)
    ftp.voidcmd("TYPE I")
    with ftp.transfercmd(cmd) as conn:
        while True:
            buf = fp.read(blocksize)
            if not buf:
                break
            conn.sendall(buf)
            if callback:
                callback(buf)
        if hasattr(conn, "unwrap"):                     # canal de données chiffré (FTPS)
            try:
                conn.settimeout(TLS_CLOSE_WAIT)
                conn.unwrap()
            except (OSError, ValueError):
                pass                                    # notre fermeture TLS est partie : on n'attend plus
    return ftp.voidresp()


def store(cfg, directory, name, data, progress=None, tries=2, log=None):
    """Dépose `data` sous `name` dans `directory`, avec un nouvel essai si la liaison coupe ou
    dépasse le délai. -> connexion FTP encore ouverte (pour le ménage), à fermer par l'appelant."""
    last = None
    for k in range(tries):
        t0 = time.monotonic()
        ftp = _take(cfg, directory) if k == 0 else None     # 2.89 : connexion ouverte d'avance
        ready = ftp is not None
        if ftp is None:
            ftp = _ftp_connect(cfg, timeout=UPLOAD_TIMEOUT)
        try:
            tc = time.monotonic()
            if not ready:
                _ftp_cd(ftp, directory)
            t1 = time.monotonic()
            sent, shown = [0], [-1]

            def cb(block):
                sent[0] += len(block)
                f = sent[0] / max(1, len(data))
                if progress and (int(f * 100) != shown[0]):  # 2.85 : au plus 100 mises à jour de la barre
                    shown[0] = int(f * 100)
                    progress(f)
            _stor(ftp, f"STOR {name}", io.BytesIO(data), callback=cb)
            if log:
                t2 = time.monotonic()
                rate = len(data) / max(0.001, t2 - t1)
                if ready:
                    log(f"Serveur : {_kb(len(data))} déposés en {t2 - t1:.1f} s ({_kb(rate)}/s), "
                        f"connexion ouverte d'avance (attente {t1 - t0:.1f} s).")
                else:
                    a, b = _times(ftp)
                    log(f"Serveur : {_kb(len(data))} déposés en {t2 - t1:.1f} s ({_kb(rate)}/s), "
                        f"connexion au serveur {t1 - t0:.1f} s (accueil {a:.1f} s, identification {b:.1f} s, "
                        f"dossier {t1 - tc:.1f} s).")
            return ftp
        except ftplib.error_perm as e:                 # refus du serveur : inutile de réessayer
            _close(ftp)
            raise RuntimeError(f"envoi FTP impossible : {e}") from e
        except (OSError, EOFError, ftplib.Error) as e:
            _close(ftp)
            last = e
            if k + 1 < tries and log:
                log(f"Serveur : envoi interrompu ({e}), nouvel essai…")
    raise RuntimeError(f"envoi FTP impossible : {last} (liaison Internet lente ou serveur occupé)")


def _close(ftp):
    try:
        ftp.quit()
    except Exception:
        try:
            ftp.close()
        except Exception:
            pass


def _ftp_connect(cfg, timeout=20):
    host, port = cfg["host"].strip(), int(cfg.get("port") or 21)
    if not host:
        raise RuntimeError("serveur FTP non renseigné (onglet Réglages)")
    if port == 22:
        # erreur fréquente : 22 est le port du SFTP (SSH), un autre protocole que le FTP
        raise RuntimeError("le port 22 est celui du SFTP (SSH), que HFImage et EasyPal n'utilisent pas : "
                           "mettez le port 21 (FTP)")
    try:
        t0 = time.monotonic()
        ftp = ftplib.FTP_TLS(timeout=timeout) if cfg.get("tls") else ftplib.FTP(timeout=timeout)
        ftp.connect(host, port)
        t1 = time.monotonic()
        ftp.login(cfg.get("user", ""), cfg.get("password", ""))
        if cfg.get("tls"):
            ftp.prot_p()
        # 2.90 : durées (accueil du serveur, identification) pour le journal
        ftp._hf_times = (t1 - t0, time.monotonic() - t1)
    except ftplib.error_perm as e:
        raise RuntimeError(f"connexion FTP refusée : {e} (identifiant / mot de passe ?)") from e
    except OSError as e:
        hint = "\n" + "Essayez sans « FTPS » (case décochée), comme dans EasyPal." if cfg.get("tls") else ""
        raise RuntimeError(f"serveur FTP injoignable ({host}:{port}) : {e}{hint}") from e
    return ftp


def _nlst(ftp):
    """Liste du dossier courant. 2.93 (F5PEY) : un nom de fichier accentué déposé par un autre
    programme (EasyPal…) arrive souvent en Latin-1 et non en UTF-8 (« 'utf-8' codec can't decode
    byte 0xe9 ») : la liste est lue en Latin-1, qui accepte tous les octets. Nos propres noms sont
    en ASCII, ils sont reconnus de la même façon."""
    old = getattr(ftp, "encoding", "utf-8")
    ftp.encoding = "latin-1"
    try:
        return ftp.nlst()
    finally:
        ftp.encoding = old


def _ftp_cd(ftp, directory):
    """Va dans le dossier distant, en le créant si besoin."""
    d = (directory or "").strip().strip("/")
    if not d:
        return
    for part in d.split("/"):
        try:
            ftp.cwd(part)
        except ftplib.error_perm:
            ftp.mkd(part)
            ftp.cwd(part)


# ---------------------------------------------------------------- connexion gardée prête
# 2.89 (F4GOP) : sur certains serveurs (ftp.qsl.net), ouvrir la session FTP prend ~9 s (connexion,
# identification, dossier) alors que l'image elle-même part en 1 s. La connexion est donc ouverte
# d'avance, en tâche de fond, dès que l'image hybride est prête, puis gardée ouverte quelques minutes
# après l'envoi (NOOP toutes les 30 s) : l'image suivante part tout de suite.
KEEP_WARM = 1800          # s : connexion inutilisée fermée au bout de 30 min (2.90 ; 10 min en 2.89)
NOOP_EVERY = 30
_pool = {}                # clé -> [ftp, dernier usage]
_busy = set()             # clés en cours d'ouverture ou de vérification
_cv = threading.Condition()
_keeper = [None]


def _pool_key(cfg, directory):
    return (cfg.get("host", "").strip().lower(), int(cfg.get("port") or 21), cfg.get("user", ""),
            cfg.get("password", ""), bool(cfg.get("tls")), (directory or "").strip().strip("/"))


def _times(ftp):
    return getattr(ftp, "_hf_times", (0.0, 0.0))


_warned = set()


def warm_up(cfg, directory, log=None):
    """Ouvre d'avance (en tâche de fond) la connexion FTP du prochain dépôt. Sans effet si elle
    est déjà ouverte ou en cours d'ouverture, ou si le serveur n'est pas réglé."""
    if not (cfg.get("host") or "").strip() or int(cfg.get("port") or 21) == 22:
        return None
    key = _pool_key(cfg, directory)
    with _cv:
        if key in _pool or key in _busy:
            return None
        _busy.add(key)

    def run():
        ftp = None
        try:
            t0 = time.monotonic()
            ftp = _ftp_connect(cfg, timeout=UPLOAD_TIMEOUT)
            t1 = time.monotonic()
            _ftp_cd(ftp, directory)
            _warned.discard(key)
            if log:
                a, b = _times(ftp)
                log(f"Serveur : connexion ouverte d'avance en {time.monotonic() - t0:.1f} s "
                    f"(accueil {a:.1f} s, identification {b:.1f} s, dossier {time.monotonic() - t1:.1f} s).")
        except Exception as e:
            if ftp is not None:
                _close(ftp)
            ftp = None
            if log and key not in _warned:                # une fois (réglages en cours de saisie…)
                _warned.add(key)
                log(f"Serveur : connexion d'avance impossible ({e}).")
        with _cv:
            _busy.discard(key)
            if ftp is not None:
                old = _pool.pop(key, None)
                _pool[key] = [ftp, time.monotonic()]
            else:
                old = None
            _cv.notify_all()
        if old:
            _close(old[0])
        if ftp is not None:
            _start_keeper()
    t = threading.Thread(target=run, daemon=True)
    t.start()
    return t


def _alive(ftp):
    """NOOP avec un délai court : une connexion coupée en silence (box, pare-feu) ne bloque pas."""
    sock = getattr(ftp, "sock", None)
    old = sock.gettimeout() if sock is not None else None
    try:
        if sock is not None:
            sock.settimeout(5)
        ftp.voidcmd("NOOP")
        return True
    except Exception:
        return False
    finally:
        try:
            if sock is not None:
                sock.settimeout(old)
        except Exception:
            pass


def _take(cfg, directory, wait=UPLOAD_TIMEOUT):
    """Connexion prête (déjà dans le dossier) ou None. Attend celle qui est en cours d'ouverture."""
    key = _pool_key(cfg, directory)
    end = time.monotonic() + wait
    with _cv:
        while key in _busy and time.monotonic() < end:
            _cv.wait(max(0.05, end - time.monotonic()))
        item = _pool.pop(key, None)
    if item is None:
        return None
    if _alive(item[0]):
        return item[0]
    _close(item[0])
    return None


def park(cfg, directory, ftp):
    """Après un dépôt : la connexion reste ouverte pour l'image suivante (sinon fermée)."""
    key = _pool_key(cfg, directory)
    with _cv:
        old = _pool.pop(key, None)
        _pool[key] = [ftp, time.monotonic()]
    if old and old[0] is not ftp:
        _close(old[0])
    _start_keeper()


def close_all():
    with _cv:
        items = list(_pool.values())
        _pool.clear()
    for ftp, _t in items:
        _close(ftp)


def _start_keeper():
    with _cv:
        if _keeper[0] is not None and _keeper[0].is_alive():
            return
        _keeper[0] = threading.Thread(target=_keep_loop, daemon=True)
        _keeper[0].start()


def _keep_loop():
    while True:
        time.sleep(NOOP_EVERY)
        with _cv:
            items = list(_pool.items())
            for key, _item in items:
                _pool.pop(key, None)
                _busy.add(key)
        for key, (ftp, last) in items:
            keep = time.monotonic() - last < KEEP_WARM and _alive(ftp)
            with _cv:
                _busy.discard(key)
                if keep and key not in _pool:
                    _pool[key] = [ftp, last]
                    ftp = None
                _cv.notify_all()
            if ftp is not None:
                _close(ftp)
        with _cv:
            if not _pool and not _busy:
                _keeper[0] = None
                return


def has_public_url(cfg):
    return cfg.get("url", "").strip().lower().startswith(("http://", "https://"))


def suggest_public_url(cfg):
    """Lien public probable d'après le serveur (qsl.net : https://www.qsl.net/<compte>/<dossier>), sinon None."""
    host = cfg.get("host", "").strip().lower()
    user = cfg.get("user", "").strip().lower()
    if user and (host == "qsl.net" or host.endswith(".qsl.net")):
        d = (cfg.get("dir") or "").strip().strip("/")
        return f"https://www.qsl.net/{user}/" + (d + "/" if d else "")
    return None


def test_ftp(cfg):
    """Dépôt FTP seul (sans lien public) : petit fichier déposé dans le dossier puis effacé."""
    name = f"hfimage_test_{int(time.time())}.txt"
    ftp = _ftp_connect(cfg)
    try:
        _ftp_cd(ftp, cfg.get("dir"))
        _stor(ftp, f"STOR {name}", io.BytesIO(b"HFImage test"))
        try:
            ftp.delete(name)
        except ftplib.all_errors:
            pass
    except ftplib.all_errors as e:
        raise RuntimeError(f"envoi FTP impossible : {e}") from e
    finally:
        try:
            ftp.quit()
        except Exception:
            ftp.close()


def prune(ftp, pattern, keep, order=None, log=None):
    """Efface du dossier courant nos anciennes images : ne garde que les `keep` plus récentes
    parmi les fichiers dont le nom suit `pattern` (expression régulière : seulement les fichiers
    déposés par HFImage avec notre indicatif ; les autres fichiers du site ne sont jamais touchés).
    order(nom) -> clé de tri (du plus ancien au plus récent ; par défaut le nom). keep <= 0 : rien."""
    if not keep or keep <= 0:
        return []
    try:
        names = _nlst(ftp)
    except ftplib.all_errors:
        return []
    rx = re.compile(pattern)
    mine = sorted({n.rsplit("/", 1)[-1] for n in names if rx.fullmatch(n.rsplit("/", 1)[-1])},
                  key=order or (lambda n: n))
    gone = []
    for n in mine[:-keep]:
        try:
            ftp.delete(n)
            gone.append(n)
        except ftplib.all_errors as e:
            if log:
                log(f"Serveur : ancienne image {n} non effacée ({e}).")
    if gone and log:
        log(f"Serveur : {len(gone)} ancienne(s) image(s) effacée(s) (gardées : {keep}).")
    return gone


def cleanup_async(cfg, directory, pattern, keep, order=None, log=None):
    """Ménage sur le serveur dans une connexion à part, en tâche de fond : il ne retarde jamais
    l'émission (la première fois, des centaines d'anciennes images peuvent être à effacer)."""
    if not keep or keep <= 0:
        return None
    import threading

    def run():
        try:
            ftp = _ftp_connect(cfg)
        except Exception as e:
            if log:
                log(f"Serveur : ménage des anciennes images impossible ({e}).")
            return
        try:
            _ftp_cd(ftp, directory)
            prune(ftp, pattern, keep, order=order, log=log)
        except Exception as e:
            if log:
                log(f"Serveur : ménage des anciennes images impossible ({e}).")
        finally:
            try:
                ftp.quit()
            except Exception:
                ftp.close()
    t = threading.Thread(target=run, daemon=True)
    t.start()
    return t


def mine_pattern(callsign: str) -> str:
    """Noms des images hybrides HFImage de cet indicatif (voir remote_name)."""
    call = "".join(c for c in callsign.upper() if c.isalnum()) or "NOCALL"
    return re.escape(call) + r"_\d{8}_\d{6}(?:_[A-Za-z0-9._-]+)?\.[A-Za-z0-9]{1,10}"


def upload(cfg, name: str, data: bytes, progress=None, keep=0, call=None, log=None) -> str:
    """Dépose `data` sous `name` et retourne le lien public. keep > 0 : ensuite, on ne garde
    sur le serveur que nos `keep` dernières images (indicatif `call`)."""
    if not cfg.get("url", "").strip().lower().startswith(("http://", "https://")):
        raise RuntimeError("lien public (http/https) non renseigné (onglet Réglages)")
    ftp = store(cfg, cfg.get("dir"), name, data, progress, log=log)
    try:
        if keep and call:
            prune(ftp, mine_pattern(call), keep, log=log)
    finally:
        park(cfg, cfg.get("dir"), ftp)                 # 2.89 : gardée ouverte pour l'image suivante
    return public_url(cfg["url"], name)


# ---------------------------------------------------------------- réception
class Refused(RuntimeError):
    """Téléchargement refusé d'office (inutile de réessayer)."""


def public_address(host: str, port: int) -> str:
    """Adresse d'un serveur annoncé par radio : refuse les adresses locales et privées.

    Une annonce reçue par radio ne doit pas pouvoir faire contacter par HFImage une
    machine du réseau de la maison (box, NAS, imprimante…) ni l'ordinateur lui-même.
    Renvoie la première adresse IP trouvée, à utiliser pour la connexion."""
    host = (host or "").strip().strip("[]")
    if not host:
        raise Refused("serveur non indiqué dans l'annonce")
    try:
        infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    except OSError as e:
        raise RuntimeError(f"serveur introuvable ({host}) : {e}") from e
    ips = []
    for info in infos:
        ip = info[4][0]
        a = ipaddress.ip_address(ip.split("%")[0])
        if a.version == 6 and a.ipv4_mapped:
            a = a.ipv4_mapped
        if not a.is_global:
            raise Refused(f"serveur {host} refusé : adresse locale ou privée ({a})")
        ips.append(ip)
    if not ips:
        raise RuntimeError(f"serveur introuvable ({host})")
    return ips[0]


def _check_public_url(url: str):
    u = urllib.parse.urlparse(url)
    public_address(u.hostname or "", u.port or (443 if u.scheme == "https" else 80))


class _PublicRedirect(urllib.request.HTTPRedirectHandler):
    """Suit les redirections, mais seulement vers des serveurs publics."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        _check_url(newurl)
        _check_public_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _check_url(url: str):
    u = urllib.parse.urlparse(url)
    if u.scheme not in ("http", "https") or not u.netloc:
        raise RuntimeError(f"lien refusé (seuls http et https sont acceptés) : {url!r}")


def download(url: str, size: int, crc: int, timeout=20, from_air=False) -> bytes:
    """Télécharge et vérifie (taille annoncée, CRC32). Lève RuntimeError sinon.
    from_air : lien reçu par radio -> serveurs locaux / privés refusés."""
    _check_url(url)
    if size <= 0 or size > MAX_DOWNLOAD:
        raise Refused(f"taille annoncée invalide ({size} octets)")
    if from_air:
        _check_public_url(url)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    import netssl
    ctx = netssl.context()
    handlers = [urllib.request.HTTPSHandler(context=ctx)]
    if from_air:
        handlers.append(_PublicRedirect())
    opener = urllib.request.build_opener(*handlers)
    try:
        with opener.open(req, timeout=timeout) as r:
            data = r.read(size + 1)
    except Refused:
        raise
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"téléchargement refusé : HTTP {e.code}") from e
    except (urllib.error.URLError, OSError) as e:
        raise RuntimeError(f"téléchargement impossible : {getattr(e, 'reason', e)}") from e
    if len(data) != size:
        head = data[:600].lower()
        if b"<html" in head or b"<!doctype" in head or b"<head" in head:
            raise RuntimeError("le serveur renvoie une page web (erreur 404 ?) au lieu de l'image : "
                               "fichier absent à ce lien")
        raise RuntimeError(f"taille reçue {len(data)} au lieu de {size} octets")
    if zlib.crc32(data) != crc:
        raise RuntimeError("CRC32 différent : ce n'est pas l'image annoncée")
    return data


def download_retry(url, size, crc, tries=4, wait=5.0, log=None):
    """Lien reçu par radio : plusieurs essais, serveurs locaux / privés refusés."""
    last = None
    for k in range(tries):
        try:
            return download(url, size, crc, from_air=True)
        except Refused:
            raise
        except RuntimeError as e:
            last = e
            if log:
                log(f"Hybride : essai {k + 1}/{tries} échoué ({e})")
            if k + 1 < tries:
                time.sleep(wait)
    raise last


def _candidates(cfg, name):
    """Liens possibles du fichier : le lien public réglé, puis ce lien + le dossier FTP
    (erreur fréquente : lien public vers la racine du site, dépôt dans un sous-dossier)."""
    base = cfg["url"].strip()
    out = [public_url(base, name)]
    d = (cfg.get("dir") or "").strip().strip("/")
    if d:
        parts = d.split("/")
        for k in range(len(parts)):              # base/dossier, base/sous/dossier, …
            sub = "/".join(parts[k:])
            if not base.rstrip("/").endswith("/" + sub):
                out.append(public_url(base.rstrip("/") + "/" + sub + "/", name))
    return list(dict.fromkeys(out))


def verify_public(cfg, name, data):
    """Vérifie que le fichier déposé est bien lisible par le lien public.
    Retourne (lien_fichier, lien_public_de_base) ; le second diffère du réglage
    quand le lien a dû être corrigé. Lève RuntimeError si introuvable."""
    errors = []
    for k in range(3):                           # quelques secondes de délai côté serveur
        for url in _candidates(cfg, name):
            try:
                download(url, len(data), zlib.crc32(data))
                return url, url[: url.rindex("/") + 1]
            except RuntimeError as e:
                errors.append(f"{url} : {e}")
        time.sleep(2)
    raise RuntimeError("le fichier est bien déposé par FTP, mais introuvable par le lien public. "
                       f"Vérifiez « Lien public » : il doit être l'adresse web du dossier "
                       f"« {cfg.get('dir') or '(racine)'} ». Essais :\n" + "\n".join(errors[-3:]))


def test_server(cfg, log=None):
    """Dépose un petit fichier, le relit par le lien public, puis l'efface.
    Retourne (lien_fichier, lien_public_correct)."""
    payload = f"HFImage test {time.time()}".encode()
    name = f"hfimage_test_{int(time.time())}.txt"
    upload(cfg, name, payload)
    try:
        return verify_public(cfg, name, payload)
    finally:
        try:
            ftp = _ftp_connect(cfg)
            _ftp_cd(ftp, cfg.get("dir"))
            ftp.delete(name)
            ftp.quit()
        except Exception:
            pass
