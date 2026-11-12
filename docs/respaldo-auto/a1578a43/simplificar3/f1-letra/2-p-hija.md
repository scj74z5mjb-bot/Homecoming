# Frente 1 · Letra y contraste · Persona: la hija de la tester

2026-09-30 · Probé las copias `copias/base|A|B|C/index.html` con Playwright (Chromium, reloj fijo 2026-09-30, ejemplo «Dos caminos distintos») a 430×932 y 320×568, de día y de noche, más C con la letra del iPhone al 150 %. Aparte de las 5 pantallas del proponente, abrí Armá tu plan (paso 1, agregar deuda) y Ajustes, porque es lo que yo haría. Cero errores de consola en las 5 corridas. Capturas y medidas en `../p-hija/` (`recorrer.py`, `caps/<variante>/`, `vis-<variante>.json`).

## 0. En corto

- **Prefiero B.** Es la única de las tres donde, sin leer, veo de un vistazo qué es título, qué es lo que tengo que hacer y qué es dato de relleno. A es «la misma app, más negra»; C es B más una promesa que hoy no se puede comprobar y que a mí (30 años, letra normal) no me cambia nada.
- **Ninguna de las tres me hace saber qué hacer.** Eso lo digo claro: la letra más grande me deja leer mejor lo mismo que ya no entendía. En elegir camino, con A, B o C sigo leyendo «A todas les pagás el mínimo. Los otros ₡97,000 de tu pago del mes van a una sola deuda» y no sé qué me está pidiendo. Solo que ahora lo leo sin entrecerrar los ojos.
- **Lo que a mí me trabó de verdad** no es de este frente: **mis minicuotas de Credix y tasa cero no caben en la app.** Solo hay «Tarjeta» y «Préstamo». Y si marco «No la sé» en la tasa de una compra a cero interés, la app le pone 36,48 %. Eso va al spec, no al CSS. Pero si Wilmer me pregunta «¿te sirve la app?», la respuesta hoy es «para mis tarjetas sí, para lo que más me pesa no».
- A 320 px, B y C parten «DEBÉS EN / TOTAL» y «LO QUE TE / QUEDA» en dos renglones. A mí no me molesta; me molesta más que a 430 px, con B, «Cambiar mi pago» se parta en dos («Cambiar mi / pago») al lado de «¿Y si…?». Eso sí se ve roto.

## 1. Quién soy y cómo miré

Tengo 30 y pico. Dos tarjetas, una bastante llena. Y un montón de compras a minicuotas: Credix, la tienda de electrodomésticos, una de ropa, el celular. Casi todas «sin intereses» o a tasa cero. Sé que compro cuando estoy mal. Hice una bola de nieve en una nota del teléfono, pagué dos cosas pequeñas y la abandoné porque no sabía si iba bien. Quiero que el teléfono me diga «este mes pagá esto, en este orden» y ya.

Cómo uso una app: la abro, busco el botón, lo toco. Si hay un párrafo, lo salto. Si hay dos párrafos, cierro. La uso de noche, en la cama, con el tema oscuro.

Pantallas que miré en cada variante: Hoy, Deudas, Tu plata, Progreso, elegir camino (paso 4), Armá tu plan paso 1, Ajustes. En día y noche, a 430 y a 320.

## 2. La app de hoy (base), con mis ojos

**Qué creo que es.** Una app de deudas que me dice qué pagar. La primera pantalla dice «Hola» y una tarjeta celeste con «Tarjeta · ₡65,000» y dos botones. Bien: eso lo entiendo sin leer.

**Qué haría primero.** Tocar «Ya pagué». Es el primer botón azul. Después iría a «Deudas» a meter las mías.

**Dónde me trabo.**
- En Deudas, la tarjeta «Tu plan» tiene dos párrafos en gris pequeño: «Pagás ₡260,000 al mes, ₡97,000 más que los mínimos. Esa diferencia va a una sola deuda a la vez.» No lo leo. Bajo, y hay dos botones que parecen iguales: «La más pequeña primero» y «La más cara primero». Toco uno sin saber qué hice.
- «mín. ₡18,000 · 14% · día 6» debajo de cada deuda: tres datos pegados, en gris de 13 px. No sé cuál es cuál. ¿«día 6» es que pago el 6 o que faltan 6 días?
- En Armá tu plan, paso 1: «Tipo: Tarjeta / Préstamo». Mi minicuota de Credix no es ninguna de las dos. Leo la pista: «Tarjeta: el banco te pide un pago mínimo cada mes. Préstamo: pagás una cuota fija.» Pongo «Préstamo» porque es cuota fija. Luego «Tasa de interés al año (%)»: es tasa cero. Marco «No la sé» porque suena a «no tiene». **La app le pone 36,48 %.** No me avisa ahí; me entero después, si leo. Si escribo «0» sí lo acepta, pero yo no sabía que podía.
- Ajustes: ocho campos, «Tus números», «Moneda», y más abajo (no lo capturé entero) respaldo y ejemplos. Para mí Ajustes es «idioma y noche». Lo demás me sobra ahí.

