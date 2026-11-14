#!/usr/bin/env python3
"""
Plano vectorial de la crónica (content/planos/*.json, en pies) → mapa de Dungeondraft (.dungeondraft_map).

DD reemplaza al repintado con el modelo (pintar-planos.mjs): recibe la misma geometría y devuelve el fondo. Los muros
se derivan igual que en tools/planos.mjs (bordes de habitaciones unidos, menos los vanos), así lo pintado cae exacto
sobre los muros de Foundry. 1 casilla de DD = 5 pies; exportado a 150 px por casilla → 30 px por pie.

Assets: el pack DelVeloVigilia (pisos, muros y muebles recortados de los mapas pintados de la crónica; ver
recortar_muebles.py y hacer_texturas.py). Los muebles móviles NO se dibujan (son tiles de Foundry), las puertas
quedan como vano vacío con umbral, no hay luz ni texto (MAPS_SPEC §2).

  python3 dungeondraft/tools/planos_a_dd.py [id ...]       → dungeondraft/mapas/<id>.dungeondraft_map
Un plano en dungeondraft/planos/<id>.json (versión mejorada) gana sobre el de content/planos/.
"""
import json, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
RAIZ = os.path.dirname(DD)
sys.path.insert(0, os.path.expanduser("~/.claude/skills/dungeondraft/scripts"))
import ddmap  # noqa: E402

P = "res://packs/DelVeloVigilia/textures/"
FA = "res://packs/FA30DDXY/textures/"
PIE = 1 / 5.0      # casillas por pie
SALIDA = os.path.join(DD, "mapas")
CATALOGO = json.load(open(os.path.join(DD, "pack", "recortes.json"), encoding="utf-8"))

MUROS = {"clinica": "muro-clinica", "departamento": "muro-depto", "convento": "muro-convento", "cripta": "muro-cripta"}
MURO_POR_PLANO = {"somnia-planta-vieja": "muro-viejo", "comisaria-interior": "muro-comisaria",
                  "laboratorio-satelite": "muro-comisaria"}
EXTERIOR = {"clinica": "asfalto", "departamento": "macizo", "convento": "empedrado", "cripta": "roca",
            "asfalto": "asfalto", "edificio": "macizo", "empedrado": "empedrado", "roca": "roca", "solar": "solar"}


def piso_textura(piso, plano):
    pal = plano.get("paleta")
    pid = plano["id"]
    clinica_somnia = pid.startswith("somnia") or pid == "laboratorio-satelite"
    t = {
        "linoleo": "linoleo-clinica" if clinica_somnia else "linoleo",
        "baldosa": "baldosa-cocina" if pal == "departamento" else "baldosa",
        "azulejo": "azulejo",
        "terrazo": "terrazo" if pid in ("somnia-planta-vieja", "piso-de-elias", "somnia-planta-nueva") else "terrazo-claro",
        "moqueta": "moqueta",
        "tecnico": "linoleo",
        "hormigon": "hormigon-gris" if pid in ("comisaria-interior", "laboratorio-satelite") else "hormigon",
        "parquet": "parquet",
        "piedra": "piedra-claustro" if pal == "convento" else "piedra",
        "iglesia": "iglesia",
        "piedra-humeda": "piedra-humeda",
    }.get(piso)
    color = {"tecnico": "ffc8ccd2"}.get(piso, "ffffffff")
    return (P + "patterns/normal/" + t + ".png", color) if t else (None, None)


def cargar_plano(pid):
    f = os.path.join(DD, "planos", pid + ".json")
    if os.path.exists(f):
        return json.load(open(f, encoding="utf-8"))
    for nombre in os.listdir(os.path.join(RAIZ, "content", "planos")):
        d = json.load(open(os.path.join(RAIZ, "content", "planos", nombre), encoding="utf-8"))
        for p in d.get("planos", [d]):
            if p["id"] == pid:
                return p
    raise SystemExit(f"no encuentro el plano {pid}")


def todos_los_ids():
    ids = []
    for nombre in sorted(os.listdir(os.path.join(RAIZ, "content", "planos"))):
        d = json.load(open(os.path.join(RAIZ, "content", "planos", nombre), encoding="utf-8"))
        ids += [p["id"] for p in d.get("planos", [d])]
    return ids


# ---------- muros (misma lógica que tools/planos.mjs: derivarMuros) ----------

