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

### Tabla P · Por pantalla (390 px)

«Frases» = frases de 3 palabras o más (los rótulos de 1–2 palabras, como «Siguiente», quedan fuera del largo promedio y del índice «prosa»). «Números» = cuántos de los pedazos de la pantalla son montos, horas o porcentajes.


**Persona nueva (bienvenida → 3 preguntas → Hoy, ₡350.000 de deuda)**

| Pantalla | Palabras | Frases | Largo prom. | Más larga | >15 | >25 | 4+ síl. | Números | Szigriszt | INFLESZ | F. Huerta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Bienvenida | 56 | 9 | 5.4 | 11 | 0 | 0 | 10.7 % | 0.0 % | 81.9 | muy fácil | 86.2 |
| Bienvenida · tu nombre | 21 | 3 | 5.3 | 7 | 0 | 0 | 9.5 % | 0.0 % | 80.8 | muy fácil | 85.2 |
| Pregunta 1 de 3 (deuda) | 25 | 4 | 5.5 | 10 | 0 | 0 | 4.0 % | 8.0 % | 71.1 | bastante fácil | 75.8 |
| Pregunta 2 de 3 (pago) | 34 | 4 | 7.8 | 12 | 0 | 0 | 0.0 % | 5.9 % | 98.6 | muy fácil | 102.2 |
| Pregunta 3 de 3 (salario) | 66 | 8 | 8 | 12 | 0 | 0 | 1.5 % | 3.0 % | 97.6 | muy fácil | 101.2 |
| Tus horas (antes de entrar) | 64 | 7 | 8.6 | 16 | 1 | 0 | 3.1 % | 6.2 % | 91.3 | muy fácil | 95.1 |
| Pregunta 3 de 3 con el aviso de error | 72 | 9 | 7.8 | 12 | 0 | 0 | 1.4 % | 2.8 % | 97.6 | muy fácil | 101.2 |
| Hoy · recorrido 1 de 4 · Tu deuda, en horas | 27 | 4 | 6.2 | 10 | 0 | 0 | 0.0 % | 7.4 % | 98.4 | muy fácil | 102.1 |
| Hoy · recorrido 2 de 4 · Cuando pagués, tocá aquí | 23 | 5 | 4.2 | 6 | 0 | 0 | 0.0 % | 8.7 % | 92.9 | muy fácil | 96.8 |
| Hoy · recorrido 3 de 4 · Hasta que te paguen | 24 | 3 | 7.3 | 15 | 0 | 0 | 0.0 % | 8.3 % | 91.9 | muy fácil | 95.7 |
| Hoy · recorrido 4 de 4 · Tu plan está en Deudas | 26 | 4 | 6 | 11 | 0 | 0 | 0.0 % | 11.5 % | 94.4 | muy fácil | 98.2 |
| Hoy | 165 | 28 | 5.5 | 26 | 1 | 1 | 2.4 % | 12.1 % | 86.8 | muy fácil | 91.0 |
| Deudas · recorrido 1 de 2 · Tu plan | 20 | 2 | 8 | 13 | 0 | 0 | 0.0 % | 10.0 % | 105.4 | muy fácil | 108.7 |
| Deudas · recorrido 2 de 2 · Probá sin miedo | 25 | 4 | 5.8 | 13 | 0 | 0 | 0.0 % | 8.0 % | 98.2 | muy fácil | 101.8 |
| Deudas | 121 | 21 | 5.1 | 10 | 0 | 0 | 1.7 % | 7.4 % | 92.3 | muy fácil | 96.2 |
| Tu plata · recorrido 1 de 2 · Lo que te queda | 30 | 4 | 7 | 15 | 0 | 0 | 0.0 % | 6.7 % | 93.0 | muy fácil | 96.8 |
| Tu plata · recorrido 2 de 2 · Cuando te pagan | 22 | 4 | 5 | 11 | 0 | 0 | 4.5 % | 9.1 % | 89.7 | muy fácil | 93.7 |
| Tu plata | 188 | 25 | 7.0 | 17 | 1 | 0 | 5.9 % | 1.6 % | 83.2 | muy fácil | 87.3 |
| Progreso · recorrido 1 de 2 · Tu tarrito | 25 | 3 | 7 | 13 | 0 | 0 | 0.0 % | 8.0 % | 96.0 | muy fácil | 99.7 |
| Progreso · recorrido 2 de 2 · Tu álbum | 20 | 3 | 5.3 | 8 | 0 | 0 | 0.0 % | 10.0 % | 88.6 | muy fácil | 92.7 |
| Progreso | 392 | 74 | 4.6 | 9 | 0 | 0 | 2.0 % | 17.6 % | 89.9 | muy fácil | 93.9 |
| Ajustes (engranaje) | 301 | 38 | 7.4 | 21 | 4 | 0 | 4.3 % | 0.7 % | 81.1 | muy fácil | 85.3 |
| Hoy → Anotar gastos básicos | 79 | 8 | 9.8 | 23 | 2 | 0 | 2.5 % | 0.0 % | 78.9 | bastante fácil | 83.0 |
| Deudas → Debés en total | 40 | 6 | 6.5 | 13 | 0 | 0 | 0.0 % | 15.0 % | 96.5 | muy fácil | 100.2 |
| Deudas → la deuda (datos + historial) | 42 | 7 | 4.1 | 8 | 0 | 0 | 7.1 % | 16.7 % | 84.5 | muy fácil | 88.8 |
| Deuda → Cambiar | 26 | 4 | 4 | 4 | 0 | 0 | 0.0 % | 3.8 % | 97.7 | muy fácil | 101.5 |
| Deudas → + Agregar deuda | 19 | 2 | 4 | 4 | 0 | 0 | 0.0 % | 5.3 % | 93.8 | muy fácil | 97.8 |
| Hoy → Ya pagué | 51 | 9 | 5.1 | 11 | 0 | 0 | 5.9 % | 3.9 % | 83.9 | muy fácil | 88.1 |
| Hoy → Me cayó plata extra | 43 | 6 | 6.8 | 13 | 0 | 0 | 0.0 % | 0.0 % | 87.6 | muy fácil | 91.6 |
| Deudas → Cambiar mi pago | 29 | 5 | 5.6 | 8 | 0 | 0 | 0.0 % | 6.9 % | 94.4 | muy fácil | 98.3 |
| Tu plata → Agregar al ahorro | 6 | 1 | 4 | 4 | 0 | 0 | 0.0 % | 0.0 % | 78.2 | bastante fácil | 82.8 |
| Tu plata → Usar el ahorro | 12 | 3 | 3.3 | 4 | 0 | 0 | 8.3 % | 0.0 % | 85.1 | muy fácil | 89.4 |
| Tu plata → + Agregar gasto del año | 17 | 2 | 4 | 5 | 0 | 0 | 0.0 % | 0.0 % | 117.2 | muy fácil | 120.3 |
| Deudas → ¿Y si…? (plata extra) | 46 | 8 | 5.1 | 12 | 0 | 0 | 4.3 % | 6.5 % | 86.2 | muy fácil | 90.4 |
| ¿Y si…? (aumento) | 47 | 8 | 5.2 | 11 | 0 | 0 | 2.1 % | 8.5 % | 97.8 | muy fácil | 101.5 |
| ¿Y si…? (gasto sorpresa) | 49 | 9 | 5 | 14 | 0 | 0 | 2.0 % | 6.1 % | 89.7 | muy fácil | 93.7 |
| ¿Y si…? (sin trabajo) | 32 | 6 | 4.7 | 9 | 0 | 0 | 3.1 % | 0.0 % | 86.5 | muy fácil | 90.7 |
| Deudas → ¿Qué es? Bola de nieve | 120 | 10 | 11.9 | 27 | 4 | 1 | 2.5 % | 2.5 % | 82.4 | muy fácil | 86.3 |
| Deudas → ¿Qué es? Avalancha | 119 | 9 | 12.8 | 27 | 3 | 1 | 4.2 % | 3.4 % | 83.5 | muy fácil | 87.4 |
| Progreso → cajita vacía | 14 | 3 | 3.3 | 4 | 0 | 0 | 14.3 % | 7.1 % | 85.1 | muy fácil | 89.4 |
| Bienvenida → Conectar otro teléfono | 9 | 2 | 4 | 5 | 0 | 0 | 0.0 % | 0.0 % | 86.0 | muy fácil | 90.3 |
| Armá tu plan · pantalla 1 | 51 | 6 | 8 | 13 | 0 | 0 | 2.0 % | 3.9 % | 93.7 | muy fácil | 97.4 |
| Armá tu plan · pantalla 2 (sin deudas anotadas) | 111 | 17 | 6.1 | 15 | 0 | 0 | 1.8 % | 4.5 % | 88.7 | muy fácil | 92.7 |
| Armá tu plan · pantalla 2 con una deuda anotada | 121 | 18 | 6.1 | 15 | 0 | 0 | 3.3 % | 5.0 % | 87.0 | muy fácil | 91.1 |
| Armá tu plan · pantalla 3 | 57 | 7 | 7.7 | 10 | 0 | 0 | 0.0 % | 8.8 % | 98.7 | muy fácil | 102.3 |
| Armá tu plan · pantalla 3 después de escribir | 70 | 8 | 8.4 | 13 | 0 | 0 | 0.0 % | 10.0 % | 95.2 | muy fácil | 98.9 |
| Armá tu plan · pantalla 4 | 57 | 9 | 6 | 12 | 0 | 0 | 7.0 % | 3.5 % | 73.9 | bastante fácil | 78.5 |
| Armá tu plan · pantalla 4 después de escribir | 57 | 9 | 6 | 12 | 0 | 0 | 7.0 % | 3.5 % | 73.9 | bastante fácil | 78.5 |
| Armá tu plan · resultado (una deuda: salta el camino) | 45 | 7 | 5 | 10 | 0 | 0 | 0.0 % | 11.1 % | 89.7 | muy fácil | 93.7 |
| Armá tu plan · elegir camino (variante con 2 deudas) | 117 | 15 | 7.5 | 17 | 1 | 0 | 2.6 % | 6.8 % | 87.0 | muy fácil | 91.0 |
| Armá tu plan · resultado (variante con 2 deudas) | 65 | 9 | 5.8 | 10 | 0 | 0 | 0.0 % | 15.4 % | 87.2 | muy fácil | 91.3 |

