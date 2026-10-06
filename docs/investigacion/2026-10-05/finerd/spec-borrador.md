# Borrador para el spec · lo que ya está listo para que Wilmer decida

6 oct 2026. Sale de la investigación finerd (`SINTESIS.md`). **No toca el spec ni el código:** el otro chat lo pasa al spec después de que Wilmer decida. Cada punto trae lo que pide decidir. El atajo de iPhone **no** está aquí. Lo de Tabs sí se usa (§6.7, por las capturas de venta [V cap]), pero no se vio por dentro; el permiso de pegar de Safari sí depende del iPhone y se dice en §2.

Marcas: [V] verificado en código o fuente · [I] propuesta.

---

## 1. Principio: «La app prepara lo aburrido; vos lo confirmás con un toque» (frente A)

**Qué.** Nada que llegue de afuera (pegado, compartido, de un atajo) se guarda sin un toque de la persona. Es la regla que hace posible todo lo demás sin servidor y sin romper 6j («nosotros no la podemos abrir») [I, A §5].

**Decidir.** Sí o no al principio. Si es sí, descarta por ahora el buzón en servidor y la app nativa (A §2–3).

## 2. «Pegar lo del banco» + lista «Por confirmar» (A §5, B §3 ítem 1)

**Qué.** Un botón «Pegar lo del banco» (Hoy y la hoja «Ya pagué»). La app lee el texto del correo, SMS o aviso: monto (después de la palabra «Monto»: 38 de 38 en el conteo del escéptico de A4 sobre correos de BAC de un repositorio ajeno, una sola plantilla, sin script; A4 anota casos `USD .00` / `CRC .00` que esa regla no resuelve), nombre del banco o comercio, fecha si viene. Muestra «Entendí ₡140,000 a Tarjeta BAC el 5 de octubre. ¿Está bien?» con «Sí» y «No es así» (abre «Ya pagué» con lo que entendió). Si no entiende: «No entendí este aviso: escribí el monto», sin anotar nada. El texto pegado **no se guarda**; solo el pago.

**Duplicados.** Guardar con cada pago la referencia del banco (o monto + fecha + comercio) y avisar «Ya anotaste un pago igual hoy».

**Dónde cae.** Pago de deuda → «Ya pagué» (hoja llena con monto y fecha reales). Gasto con tarjeta → **no tiene destino hoy** (Homecoming no anota gastos hasta 6e9 B fase 2–3 o el presupuesto PRO): se dice y no se anota.

**Android (después, misma base).** Lo seguro es el mismo botón «Pegar lo del banco» (copiar el SMS, pegar). `share_target` en el manifiesto para recibir texto compartido vale solo si la app de mensajes ofrece «Compartir»: la ayuda de Google Mensajes solo habla de «Reenviar» y «Copiar» (verificado el 6 oct) [NV]; y hay que arreglar `sw.js` para que la consulta `?` no viaje a Netlify (o usar `#`) [V A3]. Solo Chrome con servicios de Google o Samsung Internet.

**Lo que dice la guía de Atajos (6 oct):** «Abrir direcciones URL» abre Safari [V]; si «Abrir app» lista una web app instalada, no lo dice [NV]; «Copiar al portapapeles» tiene «Solo local» y «Caduca» (el atajo puede acotar el dato) [V]; el disparador «Mensaje» (SMS) puede correr sin preguntar (hay que activarlo en el atajo, y quizá también cada acción) [V guía] y filtra por remitente y contenido [V]: sirve para los SMS de SINPE si el banco los manda. **No comprobado en iPhone:** cómo pide Safari el permiso de pegar (`navigator.clipboard.readText()` con gesto y globito; lo más simple es pegar en un campo con el menú del sistema). **Antes de aprobar:** lo pegado se valida (`okShared`/`okFile`), el comercio se escapa con `esc()` (regla 6), y el campo nuevo de referencia viaja en el respaldo 6j y pasa por la fusión. Y una cosa que no ahorra: hoy «Ya pagué» ya son 2 toques; esto trae el monto real y lo que no es la cuota, no menos toques.

**Decidir.** (a) Sí o no. (b) Si el aviso trae un gasto que no es pago de deuda: ¿se descarta con un aviso o se guarda para cuando haya gastos? (c) Textos nuevos (van a ES y EN): «Pegar lo del banco», «Entendí {amount} a {name} el {date}. ¿Está bien?», «No es así», «No entendí este aviso: escribí el monto», «Ya anotaste un pago igual hoy».

**Pruebas que tienen que poder fallar.** Correos inventados con el formato de A4 §4, con variantes (sin monto, `.00`, otra moneda, otro banco; los correos reales de ese repositorio ajeno no están en este repo y usarlos pide decidir privacidad), un SMS inventado con el formato del Reglamento art. 18, un texto sin monto, un duplicado, un monto mayor que el saldo (ya existe la regla de «Me cayó plata extra»).

## 3. Ocultar montos con un toque (B §3 ítem 4; D4; vanguardia 5 y 6)

