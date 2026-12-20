# La vara de calidad

El perfil de lo que es un texto bien hecho para este módulo, medido contra dos libros oficiales. Sirve para
calibrar al juez de texto y para que un revisor pueda decir «esto se parece (o no) a lo que hace una editorial
que sabe». Esta vara es un **perfil medido, no una colección de citas**: describe formatos, largos y hábitos con
palabras del proyecto.

Está escrita con Cazador: La Venganza 5ª (Nosolorol, castellano) y *Chicago by Night* (V5, inglés). Los números
de página son los **impresos** de cada libro (en el PDF de Nosolorol, la página del visor es la impresa + 2; en el
de *Chicago by Night*, + 1).

## 1. Qué es y cómo se usa

| Fuente | Para qué sirve acá | Para qué no |
|---|---|---|
| **Cazador: La Venganza 5ª (Nosolorol)** | Cómo se estructura una cacería, una escena y una crónica; cómo se presiona con Peligro, Desesperación y Piedras de Toque; cómo se escribe una tirada; el formato de un antagonista; **los términos en castellano**. | No es el tono ni la voz del módulo (ver §5). |
| ***Chicago by Night* (V5)** | Cómo se arma una entrada de PNJ y de lugar y cómo se presentan los ganchos al Narrador. | No es una guía de escritura de escenas: es un libro de ciudad. Sus largos son de libro de consulta, no de página de mesa. |

**La regla de la vara:** se consulta y se mide, **nunca se copia ni se cita al lector del módulo**. Nada de esto
aparece en una sala, una escena, una caja de lectura, un PNJ, un handout ni la guía del Narrador. El repo es
público y los dos libros tienen copyright: acá hay descripciones y números, con alguna frase corta como
referencia, y ninguna se reproduce en `content/`.

**Cómo se mide.** El juez de texto sigue su rúbrica (`~/.claude/skills/revision-texto/references/juez-texto.md`):
la vara no la cambia, le dice qué buscar en cada criterio (§4). Cuando un revisor dude entre dos versiones, que
pregunte qué haría el libro en ese punto y qué hizo el proyecto a propósito (§5).

**Qué leí.** El PDF de Nosolorol que está en `docs/` es una copia con huecos: en varias páginas faltan cuadros,
barras laterales y tramos enteros de texto (en la zona de Peligro y Desesperación faltan los niveles de Peligro y
la sección de Desesperanza; en la de dados, la escala de dificultades y el recuadro de resultados). Lo que sigue
usa lo que sí está; donde falta, lo digo.

- **Nosolorol** (páginas impresas): índice y lexicón (3, 10); la Caza (24-29); Piedras de Toque (56); reglas de
  tiradas, margen, fallo y conflictos (110-123); Peligro y Desesperación (125-128); Narración entera, salvo
  parte de 159-161 (131-158, 162-163); formato de los antagonistas y poderes (166-167); tres antagonistas
  completos y dos mini-cacerías (196-203); ganchos de las Organizaciones (241); hoja de personaje e índice
  (280-282).
- ***Chicago by Night*** (páginas impresas): índice (2-5); Elysia, el Rack, el Hive, el Pedway y el East Side
  con una taberna concreta (65-68); PNJ completos de Damien (88-91), Mercy Valdez (112-114) y el arranque de
  Nerissa Blackwater (115); fichas de lugar-lore Blacksite 24, The Blue Velvet y The Book of Nod (264-267);
  *Chicago Chronicles*, los ganchos de historia (297-302); y la aventura *The Sacrifice* (314-319).

## 2. Del básico de Cazador

### 2.1 Cómo se estructura

**La Caza (cacería).** El libro la parte en dos tareas que se alimentan entre sí: averiguar **quién es la presa y
qué quiere**, y averiguar **cómo lidiar con ella**; recién después se la enfrenta. La cuenta que da (p. 150) es
que **aproximadamente tres cuartas partes de una historia son investigar y prepararse**, y el resto es el
enfrentamiento. Esa parte previa se hace de preguntas que llevan a más preguntas (un vial de sangre que es casi
humana), de aliados que ayudan o traicionan, de debilidades que aparecen, de un nombre que se le pone a la presa
por lo que se descubrió. La confrontación es lo más tenso y letal, y llega con la célula ya con un plan y con
lo que está dispuesta a perder. Las complicaciones que recomienda para el tramo final: una traición, una decisión
en el momento (¿hace el sacrificio o se retira a reagruparse?) y descubrir que el monstruo no era el correcto.
Las etapas se pueden repetir en bucles, solaparse o dejarse como sandbox donde la verdad espera.