**Con datos de ejemplo («Ver con datos de ejemplo»)**

| Pantalla | Palabras | Frases | Largo prom. | Más larga | >15 | >25 | 4+ síl. | Números | Szigriszt | INFLESZ | F. Huerta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Hoy · recorrido 1 de 4 · Tu deuda, en horas | 27 | 4 | 6.2 | 10 | 0 | 0 | 0.0 % | 7.4 % | 98.4 | muy fácil | 102.1 |
| Hoy · recorrido 2 de 4 · Cuando pagués, tocá aquí | 23 | 5 | 4.2 | 6 | 0 | 0 | 0.0 % | 8.7 % | 92.9 | muy fácil | 96.8 |
| Hoy · recorrido 3 de 4 · Hasta que te paguen | 30 | 4 | 7 | 15 | 0 | 0 | 0.0 % | 6.7 % | 99.7 | muy fácil | 103.3 |
| Hoy · recorrido 4 de 4 · Tu plan está en Deudas | 26 | 4 | 6 | 11 | 0 | 0 | 0.0 % | 11.5 % | 94.4 | muy fácil | 98.2 |
| Hoy | 144 | 21 | 6.0 | 26 | 1 | 1 | 2.8 % | 14.6 % | 90.7 | muy fácil | 94.7 |
| Deudas · recorrido 1 de 2 · Tu plan | 20 | 2 | 8 | 13 | 0 | 0 | 0.0 % | 10.0 % | 105.4 | muy fácil | 108.7 |
| Deudas · recorrido 2 de 2 · A cuál le toca primero | 29 | 5 | 5.4 | 10 | 0 | 0 | 0.0 % | 6.9 % | 95.3 | muy fácil | 99.1 |
| Deudas | 197 | 29 | 5.8 | 17 | 1 | 0 | 1.0 % | 15.2 % | 94.0 | muy fácil | 97.9 |
| Tu plata · recorrido 1 de 2 · Lo que te queda | 35 | 4 | 8.2 | 20 | 1 | 0 | 0.0 % | 5.7 % | 104.2 | muy fácil | 107.5 |
| Tu plata · recorrido 2 de 2 · Cuando te pagan | 22 | 4 | 5 | 11 | 0 | 0 | 4.5 % | 9.1 % | 89.7 | muy fácil | 93.7 |
| Tu plata | 244 | 34 | 6.2 | 17 | 2 | 0 | 4.1 % | 11.5 % | 87.2 | muy fácil | 91.3 |
| Progreso · recorrido 1 de 2 · Tu tarrito | 25 | 3 | 7 | 13 | 0 | 0 | 0.0 % | 8.0 % | 96.0 | muy fácil | 99.7 |
| Progreso · recorrido 2 de 2 · Si te equivocaste | 19 | 4 | 4.2 | 6 | 0 | 0 | 5.3 % | 10.5 % | 78.0 | bastante fácil | 82.5 |
| Progreso | 395 | 72 | 4.6 | 11 | 0 | 0 | 1.8 % | 17.2 % | 90.6 | muy fácil | 94.6 |
| Ajustes (engranaje) | 303 | 39 | 7.2 | 19 | 4 | 0 | 4.6 % | 0.7 % | 81.4 | muy fácil | 85.6 |
| Hoy → Hasta que te paguen | 111 | 14 | 7.4 | 14 | 0 | 0 | 2.7 % | 12.6 % | 95.4 | muy fácil | 99.1 |
| Deudas → Debés en total | 80 | 8 | 9 | 13 | 0 | 0 | 0.0 % | 17.5 % | 98.3 | muy fácil | 101.8 |
| Deudas → una deuda (datos + historial) | 74 | 11 | 4.2 | 6 | 0 | 0 | 6.8 % | 29.7 % | 86.2 | muy fácil | 90.4 |
| Deuda → Cambiar | 22 | 3 | 4 | 4 | 0 | 0 | 0.0 % | 4.5 % | 104.2 | muy fácil | 107.8 |
| Deudas → + Agregar deuda | 19 | 2 | 4 | 4 | 0 | 0 | 0.0 % | 5.3 % | 93.8 | muy fácil | 97.8 |
| Hoy → Ya pagué | 46 | 8 | 5.1 | 11 | 0 | 0 | 6.5 % | 4.3 % | 84.7 | muy fácil | 88.9 |
| Hoy → Me cayó plata extra | 42 | 6 | 6.7 | 12 | 0 | 0 | 0.0 % | 0.0 % | 86.5 | muy fácil | 90.5 |
| Gastos básicos | 79 | 8 | 9.8 | 23 | 2 | 0 | 2.5 % | 0.0 % | 78.9 | bastante fácil | 83.0 |
| Deudas → Cambiar mi pago | 29 | 5 | 5.6 | 8 | 0 | 0 | 0.0 % | 6.9 % | 94.4 | muy fácil | 98.3 |
| Tu plata → Agregar al ahorro | 6 | 1 | 4 | 4 | 0 | 0 | 0.0 % | 0.0 % | 78.2 | bastante fácil | 82.8 |
| Tu plata → Usar el ahorro | 12 | 3 | 3.3 | 4 | 0 | 0 | 8.3 % | 0.0 % | 85.1 | muy fácil | 89.4 |
| Tu plata → movimientos del ahorro | 55 | 9 | 5.2 | 12 | 0 | 0 | 3.6 % | 21.8 % | 86.3 | muy fácil | 90.4 |
| Tu plata → un gasto del año | 40 | 5 | 5.4 | 11 | 0 | 0 | 2.5 % | 10.0 % | 90.7 | muy fácil | 94.7 |
| Gasto del año → editar | 21 | 3 | 4 | 5 | 0 | 0 | 0.0 % | 0.0 % | 119.8 | muy fácil | 122.8 |
| Tu plata → + Agregar gasto del año | 17 | 2 | 4 | 5 | 0 | 0 | 0.0 % | 0.0 % | 117.2 | muy fácil | 120.3 |
| Deudas → ¿Y si…? (plata extra) | 45 | 8 | 5 | 12 | 0 | 0 | 4.4 % | 6.7 % | 86.6 | muy fácil | 90.7 |
| ¿Y si…? (aumento) | 47 | 8 | 5.2 | 11 | 0 | 0 | 2.1 % | 8.5 % | 97.8 | muy fácil | 101.5 |
| ¿Y si…? (gasto sorpresa) | 45 | 8 | 5.1 | 14 | 0 | 0 | 2.2 % | 4.4 % | 92.3 | muy fácil | 96.2 |
| ¿Y si…? (sin trabajo) | 66 | 8 | 7.8 | 16 | 1 | 0 | 1.5 % | 1.5 % | 88.6 | muy fácil | 92.5 |
| Elegir camino → ¿Qué es? Bola de nieve | 129 | 11 | 11.6 | 27 | 4 | 1 | 2.3 % | 2.3 % | 82.3 | muy fácil | 86.2 |
| Elegir camino → ¿Qué es? Avalancha | 128 | 10 | 12.4 | 27 | 3 | 1 | 3.9 % | 3.1 % | 83.4 | muy fácil | 87.3 |
| Progreso → sticker ganado | 12 | 3 | 3.3 | 4 | 0 | 0 | 16.7 % | 8.3 % | 60.2 | normal | 65.4 |
| Progreso → cajita vacía | 21 | 4 | 4.2 | 6 | 0 | 0 | 4.8 % | 14.3 % | 92.6 | muy fácil | 96.6 |
| Bienvenida/Ajustes → Conectar otro teléfono | 9 | 2 | 4 | 5 | 0 | 0 | 0.0 % | 0.0 % | 86.0 | muy fácil | 90.3 |
| Ajustes → clave de rescate | 40 | 5 | 7.6 | 13 | 0 | 0 | 15.0 % | 0.0 % | 77.9 | bastante fácil | 82.2 |
| Ajustes → confirmar clave | 14 | 2 | 6.5 | 10 | 0 | 0 | 7.1 % | 7.1 % | 61.4 | normal | 66.4 |
| Armá tu plan · pantalla 1 | 51 | 6 | 8 | 13 | 0 | 0 | 2.0 % | 3.9 % | 93.7 | muy fácil | 97.4 |
| Armá tu plan · pantalla 2 | 127 | 20 | 5.8 | 15 | 0 | 0 | 3.1 % | 6.3 % | 85.7 | muy fácil | 89.8 |
| Armá tu plan · pantalla 3 | 80 | 8 | 9.6 | 17 | 1 | 0 | 0.0 % | 8.8 % | 93.6 | muy fácil | 97.3 |
| Armá tu plan · pantalla 4 | 54 | 8 | 6.4 | 12 | 0 | 0 | 5.6 % | 5.6 % | 80.7 | muy fácil | 85.0 |
| Armá tu plan · pantalla 5 | 131 | 16 | 7.9 | 17 | 1 | 0 | 2.3 % | 6.9 % | 88.7 | muy fácil | 92.6 |
| Armá tu plan · pantalla 6 | 85 | 12 | 5.6 | 11 | 0 | 0 | 1.2 % | 17.6 % | 84.1 | muy fácil | 88.3 |
| Progreso con el ejemplo «cards» (18 pagos) | 420 | 73 | 4.5 | 11 | 0 | 0 | 1.9 % | 20.2 % | 90.1 | muy fácil | 94.1 |
| Progreso con el ejemplo «small» (20 pagos) | 432 | 76 | 4.5 | 11 | 0 | 0 | 2.1 % | 20.6 % | 90.4 | muy fácil | 94.4 |
| Progreso con el ejemplo «house» (20 pagos) | 432 | 73 | 4.6 | 11 | 0 | 0 | 2.8 % | 21.5 % | 90.6 | muy fácil | 94.6 |
| Progreso con el ejemplo «tight» (13 pagos) | 416 | 74 | 4.5 | 11 | 0 | 0 | 1.9 % | 19.5 % | 90.3 | muy fácil | 94.4 |
| Progreso con el ejemplo «split» (13 pagos) | 405 | 73 | 4.5 | 11 | 0 | 0 | 1.7 % | 18.8 % | 90.5 | muy fácil | 94.5 |

