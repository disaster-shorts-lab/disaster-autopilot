# NORMAS FIJAS DE LUIS — léelas antes de escribir o producir cualquier vídeo

Valen para los DOS canales (What If Earl y ORYNAX/Rocco), para los vídeos de YouTube y para las pruebas de TikTok e Instagram.
**Mandan sobre cualquier encargo programado más antiguo**: si el texto de una tarea dice otra cosa (dato real, «no construyas
escenarios», «primer plano solo en pruebas»…), vale esto. El detalle de cada norma está en `CLAUDE.md` y `cutaway/EPISODE_FORMAT.md`.
Registro de mejoras y su estado: documento «Registro de mejoras» del proyecto Youtube Studio de Luis.

## 1. Todo lo que se narra se ve, al detalle, siempre
- Cada frase tiene su plano y ese plano ENSEÑA lo que dice: la acción, **el objeto**, la persona y la gente del sitio.
- **Objetos** (22-12-2026): si la frase mete un objeto («he brings his own recliner», «you hide the remote», «he rolls in a generator
  and a hot tub»), el objeto está en pantalla en esa escena: en la mano (`prop`), de cerca (`insert`), como pieza del sitio o de la acción.
  Si lo enseña una pieza con otro nombre: `"seen": {"recliner": "armchair"}` en la escena. Figurado: `"figurative": ["…"]`.
- **Cantidades enormes** (24-12-2026): si la frase dice «forty waffles», «six thousand cookies» o «two billion presents», se ve la MONTAÑA, no tres
  sueltos: pieza `["heap", x, z, 0, {"of": "gifts", "w": 4, "h": 3}]` en el sitio (`w` = medio ancho y `h` = alto, en metros). Hay de `gifts`, `packages`,
  `pizza`, `cookies`, `waffles`, `donuts`, `hotdogs`, `burgers`, `cans`, `books`, `toys`, `candy`, `laundry`, `cash` y `toilet_paper`; uno nuevo se dibuja
  en `Heaps.ts`. Bloquea desde el 25-12-2026 (`_heaps_unseen`).
- **Papeles que se leen** (24-12-2026): la nota, el tique, la carta, la multa o la lista de la que habla la frase es un PAPEL, no un cartel gigante. Pieza
  `["paper", 0, 1, 0, {"of": "note", "text": ["YOU'RE HIRED", "*FOREVER", "- SANTA"]}]` en el sitio y `"insert": "paper"` en el beat: lo sostiene él con las dos manos
  y el público lo lee con él. `of`: `note`, `receipt` (cada línea «EGGS $19» pone el precio a la derecha), `letter` (con `title` y `stamp`), `fine` y `list` («x BUY MILK» sale
  tachada). La línea con `*` es la importante, en rojo. De 2 a 5 líneas de hasta 14 letras. Con `"on": "fridge"|"door"|"wall"` queda pegado ahí (con `y`).
- **Antes de dar algo por imposible, búscalo**: `python3 -m cutaway.engine.catalogo chimney cookies` dice todo lo que el motor ya tiene con esas palabras (gestos,
  objetos, vehículos, reacciones, montones, piezas y sitios) y cómo se pide; sin palabras, la lista entera.
- **Si el motor no lo tiene, se construye antes de mandar el guion** (sitio en `kit_places.json`, pieza en `KitSets.ts`, acción en
  `stages.json`). También en las pruebas. Nunca se cambia la historia por comodidad ni se reutiliza siempre el mismo sitio.
- Si de verdad no hay manera de enseñarlo, se reescribe la frase.
- Control: `validate._seen_rules` (verbos), `_crowd_rules` (gente), `_boss_rules` y `_object_rules` (objetos y portada; bloquea desde el 23-12-2026).

## 2. La portada y el primer segundo enseñan el chiste sin sonido
- El primer plano lleva a la persona que nombra el gancho («what if your brother…» → el hermano está en el beat 0, haciendo lo que dice
  la frase) y el objeto o la situación del chiste. Nunca el protagonista solo delante de una pared, una pizarra o un fondo vacío.
- El sitio del primer plano es el de la historia (una fiesta en casa empieza en el salón con la fiesta, no en un sitio genérico).
- **Por qué manda esto (datos del 12 al 22-12, los dos canales):** YouTube da ~1.000 visitas a cada vídeo y TikTok ~250 (la tanda de
  prueba) y ninguno pasa de ahí; en TikTok se van a los 3,5 s (Earl) y 5,8 s (Rocco) con cualquier guion. Las 56 aperturas medidas eran
  iguales: el protagonista solo, de pie, quieto mientras la voz acaba la primera frase; lo que provoca el lío llegaba a los ~2,5 s.
  Desde el 23-12 el validador lo bloquea (`validate._opening_scene_rules`):
  - **Fotograma 0 = la situación entera:** el protagonista Y lo que provoca el lío (el otro personaje, gente con `crowd`, un `stage`
    o el objeto del gancho con `"seen"` en la escena 1), ya en plena acción. Santa ya está placado en la chimenea en el primer
    fotograma, no aparece en el segundo 3.
    El render ya pone los gestos de los dos enteros en el fotograma 0 (antes arrancaban de pie y el gesto llegaba a los 0,3 s):
    elige para el beat 0 las poses del momento más fuerte (`punch` + `fall`, no `stand` + `stand`).
  - Cuándo entra la segunda imagen no es norma: medido en los 57 vídeos reales, que cambie antes o después de 1 s no mueve la retención.
  - **Primera frase de 10 palabras como mucho**, y que diga lo que pasa (mejor afirmación que planteamiento).
  - **Corregido el 25-12-2026 (sección 18):** el 23-12 se dejó de planificar `length: long` porque los largos retenían 10–20 puntos
    menos de PORCENTAJE. Mirando segundos vistos y alcance sale lo contrario: los que saltan duran 34–61 s. Lo que sigue valiendo:
    cada frase que no hace avanzar el lío se quita.

## 3. Planos
- Plano normal: personaje ≈ 0,40 del alto (Luis, 22-12-2026 19:35, con antes y después; antes ≈ 1/3): zoom ×1,2 sobre los pies
  (`Framing.ts`, `BIG`), los pies siguen sobre los subtítulos y sobra menos suelo. La pantalla nunca quieta, pero la cámara no se mueve en todos los beats.
- **Variedad** (22-12-2026): primer plano de la reacción en el remate (`cam: face`, 1–3 por vídeo, nunca dos seguidos; ya vale en
  YouTube) y plano del objeto (`insert`) cuando la frase va de un objeto. No todo el vídeo en el mismo plano medio de frente.
- Escenarios completos (4 paredes, techo, exteriores en todas direcciones), detallados, nunca vacíos por los lados.

## 4. Imagen
- Acabado de dibujos animados (contorno de tinta, sombras planas), `clay_depth`, cuerpo nuevo, 3D en HD. La calidad de vídeo y audio no baja nunca.
- De noche las caras se tienen que leer: el motor pone una luz de cara (`Atmos.buildNightKey`, 22-12-2026). Si en la hoja de planos una
  cara queda en silueta, se arregla antes de lanzar.
- El titular no pisa letreros del sitio; nadie cortado por el borde del plano; nada flota ni atraviesa.
- **Los detalles se arreglan en el motor, no se dejan pasar** (Luis, 22-12-2026: «esos son los tipos de detalles que hay que solucionar»):
  nadie sentado en el aire (silla también para el segundo personaje), y con `take: eyes_pop` la cara no lleva otro par de ojos debajo.
  Si en la hoja de planos ves algo así (algo flota, se duplica, se corta o atraviesa), se corrige el motor antes de lanzar y se apunta.

## 5. Gente
- La gente de alrededor se ve con detalle (personajes distintos, no monigotes) y se comporta con normalidad según el sitio: cada uno
  a lo suyo, nada sincronizado, no todos mirando a cámara. Lo surrealista le pasa al protagonista; el mundo sigue normal.
- Reparto aprobado: Earl, Rocco, Gary, la familia de Earl y la familia mapache de Rocco, y las caricaturas 3D.

## 6. Guion
- Los guiones los escribe Claude. Sin datos reales nunca (`fact: none`). Sin límite de duración: lo que el guion necesite.
- **Antes de escribir, lee la sección 18** (25-12-2026): duración de 40–60 s, premisa que le pasa a todo el mundo, algo para comentar,
  algo para compartir, algo para seguir, y nunca la misma idea en los dos canales.
- Vídeos de ir fumado (zaza): ojos muy rojos y cara de bobo marcada. Sale solo de la frase y dura todo el vídeo, igual que ir borracho (§41): el `mood` se deja para lo que siente en cada plano.

- En la hoja de planos se busca SIEMPRE, sin que Luis lo pida: cabeza bajo el titular, rótulo sobre la cara o el cuerpo, alguien justo
  detrás de la cabeza, personaje metido en un mueble, sentado o tumbado donde no hay asiento o cama, gente sin cara, cartel tapado.
  Lo que aparezca se arregla en el motor con su control (lista en `cutaway/tests/test_review_22dec.py`).

## 7. Antes de lanzar
- **Nada sale a render hasta que esté todo construido y revisado** (Luis, 23-12-2026 14:27: «antes de mandar el render tienes que crear
  todas las acciones y todo lo posible para que el vídeo salga bien; tiene que ser el mejor vídeo posible, me da igual que tardes más»):
  cada acción, sitio, objeto y persona que pide el guion se construye antes; nada dado la vuelta (sillas, mesas, muebles mirando a donde
  toca), nada que no se lea claro, nadie atravesando nada. Se revisa con fotogramas seguidos de cada plano, no solo con la hoja.
- Hoja de planos frase a frase: «¿se ve lo que dice?». Cada versión nueva conserva todas las correcciones ya aprobadas.
- Un render por producción. Ningún render fuera de las producciones programadas sin que Luis lo pida.

## 8. Acciones y rótulos (23-12-2026, «haz las 20»)

- **Cada acción tiene su figura.** Elige la pose por lo que dice la frase: `panic` (manos a la cabeza), `scream` (manos en las mejillas),
  `recoil` (manos delante), `shrug`, `cross_arms`, `laugh` (manos a la barriga), `flex`, `stretch` (bostezo), `salute`, `look`, `sneak`,
  `dance`, `lie` (en el suelo, de lado a cámara). No pongas `cheer` a todo: media historia con los brazos en alto no cuenta nada.
- **La cara va con la acción.** Sin `mood` (o con `neutral`) la pose trae la suya (reír → alegre, gritar → asustado, besar → enamorado).
  Escribe `mood` solo cuando la cara deba ser otra.
- **El acompañante reacciona solo** a lo que hace el protagonista si no le pones `pose` (40 acciones). Pónsela solo si hace otra cosa.
- **Comer:** con `pose: eat` y su `prop`, mastica y la comida mengua.
- **Contacto:** con `hug`, `kiss`, `punch`, `give`, `grab` o `pull` y dos personajes, se acercan solos hasta tocarse durante el gesto.
- **Rótulos 2D:** todos van bajo el titular o junto a la cabeza; ninguno tapa el cuerpo ni los subtítulos. No hay que colocarlos a mano.
- **Primer plano del remate:** si el vídeo no lleva ningún `cam: face`, el último beat lo lleva solo cuando es un plano limpio del
  protagonista (sin gente, rótulos, objetos cayendo ni vehículo). Mejor ponlo tú donde cae la reacción.

- **Objetos en la mano (23-12-2026 noche):** el objeto no cambia de mano dentro de un gesto ni se vuelca; lo grande (pavo, jamón,
  bandeja) se lleva con las dos manos. Al comer o beber llega a la boca; de un recipiente (palomitas, patatas, galletas) sube el trozo.
  Quien come sin `prop` prueba lo que lleva el otro personaje (muslo del pavo, galleta del plato).
- **Coger algo:** `pose: grab` con `prop` es agacharse y recogerlo del suelo: el objeto está en el suelo a su lado desde el primer
  fotograma y sube con la mano. Úsalo cuando la frase diga que lo coge, lo encuentra o lo recoge. Lo grande (caja, pavo,
  regalo, almohada) lo recoge con las dos manos, y con alguien al lado se lo quita de las manos en vez de cogerlo del suelo. Lo que
  nadie recogería del suelo (comida, bebida, un micro, un trofeo) lo saca de detrás de la espalda, como en los dibujos (§27).
- **Plano corto del objeto:** `cam: "prop"` acerca la cámara a lo que lleva en la mano (se ven el objeto, la mano y el pecho). Además,
  en los cortes de relleno el motor lo hace solo cuando la frase nombra el objeto. Para objetos del decorado sigue siendo `insert`.
- **El objeto reacciona:** con `recoil`, `scream`, `panic`, `jump`, `fall` o `cover` lo que lleva da un bote y se ladea; corriendo, se bambolea.
- **Sentados a la mesa:** quien se sienta en una silla con mesa va sobre un cojín, para que la comida no le tape la cara. No hay que hacer nada.
- **Más detalles automáticos (24-12-2026):** dar algo (`give` con `prop` y un segundo personaje sin objeto) lo entrega de mano a mano;
  si los dos llevan bebida y él hace `cheer`, brindan; al caerse (`fall`, `lie`) se le cae lo que lleva; `phone` deja el móvil a la oreja;
  `write` sin objeto saca una libreta. Si el titular nombra a alguien de `crowd_cast` («Mom», «Dad»), una flecha lo señala.

## 9. Actuación de cuerpo entero (24-12-2026, automático)

- **No hay que pedir nada en el guion:** el personaje pasa el peso de un pie al otro, dobla las rodillas, se inclina con el brazo que gesticula y
  su `mood` se nota en el cuerpo (`render/src/Body.ts`). La cámara se acerca despacio. Los pies no se mueven del suelo.
- **Pon el `mood` bueno:** ahora cambia cómo se mueve (fumado flota, enfadado resopla, triste solloza, asustado tiembla), no solo la cara.
- **Objetos con cara:** toda pieza del kit con dos ojos (bola blanca + pupila negra) parpadea y mira alrededor sola (`FaceLife.ts`). Si es un
  personaje de la historia, dale además un gesto propio con `k.ups` (bote, ramas que saludan), como `tree_kid`: que no salga de estatua.
- **Andar hacia algo:** `pose: walk` con `path` hacia el fondo; aprieta el paso para llegar y la cámara se queda atrás.
- **Andar y correr con carácter:** el `mood` cambia la zancada (enfadado pisa fuerte, triste arrastra los pies, contento da botes, asustado corre con
  los brazos en alto, fumado flota). No pongas siempre `neutral`. Los pasos suenan justo cuando cada pie toca el suelo (`sfx.step_times`).
- **Correr hacia el público:** `pose: run` + `path` de lejos a cerca (`[[0.5, -8], [0.5, 1]]`): se le ve la cara desde el principio y llega grande.
- **Salida de carrera:** `pose: ready` (agachado, manos en el suelo, el trasero que sube) y en el beat siguiente `run`.
- **Perro y gato (`who: dog|cat`):** galopan y trotan de verdad; además `sit`, `plead` (pide con las patas), `wave`/`point`/`give` (da la pata),
  `cheer`/`jump` (botes), `eat`/`drink`, `lie` (tumbado) y susto con `mood: scared` (el perro se encoge, el gato arquea el lomo).
- **Lo que lleva en la mano se ve:** de pie y hablando lo sujeta delante, a la altura de la barriga; al `mic` y al `megaphone` les habla de verdad, el
  dedo de espuma va en alto y con lo que cuelga (bolsas, regadera, caña) el brazo sigue abajo.
- **Pantallas con vida:** las teles, pantallas gigantes, ordenadores, recreativas y tragaperras echan lo que toca en su sitio (partido, cohete, bolsa,
  concierto…) sin pedirlo. Para elegir otra cosa: `"show": "sport|space|chart|concert|slide|bingo|startup|dating|news|quiz|cartoon|game"`.
- **Sitios nuevos del kit:** el relleno automático se elige por las palabras de `desc`. Escribe lo que el sitio ES («doctor waiting room: chairs…») y mira
  una hoja antes de darlo por bueno; lo importante, a menos de ±2 m del centro (en vertical no se ve más).
- **Rótulos:** los de la franja (GPS, reseña, encuesta, gráfica, chat, periódico, mapa, «escribiendo…») están en `BandCards.tsx`, con letra de 34 px o más.
  Uno nuevo se hace ahí, dentro de 1080 × 270, nunca encogiendo uno grande.
- **Revisar en movimiento:** `node tools/clip.mjs <props.json> <salida.mp4> <desde> <hasta>` (sin subir de 180 fotogramas por trozo).
  Tras tocar poses: `tools/pose_pops.mjs`, `tools/stand_feet.mjs` y `tools/order_check.mjs` (este último debe dar 0).

## 10. Personajes, ropa y línea de dibujo (24-12-2026, automático)

- **Todos los vídeos de humor van a 30 imágenes por segundo**, también los de 45–60 s: medido a tamaño real, cuesta lo mismo que a 15.
- **Una sola línea de tinta**, casi negra de cerca y suave a lo lejos, y los bordes se suavizan al final, con la tinta ya puesta. Las piezas
  medio hundidas en otra (nariz, orejas, botones) no llevan cáscara que asome: si una pieza nueva deja un anillo alrededor, `line = 0`.
- **Pelo, gorros y barbas salen de `Hair.ts`/`Roles.ts`**, nunca de medias esferas ni conos sueltos: `combHair` (corto, de punta, moño, coleta,
  melena, calvo, afro), `mustache`, `beardGeo`, `bill` (visera), `policeCap`, `santaHat`.
- **La ropa va posada en el cuerpo** (`Wear.ts`: `openCoat`, `patch`, `strap`, `stick`): nada de cajas pegadas al pecho.
- **Se viste por papel, igual en los dos canales** (`Roles.ts`): policía con gorra de plato, corbata y placa; jefe con chaqueta y corbata; médico
  con bata y fonendo; cajero con delantal; Papá Noel con gorro, barba y traje ribeteado; asalto con casco, gafas y chaleco. En grupos
  (`crowd`) sale solo según el sitio: comisaría, oficina, laboratorio, tienda, coro, redada.
- **La gente de fondo** (`figure` de un sitio del kit) lleva cara dibujada, peinado y ropa distintos en cada uno. Se puede fijar: `style`
  (short, spiky, puff, bald, crop, long, bun, ponytail), `mood` (0 sonríe, 1 tranquilo, 2 boca abierta, 3 ceja levantada), `wear` (0 lisa,
  1 chaqueta, 2 sudadera, 3 corbata, 4 rayas, 5 polo).

## 11. Escenarios, vehículos y luz (24-12-2026, automático)

- **En vertical, a 13 m de la cámara solo se ven ±2,7 m** (±1,8 a la altura del personaje, ±4,2 a 18 m). Lo que da nombre al sitio (el
  molino del minigolf, el toro del rodeo, la mesa del rastrillo) va dentro de esa franja y separado del centro, que lo tapa él.
- **Coches** (`car`): `style` = sedan, compact, suv, pickup, van; sin decirlo, salen variados. También `taxi`, `animal_van`, `food_truck`,
  `tour_bus`, `tractor`, `excavator`, `camper`, `golf_cart`, `parade_float`. Nada de coches hechos con cajas.
- **Casa** (`house`): porche, tejas, ventanas con cortinas. Con suelo de nieve lleva sola nieve en el tejado, luces de colores y corona.
- **Piezas nuevas de calle y campo**: `pumpkins` (n), `lemonade_stand` (text), `yard_sale`, `golf_windmill`, `dog` (`act`: sit, play, sniff),
  `bull` (`buck`), `skate_ramp` (w, text), `scarecrow`, `ball_field`, `net` con `h` (2,3 = voleibol), `stained_glass`, `stage` con `drape`.
- **Los letreros se colocan solos**: el cartel del sitio, los de las fachadas, los neones y las señales buscan un hueco visible y no se
  pisan. En la pared, los tablones (`board`) van colgados, sin patas. Ningún cuadro asoma por detrás de un mueble.
- **Lanzar** (`pose: throw` con `prop` y el otro al lado): va recto, da en el blanco con estrella de golpe, rebota y se queda en el suelo; el
  otro se protege o cae cuando le da, no antes. El puñetazo con alguien al lado también lleva su estrella.
- **Lo que se lleva no tapa la cara**: si un gesto pone el bolso, la caja o el saco delante de la cara, ese brazo lo baja solo.
- **Una etiqueta sin placa** es `bg: "transparent"`: letras sueltas, sin contorno.
- **Luz**: junto a una lámpara los letreros y las caras no se queman, y las bombillas dejan un abanico en la pared. El resplandor va por
  encima de la tinta. No subir intensidades para «que se vea más»: ya se compensa solo.
- Un sitio nuevo se prueba con `node tools/check_sets.mjs --only toon_x` y `node tools/set_order.mjs toon_x` (tiene que salir igual lo monte
  la pestaña que lo monte).

## 12. Gestos a dos, paisaje, suelos y luz de interior (24-12-2026, automático)

- **Gestos entre dos** (`hug`, `kiss`, `punch`, `give`, `grab`, `pull`, `shove`, `high_five`, `handshake`, `whisper`, `pat`): van hacia el otro y lo
  tocan, a la distancia de cada uno (`CONTACT`) y sin taparse la cara. El otro responde solo. Si a su lado no hay nadie pero sí una pieza con cara
  (`mascot`: el pavo, el bizcocho), cuenta como compañero. Solo del todo, `hug` es abrazarse a sí mismo.
- **Los gestos suenan** cuando ocurren (`engine/foley.py`: palmada, golpe, beso, bocado, ronquido, cuerda, dientes…). No hace falta pedir ese sonido
  en `sfx`: saldría dos veces.
- **Paisaje**: detrás de cada exterior hay lomas con pinos y casitas, ciudad, mesetas o mar, elegido por las palabras de `desc`; de noche se encienden
  las ventanas. Escribe en `desc` dónde está el sitio («snowy town in Alaska», «desert highway»).
- **Nieve**: en un sitio nevado la llevan encima los coches, bancos, letreros, farolas, matas y árboles, sin pedirlo.
- **Suelo de interior**: tablas y baldosas nítidas; alfombra en salones, dormitorios y comedores (la misma en todos los sitios que comparten pared y
  suelo: es la misma habitación); con `"windows": true`, el sol que entra se dibuja en el suelo de día. No pongas manchas grandes: parecen sombras.
- **Luz de interior**: cada sala lleva la luz con la que se hizo. No se rebaja «por si se quema»: cada superficie ya tiene su tope.
- **Letreros tapados**: `node tools/sign_view.mjs --only toon_x` dice qué pieza tapa cada texto con la cámara de verdad. Pasarlo en cada sitio nuevo
  con cartel: el texto del que va el chiste tiene que salir entero.
- **Signos y estrella de golpe** (`!`, `?`, `#@!`, `♥`) se pintan al final, encima de la tinta (`overInk`), y con alguien al lado salen por fuera.
  Un dibujo plano con esquinas transparentes lleva `alphaTest`: si no, la tinta le pinta un recuadro.
- **Personajes dentro de un sitio**: quien duerme en el sofá, espera sentado o vigila se pone con la pieza `actor`
  (`["actor", x, z, ry, {"who": "santa", "pose": "sleep", "mood": "dead", "y": 0.6}]`): es el del reparto, con su cara y sus gestos. `y` = altura del asiento
  o la cama. Nada de personajes hechos con bolas y cajas.
- **Sombreros** (`"hat"`: cowboy, chef, party, helmet, grad, sunglasses, santa, crown): van a la medida de cada cabeza (`Hats.ts`).
- **Objetos de mano nuevos**: se dibujan en `HandProps.ts` (perfiles torneados y recortados), no con tres cajas; mirar la hoja antes de usarlos.
- **Todo lo que se cuelga de la pared** (`cuadro`, reloj, corona) lleva `userData.wallSign`: se quita entero cuando cae detrás del titular.

## 13. Cámara, carteles que se leen y gente que se ve (24-12-2026, automático)

- **La cámara mira a la altura de los ojos** (`EYE_PITCH`, 2,3°), no desde arriba. Baja sola (`ANGLE_LOW`) cuando él se crece —enfadado, `cheer`, `flex`,
  `salute`, `scream`, `cross_arms`— y sube (`ANGLE_HIGH`) cuando se hunde —triste, `plead`, `kneel`, `hide`, `facepalm`—. Es la altura de cada plano:
  dentro del plano no se mueve. No hace falta pedirlo.
- **Carteles**: el del sitio (`sign`), los neones y los pósters de la pared del fondo buscan solos el lado, la altura y el tamaño en los que se leen: debajo
  del titular, dentro del cuadro y fuera del sitio donde se pone él. `signX`/`signY` son solo el punto de partida. Para comprobarlo,
  `node tools/sign_view.mjs --leer --only toon_x`. Un nombre corto (hasta 12 letras) se lee mucho mejor que uno largo.
- **La gente que reacciona** (`crowd`) se coloca con la cámara del plano: dentro del cuadro y sin nadie delante. Con 3–6 se les ve a todos la cara.
- **Dormir**: `pose: "lie"` con un sofá o una cama cerca se tumba encima. Con `"fx": "zzz"`, cierra los ojos. Las estrellas salen solo tras un golpe.
- **Corazones, notas, billetes y zetas** (`fx`) suben a los lados: ni tapan la cara ni llegan al titular.
- **El sombrero** puede asomar por detrás del titular; no baja la imagen.
- **El plano enseña lo que nombra el titular** (`Named.ts`): si el sitio lleva esa pieza y en el plano que tocaba no se ve, la cámara se coloca donde
  se la ve con él delante (un paso más a un lado). Por eso la pieza tiene que llamarse como lo que se dice («the mailbox» → `mailbox`) y no ir pegada
  detrás de él. `node tools/named_view.mjs <episodio.json>` lista las frases que nombran algo del sitio y no se ve.
- **Tocar a quien está en el sitio**: en `hug`, `kiss`, `shake`, `pat`, `shove`, `pull`… sin nadie más en el beat, si el sitio lleva a alguien (`actor`,
  `santa_couch`, un objeto con cara) se lo hace a él: el plano empieza con el protagonista ya a su lado. `shake` es sacudirle por los hombros.
- **Ponerse el sombrero**: si la frase dice «put on the hat», «try on», «crown you»… y la mascota lleva `hat`, se lo pone con las dos manos delante de la cámara
  y luego hace el gesto del beat. En los beats siguientes, el mismo `hat` y ya está puesto.
- **La boca de un gesto manda** sobre la del narrador cuando el gesto es la boca: gritando, riéndose o bostezando no se cierra a media palabra (los demás gestos, §22).
- **Cartel de tienda en dos renglones**: si el nombre es largo, el del kit lo parte solo («THE PRIZE / TEAM») cuando así se lee más grande.
- **Nada le sale de la cabeza** (24-12-2026, `polesOf`): la farola, el mástil o el poste que en ese plano queda justo detrás de su cabeza no sale en ese plano.
- **Los animales, con su cabeza** (24-12-2026, `headsIn`): al que el borde del cuadro le corta la cabeza se le da la vuelta para que asome y mire; si ahí no cabe, no sale.
- **Polvo** (24-12-2026, `Particles.ts`): nubecillas de dibujo en los pies con `panic`, `recoil` o sacudida, y al dar con la espalda en el suelo; nunca bolas transparentes por la sala.
- **Si Chrome pierde el 3D a mitad** (falta de memoria), ese fotograma se repite solo en una pestaña nueva (`GlGuard.ts`): antes salían dos fotogramas en blanco y el resto sin suelo.

## 14. Que parezca una serie de dibujos animados (24-12-2026, Luis)

- **Acabado de serie `cel_look` = NORMA en los dos canales** (`Cel.ts`): cada color con dos tonos (el suyo y su sombra, con el corte limpio) y una
  sola línea: gorda y negra en el contorno del personaje, más fina entre sus colores, y fina y del color de la pieza en el fondo. Nada de
  brillos, degradados ni bordes con reflejo.
- **La cara, siempre iluminada**: los personajes llevan su propia luz de estudio, que va con la cámara y sale del lado del sol; las sombras de los
  muebles y techos no les caen encima, solo las suyas (visera, barbilla, brazos y lo que llevan en la mano). De noche se tiñen, no se apagan.
- **Manos con dedos y brazos de una pieza** (`Limbs.ts`): tres dedos y pulgar que cambian con el gesto (señalar, puño, pulgar, contar, agarrar,
  abierta, palma arriba para llevar un plato), y brazos y piernas que se doblan como una manguera, sin juntas. También la gente de fondo.
- **Gags de dibujos dibujados** (`CelFx.ts`, `Cartoon.ts`): calambrazo con el esqueleto, alma que se va con halo y cola, bloque de hielo, cara
  tiznada, vapor por las orejas, humo y polvo en nubes con borde.
- **Lo menudo no lleva línea** (hierba, florecillas, copos): `softMaterial`. Con línea, un prado se llena de garabatos.
- **Los signos de la cara (`#@!`, `?`, `!`) salen del lado contrario a la mano que levanta**, y las marcas pintadas (vena de enfado) donde se ven,
  no debajo de la gorra.
- **La cola y las orejas del mapache actúan** (`Critter.ts`): cola gorda de penacho que se eriza con el susto, cae con la pena y barre el aire con
  la alegría; orejas arriba si está alerta y caídas si está triste. Dentro de algo (cubo, chimenea, coche, bola de ropa) la cola no se ve.
- **Dos cabezas nunca se meten una en otra** (`Heads.ts`): en un abrazo, un secreto o un beso, cada uno ladea el cuerpo y el cuello hacia su lado
  hasta quedar mejilla con mejilla. En un grupo, las caras tampoco se tapan entre sí.
- **Brazos cruzados de verdad** (`Gestures.crossArms`): un antebrazo sobre el otro, con una mano a la vista y la otra escondida.
- **Barbas y pelos de una pieza, con mechones y dientes** (`Hair.ts`), no hechos de bolas; los gorros, vehículos, explosiones y polvo llevan la
  misma línea gorda que el reparto.
