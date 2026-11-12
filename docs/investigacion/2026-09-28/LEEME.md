# Investigación del 2026-09-28: presupuesto, captura de gastos y enganche

## Qué hay en esta carpeta y qué tan confiable es

Seis informes, cada uno con un escéptico que intentó refutarlo (`verificacion/`), y dos críticos sobre la versión 1 del spec 6e9 (`criticas/`). **Donde un veredicto refuta algo de un informe, manda el veredicto.** El spec 6e9 versión 2 ya está corregido con ellos.

| # | Informe | Veredicto | Qué cayó (lo principal) |
|---|---|---|---|
| 1 | `1-captura-y-ocr.md` | `verificacion/1-captura.md` | Tesseract.js pesa de 3 a 5 MB (no 4,2) y baja partes de internet por defecto; «acierta la mitad» no se sostiene (la métrica es otra y los recibos eran en inglés); el Atajo de iOS abre Safari, no la app instalada; la regla para leer montos probada en Node agarra fechas y referencias |
| 2 | `2-metodos-de-presupuesto.md` | `verificacion/2-metodos.md` | Los estudios de ahorro automático y de sobres no respaldan una lista que se marca a mano; «por semana» no tiene estudio a favor (es una apuesta); lo básico lo estima la persona, así que sale corto; «el día a día» contaba dos veces comida y pasajes; el orden de la ENIGH estaba al revés |
| 3 | `3-enganche.md` | `verificacion/3-enganche.md` | El puntito en el ícono no se actualiza sin servidor ni avisa el mes siguiente; «ahorro con nombre se respeta más» es al revés para emergencias; el recordatorio mensual por deuda ya existía; la app sí tiene una racha que se rompe (`onTimeStreak`) |
| 4 | `4-contexto-tico.md` | `verificacion/4-tico.md` | El art. 168 pone un máximo de una quincena para trabajo manual (no «permite»); informal no quiere decir sin día de pago; el 80 % de uso de SINPE no se puede poner en pantalla |
| 5 | `5-paso-2.md` | `verificacion/5-paso-2.md` | Los conteos de «personas simuladas» no son datos; textos mejores para el paso 2 (ya están en el spec) |
| 6 | `6-apps-y-precios.md` | `verificacion/6-apps.md` | Que otra app tenga algo no prueba que funcione; «Datos de ejemplo» no es un modo demo (borra tus datos); un sticker por apoyar choca con la regla del PRO |

Límites: muchos sitios primarios estaban bloqueados por la red del entorno; cada dato dice si se abrió la fuente. Nada de esto es un ensayo en Costa Rica: lo tico son encuestas (ENIGH, OCF/SUGEF/CAF) y la ley.

# Listas: qué falta para cerrar la beta y qué va después o al PRO

Primero lo honesto: **el spec no tiene una lista «PRO».** Nunca se decidió cobrar, ni qué se cobraría. Lo que existe es «después de la beta»: la línea del §7 («Features nuevas (coach, importación de correo, mascota, chequeo mensual, gastos hormiga) entran solo cuando la beta con amigos cierre sin bugs de idioma ni de datos»), la última línea de Pendientes en CLAUDE.md («Después de la beta, con investigación primero: check-in mensual y lectura de correos del banco») y lo «parqueado» del §1. La lista B junta eso, más lo que salió hoy de la investigación, y marca qué es idea nueva.

Cómo cierra la beta según el spec (§7): la beta con amigos «cierra sin bugs de idioma ni de datos». Por eso la lista A separa: lo que hay que hacer **antes de repartirla**, lo que se mide **durante**, y lo que **puede esperar**.

## A. Qué falta para cerrar la beta

Tamaños: horas de trabajo de código con pruebas incluidas; «Wilmer» = decisión o prueba suya; «personas» = probar con 5 personas.

### A1. Antes de repartir la beta (bloqueante o muy recomendado)

