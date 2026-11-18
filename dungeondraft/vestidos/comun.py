"""
Vestido v2 de los interiores: un plano de dungeondraft/planos-v2/*.json → .dungeondraft_map.

La geometría (muros, vanos, vidrios) sale del plano exactamente como la deriva tools/planos.mjs, para que lo pintado
caiga sobre los muros de Foundry. Lo que agrega el vestido es lo que hacía ganar a los mapas de IA: pisos continuos y
limpios, desgaste puesto pieza por pieza siguiendo los recorridos de la historia, dotación que dice qué es cada sala
y volumen (sombra de muros, centros más claros vía postproceso).
"""
import json, math, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
RAIZ = os.path.dirname(DD)
sys.path.insert(0, os.path.expanduser("~/.claude/skills/dungeondraft/scripts"))
sys.path.insert(0, os.path.join(DD, "tools"))
import ddmap  # noqa: E402
from planos_a_dd import normalizar_vanos, segmentos_de_muro, encadenar  # noqa: E402

PK = "res://packs/DelVeloVigilia/"
P = PK + "textures/"
V2 = P + "objects/v2/"
PAT = P + "patterns/normal/v2/"
PIE = 1 / 5.0
RECORTES = json.load(open(os.path.join(DD, "pack", "recortes.json"), encoding="utf-8"))
PACK_DIR = os.path.join(DD, "pack", "DelVeloVigilia")


def c(v):
    return v * PIE


def cargar(pid):
    for f in os.listdir(os.path.join(DD, "planos-v2")):
        if f.endswith(".json"):
            for p in json.load(open(os.path.join(DD, "planos-v2", f), encoding="utf-8"))["planos"]:
                if p["id"] == pid:
                    return p
    raise SystemExit(f"no está {pid} en planos-v2")


def px_de(textura):
    """Tamaño en px de una textura del pack (res://packs/DelVeloVigilia/...)."""
    from struct import unpack
    ruta = os.path.join(PACK_DIR, textura.replace(PK, ""))
    with open(ruta, "rb") as f:
        cab = f.read(24)
    w, h = unpack(">II", cab[16:24])
    return w, h


def calcos(n, prefijo):
    return [f"{V2}calcos/p-{prefijo}-{i}.png" for i in range(n)]


CAL = {
    "rayones": calcos(6, "rayones"), "ruedas": calcos(4, "ruedas"), "agua": calcos(5, "mancha-agua"),
    "mugre": calcos(6, "mancha-mugre"), "aceite": calcos(4, "aceite"), "charco": calcos(4, "charco"),
    "grietas": [V2 + "calcos/calco-grietas.png"], "humedad": [V2 + "calcos/calco-humedad.png"],
    "pisadas": [V2 + "calcos/calco-mugre.png"], "neumatico": [V2 + "calcos/calco-neumatico.png"],
}


