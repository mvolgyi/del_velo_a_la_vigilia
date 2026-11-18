#!/usr/bin/env python3
"""Sombra proyectada de los edificios sobre la calle (y dentro de los patios), sobre el export de DD.

Es claroscuro ambiental, no luz: la luz difusa viene del noroeste y cada manzana tira una sombra blanda hacia el
sureste, de largo proporcional a su altura (se toma una sola altura por sector). Lo que hace que una ciudad vista
de arriba tenga volumen en vez de ser un plano de colores.

  ~/ComfyUI/.venv/bin/python3 dungeondraft/sectores-v2/sombras.py <id> <entrada.webp> <salida.webp>
"""
import os, sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diseno import cargar  # noqa: E402

LARGO = {"somnia-carreteria": 2.2, "convento-gaona": 2.6, "martiricos-laboratorio": 4.5, "huelin-plaza": 3.2}
FUERZA = 0.55
PATIOS = ("claustro", "patio de carga")


LUM = 0.27          # MAPS_SPEC: los sectores son de noche (mapa de Málaga ~26,6 %; el IA de Carretería, 23 %)
SAT = 0.10


def noche(a):
    """Gradación nocturna fría: baja lo cálido (teja, rasilla) hacia el gris azulado, lleva la luminancia media
    (HSL) a LUM y la saturación media a SAT. La noche la completa la oscuridad de la escena en Foundry."""
    a = a / 255.0
    L = a.mean(-1, keepdims=True)
    a = L + (a - L) * 0.75                                    # menos color
    a = a * np.array([0.93, 0.98, 1.07])                      # frío
    for _ in range(4):
        mx, mn = a.max(-1), a.min(-1)
        lum = ((mx + mn) / 2).mean()
        a = np.clip(a * (LUM / max(lum, 1e-4)) ** 0.9, 0, 1)
    mx, mn = a.max(-1), a.min(-1)
    l = (mx + mn) / 2
    sat = np.where(l < 0.5, (mx - mn) / np.maximum(mx + mn, 1e-4), (mx - mn) / np.maximum(2 - mx - mn, 1e-4)).mean()
    L = a.mean(-1, keepdims=True)
    a = L + (a - L) * min(1.3, SAT / max(sat, 1e-4))
    return np.clip(a, 0, 1) * 255


def main(sid, entrada, salida):
    d = cargar(sid)
    img = Image.open(entrada).convert("RGB")
    W, H = img.size
    s = W / d.W                                      # px por metro
    B = Image.new("L", (W, H), 0)
    dr = ImageDraw.Draw(B)
    P = lambda pol: [(x * s, y * s) for x, y in pol]
    for mz in d.manzanas:
        dr.polygon(P(mz["pol"]), fill=255)
    for e in d.edificios:                            # edificios fuera de toda manzana (no debería haber)
        dr.polygon(P(e["pol"]), fill=255)
    for su in d.suelos:
        if su.get("nombre") in PATIOS:
            dr.polygon(P(su["pol"]), fill=0)
    for e in d.edificios:
        if e.get("patio"):
            x0, y0, x1, y1 = e["patio"]
            dr.rectangle([x0 * s, y0 * s, x1 * s, y1 * s], fill=0)
    largo = LARGO.get(sid, 2.5) * s
    b = np.asarray(B).astype(np.float32) / 255
    # sombra escalonada (varias copias corridas) para que se afine con la distancia
    acum = np.zeros_like(b)
    pasos = 6
    for k in range(1, pasos + 1):
        dx = int(round(largo * k / pasos * 0.75)); dy = int(round(largo * k / pasos))
        sh = np.zeros_like(b)
        sh[dy:, dx:] = b[:H - dy, :W - dx]
        acum = np.maximum(acum, sh * (1 - 0.35 * (k - 1) / pasos))
    sombra = np.clip(acum - b, 0, 1)
    sombra = np.asarray(Image.fromarray((sombra * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s * 0.35))).astype(np.float32) / 255
    sombra *= (1 - b)                                # nunca sobre los techos
    a = np.asarray(img).astype(np.float32)
    frio = np.array([0.92, 0.96, 1.08])              # la sombra un poco más fría
    a = a * (1 - FUERZA * sombra[..., None] * (2 - frio))
    a = noche(a)
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(salida, quality=90)
    print(salida)


if __name__ == "__main__":
    main(*sys.argv[1:4])
