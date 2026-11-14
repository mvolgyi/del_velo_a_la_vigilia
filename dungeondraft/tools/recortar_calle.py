#!/usr/bin/env python3
"""
Objetos de calle recortados de los sectores pintados con BiRefNet: árboles (en las posiciones que sectores.mjs les
dio) y farolas (en las de content/sectores/geo). Escala de los sectores: 128 px/m en la textura de DD.

  ~/ComfyUI/.venv/bin/python3 dungeondraft/tools/recortar_calle.py [--max-arboles N]
Salida: pack/DelVeloVigilia/textures/objects/calle/{arbol,cipres,farola}-<sector>-<n>.png  y  pack/calle.json
"""
import glob, json, os, sys

import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
RAIZ = os.path.dirname(DD)
sys.path.insert(0, AQUI)
import ia  # noqa: E402

PXM = 128 / 50.0      # escala de px del sector pintado a px de DD
SAL = os.path.join(DD, "pack", "DelVeloVigilia", "textures", "objects", "calle")
CRUDO = os.path.join(DD, "pack", "crudo", "objetos-calle")


def mayor_mancha(a, umbral=0.5):
    """Se queda con la componente conexa más grande (y lo que esté cerca del centro)."""
    m = a > umbral
    H, W = m.shape
    etiqueta = np.zeros((H, W), dtype=np.int32)
    n = 0; tam = {}
    for y in range(H):
        for x in range(W):
            if m[y, x] and not etiqueta[y, x]:
                n += 1; pila = [(y, x)]; etiqueta[y, x] = n; c = 0
                while pila:
                    cy, cx = pila.pop(); c += 1
                    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        ny, nx = cy + dy, cx + dx
                        if 0 <= ny < H and 0 <= nx < W and m[ny, nx] and not etiqueta[ny, nx]:
                            etiqueta[ny, nx] = n; pila.append((ny, nx))
                tam[n] = c
    if not tam:
        return a * 0
    centro = etiqueta[H // 2, W // 2]
    k = centro if centro else max(tam, key=tam.get)
    return a * (etiqueta == k)


def recortar(img, cx, cy, r, nombre, centro_obligado=True):
    caja = (round(cx - r), round(cy - r), round(cx + r), round(cy + r))
    c = img.crop(caja)
    os.makedirs(CRUDO, exist_ok=True)
    c.save(os.path.join(CRUDO, nombre + ".png"))
    m = np.asarray(ia.birefnet(c)).astype(np.float32) / 255
    m = np.clip((m - 0.08) / 0.84, 0, 1)
    m = mayor_mancha(m)
    if m[m.shape[0] // 2 - 2:m.shape[0] // 2 + 3, m.shape[1] // 2 - 2:m.shape[1] // 2 + 3].mean() < 0.3 and centro_obligado:
        return None
    rgba = c.copy(); rgba.putalpha(Image.fromarray((m * 255).astype(np.uint8)))
    return rgba.resize((round(c.width * PXM), round(c.height * PXM)), Image.LANCZOS)


def main():
    maxa = 6
    if "--max-arboles" in sys.argv:
        maxa = int(sys.argv[sys.argv.index("--max-arboles") + 1])
    os.makedirs(SAL, exist_ok=True)
    cat = {}
    for f in sorted(glob.glob(os.path.join(DD, "sectores", "*.geo.json"))):
        g = json.load(open(f, encoding="utf-8"))
        ruta = os.path.join(RAIZ, "assets", "mapas", "sectores", g["id"] + ".webp")
        img = Image.open(ruta).convert("RGB")
        k = img.width / g["W"]
        n = 0
        for i, t in enumerate(sorted(g["arboles"], key=lambda t: -t["radio"])):
            if n >= maxa:
                break
            tipo = "cipres" if t["cipres"] else "arbol"
            nombre = f"{tipo}-{g['id']}-{i:02d}"
            o = recortar(img, t["x"] * k, t["y"] * k, t["radio"] * k * 1.5, nombre)
            if o is None:
                continue
            o.save(os.path.join(SAL, nombre + ".png"), optimize=True)
            cat[nombre] = {"tipo": tipo, "sector": g["id"], "radio_m": t["radio"] / g["pxPorMetro"]}
            n += 1
        for i, fl in enumerate(g["farolas"][:2]):
            nombre = f"farola-{g['id']}-{i:02d}"
            o = recortar(img, fl["x"] * k, fl["y"] * k, 1.4 * g["pxPorMetro"] * k, nombre)
            if o is None:
                continue
            o.save(os.path.join(SAL, nombre + ".png"), optimize=True)
            cat[nombre] = {"tipo": "farola", "sector": g["id"]}
        print(g["id"], n, "árboles", flush=True)
    json.dump(cat, open(os.path.join(DD, "pack", "calle.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
