#!/usr/bin/env python3
"""
Piezas nuevas del pack v2 desde dungeondraft/pack/piezas-v2.json.

  gemini  objeto suelto con el estilo 'tile' de tools/arte.config.json (fondo chroma) → alfa por chroma.
  zimage  calcomanía local (Z-Image Turbo en ComfyUI) sobre blanco → alfa = oscuridad (mancha que multiplica).

Crudos en pack/crudo/v2/<id>.png (no se regeneran si existen; --forzar id,id). Salida en
pack/DelVeloVigilia/textures/objects/v2/<carpeta>/<id>.png a 51.2 px/pie (256 px por casilla de 5 pies).

  ~/ComfyUI/.venv/bin/python3 dungeondraft/tools/piezas_v2.py [--solo id,id] [--forzar id,id] [--hilos 4]
"""
import argparse, base64, json, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from PIL import Image, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
RAIZ = os.path.dirname(DD)
sys.path.insert(0, AQUI)

CATALOGO = os.path.join(DD, "pack", "piezas-v2.json")
CRUDO = os.path.join(DD, "pack", "crudo", "v2")
PACK = os.path.join(DD, "pack", "DelVeloVigilia", "textures", "objects", "v2")
PXP = 51.2
ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models"


def clave():
    if os.environ.get("GOOGE_AI_STUDIO_API_KEY"):
        return os.environ["GOOGE_AI_STUDIO_API_KEY"]
    for linea in open(os.path.join(RAIZ, ".env"), encoding="utf8"):
        linea = linea.strip()
        if linea.startswith("export "):
            linea = linea[7:]
        if linea.startswith("GOOGE_AI_STUDIO_API_KEY="):
            return linea.split("=", 1)[1].strip().strip('"').strip("'")
    raise SystemExit("falta GOOGE_AI_STUDIO_API_KEY")


def gemini(p, cfg, k):
    e = cfg["estilos"]["tile"]
    cuerpo = {"contents": [{"parts": [{"text": e["prefijo"] + p["prompt"] + e["sufijo"]}]}],
              "generationConfig": {"responseModalities": ["IMAGE"],
                                   "imageConfig": {"aspectRatio": p.get("aspecto", "1:1"), "imageSize": "1K"}}}
    req = urllib.request.Request(f"{ENDPOINT}/{cfg['modelo']}:generateContent", data=json.dumps(cuerpo).encode(),
                                 headers={"x-goog-api-key": k, "Content-Type": "application/json"})
    datos = json.load(urllib.request.urlopen(req, timeout=300))
    if "error" in datos:
        raise RuntimeError(datos["error"].get("message"))
    for parte in datos["candidates"][0]["content"]["parts"]:
        if "inlineData" in parte:
            return base64.b64decode(parte["inlineData"]["data"])
    raise RuntimeError("sin imagen: " + str(datos["candidates"][0].get("finishReason")))


def zimage(p, seed=5):
    import io
    import comfy, ia
    wf = ia._zimage(p["prompt"] + ". Plain white background, nothing else, no text.", 1024, 1024, seed)
    res, _ = comfy.correr(wf, ["10"])
    return res["10"]


def recortar_chroma(img):
    """Fondo chroma por distancia al color REAL del fondo (medido en el borde): Gemini no siempre usa #00FF00."""
    a = np.asarray(img.convert("RGB")).astype(np.float32) / 255
    borde = np.concatenate([a[:4].reshape(-1, 3), a[-4:].reshape(-1, 3), a[:, :4].reshape(-1, 3), a[:, -4:].reshape(-1, 3)])
    fondo = np.median(borde, 0)
    dist = np.linalg.norm(a - fondo, axis=-1)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    verde = g - np.maximum(r, b)
    alfa = np.clip((dist - 0.09) / 0.16, 0, 1)
    if fondo[1] - max(fondo[0], fondo[2]) > 0.25:  # fondo verde intenso: además, lo muy verde es fondo
        alfa = np.minimum(alfa, np.clip(1 - (verde - 0.30) / 0.25, 0, 1))
    g2 = np.minimum(g, np.maximum(r, b) * 1.08)
    rgb = np.stack([r, np.where(alfa < 1, g2, g), b], -1)
    m = Image.fromarray((alfa * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.6))
    out = Image.fromarray((rgb * 255).astype(np.uint8))
    out.putalpha(m)
    return out


