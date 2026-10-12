# CIERRE · v7.60, segunda tanda (12 oct)

Worktree `.claude/worktrees/v760`, rama `proto/v760`. Antes: b4fff4e. Ahora: d02b2a8 (código; 11 commits sobre b4fff4e) y el commit de este informe. Todo subido a `origin/proto/v760`; no toqué `main`, `beta-prueba` ni `claude/dreamy-faraday-wt46rh`. La caché sigue `homecoming-v7.60` (`app/sw.js` no cambió). Sin texto nuevo: ninguna clave del diccionario cambió (881/881). Sin `(?<`.
Archivos de trabajo (salidas de las pruebas, fotos, guiones; no están en git): `/tmp/claude-0/-home-user-Homecoming/02c601a3-4af7-51c1-8084-893bbb6b2139/scratchpad/cierre760/cierre/`; las rutas `final/`, `fotos/`, `x*_punta*.txt` de abajo son de esa carpeta.
Pruebas nuevas en `pruebas/v760d.py` (x1 a x8, assert, reloj fijo, `SOLO=`, Chromium y WebKit en lo de teclear), con su línea en CLAUDE.md debajo de la de v760c. Cada caso lo vi fallar con b4fff4e por un valor antes del arreglo.

## Commits

| Commit | Qué |
|---|---|
| ec00de9 | H10: un dato guardado con 3 decimales ya no cambia al abrir y guardar sin tocar (regla 8 de M) |
| 8a30e04 | H8: dentro de los céntimos de un dato, un número tecleado no entra (regla 3 de M) |
| caf1240 | H9: seleccionar todo y escribir de nuevo vuelve a P8 b (regla 3 de M) |
| abcce4a | H6a: el paso 5 dice a qué deuda pasa la plata según el motor, no según rank |
| 31710a0 | H6a (pruebas viejas): los controles de v760b.py esperaban el «pasan a» falso |
| 3571308 | H6b: con «Faltan de anotar» y solo compras a cuotas, el paso 5 empieza por «Faltan de anotar», como Deudas |
| 3100087 | Paso 5 con solo compras a cuotas: el recibo vuelve a 20 px de «Así arrancás» |
| 16b1b90 | mathcheck.py corre con Python 3.12+: randint con un entero |
| f45a629 | margenestest.py y botonestest.py llegan de verdad al paso 5 de Armá tu plan |
| 12c5d36 | v760d.py: los errores de consola de todo el caso cuentan, y los contextos se cierran aunque el caso se caiga (de la revisión de código) |
| d02b2a8 | Revisión de código del cierre: field() arma el texto una vez y dos comentarios dicen lo que hace el código (sin cambio de comportamiento) |

Nota: x5-01 entró a `v760d.py` con el commit de H6a (abcce4a) y pasa desde el de H6b (3571308). En abcce4a, `v760d.py` falla en x5-01, que es lo esperado ahí.

## Hallazgo por hallazgo

### 1 · H10: un dato con 3 decimales se leía ×1000 · ARREGLADO (ec00de9)
- **¿Pasa en la v7.59.1 publicada?** Sí, salvo en Armá tu plan, que redondeaba. Lo probé con `origin/beta-prueba` (d525276, sw `homecoming-v7.59.1`) y el mismo guion:
  - «Ya pagué» con un pago de 99.999: **igual que en v7.60.** Se anota un pago de 99,999 con 94,998.5 de intereses y el saldo queda en 0.
  - Armá tu plan, «Guardar cambios» sin tocar: en v7.59.1 **redondeaba a dos decimales** (cuota 99.999 → 100; tasa 30.125 → 30.13). **No multiplicaba por 1000.** El ×1000 (99.999 → 99,999) lo trajo v7.60 al mostrar el dato completo (`amtIn`).
  - Con `v760d.py` x1 contra la publicada (Chromium):
    - Lo básico pasa de 400.125 a 400,125.
    - El ahorro al mes del paso 3 pasa de 50.125 a 50,125.
    - La póliza 1.125 de «Ya pagué» se lee 1,125, y el pago no se anota.
    - La hoja de una compra a cuotas con cuota 99.999 rehace el saldo de 250 a 300.
    - En Armá tu plan: saldo 1234.567 → 1234.57 y póliza 12.345 → 12.35.

    O sea: **el ×1000 ya estaba en la v7.59.1** en «Ya pagué», Lo básico, el paso 3 y la hoja de la cuota; Armá tu plan solo redondeaba.
