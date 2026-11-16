# Atacante D · flujos interrumpidos, fechas y sin conexión · v8 @ acbce98b

14 nov 2026. Solo leí el repo. Todo corrió en Chromium headless (Playwright) a 440 × 956, sobre `file:///home/user/Homecoming/app/index.html`.
Lo del service worker corrió contra una COPIA de `app/` servida en `127.0.0.1:8604` (`srv.py`). La copia `v2` solo cambia `CACHE` y agrega una marca `<meta name="d-version">`.
Guiones, registros y JSON: esta carpeta. `sw.cjs` y `goteo.cjs` esperan `copia/v1` (copia de `app/`) y `copia/v2` (igual, con `CACHE='homecoming-v8.0-vista2-D2'` en `sw.js` y la marca en `<head>`) junto a `srv.py`; no las subí (34 MB). Para correrlos: `NODE_PATH=$(npm root -g) node <guion>.cjs`. Todos usan `lib.cjs`.


## Resumen

| id | Hallazgo | Gravedad | Confianza |
|---|---|---|---|
| D1 | Doble clic en «Anotar el pago», «Anotar» (pago extra) o «Agregar/Usar» del ahorro guarda dos veces | después en el teléfono; bloquea si la beta se usa en computadora | alta (que pasa); media (cuánto pasa en iPhone) |
| D2 | Con señal floja que conecta pero baja lento, la app queda en blanco hasta bajar los 13 MB, aunque tenga una copia buena guardada | después (sube si Wil publica seguido durante la beta) | alta |
| D3 | Si el teléfono pasa de claro a oscuro durante la salida de «Entrar» (Tus horas), «Entrar» deja de funcionar | después | alta |
| D4 | Armá tu plan: recargar borra lo escrito en los pasos 1, 2 y 3 (sigue vivo de la v7.87, D4) | después | alta |
| D5 | Doble toque en el botón de abajo de una hoja: el segundo toque cae en «Anotar» de la barra y abre «¿Qué querés anotar?» | después | media |
| D6 | Un pago guardado con el reloj adelantado queda «en el futuro»: el mes de hoy lo vuelve a pedir | después | alta (que pasa); baja (que pase) |
| D7 | Un 200 con HTML incompleto (o una página ajena con 200) se guarda encima de la copia buena | después | media |

Nada de esto pierde datos guardados en el teléfono. D1 es lo único que corrompe datos, y solo se reprodujo con ratón o trackpad.

---

## D1 · Doble clic guarda dos pagos (o dos movimientos del ahorro)

**Pasos (persona).** En una computadora (o iPad con ratón), con datos: Hoy → «Ya pagué» de la Tarjeta → doble clic en «Anotar el pago».
Lo mismo con «Me cayó plata extra → Anotar» y con Progreso → «Agregué» o «Usé» → «Agregar/Usar».

**Qué pasa.** Se guardan dos pagos iguales de ₡140.000 y el saldo baja dos veces. El aviso sale una sola vez, así que la persona no se entera.
Con «Agregué» al ahorro entran dos movimientos. En el pago extra, además, sale un error en la consola (`Transition was skipped`).

**Guion:** `doble.cjs` (20 casos: 5 botones × 4 formas de tocar) y `doble2.cjs` (lo que queda guardado). Salida real:

```
doble2.cjs
dblclick en «Ya pagué»: pagos 5 → 7
  saldos antes ["Tarjeta 620000","Préstamo Popular 6400000","Carro 9200000"]
  saldos después ["Tarjeta 377200","Préstamo Popular 6400000","Carro 9200000"]
  últimos pagos ["d1 2026-11-14 ₡140000","d1 2026-11-14 ₡140000"]
  aviso: Pago anotado. 14 horas a casa.
enter2 en «Ya pagué»: pagos 5 → 6        (Enter dos veces: un solo pago)
espacio2 en «Ya pagué»: pagos 5 → 6

doble.cjs
Ya pagué (pila de Hoy) | dblclick | {"pagos":2,"fl":0}   <<< pagos +2 (esperado +1)
Ya pagué (pila de Hoy) | tap2 | {"pagos":1,"fl":0}
Pago extra | dblclick | {"pagos":2,"fl":0}   <<< pagos +2 (esperado +1); errores: Transition was skipped. New ViewTransition started
Agregué al ahorro | dblclick | {"pagos":0,"fl":2}   <<< fl +2 (esperado +1)
Usé del ahorro | dblclick | {"pagos":0,"fl":2}   <<< fl +2 (esperado +1)
Ya pagué con monto a medias → ¿Pagaste todo? «Sí» | dblclick | {"pagos":1,"fl":0}   (este no se duplica)
casos 20 con falla 8
```

