#!/usr/bin/env python3
"""
Sector de calle (geometría OSM de sectores.mjs, ver sector_geo.mjs) → mapa de Dungeondraft.

1 casilla de DD = 2 m; exportado a 100 px por casilla → 50 px/m, igual que la escena (4000×3000).
Capas: terreno (acera por defecto, césped, arena/tierra, mar) · patrones (puerto, plazas, azoteas) · caminos de DD
(calzadas con su ancho, línea central, vías) · muros = las fachadas de la escena (content/sectores/geo, sin las
puertas: quedan como hueco) · objetos (árboles y farolas recortados de los sectores pintados; lápidas del pack
Cruzada Escarlata en el cementerio). Sin luz pintada: las farolas son luces de Foundry.

  python3 dungeondraft/tools/sectores_a_dd.py [id ...]       → dungeondraft/mapas/sectores/<id>.dungeondraft_map
Un dungeondraft/sectores/<id>.extra.json (mejoras: edificios, muros) se suma a la geometría.
"""
import glob, json, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
RAIZ = os.path.dirname(DD)
sys.path.insert(0, os.path.expanduser("~/.claude/skills/dungeondraft/scripts"))
sys.path.insert(0, AQUI)
import ddmap  # noqa: E402
from planos_a_dd import encadenar  # noqa: E402

P = "res://packs/DelVeloVigilia/textures/"
CE = "res://packs/CruzadaEscarlata/textures/"
SALIDA = os.path.join(DD, "mapas", "sectores")
CALLE = json.load(open(os.path.join(DD, "pack", "calle.json"), encoding="utf-8"))
U_POR_M = 128          # unidades internas de DD por metro (256 por casilla de 2 m)
CATALOGO_POZO = json.load(open(os.path.join(DD, "pack", "recortes.json"), encoding="utf-8"))["convento-planta/20-pila"]["textura"].replace("textures/objects/", "")


def dentro(p, anillo):
    x, y = p; c = False
    n = len(anillo)
    for i in range(n):
        x1, y1 = anillo[i]; x2, y2 = anillo[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1 + 1e-12) + x1:
            c = not c
    return c


def en_pol(p, pol):
    return any(dentro(p, r) for r in pol["ext"]) and not any(dentro(p, r) for r in pol.get("inn", []))


def dist_seg(p, a, b):
    ax, ay = a; bx, by = b; px, py = p
    L2 = (bx - ax) ** 2 + (by - ay) ** 2
    t = 0 if L2 == 0 else max(0, min(1, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / L2))
    qx, qy = ax + t * (bx - ax), ay + t * (by - ay)
    return math.hypot(px - qx, py - qy), (qx, qy)


