# Atacante F · guardado local bajo estrés · v8 @ acbce98b · 14 nov 2026

Pedido de Wil: «quiero que se puedan guardar datos siempre de forma local y segura». Área: el guardado en el teléfono cuando se corta, se llena, crece mucho, cambia de versión y pasa por el respaldo. Solo leí y corrí. No toqué el repo (el único cambio fue el `git fetch origin beta-prueba` que pedía el encargo). Todo es Chromium 1243 en Linux: no hay WebKit en esta máquina.

## Veredicto corto

**Nada bloquea la beta por la regla del brief.** La app guarda bien en uso normal: ida y vuelta del respaldo sin pérdidas, v7.115 ↔ v8 sin pérdidas, cuota que no se llena en la práctica y nada guardado a medias. Lo que encontré es una ventana del navegador que la app no cubre, un aviso que confunde y un hueco del spec que deja sin respaldo justo a quien más lo necesita.

| id | Hallazgo | Gravedad | Confianza |
|---|---|---|---|
| F1 | Si el sistema mata el navegador poco después de anotar, lo anotado se pierde, aunque la app ya dijo «Pago anotado». En Chromium la ventana es de 5 s; en WebKit, según su código, de 0,5 s. La app no tiene una segunda copia | después | alta en Chromium, baja sobre cuánto pasa en iPhone |
| F2 | Con el almacenamiento lleno, «Descargar respaldo» sí baja el archivo, pero el único aviso es «No se pudo guardar en este teléfono.» | después | alta |
| Wil-1 | iPhone con Safari y sin instalar: si la persona dice «Ahora no» a «Ponela en tu inicio», la tarjeta «Guardar copia» **no sale nunca** (75 días simulados). Es el «límite conocido» de U3 regla 5, pero choca con la prueba 6 de U3. Y es justo la gente expuesta a la regla de 7 días de Safari | comportamiento del spec, decide Wil (recomiendo decidir antes de la beta) | alta |
| Wil-2 | Quien perdió los datos abre la app en la bienvenida, y ahí no hay «Restaurar». El camino es «Ver con datos de ejemplo» → Ajustes → Tus datos → Restaurar | comportamiento del spec, decide Wil | alta |

Relación con B: B probó cuota llena básica, localStorage roto y dos pestañas (B1). No repito eso. Profundizo en tamaños reales, cortes del proceso y migración. Al final de este archivo hay una nota para B2 (`earned` roto deja Ajustes sin «Tus datos»).

---

## F1 · Un corte duro del navegador en los primeros segundos después de guardar borra lo anotado, y la app no tiene segunda copia

**Pasos (persona).** Tocar «Ya pagué» → «Anotar». Sale «Pago anotado». En menos de 5 s (Chromium/Android) o de 0,5 s (WebKit, según su código) el sistema mata el navegador. Puede pasar por memoria, por un cierre forzado o porque el teléfono se apaga. Al abrir otra vez, el pago no está y el saldo vuelve al de antes. Nadie avisa.

**Qué hace la app.** `save()` escribe con `localStorage.setItem` en el mismo toque (`app/index.html:3297`). No hay guardados diferidos: «Ya pagué» guarda antes de cerrar la hoja (`app/index.html:4763`), Armá tu plan al terminar (`wizFinish`, línea 5059 y siguientes) y lo demás también en el toque. `pagehide` y `visibilitychange` no guardan, y no hace falta: en el control, lo que tiene la app en memoria y lo que quedó en disco son iguales (`memoriaVsDisco: 0` en las 4 acciones). El hueco está en el navegador. `setItem` vuelve enseguida, pero el navegador escribe al disco después:
- Chromium: `kCommitDefaultDelaySecs = base::Seconds(5)` (`components/services/storage/dom_storage/local_storage_impl.cc:48`, rama main, leído hoy).
- WebKit: `constexpr Seconds transactionDuration { 500_ms }` y una transacción SQLite que se confirma 500 ms después (`Source/WebKit/NetworkProcess/storage/SQLiteStorageArea.cpp:46` y `:229-243`, rama main, leído hoy). Lo leí en el código, no lo medí.

