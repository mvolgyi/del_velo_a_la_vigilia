# Revisión de texto

Calidad del texto en capas, de la más barata a la más cara. La barata corre siempre. Es el mismo esquema que
*La Cruzada Escarlata*, adaptado al sistema `wod5e` y al formato de este módulo.

| Capa | Qué | Estado |
|---|---|---|
| 1. Controles automáticos | `npm run texto`: lengua (LanguageTool local), reglas de la casa, plantilla, mecánica de tiradas y balizas, referencias, canon, idiomas | **hecha** (2026-12-20) |
| 2. Jueces de texto | dos jueces Sonnet por unidad (Acto 1, Interludio, Acto 2, Acto 3, Epílogo, salas), rúbrica fija de 6 criterios, compuerta y comparación de a pares | piloto con el Acto 1 (2026-12-20) |
| 3. La crónica entera | extracción por unidad, cruce de pistas (regla de las tres pistas), ramas, hechos y promesas, y verificación | pendiente |
| 4. Recorrido del Narrador | tres células simuladas (prolija, tentada, torpe) juegan en orden; dónde el Narrador tendría que inventar | pendiente |

Las capas 2 a 4 se corren con la skill `revision-texto` (`~/.claude/skills/revision-texto`). Voz: skill
`voz-del-modulo` y `docs/guia-de-estilo.md`. Canon: `historia/canon.md`.

## Capa 1: `npm run texto`

```
npm run texto                                    # todo, castellano e inglés, con LanguageTool (~20 s)
node tools/texto/revisar.mjs --sin-lt            # sin LanguageTool (menos de 1 s)
node tools/texto/revisar.mjs --idioma es         # sólo un idioma
node tools/texto/revisar.mjs content/salas/cripta.md content/en/salas/cripta.md   # sólo esos archivos
node tools/texto/revisar.mjs --etiqueta antes-de-x                                # carpeta de salida con nombre
node tools/texto/revisar.mjs --estricto          # sale con 1 si hay errores
```

`npm run texto` corre `tools/texto/revisar.mjs` y después `tools/verificar-traduccion.mjs` (paridad de
`content/` con `content/en/`, huellas y glosario).

Salida: `revision/texto/<etiqueta>/informe.md` (por regla y por archivo, con línea) y `hallazgos.json`; cada
corrida completa suma una línea a `revision/texto/historial.jsonl`.

LanguageTool 6.6 corre local en `~/dev-tools/LanguageTool-6.6` con el Java de `~/dev-tools/jdk-17…` (nada sale
de la máquina). El script lo arranca solo en el puerto 8081 si no está corriendo. Castellano con `es-AR`, que
acepta el voseo; inglés con `en-US`. Revisa los Markdown de `content/` y `content/en/`, los textos de los JSON
(PNJ, plantillas, Arsenal, caminos, estados, vehículos, lugares; los mismos campos que se traducen) y
`lang/*.json`.

| Grupo | Reglas | Severidad |
|---|---|---|
| Lengua | ortografía y gramática de LanguageTool, con el diccionario del proyecto | error / aviso |
| Casa | `SIGNO_APERTURA` (¿? ¡!), `TUTEO` y `VOSOTROS` en el texto para el Narrador (los diálogos no cuentan), `DIRECTOR` («deberá»), `COMILLAS_RECTAS`, `TERMINO_INGLES` (Danger, Edge, Perk… dentro del castellano), `TERMINO_CASTELLANO` (Peligro, Narrador, baliza… dentro del inglés), `CITA_VARA` | error / aviso |
| Plantilla | `PLANTILLA_BLOQUE` (Qué hay / Qué pasa / Para el Narrador, y los de manzanas y lugares), `PLANTILLA_ETIQUETA` (la misma etiqueta escrita de otra forma), `EXTENSION` por tipo, `LEER_EXTENSION`, `LEER_PERSONA`, `LEER_DECIDE`, `LEER_MECANICA` | error / aviso |
| Mecánica | `TIRADA_RUTA` (clave que no existe en wod5e), `TIRADA_ETIQUETA` (la etiqueta no dice lo que tira el botón, con los nombres de la hoja), `TIRADA_DIF` (la etiqueta dice otra dificultad, o fuera de 0–5), `TIRADA_FORMATO`, `BALIZA_FORMATO` | error / aviso |
| Referencias | `REF_ROTA` (@npc, @item, @vehiculo), `TOKEN_ROTO` (líneas tokens:), `SALA_PLANO` ({sala:} que no está en el plano) | error |
| Canon | `NOMBRE_VARIANTE`: un nombre propio que aparece 1–2 veces escrito casi igual que uno frecuente | error / aviso |
| Idiomas | `LANG_FALTA`, `LANG_MARCADORES`, `LANG_SIN_TRADUCIR` en `lang/es.json` y `lang/en.json` | error / aviso |

**Falsos positivos.** Si una regla falla en todo el corpus, se baja de severidad o se desactiva en
`tools/texto/config.json`, siempre con el motivo. Un hallazgo puntual revisado a mano va a
`tools/texto/excepciones.json`. Una palabra correcta que LanguageTool no conoce va a
`tools/texto/diccionario.txt`. Los nombres propios que aparecen dos o más veces y los nombres de los PNJ se
agregan solos.

**Regla de trabajo.** Ningún texto nuevo se da por terminado con errores de la capa 1. Los avisos se miran y,
si se dejan, se dice por qué. Si cambiás el castellano de un archivo que ya tiene traducción, la traducción
queda desactualizada: corregí el inglés y poné al día su huella (`npm run traducir`, o a mano si el sentido no
cambió).

### Nota base (2026-12-20: 110 páginas en dos idiomas, ~81 000 palabras)

Primera corrida sin calibrar: **474 errores**. Después de calibrar y corregir: **7 errores, 498 avisos, 262
info**.

