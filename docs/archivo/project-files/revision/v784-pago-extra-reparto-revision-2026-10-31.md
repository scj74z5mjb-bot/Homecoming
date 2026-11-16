# Revisión de la matemática · v7.84 · El pago extra que se pasa de la deuda (spec 6aa)

- **Qué se revisó:** `proto/v784` @ `435dd34f` contra la v7.83.1 (`354d96af`). Solo lectura: sin commits ni push.
- **Pedido:** relay del coordinador, 31 oct 04:41:51Z. Tres cosas: el reparto en el orden del plan, que «Deshacer» quite las partes juntas, y que un pago repartido cuente una sola vez en los logros.
- **Decisión de Wil que se revisa:** «Me gustaría que ofrezca pasar lo que sobra y si no, que lo reparta sola» (31 oct 01:54:26Z) y «Quiero que sugiera a cual deuda pagarle» (04:30:44Z), las dos en el hilo de App.
- **Quién y cómo:** hilo Revisión, Opus, esfuerzo xhigh. Sin subagentes.
- **Hora del informe:** 31 oct 2026, 05:20Z (30 oct, 11:20 p. m. en Costa Rica).

## Veredicto

**Un hallazgo bloquea (B1).** El arreglo son dos cambios chicos y está probado en una copia.

La cuenta del reparto está bien. Dada la deuda que tiene el campo, la app reparte igual que el modelo, al céntimo, en 1156 de 1156 casos. «Deshacer» quita todas las partes y deja cada saldo exacto en 1499 de 1499 casos. Un pago repartido cuenta una sola vez en los logros. Lo que no se pasa de la deuda queda igual que en la v7.83.1 (66 de 66 casos).

El problema es el campo «¿A dónde va lo que sobra?». Si la persona cambia la deuda en la hoja, el campo se queda con la sugerida de la deuda anterior. El aviso nombra una deuda y la plata se anota en otra.

Antes de subir: arreglar B1 y poner al día `v7662/k5-extra.py` (N6). C1 es de texto: va con los textos que esperan el sí de Wil.

## Hallazgos

### B1 · bloquea · El campo no vuelve a la sugerida cuando cambiás la deuda

**Qué pasa.** La hoja abre con la deuda del plan elegida (por ejemplo, Tarjeta BAC). El campo se arma para esa deuda, con su sugerida (Préstamo Popular). Si la persona cambia «¿A qué deuda?» a Carro, las opciones del campo se rehacen. Pero `upd()` conserva el valor que había (`cur`) si sigue en la lista nueva. Ese valor no lo eligió la persona: era la sugerida para BAC.

**Medido** (`campo.py`; Tarjeta BAC ₡138,600, Préstamo Popular ₡500,000, Carro ₡900,000; bola de nieve; monto ₡901,400 a Carro):

| | v7.84 (435dd34f) | con el arreglo |
|---|---|---|
| Aviso | «Carro debe ₡900,000. Te sugiero pasar los otros ₡1,400 a Tarjeta BAC.» | igual |
| Campo | **Préstamo Popular** | Tarjeta BAC |
| Se anota | Carro ₡900,000 + **Préstamo Popular ₡1,400** | Carro ₡900,000 + Tarjeta BAC ₡1,400 |

Da lo mismo el orden: elegir la deuda antes o después de escribir el monto. Sin cambiar la deuda, todo sale bien.

En el barrido al azar pasó en 182 de 1156 casos que reparten. Los 182 tienen la deuda cambiada en la hoja: de 440 casos con la deuda cambiada y el campo sin tocar, fallaron 182; de 185 sin cambiar la deuda, ninguno.

**Por qué bloquea.** Rompe 6aa.1 punto 2: el campo tiene que traer «la sugerida ya elegida». El aviso dice una deuda y la app anota otra. Es el centro de lo que Wil pidió: «que sugiera a cuál deuda pagarle». Y la persona cambia la deuda justo cuando pagó otra distinta de la del plan.

**Arreglo propuesto** (`arreglo_campo.py`, dos reemplazos, cada texto aparece una sola vez):
1. `if(R.some(x=>x.id===cur))sel.value=cur;}` → `if(sel.dataset.mine&&R.some(x=>x.id===cur))sel.value=cur;}`
2. `$('xRest').addEventListener('change',upd);upd();}` → `$('xRest').addEventListener('change',e=>{e.target.dataset.mine='1';upd();});upd();}`

