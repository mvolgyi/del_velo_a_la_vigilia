#!/usr/bin/env python3
"""Vestido v2 de somnia-planta-nueva (piloto). → dungeondraft/mapas-v2/somnia-planta-nueva.dungeondraft_map

  python3 dungeondraft/vestidos/somnia_planta_nueva.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import Vestido, P, PAT, V2, DD, c  # noqa: E402

v = Vestido("somnia-planta-nueva", semilla=11)
m = v.m

# --- exterior: medianeras oscuras, vereda y calle de Carretería ---
m.terreno([P + "terrain/macizo.png", P + "terrain/calle-asfalto.png", P + "terrain/asfalto.png", P + "terrain/azotea.png"])
m.patron([(0, c(58)), (m.W, c(58)), (m.W, m.H), (0, m.H)], P + "patterns/normal/calle-asfalto.png")
# azoteas vecinas (canal 4) separadas del edificio por la junta oscura (canal 1, macizo)
for x0, y0, x1, y1 in ((0, 0, 80, 4.4), (0, 4.4, 4.4, 55), (75.6, 4.4, 80, 37.4), (75.6, 46.6, 80, 55)):
    m.pintar_rect(4, c(x0), c(y0), c(x1), c(y1), dureza=1.0, borde=0.08, ruido=0.1)
import random as _r
_az = [P + f"objects/calle/{n}.png" for n in ("azotea-huelin-plaza-01", "azotea-huelin-plaza-02", "azotea-huelin-plaza-03",
       "azotea-huelin-garaje-02", "azotea-martiricos-laboratorio-03", "azotea-comisaria-07")]
for (x, y) in ((9, 2.2), (24, 1.8), (41, 2.4), (58, 2), (71, 2.3), (2.2, 14), (2.0, 31), (2.3, 47), (77.8, 12), (77.9, 27), (77.8, 51)):
    m.objeto(_r.Random(int(x * 7 + y)).choice(_az), c(x), c(y), rot=_r.Random(int(x + y)).choice((0, 90, 180, 270)), escala=0.7)
m.patron([(0, c(55)), (m.W, c(55)), (m.W, c(58)), (0, c(58))], PAT + "baldosa-b.png", color="ff9da3a8")
m.camino(P + "paths/calle-pretil.png", [(0, c(58)), (m.W, c(58))], ancho=26)

# --- pisos: los tres pasillos de un mismo linóleo (sin costuras); hall y recepción abiertos, misma baldosa ---
L = PAT
v.pisos({
    "Pasillo central": L + "linoleo-clinica-a.png", "Pasillo de cristal": L + "linoleo-clinica-a.png",
    "Pasillo de servicio": L + "linoleo-clinica-a.png",
    "Oficinas": L + "moqueta-a.png", "Sala de servidores": L + "tecnico-a.png", "Vestuario": L + "baldosa-b.png",
    "Recepción": L + "baldosa-a.png", "Hall de entrada": L + "baldosa-a.png", "Seguridad": L + "linoleo-a.png",
    "Cuarto de limpieza": L + "baldosa-b.png", "Depósito": L + "hormigon-a.png",
    "Ala de ensayos clínicos": (L + "linoleo-clinica-b.png", "fff2f5f7"), "Muelle de carga": L + "hormigon-b.png",
    "Patio de carga": L + "hormigon-patio-a.png", "Garita": L + "linoleo-a.png", "Frontera con la planta vieja": L + "terrazo-a.png",
})

# --- muros y vidrios exactos del plano ---
v.muros(P + "walls/muro-clinica.png")
for vano in v.vanos:  # vanos: umbral vacío (la hoja la pone Foundry)
    pass

# --- muebles fijos del plano ---
v.muebles({
    "contenedor": V2 + "calle/contenedor-verde.png", "pila": V2 + "interior/pila-servicio.png",
    "paraguero": V2 + "interior/paraguero.png", "extintor": V2 + "interior/extintor.png",
    "gabinete": V2 + "interior/gabinete-hacha.png", "escalera": V2 + "interior/escalones-hormigon.png",
    "topes": V2 + "interior/topes-goma.png",
    "mostrador": lambda mu: V2 + "interior/garita-mostrador.png" if mu.get("etiqueta") == "garita" else None,
})

# --- dotación: lo que dice qué es cada sala ---
pz = v.pieza
pz("fotocopiadora", 6.6, 17.3, rot=90); pz("dispensador-agua", 19, 6.2); pz("planta-seca", 18.8, 14.5)
pz("papelera-oficina", 11.8, 9.8); pz("papeles", 16.3, 16.2, rot=20); pz("papeles", 9.5, 15.6, rot=-40, escala=0.7)
pz("cajas-sueltas", 33.3, 6.8, rot=8)
pz("papelera-oficina", 36.3, 18.8)
pz("dispensador-agua", 6.2, 26.3); pz("planta-seca", 23.6, 38.6); pz("papelera-oficina", 21.6, 34.7)
pz("planta-seca", 23.6, 41.4); pz("revistero", 6.4, 41.6, rot=90)
pz("papelera-oficina", 26.1, 26.3)
pz("cajas-sueltas", 43.6, 30.6, rot=95)
pz("cajas-palet", 42.3, 44.6); pz("cajas-sueltas", 41.4, 53.2, rot=-10)
pz("cajas-palet", 72.6, 39.6, rot=90); pz("cajas-sueltas", 64.5, 38.9, rot=5)
# patio y calle
pz("rejilla-desague", 61, 54.3, carpeta="calle", rot=90); pz("alcantarilla", 66.5, 51.2, carpeta="calle", escala=0.9)
pz("rejilla-desague", 30, 58.4, carpeta="calle"); pz("alcantarilla", 8, 59.2, carpeta="calle")
pz("hojas-secas", 37, 56.6, carpeta="calle", rot=40, escala=0.8); pz("hojas-secas", 68, 56.3, carpeta="calle", rot=-30, escala=0.7)

# --- desgaste: sigue los recorridos de la historia ---
v.recorrido("ruedas", [(40, 31), (40, 37.5), (46, 37.5), (60, 40.5), (72, 42), (77, 42)], cada=6)   # el carro del Limpiador
v.recorrido("ruedas", [(47.5, 30), (51, 30), (56, 30), (63, 28)], cada=5)                         # camillas que entran al ala
v.recorrido("ruedas", [(46, 44.5), (55, 43), (66, 43.5)], cada=6)                                 # zorra del muelle
v.recorrido("ruedas", [(44, 45), (36, 45), (28, 45)], cada=6)
v.recorrido("rayones", [(7, 22.5), (44, 22.5)], cada=5)
v.recorrido("rayones", [(47.5, 7), (47.5, 34)], cada=6)
v.recorrido("rayones", [(26, 37.5), (44, 37.5)], cada=6)
v.recorrido("rayones", [(10, 36), (21, 36)], cada=4)          # delante del mostrador
for i, (x, y) in enumerate(((14.6, 53.5), (14.1, 51.4), (14.9, 49.2), (14.3, 47.0), (15.2, 44.8), (14.8, 42.4))):
    v.calco("pisadas", x, y, rot=180 + (8 if i % 2 else -6), escala=0.2)   # pisadas mojadas desde la puerta
for x, y in ((12, 52.6), (18, 52), (7.2, 52.2), (42.5, 27.6)):
    v.calco("agua", x, y, escala=0.8)
v.regar("mugre", "Muelle de carga", 5); v.regar("mugre", "Depósito", 3); v.regar("mugre", "Patio de carga", 4, margen=0.8)
v.regar("mugre", "Pasillo central", 3, margen=0.5); v.regar("mugre", "Pasillo de servicio", 2, margen=0.5)
v.regar("aceite", "Muelle de carga", 1); v.regar("aceite", "Patio de carga", 2, margen=1.2)
m.camino(P + "paths/calle-pretil.png", [(c(56), c(47.85)), (c(66), c(47.85))], ancho=34)   # borde del andén (1,2 m sobre el patio)
v.calco("humedad", 27.5, 53.5, escala=0.8); v.calco("humedad", 47, 53.6, escala=0.7)
v.regar("charco", "Patio de carga", 2, margen=1.5, escala=(0.6, 0.9))
v.recorrido("ruedas", [(54, 54.5), (58, 51.5), (61, 49)], cada=3, escala=(1.4, 1.6))   # la ambulancia recula hasta la persiana
for x in (14, 44, 70):
    v.calco("charco", x, 59.2, escala=0.8)

# --- volumen: sombra al pie de los muros; salas marcadas para el postproceso ---
v.sombras([h["nombre"] for h in v.plano["habitaciones"] if h["nombre"] not in ("Patio de carga",)], escala=None)
m.interior(v.celdas(v.hab("Patio de carga")))

os.makedirs(os.path.join(DD, "mapas-v2"), exist_ok=True)
ruta = v.guardar(os.path.join(DD, "mapas-v2", "somnia-planta-nueva.dungeondraft_map"))
print(m.resumen(), "→", ruta)
