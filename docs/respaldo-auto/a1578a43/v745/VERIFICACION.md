# Verificación de v7.45 (6cc7014) contra v7.44 (e67b851)

Carpeta de trabajo: `scratchpad/v745/` (rechazos/, tumbar/, red/, bordes/ y refutar-*/). No se tocó nada en /home/user/Homecoming ni se abrió ningún .xlsx.

Cuatro frentes: rechazos falsos, datos que tumban la app, red mala y lectura del diff. Cada hallazgo lo revisaron 2 escépticos con copias exactas (git archive). **Ningún hallazgo fue refutado.** Los 9 sobreviven (2 de 2 votos). Algunos escépticos bajaron la gravedad; abajo va la gravedad ajustada.

## 1) Veredicto

**La validación cierra a medias.**

Lo bueno:
- No rechaza datos reales. 0 rechazos en 5189 estados de 68 versiones, 693 respaldos bajados con el botón, 1195 objetos de 14 pruebas, 2400 acciones al azar y 278 respaldos reales.
- No empeora el respaldo con red mala. 149 pares de fuzz con la misma semilla dan lo mismo en v7.44 y v7.45 (0 rechazos, 0 syncBusy colgado, 0 errores de consola).
- Las pruebas del repo pasan: syncfix.py, synctest.py y seguridadtest.py con EXIT 0, sin valores false y sin errores de página.

Lo que no cierra:
- **Deja pasar dos datos de ataque que el spec promete frenar** (no son regresiones, ya estaban en v7.44):
  - T2: `d.type` con comillas pasa okShared y ejecuta código en la hoja «Cambiar» de la deuda. Rompe la regla 6.
  - T1: un id como `constructor` en `p.debt` deja Hoy, Deudas y Tu plata en blanco, también al recargar.
- **Agrega tres trabas nuevas** (regresiones, con datos raros):
  - B1: el teléfono valida su propia base; si tiene un dato que v7.44 aceptaba, el respaldo queda en «No se pudo respaldar» para siempre.
  - R2: un pago viejo con fecha «29/09/2026» provoca lo mismo.
  - R1: un valor nuevo en un campo conocido (versión futura) separa los teléfonos.
- En los tres casos otro teléfono que se une con la clave correcta lee «No encontramos datos con esa clave» (B2).

Recomendación: una v7.46 con B1, T1 y T2 primero (son de una línea cada uno). Antes, actualizar el spec 6j y que Wilmer apruebe (regla 1).

## 2) Hallazgos que sobrevivieron

Orden: primero lo que conviene arreglar ya.

### T2. `d.type` llega a la hoja «Cambiar» sin esc() — gravedad media-alta, no es regresión (2 de 2 lo confirman)
- Dónde: app/index.html línea 1794 (shDebt): `<div class="seg" id="dType" data-o="${ty}">`. `debtType(d)` (línea 1217) devuelve `d.type` tal cual. okShared (línea 1911) solo pide `s(d.type)`, o sea cualquier texto.
- Repro: `scratchpad/v745/refutar-saltos-y-tumbas-1-1/r.py`. Se restaura un archivo con `debts[0].type='card"><img src=x onerror="window.__q=1">'` por #restoreFile, se confirma y se abre shDebt. Salida en v7.45: okFile=true, `window.__q=1` (el script corrió). Por sincronización (s.py) igual: `window.__s=1`. v7.44 da lo mismo.
- Quién puede hacerlo: un archivo armado que la persona restaure, o un teléfono conectado (la pareja o alguien con la clave). La interfaz solo escribe 'card' o 'loan'.
- Arreglo (sin probar en copia):
  - En okShared, cambiar `s(d.type)` por `(d.type===undefined||d.type==='card'||d.type==='loan')`. El censo de 60 versiones solo tiene esos dos valores.
  - Segunda capa en shDebt: `data-o="${esc(ty)}"`.

