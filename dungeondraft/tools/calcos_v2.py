#!/usr/bin/env python3
"""
Calcomanías de desgaste procedurales (PNG con alfa, multiplican el piso en la práctica): rayones de suela, huellas
de rueda, manchas con línea de marea, aceite, charcos, mugre. Sutiles, como el desgaste pintado de los mapas de IA,
y con varias variantes para que no se repitan. Salida: textures/objects/v2/calcos/<id>-<n>.png a 51.2 px/pie.

  ~/ComfyUI/.venv/bin/python3 dungeondraft/tools/calcos_v2.py
"""
import math, os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(os.path.dirname(AQUI), "pack", "DelVeloVigilia", "textures", "objects", "v2", "calcos")
PXP = 51.2


def fbm(n, rng, octavas=5, base=4):
    """Ruido fractal 0..1 (suma de ruido blanco suavizado a varias escalas)."""
    acc = np.zeros((n, n), np.float32)
    amp, tot = 1.0, 0.0
    for o in range(octavas):
        lado = max(2, base * 2 ** o)
        r = rng.random((lado, lado)).astype(np.float32)
        img = Image.fromarray((r * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC)
        acc += np.asarray(img).astype(np.float32) / 255 * amp
        tot += amp
        amp *= 0.5
    acc /= tot
    return (acc - acc.min()) / (acc.max() - acc.min() + 1e-6)


def radial(n, rng, irregular=0.35):
    yy, xx = np.mgrid[0:n, 0:n] / (n - 1) * 2 - 1
    ang = np.arctan2(yy, xx)
    r = np.hypot(xx, yy)
    deform = 1 + sum(rng.uniform(-irregular, irregular) / k * np.cos(k * ang + rng.uniform(0, 6.3)) for k in range(2, 6))
    return r / (0.78 * deform)


def guardar(nombre, rgb, alfa, largo):
    a = np.clip(alfa, 0, 1)
    img = Image.fromarray(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), (a * 255).astype(np.uint8)]), "RGBA")
    bbox = img.getchannel("A").point(lambda v: 255 if v > 4 else 0).getbbox()
    if bbox:
        img = img.crop(bbox)
    px = round(largo * PXP)
    esc = px / max(img.size)
    img = img.resize((max(1, round(img.width * esc)), max(1, round(img.height * esc))), Image.LANCZOS)
    img.save(os.path.join(SALIDA, nombre + ".png"), optimize=True)


def mancha(rng, n=512, color=(60, 58, 52), opac=0.35, marea=0.5, grano=0.5):
    """Mancha de agua/mugre: interior parejo y suave, borde más oscuro (línea de marea)."""
    d = radial(n, rng) + (fbm(n, rng) - 0.5) * 0.45
    dentro = np.clip((1 - d) / 0.12, 0, 1)
    borde = np.exp(-((d - 1) / 0.035) ** 2) * marea
    alfa = (dentro * (0.55 + 0.45 * fbm(n, rng, base=8) * grano) + borde) * opac
    rgb = np.ones((n, n, 3), np.float32) * np.array(color, np.float32)
    return rgb, alfa


def aceite(rng, n=512):
    d = radial(n, rng, 0.5) + (fbm(n, rng) - 0.5) * 0.5
    nucleo = np.clip((1 - d) / 0.25, 0, 1)
    alfa = nucleo * (0.45 + 0.25 * fbm(n, rng, base=6))
    for _ in range(rng.integers(3, 8)):  # gotas
        cx, cy = rng.uniform(0.1, 0.9, 2) * n
        rr = rng.uniform(0.01, 0.035) * n
        yy, xx = np.mgrid[0:n, 0:n]
        alfa = np.maximum(alfa, np.clip(1 - np.hypot(xx - cx, yy - cy) / rr, 0, 1) * 0.6)
    rgb = np.ones((n, n, 3), np.float32) * np.array([28, 24, 20], np.float32)
    return rgb, alfa * 0.42


def charco(rng, n=512):
    d = radial(n, rng, 0.45) + (fbm(n, rng) - 0.5) * 0.35
    dentro = np.clip((1 - d) / 0.06, 0, 1)
    alfa = dentro * (0.24 + 0.10 * fbm(n, rng, base=5))
    rim = np.exp(-((d - 0.97) / 0.03) ** 2) * 0.25
    rgb = np.ones((n, n, 3), np.float32) * np.array([42, 50, 60], np.float32)
    rgb = rgb + (rim * 160)[..., None]  # reflejo claro en el borde mojado
    return rgb, np.clip(alfa + rim * 0.3, 0, 1)


