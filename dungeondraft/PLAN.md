# Mapas en Dungeondraft — plan

> **Estado (2026-11-15):** hecho. 18 mapas en `dungeondraft/mapas/`, módulo de prueba en
> `dungeondraft/modulo-prueba/`, verificado en Foundry (mundo `dvv-test`). Detalle y comandos en `README.md`.

Objetivo: rehacer en Dungeondraft (DD) los 18 mapas jugables de la crónica (7 interiores + 11
sectores de calle) y entregarlos en un **módulo de prueba aparte** (`dvv-mapas-dd`), sin tocar el
módulo principal ni `content/`. Cuando el Narrador los apruebe, pasar los `.webp` al módulo
principal es copiar archivos.

Fuera de alcance: `malaga.webp` (mapa de ciudad nivel 2, renderizado de OpenStreetMap; no es un
battlemap) y `landing.webp` (ilustración de portada).

## Principio

El plano sigue siendo la fuente (MAPS_SPEC §6). DD **reemplaza solo el paso de pintado**
(`pintar-planos.mjs` / `pintar-sectores.mjs`): recibe la misma geometría y devuelve el fondo. Los
muros, puertas, vidrios, luces, regiones, pines, tokens y tiles de cada escena siguen saliendo de
`planos.mjs` / `sectores.mjs` y de `construir-contenido.mjs`, sin cambios. Así lo que se ve y lo
que bloquea es la misma geometría, y los presets de luz del módulo se conservan.

Escala: interiores, 1 casilla DD = 5 pies, export a 150 px/casilla → 30 px/pie exactos, igual
que hoy (la escena sigue con grid de 1 m = 100 px). Sectores, 1 casilla DD = 2 m, export a
100 px/casilla → 50 px/m, 4000×3000 (Malagueta 6000×4500).

## Assets: pack propio `DelVeloVigilia`

Los packs instalados (FA, Orbis, Cruzada Escarlata) son de fantasía; para una clínica, una
comisaría o una calle de Málaga no alcanzan. Se arma un pack propio, reusando primero lo del repo:

1. **Recortes de los mapas pintados** (`assets/mapas/*.webp`): cada mueble fijo del plano
   (camillas, racks, escritorios, casilleros, mostradores, sanitarios, altar, bancos, relicario,
   nichos, columnas, escaleras…) está pintado exactamente en su huella. Se recorta con margen y se
   le saca el fondo con BiRefNet (ComfyUI local) → objeto con alfa, en el estilo exacto del set.
2. **Tiles del repo** (`assets/tiles/`): siguen siendo tiles móviles de Foundry (regla del spec);
   no se hornean.
3. **Lo que falta se genera** con ComfyUI local (Z-Image Turbo / FLUX.2 klein + BiRefNet, el
   pipeline de Orbis Arcana adaptado), con el bloque de estilo `battlemap` de
   `tools/arte.config.json`: pisos tileables (linóleo, baldosa, azulejo, terrazo, moqueta, piso
   técnico, hormigón, parquet, piedra, damero de iglesia, piedra húmeda, grava), muros (revoque,
   hormigón, piedra medieval), suelos de calle (asfalto mojado, acera, adoquín, césped, arena,
   azotea) y mobiliario urbano (farola cenital, banco, árbol, contenedor).
4. Cruzada Escarlata (pack del usuario, entintado y frío) para lo medieval si encaja: columna,
   derrumbe, roca.

Todo con hoja de contactos antes de usarlo.

## Pasos

1. **Infraestructura** — `dungeondraft/` en el repo: `tools/` (pack, planos→DD, sectores→DD,
   módulo de prueba), `pack/` (fuente del pack), `mapas/` (`.dungeondraft_map` editables,
   build products), `planos/` (copias mejoradas de los planos que cambian).
2. **Pack** — recortes + generados → `empaquetar_pack.py --instalar` → hoja de revisión.
3. **Interiores** — `planos_a_dd.py`: lee `content/planos/*.json` (o la copia mejorada), pone
   muros y vanos (umbral sin hoja), pisos por habitación, muebles fijos por tipo/desc, exterior
   según `fondo`/paleta, sombras y suciedad. Exporta con `exportar.py --para-vtt --ppi 150`.
4. **Sectores** — `sectores_a_dd.py`: la geometría de `cargarSector()` (calles con su ancho,
   aceras, edificios, verde, playa, mar, puerto) a terreno/patrones/muros de DD; farolas y
   árboles como objetos. Export `--ppi 100`.
5. **Mejoras** donde el mapa actual no tiene sentido (ver abajo), en copias de los planos /
   geometría dentro de `dungeondraft/`, nunca en `content/`.
6. **Módulo de prueba** `dvv-mapas-dd`: un build aislado (copia temporal del repo con los mapas DD
   y los planos mejorados) corre el `construir-contenido.mjs` de siempre; de su salida se toman
   las 18 escenas, se les da `_id` nuevo, nombre «[DD] …», fondo del módulo de prueba y regiones
   reenlazadas entre sí. Compendio de escenas compilado con `fvtt`. Requiere el módulo principal
   (tiles, tokens, journals).
7. **Verificación** — `superponer.py` (muros del plano sobre el mapa DD), métricas de estilo de
   MAPS_SPEC §5, checklist §7, y capturas en Foundry real (mundo `dvv-test`).

## Mejoras candidatas (se confirman al construir cada mapa)

- **piso-de-elias**: el plano no tiene ventanas aunque las luces de neón «entran por la
  ventana»; agregar ventanas en la fachada, la puerta de la vecina en el rellano (C1 la nombra).
- **laboratorio-satelite**: el rellano de la planta 6 recibe el ascensor pero no tiene puertas de
  ascensor; agregarlas.
- **huelin-garaje**: el garaje de la célula no existe en el mapa (el POI cae en un lugar abierto);
  agregar la nave con su persiana.
- **convento-gaona**: el convento no se reconoce entre las azoteas; claustro y portón legibles.
- **malagueta / muelle-uno**: arena y mar que no se leen; revisar.
- Resto: misma planta, mejor vestido (cada sala con 2–3 objetos que digan qué es).