Así, la que eligió la persona se queda; la sugerida por defecto se cambia con la deuda. Con el arreglo, en una copia: `campo.py` trae Tarjeta BAC, y la sonda da 0 diferencias con el modelo en 384 casos (6 estados, 251 que reparten), también con otra deuda elegida a mano en el campo.

Otra salida igual de válida: volver siempre a la sugerida al cambiar la deuda. Decide App.

Para la prueba de 6aa.4 (la de otro agente): que también cambie la deuda en la hoja y mire que el campo traiga la sugerida nueva. Si no, este error puede volver sin que nadie lo vea.

### C1 · conviene arreglar (texto, para el sí de Wil) · El aviso dice que todo va a una deuda aunque se reparta en varias

`extra_pass` usa {rest} = monto − saldo y {next} = la sugerida. Cuando lo que sobra es más que el saldo de {next}, el resto se va a otras deudas. El aviso no lo dice.

Ejemplo medido (`logros.py`, L1; Préstamo C ₡20,000, Tarjeta B ₡30,000, Tarjeta A ₡50,000; monto ₡55,000):
- Aviso: «Préstamo C debe ₡20,000. Te sugiero pasar los otros ₡35,000 a Tarjeta B.»
- Se anota: C ₡20,000, B **₡30,000**, A **₡5,000**.

Pasó en 535 de 1156 casos que reparten (los de 3 y 4 partes). El aviso al guardar («Pago anotado en 3 deudas…») tampoco dice cuáles. App le dijo a Wil a las 01:54:48Z que «el aviso dice a dónde fue cada parte»; hoy no lo dice.

Pasa algo parecido cuando la persona elige otra deuda en el campo: el aviso sigue nombrando la sugerida (531 casos). Eso es lo que dice el spec, pero se lee como una contradicción.

Propuesta para llevarle a Wil junto con los textos que ya esperan su sí: que {next} sea la deuda del campo y {rest} lo que le llega; si hay más partes, nombrarlas. Por ejemplo: «Te sugiero pasar ₡30,000 a Tarjeta B y ₡5,000 a Tarjeta A.» Las palabras las decide Wil.

### Notas

- **N1 · partes de menos de ₡1.** Si sobran entre ₡0,51 y ₡0,99, se anota una parte de céntimos a otra deuda, y el aviso dice «los otros ₡1». También sale una tercera parte de céntimos si a la del campo le falta poco. Pasó en 368 casos. Es lo que dice el spec. Si se quiere evitar, sería tratar menos de ₡1 como la tolerancia: es regla de cálculo, la decide Wil. No urge.
- **N2 · lo que sobra después de pagar todo.** Si el monto pasa la suma de todas por ₡0,50 o menos, esos céntimos no se anotan (175 casos). Es la misma tolerancia de una sola deuda en la v7.83.1. El spec no lo dice: conviene una línea en 6aa.2.
- **N3 · «la que sigue en tu plan» no siempre es la siguiente de «Tu lista».** La sugerida sale de `wiOrder()`: el orden en que el plan manda la plata extra (método, y compras a cuotas al final). «Tu lista» en Progreso ordena por la que termina primero. En los estados al azar, con la deuda del plan elegida, la sugerida fue distinta de la siguiente fila de «Tu lista» en 20 de 58 casos (`orden_lista.py`, 80 estados). Ejemplo: con avalancha, la sugerida es la de tasa más alta, y «Tu lista» pone primero una deuda chica que termina antes. Coincide con 6aa.1 punto 3 y con 8d.2. Solo hay que tenerlo presente si Wil espera ver la siguiente de «Tu lista».
- **N4 · «Faltan de anotar».** Con la deuda de la bienvenida viva, lo que sobra se sugiere ahí: «Te sugiero pasar los otros ₡1,400 a Faltan de anotar.» (L5). El spec no la excluye. Es un caso raro.
- **N5 · dólares.** `money()` redondea al dólar: si Visa debe $100.40 y anotás $101, el aviso dice «Visa debe $100. Te sugiero pasar los otros $1 a Master.» y se anotan $100.40 y $0.60 (L6). Viene de antes (todos los montos se ven así). La cuenta está bien, con el `cero` de $1.
- **N6 · una prueba vieja quedó vieja.** `v7662/k5-extra.py` falla en 435dd34f (pasa en la v7.83.1). Pide «—» en «Bajó la deuda» y «Horas a casa» con ₡400,000 a Tarjeta BAC, que debe ₡310,000. Con 6aa.1 punto 4, las cajitas muestran la suma de las partes. Hay que ponerla al día antes de subir.

