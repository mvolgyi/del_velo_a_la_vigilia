#!/usr/bin/env python3
"""
Recorta los MUEBLES FIJOS de cada plano desde su mapa pintado (assets/mapas/<id>.webp) y les saca el fondo con
BiRefNet (ComfyUI local): así el pack de Dungeondraft reusa el arte que la crónica ya tiene, en su mismo estilo.

El mapa pintado está registrado contra el plano (pintar-planos.mjs corrige la deriva: 30 px por pie, ±5 px), así
que cada mueble está en su huella del plano. Se recorta la huella con contexto, BiRefNet decide qué es objeto y
qué es piso, y el alfa se limita a la huella (+ un borde chico) para no arrastrar muros ni vecinos.

Se corre con el Python de ComfyUI (trae Pillow y numpy), con ComfyUI levantado:
  ~/ComfyUI/.venv/bin/python3 dungeondraft/tools/recortar_muebles.py [plano ...] [--sin-birefnet]

Salidas:
  dungeondraft/pack/crudo/recortes/<plano>/<n>-<tipo>.png          recorte con contexto (RGB)
  dungeondraft/pack/DelVeloVigilia/textures/objects/muebles/<plano>/<n>-<tipo>.png   objeto con alfa
  dungeondraft/pack/recortes.json                                   catálogo: huella, tipo, desc, textura
"""
import io, json, os, sys

import numpy as np
from PIL import Image, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
RAIZ = os.path.dirname(DD)
sys.path.insert(0, AQUI)
import comfy  # noqa: E402

PX_PIE = 30            # mapa pintado
PX_PIE_DD = 256 / 5    # textura de DD: 256 px por casilla de 5 pies
CONTEXTO = 2.0         # pies de contexto alrededor de la huella para BiRefNet
BORDE = 0.35           # pies fuera de la huella que puede conservar el alfa (sombra de contacto, bordes)
FIJOS = {"camilla-medica", "rack", "escritorio", "cama", "heladera", "mesada", "estante", "casillero", "corcho",
         "mostrador", "lector", "relicario", "nicho", "altar", "columna", "banco", "pila", "escalera", "trampilla",
         "inodoro", "lavabo", "ducha", "contenedor", "maquina"}
SALIDA_CRUDO = os.path.join(DD, "pack", "crudo", "recortes")
SALIDA_OBJ = os.path.join(DD, "pack", "DelVeloVigilia", "textures", "objects", "muebles")
CATALOGO = os.path.join(DD, "pack", "recortes.json")


def planos():
    out = []
    for f in sorted(os.listdir(os.path.join(RAIZ, "content", "planos"))):
        if f.endswith(".json"):
            d = json.load(open(os.path.join(RAIZ, "content", "planos", f), encoding="utf-8"))
            out += d.get("planos", [d])
    return out


def es_fijo(m):
    if "fijo" in m:
        return bool(m["fijo"])
    return m["tipo"] in FIJOS


def birefnet(png_bytes, nombre):
    tmp = os.path.join(SALIDA_CRUDO, ".tmp-" + nombre + ".png")
    with open(tmp, "wb") as f:
        f.write(png_bytes)
    n = comfy.subir(tmp)
    os.remove(tmp)
    wf = {
        "1": {"class_type": "LoadImage", "inputs": {"image": n}},
        "2": {"class_type": "LoadBackgroundRemovalModel", "inputs": {"bg_removal_name": "birefnet.safetensors"}},
        "3": {"class_type": "RemoveBackground", "inputs": {"bg_removal_model": ["2", 0], "image": ["1", 0]}},
        "4": {"class_type": "MaskToImage", "inputs": {"mask": ["3", 0]}},
        "5": {"class_type": "SaveImage", "inputs": {"images": ["4", 0], "filename_prefix": "dvv-mascara"}},
    }
    res, _ = comfy.correr(wf, ["5"])
    return Image.open(io.BytesIO(res["5"])).convert("L")


