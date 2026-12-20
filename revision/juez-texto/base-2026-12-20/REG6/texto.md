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
11| Málaga de noche es de quien tiene coche. Estas reglas siguen la lógica de H5: contiendas, márgenes y Desesperación.
12| 
13| ## Conducir
14| 
15| Ir de Huelin al centro no pide tirada. Se tira @tirada{attributes.dexterity+skills.drive|0|Destreza + Conducir} cuando hay estrés: huir, seguir a alguien, esquivar un choque. Para seguir sin ser visto o leer el tráfico, @tirada{attributes.wits+skills.drive|0|Astucia + Conducir}.
16| 
17| Suma la **maniobra** del vehículo a la reserva (+1 la patrulla, −1 la furgoneta y la ambulancia).
18| 
19| | Situación | Dificultad / penalizador |
20| |---|---|
21| | Calle despejada, conducción tensa | 2 |
22| | Lluvia o asfalto mojado del puerto | +1 dif. |
23| | De noche sin luces (para no ser visto) | +2 dif. |
24| | Callejón del centro histórico, peatonal | +2 dif.; −2 extra a furgoneta y ambulancia |
25| | Contramano por la Alameda | +3 dif. y +1 Peligro |
26| 
27| Un fallo total es un golpe: el coche recibe 2 de daño.
28| 
29| ## Persecución
30| 
31| La persecución es una contienda que se repite por turnos. Cada turno, el que huye y el que persigue tiran Destreza + Conducir + maniobra. El que gana suma su margen a una **ventaja** acumulada; el que pierde no resta, pero si saca fallo total, su rival gana 2 de ventaja gratis.
32| 
33| - **3 de ventaja para el que huye:** escapa. Los pierde en el tráfico o en un garaje.
34| - **3 de ventaja para el perseguidor:** alcanza. Puede cerrar el paso, embestir o dejar que sus pasajeros disparen a quemarropa.
35| - La **velocidad** inclina la balanza: el vehículo *rápido* suma +1 al margen de cada turno ganado contra uno *lento*, si el tramo es recto (avenida, autovía del puerto). En callejones no cuenta.
36| 
37| **Desesperación por Credo.** Los dados de Desesperación entran cuando la persecución encaja con el Credo:
38| - **Marciales:** cuando persiguen para alcanzar y pelear, o embisten.
39| - **Clandestinos:** cuando huyen, se esconden o se pegan detrás de un coche sin ser vistos.
40| 
41| Otros Credos, solo si la persecución sirve a su causa directa. Las Extralimitaciones al volante son espectaculares: semáforos en rojo, terrazas arrasadas y una patrulla en camino.
42| 
43| ## Embestir y atropellar
44| 
45| Embestir es una contienda: Destreza + Conducir contra Destreza + Conducir del otro conductor, o contra Destreza + Atletismo si es un peatón. Daño = **margen + N**:
46| 
47| | Vehículo | N |
48| |---|---|
49| | Taxi, coche, sedán, patrulla | +2 |
50| | Furgoneta, ambulancia | +3 |
51| 
52| Contra otro coche, el daño va a su estructura y sus ocupantes reciben la mitad como superficial. Contra un peatón, el atropello es superficial a poca velocidad y agravado lanzado (huesos rotos). El propio vehículo recibe la mitad del daño que hizo, redondeando hacia abajo, y sus ocupantes 1 superficial.
53| 
54| ## Disparar desde o contra un vehículo
55| 
56| - **Pasajeros disparando:** −2 dados con el coche en movimiento, −3 si el conductor está maniobrando fuerte ese turno. El conductor no puede disparar y conducir a la vez sin un −3 a ambas cosas.
57| - **Contra los ocupantes:** el coche es cobertura. Quien está adentro se defiende con su reserva completa; el **blindaje** resta su valor al daño de cada impacto.
58| - **Neumáticos:** apuntar a una rueda es Compostura + Armas de fuego a dificultad 3. Si acierta, el conductor tira a dificultad +2 hasta que pare.
59| - **El conductor:** si queda incapacitado, el coche choca en el turno siguiente salvo que alguien agarre el volante (Destreza + Conducir, dif. 3).
60| 
61| ## Daño al vehículo
62| 
63| Cada vehículo tiene **estructura** (de 6 a 10). Con la mitad o menos está **averiado**: −1 dado a Conducir y pierde un paso de velocidad. En 0, **destruido**: no anda, y si el daño fue de fuego, arde en dos turnos. Una @item{molotov} contra un coche daña la estructura y alcanza a los ocupantes si van con las ventanillas abiertas.
64| 
65| ## Subir, bajar y viajar
66| 
67| En Foundry cada vehículo es un token. Para subir, poné tu token al lado y usá el botón **Subir** en el HUD del token del vehículo; para bajar, **Bajar**. Los pasajeros viajan dentro: desaparecen del mapa y se mueven con el vehículo. No entran más personas que **plazas**; el primero en subir es el conductor, salvo que el Narrador lo reasigne.
68| 
69| ## Los vehículos de la crónica
70| 
71| | Vehículo | Plazas | Estructura | Maniobra | Blindaje | Dónde está |
72| |---|---|---|---|---|---|
73| | @vehiculo{seat-celula} | 5 | 7 | 0 | 0 | Garaje de Huelin |
74| | @vehiculo{sedan-somnia-1} | 5 | 8 | 0 | 1 | Plaza de Huelin, frente al portal de Elías |
75| | @vehiculo{sedan-somnia-2} | 5 | 8 | 0 | 1 | Carretería, frente a Somnia |
76| | @vehiculo{ambulancia-somnia} | 4 | 10 | −1 | 0 | Muelle de carga de Somnia |
77| | @vehiculo{furgoneta-ghoul} | 3 | 9 | −1 | 0 | Muelle Uno, muelles de carga |
78| | @vehiculo{taxi-malaga} | 5 | 6 | 0 | 0 | Parada de la estación María Zambrano |
79| | @vehiculo{patrulla-policia} | 5 | 8 | +1 | 0 | Comisaría Provincial |
80| 
81| Los sedanes y la patrulla son *rápidos*; la ambulancia y la furgoneta, *lentas*; el resto, normales.
82| 
83| ## Robar un coche
84| 
85| Abrir y puentear un coche viejo es @tirada{attributes.dexterity+skills.larceny|2|Destreza + Latrocinio (dif. 2)}. Uno moderno con llave de proximidad pide además @tirada{attributes.intelligence+skills.technology|3|Inteligencia + Tecnología (dif. 3)}, o quitarle la llave al dueño. Si la alarma suena, la calle entera mira.
86| 
87| Los sedanes de Somnia llevan un **GPS de flota**. Si la célula se lleva uno sin encontrarlo (Astucia + Tecnología, dif. 2), un auto negro aparece detrás en veinte minutos. Pero el GPS también es un regalo: su historial de rutas muestra todos los portales que vigila @npc{maton-somnia|la gente de Somnia}, y lleva hasta el garaje donde aparca la @npc{dra-salas|Dra. Salas}.
88| 
89| Cada coche robado en zona con cámaras suma +1 Peligro. Robar la patrulla suma +2 y trae a toda la policía de Málaga.
