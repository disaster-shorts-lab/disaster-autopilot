# Guía para Claudio · motor común de humor 3D

**Qué probar primero.** Enseña el primer segundo sin audio en un teléfono. Tiene que entenderse quién tiene el problema, qué acaba de pasar y por qué es ridículo. Después escucha solo el audio. La primera frase debe sonar como una persona metida en el lío. Si hay que esperar al segundo plano para entenderlo, reescribe la entrada.

El código vive en `disaster-shorts-lab/disaster-autopilot`, rama de trabajo `astra/mejoras-motor`, base `85dfbdf`. El otro canal recibe el motor por sincronización tras integrar en `main`. No edites su copia ni sus flujos. No cambies `channel.json`, los episodios históricos, los registros, el estado de pausa ni las claves al probar.

## 1. Qué indican los datos

En el análisis del 14 de diciembre, la mediana de TikTok fue 273 visitas y 11,6 % visto. En Instagram fue 46,1 % visto y en YouTube 1.237 visitas. Son medidas diferentes. El porcentaje medio no permite saber en qué fotograma se fueron ni demuestra que los gráficos causaran el abandono.

Se revisaron diez guiones recientes del primer canal, incluidos archivos que eran revisiones, y siete del segundo, las métricas y el estado de las pruebas. Ocho de los diez primeros pedían un latigazo al abrir, aunque el motor ya lo anulaba. Seguían entrando poses en reposo, planos de un objeto sin protagonista y titulares que competían con el decorado. La revisión de fotogramas podía saltarse la portada. Las incidencias del carril de pruebas incluían superposiciones de texto y errores de render o revisión.

La espiral de referencia llega a cuatro o cinco giros en 22 segundos. El ejemplo de Las Vegas tenía 118 palabras y 21 beats. Conviene eliminar la introducción y pagar el primer chiste antes del segundo giro. La referencia de paranoia gana ritmo con caras, textos breves y cambios frecuentes. El modo de una palabra podía desaparecer justo en las escenas 3D.

## 2. Qué cambia por defecto

- **Portada.** En humor nuevo desde el 15 de diciembre de 2026, exige un escenario 3D, titular visible, protagonista y pose activa. Empieza por la reacción y deja el detalle para después. El titular y el personaje se revisan también en la imagen cero. Los episodios anteriores conservan la excepción de portada. La comprobación de estructura no garantiza que el chiste funcione.
- **Actuación.** Las poses empiezan con una intención visible. Se anclan los pies en la celebración. Las caricaturas se mueven y se retiran al cambiar el reparto. La camisa del turista lleva flores sobre el material. Usa solo personajes y caricaturas aprobados para el canal.
- **Cámara.** Se corrige el encuadre tras el movimiento. La referencia de altura es una persona de 1,8 m y el límite normal es un tercio de pantalla. Se reserva espacio al titular en el primer plano. Solo se permite `face` en pruebas, con `exp.camera = closeup`, sin `insert`, con separación y como máximo en un tercio de los beats.
- **Ritmo.** El plan de cámara añade cambios cerca de palabras, con un máximo de 2,2 segundos por composición. En paranoia apunta a 1,3 segundos. No se repiten ni el gesto, ni el titular, ni el golpe de sonido por añadir un cambio. Revisa y aprueba de nuevo la hoja si se modifica el plan.
- **Escenarios.** Más luz en `toon_streamer` y `toon_clubhall`, castillo más lejano en `toon_themepark`, pantalla con contenido en `toon_techstore` y rótulo más bajo en `toon_hollywood`. La pasada de normales ya no recalcula sombras. Se conservan las sombras de color, la resolución y la calidad de salida.
- **Subtítulos.** El karaoke agrupa hasta tres palabras según el ancho de Montserrat. Una palabra larga se ajusta al ancho disponible. El modo de una palabra vuelve a mostrarse sobre el mundo 3D. Comprueba los márgenes con la interfaz de la red en un teléfono.
- **Voz.** Se mantienen las voces y los estilos explícitos del canal. La espiral arranca en plena crisis, sube de sorpresa y remata en tono seco. La paranoia se cuenta de cerca, como un secreto. La voz entra normalmente a los dos fotogramas y respeta las pausas expresas. El fundido de 15 ms forma parte del silencio recortado y conserva los bordes de las sílabas.
- **Boca y mezcla.** La boca sigue los sonidos de cada palabra colocados en la voz limpia (`lips.track`, 26-12-2026) y su volumen; las palabras fuertes mueven cabeza, manos y cuerpo. La vista muda estima sílabas. La música baja cuando habla el personaje mediante la compresión existente. Se controla el pico de los golpes antes de escribir los efectos y se conserva la normalización final a −14 LUFS.

