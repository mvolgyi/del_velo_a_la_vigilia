"""Gaona · el convento desconsagrado (Acto 2 de día y de noche; Acto 3).

La misma manzana que somnia-carreteria, vista por el lado de Gaona: la calle peatonal angosta (4,5 m entre fachadas),
empedrada, con canalillo al medio y balcones que casi se tocan.

Lo que se juega:
- El portón del convento (entrada 1, capilla) con la cámara de la fundación sobre el dintel y el cartel de obra.
- La puerta de visitas de la portería (entrada 2), por donde Julián abre de día.
- La puerta tapiada de la planta vieja, con el mortero rascado abajo (la pista: algo pesado se arrastra por ahí).
- La ronda del ghoul cada media hora: portón → esquina → portón. Los zaguanes de enfrente son el escondite.
- Salida rápida hacia Carretería (abajo); Gaona sigue al norte y la calle Hinestrosa sale al este.
- Desde arriba: el claustro con los naranjos secos y el pozo, el tejado de la capilla y su espadaña.
"""
from diseno import Diseno, bloque, rect
from complejo import Complejo

F = 0.3048


def diseno():
    d = Diseno("convento-gaona", titulo="Gaona · el convento desconsagrado")
    cx = Complejo(d, ox=44 - 133 * F, oy=50 - 55 * F)
    xG, yC = cx.x_gaona, cx.y_carreteria          # 44.0 y 50.0
    xG2 = xG + 4.5
    yH0, yH1 = 12.0, 15.5                          # calle Hinestrosa

    # ---------- suelo ----------
    d.suelo("empedrado", rect(xG, 0, xG2, yC), nombre="Calle Gaona")
    d.suelo("canalillo", rect(xG + 2.05, 0, xG + 2.45, yC))
    d.suelo("empedrado", rect(xG2, yH0, 80, yH1), nombre="Hinestrosa")
    d.suelo("acera", rect(0, yC, 80, 60))
    d.suelo("asfalto", rect(0, yC + 2.8, 80, 60), nombre="Calle Carretería")
    d.suelo("aparcamiento", rect(0, 57.2, 80, 60))

    # ---------- manzanas ----------
    d.manzana(bloque(0, 0, xG, yC, e=[(4.5, 6.0, 1.2), (11.5, 13.0, 1.2)]), "manzana del convento")
    d.manzana(bloque(xG2, 0, 80, yH0, o=[(3.5, 5.0, 1.2), (8.0, 9.5, 1.0)]), "manzana noreste")
    d.manzana(bloque(xG2, yH1, 80, yC, o=[(19, 20.5, 1.2), (27, 28.5, 1.2), (37.5, 39, 1.2), (44, 45.5, 1.2)],
                     s=[(56, 57.6, 1.2)]), "manzana este")

    # ---------- techos ----------
    cx.techos()
    d.edificio("vec-n1", rect(0, 0, 14, 18.0), "azotea", patio=(5, 7, 8, 10), detalles="tendederos")
    d.edificio("vec-n2", rect(14, 0, 30, 18.0), "teja", cumbrera="v")
    d.edificio("vec-n3", rect(30, 0, xG, 18.0), "teja", cumbrera="h")
    d.edificio("vec-o1", rect(0, 18.0, 12, 34.76), "teja", cumbrera="v")
    d.edificio("vec-o2", rect(12, 18.0, 22.66, 34.76), "azotea", detalles="tendederos")
    d.edificio("vec-o3", rect(0, 34.76, 4.98, yC), "azotea")
    d.edificio("e-n1", rect(xG2, 0, 62, yH0), "teja", cumbrera="h")
    d.edificio("e-n2", rect(62, 0, 80, yH0), "azotea", detalles="tendederos")
    for i, (a, b) in enumerate(((yH1, 23), (23, 31), (31, 41), (41, yC))):
        d.edificio(f"e{i}", rect(xG2, a, 61, b), "teja" if i % 2 == 0 else "azotea", cumbrera="h",
                   detalles="tendederos" if i % 2 else None)
    d.edificio("e-fondo1", rect(61, yH1, 80, 33), "azotea", patio=(68, 22, 71, 25), detalles="maquinas")
    d.edificio("e-fondo2", rect(61, 33, 80, yC), "teja", cumbrera="v")

    cx.fachada_gaona(entradas=True)
    cx.fachada_carreteria(entradas=False)
    cx.claustro(); cx.azotea_nueva()

    # ---------- calle ----------
    for y in (2.0, 7.5, 13.5):                              # balcones del lado oeste (vecinos al norte del convento)
        d.obj("balcon", xG + 0.35, y, rot=90)
    for y in (2.5, 7.0, 10.5, 17.5, 22.5, 26.0, 30.5, 34.0, 41.5, 47.5):   # lado este, enfrente del convento
        d.obj("balcon", xG2 - 0.35, y, rot=270)
    d.obj("cartel-obra", xG + 0.25, 28.8, rot=90, nombre="cartel de obra descolorido")
    for y in (19.75, 27.75, 38.25, 44.75):
        d.obj("maceta", xG2 - 1.4, y - 0.7)
    d.obj("maceta", xG + 0.4, 6.4)
    d.obj("hojas-secas", xG + 1.5, 26.0, esc=0.8)
    d.obj("hojas-secas", xG + 2.8, 33.5, esc=0.7)
    for x in (xG + 0.6, xG + 1.7, xG + 2.8, xG + 3.9):
        d.obj("bolardo", x, yC - 0.3)
    d.obj("cuba-escombros", 30.0, yC + 4.9, rot=90, nombre="cuba de la obra")
    for x, k in ((6.0, "coche-a"), (12.0, "coche-b"), (64.0, "coche-c"), (70.0, "furgoneta"), (76.0, "coche-a")):
        d.obj(k, x, 58.6, rot=90)
    d.obj("alcantarilla", 20.0, 55.0)

    # ---------- luces ----------
    d.luz(xG + 0.3, 8.0, "Farola de Gaona (norte)")
    d.luz(xG2 - 0.3, 20.0, "Farola de Gaona (frente al convento)")
    d.luz(xG + 0.3, 31.0, "Farol del portón del convento", dim=6, bright=1.5)
    d.luz(xG2 - 0.3, 42.0, "Farola de Gaona (sur)")
    d.luz(66.0, yH0 + 0.3, "Farola de Hinestrosa")
    d.luz(30.0, yC + 0.3, "Farola de Carretería")
    d.luz(60.0, yC + 0.3, "Farola de Carretería")

    d.hueco(52.0, 55.0, 90)                 # el coche de los matones, en la esquina
    d.llegada = (70.0, 55.0)
    d.puntos.append({"poi": "convento-desconsagrado", "x": xG, "y": 25.6})

    # ---------- esquema ----------
    d.rotulo(31, 26.7, "claustro")
    d.rotulo(41.7, 22, "capilla", 0.7)
    d.rotulo(33, 13, "convento (crujía norte)", 0.7)
    d.rotulo(35, 43, "PLANTA VIEJA\n(hospital)")
    d.rotulo(15, 43, "PLANTA NUEVA")
    d.rotulo(xG + 2.2, 10.5, "Gaona", 0.9)
    d.rotulo(70, 13.75, "Hinestrosa", 0.7)
    d.rotulo(40, 55, "Calle Carretería", 1.1)
    d.recorrido([(xG + 1.2, 25.5), (xG + 1.2, 49), (xG + 3.3, 49), (xG + 3.3, 25.5)], "Ronda del ghoul cada media hora", "#7b1fa2")
    d.notas += [
        "1. Portón del convento (entrada 1): madera con clavos, cámara de la fundación sobre el dintel, cartel de obra al lado.",
        "2. Puerta de visitas de la portería (entrada 2): de día, Julián.",
        "3. Puerta tapiada de la planta vieja: ladrillo más nuevo, mortero rascado abajo.",
        "4. Zaguanes en entrante a los dos lados: escondite de la ronda.",
        "5. Balcones de forja con macetas que casi se tocan; canalillo al medio del empedrado.",
        "6. Esquina con Carretería: bolardos, cuba de la obra, el coche de los matones (token).",
    ]
    return d