**Con el dedo no se reprodujo.** `ventana.cjs` mide qué queda bajo el dedo después del primer toque: el botón se va en 50–85 ms, porque la hoja empieza a bajar.
`lento.cjs` repite los dos toques con la CPU frenada ×4 y ×6, separados de 80 a 250 ms: 0 dobles de 32. Con `doble.cjs`, toques a 60 y 250 ms: 0 dobles.

```
Ya pagué · botón en 220 874 · qué hay bajo el dedo después del 1.er toque: [[9,"MISMO BOTÓN"],[85,"pTotal"],[111,"yp-n"],[119,"sheetT"],[133,"step"],[303,"SPAN"]]
dobles 0 de 32 errores []
```

**Dónde.** Código v7. `app/index.html:4762` `payCommit` guarda sin revisar si ese mismo toque ya guardó. `app/index.html:4625` `closeSheet` deja el contenido de la hoja 400 ms más (`closeSheet.t`).
Ese contenido incluye el botón y el campo `#pTotal` con su monto. El despachador de `data-action` (`app/index.html:5749`) no mira si la hoja ya se cerró. Lo mismo pasa en `extraConfirm` (`:4793`) y en `fund-save` (`:5874`).

**Gravedad.** Es «después» si la beta es solo iPhone: con el dedo no salió en 54 toques dobles.
Pasa a «bloquea» si alguien la usa en computadora. Corrompe datos en silencio, y quien no sabe de computadoras suele dar doble clic a todo.
«Deshacer» arregla uno, pero la persona no sabe que hay dos.

**Arreglo propuesto.** En el despachador, ignorar las acciones que vienen de `#sheet` cuando la hoja no tiene `.open`: `if(b.closest('#sheet')&&!sheetOpen())return;`, al principio del `switch`.
Otra opción: en `payConfirm`, `extraConfirm` y `fund-save`, poner `disabled` al botón antes de guardar.

**Para tumbarlo lo intenté así:** puse Enter y Espacio dos veces (dan un solo pago) y toques de dedo en una CPU lenta (0 de 32). Lo que queda: ratón, trackpad y teclado con repetición. No probé WebKit ni un iPhone de verdad.

---

## D2 · Señal floja: pantalla en blanco aunque haya copia guardada (R9-02 no se cumple)

**Pasos (persona).** Abrir la app una vez con buena señal (queda guardada). Wil publica una versión nueva, o el teléfono borra su caché HTTP.
La persona abre la app con señal floja: conecta, pero baja lento. Ve la pantalla en blanco hasta que bajan los 13 MB de `index.html`.
Si la conexión se queda colgada sin cortarse, la pantalla sigue en blanco.

**Guion:** `goteo.cjs` (con `srv.py`, modo `goteo`). Manda los encabezados enseguida y el cuerpo a unos 400 KB/s. Salida real:

```
modo normal → la app se puede usar a los 1 s |
modo goteo → la app se puede usar a los 33 s | 3 s: en blanco · 5 s: en blanco · 10 s: en blanco · 20 s: en blanco · 30 s: en blanco
```

Y `sw.cjs`, modo `cortaconexion` (la conexión se cae a la mitad): la recarga no termina en 20 s y la página queda en «homecoming», sin la app. La copia guardada no se dañó, y la siguiente apertura sin servidor abre bien.

```
## 4 modo cortaconexion: recargar con servidor
{"app":false,"v2":true,"titulo":"Homecoming","texto":"homecoming","ctl":true}
{"ms":24518,"ok":"page.reload: Timeout 20000ms exceeded. ..."}
```

**Dónde.** `app/sw.js:15-18`. `red` se resuelve apenas llegan los encabezados, y entonces `Promise.race([red,copia])` ya eligió la red.
El cuerpo de 13 MB sigue bajando dentro de la página. El comentario de la v7.51 (R9-02) promete «con señal mala (conecta pero no baja) la copia guardada sale a los 3 s». Eso solo se cumple si los encabezados tampoco llegan.

