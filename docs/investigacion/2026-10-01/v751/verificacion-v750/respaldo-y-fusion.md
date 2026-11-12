# Verificación adversarial de v7.50 · lente «respaldo y fusión»

Base: rama `claude/dreamy-faraday-wt46rh` en 9666926. La app es igual a cb79a7d (`homecoming-v7.50`); después de cb79a7d nadie tocó `app/`. Comparé contra v7.49 (`557af4a^`).
Solo leí y probé. No hay parche: `respaldo-y-fusion.patch` está vacío (0 bytes).
Todo lo de esta corrida está en `scratchpad/v751/verificacion-v750/rf/`. En la carpeta de arriba había archivos de un intento anterior de esta misma lente (`fusion_adv.py`). No los usé como evidencia: escribí mi propio arnés.

## Lo corto

- **1 regresión confirmada (H1, media).** Desde v7.50, `okShared` rechaza datos viejos que la app misma guardó en versiones anteriores:
  - pagos con `total` o `interest` en `null`, que salen de un monto absurdo en v7.49 o antes;
  - salario 0, que sale de vaciar el campo en Ajustes en v7.23 o antes.

  Con esos datos pasa esto:
  - el teléfono se traba para siempre en «No se pudo respaldar»;
  - la clave de rescate dice «No encontramos datos con esa clave»;
  - el archivo de respaldo dice «Ese archivo no es un respaldo de Homecoming»;
  - deshacer el pago no lo destraba.

  v7.49 aceptaba todo eso. Es poco probable, pero cuando pasa se pierde justo lo que promete el respaldo.
- **5 arreglos incompletos.** Ninguno es regresión: v7.49 hacía lo mismo.
  - **H2 (media):** una deuda llamada «Todas mis deudas» creada antes de v7.50 se sigue borrando.
  - **H3 (baja):** un teléfono con v7.49 borra la de v7.50.
  - **H4 (baja):** el día de pago 15,5 que llega de otro teléfono no se normaliza: Hoy dice 15 y el calendario 16. El plan a3 decía normalizarlo.
  - **H5 (baja):** el paso 5 culpa a «pagos distintos» cuando el pago fue igual al plan.
  - **H6 (baja):** Deshacer una entrada vieja del ahorro deja el sticker.
- **Lo demás aguanta:**
  - un saldo que baja a 0 por dos pagos;
  - `gave` del ahorro, que viaja y se deshace desde el otro teléfono;
  - la moneda cambiada en el otro teléfono;
  - v7.49 y v7.50 juntos en uso normal;
  - el código de 10 entre versiones;
  - el paso 5 con pagos del otro teléfono;
  - 240 operaciones al azar sin un solo «err»;
  - synctest, seguridadtest, campostest y syncfix pasan.

## Hallazgos

### H1 · `okShared` con rangos traba el respaldo cuando hay datos viejos que la propia app guardó. REGRESIÓN. CONFIRMADO. Media

**Dónde:** `app/index.html`:
- 1922: salario y horas `>0`;
- 1924: `typeof p.total==='number'&&p.interest!==null&&p.ins!==null`.

Lo usan tres lugares:
- 1952: `syncNow`, que no revisa la copia común propia pero sí todo lo que trae una versión nueva;
- 1985: `syncJoin`;
- 1469: `restoreFromFile`, vía `okFile`.

Con v7.49 (`n` aceptaba null y cualquier salario finito), todo esto entraba.

**Evidencia 1, el censo** (`rf/censo750.py`, salida en `censo750.out` y `censo750_nuevos.json`):
- Pasé por el `okShared` y el `okFile` reales de v7.49 y de v7.50 los 2549 estados distintos del censo de v7.45: 68 versiones de git, fuzz de red y ganchos de las pruebas.
- v7.49 rechaza 0. v7.50 rechaza 159 (6,2 %).
- Los 159 vienen del escenario «nombres_montos»: un pago de 320 nueves en versiones de hasta v7.44 queda guardado como `{"total":null,"interest":null,...}`. Aparece en 20 versiones (de ccc7fa1 a c7ce38e).
- El PLAN (a3) decía «Antes de subirlo: correr el corpus de 3.994 estados». El verificador de g5 dijo lo mismo. El mensaje del commit 01e5b7b no lo menciona.

