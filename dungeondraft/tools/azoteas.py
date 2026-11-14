#!/usr/bin/env python3
"""
Azoteas de los sectores pintados → (1) textura de azotea LIMPIA (sin aparatos: se tapan con el entorno difuminado y
grano) y (2) los aparatos (aires acondicionados, claraboyas, depósitos, casetones) como objetos sueltos, para
repartirlos por edificio sin que se lea la repetición. Todo sale del arte de la crónica.

  ~/ComfyUI/.venv/bin/python3 dungeondraft/tools/azoteas.py
"""
import json, os, sys

import numpy as np
from PIL import Image, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
import ia  # noqa: E402
from recortar_calle import mayor_mancha  # noqa: E402

CRUDO = os.path.join(DD, "pack", "crudo", "calle", "azotea")
TEX = os.path.join(DD, "pack", "DelVeloVigilia", "textures")
MUESTRAS = ["comisaria", "huelin-garaje", "martiricos-laboratorio", "alameda-farmacia", "huelin-plaza", "convento-gaona"]
ESC = 128 / 50.0


def componentes(m):
    H, W = m.shape
    et = np.zeros((H, W), dtype=np.int32); n = 0; cajas = []
    for y in range(H):
        for x in range(W):
            if m[y, x] and not et[y, x]:
                n += 1; pila = [(y, x)]; et[y, x] = n; ys = [y]; xs = [x]
                while pila:
                    cy, cx = pila.pop()
                    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        ny, nx = cy + dy, cx + dx
                        if 0 <= ny < H and 0 <= nx < W and m[ny, nx] and not et[ny, nx]:
                            et[ny, nx] = n; pila.append((ny, nx)); ys.append(ny); xs.append(nx)
                cajas.append((n, min(xs), min(ys), max(xs) + 1, max(ys) + 1, len(xs)))
    return et, cajas


def main():
    objetos = {}
    limpias = []
    for s in MUESTRAS:
        f = os.path.join(CRUDO, s + ".png")
        if not os.path.exists(f):
            continue
        img = Image.open(f).convert("RGB")
        masc = np.asarray(ia.birefnet(img)).astype(np.float32) / 255
        obj = masc > 0.5
        # aparatos sueltos
        et, cajas = componentes(obj)
        for (k, x0, y0, x1, y1, area) in cajas:
            w, h = x1 - x0, y1 - y0
            if area < 120 or w > img.width * 0.5 or h > img.height * 0.5 or x0 == 0 or y0 == 0 or x1 >= img.width or y1 >= img.height:
                continue
            pad = 3
            c = img.crop((x0 - pad, y0 - pad, x1 + pad, y1 + pad))
            a = (et[y0 - pad:y1 + pad, x0 - pad:x1 + pad] == k).astype(np.float32)
            a = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.7)))
            c.putalpha(Image.fromarray(a))
            c = c.resize((round(c.width * ESC), round(c.height * ESC)), Image.LANCZOS)
            nombre = f"azotea-{s}-{k:02d}"
            c.save(os.path.join(TEX, "objects", "calle", nombre + ".png"), optimize=True)
            objetos[nombre] = {"tipo": "azotea", "sector": s, "w_m": w / 50, "h_m": h / 50}
        # textura limpia: relleno por convolución normalizada
        a = np.asarray(img).astype(np.float32)
        hueco = np.asarray(Image.fromarray((obj * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9))) > 0
        peso = (~hueco).astype(np.float32)
        relleno = np.zeros_like(a); falta = np.ones(a.shape[:2], dtype=bool)
        for radio in (10, 30, 80, 200):
            num = np.stack([np.asarray(Image.fromarray(np.clip(a[..., i] * peso, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radio))).astype(np.float32) for i in range(3)], -1)
            den = np.asarray(Image.fromarray((peso * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radio))).astype(np.float32) / 255
            ok = falta & (den > 0.15)
            relleno[ok] = (num / np.maximum(den, 1e-3)[..., None])[ok]
            falta &= ~ok
        rng = np.random.default_rng(3)
        relleno += rng.normal(0, 3.5, relleno.shape)
        out = np.where(hueco[..., None], relleno, a).clip(0, 255).astype(np.uint8)
        limpia = Image.fromarray(out)
        limpia.save(os.path.join(CRUDO, s + "-limpia.png"))
        limpias.append((s, limpia))
        print(s, "aparatos:", sum(1 for v in objetos.values() if v["sector"] == s), flush=True)
    cat_f = os.path.join(DD, "pack", "calle.json")
    cat = json.load(open(cat_f, encoding="utf-8"))
    cat = {k: v for k, v in cat.items() if v["tipo"] != "azotea"}
    cat.update(objetos)
    json.dump(cat, open(cat_f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
