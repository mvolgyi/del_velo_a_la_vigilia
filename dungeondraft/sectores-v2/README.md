# Sectores v2: la calle compuesta desde la historia

Los cuatro sectores críticos (Carretería, Gaona, Martiricos, Huelin) rehechos sin calcar OpenStreetMap. Las calles
están donde están; las manzanas, los techos y lo que hay en la vereda se dibujan para lo que se juega en
`content/sectores/<id>.md`. La v1 (`dungeondraft/mapas/sectores/`) y el piloto de Huelin (`mapas-v2/sectores/`)
quedan como referencia.

## Por qué la v1 perdía contra los mapas IA

- **Azoteas como sello**: una textura de 8 m recortada del mapa pintado, con su mancha, repetida en el 70 % del mapa.
- **Calle vacía**: asfalto liso, sin bordillo, sin pintura, sin charcos ni coches.
- **Nada de la historia**: ni callejón, ni garita, ni la fachada de Somnia.

## Qué cambia

- **Composición** (`<id>.py`, en metros): cada sector arma su encuadre para que las escenas de su `.md` tengan
  lugar. Carretería y Gaona comparten el complejo Somnia–convento de los planos v2 (`complejo.py`), así que la
  fachada, el patio de carga, la puerta tapiada y el claustro coinciden con los interiores.
- **Techos con volumen**: teja a dos aguas con un faldón en sombra y la cumbrera; azoteas con pretil, casetón, patio
  de luces, tendederos, antenas y depósitos; grava con máquinas en la planta nueva; cada edificio con su tono, y
  manchas de humedad encima.
- **Calle**: bordillo, pintura vial gastada (cebras, líneas de aparcamiento), alcantarillas, rejillas, charcos junto
  al cordón, aceite bajo los coches, naranjos en alcorque, balcones de forja sobre Gaona.
- **Sombra proyectada** de las manzanas hacia el sureste (`sombras.py`): volumen sin pintar luz.
- **Texturas de cero** (`tools/texturas_sectores_v2.py`, Z-Image local): sin las manchas de los mapas pintados.
- **Piezas nuevas** (`tools/piezas_sv2_local.py`, Z-Image + BiRefNet local; el catálogo está en
  `pack/piezas-v2.json`, con `"sector": "v2-sectores"`).

## Una sola fuente

Del mismo diseño salen el esquema (`esquema.py` → `revision/`), el mapa de DD (`vestir.py` →
`mapas-v2/sectores/<id>.dungeondraft_map`) y la geometría de Foundry (`vestir.py` → `geo/<id>.json`, con muros,
puertas, luces, regiones y huecos de vehículos; mismo formato que `content/sectores/geo/`). Lo que se ve y lo que
bloquea es lo mismo.

## Regenerar

```bash
~/ComfyUI/.venv/bin/python3 dungeondraft/tools/texturas_sectores_v2.py
~/ComfyUI/.venv/bin/python3 dungeondraft/tools/piezas_sv2_local.py
~/ComfyUI/.venv/bin/python3 dungeondraft/tools/trazos_sv2.py
python3 ~/.claude/skills/dungeondraft/scripts/empaquetar_pack.py dungeondraft/pack/DelVeloVigilia --instalar
~/ComfyUI/.venv/bin/python3 dungeondraft/sectores-v2/esquema.py
python3 dungeondraft/sectores-v2/vestir.py
dungeondraft/sectores-v2/exportar.sh            # export de DD + sombras + acabado
```
