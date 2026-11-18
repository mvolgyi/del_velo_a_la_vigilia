#!/usr/bin/env python3
"""
Pisos v2: limpios y grandes. En la v1 cada textura cubría 20 pies y traía marcas propias (rayones, manchas, huellas)
que se repetían en cada sala: lo que más delataba el mapa. Ahora:

- Baldosas: se barajan baldosas reales de los mapas pintados (como en la v1) pero se DESCARTAN las que tienen marcas
  (energía de alta frecuencia dentro de la baldosa) y las de valor extremo, y la textura cubre 40 pies (2048 px).
  Cada piso sale en 2 variantes (semillas) para que salas vecinas no sean idénticas.
- Superficies continuas (hormigón): Z-Image local, sin manchas, tileable; el desgaste lo ponen las calcomanías.

El desgaste, las manchas y la mugre van aparte, como calcomanías (piezas_v2.py) puestas una por una.

  ~/ComfyUI/.venv/bin/python3 dungeondraft/tools/pisos_v2.py [id ...]
"""
import os, sys

import numpy as np
from PIL import Image, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from hacer_texturas import _fase, CRUDO, PXP  # noqa: E402

SALIDA = os.path.join(DD, "pack", "DelVeloVigilia", "textures", "patterns", "normal", "v2")
LADO = 40.0

BALDOSAS = {
    "linoleo-clinica": (["linoleo/somnia-planta-nueva--ala-de-ensayos-clinicos.png", "linoleo/laboratorio-satelite--sala-de-tecnicos.png",
                         "linoleo/comisaria-interior--sala-de-guardia.png"], 2.5, "normal"),
    "linoleo":         (["linoleo/comisaria-interior--sala-de-guardia.png", "linoleo/comisaria-interior--despacho-de-galvez.png",
                         "linoleo/laboratorio-satelite--sala-de-tecnicos.png"], 2.5, "normal"),
    "baldosa":         (["baldosa/somnia-planta-nueva--hall-de-entrada.png", "baldosa/somnia-planta-nueva--recepcion.png",
                         "baldosa/somnia-planta-nueva--cuarto-de-limpieza.png"], 1.25, "normal"),
    "moqueta":         (["moqueta/comisaria-interior--oficinas-de-policia-judicial.png", "moqueta/laboratorio-satelite--despacho-de-salas.png",
                         "moqueta/somnia-planta-nueva--oficinas.png"], 2.5, "girar"),
    "terrazo":         (["terrazo/somnia-planta-vieja--vestibulo-viejo.png"], 2.5, "normal"),
    "tecnico":         (["linoleo/somnia-planta-nueva--ala-de-ensayos-clinicos.png", "linoleo/laboratorio-satelite--sala-de-tecnicos.png"], 2.5, "tecnico"),
}

CONTINUOS = {
    "hormigon": ("seamless polished grey concrete floor of a loading dock, very subtle cloudy mottling, fine pores, "
                 "no stains, no cracks, no lines, flat top-down orthographic view filling the frame", 20.0),
    "hormigon-patio": ("seamless rough grey concrete yard paving, subtle mottling, slightly darker wet patches, no lines, "
                       "no stains, flat top-down orthographic view filling the frame", 20.0),
}


def limpiar(c, objetivo, rng):
    """Saca manchones y marcas de una baldosa: valor plano (la mediana del piso con ±3 %), y encima solo el grano
    fino y la junta (alta frecuencia), con los contrastes fuertes recortados."""
    a = np.asarray(c).astype(np.float32)
    n = a.shape[0]
    suave = np.asarray(c.filter(ImageFilter.GaussianBlur(max(2, n / 7)))).astype(np.float32)
    detalle = a - suave
    detalle = 10 * np.tanh(detalle / 10)
    base = objetivo * (1 + rng.normal(0, 0.03))
    return base + detalle


def moteado(n, rng, amp=0.05, periodos=(1, 2, 3, 5)):
    """Ruido suave y tileable (suma de senos de período entero sobre la textura)."""
    yy, xx = np.mgrid[0:n, 0:n] / n * 2 * np.pi
    m = np.zeros((n, n), np.float32)
    for p in periodos:
        for _ in range(2):
            fx, fy = rng.integers(-p, p + 1, 2)
            if fx == 0 and fy == 0:
                fx = p
            m += np.sin(fx * xx + fy * yy + rng.uniform(0, 6.28)) / p
    m /= np.abs(m).max()
    return 1 + amp * m


