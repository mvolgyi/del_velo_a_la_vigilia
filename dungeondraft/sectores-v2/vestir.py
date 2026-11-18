#!/usr/bin/env python3
"""Diseño de un sector v2 → .dungeondraft_map (y su geo JSON para Foundry).

1 casilla de DD = 2 m; se exporta a 100 px por casilla (50 px/m, 4000 × 3000 como la escena). Texturas sv2-* (de cero
con Z-Image, sin las manchas de los mapas pintados), piezas v2 a tamaño real, sin luz pintada (las farolas son luces de
Foundry). Lo que hace que un techo no sea un sello repetido: cada edificio con su material y su tono, los de teja a dos
aguas con un faldón más oscuro y la cumbrera, las azoteas con pretil, casetón, patio de luces y sus trastos, y manchas
de humedad encima. La calle: bordillos, pintura vial gastada, charcos junto al cordón, aceite bajo los coches.

  python3 dungeondraft/sectores-v2/vestir.py [id ...]   → dungeondraft/mapas-v2/sectores/<id>.dungeondraft_map
                                                          + dungeondraft/sectores-v2/geo/<id>.json
"""
import json, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.expanduser("~/.claude/skills/dungeondraft/scripts"))
import ddmap  # noqa: E402
from diseno import cargar, SECTORES, DD, RAIZ, dentro, centro, area  # noqa: E402

P = "res://packs/DelVeloVigilia/textures/"
PAT = P + "patterns/normal/sv2-"
TER = P + "terrain/sv2-"
PATH = P + "paths/sv2-"
V2 = P + "objects/v2/"
U = 128                      # unidades internas por metro (256 por casilla de 2 m)
REAL = 128 / 168.0           # pieza v2 (51,2 px/pie = 168 px/m) a tamaño real en una casilla de 2 m
c = lambda v: v / 2.0        # metros → casillas

PATRON = {"acera": "acera", "empedrado": "empedrado", "losas": "losas", "losas-claras": "losas-claras",
          "plaza": "plaza", "hormigon": "hormigon", "ladrillo": "ladrillo", "rampa": "hormigon",
          "asfalto": "asfalto", "aparcamiento": "asfalto", "bateria": "asfalto"}
TERRENO = {"cesped": "cesped", "tierra": "tierra", "cauce": "cauce", "claustro": "claustro"}
PIEZA = {  # tipo → (archivo en objects/v2, escala extra)
    "contenedor-verde": ("calle/contenedor-verde", 1), "contenedor-amarillo": ("calle/contenedor-amarillo", 1),
    "contenedor-azul": ("calle/contenedor-azul", 1), "coche-a": ("calle/coche-a", 1), "coche-b": ("calle/coche-b", 1),
    "coche-c": ("calle/coche-c", 1), "furgoneta": ("calle/furgoneta", 1), "moto": ("calle/moto", 1),
    "bolardo": ("calle/bolardo", 1), "alcantarilla": ("calle/alcantarilla", 1), "rejilla-desague": ("calle/rejilla-desague", 1),
    "banco-madera": ("calle/banco-madera", 1), "banco-piedra": ("calle/banco-piedra", 1), "papelera-calle": ("calle/papelera-calle", 1),
    "hojas-secas": ("calle/hojas-secas", 1), "ficus-a": ("calle/ficus-a", 1), "ficus-b": ("calle/ficus-b", 1),
    "seto": ("calle/seto", 1), "terraza-apilada": ("calle/terraza-apilada", 1), "toldo-bar": ("calle/toldo-bar", 1),
    "tendedero": ("calle/tendedero", 1), "topes": ("interior/topes-goma", 1), "palmera": ("calle/palmera", 1),
    "corro-bancos": ("calle/bancos-corro", 1),
}
for k in ("naranjo-seco", "andamio", "claraboya-larga", "enfriadora", "conducto", "caseton",
          "antena", "chimenea", "deposito-agua", "quiosco", "cuba-escombros", "balcon", "balcon-ropa", "maceta",
          "marquesina", "barrera", "cabina", "jardinera", "canas",
          "carro-super", "neumatico", "ramas", "fuente-beber", "farola-plaza", "farola-pared", "farola-alta",
          "alcorque-seco"):
    PIEZA[k] = ("calle/" + k, 1)