**Evidencia 2: dos teléfonos con v7.49 que pasan a v7.50** (`python3 fusion.py c6_`, salida en `out_c6_12.json`):
1. A (v7.49) activa el respaldo y C (v7.49) se une.
2. En A, «Ya pagué» en Carro con 308 nueves. Se guarda `{"total":1e+308,"interest":null,"ins":0,...}`.
3. Dos vueltas en v7.49: sin error, C recibe el pago.
4. Los dos teléfonos se actualizan a v7.50, con el mismo localStorage.
   - **Vi:** la primera vuelta de A da `err`.
   - A anota un pago normal y C un gasto del año. Tres vueltas más: A da `err` ×3.
   - `C_recibe_pago_de_A: false` y `A_recibe_gasto_de_C: false`.
   - Ajustes de A dice «No se pudo respaldar. Se intenta de nuevo solo.». Ajustes de C dice «Respaldado hace un momento.».
5. Un teléfono nuevo v7.50 con la clave de rescate ve «No encontramos datos con esa clave. Revisala letra por letra.». Un v7.49 con la misma clave sí entra (control).
6. `okFile` del estado de A da `false`. El archivo de respaldo de A ya no se puede restaurar.

**Evidencia 3: deshacer no destraba** (`python3 fusion.py c6b`):
- Al pasar a v7.50, A deshace el pago absurdo (es el último).
- C todavía lo tiene y lo vuelve a subir. A sigue en `err` ×3 y `iguales: false`.

**Evidencia 4: salario 0 de v7.23** (`python3 fusion.py c7`, copia `rf/v723` = `2d87b59^`):
1. En v7.23, Ajustes con el salario vacío guarda `salary:0`. Sigue en 0 al abrir v7.49 y v7.50.
2. A activa el respaldo en v7.50 sin error.
3. B (v7.50) con la clave: «No encontramos datos con esa clave…». C (v7.49) sí se une.
4. C pasa a v7.50 y A paga: C da `err` y `C_recibe_pago_de_A: false`.
5. `okFile` da `false`.

**Lo que no se rompe:**
- En uso normal, v7.50 no produce ninguno de esos datos: 240 operaciones al azar y 0 rechazos (c14).
- Ninguna versión produce montos negativos, horas en 0 ni monedas con dígitos: el censo da 0 rechazos por esos campos.
- **Ojo con el revisor de código:** dijo que «ninguna versión guarda total o ins null». El censo y c6 muestran que sí: Infinity se guarda como `null` en JSON.

**Probabilidad:** baja. Hace falta un monto de más de 300 dígitos en v7.49 o antes, o el salario vaciado entre el 26 y el 27 de setiembre (v7.0–v7.23). Pero cuando pasa, se cae lo central del respaldo: la clave de rescate. Y el mensaje le echa la culpa a la clave.

**Arreglo propuesto (sin texto nuevo):**
- **Pagos:** limpiar en vez de rechazar.
  - Una función que pase a 0 `total`, `interest` e `ins` cuando sean `null` o no finitos.
  - Se aplica al cargar (`load`) y a lo que llega antes de `okShared`: `syncNow`, `syncJoin` y `restoreFromFile`.
  - En pantalla no cambia nada: `money(null)` ya muestra ₡0 y `principalOf` ya trata `null` como 0.
- **Salario:** volver a aceptar 0 en `okShared` (`>=0`), como v7.49. Las pantallas ya manejan la hora en 0. Mantener `hours>0`.
- **Lo que sigue igual:** el rechazo de negativos y de monedas con dígitos (g5-A1/A2), porque ninguna versión los produce.
- **Ojo:** esto deshace una parte de lo decidido en PLAN a3. La prueba `campostest.py` a3 afirma que `interes_null` y `salario_0` se rechazan, así que hay que cambiarla. **Lo decide Wilmer (o quien coordina): ¿rechazar todo el plan por un dato viejo dañado, o limpiarlo?**
- **Además:** el texto engañoso al unirse (B2 de v7.45) ahora sale en más casos. Un texto propio sigue esperando decisión.

### H2 · Deuda «Todas mis deudas» creada antes de v7.50 se sigue borrando. NO es regresión (arreglo a1 incompleto). CONFIRMADO. Media