| # | Qué | Por qué pesa | Quién | Tamaño |
|---|---|---|---|---|
| 1 | **Paso 2 de Armá tu plan: «¿cuánto más que los mínimos podés poner?» y la aritmética una sola vez** (propuesta 6e9 B) | Feedback real de hoy: sigue confuso. Es la pantalla que decide el plan. Repartir la beta con una pantalla que ya sabemos que confunde es medir lo que ya sabemos. | Wilmer aprueba → código | 5–7 h |
| 2 | **Probar en iPhone real (10 minutos):** instalada, deslizar desde el borde con Ajustes abierto (debe cerrar la hoja, no salir de la app); en Safari, atrás, adelante y recargar con una hoja abierta; la fila «Ya de vuelta en casa» alineada; el recorrido al entrar; el botón «Pegar» y el globito de iOS (para lo de después). | Si el gesto saca de la app, el spec prevé un gesto propio (6e7 A). Nunca se ha probado en el teléfono. | Wilmer | 10 min (+2 h de código si falla) |
| 3 | **«Ya pagué» con intereses en 0** (6e5 D): hoy, si la persona no toca el campo, todo el pago cuenta como capital y la deuda baja más de lo real. Propuesta ya escrita: arrancar con el interés estimado (saldo × tasa ÷ 1200) y decir «estimado, corregilo con tu comprobante». | Es un bug de datos en potencia: la beta debe cerrar «sin bugs de datos». Con el Carro del ejemplo casi duplica el capital pagado. | Wilmer decide → código | 2 h |
| 4 | **Guía del tester (`app/guia.html`)** al día: hojas de deuda y de gasto del año, ejemplos en Ajustes con respaldo antes, recorrido nuevo, «¿Cómo funciona esta pantalla?», el paso 2 nuevo, qué probar y cómo mandar comentarios. | Es lo primero que ve un tester; hoy describe v7.8. | Código | 1 h |
| 5 | **Encuesta (`app/encuesta.html`)**: que pregunte lo que queremos aprender: «¿qué quiere decir este número?» (paso 2), «la más cara» vs «la más grande», «mínimos y cuotas», «¿te alcanzó esta semana?», y a dónde llegan las respuestas. | Hoy es la de v6. Sin esto la beta no produce datos. | Wilmer decide destino → código | 1–2 h |
| 6 | **Peso: `index.html` pasó de 3,1 a 3,6 MB con el arte de hoy** (primera apertura ~5 s en 4G, más en 3G). Opción medida antes: 480×360 sin cambiar dibujos (baja a ~1,5 MB). | Un tester con datos móviles y una primera apertura lenta abandona antes de la bienvenida. | Wilmer decide → código | 1 h |
| 7 | **Textos por aprobar que ya están en el código:** 6e5 C, 6e7 C, las 56 frases (revisar con ojo tico) y el recorrido nuevo (6e8 C). | Cierre de «bugs de idioma». | Wilmer lee | 45 min |
| 8 | **Decisiones chicas de matemática (6e5 D)** que cambian números en pantalla: fecha de fin (mostrar o no); pago exactamente igual a intereses (frase); meta pagada este mes con menos de lo planeado (opción a o b). | Son inconsistencias visibles que un tester va a reportar como bug. | Wilmer decide → código | 2 h en total |
| 9 | **Logística de la beta:** cuántas personas (recomendado 8–12), cuánto dura (2 períodos de pago), por dónde llegan los comentarios (WhatsApp, formulario), y quién los junta. | Sin esto no hay «cierre». | Wilmer | 30 min |

### A2. Durante la beta (medir con personas; ya hay propuesta o pantalla)

| # | Qué medir | Cómo | Origen |
|---|---|---|---|
| 10 | Paso 2 nuevo: «¿Qué quiere decir este número?» y «¿Qué tenés que escribir aquí?» | 5 personas, en voz alta | 6e7 D, hoy |
| 11 | «La más cara» ¿se entiende como «la más grande»? | Ejemplo «Tarjeta cara» (deuda grande de tasa baja + pequeña de tasa alta) | 6e7 D |
| 12 | «Pagos mínimos» vs «mínimos y cuotas» para quien solo tiene préstamos | 5 personas | 6e7 D |
| 13 | Metáfora de bola de nieve: dominó vs bolinchas vs piedras («¿qué ves?», «¿es algo bueno o malo?») | 5 personas, miniaturas de 88×66 | 6e8 G |
| 14 | Barra del salario en «Hasta que te paguen» | 5 personas, boceto en papel | 6e7 D |
| 15 | «¿Te alcanzó esta semana?» (propuesta 6e9): ¿lo tocarían cada semana? | 5 personas | hoy, frente métodos |
| 16 | Muestras de mensajes del banco: 5 personas de bancos distintos pegan 3 mensajes (SINPE recibido, enviado, compra) tapando datos | Requisito para «Pegar» (6e9 B, fase 3) | hoy, frente captura |
| 17 | ¿Cuántos cobran por quincena? ¿Cuántos tienen facturas electrónicas en el correo? | Dos preguntas en la encuesta | hoy |
| 18 | Live Text: ¿alguien sabe copiar un número de una foto? | 5 personas, 1 minuto | hoy, frente captura |

