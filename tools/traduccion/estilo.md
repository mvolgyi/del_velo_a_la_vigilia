# Guía de estilo: *Del Velo a la Vigilia* → *From Veil to Vigil*

Vas a traducir del castellano al inglés un módulo fan y no oficial de *Hunter: The Reckoning* 5.ª
edición (sistema wod5e de Foundry VTT): reglas caseras («los tres caminos»: Imbuidos, Iluminados,
Modificados, más los Injertos de Segunda Generación), «El Arsenal de la Vigilia» (armas y sets por
Credo) y la crónica *Somnia Biotech*, que pasa en Málaga (España). El inglés tiene que leerse como
si se hubiera escrito en inglés para un libro de H5: los mismos hechos, la misma estructura, el
mismo marcado, voz nativa.

## 1. Fidelidad

- Traducí todo; no agregues nada; no saques nada. Nada de resúmenes, aclaraciones propias ni notas
  del traductor. Si una frase es rara, traducila fiel y natural igual.
- Respetá párrafos, listas, tablas, negritas y cursivas, encabezados, emoji, HTML y saltos de
  línea tal cual. Un párrafo del castellano = un párrafo en inglés. Mismas filas y columnas en las
  tablas. En los campos con HTML (`<p>`, `<ul><li>`, `<strong>`, `<em>`, `<table>`), las mismas
  etiquetas en el mismo orden; sólo cambia el texto.
- El glosario es obligatorio. Si aparece un término del glosario, usá su forma inglesa. Para
  cualquier cosa de H5 que no esté en el glosario, usá el término oficial del libro básico de
  *Hunter: The Reckoning 5th Edition* en inglés. El castellano sigue la edición de Nosolorol.
- Si la unidad trae una lista de «nombres ya fijados», es obligatoria igual que el glosario: son
  traducciones de otras partes del módulo (poderes, PNJs, armas, lugares) y tienen que coincidir
  letra por letra, porque el módulo las cruza.

## 2. Registro y voz

- Prosa para el Narrador: la voz de un libro de H5. Directa, en segunda persona al Narrador (en
  inglés, *the Storyteller*; «la cronista» también es *the Storyteller*), con imperativo para los
  consejos ("Let the beam pass and show the Chimera closer each time."). Llana, segura, algo seca;
  noir y horror donde el original lo es. Sin adornos.
- El castellano mezcla neutro con algo de voseo rioplatense («cargá», «incluí», «tenés») y
  vocabulario argentino («vigilador», «pasante», «heladera», «departamento») aunque la crónica pase
  en España. En inglés no hay equivalente: pasalo a inglés de Estados Unidos neutro y natural.
  Nunca lo marques como dialecto.
- Texto para leer en voz alta (`:::leer`): presente, segunda o tercera persona como el original,
  sensorial, seco, noir mediterráneo: luz de sodio, salitre, cal, piedra vieja, fluorescentes de
  clínica. Mismo largo que el original; no lo adornes.
- Diálogos: cada PNJ conserva su voz. Marcos es arrogante y burlón; Sor Anunciación, antigua,
  litúrgica, implacable; la Dra. Salas, clínica y fría, racionaliza; Elías Roca, quebrado, cansado,
  con fe rota. Contracciones en los diálogos. No inventes jerga que no está.
- Los personajes son españoles en Málaga. Ortografía de Estados Unidos (color, gray, apartment,
  sidewalk, cell phone, parking lot), pero el mundo sigue siendo España: euros, metros, kilómetros y
  grados Celsius quedan como están (también son datos de juego); «autos negros» → "black cars".

## 3. Lo que nunca se traduce

Se copia byte por byte:

- Las rutas de tirada de wod5e: `attributes.wits+skills.awareness`.
- Los ids dentro de marcadores (`@npc{dra-salas|…}`, `@item{agua-bendita|…}`), las balizas
  (`fe`, `metodo`, `carne`) y los deltas (`+1`, `-2`) de `⚑{…}`.
- Las palabras clave de los marcadores: `:::leer`, el `:::` de cierre, `@tirada`, `@npc`,
  `@vehiculo`, `@item`, `⚑`.
- En las notas de sala (`content/salas/`): el `{sala: …}` del final de cada encabezado `# ` queda
  en castellano, idéntico (es el nombre de la habitación en el plano). El código de la sala
  (`A1.`, `D3.`) también. La línea `tokens: …` queda idéntica.
- En las manzanas (`content/sectores/`): la línea `# La calle` queda en castellano, idéntica (el
  módulo la busca y la borra). La línea `tokens: …` queda idéntica.
- Nombres propios de personas; nombres de calles, barrios y lugares reales de Málaga (Calle Larios,
  Carretería, Calle Gaona, El Perchel, Huelin, Martiricos, La Malagueta, La Alameda, Muelle Uno,
  Gibralfaro, el Guadalmedina, Plaza de Manuel Azaña…); la empresa ficticia Somnia Biotech; los
  cuerpos de policía españoles (Policía Nacional, Policía Local, Guardia Civil); lo que ya está en
  inglés (Hunter: The Reckoning, Cleave, Despair, Protean).
- Los números que son datos de juego: dados, Dificultades, daño, puntos, costos en PX, Recursos.

## 4. Marcadores, uno por uno

