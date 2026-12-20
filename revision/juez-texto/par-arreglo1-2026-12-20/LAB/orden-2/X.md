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
 12| Mármol claro, un ficus de plástico y una pantalla con el logo de una gestoría. Tras el mostrador, un vigilante de sesenta años resuelve un crucigrama con la radio bajita. Entre él y los ascensores, tres tornos de cristal con lector de tarjeta, en verde. A la derecha, la puerta de la escalera.
 13| :::
 14| 
 15| **Qué hay.** Una cámara sobre la puerta y otra sobre los tornos, de la administración: las mira @npc{rafa-vigilante|Rafa}, no Somnia. Martes y viernes la lista de visitas dice «Laboratorios Aldaia, planta 6»: es Somnia. Rafa, malagueño: «Chavales, esto no lo he visto yo. Yo estoy con el crucigrama». Tras el mostrador, un tablero con tarjetas de proveedor.
 16| 
 17| **Qué pasa.** Ruta rápida, con las caras en cámara un mes: si hay detectados, Somnia las pide y sube un escalón la presión sobre quien salga. Tornos sin tarjeta: @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}; con fallo pita y Rafa los mira. Excusa: @tirada{attributes.manipulation+skills.subterfuge|2|Manipulación + Subterfugio (dif. 2)}; con éxito los anota como visita de Aldaia, con fallo los hace firmar. O Persuasión: @tirada{attributes.charisma+skills.persuasion|2|Carisma + Persuasión (dif. 2)} (el Guardia suma 2 dados); con éxito mira para otro lado y avisa cuando «la doctora» baja; con fallo los vigila de reojo y cualquier Ruido queda confirmado. Si lo tratan mal, llama a su central: patrulla en veinte minutos (+1 Peligro). La tarjeta del tablero: @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}; con fallo, Ruido. Abre F5.
 18| 
 19| **Para el Narrador.** *Con Salas* (martes y viernes) sube a las once; el matón espera en el garaje. *Sin Salas*, nadie arriba. **Ruido:** llega al mostrador de Rafa; en dos minutos mira y, si ve a alguien o algo forzado, lo confirma. **Detectados:** llegó a Salas (lo es lo que ve u oye arriba y todo Ruido que Rafa le confirma por radio): +1 Peligro y @npc{marcos} al piso de Elías (*Acto 2*); ella llama al matón y va al rellano (F4). Sin Salas, Ruido confirmado es la patrulla (+1 Peligro). Cámaras de la planta 6 sin congelar ni borrar: +1 Peligro al terminar la sesión.
 20| 
 21| # F2. Ascensores {sala: Ascensores}
 22| 
 23| :::leer
 24| Dos puertas de acero cepillado y un panel con los números de las plantas. Uno de los dos ascensores tiene el botón del 6 tapado con una tira de cinta gris, y sobre la cinta, a marcador: «solo con llave». El otro ronronea parado en la planta 3. Encima, un cartel con la capacidad máxima y el teléfono del mantenimiento.
 25| :::
 26| 
 27| **Qué hay.** El ascensor sube a la planta 6 solo con la llave o la tarjeta de Salas; el otro llega hasta la 5, y de ahí un tramo de escalera lleva al rellano. El panel guarda el registro de cada viaje con su hora.
 28| 
 29| **Qué pasa.** Forzar el panel: @tirada{attributes.intelligence+skills.technology|2|Inteligencia + Tecnología (dif. 2)}. Con éxito, la cabina sube y el viaje queda en el registro; sin Salas arriba nadie lo mira esa noche. Con fallo, suena en el mostrador de Rafa: Ruido. Si los encuentra dentro, les pide papeles y es la escena de F1 (excusa o Persuasión); si no, Ruido confirmado. Leer el registro con la misma tirada: la tarjeta de Salas sube martes y viernes a las 23:05 y baja a la 01:00, y una vez al mes aparece un domingo a las 04:10, sin Rafa de guardia. Ese domingo es una cirugía (F12).
 30| 
 31| **Para el Narrador.** Con Salas arriba, el ascensor de la llave queda parado en el 6: llamarlo suena arriba, y si ella está sentada en F11 lo oye y cuenta como detectados; en su ronda, no. La ruta sin riesgo es el otro ascensor hasta la 5 y la escalera (F3). Subir en el de la llave deja a la célula frente a la cámara del rellano (F4), sin tirada que lo suavice.
 32| 
 33| # F3. Escalera de emergencia {sala: Escalera de emergencia (planta baja)}
 34| 
 35| :::leer
 36| Hormigón pintado de gris, un pasamanos frío y una puerta con barra antipánico que da al paseo del río. Afuera se oyen las zapatillas de un corredor y el agua que apenas corre entre los muros del cauce. La luz se enciende con un sensor de movimiento, con un segundo de retraso, y la escalera sube en tramos hasta perderse.
 37| :::
 38| 
 39| **Qué hay.** La puerta del río no tiene cámara y se abre por fuera solo con la llave de servicio. Tiene alarma de contacto, que suena en el mostrador de Rafa. Seis tramos de escalera hasta la planta 6, con luz de sensor en cada rellano. Una segunda puerta, de metal, comunica con el vestíbulo (F1) y con el cuarto de contadores.
 40| 
 41| **Qué pasa.** Es la ruta del río: lenta, sin una sola cámara de la administración y con pocas tiradas. Entrar sin tocar el contacto: @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)} del que abre, después de forzar la cerradura con @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)} si no tienen la llave; o anular el contacto desde el panel de la puerta con @tirada{attributes.intelligence+skills.technology|2|Inteligencia + Tecnología (dif. 2)} (el Informático), sin Sigilo. Con éxito, están dentro sin ruido. Con fallo, salta la alarma: sin Salas, Ruido y Rafa baja a mirar en dos minutos; con Salas arriba, detectados, porque es una alarma que Rafa no puede explicar. El Limpiador sabe dónde cuelgan las empresas de limpieza la llave de servicio de estas torres (en el cuarto de contadores, detrás de la puerta de metal): abre sin Latrocinio.
 42| 
 43| **Para el Narrador.** Los seis tramos no piden tirada. La cámara de F4 mira la boca de la escalera: congelala desde allí o desde F9. Salir por acá es la huida si el vestíbulo se complica; la barra antipánico abre desde adentro, pero también hace saltar el contacto (Ruido), y a esa altura casi nunca importa.
 44| 
 45| # F4. Rellano de la planta 6 {sala: Rellano de la planta 6}
 46| 
 47| :::leer
 48| El rellano huele a desinfectante y a algo dulce debajo. La única luz es el cartel verde de salida. Frente al ascensor, una puerta blanca sin nombre, con un lector de tarjeta que parpadea en rojo. Sobre el marco, una cámara pequeña con el piloto encendido, y la boca oscura de la escalera.
 49| :::
 50| 
 51| **Qué hay.** La llegada desde el ascensor y la escalera. La cámara del marco es de Somnia y está conectada a los servidores (F9). La puerta de la esclusa (F5) pide tarjeta. Junto al lector, una caja de empalmes con el cableado de las dos cámaras de esta zona.
 52| 
 53| **Qué pasa.** Congelar desde acá las cámaras de F4 y F5: @tirada{attributes.intelligence+skills.technology|3|Inteligencia + Tecnología (dif. 3)} (el Informático); desde F9 es dif. 2 y se congelan todas. Con éxito, quedan en bucle una hora. Con fallo, la cámara registra la manipulación: con Salas arriba, detectados; sin ella, grabación sin borrar. Se puede reintentar desde F9.
 54| 
 55| **Para el Narrador.** **El matón.** Lleva pistola y porra, y una radio con Salas. Su orden es sacarla de la torre, no matar a nadie: cuando ella está a salvo, se va, y no persigue fuera del edificio. Si hay detectados, llega al rellano en dos minutos por el ascensor de la llave y espera ahí con la cabina abierta hasta que Salas baje; el rellano es el cuello, porque ascensor, escalera y esclusa dan acá. Si alguien le cierra el paso, se lo abre con la porra; la pistola, solo si le apuntan. No baja tras nadie por la escalera; si se llevan a Salas por ahí, sube a su encuentro. Para evitarlo: esperar en F6 o F9 unos tres minutos, hasta que se vayan, o cruzar el rellano a la escalera con @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)} por cabeza (con fallo, los ve y pelea). Ficha: @npc{maton-somnia|matón de Somnia}. Matarlo: +2 Peligro.
 56| 
 57| # F5. Esclusa {sala: Esclusa}
 58| 
 59| :::leer
 60| Un cuarto estrecho de azulejo blanco con taquillas, batas colgadas y un lavamanos que se acciona con la rodilla. En la pared, un cartel plastificado con el protocolo de lavado, y en el suelo, un cubo de pedal con guantes usados. Del otro lado de la puerta del fondo viene un zumbido bajo.
 61| :::
 62| 
 63| **Qué hay.** Batas, guantes, mascarillas y calzas. Ponérselas hace que una cámara los tome por personal de noche, lo que alcanza para la grabación del día siguiente, pero no engaña a Salas. En una taquilla sin candado, la bata de repuesto de Salas con su credencial: abre F6, F8, F10 y F12, no F9 ni F11. La puerta del fondo da al pasillo (F7).
 64| 
 65| **Qué pasa.** Abrir la puerta del rellano sin tarjeta: @tirada{attributes.intelligence+skills.technology|2|Inteligencia + Tecnología (dif. 2)} (el Informático) o @tirada{attributes.dexterity+skills.larceny|3|Destreza + Latrocinio (dif. 3)}. Una tarjeta de proveedor de F1 la abre sin tirada. Un fallo deja un acceso denegado; el segundo seguido llega al teléfono de Salas: detectados.
 66| 
 67| **Para el Narrador.** **El reloj de Salas.** 23:00 llega y el matón queda en el garaje; 23:05 sube y pasa por acá a F11. Antes de las 23:05, la planta está vacía. Rondas de diez minutos a las 23:30, 00:00 y 00:30: minuto 0, sale de F11 y cierra con llave; 1 a 5, en F8; 5 a 8, en F10 (se entra por F8); 8 a 10, vuelve a F11. Sentada, mira las cámaras cada diez minutos; en la ronda, no. 01:00 baja por acá con su notebook y la agenda; si Rafa está atado, ahí lo encuentra: detectados. Esconderse tras las batas cuando pasa pide @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)}; con fallo, detectados.
 68| 
 69| # F6. Sala de técnicos {sala: Sala de técnicos}
 70| 
 71| :::leer
 72| Tres escritorios con los monitores apagados, tazas con restos de café y un calendario de una distribuidora farmacéutica. En uno de los puestos hay una foto de una niña con un diploma de natación. En la cocinita, la cafetera tiene la luz roja encendida: alguien la dejó prendida. Un cajón no cierra del todo.
 73| :::
 74| 
 75| **Qué hay.** Los puestos de los técnicos que trabajan de día y no saben para quién. En el puesto de la foto, una placa: «M. Cano»; en el diploma, «Lucía, nivel 3». En el cajón, un listado de pedidos con cantidades de anticoagulante que no tienen sentido para un laboratorio de análisis. En la cocinita, la cafetera: con Salas arriba está tibia, la prendió ella a las once. La puerta no tiene llave.
 76| 
 77| **Qué pasa.** Entender por qué tanto anticoagulante: @tirada{attributes.intelligence+skills.medicine|2|Inteligencia + Medicina (dif. 2)}. Con éxito, entienden que alguien necesita extraer plasma de personas inmóviles durante horas, sin que se coagule en las vías: es lo que se ve en el ala de ensayos con los durmientes, y el Doctorando lo conecta solo. Con fallo creen que es un error de facturación y no sacan nada.
 78| 
 79| **Para el Narrador.** Sala segura: Salas no entra acá en su ronda y el matón no revisa la planta, así que quien espera con la puerta cerrada no tira. Los técnicos son gente de verdad con hijos y diplomas: que la mesa vea el costo de que Somnia sea una empresa.
 80| 
 81| # F7. Pasillo del laboratorio {sala: Pasillo del laboratorio}
 82| 
 83| :::leer
 84| Un pasillo largo de linóleo con puertas a los dos lados. Al fondo, una cámara domo con el piloto encendido. Del otro lado de una puerta de vidrio esmerilado, el resplandor rojizo de una heladera. Al final del pasillo, una puerta cerrada.
 85| :::
 86| 
 87| **Qué hay.** La cámara del fondo graba todo el pasillo y está conectada a los servidores (F9), no al edificio. Las puertas dan, de norte a sur, a F6, F8 (el vidrio esmerilado), F9, F12 y F11. Cerraduras: F6, sin llave; F8, F10 y F12, con la credencial de F5 o @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}; F9 y F11, con su propia tirada (ver cada sala).
 88| 
 89| **Qué pasa.** Con la cámara congelada, el pasillo es libre. Sin congelar, cruzarlo pegados a la pared bajo el ángulo muerto de la cámara domo pide @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)} por cabeza; quien falla queda en la grabación (+1 Peligro al final de la sesión) y, si Salas mira la pantalla en ese momento, cuenta como detectados. El Limpiador, con la bata de F5 y el paso de quien limpia de noche, cruza sin tirar. Un fallo en cualquier cerradura de la planta es un chasquido que se oye por el pasillo: con Salas en su silla de F11, detectados; en su ronda, solo si es la cerradura de la sala donde ella está.
 90| 
 91| **Para el Narrador.** La puerta de F11 da la pista: con Salas sentada, hay luz amarilla debajo y se oye el teclado de la notebook; sin ella, nada. Cuando empieza su ronda (minuto 0, ver F5) se oye la llave en la cerradura de F11, la luz se apaga y los pasos van hacia F8. Anunciáselo así a quien esté en el pasillo, y a quien no, con @tirada{attributes.wits+skills.awareness|2|Astucia + Consciencia (dif. 2)}.
 92| 
 93| # F8. Laboratorio {sala: Laboratorio}
 94| 
 95| :::leer
 96| Mesas de trabajo con microscopios, pipetas y gradillas de tubos. Una campana de extracción zumba. Contra la pared, una heladera de puerta de vidrio llena de viales con un líquido oscuro, casi negro, que brilla un poco cuando le da la luz. En la mesa de la isla, un cuaderno abierto con anotaciones a mano.
 97| :::
 98| 
 99| **Qué hay.** Donde se refina el Compuesto A. Los viales de la heladera son la producción de la semana. El cuaderno de protocolo anota dosis, tiempos y «pérdidas». Al fondo, la puerta de la cámara fría (F10).
