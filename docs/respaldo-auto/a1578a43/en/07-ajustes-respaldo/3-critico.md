# 07-ajustes-respaldo · Crítico (v7.49, 2026-09-30)

Scripts y capturas en `crit/` (c1–c4.py, c2.json, c3.json, *.png). Chromium 1194, app en inglés.
- c3.py y c4.py: reloj fijo en 2026-09-30 10:00 (America/Costa_Rica), con `nueva()` de `common.py`.
- c2.py: reloj real, porque usa la bóveda (`servidor/local.mjs` con node en un puerto al azar entre 20000 y 29999, apagado al terminar). Ningún resultado depende de la fecha.

No toqué el repo.

## Lo que el tester no miró
1. **Cambiar la moneda con una deuda en «I don't know» (tasa).** Nadie cruzó Currency con la tasa por defecto.
2. **Empezar «Remove the other phones» y no terminarlo.** El tester solo probó el camino completo.
3. **Clave y código a 320 px de noche.** t2 fue solo a 390.
4. **CSV sin ningún pago.**
5. **Datos de ejemplo con la moneda en $.**
6. **Atrás del navegador en medio de encender el respaldo.**

## Hallazgos nuevos

### 07-ajustes-respaldo-C1 · media · CONFIRMADO — Cambiar la moneda deja la tasa «legal maximum» de la otra moneda
- **Dónde:** Settings → Currency (`case 'currency'`, index.html:2031). La tasa se fija una sola vez al crear la deuda (`apr:unk?capRate()`, :1598), con `RATE_CAP` y `capRate()` en :1573–1574. La hoja de la deuda la muestra con `dv_apr_guess` (:1565).
- **Repro (c2.py caso A, c4.py):**
  1. Deuda con «I don't know» en ₡ (36.48).
  2. Settings → «$».
  3. Abrir la deuda.
- **Se ve:**
  - «$620,000» y «36.48% (the legal maximum)». Estado: `["$", 36.48, capRate()=30.11]`.
  - Al revés, de $ a ₡: «30.11% (the legal maximum)» con `capRate()=36.48`.
- **Por qué importa:**
  - El spec 6j:600 dice 36,48 % en colones y 30,11 % en dólares. Agrega: «Es el peor caso, así el plan no queda corto».
  - De $ a ₡, el plan usa una tasa **menor** que el tope. El plan queda corto, justo lo que la regla quiere evitar.
  - La pantalla dice «the legal maximum» con un número que no es el máximo de esa moneda.
  - «Only the symbol changes. Nothing is converted.» no avisa de esto.
- **Arreglo:** en `currency`, a las deudas con `aprUnknown` cuya tasa es el tope de la moneda anterior, ponerles `capRate()` de la nueva. Cambia un número del plan: lo aprueba Wilmer.

### 07-ajustes-respaldo-C2 · baja · PLAUSIBLE — Con €, £ o MX$ el tope es el de colones, y la app dice que es «the maximum the law allows in Costa Rica»
- **Dónde:** `capRate(){return RATE_CAP[S.cur]||RATE_CAP['₡']}` (:1574) y el texto `wz_rate_unknown_h`.
- **Medido (c1.py):** `capRate()` da 36.48 con €, £ y MX$.
- **Por qué es PLAUSIBLE:** no verifiqué qué tope aplica la ley de usura de Costa Rica a otras monedas extranjeras. Podría ser el de dólares. Hay que preguntarle al BCCR o al abogado. Por ahora el número se muestra como un dato legal sin respaldo.
- **Arreglo:** decidir el tope para otras monedas, o no ofrecer «I don't know» fuera de ₡ y $. Lo decide Wilmer.

### 07-ajustes-respaldo-C3 · baja · CONFIRMADO — «Remove the other phones» a medias: si cerrás la hoja de la clave nueva, no pasa nada y nadie te lo dice
- **Dónde:** `sync-rot` (:2052). Nada cambia hasta `syncConfirm` (:1963).
- **Repro (c2.py caso E):**
  1. A con el respaldo encendido; B conectado con el código.
  2. En A: «Remove the other phones» → «Create new key» → cerrar la hoja «Your rescue key» (arrastrar, atrás o fondo).
- **Se ve:**
  - Después de cerrar, no sale ningún aviso. SY queda con la misma clave (`[true,true,…]`) y `syncPend` sigue vivo.
  - Settings se ve igual que antes.
  - A cambia una deuda a «CHANGED-AFTER-REMOVE» y B la recibe: `["CHANGED-AFTER-REMOVE","Préstamo Popular","Carro"]`.
