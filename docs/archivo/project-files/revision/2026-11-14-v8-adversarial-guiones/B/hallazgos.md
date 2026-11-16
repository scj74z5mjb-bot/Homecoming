# Atacante B · respaldos y almacenamiento · v8 @ acbce98b · 14 nov 2026

Solo leí y corrí. No toqué nada en /home/user/Homecoming. Chromium de Playwright, 440 × 956, reloj fijo 2026-11-14 10:00 CR, service worker bloqueado, `file://`.

## Veredicto corto

- **B1 · Dos pestañas abiertas: una pisa a la otra sin avisar.** Se pierde una deuda nueva, y «Borrar todo» se deshace solo. Gravedad: **bloquea la beta** por la regla del brief (pierde datos callado). Qué tan probable es en un iPhone lo decide Wil (ver abajo).
- **B2 · Lo guardado en el teléfono no se revisa al abrir.** Si está roto, la app queda en blanco cada vez que se abre, y «Borrar todo» no aparece. Gravedad: **después**. No hallé un camino normal para llegar ahí.
- **B3 · Un respaldo con dos deudas del mismo id.** Tocar la segunda abre la primera, y «Quitar» se lleva las dos. Gravedad: **después** (hace falta un archivo editado a mano).
- **B4 · Fechas imposibles entran y salen tal cual.** Se ve «2026-13-45» o «31 de febrero», y ese pago sale de «pagaste este año». Gravedad: **después**.
- **R1 de la v7.87 está muerto.** Un archivo con una clave de 6 M o de 50 MB ya no se da por restaurado y lo de antes queda intacto.

---

## B1 · Dos pestañas abiertas: la vieja pisa lo que guardó la nueva, sin avisar

**Pasos (persona).** Abrí la app en dos pestañas de Safari. En la pestaña A, Deudas › «+ Agregar una deuda» › «Préstamo de A», ₡300.000 › Guardar. Pasá a la pestaña B, que quedó abierta desde antes, y tocá «Ya pagué» › Confirmar. Recargá: «Préstamo de A» ya no está.
Segundo caso: en A, Ajustes › Tus datos › «Borrar todo» › Borrar. En B, cambiá el tema. Recargá A: **vuelven todos los datos borrados**, con la bienvenida hecha.

**Guion.** `dospestanas.cjs`. Son dos `page` en el mismo contexto, que comparten localStorage. Todos los toques son reales (click y fill). Salida real (`dospestanas.log`, recortada):
```
"trasA":  { "debts": [..., "Préstamo personal", "Préstamo de A"], "payments": 18 }
"BveLaDeudaDeA": false,
"trasB":  { "debts": [... 4 deudas, sin «Préstamo de A»], "payments": 19 }
"Arecargada": { "debts": [4 deudas], "payments": 19 },
"seperdioLaDeudaDeA": true,
"trasBorrarEnA": null,
"trasTemaEnB": { "debts": [4 deudas], "payments": 19, "theme": "dark", "onboarded": true },
"Arecargada2": { "onboarded": true, "debts": 4, "payments": 19 },
"volvieronLosDatosBorrados": true,
"errores": []
```

**Dónde.** `app/index.html:3297`: `save()` escribe el `S` entero de esa pestaña con `localStorage.setItem(KEY, JSON.stringify(S, restOut))`. No compara con lo que hay guardado. No hay ningún `addEventListener('storage', …)` en `app/index.html` ni en `v8/js/*.js` (busqué con grep). Al volver a la pestaña (`visibilitychange`, líneas 5905–5910) solo se revisan el sync, el calendario y el día, no `S`. `Borrar todo` (`app/index.html:5838`) quita la clave, pero la otra pestaña la vuelve a escribir con su `S` viejo en el siguiente `save()`.

**Gravedad.** Por la regla del brief es **bloquea la beta**: pierde datos sin avisar, y «Borrar todo» no borra. Qué tan probable es: en iPhone, la app instalada en la pantalla de inicio guarda aparte de Safari, así que **app instalada + Safari no chocan**. Sí chocan dos pestañas de Safari con el enlace, o la computadora. El spec ya registra un caso de «dos copias abiertas a la vez (dos pestañas)» (línea 856, 2 oct), pero ese era el del total doble, no este. Si Wil ve muy raro el caso de dos pestañas, puede bajarlo a «después».