### Tabla L · Las 30 frases más largas (diccionario completo, sin repetir)

| # | Frase | Clave | Pal. | Síl. | Szig. | Pantalla |
|---:|---|---|---:|---:|---:|---|
| 1 | «Con los dos caminos, la primera en quedar en cero es {name}: en {m1} si pagás primero la más pequeña, en {m2} si pagás primero la más cara.» | `cmp_first_same` | 28 | 46 | 76.5 | no salió en las 103 pantallas medidas · zona: Deudas → comparar caminos |
| 2 | «Cómo sugiero: si pagar primero la más cara te ahorra una semana de trabajo (40 horas) o más en intereses, te sugiero pagar primero la más cara.» | `sheet_rule` | 27 | 52 | 59.8 | Deudas → ¿Qué es? Bola de nieve [nueva] |
| 3 | «En el otro teléfono, abrí Homecoming y tocá «Ya uso Homecoming en otro teléfono» (en la bienvenida) o «Tengo un código o una clave» (en Ajustes).» | `sy_pair_b` | 26 | 53 | 53.8 | no salió en las 103 pantallas medidas · zona: Ajustes → respaldo / otro teléfono |
| 4 | «Agrega a tu calendario un recordatorio para cada deuda (2 días antes y el mismo día, todos los meses) y otro el día que te pagan.» | `rem_hint` | 26 | 48 | 65.8 | Hoy [nueva] |
| 5 | «Tus deudas ya tienen su pago de este mes; los otros {rest} de tu pago del mes podés anotarlos con «Me cayó plata extra».» | `plan_split_left` | 24 | 38 | 84.2 | no salió en las 103 pantallas medidas · zona: Deudas → Tu plan |
| 6 | «Por ejemplo: comida de la casa (súper, pulpería, feria), casa (alquiler), pasajes y gasolina, recibos (luz, agua, internet, celular), salud, estudio y cuido.» | `ess_help` | 23 | 52 | 43.0 | Hoy → Anotar gastos básicos [nueva] |
| 7 | «Lo que queda de tu pago del mes va a la de tasa más alta: la que cobra más intereses por cada colón.» | `sheet_aval_b` | 23 | 33 | 94.4 | Deudas → ¿Qué es? Avalancha [nueva] |
| 8 | «Cargar un ejemplo reemplaza tus datos: antes tocá «Descargar respaldo», más abajo, y con «Restaurar un respaldo» volvés a lo tuyo.» | `set_demo_hint_own` | 21 | 42 | 61.2 | Ajustes (engranaje) [nueva] |
| 9 | «Para que alcance, podés bajar el ahorro o el pago a deudas (sin bajar de los mínimos), o revisar lo básico.» | `r_short_b` | 21 | 37 | 76.1 | no salió en las 103 pantallas medidas · zona: Hoy → Hasta que te paguen |
| 10 | «Antes de que llegue el aguinaldo, decidí qué parte va a deudas, qué parte al ahorro y qué parte a disfrutar.» | `tip50` | 21 | 36 | 79.0 | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 11 | «Con tus deudas, pagar primero la más pequeña también sale más barato: pagás {amount} menos de intereses (unas {hours} horas).» | `wz_rec_snow_cheaper` | 20 | 39 | 65.4 | no salió en las 103 pantallas medidas · zona: Armá tu plan |
| 12 | «Por eso te sugiero pagar primero la más pequeña: ves una deuda en cero antes, y eso ayuda a seguir.» | `wz_rec_snow` | 20 | 36 | 74.7 | no salió en las 103 pantallas medidas · zona: Armá tu plan |
| 13 | «Con 36 % de interés al año, cada ₡100 000 de deuda generan cerca de ₡3 000 de intereses al mes.» | `tip23` | 20 | 36 | 74.7 | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 14 | «Si te ofrecen juntar tus deudas en un préstamo, compará cuánto vas a pagar en total, no solo la cuota.» | `tip22` | 20 | 33 | 84.0 | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 15 | «Después de eso, de lo básico y de tu ahorro, te quedan {free} libres hasta que te paguen el {payday}.» | `hero_free` | 20 | 32 | 87.2 | no salió en las 103 pantallas medidas · zona: Hoy |
| 16 | «Con {pay} al mes, los intereses y las pólizas (unos {interest}) son más que tu pago: así la deuda crece.» | `plan_under_ins` | 20 | 32 | 87.2 | no salió en las 103 pantallas medidas · zona: Deudas → Tu plan |
| 17 | «Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por semana.» | `ct_mn1_b` | 20 | 28 | 99.6 | Tu plata · recorrido 1 de 2 · Lo que te queda [ejemplo] |
| 18 | «Para que funcione bien en iPhone, agregá Homecoming a la pantalla de inicio: en Safari, Compartir › Agregar a inicio.» | `sy_install` | 19 | 41 | 53.4 | Ajustes (engranaje) [nueva] |
| 19 | «Si ahorra menos, te sugiero pagar primero la más pequeña: ver una deuda en cero pronto ayuda a seguir.» | `sheet_rule` | 19 | 36 | 69.8 | Deudas → ¿Qué es? Bola de nieve [nueva] |
| 20 | «El tope legal de intereses, de julio a diciembre de 2026, es 36,48 % en colones y 30,11 % en dólares.» | `tip05` | 19 | 34 | 76.4 | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 21 | «Abrí Homecoming y seguí la lista de Tu plata: primero lo básico y las deudas, después lo que apartás.» | `rem_pay_desc` | 19 | 34 | 76.4 | no salió en las 103 pantallas medidas · zona: Hoy → recordatorios |
| 22 | «Si tu reporte del CIC tiene un error, se pide la corrección primero a la entidad que lo reportó.» | `tip43` | 19 | 32 | 82.9 | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 23 | «Con firma digital, podés ver tu reporte del CIC en la página de la SUGEF, sin ir al banco.» | `tip52` | 19 | 29 | 92.7 | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 24 | «Lo que queda de tu pago del mes va a la más pequeña: la que tiene menos por pagar.» | `sheet_snow_b` | 19 | 26 | 102.6 | Deudas → ¿Qué es? Bola de nieve [nueva] |
| 25 | «Si una empresa privada no te paga el aguinaldo a tiempo, podés denunciarlo en la Inspección de Trabajo.» | `tip54` | 18 | 36 | 64.2 | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 26 | «Esto reemplaza todo lo que tenés ahora (deudas, pagos, ahorro y gastos del año) por el ejemplo «{name}».» | `demo_confirm` | 18 | 35 | 67.7 | no salió en las 103 pantallas medidas · zona: Ajustes → datos de ejemplo |
| 27 | «Con tus deudas, los dos caminos cuestan casi lo mismo: menos de una hora de trabajo de diferencia.» | `cmp_same` | 18 | 32 | 78.1 | no salió en las 103 pantallas medidas · zona: Deudas → comparar caminos |
| 28 | «Primero {name}, la más cara ({apr}% al año): la que cobra más intereses por cada colón que debés.» | `plan_aval` | 18 | 31 | 81.5 | no salió en las 103 pantallas medidas · zona: Deudas → Tu plan |
| 29 | «Antes de firmar como fiador, pensalo bien: si la otra persona no paga, te pueden cobrar a vos.» | `tip27` | 18 | 30 | 85.0 | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 30 | «Una tarjeta grande al 36 % y un préstamo familiar sin intereses: la más cara primero ahorra mucho.» | `demo_cards_b` | 17 | 35 | 61.6 | Ajustes (engranaje) [nueva] |

