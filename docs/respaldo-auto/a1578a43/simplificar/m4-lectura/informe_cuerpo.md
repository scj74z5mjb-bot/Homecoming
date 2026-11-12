# M4 · Nivel de lectura del texto de Homecoming (v7.50, solo español)

Medido el 2026-09-30 con reloj fijo. Solo `app/index.html` en español; `presupuesto.html` queda fuera. No se tocó el repo. Esta ronda mide; no propone cómo reescribir.

Todo se compara contra la única observación real: `docs/investigacion/2026-09-30/simplificar/00-sesion-beta-tester.md`.

## 1. Qué medí y cómo

- **Diccionario completo.** Saqué `I18N.es` de `app/index.html` con node (líneas 383–1087, sin la línea `const WEBP=`): **779 claves**. Dejé fuera 2 que son listas (`month_names`, `days`). Quedan **777 claves, 1.013 frases, 6.351 palabras**.
- **Texto en pantalla.** Recorrí la app con Playwright (Chromium 1194, 390×844, tema claro, `es-CR`, reloj 2026-09-30) con la misma ruta de M1: persona **nueva** (bienvenida → 3 preguntas → Hoy, ₡350.000 de deuda, ₡40.000 al mes, ₡500.000 de salario) y persona **con datos de ejemplo**. **103 pantallas, 3.756 bloques de texto, 0 errores de consola.** Cambié una cosa respecto a M1: junto el texto **por bloque** (párrafo, botón, fila), porque M1 lo cortaba en cada `<strong>` y eso partía frases como «Si la mitad va al plan ( … ), terminás…». Script: `captura/medir_bloques.py`.
- **Qué cuenta como frase:** lo que termina en «.», «?», «!» o «…», o un bloque sin punto (un rótulo, un botón). Para el largo promedio y el índice «prosa» uso solo frases de **3 palabras o más**, para que «Siguiente» o «Ya pagué» no bajen el promedio.
- **Palabras:** pedazos con letras. Un monto, una hora o un porcentaje («₡41,292», «121», «20%») cuenta como 1 palabra de 2 sílabas. Los marcadores del diccionario (`{name}`, `{amount}`) cuentan igual y los dejo a la vista en las tablas.
- **Sílabas:** contador propio con las reglas del español (diptongo, hiato con tilde, «qu»/«gu» mudas, «h» muda, «y» final). Probado contra 24 palabras de control («avalancha» 4, «aguinaldo» 4, «tenías» 3, «pingüino» 3, «buey» 1); las 24 dan bien.
- **Uní cada texto de pantalla con su clave I18N** convirtiendo cada frase del diccionario en un patrón (los `{x}` aceptan cualquier cosa). **2.565 de 3.756 bloques** (68 %) calzan con una clave; el resto son montos, fechas, nombres de deudas y otros datos. **435 de las 777 claves** salieron en las 103 pantallas; las otras 342 son estados que no recorrí (plan que no alcanza, respaldo encendido, consejos que rotan, errores).

### El índice: cuál usé y qué no mide

- **Principal: Szigriszt-Pazos** (perspicuidad, 1993) con la **escala INFLESZ** (Barrio-Cantalejo y otros, 2008, validada en español con textos para pacientes): menos de 40 muy difícil · 40–55 algo difícil · 55–65 normal · 65–80 bastante fácil · más de 80 muy fácil. Fórmula: 206,835 − 62,3 × (sílabas ÷ palabras) − (palabras ÷ frases).
- **De control: Fernández Huerta** (1959) en la versión corregida (la que usa palabras por frase, como Flesch; Law señaló en 2011 el error de la versión que circula). Escala: 90–100 muy fácil, 80–90 fácil, 70–80 algo fácil, 60–70 normal, 50–60 algo difícil, 30–50 difícil, 0–30 muy difícil.
- **Límites (importantes para leer los resultados):**
  1. Solo mide **largo de palabras y de frases**. No sabe si una palabra común («plan», «mínimo», «saldo») tiene un sentido técnico que la persona no conoce.
  2. Con menos de ~100 palabras el número es inestable. Muchas pantallas tienen 20–60.
  3. No mide letra, color, cuánto texto compite, ni si el texto dice qué hacer.
  4. Pasa de 100 con frases muy cortas; eso no significa «más que perfecto».
  5. Prueba de que la fórmula sí distingue: un párrafo de contrato bancario escrito de control da **15,4** (muy difícil). El relato de Wilmer sobre la tester da **82,4** y el principio del spec **77,6**.