**Arreglo propuesto.** Escuchar `storage` para `KEY`. Si no hay hoja, confirmación ni Armá tu plan abiertos, hacer `load(); render();`. Si hay algo abierto, cerrarlo antes con el aviso de siempre. Así «Borrar todo» en otra pestaña también lleva esta a la bienvenida. Va con una prueba de dos páginas como esta, que tiene que fallar hoy.

**Confianza:** alta en la falla (la corrí dos veces, mismo resultado). Media en qué tan seguido le pasa a la gente.

---

## B2 · Lo guardado no se revisa al abrir: con un dato roto, la app queda en blanco cada vez que se abre y sin «Borrar todo»

**Pasos.** No hay pasos de persona. Hace falta que lo guardado en el teléfono tenga un `null` dentro de `debts` o de `payments`, que falte `payments`, `fund` o `yearly`, que `debts` sea un objeto, o que `lang` sea uno que no existe. Al abrir, solo se ve «homecoming». Ajustes queda vacío o abre **sin las filas de «Tus datos»**: «Borrar todo» no está. Recargar no cambia nada. La única salida es borrar los datos del sitio en Safari, y eso borra todo.

**Guiones.** `almacen.cjs` (35 formas de dejar roto lo guardado) y `salida.cjs` (busca la salida con toques reales). Salida real:
```
almacen.log → se caen al abrir (pageerror) 17 de 35:
  texto_null, arreglo, numero, verdadero, comillas, parcial_solo_deudas, parcial_sin_fondo, parcial_sin_pagos,
  parcial_sin_yearly, debts_objeto, payments_null, deuda_null, pago_null, lang_xx, wiz_roto_obj, wiz_texto, wiz_sin_debts
salida.log:
deuda_null {"vis":{"texto":"homecoming","botones":["home","settings",...]},"ajustes":{"resetVisible":0,...},
            "errores":["pageerror: Cannot read properties of null (reading 'onb')","pageerror: Cannot read properties of null (reading 'id')"]}
lang_xx    {"vis":{"texto":"homecoming",...},"ajustes":{"resetVisible":0,"texto":""},"errores":["pageerror: Cannot read properties of undefined (reading 'tab_today')",...]}
sin_pagos  {..."ajustes":{"resetVisible":0,...},"errores":["pageerror: Cannot read properties of undefined (reading 'filter')",...]}
null       {"vis":{"texto":"homecoming",...},"ajustes":{"resetVisible":0,"texto":""},"errores":["pageerror: Cannot read properties of null (reading 'pro')",...]}
wiz_roto   {..."logo":"Hola Hoy es sábado 14 de noviembre. TU PRÓXIMO PAGO ₡140,000 ..."}   ← este sí tiene salida: el logo
```
Lo que **sí** está bien: con el JSON roto o la clave vacía, la app abre en la bienvenida y **no escribe encima** al abrir (`cambiadoAlAbrir: false`). Recién escribe cuando la persona termina la bienvenida. Con `salary`, `balance` o `fund` como texto, abre sin errores.

**Dónde.** `app/index.html:3269`: `load()` hace `JSON.parse` y normaliza (`cleanPays`, `normPlan`, `restIn`, `cleanNudge`), pero **no** pasa por `okFile`/`okShared` (líneas 5638 y 5624), que sí usa restaurar. El `try/catch` de `load()` solo atrapa el `JSON.parse`, no lo que se rompe después en `render()`. El borrador `KEY+'.wiz'` entra sin revisar en `app/index.html:5897` (`wiz=JSON.parse(w)`), pero con el logo se sale.

**Gravedad: después.** No encontré un camino normal para llegar ahí. Restaurar, el sync (escondido) y las versiones viejas siempre dejan una forma válida. Probé una actualización en medio de «Armá tu plan» desde la v7.114 (fe399f0f) y desde la v7.87 (1d030a22), y abre bien (`subida.log`). Lo anoto porque, si algún día un error guarda un `null`, la persona queda trabada sin salida. Es el mismo tipo de falla que la v7.45 arregló para los archivos («quedaba tumbada al recargar»), pero en lo guardado.