**Lo que encontró y se corrigió:**
- **Tiradas.** 28 etiquetas que no decían lo que tiraba el botón: una misma habilidad con tres nombres
  (Consciencia, Alerta, Atención), «Erudición» por Academicismo, «Conducción» por Conducir, etiquetas que
  nombraban sólo la habilidad («Sigilo» para Destreza + Sigilo), «Convicción» y «Aguante» (que en Cazador 5ª no
  existen) y una con dos habilidades alternativas. Ahora usan los nombres de la hoja de Foundry.
- **Inglés dentro del castellano.** «Despair» 22 veces (ahora «Desesperanza»), y «tracker», «journal», «slot»,
  «bio», «lockpicks», «gadget», «cyborg», «org» en las reglas; «journals» en cuatro cadenas de `lang/es.json`.
- **Castellano dentro del inglés.** El nombre del módulo en el chat («Del Velo a la Vigilia» → «From Veil to
  Vigil») y el título del compendio de importación.
- **Edición en inglés, etiquetas.** Las de las salas y manzanas escritas de cinco formas («What's here.»,
  «What’s Here.»…) y el título «Qué se consigue» de los lugares traducido de seis. Unificadas.
- **Lengua.** «Los perde» → «Los pierde»; «y Inteligencia» → «e Inteligencia» (2); «o "olvidarlo"» →
  «u «olvidarlo»»; «detrás suyo» → «detrás de él»; unas comillas que faltaban en los dos idiomas («estamos a
  salvo, seguí a este»); en inglés, «riverside», «backstreet» (3), «Škoda» y «a logbook of security rounds».

**Lo que queda:**
- **7 errores de `EXTENSION`.** Salas de la comisaría por dentro (G7, G11, G16 y su traducción) con 53 a 74
  palabras, menos de la mitad de lo que pide una sala. Piden escribir, no corregir.
- **Avisos que se dejan por ahora:**
  - 140 `COMILLAS_RECTAS`: el corpus usa comillas rectas para palabras con sentido especial («"durmientes"»);
    la guía pide «latinas». Se pueden pasar en bloque, revisando a mano los que están adentro de HTML.
  - 36 `PLANTILLA_BLOQUE` y 24 `EXTENSION` (aviso): la comisaría y el laboratorio satélite, escritos más tarde
    y más flacos que el resto, con salas sin «Para el Narrador».
  - 30 `LEER_EXTENSION`: cajas de lectura cortas, casi todas de esos dos interiores.
  - El resto son avisos de puntuación y espacios de LanguageTool, para mirar de a uno.

### Interiores reescritos (2026-12-20): 7 → 0 errores

La comisaría por dentro (G1–G16) y el laboratorio satélite (F1–F12), en los dos idiomas, reescritos por dos
agentes Sonnet con el contrato `revision/salas/contrato.md` e integrados a mano (los hechos nuevos están en
`historia/canon.md`). Todas las salas tienen sus tres bloques y entre 150 y 370 palabras; las cajas de lectura,
entre 40 y 120. Resultado en todo el corpus: **0 errores, 397 avisos** (`revision/texto/salas-2026-12-20/`).
Los avisos de plantilla y extensión bajaron a 0; quedan los de comillas rectas y los de puntuación de
LanguageTool.

**Calibración.** Las palabras que LanguageTool no conocía y son correctas (jerga de Cazador y de la mesa
virtual, rioplatense de la voz del Narrador, color local de Málaga en la edición inglesa) van en el
diccionario. «haz» salió de la lista de tuteo: en este corpus es «haz de luz». Once falsos positivos de
LanguageTool en inglés, revisados a mano, están en las excepciones.

## Capa 2: el juez de texto

Protocolo, rúbrica, compuerta y prompts: skill `revision-texto`, `references/juez-texto.md` (con la sección «Otros
sistemas»: en el prompt sólo cambia el nombre del sistema). Las fuentes de cada unidad van en
`revision/juez-texto/fuentes/`:
- `decisiones.md`: lo que no se penaliza, para todas las unidades. Traduce la rúbrica de pf2e a Cazador: «CD y
  grados» pasa a ser dificultad y qué da cada resultado; no hay XP ni niveles.
- `intencion-<unidad>.md`: qué tiene que lograr la unidad, su tono y qué tiene que sentir la mesa.

Contexto de los jueces: `docs/guia-de-estilo.md`, `historia/canon.md`, `docs/vara.md` (la vara medida: el básico
de Cazador y *Chicago by Night*), la visión general y *Dramatis personae*.

### Nota base: Acto 1 (2026-12-20)

**5,88, no pasa.** Mesa 3, agencia 3, voz 3, tono 4, ritmo 3, coherencia 3; los dos jueces dieron los mismos
seis números. 29 defectos, 7 vistos por los dos. Unidad: `cronica/01-acto-1.md`, `salas/somnia-planta-nueva.md`
y `sectores/somnia-carreteria.md` (`revision/juez-texto/base-2026-12-20/A1/veredicto.md`). Uno de los jueces no
leyó la vara.

Los acordados (verificados contra el texto):
- **A · La persecución no tiene reglas.** Es el corazón del acto y es un párrafo de ambiente: no dice cuánto
  dura, qué es un «turno», qué pasa si Marcos alcanza a alguien o si lo atacan, ni por qué no los mata.
- **A · No hay «Después».** No dice cómo suben al Seat de Elías ni qué pasa si se niegan, se separan o llaman a
  la policía. En el mismo grupo, uno de los jueces marcó que nadie resuelve los celulares ni el 112, que la mesa
  va a probar en los primeros diez minutos.
- **B · Las llaves.** La A6 dice «la única llave física de cilindro del edificio» y la A8 tiene otra.
- **B · La salida a Carretería.** El ghoul y los matones de la calle no tienen qué hacer cuando la célula sale;
  la A1 habla de un estacionamiento que la calle no tiene.
- **B · La caja del Velo** dice lo que piensa Marcos y los oficios de los PJ, y cierra con una explicación en
  lugar de un gesto.