### Tabla D · Las 30 frases más difíciles (diccionario completo, sin repetir, 6+ palabras)

Orden: primero la «carga» (términos financieros o técnicos distintos + palabras poco frecuentes + empieza con «Si» + paréntesis); a igual carga, el índice Szigriszt más bajo.

| # | Frase | Clave | Pal. | Síl. | Szig. | Qué pesa | Pantalla |
|---:|---|---|---:|---:|---:|---|---|
| 1 | «En el otro teléfono, abrí Homecoming y tocá «Ya uso Homecoming en otro teléfono» (en la bienvenida) o «Tengo un código o una clave» (en Ajustes).» | `sy_pair_b` | 26 | 53 | 53.8 | términos: código; poco frecuentes: homecoming; paréntesis | no salió en las 103 pantallas medidas · zona: Ajustes → respaldo / otro teléfono |
| 2 | «Si pagás primero la más cara, pagás {diff} menos de intereses en total ({hours} horas).» | `cmp_aval_saves` | 15 | 28 | 75.5 | términos: interés, más caro; empieza con «Si»; paréntesis | no salió en las 103 pantallas medidas · zona: Deudas → comparar caminos |
| 3 | «El tope legal de intereses, de julio a diciembre de 2026, es 36,48 % en colones y 30,11 % en dólares.» | `tip05` | 19 | 34 | 76.4 | términos: interés, tope legal, %; poco frecuentes: colones | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 4 | «Primero {name}, la más cara ({apr}% al año): la que cobra más intereses por cada colón que debés.» | `plan_aval` | 18 | 31 | 81.5 | términos: interés, %, más caro; paréntesis | no salió en las 103 pantallas medidas · zona: Deudas → Tu plan |
| 5 | «Cómo sugiero: si pagar primero la más cara te ahorra una semana de trabajo (40 horas) o más en intereses, te sugiero pagar primero la más cara.» | `sheet_rule` | 27 | 52 | 59.8 | términos: interés, más caro; paréntesis | Deudas → ¿Qué es? Bola de nieve [nueva] |
| 6 | «Una tarjeta grande al 36 % y un préstamo familiar sin intereses: la más cara primero ahorra mucho.» | `demo_cards_b` | 17 | 35 | 61.6 | términos: interés, %, más caro | Ajustes (engranaje) [nueva] |
| 7 | «Si dejás una empresa privada antes de diciembre, igual te toca el aguinaldo de los meses trabajados.» | `tip38` | 17 | 35 | 61.6 | términos: aguinaldo; poco frecuentes: trabajados; empieza con «Si» | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 8 | «En empresa privada, al aguinaldo no se le rebajan cargas sociales.» | `tip26` | 11 | 23 | 65.6 | términos: aguinaldo, cargas sociales; poco frecuentes: rebajan | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 9 | «Si pagás primero la más pequeña, pagás {diff} menos de intereses en total ({hours} horas).» | `cmp_snow_saves` | 15 | 29 | 71.4 | términos: interés; empieza con «Si»; paréntesis | no salió en las 103 pantallas medidas · zona: Deudas → comparar caminos |
| 10 | «Deudas grandes con pólizas y un microcrédito al 51,5 %.» | `demo_house_b` | 9 | 18 | 73.2 | términos: póliza, %; poco frecuentes: microcrédito | Ajustes (engranaje) [nueva] |
| 11 | «Para que alcance, podés bajar el ahorro o el pago a deudas (sin bajar de los mínimos), o revisar lo básico.» | `r_short_b` | 21 | 37 | 76.1 | términos: mínimo, gastos básicos; paréntesis | no salió en las 103 pantallas medidas · zona: Hoy → Hasta que te paguen |
| 12 | «Si querés, sumalo a lo básico, o anotá los regalos de diciembre en los gastos del año.» | `ess_help2` | 17 | 30 | 79.9 | términos: gasto anual, gastos básicos; empieza con «Si» | Hoy → Anotar gastos básicos [nueva] |
| 13 | «{pct} de lo que debés · tasa {apr}% al año (el máximo legal) · {hours} h de trabajo» | `tot_row_guess` | 16 | 27 | 85.7 | términos: tasa, %; paréntesis | no salió en las 103 pantallas medidas · zona: Deudas → Debés en total |
| 14 | «Con {pay} al mes, los intereses y las pólizas (unos {interest}) son más que tu pago: así la deuda crece.» | `plan_under_ins` | 20 | 32 | 87.2 | términos: interés, póliza; paréntesis | no salió en las 103 pantallas medidas · zona: Deudas → Tu plan |
| 15 | «Si la mitad va al plan ({half}), terminás {months} meses antes.» | `wi_raise_r` | 11 | 18 | 93.9 | términos: plan; empieza con «Si»; paréntesis | ¿Y si…? (aumento) [nueva] |
| 16 | «Te quedan {left} ({months} de gastos básicos) y el plan no se mueve.» | `wi_surprise_cover` | 13 | 20 | 98.0 | términos: plan, gastos básicos; paréntesis | ¿Y si…? (gasto sorpresa) [ejemplo] |
| 17 | «Si lo básico te sale más caro, te va a quedar menos de {amount}.» | `r_honest` | 14 | 21 | 99.4 | términos: gastos básicos, más caro; empieza con «Si» | Hoy → Hasta que te paguen [ejemplo] |
| 18 | «Si lo básico te sale más caro, te va a faltar más de {amount}.» | `r_honest_short` | 14 | 20 | 103.8 | términos: gastos básicos, más caro; empieza con «Si» | no salió en las 103 pantallas medidas · zona: Hoy → Hasta que te paguen |
| 19 | «Por ejemplo: comida de la casa (súper, pulpería, feria), casa (alquiler), pasajes y gasolina, recibos (luz, agua, internet, celular), salud, estudio y cuido.» | `ess_help` | 23 | 52 | 43.0 | poco frecuentes: pulpería; paréntesis | Hoy → Anotar gastos básicos [nueva] |
| 20 | «Marchamo, Riteve, entrada a clases, regalos de diciembre.» | `yearly_empty` | 8 | 19 | 50.9 | poco frecuentes: marchamo, riteve | Tu plata [nueva] |
| 21 | «Los otros teléfonos dejan de sincronizar.» | `sy_del_confirm` | 6 | 14 | 55.5 | términos: sincronizar; poco frecuentes: sincronizar | no salió en las 103 pantallas medidas · zona: Ajustes → respaldo / otro teléfono |
| 22 | «Cargar un ejemplo reemplaza tus datos: antes tocá «Descargar respaldo», más abajo, y con «Restaurar un respaldo» volvés a lo tuyo.» | `set_demo_hint_own` | 21 | 42 | 61.2 | términos: respaldo, restaurar | Ajustes (engranaje) [nueva] |
| 23 | «Podés pedir tu reporte del CIC en cualquier banco o cooperativa supervisada por la SUGEF.» | `tip31` | 15 | 31 | 63.1 | poco frecuentes: sugef, supervisada | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 24 | «Si una empresa privada no te paga el aguinaldo a tiempo, podés denunciarlo en la Inspección de Trabajo.» | `tip54` | 18 | 36 | 64.2 | términos: aguinaldo; empieza con «Si» | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 25 | «La diferencia en intereses es mínima ({amount}): menos de una hora de trabajo.» | `wz_rec_snow_tiny` | 13 | 27 | 64.4 | términos: interés; paréntesis | no salió en las 103 pantallas medidas · zona: Armá tu plan |
| 26 | «Si al salir de una empresa privada no te pagaron el aguinaldo, tenés un año para reclamarlo.» | `tip49` | 17 | 34 | 65.2 | términos: aguinaldo; empieza con «Si» | Tu plata [nueva] |
| 27 | «Con tus deudas, pagar primero la más pequeña también sale más barato: pagás {amount} menos de intereses (unas {hours} horas).» | `wz_rec_snow_cheaper` | 20 | 39 | 65.4 | términos: interés; paréntesis | no salió en las 103 pantallas medidas · zona: Armá tu plan |
| 28 | «Terminás {months} antes y te ahorrás {interest} de intereses ({hours} horas).» | `wi_extra_gain (+wi_extra_spill, wi_extra_spill_n, wi_extra_r)` | 11 | 23 | 65.6 | términos: interés; paréntesis | no salió en las 103 pantallas medidas · zona: ¿Y si…? |
| 29 | «Tocá «Cambiar» en «Lo básico» para corregirlo.» | `r_honest` | 7 | 15 | 66.3 | términos: gastos básicos; poco frecuentes: corregirlo | Hoy → Hasta que te paguen [ejemplo] |
| 30 | «Te ahorrás {interest} de intereses ({hours} horas).» | `wi_extra_gain_same (+wi_extra_spill_same, wi_extra_spill_n_same, wi_extra_none)` | 7 | 15 | 66.3 | términos: interés; paréntesis | no salió en las 103 pantallas medidas · zona: ¿Y si…? |