def normalizar_vanos(plano):
    out = []
    for v in plano.get("vanos", []):
        if v["tipo"] != "arcada":
            out.append(v); continue
        paso, pilar = v.get("paso", 5), v.get("pilar", 1)
        t = 0.0
        while t < v["w"] - 1e-9:
            ini, fin = t + pilar / 2, min(t + paso, v["w"]) - pilar / 2
            if fin - ini >= 0.5:
                out.append({**v, "tipo": "abierto", "x": v["x"] + ini if v["eje"] == "h" else v["x"],
                            "y": v["y"] + ini if v["eje"] == "v" else v["y"], "w": fin - ini, "_arcada": True})
            t += paso
    return out


def unir(tramos):
    tramos = sorted(tramos)
    out = []
    for a, b in tramos:
        if out and a <= out[-1][1] + 1e-9:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def restar(tramos, huecos):
    out = []
    for a, b in tramos:
        partes = [[a, b]]
        for h0, h1 in huecos:
            nuevas = []
            for x0, x1 in partes:
                if h1 <= x0 + 1e-9 or h0 >= x1 - 1e-9:
                    nuevas.append([x0, x1]); continue
                if h0 > x0 + 1e-9:
                    nuevas.append([x0, h0])
                if h1 < x1 - 1e-9:
                    nuevas.append([h1, x1])
            partes = nuevas
        out += [p for p in partes if p[1] - p[0] > 1e-6]
    return out


def segmentos_de_muro(plano, vanos):
    """Segmentos (en pies) de muro macizo: bordes de habitaciones menos todos los vanos (los vidrios aparte)."""
    rectas = {}
    for h in plano["habitaciones"]:
        if h.get("sinMuros"):
            continue
        for eje, fija, a, b in (("h", h["y"], h["x"], h["x"] + h["w"]), ("h", h["y"] + h["h"], h["x"], h["x"] + h["w"]),
                                ("v", h["x"], h["y"], h["y"] + h["h"]), ("v", h["x"] + h["w"], h["y"], h["y"] + h["h"])):
            rectas.setdefault((eje, fija), []).append([a, b])
    huecos = {}
    for v in vanos:
        fija = v["y"] if v["eje"] == "h" else v["x"]
        ini = v["x"] if v["eje"] == "h" else v["y"]
        huecos.setdefault((v["eje"], fija), []).append([ini, ini + v["w"]])
    segs = []
    for (eje, fija), tramos in rectas.items():
        for a, b in restar(unir(tramos), huecos.get((eje, fija), [])):
            segs.append(((a, fija), (b, fija)) if eje == "h" else ((fija, a), (fija, b)))
    return segs


def encadenar(segs):
    """Une segmentos que comparten extremo de grado 2 en polilíneas (esquinas sin corte); devuelve [(puntos, loop)]."""
    key = lambda p: (round(p[0], 4), round(p[1], 4))
    ady = {}
    for i, (a, b) in enumerate(segs):
        ady.setdefault(key(a), []).append(i)
        ady.setdefault(key(b), []).append(i)
    usados, out = set(), []

    def recorrer(inicio, i):
        pts = [inicio]
        actual = inicio
        while i is not None and i not in usados:
            usados.add(i)
            a, b = segs[i]
            sig = b if key(a) == key(actual) else a
            pts.append(sig)
            actual = sig
            cand = [j for j in ady[key(sig)] if j not in usados]
            i = cand[0] if len(ady[key(sig)]) == 2 and cand else None
        return pts

    # primero desde extremos que no son de grado 2 (puntas y T)
    for p, lista in list(ady.items()):
        if len(lista) != 2:
            for i in lista:
                if i not in usados:
                    out.append((recorrer(p, i), False))
    for i in range(len(segs)):
        if i not in usados:
            pts = recorrer(key(segs[i][0]), i)
            loop = key(pts[0]) == key(pts[-1])
            out.append((pts[:-1] if loop else pts, loop))
    # fusionar tramos colineales consecutivos
    limpios = []
    for pts, loop in out:
        q = [pts[0]]
        for k in range(1, len(pts) - 1):
            a, b, c = q[-1], pts[k], pts[k + 1]
            if abs((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])) > 1e-6:
                q.append(b)
        q.append(pts[-1])
        limpios.append((q, loop))
    return limpios


# ---------- armado ----------