- **B · La voz de la página del acto.** Está en tercera persona y comenta la escena en lugar de decirle al
  Narrador qué hacer.
- **B · La tirada del Velo, dos veces** (en el acto y en la A11), con balizas en los dos lugares.

De un solo juez, verificado y real: **A · la geografía de la huida no cierra** (la A11 tiene una puerta al muelle
que la A13 no tiene).

**Antes de arreglar:** tres decisiones de canon que el texto no tiene y los arreglos necesitan (cómo funcionan
los celulares adentro, qué hace Marcos si alcanza a alguien, qué hacen el ghoul y los matones en la calle).

### Primer arreglo: Acto 1 (2026-12-20)

Tres arreglos de gusto (la página del acto reescrita en voz del Narrador, con la caja del Velo nueva; «La
persecución» con un contador de ventaja de 0 a 4; «Después», con el coche de Elías, los celulares y el 112)
más los objetivos (llaves, puerta de emergencia del pasillo de cristal al muelle, tirada del Velo en un solo
lugar, la calle de Carretería, el folleto sin voseo, el fuego que frena y la bengala que quema). Los hechos
nuevos están en `historia/canon.md`, «La noche del apagón».

- **De a pares:** B mejor, fuerza 3 + 3 (`revision/juez-texto/par-arreglo1-2026-12-20/A1`).
- **Nota:** **7,0, pasa justo** (jueces 6,6 y 7,38; mesa 3,5, agencia 3,5, voz 4, tono 4, ritmo 4, coherencia
  3,5). Ningún A; 34 defectos, 5 acordados (`revision/juez-texto/arreglo1-2026-12-20/A1/veredicto.md`).

Los acordados que quedan (B): qué pasa cuando la persecución termina por el segundo alcance; la consola de A6 y
la tarjeta del médico frente a un lector del ala que sigue en verde; el reloj de los monitores que promete la
apertura del Doctorando y nadie cobra; el bidón de Elías, que nunca se usa; los voluntarios sin nombre. De un
solo juez, verificados y causados por el arreglo: la llave de la consola de recepción no sirve donde está (la
consola queda detrás de la puerta que abre); el contador se anula solo (esconderse o usar el extintor cuesta un
turno y devuelve uno) y no dice si un turno es por PJ o por grupo; armar un molotov es un turno en el acto y dos
en A8; la apertura del Limpiador oye el rezo sin la tirada que pide A14.

### Segundo arreglo: Acto 1 (2026-12-20)

Los cuatro errores que había metido el primer arreglo (la llave, la economía de turnos, el molotov, el rezo
del Limpiador) y los acordados: el segundo alcance (Marcos se lleva un rehén al muelle), el lector del ala y
la consola, los monitores sin batería con los durmientes vivos, el bidón (una línea de fuego), los voluntarios
con nombre (Carmen Fajardo Gil, Antonio Ruiz Medina, Iván Sotelo Ramos). Además, qué da el fallo en cada tirada
de información, «¿Y si salen todos por el vidrio?» y dónde está Marcos durante la huida. Hechos nuevos en el
canon, «Segunda pasada».

- **De a pares contra el primer arreglo:** B mejor, fuerza 3 + 2 (`par-arreglo2-2026-12-20`).
- **Nota:** **7,56, pasa** (jueces 7,4 y 7,75; todo 4 salvo coherencia 3,5). Ningún A; 30 defectos, 3
  acordados (`arreglo2-2026-12-20/A1/veredicto.md`).

Uno de un solo juez era objetivo y se arregló después, sin volver a juzgar: atrincherarse tres turnos chocaba
con «cada turno baja la ventaja» (ahora, encerrados, la ventaja no se mueve). Quedan, acordados: el tope de
atrincherarse (ya arreglado), la cadena del muelle (cuántos intentos y quién tira) y el PJ que salió solo por el
hall, que no tiene nada que hacer durante el clímax.

**Lo aprendido en el piloto.** La rúbrica traducida a Cazador funciona: dos jueces dieron los mismos números en
la base y se separaron menos de un punto después. Los arreglos de reglas meten errores de reglas: cada número
nuevo (turnos, ventaja, Peligro) se cruza con todas las salas que lo usan antes de juzgar. Un juez de a pares
puede leer sólo el diff: el prompt lo permite y no cambió el resultado.

### Nota base: Interludio (2026-12-20)

**5,5, no pasa.** Los seis criterios en 3; los dos jueces dieron los mismos números. 31 defectos, 12 vistos por
los dos. Unidad: `cronica/02-interludio.md`, el handout `03-interludio-monologo-de-elias.md`,
`salas/piso-de-elias.md` (C1–C6) y `sectores/huelin-plaza.md` (`revision/juez-texto/base-2026-12-20/INT/`).
Antes de juzgar se agregó a las decisiones que el handout se lee entero y no sigue las reglas de las cajas, y se
corrigió la visión general («cada personaje recibe su destino» → cada jugador elige su camino).

Acordados (verificados contra el texto):
- **A · La Pregunta no tiene salidas.** «¿Volverían a entrar?» cierra la sesión y no dice qué hace Elías con un
  sí, un no, una duda o una mesa dividida, ni cómo se pasa al Acto 2.
- **A · Dos de las Tres Puertas no se tocan.** Solo la Carne (los viales) tiene un gesto con baliza; el cuaderno
  de Mara y lo que Elías cuenta de los Heraldos no tienen tirada, baliza ni consecuencia.
- **A · El Compuesto A sin mecánica** (MECANICA, no bloquea sola): +2 Carne y «fiebre violenta», sin tirada,
  costo ni duración.
- **B · Contradicciones:** el handout ofrece las puertas una por una mientras la página dice «sin cartel», y
  Elías señala desde el living una heladera que está en la cocina; la Custodia de sal de C2 frente a «fuego y
  sol»; el crucifijo de C3, al derecho en la caja y dado vuelta en «Qué hay»; la foto de C5 con cinco caras
  más Elías para «cuatro amigos»; Elías sale «a las seis» en la plaza y la vecina dice que no sale de día.