- **Riesgo:** esto se usa justo cuando se pierde un teléfono o se termina una relación (spec 6j). La persona ya tocó «Create new key» y la confirmación decía «the other phones stop getting changes». Puede creer que ya los sacó, y el otro teléfono sigue viendo todo.
- **Arreglo:** al cerrar sin confirmar, un aviso como «Nothing changed: the other phones are still connected.». Es texto nuevo en ES y EN: lo aprueba Wilmer.

### 07-ajustes-respaldo-C4 · baja · CONFIRMADO — «Export payments (CSV)» sin pagos baja un archivo vacío y dice «File ready»
- **Dónde:** `csv()` (:1464) y `case 'csv'` (:2016).
- **Repro (c3.py):** sin pagos anotados, Settings → «Export payments (CSV)».
- **Se ve:**
  - `homecoming-pagos.csv` trae solo el encabezado `"Date","Debt","Total amount paid","Interest included","Insurance and charges included","Capital","h"`.
  - El aviso es «File ready. Keep it somewhere you can find it.».
  - En iPhone, la persona guarda un archivo que no sirve.
- **Comparación:** el .ics sí avisa cuando no hay nada (`rem_none`, :1701).
- **Arreglo:** si `S.payments` está vacío, no descargar y dar un aviso («You have not recorded any payments yet.»). Es texto nuevo: lo aprueba Wilmer.

### 07-ajustes-respaldo-C5 · baja · CONFIRMADO — Cargar un ejemplo pasa la moneda a ₡ sin decirlo
- **Dónde:** `loadDemo` (:1149). Guarda idioma, tema y nombre, pero no `cur`.
- **Repro (c3.py):** moneda en $, cambiar algo y cargar un ejemplo → `S.cur` queda en «₡».
- **Se ve:** la tarjeta de «Expensive card» dice «A big card at 36%». Eso pasa el tope en dólares (30.11), pero el ejemplo está en colones y la moneda cambia sola.
- **Riesgo:** una persona angloparlante que usa $ vuelve a Settings y encuentra ₡ elegido. Si vuelve a tocar «$», los montos del ejemplo pasan a «$1,450,000» de salario.
- **Arreglo:** decir en la confirmación que el ejemplo está en colones, o guardar `cur` como `lang`. Lo decide Wilmer.

## Revisado sin defecto nuevo
- **320 px de noche:**
  - La clave de 32 cabe en 2 líneas sin cortar grupos (274 px de 320, sin desbordes).
  - El código «CG5DT-0A7JY» cabe en una línea.
  - La confirmación de 4 también cabe (`B-*.png`).
  - El aviso «New achievement» que tapa «Copy» a los pocos segundos de cargar un ejemplo ya está reportado (05-progreso-T8).
- **Atrás en medio de encender (c2.py caso D):**
  - Desde la hoja de 4 caracteres, atrás cierra todo, no vuelve a la clave, y deja `syncPend` vivo sin daño.
  - Un segundo atrás sale de la app.
  - Es la familia de R7-03 y R7-05; no lo cuento aparte.
- **Plegado del .ics:** `icsFold` recorre por punto de código, así que no parte un emoji ni una ñ (lectura del código, :1699).
- **La moneda se comparte entre teléfonos:** `cur` está en `SH_KEYS`, así que dos teléfonos no muestran símbolos distintos.

## Cómo llegué aquí
- **Qué supuse:**
  - Que lo más dañino en Settings no son los textos, que ya revisaron dos personas.
  - Que lo que más daña son los cruces entre dos cosas que nadie probó juntas: moneda y tasa, sacar teléfonos y cerrar la hoja.
- **Qué pesé más:**
  - La regla «el plan no queda corto» del spec 6j:600. Por eso C1 es media: de $ a ₡ la app promete un peor caso y usa una tasa menor.
  - La seguridad de «Remove the other phones» en su caso de uso real (C3).
- **Dudas:**
  - C1 es raro en la beta, que casi toda va a estar en ₡. El caso más probable es alguien que empieza en ₡ por defecto y después pasa a $.
  - C2 depende de la ley, que no consulté. No cité fuentes externas: no las busqué.
  - C3 puede verse como «no terminaste, no pasó nada», pero la app no lo dice.
- **Sesgos:**
  - Como crítico busco algo nuevo, y puedo inflar la severidad de C4 y C5. Por eso las dejé en baja.
  - Tampoco medí cuánto cambia el plan con 30.11 contra 36.48: solo mostré que la tasa y el texto están mal.