### A3. Puede esperar (no bloquea repartir ni cerrar la beta)

| # | Qué | Quién | Tamaño |
|---|---|---|---|
| 19 | Stickers 09–26 con Astra (prompt listo en el chat del 2026-09-28; la app muestra los de código mientras) | Wilmer genera → integración | 1 h por lote |
| 20 | Contraste del botón rojo de noche (2,4:1; token `--red` oscuro) | Wilmer aprueba token → código | 30 min |
| 21 | Seis colores del anillo de «Debés en total» (validados con daltonismo; hoy usa los tokens) | Wilmer | 30 min |
| 22 | Gastos del año con «sobre» (6e6, opción A); hoy está la B («Ya lo pagué») | Wilmer | 4 h |
| 23 | «Me cayó plata extra» para lo que sobra del pago del mes (botón propio) y que reparta sola entre deudas (v7.29) | Wilmer | 3 h |
| 24 | Aguinaldo: reparto (mitad al ahorro, 70 % del resto a deuda) al spec, y apartar primero lo de diciembre; «Lo pago con el aguinaldo» (6e6 a) | Wilmer | 3 h |
| 25 | Horas con el salario de cada pago (hoy, si sube el salario, las horas ganadas bajan) | Wilmer | 2 h |
| 26 | Pólizas en la comparación de caminos; «La siguiente meta son 6»; «setiembre» o «septiembre» | Wilmer | 1 h |
| 27 | Tasa tope BCCR («No la sé»): **actualizar en enero de 2027** (hoy 36,48 % / 30,11 %) | Calendario | 15 min |
| 28 | Recorrido «para mostrar la app» con datos de ejemplo (6e7 B, opción 3); hoy está la opción 0 (Safari + «Tarjeta cara» + guía) | Wilmer | 4 h |
| 29 | VoiceOver: los carretes de números se leen mal (revisión 2026-09-27) | Código | 2 h |
| 30 | Gesto de atrás propio si el del iPhone falla instalada (6e7 A) | Depende del #2 | 2 h |

## B. Qué va después de la beta o al PRO

### B1. Lo que el spec ya nombra (después de la beta)

| Qué | Dónde lo dice | Nota |
|---|---|---|
| Coach | spec §7 (línea «Features nuevas…») | Sin definir. |
| Importación de correo / lectura de correos del banco | spec §7; CLAUDE.md Pendientes (última línea) | Hoy sabemos que una PWA no puede leer correo ni SMS sola; la forma realista es «Pegar» y, en Android, compartir (frente captura). |
| Mascota | spec §7 | El tarrito ya hace de compañero (DECISIONES.md). |
| Chequeo / check-in mensual | spec §7; CLAUDE.md | La investigación de hoy sugiere semanal o por quincena, no mensual (frente métodos, H19–H23). |
| Gastos hormiga | spec §7 | Es el registro de gastos variables. Entra por la pestaña de presupuesto (6e9), en fases. |
| Parqueado en §1: tour de 9 pasos, calendario como pestaña, «Dinero» como pestaña, escenarios como pestaña, Cash Flow Index visible, «saldo vinculado», «cómo pagaste», copos, reflexión semanal, notas, muestras de plan | spec §1 | «Dinero como tab» y «reflexión semanal» son, en parte, lo que hoy se vuelve a pedir como Presupuesto. |
| §9 «por construir»: hito de 8 horas (ya existe, `h8`), mensajes de logro con variedad (las 56 frases lo cubren en parte), «efecto IKEA» al nombrar deudas (ya existe) | spec §9 | Marcar como hechos en el spec. |
| Gastos del año: (b) recordatorio del mes del cobro, y lo que sigue de 6e6 | spec 6e6 | |
| Stickers en inglés (segundo set) | spec 6i | Después de los 26 en español. |
| Notificaciones | no está en el spec; sale en cada conversación | En iOS, una PWA solo recibe push con servidor (iOS 16.4+, instalada). Sin servidor: recordatorios de calendario (.ics), que ya existen. |