**Letra.** Con mis ojos, la letra de hoy se lee. Pequeña, sí, pero se lee. Lo que me pasa es otra cosa: **todo es del mismo gris y del mismo tamaño**, así que no sé qué mirar. El «812 h» grande sí lo veo; lo que no sé es qué hacer con eso.

## 3. Variante A · Mínima

**Qué creo que es.** La misma app. Tuve que poner la captura al lado de la de hoy para notar la diferencia: las frases están un poquito más grandes y más negras.

**Qué haría primero.** Lo mismo: «Ya pagué».

**Qué mejora para mí.** «Vence el 14. Este mes ya pagaste ₡115,000 de ₡260,000.» ahora está en negro. Lo leo sin querer. Antes lo saltaba porque parecía nota al pie. En elegir camino, «¿Qué es?» ya no es una miga de 11 px; se puede tocar.

**Qué no cambia.** Sigue habiendo nueve tamaños en una pantalla. Los rótulos «TU DEUDA EN HORAS DE TU VIDA» siguen en 12 px, y siguen siendo lo primero que hay en cada tarjeta. En Deudas, «mín. ₡18,000 · 14% · día 6» sigue igual de pegado. El bloque de texto de elegir camino ahora es más alto (+11 %): **más negro y más largo, no más claro**.

**Dónde me trabo.** Igual que en base. A no mueve nada de lo que me traba.

**Me sobra.** Nada nuevo; tampoco quita nada.

## 4. Variante B · Tres tamaños

**Qué creo que es.** La misma app, pero «ordenada». Es la primera captura donde, sin leer, distingo tres cosas: el título grande, lo que se lee, y lo pequeño en gris que puedo ignorar. Eso es lo que yo llamo intuitivo: mis ojos saben dónde parar.

**Qué haría primero.** «Ya pagué», igual. Pero en Deudas ahora el botón «La más pequeña primero» se ve más botón que el texto, y el texto se ve texto. Toco el botón con menos culpa de no haber leído.

**Qué mejora para mí.**
- De noche a 320 (como la uso yo), Tu plata: «Por semana: unos ₡32,000, para lo que no está en lo básico.» a 17 px en blanco. Eso lo leo en la cama sin acercar el teléfono. Con base lo mismo está en gris de 15 y lo salto.
- Las etiquetas de las pestañas a 14 px: «Tu plata» y «Progreso» se leen. El ícono de Tu plata sigue pareciendo una campana; eso no es de este frente, pero ahora al menos leo la palabra debajo.
- Los chips y los botones pequeños pasan a 17: «Cambiar», «+ Agregar una deuda» ya no son la letra más pequeña de la pantalla.

**Qué me estorba.**
- A 430 (mi teléfono sería un Pro Max o parecido), en Deudas el botón «Cambiar mi pago» se parte: «Cambiar mi / pago», al lado de «¿Y si…?» que queda en una línea. Se ve mal. Es lo único que vi «roto» en B a 430.
- A 320, «DEBÉS EN / TOTAL» y «LO QUE TE / QUEDA» en dos renglones al lado del dibujo. A mí no me molesta: lo pequeño en mayúsculas ya sé que es rótulo. Wilmer decide (la propuesta da tres opciones; yo tomaría la 3, dibujo más pequeño, porque el dibujo no me dice nada y el rótulo sí).
- Las pantallas son más largas (elegir camino +18 %). Para mí eso no pesa: no leo el bloque igual. Lo que pesa es que el bloque exista.

**Dónde me trabo.** Elegir camino sigue siendo dos tarjetas con cuatro frases cada una: «Primera en caer: Préstamo del celular, en 4 meses (diciembre de 2026).», «Intereses: ₡893,259, unas 172 horas de tu trabajo.» Con B lo leo mejor y me abruma igual. Yo ya elegí bola de nieve sola; la app me dice «SUGERIDO» y yo toco «Seguir con “La más pequeña primero”». Eso funciona. Lo demás de la pantalla me sobra, y B no lo quita porque no le toca.

## 5. Variante C · Tres tamaños que siguen al iPhone

**Qué creo que es.** Con la letra normal del iPhone, **es B**. Puse las capturas de B y C-17 lado a lado y no encontré diferencia (los altos difieren 1–3 px).

**Qué haría primero.** Lo mismo que en B.

**Al 150 %** (probé C-25.5 a 430 y 320): las letras crecen bien, nada se sale, pero Deudas a 320 mide 9 pantallas y elegir camino a 320 muestra 15 palabras al abrir: el título y ya. Al 200 % a 320, «¿Cómo funciona esta pantalla?» ocupa dos renglones a 34 px y «LO QUE SIGUE» se parte antes de ver el monto (`caps/C-34/320-light-hoy.png`). Yo no uso letra grande; mi mamá sí, y a ella le serviría. Pero ella no es quien está probando esta variante ahora.

