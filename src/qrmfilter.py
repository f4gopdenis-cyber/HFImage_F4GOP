"""Coupe-QRM de réception (devant chaque démodulateur).

Un signal OFDM a un spectre plat dans sa bande. Le filtre, mode par mode :
1. efface tout ce qui est hors de la bande du mode (BLU voisine, signaux forts à côté) ;
2. dans la bande, efface les raies qui dépassent le niveau médian du signal de plus de
   10 dB (porteuses, CW, RTTY, « birdies »). Les porteuses OFDM touchées deviennent des
   effacements que le code LDPC sait corriger, au lieu de fausser toute la démodulation.

Mesures au simulateur (SNR 12 dB) : une simple porteuse aussi forte que le signal, ou une
BLU 20 dB plus forte juste à côté de la bande, faisait perdre 100 % des trames ; avec le
filtre, 80 à 100 % passent. Sans QRM, le filtre ne change presque rien.

Traitement par blocs de 0,5 s avec 0,25 s de contexte de chaque côté (retard ~0,75 s).
"""
import numpy as np

NC = {"DATAC1X": 35, "DATAC1": 27, "DATAC3": 9, "DATAC4": 4, "DATAC0": 9, "DATAC13": 3}
RS = 62.5           # espacement des porteuses (Hz) des modes datac
CENTRE = 1500.0
N, HOP = 512, 128
THR_DB = 10.0
SMOOTH = 5          # trames (~80 ms) pour lisser la puissance par raie
_W = np.hanning(N)
_NORM = np.sum(_W ** 2) / HOP


def band(mode, margin=80.0):
    h = (NC.get(mode, 35) + 1) * RS / 2
    return CENTRE - h - margin, CENTRE + h + margin


