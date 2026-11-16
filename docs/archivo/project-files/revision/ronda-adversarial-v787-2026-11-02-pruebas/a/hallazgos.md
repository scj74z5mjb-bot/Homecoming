# Prueba adversaria · motor `simulate` y el PRO prendido/apagado (v7.87, beta-prueba @ 1d030a22)

Carpeta de trabajo: `<trabajo>/k30/a`.
Todos los guiones y registros están ahí. La app que se probó es una copia en `app/` (no se tocó el repo).
Chromium: `/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. Semillas fijas, escritas en cada guion.

## En corto

- **REAL:** ninguno.
- **DUDOSO:** 2.
  1. El motor dice «el plan no termina» en planes que sí terminan (en 95 meses o más).
  2. Una deuda guardada sin `apr` da intereses `NaN` y «no termina» en el motor; `dueMin` la toma como 0 %.
- **DESCARTADO:** 4 (abajo, con el porqué).
- El invariante del PRO aguantó todo lo que le tiré: 0 diferencias en 672 pares (168 estados).

---

## DUDOSO 1 · «El plan no termina» cuando sí termina

**Qué pasa.** `simulate` corta y devuelve `ok:false` si, desde el mes 3, el total que se debe no bajó ese mes
(`if(full&&carry===0&&month>2&&balance>=opening-.005)`). Esa regla supone que si el total sube un mes, sube siempre.
No es cierto. Si la plata de más va a la deuda más cara, el interés total baja mes a mes. Después de unos meses el total empieza a bajar y el plan termina.

**Cuándo pasa.** Hace falta una deuda con la cuota por debajo de su interés. Pasa con «No la sé»: la app supone 36,48 %, y la cuota de un préstamo real queda bajo ese interés. La plata de más tiene que ir a otra deuda más cara (un microcrédito al 51,51 %).

**Pasos (caso realista, `nunca_ejemplo.py`).**
1. Préstamo con «No la sé»: ₡3,000,000 (la app supone 36,48 %), cuota ₡80,000.
2. Microcrédito: ₡800,000 al 51,51 %, cuota ₡40,000.
3. Pago al mes de ₡121,000 a ₡125,000 (mínimos ₡120,000; interés del mes 1 ₡125,540).

**Esperado (aritmética simple, mes a mes, con las mismas reglas del §3).** El plan termina. Con ₡125,000 termina en 108 meses. Con ₡121,000, en 278 meses. El total sube unos meses y después baja.
Lo calculé dos veces: con `sim()` de `mathcheck.py` sin esa sola línea, y con un bucle aparte (`plano()` en `nunca_ejemplo.py`). Los dos dan lo mismo.

**Observado.** `simulate` da `ok:false` en los dos órdenes. Armá tu plan pediría «Con ₡6,000 al mes ya empieza a bajar» (`wz2_need`, la misma búsqueda de `wizNeed`; lo calculé en la página, no con clics). Con un plan guardado en ese estado, ¿Y si…? usa `wi_no_plan` cuando `!plan().ok`: «Con tu pago de ahora el plan no termina». No comprobé con clics si la app deja guardar ese plan.

**Cuánto pasa (`nunca_falso.py`, semilla 99).** 8,000 corridas con una deuda con la cuota bajo el interés. 166 dicen «no termina», pero sí terminan.
Esos planes terminan entre los 95 y los 354 meses (mediana 152). Ninguno termina en 60 meses o menos; 30 terminan en 120 o menos.
`mathcheck.py` hace lo mismo que la app (8,000 de 8,000 iguales), así que su prueba no lo puede ver.

**Por qué es dudoso y no real.** El §3 no define cuándo un plan «no termina». El texto `wz2_need` dice «ya empieza a bajar». Eso sugiere que la regla buscada es «la deuda tiene que bajar», no «termina algún día». Con esa lectura la regla está casi bien. Pero tiene dos detalles:
(a) deja subir el total en los meses 1 y 2 y en el 3 ya no;
(b) `wi_no_plan` dice «no termina», y eso es falso.
Lo tiene que decidir Wilmer: ¿«no termina» o «no empieza a bajar»? Según lo que elija, cambia el texto o la regla. Si cambia la regla, `mathcheck.py` cambia con ella.
Impacto bajo: son planes de 8 años o más, y casi siempre con una tasa supuesta («No la sé»).

**Guiones y registros.** `nunca_falso.py` → `nunca_falso.log`; `nunca_ejemplo.py` → `nunca_ejemplo.log`.
**Spec.** §3 (motor), §5 invariante 3, 6l Q 12.1 (`wz2_need`), `wi_no_plan` (6n.11 e), «No la sé» (6g; 6n.14).

## DUDOSO 2 · Una deuda sin `apr` rompe el motor (sin que se vea)

**Pasos (`motor_sin_apr.py`, `motor_viejo.py`).** Una deuda guardada en el teléfono sin la llave `apr`. Por ejemplo: tarjeta ₡500,000, mínimo ₡25,000, pago ₡60,000.

**Esperado.** Lo mismo en todo el código: o 0 %, o la deuda se arregla o se descarta al arrancar.

**Observado.**
- `dueMin` usa `(d.apr||0)` y la toma como 0 %.
- `simulate` usa `d.apr` crudo: `saldo×undefined/1200 = NaN`. Da `ok:false`, `months:Infinity` e intereses `NaN`.
- Con `apr:null`, el mismo caso da `ok:true` en 9 meses.
- `rank` en avalancha compara `NaN`, y el orden depende de la posición de cada deuda en la lista (`[1,0]` y `[0,1]`).
- La pantalla no muestra `NaN` en Hoy, Deudas ni Tu plata. El arranque no arregla la deuda. `okFile` rechazó el archivo que armé, así que por un archivo no entra.

**Por qué es dudoso.** No encontré un camino normal para que una deuda quede sin `apr`. Todas las formas de crearla la escriben. Lo dejo porque es una sola línea de diferencia entre `dueMin` y `simulate` dentro del mismo motor. Lo mismo pasa con `balance` guardado como texto («500000»): el total se arma como texto, y el plan da «no termina» con ₡3,086 millones de intereses (`motor_viejo.log`). Eso ya es validar lo que entra, y eso lo revisó el otro equipo.

**Guiones y registros.** `motor_sin_apr.py` → `motor_sin_apr.log`; `motor_viejo.py` → `motor_viejo.log`.
**Spec.** §3; 6l U3 (no perder datos / datos rotos al arrancar).

---

## DESCARTADOS

1. **Un pago extra sube los intereses con bola de nieve** (`extra_interes.py` → `extra_interes.log`, y 1 caso en `motor_inv.log`). 22 de 9,941 comparaciones, todas con bola de nieve, ninguna con avalancha.
   Caso mínimo: ₡1,790,000 al 30,11 % (mínimo ₡78,274) y ₡280,000 al 0 % (mínimo ₡0), pago ₡83,274, extra ₡50,000. Sin el extra paga ₡903,613 de intereses; con el extra, ₡903,867 (+₡254) y los mismos 36 meses.
   La deuda al 0 % queda más chica y sigue de primera más tiempo, así que la cara recibe lo de más más tarde.
   **Ya está decidido:** 8e.8 (H7, Wilmer 16 oct «Aprobar»), y ¿Y si…? ya dice «Más intereses» sin signo.
   *Nota para el spec:* el §5 invariante 3 sigue diciendo «Un pago extra nunca aumenta intereses totales». Le falta la excepción de 8e.8, como la tiene el invariante 1.
2. **Dos diferencias de intereses en `motor_azar_s2.log`.** Son ₡3,27 × 10²² contra ₡3,27 × 10²² (diferencia relativa de 3 × 10⁻¹⁵): es el redondeo de los flotantes.
   Es un caso que nunca termina: pago ₡0, mínimo ₡0 y un gasto sorpresa de −₡3. Como `full` queda falso, el bucle corre los 1,200 meses. Las dos implementaciones dicen «no termina». No se puede llegar a eso: el formulario pide mínimo > 0.
3. **Prender el PRO cambia `S.pro` cuando estaba roto.** `pfToggle` → `proS()` reemplaza un `S.pro` que es texto, número, arreglo o `null` por `{on:true,g:[],q:{on:false,a:0}}`. También rehace `g` o `q` cuando no son del tipo correcto. Lo que había ahí la app nunca lo leía (`proList`, `proQuin` y `bgGrp` lo ignoran), así que no se pierde nada que se viera. Los números no cambian (abajo).
4. **Deudas en dólares mezcladas con colones.** No se pueden armar. La app tiene una sola moneda (`S.cur`) y las deudas no llevan moneda propia. Los dólares salieron de la beta (tabla de construcción, «v7.73 · Dólares: Sale de la beta», 14 oct). Probé el modo dólares solo (montos con céntimos): coincide (abajo).

---

## Lo que pasó (con cuentas)

### Área 1 · motor contra `mathcheck.py`
`ref.py` carga `sim()`, `due_min()`, `rank()` y `split()` del mismo `mathcheck.py` (sin correr su `main`).
Generador `motor_gen.py` / `motor_azar.py`, 8 familias:
- `norm`: saldos normales.
- `tiny`: saldos de ₡1 a ₡100, con céntimos.
- `huge`: saldos de ₡10⁹ a ₡999,999,999,999.
- `usd`: céntimos.
- `many`: de 10 a 16 deudas.
- `ties`: misma tasa, mismo saldo o los dos.
- `onb`: con «Faltan de anotar».
- `nocuotas`: solo tarjetas y préstamos.

Tasas: 0, 0,01, 30,11, 36,47, 36,48, 36,49, 51,5, 51,51, 99,99 y 150 %.
Mínimos: 0, bajo el interés, apenas sobre el interés, mayores o iguales que el saldo y normales.
Pólizas: solo en préstamos y nunca mayores que la cuota, como hace `wizRead`.
Pago: exactamente la suma de los mínimos, 1 colón menos, 1 céntimo menos, de más, el doble a ×50, y 0.
Extra de una vez: positivo, negativo (gasto sorpresa), ₡1, y todo el saldo.

- **Semilla 20261102 (`motor_azar.log`):** 2,400 escenarios × 2 órdenes = 4,800 corridas. **0 diferencias.** Hubo 2,328 planes que terminan, 1,792 con el pago bajo los mínimos y 680 que no terminan.
- **Semilla 8675309 (`motor_azar_s2.log`):** 4,000 escenarios, 8,000 corridas. 0 diferencias en `ok`, `short`, meses, `payoff`, `alloc` y `target`. Hay 2 diferencias de intereses por flotantes (descartado 2).
- **Tolerancias.** `ok`, `short`, meses, `payoff` y `target`: exactos. `alloc` (mes 1): ±0,011. Intereses: ±₡0,50. La peor diferencia en un plan que termina fue de ₡0,02.
- **Invariantes del §5 con el motor de la app (`motor_inv.py`, semilla 777, 1,200 escenarios → `motor_inv.log`):**
  - I3a «más presupuesto nunca termina más tarde»: 14,400 comparaciones (+₡1, +₡100, +₡1,000, +₡10,000, +10 % y el doble), **0 fallas**.
  - I3b meses «un extra no alarga»: 14,400, **0 fallas**.
  - I3b intereses: 1 falla (bola de nieve, descartado 1).
  - I4 «quitar una deuda en cero no alarga»: 354, **0 fallas**.
  - I1 «`monthSplit` suma el pago»: 440 (sin cuotas ni pólizas), **0 fallas**.
- **Fechas.** El motor no usa fechas. El día de pago 29/30/31 y febrero los probé del lado de la quincena y del período (área 2, relojes del 28 feb 2027, 29 feb 2028, 15 y 16 feb 2027, 1 mar 2027 y 16 y 31 oct 2026).

### Área 2 · el PRO prendido y apagado (6ad.2 «Invariante»)
`pro_azar.py` usa el generador de `pruebas/v787/_g787.py` (`estado_azar87`) y le agrega 36 formas de estropear `S.pro`:
- `S.pro` falta, `null`, texto, arreglo, número o `{}`;
- `on` como `'true'` o `1`;
- `g` como texto, `null` u objeto;
- gastos rotos: monto negativo, `'5000'`, 1,5, 0, `1e999` (= Infinity), `'NaN'`; fecha imposible o `null`; `k` desconocido; `src` desconocido; sin `id`; `m` numérico; `null`, `'x'`, `5`;
- gastos viejos (`com`, `''`, `rec`);
- `grp` negativo, de texto, con 4 grupos, con un grupo repetido, con `1e999`, con llaves de más, `null` u objeto;
- grupos que suman más que el salario;
- lo básico con decimales;
- `q` como `null` o texto; `q.a` como texto, −5, 0,4, `1e999`, `= salario`, `salario − 0,4` o `'NaN'`; `q.on` como `'true'`;
- llaves de más en `S.pro`.

Además usa días de pago 29, 30 y 31 y fechas de febrero.

Por estado: recargar con el JSON crudo, leer; abrir las 4 pestañas; prender o apagar, leer; otra vez, leer; otra vez, leer; recargar, leer.
En cada lectura: «Lo que te queda», «Por día», Hoy, el total de «Tu mes», la fila `−G`, «Primera», «Segunda», la frase, `leftNow()`, `bgState().G` y `proQuin()`.

- **Pasada 1 (semilla 30, `pro_azar.log`):** 96 estados (72 rotos y 24 válidos), 384 pares. **0 diferencias**, 0 `NaN`/`undefined`/`Infinity`/`null` en pantalla, **0 errores de consola** y 0 cambios en lo guardado al abrir las pestañas. Ojo: en esta pasada, unos estados quedaron sin `S.pro` porque el generador no lo traía. Por eso, por ejemplo, `grp_inf` no se probó aquí; la pasada 2 lo arregla.
- **Pasada 2 (semilla 31, todos rotos y siempre con `S.pro`, `pro_azar2.log`):** 72 estados (cada una de las 36 formas, 2 veces), 288 pares. **0 diferencias**, 0 `NaN` en pantalla, 0 errores de consola y 0 cambios al abrir. En 27 estados, prender reescribió el `S.pro` roto (descartado 3).
- **Abrir y cerrar hojas sin tocar nada (`pro_hojas.py` → `pro_hojas.log`):** 74 estados × 8 hojas (`shMonth`, `shPerDay`, `shQuin`, `shPro`, `shBgSplit`, `shEss`, `shIng` y `shBgList('otros')`) = 592 aperturas. **0 cambios en `S` ni en lo guardado**, 0 `NaN` y 0 errores. Control: `pro_hojas_ver.log` muestra que 6 de las 8 se abren de verdad en un estado normal; `shMonth` y `shPerDay` no se abren en ese estado.
- **Las dos cajitas suman «Lo que te queda»:** en los 29 estados con quincena, `q1' + q2' = leftNow()` exacto, y lo que dice la pantalla es igual al modelo.

## No comprobado
- iPhone y Safari: solo usé Chromium del contenedor.
- Las otras entradas del motor (`int1`, `first`, `firstLess`, `xc`, `pauseMonth`): `mathcheck.py` no las reimplementa. Las cubren `fechaquieta_ref.py` y otras pruebas.
- El PRO con pagos de deudas a medias en la quincena: los estados al azar traen como mucho 2 deudas y nunca pagos.

## Cómo llegué aquí
- **Supuse** que `mathcheck.py` es la referencia. Como es un port del mismo motor, una coincidencia del 100 % no prueba que el motor esté bien. Por eso agregué pruebas que no dependen de él: los invariantes del §5 y un bucle aparte sin la salida temprana.
- **Pesé más** lo que una persona puede llegar a ver: «el plan no termina», y que un número cambie al prender el PRO. Pesé menos los estados imposibles de armar desde la app.
- **Dudas:** si «no termina» en el DUDOSO 1 es un error o una regla buscada (`wz2_need` dice «empieza a bajar»). Y si una deuda sin `apr` puede llegar por algún respaldo viejo.
- **Sesgos posibles:** el generador del DUDOSO 1 está hecho para encontrarlo (cuotas bajo el interés), así que 166 de 8,000 no es una tasa de uso real. En el área 2 usé el generador de las pruebas de la v7.87, que puede compartir sus puntos ciegos.
