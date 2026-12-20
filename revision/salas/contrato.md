# Contrato: reescribir un interior flaco

Lo escribió el agente principal; quien lo ejecuta no lo cambia. Vale para un interior por agente: un archivo
de `content/salas/` y su traducción en `content/en/salas/`.

## Qué es el trabajo

Dos interiores se escribieron más tarde y más flacos que el resto de la crónica: salas de 50 a 150 palabras,
cajas de lectura de 11 a 35 palabras, bloques que faltan. Tenés que llevarlos al nivel de los interiores
buenos (`content/salas/cripta.md` y `content/salas/somnia-planta-nueva.md`): cada sala útil en la mesa, con lo
que el Narrador necesita para correrla sin inventar.

No es reescribir por gusto: conservá todo lo que ya está y sirve (hechos, tiradas, ganchos), corregilo si
choca con la guía o el canon, y completá lo que falta.

## Leé antes de escribir

1. `docs/guia-de-estilo.md` entera: voces, tono, plantilla de sala, extensión, tiradas, términos, formato.
2. `historia/canon.md`: los hechos fijos y las decisiones del Narrador. No los contradigas.
3. La skill de voz: `~/.claude/skills/voz-del-modulo/SKILL.md` (manda la guía del proyecto si chocan).
4. Los dos interiores modelo: `content/salas/cripta.md` y `content/salas/somnia-planta-nueva.md`.
5. Tu interior y todo lo que lo rodea (en la consigna de tu tarea).

## Lo que no se toca

- La línea de encabezado de cada sala, **exacta**: `# G1. Vestíbulo {sala: Vestíbulo}`. Ni el código, ni el
  nombre, ni lo que va dentro de `{sala: …}` (es el nombre de la habitación en el plano y engancha el pin).
- La línea `tokens:` de cada sala, exacta, si la tiene. No agregues ni quites líneas `tokens:`.
- El orden y la cantidad de salas.
- El frontmatter (`escena`, `prefijo`, `nombre`, `intro`). Podés mejorar el texto de `intro` en castellano
  si hace falta, sin cambiar lo que dice.
- Ningún otro archivo del repo, salvo tu par de archivos.

## Cada sala

```
# G1. Nombre {sala: Nombre}
tokens: …                          ← sólo si ya estaba

:::leer
40–120 palabras. 2.ª del plural, presente. Sensorial y concreta. No decide por los personajes ni dice qué
sienten. No revela lo que no pueden saber. Sin tiradas, sin balizas, sin mecánica. Termina en algo que
invite a actuar.
:::

**Qué hay.** Lo que se ve y se puede usar, con sus tiradas.

**Qué pasa.** Lo que ocurre según lo que haga la célula: tiradas con su dificultad y qué da cada resultado
(éxito, fallo y, si importa, crítico). Un fallo que no dice qué pasa es un hueco.

**Para el Narrador.** Lo que el Narrador sabe y la mesa no; cómo correrla; adónde lleva; un «¿Y si…?» para la
salida inesperada más probable cuando la sala lo pida.
```

- **Extensión:** 150–350 palabras por sala. Una sala de paso (un ascensor, un rellano, un pasillo) puede
  quedar en 40–150 con la caja de lectura y «Qué hay.», pero si la célula puede hacer algo ahí, es una sala.
- **Tiradas:** `@tirada{ruta|dificultad|etiqueta}`. Ruta con claves de wod5e (`attributes.wits+skills.awareness`);
  etiqueta con los nombres de la hoja en castellano, en el orden de la ruta, y la dificultad entre
  paréntesis: `@tirada{attributes.wits+skills.awareness|2|Astucia + Consciencia (dif. 2)}`. La tabla de
  nombres está en la guía. Dificultad de 1 a 4; 0 sólo para tiradas enfrentadas o de contar éxitos.
- **Referencias:** `@npc{id|texto}` con ids de `content/pnjs.json`; `@item{id|texto}` de `content/arsenal.json`;
  `@vehiculo{id|texto}` de `content/vehiculos.json`. No inventes ids.
- **Balizas:** `⚑{fe|metodo|carne|+1|motivo}`. No agregues balizas nuevas salvo que la consigna de tu tarea
  lo pida; conservá las que ya están.
- **Peligro:** las acciones arriesgadas frente a Somnia o la policía pueden sumar «+1 Peligro». Decilo en el
  texto cuando corresponda, como en el resto de la crónica.
- **Voz:** voseo para el Narrador («tirá», «mostrale»). Los PNJ hablan según la guía (§Cómo hablan los PNJ).
  Comillas «latinas»; adentro, “inglesas”. Nunca comillas rectas en la prosa.
- **Tono:** horror urbano y corporativo. Lo cotidiano primero. Detalles concretos, no adjetivos («terrible»,
  «siniestro» y compañía están prohibidos). Ninguna sala es relleno: si no pasa nada, que muestre algo de
  Somnia o de la ciudad.
- **Términos:** todo en castellano (Peligro, Desesperación, Facultad…). Nada de inglés dentro del castellano.

## La traducción (`content/en/salas/<mismo archivo>`)

Cuando el castellano esté terminado, reescribí el archivo inglés para que sea su traducción completa:

- Mismo frontmatter con `nombre` e `intro` traducidos y **la línea `fuente:` tal cual estaba** (el agente
  principal la pone al día).
- Mismas secciones, en el mismo orden, con **el encabezado `# G1. …` y el `{sala: …}` idénticos al
  castellano** (el código y el `{sala: …}` no se traducen; el nombre después del código sí se traduce si ya
  estaba traducido en el archivo inglés: copiá la forma que tiene hoy el archivo inglés) y la línea `tokens:`
  idéntica.
- Marcadores: en `@tirada{ruta|dif|etiqueta}` sólo cambia la etiqueta, con los nombres en inglés de la guía y
  la dificultad así: `Wits + Awareness (Diff. 2)`. En `⚑{…|motivo}`, sólo el motivo. En `@npc{id|texto}`,
  sólo el texto.
- Etiquetas de bloque: `**What's here.**`, `**What happens.**`, `**For the Storyteller.**`.
- Términos de *Hunter: The Reckoning 5th Edition* (Storyteller, Danger, Desperation, Cell, Touchstone…). Los
  nombres de Málaga quedan en castellano. Que suene como un módulo oficial en inglés, no como una traducción
  literal. Nada de castellano dentro del inglés, salvo nombres propios.

## Antes de entregar

Corré, desde la raíz del repo (el `node` de esta máquina está en `~/.codegraph/versions/v1.1.0/node`):

```
~/.codegraph/versions/v1.1.0/node tools/texto/revisar.mjs content/salas/<archivo>.md content/en/salas/<archivo>.md --etiqueta salas-<archivo>
```

Tiene que dar **0 errores**. Mirá los avisos de `revision/texto/salas-<archivo>/informe.md`: los de tus salas
se corrigen, salvo que haya un motivo (decilo en el reporte). No toques `tools/texto/` ni las excepciones.

## Qué entregás

Los dos archivos reescritos y un reporte corto: qué agregaste por sala (una línea cada una), qué hechos nuevos
inventaste (lista: el agente principal los compara con el canon), el resultado de la revisión y los avisos
que dejaste con su motivo. No commitees.
