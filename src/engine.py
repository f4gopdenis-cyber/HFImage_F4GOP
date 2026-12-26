"""Moteur émission / réception, indépendant de l'interface (testable seul).

La réception démodule en parallèle DATAC1X, DATAC1, DATAC3 et DATAC4 : pas besoin de
savoir à l'avance dans quel mode la station émet. Le mode EasyPal (HamDRM, voir
hamdrm.py) est démodulé en même temps, à partir du son à 48 kHz.
"""
import io
import os
import re
import time
import wave
import zlib

import numpy as np
from PIL import Image

import audio
import easypal_hybrid
import hamdrm
import imgfmt
from modem import MODE_FPB, Modem
import qrmfilter
import hybrid
import protocol
from protocol import (T_ACK, T_HDR, T_NACK, T_QRV, Receiver, Sender, detect_format, hybrid_frame,
                      T_HYB0, flash_frame, flash_key, parse_control, parse_flash, parse_hybrid,
                      unpack_text)

RX_MODES = ("DATAC1X", "DATAC1", "DATAC3", "DATAC4", "DATAC0", "DATAC13")   # DATAC0 : BSR / ACK ;
# DATAC13 : annonce hybride éclair robuste (200 Hz, passe jusqu'à ~-7 dB)
DRM_MODE = "EasyPal"      # nom du mode HamDRM dans le programme (images d'EasyPal / QSSTV)


def safe_call(call, maxlen=16):
    """Indicatif reçu par radio -> morceau de nom de fichier sûr.

    L'indicatif vient de l'air : on ne garde que A-Z, 0-9 et « - » (« / » devient « - »).
    Ainsi « \\..\\..\\x » ou « C:x » ne peuvent pas faire sortir un fichier du dossier
    de réception. Renvoie "" si rien d'utilisable (alors pas de suffixe)."""
    s = str(call or "").upper().replace("/", "-")
    return re.sub(r"[^A-Z0-9-]", "", s)[:maxlen].strip("-")


def call_suffix(call):
    """« _F4GOP-P » pour un indicatif reçu, "" s'il est inconnu ou inutilisable."""
    if not call or call == "?":
        return ""
    s = safe_call(call)
    return "_" + s if s else ""


def inside(folder, path):
    """Vérifie que path reste dans folder (dernière barrière avant d'écrire un fichier reçu)."""
    root = os.path.realpath(folder)
    full = os.path.realpath(path)
    if os.path.commonpath([root, full]) != root:
        raise ValueError(f"chemin refusé (hors du dossier de réception) : {path!r}")
    return path


def png_colors(q):
    """« Qualité » PNG -> nombre de couleurs de la palette (q1 = 2 … q95 = 256)."""
    return max(2, min(256, int(round(2 ** (1 + 7 * (max(1, min(95, q)) - 1) / 94)))))


def quality_label(fmt, q):
    if fmt == "png":
        return f"PNG {png_colors(q)} couleurs"
    if fmt == "jp2":
        return f"JPEG 2000 q{q}"
    return f"{'JPG' if fmt == 'jpeg' else fmt.upper()} q{q}"


def _encode(img, fmt, q, speed):
    buf = io.BytesIO()
    if fmt == "png":
        # palette adaptée (dessins, schémas, captures d'écran, texte) ; une photo
        # passe mieux en avif
        pal = img.convert("RGB").quantize(colors=png_colors(q), method=Image.Quantize.MEDIANCUT,
                                          dither=Image.Dither.NONE)
        pal.save(buf, "PNG", optimize=True, compress_level=9)
    elif fmt == "avif":
        img.save(buf, "AVIF", quality=q, speed=speed)
    elif fmt == "jpeg":
        img.save(buf, "JPEG", quality=max(1, min(95, q)), optimize=True, progressive=True,
                 subsampling=2)
    elif fmt == "jp2":
        # JPEG 2000 (format habituel d'EasyPal) : « qualité » q1..q95 -> taux de
        # compression de ~240:1 à ~1:1, pour garder la recherche par qualité
        img.convert("RGB").save(buf, "JPEG2000", quality_mode="rates",
                                quality_layers=[2 ** (8 - max(1, min(95, q)) / 12)], irreversible=True,
                                mct=1)      # 3.02 : couleurs regroupées (luminance + couleur), comme EasyPal
    else:
        img.save(buf, fmt.upper(), quality=q, method=6 if speed <= 6 else 4)
    return buf.getvalue()


def resize_to(img: Image.Image, width) -> Image.Image:
    img = img.convert("RGB")
    if width not in (None, "orig", "originale") and img.width > int(width):
        w = int(width)
        img = img.resize((w, max(1, round(img.height * w / img.width))), Image.LANCZOS)
    return img