100| 
101| **Qué pasa.** Entender el protocolo: @tirada{attributes.intelligence+skills.science|2|Inteligencia + Ciencia (dif. 2)} (el Doctorando). Con éxito, sabe qué cuadernos de F11 importan (la serie de dosis y «pérdidas», no los de contabilidad): llevárselos tarda un minuto en vez de tres, y suma 2 dados a la tirada de entender la agenda. Con fallo no distingue: hay que llevarse todos. Llevarse viales es posible, pero Salas los cuenta: cada uno que falta es +1 Peligro (una sola vez) y se nota al día siguiente. Quien se inyecte uno acá aplica las reglas de C4 (fiebre incluida), y Salas cuenta el vial al volver: detectados.
102| 
103| **Para el Narrador.** Con Salas, llega acá al minuto 1 de cada ronda y se queda cuatro. Quien oiga la llave de F11 tiene un minuto: salir a F7 y entrar en F6, o en F9 si tiene la llave. Ocultarse tras la campana pide @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)} por cabeza, y con fallo, detectados. F10 no es escondite: ella entra al minuto 5. Descubierta acá, Salas negocia (ver F11). *¿Y si rompen los viales?* Es un Ruido que ella oye: detectados.
104| 
105| # F9. Sala de servidores {sala: Sala de servidores}
106| 
107| :::leer
108| Dos racks a máxima potencia, un ruido de ventiladores que tapa todo lo demás y un aire acondicionado que gotea sobre una bandeja de plástico. Una consola con la pantalla bloqueada y una luz verde que parpadea cada tres segundos, como respirando.
109| :::
110| 
111| **Qué hay.** Las cámaras de la planta, el control de acceso y la copia de seguridad de los datos de los ensayos. La puerta está trabada con llave: @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}; con fallo, el chasquido (ver F7).
112| 
113| **Qué pasa.** Congelar las cámaras (F4, F5, F7): @tirada{attributes.intelligence+skills.technology|2|Inteligencia + Tecnología (dif. 2)}. Con éxito, quedan en bucle una hora; sin Salas, además, se puede borrar la grabación de la noche con una tirada igual. Copiar los datos de los voluntarios: @tirada{attributes.intelligence+skills.technology|3|Inteligencia + Tecnología (dif. 3)}; con éxito, la célula tiene los nombres de los durmientes y, entre ellos, un cronograma de turnos del ala de ensayos donde una cama lleva una marca «TC». Con fallo en cualquiera de las dos, la consola avisa: con Salas arriba, detectados; sin ella, la grabación queda sin borrar.
114| 
115| **Para el Narrador.** La marca «TC» es la pista menor del reloj de la Vigilia: cae en la cama y la fecha de la noche en que el reloj llegue a 4. Contá las noches que ya marcaste y decile a la mesa cuántas faltan. No dice qué es; la agenda de F11 lo explica, y junto a las iniciales de esa tabla (o la libreta de B6) se aclara. Con Salas arriba, la alarma salta en su pantalla.
116| 
117| # F10. Cámara fría {sala: Cámara fría}
118| 
119| :::leer
120| El frío pega en la cara. Puertas de congelador de acero, estantes con neveras portátiles y bolsas de sangre etiquetadas con números, no con nombres. Un termómetro de pared marca menos veinte. La puerta se queda abierta si no la empujan.
121| :::
122| 
123| **Qué hay.** La materia prima: sangre de los voluntarios del ensayo, clasificada por «lote». Se entra desde el laboratorio (F8), con la cerradura de F7. Una de las neveras portátiles lleva una etiqueta con la cruz del convento: dentro, bolsas más viejas con la misma cruz y un rótulo a mano, «Para la Priora». Los números de las bolsas son los de las pulseras de ensayo.
124| 
125| **Qué pasa.** Leer el rótulo no pide tirada; sostener lo que dice, sí: @tirada{attributes.resolve+skills.occult|2|Resolución + Ocultismo (dif. 2)}. Con éxito, saben de dónde sale el Compuesto A y asocian el número de cada bolsa con una cama del ala de ensayos. Con fallo pierden 1 punto de Voluntad (daño superficial) y quedan con la imagen de las camas en fila bajo la luz roja. Quedarse más de unos minutos sin abrigo trae frío: 1 de daño superficial por escena.
126| 
127| **Para el Narrador.** Con Salas, esta es la segunda parada de su ronda: entra por F8 al minuto 5 y se queda tres, buscando una bolsa de un lote. Quien esté acá lo oye por la puerta de F8; esconderse tras las neveras pide @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)} por cabeza, y con fallo, detectados. Sin ella, nadie viene. Si descubre a alguien acá, no pelea y no grita: deja la bolsa, levanta las manos y, con calma, empieza a hablar (ver F11).
128| 
129| # F11. Despacho de Salas {sala: Despacho de Salas}
130| tokens: dra-salas (oculto)
131| 
132| :::leer
133| Moqueta gris, revistas médicas y una pizarra llena de fórmulas y días. La lámpara del escritorio sigue encendida sobre cuadernos de tapa negra, una notebook cerrada y una hoja con una tabla de fechas y nombres. La silla guarda el calor de quien se levantó.
134| :::
135| 
136| **Qué hay.** Los **cuadernos del Compuesto A**, el objetivo, y la **agenda de cirugías**: camas y fechas, una columna «Quimera» (C. F. G., A. R. M., I. S. R.) y, al final, una «transferencia a continuidad». Solo está mientras Salas trabaja: se la lleva al irse. Sentada, cierra con llave por dentro; en su ronda, por fuera.
137| 
138| **Qué pasa.** La ventana es la ronda (F5): diez minutos desde la llave. Abrir: @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)} (1 minuto). Llevarse los cuadernos es @tirada{attributes.dexterity+skills.stealth|2|Destreza + Sigilo (dif. 2)} ⚑{metodo|+1|Robar los cuadernos del Compuesto A} (1 minuto con el Doctorando de F8, 3 sin él); con fallo se los llevan igual, pero dejan rastro: detectados. La agenda: fotografiarla (1 minuto) o llevarse la hoja no pide tirada, pero que falte cuenta como detectados. Entenderla: @tirada{attributes.intelligence+skills.investigation|2|Inteligencia + Investigación (dif. 2)} (2 minutos, o en el piso de Elías, con reintento; +2 dados con el éxito de F8): con éxito, «@npc{quimera-suelta|Quimera}» y el **reloj de la Vigilia** con la fecha de esa noche (*Acto 2*); con fallo, una tabla de iniciales (ver F9).
139| 
140| **Para el Narrador.** Anunciá el minuto 8 con pasos en F7: quien siga adentro la encuentra. *Sin Salas*: lámpara apagada, silla fría, sin agenda. La notebook, cifrada, no sirve sin el Informático y una semana; si Salas la extraña, detectados.
141| 
142| **Salas descubierta.** No pelea: quiere salir viva y con su notebook. «Pibe, no tenés idea de lo que estás tocando. Hablemos». A cambio de irse ofrece una verdad: «Están vivos. Si los desenchufan de golpe, se mueren». Si la dejan ir o le tocan el teléfono o la notebook, llama al matón: detectados. Cortarle el paso: @tirada{attributes.dexterity+skills.athletics|3|Destreza + Atletismo (dif. 3)}. Atada, la halla el matón a la una: detectados. Llevársela (seis tramos, el matón subiendo): +2 Peligro, presión de todos un escalón y Marcos al piso; matarla: +2 Peligro.
143| 
144| # F12. Sala de procedimientos {sala: Sala de procedimientos}
145| 
146| :::leer
147| Azulejo blanco, una camilla quirúrgica bajo una lámpara enorme apagada, una máquina de anestesia con la pantalla en negro. El carro de instrumental todavía tiene una gasa con sangre seca. Huele a lejía, y no alcanza. En el cubo de residuos, algo de plástico blanco, cortado limpio.
148| :::
149| 
150| **Qué hay.** Aquí se hacen las «cirugías» de la agenda: implantes de continuidad en voluntarios. En el cubo, una pulsera de Somnia cortada con el número de un ensayo, igual a los de F10. La puerta está cerrada: la credencial de F5 la abre, o @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}.
151| 
152| **Qué pasa.** Reconocer qué se operó aquí: @tirada{attributes.intelligence+skills.medicine|2|Inteligencia + Medicina (dif. 2)}. Con éxito, es cirugía de injerto, no de ensayo del sueño: huesos y glándulas, y cicatrices que no se cierran. Con fallo, la sensación queda sin nombre. El Limpiador huele que la lejía es de esta semana y que se limpió con prisa: lo último que se operó acá es reciente.
153| 
154| **Para el Narrador.** Que cada jugador diga qué hace su cazador ante la camilla, sin un empujón de tu parte. Salas no ofrece nada acá: la Operación es cosa del Epílogo y no de esta noche. Con Salas en la torre, esta sala está vacía y a oscuras; ella no viene salvo que la célula la haya traído a gritos. Lo que sí sale de acá es la pulsera cortada: va al corcho de Elías, en el piso, junto al resto de las pruebas de nueve años.
