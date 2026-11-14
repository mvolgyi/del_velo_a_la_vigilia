#!/usr/bin/env python3
"""
Muestras de superficies de calle desde los sectores pintados (assets/mapas/sectores/<id>.webp): para cada clase
(asfalto, acera, losa, césped, tierra, arena, mar, hormigón, azotea) el mayor cuadrado limpio, lejos de farolas (la
luz pintada no se reusa), árboles y bordes. La clase de cada punto sale de la misma geometría OSM (sector_geo.mjs).

  ~/ComfyUI/.venv/bin/python3 dungeondraft/tools/muestras_sectores.py
Salida: dungeondraft/pack/crudo/calle/<clase>/<sector>.png (+ calle.json)
"""
import json, os, glob

import numpy as np
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
RAIZ = os.path.dirname(DD)
R = 0.25          # metros por píxel de la máscara
SALIDA = os.path.join(DD, "pack", "crudo", "calle")
CLASES = ["acera", "asfalto", "losa", "cesped", "tierra", "arena", "mar", "hormigon", "azotea"]


def mascaras(g):
    pxm = g["pxPorMetro"]
    W, H = int(g["W"] / pxm / R), int(g["H"] / pxm / R)
    k = 1 / (pxm * R)
    cls = Image.new("L", (W, H), 1)   # 1 = acera (suelo urbano por defecto)
    d = ImageDraw.Draw(cls)
    pol = lambda p, v: [d.polygon([(x * k, y * k) for x, y in r], fill=v) for r in p["ext"] if len(r) > 2]
    for p in g["puertoSuelo"]: pol(p, 8)
    for v in g["verde"]:
        t = v["tags"]
        pol(v, 5 if (t.get("landuse") == "cemetery" or t.get("amenity") == "grave_yard") else 4)
    for p in g["playa"]: pol(p, 6)
    if g["mar"]:
        m = g["mar"]
        a = np.array(m["m"], dtype=np.uint8).reshape(m["filas"], m["cols"])
        mm = Image.fromarray(a * 255).resize((W, H), Image.NEAREST)
        cls.paste(7, mask=mm)
        d = ImageDraw.Draw(cls)
    for p in g["aguas"]: pol(p, 7)
    for c in sorted(g["calles"], key=lambda c: -c["prio"]):
        pts = [(x * k, y * k) for x, y in c["l"]]
        if len(pts) < 2: continue
        if c["acera"]:
            d.line(pts, fill=1, width=int((c["ancho"] + 4) / R), joint="curve")
        v = 2 if c["sup"] == "asfalto" else 3
        d.line(pts, fill=v, width=int(c["ancho"] / R), joint="curve")
    for e in g["edificios"]: pol(e, 9)
    a = np.array(cls)
    # vetos: farolas (luz pintada), árboles, bordes de clase
    veto = np.zeros_like(a, dtype=bool)
    yy, xx = np.mgrid[0:H, 0:W]
    for f in g["farolas"]:
        veto |= (xx - f["x"] * k) ** 2 + (yy - f["y"] * k) ** 2 < (11 / R) ** 2
    for t in g["arboles"]:
        veto |= (xx - t["x"] * k) ** 2 + (yy - t["y"] * k) ** 2 < ((t["radio"] / pxm + 1.5) / R) ** 2
    return a, veto, k


def mayor_cuadrado(ok):
    H, W = ok.shape
    dp = np.zeros((H + 1, W + 1), dtype=np.int32)
    best = (0, 0, 0)
    for y in range(H):
        fila = dp[y]; nueva = dp[y + 1]
        for x in range(W):
            if ok[y, x]:
                v = 1 + min(fila[x + 1], nueva[x], fila[x])
                nueva[x + 1] = v
                if v > best[0]:
                    best = (v, x - v + 1, y - v + 1)
    return best


def erosionar(m, n):
    out = m.copy()
    for _ in range(n):
        o = out.copy()
        o[1:] &= out[:-1]; o[:-1] &= out[1:]; o[:, 1:] &= out[:, :-1]; o[:, :-1] &= out[:, 1:]
        out = o
    return out


def main():
    meta = []
    for f in sorted(glob.glob(os.path.join(DD, "sectores", "*.geo.json"))):
        g = json.load(open(f, encoding="utf-8"))
        ruta = os.path.join(RAIZ, "assets", "mapas", "sectores", g["id"] + ".webp")
        if not os.path.exists(ruta): continue
        img = Image.open(ruta).convert("RGB")
        a, veto, k = mascaras(g)
        esc = img.width / (a.shape[1])
        for v, nombre in enumerate(["", "acera", "asfalto", "losa", "cesped", "tierra", "arena", "mar", "hormigon", "azotea"]):
            if not nombre: continue
            ok = erosionar(a == v, 4) & ~veto
            n, x, y = mayor_cuadrado(ok)
            lado = n * R
            if lado < 3: continue
            caja = (round(x * esc), round(y * esc), round((x + n) * esc), round((y + n) * esc))
            dd = os.path.join(SALIDA, nombre); os.makedirs(dd, exist_ok=True)
            img.crop(caja).save(os.path.join(dd, g["id"] + ".png"))
            meta.append({"clase": nombre, "sector": g["id"], "lado_m": lado})
            print(f"{nombre:9s} {lado:5.1f} m  {g['id']}", flush=True)
    json.dump(meta, open(os.path.join(SALIDA, "..", "calle.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