## 2. Resumen en números

1. **La fórmula dice que el texto es fácil.** Diccionario completo: Szigriszt **87,9**, Fernández Huerta **91,9**: «muy fácil». Por pantalla: **ninguna de las 103 baja de 60**. Mediana 89,7 (persona nueva) y 90,5 (con ejemplo). Solo 11 pantallas quedan por debajo de 80 («bastante fácil»). La más baja: la hoja del sticker ganado (60,2) y «Confirmá tu clave» (61,4).
2. **Eso no calza con lo que pasó con la tester.** Las pantallas donde se trabó salen «muy fácil»: pregunta 2 (**98,6**), pregunta 3 (**97,6**), el recorrido de Hoy (**91,9–99,7**), elegir camino (**87,0–88,7**), Progreso (**89,9–90,6**). La fórmula no ve su problema. Su problema no es el largo de las frases.
3. **Las frases son cortas en promedio.** 7,3 palabras por frase en el diccionario (6,4 en pantalla, frases de 3+ palabras). Por pantalla, el promedio va de 3,3 a 11,6.
4. **Pero hay frases largas.** Diccionario: **52 frases de más de 15 palabras, 10 de más de 20 y 4 de más de 25**. En las 103 pantallas medidas salieron **18** de esas 52 (más 2 frases armadas con datos: **20 de más de 15** y **2 de más de 25**). La más larga que se ve: «Cómo sugiero: si pagar primero la más cara te ahorra una semana de trabajo (40 horas) o más en intereses, te sugiero pagar primero la más cara.» (27 palabras, hoja «¿Qué es?» de los dos caminos).
5. **Las frases largas van en letra chica.** De las 20 frases de más de 15 palabras en pantalla, **12 están a 13 px** y 8 a 15 px. De las 89 frases de más de 10 palabras, 34 están a menos de 14 px. De las 570 frases de 3+ palabras, **225 (39 %) están a menos de 14 px**.
6. **Palabras de 4 sílabas o más:** 228 en el diccionario (**3,6 %** de las palabras), 99 distintas. La que más se repite: **«intereses» (40 veces)**, después «teléfono(s)» 21, «aguinaldo» 11, «Homecoming» 8, «todavía» 8, «emergencia» 6, «imprevisto(s)» 6. Casi todo el vocabulario es común: con la lista de frecuencias del español (`wordfreq`), solo **26 palabras distintas** son poco frecuentes, sin contar el voseo: «Homecoming», «sticker», «marchamo», «SUGEF», «Riteve», «microcrédito», «fiador», «desprevenido», «sincronizar». **El problema no son palabras raras, sino palabras comunes con sentido de banco:** «mínimo», «plan», «saldo», «tasa», «cuota», «póliza».
7. **Frases que empiezan con «Si…»: 43 en el diccionario, 19 en pantalla** (11 de esas 19 a 13 px). La pregunta 3 tiene tres seguidas: «Si te pagan por quincena, sumá las dos. Si lo que te entra cambia, poné lo de un mes flojo. Si tenés negocio, poné lo que sacás para la casa.»
8. **Paréntesis: 39 frases** en el diccionario, 25 en pantalla. **Dos ideas en una frase** (unidas por «y» con 3+ palabras a cada lado, o por «pero»/«porque»): **69** en el diccionario, 33 en pantalla. «pero» y «porque» casi no se usan (4 frases).
9. **Montos por todos lados:** en Progreso con ejemplo, **17 %** de los pedazos de texto son números; en «Lo que debés, deuda por deuda», 17,5 %; en Deudas, 15 %; en Hoy, 12–15 %. Cada número compite con el texto (la fórmula los cuenta como palabras fáciles).
10. **Los términos del banco se usan antes de explicarse.** De 24 términos revisados a mano, **2 se explican donde aparecen por primera vez, 5 a medias y 17 no** (sección 4).
11. **El ahorro tiene 4 nombres:** «Ahorro de emergencia» (13 pantallas), «imprevistos» (6), «Tu colchón» (7, en logros), «Tu ahorro» (21), y además el verbo «apartá / apartás» (19 veces). En las personas simuladas, **11 de 39** tropezaron con eso.

