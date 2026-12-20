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
 14| **Qué hay.** La entrada pública, con cámaras sobre la puerta y sobre las sillas (las ve la sala de guardia, G9). A la derecha, la atención al ciudadano (G3). Al fondo, el control de acceso (G2): todo lo que siga más allá pasa por el arco. La pareja espera noticias de su hijo, detenido anoche por una pelea a la salida de un bar; nadie les dice nada.
 15| 
 16| **Qué pasa.** Los detenidos no reciben visitas: solo su abogado. A la familia le dan una hora aproximada y un banco, y el agente apunta quién pregunta por quién. Escuchar el murmullo del mostrador y del arco: @tirada{attributes.wits+skills.awareness|2|Astucia + Consciencia (dif. 2)}. Con éxito, la célula se entera de que hay tres detenidos abajo: un borracho por romper un escaparate, el chico de la pelea y «uno de la pulsera, el raro que trajo la Local, y no ha venido nadie a por él». Con un fallo, solo oyen café y teclas, y el agente de la puerta se queda con sus caras. Con un crítico, además, oyen que a las cuatro y media «viene el coche de siempre» por el garaje.
 17| 
 18| **Para el Narrador.** Es la sala donde un PJ libre se entera de que alguien está dentro, sin que haga falta una tirada de más. La rutina de la noche: uno de los agentes cubre el arco y otro el mostrador, y hacia las dos y media uno de los dos cruza al Bar Azaña a por café. Dura media hora, y mientras tanto el arco queda vigilado por una sola persona.
 19| 
 20| # G2. Control de acceso {sala: Control de acceso}
 21| tokens: agente-policia
 22| 
 23| :::leer
 24| Un arco detector, una cinta de rayos X y un agente detrás de una mesa con un monitor. Junto a la cinta, una bandeja de plástico con llaves, monedas y un cinturón que nadie vino a buscar. En la pared, un cartel con la silueta de un cuchillo tachada en rojo y, debajo, un pulsador de alarma con el vidrio intacto.
 25| :::
 26| 
 27| **Qué hay.** El arco pita con cualquier arma, incluidos los cuchillos y las herramientas del Limpiador. La puerta de seguridad hacia el pasillo de servicio (G10) se abre con tarjeta desde la mesa del agente. El monitor muestra la cinta y la cámara del vestíbulo; no hay otro ángulo.
 28| 
 29| **Qué pasa.** Entrar armado y que pite: el agente lo registra, lo esposa con calma y lo manda al ingreso (G11). Es una noche en el calabozo y +1 Peligro. Pasar algo chico sin que lo vean en la cinta: @tirada{attributes.dexterity+skills.larceny|3|Destreza + Latrocinio (dif. 3)}; con un fallo, el objeto aparece en el monitor. Convencer al agente de que los deje pasar a «hablar con Gálvez»: @tirada{attributes.charisma+skills.persuasion|3|Carisma + Persuasión (dif. 3)}; éxito, un pase de visitante y una escolta hasta el despacho; fallo, «sin cita no se pasa». Pasar por abogado de oficio, con traje y carpeta, y preguntar por un detenido: @tirada{attributes.manipulation+skills.subterfuge|3|Manipulación + Subterfugio (dif. 3)}; éxito, el agente llama abajo y los deja ver al detenido a través de la ventanilla de la celda; fallo, pide el número de colegiado, y el siguiente fallo es un registro completo. Un crítico los deja pasar sin anotar nada.
 30| 
 31| **Para el Narrador.** Un agente que ve a alguien armado no pelea: pide refuerzo. Pelear aquí es +1 Peligro y una orden de busca contra todos los que entraron con ese PJ; no lo ofrezcas, pero no lo prohíbas. Si el agente sale de la mesa, el arco queda sin vigilancia unos segundos.
 32| 
 33| # G3. Atención al ciudadano {sala: Atención al ciudadano}
 34| tokens: agente-policia
 35| 
 36| :::leer
 37| Un mostrador largo detrás de mamparas de vidrio, un dispensador de turnos que marca el 47 y filas de sillas de plástico. Un agente toma una denuncia a dos dedos en un teclado viejo; la mujer que denuncia repite el mismo nombre de calle tres veces. En el fondo, una puerta gris con un cartel de «Solo personal».
 38| :::
 39| 
 40| **Qué hay.** Donde se ponen las denuncias. La puerta de personal del fondo da al pasillo de servicio; está trabada. Los folletos del mostrador ofrecen citas para el DNI y el pasaporte. Hay una caja de cartón con objetos perdidos: llaves, un paraguas, un teléfono sin batería.
 41| 
 42| **Qué pasa.** Denunciar a Somnia con el nombre real de un PJ es +1 Peligro. Al agente se le ha dicho que toda denuncia que nombre a la clínica va a la bandeja del subinspector Gálvez; el papel llega a su despacho (G5) a la mañana siguiente, pero el agente le escribe esa misma noche, sin saber por qué se lo piden. Denunciar con un nombre falso exige documento: @tirada{attributes.manipulation+skills.subterfuge|3|Manipulación + Subterfugio (dif. 3)}; éxito, la denuncia entra con el nombre falso y el papel queda archivado en un rincón; fallo, el agente nota el documento dudoso y llama al ingreso. Mirar el papel que el agente imprime y deja en la bandeja, de reojo: @tirada{attributes.wits+skills.awareness|2|Astucia + Consciencia (dif. 2)}; éxito, el membrete lleva a mano una «G» en el margen.
 43| 
 44| **Para el Narrador.** Es la prueba de que la policía no es una salida. Dejá que la mesa hable con el agente sin dramatismo: toma nota, es amable, dice «le llamaremos». La puerta de personal se abre solo desde dentro; abrirla a la fuerza hace ruido y lleva a G10.
 45| 
 46| # G4. Oficinas de Policía Judicial {sala: Oficinas de Policía Judicial}
 47| tokens: agente-policia
 48| 
 49| :::leer
 50| Escritorios llenos de carpetas, una pizarra con fotos de casos unidas con flechas de rotulador y un archivador abierto, con un cajón a medio cerrar. A esta hora, una sola agente teclea con auriculares puestos y una taza de té frío junto al teclado. La pantalla del fondo deja ver un parte a medio escribir.
 51| :::
 52| 
 53| **Qué hay.** En la pizarra, entre robos y un caso de tráfico, una foto del muelle de carga de Somnia la noche del apagón, tomada desde una cámara de tráfico: alguien de aquí estuvo mirando, y la nota que la acompaña lleva la letra de Gálvez. En el archivador, un expediente de hace nueve años con el nombre de @npc{elias-roca|Elías Roca}, archivado «por falta de pruebas»: cuatro denuncias de desaparición de gente de Huelin, la foto de un garaje y la declaración de Elías, cruzada con rotulador. Sobre una mesa, un portátil de la agente con la sesión abierta.
 54| 
 55| **Qué pasa.** Leer el expediente sin que la agente lo note: @tirada{attributes.dexterity+skills.stealth|2|Destreza + Sigilo (dif. 2)} para llegar al archivador e @tirada{attributes.intelligence+skills.investigation|2|Inteligencia + Investigación (dif. 2)} para encontrar la carpeta. Éxito en las dos: tienen el contenido. Fallo en la primera: la agente se quita un auricular y pregunta si buscan a alguien; si no tienen una excusa, llama al control. Fallo en la segunda: se llevan una carpeta equivocada. Crítico: ven que el expediente se archivó por orden de arriba, con una firma ilegible y el sello de Judicial.
 56| 
 57| **Para el Narrador.** Elías nunca les dijo que la policía lo interrogó. Que lo descubran explica por qué descarta ir a la yuta. Si le muestran la copia, Elías baja la mirada y dice que ya sabía lo que decía.
 58| 
 59| # G5. Despacho de Gálvez {sala: Despacho de Gálvez}
 60| tokens: galvez (oculto)
 61| 
 62| :::leer
 63| Un despacho con persianas a medio bajar, un cenicero lleno aunque está prohibido fumar y una foto enmarcada de un hombre de bigote con un pez enorme. En la bandeja de entrada, un sobre sin remitente, abierto.
 64| :::
 65| 
 66| **Qué hay.** El @npc{galvez|subinspector Gálvez} cobra de Somnia desde hace años. Está aquí casi toda la noche, salvo a las once: sale a fumar a la plaza y vuelve a los quince minutos. El sobre tiene dinero en efectivo y una tarjeta de la clínica con un número escrito a mano. En el cajón, con llave, una lista de matrículas con fecha y hora: las que alguien consultó en el sistema o que Somnia le pidió vigilar. Una es la del @vehiculo{seat-celula|Seat de la célula}, con la hora de ayer. La puerta lateral da a G6.
 67| 
 68| **Qué pasa.** Encontrar el sobre y la lista: @tirada{attributes.wits+skills.investigation|2|Astucia + Investigación (dif. 2)}; el cajón se abre con @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}. Un fallo deja el cajón forzado: Gálvez lo nota (+1 Peligro). Con fotos del sobre y de la lista, presionarlo: @tirada{attributes.manipulation+skills.intimidation|2|Manipulación + Intimidación (dif. 2)}; sin prueba, dif. 4. Éxito: cede. Cuenta lo que sabe (qué denuncias archivó, que la clínica busca a cuatro empleados que «se llevaron datos», que el número de la tarjeta lo atiende «Seguridad corporativa») y, si hace falta, suelta a un detenido. Fallo: se hace el sordo y, apenas se van, llama a ese número (+1 Peligro). Crítico: queda de informante.
 69| 
 70| **Para el Narrador.** Gálvez es corrupto, no un monstruo: tiene deudas, se convenció de que todo es «seguridad privada que se pasa un poco» y le teme a Marcos sin saber qué es. No sabe qué es la clínica. Acorralado, no dispara: quema la lista en el cenicero, llama a la tarjeta y se ampara en el procedimiento (detención, abogado, calabozo). Solo se quiebra si lo graban. Si tiene a un PJ en sus manos sin cargos, puede soltarlo «por cortesía» a las cinco, con un coche de Somnia detrás. «Esto viene de muy arriba, chaval. Yo no te he visto.»
 71| 
 72| # G6. Sala de observación {sala: Sala de observación}
 73| 
 74| :::leer
 75| Un cuarto a oscuras con una mesa, un equipo de grabación y un vidrio que del otro lado es un espejo. Se oye todo lo que pasa en la sala de interrogatorios. Hay una silla ocupada: alguien dejó una chaqueta sobre el respaldo y un vaso de plástico a medio tomar.
 76| :::
 77| 
 78| **Qué hay.** Desde aquí se ve y se graba G7. La puerta lateral da al despacho de Gálvez (G5); no hay otra. Un monitor repite la imagen de la cámara del techo de G7, y la grabadora guarda el audio con la fecha y la hora.
 79| 
 80| **Qué pasa.** Si un PJ es interrogado, alguien de traje mira desde esta sala: no es policía. Lleva en la solapa una credencial de visitante con el logo de Somnia dada vuelta, y el agente que le trae café no le pregunta nada. Para espiar una sesión ajena, entrar sin que lo noten: @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)}. Éxito: ven la sesión entera y pueden copiar la grabación con @tirada{attributes.intelligence+skills.technology|2|Inteligencia + Tecnología (dif. 2)}. Fallo: el traje levanta la mirada hacia el espejo y sonríe sin mirar a nadie; Gálvez corta la sesión, y la célula tiene diez minutos antes de que busquen en la sala.
 81| 
 82| **Para el Narrador.** El hombre de traje es una de las caras de Somnia que más seguido se ven por la comisaría; que no diga su nombre. Si los PJ lo siguen al salir, lo esperan el sedán negro y un @npc{maton-somnia|matón} al volante. Es la prueba, sin una palabra, de por qué Elías descarta a la policía.
 83| 
 84| # G7. Sala de interrogatorios {sala: Sala de interrogatorios}
 85| 
 86| :::leer
 87| Una mesa de acero atornillada al suelo con una argolla para las esposas, dos sillas y un espejo grande en la pared. El fluorescente del techo parpadea cada pocos segundos. En la mesa, un cenicero de aluminio limpio y una botella de agua con la tapa puesta.
 88| :::
 89| 
 90| **Qué hay.** La mesa con la argolla, dos sillas y el espejo que da a G6. La cámara del techo graba todo. Quien interroga es Gálvez o un agente de Judicial; el abogado de oficio, si llega, se sienta junto al detenido y puede cortar la sesión.
 91| 
 92| **Qué pasa.** Aguantar un interrogatorio sin dar nombres: @tirada{attributes.composure+skills.subterfuge|3|Compostura + Subterfugio (dif. 3)}. Éxito: la sesión termina con una amenaza vaga y vuelta a la celda. Fallo: la policía tiene un nombre, y Somnia también, porque el de traje de G6 lo apunta (+1 Peligro). Crítico: el PJ le saca a Gálvez una frase de más. Darse cuenta de que el que pregunta sabe cosas que no debería, como la hora del apagón o que son cuatro: @tirada{attributes.wits+skills.insight|2|Astucia + Perspicacia (dif. 2)}. Éxito: la pregunta viene con un guion; fallo: solo nota que el policía está cansado.
 93| 
 94| **Para el Narrador.** Gálvez pregunta lo que Somnia le pasó: dónde están los otros tres, qué se llevaron de la clínica y para quién trabaja Elías Roca. No amenaza con violencia; amenaza con cargos, con la Piedra de Toque del PJ y con el juez. Si el PJ pide abogado, la sesión se corta y llega el de oficio a la mañana. «Yo solo quiero que esto se arregle, chaval. Dime dónde están y te vas a casa.» ¿Y si el PJ acepta hablar? Que dé lo que quiera: lo importante es que Gálvez le crea, y que Somnia lo sepa antes del amanecer.
 95| 
 96| # G8. Armería {sala: Armería}
 97| 
 98| :::leer
 99| Taquillas de acero con candado, un armero cerrado con candado doble y un mostrador con un libro de registro abierto. En una caja de plástico transparente, bajo el mostrador, bolsas con etiqueta: una navaja, un bate, una pistola de balines. Huele a aceite de armas y a metal frío.
