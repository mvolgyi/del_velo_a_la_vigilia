#!/usr/bin/env python3
"""
Caminos (paths) de DD para los sectores v2, hechos a mano con numpy: tiras de 512 px de largo que DD repite a lo
largo del trazo; el alto de la imagen es el ancho del trazo. Pintura vial gastada, bordillo, cumbrera de teja (de la
textura sv2-teja), canalillo de granito, baranda, reja, persiana, pretil de azotea, umbral.

  ~/ComfyUI/.venv/bin/python3 dungeondraft/tools/trazos_sv2.py
"""
import os

import numpy as np
from PIL import Image, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
PACK = os.path.join(DD, "pack", "DelVeloVigilia", "textures")
OUT = os.path.join(PACK, "paths")
rng = np.random.default_rng(11)


def ruido(h, w, escala=24, oct=3):
    out = np.zeros((h, w))
    for o in range(oct):
        s = max(1, escala // (2 ** o))
        r = rng.random((h // s + 2, w // s + 2))
        img = Image.fromarray((r * 255).astype(np.uint8)).resize((w + 2 * s, h + 2 * s), Image.BICUBIC)
        out += np.asarray(img).astype(float)[:h, :w] / 255 / (2 ** o)
    out -= out.min(); out /= max(out.max(), 1e-6)
    return out


def guardar(nombre, rgba):
    a = np.clip(rgba, 0, 255).astype(np.uint8)
    Image.fromarray(a, "RGBA").save(os.path.join(OUT, f"sv2-{nombre}.png"), optimize=True)
    print("✓", nombre, a.shape[1], "x", a.shape[0])


def pintura(nombre, color=(214, 214, 206), h=64, w=512, gasto=0.45):
    """Pintura vial gastada: banda llena con huecos de desgaste y bordes algo comidos."""
    n = ruido(h, w, 40)
    alfa = np.clip((n - gasto) * 1.5 + 0.85, 0.55, 1)
    borde = np.minimum(np.arange(h), h - 1 - np.arange(h))[:, None] / (h * 0.12)
    alfa *= np.clip(borde, 0, 1)
    rgb = np.ones((h, w, 3)) * np.array(color)[None, None] * (0.85 + 0.15 * ruido(h, w, 6))[..., None]
    guardar(nombre, np.dstack([rgb, alfa * 235]))


def bordillo():
    h, w = 40, 512
    base = 150 + 30 * ruido(h, w, 10)
    perfil = np.linspace(1.12, 0.78, h)[:, None]          # cara iluminada arriba, sombra abajo
    juntas = np.ones((h, w))
    for x in range(0, w, 128):
        juntas[:, x:x + 3] = 0.55
    v = base * perfil * juntas
    rgb = np.dstack([v, v * 0.99, v * 0.96])
    alfa = np.ones((h, w)) * 255
    alfa[:3] = 140; alfa[-3:] = 140
    guardar("bordillo", np.dstack([rgb, alfa]))


def cumbrera():
    teja = os.path.join(PACK, "patterns", "normal", "sv2-teja.png")
    h, w = 72, 512
    if os.path.exists(teja):
        t = np.asarray(Image.open(teja).convert("RGB")).astype(float)
        tira = t[: w, :h].transpose(1, 0, 2)                # canales a lo largo
        tira = tira[:h, :w]
    else:
        tira = np.ones((h, w, 3)) * np.array([150, 100, 85])
    perfil = 0.72 + 0.4 * np.sin(np.linspace(0, np.pi, h))[:, None]     # media caña: lomo claro
    rgb = tira * perfil[..., None] * 0.95
    for x in range(0, w, 64):                               # solape de las tejas de cumbrera
        rgb[:, x:x + 4] *= 0.6
    alfa = np.ones((h, w)) * 255
    alfa[:4] = 120; alfa[-4:] = 120
    guardar("cumbrera", np.dstack([rgb, alfa]))


def canalillo():
    h, w = 48, 512
    v = 112 + 40 * ruido(h, w, 8)
    v[h // 2 - 4: h // 2 + 4] *= 0.55                       # la canaleta del medio, mojada
    for x in range(0, w, 96):
        v[:, x:x + 2] *= 0.6
    guardar("canalillo", np.dstack([v, v * 0.98, v * 0.95, np.ones((h, w)) * 255]))


def baranda(nombre="baranda", h=24, w=512, paso=64, color=40):
    """Baranda de hierro vista de arriba: pasamanos continuo y postes."""
    a = np.zeros((h, w))
    a[h // 2 - 3: h // 2 + 3] = 1
    for x in range(0, w, paso):
        a[h // 2 - 7: h // 2 + 7, x: x + 8] = 1
    a = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))).astype(float)
    v = np.ones((h, w)) * color
    guardar(nombre, np.dstack([v, v, v * 1.05, a]))


def reja():
    """Reja de barrotes (la del patio de carga): barrotes juntos sobre un bastidor."""
    h, w = 28, 512
    a = np.zeros((h, w))
    a[2:6] = 1; a[-6:-2] = 1
    for x in range(0, w, 16):
        a[:, x: x + 4] = 1
    a = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(float)
    v = np.ones((h, w)) * 46
    guardar("reja", np.dstack([v, v, v * 1.06, a * 0.95]))


def persiana():
    h, w = 22, 512
    v = 150 + 25 * ruido(h, w, 6)
    for y in range(0, h, 4):
        v[y] *= 0.7
    v[:, ::128] *= 0.6
    guardar("persiana", np.dstack([v, v, v * 1.03, np.ones((h, w)) * 235]))


def pretil():
    """Pretil de azotea: murete claro con cara de sombra hacia adentro."""
    h, w = 32, 512
    v = 168 + 22 * ruido(h, w, 8)
    perfil = np.concatenate([np.linspace(1.05, 0.95, h // 2), np.linspace(0.9, 0.62, h - h // 2)])[:, None]
    v = v * perfil
    for x in range(0, w, 170):
        v[:, x:x + 2] *= 0.7
    guardar("pretil", np.dstack([v, v * 0.99, v * 0.97, np.ones((h, w)) * 255]))


def umbral():
    h, w = 40, 512
    v = 70 + 20 * ruido(h, w, 6)
    guardar("umbral", np.dstack([v, v * 0.97, v * 0.95, np.ones((h, w)) * 230]))


def ladrillo_tapiado():
    h, w = 36, 512
    rgb = np.zeros((h, w, 3))
    for fila in range(0, h, 9):
        off = 0 if (fila // 9) % 2 == 0 else 24
        for x in range(-off, w, 48):
            tono = 120 + rng.integers(-18, 18)
            rgb[fila: fila + 8, max(0, x): x + 46] = (tono * 1.05, tono * 0.82, tono * 0.72)
    rgb *= (0.85 + 0.15 * ruido(h, w, 6))[..., None]
    guardar("tapiado", np.dstack([rgb, np.ones((h, w)) * 255]))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    pintura("raya")
    pintura("linea", h=40, gasto=0.4)
    bordillo(); cumbrera(); canalillo(); baranda(); reja(); persiana(); pretil(); umbral(); ladrillo_tapiado()
