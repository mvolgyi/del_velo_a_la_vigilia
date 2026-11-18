#!/usr/bin/env python3
"""
Piezas de calle de los sectores v2 generadas EN LOCAL (Z-Image Turbo + BiRefNet en ComfyUI), con los mismos prompts
del catálogo pack/piezas-v2.json (las de "sector": "v2-sectores"). Alternativa gratuita a piezas_v2.py cuando Gemini
no está disponible. Mismo destino y escala: pack/DelVeloVigilia/textures/objects/v2/<carpeta>/<id>.png a 51.2 px/pie.

Por pieza genera N candidatas y elige la de alfa más compacta (un solo objeto, centrado, sin fondo colado);
la hoja de contacto queda en pack/crudo/v2-local/hoja.jpg.

  ~/ComfyUI/.venv/bin/python3 dungeondraft/tools/piezas_sv2_local.py [id ...] [--n 3] [--forzar]
"""
import io, json, os, sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
import comfy, ia  # noqa: E402
from piezas_v2 import terminar, PACK  # noqa: E402

CRUDO = os.path.join(DD, "pack", "crudo", "v2-local")
PRE = ("Top-down game asset for a dark modern urban-horror tabletop battlemap (present-day Malaga, Spain): ONE single "
       "object seen from DIRECTLY ABOVE, strict orthographic bird's-eye view, no perspective, no side faces, centered, "
       "filling about 80% of the frame, long axis horizontal. Illustrated photorealism with crisp dark ink outlines, "
       "realistic painted materials, cold desaturated palette, worn and weathered. SUBJECT: ")
POST = (". BACKGROUND: perfectly flat plain light grey studio background, nothing else, no ground texture, no cast "
        "shadow, no vignette. Neutral even light, nothing lit or glowing. No text, no letters, no people.")


def candidata(prompt, seed):
    wf = ia._zimage(PRE + prompt + POST, 1024, 1024, seed)
    res, _ = comfy.correr(wf, ["10"])
    img = Image.open(io.BytesIO(res["10"])).convert("RGB")
    m = ia.birefnet(img).resize(img.size)
    out = img.copy()
    out.putalpha(m)
    return out


def puntaje(img):
    a = np.asarray(img.getchannel("A")).astype(np.float32) / 255
    cubre = a.mean()
    borde = np.concatenate([a[:8].ravel(), a[-8:].ravel(), a[:, :8].ravel(), a[:, -8:].ravel()]).mean()
    duro = ((a > 0.1) & (a < 0.9)).mean()
    return -abs(cubre - 0.35) - borde * 3 - duro * 2


def main(ids, n, forzar):
    cat = [p for p in json.load(open(os.path.join(DD, "pack", "piezas-v2.json"), encoding="utf8"))["piezas"]
           if p.get("sector") == "v2-sectores" and (not ids or p["id"] in ids)]
    os.makedirs(CRUDO, exist_ok=True)
    hechas = []
    for k, p in enumerate(cat):
        crudo = os.path.join(CRUDO, p["id"] + ".png")
        if os.path.exists(crudo) and not forzar:
            mejor = Image.open(crudo)
        else:
            cands = [candidata(p["prompt"], 900 + k * 31 + i) for i in range(n)]
            mejor = max(cands, key=puntaje)
            mejor.save(crudo)
        out = terminar(mejor, p["largo"])
        salida = os.path.join(PACK, p["carpeta"], p["id"] + ".png")
        os.makedirs(os.path.dirname(salida), exist_ok=True)
        out.save(salida, optimize=True)
        hechas.append((p["id"], out))
        print(f"✓ {p['id']:18} {out.size[0]}x{out.size[1]}", flush=True)
    t = 200
    cols = 8
    im = Image.new("RGB", (cols * (t + 8) + 8, ((len(hechas) + cols - 1) // cols) * (t + 26) + 8), (96, 98, 104))
    dr = ImageDraw.Draw(im)
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
    for i, (id_, img) in enumerate(hechas):
        x, y = 8 + (i % cols) * (t + 8), 8 + (i // cols) * (t + 26)
        c = img.copy(); c.thumbnail((t, t))
        im.paste(c, (x + (t - c.width) // 2, y + (t - c.height) // 2), c)
        dr.text((x, y + t + 4), id_, fill=(240, 240, 240), font=f)
    im.save(os.path.join(CRUDO, "hoja.jpg"), quality=88)
    print(os.path.join(CRUDO, "hoja.jpg"))


if __name__ == "__main__":
    a = sys.argv[1:]
    n = int(a[a.index("--n") + 1]) if "--n" in a else 3
    ids = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or a[i - 1] != "--n")]
    main(ids, n, "--forzar" in a)