PIEZA["naranjo-alcorque"] = ("calle/arbol-alcorque", 1.1)
PIEZA["pozo"] = (P + "objects/muebles/convento-planta/20-pila.png", 1.3)
# árboles recortados de los sectores pintados (v1, a 128 px/m: escala nativa)
V1 = {"arbol-ribera": ["arbol-martiricos-laboratorio-02", "arbol-martiricos-laboratorio-03", "arbol-martiricos-laboratorio-11"],
      "arbol-parque": ["arbol-comisaria-02", "arbol-comisaria-03", "arbol-comisaria-05", "arbol-cementerio-ingles-00"]}
CAPA = {"naranjo-alcorque": 900, "naranjo-seco": 700, "ficus-a": 900, "ficus-b": 900, "arbol-ribera": 900,
        "arbol-parque": 900, "palmera": 900, "balcon": 700, "balcon-ropa": 700, "maceta": 700, "marquesina": 700,
        "toldo-bar": 700, "andamio": 400, "farola-pared": 700, "farola-alta": 700, "farola-plaza": 700}
PISO = {"alcantarilla", "rejilla-desague", "hojas-secas", "alcorque-seco"}
SIN_SOMBRA = PISO | {"canas"}


def existe_tex(t):
    return os.path.exists(os.path.join(DD, "pack", "DelVeloVigilia", t.replace(P.rsplit("textures/", 1)[0], "")))


# ---------- geometría ----------
def clip_semiplano(pol, eje, valor, menor):
    """Sutherland–Hodgman contra x|y <= valor (menor) o >= valor."""
    out = []
    k = 0 if eje == "x" else 1
    adentro = (lambda p: p[k] <= valor + 1e-9) if menor else (lambda p: p[k] >= valor - 1e-9)
    for a, b in zip(pol, pol[1:] + pol[:1]):
        ia, ib = adentro(a), adentro(b)
        if ia:
            out.append(a)
        if ia != ib:
            t = (valor - a[k]) / ((b[k] - a[k]) or 1e-9)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def clip_rect(pol, x0, y0, x1, y1):
    for eje, v, menor in (("x", x0, False), ("x", x1, True), ("y", y0, False), ("y", y1, True)):
        pol = clip_semiplano(pol, eje, v, menor)
        if len(pol) < 3:
            return []
    return pol


def convexo(pol):
    s = 0
    n = len(pol)
    for i in range(n):
        a, b, c_ = pol[i], pol[(i + 1) % n], pol[(i + 2) % n]
        z = (b[0] - a[0]) * (c_[1] - b[1]) - (b[1] - a[1]) * (c_[0] - b[0])
        if abs(z) > 1e-9:
            if s == 0:
                s = 1 if z > 0 else -1
            elif (z > 0) != (s > 0):
                return False
    return True


def clip_convexo(sujeto, clip):
    """Intersección de un polígono cualquiera (sujeto) con uno convexo (clip)."""
    if area(clip) <= 0:
        return []
    orient = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(clip, clip[1:] + clip[:1]))
    out = sujeto
    for a, b in zip(clip, clip[1:] + clip[:1]):
        if len(out) < 3:
            return []
        def lado(p):
            z = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
            return z >= -1e-9 if orient > 0 else z <= 1e-9
        nuevo = []
        for p, q in zip(out, out[1:] + out[:1]):
            ip, iq = lado(p), lado(q)
            if ip:
                nuevo.append(p)
            if ip != iq:
                dx, dy = q[0] - p[0], q[1] - p[1]
                ex, ey = b[0] - a[0], b[1] - a[1]
                den = dx * ey - dy * ex
                if abs(den) > 1e-12:
                    t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / den
                    nuevo.append((p[0] + dx * t, p[1] + dy * t))
        out = nuevo
    return out if len(out) >= 3 else []


def offset_lado(a, b, d):
    L = math.dist(a, b) or 1
    nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
    return (a[0] + nx * d, a[1] + ny * d), (b[0] + nx * d, b[1] + ny * d)


