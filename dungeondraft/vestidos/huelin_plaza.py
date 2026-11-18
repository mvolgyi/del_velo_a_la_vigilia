#!/usr/bin/env python3
"""Vestido v2 del sector huelin-plaza (piloto): bloques en H de los setenta alrededor de un espacio abierto.

La geometría (fachadas = muros de Foundry, calles con su ancho, verdes, farolas) sale de sector_geo.mjs con el centro
reubicado en sectores/mejoras.json. El vestido compone la plaza que pide la historia: dos ficus con bancos de piedra,
el bar de Paco con su toldo y la terraza recogida (de noche), contenedores, coches aparcados de fondo, tendederos en
las azoteas, charcos.

  python3 dungeondraft/vestidos/huelin_plaza.py   → dungeondraft/mapas-v2/sectores/huelin-plaza.dungeondraft_map
"""
import json, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
sys.path.insert(0, os.path.expanduser("~/.claude/skills/dungeondraft/scripts"))
sys.path.insert(0, os.path.join(DD, "tools"))
import ddmap  # noqa: E402
from planos_a_dd import encadenar  # noqa: E402
from sectores_a_dd import en_pol, dist_seg, dentro, CALLE, U_POR_M  # noqa: E402

P = "res://packs/DelVeloVigilia/textures/"
V2 = P + "objects/v2/"
SID = "huelin-plaza"
g = json.load(open(os.path.join(DD, "sectores", SID + ".geo.json"), encoding="utf-8"))
PXM = g["pxPorMetro"]
PPC = PXM * 2
W, H = round(g["W"] / PPC), round(g["H"] / PPC)
c = lambda v: v / PPC              # px de la escena → casillas
cm = lambda m_: m_ * PXM / PPC     # metros → casillas
REAL = 128 / 168.0                 # escala para que una pieza v2 (51.2 px/pie) tenga su tamaño real con casillas de 2 m
rng = random.Random(23)
m = ddmap.Mapa(W, H, semilla=23)

# ---------------- suelo ----------------
m.terreno([P + "terrain/v2-acera.png", P + "terrain/calle-cesped.png", P + "terrain/solar.png", P + "terrain/calle-asfalto-b.png"])


def pinta_pols(canal, pols):
    def f(x, y):
        n = sum(any(en_pol(((x + dx) * PPC, (y + dy) * PPC), p) for p in pols) for dx in (-0.12, 0.12) for dy in (-0.12, 0.12))
        return n / 4
    m.pintar_funcion(canal, f)


verdes = [v for v in g["verde"] if v["tags"].get("leisure") != "pitch"]
pinta_pols(2, verdes)
m.ruido_terreno(3, escala=5, cobertura=0.18)           # tierra pisada y baldosas faltantes, a manchas


def patron_pol(pol, tex, capa=100, color="ffffffff", rot=0.0):
    for r in pol["ext"]:
        if len(r) > 2:
            m.patron([(c(x), c(y)) for x, y in r], tex, capa=capa, color=color, rot=rot)


# ---------------- calles (como la v1: calzadas con su ancho, sendas de losa) ----------------
def partir(pts, umbral=35):
    tramos, cortes, act = [], [], [pts[0]]
    for i in range(1, len(pts) - 1):
        a, b, c2 = pts[i - 1], pts[i], pts[i + 1]
        giro = abs((math.degrees(math.atan2(c2[1] - b[1], c2[0] - b[0]) - math.atan2(b[1] - a[1], b[0] - a[0])) + 180) % 360 - 180)
        act.append(b)
        if giro > umbral:
            tramos.append(act); cortes.append(b); act = [b]
    act.append(pts[-1]); tramos.append(act)
    return tramos, cortes


def circulo(cx, cy, r, n=20):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


for cl in sorted(g["calles"], key=lambda c_: -c_["prio"]):
    pts = [(c(x), c(y)) for x, y in cl["l"]]
    if len(pts) < 2:
        continue
    asf = cl["sup"] == "asfalto"
    tex = P + ("paths/calle-calzada.png" if asf else "paths/v2-senda.png")
    tapa = P + ("patterns/normal/calle-asfalto.png" if asf else "patterns/normal/v2/baldosa-a.png")
    capa = 200 if asf else 100
    tramos, cortes = partir(pts)
    r = cl["ancho"] / 2 / 2.0
    for q in cortes:
        m.patron(circulo(q[0], q[1], r * 0.97), tapa, capa=capa, color="ffbcc2d0" if not asf else "ffffffff")
    for t in tramos:
        if len(t) >= 2:
            m.camino(tex, t, ancho=round(cl["ancho"] * U_POR_M), capa=capa, suavidad=0.0)
    if asf:  # bordillo a cada lado de la calzada
        for lado in (-1, 1):
            for t in tramos:
                if len(t) < 2:
                    continue
                off = []
                for i, (x, y) in enumerate(t):
                    a = t[max(0, i - 1)]; b = t[min(len(t) - 1, i + 1)]
                    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
                    off.append((x - dy / L * r * lado, y + dx / L * r * lado))
                m.camino(P + "paths/calle-pretil.png", off, ancho=round(0.35 * U_POR_M), capa=200, suavidad=0.0)