### Tabla D2 · Las 10 más difíciles solo por la fórmula (Szigriszt más bajo, 8+ palabras)

| # | Frase | Clave | Pal. | Síl. | Szig. | Pantalla |
|---:|---|---|---:|---:|---:|---|
| 1 | «Por ejemplo: comida de la casa (súper, pulpería, feria), casa (alquiler), pasajes y gasolina, recibos (luz, agua, internet, celular), salud, estudio y cuido.» | `ess_help` | 23 | 52 | 43.0 | Hoy → Anotar gastos básicos [nueva] |
| 2 | «Además del respaldo automático, podés descargar un archivo de respaldo cuando querás.» | `data_hint_sync` | 12 | 29 | 44.3 | no salió en las 103 pantallas medidas · zona: data |
| 3 | «Marchamo, Riteve, entrada a clases, regalos de diciembre.» | `yearly_empty` | 8 | 19 | 50.9 | Tu plata [nueva] |
| 4 | «Para que funcione bien en iPhone, agregá Homecoming a la pantalla de inicio: en Safari, Compartir › Agregar a inicio.» | `sy_install` | 19 | 41 | 53.4 | Ajustes (engranaje) [nueva] |
| 5 | «Abrí el archivo para agregar los recordatorios a tu calendario.» | `rem_done` | 10 | 23 | 53.5 | no salió en las 103 pantallas medidas · zona: Hoy → recordatorios |
| 6 | «Sin salario y sin ahorro, cada mes necesitaría otro apoyo.» | `wi_job_zero` | 10 | 23 | 53.5 | no salió en las 103 pantallas medidas · zona: ¿Y si…? |
| 7 | «Para confirmar que la guardaste, escribí los últimos 4 caracteres.» | `sy_conf_b` | 10 | 23 | 53.5 | Ajustes → confirmar clave [ejemplo] |
| 8 | «En el otro teléfono, abrí Homecoming y tocá «Ya uso Homecoming en otro teléfono» (en la bienvenida) o «Tengo un código o una clave» (en Ajustes).» | `sy_pair_b` | 26 | 53 | 53.8 | no salió en las 103 pantallas medidas · zona: Ajustes → respaldo / otro teléfono |
| 9 | «Cinco deudas pequeñas, una sin intereses: la más pequeña primero da victorias rápidas.» | `demo_small_b` | 13 | 29 | 54.9 | Ajustes (engranaje) [nueva] |
| 10 | «En empresa privada, el aguinaldo es lo que ganaste de diciembre a noviembre, dividido entre 12.» | `tip02` | 16 | 34 | 58.4 | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |

### Tabla M · Todas las frases de más de 15 palabras (diccionario)

| Pal. | Frase | Clave | Pantalla |
|---:|---|---|---|
| 28 | «Con los dos caminos, la primera en quedar en cero es {name}: en {m1} si pagás primero la más pequeña, en {m2} si pagás primero la más cara.» | `cmp_first_same` | no salió en las 103 pantallas medidas · zona: Deudas → comparar caminos |
| 27 | «Cómo sugiero: si pagar primero la más cara te ahorra una semana de trabajo (40 horas) o más en intereses, te sugiero pagar primero la más cara.» | `sheet_rule` | Deudas → ¿Qué es? Bola de nieve [nueva] |
| 26 | «Agrega a tu calendario un recordatorio para cada deuda (2 días antes y el mismo día, todos los meses) y otro el día que te pagan.» | `rem_hint` | Hoy [nueva] |
| 26 | «En el otro teléfono, abrí Homecoming y tocá «Ya uso Homecoming en otro teléfono» (en la bienvenida) o «Tengo un código o una clave» (en Ajustes).» | `sy_pair_b` | no salió en las 103 pantallas medidas · zona: Ajustes → respaldo / otro teléfono |
| 24 | «Tus deudas ya tienen su pago de este mes; los otros {rest} de tu pago del mes podés anotarlos con «Me cayó plata extra».» | `plan_split_left` | no salió en las 103 pantallas medidas · zona: Deudas → Tu plan |
| 23 | «Lo que queda de tu pago del mes va a la de tasa más alta: la que cobra más intereses por cada colón.» | `sheet_aval_b` | Deudas → ¿Qué es? Avalancha [nueva] |
| 23 | «Por ejemplo: comida de la casa (súper, pulpería, feria), casa (alquiler), pasajes y gasolina, recibos (luz, agua, internet, celular), salud, estudio y cuido.» | `ess_help` | Hoy → Anotar gastos básicos [nueva] |
| 21 | «Cargar un ejemplo reemplaza tus datos: antes tocá «Descargar respaldo», más abajo, y con «Restaurar un respaldo» volvés a lo tuyo.» | `set_demo_hint_own` | Ajustes (engranaje) [nueva] |
| 21 | «Antes de que llegue el aguinaldo, decidí qué parte va a deudas, qué parte al ahorro y qué parte a disfrutar.» | `tip50` | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 21 | «Para que alcance, podés bajar el ahorro o el pago a deudas (sin bajar de los mínimos), o revisar lo básico.» | `r_short_b` | no salió en las 103 pantallas medidas · zona: Hoy → Hasta que te paguen |
| 20 | «Por eso te sugiero pagar primero la más pequeña: ves una deuda en cero antes, y eso ayuda a seguir.» | `wz_rec_snow` | no salió en las 103 pantallas medidas · zona: Armá tu plan |
| 20 | «Con tus deudas, pagar primero la más pequeña también sale más barato: pagás {amount} menos de intereses (unas {hours} horas).» | `wz_rec_snow_cheaper` | no salió en las 103 pantallas medidas · zona: Armá tu plan |
| 20 | «Si te ofrecen juntar tus deudas en un préstamo, compará cuánto vas a pagar en total, no solo la cuota.» | `tip22` | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 20 | «Con 36 % de interés al año, cada ₡100 000 de deuda generan cerca de ₡3 000 de intereses al mes.» | `tip23` | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 20 | «Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por semana.» | `ct_mn1_b` | Tu plata · recorrido 1 de 2 · Lo que te queda [ejemplo] |
| 20 | «Después de eso, de lo básico y de tu ahorro, te quedan {free} libres hasta que te paguen el {payday}.» | `hero_free` | no salió en las 103 pantallas medidas · zona: Hoy |
| 20 | «Con {pay} al mes, los intereses y las pólizas (unos {interest}) son más que tu pago: así la deuda crece.» | `plan_under_ins` | no salió en las 103 pantallas medidas · zona: Deudas → Tu plan |
| 19 | «Lo que queda de tu pago del mes va a la más pequeña: la que tiene menos por pagar.» | `sheet_snow_b` | Deudas → ¿Qué es? Bola de nieve [nueva] |
| 19 | «Si ahorra menos, te sugiero pagar primero la más pequeña: ver una deuda en cero pronto ayuda a seguir.» | `sheet_rule` | Deudas → ¿Qué es? Bola de nieve [nueva] |
| 19 | «El tope legal de intereses, de julio a diciembre de 2026, es 36,48 % en colones y 30,11 % en dólares.» | `tip05` | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 19 | «Si tu reporte del CIC tiene un error, se pide la corrección primero a la entidad que lo reportó.» | `tip43` | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 19 | «Con firma digital, podés ver tu reporte del CIC en la página de la SUGEF, sin ir al banco.» | `tip52` | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 19 | «Abrí Homecoming y seguí la lista de Tu plata: primero lo básico y las deudas, después lo que apartás.» | `rem_pay_desc` | no salió en las 103 pantallas medidas · zona: Hoy → recordatorios |
| 19 | «Para que funcione bien en iPhone, agregá Homecoming a la pantalla de inicio: en Safari, Compartir › Agregar a inicio.» | `sy_install` | Ajustes (engranaje) [nueva] |
| 18 | «Esto reemplaza todo lo que tenés ahora (deudas, pagos, ahorro y gastos del año) por el ejemplo «{name}».» | `demo_confirm` | no salió en las 103 pantallas medidas · zona: Ajustes → datos de ejemplo |
| 18 | «Antes de firmar como fiador, pensalo bien: si la otra persona no paga, te pueden cobrar a vos.» | `tip27` | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 18 | «Si una empresa privada no te paga el aguinaldo a tiempo, podés denunciarlo en la Inspección de Trabajo.» | `tip54` | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 18 | «Primero {name}, la más cara ({apr}% al año): la que cobra más intereses por cada colón que debés.» | `plan_aval` | no salió en las 103 pantallas medidas · zona: Deudas → Tu plan |
| 18 | «Con tus deudas, los dos caminos cuestan casi lo mismo: menos de una hora de trabajo de diferencia.» | `cmp_same` | no salió en las 103 pantallas medidas · zona: Deudas → comparar caminos |
| 17 | «Con tus deudas, los dos caminos dan lo mismo: la más pequeña también es la más cara.» | `wz_rec_equal` | Armá tu plan · elegir camino (variante con 2 deudas) [nueva] |
| 17 | «Lo que pongás de más va a una sola deuda a la vez, y así terminás antes.» | `wz2_b` | Armá tu plan · pantalla 3 [ejemplo] |
| 17 | «Revisá tus gastos básicos, y hablá con el banco antes de atrasarte: casi siempre quedan más opciones.» | `wz3_gap_tight` | no salió en las 103 pantallas medidas · zona: Armá tu plan · paso 3 |
| 17 | «Con {pay} al mes, los intereses (unos {interest}) son más que tu pago: así la deuda crece.» | `plan_under` | no salió en las 103 pantallas medidas · zona: Deudas → Tu plan |
| 17 | «Una tarjeta grande al 36 % y un préstamo familiar sin intereses: la más cara primero ahorra mucho.» | `demo_cards_b` | Ajustes (engranaje) [nueva] |
| 17 | «En una encuesta de 2026, solo la mitad de las personas dijo que ahorra todos los meses.» | `tip28` | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 17 | «Si dejás una empresa privada antes de diciembre, igual te toca el aguinaldo de los meses trabajados.» | `tip38` | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 17 | «El Banco Central actualiza los topes de intereses dos veces al año: en enero y en julio.» | `tip41` | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 17 | «Si al salir de una empresa privada no te pagaron el aguinaldo, tenés un año para reclamarlo.» | `tip49` | Tu plata [nueva] |
| 17 | «Si querés, sumalo a lo básico, o anotá los regalos de diciembre en los gastos del año.» | `ess_help2` | Hoy → Anotar gastos básicos [nueva] |
| 17 | «Si te cae esa plata, anotala con «Me cayó plata extra» así, una vez por deuda: {parts}.» | `wi_extra_how` | no salió en las 103 pantallas medidas · zona: ¿Y si…? |
| 16 | «Aun pagando solo los mínimos y sin ahorro, la plata del mes no alcanza por {gap}.» | `wz3_gap_tight` | no salió en las 103 pantallas medidas · zona: Armá tu plan · paso 3 |
| 16 | «Elegí otro caso para ver cómo cambia el plan y por qué se recomienda cada camino.» | `set_demo_hint` | Ajustes (engranaje) [ejemplo] |
| 16 | «En Deudas podés separar cada deuda con su tasa real, y en Ajustes, tus gastos básicos.» | `ob_reveal_hint` | Tus horas (antes de entrar) [nueva] |
| 16 | «En empresa privada, el aguinaldo es lo que ganaste de diciembre a noviembre, dividido entre 12.» | `tip02` | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 16 | «Si este mes te sobra plata, ponela en la deuda que va primero en tu plan.» | `tip04` | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 16 | «Pedí tu reporte del CIC una vez al año y revisá que cada deuda sea tuya.» | `tip47` | no salió en las 103 pantallas medidas · zona: Tu plata → consejo que rota |
| 16 | «{pct} de lo que debés · tasa {apr}% al año (el máximo legal) · {hours} h de trabajo» | `tot_row_guess` | no salió en las 103 pantallas medidas · zona: Deudas → Debés en total |
| 16 | «Es lo que ya pagaste este mes más los mínimos que faltan, que se pagan igual.» | `plan_split_over` | no salió en las 103 pantallas medidas · zona: Deudas → Tu plan |
| 16 | «Los otros {rest} salen del pago a deudas, pero no cambia el mes en que terminás.» | `wi_surprise_same` | no salió en las 103 pantallas medidas · zona: ¿Y si…? |
| 16 | «Mientras tanto pagás solo los mínimos, y nada de lo que trajiste a casa se pierde.» | `wi_job_r` | ¿Y si…? (sin trabajo) [ejemplo] |
| 16 | «Tus números se guardan cerrados en nuestro servidor, con una llave que solo tienen tus teléfonos.» | `sy_off_hint` | Ajustes (engranaje) [nueva] |
| 16 | «Lo que ya tienen se queda en esos teléfonos: eso no se puede borrar desde aquí.» | `sy_rot_confirm` | no salió en las 103 pantallas medidas · zona: Ajustes → respaldo / otro teléfono |