def construir(sid, semilla=5):
    g = json.load(open(os.path.join(DD, "sectores", sid + ".geo.json"), encoding="utf-8"))
    extra_f = os.path.join(DD, "sectores", sid + ".extra.json")
    extra = json.load(open(extra_f, encoding="utf-8")) if os.path.exists(extra_f) else {}
    f_mej = os.path.join(DD, "sectores", "mejoras.json")
    dd_mej = (json.load(open(f_mej, encoding="utf-8")).get(sid, {}) if os.path.exists(f_mej) else {}).get("dd", {})
    for k in ("edificios", "muros", "verde", "plazas", "arboles"):
        g[k] = g.get(k, []) + extra.get(k, [])
    pxm = g["pxPorMetro"]
    ppc = pxm * 2                          # px de la escena por casilla
    W, H = round(g["W"] / ppc), round(g["H"] / ppc)
    c = lambda v: v / ppc
    m = ddmap.Mapa(W, H, semilla=semilla)
    rng = random.Random(semilla)

    cementerio = [v for v in g["verde"] if v["tags"].get("landuse") == "cemetery" or v["tags"].get("amenity") == "grave_yard"]
    hay_mar = bool(g["mar"]) or bool(g["aguas"])
    t3 = P + "terrain/calle-arena.png"
    m.terreno([P + "terrain/calle-acera.png", P + "terrain/calle-cesped.png", t3,
               P + "terrain/calle-mar.png" if hay_mar else P + "terrain/calle-asfalto-b.png"])

    # Terreno: arena y mar con borde suave (cobertura por supermuestreo); el resto es acera.
    mar = g["mar"]

    def es(canal, xp, yp):
        if canal == 4:
            if mar:
                i, j = int(xp / mar["paso"]), int(yp / mar["paso"])
                if 0 <= i < mar["cols"] and 0 <= j < mar["filas"] and mar["m"][j * mar["cols"] + i]:
                    return True
            return any(en_pol((xp, yp), a_) for a_ in g["aguas"])
        return any(en_pol((xp, yp), p_) for p_ in g["playa"])

    def pinta(canal):
        def f(x, y):
            n = sum(es(canal, (x + dx) * ppc, (y + dy) * ppc) for dx in (-0.09, 0.09) for dy in (-0.09, 0.09))
            return n / 4
        return f
    if g["playa"]:
        m.pintar_funcion(3, pinta(3))
    if hay_mar:
        m.pintar_funcion(4, pinta(4))

    # Patrones: suelo del puerto, muelles, plazas peatonales, canchas.
    def patron_pol(pol, tex, capa=100, color="ffffffff", rot=0.0):
        for r in pol["ext"]:
            if len(r) > 2:
                m.patron([(c(x), c(y)) for x, y in r], tex, capa=capa, color=color, rot=rot)
    for p in g["puertoSuelo"] + g["muelles"]:
        patron_pol(p, P + "patterns/normal/calle-hormigon.png")
    for p in g["plazas"]:
        patron_pol(p, P + "patterns/normal/calle-losa.png")
    for v in g["verde"]:
        if v["tags"].get("leisure") == "pitch":
            patron_pol(v, P + "patterns/normal/calle-hormigon.png", color="ff9aa59f")
        elif v in cementerio:
            patron_pol(v, P + "patterns/normal/calle-tierra.png", color="ffb8b4ac")
        else:
            patron_pol(v, P + "patterns/normal/calle-cesped.png")

    # Calles: caminos de DD con su ancho (las más importantes encima). Peatonales y sendas, losa.
    def partir(pts, umbral=35):
        """Parte la polilínea donde gira más de `umbral` grados: DD hace inglete en las esquinas y en giros
        cerrados dibuja picos; sin suavizado (que inventa lazos). Devuelve tramos y los vértices de corte."""
        tramos, cortes, act = [], [], [pts[0]]
        for i in range(1, len(pts) - 1):
            a, b, c2 = pts[i - 1], pts[i], pts[i + 1]
            a1 = math.atan2(b[1] - a[1], b[0] - a[0]); a2 = math.atan2(c2[1] - b[1], c2[0] - b[0])
            giro = abs((math.degrees(a2 - a1) + 180) % 360 - 180)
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
        tex = P + ("paths/calle-calzada.png" if asf else "paths/calle-senda.png")
        tapa = P + ("patterns/normal/calle-asfalto.png" if asf else "patterns/normal/calle-losa.png")
        capa = 200 if asf else 100
        tramos, cortes = partir(pts)
        r = cl["ancho"] / 2 / 2.0          # casillas (2 m)
        for q in cortes:
            m.patron(circulo(q[0], q[1], r * 0.97), tapa, capa=capa)
        for t in tramos:
            if len(t) >= 2:
                m.camino(tex, t, ancho=round(cl["ancho"] * U_POR_M), capa=capa, suavidad=0.0)
    for cl in g["calles"]:
        if cl["sup"] == "asfalto" and cl["ancho"] >= 9 and len(cl["l"]) >= 2:
            m.camino(P + "paths/calle-linea.png", [(c(x), c(y)) for x, y in cl["l"]], ancho=round(0.9 * U_POR_M), capa=200, suavidad=1.0)
    for v in g["vias"]:
        if len(v) >= 2:
            m.camino(P + "paths/calle-via.png", [(c(x), c(y)) for x, y in v], ancho=round(2.6 * U_POR_M), capa=200, suavidad=0.0)

    trastos = [k for k, v in CALLE.items() if v["tipo"] == "azotea"]

    def aparatos(e):
        anillo = max(e["ext"], key=len) if e["ext"] else []
        if len(anillo) < 3 or not trastos:
            return
        xs = [x for x, _ in anillo]; ys = [y for _, y in anillo]
        area = abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(anillo, anillo[1:] + anillo[:1]))) / 2 / pxm ** 2
        n = min(10, int(area / 60)); colocados = []
        for _ in range(n * 8):
            if len(colocados) >= n:
                break
            q = (rng.uniform(min(xs), max(xs)), rng.uniform(min(ys), max(ys)))
            margen = 1.6 * pxm
            if not all(dentro((q[0] + dx, q[1] + dy), anillo) for dx in (-margen, 0, margen) for dy in (-margen, 0, margen)):
                continue
            if any(math.hypot(q[0] - o[0], q[1] - o[1]) < 3 * pxm for o in colocados):
                continue
            if not (0 < q[0] < g["W"] and 0 < q[1] < g["H"]):
                continue
            colocados.append(q)
            m.objeto(P + f"objects/calle/{rng.choice(trastos)}.png", c(q[0]), c(q[1]), rot=rng.choice([0, 90, 180, 270]), capa=400)

    # Edificios: azotea (patrón, rotación y tono por edificio) y fachadas = muros de la escena sin las puertas.
    for i, e in enumerate(g["edificios"]):
        tejado = e["id"] in dd_mej.get("tejado", []) or e["tags"].get("building") in ("church", "chapel", "convent", "religious", "cathedral")
        if tejado:
            patron_pol(e, P + "patterns/normal/calle-tejado.png", capa=300, color="ffd8d0cc")
        else:
            tono = rng.choice(["ffb4b2c2", "ffbcbac8", "ffaeaeba", "ffb8b4bc"])
            patron_pol(e, P + "patterns/normal/calle-hormigon.png", capa=300, color=tono, rot=rng.choice([0, 30, 60, 90]))
            aparatos(e)
        for r in e["ext"] + e.get("inn", []):
            if len(r) > 2:
                m.camino(P + "paths/calle-pretil.png", [(c(x), c(y)) for x, y in r] + [(c(r[0][0]), c(r[0][1]))],
                         ancho=round(0.42 * U_POR_M), capa=400, suavidad=0.0)
        for r in e.get("inn", []):
            if len(r) > 2:
                claustro = e["id"] in dd_mej.get("claustro", [])
                m.patron([(c(x), c(y)) for x, y in r], P + "patterns/normal/" + ("calle-tierra.png" if claustro else "calle-hormigon.png"),
                         capa=400, color="ffc8c4bc" if claustro else "ffffffff")
                if claustro:
                    xs = [x for x, _ in r]; ys = [y for _, y in r]
                    m.objeto(P + "objects/" + CATALOGO_POZO, c(sum(xs) / len(xs)), c(sum(ys) / len(ys)), escala=1.0, capa=400)
    segs = [((w["c"][0], w["c"][1]), (w["c"][2], w["c"][3])) for w in g["muros"] if not w.get("door")]
    for pts, loop in encadenar(segs):
        m.muro([(c(x), c(y)) for x, y in pts], P + "walls/muro-comisaria.png", loop=loop)

    # Árboles: un recorte por posición (escala según el radio de la copa).
    arbs = [k for k, v in CALLE.items() if v["tipo"] in ("arbol", "cipres")]
    en_mapa = lambda x, y: -0.9 <= c(x) <= W + 0.9 and -0.9 <= c(y) <= H + 0.9
    for t in g["arboles"]:
        if not en_mapa(t["x"], t["y"]):
            continue
        k = rng.choice(arbs)
        ruta = os.path.join(DD, "pack", "DelVeloVigilia", "textures", "objects", "calle", k + ".png")
        ancho_m = _ancho_png(ruta) / U_POR_M
        diam = 2 * t["radio"] / pxm * (0.65 if t.get("cipres") else 1.05)
        m.objeto(P + f"objects/calle/{k}.png", c(t["x"]), c(t["y"]), rot=rng.uniform(0, 360),
                 escala=diam / ancho_m * 1.3, capa=400)

    # Farolas: el brazo hacia la calzada más cercana.
    farolas = [k for k, v in CALLE.items() if v["tipo"] == "farola"]
    calzadas = [cl for cl in g["calles"] if cl["sup"] == "asfalto"]
    for f in g["farolas"]:
        if not en_mapa(f["x"], f["y"]):
            continue
        p = (f["x"], f["y"]); mejor = None
        for cl in calzadas:
            for a, b in zip(cl["l"], cl["l"][1:]):
                d, q = dist_seg(p, a, b)
                if mejor is None or d < mejor[0]:
                    mejor = (d, q)
        ang = math.degrees(math.atan2(mejor[1][1] - p[1], mejor[1][0] - p[0])) if mejor else 0
        k = rng.choice(farolas)
        m.objeto(P + f"objects/calle/{k}.png", c(f["x"]), c(f["y"]), rot=ang - CALLE[k].get("brazo_grados", 180),
                 escala=1.0, capa=400)

    # Cementerio: tumbas recortadas del cementerio pintado, en filas a lo largo del eje del recinto.
    tumbas = [k for k, v in CALLE.items() if v["tipo"] == "tumba"]
    for v in cementerio:
        anillo = max(v["ext"], key=len)
        lados = list(zip(anillo, anillo[1:] + anillo[:1]))
        (ax, ay), (bx, by) = max(lados, key=lambda l: math.hypot(l[1][0] - l[0][0], l[1][1] - l[0][1]))
        ang = math.atan2(by - ay, bx - ax)
        ux, uy, vx, vy = math.cos(ang), math.sin(ang), -math.sin(ang), math.cos(ang)
        xs = [x for x, _ in anillo]; ys = [y for _, y in anillo]
        cx0, cy0 = sum(xs) / len(xs), sum(ys) / len(ys)
        R_ = max(max(xs) - min(xs), max(ys) - min(ys))
        paso_u, paso_v = 2.2 * pxm, 4.2 * pxm
        for j in range(-int(R_ / paso_v), int(R_ / paso_v) + 1):
            for i in range(-int(R_ / paso_u), int(R_ / paso_u) + 1):
                q = (cx0 + (i * paso_u + (j % 2) * 0.4 * pxm) * ux + j * paso_v * vx, cy0 + (i * paso_u) * uy + j * paso_v * vy)
                if not (0 < q[0] < g["W"] and 0 < q[1] < g["H"]) or not en_pol(q, v) or rng.random() > 0.9:
                    continue
                if any(math.hypot(q[0] - t["x"], q[1] - t["y"]) < t["radio"] + 1.2 * pxm for t in g["arboles"]):
                    continue
                if any(dist_seg(q, a_, b_)[0] < (cl["ancho"] / 2 + 1.6) * pxm for cl in g["calles"] for a_, b_ in zip(cl["l"], cl["l"][1:])):
                    continue
                m.objeto(P + f"objects/calle/{rng.choice(tumbas)}.png", c(q[0]), c(q[1]),
                         rot=math.degrees(ang) + 90 + rng.uniform(-4, 4), escala=1.35, capa=300)
    return m


_ANCHOS = {}


def _ancho_png(ruta):
    if ruta not in _ANCHOS:
        with open(ruta, "rb") as f:
            f.read(16)
            _ANCHOS[ruta] = int.from_bytes(f.read(4), "big")
    return _ANCHOS[ruta]


def main():
    ids = [a for a in sys.argv[1:] if not a.startswith("--")] or \
        sorted(os.path.basename(f)[:-9] for f in glob.glob(os.path.join(DD, "sectores", "*.geo.json")))
    os.makedirs(SALIDA, exist_ok=True)
    for sid in ids:
        m = construir(sid)
        ruta = m.guardar(os.path.join(SALIDA, sid + ".dungeondraft_map"))
        print(sid, m.resumen(), flush=True)


if __name__ == "__main__":
    main()
