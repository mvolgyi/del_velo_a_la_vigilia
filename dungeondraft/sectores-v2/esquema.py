#!/usr/bin/env python3
"""Hoja de revisión de los sectores v2: el diseño dibujado como esquema, con rótulos, recorridos y pistas.

  ~/ComfyUI/.venv/bin/python3 dungeondraft/sectores-v2/esquema.py [id ...]   → dungeondraft/sectores-v2/revision/<id>.png
"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diseno import cargar, SECTORES, AQUI  # noqa: E402

S = 14                       # px por metro
LADO = 560
FUENTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
NEGRITA = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def fuente(t, negrita=False):
    for f in ((NEGRITA if negrita else FUENTE), "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, t)
    return ImageFont.load_default(size=t)


SUELO = {"acera": (196, 194, 188), "asfalto": (92, 94, 100), "aparcamiento": (110, 112, 118), "empedrado": (150, 140, 128),
         "losas": (178, 172, 160), "losas-claras": (210, 208, 200), "plaza": (190, 186, 176), "cesped": (150, 175, 130),
         "tierra": (170, 150, 120), "hormigon": (165, 165, 160), "cauce": (140, 132, 112), "agua": (110, 140, 170),
         "rampa": (120, 122, 128), "bateria": (104, 106, 112), "claustro": (176, 160, 130), "canalillo": (120, 112, 100),
         "cebra": None}
TECHO = {"teja": (168, 112, 92), "azotea": (176, 170, 164), "grava": (140, 142, 146), "chapa": (120, 124, 130),
         "torre": (120, 140, 160), "hormigon": (150, 150, 150)}
VANO = {"puerta": (230, 120, 20), "vidrio": (90, 180, 230), "reja": (60, 60, 60), "porton": (150, 60, 170),
        "porton-cerrado": (110, 70, 40), "tapiada": (180, 70, 50), "persiana": (130, 130, 130), "ventanal": (90, 180, 230),
        "zaguan": (230, 120, 20)}


def main(ids):
    os.makedirs(os.path.join(AQUI, "revision"), exist_ok=True)
    for sid in ids:
        d = cargar(sid)
        W, H = int(d.W * S), int(d.H * S)
        im = Image.new("RGB", (W + LADO, H + 60), (243, 241, 236))
        dr = ImageDraw.Draw(im, "RGBA")
        P = lambda q: (q[0] * S, q[1] * S + 60)
        dr.rectangle([0, 60, W, H + 60], fill=(205, 203, 197))
        for s_ in d.suelos:
            c = SUELO.get(s_["sup"], (200, 200, 200))
            if s_["sup"] == "cebra":
                xs = [p[0] for p in s_["pol"]]; ys = [p[1] for p in s_["pol"]]
                horiz = (max(xs) - min(xs)) > (max(ys) - min(ys))
                if horiz:
                    y = min(ys)
                    while y < max(ys):
                        dr.rectangle([*P((min(xs), y)), *P((max(xs), y + 0.5))], fill=(235, 235, 230)); y += 1.0
                else:
                    x = min(xs)
                    while x < max(xs):
                        dr.rectangle([*P((x, min(ys))), *P((x + 0.5, max(ys)))], fill=(235, 235, 230)); x += 1.0
                continue
            dr.polygon([P(p) for p in s_["pol"]], fill=c)
        for e in d.edificios:
            c = TECHO.get(e["techo"], (170, 170, 170))
            dr.polygon([P(p) for p in e["pol"]], fill=c, outline=(80, 74, 70))
            xs = [p[0] for p in e["pol"]]; ys = [p[1] for p in e["pol"]]
            if e["techo"] == "teja":
                if e.get("cumbrera") == "v":
                    xm = (min(xs) + max(xs)) / 2
                    dr.line([P((xm, min(ys))), P((xm, max(ys)))], fill=(110, 60, 50), width=2)
                else:
                    ym = (min(ys) + max(ys)) / 2
                    dr.line([P((min(xs), ym)), P((max(xs), ym))], fill=(110, 60, 50), width=2)
            if e.get("patio"):
                x0, y0, x1, y1 = e["patio"]
                dr.rectangle([*P((x0, y0)), *P((x1, y1))], fill=(70, 70, 74))
            if e.get("caseton"):
                x, y = e["caseton"]
                dr.rectangle([*P((x - 1.2, y - 1.2)), *P((x + 1.2, y + 1.2))], fill=(150, 146, 140), outline=(80, 74, 70))
        # muros (contorno de manzana) y vanos
        for a, b, tipo, v in d.segmentos_muro():
            if tipo is None:
                dr.line([P(a), P(b)], fill=(20, 20, 20), width=4)
            else:
                c = VANO.get(tipo, (0, 0, 0))
                if v and v.get("entrada"):
                    c = (210, 20, 40)
                dr.line([P(a), P(b)], fill=c, width=6 if tipo != "persiana" else 3)
        for mb in d.muros_bajos:
            dr.line([P(q) for q in mb["pts"]], fill=(60, 60, 60), width=2)
        # objetos
        f9 = fuente(10)
        for o in d.objetos:
            x, y = P((o["x"], o["y"]))
            t = o["tipo"]
            if t.startswith("coche") or t == "furgoneta":
                ang = math.radians(o["rot"])
                ux, uy = math.sin(ang), -math.cos(ang)
                px_, py_ = -uy, ux
                Lm, Wm = (2.3 if t == "furgoneta" else 2.1) * S, 0.9 * S
                dr.polygon([(x + ux * Lm + px_ * Wm, y + uy * Lm + py_ * Wm), (x + ux * Lm - px_ * Wm, y + uy * Lm - py_ * Wm),
                            (x - ux * Lm - px_ * Wm, y - uy * Lm - py_ * Wm), (x - ux * Lm + px_ * Wm, y - uy * Lm + py_ * Wm)],
                           fill=(60, 64, 76), outline=(20, 20, 20))
            elif t.startswith("contenedor"):
                col = {"contenedor-verde": (60, 120, 70), "contenedor-amarillo": (200, 170, 50), "contenedor-azul": (50, 90, 160)}[t]
                dr.rectangle([x - 0.6 * S, y - 0.7 * S, x + 0.6 * S, y + 0.7 * S], fill=col, outline=(20, 20, 20))
            elif any(k in t for k in ("naranjo", "ficus", "arbol", "palmera")):
                r = {"ficus-a": 5.0, "ficus-b": 4.5, "arbol-parque": 3.5, "arbol-ribera": 3.0}.get(t, 1.8) * S
                dr.ellipse([x - r, y - r, x + r, y + r], fill=(70, 110, 60, 200) if "seco" not in t else (130, 120, 90, 220),
                           outline=(30, 50, 30))
            elif t in ("balcon", "balcon-ropa"):
                ang = math.radians(o["rot"])
                ux, uy = math.cos(ang), math.sin(ang)
                dr.line([(x - uy * 0.9 * S, y + ux * 0.9 * S), (x + uy * 0.9 * S, y - ux * 0.9 * S)], fill=(40, 40, 40), width=5)
            else:
                dr.rectangle([x - 4, y - 4, x + 4, y + 4], fill=(90, 80, 70))
                dr.text((x + 5, y - 6), t, fill=(40, 30, 20), font=f9)
        for l in d.luces:
            x, y = P((l["x"], l["y"]))
            dr.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(255, 210, 60, 120))
            dr.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(240, 180, 20), outline=(90, 60, 0))
        for cmr in d.camaras:
            x, y = P((cmr["x"], cmr["y"]))
            a = math.radians(cmr["rot"])
            pts = [(x, y), (x + math.cos(a - 0.35) * 22, y + math.sin(a - 0.35) * 22), (x + math.cos(a + 0.35) * 22, y + math.sin(a + 0.35) * 22)]
            dr.polygon(pts, fill=(220, 30, 30, 150))
            dr.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(200, 0, 0))
        for i, h in enumerate(d.aparcamientos):
            x, y = P((h["x"], h["y"]))
            ang = math.radians(h["rot"])
            ux, uy = math.sin(ang), -math.cos(ang)
            px_, py_ = -uy, ux
            Lm, Wm = 2.0 * S, 1.0 * S
            pts = [(x + ux * Lm + px_ * Wm, y + uy * Lm + py_ * Wm), (x + ux * Lm - px_ * Wm, y + uy * Lm - py_ * Wm),
                   (x - ux * Lm - px_ * Wm, y - uy * Lm - py_ * Wm), (x - ux * Lm + px_ * Wm, y - uy * Lm + py_ * Wm)]
            dr.polygon(pts, outline=(210, 20, 40), width=3)
            dr.text((x - 4, y - 7), "T", fill=(210, 20, 40), font=fuente(12, True))
        for r in d.recorridos:
            pts = [P(q) for q in r["pts"]]
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                L = math.hypot(x1 - x0, y1 - y0); n = max(1, int(L / 12))
                for k in range(0, n, 2):
                    dr.line([(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n), (x0 + (x1 - x0) * min(n, k + 1) / n, y0 + (y1 - y0) * min(n, k + 1) / n)],
                            fill=r["color"], width=4)
            (xa, ya), (xb, yb) = pts[-2], pts[-1]
            a = math.atan2(yb - ya, xb - xa)
            dr.polygon([(xb, yb), (xb - 14 * math.cos(a - 0.4), yb - 14 * math.sin(a - 0.4)), (xb - 14 * math.cos(a + 0.4), yb - 14 * math.sin(a + 0.4))], fill=r["color"])
        for r in d.rotulos:
            f = fuente(int(17 * r["tam"]), True)
            x, y = P((r["x"], r["y"]))
            dr.multiline_text((x, y), r["texto"], fill=(15, 15, 15), font=f, anchor="mm", align="center", stroke_width=3, stroke_fill=(255, 255, 255))
        if d.llegada:
            x, y = P(d.llegada)
            dr.rectangle([x - 1.5 * S, y - 1.5 * S, x + 1.5 * S, y + 1.5 * S], outline=(47, 127, 140), width=3)
            dr.text((x - 1.4 * S, y - 1.4 * S), "llegada", fill=(47, 127, 140), font=f9)
        # rejilla de 10 m y escala
        for gx in range(0, int(d.W) + 1, 10):
            dr.line([P((gx, 0)), P((gx, d.H))], fill=(0, 0, 0, 25))
        for gy in range(0, int(d.H) + 1, 10):
            dr.line([P((0, gy)), P((d.W, gy))], fill=(0, 0, 0, 25))
        dr.text((10, 8), f"{d.titulo} · {d.W:g} × {d.H:g} m · norte arriba", fill=(20, 20, 20), font=fuente(24, True))
        dr.text((10, 38), "esquema de revisión (v2): composición desde la historia; las calles salen de OpenStreetMap", fill=(80, 80, 80), font=fuente(14))
        # panel
        x0 = W + 24
        yy = 80
        f = fuente(15)
        dr.text((x0, yy), "Qué se lee", fill=(20, 20, 20), font=fuente(18, True)); yy += 30
        for n in d.notas:
            for linea in _partir(n, 62):
                dr.text((x0, yy), linea, fill=(30, 30, 30), font=f); yy += 20
            yy += 6
        yy += 10
        dr.text((x0, yy), "Recorridos", fill=(20, 20, 20), font=fuente(18, True)); yy += 28
        for r in d.recorridos:
            dr.line([(x0, yy + 10), (x0 + 30, yy + 10)], fill=r["color"], width=4)
            for linea in _partir(r["texto"], 56):
                dr.text((x0 + 38, yy), linea, fill=(30, 30, 30), font=f); yy += 20
            yy += 6
        yy += 10
        dr.text((x0, yy), "Leyenda", fill=(20, 20, 20), font=fuente(18, True)); yy += 28
        ley = [((20, 20, 20), "muro de Foundry (fachada)"), ((210, 20, 40), "entrada a un interior (región gemela)"),
               ((230, 120, 20), "puerta"), ((90, 180, 230), "vidrio / ventanal"), ((150, 60, 170), "portón"),
               ((60, 60, 60), "reja / pretil (no tapa la vista)"), ((180, 70, 50), "tapiada"), ((130, 130, 130), "persiana de local")]
        for c, t in ley:
            dr.line([(x0, yy + 10), (x0 + 30, yy + 10)], fill=c, width=6)
            dr.text((x0 + 38, yy), t, fill=(30, 30, 30), font=f); yy += 22
        dr.ellipse([x0 + 8, yy + 3, x0 + 18, yy + 13], fill=(240, 180, 20)); dr.text((x0 + 38, yy), "luz de Foundry (farola, foco)", fill=(30, 30, 30), font=f); yy += 22
        dr.polygon([(x0 + 4, yy + 8), (x0 + 26, yy), (x0 + 26, yy + 16)], fill=(220, 30, 30)); dr.text((x0 + 38, yy), "cámara", fill=(30, 30, 30), font=f); yy += 22
        dr.rectangle([x0 + 2, yy + 2, x0 + 28, yy + 14], outline=(210, 20, 40), width=3); dr.text((x0 + 38, yy), "hueco para un token de vehículo", fill=(30, 30, 30), font=f); yy += 22
        out = os.path.join(AQUI, "revision", sid + ".png")
        im.save(out)
        print(out)


def _partir(t, n):
    out, linea = [], ""
    for p in t.split():
        if len(linea) + len(p) + 1 > n:
            out.append(linea); linea = p
        else:
            linea = (linea + " " + p).strip()
    if linea:
        out.append(linea)
    return out


if __name__ == "__main__":
    main(sys.argv[1:] or SECTORES)
