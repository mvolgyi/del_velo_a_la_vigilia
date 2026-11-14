# Mapas en Dungeondraft

Los 18 mapas jugables de la crónica (7 interiores y 11 sectores de Málaga) rehechos en Dungeondraft, y un
**módulo de prueba aparte** (`dvv-mapas-dd`) para mirarlos en Foundry sin tocar el módulo principal ni `content/`.
Fuera de alcance: `malaga.webp` (mapa de ciudad renderizado de OpenStreetMap) y `landing.webp` (portada).

## Cómo está hecho

Dungeondraft reemplaza **solo el paso de pintado** (`pintar-planos.mjs` / `pintar-sectores.mjs`). Muros, puertas,
vidrios, luces, regiones, pines, tokens y tiles siguen saliendo del plano y de `construir-contenido.mjs`, así lo que
se ve y lo que bloquea es la misma geometría (verificado con `superponer.py` y en Foundry).

| | Interiores | Sectores |
|---|---|---|
| Fuente | `content/planos/*.json` (o la copia mejorada en `planos/`) | geometría OSM de `tools/sectores.mjs` (`tools/sector_geo.mjs`) |
| Casilla de DD | 5 pies | 2 m |
| Export | 150 px/casilla = 30 px/pie | 100 px/casilla = 50 px/m |
| Generador | `tools/planos_a_dd.py` | `tools/sectores_a_dd.py` |

### Assets: pack propio `DelVeloVigilia`, hecho con el arte que ya tenía la crónica

- **Muebles fijos** (camillas, racks, escritorios, casilleros, relicario, nichos, columnas, escaleras…): recortados
  de cada mapa pintado en su huella del plano, con el fondo quitado por BiRefNet (`tools/recortar_muebles.py`).
- **Pisos con baldosas** (linóleo, baldosa, azulejo, terrazo, moqueta, piedra húmeda, damero de la capilla):
  baldosas reales de los mapas pintados, barajadas en una textura de 20 pies; sin IA (`tools/hacer_texturas.py`).
- **Superficies sin grilla** (parquet, hormigón, grava, empedrado, roca, asfalto): la muestra del mapa pintado, con
  solo las costuras repintadas a denoise bajo (Z-Image Turbo local).
- **Muros y vidrio**: bandas recortadas de los muros pintados.
- **Calle** (`tools/muestras_sectores.py`, `hacer_texturas_calle.py`, `recortar_calle.py`, `azoteas.py`): acera,
  asfalto, césped, arena, mar, losas, hormigón del puerto y tejado salen de los sectores pintados, lejos de las
  farolas (su luz pintada no se reusa); árboles, farolas, tumbas y aparatos de azotea, recortados con BiRefNet.
- Del pack del usuario *La Cruzada Escarlata*: la tierra del cementerio (desaturada).
- Movibles: siguen siendo los tiles de `assets/tiles` (no se hornean).

## Mejoras (solo en este módulo de prueba)

- **Piso de Elías** (`planos/piso-de-elias.json`): las luces de neón «entraban por la ventana» pero el plano no tenía
  ventanas; ahora hay una en el dormitorio y otra en la cocina. La puerta de la vecina que espía (sala C1) está
  enfrente, y el lienzo crece a 50 pies para que el rellano tenga su muro.
- **Laboratorio satélite** (`planos/laboratorio-satelite.json`): el ascensor unía las dos plantas pero no existía;
  cabinas con puertas en planta baja y planta 6.
- **Convento**: las arcadas del claustro tienen columnas de verdad (antes, tramos sueltos de muro).
- **Huelin · el garaje** (`sectores/mejoras.json`): el sector caía en un parque con canchas y el garaje «en un
  lugar abierto»; se mueve 300 m al sur, a las naves y talleres pegados a la Avenida de Velázquez (la antigua
  Carretera de Cádiz), con el pin en una nave.
- **Gaona · el convento**: el convento no se distinguía entre las azoteas; ahora tiene tejado y claustro con pozo.
- Sectores: sin luz pintada en ningún mapa (en los pintados las farolas tenían el halo horneado).

## Regenerar

```bash
# assets (ComfyUI levantado en :8188; Python de ComfyUI por Pillow/numpy)
~/ComfyUI/.venv/bin/python3 dungeondraft/tools/recortar_muebles.py
~/ComfyUI/.venv/bin/python3 dungeondraft/tools/muestras_pisos.py
~/ComfyUI/.venv/bin/python3 dungeondraft/tools/hacer_texturas.py
node dungeondraft/tools/sector_geo.mjs
~/ComfyUI/.venv/bin/python3 dungeondraft/tools/muestras_sectores.py
~/ComfyUI/.venv/bin/python3 dungeondraft/tools/hacer_texturas_calle.py
~/ComfyUI/.venv/bin/python3 dungeondraft/tools/recortar_calle.py
~/ComfyUI/.venv/bin/python3 dungeondraft/tools/azoteas.py
python3 ~/.claude/skills/dungeondraft/scripts/empaquetar_pack.py dungeondraft/pack/DelVeloVigilia --instalar

# mapas (Dungeondraft cerrado: el export lo abre y lo cierra solo)
python3 dungeondraft/tools/planos_a_dd.py
python3 dungeondraft/tools/sectores_a_dd.py
python3 ~/.claude/skills/dungeondraft/scripts/exportar.py dungeondraft/mapas/<id>.dungeondraft_map --para-vtt --ppi 150 --calidad 88
python3 ~/.claude/skills/dungeondraft/scripts/exportar.py dungeondraft/mapas/sectores/<id>.dungeondraft_map --para-vtt --ppi 100 --calidad 88
```

Los `.dungeondraft_map` se pueden abrir y retocar a mano en Dungeondraft (el pack queda instalado), pero el script
es la fuente: un retoque manual se pierde si se regenera.

## Probar en Foundry

```bash
node dungeondraft/tools/modulo_prueba.mjs --instalar     # arma dungeondraft/modulo-prueba y lo enlaza en Data/modules
cd ~/FoundryVTT/app/resources/app && node main.js --port=30099 --noupnp --world=dvv-test
node dungeondraft/tools/probar_foundry.mjs               # activa el módulo e importa las escenas [DD] (conserva ids)
node tools/e2e/capturas-escenas.mjs --solo "[DD]" --sin-importar
```

En cualquier mundo: activar *Del Velo a la Vigilia — mapas Dungeondraft (prueba)* (requiere el módulo principal y
la crónica importada), abrir el compendio «Escenas — mapas Dungeondraft (prueba)» e importar las escenas **con
«Keep ID»** (o con `probar_foundry.mjs`) para que las regiones entre escenas sigan enlazadas. Son 19 escenas
«[DD] …» (las 18 y la de Málaga, para navegar entre sectores), fuera de la navegación.

## Pasarlo al módulo principal (cuando se apruebe)

Copiar `mapas/<id>.webp` a `assets/mapas/` y `mapas/sectores/<id>.webp` a `assets/mapas/sectores/`, pasar las
mejoras de `planos/` a `content/planos/` y las de `sectores/mejoras.json` a `content/sectores.json` (y regenerar la
geometría del sector con `npm run sectores -- --solo huelin-garaje --sin-imagen`), y `npm run contenido`.
