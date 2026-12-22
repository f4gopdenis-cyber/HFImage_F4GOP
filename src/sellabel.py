"""2.99 (VK6ATI) : étiquette dont le texte se sélectionne à la souris et se copie.

Une case de saisie en lecture seule, sans cadre, qui se présente comme un « Label » au reste du programme :
même option « text » (traduction de l'interface), mêmes couleurs (ambiances), et Ctrl+V y colle sur l'image TX
puisqu'on ne peut rien y écrire."""
import tkinter as tk


class SelLabel(tk.Entry):
    def __init__(self, master, text="", bg="white", font=None):
        self._text = tk.StringVar(master, value=text)
        super().__init__(master, textvariable=self._text, state="readonly", width=0, bd=0, relief="flat",
                         highlightthickness=0, bg=bg, readonlybackground=bg, font=font, cursor="xterm",
                         exportselection=False)
        for seq in ("<Control-a>", "<Control-A>"):
            self.bind(seq, self.select_all)

    def winfo_class(self):
        return "Label"

    def keys(self):
        return [k for k in super().keys() if k != "readonlybackground"]      # suit toujours « background »

    def configure(self, cnf=None, **kw):
        if cnf is None and not kw:
            return super().configure()
        if isinstance(cnf, str):
            return super().configure(cnf)
        kw = {**(cnf or {}), **kw}
        if "text" in kw:
            self.selection_clear()
            self._text.set(kw.pop("text"))
        bg = kw.get("background", kw.get("bg"))
        if bg is not None:
            kw["readonlybackground"] = bg
        return super().configure(**kw) if kw else None

    config = configure

    def cget(self, key):
        return self._text.get() if key == "text" else super().cget(key)

    def select_all(self, _e=None):
        self.focus_set()
        self.select_range(0, "end")
        return "break"

    def selected(self):
        """Partie sélectionnée ("" : rien)."""
        return self.selection_get_text() if self.selection_present() else ""

    def selection_get_text(self):
        return self._text.get()[self.index("sel.first"):self.index("sel.last")]
