#!/usr/bin/env python3
"""
Texturas del pack (pisos, terrenos, muros) a partir de muestras de los mapas pintados de la crónica.

Pisos / terrenos: la muestra (un cuadrado de piso libre, ver muestras_pisos.py) se lleva a 51.2 px/pie, se hace
tileable (solo se repintan las costuras, denoise bajo), se repite hasta 20 pies, se le da variación con un
img2img suave (que no se lea la repetición) y se vuelve a hacer tileable: 1024² = 4 casillas de 5 pies.

Muros: una banda recortada de un muro largo del mapa pintado, tileable a lo largo (mezcla de las puntas).

  ~/ComfyUI/.venv/bin/python3 dungeondraft/tools/hacer_texturas.py [id ...]
"""
import json, os, sys

import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
RAIZ = os.path.dirname(DD)
sys.path.insert(0, AQUI)
import ia  # noqa: E402

PACK = os.path.join(DD, "pack", "DelVeloVigilia", "textures")
CRUDO = os.path.join(DD, "pack", "crudo")
ESTILO = ("seamless tileable floor texture seen from directly overhead, flat top-down orthographic view filling the "
          "frame edge to edge, no perspective. Illustrated photorealism for a modern-horror battlemap: crisp dark ink "
          "outlines, realistic painted materials, cold desaturated palette, worn and grimy. No objects, no text.")

# Pisos con baldosas: se barajan baldosas reales de una o más muestras (sin IA): grilla intacta, tileable exacto
# y sin repetición visible. id: (muestras, paso en pies, modo). modo "damero" respeta la paridad blanco/negro.
BALDOSAS = {
    "linoleo":          (["linoleo/comisaria-interior--sala-de-guardia.png", "linoleo/comisaria-interior--despacho-de-galvez.png",
                          "linoleo/laboratorio-satelite--sala-de-tecnicos.png"], 2.5, "normal"),
    "linoleo-clinica":  (["linoleo/somnia-planta-nueva--ala-de-ensayos-clinicos.png", "linoleo/laboratorio-satelite--sala-de-tecnicos.png",
                          "linoleo/comisaria-interior--sala-de-guardia.png"], 2.5, "normal"),
    "baldosa":          (["baldosa/somnia-planta-nueva--hall-de-entrada.png", "baldosa/somnia-planta-nueva--recepcion.png"], 1.25, "normal"),
    "baldosa-cocina":   (["baldosa/piso-de-elias--cocina.png"], 1.25, "normal"),
    "azulejo":          (["azulejo/comisaria-interior--ingreso-de-detenidos.png", "azulejo/laboratorio-satelite--laboratorio.png",
                          "azulejo/laboratorio-satelite--sala-de-procedimientos.png"], 1.0, "normal"),
    "terrazo":          (["terrazo/somnia-planta-vieja--vestibulo-viejo.png"], 2.5, "normal"),
    "terrazo-claro":    (["terrazo/comisaria-interior--vestibulo.png", "terrazo/laboratorio-satelite--vestibulo.png",
                          "terrazo/laboratorio-satelite--ascensores.png"], 2.5, "normal"),
    "moqueta":          (["moqueta/comisaria-interior--oficinas-de-policia-judicial.png", "moqueta/laboratorio-satelite--despacho-de-salas.png",
                          "moqueta/somnia-planta-nueva--oficinas.png"], 2.5, "girar"),
    "piedra-humeda":    (["piedra-humeda/cripta--antecamara.png"], 2.5, "normal"),
    "iglesia":          (["iglesia/convento-planta--capilla.png"], 2.5, "damero-girar"),
}