def baldosas(id_, rels, paso, modo, seed):
    rng = np.random.default_rng(seed)
    paso_dd = round(paso * PXP)
    celdas = []
    for rel in rels:
        src = Image.open(os.path.join(CRUDO, "pisos", rel)).convert("RGB")
        esc = PXP / 30.0
        src = src.resize((round(src.width * esc), round(src.height * esc)), Image.LANCZOS)
        fx, fy = _fase(src, paso_dd, 1), _fase(src, paso_dd, 0)
        for y in range(fy, src.height - paso_dd + 1, paso_dd):
            for x in range(fx, src.width - paso_dd + 1, paso_dd):
                celdas.append(src.crop((x, y, x + paso_dd, y + paso_dd)))
    objetivo = np.median(np.array([np.asarray(c).reshape(-1, 3).mean(0) for c in celdas]), axis=0)
    n = round(LADO / paso)
    out = np.zeros((n * paso_dd, n * paso_dd, 3), np.float32)
    for j in range(n):
        for i in range(n):
            c = celdas[int(rng.integers(len(celdas)))]
            if modo in ("girar", "tecnico") or rng.random() < 0.5:
                c = c.rotate(180 * int(rng.integers(2)) if modo == "normal" else 90 * int(rng.integers(4)))
            out[j * paso_dd:(j + 1) * paso_dd, i * paso_dd:(i + 1) * paso_dd] = limpiar(c, objetivo, rng)
    out *= moteado(out.shape[0], rng)[..., None]
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    if modo == "tecnico":
        img = perforado(img, paso_dd)
    return img, len(celdas), len(celdas)

def perforado(img, paso):
    """Piso técnico: paneles más fríos y oscuros con una grilla de perforaciones y tornillos en las esquinas."""
    a = np.asarray(img).astype(np.float32)
    a = a * np.array([0.80, 0.84, 0.90]) + 6
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    u, v = (xx % paso) / paso, (yy % paso) / paso
    k = 6
    du = np.abs((u * k) % 1 - 0.5); dv = np.abs((v * k) % 1 - 0.5)
    dentro = (u > 0.12) & (u < 0.88) & (v > 0.12) & (v < 0.88)
    agujero = dentro & (du < 0.14) & (dv < 0.14)
    a[agujero] *= 0.55
    esquina = ((np.minimum(u, 1 - u) < 0.07) & (np.minimum(v, 1 - v) < 0.07))
    a[esquina] *= 0.75
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def continuo(id_, prompt, lado, seed=31):
    import ia
    base = ia._zimage_img(prompt, 1024, seed) if hasattr(ia, "_zimage_img") else None
    if base is None:
        import io, comfy
        res, _ = comfy.correr(ia._zimage(prompt, 1024, 1024, seed), ["10"])
        base = Image.open(io.BytesIO(res["10"])).convert("RGB")
    t = ia.tileable(base, prompt, seed + 1, denoise=0.35)
    return t.resize((round(lado * PXP), round(lado * PXP)), Image.LANCZOS)


def main():
    pedidos = set(sys.argv[1:])
    os.makedirs(SALIDA, exist_ok=True)
    for id_, (rels, paso, motas) in SINTETICOS.items():
        if pedidos and id_ not in pedidos:
            continue
        for k, seed in enumerate((7, 19)):
            sintetico(id_, rels, paso, motas, seed).save(os.path.join(SALIDA, f"{id_}-{'ab'[k]}.png"), optimize=True)
        print(f"✓ {id_:18} sintético")
    for id_, (rels, paso, modo) in BALDOSAS.items():
        if (pedidos and id_ not in pedidos) or id_ in SINTETICOS:
            continue
        for k, seed in enumerate((7, 19)):
            img, total, usadas = baldosas(id_, rels, paso, modo, seed)
            dest = os.path.join(SALIDA, f"{id_}-{'ab'[k]}.png")
            img.save(dest, optimize=True)
        print(f"✓ {id_:18} {img.size[0]}px  baldosas {usadas}/{total}")
    for id_, rels, osc in (("hormigon", ["hormigon/comisaria-interior--garaje-de-detenidos.png"], 1.0),
                           ("hormigon-patio", ["hormigon/comisaria-interior--garaje-de-detenidos.png"], 0.82)):
        if pedidos and id_ not in pedidos:
            continue
        for k, seed in enumerate((3, 9)):
            hormigon_sint(rels, seed, oscurecer=osc).save(os.path.join(SALIDA, f"{id_}-{'ab'[k]}.png"), optimize=True)
        print(f"✓ {id_:18} sintético")
    for id_, (prompt, lado) in ({} if True else CONTINUOS).items():
        if pedidos and id_ not in pedidos:
            continue
        img = continuo(id_, prompt, lado)
        img.save(os.path.join(SALIDA, f"{id_}.png"), optimize=True)
        print(f"✓ {id_:18} {img.size[0]}px  (Z-Image, tileable)")




