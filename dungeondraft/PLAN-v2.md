# Mapas en Dungeondraft, v2: rediseño desde la historia

> **Estado (2026-11-16):** **aprobado** con las recomendaciones de §8 (ver «Decisiones tomadas»).
> Fase 2 (esquemas del complejo Somnia) aprobada el 2026-11-16: `planos-v2/somnia.json`, `planos-v2/convento.json`,
> hojas en `planos-v2/revision/` (`node dungeondraft/tools/revision_planos.mjs`); cambios de texto pendientes en
> `planos-v2/CAMBIOS-TEXTO.md`.
>
> **Fase 3, piloto (2026-11-16): hecho, en revisión.** Comparaciones en `mapas-v2/comparaciones/`.
> - Piezas: `tools/piezas_v2.py` + `pack/piezas-v2.json` (40 objetos Gemini, estilo `tile`; ~US$ 6). Pisos:
>   `tools/pisos_v2.py` (baldosas sintéticas con color y junta medidos de las muestras, hormigón sintético con
>   juntas cada 10 pies; 40 pies por textura, variantes a/b). Desgaste: `tools/calcos_v2.py` (procedural; Z-Image
>   solo para grietas, pisadas, humedad).
> - Vestidos: `vestidos/comun.py`, `vestidos/somnia_planta_nueva.py`, `vestidos/huelin_plaza.py` →
>   `mapas-v2/` (+ `postproceso.py` del skill).
> - Huelin reubicado ~350 m al oeste (bloques en H de Plaza Comenillas; `sectores/mejoras.json`): el sector
>   original no tenía plaza.
> - D6: la armonización con Gemini (`tools/armonizar.py`) conserva la geometría pero no suma pintura y borra
>   desgaste → **no se usa**. La v1 (`PLAN.md`, 2026-11-15) queda como
> referencia de la infraestructura, que se reutiliza.
>
> **Sectores críticos (2026-11-18): aprobados.** Carretería, Gaona, Martiricos y Huelin rehechos en
> `sectores-v2/` (composición propia en metros → esquema, mapa DD y geo de Foundry; ver su README). Ya están en el
> módulo de prueba. La puerta de visitas del convento (entrada 2 de Gaona) espera al interior del convento v2.
>
> **Decisiones tomadas (2026-11-16):** D1 complejo contiguo · D2 se corrigen los textos (salas, malaga
> y su traducción en `content/en/`) en un commit aparte · D3 montacamillas · D4 Gemini para piezas
> principales, local para variantes y decals · D5 primero los 10 que usa la historia (6 interiores:
> planta nueva, planta vieja, cripta, convento, piso, laboratorio; 4 sectores: Carretería, Gaona,
> Martiricos, plaza de Huelin), el resto después del piloto · D6 la armonización se prueba en el piloto
> y se elige mirando · D7 sin variantes de estado (el incendio, como tiles) · D8 el convento respeta
> 80×60 pies.
>
> **Geografía real (OSM):** Gaona sale de Carretería hacia el NNO; la esquina está en
> ~36.7244, −4.4207, unos 400 m al este del POI viejo de Somnia. El complejo ocupa la manzana al
> oeste de Gaona y al norte de Carretería: planta nueva al SO (fachada a Carretería), planta vieja
> (el hospital de las Hermanas) en la esquina, convento al norte con el portón sobre Gaona, la cripta
> bajo convento y hospital, y el callejón trasero del muelle entre la planta nueva y el convento.

## 0. Por qué la v1 no sirve

La v1 calcó cada mapa pintado por IA en Dungeondraft: misma planta, mismos muebles recortados del
mismo pintado y texturas sacadas de él. Con esos insumos, como mucho daba una copia, y salió una copia peor:

| Qué | v1 (DD) | Mapas IA (Gemini / local) |
|---|---|---|
| Planta | idéntica | – |
| Pisos | un parche rectangular por sala; pasillos partidos en 2–3 colores; repetición visible (damero de la cripta, baldosa del laboratorio) | continuos, con desgaste que sigue el uso |
| Narrativa en el piso | casi nada | marcas de ruedas, papeles, charcos, rayones |
| Muebles | ~70 recortes, sin variantes | únicos por sala |
| Sectores | OSM literal: un mar de azoteas iguales (Huelin), sendas del cementerio como tubos, calle vacía | más vivos, pero también OSM literal |

Lo que DD aporta y la IA no: geometría exacta y editable, muros, puertas y luces que coinciden al
píxel, un estilo coherente en las 18 escenas y la posibilidad de **rediseñar** sin repintar a ciegas.
La v2 aprovecha eso para hacer **mejores mapas**, no copias.

