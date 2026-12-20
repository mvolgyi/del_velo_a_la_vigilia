=== ARCHIVO: content/salas/laboratorio-satelite.md ===
  1| ---
  2| escena: laboratorio-satelite
  3| prefijo: F
  4| nombre: Martiricos — la torre y el laboratorio satélite
  5| intro: La escena de «Seguir a Salas» (Acto 2). Dos plantas de la misma torre junto al Guadalmedina. Abajo, el vestíbulo con los tornos y Rafa, el vigilante. Arriba, en la planta 6, el laboratorio que una sociedad pantalla alquila para Somnia, donde la Dra. Salas refina el Compuesto A y agenda las cirugías. El Informático anula las alarmas; el Doctorando sabe qué buscar.
  6| ---
  7| 
  8| # F1. Vestíbulo {sala: Vestíbulo}
  9| tokens: rafa-vigilante
 10| 
 11| :::leer
 12| Mármol claro, un ficus de plástico y una pantalla que repite el logo de una gestoría. Detrás del mostrador, un vigilante de unos sesenta años resuelve un crucigrama con la radio bajita. Entre él y los ascensores, tres tornos de cristal con lector de tarjeta, encendidos en verde. A la derecha del mostrador, una puerta metálica con el cartel de la escalera.
 13| :::
 14| 
 15| **Qué hay.** La entrada principal, con una cámara sobre la puerta y otra sobre los tornos: son de la administración de la torre y las mira @npc{rafa-vigilante|Rafa} en su monitor, no Somnia. Rafa tiene la lista de visitas: los martes y viernes figura «Laboratorios Aldaia, planta 6», que es Somnia con otro nombre. Detrás del mostrador cuelga un tablero con tarjetas de proveedor.
 16| 
 17| **Qué pasa.** Es la ruta del vestíbulo: rápida, pero queda en cámara. Pasar los tornos sin tarjeta: @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)} o una excusa a Rafa con @tirada{attributes.manipulation+skills.subterfuge|2|Manipulación + Subterfugio (dif. 2)}. Rafa no es enemigo: con @tirada{attributes.charisma+skills.persuasion|2|Carisma + Persuasión (dif. 2)} (el Guardia, de colega a colega, suma 2 dados) mira para otro lado y avisa por radio cuando «la doctora» baja. Si lo tratan mal, llama a su central: una patrulla de seguridad privada llega en veinte minutos y la noche se acaba (+1 Peligro). Una tarjeta del tablero abre la puerta de la esclusa (F5).
 18| 
 19| **Para el Narrador.** *Con Salas* (martes o viernes): cruza el vestíbulo a las once, saluda a Rafa y sube con su llave; el matón deja el auto en el garaje y espera con la radio puesta. Baja hacia la una. *Sin Salas*: Rafa solo, nadie arriba, nadie en el garaje. Tres niveles, para todas las salas: **Ruido** (suena en el mostrador de Rafa; no cuenta si no los ven), **Alerta** (llega al teléfono de Salas: cámara viva, F9 fallida, accesos denegados) y **detectados**. Una Alerta equivale a detectados: +1 Peligro y @npc{marcos} visita el piso de Elías esa noche (*Acto 2*). *¿Y si atan a Rafa?* A la una, Salas lo encuentra: cuenta como detectados.
 20| 
 21| # F2. Ascensores {sala: Ascensores}
 22| 
 23| :::leer
 24| Dos puertas de acero cepillado y un panel con los números de las plantas. Uno de los dos ascensores tiene el botón del 6 tapado con una tira de cinta gris, y sobre la cinta, a marcador: «solo con llave». El otro ronronea parado en la planta 3. Encima, un cartel con la capacidad máxima y el teléfono del mantenimiento.
 25| :::
 26| 
 27| **Qué hay.** El ascensor sube a la planta 6 solo con la llave o la tarjeta de Salas; el otro llega hasta la 5. El panel guarda el registro de cada viaje con su hora.
 28| 
 29| **Qué pasa.** Forzar el panel: @tirada{attributes.intelligence+skills.technology|2|Inteligencia + Tecnología (dif. 2)}. Con éxito, la cabina sube y el viaje queda en el registro; sin Salas arriba nadie lo mira esa noche. Un fallo hace sonar el ascensor en el mostrador de Rafa (Ruido): baja a mirar en dos minutos. Leer el registro con la misma tirada: la tarjeta de Salas sube martes y viernes a las 23:05 y baja a la 01:00, y una vez al mes aparece un domingo a las 04:10, sin Rafa de guardia. Ese domingo es una cirugía (F12).
 30| 
 31| **Para el Narrador.** Con Salas arriba, el ascensor de la llave está parado en el 6: llamarlo suena arriba. Subir en él es más rápido que la escalera (F3), pero deja a la célula frente a la cámara del rellano (F4) sin pasar por Sigilo.
 32| 
 33| # F3. Escalera de emergencia {sala: Escalera de emergencia (planta baja)}
 34| 
 35| :::leer
 36| Hormigón pintado de gris, un pasamanos frío y una puerta con barra antipánico que da al paseo del río. Afuera se oyen las zapatillas de un corredor y el agua que apenas corre entre los muros del cauce. La luz se enciende con un sensor de movimiento, con un segundo de retraso, y la escalera sube en tramos hasta perderse.
 37| :::
 38| 
 39| **Qué hay.** La puerta del río no tiene cámara y se abre por fuera solo con la llave de servicio; su alarma de apertura está cableada al panel del vestíbulo. Seis tramos de escalera hasta la planta 6. Una segunda puerta, de metal, comunica con el vestíbulo (F1).
 40| 
 41| **Qué pasa.** Es la ruta del río: lenta, sin registro. Abrir la cerradura: @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}. Anular la alarma antes de abrir: @tirada{attributes.intelligence+skills.technology|2|Inteligencia + Tecnología (dif. 2)}; si no, suena en el mostrador de Rafa (Ruido). Subir sin que el sensor de cada rellano los delate ante la cámara de arriba: @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)} por cabeza. Quien falla enciende la luz del tramo y los de arriba (F4) los ven llegar.
 42| 
 43| **Para el Narrador.** La ruta del río cuesta tres tiradas en lugar de una, pero no deja nada en las cámaras de la administración y es la salida de huida si el vestíbulo se complica. Con Salas arriba, la escalera tiene una ventaja: el ascensor de la llave suena en el 6 cuando lo llaman, y ella lo oye.
 44| 
 45| # F4. Rellano de la planta 6 {sala: Rellano de la planta 6}
 46| 
 47| :::leer
 48| El rellano huele a desinfectante y a algo dulce debajo. La única luz es el cartel verde de salida. Frente al ascensor, una puerta blanca sin nombre, con un lector de tarjeta que parpadea en rojo. Sobre el marco, una cámara pequeña con el piloto encendido, y la boca oscura de la escalera.
 49| :::
 50| 
 51| **Qué hay.** La llegada desde el ascensor y la escalera. La cámara del marco es de Somnia y está conectada a los servidores (F9). La puerta de la esclusa (F5) pide tarjeta. Junto al lector, una caja de empalmes con el cableado de las dos cámaras de esta zona.
 52| 
 53| **Qué pasa.** Congelar desde acá las cámaras de F4 y F5: @tirada{attributes.intelligence+skills.technology|3|Inteligencia + Tecnología (dif. 3)} (el Informático); desde F9, con dif. 2, se congelan todas. Con Salas arriba, la cámara es un reloj: cada diez minutos ella mira la pantalla de la notebook, y quien siga a la vista es una Alerta. Sin Salas, la cámara graba y nadie la mira esa noche: si la grabación queda sin borrar, +1 Peligro al final de la sesión.
 54| 
 55| **Para el Narrador.** Si el matón sube (ver F11), llega acá en cuatro rondas y se queda en el rellano cortando la salida. F6 sirve para esconderse.
 56| 
 57| # F5. Esclusa {sala: Esclusa}
 58| 
 59| :::leer
 60| Un cuarto estrecho de azulejo blanco con taquillas, batas colgadas y un lavamanos que se acciona con la rodilla. En la pared, un cartel plastificado con el protocolo de lavado, y en el suelo, un cubo de pedal con guantes usados. Del otro lado de la puerta del fondo viene un zumbido bajo.
 61| :::
 62| 
 63| **Qué hay.** Batas, guantes, mascarillas y calzas. Ponérselas hace que una cámara los tome por personal de noche, lo que alcanza para la grabación del día siguiente, pero no engaña a Salas, que sabe que de noche nadie más trabaja. En una taquilla sin candado, la bata de repuesto de Salas con su credencial de la clínica: abre F6, F8, F10 y F12, no F9 ni F11.
 64| 
 65| **Qué pasa.** Abrir la puerta del rellano sin tarjeta: @tirada{attributes.intelligence+skills.technology|2|Inteligencia + Tecnología (dif. 2)} (el Informático) o @tirada{attributes.dexterity+skills.larceny|3|Destreza + Latrocinio (dif. 3)}. Una tarjeta de proveedor del tablero de F1 la abre sin tirada. Un fallo deja un acceso denegado en el registro; el segundo seguido llega como Alerta al teléfono de Salas.
 66| 
 67| **Para el Narrador.** Con Salas, solo pasa por acá al llegar (23:05) y al irse (01:00). Esconderse acá detrás de las batas, a esas horas, pide @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)} para que no los note.
 68| 
 69| # F6. Sala de técnicos {sala: Sala de técnicos}
 70| 
 71| :::leer
 72| Tres escritorios con los monitores apagados, tazas con restos de café y un calendario de una distribuidora farmacéutica. En uno de los puestos hay una foto de una niña con un diploma de natación. En la cocinita, la cafetera tiene la luz roja encendida: alguien la dejó prendida. Un cajón no cierra del todo.
 73| :::
 74| 
 75| **Qué hay.** Los puestos de los técnicos que trabajan de día y no saben para quién. En el cajón, un listado de pedidos con cantidades de anticoagulante que no tienen sentido para un laboratorio de análisis. En la cocinita, la cafetera: con Salas arriba está tibia, la prendió ella a las once.
 76| 
 77| **Qué pasa.** Entender por qué tanto anticoagulante: @tirada{attributes.intelligence+skills.medicine|2|Inteligencia + Medicina (dif. 2)}. Con éxito, entienden que alguien necesita extraer plasma de personas inmóviles durante horas, sin que se coagule en las vías: es lo que pasa en la cripta con los durmientes, y el Doctorando lo conecta solo. Con un fallo creen que es un error de facturación y no sacan nada.
 78| 
 79| **Para el Narrador.** Sala segura. Si el matón sube o Salas pasa por el pasillo, se esconden bajo los escritorios con @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)}. Los técnicos son gente de verdad con hijos y diplomas: que la mesa vea el costo de que Somnia sea una empresa.
 80| 
 81| # F7. Pasillo del laboratorio {sala: Pasillo del laboratorio}
 82| 
 83| :::leer
 84| Un pasillo largo de linóleo con puertas a los dos lados. Al fondo, una cámara domo con el piloto encendido. Del otro lado de una puerta de vidrio esmerilado, el resplandor rojizo de una heladera. Al final del pasillo, una puerta cerrada con una línea de luz amarilla en el suelo, o ninguna.
 85| :::
 86| 
 87| **Qué hay.** La cámara del fondo graba todo el pasillo y está conectada a los servidores (F9), no al edificio. Las puertas dan, de norte a sur, a F6, F8 (el vidrio esmerilado), F9, F12 y F11. Cada una, con su cerradura.
 88| 
 89| **Qué pasa.** Con la cámara congelada desde F9, el pasillo es libre. Sin congelar, cruzarlo pegados a la pared bajo el ángulo muerto de la cámara domo pide @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)} por cabeza; quien falla es una Alerta si hay Salas arriba (la ve en su pantalla) o una grabación sin borrar si no la hay (+1 Peligro al final de la sesión).
 90| 
 91| **Para el Narrador.** La puerta del despacho (F11) es la que da la pista: con Salas, hay luz amarilla debajo y se oye el teclado de la notebook; sin ella, nada. Cada media hora, durante diez minutos, Salas sale de F11 hacia F8 o F10 y cierra con llave: oí los pasos antes de que lleguen.
 92| 
 93| # F8. Laboratorio {sala: Laboratorio}
 94| 
 95| :::leer
 96| Mesas de trabajo con microscopios, pipetas y gradillas de tubos. Una campana de extracción zumba. Contra la pared, una heladera de puerta de vidrio llena de viales con un líquido oscuro, casi negro, que brilla un poco cuando le da la luz. En la mesa de la isla, un cuaderno abierto con anotaciones a mano.
 97| :::
 98| 
 99| **Qué hay.** Donde se refina el Compuesto A. Los viales de la heladera son la producción de la semana. El cuaderno de protocolo anota dosis, tiempos y «pérdidas». Al fondo, la puerta de la cámara fría (F10).
