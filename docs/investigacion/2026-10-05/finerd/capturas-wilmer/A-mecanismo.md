# Capturas de Wilmer · A. Qué prueba la imagen de Apple Pay

*Corregido el 6 oct con el veredicto del escéptico (`esceptico.md`): 9 correcciones aplicadas, 0 no aplicadas (ver su informe).*

5 oct 2026. Solo investigación: no toca la app. Marcas: [V] visto en la imagen o leído en fuente primaria · [I] inferencia mía · [NV] no verificado · [R] solo resumen del buscador (heredado de A2).

**No comprobado en iPhone.** Miré tus cuatro capturas de la ficha de finerd en la App Store (5:49–5:50 p. m.). Son marketing de finerd con datos inventados, no la pantalla de alguien configurándolo.

![Imagen 4: «Track every Apple Pay tap»](../imagenes/finerd-tienda-4-applepay.jpg)
*Imagen 4 de la ficha de finerd en la App Store: «Track every Apple Pay tap» · captura que mandó Wilmer*

---

## 0. En corto

1. La imagen 4 confirma con un dibujo oficial lo que ya decían las notas: **finerd usa la app Atajos para anotar pagos con Apple Pay**. [I fuerte el ícono de la imagen + V notas 1.23.0 y 1.24.0] No es nuevo: ya era [V]. Gana una segunda fuente, y «shortcut» deja de ser ambiguo.
2. Lo que entra, según el dibujo: **banco o tarjeta, comercio y monto**. Ni fecha, ni últimos 4 dígitos, ni categoría. [V imagen] Calza con lo que A2 decía del disparador «Transacción» [R]. Sigue sin documento de Apple.
3. **La categoría y el logo los pone finerd**, no Wallet. [I fuerte: en el dibujo solo la fila de abajo trae logo y categoría] Su página de datos dice que ese emparejamiento y categorizado corre siempre, a veces con OpenAI. [V data-and-ai] O sea: el pago sale del teléfono. [I fuerte]
4. **El banco del dibujo es australiano (CommBank)**, y Australia no está entre las regiones que finerd conecta. [V descripción de la App Store; I fuerte que no lo conecta] Es el caso de la 1.22.0: «track banks we don't support yet through Apple Wallet». Una tarjeta tica entraría igual **si el banco le manda comercio y monto a Wallet**. Eso sigue [NV].
5. **No prueba** cómo se configura, qué disparador usa, qué permisos pide, si corre callado, si va por correo o directo, ni nada de iOS 27.
6. **Para Homecoming no cambia nada.** Un matiz (§5): un toque de Apple Pay es un gasto, y hoy Homecoming no anota gastos (spec 6e9 B, fase 1). El camino (c) de A2 no tendría dónde caer hasta la fase 3. El problema de una PWA es la entrega del dato (A2 §4), y el dibujo es de una app nativa.

¿Me mandás las capturas de §7? Con tu propio teléfono se cierra casi todo lo [NV].

---

## 1. La imagen 4, pieza por pieza

