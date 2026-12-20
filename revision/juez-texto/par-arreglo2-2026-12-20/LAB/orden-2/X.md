=== ARCHIVO: content/salas/laboratorio-satelite.md ===
  1| ---
  2| escena: laboratorio-satelite
  3| prefijo: F
  4| nombre: Martiricos — la torre y el laboratorio satélite
  5| intro: La escena de «Seguir a Salas» (Acto 2). Dos plantas de la misma torre junto al Guadalmedina: abajo, el vestíbulo con los tornos y Rafa, el vigilante; arriba, en la planta 6, el laboratorio que una sociedad pantalla alquila para Somnia, donde la Dra. Salas refina el Compuesto A y agenda las cirugías. Reglas de toda la torre. RUIDO es lo que llega al mostrador de Rafa (un torno que pita, el ascensor, la alarma de la puerta del río): Rafa va a mirar en dos minutos y deja el mostrador vacío; si encuentra a alguien o algo forzado, lo confirma. Sin Salas, eso es una patrulla privada en veinte minutos (+1 Peligro, y la noche se acaba); con Salas arriba, se lo dice por radio, y ya es detectados. DETECTADOS es lo que llega a Salas (lo que ve u oye arriba, lo que muestran sus pantallas, un Ruido que Rafa le confirma): +1 Peligro, Marcos va esa noche al piso de Elías, y Salas llama al matón (F4) y busca irse. CÁMARAS: las de la planta 6 son de Somnia; congeladas desde F4 o F9, quedan en bucle hasta el amanecer; sin congelar, vale la regla del pasillo (F7), y si al final de la noche alguien quedó grabado y nadie lo borró, +1 Peligro, una sola vez. Las del vestíbulo son de la administración y guardan un mes: si hay detectados, Somnia pide esa grabación y sube un escalón la presión sobre cada cazador que salga en ella. El horario de Salas está en la esclusa (F5).
  6| ---
  7| 
  8| # F1. Vestíbulo {sala: Vestíbulo}
  9| tokens: rafa-vigilante
 10| 
 11| :::leer
 12| Mármol claro, un ficus de plástico y una pantalla con el logo de una gestoría. Detrás del mostrador, un vigilante de unos sesenta años resuelve un crucigrama con la radio bajita. Entre él y los ascensores hay tres tornos de cristal con lector de tarjeta, encendidos en verde. A la derecha, la puerta de la escalera. La radio carraspea, y el vigilante la baja sin levantar la vista.
 13| :::
 14| 
 15| **Qué hay.** Una cámara sobre la puerta y otra sobre los tornos: son de la administración de la torre y las mira @npc{rafa-vigilante|Rafa}, no Somnia; guardan un mes. Martes y viernes, la lista de visitas dice «Laboratorios Aldaia, planta 6»: es Somnia con otro nombre. Detrás del mostrador cuelga un tablero con tarjetas de proveedor; una de ellas abre la esclusa (F5). Rafa no quiere líos: «Chavales, esto no lo he visto yo. Yo estoy con el crucigrama».
 16| 
 17| **Qué pasa.** Es la ruta rápida, pero las caras quedan grabadas. Pasar los tornos sin tarjeta: @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}; con fallo, el torno pita y Rafa se levanta. Una excusa: @tirada{attributes.manipulation+skills.subterfuge|2|Manipulación + Subterfugio (dif. 2)}; con éxito los anota como visita de Aldaia; con fallo les pide que firmen el libro (con nombre real, queda escrito; con uno falso, la letra queda). Ganárselo: @tirada{attributes.charisma+skills.persuasion|2|Carisma + Persuasión (dif. 2)}, con 2 dados más para el Guardia, de colega a colega; con éxito mira para otro lado y les avisa por la radio cuando «la doctora» baja; con fallo los vigila, y cualquier Ruido de esa noche lo confirma. Un billete de cien sobre el crucigrama vale un éxito, pero Rafa se acuerda de la cara de quien se lo dio. Descolgar una tarjeta del tablero con Rafa delante: @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}; con fallo, la ve en su mano.
 18| 
 19| **Para el Narrador.** Las reglas de Ruido, detectados y cámaras están en la primera página de la escena («Salas»). El Guardia conoce la rutina de un vigilante sin tirar: la central de Rafa lo llama por radio cada hora en punto, y cada vez que Rafa va a mirar un Ruido, el mostrador queda dos minutos solo. *¿Y si reducen a Rafa?* Atarlo o encerrarlo en el cuarto de contadores es fácil: tiene sesenta años y no pelea. Pero a la hora en punto la central llama y nadie contesta: patrulla en veinte minutos (+1 Peligro). Y si Salas, al bajar a la una, no lo ve en su silla, detectados. Rafa termina el turno a las cuatro; el vestíbulo queda vacío hasta las siete. Salidas: la calle, los ascensores (F2), la escalera (F3).
 20| 
 21| # F2. Ascensores {sala: Ascensores}
 22| 
 23| :::leer
 24| Dos puertas de acero cepillado y un panel con los números de las plantas. Uno de los ascensores tiene el botón del 6 tapado con una tira de cinta gris y, encima, a marcador: «solo con llave». El otro ronronea parado en la planta 3. Mientras miran, la cabina de la cinta gris baja sola un piso y se queda quieta, con un chasquido.
 25| :::
 26| 
 27| **Qué hay.** El ascensor de la cinta sube a la planta 6 solo con la llave o la tarjeta de Salas. El otro llega hasta la 5; desde ahí, un tramo de escalera lleva al rellano de la 6 (F4). El panel guarda el registro de cada viaje con su hora.
 28| 
 29| **Qué pasa.** Forzar el panel del ascensor de la llave: @tirada{attributes.intelligence+skills.technology|2|Inteligencia + Tecnología (dif. 2)}. Con éxito, la cabina sube y el viaje queda en el registro, que esa noche nadie mira. Con fallo, suena en el mostrador de Rafa: Ruido. Leer el registro, con la misma tirada: la tarjeta de Salas sube martes y viernes a las 23:05 y baja a la una; además, una vez cada pocas semanas, sube a las 04:10, cuando Rafa ya se fue. Esa hora es la de las cirugías (F12).
 30| 
 31| **Para el Narrador.** Con Salas arriba, el ascensor de la llave está parado en el 6: llamarlo suena arriba. Si ella está sentada en su despacho, lo oye: detectados; durante su ronda (F5), no. El ascensor deja a la célula en el rellano, frente a la cámara de F4. La ruta sin riesgo es el otro ascensor hasta la 5 y un tramo a pie. Salidas: el vestíbulo (F1), el rellano de la 6 (F4).
 32| 
 33| # F3. Escalera de emergencia {sala: Escalera de emergencia (planta baja)}
 34| 
 35| :::leer
 36| Hormigón pintado de gris, un pasamanos frío y una puerta con barra antipánico que da al paseo del río. Afuera se oyen las zapatillas de un corredor y el agua que apenas corre entre los muros del cauce. La luz se enciende con un sensor, con un segundo de retraso, y arriba, muy arriba, otra luz se enciende sola y se vuelve a apagar.
 37| :::
 38| 
 39| **Qué hay.** La puerta del río no tiene cámara. Por fuera se abre solo con la llave de servicio, que cuelga en un cajetín con código junto a la puerta para el turno de limpieza de las siete. Tiene una alarma de contacto que suena en el mostrador de Rafa. Seis tramos de escalera hasta la planta 6. Una puerta de metal comunica con el vestíbulo (F1) y con el cuarto de contadores.
 40| 
 41| **Qué pasa.** Es la ruta del río: lenta, sin cámaras de la administración. Dos pasos. La cerradura: con la llave del cajetín no hace falta tirada (el Limpiador conoce el código de siempre de las empresas de limpieza; los demás, @tirada{attributes.wits+skills.larceny|3|Astucia + Latrocinio (dif. 3)} para dar con él), o forzarla con @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}. El contacto: pegar un imán al sensor antes de abrir, con @tirada{attributes.intelligence+skills.technology|2|Inteligencia + Tecnología (dif. 2)}. Con éxito, están adentro sin ruido. Con fallo, o si abren sin tocar el contacto, salta la alarma: sin Salas, es Ruido y Rafa va a mirar; con Salas arriba, cuenta como detectados, porque Rafa la llama por una alarma que no sabe explicar.
 42| 
 43| **Para el Narrador.** Los seis tramos no piden tirada. La cámara de F4 mira la boca de la escalera. Salir por acá es la huida si el vestíbulo se complica: la barra antipánico abre desde adentro, pero también hace saltar el contacto, y a esa altura casi nunca importa. Salidas: el paseo del río, el vestíbulo (F1), el rellano de la 6 (F4).
 44| 
 45| # F4. Rellano de la planta 6 {sala: Rellano de la planta 6}
 46| 
 47| :::leer
 48| El rellano huele a desinfectante y a algo dulce debajo. La única luz es el cartel verde de salida. Frente al ascensor, una puerta blanca sin nombre con un lector de tarjeta que parpadea en rojo. Sobre el marco, una cámara pequeña con el piloto encendido. De algún lado, detrás de la puerta, llega un zumbido bajo y constante.
 49| :::
 50| 
 51| **Qué hay.** La llegada desde el ascensor y la escalera. La cámara del marco es de Somnia y está conectada a los servidores (F9). La puerta de la esclusa (F5) pide tarjeta. Junto al lector, una caja de empalmes con el cableado de las cámaras de esta zona.
 52| 
 53| **Qué pasa.** Congelar desde acá las cámaras de F4 y F5: @tirada{attributes.intelligence+skills.technology|3|Inteligencia + Tecnología (dif. 3)}; desde F9 es dif. 2 y se congelan todas. Con éxito, quedan en bucle hasta el amanecer. Con fallo, la cámara registra la manipulación: con Salas arriba, detectados; sin ella, la grabación queda con sus caras. Se puede volver a intentar desde F9. Cruzar el rellano sin congelar la cámara sigue la regla de F7.
 54| 
 55| **Para el Narrador.** **El matón.** Lleva pistola y porra, y una radio con Salas. Su orden es sacarla de la torre, no matar a nadie: cuando ella está a salvo, se van los dos, y no persigue a nadie fuera del edificio. Con detectados, sube en el ascensor de la llave y llega al rellano en dos minutos; espera ahí, con la cabina abierta, hasta que Salas baje. El rellano es el cuello de la planta: ascensor, escalera y esclusa dan acá. Si alguien le cierra el paso, lo aparta con la porra; la pistola la saca solo si le apuntan. No baja tras nadie por la escalera. Para evitarlo, esperen en F6 o F9 unos tres minutos, hasta que se vayan, o crucen a la escalera con @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)} por cabeza; con fallo, los ve y pelea. El Guardia le habla de profesional a profesional: con @tirada{attributes.manipulation+skills.intimidation|2|Manipulación + Intimidación (dif. 2)}, el matón duda un minuto antes de hacer nada, y eso alcanza para que los demás pasen. Ficha: @npc{maton-somnia|matón de Somnia}. Matarlo: +2 Peligro. Salidas: los ascensores (F2), la escalera (F3), la esclusa (F5).
 56| 
 57| # F5. Esclusa {sala: Esclusa}
 58| 
 59| :::leer
 60| Un cuarto estrecho de azulejo blanco con taquillas, batas colgadas y un lavamanos que se acciona con la rodilla. En la pared, un cartel plastificado con el protocolo de lavado; en el suelo, un cubo de pedal con guantes usados. Del otro lado de la puerta del fondo, el zumbido se hace más fuerte, y una puerta se cierra lejos.
 61| :::
 62| 
 63| **Qué hay.** Batas, guantes, mascarillas y calzas. Con ellas puestas, una cámara los toma por personal de limpieza, y eso alcanza para la grabación del día siguiente, pero no engaña a Salas si los ve. En una taquilla sin candado, la bata de repuesto de Salas con su credencial: abre F6, F8, F10 y F12, no F9 ni F11. La puerta del fondo da al pasillo (F7).
 64| 
 65| **Qué pasa.** Abrir la puerta del rellano sin tarjeta: @tirada{attributes.intelligence+skills.technology|2|Inteligencia + Tecnología (dif. 2)} o @tirada{attributes.dexterity+skills.larceny|3|Destreza + Latrocinio (dif. 3)}. Una tarjeta de proveedor de F1 la abre sin tirada. Un fallo deja un acceso denegado en el registro; el segundo seguido llega al teléfono de Salas: detectados.
 66| 
 67| **Para el Narrador.** **El horario de Salas** (martes y viernes; sin Salas, la planta está vacía toda la noche):
 68| 
 69| | Hora | Dónde está Salas |
 70| |---|---|
 71| | Antes de las 23:05 | Nadie en la planta. El matón, en el garaje. |
 72| | 23:05 | Sube, prende la cafetera de F6 y se encierra en F11. |
 73| | Sentada en F11 | Mira las pantallas: quien cruce una cámara sin congelar se arriesga (F7). |
 74| | 23:30, 00:00 y 00:30 | Su ronda (abajo). No mira las pantallas. |
 75| | 01:00 | Baja por acá y por el rellano, con la notebook y la agenda. Quien siga en F4 o F5, la encuentra. |
 76| 
 77| **La ronda** dura diez minutos. Minuto 0: sale de F11 y cierra con llave. Minutos 1 a 5: en el laboratorio (F8), donde cuenta los viales de la heladera. Minutos 5 a 8: en la cámara fría (F10). Minuto 8: sale por el pasillo hacia F11, y al minuto 9 abre su puerta. Quien esté en el pasillo o en F6 oye la llave y los pasos sin tirar. Salidas: el rellano (F4), el pasillo (F7).
 78| 
 79| # F6. Sala de técnicos {sala: Sala de técnicos}
 80| 
 81| :::leer
 82| Tres escritorios con los monitores apagados, tazas con restos de café y un calendario de una distribuidora farmacéutica. En uno de los puestos, la foto de una niña con un diploma de natación. En la cocinita, la cafetera tiene la luz roja encendida. Un cajón no cierra del todo, y adentro algo de papel asoma.
 83| :::
 84| 
 85| **Qué hay.** Los puestos de los técnicos que trabajan de día y no saben para quién. En el puesto de la foto, una placa: «M. Cano»; en el diploma, «Lucía, nivel 3»; pegado al monitor, un pósit: «recoger a Lucía 17:30, NO OLVIDAR». En el cajón, un listado de pedidos con cantidades de anticoagulante que no tienen sentido para un laboratorio de análisis. La cafetera está tibia: Salas la prendió al llegar. La puerta no tiene llave.
 86| 
 87| **Qué pasa.** Entender por qué tanto anticoagulante: @tirada{attributes.intelligence+skills.medicine|2|Inteligencia + Medicina (dif. 2)}. Con éxito, entienden que alguien extrae plasma de personas inmóviles durante horas, sin que se coagule en las vías: es lo que se ve con los durmientes, y el Doctorando lo conecta solo. Con fallo, creen que es un error de facturación.
 88| 
 89| **Para el Narrador.** Es la sala segura: Salas no entra en su ronda y el matón no revisa la planta, así que quien espera acá con la puerta cerrada no tira. Salidas: el pasillo (F7).
 90| 
 91| # F7. Pasillo del laboratorio {sala: Pasillo del laboratorio}
 92| 
 93| :::leer
 94| Un pasillo largo de linóleo con puertas a los dos lados. Al fondo, una cámara domo con el piloto encendido. Detrás de una puerta de vidrio esmerilado brilla el resplandor rojizo de una heladera. La última puerta del pasillo está cerrada, y por debajo sale una raya de luz amarilla.
 95| :::
 96| 
 97| **Qué hay.** La cámara del fondo graba todo el pasillo y está conectada a los servidores (F9). Las puertas dan, de norte a sur, a F6, F8 (el vidrio esmerilado), F9, F12 y F11. Cerraduras: F6, sin llave; F8 y F12, con la credencial de F5 o @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}; F9 y F11, cada una con su tirada. La cámara fría (F10) se abre desde adentro de F8, con la misma credencial o la misma tirada.
 98| 
 99| **Qué pasa.** **La regla de las cámaras sin congelar** (aquí, en F4 y en F5): cruzarlas pegados a la pared, bajo el ángulo muerto, pide @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)} por cabeza. Con éxito, no salen en la imagen. Con fallo, quedan grabados (ver F1); si además Salas está sentada en F11, los ve en la pantalla: detectados. El Limpiador, con la bata de F5 y el paso de quien limpia de noche, cruza sin tirar. Un fallo en cualquier cerradura de la planta es un chasquido que se oye en el pasillo: si Salas está sentada, detectados; si está en su ronda, solo si es la puerta de la sala donde ella está.
