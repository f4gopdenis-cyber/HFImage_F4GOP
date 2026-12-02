"""Carte des stations (façon « Digi-Sites » d'EasyPal).

Fond de carte dessiné par le programme à partir de Natural Earth (domaine public) :
pays en couleurs pastel, frontières, lacs, villes, méridiens/parallèles. Notre station
(étiquette blanche) et les stations qui ont reçu l'image (étiquettes vertes, reliées à
nous par un trait), placées d'après leur locator.

Projection équirectangulaire corrigée par cos(latitude du centre) : simple et fidèle
à l'échelle d'un continent ; trajets en arc de grand cercle.
"""
import json
import math
import os
import sys
import zlib

from PIL import Image, ImageDraw, ImageFont

_DATA = None

OCEAN = (190, 226, 247)
BORDER = (110, 110, 110)
LAKE = (170, 214, 242)
GRID = (150, 190, 215)
# couleurs « carte politique » (MAPCOLOR7 de Natural Earth : pays voisins différents)
PALETTE = {1: (247, 214, 222), 2: (214, 238, 198), 3: (251, 240, 180), 4: (253, 214, 178),
           5: (222, 214, 240), 6: (250, 226, 200), 7: (205, 232, 222)}
# 2.29 : style « carte illustrée » (d'après M7WUV) : couleurs vives, étiquettes arrondies, titre
PALETTE_VIF = {1: (255, 146, 64), 2: (76, 196, 92), 3: (250, 206, 64), 4: (70, 140, 230),
               5: (176, 98, 220), 6: (238, 98, 132), 7: (58, 192, 196)}
OCEAN_VIF, LAKE_VIF = (24, 52, 102), (34, 70, 128)
GREEN = (51, 214, 51)
LINE = (20, 140, 20)

# vues prédéfinies : (centre lon, centre lat, largeur en degrés de longitude)
VIEWS = {
    "Europe": (14.0, 52.0, 70.0),
    "France": (2.5, 46.6, 17.0),
    "Monde": (10.0, 20.0, 360.0),
    "Amérique du Nord": (-95.0, 45.0, 90.0),
    "Atlantique Nord": (-35.0, 45.0, 120.0),
    "Asie": (100.0, 35.0, 110.0),
    "Océanie": (145.0, -25.0, 80.0),
}

# 2.30 (BH2RMX) : à l'ouverture, la carte montre la région de notre station
# (nom de la vue, lat min, lat max, lon min, lon max)
HOME_REGIONS = (("Europe", 30, 75, -30, 60), ("Asie", -12, 75, 60, 180),
                ("Océanie", -50, -12, 100, 180), ("Amérique du Nord", 10, 75, -170, -50))


def home_region(pos):
    """Région (nom de vue) qui contient la position (lat, lon), ou None."""
    if not pos:
        return None
    lat, lon = pos[0], pos[1]
    for name, la0, la1, lo0, lo1 in HOME_REGIONS:
        if la0 <= lat <= la1 and lo0 <= lon <= lo1:
            return name
    return None


def _font(size, bold=False):
    import i18n
    names = list(i18n.cjk_fonts(bold)) + (["arialbd.ttf", "DejaVuSans-Bold.ttf"] if bold
                                          else ["arial.ttf", "DejaVuSans.ttf"])
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            pass
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def load():
    global _DATA
    if _DATA is None:
        here = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
        with open(os.path.join(here, "carte.bin"), "rb") as f:
            _DATA = json.loads(zlib.decompress(f.read()))
        # décodage des contours (deltas en centièmes de degré)
        def dec(r):
            x, y = r[0], r[1]
            pts = [(x / 100, y / 100)]
            for i in range(2, len(r), 2):
                x += r[i]
                y += r[i + 1]
                pts.append((x / 100, y / 100))
            return pts
        for c in _DATA["countries"]:
            c["r"] = [dec(r) for r in c["r"]]
            xs = [p[0] for r in c["r"] for p in r]
            ys = [p[1] for r in c["r"] for p in r]
            c["bb"] = (min(xs), min(ys), max(xs), max(ys)) if xs else (0, 0, 0, 0)
        _DATA["lakes"] = [dec(r) for r in _DATA["lakes"]]
    return _DATA


def distance_km(a, b):
    """Distance orthodromique entre deux (lat, lon)."""
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371.0 * 2 * math.asin(min(1.0, math.sqrt(h)))