| Castellano | Inglés |
|---|---|
| `@tirada{attributes.composure+attributes.resolve\|2\|Compostura + Resolución (Dificultad 2)}` | `@tirada{attributes.composure+attributes.resolve\|2\|Composure + Resolve (Difficulty 2)}`: rutas y dificultad intactas, etiqueta traducida |
| `⚑{fe\|+1\|Crítico al mirar a Marcos}` | `⚑{fe\|+1\|Critical when facing Marcos}`: baliza y número intactos, motivo traducido |
| `@npc{marcos}` | igual |
| `@npc{dra-salas\|Dra. Salas}` | `@npc{dra-salas\|Dr. Salas}`: id intacto, texto visible traducido |
| `@vehiculo{seat-celula\|el Seat}`, `@item{molotov\|2 molotovs preparados}` | `@vehiculo{seat-celula\|the Seat}`, `@item{molotov\|2 Molotovs ready}` |
| `:::leer` … `:::` | palabras clave iguales, contenido traducido |
| `# D1. Capilla {sala: Capilla}` | `# D1. Chapel {sala: Capilla}` |
| `# La calle` | `# La calle` (idéntico) |
| `tokens: durmiente x2 @malagueta (oculto)` | idéntico |

(En esta tabla `\|` es un `|` común; en los archivos va sin barra invertida.)

- En la etiqueta de `@tirada` nombrá los Atributos y Habilidades con el nombre oficial inglés de
  H5 que corresponde a la RUTA del marcador (`skills.awareness` → Awareness aunque el castellano
  diga «Alerta» o «Atención»; `skills.academics` → Academics aunque diga «Academicismo» o
  «Erudición»; `skills.occult` → Occult aunque diga «Convicción»; `skills.athletics` → Athletics
  aunque diga «Aguante»). «dif. 2» → "Diff. 2"; «Dificultad 2» → "Difficulty 2".
- Nunca agregues, saques, juntes, partas ni reordenes encabezados `#`/`##`, marcadores ni bloques
  `:::`. La cantidad y el orden de las páginas `## ` y de las secciones `# ` tienen que ser
  exactamente los del original: el módulo empareja por posición. Dentro de una frase podés
  reordenar las palabras como pida el inglés, pero cada marcador del original aparece exactamente
  una vez en la traducción, igual salvo su texto traducible. Ningún texto traducido puede contener
  `}` ni `|` dentro de un marcador.
- El texto visible de un marcador (`@npc{id|…}`, `@item{id|…}`, la etiqueta de `@tirada`, el
  motivo de `⚑`) es sólo el nombre o la frase, como en el original: la puntuación de la oración
  (punto, coma) va FUERA de la llave, aunque la regla inglesa de comillas la mete adentro.
  `uno de los @npc{durmiente|"durmientes"}.` → `one of the @npc{durmiente|“sleepers”}.`

## 4 bis. Género

- Las cuatro plantillas de cazador (El Guardia, El Informático, El Doctorando, El Limpiador) son
  masculinas en el castellano: en inglés, he/him, aunque una frase suelta no marque el género.
- Para un PJ cualquiera o «el personaje», they/them. La cronista es «the Storyteller».
- En los encabezados de las reglas de cada poder (`#### Hendir (Cleave)`): el nombre inglés del
  poder tiene que aparecer tal cual (el módulo cuelga ahí los enlaces a sus reservas y mejoras).
  Si el nombre inglés coincide con el paréntesis, no lo repitas: `#### Hendir (Cleave)` →
  `#### Cleave`; `#### Ojo Compuesto (Auspex 1)` → `#### Compound Eye (Auspex 1)`.

## 5. Campos de datos con forma fija

- `determinacion` de las plantillas de cazador (pjs.json): el módulo la parte en el primer `:`.
  Tiene que quedar «<Drive>: <redención>», con el Drive de H5 en inglés (Curiosity, Vengeance,
  Oath, Greed, Pride, Envy, Atonement) y después dos puntos: «Expiación: firmó el contrato…» →
  "Atonement: he signed the contract…".
- `nombreOriginal` de los poderes: el nombre oficial inglés que emula. Si empieza con «≈ », el
  «≈ » se conserva y lo que sigue es el nombre inglés de ese poder («≈ Hendir» → "≈ Cleave").
  Los nombres de Disciplinas de V5 en inglés: Celerity, Fortitude, Potence, Auspex, Protean.
- `reservas[].nombre` son reservas de dados («Fuerza + Cuerpo a cuerpo» → "Strength + Melee").
- Nombres de carpetas, escenas, playlists, pines, regiones y luces: cortos, Title Case en los
  nombres de escenas y carpetas; las etiquetas de luces y regiones en minúscula normal como el
  original ("Emergency light · west central hallway", "Arrival from the street (…)").

## 6. Tipografía

- Comillas «…» y "…" → comillas inglesas “…” y anidadas ‘…’ en la prosa; en el HTML de los campos
  JSON, comillas tipográficas igual (nunca `"` sueltas que rompan atributos).
- Rayas de diálogo («—Lo mira—») → puntuación inglesa de diálogo.
- Los signos ¿ ¡ desaparecen. Coma serial (Oxford). Raya sin espacios (—) en la prosa; los
  separadores «·» y « — » de títulos y nombres quedan como están.
- Title Case sólo para títulos: encabezados `#`/`##`/`###`, el `nombre` de un journal, de una
  escena, de un poder, de una mejora, de un estado, de un arma y de un lugar. Todo lo demás en
  minúscula normal, como el original.
- Horas: «a las 3 de la madrugada» → "at 3 a.m."; «a las 21:40» → "at 9:40 p.m.".
- Fechas: «12 de noviembre» → "November 12".

## 7. Salida

Recibís un JSON con el texto en castellano. Devolvé sólo el JSON que pide el esquema, con el texto
en inglés, las mismas claves y la misma estructura. El Markdown y el HTML dentro de los strings
siguen siendo Markdown y HTML. No traduzcas las claves. Respetá los saltos de línea `\n` donde los
tiene el original. Los textos que son sólo un número, un guion («—») o ya están en inglés vuelven
iguales.