## 7. Archivos (al lado de este informe)

- `frases_diccionario.json`: **cada frase del diccionario** (1.013): clave I18N, frase, palabras, sílabas, sílabas por palabra, palabras de 4+ sílabas, Szigriszt, Fernández Huerta, términos, paréntesis, dos ideas, «Si…», pantallas donde salió o zona deducida.
- `frases_pantalla.json`: cada frase tal como se vio en las 103 pantallas, con su clave (si calzó), px, palabras, sílabas e índices.
- `pantallas.json`: la tabla P en datos. `terminos.json`: conteo y primera aparición de cada término. `tablas.json`: rankings, nombres del ahorro, palabras de las personas simuladas. `resumen.json`, `numeros_por_pantalla.json`.
- `i18n_es.json`: el diccionario sacado. `captura/`: script de Playwright, textos por bloque y pantallas.
- Scripts: `lectura.py` (sílabas, frases, índices), `tablas.py`, `gen_tablas_md.py`.

## 8. Fuentes y qué tan confiables son

- **Barrio-Cantalejo y otros (2008), «Validación de la Escala INFLESZ…», *Anales del Sistema Sanitario de Navarra* 31(2)** ([SciELO](https://scielo.isciii.es/scielo.php?script=sci_arttext&pid=S1137-66272008000300004)). Revista con revisión de pares; validada con textos de salud para pacientes en España. Buena para los cortes de la escala; no está hecha para pantallas de una app ni para Costa Rica.
- **Szigriszt-Pazos (1993)**, tesis doctoral (Universidad Complutense). No la leí; la fórmula la tomo de la cita en el artículo de INFLESZ y de [legible.es](https://legible.es/blog/lecturabilidad-fernandez-huerta/). Confianza media-alta: es la fórmula más citada en español.
- **Fernández Huerta (1959) y la corrección de Gwillim Law (2011)** ([LINGUIST List 22.2332](https://linguistlist.org/issues/22/2332/)). No leí el mensaje completo; la búsqueda confirma que existe y de qué trata. Usé la versión con palabras por frase (paralela a Flesch). Solo la uso de control; si estuviera mal, no cambia nada: da lo mismo que Szigriszt en orden.
- **`wordfreq` 3.1 (Robyn Speer)**, frecuencias del español de subtítulos, Wikipedia, noticias y web. Sirve para «palabra rara sí o no»; no conoce el voseo ni el habla tica («marchamo» sale rara, aunque todo tico la conoce).
- **Personas simuladas** (`prueba/voces_datos.py`): son modelos, no personas. Útiles para ver qué palabras podrían trabar; no cuentan como evidencia de uso real.
- **Relato de la tester** (`00-sesion-beta-tester.md`): una persona, contado de memoria, sin grabación. Es la única evidencia real y la puse por encima de todo lo demás.

## Cómo llegué aquí

- **Qué supuse.** Que el orden en que la persona nueva ve las pantallas es bienvenida → Hoy → Deudas → Tu plata → Progreso → hojas → Armá tu plan (el orden de M1). Si la persona entra primero a Armá tu plan desde «Tus próximos pasos», «mínimo» y «cuota» aparecerían antes y ahí sí están explicados (a 13 px). Supuse que un número vale 2 sílabas; si los leyera completos («cuatro millones ciento veinticinco mil…»), las pantallas de montos saldrían más difíciles.
- **Qué pesé más.** La tester, por encima de la fórmula. Cuando la fórmula dijo «muy fácil» en las pantallas donde ella se trabó, no lo tomé como buena noticia: lo tomé como señal de que la fórmula mide otra cosa. Por eso agregué conteos que sí se ven en su sesión: términos sin explicar, letra de las frases largas, nombres del ahorro, números por pantalla.
- **Dudas.** (1) «Mínimos»: la tester dijo no entenderlos en las 3 preguntas, pero en v7.50 (y en las 60 versiones anteriores) esa palabra no está ahí. No sé en qué pantalla la vio; puede ser memoria de Wilmer. (2) Qué cuenta como «explicado» es criterio mío; otra persona podría marcar distinto 3 o 4 de los 24. (3) El índice con pantallas de 20–60 palabras es inestable. (4) El detector de «dos ideas» es aproximado (una «y» con 3+ palabras a cada lado); cuenta enumeraciones como dos ideas. (5) 342 claves no salieron en las pantallas recorridas; sus números solo están en el diccionario.
- **Sesgos posibles.** Leo español estándar y escrito; una persona de 60 años con renta y préstamos informales lee distinto, y no tengo cómo medirlo. La «carga» de la tabla D la armé yo (términos + palabras raras + «Si» + paréntesis); cambia el orden si se pesan distinto. Las personas simuladas y yo venimos del mismo tipo de modelo, así que podemos tropezar en las mismas cosas y pasar por alto las mismas.