## 1. Principios

1. **La historia manda.** Cada mapa nace de un *brief*: qué escena se juega ahí, quién está, por dónde
   se entra y se sale, dónde se esconde, dónde se pelea. El plano viejo es un antecedente, no una
   plantilla.
2. **Recorridos diseñados.** Cada mapa tiene su recorrido jugable explícito: el bucle de persecución
   de la planta nueva, las dos rutas de sigilo de la planta vieja, el asedio del piso de Elías, las
   capas de seguridad del laboratorio.
3. **Las pistas están en el mapa.** Lo que el texto de cada sala nombra (el rack con el agujero en el
   piso, la cera hasta la puerta de piedra, el corcho, las marcas de camilla que mueren contra la
   pared) se ve, pero sin texto.
4. **Arquitectura real de Málaga.** Un hospital del XVII con muros gruesos, un bloque de Huelin de los
   70 con galería al patio de luces, una torre de cristal en Martiricos.
5. **El listón es el mapa IA.** Cada mapa nuevo se compara lado a lado con su versión IA y solo se
   acepta si gana.
6. **MAPS_SPEC sigue vigente**: sin puertas pintadas, sin luz pintada, sin texto, los muebles móviles
   como tiles, 150 px por casilla en interiores y 50 px/m en sectores, y las métricas de §5.

## 2. Contradicciones de la historia que el mapa obliga a resolver

Sin resolver estas contradicciones no se puede dibujar. Son decisiones tuyas (§8); al lado de cada
una va mi recomendación.

| # | Contradicción | Recomiendo |
|---|---|---|
| G1 | El texto dice que el convento está «pegado por detrás» de Somnia y que la cripta corre bajo los dos. En `pois.json` el convento queda ~180 m al sureste. En los planos el hospital viejo está al **este** del convento. | **Un solo complejo**: Carretería → planta nueva → planta vieja (el hospital de las Hermanas, s. XVII) → convento sobre Gaona, con la cripta bajo convento y hospital. Se mueve el POI del convento y el sector `convento-gaona` se recentra en la esquina Carretería–Gaona. |
| G2 | Hay tres puertas tapiadas distintas entre convento y planta vieja. | Una sola: en la galería este del convento, compartiendo muro con la sala de máquinas (B8) de la planta vieja; por eso «el muro está tibio». Desde la calle Gaona se ve el mortero rascado del mismo vano. |
| G3 | Hay dos puertas de piedra en la ruta de escape (B12 y E6). | Una sola, al pie de la bajada de piedra: la que «alguien sostiene». La palanca escondida queda del lado de la planta vieja. |
| G4 | Las camas del hospital llegan a la cripta por una escalera medieval. | Un **montacamillas** viejo de 1960, oxidado, junto a la bajada. Explica las camas y las marcas de ruedas y da una segunda vía de bajada, ruidosa. |
| G5 | Las luces de los planos contradicen al spec (no hay luz en el rack ni en el relicario; el piso tiene oscuridad 0.8 y ninguna ventana). | Se corrige en los planos nuevos. |
| G6 | Los textos no coinciden en el nombre de la vecina (Pepa / Remedios), en Gálvez (cobra de Somnia o aliado futuro) ni en la cama de Marcos («la del este más cercana al vidrio», cuando el vidrio está al oeste). | Corrijo el texto de `content/salas/` en un commit aparte, con la lista de cambios para que la apruebes. |

## 3. Interiores: qué cambia en cada uno

Escala y formato iguales (5 pies por casilla, ≤ 80×60 pies). Entre paréntesis, la escena que lo usa.

**somnia-planta-nueva — «la ratonera»** (Acto 1, persecución)
- Fachada a Carretería: el hall de cristal da a una franja de vereda y calle mojada visibles; en el
  plano viejo daba a un estacionamiento. La «trampa más cruel» se ve: la calle a dos metros.
- Muelle en **medio nivel más bajo**, con andén de carga elevado (desnivel, escalera y rampa). Así
  cobran sentido el «nivel inferior» y la puerta que «baja al muelle».
- Detrás, una franja del **callejón**: garita, contenedor verde, la puerta de servicio encadenada por
  donde entra Elías, y la bahía de la ambulancia.
- **Bucle de persecución** dibujado: pasillo de cristal → sala de ensayos → puerta sur (Marcos corta)
  → pasillo central sin salida → control de acceso → recepción/hall (trampa) o pasillo de servicio
  → muelle.
