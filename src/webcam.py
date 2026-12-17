"""HFImage 2.78 : photo avec la webcam -> onglet TX (comme TxPix 0.48).

OpenCV (cv2) vient de camlib : téléchargé à la demande, chargé seulement à l'ouverture de cette
fenêtre. La caméra est lue dans une tâche à part ; l'aperçu (~12 images/s, en petit) se met en
pause pendant une émission. La caméra est libérée à la fermeture.
"""
import os
import sys
import threading
import time
import tkinter as tk
from tkinter import ttk

from PIL import Image, ImageDraw, ImageFont

from i18n import tr

PREVIEW = (640, 360)
RESOLUTIONS = {"640 × 480": (640, 480), "1280 × 720": (1280, 720), "1920 × 1080": (1920, 1080)}
MAX_CAMS = 5


def _font(size):
    for f in ("arialbd.ttf", "DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            continue
    return ImageFont.load_default()


def _open(cv2, idx):
    """Ouvre la caméra idx (DirectShow sous Windows : démarrage rapide)."""
    if sys.platform.startswith("win"):
        cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW)
        if cap is not None and cap.isOpened():
            return cap
        cap = cv2.VideoCapture(idx, cv2.CAP_MSMF)
    else:
        cap = cv2.VideoCapture(idx)
    return cap if cap is not None and cap.isOpened() else None


