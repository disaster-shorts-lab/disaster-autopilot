# Los efectos sueltos: qué eran y qué son (26-12-2026)

Claude no oye. El 25-12 los sonidos se mandaron a ciegas al oído de Gemini y la mitad no se reconocía; el 26-12 se instaló además un reconocedor local (CED, 527 clases de sonido, sin cuota) que
dice a qué se parece cada uno y cuánto (0–1). Con él se midieron todos los efectos del motor y se eligieron, entre 2.700 grabaciones de dominio público, los trozos que mejor se reconocen solos.
De dónde sale cada uno: `cutaway/sfx_lib/NOTICE.md`. Para rehacerlos o cambiar uno: `scripts/dev/build_takes.py`.

Acierto = cuánto lo reconoce el oído automático como lo que es, de 0 a 1, de media en cinco variantes de cada uno.

| suena cuando… | antes parecía | acierto antes | acierto ahora |
|---|---|---|---|
| maúlla el gato (`meow`) | un roedor | 0,10 | **0,92** |
| pasa el helicóptero (`rotor`) | un vehículo | 0,00 | **0,88** |
| ronca (`snore`) | unas veces ronquido y otras pedo | 0,60 | **0,83** |
| aplauden (`applause`) | petardos | 0,00 | **0,81** |
| rebota (muelle) (`boing`) | un sintetizador | 0,00 | **0,80** |
| sube la cremallera (`zipper`) | unas veces sí y otras no | 0,36 | **0,79** |
| se rompe un cristal (`glass`) | un golpe | 0,16 | **0,68** |
| chirría la puerta (`creak`) | nada en concreto | 0,02 | **0,63** |
| se estrella algo (`crash`) | un cristal lejano | 0,25 | **0,61** |
| pasa la aspiradora (`vacuum`) | un espray | 0,38 | **0,56** |
| da una bofetada (`slap`) | un tambor | 0,01 | **0,50** |
| da un portazo (`slam`) | un tambor | 0,12 | **0,46** |
| apura la pajita (`slurp`) | nada | 0,03 | **0,44** |
| se asustan (`gasp`) | un soplido | 0,21 | **0,43** |
| eructa (`burp`) | un pedo | 0,00 | **0,40** |
| corre el agua (`water`) | una caja de ritmos | 0,02 | **0,38** |
| da un martillazo (`hammer`) | música | 0,00 | **0,36** |
| llora la gente (`sobs`) | risas | 0,03 | **0,35** |
| escribe (`scribble`) | un sonajero | 0,00 | **0,35** |
| cae al agua (`splash`) | un golpe | 0,13 | **0,34** |
| se cae (silbato) (`fall_whistle`) | un tono puro | 0,00 | **0,33** |
| hacen una foto (`shutter`) | un clic | 0,05 | **0,31** |
| caen piezas de metal (`clatter`) | un golpe | 0,06 | **0,27** |
| arrugan papel (`paper`) | interferencias | 0,00 | **0,26** |
| tiran de la cinta (`tape`) | un zumbido | 0,00 | **0,22** |
| muerde (`crunch`) | un crujido raro | 0,00 | **0,20** |
| rasgan papel (`rip`) | interferencias | 0,00 | **0,17** |

El golpe en el cuerpo (`thump`, `thud`) era una caja de ritmos, siempre igual y unas ciento setenta veces en 26 minutos: ahora son cinco golpes grabados distintos.

Nuevos, para `snd` en una pieza del sitio y para «se oye lo que se dice»: `cow`, `pig`, `sheep`, `rooster`, `hen`, `crow`, `frog`, `fly`, `baby`, `sneeze`, `cough`, `flush`, `typing`, `train`, `chainsaw`, `saw`,
`fireworks`, `toothbrush`, `church_bell`, `ring_clock`, `applause`, `coins`, `clink_cup`, `heart`, `whistle_up`, `snort`, `pen`, `door_big`, `knock` (casi todos por encima de 0,6).

Desde el 26-12 por la tarde suena también lo que rueda o lleva motor, todo el plano (`foley.WHEELS`): el carro de la compra (`roll_cart`), el cortacésped (`mower`, 0,64), el coche (`engine_car`), la moto de agua
(`engine_boat`), y el carrito, la carretilla que chirría, la carretilla de cajas y el cubo (`roll_hard`). Y si la frase dice «mows the lawn», «jet ski» o «starts the car», aunque no se vea.

**El hipo** (`hic`, 28-12-2026): un «hic!» dicho por la voz local (Kokoro) que sube de tono y se corta. A ciegas, Gemini oye «a cartoon hiccup sound effect» en las tres (8 de 10); la síntesis no la reconocía nadie y el trozo de tos grabada le sonaba a
tos o a esfuerzo. Lo pone el estado de borracho en las pausas de la voz (NORMAS §41), con una pompa que revienta un segundo después; suena también si la frase dice «hiccup».

Siguen flojos (no se reconocen solos; no apoyar un gag solo en ellos): el público gritando (`screams`), las gaviotas (`gulls`), la impresora (`printer`), la puerta que tiembla (`rattle`) y la cerilla (`strike`). La sartén (`sizzle`) y la
tapa del cubo (`lid`) son ya grabaciones, y `pills` es el bote de pastillas.

**A ciegas** (Gemini, solo la pista de efectos de siete vídeos ya publicados, sin saber cuál es cuál y en los dos órdenes; tres tandas, 24 notas cada uno): los de antes 6,0 de media; los de ahora, 7,3. En la mezcla
completa, empate: la voz y la música mandan más que los efectos. Para repetirlo: `python3 -m cutaway.engine.oido --ab-fx antes.mp3 ahora.mp3` (con `antes.txt` al lado, lo que se dice y cuándo).

**Todos igual de fuertes**: lo que es todo picos (rasgar papel, monedas, teclas, papel arrugado) se quedaba hasta catorce decibelios por debajo y en la mezcla no existía; `piece_sounds._loud` le aplasta los picos.
**El soplido** de los cortes y de la cámara (`sfx.whoosh`, unas veinte veces por minuto) baja de tono al alejarse, y uno de cada tres sube al llegar; el golpe del corte seco (`sfx2._bump`) es un porrazo grabado, no un bombo.