**Guion.** `f-corte.cjs` usa un perfil persistente y un servidor http propio. La acción se hace con toques reales y después se corta de tres formas: `page.close({runBeforeUnload:false})` + `context.close()`, `context.close()`, y SIGKILL al PID del navegador que lanzó este mismo proceso (`f-lib.cjs`: el único hijo nuevo de este node, nunca por nombre). Se reabre el perfil y se compara campo por campo contra lo esperado (una corrida de control con cierre normal) y contra lo de antes. Salida real (`corte-a.log`, `corte-b.log`, `f-corte-verificacion.log`):
```
CONTROL pago cambios: 2 [".debts[0].balance: 620000 ≠ 498600",".payments.5: (falta antes) ≠ {...}"] | memoria≠disco: 0
pago pageclose 0ms (acción+espera 509ms) COMPLETO  {"onboarded":true,"deudas":3,"pagos":6}
pago ctxclose 0ms (acción+espera 527ms) COMPLETO  {"onboarded":true,"deudas":3,"pagos":6}
pago kill9 0ms (acción+espera 511ms) PERDIDO (quedó lo de antes) [".debts[0].balance: 498600 ≠ 620000",".payments.5: {...} ≠ (falta después)"]
pago kill9 500ms ... PERDIDO        pago kill9 2000ms ... PERDIDO
pago kill9 4000ms (acción+espera 4535ms) PERDIDO
pago kill9 6000ms (acción+espera 6571ms) COMPLETO
anotar kill9 4000ms (acción+espera 5302ms) PERDIDO     anotar kill9 6000ms (acción+espera 7372ms) COMPLETO
deuda kill9 0/5/50/500ms PERDIDO        plan kill9 0/5/50/500ms PERDIDO (¡4 s de Armá tu plan enteros!)
```
En total: cerrar la página o el contexto, 32 de 32 COMPLETO. SIGKILL hasta los 4,5 s, 22 de 22 PERDIDO. SIGKILL a los 6,5 s o más, 4 de 4 COMPLETO. **0 casos a medias**: o queda todo lo nuevo o todo lo de antes, y el JSON siempre se lee. La app abre bien después de cada corte, con 0 errores de consola.

**El arreglo aguanta el mismo corte.** `f-idb.cjs` escribe lo mismo en localStorage y en IndexedDB, espera a que IndexedDB diga «completo» y mata el navegador a los 0 ms. Salida (`f-idb.log`):
```
sobrevivió el dato nuevo, de 10: localStorage 0 · IndexedDB strict 10 · IndexedDB relaxed 10
```
Escribir en IndexedDB tardó de 10 a 33 ms.

**Dónde.** `app/index.html:3297` (`save`), `:3269` (`load`). Es código de la v7; la capa v8 no guarda nada.

**Gravedad: después.** Pierde datos sin avisar, pero solo con un corte duro del proceso dentro de la ventana. Cerrar la app de forma normal no pierde nada (32 de 32). En iPhone la ventana sería de 0,5 s según el código de WebKit. No sé si deslizar la app hacia arriba en el selector de apps mata el proceso que guarda: no lo pude probar.

**Arreglo propuesto.** Que `save()` escriba además una copia en IndexedDB (`{rev, at, json}`), sin esperarla. Al abrir, si la copia de IndexedDB tiene un `rev` más nuevo que localStorage, se usa esa y se reescribe localStorage. Costo: unas 40–60 líneas, una prueba con SIGKILL como `f-corte.cjs`, y una línea en el spec (U3 o 6bq). Se agrega `rev` al estado: `okShared` acepta claves desconocidas, así que las versiones viejas no se rompen (verificarlo con `f-migra.cjs`). Más barato, pero no cierra la ventana: nada.

**Confianza.** Alta en Chromium (medido, con control y cortes normales que pasan). Baja sobre cuánto pasa en iPhone (sale de leer el código de WebKit; sin medir).

---

## F2 · Con el almacenamiento lleno, «Descargar respaldo» baja el archivo pero solo dice «No se pudo guardar en este teléfono.»

**Pasos.** Con localStorage lleno: Ajustes → Tus datos → «Descargar respaldo». El archivo baja completo (2 557 bytes, igual que con espacio). Pero el aviso «Archivo listo…» se cambia por «No se pudo guardar en este teléfono.». La persona va a creer que el respaldo falló, justo cuando ese archivo es lo único seguro que tiene.