- **Arreglo:** el campo que la app llena con un dato lleva el número y el texto que escribió (`data-n`, `data-nt`: `keepA` en `field()` y en las plantillas de `wFund` y `dMin`; `keepV` en `wizFill`). Al leerlo, `numK(id)` devuelve ese número mientras el campo diga lo mismo; si no, `num(id)`. **`num()` y `numS()` no cambiaron** (regla 12 de M).
- **Dónde se lee con `numK`:**
  - «Ya pagué»: `pTotal`, `pInt`, `pIns` (vista previa, interés y anotar).
  - Armá tu plan: `wBal`, `wApr` (la tasa, que `fmtIn` redondeaba), `wMin` y `wIns` (`wizRead`, `wizCuoSame`, `wizCuoPreview`), y `wFund` en el paso 3.
  - Lo básico: `eEss`.
  - La hoja de una compra a cuotas: `dMin` en `debtCuoSame`. Con una cuota de 99.999 la app creía que cambiaste la cuota y rehacía el saldo (250 → 300).
  - Cambiar el tema en Armá tu plan redibuja los campos y les devuelve el dato.
- **Prueba:** x1-01, x1-02 y x1-03, con controles de que lo que sí escribís se guarda. La mutación «sin devolver el dato al cambiar el tema» falla en x1-02.
- **Lo que no toqué:**
  - `bAmt` («Cambiar mi pago») muestra lo de más ya redondeado (`cents`/`Math.round`, es así desde antes). Con un pago al mes importado de 3 decimales, «Guardar» sin tocar lo redondea a 2. No es ×1000.
  - `pTotal` con 3 decimales no se alcanza desde la app: el botón pasa `Math.round(x.amount)`. Lo dejé en x1-01 (a) porque es el guion del adversario. Lo que sí se alcanza es la póliza (b).

### 2 · H8: un número dentro de los céntimos entraba y se perdía el último · ARREGLADO (8a30e04)
- Con céntimos de un dato (`col` apagado), `amtEdit` devuelve el texto de antes con el cursor donde estaba cuando lo que entra son números dentro de los céntimos y pasarían de dos decimales:
  - «4,876.32» con un 5 después del punto queda «4,876.32», cursor en 6;
  - «100,000.75» queda igual;
  - «99.999» con un 5 al final queda «99.999» (antes «99.99»).
- **Controles que siguen igual:**
  - en la parte entera sí entra («47,876.32»);
  - Borrar un céntimo y escribir otro sí entra;
  - «12.3» con un 5 después del punto da «12.53».
- **Prueba:** x2-01, en Armá tu plan y en la hoja, $ y ₡, Chromium y WebKit.

### 3 · H9: seleccionar todo y teclear «.505» dejaba «0.50» · ARREGLADO (caf1240)
- **P8 b con «.505» en un campo vacío:** «0.», «0.5», «0.50», «0,505». Tres números después del punto son miles; se lee 505.
- **Ahora, sobre un campo con céntimos seleccionado entero** (`select()` o Ctrl+A), da exactamente lo mismo.
- **Cómo:** `beforeinput` guarda si la selección era todo el campo (`_ba`; con un teclado que compone, `_ca`). Si lo era, el candado de los céntimos se apaga antes de `amtEdit`.
- **Controles:**
  - todo + «1,500» da «1,500»;
  - todo + «1500.5» da «1,500.5»;
  - Borrar todo y «.505» da lo mismo que un campo vacío;
  - «.505» al final de «4,876.32» no entra (H8).