# Superficies sin grilla (estocásticas): tileable con las costuras repintadas a denoise bajo.
# id: (muestra, categoría, descripción para el modelo)
PISOS = {
    "parquet":        ("parquet/piso-de-elias--dormitorio.png", "patron", "worn honey-brown parquet planks with scratches"),
    "hormigon":       ("hormigon/somnia-planta-nueva--muelle-de-carga.png", "patron", "stained polished concrete floor"),
    "hormigon-gris":  ("hormigon/comisaria-interior--garaje-de-detenidos.png", "patron", "grey concrete floor with oil stains"),
    "piedra":         ("piedra/somnia-planta-vieja--bajada-de-piedra.png", "patron", "large old pale stone flagstones"),
    "piedra-claustro": ("piedra/convento-planta--galeria-norte.png", "patron", "old blue-grey stone flagstones with dark joints"),
    "grava":          ("grava/convento-planta--patio-del-claustro.png", "terreno", "pale gravel with small pebbles"),
    "empedrado":      ("exterior-convento/convento-planta.png", "terreno", "grey cobblestone paving of an old town lane"),
    "roca":           ("exterior-cripta/cripta.png", "terreno", "packed dark bedrock and medieval rubble"),
    "solar":          ("exterior-solar/somnia-planta-vieja.png", "terreno", "cracked concrete yard with packed earth and broken bricks"),
    "asfalto":        ("exterior-clinica/somnia-planta-nueva.png", "terreno", "wet dark asphalt at night after rain"),
    "azotea":         ("exterior-edificio/laboratorio-satelite.png", "terreno", "flat dark concrete roof"),
}

LADO = 20.0      # pies que cubre cada textura (4 casillas de DD)
PXP = 51.2       # px por pie en DD


def _fase(img, paso_px, eje):
    g = np.abs(np.diff(np.asarray(img.convert("L")).astype(float), axis=eje)).mean(axis=1 - eje)
    plegado = np.zeros(paso_px)
    for i, v in enumerate(g):
        plegado[i % paso_px] += v
    return int(np.argmax(plegado))


def baldosas(id_, rels, paso, modo, seed=7):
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
                c = src.crop((x, y, x + paso_dd, y + paso_dd))
                celdas.append(c)
    if not celdas:
        raise RuntimeError(f"{id_}: ninguna baldosa completa")
    n = max(1, round(LADO / paso))
    out = Image.new("RGB", (n * paso_dd, n * paso_dd))
    if modo.startswith("damero"):
        lum = np.array([np.asarray(c.convert("L")).mean() for c in celdas])
        corte = np.median(lum)
        claras = [c for c, l in zip(celdas, lum) if l >= corte]
        oscuras = [c for c, l in zip(celdas, lum) if l < corte]
    previo = None
    for j in range(n):
        for i in range(n):
            pool = (claras if (i + j) % 2 == 0 else oscuras) if modo.startswith("damero") else celdas
            k = int(rng.integers(len(pool)))
            if previo is not None and len(pool) > 2 and k == previo:
                k = (k + 1) % len(pool)
            previo = k
            c = pool[k]
            if modo.endswith("girar"):
                c = c.rotate(90 * int(rng.integers(4)))
                if rng.random() < 0.5:
                    c = c.transpose(Image.FLIP_LEFT_RIGHT)
            out.paste(c, (i * paso_dd, j * paso_dd))
    dest = os.path.join(PACK, "patterns/normal", f"{id_}.png")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    out.save(dest, optimize=True)
    return dest, len(celdas)


# Muros: (plano, eje, coordenada fija en pies, desde, hasta) — una banda de MURO_ALTO pies centrada en la línea.
MURO_ALTO = 1.0
MUROS = {
    "muro-clinica":   ("somnia-planta-nueva", "h", 5, 6, 44),
    "muro-viejo":     ("somnia-planta-vieja", "h", 5, 21, 54),
    "muro-depto":     ("piso-de-elias", "h", 5, 16, 29),
    "muro-comisaria": ("comisaria-interior", "h", 5, 6, 77),
    "muro-convento":  ("convento-planta", "h", 5, 41, 59),
    "muro-cripta":    ("cripta", "h", 5, 31, 54),
    "vidrio":         ("somnia-planta-nueva", "v", 50, 6, 24),
}


# Pisos de tablas: cada fila se corre al azar a lo largo (sigue tileable) para que no se lea la repetición.
FILAS = {"parquet": 1.2}


