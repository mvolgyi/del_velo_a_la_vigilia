# Guía de estilo de la prosa

El contrato de escritura de *Del Velo a la Vigilia*. La voz común vive en la skill `voz-del-modulo`; esta guía
manda sobre ella en todo lo que es propio de este módulo. `npm run texto` controla lo que se puede medir
(`docs/revision-texto.md`); el resto lo juzgan las capas 2 y 3 de la skill `revision-texto`.

## Voz

| Voz | Para quién | Persona y tiempo | Ejemplo |
|---|---|---|---|
| Texto para el Narrador | el Narrador, en la mesa | voseo, imperativo directo, presente | «Si la célula se demora en el osario, que Marcos aparezca antes.» |
| Lectura en voz alta (`:::leer`) | los jugadores, por boca del Narrador | 2.ª del plural, presente | «La lluvia baja por Carretería en regueros que brillan bajo las farolas.» |
| PNJ que habla | los jugadores | la voz del personaje, entre «…» o con raya | «—Tomen, carajo. Les va a bajar la adrenalina.» |

- **Al Narrador se le habla como a un colega:** «tirá», «mostrale», «si la mesa duda». Nunca tú, nunca usted,
  nunca «el Narrador deberá».
- **Primero lo que pasa, después lo que significa.** Una sala abre con su caja de lectura; después «Qué hay»,
  «Qué pasa» y «Para el Narrador».
- **Toda tirada con su dificultad y lo que da cada resultado.** Un fallo que no dice qué pasa es un hueco.
- **Cada escena tiene su salida probable** (huir, negociar, ir a la policía, matar al que hacía falta) y dice
  adónde lleva.
- **Nada de prosa de novela para el Narrador.** El clima y los adjetivos van en las cajas de lectura y en los
  diálogos.

### Cómo hablan los PNJ

Decidido el 2026-12-20. Cada PNJ es constante; el revisor no marca el registro de un diálogo, sólo el del
texto para el Narrador.

- **Rioplatense, con voseo:** Elías Roca (argentino en Málaga: mate, «yuta», «laburar»), Marcos («pibes»,
  «pelotudos») y la Dra. Salas («pibe»).
- **Castellano de España** (tú y vosotros): la gente de Málaga que no es de la célula ni de Somnia (Julián el
  conserje, el guarda de Gibralfaro, Doña Concha): «Si queréis ver la capilla, a las diez».
- **Inglés en boca de un personaje** (Mr. Alan Hughes en el Cementerio Inglés), con la traducción al lado.

## Tono: horror urbano y corporativo

- **La amenaza es una empresa antes que un monstruo.** Somnia ataca con papeles, bancos, autos estacionados y
  llamadas; el vampiro aparece pocas veces y pesa por eso.
- **Lo cotidiano primero, lo extraño después:** el mate y las tazas cachadas, y recién entonces el corcho con
  nueve años de fotos.
- **El miedo se construye con detalles concretos, no con adjetivos.** Prohibido apoyarse en «terrible»,
  «horrible», «aterrador», «siniestro», «escalofriante».
- **El costo humano a la vista:** las Piedras de Toque tienen nombre, los durmientes tienen pulsera y cama.
- **Málaga de noche:** lluvia, farolas de sodio, asfalto mojado, el mar que tapa los gritos, el olor a cera.
  La ciudad sigue funcionando alrededor; esa normalidad es parte del horror.
- **Humor sólo de los personajes**, nunca del texto.

## Plantillas

### Sala de un interior (`content/salas/<escena>.md`)

```
# A1. Nombre {sala: Nombre de la habitación en el plano}
tokens: id-pnj, id-pnj x2, id-pnj (oculto)          ← opcional

:::leer
40–120 palabras, 2.ª del plural, presente.
:::

**Qué hay.** Lo que se ve y se puede usar, con las tiradas.
**Qué pasa.** Lo que ocurre según lo que haga la célula, con balizas y consecuencias.
**Para el Narrador.** Lo que el Narrador sabe y la mesa no; cómo correrlo.
```

Una sala de paso (un ascensor, un rellano) puede quedarse en la caja de lectura y «Qué hay».

### Manzana de Málaga (`content/sectores/<id>.md`)

`# La calle` con `tokens:` opcional, la caja de lectura y los bloques **Qué hay.**, **Quién anda.** (de noche,
de madrugada, de día), **Qué pasa.**, **Para el Narrador.** y, si tiene interior, **Adentro.**

### Lugar de la ciudad (`content/malaga/<id>.md`)

Secciones `## Qué es`, `## Quién hay`, `## Qué se consigue`, `## Riesgo` y `## Para el Narrador`.

### Crónica (`content/cronica/*.md`)

