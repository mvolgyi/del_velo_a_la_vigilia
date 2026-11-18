"""Huelin · la plaza y el portal de Elías (Interludio y Acto 2: el refugio vigilado).

Bloques obreros de los setenta alrededor de una plaza (como los de Plaza Comenillas, ~36.7029, −4.4474), compuesta
para lo que pide el texto: la plaza con dos ficus y bancos de piedra, el bar de Paco en la esquina con ventanal a la
plaza, el portal de Elías sobre la calle con el sedán en doble fila delante, el cajero (la única cámara) y el pasaje
peatonal entre los bloques de atrás hacia el parque.

Lo que se juega:
- Vigilar desde el ventanal de Casa Paco: se ve la plaza entera y, al fondo a la derecha, el portal de Elías.
- Entrar al portal (entrada 1) sin que los del sedán lo noten: la plaza y sus ficus como cobertura, o rodear por el
  pasaje y el parque.
- Encarar a los matones en la calle; el cajero de la caja de ahorros enfrente graba.
- La ruta de Marcos si la infiltración falla: cruza la plaza a pie.
"""
from diseno import Diseno, bloque, rect


def diseno():
    d = Diseno("huelin-plaza", titulo="Huelin · la plaza y el portal de Elías")
    yC0, yC1 = 40.0, 50.5        # Calle Fontana (fachada norte, fachada sur)

    # ---------- suelo ----------
    d.suelo("cesped", rect(0, 0, 80, 5.5), nombre="parque")
    d.suelo("tierra", rect(0, 2.0, 80, 3.6))
    d.suelo("plaza", rect(0, 5.5, 80, yC0), nombre="plaza")
    d.suelo("acera", rect(0, yC0, 80, yC1))
    d.suelo("asfalto", rect(0, yC0 + 2.5, 80, yC1 - 2.0), nombre="Calle Fontana")
    d.suelo("aparcamiento", rect(0, yC0 + 2.5, 80, yC0 + 5.0))
    d.suelo("cebra", rect(36.5, yC0 + 2.5, 40.5, yC1 - 2.0))

    # ---------- bloques ----------
    nO = bloque(6, 5.5, 35, 15.0, s=[(14, 15.6, 1.0), (27, 28.6, 1.0)])
    nE = bloque(41, 5.5, 74, 15.0, s=[(48, 49.6, 1.0), (63, 64.6, 1.0)])
    oeste = bloque(0, 17.0, 20, yC0, e=[(24, 25.6, 1.0)])
    este = bloque(60, 17.0, 80, yC0, o=[(27, 28.6, 1.0)])
    sur1 = bloque(0, yC1, 28, 60)
    sur2 = bloque(28, yC1, 52, 60)
    sur3 = bloque(52, yC1, 80, 60)
    for k, pol in (("bloque norte oeste", nO), ("bloque norte este", nE), ("bloque oeste (Casa Paco)", oeste),
                   ("bloque este (Elías)", este), ("sur 1", sur1), ("sur 2", sur2), ("sur 3", sur3)):
        d.manzana(pol, k)
    d.edificio("nO", nO, "azotea", patio=(19, 8.5, 22, 11.5), detalles="tendederos", caseton=(10, 9))
    d.edificio("nE", nE, "azotea", patio=(55, 8.5, 58, 11.5), detalles="tendederos", caseton=(69, 9))
    d.edificio("oeste", oeste, "azotea", patio=(7, 25, 11, 31), detalles="tendederos", caseton=(4, 20))
    d.edificio("este", este, "azotea", patio=(69, 25, 73, 31), detalles="tendederos", caseton=(76, 36))
    d.edificio("sur1", sur1, "azotea", detalles="tendederos")
    d.edificio("sur2", sur2, "teja", cumbrera="h")
    d.edificio("sur3", sur3, "azotea", patio=(64, 53.5, 67, 56.5), detalles="maquinas")

    # ---------- vanos ----------
    d.entrada(1, "Portal de Elías", "piso-de-elias", "Rellano", (66, yC0), (67.6, yC0), "piso-elias",
              "desde-huelin-plaza", "salida-huelin-plaza", sonido="wood")
    d.vano("ventanal", (20, 33.0), (20, 39.0), nombre="ventanal de Casa Paco")
    d.vano("puerta", (14.5, yC0), (16.0, yC0), nombre="puerta de Casa Paco")
    d.vano("ventanal", (8, yC0), (14, yC0), nombre="persiana de Casa Paco a medio bajar")
    d.vano("persiana", (70, yC0), (78, yC0), nombre="local cerrado")
    d.vano("persiana", (3, yC1), (10, yC1))
    d.vano("ventanal", (18, yC1), (24, yC1), nombre="caja de ahorros")
    d.vano("persiana", (55, yC1), (62, yC1))

    # ---------- plaza ----------
    for (x, y, k) in ((31.0, 24.0, "ficus-a"), (48.0, 31.0, "ficus-b")):
        d.obj("hojas-secas", x + 1.5, y + 2.0, esc=1.6)
        d.obj("corro-bancos", x, y)
        d.obj(k, x, y)
    d.obj("fuente-beber", 40.0, 18.5)
    for x, y in ((24, 17.5), (56, 17.5), (24, 37.5), (56, 37.5)):
        d.obj("farola-plaza", x, y)
    for x, y, r in ((44, 18.0, 0), (36, 37.8, 180), (57.5, 27.0, 90)):
        d.obj("banco-madera", x, y, rot=r)
    for x, y in ((45.8, 18.4), (34.2, 37.6)):
        d.obj("papelera-calle", x, y)
    d.obj("toldo-bar", 21.4, 36.0, rot=90)
    d.obj("terraza-apilada", 22.2, 34.0, rot=8)
    d.obj("terraza-apilada", 22.0, 38.2, rot=-6)
    for x in (16, 30, 44, 58):                       # balcones con ropa tendida sobre la plaza
        d.obj("balcon-ropa", x, 15.35, rot=180)
    for y in (21, 30):
        d.obj("balcon-ropa", 20.35, y, rot=90)
        d.obj("balcon-ropa", 59.65, y, rot=270)
    d.obj("alcorque-seco", 60.0, 2.8)
    for x in (8, 22, 52, 70):
        d.obj("arbol-parque", x, 2.0)
    d.obj("pasaje", 38.0, 10.25)

    # ---------- calle ----------
    for x, k in ((3.0, "coche-a"), (8.5, "coche-b"), (14.0, "furgoneta"), (25.0, "coche-c"), (30.5, "coche-a"),
                 (45.0, "coche-b"), (62.5, "coche-c"), (68.0, "coche-a"), (73.5, "coche-b")):
        d.obj(k, x, yC0 + 3.75, rot=90)
    for i, k in enumerate(("contenedor-verde", "contenedor-amarillo", "contenedor-azul")):
        d.obj(k, 51.5 + i * 1.5, yC0 + 3.75, rot=90)
    d.obj("moto", 57.5, yC0 + 3.4, rot=80)
    d.obj("cajero", 21.0, yC1 - 0.25, rot=180)
    for x in (10, 30, 50, 70):
        d.obj("alcorque-seco", x, yC1 - 1.0)
    for x in (20, 60):
        d.obj("alcantarilla", x, yC0 + 6.75)

    # ---------- luces ----------
    for x, y in ((24, 17.5), (56, 17.5), (24, 37.5), (56, 37.5)):
        d.luz(x, y, "Farola de la plaza")
    for x in (12, 32, 52, 72):
        d.luz(x, yC1 - 0.6, "Farola de Calle Fontana")
    d.luz(38.0, 10.0, "Farola del pasaje", dim=7, bright=2)
    d.luz(20.6, 36.0, "Luz de Casa Paco (persiana a medio bajar)", color="#ffcc66", dim=5, bright=1.5, alpha=0.5)
    d.luz(21.0, yC1 - 0.5, "Cajero de la caja de ahorros", preset="neon", color="#cfe6ff", dim=4, bright=1.5)
    d.camara(21.0, yC1 - 0.3, 0, "Cámara del cajero")

    d.hueco(66.8, yC0 + 6.75, 90)          # sedán negro en doble fila, frente al portal
    d.llegada = (4.0, 46.5)
    d.puntos += [{"poi": "piso-elias", "x": 66.8, "y": yC0}, {"poi": "bar-huelin", "x": 20.0, "y": 36.0}]

    # ---------- esquema ----------
    d.rotulo(40, 28, "PLAZA", 1.1)
    d.rotulo(10, 29, "CASA PACO\n(bar)", 0.9)
    d.rotulo(70, 29, "bloque de Elías", 0.9)
    d.rotulo(38, 3, "parque", 0.8)
    d.rotulo(38, 13.5, "pasaje", 0.6)
    d.rotulo(25, yC0 + 7, "Calle Fontana", 1.0)
    d.rotulo(21, yC1 + 2.5, "cajero", 0.6)
    d.recorrido([(20.5, 36), (66.8, yC0 - 0.5)], "Desde el ventanal se ve el portal", "#1d4ed8")
    d.recorrido([(38, 1.5), (38, 16), (63, 39)], "Por el parque y el pasaje, a cubierto de los ficus", "#1e7d32")
    d.notas += [
        "1. Casa Paco en la esquina: ventanal a la plaza, persiana a medio bajar, terraza apilada bajo el toldo.",
        "2. Dos ficus con su corro de bancos de piedra (Manolo y el perro, a las doce).",
        "3. Portal de Elías (entrada 1) sobre la calle; delante, el sedán en doble fila (token).",
        "4. Cajero de la caja de ahorros: la única cámara, mirando a la calle.",
        "5. Pasaje entre los bloques de atrás al parque: la salida discreta.",
        "6. Balcones con ropa tendida que nadie recogió.",
    ]
    return d