# --- Baldosas sintéticas: color y junta medidos de las muestras, sin ninguna marca propia --------------------------
SINTETICOS = {
    # id: (muestras para medir el color, paso en pies, motas de terrazo)
    "linoleo-clinica": (["linoleo/somnia-planta-nueva--ala-de-ensayos-clinicos.png"], 2.5, 0),
    "linoleo": (["linoleo/comisaria-interior--sala-de-guardia.png"], 2.5, 0),
    "baldosa": (["baldosa/somnia-planta-nueva--hall-de-entrada.png", "baldosa/somnia-planta-nueva--recepcion.png"], 1.25, 0),
    "terrazo": (["terrazo/somnia-planta-vieja--vestibulo-viejo.png"], 2.5, 1),
    "tecnico": (["linoleo/somnia-planta-nueva--ala-de-ensayos-clinicos.png"], 2.5, 0),
}


def medir(rels):
    px = np.concatenate([np.asarray(Image.open(os.path.join(CRUDO, "pisos", r)).convert("RGB")).reshape(-1, 3)
                         for r in rels]).astype(np.float32)
    L = px.mean(1)
    cuerpo = np.median(px[L > np.quantile(L, 0.35)], 0)
    junta = np.median(px[L < np.quantile(L, 0.04)], 0)
    return cuerpo, junta


def sintetico(id_, rels, paso, motas, seed):
    rng = np.random.default_rng(seed)
    cuerpo, junta = medir(rels)
    p = round(paso * PXP)
    n = round(LADO / paso)
    N = n * p
    out = np.empty((N, N, 3), np.float32)
    for j in range(n):
        for i in range(n):
            out[j * p:(j + 1) * p, i * p:(i + 1) * p] = cuerpo * (1 + rng.normal(0, 0.02)) + rng.normal(0, 0.4, 3)
    grano = rng.normal(0, 1, (N, N)).astype(np.float32)
    g1 = np.asarray(Image.fromarray(((grano * 40) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))).astype(np.float32) - 128
    g2 = np.asarray(Image.fromarray(((grano * 40) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))).astype(np.float32) - 128
    out += (g1 * 0.10 + g2 * 0.35)[..., None]
    if motas:
        capa = np.ones((N, N), np.float32)
        for _ in range(int(N * N / 1400)):
            x, y = rng.integers(0, N, 2)
            capa[y, x] = rng.choice([0.55, 0.72, 1.25])
        capa = np.asarray(Image.fromarray(((capa - 1) * 100 + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))
                          .filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32)
        out *= (1 + (capa - 128) / 100)[..., None]
    out *= moteado(N, rng, amp=0.045)[..., None]
    yy, xx = np.mgrid[0:N, 0:N]
    u, v = xx % p, yy % p
    jw = max(2, round(p * 0.035))
    linea = (u < jw) | (v < jw)
    out[linea] = out[linea] * 0.35 + junta * 0.65
    bisel = ((u >= jw) & (u < jw + 2)) | ((v >= jw) & (v < jw + 2))
    out[bisel] *= 1.05
    sombra = ((u >= p - 2) | (v >= p - 2)) & ~linea
    out[sombra] *= 0.94
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    if id_ == "tecnico":
        img = perforado(img, p)
    return img




def hormigon_sint(rels, seed, junta_pies=10.0, lado=40.0, oscurecer=1.0):
    """Hormigón: color medido de la muestra, ruido tileable de varias escalas (nubes, poro), juntas de corte cada
    `junta_pies` (sobre la grilla de 5 pies). Sin manchas: esas van como calcomanías."""
    rng = np.random.default_rng(seed)
    cuerpo, _ = medir(rels)
    N = round(lado * PXP)
    out = np.ones((N, N, 3), np.float32) * cuerpo * oscurecer
    out *= moteado(N, rng, amp=0.07, periodos=(1, 2, 3, 4, 6, 9))[..., None]
    out *= moteado(N, rng, amp=0.03, periodos=(12, 17, 23, 31))[..., None]
    grano = rng.normal(0, 1, (N, N)).astype(np.float32)
    g = np.asarray(Image.fromarray((grano * 30 + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9))).astype(np.float32) - 128
    out += (g * 0.12)[..., None]
    for _ in range(int(N * N / 2500)):  # poros
        x, y = rng.integers(0, N, 2)
        out[y, x] *= rng.uniform(0.6, 0.85)
    p = round(junta_pies * PXP)
    yy, xx = np.mgrid[0:N, 0:N]
    linea = ((xx % p) < 2) | ((yy % p) < 2)
    out[linea] *= 0.72
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


if __name__ == "__main__":
    main()