**Guion.** `f-lleno-respaldo.cjs`, con control (`f-lleno-respaldo.log`):
```
con espacio | bajó el archivo: true 2557 bytes | avisos que salieron: ["Archivo listo. Guardalo donde lo encontrés."]
lleno       | bajó el archivo: true 2557 bytes | avisos que salieron: ["No se pudo guardar en este teléfono."]
```

**Dónde.** `app/index.html:4248`, `bkDownload()`: después de bajar llama `save(true)` para guardar `bkAt`. Ese `save` falla y `saveFail()` (`:3294`) tapa el aviso de la descarga durante 1,5 s.

**Gravedad: después.** Llenar la cuota con los datos de Homecoming es casi imposible (ver «Lo que probé», cuota). Pero si pasa, el aviso empuja a la persona a desconfiar de su único respaldo. Es el mismo problema que B anotó para restaurar con el teléfono lleno, del lado de la descarga.

**Arreglo propuesto.** En `bkDownload` usar `save(true,1)`: el que llama da su propio aviso, como ya hace restaurar. Si falla, `bkAt` no queda guardado y la tarjeta de copia vuelve a salir, lo cual es correcto. No hace falta texto nuevo.

**Confianza.** Alta.

---

## Comportamiento del spec, decide Wil

### Wil-1 · iPhone en Safari, sin instalar: la tarjeta de copia no sale nunca si se dice «Ahora no» a la de instalar
**Qué se midió.** `f-tarjetas.cjs` simula a una persona que termina el plan el día 0 y abre la app todos los días durante 75 días (reloj fijo, un día por vuelta). Toca «Ahora no» en cada tarjeta y «Entendido» en el aviso del día 1. Se corre con agente de iPhone/Safari y, como control, de escritorio (`f-tarjetas.log`):
```
iphone-safari | tarjeta de instalar los días 10,40,47,71 | tarjeta de copia los días NUNCA | aviso k36 los días 1,17,48
escritorio    | tarjeta de instalar los días            | tarjeta de copia los días 40,71
```
El día 40 las dos tarjetas están pendientes (`bkDue()` es verdadero desde el día 30). En iPhone gana la de instalar. Siete días después del «Ahora no», el día 47, vuelve a ganar la de instalar, y así sigue. `nudgeCard()` → `instIOS()?'inst':…?'bk'` (`app/index.html:4273`, `:4263`, `:4257`).
**Spec.** U3 regla 5 (`docs/HOMECOMING-v7-SPEC.md:1705`) lo anota como «Límite conocido… se mide en la beta; si pasa, decide Wilmer». Pero la prueba 6 de U3 (línea 1765) dice que «la de copia espera 7 días contados desde el “Ahora no” de la de instalar», o sea que después sale. El código cumple la regla 5, no la prueba 6. El spec se contradice.
**Por qué importa ahora.** Quien usa Homecoming en Safari sin instalar es justo quien queda bajo la regla de WebKit: Safari borra todo lo guardado de un sitio después de 7 días de usar Safari sin tocar ese sitio (ver Investigación). Esa persona nunca recibe el recordatorio de respaldo. Ya pasaron los «7 días de no usarla»: lo pierde todo y no tiene archivo.
**Opciones** (para que Wil elija; no las apliqué): (a) si las dos están pendientes y ya hubo un «Ahora no» de instalar, sale la de copia; (b) en Safari sin instalar, la primera copia a los 7 días del plan y no a los 30; (c) dejarlo como está y medirlo en la beta. Recomiendo (a): una línea en `nudgeCard`, sin texto nuevo.

### Wil-2 · Sin datos, la bienvenida no tiene «Restaurar»
`f-ida.cjs`, después de «Borrar todo», lista lo que se puede tocar en la bienvenida:
`home, theme, onb-lang «English», onb-next «Empezar», onb-demo «Ver con datos de ejemplo»`. No hay Ajustes ni «Restaurar» (`bienvenida: ajustes false restaurar false`, en los 6 casos). Restaurar solo existe en Ajustes → Tus datos (`app/index.html:5588`, que agrupa `v8/js/12-ajustes-grupos.js`). Lo más corto: «Ver con datos de ejemplo» → Ajustes → abrir «Tus datos» → «Restaurar un respaldo» → elegir el archivo → «Restaurar». Son 6 toques, y funciona (el guion entra por ahí y queda 0 diferencia, salvo lo de abajo). Pero es el momento de más susto, el de «perdí todo», y la frase de esa pantalla dice que cargar un ejemplo reemplaza tus datos. B lo anotó de pasada («Ajustes no se alcanza en la bienvenida»). Propuesta: un enlace «¿Tenés un respaldo? Restaurarlo» en el paso 0 de la bienvenida. Lleva texto nuevo (ES/EN), lo aprueba Wil.