- **Prueba:** x3-01, Chromium y WebKit.

### 4 · H6a: «pasan a Ropa» cuando el motor se lo da al préstamo · ARREGLADO (abcce4a, 31710a0)
- **Reproducido con el guion del adversario** (`sweep.py` «prest0+cuotas», `misc2.py`). El paso 5 decía «…Ahí los ₡50,000 que le pagabas pasan a Ropa.», pero el motor nunca le da lo de más a Ropa (P2 b).
- **Ahora:** «…pasan a Prestamo.» / «…moves to Prestamo.».
- **Cómo:** con compras a cuotas, la deuda sale del motor (`wizNext5`, con `opts.hits`): la primera que recibe lo de más desde el mes en que la primera queda en cero y que termina después de ella. Si ninguna la recibe, se dice solo `wz5_one`. Por ejemplo, una tarjeta que queda en cero y después solo quedan compras a cuotas: decía «pasan a Ropa» y ahora dice solo «Tarjeta queda en cero en 2 meses (noviembre de 2026).». Sin compras a cuotas no cambia nada.
- **En 2,194 mezclas al azar con compras a cuotas**, la deuda cambia en 557:
  - en 545 la de antes era una compra a cuotas (falso por P2 b);
  - en 12 el motor, que ordena por el saldo de cada mes, le da la plata a otra deuda con intereses.
- **v760b.py tenía tres controles que fijaban el «pasan a» falso.** Los puse al día en un commit aparte (31710a0) y digo cada uno. Con b4fff4e fallan por esos valores; con abcce4a pasan.
- **Prueba:** x4-01, ES y EN, con el control de tarjeta + cuotas («pasan a Tarjeta», igual que antes).

### 5 · H6b: «Tu plan empieza por Ropa» y Deudas «Primero Faltan de anotar» · ARREGLADO (3571308)
- **Qué dice el motor.** Con «Faltan de anotar» + Ropa + Tele le da lo de más solo a «Faltan de anotar». Es la regla 2 de v7.59 y la 14 del cierre de v7.60. **La falsa era la del paso 5.** El paso 4 no sale en este caso: hay una sola deuda que no es compra a cuotas.
- **Por qué decía Ropa.** `wizTarget` cambiaba «Faltan de anotar» por la primera de `rank` que no fuera ella, por 6l Q. Esa primera era una compra a cuotas.
- **Cómo:** ahora solo cuenta una deuda tuya que sí recibe lo de más. Misma clave, `wz4_mine_h`: «Tu plan empieza por Faltan de anotar».
- **Con H6a, el paso 5 queda así:** «Tele queda en cero en 2 meses (noviembre de 2026). Ahí los ₡50,000 que le pagabas pasan a Faltan de anotar.»
- **Control:** con una tarjeta tuya el plan sigue empezando por la tarjeta.
- **v760b.py d1-03** esperaba «Ropa» en ese control; cambiado en el mismo commit.
- **Prueba:** x5-01, ES y EN.

### 6 · Pantalla: el recibo a 4 px de «Así arrancás» · ARREGLADO (3100087)
- **Arreglo:** `.wiz .onb-q+#wSum{margin-top:20px}`, el que propuso el revisor.
- **Medido:**
  - solo compras a cuotas, con dos y con una cuota: 4 → 20 px, a 320, 360 y 390, de día y de noche, y en inglés a 320;
  - con tarjeta + cuotas sigue igual: la frase a 4 px del título y el recibo a 20 px de la frase.
  - Sin desborde.
- **Fotos:** `fotos/x6-paso5-solo-cuotas-390-dia-antes.png` y `…-despues.png`.
- **Prueba:** x6-01.

### 7 · mathcheck.py con Python 3.13 · ARREGLADO (16b1b90)
- **Causa:** `random.randint(1, m//1000)` con `m` float. Python 3.12 dejó de aceptarlo.
- **Arreglo:** `int(m//1000)`. Es el mismo entero, así que la serie al azar es la misma.
- **Corrida:** rc 0. `mismatches` 0 en 240 escenarios y `new_mismatches` {} en 400; también 0 en d1 (300), u2, p6, cuotas (168), hits (8,226 meses), faltan (240), plan_end (300) y split_sum.