### T1. Id con nombre de Object.prototype en `p.debt` deja 3 pestañas en blanco — gravedad media, no es regresión (2 de 2)
- Dónde: app/index.html línea 1239 `gone={}` y 1240 `(gone[p.debt]=gone[p.debt]||[]).push(p)`. okShared (línea 1910) acepta ids con `I=/^[\w-]{1,40}$/`, y `constructor`, `toString`, `hasOwnProperty` y `__proto__` pasan.
- Repro: `scratchpad/v745/refutar-saltos-y-tumbas-0-1/f.py`. Se restaura bad.json con un pago de este mes y `debt:'constructor'`. okFile lo deja pasar. Después: «TypeError: gone[p.debt].push is not a function»; al recargar, #view mide 0. Con `'nope'` todo abre bien. v7.44 da lo mismo.
- Arreglo, **probado en copia** por un escéptico (`refutar-saltos-y-tumbas-0-0/fix/`):
  - En okShared: `id=x=>typeof x==='string'&&I.test(x)` por `id=x=>typeof x==='string'&&I.test(x)&&!(x in {})`.
  - En el reparto del mes: `gone=Object.create(null)` en vez de `gone={}`.
  - Resultado: `okFile:false` para 'constructor', y 'nope' sigue en true con las 4 pestañas bien.
  - Falta: correr el censo (validar745.py) con este arreglo.

### B1. El teléfono rechaza su propia base y el respaldo se traba para siempre — gravedad media, regresión (2 de 2)
- Dónde: syncNow, `const rv=g.d.ver,R=rv===sy.ver&&base?base:await unseal(...);if(SY!==sy)return;if(!okShared(R))throw 0;`. Si el servidor no cambió, R es la base local y M=L: validarla no protege nada, solo bloquea. La rama que crea la bóveda sube L sin validar y la guarda como base.
- Repro: `cd scratchpad/v745/bordes && timeout 60 python t4.py v745 9460`. Un teléfono con `S.debts[0].name=null` guardado (entra por un «Restaurar» de v7.44, que solo pedía arreglos en debts y payments):
  - activar: `{'msg':'','ver':1}`
  - segunda vuelta: `{'msg':'err','st':'No se pudo respaldar. Se intenta de nuevo solo.'}`
  - tras arreglar el nombre: sigue en 'err'
  - otro teléfono con la clave correcta: «We found no data with that key...»
  - v7.44 (`t4.py v744 9462`): ver 2 y 3, «Respaldado hace un momento», el otro se une.
- Arreglo, **probado en copia** (bordes/fix y los dos escépticos): cambiar `if(SY!==sy)return;if(!okShared(R))throw 0;` (1 sola vez) por `if(SY!==sy)return;if(R!==base&&!okShared(R))throw 0;`.
  - t4.py fix: ver 2 y 3, el otro se une.
  - seguridadtest.py: EXIT 0, 8_proto_no_entra, 9_fecha_no_tumba, 9_bueno_vuelve_a_entrar y 11_monto_infinito en true, errores [].
  - syncfix.py: EXIT 0, sin false, errores [].
- Queda aparte: si merge3 conserva un dato malo de L, se sube igual y los otros teléfonos en v7.45 lo rechazan. Eso no tiene aviso propio.

### R2. Pago viejo con fecha «29/09/2026» traba el respaldo del mismo teléfono — gravedad baja, regresión (2 de 2)
- Dónde: okShared línea 1909, `D=/^(\d{4,6}-\d\d-\d\d)?$/` y `dt=...D.test(x)` para `payments[].date`. De v7.16 a v7.25 (23 versiones, 26 y 27 de setiembre) se guardaba `date:$('pDate').value` sin okDate.
- Repro: `cd scratchpad/v745/rechazos && python3 fechacadena.py 9320`. Cadena v7.24 → v7.44 → v7.45. v7.45: A da 'err' 4 de 4, los pagos no cruzan y C, con la clave correcta, no se une. v7.44: todo bien.
- Límite: solo pasa en un navegador sin `<input type=date>` (Safari de Mac antes de 14.1); en iPhone siempre hay selector. Se simuló con `e.type='text'`. Muy poco probable.
- Arreglo, probado en copia (rechazos/fix2): cambiar `dt=x=>typeof x==='string'&&D.test(x)` por `dt=x=>typeof x==='string'&&(D.test(x)||/^\d{1,4}[\/.-]\d{1,2}[\/.-]\d{1,6}$/.test(x))`.
  - fechacadena.py 9322 fix2: A msg '' 4 de 4, los pagos cruzan y C se une.
  - render_fix2.py sin errores; seguridadtest.py pasa (3_fecha rechazado); synctest.py pasa; censo 5189 estados, 0 rechazos.
  - Con B1 aplicado el teléfono ya no se traba con su propia base, pero los otros teléfonos seguirían rechazando lo que sube. Por eso hace falta también este cambio.

