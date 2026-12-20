# Brief: A2

5 páginas, ~3829 palabras, en el orden en que se leen. Todas están en `texto.md`.

## Qué tiene que lograr

**Acto 2: La Vigilia.** El tramo largo de la crónica *Somnia Biotech* (dos a cuatro sesiones), para la célula de cuatro cazadores recién hechos (el Guardia, el Informático, el Doctorando, el Limpiador) que dijo que sí a la Pregunta de Elías, o que volvió empujada por la presión de Somnia. Sistema: Cazador: La Venganza 5ª (wod5e). Málaga, con el piso de Elías en Huelin como base.

**Función en la crónica.** Es la preparación del asalto y la mitad sandbox de la crónica. Tiene que:
- dar escenas modulares que la mesa elige en el orden que quiera (seguir a la Dra. Salas a su laboratorio satélite, el durmiente dado de alta, los viales de la heladera, la capilla del convento de día, y lo que la ciudad ofrezca), cada una con lo que se tira, lo que se gana y lo que cuesta;
- mover la presión: Somnia aprieta a las Piedras de Toque, el reloj de la Vigilia (4 noches hasta la próxima transferencia a continuidad) corre solo cuando la célula sale, y el Peligro sube cuando se dejan ver;
- hacer que cada cazador toque las Tres Puertas (Fe, Método, Carne) por lo que elige, sin que las balizas decidan el final;
- terminar en el Plan (Encrucijada II): cómo bajan a la cripta, con qué y con qué plan para el amanecer, que decide cómo se juega el Acto 3.

**Tono.** Horror urbano de investigación: Málaga de turistas por delante y polígonos por detrás, una empresa que usa bancos, policía y autos negros. La amenaza está siempre a la vista, y casi nunca toca.

**Qué tiene que sentir la mesa.** Que tiene el control de qué hace y en qué orden, que cada noche que sale cuesta algo, y que llega al Plan con piezas que consiguió ella. Que el tiempo se acaba aunque nadie lo diga.

**Qué se juzga.** La página del Acto 2 en la crónica (`content/cronica/04-acto-2.md`), la página de la ciudad que sirve de mapa de la Vigilia (`content/malaga/00-malaga.md`) y las tres calles donde pasan sus escenas principales: la torre del laboratorio satélite en Martiricos (`content/sectores/martiricos-laboratorio.md`), el convento de la calle Gaona (`content/sectores/convento-gaona.md`) y el garaje de la célula de Huelin (`content/sectores/huelin-garaje.md`). Los interiores (el laboratorio satélite, el convento por dentro, la comisaría) y los lugares sueltos de Málaga se juzgan aparte.

## Contexto (leelo antes del texto)

- `contexto-1.md`: copia de `docs/guia-de-estilo.md`
- `contexto-2.md`: copia de `historia/canon.md`
- `contexto-3.md`: copia de `docs/vara.md`
- `contexto-4.md`: copia de `content/cronica/00-vision-general.md`
- `contexto-5.md`: copia de `content/cronica/07-dramatis-personae.md`
- `contexto-6.md`: copia de `content/cronica/02-interludio.md`

## Decisiones del proyecto (no se penalizan)

Decisiones del proyecto *Del Velo a la Vigilia* que el juez no penaliza (valen para todas las unidades):

- **Sistema.** Cazador: La Venganza 5ª (wod5e), no Pathfinder. Donde la rúbrica dice «CD y grados», acá es
  **dificultad y qué da cada resultado** (éxito, fallo y, si importa, crítico); donde dice «criatura», es un PNJ o
  monstruo con su motivo y su salida. No hay niveles ni XP: la presión la llevan el Peligro de la Célula, la
  Desesperación y las Piedras de Toque.
- **Marcado de Foundry.** Se convierte en botones y enlaces y no se penaliza: `@tirada{ruta|dif|etiqueta}` (botón
  de tirada que muestra la etiqueta), `⚑{fe|metodo|carne|+N|motivo}` (botón que mueve una baliza oculta),
  `@npc{id|texto}`, `@item{id|texto}`, `@vehiculo{id|texto}` (enlaces a fichas), `{sala: …}` en el encabezado de
  cada sala (engancha el pin del mapa), las líneas `tokens:` (PNJ puestos en el mapa; «(oculto)» = el Narrador lo
  revela) y las cajas `:::leer`.
- **Las balizas no deciden el final.** Registran qué puertas tocó cada cazador; en el Epílogo cada jugador elige
  su camino. Que una página dé una baliza por una acción no es un riel.
- **Los oficios de las plantillas** (guardia, informático, becario, limpiador) son canon y la crónica reparte
  papeles por oficio. Los trasfondos y Piedras de Toque de los jugadores están reescribiéndose: que la página use
  los de las plantillas no es un defecto.
- **El Acto 1 es un prólogo con salida fija:** la cadena del muelle no se rompe a tiempo y Elías entra con fuego.
  Es una decisión de diseño: lo que se juzga es si dentro de esa noche hay decisiones reales y si cada sala da
  algo que hacer, no que exista ese final.
- **Registro de los PNJ.** Elías, Marcos y la Dra. Salas hablan rioplatense («pibes»); la gente de Málaga de fuera
  de Somnia habla castellano de España. El texto para el Narrador va con voseo.
- **Las reglas de adaptación.** «Convicción» y «Aguante» no existen en Cazador 5ª y se tiran con Ocultismo y
  Atletismo; las etiquetas de tirada usan los nombres de la hoja de Foundry.
- **Lo que revisa la capa automática** (ortografía, comillas, extensión en palabras, rutas y etiquetas de tirada,
  balizas, referencias, paridad de idiomas) no se marca como defecto salvo que afecte el uso en la mesa.
- **Lo que está en otras páginas del módulo** (otros actos, las fichas de PNJ, *Dramatis personae*, otros
  interiores) queda fuera de la unidad: que una página remita a otra no es un hueco. Sí lo es que falte algo que
  esta página promete o que sólo esta página puede dar.
- **La vara de calidad** (`docs/vara.md`, si está en el contexto) se usa para saber cómo se ve un 5; no se le
  exige al módulo que la imite donde el proyecto decidió distinto.
- **Los handouts** (el monólogo de Elías) se leen enteros en voz alta: no se les aplica la extensión ni las
  reglas de las cajas `:::leer` (pueden hablar en primera persona y explicar). Sí se juzga si suenan a Elías y si
  sirven en la mesa.

## Páginas

- `content/cronica/04-acto-2.md` (1828 palabras)
- `content/malaga/00-malaga.md` (737 palabras)
- `content/sectores/martiricos-laboratorio.md` (472 palabras)
- `content/sectores/convento-gaona.md` (404 palabras)
- `content/sectores/huelin-garaje.md` (388 palabras)