## 3. Qué se puede activar

El plan asigna una variante por vídeo. En un episodio de humor, si `exp.upgrade` es `cartoon_face`, guarda `"upgrades": ["cartoon_face"]`. Para `none`, deja `"upgrades": []`. En el carril de pruebas el motor lo rellena. Para una comparación limpia mantén también iguales el tipo de historia, la duración aproximada y la franja. El plan puede variar otras piezas, por lo que su informe por sí solo no demuestra causalidad.

| Opción | Uso |
|---|---|
| `hook_30` | Solo pruebas. Calcula 30 imágenes del mundo 3D durante el primer segundo y vuelve a 15. El reloj no se reinicia al cambiar de escena. |
| `smooth_30` | Solo en la vista local. Mundo, cámara y personajes se calculan cada fotograma. Deshabilitado en el banco y bloqueado en validación hasta medir el coste de un vídeo completo. |
| `hook_freeze` | Congela el gesto 0,4 s y lo señala en una portada normal. Elige un personaje solo y un titular corto. Compáralo por separado con la apertura en movimiento. |
| `cartoon_face` | Susto con ojos y sudor, vena de enfado o rubor según el ánimo. |
| `squash_stretch` | Compresión y rebote del torso con pánico, celebración, retroceso o susto. |
| `rim_light` | Contorno suave en el material del reparto. Útil sobre paredes oscuras. |
| `impact_frame` | Tres fotogramas de líneas y destello en la revelación o el último beat, nunca en la apertura. |
| `pop_words` | Destaca la última palabra hablada de la escena. Haz que sea el remate y evita palabras de relleno al final. |
| `cam_sfx` | Barrido para un latigazo efectivo, golpe para una aproximación brusca a un objeto y acento si se pronuncia la palabra destacada en el plano final. |

La salida sigue a 30 FPS y 1080 × 1920, con lienzo 3D a 810 × 1440. La base actualiza el mundo 15 veces por segundo. El titular y los subtítulos siguen a 30. El objetivo es que cada imagen adicional tenga movimiento real. No se ha añadido interpolación.

## 4. Cómo escribir el siguiente guion

El cambio está en `cutaway/engine/testlane.py`, donde se construyen las instrucciones para `nave/bots/ia.py`. Se respetan la idea sin usar, el arranque sugerido, el narrador, los escenarios y las restricciones del plan. El archivo de foco contiene 60 ideas. No se ha editado la nave.

Para una espiral, abre con una consecuencia visual, encadena cuatro cambios que empeoren la situación, inserta un dato imposible que sea obviamente una broma y acaba recuperando el gesto en un lugar concreto de EE. UU. En POV elige una misión mínima, convierte una señal cotidiana en sospecha y reserva la reacción facial para el peor momento. Nada de famosos reales, logos auténticos, víctimas o preguntas finales con dos opciones.

El validador comprueba que las frases aporten vocabulario nuevo y rechaza cierres genéricos. Cambiar solo el día o el importe no basta. La revisión humana debe decidir si cada frase hace gracia, si hay una escalada real y si se entiende el acto físico.

## 5. Comprobaciones y reproducción

Desde la raíz del motor, con las dependencias del proyecto y Chromium instalados, se pueden ejecutar las siguientes comprobaciones locales.

```bash
python -m pytest cutaway/tests -q
node cutaway/render/tools/check_sets.mjs
(cd cutaway/render && npx tsc --noEmit -p tsconfig.json)
export REMOTION_BROWSER_EXECUTABLE=/usr/bin/chromium
EP=episodes/2026-12-14-brain-chip-01-en.json
python -m cutaway.engine.preview "$EP" --out /tmp/portada-base
python -m cutaway.engine.preview "$EP" --upgrade hook_30 --out /tmp/portada-30
python -m cutaway.engine.preview "$EP" --upgrade rim_light --upgrade cartoon_face --out /tmp/cara
python -m cutaway.engine.experiments report
python -m cutaway.engine.learn
```

La vista previa sustituye las opciones en memoria. Una hoja permite revisar la composición. Para verificar fluidez hacen falta fotogramas consecutivos. Las capturas de comparaciones técnicas se hicieron en copias temporales, sin cambiar episodios.

