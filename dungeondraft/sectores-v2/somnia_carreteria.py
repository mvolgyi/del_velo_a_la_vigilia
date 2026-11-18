"""Carretería · la fachada de Somnia (Acto 1, la huida; Interludio y Acto 2, vigilar).

Esquina real de Carretería con Gaona (~36.7244, −4.4207). Carretería se endereza (en OSM corre a ~20°) para que la
fachada coincida con los planos v2, que tienen el norte arriba.

Lo que se juega:
- La meta de la huida del Acto 1: el hall de vidrio y el portón del patio de carga, la calle a dos metros.
- Vigilar sin ser vistos: los portales de enfrente (entrantes en la fachada sur), el quiosco de Loli, la plazuela.
- Las cámaras: esquina oeste, sobre el portón, esquina Gaona. Ángulo muerto: detrás del contenedor del patio.
- Los sedanes aparcados enfrente (tokens), la ambulancia sin luces que recula hasta el portón (token oculto).
- Salidas de persecución: Carretería este y oeste, Gaona (peatonal, al norte), Puerta de Buenaventura (al sur).
- Desde arriba se ve el claustro del convento: el mismo complejo que el sector de Gaona.
"""
from diseno import Diseno, bloque, rect
from complejo import Complejo

F = 0.3048


def diseno():
    d = Diseno("somnia-carreteria", titulo="Carretería · la fachada de Somnia")
    cx = Complejo(d, ox=4.5, oy=30 - 55 * F)
    yN, xG = cx.y_carreteria, cx.x_gaona          # 30.0 y 45.04
    yS = 42.5                                     # fachada sur de Carretería
    xG2 = xG + 4.5                                # fachada este de Gaona

    # ---------- suelo ----------
    d.suelo("acera", rect(0, yN, 80, yS), nombre=None)
    d.suelo("asfalto", rect(0, yN + 2.8, 80, yS - 3.0), nombre="Calle Carretería")
    d.suelo("aparcamiento", rect(0, yS - 5.5, 80, yS - 3.0))
    d.suelo("empedrado", rect(xG, 0, xG2, yN), nombre="Gaona")
    d.suelo("losas", [(43, yS), (60, yS), (60, 48), (54.5, 48), (54.5, 60), (49, 60), (49, 48), (43, 48)], nombre="plazuela")
    d.suelo("cebra", rect(xG + 0.6, yN + 2.8, xG2 - 0.6, yS - 3.0))

    # ---------- manzanas (sus contornos son los muros de Foundry) ----------
    d.manzana(rect(0, 0, xG, yN), "manzana Somnia–convento")
    d.manzana([(xG2, 0), (80, 0), (80, yN), (xG2 + 3, yN), (xG2, yN - 3)], "manzana noreste")
    # Fachada sur: portales en entrante (cobertura) y locales con persiana.
    sur_o = bloque(0, yS, 43, 60, n=[(4, 5.6, 1.2), (13, 14.6, 1.2), (23, 24.6, 1.2), (32, 33.6, 1.2)])
    i = sur_o.index((43, 60))
    d.manzana(sur_o[:i] + [(43, 48), (49, 48), (49, 60)] + sur_o[i + 1:], "manzana suroeste")
    d.manzana([(60, yS), (66, yS), (66, yS + 1.2), (67.6, yS + 1.2), (67.6, yS), (80, yS), (80, 60), (54.5, 60),
               (54.5, 48), (60, 48)], "manzana sureste")

    # ---------- techos ----------
    cx.techos()
    d.edificio("vec-o1", rect(0, 0, 6.0, 14.76), "teja", cumbrera="v")
    d.edificio("vec-o2", rect(0, 14.76, 6.0, yN), "azotea", detalles="tendederos")
    d.edificio("vec-n1", rect(6.0, 0, 15.0, 14.76), "azotea", patio=(9, 4, 12, 7), detalles="tendederos")
    d.edificio("vec-n2", rect(15.0, 0, 23.7, 14.76), "teja", cumbrera="h")
    d.edificio("ne1", [(xG2, 0), (60, 0), (60, 14), (xG2, 14)], "teja", cumbrera="v")
    d.edificio("ne2", [(60, 0), (80, 0), (80, 14), (60, 14)], "azotea", patio=(67, 5, 70, 8), detalles="tendederos")
    d.edificio("ne3", [(xG2, 14), (64, 14), (64, yN), (xG2 + 3, yN), (xG2, yN - 3)], "azotea", detalles="maquinas")
    d.edificio("ne4", rect(64, 14, 80, yN), "teja", cumbrera="h")
    for i, (a, b, t) in enumerate(((0, 9, "azotea"), (9, 19, "teja"), (19, 28, "azotea"), (28, 36, "teja"), (36, 43, "azotea"))):
        d.edificio(f"so{i}", rect(a, yS, b, 60), t, cumbrera="h",
                   patio=((a + b) / 2 - 1.5, 52, (a + b) / 2 + 1.5, 55) if t == "azotea" and b - a > 8 else None,
                   detalles="tendederos" if i % 2 == 0 else None)
    d.edificio("so5", rect(43, 48, 49, 60), "azotea")
    d.edificio("se1", rect(54.5, 48, 60, 60), "teja", cumbrera="v")
    d.edificio("se2", rect(60, yS, 70, 60), "azotea", patio=(63, 51, 66, 54), detalles="tendederos")
    d.edificio("se3", rect(70, yS, 80, 60), "teja", cumbrera="h")

    # ---------- fachadas del complejo ----------
    cx.fachada_carreteria(entradas=True)
    cx.claustro(); cx.azotea_nueva(); cx.patio()
    for a, b in ((6, 11), (16, 21), (26, 31), (35, 41)):
        d.vano("persiana", (a, yS), (b, yS), nombre="local con persiana")
    for a, b in ((52, 58),):
        d.vano("persiana", (a, yN), (b, yN))

    # ---------- calle ----------
    for x in (7.5, 19.5, 29.5):
        d.obj("naranjo-alcorque", x, yS - 1.4)
    d.obj("naranjo-alcorque", 57.5, 46.5)
    d.obj("quiosco", 46.5, 45.5, rot=0, nombre="quiosco de Loli")
    d.obj("banco-madera", 56.5, 47.2, rot=0)
    d.obj("papelera-calle", 44, 47.2)
    for i, k in enumerate(("contenedor-verde", "contenedor-amarillo", "contenedor-azul")):
        d.obj(k, 37.0 + i * 1.5, yS - 4.25, rot=90)
    for x, k in ((3.5, "coche-a"), (26.5, "coche-c"), (32.0, "furgoneta"), (63.0, "coche-b"), (69.0, "coche-a"), (75.0, "coche-c")):
        d.obj(k, x, yS - 4.25, rot=90)
    d.obj("moto", 59.0, 43.8, rot=200)
    d.obj("moto", 60.0, 44.6, rot=190)
    for x in (xG + 0.6, xG + 1.7, xG + 2.8, xG + 3.9):
        d.obj("bolardo", x, yN - 0.3)
    for x in (43.5, 44.6):
        d.obj("bolardo", x, yS + 0.3)
    for x, y in ((8, yN + 4.9), (36, yN + 4.9), (70, yN + 4.9)):
        d.obj("alcantarilla", x, y)
    for x in (15, 41, 58):
        d.obj("rejilla-desague", x, yS - 5.6, rot=90)
    d.obj("cuba-escombros", 56.0, yS - 4.25, rot=0, nombre="cuba de la obra")

    # ---------- luces ----------
    d.luz(9.07, yN + 0.3, "Farola de Carretería (frente al hall)")
    d.luz(22.2, yN + 0.3, "Farola de Carretería (frente al portón)")
    d.luz(36.0, yN + 0.3, "Farola de Carretería (hospital)")
    for x in (3.0, 18.0, 33.0):
        d.luz(x, yS - 0.3, "Farola de Carretería (acera de enfrente)")
    d.luz(66.0, yN + 0.3, "Farola de Carretería (este)")
    d.luz(74.0, yS - 0.3, "Farola de Carretería (este)")
    d.luz(xG + 0.3, 16.0, "Farola de Gaona")
    d.luz(xG2 - 0.3, 5.0, "Farola de Gaona")
    d.luz(51.8, 47.0, "Farola de la plazuela")

    # ---------- tokens ----------
    d.hueco(14.0, yS - 4.25, 90)            # sedán negro de Somnia, enfrente del hall
    d.hueco(23.3, yN + 4.5, 0)              # la ambulancia, reculando hasta el portón (oculta)
    d.hueco(19.5, yS - 4.25, 90)
    d.llegada = (3.0, yN + 4.5)
    d.puntos.append({"poi": "somnia-biotech", "x": 11.3, "y": yN})

    # ---------- esquema ----------
    d.rotulo(16, 22, "PLANTA NUEVA\n(azotea con máquinas)")
    d.rotulo(35.5, 23, "PLANTA VIEJA\n(hospital s. XVII, teja)")
    d.rotulo(32, 6.8, "claustro del convento")
    d.rotulo(22, 29, "patio de carga", 0.7)
    d.rotulo(30, 35, "Calle Carretería", 1.2)
    d.rotulo(xG + 2.2, 8, "Gaona", 0.9)
    d.rotulo(51.8, 56, "Pta. de\nBuenaventura", 0.7)
    d.rotulo(47, 44.2, "quiosco", 0.7)
    d.recorrido([(11, 31), (11, 35), (30, 35), (47, 35), (47, 2)], "Huida (Acto 1): del hall a Gaona o a la plazuela")
    d.recorrido([(24.2, 30.5), (24.2, 34)], "Elías: puerta peatonal → detrás del contenedor", "#1e7d32")
    d.notas += [
        "1. Hall de vidrio (entrada 1): la calle iluminada por la farola, a dos metros.",
        "2. Patio de carga tras la reja: portón, puerta peatonal (entrada 2), garita con ventanilla; contenedor = ángulo muerto.",
        "3. Portal del hospital tapiado en la fachada vieja.",
        "4. Cámaras: esquina oeste, sobre el portón, esquina con Gaona.",
        "5. Enfrente: cuatro portales en entrante (cobertura para vigilar) y locales con persiana.",
        "6. Plazuela con el quiosco de Loli, banco, motos; de ahí sale Puerta de Buenaventura.",
        "7. Sedanes de Somnia (tokens) aparcados enfrente; la ambulancia (token oculto) recula hasta el portón.",
    ]
    return d