def bearing(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    y = math.sin(lo2 - lo1) * math.cos(la2)
    x = math.cos(la1) * math.sin(la2) - math.sin(la1) * math.cos(la2) * math.cos(lo2 - lo1)
    return (math.degrees(math.atan2(y, x)) + 360) % 360


# couleur du trait et du cadre selon le report reçu (dB)
REPORT_COLORS = ((5, (20, 130, 20), "+5 dB et plus"), (0, (110, 190, 50), "0 à +4 dB"),
                 (-10, (235, 145, 25), "-10 à -1 dB"), (None, (215, 45, 35), "moins de -10 dB"))
NO_REPORT = (90, 130, 90)


def report_color(rep):
    if rep is None:
        return NO_REPORT
    for lim, col, _ in REPORT_COLORS:
        if lim is None or rep >= lim:
            return col
    return REPORT_COLORS[-1][1]


LABEL_GAP = 3          # espace minimal entre deux étiquettes (pixels)


def _place_labels(items, W, H, avoid=(), gap=LABEL_GAP):
    """Place les étiquettes sans chevauchement. items : [(px, py, w, h)] -> [(bx, by)].
    Essaie 8 positions autour du point, puis de plus en plus loin (avec un trait de rappel).
    gap : espace gardé libre entre les étiquettes et autour des points des stations."""
    boxes = [(x - 8, y - 8, x + 8, y + 8) for x, y in avoid]
    out = []

    def free(b):
        return (b[0] >= 0 and b[1] >= 0 and b[2] <= W and b[3] <= H and
                all(b[2] + gap < o[0] or b[0] - gap > o[2] or b[3] + gap < o[1] or b[1] - gap > o[3]
                    for o in boxes))
    for px, py, w, h in items:
        pos = None
        for dist in (9, 22, 40, 62, 90, 120):
            for dx, dy in ((1, 0), (-1, 0), (0, -1), (0, 1), (1, -1), (-1, -1), (1, 1), (-1, 1)):
                bx = px + dx * dist + (0 if dx > 0 else (-w if dx < 0 else -w / 2))
                by = py + dy * (dist * 0.6 + (h / 2 if dy else 0)) - (h / 2 if dy == 0 else (h if dy < 0 else 0))
                if free((bx, by, bx + w, by + h)):
                    pos = (bx, by)
                    break
            if pos:
                break
        if pos is None:                                   # pas de place : à droite du point
            pos = (px + 9, py - h / 2)
        boxes.append((pos[0], pos[1], pos[0] + w, pos[1] + h))
        out.append(pos)
    return out


def _great_circle(a, b, n=48):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    d = 2 * math.asin(min(1.0, math.sqrt(math.sin((la2 - la1) / 2) ** 2 +
                                         math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2)))
    if d < 1e-9:
        return [a, b]
    pts = []
    for i in range(n + 1):
        f = i / n
        A = math.sin((1 - f) * d) / math.sin(d)
        B = math.sin(f * d) / math.sin(d)
        x = A * math.cos(la1) * math.cos(lo1) + B * math.cos(la2) * math.cos(lo2)
        y = A * math.cos(la1) * math.sin(lo1) + B * math.cos(la2) * math.sin(lo2)
        z = A * math.sin(la1) + B * math.sin(la2)
        pts.append((math.degrees(math.atan2(z, math.hypot(x, y))), math.degrees(math.atan2(y, x))))
    return pts


class View:
    """Centre (lon, lat) + échelle (pixels par degré de longitude)."""

    def __init__(self, lon, lat, span_deg, w, h):
        self.lon, self.lat, self.w, self.h = lon, lat, w, h
        self.ppd = w / span_deg
        self._k = max(0.2, math.cos(math.radians(max(-70, min(70, lat)))))

    @property
    def kx(self):
        return self.ppd

    def xy(self, lon, lat, wrap=True):
        dl = lon - self.lon
        if wrap:
            if dl > 180:
                dl -= 360
            elif dl < -180:
                dl += 360
        return (self.w / 2 + dl * self.ppd, self.h / 2 - (lat - self.lat) * self.ppd / self._k)

    def lonlat(self, x, y):
        return (self.lon + (x - self.w / 2) / self.ppd, self.lat - (y - self.h / 2) * self._k / self.ppd)

    def span(self):
        return self.w / self.ppd

    def bbox(self):
        lo0, la1 = self.lonlat(0, 0)
        lo1, la0 = self.lonlat(self.w, self.h)
        return lo0, la0, lo1, la1


def fit_view(points, w, h, margin=0.25, min_span=8.0):
    """Vue qui contient tous les points (lat, lon)."""
    lats = [p[0] for p in points]
    lons = [p[1] for p in points]
    lat = (min(lats) + max(lats)) / 2
    lon = (min(lons) + max(lons)) / 2
    k = max(0.2, math.cos(math.radians(lat)))
    span_x = (max(lons) - min(lons)) * (1 + 2 * margin)
    span_y = (max(lats) - min(lats)) * (1 + 2 * margin) / k * (w / h)
    return View(lon, lat, min(360.0, max(min_span, span_x, span_y)), w, h)


def render(view, stations=(), me=None, lang="fr", show_lines=True, tr=lambda s: s, vivid=False):
    """-> image PIL de la carte.
    stations : [{"call", "pos": (lat, lon), "ok": bool, "info": str}] ; me : idem pour nous.
    vivid (2.29) : « carte illustrée » (couleurs vives, étiquettes arrondies, titre)."""
    d_ = load()
    W, H = view.w, view.h
    img = Image.new("RGB", (W, H), OCEAN_VIF if vivid else OCEAN)
    g = ImageDraw.Draw(img)
    lo0, la0, lo1, la1 = view.bbox()

    def shifts(bb):
        """Décalages de ±360° pour lesquels ce contour est dans la vue (aucun : invisible)."""
        if bb[3] < la0 - 1 or bb[1] > la1 + 1:
            return []
        return [k for k in (-360, 0, 360)
                if not (bb[2] + k < lo0 - 1 or bb[0] + k > lo1 + 1)]

    def rings_of(rings, bb):
        # contours projetés sans « repli » point par point (sinon traits parasites
        # le long de la ligne de changement de date), répétés à ±360° si besoin
        for k in shifts(bb):
            for r in rings:
                pts = [view.xy(x + k, y, wrap=False) for x, y in r]
                if len(pts) > 2:
                    yield pts

    # pays
    for c in d_["countries"]:
        col = (PALETTE_VIF if vivid else PALETTE).get(c["c"], (240, 236, 220))
        for pts in rings_of(c["r"], c["bb"]):
            g.polygon(pts, fill=col)
    for r in d_["lakes"]:
        xs, ys = [p[0] for p in r], [p[1] for p in r]
        for pts in rings_of([r], (min(xs), min(ys), max(xs), max(ys))):
            g.polygon(pts, fill=LAKE_VIF if vivid else LAKE)
    for c in d_["countries"]:
        for pts in rings_of(c["r"], c["bb"]):
            g.line(pts + [pts[0]], fill=(250, 250, 250) if vivid else BORDER, width=2 if vivid else 1)

    # méridiens / parallèles
    step = 30 if view.span() > 150 else (10 if view.span() > 40 else 5)
    if vivid:
        step = 1000                                         # carte illustrée : pas de quadrillage
    for lon in range(-180, 181, step):
        x = view.xy(lon, view.lat)[0]
        if 0 <= x <= W:
            g.line([(x, 0), (x, H)], fill=GRID, width=1)
    for lat in range(-80, 81, step):
        y = view.xy(view.lon, lat)[1]
        if 0 <= y <= H:
            g.line([(0, y), (W, y)], fill=GRID, width=1)

    # stations : points et étiquettes calculés d'abord ; les noms de pays et de villes qui
    # tomberaient dessous ne sont pas écrits (carte lisible quand les stations sont serrées)
    flab = _font(12)
    shown = [s for s in list(stations) + ([me] if me and me.get("pos") else []) if s.get("pos")]
    pts = [view.xy(s["pos"][1], s["pos"][0]) for s in shown]
    items, texts = [], []
    for s, (px, py) in zip(shown, pts):
        t = s["call"] + ("" if s.get("rep") is None or s is me else f" {s['rep']:+d}")
        texts.append(t)
        items.append((px, py, g.textlength(t, font=flab) + 10, 17))
    # notre station d'abord (elle garde la place à côté de son point)
    order = sorted(range(len(shown)), key=lambda i: (shown[i] is not me, not shown[i].get("ok")))
    placed = _place_labels([items[i] for i in order], W, H, avoid=pts)
    busy = [(px - 7, py - 7, px + 7, py + 7) for px, py in pts]
    for i, (bx, by) in zip(order, placed):
        busy.append((bx - 2, by - 2, bx + items[i][2] + 2, by + items[i][3] + 2))

    def hits_station(box):
        return any(not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]) for b in busy)

    # noms des pays : places calculées d'abord, écrits après les villes (2.30 : un petit pays
    # dont le nom tomberait sur sa capitale — Liechtenstein, Monaco, Andorre… — ne garde que la capitale)
    span = view.span()
    max_rank = 2 if span > 200 else (4 if span > 60 else (6 if span > 20 else 9))
    fc = _font(13 if span < 100 else 11)
    fcv = _font(14 if span < 100 else 12, bold=True)
    countries = []
    for c in d_["countries"]:
        x, y, rank = c["l"]
        if rank > max_rank:
            continue
        px, py = view.xy(x / 100, y / 100)
        if 0 <= px <= W and 0 <= py <= H:
            name = (c["nf"] if lang == "fr" else (c.get("t") or {}).get(lang, c["n"])).upper()
            tw = g.textlength(name, font=fcv if vivid else fc)
            box = (px - tw / 2 - 2, py - 8, px + tw / 2 + 2, py + 8)
            if hits_station(box):
                continue
            x0, y0 = view.xy(c["bb"][0], c["bb"][1], wrap=False)
            x1, y1 = view.xy(c["bb"][2], c["bb"][3], wrap=False)
            small = abs(x1 - x0) < tw + 10                      # le nom déborde du pays
            countries.append((name, px, py, box, small))

    def overlap(a, b):
        return not (a[2] < b[0] or a[0] > b[2] or a[3] < b[1] or a[1] > b[3])

    # villes
    city_rank = 1 if span > 200 else (3 if span > 60 else 4)
    fcity = _font(12 if span < 100 else 10)
    fcap = _font(14 if span < 100 else 11, bold=True)
    taken = []
    for city in sorted(d_["cities"], key=lambda c: (-c[4], c[3])):
        name, x, y, rank, cap = city[:5]
        if len(city) > 5:                                   # 2.30 : nom dans la langue choisie
            name = city[5].get(lang, name)
        if rank > city_rank and not (cap and span < 200):
            continue
        px, py = view.xy(x / 100, y / 100)
        if not (0 <= px <= W and 0 <= py <= H):
            continue
        f = fcap if cap else fcity
        tw = g.textlength(name, font=f)
        box = (px - 4, py - 8, px + 6 + tw, py + 8)
        if any(overlap(box, b) for b in taken):
            continue
        if hits_station(box):                               # sous une station : on n'écrit pas la ville
            continue
        taken.append(box)
        img.info.setdefault("cities", []).append(name)
        tk_ = dict(fill=(255, 255, 255), stroke_width=2, stroke_fill=(20, 30, 60)) if vivid else dict(fill="black")
        if cap:
            _star(g, px, py, 4, (255, 255, 255) if vivid else "black")
            g.text((px + 5, py - 1), name, font=f, anchor="lm", **tk_)
        else:
            g.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(255, 255, 255) if vivid else "black")
            g.text((px + 4, py), name, font=f, anchor="lm", **tk_)

    done = []
    for name, px, py, box, small in countries:
        # petit pays (Liechtenstein, Monaco, Andorre…) : si son nom touche une ville, la capitale
        # suffit ; grand pays : un peu plus haut ou plus bas pour ne pas écrire sur une ville
        for dy in ((0,) if small else (0, 16, -16, 30, -30)):
            b = (box[0], box[1] + dy, box[2], box[3] + dy)
            if not (any(overlap(b, c) for c in taken) or any(overlap(b, c) for c in done) or hits_station(b)):
                break
        else:
            continue
        box, py = b, py + dy
        done.append(box)
        img.info.setdefault("countries", []).append(name)
        if vivid:
            g.text((px, py), name, fill=(255, 255, 255), font=fcv, anchor="mm", stroke_width=3, stroke_fill=(20, 30, 60))
        else:
            g.text((px, py), name, fill=(130, 130, 130), font=fc, anchor="mm")

    # trajets (couleur selon le report), puis points, puis étiquettes placées sans chevauchement
    if me and me.get("pos") and show_lines:
        # les moins bons d'abord : les bons reports restent visibles par-dessus
        # 2.34 : avec beaucoup de stations, traits plus fins (sinon un gros faisceau autour de chez nous)
        many = sum(1 for s in stations if s.get("ok") and s.get("pos")) > 12
        for s in sorted(stations, key=lambda s: -999 if s.get("rep") is None else s["rep"]):
            if s.get("ok") and s.get("pos"):
                col = report_color(s.get("rep"))
                path = [view.xy(lo, la) for la, lo in _great_circle(me["pos"], s["pos"])]
                for a, b in zip(path, path[1:]):
                    if abs(a[0] - b[0]) < W / 2:
                        if vivid and many:                      # fin liseré sombre seulement
                            g.line([a, b], fill=(12, 22, 48), width=5)
                        elif vivid:                             # trait épais avec liseré sombre puis clair
                            g.line([a, b], fill=(12, 22, 48), width=8)
                            g.line([a, b], fill=(255, 255, 255), width=5)
                        g.line([a, b], fill=col, width=3 if vivid else 2)
    for s, (px, py) in zip(shown, pts):
        is_me = s is me
        dot = (40, 40, 40) if is_me else (report_color(s.get("rep")) if s.get("ok") else (200, 160, 0))
        g.ellipse([px - 5, py - 5, px + 5, py + 5], fill=dot, outline=(255, 255, 255))
    for i, (bx, by) in zip(order, placed):
        s, (px, py), (_, _, bw, bh) = shown[i], pts[i], items[i]
        is_me = s is me
        cx, cy = min(max(px, bx), bx + bw), min(max(py, by), by + bh)
        if math.hypot(cx - px, cy - py) > 12:               # étiquette écartée : trait de rappel
            g.line([(px, py), (cx, cy)], fill=(70, 70, 70), width=1)
        fill = (255, 255, 255) if is_me else ((245, 250, 245) if s.get("ok") else (255, 236, 150))
        edge = (30, 30, 30) if is_me else (report_color(s.get("rep")) if s.get("ok") else (170, 130, 0))
        if vivid:                                           # étiquette arrondie, ombre, cadre épais
            g.rounded_rectangle([bx + 2, by + 3, bx + bw + 2, by + bh + 3], 6, fill=(10, 20, 40))
            g.rounded_rectangle([bx, by, bx + bw, by + bh], 6, fill=(255, 255, 255) if s.get("ok") or is_me
                                else (255, 236, 150), outline=edge, width=3)
            g.text((bx + bw / 2, by + bh / 2), texts[i], fill=(20, 20, 30), font=_font(12, bold=True), anchor="mm")
        else:
            g.rectangle([bx, by, bx + bw, by + bh], fill=fill, outline=edge, width=2)
            g.text((bx + bw / 2, by + bh / 2), texts[i], fill="black", font=flab, anchor="mm")
        s["_hit"] = (bx, by, bx + bw, by + bh, px, py)

    # légende
    if show_lines and any(s.get("ok") for s in stations):
        fl = _font(11)
        rows = [(col, tr(lab)) for _, col, lab in REPORT_COLORS]
        lw = max(g.textlength(lab, font=fl) for _, lab in rows) + 40
        x0, y0 = 8, H - 10 - 16 * len(rows) - 8
        if vivid:
            g.rounded_rectangle([x0, y0, x0 + lw, H - 10], 8, fill=(12, 22, 48), outline=(250, 200, 60), width=2)
        else:
            g.rectangle([x0, y0, x0 + lw, H - 10], fill=(255, 255, 255), outline=(120, 120, 120))
        for k, (col, lab) in enumerate(rows):
            y = y0 + 8 + 16 * k + 4
            g.line([(x0 + 8, y), (x0 + 28, y)], fill=col, width=4 if vivid else 3)
            g.text((x0 + 34, y), lab, fill=(255, 255, 255) if vivid else "black", font=fl, anchor="lm")
    if vivid and me and me.get("call"):                     # titre en haut à gauche
        ft = _font(20, bold=True)
        fs = _font(12, bold=True)
        t1, t2 = str(me["call"]), tr("Carte des reports")
        tw = max(g.textlength(t1, font=ft), g.textlength(t2, font=fs)) + 28
        g.rounded_rectangle([10, 10, 10 + tw, 62], 10, fill=(12, 22, 48), outline=(250, 200, 60), width=3)
        g.text((24, 22), t1, fill=(255, 255, 255), font=ft, anchor="lm")
        g.text((24, 47), t2, fill=(250, 200, 60), font=fs, anchor="lm")
    return img