**Arreglo propuesto (cambio de comportamiento: primero el spec).** En `load()`, pasar lo leído por `okFile`. Si no cumple, guardar el texto tal cual en `KEY+'.roto'`, para no perderlo. Después abrir con `sample()`, como el JSON roto, y avisar con un texto nuevo en ES y EN. Como mínimo, que «Borrar todo» se dibuje aunque falle el resto de Ajustes.

**Confianza:** alta en la falla. Baja en que le pase a alguien en la beta.

---

## B3 · Respaldo con dos deudas del mismo id: la hoja abre la otra y «Quitar» se lleva las dos

**Pasos.** Restaurar un archivo editado donde dos deudas tienen el mismo `id`. Deudas › tocar la segunda: se abre la hoja de la primera. «Quitar» › Quitar: la pregunta nombra una sola, pero desaparecen las dos.

**Guion.** `deshacer.cjs`, parte a, con `f/raros/ids_repetidos.json` (lo hace `casos.cjs`). Salida real:
```
"a_antes": ["d1:Tarjeta","d1:Préstamo Popular","d3:Carro"],
"a_hojaAbreLaQueToque": false, "a_hojaMuestra": "Tarjeta",
"a_pregunta": "¿Quitar Tarjeta de tu plan? No anota ningún pago.",
"a_despues": ["d3:Carro"], "a_alRecargar": 1
```

**Dónde.** `app/index.html:5625` y `5630`: `okShared` revisa la forma de cada id, pero no que no se repitan. `app/index.html:5422`: `debtRemove` filtra por id (`S.debts.filter(x=>x.id!==id)`). `shDebt` (5395) toma la primera deuda con ese id. Los gastos PRO ya se arreglaron así en 6ah D4 (`proUniq`, línea 3872). Las deudas no.

**Gravedad: después.** Solo pasa con un archivo editado a mano: `uid()` no repite en uso normal. Pero cuando pasa se pierde una deuda, y la pregunta no lo dice.

**Arreglo propuesto.** Al restaurar (y en `load()`), hacer lo mismo que `proUniq` con `S.debts`: la segunda recibe un id nuevo. Los pagos que apuntaban al id repetido se quedan con la primera, que es lo que hoy ya cuentan.

**Confianza:** alta.

---

## B4 · Fechas imposibles entran y se ven tal cual; ese pago sale del «pagaste este año»

**Pasos.** Restaurar un archivo con un pago del «2026-13-45», del «99999-99-99», del «0000-00-00» o del «1/2/3». En «Tus pagos» la fila dice la fecha cruda. Con «2026-02-31» dice «31 de febrero». En Progreso, «Tus intereses · pagaste este año» baja de ₡331,949 a ₡233,925, porque ese pago ya no cuenta.

**Guion.** `fechas.cjs`. Salida real (`fechas.log`):
```
== v8_base      ... TUS INTERESES ₡331,949 pagaste este año
== fecha_mes13  pagos: ["Préstamo Popular 2026-13-45 ₡165,000 8 h ›", ...]   TUS INTERESES ₡233,925 pagaste este año
== fecha_barras pagos: [..., "Préstamo Popular 1/2/3 ₡165,000 7 h ›"]
== fecha_31feb_todos pagos: ["Tarjeta 31 de febrero ₡140,000 14 h ›", ...]
errores: []   (en los 8 casos)
```
Igual de callado: un pago con `"total":1e999` entra como ₡0 (`cleanPays`, línea 5619), sin avisar.

**Dónde.** `app/index.html:5625`: `dt` acepta `\d{4,6}-\d\d-\d\d` sin revisar mes ni día, y también `d{1,4}[/.-]d{1,2}[/.-]d{1,6}`. El comentario dice que es a propósito, por versiones viejas.

**Gravedad: después.** Solo pasa con archivos editados. No tumba nada (0 errores), pero muestra una cifra que no es: el interés del año.

