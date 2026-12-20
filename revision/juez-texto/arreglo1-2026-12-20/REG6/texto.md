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
11| Málaga de noche es de quien tiene coche. Estas reglas siguen la lógica de Cazador 5ª: contiendas, márgenes y Desesperación.
12| 
13| ## Conducir
14| 
15| Ir de Huelin al centro no pide tirada. Con estrés (huir, seguir a alguien, esquivar un choque) se tira @tirada{attributes.dexterity+skills.drive|2|Destreza + Conducir (dif. 2)}. Para seguir un coche sin que lo note o leer el tráfico, @tirada{attributes.wits+skills.drive|2|Astucia + Conducir (dif. 2)}: con éxito, no te ven; con fallo, te ven y el otro sabe que lo siguen.
16| 
17| Sumá la **maniobra** del vehículo a la reserva. Un **fallo total** (ningún éxito) en una tirada sola es un golpe: el coche pierde 2 de estructura.
18| 
19| Las condiciones de la calle cambian la tirada sola y las contiendas (persecución, embestida), que no tienen dificultad: ahí cada +1 de dificultad es −1 dado para quien sufre la condición. La dificultad nunca pasa de 5.
20| 
21| | Situación | Dificultad | Dados en una contienda |
22| |---|---|---|
23| | Calle despejada, conducción tensa | 2 | sin cambio |
24| | Lluvia o asfalto mojado del puerto | +1 | −1 |
25| | De noche sin luces (para no ser visto) | +2 | −2 |
26| | Callejón del centro histórico, peatonal | +2 | −2, y −2 más la furgoneta y la ambulancia |
27| | Contramano por la Alameda | +2 y +1 Peligro | −2 |
28| 
29| ## Los vehículos de la crónica
30| 
31| | Vehículo | Plazas | Estructura | Maniobra | Velocidad | Blindaje | Dónde está |
32| |---|---|---|---|---|---|---|
33| | @vehiculo{utilitario-elias} | 4 | 6 | 0 | lenta | 0 | Callejón de Somnia (Acto 1); con Elías hasta sacar el Seat |
34| | @vehiculo{seat-celula} | 5 | 7 | 0 | normal | 0 | Garaje de Huelin |
35| | @vehiculo{sedan-somnia-1} | 5 | 8 | 0 | rápida | 1 | Plaza de Huelin, frente al portal de Elías |
36| | @vehiculo{sedan-somnia-2} | 5 | 8 | 0 | rápida | 1 | Carretería, frente a Somnia |
37| | @vehiculo{ambulancia-somnia} | 4 | 10 | −1 | lenta | 0 | Muelle de carga de Somnia |
38| | @vehiculo{furgoneta-ghoul} | 3 | 9 | −1 | lenta | 0 | Muelle Uno, muelles de carga |
39| | @vehiculo{taxi-malaga} | 5 | 6 | 0 | normal | 0 | Parada de la estación María Zambrano |
40| | @vehiculo{patrulla-policia} | 5 | 8 | +1 | rápida | 0 | Comisaría Provincial |
41| 
42| El utilitario es viejo y confiable: lo maneja Elías y no entra a la torre ni a Somnia. El coche negro de la Dra. Salas es uno de los sedanes.
43| 
44| ## Persecución
45| 
46| Un solo **contador de ventaja**, de 0 a 4, a favor de quien huye: el mismo del Acto 1 (ahí cuenta los pasos que le lleva el perseguidor). Arranca en 2, o en 3 si quien huye salió primero.
47| 
48| Cada ronda (una calle, una curva), el que huye y el que persigue tiran Destreza + Conducir + maniobra, enfrentados. Quien gana mueve el contador 1 a su favor (2 con margen 3 o más). Un empate no lo mueve.
49| 
50| - **4: escapa.** Los pierde en el tráfico o en un garaje.
51| - **0: lo alcanzan.** Pueden cerrarle el paso, embestir o disparar a quemarropa.
52| - **Seis rondas sin resolverse:** entra una patrulla y el Narrador corta con esa consecuencia.
53| 
54| La **velocidad** inclina la balanza en tramo recto (avenida, autovía del puerto): rápido contra normal, o normal contra lento, suma +1 dado; rápido contra lento, +2. En callejones no cuenta. Un ejemplo: el Seat (normal) huye del sedán (rápido) por la avenida. El sedán tira con +1; si gana con margen 2, el contador baja de 2 a 1.
55| 
56| **Desesperación por Credo.** Los dados de Desesperación entran cuando la persecución encaja con el Credo:
57| - **Marciales:** persiguen para alcanzar y pelear, o embisten.
58| - **Clandestinos:** huyen, se esconden o se pegan detrás de un coche sin ser vistos.
59| - **Emprendedores:** el coche es lo que hay que conseguir o proteger.
60| - **Fieles:** hay un inocente en el coche o en la calle.
61| - **Inquisitivos:** siguen una pista.
62| 
63| Cada 1 en los dados de Desesperación es +1 Peligro, como siempre. Una Extralimitación al volante deja un testigo con nombre: la terraza del Perchel con sus mesas, la patrulla que anota la matrícula, la cámara de la Alameda.
64| 
65| ## Embestir y atropellar
66| 
67| Embestir es una contienda: Destreza + Conducir contra Destreza + Conducir del otro conductor, o contra Destreza + Atletismo si es un peatón. Daño = **margen + 2** (+3 la furgoneta y la ambulancia).
68| 
69| - **Gana el que embiste:** el daño va a la estructura del otro coche y sus ocupantes reciben 1 superficial cada uno (2 con margen 3 o más). El que embistió pierde la mitad de ese daño en estructura (redondeando abajo) y sus ocupantes, 1 superficial.
70| - **Pierde:** no hay daño y el rival mueve el contador 1 a su favor.
71| - **Un peatón:** el atropello es superficial a velocidad de ciudad; si el coche venía en plena persecución, agravado (huesos rotos).
72| 
73| ## Disparar desde o contra un vehículo
74| 
75| - **Pasajeros disparando:** −2 dados con el coche en movimiento, −3 si el conductor ganó la tirada de esta ronda. El conductor que dispara tiene −3 a ambas cosas. Los penalizadores no se acumulan: rige el mayor.
76| - **Contra los ocupantes:** el coche es cobertura (−2 dados al atacante) y quien está adentro se defiende con su reserva completa.
77| - **Neumáticos:** apuntar a una rueda es @tirada{attributes.dexterity+skills.firearms|3|Destreza + Armas de Fuego (dif. 3)}. Con éxito, el conductor tiene −2 dados a Conducir hasta que pare. Con fallo, el tiro pega en la chapa y el conductor lo oye.
78| - **El conductor:** si queda incapacitado, el coche choca en la ronda siguiente salvo que alguien agarre el volante con @tirada{attributes.dexterity+skills.drive|3|Destreza + Conducir (dif. 3)}.
79| 
80| ## Daño al vehículo
81| 
82| Cada vehículo tiene **estructura** (de 6 a 10). Con la mitad o menos está **averiado**: −1 dado a Conducir y baja un paso de velocidad (rápida, normal, lenta; la lenta no baja más). En 0, **destruido**: no anda.
83| 
84| - **Arma de fuego:** la mitad de su daño a la estructura, redondeando abajo, mínimo 1.
85| - **Molotov:** 2 a la estructura y el coche arde: 1 más por ronda hasta que lo apaguen. Los ocupantes reciben 1 de daño agravado por ronda hasta que bajan.
86| - **Embestida:** margen + 2, como arriba.
87| - **Blindaje:** resta su valor al daño de cada impacto, tanto a la estructura como a los ocupantes.
88| 
89| ## Robar un coche
90| 
91| Abrir y puentear un coche viejo es @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}. Uno moderno con llave de proximidad pide además @tirada{attributes.intelligence+skills.technology|3|Inteligencia + Tecnología (dif. 3)}, o quitarle la llave al dueño. Con un fallo suena la alarma: la calle entera mira y suma +1 Peligro.
92| 
93| Los sedanes de Somnia llevan un **GPS de flota** y tienen matones adentro: llevárselos es, primero, sacarlos de ahí. Con el coche robado, quien busque el localizador tira @tirada{attributes.wits+skills.technology|2|Astucia + Tecnología (dif. 2)}. Con éxito lo desactiva. Con fallo, un coche negro aparece detrás en veinte minutos. Antes de desactivarlo se puede leer el historial de rutas: muestra los portales que vigila @npc{maton-somnia|la gente de Somnia} y lleva hasta el garaje donde aparca la @npc{dra-salas|Dra. Salas}.
94| 
95| Cada coche robado en zona con cámaras (la Alameda, calle Larios, la estación María Zambrano) suma +1 Peligro. Robar la patrulla suma +2: la matrícula entra en la lista de la comisaría esa misma noche.
96| 
97| ## Subir, bajar y viajar
98| 
99| En Foundry cada vehículo es un token. Para subir, poné tu token al lado y usá el botón **Subir** en el HUD del token del vehículo; para bajar, **Bajar**. Los pasajeros viajan dentro: desaparecen del mapa y se mueven con el vehículo. No entran más personas que **plazas**; el primero en subir es el conductor, salvo que el Narrador lo reasigne.
