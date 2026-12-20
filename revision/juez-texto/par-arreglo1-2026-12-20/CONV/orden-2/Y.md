=== ARCHIVO: content/salas/convento-planta.md ===
  1| ---
  2| escena: convento-planta
  3| prefijo: D
  4| nombre: El convento desconsagrado
  5| intro: El viejo convento de la orden en el casco antiguo de Málaga, abierto a visitas de día y vacío de culto desde hace décadas (Acto 2, escena "La Capilla, de Día"). Debajo, detrás de una puerta de piedra en la sacristía, duerme la cripta del Acto 3.
  6| ---
  7| 
  8| # D1. Capilla {sala: Capilla}
  9| tokens: durmiente
 10| 
 11| :::leer
 12| El portón cede con un quejido y la luz de la calle se queda en el umbral. Adentro hace frío, aunque afuera el sol rompe las piedras. Doce filas de bancos oscuros miran a un altar de piedra pelado, sin mantel ni imagen. En el último banco, una sola persona reza en voz baja, sin levantar la cabeza.
 13| :::
 14| 
 15| **Qué hay.** La nave, los bancos, una pila de agua bendita seca junto al portón y el altar desnudo al norte. La persona del último banco es un @npc{durmiente|durmiente dado de alta}: pálido, con marcas de vías en los brazos, repite una oración en un latín que no sabe hablar. No recuerda cómo llegó; "algo" lo trae todas las mañanas.
 16| 
 17| **Qué pasa.** El Limpiador siente el peso del lugar apenas cruza el portón. Quien se quede a solas frente al altar y rece puede tirar @tirada{attributes.resolve+skills.occult|2|Resolución + Ocultismo (dif. 2)}: con un éxito gana ⚑{fe|+1|Rezar a solas en el altar}; con un crítico, una vela apagada sobre el altar se enciende por un segundo y vuelve a apagarse, un guiño de los Heraldos. Ayudar al durmiente sin pedir nada a cambio (llevarlo a su casa, a un hospital) cuenta como cuidarlo: ⚑{fe|+1|Cuidar al durmiente sin pedir nada}. Usarlo para sacarle información o sangre, ⚑{metodo|+1|Tratar al durmiente como sujeto de estudio}.
 18| 
 19| **Para el Narrador.** El durmiente reza la misma oración que el Limpiador escuchó detrás de la puerta de piedra de Somnia. Si un PJ la reconoce, que se le erice la piel. Salidas: el portón al sur, la sacristía al este y la puerta lateral a la galería oeste.
 20| 
 21| # D2. Sacristía {sala: Sacristía}
 22| 
 23| :::leer
 24| Un cuarto bajo, de piedra, que huele a cera vieja y a polilla. Una cómoda enorme de cajones para ornamentos ocupa una pared; una mesa coja, la otra. Al este, una puerta de piedra encajada en el muro, sin picaporte. De muy abajo, tan bajo que parece salir del suelo, llega un murmullo.
 25| :::
 26| 
 27| **Qué hay.** La cómoda de ornamentos guarda casullas comidas por la polilla, cabos de cirio y, en el último cajón, una botella de vidrio con agua bendita de antes de la desacralización (@item{agua-bendita|agua bendita}). La puerta de piedra tiene, contra toda lógica, una cerradura moderna de seguridad. Investigarla con @tirada{attributes.intelligence+skills.investigation|2|Inteligencia + Investigación (dif. 2)} revela gotas de cera fresca en el umbral y un olor a desinfectante de hospital que se cuela por la rendija: alguien la usa.
 28| 
 29| **Qué pasa.** Quien apoye la oreja en la piedra oye los rezos: una voz de mujer, seca, en latín, que no respira entre frase y frase. El Limpiador la reconoce sin dudar. La puerta está cerrada con llave y, además, trabada desde abajo con una barra; forzarla de día exige @tirada{attributes.strength+skills.athletics|4|Fuerza + Atletismo (dif. 4)} y hace un ruido que se oye en toda la cripta.
 30| 
 31| **Para el Narrador.** Abrirla de día alerta a los @npc{ghoul-somnia|ghouls} que custodian la cripta; esa noche el convento amanece vigilado. Es mejor que la mesa lo sepa como información para el Plan: la cerradura se puede ganzuar (@tirada{attributes.dexterity+skills.larceny|3|Destreza + Latrocinio (dif. 3)}), pero la barra solo se levanta desde abajo.
 32| 
 33| # D3. Bajada a la cripta {sala: Bajada a la cripta}
 34| 
 35| :::leer
 36| Detrás de la puerta de piedra, el aire cambia de golpe: frío, húmedo, con un fondo dulzón de hierro. Una escalera angosta de peldaños gastados baja en la oscuridad. En un hueco de la pared, un cirio consumido a medias todavía conserva el calor de la última llama.
 37| :::
 38| 
 39| **Qué hay.** La escalera de piedra que baja a la cripta (transición a la escena de la cripta, sala E1). La barra de hierro que traba la puerta descansa en dos ganchos del lado de abajo. En los peldaños, las huellas de zapatillas de goma de alguien que sube y baja todas las noches.
 40| 
 41| **Qué pasa.** De día solo se llega acá si se forzó la puerta de la sacristía; en el Acto 3 es una de las dos entradas posibles a la cripta (la otra es el pasillo lateral desde la planta vieja de Somnia). Contar las marcas de cera y las huellas con @tirada{attributes.wits+skills.investigation|2|Astucia + Investigación (dif. 2)} revela la rutina: un ghoul cambia los cirios cada noche cerca de las once. Saberlo da a la célula una ventana para bajar sin cruzarse con él.
 42| 
 43| **Para el Narrador.** Recordale a la mesa, por boca de Elías o de un recuerdo, la regla de sangre: nunca se baja a la cripta sin un plan para el amanecer. Si alguien quiere bajar ya, que se encuentre con el frío y con los rezos cada vez más claros, y que decida.
 44| 
 45| # D4. Galería oeste {sala: Galería oeste}
 46| 
 47| :::leer
 48| La galería del claustro se abre a la luz del patio por una arcada de piedra blanca. El piso está hecho de lápidas lisas, con nombres borrados por siglos de pasos. Desde la capilla y la sacristía salen dos puertas bajas que dan acá.
 49| :::
 50| 
 51| **Qué hay.** El tramo que une la capilla y la sacristía con el claustro. Bajo los pies, las lápidas de las monjas de la orden. Una de ellas, frente a la puerta de la sacristía, no tiene nombre: solo una cruz y una fecha, 1631. Leerla con atención exige @tirada{attributes.intelligence+skills.academics|2|Inteligencia + Academicismo (dif. 2)}: la inscripción dice que debajo descansa la priora, pero la lápida es un cenotafio, sin enterramiento.
 52| 
 53| **Qué pasa.** Es el corredor natural para moverse sin pasar por la nave. Un PJ que quiera vigilar la sacristía sin ser visto puede apostarse acá, a la sombra de la arcada (@tirada{attributes.dexterity+skills.stealth|2|Destreza + Sigilo (dif. 2)}). Desde aquí se ve casi todo el patio. Salidas: capilla, sacristía, patio y las esquinas hacia las galerías norte y sur.
 54| 
 55| **Para el Narrador.** El cenotafio de 1631 es de @npc{sor-anunciacion|Sor Anunciación}. La orden la dio por muerta ese año; ella nunca se fue. Si la mesa cruza este dato con el registro del refectorio (D7), entiende la edad de lo que duerme abajo.
 56| 
 57| # D5. Patio del claustro {sala: Patio del claustro}
 58| 
 59| :::leer
 60| Grava blanca que cruje, el cielo cuadrado recortado por los tejados y, en el centro, un pozo seco con una tapa de hierro oxidada. Hace calor acá; es el único lugar del convento donde el sol pega de lleno. Aun así, el pozo exhala un aliento frío.
 61| :::
 62| 
 63| **Qué hay.** El patio abierto del claustro y el pozo, con su tapa remachada. La grava muestra senderos de turistas. Quien se acerque al brocal y preste atención nota con @tirada{attributes.wits+skills.awareness|2|Astucia + Consciencia (dif. 2)} que del pozo sube una corriente de aire tibio con olor a desinfectante, y que al fondo, muy lejos, se oye el pitido intermitente de un monitor médico.
 64| 
 65| **Qué pasa.** El pozo es un antiguo respiradero de la cripta, demasiado angosto para un adulto. No sirve para bajar, pero sirve para escuchar y para dejar caer cosas: un PJ que se quede acá durante el Acto 3 puede oír lo que pasa en la cámara del relicario y avisar por radio, o arrojar algo por la boca del pozo. Con un crítico en la tirada anterior, el Limpiador distingue entre los pitidos el ritmo de seis respiraciones dormidas: seis durmientes.
 66| 
 67| **Para el Narrador.** El pozo es una oportunidad táctica para un plan de Fe o de Método. Que sirva para una sola jugada, no para ganar la pelea desde arriba.
 68| 
 69| # D6. Galería norte {sala: Galería norte}
 70| 
 71| :::leer
 72| La galería norte está en sombra todo el día y huele a musgo. Las columnas de la arcada tienen capiteles tallados con pájaros, cruces y una figura repetida: una mujer con hábito que sostiene una lámpara apagada.
 73| :::
 74| 
 75| **Qué hay.** El paso entre la galería oeste, la este y el refectorio, cuya puerta está a mitad de recorrido. Los capiteles cuentan la historia de la orden en piedra. Examinarlos con @tirada{attributes.intelligence+skills.occult|2|Inteligencia + Ocultismo (dif. 2)} revela un detalle que los guías no mencionan: la mujer de la lámpara aparece en todos los capiteles, desde la fundación hasta el último, tallado un siglo después, sin envejecer.
 76| 
 77| **Qué pasa.** Es un tramo tranquilo, ideal para que la célula hable sin que la escuchen desde la capilla. Si hay visitas guiadas, el grupo pasa por acá cada hora y la guía cuenta la leyenda oficial: "la priora que rezaba de noche por las almas de la ciudad". Un PJ con @tirada{attributes.charisma+skills.persuasion|2|Carisma + Persuasión (dif. 2)} consigue que la guía le cuente la versión no oficial: las novicias que "se secaban" en el siglo XVII.
 78| 
 79| **Para el Narrador.** La lámpara apagada es la vela que se enciende en la capilla con un crítico. Si alguien la vio, este capitel le devuelve el escalofrío.
 80| 
 81| # D7. Refectorio {sala: Refectorio}
 82| 
 83| :::leer
 84| Una sala larga de techo abovedado, con una mesa de roble oscuro de punta a punta y dos bancos a los lados. En la pared del fondo, un púlpito de piedra desde donde una monja leía durante las comidas. Polvo, silencio, y el eco de los propios pasos.
 85| :::
 86| 
 87| **Qué hay.** La mesa fija, los bancos y, bajo el púlpito, un arcón con el archivo de la orden que nadie se llevó: libros de profesiones, cuentas y un registro de enfermos. Revisarlo con @tirada{attributes.intelligence+skills.academics|2|Inteligencia + Academicismo (dif. 2)} da dos datos. Primero, que la firma de la priora Anunciación aparece en los libros durante más de un siglo. Segundo, que el convento tenía un hospital de la orden pegado al muro este, unido a la cripta por un pasillo: ese hospital es hoy la planta vieja de Somnia Biotech.
 88| 
 89| **Qué pasa.** Este hallazgo es oro para el Plan: confirma que hay dos accesos a la cripta y que la huida por el lado de Somnia es posible. Si la mesa ya lo sabe por el corcho de Elías, el archivo aporta el detalle de que el pasillo lateral tiene su propia puerta de piedra, que se abre hacia la cripta y se puede sostener desde el pasillo. Llevarse los libros para estudiarlos a fondo da ⚑{metodo|+1|Estudiar el archivo de la orden}.
 90| 
 91| **Para el Narrador.** Sacar el archivo del convento sin permiso es un robo de patrimonio; un guarda puede pararlos en la puerta. Fotografiarlo es más discreto.
 92| 
 93| # D8. Galería este {sala: Galería este}
 94| 
 95| :::leer
 96| Del lado este del claustro se alinean cuatro puertas bajas de madera, cada una con una mirilla de hierro a la altura de los ojos. El sol de la mañana entra rasante por la arcada y dibuja barrotes en el piso.
 97| :::
 98| 
 99| **Qué hay.** El corredor de las celdas de las monjas: cuatro puertas, numeradas a cincel del uno al cuatro. Las mirillas se abren desde afuera, no desde adentro. El muro del fondo de esta galería es el que daba al antiguo hospital; donde hoy hay un muro ciego, se nota con @tirada{attributes.wits+skills.investigation|2|Astucia + Investigación (dif. 2)} el contorno de una puerta tapiada con piedra más nueva.
