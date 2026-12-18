"""2.86 (demande de Bill G4OAX) : outil de sélection sur une image.

On trace à la souris un rectangle sur l'image (reçue, de la galerie ou à émettre), puis on
copie la partie choisie dans le presse-papiers, on l'enregistre, ou on la reprend comme image
à émettre (onglet TX).
2.92 (Bill G4OAX) : « Supprimer la sélection » (touche Suppr) efface la partie choisie (blanc, ou
transparent si l'image en a) ; Ctrl+Z la remet. Une fois l'image modifiée et sans sélection, copier,
enregistrer et émettre portent sur toute l'image.

- glisser hors de la sélection : nouvelle sélection ;
- glisser dans la sélection : la déplacer ; glisser une poignée (coin, bord) : la redimensionner ;
- flèches : déplacer d'un pixel (Maj : 10 pixels) ; Ctrl+A : toute l'image ; Ctrl+C : copier ;
- proportions au choix (libre, 1:1, 4:3, 3:2, 16:9, portrait) ; Échap : fermer.

Les calculs (rectangle, proportions, bornes) sont dans des fonctions sans Tk, testées à part."""
import tkinter as tk
from tkinter import ttk

from PIL import Image, ImageTk

RATIOS = (("Libre", None), ("1:1", (1, 1)), ("4:3", (4, 3)), ("3:2", (3, 2)), ("16:9", (16, 9)),
          ("3:4 (portrait)", (3, 4)), ("9:16 (portrait)", (9, 16)))
MIN = 4                                   # côté minimal d'une sélection (pixels de l'image)
HANDLE = 6                                # demi-taille des poignées (pixels de l'écran)


# ---------------------------------------------------------------------- géométrie (sans Tk)
def norm(x0, y0, x1, y1):
    """Rectangle (gauche, haut, droite, bas) quel que soit le sens du tracé."""
    return min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)


def clamp(rect, w, h):
    """Rectangle ramené dans l'image w×h (entiers, au moins 1 pixel)."""
    x0, y0, x1, y1 = norm(*rect)
    x0, y0 = max(0, min(w - 1, int(round(x0)))), max(0, min(h - 1, int(round(y0))))
    x1, y1 = max(x0 + 1, min(w, int(round(x1)))), max(y0 + 1, min(h, int(round(y1))))
    return x0, y0, x1, y1


def drag_rect(ax, ay, bx, by, ratio, w, h):
    """Rectangle tracé de l'ancre (ax, ay) vers la souris (bx, by), aux proportions `ratio`
    ((rw, rh) ou None) et sans sortir de l'image w×h. L'ancre reste fixe."""
    bx, by = max(0, min(w, bx)), max(0, min(h, by))
    dx, dy = bx - ax, by - ay
    if ratio:
        rw, rh = ratio
        sx, sy = (1 if dx >= 0 else -1), (1 if dy >= 0 else -1)
        lim_x = (w - ax) if sx > 0 else ax              # place disponible dans le sens du tracé
        lim_y = (h - ay) if sy > 0 else ay
        cw = max(abs(dx), abs(dy) * rw / rh)            # le plus grand des deux côtés commande
        cw = min(cw, lim_x, lim_y * rw / rh)
        dx, dy = sx * cw, sy * cw * rh / rw
    return norm(ax, ay, ax + dx, ay + dy)


def fit_ratio(rect, ratio, w, h):
    """Sélection existante mise aux proportions `ratio`, centrée au même endroit, dans l'image."""
    if not ratio:
        return clamp(rect, w, h)
    x0, y0, x1, y1 = norm(*rect)
    rw, rh = ratio
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    area = max((x1 - x0) * (y1 - y0), MIN * MIN)
    sw = (area * rw / rh) ** 0.5
    sw = min(sw, w, h * rw / rh)
    sh = sw * rh / rw
    nx0 = max(0, min(w - sw, cx - sw / 2))
    ny0 = max(0, min(h - sh, cy - sh / 2))
    return nx0, ny0, nx0 + sw, ny0 + sh


def move_rect(rect, dx, dy, w, h):
    """Sélection déplacée de (dx, dy), arrêtée aux bords de l'image (taille gardée)."""
    x0, y0, x1, y1 = rect
    dx = max(-x0, min(w - x1, dx))
    dy = max(-y0, min(h - y1, dy))
    return x0 + dx, y0 + dy, x1 + dx, y1 + dy