### Otros que son del spec (sin acción)
- Después de «Borrar todo» + restaurar, `nudge` (las fechas de las tarjetas) no vuelve: es la regla 3A de U3, «las fechas de las tarjetas son de este teléfono». Con el PRO prendido en el archivo, queda `proTour: 1`: es 6be.4.
- Teléfono lleno: la pantalla mantiene el cambio y al recargar desaparece. Lo eligió Wil en 6bq.1 («Se queda»). El aviso no dice qué hacer. Si algún día se cambia, que diga «Descargá un respaldo» (ver F2).
- La v8 muestra menos montos en Deudas que la v7.115 (₡15 000, ₡25 000, ₡35 000, ₡40 000, ₡60 000 y ₡195 000 «,» pasan a la parada «Tus cuotas»: filas 31 y 32 de 6v8.1). Los datos son los mismos: las funciones de cifras dan 0 diferencias.

---

## Lo que probé y pasó

- **Corte (punto 1).** 4 acciones con toques reales («Ya pagué», «+ Agregar una deuda», Anotar → «Agregué», terminar Armá tu plan) × 3 formas de cortar × 0/5/50/500 ms, más SIGKILL a 1/2/4/6/10 s con pago y Anotar: **58 cortes**. Cerrar de forma normal: 32 de 32 sin pérdida. 0 JSON a medias. 0 errores al reabrir. Sin guardados diferidos en la app (`syncSoon` está apagado en la beta; `calSoon`, a los 3 s, solo sube el calendario al servidor).
- **Cuota (punto 2, `f-cuota.cjs`).** Tope de Chromium: 5 242 880 letras (clave + valor), igual con «a» que con «₡», o sea 10 MiB. Tope de WebKit, según su código: `localStorageQuotaInBytes = 5 * MB` contado con `sizeInBytes()`. El estado tiene «₡», así que en WebKit pesa 2 bytes por letra: unos 2,6 M de letras. Peso real: base 2 847 letras, **89 por pago**, 117 por deuda, 102 por gasto del PRO. Caben unos **29 400 pagos en WebKit** (58 800 en Chromium): a 5 pagos al mes, **490 años**. Unos 25 700 gastos del PRO. Con el almacenamiento lleno a ras, en 4 acciones: sale solo «No se pudo guardar en este teléfono.», lo guardado queda **igual byte por byte** y se sigue leyendo, y al recargar vuelve lo de antes. Al liberar espacio sin recargar, el guardado siguiente lleva todo (`fondo 1 800 000 → 1 808 642`, las dos entradas).
- **Miles de registros (punto 3, `f-masa.cjs`; Chromium de escritorio con 4 CPU compartidas).**

| caso | letras | save() | abrir | pestañas (Hoy/Deudas/Tu plata/Progreso) | Historial | «Ya pagué» hasta guardado |
|---|---|---|---|---|---|---|
| 1 000 pagos | 84 450 | 2 ms | 0,42 s | 0,15 / 0,11 / 0,12 / 0,10 s | 1 005 de 1 005 filas, 0,43 s | 67 ms |
| 10 000 pagos | 831 450 | 16 ms | 0,43 s | ≤0,15 s | 10 005 de 10 005, 1,3 s | 140 ms |
| 200 deudas | 23 663 | 2 ms | 0,57 s | Deudas 0,31 s | — | 67 ms |
| 5 000 gastos PRO | 468 442 | 9 ms | 0,44 s | ≤0,15 s | — | 67 ms |
| todo junto | 1 344 755 | 26 ms | 1,16 s | 0,90 / 0,61 / **1,87** / 1,23 s | 10 005 de 10 005, 1,5 s | 0,65 s |

  Nada se recorta, nada se cuelga y no hay errores. El respaldo de 1,3 MB pasa `okFile` en 17 ms. «Todo junto» no es realista (B vio 8,5 s con 10 000 deudas, que es otro caso).