- La cama de Marcos contra el vidrio, con la rejilla de intercomunicador que explica por qué su voz
  atraviesa el cristal.
- Utilería: marcas del carro del limpiador hacia la frontera, plano de evacuación con la planta vieja
  tapada con cinta (solo formas), extintor, hacha en su gabinete, armarios y estantes que sirven de
  escondite.

**somnia-planta-vieja — «el hospital de las Hermanas»** (Actos 1 y 3, sigilo)
- La cáscara del XVII: muros de 2 pies, crujías abovedadas (pilastras), ventanas tapiadas, y tabiques
  de los 60 metidos adentro. Dos capas de época que se leen a simple vista.
- **Dos rutas**: la norte (segura, con el zumbido del rack) más el atajo por la sala de máquinas,
  contra la sur (charcos, cámara que barre) que lleva a la bajada de piedra **al fondo**, con un
  rastro de cera y pétalos hasta la puerta.
- Agujero en el piso del rack, con los cables y el tubo médico que bajan; caldera con espacio
  detrás, para pelear donde duerme el ghoul; tablero de palancas; montacamillas (G4).
- Cámaras como objetos físicos en la pared; el cono de visión, si hace falta, va como dibujo de Foundry.

**piso-de-elias — «tercero sin ascensor»** (Interludio y Acto 2, refugio y asedio)
- Piso real de Huelin de los 70, unos 70 m²: **balcón** a la plaza (por ahí entra el neón), cocina con
  **galería al patio de luces** (segunda salida para el asedio, bajando por la bajante), dormitorio y
  un cuarto trastero con pilas de diarios (terreno difícil).
- Rellano con la escalera alrededor del hueco, la puerta de la vecina con su mirilla, y la puerta de
  Elías con tres cerrojos: es la línea de la Custodia.
- El corcho ocupa la pared entera del living, a la vista de la heladera del rincón. El espejo del baño,
  tapado. Asientos para cuatro PJ y Elías (como tiles).

**convento-planta — el convento de la Anunciación** (Acto 2 de día y Acto 3 de noche)
- **Escala de claustro de verdad**: patio de unos 30×30 pies con naranjos secos en alcorques y el pozo
  en el centro, galerías de 10 pies, refectorio largo, iglesia en un lateral. Llega al tope de 80×60
  pies (ver D8).
- La obra de rehabilitación: andamio y materiales en una galería, que dan cobertura y luz de día.
- Galería este con las 4 celdas y la puerta tapiada tibia (G2). La celda 4 tiene una puerta de servicio
  disimulada, y ahí terminan las marcas de camilla.
- La bajada de la sacristía, alineada en serio con la escalera de la cripta.

**cripta — la cámara del relicario** (Acto 3, clímax)
- Nave románica con 4 columnas y el relicario como foco central; seis camas en corona, con los tubos
  por el piso (tiles, se pueden cortar).
- **Osario con segunda boca** a la cámara: el flanco por donde embosca Marcos.
- El laboratorio tras el arco bajo, **con salida propia** al pasillo lateral (la huida de Salas sin
  cruzar la pelea), y oxígeno y éter pegados a esa salida.
- **Óculo** en la bóveda, bajo el pozo del claustro: por ahí cae la bengala y, al amanecer, el haz de
  luz (luz de Foundry).
- Pasillo lateral largo que sube en tramos de escalones hasta la puerta de piedra única (G3), que abre
  **hacia afuera de la cámara**, así se puede sostener con el cuerpo. Llegada del montacamillas.

**laboratorio-satelite** (Acto 2, infiltración)
- **Tres paneles** en el mismo lienzo: planta baja (vestíbulo con molinetes, ascensores, escalera,
  puerta al río), **sótano garaje** (rampa con barrera, la plaza de Salas, el coche del matón) y planta 6.
- Planta 6 con **muro cortina de cristal** (ventanas en Foundry) que mira al río y a La Rosaleda,
  puertas de ascensor, y la cámara domo de verdad al fondo del pasillo.
- Seguridad en capas, legible: molinete o puerta del río → escalera o ascensor con llave → lector →
  esclusa → cámara → servidores y despacho cerrados.

**comisaria-interior** (sandbox, prioridad baja)
- Núcleo de escalera y ascensor, aseos, sala de espera del DNI, pasillo de calabozos de 6 pies,
  garaje-esclusa con portón basculante, y la ruta del «hombre de traje» que esquiva el arco.

## 4. Sectores: de OSM literal a composición jugable

El esqueleto de calles sigue saliendo de OSM (las calles están donde están), pero el mapa se
**compone**:

- **Las manzanas a nivel de calle**: portales, persianas de locales, toldos, terrazas plegadas,
  bolardos, contenedores, coches aparcados de fondo, motos, alcorques, imbornales. Las azoteas, con
  variedad (teja, azotea con tendederos, patios de luces, claraboyas) y solo donde no se juega.
- **El edificio clave en corte**, cuando no tiene interior propio o cuando la escena pasa en la
  puerta: el garaje de la célula abierto, la ventana del bar de Paco con su terraza, la ventanilla de
  la farmacia, el portal del hostal.
- **Cobertura y vigilancia** donde la historia las necesita: cámaras como objetos, el ángulo muerto
  detrás del contenedor, portales para esconderse, el coche en doble fila.
- **Vehículos de la trama** (sedanes de Somnia, ambulancia, furgoneta, taxi): siguen siendo tokens. Se
  hornean solo los coches de fondo.

| Sector | Prioridad | Qué tiene que leerse |
|---|---|---|
| somnia-carreteria | crítico | fachada del XIX con el hall de cristal; el **callejón trasero** con garita, contenedor, persiana y puerta de servicio, y la bahía de la ambulancia; cámaras en las esquinas; portales de enfrente; salida de persecución |
| convento-gaona | crítico | calle estrechísima con balcones; portón del convento y puerta de la galería; puerta tapiada con el mortero rascado; coche de los matones en la esquina; claustro visible desde arriba |
| martiricos-laboratorio | crítico | torre de cristal en Y; plaza de losas claras; **rampa del garaje** muy iluminada; cauce del Guadalmedina casi seco entre muros, con arboleda; puerta del río sin cámara; aparcamiento en batería |
| huelin-plaza | crítico | plaza con dos ficus y bancos de piedra; **bar de Paco con ventana y terraza**; portal de Elías; cajero (la única cámara); pasaje peatonal al parque; plaza de doble fila |
| huelin-garaje | medio | hilera de cocheras con persianas de colores; **la cochera de la célula abierta**, con el banco de Mara (no tiene interior propio); taller de enfrente; camión en la Carretera de Cádiz; callejón de tierra a las vías |
| perchel-estacion | medio | explanada de la estación; parada de taxis; marquesina con el banco del durmiente; portal del hostal junto al locutorio |
| malagueta | medio | paseo iluminado contra arena oscura sin cobertura; pasarelas de madera con el hueco debajo; chiringuito; mar. Las letras gigantes no van (son texto). |
| alameda-farmacia | opcional | plátanos de sombra; ventanilla blindada; boca de Larios con el coche patrulla; quioscos cerrados; carril bus |
| muelle-uno | opcional | pérgola blanca; tarima mojada; yates; valla del puerto con la puerta de servicio; contenedores; grúa |
| comisaria | opcional | resolver plaza contra jardín (los textos se contradicen); acceso de vehículos con barrera; bar enfrente |
| cementerio-ingles | opcional | terrazas en la ladera; cipreses y pinos; capilla de San Jorge; verja con candado; tapia baja trepable |

## 5. Biblioteca de assets nueva

El cuello de botella de la v1 fueron los assets: con recortes del mapa viejo no hay mapa nuevo.

- **Fuente principal: el pipeline de tiles que ya existe** (`generar-arte.mjs --estilo tile`, con
  Gemini 3 Pro Image sobre verde chroma, más `npm run tiles` para el alfa). Es el mismo modelo que
  pintó los mapas IA, así que el look encaja. Pasa a generar también **muebles fijos** para el pack de
  DD, no solo tiles de Foundry.
- **Variantes y retoques en local**: Qwen-Image-Edit 2511 (la misma pieza con otro desgaste o estado),
  FLUX.2 klein / Z-Image para calcos y decals, BiRefNet para recortar. Todo con hoja de contactos
  antes de usarlo.
- **Pisos grandes y sin costura**: texturas de 20–40 pies, 3–4 variantes por material, y la mugre y la
  humedad con pinceles de terreno en vez de rectángulos por sala. Cada pasillo, de un solo material.
- **Decals** (lo que hoy hace ganar a la IA): marcas de ruedas, rayones de arrastre, charcos, humedad,
  cera, sal, papeles sueltos, colillas, hojas, sangre seca, grietas, mortero rascado.
- **Kit de calle**: palmeras, ficus, plátanos, cipreses, contenedores (verde, amarillo, azul),
  quioscos, marquesinas, bancos, bolardos, toldos, aires acondicionados, tendederos, macetas,
  coches y motos cenitales, señalización horizontal sin texto.

