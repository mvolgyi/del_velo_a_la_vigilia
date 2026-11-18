#!/usr/bin/env python3
"""
Prueba D6 (PLAN-v2): pasada de armonización con Gemini sobre un export de Dungeondraft. El modelo recibe la imagen
y la repinta con el estilo de los mapas de la crónica SIN mover nada; después se reescala al tamaño exacto del export
y se mide cuánto se corrió (correlación de bordes) para decidir si la geometría sigue sirviendo.

  ~/ComfyUI/.venv/bin/python3 dungeondraft/tools/armonizar.py MAPA.webp SALIDA.webp
"""
import base64, io, json, os, sys, urllib.request

import numpy as np
from PIL import Image, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from piezas_v2 import clave, RAIZ, ENDPOINT  # noqa: E402

PROMPT = ("Repaint this top-down battlemap so that it looks hand-painted by the same artist as a published modern-horror "
          "battlemap pack, keeping it EXACTLY as it is: every wall, door gap, window, piece of furniture, crate, bed, "
          "stain and street element must stay in exactly the same position, size and orientation. Do not add, remove, "
          "move, resize or rotate anything. Do not add any text, letters, numbers, people, light glows, lamps or doors. "
          "Keep the strict orthographic top-down view and the same framing edge to edge. Only unify the rendering: crisp "
          "confident dark ink outlines on walls and objects, richer painted material texture on floors (subtle wear, "
          "grime in corners), soft ambient occlusion at the foot of walls, cold desaturated palette (hospital blue-greys, "
          "wet charcoal asphalt), night.")


def bordes(img, n=600):
    g = img.convert("L").resize((n, round(n * img.height / img.width)), Image.LANCZOS).filter(ImageFilter.FIND_EDGES)
    a = np.asarray(g).astype(np.float32)
    return (a - a.mean()) / (a.std() + 1e-6)


def main():
    src, dst = sys.argv[1], sys.argv[2]
    img = Image.open(src).convert("RGB")
    buf = io.BytesIO(); img.save(buf, "PNG")
    cfg = json.load(open(os.path.join(RAIZ, "tools", "arte.config.json"), encoding="utf8"))
    cuerpo = {"contents": [{"parts": [{"inlineData": {"mimeType": "image/png", "data": base64.b64encode(buf.getvalue()).decode()}},
                                      {"text": PROMPT}]}],
              "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "4:3", "imageSize": "2K"}}}
    req = urllib.request.Request(f"{ENDPOINT}/{cfg['modelo']}:generateContent", data=json.dumps(cuerpo).encode(),
                                 headers={"x-goog-api-key": clave(), "Content-Type": "application/json"})
    datos = json.load(urllib.request.urlopen(req, timeout=600))
    parte = next(p for p in datos["candidates"][0]["content"]["parts"] if "inlineData" in p)
    out = Image.open(io.BytesIO(base64.b64decode(parte["inlineData"]["data"]))).convert("RGB").resize(img.size, Image.LANCZOS)
    out.save(dst, quality=88)
    a, b = bordes(img), bordes(out)
    corr = float((a * b).mean())
    # corrimiento: mejor desplazamiento entero (±8 px a 600 de ancho) por correlación
    mejor = max(((dx, dy) for dx in range(-8, 9) for dy in range(-8, 9)),
                key=lambda d: float((np.roll(b, d, axis=(1, 0)) * a).mean()))
    print(json.dumps({"salida": dst, "correlacion_bordes": round(corr, 3), "corrimiento_px_a_600": mejor}))


if __name__ == "__main__":
    main()