100| 
101| **Qué pasa.** Entender el protocolo: @tirada{attributes.intelligence+skills.science|2|Inteligencia + Ciencia (dif. 2)} (el Doctorando). Con éxito, sabe qué cuadernos de F11 importan (la serie de dosis y «pérdidas», no los de contabilidad) y suma 2 dados en la tirada de F11. Con un fallo no distingue y se demoran: con Salas, ella entra a esta sala en su próxima ronda. Llevarse viales es posible, pero Salas los cuenta: cada uno que falta es +1 Peligro (una sola vez) y se nota al día siguiente. Los viales no dan nada por sí mismos y nadie los ofrece.
102| 
103| **Para el Narrador.** Con Salas, llega acá cada media hora por diez minutos: con @tirada{attributes.wits+skills.awareness|2|Astucia + Consciencia (dif. 2)} los de la célula oyen la llave en F7 con tiempo para esconderse en F10 o tras la campana. Salas, descubierta acá, negocia (ver F11). *¿Y si rompen los viales?* Es una Alerta: el cuarto de servidores lo registra.
104| 
105| # F9. Sala de servidores {sala: Sala de servidores}
106| 
107| :::leer
108| Dos racks a máxima potencia, un ruido de ventiladores que tapa todo lo demás y un aire acondicionado que gotea sobre una bandeja de plástico. Una consola con la pantalla bloqueada y una luz verde que parpadea cada tres segundos, como respirando.
109| :::
110| 
111| **Qué hay.** Las cámaras de la planta, el control de acceso y la copia de seguridad de los datos de los ensayos. La puerta está trabada con llave: @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}.
112| 
113| **Qué pasa.** Congelar las cámaras (F4, F5, F7): @tirada{attributes.intelligence+skills.technology|2|Inteligencia + Tecnología (dif. 2)}. Con éxito, quedan en bucle una hora; sin Salas, además, se puede borrar la grabación de la noche con una tirada igual. Copiar los datos de los voluntarios: @tirada{attributes.intelligence+skills.technology|3|Inteligencia + Tecnología (dif. 3)}; con éxito, la célula tiene los nombres de los durmientes y, entre ellos, un cronograma de turnos del ala de ensayos donde la cama de un durmiente lleva una marca «TC» a cuatro noches de acá. Un fallo en cualquiera de las dos dispara una alerta que llega al teléfono de Salas.
114| 
115| **Para el Narrador.** La marca «TC» es la pista menor del reloj de la Vigilia: no dice qué es ni adónde va; la agenda de F11 lo explica. Con Salas arriba, la alerta salta en su pantalla y ella reacciona en el acto: llama al matón, que sube en cuatro rondas, e intenta irse.
116| 
117| # F10. Cámara fría {sala: Cámara fría}
118| 
119| :::leer
120| El frío pega en la cara. Puertas de congelador de acero, estantes con neveras portátiles y bolsas de sangre etiquetadas con números, no con nombres. Un termómetro de pared marca menos veinte. La puerta se queda abierta sola si no la empujás.
121| :::
122| 
123| **Qué hay.** La materia prima: sangre de los voluntarios del ensayo, clasificada por «lote». Se entra desde el laboratorio (F8). Una de las neveras portátiles lleva una etiqueta con la cruz del convento. Los números de las bolsas son los de las pulseras de ensayo.
124| 
125| **Qué pasa.** Quien abra la nevera de la cruz sabe de dónde sale el Compuesto A, y mirar sin quebrarse pide @tirada{attributes.resolve+skills.occult|2|Resolución + Ocultismo (dif. 2)}. Con éxito, el número de cada bolsa lo asocian con una cama de la cripta. Con un fallo pierden 1 punto de Voluntad (daño superficial) y quedan con la imagen de seis camas. Quedarse más de unos minutos sin abrigo trae frío: 1 de daño superficial por escena.
126| 
127| **Para el Narrador.** Con Salas, esta es la segunda parada de su ronda: entra a buscar una bolsa de un lote. Sin ella, nadie viene. Si descubre a alguien acá, no pelea y no grita: deja la bolsa, levanta las manos y, con calma, empieza a hablar (ver F11).
128| 
129| # F11. Despacho de Salas {sala: Despacho de Salas}
130| tokens: dra-salas (oculto)
131| 
132| :::leer
133| Un despacho con moqueta gris, estanterías de revistas médicas y una pizarra llena de fórmulas y nombres de días. Sobre el escritorio, una pila de cuadernos de tapa negra, una notebook cerrada y una hoja impresa con una tabla de fechas y nombres. Hay una lámpara de escritorio y una silla que todavía guarda la forma de quien se sentó.
134| :::
135| 
136| **Qué hay.** Los **cuadernos del Compuesto A**: el objetivo de la infiltración. La hoja impresa es la **agenda de cirugías clandestinas**: una tabla de iniciales, camas y fechas, con una columna «Quimera» junto a tres nombres y, en la última fila, una «transferencia a continuidad» con una cama de la cripta y una fecha. La puerta está trabada con llave.
137| 
138| **Qué pasa.** Abrir la puerta: @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}. Llevarse los cuadernos sin dejar rastro ⚑{metodo|+1|Robar los cuadernos del Compuesto A} es la tirada que resuelve la infiltración: @tirada{attributes.dexterity+skills.stealth|2|Destreza + Sigilo (dif. 2)}, con dif. 3 si Salas está en el edificio. Con un éxito crítico, se llevan también la agenda: la palabra «@npc{quimera-suelta|Quimera}» entra en juego y la fecha de la última fila es el **reloj de la Vigilia**: cuatro noches de acción hasta la transferencia (*Acto 2*). Sin crítico, la hoja es una tabla sin sentido para quien no sabe qué busca. Estudiar los cuadernos a fondo sucede después, en el piso de Elías.
139| 
140| **Para el Narrador.** *Con Salas* está acá, en la silla, con la lámpara encendida y la puerta cerrada con llave por dentro (token oculto); sale cada media hora a F8 o F10 y cierra: ese es el hueco. Si la descubren, no pelea: levanta las manos y negocia («Pibe, no tenés idea de lo que estás tocando. Hablemos»), con la mano libre buscando el teléfono. Para atraparla antes de que llegue al ascensor, @tirada{attributes.dexterity+skills.athletics|3|Destreza + Atletismo (dif. 3)}; si escapa, el matón sube y cuenta como detectados. *Sin Salas* la lámpara está apagada (quitá esa frase de la lectura) y no hay nadie. *¿Y si se llevan la notebook?* Está cifrada: no sirve sin el Informático y una semana, pero que Salas la extrañe cuenta como detectados.
141| 
142| # F12. Sala de procedimientos {sala: Sala de procedimientos}
143| 
144| :::leer
145| Azulejo blanco, una camilla quirúrgica bajo una lámpara enorme apagada, una máquina de anestesia con la pantalla en negro. El carro de instrumental todavía tiene una gasa con sangre seca. Huele a lejía, y no alcanza. En el cubo de residuos, algo de plástico blanco, cortado limpio.
146| :::
147| 
148| **Qué hay.** Aquí se hacen las «cirugías» de la agenda: implantes de continuidad en voluntarios. En el cubo, una pulsera de Somnia cortada con el número de un ensayo, igual a los de F10. La puerta está cerrada: la credencial de F5 la abre, o @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}.
149| 
150| **Qué pasa.** Reconocer qué se operó aquí: @tirada{attributes.intelligence+skills.medicine|2|Inteligencia + Medicina (dif. 2)}. Con éxito, es cirugía de injerto, no de ensayo del sueño: huesos y glándulas, y cicatrices que no se cierran. Un fallo deja la sensación sin nombre. Es la puerta de entrada a la Carne: quien se quede mirando la camilla demasiado tiempo entiende que podría tumbarse en ella.
151| 
152| **Para el Narrador.** No decidas nada por nadie: que el jugador diga qué hace su cazador ante la camilla, y que la mesa no tenga un empujón. Salas no ofrece nada acá: la Operación es cosa del Epílogo y no de esta noche. Con Salas en la torre, esta sala está vacía y a oscuras; ella no viene salvo que la célula la haya traído a gritos.
