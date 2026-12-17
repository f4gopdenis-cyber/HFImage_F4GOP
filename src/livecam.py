"""HFImage 2.87 : ouvrir le programme LiveCam (pour ceux qui l'ont installé) et prendre une photo
avec sa caméra, comme avec la webcam (fenêtre webcam.WebcamWindow, source="livecam").

HFImage ne contient pas LiveCam : il le cherche dans les dossiers d'installation habituels
(Program Files, Program Files (x86), AppData\\Local\\Programs, Bureau) ou utilise le chemin
choisi une fois par l'utilisateur (gardé dans la configuration, clé « livecam_exe »).
"""
import os
import subprocess
import sys

NAME = "livecam"            # recherché dans les noms de dossiers et de programmes (casse ignorée)
START_DELAY_MS = 3000       # LiveCam lancé -> fenêtre photo HFImage sur sa caméra
MAX_DEPTH = 2               # dossier racine -> dossier du programme -> sous-dossier (bin…)


def _roots():
    env = os.environ
    out = []
    for k in ("ProgramFiles", "ProgramFiles(x86)", "ProgramW6432"):
        if env.get(k):
            out.append(env[k])
    if env.get("LOCALAPPDATA"):
        out.append(os.path.join(env["LOCALAPPDATA"], "Programs"))
    if env.get("USERPROFILE"):
        out.append(os.path.join(env["USERPROFILE"], "Desktop"))
    home = os.path.expanduser("~")
    out += [os.path.join(home, "Desktop"), os.path.join(home, "Bureau")]
    if not sys.platform.startswith("win"):
        out += ["/opt", "/usr/local/bin", "/usr/bin"]
    seen, res = set(), []
    for r in out:
        n = os.path.normcase(os.path.abspath(r))
        if n not in seen and os.path.isdir(r):
            seen.add(n)
            res.append(r)
    return res


def _is_prog(path):
    low = os.path.basename(path).lower()
    if sys.platform.startswith("win"):
        return low.endswith(".exe") and "unins" not in low and os.path.isfile(path)
    return os.path.isfile(path) and os.access(path, os.X_OK)


def _scan(folder, depth, in_lc):
    """Programme LiveCam dans folder : un .exe nommé *livecam*, ou le seul .exe d'un dossier *livecam*."""
    try:
        names = sorted(os.listdir(folder))
    except OSError:
        return None
    progs = [os.path.join(folder, n) for n in names if _is_prog(os.path.join(folder, n))]
    for p in progs:
        if NAME in os.path.basename(p).lower().replace(" ", "").replace("-", "").replace("_", ""):
            return p
    if in_lc and len(progs) == 1:
        return progs[0]
    if depth >= MAX_DEPTH:
        return None
    for n in names:
        sub = os.path.join(folder, n)
        lc = in_lc or NAME in n.lower().replace(" ", "").replace("-", "").replace("_", "")
        if (lc or depth == 0) and os.path.isdir(sub):
            found = _scan(sub, depth + 1, lc)
            if found:
                return found
    return None


def find(saved=None, roots=None):
    """Chemin du programme LiveCam : celui gardé s'il existe encore, sinon cherché ; None si absent."""
    if saved and os.path.isfile(saved):
        return saved
    for r in (roots if roots is not None else _roots()):
        p = _scan(r, 0, False)
        if p:
            return p
    return None


def launch(path):
    """Lance LiveCam sans attendre (dans son propre dossier). OSError si impossible."""
    kw = {"cwd": os.path.dirname(path) or None}
    if sys.platform.startswith("win"):
        kw["creationflags"] = getattr(subprocess, "DETACHED_PROCESS", 0) | \
            getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
    else:
        kw["start_new_session"] = True
    return subprocess.Popen([path], close_fds=True, **kw)