class WebcamWindow(tk.Toplevel):
    def __init__(self, app, cv2, photo_dir, source=None):
        super().__init__(app)
        self.app, self.cv2, self.photo_dir = app, cv2, photo_dir
        self.conf = app.conf
        # 2.87 : source="livecam" -> même fenêtre, pour la caméra de LiveCam (caméra choisie gardée à part)
        self.source = source
        self.k_idx = "livecam_cam_index" if source == "livecam" else "cam_index"
        self.title(tr("HFImage — LiveCam") if source == "livecam" else tr("HFImage — Webcam"))
        self.transient(app)
        self.resizable(False, False)
        self.cams = []
        self.frame = None              # dernière image de la caméra (BGR, numpy)
        self.prev = None               # aperçu prêt à afficher (PIL)
        self.still = None              # photo prise (PIL, RGB, à l'endroit)
        self.lock = threading.Lock()
        self.run = False
        self.count = 0
        self.thread = None
        self._ph = None
        self._msg = None

        top = ttk.Frame(self, padding=(10, 8, 10, 4))
        top.pack(fill="x")
        ttk.Label(top, text=tr("Caméra")).pack(side="left")
        self.v_cam = tk.StringVar(value=tr("Recherche des caméras…"))
        self.cb_cam = ttk.Combobox(top, textvariable=self.v_cam, width=16, state="readonly",
                                   values=[self.v_cam.get()])
        self.cb_cam.pack(side="left", padx=6)
        self.cb_cam.bind("<<ComboboxSelected>>", lambda e: self._restart())
        self.v_res = tk.StringVar(value=self.conf.get("cam_res", "1280 × 720"))
        cb = ttk.Combobox(top, textvariable=self.v_res, values=list(RESOLUTIONS), width=11, state="readonly")
        cb.pack(side="left", padx=4)
        cb.bind("<<ComboboxSelected>>", lambda e: self._restart())
        self.v_mirror = tk.BooleanVar(value=bool(self.conf.get("cam_mirror", True)))
        ttk.Checkbutton(top, text=tr("Effet miroir"), variable=self.v_mirror).pack(side="right")

        self.view = tk.Label(self, text=tr("Ouverture de la caméra…"), bg="#1d2128", fg="#c8ced6",
                             wraplength=PREVIEW[0] - 40, compound="center")
        # largeur / hauteur en pixels : une image vide de cette taille fixe le cadre
        self._blank = tk.PhotoImage(width=PREVIEW[0], height=PREVIEW[1])
        self.view.configure(image=self._blank, width=PREVIEW[0], height=PREVIEW[1])
        self.view.pack(padx=10, pady=4)

        opt = ttk.Frame(self, padding=(10, 2))
        opt.pack(fill="x")
        self.v_count = tk.BooleanVar(value=bool(self.conf.get("cam_count", True)))
        ttk.Checkbutton(opt, text=tr("Compte à rebours 3 s"), variable=self.v_count).pack(side="left")
        ttk.Label(opt, text=tr("La photo va dans l'onglet TX ; elle est aussi enregistrée dans le dossier LiveCam.")
                  if source == "livecam" else
                  tr("La photo va dans l'onglet TX ; elle est aussi enregistrée dans le dossier Webcam."),
                  foreground="#666").pack(side="right")

        bt = ttk.Frame(self, padding=(10, 6, 10, 10))
        bt.pack(fill="x")
        self.b_take = ttk.Button(bt, text=tr("Prendre la photo"), command=self.take)
        self.b_use = ttk.Button(bt, text="✓  " + tr("Utiliser cette photo"), command=self.use)
        self.b_again = ttk.Button(bt, text="↺  " + tr("Reprendre"), command=self.again)
        ttk.Button(bt, text=tr("Annuler"), command=self.close).pack(side="right")
        self.b_take.pack(side="left")
        self.b_take.state(["disabled"])
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.bind("<Escape>", lambda e: self.close())
        self.after(50, self._search)

    def alive(self):
        try:
            return bool(self.winfo_exists())
        except tk.TclError:
            return False

    # ------------------------------------------------------------------ caméra
    def _search(self):
        """Cherche les caméras dans une tâche à part (peut prendre 1 à 3 s)."""
        cv2 = self.cv2
        try:
            cv2.setLogLevel(0)
        except Exception:
            pass

        def work():
            found = []
            for i in range(MAX_CAMS):
                cap = _open(cv2, i)
                if cap is None:
                    continue
                ok = cap.read()[0]
                cap.release()
                if ok:
                    found.append(i)
            self._msg = ("found", found)                 # lu par _poll (pas d'appel Tk hors du fil principal)
        threading.Thread(target=work, daemon=True, name="webcam-recherche").start()
        self._poll()

    def _poll(self):
        """Messages des tâches de fond -> interface (Tk n'est appelé que depuis le fil principal)."""
        if not self.alive():
            return
        m, self._msg = self._msg, None
        if m is not None:
            if m[0] == "found":
                self._cams_found(m[1])
            elif m[0] == "fail":
                self._fail(m[1])
        self.after(100, self._poll)

    def _cams_found(self, found):
        if not self.alive():
            return
        if not found:
            self._fail(tr("Aucune webcam trouvée. Vérifiez qu'elle est branchée et qu'aucun autre "
                          "programme ne l'utilise (Windows : Paramètres → Confidentialité → Caméra)."))
            return
        self.cams = found
        names = [tr("Caméra {0}").format(n + 1) for n in range(len(found))]
        self.cb_cam.configure(values=names)
        last = int(self.conf.get(self.k_idx, found[-1] if self.source == "livecam" else 0))
        self.v_cam.set(names[found.index(last)] if last in found else names[0])
        self._restart()

    def _fail(self, txt):
        self.view.configure(text=txt, image=self._blank)
        self.b_take.state(["disabled"])

    def _cam_index(self):
        names = list(self.cb_cam.cget("values"))
        v = self.v_cam.get()
        if v in names and len(names) == len(self.cams):
            return self.cams[names.index(v)]
        return self.cams[0] if self.cams else 0

    def _restart(self):
        """(Ré)ouvre la caméra choisie à la résolution choisie."""
        if not self.cams:
            return
        self._stop()
        idx = self._cam_index()
        w, h = RESOLUTIONS.get(self.v_res.get(), (1280, 720))
        self.conf[self.k_idx] = idx
        self.conf["cam_res"] = self.v_res.get()
        self.still = None
        self._show_buttons(False)
        self.run = True
        self.mirror_now = bool(self.v_mirror.get())
        cv2 = self.cv2

        def reader():
            cap = _open(cv2, idx)
            if cap is None:
                self._msg = ("fail", tr("La caméra ne s'ouvre pas (déjà utilisée par un autre programme ?)."))
                return
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, w)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, h)
            while self.run:
                ok, fr = cap.read()
                if not ok:
                    time.sleep(0.05)
                    continue
                h0, w0 = fr.shape[:2]
                k = min(PREVIEW[0] / w0, PREVIEW[1] / h0)
                small = cv2.resize(fr, (max(1, int(w0 * k)), max(1, int(h0 * k))), interpolation=cv2.INTER_AREA)
                if self.mirror_now:
                    small = cv2.flip(small, 1)
                prev = Image.fromarray(cv2.cvtColor(small, cv2.COLOR_BGR2RGB))
                with self.lock:
                    self.frame, self.prev = fr, prev
            cap.release()
        self.thread = threading.Thread(target=reader, daemon=True, name="webcam")
        self.thread.start()
        self.b_take.state(["!disabled"])
        self._tick()

    def _stop(self):
        self.run = False
        t = self.thread
        if t is not None and t.is_alive():
            t.join(timeout=1.5)
        with self.lock:
            self.frame = None

    # ------------------------------------------------------------------ aperçu
    def _tick(self):
        """Aperçu (en pause pendant une émission ou quand une photo est prise)."""
        if not self.run or not self.alive():
            return
        self.mirror_now = bool(self.v_mirror.get())
        if self.still is None and not getattr(self.app, "tx_busy", False):
            with self.lock:
                im, self.prev = self.prev, None
            if im is not None:
                d = ImageDraw.Draw(im)
                d.ellipse((12, 12, 26, 26), fill=(230, 40, 40))
                d.text((32, 9), tr("EN DIRECT"), fill="white", font=_font(14))
                if self.count:
                    cx, cy = im.width // 2, im.height // 2
                    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
                    ImageDraw.Draw(ov).ellipse((cx - 55, cy - 55, cx + 55, cy + 55), fill=(0, 0, 0, 140))
                    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
                    ImageDraw.Draw(im).text((cx, cy), str(self.count), fill="white", font=_font(70), anchor="mm")
                self._set(im)
        self.after(80, self._tick)

    def _set(self, im):
        """Affiche im dans le cadre (image Tk réutilisée tant que la taille ne change pas)."""
        from PIL import ImageTk
        bg = Image.new("RGB", PREVIEW, (29, 33, 40))
        bg.paste(im, ((PREVIEW[0] - im.width) // 2, (PREVIEW[1] - im.height) // 2))
        if self._ph is None:
            self._ph = ImageTk.PhotoImage(bg)
            self.view.configure(image=self._ph, text="")
        else:
            self._ph.paste(bg)

    # ------------------------------------------------------------------ boutons
    def _show_buttons(self, taken):
        for b in (self.b_take, self.b_use, self.b_again):
            b.pack_forget()
        if taken:
            self.b_use.pack(side="left")
            self.b_again.pack(side="left", padx=8)
        else:
            self.b_take.pack(side="left")

    def take(self):
        if self.frame is None:
            return
        self.conf["cam_count"] = bool(self.v_count.get())
        self.conf["cam_mirror"] = bool(self.v_mirror.get())
        if self.v_count.get() and not self.count:
            self.b_take.state(["disabled"])
            self.count = 3
            self.after(1000, self._countdown)
        elif not self.count:
            self._snap()

    def _countdown(self):
        if not self.alive():
            return
        self.count -= 1
        if self.count > 0:
            self.after(1000, self._countdown)
        else:
            self.b_take.state(["!disabled"])
            self._snap()

    def _snap(self):
        with self.lock:
            fr = self.frame
        if fr is None:
            return
        self.still = Image.fromarray(fr[:, :, ::-1].copy())   # pleine résolution, jamais en miroir
        im = self.still.copy()
        im.thumbnail(PREVIEW)
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, im.width - 1, im.height - 1), outline=(47, 191, 113), width=4)
        d.text((12, 9), tr("PHOTO PRISE"), fill=(47, 191, 113), font=_font(14))
        self._set(im)
        self._show_buttons(True)

    def again(self):
        self.still = None
        self._show_buttons(False)

    def use(self):
        if self.still is None:
            return
        os.makedirs(self.photo_dir, exist_ok=True)
        p = os.path.join(self.photo_dir, time.strftime(("livecam" if self.source == "livecam" else "webcam") +
                                                       "_%Y%m%d_%H%M%S.jpg"))
        try:
            self.still.save(p, "JPEG", quality=92)
        except OSError as e:
            self._fail(tr("Photo non enregistrée : {0}").format(e))
            return
        app = self.app
        self.close()
        app.load_image(p)
        try:
            app.show_tab("tx")
        except Exception:
            pass
        if self.source == "livecam":
            app.log(tr("Photo de LiveCam : {0}").format(os.path.basename(p)))
        else:
            app.log(tr("Photo de la webcam : {0}").format(os.path.basename(p)))

    def close(self):
        self._stop()
        try:
            self.app._save_conf_file()
        except Exception:
            pass
        self.destroy()
