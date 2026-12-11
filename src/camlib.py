"""2.78 : OpenCV (bibliothèque de la webcam) téléchargé à la demande, une seule fois.

OpenCV pèse ~70 Mo : dans le .exe en un seul fichier, il serait décompressé à chaque lancement,
même chez ceux qui n'ont pas de webcam. Il est donc pris sur PyPI (fichier officiel
opencv-python-headless, empreinte SHA-256 vérifiée) la première fois qu'on ouvre la webcam, et
rangé dans le dossier de données d'HFImage ; HFImage le charge ensuite depuis ce dossier.
"""
import hashlib
import io
import os
import shutil
import sys
import zipfile

_PY = "https://files.pythonhosted.org/packages/"
# (version, adresse, SHA-256, taille en Mo) ; Python 3.8 (version Windows 7) : OpenCV 4.5 (numpy 1.x)
PINS = {
    "win": ("4.14.0.94", _PY + "ad/8d/db8673846ee53cbb5de4c2b4decc11cf733e203eb7d5146297869f69bd48/"
            "opencv_python_headless-4.14.0.94-cp37-abi3-win_amd64.whl",
            "cbed65415b8f6a9541c705afe3e64795840524d0ff3bc58f507826284a1dc64b", 39),
    "win38": ("4.5.5.64", _PY + "9f/8c/3a1a159cd953f955b80a479a7cedf8ee88692b87884c05a74d20f04f6f3c/"
              "opencv_python_headless-4.5.5.64-cp36-abi3-win_amd64.whl",
              "a60e9ff48854ec37be391e19dd634883cc26c2f0f814e5325b3deca33420912c", 33),
    "linux": ("4.14.0.94", _PY + "de/06/14c8c5d331bc72738683a9b227966aceaa4c6d08752f33d64578aebcb6f8/"
              "opencv_python_headless-4.14.0.94-cp37-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl",
              "5e02669eac0ba67b2a22d7245af1e8ee1a2ef1185ee526a063d8f0555224bd52", 54),
    "linux38": ("4.5.5.64", _PY + "bf/3e/9dee09e56d42a0c01d7898ceaa6ed4a8fe2763c10d7bded91ef6362e6537/"
                "opencv_python_headless-4.5.5.64-cp36-abi3-manylinux_2_17_x86_64.manylinux2014_x86_64.whl",
                "3f330468c29882dbbec5af25695c5e575572c6b855cb0f9fe53e14116fd46bfc", 45),
}


def pin():
    key = "win" if sys.platform.startswith("win") else "linux"
    if sys.version_info < (3, 9):
        key += "38"
    return PINS[key]


def base_dir():
    if sys.platform.startswith("win"):
        b = os.environ.get("LOCALAPPDATA") or os.path.join(os.path.expanduser("~"), "AppData", "Local")
        return os.path.join(b, "HFImage")
    b = os.environ.get("XDG_DATA_HOME") or os.path.join(os.path.expanduser("~"), ".local", "share")
    return os.path.join(b, "HFImage")


def lib_dir():
    return os.path.join(base_dir(), "opencv-" + pin()[0])


def installed():
    return os.path.isfile(os.path.join(lib_dir(), "cv2", "__init__.py"))


def load():
    """-> le module cv2, ou None s'il n'est ni installé dans Python ni téléchargé."""
    d = lib_dir()
    if installed() and d not in sys.path:
        sys.path.insert(0, d)
    try:
        import cv2
        return cv2
    except Exception:
        return None


def _keep(name):
    """Membres utiles de l'archive : le paquet cv2 (sans ffmpeg : la caméra n'en a pas besoin, -29 Mo)
    et, sous Linux, ses bibliothèques."""
    if name.endswith("/"):
        return False
    if name.startswith("opencv_python_headless.libs/"):
        return True
    if not name.startswith("cv2/") or name.endswith("/"):
        return False
    base = name.rsplit("/", 1)[-1]
    return not (base.startswith("opencv_videoio_ffmpeg") or name.endswith(".xml"))


def install(progress=lambda f: None, fetch=None):
    """Télécharge et range OpenCV. -> dossier. fetch : pour les tests (-> octets)."""
    ver, url, sha, _mb = pin()
    if fetch is not None:
        data = fetch(url)
    else:
        import urllib.request
        import netssl
        req = urllib.request.Request(url, headers={"User-Agent": "HFImage-F4GOP"})
        buf = io.BytesIO()
        with netssl.urlopen(req, 30) as r:
            total = int(r.headers.get("Content-Length") or 0)
            while True:
                b = r.read(256 * 1024)
                if not b:
                    break
                buf.write(b)
                if total:
                    progress(min(1.0, buf.tell() / total))
        data = buf.getvalue()
    if hashlib.sha256(data).hexdigest() != sha:
        raise ValueError("OpenCV téléchargé : empreinte SHA-256 inattendue, installation refusée")
    dest = lib_dir()
    tmp = dest + ".part"
    shutil.rmtree(tmp, ignore_errors=True)
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        for n in z.namelist():
            if not _keep(n):
                continue
            p = os.path.join(tmp, *n.split("/"))
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with z.open(n) as src, open(p, "wb") as out:
                shutil.copyfileobj(src, out)
            if n.endswith(".so") or ".so." in n:
                os.chmod(p, 0o755)
    if not os.path.isfile(os.path.join(tmp, "cv2", "__init__.py")):
        raise RuntimeError("cv2 absent de l'archive OpenCV")
    shutil.rmtree(dest, ignore_errors=True)
    os.replace(tmp, dest)
    return dest