def correr_filas(img, paso_pies, seed):
    a = np.asarray(img.convert("RGB"))
    n = a.shape[0]
    paso = round(paso_pies * PXP)
    g = np.abs(np.diff(a.mean(axis=2), axis=0)).mean(axis=1)
    fase = int(np.argmax([g[i::paso].sum() for i in range(paso)]))
    rng = np.random.default_rng(seed)
    # filas completas entre juntas; la fila partida por el borde superior/inferior es una sola (mismo corrimiento)
    a = np.roll(a, -fase, axis=0)
    out = a.copy()
    for y in range(0, n, paso):
        out[y:y + paso] = np.roll(a[y:y + paso], int(rng.integers(0, a.shape[1])), axis=1)
    return Image.fromarray(np.roll(out, fase, axis=0))


def piso(id_, rel, cat, desc, seed=11):
    src = Image.open(os.path.join(CRUDO, "pisos", rel)).convert("RGB")
    lado = src.width / 30.0
    prompt = f"{desc}. {ESTILO}"
    base = ia.tileable(src.resize((512, 512), Image.LANCZOS), prompt, seed, denoise=0.35)
    px = max(64, round(lado * 51.2))
    t = base.resize((px, px), Image.LANCZOS)
    reps = -(-1024 // px)
    grande = Image.fromarray(np.tile(np.asarray(t), (reps, reps, 1))[:1024, :1024])
    if px < 1024:
        grande = ia.img2img(grande, prompt, seed + 10, denoise=0.28)
        grande = ia.tileable(grande, prompt, seed + 20, denoise=0.3)
    if id_ in FILAS:
        grande = correr_filas(grande, FILAS[id_], seed)
    dest = os.path.join(PACK, "patterns/normal" if cat == "patron" else "terrain", f"{id_}.png")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    grande.save(dest, optimize=True)
    return dest


def muro(id_, plano, eje, c, a, b):
    mapa = Image.open(os.path.join(RAIZ, "assets", "mapas", plano + ".webp")).convert("RGB")
    if eje == "h":
        caja = (round(a * 30), round((c - MURO_ALTO / 2) * 30), round(b * 30), round((c + MURO_ALTO / 2) * 30))
        banda = mapa.crop(caja)
    else:
        caja = (round((c - MURO_ALTO / 2) * 30), round(a * 30), round((c + MURO_ALTO / 2) * 30), round(b * 30))
        banda = mapa.crop(caja).rotate(90, expand=True)
    alto = round(MURO_ALTO * 51.2)
    largo = round(banda.width * 51.2 / 30)
    banda = banda.resize((largo, alto), Image.LANCZOS)
    # Tileable a lo largo: mezcla lineal de las puntas (10 %).
    arr = np.asarray(banda).astype(np.float32)
    n = arr.shape[1]; k = max(8, n // 10)
    w = np.linspace(0, 1, k)[None, :, None]
    cuerpo = arr[:, k:n].copy()
    cuerpo[:, -k:] = cuerpo[:, -k:] * (1 - w) + arr[:, :k] * w
    out = Image.fromarray(cuerpo.clip(0, 255).astype(np.uint8))
    reps = -(-2048 // out.width)
    out = Image.fromarray(np.tile(np.asarray(out), (1, reps, 1))[:, :2048])
    dest = os.path.join(PACK, "walls", f"{id_}.png")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    out.save(dest, optimize=True)
    return dest


def main():
    pedidos = set(sys.argv[1:])
    for id_, (rels, paso, modo) in BALDOSAS.items():
        if pedidos and id_ not in pedidos:
            continue
        print("baldosas", id_, *baldosas(id_, rels, paso, modo), flush=True)
    for id_, (rel, cat, desc) in PISOS.items():
        if pedidos and id_ not in pedidos:
            continue
        print("piso", id_, piso(id_, rel, cat, desc), flush=True)
    for id_, args in MUROS.items():
        if pedidos and id_ not in pedidos:
            continue
        print("muro", id_, muro(id_, *args), flush=True)


if __name__ == "__main__":
    main()