- **El que lleva uniforme lo lleva entero**: el mapache policía, jefe, médico o Papá Noel va con pantalón y mangas del traje.
- **Fondos pintados, no de ordenador** (`Paint.ts`): lo que no se mueve (suelo, paredes, techo y lo lejano) lleva manchas suaves de pincel ancho, más
  flojas en los colores claros. En interiores de día, la luz de la ventana cae en dos franjas en diagonal sobre la pared del fondo. Nada de rayas
  finas ni suciedad, y nunca encima de los personajes ni de lo que se coge con la mano.
- **Cada suelo es el de su sitio**: una habitación con ventanas lleva parqué, baldosa o moqueta, nunca acera; un muelle, una cubierta o un paseo
  marítimo, tablones (`deckFloor`); un parque, un patio, una plaza o un mercado, camino (`"path"`), sin alcantarilla ni rayas de calle. La
  hierba que sale en el asfalto es verde.
- **Zapatos, orejas y pelo con dibujo** (`Shoes.ts`, `HeadBits.ts`, `Hair.ts`): punta redonda y suela de la misma silueta; patas de mapache con
  tres dedos; oreja con su «C»; coleta que se balancea; melena con onda y mechones. Los parches y logos van cosidos a la curva, no flotando.
- **Humo, polvo y fuego, en nubes de dibujo** (`puff()` en `FxShapes.ts`): nunca bolas sueltas. El fuego de un aliento sale de la boca (`BEAT.mouth`).
- **La línea no sale entre dos piezas pegadas del mismo color** (sin recuadros alrededor de los rótulos) y engorda y adelgaza poco a poco, sin dientes.
- **La gente del sitio es de la misma serie** (`FigureCast.ts`): los figurantes de un bar, un parque o una acera llevan la cabeza grande, la cara, las manos y
  los gestos del reparto. Charlan con quien tienen al lado, beben, leen, graban con el móvil o pasan andando, y miran al protagonista cuando hace algo
  gordo. Se mueven los 7 más cercanos; los demás posan quietos. El público de gradas, conciertos y colas (`Audience.ts`) tiene cuerpo, cara y peinado.
- **Las acciones narradas las hacen personas del reparto** (`StageCast.ts`): cada papel con su ropa (cura, jueza o juez, novia, bombera, médica…), lo que
  lleva bien cogido y lo que hace en cada paso. Ningún figurante repetido en la misma acción.
- **El plano de detalle enseña lo que dice** (`Stage3D.detailCam`): de la cintura para arriba, de frente, con la cabeza entera por debajo del titular y el
  objeto a la altura de la cara. Nadie más se cruza ni se cuelan los signos (sudor, `!`) del protagonista.
- **Lo grande se coge con las dos manos** (`Hold2.ts`): regalo, pavo, tarta, bandeja, trofeo, bebé o volante, centrados delante de la barriga, con cada
  mano en su lado. En un vehículo, las manos van al manillar, al volante o al borde (`Rides.ts`), nunca abiertas en el aire.
- **Si se dice que hay gente, se ve** (`Crowd3D.ts`; control `tools/crowd_seen.mjs`): el grupo llena el cuadro por detrás de él, en filas, también en los
  interiores; quien no cabe no se pone. Cada sitio tiene su gente, la misma mientras dure la escena y nunca dos gemelos juntos. Si «todos lloran», lloran.
- **Quien se sienta, se sienta**: los muslos en el asiento, la silla a su medida si el sitio no tiene, el portátil encima de la mesa y el cartel en las manos.
- **Lo que hay que leer en un plano de detalle va entre el titular y el subtítulo** (`Framing.liftTexts`): la imagen sube lo que deje el titular, y la placa que
  aun así quede debajo del subtítulo se apaga. Nunca dos textos uno encima de otro. La cara de la pieza no se mete debajo del titular.
- **El alma flota a su lado**, entera y con la cara a la vista, no detrás del titular; el plano se abre para que quepa.
- **Las caricaturas (turista, tejano, Karen…) son gente del reparto** (`CaricatureCast.ts`), un poco más grandes y reconocibles por la ropa.
- **En primera persona se ven sus brazos**: abiertos si hay susto, el dedo si señala, los puños si corre, y lo que lleva cerca de la cámara.
- **La ropa va a la medida del cuerpo** (`Outfits.ts`): camiseta de equipo con mangas, número delante y detrás; capa desde los hombros, con sus broches.
- **Manos que se leen**: palmas juntas al rogar y al aplaudir, pulgar de lado, mano de visera al mirar lejos; en un abrazo, cada brazo rodea al otro.
- **Fuegos artificiales, chorros y salpicaduras, dibujados** (`CelFx.ts`): estrellas con borde y corona de agua, no puntos sueltos.
- **Pieza nueva**: cerrada del todo (un agujero de 1 mm sale como un punto de tinta), sin caras pegadas a menos de 5 mm de otra, y dos prendas
  del mismo color, con un tono de diferencia para que haya línea entre ellas. Se mira con `check_sets.mjs`, que ya prueba este acabado.

## 15. Planos que entran a tiempo, sitios que suenan y gestos nuevos (25-12-2026, automático salvo lo que se dice)

- **El plano entra al empezar su frase** (`timeline.lead_on`): antes entraba en la palabra `on` y 40 planos de 12 vídeos salían entre 0,5 y 1,7 s
  tarde («you drink the fire truck» se oía viendo todavía la pecera). El titular sigue saltando en su palabra. Si un plano tiene que caer justo en
  la palabra (el golpe del remate), `"hit": true` en ese beat. Ningún plano de menos de 0,95 s.
- **Las piezas del sitio suenan cuando se mueven** (`engine/piece_sounds.py`): la casa que se cae, el gato que tira la tele, la reja, la cafetería que
  resbala, la cinta de maletas, el camión de bomberos… y la gente (`crowd`: vítores, risas, gritos, llantos, «¡oh!»). Lo que solo suena al
  llegar (reja, ventana, tapa) no se repite en el plano siguiente. Uno suelto se pide en el beat: `"snd": [["horn", 0.4, 0.3]]` (nombre,
  segundo desde que entra el plano, volumen ≤ 0,8 y, en los que duran, hasta cuándo); la lista está en `HIT` y `LOOP`. `"mute_set": true` lo calla.
- **Pieza nueva que se mueve = su sonido** en `cues()`, con el mismo tiempo que su dibujo (los dos en segundos desde que entra el plano, `BEAT.bt`).
- **Gestos nuevos**: `inspect` (mira de cerca lo que lleva o tiene al lado), `work` (monta o arregla algo de rodillas), `hammer` (martillea; golpes a 2,1
  por segundo), `finger_pull` (abre con un dedo), `sprinkle` (echa sal). `"holds": true` en la mascota = la mano derecha no suelta la puerta que
  sujeta, haga lo que haga la otra. `take: "fire_ears"` = llamas por las orejas. Gorras `mail`, `army` y `army2`; `crowd: "cry"` = todos llorando.
- **`near` y `nz`**: una pieza con `near` va a esos metros del protagonista en horizontal, y con `nz` a esos metros en profundidad. Vale para lo que
  él toca (la puerta, el regalo, la mesa).
- **Un efecto fuerte ya no baja los demás**: la pista de efectos tiene un tope suave (`sfx.limit`) y lo que suena seguido bajo la voz, un techo de
  volumen medio (`piece_sounds.bed_gain`).
- **La mano que va a la cara se recoloca** cuando la cabeza se gira hacia la cámara (`regrip` en `Body.ts`): con dos personajes en plano el brazo del
  `facepalm` cruzaba por delante del otro.
- **Música de dibujos** (`"music": "comedy"` + `"tune"`; `comedy_music.py`, `cutaway/music_lib/`): dieciocho piezas originales nuestras. Para todo el vídeo: patitas, porche, desfile,
  ascensor, tango, carrera, puntillas, golpe. Con tema, si la historia entera va de eso: humo, nana, disco, bolero, duelo, susto, navidad, heroe, playa, espacio (y salen solas en la escena que las pide, §21). Es la música normal de los vídeos de humor desde el 25-12; la de misterio o persecución solo si la
  historia va de eso. Cada canal, pieza distinta en vídeos seguidos.
- **Un plano sin cerrarse**: `"nudge": false` en el beat cuando lo que cuenta la frase está a un lado (el gato que tira el vaso, el tornillo que cae). Sin
  él, el motor mete un corte de cerca a mitad de los planos largos y un primer plano en el remate, y saca del cuadro justo lo que se narra. `"vista"`
  mayor que 1 abre el plano, menor que 1 lo cierra.
- **La cosa y su caída, dentro del cuadro**: al elegir `x` y `near`, contar también hasta dónde llega lo que se cae, se abre o sale andando.
- **Tripa que se hincha**: `"belly": 1.4`, `[0, 1.6]` o `[0, 1.6, 0.8]` (de, a, segundos) en la mascota. **Cuenta en grande**: `"count": [1, 10]` en el beat.
- **Grupo con la cara de la historia**: `"crowd": "sit_around:8:happy"` (acto, cuántos, cara).
- **Ropa y objetos nuevos**: pajarita (`outfit: bowtie`), `ride: clothes_belt` (hecho una bola de ropa en la cinta de maletas), `prop: wallet`,
  `"call_take": true` en el beat, junto a `call` (la coge). **Piezas nuevas**: `split_room` (llamada de teléfono con los dos sitios a la vez), `granny_sea` (cientos de abuelas), `closet_rail`, buzón
  abierto (`mailbox` con `open`), nevera a la que se le cae la puerta (`open_fridge` con `fall`), puerta que se cae entre los escombros
  (`rubble_house` con `door`), tornillos que caen a su hora (`screw_row` con `t0`), cubo que cambia de cartel (`order_can` con `text`), rótulo que aparece
  (`home_window` con `signT`). Gata: `yawn` (bostezo) y `stare`.
- **Más piezas que pasan de un estado a otro**, en segundos desde que entra el plano: taco al que le dan el mordisco (`lava_plate` con `bite`), bici que se desarma
  (`kid_bike` con `apart` y `at`), camión de bomberos que pasa con la sirena (`fire_truck` con `hose: false` y `v`, metros por segundo). Una pieza `actor`
  puede irse andando: `gox` (m/s hacia un lado) o `go` (hacia el fondo), con `heading` para saber hacia dónde mira.
- **«She puts you in her car» = dentro del coche**: `ride: "clothes_car"` (la bola de ropa embutida en un descapotable; quien conduce, pieza `actor` con `near: 1.07`,
  `nz: 0.25`, `y: 0.3`). **«Two big guys» = grandes**: `actor` con `s` mayor que 1,24 (hasta 1,45). La novia mapache también lleva el vestido con `hat: veil`.
- **Un salto de años**: `"calendar": ["2020", "2022", "2024"]` con él solo a un lado (`x` 0,3): la hoja sale a la derecha y a dos personajes les tapa la cabeza.
- **Taparse los oídos**: `pose: "ears"` (palmas en las orejas y ojos apretados, > <) cuando algo hace mucho ruido.
- **Tele sin señal** (`tv` con `bad: true`): nieve y «NO SIGNAL» hasta que él pulsa (`fix: 0.5`, segundos). **Quien lleva `hat: veil` va de novia**: vestido
  blanco hasta los pies. Todas las piezas que él toca o mira llevan `near`.
- **Lo que se nombra va en cuadro siempre**: «grandma's TV» con la tele tapada por él, «somebody waves» en primer plano de su cara… Con dos personajes y un
  objeto, el segundo va como pieza `actor` con `near` (así nadie recoloca el plano): él en medio, el otro a un lado y el objeto al otro.
- **Lejos es lejos**: si el chiste es que alguien está demasiado lejos, se le ve diminuto (24 m) y se va acercando de plano en plano; misma cámara y casi el mismo sitio.
- **Lo que ya pasó no vuelve a pasar**: en los planos que siguen a un derrumbe, los escombros van con `"dust": false`; si algo se compra, se rompe o aparece en una
  frase, el plano de antes lleva el sitio sin ello.
- **Sonidos juzgados de oído** (`oido.yml` → `python -m cutaway.engine.oido`): Gemini escucha cada sonido sin saber qué es y dice qué oye y cómo de real suena; lo
  que saca menos de 6 se cambia por una grabación (`cutaway/sfx_lib/`, solo CC0 o Lumina; la procedencia va en `NOTICE.md`).
- **Solo publicar**: si el render salió bien y falló Buffer, `auto-produce.yml` con `solo_publicar: true` programa ese mismo vídeo sin volver a renderizar.

## 16. Actuación con variedad (25-12-2026, automático)

- **De pie nadie espera con los dos brazos colgando iguales** (`Attitudes.ts`): cada ánimo tiene su manera de estar (caderas, bolsillos, a la espalda, en el
  cinturón, brazos cruzados, puños apretados, retorciéndose o frotándose las manos, rascándose la cabeza…), con el peso en una pierna y el cuerpo de medio lado.
  Al hablar, una mano sale a gesticular y vuelve a su sitio; cada tres segundos cambia de postura. El mapache usa el bolsillo de la sudadera.
- **El mismo gesto no se dibuja dos veces igual en un vídeo**: señalar, celebrar, asustarse, encogerse de hombros, pánico, suplicar, facepalm, saludar, sacar
  músculo, pensar, reír y bailar tienen de 2 a 4 versiones (`VARIANTS`), que se van turnando solas. Cada vídeo empieza por una distinta. Con algo en la mano sale
  la de siempre. No hay que pedir nada en el guion: `pose: "cheer"` vale para todas.
- **La mano libre de los gestos de una mano** (señalar, saludar, teléfono, beber…) no cuelga siempre: a veces en la cadera, a veces doblada.
- **Versión nueva de un gesto**: se nota de verdad la diferencia, la mano no salta más de 0,3 m en un fotograma y no se mete en la cabeza. Lo mira
  `tools/acting.mjs` (y `tests/test_actitudes.py`). Si el gesto suena, `foley.VARIANTS` tiene que tener el mismo número de versiones.
- **Rótulos y efectos en 2D con la línea de la serie** (`Overlays2D.tsx`): pantalla rota con grietas gordas y esquirlas, rayas de velocidad en cuña y borde de tinta en
  todas las tarjetas (chat, GPS, gráfica, logro, mensajes, llamada, recibo).
- **Un letrero del sitio nunca se lee detrás del titular ni de una tarjeta**: se apaga entero, no a medias. Con titular de una línea solo cuenta lo que esa línea tapa.
- **Las marcas del suelo son las del sitio** (`Dressing.floorMarks`): pasillo amarillo en almacenes y garajes, cenefa en terminales, puntos en la bolera, círculo
  central en una cancha y losetas de goma en un gimnasio.
- **Quien se pone el casco de astronauta lleva el traje entero** (`Suits.ts`): blanco, guantes, botas, mochila y panel, sea quien sea del reparto. No hace falta `outfit`.
- **Escribir es escribir** (`Hold2.writeOn`): la libreta en una mano, vuelta hacia el público, y el boli en la otra, renglón a renglón.
- **Las mascotas también son cabezonas**: perro y gato con la cabeza a escala de la serie; el cuerpo, a su tamaño real.
- **Cada corte cambia de tamaño** (`Framing.closeOn`): el corte de relleno de un plano largo va a medio cuerpo; con dos en plano, a la cara del que reacciona (o a los dos
  de cerca si se están tocando), y el segundo plano seguido en un mismo sitio se acerca. Solo cuando el plano es de ellos: con un grupo, algo del sitio nombrado en la
  frase, una pieza `near`, un vehículo, un efecto o un rótulo, el encuadre es el de siempre. `"nudge": false` lo quita.
- **Quien se pone gorro de cocinero, gorra de capitán o casco del ejército lleva la chaqueta de su oficio** (`Suits.TOPS`), él y cualquiera del reparto. Un gorro que
  sustituye a la gorra del personaje la tapa entera: nunca dos gorros a la vez.

## 17. Paredes, ventanas y cosas de cada sitio (25-12-2026, automático)

- **Ninguna pared lisa detrás de él** (`WallLife.ts`): cada interior cuelga lo suyo según lo que es (diplomas y calendario en una oficina, dardos y pescado disecado en
  un bar, platos y reloj en una cocina, banderín y balda en un dormitorio, extintor en una tienda, retratos de familia en casa…), a la altura que se ve entre el titular
  y su cabeza y sin repetir la misma pieza en el mismo vídeo si hay otra. Lo que caiga detrás del titular se quita solo.
- **Cuadros dibujados a tinta** (`WallArt.ts`): lago, vaca, barco, bodegón, la salchicha rey, el gato con monóculo, retratos. Nunca un rectángulo de colores.
- **Las ventanas se ven**: a 1,28 m del centro y con el alféizar por encima de los muebles bajos, con cortina en las casas. Si el sitio es de noche (`night`, `3 a.m.`),
  por la ventana es de noche: luna, estrellas y casas con luz; en Navidad, nevado.
- **Cada tienda vende lo suyo**: la vitrina lleva tartas solo donde se come (esmaltes en la manicura, móviles en la tienda de móviles, cómics, joyas o empeños en las
  demás), y el estante lleva refrescos solo donde los hay (cajas en farmacias, jugueterías, juegos y segunda mano). Los carteles y el relleno del fondo, igual.
- **Dentro, cosas de dentro**: la pieza `lamp` es una farola en la calle y una lámpara de pie en una habitación.
- **Un cartel se quita entero o se queda entero**: con su cable, su enchufe y su brillo.
- **El corte de relleno va a lo que está pasando a su lado** (`userData.star`, `Named.starFor`): si la frase va del gato, la báscula o el vaso que cae, el segundo plano es
  de eso, con sitio para lo que se cae; si va de lo que él tiene en las manos, de cintura para arriba. Pieza nueva con gag propio = su zona `star`.
- **Si la frase nombra a los que tiene a los lados** («three grandmas»), el plano se queda abierto: no se cierra sobre él. Y en un primer plano la cara va centrada aunque
  el gesto le incline (empujar, tirar).
- **Cada frase con su sitio**: si hay un sitio hecho para lo que pasa en ese plano (la casa que se cae, el sol que sale, la puerta que se cierra), se usa ese y no el de antes
  repetido. `python3 -m cutaway.engine.catalogo <palabra>` los busca. Lo que se nombra y está a un lado, con `"nudge": false`; si es grande, con `"vista": 1.3`.
- **Dos piezas pegadas no comparten plano**: si dos caras quedan justo en el mismo sitio (el cuerpo del sofá y su brazo), la tinta sale a puntos. Una, 2–4 cm por dentro.

## 18. Lo que hace que un vídeo salte: se ve entero, se comenta, se comparte y se sigue (Luis, 25-12-2026: «impleméntalos»)

Análisis del 25-12-2026 con los ~80 vídeos de Earl por red (Buffer) y YouTube de los dos canales. Vale para los DOS canales, YouTube y pruebas.
Las recreaciones de virales (`viral_ref`) siguen a su ficha en duración y ritmo; el resto de esta sección también les vale.

**Los datos (para que no se discuta de memoria):**
- En ~80 vídeos por red: 4 compartidos y 5 comentarios en total. YouTube: 1 suscriptor por cada 2.300 visitas. Instagram: 0 seguidores nuevos.
- Instagram va a dos velocidades: ~150 visitas o 1.300–1.600. Con menos de 14 s vistos de media, ninguno pasó de 700; con más de 19 s, casi todos saltan.
- Los de 16–18 s se quedaron TODOS en 140–240 visitas en Instagram. Los que saltaron duran 34–61 s. En YouTube, los tres primeros que
  rompieron el techo de ~1.000 (23 y 24-12) duran 30, 51 y 61 s.
- Los que saltan parten de algo que le ha pasado a todo el mundo («told my mom I'm 5 minutes away», «can't cancel the gym», «lost my truck
  at the tailgate»). Los de absurdo puro desde la primera frase («married a nacho», «ate a glowing mushroom») no saltaron ni una vez en Instagram.
- La pregunta en la descripción («👇 What would YOU do?») no ha dado un solo comentario.

**18.1 Duración: 40–60 s con historia que escala.** Objetivo 100–160 palabras, o menos palabras con huecos donde solo se ve la acción.
Nada de vídeos de 16–20 s (menos de ~85 palabras) salvo recreación de un viral mudo. Cada frase sigue teniendo que hacer avanzar el lío:
más largo es más giros, no más relleno. `validate.advice` avisa por debajo de 85 palabras.

**18.2 Premisa reconocible primero, locura después.** La primera frase es una situación que el espectador ha vivido tal cual (decirle a tu
madre que ya llegas, intentar darte de baja del gimnasio, no encontrar el coche, el «reply all», la tarjeta que no pasa). El absurdo es la
CONSECUENCIA y crece giro a giro. Prueba antes de escribir: «¿alguien le mandaría esto a un amigo diciendo "tú"?». Si no, otra premisa.

**18.3 Arranque.** Lo de la sección 2 sigue mandando (fotograma 0 con la situación entera). Además: la frase gancho está escrita en el
titular desde el fotograma 0 y se entiende sin sonido.

**18.4 Un motivo para COMENTAR dentro del vídeo, no en la descripción.** Cada vídeo lleva al menos uno:
- detalle escondido (`"easter_egg": "<pieza>"` y, si el plan lo permite, `ending: spot_it`),
- un final discutible: él toma una decisión que media audiencia defendería y media no, y el vídeo no dice quién tiene razón,
- un «fallo» a propósito que la gente corrige (una cuenta mal hecha a la vista, un cartel con el nombre mal).
No vale la pregunta final de dos opciones (Luis dijo que no el 12-12-2026).

**18.5 Un motivo para COMPARTIR.** Al menos 1 de cada 3 vídeos va de un TIPO de persona que todos conocemos («that one friend who…»,
«your mom when…», «every dad at 3 AM») con las caricaturas y el reparto aprobados (Karen, gym bro, Florida Man, la familia). El titular o la
primera frase nombra el tipo: es lo que hace que se le mande a alguien.

**18.6 Un motivo para SEGUIR.** Los vídeos sueltos no dan razón para suscribirse:
- Lo que salte (≥ ×1,5 de la mediana en cualquier red) tiene segunda parte esa misma semana, con «Part 2» en el título.
- Personajes fijos con su coletilla (`cast: recurring`, `humor.catchphrases`) al menos en 1 de cada 3.
- El mismo cierre de Earl / de Rocco al final de cada vídeo (pendiente: Luis elige la frase; hasta entonces no se inventa una).

**18.7 Títulos y descripciones.** Como mucho 1 de cada 3 títulos seguidos empieza por «POV:» (todos iguales parecen plantilla y YouTube
no monetiza el contenido de plantilla). Etiquetas: solo las de `hashtag_sets`; ninguna del canal antiguo de desastres.

**18.8 Los dos canales nunca comparten premisa.** Antes de escribir para un canal se miran los títulos de los últimos 14 días del OTRO
(`episodes/_produced.json` de cada repo): ni la misma situación (botones del ascensor, perrito de gasolinera, lavado de coches, zaza) ni el
mismo molde de título. Rocco tendrá formato propio (pendiente de que Luis lo elija); mientras tanto, Rocco = líos de animal en mundo de
personas (lo que solo le puede pasar a un mapache), Earl = sátira de la vida diaria en EE. UU.

**Cómo se mide:** una norma cada vez no se puede (se aplican juntas porque Luis lo pidió así), así que se compara la semana del 26-12 con
la del 18 al 24-12 en: segundos vistos y visitas por vídeo (Instagram), % que pasa de 3 s (TikTok), visitas a 48 h (YouTube), comentarios,
compartidos y seguidores por vídeo.

## 19. Cielo, tiempo, suelos, transiciones y gestos de serie (25-12-2026, Luis: «cómo se ven los objetos, los fondos, los suelos, el cielo, las nubes, el sol, la luna, todo eso»)

- **El cielo es dibujo** (`Sky.ts`): cada exterior lleva su cielo pintado según la hora (`time_of_day: sunset | night`) y el tiempo (`weather: rain | snow | storm | wind`): sol con
  aros y rayos, sol bajo y grande al atardecer, luna con cráteres y halo, estrellas, nubes de dibujo de seis siluetas, techo de nubes con lluvia o nieve y rayos en zigzag. No
  se dibuja en `NO_ASTRO` (sitios que ya traen su luna o su Tierra). Un exterior nuevo no pone nubes, sol ni luna a mano.
- **La hora es la que dice la frase** (`engine/daylight.py`, solo): «It's 3 AM», «every night», «the lights go out», «THURSDAY 3:12 AM» en la tarjeta o «6:30 PM» ponen `time_of_day` sin escribirlo, y se mantiene
  mientras siga ese momento; «the next morning», «later», «now» o un sitio nuevo lo quitan. Lo escrito a mano manda (`"time_of_day": "day"` fuerza el día); `"auto_hour": false` lo apaga.
- **La casa de noche es azul, con su charco de luz** (`Paint.nightRoom`): penumbra azul, luz cálida a escalones alrededor de quien habla y otra en cada cosa que alumbra (`userData.luz`: lámparas, chimenea, árbol,
  velas; fría en la tele y la nevera abierta), y por las ventanas la calle de noche con su luna (`WallLife.streetView`; al atardecer, el sol entre los tejados). Lo que da luz (pantallas, tulipas, neones) no se
  oscurece. `"lights": "off"` en una sala = a oscuras, con la luna dibujando la ventana en el suelo; sale solo si la frase dice que duermen, que se apaga la luz o que va de puntillas. Una casa que su
  `desc` ya describe de noche («dark kitchen at 3 AM») se ve así sin pedirlo. Nunca bajar todas las luces a la vez: queda marrón barro.
- **Una casa tiene techo de casa** (`ClayInterior.homeCeiling`): liso, con moldura y plafón; las placas con fluorescentes, solo en oficinas, colegios, tiendas y hospitales. Y tiene ventanas aunque el sitio no las
- **El móvil de cerca, vivo** (`engine/phone.py`, `PhoneHand.ts`): beat `"phone": {"screen": "chat", "text": "MOM", "msgs": ["WHERE ARE YOU", ">5 MIN AWAY"]}` en CUALQUIER sitio 3D: corta a su mano con el móvil. `chat` (1–3 mensajes de ≤ 26 letras que llegan uno a uno; los suyos con «>» delante, y los teclea), `call` (`text`: quién llama; vibra y suena), `text` (`text`: una o dos palabras grandes; `bg`, el color: «LOW BALANCE», «SOLD»), `dead` (la batería se muere a la vista) y `flash` (enciende la linterna). El plano dura como mucho lo de siempre (2,2 s) y luego corta a su reacción: 1–2 mensajes, o 3 si el beat pasa de 2 s. Cada contacto tiene su foto (`Avatar.ts`: la familia y el reparto, con su pelo y su ropa; en ORYNAX, mapaches; el banco, el 911 y el número oculto, su símbolo), también en los rótulos `call`, `typing` y `texts`. Sin `stage`, `pov` ni otro `insert` en ese beat. Para «your mom texts you», «he checks his bank account», «your phone dies»: mejor esto que el rótulo plano (`texts`, `call`). La pieza `phone_hand` (con `insert`) sigue valiendo, quieta.
  pida (`KitSets.homeWindows`; `"windows": false` las quita; los sitios a medida con `dress: false` se quedan como están).
- **A oscuras, la pantalla del móvil le ilumina la cara** desde abajo (`Cel.screenGlow`, con `prop: "smartphone"`).
- **La calle de noche está encendida**: cada farola con su cono de luz y su charco en el suelo (`userData.farola`, `Atmos.lampCone`), los escaparates con lo suyo iluminado y su luz en la acera
  (`Pieces2.shopLight`, `nightLit: "own"`), las casas con las ventanas encendidas. Una calle que su `desc` describe de noche lleva también la luz de la noche, no la del mediodía.
- **El tiempo también lo dice la frase** (`daylight.weather_of`): «it starts snowing», «in the pouring rain», «a thunderstorm hits». Dentro de una sala con ventanas (`windows: true`) `weather: rain | snow |
  storm` se ve caer al otro lado del cristal, con la sala más fría y el relámpago entrando; sin ventanas, no.
- **Un salto de tiempo se ve en el cielo**: con `timecard` en la calle, el sol cruza en arco, las nubes corren y las sombras barren el suelo mientras giran las agujas; la tarjeta lleva el color de la hora que dice.
- **El tiempo moja y nieva de verdad**: con lluvia, charcos con ondas y salpicones (`Wet.ts`; nunca en arena ni nieve); con `weather: snow` el sitio ENTERO se monta nevado
  (tejados, coches, bancos y pinos con su manto: `Snow.ts`, `FxShapes.firSnow`). Copos, gotas y hojas cercanos a la cámara, pequeños.
- **El mar es mar** (`Water.ts`): olas, espuma en la orilla, el camino de luz del sol o de la luna y el color de la hora. Charcas y piscinas, igual.
- **Los fondos lejanos se pintan por orden** (`ClaySky.Land`): colinas, ciudad, desierto y mar se dibujan de atrás hacia delante sin mirar la profundidad entre sus piezas, y luego
  apuntan lo lejos que están. Nunca piezas pegadas a milímetros a 150 m: pelean y salen garabatos que bailan. El desierto son cerros sueltos de roca roja con cielo entre ellos.
- **El suelo tiene lo que crece en él**: hierba en matas que se abren en abanico (`FxShapes.grassTuft`), flores de pie y de cara a la cámara, hojas con forma de hoja, piedras
  talladas (`rockGeo`). En primer término, matas bajas por debajo de sus zapatos. Nada de flores dibujadas planas en el suelo. Los céspedes, sin verde de neón (`Ground.softGreen`).
- **Muebles y piezas de dibujo**: ninguna caja lisa que haga de mueble; una pieza nueva sale en la galería (sola, de cerca) antes de usarse.
- **Nadie del fondo sin cabeza**: una persona a la que el encuadre corta la cabeza no sale en ese plano (`faceless`). Los figurantes también usan las manos (abiertas al saludar, puño
  al celebrar).