def main():
    args = sys.argv[1:]
    sin_ia = "--sin-birefnet" in args
    pedidos = {a for a in args if not a.startswith("--")}
    catalogo = json.load(open(CATALOGO, encoding="utf-8")) if os.path.exists(CATALOGO) else {}
    for p in planos():
        if pedidos and p["id"] not in pedidos:
            continue
        ruta = os.path.join(RAIZ, "assets", "mapas", p["id"] + ".webp")
        if not os.path.exists(ruta):
            print("sin mapa pintado:", p["id"]); continue
        mapa = Image.open(ruta).convert("RGB")
        W, H = mapa.size
        os.makedirs(os.path.join(SALIDA_CRUDO, p["id"]), exist_ok=True)
        os.makedirs(os.path.join(SALIDA_OBJ, p["id"]), exist_ok=True)
        for i, m in enumerate(p.get("muebles", [])):
            if not es_fijo(m) or m["tipo"] == "lector":
                continue
            nombre = f"{i:02d}-{m['tipo']}"
            x0, y0, x1, y1 = m["x"] - CONTEXTO, m["y"] - CONTEXTO, m["x"] + m["w"] + CONTEXTO, m["y"] + m["h"] + CONTEXTO
            caja = [max(0, round(x0 * PX_PIE)), max(0, round(y0 * PX_PIE)), min(W, round(x1 * PX_PIE)), min(H, round(y1 * PX_PIE))]
            recorte = mapa.crop(caja)
            ruta_crudo = os.path.join(SALIDA_CRUDO, p["id"], nombre + ".png")
            recorte.save(ruta_crudo)
            # Huella (+ borde) en coordenadas del recorte.
            hx0 = (m["x"] - BORDE) * PX_PIE - caja[0]; hy0 = (m["y"] - BORDE) * PX_PIE - caja[1]
            hx1 = (m["x"] + m["w"] + BORDE) * PX_PIE - caja[0]; hy1 = (m["y"] + m["h"] + BORDE) * PX_PIE - caja[1]
            limite = Image.new("L", recorte.size, 0)
            limite.paste(255, (round(hx0), round(hy0), round(hx1), round(hy1)))
            limite = limite.filter(ImageFilter.GaussianBlur(2))
            if sin_ia:
                alfa = limite
            else:
                buf = io.BytesIO(); recorte.save(buf, "PNG")
                masc = birefnet(buf.getvalue(), nombre)
                a = np.asarray(masc).astype(np.float32) / 255.0
                a = np.clip((a - 0.08) / 0.84, 0, 1)
                # Si BiRefNet no ve nada en la huella (muebles chatos: escaleras, nichos), se usa la huella entera.
                lim = np.asarray(limite).astype(np.float32) / 255.0
                cubre = (a * lim).sum() / max(1.0, lim.sum())
                if cubre < 0.35 or m["tipo"] in ("escalera", "nicho", "trampilla", "corcho"):
                    a = np.maximum(a, lim)
                a = a * lim
                alfa = Image.fromarray((a * 255).astype(np.uint8))
            rgba = recorte.copy(); rgba.putalpha(alfa)
            # Recorte final: la huella + BORDE, escalada a 256 px por casilla de 5 pies.
            fin = rgba.crop((round(hx0), round(hy0), round(hx1), round(hy1)))
            wf_pies, hf_pies = m["w"] + 2 * BORDE, m["h"] + 2 * BORDE
            fin = fin.resize((max(4, round(wf_pies * PX_PIE_DD)), max(4, round(hf_pies * PX_PIE_DD))), Image.LANCZOS)
            rel = f"textures/objects/muebles/{p['id']}/{nombre}.png"
            fin.save(os.path.join(DD, "pack", "DelVeloVigilia", rel), optimize=True)
            catalogo[f"{p['id']}/{nombre}"] = {"plano": p["id"], "indice": i, "tipo": m["tipo"], "desc": m.get("desc"),
                                               "x": m["x"], "y": m["y"], "w": m["w"], "h": m["h"], "borde": BORDE,
                                               "textura": rel}
            print("ok", p["id"], nombre, flush=True)
    json.dump(catalogo, open(CATALOGO, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