**Gravedad.** Después. No pierde datos y se arregla solo cuando termina de bajar. Pero deja la app inutilizable decenas de segundos justo los días que hay versión nueva.
Durante la beta va a haber muchas versiones. Es distinto de la D5 de la v7.87, que era sobre cuándo se activa la versión nueva.

**Arreglo propuesto.** Competir con la respuesta ya bajada: `const lista=red.then(res=>res.ok?res.clone().blob().then(()=>res):res);`.
Después, `Promise.race([lista,copia])`. Si a los 3 s no bajó entera, sale la copia y la red sigue guardando por detrás para la próxima vez.
Bajar el peso (pendiente «Peso» en CLAUDE.md) también lo achica.

**Para tumbarlo lo intenté así:** con el servidor normal abre en 1 s, así que no es el banco de pruebas. Con un 304 (versión sin cambios) no hay cuerpo y no pasa. Por eso solo pega con versión nueva o sin caché HTTP. Solo Chromium; Safari no lo probé.

---

## D3 · «Entrar» deja de funcionar si el tema cambia durante la salida de Tus horas

**Pasos (persona).** Bienvenida con el tema «Automático» (el que viene de fábrica). Llegar a Tus horas, página dos, y tocar «Entrar».
Durante la salida (650 ms), el iPhone pasa de claro a oscuro: pasa solo al atardecer, o desde el Centro de control.
La pantalla vuelve a Tus horas, página dos, con «Entrar» a la vista, y tocar «Entrar» no hace nada, ni a la sexta vez.
Sale con «‹ Atrás» y volviendo, o recargando.

**Guion:** `entrar.cjs` (y `anim.cjs`). Salida real:

```
nada a 0 ms → {"bienvenida":false,...}                          (sin cambio de tema entra bien)
tema a 300 ms → {"bienvenida":true,"seccion":"onb onb-reveal th th-dos","th":{"pag":1,"prog":0,"saliendo":false},"botones":"onb-back:‹ Atrás | th-sig: | onb-finish:Entrar"}
  toque 1 en onb-finish → {"bienvenida":true, ... "th":{"pag":1,...}}
  ...
  toque 6 en onb-finish → {"bienvenida":true, ... "th":{"pag":1,...}}
```

**Dónde.** `v8/js/17-tus-horas.js:138`. A los 650 ms pone `pag = 1` y toca `fin`, que es el botón viejo: el cambio de tema lo sacó de la página con `render(true)` (`app/index.html:5893`), y un clic en un nodo suelto no llega al `document`.
La pantalla nueva ya está pintada en la página dos (`th-dos`), pero el estado dice `pag = 1`. Por eso `:160` (`if (pag === 2 && …)`) ignora cada toque de «Entrar».

**Gravedad.** Después. La ventana es de 650 ms y solo la abre un cambio de tema del sistema: el panel tapa los botones durante la salida. Hay salida («‹ Atrás» o recargar) y no se pierde nada.

**Arreglo propuesto.** En `pasar`, si `fin` ya no está en la página, tocar el botón vivo: `const f=fin.isConnected?fin:document.querySelector('#view section.th [data-action=onb-finish]');`.
O, en `run()`, si `saliendo` y la sección es nueva, terminar la salida en ese momento.

**Para tumbarlo lo intenté así:** con «recargar» a los 300 ms se entra bien al segundo intento. El tema no se puede tocar con el dedo durante la salida (lo tapa `.th-panel`), así que solo queda el cambio del sistema.

---

## D4 · Armá tu plan: recargar borra lo escrito (sigue vivo de la v7.87)

**Pasos (persona).** En Armá tu plan, paso 1, escribir el nombre y el saldo de una deuda sin tocar «Agregar». O escribir el monto del paso 2 o del paso 3 sin tocar «Siguiente».
Si el iPhone recarga la app (pasa al volver de otra app), el paso se mantiene, pero los campos vuelven vacíos o con el valor anterior.

**Guion:** `wiz.cjs` (24 casos: 6 pasos × tema, recarga, atrás y doble clic). Salida real:

```
paso 1 recarga | {"step":1,...} → {"step":1,...}   <<< campo wName: «Tarjeta nueva D» → «»; campo wBal: «333,000» → «»
paso 2 recarga | {"step":2,...} → {"step":2,...}   <<< campo wBudget: «444,000» → «84,500»
paso 3 recarga | {"step":3,...} → {"step":3,...}   <<< campo wFund: «22,000» → «60,000»
casos 24 con algo 3 errores 0
```

**Dónde.** Código v7. `app/index.html:3609` `wizDraft` guarda `wiz`, que no lleva lo escrito en los campos todavía sin confirmar. En la bienvenida sí vuelve lo escrito (`onb.cjs`).

**Gravedad.** Después. La regla del producto («recargar nunca saca de Armá tu plan») se cumple: no pierde nada ya guardado, solo lo que se estaba escribiendo.

**Arreglo propuesto.** El de la v7.87: guardar el borrador de los campos (`wName`, `wBal`, `wBudget`, `wFund`, etc.) en `KEY+'.wiz'` al escribir, y reponerlo al volver, como hace la bienvenida.

---

## D5 · El segundo toque de un doble toque abre «¿Qué querés anotar?»

**Pasos (persona).** En el iPhone, Progreso → «Agregué» → escribir el monto → doble toque rápido en «Agregar», que está abajo de la hoja.
Se guarda una vez (bien), pero el segundo toque cae en «Anotar» de la barra de abajo, que queda justo debajo, y se abre «¿Qué querés anotar?».
En «Ya pagué», el segundo toque abre otra hoja de Hoy («Lo que te llega al mes»).

**Guion:** `ventana.cjs` y `doble.cjs`. Salida real:

```
Agregué al ahorro · botón en 220 906 · qué hay bajo el dedo después del 1.er toque: [[25,"MISMO BOTÓN"],...,[112,"sheet"],[126,"tab lg-anotar"]]
   dedo, 2 toques a 80 ms → guardó 1 vez/veces; hoja abierta después: ¿Qué querés anotar?
   dedo, 2 toques a 120 ms → guardó 1 vez/veces; hoja abierta después: ¿Qué querés anotar?
Ya pagué · ...
   dedo, 2 toques a 120 ms → guardó 1 vez/veces; hoja abierta después: Lo que te llega al mes
```

**Dónde.** `v8/js/11-anotar.js:47-53` pone «Anotar» en la barra, en el mismo lugar donde queda el botón principal de las hojas a 440 × 956. En la 7.114 ahí había una pestaña que no abría nada encima.

**Gravedad.** Después. No guarda nada de más ni pierde nada, pero confunde: «yo ya anoté, ¿por qué me pregunta otra vez?».

**Arreglo propuesto.** Que la barra ignore toques durante unos 350 ms después de cerrar una hoja (por ejemplo, `nav` con `pointer-events:none` mientras dura el cierre).

**Para tumbarlo lo intenté así:** depende del alto de la pantalla. Solo lo medí a 956 px de alto; a otros altos el botón puede no caer sobre «Anotar».

---

## D6 · Pago con el reloj adelantado: queda «en el futuro» y el mes de hoy lo vuelve a pedir

**Pasos (persona).** El teléfono tiene la fecha mal (1 dic) y la persona anota «Ya pagué» de la Tarjeta. Después corrige la fecha (14 nov).
Hoy vuelve a decir «Tarjeta · Toca pagar ₡140.000», aunque el saldo ya bajó. El historial muestra un pago del «1 de diciembre de 2026». Lo mismo pasa al viajar al oeste cruzando la línea de cambio de fecha.

**Guion:** `reloj.cjs`. Salida real:

```
1 dic, pagado: {"hoy":"2026-12-01","filas":["Tarjeta pagado 2026-12-01",...],"saldo":["Tarjeta 498600",...]}
14 nov, recargada: {"hoy":"2026-11-14","filas":["Tarjeta toca ₡140000",...],"saldo":["Tarjeta 498600",...],"ult":["2026-12-01 ₡140000"],"pila":"TU PRÓXIMO PAGO ₡140,000 Tarjeta Toca pagar el 5 de noviembre. Ya pagué"}
today sin cifras raras · debts sin cifras raras · savings sin cifras raras · progress sin cifras raras
```