## 3. Lo que dijo la tester, contra lo medido

| Lo que pasó (relato de Wilmer) | Lo que mide el texto | ¿De su caso o general? |
|---|---|---|
| «Mucho texto» en las 3 preguntas | Pocas palabras por frase (5,5–8), índice 71–99. La pregunta 3 tiene 66 palabras: 12 en la pregunta y la frase de «salario neto», 34 en una pista de **13 px** con tres «Si…» seguidos. | General: el problema es cuánto hay, no el largo de cada frase. |
| No entendió «los mínimos» | En v7.50 **«mínimo» no aparece en las 3 preguntas**; revisé las últimas 60 versiones de `index.html` y la pregunta 2 no cambió. Aparece por primera vez en Deudas («Pagás ₡40,000 al mes: justo los mínimos.», 15 px, sin explicar) y se explica recién en Armá tu plan paso 1, a 13 px: «Lo menos que el banco te pide pagar este mes.» **26 de las 103 pantallas** lo usan. Puede que Wilmer recuerde la palabra de otra pantalla, o que ella leyera «lo que pagás… a tus deudas» como «mínimos». | General: 17 de 39 personas simuladas no entendieron «mínimos», «plan» o «+ más». Préstamos informales y pensionados hablan de «cuota», no de «mínimo». |
| No entendió «el plan» | «plan» sale **43 veces** en el diccionario y en **37 pantallas**. La primera vez es en la bienvenida («Tu ritmo. Tu plan.»), y en la pregunta 2 («Tu plan empieza con este número.») **antes de que exista un plan**. Ninguna frase dice qué es «el plan». | General (P5r «¿Qué plan? Yo no hice ningún plan…», P14, P7). |
| Sin salario, la pregunta no le calzaba | «Tu salario neto: lo que te depositan después de las cargas sociales.» define «neto» con otro término que no se explica («cargas sociales»). «salario» sale en 14 pantallas, «hasta que te paguen / te pagan» en 22. | **De su caso**, pero no solo de ella: 7 personas simuladas con pensión, venta diaria o pago semanal tropezaron igual. |
| Recorrido: no entendió los consejos | Los 12 pasos del recorrido (4 de Hoy y 2 por pestaña, en las dos personas) dan de 78 a 105: frases cortas. El texto no es difícil de leer; dice cosas que todavía no tienen sentido para una persona nueva («Tu plan está en Deudas», «Todas reciben su mínimo. Lo demás de tu pago a deudas va a esta»). | General. |
| Elegir camino: «terminología confusa» | Paso 4: 131–147 palabras, índice 87–89. Nombres: «Bola de nieve», «Avalancha», «La más pequeña primero», «La más cara primero» (cuatro nombres para dos caminos). «más cara» quiere decir «tasa más alta», y eso se explica solo dentro de «¿Qué es?»: «la de tasa más alta: la que cobra más intereses por cada colón». Las hojas «¿Qué es?» traen la frase más larga de la app (27 palabras, 13 px). | General. Ella no ve este paso con una sola deuda (el asistente lo salta); lo vio con los datos de ejemplo. |
| Letra pequeña que compite | 39 % de las frases de 3+ palabras y 12 de las 20 frases largas están a 13 px. | Lo nota más con anteojos; Wilmer también. **7 de 39** personas simuladas (edad promedio 62,6) se quejaron de la letra gris y chica. |
| Progreso: tabla enorme | Progreso con ejemplo: 395–432 palabras, 72–76 frases de 4,5 palabras en promedio, **17 % números**. Índice 90: la fórmula lo da por fácil porque son filas cortas. | General. |