**La crónica** (131-158).
- **Comienzo, nudo, desenlace.** Empieza *in medias res*: un episodio provocador antes de abrir la interacción;
  se omite lo aburrido para llegar a los momentos que deciden. La variedad es una regla.
- **Antes de empezar:** el grupo fija los **Principios de la crónica** (pocas afirmaciones cortas de valores y
  atmósfera; el libro da ejemplos de tres líneas cada uno) y habla de **estilo de juego**: atmósfera (cómo
  encaran la historia los personajes y el Narrador), tono (cómo la presenta el Narrador), elementos (lo que se
  quiere y lo que se evita o se deja fuera de pantalla) e interacciones (si se permite conflicto entre
  jugadores). Hay herramientas de seguridad en el apéndice.
- **Los personajes son la trama.** Cada personaje, jugador o no, tiene una meta; el conflicto es el choque de
  metas y puede ser interno, externo, directo o indirecto. Cada interacción con un monstruo ilumina algo del
  Cazador: **los monstruos son espejos**.
- **Escenas y escenarios** (155-157): se diseña una **colección de información y experiencias**, no un guion
  lineal. Cada escena da un dato concreto, expone un elemento nuevo o propone una interacción; se piensa en la
  experiencia y la información más que en el lugar. Los escenarios se dejan sin definir del todo y se completan
  preguntando a los jugadores (una pregunta por jugador, respuestas cortas y abiertas). Un diagrama de nodos
  empuja a pensar varios caminos entre escenas.
- **Espacio para respirar:** hay que dar pausas entre conflictos (la Venganza es una guerra, pero las
  escaramuzas no son ubicuas) y descansos en la mesa; *el tiempo no espera a nadie* (el informante ya no está,
  la guarida se abandona).

### 2.2 Cómo se reparte la información

- **La información casi nunca está a favor de la célula.** La tensión es «¿hacemos lo suficiente?» contra
  «¿estamos tan preparados como creemos?», y obliga a elegir entre juntar más datos y actuar antes de que la presa
  reclame otra víctima.
- **La pregunta interesante no es si encuentran la pista sino cómo.** El Narrador sabe que la van a encontrar y
  decide dónde ponerla para que llegue en un momento dramático (p. 155).
- **Misterio con rarezas chicas:** pequeños picos de extrañeza en lo cotidiano (alguien que huele a carne
  podrida, el mismo gato en dos lugares), sin que cada uno tenga significado; los Cazadores deben parecer
  inestables si acusan a un transeúnte.
- **Las cifras no se muestran:** los rasgos de un antagonista son cortos a propósito y el Narrador los viste
  según la criatura; las mismas cifras pueden ser un monstruo o el otro.
- **Notas y herramientas visuales:** tablón de asesinatos, diagramas de flujo y de nodos, mapas mentales; los
  pasa en papel o en el VTT.

### 2.3 Cómo presiona: Peligro, Desesperación, Piedras de Toque

- **Peligro** (125-127). Registro que comparte toda la célula (igual que la Desesperación), y que **rara vez baja**
  durante una historia; se piensa como declaraciones de «si / cuando» para los eventos de la historia y como
  puntos de referencia. Sube por Extralimitación o por lo que pasa en la historia. Los antagonistas lo usan de
  vara: una reserva puede valer el doble del Peligro, o el Peligro puede ser la dificultad; un daño puede ser
  igual al Peligro. El libro recomienda ponerlo **visible en el centro de la mesa**, con ficha, vela o calavera.
  (Los niveles del Peligro no están en el PDF.)
- **Desesperación** (1 a 5, compartida). Cuando el Campo del Credo del personaje aplica a la tirada, se suman a
  la reserva tantos **dados de Desesperación** como su nivel. Cada «1» en esos dados es **Extralimitación**: la
  tirada sigue siendo una victoria, pero el Peligro sube 1 y el Cazador se reveló a la presa de un modo que sigue
  su Determinación. No se puede repetir esos dados con Fuerza de Voluntad. La **Desesperanza** es lo que pasa
  cuando se agota (la sección falta en el PDF; el sistema `wod5e` la nombra como estado que bloquea la
  Desesperación).
