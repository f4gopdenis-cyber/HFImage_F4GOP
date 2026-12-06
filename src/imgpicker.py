"""2.66 (Keith Woodley) : « Choisir une image (vignettes)… » : les images d'un dossier en vignettes ;
un double-clic met l'image dans l'onglet TX (plus besoin de l'explorateur de fichiers à côté)."""
import os
import tkinter as tk
from tkinter import filedialog, ttk

from PIL import Image, ImageTk

EXTS = (".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".avif", ".tif", ".tiff", ".jp2", ".j2k")
TW, TH, GAP, CAP = 150, 112, 10, 18
MAX_FILES = 400                  # dossier énorme : les 400 plus récentes


def list_images(folder):
    """Images du dossier, la plus récente d'abord."""
    try:
        names = [n for n in os.listdir(folder) if n.lower().endswith(EXTS)]
    except OSError:
        return []
    paths = [os.path.join(folder, n) for n in names]
    paths = [p for p in paths if os.path.isfile(p)]
    paths.sort(key=lambda p: os.path.getmtime(p), reverse=True)
    return paths[:MAX_FILES]


def thumb(path):
    """Vignette (PIL) d'une image, vite (JPEG : décodage réduit)."""
    im = Image.open(path)
    try:
        im.draft("RGB", (TW * 2, TH * 2))
    except Exception:
        pass
    im = im.convert("RGB")
    im.thumbnail((TW, TH), Image.BILINEAR)
    return im


class ImagePicker:
    def __init__(self, master, folder, on_pick, tr=lambda s: s, on_folder=None):
        self.tr, self.on_pick, self.on_folder = tr, on_pick, on_folder
        self.win = tk.Toplevel(master)
        self.win.title("HFImage — " + tr("Choisir une image"))
        self.win.geometry("860x560")
        bar = tk.Frame(self.win)
        bar.pack(fill="x", padx=8, pady=6)
        ttk.Button(bar, text=tr("Dossier…"), command=self.choose).pack(side="left")
        self.lb = ttk.Label(bar, text="")
        self.lb.pack(side="left", padx=8)
        ttk.Label(bar, text=tr("Double-clic : mettre l'image dans l'onglet TX")).pack(side="right")
        fr = tk.Frame(self.win)
        fr.pack(fill="both", expand=True)
        self.cv = tk.Canvas(fr, bg="#2b2b2b", highlightthickness=0)
        sb = ttk.Scrollbar(fr, orient="vertical", command=self.cv.yview)
        sb.pack(side="right", fill="y")
        self.cv.pack(side="left", fill="both", expand=True)
        self.cv.configure(yscrollcommand=sb.set)
        self.cv.bind("<Configure>", lambda e: self._layout())
        self.cv.bind("<Double-Button-1>", self._dbl)
        self.cv.bind("<Button-1>", self._click)
        for seq, d in (("<MouseWheel>", None), ("<Button-4>", -1), ("<Button-5>", 1)):
            self.cv.bind(seq, lambda e, d=d: self.cv.yview_scroll(d if d else (-1 if e.delta > 0 else 1), "units"))
        self.thumbs = {}
        self.paths = []
        self.sel = None
        self._gen = 0
        self._cols = 1
        self.open_folder(folder)

    def alive(self):
        try:
            return bool(self.win.winfo_exists())
        except tk.TclError:
            return False

    def choose(self):
        d = filedialog.askdirectory(parent=self.win, initialdir=self.folder)
        if d:
            self.open_folder(d)

    def open_folder(self, folder):
        self.folder = folder
        self.paths = list_images(folder)
        self.sel = None
        self.lb.configure(text=f"{folder}   ({len(self.paths)})")
        self._layout()

    def _layout(self):
        self._gen += 1
        gen = self._gen
        cv = self.cv
        cv.delete("all")
        W = max(cv.winfo_width(), TW + 2 * GAP)
        self._cols = cols = max(1, (W - GAP) // (TW + GAP))
        rows = -(-len(self.paths) // cols) if self.paths else 0
        cv.configure(scrollregion=(0, 0, W, GAP + rows * (TH + CAP + GAP)))
        if not self.paths:
            cv.create_text(W // 2, 60, text=self.tr("Aucune image dans ce dossier"), fill="#dddddd")
            return
        self.win.after(1, lambda: self._load(gen, 0))

    def _xy(self, i):
        r, c = divmod(i, self._cols)
        return GAP + c * (TW + GAP), GAP + r * (TH + CAP + GAP)

    def _load(self, gen, i):
        if gen != self._gen or i >= len(self.paths) or not self.alive():
            return
        p = self.paths[i]
        x, y = self._xy(i)
        try:
            key = (p, os.path.getmtime(p))
            ph = self.thumbs.get(key)
            if ph is None:
                ph = self.thumbs[key] = ImageTk.PhotoImage(thumb(p))
            self.cv.create_image(x + TW // 2, y + TH // 2, image=ph)
        except Exception:
            self.cv.create_rectangle(x, y, x + TW, y + TH, outline="#666666")
            self.cv.create_text(x + TW // 2, y + TH // 2, text="?", fill="#aaaaaa")
        name = os.path.basename(p)
        if len(name) > 22:
            name = name[:20] + "…"
        self.cv.create_text(x + TW // 2, y + TH + 9, text=name, fill="#e8e8e8", font=("TkDefaultFont", 8))
        if i == self.sel:
            self._mark()
        self.win.after(1, lambda: self._load(gen, i + 1))

    def _index_at(self, e):
        x, y = self.cv.canvasx(e.x), self.cv.canvasy(e.y)
        c = int((x - GAP) // (TW + GAP))
        r = int((y - GAP) // (TH + CAP + GAP))
        if c < 0 or c >= self._cols or r < 0:
            return None
        i = r * self._cols + c
        return i if i < len(self.paths) else None

    def _mark(self):
        self.cv.delete("sel")
        if self.sel is not None:
            x, y = self._xy(self.sel)
            self.cv.create_rectangle(x - 3, y - 3, x + TW + 3, y + TH + CAP, outline="#ff2fb4", width=3, tags="sel")

    def _click(self, e):
        self.sel = self._index_at(e)
        self._mark()

    def _dbl(self, e):
        i = self._index_at(e)
        if i is None:
            return
        p = self.paths[i]
        if self.on_folder:
            self.on_folder(self.folder)
        self.win.destroy()
        self.on_pick(p)