- **v7.115 → v8 → v7.115 (punto 4, `f-migra.cjs`; mismo origen http y mismo perfil).** Datos de la v7.115: cuotas, nombre, tema oscuro, PRO con 6 gastos y presupuesto, gasto del año, aguinaldo, «Ya pagué» y «Agregué» con toques (11 logros). La v8 abre con `onboarded: true`. Al abrir, lo guardado **no cambia** (0 diferencias), memoria = disco, 0 claves nuevas, 0 que faltan. Las cifras de la app (`hoursFloor`, `monthPayments`, `mins`, `payHours`, `bgState`, el tarrito, los logros) dan **0 diferencias**, y 0 errores. Un «Ya pagué» en la v8 y vuelta a la v7.115: abre, lo guardado no cambia al abrir, están los 24 pagos (incluido el de la v8), un pago más da 25, y 0 errores. Las funciones de guardar, leer, migrar y respaldar son **idénticas** en las dos versiones (md5 de `save`, `load`, `okFile`, `okShared`, `restoreFromFile`, `cleanPro`, `bkDownload`, `cleanPays`, `normPlan`, `ceroFix`, `cleanNudge`, `sample`, `loadDemo`, `downloadFile` y `proOk`).
- **Ida y vuelta del respaldo (punto 5, `f-ida.cjs`).** Con botones de verdad: Ajustes → Tus datos → «Descargar respaldo» (la descarga se captura), «Borrar todo» y su confirmación, y el `<input id=restoreFile>` con su confirmación. Después se recarga y se compara campo por campo. 6 casos: base, cuotas, PRO, «todo» (nombre, oscuro, 48 h, día 30 con `diaOk`, aguinaldo, gasto del año, `bkAt`, `nudge`, avalancha, pago extra, PRO con grupos y quincena) y el mismo en inglés, más **un respaldo hecho por la v7.115 entrando en la v8**. Diferencias: solo `nudge` y `proTour`, las dos del spec. 0 errores. El aviso es «Respaldo restaurado.» o «Backup restored.».
- **persist() (punto 6).** La app lo llama al abrir (`app/index.html:5904`) e ignora la respuesta. Nunca mira `persisted()`.

## Lo que no pude probar
- **Nada en iPhone ni en WebKit.** Lo de 0,5 s y 5 MB sale de leer el código de WebKit, no de medirlo.
- Si deslizar la app hacia arriba mata el proceso que guarda en iOS. Si Android vacía localStorage al pasar Chrome a segundo plano (Chromium tiene `EnableAggressiveCommitDelay`; no lo seguí).
- La regla de 7 días y «Borrar historial y datos» de verdad: hacen falta un iPhone y tiempo.
- El calendario (necesita `/api/cal`), el respaldo entre teléfonos (apagado en la beta) y `navigator.share` en iPhone.

## Nota para B (sobre B2, no es hallazgo mío)
Si lo guardado trae `earned` como objeto en vez de lista (solo se llega editando localStorage, porque `okFile` lo rechaza en un archivo), la app abre, pero **Ajustes queda sin «Tus datos»**: sin Descargar respaldo, Restaurar ni Borrar todo, y con `e.includes is not a function` en la consola. `f-earned.cjs`, con control:
```
earned como lista  {"grupos":4,"respaldo":true,"restaurar":true,"borrar":true} errores: []
earned como objeto {"grupos":0,"respaldo":false,"restaurar":false,"borrar":false} errores: ["e.includes is not a function", ...]
```
Es otra cara de B2 (lo guardado no se revisa al abrir). Lo caro es que se pierde la salida («Descargar respaldo»).

---

## Investigación: cuándo borra iOS los datos de una web o de una app web

