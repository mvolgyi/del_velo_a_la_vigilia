<p><a href="https://www.paradoxinteractive.com/games/world-of-darkness/community/dark-pack-agreement"><img src="assets/legal/dark-pack-logo.webp" alt="Dark Pack" width="120"></a></p>

# Del Velo a la Vigilia · *From Veil to Vigil* (fan, no oficial)

Módulo fan y **no oficial** de **Foundry VTT** para **Hunter: The Reckoning 5e** (Cazador: La
Venganza) sobre el sistema **wod5e**, publicado bajo el Dark Pack. Empaqueta las reglas caseras de
los *tres caminos*, *El Arsenal de la Vigilia* y la crónica *Somnia Biotech*, lista para dirigir,
**en castellano y en inglés**.

> This is not official World of Darkness material.

| | |
|---|---|
| Sistema | wod5e ≥ 5.3.0 |
| Foundry | v14 (verificado en 14.365) |
| Idiomas | castellano e inglés: el Narrador elige el de la crónica al importarla |
| Precio | gratis (ver [Licencias](#licencias)) |

## In English

*From Veil to Vigil* is a free, fan-made, **unofficial** Foundry VTT module for *Hunter: The
Reckoning 5e* (wod5e system): three house-rule paths for hunters (Imbued Edges, Enlightened
Artifacts, Modified flesh and Second Generation grafts), *The Vigil's Arsenal* with weapon sets per
Creed, and the chronicle *Somnia Biotech*, set in Málaga, ready to run: scenes with maps, NPCs,
hunter templates, room-by-room notes, roll buttons and a Storyteller Panel. Install it with the
manifest URL below; the first time the Storyteller enters a world, the module offers to import the
chronicle and asks for its language (English or Spanish). The Storyteller's Guide comes as
`guia/narrator-guide.html`. To play without Foundry, each release also carries the whole chronicle
as a printable PDF book, `from-veil-to-vigil.pdf`.

*Portions of the materials are the copyrights and trademarks of Paradox Interactive AB, and are
used with permission. All rights reserved. For more information please visit
[worldofdarkness.com](https://www.worldofdarkness.com). This is not official World of Darkness
material.* It's free and will stay free: donations, if any, buy nothing exclusive or early.

## Qué trae

- **Los Tres Caminos.** 37 Facultades nuevas en la hoja del cazador: Bordes Imbuidos (Fe),
  Artefactos Iluminados (Método), Modificaciones Humanas (Carne) e Injertos de Segunda
  Generación. Cada poder con su reserva tirable, sus Mejoras como Beneficios, y los estados que
  activa (Silencio de los Heraldos, Artefacto quemado, Crisis de rechazo, injertos activos…).
- **Las Tres Puertas.** Diálogos para otorgar un camino (la pasiva gratis, el Defecto de 1 punto,
  la descripción en la hoja) y comprar poderes con su coste, incluido el límite de carne por
  Resistencia.
- **Desesperación y Peligro.** Quemar la Chispa / Sobrecarga / Desgarro con registro en el chat;
  registro de +1 Peligro de la sesión; recordatorio con botones cuando una tirada saca un «1» en
  dados de Desesperación.
- **El Arsenal de la Vigilia.** Armas y equipo como ítems, y una macro para equipar el set del
  Credo en un click.
- **Somnia Biotech.** La crónica completa en journals con botones de tirada y de balizas
  (Fe / Método / Carne), los PNJs como actores, cuatro plantillas de cazador, la Pantalla del
  Narrador y un panel con todo lo que la cronista tiene que llevar.
- **El libro PDF, para jugar sin Foundry.** Toda la crónica como un libro tamaño carta, en
  castellano (`del-velo-a-la-vigilia.pdf`) y en inglés (`from-veil-to-vigil.pdf`): se baja aparte,
  desde cada release.

## Instalación

El módulo **no está en el listado oficial de foundryvtt.com**. La
[política de IA de Foundry](https://foundryvtt.com/article/ai-policy) pide que el contenido
preparado de los paquetes del listado y del marketplace oficiales (texto, imágenes, audio) sea
obra humana, y el arte y la música de este módulo están generados con IA (ver
[Licencias](#licencias)). La misma política deja publicar por fuera de esos canales, así que se
instala a mano, pegando la URL del manifiesto:

1. En la pantalla de configuración de Foundry, pestaña de módulos (*Add-on Modules*), tocá
   **Instalar módulo** (*Install Module*).
2. Abajo, en el campo de la URL del manifiesto (*Manifest URL*), pegá
   `https://github.com/mvolgyi/del_velo_a_la_vigilia/releases/latest/download/module.json`
   y tocá **Instalar**.
3. Activalo en un mundo de *wod5e*. La primera vez que entra el Narrador, el módulo ofrece
   **importar la crónica entera** (escenas, actores, journals, macros y música, con carpetas) y
   pregunta en qué idioma.

Las actualizaciones llegan solas por el mismo manifiesto. También se puede importar después desde el
compendio *Somnia Biotech — Importar la crónica* (o *Import the chronicle*, en inglés) o con la
macro del mismo nombre. Reimportar actualiza sin duplicar. Los poderes, estados y el Arsenal quedan
en sus compendios. Después, abrí la macro **Somnia Biotech — Panel del Narrador**.

### Idiomas

- **Un solo módulo, dos idiomas.** Cada compendio está dos veces: el castellano (`reservas`,
  `cronica`…) y el inglés (`reservas-en`, `cronica-en`…), en la carpeta de compendios
  *From Veil to Vigil*.
- El idioma de la crónica es un ajuste del mundo (*Idioma de la crónica*). Por defecto, el de
  Foundry de quien la importa. Cambiarlo ofrece reimportar la crónica en el otro idioma: los `_id`
  son los mismos, así que se actualiza en el lugar, sin duplicar.
- Botones, menús y mensajes del chat siguen el idioma de Foundry de cada usuario, aparte del de la
  crónica.

## Estructura del repositorio

```
module.json              manifest (las Facultades se generan desde content/caminos.json)
src/module/              código del módulo (ES modules, ApplicationV2)
src/styles/dvv.css       CSS, todo prefijado con `dvv-`
templates/               plantillas Handlebars
lang/                    es.json (primario), en.json; caminos-*.json se generan
content/                 FUENTE ÚNICA: caminos.json, estados.json, arsenal.json, pnjs.json,
                         pjs.json, reglas/*.md, cronica/*.md, planos/*.json
content/en/              la traducción al inglés (overlays con huella; tools/traducir.mjs)
data/en/                 caminos y arsenal en inglés que el módulo lee en vivo (se generan)
packs-src/               fuente versionable de los compendios (JSON generado, con _key);
                         <pack>-en: los mismos en inglés
assets/legal/            logo del Dark Pack (único logo oficial; procedencia en LEEME.md)
packs/                   compendios compilados (LevelDB) — GITIGNORED
assets/mapas/            mapas de las escenas
tools/                   build: content/ → packs-src/, verificación, planos, release
docs/                    material fuente (el PDF del libro básico está ignorado por git)
```

**Los packs compilados nunca se commitean.** La fuente vive en `content/` y se compila con
`fvtt-cli`:

```bash
npm install
npm run contenido     # content/ (+ content/en/) → packs-src/<pack> y packs-src/<pack>-en
npm run verificar     # _key, _id, assets
npm run pack          # todo lo anterior + compila los 24 packs (12 por idioma)
npm run traducir      # content/ → content/en/ con la API de Claude (ver TRADUCCION.md)
```

Cambiar `module.json` exige reiniciar el servidor de Foundry; cambiar JS/CSS/plantillas, F5.

### Prueba end-to-end

Con un Foundry local corriendo el mundo `dvv-test` (wod5e instalado y el módulo enlazado en
`Data/modules`):

```bash
cd ~/FoundryVTT/app/resources/app && node main.js --port=30099 --noupnp --world=dvv-test
npm run e2e          # en otra terminal; capturas en tools/e2e/capturas/
```

Recorre el flujo completo (Facultades registradas, otorgar y comprar caminos, quemar, balizas,
Peligro, arsenal, recordatorio tras un «1», panel, hoja y journals) en un Chromium headless.

```bash
node tools/e2e/capturas-escenas.mjs [--solo <texto>] [--jugador]   # tools/e2e/capturas/escenas/*.png
```

Captura cada escena tal como la dibuja Foundry (luces, tiles, tokens, pines, regiones) para
revisarla a ojo antes de una release. Es el control que vale: una composición hecha con
ImageMagick no sabe cómo interpreta Foundry los datos (dónde ancla un tile, qué tapa un pin).

### Mapas

Los interiores se definen como planos vectoriales en `content/planos/*.json` (pies; 150 px por
casilla). De ahí salen el esquema, los muros, las puertas, las luces y las regiones de la escena.
Ver `MAPS_SPEC.md` y `tools/planos.mjs`.

```bash
npm run planos       # esquemas en assets/mapas/<id>.esquema.webp
npm run pintar       # repinta con el modelo (requiere GOOGE_AI_STUDIO_API_KEY en .env)
```

### Música y ambientes

Las pistas se describen en `content/musica.json` y se generan con Lyria 3 (Gemini API):

```bash
npm run musica                         # assets/music/<id>.mp3 (las propias, con `archivo`, no se tocan)
npm run contenido                      # lista de reproducción + ambiente enlazado a cada escena
```

Cada pista nueva que se repite sale ya en bucle: `tools/bucle.mjs` corta la intro y el fundido
que Lyria agrega, ajusta el largo a compases enteros y funde la cola sobre la cabeza. Las
manzanas de Málaga buscan su pista con `"escena": "sector:<id>"`; si no tienen, suena la noche
de Málaga. Para rehacer el bucle de un archivo a mano: `node tools/bucle.mjs assets/music/<id>.mp3`.

### Tiles de muebles móviles

Sillas, sofás, mesas, carros, palets y tubos no se pintan en el mapa: van como tiles que el
Narrador puede mover. Cada mueble móvil del plano nombra su `tile` y hacia dónde mira (`hacia`):

```bash
node tools/generar-arte.mjs --estilo tile   # objeto cenital sobre verde → assets/tiles-crudo/
npm run tiles                               # recorte con alfa → assets/tiles/<id>.webp
npm run contenido                           # cada escena coloca sus tiles, rotados y desbloqueados
```

### Retratos y tokens de PNJs

Los prompts viven en `tools/arte.config.json` (estilos `retrato` y `token`). El token se genera
cenital sobre fondo chroma y se recorta a círculo con anillo:

```bash
node tools/generar-arte.mjs            # retratos → assets/retratos/, crudos → assets/tokens-crudo/
npm run tokens                         # recorte → assets/tokens/<id>.webp
npm run contenido                      # las fichas toman retrato y token si existen
```

### La Guía del Narrador (`guia/`)

Una página local con toda la crónica: visión general, los cuatro cazadores, los PNJs con sus
diálogos, los actos escena por escena, las escenas sala por sala, Málaga con sus manzanas y
lugares, la pantalla y las reglas caseras. Se abre con doble clic en `guia/index.html` (en inglés, `guia/narrator-guide.html`; cada una enlaza a la otra), sin
internet y sin nada al lado: es un solo archivo con el CSS, el JS, las fuentes y las imágenes
embebidas (un navegador Flatpak abre el archivo por el portal y no ve la carpeta), y guarda el
seguimiento de la partida (escenas hechas, Desesperación, Peligro, balizas, notas) en el
navegador, con exportación a un archivo. Va dentro del zip de la release.

```bash
node tools/generar-arte.mjs --estilo credo   # fotos de los cinco Credos → assets/credos-crudo/
npm run duotono                              # retratos, mapas y Credos en cian clínico → assets/guia/
npm run guia                                 # content/ (+ content/en/) → guia/index.html y guia/narrator-guide.html
```

La guía tiene estilo propio, el expediente de Somnia Biotech y el corcho de Elías: fotos en tintas
frías con el rojo vivo conservado y grano, como una cámara de seguridad, con la misma paleta que
*El Expediente Ward* (`npm run duotono`: retratos, mapas, portada y Credos), bandas asimétricas con el texto en una ficha clavada sobre la foto y unida por un hilo rojo,
el nombre como etiqueta de expediente, títulos en Fraunces y etiquetas en IBM Plex Mono. Está
pensado para no parecerse al naranja, la tipografía condensada y las bandas mitad y mitad de
*Cazador 5ª* y de la web de World of Darkness: ese estilo es de Paradox. Cada Credo lleva el
arquetipo de la crónica que lo encarna; cada PNJ, cada acto y cada escena abren con su banda.

### El libro PDF (`libro/`)

Toda la crónica como un libro para jugarla en la mesa, sin Foundry (hacen falta el básico de
*Cazador: La Venganza*, dados y la hoja de seguimiento del apéndice): tamaño carta, en castellano
(`libro/del-velo-a-la-vigilia.pdf`) y en inglés (`libro/from-veil-to-vigil.pdf`). Es hermano del
libro de *El Expediente Ward*: la misma maqueta y la misma paleta, para que los dos se vean de la
misma serie. Introducción; los cazadores (los cinco Credos y los cuatro arquetipos, cada uno con
su hoja jugable y su expediente a la vuelta); la crónica acto por acto; dramatis personae; las
siete escenas sala por sala, con el mapa y un pin por sala con el mismo código que en Foundry
(A1, B7…); Málaga manzana por manzana, los lugares y los vehículos; las reglas caseras; y el
apéndice con la pantalla del Narrador y la hoja de seguimiento (Desesperación, Peligro, balizas y
escenas) para imprimir. Cada capítulo abre con una página oscura a sangre y sigue a dos columnas
con cabecera y folio; Source Serif 4 en el texto, Amiri en los títulos, IBM Plex en las etiquetas
(`libro/fonts/`, OFL).

`tools/construir-libro.mjs` lee lo mismo que la guía (content/ y content/en/), arma un HTML con
`libro/libro.css` y lo imprime con Chromium en dos pasadas: la primera averigua la página de cada
entrada del índice y la segunda escribe los números y saca el PDF con marcadores y enlaces. Lo que
en el módulo sólo sirve en Foundry (tokens, el HUD, las secciones «Implementación en Foundry» de
las reglas) se ajusta al armar el libro, sin tocar `content/` (lista `MESA` en el constructor; el
build avisa si un reemplazo ya no encuentra su texto o si queda texto que habla de Foundry).

El arte del libro se genera en local con ComfyUI, como el del libro de *El Expediente Ward*: la
portada, las aperturas y las láminas en vertical (Z-Image Turbo y SeedVR2, Apache 2.0), y una
lámina pintada y simbólica por cada uno de los 34 poderes de las reglas caseras (Bordes, Artefactos,
Modificaciones e Injertos; Z-Image Turbo), que el libro pone bajo el título de cada poder, con los prompts y las semillas
elegidas en `tools/arte.libro.json` y la procedencia en `assets/PROCEDENCIA.json`. Lo crudo queda
en `assets/libro-crudo/` y `npm run duotono` lo pasa a la paleta de la guía en `assets/libro/`.
Ninguna de las dos carpetas va en el zip del módulo, y los PDF no se commitean: la release los
arma y los sube aparte.

```bash
node tools/arte-libro.mjs --candidatas   # tres candidatas por imagen → cache/libro-candidatas/, para elegir
node tools/arte-libro.mjs                # la semilla elegida, escalada → assets/libro-crudo/, y el duotono
npm run libro                            # libro/del-velo-a-la-vigilia.pdf y libro/from-veil-to-vigil.pdf
node tools/construir-libro.mjs --idioma en --html   # sólo el HTML (cache/libro/), para depurar
```

### Visión, linterna y Lente Espectral

Los tokens de cazador ven a tientas hasta 3 m (penumbra gris) y, más allá, solo lo que alumbra
una luz de la escena. En el HUD del token hay dos botones: **Linterna** (una luz de 5 m fuertes y
10 m tenues sobre el token; el Narrador puede encenderla a cualquier PNJ) y, solo para quien tiene
la Facultad, **Lente Espectral** (visión nocturna de Foundry a 20 m, en monocromo). También desde
macros: `game.modules.get("del-velo-a-la-vigilia").api.linterna(token)` y `.lenteEspectral(token)`.

## Cómo funciona por dentro (wod5e)

- Las **Facultades** de wod5e no son ítems: son un registro que este módulo extiende con
  `flags.wod5e.customEdges` en `module.json`. Lo que sí son ítems son las **reservas**
  (`edgepool`, lo que se tira) y las **Mejoras** (`perk`). Por eso cada poder es una Facultad
  propia: así tiene su reserva y sus Mejoras colgadas.
- La descripción de una Facultad vive en el actor. *Las Tres Puertas* la escribe al otorgar el
  poder, y si alguien arrastra una reserva o mejora desde el compendio, el módulo la completa.
- La **Desesperación** vive en la Célula (actor de grupo) y el sistema la propaga a los
  miembros. Quemar / Sobrecarga / Desgarro la bajan ahí.
- Los **estados** son ítems `condition` con modificadores por selector; los que afectan a un
  camino entero usan `edges.dvv-<prefijo>-<poder>` para cada poder del camino.
- Tras cada tirada el sistema emite `wod5e.handleFailure` con los dados de Desesperación; el
  módulo espera el mensaje de la tirada para saber de qué reserva vino y publica el recordatorio.

## Salas y puntos de interés

`content/salas/<escena>.md` describe cada habitación de una escena (una sección `# A1. Nombre
{sala: Nombre del plano}` por habitación, con texto para leer, qué hay y qué pasa). El build
genera un journal por escena, un **pin numerado** por sala en el mapa que abre su página, y los
**tokens** de PNJ declarados en la línea `tokens: marcos, durmiente x6, dra-salas (oculto)`.

`content/malaga/` tiene `pois.json` (puntos de interés con coordenadas), `geo.json` (escala del
mapa, lo escribe `tools/malaga-mapa.mjs` al renderizar OpenStreetMap) y un Markdown por punto.
El build genera la escena «Málaga» con un pin por punto y el journal de la ciudad.

### Sectores caminables

`content/sectores.json` define manzanas de 80×60 m (1 m = 50 px). `npm run sectores` genera desde
la caché de OpenStreetMap (`cache/osm/`, se baja con `tools/malaga-mapa.py --descargar`) el
esquema, los muros, las puertas, las farolas y las regiones de cada sector
(`content/sectores/geo/<id>.json`); `npm run pintar:sectores` los repinta con el modelo. Las
páginas van en `content/sectores/<id>.md`. En Foundry, un token que entra en la zona de un sector
en el mapa de Málaga aparece en su calle; el borde del sector devuelve a la ciudad; la puerta de
cada lugar lleva a su interior y viceversa.

### Vehículos

`content/vehiculos.json` define los vehículos (plazas, estructura, maniobra, blindaje, dónde
están aparcados). Son actores con token cenital de 2×4 m; en el mapa general se achican solos a un
marcador. En el HUD del token del vehículo hay dos botones: **Subir** (los tokens seleccionados o
los que estén al lado desaparecen y quedan dentro) y **Bajar** (vuelven a aparecer alrededor).
Los pasajeros viajan con el coche por las regiones de teletransporte. Reglas de conducción y
persecución en el journal *Vehículos y persecuciones*.

## Marcadores en los Markdown de `content/`

```
@tirada{attributes.composure+attributes.resolve|2|Compostura + Resolución}   botón de tirada
⚑{fe|+1|Crítico al mirar a Marcos}                                            botón de baliza
@npc{marcos} · @npc{marcos|el vampiro}                                        enlace al actor
@item{molotov|Molotov}                                                        enlace al ítem
:::leer … :::                                                                  leer en voz alta
```

## Decisiones de adaptación

- **Aguante** no existe como Habilidad en H5; las reservas que lo nombran usan Atletismo y lo
  anotan en la descripción.
- **Convicción** tampoco: *Resolución + Convicción* se tira como Resolución + Ocultismo.
- **Marcos** es un vampiro joven (la Pantalla del Narrador lo llamaba ghoul).
- El **+1 de Peligro** por usar un poder ante testigos queda anotado para el fin de sesión; una
  setting lo sube a la Célula automáticamente si se prefiere.

## Licencias

- **Contenido de World of Darkness.** Material fan y no oficial de World of Darkness, publicado
  bajo el [Dark Pack](https://www.paradoxinteractive.com/games/world-of-darkness/community/dark-pack-agreement).

  > Portions of the materials are the copyrights and trademarks of Paradox Interactive AB,
  > and are used with permission. All rights reserved. For more information please visit
  > [worldofdarkness.com](https://www.worldofdarkness.com).
  >
  > This is not official World of Darkness material.

- **Gratis, con donaciones aparte.** No se vende. Si se aceptan donaciones (Patreon u otro
  servicio), son por el tiempo y el trabajo: no compran nada exclusivo ni adelantado, y todo el
  contenido es el mismo para todos. El logo del Dark Pack y el aviso van también en la página de
  donaciones.
- **Reglas.** Las reglas de los tres caminos, el Arsenal y la crónica son material propio. El libro
  básico de *Cazador: La Venganza* (edición en castellano de Nosolorol) no se incluye ni se
  reproduce: hace falta para jugar. `docs/*.pdf` está fuera del repositorio.
- **Arte y música generados con IA.** Todo el arte (mapas, retratos, tokens, tiles, fotos de los
  Credos, portada) es original y está **generado con IA** con el modelo de imágenes de Gemini
  (`tools/arte.config.json`), salvo la portada, las aperturas y las láminas del libro PDF, que se
  generan en local con Z-Image Turbo y SeedVR2 (Apache 2.0; `tools/arte.libro.json`), igual que las
imágenes de los poderes de las reglas caseras; la música y los ambientes, con Lyria 3 (`tools/generar-musica.mjs`; las dos pistas propias,
  «The Weight of Grace» y «Sitis Sacra», las hizo el autor con Lyria en Google Flow).
  No contiene arte oficial de Paradox ni de White Wolf.
- **Logo del Dark Pack.** El único logo oficial es el del Dark Pack
  (`assets/legal/dark-pack-logo.webp`), que se muestra como lo pide el acuerdo; procedencia en
  `assets/legal/LEEME.md`.
- **Mapas de calle.** Málaga y sus manzanas usan datos de
  [OpenStreetMap](https://www.openstreetmap.org/copyright) (© colaboradores de OpenStreetMap,
  ODbL).
- **Traducción al inglés.** Hecha con la API de Claude a partir del castellano, que es la fuente
  (ver `TRADUCCION.md`).
- **Código.** MIT (`LICENSE`): `src/`, `tools/`, `templates/`.