**En corto:** las frases de Homecoming son cortas y con palabras comunes; por eso cualquier fórmula de legibilidad las aprueba. Lo que trabó a la tester es otra cosa que sí se puede contar: (a) conceptos de banco que se usan antes de explicarse, (b) cuánto texto hay por pantalla (M1), (c) letra de 13 px justo en las frases más largas, (d) varios nombres para la misma cosa, (e) condiciones «Si…» que la persona tiene que resolver.

## 4. Términos financieros o técnicos

«Diccionario» = cuántas veces sale en las 777 claves. «Pantallas» = en cuántas de las 103 medidas. «1.ª vez» = la primera pantalla donde lo ve la persona nueva, en el orden bienvenida → Hoy → Deudas → Tu plata → Progreso → hojas → Armá tu plan (supuesto: así recorre la app). «¿Explica?» lo decidí leyendo la frase y lo que la rodea.

| Término | Diccionario | Pantallas | 1.ª vez (persona nueva) | ¿Se explica ahí? | Dónde se explica, si se explica |
|---|---:|---:|---|---|---|
| plan | 43 | 37 | Bienvenida: «Tu ritmo. Tu plan.» | No | En ninguna parte. Lo más cerca: «Anotamos tus deudas una por una y vemos la mejor forma de pagarlas.» (Armá tu plan) |
| intereses / interés | 43 | 23 | Progreso: «Los intereses y las pólizas no cuentan.» (13 px) | No | En ninguna parte se dice qué son |
| gastos básicos / lo básico | 37 | 28 | Tus horas: «…y en Ajustes, tus gastos básicos.» | No | Una pantalla después, en Hoy: «Alquiler, comida, recibos y transporte.» |
| mínimo / mínimos | 27 | 26 | Deudas: «Pagás ₡40,000 al mes: justo los mínimos.» | No | Armá tu plan paso 1, 13 px: «Lo menos que el banco te pide pagar este mes.» |
| respaldo | 22 | 2 | Ajustes: «…antes tocá «Descargar respaldo»…» | A medias | Misma hoja: «Tus números se guardan cerrados en nuestro servidor, con una llave que solo tienen tus teléfonos.» |
| % | 22 | 27 | Tus horas: «…una tasa de 20 % al año.» | No | — |
| tasa | 16 | 14 | Tus horas: «Arrancamos con un solo total y una tasa de 20 % al año.» (13 px) | No | Solo en «¿Qué es?» de Avalancha: «la de tasa más alta: la que cobra más intereses por cada colón» |
| más cara (= tasa más alta) | 15 | 11 | Deudas: «La más cara primero» | No | En «¿Qué es?» |
| extra («Me cayó plata extra») | 15 | 19 | Hoy, botón | A medias | Dentro de la hoja |
| aguinaldo | 11 | 2 | Tu plata, consejo: «Si al salir de una empresa privada no te pagaron el aguinaldo…» | No | Otro consejo que rota lo calcula (`tip02`) |
| póliza | 10 | 12 | Progreso: «Los intereses y las pólizas no cuentan.» | No | En ninguna parte |
| código / clave | 18 | 3–4 | Ajustes: «Tengo un código o una clave» | No | En la hoja de la clave de rescate |
| saldo | 9 | 18 | Tus horas: «Tu saldo es información.» | No | Armá tu plan paso 1 dice dónde encontrarlo, no qué es: «En la app o el estado de cuenta aparece como «saldo actual» o «saldo total».» |
| salario (neto) | 9 (+2) | 14 | Pregunta 3: «Tu salario neto: lo que te depositan después de las cargas sociales.» | Sí, «neto»; «cargas sociales», no | — |
| cuota | 9 | 7 | Armá tu plan paso 1: «Préstamo: pagás una cuota fija.» | Sí, a medias | — |
| horas (de tu trabajo / de vida) | 8 | 7 | Tus horas: «Tu deuda en horas de tu vida» + «₡350,000 · a ₡2,890 la hora» | A medias | Recorrido 1: «Es lo que debés, contado en horas de tu trabajo.» |
| imprevistos | 6 | 6 | Tu plata: «Apartá para imprevistos» | No | Armá tu plan paso 3: «Un ahorro de emergencia evita que un imprevisto se vuelva deuda nueva.» |
| colchón (= ahorro) | 5 | 7 | Progreso: «Tu colchón» | No | — |
| sticker / logro | 5 / 8 | 10 | Recorrido de Progreso: «Cada logro trae un sticker.» | Sí (con dibujo) | — |
| clave de rescate | 4 | 3 | Bienvenida → «Traer tus datos»: «Código o clave de rescate» | No | Hoja propia: «Es la única forma de recuperar tus datos si perdés todos tus teléfonos.» |
| avalancha / bola de nieve | 1 / 1 | 6 | Deudas, con «¿Qué es?» al lado | Sí, a un toque | Hoja de 120–131 palabras |
| tope legal / máximo legal | 2 (+3) | 0 | (consejo que rota) | No | — |
| capital | 2 | 0 | (consejo que rota: «…anotá solo lo que fue al capital.») | No | — |
| CSV / exportar | 1 | 2 | Ajustes: «Exportar pagos (CSV)» | No | — |
| cifrado / sincronizar / PRO | 0 / 1 / 0 | 0 | — | — | La app dice «se guardan cerrados… con una llave» en vez de «cifrado». «PRO» no está en `index.html`. |