**Arreglo propuesto.** En `okShared`, rechazar un mes fuera de 1–12 o un día que no existe en ese mes, si es AAAA-MM-DD. O normalizarlo al guardar, como hace `normPlan` con los días de pago. Antes, revisar qué versiones viejas guardaban fechas con barras.

**Confianza:** alta en lo que se ve. Media en si vale la pena el cambio.

---

## Comportamiento del spec, decide Wil (no son fallas)

1. **Un respaldo bueno con el teléfono lleno dice «Ese archivo no es un respaldo de Homecoming.»** Lo de antes queda intacto. El spec 6ah D6 eligió ese texto («sin texto nuevo»). El riesgo: la persona puede creer que su único respaldo está dañado y borrarlo. Salida en `lleno-real.log`: `restaurar_valido ... "avisos":["Ese archivo no es un respaldo de Homecoming."],"guardoAlgo":false`. Pasa igual con el archivo de 6 M y el de 50 MB: primero sale «¿Restaurar este respaldo?» y después «no es un respaldo».
2. **Restaurar no tiene «Deshacer».** Lo de antes se pierde si no lo descargaste primero. La pregunta lo dice: «Reemplaza los datos que tenés ahora.» `deshacer.cjs`: `b_avisoTieneBoton: false`. Después de restaurar, «Deshacer el último pago» deshace un pago **del archivo**, no algo tuyo. Si se quiere una red, podría ser una copia en `KEY+'.antes'` durante la sesión.
3. **Con el teléfono lleno, un cambio de tema que no alarga el texto («auto» → «dark», 4 letras) sí se guarda.** Es correcto, y lo anoto para que una prueba futura no lo tome como falla.
4. **Un archivo con `onboarded:false` lleva a la bienvenida con los datos del archivo.** La app no hace un archivo así (Ajustes no se alcanza en la bienvenida).

## Lo que probé y pasó

- **Punto 1: 84 archivos por el `<input id=restoreFile>` real (`setInputFiles`) y «Restaurar».** Son 72 raros más 12 reales: v8 `base`, `cards` y `cuotas` hechos con `bkDownload`, y v7.16, v7.60 y v7.87 hechos con su propia app. Entran 54 y se rechazan 30. En cada uno: recarga y las 4 pestañas, o sea 336 pantallas. Hubo **0 errores de consola, 0 XSS ejecutados y 0 elementos inyectados**, y `({}).polluted` quedó `undefined` en los 84 (`restaurar.json`).
  - Los 30 rechazados dicen «Ese archivo no es un respaldo de Homecoming.» y dejan lo de antes **byte por byte** igual. Entre ellos: JSON inválido, 0 bytes, binario, `null`, `[]`, `42`, texto, `debts` o `payments` como objeto, monto «1e9» como texto, `apr:"abc"`, `apr` ausente, negativos, `1e999` en el saldo, `__proto__` arriba, en una deuda o en `dismissed`, ids `constructor` y `__proto__`, `lang` xx o EN, `theme` neon, moneda con HTML, tipo con HTML, `onboarded` como texto, y la clave de 6 M y la de 50 MB (**R1 de la v7.87 arreglado**).
  - Entran y se ven bien: UTF-8 con BOM, **UTF-16 con BOM** (Chromium lo decodifica), versión futura con claves nuevas, `__proto__` dentro de `start`, `nudge`, `pro` o una clave desconocida, `constructor`/`prototype` arriba (sin contaminación), nombre de deuda de 5 M letras (se corta a 40), `apr:null`, 999 % con cuota 0 («no termina»), saldo de 10¹⁵, salario de 1e308, días 45,7 y −3 (se acotan), color 99 (se repara), moneda BTC y método desconocido.
  - XSS campo por campo, en 8 archivos: nombre, deudas, pagos, gastos del año, gastos y grupos PRO, nota del ahorro, clave desconocida y `onbGone`. Se revisaron las 4 pestañas, «Tus pagos» y la hoja de cada deuda (`profundo.log`): 0 se ejecutan.
  - 10 000 deudas: entra en 1,3 s, pero abrir Deudas tarda **8,5 s** y el plan da «no termina». Solo con un archivo editado.
  - **Ida y vuelta:** restaurar el respaldo v8 y volver a descargarlo da **0 campos distintos** (cuotas y cards). En los de la v7.87 y la v7.16 solo cambia lo que migra a propósito: `color`, `earned` y `aguiYear` (`deshacer.log`).
