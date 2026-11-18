#!/usr/bin/env python3
"""
Texturas de los sectores v2, de cero (no recortadas de los mapas pintados: así no arrastran sus manchas, que
repetidas cada 8 m eran la grilla de sellos de la v1). 128 px/m (1 casilla de DD = 2 m).

- Superficies sin grilla (asfalto, grava, tierra, césped, cauce, empedrado, hormigón, claustro): Z-Image Turbo local,
  txt2img, y tileable por mezcla con su copia corrida media vuelta (sin repintar con IA: el repintado inventaba
  objetos en las costuras).
- Superficies con grilla (rasilla de azotea, acera, losas, plaza, teja árabe): se arman pieza por pieza con numpy
  (tono, bisel, junta, fisuras y manchas propios de cada pieza) usando como grano un material generado por IA. La
  grilla cierra exacta, así que la textura repite sin costura y sin un "sello" que se reconozca.

Después, luminancia y saturación al contrato de MAPS_SPEC (sat. 5–12 %). Hoja de contacto (cada textura 2×2) en
pack/crudo/sv2/hoja.jpg.

  ~/ComfyUI/.venv/bin/python3 dungeondraft/tools/texturas_sectores_v2.py [id ...] [--forzar]
"""
import io, os, sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)

PACK = os.path.join(DD, "pack", "DelVeloVigilia", "textures")
CRUDO = os.path.join(DD, "pack", "crudo", "sv2")
PXM = 128

ESTILO = ("Seamless texture seen from directly overhead, strict top-down orthographic view filling the whole frame "
          "edge to edge, uniform density everywhere, no focal point, no perspective, evenly lit by soft neutral light. "
          "Illustrated photorealism for a dark modern battlemap, realistic painted material, cold desaturated palette. "
          "No objects, no machinery, no debris piles, no lamps, no text, no markings. SURFACE: ")

IA = {  # id: (destino, metros, lum, sat, prompt)
    "asfalto": ("terrain", 8, 72, 0.05, "wet dark asphalt road surface with fine even aggregate and a faint damp sheen"),
    "asfalto-b": ("terrain", 8, 66, 0.05, "worn wet asphalt with a few thin tar-sealed crack lines, slightly rougher"),
    "grava": ("patterns/normal", 4, 108, 0.04, "an even layer of small rounded grey gravel pebbles"),
    "tierra": ("terrain", 6, 100, 0.10, "compacted dry dirt with fine gravel and small stones"),
    "cesped": ("terrain", 6, 84, 0.16, "dark slightly overgrown lawn grass"),
    "cauce": ("terrain", 8, 96, 0.08, "dry river bed of grey gravel, sand and dried cracked mud"),
    "hormigon": ("patterns/normal", 6, 118, 0.03, "plain grey poured concrete, slightly stained and worn"),
    "claustro": ("terrain", 6, 96, 0.12, "packed dry earth with dead weeds and fallen dry leaves"),
}
GRANO = {   # materiales para el grano de las piezas
    "g-terracota": "close-up of a flat faded terracotta clay surface with fine grain, small pits and dust",
    "g-granito": "close-up of a flat grey granite stone surface with fine speckles",
    "g-caliza": "close-up of a flat pale limestone surface with faint fossils and fine pores",
    "g-cemento": "close-up of a flat grey cement tile surface with fine sand grain",
}
# id: (destino, metros, lum, sat, generador)
GRILLA = {
    "azotea": ("patterns/normal", 6, 138, 0.07, dict(grano="g-terracota", w=0.30, h=0.30, junta=3, traba=0.0,
                                                     base=(168, 146, 130), var=0.07, fisura=0.05, mancha=0.14)),
    "acera": ("patterns/normal", 6, 126, 0.05, dict(grano="g-cemento", w=0.40, h=0.40, junta=3, traba=0.0,
                                                    base=(150, 150, 146), var=0.06, fisura=0.05, mancha=0.12, botones=True)),
    "losas": ("patterns/normal", 6, 118, 0.05, dict(grano="g-granito", w=1.0, h=0.5, junta=3, traba=0.5,
                                                    base=(140, 140, 138), var=0.08, fisura=0.05, mancha=0.10)),
    "losas-claras": ("patterns/normal", 6, 150, 0.05, dict(grano="g-caliza", w=1.0, h=1.0, junta=2, traba=0.0,
                                                           base=(176, 170, 156), var=0.05, fisura=0.03, mancha=0.08)),
    "plaza": ("patterns/normal", 6, 132, 0.05, dict(grano="g-cemento", w=0.5, h=0.5, junta=3, traba=0.0,
                                                    base=(160, 158, 152), var=0.07, fisura=0.04, mancha=0.12)),
    "ladrillo": ("patterns/normal", 4, 100, 0.14, dict(grano="g-terracota", w=0.25, h=0.125, junta=3, traba=0.5,
                                                       base=(140, 98, 84), var=0.12, fisura=0.02, mancha=0.15)),
    "teja": ("patterns/normal", 6, 92, 0.15, "teja"),
    "empedrado": ("patterns/normal", 4, 100, 0.07, "empedrado"),
}
rng = np.random.default_rng(23)