- **Piedras de Toque** (56): la gente que el Cazador valora por encima de todo, la razón de la Caza. Para el
  Narrador son la palanca más cara: se las usa como víctimas ligadas a un personaje; como ofertas que parecen
  una oportunidad y distancian (una invitación a una Organización que cambia la relación, p. 241); como cambios
  de actitud que obligan a mirar atrás. Una Piedra de Toque no es para siempre. Una regla simple del libro para
  los Deseos: si no toca algo o a alguien del Mapa de Relaciones, no sirve.
- **Sacrificio.** Lo que la célula considera un éxito suele costar algo: vidas, salud mental, relaciones,
  carrera, comodidad, a veces la humanidad. El Narrador reconoce el sacrificio y no frena la historia.

### 2.4 Agencia de los jugadores

- El Narrador es **cocreador, no director** («sin directores», 145): pregunta cómo reacciona el personaje, qué
  lo motiva, cómo entra, y evita que la mesa quede en «¿y ahora qué?».
- **Los jugadores y sus personajes mueven la historia** (147), y el Narrador los hace pesar: conecta a una
  víctima, una organización o una leyenda con algo de un personaje.
- **La tirada no detiene la acción.** Se tira solo cuando éxito o fallo cambian la historia o importa el margen;
  si la escena depende de entrar en la guarida y falla la cerradura, hay otra entrada o alguien abre la puerta.
  **Fallar hacia adelante** o **vencer a un costo**, y ante el éxito enorme, dar un detalle y seguir.
- **El mundo es dinámico, pero no es una trampa:** las consecuencias existen y se pueden leer.
- El Narrador **no pone diálogo en la boca de los jugadores** y no usa un defecto del habla de un PNJ para hacer
  reír.

### 2.5 Finales

- Cada final tiene costo. Entre los tipos que nombra: la **victoria pírrica** (se gana y el museo arde igual),
  la **victoria vacía** (se traicionaron los valores para ganar) y **ninguna victoria** (hubo que huir de algo
  superior o de una causa sin esperanza); también el que **planta la semilla de una secuela**.
- Preguntarse «¿y si esta criatura cambiase después de la historia?» alimenta lo que sigue; un personaje de la
  historia puede reaparecer como amenaza.
- La muerte de un PJ por un sacrificio se celebra como la decisión correcta y se para el juego un momento para
  hablar con el jugador; si fue un golpe de azar, quizás mejor cerrar la sesión.
- Se corta la sesión con una pregunta abierta; se aconseja una charla de descompresión después.

### 2.6 El formato del libro

**Ejemplo de escena o de juego.** Un bloque con el título «ejemplo» (los de las pp. 153-156 miden entre 130 y 330
palabras), en presente, sobre un personaje con nombre; la tirada se nombra en prosa; el bloque termina **con una
pregunta abierta** (¿ha sobrevivido?, ¿qué ocurrirá?). El ejemplo de las escenas de cafetería (156-157) toma tres escenas con **tres sabores** de la
misma situación en unas 120-150 palabras cada una, y en cada una dice qué quiere conseguir el Narrador con ella.

**Antagonista o mini-cacería** (pp. 166-203). Cada uno ocupa de 4 a 6 páginas con arte. Orden:

1. **Título y encabezado** (clase de monstruo).
2. **La historia de fondo** en prosa de periódico (rumor, un hecho concreto, un lugar real, nombres propios),
   300-600 palabras.
3. **Bloque de cifras** (cuatro líneas): *Dificultad general* con dos valores (el primero para derrotarlo en su
   capacidad más fuerte, el segundo para lo demás; ej. 4/2), *reservas estándar* (Físicos / Sociales /
   Mentales), *atributos secundarios* (Salud, Fuerza de Voluntad), *reservas excepcionales* (solo las que
   importan, con matiz entre paréntesis) y *notas / otros rasgos* (poderes en 100-250 palabras: qué hace, a qué
   se tira para resistirlo y qué cuesta).
4. **Metas y objetivos** (3-4 viñetas): qué quiere, con quién es especialmente duro, qué lo detiene.
5. **Apariencia** (un párrafo).
6. **En historias** o **Encuentros con...** (3-5 viñetas de 40-90 palabras): escenas armadas, cada una con su
   gancho y con una salida en uno o dos movimientos (p. ej. qué frase lo desarma).
7. **Peligros adicionales y víctimas**: otros actores y daño colateral.