- **B · Huecos:** la página promete que Elías explica cómo se mueve un vampiro y el handout no lo hace; C1 no
  separa llegar con Elías de llegar con el papel (que no dice lo de golpear tres veces); las tiradas de la plaza
  no dicen qué dan ni qué pasa al fallar.
- **B · Riel:** la página da por hecho cómo responden el Informático y el Limpiador a la Pregunta.
- **B · Tono:** el handout se apoya en adjetivos que la guía prohíbe («obsesión enfermiza», «calma aterradora»)
  y narra lo que Elías piensa.

### Primer arreglo: Interludio (2026-12-20)

Tres arreglos de gusto: la página reescrita en voz del Narrador (llegada con Elías o con el papel, «Lo que sabe
Elías», la noche en el piso, la Pregunta al amanecer con su caja y sus ramas, «Después» con la presión de
Somnia); las Tres Puertas que se tocan (estudiar el cuaderno de Mara, +1 Método; escuchar a Elías hablar de los
Heraldos, +1 Fe) y las reglas del Compuesto A; el monólogo reescrito (sin adjetivos prohibidos, nombra las
puertas sin ofrecerlas, explica cómo son los vampiros, termina en la ventana). Objetivos: la Custodia de sal,
el crucifijo, la foto de cinco, las salidas de Elías, la bengala de carretera, las tiradas de la plaza y del
baño con su fallo. Hechos nuevos en el canon, «El Interludio».

- **De a pares:** B mejor, fuerza 3 + 3 (`par-arreglo1-2026-12-20/INT`).
- **Nota:** **7,19, pasa** (jueces 7,4 y 7,0; ritmo 3, coherencia 3,5, el resto 4). Ningún A; 28 defectos, 5
  acordados (`arreglo1-2026-12-20/INT/veredicto.md`).

Arreglados después, sin volver a juzgar (objetivos): la foto de Salas en el corcho contra «no sabe nada de
Salas», el motor que se va en la caja de la Pregunta contra el sedán que sigue ahí, el espejo del baño (qué es
y para qué sirve) y las dos bengalas del ropero. Quedan acordados, de gusto: la historia de los Heraldos que
da la baliza de Fe es una sola frase; los tres amigos muertos de Elías no tienen nombre ni muerte; la noche en
el piso no tiene ningún suceso que suba la tensión.

### Nota base: Acto 2 (2026-12-20)

El Acto 2 es un sandbox repartido por la ciudad: se juzga en varias unidades. La primera, **A2**: la página del
acto, la página de Málaga (el mapa de la Vigilia) y las tres calles de sus escenas principales (Martiricos,
Gaona, el garaje de Huelin), 2 557 palabras. Los interiores (laboratorio satélite, convento, comisaría) y los
lugares sueltos, aparte.

**5,5, no pasa.** Mesa 2,5, tono 3,5, el resto 3. 26 defectos, 13 acordados, 5 A, todos en la página del acto:
- **A · La página no abre con la situación**: cuándo empieza, la base, cuántas sesiones, la primera presión
  sobre la Piedra de Toque que promete el Interludio, los días de Salas.
- **A · «Seguir a Salas»**: una tirada con dificultad 0 que da éxito, crítico y fallo sin decir qué los separa;
  y el fallo (Marcos en el piso de Elías) queda en el aire: qué quiere, qué pasa si la sal no aguanta.
- **A · El durmiente dado de alta**: no dice dónde está, cómo se lo encuentra, qué cuesta cuidarlo ni qué pasa si
  le sacan sangre. (La comisaría por dentro ya tiene uno, en el calabozo 1.)
- **A · El Plan (Encrucijada II)**: tres descripciones de ánimo sin efecto en el Acto 3; no nombra la regla del
  amanecer, las dos entradas de la cripta ni la huida por el pasillo lateral.
- **B · Canon:** los viales describen la fiebre sin la tirada que fijó el Interludio. **B · huecos** en las
  tres calles (tiradas sin resultado; el ghoul de Gaona «llama por teléfono» sin decir a quién; el garaje sin
  para qué, sin el Seat bajo la lona). **B · voz** de oficina y tuteo («deja que…», «nevera»). **B · riel:**
  reparte roles por oficio y predice quién se inyecta. **B · tono:** «chirría de forma terrible».
- De un juez, verificado: la página de Málaga pone Somnia en «un campus universitario» (canon: Carretería).

### Arreglos: Acto 2 (2026-12-20)

**Primera pasada** (página del acto reescrita, Málaga y las tres calles; hechos en el canon, «El Acto 2»): de a
pares B mejor 3 + 3; nota **6,62, no pasa**, con un A acordado: la presión sobre las Piedras de Toque sin
mecánica.

**Segunda pasada** (la escalera de la presión de 1 a 4; «¿Y si la mesa hace otra cosa?»; los requisitos de cada
enfoque del Plan; el reloj que corre desde la primera noche; la Custodia, la sacristía, los fallos de las
tiradas): de a pares B mejor 3 + 3; nota **7,0** (jueces 7,4 y 6,6), que **no pasó por un A acordado de CANON
que metió el arreglo**: «¿Y si Elías no quiere ir? … Al convento, de día, sí», contra «de día no sale».

Arreglado después, sin volver a juzgar (objetivo): Elías no sale de día; el utilitario de Elías los lleva a
Carretería pero no entra; el reloj de 8 rondas explicado como castigo; el enfoque Datos alineado con el canon;
«vuelven el próximo martes o viernes»; el garaje pasa antes del Plan (6 y 7 cambian de lugar). Con el A
corregido la unidad queda en la compuerta (7,0, sin A), justa.

Quedan, de gusto: la escena de la ambulancia que viene a buscar al durmiente; qué gana el especialista en la
torre («va a encontrar más»); los «¿Y si…?» de atacar a Salas o a Marcos en el rellano; qué pasa en la segunda
vuelta del reloj; un golpe fijo a mitad del acto si la mesa nunca es detectada; qué sabe Julián.