- **Planos que cambian de tamaño en el mismo sitio** (`Kin.ts`): dos planos seguidos en el mismo sitio, aunque sea otro momento (`toon_x`, `toon_x_wrap`), no se encuadran igual; y si la
  frase habla de la cara o de lo que lleva en la cabeza, el plano va a la cara. Lo que lleva en la cabeza y es el chiste (`userData.whole`) sale entero, debajo del titular.
- **La puerta se agarra por el tirador** (`Gestures.HOLD`, `Pieces4.heldDoor`): la mano rodea el tirador, haga lo que haga el resto del cuerpo.
- **Las transiciones son dibujos con motivo** (`Transitions.tsx`, `transitions.py`), nunca desenfoques ni fundidos: estrellón (golpes, sustos, lo que se rompe), papel de la serie con sus
  gorras o sus huellas (cambio de sitio), despertador (saltos de tiempo; hacia atrás con «ago»), estrella (triunfos), círculo (final), párpados (dormir y despertar), anillos de mareo
  (fiesta, borrachera), nube de humo (desaparecer, convertirse), chorreo del color de lo que se come o se derrama (nunca rojo: parecería sangre) y barridos con brochazo. Centradas en
  su cara (`HeroSpot.tsx`), ninguna más de dos veces por vídeo y cada una con su sonido. Las que tapan la pantalla cortan en ese momento.
- **El final en bucle entra barriendo** a la primera escena, quieta en su primer fotograma y con su titular: nada de dos imágenes fantasma.
- **Más maneras de hacer cada gesto** (`Attitudes.VARIANTS`): susto y celebración, seis cada uno; gritar, mirar, tiritar, cruzarse de brazos, taparse, aplaudir y el pulgar, tres o cuatro.
  Una manera nueva pasa `tools/acting.mjs` (sin tirones, sin la mano dentro de la cabeza y distinta de las otras) y, si suena, lleva su compás en `foley.py`.
- **La oreja y lo pintado en la piel no llevan línea** (`CEL_PAINT` en un material opaco): el pliegue de la oreja va pegado a la piel, por dentro de su silueta.
- **Los ojos actúan con el gesto** (`Attitudes.POSE_EYES` y `eyes` de cada versión; `ClayEyes.drawEyes`): dos arcos al reírse, al celebrar o en un abrazo; cerrados en calma al besar,
  bostezar o taparse la cara; apretados (> <) al gritar al cielo, tirar con fuerza o frotárselos; de par en par al no dar crédito; un guiño con el pulgar. Nunca en los dos primeros
  fotogramas de un plano ni cerrados todo el plano, y las reacciones con ojos propios (saltones, dólares, corazones) mandan.
- **El lado lejano de la cara es una sola línea** (`HeadBits.farSide`): al girarla, la oreja y la patilla de ese lado se esconden antes de quedar en una esquirla.
- **Rayas de velocidad** (`Smear.ts`): una mano que va deprisa de verdad (más de 3 m/s) deja tres rayas blancas en punta por donde ha pasado, un instante. Nunca al andar ni en gestos tranquilos.
- **Interiores dibujados** (`RoomPaint.ts`): tablas anchas con su canto y sus clavos, baldosas con dos brillos en diagonal, moqueta con rayitas; y la pared según el sitio: papel de rayas o de
  rombos en una casa, ladrillos sueltos en un bar o un garaje, franja pintada en una clínica o un colegio, friso de madera en lo demás. También en las salas con su propio suelo. A 512 puntos
  por metro (la medida del personaje en pantalla): menos se ve borroso al lado de su línea.
- **Lo que crece, solo donde hay tierra**: ni matas ni flores encima de una calle, un aparcamiento o una acera puestos sobre el campo.
- **Una sola luna**: si en la historia la luna es un objeto o se dice que no está, el cielo de noche no pone otra en todo el vídeo (`Kin.ownsMoon`). Los cráteres, solo en la superficie de la Luna.
- **Lo que llevan en la mano se reconoce de lejos** (`HandProps.ts`): a la distancia del plano medio un objeto ocupa poco más que el puño, así que se dibuja algo más grande que de verdad, con su silueta y uno
  o dos detalles de color. El móvil, con su pantalla de chat al mirarlo y con la funda y las cámaras hacia fuera al hablar; lo largo (caña, red) se inclina siempre hacia fuera; lo que cuelga, cuelga derecho; y
  nada transparente con línea de tinta (el hielo se dibuja, no se transparenta).
- **Lo que acaba de coger entra en el plano** (`Framing.zoomSeeing`): el plano de cerca se cierra solo hasta donde se ve el objeto nuevo; si no cabe, el plano se queda abierto.
- **Cada uno mide lo que dice su ficha** (`Toon3D.bodyTop`), lleve lo que lleve: el jefe y el padre, 1,80 m; la novia, 1,70; Earl, 1,70.
- **En una sala llena de muebles la gente también cuenta** (`Crowd3D`): quien no cabe de pie a la vista se sienta donde se le ve, y los sentados celebran, aplauden, se ríen con palmada en la rodilla, señalan
  o se llevan las manos a la cabeza (`Gestures.seatedAct`). Nadie baila encima de la mesa.
- **Se come, se bebe, se da y se lanza lo que dice la frase** (`FoodProps.propFromText`): si el guion no pone `prop`, sale lo último que nombra el titular («SIX THOUSAND COOKIES» → galleta; «ONE BEER» →
  jarra). Trece comidas y bebidas nuevas en la mano: `pizza_slice`, `donut`, `ice_cream`, `sandwich`, `cupcake`, `apple`, `steak`, `candy_cane`, `soda`, `milk`, `wine`, `beer_mug`, `snowball`.
- **Se sienta en lo que toca** (`Seats.ts`): el asiento que nombra la frase (recliner, throne, stool, toilet, beanbag, bench, rocking chair, couch, lawn chair…) y se mantiene mientras siga en ese sitio; si no
  nombra ninguno, el del sitio: silla de oficina en la oficina, taburete en el bar, silla de jardín en el patio, banco en el parque, tronco en el bosque, sillón en el salón.
- **Con dos en plano no se corta a la mano**: van los dos de cerca (el corte al objeto metía media cara de cada uno por los lados).
- **Los detalles pequeños pintados encima no llevan línea** (`FoodProps.painted`): fideos de azúcar, hierbas, brillos y manchas; con línea eran rayitas negras.
- **Ningún sitio básico soso**: aparcamiento, gasolinera, garaje, ferretería, aeropuerto, parque de caravanas, cuarto del bebé, metro, museo, pasillo de instituto, gimnasios y vestuario llevan lo que los
  identifica dentro del plano vertical. Uno hecho a mano que se quede viejo se sustituye en `kit_places.json` con el mismo nombre y `"remake": true` (conserva su cámara, que usan sus variantes).
- **En una sala honda, lo suyo entra en el plano** (`KitSets`, `tuckIn` con `seenAt`): en vertical se ven ±2,3 m en medio y ±3,5 al fondo; lo que el sitio tiene más allá se arrima hasta verse entero antes de
  rellenar con bancos y macetas. Lo pegado a las paredes de los lados y lo que se mueve se queda donde está; `"stay": true` lo fija.
- **Un sitio estrecho es estrecho** (`"hx"` en el sitio: medio ancho en metros): vagón de metro 2,17; pasillo de instituto 2,85. La cámara no se sale de él.
- **Un gesto que dura sigue vivo**: nadie se queda en una foto cuando el plano pasa del segundo y medio. Se mira en una tira de tres segundos (ocho fotogramas), no en una foto suelta. Al teléfono habla con la
  mano libre, se la pone en la cadera o se tapa el otro oído; aburrido en una silla se le cae la cabeza del puño y da un respingo; sin nadie delante boxea de verdad (izquierda, derecha y gancho); «you steal»
  sin objeto es un zarpazo y al pecho mirando a los lados.
- **En el suelo se tumba de siete maneras** (`Gestures.WHOLE.lie`, por su ánimo): recostado con la cabeza en la mano, tamborileando si se aburre, rabieta a puñetazos y patadas si llora o se enfada, ovillo si
  tiene miedo o está triste, roque si le han dado, y despertándose si está confundido. Siempre entero en el cuadro, apoyado y con la cara al público: la cámara baja hasta él (`Framing.lieShot`), y el corte de cerca
  va a la cara. Con otro de pie, el tumbado va delante y con la cabeza hacia fuera.
- **Lanzar se ve entero** (`Gestures.WHOLE.throw`): se arma con la pierna en alto, da el paso, suelta con todo el cuerpo, el brazo acaba cruzado y luego mira a dónde ha ido.
- **Ningún tablero ni pantalla vacíos** (`Boards.ts`, `ScreenShows.showBehind`): la carta de un local lleva marco, focos, el dibujo de cada plato y el precio, y si el titular la tapa se quita entera; una pantalla
  con texto grande echa por detrás lo suyo (salidas, bolsa, noticias, la película) y el texto va en su tercio de abajo.
- **La calle y el campo, con vida** (`StreetLife.ts`): coches que cruzan por el fondo solo si hay un carril libre que se ve (se mide), mariposas en el césped, una ardilla, luciérnagas de noche y, en uno de cada
  cuatro cielos de día, un globo a rayas. Todo lejos y nunca por delante de nadie. `"life": false` lo quita de un sitio.
- **En la cama, dentro de la cama**: quien duerme o está «in bed» se mete debajo de la colcha (`Pieces8.bedTuck`, `Gestures.inBed`), con la espalda en la almohada y la cara al público; nunca tumbado encima con las suelas hacia la cámara. Se mete quien dice la frase (`abedSays`: «YOU'RE IN BED» él, «SHE'S STILL IN BED» la otra), y nadie si ya hay alguien. Toda pieza nueva de cama lleva su `bedTuck`.
- **Quien se cae al lado de otro** cae hacia fuera y con los pies por delante del otro: la cabeza nunca le cruza la cara ni se sale del cuadro (`WHOLE.fall`).
- **Se come lo que dice la frase, y como se come eso** (`FoodPlates.ts`, `Eating.ts`): 17 recipientes con su cuchara, tenedor, palillos o a dedo (`cereal`, `soup`, `mash`, `spaghetti`, `salad`, `kibble`, `tuna`, `beans`, `pudding`, `noodles`, `chips`, `pancakes`, `eggs`, `hash_browns`, `cake_slice`, `pie_slice`, `sushi`), seis cosas más de mano (`corn`, `watermelon`, `pretzel`, `cheese`, `chocolate`, `lobster`) y cinco bebidas (`smoothie`, `juice`, `energy`, `cocktail`, `baby_bottle`). El plato va en una mano, casi de frente, y la otra va del plato a la boca y vuelve; nunca baja a la cadera. Si la frase no nombra qué come, es lo último que se ha nombrado en el vídeo (`foodInMind`); la hamburguesa solo sale si no se nombra comida en todo el vídeo.
- **El calendario lleva el día de la frase**: con «DAY SIX» las hojas son DAY 4, 5 y 6; con «TWO WEEKS LATER», WEEK 1 y 2 (`calendarPages`).
- **Ningún objeto es una caja lisa**: lo que se lleva en la mano (`HandGear.ts`, `HandProps.ts`, `FoodProps.ts`, `FoodPlates.ts`), lo que llueve (`Falling.ts`, `drop`), lo que se rompe (`Smash.ts`, `smash`) y la tele de al lado (`TvSet.ts`, `tv`) se dibujan con silueta propia, dos o tres colores y un detalle; un objeto nuevo entra igual, y lo que llueve es lo mismo que se lleva en la mano. `drop` nuevos: `donuts`, `burgers`, `tacos`, `hotdogs`, `cookies`, `sandwiches`; `smash` nuevos: `piggy` (hucha con monedas) y `lamp`.
- **El cartel (`sign`)** va con las dos manos delante del pecho, también celebrando o señalando; en alto y a un lado se corta con el borde.

## 20. Gente y objetos que son parte del sitio (26-12-2026; con esto se montaron los 12 vídeos del 26)

- **`actor` = un personaje de verdad como pieza del sitio** (`["actor", x, z, giro, {"who", "pose", "mood", "near", "prop", "hat", "talk", "y", "s", "heading", "gox", "keep", "focus"}]`): cualquiera del
  reparto, los vecinos (`n_dad`, `n_mom`…), la familia humana en el canal de Rocco (`h_cop`, `h_mom`, `h_cashier`…), `judge`, `banker`, `owner`, `dave`, `detective`, `possum`, `gary`, `earl` o `hero`. Sirve para
  poner a seis en un plano sin gastar el hueco del secundario. `near` = a cuántos metros de él (le sigue en cada encuadre); sin `near`, si queda justo detrás se esconde, salvo `keep: true`. En un beat en el
  que él anda (`path`), los actores van sin `near`. Quien está a su lado y señala, le señala a él.
- **Filas de gente** («a hundred cops»): 12–14 actores en tres alturas (`y` 0 / 0,5 / 1,0) con `keep: true` llenan el fondo de verdad; un `crowd` en una sala pequeña enseña a cinco.
- **Él dentro de una pieza** (cama, sofá, cabina, camión): beat con `insert` a la pieza y él como `actor` `hero` dentro (`bed_front` con `cast`, `cockpit`, `truck_cab`, `garbage_truck` con `items`).
  Un `insert` de más de 2,2 s termina con su reacción.
- **`vista: 1.0` deja el plano como está**: sin él, un beat largo mete un segundo plano más cerrado que corta lo de los lados. Más de 1 abre.
- **Él mide otra cosa** (`scale` 0,3–1,6 en la mascota): solo en plano se ve de cerca; con `vista`, al lado de los demás. `up` lo sube a algo (una silla, las manos de otro).
- **Lo que pasa por detrás** (`scroller`: casas, coches, estanterías, árboles) convierte a quien va quieto en un carrito o en su coche (`ride: "car"`) en alguien que cruza la ciudad.
- **Manos arriba** (`hands_up`): de pie, codos doblados y palmas abiertas. `hang` es colgarse de algo y le levanta los pies del suelo.
- **La falda cae sobre las piernas** (`Skirt.ts`, automático): al levantar la rodilla o sentarse, la tela se apoya en el muslo; ninguna pierna atraviesa la falda.
- **Lo que enseña un `insert` nunca se esconde** (ni por estar bajo el titular ni por estar pegado a la cámara) y el primer fotograma del vídeo nunca lleva el golpe en blanco y negro.
- Comprobar antes de dar un sitio por bueno: `node cutaway/render/tools/check_sets.mjs --only toon_x` y fotogramas sueltos de CADA beat (`tools/stills.mjs`; con `STILLS_CACHE=<carpeta>` no reempaqueta).
- **El gag del que depende todo, de cerca la primera vez** («lavo el algodón de azúcar»): su pieza en corte o en detalle, que se vea cómo pasa; las repeticiones ya pueden ir en plano general y más rápidas.
- **Lo que promete el texto se ve**: si la descripción dice «mira al jefe en el primer segundo», el jefe se distingue en el fotograma 0 (a un lado, `keep: true`). Se comprueba en ese fotograma, no de memoria.
- **El mismo objeto en los dos lados del corte**: lo que le lanzan es lo que devuelve (`tennis_ball`; `ball` es la de baloncesto), lo que tira es lo que llevaba. `throw` coge el objeto de la frase: si no es ese, ponlo a mano o usa `shove`.
- **Los guiones del día se leen seguidos**: ningún gag repetido en el mismo canal y día.
- Objetos de mano nuevos: `suitcase` (maletita), `purse`, `tennis_ball`, `calendar_bite` (calendario mordido), `photo`, `milk_bottle`.

## 21. Cómo suena (25-12-2026, Luis: «mejorar la parte de audio, música, sonidos y todo eso»)
Todo esto sale solo en los vídeos de humor con `"music": "comedy"`; el guion solo lo toca si quiere otra cosa.
- **La mayoría ve los Shorts por el altavoz del móvil**: todo se mide ahí (de 300 Hz para arriba). Un golpe que solo tiene graves no existe: lleva sus armónicos (`mixdown.small_speaker`).
- **Cada sitio suena a lo que es** (`ambience.py`): gente en el bar, cajas en la tienda, grillos de noche, tráfico en la calle. Lo decide el nombre y la **descripción (`desc`) del sitio**: al crear
  uno, decir en ella qué lugar es («supermarket aisle», «diner booth», «inside a city bus»), no solo lo que se ve. Un plano de detalle suena como el sitio en el que se estaba.
  `"ambience": false` en el episodio o en el beat lo calla. Nunca un mismo fondo para todos: hasta el 25-12 el salón, la oficina y la tienda sonaban a viento.
- **La música sigue la historia** (`score.py`): la pieza del vídeo manda y, si una escena de más de 4 s es fiesta, amor, duelo, susto, playa, espacio, medalla, persecución, ir de puntillas o dormir,
  cambia con el corte y luego vuelve. A mano: `"tune": "duelo"` en el `visual` de la escena. `"score": false` = una sola pieza.
- **Golpes de orquesta en los gags**: `tada` (triunfo, sello bueno), `dun` (revelación mala, sello malo), `fail` (trombón del fracaso), `arpa` (salto de tiempo, sueño), `amor`, `redoble`, `idea`, `intriga`,
  `sube`, `baja`, `ups`, `boton` (cierre si no es bucle). Uno cada 5,5 s como mucho y nunca en el primer segundo y medio. A mano, `"sting": "dun"` en el beat; `"sting": false` lo quita.
- **«SILENCE.» o «NOTHING.» solos en el titular**: la música se calla y se oye el sitio.
- **El narrador suena cerca y seco; lo que dice un personaje (entre comillas o con otra voz) lleva el eco del sitio.** Quien habla sin salir en el plano, con un móvil de por medio, suena por teléfono; con una
  tele, por la tele.
- **Mezcla** (`mixdown.py`): voz −16 LUFS con más presencia y las eses sujetas; la música baja 4,5 dB cuando se habla y vuelve en las pausas; efectos fuertes 6,5 dB por debajo de la voz; ambiente, unos 22. **Cada palabra saca 7 dB a todo lo demás en el altavoz del móvil**: si un golpe la tapa, baja justo ahí (`protect`; sale en el registro
  como `clear`). Todo
  a −14 LUFS con tope de −1,6 dB. Los sonidos se comprueban a ciegas con el oído de Gemini (`oido.py`: `--places`, `--stings`, `--music`, `--bank`, `--ab antes.mp3 ahora.mp3`), que Claude no oye.
- **Se oye lo que se dice** (`heard.py`, 26-12-2026; automático): si la frase nombra algo que suena (un animal, el timbre, la policía, «you take a photo», «he pays», «nobody laughs», «they get married»…), suena justo al
  decirlo, con grabaciones de verdad. No repite lo que ya hace sonar el sitio, el gesto o el guion, ni pasa de dos veces por vídeo; «no dogs» no ladra y «food court» no da el mazazo. Se apaga con `"heard": false` en la escena
  o en el episodio. Por eso conviene que el guion **nombre la cosa que hace ruido** («the doorbell rings», mejor que «someone is here»).
- **Sin soplido en cada titular** (26-12-2026): había unos cincuenta «fshh» por minuto y tapaban lo que pasa. Ahora suenan los movimientos de verdad de la cámara, los cortes, los gestos y las cosas. `"title_whoosh": true` lo devuelve.
- **Los efectos sueltos son grabaciones** elegidas con un reconocedor: qué es cada uno, `docs/sonidos.md`. Nombres para `snd` en una pieza del sitio: los de esa lista.

## 22. Cómo hablan y cómo se mueven al hablar (26-12-2026, Luis: «haz todos los arreglos que puedas»; automático)
- **La boca sigue el sonido, no las letras** (`lips.track`): cada palabra se lee como se pronuncia («enough» acaba en F, «phone» empieza en F, «911» es «nine hundred eleven») y cada sonido se coloca donde de verdad suena en la voz.
  Doce bocas dibujadas (`ClaySpeech.LIPS`) más los labios apretados de la M, la B y la P: dientes en el labio (F, V), lengua entre los dientes (TH), lengua arriba (L), dientes juntos (S, T, D, N), morro (W, U, O)…
  Los labios se cierran siempre en una M, una B o una P, y ninguna boca de vocal dura un solo fotograma. Lo que va con pitido no se puede leer en los labios.
- **El cuerpo marca las palabras fuertes de la voz** (`accents`): se eligen por volumen, por lo que dura la palabra, por ir en amarillo en el titular y por cerrar la frase; una cada medio segundo largo como mucho. Ahí caen el
  asentimiento, las cejas, el hundirse del cuerpo y las manos (las manos, solo en las muy fuertes). Con anticipación, pasada y asentado, como en los dibujos (`Natural.accentCurve`).
- **Quien escucha reacciona**: asiente o ladea la cabeza un pelo después de la palabra fuerte del otro (`Natural.hearNod`).
- **El gesto solo manda en la boca si el gesto ES la boca**: gritar, reírse, bostezar, roncar y comer. Celebrando o señalando, manda la voz.
- **Un parpadeo, no dos seguidos**: el del final de la frase quita el del azar que caiga a menos de medio segundo.
- **Enseñar lo que lleva en la mano (`cam: "prop"`) es enseñar su cara y la cosa, las dos enteras** (`Framing.thingAndFace`), entre el titular y los subtítulos. Nunca media cara cortada por el borde.
- **Un objeto de mano que no existe se rechaza al validar** (antes salía la mano vacía). La lista: `python3 -m cutaway.engine.catalogo`.
- **Lo que se enseña de cerca tiene que estar dibujado para verse de cerca**: con su canto, sus tornillos, su botón. Un disco con dos bolas vale para la pared del fondo, no para un `insert`.
- **El subtítulo no parpadea** (`ClayCaptions.HOLD_GAP`): si la palabra siguiente o el corte está a menos de tres décimas, se queda; solo se apaga en una pausa de verdad. Y entra con el plano, no tres fotogramas después.
- **Buscar parpadeos y saltos en un vídeo hecho**: `python3 scripts/dev/parpadeos.py final.mp4 hoja.jpg` saca lo que cambia un solo fotograma y vuelve, y lo que aparece de golpe sin que haya corte. Y `python3 scripts/dev/cortes.py final.mp4 props.json
  hoja.jpg`, los cuatro primeros fotogramas de cada plano.
- **Objetos de mano de todos los días** (`Props27.ts`, `prop` en la mascota): papeles (`note`, `receipt`, `letter`, `ticket`, `list`), Nochevieja (`champagne`: dos copas y `cheer` = brindis; `champagne_bottle`: el corcho salta a los 0,4 s; `sparkler`,
  `party_horn`), casa y garaje (`parcel`, `car_keys`, `controller`, `laptop`, `flashlight`, `plunger`, `toilet_paper`, `frying_pan`, `spatula`, `tongs`, `broom`, `snow_shovel`, `leaf_blower`, `drill`, `wrench`, `scissors`, `tissues`, `umbrella`,
  `briefcase`, `tumbler`, `dumbbell`, `bouquet`, `teddy`). Quien da, bebe o lanza algo lleva solo lo que nombra la frase. Para que se LEA lo que pone un papel, la pieza `paper` con `insert` (§3).
- **Decir que sí y que no con la cabeza** (`"pose": "nod"`, `"pose": "shake_head"`): dos cabezadas y una pequeña, o tres vaivenes que se apagan; se repite si el plano dura. Si la frase dice «he nods» o «she shakes her head», se exige
  (vídeos desde el 27-12). Y las cabezadas al hablar ya no se recortan: lo que se compensa para que la visera no tape los ojos es la postura, no el gesto.
- **Los gestos que se repiten van en hora con la voz** (`Natural.onVoice`): encogerse de hombros, suplicar y señalar con el brazo estirado dan su golpe en una palabra fuerte, y entre dos golpes nadie se queda parado.
- **Un gesto que no existe se rechaza al validar** (vídeos desde el 27-12): antes era quedarse de pie. Si lo que se quería era un ánimo (`cry`, `angry`), el aviso dice que va en `mood`.
- **Lo que sale por el horizonte sale por DETRÁS de los cerros, y lo que se enseña de cerca está apoyado**: el sol gigante se pone más allá de las colinas (150–220 m), y una caja, un cartel o un paquete tocan el suelo.

## 23. Repaso de los doce guiones del 26-12 (26-12-2026, Luis: «haz todos los arreglos que puedas»; automático)
Los doce guiones del día, frase a frase y de cerca, con el motor de esa noche. Lo que se vio mal se arregló en el motor, así que vale para todos los vídeos:
- **«Te duele la espalda» tiene su gesto** (`"pose": "sore"`, vídeos desde el 27-12 se exige): doblado, una mano en los riñones, intenta enderezarse y le da el pinchazo en la palabra fuerte, con su estrella de dolor. `bow` es una reverencia
  y le tapa la cara con la visera.
- **Los signos y los corazones de uno no tapan la cara de otro ni se cortan por el borde** (`Cartoon.otherFaces`, `buildEmanata.fit`): se colocan con la cámara ya quieta; si no caben de un lado, salen del otro, y si tampoco, no salen.
- **Después de enseñar una cosa (`insert`), la reacción es su cara de cerca** (`InfoScene.reactCut`), no él de cuerpo entero tapando la cosa.
- **Cada sitio cuelga en la pared lo de su habitación** aunque su descripción no diga cuál es: la toma de otro sitio de la misma historia con la misma pared y el mismo suelo (`WallLife.roomText`). Un supermercado no tiene bodegones.
- **Lo macizo que se pone justo donde está él (`near: 0`) va detrás de él**: la tele, el sofá, una mesa… (`KitSets.SOLID_AT_HIM`). Lo que sí se pone encima (un arco detector, una raya en el suelo) no cambia.
- **La cama se ve de lado cuando se tumba**: con `hang`, la cama coche va de perfil y los pies le cuelgan por el morro.
- **A un animal se le acaricia por encima de la cabeza**, no en los ojos.
- **Nada de manchas que no se sabe qué son**: en el asfalto hay hojas, no óvalos de colores. Y una cosa que se abre (una bragueta, una bolsa) enseña algo dibujado, nunca un hueco de color piel.
- **La pelea es una sola nube** (`fight_cloud`, `who`: `coon`, `earl` o `mix`): silueta festoneada que hierve, remolinos a plumilla, puños, pies y estallidos.
- **23 objetos de mano más** (`Props29.ts`): `jacket` (el abrigo que olvidas; `coat`), `stopwatch`, `coupon`, `pillow`, `newspaper`, `balloon`, `baseball_bat`, `golf_club`, `bowling_ball`, `bucket`, `sponge`, `thermometer` (el rojo sube solo),
  `pill_bottle`, `alarm_clock` (tiembla), `piggy_bank`, `gas_nozzle`, `fire_extinguisher`, `popsicle`, `plant_pot`, `lightbulb`, `tape_measure` (la cinta sale), `fishbowl` (el pez nada), `scratch_ticket`. Antes de poner un objeto «que se
  parezca», mirar si existe el que dice la frase: `python3 -m cutaway.engine.catalogo jacket`.
- **El móvil de la mano dice lo que dice la frase** (`engine/phone.py` `in_hand`, `render/src/PhoneArt.ts`, 26-12): con `prop: "smartphone"` la pantalla sale sola de las palabras de ese momento: `phone_call` (suena, tiembla y vibra),
  `phone_chat`, `phone_alarm`, `phone_map`, `phone_photo`, `phone_video`, `phone_search`, `phone_shop`, `phone_broke` ($0), `phone_paid`, `phone_love`, `phone_dead` y `phone_light`; si la frase siguiente no dice nada del móvil, sigue la
  que había. Se coge a la altura del pecho, con la pantalla de cara al público. Para contar QUIÉN llama o QUÉ mensaje llega, el plano de cerca (`"phone": {…}`, §19).
- **La punzada de la espalda suena** (`twinge`, foley.py) y cae en la palabra fuerte: los sonidos de los gestos que van en hora con la voz usan la misma cuenta que el dibujo (`foley.on_voice` = `Natural.onVoice`).

## 24. Se ve lo que se dice, también en el segundo plano (26-12-2026, repaso de otros trece guiones)

- **El corte va a lo que nombra la frase.** Dos frases seguidas en el mismo sitio: la segunda ya no se cierra siempre sobre él. Si nombra lo que tiene al lado («THE MOON», «NOT THE MOON», «SHE THINKS ABOUT IT»), el plano es de
  eso; si lo hace él («YOU TAPE IT») o está tocándolo, plano abierto con los dos (`Named.starFor`, `hisDoing`). Para que funcione, lo que protagoniza el gag va en el sitio con `near`, y la frase lo llama por su nombre.
- **Lo que nombra la frase cabe entero** también en el plano general (`Framing.fitBeside`): la imagen se corre y, si hace falta, se abre un poco.
- **Al lado es al lado en todos los ángulos** (`Beat.skew`): lo que va con `near` ya no se separa ni se esconde detrás de él cuando la cámara mira de lado. No hace falta calcularlo a mano.
- **Empujar y tirar, tocando**: con una pieza que lleve `grip` (la puerta de la cafetería, el enchufe) las palmas llegan. Una pieza nueva que se empuje o de la que se tire lleva su `grip` (metros desde él hasta donde pone las manos).
- **Coger algo enseña lo que coge** (`pose: "grab"`): si la frase lo nombra (cartera, cartas, paquete…), sale solo.
- Un sitio que **no es una habitación** (bodega de avión, celda, cueva, túnel, furgón) no lleva cuadros ni reloj: que la descripción empiece por lo que es («the dark cargo hold…») y deje lo demás para después de la coma.
- `sweater`: jersey normal (el de tres mangas es `three_sweater`, solo si la historia va de eso).
- **Elegir A o B** (`"choice": ["CALL MOM", "RUN"]`, 2–14 letras cada una): dos botones en la franja y un reloj que cuenta 3, 2, 1, con su sonido. Para un final que se contesta en los comentarios (§18). El plano dura al menos 2,8 s, con él
  dudando (`shrug`, `think`, `plead`); las dos opciones, graciosas y malas a su manera, y la voz solo pregunta («What do you do?»), sin pedir comentarios. Como mucho 1 de cada 4 vídeos.
