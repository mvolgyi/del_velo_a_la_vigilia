#!/usr/bin/env python3
"""
Busca en cada mapa pintado el mayor cuadrado de piso LIBRE (sin muebles ni muros) de cada habitación y lo guarda
como muestra, agrupada por tipo de piso del plano. De ahí salen las texturas de piso del pack (reuso del arte de la
crónica). También muestrea el exterior de cada plano (`fondo`).

  ~/ComfyUI/.venv/bin/python3 dungeondraft/tools/muestras_pisos.py
Salida: dungeondraft/pack/crudo/pisos/<piso>/<plano>--<sala>.png y pisos.json (lado en pies, origen)
"""
import json, os, re

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
RAIZ = os.path.dirname(DD)
PX = 30
SALIDA = os.path.join(DD, "pack", "crudo", "pisos")
MARGEN_MURO = 0.8     # pies desde el muro
MARGEN_MUEBLE = 0.7


def planos():
    out = []
    for f in sorted(os.listdir(os.path.join(RAIZ, "content", "planos"))):
        if f.endswith(".json"):
            d = json.load(open(os.path.join(RAIZ, "content", "planos", f), encoding="utf-8"))
            out += d.get("planos", [d])
    return out


def mayor_cuadrado(libre, W, H):
    """libre[y][x] bool en celdas de medio pie: mayor cuadrado libre (programación dinámica)."""
    best = (0, 0, 0)
    dp = [[0] * (W + 1) for _ in range(H + 1)]
    for y in range(H):
        for x in range(W):
            if libre[y][x]:
                dp[y + 1][x + 1] = 1 + min(dp[y][x + 1], dp[y + 1][x], dp[y][x])
                if dp[y + 1][x + 1] > best[0]:
                    best = (dp[y + 1][x + 1], x, y)
    n, x, y = best
    return n, x - n + 1, y - n + 1


def slug(s):
    s = s.lower()
    for a, b in zip("áéíóúñü", "aeiounu"):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def main():
    meta = []
    for p in planos():
        ruta = os.path.join(RAIZ, "assets", "mapas", p["id"] + ".webp")
        if not os.path.exists(ruta):
            continue
        mapa = Image.open(ruta).convert("RGB")
        Wp, Hp = p["ancho"], p["alto"]
        R = 2  # celdas por pie
        W, H = int(Wp * R), int(Hp * R)
        ocupado = [[False] * W for _ in range(H)]

        def marcar(x0, y0, x1, y1):
            for y in range(max(0, int(y0 * R)), min(H, int(y1 * R + 0.999))):
                for x in range(max(0, int(x0 * R)), min(W, int(x1 * R + 0.999))):
                    ocupado[y][x] = True
        for m in p.get("muebles", []):
            marcar(m["x"] - MARGEN_MUEBLE, m["y"] - MARGEN_MUEBLE, m["x"] + m["w"] + MARGEN_MUEBLE, m["y"] + m["h"] + MARGEN_MUEBLE)
        salas = p.get("habitaciones", [])
        # exterior: todo lo que no es habitación (con margen)
        dentro = [[False] * W for _ in range(H)]
        for h in salas:
            for y in range(max(0, int((h["y"] - MARGEN_MURO) * R)), min(H, int((h["y"] + h["h"] + MARGEN_MURO) * R))):
                for x in range(max(0, int((h["x"] - MARGEN_MURO) * R)), min(W, int((h["x"] + h["w"] + MARGEN_MURO) * R))):
                    dentro[y][x] = True
        regiones = [(h["nombre"], h["piso"], h["x"], h["y"], h["w"], h["h"]) for h in salas]
        for nombre, piso, hx, hy, hw, hh in regiones:
            libre = [[False] * W for _ in range(H)]
            for y in range(int((hy + MARGEN_MURO) * R), int((hy + hh - MARGEN_MURO) * R)):
                for x in range(int((hx + MARGEN_MURO) * R), int((hx + hw - MARGEN_MURO) * R)):
                    if 0 <= x < W and 0 <= y < H and not ocupado[y][x]:
                        libre[y][x] = True
            n, x, y = mayor_cuadrado(libre, W, H)
            lado = n / R
            if lado < 3:
                continue
            caja = (round(x / R * PX), round(y / R * PX), round((x + n) / R * PX), round((y + n) / R * PX))
            d = os.path.join(SALIDA, piso)
            os.makedirs(d, exist_ok=True)
            f = os.path.join(d, f"{p['id']}--{slug(nombre)}.png")
            mapa.crop(caja).save(f)
            meta.append({"piso": piso, "plano": p["id"], "sala": nombre, "lado_pies": lado, "archivo": os.path.relpath(f, DD)})
        # exterior
        libre = [[not dentro[y][x] and not ocupado[y][x] for x in range(W)] for y in range(H)]
        n, x, y = mayor_cuadrado(libre, W, H)
        if n / R >= 3:
            ext = "exterior-" + (p.get("fondo") or p.get("paleta"))
            d = os.path.join(SALIDA, ext)
            os.makedirs(d, exist_ok=True)
            f = os.path.join(d, f"{p['id']}.png")
            mapa.crop((round(x / R * PX), round(y / R * PX), round((x + n) / R * PX), round((y + n) / R * PX))).save(f)
            meta.append({"piso": ext, "plano": p["id"], "sala": "exterior", "lado_pies": n / R, "archivo": os.path.relpath(f, DD)})
    meta.sort(key=lambda m: (m["piso"], -m["lado_pies"]))
    json.dump(meta, open(os.path.join(DD, "pack", "crudo", "pisos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for m in meta:
        print(f"{m['piso']:22s} {m['lado_pies']:5.1f}  {m['plano']} / {m['sala']}")


if __name__ == "__main__":
    main()
