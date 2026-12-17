"""Galerie des dernières images reçues et envoyées (comme « 30 dernières Rx / TX » d'EZPix).

- GalleryStore : liste des images (fichier galerie.json dans le dossier des images reçues).
  Au premier lancement, les images déjà présentes dans le dossier sont reprises d'après
  leur nom (20261016_101245_DATAC1X_F4EMK.avif).
- GalleryView  : mosaïque de vignettes « de F4EMK », clic = afficher, double-clic = plein
  format, clic droit = menu.
"""
import json
import os
import re
import threading
import time
import tkinter as tk
from tkinter import ttk

from PIL import Image, ImageTk

import imgfmt

INDEX = "galerie.json"
SENT_DIR = "envoyees"
KEEP = 300                       # entrées gardées dans l'index (par sens)
IMG_EXT = (".avif", ".webp", ".jpg", ".jpeg", ".png", ".gif", ".svg")
DAY_DIR = re.compile(r"^\d{4}-\d{2}-\d{2}$")
NAME_RX = re.compile(r"^(\d{8})_(\d{6})_([A-Za-z0-9]+(?:-HYB)?)(_apercu)?(?:_(.+?))?$")


class GalleryStore:
    def __init__(self, folder):
        self.folder = folder
        self.items = []
        self.lock = threading.Lock()
        self.load()

    def _path(self):
        return os.path.join(self.folder, INDEX)

    def load(self):
        try:
            with open(self._path(), encoding="utf-8") as f:
                self.items = [e for e in json.load(f) if isinstance(e, dict)]
        except (OSError, ValueError):
            self.items = self.scan()
            self.save()

    def save(self):
        try:
            os.makedirs(self.folder, exist_ok=True)
            with self.lock:
                rx = [e for e in self.items if e.get("dir") == "rx"][:KEEP]
                tx = [e for e in self.items if e.get("dir") == "tx"][:KEEP]
                data = sorted(rx + tx, key=lambda e: -e.get("t", 0))
            tmp = self._path() + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=0, ensure_ascii=False)
            os.replace(tmp, self._path())
        except OSError:
            pass

    def scan(self):
        """Images déjà présentes (reçues avant cette version, et envoyées), y compris dans les
        sous-dossiers par jour (AAAA-MM-JJ) des versions 0.84 et suivantes."""
        out = []
        dirs = []
        for top, direction in ((self.folder, "rx"), (os.path.join(self.folder, SENT_DIR), "tx")):
            dirs.append((top, direction))
            try:
                dirs += [(os.path.join(top, n), direction) for n in sorted(os.listdir(top))
                         if DAY_DIR.match(n) and os.path.isdir(os.path.join(top, n))]
            except OSError:
                pass
        for d, direction in dirs:
            try:
                names = os.listdir(d)
            except OSError:
                continue
            stems = {}
            for n in names:
                stem, ext = os.path.splitext(n)
                if ext.lower() in IMG_EXT:
                    stems.setdefault(stem, []).append(ext)
            for stem, exts in stems.items():
                m = NAME_RX.match(stem)
                if not m or m.group(4) or (m.group(5) or "").startswith("texte"):
                    continue                               # aperçus et messages texte : non
                main = next((e for e in exts if e.lower() != ".png"), exts[0])
                path = os.path.join(d, stem + main)
                png = os.path.join(d, stem + ".png") if ".png" in [e.lower() for e in exts] else None
                try:
                    t = time.mktime(time.strptime(m.group(1) + m.group(2), "%Y%m%d%H%M%S"))
                    size = os.path.getsize(path)
                except (ValueError, OSError):
                    continue
                out.append({"t": t, "dir": direction, "call": (m.group(5) or "?").replace("-", "/")
                            if direction == "rx" else "", "mode": m.group(3), "file": path,
                            "png": png, "size": size})
        out.sort(key=lambda e: -e["t"])
        return out

    def add(self, entry):
        with self.lock:
            # même fichier (ex. renommé après l'identification de fin) : remplacé
            self.items = [e for e in self.items if e.get("file") != entry.get("file")]
            self.items.insert(0, entry)
        self.save()

    def update_file(self, old, new_file, new_png, call):
        with self.lock:
            for e in self.items:
                if e.get("file") == old:
                    e.update(file=new_file, png=new_png, call=call)
        self.save()

    def remove(self, entry):
        with self.lock:
            self.items = [e for e in self.items if e is not entry]
        self.save()

    def remove_many(self, entries):
        """2.43 (VK6ATI) : retire plusieurs images de la galerie (les fichiers restent). -> nombre."""
        ids = {id(e) for e in entries}
        with self.lock:
            n = len(self.items)
            self.items = [e for e in self.items if id(e) not in ids]
            n -= len(self.items)
        self.save()
        return n

    def count(self, direction):
        with self.lock:
            return sum(1 for e in self.items if e.get("dir") == direction)

    def clear_dir(self, direction):
        """2.43 (VK6ATI) : vide la galerie « reçues » ou « envoyées » (les fichiers restent). -> nombre."""
        with self.lock:
            n = len(self.items)
            self.items = [e for e in self.items if e.get("dir") != direction]
            n -= len(self.items)
        self.save()
        return n

    def latest(self, direction, n):
        with self.lock:
            return [e for e in self.items if e.get("dir") == direction
                    and os.path.exists(e.get("png") or e.get("file") or "")][:n]