100| 
101| **Para el Narrador.** La raya de luz bajo la puerta de F11 dice que Salas está sentada; sin ella, la puerta está a oscuras. Cuando empieza su ronda se oye la llave, la luz se apaga y los pasos van hacia F8: a quien esté en el pasillo, decíselo; a quien esté en F8, F9 o F10, pedile @tirada{attributes.wits+skills.awareness|2|Astucia + Consciencia (dif. 2)}: con éxito la oye con un minuto de margen; con fallo, cuando ya está en la puerta. Salidas: la esclusa (F5) y las cinco puertas del pasillo.
102| 
103| # F8. Laboratorio {sala: Laboratorio}
104| 
105| :::leer
106| Mesas de trabajo con microscopios, pipetas y gradillas de tubos. Una campana de extracción zumba. Contra la pared, una heladera de puerta de vidrio llena de viales con un líquido oscuro, casi negro, que brilla un poco cuando le da la luz. En la mesa de la isla, un cuaderno abierto con anotaciones a mano.
107| :::
108| 
109| **Qué hay.** Donde se refina el Compuesto A. Los viales de la heladera son la producción de la semana. El cuaderno de protocolo anota dosis, tiempos y «pérdidas». Al fondo, la puerta de la cámara fría (F10).
110| 
111| **Qué pasa.** Entender el protocolo: @tirada{attributes.intelligence+skills.science|2|Inteligencia + Ciencia (dif. 2)}, el terreno del Doctorando. Con éxito, sabe qué cuadernos de F11 importan (la serie de dosis y «pérdidas», no los de contabilidad): llevárselos le cuesta un minuto en vez de tres, y suma 2 dados a la tirada de entender la agenda. Con fallo, no distingue: hay que llevarse todos. **Los viales:** Salas cuenta la heladera en cada ronda. Si falta un vial antes de su próxima ronda, cuenta como detectados; si se lo llevan después de la última (00:30) o sin Salas, lo nota al día siguiente: +1 Peligro, cuantos sean. Quien se inyecte uno acá sigue las reglas de la cocina del piso de Elías (C4), fiebre incluida.
112| 
113| **Para el Narrador.** Con Salas, llega acá al minuto 1 de cada ronda y se queda hasta el 5. Quien oiga la llave de F11 tiene un minuto: salir al pasillo y meterse en F6, o en F9 si ya la abrieron. Ocultarse tras la campana pide @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)} por cabeza; con fallo, detectados. La cámara fría no es escondite: ella entra ahí al minuto 5. Descubierta acá, Salas negocia (F11). *¿Y si rompen los viales?* Es un ruido que ella oye desde cualquier sala: detectados. Salidas: el pasillo (F7), la cámara fría (F10).
114| 
115| # F9. Sala de servidores {sala: Sala de servidores}
116| 
117| :::leer
118| Dos racks a máxima potencia, un ruido de ventiladores que tapa todo lo demás y un aire acondicionado que gotea sobre una bandeja de plástico. Una consola con la pantalla bloqueada y una luz verde que parpadea cada tres segundos, como si respirara.
119| :::
120| 
121| **Qué hay.** Las cámaras de la planta, el control de acceso y la copia de seguridad de los datos de los ensayos. La puerta está trabada con llave: @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}; con fallo, el chasquido de F7.
122| 
123| **Qué pasa.** Congelar las cámaras de la planta: @tirada{attributes.intelligence+skills.technology|2|Inteligencia + Tecnología (dif. 2)}. Con éxito, quedan en bucle hasta el amanecer; sin Salas, además se puede borrar lo que ya grabaron con una tirada igual. Copiar los datos de los voluntarios: @tirada{attributes.intelligence+skills.technology|3|Inteligencia + Tecnología (dif. 3)}; con éxito, la célula tiene los nombres de los durmientes y un cronograma del ala de ensayos donde una cama lleva la marca «TC» y una fecha. Con fallo en cualquiera de las dos, la consola avisa: con Salas arriba, detectados; sin ella, lo grabado queda sin borrar.
124| 
125| **Para el Narrador.** La cama «TC» es la de Encarna Morales Vega, sesenta y un años, ingresada «para un estudio del sueño». La fecha es la de la noche en que el reloj de la Vigilia llega a 4: decísela a la mesa; las noches que faltan las cuentan ellos. Qué significa «TC» no lo dice nada acá: lo aclaran la agenda de F11 o la libreta de la planta vieja (B6), donde se lee «transferencia a continuidad». Salidas: el pasillo (F7).
126| 
127| # F10. Cámara fría {sala: Cámara fría}
128| 
129| :::leer
130| El frío pega en la cara. Puertas de congelador de acero, estantes con neveras portátiles y bolsas de sangre etiquetadas con números, no con nombres. Un termómetro de pared marca menos veinte. Detrás, la puerta se va cerrando sola con un siseo, hasta que alguien la frena con el pie.
131| :::
132| 
133| **Qué hay.** La materia prima: sangre de los voluntarios del ensayo, clasificada por «lote». Se entra desde el laboratorio (F8). Una de las neveras portátiles lleva una etiqueta con la cruz del convento: adentro, bolsas más viejas con la misma cruz y un rótulo a mano, «Para la Priora». Los números de las bolsas son los de las pulseras de ensayo.
134| 
135| **Qué pasa.** Leer el rótulo no pide tirada; sostener lo que dice, sí: @tirada{attributes.resolve+skills.occult|2|Resolución + Ocultismo (dif. 2)}. Con éxito, saben de dónde sale el Compuesto A y asocian el número de cada bolsa con una cama del ala de ensayos. Quien, después, se quede un momento y lea en voz alta los números de las bolsas, uno por uno, como quien nombra a los muertos, gana ⚑{fe|+1|Nombrar los lotes de la cámara fría} (una vez por cazador). Con fallo, pierde 1 punto de Fuerza de Voluntad (daño superficial) y se queda con la imagen de las camas en fila bajo la luz roja. Quedarse más de unos minutos sin abrigo: 1 de daño superficial a la Salud por escena.
136| 
137| **Para el Narrador.** Con Salas, esta es la segunda parada de su ronda: entra al minuto 5 y se queda hasta el 8, buscando una bolsa de un lote. Quien esté adentro cuando ella entra, la encuentra: no pelea ni grita, deja la bolsa, levanta las manos y empieza a hablar (F11). Sin ella, nadie viene. Salidas: el laboratorio (F8).
138| 
139| # F11. Despacho de Salas {sala: Despacho de Salas}
140| tokens: dra-salas (oculto)
141| 
142| :::leer
143| Moqueta gris, estanterías de revistas médicas y una pizarra llena de fórmulas y nombres de días. Sobre el escritorio hay una pila de cuadernos de tapa negra, una notebook cerrada y una lámpara de brazo. En la pared, un diploma torcido.
144| :::
145| 
146| **Qué hay.** Los **cuadernos del Compuesto A**, el objetivo de la noche. Con Salas en la torre, además, la lámpara encendida, la silla tibia y la **agenda de cirugías**: camas, fechas e iniciales (C. F. G., A. R. M., I. S. R.) en una columna sin título y, en la última fila, la palabra «continuidad». Salas se la lleva al irse. Sin Salas, lámpara apagada, silla fría, sin agenda. La puerta está siempre con llave.
147| 
148| **Qué pasa.** Con Salas, la ventana es su ronda: **siete minutos**, desde que entra al laboratorio (minuto 1) hasta que vuelve por el pasillo (minuto 8).
149| - **Abrir:** @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}, un minuto.
150| - **Los cuadernos:** @tirada{attributes.dexterity+skills.stealth|2|Destreza + Sigilo (dif. 2)} ⚑{metodo|+1|Robar los cuadernos del Compuesto A}, un minuto con el éxito del Doctorando en F8, tres sin él. Con éxito, la pila queda acomodada y Salas lo descubre recién al día siguiente (+1 Peligro, sin Marcos). Con fallo, se los llevan igual, pero el hueco se ve: detectados.
151| - **La agenda:** fotografiarla, un minuto, sin tirada; llevarse la hoja, también, pero que falte cuenta como detectados. Entenderla: @tirada{attributes.intelligence+skills.investigation|2|Inteligencia + Investigación (dif. 2)}, dos minutos (o después, con la foto), con 2 dados más si el Doctorando acertó en F8. Con éxito, la columna sin título dice «@npc{quimera-suelta|Quimera}», y la última fila es una **transferencia a continuidad** en la fecha del **reloj de la Vigilia** (*Acto 2*). Con fallo, son iniciales; cruzadas con la marca TC de F9 o con la libreta de B6, se entienden.
152| 
153| Hay tres rondas por noche. *Sin Salas*, no hay reloj: misma tirada, misma baliza, y el reloj de la Vigilia sale de F9 y B6. La notebook está cifrada (el Informático, una semana); si Salas la echa en falta, detectados.
154| 
155| **Para el Narrador.** Anunciá el minuto 8 con pasos en el pasillo. **Si la descubren**, Salas no pelea: quiere salir viva y con su notebook. «Pibe, no tenés idea de lo que estás tocando. Hablemos». Cambia verdades por seguir viva: los durmientes están vivos y desconectarlos de golpe los mata; Marcos no es un empleado; la plata viene de «gente con abogados en Madrid». Nunca nombra el convento. Si la dejan ir o toca el teléfono, llama al matón: detectados. Cortarle el paso: @tirada{attributes.dexterity+skills.athletics|3|Destreza + Atletismo (dif. 3)}; con éxito, no llega a la radio; con fallo, se zafa (es un ghoul) y la radio suena. Atada, el matón la encuentra a la una. Llevársela es cargar seis tramos a alguien que se resiste, con el matón subiendo: @tirada{attributes.strength+skills.athletics|2|Fuerza + Atletismo (dif. 2)}; con fallo, los alcanza en el tercer piso. Si salen con ella: +2 Peligro, la presión de todos sube un escalón y Marcos va al piso a buscarla; la segunda noche se escapa y el Acto 3 la encuentra en su lugar. Matarla: +2 Peligro, y en el Acto 3 su mesa (E5) está sola. Salidas: el pasillo (F7).
156| 
157| # F12. Sala de procedimientos {sala: Sala de procedimientos}
158| 
159| :::leer
160| Azulejo blanco, una camilla quirúrgica bajo una lámpara enorme apagada, una máquina de anestesia con la pantalla en negro. El carro de instrumental todavía tiene una gasa con sangre seca. Huele a lejía, y no alcanza. En el cubo de residuos, algo de plástico blanco, cortado limpio.
161| :::
162| 
163| **Qué hay.** Acá se hacen las «cirugías» de la agenda: los implantes en los voluntarios de continuidad. En el cubo, una pulsera de Somnia cortada, con un número de ensayo igual a los de F10. La puerta se abre con la credencial de F5 o con @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}.
164| 
165| **Qué pasa.** Reconocer qué se operó acá: @tirada{attributes.intelligence+skills.medicine|2|Inteligencia + Medicina (dif. 2)}. Con éxito, es cirugía de injerto, no de ensayo del sueño: huesos y glándulas, suturas que no se hicieron para cerrar. Con fallo, solo ven una sala de operaciones demasiado limpia. El Limpiador huele que la lejía es de esta semana y que se limpió con prisa. Quien se acueste en la camilla, bajo la lámpara apagada, nada más que para saber qué se siente, gana ⚑{carne|+1|Acostarse en la camilla de F12} (una vez por cazador). La pulsera cortada va al corcho de Elías, con las pruebas de nueve años.
166| 
167| **Para el Narrador.** Una noche normal, la sala está vacía y a oscuras. **La noche de la transferencia** es distinta: si la salida a la torre es la que lleva el reloj de la Vigilia a 4, a las 04:10, con Rafa ya ido, suben Salas y el matón por el garaje con Encarna Morales Vega sedada en una silla de ruedas, y operan acá hasta las seis. La célula que siga en la torre o que vuelva a esa hora los encuentra en plena preparación: el matón en la puerta, Salas con los guantes puestos. Sacar a Encarna de la camilla y llevarla escaleras abajo es cargar a alguien (la tirada de F11, sin resistencia) y da ⚑{fe|+1|Salvar a Encarna de la transferencia}. Si llega a la calle, no hay Quimera nueva y el reloj vuelve a empezar, aunque en la cripta ya quedan cinco. Cuenta como detectados. Salidas: el pasillo (F7).