- **El que hace de cartero lleva gorra de cartero** (`engine/roles.py`): si la frase presenta a alguien por su oficio («the mailman had it», «the captain…») y en el plano solo hay otra persona, sin sombrero, se le pone el suyo (`mail`,
  `chef`, `captain`, `cowboy`, `santa`, `crown`, `veil`, `army`, `fedora`, `headset`, `helmet`). Se quita con `"auto_roles": false`.

## 25. Historias por días y la barbacoa del barrio (26-12-2026, idea de Luis: «el único blanco de la calle, día a día»)
- **Una historia que avanza por días o semanas** lleva su etiqueta en todos los planos (`"tag": "DAY 5"` en el beat) y algo que se va acumulando a la vista: la caja de la mudanza, el hielo, su silla con su nombre, la camiseta, el abanico.
  El último plano repite el encuadre del primero con otro recién llegado y él ya entre los que miran, y la etiqueta vuelve a empezar con su nombre (`"tag": "GARY'S DAY 1"`): así el bucle se entiende.
- **Un barrio con caras propias**: Miss Loretta (`who: "loretta"`, con voz) y sus vecinos, que se usan como gente del sitio (`actor` con `who`) o en `crowd_cast`: `otis`, `bernice`, `odessa`, `marcus`, `tanya`, `denise`, `deejay` y los críos
  `nia` y `jay`. Son listos, cariñosos y mandan ellos; el que hace el ridículo es Earl. Nada de comida, ropa ni forma de hablar de estereotipo, ni chistes con el físico.
- **Leer cada rótulo como lo leería alguien de EE. UU. hoy**: «ICE» en mayúsculas es la policía de inmigración; se escribe «BAG OF ICE». Lo mismo con siglas, gorras y colores de partido: política, ni sin querer.
- **`actor` admite** `still` (congelado en ese gesto: la manzana entera mirando), `tee` (camiseta de la reunión familiar), `mourn` (de luto), `keep` (no se quita aunque él pase por delante) y `sync`.
- **La música se para como un disco**: `"music": "stop"` en el beat (el tono cae y se queda en silencio; con la pieza `record_stop` se ve la mano que lo frena) y `"music": false` en los siguientes mientras dure el silencio.
- **Foto con destello**: `"photo": "JOHNSON FAMILY REUNION"` en el beat; a los 0,6 s salta el flash, la escena se queda quieta y se ve como una foto con su marco y su pie. Mejor con `vista` 1,3 y el plano siguiente a corte seco.
- **Que el remate dure**: `"pause_before"` en la escena siguiente (hasta 0,8 s) deja más rato en pantalla el último plano, y `"pause"` en un beat mete el silencio antes de su palabra. Un plano corto con algo que leer o una reacción
  de grupo necesita 1,2 s por lo menos. La vista previa ya enseña esas pausas (`timeline.spoken`).
- **Dos planos en la misma frase**: `"hit": true` en el segundo lo clava en su palabra; sin eso entra al empezar la frase y se come al primero.
- **No destripar la sorpresa**: antes de que se descubra, el objeto va sin lo que lo delata (`salad_plain` hasta «it has marshmallows», y desde ahí `salad_bowl`). Lo mismo con una carta, un regalo o un disfraz.
- **En una misma escena cada uno sigue en su lado**: si dos planos seguidos enseñan al mismo grupo, el sitio va con la cámara de frente (`shots` con giros pequeños); con la cámara cambiando de lado, Loretta y Otis se cambiaban el sitio.
- **Un brazo que entra en plano llega hasta el borde del cuadro** (`reachIn` con `len`; `rx: -1.48` = viene desde la cámara): una manga cortada en el aire no es un brazo. Con tres que rodean a uno, el tercero entra desde la cámara (`tray_below`).
- **Lo que se lleva con las dos manos puede moverse solo** (`userData.live`): la pila de platos crece plato a plato (`plate_tower`), cada uno con su «clinc».
- **`"mark": false`** en la mascota quita el signo («!!», «?», corazón) cuando taparía la cara de quien está al lado.
- **Dos piezas de música nuevas, a mano o por lo que cuenta la escena**: `barbacoa` (soul de porche), `entierro` (marcha fúnebre, para enterrar algo que no lo merece); `"tune"` en el `visual` vale desde 2,6 s de escena.
- **En la calle él está a z ≈ 2,5 y en una sala a 0,6**: lo que tenga que estar a su lado se coloca ahí (o con `near` + `nz`), no en 0.

## 26. Nadie con la cara partida por el borde (26-12-2026, repaso de los doce guiones del 26; automático)
- **Quien sale en el plano, sale con la cara entera.** Si a alguien del sitio se le veía una buena parte de la cabeza cortada por el borde, el cuadro se corre y se abre lo justo para que quepa, sin que se salga él ni lo que se
  está enseñando (`Framing.wholeFaces`); si ni así cabe, no sale en ese plano (`cutFaces`). También en los planos de detalle: los dos policías del cubo, los padres del niño que levanta la mano. No toca los planos en los que la cámara
  se mueve o él anda, ni a los gigantes de los que solo se ven las piernas a propósito.
- **Con cinco o más alrededor es un corro**: que siga por los lados es lo natural, así que solo se arregla a quien casi cabía y se quita a quien apenas asomaba.
- Para el guion: hasta tres personas alrededor de él caben enteras sin achicarlo mucho; con cuatro o más, mejor un corro (`crowd`).

## 27. Los objetos son siempre los mismos (26-12-2026, repaso en movimiento de cuatro vídeos enteros; automático)

- **Mismo tamaño y misma forma en todos los fotogramas** (`TrueThings.ts`). En un gesto rápido el brazo da un tirón de dibujo y se
  alarga; la hamburguesa, el móvil o el regalo que lleva, no: antes se estiraban con él hasta la mitad más.
- **Lo que está en el suelo no se mueve** hasta que lo agarra, y lo que se le cae se queda donde cayó. Descansa sobre su base, ni hundido
  ni flotando, y la mano llega hasta él sea alto o bajo (`Hold2.restHeight`).
- **De dónde sale lo que coge** (`pose: grab`; sale solo, por el objeto): del suelo, lo que se deja o se cae al suelo (bolsas, cajas, ropa,
  cartas, dinero, el móvil, herramientas de jardín; lista `Hold2.FROM_FLOOR`, la misma en `foley.py`); de detrás de la espalda, con su
  «pop», todo lo demás: antes el perrito caliente y el micro los recogía del suelo. Un objeto nuevo que se recoja del suelo va a esa lista.
- **Las cosas se usan** (`"pose": "use"` con su `prop`; `Tools.ts`): barrer, pasar la aspiradora, quitar nieve, batear, golf, soplar hojas,
  taladrar, pesas, regar (con sus gotas), fregar el cristal, desatascar, llave inglesa, cambiar de canal, abanicarse, pescar, paraguas,
  cepillarse los dientes, teclear en el portátil y jugar con el mando. Si la frase dice que lo hace, `use`: con `stand` o `point` y la
  escoba en la mano parecía que la enseñaba. Trae su sonido y va de cuerpo entero si la herramienta llega al suelo. Se combina con
  cualquier ánimo. Martillo, sal, lupa y libreta ya tenían su gesto y `use` los busca solo. Una herramienta nueva: su recorrido en
  `Tools.TOOLS`, su compás en `foley.TOOLS` y sus palabras en `catalogo.USE_IS`.
- **Lo que cae al agua salpica** (`Splash.splashUp`): corona de agua y gotas de distinto tamaño, cada una por su lado. Nada de bolitas en
  fila. Úsalo en cualquier pieza nueva con agua.
- **La linterna alumbra hacia donde va** quien la lleva andando o corriendo, y el haz se apaga a lo lejos y al girarse hacia la cámara
  (`HandGear.leadBeams`).
- **Para verlo:** `scripts/dev/cortes.py` (los primeros fotogramas de cada plano) y `scripts/dev/parpadeos.py` (lo que cambia un fotograma y
  vuelve). Casi todo esto duraba menos de tres décimas y no se veía en las hojas de una foto por frase.

## 28. El vídeo se ensaya entero antes de dibujarlo (26-12-2026, C-75 a C-77 y C-83; automático)

- **Ensayo sin dibujar.** `python3 -m cutaway.engine.ensayo episodes/<guion>.json` pasa el vídeo entero por la página y, en vez de dibujar cada
  fotograma, lo mide: unos 25 segundos por vídeo. Dice cuánto está quieta la cámara, los saltos que nadie pidió, el horizonte torcido, qué
  parte de quién está dentro de qué mueble (en centímetros), las caras cortadas por el borde y lo que sale o entra de golpe. Corre solo en
  cada producción, mientras se unen los tramos (o antes de dibujar, si se dibuja en una sola máquina), y sus avisos van al control de calidad
  (`ensayo.json`); no para ningún vídeo. A mano, mejor ANTES de lanzar uno: es lo más barato que hay para ver si algo está mal colocado.
- **El encuadre se decide una vez por plano y no cambia hasta el corte.** Todo lo que elige a quién se mete en el cuadro, cuánto se abre o a
  quién se quita se calcula con la cámara del principio del plano (`Toon3D.holdStill`), con la gente en un momento fijo (`Framing.holdHeads`)
  y con los dos donde van a quedar, no donde están mientras se acercan. En el plano de detalle (`detailHold`), a quién se mete se decide al
  empezar, y lo que se aleja y se sube por un letrero, mirando cinco momentos del plano; solo cuentan los letreros que se ven. Como el render
  se reparte en varias máquinas, además tiene que salir lo mismo empiece por donde empiece (`lab`: el ensayo con 1 y con 3 procesos). Una función nueva que toque el encuadre tiene que dar lo mismo en todos los fotogramas del plano: nada de medir algo que se
  mueve (una oreja, un baile, un letrero que sale del cuadro) y decidir con eso.
- **Al saltar, salta él.** La cámara no persigue la cabeza: el cuadro se pone para el punto más alto y se queda quieto (`Body.HOPS`,
  `JUMP_H` = 0,64 m). Igual al andar y al bailar.
- **El corte al que habla cae con el corte del plano** (`Speech.turnAt`): un turno que empieza a menos de 11 fotogramas de un plano nuevo,
  empieza con él.
- **En una reacción de cara, la cámara se acerca hasta donde la cara del otro cabe entera**, y ya no se queda clavada.
- **Con dos en el plano, la mesa va detrás de los dos** (`KitSets.behindTwo`), y el mueble de media altura que tienen pegado a la espalda se
  aparta lo justo para los codos (`Toon3D.elbowRoom`).
- **Quien está tumbado encima de una cama o un sofá va en el centro**, con el mueble entero (`Framing.lieShot` con altura).
- **Color medido** (`engine/color_qa.py`, sobre el vídeo ya hecho): claridad, contraste, negro, quemado, color y tono de las sombras, como los
  ve el ojo. Avisa con el segundo si un plano dura más de un segundo fuera de los límites.
- **Un fotograma suelto mal dibujado se arregla solo** (`engine/repair.py`, al unir los tramos; 26-12-2026): en las máquinas de GitHub, uno de cada mil y pico sale con un trozo de
  suelo o de pared mal puesto. Los que tienen una zona que solo está así en ese fotograma (20 como mucho) se vuelven a dibujar; si lo raro ya no sale, se queda el de antes. Los
  segundos arreglados quedan en la ficha (`qa.redrawn`). Un rayo, un parpadeo o una estrella de golpe salen igual la segunda vez y no se tocan.
- **¿Se entiende cada palabra?** `python3 scripts/dev/entiende.py voz.wav mezcla.wav [ruido]` pasa un reconocedor de voz por las dos y dice
  qué palabra se pierde en la mezcla. Medido en siete vídeos (casi mil palabras): se entienden igual que con la voz sola.
- **Guion en ocho tiempos** (`exp.format: "eight_beats"`, solo en pruebas): tabla y control en `cutaway/EPISODE_FORMAT.md`.

## 29. Que dos vídeos no parezcan el mismo sitio (26-12-2026, tarde, Luis: «hay que seguir las mejoras visuales»; automático)

Repaso de los 12 vídeos del día, plano a plano: la misma zapatería verde en ocho, el mismo globo en casi todos los cielos, las mismas dos franjas
de sol en todas las paredes y el cuarto de abajo de cada plano vacío. Todo esto lo pone el motor; al escribir un guion no hay que hacer nada.

- **Cada vídeo, su barrio** (`Town.ts`; `town` sale del `episode_id`): las fachadas y las casas de colores de catálogo son solo un puesto en la
  calle; qué tienda es, su remate, su toldo y lo que saca a la acera lo decide el vídeo, igual en todos sus planos. Un rótulo (`text`) o un color
  que no sea de catálogo se respetan: si la historia necesita UNA tienda concreta, ponle su rótulo.
- **Algo del sitio por delante** (`Fore.ts`): una pieza en la esquina de abajo que esté libre, en sombra lavanda. Sale de la descripción del
  sitio: escribe la `desc` diciendo dónde es. No sale en detalle, de cerca, andando, tumbado ni con `cam`.
- **La luz de la pared** (`Paint.wallLight`): franjas, ventana de cuatro o seis cristales o persiana donde entra el sol; focos del techo donde no
  hay ventanas (tiendas, bares, sótanos); al atardecer naranja, y de noche, la luna. «blinds» en la `desc` pone persiana.
- **El mismo sitio es el mismo en todos sus planos** (`Same.ts`): la luz de la pared, las nubes, las lomas del fondo, lo que cruza el cielo, las
  grietas del suelo y lo de delante no cambian de un corte a otro. El motor sabe que dos planos son el mismo sitio si sus nombres empiezan por las
  mismas dos letras y llevan la misma pared y el mismo suelo (fuera, el mismo suelo y el mismo cielo): al escribir los sitios de una historia,
  **repite esos colores en los planos del mismo sitio y cámbialos en los de otro**.
- **Lo que cruza el cielo** (`SkyGuests.ts`): globo, dos globos, dirigible, avioneta con pancarta, cometa, parapente, avión con estela, patos… o nada.
- **La gente de los grupos lleva el mismo dibujo que los protagonistas** (sombra limpia, línea gorda) y de noche no se queda gris. La línea de dentro
  que iba pegada al contorno (el pelo) ya no se repasa.
- **Camas** (`Bedding.ts`): colcha a cuadros, a rayas o de lunares que cae en pliegues, embozo, almohadas con sus picos y el bulto de quien está
  dentro, con los pies. Toda cama nueva se viste con `quilt`, `fold` y `pillow`, nunca con cajas.
- **Empujar es llevarlo delante** (`Push.ts`): `"ride": "push_cart|push_mower|push_stroller|push_barrow|push_dolly|push_bin"` en la mascota
  (también en el acompañante). Con `pose: "walk"` o `"run"` anda con ello; quieto, lo agarra. `"ride": "cart"` es ir metido DENTRO; si la frase
  dice «push», el motor lo pone delante solo. El validador lo pide desde el 28-12 cuando la frase empuja un carro, corta el césped, etc. Todo lo que
  rueda o lleva motor suena solo mientras se ve (`foley.WHEELS`): carro, cortacésped, coche, moto de agua…
- **Para programar:** lo que es del sitio y no del plano sale de `sameSpot`/`spotSeed`, no del nombre del plano. Lo que es de todo el plano (qué pieza va delante, dónde queda el globo) se coloca con `PRE_CAM`, la cámara del plano antes de
  su vaivén, sus temblores y sus acercamientos, y con un hueco fijo por persona (`Fore.standRect`), nunca con su postura: el vídeo se dibuja en
  varias máquinas y cada una empieza por un fotograma distinto.

## 30. Pantalla de serie (26-12-2026, noche, Luis: «que se vean tan limpias… que parezca que está hecho por un estudio»; `clean_frame`, automático)

Una serie de dibujos no escribe encima lo que se está oyendo, no pone manchas en el suelo y deja a sus personajes ocupar la pantalla. Todo esto lo
hace el motor en cada vídeo; al escribir un guion solo cambian los dos primeros puntos.

- **El titular grande sale solo cuando aporta:** en el gancho (lo que empieza en los primeros 2,2 s, que se lee sin sonido) y cuando dice algo que la
  voz no dice (dos palabras o más que no se oyen ni en esa frase ni en la anterior). En lo demás repetía el subtítulo y no se dibuja. `head` y `hi` se
  siguen escribiendo igual: el motor los usa para saber de qué va el plano. Si el chiste ESTÁ en el rótulo, `"title": true` en ese beat lo enseña
  siempre; `"title": false` lo quita.
- **Lo que importa de la escena, cerca de él.** Lo que el guion pone a su lado (`near`, o a menos de 2,5 m) va a todo color y con línea negra; lo demás
  es fondo: un 20 % menos de color, un 12 % más claro y línea fina del color de cada cosa. Un objeto del que habla la frase no se deja contra la pared.
- **Nada encima de la imagen que no sea historia:** ni contador de segundos, ni grano, ni viñeta, ni desenfoque. La ficha «DAY 5» dura 2 s.
- **Personajes grandes** (`Framing.openFrame`): sin titular arriba, el plano se cierra hasta donde caben enteros sus gestos. De cerca, la cámara mira
  desde lejos con más aumento, que es como se dibuja una cara: sin nariz de ojo de pez.
- **La cámara no pasea** (`Body.flatPush`): los planos de menos de 1,7 s están quietos y los largos se acercan despacio, como quien amplía un dibujo.
  Ni órbitas ni giros alrededor de nadie: en un dibujo no existen. Lo que se mueve son ellos.
- **Las poses se sostienen** (`Keys.ts`): el personaje pone la pose, la aguanta mientras habla (se mueven la boca, los ojos y un hilo de respiración) y cambia a
  otra en seis fotogramas, en la palabra fuerte. Medido en los 12 vídeos del 26: antes la cabeza estaba quieta el 5 % del tiempo, como un muñeco que se mece.
  Todo sigue a 30 imágenes por segundo. Lo que es movimiento (andar, bailar, reír, comer, encogerse de hombros…) no se toca.
- **Cada palabra fuerte, otra figura** (27-12, Luis: «sigue mejorando animaciones»; `Keys.swing`, `Keys.lineOf`): el cambio de pose se hace como lo dibuja un animador. Coge un poco de impulso
  hacia el lado contrario, tira la cadera, llega el pecho, un fotograma después la cabeza y las últimas las manos, que se pasan y vuelven; parpadea en medio y, si el pie cambia de sitio, da un pasito. Y la figura
  nueva se ve en el móvil: se va a un lado, se hunde, se crece o ladea la cabeza según su ánimo, cada vez sobre la otra pierna. Ningún plano de más de segundo y medio se queda en una foto: sin palabra fuerte, cambia igual.
- **Quien escucha también actúa**: cambia de postura menos veces y un pelo más tarde que quien habla. Y quien habla no mira todo el rato al otro: en una palabra fuerte se vuelve hacia el público (`ClayEyes.usLook`).
- **Los gestos que son movimiento no son un bucle** (`Keys.SWAPS`: celebrar, encogerse de hombros, bíceps, saludar, gritar, reír, tiritar): pasado el primer segundo, en una palabra fuerte pasan a otra manera de hacer lo
  mismo, y el sonido con ellos (`foley.acted`). Con algo en una mano, la libre también cambia: se rasca la cabeza, a la cadera, al pecho.
- **La reacción exagerada, en cuatro tiempos** (`Keys.takeTimes`: ojos que se salen, mandíbula, corazones, dólares): aprieta los ojos y se encoge, ¡fuera!, lo sostiene un segundo y vuelve a su sitio de golpe. Así se le ve
  decir el final de la frase. En un plano de menos de 1,45 s no vuelve: el corte llega con los ojos fuera.
- **Los actores de los planos puestos a mano también están vivos** (`seq`, §31; `Toon3D.setActor`, 27-12): con `seq`, todos heredaban la pose sostenida de quien está de pie, y celebrar, reír, comer o bailar se quedaban
  clavados al medio segundo («You clicked I agree»: dos segundos y medio con el dedo en el botón). Ahora el gesto que es movimiento se mueve, y el que se sostiene cambia de figura: el protagonista y quien habla (`voice`), en
  las palabras fuertes; los demás, a su ritmo. **La cara no se sale de su sitio** (`room`, 3,5–5 cm): el encuadre lo decidió quien compuso el plano, y la cadera compensa lo que se inclina el cuerpo. El gesto que pone el
  guion no cambia, y la mano estirada que toca algo (señalar, dar) se queda en su sitio (`"pin": true` para otros gestos); al señalar, el dedo insiste en cada palabra fuerte (`Body.poke`). Quien tenga que estar quieto
  como una estatua: `"calm": true`, en el actor o en un paso de `seq`.
- **El encuadre no cambia dentro de un plano**: se calcula con las cabezas donde van a estar (`Framing.holdMain`) y con el sitio donde acaban si se acercan.
- **Una sombra:** un óvalo plano debajo de cada persona. En el suelo no cae nada más. Lo redondo lleva dos tonos; una cara plana, uno.
- **Suelos, cielos y paredes lisos:** sin grietas, motas, hojas, alcantarillas ni nubes deshilachadas. Un suelo se reconoce por su color y dos o tres
  líneas, no por su suciedad.
- **Los carteles, enteros** (`Tidy.wholeSigns`): el que quedaría cortado por el borde se corre o encoge con su pizarra hasta caber; si apenas asomaba, se
  quita en ese plano. Nunca encima de una ventana ni de un mueble.
- **Lo que se nombra, se ve, también en marcha** (`Tidy.passBy`): si va andando o montado y la frase nombra una pieza del sitio («you pass a cow»), la pieza
  le espera un poco más adelante, entera, y él pasa por delante. El ensayo avisa si un animal, un coche o alguien que se nombra no llega a verse. Y desde el
  27-12, si un letrero se corta por los lados en cualquier momento del plano (la cámara que se acerca se lo come): se aparta la cámara o se mete el
  letrero hacia el centro.
- **Quien habla en su plano, con la cara arriba** (`Framing.actorUp`, `Stage3D.detailCam`): a un 39 % de la altura, no de media pantalla para abajo. Si se
  les ve enteros con medio suelo vacío debajo, el dibujo se amplía (`actorFill`), salvo que haya un cartel o un pensamiento que se cortaría.
- **Barridos y golpes limpios:** el barrido lleva la imagen corrida y unas rayas claras (ni negras ni amarillas); al sacudirse, la imagen crece lo justo para
  que no asome el borde negro; y en una transición cada escena guarda su propio encuadre hasta que se va.
- **Brazos cruzados de serie** (`Gestures.foldArms`): una mano abierta sobre el otro brazo; la de debajo no se ve. Dos puños delante del pecho eran una guardia.
- **La bandera de dentro** (juzgado, clase) es la de interior, con su peana y la tela caída, y se ve entera. **Bajo el agua**, delante van algas y coral.
- **Caras de serie:** ojos, cejas, gafas y boca tan nítidos como la línea (`Hd.FACE_HD`, `Hd.crisp`); las cejas llevan su tinta; en la cara, una sola sombra a un lado y una franja
  bajo la visera (la luz del reparto va casi de frente, `Cel.castLight`); el llanto son dos chorros con forma; las mujeres llevan las pestañas en la esquina del ojo.
- **Dos suelos nunca a la misma altura** (`FloorCheck`, 27-12): parpadean. Hierba 0,8 cm, caminito 0,95, lo pintado delante 1,2, calzada y acera 1,4 o más; una pieza nueva pegada al suelo, a 3 mm de la de debajo. Las pruebas de
  los sitios lo rechazan y dicen qué dos piezas son.
- **El color que se publica es el que se dibuja** (`run.to709`, 27-12): Remotion entrega BT.601 de rango completo; todo lo que se vuelva a codificar para publicar se CONVIERTE a BT.709, no solo se etiqueta. Al comparar un vídeo
  publicado con un trozo recién dibujado, los colores tienen que coincidir.
- **Letras y pantallas nítidas:** todo lienzo nuevo pasa por `Hd.fine(cv)` justo después de darle sus medidas (se dibuja con las cuentas de siempre) y nunca usa `setTransform`.
- **La gente de alrededor también sostiene la pose** (`Keys.calmly`): cada uno cambia de postura cada 1,5–3,2 s, a su ritmo. En pantalla se mueve quien habla.
- **Entero o fuera:** las manos y lo que lleva, en el plano de cerca (`keepReach`, `zoomSeeing`); el vehículo en marcha, centrado y sin pararse antes del corte (`rideFrame`); el cartel,
  sin nada delante, tampoco una cabeza: en una habitación sube por la pared hasta que se lee (`wholeSigns`). Medio regalo, media moto o medio cartel, nunca.
- **La llamada entrante** (`"call"`) no lo encoge: él a la izquierda, a su tamaño, y el móvil a la derecha. Tras un plano de detalle, el corte a su cara no lleva detrás la pieza que flotaba.
- **Los pies, justo encima del subtítulo**, también en las acciones con mucha gente (`STAGE_FEET`) y en los planos de detalle de alguien (`actorFill`): el sitio que sobre, arriba.
- **Una etiqueta colgada** (precio, fecha) lleva `userData.tag` en su grupo: si el subtítulo le apaga el texto, se va entera.
- **Arriba también hay sitio** (`Upper.ts`, 27-12): en un interior, lo que cuelga del techo es de ese sitio (la lámpara del comedor, los fluorescentes de la oficina, las banderolas del bar, el
  aro de la cancha…) y sale entero o no sale. En un móvil el tercio de arriba era pared vacía. En un sitio nuevo se elige solo, por el nombre y la descripción.
- **Las acciones montadas** (`stages.json`: boda, juicio, parrilla, microondas…), con la gente junta (3 m como mucho de lado a lado) y del tamaño de un plano de dos. `see` dice qué pieza tiene que
  caber entera, porque es de lo que va el chiste; `with`, quién más entra en un plano de dos. Con titular, la gente crece hasta debajo de las letras.
- **Una cosa de cada:** dos carteles, dos altares o dos canastas iguales a la vez, nunca: se queda la de la acción (menos las porterías, que son las del campo).
- **Lo que pone, entero o fuera, también en muebles y pantallas:** la pantalla grande sube hasta que se lee por encima de las cabezas (`Tidy.raiseScreens`); el rótulo pegado a un mueble que queda
  a medias detrás de alguien se quita, salvo que lo nombre la frase; una tarjeta con texto (`userData.tag`) se va entera, no se queda en blanco.
- **Nada le sale de la cabeza a nadie:** en el plano de detalle, el foco, el palo o la planta que asoma justo por detrás de la cabeza no se dibuja; y a quien el borde corta por la mitad, tampoco.
- **La cara, al público** (`Cheat.ts`, 27-12; también en los planos con la cámara puesta a mano): quien habla con otro no se dibuja de perfil puro. El cuerpo mira al otro, la cara se queda a tres
  cuartos (como mucho a 51° de la cámara) y los ojos se van hacia él. Sale solo, sea cual sea el `ry` del actor: al componer un plano no hace falta torcer a nadie. De espaldas (más de 118°) sigue de espaldas;
  si se lleva algo a la cara, gira desde la cintura con las manos; en un beso o un susurro, nada. Los mechones del mapache apuntan hacia la nuca cuando se le ve de lado.
- **Una lámpara no quema nada** (`Cel.ts`): ni el cartel que tiene detrás ni una calva. Y un resplandor (`Pieces14.halo`, `noLine`) no cambia la línea de lo que hay detrás.
- **El subtítulo y un texto, nunca uno encima de otro:** la matrícula o la etiqueta que el subtítulo pisa más de la mitad se queda sin letras en ese plano (en los planos a mano, lo escrito con `inked`).
  El corazón o el «!» del ánimo cambian de lado si taparían un cartel, y la tele de al lado (`tv`) sale entera con su texto.
- **La fiesta apaga el sitio, no a la gente** (`ClayDepth.dusk`): con `"lights": "party"` o en un concierto se oscurecen paredes, suelo y público, y los personajes conservan su color; las bombillas, la
  pantalla y los focos siguen encendidos.
- **Un beso es un beso:** en la boda (`stages.json`, `at` del paso: quién cambia de sitio en ese momento) la novia se pega a él y se abrazan los dos con los ojos cerrados. Con algo en la mano, el susto no se
  hace llevándose las manos a la cara (el micro acababa en el ojo).
- **Cada suelo con su color:** 42 sitios (casino, plató, karaoke, almacén…) lo tenían blanco por error. Y en una sala de paredes oscuras, el techo es oscuro.
- **El grupo, entero** (`Crowd3D`, 27-12): a cada uno del grupo (`"crowd": "stare:8"`) se le busca sitio con la misma cámara del plano y con la cabeza entera dentro del cuadro; quien no cabe no sale. `lineup` (la
  rueda) es de tres: él y uno a cada lado, y el cuadro se abre hasta ellos. `lift` (en volandas) lo lleva la gente en sus manos, tumbado a lo ancho y de cara al público. A la mesa siguen todos los que se ven, también a
  quien él tapa a medias. Lo que cuelga del techo y lo de delante esquivan también al grupo.
- **La ropa, limpia** (`Suits`, `Hats`, `Hair`): debajo de un traje, una bata o una chaqueta de oficio no se dibuja la ropa de calle, los botones van en la tela y el bajo es del color de la prenda. Con un gorro
  puesto no asoma nada: ni moño, ni orejas, ni la gorra de antes, y la visera queda por encima de los ojos. Las piezas pequeñas (botones, tiradores) no se hacen sombra a sí mismas.
- **Un cristal son sus reflejos, no un velo:** el casco, el parabrisas, la burbuja o el mostrador llevan un borde y un par de brillos nítidos. Un velo del 12 % ya deja gris la cara de detrás.
- **Lo que monta o empuja, entero** (`Framing`): el coche, la moto, el carro o el cochecito caben en el cuadro también cuando anda, y si anda hacia algo que se nombra, caben los dos.
- **Las reacciones exageradas, dibujadas:** la boca que se cae (`jaw_drop`) tiene sus dos filas de dientes, su lengua y su mentón del color de su barba, su piel o su hocico, y las manos bajan de la cara. En primera
  persona, la mano que no hace nada no sale, y andando se ven los puños.