### R1. Valor nuevo en un campo conocido (versión futura) traba el respaldo — gravedad baja (ajustada; el hallazgo decía media), regresión (2 de 2)
- Dónde: okShared línea 1910, listas cerradas `['₡','$','€','£','MX$'].includes(o.cur)` y `o.method==='snowball'||o.method==='avalanche'`; además `n()` para aguinaldo y `D` para fechas. El spec 6j (línea 693) promete «no romper versiones … futuras», pero eso solo se cumple para campos nuevos.
- Repro: `cd scratchpad/v745/rechazos && python3 futuro.py 745 moneda 9312` (casos: moneda, camino, aguinaldo, fecha_hora, pagado_anio). En v7.45, N da 'err' 3 de 3, los pagos no cruzan y M no se une. En v7.44 todo converge.
- Hoy no pasa: ninguna versión produce esos valores. Pasa solo cuando salga una versión que agregue una moneda o un camino y un teléfono siga en v7.45. Se cura sola cuando ese teléfono se actualiza.
- Arreglo para moneda y camino, probado en copia (rechazos/fix): cambiar
  `(o.cur===undefined||['₡','$','€','£','MX$'].includes(o.cur))&&(o.method===undefined||o.method==='snowball'||o.method==='avalanche')`
  por
  ``(o.cur===undefined||typeof o.cur==='string'&&/^[^\s<>&"'`=]{1,5}$/.test(o.cur)&&!(o.cur in {}))&&(o.method===undefined||typeof o.method==='string'&&/^[a-z_]{1,20}$/.test(o.method))``.
  Es seguro porque money() pasa la moneda por esc(), capRate() cae en ₡ y rank() usa bola de nieve si no es avalanche. futuro.py fix converge; seguridadtest.py y synctest.py pasan; censo 0 rechazos.
- Para aguinaldo, fechas con hora y «pagado» como año: poner en el spec una marca de versión del formato antes de cambiar esos valores. Lo decide Wilmer.

### B2. Datos rechazados al unirse se leen como «clave mal» — gravedad baja, regresión de texto (2 de 2)
- Dónde: syncJoin línea 1973, `if(!okShared(R)){syErr(v.length===32?'sy_err_key':'sy_err_code');return;}`. La clave ya descifró bien (unseal pasó).
- Repro: `cd scratchpad/v745/bordes && timeout 110 python t3.py "S.debts[0].name=null" 9452`. B745 con la clave buena: «No encontramos datos con esa clave. Revisala letra por letra.»; B744 se une. Con el código de 10 dice «no existe o ya venció», que también engaña.
- El spec aceptó usar los textos que ya existen, así que es una decisión de texto, no un error de código.
- Arreglo: un texto nuevo en ES y EN (regla 7), por ejemplo `sy_err_data`: «Los datos del otro teléfono no se pudieron leer. Actualizá la app en ese teléfono.». Usarlo aquí y en syncStatus cuando falla okShared. Lo decide Wilmer.

### T3. Números aceptados que se ven mal — gravedad baja, no es regresión (2 de 2)
- okShared solo pide números finitos o null, sin rangos.
- Repro: `scratchpad/v745/refutar-saltos-y-tumbas-2-0/r.py` y `-2-1/r.py` (por restaurar). Ejemplos:
  - y.month=13 o 2.5 → «Mes undefined»
  - essentials=1e308 → «llegás en undefined NaN»
  - apr=1e308 → «1e+308%»
  - due=1e308 → «día 1e+308»
  - fund.balance=-1e308 → «-1.25e+302 de 1 mes»
  - fecha '' → «NaN de , de»
  - id '__proto__' → «[object Object] meses»
- No tumba nada: 0 errores de página.
- Arreglo (sin probar): rangos en okShared (month entero 1–12, due y payday enteros 1–31, montos entre -1e12 y 1e12). El arreglo de T1 ya quita lo de los ids. Decidir si la fecha '' sigue valiendo. Antes de aplicarlo, correrlo contra el censo.

### T4. Planes enormes pero válidos ponen lenta la app — gravedad baja (ajustada; decía media), no es regresión (2 de 2)
- Repro: `scratchpad/v745/refutar-saltos-y-tumbas-3-1/e2e.py`, por el respaldo real. Con 6000 deudas (555 555 bytes, cabe en el tope de 1 MB de `servidor/boveda.mjs:5`), en Chromium de escritorio: Hoy 3,2 s, calendario 4,3 s, Armá tu plan 28–30 s. No se cuelga ni da errores. v7.44 igual.
- Arreglo (sin probar): tope de tamaño en okShared, por ejemplo `debts.length<=200` y `payments.length<=20000`, después de revisarlo contra el censo.

## 3) Lo confirmado que funciona

- **Datos buenos no se rechazan**, con el okShared y el okFile reales sacados de la página:
  - censo: 5189 estados de 68 versiones, 0 rechazos (validar745.py);
  - 10 escenarios nuevos × 21 versiones (flow2.js): 3081 estados, 0 rechazos. Incluyen deshacer, ahorro, gastos del año, $ y MX$, inglés, datos de ejemplo, nombres raros y años bisiestos;
  - respaldos del botón real en las 68 versiones, en es y en en (136), más 557 de los escenarios: todos pasan okFile;
  - gancho en 14 pruebas del repo: 603 objetos, 0 rechazos;
  - syncfuzz, semillas 11–16: 592 objetos, 0 rechazos;
  - mono al azar: 2400 revisiones, 0 rechazos;
  - 278 estados sincronizados y restaurados de verdad, y 1860 estados cargados en v7.45 (red/viejos/cargar.py): 0 malos.
- **Red mala sin regresión:** 149 pares de fuzz (det404, red404j, todo, red y fallas; 2 y 3 teléfonos) dan 0 rechazos, 0 syncBusy colgado y 0 errores de consola. Las fallas que quedan (syn-02, syn-03, logros, ahorro) salen igual en v7.44. Las diferencias de ±1 son ruido de tiempos: repetidas 3 veces, la misma versión da resultados distintos.
- **Versiones mezcladas** en la misma bóveda (v7.37 a v7.45, 9 + 48 corridas): 0 rechazos.
- **Pruebas del repo** en la copia de v7.45: syncfix.py, synctest.py y seguridadtest.py con EXIT 0, sin false y sin errores de página. seguridadtest rechaza 1_cur, 2_id, 3_fecha y 4_method.
- **Orden en syncNow:** la validación va antes de merge3, applyShared y el PUT. Un rechazo cae en el catch de siempre ('err' y reintento a los 30 s) y el finally deja syncBusy bien.
- **okShared no lanza** con nada que salga de JSON.parse; 200 000 niveles de anidación pasan (bordes/t1.py).
- **`__proto__`** se rechaza arriba, en dismissed, en fund y en las listas; merge3 lo salta.
- **num()** da lo mismo que v7.44 en 26 entradas; solo cambia con 309 dígitos o más (Infinity pasa a 0).
- **59 valores raros que pasan okShared** no tumban ninguna pestaña ni hoja en ninguna de las dos versiones (t2.py, t2b.py). La excepción son los ids de Object.prototype en `p.debt` (T1).
- **Campos de texto:** d.name, p.name, y.name, dismissed, y.once, p.extra, aprUnknown, planDone y campos desconocidos no se ejecutan como HTML en ninguna pantalla, en es ni en en. La excepción es d.type (T2).
- **presupuesto.html** solo escribe en `homecoming.v7.presupuesto-borrador`.

## 4) Lo que nadie cubrió

- **iPhone real y Safari:** todo se midió en Chromium de escritorio. La lentitud de T4 en un iPhone viejo no se midió.
- **Servidor en Netlify real** (Netlify Blobs, CSP, redirecciones de verdad): solo se usó servidor/local.mjs.
- **Los arreglos juntos:** B1, R1, R2 y T1 se probaron cada uno por separado. Nadie probó todos aplicados a la vez con el conjunto completo de pruebas. A T1 le falta el censo, y T2, T3 y T4 no se probaron en ninguna copia.
- **B1 con syncfix.py:** lo corrió el hallazgo original, no los escépticos (uno corrió solo seguridadtest).
- **Rotar la clave, «Datos de ejemplo» y restaurar con el respaldo encendido,** con datos rechazados o con red mala: el fuzz no los cubre.
- **Aviso fuera de Ajustes:** en B1, R1 y R2 el error solo se ve dentro de Ajustes. Nadie evaluó si la persona se entera. Eso es decisión de producto.
- **Qué hace la app con un dato malo que ya está adentro** (por ejemplo un name null de v7.44) fuera del respaldo: solo se revisó que no tumbe las pantallas. No hay limpieza al cargar.
- **v740test.py** no se corrió completo: la copia no trae arte/.