**Dónde.** Código v7. `app/index.html:4767` `okDate` impide fechas futuras al anotar, pero lo ya guardado no se revisa al cargar (`load`, `:3270`). `monthPayments` solo cuenta los pagos del mes de hoy.

**Gravedad.** Después. Es raro de llegar, no hay NaN ni errores, y el 1 de diciembre se arregla solo, cuando el pago cae en su mes.

**Arreglo propuesto.** Al dibujar, tratar un pago con fecha mayor que hoy como de hoy, solo para mostrar. No cambiar lo guardado.
O no hacer nada y anotarlo como límite conocido. Decide Wil.

---

## D7 · Un 200 con HTML incompleto o ajeno se guarda encima de la copia buena

**Pasos (servidor).** El servidor responde `index.html` con 200 y la mitad del archivo (con su `Content-Length` correcto), o con otra página.
El service worker la guarda encima de la buena, y sin internet la app abre en blanco (o con la otra página).

**Guion:** `sw.cjs` (modos `corta` y `portal`). Salida real:

```
## 4 modo corta: después, sin servidor
{"app":false,"v2":true,"titulo":"Homecoming","texto":"homecoming","ctl":true}
{"homecoming-v8.0-vista2-D2":{"n":65,"index":{"largo":6710439,"v2":true,"cierra":false,...}}}
## 4 modo portal: después, sin servidor
{"app":false,"v2":false,"titulo":"Wi-Fi gratis","texto":"Acepte los terminos para navegar","ctl":true}
{"homecoming-v8.0-vista2-D2":{"n":65,"index":{"largo":83,...,"portal":true,"status":200}}}
```

**Dónde.** `app/sw.js:15`: lo único que revisa es `res.ok` (más `mismaCopia`).

**Gravedad.** Después. En HTTPS un portal de Wi-Fi no puede responder 200 por netlify.app sin un error de certificado, y una conexión cortada no se guarda (`cortaconexion`: la caché quedó intacta).
Solo pega si se publica un `index.html` roto. En ese caso, la caché lo guarda y lo sirve sin internet hasta la próxima versión buena.

**Arreglo propuesto.** Antes de `c.put`, revisar que la copia sea la app: `Content-Type` text/html y un largo mínimo (por ejemplo, más de 1 MB).
O una marca al final del archivo (`<!--hc-fin-->`), revisada sobre el clon. Cuesta leer 13 MB, así que conviene hacerlo en `e.waitUntil`, por detrás.

---

## Lo que probé y pasó

- **Bienvenida** (`onb.cjs`, `onb-es.log`, `onb-idioma.log`): 69 casos. Pasos 0 a 6 más la página dos de Tus horas, con tema, tema tres veces seguidas, recarga, atrás, doble «Siguiente» e idioma ES↔EN.
  0 salidas de la bienvenida y 0 pérdidas de lo escrito al cambiar tema o idioma. Ninguna frase quedó en el otro idioma. 0 errores de consola.
  Recargar en la página dos de Tus horas vuelve a la página uno: no saca de la bienvenida y el spec no lo prohíbe.
- **Armá tu plan** (`wiz.cjs`): 24 casos. Tema y recarga: nunca sale ni cambia de paso. Atrás retrocede un paso; en el paso 0 sale a Hoy. Doble clic en «Siguiente» avanza uno solo. Doble «Listo» guarda una vez. Solo falló D4.
- **Hojas y confirmación** (`hojas.cjs`, `hojas-parte1.log`, `hojas-parte2.log`): 30 casos en 6 pantallas (Ya pagué, Anotar, hoja de una deuda, Lo básico, Agregué, confirmación de «Quitar»), con tema del sistema, tema por código, atrás, atrás dos veces y recarga.
  Atrás cierra sin guardar. Recargar no deja hoja abierta, no abre Armá tu plan ni deja el candado del body. Los datos no cambian. 0 errores.
  Un aviso: la primera parte de esta corrida la cortó el atacante A a las 09:51:31Z (mató procesos por nombre). Volví a correr lo que faltó; nada de ese corte cuenta.
- **Dos hojas a la vez** (dos aperturas en el mismo instante): 4 casos. Sin candado ni fondo pegado.
  Dos filas de Deudas tocadas a la vez dejan una hoja encima de otra (pila 1); atrás las cierra de a una. Va contra la fila 19 («una hoja a la vez»), pero hace falta tocar con dos dedos a la vez. No lo cuento como falla.