def _box(a, size, axis):
    """Moyenne glissante centrée (comme scipy.ndimage.uniform_filter1d, bords répétés)."""
    pad = [(0, 0)] * a.ndim
    pad[axis] = (size // 2, size - 1 - size // 2)
    ap = np.pad(a, pad, mode="edge")
    c = np.cumsum(ap, axis=axis)
    c = np.concatenate([np.zeros_like(np.take(c, [0], axis=axis)), c], axis=axis)
    n = a.shape[axis]
    return (np.take(c, np.arange(size, size + n), axis=axis) - np.take(c, np.arange(0, n), axis=axis)) / size


def _dilate(b, rt, rf):
    """Étend le masque de ±rt trames et ±rf raies."""
    out = b.copy()
    for d in range(1, rt + 1):
        out[d:] |= b[:-d]
        out[:-d] |= b[d:]
    b2 = out.copy()
    for d in range(1, rf + 1):
        out[:, d:] |= b2[:, :-d]
        out[:, :-d] |= b2[:, d:]
    return out


def clean(x, mode, fs=8000, thr_db=THR_DB):
    """Filtre un bloc complet (float) -> float de même longueur."""
    x = np.asarray(x, dtype=np.float64)
    pad = np.concatenate([np.zeros(N), x, np.zeros(N)])
    frames = np.lib.stride_tricks.sliding_window_view(pad, N)[::HOP] * _W
    S = np.fft.rfft(frames, axis=1)
    f = np.fft.rfftfreq(N, 1 / fs)
    lo, hi = band(mode)
    inb = (f >= lo) & (f <= hi)
    S[:, ~inb] = 0
    sub = S[:, inb]
    P = sub.real ** 2 + sub.imag ** 2
    Pt = _box(P, SMOOTH, 0)
    # niveau de référence : médiane sur les porteuses du mode seulement (sans la marge) ;
    # sinon, pour un mode étroit (DATAC13 : 3 porteuses), la marge de bruit fait baisser la
    # médiane et les porteuses du signal lui-même seraient prises pour du QRM
    h = (NC.get(mode, 35) + 1) * RS / 2
    core = np.abs(f[inb] - CENTRE) <= h
    base = np.median(Pt[:, core] if core.sum() >= 3 else Pt, axis=1, keepdims=True)
    bad = Pt > base * 10 ** (thr_db / 10)
    if bad.any():
        bad = _dilate(bad, 2, 2)
        sub[bad] = 0
        S[:, inb] = sub
    y = np.fft.irfft(S, N, axis=1) * _W
    out = np.zeros(len(pad) + N)
    for i, fr in enumerate(y):
        out[i * HOP:i * HOP + N] += fr
    return out[N:N + len(x)] / _NORM


class QrmFilter:
    """Version en flux de clean() : on donne des morceaux, on récupère des morceaux
    (avec un retard fixe)."""
    BLOCK, CTX = 4000, 2048

    def __init__(self, mode):
        self.mode = mode
        self.buf = np.zeros(self.CTX)

    def process(self, x):
        self.buf = np.concatenate([self.buf, np.asarray(x, dtype=np.float64)])
        out = []
        need = self.CTX + self.BLOCK + self.CTX
        while len(self.buf) >= need:
            y = clean(self.buf[:need], self.mode)
            out.append(y[self.CTX:self.CTX + self.BLOCK])
            self.buf = self.buf[self.BLOCK:]
        if not out:
            return np.zeros(0, np.int16)
        return np.clip(np.concatenate(out), -32767, 32767).astype(np.int16)


# ---------------------------------------------------------------- 2.65 : coupe-porteuse devant le décodeur EasyPal
# Mesuré (F4GOP) : une porteuse brouilleuse 6 dB sous le signal EasyPal, près d'une porteuse pilote, faisait
# perdre toute la synchronisation (aucune trame). Même méthode que pour les modes HFImage : les raies qui
# dépassent de 10 dB le niveau médian de la bande sont effacées ; les porteuses pilotes du DRM (725, 1475 et
# 1850 Hz, décalées de l'écart de fréquence mesuré par le décodeur) sont protégées.
DRM_BAND = (220.0, 2990.0)
DRM_PILOTS = (725.0, 1475.0, 1850.0)
DRM_THR_DB = 12.0    # signal EasyPal propre, 3 modes x 3 QAM : raie naturelle la plus forte 7,8 dB (lissage 0,24 s)
DRM_SMOOTH = 15      # trames (~0,24 s) : une porteuse fixe reste haute, les cellules OFDM se moyennent


def clean_drm(x, fs=8000, thr_db=DRM_THR_DB, offset=0.0, guard=12.0):
    """Coupe-porteuse d'un bloc (8 kHz) pour le décodeur EasyPal -> (sortie, nombre de raies effacées)."""
    x = np.asarray(x, dtype=np.float64)
    pad = np.concatenate([np.zeros(N), x, np.zeros(N)])
    frames = np.lib.stride_tricks.sliding_window_view(pad, N)[::HOP] * _W
    S = np.fft.rfft(frames, axis=1)
    f = np.fft.rfftfreq(N, 1 / fs)
    inb = (f >= DRM_BAND[0]) & (f <= DRM_BAND[1])
    sub = S[:, inb]
    P = sub.real ** 2 + sub.imag ** 2
    Pt = _box(P, DRM_SMOOTH, 0)
    base = np.median(Pt, axis=1, keepdims=True)
    bad = Pt > base * 10 ** (thr_db / 10)
    # une porteuse brouilleuse dure : il faut 5 trames de suite (~0,08 s) ; le début ou la fin d'un
    # signal EasyPal (moyenne à cheval sur le silence) ne déclenche rien
    bad &= _box(bad.astype(np.float64), 5, 0) > 0.999
    nbad = 0
    if bad.any():
        bad = _dilate(bad, 2, 1)
        fb = f[inb]
        keep = np.zeros(len(fb), bool)
        for p in DRM_PILOTS:
            keep |= np.abs(fb - (p + offset)) <= guard
        bad[:, keep] = False
        nbad = int(bad.any(axis=0).sum())
        if nbad:
            sub[bad] = 0
            S[:, inb] = sub
    y = np.fft.irfft(S, N, axis=1) * _W
    out = np.zeros(len(pad) + N)
    for i, fr in enumerate(y):
        out[i * HOP:i * HOP + N] += fr
    return out[N:N + len(x)] / _NORM, nbad


class DrmQrmFilter:
    """clean_drm() en flux (8 kHz, retard fixe d'environ 0,75 s). `offset` : écart de fréquence (Hz)
    mesuré par le décodeur, pour garder les porteuses pilotes à leur vraie place."""
    BLOCK, CTX = 4000, 2048

    def __init__(self):
        self.buf = np.zeros(self.CTX)
        self.offset = 0.0
        self.guard = 30.0           # pas encore synchronisé : protection large autour des pilotes
        self.cut = 0                # raies effacées dans le dernier bloc (pour le journal / la mesure)

    def process(self, x):
        self.buf = np.concatenate([self.buf, np.asarray(x, dtype=np.float64)])
        out = []
        need = self.CTX + self.BLOCK + self.CTX
        while len(self.buf) >= need:
            y, self.cut = clean_drm(self.buf[:need], offset=self.offset, guard=self.guard)
            out.append(y[self.CTX:self.CTX + self.BLOCK])
            self.buf = self.buf[self.BLOCK:]
        if not out:
            return np.zeros(0)
        return np.concatenate(out)