### 8 · margenestest y botonestest no llegaban al paso 5 · ARREGLADO (f45a629)
- **Navegación:** la vista avanza hasta su paso y en el 4 toca el botón del camino.
- **Comprobación nueva:** cada prueba anota el paso al que llegó y falla si no es el de la vista.
- **Visto fallar:** con la navegación de antes, margenestest falla en las 8 vistas wiz:5 y botonestest en las 6.
- **Resultado ahora:**
  - margenestest: 240 vistas, 0 fuera, 0 anchos, 0 filas disparejas, campos de 48 px, hojas a 22/22, pasos 0 a 5 correctos;
  - botonestest: sin problemas.
- **Prueba:** x8-01 corre la vista de cada archivo y pide [0,1,2,3,4,5]. Con los archivos de antes da [0,1,2,3,4,4].
- **No hice** lo que el revisor sugirió además: un estado de solo cuotas y la hoja de ¿Y si…? en botonestest.

### Revisión de código del cierre (skill `code-review`, nivel medio, sobre b4fff4e..f45a629, sin tocar archivos)
Encontró 11 puntos. Ningún choque ni número equivocado en la app.

| # | Hallazgo | Qué hice |
|---|---|---|
| 1 | `v760d.py` copiaba los errores de consola solo al abrir la página | **Arreglado** (12c5d36). Con un error inyectado en `wizNext5`, x4-01 ahora FALLA; con la versión anterior, PASA |
| 2 | `wizNext5` dice hacer lo de `cuoNext`, pero descarta una deuda que queda en cero el mismo mes; `cuoNext` (Deudas) no | Comentario corregido (d02b2a8). La diferencia de `cuoNext` viene de antes y está abajo, en hallazgos nuevos |
| 3 | H10 se arregla en los lugares que leen el campo (`numK`), no en `num()`; un lugar nuevo que use `num()` lo trae de vuelta | **Lo dejo así a propósito:** la regla 12 aprobada pide `num`/`numS` iguales a v7.59. Va como regla para el spec (abajo, 1). Los demás lugares que leen con `num()` (`debtSave`, `yearly-save`, Ajustes) solo leen si el campo cambió (`edited()`), y `wBudget` y `bAmt` traen un número ya redondeado. La otra salida (un lector propio para los campos `data-amt`) queda como opción |
| 4 | `pTotal` con 3 decimales no se alcanza desde la app | Cierto; dicho en H10 |
| 5 | El comentario de 6l Q en `wizTarget` quedó desactualizado | Corregido (d02b2a8) |
| 6 | Regla 1: cambios que se ven sin spec ni visto bueno | El encargo los pidió como arreglos de algo falso, con la misma clave y sin texto nuevo. El spec no lo toqué: las reglas van abajo para que entren con el visto bueno de Wilmer |
| 7 | `wizNext5` repite el bucle de `cuoNext` | No unifiqué: tocaría Deudas. Para v7.61, con el rediseño de Tu plan |
| 8 | `wizNext5` corre un `simulate` más en cada dibujo del paso 5 con compras a cuotas, aunque no se use | Son milisegundos; no lo toqué |
| 9 | `field()` armaba el texto dos veces | Arreglado (d02b2a8) |
| 10 | Un caso que se cae deja su contexto abierto | Arreglado (12c5d36) |
| 11 | El 20 px depende del selector de vecino (`.onb-q+#wSum`); `margin-top` en `#wSum` siempre daría lo mismo (los márgenes se juntan) y cubriría casos futuros | Dejé el que propuso el revisor y probó, como pedía la tarea. La otra es una opción |