# ---------- IA ----------
def zimage(prompt, seed):
    import comfy, ia
    wf = ia._zimage(ESTILO + prompt, 1024, 1024, seed)
    res, _ = comfy.correr(wf, ["10"])
    return Image.open(io.BytesIO(res["10"])).convert("RGB")


def crudo_ia(nombre, prompt, seed, forzar):
    ruta = os.path.join(CRUDO, nombre + "-raw.png")
    if os.path.exists(ruta) and not forzar:
        return Image.open(ruta).convert("RGB")
    img = zimage(prompt, seed)
    img.save(ruta)
    return img


def mezcla_tileable(img):
    """Tileable sin IA: mezcla con la copia corrida media vuelta en una ventana suave junto a los bordes."""
    n = img.width
    a = np.asarray(img).astype(np.float32)
    b = np.roll(a, (n // 2, n // 2), axis=(0, 1))
    d = np.minimum(np.arange(n), n - 1 - np.arange(n)) / (n / 6)
    w1 = np.clip(d, 0, 1); w1 = w1 * w1 * (3 - 2 * w1)
    w = np.outer(w1, w1)[..., None]
    return Image.fromarray((w * a + (1 - w) * b).clip(0, 255).astype(np.uint8))


# ---------- utilidades ----------
def ruido(h, w, escala, oct=4, semilla=None):
    """Ruido fractal exactamente periódico (la textura repite sin costura)."""
    r = np.random.default_rng(semilla) if semilla is not None else rng
    out = np.zeros((h, w))
    for o in range(oct):
        s = max(2, int(escala / (2 ** o)))
        gh, gw = max(2, h // s), max(2, w // s)
        g = np.tile(r.random((gh, gw)), (3, 3))
        img = Image.fromarray((g * 255).astype(np.uint8)).resize((3 * w, 3 * h), Image.BICUBIC)
        out += np.asarray(img).astype(float)[h:2 * h, w:2 * w] / 255 / (2 ** o)
    out -= out.min(); out /= max(out.max(), 1e-6)
    return out


def blur_periodico(img, radio):
    w, h = img.size
    t = Image.new(img.mode, (3 * w, 3 * h))
    for i in range(3):
        for j in range(3):
            t.paste(img, (i * w, j * h))
    return t.filter(ImageFilter.GaussianBlur(radio)).crop((w, h, 2 * w, 2 * h))


def grano(nombre, lado, forzar):
    img = crudo_ia(nombre, GRANO[nombre], 777 + sum(map(ord, nombre)), forzar)
    a = np.asarray(mezcla_tileable(img).resize((lado, lado), Image.LANCZOS)).astype(np.float32)
    L = a.mean(-1)
    blur = np.asarray(blur_periodico(Image.fromarray(L.clip(0, 255).astype(np.uint8)), lado / 30)).astype(np.float32)
    return (L - blur) / 255.0                                    # solo el detalle fino (paso alto)


def ajustar(img, lum, sat):
    a = np.asarray(img).astype(np.float32)
    L = a.mean(-1, keepdims=True)
    s = (a.max(-1) - a.min(-1)).mean() / max(1.0, a.max(-1).mean())
    a = L + (a - L) * min(sat / max(s, 1e-3), 1.25)
    a = a * (lum / max(1.0, a.mean()))
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


# ---------- grilla ----------
def piezas(final, cfg, forzar):
    w, h = round(cfg["w"] * PXM), round(cfg["h"] * PXM)
    nx, ny = max(1, round(final / w)), max(1, round(final / h))
    Wr, Hr = nx * w, ny * h
    G = grano(cfg["grano"], max(Wr, Hr), forzar)[:Hr, :Wr]
    base = np.array(cfg["base"], np.float32)
    out = np.zeros((Hr, Wr, 3), np.float32)
    jt = cfg["junta"]
    yy, xx = np.mgrid[0:h, 0:w]
    for j in range(ny):
        off = int(round(cfg["traba"] * w)) if j % 2 else 0
        for i in range(nx):
            tono = 1 + rng.normal(0, cfg["var"])
            tinte = np.array([1 + rng.normal(0, cfg["var"] * 0.1) for _ in range(3)])
            t = np.ones((h, w, 3), np.float32) * base * tono * tinte
            bev = 1 + 0.07 * (np.clip(1 - xx / (w * 0.15), 0, 1) + np.clip(1 - yy / (h * 0.15), 0, 1)) \
                    - 0.09 * (np.clip(1 - (w - 1 - xx) / (w * 0.15), 0, 1) + np.clip(1 - (h - 1 - yy) / (h * 0.15), 0, 1))
            t *= bev[..., None]
            if cfg.get("botones"):
                cx = (xx % (w / 4)) - w / 8; cy = (yy % (h / 4)) - h / 8
                t *= (1 - 0.08 * (np.hypot(cx, cy) < w / 22))[..., None]
            if rng.random() < cfg["mancha"]:
                n = ruido(h, w, max(4, w // 3), 3)
                t *= (1 - 0.22 * np.clip((n - 0.5) * 3, 0, 1))[..., None]
            if rng.random() < cfg["fisura"]:
                a0 = rng.uniform(0, np.pi)
                d = np.abs((xx - w / 2) * np.sin(a0) - (yy - h / 2) * np.cos(a0) + rng.normal(0, 2, (h, w)))
                t *= (1 - 0.45 * (d < 1.2))[..., None]
            t[:jt, :] *= 0.45; t[:, :jt] *= 0.45
            cols = (np.arange(w) + i * w + off) % Wr
            out[j * h:(j + 1) * h][:, cols] = t
    out *= (1 + 0.55 * G)[..., None]
    out *= (0.93 + 0.14 * ruido(Hr, Wr, max(Hr, Wr) // 3, 3))[..., None]         # humedad grande, suave
    return Image.fromarray(out.clip(0, 255).astype(np.uint8)).resize((final, final), Image.LANCZOS)


def teja(final, forzar):
    """Teja árabe: canales (cóncavos, abajo) y cobijas (convexas, encima) alternadas en columnas que corren de arriba
    abajo; cada pieza de ~0,42 m con la sombra del solape en su extremo; tono propio por pieza y líquenes."""
    col = round(0.17 * PXM)
    ncol = round(final / col); ncol += ncol % 2
    largo = round(0.42 * PXM)
    nlar = round(final / largo)
    Wr, Hr = ncol * col, nlar * largo
    G = grano("g-terracota", max(Wr, Hr), forzar)[:Hr, :Wr]
    out = np.zeros((Hr, Wr, 3), np.float32)
    base = np.array([158, 104, 86], np.float32)
    x = np.arange(col)
    for i in range(ncol):
        cobija = i % 2 == 1
        u = (x + 0.5) / col
        if cobija:   # lomo: luz desde la izquierda
            perfil = 0.82 + 0.40 * np.sin(np.pi * u) - 0.25 * u
        else:        # canal: hondo y en sombra
            perfil = 0.58 + 0.22 * np.abs(2 * u - 1)
        off = (largo // 2) if cobija else 0
        for j in range(nlar):
            tono = base * (1 + rng.normal(0, 0.10)) * np.array([1, 1 + rng.normal(0, 0.03), 1 + rng.normal(0, 0.04)])
            v = np.linspace(0, 1, largo)
            solape = (1 - 0.5 * np.clip((v - 0.78) / 0.22, 0, 1) ** 1.3) * (1 + 0.08 * np.clip(1 - v / 0.12, 0, 1))
            pieza = tono[None, None] * perfil[None, :, None] * solape[:, None, None]
            ys = (np.arange(largo) + j * largo + off) % Hr
            out[ys, i * col:(i + 1) * col] = pieza
        out[:, i * col] *= 0.7
    liquen = ruido(Hr, Wr, round(0.5 * PXM), 4)
    m = np.clip((liquen - 0.66) * 4, 0, 1)
    gris = np.array([118, 116, 100], np.float32)
    out = out * (1 - 0.5 * m[..., None]) + gris * 0.5 * m[..., None]
    out *= (1 + 0.4 * G)[..., None]
    out *= (0.9 + 0.2 * ruido(Hr, Wr, max(Hr, Wr) // 3, 3))[..., None]
    return Image.fromarray(out.clip(0, 255).astype(np.uint8)).resize((final, final), Image.LANCZOS)


def empedrado(final, forzar):
    """Empedrado de canto rodado: Voronoi periódico, cada piedra con su tono y su bombeo, mortero oscuro."""
    G = grano("g-granito", final, forzar)
    n = int((final / PXM) ** 2 / 0.012)                     # una piedra cada ~11 x 11 cm
    pts = rng.random((n, 2)) * final
    tonos = rng.normal(1, 0.13, n)
    ocre = rng.random(n) < 0.25
    yy, xx = np.mgrid[0:final, 0:final].astype(np.float32)
    d1 = np.full((final, final), 1e9, np.float32); d2 = d1.copy(); idx = np.zeros((final, final), np.int32)
    for k, (px, py) in enumerate(pts):
        r = final * 0.06
        x0, x1 = int(px - r), int(px + r); y0, y1 = int(py - r), int(py + r)
        ys = np.arange(y0, y1) % final; xs = np.arange(x0, x1) % final
        dx = ((xs - px + final / 2) % final - final / 2)[None, :]
        dy = ((ys - py + final / 2) % final - final / 2)[:, None]
        dd = np.sqrt(dx * dx + dy * dy)
        sub1 = d1[np.ix_(ys, xs)]; sub2 = d2[np.ix_(ys, xs)]; subi = idx[np.ix_(ys, xs)]
        nuevo = dd < sub1
        sub2 = np.where(nuevo, sub1, np.minimum(sub2, dd))
        sub1 = np.where(nuevo, dd, sub1)
        subi = np.where(nuevo, k, subi)
        d1[np.ix_(ys, xs)] = sub1; d2[np.ix_(ys, xs)] = sub2; idx[np.ix_(ys, xs)] = subi
    borde = d2 - d1
    piedra = np.clip(borde / 3.0, 0, 1)
    bombeo = np.clip(borde / 9.0, 0, 1) ** 0.6
    base = np.where(ocre[idx][..., None], np.array([138, 120, 96]), np.array([118, 118, 116])) * tonos[idx][..., None]
    out = base * (0.55 + 0.45 * bombeo)[..., None]
    mortero = np.array([62, 60, 58])
    out = out * piedra[..., None] + mortero * (1 - piedra[..., None])
    out *= (1 + 0.5 * G)[..., None]
    out *= (0.9 + 0.2 * ruido(final, final, final // 3, 3))[..., None]
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


def contraste(img, k=1.6, radio=6):
    a = np.asarray(img).astype(np.float32)
    b = np.asarray(blur_periodico(img, radio)).astype(np.float32)
    n = ruido(img.height, img.width, img.width // 4, 3)[..., None]
    return Image.fromarray(((b + (a - b) * k) * (0.88 + 0.24 * n)).clip(0, 255).astype(np.uint8))


def main(ids, forzar):
    os.makedirs(CRUDO, exist_ok=True)
    hechas = []
    todos = list(IA) + list(GRILLA)
    for k, id_ in enumerate(ids or todos):
        if id_ in IA:
            dest, metros, lum, sat, prompt = IA[id_]
            lado = metros * PXM
            img = mezcla_tileable(crudo_ia(id_, prompt, 5300 + k * 13, forzar)).resize((lado, lado), Image.LANCZOS)
            if id_ in ("asfalto", "asfalto-b", "grava", "hormigon", "cauce"):
                img = contraste(img, 2.2 if id_ == "grava" else 1.7)
        else:
            dest, metros, lum, sat, gen = GRILLA[id_]
            lado = metros * PXM
            img = teja(lado, forzar) if gen == "teja" else empedrado(lado, forzar) if gen == "empedrado" else piezas(lado, gen, forzar)
        out = ajustar(img, lum, sat)
        ruta = os.path.join(PACK, dest, f"sv2-{id_}.png")
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        out.save(ruta, optimize=True)
        hechas.append((id_, out, metros))
        print(f"✓ sv2-{id_:14} {metros} m  {lado}px", flush=True)
    hoja(hechas)


def hoja(hechas):
    t = 300
    cols = 6
    filas = (len(hechas) + cols - 1) // cols
    im = Image.new("RGB", (cols * (t + 10) + 10, filas * (t + 34) + 10), (30, 30, 32))
    dr = ImageDraw.Draw(im)
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
    for k, (id_, img, metros) in enumerate(hechas):
        x, y = 10 + (k % cols) * (t + 10), 10 + (k // cols) * (t + 34)
        m = Image.new("RGB", (img.width * 2, img.height * 2))
        for dx in (0, 1):
            for dy in (0, 1):
                m.paste(img, (dx * img.width, dy * img.height))
        im.paste(m.resize((t, t), Image.LANCZOS), (x, y))
        dr.text((x, y + t + 6), f"sv2-{id_} ({2 * metros} m)", fill=(220, 220, 220), font=f)
    im.save(os.path.join(CRUDO, "hoja.jpg"), quality=88)
    print(os.path.join(CRUDO, "hoja.jpg"))


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    main(args, "--forzar" in sys.argv)