def resize_rect(rect, part, px, py, ratio, w, h):
    """Poignée `part` ("nw", "n", "ne", "e", "se", "s", "sw", "w") tirée jusqu'à (px, py)."""
    x0, y0, x1, y1 = rect
    if ratio and len(part) == 2:                        # coin : le coin opposé est l'ancre
        ax = x1 if "w" in part else x0
        ay = y1 if "n" in part else y0
        return drag_rect(ax, ay, px, py, ratio, w, h)
    px, py = max(0, min(w, px)), max(0, min(h, py))
    if "w" in part:
        x0 = min(px, x1 - MIN)
    if "e" in part:
        x1 = max(px, x0 + MIN)
    if "n" in part:
        y0 = min(py, y1 - MIN)
    if "s" in part:
        y1 = max(py, y0 + MIN)
    r = (x0, y0, x1, y1)
    if ratio:                                           # bord seul : l'autre côté suit
        rw, rh = ratio
        if part in ("e", "w"):
            nh = (x1 - x0) * rh / rw
            cy = (y0 + y1) / 2
            r = (x0, cy - nh / 2, x1, cy + nh / 2)
        else:
            nw = (y1 - y0) * rw / rh
            cx = (x0 + x1) / 2
            r = (cx - nw / 2, y0, cx + nw / 2, y1)
        r = fit_ratio(r, ratio, w, h)
    return r


def crop(img, rect):
    """Partie choisie de l'image (copie PIL)."""
    return img.crop(clamp(rect, img.width, img.height))


def erase(img, rect):
    """Image avec la partie choisie effacée (copie PIL) : transparente si l'image a une couche
    alpha, blanche sinon."""
    out = img.copy()
    box = clamp(rect, img.width, img.height)
    if out.mode == "RGBA":
        fill = (0, 0, 0, 0)
    elif out.mode == "L":
        fill = 255
    else:
        fill = (255, 255, 255)
    out.paste(fill, box)
    return out