## Las tres cosas del pedido

### 1. El reparto, en el orden del plan

- **Referencia independiente.** `modelo_6aa.py` se escribió desde el texto de 6aa.1, 6aa.2 y 6y.2, antes de leer `extraRest`, `extraParts`, `extraWarn` y `extraConfirm`. Usa `Decimal`. Toma de la app dos cosas que 6aa no define: el orden de `wiOrder()` (revisado en las rondas 5 a 7) y qué deudas son `liveName`.
- **Sonda** (`reparto.py`). Usa la hoja real. Escribe el monto, elige la deuda, a veces elige otra en el campo, lee el aviso, el campo, el botón y las cajitas, y toca el botón. Después lee los pagos y los saldos, deshace y vuelve a leer. Estados al azar con 1 a 4 deudas (tarjeta, préstamo, cuotas), saldos con céntimos, saldos chicos (₡0,40 a ₡3,50), pagos del mes y los dos métodos. Montos en los bordes: el saldo de la elegida, y ese saldo +₡0,50, +₡0,51 y +₡1,400; el saldo más el de la sugerida, −₡0,30, justo, +₡0,30 y +₡1,000; y la suma de todas, justa, +₡0,50, +₡0,51 y +₡1,000.
- **Resultado** (1860 casos, 40 estados, 2 semillas, sin errores de consola):

| Qué | Casos | Diferencias con el modelo |
|---|---|---|
| No se pasa (una parte, como hoy) | 343 | 0 |
| Reparte en 2 partes | 621 | 0 (con la deuda del campo; ver B1) |
| Reparte en 3 partes | 364 | 0 (ídem) |
| Reparte en 4 partes | 171 | 0 (ídem) |
| No se anota, `extra_over_all` | 337 | 0 |
| No se anota, `extra_over_one` | 24 | 0 |
| **Campo con otra deuda que la sugerida (B1)** | 1156 que reparten | **182** |

En cada caso se miró: las partes y su orden, al céntimo; los saldos después; `cero`; el mismo `grp` en todas las partes (y ninguno con una sola); `extra:true`, intereses 0, póliza 0 y la misma fecha; `gave` solo en la última; las opciones del campo y su orden; el campo visible y el botón «Anotar y pasar lo que sobra»; el aviso sin rojo y con el texto del spec; el rojo y el campo escondido cuando no se anota; la cajita «Bajó la deuda» con la suma; el aviso al guardar con {n}; `extraCount` +1; y el respaldo. Solo falló el campo.
- La v7.83.1 con los mismos estados: un monto que se pasa no se anota y sale «Anotá {balance} aquí y los otros {rest} en otra deuda.» (251 casos). Lo que no se pasa sale igual en las dos (66 casos: pagos, saldos, aviso, cajita y aviso al guardar).

### 2. «Deshacer» quita las partes juntas

- En los 1499 casos que anotaron algo: todas las partes se van, cada saldo vuelve exacto (con su `cero`), los logros vuelven a como estaban y `extraCount` también. La pregunta dice el total.
- L1: «¿Deshacer el último pago de ₡55,000?». Con «Cancelar» no cambia nada. Con «Sí» se van las 3 partes y los 4 logros que dio ese pago.
- L4: anotar, **recargar la página** y deshacer: el `grp` se guardó y se van las 2 partes.
- El respaldo acepta `grp` (`okShared` verdadero en todos los casos; `cleanPays` lo conserva).
- Leído en el código, no medido: el historial muestra cada parte como un pago extra (el diff no toca `payRow`).

### 3. Un pago repartido cuenta una sola vez en los logros

| Caso | Medido | Spec 6aa.3 |
|---|---|---|
| L1: un pago en 3 partes, solo ese día | `extraCount` 1; gana «Primer pago extra»; no gana «Dos de un solo» (`s_double`) | sí |
| L2: un pago en 2 partes y otro extra suelto el mismo día | `extraCount` 2; «Dos de un solo» llega con el suelto; deshacer el suelto quita solo ese logro | sí |
| L3: cinco pagos repartidos (10 partes) en días distintos | «Cinco pagos extra» llega con el quinto pago, no con la quinta parte; deshacer el quinto lo quita y `extraCount` vuelve a 4 | sí |
| L6: en dólares, la segunda parte deja $0.30 | `cero` 0.3, saldo 0, gana «Llegaste a casa» | sí |

