#!/usr/bin/env python3
"""
Texturas de calle del pack (escala de los sectores: 1 casilla de DD = 2 m → 128 px/m) a partir de las muestras de
los sectores pintados (muestras_sectores.py). Mismo método que hacer_texturas.py: baldosas barajadas donde hay grilla,
costuras repintadas a denoise bajo donde la superficie es estocástica. 1024² = 8 m.

  ~/ComfyUI/.venv/bin/python3 dungeondraft/tools/hacer_texturas_calle.py [id ...]
"""
import os, sys

import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
import ia  # noqa: E402

PACK = os.path.join(DD, "pack", "DelVeloVigilia", "textures")
CRUDO = os.path.join(DD, "pack", "crudo", "calle")
PXM_SRC = 50.0
PXM = 128.0
LADO = 8.0
ESTILO = ("seamless tileable ground texture seen from directly overhead at night after rain, flat top-down "
          "orthographic view filling the frame edge to edge, no perspective. Illustrated photorealism for a modern "
          "urban-horror battlemap: crisp dark ink outlines, realistic painted materials, cold desaturated palette. "
          "No objects, no light sources, no text.")

BALDOSAS = {   # id: (muestras, paso en metros)
    "calle-acera": (["acera/alameda-farmacia.png", "acera/malagueta.png", "acera/martiricos-laboratorio.png",
                     "acera/perchel-estacion.png"], 0.4),
}
PISOS = {      # id: (muestra, categoría, descripción)
    "calle-asfalto":  ("asfalto/malagueta.png", "terreno", "dark wet asphalt road surface with fine aggregate"),
    "calle-asfalto-b": ("asfalto/martiricos-laboratorio.png", "terreno", "dark wet blue-grey asphalt with faint reflections"),
    "calle-cesped":   ("cesped/huelin-garaje.png", "terreno", "dark wet lawn grass at night"),
    "calle-arena":    ("arena/malagueta.png", "terreno", "dull grey beach sand at night"),
    "calle-mar":      ("mar/muelle-uno.png", "terreno", "dark petrol-blue sea water with small ripples"),
    "calle-hormigon": ("hormigon/muelle-uno.png", "patron", "grey concrete quay slabs with joints"),
    "calle-losa":     ("losa/alameda-farmacia.png", "patron", "grey granite paving slabs in running bond"),
    "calle-tejado":   ("azotea/cementerio-ingles.png", "patron", "old red clay roof tiles in overlapping rows, weathered and dark"),
    "calle-azotea":   ("azotea/huelin-garaje.png", "patron", "flat grey-violet building roof with damp stains"),
    "calle-azotea-b": ("azotea/comisaria.png", "patron", "flat grey building roof with damp stains"),
}


def _fase(img, paso_px, eje):
    g = np.abs(np.diff(np.asarray(img.convert("L")).astype(float), axis=eje)).mean(axis=1 - eje)
    plegado = np.zeros(paso_px)
    for i, v in enumerate(g):
        plegado[i % paso_px] += v
    return int(np.argmax(plegado))


def baldosas(id_, rels, paso, seed=7):
    rng = np.random.default_rng(seed)
    paso_px = round(paso * PXM)
    celdas = []
    for rel in rels:
        src = Image.open(os.path.join(CRUDO, rel)).convert("RGB")
        e = PXM / PXM_SRC
        src = src.resize((round(src.width * e), round(src.height * e)), Image.LANCZOS)
        fx, fy = _fase(src, paso_px, 1), _fase(src, paso_px, 0)
        for y in range(fy, src.height - paso_px + 1, paso_px):
            for x in range(fx, src.width - paso_px + 1, paso_px):
                celdas.append(src.crop((x, y, x + paso_px, y + paso_px)))
    n = round(LADO / paso)
    out = Image.new("RGB", (n * paso_px, n * paso_px))
    for j in range(n):
        for i in range(n):
            out.paste(celdas[int(rng.integers(len(celdas)))], (i * paso_px, j * paso_px))
    dest = os.path.join(PACK, "patterns/normal", f"{id_}.png")
    out.save(dest, optimize=True)
    return dest, len(celdas)


def piso(id_, rel, cat, desc, seed=11):
    src = Image.open(os.path.join(CRUDO, rel)).convert("RGB")
    if src.width / PXM_SRC > LADO:
        n = round(LADO * PXM_SRC)
        src = src.crop((0, 0, n, n))
    lado = src.width / PXM_SRC
    prompt = f"{desc}. {ESTILO}"
    base = ia.tileable(src.resize((512, 512), Image.LANCZOS), prompt, seed, denoise=0.35)
    px = max(64, round(lado * PXM))
    if px >= 1024:
        grande = base.resize((1024, 1024), Image.LANCZOS)
    else:
        t = base.resize((px, px), Image.LANCZOS)
        reps = -(-1024 // px)
        grande = Image.fromarray(np.tile(np.asarray(t), (reps, reps, 1))[:1024, :1024])
        grande = ia.img2img(grande, prompt, seed + 10, denoise=0.28)
        grande = ia.tileable(grande, prompt, seed + 20, denoise=0.3)
    dest = os.path.join(PACK, "patterns/normal" if cat == "patron" else "terrain", f"{id_}.png")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    grande.save(dest, optimize=True)
    return dest


def main():
    pedidos = set(sys.argv[1:])
    for id_, (rels, paso) in BALDOSAS.items():
        if not pedidos or id_ in pedidos:
            print("baldosas", id_, *baldosas(id_, rels, paso), flush=True)
    for id_, args in PISOS.items():
        if not pedidos or id_ in pedidos:
            print("piso", id_, piso(id_, *args), flush=True)


if __name__ == "__main__":
    main()