# ---------------- edificios: azoteas de los bloques, fachadas = muros exactos ----------------
trastos = [k for k, v in CALLE.items() if v["tipo"] == "azotea"]


def interior_de(e):
    an = max(e["ext"], key=len)
    xs = [x for x, _ in an]; ys = [y for _, y in an]
    return an, xs, ys


for e in g["edificios"]:
    tono = rng.choice(["ffa6a4b0", "ffaeacb8", "ff9e9ca8"])
    patron_pol(e, P + "patterns/normal/calle-hormigon.png", capa=300, color=tono, rot=rng.choice([0, 90]))
    for r in e["ext"] + e.get("inn", []):
        if len(r) > 2:
            m.camino(P + "paths/calle-pretil.png", [(c(x), c(y)) for x, y in r] + [(c(r[0][0]), c(r[0][1]))],
                     ancho=round(0.5 * U_POR_M), capa=400, suavidad=0.0)
    an, xs, ys = interior_de(e)
    area = abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(an, an[1:] + an[:1]))) / 2 / PXM ** 2
    n = min(14, int(area / 45))
    puestos = []
    for _ in range(n * 10):
        if len(puestos) >= n:
            break
        q = (rng.uniform(min(xs), max(xs)), rng.uniform(min(ys), max(ys)))
        mg = 1.8 * PXM
        if not all(dentro((q[0] + dx, q[1] + dy), an) for dx in (-mg, 0, mg) for dy in (-mg, 0, mg)):
            continue
        if any(math.hypot(q[0] - o[0], q[1] - o[1]) < 3.2 * PXM for o in puestos) or not (0 < q[0] < g["W"] and 0 < q[1] < g["H"]):
            continue
        puestos.append(q)
        if rng.random() < 0.35:
            m.objeto(V2 + "calle/tendedero.png", c(q[0]), c(q[1]), rot=rng.choice([0, 90]) + rng.uniform(-4, 4), escala=REAL, capa=400)
        else:
            m.objeto(P + f"objects/calle/{rng.choice(trastos)}.png", c(q[0]), c(q[1]), rot=rng.choice([0, 90, 180, 270]), capa=400)

segs = [((w["c"][0], w["c"][1]), (w["c"][2], w["c"][3])) for w in g["muros"] if not w.get("door")]
for pts, loop in encadenar(segs):
    m.muro([(c(x), c(y)) for x, y in pts], P + "walls/muro-comisaria.png", loop=loop)

# ---------------- la plaza ----------------
def pieza(id_, xm, ym, rot=0.0, esc=1.0, carpeta="calle", capa=200, sombra=True):
    if not (0 <= cm(xm) <= W and 0 <= cm(ym) <= H):
        return None
    return m.objeto(f"{V2}{carpeta}/{id_}.png", cm(xm), cm(ym), rot=rot, escala=REAL * esc, capa=capa, sombra=sombra)


# Foco: los dos ficus viejos con su corro de bancos de piedra (el lugar de Manolo y su perro)
for (xm, ym, k) in ((27.5, 31.5, "ficus-a"), (41.0, 47.0, "ficus-b")):
    pieza("hojas-secas", xm + 1.5, ym + 2.0, rot=rng.uniform(0, 360), esc=1.8, capa=100, sombra=False)
    pieza("hojas-secas", xm - 2.5, ym - 1.0, rot=rng.uniform(0, 360), esc=1.5, capa=100, sombra=False)
    for ang in (20, 140, 260):
        a = math.radians(ang)
        pieza("banco-piedra", xm + 4.4 * math.cos(a), ym + 4.4 * math.sin(a), rot=ang + 90)
    pieza(k, xm, ym, rot=rng.uniform(0, 360), capa=700)
# El cantero redondo (el verde chico del cruce de sendas)
circulos = [v for v in verdes if max(v["ext"], key=len)]
for v in circulos:
    an = max(v["ext"], key=len)
    xs = [x for x, _ in an]; ys = [y for _, y in an]
    diam = (max(xs) - min(xs)) / PXM
    cx_, cy_ = (sum(xs) / len(xs)) / PXM, (sum(ys) / len(ys)) / PXM
    if diam < 9 and 0 < cx_ < g["W"] / PXM and 0 < cy_ < g["H"] / PXM:
        pieza("cantero-redondo", (sum(xs) / len(xs)) / PXM, (sum(ys) / len(ys)) / PXM, esc=diam / 4.0)