# ---------------------------------------------------------------------- fenêtre
class CropWindow(tk.Toplevel):
    """Fenêtre de sélection. `img` : image PIL ; `name` : titre (nom du fichier…)."""

    def __init__(self, app, img, name=""):
        super().__init__(app)
        self.app = app
        if img.mode not in ("RGB", "RGBA", "L"):
            img = img.convert("RGBA" if "A" in img.getbands() else "RGB")
        self.img = img
        self.title(app._tr("Sélectionner une partie de l'image") + (f" — {name}" if name else ""))
        self.transient(app)
        self.rect = None                  # sélection, en pixels de l'image (flottants)
        self.drag = None                  # ("new", ax, ay) | ("move", x, y, rect) | ("size", part)
        self.scale, self.ox, self.oy = 1.0, 0, 0
        self._ph = None
        self.undo_stack = []              # 2.92 : images avant chaque suppression (Ctrl+Z)

        top = ttk.Frame(self, padding=(8, 6))
        top.pack(fill="x")
        ttk.Label(top, text="Tracez un rectangle sur l'image avec la souris.").pack(side="left")
        self.v_ratio = tk.StringVar(self, value=RATIOS[0][0])
        cb = ttk.Combobox(top, textvariable=self.v_ratio, state="readonly", width=16,
                          values=[app._tr(k) for k, _ in RATIOS])
        cb.set(app._tr(RATIOS[0][0]))
        cb.pack(side="right")
        cb.bind("<<ComboboxSelected>>", lambda e: self._ratio_changed())
        ttk.Label(top, text="Proportions :").pack(side="right", padx=(12, 4))

        self.cv = tk.Canvas(self, bg="#202020", highlightthickness=0, cursor="crosshair")
        self.cv._no_theme = True
        self.cv.pack(fill="both", expand=True, padx=8)
        self.lb_size = ttk.Label(self, text="")
        self.lb_size.pack(anchor="w", padx=8, pady=(4, 0))

        edit = ttk.Frame(self, padding=(8, 6, 8, 0))     # 2.92 : choix et retouche sur une ligne à part
        edit.pack(fill="x")
        bot = ttk.Frame(self, padding=8)
        bot.pack(fill="x")
        ttk.Button(bot, text="Fermer", command=self.destroy).pack(side="right")
        self.b_tx = ttk.Button(bot, text="Émettre la sélection (onglet TX)", command=self.to_tx)
        self.b_tx.pack(side="right", padx=4)
        self.b_save = ttk.Button(bot, text="Enregistrer la sélection…", command=self.save)
        self.b_save.pack(side="right")
        self.b_copy = ttk.Button(bot, text="Copier la sélection", command=self.copy)
        self.b_copy.pack(side="right", padx=4)
        ttk.Button(edit, text="Toute l'image", command=self.select_all).pack(side="left")
        self.b_del = ttk.Button(edit, text="Supprimer la sélection", command=self.delete)  # 2.92 (G4OAX)
        self.b_del.pack(side="left", padx=4)
        self.b_undo = ttk.Button(edit, text="Défaire", command=self.undo)
        self.b_undo.pack(side="left")

        self.cv.bind("<Configure>", lambda e: self.draw())
        self.cv.bind("<ButtonPress-1>", self.press)
        self.cv.bind("<B1-Motion>", self.motion)
        self.cv.bind("<ButtonRelease-1>", self.release)
        self.cv.bind("<Motion>", self.hover)
        self.bind("<Escape>", lambda e: self.destroy())
        self.bind("<Control-a>", lambda e: self.select_all())
        self.bind("<Control-c>", lambda e: self.copy())
        self.bind("<Delete>", lambda e: self.delete())
        self.bind("<BackSpace>", lambda e: self.delete())
        self.bind("<Control-z>", lambda e: self.undo())
        for k, (dx, dy) in {"Left": (-1, 0), "Right": (1, 0), "Up": (0, -1), "Down": (0, 1)}.items():
            self.bind(f"<{k}>", lambda e, dx=dx, dy=dy: self.nudge(dx, dy))
            self.bind(f"<Shift-{k}>", lambda e, dx=dx, dy=dy: self.nudge(10 * dx, 10 * dy))

        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        s = min(1.0, (sw * 0.8) / img.width, (sh * 0.7) / img.height)
        self.geometry(f"{max(560, int(img.width * s) + 16)}x{max(360, int(img.height * s) + 150)}")
        self.minsize(480, 320)
        app._translate_ui(self)
        self._update_state()
        self.focus_set()

    # ------------------------------------------------------------------ outils
    def ratio(self):
        cur = self.v_ratio.get()
        for k, r in RATIOS:
            if cur in (k, self.app._tr(k)):
                return r
        return None

    def selection(self):
        """Image de la partie choisie ; sans sélection, toute l'image si elle a été modifiée
        (2.92), sinon None."""
        if self.rect:
            return crop(self.img, self.rect)
        return self.img.copy() if self.undo_stack else None

    def _to_img(self, e):
        return (e.x - self.ox) / self.scale, (e.y - self.oy) / self.scale

    def _part_at(self, e):
        """Partie de la sélection sous la souris : poignée, "in" (intérieur) ou None."""
        if not self.rect:
            return None
        x0, y0, x1, y1 = [v * self.scale for v in self.rect]
        x0, x1, y0, y1 = x0 + self.ox, x1 + self.ox, y0 + self.oy, y1 + self.oy
        near = HANDLE + 2
        v = "n" if abs(e.y - y0) <= near else ("s" if abs(e.y - y1) <= near else "")
        hz = "w" if abs(e.x - x0) <= near else ("e" if abs(e.x - x1) <= near else "")
        inside_x = x0 - near <= e.x <= x1 + near
        inside_y = y0 - near <= e.y <= y1 + near
        if v and hz:
            return v + hz
        if v and inside_x:
            return v
        if hz and inside_y:
            return hz
        if x0 < e.x < x1 and y0 < e.y < y1:
            return "in"
        return None

    # ------------------------------------------------------------------ souris, clavier
    def press(self, e):
        self.focus_set()
        part = self._part_at(e)
        x, y = self._to_img(e)
        if part == "in":
            self.drag = ("move", x, y, self.rect)
        elif part:
            self.drag = ("size", part)
        else:
            w, h = self.img.size
            self.drag = ("new", max(0, min(w, x)), max(0, min(h, y)))
            self.rect = None
        self.draw()

    def motion(self, e):
        if not self.drag:
            return
        x, y = self._to_img(e)
        w, h = self.img.size
        if self.drag[0] == "new":
            r = drag_rect(self.drag[1], self.drag[2], x, y, self.ratio(), w, h)
            self.rect = r if (r[2] - r[0]) * self.scale >= 2 or (r[3] - r[1]) * self.scale >= 2 else None
        elif self.drag[0] == "move":
            _, sx, sy, r0 = self.drag
            self.rect = move_rect(r0, x - sx, y - sy, w, h)
        else:
            self.rect = resize_rect(self.rect, self.drag[1], x, y, self.ratio(), w, h)
        self.draw()

    def release(self, e):
        self.drag = None
        if self.rect and (self.rect[2] - self.rect[0] < 1 or self.rect[3] - self.rect[1] < 1):
            self.rect = None
        self.draw()

    def hover(self, e):
        part = self._part_at(e)
        cur = {"in": "fleur", "n": "sb_v_double_arrow", "s": "sb_v_double_arrow",
               "e": "sb_h_double_arrow", "w": "sb_h_double_arrow", "nw": "top_left_corner",
               "se": "bottom_right_corner", "ne": "top_right_corner", "sw": "bottom_left_corner"}.get(part,
                                                                                                    "crosshair")
        try:
            self.cv.configure(cursor=cur)
        except tk.TclError:
            pass

    def nudge(self, dx, dy):
        if self.rect:
            self.rect = move_rect(self.rect, dx, dy, *self.img.size)
            self.draw()
        return "break"

    def select_all(self):
        w, h = self.img.size
        self.rect = fit_ratio((0, 0, w, h), self.ratio(), w, h) if self.ratio() else (0, 0, w, h)
        self.draw()
        return "break"

    def _ratio_changed(self):
        if self.rect:
            self.rect = fit_ratio(self.rect, self.ratio(), *self.img.size)
        self.draw()

    # ------------------------------------------------------------------ dessin
    def draw(self):
        cv = self.cv
        cw, ch = max(1, cv.winfo_width()), max(1, cv.winfo_height())
        w, h = self.img.size
        s = min(cw / w, ch / h)
        s = min(s, 4.0) if s > 1 else s
        dw, dh = max(1, int(w * s)), max(1, int(h * s))
        key = (dw, dh)
        if getattr(self, "_ph_key", None) != key:
            show = self.img.convert("RGBA")
            bg = Image.new("RGBA", show.size, (32, 32, 32, 255))          # transparence sur fond gris
            show = Image.alpha_composite(bg, show).convert("RGB")
            self._disp = show.resize((dw, dh), Image.LANCZOS if s < 1 else Image.NEAREST)
            self._ph = ImageTk.PhotoImage(self._disp)
            # hors sélection : image assombrie (calculée ici : le « stipple » de Tk ne marche pas partout)
            self._ph_dark = ImageTk.PhotoImage(self._disp.point(lambda v: v * 2 // 5))
            self._ph_key = key
        self.scale, self.ox, self.oy = s, (cw - dw) // 2, (ch - dh) // 2
        cv.delete("all")
        cv.create_image(self.ox, self.oy, image=self._ph_dark if self.rect else self._ph, anchor="nw")
        if self.rect:
            r0, r1 = [v * s for v in self.rect[:2]], [v * s for v in self.rect[2:]]
            bx = (int(r0[0]), int(r0[1]), max(int(r0[0]) + 1, int(round(r1[0]))), max(int(r0[1]) + 1, int(round(r1[1]))))
            self._ph_sel = ImageTk.PhotoImage(self._disp.crop(bx))
            cv.create_image(self.ox + bx[0], self.oy + bx[1], image=self._ph_sel, anchor="nw")
            x0, y0, x1, y1 = [v * s for v in self.rect]
            x0, x1, y0, y1 = x0 + self.ox, x1 + self.ox, y0 + self.oy, y1 + self.oy
            cv.create_rectangle(x0, y0, x1, y1, outline="white", width=1)
            cv.create_rectangle(x0, y0, x1, y1, outline="black", dash=(4, 4), width=1)
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            for hx, hy in ((x0, y0), (mx, y0), (x1, y0), (x1, my), (x1, y1), (mx, y1), (x0, y1), (x0, my)):
                cv.create_rectangle(hx - HANDLE / 2, hy - HANDLE / 2, hx + HANDLE / 2, hy + HANDLE / 2,
                                    fill="white", outline="black")
        self._update_state()

    def _update_state(self):
        tr = self.app._tr
        w, h = self.img.size
        if self.rect:
            x0, y0, x1, y1 = clamp(self.rect, w, h)
            txt = tr("Sélection : {0}×{1} pixels (à partir de {2}, {3})").format(x1 - x0, y1 - y0, x0, y0)
        else:
            txt = tr("Image : {0}×{1} pixels — aucune sélection").format(w, h)
            if self.undo_stack:
                txt += " " + tr("(copier, enregistrer, émettre : toute l'image modifiée)")
        self.lb_size.configure(text=txt)
        st = "normal" if (self.rect or self.undo_stack) else "disabled"
        for b in (self.b_copy, self.b_save, self.b_tx):
            b.configure(state=st)
        self.b_del.configure(state="normal" if self.rect else "disabled")
        self.b_undo.configure(state="normal" if self.undo_stack else "disabled")

    # ------------------------------------------------------------------ actions
    def _set_img(self, img):
        self.img = img
        self._ph_key = None                               # aperçu à recalculer

    def delete(self):
        """2.92 (G4OAX) : efface la partie choisie ; la sélection disparaît."""
        if self.rect:
            self.undo_stack.append(self.img)
            self._set_img(erase(self.img, self.rect))
            self.rect = None
            self.draw()
        return "break"

    def undo(self):
        if self.undo_stack:
            self._set_img(self.undo_stack.pop())
            self.draw()
        return "break"

    def copy(self):
        im = self.selection()
        if im is not None:
            self.app.copy_image(im)
        return "break"

    def save(self):
        im = self.selection()
        if im is not None:
            self.app.save_selection(im, parent=self)

    def to_tx(self):
        im = self.selection()
        if im is None:
            return
        if self.app.selection_to_tx(im):
            self.destroy()