El antagonista mínimo es una línea con descripción y un número de dificultad. El libro insiste en que las cifras
son cortas porque el color lo pone el Narrador.

### 2.7 Cómo escribe las tiradas

- **Reserva:** «Atributo + Habilidad» en el orden *Compostura + Subterfugio*, con los nombres de la hoja, y a
  veces entre paréntesis una especialización: *Pelea (Hacer Presa)*. La reserva puede crecer con dados de
  Desesperación o con una especialidad; se dice cuántos dados son cuando el ejemplo lo pide.
- **Dificultad:** es el **número de dados que tienen que dar éxito** (cada dado, 6 o más). Se escribe «a
  dificultad 4» o «dificultad 3»; la oposición se resuelve con una dificultad estática o una contienda. Antagonista
  de «dificultad general N/M».
- **Resultado:** la victoria se mide por **margen** (éxitos de más): sin margen, la pista; con tres, más rápido,
  sin que se note o con más datos. Un **fallo total** (ninguno) es el caso malo y el libro aconseja usarlo para
  complicar: **victoria a un costo** (ofrecerle al jugador perder el teléfono en la huida o recibir daño), **tomar
  la mitad** (resultado parcial) y reintentar si la circunstancia lo permite.
- **No tirar:** si el resultado es obvio o la tirada no hace la historia más interesante, no se tira.
- **En *Chicago by Night***, las tiradas van pegadas a la escena: «Inteligencia + Latrocinio (dificultad 4)»;
  los lugares dan modificadores fijos («+1 dado a toda tirada Social aquí»); cada acercamiento a un PNJ tiene
  tres salidas con tirada propia (sobornar, manipular, combatir). Pero muchas veces **no dice qué pasa si
  fallás**: acá el proyecto exige más (guía de estilo, «Reglas de juego»).

### 2.8 Los términos de la edición en castellano de Nosolorol

La columna «Proyecto hoy» sale de `docs/guia-de-estilo.md` y del sistema `wod5e` en castellano
(`systems/wod5e/lang/es`, que es la traducción que carga Foundry). «Libro» es lo que imprime Nosolorol.

| Inglés | Libro (Nosolorol) | Proyecto hoy | Coincide |
|---|---|---|---|
| Storyteller | Narrador | Narrador | sí |
| Hunter: The Reckoning 5th Ed. | Cazador: La Venganza 5ª edición | igual | sí |
| Cell | Célula (los miembros: «celi») | Célula | sí |
| Creed | Credo (Clandestino, Emprendedor, Fiel, Inquisitivo, Marcial) | Credo | sí |
| Drive | **Determinación** (Avaricia, Curiosidad, Envidia, Expiación, Juramento, Orgullo, Venganza) | Determinación (guía y ítem de `wod5e`); la etiqueta de `wod5e` de la sección Cazador dice **Motivación** | sí con el libro; **`wod5e` se contradice solo** |
| Touchstone | Piedra de Toque | Piedra de Toque (`wod5e`: «Piedras de toque», en minúscula) | sí (cuestión de mayúscula) |
| Desperation | Desesperación (registro 1-5; «dados de Desesperación») | Desesperación | sí |
| Despair | **Desesperanza** (también en la hoja) | Desesperanza | sí con el libro; **`wod5e` rotula Despair «Desesperación»** y usa «desesperanza» solo en los mensajes de fallo |
| Overreach | Extralimitación | Extralimitación | sí |
| Danger | Peligro | Peligro | sí |
| Edge | Facultad | Facultad | sí |
| Edge: Asset / Aptitude / Endowment | **Activo / Aptitud / Dote** | no figuran en la guía | **falta en el proyecto** |
| Edges con nombre (Arsenal, Ordnance, Library, Fleet, Global Access, Improvised Gear, Beast Whisperer, Drone Jockey, Artifact) | Arsenal, Artillería, Biblioteca, Flota, Acceso Global, Equipamiento Improvisado, Encantador de Bestias, Piloto de Drones, Artefacto | iguales en `wod5e` | sí |
| Sense / Thwart / Repel the Unnatural | Sentir / Frustrar / Repeler lo Antinatural | Sentir lo antinatural (guía) | sí |
| Perk | Beneficio | Beneficio en la guía; **«Mejora»** en el README y en 215 líneas de `content/` para los perks de los caminos | **no coincide dentro del proyecto** |
| Advantage | **Ventaja**, que es una categoría: Méritos, Trasfondos y Defectos | «Ventaja, Defecto» ↔ Advantage, Flaw | **no coincide** (en el libro, *Mérito* es el ítem y *Ventaja* el conjunto; `wod5e` traduce Merit como «Ventaja») |
| Merit | Mérito | no figura | falta |
| Flaw | Defecto | Defecto | sí |
| Background | Trasfondo (Aliados, Contactos, Criados, Estatus, Fama, Influencia, Máscara, Mentor, Piso Franco, Recursos) | casi no se usa | sin conflicto |
| Health / Willpower | Salud / Fuerza de Voluntad | igual | sí |
| Ambition / Desire / Redemption | Ambición / Deseo / Redención | igual en `wod5e` | sí |
| Chronicle Tenets | Principios de la crónica | no figura | falta |
| The Hunt / Quarry | **la Caza** (mayúscula) / **la presa** | «cacería» (3 usos) | matiz de nombre |
| Organization | Organización (con mayúscula), Coalición, RAI | no figura | sin conflicto |
| Roll / Test | tirada, prueba | tirada | sin conflicto |
| Dice pool | reserva de dados | reserva | sí |
| Difficulty | **Dificultad** = cantidad de éxitos; cada dado, 6 o más | un número (0 a 4, 5+ casi imposible) | sí; **el libro no nombra grados** en lo que se puede leer |
| Margin | margen | no figura | sin conflicto |
| Total failure | fallo total | no figura | sin conflicto |
| Win at a cost / Take half | vencer por un precio / tomar la mitad | no figuran | conviene usar los del libro |
| Impaired | Impedido | no figura | sin conflicto |
| Specialty | Especialidad | igual | sí |

