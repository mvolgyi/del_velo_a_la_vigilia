"""
Sectores v2: la calle COMPUESTA desde la historia, no OSM calcado.

Cada sector es un módulo con `diseno() -> Diseno`, todo en METROS del sector (origen arriba a la izquierda, x al este,
y al sur, 80 × 60 m). OpenStreetMap queda como referencia de dónde van las calles; las manzanas, los edificios y lo que
hay en la vereda se dibujan para que se juegue lo que cuenta el texto de content/sectores/<id>.md.

Del mismo diseño salen tres cosas, para que lo que se ve y lo que bloquea sean lo mismo:
  - el esquema de revisión (esquema.py, PNG con rótulos),
  - el mapa de Dungeondraft (vestir.py),
  - la geometría de Foundry (geo JSON con muros, puertas, luces, regiones y huecos de aparcamiento; mismo formato que
    content/sectores/geo/<id>.json, que lee construir-contenido sin cambios).

Sin dependencias fuera de la biblioteca estándar (lo importa el python3 del sistema y el de ComfyUI).
"""
import json, math, os

AQUI = os.path.dirname(os.path.abspath(__file__))
DD = os.path.dirname(AQUI)
RAIZ = os.path.dirname(DD)
PIE = 0.3048
PXM = 50


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def bloque(x0, y0, x1, y1, n=(), s=(), o=(), e=()):
    """Rectángulo de manzana con entrantes (zaguanes, portales) hacia adentro. Cada lado recibe [(desde, hasta, prof)]
    a lo largo del lado (x para n/s, y para o/e)."""
    pts = [(x0, y0)]
    for a, b, p in sorted(n):
        pts += [(a, y0), (a, y0 + p), (b, y0 + p), (b, y0)]
    pts.append((x1, y0))
    for a, b, p in sorted(e):
        pts += [(x1, a), (x1 - p, a), (x1 - p, b), (x1, b)]
    pts.append((x1, y1))
    for a, b, p in sorted(s, reverse=True):
        pts += [(b, y1), (b, y1 - p), (a, y1 - p), (a, y1)]
    pts.append((x0, y1))
    for a, b, p in sorted(o, reverse=True):
        pts += [(x0, b), (x0 + p, b), (x0 + p, a), (x0, a)]
    return pts


def area(pol):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pol, pol[1:] + pol[:1]))) / 2


def centro(pol):
    xs = [p[0] for p in pol]; ys = [p[1] for p in pol]
    return (sum(xs) / len(xs), sum(ys) / len(ys))


def plano_v2(pid):
    for f in os.listdir(os.path.join(DD, "planos-v2")):
        if f.endswith(".json"):
            for p in json.load(open(os.path.join(DD, "planos-v2", f), encoding="utf-8"))["planos"]:
                if p["id"] == pid:
                    return p
    raise KeyError(pid)