- **Punto 2: 35 formas de localStorage tocado (`almacen.cjs`).** El JSON roto y la clave vacía abren la bienvenida y no escriben encima al abrir. Lo guardado por la v7.16 y la v7.87 abre bien y migra. `.cal`, `.sync` y `.onb` rotos y `.fb` de 100 000 letras no molestan. Los que se caen están en B2.
- **Punto 3: teléfono lleno, de dos formas** (llenando la cuota de verdad hasta 0 caracteres libres, y con `setItem` que tira `QuotaExceededError`). En los dos casos, «Ya pagué», «Agregar una deuda», «Agregué» al ahorro y el tema (con `setItem` que tira) dicen **solo** «No se pudo guardar en este teléfono.»: no salen el aviso de éxito ni un logro. La pantalla mantiene el cambio y, al recargar, vuelve a lo guardado. Es lo que dice 6bq.1, incluido «Se queda» (`lleno-real.log`, `lleno-tira.log`).
- **Punto 4:** ver B1.
- **Punto 5:** «Borrar todo» después de un respaldo raro deja la bienvenida y no guarda nada (`c_alRecargar.guardado: null`). Restaurar no se puede deshacer (ver «Comportamiento del spec», 2).
- **Actualizar en medio de «Armá tu plan»,** con un borrador de la v7.114 o de la v7.87: la v8 retoma el paso 1 sin errores (`subida.log`).

## Lo que no pude probar

- Safari/iOS de verdad: cómo decodifica UTF-16, la cuota real de localStorage en iPhone (y si iOS borra los datos de una app sin abrir por 7 días), y si dos pestañas de Safari comparten localStorage igual que en Chromium. B1 lo medí solo en Chromium.
- El sync entre teléfonos (está escondido en la beta, `SW_RESPALDO=false`). No lo encendí.
- El tope del archivo en un teléfono con poca memoria: el de 50 MB tardó 1,4 s en Chromium de escritorio.
- `bkDownload` cuando falla la descarga en iPhone (6j regla 9, `navigator.share`).

## Cómo correrlo

Carpeta: `/mnt/project-files/revision/2026-11-14-v8-adversarial-guiones/B/`. `NODE_PATH=$(npm root -g)`.
1. `gen.cjs` hace los respaldos reales en `f/`; ya están copiados ahí. Para los viejos necesita `old/<commit>.html`: `git show ccc7fa15:app/index.html > old/ccc7fa15.html` (lo mismo con ce8aa8bc, 1d030a22 y fe399f0f).
2. `casos.cjs` arma los 72 archivos raros en `f/raros/`. No los copié porque pesan 58 MB.
3. Después: `restaurar.cjs` (punto 1), `profundo.cjs` y `fechas.cjs` (lo que entra, más hondo), `almacen.cjs` y `salida.cjs` (punto 2 y B2), `lleno.cjs real` y `lleno.cjs tira` (punto 3), `dospestanas.cjs` (B1), `deshacer.cjs` (B3 y punto 5), `subida.cjs`.
Cada guion abre un solo Chromium y lo cierra al terminar.

## Cómo llegué aquí

- Leí `load`, `save`, `restoreFromFile`, `okFile`, `okShared`, `cleanPays`, `normPlan`, `fixCols`, `ceroFix`, `restIn`/`restOut`, `bkDownload`, «Borrar todo» y el spec 6ah D6 y 6bq.1. Con eso supe qué está decidido y qué no.
- Pesé más «se pierde algo sin avisar» que «se ve raro». Por eso B1 va primero y B4 último.
- Dudas: qué tan probable es B1 en iPhone. Lo de que la app instalada guarda aparte de Safari lo sé de antes, no lo probé acá. Y si B2 merece un texto nuevo.
- Sesgo posible: a un atacante le conviene inflar la gravedad. Por eso B2, B3 y B4 los dejé en «después», aunque tumban o borran, porque necesitan un archivo o un almacenamiento editado a mano.