- **Anotar, doble toque en cada fila** (6 filas): siempre una sola hoja, pila 0, y atrás la cierra.
- **Carretes** (`anim.cjs`): cambio de tema a 150, 600 y 1200 ms y recarga a 150 y 600 ms, con las horas rodando después de «Ya pagué». La cifra final siempre coincide con el dato y no quedan carretes a medias. 1 solo pago.
- **Medianoche** (`medianoche.cjs`): 24 cruces (31 oct, 30 nov, 20 dic, 31 dic, 28 feb 2028 y 29 feb 2028) con Hoy, Deudas, una hoja abierta y Progreso. Más 6 cruces con la Tarjeta ya pagada ese día (`medianoche-pagado.log`).
  Lo que queda abierto es igual a recargar en el mismo instante: los pasos (el del aguinaldo entra el 1 nov y sale el 21 dic), «pagado» pasa a «toca» al cambiar de mes, y no hay errores.
  La única diferencia es el rótulo del consejo («Un consejo, ya que hay espacio» → «Un consejo»): depende de `justPaid` (`app/index.html:3662`), no de la fecha.
- **Fechas y zonas** (`fechas.cjs`): 42 casos (7 fechas × 3 zonas: Costa Rica, UTC y Kiritimati × 2 ejemplos), con las 4 pestañas.
  0 NaN, undefined, Invalid o Infinity. Todas las fechas del .ics son reales y ninguna es anterior a hoy. Los días 29 a 31 usan `BYMONTHDAY=28,29,30,31;BYSETPOS=-1`.
- **Cambios a mitad de mes** (`cambios.cjs`, el 14 y el 30 nov): subir el saldo o la tasa después de pagar deja la fila «pagado» y no cambia al recargar. Quitar la deuda deja su pago como fila «gone» pagada.
  Agregar una deuda del 15 el día 30 la pide para noviembre, y una del 31 la pide el 30. El .ics empieza el 15 dic y el 30 nov. Sin cifras raras.
- **Service worker** (`sw.cjs`): primera visita (65 archivos en caché). Servidor apagado: abre con los datos.
  Versión nueva (CACHE distinto): se ve en la primera recarga, queda una sola caché y abre sin servidor con los datos (3 deudas y 5 pagos).
  Con 500 y 404 usa la copia buena y no la pisa. `/api/` nunca sale de la caché: con servidor da 1 y 2, sin servidor «Failed to fetch», y hay 0 entradas `/api/` en la caché.

## Lo que no pude probar

- iPhone y WebKit: todo es Chromium. D1 y D5 dependen de cómo Safari reparte los toques dobles; D2, de cómo Safari arma la respuesta de navegación.
- El cambio de idioma con una hoja abierta: en la app, el idioma se cambia en Ajustes, que es una pantalla, así que no hay hoja abierta al cambiarlo. Solo probé el idioma en la bienvenida.
- Cerrar la hoja arrastrando a mitad de guardar: guardar es síncrono, así que no hay un «a mitad» que alcanzar con el dedo. El arrastre con dos dedos (`dos()`) no lo probé.
- El atrás del navegador en la app instalada (sin barra): lo probé con `history.back()`.
- Recordatorios con suscripción (`remindersICS(true)`) y la función del calendario en el servidor.
- Red lenta en la instalación de una versión nueva (ya está en la v7.87, D5).

## Cómo llegué aquí

- Supuse que la beta es sobre todo iPhone instalado. Por eso D1 queda en «después», aunque es lo único que corrompe datos: con el dedo no salió en 54 intentos (con CPU lenta incluida). Si hay quien la use en computadora, D1 bloquea.
- Pesé más lo medido en la pantalla que lo leído en el código. D2 lo vi leyendo el comentario de R9-02, pero cuenta porque `goteo.cjs` dio 33 s en blanco.
- Duda principal: todo en Chromium. El servidor imita Netlify (ETag, `max-age=0, must-revalidate`), pero no es Netlify.
- Sesgo posible: busqué fallas, así que lo raro pero raro de llegar (D3, D6, D7) entró como hallazgo de «después» en vez de nota.