- **Cada ánimo anda y corre a su manera** (`Gait.WALKS`/`RUNS` las piernas, `Pace.WAYS` de cintura para arriba, 27-12): el `mood` del tramo decide el paso, así que se escribe pensando en cómo entra. Contento, con bote
  doble y los brazos abiertos; chulo, pecho fuera y zancada larga; enfadado, a pisotones y deprisa; triste, arrastrando los pies; asustado, de puntillas con las manos juntas y mirando a los lados; fumado, flotando; el malo,
  acechando y frotándose las manos. Vale igual para un actor con `seq` (`mood` en el paso de `walk` o `run`). Dos que andan en el mismo tramo van a la misma velocidad, cada uno con lo suyo. Quien llega a su sitio (`path`) **frena**: corriendo, con los talones por delante y el cuerpo atrás.
- **Las pisadas, cuando el pie toca** (`sfx.step_times`): el sonido lleva la misma velocidad y los mismos pasos que el dibujo (`STEP_MOOD` = `v` y `k` de `Gait.ts`; si cambia uno, el otro), y pisa más fuerte el enfadado y casi
  nada el que va de puntillas. El polvo sale de la pisada y se queda donde nace: corriendo siempre, andando solo a pisotones.
- **Lo que cuelga de la mano no se mete en el suelo** (`Carry.ts`): bolsas, maleta, cubo, escoba o palo de golf van por encima al andar y se apoyan al pararse; lo pesado ladea el cuerpo al otro lado, y el paraguas va por
  encima de la cabeza. El móvil, la tarjeta y el micro van derechos y de cara al público (`Toon3D.WALK_UP`), no tumbados.
- **Para programar:** todo lo de esta sección va con `has("clean_frame")`. Lo que depende de la escena (`setClean`, ángulo, plano ancho) se
  pone al empezar a DIBUJARLA (`mine()`), no solo al montarla: en una transición hay dos a la vez. Una pieza del sitio que se vaya a correr tiene que fundirse
  con su propio grupo (`mergeStatic`). Una pieza que se vaya a
  esconder o mover por partes lleva `userData.parts` (cada grupo hijo, por su lado) y se comprueba con `stuck(o)`: lo fundido con el resto no desaparece. Una pieza torneada se escribe con pocos puntos y `fineTurn` la redondea; si es
  hueca y se ve por dentro, `insideOut`. El alambre (carro, rejilla, jaula) lleva `userData.thin`. `homeSigns` devuelve cada cartel a su sitio al
  empezar cada fotograma: el resultado no puede depender de qué fotograma se dibujó antes. Y lo que se decide para el plano entero, con `PRE_CAM`.

## 31. La cámara puesta a mano y los planos largos en los que pasan cosas (26-12-2026, noche: recreaciones de los dos vídeos que mandó Luis, la fila y la novia del compañero de piso)

Los virales que manda Luis no llevan la cámara de siempre: cenital sobre la gente, a ras de suelo, por encima del hombro, la casa cortada como una casa de
muñecas, cuatro saltos en un segundo y medio. Para eso hay una manera nueva de montar un plano. Ejemplos completos: `episodes/2026-12-27-the-quarter-01-en.json`
(52 planos cortos) y `episodes/2026-12-27-the-roommate-girlfriend-01-en.json` (15 largos), con sus sitios `toon_qt*` y `toon_gh*`.

- **La pieza `plano` del sitio es la cámara**: `["plano", x, z, giro, {"focus": true, "y": 1.2, "pitch": 0.05, "d": 5}]` mira a ese punto desde `d` metros (`pitch` positivo = desde
  arriba). Se ven `d × 0,205` m a cada lado: quien esté más lejos sale cortado. `"to": {…}, "T": 1.2` la mueve; `"cuts": [{"t": 0.4, …}]` salta dentro del mismo plano; `"still": true`, clavada.
  En el beat, `"insert": "plano"` y `"nudge": false`. El validador exige las dos cosas juntas. En esos sitios nada se recoloca solo: cada pieza se queda donde la pones.
- **Todo el mundo va como pieza del sitio**, el protagonista también: `["actor", x, z, giro, {"who": "hero", "pose": …, "mood": …}]`. Quien habla lleva `"voice": "main"` o su nombre y mueve la boca con la
  voz de verdad; además tiene que estar como mascota del beat para que la voz sepa quién es. `"seq": [{"t": 0, "pose": …}, {"t": 0.8, "pose": …, "to": [x, z]}]`: lo que hace en cada momento (gesto,
  cara, objeto, `take`, andar a otro sitio).
- **Un plano largo cambia por dentro**: `"marks": ["wall", "floor"]` en el beat son palabras de la frase, y el sitio las usa como tiempos (`"m0"`, `"m1+0.2"`): el golpe, el gesto o la tele que se
  apaga caen justo cuando la voz lo dice. Cada marca cuenta como un plano más para el control de «cada frase, su plano».
- **Sin titular** en estos planos: basta el subtítulo de 2–3 palabras (el titular, solo en el primer fotograma y donde haga falta leer algo). Con `captions: none`, titular obligatorio.
- **`"end_hold": 1.3`** en el episodio: la última imagen se queda ese rato después de la última palabra (la llamada a mandárselo a alguien no daba tiempo a leerla). No con final en bucle.
- **Gestos nuevos**: `crawl` (a gatas, buscando) y `kick` (patada, da a los 0,3 s). **En la mano**: `spade` (pala de jardín, con `pose: "use"` cava de verdad y suena) y `quarter` (moneda); en la
  gorra, `hat: "quarter"` (la moneda pegada). Quien cava lleva el mismo `ph` que su tierra (`dirt_spray`).
- **Piezas nuevas** (`Pieces13.ts`, `Pieces14.ts`): calle con acera, parquímetro, hoyos, ciudad y Ohio desde arriba, pozo en corte hasta el centro de la Tierra, canguro, surtidor de petróleo, montaña de
  vasos de 10 mm; casa de muñecas de dos cuartos que tiembla (`bang`), letras que atraviesan la pared (`wave_words`), tele que se apaga sola, escarcha, cosas que flotan, contrato, puerta que
  revienta, cama con dosel que flota, platos que se friegan solos. Todas suenan solas.
- **Corte seco entre escenas** en estas recreaciones (`"hard_cut": true` en cada escena): los originales van a corte, y la cortinilla se comía medio segundo del chiste. Es la excepción; en los
  demás vídeos siguen las transiciones dibujadas.
- **Las cosas también hablan con su voz**: en `channel.json`, `humor.family.<nombre>` con `"piece": true` (el canguro, `roo`), la pieza del sitio con `"voice": "<nombre>"` y su frase en `says`.
- **Detalles que solo se vieron en movimiento**: la acción narrada empieza dentro del plano («you close the door» se ve cerrar, no una puerta ya cerrada: `burst_door` con `"shut"`); lo que
  alguien lleva en un plano lo lleva desde el principio; quien va metido en una cama o a gatas con falda, `"legs": false`; en todos los planos de la misma noche, la misma luz (`"auto_hour": false`
  si el sitio ya lleva la suya); los letreros del sitio, fuera de la franja de los subtítulos.
- **Con la pantalla limpia (§30)**: lo que queda más de 1,2 m por detrás del punto al que mira la cámara se dibuja como fondo, más claro y con línea fina. Si ahí está la historia (el petróleo,
  la excavadora), `"depth": 4` en `plano` dice cuántos metros siguen siendo historia (`90` = todo: un mapa, el corte de la Tierra); y a una pieza enorme que es la historia, `"story": true` (el
  tiranosaurio), que le da la línea negra. La llamada final («send this to…») lleva `"title": true`: se lee sin sonido.
- **Margaret, la fantasma** (`who: "margaret"`, voz en `channel.json`): como pieza lleva `"ghost": true` (flota y acaba en cola). Pendiente de que Luis la vea antes de usarla en otro vídeo.

## 32. Apuros que le pasan a cualquiera: los nueve vídeos del 27-12-2026 (noche del 26 al 27)

Casi todo lo que ha pasado de 1.400 visitas en Instagram es un apuro que ha vivido quien lo mira; las «cosas de mapache» se quedan en 150–220. Los nueve del 27 salen de ahí: le escriben mal el nombre
en el café, despedirse de sus padres en el Medio Oeste, «¿sigues ahí?», las bolsas en un solo viaje, qué cara pones mientras te cantan el cumpleaños, aparcar con gente mirando, fingir una llamada, entrar en
la cocina y no saber a qué, y contestar «igualmente» al camarero. Todos con la cámara puesta a mano (§31), 16–23 planos y 40–48 s. Buenos modelos para copiar: `the-midwest-goodbye`, `why-am-i-in-the-kitchen`, `you-too`.

- **Cómo se escriben:** la primera frase es el apuro tal cual pasa, sin nada raro; desde la segunda el mundo se lo toma en serio, y cada paso es consecuencia del anterior (contesta «igualmente» → el camarero se
  sienta y se come su comida → el piloto disfruta del vuelo → la cabina está vacía → el hospital). El remate vuelve al principio (bucle) o lo dice otro.
- **Un segundo chiste que la voz no menciona:** en la cocina el agua sube en cada plano, hasta la barca de rescate, y él no dice nada. Es lo que se comenta. Uno por vídeo como mucho.
- **Cada cosa que habla, con su voz:** la tele (`tv`) y el ciervo (`deer`) van en `channel.json → humor.family` con `"piece": true`.
- **La voz buena se pide UNA vez por personaje, no por turno** (`engine/dialogue.py`): el de la moneda gastaba 20 peticiones y la cuota da unas 10 al día. Cada personaje dice todas sus frases seguidas y el
  alineador las corta. Y se puede grabar ANTES del render: `gh workflow run voz.yml -f episodes="episodes/a.json episodes/b.json"` (en Rocco, `motor-voz.yml`; `-f key=pruebas` para las pruebas). La vista
  previa animada y el render usan esa misma toma mientras no cambie el texto.
- **La vista previa animada** dibuja en un solo navegador (`--procs 1`): con dos, el sistema se quedaba sin memoria y mataba uno a mitad del vídeo. Unos 25 minutos por vídeo de 40 s.
- **Quien va como pieza del sitio (`actor`) admite además:** `"dress": {"hood": "#d6262e", "cap": "#ffd23a"}` (cambia los colores de su ropa: camarero, piloto, cocinera), `"load": {"n": 9, "teeth": true}`
  (racimos de bolsas en los dos brazos y otra en los dientes, con `pose: "loaded"`), `"lead": 1` (el primer gesto ya empezado en el fotograma 0), `"take": "frozen|steam|eyes_pop|heart_eyes"`.
- **Gestos nuevos:** `raise_hand` (como en clase), `touch` (rodilla en tierra, toca el suelo con un dedo y lo aparta), `loaded` (los brazos caídos por el peso) y `sit` con `"slap": s` (palmada en las rodillas).
  **Gorros:** `plu` (la pegatina de la fruta en la frente), `leaf` (hoja de lechuga), `shako` (banda de música). **En la mano:** `trumpet` (con `pose: "drink"` la toca), `cup_broccoli`, `lunch_broccoli`, `bbq_fork`.
  El mando de la tele se usa con `pose: "use"`, no con `point`.
- **Piezas nuevas** (`Pieces15.ts`, `Pieces16.ts`, `Pieces17.ts`): café con su barra y su pizarra, vaso con nombre que se escribe solo (`name_cup`), frutería con riego (`produce_stand`, `mist_spray`), mesa
  con mantel (`dine_table`; `drop: 0`, de madera), casa con porche que se abre (`front_porch`), coche por dentro visto desde el asiento de al lado (`car_side`) y de frente con quien conduce (`car_face`; `tow`, grúa),
  tele con cara (`tv_pal`), sol enorme con barra de brillo (`big_sun`), maletero lleno o con la leche y su halo (`open_trunk`), Everest en el jardín (`everest_drive`), bloque de hielo (`ice_block`), mano con los
  dedos morados (`purple_hand`), cámara del timbre (`bell_cam`), tarta con vela que se gasta (`bday_cake`), banda que revienta la pared (`wall_burst`, `band_drum`), calendario de un año (`year_flip`), ventana en la
  que se hace de noche (`sun_window`), calle desde arriba con el coche que aparca (`park_street`, `park_car`), radio del coche (`radio_dash`), jurado (`judge_desk`, `score_paddle`), pasillo de supermercado
  (`aisle_wall`), fila de avión o de cine (`seat_row`), torre Eiffel de día (`eiffel_tower`), quesería, conversación en un móvil enorme (`chat_phone`), habitación que se inunda (`flood_water`, `lv` = altura del
  agua), cocina con el fregadero que rebosa (`flood_kitchen`), dentro de la nevera (`fridge_pov`), pez que se encoge de aletas (`gold_fish`), lancha, sofá que flota, casa llena de agua, cabina vacía
  (`empty_cockpit`), puertas con CLOSED, ciudad ardiendo a lo lejos y carretera a toda velocidad. Letras de golpe: `wave_words` con `"row": true`.
- **La segunda mirada:** antes de mandar una vista previa se saca una hoja del vídeo entero (un fotograma cada 0,7 s) y se pregunta plano a plano: ¿se sabe qué es cada cosa en un segundo? (la puerta del avión era un
  panel gris; el vaso, un bote negro), ¿a quién recuerda este personaje? (nada de Mario), ¿sale alguien donde aún no toca?, ¿hay media cara en el borde?, ¿se lee el cartel entero hasta el final del plano? Lo que se
  corrige después de dibujarla se vuelve a dibujar solo en esos fotogramas (`remotion render --frames=a-b`) y se cose en su sitio.
- **Vaso de agua en la mano:** `prop: "glass_water"` (`cup` es el vaso rojo de fiesta). **Libro negro** (Biblia, entierro): `black_book`. **Cartel del pasillo** más bajo: `"sy": 3.0` en `aisle_wall`.
- **Para programar una pieza de estas:** `own()` ya coloca el grupo a su altura `y`: dentro no se vuelve a usar `o.y` (el agua y lo que flota salían al doble de altura); otra altura, otro nombre (`lv`, `up`, `by`).
  Los colores llegan en número: para el lienzo, `css(o.fg, "#1d1d22")`. En `cut`, el tercer valor de cada punto es el redondeo de la esquina, no la z. Un torno con pocos puntos se abomba: paredes rectas, 9 puntos.

## 33. Un vídeo está listo para lanzar cuando… (27-12-2026: doce vídeos aprobados y ninguno se publicaba solo)
- **Tiene su ficha** (`episodes/releases/<id>.json`: título, textos de las tres redes y etiquetas) en el MISMO commit que el guion y la hoja aprobada. El flujo la busca en
  el primer minuto y, si falta o no cumple, para antes de renderizar. El tipo de título del experimento (`exp.title`) dice lo que el título es de verdad.
- **El día está apuntado** en `episodes/_lote.json` con la hora de cada vídeo (`launched` con texto si se lanza a mano): de ahí sale qué conjunto de etiquetas toca.
- **Las voces caben en el cupo:** 3 peticiones por minuto y 10 al día por modelo y clave; una petición por personaje. El que más voces lleva, el primero o con la otra clave.
- **Si Luis no ha dicho que sí,** se le recuerda la hora límite de cada uno; un render son 25–40 minutos.


## 34. Físicas: lo que se golpea, se cae y se agarra se toca de verdad (27-12-2026, Luis: «tiene que verse como un mundo real y que las acciones se vean realistas»; automático)
Sale solo; no hay que escribir nada nuevo en el guion. Las cuentas están en `Contact.ts`.
- **Chutar** (`"pose": "kick"` con `prop`): el objeto espera en el suelo, sale volando con la patada y bota. Con alguien al lado le da, rebota y rueda hasta pararse.
- **A quien le dan, le mueve**: con puñetazo, empujón, algo lanzado o algo chutado, el otro da el respingo cuando le llega, aunque el guion le tenga de pie, hablando o señalando, y se va hacia atrás.
  Si no quieres que reaccione, escríbele una postura de recibir (`cover`, `fall`) o de estar a lo suyo sentado o tumbado.
- **Lanzar y chutar a alguien**: se apartan solos hasta 1,42 m.
- **Lluvia de objetos** (`drop`): tres le caen en la cabeza y salen rebotados; lo demás, alrededor. Chocan con los muebles bajos del sitio. Los billetes planean.
- **Caerse con algo en la mano** (`"pose": "fall"` con `prop`): sale por los aires y le aterriza encima.
- **Romper** (`smash`) con `"pose": "punch"` y sin nadie al lado: le da de verdad con el puño, justo cuando se rompe.
- **Dar** (`give`): cuando el otro ya lo tiene, retira la mano. **Tirar** (`pull`) los dos: agarrados de las manos.
- **Puertas** (Luis: «que se vea cómo la mano contacta y tira»): `"door": "swing"` con `"pose": "open_door"` o andando hacia ella: se pone del lado del pomo, lo agarra, tira y la hoja se abre hacia la cámara; lo que estorbe delante de la puerta se quita.
  En un sitio con la cámara puesta a mano, quien hace `open_door` va a 0,5–0,9 m del pomo de la puerta (`burst_door`, `door`, `front_porch`): la mano va sola hasta él y lo sigue. Más lejos no llega: la mano no toca nada.
- **Cerrar una puerta**: `"door": "close"` con `"pose": "open_door"`: empieza entornada, la empuja con la mano en el pomo y da el portazo a los 0,8 s. Para «you close / shut / slam the door».
- **Martillear** (`"pose": "hammer"`, solo en plano): sale un tocón con su tabla, y la cabeza del martillo da en el clavo se incline como se incline el cuerpo; tres golpes lo hunden y el siguiente clavo sale al lado. Con la cámara puesta a mano, pon tú lo que golpea en `Contact.BENCH` (62 cm a su lado, 60 cm delante, 76 cm de alto).
- **Sentarse se ve** (automático): con `"pose": "sit"` y «you sit down / take a seat», empieza de pie, baja hasta la silla con los pies quietos y se queda sentado. Levantarse, igual: apoya las manos en las rodillas y la silla no se mueve.
- **Escaleras** (automático): con `walk` o `run` y «up / down the stairs», «go upstairs / downstairs», sale una escalera y pisa cada peldaño, con su sonido; con `run`, deprisa. A mano, `"pose": "climb"`, o `"does": "stairs_up|stairs_down"` en la mascota. Con `path`, `ride` o un sitio que ya tiene escalera, no se pone.
- **Coger de un mueble** (automático): `"pose": "grab"` con `prop`, sin nadie al lado, y «off / from the table, counter, desk…»: el objeto espera encima de una mesa o un mostrador y lo coge de ahí. A mano, `"does": "from_table|from_counter"`.
- **Empujar a alguien**: después del empujón baja los brazos.
- **Coche por dentro** (`car_side`): con `trays`, las fuentes van apiladas a un lado con su cinta escrita; sin ellas, café y palanca. Nada de bloques sin forma detrás del subtítulo.

- **Los brazos, por fuera del cuerpo** (27-12-2026, Luis: «hay veces que los brazos de los personajes atraviesan a la persona y eso no puede ser»): `Clear.ts`, en todos los personajes, cada fotograma. Con la postura ya puesta, codo, antebrazo y mano que caen dentro del tronco salen a la superficie, y un brazo que cruza por encima del otro se apoya en él. Al pasar de un gesto a otro la mano rodea el cuerpo (`Gestures.through`). Un gesto nuevo se mide con `node tools/arm_through.mjs earl` (y `rocco`): 0 gestos con el brazo dentro. **Rehecho el 28-12: ver §43.**

## 35. Réplicas con un cambio, y las piezas de los doce vídeos del 28-12-2026 (27-12, Luis: «vídeos parecidos pero cambiando ciertos detalles, para ver si ha sido los vídeos o ha sido suerte»)
- **Una réplica copia la construcción y cambia el tema.** Se mantiene lo que pudo hacer que funcionara (cómo abre, cuántas vueltas da, el tipo de final, la duración, la hora y las redes) y cambia todo lo
  que se ve y se cuenta: sitio, objeto, chistes y personajes. El episodio lo dice en `"replica_of": "<id del original>"` y en `experiment` qué se queda y qué cambia. El veredicto se escribe ANTES de publicar
  (cuántos de cuántos tienen que pasar de qué cifra para decir que fue el vídeo y no la suerte) y se lee a los dos días.
- **Redes por vídeo:** `"nets": ["instagram"]` en el episodio = solo esas (como mucho cuatro al día por canal en TikTok). La ficha lleva igual los textos de las tres.
- **Título `everyone`:** alguien que todo el mundo tiene, con every o your y sin pregunta («Every Dad Asleep In Front Of The TV»).
- **Las vistas previas se hacen en GitHub, todas a la vez:** `gh workflow run previas.yml --ref main -f episodes="<id> <id>" -f ref=<rama> -f que=fotos|video|todo|pruebas` (en ORYNAX, `motor-previas.yml`). Una
  máquina por episodio; lo que sale queda en la rama `previas`, en `<id>/`: `hoja.jpg` (un fotograma de cada plano), `ensayo.txt` y `previa.mp4`. En local, `scripts/dev/fotos.py episodes/<id>.json --planos "2.3:.2/.8"`.
- **Voz guardada con el modelo de reserva:** vale para la vista previa; el render vuelve a pedir la buena y solo si no hay cupo sale con la guardada (`run.better_voice`).
- **Dormido de verdad:** `"asleep": true` en un actor: ojos cerrados desde el primer fotograma, ronca con la boca y las manos descansan en la barriga (`Belly.restArms`).
- **Gestos nuevos:** `shush` (dedo en los labios), `cheek` (pellizco o caricia en la cara del otro: `touch` se agacha hasta el suelo), `hold_up` (enseña en alto lo que lleva) y `cough` (tose tapándose).
  **Quemado por el sol:** `"sunburn": true`. **Gorros:** `sailor`, `surgeon`, `shower`, `fire`, `hard`, `ninja`.
  **En la mano:** `wife_page`, `last_page`, `bath_brush`, `whole_pizza` (con las dos manos por debajo), `cruise_fork`, `good_shampoo`, `hotel_shampoo`, `job_duck`, `duck_trophy`, `key_ring`, `shoes`, `plug_end`,
  `sand_shovel`, `tiny_knife`, `lunch_kevin`, `phone_cookies`, `phone_terms`.
- **Piezas nuevas** (`Pieces18.ts` a `Pieces22.ts`): brazos que entran por el borde (`arm_in`: `a` hacia dónde apunta, `to` qué hace la mano, `look` manga y piel), pizza que se corta (`pizza_pan`: `a` grados según la
  palabra, `knife`, `slide`, `glory`), condiciones de uso en papel de váter y en montaña (`terms_page`, `terms_roll`, `page_mountain`), caballo (`horse`), barco y balsa de galleta (`cookie_ship`, `cookie_raft`,
  `wave_sea`), sillón de padre con telarañas (`recliner`, `webs`), tele con barcos (`boat_tv`), mando gigante (`tv_remote_big`), ojo de cerca y escáner (`big_eye`, `brain_scan`, `brain_cap`), plato de pasta, carretilla
  y puerta atascada (`pasta_plate`, `food_barrow`, `stuck_door`), camión de bomberos a la mesa (`truck_guest`), albóndigas que se cuentan (`meatball_grid`), perro grande y su familia (`big_dog`, `dog_family`), toro
  mecánico y toro de verdad (`mech_bull` con `rider`, `real_bull`), lavado de coches (`car_wash`), cañón (`canyon`), día y noche a saltos (`day_night`), tejado y techo roto (`bar_roof`, `ceiling_hole`), casa que duerme
  y oídos (`sleepy_house`, `peekers`), escalera que grita (`scream_stair`), retrato (`portrait_frame`), llaves (`key_wreath`, `jingle`), nieve de migas (`snowfall`, `snack_cloud`), furgoneta por delante, por dentro y
  por fuera (`van_front`, `van_bench`, `family_van`), espejo (`mirror_eyes`), litera (`bunk_big`), autobús que sube con globos (`town_bus`, `balloon_ropes`), atril, sombrero que cae y polvo al aterrizar (`lectern`,
  `hat_drop`, `land_dust`), playa (`seagull`, `sand_hospital`, `tide`, `surf_wave`, `sand_bucket`, `nose_crab`, `flip_flops`), noticiario (`news_bar`), trineo de maleta (`suitcase_sled`), pato con traje (`suit_duck`),
  gala (`gala_stage`, `gala_table`) y edificio sin ventanas (`blank_building`).
- **Coche por dentro:** quien va sentado lleva `"legs": false` (ahora también el protagonista) y una fila de respaldos por delante (`van_bench` con `"heads": false`): sin ella parecen flotar. Los carteles del
  exterior (motel, calle) van en todos los planos de esa escena, no en uno sí y en otro no.
- **Tiznado** (`take: "burnt"`): lo que trae en las manos también se ennegrece, menos la pizza recién hecha.
- **Abrazo:** los dos de lado enseñan la nuca. Uno, de pie y casi de frente (`stand`), y el otro le abraza (`hug` con `pair` y `ry` ±1,2): se ve una cara.
- **Lo que se aprendió mirando las hojas:** los rayos de «tesoro» van POR DETRÁS de la gente (por delante la dejan amarilla). Unas letras en fila (`wave_words` con `row`) ocupan 0,9 × `size` × letras y el plano enseña
  0,41 × distancia: si no caben, se ven partidas. Lo que se enseña en la mano va lejos del borde y sin nadie delante. Un agujero en el suelo solo se entiende desde arriba (`pitch` ≥ 0,4). Lo que alguien lleva se
  lleva con las manos (`prop`), nunca flotando a la altura del pecho; el humo y el vapor, a los lados: por delante tapan la cara. Números y letras pintados sobre un cielo lejano salen pálidos si no llevan
  una chapa maciza detrás. El rótulo del informativo (`news_bar`), por encima del subtítulo y de 1,3 m de ancho a 4,5 m de la cámara.

## 36. Sentados y animales que actúan (27-12-2026, noche, Luis: «sí» a que los animales y los sentados también actúen; automático)
- **Quien está sentado cambia de postura** igual que quien está de pie: aguanta y, en la palabra fuerte, pasa a otra que le va a su ánimo (`Attitudes.SEATS`, y por cuáles pasa cada ánimo en `SEAT_TURNS`): echado hacia delante, la barbilla
  en el puño, la cabeza entre las manos, las yemas juntas, el tobillo en la rodilla… La primera es siempre la de su ánimo (`Gestures.WHOLE.sit`): un plano puesto a mano empieza como lo compusieron. Vale para todos: protagonista,
  acompañante, gente del sitio y actores de `setActor`. Postura nueva: una línea en `SEATS` (`joint` si necesita las dos manos, `wide` si abre los codos o las piernas: solo sale con sitio a los lados; `f` si la mano va en la cara).
- **No cambian:** quien lleva `"calm": true`, el dormido (`asleep`), el de la barriga llena (`belly`), el que come a la mesa (`nib`) y quien lleva algo con las dos manos (volante, cubo de palomitas grande). Con algo en una mano, actúa la otra.
  Aburrido y sin nada en la mano se va durmiendo y se despierta de golpe, cada uno a su compás.
- **Con falda** la tela se dobla en el asiento y se apoya en el regazo hasta la rodilla (`Skirt.ts`), y las piernas se cruzan rodilla sobre rodilla, no con el tobillo en la rodilla (`Gestures.overLeg`).
- **Las manos, encima del pantalón:** una mano en el muslo se pone con `Gestures.onLap` (mide lo gorda que es la pierna, dobla la muñeca y asienta la palma), nunca con coordenadas a ojo. Al ir de una postura a otra pasa por encima (`offLap`).
- **En un plano puesto a mano, la cara no se va de su sitio** (`Body.sitTight`): como mucho 5 cm a los lados y 10 hacia delante. Lo que se le ponga delante (una tarjeta, una bandeja) va a más de 20 cm de la cara.
- **Cada ánimo cambia a su paso** (`Body.PACE_OF`, también de pie): el triste se arrastra, el colocado flota, el asustado salta.
- **Los animales se quedan quietos y, de golpe, cambian** (`Beast.ts`): giran la cabeza, la ladean, levantan las orejas, a veces con la palabra más fuerte; cada especie a su manera (`calm`, `curious`, `bird`, `stern`), y dos iguales nunca a la
  vez. **Pieza de animal nueva:** al final, `acts(k, cabeza, { nose: "x" | "z", temper, ears: [izquierda, derecha], tail, neck })`, y su vaivén de siempre multiplicado por `still()`. Los que siguen al protagonista con `turnsTo` ya actúan solos.

## 37. Planos a mano mirados a tira: lo que se repite (27-12, Luis: «ve fotograma y mejora los vídeos y vuelve a hacerlos»)
Antes de enseñar una vista previa, tira de 2–3 fotogramas por segundo de TODO el vídeo y repasar esto:
- **El tercio de arriba no va vacío.** En los interiores se cuelga lo de esa historia con `wall_art` (dibujos en `WallHand.ts`: `frame`, `neon`, `flags`, `bulbs`, `shelf`, `poster`, `stitch`, `hang`, `kid`, `clock`…), y mejor si es
  otro chiste: en las fotos de Rocco sale siempre el mismo sofá, papá está dormido en su boda, Earl engorda de foto en foto. A 3 m del foco se ven de −1,4 a 1,4 m; la altura buena, 2,5–3,6 m. En la portada, sin letras detrás del titular.
  `"at": "m0"` hace que aparezca en su palabra. Con algo colgado a mano que no pega con lo automático, `"walls": false` en el sitio.