def construir(pid, semilla=3):
    plano = cargar_plano(pid)
    W, H = plano["ancho"] * PIE, plano["alto"] * PIE
    if abs(W - round(W)) > 1e-6 or abs(H - round(H)) > 1e-6:
        raise SystemExit(f"{pid}: el lienzo ({plano['ancho']}×{plano['alto']} pies) no es múltiplo de 5")
    m = ddmap.Mapa(round(W), round(H), semilla=semilla)
    rng = random.Random(semilla)
    pal = plano.get("paleta")
    ext = EXTERIOR.get(plano.get("fondo") or pal, "macizo")

    # 1. Terreno: exterior en el canal 1; grava (patios) en el 2.
    m.terreno([P + f"terrain/{ext}.png", P + "terrain/grava.png", P + "terrain/solar.png", P + "terrain/roca.png"])
    c = lambda v: v * PIE

    # 2. Pisos por habitación (patrones con borde duro: los muros tapan la junta).
    for h in plano["habitaciones"]:
        x0, y0, x1, y1 = c(h["x"]), c(h["y"]), c(h["x"] + h["w"]), c(h["y"] + h["h"])
        if h["piso"] in ("grava", "tierra"):
            m.pintar_rect(2, x0 + 0.05, y0 + 0.05, x1 - 0.05, y1 - 0.05, dureza=1.0, borde=0.15, ruido=0.1)
            continue
        tex, color = piso_textura(h["piso"], plano)
        if not tex:
            print(f"aviso: {pid}: piso sin textura: {h['piso']}", file=sys.stderr); continue
        m.patron([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], tex, color=color)

    # 3. Vanos: quedan vacíos (la hoja la pone Foundry); los pisos de las dos salas se tocan en la línea del muro.
    vanos = normalizar_vanos(plano)

    # 4. Muros (una textura por edificio) y paños de vidrio.
    tex_muro = P + "walls/" + MURO_POR_PLANO.get(pid, MUROS.get(pal, "muro-clinica")) + ".png"
    # Arcadas: los pilares entre vanos son columnas (objeto), no tramos de muro de un pie.
    lineas_arcada = {(v["eje"], v["y"] if v["eje"] == "h" else v["x"]) for v in plano.get("vanos", []) if v["tipo"] == "arcada"}
    segs, pilares = [], []
    for a, b in segmentos_de_muro(plano, vanos):
        eje, fija = ("h", a[1]) if a[1] == b[1] else ("v", a[0])
        largo = abs(b[0] - a[0]) + abs(b[1] - a[1])
        if (eje, fija) in lineas_arcada and largo <= 1.51:
            pilares.append(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))
        else:
            segs.append((a, b))
    col = CATALOGO.get("cripta/17-columna")
    for x, y in pilares:
        m.objeto("res://packs/DelVeloVigilia/" + col["textura"], c(x), c(y), escala=0.62, capa=200)
    for pts, loop in encadenar(segs):
        m.muro([(c(x), c(y)) for x, y in pts], tex_muro, loop=loop)
    for v in vanos:
        if v["tipo"] == "vidrio":
            a = (c(v["x"]), c(v["y"]))
            b = (c(v["x"] + v["w"]), c(v["y"])) if v["eje"] == "h" else (c(v["x"]), c(v["y"] + v["w"]))
            m.muro([a, b], P + "walls/vidrio.png", loop=False, sombra=False)

    # 5. Muebles fijos: el recorte de su propio mapa pintado, en su huella.
    for i, mu in enumerate(plano.get("muebles", [])):
        clave = f"{pid}/{i:02d}-{mu['tipo']}"
        cat = CATALOGO.get(clave)
        if not cat:
            continue
        if (cat["x"], cat["y"], cat["w"], cat["h"]) != (mu["x"], mu["y"], mu["w"], mu["h"]):
            print(f"aviso: {clave}: el mueble se movió en el plano mejorado; uso el recorte igual", file=sys.stderr)
        cx, cy = c(mu["x"] + mu["w"] / 2), c(mu["y"] + mu["h"] / 2)
        capa = 100 if mu["tipo"] in ("escalera", "trampilla", "nicho") else 200
        m.objeto("res://packs/DelVeloVigilia/" + cat["textura"], cx, cy, capa=capa, sombra=mu["tipo"] not in ("escalera", "trampilla"))

    return m, plano


def main():
    ids = [a for a in sys.argv[1:] if not a.startswith("--")] or todos_los_ids()
    os.makedirs(SALIDA, exist_ok=True)
    for pid in ids:
        m, plano = construir(pid)
        ruta = m.guardar(os.path.join(SALIDA, pid + ".dungeondraft_map"))
        print(pid, m.resumen(), "→", os.path.relpath(ruta, RAIZ))


if __name__ == "__main__":
    main()