class Diseno:
    """Lo que compone un sector. Todas las coordenadas en metros."""

    def __init__(self, id_, ancho=80, alto=60, titulo=""):
        self.id, self.W, self.H, self.titulo = id_, ancho, alto, titulo
        self.suelos = []        # {sup, pol, nombre?}  (en orden: lo último tapa)
        self.manzanas = []      # {pol, muro_bordes: bool}  contorno = muro de Foundry (menos lo que toca el borde)
        self.edificios = []     # {id, pol, techo, nombre?, cumbrera?, tono?}
        self.vanos = []         # {tipo, a, b, entrada?, nombre?}  sobre el contorno de una manzana
        self.objetos = []       # {tipo, x, y, rot, esc}
        self.luces = []         # {x, y, preset, nombre, dim?, bright?, color?}
        self.camaras = []       # {x, y, rot, nombre}
        self.aparcamientos = [] # {x, y, rot}  huecos para los tokens de vehículos (rot: grados, 0 = morro al norte)
        self.muros_bajos = []   # {pts, nombre}  bloquean el paso pero no la vista (barandas, desniveles)
        self.rotulos = []       # {x, y, texto, tam?}  solo esquema
        self.recorridos = []    # {pts, color, texto}  solo esquema
        self.notas = []         # texto para la hoja (pistas numeradas)
        self.entradas = []      # {n, nombre, destino, sala, a, b, poi}
        self.llegada = None     # (x, y)
        self.puntos = []        # {poi, x, y}

    # ---- construcción ----
    def suelo(self, sup, pol, nombre=None):
        self.suelos.append({"sup": sup, "pol": pol, "nombre": nombre})

    def manzana(self, pol, nombre=None):
        self.manzanas.append({"pol": pol, "nombre": nombre})

    def edificio(self, id_, pol, techo, nombre=None, **kw):
        self.edificios.append({"id": id_, "pol": pol, "techo": techo, "nombre": nombre, **kw})

    def vano(self, tipo, a, b, **kw):
        self.vanos.append({"tipo": tipo, "a": a, "b": b, **kw})

    def obj(self, tipo, x, y, rot=0.0, esc=1.0, **kw):
        self.objetos.append({"tipo": tipo, "x": x, "y": y, "rot": rot, "esc": esc, **kw})

    def luz(self, x, y, nombre, preset="farola", **kw):
        self.luces.append({"x": x, "y": y, "preset": preset, "nombre": nombre, **kw})

    def camara(self, x, y, rot, nombre="Cámara"):
        self.camaras.append({"x": x, "y": y, "rot": rot, "nombre": nombre})

    def hueco(self, x, y, rot):
        self.aparcamientos.append({"x": x, "y": y, "rot": rot})

    def rotulo(self, x, y, texto, tam=1.0):
        self.rotulos.append({"x": x, "y": y, "texto": texto, "tam": tam})

    def recorrido(self, pts, texto, color="#c0392b"):
        self.recorridos.append({"pts": pts, "texto": texto, "color": color})

    def entrada(self, n, nombre, destino, sala, a, b, poi, region_interior, region_salida, sonido="metal"):
        self.entradas.append({"n": n, "nombre": nombre, "destino": destino, "sala": sala, "a": a, "b": b, "poi": poi,
                              "regionInterior": region_interior, "regionSalida": region_salida, "doorSound": sonido})
        self.vano("puerta", a, b, entrada=n, nombre=nombre)

    # ---- geometría de Foundry ----
    def _en_borde(self, a, b, tol=0.05):
        for k, lim in ((0, 0), (0, self.W), (1, 0), (1, self.H)):
            if abs(a[k] - lim) < tol and abs(b[k] - lim) < tol:
                return True
        return False

    def segmentos_muro(self):
        """Contornos de manzana partidos por los vanos. Devuelve [(a, b, tipo)] con tipo None (muro) o el del vano."""
        out = []
        for mz in self.manzanas:
            pol = mz["pol"]
            for a, b in zip(pol, pol[1:] + pol[:1]):
                if self._en_borde(a, b):
                    continue
                L = math.dist(a, b)
                if L < 1e-6:
                    continue
                ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
                cortes = []
                for v in self.vanos:
                    ta = ((v["a"][0] - a[0]) * ux + (v["a"][1] - a[1]) * uy)
                    tb = ((v["b"][0] - a[0]) * ux + (v["b"][1] - a[1]) * uy)
                    da = abs((v["a"][0] - a[0]) * uy - (v["a"][1] - a[1]) * ux)
                    db = abs((v["b"][0] - a[0]) * uy - (v["b"][1] - a[1]) * ux)
                    if da < 0.15 and db < 0.15 and -0.05 <= min(ta, tb) and max(ta, tb) <= L + 0.05:
                        cortes.append((min(ta, tb), max(ta, tb), v))
                cortes.sort(key=lambda c: c[0])
                t = 0.0
                P = lambda s: (a[0] + ux * s, a[1] + uy * s)
                for t0, t1, v in cortes:
                    if t0 > t + 1e-3:
                        out.append((P(t), P(t0), None, None))
                    out.append((P(t0), P(t1), v["tipo"], v))
                    t = t1
                if t < L - 1e-3:
                    out.append((P(t), b, None, None))
        return out

    def geo(self, base=None):
        """Geometría para construir-contenido (px, 50 px/m). `base`: el geo viejo del sector (bbox, enMalaga, uuids)."""
        px = lambda v: round(v * PXM)
        muros = []
        for a, b, tipo, v in self.segmentos_muro():
            c = [px(a[0]), px(a[1]), px(b[0]), px(b[1])]
            if tipo in (None, "tapiada", "persiana", "ventanal", "zaguan", "porton-cerrado"):
                muros.append({"c": c, "door": 0, "ds": 0, "move": 20, "sight": 20, "light": 20, "sound": 20})
            elif tipo == "puerta":
                muros.append({"c": c, "door": 1, "ds": 0, "move": 20, "sight": 20, "light": 20, "sound": 20,
                              "doorSound": (v or {}).get("doorSound", "metal") if (v or {}).get("entrada") else "wood"})
            elif tipo == "porton":
                muros.append({"c": c, "door": 1, "ds": 0, "move": 20, "sight": 0, "light": 0, "sound": 10, "doorSound": "metal"})
            elif tipo in ("reja", "vidrio"):
                muros.append({"c": c, "door": 0, "ds": 0, "move": 20, "sight": 0, "light": 0, "sound": 0})
        for mb in self.muros_bajos:
            for a, b in zip(mb["pts"], mb["pts"][1:]):
                muros.append({"c": [px(a[0]), px(a[1]), px(b[0]), px(b[1])], "door": 0, "ds": 0, "move": 20, "sight": 0,
                              "light": 0, "sound": 0})
        base = base or {}
        reg_base = {r["id"]: r for r in base.get("regiones", [])}
        W, H = px(self.W), px(self.H)
        regiones = []
        for rid, nombre, r in (("borde-n", "Volver a la ciudad (norte)", (0, 0, W, 150)),
                               ("borde-s", "Volver a la ciudad (sur)", (0, H - 150, W, 150)),
                               ("borde-o", "Volver a la ciudad (oeste)", (0, 150, 150, H - 300)),
                               ("borde-e", "Volver a la ciudad (este)", (W - 150, 150, 150, H - 300))):
            regiones.append({"id": rid, "nombre": nombre, "x": r[0], "y": r[1], "w": r[2], "h": r[3],
                             "destino": {"escena": "malaga", "region": self.id}, **({"uuid": reg_base[rid]["uuid"]} if rid in reg_base else {})})
        if self.llegada:
            regiones.append({"id": "llegada", "nombre": "Llegada desde la ciudad", "x": px(self.llegada[0]) - 75,
                             "y": px(self.llegada[1]) - 75, "w": 150, "h": 150, "destino": None})
        puertas = []
        for e in self.entradas:
            a, b = e["a"], e["b"]
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            L = math.dist(a, b)
            nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L     # normal; se elige la que apunta afuera de las manzanas
            if self._dentro_manzana((mx + nx * 0.6, my + ny * 0.6)):
                nx, ny = -nx, -ny
            cx, cy = mx + nx * 1.3, my + ny * 1.3
            regiones.append({"id": f"entrada-{e['n']}", "nombre": f"{e['nombre']} → {e['destino']}", "x": px(cx) - 50,
                             "y": px(cy) - 50, "w": 100, "h": 100,
                             "destino": {"escena": e["destino"], "region": e["regionInterior"]}})
            puertas.append({"entrada": e["n"], "poi": e["poi"], "nombre": e["nombre"],
                            "c": [px(a[0]), px(a[1]), px(b[0]), px(b[1])], "destino": e["destino"], "sala": e["sala"],
                            "regionInterior": e["regionInterior"], "regionSalida": e["regionSalida"], "doorSound": e["doorSound"]})
        luces = [{"x": px(l["x"]), "y": px(l["y"]), **{k: v for k, v in l.items() if k not in ("x", "y")}} for l in self.luces]
        out = {
            "_comentario": "Generado por dungeondraft/sectores-v2 (composición sobre OpenStreetMap, © OpenStreetMap contributors, ODbL). No editar a mano.",
            "id": self.id, "nombre": base.get("nombre", self.titulo), "ancho": W, "alto": H, "pxPorMetro": PXM,
            "centro": base.get("centro"), "bbox": base.get("bbox"), "enMalaga": base.get("enMalaga"),
            "edificios": len(self.edificios), "muros": muros, "puertas": puertas, "luces": luces, "regiones": regiones,
            "aparcamientos": [{"x": px(a["x"]), "y": px(a["y"]), "rotacion": a["rot"]} for a in self.aparcamientos],
            "puntos": [{"poi": p["poi"], "x": px(p["x"]), "y": px(p["y"]), "edificio": None, "aproximado": False,
                        "puerta": True} for p in self.puntos],
            "avisos": [],
        }
        return out

    def _dentro_manzana(self, q):
        return any(dentro(q, mz["pol"]) for mz in self.manzanas)


def dentro(q, pol):
    x, y = q
    ins = False
    for (x0, y0), (x1, y1) in zip(pol, pol[1:] + pol[:1]):
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0:
            ins = not ins
    return ins


def cargar(sid):
    import importlib.util
    ruta = os.path.join(AQUI, sid.replace("-", "_") + ".py")
    spec = importlib.util.spec_from_file_location(sid.replace("-", "_"), ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.diseno()


SECTORES = ["somnia-carreteria", "convento-gaona", "martiricos-laboratorio", "huelin-plaza"]
