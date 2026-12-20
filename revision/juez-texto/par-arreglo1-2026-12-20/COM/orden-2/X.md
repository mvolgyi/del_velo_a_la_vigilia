=== ARCHIVO: content/salas/comisaria-interior.md ===
  1| ---
  2| escena: comisaria-interior
  3| prefijo: G
  4| nombre: La comisaría provincial por dentro
  5| intro: La planta baja de la Comisaría Provincial de la Plaza de Manuel Azaña. Para cuando un PJ termina detenido (entrar armado, una pelea en la calle, el patrullero de la Alameda), para visitar a alguien en los calabozos o para colarse a mirar qué sabe la policía. Somnia tiene amigos aquí, y uno de ellos es el subinspector Gálvez.
  6| ---
  7| 
  8| # G1. Vestíbulo {sala: Vestíbulo}
  9| 
 10| :::leer
 11| Luz blanca, sillas de metal atornilladas al suelo y un olor a café de máquina. Una pareja espera sin hablar, con un papel doblado en la mano. Sobre la puerta y sobre las sillas, el ojo negro de una cámara. Al fondo, el arco de seguridad y un agente de uniforme que los mira entrar sin levantar del todo la vista. Del otro lado del arco se oyen pasos y una puerta que se cierra con llave.
 12| :::
 13| 
 14| **Qué hay.** La entrada pública, con cámaras que ve la sala de guardia (G9). A la derecha, la atención al ciudadano (G3); al fondo, el control de acceso (G2). La pareja espera noticias de su hijo, de diecinueve años, detenido anoche en una pelea; nadie les dice nada. Salidas: la plaza, G3 y G2.
 15| 
 16| **Qué pasa.** Los detenidos no reciben visitas, solo su abogado; el agente anota quién pregunta por quién. Escuchar el murmullo del mostrador y del arco: @tirada{attributes.wits+skills.awareness|2|Astucia + Consciencia (dif. 2)}. Éxito: hay abajo un borracho, el chico de la pelea y, pasadas las dos, «uno de la pulsera, el raro que trajo la Local». Fallo: solo café y teclas, y el agente de la puerta se queda con sus caras. Crítico: además, a las cuatro y media «viene el coche de siempre» por el garaje.
 17| 
 18| **Para el Narrador.** El reloj de la noche; las demás salas remiten acá.
 19| 
 20| - 23:00. Gálvez fuma en la plaza quince minutos (G5).
 21| - 01:00. El hombre de traje de Somnia llega y espera en G6 hasta el traslado.
 22| - 02:00. La Policía Local trae al durmiente (G14); lo fichan cuarenta minutos (G11).
 23| - 02:30. El agente del mostrador cruza al Bar Azaña media hora: G3 sin atender y el del arco, solo (G2).
 24| - 03:00. Gálvez interroga al durmiente veinte minutos, con el de traje mirando (G6, G7), y deja firmado el traslado en G11.
 25| - A los 15 y a los 45 minutos de cada hora. Ronda por el pasillo y los calabozos (G10, G13).
 26| - 04:30. Una llamada de «Jefatura» hace abrir el portón (G9); entra el sedán (G12).
 27| - 05:00. Despierta el borracho (G16). Gálvez puede soltar a un PJ (G5).
 28| - 06:00. Relevo, veinte minutos: cuatro agentes en G9; en G10, +1 dado para esconderse.
 29| - 07:00. Abogado de oficio; sale el chico (G11). 09:00: sueltan al borracho.
 30| 
 31| Antes de las 02:00, G14 está vacía; después de las 04:30, ya se llevaron al durmiente (se lo sigue hasta Carretería o se lo deja ir). De día no hay sedán ni traje. Tope: +2 Peligro por visita, sin contar pelea ni fuga. Detenido: G2, G11, G13–G16. Visitar: G1, G2, G5. Colarse: G3, G10, G4, G5.
 32| 
 33| # G2. Control de acceso {sala: Control de acceso}
 34| tokens: agente-policia
 35| 
 36| :::leer
 37| Un arco detector, una cinta de rayos X y un agente detrás de una mesa con un monitor. Junto a la cinta, una bandeja de plástico con llaves, monedas y un cinturón que nadie vino a buscar. En la pared, un cartel con la silueta de un cuchillo tachada en rojo y, debajo, un pulsador de alarma con el vidrio intacto.
 38| :::
 39| 
 40| **Qué hay.** El arco pita con cualquier arma, incluidos los cuchillos y las herramientas del Limpiador. La puerta de seguridad hacia el pasillo de servicio (G10) se abre con tarjeta desde la mesa del agente. El monitor muestra la cinta y el vestíbulo. El pulsador de alarma manda al arco a los dos agentes de G9.
 41| 
 42| **Qué pasa.**
 43| 
 44| - Entrar armado y que pite: el agente lo registra, lo esposa con calma y lo manda al ingreso (G11). Es una noche en el calabozo y +1 Peligro.
 45| - Pasar algo chico por la cinta: @tirada{attributes.dexterity+skills.larceny|3|Destreza + Latrocinio (dif. 3)}, dif. 2 mientras el del mostrador está en el bar. Con un fallo, el objeto aparece en el monitor.
 46| - «Hablar con Gálvez»: @tirada{attributes.charisma+skills.persuasion|3|Carisma + Persuasión (dif. 3)}. Éxito: un pase de visitante y una escolta hasta el despacho (G5). El pase pide nombre y documento: con los reales, queda anotado (+1 Peligro); uno falso pide @tirada{attributes.manipulation+skills.subterfuge|3|Manipulación + Subterfugio (dif. 3)}, y con un fallo el agente llama a Gálvez antes de dejarlos pasar. Fallo de la Persuasión: «sin cita no se pasa».
 47| - Pasar por abogado de oficio, con traje y carpeta: @tirada{attributes.manipulation+skills.subterfuge|3|Manipulación + Subterfugio (dif. 3)}. Éxito: el agente llama abajo y los deja ver a un detenido a través de la ventanilla (G13). Fallo: pide el número de colegiado; el siguiente fallo es un registro completo y una noche en el calabozo.
 48| 
 49| **Para el Narrador.** Un agente que ve a alguien armado no pelea: pide refuerzo. Pelear acá es +1 Peligro y una orden de busca; no lo ofrezcas, pero no lo prohíbas. ¿Y si pulsan la alarma? Los dos de G9 llegan en tres minutos, dejan la consola sola y no encuentran nada; el que la pulsó queda en la cámara.
 50| 
 51| # G3. Atención al ciudadano {sala: Atención al ciudadano}
 52| tokens: agente-policia
 53| 
 54| :::leer
 55| Un mostrador largo detrás de mamparas de vidrio, un dispensador de turnos que marca el 47 y filas de sillas de plástico. Un agente toma una denuncia a dos dedos en un teclado viejo; la mujer que denuncia repite el mismo nombre de calle tres veces. En el fondo, una puerta gris con un cartel de «Solo personal».
 56| :::
 57| 
 58| **Qué hay.** Donde se ponen las denuncias. La puerta del fondo da al pasillo de servicio (G10) y está trabada; los folletos del mostrador ofrecen citas para el DNI y el pasaporte. Salidas: G1 y, por la puerta de personal, G10.
 59| 
 60| **Qué pasa.** Denunciar a Somnia con el nombre real de un PJ es +1 Peligro. A los agentes les dijeron que toda denuncia que nombre a la clínica va a la bandeja de Gálvez: el papel llega a su despacho a la mañana siguiente, pero el agente le escribe esa misma noche y Gálvez baja a mirar quién denuncia (G5). Con un nombre falso hace falta documento: @tirada{attributes.manipulation+skills.subterfuge|3|Manipulación + Subterfugio (dif. 3)}. Éxito: la denuncia entra con ese nombre y el papel queda archivado en un rincón. Fallo: el agente nota el documento dudoso y llama al ingreso. Forzar la puerta del fondo: @tirada{attributes.dexterity+skills.larceny|3|Destreza + Latrocinio (dif. 3)}. Éxito: se abre sin ruido. Fallo: hace ruido y el agente del mostrador levanta la vista (si está).
 61| 
 62| **Para el Narrador.** Dejá que la mesa hable con el agente sin dramatismo: toma nota, es amable, dice «le llamaremos». La puerta de personal se abre sola desde dentro, y el que la fuerza a las 02:30 no tiene a nadie mirando.
 63| 
 64| # G4. Oficinas de Policía Judicial {sala: Oficinas de Policía Judicial}
 65| tokens: agente-policia
 66| 
 67| :::leer
 68| Escritorios llenos de carpetas, una pizarra con fotos de casos unidas con flechas de rotulador y un archivador abierto, con un cajón a medio cerrar. A esta hora, una sola agente teclea con auriculares puestos y una taza de té frío junto al teclado. La pantalla del fondo deja ver un parte a medio escribir.
 69| :::
 70| 
 71| **Qué hay.** En la pizarra, entre robos y un caso de tráfico, una foto del muelle de carga de Somnia la noche del apagón, tomada desde una cámara de tráfico, con una nota con la letra de Gálvez: Judicial la tuvo esa misma noche. En el archivador, un expediente de hace nueve años con el nombre de @npc{elias-roca|Elías Roca}, archivado «por falta de pruebas»: cuatro denuncias de desaparición de gente de Huelin, la foto de un garaje y la declaración de Elías, cruzada con rotulador. En el portátil de la agente, el parte a medio escribir. Se llega por G10.
 72| 
 73| **Qué pasa.** Leer el expediente sin que la agente lo note: @tirada{attributes.dexterity+skills.stealth|2|Destreza + Sigilo (dif. 2)} para llegar al archivador e @tirada{attributes.intelligence+skills.investigation|2|Inteligencia + Investigación (dif. 2)} para dar con la carpeta. Éxito en las dos: tienen el contenido. Fallo en la primera: la agente se quita un auricular y pregunta si buscan a alguien; sin una excusa, llama al control. Fallo en la segunda: se llevan una carpeta equivocada. Crítico: el expediente se archivó por orden de arriba, con una firma ilegible de un jefe de entonces y el sello de Judicial; Gálvez heredó el caso. Leer el parte del portátil: @tirada{attributes.intelligence+skills.technology|2|Inteligencia + Tecnología (dif. 2)}; éxito, es el del durmiente de la Alameda, con el código de su pulsera y una línea: «Informar a Gálvez»; fallo, la agente se da vuelta.
 74| 
 75| **Para el Narrador.** Elías nunca les contó que la policía lo interrogó: que lo descubran explica por qué descarta ir a la yuta. Si le muestran la copia, baja la mirada: «—Ya sabía lo que decía ahí. No quise que lo leyeran ustedes.»
 76| 
 77| # G5. Despacho de Gálvez {sala: Despacho de Gálvez}
 78| tokens: galvez (oculto)
 79| 
 80| :::leer
 81| Un despacho con persianas a medio bajar, un cenicero lleno aunque está prohibido fumar y una foto enmarcada de un hombre de bigote con un pez enorme. En la bandeja de entrada, un sobre sin remitente, abierto.
 82| :::
 83| 
 84| **Qué hay.** El @npc{galvez|subinspector Gálvez} cobra de Somnia desde hace años. Está acá casi toda la noche, salvo a las 23:00 y a las 03:00 (G1). El sobre se lee sin tirada: efectivo y una tarjeta de la clínica con un número a mano. En un cajón con llave, una lista de matrículas con fecha y hora, las que Somnia le pidió vigilar. Si la célula ya sacó el @vehiculo{seat-celula|Seat de la célula} del garaje y pasó una noche, su matrícula está; si no, la última es la del utilitario de Elías, de la semana pasada. Se entra por G10; la puerta lateral da a G6.
 85| 
 86| **Qué pasa.**
 87| 
 88| - Sacarlo: una denuncia en G3 que nombre a la clínica lo hace bajar diez minutos, y ve la cara de quien denuncia.
 89| - Buscar sin que esté: @tirada{attributes.wits+skills.investigation|2|Astucia + Investigación (dif. 2)} para dar con el cajón justo (hay dos); fallo, abren el otro y pierden cinco minutos. La cerradura: @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}; con un fallo queda forzada y Gálvez lo nota (+1 Peligro).
 90| - Si llegan con escolta (G2): los recibe con la puerta abierta, sin levantarse. Tiene cuatro nombres de empleados que «se llevaron datos» y ninguna foto. Con nombres reales los reconoce. Persuadirlo: @tirada{attributes.manipulation+skills.persuasion|3|Manipulación + Persuasión (dif. 3)}. Éxito: admite dos denuncias de pacientes de la clínica archivadas por orden de «Jefatura», sin nombrar a Somnia. Fallo: «Pasen por Atención». Toda visita voluntaria es +1 Peligro y una llamada a la tarjeta apenas se van.
 91| - Presionarlo con fotos del sobre y de la lista: @tirada{attributes.manipulation+skills.intimidation|2|Manipulación + Intimidación (dif. 2)}; sin prueba, dif. 4. Éxito: cede; cuenta lo que sabe (las denuncias que archivó, los cuatro empleados, que el número lo atiende «Seguridad corporativa») y, si hace falta, suelta a un detenido (G14). Fallo: se hace el sordo y llama a ese número (+1 Peligro). Crítico: queda de informante.
 92| 
 93| **Para el Narrador.** Gálvez es corrupto, no un monstruo: tiene deudas, se convenció de que es «seguridad privada que se pasa un poco» y le teme a Marcos sin saber qué es. Acorralado, quema la lista, llama a la tarjeta y se ampara en el procedimiento. Solo se quiebra si lo graban. Con un PJ sin cargos en sus manos, puede soltarlo «por cortesía» a las cinco, con un coche de Somnia detrás (+1 Peligro). «Esto viene de muy arriba, chaval. Yo no te he visto.»
 94| 
 95| # G6. Sala de observación {sala: Sala de observación}
 96| 
 97| :::leer
 98| Un cuarto a oscuras con una mesa, un equipo de grabación y un vidrio que del otro lado es un espejo. Se oye todo lo que pasa en la sala de interrogatorios. Un hombre de traje, sentado de espaldas, mira el vidrio; lleva una credencial de visitante en la solapa, dada vuelta sobre el pecho, y tiene un vaso de plástico a medio tomar.
 99| :::
