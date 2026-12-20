# Contrato: arreglar un interior del Acto 2 después de los jueces

Lo escribió el agente principal; quien lo ejecuta no lo cambia. Un interior por agente: un archivo de
`content/salas/` y su traducción en `content/en/salas/`.

## Qué es el trabajo

Dos jueces leyeron tu interior y no pasó (nota < 7). Su veredicto está en
`revision/juez-texto/base-2026-12-20/<UNIDAD>/veredicto.md`, y los JSON completos, en `juez-j1.json` y
`juez-j2.json`. Tenés que arreglar:

1. **Todos los defectos A** y **todos los acordados** (los que marcan los dos jueces).
2. Los B de un solo juez que sean ciertos al leer el texto. Si uno te parece falso o choca con el canon, no lo
   arregles y decilo en el reporte con una línea de por qué.
3. Los C, solo si el arreglo es corto.

Las decisiones de diseño ya están tomadas: están en `historia/canon.md`, sección **«Los interiores del Acto 2,
tras los jueces (2026-12-20)»**. Aplicalas tal cual. Si un defecto pide algo que esa sección no resuelve y que
cambia la historia, no lo inventes: dejalo y decilo en el reporte.

## Leé antes de escribir

1. `revision/salas/contrato.md`: las reglas de siempre (lo que no se toca, la plantilla de sala, el formato,
   la traducción). Valen enteras, salvo que acá no se completa un interior flaco: se arregla uno juzgado.
2. `docs/guia-de-estilo.md`, `historia/canon.md` y la skill de voz `~/.claude/skills/voz-del-modulo/SKILL.md`.
3. El veredicto y los JSON de tu unidad.
4. Tu interior, en castellano y en inglés, y lo que lo rodea (en la consigna de tu tarea).

## Reglas del arreglo

- **No toques** la línea de encabezado de ninguna sala, las líneas `tokens:`, el orden ni la cantidad de salas,
  ni el frontmatter (salvo el texto de `intro`).
- **Cajas `:::leer`:** 2.ª del plural, presente, lo que se ve y se oye; nada que sepa solo el Narrador; nada de
  «si…» dentro de la caja. Si la sala cambia mucho según el caso, la caja describe el caso principal y
  «Para el Narrador» dice qué cambiar.
- **Cada tirada** dice qué da el éxito y qué da el fallo (y el crítico solo si importa). Nada esencial depende
  de un crítico.
- **Cada sala** dice sus salidas, en una línea.
- **«¿Y si…?»** dentro de «Para el Narrador» de la sala que corresponda, en una frase o dos: no un bloque aparte.
- **No infles.** Respetá la extensión de la guía por sala. Si agregás, recortá redundancias en otro lado. Las
  reglas que valen para todo el interior van una sola vez, en la primera sala, y las demás salas remiten.
- Un párrafo por línea. Voseo para el Narrador; la gente de Málaga habla castellano de España; Salas y Marcos,
  rioplatense.
- **Inglés:** después de terminar el castellano, rehacé la traducción de tu interior en `content/en/salas/`
  siguiendo `TRADUCCION.md` y `tools/traduccion/glosario.json`. No toques la línea `fuente:`.

## Al terminar

Corré la capa 1 sobre tus dos archivos y dejala sin errores:

```
N=~/.codegraph/versions/v1.1.0/node; export PATH=$(dirname $N):$PATH
node tools/texto/revisar.mjs --idioma es content/salas/<archivo>.md
node tools/texto/revisar.mjs --idioma en content/en/salas/<archivo>.md
```

El informe sale en `revision/texto/2026-12-20/informe.md`. Los avisos, corregilos o decí por qué quedan.

## Reporte

Una lista corta: qué defecto arreglaste y cómo (una línea cada uno), cuáles no y por qué, cualquier hecho
nuevo que hayas tenido que fijar (para que lo pase al canon), si otro archivo del repo queda contradiciendo tu
interior (no lo toques: decilo), y la cuenta final de la capa 1. No commitees.
