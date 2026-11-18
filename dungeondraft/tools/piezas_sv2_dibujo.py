#!/usr/bin/env python3
"""
Piezas geométricas de los sectores v2 dibujadas con código (balcones, farolas, máquinas de azotea, quiosco, cuba,
barrera, marquesina, cañas…), con el mismo entintado de las piezas del pack: relleno con grano, luz desde el
noroeste, contorno oscuro. Z-Image no respeta la vista cenital en objetos sueltos y Gemini no estaba disponible.

Salida: pack/DelVeloVigilia/textures/objects/v2/calle/<id>.png a 168 px/m (51,2 px/pie, la escala de las piezas v2).
Convenciones: el eje largo es horizontal; balcones con la baranda ARRIBA (la pared abajo); farolas de pared y altas
con el poste/soporte a la IZQUIERDA y la luminaria a la derecha.

  ~/ComfyUI/.venv/bin/python3 dungeondraft/tools/piezas_sv2_dibujo.py
"""
import math, os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
OUT = os.path.join(DD, "pack", "DelVeloVigilia", "textures", "objects", "v2", "calle")
PXM = 168
SS = 3                                  # superresolución
TINTA = (24, 24, 28, 255)
rng = np.random.default_rng(5)


class Lienzo:
    def __init__(self, w_m, h_m, margen=0.08):
        self.mg = margen
        self.W, self.H = int((w_m + 2 * margen) * PXM * SS), int((h_m + 2 * margen) * PXM * SS)
        self.img = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)

    def p(self, x, y):
        return ((x + self.mg) * PXM * SS, (y + self.mg) * PXM * SS)

    def px(self, m):
        return m * PXM * SS

    def rect(self, x0, y0, x1, y1, fill, tinta=1.0, radio=0):
        a, b = self.p(x0, y0), self.p(x1, y1)
        if radio:
            self.d.rounded_rectangle([a, b], radius=self.px(radio), fill=fill, outline=TINTA, width=int(SS * 2 * tinta))
        else:
            self.d.rectangle([a, b], fill=fill, outline=TINTA if tinta else None, width=int(SS * 2 * tinta))

    def elipse(self, cx, cy, rx, ry, fill, tinta=1.0):
        a, b = self.p(cx - rx, cy - ry), self.p(cx + rx, cy + ry)
        self.d.ellipse([a, b], fill=fill, outline=TINTA if tinta else None, width=int(SS * 2 * tinta))

    def poli(self, pts, fill, tinta=1.0):
        self.d.polygon([self.p(*q) for q in pts], fill=fill, outline=TINTA if tinta else None, width=int(SS * 2 * tinta))

    def linea(self, pts, color, ancho_m):
        self.d.line([self.p(*q) for q in pts], fill=color, width=max(1, int(self.px(ancho_m))), joint="curve")

    def terminar(self, nombre, grano=0.12, luz=0.12):
        a = np.asarray(self.img).astype(np.float32)
        h, w = a.shape[:2]
        n = rng.random((h // 6 + 2, w // 6 + 2))
        n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255
        yy, xx = np.mgrid[0:h, 0:w]
        grad = 1 + luz * (0.5 - (xx / w + yy / h) / 2)            # luz del noroeste
        a[..., :3] *= ((1 - grano / 2 + grano * n) * grad)[..., None]
        img = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")
        img = img.resize((max(1, w // SS), max(1, h // SS)), Image.LANCZOS)
        img.save(os.path.join(OUT, nombre + ".png"), optimize=True)
        print("✓", nombre, img.size)


def balcon(ropa=False):
    L = Lienzo(2.0, 0.65)
    L.rect(0, 0.06, 2.0, 0.65, (138, 134, 126, 255))                      # losa
    L.rect(0, 0.65 - 0.08, 2.0, 0.65, (110, 106, 100, 255), 0.6)          # canto contra la pared
    L.linea([(0.03, 0.08), (1.97, 0.08)], (30, 30, 34, 255), 0.05)        # baranda
    for x in np.arange(0.06, 2.0, 0.12):
        L.elipse(x, 0.08, 0.018, 0.018, (30, 30, 34, 255), 0)
    if ropa:
        L.linea([(0.15, 0.36), (1.85, 0.36)], (200, 200, 200, 255), 0.012)
        for x, c in ((0.25, (210, 210, 205)), (0.55, (120, 140, 170)), (0.85, (190, 190, 186)), (1.15, (150, 90, 80)),
                     (1.45, (205, 205, 200)), (1.7, (90, 100, 120))):
            L.rect(x - 0.11, 0.30, x + 0.11, 0.47, (*c, 255), 0.5)
    else:
        for x in (0.35, 1.6):
            L.elipse(x, 0.40, 0.14, 0.14, (150, 84, 62, 255))
            L.elipse(x, 0.40, 0.10, 0.10, (58, 84, 52, 255), 0)
            for k in range(5):
                a = rng.uniform(0, 2 * math.pi)
                L.elipse(x + 0.06 * math.cos(a), 0.40 + 0.06 * math.sin(a), 0.025, 0.025, (176, 52, 48, 255), 0)
    L.terminar("balcon-ropa" if ropa else "balcon")


def maceta():
    L = Lienzo(0.4, 0.4)
    L.elipse(0.2, 0.2, 0.19, 0.19, (150, 84, 62, 255))
    L.elipse(0.2, 0.2, 0.14, 0.14, (58, 84, 52, 255), 0)
    for k in range(6):
        a = rng.uniform(0, 2 * math.pi)
        L.elipse(0.2 + 0.08 * math.cos(a), 0.2 + 0.08 * math.sin(a), 0.03, 0.03, (176, 52, 48, 255), 0)
    L.terminar("maceta")


def farola_pared():
    L = Lienzo(0.95, 0.42)
    L.rect(0, 0.13, 0.08, 0.29, (40, 40, 44, 255))                        # anclaje a la pared
    L.linea([(0.06, 0.21), (0.45, 0.21), (0.58, 0.17)], (36, 36, 40, 255), 0.04)
    hexa = [(0.75 + 0.18 * math.cos(math.radians(a)), 0.21 + 0.18 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    L.poli(hexa, (52, 52, 56, 255))
    L.elipse(0.75, 0.21, 0.07, 0.07, (36, 36, 40, 255), 0.6)
    L.terminar("farola-pared")


def farola_plaza():
    L = Lienzo(0.55, 0.55)
    L.elipse(0.275, 0.275, 0.26, 0.26, (44, 44, 48, 255))
    for a in range(0, 360, 90):
        L.elipse(0.275 + 0.15 * math.cos(math.radians(a + 45)), 0.275 + 0.15 * math.sin(math.radians(a + 45)), 0.06, 0.06, (64, 64, 68, 255), 0.6)
    L.elipse(0.275, 0.275, 0.07, 0.07, (30, 30, 34, 255), 0.6)
    L.terminar("farola-plaza")


def farola_alta():
    L = Lienzo(2.8, 0.5)
    L.elipse(0.25, 0.25, 0.2, 0.2, (90, 92, 96, 255))
    L.linea([(0.3, 0.25), (2.2, 0.25)], (96, 98, 104, 255), 0.07)
    L.rect(2.1, 0.12, 2.8, 0.38, (70, 72, 76, 255), radio=0.05)
    L.rect(2.18, 0.17, 2.72, 0.33, (150, 154, 160, 255), 0.5)
    L.terminar("farola-alta")


def chimenea():
    L = Lienzo(0.55, 0.55)
    L.rect(0, 0, 0.55, 0.55, (132, 92, 80, 255))
    for y in (0.14, 0.28, 0.42):
        L.linea([(0.02, y), (0.53, y)], (90, 64, 56, 255), 0.012)
    L.rect(0.14, 0.14, 0.41, 0.41, (28, 26, 26, 255), 0.6)
    L.terminar("chimenea")


def caseton():
    L = Lienzo(2.8, 2.2)
    L.rect(0, 0, 2.8, 2.2, (150, 148, 142, 255))
    L.rect(0.15, 0.15, 2.65, 2.05, (128, 126, 122, 255), 0.6)
    L.elipse(2.2, 0.55, 0.12, 0.12, (60, 60, 64, 255))
    L.rect(0.4, 1.3, 1.1, 1.7, (110, 108, 104, 255), 0.5)
    L.terminar("caseton", grano=0.18)


def deposito():
    L = Lienzo(1.2, 1.2)
    L.elipse(0.6, 0.6, 0.58, 0.58, (150, 150, 148, 255))
    L.elipse(0.6, 0.6, 0.42, 0.42, (138, 138, 136, 255), 0.4)
    L.elipse(0.6, 0.6, 0.15, 0.15, (90, 92, 96, 255))
    L.terminar("deposito-agua")


def antena():
    L = Lienzo(1.8, 1.4)
    L.linea([(0.1, 0.7), (1.3, 0.7)], (40, 40, 44, 255), 0.03)
    for x in (0.3, 0.55, 0.8, 1.05):
        L.linea([(x, 0.45), (x, 0.95)], (40, 40, 44, 255), 0.02)
    L.elipse(1.45, 0.45, 0.3, 0.3, (160, 160, 158, 255))
    L.elipse(1.45, 0.45, 0.05, 0.05, (40, 40, 44, 255), 0)
    L.terminar("antena", grano=0.05)


def enfriadora():
    L = Lienzo(2.4, 1.2)
    L.rect(0, 0, 2.4, 1.2, (132, 134, 138, 255))
    for cx in (0.6, 1.8):
        L.elipse(cx, 0.6, 0.45, 0.45, (40, 42, 46, 255))
        for a in range(0, 180, 30):
            r = math.radians(a)
            L.linea([(cx - 0.42 * math.cos(r), 0.6 - 0.42 * math.sin(r)), (cx + 0.42 * math.cos(r), 0.6 + 0.42 * math.sin(r))], (70, 72, 76, 255), 0.015)
        L.elipse(cx, 0.6, 0.08, 0.08, (90, 92, 96, 255), 0.5)
    L.terminar("enfriadora")


def conducto():
    L = Lienzo(3.0, 0.55)
    L.rect(0, 0.05, 3.0, 0.5, (150, 152, 156, 255))
    for x in np.arange(0.4, 3.0, 0.6):
        L.linea([(x, 0.05), (x, 0.5)], (110, 112, 116, 255), 0.03)
    L.terminar("conducto")


def claraboya():
    L = Lienzo(4.5, 1.3)
    L.rect(0, 0, 4.5, 1.3, (110, 112, 116, 255))
    for i in range(5):
        x0 = 0.12 + i * 0.86
        L.rect(x0, 0.12, x0 + 0.8, 1.18, (168, 178, 186, 255), 0.6)
    L.terminar("claraboya-larga", grano=0.2)


def quiosco():
    L = Lienzo(2.6, 2.6)
    c = 1.3
    oct_ = [(c + 1.25 * math.cos(math.radians(a + 22.5)), c + 1.25 * math.sin(math.radians(a + 22.5))) for a in range(0, 360, 45)]
    L.poli(oct_, (60, 82, 70, 255))
    for (x, y) in oct_:
        L.linea([(c, c), (x, y)], (40, 56, 48, 255), 0.03)
    L.elipse(c, c, 0.12, 0.12, (40, 40, 44, 255))
    L.terminar("quiosco")


def cuba():
    L = Lienzo(3.8, 1.8)
    L.rect(0, 0, 3.8, 1.8, (168, 146, 80, 255))
    L.rect(0.15, 0.15, 3.65, 1.65, (96, 90, 82, 255), 0.6)
    for _ in range(90):
        x, y = rng.uniform(0.3, 3.5), rng.uniform(0.3, 1.5)
        t = rng.choice([(140, 100, 86), (170, 168, 160), (110, 106, 100), (150, 120, 96)])
        L.rect(x - 0.08, y - 0.06, x + rng.uniform(0.05, 0.2), y + rng.uniform(0.04, 0.12), (*t, 255), 0.4)
    L.terminar("cuba-escombros", grano=0.2)


def marquesina():
    L = Lienzo(6.0, 2.5)
    L.rect(0, 0, 6.0, 2.5, (150, 162, 172, 220))
    for x in np.arange(1.0, 6.0, 1.0):
        L.linea([(x, 0), (x, 2.5)], (70, 74, 80, 255), 0.04)
    L.linea([(0, 1.25), (6.0, 1.25)], (70, 74, 80, 255), 0.04)
    L.terminar("marquesina", grano=0.15)


def barrera():
    L = Lienzo(4.2, 0.5)
    L.rect(0, 0, 0.55, 0.5, (90, 92, 96, 255))
    for i, x in enumerate(np.arange(0.55, 4.2, 0.35)):
        col = (170, 60, 56, 255) if i % 2 == 0 else (220, 220, 214, 255)
        L.rect(x, 0.19, min(4.2, x + 0.35), 0.31, col, 0.4)
    L.terminar("barrera")


def cabina():
    L = Lienzo(1.8, 1.6)
    L.rect(0, 0, 1.8, 1.6, (120, 124, 130, 255))
    L.rect(0.1, 0.1, 1.7, 1.5, (104, 108, 114, 255), 0.5)
    L.elipse(1.4, 0.4, 0.1, 0.1, (60, 62, 66, 255))
    L.terminar("cabina")


def jardinera():
    L = Lienzo(3.0, 1.2)
    L.rect(0, 0, 3.0, 1.2, (150, 148, 142, 255))
    L.rect(0.15, 0.15, 2.85, 1.05, (66, 58, 50, 255), 0.5)
    for _ in range(14):
        x, y = rng.uniform(0.35, 2.65), rng.uniform(0.35, 0.85)
        r = rng.uniform(0.18, 0.3)
        L.elipse(x, y, r, r, (54 + rng.integers(0, 20), 80 + rng.integers(0, 20), 52, 255), 0.5)
    L.terminar("jardinera", grano=0.2)


def fuente():
    L = Lienzo(0.7, 0.7)
    L.elipse(0.35, 0.35, 0.33, 0.33, (60, 62, 66, 255))
    L.elipse(0.35, 0.35, 0.2, 0.2, (90, 100, 108, 255), 0.6)
    L.terminar("fuente-beber")


def alcorque_seco():
    L = Lienzo(1.2, 1.2)
    L.rect(0, 0, 1.2, 1.2, (140, 138, 132, 255))
    L.rect(0.1, 0.1, 1.1, 1.1, (92, 78, 62, 255), 0.6)
    L.elipse(0.6, 0.6, 0.14, 0.14, (120, 100, 76, 255))
    L.terminar("alcorque-seco", grano=0.25)


def naranjo_seco():
    L = Lienzo(3.4, 3.4)
    c = 1.7
    for k in range(9):
        a = k / 9 * 2 * math.pi + rng.uniform(-0.2, 0.2)
        pts = [(c, c)]
        x, y = c, c
        for s in range(5):
            a += rng.uniform(-0.35, 0.35)
            x += 0.28 * math.cos(a); y += 0.28 * math.sin(a)
            pts.append((x, y))
            if rng.random() < 0.5:
                b = a + rng.choice([-0.8, 0.8])
                L.linea([(x, y), (x + 0.3 * math.cos(b), y + 0.3 * math.sin(b))], (92, 80, 66, 255), 0.025)
        L.linea(pts, (84, 72, 60, 255), 0.05)
        for _ in range(3):
            q = pts[rng.integers(2, len(pts))]
            L.elipse(q[0], q[1], 0.09, 0.07, (96, 104, 74, 230), 0.3)
    L.elipse(c, c, 0.14, 0.14, (70, 60, 50, 255))
    L.terminar("naranjo-seco", grano=0.1)


def canas():
    L = Lienzo(2.6, 2.6)
    c = 1.3
    for _ in range(70):
        a = rng.uniform(0, 2 * math.pi)
        r0, r1 = rng.uniform(0, 0.4), rng.uniform(0.7, 1.25)
        t = rng.integers(150, 190)
        L.linea([(c + r0 * math.cos(a), c + r0 * math.sin(a)), (c + r1 * math.cos(a + 0.2), c + r1 * math.sin(a + 0.2))],
                (t, t - 8, t - 30, 255), 0.03)
    for _ in range(25):
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(0, 0.5)
        L.elipse(c + r * math.cos(a), c + r * math.sin(a), 0.06, 0.06, (84, 104, 64, 255), 0)
    L.terminar("canas", grano=0.1)


def neumatico():
    L = Lienzo(0.7, 0.7)
    L.elipse(0.35, 0.35, 0.33, 0.33, (34, 34, 36, 255))
    L.elipse(0.35, 0.35, 0.18, 0.18, (70, 64, 56, 255))
    L.terminar("neumatico")


def ramas():
    L = Lienzo(2.6, 1.4)
    for _ in range(14):
        x, y = rng.uniform(0.2, 2.4), rng.uniform(0.2, 1.2)
        a = rng.uniform(0, math.pi)
        l = rng.uniform(0.4, 1.0)
        L.linea([(x, y), (x + l * math.cos(a), y + l * math.sin(a) * 0.5)], (96, 82, 66, 255), 0.04)
    L.rect(1.0, 0.5, 1.35, 0.75, (180, 186, 190, 200), 0.4)
    L.terminar("ramas")


def carro():
    L = Lienzo(1.1, 0.7)
    L.rect(0, 0, 1.1, 0.7, (120, 120, 118, 120))
    for x in np.arange(0, 1.1, 0.1):
        L.linea([(x, 0), (x, 0.7)], (140, 120, 100, 255), 0.012)
    for y in np.arange(0, 0.7, 0.1):
        L.linea([(0, y), (1.1, y)], (140, 120, 100, 255), 0.012)
    L.rect(0, 0, 1.1, 0.7, (0, 0, 0, 0))
    L.terminar("carro-super", grano=0.05)


def andamio():
    L = Lienzo(5.5, 1.5)
    for y in (0.15, 1.35):
        L.linea([(0, y), (5.5, y)], (130, 134, 140, 255), 0.06)
    for x in np.arange(0.1, 5.5, 1.3):
        L.linea([(x, 0.1), (x, 1.4)], (130, 134, 140, 255), 0.06)
    for x in np.arange(0.2, 5.3, 0.9):
        L.rect(x, 0.3, x + 0.85, 1.2, (128, 104, 80, 255), 0.5)
    for (x, y) in ((1.2, 0.75), (1.55, 0.7), (3.9, 0.8)):
        L.rect(x - 0.22, y - 0.16, x + 0.22, y + 0.16, (196, 194, 186, 255), 0.5, radio=0.06)
    L.terminar("andamio")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    balcon(); balcon(ropa=True); maceta(); farola_pared(); farola_plaza(); farola_alta(); chimenea(); caseton()
    deposito(); antena(); enfriadora(); conducto(); claraboya(); quiosco(); cuba(); marquesina(); barrera(); cabina()
    jardinera(); fuente(); alcorque_seco(); naranjo_seco(); canas(); neumatico(); ramas(); carro(); andamio()