**Dónde:** `isOnbDebt` (1581). Las deudas sin `onb` se siguen reconociendo por el nombre.

**Repro** (`python3 fusion.py c8`, salida en `out_c89.json`):
1. En v7.49: bienvenida y luego Armá tu plan con «Todas mis deudas» (620000) y «Tarjeta». v7.49 guarda las dos sin `onb`.
   - **(b) Por archivo:** el respaldo restaurado en v7.50 da «Respaldo restaurado.» y `isOnbDebt=true` para la deuda propia. Al abrir y terminar Armá tu plan sin cambiar nada, solo queda `["Tarjeta"]`.
   - **(c) El mismo teléfono que pasa de v7.49 a v7.50:** Armá tu plan deja `[["Tarjeta",false]]`. «Todas mis deudas» se borró.
2. **Control (a):** un archivo recién salido de la bienvenida (`onb:true`) se restaura bien y Armá tu plan lo reemplaza, como debe.

**Dato que pesa:** la deuda de la bienvenida lleva `onb:true` desde el primer commit (a5b90f3, 2026-09-26). `git log -S'onb:true'` solo da los commits de ese día. En la historia de git, el respaldo por nombre nunca reconoce una deuda de bienvenida real: solo atrapa deudas de la persona.

**Arreglo (sin cambio visible):** `isOnbDebt=d=>d.onb!=null?!!d.onb:(S.planDone!==true&&(nombre…))`. O quitar el respaldo por nombre.
- **Duda:** no sé si hubo versiones antes de git sin la marca.

### H3 · Teléfono v7.49 junto a uno v7.50: el viejo borra «Todas mis deudas» y quita `onb:false` a todas. NO es regresión. CONFIRMADO. Baja

**Repro** (`python3 fusion.py c5`):
1. A (v7.50) crea en Armá tu plan «Todas mis deudas» (`onb:false`) y «Tarjeta», y activa el respaldo.
2. B (v7.49) se une. Ahí `isOnbDebt` da `true` para esa deuda.
3. B abre y termina Armá tu plan sin cambios. Dos vueltas.
4. **Vi:** A queda con `[["Tarjeta",null]]`. La deuda se borró y la marca se perdió. En c4, después de un Armá tu plan de v7.49, ninguna deuda conserva `onb`.

Se cura cuando el teléfono viejo se actualiza (y H2 lo protegería). Para la beta: pedir que los dos teléfonos de una pareja estén actualizados.

### H4 · Día de pago 15,5 que llega del otro teléfono o de un archivo: Hoy dice 15 y el calendario 16. NO es regresión (parte de a3 que no se hizo). CONFIRMADO. Baja

**Repro** (`python3 fusion.py c10`, salida en `out_c10_13.json`):
1. A (v7.49) guarda «15,5» en Ajustes y llega a B (v7.50) con `payday:15.5`.
2. En B, `paydays().next` da el día 15 (2026-10-15). `remindersICS()` da `DTSTART:20261016` y `BYMONTHDAY=16`.

v7.50 solo redondea al guardar en Ajustes (ded370a). El PLAN a3 decía: «payday, due y month se normalizan (redondear y acotar), no se rechazan». No está en 01e5b7b. Pasa lo mismo con un `payday` 15,5 que ya estaba guardado en el propio teléfono.

**Arreglo:** `paydays()` (1347) con `Math.round`, igual que el .ics. Es una línea.
- **Ojo:** para quien ya tiene 15,5, Hoy pasa de 15 a 16. Es la misma decisión de a14, pero cambia un número visible.

### H5 · Paso 5: «porque ya anotaste pagos distintos a tu plan» con un pago igual al plan. NO es regresión (a11 incompleto). CONFIRMADO. Baja

**Repro** (`python3 fusion.py c9`, parte 4, salida en `out_c9.json`):
1. P: bienvenida y Armá tu plan con Tarjeta A (300000) y Tarjeta B (200000), más 5.000.000 de lo de más. Se sincroniza.
2. Q se une y abre el paso 5: «Este mes pagás ₡512,500:» (bien, es el arreglo a11).
3. P anota en Tarjeta A ₡307,500, exactamente lo que su Hoy dice que toca. Q vuelve a dibujar.
4. **Vi:** «Este mes pagás ₡512,500, porque ya anotaste pagos distintos a tu plan:». El total no cambió. La diferencia contra el pago del mes viene de lo de más, que paga todo (b2-7, que espera decisión).