**Explicado donde aparece por primera vez: 2 de 24** (sticker/logro con el dibujo; avalancha y bola de nieve a un toque). **A medias: 5** (neto, cuota, horas, respaldo, «extra»). **No: 17.** El tarrito (no es el ahorro: se llena con horas) sí se explica en su consejo. Los cinco que más se repiten (plan, intereses, gastos básicos, mínimos, tasa) **no se explican la primera vez**.

## 5. Palabras que las personas simuladas no entendieron

Fuente: `prueba/voces_datos.py` (39 personas simuladas; probaron los prototipos A y D, no la app entera, pero las palabras son las de la app). Etiquetas pedidas: **minimos 17 de 39** (edad promedio 45,8; de 20 a 72 años: no es solo de la gente mayor), **dosnombres 11 de 39**, **letra 7 de 39** (todas de 56 a 72 años, promedio 62,6: el perfil de la tester).

| Palabra o frase | Lo que dijeron | Veces en el diccionario | Pantallas (de 103) |
|---|---|---:|---:|
| mínimos | P2 «¿Mínimos? Yo no pago mínimos, yo pago la cuota», P11 «¿Mínimos? ¿Qué es eso?», P2r «El préstamo no tiene mínimo, tiene cuota» | 27 | 26 |
| plan / «sale de tu plan» | P5r «¿Qué plan? Yo no hice ningún plan…», P14 «¿Pero cuál plan?», P7 «"Sale de tu plan"… ¿cuál plan? Qué pereza leer eso» | 43 | 37 |
| «… más» (de más, además de los mínimos) | P1 «¿84 mil más de qué?», P3 «¿84 mil más? ¿Yo dije eso?», P13 «¿Quién dijo que yo pago de más?» | 6 | 6 |
| salario / «hasta que te paguen» | P12 «Pero ¿cuál salario? Yo lo que recibo es la pensión», P14 «A mí nadie me paga, yo vendo todos los días» | 22 | 22 |
| imprevistos | P5 «¿Imprevistos? ¿Eso qué es?» | 6 | 6 |
| vence el … | P8 «¿Vence el 20? Si hoy es 30, ¿ya se me pasó?» | 3 | 3 |
| aguinaldo | P14 «¿Aguinaldo? Yo soy la patrona…» | 11 | 2 |
| Me cayó plata extra | P12: le suena a «usted se ganó» | 3 | 2 |
| en pareja | P12 le duele; P2r «¿"En pareja PRO"? ¿Esto me va a cobrar?» | 1 | 2 |
| cancelar | P10 «¿Cancelar, como cancelar una deuda?» | 1 | 0 (salió en el prototipo, no en las pantallas medidas) |

Las dos palabras que la tester no entendió («mínimos» y «plan») son las mismas que más tropiezan en las personas simuladas, y son de las más repetidas de la app (27 y 43 veces).

## 6. Tablas