**Atributos.** Fuerza, Destreza, Resistencia, Carisma, Manipulación, Compostura, Inteligencia, Astucia,
Resolución: iguales en libro, `wod5e` y guía. (La hoja del libro imprime «Resistecia», una errata; el índice dice
Resistencia.)

**Habilidades.** Armas de Fuego, Artesanía, Atletismo, Conducir, Latrocinio, Pelea, Pelea con Armas, Sigilo,
Supervivencia, Callejeo, Etiqueta, Interpretación, Intimidación, Liderazgo, Perspicacia, Persuasión, Subterfugio,
Trato con Animales, Academicismo, Consciencia, Finanzas, Investigación, Medicina, Ocultismo, Política,
Tecnología: iguales. **Una difiere:** el libro dice **Ciencias** y `wod5e` y la guía dicen **Ciencia**.

**Discrepancias a resolver** (las que importan para el revisor):

1. **Perk: Beneficio o Mejora.** El proyecto usa los dos. La guía y el sistema dicen Beneficio; el README y los
   caminos caseros dicen Mejora. Decidir cuál es el nombre visible y atar el glosario.
2. **Ciencia o Ciencias.** La guía obliga a que la etiqueta del botón diga lo mismo que la hoja de Foundry
   («Ciencia»); `content/` dice «Ciencias» en unas 24 líneas, igual que el libro. Hay que elegir: o se sigue la
   hoja o se cambia la hoja.