### B2. Lo que salió hoy de la investigación (idea nueva, no decidida)

| Qué | Fase sugerida | Por qué no ahora |
|---|---|---|
| «Pegar» el mensaje del banco (SINPE, compra) y sacar monto y nombre | Después de la beta, cuando haya 15 muestras de mensajes | Sin muestras, la regla adivina y frustra. |
| Compartir texto desde la app del banco (Web Share Target), solo Android | Después de «Pegar» | iOS no lo tiene y WebKit está «neutral». |
| Leer el XML de la factura electrónica (total, fecha, comercio, líneas CABYS) | Solo si 10 personas dicen tener facturas en el correo | El consumidor común recibe papel; en iPhone son 5 pasos. |
| Atajo de iOS para compartir a la app | **No** | Abre Safari, que en iPhone guarda los datos aparte de la app instalada. |
| Quincena: dos días de pago | Va en la propuesta 6e9 (decisión de Wilmer) | Cambia motor y recibo; primero el spec y `mathcheck.py`. |
| OCR (Tesseract, Paddle, nube) | **Nunca**, mientras la app sea de un archivo y sin servidor | 3 a 29 MB, baja partes de internet, falló en iPhone en 2023; no hay datos confiables de acierto en recibos ticos; la nube rompe «tus datos se quedan en tu teléfono». |

### B3. Qué cobran otras apps (App Store de EE. UU., leída el 2026-09-28)

YNAB US$14.99 al mes o US$109 al año (sin versión gratis); Copilot US$13 al mes o US$95 al año; Goodbudget Premium US$9.99 al mes o US$79.99 al año (gratis: 10 sobres); Spendee US$5.99 al mes, US$35.99 al año o US$44.99 de por vida; Wallet de US$5.99 a US$49.99; Diquis (tica, sin conexión y sin cuenta) gratis con ₡499 al mes por categorías propias. **Lo que casi todas cobran es la conexión al banco**, que Homecoming no puede dar sin servidor. Las billeteras latinas (Nequi, Mercado Pago, Nu, Ualá) son gratis y ganan con crédito. Ninguno de los cuatro bancos grandes de Costa Rica tiene un presupuesto real en su app.

### B4. Qué podría ser PRO en Homecoming (idea, no decidida)

Regla antes de cualquier cobro (spec 6e9 C): **lo gratis alcanza para salir de la deuda; PRO nunca toca la matemática, el plan, los recordatorios, el respaldo ni los logros; nada de lo que se paga da stickers ni logros.**

| Opción | Qué exige | Veredicto |
|---|---|---|
| **Apoyá Homecoming por SINPE Móvil** (no desbloquea nada) | Un número SINPE y preguntarle a un contador cómo declararlo | La mejor para después de la beta: mide si la gente la valora sin romper nada. Solo fuera de la App Store |
| **Acompañamiento humano** (el «coach» del §7), por WhatsApp o llamada, pagado por SINPE | Tiempo, guion, aviso de privacidad; confirmar si la asesoría de deudas está regulada | Lo único que Homecoming podría dar mejor que las apps: humano y tico. Probar con 5 personas antes de ponerle precio. Si la persona manda su respaldo, la frase de privacidad cambia: «Nada sale del teléfono, salvo lo que vos mandés» |
| Versión en la App Store con compra | Envoltorio nativo, US$99 al año, 15 % de comisión, revisión de Apple | Solo si la tienda trae gente que Safari no trae. Rompe «un solo archivo» |
| «Pegar» el mensaje del banco | Nada | **Gratis**: sin eso «Tu plata» queda a medias |
| Sticker o tema por apoyar | — | **No**: los stickers son los logros |
| Dos teléfonos / pareja; categorías de pago | Servidor y cuentas; un desbloqueo | **No**, mientras la promesa sea «sin servidor ni cuentas» |