100| 
101| **Qué hay.** Desde acá se ve y se graba G7. La única puerta da al despacho de Gálvez (G5). Un monitor repite la imagen de la cámara del techo de G7, y la grabadora guarda el audio con la fecha y la hora. El hombre de traje es de Somnia y está desde la 01:00 hasta el traslado; el agente que le trae café no le pregunta nada.
102| 
103| **Qué pasa.** Si interrogan a un PJ, el de traje mira, y lo que el PJ diga queda anotado. Si no hay PJ, a las 03:00 Gálvez sienta al durmiente en G7, y la sesión es la que se espía: Gálvez le pregunta quién es y quién lo dejó salir, y el durmiente repite «Ella reza. Me pide que vuelva». El de traje solo hace una pregunta, por el micrófono: «¿Dónde reza?». Se aprende que Somnia no sabe qué quiere decir y quiere saberlo. Entrar sin que el de traje lo note: @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)}. Éxito: ven la sesión entera y pueden copiar la grabación con @tirada{attributes.intelligence+skills.technology|2|Inteligencia + Tecnología (dif. 2)}; con un fallo, el archivo queda marcado. Fallo al entrar: el de traje se da vuelta, sonríe sin decir nada y sale a buscar a Gálvez; la sesión se corta y la célula tiene diez minutos antes de que busquen en la sala (+1 Peligro).
104| 
105| **Para el Narrador.** El hombre de traje es una de las caras de Somnia que más seguido se ven por la comisaría; que no diga su nombre. Si lo siguen al salir, lo esperan el sedán negro y un @npc{maton-somnia|matón} al volante. Fuera de esas horas, la sala está vacía.
106| 
107| # G7. Sala de interrogatorios {sala: Sala de interrogatorios}
108| 
109| :::leer
110| Una mesa de acero atornillada al suelo con una argolla para las esposas, dos sillas y un espejo grande en la pared. El fluorescente del techo parpadea cada pocos segundos. En la mesa, un cenicero de aluminio limpio y una botella de agua con la tapa puesta.
111| :::
112| 
113| **Qué hay.** La mesa con la argolla, dos sillas y el espejo que da a G6. La cámara del techo graba todo. Interroga Gálvez o un agente de Judicial; el abogado de oficio, si llega, se sienta junto al detenido y puede cortar la sesión.
114| 
115| **Qué pasa.** Aguantar un interrogatorio sin dar nombres: @tirada{attributes.composure+skills.subterfuge|3|Compostura + Subterfugio (dif. 3)}. Éxito: la sesión termina con una amenaza vaga y vuelta a la celda. Fallo: la policía tiene un nombre, y Somnia también, porque el de traje de G6 lo apunta (+1 Peligro). Crítico: Gálvez deja caer que la clínica ya buscó a Elías Roca hace nueve años. Darse cuenta de que el que pregunta sabe cosas que no debería: @tirada{attributes.wits+skills.insight|2|Astucia + Perspicacia (dif. 2)}. Éxito: la pregunta viene con un guion, con la hora del apagón y que son cuatro. Fallo: solo nota que el policía está cansado. Si el PJ habla, cuesta +1 Peligro y un escalón de presión más para cada Piedra de Toque que nombre; un PJ detenido ya subió un escalón por la noche.
116| 
117| **Para el Narrador.** Gálvez pregunta lo que Somnia le pasó: dónde están los otros tres, qué se llevaron de la clínica y para quién trabaja Elías Roca. No amenaza con violencia; amenaza con cargos, con la Piedra de Toque del PJ y con el juez. Si el PJ pide abogado, la sesión se corta y el de oficio llega a las 07:00. «Yo solo quiero que esto se arregle, chaval. Dime dónde están y te vas a casa.» Los otros tres deciden si esperan al abogado de oficio o lo sacan antes. ¿Y si el PJ acepta hablar? Que dé lo que quiera: lo importante es que Gálvez le crea, y que Somnia lo sepa antes del amanecer.
118| 
119| # G8. Armería {sala: Armería}
120| 
121| :::leer
122| Taquillas de acero con candado, un armero cerrado con candado doble y un mostrador con un libro de registro abierto. En una caja de plástico transparente, bajo el mostrador, bolsas con etiqueta: una navaja, un bate, una pistola de balines. Huele a aceite de armas y a metal frío.
123| :::
124| 
125| **Qué hay.** Las armas reglamentarias (unas ocho @item{pistola-liviana|pistolas} y cuatro @item{escopeta|escopetas}) y lo incautado: navajas, bates, un @item{taser|táser}, una escopeta de caza recortada. Cada pieza lleva número de serie en el libro. No hay munición especial, ni explosivos, ni plata. La puerta da al pasillo de servicio (G10) y está trabada; la llave cuelga del tablero de G11.
126| 
127| **Qué pasa.** La armería no es una tienda. Las reglamentarias no se pueden sacar: faltan en el conteo del relevo de las seis, salta la alarma y la célula pasa a ser fugitiva (+1 Peligro por arma y una orden de busca). Las incautadas salen sin ruido, pero alguien las echa de menos en el inventario de la semana (+1 Peligro a los pocos días). Forzar la puerta sin llave: @tirada{attributes.dexterity+skills.larceny|3|Destreza + Latrocinio (dif. 3)}; con un fallo suena y la ronda de los 45 la encuentra. Abrir el armero: dos candados, una tirada por cada uno, @tirada{attributes.dexterity+skills.larceny|3|Destreza + Latrocinio (dif. 3)}. El primer fallo no suena; el segundo sí, y el agente de G9 sube a mirar: un tercero no cambia nada, ya vienen. Recuperar lo propio es lo único gratis: lo que a un PJ le quitaron en el ingreso y no es un arma vuelve en la bolsa al salir; un arma queda acá como prueba.
128| 
129| **Para el Narrador.** Dejalo claro antes de que nadie lo intente: esto convierte a la célula en enemiga del Estado. Un arma incautada alcanza para una pelea; una reglamentaria alcanza para una orden de busca.
130| 
131| # G9. Sala de guardia {sala: Sala de guardia}
132| tokens: agente-policia x2
133| 
134| :::leer
135| Una consola larga con una pared de monitores en blanco y negro, una radio que habla sola y dos sillas giratorias. Un vaso de café se enfría junto al teclado. En una pantalla, el vestíbulo; en otra, el garaje; en una tercera, la plaza, con el toldo verde del bar encendido al fondo.
136| :::
137| 
138| **Qué hay.** Las cámaras de toda la comisaría y de la plaza. La grabación de la noche se guarda acá 72 horas. Desde la consola se abre el portón del garaje (G12) y la reja de los calabozos. Dos agentes cubren la sala: uno atiende la radio y el otro, los monitores. Se llega por G10.
139| 
140| **Qué pasa.** Con los dos agentes adentro no se toca la consola. Para apartarlos hay dos vías: el pulsador de alarma de G2 (los dos corren al arco, tres minutos) o un detenido que arma jaleo en G13 (baja uno, tres minutos). Entrar armados o en el relevo es pelea. Con la consola libre: borrar o copiar una grabación, o abrir el portón, @tirada{attributes.intelligence+skills.technology|3|Inteligencia + Tecnología (dif. 3)}. Éxito: desaparece la prueba de que un PJ estuvo acá, o la célula se lleva la copia, o el portón se abre sin llamada. Fallo: el sistema deja una marca y el agente la ve en diez minutos: alarma y +1 Peligro. Crítico: además, ven en el registro la hora a la que entra el sedán de Somnia al garaje. Escuchar la radio: @tirada{attributes.wits+skills.awareness|2|Astucia + Consciencia (dif. 2)}; éxito, saben si hay un aviso por la célula; fallo, estática.
141| 
142| **Para el Narrador.** Es la sala que lo ve todo; si la célula entra sin plan, es la que más pronto la pone en el parte. A las 04:30 la llamada de «Jefatura» pide abrir el portón para un traslado, y el agente no pregunta de qué.
143| 
144| # G10. Pasillo de servicio {sala: Pasillo de servicio}
145| 
146| :::leer
147| Un pasillo largo de linóleo gastado con puertas a los dos lados y avisos clavados con chinchetas. Se oye un teléfono sonar lejos y nadie contestarlo. Al fondo, una reja con un cartel: CALABOZOS. En el techo, junto a la reja, una cámara con un piloto rojo.
148| :::
149| 
150| **Qué hay.** Une todo lo que no es público: oficinas, despacho, armería, sala de guardia, ingreso y calabozos. En los avisos, el cuadrante de turnos. Siempre hay alguien caminando con una carpeta en la mano.
151| 
152| **Qué pasa.** Dos agentes hacen la ronda por el pasillo a los 15 y a los 45 minutos, de G4 a la reja de G13, y tardan seis minutos. Contar los tiempos: @tirada{attributes.wits+skills.awareness|2|Astucia + Consciencia (dif. 2)}. Éxito: saben cuándo cruzan; fallo: calculan mal y esconderse es dif. 3. Esconderse en una sala vacía cuando pasan: @tirada{attributes.dexterity+skills.stealth|2|Destreza + Sigilo (dif. 2)}. Éxito: pasan de largo. Fallo: «¿Qué hace usted aquí?»; salir con @tirada{attributes.manipulation+skills.subterfuge|3|Manipulación + Subterfugio (dif. 3)} o quedar detenido.
153| 
154| **Para el Narrador.** La cámara de la reja cubre todo el pasillo y su imagen sale en G9: si alguien la tapa, el agente de monitores se da cuenta en segundos. El relevo está en la lista de G1.
155| 
156| # G11. Ingreso de detenidos {sala: Ingreso de detenidos}
157| tokens: agente-policia (oculto)
158| 
159| :::leer
160| Un mostrador alto, un escáner de huellas y una regla pintada en la pared para las fotos. En un banco de acero, las argollas para esposar a quien espera su turno. Detrás del mostrador, un tablero con llaves numeradas colgadas de ganchos y un formulario con tres copias en papel de calco.
161| :::
162| 
163| **Qué hay.** Todo detenido pasa por acá: huellas, foto, vaciar los bolsillos en una bolsa con su nombre y firma. Del tablero cuelgan las llaves de las celdas, de la reja (G13) y de la armería (G8), y la tarjeta del garaje (G12). El agente de ingreso aparece solo cuando entra alguien; fuera de eso, la sala está vacía. A las 03:00 queda sobre el mostrador el «traslado hospitalario» firmado por Gálvez, con el código de la pulsera del durmiente.
164| 
165| **Qué pasa.** Lo de Somnia que un PJ lleve en los bolsillos se anota y llega a Gálvez. Con nombre real queda fichado (+1 Peligro). Un nombre falso: @tirada{attributes.manipulation+skills.subterfuge|3|Manipulación + Subterfugio (dif. 3)}; éxito, la huella no coincide con ninguna ficha por una noche; fallo, lo delata.
166| 
167| Cuánto dura. Una noche de calabozo cuenta como salida para el reloj de la Vigilia y sube un escalón la presión de su Piedra de Toque.
168| 
169| - Armado en el arco: sale a la mañana con una multa y el arma retenida.
170| - Pelea con un agente: lo ve el juez a media mañana; fianza de 1.500 euros, u otra noche (segunda salida y otro escalón).
171| - El patrullero de la Alameda: identificación y una noche.
172| 
173| Cómo salen:
174| 
175| - Abogado de oficio, a las 07:00: sueltan con cargos; queda la ficha.
176| - Uno privado, 600 euros y tres horas: quien paga lo hace con nombre real y su Piedra de Toque sube un escalón.
177| - Una fuga por el garaje (G12): +1 Peligro y una orden de busca.
178| - Gálvez, a las 05:00: pide un nombre a cambio (Elías o una Piedra de Toque, que sube un escalón) y un coche de Somnia los sigue (+1 Peligro).
179| 
180| **Para el Narrador.** Un PJ detenido es una escena, no un castigo. La bolsa vuelve al salir, salvo las armas y lo que Gálvez se haya quedado. Elegí quién comparte pasillo con el PJ: el chico (G15), el borracho (G16), el durmiente (G14) o nadie.
181| 
182| # G12. Garaje de detenidos {sala: Garaje de detenidos}
183| 
184| :::leer
185| Un garaje de hormigón con manchas de aceite y un portón basculante cerrado. Huele a gasoil. Una cámara en cada esquina y un furgón con las puertas traseras abiertas, vacío. Junto a la puerta que da al ingreso, un timbre con un cartel: «Llamar y esperar».
186| :::
187| 
188| **Qué hay.** Los furgones descargan acá, lejos de la vista de la plaza. El portón se abre solo desde la sala de guardia (G9), y la puerta peatonal al ingreso (G11) tiene un lector de tarjeta (la tarjeta cuelga del tablero de G11). Es la ruta para sacar a alguien sin pasar por el vestíbulo, o para que Somnia se lleve a alguien sin papeles.
189| 
190| **Qué pasa.** A las 04:30 el portón se abre para un @vehiculo{sedan-somnia-1|sedán negro} sin matrícula a la vista: el hombre de traje y un @npc{maton-somnia|matón} al volante recogen al durmiente de la celda 1 (G14) con el papel firmado por Gálvez, y se lo llevan a Carretería. Esconderse a verlo: @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)}. Éxito: ven la entrega (el durmiente sube descalzo, sin que nadie lo ayude, y se sienta atrás con las manos sobre las rodillas) y siguen el sedán hasta el muelle de carga de Somnia. Fallo: las cámaras los ven y el agente de la consola llama (+1 Peligro). Colarse detrás de un furgón o del sedán cuando el portón se abre: @tirada{attributes.dexterity+skills.athletics|3|Destreza + Atletismo (dif. 3)}. Éxito: salen a la calle. Fallo: el conductor los ve y frena. Si el durmiente ya no está, el hombre de traje encuentra la celda vacía: Gálvez revuelve la comisaría y Somnia busca en la ciudad.
191| 
192| **Para el Narrador.** El garaje es la salida de verdad; la ruta paso a paso está en G14. Sacar a alguien por acá es +1 Peligro (el mismo de G14 si es el mismo PJ): el portón se abre a la vista de las cámaras de la plaza. Ni el de traje ni el matón pelean con policía a la vista; sonríen y enseñan el papel.
193| 
194| # G13. Pasillo de calabozos {sala: Pasillo de calabozos}
195| 
196| :::leer
197| Un pasillo estrecho de hormigón, luz de tubo que zumba y tres puertas de acero con ventanilla. Del fondo llega el olor del desinfectante, y de una de las celdas, una voz que canta bajito, una sola frase repetida, en una lengua que no se entiende.
198| :::
199| 
200| **Qué hay.** Las tres celdas están ocupadas: el durmiente (G14), el chico (G15) y el borracho (G16). La reja del pasillo de servicio se abre con llave desde el ingreso. Hablar a través de una ventanilla no requiere tirada. Una cámara en el techo del fondo y un interfono que da a la sala de guardia.
201| 
202| **Qué pasa.** Los agentes hacen la ronda a los 15 y a los 45 minutos, con una linterna y un vistazo a cada ventanilla. Abrir una celda sin llave: @tirada{attributes.dexterity+skills.larceny|3|Destreza + Latrocinio (dif. 3)}. Éxito: la puerta cede sin ruido. Fallo: el cerrojo chilla y el agente de la sala de guardia lo oye por el interfono; en tres minutos baja a mirar. Crítico: la puerta cede sin que la cámara lo vea. Si la célula lleva a un detenido por acá, el agente de ingreso (G11) lleva las llaves y los acompaña.
203| 
204| **Para el Narrador.** La voz que canta es el durmiente de G14 (desde las 02:00), y lo que canta es un fragmento de rezo que él no sabe de dónde le sale. Si un PJ habla con alguien por la ventanilla, que sea breve: la ronda se asoma a los 15 y a los 45 minutos.
205| 
206| # G14. Calabozo 1 {sala: Calabozo 1}
207| tokens: durmiente (oculto)
208| 
209| :::leer
210| Un banco de hormigón, un inodoro de acero sin tapa y una manta gris doblada. En el banco, un hombre joven con una pulsera de plástico mira la pared sin parpadear. Tiene los pies descalzos, un pijama de hospital y un hilo de voz que sigue cantando.
211| :::
212| 
213| **Qué hay.** Un @npc{durmiente} de Somnia, con su pulsera: un código de paciente, sin nombre. La @vehiculo{patrulla-policia|patrulla} de la Policía Local lo recogió a las 02:00 en la Alameda, descalzo, y lo trajo «por conducta extraña». Gálvez se enteró por la pulsera y marcó el número de la tarjeta.
214| 
215| **Qué pasa.** Hablarle: @tirada{attributes.charisma+skills.insight|2|Carisma + Perspicacia (dif. 2)}. Éxito: dice que la mujer le dijo que se despertara, que ya vienen a buscarlo y que no quiere volver a dormirse. Fallo: solo canta. No hay alta legal sin Gálvez: se lo saca por la ruta del garaje o presionando a Gálvez (G5).
216| 
217| La ruta, en cuatro pasos:
218| 
219| - Celda y reja: las llaves y la tarjeta del garaje cuelgan del tablero de G11, sin tirada si el ingreso está vacío; sin llave, la celda es @tirada{attributes.dexterity+skills.larceny|3|Destreza + Latrocinio (dif. 3)}. La cámara de la reja los delata: desde que la cruzan, el agente de monitores baja en tres minutos, salvo que lo hayan apartado (G9).
220| - Los tramos: celda a pasillo, reja a ingreso (por G10), ingreso a garaje y garaje a la calle. Está anémico y no corre: por tramo, @tirada{attributes.strength+skills.athletics|2|Fuerza + Atletismo (dif. 2)} a quien lo guía. Fallo: se cae o canta más fuerte, y baja el agente de G9.
221| - La pulsera se corta sin tirada, en la celda; cortada, Somnia no lo ubica por el código. Sin cortar, la ambulancia lo busca la noche siguiente.
222| - El portón se abre solo desde G9: alguien en la consola (@tirada{attributes.intelligence+skills.technology|3|Inteligencia + Tecnología (dif. 3)}), o a las 04:30, con el sedán (G12).
223| 
224| Llevárselo es +1 Peligro: Somnia sabe quién fue. Con el papel firmado en la mano, el agente que los frene en G10 o G13 no pregunta (Subterfugio dif. 2 en vez de 3); con un agente a la vista y un tramo fallado, acaban en la celda de al lado. La salida más barata es Gálvez (G5): suelta al durmiente con un alta, sin garaje ni portón, por el mismo +1 Peligro, porque a las 04:30 el sedán encuentra la celda vacía.
225| 
226| **Para el Narrador.** Cuidarlo sin pedir nada es una escena de Fe; estudiarlo, de Método. Dejarlo también es una opción: a las 04:30 el sedán se lo lleva (G12) y Gálvez no vuelve a mencionarlo.
227| 
228| # G15. Calabozo 2 {sala: Calabozo 2}
229| 
230| :::leer
231| Un chico de unos diecinueve años, sentado en el banco, con una ceja abierta y la camisa rota en el cuello. Mira la ventanilla cada vez que se mueve algo en el pasillo. En la pared, sobre el banco, alguien rayó una cruz en la pintura y, debajo, «14/11».
232| :::
233| 
234| **Qué hay.** El hijo de la pareja del vestíbulo, detenido anoche en una pelea a la salida de un bar. Sin antecedentes; nadie le dijo nada ni lo dejó llamar. La cruz y la fecha son de hace nueve años, de la noche en que cayó la célula de Elías.
235| 
236| **Qué pasa.** Hablarle por la ventanilla no pide tirada: pide que sea breve. Quiere que le digan a sus padres que está bien; si alguien lo hace en G1, la madre le aprieta la mano y no dice nada. Oyó al de la pulsera cantar toda la noche, vio entrar a la Local con él y, si le preguntan por la cruz, dice que ya estaba. Sale a las 07:00 con el abogado de oficio. Si hay que ocultarse, no sirve: la celda está ocupada y la ventanilla se abre en la ronda.
237| 
238| **Para el Narrador.** Es el costo humano de la noche: un chico que no sabe nada y paga por una pelea. La celda donde pasó la noche Elías Roca después de que cayera su célula: si él está con los PJ, se queda mirando la cruz y no dice nada. Solo si alguien le pregunta, contesta que le tomaron declaración y que no volvió a hablar con la policía.
239| 
240| # G16. Calabozo 3 {sala: Calabozo 3}
241| tokens: detenido-borracho
242| 
243| :::leer
244| Un hombre duerme en el banco con un zapato puesto y el otro bajo el banco. Ronca, y cada tanto murmura «Larios», como quien pide la cuenta. Huele a vino y a sudor frío.
245| :::
246| 
247| **Qué hay.** El @npc{detenido-borracho|detenido}, de cincuenta y tantos, apresado por romper un escaparate en Larios. No le pongas nombre propio: nadie en la comisaría lo llama de otro modo que «el del escaparate». Es el calabozo de las noches normales; si un PJ termina detenido, va acá. La botella que llevaba se la quedaron en el ingreso, como todo lo demás.
248| 
249| **Qué pasa.** Despierta a las 05:00 y habla mucho. Si lo dejan, cuenta lo que vio la semana pasada en la Malagueta: un hombre entrando en el mar con la ropa puesta, ardiendo de fiebre, que humeaba en el agua y que no salió. «Tenía el pecho abierto, quillo, y no sangraba.» Que lo diga como lo diría un borracho. Sacarle más: @tirada{attributes.charisma+skills.streetwise|2|Carisma + Callejeo (dif. 2)}. Éxito: ubica al hombre del mar en la playa y en una farmacia de la Alameda, donde compraba vendas. Fallo: se pone a cantar y se duerme. Crítico: añade que hace unas noches se llevaron a uno de otra celda en un coche negro, sin firmar.
250| 
251| **Para el Narrador.** Es un pase de información para quien termine acá o le hable por la ventanilla. Nadie le cree, y por eso nada de lo que dice sale en un parte. Conecta con la Malagueta y con la Alameda: es la @npc{quimera-suelta|Quimera}. Si lo sacan de acá no pasa nada: pagar el escaparate lo suelta a las 09:00.