**Lo aprendido.** Por segunda vez, un hecho agregado al arreglar contradijo el canon recién fijado (el Acto 1:
números de reglas; el Acto 2: las salidas de Elías). Antes de juzgar, cada frase nueva sobre un PNJ se busca en
el canon.

### Nota base: Acto 3 (2026-12-20)

Unidad **A3**: la página del acto, la planta vieja de Somnia (B1–B12) y la cripta (E1–E6), 5 781 palabras; el
Acto 2 va de contexto para ver si se cumple lo que promete el Plan.

**5,69, no pasa.** Tono 3,5, el resto 3. 48 defectos, 10 acordados, 8 A, todos en la página del acto. Acordados:
- **A · El reloj del amanecer no tiene escala.** En 6 rondas tienen que caber desconectar, la pelea, el
  despertar de Anunciación, el Gesto, la Encrucijada III, el dilema de Salas y la subida, y nada dice cuánto
  cuesta cada cosa. Además la huida está narrada como hecho («Salen a tropiezos… justo cuando…»).
- **A · Cuántos durmientes salen no tiene regla.** Solo hay un «alguien carga» para seis camillas.
- **A · El trato de Sor Anunciación no existe en la unidad**: ni qué ofrece, ni cuándo, ni qué puede contestar la
  mesa (está solo en el diálogo de *Dramatis personae*).
- **A · Las ventajas del Plan del Acto 2 no aparecen** en el Acto 3.
- **A · Marcos**: «margen 5+» sin decir de qué, el «pozo del claustro» que la unidad no tiene, la pelea sin
  forma.
- **B · Canon:** las balizas «El Destello: baliza definitiva de Imbuido» y «La Marca: baliza definitiva de
  Quimera» contradicen que las balizas no deciden el final. **B · contradicciones:** la libreta de B6 que el Acto 2
  promete con la transferencia y no la tiene; cuándo irrumpe Marcos (tres versiones); la barra de la puerta de
  piedra (E1 contra D2 y el Acto 2); la palanca de B12 del lado equivocado de la puerta. **B · voz:** la página
  abre con prosa de novela.
- De un juez: el Guardia no tiene nada que hacer en el Descenso; la Encrucijada III sin mecánica.

### Arreglos: Acto 3 (2026-12-20)

**Primera pasada** (la página reescrita: ventajas del Plan, el Descenso con el Guardia, el reloj con escala,
Marcos y sus tres muertes, el trato, el Gesto, la Encrucijada III con tres gestos, la huida con los durmientes;
balizas sin «definitiva»; B6 con las iniciales de las Quimeras; hechos en el canon, «El Acto 3»): de a pares B
mejor 3 + 3; nota **6,62, no pasa** (A acordado: qué hace Sor Anunciación de pie).

**Segunda pasada** (el reloj es aguante, no plazo; Sor Anunciación de pie: 4 de daño agravado por ronda, no sale
de la cámara; por dónde se llega y a qué hora baja Marcos; el fallo de desconectar; la Encrucijada con su
tirada; un cazador puede hacer el Gesto; una línea de seguridad; caja del amanecer y «¿Y si…?»; las salas): de a
pares B mejor 3 + 3; nota **6,81, no pasa** (jueces 6,6 y 7,0). El A acordado (la Encrucijada sin disparador si
Elías no cae) y la contradicción del trato (Marcos se retira contra el reloj de caza) se arreglaron después.

Quedan acordados (B): el reloj no corre si la mesa no desconecta a nadie; Elías casi no hace nada (el bidón y la
bengala sin uso abajo); B7 (arrancar los cables) y B11 (los suministros) sin efecto; destruir a Marcos «supera
su defensa por 5» cuando en Cazador 5ª no hay defensa fija; la caja del amanecer decide por los PJ; E4 «Qué hay»
amontona reglas; cómo se descubre a Salas en E5.

**Tercera pasada** (Elías con papel abajo: el gasoil del pasillo lateral, la bengala que protege, «Acá están»; el
reloj que arranca igual; Marcos como tirada enfrentada contra su defensa, margen 5; la caja del amanecer sin
decidir por los PJ; E4 ordenada; Salas que se descubre y negocia; B7 y B11 con efecto): de a pares B mejor 3 + 3;
nota **6,81, no pasa** (jueces 7,0 y 6,6). Los dos A (la puerta de B12 desde abajo para quien entró por el
convento; el Gesto de un cazador mezclado con el de Elías) y tres B objetivos (Elías en Somnia, el trato aceptado
sin Gesto, la regla de E6) se arreglaron después, sin volver a juzgar.

**Lo aprendido con el Acto 3.** Tres pasadas, cada una preferida con fuerza máxima, y la nota se estanca en 6,8:
cada arreglo de reglas abre preguntas nuevas en las salas. Es la unidad más grande (7 900 palabras) y la que más
reglas tiene; los B que quedan son de escritura de detalle (qué es cada «puerta de piedra», las probabilidades de
los tres gestos, la cadena de alertas). Una cuarta pasada rinde menos que pasar a otra unidad.

### Nota base: Epílogo (2026-12-20)

Unidad **EPI**: la página del Epílogo (960 palabras), con el Acto 3 de contexto.

**4,38, no pasa**: la nota más baja de la crónica. Mesa 2, coherencia 2, tono y ritmo 2,5, agencia y voz 3. 21
defectos, 9 acordados, 5 A:
- **A · Canon: «El tablero» da por hecho el Acto 3.** Marcos «obsesionado con rastrear a la célula» (puede estar
  destruido), Salas «aliada culposa» (puede estar presa o muerta), Sor Anunciación sin relicario ni durmientes
  (si aceptaron el trato, los tiene).