- **Mostradores macizos** (`bar_front`, `kind` bar | desk | belt): con una tabla delante de quien está de pie se le ven las piernas por debajo.
- **Un plano de más de 2,5 s lleva un corte** en su palabra: `cuts: [{"t": "m0", "x", "y", "z", "d"}]` en `plano` (se puede juntar con `to`: se mueve hasta el corte). A la cara de quien habla o a la reacción; el corte entra a la altura de la cabeza, no más arriba.
- **Lo que se menciona pequeño se ve pequeño** (el bote diminuto, en una mano), y lo que se desplaza, se desplaza de verdad: `"go": [dx, dy, dz, T, cuándo]` en cualquier pieza de Pieces15+ (los pilotos y sus maletas bajan juntos).
- **La misma habitación, igual en todos los planos**: mismo color, mismas fotos y mismas ventanas.
- Las piezas que reciben `y` lo cuentan UNA vez: `own` ya sube el grupo (`test_segunda_vuelta_28dic`).
- **Nada va a render hasta que Luis ha visto las vistas previas** (27-12, 19:28). Lo que falte por grabar se deja en el lote con `"espera": true`: se graba la voz y no se lanza.

## 38. Planos puestos a mano: caras enteras, bocas a la vista y letras sin aplastar (27-12-2026, noche, visto en los vídeos del 28 ya terminados; automático)
- **Nadie con media cara por el borde** (`Framing.handFaces`). Con `insert: "plano"` no lo miraba nadie: en 19 vídeos había 131 caras partidas, muchas del protagonista. Ahora, una vez por plano y mirando siete momentos: los que están de pie y
  sueltos se juntan un poco (como mucho medio radio de cabeza, unos 35 cm), el cuadro se corre (hasta 0,28 de media pantalla) y, si aún falta, se abre (hasta 1,18). Nadie que cupiera sale peor, ningún letrero entero se corta, y al abrir
  los pies no se mueven de su sitio (no aparece más suelo). Es igual de principio a fin del plano; con `cuts`, cada trozo se encuadra por su cuenta. No toca a quien cruza (`go`, `gox`) ni a quien asoma a propósito menos
  de media cara, y a nadie se le junta si con eso tapa otra cara o un cartel (`Sight.ts`).
- **`"fixed": true`** en un actor lo deja clavado donde se puso. Clavados ya van: sentado, de rodillas, tumbado, tirando o empujando, abrazando, con `pair`, `load`, `turn` o girado. Lo que un actor lleva puesto como pieza aparte (unas chanclas,
  una pegatina) se mueve con él si está a menos de 30 cm y mide menos de 90.
- **Aun así, al componer:** en vertical caben dos cabezas a 5,5 m y tres a 6,5 si van a 0,7 m una de otra (a 1 m, no caben). El ensayo avisa de las caras que sigan cortadas (`cara de hero cortada`): eso se arregla en el sitio.
- **Ningún rótulo delante de una boca** (`Framing.chinsFree`). Un letrero suelto y plano (`news_bar`, una tarjeta) que quede entre la cámara y una cara baja hasta la barbilla y, si no cabe encima del subtítulo, encoge.
  `news_bar` es una sola barra con LIVE a la izquierda y el titular en dos renglones.
- **Nada del sitio delante de la boca del protagonista** más de un segundo cuando su cara es el chiste (la vela de la tarta mientras sonreía, 27-12): el ensayo lo avisa (`le tapa la boca al protagonista`). La cosa va a un lado o más baja.
- **Las letras no se aplastan** (`Hd.ts`): un texto que no cabe a lo ancho ya no se estrecha hasta la mitad; se reparte entre estrecharlo (como mucho una cuarta parte) y hacerlo más pequeño. Vale para todo lo que se pinta con `fillText`.
  Si un cartel importa, texto corto o en dos renglones.
- **El ensayo ya mide a los actores de los planos a mano** (antes solo a los del carril normal): caras cortadas, cuerpos metidos en muebles y bocas tapadas. `node tools/fotos.mjs lista.json salida/` saca de una vez los fotogramas que se le pidan
  de muchos vídeos.

## 39. A quién mira cada uno (28-12-2026; automático en los planos puestos a mano)
- **Antes** todos los actores de un plano a mano miraban al público, aunque estuvieran hablando entre ellos: la abuela hablaba y los bomberos, de frente. Una serie se entiende por los ojos.
- **Ahora lo pone solo** (`EyeLine.ts`, dentro de `Cheat.faceAudience`): quien está en el plano y **habla** (`voice`) se lleva las miradas de los demás, cada uno con su retraso; él mira al protagonista (o al más cercano) y, tras una
  palabra fuerte, al público. Si lo cuenta **el narrador**, los demás miran al protagonista a ratos, cada uno a su compás; él, menos rato, al que tiene cerca. Dos solos se miran entre ellos.
- **Quien escucha reacciona** a las palabras fuertes del que habla (`reacts`), según su cara: contento, neutro o chulo, asiente; enfadado o con asco, niega; asustado, triste o de piedra, se echa atrás; confundido, ladea la cabeza; aburrido,
  nada (ese es el chiste). Con tres o más, a cada palabra reacciona la mitad. A la voz del narrador no se le asiente: no está en el plano.
- **Cuando el otro acaba de hablar, el protagonista mira al público** algo más de un segundo, sin decir nada («¿lo habéis oído?»), y luego vuelve a lo suyo.
- Van los ojos y, detrás, la cabeza (como mucho 24°, y sin que la cara se aparte más de 38° del público: nunca de perfil), con un parpadeo al volverse. Con una mano en la cara, solo los ojos.
- **No toca** a quien duerme, lleva `calm`, coge algo (`take`) o está en un gesto que ya mira a otro sitio (leer, escribir, taparse la cara, besar, rezar, esconderse…: lista `AWAY`).
- **A quien habla se le ve la cara** (`Cheat.saysAt`): si está de lado o medio de espaldas, vuelve la cabeza por encima del hombro (hasta 58°) un poco antes de empezar, y así se queda. Del todo de espaldas (más de 160°), no: si tiene que
  hablar, póngase con `ry` hacia nosotros. Con la mano en la cara de otro (`cheek`) el brazo no se mueve.
- **Manda lo escrito:** `glance` en el actor (o en un paso de su `seq`): un lado (`left`, `right`, `up`, `down`, `cam`) o **el nombre de otro del plano** (`"glance": "grandma"`), y le mira a él todo el rato. Para que alguien se lleve las miradas basta con que tenga su `voice` puesta: un personaje que habla sin `voice` no la mueve nadie.

## 40. Sentados de verdad en los planos puestos a mano (28-12-2026, visto en los 47 sitios con gente sentada; automático)
- **Antes** la cadera quedaba entre 14 y 47 cm por debajo del cojín: las piernas salían de dentro del sofá, las manos del cojín, y al subir el reposapiés los pies se quedaban debajo.
- **Ahora el mueble baja hasta quien se sienta** (`SitFit.lowerSeats`, al montar el sitio): lo de debajo del cojín se acorta, el respaldo y los brazos bajan enteros y, si el cojín le pasa de la corva, el mueble se echa atrás. La persona
  no se mueve, así que el encuadre es el que se compuso. Lo posado en el mueble baja con él. Vale para cualquier pieza donde haya alguien con `"pose": "sit"`: sofá, sillón, sillas, la fila del avión.
- **Lo que falta lo pone la persona** (`seatThem`, una vez por plano): unos centímetros y los pies buscando el suelo. Con el sillón reclinable (`recliner`), las piernas suben con el reposapiés; sentado en el suelo, estiradas.
- **No toca** a quien va con `"legs": false` (coches, camas), a quien está a más de 24 cm de su asiento, a quien se hunde a propósito (algún paso con `y` por debajo de −0,3) ni un mueble por el que asoma medio cuerpo de otro.
- **Al componer:** el actor sentado se pone con los pies a la altura del suelo (`y` 0–0,06) y a unos 15–25 cm por delante del centro del mueble; la altura del cojín ya no hay que cuadrarla. Una pieza nueva con asientos dentro de algo
  grande (una cabina, un vagón) lleva los asientos en su grupo con `userData.asientos = true`; la que tenga reposapiés que sale, `userData.footrest = () => 0–1`.
- **Suelas:** con las piernas estiradas se ve la planta: pisada y tacón más oscuros en los zapatos, almohadillas en las patas del mapache.
- Mirarlo: `ENSAYO_MODO=mano node tools/ensayo.mjs <props> <salida>` mide también los cuerpos dentro de los muebles de estos planos.

## 40. Un solo sitio que crece y la cámara como un dron (28-12-2026, recreación de la zanja contra la ex)
- **`"via": [[cuándo, {x, y, z, ry, pitch, d}]…]` en `plano`**: la cámara pasa por esos puntos sin pararse; lo que no se escribe se queda como estaba. Los tiempos, segundos o palabras (`"m1+0.6"`).
- **`moat_home`** (`Pieces24.ts`) es la casa entera con su barrio. Todo va por claves de 0 a 1: `dig`, `fill`, `lv`, `mud`, `conc`, `bridge`, `ang`, `gate`, `wall`, `spikes`, `towers` y `hot` (lo que se enciende en el recuento). Suena solo mientras crece.
- **`cam_word`**: cartel pegado a la cámara para la palabra que cambia la historia (MOAT, CASTLE). Va después de `plano` en el sitio y como mucho cuatro por vídeo. Lleva chapa maciza: las letras sueltas salían cruzadas por las líneas de lo que hay detrás.
- **`moat_gator`** (nada por el foso), **`gator_crate`**, **`row_boat`**.
- El sitio lleva `"fore": false`: si no, el camino de losas del jardín flota encima del agua. Con dos en lados opuestos del foso, cámara de lado (`ry` 0,6–0,9) y a 9–12 m: caben los dos y se les ve la cara.
- Lo que se descubre al final necesita aire: `"pause_before"` en la escena siguiente.
- **Vídeo de referencia de Luis = la misma historia** con nuestros personajes y dibujo, en inglés y con frases nuestras (28-12, Luis: «quiero lo mismo, con nuestro estilo»); no se le propone otra.
- **Hacer las cosas de verdad** (28-12, Luis: «se ve como los brazos de él atraviesan a él»; «mejores las acciones y todo»): `"do"` en un actor o en un paso de su `seq` (`Stunts.ts`): `swim` (con `rx` 1,2 y su estela `wake`), `wall` (trepa), `row` (coge los remos de `row_boat`), `haul` (tira de la cuerda mano sobre mano) y `ride` (montada en un animal). Las herramientas de dos manos (`Tools.outside`) nunca atraviesan el cuerpo ni se sueltan de las manos.
- **`mixer`** (hormigonera que vierte), **`wake`** (ondas detrás de lo que nada), `flags` en `moat_home` (estandartes). Los vecinos que miran van en el césped de atrás (x −6…−7, z −2…−4): a los lados salen cortados.

## 41. Fumado, borracho y de resaca (28-12-2026, Luis: «hay que mejorar las caras y eso de los vídeos de fumado y bebido»; automático)
- **Antes** fumado era una cara (`mood`): dos rendijas rojas que con el antifaz de Rocco parecían de demonio, y al pedir susto o risa se le pasaba el colocón de un plano a otro. Borracho no existía: «you're so drunk you can't walk
  straight» salía con la cara y el andar de siempre.
- **Ahora es un estado** (`Tipsy.ts`). Lo dice la narración (`engine/buzz.py`: «so drunk», «hammered on eggnog», «on zaza», «high», «two edibles», «hangover», «sober up») y dura hasta que la historia diga otra cosa; si se cuenta en la segunda
  frase, ya lo va desde el primer plano; quien iba borracho y «wakes up», amanece de resaca. «Grandma is hammered» se lo pone a la abuela. No se lo cree con «hammered the nail», «wasted ten years» ni «a drunk guy».
- **El `mood` es lo que siente** y se ve a través del estado: contento, asustado, enfadado, triste, confundido o con sueño, cada uno tiene su cara de fumado, de borracho y de resaca. No hace falta escribir `mood: "stoned"`.
  - **Fumado:** ojo entero, rojo de verdad, con venas; párpados que pesan; pupila enorme; sonrisa de bobo con la lengua fuera y la baba. Se le cierran los ojos despacio y los abre de golpe. El susto le llega medio segundo tarde (en la portada, no), y en los tres primeros segundos del vídeo los ojos no se le cierran: son los que dicen cómo va.
  - **Borracho:** nariz y mofletes colorados, un ojo más cerrado que el otro (y cambia de ojo), cada pupila a lo suyo, la boca torcida.
  - **De resaca:** ojeras moradas, todo a media asta, la boca del revés.
- **El cuerpo:** el borracho se va cayendo hacia un lado y se salva con un pasito, nunca a compás, y los pies de apoyo no se mueven del suelo (`hipShift`); el fumado flota; la resaca pesa. Cada uno tiene su andar, su carrera y sus posturas de pie.
  Asustado, huye como cualquiera. Pegado al borde del cuadro se inclina solo hasta donde la cara cabe entera (`swayIn`). Tumbado, colgado o con `calm`, nada.
- **El hipo** (`buzz.hic_times`): solo borracho, en las pausas de la voz, con él en el plano y sin un corte encima; como mucho siete, separados más de 4,6 s. Da un bote, se le escapan tres pompas y suena (`hic`). Se quita con `"hics": false` en el guion.
- **A mano:** `"state": "drunk" | "stoned" | "hungover" | "sober"` en la mascota, en la pieza `actor` o en un paso de su `seq`. En el protagonista vale desde ese plano en adelante; en los demás, solo en ese plano.

## 42. Caídas y resbalones (28-12-2026, Luis: «hay que mejorar las caídas y los resbalones y eso»; automático)
- **Antes** había una caída para todo: tieso, girando alrededor de los pies como un tablón, siempre igual. El que se desmayaba se iba de espaldas hacia el fondo y quedaba hecho un bulto visto desde los pies.
- **Ahora la frase elige** (`engine/spills.py`), y cada una se dibuja por fotogramas clave a 30 por segundo (`Spills.ts`). En el guion basta con `"pose": "fall"`; a mano, el nombre:
  - `slip` **resbala**: corre en el sitio, los pies se le van, se queda un instante en el aire mirando al público, y a la espalda. · `trip` **tropieza**: tres zancadas de molinillo, se tira en plancha y las piernas le pasan por encima.
  - `faceplant` **de plano**, tieso, y rebota. · `faint` **se desmaya**: la mano a la frente, se bambolea, le fallan las rodillas. · `knocked` **sale despedido** (un golpe, una pared, una explosión) y rueda sobre los hombros.
  - `splat` **cae de lo alto** y deja la grieta. · `tumble` **rueda** hecho una bola (escaleras, una cuesta). · `slide` **se desliza** tumbado; con `path`, cruza el plano. · `almost_fall` **casi se cae**, y se seca la frente.
- **Con qué se resbala o tropieza, si la frase lo nombra, está en el suelo y lo pisa** (`SlipThings.ts`): cáscara de plátano, jabón y cochecito salen volando; charco, hielo, piedra y aspersor se quedan. A mano, `"thing": "soap"`; `""` para que no salga nada.
- **Después del golpe:** los ojos se aprietan y luego dan vueltas en espiral con las estrellas; la gorra se le despega y le vuelve a caer encima. Si el plano da tiempo, se incorpora según su ánimo (se frota la nuca, celebra, le da puñetazos
  al suelo, o se queda tirado si está triste) y el cuadro se cierra sobre él. En el plano siguiente se levanta desde donde estaba y pasando por cuclillas.
- **El cuerpo se apoya en el suelo sea quien sea** (tronco, cabeza, rodillas, zapatos, manos y cola de ese personaje): ni lo atraviesa ni flota. La caída entera cabe en el cuadro desde el principio, también en los planos puestos a mano, y si hay otro al
  lado cae por delante de él y hacia fuera.
- **Todo va con sus golpes** (los mismos segundos en `Spills.ts` y en `spills.py`): sonido, polvo, onda, sacudida, fotograma de impacto, lo que se le cae de la mano. En un plano corto la caída va más deprisa para que el golpe se vea.
- **También los demás:** un `actor` con `"pose": "faint"`, `"slip"`… se cae cuando entra el plano («A lady faints» ya estaba en el suelo), o en su paso de `seq`, y suena.
- **Lógica del sitio:** por una pared rota sale lejos del agujero; bajo techo nadie cae del cielo («out the window» sale despedido, «you arrive Wednesday» entra rodando); en una caída, `cam: face` y `cam: prop` se quitan solos (de cerca era un trozo de
  camisa cruzando la pantalla) y no hay corte de relleno a mitad.

## 43. Los brazos, por fuera del cuerpo (28-12-2026, Luis: «los brazos y esas cosas siguen atravesando el personaje, eso es muy falso. Mejora todos los movimientos de brazos para que deje de pasar eso»; automático)
- **Antes** solo se miraba el tronco, y a mitad del fotograma. Medido en 25 vídeos: en 15 de cada 100 fotogramas había un brazo metido en la cabeza, la barriga, las piernas o la persona de al lado, hasta 30 cm. Ahora, ninguno.
- **Se mira justo antes de dibujar** (`Clear.lastArms`, en `Toon3D`), a todos los que salen, con el cuerpo entero: tronco, cabeza con su gorro, su pelo y su barba, cadera, falda y piernas.
  - **La mano se queda donde el gesto la pone**; quien se aparta es el codo, y si no llega, el brazo da un poco de sí. Solo si la mano está dentro del cuerpo sale a la superficie.
  - **La manga rodea el cuerpo** en vez de cortar por dentro. Un brazo sobre el otro se apoya en él. **La mano abierta se posa**: la palma hacia dentro y los dedos siguiendo la cara, la gorra o la barriga. Las manos juntas se quedan juntas.
  - **También con el de al lado**: ni le entra en el cuerpo ni en la cabeza, y si tiene que salir de ella lo hace por arriba o por detrás, nunca por delante de su cara.
- **Gestos rehechos**, porque se hacían dentro de la cara o donde no era: el «chis» (el dedo de pie en los labios), taparse los oídos, abrazarse a uno mismo y tiritar, rascarse la cabeza, la mano en la sien o en la nuca, abrazar (mejilla con mejilla
  y las dos caras al público), cuchichear (la mano al lado de la boca), sacudir, empujar, besar y la palmada (al hombro del otro, por debajo de la barbilla: a mamá la cogían de la boca).
- **Al hacer un gesto nuevo**: las manos que van a la cara se piden desde la cabeza (`at(q, x, y, z)`, o `SH(...)` en `Attitudes`), y las que van a otro, desde su hombro (`top` en `Gestures.DUO`). Una mano puesta de lado a propósito, con `stay`.
- **Una mano agarrada a algo que no es suyo no se suelta** (volante, manillar, remo, cuerda, teclas, el tirador de la puerta): `A.el.userData.held = true` al cogerlo, y entonces solo se aparta el codo. Una herramienta cogida con las dos manos
  (`root.userData.joined`) se aparta entera, con las dos, y su mango va también por delante de la cara.
- **Nada puede depender de por qué fotograma se empieza**: el cuerpo se mide con la gorra, la barriga y las orejas en reposo (`atRest`); si no, cada máquina saca un mapa distinto y el brazo salta en el empalme.
- **Control:** el ensayo avisa («a earl se le mete el brazo izquierdo en la cabeza (12 cm) en 4,1 s») y `tests/test_brazos_28dic.py` repasa todos los gestos, solos y de dos en dos. Para mirar uno: `node tools/arm_through.mjs earl`.

## 44. Las tres réplicas del 28-12: la mansión de cartón, la servilleta y todo el mundo corre (piezas nuevas)

- **Correr de verdad sin moverse del plano:** `run_world` (`kind`: suburb | town | desert | field; `dir`: "side" o "front"; `v` en m/s; `stop`, la marca en la que se paran). Los personajes corren en su sitio (`pose: run` sin `to`) y la calle pasa. `bare`: solo la calzada.
- **Con algo en la mano al correr:** `Body.RUN_HOLD`. El brazo que lleva el bol, la maquinilla, el andador o el asa (`push_bar`, invisible: el cortacésped o el carrito van aparte) no bracea. Lo que se lleve corriendo y no esté ahí va colgando por detrás: se añade.
- **Multitudes:** `run_crowd` (personas enteras, las de delante) + `horde` (hasta el horizonte, dibujada). Animales al galope: `gallop` (lion, giraffe, cow, zebra) y `sloth`. También `tank_run`, `cake_run`, `gym_front`, `news_room`, `step_watch`, `globe_run`, `milk_rings`, `speed_sign`.
- **La servilleta:** `napkin` (se dibuja sola con `draw`), en la mano `prop: napkin_idea | napkin_snot`; `idea_stage`, `crowd_sea`, `big_check`, `desk_farm`, `beer_fridge`, `bank_front`/`bank_room`.
- **La mansión:** `card_home` (cada paso por claves), `box_street`, `rat` (con `grab` se lleva la almohada), `flute_cut`.
- **Las marcas de la voz («m1+.8») se leen SIEMPRE con `when()` o `key()`.** La rata las comparaba como texto: posición NaN, y «a rat takes the pillow» salía sin rata sin que nada avisara. Un NaN en `check_sets` es una pieza que no se ve.

## 45. Los seis del 30-12-2026: segundas partes de lo que salta y el mismo mecanismo con otra gente (29-12, Luis: «se han pegado el vídeo de la ex y el del barrio»)

- **Qué ha saltado y por qué se copia.** En YouTube (29-12, 02:00): la barbacoa 10.500, la ex 7.700 en ocho horas, la moneda 5.000; el resto de Earl, unas 1.000. Los tres tienen lo mismo: una relación que conoce todo el mundo (los vecinos, una ex, una
  cola de desconocidos), un solo sitio que va cambiando, una escalada en la que cada paso es la respuesta al anterior y alguien a quien se le coge cariño. Los guiones salen de ahí, no de un chiste suelto.
- **Segunda parte** = el mismo sitio y la misma gente, y se da la vuelta a la situación (la ex tiene su propia catapulta; ahora es él quien invita). Una frase de la primera vuelve en boca de otro («Baby. Who hurt you?»).
- **Piezas para casas y barrios** (`Pieces28.ts`): `cottage` (casa entera: `flatTop` + otra con `y: 3.15` = una encima de otra; `name`, `tv`, `lit`, `tilt`, `rock`), `lots` (parcelas, acera y calle; `narrow`, para ver las dos aceras de lado), `trebuchet`
  (`build`, `load`, `fire`, `held`), `fly_thing` (`what`: hoodie | hoodie_flat | brush | guitar | body | neck | strings | fryer | fryer_empty | basket | couch | rope; con `from` igual que `to` y `at: -2` se queda quieto: así va el sofá suelto), `gate_deck`, `pilot_dog`
  (`chute`, `cape`, `fly`), `walk_dog`, `cloud_run`, `curb_stand`, `pop_stand`, `room_window`, `kitchen_cart`, `push_cart`, `flat_tv`, `empty_marks`, `bare_lot`, `bell_plate` con `finger_press`. Cena: `casserole`, `puck_table`, `two_shakers`, `kitchen_door`.
- **Piezas de Rocco** (`Pieces29.ts`): `lap_blanket`, `bingo_wall`, `bingo_cage`, `mob_scooter`, `hall_run`, `pudding_big`, `name_tag`; `lunch_fridge`, `chain_sandwich`, `lunch_case`, `laser_net`, `lunch_bank`, `vault_room`, `cctv_wall`, `chin_bits` (restos en la cara: se
  pegan a la cabeza del actor que esté en ese punto), `button_pop`; `lake_dock` (con `y: .45`: el agua va por debajo del suelo del sitio), `fold_seat`, `bowl_lanes`, `rods_up`. Un asiento suelto para un `actor` sentado: `seat` con `kind` (lawn, throne, armchair…).
- **Gary en bata:** `"dress": {"robe": "#3f6fd0"}` (con EARL en el pecho). **Cocodrilo con sudadera:** `"hood": 1` en `moat_gator`.
- **`dsl.widen`:** abrir de una vez los planos en los que el ensayo ve caras cortadas. Un grupo de cinco cabe a 8 m, no a 6.
- **Lo que se vio al montarlos:** lo que va sobre la puerta del castillo tapa a quien esté detrás (por eso la plataforma); una manta en las piernas la tomaba el ajuste de asientos por el sillón y la hundía; quien vuela se rueda aparte, con las nubes pasando, y se intercala con el plano de lado.

## 46. Las seis réplicas del 29-12-2026 (vídeos de referencia de Luis: «lo mismo con nuestros gráficos en inglés»)

- **Qué se copia y qué no:** la situación, la escalada y el ritmo de la referencia; la historia, los chistes, el final y los personajes son nuestros. El vikingo pasa a faraón, la hamburguesa a cumpleaños con pirámide, la comida a un collar.
- **La mano en un sitio:** `"paw": [x, y, z, lado]` en un actor o en un paso de `seq` lleva la palma a ese punto del sitio por encima del gesto (`Belly.pawPass`); con una lista de dos, las dos manos (el borde del ataúd, los lados de un paquete). `lado`: 1 la derecha de la pantalla.
- **Vendado de momia:** `"mummy": true` en un actor (`Mummy.ts`), con la cara a la vista. **Gorro de faraón:** `"hat": "pharaoh"`.
- **Tumbado visto desde arriba sin tumbar a nadie:** el mueble va de pie detrás del actor, que está de frente (`casket_top`, `bed_top`), todo con `y: 1.2` y el sitio de exterior, para que no salgan ni el suelo ni el techo. Así valen todas las poses y las caras.
- **Mesa y restaurante:** `hot_plate` (`glow`, `food`, `flame`, claves), `boil_glass`, `air_table` con `city_under` (la mesa colgada del helicóptero: todo a `y: 6`). **Despacho:** `sky_window` (altura con `wy`), `boss_desk` (`ring`), `desk_drawer`, `boat_trailer` (`roll`), `stock_board`, `boss_portrait`; el jefe se
  sienta 20 cm más alto para que el cartel no le tape la boca.
- **Funeral y pirámide:** `casket_side`, `chapel_doors`, `funeral_app`, `gold_litter`, `big_pyramid` (`open`, `kick`), `tomb_wall`, `stone_door`, `dark_eyes`, `wrist_watch`. **Casa que crece:** `truck_home` (una clave por parte: `slab`, `walls`, `roof`, `up`, `shoes`, `balc`, `wl`, `wr`, `top`), `pillow_pile`,
  `one_drawer`, `fancy_pool`, `truck_bed`, `star_sky`, `new_locks`, `car_up` (un coche en alto). **Plástico:** `blister` (`what`, `tooth`, `tab`, `open`, `zip`, `rx`/`rz`), `wheel_roll`. **Chats:** `dm_phone` (`of: dog|girl`, `big`), `phone_guest`, `jewel_box`, `dog_phone`, `bone_bit`.
- **Lo que se vio al montarlos:** el formato vertical enseña ±0,2 × la distancia: una casa de 5,4 m no cabe a menos de 14; lo que se sostiene delante va por debajo de la barba; el humo delante de la cara, no: a los lados y pequeño; en `own`, `y` y `go` ya mueven la pieza entera: una clave propia se llama de otra manera.
- **Nada clavado más de 0,9 s** (29-12-2026): el control de calidad paró dos vídeos ya hechos porque un móvil y una pirámide se quedaban quietos 1 s. En los planos sin personajes (móvil, cartel, puerta) la cámara sigue moviéndose muy despacio hasta el corte, y el chat lleva los mensajes por encima de la franja del subtítulo.
- **Al subir desde una rama** (29-12-2026): si la mezcla con `main` da conflicto, no se sube nada; una mezcla a medias llegó dos minutos a `main` de Rocco.

## 47. Sentarse, la mesa y las cosas: nada atraviesa a nadie (29-12-2026, Luis: «¿Está arreglado ya lo de los personajes al sentarse y lo de las físicas que atraviesan cosas no?»; automático)

- **Cualquier asiento, también el que vuela o rueda.** El mueble baja hasta el muslo de quien se sienta (§40, 28-12). El sofá suelto (`fly_thing` con `what: couch`) no lo hacía porque sus rayas de velocidad, apagadas, contaban como sofá: la abuela
  iba hundida en el cojín y con los pies por debajo. Lo que no se ve ya no se mide (`SitFit.seenBox`).
- **Gestos sentados.** Comer, beber, saludar, hablar, señalar, llorar… al lado de un `sit` y sin moverse de sitio se hacen sentados solos, y quien está de pie DENTRO de un sofá, un sillón o un coche con un gesto de esos, también (`SitFit.SEAT_ACTS`).
  A mano: `"seat": true` o `"seat": false` en el paso. Papá daba el bocado de pie detrás de la mesa y se sentaba de golpe para llorar; el suegro saludaba con el sombrero saliendo por el techo de la camioneta.
- **Las manos, en la mesa.** Quien tiene delante una mesa, una barra o un mostrador y deja las manos en el regazo o colgando las apoya encima, delante de su hombro y un palmo dentro del borde (`Tops.seatOfHand`, `Clear.tableArm`). Antes los antebrazos
  cruzaban el tablero y parecía que se los habían cortado por el codo. Cuenta como mesa cualquier cara plana de más de medio metro entre la cadera y el hombro que no se mueva sola; no hay que marcar nada. La mano que el
  guion pone en un punto (`paw`) se queda donde está.
- **Lo que cae** (`falling`, `drop`): resbala por encima de la gente y de los animales, y se queda tumbado en el sofá, en la mesa o en el suelo. Con dos en plano, las cajas y las pelotas rebotan también en el segundo. Una pieza nueva que deje caer cosas:
  `userData.drop = { r, h, top, thin }` en cada una y lo demás es solo (`Things.rain`).
- **Lo que llevan en la mano** no se mete en su dueño, ni en el de al lado, ni en la mesa, ni en el suelo (`Things.carried`): la mano se corre lo justo y la cosa va igual de derecha. El bastón mide lo que mide su dueño y se apoya en el suelo; la caña de
  quien está sentado sale hacia el agua, por delante de él y no del vecino. Un objeto que cambie de forma según quién lo lleve: `userData.fit(root)` en su pieza y `fitKey` con lo que ha quedado.
- **La gente de un plano puesto a mano no se funde nunca con el decorado** (`mergeStatic`): las piernas de quien solo saludaba se quedaban como estuvieran al montar el sitio.
- **Un asiento que no puede bajar** (un muelle, un banco fijo, una grada: `lake_dock`): sube la persona, se echa hasta el canto y las piernas le cuelgan por delante (`SitFit.sitOn`, `brink`). A los cinco de la pesca el tablón les cortaba por la
  cintura y las piernas les salían por debajo (Luis, 29-12: «ahí hay muchos que atraviesan»). La silla que cojea o chirría también baja.