**Qué.** Un interruptor en Ajustes y un ícono en Hoy que tapan los montos («₡•••••») y dejan las horas, para enseñar la app, mandar capturas o abrirla en el bus. Lo tienen finerd 1.24 [V], Promerica [V ficha] y Revolut (componente `Hideable` de su sistema de diseño [V código]); las 9 apps de Sudamérica y Tabs traen un ojo [V cap]; que oculte los montos es [I]. CGAP 21 lo pide para gente de pocos ingresos [V vanguardia 6].

**Decidir.** (a) Sí o no. (b) ¿Tapa solo la plata o también las horas? (c) ¿Se guarda entre sesiones? (d) Textos: «Ocultar montos» / «Mostrar montos». Preguntar a la beta antes de construir.

## 4. «Cómo se paga» en cada deuda, con «Copiar» (B §3 ítem 5)

**Qué.** En la hoja de cada deuda, un campo opcional «Cuenta para pagar» (IBAN; el Popular la publica para pagar por SINPE [V folleto]) con un botón «Copiar». Nunca el número de la tarjeta. Cada mes la gente busca a dónde pagar; con esto paga en dos toques desde la app del banco.

**Decidir.** (a) Sí o no. (b) ¿El IBAN viaja en el respaldo cifrado y en el CSV? (c) Textos: «Cuenta para pagar», «Copiar», «Copiado».

## 5. Convenciones para el código nuevo, para no cerrar la puerta a más idiomas (C2 §3)

**Qué.** Sin construir nada y sin cambio visible. Desde el próximo commit:
1. Plural explícito en la clave (`months_one` / `months_other`), nunca una regla nueva en `plural()`.
2. Variables con nombre (`{amount}`, `{date}`, `{name}`); nada de `{0}`.
3. Nada concatenado, ni «₡» + número + « al mes» (ya lo exige la regla 7).
4. Montos solo por `money()`, fechas por `dateWords()`/`fmtDate()`, horas por `hrs()`.
5. Nada de `S.lang==='es'?A:B` en código nuevo: una tabla por idioma con respaldo.
6. No guardar texto traducido en los datos; guardar una marca y traducir al mostrar.
7. (Cambio de comportamiento, **pide aprobación**) `okFile()` hoy rechaza entero un respaldo con un idioma que no sea `es`/`en` [V]; lo sano es ignorar el idioma desconocido y abrir en español.
8. Una prueba de seudoidioma (`⟦Hola⟧`) cuando se arme el tercer idioma.

**Decidir.** (a) Adoptar 1–6 y 8 como reglas de CLAUDE.md. (b) Sí o no al 7 (va al spec 6j y a `seguridadtest.py`).

## 6. Interfaz (frente E): lo que piden las tres direcciones

No hay dirección elegida: eso lo decide Wilmer con las imágenes de `para-wilmer.md`. Pero las tres piden las mismas decisiones, que se pueden tomar aparte [I, E]:
1. Barra de avance por deuda: en la fila, en la hoja de la deuda, o no hasta cuadrar con el estado de cuenta. Mide capital pagado ÷ (capital pagado + saldo) desde que se anotó en la app; el Popular del ejemplo sale «2 %».
2. Tarjetas sin borde, con raya de 1 px, o como hoy.
3. Rótulos «Tu próximo pago» o «TU PRÓXIMO PAGO».
4. Qué baja un toque en Hoy (tarifa por hora, «Horas a casa», aviso de tasa supuesta).
5. «Ya pagué» en albaricoque o en azul.
6. «¿Cómo funciona esta pantalla?» arriba o al final.
7. Las horas más grandes en Hoy (6l D2-A ya lo dice; v7.55 las muestra a 17 px; ninguna maqueta de E lo hace) [V], y decidir la fecha de fin por deuda (6e5 D; Tabs la pone grande).
8. Deshacer justo donde pasó: «Pago anotado. 17 horas a casa. **Deshacer**» por unos segundos (vanguardia 6; el texto «Deshacer» ya existe).
9. Un botón «Cancelar» con palabra en las hojas con formulario, preguntar antes de cerrar una hoja con algo escrito y arrastrar para cerrar solo desde la manija: hoy 23 de las 27 hojas no tienen botón para salir, ninguna pregunta, y arrastrar más de 90 px desde cualquier punto cierra; quien intenta subir el contenido puede perder el monto escrito en «Ya pagué» [I; no comprobado en iPhone] (vanguardia 6 y su escéptico; Apple, guía de hojas).
10. El arte ocupa el espacio que lo urgente no usa: con pago pendiente, número y «Ya pagué» primero y dibujo chico; con todo el mes pagado, el dibujo a todo el ancho (vanguardia 7).
11. Una guía de arte corta en un solo lugar (línea, formas, encuadre 60/40, qué no se repite, noche, quién aprueba), juntando 6c, 6i y los prompts; y el ancla que no cambia: la casa, la puerta del logo, el tarrito (vanguardia 7).

## 7. Lo que NO va al spec por esta investigación

Conectar bancos, IA, Siri, widgets, buzón en servidor, app nativa, premios de diseño pagados, letra propia, tercer idioma, varias monedas (propuesta aparte). Razones en `SINTESIS.md`.