class Vestido:
    def __init__(self, pid, semilla=5):
        self.plano = cargar(pid)
        W, H = self.plano["ancho"] * PIE, self.plano["alto"] * PIE
        self.m = ddmap.Mapa(round(W), round(H), semilla=semilla)
        self.rng = random.Random(semilla)
        self.vanos = normalizar_vanos(self.plano)

    # ---- geometría ----
    def hab(self, nombre):
        return next(h for h in self.plano["habitaciones"] if h["nombre"] == nombre)

    def rect(self, h, margen=0.0):
        x0, y0 = c(h["x"]) + margen, c(h["y"]) + margen
        x1, y1 = c(h["x"] + h["w"]) - margen, c(h["y"] + h["h"]) - margen
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

    def celdas(self, h):
        """Casillas (enteras) cuyo centro cae dentro de la habitación."""
        out = []
        for x in range(self.m.W):
            for y in range(self.m.H):
                cx, cy = (x + 0.5) / PIE, (y + 0.5) / PIE
                if h["x"] <= cx <= h["x"] + h["w"] and h["y"] <= cy <= h["y"] + h["h"]:
                    out.append((x, y))
        return out

    def pisos(self, por_sala, rot=0):
        """por_sala: {nombre: (textura, color|None)}. Un patrón por habitación; misma textura y rot en salas
        abiertas entre sí = sin costura."""
        for h in self.plano["habitaciones"]:
            t = por_sala.get(h["nombre"])
            if not t:
                continue
            tex, color = t if isinstance(t, tuple) else (t, None)
            self.m.patron(self.rect(h), tex, color=color or "ffffffff", rot=rot)

    def muros(self, tex_muro, tex_vidrio=P + "walls/vidrio.png", sombra=True):
        segs = segmentos_de_muro(self.plano, self.vanos)
        for pts, loop in encadenar(segs):
            self.m.muro([(c(x), c(y)) for x, y in pts], tex_muro, loop=loop, sombra=sombra)
        for v in self.vanos:
            if v["tipo"] == "vidrio":
                a = (c(v["x"]), c(v["y"]))
                b = (c(v["x"] + v["w"]), c(v["y"])) if v["eje"] == "h" else (c(v["x"]), c(v["y"] + v["w"]))
                self.m.muro([a, b], tex_vidrio, loop=False, sombra=False)

    # ---- muebles ----
    def recorte(self, mu):
        """El recorte (de los mapas pintados) que mejor calza con el mueble: mismo tipo y huella parecida."""
        cands = [v for v in RECORTES.values() if v["tipo"] == mu["tipo"]]
        if not cands:
            return None
        def costo(v):
            mismo_plano = 0 if v["plano"] == self.plano["id"] else 1
            orient = 0 if (v["w"] >= v["h"]) == (mu["w"] >= mu["h"]) else 0.5
            largo = abs(max(v["w"], v["h"]) - max(mu["w"], mu["h"])) / max(mu["w"], mu["h"])
            ancho = abs(min(v["w"], v["h"]) - min(mu["w"], mu["h"])) / max(0.5, min(mu["w"], mu["h"]))
            return mismo_plano * 0.6 + orient + largo + ancho * 0.5
        return min(cands, key=costo)

    def objeto_huella(self, textura, x, y, w, h, capa=200, sombra=True, rot_extra=0, ajustar=True):
        """Ubica una textura del pack dentro de la huella (x, y, w, h en pies): la gira si su eje largo no coincide
        y la escala para que su lado largo mida lo de la huella."""
        tw, th = px_de(textura)
        largo_tex = max(tw, th) / 256.0   # casillas
        rot = 0
        if (tw >= th) != (w >= h):
            rot = 90
        esc = (c(max(w, h)) / largo_tex) if ajustar else 1.0
        return self.m.objeto(textura, c(x + w / 2), c(y + h / 2), rot=rot + rot_extra, escala=esc, capa=capa, sombra=sombra)

    def muebles(self, por_tipo=None, saltar=("lector", "cartel", "intercomunicador", "camara", "palanca")):
        """Muebles fijos del plano. por_tipo: {tipo: textura} para piezas nuevas; si no, el recorte que mejor calce."""
        por_tipo = por_tipo or {}
        from_plan = []
        for mu in self.plano.get("muebles", []):
            if mu.get("tile") or (mu["tipo"] in ("silla", "sofa", "mesa", "camilla", "tubos", "lampara", "carro", "palet")
                                  and not mu.get("fijo")):
                continue
            if mu["tipo"] in saltar:
                continue
            capa = 100 if mu["tipo"] in ("escalera", "trampilla", "nicho", "topes", "lapida") else 200
            tex = por_tipo.get(mu["tipo"])
            if callable(tex):
                tex = tex(mu)
            if tex:
                self.objeto_huella(tex, mu["x"], mu["y"], mu["w"], mu["h"], capa=capa, sombra=capa == 200)
                from_plan.append(mu)
                continue
            r = self.recorte(mu)
            if r is None:
                print(f"  sin pieza para {mu['tipo']} ({mu.get('etiqueta') or mu.get('desc') or ''})", file=sys.stderr)
                continue
            self.objeto_huella(PK + r["textura"], mu["x"], mu["y"], mu["w"], mu["h"], capa=capa, sombra=capa == 200)
            from_plan.append(mu)
        return from_plan

    def pieza(self, id_, x, y, rot=0.0, escala=1.0, carpeta="interior", capa=200, sombra=True, jitter=0.0):
        """Pieza v2 en (x, y) PIES, a su tamaño real (escala 1 = tamaño real)."""
        return self.m.objeto(f"{V2}{carpeta}/{id_}.png", c(x), c(y), rot=rot, escala=escala, capa=capa,
                             sombra=sombra, jitter=jitter)

    # ---- desgaste ----
    def calco(self, tipo, x, y, rot=None, escala=1.0):
        tex = self.rng.choice(CAL[tipo])
        rot = self.rng.uniform(0, 360) if rot is None else rot
        return self.m.objeto(tex, c(x), c(y), rot=rot, escala=escala, capa=100, sombra=False,
                             espejo=self.rng.random() < 0.5)

    def regar(self, tipo, sala, n, escala=(0.7, 1.2), margen=1.0):
        h = self.hab(sala) if isinstance(sala, str) else sala
        for _ in range(n):
            x = self.rng.uniform(h["x"] + margen, h["x"] + h["w"] - margen)
            y = self.rng.uniform(h["y"] + margen, h["y"] + h["h"] - margen)
            self.calco(tipo, x, y, escala=self.rng.uniform(*escala))

    def recorrido(self, tipo, puntos, cada=4.0, escala=(0.8, 1.1)):
        """Calcomanías a lo largo de un recorrido (pies), orientadas con él: huellas de rueda, rayones de paso."""
        for (x0, y0), (x1, y1) in zip(puntos, puntos[1:]):
            L = math.hypot(x1 - x0, y1 - y0)
            ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
            n = max(1, int(L / cada))
            for k in range(n):
                t = (k + 0.5) / n
                self.calco(tipo, x0 + (x1 - x0) * t + self.rng.uniform(-0.4, 0.4),
                           y0 + (y1 - y0) * t + self.rng.uniform(-0.4, 0.4),
                           rot=ang + 90 + self.rng.uniform(-12, 12), escala=self.rng.uniform(*escala))

    # ---- volumen ----
    def sombras(self, salas, escala=(0.45, 0.75)):
        cel = []
        for s in salas:
            cel += self.celdas(self.hab(s))
        if escala:
            self.m.sombra_ambiental(sorted(set(cel)), escala=escala)
        self.m.interior(sorted(set(cel)))

    def guardar(self, ruta):
        return self.m.guardar(ruta)