## Lo que NO hice (espera a Wilmer, como pedía la tarea)
- H1–H5 del adversario: esconder más frases con solo compras a cuotas.
  - `extra_tip` en «Anotar un pago extra».
  - `wi_extra_spill`, `_same`, `_n` y `_n_same` en ¿Y si…?.
  - `ct_today4_b` en el recorrido de Hoy.
  - `agui_plan` en el aguinaldo.
  - Los consejos tip04 y tip42.
- H12 y «Esa plata va a» en ¿Y si…?: las dos decisiones propias del constructor.
- H7: D2 con «No la sé» o con dos préstamos al 0 %.
- Pegar sobre un «0» («05,000»).
- El marco del recorrido que corta un renglón. Viene de antes.

## Hallazgos nuevos de este cierre (no arreglados)
1. **Sin compras a cuotas, el «{next}» del paso 5 y el «libera … para {next}» de Deudas salen de `rank` con los saldos de hoy.** El motor reordena por el saldo de cada mes, así que pueden no coincidir.
   - En 3,000 mezclas al azar sin compras a cuotas difieren en 161 (≈5 %).
   - Pasa sobre todo con dos deudas de saldo parecido y tasas distintas.
   - Viene de antes. No lo toqué: cambiaría frases en planes sin cuotas, en dos pantallas.
   - Recomendado: con la v7.61 (rediseño de Tu plan, opción 1) esas frases de Deudas se van; el paso 5 podría usar `wizNext5` siempre.
2. **`cuoNext` (Deudas, con compras a cuotas) no descarta una deuda que queda en cero el mismo mes que la meta**, y puede decir «libera … para X» con X ya en cero.
   - Lo señaló la revisión de código; **no lo reproduje** con un caso de la app.
   - Viene de antes. Se arregla con un filtro de una línea, o se va con el rediseño.
3. **«Cambiar mi pago» (`bAmt`) redondea** a dos decimales un pago al mes importado con tres, al guardar sin tocar. No es ×1000. Viene de antes.
4. **Hay datos que la app nunca escribe y que se siguen aceptando al importar**: 3 decimales, tasas como 30.125. El arreglo de H10 los protege; no cambié lo que aceptan `okFile` ni `okShared` (regla 12).

## Reglas nuevas que salieron (para el spec, esperan visto bueno)
1. **(H10, regla 8 de M)** Un campo que la app llena con un dato guardado lleva el número y el texto que escribió. Al guardar, si el texto sigue igual, vuelve el número tal cual (`numK`). `num()` y `numS()` no cambian. Vale también para la tasa de Armá tu plan, que está fuera de M. Todo campo nuevo que la app llene con un dato y relea al guardar se lee con `numK`.
2. **(H8, regla 3 de M)** Con céntimos de un dato, un número que entra dentro de los céntimos y los haría pasar de dos no entra: el campo y el cursor quedan igual. En la parte entera sí entra; si el dato traía tres decimales, al tocar la parte entera los céntimos se cortan a dos, como antes.
3. **(H9, regla 3 de M)** «Escribir todo de nuevo» incluye seleccionar todo el campo y escribir, pegar o componer encima. El candado de los céntimos se apaga desde la primera tecla, y «.505» da «0,505», como en un campo vacío.
4. **(H6a)** Con compras a cuotas, «pasan a {next}» del paso 5 sale del motor: la primera deuda que recibe lo de más desde el mes en que {name} queda en cero y que termina después de ella. Si ninguna la recibe, se dice solo «{name} queda en cero en {m}.». Sin compras a cuotas sigue `rank`, como Deudas.
5. **(H6b, cambia la letra de 6l Q (1) en este caso)** «Faltan de anotar» no se sugiere como primera mientras quede una deuda tuya **que reciba lo de más**. Las compras a cuotas no cuentan (regla 2 de v7.59). Con «Faltan de anotar» y solo compras a cuotas, el paso 5 dice «Tu plan empieza por Faltan de anotar», como Deudas.
6. **(pantalla)** El recibo del paso 5 va a 20 px del título aunque falte la frase de arriba (`.wiz .onb-q+#wSum`).
7. **(pruebas)** Una prueba que recorre pasos comprueba a qué paso llegó (`wiz.step`) antes de medir.
8. **(pruebas)** Un control «queda como hoy» se escribe con lo que dice el motor, no con lo que hoy muestra la app.