def rayones(rng, n=512):
    """Rayones de suela: trazos cortos y oscuros, más finos en las puntas, en racimo."""
    capa = Image.new("L", (n, n), 0)
    dib = ImageDraw.Draw(capa)
    cx, cy = n / 2, n / 2
    base_ang = rng.uniform(0, math.pi)
    for _ in range(rng.integers(6, 14)):
        x, y = rng.normal(cx, n * 0.18), rng.normal(cy, n * 0.18)
        ang = base_ang + rng.normal(0, 0.5)
        L = rng.uniform(0.05, 0.22) * n
        pasos = 12
        for k in range(pasos):
            t0, t1 = k / pasos, (k + 1) / pasos
            ancho = max(1, int(rng.uniform(2, 5) * math.sin(math.pi * (t0 + t1) / 2)))
            dib.line([(x + math.cos(ang) * L * t0, y + math.sin(ang) * L * t0),
                      (x + math.cos(ang) * L * t1, y + math.sin(ang) * L * t1)],
                     fill=int(rng.uniform(140, 230)), width=ancho)
    alfa = np.asarray(capa.filter(ImageFilter.GaussianBlur(1.1))).astype(np.float32) / 255 * 0.7
    rgb = np.ones((n, n, 3), np.float32) * np.array([22, 22, 24], np.float32)
    return rgb, alfa


def ruedas(rng, n=768):
    """Huellas de rueda de carro: dos líneas paralelas tenues en arco, cortadas a tramos."""
    capa = Image.new("L", (n, n), 0)
    dib = ImageDraw.Draw(capa)
    R = rng.uniform(0.6, 1.6) * n
    a0 = rng.uniform(0, 2 * math.pi)
    cx, cy = n / 2 - R * math.cos(a0), n / 2 - R * math.sin(a0)
    sep = n * 0.045
    largo = rng.uniform(0.6, 0.9) * n / R
    for off in (-sep, sep):
        pasos = 60
        for k in range(pasos):
            if rng.random() < 0.18:
                continue
            t0 = a0 - largo / 2 + largo * k / pasos
            t1 = t0 + largo / pasos
            r = R + off
            f = math.sin(math.pi * k / pasos)
            dib.line([(cx + r * math.cos(t0), cy + r * math.sin(t0)), (cx + r * math.cos(t1), cy + r * math.sin(t1))],
                     fill=int(90 + 110 * f * rng.uniform(0.6, 1)), width=int(rng.uniform(3, 6)))
    alfa = np.asarray(capa.filter(ImageFilter.GaussianBlur(1.6))).astype(np.float32) / 255 * 0.45
    rgb = np.ones((n, n, 3), np.float32) * np.array([30, 30, 32], np.float32)
    return rgb, alfa


def mugre(rng, n=512):
    """Manchón de mugre pisada: bajo contraste, grano, sin borde."""
    d = radial(n, rng, 0.5) + (fbm(n, rng) - 0.5) * 0.6
    alfa = np.clip((1 - d) / 0.5, 0, 1) ** 1.5 * (0.35 + 0.65 * fbm(n, rng, base=10)) * 0.2
    rgb = np.ones((n, n, 3), np.float32) * np.array([58, 54, 48], np.float32)
    return rgb, alfa


TIPOS = {
    "mancha-agua": (lambda r: mancha(r, color=(70, 72, 70), opac=0.22, marea=0.9), 5, 4),
    "mancha-mugre": (mugre, 6, 5),
    "aceite": (aceite, 4, 3),
    "charco": (charco, 4, 6),
    "rayones": (rayones, 6, 3),
    "ruedas": (ruedas, 4, 7),
}


def main():
    os.makedirs(SALIDA, exist_ok=True)
    for nombre, (fn, variantes, largo) in TIPOS.items():
        for v in range(variantes):
            rng = np.random.default_rng(hash((nombre, v)) % 2**32)
            rgb, alfa = fn(rng)
            guardar(f"p-{nombre}-{v}", rgb, alfa, largo * rng.uniform(0.8, 1.2))
        print(f"✓ {nombre} ×{variantes}")


if __name__ == "__main__":
    main()
