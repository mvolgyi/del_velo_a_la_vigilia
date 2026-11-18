"""El complejo Somnia–convento visto desde la calle, compartido por somnia-carreteria y convento-gaona.

Sale de los planos v2 (dungeondraft/planos-v2/somnia.json y convento.json), en PIES con un origen común: el de la
planta nueva. Planta vieja = (75 + x, 10 + y); convento = (58 + x, −50 + y). Carretería es la fachada sur (y = 55 pies)
y Gaona la fachada este (x = 133 pies). `ox, oy` es dónde cae ese origen en metros del sector.
"""
from diseno import PIE, rect

FACHADA_S = 55       # pies: fachada a Carretería
FACHADA_E = 133      # pies: fachada a Gaona


class Complejo:
    def __init__(self, d, ox, oy):
        self.d, self.ox, self.oy = d, ox, oy

    def p(self, x, y):
        return (self.ox + x * PIE, self.oy + y * PIE)

    def r(self, x0, y0, x1, y1):
        (a, b), (c, e) = self.p(x0, y0), self.p(x1, y1)
        return rect(a, b, c, e)

    @property
    def y_carreteria(self):
        return self.p(0, FACHADA_S)[1]

    @property
    def x_gaona(self):
        return self.p(FACHADA_E, 0)[0]

    def techos(self):
        d, p, r = self.d, self.p, self.r
        # Planta nueva: el edificio del XIX reformado, azotea de grava con máquinas; el patio de carga al aire libre.
        d.edificio("somnia-nueva", [p(5, 5), p(75, 5), p(75, 48), p(45, 48), p(45, 55), p(5, 55)], "grava",
                   nombre="Somnia · planta nueva", tono="ff8f9196")
        d.edificio("somnia-garita", r(70, 48, 75, 55), "chapa", nombre="garita")
        d.suelo("hormigon", r(45, 48, 70, 55), nombre="patio de carga")
        # Planta vieja: el hospital de las Hermanas (s. XVII), teja árabe a dos aguas, cumbrera este–oeste.
        d.edificio("somnia-vieja", r(75, 10, 133, 55), "teja", cumbrera="h", nombre="planta vieja (hospital, s. XVII)")
        # Convento: crujías de teja alrededor del claustro, la capilla más alta sobre Gaona.
        d.edificio("conv-n", r(63, -50, 118, -32.5), "teja", cumbrera="h", nombre=None)
        d.edificio("conv-o", r(63, -32.5, 70.5, -10), "teja", cumbrera="v")
        d.edificio("conv-e", r(110.5, -32.5, 118, -10), "teja", cumbrera="v")
        d.edificio("conv-s", r(63, -10, 118, 10), "teja", cumbrera="h", nombre="celdas")
        d.edificio("capilla", r(118, -50, 133, -10), "teja", cumbrera="v", nombre="capilla", alto=True)
        d.edificio("porteria", r(118, -10, 133, 10), "teja", cumbrera="h", nombre="portería")
        d.suelo("claustro", r(70.5, -32.5, 110.5, -10), nombre="claustro")

    def claustro(self):
        d, p = self.d, self.p
        for (x, y) in ((75, -28), (106, -28), (75, -14.5), (106, -14.5)):
            d.obj("naranjo-seco", *p(x, y), rot=(x * 7 + y * 13) % 360)
        d.obj("pozo", *p(90.5, -21.25))

    def azotea_nueva(self):
        d, p = self.d, self.p
        d.obj("claraboya-larga", *p(62.5, 12), rot=90)
        d.obj("claraboya-larga", *p(62.5, 27), rot=90)
        d.obj("enfriadora", *p(30, 12))
        d.obj("enfriadora", *p(38, 12))
        d.obj("conducto", *p(30, 18), rot=0, esc=1.6)
        d.obj("caseton", *p(12, 30))
        d.obj("antena", *p(9, 9))
        d.obj("chimenea", *p(100, 20))
        d.obj("chimenea", *p(120, 46))

    def patio(self):
        d, p = self.d, self.p
        d.obj("contenedor-verde", *p(52.5, 50), rot=0)
        d.obj("topes", *p(55.5, 47.6))
        d.obj("topes", *p(66.5, 47.6))

    # ---- fachadas ----
    def fachada_carreteria(self, entradas=True):
        d, p = self.d, self.p
        y = FACHADA_S
        d.vano("vidrio", p(5, y), p(10, y), nombre="fachada de vidrio")
        if entradas:
            d.entrada(1, "Entrada principal", "somnia-planta-nueva", "Hall de entrada", p(10, y), p(20, y), "somnia-biotech",
                      "desde-somnia-carreteria", "salida-somnia-carreteria")
        else:
            d.vano("vidrio", p(10, y), p(20, y))
        d.vano("vidrio", p(20, y), p(25, y), nombre="fachada de vidrio")
        d.vano("reja", p(45, y), p(48, y))
        d.vano("porton", p(48, y), p(63, y), nombre="portón de reja")
        if entradas:
            d.entrada(2, "Patio de carga", "somnia-planta-nueva", "Muelle de carga", p(63, y), p(66, y), "somnia-biotech",
                      "desde-somnia-carreteria-2", "salida-somnia-carreteria-2")
        else:
            d.vano("reja", p(63, y), p(66, y))
        d.vano("reja", p(66, y), p(70, y))
        d.vano("ventanal", p(71, y), p(74, y), nombre="ventanilla de la garita")
        d.vano("tapiada", p(83, y), p(88, y), nombre="portal del hospital, tapiado")
        d.camara(*p(5.5, y - 1), 135, "Cámara · esquina oeste")
        d.camara(*p(47, y - 1), 180, "Cámara · sobre el portón")
        d.camara(*p(132, y - 1), 135, "Cámara · esquina Gaona")

    def fachada_gaona(self, entradas=False):
        d, p = self.d, self.p
        x = FACHADA_E
        d.vano("tapiada", p(x, 44), p(x, 48), nombre="puerta tapiada a Gaona (mortero rascado)")
        if entradas:
            d.entrada(1, "Portón del convento", "convento-planta", "Capilla", p(x, -28), p(x, -23), "convento-desconsagrado",
                      "desde-convento-gaona", "salida-convento-gaona", sonido="woodHeavy")
            d.entrada(2, "Puerta de visitas", "convento-planta", "Portería", p(x, 0), p(x, 4), "convento-desconsagrado",
                      "desde-convento-gaona-2", "salida-convento-gaona-2", sonido="wood")
        else:
            d.vano("porton-cerrado", p(x, -28), p(x, -23), nombre="portón del convento")
        d.camara(*p(x - 1, -29), 90, "Cámara de la fundación · sobre el portón")