## Filas para el registro de errores (ESTADO §7b)

| Fecha | Error | Patrón | Regla o candado |
|---|---|---|---|
| 12 oct | D1 incompleto: la lista de frases leídas con solo compras a cuotas no traía `ct_today4_b` (recorrido de Hoy: «En Deudas ves a cuál le toca primero») ni `wi_extra_spill` (¿Y si…?: «Los otros ₡25,000 van a Tele»), y el informe decía que Hoy no tenía frases de orden | Leer solo las pantallas que nombra el spec y no buscar la idea en todo el diccionario | Para una regla «toda frase que…», `grep` en el diccionario ES y EN de las palabras que la dicen («primero», «pasa a», «va a», «siguiente», `{next}`) y una fila por clave con su decisión; el barrido abre también Hoy, Tu plata, Progreso, los consejos y los recorridos |
| 12 oct | Un dato de 3 decimales («99.999») se leía ×1000 en «Ya pagué» (también en v7.59.1) y en Armá tu plan (desde v7.60) | Las pruebas de «abrir y guardar sin tocar» usaban datos que hace la app (dos decimales como mucho) | Las pruebas de ida y vuelta de un campo usan también datos importados raros (3 decimales, 0.07, 20 cifras) y recorren todas las hojas que releen un dato al guardar |
| 12 oct | El paso 5 nombraba como «siguiente» o como primera una compra a cuotas, que nunca recibe lo de más | Texto armado con `rank` (que ordena para decir cuál va primera) en vez del reparto del motor; P2 b cambió el reparto, no `rank` | Una frase que dice a qué deuda va la plata sale del motor (`hits`, `target`); cuando cambia el reparto se buscan todas las frases que usan `rank` para decir «a dónde va» |
| 12 oct | `margenestest` y `botonestest` decían medir «wiz:5» y medían el paso 4 | Prueba que no comprueba que llegó a donde dice | Comprobar `wiz.step` antes de medir (x8-01 lo vigila) |
| 12 oct | `v760b.py`, escrita por quien no construye, fijaba como control «pasan a Ropa», que era falso | El control «queda como hoy» copia lo que la app muestra sin preguntar si es cierto | Un control de «no cambia» se escribe con el valor del motor, no con el de la pantalla |
| 12 oct | `v760d.py` (mía) copiaba los errores de consola solo al abrir la página: un error a mitad del caso no lo hacía fallar | Copiar una lista en vez de compartirla | Los errores de todo el caso van a la misma lista; el caso se ve fallar con un error inyectado a mitad (hecho) |

## Corrida final (cada valor leído)
**Corrida a f45a629** (después: solo 12c5d36, que toca las pruebas, y d02b2a8, sin cambio de comportamiento; esas se corrieron otra vez). Un navegador a la vez. Salidas en `cierre/final/` y `cierre/final2/`.