3. **Ventaja ↔ Advantage.** En el glosario inglés del proyecto, «Ventaja» figura como *Advantage*; en el sistema
   y en el libro el ítem es *Mérito*/*Merit* y «Ventaja» es el nombre del conjunto (en `wod5e`, del ítem).
4. **Desesperanza en `wod5e`.** El título de la sección Despair sale como «Desesperación», que es el mismo de
   Desperation. La guía y el libro dicen Desesperanza: se mantiene, pero el texto de la hoja puede confundir.
5. **Determinación y Motivación.** `wod5e` usa los dos nombres para Drive; el libro y la guía, Determinación.
6. **Activos, Aptitudes y Dotes** no están en la guía. Si un texto habla de «tipos de Facultad», que use esos.
7. **Presa y Caza.** El libro nombra a la presa y a la Caza; «cacería» es válido en castellano pero no es el
   término oficial.
8. **Grados de dificultad.** El PDF no trae la escala. Sin nombres oficiales, el proyecto mantiene números.

## 3. De *Chicago by Night*

### 3.1 Entrada de PNJ

Los PNJ de la ciudad ocupan de **tres a cuatro páginas con arte** (≈1.700 a 2.500 palabras con la ficha; cifras aproximadas, medidas por palabras de página menos lo que entra de la entrada vecina). Medidos:
Damien, el Sheriff, ≈1.900; Mercy Valdez, ≈1.700; Kevin Jackson, el Príncipe, ≈2.500; Horatio Ballard, ≈1.900;
cada uno con la ficha de unas 150-200 palabras al final. Orden de las secciones:

1. **Nombre, Epitafio** (una línea que lo resume) **y Cita** (una frase en su voz), clan.
2. **Máscara y aspecto** (*Mask and Mien*): 3 a 5 viñetas de 40-90 palabras con cómo se ve, cómo se disfraza.
3. **Días mortales** (*Mortal Days*): 1-2 párrafos de infancia y cómo se hizo, con un título propio por NPC.
4. **Noches (de inmortal)**: la historia de qué hizo desde entonces, con título propio.
5. **Planes y esquemas** (*Plots and Schemes*): 3-4 viñetas, cada una con **título corto de gancho** y 1-3
   frases de qué hace, con quién y por qué.
6. **Dominio y refugio**, **Siervos y herramientas**: lugares y gente concretos, con su valor.
7. **Relaciones con otros inmortales**: nombre y una palabra entre paréntesis («Admiración», «Matones», «Familia»)
   más una frase.
8. **Susurros** (*Whispers*): 3-5 rumores de una línea cada uno, con título; son ganchos de entrada para el
   Narrador, a veces falsos a propósito.
9. **Ficha**: motivos (**Ambición**, **Convicciones**, **Piedras de Toque** con nombre), atributos, habilidades.

**Voz.** Una **cita** corta por PNJ, y rasgos de comportamiento dentro de las viñetas (un tic, un hábito, una
costumbre, un disfraz); la voz no se transcribe en párrafos de diálogo.

**Motivos.** Las Piedras de Toque tienen nombre y relación («la nieta de su amigo»); la Ambición cabe en una
frase; las Convicciones son una regla vital. Los motivos y los planes se contradicen a propósito (Mercy quiere
sacar a su hermano y a la vez proteger el barrio).

**Ganchos.** Aparecen en tres lugares y con tres formas: los **planes** (qué quiere hacer), los **susurros**
(lo que se oye) y las **relaciones** (con quién choca). Nunca un párrafo de «ganchos» aparte.

### 3.2 Entrada de lugar

Hay tres escalas, todas con la misma lógica:

- **Zona** (el Rack, el Hive, el East Side): **≈350-600 palabras**. Qué es y de quién es, cómo cambió, qué se
  puede conseguir (alimentarse, información) y **un modificador de reglas por zona** («+1 dado a…», «−1 dado a…»)
  y el trato con la policía.
- **Lugar concreto** (una taberna de barrio, un pasaje subterráneo, un club): **180-350 palabras** (ejemplos
  medidos: una taberna de barrio, ≈200; el Pedway, ≈200; un club grande, ≈330). Dirección o ubicación, qué es de
  día y qué es de noche, quién lo usa, y casi siempre **una línea de efecto mecánico**.
- **Ficha de lugar o grupo con ventajas** (*loresheet*): una intro de 200-350 palabras y una lista de 5 niveles
  de lo que el lugar le da al que lo conoce. Medidos: Blacksite 24 ≈ 520; The Blue Velvet ≈ 570 (≈ 230 de
  historia y ≈ 330 de niveles); The Book of Nod ≈ 600.

El orden: **qué es y quién es dueño**, **historia en dos o tres hechos con fecha**, **quién va y qué se hace
ahí**, **qué da** (modificador o ventaja). La historia **tiene un misterio concreto** (quién es el dueño, qué le
pasó a la investigadora que casi lo descubre).

### 3.3 Cómo presenta los ganchos de historia

*Chicago Chronicles* (297-302) es una colección de **semillas** de 250 a 450 palabras. Cada una tiene el mismo
molde:

1. **Título**.
2. **Elenco**: PNJ con una palabra de qué hacen («ghoul fiel», «policía de ronda»).
3. **Qué pasó**: la situación, en pasado y con un detonante concreto (alguien quemó su propio edificio, un
   fledgling se descontroló), en 60-120 palabras.
4. **Qué podría pasar**: **tres o cuatro salidas** en viñetas, cada una con una consecuencia **mecánica o
   social** (pierde un punto de Estatus, gana un Aliado, aparece un Adversario).
5. **Foco de atributos**: qué tipo de tirada va a dominar (Social, Mental, Físico).

La aventura *The Sacrifice* añade: un **prólogo con documentos** que los personajes tienen que descifrar con una
tirada y una clave para el Narrador (los códigos y apodos del handout); escenas por **acercamiento** con
**tres opciones por escena** (sobornar, manipular, combatir) con su tirada, y **escenas cortas de exploración**
para cuando los jugadores se salen del plan.

## 4. Qué significa un 5 en este proyecto

Señales concretas que un juez puede buscar en una sala, una escena o una página de PNJ. Cada una sale del libro
y se ajusta al contrato de la guía de estilo.

### mesa
- **Cada tirada nombra su reserva con los nombres de la hoja, la dificultad y lo que da cada resultado**
  (éxito, éxito con margen, fallo): igual que el margen del libro. Un fallo sin consecuencia es un hueco;
  un fallo que complica o cobra un costo es un 5.
- El DM encuentra al abrir la escena **qué quiere conseguir el Narrador con ella** (el libro lo hace en cada
  escena de ejemplo): qué dato entrega, qué personaje aparece, qué decisión se pide.
- **Cada PNJ o criatura lleva** qué quiere, qué lo detiene y **cuándo se va o negocia**; los poderes dicen a qué
  se tira para resistirlos y qué cuesta.
- **Los números son cortos**: lo que importa para la mesa (dificultad general, un par de reservas excepcionales,
  un matiz entre paréntesis), no una ficha completa.
- **Dice qué pasa con el Peligro**: cuándo sube y qué pasa cuando llega a cierto nivel.
- **Una página de PNJ o de lugar entrega un gancho que se puede usar en la próxima media hora**, no solo
  ambientación.

### agencia
- **Tres salidas** donde el libro daría tres: dos que usan las Facultades, las habilidades o las Piedras de
  Toque de los PJ, y una que se paga (un costo, una huida, un aliado nuevo o un enemigo).
- **Un fallo que mueve la historia hacia adelante** (otra entrada, alguien abre la puerta, un testigo, el
  matón llega antes), no un «no pasa nada» ni un «la escena termina».
- **La pista se encuentra** y la escena dice **cómo y cuándo**; la pregunta es qué cuesta conseguirla.
- **Las decisiones tienen consecuencias visibles** que la mesa puede leer: la clínica reacciona, el informante
  no está, el Peligro sube.
- **El mundo no espera**: la escena dice qué cambia si la célula se demora.
- **Se pide una elección a la mesa** («¿lo siguen o se quedan?») en lugar de dar por hecho lo que harán.
- **El final de una escena o de un acto tiene costo** y la mesa lo sabe: victoria pírrica, victoria vacía o nada.

### voz
- Texto para el Narrador **directo, corto y de colega** (el libro se dirige al Narrador como a un par; la guía
  fija el voseo).
- **Un PNJ con una frase y un hábito** (cita y rasgo de comportamiento) que se repiten en toda la crónica.
- **Una caja de lectura sensorial** que termina con una pregunta abierta o una acción pendiente y que no dice
  qué sienten los PJ: el libro lo hace en sus ejemplos de juego, y es lo que el proyecto decide diferente
  (ver §5).

### tono
- **Detalle concreto y propio** en lugar de adjetivo: lo que el libro llama rarezas chicas en lo cotidiano; el
  guardia que mira dos veces, la taza que no es de nadie.
- **El costo humano tiene nombre**: la Piedra de Toque que aparece en la sala, la persona sentada en el banco.
- **El monstruo aparece poco** y cuando aparece pesa; la amenaza es una organización antes que una criatura
  (como las Organizaciones del libro, que son empresas y ministerios).
- Un cambio de tono (humor de PNJ, respiro) es **a propósito** y está dicho.

### ritmo
- **Tres cuartas partes de investigar y preparar**, un tramo final tenso, y **respiros** entre conflictos: el
  acto no es una sucesión de peleas.
- **Cada escena entrega un dato, una complicación o una decisión** (el libro dice que cada escena da una de
  esas cosas); una escena que no da ninguna sobra.
- **Revelaciones dosificadas**: la presa aparece por rastros antes que por su cara.
- **Más largo lo que importa**: las páginas de PNJ clave y de la escena central son más largas que las de
  paso; el libro hace lo mismo con los PNJ principales (cuatro páginas) y las semillas menores (un tercio de
  página).

### coherencia
- **Los nombres de las reglas** son los del glosario (§2.8) y el mismo término se usa siempre para la misma cosa.
- **Peligro y Desesperación** se tratan como lo que son: registros compartidos de la célula, no de un
  personaje.
- **Un mismo PNJ** quiere lo mismo en la sala, en la crónica y en `pnjs.json`.
- **Las Piedras de Toque son las que escribieron los jugadores** (canon, 2026-11-30), no las de las plantillas.
- **Los hechos del canon** (`historia/canon.md`) mandan sobre la vara: si el libro haría otra cosa, gana el
  canon.

## 5. Qué no copiamos de la vara

| El libro hace | El proyecto decidió | Por qué |
|---|---|---|
| Habla al Narrador de **tú** (castellano de España) | **Voseo rioplatense**, nunca tú ni usted | Guía de estilo, «Voz» |
| Pide **describir con emoción** («con sentimiento») y da como ejemplo una escena que dice lo que siente el personaje | Cajas `:::leer` **sensoriales**, en plural, que **no dicen lo que sienten** los PJ y terminan abiertas | El miedo se construye con detalle, no con adjetivo; los jugadores deciden qué sienten |
| Tono de **gótico-punk**, acción y bastante humor negro en la mesa, incluso por boca del Narrador | **Horror urbano y corporativo**; humor solo de los personajes, nunca del texto | `docs/guia-de-estilo.md`, «Tono» |
| Es un **libro de reglas y de ambientación**, con jerga, tacos y chistes del autor | Un módulo de mesa: el texto para el Narrador es información, no ensayo | Voz del módulo |
| Pide dejar los **escenarios sin definir del todo** y completarlos preguntando a los jugadores | Las **salas se escriben por completo** (caja de lectura, «Qué hay», «Qué pasa», «Para el Narrador»); la agencia entra por las salidas previstas, no por dejar la sala en blanco | Un módulo de Foundry con planos; el Narrador necesita encontrar todo en la página |
| Las tiradas de ejemplo **no siempre dicen qué pasa si fallás** | **Toda tirada con su dificultad y lo que da cada resultado**; un fallo sin resultado es un hueco | Guía de estilo, «Voz» |
| Los PNJ de *Chicago* ocupan 3-4 páginas con historia vital, ficha de vampiro, jerga de clanes | Páginas de 150-350 palabras y fichas en `pnjs.json`; el PNJ habla con su registro (rioplatense, español de España o inglés) | `docs/guia-de-estilo.md`, «Cómo hablan los PNJ» y «Extensión» |
| Un **bestiario variado** (hombres lobo, fantasmas, magos, vampiros) como presas | Una empresa que caza y un vampiro que pesa por escaso. Los poderes de los PJ son **caseros** (Bordes Imbuidos, Artefactos Iluminados, Modificaciones, Injertos) | `historia/canon.md` |
| Las **Organizaciones** del libro (Coalición, Arcanum, Monstruo-X…) | Somnia Biotech y sus financistas; Orpheus aparece solo como pasado de la Dra. Salas, sin el elenco de Organizaciones | Canon |
| Las **reglas de Peligro y Desesperación del libro** | Los usa con `wod5e` y los suma con +1 Peligro por visita a un punto marcado y por usar el DNI real; los caminos tienen su propio coste (Quemar la Chispa, Sobrecarga, Desgarro) | README y guía |
| **Cualquier texto, nombre o escena** de los dos libros | **Nada**. La vara se consulta y se mide, no se copia ni se cita al lector | §1 |
| La **estructura en Principios de la crónica** (mesa y jugadores deciden el tono antes) | El tono ya está fijado por el proyecto: horror urbano y corporativo | Guía de estilo |
| Los **nombres propios de Chicago, los clanes y las Organizaciones** de los dos libros | Málaga, en castellano, y sus PNJ propios | `TRADUCCION.md` |

## 6. Para el juez: cómo usar esta vara sin copiarla

1. Si un texto cumple lo que describe §4, ese criterio puntúa alto aunque no se parezca al libro; **el libro no
   es el modelo de redacción, es el modelo de qué información trae una página**.
2. Si un texto **imita al libro en algo de §5** (tú, caja con emociones, humor del texto, tono gótico-punk), eso
   es un defecto de `VOZ` o `TONO`, no un acierto.
3. Un **término** que se aparta del glosario de §2.8 es un defecto de `CLARIDAD` o `CONTRADICCION` según
   afecte al botón o a la ficha.
4. Cuando la vara y el canon choquen, **gana el canon**.