def _star(g, x, y, r, fill="black"):
    pts = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(a), y - rr * math.sin(a)))
    g.polygon(pts, fill=fill)


# ----------------------------------------------------------------------- fenêtre Tk
class _Pt:
    def __init__(self, x, y):
        self.x, self.y = x, y


class MapWindow:
    """Fenêtre « Carte des stations ». provider() -> (moi, [stations]) ; tr : traduction."""

    def __init__(self, master, provider, tr=lambda s: s, lang=lambda: "fr", on_paste=None,
                 show_all=False, on_show_all=None, vivid=False, on_vivid=None):
        import tkinter as tk
        from tkinter import ttk
        self.tk, self.provider, self.tr, self.lang, self.on_paste = tk, provider, tr, lang, on_paste
        w = self.win = tk.Toplevel(master)
        w.title("HFImage — " + tr("Carte des stations"))
        w.geometry("1100x760")
        w.protocol("WM_DELETE_WINDOW", self.close)
        bar = tk.Frame(w, bg="#33d633")
        bar.pack(fill="x")
        self.v_view = tk.StringVar(value="Europe")
        names = [tr("Toutes les stations")] + [tr(n) for n in VIEWS]
        self._names = dict(zip(names, ["*"] + list(VIEWS)))
        cb = ttk.Combobox(bar, textvariable=self.v_view, values=names, state="readonly", width=20)
        cb.set(tr("Europe"))
        cb.pack(side="left", padx=6, pady=4)
        cb.bind("<<ComboboxSelected>>", lambda e: self.set_view(self._names[self.v_view.get()]))
        # par défaut : seulement les stations qui ont reçu notre image (en vert, avec le trait)
        self.v_heard = tk.BooleanVar(value=show_all)
        self.on_show_all = on_show_all

        def toggled():
            if self.on_show_all:
                self.on_show_all(self.v_heard.get())
            if self._preset in ("*", "home") and not self._moved:
                self.set_view(self._preset)     # recadre sur les stations affichées
            else:
                self.redraw()
        tk.Checkbutton(bar, text=tr("Aussi les autres stations (en jaune)"),
                       variable=self.v_heard, bg="#33d633", activebackground="#33d633",
                       command=toggled).pack(side="left", padx=6)
        # 2.29 : « carte illustrée » (couleurs vives, étiquettes arrondies, titre), d'après M7WUV
        self.v_vivid = tk.BooleanVar(value=bool(vivid))
        self.on_vivid = on_vivid

        def vivid_toggled():
            if self.on_vivid:
                self.on_vivid(self.v_vivid.get())
            self.redraw()
        tk.Checkbutton(bar, text=tr("Carte illustrée"), variable=self.v_vivid, bg="#33d633",
                       activebackground="#33d633", command=vivid_toggled).pack(side="left", padx=6)
        tk.Button(bar, text=tr("Tout voir"), command=lambda: self.set_view("*")).pack(side="left", padx=6)
        if on_paste:
            tk.Button(bar, text=tr("Coller la carte dans la fenêtre TX"),
                      command=self._paste).pack(side="left", padx=6)
        tk.Button(bar, text=tr("Copier la carte"), command=self.copy).pack(side="left", padx=6)
        # 2.59 (Keith Woodley) : chercher un indicatif (les étiquettes sont petites)
        self.v_find = tk.StringVar()
        ef = tk.Entry(bar, textvariable=self.v_find, width=10)
        ef.pack(side="right", padx=(0, 6))
        ef.bind("<Return>", lambda e: self.find(self.v_find.get()))
        tk.Button(bar, text="🔍", command=lambda: self.find(self.v_find.get())).pack(side="right")
        tk.Label(bar, text=tr("Chercher :"), bg="#33d633").pack(side="right", padx=(6, 2))
        self.cv = tk.Canvas(w, bg="#bee2f7", highlightthickness=0, cursor="fleur")
        self.cv.pack(fill="both", expand=True)
        self.info = tk.Label(w, text="", anchor="w", bg="#e8f7e6")
        self.info.pack(fill="x")
        self.view = None
        self._img = self._ph = None
        self._drag = None
        self._job = None
        self._last = ([], None)
        self.cv.bind("<Configure>", lambda e: self._later())
        self.cv.bind("<ButtonPress-1>", self._press)
        self.cv.bind("<B1-Motion>", self._motion)
        self.cv.bind("<ButtonRelease-1>", self._release)
        self.cv.bind("<MouseWheel>", lambda e: self._zoom(e, 1 if e.delta > 0 else -1))
        self.cv.bind("<Button-4>", lambda e: self._zoom(e, 1))
        self.cv.bind("<Button-5>", lambda e: self._zoom(e, -1))
        self.cv.bind("<Motion>", self._hover)
        self.cv.bind("<Leave>", self._unhover)
        self._hover_at = None       # 2.30 (BH2RMX) : la bulle reste tant que la souris est sur la station
        self._preset = "Europe"
        self._focus = None          # station sur laquelle la carte est centrée
        self._moved = False         # l'utilisateur a déplacé / zoomé : on garde sa vue
        self._cb = cb
        self._redraw_job = None
        self._redraw_t = 0.0
        self._zoom_job = None

    def alive(self):
        try:
            return bool(self.win.winfo_exists())
        except Exception:
            return False

    def close(self):
        self.win.destroy()

    def _size(self):
        return max(200, self.cv.winfo_width()), max(150, self.cv.winfo_height())

    def _stations(self):
        me, st = self.provider()
        if not self.v_heard.get():
            st = [s for s in st if s.get("ok")]
        return me, st

    def set_view(self, name, focus=None):
        self._preset, self._focus, self._moved = name, None, False
        if name == "*":
            self._cb.set(self.tr("Toutes les stations"))
        W, H = self._size()
        me, st = self._stations()
        if name == "home":
            # notre région, cadrée sur les stations de la région (sinon la région entière)
            reg = home_region(me.get("pos") if me else None)
            if reg is None:
                return self.set_view("*" if st else "Europe")
            box = next(r for r in HOME_REGIONS if r[0] == reg)
            pts = [s["pos"] for s in st if s.get("pos") and home_region(s["pos"]) == reg
                   and box[1] <= s["pos"][0] <= box[2] and box[3] <= s["pos"][1] <= box[4]]
            self.view = fit_view(pts + [me["pos"]], W, H) if pts else View(*VIEWS[reg], W, H)
            self._cb.set(self.tr(reg))
        elif name == "*":
            pts = [s["pos"] for s in st if s.get("pos")] + ([me["pos"]] if me and me.get("pos") else [])
            self.view = fit_view(pts, W, H) if pts else View(*VIEWS["Europe"], W, H)
        else:
            self.view = View(*VIEWS[name], W, H)
        if focus:
            self.view = View(focus[1], focus[0], self.view.span(), W, H)
        self.redraw()

    def focus(self, call):
        """Centre la carte sur une station (double-clic dans les listes)."""
        me, st = self._stations()
        for s in st:
            if s["call"] == call and s.get("pos"):
                pts = [s["pos"]] + ([me["pos"]] if me and me.get("pos") else [])
                W, H = self._size()
                self._focus, self._moved = call, False
                self.view = fit_view(pts, W, H, margin=0.6, min_span=14)
                self.redraw()
                self._show_info(s)
                return True
        self.info.configure(text=self.tr("{0} : position inconnue (pas de locator reçu)").replace("{0}", call))
        return False

    def _later(self):
        if self._job:
            self.win.after_cancel(self._job)
        self._job = self.win.after(120, self._resize)

    def _resize(self):
        self._job = None
        W, H = self._size()
        if self.view is None or not self._moved:
            # la fenêtre a pris sa taille : on recalcule la vue demandée pour cette taille
            focus = self._focus
            self.set_view(self._preset)
            if focus:
                self.focus(focus)
            return
        self.view = View(self.view.lon, self.view.lat, self.view.span(), W, H)
        self.redraw()

    REDRAW_MIN_S = 2.0          # 2.59 : redessin par les listes de stations au plus toutes les 2 s

    def redraw_soon(self):
        """Redessin demandé à chaque message de présence (deux serveurs, beaucoup de stations) : regroupé,
        sinon la carte (0,1 à 0,5 s de calcul) bloquait la fenêtre (signalé par Keith Woodley, Ubuntu)."""
        import time
        if self._redraw_job is not None:
            return
        wait = max(0.0, self.REDRAW_MIN_S - (time.time() - self._redraw_t))

        def go():
            self._redraw_job = None
            if self.alive() and self._drag is None:
                self.redraw()
        self._redraw_job = self.win.after(int(wait * 1000), go)

    def find(self, text):
        """Centre la carte sur l'indicatif cherché (exact, sinon début, sinon contenu)."""
        q = (text or "").strip().upper()
        if not q:
            return False
        me, st = self.provider()
        calls = [s["call"] for s in st if s.get("call")]
        hit = next((c for c in calls if c.upper() == q), None) or \
            next((c for c in calls if c.upper().startswith(q)), None) or \
            next((c for c in calls if q in c.upper()), None)
        if hit is None:
            self.info.configure(text=self.tr("{0} : pas sur la carte").replace("{0}", q))
            return False
        s = next(s for s in st if s["call"] == hit)
        if not s.get("ok") and not self.v_heard.get():
            self.v_heard.set(True)                       # station en jaune : on affiche aussi les autres
            if self.on_show_all:
                self.on_show_all(True)
        return self.center_on(hit)

    def center_on(self, call):
        """2.61 (Keith Woodley) : « Chercher » centre la carte sur la station en gardant le zoom choisi
        (zoom régional si l'on regardait le monde entier), fait clignoter un cercle autour et affiche ses
        détails (distance, cap…). Avant, la vue englobait aussi sa propre station : le monde entier."""
        me, st = self._stations()
        s = next((x for x in st if x["call"] == call and x.get("pos")), None)
        if s is None:
            return self.focus(call)
        W, H = self._size()
        span = self.view.w / self.view.ppd if self.view is not None else 360
        if span > 60:
            span = 25
        lat, lon = s["pos"]
        self._focus, self._moved = call, True
        self.view = View(lon, lat, span, W, H)
        self.redraw()
        self._show_info(s)
        self._pulse(lon, lat, 8)
        return True

    def _pulse(self, lon, lat, n):
        """Cercle clignotant autour de la station trouvée."""
        if not self.alive():
            return
        self.cv.delete("pulse")
        if n <= 0 or self.view is None:
            return
        x, y = self.view.xy(lon, lat)
        r = 14 if n % 2 else 22
        self.cv.create_oval(x - r, y - r, x + r, y + r, outline="#ff2fb4", width=4, tags="pulse")
        self.win.after(350, lambda: self._pulse(lon, lat, n - 1))

    def redraw(self):
        import time
        from PIL import ImageTk
        self._redraw_t = time.time()
        if self.view is None:
            return self.set_view(self._preset)
        me, st = self._stations()
        st = [dict(s) for s in st]
        me = dict(me) if me else None
        self._img = render(self.view, st, me, self.lang(), tr=self.tr,
                           vivid=bool(getattr(self, "v_vivid", None) and self.v_vivid.get()))
        self._last = (st, me)
        self._ph = ImageTk.PhotoImage(self._img)
        self.cv.delete("all")
        self.cv.create_image(0, 0, image=self._ph, anchor="nw", tags="map")
        vivid = bool(getattr(self, "v_vivid", None) and self.v_vivid.get())
        t = self.cv.create_text(self.view.w - 6, self.view.h - 6, anchor="se", fill="#e8eefc" if vivid else "#555",
                                text=self.tr("Fond de carte : Natural Earth (domaine public)"),
                                font=("TkDefaultFont", 8))
        if vivid:                                           # 2.34 : lisible sur la carte illustrée
            b = self.cv.bbox(t)
            r = self.cv.create_rectangle(b[0] - 4, b[1] - 1, b[2] + 3, b[3] + 1, fill="#0c1630", outline="")
            self.cv.tag_raise(t, r)
        if self._hover_at and not self._drag:               # la bulle survit au rafraîchissement
            self._hover(_Pt(*self._hover_at))
        if not me or not me.get("pos"):
            self.info.configure(text=self.tr("Indiquez votre locator dans les Réglages pour placer votre station."))
        else:
            self.info.configure(text=self._summary(st, me))

    def _summary(self, st, me):
        """Ligne du bas : nombre de stations, la plus lointaine, et l'aide souris."""
        far = [(distance_km(me["pos"], s["pos"]), s["call"]) for s in st if s.get("pos")]
        parts = [f"{len(st)} " + self.tr("stations")]
        if far:
            d, c = max(far)
            parts.append(self.tr("la plus loin :") + f" {c}, " + f"{d:,.0f}".replace(",", " ") + " km")
        parts.append(self.tr("glisser : déplacer la carte — molette : zoom — survol : détails"))
        return "   —   ".join(parts)

    def _hover(self, e):
        """Bulle d'information au passage de la souris sur une station."""
        if self._drag:
            return
        self._hover_at = (e.x, e.y)
        self.cv.delete("tip")
        st, me = self._last
        for s in st + ([me] if me else []):
            h = s.get("_hit")
            if h and (h[0] <= e.x <= h[2] and h[1] <= e.y <= h[3] or math.hypot(e.x - h[4], e.y - h[5]) < 8):
                lines = [s["call"] + (f"  {s['name']}" if s.get("name") else "")]
                if s.get("loc"):
                    lines.append(s["loc"])
                if me and me.get("pos") and s.get("pos") and s is not me and s["call"] != me.get("call"):
                    lines.append(f"{distance_km(me['pos'], s['pos']):.0f} km, {bearing(me['pos'], s['pos']):.0f}°")
                if s.get("info"):
                    lines += [x.strip() for x in s["info"].split("—") if x.strip()]
                txt = "\n".join(lines)
                x, y = e.x + 14, e.y + 14
                t = self.cv.create_text(x + 6, y + 4, text=txt, anchor="nw", tags="tip", font=("TkDefaultFont", 9))
                bb = self.cv.bbox(t)
                dx = min(0, self.view.w - bb[2] - 8) if self.view else 0
                dy = min(0, self.view.h - bb[3] - 8) if self.view else 0
                self.cv.move(t, dx, dy)
                bb = self.cv.bbox(t)
                r = self.cv.create_rectangle(bb[0] - 6, bb[1] - 4, bb[2] + 6, bb[3] + 4, fill="#ffffe0",
                                             outline="#555", tags="tip")
                self.cv.tag_raise(t, r)
                return

    def _unhover(self, e=None):
        self._hover_at = None
        self.cv.delete("tip")

    # déplacement / zoom
    def _press(self, e):
        self._drag = (e.x, e.y, e.x, e.y)

    def _motion(self, e):
        if self._drag:
            x0, y0, lx, ly = self._drag
            self.cv.move("all", e.x - lx, e.y - ly)
            self._drag = (x0, y0, e.x, e.y)

    def _release(self, e):
        if not self._drag or self.view is None:
            return
        x0, y0, _, _ = self._drag
        self._drag = None
        dx, dy = e.x - x0, e.y - y0
        if abs(dx) < 3 and abs(dy) < 3:
            return self._click(e.x, e.y)
        lon, lat = self.view.lonlat(self.view.w / 2 - dx, self.view.h / 2 - dy)
        lat = max(-80, min(80, lat))
        self._moved = True
        self.view = View(lon, lat, self.view.span(), self.view.w, self.view.h)
        self.redraw()

    def _zoom(self, e, d):
        if self.view is None:
            return
        f = 0.7 if d > 0 else 1 / 0.7
        self._moved = True
        lon, lat = self.view.lonlat(e.x, e.y)
        span = max(3.0, min(360.0, self.view.span() * f))
        v = View(self.view.lon, self.view.lat, span, self.view.w, self.view.h)
        # garde le point sous la souris au même endroit
        lon2, lat2 = v.lonlat(e.x, e.y)
        self.view = View(self.view.lon + lon - lon2, max(-80, min(80, self.view.lat + lat - lat2)),
                         span, self.view.w, self.view.h)
        # 2.59 : un coup de molette (plusieurs crans sous Linux) = un seul dessin, à la fin
        if self._zoom_job is not None:
            self.win.after_cancel(self._zoom_job)
        self._zoom_job = self.win.after(120, self._zoom_done)

    def _zoom_done(self):
        self._zoom_job = None
        if self.alive():
            self.redraw()

    def _click(self, x, y):
        st, me = self._last
        for s in st + ([me] if me else []):
            h = s.get("_hit")
            if h and (h[0] <= x <= h[2] and h[1] <= y <= h[3] or math.hypot(x - h[4], y - h[5]) < 9):
                self._show_info(s, me)
                return

    def _show_info(self, s, me=None):
        if me is None:
            me = self.provider()[0]
        parts = [s["call"]]
        if s.get("loc"):
            parts.append(s["loc"])
        if me and me.get("pos") and s.get("pos") and s is not me and s["call"] != me.get("call"):
            parts.append(f"{distance_km(me['pos'], s['pos']):.0f} km, {bearing(me['pos'], s['pos']):.0f}°")
        if s.get("info"):
            parts.append(s["info"])
        self.info.configure(text="   —   ".join(parts))

    def image_to_share(self):
        """La carte affichée, avec la mention du fond de carte (pour la partager)."""
        if self._img is None:
            return None
        im = self._img.copy()
        g = ImageDraw.Draw(im)
        t = self.tr("Fond de carte : Natural Earth (domaine public)")
        f = _font(10)
        tw = g.textlength(t, font=f)
        g.rectangle([im.width - tw - 12, im.height - 18, im.width, im.height], fill=(255, 255, 255))
        g.text((im.width - 6, im.height - 4), t, fill=(80, 80, 80), font=f, anchor="rd")
        return im

    def copy(self):
        """Bouton « Copier la carte » : à coller (Ctrl+V) dans Teams, un forum, un e-mail…"""
        from tkinter import messagebox
        import clip
        im = self.image_to_share()
        if im is None:
            return False
        try:
            clip.copy_image(im)
        except Exception as e:
            messagebox.showerror("HFImage", self.tr("Copie de l'image impossible :") + f"\n{self.tr(str(e))}",
                                 parent=self.win)
            return False
        self.info.configure(text=self.tr("Carte copiée : collez-la avec Ctrl+V (Teams, e-mail, forum…)."))
        return True

    def _paste(self):
        if self._img is not None and self.on_paste:
            self.on_paste(self._img.copy())