- **Cada uno en su hoja** (`Layers.ts`): con dos tan juntos que se cortan en pantalla (cabezas, alas de sombrero, colas, codos), el de delante tapa al de detrás, como en una serie dibujada. Se decide una vez por plano, tapando las menos caras posibles
  (la del protagonista, la última), y nadie se mueve de su sitio en el encuadre ni pasa por delante de un plato o una mesa que le tapaba. No hay que hacer nada: se puede poner a la gente apretada, a 0,6 m unos de otros, sin miedo.
- **Todo sale de la postura sostenida, no del vaivén.** Si la mano va o no en la mesa se decide con la figura en la que se queda (`userData.hands`, que deja `Body`) y con la altura de hombros del plano entero (`userData.tall`): decidido en cada fotograma,
  quien tenía la mano justo en el canto la subía y la bajaba con cada respiración.
- **Control:** el ensayo avisa («a dad, fishing_rod se le mete en la cabeza de hero (12 cm) en 3,2 s», «…el brazo izquierdo en la mesa», «a hero el asiento le corta por la cintura (25 cm)») y `tests/test_atraviesa_29dic.py`.

## 48. Lo que entró de otros repos el 29-12-2026 (Luis: «mete todas va»)

- **Bailes grabados de personas** (`Reels.ts`, `Real.ts`, `real/*.json`): en la mascota, con `pose: dance`, `"dance"` = `russian` (en cuclillas y a patadas), `cabbage` (moviendo la olla), `chicken`, `charleston`; y los de siempre, `freestyle`, `disco`, `roof`, `twist`.
  Si la frase nombra el baile, sale solo (`engine/dances.py`); si no, cada baile del vídeo es distinto. La risa tiene una versión más, doblándose. Se compararon 27 grabaciones con lo hecho a mano: bostezo, sobresalto, puntillas y saludo se quedan como estaban, se leían mejor.
  Otra grabación: `python tools/mocap.py find|get|make` (desde `cutaway/render`). Los datos no se pueden revender, ni convertidos: `real/NOTICE.md` va siempre con ellos.
- **La mano se cierra sobre lo que lleva** (`grip_fit`, NORMA, `Clasp.ts`): el palo, el vaso o la taza entran en la palma, la muñeca se dobla y cada dedo se cierra hasta tocar. El objeto no se mueve de su sitio: se aparta el brazo. Vale para lo que se lleva derecho en un puño; un objeto nuevo tiene
  que tener en su altura cero el sitio por donde se coge. Lo que va rígido con la mano (martillo, micro, móvil, tarjeta) y lo que va encima de la palma o con las dos manos sigue como estaba. Medir: `node tools/grip_check.mjs`.
- **El ensayo avisa también de lo que NO toca** (`EnsayoAir.ts`): alguien de pie en el aire con los pies a la vista, una mano que no llega a lo que lleva y dos superficies en el mismo sitio (parpadean). Cazó al hermano de la pizza de «ex moat», a 17 cm del suelo.
- **Cada efecto se oye en el móvil** (`mixdown.audible`): el que queda tapado por la voz y la música sube lo justo (hasta 6 dB). En tres vídeos, 15 de 315 no se oían; ahora 3. Ninguna palabra pierde claridad. En el registro del render: `effects: {n, buried, lost}`.
- **Descartado con medidas:** dibujar sin pantallazo. El pantallazo cuesta 79 ms de 1.230 por fotograma: quitarlo ahorraría un 5 % como mucho.

## 49. Retocar un vídeo sin volver a hacerlo entero (29-12-2026, Luis: «no tener que volver a renderizar un vídeo entero solo por 5 segundos, y todo eso, que el sistema sea más fácil aumentando incluso la calidad»)

- **Una orden, con un trozo del nombre del vídeo** (en ORYNAX, desde `motor/`):
  `python -m cutaway.engine.retouch wrong-chair` dice qué escenas han cambiado desde el último render y hace las fotos de esas: **se miran antes de lanzar** (es la hoja de planos del retoque);
  `… --lanza` lo rehace; `… --ver` dice cómo va y, al acabar, deja en `out/retoque/<id>/` el vídeo, su hoja y `cambios.jpg` con el **antes y ahora** de cada plano nuevo (eso es lo que se le enseña a Luis).
  `--solo s7`, `--solo s7.2` o `--solo 41-46` (segundos) dibuja eso y no mira nada más; `--solo todo`, el vídeo entero.
- **Cómo funciona** (`engine/takes.py`): cada plano se dibuja una vez, sin pérdida, y queda guardado 30 días ya comprimido como va en el vídeo (una «toma»). Al rehacerlo, lo que no cambia se coge tal cual, idéntico fotograma a
  fotograma, y se une sin recomprimir. Si ha cambiado el guion de una escena, se dibuja esa. Si ha cambiado el motor, cada máquina mira en pequeño sus planos con el motor de entonces y con el de ahora y dibuja solo los que
  se ven distintos. Los sitios nuevos de otros vídeos en `kit_places.json` no cuentan.
- **Cuánto tarda** (medido en GitHub con un vídeo de 34 s): cambiar cinco segundos, 8 min y medio; con el motor cambiado, 9; entero la primera vez, 13 y medio (con 16 máquinas). Antes, siempre entero: ese mismo vídeo, 20 (con cinco), y los del día, más largos, de 25 a 40.
- **Se ve mejor**: se dibuja a vez y media del tamaño y se reduce (las líneas salen lisas, no a escalones), una sola compresión en vez de dos (de 39,7 a 41,7 dB contra el dibujo) y los colores exactos.
- **Cambiar una frase** (`engine/patch_voice.py`): el render guarda la voz terminada. Si cambian una o varias escenas (menos de la mitad del texto), se graban solo esas, a su mismo paso y volumen, y se encajan; lo demás es la misma grabación y sus planos se aprovechan.
  Una petición de voz en vez de rehacerlo todo con otra entonación.
- **Lo ya programado** en Buffer no cambia solo: el vídeo nuevo queda en `renders`. Con `--lanza --cambiar`, cuando pasa el control sustituye al que siga programado (misma hora y mismo texto): **solo con el sí de Luis para ese vídeo**.
  Volver a dibujar uno programado ya no borra sus datos de publicación (`published.json`).
- **Las pruebas del motor**, una vez por versión (`pruebas-motor.yml`): si ese motor ya las pasó, ningún vídeo las repite.
- **No hacer**: guardar los planos de un vídeo a mano, recomprimir el vídeo final, ni cambiar `takes.FORM` (tamaño del dibujo o compresión) sin motivo: obliga a dibujar entero cada vídeo una vez más.

## 50. La madrugada, con los vídeos que ya estaban hechos (Luis, 30-12-2026, 00:29)
Luis: «los vídeos que ya estaban hechos quiero que los vayas programando para Instagram y TikTok, y que en el tramo de horas del día en el que no se sube nada, los programes en cada canal cada 3 horas».
- Cada canal: **03:00, 06:00 y 09:00** (Madrid), uno por hueco, en Instagram y TikTok: los que se quedaron sin hueco y las pruebas que solo salieron en Instagram (en TikTok). Aparte van las 3 pruebas y los 3 de YouTube del día.
- Al poner uno nuevo en el hueco de otro, la ficha del nuevo lleva `"mueve"` (a qué hora se va el otro): `auto-produce.yml` lo mueve solo cuando el nuevo ya está programado.
- Piezas del 31-12 (`Pieces35.ts`): almacén y perchero de sudaderas, puerta por dentro con mirilla (`door_in`: `knock`, `open`, `note`), barricada, papel picado, torre de platos con tarta y bebé, guitarra, cortina de vestido, cachorros en brazos, sartenes que caen, espejo, cartel de calle. Sombrero `charro`; camiseta lisa `"pj": "plain:#color"`; público de cara con `crowd_sea` `folk` + `open`.

## 51. El decorado de detrás, la gente y la cámara (30-12-2026, Luis: «hay que seguir mejorando los gráficos, escenarios y personajes y cómo se ven los vídeos»; automático)

Medido el 30-12: de 1.641 sitios con la cámara a mano, mil llevaban una o dos piezas y 1.512 se miraban de frente. La fiesta mexicana eran treinta y tres planos en un prado con una valla.
- **Lo de detrás lo pone el motor** (`Stage.ts`), según lo que es el sitio: casa, árboles, parrilla y nevera en un patio; farola, buzón, coches y casas en una calle; ventanal con cortinas, librería, lámpara y planta en un salón; ciudad por la ventana en una oficina…
  Cada historia lleva siempre lo mismo y en el mismo lado. Nunca toca ni tapa lo del guion (delante de un letrero o un calendario, ni una esquina), no le sale un poste de la cabeza a nadie y va un tono por debajo. **El guion sigue mandando**: lo que cuenta la historia (y lo que la hace distinta) se pone a mano; esto rellena lo que quedaría vacío.
- **Para que acierte, el final de la descripción dice el sitio y la hora**: «…, in the backyard at night», «…, in the living room at three in the morning», «…, on the road in the rain». Reconoce patio, parque, calle, ciudad, aparcamiento, playa, desierto, granja, bosque, nieve, salón, dormitorio, cocina,
  pasillo, oficina, bar, restaurante, tienda, garaje, hotel, clase, consulta, comisaría, aeropuerto y gimnasio. También vale el principio («the hallway: three cops…») y el ambiente del sitio (`"amb"`). Lo que no reconoce se queda como está, y lo que no es una habitación (un juicio, una celda, el asiento de un coche, un barco, un piso que la historia dice que está vacío), también. `"stage": false` en el sitio lo quita. Un plano de un objeto sin nadie no lleva nada.
- **La cámara, de tres cuartos**: en tres de cada cuatro planos se va sola de 7 a 15 grados, al lado que más separa a los que salen. No lo hace si taparía una cara, si cortaría un letrero que se leía entero o dejaría fuera algo del guion, si es un móvil, una hoja o un cartel, o si se vería dónde acaba un decorado; ni si el `plano` ya trae su giro. `"turn": false` en el `plano` la deja de frente.
- **Los personajes, en la parte de la pantalla que se ve** (`Rise.ts`): en los planos sin titular ni rótulos, el conjunto sube hasta que la coronilla queda hacia el 25 % del alto y, si por los lados cabe, crece hasta un 28 %. Antes las cabezas empezaban al 40 %: arriba, media pantalla vacía; abajo, las piernas detrás de lo que tapan las apps.
  Lo que se lee queda entero y por debajo de la barra de arriba; lo que el guion cuelga de la pared, a la vista, y si lleva letras, entero o fuera. Lo que cuenta la historia (la lata que arde, los focos de un camión) sigue en el cuadro, y a quien está solo a un lado no se le cierra el plano encima: el otro lado es de lo que mira. Mirando desde arriba no se toca. `"rise": false` en el `plano` lo deja como está. Al escribir un sitio no hace falta contar con ello: se compone como siempre.
- **Cuando la cámara se acerca** (`via` con otra `d`), el motor encuadra por separado lo de lejos (caben todos) y lo de cerca (nadie con media cara fuera) y pasa de uno a otro con el propio acercamiento.
- **Gente de fondo**: `crowd_sea` (con `face`) y `run_crowd` montan personas como las del reparto, cada una con lo suyo, y solo a quien se ve; `tan` = familia mexicana; al callarse (`quiet`) se quedan mirando. Suelto: `["actor", x, z, ry, {"who": "folk:12", …}]` es siempre la misma persona (en el canal de Rocco, un mapache).
- **Ventanas y casas, a la hora del plano**: por el cristal se ve día, noche, atardecer o lluvia según `time_of_day` y el tiempo; las casas de detrás se encienden de noche. Una habitación sin hora en una historia de noche también es de noche.
- **Rehechas** (`Cute.ts`): `bed_top` (almohada debajo de cada cabeza, colcha de retales; vale también dentro de casa, sin techo por encima), `lap_blanket` (dos juntos con el mismo color = una sola manta), el bebé de `plate_tower` y `pup_arms` (`n`, `c`, `asleep`). Quien va envuelto o tapado y está quieto lleva los brazos por dentro.
- **Nada de negro liso** en la ropa y el pelo (`soot`): gris muy oscuro con su tono, para que se vea la línea.
- **Lo que no entra en el plano no se dibuja** (`View.ballSeen`): la habitación sigue completa, pero lo de detrás de la cámara no cuesta. Por eso, con todo lo que se ha añadido, un fotograma de interior cuesta lo mismo que antes y uno de calle o de gentío, de un 10 a un 20 % más (medido pasada a pasada).
- **Lo que alguien tiene en brazos, en sus manos** (`Clutch.ts`): si una pieza queda suelta en el aire delante o al lado de alguien (platos, tarta, guitarra, bolsa, perro, paquete), sus manos van a ella en cada fotograma: por debajo, por los lados, por el asa o a los trastes. Vale con los gestos `hug`, `cradle`, `hold` y `give`, y también
  de pie si es algo que se lleva; si la sujetan dos, cada uno por su lado; si ya la lleva uno, el de al lado no mete la mano. `paw` sigue mandando cuando está. `cradle` sin nada delante = las dos manos en el corazón. Lo que nadie llega a coger no pasa `check_sets`; si tiene que flotar (un producto que brilla), `"free": true` en la pieza.
- **Mirar qué se ha puesto y qué no**: desde `cutaway/render`, `node tools/stage_fill.mjs toon_a,toon_b` (con `REJILLA=1`, qué queda vacío).

## 52. Nadie da saltos: cambios de gesto y brazos entre la gente (31-12-2026, dentro de «hay que seguir mejorando los gráficos, escenarios y personajes y cómo se ven los vídeos»; automático)
Medido fotograma a fotograma en los 1.410 sitios puestos a mano con alguien dentro. Nada de esto se pide en el guion: sale solo.
- **Cada gesto sale de donde estaba el anterior** (`KitSets.play`): mismo ánimo, misma mano ocupada, misma zancada y el mismo adelanto (`lead`). Lo que aun así no case (de gatas a de pie, dos cambios en 0,15 s, la mano que se va a un botón) se mide en el instante del cambio y se reparte por todo el cuerpo en 0,26 s.
- **Un paso acaba cuando empieza el siguiente**, aunque su `T` sea más largo: si la palabra llega antes de lo previsto, llega a su sitio a tiempo en vez de aparecer allí.
- **Andar y correr seguidos es un solo camino**: al cambiar de rumbo o de cara, la zancada sigue. Quien corre sin moverse del sitio delante de `run_world` pisa ese suelo a su velocidad (y se para cuando el mundo se para); sin `run_world`, marca el paso.
- **`ry` es hacia dónde mira quien anda o corre**, tal cual; sin `ry`, hacia donde va, algo vuelto hacia el público (70 % del giro). Las piernas pisan siempre en la línea del camino, y si el `ry` escrito se aparta más de 50° de ella, se queda en 50° (nadie anda de lado); si está al revés, va de espaldas. Delante de
  `run_world`, el camino es hacia la cámara (`"dir": "front"`) o hacia la derecha (`"side"`).
- **Quien huye de perfil** lleva un brazo por delante y otro por detrás de la cabeza, y mira atrás por el lado del público: el brazo no le tapa la cara.
- **Las pisadas suenan cuando el pie toca** (`piece_sounds._walks`), también las del segundo tramo de un paseo y las de quien corre delante del mundo que pasa: el ritmo sale de su paso, no de un reloj aparte.
- **Cada brazo en su lado** (`Clear.keepRoom`): el gesto que no toca a nadie (saludar, celebrar, señalar, encogerse de hombros…) no pasa del hombro del de al lado; por delante, por detrás o por encima de su cabeza, libre. `hug`, `pat`, `shove`, `give`, `whisper`, `cheek`, `kiss` y `handshake` sí llegan hasta el otro.
- **Los brazos tienen memoria** (`KitSets.armSense`, `Clear.steady`): el plano se recorre desde el principio sin dibujarlo, y lo que cada brazo se aparta del cuerpo, del vecino, de la mesa o de su propia cara parte de lo del fotograma anterior: siempre por el mismo lado y como mucho 7 cm por fotograma. No depende de qué
  máquina dibuje cada trozo. Los controles que miran momentos sueltos lo apagan (`SENSE.off`).
- **El azar de un gesto** (`Natural.seedOf`) sale de cuándo empieza, sin quedarse en el filo del redondeo: el que empezaba en 0,55 s turnaba dos posturas.

## 53. Nochevieja: once vídeos y lo que se hizo para ellos (31-12-2026, Luis: «que tengan que ver con la fiesta de Año Nuevo, ir fumado, bebido, ver a tu ex… ver qué fondos y acciones faltan, hacerlo todo»)
- **Un día señalado, todo el día de eso**: los vídeos del 31-12 (de verdad y pruebas) van de la fecha mezclada con lo que mejor funciona (borracho, zaza, ex, novia, familia). Lo que ya estaba hecho para ese día se mueve a los huecos de los días siguientes; lo que YouTube ya tiene subido por la API solo lo mueve Luis en YouTube Studio: se le recuerda.
- **Piezas nuevas** (`Pieces36.ts`): tele con tus peores momentos (`tv_show`), uvas, línea que parte el salón en dos años (`year_line`), caja de correos (`ship_box`: `open` 1 abierta, 0 cerrada; `peep` ojos por la ranura), cuerda de excursión (`rope_line` con `xs`), hoja de propósitos (`list_paper`, `crayon`, `board` = mesa detrás), debajo de la cama (`under_bed`, `bed_town`, `dog_bunker`), aspirador, sofá, lámpara, oso, cabra y pizza con cara, maniquí, ducha, calle de bares de noche (`bar_row`), paso de cebra, ventanal con fuegos (`fire_window`), guerra de magdalenas, boca de chimenea, bañera VIP, escalera robada, balcón, ayuntamiento, oficina de correos, puerta giratoria.
- **Sombrero `disguise`**: sombrero de detective con bigote postizo pegado a la cara (se mueve con ella). Un bigote suelto como pieza nunca coincide con la cabeza.
- **El único sobrio**: si la narración habla de borrachos, el motor pone borracho también al protagonista; el que no lo está lleva `"state": "sober"` en cada plano.
- **Debajo de algo a lo grande** (cama, mesa): el fondo lleva lo que habría allí (cajas, zapatillas, maleta) y por arriba no se ve nunca el techo del cuarto.
- **`lie` de frente** en la calle parece que flota: tumbado, mejor de lado (`faceplant`, `knocked`) o sentado.
- **No instalar el motor en ORYNAX dos veces a la vez** (`install_motor.py`): se vacía `node_modules` y las vistas previas salen negras.

## 54. Lo escrito se lee entero, y los pies, los techos y los cristales existen (31-12-2026, dentro de «hay que seguir mejorando los gráficos, escenarios y personajes y cómo se ven los vídeos»; automático)
Salido de mirar cuatro vídeos plano a plano: en uno de cada cuatro había un rótulo cortado por el borde o tapado por una cabeza.
- **Las letras, enteras o fuera** (`Words.ts`), también con la cámara puesta a mano (`plano`). El rótulo que se cortaría o que tapa alguien se corre por su propia tabla, encoge algo o, si no hay sitio, no sale: «COUNTY COURT» no se queda en «COUN…URT» detrás del juez. Se decide una vez por plano mirando siete
  momentos de él, y no se mueve mientras dura. Lo que tapa se mide con el dibujo de verdad (cabezas, coches, banderas), no a ojo.
- **Lo que ha escrito el guion no se quita nunca** (el `text` de una pieza): si no se puede correr, se corre el cuadro. Tampoco se toca lo que se mueve, lo que alguien lleva puesto o en la mano, lo menudo ni lo que se repite en fila; una chapa con su fondo se corre poco y los renglones de una lista (la carta de un
  puesto) casi nada; y si alguien solo pasa por delante, el rótulo se queda.
- **Quien está de pie sobre algo, está encima** (`Footing.standOn`): tarima, porche, bordillo o alfombrilla de 5 a 25 cm bajo sus pies lo suben solo, sin escribir `y`. Con `y` escrito, manda el sitio.
- **Quien va dentro de algo cabe debajo de su techo** (`Footing.underRoof`): si la cabeza lo atraviesa, baja hasta 28 cm o encoge como mucho a 0,82. Y la frente se queda detrás del parabrisas (`behindGlass`): ni cristal cruzándole la cara, ni nadie adelantado a través de un cristal (`Layers.panes`).
- **Nadie es medio cuerpo a la vista**: `legs: false` es para quien tiene algo delante que le tapa la cintura. El ensayo lo avisa: **CINTURA CORTADA** (cada 15 fotogramas), junto a **LETREROS CORTADOS**. Para quien está sentado con las piernas a la vista: `"legs": true, "seat": true` y su `y`.
- **El que espera en guardia y el que va de puntillas pisan el suelo** (`Gestures.ready`, `sneak`): las suelas no se meten debajo.
- **El pie descalzo en primer plano** (`hover_foot`) tiene su pernera, su tobillo y sus cinco dedos; el de Rocco, su pata.
- **Las manos en primer plano, de una pieza** (`BigHand.ts`, sobre `Soft.ts`): `bigHand(k, g, "open" | "back" | "grip" | "press", {skin, sleeve, nails})` y `phoneGrip(k, g, …)` para lo que se sujeta de frente (un móvil, una carta, un mando), que devuelve el pulgar para moverlo. Con sus pliegues, sus uñas y su
  manga. **En una pieza nueva no se hacen manos con bolas, cápsulas y cajas**; y para cualquier cosa de carne (una nariz, una oreja, un bicho blando), `Soft.softGeo` da una sola malla sin juntas.
- **Plantas** (`Garden.ts`): `leafyBush`, `hedgeRow`, `flowerBox`, `leafBall` y `bloom`. **Una bola verde no es un arbusto ni una canica una flor.**
- **Desde arriba, barbilla arriba** (`Framing.chinUp`): con la cámara en alto, quien mira hacia el público levanta la cara para que la visera no le tape los ojos. A su altura, el que mira al suelo o al móvil sigue mirándolo.
- **Lo que cuelga de una cuerda** lleva la cuerda marcada (`userData.cord = true`): así sigue contando como rótulo plano y baja de la boca (`Framing.chinsFree`).
- **Boca de duda** (`confused`): una «S» tumbada y torcida que se lee desde lejos; antes eran cuatro ondas en media boca.

## 55. El suelo de fuera, las plantas y la gente en la cama (31-12-2026, dentro de «hay que seguir mejorando los gráficos, escenarios y personajes y cómo se ven los vídeos»; automático, también para los sitios nuevos)
- **El suelo de fuera va dibujado** (`Turf.ts`), en todo sitio de exterior puesto a mano: césped de casa segado a dos verdes, matas con flores en las esquinas de abajo y al pie de lo que está plantado (la casa, el árbol, el buzón); en la acera, una hoja, una hierba entre las losas y, a veces, una grieta o
  una tapa; en la arena y la tierra, piedras y matas secas; en la nieve, dos trazos de ventisquero. Sale solo del color de `floor` y de lo que dice `desc` (casa, parque o jardín, césped segado; granja, bosque o cementerio, campo). **Nunca a los pies de nadie, en la franja del subtítulo ni donde no se ve la
  losa.** En lo que no es un sitio de verdad (una celda, un centro comercial, un túnel, los rayos de un cartel, un suelo morado) no pone nada. `"turf": false` en el sitio lo deja pelado.
- **Árboles, setos y arbustos con el borde festoneado menudo** (`FxShapes.leafShape`, `rim`): de cerca, los bultos grandes eran bolas lisas. El álamo (`Garden.poplarTop`) acaba en punta. **Las plantas de salón tienen hojas** (`Garden.broadLeaves`), una a una y con media hoja al sol. Flores de ventana y de
  césped, siempre `bloom`; ni canicas ni óvalos.
- **La línea es de lo que está delante** (`Cel.celLines`): lo que va sin línea (hierba, flores del suelo: `softMaterial`) tampoco la recibe de la casa que tiene detrás.
- **En la cama, tapado** (`Footing.tuckBeds`): quien está dentro de una `bed_front`, aunque el sitio lo ponga de pie o sentado detrás, sale con la manta por el pecho y el bulto de sus piernas. El que salta encima o se levanta, no.
- **De pie y a la vista, con sus piernas** (`Footing.openLegs`): `legs: false` ya no deja medio cuerpo flotando si no hay nada delante. En butacas, asientos de avión y bancos de furgoneta: `"legs"` sin poner, `"seat": true` y `y` 0.
- **Las letras no se salen de su pegatina** (`Words.reliefOf().tone`): al correrse, solo por los colores que ya tenían debajo. Y si lo único que las corta es el borde de abajo, se quedan.
- **Lo que va en el pecho, cosido al pecho** (`Worn.pinChest`): `chest_sticker`, `good_sticker`, `name_tag`, `name_sticker`, `gold_sticker` y `sash_on` puestos delante de alguien se pegan a su ropa, del lado que diga el sitio, enteros sobre la tela y por debajo de la barba, y se mueven con él. En un primerísimo plano de la propia chapa
  (cámara a menos de 2,2 m y centrada en ella) se queda donde la ponga el sitio. La tarjeta de colgar del cuello (`id_badge`) va por delante de los brazos y no se cose.

## 56. Lo que llena la pantalla: dibujos nítidos, el fondo como fondo y piezas grandes de verdad (31-12-2026, dentro de «hay que seguir mejorando los gráficos, escenarios y personajes y cómo se ven los vídeos»; automático)
- **Todo dibujo pegado a una pieza se pinta con los puntos que ocupa en pantalla** (`Sharp.ts`). Al montar el sitio se mide desde la cámara y el que saldría ampliado se vuelve a pintar más fino. En una pieza nueva, las texturas se hacen con `drawn`, `inked`, `painted`, `tex` o `hung`, que ya guardan cómo se
  pintan; una hecha a mano se envuelve en `repaintable(textura, ancho, alto, dibujo)`. **Nunca `new CanvasTexture` a secas para algo grande.**
- **El decorado lleva línea de fondo y no de personaje** (`Tidy.backdrops`, `userData.celSet`): fachadas, paredes, estanterías y lo grande que queda dos metros por detrás. Lo que hace algo en la escena (coches, animales, mesas, sofás, lo que se come o se lee) sigue con la suya, y un sitio puede pedirla con
  `"story": true` en la pieza. Las tablas de una casa ya no salen con la línea a trocitos (`Cel.ts`: lo que levanta un centímetro a seis metros no lleva línea).
- **Las sombras del propio cuerpo, solo de lo que está pegado** (`Cel.OWN_GAP`, 19 cm): la visera sobre la frente sí; una mano levantada ya no mancha la camisa.
- **Piezas grandes** (`Fronts.ts`): `tablecloth` (cae con pliegues y dobladillo), `plankTop` (madera con su veta), `doorLeaf` (paneles, tirador, bisagras), `hallway` y `corridor` (lo que se ve al abrir), `houseFront` (tejado, canalón, contraventanas, número, farol) y `carNose` (capó con nervios, faros, parrilla).
  **En una pieza nueva, una mesa vestida, una puerta, una casa o un coche de frente salen de aquí**, no de cajas.
- **Fondos** (`Vistas.ts`): `shelfRow` (ocho clases de producto, ninguna balda igual a otra, con su tira de precios), `skyline` (la ciudad a cuatro horas) y `seaRows` (olas en pico, con espuma, sin que se vea dónde acaban). El mar abierto llega hasta la cámara.
- **Por la ventana se ve un sitio** (`Outlook.ts`): el barrio, la calle, el campo, la montaña o el mar, según lo que diga la historia (`sceneOf`), con seis vistas de cada uno. La misma habitación tiene siempre la misma, y sale de sus colores y no de lo que se haya montado antes: cada trozo del vídeo lo dibuja una
  máquina distinta. Si el guion pone algo al otro lado del cristal, se ve eso.
- **De noche, la luz cae en la acera** (`Paint.litPanes`): cada escaparate, puerta o ventana encendida deja su charco delante (cuatro como mucho), y el asfalto es azul noche y no negro.
- **Nubes con forma** (`Sky.FORMS`): pocos bultos y de tamaños muy distintos. Las hojas de una planta no hacen sombra una a una: la mata deja una sola, limpia.

## 57. Los personajes de cerca: línea, ropa, manos y faldas (31-12-2026, dentro de «hay que seguir mejorando los gráficos, escenarios y personajes y cómo se ven los vídeos»; automático en los dos canales)
- **Un `actor` es del reparto** (`Toon3D.leads`): en los sitios puestos a mano Earl y los suyos llevaban el acabado de los figurantes. Ahora, la línea gorda de protagonista y sus sombras (la visera en la frente, el brazo en la camisa). La gente del sitio (`person`, `crowd`…) sigue con la fina. En un plano general la línea adelgaza con la
  distancia (de 5,5 a 14 m).
- **El brazo lleva su línea delante del cuerpo** (`Cel.ts`, `CEL_LIMB`): la manga del mismo color que la sudadera y la mano delante de la cara van siempre perfiladas. Lo que cuelga de un brazo lo sabe solo (`armSide`, `handRig`). **Una pieza de personaje nueva que sea un brazo se hace con `clayArm`**, no con cajas ni cilindros sueltos.
- **La ropa se arruga** (`Creases.ts`): dos pliegues que cruzan el codo o la rodilla al doblar, el bajo del pantalón sobre el zapato, la cintura y la axila. Salen del color de la prenda, con ella y sin poner nada. En una tela nueva que sea un tubo: `limb(…, {cloth: "arm" | "leg"})`; en un tronco, `trunkFolds`.
- **La muñeca sale de la manga** sin escalón, y se mide desde la mano: con los brazos cruzados o un abrazo ya no se abre un hueco. Lo que va cosido a una manga (lunares, parches) se mueve con ella (`Sleepwear.ride`).
- **Faldas, bajos y goma de la sudadera, por fuera de las piernas** (`Skirt.ts`): la falda es tela que cuelga (cada columna conserva su largo, y el bajo sube por el lado de la rodilla); `overLegs` aparta americanas, batas y sudaderas, y `hemLid` tapa el hueco de la cadera. Se colocan **al ir a pintar**, así que valen aunque
  otro mueva las piernas después de la pose. En una prenda nueva que caiga por fuera del pantalón: `cover(malla)`.