def recortar_blanco(img, tope=0.9):
    a = np.asarray(img.convert("RGB")).astype(np.float32) / 255
    L = a.mean(-1)
    alfa = np.clip((0.95 - L) / 0.65, 0, 1) ** 0.85
    # bordes del cuadro: se apaga hacia afuera (una mancha nunca termina recta)
    n = a.shape[0]
    t = np.minimum(np.arange(n), n - 1 - np.arange(n)) / (n * 0.12)
    t = np.clip(t, 0, 1)
    alfa *= np.outer(t, t)
    alfa = np.clip(alfa * tope, 0, 1)
    seguro = np.maximum(alfa, 1e-3)[..., None]
    rgb = np.clip((a - (1 - alfa[..., None])) / seguro, 0, 1)
    out = Image.fromarray((rgb * 255).astype(np.uint8))
    out.putalpha(Image.fromarray((alfa * 255).astype(np.uint8)))
    return out


def terminar(img, largo):
    bbox = img.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    if bbox:
        img = img.crop(bbox)
    px = max(16, round(largo * PXP))
    esc = px / max(img.size)
    return img.resize((max(1, round(img.width * esc)), max(1, round(img.height * esc))), Image.LANCZOS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solo")
    ap.add_argument("--forzar", default="")
    ap.add_argument("--hilos", type=int, default=4)
    args = ap.parse_args()
    cat = json.load(open(CATALOGO, encoding="utf8"))["piezas"]
    if args.solo:
        ids = set(args.solo.split(","))
        cat = [p for p in cat if p["id"] in ids]
    forzar = set(filter(None, args.forzar.split(",")))
    cfg = json.load(open(os.path.join(RAIZ, "tools", "arte.config.json"), encoding="utf8"))
    os.makedirs(CRUDO, exist_ok=True)
    k = clave() if any(p["motor"] == "gemini" for p in cat) else None

    def crudo(p):
        dest = os.path.join(CRUDO, p["id"] + ".png")
        if os.path.exists(dest) and p["id"] not in forzar:
            return p, dest, "existía"
        try:
            datos = gemini(p, cfg, k) if p["motor"] == "gemini" else zimage(p)
        except Exception as ex:  # noqa: BLE001
            return p, None, f"ERROR {ex}"
        with open(dest, "wb") as f:
            f.write(datos)
        return p, dest, "nuevo"

    gem = [p for p in cat if p["motor"] == "gemini"]
    zim = [p for p in cat if p["motor"] == "zimage"]
    resultados = []
    with ThreadPoolExecutor(args.hilos) as ex:
        futuros = [ex.submit(crudo, p) for p in gem]
        for p in zim:  # ComfyUI de a uno
            resultados.append(crudo(p))
        resultados += [f.result() for f in futuros]
    nuevos = 0
    for p, dest, estado in resultados:
        if dest is None:
            print(f"✗ {p['id']}: {estado}")
            continue
        nuevos += estado == "nuevo"
        img = Image.open(dest)
        out = recortar_chroma(img) if p["motor"] == "gemini" else recortar_blanco(img, p.get("opacidad", 0.9))
        out = terminar(out, p["largo"])
        salida = os.path.join(PACK, p["carpeta"], p["id"] + ".png")
        os.makedirs(os.path.dirname(salida), exist_ok=True)
        out.save(salida, optimize=True)
        print(f"✓ {p['id']:24} {estado:8} {out.size[0]}x{out.size[1]}")
    print(f"{nuevos} generadas con IA")


if __name__ == "__main__":
    main()
