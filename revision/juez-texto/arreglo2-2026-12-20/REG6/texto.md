=== ARCHIVO: content/reglas/06-vehiculos-y-persecuciones.md ===
  1| ---
  2| id: vehiculos-y-persecuciones
  3| nombre: "Vehículos y persecuciones"
  4| carpeta: Reglas
  5| orden: 60
  6| jugadores: si
  7| ---
  8| 
  9| # Vehículos y persecuciones
 10| 
 11| Málaga de noche es de quien tiene coche.
 12| 
 13| ## Conducir
 14| 
 15| Ir de Huelin al centro no pide tirada. Con estrés (huir, seguir a alguien, esquivar un choque) se tira @tirada{attributes.dexterity+skills.drive|2|Destreza + Conducir (dif. 2)}.
 16| 
 17| **Seguir a un coche** sin que lo note es @tirada{attributes.wits+skills.drive|2|Astucia + Conducir (dif. 2)}, una por tramo (cada diez minutos o cada cambio de barrio). La tira quien conduce o, si maneja Elías, quien lo guía. Un trayecto corto, como el de Carretería a Martiricos, es un solo tramo; en uno largo, con dos éxitos seguidos llegan al destino. Con éxito, no te ven. Con fallo, te ven y quien conduce el otro coche cambia de plan: en el Acto 2, esa noche Salas no sube.
 18| 
 19| Sumá la **maniobra** del vehículo a la reserva. Un **fallo total** (ningún éxito) en la tirada de Destreza + Conducir con estrés es un golpe: el coche pierde 1 de estructura. No cuenta en las contiendas ni al seguir un coche.
 20| 
 21| Las condiciones de la calle suben la dificultad de la tirada sola y, en una contienda (persecución, embestida), que no tiene dificultad, cada +1 resta 1 dado. La dificultad nunca pasa de 4. La condición la sufren los dos conductores de la misma calle; solo «sin luces» la sufre quien las apaga. Quien elige el camino (casi siempre quien huye) es quien paga el Peligro.
 22| 
 23| | Condición | Dificultad | Dados en contienda | Peligro |
 24| |---|---|---|---|
 25| | Calle despejada, conducción tensa (base) | 2 | sin cambio | no |
 26| | Lluvia o asfalto mojado del puerto | +1 | −1 | no |
 27| | De noche sin luces (para no ser visto) | +2 | −2 | no |
 28| | Callejón del centro histórico, peatonal | +2 | −2 | no |
 29| | Contramano por la Alameda | +2 | −2 | +1 |
 30| 
 31| En un callejón, la furgoneta y la ambulancia pierden 2 dados más (−4 en total).
 32| 
 33| ## Los vehículos de la crónica
 34| 
 35| | Vehículo | Plazas | Estructura | Maniobra | Velocidad | Blindaje | Dónde está |
 36| |---|---|---|---|---|---|---|
 37| | @vehiculo{utilitario-elias} | 5 | 6 | 0 | lenta | 0 | Callejón de Somnia (Acto 1); con Elías hasta sacar el Seat |
 38| | @vehiculo{seat-celula} | 5 | 7 | 0 | normal | 0 | Garaje de Huelin |
 39| | @vehiculo{sedan-somnia-1} | 5 | 8 | 0 | rápida | 1 | Plaza de Huelin, frente al portal de Elías |
 40| | @vehiculo{sedan-somnia-2} | 5 | 8 | 0 | rápida | 1 | Carretería, frente a Somnia |
 41| | @vehiculo{ambulancia-somnia} | 4 | 10 | −1 | lenta | 0 | Muelle de carga de Somnia |
 42| | @vehiculo{furgoneta-ghoul} | 3 | 9 | −1 | lenta | 0 | Muelle Uno, muelles de carga |
 43| | @vehiculo{taxi-malaga} | 5 | 6 | 0 | normal | 0 | Parada de la estación María Zambrano |
 44| | @vehiculo{patrulla-policia} | 5 | 8 | +1 | rápida | 0 | Comisaría Provincial |
 45| 
 46| El utilitario es viejo y confiable: lo maneja Elías y no entra a la torre ni a Somnia. El coche negro de la Dra. Salas es el sedán de Carretería. Sacar el Seat de día o de noche pone su matrícula en la lista de Gálvez a la noche siguiente.
 47| 
 48| ## Persecución
 49| 
 50| Un solo **contador de ventaja**, de 0 a 4, a favor de quien huye. Tiene la misma escala que el del Acto 1, que se corre a pie y cuenta pasos; en coche se resuelve con las tiradas de abajo. Arranca en 2, o en 3 si quien huye salió primero.
 51| 
 52| Cada ronda (una calle, una curva), el que huye y el que persigue tiran Destreza + Conducir + maniobra, enfrentados. Quien gana mueve el contador 1 a su favor (2 con margen 3 o más). Un empate no lo mueve. Si hay varios perseguidores, cada uno tira por separado y mueve el contador el de mejor margen. Un pasajero puede gastar su acción en navegar, @tirada{attributes.wits+skills.streetwise|2|Astucia + Callejeo (dif. 2)}: con éxito, el conductor suma 1 dado esa ronda.
 53| 
 54| - **4: escapa.** Los pierde en el tráfico o en un garaje.
 55| - **0: lo alcanzan.** Pueden cerrarle el paso, embestir o disparar a quemarropa.
 56| - **Seis rondas sin resolverse:** entra una patrulla y la persecución termina. Los dos coches tienen que cortar: quien huye se escapa si deja el coche o lo esconde esa misma ronda; quien persigue se retira. Los dos pagan +1 Peligro si el coche es de la célula (la matrícula queda en el parte).
 57| 
 58| La **velocidad** inclina la balanza en tramo recto (avenida, autovía del puerto): rápido contra normal, o normal contra lento, suma +1 dado; rápido contra lento, +2. En callejones no cuenta. Un ejemplo: el Seat (normal) huye del sedán (rápido) por la avenida. El sedán tira con +1; si gana con margen 2, el contador baja de 2 a 1.
 59| 
 60| **Desesperación por Credo.** Los dados de Desesperación entran en la tirada de la ronda cuando quien conduce, o la mayor parte de la célula, encaja con el Credo:
 61| - **Marciales:** persiguen para alcanzar y pelear, o embisten.
 62| - **Clandestinos:** huyen, se esconden o se pegan detrás de un coche sin ser vistos.
 63| - **Emprendedores:** el coche es lo que hay que conseguir o proteger.
 64| - **Fieles:** hay un inocente en el coche o en la calle.
 65| - **Inquisitivos:** siguen una pista.
 66| 
 67| Cada 1 en los dados de Desesperación es +1 Peligro, como siempre. Una Extralimitación al volante deja un testigo con nombre: la terraza del Perchel con sus mesas, la patrulla que anota la matrícula, la cámara de la Alameda.
 68| 
 69| ## Embestir y atropellar
 70| 
 71| Embestir es una contienda: Destreza + Conducir contra Destreza + Conducir del otro conductor, o contra Destreza + Atletismo si es un peatón. Daño = **margen + 2** (margen + 3 si embiste la furgoneta o la ambulancia). Fuera de una persecución es la misma contienda; perderla no mueve ningún contador.
 72| 
 73| - **Gana el que embiste:** el daño va a la estructura del otro coche y sus ocupantes reciben 1 superficial cada uno (2 con margen 3 o más). El que embistió pierde la mitad de ese daño en estructura (redondeando abajo) y sus ocupantes, 1 superficial.
 74| - **Pierde:** no hay daño y el rival mueve el contador 1 a su favor.
 75| - **Un peatón:** el atropello es superficial a baja velocidad (calle, aparcamiento) y agravado a alta (persecución, avenida): huesos rotos.
 76| 
 77| ## Disparar desde o contra un vehículo
 78| 
 79| - **Pasajeros disparando:** −2 dados con el coche en movimiento, −3 si el conductor contrario ganó la tirada de esta ronda.
 80| - **El conductor que dispara:** −3 dados al disparo y −3 dados a su tirada de conducción de esa ronda.
 81| - **Contra los ocupantes:** el coche es cobertura (−2 dados al atacante) y quien está adentro se defiende con su reserva completa. Entre el movimiento y la cobertura rige el mayor; el penalizador del conductor que dispara se suma aparte.
 82| - **Neumáticos:** apuntar a una rueda es @tirada{attributes.composure+skills.firearms|3|Compostura + Armas de Fuego (dif. 3)}. Rigen los mismos penalizadores. Con éxito, el conductor tiene −2 dados a Conducir hasta que pare. Con fallo, el tiro pega en la chapa y el conductor lo oye.
 83| - **El conductor:** si queda incapacitado, el coche choca en la ronda siguiente salvo que alguien agarre el volante con @tirada{attributes.dexterity+skills.drive|3|Destreza + Conducir (dif. 3)}. Un choque así hace 4 de daño a la estructura y 2 de daño superficial a cada ocupante (1 con cinturón), y la persecución termina para ese coche.
 84| 
 85| ## Daño al vehículo
 86| 
 87| Cada vehículo tiene **estructura** (de 6 a 10). Con la mitad o menos (redondeando hacia arriba: 4 en el Seat) está **averiado**: −1 dado a Conducir y baja un paso de velocidad (rápida, normal, lenta; la lenta no baja más). En 0, **destruido**: no anda.
 88| 
 89| - **Arma de fuego:** la mitad de su daño a la estructura, redondeando abajo, mínimo 1 antes del blindaje.
 90| - **Molotov:** 2 a la estructura y el coche arde: 1 más por ronda. Apagarlo es una acción con extintor; sin extintor no se apaga. Los ocupantes reciben 1 de daño agravado por ronda (fijo, el blindaje no lo resta) hasta que bajan; bajar es una acción y cuesta 1 agravado.
 91| - **Embestida:** el daño de arriba.
 92| - **Blindaje:** resta su valor al daño de cada impacto, tanto a la estructura como a los ocupantes, y puede dejarlo en 0.
 93| 
 94| ## Robar un coche
 95| 
 96| Abrir y puentear un coche viejo es @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}. Uno moderno con llave de proximidad pide además @tirada{attributes.intelligence+skills.technology|3|Inteligencia + Tecnología (dif. 3)}, o quitarle la llave al dueño. Con un fallo suena la alarma: la calle entera mira y suma +1 Peligro.
 97| 
 98| Los sedanes de Somnia llevan un **GPS de flota** y tienen matones adentro: hay que sacarlos antes, y eso es una escena, no una tirada. Con el coche robado, quien busque el localizador tira @tirada{attributes.wits+skills.technology|2|Astucia + Tecnología (dif. 2)}. Con éxito lo desactiva. Con fallo, un coche negro aparece detrás en veinte minutos. Antes de desactivarlo se puede leer el historial de rutas: da recorridos y direcciones, y el Narrador decide qué hay.
 99| 
100| Cada coche robado en zona con cámaras (la Alameda, calle Larios, la estación María Zambrano) suma +1 Peligro. Robar la patrulla suma +2: la matrícula entra en la lista de la comisaría esa misma noche.
101| 
102| ## Subir, bajar y viajar
103| 
104| En Foundry cada vehículo es un token. Para subir, poné tu token al lado y usá el botón **Subir** en el HUD del token del vehículo; para bajar, **Bajar**. Los pasajeros viajan dentro: desaparecen del mapa y se mueven con el vehículo. No entran más personas que **plazas**; el primero en subir es el conductor, salvo que el Narrador lo reasigne.
