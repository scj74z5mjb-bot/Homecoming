# Respuestas al audio del 27 oct

Vi las 15 capturas (están en tus adjuntos del 27 oct, no en el repo). Aquí van tus dudas de diseño, una por una. Lo de código se lo pasé a App.

**Todo texto nuevo de este documento es una propuesta.** Necesita tu sí, va al spec primero y lleva su inglés. Lo mismo para cada cambio visual.

## La regla de fondo: cajitas o líneas

- **Cajitas:** números sueltos que comparás de un vistazo. Cada cajita se lee sola. Ejemplo: «Sus datos» y el historial de la hoja del Carro, como están hoy en la app.
- **Líneas (filas):** una lista o una cuenta que se lee de arriba abajo, donde el orden importa. Ejemplo: los pagos anotados.
- **Campo:** cuando escribís un número, no van cajitas. Las cajitas muestran, no piden.

Con esa regla contesto lo demás.

## «Por día»: está bien con líneas

Es una cuenta: lo que te queda, entre 31 días, da ₡1,332, redondeado ₡1,300. Se lee como un recibo. En cajitas se rompe la cuenta: verías tres números sueltos sin el «entre» que los une. No cambiaría nada.

## «Lo básico»: está bien así

Es un campo para escribir un número. No lleva cajitas. Las dos frases de «no lo sumés aquí» evitan que cuentes dos veces lo mismo; por eso las dejaría.

## «¿Cuál me conviene?»: tenés razón, está enredado

El 7 oct dijiste «la de cual me conviene no necesita cambios» (LENGUAJE 19). Hoy, leída otra vez, te doy la razón. Tiene tres problemas:

1. Las dos frases en negrita parecen órdenes («Primero la que cobra más intereses:»), no nombres de caminos.
2. Dice por cuál deuda empieza tu plan, pero no cuál de los dos caminos elegiste.
3. «La ves en cero antes» es una figura. Cuesta entenderla.

**Propuesta (recomendada):** dos cajitas lado a lado, porque son dos caminos que comparás. La tuya lleva una marca «Tu plan».

| Cajita | Título | Línea |
|---|---|---|
| 1 | La más cara | Cobra más intereses. Casi siempre pagás menos. |
| 2 | La más pequeña | Es la que menos debés. Terminás una más rápido. |

Arriba queda «Tu plan empieza por Tarjeta BAC.». «La más cara» y «La más pequeña» ya se usan en la app («La más cara primero»).

## «Debés en total 1,900 h de trabajo»

Estoy de acuerdo en que pesa. Las horas son la voz de la app, así que no las quitaría. Tres opciones:

- **A (recomendada):** «1,900 h para llegar a casa». Usa las mismas palabras que «Horas a casa» del historial. Mira hacia adelante, no hacia la culpa.
- **B:** «Es como 11 meses de tu salario». Es más fácil de imaginar, pero pesa igual o más. (1,900 ÷ 173 = 10,98.)
- **C:** dejarlo como está.

## «Cuánto del camino llevás»: flota

Tenés razón: dos números sueltos en filas sin raya. El 7 oct quedó recomendado ponerlos en cajitas, pero nunca lo aprobaste (LENGUAJE, «Datos en cajitas»). Propuesta: la barra y la línea de la plata quedan igual; «Semanas con pagos 6» y «Pagos anotados 8» pasan a dos cajitas.

## La imagen de la lámpara («el hoodie»)

Te acordás bien a medias. El 7 oct dijiste: «el del hoodie creo que no promete tanto… algo tico no suena mal» (LENGUAJE, sección «Abierto»). Eso se mandó a investigar, pero nunca quedó una decisión de cambiarla: en el spec la lámpara sigue en «Cuánto del camino llevás». En la tanda nueva va con dos opciones: la misma escena en el estilo nuevo, o unas tenis bien usadas (el camino que ya caminaste). Una casa o un camino completos no sirven ahí: en ese espacio de 96 × 72 px una casa mediría 27 px.

## Las líneas que faltan

- **Hoja del Carro:** falta la raya entre «Pagos anotados 2» y el primer pago. Mi lectura: «Pagos anotados» es el título de la lista, así que la raya va debajo, y eso no choca con lo del 21 oct («una sola raya entre filas, ninguna al final»). Como lo pediste vos, App lo hace sin otra pregunta.
- **«Pagos de este mes»:** las tres filas no tienen raya entre ellas. Por la misma regla del 21 oct, deberían tenerla.

## «Deuda 4» muy abajo

Creo que es la letra de los títulos. Es Georgia, que dibuja algunos números «antiguos»: el 3, el 4, el 5, el 7 y el 9 bajan de la línea, como una «g». No lo comprobé en tu iPhone: lo deduzco de la letra que usa el código. El arreglo sería poner los números de los títulos en la letra de la app. Ojo: el spec fija Georgia para los títulos, así que App te lo pregunta en su tanda.

## El azul del pago

Me corrijo: no es el pago de hoy. Es **el pago marcado**: cuando abrís la hoja de una deuda tocando un pago del historial, ese pago sale con fondo celeste para que sepás de dónde venís. Por eso lo ves en todo lado: en tu captura habías tocado el pago del 27. Lo aprobaste el 21 oct («A», spec 6p.9). El pedazo de la dona que tocás usa el mismo celeste.

Si te pierde, App te pregunta en su tanda cómo lo querés (una de las opciones es una rayita albaricoque a la izquierda, sin fondo).

## «Pagos de este mes» con 10 pagos