- **A · No hay escenas armadas**: ni situación, ni caja, ni frases de PNJ; son resúmenes.
- **A · El cierre no usa el número de durmientes** que salieron, ni las Piedras de Toque.
- **A · El cazador mortal** no tiene escena ni ganancia en la ficha.
- **B:** la Carne no cubre que Salas escape o esté presa; la tirada de la Fe con dificultad 0 y tres resultados;
  adjetivos («brutalmente cotidiano», «sinergia aterradora»); el orden de las secciones (Fe, Carne, Método) no
  sigue al de las balizas; comillas inglesas y «trastear».

### Primer arreglo: Epílogo (2026-12-20)

La página reescrita en voz del Narrador: cómo se juega (elegir antes, una escena por cazador, una escena común),
cada camino con dónde, caja, tirada y qué gana; la Carne según dónde quedó Salas; el cazador mortal con escena y
ganancia (el set de su Credo y una repetición por sesión con equipo del Arsenal); la escena común (piso de Elías o
su entierro) con el número de durmientes; «El tablero» con ramas según el Acto 3. Hechos en el canon, «El
Epílogo».

- **De a pares:** B mejor, 3 + 3.
- **Nota:** **6,06, no pasa** (jueces 6,0 y 6,25), sin ningún A (base 4,38).

Arreglados después, objetivos: Salas entregada contra Salas operando (ahora: entregada sale a la semana y lo
encuentra; en manos de la célula, opera ahí), el «sótano», la reapertura contra el cartel, cuál escena va
primero, los nombres de las Quimeras. Quedan de gusto: qué gana y qué cuesta cada camino (el Defecto de 1 punto)
resumido para presentarlo; los «¿Y si…?» (un cazador muerto, un jugador ausente, cambiar de camino); la escena
común sin caja ni momento propio; la escena del Método sin caja ni pregunta; la tirada del Despertar sin efecto;
el tablero sin el reloj de la Vigilia ni la presión que queda.

### Segundo arreglo: Epílogo (2026-12-20)

Cuadro de los cuatro caminos (qué gana y qué cuesta cada uno, con su Defecto) antes de elegir; cada escena abre
con la Piedra de Toque según el escalón; «¿Y si…?» (cazador muerto, jugador ausente, cambiar de camino, dos en la
Carne, el Compuesto A); las tres tiradas de camino deciden el precio (crítico: el primer poder comprado cuesta 2;
fallo: un pedido de los Heraldos, una descarga o una cicatriz); el Método con entrega (Elías no sale de día; si
murió, Paco) y caja; la Carne con caja; la escena común con caja para el piso y para el entierro, el gesto de cada
camino, la escala de durmientes y las esquelas de los que quedaron abajo; «Para el Narrador: el tablero» con el
reloj de la Vigilia, Gálvez, el Peligro y la presión, y el primer rastro de los financistas. Canon, «El Epílogo»,
«Segunda pasada».

- **De a pares:** B mejor, 3 + 3 (contra el primer arreglo).
- **Nota:** **7,38, pasa** (jueces 7,38 y 7,38), sin ningún A. Ritmo queda en 3: la página creció de 1450 a 2700
  palabras.

Arreglados después, objetivos: la esquela sin nombre, «Los seis» cuando el reloj deja cinco, los conectados sin
trato (se quedan con Sor Anunciación y el reloj sigue), «Gálvez pierde los papeles» (ahora deja que se pierda el
expediente), las Quimeras sueltas en todos los casos y con nombre completo, la Quimera que opera (repite lo que
vio), la Virtud (Celo, Misericordia y Visión sin pisarse), el éxito de la Fe con un hecho, el Compuesto A que se
apaga, Elías al final del tablero con un hecho en vez de una frase; caja de la Carne (B acordado). Quedan de gusto:
Elías vivo no reacciona a la elección de cada uno; el tablero sin un hilo principal sugerido; la regla de «los
otros caminos siguen abiertos» repetida tres veces.

### Nota base: interiores del Acto 2 (2026-12-20)

Tres unidades, con la página del Acto 2 y su calle o lugar de Málaga de contexto: **LAB** (laboratorio satélite,
F1–F12, 3100 palabras), **CONV** (convento por dentro, D1–D13, 3000) y **COM** (comisaría, G1–G16, 4700).

| Unidad | Nota | Jueces | A (acordados) | Acordados en total |
|---|---|---|---|---|
| LAB | 6,44, no pasa | 6,25 y 6,62 | 3 (3) | 12 de 29 |
| CONV | 6,06, no pasa | 6,25 y 5,88 | 4 (3) | 6 de 34 |
| COM | 6,62, no pasa | 6,62 y 6,62 | 2 (0) | 9 de 31 |

- **LAB.** A acordados: la tirada de F11 sin fallo ni qué hace Salas cuando la descubren (negociar, huir, que la
  capturen); el matón de F4 sin reglas (qué lleva, qué quiere, cuándo se va); la agenda con «Quimera» y el reloj de
  la Vigilia solo con un crítico de Sigilo. B: esconderse en F10, que es justo adonde va Salas; la alarma de la
  puerta del río, Ruido en F3 y detectados en la calle; la ruta del vestíbulo sin costo; cerraduras sin tirada
  en F6, F8 y F10; «cuatro noches» fijas contra el reloj que ya corre; las reglas de Ruido, Alerta y detectados
  escondidas al final de F1; la caja de F11 que no sirve con Salas sentada; la ventana de diez minutos sin medir.
- **CONV.** A acordados: nada para la noche (portón, el ghoul de la ronda, la cámara), aunque D5 lo usa en el
  Acto 3; qué pasa si fuerzan la sacristía y bajan de día; ningún «¿Y si…?» y salas sin salidas. Un juez suma un
  A: la visita de día sin Julián ni la cámara. B: D13 tiene un conserje distinto de Julián; la puerta tapiada de D8
  contra la del sector; la lápida «sin nombre» que tiene inscripción. Un juez marca el durmiente de D1 contra los
  tres dados de alta del Acto 2.