`gave` va solo en la última parte, y «Deshacer» usa esa. En todos los casos del barrido, `gave` estuvo vacío en las partes anteriores.

## Qué más se comprobó

- Textos en español e inglés: los 5 textos nuevos coinciden con 6aa.1 y 6aa.3, letra por letra.
- Sin errores de consola en ninguna corrida.
- El `grp` mide 14 letras o menos y pasa la regla de ids del respaldo (`/^[\w-]{1,40}$/`).
- La prueba de 6aa.4 («la escribe otro») no existe todavía en 435dd34f.

## Qué no se comprobó

- iPhone ni WebKit (no está instalado). Todo corrió en Chromium.
- El campo y el botón a 320 px (lo pide 6aa.4; es de la prueba de otro agente).
- Las pruebas viejas de la hoja (`v7662/k5-extra.py`, `v710.py` y otras): en la v7.84 y en la copia con el arreglo dan lo mismo. Pasan `v7831/aviso_pago.py`, `v710.py`, `cuotastest.py` y `botonestest.py`. `v7662/k5-extra.py` falla en las dos y pasa en la v7.83.1: espera «—» en las cajitas con un monto mayor que el saldo, y 6aa.1 punto 4 ahora pide la suma de las partes. Es la prueba la que quedó vieja (N6). No corrí la pasada completa: es de App.

## Archivos

Carpeta `v784-pago-extra-pruebas/`:
- `modelo_6aa.py`: el modelo desde el spec.
- `reparto.py` y `reparto_gen.py`: la sonda y los estados al azar.
- `compara.py`: compara la app con el modelo y con la v7.83.1.
- `logros.py`: los casos fijos L1 a L6.
- `campo.py`: B1 con nombres, antes y después del arreglo.
- `orden_lista.py`: la sugerida contra «Tu lista» (N3).
- `arreglo_campo.py`: el arreglo de B1.
- `salidas/`: lo que dio cada corrida (los `.json.gz` se abren con `gunzip`; `viejas/` son las pruebas viejas).

Para repetir: `CHROME=<chromium> PRUEBAS=<repo>/pruebas python3 reparto.py <repo>/app salida.json`, después `python3 compara.py salida.json`.

## Fuentes

- `docs/HOMECOMING-v7-SPEC.md` en 435dd34f, sección 6aa (y 6y.2 para `cero`, 8d.2 para `wiOrder`). Fuente primaria del proyecto. Límite: la escribió el mismo hilo que construyó el código.
- `app/index.html` en 435dd34f y 354d96af: `extraRest`, `extraParts`, `extraWarn`, `extraConfirm`, `upd()` de `shExtra`, el caso `undo-pay`, `extraCount`, `s_double`, `markGave`, `okShared`, `wiOrder`, `tlData`. Fuente primaria.
- Hilo de App: los mensajes de Wil de las 01:54:26Z y 04:30:44Z, y los de App de las 01:54:48Z y 04:32Z. Primarios para lo que Wil decidió. Lo que dijo App es su lectura, no la de Wil.

## Cómo llegué aquí

- Escribí el modelo desde el spec antes de leer el código. Así B1 salió como una diferencia contra el modelo, no como una sospecha al leer.
- Para que B1 no tapara lo demás, en los casos con el campo cambiado volví a correr el modelo con la deuda que tenía el campo. Con eso, todo lo demás coincide. Por eso digo que la cuenta está bien y el problema es solo el campo.
- Llamo a B1 «bloquea» porque el aviso dice una deuda y se anota otra, y eso es dinero. Lo pesé contra que el campo sí se ve antes de tocar el botón. Podría verse como «conviene arreglar»; me quedo con «bloquea» porque rompe un punto del spec que Wil pidió con sus palabras.
- El modelo toma `wiOrder()` de la app. Si `wiOrder()` estuviera mal, el modelo no lo vería. Ese orden ya se revisó en las rondas 5 a 7. N3 es lo único que medí sobre él, y no es un error.
- Supuestos del modelo que el spec no dice: S1 (lo que no se pasa sale como en la v7.83.1; comprobado contra la v7.83.1), S2 («las demás» son las mismas que ofrece el campo) y S3 (los céntimos que sobran después de todo, N2).
- La sonda escribe el monto y después cambia la deuda. Para ver que B1 no depende de ese orden, `campo.py` prueba los dos órdenes.
- No probé en iPhone ni en WebKit.