Estimación: unas 250 piezas, unas 300–350 generaciones con reintentos. El costo de Gemini lo confirmo
con la tarifa vigente antes de lanzar; la parte local es gratis.

## 6. Cómo se construye

**Fuente.** El plano JSON rediseñado sigue siendo la fuente de muros, vanos, luces y regiones (lo lee
`construir-contenido` sin cambios). Mientras no lo apruebes vive en `dungeondraft/planos-v2/`, nunca en
`content/`. El arte de cada mapa sale de un script de vestido por mapa (`dungeondraft/vestidos/<id>.py`,
con `ddmap`) que lee los muros del JSON y agrega pisos, desgaste, muebles, decals y foco. Los dos
generadores genéricos de la v1 no alcanzan para mapas con personalidad.

**Fases.** Cada fase termina con algo que revisás.

1. **Decisiones** (§8): respondés las preguntas y queda fijado el mapa del complejo Somnia–convento.
2. **Briefs y esquemas.** Por mapa: brief de una página (escena, recorrido, pistas y dónde están) y el
   plano rediseñado como **esquema** rápido (`construir-planos`). Iterar el esquema es barato; el arte,
   no. Lo revisás por lotes.
3. **Kit visual y piloto.** Assets del piloto más **somnia-planta-nueva** y **huelin-plaza** completos
   en DD (un interior y un sector), comparados lado a lado con sus versiones IA. Si no ganan, se ajusta
   el kit antes de seguir. Acá probamos también la pasada de armonización (D6).
4. **Producción por lotes**, para que los mapas conectados salgan coherentes entre sí:
   - Lote A, el complejo Somnia: planta vieja, cripta, convento, somnia-carreteria y convento-gaona.
   - Lote B, Huelin: piso de Elías y huelin-garaje.
   - Lote C, el laboratorio: laboratorio-satelite y martiricos.
   - Lote D, el resto: comisaría (interior y sector), perchel, malagueta, alameda, muelle-uno y
     cementerio.
5. **Integración.** Módulo de prueba `dvv-mapas-dd`, como en la v1, con las escenas nuevas (muros,
   luces y regiones gemelas reenlazadas) y capturas desde Foundry real. Correcciones de texto en
   `content/salas/` (G6) en un commit aparte.
6. **Pase al módulo principal**, cuando lo apruebes: planos-v2 a `content/planos/` y los `.webp` a
   `assets/mapas/`.

**Criterios de aceptación por mapa**
- Gana en la comparación lado a lado con el mapa IA.
- Cada pista y cada sala del texto se puede señalar en el mapa.
- El recorrido del brief funciona en Foundry: rutas, escondites, gemelas de transición.
- Checklist de MAPS_SPEC §7 y métricas de §5.
- Sin repetición de textura visible ni parches rectangulares de piso.

## 7. Qué no cambia

Infraestructura de la v1: `ddmap`, `exportar.py`, `dd2vtt_a_foundry.py`, el pack `DelVeloVigilia`
(crece), `modulo_prueba.mjs` y `probar_foundry.mjs`. No entran en esta tarea `malaga.webp` ni
`landing.webp`.

## 8. Decisiones abiertas

- **D1.** Geografía Somnia–convento (G1): ¿complejo contiguo (recomendado) o se mantienen los 180 m y
  el pasillo lateral es un túnel largo?
- **D2.** ¿Puedo corregir los textos de `content/salas/` y `content/malaga/` donde se contradicen
  (G2, G3, G6), en un commit aparte con la lista?
- **D3.** ¿Agrego el montacamillas (G4)?
- **D4.** Assets: ¿Gemini para las piezas principales y local para variantes y decals (recomendado), o
  todo local?
- **D5.** Alcance: ¿los 18 mapas en los cuatro lotes, o primero solo los críticos (4 interiores del
  Acto 1–3 + 4 sectores) y el resto después?
- **D6.** ¿Probamos en el piloto una pasada de **armonización**? Sería img2img de denoise bajo con
  Qwen-Image-Edit o Gemini sobre el export de DD, con la corrección afín y el QC de alineación que ya
  existen. Unifica tinta y luz como en los mapas IA, a costa de que la imagen ya no salga 100% de DD.
  El `.dungeondraft_map` sigue siendo la fuente.
- **D7.** Variantes de estado (cripta después del incendio, convento con la obra avanzada): ¿las
  querés o una imagen por mapa alcanza?
- **D8.** ¿El convento puede pasar del tope de 80×60 pies de MAPS_SPEC (un claustro real es más
  grande), o lo ajusto al tope?