- **COM.** Los A son de un solo juez: la escolta legal al despacho de Gálvez sin escena; la ruta para sacar al
  durmiente de G14 repartida en cinco salas. B acordados: tres detenidos en G1 contra dos celdas ocupadas; quién
  autoriza el traslado del durmiente (Gálvez firma, «sin firmas», la llamada de Jefatura); el reloj de la noche
  repartido en ocho salas; G6 sin qué sesión se espía; la detención sin efecto en el reloj de la Vigilia ni en la
  presión; hablar en G7 sin costo; cómo se llega a la armería; la caja de G16 con información del Narrador.

Nada arreglado todavía.

### Primer arreglo: interiores del Acto 2 (2026-12-20)

Decisiones en el canon («Los interiores del Acto 2, tras los jueces»); reescritura por tres agentes Sonnet con
`revision/salas/contrato-arreglo-interiores.md`, en castellano e inglés. El agente principal corrigió las páginas
compartidas: Acto 2 (la agenda de F11 sin crítico), Acto 3 («¿Y si bajan de día?», la mesa de E5 si Salas murió
o se la llevaron) y la calle de Martiricos (la puerta del río).

| Unidad | Base | Arreglo | Jueces | De a pares | A |
|---|---|---|---|---|---|
| LAB | 6,44 | **6,81, no pasa** | 6,62 y 7,0 | B mejor, 3 + 3 | 0 |
| CONV | 6,06 | **7,38, pasa** | 7,38 y 7,38 | B mejor, 3 + 3 | 0 |
| COM | 6,62 | **7,56, pasa** | 7,38 y 7,75 | B mejor, 3 + 3 | 0 |

- **LAB**, B acordados: Rafa sin «¿Y si lo reducen?» (atarlo, sobornarlo); la llave de servicio de la puerta del
  río que solo se alcanza desde adentro; qué cuesta estar en cámara en F4 y F5; la regla Ruido/detectados mal
  escrita y escondida en F1; «si Rafa está atado, ahí lo encuentra» (F5); los viales, +1 por vial o en total. Un
  juez: la ventana de diez minutos contra la vuelta al minuto 8; F10 escondite sí o no; sin balizas de Fe ni de
  Carne (el contrato prohibía agregarlas). La prosa de reglas quedó telegráfica.
- **CONV** y **COM** pasan con 7 B acordados cada uno, sin arreglar todavía.

### Segundo arreglo: laboratorio satélite (2026-12-20)

Reescrito por el agente principal (traducción por Sonnet). Las reglas de la torre (Ruido, detectados, cámaras)
pasaron a la intro de la escena, que Foundry muestra como la página «Salas»; Rafa se puede reducir o sobornar y su
central llama cada hora; el Guardia tiene usos propios (la rutina de Rafa, frenar al matón); la puerta del río en
dos pasos (llave del cajetín o Latrocinio, e imán); el horario de Salas en una tabla (F5); la ventana real de siete
minutos con el costo de cada acción (F11); los viales contados en cada ronda; la cama TC con nombre (Encarna Morales
Vega); la noche de la transferencia (04:10, F12) como set piece; balizas de Fe (F10, F12) y de Carne (F12). Canon,
«Segunda pasada del laboratorio».

- **De a pares:** B mejor, 3 + 3.
- **Nota:** **7,38, pasa** (jueces 7,0 y 7,75), sin ningún A (base 6,44 → 6,81 → 7,38).

Arreglados después, objetivos: las cirugías de las 04:10 alineadas con el canon (ya no «un domingo al mes»), +1
Peligro en total por los viales, la caja de F10 que decidía por la mesa, «sin Salas no hay ventana», el voseo del
matón, las tarjetas de Somnia de los cazadores (dadas de baja; Rafa no los conoce).

**Convento y comisaría**, sin volver a juzgar: arreglados los B acordados del primer arreglo. Convento: la ruta de
la camilla (D13 de noche), la barra que se nota empujando, una sola versión de los cirios de las once, el horario
de Julián, D2 en viñetas, el estudio de las fotos de D7, el color fuera del texto del Narrador. Comisaría: la
cámara de G10, la pulsera (también en el Acto 2: cortada, la ambulancia no viene), la foto del muelle sin caras,
cómo grabar a Gálvez y qué pasa si lo atacan, la fuga del detenido, el horario del durmiente, viñetas en G6–G12,
los bloques de G11.

### Nota base: capítulos de reglas (2026-12-20)

Seis unidades, una por capítulo (`content/reglas/`), con la guía, el canon, la vara, la visión general y el Epílogo
de contexto, más el capítulo gemelo. La intención explica cómo se lee la rúbrica para reglas (`mesa` = se usa sin
improvisar; `agencia` = decisiones reales al construir y usar).

| Unidad | Capítulo | Nota | A (acordados) | Acordados |
|---|---|---|---|---|
| REG1 | La Marca de los Heraldos | 6,06 | 3 (2) | 7 de 22 |
| REG2 | La Ciencia del Umbral | 6,25 | 1 (1) | 6 de 25 |
| REG3 | La Carne Templada | 6,44 | 1 (1) | 9 de 24 |
| REG4 | Injertos de Segunda Generación | 5,88 | 1 (0) | 4 de 23 |
| REG5 | El Arsenal de la Vigilia | 5,31 | 3 (2) | 8 de 22 |
| REG6 | Vehículos y persecuciones | 5,88 | 3 (3) | 4 de 20 |

**Lo que se repite en todos:** «la cronista» (26 veces en 01–05; el proyecto dice Narrador) y habilidades que no
están en la hoja (Percepción, Empatía, Aguante, «Cuerpo a cuerpo» por Pelea con Armas); términos y Credos en inglés
dentro del castellano; tiradas sin dificultad ni resultado de fallo; nada de Málaga, Somnia ni la célula (Elías es
el ejemplo natural de un Imbuido callado). La capa 1 no ve nada de esto porque está en prosa, no en `@tirada`.