class GalleryView(tk.Frame):
    TW, TH, CAP, GAP = 148, 111, 18, 6

    def __init__(self, master, app, tr):
        super().__init__(master, bg="black")
        self.app, self.tr = app, tr
        self.store = None
        self.v_dir = tk.StringVar(value="rx")
        self.v_n = tk.StringVar(value="30")
        self.thumbs = {}            # (chemin, date) -> PhotoImage
        self.anim_cache = {}        # 2.56 (VK6NJP) : (chemin, date) -> ([PhotoImage], [durées ms]) des GIF animés
        self._anims = []            # vignettes animées affichées : {"item", "frames", "durs", "k", "due"}
        self._anim_job = None
        self.shown = []
        self._job = None
        self._gen = 0
        self.sel = []               # 1.99 : images choisies (Ctrl+clic) pour l'envoi groupé (idée de VK6ATI)

        bar = tk.Frame(self, bg="black")
        bar.pack(fill="x", pady=(4, 2))
        self.btns = {}
        for d, label in (("rx", "Dernières reçues"), ("tx", "Dernières envoyées")):
            b = tk.Button(bar, text=label, relief="raised", bd=1, padx=8,
                          command=lambda d=d: self.set_dir(d))
            b.pack(side="left", padx=(6 if d == "rx" else 2, 0))
            self.btns[d] = b
        ttk.Combobox(bar, textvariable=self.v_n, values=["30", "60", "100"], width=4,
                     state="readonly").pack(side="left", padx=8)
        self.v_n.trace_add("write", lambda *a: self.refresh())
        tk.Button(bar, text="Dossier", relief="raised", bd=1, command=self._open_dir).pack(side="right", padx=6)
        self.lb_help = tk.Label(bar, text="Clic : afficher — Ctrl+clic : choisir — double-clic : plein format — "
                                          "clic droit : options",
                                bg="black", fg="white", font=("TkDefaultFont", 9, "bold"))
        self.lb_help.pack(side="left", padx=10)

        body = tk.Frame(self, bg="black")
        body.pack(fill="both", expand=True)
        self.cv = tk.Canvas(body, bg="#202020", highlightthickness=0)
        sb = ttk.Scrollbar(body, orient="vertical", command=self.cv.yview)
        self.cv.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.cv.pack(side="left", fill="both", expand=True)
        self.cv.bind("<Configure>", lambda e: self._layout_later())
        self.cv.bind("<MouseWheel>", lambda e: self.cv.yview_scroll(-1 if e.delta > 0 else 1, "units"))
        self.cv.bind("<Button-4>", lambda e: self.cv.yview_scroll(-1, "units"))
        self.cv.bind("<Button-5>", lambda e: self.cv.yview_scroll(1, "units"))
        self.cv.bind("<Button-3>", self._popup_bg)     # 2.43 : clic droit à côté des images
        self.lb_status = tk.Label(self, text="", bg="black", fg="#bbbbbb", anchor="w")
        self.lb_status.pack(fill="x", padx=6)
        self.menu = tk.Menu(self, tearoff=0)
        self.menu_bg = tk.Menu(self, tearoff=0)      # 2.45 : menu du fond, séparé de celui des images
        self._cols = 0
        self._paint_btns()

    # ------------------------------------------------------------------ données
    def set_store(self, store):
        self.store = store
        self.refresh()

    def set_dir(self, d):
        self.v_dir.set(d)
        self._paint_btns()
        self.refresh()

    def _paint_btns(self):
        for d, b in self.btns.items():
            on = d == self.v_dir.get()
            b.configure(bg="#2040ff" if on else "white", fg="white" if on else "black",
                        activebackground="#4060ff" if on else "#e6e6e6")

    def refresh(self):
        if self.store is None:
            return
        try:
            n = int(self.v_n.get())
        except ValueError:
            n = 30
        self.shown = self.store.latest(self.v_dir.get(), n)
        keys = {self._key(e) for e in self.shown}
        self.sel = [k for k in self.sel if k in keys]
        self._cols = 0
        self._layout()

    # ------------------------------------------------------------------ dessin
    def _layout_later(self):
        if self._job is not None:
            self.after_cancel(self._job)
        self._job = self.after(80, self._layout)

    def _layout(self):
        self._job = None
        W = max(self.cv.winfo_width(), self.TW + 2 * self.GAP)
        cols = max(1, (W - self.GAP) // (self.TW + self.GAP))
        self._cols = cols
        self._gen += 1
        gen = self._gen
        cv = self.cv
        cv.delete("all")
        self._anims = []
        if not self.shown:
            cv.create_text(W // 2, 60, fill="#bbbbbb", text=self.tr(
                "Aucune image reçue pour l'instant." if self.v_dir.get() == "rx"
                else "Aucune image envoyée pour l'instant."))
            cv.configure(scrollregion=(0, 0, W, 120))
            self.lb_status.configure(text="")
            return
        x0 = (W - cols * (self.TW + self.GAP) + self.GAP) // 2
        for i, e in enumerate(self.shown):
            r, c = divmod(i, cols)
            x = x0 + c * (self.TW + self.GAP)
            y = self.GAP + r * (self.TH + self.CAP + self.GAP)
            tag = f"t{i}"
            cv.create_rectangle(x, y, x + self.TW, y + self.TH, fill="#5a5a5a", outline="#5a5a5a", tags=(tag,))
            cap = self._caption(e)
            cv.create_rectangle(x, y + self.TH + 1, x + self.TW, y + self.TH + self.CAP, fill="black",
                                outline="#7a7a7a", tags=(tag,))
            cv.create_text(x + self.TW // 2, y + self.TH + self.CAP // 2 + 1, text=cap, fill="white",
                           font=("TkDefaultFont", 9), tags=(tag,))
            if self._key(e) in self.sel:
                self._mark(i, x, y)
            cv.tag_bind(tag, "<Button-1>", lambda ev, e=e: self._click(e))
            cv.tag_bind(tag, "<Control-Button-1>", lambda ev, e=e: self._toggle(e))
            cv.tag_bind(tag, "<Double-Button-1>", lambda ev, e=e: self._full(e))
            cv.tag_bind(tag, "<Button-3>", lambda ev, e=e: self._popup(ev, e))
            cv.tag_bind(tag, "<Enter>", lambda ev, e=e: self._hover(e))
        rows = (len(self.shown) + cols - 1) // cols
        cv.configure(scrollregion=(0, 0, W, self.GAP + rows * (self.TH + self.CAP + self.GAP)))
        self._x0 = x0
        self._status()
        self._load_thumbs(gen, x0, cols)

    def _caption(self, e):
        if e.get("dir") == "rx":
            return self.tr(f"de {e.get('call') or '?'}")
        return f"{e.get('mode', '')}  {time.strftime('%d/%m %H:%M', time.localtime(e.get('t', 0)))}"

    def _load_thumbs(self, gen, x0, cols, i=0):
        """Vignettes chargées petit à petit (l'interface reste fluide)."""
        if gen != self._gen or i >= len(self.shown):
            return
        e = self.shown[i]
        src = e.get("png") or e.get("file")
        try:
            r, c = divmod(i, cols)
            x = x0 + c * (self.TW + self.GAP)
            y = self.GAP + r * (self.TH + self.CAP + self.GAP)
            if self._add_anim(e, i, x, y):
                self.after(1, lambda: self._load_thumbs(gen, x0, cols, i + 1))
                return
            key = (src, os.path.getmtime(src))
            ph = self.thumbs.get(key)
            if ph is None:
                im = Image.open(src)
                im.draft("RGB", (self.TW * 2, self.TH * 2))
                if getattr(im, "n_frames", 1) == 1:
                    im = imgfmt.upright(im)         # photo de téléphone : dans le bon sens
                im = im.convert("RGB")
                im.thumbnail((self.TW, self.TH), Image.LANCZOS)
                ph = ImageTk.PhotoImage(im)
                if len(self.thumbs) > 400:
                    self.thumbs.clear()
                self.thumbs[key] = ph
            self.cv.create_image(x + self.TW // 2, y + self.TH // 2, image=ph, tags=(f"t{i}",))
            self.cv.tag_raise(f"s{i}")              # cadre de sélection au-dessus de la vignette
        except Exception:
            pass
        self.after(1, lambda: self._load_thumbs(gen, x0, cols, i + 1))

    # ------------------------------------------------------------------ GIF animés (2.56, VK6NJP)
    ANIM_MAX_FRAMES = 40            # images gardées par vignette (on en saute au-delà, durée conservée)
    ANIM_MAX_BYTES = 12_000_000     # GIF plus gros : vignette fixe
    ANIM_TICK_MS = 40

    def _gif_thumb_frames(self, path):
        """GIF animé -> ([PhotoImage à la taille vignette], [durées ms]) ; None si une seule image."""
        if os.path.getsize(path) > self.ANIM_MAX_BYTES:
            return None
        im = Image.open(path)
        n = getattr(im, "n_frames", 1)
        if n <= 1:
            return None
        step = max(1, -(-n // self.ANIM_MAX_FRAMES))
        frames, durs = [], []
        for k in range(n):
            im.seek(k)
            d = max(20, im.info.get("duration", 100) or 100)
            if k % step == 0:
                fr = im.convert("RGB")
                fr.thumbnail((self.TW, self.TH), Image.BILINEAR)
                frames.append(ImageTk.PhotoImage(fr))
                durs.append(d)
            else:
                durs[-1] += d
        return frames, durs

    def _add_anim(self, e, i, x, y):
        """Vignette d'un GIF animé : jouée en boucle (seulement à l'écran, onglet Galerie visible)."""
        path = e.get("file") or ""
        if not path.lower().endswith(".gif") or not os.path.exists(path):
            return False
        key = (path, os.path.getmtime(path))
        if key not in self.anim_cache:
            got = self._gif_thumb_frames(path)
            if len(self.anim_cache) > 60:
                self.anim_cache.clear()
            self.anim_cache[key] = got
        got = self.anim_cache[key]
        if not got:
            return False
        frames, durs = got
        item = self.cv.create_image(x + self.TW // 2, y + self.TH // 2, image=frames[0], tags=(f"t{i}",))
        self.cv.create_rectangle(x + 3, y + self.TH - 17, x + 31, y + self.TH - 3, fill="#c01f7a", outline="",
                                 tags=(f"t{i}",))
        self.cv.create_text(x + 17, y + self.TH - 10, text="GIF", fill="white", font=("TkDefaultFont", 8, "bold"),
                            tags=(f"t{i}",))
        self.cv.tag_raise(f"s{i}")
        self._anims.append({"item": item, "frames": frames, "durs": durs, "k": 0, "due": time.time() + durs[0] / 1000,
                            "y": y})
        if self._anim_job is None:
            self._anim_job = self.after(self.ANIM_TICK_MS, self._anim_tick)
        return True

    def _anim_tick(self):
        self._anim_job = None
        if not self._anims:
            return
        try:
            visible = self.winfo_viewable()
        except tk.TclError:
            return
        if visible:
            now = time.time()
            top = self.cv.canvasy(0)
            bottom = top + self.cv.winfo_height()
            for a in self._anims:
                if now < a["due"] or a["y"] + self.TH < top or a["y"] > bottom:
                    continue
                a["k"] = (a["k"] + 1) % len(a["frames"])
                a["due"] = now + a["durs"][a["k"]] / 1000
                try:
                    self.cv.itemconfigure(a["item"], image=a["frames"][a["k"]])
                except tk.TclError:
                    pass
        self._anim_job = self.after(self.ANIM_TICK_MS if visible else 500, self._anim_tick)

    # ------------------------------------------------------------------ sélection (envoi groupé)
    @staticmethod
    def _key(e):
        return (e.get("file") or "", e.get("t", 0))

    def _mark(self, i, x, y):
        self.cv.create_rectangle(x - 3, y - 3, x + self.TW + 3, y + self.TH + self.CAP + 3, outline="#ffb000",
                                 width=4, tags=(f"s{i}", "sel", f"t{i}"))
        self.cv.create_text(x + self.TW - 12, y + 12, text="✔", fill="#ffb000", font=("TkDefaultFont", 14, "bold"),
                            tags=(f"s{i}", "sel", f"t{i}"))

    def _status(self):
        n = len(self.shown)
        txt = self.tr(f"{n} images") if n != 1 else self.tr("1 image")
        if self.sel:
            k = len(self.sel)
            txt += "   —   " + (self.tr(f"{k} images choisies : clic droit pour les envoyer") if k > 1
                                else self.tr("1 image choisie (Ctrl+clic pour en ajouter)"))
        self.lb_status.configure(text=txt)

    def _toggle(self, e):
        k = self._key(e)
        if k in self.sel:
            self.sel.remove(k)
        else:
            self.sel.append(k)
        self._layout()
        return "break"

    def selected(self):
        """Images choisies, de la plus ancienne à la plus récente (ordre d'envoi)."""
        by = {self._key(e): e for e in self.shown}
        return sorted((by[k] for k in self.sel if k in by), key=lambda e: e.get("t", 0))

    def select_all(self):
        self.sel = [self._key(e) for e in self.shown]
        self._layout()

    def clear_selection(self):
        self.sel = []
        self._layout()

    def _send_selection(self):
        items = self.selected()
        if items and self.app.gallery_send_batch(items):
            self.clear_selection()

    # ------------------------------------------------------------------ actions
    def _hover(self, e):
        t = time.strftime("%d/%m/%Y %H:%M", time.localtime(e.get("t", 0)))
        who = (self.tr("de") + f" {e.get('call') or '?'}   —   ") if e.get("dir") == "rx" else ""
        self.lb_status.configure(text=f"{who}{t}   —   {e.get('mode', '')}   —   "
                                      f"{(e.get('size') or 0) / 1000:.1f} K   —   {os.path.basename(e.get('file') or '')}")

    # 2.39 (signalé par BH2RMX) : le clic affichait l'image tout de suite et passait à l'onglet RX ;
    # la galerie disparaissait avant le 2e clic : le double-clic ne marchait jamais. Le clic attend
    # maintenant un court instant : un 2e clic dans ce délai ouvre l'image en plein format.
    DCLICK_MS = 300

    def _cancel_click(self):
        job = getattr(self, "_click_job", None)
        self._click_job = None
        if job:
            try:
                self.cv.after_cancel(job)
            except tk.TclError:
                pass

    def _click(self, e):
        self._cancel_click()

        def show():
            self._click_job = None
            self.app.gallery_show(e)
        self._click_job = self.cv.after(self.DCLICK_MS, show)

    def _full(self, e):
        self._cancel_click()                       # double-clic : plein format seulement
        self.app.gallery_full(e)

    def _popup(self, ev, e):
        self._img_click = getattr(ev, "serial", None)    # 2.45 : le menu du fond ne s'ouvrira pas
        m = self.menu
        m.delete(0, "end")
        if self.sel:
            k = len(self.selected())
            m.add_command(label=self.tr(f"Envoyer les {k} images choisies, l'une après l'autre") if k > 1
                          else self.tr("Envoyer l'image choisie"), command=self._send_selection)
            m.add_command(label=self.tr("Annuler le choix des images"), command=self.clear_selection)
        m.add_command(label=self.tr("Choisir toutes les images affichées (envoi groupé)"), command=self.select_all)
        m.add_separator()
        m.add_command(label=self.tr("Afficher dans l'onglet RX"), command=lambda: self.app.gallery_show(e))
        m.add_command(label=self.tr("Ouvrir en plein format"), command=lambda: self._full(e))
        m.add_command(label=self.tr("Copier l'image"), command=lambda: self.app.gallery_copy(e))
        m.add_command(label=self.tr("Sélectionner une partie (copier / émettre)…"),     # 2.86 (G4OAX)
                      command=lambda: self.app.gallery_crop(e))
        m.add_command(label=self.tr("Renvoyer cette image (onglet TX)"), command=lambda: self.app.gallery_to_tx(e))
        if e.get("dir") == "rx":
            m.add_command(label=self.tr("Répondre avec cette image (incrustée dans mon image TX)"),
                          command=lambda: self.app.set_pip(e))
            m.add_command(label=self.tr("Ajouter cette image à mon image TX (plusieurs incrustations)"),
                          command=lambda: self.app.set_pip(e, add=True))
        if e.get("dir") == "rx" and e.get("call") not in (None, "", "?"):
            m.add_command(label=self.tr(f"Voir {e['call']} sur la carte"), command=lambda: self.app.show_map(e["call"]))
        m.add_separator()
        m.add_command(label=self.tr("Ouvrir le dossier"), command=lambda: self.app.gallery_folder(e))
        m.add_command(label=self.tr("Retirer de la galerie"), command=lambda: self._remove(e))
        self._add_clear_items(m)
        try:
            m.tk_popup(ev.x_root, ev.y_root)
        finally:
            m.grab_release()

    def _remove(self, e):
        self.store.remove(e)
        self.refresh()

    # 2.43 (demande de VK6ATI) : retirer plusieurs images, ou vider la galerie d'un coup
    def _add_clear_items(self, m):
        k = len(self.selected())
        if k > 1:
            m.add_command(label=self.tr(f"Retirer les {k} images choisies de la galerie"),
                          command=self._remove_selection)
        name = self.tr("Dernières reçues") if self.v_dir.get() == "rx" else self.tr("Dernières envoyées")
        m.add_command(label=self.tr("Vider la galerie") + f" ({name})…", command=self._clear_dir,
                      state="normal" if self.store and self.store.count(self.v_dir.get()) else "disabled")

    def _on_image(self, ev):
        """2.45 : le clic était-il sur une image ? D'après la place de la souris AU MOMENT du clic (sous
        Windows, le menu de l'image bloque jusqu'au choix : ensuite la souris n'est plus sur l'image)."""
        if getattr(ev, "serial", None) is not None and ev.serial == getattr(self, "_img_click", None):
            return True                             # même clic que le menu de l'image
        try:
            x, y = self.cv.canvasx(ev.x), self.cv.canvasy(ev.y)
            items = self.cv.find_overlapping(x, y, x, y)
        except (tk.TclError, AttributeError, TypeError):
            return False
        return any(re.fullmatch(r"t\d+", t) for i in items for t in self.cv.gettags(i))

    def _popup_bg(self, ev):
        """Clic droit sur le fond de la galerie (pas sur une image)."""
        if self._on_image(ev):
            return                                  # sur une image : son propre menu
        m = self.menu_bg
        m.delete(0, "end")
        m.add_command(label=self.tr("Choisir toutes les images affichées (envoi groupé)"), command=self.select_all)
        if self.sel:
            m.add_command(label=self.tr("Annuler le choix des images"), command=self.clear_selection)
        m.add_separator()
        self._add_clear_items(m)
        try:
            m.tk_popup(ev.x_root, ev.y_root)
        finally:
            m.grab_release()

    def _remove_selection(self):
        n = self.store.remove_many(self.selected())
        self.sel = []
        self.refresh()
        return n

    def _clear_dir(self, ask=True):
        if self.store is None:
            return 0
        d = self.v_dir.get()
        n = self.store.count(d)
        if not n:
            return 0
        if ask:
            from tkinter import messagebox
            if not messagebox.askyesno(self.tr("Galerie"),
                                       self.tr(f"Retirer les {n} images de la galerie ?") + "\n\n"
                                       + self.tr("Les fichiers restent dans le dossier (bouton « Dossier »)."),
                                       parent=self):
                return 0
        n = self.store.clear_dir(d)
        self.sel = []
        self.refresh()
        return n

    def _open_dir(self):
        d = self.store.folder if self.store else None
        if d and self.v_dir.get() == "tx":
            d = os.path.join(d, SENT_DIR)
        if d:
            self.app.open_path(d)