**Arreglo (sin texto nuevo):** usar `wz5_month_diff` solo si lo pagado este mes cambia el total frente al plan sin pagos. Es decir, comparar `mpSum` con la suma de `monthSplit` sobre los saldos de inicio de mes de `wiz.debts`.

### H6 · Deshacer una entrada vieja del ahorro (sin `gave`) deja el sticker. NO es regresión (a12 incompleto). CONFIRMADO. Baja

**Repro** (`python3 fusion.py c13`):
1. En v7.49 se agregan 2.400.000 al ahorro y se gana `fund3`. La entrada queda sin `gave`.
2. El mismo teléfono pasa a v7.50 y la deshace.
3. **Vi:** saldo 1.800.000, `fund3` sigue en `earned` y `fund3_cumple:false`.
4. **Control:** todo en v7.50, el sticker sí se va.

`undo-pay` (2025) tiene un respaldo para pagos sin `gave` (`was.has(id)`). `fund-undo` (2083) no lo tiene.

**Arreglo (sin cambio visible):** el mismo respaldo que en los pagos. Antes de deshacer, `was=new Set(ACH.filter(a=>a.done()).map(a=>a.id))`; después, `dio=x.gave?x.gave.includes(id):was.has(id)`.

### Conocido y sin cambio: syn-03

Con montos iguales, el saldo baja una sola vez. En mi primera corrida de c1 (`out_c123.json`), A y B pagaron 400000 cada uno en d1 (620000). El saldo fusionado quedó en 220000, con los dos pagos en el historial.