def compress(img: Image.Image, width, target_bytes: int, fmt="avif"):
    """Redimensionne puis cherche la meilleure qualité qui tient dans target_bytes.
    Recherche rapide (AVIF vitesse 8), puis encodage final plus soigné (vitesse 6,
    fichier plus petit à qualité égale) en remontant la qualité si la place le permet.
    Retourne (octets, qualité, (l, h))."""
    img = resize_to(img, width)
    if fmt == "jpeg" and img.width * img.height >= SAMPLE_MIN_PX:
        return _compress_jpeg_sampled(img, target_bytes)
    if fmt in ("avif", "webp") and img.width * img.height >= SAMPLE_MIN_PX_AVIF:
        return _compress_sampled_slow(img, target_bytes, fmt)
    lo, hi, q_fast = 1, 95, 0
    while lo <= hi:
        q = (lo + hi) // 2
        if len(_encode(img, fmt, q, 8)) <= target_bytes:
            q_fast, lo = q, q + 1
        else:
            hi = q - 1
    # encodage final plus soigné : recherche fine de la meilleure qualité qui tient
    best = None
    lo, hi = max(1, q_fast), min(95, q_fast + 12)
    while lo <= hi:
        q = (lo + hi) // 2
        d = _encode(img, fmt, q, 6)
        if len(d) <= target_bytes:
            best, lo = (d, q), q + 1
        else:
            hi = q - 1
    if best is None:
        best = (_encode(img, fmt, max(1, q_fast), 6), max(1, q_fast))
    return best[0], best[1], img.size


SAMPLE_MIN_PX = 1_500_000          # au-delà : qualité JPEG estimée sur un échantillon de la photo
SAMPLE_MIN_PX_AVIF = 2_500_000     # AVIF / WebP : encodage lent, échantillon dès 2,5 Mpx