100| :::
101| 
102| **Qué hay.** Las armas reglamentarias (unas ocho @item{pistola-liviana|pistolas} y cuatro @item{escopeta|escopetas}) y lo incautado: navajas, bates, un @item{taser|táser}, una escopeta de caza recortada. Cada pieza lleva número de serie en el libro, y cada salida lleva una firma. No hay munición especial, ni explosivos, ni plata.
103| 
104| **Qué pasa.** La armería no es una tienda. Las reglamentarias no se pueden sacar: faltan en el conteo del relevo de las seis, salta la alarma y la célula pasa a ser fugitiva (+1 Peligro por arma y una orden de busca). Las incautadas son otra cosa: salen sin ruido, pero alguien las echa de menos en el inventario de la semana (+1 Peligro cuando lo noten, a los pocos días). Abrir el armero: dos candados, una tirada por cada uno, @tirada{attributes.dexterity+skills.larceny|3|Destreza + Latrocinio (dif. 3)}; el primer fallo no suena, el segundo sí, y el agente de G9 sube a mirar. Recuperar lo propio es lo único gratis: si a un PJ le quitaron algo en el ingreso, lo que no es un arma vuelve en la bolsa al salir; un arma queda aquí como prueba.
105| 
106| **Para el Narrador.** Dejalo claro antes de que nadie lo intente: esto convierte a la célula en enemiga del Estado. Un arma incautada alcanza para una pelea; una reglamentaria alcanza para una orden de busca. La puerta está trabada y da al pasillo de servicio (G10).
107| 
108| # G9. Sala de guardia {sala: Sala de guardia}
109| tokens: agente-policia x2
110| 
111| :::leer
112| Una consola larga con una pared de monitores en blanco y negro, una radio que habla sola y dos sillas giratorias. Un vaso de café se enfría junto al teclado. En una pantalla, el vestíbulo; en otra, el garaje; en una tercera, la plaza, con el toldo verde del bar encendido al fondo.
113| :::
114| 
115| **Qué hay.** Las cámaras de toda la comisaría y de la plaza. La grabación de la noche se guarda aquí 72 horas. Desde la consola se abre el portón del garaje (G12) y la reja de los calabozos. Dos agentes cubren la sala: uno atiende la radio y el otro, los monitores.
116| 
117| **Qué pasa.** Borrar o copiar una grabación: @tirada{attributes.intelligence+skills.technology|3|Inteligencia + Tecnología (dif. 3)}. Éxito: desaparece la prueba de que un PJ estuvo aquí, o la célula se lleva la copia. Fallo: el sistema deja una marca y el agente de la consola lo ve en diez minutos: alarma y +1 Peligro. Crítico: además, ven en el registro la hora a la que entra el sedán de Somnia al garaje. Escuchar la radio: @tirada{attributes.wits+skills.awareness|2|Astucia + Consciencia (dif. 2)}; éxito, se enteran de qué patrulla anda por la Alameda y de si hay un aviso por la célula.
118| 
119| **Para el Narrador.** Es la sala que ve todo; si la célula entra sin plan, es la que más pronto los pone en el parte. La rutina: el relevo es a las seis, con veinte minutos de solapamiento en los que hay cuatro agentes en la sala. A las cuatro y media, una llamada de «Jefatura» pide abrir el portón para un traslado; el agente no pregunta de qué.
120| 
121| # G10. Pasillo de servicio {sala: Pasillo de servicio}
122| 
123| :::leer
124| Un pasillo largo de linóleo gastado con puertas a los dos lados y avisos clavados con chinchetas. Se oye un teléfono sonar lejos y nadie contestarlo. Al fondo, una reja con un cartel: CALABOZOS. En el techo, junto a la reja, una cámara con un piloto rojo.
125| :::
126| 
127| **Qué hay.** Une todo lo que no es público: oficinas, despacho, armería, sala de guardia, ingreso y calabozos. En los avisos, el cuadrante de turnos y la hora del relevo. Siempre hay alguien caminando con una carpeta en la mano.
128| 
129| **Qué pasa.** Dos agentes hacen la ronda por el pasillo a menos cuarto y a y cuarto de cada hora, de G4 a la reja de G13, y tardan seis minutos. Contar los tiempos de la ronda: @tirada{attributes.wits+skills.awareness|2|Astucia + Consciencia (dif. 2)}. Esconderse en una sala vacía cuando pasan: @tirada{attributes.dexterity+skills.stealth|2|Destreza + Sigilo (dif. 2)}. Éxito: pasan de largo. Fallo: «¿Qué hace usted aquí?»; salir con @tirada{attributes.manipulation+skills.subterfuge|3|Manipulación + Subterfugio (dif. 3)} o quedar detenido.
130| 
131| **Para el Narrador.** La cámara de la reja cubre todo el pasillo y su imagen sale en G9; si alguien tapa la cámara, el agente de la sala de guardia se da cuenta en segundos. El cuadrante dice cuándo cambia la guardia: a las seis, con veinte minutos de agentes cruzándose con carpetas y bolsas.
132| 
133| # G11. Ingreso de detenidos {sala: Ingreso de detenidos}
134| tokens: agente-policia (oculto)
135| 
136| :::leer
137| Un mostrador alto, un escáner de huellas y una regla pintada en la pared para las fotos. En un banco de acero, las argollas para esposar a quien espera su turno. Detrás del mostrador, un tablero con llaves numeradas colgadas de ganchos y un formulario con tres copias en papel de calco.
138| :::
139| 
140| **Qué hay.** Todo detenido pasa por aquí: huellas, foto, vaciar los bolsillos en una bolsa con su nombre y firma. Del tablero cuelgan las llaves de las celdas y de la reja (G13). El agente de ingreso está oculto porque aparece solo cuando entra alguien: el que ficha toma unos cuarenta minutos por persona.
141| 
142| **Qué pasa.** Si un PJ tiene en los bolsillos algo de Somnia (una tarjeta, un llavero, una credencial), alguien lo anota y se lo pasa a Gálvez. Si va con nombre real, queda fichado: +1 Peligro. Dar un nombre falso: @tirada{attributes.manipulation+skills.subterfuge|3|Manipulación + Subterfugio (dif. 3)}; éxito, el agente teclea el nombre falso y la huella no coincide con ninguna ficha por una noche; fallo, la huella lo delata. Si la célula llegó en el @vehiculo{seat-celula|Seat}, la matrícula está en la lista de Gálvez. Cuánto dura depende de cómo cayeron: armado en el arco, una noche y salida por la mañana con una denuncia administrativa y el arma retenida; una pelea con un agente, hasta 72 horas antes de pasar ante el juez; el patrullero de la Alameda, identificación y una noche en el calabozo. Salidas: el abogado de oficio llega hacia las siete y consigue que lo suelten con cargos; uno privado cuesta unos 600 euros y llega en tres horas, pero lo paga alguien con nombre real; una fuga por el garaje (G12); o Gálvez, que lo deja ir por interés.
143| 
144| **Para el Narrador.** Un PJ detenido es una escena, no un castigo. La bolsa vuelve al salir, salvo las armas y lo que Gálvez se haya quedado. Elegí quién comparte pasillo con el PJ: el borracho (G16), el durmiente (G14) o nadie.
145| 
146| # G12. Garaje de detenidos {sala: Garaje de detenidos}
147| 
148| :::leer
149| Un garaje de hormigón con manchas de aceite y un portón basculante cerrado. Huele a gasoil. Una cámara en cada esquina y un furgón con las puertas traseras abiertas, vacío. Junto a la puerta que da al ingreso, un timbre con un cartel: «Llamar y esperar».
150| :::
151| 
152| **Qué hay.** Los furgones descargan aquí, lejos de la vista de la plaza. El portón se abre desde la sala de guardia (G9), y la puerta peatonal al ingreso (G11) tiene lector de tarjeta. Es la ruta para sacar a alguien sin pasar por el vestíbulo, o para que Somnia se lleve a alguien sin papeles.
153| 
154| **Qué pasa.** Hacia las cuatro y media, el portón se abre para un @vehiculo{sedan-somnia-1|sedán negro} sin matrícula a la vista: un hombre de traje y un @npc{maton-somnia|matón} al volante recogen al durmiente de la celda 1 (G14); Gálvez firma un papel de «traslado hospitalario» que no existe. Esconderse en el garaje a verlo: @tirada{attributes.dexterity+skills.stealth|3|Destreza + Sigilo (dif. 3)}; éxito, ven la entrega y siguen el sedán hasta Carretería, al muelle de carga de Somnia; fallo, las cámaras los ven y el agente de la consola llama. Colarse en un furgón o detrás de uno que sale: @tirada{attributes.dexterity+skills.athletics|3|Destreza + Atletismo (dif. 3)}.
155| 
156| **Para el Narrador.** El garaje es la salida de verdad. Si la célula se lleva a alguien por aquí, es +1 Peligro: el portón se abre a la vista de las cámaras de la plaza. Ni el hombre del traje ni el matón pelean con policía a la vista; sonríen y enseñan el papel.
157| 
158| # G13. Pasillo de calabozos {sala: Pasillo de calabozos}
159| 
160| :::leer
161| Un pasillo estrecho de hormigón, luz de tubo que zumba y tres puertas de acero con ventanilla. Del fondo llega el olor del desinfectante, y de una de las celdas, una voz que canta bajito, una sola frase repetida, en una lengua que no se entiende.
162| :::
163| 
164| **Qué hay.** La reja del pasillo de servicio se abre con llave desde el ingreso. Hablar a través de la ventanilla de una celda no requiere tirada; abrirla sin llave sí: @tirada{attributes.dexterity+skills.larceny|3|Destreza + Latrocinio (dif. 3)}. Una cámara en el techo del fondo y un interfono que da a la sala de guardia.
165| 
166| **Qué pasa.** Los agentes hacen la ronda por aquí a y cuarto y a menos cuarto, con una linterna y un vistazo a cada ventanilla. Éxito al abrir una cerradura: la puerta cede sin ruido. Fallo: el cerrojo chilla y el agente de la sala de guardia lo oye por el interfono; en tres minutos baja a mirar. Crítico: la puerta cede sin que la cámara lo vea. Si la célula lleva a un detenido por aquí, el agente de ingreso (G11) lleva las llaves y los acompaña.
167| 
168| **Para el Narrador.** La voz que canta es el durmiente de G14, y lo que canta es un fragmento de rezo que él no sabe de dónde le sale. El borracho de G16 duerme; el de G15 está vacío. Si un PJ habla con el durmiente por la ventanilla, que sea breve: los agentes se asoman a y cuarto.
169| 
170| # G14. Calabozo 1 {sala: Calabozo 1}
171| tokens: durmiente (oculto)
172| 
173| :::leer
174| Un banco de hormigón, un inodoro de acero sin tapa y una manta gris doblada. En el banco, un hombre joven con una pulsera de plástico mira la pared sin parpadear. Tiene los pies descalzos, la ropa de cama de hospital y un hilo de voz que sigue cantando.
175| :::
176| 
177| **Qué hay.** Un @npc{durmiente} de Somnia, con su pulsera: un código de paciente, sin nombre. La @vehiculo{patrulla-policia|patrulla} de la Policía Local lo recogió a las dos en la Alameda, descalzo, y lo trajo «por conducta extraña». Gálvez se enteró por la pulsera y marcó el número de la tarjeta. Nadie vino todavía.
178| 
179| **Qué pasa.** Hablarle: @tirada{attributes.charisma+skills.insight|2|Carisma + Perspicacia (dif. 2)}. Éxito: dice que la mujer le dijo que se despertara, que ya vienen a buscarlo y que no quiere volver a dormirse. Fallo: solo canta. No hay alta legal sin Gálvez, así que sacarlo antes de que llegue Somnia exige una fuga por el garaje (G12) o presionar a Gálvez (G5). Cargarlo cuesta @tirada{attributes.strength+skills.athletics|2|Fuerza + Atletismo (dif. 2)} por tramo: está anémico y no corre. Cortarle la pulsera evita que Somnia lo ubique por el código. Con éxito, la célula se lo lleva; Somnia sabe quién fue (+1 Peligro). Con un fallo, un agente los ve y acaban en el calabozo de al lado.
180| 
181| **Para el Narrador.** Es el mismo caso de «El Durmiente Dado de Alta»: cuidarlo sin pedir nada es una escena de Fe; estudiarlo, de Método. Dejarlo también es una opción: a las cuatro y media el sedán lo recoge (G12), sin firmas ni vigilancia, y Gálvez no vuelve a mencionarlo. Si la mesa mira desde el garaje, que sea una imagen que no se olvide.
182| 
183| # G15. Calabozo 2 {sala: Calabozo 2}
184| 
185| :::leer
186| Vacío. En la pared, alguien rayó con la uña una cruz y una fecha de hace nueve años. El banco está frío. La rejilla del desagüe del suelo tiene un papel de caramelo atascado.
187| :::
188| 
189| **Qué hay.** Una celda sin nadie. Es donde la policía mete a un segundo detenido cuando la tres está ocupada, o donde dejan a un PJ si hay que separarlo del grupo. La cruz y la fecha coinciden con la noche en que cayó la célula de Elías.
190| 
191| **Qué pasa.** Es un buen sitio para esconderse sin que nadie pregunte: la ronda solo abre la ventanilla. Dos personas caben detrás de la puerta sin que se vean desde el pasillo: @tirada{attributes.dexterity+skills.stealth|2|Destreza + Sigilo (dif. 2)}. Con éxito, la ronda pasa de largo; con fallo, el agente lo ve y pide refuerzo.
192| 
193| **Para el Narrador.** La celda donde pasó la noche Elías Roca después de que cayera su célula. Si él está con los PJ, se queda mirando la cruz y no dice nada; si alguien le pregunta, contesta que le tomaron declaración y que no volvió a hablar con la policía. No hay más que rascar.
194| 
195| # G16. Calabozo 3 {sala: Calabozo 3}
196| tokens: detenido-borracho
197| 
198| :::leer
199| Un borracho duerme en el banco con un zapato puesto. Ronca, y cada tanto murmura una calle. Una botella vacía asoma del bolsillo de su chaqueta: se la dejaron para no tener que explicar nada. Huele a vino y a sudor frío.
200| :::
201| 
202| **Qué hay.** El @npc{detenido-borracho|detenido}, de cincuenta y tantos, apresado por romper un escaparate en Larios. No le pongas nombre propio: nadie en la comisaría lo llama de otro modo que «el del escaparate». Es el calabozo de las noches normales; si un PJ termina detenido, va aquí.
203| 
204| **Qué pasa.** Despierta hacia las cinco y habla mucho. Si lo dejan, cuenta lo que vio la semana pasada en la Malagueta: un hombre entrando en el mar con la ropa puesta, ardiendo de fiebre, que humeaba en el agua y que no salió. «Tenía el pecho abierto, quillo, y no sangraba.» Que lo diga como lo diría un borracho. Sacarle más: @tirada{attributes.charisma+skills.streetwise|2|Carisma + Callejeo (dif. 2)}. Éxito: ubica al hombre del mar en la playa y en una farmacia de la Alameda, donde compraba vendas. Fallo: se pone a cantar y se duerme. Crítico: añade que hace unas noches se llevaron a uno de otra celda en un coche negro, sin firmar.
205| 
206| **Para el Narrador.** Es un pase de información para quien termine aquí o le hable por la ventanilla. Nadie le cree, y por eso nada de lo que dice sale en un parte. Conecta con la Malagueta y con la Alameda: es la @npc{quimera-suelta|Quimera}. Si lo sacan de aquí no pasa nada: pagar el escaparate lo suelta a las nueve.
