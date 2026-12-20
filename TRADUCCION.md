# Versión en inglés — *From Veil to Vigil*

Cómo se juega el módulo en castellano o en inglés desde el mismo paquete. Copia el sistema de
*El Expediente Ward* (`seattle-by-night`, 2.0.0), adaptado a DVV. Decidido el 2026-11-02.

## Decisiones

| Tema | Decisión |
|---|---|
| Título en inglés | **From Veil to Vigil** (la crónica sigue siendo *Somnia Biotech*; *El Arsenal de la Vigilia* → *The Vigil's Arsenal*) |
| Cómo se traduce | `tools/traducir.mjs` con la API de Claude (Opus 5.5, en lote). Repetible: retraduce sólo lo que cambió en castellano |
| Nombres de lugares | Málaga queda en castellano: calles, barrios, lugares (Calle Larios, El Perchel, Gibralfaro, Muelle Uno). Somnia Biotech no cambia |
| Terminología | La oficial de *Hunter: The Reckoning 5e* en inglés (Cell, Creed, Drive, Desperation, Danger, Edges, Perks, Touchstones…). Los caminos caseros, como en `lang/en.json`: Imbued, Enlightened, Modified, Second Generation. Todo fijado en `tools/traduccion/glosario.json` |
| Fuente | El castellano sigue siendo la fuente única. El inglés es una traducción que se verifica contra ella |

## Cómo funciona en Foundry

- **Un solo módulo, dos idiomas.** Cada compendio está dos veces: `<pack>` en castellano y
  `<pack>-en` en inglés, con label en inglés y su carpeta de compendios, *From Veil to Vigil*.
  Los labels de compendio son fijos en Foundry, por eso son packs separados.
- **El idioma de la crónica** es un setting de mundo, `idioma-cronica` (`es`/`en`). La primera
  vez que entra el Narrador, el diálogo de importación pregunta el idioma (por defecto, el de su
  Foundry). Lo importado queda anotado en `idioma-importado`.
- **Mismos `_id` en los dos idiomas.** Cambiar el setting ofrece reimportar la crónica en el otro
  idioma: la Aventura actualiza en el lugar, sin duplicar. Las carpetas toman su `_id` del nombre
  castellano (`Carpetas` en `tools/util.mjs`) y su nombre visible de `content/en/carpetas.json`.
- **Lo que el módulo lee en vivo** (`caminos.json` para las Tres Puertas y los recordatorios,
  `arsenal.json` para equipar sets): en castellano, `content/`; en inglés, `data/en/` (lo genera
  el build ya fundido). `DVV.pack(nombre)` y `DVV.rutaDatos(archivo)` eligen por el setting.
- **Interfaz.** `lang/es.json` y `lang/en.json` tienen las mismas claves: botones, menús y chat
  salen en el idioma de Foundry de cada usuario, aparte del de la crónica. Las etiquetas de las
  Facultades (`lang/caminos-en.json`) las escribe la pasada en inglés del build con los nombres
  traducidos.
- **Guía del Narrador.** Una por idioma: `guia/index.html` y `guia/narrator-guide.html`.

## Formato de `content/en/`

Espeja `content/` con las mismas rutas. Todo archivo traducido lleva la **huella** del castellano
del que salió (sha256, primeros 16 hex). Si el castellano cambia, `npm run verificar:traduccion`
lo marca como desactualizado y `npm run traducir` lo vuelve a traducir.

- **Markdown** (crónica, reglas, salas, Málaga, sectores): mismo archivo y ruta. Frontmatter sólo
  con `nombre` (y `nota`/`intro` si los hay) más `fuente: <huella>`; el resto (`id`, `carpeta`,
  `orden`, `jugadores`…) se hereda del castellano. Cuerpo traducido entero, con:
  - las mismas páginas `## ` en el mismo orden (los `_id` de página salen de la posición);
  - en `content/salas/`, las mismas secciones `# A1. … {sala: …}`, con el código y `{sala: …}`
    iguales (es el nombre de la habitación en el plano) y la línea `tokens:` igual;
  - en `content/sectores/`, la línea `# La calle` y la línea `tokens:` tal cual;
  - marcadores: en `@tirada{ruta|dif|etiqueta}` se traduce sólo la etiqueta; en `⚑{fe|+1|motivo}`,
    sólo el motivo; en `@npc{id|texto}`, `@item{…}`, `@vehiculo{…}`, sólo el texto; `:::leer`
    queda igual.
  Si la estructura no coincide, el build usa el castellano para ese archivo y lo avisa.
- **JSON**: overlay con sólo los campos de texto, en la misma forma, entidades por `id`, y
  `"_fuente": { "<id>": "<huella>" }`. Qué campos se traducen lo define una tabla única,
  `tools/traduccion/campos.mjs`, que usan el build, el script y la verificación. Números, rutas de
  dados, ids, archivos y nombres de habitación de los planos nunca entran.

## Herramientas

| Archivo | Qué hace |
|---|---|
| `tools/traduccion/glosario.json` | Términos fijos castellano → inglés |
| `tools/traduccion/estilo.md` | Guía de estilo para el traductor |
| `tools/traduccion/campos.mjs` | Campos traducibles de cada JSON y la fusión |
| `tools/traduccion/validar.mjs` | Lo intocable de un texto (marcadores, páginas, salas) |
| `tools/traducir.mjs` | Manda a la API lo pendiente (Opus 5.5, glosario y estilo en el system cacheado, Batches API al 50 %), valida y escribe `content/en/` |
| `tools/verificar-traduccion.mjs` | Que no falte ni esté desactualizada ninguna unidad, marcadores idénticos, glosario respetado |
| `tools/idioma.mjs` | El lado del build: lee `content/en/` y lo funde sobre el castellano |

Opciones de `traducir.mjs`: `--estimar` (cuenta tokens y da el costo sin gastar), `--solo <glob>`,
`--directo` (sin lote), `--forzar`, `--reanudar` (retoma un lote cortado).

**La key** sale de `.env`, variable `CLAUDE_CODE_API_KEY`, y se pasa explícita al cliente. Nunca se
imprime ni se escribe en logs. `.env` está en `.gitignore`.

## Flujo

```bash
npm run traducir -- --estimar   # cuánto cuesta lo pendiente
npm run traducir                # lote; espera y aplica
npm run verificar:traduccion    # todo traducido y al día
npm run contenido               # castellano y después inglés (packs-src/<pack>-en, data/en/)
npm run guia                    # guia/index.html y guia/narrator-guide.html
```