def _sample(img, n=12, keep=3):
    """Mosaïque de morceaux pris un peu partout dans l'image (1 sur `keep` d'une grille n×n),
    en pleine résolution. -> (mosaïque, rapport de surface image / mosaïque)."""
    tw, th = max(16, img.width // n // 16 * 16), max(16, img.height // n // 16 * 16)
    tiles = [img.crop((i * tw, j * th, i * tw + tw, j * th + th))
             for j in range(n) for i in range(n) if (i + j * n) % keep == 0]
    cols = 8
    rows = -(-len(tiles) // cols)
    m = Image.new("RGB", (cols * tw, rows * th))
    for k, t in enumerate(tiles):
        m.paste(t, ((k % cols) * tw, (k // cols) * th))
    return m, (img.width * img.height) / (len(tiles) * tw * th)


def _compress_jpeg_sampled(img, target_bytes):
    """Grande photo en JPEG (mode hybride) : la qualité est cherchée sur un échantillon (rapide),
    puis confirmée sur la photo entière (2 encodages si l'estimation est juste ; sinon recherche
    sur la photo entière à partir de là). Même résultat que la recherche complète, bien plus vite."""
    m, ratio = _sample(img)
    lo, hi, q = 1, 95, 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if len(_encode(m, "jpeg", mid, 6)) * ratio <= target_bytes:
            q, lo = mid, mid + 1
        else:
            hi = mid - 1
    cache = {}

    def full(k):
        if k not in cache:
            cache[k] = _encode(img, "jpeg", k, 6)
        return cache[k]

    def search(lo, hi, best):
        while lo <= hi:
            mid = (lo + hi) // 2
            if len(full(mid)) <= target_bytes:
                best, lo = mid, mid + 1
            else:
                hi = mid - 1
        return best

    if len(full(q)) <= target_bytes:
        best = q
        if q < 95 and len(full(q + 1)) <= target_bytes:
            best = search(q + 2, 95, q + 1)
    else:
        best = search(1, q - 1, None)
        if best is None:
            best = 1
    return full(best), best, img.size


def _compress_sampled_slow(img, target_bytes, fmt):
    """Grande photo en AVIF / WebP (mode hybride) : chaque compression de la photo entière prend
    plusieurs secondes. La qualité est cherchée sur un petit échantillon (1/8 de la surface), puis
    la photo entière n'est compressée qu'une fois (ou quelques fois si elle dépasse)."""
    m, ratio = _sample(img, n=12, keep=8)
    lo, hi, q = 1, 95, 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if len(_encode(m, fmt, mid, 6)) * ratio <= target_bytes * 0.97:     # petite marge
            q, lo = mid, mid + 1
        else:
            hi = mid - 1
    d = _encode(img, fmt, q, 6)
    if len(d) <= target_bytes:
        return d, q, img.size
    lo, hi, best = 1, q - 1, None                       # dépasse : on redescend sur la photo entière
    while lo <= hi:
        mid = (lo + hi) // 2
        dd = _encode(img, fmt, mid, 6)
        if len(dd) <= target_bytes:
            best, lo = (dd, mid), mid + 1
        else:
            hi = mid - 1
    if best is None:
        best = (_encode(img, fmt, 1, 6), 1)
    return best[0], best[1], img.size


def bytes_for_quality(img: Image.Image, width, quality=45, fmt="avif") -> int:
    """Taille du fichier pour une qualité « correcte » à cette largeur."""
    return len(_encode(resize_to(img, width), fmt, quality, 6))


def make_preview(img: Image.Image, fmt="avif", target=900):
    """Aperçu rapide : petite image (~1 ko) émise avant l'image complète."""
    return compress(img, 160, target, fmt)


def max_bytes_for(mode: str, seconds: float, overhead: float) -> int:
    """Plus gros fichier qui tient dans `seconds` d'émission (redondance comprise)."""
    m = Modem(mode, MODE_FPB[mode])
    try:
        bursts = 0
        while m.duration_s(bursts + 1) <= seconds:
            bursts += 1
        n_data = bursts * m.fpb - 1                  # une trame d'identification en fin
        k = int(n_data / (1 + overhead))
        return max(0, k * (m.payload_bytes - 14))
    finally:
        m.close()


def compress_auto(img: Image.Image, target_bytes: int, fmt="avif",
                  widths=(1920, 1600, 1280, 1024, 800, 640, 480, 320, 240, 160, 120), min_quality=30):
    """Choisit la plus grande largeur qui garde une qualité correcte dans le budget.
    Retourne (octets, qualité, (l, h)) ; si rien ne tient, la plus petite version
    possible (à l'appelant de vérifier len(octets) <= target_bytes)."""
    fits, smallest = [], None
    widths = [w for w in widths if w <= img.width] or [img.width]
    for w in widths:
        # inutile d'essayer une grande largeur si même la qualité minimale ne tient pas
        if w >= 480 and len(_encode(resize_to(img, w), fmt, min_quality, 8)) > target_bytes * 1.15:
            continue
        r = compress(img, w, target_bytes, fmt)
        if len(r[0]) <= target_bytes:
            if r[1] >= min_quality:
                return r
            fits.append(r)
        if smallest is None or len(r[0]) < len(smallest[0]):
            smallest = r
    if fits:
        return max(fits, key=lambda r: r[1])
    return smallest


class Transmission:
    """Une image prête à émettre dans un mode donné, avec aperçu rapide optionnel
    (petite image émise d'abord : les stations la voient en quelques secondes)."""

    def __init__(self, data: bytes, fmt: str, callsign: str, mode: str, overhead: float,
                 preview: bytes = None):
        self.data, self.fmt, self.mode = data, fmt, mode
        self.modem = Modem(mode, MODE_FPB[mode])
        # l'ID dépend aussi du mode : la même image en deux modes = deux sessions
        self.image_id = zlib.crc32(data + mode.encode()) & 0xFFFF
        self.sender = Sender(data, fmt, callsign, self.modem.payload_bytes, self.image_id)
        self.overhead = overhead
        self.preview = preview
        self.psender = None
        if preview:
            pid = (self.image_id + 1) & 0xFFFF
            self.psender = Sender(preview, fmt, callsign, self.modem.payload_bytes, pid, preview=True)
        self.preview_sent = False

    def _hdr_repeat(self) -> bool:
        """Message texte : la trame d'identification (indicatif) part deux fois à la fin.
        Elle est seule à porter l'indicatif ; un message court passe souvent alors que
        cette unique trame est perdue (« indicatif à venir » qui ne vient jamais).
        Les anciennes versions ignorent simplement la deuxième."""
        return self.fmt == "hft" and MODE_FPB[self.mode] == 1

    def frames(self, extra=None):
        fpb = MODE_FPB[self.mode]
        out = []
        if extra is None:
            if self.psender is not None and not self.preview_sent:
                out += self.psender.frames(overhead=0.25, multiple=fpb)
                self.preview_sent = True
            out += self.sender.frames(overhead=self.overhead, multiple=fpb)
        else:
            out += self.sender.frames(extra=extra, multiple=fpb)
        if self._hdr_repeat():
            out.append(self.sender.hdr)
        return out

    def audio(self, extra=None) -> np.ndarray:
        """Échantillons 8 kHz int16 de toute l'émission (initiale ou complément)."""
        return self.modem.modulate(self.frames(extra))

    def audio_chunks(self, extra=None):
        """Même chose, rafale par rafale (pour les longues émissions : pas tout en mémoire)."""
        return self.modem.modulate_iter(self.frames(extra))

    def complement_size(self) -> int:
        """Nombre de symboles d'un complément : ~20 % de l'image, au moins une rafale."""
        n = max(self.modem.fpb - 1, int(np.ceil(self.sender.K * 0.2)))
        while (n + 1) % self.modem.fpb:
            n += 1
        return n

    def _bursts(self, K, overhead=None, extra=None):
        m = self.modem
        n = int(np.ceil(K * (1 + overhead))) if extra is None else extra
        while (n + 1) % m.fpb:
            n += 1
        return (n + 1) // m.fpb

    def estimate_s(self, extra=None) -> float:
        """Durée d'une émission (initiale avec aperçu, ou complément de `extra`
        symboles), calculée exactement sans consommer de symboles."""
        rep = 1 if self._hdr_repeat() else 0
        if extra is not None:
            return self.modem.duration_s(self._bursts(self.sender.K, extra=extra) + rep)
        b = self._bursts(self.sender.K, self.overhead) + rep
        if self.psender is not None and not self.preview_sent:
            b += self._bursts(self.psender.K, 0.25)
        return self.modem.duration_s(b)

    def preview_s(self) -> float:
        """Délai avant que l'aperçu soit reçu (0 sans aperçu)."""
        if self.psender is None:
            return 0.0
        return self.modem.duration_s(self._bursts(self.psender.K, 0.25))


class HybridTransmission:
    """Annonce hybride : la trame HYB est émise 3 fois en rafales indépendantes
    (DATAC3 ; DATAC1 si le lien est trop long) ; une seule copie suffit.
    flash=True : hybride éclair, une trame de 14 octets sans le lien (il passe par Internet) :
    3 copies en DATAC13 (200 Hz, très robuste : passe dans le bruit et le QRM), puis 2 copies
    en DATAC0 pour les versions de HFImage antérieures à la 0.93 (qui n'écoutent pas le DATAC13)."""

    COPIES = 3
    FLASH_PARTS = (("DATAC13", 3), ("DATAC0", 2))

    def __init__(self, data: bytes, fmt: str, callsign: str, url: str, flash=False):
        self.data, self.fmt, self.url, self.flash = data, fmt, url, flash
        self.image_id = zlib.crc32(data + url.encode()) & 0xFFFF
        self.key = flash_key(data)
        self.parts = []                   # [(modem, nombre de copies)]
        if flash:
            self.frame = flash_frame(self.image_id, data, fmt)
            for mode, n in self.FLASH_PARTS:
                m = Modem(mode, MODE_FPB[mode])
                if len(self.frame) > m.payload_bytes:
                    raise ValueError("trame éclair trop longue")
                self.parts.append((m, n))
        else:
            self.frame = hybrid_frame(self.image_id, callsign, data, fmt, url)
            for mode in ("DATAC3", "DATAC1"):
                m = Modem(mode, MODE_FPB[mode])
                if len(self.frame) <= m.payload_bytes:
                    self.parts.append((m, self.COPIES))
                    break
                m.close()
            else:
                raise ValueError("lien trop long pour une trame radio")
        self.modem = self.parts[0][0]
        self.mode = self.modem.mode
        self.COPIES = sum(n for _, n in self.parts)

    def frames(self):
        return [self.frame] * self.COPIES

    def modulate_iter(self, frames=None):
        """Rafales audio de l'annonce (DATAC13 puis DATAC0 en éclair), sans silence
        de fin / de début entre les deux modes."""
        last = len(self.parts) - 1
        for i, (m, n) in enumerate(self.parts):
            chunks = list(m.modulate_iter([self.frame] * n))
            yield from chunks[(1 if i else 0):(len(chunks) if i == last else -1)]

    def audio(self) -> np.ndarray:
        return np.concatenate(list(self.modulate_iter()))

    def estimate_s(self) -> float:
        skip = (len(self.parts) - 1) * (Modem.LEAD_S + Modem.TAIL_S)
        return sum(m.duration_s(n) for m, n in self.parts) - skip


class ControlTransmission:
    """Trame courte BSR (NACK) ou ACK en DATAC0, émise 2 fois (~1,7 s)."""

    def __init__(self, payload: bytes, copies=2):
        self.mode = "DATAC0"
        self.modem = Modem("DATAC0", 1)
        self._frames = [payload] * copies

    def frames(self):
        return list(self._frames)

    def estimate_s(self):
        return self.modem.duration_s(len(self._frames))


def _drm_bandlimit(x):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / 48000)
    X[(f > 3000) | (f < 250)] = 0
    return np.fft.irfft(X, len(x))


def drm_clip(sig48, crest_db=8.0):
    """Écrêtage doux du signal OFDM (crêtes rares) puis refiltrage dans la bande 250-3000 Hz.
    Sans lui, à réglage égal, EasyPal partait 5,6 dB plus faible que les modes DATAC
    (crête/efficace 13 dB contre 7,5). Mesuré au simulateur : l'image passe avec 4 à 5 dB de
    bruit en plus, QAM64 compris ; le signal reste un HamDRM normal (lu par EasyPal / QSSTV)."""
    x = np.asarray(sig48, np.float64)
    a = x[np.abs(x) > 1e-9]
    if len(a) == 0:
        return x
    lim = np.sqrt(np.mean(a ** 2)) * 10 ** (crest_db / 20)
    y = np.clip(x, -lim, lim)
    for _ in range(3):
        y = np.clip(_drm_bandlimit(y), -lim, lim)
    return _drm_bandlimit(y)


def drm_to_8k(sig48, peak=16000) -> np.ndarray:
    """Signal HamDRM 48 kHz (float) -> int16 8 kHz pour la chaîne d'émission habituelle
    (play_8k le remonte à 48 kHz). Le signal HamDRM (350 à 2 800 Hz) passe intact
    par le filtre 3,6 kHz. Écrêté (drm_clip), crête ramenée au niveau du modem codec2."""
    if sig48 is None or len(sig48) == 0:
        return None
    sig48 = drm_clip(sig48)
    ds = audio.Downsampler()
    y = ds.process(np.concatenate([np.asarray(sig48, np.float32), np.zeros(240, np.float32)])).astype(np.float64)
    m = float(np.abs(y).max()) or 1.0
    return (y * (peak / m)).astype(np.int16)


def drm_budget(seconds: float, params) -> int:
    """Plus gros fichier qui tient dans `seconds` d'émission en HamDRM."""
    lo, hi = 0, 400_000
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if hamdrm.estimate(mid, params) <= seconds:
            lo = mid
        else:
            hi = mid - 1
    return lo


class DrmTransmission:
    """Image émise en mode EasyPal (HamDRM), lisible par EasyPal et QSSTV.
    Pas de code fontaine ici : la réparation passe par BSR / FIX (comme EasyPal)."""

    mode = DRM_MODE
    overhead = 0.0
    preview = None
    psender = None
    preview_sent = True

    def __init__(self, data: bytes, fmt: str, callsign: str, params, name: str):
        self.data, self.fmt, self.params = data, fmt, params
        self.call = callsign
        # nom du fichier chez les autres stations (EasyPal l'affiche), sans extension
        self.name = "".join(c if c.isalnum() or c in "-_" else "_" for c in name)[:40] or "image"
        self.ext = imgfmt.ext_for(fmt)
        self.image_id = zlib.crc32(data + b"hamdrm") & 0xFFFF
        self.msg_text = ""
        self._est = hamdrm.estimate(len(data), params)

    def estimate_s(self, extra=None) -> float:
        return self._est

    def complement_size(self) -> int:
        return 0

    def audio8k(self, bsr: bytes = None):
        """Émission complète, ou réponse (FIX) à un BSR : seulement les segments demandés."""
        sig = hamdrm.tx_fix(bsr) if bsr else hamdrm.tx_file(self.data, self.name, self.ext, self.params)
        return drm_to_8k(sig)


def drm_bsr_audio8k(params):
    """Demande des segments manquants (BSR) de la dernière image EasyPal incomplète."""
    return drm_to_8k(hamdrm.tx_bsr(params))


# Le modem HamDRM a une seule réception (dans hamdrm.dll) : pendant le décodage
# d'un fichier WAV, la réception en direct lui laisse la place.
_drm_owner = [None]


def drm_claim(eng):
    if hamdrm.AVAILABLE:
        _drm_owner[0] = eng
        hamdrm.Receiver().reset()


def drm_release(eng):
    if _drm_owner[0] is eng:
        _drm_owner[0] = None
        if hamdrm.AVAILABLE:
            hamdrm.Receiver().reset()


def cw_audio(text: str, wpm=20, freq=1500.0, fs=8000, amp=12000) -> np.ndarray:
    """Identification en morse (int16 8 kHz), dans la bande du modem."""
    code = {"A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.", "G": "--.",
            "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..", "M": "--", "N": "-.",
            "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-", "U": "..-",
            "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--", "Z": "--..", "0": "-----",
            "1": ".----", "2": "..---", "3": "...--", "4": "....-", "5": ".....", "6": "-....",
            "7": "--...", "8": "---..", "9": "----.", "/": "-..-.", "?": "..--.."}
    dot = 1.2 / wpm
    n = int(dot * fs)
    t = np.arange(n * 3) / fs
    ramp = np.minimum(1, np.minimum(np.arange(n * 3), np.arange(n * 3)[::-1]) / (0.005 * fs))
    tone = (amp * np.sin(2 * np.pi * freq * t) * ramp).astype(np.int16)
    gap = np.zeros(n, np.int16)
    out = [np.zeros(int(0.3 * fs), np.int16)]
    for ch in text.upper():
        if ch == " ":
            out.append(np.zeros(n * 4, np.int16))
            continue
        for sym in code.get(ch, ""):
            out.append(tone[:n] if sym == "." else tone)
            out.append(gap)
        out.append(np.zeros(n * 2, np.int16))
    out.append(np.zeros(int(0.3 * fs), np.int16))
    return np.concatenate(out)


def tune_audio(seconds=10.0, freq=1500.0, fs=8000, amp=16000) -> np.ndarray:
    """Porteuse de réglage (Accord) : sinus pur à la crête du signal modem."""
    t = np.arange(int(seconds * fs)) / fs
    ramp = np.minimum(1, np.minimum(t, t[::-1]) / 0.02)
    return (amp * ramp * np.sin(2 * np.pi * freq * t)).astype(np.int16)


class RxEngine:
    """Reçoit des échantillons 8 kHz, rend les images complètes via callbacks.

    on_image(info, chemin, png, mode) : image complète (indicatif éventuellement
    encore inconnu, "?") ; on_ident(info, chemin, png) : l'indicatif vient d'arriver
    avec la trame d'identification de fin, les fichiers ont été renommés."""

    def __init__(self, callsign, outdir, on_image=None, on_status=None, on_ident=None,
                 on_hybrid=None, on_control=None):
        self.modems = {m: Modem(m, MODE_FPB[m]) for m in RX_MODES}
        # coupe-QRM devant chaque démodulateur (porteuses, CW, RTTY, signaux voisins)
        self.qrm = True
        self.filters = {m: qrmfilter.QrmFilter(m) for m in RX_MODES}
        self.rcv = Receiver(callsign)
        self.outdir = outdir
        self.on_image = on_image or (lambda *a: None)
        self.on_status = on_status or (lambda *a: None)
        self.on_ident = on_ident or (lambda *a: None)
        self.on_hybrid = on_hybrid or (lambda *a: None)
        self.hyb_seen = set()
        self.on_control = on_control or (lambda *a: None)
        # suivi par image : dernière trame, fin d'émission vue (HDR), mode
        self.activity = {}
        self.last = {"snr": None, "mode": None, "frames": 0}
        self.saved = {}      # id -> [chemin, png, base sans indicatif]
        # mode EasyPal (HamDRM) : démodulé en parallèle à partir du son à 48 kHz
        self.drm = hamdrm.Receiver() if hamdrm.AVAILABLE else None
        self.on_drm_bsr = lambda *a: None
        self.on_drm_hybrid = lambda *a: None      # annonce hybride EasyPal / QSSTV (« de_… »)
        self.drm_status = {}
        self.drm_t = 0.0             # dernière fois où un signal HamDRM était décodé
        self.drm_done_t = 0.0        # dernière image HamDRM complète
        self._drm_poll = 0.0
        self.drm_files = 0           # fichiers reçus en HamDRM (bilan du décodage WAV)
        self.drm_good = {}           # dernier état HamDRM décodé avec des paramètres valides
        self.drm_qrm = qrmfilter.DrmQrmFilter()    # 2.65 : coupe-porteuse devant le décodeur EasyPal
        self._drm_up = audio.Upsampler()
        os.makedirs(outdir, exist_ok=True)

    def process(self, samples8k: np.ndarray):
        for mode, modem in self.modems.items():
            x = self.filters[mode].process(samples8k) if self.qrm else samples8k
            for payload, snr in modem.demodulate(x):
                self.last.update(snr=snr, mode=mode, frames=self.last["frames"] + 1)
                iid = int.from_bytes(payload[1:3], "big")
                typ = payload[0] >> 4
                if typ in (T_NACK, T_ACK, T_QRV):
                    ctl = parse_control(payload)
                    if ctl:
                        self.on_control(ctl[0], ctl[1], ctl[2], ctl[3], snr)
                    continue
                if typ == T_HYB0:                          # hybride éclair (lien par Internet)
                    fl = parse_flash(payload)
                    if fl is not None:
                        self.on_status(dict(self.last, id=iid, progress=None, call=None))
                        if ("flash", fl["key"]) not in self.hyb_seen:
                            self.hyb_seen.add(("flash", fl["key"]))
                            self.on_hybrid(dict(fl, flash=True, call="?", crc=None, url=None), mode)
                    continue
                hyb = parse_hybrid(payload)
                if hyb is not None:
                    self.on_status(dict(self.last, id=iid, progress=None, call=hyb["call"]))
                    key = (hyb["id"], hyb["crc"])
                    if key not in self.hyb_seen:          # une seule fois par annonce
                        self.hyb_seen.add(key)
                        self.on_hybrid(hyb, mode)
                    continue
                res = self.rcv.feed(payload)
                if iid not in self.activity:
                    self._trim_ids()
                act = self.activity.setdefault(iid, {"end": 0, "mode": mode, "t": 0.0})
                act["t"] = time.time()
                act["mode"] = mode
                if typ == T_HDR:
                    act["end"] += 1          # fin d'une émission (ou d'un complément FIX)
                s = self.rcv.sessions.get(iid)
                call = s["info"]["call"] if s else "?"
                self.on_status(dict(self.last, id=iid, progress=self.rcv.progress(iid),
                                    call=None if call == "?" else call))
                if res:
                    self._save(res, mode)
                elif iid in self.saved and call != "?" and not self.saved[iid][3]:
                    self._rename(iid, call)

    def process_drm(self, x48, y8):
        """2.65 : réception EasyPal en direct. Coupe-QRM actif : le son à 8 kHz passe par le coupe-porteuse
        (porteuses brouilleuses effacées, pilotes du DRM protégés), puis remonte à 48 kHz ; sinon, son de la
        carte tel quel."""
        if self.drm is None:
            return
        if not self.qrm:
            return self.process48(x48)
        f = self.drm_qrm
        st = self.drm_status
        if st.get("fac_valid"):
            f.offset, f.guard = float(st.get("freq_offset") or 0.0), 12.0
        elif time.time() - self.drm_t > 5:
            f.offset, f.guard = 0.0, 30.0
        z = f.process(y8)
        if len(z):
            self.process48(self._drm_up.process(z))

    def process48(self, x48: np.ndarray):
        """Son de la carte à 48 kHz (float -1..1) -> démodulateur HamDRM (EasyPal)."""
        if self.drm is None or _drm_owner[0] not in (None, self):
            return
        self.drm.process(x48)
        now = time.time()
        # fichiers et BSR terminés : relevés à chaque appel (un WAV est décodé bien plus
        # vite que le temps réel, ils ne doivent pas rester dans le modem)
        files, bsrs = self.drm.files(), self.drm.bsrs()
        if now - self._drm_poll >= 0.25 or files or bsrs:
            self._drm_poll = now
            st = self.drm.status()
            self.drm_status = st
            if st["fac_valid"]:
                self.drm_t = now
                self.drm_good = dict(st)      # derniers réglages / S/B valides (affichés après le signal)
                prog = (st["seg_received"], st["seg_total"]) if st["seg_total"] > 0 else None
                self.on_status(dict(snr=st["snr"], mode=DRM_MODE, frames=self.last["frames"], id=None,
                                    progress=prog, call=st["callsign"] or None))
        st = self.drm_status
        for f in files:
            self.drm_done_t = now
            self._save_drm(f)
        for b in bsrs:
            self.on_drm_bsr(b, st.get("callsign") or "?", st.get("snr"))

    def drm_incomplete(self, wait=3.0):
        """Image EasyPal en cours mais incomplète, signal fini depuis `wait` s :
        (reçus, total, indicatif) ou None."""
        st = self.drm_status
        if not st or st.get("seg_total", 0) <= 0 or st["seg_received"] >= st["seg_total"]:
            return None
        if time.time() - self.drm_t < wait or self.drm_done_t > self.drm_t:
            return None
        return st["seg_received"], st["seg_total"], st.get("callsign") or "?"

    def _save_drm(self, f):
        """Fichier complet reçu en HamDRM (EasyPal / QSSTV)."""
        self.drm_files += 1
        data, call = f["data"], f["callsign"] or "?"
        if easypal_hybrid.is_announce(f["name"]):
            acc = easypal_hybrid.decrypt(data)
            if acc is not None:              # annonce hybride : l'image est sur un serveur FTP
                self.on_drm_hybrid(dict(acc, name=f["name"], call=call, snr=f["snr"], drm=f["mode"]))
                return
        if (f["name"] or "").lower().endswith((".txt", ".chat")):
            # message texte d'EasyPal / QSSTV (ou de HFImage en mode EasyPal)
            raw = data.split(b"\0", 1)[0]
            try:
                text = raw.decode("utf-8-sig")
            except UnicodeDecodeError:
                text = raw.decode("cp1252", "replace")
            text = text.replace("\r\n", "\n").strip()
            iid = zlib.crc32(data + b"hamdrm") & 0xFFFF
            stamp = time.strftime("%Y%m%d_%H%M%S")
            suffix = call_suffix(call)
            path = inside(self.outdir, os.path.join(self.day_dir(), f"{stamp}_{DRM_MODE}_texte{suffix}.txt"))
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
            info = {"id": iid, "call": call, "size": len(data), "fmt": "txt", "text": text,
                    "drm": f["mode"], "snr": f["snr"], "name": f["name"]}
            self.saved[iid] = [path, None, path[:-4], call != "?"]
            self.on_image(info, path, None, DRM_MODE)
            return
        fmt = protocol.detect_format(data)
        iid = zlib.crc32(data + b"hamdrm") & 0xFFFF
        info = {"id": iid, "call": call, "size": len(data), "fmt": fmt, "drm": f["mode"], "snr": f["snr"],
                "name": f["name"]}
        stamp = time.strftime("%Y%m%d_%H%M%S")
        suffix = call_suffix(call)
        if fmt in ("bin", "hft", "file"):
            name = f["name"] or "fichier.bin"
            safe = "".join(c if (c.isalnum() or c in "._- ()") else "_" for c in name).strip(" .") or "fichier"
            d = os.path.join(self.outdir, "fichiers")
            os.makedirs(d, exist_ok=True)
            base = os.path.join(d, f"{stamp}_{DRM_MODE}{suffix}")
            path = inside(self.outdir, base + "__" + safe)
            with open(path, "wb") as fh:
                fh.write(data)
            self.saved[iid] = [path, None, base, call != "?"]
            self.on_image(dict(info, fmt="file", filename=name), path, None, DRM_MODE)
            return
        base = inside(self.outdir, os.path.join(self.day_dir(), f"{stamp}_{DRM_MODE}{suffix}"))
        path, png = imgfmt.save_received(base, fmt, data)
        self.saved[iid] = [path, png, base, call != "?"]
        self.on_image(info, path, png, DRM_MODE)

    def save_hybrid(self, hyb, data, mode):
        """Enregistre une image hybride téléchargée et prévient l'interface."""
        info = {"id": hyb["id"], "call": hyb["call"] or "?", "size": len(data), "crc": hyb["crc"],
                "fmt": hyb["fmt"], "hybrid": True, "url": hyb["url"]}
        if hyb.get("snr") is not None:
            info["snr"] = hyb["snr"]           # hybride EasyPal : S/B mesuré sur l'annonce (report Rx Ok)
        if "freq" in hyb:
            info["freq"] = hyb["freq"]         # 3.00 : fréquence du poste au moment de l'annonce
        self._save((info, data), mode + "-HYB")

    def day_dir(self):
        """Images et textes reçus : un sous-dossier par jour (AAAA-MM-JJ) dans le dossier de réception.
        Les fichiers reçus restent dans « fichiers »."""
        d = os.path.join(self.outdir, time.strftime("%Y-%m-%d"))
        os.makedirs(d, exist_ok=True)
        return d

    def _trim_ids(self, keep=200):
        """Suivi par image (activité, fichiers enregistrés) : les plus récentes seulement,
        le programme pouvant rester ouvert des jours."""
        for d in (self.activity, self.saved):
            for k in list(d)[:-keep]:
                del d[k]
        if len(self.hyb_seen) > 2000:
            self.hyb_seen.clear()

    def incomplete(self):
        """Images en cours mais incomplètes : [(id, reçus, K, fin_vue, âge_s, mode, indicatif)]."""
        out = []
        now = time.time()
        for iid, s in list(self.rcv.sessions.items()):
            if iid in self.rcv.done or s.get("dec") is None or s["info"].get("preview"):
                continue
            act = self.activity.get(iid, {"end": 0, "t": now, "mode": "?"})
            got, K = self.rcv.progress(iid)
            out.append((iid, got, K, act["end"], now - act["t"], act["mode"], s["info"]["call"]))
        return out

    def _save(self, res, mode):
        info, data = res
        text, img = unpack_text(data)
        if text is not None:
            info["text"] = text            # gardé aussi pour l'identification de fin
            stamp = time.strftime("%Y%m%d_%H%M%S")
            call = info["call"]
            tbase = inside(self.outdir, os.path.join(self.day_dir(), f"{stamp}_{mode}_texte" + call_suffix(call)))
            with open(tbase + ".txt", "w", encoding="utf-8") as f:
                f.write(text)
            if not img:                               # message texte seul
                self.saved[info["id"]] = [tbase + ".txt", None, tbase, call != "?"]
                self.on_image(dict(info, fmt="txt"), tbase + ".txt", None, mode)
                return
            data = img
            info["fmt"] = detect_format(img)
        stamp = time.strftime("%Y%m%d_%H%M%S")
        call = info["call"]
        if info.get("fmt") == "file" or data[:4] == protocol.FILE_MAGIC:
            # fichier quelconque : rangé dans « fichiers », sous son nom d'origine
            try:
                name, body = protocol.unpack_file(data)
            except Exception:
                # 1.25 : en hybride, le fichier est déposé tel quel ; son nom est dans le lien
                name, body = (hybrid.name_from_url(info["url"]) if info.get("url") else "fichier.bin"), data
            safe = "".join(c if (c.isalnum() or c in "._- ()") else "_" for c in name).strip(" .") or "fichier"
            d = os.path.join(self.outdir, "fichiers")
            os.makedirs(d, exist_ok=True)
            base = os.path.join(d, f"{stamp}_{mode}") + call_suffix(call)
            path = inside(self.outdir, base + "__" + safe)
            with open(path, "wb") as f:
                f.write(body)
            self.saved[info["id"]] = [path, None, base, call != "?"]
            self.on_image(dict(info, fmt="file", filename=name, size=len(body)), path, None, mode)
            return
        stamp = time.strftime("%Y%m%d_%H%M%S")
        call = info["call"]
        base = os.path.join(self.day_dir(), f"{stamp}_{mode}" + ("_apercu" if info.get("preview") else ""))
        base = inside(self.outdir, base + call_suffix(call))
        path, png = imgfmt.save_received(base, info["fmt"], data)
        self.saved[info["id"]] = [path, png, base, call != "?"]
        self.on_image(info, path, png, mode)

    def _rename(self, iid, call):
        path, png, base, _ = self.saved[iid]
        suffix = call_suffix(call)
        nb = base + suffix
        try:
            if not suffix:
                raise OSError("indicatif inutilisable dans un nom de fichier")
            inside(self.outdir, nb)
            same = png == path
            new_path = nb + path[len(base):]
            os.replace(path, new_path)
            path = new_path
            if same:
                png = path
            elif png:                        # rendu d'un SVG (dossier « apercus ») ou ancienne copie PNG
                new_png = os.path.join(os.path.dirname(png), os.path.basename(nb) + ".png")
                os.replace(png, new_png)
                png = new_png
        except (OSError, ValueError):
            if not path.startswith(nb):
                nb = base                    # fichier laissé sous son nom d'origine
        self.saved[iid] = [path, png, nb, True]
        d = self.rcv.done.get(iid)
        if d:
            self.on_ident(d[0], path, png)

    def nack_for(self, iid):
        return self.rcv.nack(iid)


def read_wav_int16(path):
    """2.11 : WAV PCM 8, 16, 24 ou 32 bits, mono ou stéréo (1re voie) -> (int16 mono, fréquence).
    EasyPal accepte les WAV 8 bits : HFImage aussi (signalé par un OM anglais)."""
    with wave.open(path, "rb") as w:
        fs, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
        raw = w.readframes(w.getnframes())
    if sw == 1:                                   # 8 bits : non signé, centré sur 128
        x = ((np.frombuffer(raw, dtype=np.uint8).astype(np.int16) - 128) << 8).astype(np.int16)
    elif sw == 2:
        x = np.frombuffer(raw, dtype="<i2")
    elif sw == 3:                                 # 24 bits : on garde les 2 octets de poids fort
        b = np.frombuffer(raw[:len(raw) // 3 * 3], dtype=np.uint8).reshape(-1, 3)
        x = (b[:, 1].astype(np.uint16) | (b[:, 2].astype(np.uint16) << 8)).view(np.int16)
    elif sw == 4:
        x = (np.frombuffer(raw, dtype="<i4") >> 16).astype(np.int16)
    else:
        raise ValueError("format WAV non pris en charge")
    if ch > 1:
        x = x[:len(x) // ch * ch].reshape(-1, ch)[:, 0]
    return x, fs


def read_wav_8k(path) -> np.ndarray:
    """WAV mono/stéréo 8 à 32 bits, toute fréquence -> int16 8 kHz."""
    x, fs = read_wav_int16(path)
    if fs == 8000:
        return x.copy()
    if fs == 48000:
        return audio.Downsampler().process(x.astype(np.float32) / 32768.0)
    # autre fréquence : interpolation linéaire vers 48 kHz puis décimation
    t48 = np.arange(int(len(x) * 48000 / fs)) * fs / 48000
    x48 = np.interp(t48, np.arange(len(x)), x.astype(np.float64)) / 32768.0
    return audio.Downsampler().process(x48.astype(np.float32))


def read_wav_48k(path) -> np.ndarray:
    """WAV mono/stéréo 8 à 32 bits, toute fréquence -> float32 48 kHz (-1..1)."""
    x, fs = read_wav_int16(path)
    x = x.astype(np.float32) / 32768.0
    if fs == 48000:
        return x
    if fs == 8000:
        return audio.upsample((x * 32768).astype(np.int16))
    t48 = np.arange(int(len(x) * 48000 / fs)) * fs / 48000
    return np.interp(t48, np.arange(len(x)), x).astype(np.float32)


def write_wav(path, samples, fs):
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(fs)
        w.writeframes(np.asarray(samples, dtype=np.int16).tobytes())
