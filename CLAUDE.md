# Del Velo a la Vigilia — reglas del proyecto

Módulo fan y no oficial de **Foundry VTT v14** para **Cazador: La Venganza 5ª** (sistema `wod5e`), bajo el
Dark Pack: las reglas caseras de los tres caminos, *El Arsenal de la Vigilia* y la crónica **Somnia Biotech**
(Málaga). Cómo está armado por dentro: `README.md` y `SPEC.md`. Los mapas: `MAPS_SPEC.md`.

## Fuentes de verdad

- `content/` es la fuente única. `packs-src/` se genera (`npm run contenido`); `packs/` compilado nunca se
  commitea. Lo que se cambia a mano en Foundry y no está en `content/` se pierde en la próxima importación.
- **Canon de la crónica:** `historia/canon.md` (hechos fijos y decisiones del Narrador). Si una página lo
  contradice, manda el canon; si el canon está mal, se corrige el canon primero.
- **Voz y formato:** `docs/guia-de-estilo.md` (el contrato de este proyecto) y la skill `voz-del-modulo` (la voz
  común). Manda la guía del proyecto.
- **Idiomas:** el castellano es la fuente; `content/en/` es la traducción (`TRADUCCION.md`). Decidido el
  2026-11-30: **cada idioma, 100% en su idioma**. Ni términos del libro en inglés dentro del castellano
  («Danger», «Edge», «Perk»), ni castellano dentro del inglés. La interfaz de Foundry puede quedar en inglés.
- **La partida real** corre en Molten (`theflock.moltenhosting.com`, mundo `hunters-the-reckoning`). Lo que
  pasa en la mesa y lo que decide el Narrador vive en la memoria de campaña (skill `memoria-campania`, clave
  `dvv`, carpeta `~/Documents/WoD/memoria/`): cargala antes de tocar el mundo o la historia.

## Vara de calidad

Pendiente de elegir (2026-12-20). No hay aventura oficial de Cazador 5ª con texto libre. Candidatas: el básico
de *Cazador: La Venganza* (Nosolorol, en `docs/`, para términos y para el capítulo del Narrador), *Chicago by
Night* (V5, en `~/Documents`, para páginas de lugares y PNJ) y un escenario de investigación oficial gratuito
(Delta Green «Last Things Last») para la estructura de escena. La vara no se cita al lector.

## Referencias locales

- Código del sistema: `~/.local/share/FoundryVTT/Data/systems/wod5e` (5.3.28). La verdad sobre el modelo de
  datos, las claves de atributos y habilidades y sus nombres en castellano (`lang/es/core-es.json`).
- Foundry: `~/FoundryVTT/app/resources/app` (14.365). Mundo de pruebas: `dvv-test`.
- Material con copyright (libro básico): `docs/*.pdf`. Nunca al repo ni al release; se consulta, no se copia.
- Proyectos hermanos con el mismo pipeline: `~/Git/WoD/seattle-by-night` (*El Expediente Ward*) y
  `~/Git/la_cruzada_escarlata` (de donde sale el control de calidad de texto).

## Convenciones

- Idioma: castellano rioplatense con voseo para el Narrador («tirá», «mostrale»). Código y comentarios en
  castellano.
- id del módulo `del-velo-a-la-vigilia`; prefijo `dvv-` en CSS, flags, settings e ids.
- Los `_id` salen de semillas estables (`idEstable`): reconstruir nunca duplica documentos. En los Markdown
  con varias páginas (`## `), el `_id` de página sale de su posición: agregar una página en el medio corre los
  ids de las siguientes.
- Marcadores de `content/`: `@tirada{ruta|dif|etiqueta}`, `⚑{baliza|delta|motivo}`, `@npc{id|texto}`,
  `@item{id|texto}`, `@vehiculo{id|texto}`, `:::leer … :::`. La etiqueta de una tirada usa los nombres de la
  hoja de Foundry en castellano (Consciencia, Academicismo, Conducir…). Detalle: `docs/guia-de-estilo.md`.

## Calidad del texto

Todo texto nuevo, corregido o traducido pasa **`npm run texto`** sin errores: LanguageTool local, reglas de la
casa, plantilla de sala, mecánica de las tiradas y balizas, referencias, canon de nombres y paridad de idiomas.
Cómo leer el informe y cómo silenciar un falso positivo: `docs/revision-texto.md`. Los avisos se miran y, si se
dejan, se dice por qué. Para juzgar calidad de prosa y jugabilidad (capas 2 y 3): skill `revision-texto`.

## Build y pruebas

- `npm run contenido` **borra `packs-src/` al empezar**: si se corta a mitad, deja packs vacíos. Volvé a
  correrlo hasta que diga «✓ contenido construido» y después `npm run verificar`. (Desde el 2026-12-20 mide las
  imágenes leyendo su cabecera, sin ImageMagick ni Pillow, que era lo que lo cortaba.)
- Todo se prueba en el Foundry local (`dvv-test`), nunca en el mundo de Molten. Al mundo de Molten sólo se
  sube algo cuando el usuario lo pide, con un respaldo previo en `worlds/hunters-the-reckoning/respaldos/`.
- Ningún contenido se da por terminado sin abrirlo en Foundry (e2e o `tools/e2e/capturas-escenas.mjs`).

## Trabajo en paralelo

No usar Opus para lo que puede hacer Sonnet o Haiku. Al lanzar un subagente, pasá `model` según la tarea:

| Modelo | Para | Ejemplos |
|---|---|---|
| **Opus** (agente principal) | diseño, canon, decisiones, integración, el pipeline | el canon, decidir contradicciones, el build, revisar lo que entregan los demás |
| **Sonnet** | producción con criterio, siguiendo un contrato ya escrito | prosa de salas y escenas, traducción, jueces de texto, revisión visual |
| **Haiku** | tareas mecánicas con pasos fijos | correr builds y e2e y reportar, reemplazos dictados, inventarios |

- Un trabajo de Sonnet o Haiku lleva siempre un contrato escrito y vuelve a Opus para integrar.
- No commitees: integra el agente principal.
- Cada agente toca sólo los archivos de su tarea; si necesita cambiar algo compartido (`module.json`,
  `tools/util.mjs`, `lang/es.json`), lo dice en su reporte.
