"""Martiricos · el laboratorio satélite (Acto 2, la infiltración).

Paseo de Martiricos, orilla oeste del Guadalmedina (~36.7308, −4.4267). De oeste a este: la avenida con aparcamiento en
batería | la plaza de losas claras | la torre de cristal en Y | césped y setos | el paseo del río | el cauce casi seco.

Lo que se juega:
- Vestíbulo (entrada 1) en la punta suroeste de la Y, bajo la marquesina, mirando a la plaza: Rafa y los tornos.
- La rampa del garaje, iluminada como un quirófano, con barrera y cámara: el matón espera abajo con la radio.
- La puerta de emergencia (entrada 2) en la punta sureste, sin cámara, a un sendero que cruza el césped al paseo del río.
- Esperar a cubierto: los coches en batería de la avenida, los setos, la barandilla del cauce.
- La rampa de servicio que baja al cauce: una salida que nadie mira (y una persecución por el lecho seco).
"""
import math
from diseno import Diseno, rect


def y_torre(cx, cy, L=15.0, w=9.5):
    """Contorno de la torre en Y: brazos de largo L desde el centro y ancho w, a 90° (norte), 210° y 330°."""
    dirs = [(0.0, -1.0), (math.cos(math.radians(30)), math.sin(math.radians(30))),
            (-math.cos(math.radians(30)), math.sin(math.radians(30)))]
    pts = []
    for i, (ux, uy) in enumerate(dirs):
        px, py = -uy, ux                       # perpendicular (a la derecha, en pantalla)
        nx, ny = dirs[(i + 1) % 3]
        bx, by = ux + nx, uy + ny              # bisectriz con el brazo siguiente
        bl = math.hypot(bx, by)
        r = (w / 2) / math.sin(math.radians(60))
        pts += [(cx + ux * L - px * w / 2, cy + uy * L - py * w / 2), (cx + ux * L + px * w / 2, cy + uy * L + py * w / 2),
                (cx + bx / bl * r, cy + by / bl * r)]
    return pts, dirs