| Pregunta | Qué dicen las fuentes | Qué tan seguro |
|---|---|---|
| Regla de 7 días | Safari borra «todo lo que un script puede escribir» (localStorage, IndexedDB, caché del service worker, etc.) **después de 7 días de usar Safari sin interactuar con el sitio** (tocar, hacer clic o escribir; desplazarse no cuenta). [WebKit 2020; página de ITP] | Alta: fuente primaria, aunque de 2020 |
| ¿Aplica a la app en la pantalla de inicio? | La página de ITP dice que el dominio de una app en la pantalla de inicio **queda exento** de esa regla y que ITP «siempre lo salta». El blog de 2020 dice que tiene «su propio contador de días de uso» y que «no esperamos que se borren sus datos». | Media: primaria, pero con años. El spec U3 ya dudaba y nadie lo comprobó en iOS 18 o 26 |
| Espacio en el teléfono | Desde iOS 17, cuota por origen de hasta el 15 % (apps) o el 60 % (navegador) del disco. Con todo el almacenamiento de webs por encima del 20 % o el 80 %, o con presión del sistema, **se borra un origen entero, el que menos se usó**. Se salva un origen con página abierta o en modo **persistente**. [WebKit, ago 2023] | Alta para iOS 17; nada nuevo encontré para 18 o 26 |
| `persist()` / `persisted()` | Existen desde Safari 17. WebKit concede `persist()` «según heurísticas como si el sitio se abrió como app de la pantalla de inicio». No publica la lista. | Media. Un sitio de terceros dice que en iOS siempre da `false`, sin prueba ni versión: no le creo |
| Cuota de localStorage | 5 MB por origen, contados en bytes de la cadena (2 por letra si hay «₡»): `localStorageQuotaInBytes = 5 * MB` en el código de WebKit, rama main, leído hoy | Alta (código fuente) |
| «Borrar historial y datos» | Apple: borra historial, cookies y caché. «Eliminar todos los datos» (Avanzado → Datos de sitios web) borra lo que guardan los sitios. **No dice nada de las apps de la pantalla de inicio.** [Apple Soporte, publicado el 14 sep 2026] | Alta para Safari. Para la app instalada no hay fuente: hay que probarlo |
| Modo privado | No encontré fuente primaria actual. Lo guardado en una pestaña privada se va al cerrarla: eso sí es seguro, porque es lo que hace el modo privado | — |
| **¿Safari y la app instalada comparten localStorage?** (pregunta de la coordinadora, por B1) | WebKit 2020: los datos de la app de la pantalla de inicio «se mantienen aislados de Safari». Un ingeniero de WebKit en el bug 181849 (1 feb 2022): «es a propósito… las apps de la pantalla de inicio se crean como entidades aisladas, sin estado compartido con el navegador». En Mac, Safari 17 **copia una sola vez las cookies** al agregar la app al Dock, «no copia ningún otro almacenamiento local», y después no comparte nada (WebKit, 18 sep 2023). Para iOS no hay fuente primaria sobre una copia al instalar. La prueba de Wil (6 oct, una vez, iOS sin anotar): «los datos de Safari sí pasan a la app instalada» | **No se sabe con fuente primaria para el iOS de hoy.** Lo más probable, juntando todo: **una copia al instalar y después separados**. Ninguna fuente dice que compartan en vivo. Si es así, B1 no pasa entre Safari y la app instalada (no se pisan), pero quedan **dos juegos de datos** que se separan: lo que se anote en Safari después de instalar no aparece en la app, y al revés. Cómo comprobarlo en 2 minutos en el iPhone: con la app ya instalada, anotar un pago en Safari, abrir la app y ver si está; después al revés |

**Qué hace hoy la app:** llama a `persist()` sin mirar la respuesta. Tiene la tarjeta «Ponela en tu inicio» (iPhone) y la de copia cada 30 días (con el hueco de Wil-1). No usa IndexedDB.

**Qué propondría, con costo:**
1. Mirar `navigator.storage.persisted()` y agregarlo a la línea de diagnóstico de «Contanos» (`fbLine`, sin texto visible nuevo para la persona, salvo que Wil quiera). En la beta sabríamos en qué teléfonos queda persistente. Costo: unas 3 líneas. Es lo más barato y responde la duda del spec U3.
2. Wil-1 (a): la copia gana después de un «Ahora no» de instalar. Costo: 1 línea, sin texto nuevo, más su prueba.
3. F1: copia espejo en IndexedDB. Costo: 40–60 líneas, más una prueba con SIGKILL y un cambio en el spec.
4. Wil-2: «Restaurar» desde la bienvenida. Costo: texto nuevo ES/EN, un botón y su prueba.
5. Cifrar o mover a otro almacenamiento: no. No resuelve lo de borrar, y el spec ya acepta datos sin cifrar en el teléfono.