**Resultados.** El motor pasó sus 256 pruebas con tres avisos de bibliotecas antiguas. Los 228 escenarios pasaron el control físico y TypeScript terminó sin errores. La hoja del episodio del chip contiene 19 capturas. No hubo errores y quedaron tres avisos sobre las cifras 10, 90 y 100 del titular, ausentes de voz y datos de respaldo. Se conservó el episodio. La instalación temporal con la configuración del segundo canal dio 199 pruebas correctas y 14 omitidas por dependencias o alcance del canal. Se compararon el archivo de canal, los episodios, la pausa y la sincronización. No se ejecutó el flujo remoto.

**Medición.** En una máquina local de dos núcleos, Chromium y WebGL por software, un proceso, se midieron los fotogramas 0–59 de una escena de pasillo con gesto de pánico y entrada del turista. Incluye arranque y captura JPEG, sin producción de vídeo ni voz. Se compararon los mismos datos, variando solo los efectos de prueba.

| Variante | Tiempo de 60 fotogramas | Imágenes 3D distintas en el primer segundo |
|---|---:|---:|
| Motor anterior `85dfbdf` | 58,2 s | 15 |
| Base de la propuesta | 63,2 s | 15 |
| Solo `hook_30` | 72,2 s | 30 |
| `smooth_30` + luz, caras, rebote e impacto | 86,1 s | 30 |

Se comparó el cambio medio de brillo entre capturas consecutivas en la zona del personaje, fuera del texto. No se atribuye al aumento de FPS todo el coste de la última fila. Un ensayo intermedio con portada congelada, caras, rebote, impacto y palabra destacada tardó 61,3 s. Una mezcla de diez segundos de señales sintéticas pasó por los mismos filtros y la codificación AAC. Se midieron −14,1 LUFS y pico real de −6,0 dB. Quedan por comprobar el límite de diez minutos en Actions y la naturalidad de una toma de voz real.

## 6. Seguridad y aprendizaje

Se añadieron 21 filas a `docs/errores.md`. Hay controles para portada, animación y cámara, escenarios, karaoke, mezclas, pausas, guiones, datos y producción. Los fallos de estructura vuelven a la ronda de corrección. La revisión visual exige un sí booleano y una lista de problemas vacía. Si falta información de la cola de Buffer, la reserva se detiene. Si falla el quinto envío del registro a Git, el flujo marca error. Antes de reintentar un envío de ese tipo, comprueba si el vídeo ya quedó programado.

Se mantienen el límite de Buffer, el uso de claves separadas y la ruta de YouTube. No se validaron cuentas en vivo ni se introdujo un contador nuevo de YouTube. Nunca envíes un tercer Short por Buffer en 24 horas. Las pruebas solo corresponden a TikTok e Instagram. `PAUSA_PRUEBAS` sigue vigente.

El banco compara medianas desde las 24 horas reales de medición. La producción se orienta por visitas de YouTube y las pruebas por porcentaje visto en TikTok. Instagram se muestra aparte. Con al menos tres resultados por opción se favorece la que supera la mediana. Se puede apartar una que quede por debajo de la mitad si otra alcanza al menos la mediana. El foco del canal se respeta. `learn` separa redes, unidades y carriles a los tres días, con excepción de registros históricos sin fecha en su resumen descriptivo.

## 7. Decisiones pendientes y siguiente orden de trabajo

1. Revisar la primera imagen en móvil y resolver los avisos de cifras en guiones nuevos. Integrar únicamente mediante revisión del PR.
2. Con autorización, escuchar una toma real por voz y revisar pausas y apertura de boca, sobre todo con palabras que empiecen por p, b o m.
3. Medir un episodio completo en el entorno de dos núcleos de Actions con autorización. Mantener `smooth_30` bloqueado hasta demostrar que respeta diez minutos sin reducir calidad.
4. Mostrar una prueba manual a Luis. Tras su visto bueno, comparar la base, `hook_30` y `hook_freeze` con historias comparables y una sola diferencia gráfica. No reactivar automáticamente las pruebas.
5. Con muestras suficientes, comparar porcentaje visto, segundos y abandono al principio si la red ofrece esa curva. Elegir la mejor apertura antes de probar el gesto y la voz por separado. Rehacer para YouTube solo lo que destaque.

Quedan pendientes las partículas físicas de impacto, un resplandor adicional y una biblioteca mayor de poses y transiciones. No se han introducido personajes ni estilos nuevos. Una mejora estética permanente, la reactivación de las pruebas y cualquier operación de producción necesitan la decisión del responsable del canal. Ninguna medición local garantiza viralidad.