- **REG1.** A: los Bordes Custodia, Iluminar, Bálsamo, Señalar y Sondear sin dificultad ni fallo; la Segunda Vista
  con «Resolución + Percepción» y sin dificultad; Voluntad de Piedra quita un costo que no existe. B: la Chispa de
  Hendir (¿cada ataque?), Empatía por Perspicacia.
- **REG2.** A: «Desesperación total» sin definir. B: la Lente Espectral sin dificultad ni resultados; quién elige el
  rasgo de La obsesión; prosa literaria en el concepto; Foundry sin el botón Otorgar camino.
- **REG3.** A: la Operación sin tirada ni fracaso (el Epílogo ya la tiene: Resistencia + Atletismo dif. 2). B: el
  régimen sin cadencia; «la célula mató hace seis meses» y «años juntos» contra el canon; Plasma Universal no es el
  espejo del Bálsamo; Osteoinjerto sin daño numérico.
- **REG4.** A (un juez): qué pasa si falla la activación. B: «Percepción», «Aguante»; Ojos de la Bestia contra la
  regla de exigir la carne; sin Salas ni Quimeras.
- **REG5.** A: los sets cuestan Recursos contra el Epílogo (gratis); el terror al fuego sin tirada; la estaca
  (paraliza, margen 3) contra el canon (Marcos: estaca al corazón margen 5+ lo destruye). B: el molotov sin área ni
  duración; agua bendita y sal «si en tu crónica funciona» cuando la crónica ya decidió; piezas de los sets que no
  existen como objeto; «Cuerpo a cuerpo».
- **REG6.** A: la persecución sin contador claro (contra la ventaja 0–4 del Acto 1); el daño al vehículo sin
  números; los botones de Conducir a dif. 0 contra la tabla. B: el utilitario de Elías y el auto de Salas no están
  en la tabla de vehículos.

Nada arreglado todavía.

### Primer arreglo: capítulos de reglas (2026-12-20)

Decisiones en el canon («Las reglas caseras, tras los jueces»). Seis Sonnet reescribieron un capítulo cada uno
(castellano e inglés; el Arsenal también `arsenal.json`, Vehículos también `vehiculos.json` con el utilitario de
Elías), con `revision/reglas/contrato-arreglo-reglas.md`; un séptimo sincronizó `caminos.json` con los cuatro caminos
(listas en `revision/reglas/cambios-REG*.md`) y armonizó la Desesperación total, la regla de fallo y el Peligro de
una vez por sesión. La capa 1 ganó la regla `TERMINO_CASA` («cronista», Percepción, Empatía, Aguante, Convicción,
Cuerpo a cuerpo) y los Credos en inglés en `TERMINO_INGLES`: encontró 127 errores en el corpus, todos corregidos.
Esta vez no hubo comparación de a pares (en todas las unidades anteriores dio B mejor, 3 + 3).

| Unidad | Base | Arreglo | Jueces | A |
|---|---|---|---|---|
| REG1 Marca | 6,06 | **7,56, pasa** | 7,75 y 7,38 | 0 |
| REG2 Ciencia | 6,25 | **7,0, pasa** | 7,0 y 7,0 | 0 |
| REG3 Carne | 6,44 | 6,44, no pasa | 6,62 y 6,25 | 0 |
| REG4 Segunda Generación | 5,88 | 6,81, no pasa | 6,62 y 7,0 | 0 |
| REG5 Arsenal | 5,31 | 6,25, no pasa | 6,62 y 5,88 | 0 |
| REG6 Vehículos | 5,88 | 6,25, no pasa | 5,88 y 6,62 | 2 |

Arreglados después, sin volver a juzgar: los dos A de Vehículos (qué pasa a las seis rondas; el daño del choque con
el conductor incapacitado) y el utilitario a cinco plazas. Quedan B acordados: Carne (fallo en las enfrentadas,
cuándo se paga el Desgarro, la casilla agravada «que no se cura», rótulos sin negrita); Segunda Generación (la
tercera escena, la Línea de la primera compra, activar a dif. 1 es casi gratis, Armadura 2); Arsenal (reglas de sol,
el daño del molotov y el lanzallamas sin margen, la llama en la mano sin límite, la columna «Dif.»); Vehículos
(seguir un coche, apagar el fuego, el fallo total, la tabla mezclada, embestir y disparar confusos).

### Segundo arreglo: capítulos de reglas (2026-12-20)

Decisiones en el canon («Segunda pasada de reglas» y lo fijado por los redactores). Cuatro Sonnet reescribieron
Carne, Segunda Generación, Arsenal y Vehículos; otro volvió a sincronizar `caminos.json` (listas en
`revision/reglas/cambios-REG3b.md` y `cambios-REG4b.md`). El agente principal corrigió que el redactor del Arsenal
pasara los disparos a Destreza: en Cazador 5ª se dispara con **Compostura** + Armas de Fuego (Arsenal, Vehículos,
`arsenal.json`, la Munición Tratada de `caminos.json`). El Epílogo aclara que la casilla agravada es permanente.

| Unidad | Base | 1.er arreglo | 2.º arreglo | Jueces |
|---|---|---|---|---|
| REG3 Carne | 6,44 | 6,44 | **7,56, pasa** | 7,75 y 7,38 |
| REG4 Segunda Generación | 5,88 | 6,81 | **7,0, pasa** | 7,0 y 7,0 |
| REG5 Arsenal | 5,31 | 6,25 | **7,19, pasa** | 7,38 y 7,0 |
| REG6 Vehículos | 5,88 | 6,25 | **7,56, pasa** | 7,38 y 7,75 |

Arreglados después, sin volver a juzgar: el A acordado de la Segunda Generación (pedía Resistencia 2 y la
Modificación previa más el injerto de doble espacio suman 3: ahora Resistencia 3, también en `caminos.json`) y el
táser y el lanzallamas (táser de contacto con Destreza + Pelea, disparado con Compostura + Armas de Fuego;
lanzallamas con Destreza + Artesanía). **Los seis capítulos de reglas pasan la compuerta.**