## Fuentes evaluadas
| Fuente | Fecha | Confiabilidad | Para qué |
|---|---|---|---|
| WebKit, «Updates to Storage Policy», webkit.org/blog/14403 | 10 ago 2023 | Alta (primaria) | Cuotas, desalojo, `persist()`, app de inicio con la misma cuota |
| WebKit, «Full Third-Party Cookie Blocking and More», webkit.org/blog/10218 | 24 mar 2020 | Alta pero vieja | Regla de 7 días; contador propio de la app de inicio |
| WebKit, «Tracking Prevention in WebKit», webkit.org/tracking-prevention | sin fecha | Alta (primaria), fecha desconocida | Qué almacenamiento se borra, qué cuenta como interacción, exención de la app de inicio, «aislada de Safari» |
| WebKit, «WebKit Features in Safari 17.0», webkit.org/blog/14445 | 18 sep 2023 | Alta | En Mac copia cookies una vez al Dock, nada más; el modo persistente se recuerda |
| WebKit Bugzilla 181849 (comentario de un ingeniero de WebKit) | 1 feb 2022 | Media-alta (opinión de ingeniero, bug sin cerrar) | Aislamiento «a propósito» entre Safari y la app de inicio |
| Código de WebKit: `SQLiteStorageArea.cpp`, `LocalStorageManager.cpp` (GitHub WebKit/WebKit, rama main) | leído el 14 nov 2026 | Alta para el código; no sé qué versión de iOS lo trae | 500 ms para confirmar; tope de 5 MB |
| Código de Chromium: `local_storage_impl.cc`, `storage_area_impl.cc` (chromium.googlesource.com, main) | leído el 14 nov 2026 | Alta | 5 s para confirmar; tope de 10 MiB (medido: 5 242 880 letras) |
| Apple Soporte 105082, «Delete history, cache and cookies in Safari on iPhone» | publicado el 14 sep 2026 | Alta para Safari; no habla de apps de inicio | Qué borra «Borrar historial y datos» |
| swoff.netlify.app «iOS Safari Limitations»; progressier.com; habr.com; foros de Apple de 2012–2014 | varias | Baja (sin pruebas fechadas, o iOS viejo) | Solo para ver que hay versiones que se contradicen; no me apoyo en ellas |
| Prueba de Wil en su iPhone (spec U3) | 6 oct 2026 | Media (una sola prueba, iOS sin anotar) | Los datos de Safari pasaron a la app instalada |

## Cómo correrlo
Carpeta `/mnt/project-files/revision/2026-11-14-v8-adversarial-guiones/F/`, con `NODE_PATH=$(npm root -g)`. `f-migra.cjs` necesita `v7115.html` en el scratchpad (`git show FETCH_HEAD:app/index.html` después de `git fetch origin beta-prueba`). `f-ida.cjs` usa `ARCH_V7=<respaldo que baja f-migra>`. Cada guion abre un solo Chromium y lo cierra. El servidor http corre dentro del mismo proceso de node y se cierra con él. SIGKILL solo al PID del navegador que lanzó ese proceso.

## Cómo llegué aquí
- Supuse que el riesgo grande no era la app sino el navegador y el sistema. Por eso medí cortes duros y leí el código de los dos motores en vez de citar blogs.
- Pesé más lo medido con control (cortes normales que pasan, escritorio contra iPhone, lista contra objeto) que lo leído.
- Dudas: todo es Chromium. La ventana de 0,5 s en iPhone sale del código, no de una medición, y no sé cuánto pasa en la vida real. Wil-1 lo calculé con el agente de iPhone en Chromium: la lógica solo mira el agente, así que debería dar igual en Safari, pero no lo vi.
- Me equivoqué dos veces al sembrar datos («todo» con `earned` como objeto y un pago sin `ins`). Las dos veces el error era mío. La primera dejó la nota para B2.
- Sesgo posible: el pedido de Wil («siempre seguro») me empuja a ver todo como pérdida. Por eso dejé F1 en «después»: en uso normal no se pierde nada.