class Vestidor:
    def __init__(self, d, semilla=7):
        self.d = d
        self.rng = random.Random(semilla)
        self.m = ddmap.Mapa(round(c(d.W)), round(c(d.H)), semilla=semilla)
        self.W, self.H = d.W, d.H

    def cel(self, pol):
        return [(c(x), c(y)) for x, y in pol]

    def en_mapa(self, x, y, margen=0.0):
        return -margen <= x <= self.W + margen and -margen <= y <= self.H + margen

    def pieza(self, tipo, x, y, rot=0.0, esc=1.0, capa=None, sombra=None, espejo=False):
        if not self.en_mapa(x, y, 2):
            return None
        if tipo in V1:
            tex, e0 = P + "objects/calle/" + self.rng.choice(V1[tipo]) + ".png", 1 / REAL
        elif tipo in PIEZA:
            rel, e0 = PIEZA[tipo]
            tex = rel if rel.startswith("res://") else V2 + rel + ".png"
        else:
            print(f"  (sin pieza para {tipo})", file=sys.stderr)
            return None
        if not existe_tex(tex):
            print(f"  (falta la pieza {tipo})", file=sys.stderr)
            return None
        capa = capa or CAPA.get(tipo, 100 if tipo in PISO else 300)
        sombra = (tipo not in SIN_SOMBRA) if sombra is None else sombra
        return self.m.objeto(tex, c(x), c(y), rot=rot, escala=REAL * e0 * esc, capa=capa, sombra=sombra, espejo=espejo)

    def calco(self, tipo, x, y, esc=1.0, rot=None, capa=100):
        n = {"charco": 4, "aceite": 4, "mugre": 6, "agua": 5, "rayones": 6}[tipo]
        nombre = {"charco": "p-charco", "aceite": "p-aceite", "mugre": "p-mancha-mugre", "agua": "p-mancha-agua",
                  "rayones": "p-rayones"}[tipo]
        tex = f"{V2}calcos/{nombre}-{self.rng.randrange(n)}.png"
        rot = self.rng.uniform(0, 360) if rot is None else rot
        return self.m.objeto(tex, c(x), c(y), rot=rot, escala=esc, capa=capa, sombra=False, espejo=self.rng.random() < 0.5)

    # ---------- suelo ----------
    def suelo(self):
        d, m = self.d, self.m
        terr = []
        for s in d.suelos:
            t = TERRENO.get(s["sup"])
            if t and t not in terr:
                terr.append(t)
        base = ["asfalto"] + (["asfalto-b"] if len(terr) < 3 else []) + terr
        base = base[:4]
        m.terreno([TER + t + ".png" for t in base])
        canal = {t: i + 1 for i, t in enumerate(base)}
        if "asfalto-b" in canal:
            m.ruido_terreno(canal["asfalto-b"], escala=5, cobertura=0.32)
        for s in d.suelos:
            t = TERRENO.get(s["sup"])
            if t:
                pol = s["pol"]
                def f(x, y, pol=pol):
                    n = sum(dentro(((x + dx) * 2, (y + dy) * 2), pol) for dx in (-0.15, 0.15) for dy in (-0.15, 0.15))
                    return n / 4
                m.pintar_funcion(canal[t], f)
        for s in d.suelos:
            sup = s["sup"]
            pol = clip_rect(s["pol"], -1, -1, self.W + 1, self.H + 1)
            if not pol:
                continue
            if sup in PATRON:
                color = {"rampa": "ffa8aab0", "aparcamiento": "fff4f4f4"}.get(sup, "ffffffff")
                m.patron(self.cel(pol), PAT + PATRON[sup] + ".png", capa=100, color=color, rot=0)
            elif sup == "agua":
                m.patron(self.cel(pol), PAT + "agua.png", capa=100, color="ffc8ccd0")
            elif sup == "cebra":
                self.cebra(pol)
            elif sup == "canalillo":
                xs = [p[0] for p in pol]; ys = [p[1] for p in pol]
                xm = (min(xs) + max(xs)) / 2
                m.camino(PATH + "canalillo.png", [(c(xm), c(min(ys))), (c(xm), c(max(ys)))], ancho=round(0.55 * U), capa=200, suavidad=0)
            if sup in ("aparcamiento", "bateria"):
                self.aparcamiento(pol, bateria=sup == "bateria")
        # bordillos: borde de cada acera/plaza contra la calzada
        for s in d.suelos:
            if s["sup"] in ("acera", "plaza", "losas", "losas-claras"):
                pol = s["pol"]
                for a, b in zip(pol, pol[1:] + pol[:1]):
                    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                    if self._sobre_calzada(mid, a, b):
                        m.camino(PATH + "bordillo.png", [(c(a[0]), c(a[1])), (c(b[0]), c(b[1]))], ancho=round(0.3 * U), capa=200, suavidad=0)

    def _sobre_calzada(self, mid, a, b):
        """El lado (a, b) de una acera toca calzada si un punto un poco afuera cae en asfalto y no en otra acera."""
        for dd in (0.4, -0.4):
            p1, _ = offset_lado(a, b, dd)
            q = (mid[0] + (p1[0] - a[0]), mid[1] + (p1[1] - a[1]))
            if not self.en_mapa(*q):
                continue
            sup = self.sup_en(q)
            if sup in ("asfalto", "aparcamiento", "bateria", "rampa"):
                return True
        return False

    def sup_en(self, q):
        sup = "asfalto"
        for s in self.d.suelos:
            if s["sup"] not in ("cebra", "canalillo") and dentro(q, s["pol"]):
                sup = s["sup"]
        return sup

    def cebra(self, pol):
        xs = [p[0] for p in pol]; ys = [p[1] for p in pol]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        if (x1 - x0) >= (y1 - y0):                # franjas verticales a lo largo de una calle vertical
            y = y0 + 0.3
            while y < y1 - 0.2:
                self.m.camino(PATH + "raya.png", [(c(x0), c(y + 0.25)), (c(x1), c(y + 0.25))], ancho=round(0.5 * U), capa=200, suavidad=0)
                y += 1.0
        else:
            x = x0 + 0.3
            while x < x1 - 0.2:
                self.m.camino(PATH + "raya.png", [(c(x + 0.25), c(y0)), (c(x + 0.25), c(y1))], ancho=round(0.5 * U), capa=200, suavidad=0)
                x += 1.0

    def aparcamiento(self, pol, bateria=False):
        xs = [p[0] for p in pol]; ys = [p[1] for p in pol]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        if bateria:
            y = y0 + 1.0
            while y < y1:
                self.m.camino(PATH + "linea.png", [(c(x0 + 0.2), c(y)), (c(x1 - 0.2), c(y - (x1 - x0) * 0.55))], ancho=round(0.14 * U), capa=200, suavidad=0)
                y += 3.0
            return
        if (x1 - x0) >= (y1 - y0):
            self.m.camino(PATH + "linea.png", [(c(x0), c(y0 + 0.1)), (c(x1), c(y0 + 0.1))], ancho=round(0.14 * U), capa=200, suavidad=0)
            x = x0 + 2.5
            while x < x1:
                self.m.camino(PATH + "linea.png", [(c(x), c(y0 + 0.1)), (c(x), c(y0 + 0.6))], ancho=round(0.14 * U), capa=200, suavidad=0)
                x += 5.5

    # ---------- techos ----------
    def techos(self):
        d, m = self.d, self.m
        for e in d.edificios:
            pol = e["pol"]
            mz = next((z["pol"] for z in d.manzanas if dentro(centro(pol), z["pol"])), None)
            if mz and convexo(pol):
                recorte = clip_convexo(mz, pol)
                if recorte:
                    pol = recorte
            pol = clip_rect(pol, 0, 0, self.W, self.H) or []
            if len(pol) < 3:
                continue
            t = e["techo"]
            if t == "teja":
                self.teja(e, pol)
            elif t in ("azotea", "grava", "chapa", "torre", "hormigon"):
                self.plano(e, pol)
            self.manchas_techo(pol, t)

    def teja(self, e, pol):
        m = self.m
        xs = [p[0] for p in e["pol"]]; ys = [p[1] for p in e["pol"]]
        v = e.get("cumbrera") == "v"
        if v:
            mid = (min(xs) + max(xs)) / 2
            lit = clip_semiplano(pol, "x", mid, True); som = clip_semiplano(pol, "x", mid, False)
        else:
            mid = (min(ys) + max(ys)) / 2
            lit = clip_semiplano(pol, "y", mid, True); som = clip_semiplano(pol, "y", mid, False)
        tono = self.rng.choice(["ffffffff", "ffeee4de", "ffd4ccc8", "ffc4bcb8"])
        rot = 90 if v else 0
        if len(lit) >= 3:
            m.patron(self.cel(lit), PAT + "teja.png", capa=300, color=tono, rot=rot)
        if len(som) >= 3:
            m.patron(self.cel(som), PAT + "teja.png", capa=300, color="ff9a928e" if tono == "ffffffff" else "ff928a86", rot=rot + 180)
        a, b = ((mid, min(ys)), (mid, max(ys))) if v else ((min(xs), mid), (max(xs), mid))
        a = (min(max(a[0], 0), self.W), min(max(a[1], 0), self.H)); b = (min(max(b[0], 0), self.W), min(max(b[1], 0), self.H))
        m.camino(PATH + "cumbrera.png", [(c(a[0]), c(a[1])), (c(b[0]), c(b[1]))], ancho=round(0.55 * U), capa=400, suavidad=0)
        if e.get("alto"):
            pass
        for _ in range(1 if (max(xs) - min(xs)) * (max(ys) - min(ys)) < 120 else 2):
            q = self.punto_dentro(pol, 1.2)
            if q:
                self.pieza("chimenea", *q, rot=self.rng.choice([0, 90]), capa=400)

    def plano(self, e, pol):
        m = self.m
        t = e["techo"]
        tex, color = {"azotea": ("azotea", self.rng.choice(["ffffffff", "ffe6e2de", "ffd6d6d6"])),
                      "grava": ("grava", e.get("tono", "ffffffff")), "chapa": ("hormigon", "ff8c9098"),
                      "torre": ("hormigon", "ffb4c0cc"), "hormigon": ("hormigon", "ffbcbcbc")}[t]
        if t == "azotea" and self.rng.random() < 0.35:
            tex, color = "hormigon", self.rng.choice(["ffd8d8d8", "ffc8c6c2"])
        m.patron(self.cel(pol), PAT + tex + ".png", capa=300, color=color, rot=self.rng.choice([0, 90]))
        # pretil
        m.camino(PATH + "pretil.png", self.cel(pol) + [self.cel(pol)[0]], ancho=round(0.35 * U), capa=400, suavidad=0)
        if e.get("patio"):
            x0, y0, x1, y1 = e["patio"]
            r = clip_rect([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 0, 0, self.W, self.H)
            if r:
                m.patron(self.cel(r), PAT + "hormigon.png", capa=300, color="ff3a3a40")
                m.camino(PATH + "pretil.png", self.cel(r) + [self.cel(r)[0]], ancho=round(0.3 * U), capa=400, suavidad=0)
        if e.get("caseton"):
            self.pieza("caseton", *e["caseton"], rot=self.rng.choice([0, 90]), capa=400)
        det = e.get("detalles")
        A = area(pol)
        if t == "torre":
            for k in ("enfriadora", "enfriadora", "antena", "deposito-agua"):
                q = self.punto_dentro(pol, 2.5)
                if q:
                    self.pieza(k, *q, rot=self.rng.choice([0, 90, 30, 150]), capa=400)
            return
        n = int(A / 55)
        for i in range(n):
            q = self.punto_dentro(pol, 1.4)
            if not q:
                continue
            if det == "tendederos" and self.rng.random() < 0.45:
                self.pieza("tendedero", *q, rot=self.rng.choice([0, 90]) + self.rng.uniform(-4, 4), capa=400)
            else:
                k = self.rng.choice(["antena", "deposito-agua", "chimenea", "enfriadora" if det == "maquinas" else "deposito-agua",
                                     "conducto" if det == "maquinas" else "antena"])
                self.pieza(k, *q, rot=self.rng.choice([0, 90, 180, 270]), capa=400)

    def manchas_techo(self, pol, t):
        A = area(pol)
        for _ in range(max(1, int(A / 70))):
            q = self.punto_dentro(pol, 1.0)
            if q:
                self.calco("agua", *q, esc=self.rng.uniform(1.2, 2.2), capa=400)

    def punto_dentro(self, pol, margen):
        xs = [p[0] for p in pol]; ys = [p[1] for p in pol]
        for _ in range(40):
            q = (self.rng.uniform(min(xs), max(xs)), self.rng.uniform(min(ys), max(ys)))
            if all(dentro((q[0] + dx, q[1] + dy), pol) for dx in (-margen, 0, margen) for dy in (-margen, 0, margen)):
                if self.en_mapa(*q, -0.5):
                    return q
        return None

    # ---------- fachadas ----------
    def fachadas(self):
        d, m = self.d, self.m
        muro = P + "walls/muro-viejo.png"
        segs = d.segmentos_muro()
        tramos = []
        for a, b, tipo, v in segs:
            if tipo is None or tipo in ("persiana", "tapiada", "porton-cerrado"):
                tramos.append((a, b))
            if tipo == "vidrio" or tipo == "ventanal":
                m.muro([(c(a[0]), c(a[1])), (c(b[0]), c(b[1]))], P + "walls/vidrio.png", loop=False, sombra=False)
            elif tipo in ("reja", "porton"):
                m.camino(PATH + "reja.png", [(c(a[0]), c(a[1])), (c(b[0]), c(b[1]))], ancho=round(0.22 * U), capa=400, suavidad=0)
            elif tipo == "persiana":
                p, q = offset_lado(a, b, 0.0)
                m.camino(PATH + "persiana.png", [(c(a[0]), c(a[1])), (c(b[0]), c(b[1]))], ancho=round(0.18 * U), capa=400, suavidad=0)
            elif tipo == "tapiada":
                m.camino(PATH + "tapiado.png", [(c(a[0]), c(a[1])), (c(b[0]), c(b[1]))], ancho=round(0.42 * U), capa=400, suavidad=0)
            elif tipo == "puerta":
                m.camino(PATH + "umbral.png", [(c(a[0]), c(a[1])), (c(b[0]), c(b[1]))], ancho=round(0.35 * U), capa=200, suavidad=0)
        # encadenar los tramos de muro en polilíneas (menos nodos, esquinas limpias)
        for pts in encadenar_tramos(tramos):
            m.muro([(c(x), c(y)) for x, y in pts], muro, loop=False, sombra=True)
        for mb in d.muros_bajos:
            m.camino(PATH + "baranda.png", self.cel(mb["pts"]), ancho=round(0.2 * U), capa=400, suavidad=0)
        # torre: muro cortina
        for e in d.edificios:
            if e["techo"] == "torre":
                m.muro(self.cel(e["pol"]), P + "walls/vidrio.png", loop=True, sombra=True)
        # patios interiores del complejo (claustro, patio de carga): muro de DD para que se lean como hueco
        for s in d.suelos:
            if s.get("nombre") in ("claustro", "patio de carga"):
                pol = clip_rect(s["pol"], 0, 0, self.W, self.H)
                if pol:
                    m.muro(self.cel(pol), P + "walls/muro-convento.png" if s["nombre"] == "claustro" else muro, loop=True, sombra=True)

    # ---------- objetos, farolas, desgaste ----------
    def objetos(self):
        d = self.d
        for o in d.objetos:
            t = o["tipo"]
            if t == "corro-bancos":
                for ang in (20, 140, 260):
                    a = math.radians(ang)
                    self.pieza("banco-piedra", o["x"] + 4.0 * math.cos(a), o["y"] + 4.0 * math.sin(a), rot=ang + 90)
                continue
            if t.startswith("coche") or t == "furgoneta":
                self.calco("aceite", o["x"], o["y"], esc=0.8)
            self.pieza(t, o["x"], o["y"], rot=o["rot"], esc=o.get("esc", 1.0))
        for l in d.luces:
            if l.get("preset") == "neon":
                continue
            x, y = l["x"], l["y"]
            borde = self.borde_cercano((x, y))
            if "Paseo de Martiricos" in l["nombre"]:
                self.pieza("farola-alta", x, y, rot=180 if x > 8 else 0)
            elif borde and borde[0] < 0.8:
                _, (nx, ny) = borde
                self.pieza("farola-pared", x, y, rot=math.degrees(math.atan2(ny, nx)))
            else:
                self.pieza("farola-plaza", x, y)

    def borde_cercano(self, q):
        mejor = None
        for mz in self.d.manzanas:
            pol = mz["pol"]
            for a, b in zip(pol, pol[1:] + pol[:1]):
                L = math.dist(a, b)
                if L < 1e-6:
                    continue
                t = max(0, min(1, ((q[0] - a[0]) * (b[0] - a[0]) + (q[1] - a[1]) * (b[1] - a[1])) / L ** 2))
                pr = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
                dd = math.dist(q, pr)
                if mejor is None or dd < mejor[0]:
                    nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
                    if dentro((pr[0] + nx * 0.3, pr[1] + ny * 0.3), pol):
                        nx, ny = -nx, -ny
                    mejor = (dd, (nx, ny))
        return mejor

    def desgaste(self):
        """Charcos junto al cordón y en baches, mugre en las aceras, hojas: siempre sobre el suelo, nunca en techos."""
        d = self.d
        n = 0
        intentos = 0
        while n < 22 and intentos < 1500:
            intentos += 1
            q = (self.rng.uniform(0, self.W), self.rng.uniform(0, self.H))
            if any(dentro(q, mz["pol"]) for mz in d.manzanas):
                continue
            sup = self.sup_en(q)
            if sup in ("asfalto", "aparcamiento") and not any(self.sup_en((q[0] + dx, q[1] + dy)) not in ("asfalto", "aparcamiento", "cebra")
                                                              for dx, dy in ((0, 1.2), (0, -1.2), (1.2, 0), (-1.2, 0))):
                continue                      # en la calzada, solo junto al cordón
            if sup in ("asfalto", "aparcamiento", "empedrado", "losas", "plaza", "acera", "losas-claras"):
                self.calco("charco" if sup in ("asfalto", "aparcamiento", "empedrado") or self.rng.random() < 0.4 else "mugre",
                           *q, esc=self.rng.uniform(0.6, 1.1))
                n += 1

    def construir(self):
        self.suelo()
        self.techos()
        self.fachadas()
        self.objetos()
        self.desgaste()
        return self.m


def encadenar_tramos(tramos, tol=0.02):
    """Une tramos (a, b) que comparten extremos en polilíneas."""
    restantes = list(tramos)
    out = []
    eq = lambda p, q: abs(p[0] - q[0]) < tol and abs(p[1] - q[1]) < tol
    while restantes:
        a, b = restantes.pop()
        linea = [a, b]
        cambio = True
        while cambio:
            cambio = False
            for i, (p, q) in enumerate(restantes):
                if eq(p, linea[-1]):
                    linea.append(q); restantes.pop(i); cambio = True; break
                if eq(q, linea[-1]):
                    linea.append(p); restantes.pop(i); cambio = True; break
                if eq(q, linea[0]):
                    linea.insert(0, p); restantes.pop(i); cambio = True; break
                if eq(p, linea[0]):
                    linea.insert(0, q); restantes.pop(i); cambio = True; break
        out.append(linea)
    return out


def main(ids):
    os.makedirs(os.path.join(DD, "mapas-v2", "sectores"), exist_ok=True)
    os.makedirs(os.path.join(AQUI, "geo"), exist_ok=True)
    for sid in ids:
        d = cargar(sid)
        m = Vestidor(d).construir()
        ruta = m.guardar(os.path.join(DD, "mapas-v2", "sectores", sid + ".dungeondraft_map"))
        base = os.path.join(RAIZ, "content", "sectores", "geo", sid + ".json")
        geo = d.geo(json.load(open(base, encoding="utf-8")) if os.path.exists(base) else None)
        with open(os.path.join(AQUI, "geo", sid + ".json"), "w", encoding="utf-8") as f:
            json.dump(geo, f, ensure_ascii=False, indent=1)
        print(m.resumen(), "→", ruta)


if __name__ == "__main__":
    main(sys.argv[1:] or SECTORES)