**Qué me estorba.** Nada visible con letra normal. Lo que me estorba es lo que no se ve: el proponente dice que `font:-apple-system-body` «queda por confirmar en el iPhone». Si no funciona, C es B un 6 % más pequeña (base 16 en vez de 17). Yo no puedo juzgar una promesa desde Chromium.

**Dónde me trabo.** Igual que B.

## 6. Cuál prefiero y por qué

**B.** Razones, en orden:

1. **Es la única que cambia lo que veo sin leer.** Tres tamaños = tres niveles. Título, lo que hago, lo que ignoro. A deja nueve tamaños; se lee más pero no se ordena.
2. **De noche a 320 es donde más se nota**, y así la uso yo: blanco de 17 px sobre azul oscuro. Base ahí es gris de 15 que salto.
3. **C no me da nada más que B hoy.** Con letra normal es idéntica; su valor es para quien agranda la letra, y depende de una prueba en el iPhone que nadie hizo. Yo haría B ahora y C cuando Wilmer lo pruebe en su teléfono (el proponente dice que una no estorba a la otra).
4. **A no vale el cambio.** Si Wilmer va a pedir aprobación de diseño de todos modos (A también «cambia el peso visual»), que sea por algo que se note.

Lo que le pediría a B antes de un commit: que «Cambiar mi pago» quepa en una línea a 430 (o que vaya en columna como «Revisar mi plan paso a paso»), y decidir lo de los rótulos a 320.

## 7. Lo que ninguna arregla, y lo que yo necesito

Esto no es de este frente, pero es lo que yo diría si Wilmer me sentara a probar:

- **Minicuotas y tasa cero.** No tengo dónde meterlas. «Tarjeta / Préstamo» no me sirve; «No la sé» me mete 36,48 % en una compra a cero interés sin decírmelo. Con 8 o 10 de esas, la app me da un plan equivocado. Es lo primero que hay que resolver para el perfil que Wilmer dice que soy.
- **Elegir camino.** Yo ya hice bola de nieve sola. Una persona como yo quiere: «Te sugiero la más pequeña primero. [Seguir]». Lo demás, a un toque. Ninguna letra arregla eso.
- **«mín. ₡18,000 · 14% · día 6».** Tres datos en un renglón gris. B lo sube a 14 px; sigue siendo un renglón que no entiendo.
- **Ajustes.** Idioma y tema arriba, y todo lo demás me sobra ahí. Con B se lee mejor; sigue siendo mucho.
- **El ícono de Tu plata.** Campana. B me deja leer «Tu plata» debajo; el ícono sigue sin decirme nada.

## Cómo llegué aquí

**Qué sale de la sesión real** (lo que contó Wilmer de la tester y de su hija):
- Que la hija tiene MUCHAS minicuotas y tasa cero (Credix), hizo una bola de nieve sola, está abrumada y quiere que el teléfono le diga qué hacer. De ahí sale que lo primero que hice fue buscar dónde meter una minicuota, y que elegir camino me sobra porque ya elegí.
- Que la app hoy no tiene un tipo para eso (lo dice `00-sesion-beta-tester.md` y lo confirmé en el código: `#wType` solo tiene `card` y `loan`, línea 1668; «No la sé» pone `capRate()` = 36,48 %, líneas 1578–1603).
- Que la letra pequeña y gris «compite» (tester y Wilmer). Eso lo vi igual en las capturas de base.
- Que la tester usó un iPhone 17 Pro Max instalado y los ejemplos «Dos caminos distintos» y tarjetas.

**Qué es suposición mía:**
- La edad (30 y pico), que usa el tema oscuro de noche, que no lee párrafos y toca el primer botón, que tiene dos tarjetas. Wilmer solo dijo «muy endeudada, gastos emocionales, confía en el teléfono». El resto lo armé del encargo del script y de lo que sé de ese perfil.
- Que a alguien de 30 años la letra de hoy «se le lee». Es razonable (r1: el tamaño crítico sube con la edad), pero no lo midió nadie con ella.
- Que B «ordena» y A no. Es mi lectura de las capturas, no una prueba con personas. Un ojo entrenado en diseño puede opinar distinto.
- Que la hija marcaría «No la sé» en la tasa cero. Es una hipótesis: también podría escribir «0». Las dos caben.

**Qué pesé más.** Intuitivo primero: juzgué cada variante por si me hace saber qué hacer sin leer. Ninguna lo hace del todo; B es la que más acerca. Pesé más lo que vi de noche a 320 que de día a 430, porque así usaría yo la app.

**Sesgos que pudieron influir.** Soy el mismo modelo que escribió la propuesta y que escribió la app; me tienta ser amable con las tres. Por eso puse primero lo que ninguna arregla. También me tienta preferir C «porque es lo correcto»; me frené porque hoy no se puede comprobar. Y no soy la hija: no tengo la ansiedad real de ver 8 minicuotas en una lista. Eso solo lo dice ella.