| Prueba | Resultado (valores leídos) |
|---|---|
| `v760d.py` | 14 PASA (9 casos en Chromium, 5 en WebKit); otra vez a d02b2a8: 14 PASA |
| `v760b.py` | 35 PASA (Chromium y WebKit, 985 s); a d02b2a8, d3 y r3: 14 PASA |
| `v760c.py` | 7 PASA (a f45a629 y a d02b2a8) |
| `v760test.py` | 39 PASA (Chromium y WebKit, 1403 s) |
| `v760fix.py` | 12 PASA |
| `campostest.py` | rc 0, `errores_consola: []` (a f45a629 y a d02b2a8) |
| `wiztest.py` | rc 0, `errors_390/360/320: []` |
| `cuotastest.py` | rc 0; salida idéntica a la de b4fff4e (comparada línea por línea) |
| `invariantes.py` | las 8 invariantes en true, `i6_leaks: []`, paridad 881/881 |
| `mathcheck.py` | rc 0; `mismatches` 0 (240), `new_mismatches` {} (400), `hits_mismatches` 0 (8,226 meses), d1/u2/p6/cuotas/faltan/plan_end 0 |
| `margenestest.py` | rc 0; 240 vistas: 0 fuera, 0 anchos, 0 filas de dos disparejas, 304 campos de 48 px, hojas 22/22, pasos 0–5 correctos, sin errores de consola |
| `botonestest.py` | rc 0; ninguna vista con botones fuera, cortados ni columnas descalzadas; sin errores de consola |
| Además, `qtest.py` | 52 de 52 PASA |
| Además, `v727test.py` | ninguna clave en false, sin errores |
| Además, `ttxttest.py` | todo PASA |
| Además, `v729test.py` | ninguna clave en false (`step5_names_next` true) |
| Además, `v758test.py` | 38 PASA y 1 FALLA, `p20_W3_W7_spec`, la misma de antes. Lee el spec del checkout principal (D9, préstamo al 0 %); el constructor la vio fallar igual con la base 46d8af1. No es de este cierre |

Las pruebas de x1 a x8 las vi fallar contra b4fff4e por valor antes de cada arreglo (salidas en `cierre/x1_punta2.txt`, `x2_punta.txt`, `x3_punta.txt`, `x45_punta.txt`, `x6_punta.txt`, `x8_antes.txt`).

## No comprobado en
iPhone, Safari, visor de claude.ai. Tampoco en un teclado real de iPhone o Android: la composición la simulé con CDP, solo en Chromium. El WebKit de Playwright en Linux no es Safari. Tampoco en Netlify ni en la rama `beta-prueba` (no subí nada).

## Cómo llegué aquí
- **Supuse:**
  - que «lo guardado nunca cambia por abrir y cerrar un campo» vale para todos los campos que la app llena con un dato y vuelve a leer al guardar, no solo los dos que vio el adversario. Busqué los demás leyendo cada lugar que guarda (Lo básico, el paso 3 y la hoja de la cuota también fallaban);
  - que la tasa de Armá tu plan (fuera de M) entra en «tenga los decimales que tenga».
- **Pesé más:**
  - lo que dice el motor por encima de lo que dice la pantalla. Para H6 la referencia fue `simulate` con `hits` (que `mathcheck` comprueba con otro modelo: 0 diferencias en 8,226 meses). Por eso cambié tres controles de `v760b.py` que fijaban el texto falso, y lo dije en un commit aparte;
  - la regla 12 aprobada (`num`/`numS` iguales) por encima de un arreglo más general dentro de `num()`.
- **Dudas:**
  - H6a cambia el paso 5 también en casos que nadie reportó: la tarjeta que queda en cero y después solo hay cuotas (antes «pasan a Ropa», ahora sin esa mitad). Es la misma falsedad y el encargo dice «escondé esa segunda mitad», pero Wilmer no lo vio con foto;
  - el 20 px y «Tu plan empieza por Faltan de anotar» se ven distinto y no pasaron por el spec;
  - el selector de vecino del 20 px es frágil (punto 11 de la revisión).
- **Sesgos:**
  - escribí las pruebas y los arreglos yo (regla 12: no es independiente). Para compensar, partí de los guiones del adversario, vi fallar cada caso con b4fff4e, usé mutantes (tema, navegación vieja, error inyectado) y pasé el diff por una revisión de código. **No pasó por el agente `revisor-entrega`**: desde aquí no tengo cómo lanzarlo, y queda pendiente antes de mostrarle algo a Wilmer;
  - tiendo a ensanchar el arreglo («ya que estoy»). Lo frené en lo de sin cuotas y en `cuoNext`, que dejé anotados.
- **Skills:**
  - usé `code-review` (nivel medio) para revisar el diff;
  - no aplicaban los de páginas, documentos, gráficos ni hojas de cálculo: el entregable es código y este informe en el scratchpad.