Es syn-03 de `respaldo-revision-SINTESIS.md` (#7): el atajo `SJ(l)===SJ(r)` en `merge3`. v7.50 no lo tocó.

## Lo que probé y salió bien

- **Saldo que baja a 0 por dos pagos** (c1, 400000 + 300000 sobre 620000, en `out_c14567.json`):
  - el saldo fusionado da 0;
  - `okShared` da true en los dos teléfonos;
  - 6 vueltas sin «err» y los dos teléfonos iguales;
  - Deshacer en B y dos vueltas más: también bien.
- **`gave` del ahorro** (c2):
  - A mete 2.400.000 y queda `gave:["fund3"]`; B saca 100.000 a la vez y queda `gave:[]`;
  - el `gave` llega a B y `fund3` también entra en `earned` de B;
  - B deshace su salida y después la entrada de A: `fund3` sale en B y en A;
  - el ahorro queda en 1.800.000 en los dos, sin «err».
- **Moneda** (c3):
  - A cambia a $ mientras B paga: queda $ en los dos;
  - A pone € y B MX$ a la vez: queda MX$ en los dos;
  - las 5 monedas pasan la regla nueva.
- **v7.49 y v7.50 juntos** (c4). Probé pagos, extra, ahorro (entrada y salida), deshacer los dos, deudas nuevas, Ajustes y Armá tu plan en los dos:
  - 5 rondas sin «err» y los dos iguales;
  - cada versión acepta lo de la otra.
- **Código de 10 entre versiones** (c11): de v7.49 a v7.50 (pegado con raya larga) y de v7.50 a v7.49. Se unen con el mismo plan.
- **Paso 5 con pagos del otro teléfono** (c9, c12):
  - pago igual al plan: «Este mes pagás ₡520,000:»;
  - pago mayor: «₡655,000, porque ya anotaste pagos distintos a tu plan:», que es correcto;
  - deuda nueva pagada en el otro teléfono: sale como fila «Moto · pagado el 1» y queda al terminar, con saldos bien;
  - solo «Me cayó plata extra» del otro: no dice «ya anotaste».
- **Archivo de v7.49 recién salido de la bienvenida** (c8a): se restaura y Armá tu plan lo reemplaza.
- **Fuzz** (c14, `out_c14.json`):
  - 4 semillas con v7.50+v7.50 y 4 con v7.49+v7.50, 30 operaciones cada una (240 en total);
  - operaciones: pagar, extra, deshacer, ahorro (meter, sacar, deshacer), lo básico, día de pago 15,5, deudas (agregar y quitar), moneda, Armá tu plan y gastos del año;
  - vueltas de respaldo al azar;
  - resultado: 0 «err», `okShared` true después de cada vuelta, iguales al final, 0 errores de consola.
- **Ids de stickers:** los 26 de ACH pasan la regla de id de `okShared`.
- **Pruebas del repo:** en una copia con puertos al azar (`rf/repo`, con enlaces a app/ y servidor/ del worktree), synctest, seguridadtest, campostest y syncfix dieron exit 0, sin `false` y sin errores.

## Archivos

Todos en `scratchpad/v751/verificacion-v750/`.

Scripts:
- `rf/censo750.py`
- `rf/fusion.py` (casos c1–c14; `python3 fusion.py c6_ c6b c7` corre solo esos)
- `rf/ach_ids.py`

Copias de la app:
- `rf/v749/app/index.html` (`557af4a^`)
- `rf/v750/app/index.html` (HEAD)
- `rf/v723/app/index.html` (`2d87b59^`)

Salidas:
- `rf/censo750.out`
- `rf/censo750_nuevos.json`
- `rf/out_c123.json`
- `rf/out_c14567.json`
- `rf/out_c89.json`
- `rf/out_c9.json`
- `rf/out_c6_12.json`
- `rf/out_c10_13.json`
- `rf/out_c14.json`
- `rf/repo/*.out`

Parche: `respaldo-y-fusion.patch` (vacío).

Para repetir:
```
cd /tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/v751/verificacion-v750/rf
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
python3 censo750.py
python3 fusion.py c6_ c6b c7 c8 c5 c10 c9 c13      # hallazgos
python3 fusion.py c1 c2 c3 c4 c11 c12 c14          # lo que aguanta
```
Cada corrida levanta `servidor/local.mjs` en un puerto al azar entre 20000 y 59999 y lo apaga al terminar. No quedó ningún servidor prendido.

## Skills

- **Usé `code-review`**, bifurcado y en nivel medio, sobre 01e5b7b, que es el commit de `okShared`.
  - Encontró por su cuenta el salario 0, que es la parte de H1 con v7.23. Lo confirmé corriéndolo (c7).
  - Se equivocó en una cosa: dijo que ningún pago guarda `null`. Pesé más el censo y c6, que corren el código de verdad.
  - Lo que dejé fuera: no lo corrí sobre los otros 13 commits, porque quedan fuera de esta lente, ni con `--comment` o `--fix`, porque la tarea es sin parche.
- **No aplicaban:**
  - artifact-design, dataviz y artifact-diagramming: no hay página ni gráfico; el informe es un .md en una ruta fija para quien coordina.
  - docs y docx: el formato y la ruta venían dados.
  - Los demás son para otras tareas.

## Cómo llegué aquí

- **Qué supuse:**
  - Que «legítimo» incluye lo que la app guardó sola en versiones viejas, aunque haya salido de un error de dedo. Para la persona es su plan, y v7.49 lo respaldaba bien.
  - Que un teléfono pasa de versión con el mismo localStorage. Lo simulé abriendo la otra copia de la app en el mismo contexto de Chromium (`file://`), y los datos se mantuvieron.
- **Qué pesé más:**
  - El censo con el `okShared` real de las dos versiones, porque mide sin opinión.
  - Las corridas de punta a punta con el servidor local, por encima de leer el código.
  - Por eso marqué CONFIRMADO solo lo que corrí: H1 a H6 y syn-03.
- **Mi worktree:** estaba en un commit viejo (f4146a1, sin `servidor/`). Lo moví a la rama pedida (9666926) antes de empezar. El parche vacío aplica sobre esa rama.
- **Dudas:**
  - Cuántas personas tienen de verdad datos como los de H1. Puede ser nadie.
  - Si hubo versiones antes de git con la deuda de bienvenida sin `onb` (H2).
  - Si a Wilmer le parece aceptable que Hoy cambie de 15 a 16 en H4.
  - No probé en iPhone ni en Netlify real: solo Chromium y `servidor/local.mjs`.
- **Sesgos posibles:**
  - Como verificador busco romper. Pude inflar H1 por el impacto, aunque es raro; por eso le puse media y no alta.
  - El fuzz usa los mismos atajos de las pruebas (`FZ.*`), no toques de dedo. Un camino que solo se abre con la interfaz real pudo quedar fuera.