100| 
101| **Qué pasa.** Desde acá se accede a las celdas (D9 a D12) y a las esquinas hacia las galerías norte y sur. La puerta tapiada no se puede abrir, pero es la prueba física de que el convento y la clínica fueron, alguna vez, el mismo edificio. Un PJ que apoye la mano en el muro siente que está tibio, como si del otro lado hubiera una sala de máquinas.
102| 
103| **Para el Narrador.** Del otro lado del muro está, efectivamente, la planta vieja de Somnia. Si el Informático lleva algún aparato que capte señales, acá levanta el ruido de los racks de la clínica.
104| 
105| # D9. Celda 1 {sala: Celda 1}
106| 
107| :::leer
108| Un cubículo de piedra encalada, apenas más ancho que el catre angosto que ocupa media pared. Una ventanita alta deja entrar un rayo de sol oblicuo. En un nicho de la pared, un puñado de cirios viejos, amarillos, atados con un cordel.
109| :::
110| 
111| **Qué hay.** El catre, el nicho con los cirios y una cruz marcada en la cal con hollín, a la altura de la cabecera. Los cirios son de buena cera y arden bien: cualquiera puede llevárselos como fuente de luz y de fuego para la cripta (@item{antorcha|antorcha}, si se combinan con alcohol o aerosol). Debajo del catre, polvo y una medalla de la orden, de plata, que un PJ encuentra con @tirada{attributes.wits+skills.awareness|1|Astucia + Consciencia (dif. 1)}.
112| 
113| **Qué pasa.** Es la celda más cercana al claustro y la que usan los guías para mostrar "cómo vivían las hermanas". Un buen lugar para esconder algo o a alguien durante una visita: con la puerta entornada, nadie mira adentro.
114| 
115| **Para el Narrador.** La medalla de plata es pequeña pero real. En manos de un Imbuido futuro, o como pieza para fundir una @item{municion-plata|bala de plata}, puede tener valor más adelante en la crónica.
116| 
117| # D10. Celda 2 {sala: Celda 2}
118| 
119| :::leer
120| Idéntica a la anterior, pero más fría. La cal de las paredes está descascarada en franjas verticales, como si alguien la hubiera rascado durante años. En el catre hay una manta de lana gruesa, nueva, doblada con cuidado militar.
121| :::
122| 
123| **Qué hay.** Rayas en la cal: cientos de pequeñas marcas en grupos de siete, una cuenta de semanas. La manta nueva desentona: alguien dormía acá hace poco. Debajo de la almohada, un ticket de una farmacia de guardia de Huelin, con fecha de hace nueve años, y una lista escrita a mano: "linterna, sal, bengalas, estacas, ¿plan para el sol?".
124| 
125| **Qué pasa.** Esta celda fue el puesto de observación de la célula del garaje de Huelin antes de bajar a la cripta. La manta la dejó Elías cuando volvió solo, años después, a mirar la puerta de piedra sin animarse a abrirla. Si los PJs le muestran la lista a @npc{elias-roca|Elías}, él reconoce la letra de Mara y se quiebra: "Lo escribió con signo de pregunta. Nunca lo contestamos".
126| 
127| **Para el Narrador.** La lista es una advertencia directa sobre la regla del amanecer, escrita por los muertos. Usala si la mesa está por bajar a la cripta sin plan de huida.
128| 
129| # D11. Celda 3 {sala: Celda 3}
130| 
131| :::leer
132| La puerta de esta celda pesa más que las otras: tiene refuerzos de hierro del lado de adentro. Adentro no hay ventana. Cuando la luz de la linterna recorre la madera, ven que la cara interior de la puerta está llena de arañazos.
133| :::
134| 
135| **Qué hay.** Una celda de castigo. Los arañazos son de uñas humanas, antiguos, y entre ellos alguien grabó en latín, con algo filoso, una frase. Traducirla pide @tirada{attributes.intelligence+skills.academics|2|Inteligencia + Academicismo (dif. 2)}: "La madre no duerme. La madre bebe". En una esquina, el catre tiene correas de cuero podridas.
136| 
137| **Qué pasa.** Aquí encerraban a las novicias que "oían" a la priora de noche. Un PJ que se quede solo adentro con la puerta cerrada y tire @tirada{attributes.resolve+skills.occult|2|Resolución + Ocultismo (dif. 2)} oye durante un instante, muy cerca, la misma voz seca de la sacristía. Con un fallo, se descubre arañando la puerta sin recordar cuándo empezó: no hay daño, pero le cuesta 1 de Voluntad superficial.
138| 
139| **Para el Narrador.** Esta celda le confirma a la mesa que Sor Anunciación se alimenta desde hace siglos y que Somnia solo industrializó una costumbre. Es una buena escena para el Limpiador, que conoce esa voz.
140| 
141| # D12. Celda 4 {sala: Celda 4}
142| 
143| :::leer
144| La última celda está más ordenada que las demás, como si alguien la limpiara. El catre tiene un colchón de hospital, con funda plástica azul. En el piso, junto a la cabecera, dos marcas paralelas de ruedas de goma se pierden contra la pared.
145| :::
146| 
147| **Qué hay.** El colchón de hospital es de Somnia: lleva una etiqueta de inventario de la clínica. Las marcas de ruedas son de una camilla, que llegó hasta acá y se fue por donde vino. Con @tirada{attributes.intelligence+skills.investigation|2|Inteligencia + Investigación (dif. 2)} encuentran, en la junta de la pared, una piedra floja que tapa una caja de luz con un interruptor y un cable de red que se pierde hacia el muro tapiado.
148| 
149| **Qué pasa.** Somnia usa esta celda como sala de recuperación para durmientes "dados de alta" antes de soltarlos en la calle; el que reza en la capilla salió de acá. El cable es una cámara: hay una minicámara en el marco de la puerta, apuntando al catre. El Informático la detecta con @tirada{attributes.wits+skills.technology|2|Astucia + Tecnología (dif. 2)} y puede desconectarla, o dejarla y usarla más tarde para meter ruido en la red de la planta vieja.
150| 
151| **Para el Narrador.** Si nadie detecta la cámara, la @npc{dra-salas|Dra. Salas} ve las caras de quien entró. La presión sobre sus Piedras de Toque sube un escalón esa semana.
152| 
153| # D13. Galería sur {sala: Galería sur}
154| 
155| :::leer
156| La galería sur desemboca en una puerta de madera claveteada que da a la calle. Por las rendijas se cuela el ruido de motos y la voz de un vendedor. Junto a la puerta, sobre una mesa plegable, un talonario de entradas y un cartel de horario de visitas.
157| :::
158| 
159| **Qué hay.** La puerta del claustro a la calle, la entrada habitual de los visitantes, y la mesa del conserje: un jubilado municipal que cobra la entrada y lee el diario. Desde la puerta se ve el callejón. Un PJ que mire con @tirada{attributes.wits+skills.awareness|2|Astucia + Consciencia (dif. 2)} detecta un auto negro estacionado en la esquina, con dos @npc{maton-somnia|matones de Somnia} adentro.
160| 
161| **Qué pasa.** El conserje es la puerta legal del convento: si lo tratan bien (@tirada{attributes.charisma+skills.persuasion|1|Carisma + Persuasión (dif. 1)}) les deja quedarse después de hora, solos, lo que facilita rezar en el altar o revisar la sacristía. Si los matones los vieron entrar, siguen a uno de los PJs al salir. Perderlos exige @tirada{attributes.wits+skills.streetwise|2|Astucia + Callejeo (dif. 2)}.
162| 
163| **Para el Narrador.** Los matones no saben qué hay debajo del convento; vigilan porque les pagan. Si los PJs los enfrentan, son mortales y se retiran ante testigos.