- **Los dedos van con la figura que se sostiene** (`Body.heldPose`): con el brazo quieto en una pose, la mano es la de esa pose y no la del segundo que marca el reloj.
- **Un dedo en alto se lee como lo que es**: callar (`shush`) es el índice de pie encima de los labios, hasta la nariz, con la palma hacia el público: el dedo en la orilla del puño y los demás recogidos a un solo lado. Nunca un dedo que sale del centro del puño con el dorso por delante. Para poner la yema en un punto exacto: `Gestures.oneAt`; para ladear la muñeca, `palmTo(…, turn)`.
- **Nada de rayitas**: lo que tiene dos caras en el mismo sitio (hojas, cintas) se mira por delante (`Toon3D.facing`); el canto de un tubo visto casi de lado no es un borde; una superficie que se retuerce (una barba) lleva caras de sobra. Lo que va en el suelo a un dedo de altura (`Turf`), sin línea.
- **Las alfombras no compiten** (`Dressing.calmRug`): el dibujo se queda, con la mitad de contraste y algo del color del suelo.
- **El haz de una farola no corta a nadie** (`Atmos.lampCone`): se dibuja a la profundidad del poste, así que quien está por delante lo tapa entero. Un haz nuevo en el que pueda haber gente se hace igual (`fanDepth`).
- **De noche, a quien está debajo de una farola le llega su luz** (`Paint.poolAt`, `Cel.poolGlow`): la piel deja de ser gris malva y sigue siendo de noche. Fuera del charco, como siempre.
- **El número de la casa** se cambia de lado si la puerta está abierta (`Fronts.houseFront`, `open`).

## 58. Lo que cantaba en los vídeos enteros: mesas, puertas, barba de abuelo, árboles y noche (31-12-2026, mirados plano a plano los cuatro programados para el 1 y el 2 de enero; automático en los dos canales)
- **Una mesa no es un tablón en el aire** (`KitSets.legsIn`): si cruza el cuadro de lado a lado y no se le ve ninguna pata, las patas se arriman hasta que se ven. En un despacho o en un juicio, con alguien detrás, va cerrada por delante hasta el suelo. `"legs": true` en la pieza `table` la deja abierta.
- **Una puerta va en la pared** (`KitSets.toWall`): la que un sitio deja suelta en medio de la habitación se lleva a la del fondo, al mismo sitio de la pantalla, y la ventana automática la esquiva. Se queda donde está si hay alguien pegado a ella o si es un primer plano.
- **Lo que va encima de una mesa se apoya en ella** (`Footing.onTables`): con `y` igual a la altura de la mesa vale; el tablero mide cinco centímetros y medio y antes se hundía la mitad.
- **Barba de abuelo**: `HeadBits.grandBeard(root, len)` (`len` en cráneos: 1,5 al pecho, 2,1 a la barriga). De una pieza, con su bigote, para cualquiera del reparto. Nunca bolas ni tubos colgando.
- **Árboles y piedras, con la luz limpia**: la copa y el tronco no reciben su propia sombra (salía a manchas); y solo cuenta como «cara plana» lo que es plano de verdad (`Cel.ts`, `celFlat`): en una curva muy abierta vista de cerca (una piedra, un capó) la luz hacía escalones.
- **Earl sin gorra, por detrás**: el pelo de la nuca acaba en redondo (`HeadBits.mulletGeo`).
- **Lo menudo que cuelga dentro de una pieza grande no deja sombra** (`Tidy.selfShade`): en la pared salía una mancha gris sin dueño. En una fachada, sí.
- **De noche nadie tiene cara de difunto** (`Cel.MOONLIT`): a la luz de la luna, la mitad del calor que da una farola.
- **Para un fondo nuevo**, lo que ya está dibujado: `tree`, `pine`, `palm`, `cactus`, `rock`, `hide_bush`, las casas (`porch_house`, `cottage`, `twin_houses`), `Garden.leafBall` para una mata y `Vistas.ts` para ciudad y mar. Una copa hecha con bolas aplastadas parece un platillo, y una casa sin nada al pie, flota.

## 59. Letreros, relojes, asientos y techos (31-12-2026, mirando los tres vídeos de Nochevieja; automático en los dos canales)
- **Cada letrero con su letra** (`Letters.ts`): lo escrito dentro del dibujo ya no va con la letra de los subtítulos. La elige sola por la pieza y por lo que pone: el bar y la panadería, cursiva; el juzgado y la lápida, de piedra; la caja, de plantilla; la calle, de señal; la nota de la nevera, a rotulador; la sala de juegos, de recreativa. Pantallas, móviles, números y la ropa de los personajes, como estaban. Para una familia de letreros nueva se añade su palabra en `BY_WORD` o su pieza en `BY_PIECE`; nunca se cambia la letra a mano en una pieza. El hueco no cambia: la letra nueva nunca ocupa más ancho que la de antes. Tipografía nueva: solo con licencia libre y su `LICENSE-….txt` al lado (el repo es público).
- **Los números de pantalla son números de pantalla** (`Digits.ts`): cuenta atrás, microondas, marcador y despertador, con su caja, sus rayas y su luz en la pared; quietos mientras no cambian. `segText`, `bigDigits`, `scoreFace`.
- **Un cartel apoyado en una mesa se queda encima** (`Framing.restOf`): para no tapar una barbilla baja lo que cuelga; lo que está apoyado, si acaso, encoge.
- **Las letras no se salen de su pegatina** (`Words.ts`): cuenta el color de verdad de lo que hay debajo, también en las piezas fundidas.
- **La cámara no se acerca si al acercarse corta una cara**: se queda en el encuadre de lejos.
- **Quien está dentro de un asiento, sentado, haga lo que haga** (`SitFit.SEAT_IN`): coger, leer, bostezar, gritar… Si la pieza lleva pared o mandos pegados, el asiento va en su propio grupo con `userData.asientos = true`; si no, no baja a su medida.
- **Las patas de los animales, de una pieza** (`Pieces7.beastLeg`): muslo, rodilla, caña y casco. Nunca dos tubos metidos uno en otro.
- **Techo oscuro en sala oscura**: en un sitio puesto a mano, sin `ceil`, lo pone la sala según su pared. Solo se escribe `ceil` cuando se quiere otro.
- **Humo, vapor y polvo, con `puff`; el fuego, con `flameGeo`** (`FxShapes.ts`). Ninguna bola suelta.
- **Una sala de mandos lleva cada cosa en su sitio** (`Pieces36.rocketSeat` de ejemplo): plancha con remaches, pantalla con algo dentro, reloj de aguja, botones en fila y palancas. Bolas de colores repartidas por la pared no son mandos.

## 60. Repaso de las piezas que más salen: asientos, ventanas, agua y manos (31-12-2026, mirados 223 sitios que cubren 358 piezas, los 114 con alguien sin piernas y 84 de los principales; automático en los dos canales)
- **En un banco, sentado en el banco** (`Footing.onBenches`): a quien está encima de un `van_bench` se le devuelven las piernas y se le sienta, aunque el sitio diga `"legs": false`. `"legs": false` es solo para quien va detrás o dentro de algo que lo tapa (mostrador, cama, coche); no deja óvalo de sombra en el suelo. De espaldas a la cámara, nunca sin piernas y hundido: de pie, de rodillas o sentado en el suelo (`pose: "sit"`, `y: -0.32`).
- **Una mesa, un mantel** (`Footing.oneCloth`): `food_spread` encima de una `dine_table` pone solo la comida.
- **Las ventanas que lleva una pieza enseñan un sitio de verdad** (`Panes.pane`): hora, sitio y reparto. Una ventana de la calle, vista desde fuera, con sus cortinas y algo dentro (`Panes.housePane`). Nunca un rectángulo de un color.
- **El agua lleva crestas** (`Water.ripples`), no palos blancos; quien cae, corona de gotas (`Panes.waterCrown`); una cascada, una sola lámina con sus hilos.
- **La mano de primer plano es `BigHand`** en cualquier pieza (`grip`, `back`, `press`, `open`): nunca cápsulas y bolas.
- **El resplandor no ocupa sitio** (`userData.halo`, `Stage.bulk`): el decorado de detrás se coloca contra el cuerpo de la pieza.
- **En el cielo no hay farolas**: con `city_under` o `cloud_run`, el decorado de calle no pone nada.
- **Las siglas, enteras** (`Letters.lowered`): «US MAIL», «TV», «ATM», «WOD». Una sigla nueva que vaya en cursiva se añade ahí.
- **Una puerta de luz** se hace con `Panes.doorLight`: rayos hasta el marco, resplandor y luz en el suelo.

## 61. Entre dos, tocándose de verdad (1-1-2027; automático en los dos canales)
- **Quien abraza, besa, cuchichea, da la mano, choca los cinco, sacude, empuja o da una palmada sabe dónde está el otro** (`Footing.pairUp`): en un plano puesto a mano se le busca solo a quien tiene delante, hacia donde mira y a su alcance (`REACH`). No hace falta escribir `pair` ni `gap`; si se escriben, mandan (`pair`: 1 = lo tiene a la derecha, -1 a la izquierda).
- **El abrazo rodea**: un brazo por delante y el otro por la espalda, y las dos caras al público. El brazo de la espalda sale siempre por detrás del otro (`torso.userData.rear`, `Clear.rearOf`) y no se adelanta con la hoja de su dueño (`Layers.rearArms`).
- **Darse la mano es cogerse**: la derecha de cada uno, palma con palma y el pulgar por encima; ni los nudillos chocando ni cuatro manos en medio (`Gestures.DUO.handshake`).
- **El móvil o la tarjeta que se le enseña a otro van de cara al público** (`SHOWN`).
- **La cámara puesta a mano se mira en su instante** (`userData.place`): lo que dependa de ella no puede depender de por qué fotograma empezó la máquina.
- **En un coche, con hombros** (`Footing.shoulders`): a quien va en un vehículo se le ve el cuello de la camisa; sube solo y, si no cabe bajo el techo, encogen algo todos los de dentro (hasta 0,84). Nunca una cabeza posada en el salpicadero.
- **Sentado al borde** (`SitFit`): quien está muy atrás en un sofá o un banco se echa hasta el canto y dobla las piernas, con los pies en el suelo. Las piernas estiradas son solo para el suelo, un reposapiés de verdad, un sillón con reposapiés o un asiento muy hondo, y nunca atraviesan lo que tienen delante.
- **Una manta en las piernas** (`blanket` o `lap_blanket` junto a alguien sentado) cae con sus pliegues y sus flecos, y deja ver los pies.

## 62. En el suelo, por el aire y tirando de otro (1-1-2027; automático en los dos canales)
- **Quien se tumba en un plano puesto a mano queda de cara al público** (`Lying.ts`): atravesado en la pantalla, con su manera según el ánimo (recostado, roque, rabieta, hecho un ovillo…), sin meterse en un mueble ni en los pies de otro y con la cara dentro del cuadro. No hace falta girarlo: `ry` solo dice hacia qué lado le queda la cabeza. Con `y`, `spin`, `rx` o `rz` en ese paso se queda como lo ponga el guion (en una cama, por ejemplo).
- **Quien se cae se queda donde cae**: `fall` y después `lie` en la misma `seq` es una sola acción; no se levanta para volver a tumbarse. Si donde iba a dar hay una mesa o la cara de otro, cae hacia el otro lado o por delante (`side` en el paso, para mandar).
- **La sombra acompaña al cuerpo** (`Tidy.longShade`): larga si está tendido, también en el aire.
- **Tirar de alguien es cogerlo** (`pull`): de pie, las dos manos en su antebrazo y el brazo del otro estirado (`Tugs.ts`); tumbado, por los tobillos (`Lying.hauled`): basta con ponerlo a menos de metro y medio de sus pies.
- **Lo que va cogido a alguien se mueve después que él**: una pieza con `hold` o `collar` y el nombre de un actor (la correa) se coloca cuando él ya está posado.
- **Volando o arrastrado (`rx`), con la cara a la vista** (`Framing.chinUp`): levanta la cabeza lo que va inclinado el cuerpo.

## 63. El catálogo de piezas, mirado una a una (1-1-2027, unas 330 piezas fotografiadas solas y a su medida; automático en los dos canales)
- **Lo que echa una tele es un dibujo de la serie** (`ShowToons.ts`): una `tv` o una `big_screen` sin `text` echan lo que toca en el sitio o lo que diga `"show"`: `cartoon` (el perro detrás del perrito caliente), `sport` (fútbol americano), `news` (el presentador y sus noticias), `dating` (la app de citas), `concert`, `space`, `quiz`, `bingo`, `chart`, `slide`, `startup`, `desk`, `game`, `slots`, `flights` y `snow` (sin señal). Un programa nuevo se dibuja igual: línea de tinta, dos tonos y personajes inventados; ninguna serie ni persona de verdad.
- **Letra sobre letra, no** (`Words.ts`): si un letrero cae encima de otro («REC · CAM 04» sobre el rótulo de la tienda de detrás), el de detrás se corre o se quita. Tampoco asoma por detrás del titular el número de la casa, ni por encima de un mapa o de un móvil el rótulo de la tienda que tapa. Las letras de un botón se quedan en medio del botón.
- **Lo que alguien lleva en brazos no le tapa la cara** (`Clutch.faceFree`): mirado desde la cámara, la tarta, la caja o la bolsa bajan solas hasta la barbilla, con las manos detrás. Si ni a la altura de la cintura deja ver la cara (una torre de platos más alta que él), se queda donde la puso el guion.
- **La cámara no se ladea si esconde un letrero** (`Stage.turnCamera`).
- **Un letrero sin sus letras no se queda en blanco** (`Words.boardsFor`): si no caben en el plano o alguien las tapa casi todo el rato, se va también el tablero que llevan detrás (o el cartel entero, con sus postes). Una pizarra con su marco y la pantalla de un móvil se quedan.
- **Lo que pone solo el motor no tapa un cartel del guion, ni la cámara lo corta al ladearse** (`Stage.ts`): cuentan también los que cuelga `wall_art` con letras (`t`).
- **El ensayo avisa de los «LETREROS TAPADOS»**: los que se leerían enteros si no tuvieran a alguien delante. Si es el del remate, se corre la pieza o la persona en `kit_places.json`. Lo que va pintado dentro de un dibujo (`drawn`) no lo ve: eso se mira en la hoja.
- **«Un cuadro cualquiera» no es siempre el mismo** (`WallHand.stock`): `frame` con `of: "boat"` o `"horse"` y sin chapita enseña el de esa casa (hay dieciséis, `WallArt.ts`). Si la escena va de barcos o de caballos, se queda el que pone el guion.
- **La mano de uno, nunca delante de la cara de otro** (`Clear.offFace`): mirado desde la cámara del plano, quien saluda, señala, celebra, saca músculo o pide algo con la palma abierta pasa la mano por fuera de la cara del de al lado y del de detrás. Sale solo; en un grupo se ven todas las caras.
- **Quien corre con algo lo lleva cogido** (`Clutch.ts`): lo ancho y plano (una tele, un cuadro), por el canto de abajo; el cable o la correa que cuelga no cuenta como la cosa.
- **El reflejo de un cristal no cae sobre una cara** (`Sight.glareOn`): la raya blanca de un parabrisas o de un escaparate se quita en los planos en que pasaría por encima de alguien. En una pieza nueva con cristal, la raya lleva `userData.brillo = true`.
- **Subido a algo, los pies encima** (`Footing.standOn`): a quien lleva una altura escrita a ojo (`y`) y queda metido unos centímetros en la plataforma, el camión o el escenario, se le sube hasta pisarlo.
- Una pieza nueva se mira sola antes de usarla: nada de bolas y cajas sueltas donde tendría que haber una forma (un montón de nieve es un lomo, no cinco pelotas; una recreativa tiene su perfil).

## 64. Lo que se ve al mirar setenta y ocho planos seguidos (1-1-2027)

- **Un cartel de la pared se ve entero** (`Words.ts`, los de `wall_art` con letras: `poster`, `stitch`, `hang`, `flights`, `neon`): si el borde del plano, otro letrero o la barra de la cortina lo cortan, se corre por la pared o encoge hasta el 60 %, sin pisar nada. De sesenta planos con cartel, en treinta y siete salía cortado por arriba. El que queda del todo fuera del plano no se mete.
- **Un letrero dibujado en un lienzo (`drawn` con letras) se mueve de una pieza** (`Words.signsFor`): el rótulo de un restaurante o el cartel de la oferta se corren y encogen con su chapa, su marco y lo que llevan dentro. Si el rótulo asoma a medias por arriba, con gente delante, y no cabe ni encogido, se queda fuera del plano. El que tiene patas, cuelga de algo o va en una cosa que se coge, no se toca. El ensayo dice `cartel cortado` cuando no ha encontrado sitio: ahí se corre la pieza o la cámara en `kit_places.json`.
- **Las letras de la calle de detrás, enteras o fuera** (`Words.ts`, lo que pone solo `Stage`): «LAUNDRY» o «19TH ST» partidos por el borde se corren por su tabla; si no caben, se van con ella.
- **Una pegatina se va entera** (`Words.boardsFor`): con sus letras se va la etiqueta y lo que lleva impreso. La solapa que le pasa por delante no es suya.
- **Ventanas altas** (`Stage.highWindow`, `KitSets.tallWindows`): en casas, pasillos, cocinas y hoteles, la ventana llega casi arriba con el mismo alféizar, y por encima de las cabezas se ve cielo, luna o casas en vez de pared lisa. Si en algún plano de esa habitación hay un cuadro, un cartel o un mueble ancho donde iría, se queda la de siempre en todos.
- **Quien despacha desde una ventana es del reparto** (`food_truck`: `cook` para elegir quién, `false` para nadie): nada de muñecos de bolas dentro de una pieza. Un hueco es un hueco de verdad (`slab` admite `shape.holes`), con lo suyo dentro y encendido de noche (`NightLit.shopLight`). Si el cocinero ya está fuera en ese plano, dentro no hay otro.
- **Dentro de un coche se ve el coche** (`Cabin.ts`): si el sitio es interior, dice que están en un coche, una furgoneta o un taxi («the back seat», «inside the cab») y hay un asiento (`van_bench` o `sofa`), detrás salen la luneta con la calle, los pilares, los cinturones y el techo; de noche, las farolas que quedan atrás («parked» en la descripción: quietas). Si en otro plano de ese coche hay algo colgado de la pared, en ninguno. `"ride": false` lo quita.
- **El vaho sale de la boca** (`breath`): sigue a quien tiene más cerca y se va hacia un lado, por debajo de los ojos. `free: true` lo deja donde lo pone el guion.

## 65. Las veintidós réplicas del 2, el 3 y el 4 de enero (1-1-2027; Luis: «quiero que los copies tal cual con nuestro estilo»)

- **Réplica = tal cual.** La misma historia, el mismo orden de planos, el mismo ritmo, el mismo giro y el mismo final que el viral, con nuestros dibujos, nuestros personajes y en inglés. Solo se reescriben las frases. Nada de marcas, caras ni personajes de otros. Manda sobre el §35 cuando Luis pase un vídeo o pida «virales de estos días»; los guiones propios que salieron de ahí están en `ideas/reserva/2027-01-01-guiones.md`.
- **Cortes de tierra** (`Pieces42.ts`): `plot_cut` (una parcela: cavar, hormigón, paredes, tejado, barro que la hunde), `car_den` (el coche enterrado bajo el césped), `loop_cut` (el rizo debajo del barrio), `shovel_rock`. Cara de delante en z 0: quien está arriba pisa el césped a y 2,9.
- **La casa que se muda**: `roll_house` (vigas, ruedas, cortacésped, tren, barriles, cohetes; por tramos), `big_lake`, `mega_flamingo`, `flip_kitchen`, `home_brain`, `moon_field`, `moon_window`, `float_pair`.
- **Piso de arriba y piso de abajo** (`Pieces43.ts`): `flat_stack` (dos pisos en corte: `h` es el techo de uno y el suelo del otro), `jack_big`, `low_ceil`, `bell_baby`, `saw_closet`. Calle y camino: `walk_light`, `cream_truck`, `squeak_shoes`, `snack_counter`, `kick_scooter`, `peloton` (se caen en cadena con `crash`), `little_stick`, `grawlix` (palabrotas con símbolos).
- **Vecinos** (`Pieces44.ts`): `yard_line` (la valla que se corre, con sus dos céspedes), `growl_hole`, `jet_lift`, `town_below` (el barrio desde arriba), `pie_app`, `star_row` (la nota que sube), `pie_splat`, `big_pie`, `grave_garden`, `frogs`, `door_gap`, `ex_list`, `face_bus` (su cara en el autobús).
- **Ojos cerrados estando sentado o de pie**: `asleep: true` en el paso; tardan 0,9 s en cerrarse del todo desde que entra el paso. Para que ya estén cerrados con la frase, el paso empieza antes del plano (`t: -0.4`).
- **Una cosa ancha, entera**: un rizo, una casa con sus cohetes o un anuncio se encuadran por su ancho en el momento más cerrado del plano (la cámara acaba un 10 % más cerca), no en el primero.
- **El prefijo de dos letras de los sitios no se reutiliza**: al montar el del túnel se llevó por delante los 22 sitios del viaje de la compra (27-12). Antes de elegirlo, mirar que no haya otros con él.

## 66. Lo que le llega al móvil y los vídeos de anoche (1-1-2027, el vídeo que mandó Luis: el amigo que te manda seis vídeos)

- **Una escena grabada con el móvil** (`"film"` en el beat, `PhoneFilm.tsx`): `{"time": "2:08 AM", "n": "1/6", "say": [{"t": "OPERATION: WALLET", "at": "m0"}]}`. La hora con su punto rojo, «1/6» y hasta dos rótulos cortos que saltan en su palabra (`"red": true`, en rojo). El letrero grande del sitio va por debajo de y 0,16: si no, la hora lo tapa.
- **Le llega algo** (`"ping"`): el mensaje (`from`, `msg` ≤ 40 letras, `more` «6 VIDEOS», `thumb` la miniatura que con `open_at` se abre hasta llenar la pantalla) o el aviso de un pago (`pay`: `to`, `time`, `amount`, `note` ≤ 16 letras, con `amount_at` y `note_at`). Con `at: -2` ya estaba puesto. Vibra y suena solo.
- **Silencio de verdad mientras suena el móvil**: `pause_before` llega a 2,2 s si el último plano de la escena anterior lleva `ping`. Sin móvil, 0,8 como siempre.
- **Quien cuenta sin salir**: una voz de `channel.json` con `"piece": true` (`bro`, el amigo que graba) habla si alguna pieza del plano lleva `voice: "bro"`; vale la propia cámara (`plano`).
- **Piezas** (`Pieces45.ts`): `messy_room` (la cama deshecha; se sienta uno en el borde), `club_bar`, `club_door` (`sign: false`, sin letrero), `taco_stand`, `card_reader` (el datáfono: `tap`, `no`, `flip`, `tap2`, `no2`), `round_about` (desde arriba o de cerca), `cab_back` (el taxi por detrás; con `legs` cae él de cabeza en el maletero), `pee_arc`. Objeto `license`, chaqueta `outfit: {"kind": "zip"}` y gesto `zip` (pelearse con la cremallera).
- **Mirar el móvil** es `hold_up` con el móvil y `glance: "right"`; `phone` es hablar por teléfono.
- **Quien empieza el plano subido a algo ya está ahí en el primer fotograma** (`KitSets.play`): la altura del primer paso de `seq` vale desde que entra el plano. Antes subía medio segundo desde el suelo, atravesando el porche.

## 67. Planos mudos, el bosque y la búsqueda (2-1-2027, el vídeo que mandó Luis: el que va tan fumado que se apunta a buscarse a sí mismo)

- **Un plano mudo** (`"mute": 1.0` en el beat, de 0,4 a 1,8 s): un gag que se ve sin que nadie hable. No lleva `on` ni marcas (sus tiempos, en segundos desde que entra), va entre dos frases, nunca el primero de una escena ni el último del
  vídeo, y solo con la cámara puesta a mano. Seguidos, 5 s como mucho; en todo el vídeo, 12. La voz espera sola. Los que se hacen virales tienen entre dos y cuatro segundos seguidos de gags sin voz a mitad del vídeo.
- **Palabras de cómic** (`onoma_pop`: `t`, `s` alto en metros, `rot`, `at`, `until`, `c` y `c2` los colores): PSSS!, SNIFF SNIFF, CLICK!, BEEP!, CRAAACK! Suenan a lo que dicen. En un plano de distancia `d`, lo que está a z 0,5 se sale por
  arriba a partir de y = 1,30 + 0,35 × d.
- **La linterna apunta a algo** (`torch_at`: de `a` a `b`, con su haz; la mano, fijada en `a` con `paw`): el objeto de mano `flashlight` mira siempre hacia fuera. De frente, `torch_front` con `lamp_flare` (el destello que no deja ver la cara).
- **Dónde está el pecho de Earl**: a y 0,82; la barbilla, a y 1,0; los ojos, a y 1,3; lo alto de la gorra, a y 1,65. Una mano fijada a y 1,05 le tapa la boca.
- **Primerísimos planos**: los ojos, `V(0, 1.28, 0, 1.15)` con `"face": true` en el `plano` (la cámara no suelta los dos ojos: quien va fumado se balancea un palmo y gira la cabeza, y a un metro se le iba uno del cuadro); la barba, `V(0, 1.04, 0, 1.1)`; una medalla o la camisa, `V(0, .72, 0, 1.2)`.
- **Guardabosques**: gorro `ranger` (trae su uniforme verde con la banda RANGER y la placa; `ranger_off`, el uniforme sin sombrero, con el objeto `ranger_hat` en la mano). Gentío: `crowd_sea` con `uniform: "ranger"`, `lit` (cada uno con su
  luz), `acts` ([gesto, cara]…) y `same` (todos la misma persona: `"cop"`, la cara del jefe).
- **Ropa**: `outfit: {"kind": "hivis"}` (chaleco de voluntario con el silbato; `num`: `nowhistle`, `open` para enseñar la camisa, `medal` con lo que dice la medalla en `text`); el perro, `outfit: {"kind": "rescue", "text": ["SEARCH"]}`. Gorro `whistle`: el silbato en la boca.
- **Gesto `listen`**: la mano detrás de la oreja, atento.
- **Piezas** (`Pieces46.ts`): `night_woods` (`day`, `dusk`), `big_trunk` (`shelf: false` si lleva un cartel), `rock_lift`, `signup_sheet`, `missing_poster`, `ranger_ring` y `chase_ring` (desde arriba), `bear_open`, `mission_room`, `sat_view`, `saw_trunk`, `trees_fall`,
  `stump_field` (`dusk`), `sock_casket` (el calcetín va tumbado con la punta hacia arriba, como quien está de cuerpo presente: de perfil no se sabía qué era), `our_earl`, `debt_wreath`, `hats_up`, `loose_hat`, `ray_burst` (los rayos del momento del héroe), `big_horn` (el megáfono en la cara), `light_beam`, `soft_glow`.
- **Andar hasta un sitio**: `seq` con `to` tarda 1 s si no se le dice `T`; al llegar, junta los pies. Si la frase cuenta que anda durante todo el plano, el destino, lejos, y `T`, lo que dura el plano.
- **Antes de dar por bueno un vídeo, la vista previa animada entera en tiras de seis fotogramas por segundo** (`animatica.py` y `ffmpeg … fps=6,tile=21x6`): enseña lo que no enseña la hoja de planos (a quién se le va un ojo del cuadro, quién se queda parado
  a media zancada, qué letrero se tapa a mitad).
- **El último plano no se queda en foto**: después de la última palabra quedan dos segundos. Algo tiene que pasar en ellos: la cámara se echa atrás y se le ve la cara (`via` con `m0+.7`, `m0+1.3`), el vecino aprieta el taladro (`jack_big` con `on`), la secadora asiente.
- **Quien se sienta, con su asiento**: en un plano a mano, `G("sit")` lleva siempre la silla, el sofá o el cubo debajo.
- **Quien va dentro de algo que llega, llega con ello**: si el coche entra con `x: [[0, -2.6], ["m0+.1", 0]]`, quien conduce lleva los mismos tramos (`q(0, …, to=…)` y el paso siguiente en `m0+.1`). Quieta en su sitio, la madre flotaba en la calle con el volante
  en las manos medio segundo antes de que llegara su furgoneta.
- **Detrás de una puerta (`door_in`) no cabe nadie**: lo que se ve al abrirla es un fondo pintado, así que quien abre está delante de la hoja. El plano empieza con la hoja ya a medio abrir (`open: [[0, -1.02], [.22, -1.36]]`); cerrada, lo atravesaba al girar. Abierta
  del todo, `-1.52`: con menos, la hoja queda en medio de sus manos.
- **En el patinete, las dos manos en los puños** (`paw` con dos puntos; en `kick_scooter`, x + 0,33, y 1,0, z ± 0,21). Cuando se mueve él, el gesto `grab`.
- **Quien asoma a una ventana apoya la cintura en la repisa**, no por debajo de ella: se veía el corte de la sudadera pegado a la pared.
- **Dos avisos más en el ensayo**: `MANOS QUE ASOMAN` (entre el codo y la mano hay una pared o una chapa, y la mano se ve al otro lado) y `CINTURA CORTADA` también a los cinco fotogramas de entrar el plano. Dentro de un vehículo, el cuerpo, a 0,6 m o más de la chapa.
- **El vídeo terminado también se mira en tiras** (cuatro por segundo) antes de darlo por bueno: los tiempos de la voz buena no son los de la vista previa.
- **La voz nueva no se graba nunca desde una rama**: `voz.yml` termina guardando en `main` y se llevaría detrás el motor sin probar. Las voces las graba el lote, o `auto-produce` con su clave.