# El bar de Paco: toldo sobre la fachada sur del bloque noroeste, terraza recogida y encadenada
bar = next(p for p in g["puntos"] if p["poi"] == "bar-huelin")
bx, by = bar["x"] / PXM, bar["y"] / PXM
pieza("toldo-bar", bx, by + 2.2, rot=0, esc=1.7, capa=400)
pieza("terraza-apilada", bx - 3.2, by + 4.2, rot=-6)
pieza("terraza-apilada", bx + 2.4, by + 4.6, rot=8, esc=0.9)
pieza("papelera-calle", bx + 6.5, by + 1.2)
for dx in (-2.2, 1.0):
    m.objeto(V2 + "calcos/p-mancha-mugre-%d.png" % rng.randrange(6), cm(bx + dx), cm(by + 3.5), rot=rng.uniform(0, 360), escala=1.4, capa=100, sombra=False)

# Portal de Elías: felpudo de mugre y colillas (nada de luz pintada)
el = next(p for p in g["puntos"] if p["poi"] == "piso-elias")
m.objeto(V2 + "calcos/p-mancha-mugre-1.png", c(el["x"]), c(el["y"]) + 0.3, escala=0.9, capa=100, sombra=False)

# Bancos de madera a lo largo de las sendas, papeleras, bolardos en la boca de la calle
for (xm, ym, rot) in ((14, 38.5, 22), (58.5, 34.5, -60), (46.5, 56.5, 10)):
    pieza("banco-madera", xm, ym, rot=rot)
for (xm, ym) in ((16.5, 40.5), (60, 37.5), (35.5, 51.5)):
    pieza("papelera-calle", xm, ym)

# Contenedores en fila sobre la acera de la calle (este), y coches aparcados de fondo
apar = g["aparcamientos"]
libres = apar[2:]            # los dos primeros quedan para los tokens (el sedán de Somnia en doble fila)
coches = ["coche-a", "coche-b", "coche-c", "furgoneta", "coche-b"]
for i, a in enumerate(libres[:5]):
    k = coches[i % len(coches)]
    m.objeto(f"{V2}calle/{k}.png", c(a["x"]), c(a["y"]), rot=a["rotacion"] - 90, escala=REAL, capa=300)
if apar:
    a0 = apar[0]
    ang = math.radians(a0["rotacion"])
    for j, k in enumerate(("contenedor-verde", "contenedor-amarillo", "contenedor-azul")):
        d = 3.0 + j * 1.6
        m.objeto(f"{V2}calle/{k}.png", c(a0["x"]) + cm(d) * math.cos(ang) - cm(2.6) * math.sin(ang),
                 c(a0["y"]) + cm(d) * math.sin(ang) + cm(2.6) * math.cos(ang), rot=a0["rotacion"] - 90, escala=REAL, capa=300)
pieza("moto", 63.5, 44.5, rot=110)

# Farolas (luces de Foundry; acá solo el aparato visto desde arriba)
farolas = [k for k, v in CALLE.items() if v["tipo"] == "farola"]
for f in g["farolas"]:
    k = rng.choice(farolas)
    m.objeto(P + f"objects/calle/{k}.png", c(f["x"]), c(f["y"]), rot=rng.uniform(0, 360), escala=0.9, capa=400)

# Árboles de alcorque en las sendas
for (xm, ym) in ((8, 46), (22, 54.5), (62, 22), (70, 9), (12, 28.5)):
    pieza("arbol-alcorque", xm, ym, rot=rng.uniform(0, 360), esc=1.1, capa=700)

# Calle mojada: charcos y manchas en la calzada y en los bajos de los portales
for _ in range(16):
    x, y = rng.uniform(1, W - 1), rng.uniform(1, H - 1)
    m.objeto(V2 + "calcos/p-charco-%d.png" % rng.randrange(4), x, y, rot=rng.uniform(0, 360), escala=rng.uniform(1.0, 1.8),
             capa=100, sombra=False)
for a in apar:
    m.objeto(V2 + "calcos/p-aceite-%d.png" % rng.randrange(4), c(a["x"]), c(a["y"]), rot=rng.uniform(0, 360), escala=0.9, capa=100, sombra=False)

# Marco oscuro: la isla clara es la plaza
m.viñeta(ancho=2, densidad=0.22, escala=(1.2, 1.8))
os.makedirs(os.path.join(DD, "mapas-v2", "sectores"), exist_ok=True)
ruta = m.guardar(os.path.join(DD, "mapas-v2", "sectores", SID + ".dungeondraft_map"))
print(m.resumen(), "→", ruta)