| Pieza | Qué se ve | Qué significa |
|---|---|---|
| **Título** | «Track every / Apple Pay tap», blanco sobre negro. [V] | Promete que **cada** toque con Apple Pay queda anotado. [V texto] |
| **Tarjeta de arriba** | Rectángulo oscuro de esquinas redondas. Tres líneas: «CommBank» y «Coles» en negrita, «$118.36» en letra normal. A la izquierda, el rombo amarillo de CommBank en un cuadro blanco redondeado, con un ícono chiquito de Wallet (bolsillo gris con tarjetas azul, amarilla, verde y roja) en la esquina de abajo. Debajo asoma el borde de otra tarjeta igual. No se ve hora ni nombre de app. [V] Si ahí iría la hora y la tapa el ícono de Atajos: [I]. | **Está dibujada como un aviso de iOS**: título y subtítulo en negrita, texto normal, imagen grande con la app chiquita en la esquina, avisos apilados. **No como una tarjeta de Wallet**, que tiene forma de tarjeta de crédito con su arte. [I fuerte] Se lee: «Wallet avisa de un pago con la tarjeta CommBank en Coles por $118.36». [I] Si un aviso real de Wallet se ve así (logo del banco grande, Wallet chiquito): [NV]. |
| **Ícono arriba a la derecha** | Cuadro morado con dos capas redondeadas, rosada y lila, montado sobre la esquina de la tarjeta. [V] | Es la forma del ícono de **Atajos**. [I fuerte] Dice: «Atajos agarra este pago». No alcanza para saber la versión de iOS. [I] |
| **Flecha** | Curva a mano, de la tarjeta de arriba a la fila de abajo. [V] | El dato pasa de Wallet y Atajos a finerd. [I] No hay correo ni nube en el medio. [V] Calza con «directo» (1.24.0), pero un dibujo puede saltarse pasos. [I] |
| **Fila de abajo** | Círculo rojo con «coles», el nombre «Coles», «$118.36» a la derecha, y debajo una canasta y «Groceries» en anaranjado. [V] | Es una fila de movimientos de finerd: misma forma que la lista de la imagen 2 (logo redondo, nombre, categoría con ícono, monto a la derecha). [I fuerte] El monto es el mismo; se agregan logo y categoría. [V] No dice «vino de Apple Pay». [V] Su fondo es gris casi negro (#121212), no el verde de la imagen 2 (#132421): está redibujada. [V medido] |
| **Mano, teléfono y datáfono** | Una mano acerca un iPhone a un datáfono blanco con el símbolo sin contacto. En la pantalla, una tarjeta azul que dice VISA y un texto borroso que parece «Hold Near Reader». El datáfono no muestra monto. [V; el texto, I] | Foto de producto genérica. No se lee el banco ni el número; no es el mismo pago de arriba. [I] |
| **Barra de estado** | 5:49, 4G, 42 %, botón ✕ y bordes de las capturas vecinas. [V] | Es tu teléfono, en el visor de capturas de la App Store. [I fuerte] No muestra tu versión de iOS. [V] |

La imagen 4 **no dice «finerd»** en ningún lado. [V] Que sea de finerd sale de que la tomaste en su ficha y de que comparte fondo, letra y visor con la 2 y la 3, que sí lo dicen. [I fuerte]

Las otras tres no muestran el mecanismo [V]:
- La 2 lista «CATEGORISATION», «ADD BY VOICE», «ORDERS FROM EMAIL», «LEARNS FROM EDITS» y «RECEIPT SCANNER». Apple Pay no está ahí. Debajo, movimientos del «Saturday, 26 September».
- La 3 dice «The most automated money tracker», sin mostrar cómo.
- La 1 es un presupuesto de «July 2026».

El 26 set 2026 cae sábado (también en 2015 y 2020) y es el día de la 1.24.0. Las capturas parecen hechas a fines de setiembre de 2026. [V calendario; I débil lo demás] No prueba que la imagen 4 sea de iOS 27.

---

## 2. Qué afirma finerd y qué NO prueba

**Afirma** [V]: cada pago con Apple Pay se vuelve un movimiento en finerd, con Atajos de por medio, con comercio, monto, logo y categoría, sin escribir nada.

**No prueba:**
- **La automatización configurada.** No se ve Atajos por dentro: ni el disparador («Transacción» o «Notificación»), ni las acciones, ni el atajo listo de la 1.23.0.
- **Los permisos.** Ni «Ejecutar de inmediato», ni alertas de «¿Permitir que…?», ni el de notificaciones.
- **Si corre callado.** No se ve si iOS muestra un aviso de que corrió la automatización o pide confirmar.
- **iOS 26 o iOS 27.** Nada en el dibujo lo dice.
- **Por dónde viaja el dato:** correo, acción de la app o servidor. Que sale del teléfono lo dice data-and-ai, no la imagen.
- **Que sea de Pro.** La imagen no lo dice; la nota 1.21.0 sí.
- **Que funcione siempre.** «Every» choca con el foro 765516: vencimientos esperando el dato y disparos con pagos rechazados. [V foro, en A2 §2] El dibujo muestra solo el caso feliz.
- **Cuánto tarda**, ni qué pasa con devoluciones, propinas, otra moneda o el Apple Watch.
- **Bancos ticos y colones.** El ejemplo es de Australia y en dólares.

---

## 3. Cruce con las notas de versión [V App Store, leído en el HTML]

| Versión | Fecha | Nota (cita corta) | Qué agrega la imagen |
|---|---|---|---|
| 1.14.0 | 28 jul 2026 | «pay with Apple Pay and log every payment in finerd automatically» | La misma promesa, ahora con el ícono de Atajos. |
| 1.21.0 | 8 set 2026 | «Pro adds … Apple Pay tracking» | Nada: la imagen no dice Pro. **Ojo:** el escéptico de A2 lo pone en la 1.22.0; en el HTML es la 1.21.0. |
| 1.22.0 | 12 set 2026 | «track banks we don't support yet through Apple Wallet» | El ejemplo es justo un banco que finerd no conecta. [I fuerte] |
| 1.23.0 | 17 set 2026 | «Install a ready-made shortcut»; «works with bank notifications too» | Confirma que «shortcut» es la app Atajos. El dibujo es de Apple Pay, no de avisos del banco. |
| 1.24.0 | 26 set 2026 | «sent directly to finerd instead of going through email» (en iOS 27) | La flecha va directo, sin correo. No alcanza para probarlo. |

Leí el HTML, no el `.txt`: el `.txt` corre las notas un lugar (escéptico de A1).

---

## 4. Qué cambia en A2

**Sube:**

| Afirmación | Antes | Ahora |
|---|---|---|
| Interviene la **app** Atajos (no solo «un shortcut») | [V] notas, palabra ambigua | [V] notas + [I fuerte] ícono en la imagen oficial |
| Atajos se usa para Apple Pay | [V] nota 1.24.0 | [V] dos fuentes primarias |
| Lo que llega: tarjeta, comercio y monto (§2) | [R] Cassinelli | [R] + [V] de lo que dibuja finerd. No es [V] del disparador: la guía de Apple sigue sin abrir. |
| Una tarjeta de un banco que finerd no conecta entra por Wallet (A1, 1.22.0) | [V] nota | [V] nota + ejemplo con CommBank [I fuerte] |

**Nueva:** finerd le pone categoría y logo al pago de Apple Pay. [I fuerte; el dibujo lo sugiere] data-and-ai dice que el emparejamiento de comercios y el categorizado son automáticos, «Always on», y mandan a OpenAI la descripción, el monto, la fecha, la moneda y el código de comercio («on some transactions»). [V página; I que este pago pase por ahí]

**No cambia:**
- §0.1, qué disparador: «Transacción» en iOS 26 sigue [I fuerte] (la 1.14.0 es de antes de iOS 27); «Notificación» en iOS 27 sigue [R].
- §0.1: correo hasta la 1.24.0, Pro, iOS 26.0 mínimo.
- §0.2: texto crudo de avisos y SMS a OpenAI.
- §1: tu versión de iOS sigue [NV].
- §2: «Ejecutar de inmediato» [R]; fallas del foro [V]; qué pagos ve [I fuerte]; si los bancos ticos mandan el detalle [NV].
- §3: todo lo de «Notificación» y «Mensaje».
- §4 a §7: todo. La imagen es de una app nativa; no dice nada de cómo entregarle el dato a una PWA.
- §4(g): cómo entrega finerd desde la 1.24.0 sigue [I].

---

## 5. Qué datos trae la tarjeta y qué implica para Costa Rica

**Trae** [V]: banco o nombre de la tarjeta («CommBank»), comercio («Coles») y monto con símbolo («$118.36»).
**No trae** [V]: fecha, hora, últimos 4 dígitos, moneda en letras, categoría ni ciudad.

En Costa Rica:
- **Apple Pay existe** con BAC, BCR, Promerica y Scotiabank/DAVIbank (nov 2021), BN (nov 2023), Davivienda, Coopenae, Coopecaja, BCT y Multimoney (antes de dic 2024) y Popular (jun 2025; débito solo Visa). [V A4 y escéptico de A2]
- **El dibujo depende de que el banco le mande comercio y monto a Wallet.** CommBank lo hace en el dibujo. Los ticos: [NV]. Si no lo mandan, el atajo se vence sin monto (foro 765516). Es el paso 1 de A2 §7.
- **Colones:** el dibujo usa «$». Cómo escribe Wallet un monto en colones («₡» o «CRC») y si finerd lo lee bien: [NV].
- **Ve poco:** solo Apple Pay en ese iPhone. SINPE Móvil (muy usado; A4 da «cerca del 80 %», pero dice que la base es dudosa y que no se use en pantalla), transferencias, tarjeta física y efectivo, no. El iPhone es cerca del 31 % del tráfico web en el país [R A4].
- **Para Homecoming [I]:** un pago con Apple Pay es un gasto, como el súper, no el pago de una deuda. Las cuotas casi siempre se pagan por transferencia, SINPE o débito automático, que este camino no ve. Serviría para «Anotar un gasto» (spec, fase 3), no para «Ya pagué».

---

## 6. Preguntas nuevas

1. En iOS 27, ¿el atajo listo de finerd usa «Transacción» o el disparador «Notificación» sobre el aviso de Wallet? El dibujo parece un aviso.
2. ¿Un aviso real de Wallet con tarjeta tica trae comercio y monto como el dibujo?
3. ¿El logo y la categoría se ponen en el teléfono o en el servidor de finerd? data-and-ai apunta al servidor.
4. ¿Llega la fecha y hora del pago, o la pone el atajo cuando corre?
5. Con Apple Pay y avisos del banco encendidos a la vez, ¿una misma compra queda anotada dos veces?
6. ¿Cuánto pasa entre el toque y la fila en finerd? ¿Se ve algún aviso de Atajos?
7. ¿«Every» aguanta los vencimientos del foro? ¿finerd avisa cuando uno falla?

---

## 7. Para pedirle a Wilmer

Vos ya tenés finerd instalada (encargo, §5 A). Solo capturas: no hace falta pagar ni activar nada. Si ya lo configuraste, mejor. Los nombres de los menús son de memoria [I]; si en tu iPhone dicen otra cosa, mandá lo que veas.

| # | Captura | Dónde | Qué [NV] cierra |
|---|---|---|---|
| 1 | Versión de iOS | Ajustes → General → Información | Si tenés «Notificación» (iOS 27) y si finerd te va por correo o directo. A2 §1. |
| 2 | La pantalla de Apple Pay en finerd | finerd → More → Apple Wallet | Qué pide, si dice Pro, si ofrece el atajo listo y cuántos pasos son. |
| 3 | La lista de automatizaciones | Atajos → Automatización | Si hay una de finerd y qué disparador dice («Transacción», «Wallet» o «Notificación»). Pregunta 1. |
| 4 | Esa automatización abierta | Tocarla | Qué tarjetas y comercios elige, si dice «Ejecutar de inmediato» y si avisa al correr. Si corre callado. |
| 5 | Las acciones del atajo | Atajos → el atajo de finerd → editar | Si usa «Enviar correo», una acción con el ícono de finerd (acción de la app) u «Obtener contenido de URL» (servidor). A2 §4(g). |
| 6 | Privacidad del atajo | En el atajo → Detalles o ⓘ → Privacidad, si aparece | A qué apps o direcciones le diste permiso (por ejemplo, un servidor de finerd). |
| 7 | Alertas al configurarlo | Si sale «¿Permitir que…?», captura | Qué permisos pide iOS. |
| 8 | Wallet después de pagar con Apple Pay | Wallet → tu tarjeta → el último pago | Si tu banco manda comercio y monto, y cómo escribe los colones. Pregunta 2; A2 §7 paso 1. |
| 9 | El aviso en la pantalla bloqueada justo después de pagar | Al pagar | Si un aviso real se parece al dibujo. Pregunta 1. |
| 10 | Grabación de un pago (solo si ya lo tenés configurado) | Del toque hasta que aparece en finerd | Si corre callado, cuánto tarda y si anota bien en colones. Preguntas 4 y 6. |

---

## Fuentes evaluadas

1. **Tus cuatro capturas de la ficha de finerd en la App Store** (5 oct 2026, 5:49–5:50 p. m.). Primaria de lo que finerd muestra; sesgo de vendedor y datos inventados. Miré la 4 entera y en recortes ampliados (tarjeta, logo, fila, teléfono, datáfono, barra de estado); las otras tres, enteras. Copias chicas en `../imagenes/finerd-tienda-{1..4}-*.jpg`.
2. **App Store de finerd, notas de versión** (copia local `appstore.html`, bajada hoy por otro agente). Primaria; texto de finerd. Leí el HTML para ubicar cada nota en su versión.
3. **finerd.ai/data-and-ai** (copia local). Primaria sobre qué manda a OpenAI; le conviene verse transparente.
4. **A1, A2, A4 y escépticos de A1 y A2** (repo, hoy). Internas; heredo sus marcas.
5. **Spec de Homecoming**, fase 3 «Anotar un gasto». Primaria interna.
6. **Calendario** (Python) para el día de la semana del 26 set.

No usé fuentes externas nuevas ni red.

## Lo que no sé

- Si un aviso real de Wallet se ve como el dibujo. [NV]
- Qué disparador usa el atajo listo de finerd en iOS 26 y en 27. [NV]
- Si corre callado y qué permisos pide. [NV]
- Si los bancos ticos mandan comercio y monto a Wallet, y cómo escriben los colones. [NV]
- Tu versión de iOS. [NV]
- Si el texto del teléfono dice «Hold Near Reader»: está borroso. [I]
- Que la imagen 4 sea de finerd lo saco del contexto; la imagen no lo dice. [I fuerte]
- Este informe no pasó por `revisor-entrega` (regla 12); queda para el cierre del workflow. No comprobado en iPhone.

## Cómo llegué aquí

- **Supuestos:** que tus capturas son de la ficha de finerd (lo dice el encargo; la 2 y la 3 lo muestran). Que la fila de abajo es de finerd porque calza con la imagen 2. Que el ícono morado es Atajos y el chiquito es Wallet, por la forma; ningún texto lo dice. Que la 1.14.0 corrió en iOS 26 porque iOS 27 salió después [R].
- **Qué pesé más:** separar lo que se ve de lo que el dibujo sugiere. Un dibujo de marketing no es una captura: simplifica y no muestra fallas.
- **Dudas:** si la tarjeta de arriba es un aviso o solo «el dato del pago» dibujado bonito. La dejé como «dibujada como aviso» [I fuerte], no como prueba de que usen el disparador de avisos. El encargo sugería que «finerd usa Atajos para Apple Pay» subía a [V] con esta imagen: ya era [V] por las notas. Lo que gana es una segunda fuente y que «shortcut» ya no es ambiguo.
- **Sesgos posibles:** ganas de que la imagen cierre preguntas, porque sería útil. Lo compensé con la lista de lo que no prueba. Lo que sé de iOS llega a junio de 2026: no sé cómo se ve un aviso de Wallet en iOS 27.
- **Skills:** ninguno aplicaba. Es un archivo de texto para el repo, no una página, un documento compartido ni un gráfico. No usé `artifact-design`, `dataviz` ni `docs`.