Un archivo por acto, con una página por escena (`## `). Cada escena dice dónde y cuándo pasa, qué se tira, qué
balizas puede mover y adónde lleva.

## Extensión

| Tipo de página | Palabras |
|---|---|
| Sala de un interior | 150–350 |
| Sala de paso | 40–150 |
| Manzana de Málaga | 200–400 |
| Lugar de la ciudad | 150–300 |
| Caja de lectura | 40–120 |

Excepciones a propósito: el monólogo de Elías (handout, se lee entero) y las líneas de diálogo de *Dramatis
personae* (frases sueltas de PNJ).

## Reglas de juego

### Tiradas

`@tirada{ruta|dif|etiqueta}` dibuja un botón que tira la reserva.

- **Ruta:** `attributes.<atributo>+skills.<habilidad>`, con las claves del sistema `wod5e` (`composure`,
  `resolve`, `wits`, `awareness`, `streetwise`…). Una ruta que no existe es un botón roto.
- **Dificultad:** un número. `0` es sin dificultad fija (tirada enfrentada o para contar éxitos). En la
  crónica se usa de 1 a 4; 5 o más es casi imposible y tiene que estar justificado en el texto.
- **Etiqueta:** los nombres **de la hoja de Foundry en castellano**, en el mismo orden que la ruta, y la
  dificultad entre paréntesis si la tiene: «Astucia + Consciencia (dif. 2)». El botón y la ficha dicen lo
  mismo.

| Clave | Nombre | Clave | Nombre | Clave | Nombre |
|---|---|---|---|---|---|
| strength | Fuerza | charisma | Carisma | intelligence | Inteligencia |
| dexterity | Destreza | manipulation | Manipulación | wits | Astucia |
| stamina | Resistencia | composure | Compostura | resolve | Resolución |
| athletics | Atletismo | animalken | Trato con Animales | academics | Academicismo |
| brawl | Pelea | etiquette | Etiqueta | awareness | Consciencia |
| craft | Artesanía | insight | Perspicacia | finance | Finanzas |
| drive | Conducir | intimidation | Intimidación | investigation | Investigación |
| firearms | Armas de Fuego | leadership | Liderazgo | medicine | Medicina |
| larceny | Latrocinio | performance | Interpretación | occult | Ocultismo |
| melee | Pelea con Armas | persuasion | Persuasión | politics | Política |
| stealth | Sigilo | streetwise | Callejeo | science | Ciencia |
| survival | Supervivencia | subterfuge | Subterfugio | technology | Tecnología |

Dos nombres de la crónica no existen en Cazador 5ª y se tiran con otra habilidad (`README.md`, «Decisiones de
adaptación»): **Convicción** se tira como Ocultismo y **Aguante** como Atletismo. En la etiqueta se escribe la
habilidad real.

### Balizas

`⚑{fe|metodo|carne|+N|motivo}`, con `N` de 1 a 2. Son ocultas: el texto para el Narrador las nombra, la
lectura en voz alta nunca. No deciden el final: en el Epílogo cada jugador elige su camino (`historia/canon.md`).

### Referencias

`@npc{id}` (de `content/pnjs.json`), `@item{id}` (de `content/arsenal.json`), `@vehiculo{id}` (de
`content/vehiculos.json`). La línea `tokens:` de una sala usa los mismos ids de PNJ.

## Términos

Castellano: los de la hoja de `wod5e` en castellano y los de esta crónica. Inglés: los de *Hunter: The
Reckoning 5th Edition*.

| Castellano | Inglés |
|---|---|
| Narrador | Storyteller |
| Célula | Cell |
| Credo | Creed |
| Determinación | Drive |
| Piedra de Toque | Touchstone |
| Desesperación | Desperation |
| Desesperanza (cuando la célula la pierde) | Despair |
| Extralimitación | Overreach |
| Peligro | Danger |
| Facultad | Edge |
| Beneficio | Perk |
| Ventaja, Defecto | Advantage, Flaw |
| Salud, Fuerza de Voluntad | Health, Willpower |
| Sentir lo antinatural | Sense the Unnatural |
| Cazador: La Venganza 5ª edición | Hunter: The Reckoning 5th Edition |

Los caminos caseros (Bordes Imbuidos, Artefactos Iluminados, Modificaciones, Injertos de Segunda Generación)
tienen sus nombres en `lang/caminos-es.json` y `lang/caminos-en.json`.

## Formato

- Comillas «latinas»; adentro de ellas, “inglesas”. Diálogo con raya o entre «…».
- Signos de apertura ¿¡ siempre.
- Números: cifras para mecánica (dif. 2, 6 rondas, +1 Peligro); en letras para la prosa chica (tres viales,
  nueve años).
- Nombres de Málaga en castellano en las dos ediciones (Calle Larios, El Perchel, Gibralfaro).