Las filas sirven con 10. En cajitas 2 × 2 serían 5 renglones de cajas y los nombres largos se cortarían. Nadie lo ha probado con 10. Le pedí a App una captura con 10 deudas a 440 y a 320 px. Si se ve muy larga, la idea sería poner primero las que faltan y juntar las pagadas en una fila «Pagadas (7) ›».

## El 40 % pegado a la dona

En tu captura el «40 %» casi toca el borde del anillo. Propuesta: al menos 12 px de aire entre la etiqueta y el anillo, medidos a 440 en tu iPhone. Como lo pediste vos, App lo hace sin otra pregunta, lo mide y te manda antes y después.

## Cómo llegué aquí

Supuse que tus capturas son de beta-prueba v7.66.5, y leí ese código (sin la línea del arte). Tengo dudas en dos puntos. Lo del «4» es una deducción que no comprobé en iPhone. Los 12 px del 40 % son una cifra mía: no la medí. Un revisor independiente leyó la primera versión y encontró que el azul estaba mal explicado; lo corregí aquí.

---

## Arte chico, tanda del 27 oct (nota de Diseño)

- 07:24:13Z: Wil tocó «Aprobar» (60 créditos). Doce corridas en Weave (`runs.json`), fondo con `fondo_papel.py`, encuadre con `encuadrar.py`, capturas con `cap.py` sobre beta-prueba v7.66.5 (fb21dcb, copia local fuera del repo; `app/` no se tocó).
- Revisión independiente: las 12 PNG limpias (sin verde, texto, halo ni bordes cortados). Desvíos del prompt: las tenis salen las dos paradas; el clip del recibo y el de la carpeta salen celestes, no índigo. A 96 × 72 se leen mal la lámpara, el chorreador, los recibos con clip y las tarjetas con liga.
- Hoja para elegir: /mnt/project-files/diseno/audio-27oct/elegir-arte-chico.jpg. Recomendado: 1A 2A 3A 4A 5A 6B. **Espera la elección de Wil**; no va a App ni a DECISIONES como contestada hasta su toque o sus palabras.
- 27 oct 07:50:35Z y 07:51:38Z: Wil eligió taza A, libreta A, sobre A y papelito B (DECISIONES §6b, ARTE-CHICO). Cuatro opciones nuevas (Aprobar 07:51:19Z, 20 créditos): tarjetas C tarjetero y D lista, camino C botas de hule y D salveque. Hoja: /mnt/project-files/diseno/audio-27oct/elegir-tarjetas-camino.jpg. Tarjetas y camino esperan su elección. Noche de las 4 elegidas con `noche_chica.py`.
- 27 oct 09:24:36Z Aprobar (15 créditos): tres tarjeteros más, E librito, F parado, G elástico (`runs.json`). Hoja: /mnt/project-files/diseno/audio-27oct/elegir-tarjetero.jpg; PNG de día y noche en /mnt/project-files/diseno/audio-27oct/tarjeteros/. Revisión independiente: limpias; F trae una base albaricoque que de noche parece un plato y un tarjetero rígido que se para solo; G se parece a la libreta ya elegida; E tiene cuatro tarjetas. Recomendado: seguir con C. Espera la elección de Wil.
- 27 oct 15:26:52Z Aprobar (15 créditos): tres variantes de la D, H encima, I columna, J con marcas (`J_ganchos`). Hoja: /mnt/project-files/diseno/audio-27oct/elegir-tarjetas-d.jpg; PNG de día y noche en /mnt/project-files/diseno/audio-27oct/tarjetas-d/. Revisión independiente: limpias; H se lee mejor como tarjetas; I se parece a la libreta A; J trae el óvalo albaricoque que de noche parece plato. Recomendado: H. Espera la elección de Wil.
- 27 oct 15:37:54Z, Wil: «quedemonos con la D y ya pero si quiero que trabajes la transparencia con weave por que de noche se ve sloppy que tengan la sombra albaricoque». 16:43:46Z Aprobar (~10 créditos): las seis por dos quitafondos de Weave; queda el de pixelcut (el otro cortó el sobre). Después `encuadrar.py` y `noche_chica.py`, sin `fondo_papel.py`. Revisión independiente: la sombra solo salió en el sobre y el papelito (era una elipse aparte); en la taza, la libreta, las tarjetas y las tenis la sombra está pegada al dibujo y los quitafondos la conservan (huella alfa casi igual a la anterior). Lo hecho quedó en /mnt/project-files/diseno/audio-27oct/quitafondo-intento1/. Propuesta a Wil: editar esas cuatro con el modelo de imagen de Weave («solo quitar la sombra») y volver a pasar el quitafondo (24 créditos, espera su Aprobar).
- 27 oct 17:16:50Z Aprobar (24 créditos): Weave editó taza, libreta, tarjetas D y tenis desde la imagen original para quitar la sombra (redibujó la imagen; a ojo es la misma), después quitafondo pixelcut, `encuadrar.py` y `noche_chica.py`. Sobre y papelito, del intento 1. Revisión independiente: sombra fuera en las seis, dibujo igual a 96 × 72, alfa de noche igual al de día; el papelito queda ~11 % más ancho y libreta, tarjetas y tenis 1–4 % más bajas por el encuadre. Hoja: /mnt/project-files/diseno/audio-27oct/seis-sin-sombra.jpg; PNG de día y noche en /mnt/project-files/diseno/audio-27oct/seis-sin-sombra/. Las seis van a App por la directora.