def diseno():
    d = Diseno("martiricos-laboratorio", titulo="Martiricos · el laboratorio satélite")
    CX, CY, L, W = 50.0, 27.0, 15.0, 9.5

    # ---------- suelo ----------
    d.suelo("acera", rect(0, 0, 3, 60))
    d.suelo("asfalto", rect(3, 0, 15.5, 60), nombre="Paseo de Martiricos")
    d.suelo("bateria", rect(10, 0, 15.5, 60))
    d.suelo("acera", rect(15.5, 0, 19, 60))
    d.suelo("losas-claras", rect(19, 0, 62, 60), nombre="plaza de la torre")
    d.suelo("cesped", rect(62, 0, 66, 60))
    d.suelo("tierra", rect(66, 0, 71, 60), nombre="paseo del río")
    d.suelo("hormigon", rect(71, 0, 72, 60))
    d.suelo("cauce", rect(72, 0, 80, 60), nombre="Guadalmedina (casi seco)")
    d.suelo("agua", [(76.5, 0), (77.6, 0), (77.0, 12), (78.2, 25), (77.2, 38), (77.9, 50), (77.3, 60), (76.2, 60),
                     (76.8, 50), (76.1, 38), (77.0, 25), (75.9, 12)])
    d.suelo("hormigon", rect(72, 2, 74.5, 14.5), nombre="rampa de servicio al cauce")
    # entrada vehicular y rampa del garaje
    d.suelo("asfalto", rect(15.5, 48.5, 30, 55))
    d.suelo("rampa", rect(30, 48.5, 47, 55), nombre="rampa del garaje")
    d.suelo("losas-claras", rect(64.5, 34.5, 66, 37.0))       # sendero de la puerta de emergencia al paseo
    d.suelo("cebra", rect(15.5, 48.5, 19, 55))

    # ---------- torre y vecinos ----------
    torre, dirs = y_torre(CX, CY, L, W)
    d.manzana(torre, "torre")
    d.edificio("torre", torre, "torre", nombre="torre de oficinas (cristal)")
    vecino = rect(30, 0, 58, 4.5)
    d.manzana(vecino, "edificio vecino")
    d.edificio("vecino", vecino, "azotea", detalles="maquinas")
    # rampa: muros bajos a los costados y portón del garaje al fondo (lleva al sótano; sin escena propia)
    d.muros_bajos.append({"pts": [(30, 48.5), (47, 48.5)], "nombre": "pretil de la rampa"})
    d.muros_bajos.append({"pts": [(30, 55), (47, 55)], "nombre": "pretil de la rampa"})
    garaje = rect(47, 48.5, 52, 55)
    d.manzana(garaje, "boca del garaje")
    d.edificio("garaje", garaje, "hormigon")
    d.vano("porton", (47, 48.5 + 0.5), (47, 55 - 0.5), nombre="persiana del garaje")
    # barandilla del cauce con el hueco de la rampa de servicio; pretil de la rampa
    d.muros_bajos.append({"pts": [(71.2, 0), (71.2, 12.3)], "nombre": "barandilla del cauce"})
    d.muros_bajos.append({"pts": [(71.2, 14.7), (71.2, 60)], "nombre": "barandilla del cauce"})
    d.muros_bajos.append({"pts": [(74.5, 2), (74.5, 14.5)], "nombre": "pretil de la rampa de servicio"})

    # entradas: vestíbulo en la punta SO (brazo 3), emergencia en la punta SE (brazo 2)
    def punta(i, ancho):
        ux, uy = dirs[i]
        px, py = -uy, ux
        mx, my = CX + ux * L, CY + uy * L
        return (mx - px * ancho / 2, my - py * ancho / 2), (mx + px * ancho / 2, my + py * ancho / 2)
    a, b = punta(2, 3.0)
    d.entrada(1, "Vestíbulo de la torre", "laboratorio-satelite", "Vestíbulo", a, b, "laboratorio-salas",
              "desde-martiricos-laboratorio", "salida-martiricos-laboratorio", sonido="slidingGlass")
    a2, b2 = punta(1, 1.6)
    d.entrada(2, "Puerta de emergencia (al río)", "laboratorio-satelite", "Escalera de emergencia (planta baja)", a2, b2,
              "laboratorio-salas", "desde-martiricos-laboratorio-2", "salida-martiricos-laboratorio-2")

    # ---------- objetos ----------
    ux, uy = dirs[2]
    d.obj("marquesina", CX + ux * (L + 1.6), CY + uy * (L + 1.6), rot=math.degrees(math.atan2(uy, ux)) + 90)
    d.obj("barrera", 30.5, 51.75, rot=0)
    d.obj("cabina", 28.0, 47.2)
    for x, y in ((24, 9), (24, 21), (36, 12), (41, 42)):
        d.obj("jardinera", x, y, rot=0)
    for x, y in ((27, 9), (27, 21), (39, 12), (22, 31)):
        d.obj("banco-piedra", x, y, rot=90)
    for y in (4, 12, 20, 28, 44, 52):
        d.obj("seto", 63.2, y, rot=90)
    for y in (3, 11, 19, 27, 41, 49, 57):
        d.obj("arbol-ribera", 65.0, y + 1.5)
    for y in (6, 18, 30, 42, 54):
        d.obj("arbol-alcorque", 1.5, y)
    for i, y in enumerate(range(2, 48, 3)):
        if i in (4, 5, 9, 12):
            continue
        d.obj(["coche-a", "coche-b", "coche-c", "furgoneta"][i % 4], 12.8, y + 1.4, rot=60 + 90)
    for x, y in ((74.5, 22), (78.8, 31), (75.2, 44), (79.0, 9), (74.8, 55)):
        d.obj("canas", x, y)
    d.obj("carro-super", 75.6, 33.0, rot=40)
    d.obj("neumatico", 78.6, 47.0)
    d.obj("ramas", 74.0, 28.0, rot=70)
    d.obj("banco-madera", 68.5, 20.0, rot=90)
    d.obj("banco-madera", 68.5, 48.0, rot=90)
    d.obj("papelera-calle", 68.8, 24.0)

    # ---------- luces ----------
    for y in (5, 25, 45):
        d.luz(16.8, y, "Farola del Paseo de Martiricos")
    for y in (15, 35, 55):
        d.luz(1.5, y, "Farola del Paseo de Martiricos")
    d.luz(26.0, 16.0, "Farola de la plaza")
    d.luz(26.0, 38.0, "Farola de la plaza")
    d.luz(57.0, 50.0, "Farola de la plaza")
    for x in (34.0, 40.0, 46.0):
        d.luz(x, 51.75, "Foco de la rampa del garaje", preset="neon", color="#eaf4ff", dim=7, bright=4, alpha=0.5)
    d.luz(CX + ux * (L + 1.6), CY + uy * (L + 1.6), "Marquesina del vestíbulo", preset="neon", color="#dff0ff", dim=8, bright=3)
    d.luz(68.5, 9.0, "Farola del paseo del río", dim=9, bright=2)
    d.luz(68.5, 40.0, "Farola del paseo del río (parpadea)", dim=9, bright=2)
    d.camara(a[0] + 0.5, a[1] - 0.5, 225, "Cámara · vestíbulo")
    d.camara(30.5, 48.9, 180, "Cámara · rampa del garaje")

    d.hueco(12.8, 15.4, 150)
    d.hueco(12.8, 18.4, 150)
    d.llegada = (9.0, 30.0)
    d.puntos.append({"poi": "laboratorio-salas", "x": (a[0] + b[0]) / 2, "y": (a[1] + b[1]) / 2})

    # ---------- esquema ----------
    d.rotulo(CX, CY - 2, "TORRE\n(cristal, en Y)")
    d.rotulo(9, 57, "Paseo de\nMartiricos", 0.8)
    d.rotulo(30, 30, "plaza", 0.9)
    d.rotulo(38.5, 51.75, "rampa del garaje", 0.7)
    d.rotulo(68.5, 30, "paseo\ndel río", 0.7)
    d.rotulo(77, 18, "cauce\nseco", 0.7)
    d.rotulo(73.2, 8, "rampa", 0.55)
    d.recorrido([(a2[0] + 0.5, a2[1] + 0.8), (65.2, 35.7), (68.5, 35.7), (68.5, 13.5), (73.2, 13.5), (73.2, 3)],
                "Puerta del río → paseo → rampa al cauce (sin cámaras)", "#1e7d32")
    d.notas += [
        "1. Vestíbulo (entrada 1) bajo la marquesina: tornos, Rafa con los crucigramas. Cámara sobre la puerta.",
        "2. Rampa del garaje con barrera y cabina: tres focos blancos, cámara. Abajo espera el matón.",
        "3. Puerta de emergencia (entrada 2), sin cámara: sendero por el césped al paseo del río.",
        "4. Aparcamiento en batería: cobertura para esperar el auto negro.",
        "5. Barandilla del cauce y rampa de servicio al lecho casi seco (cañas, un carro, un neumático).",
    ]
    return d
