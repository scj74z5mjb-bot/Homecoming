# v760test.py · pruebas de v7.60

> Nota al copiar al repo: esta guía y `v760-CRITICA.md` llegaron tal cual de quien escribió y revisó las pruebas. Las rutas `critica/chg/t.py`, `base/app` y `../validacion/` que mencionan viven fuera del repo; la página mínima de `change` está en `pruebas/v760-chg/` (`python pruebas/v760-chg/t.py`). La prueba corre contra `../app`; con un argumento (`python v760test.py carpeta-de-la-app`) corre contra otra copia.

Escritas desde el spec por quien NO construye (regla 12). El constructor las corre, las ve fallar y arregla la app hasta que pasen. **Si cree que una prueba está mal, lo dice y se discute; no se relaja un `assert` en silencio.**

**Revisada por una crítica independiente (8 oct): ver `CRITICA.md`** (qué se agregó, qué se corrigió, qué queda abierto). Lo que cambió esa revisión está marcado «(crítica)» en el código y en las filas de abajo. Antes de la revisión: 18 casos (`critica/v760test_orig.py`).

Alcance (tarea del 8 oct): **M** (6l M + 6l S «Arreglos», P8 b) · **«Decidido en el cierre de v7.59»**: A, C y `.btn` con `text-align:center` · caché `homecoming-v7.60`. **No entra** U3–U6 (no hay prueba de ellos).

## Cómo se corre

```
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
python v760test.py [carpeta-de-la-app]       # sin argumento: ../app; si no existe, base/app junto a este archivo
SOLO=m-04,a-01 python v760test.py            # casos cuyo id o nombre contiene el texto
MOTORES=chromium python v760test.py          # por defecto chromium y webkit (los de pantalla corren en los dos)
MAX=100 python v760test.py                   # muestra todas las diferencias (por defecto 6 por caso)
LISTAR=1 python v760test.py                  # lista los casos
```

Reloj fijo (3 oct 2026, 10:00), puertos al azar entre 20000 y 60000, un navegador a la vez. Sale con código 1 si algo FALLA o se CAE. **EXCEPCION es un defecto de la prueba, no de la app**: avisar. Cada caso imprime `PASA`, `FALLA` o `EXCEPCION`, cuántas comprobaciones hizo y, si falla, qué leyó y qué esperaba.

Todos los casos de pantalla corren en ES y EN, a 320 y 390 (algunos también de noche) y en Chromium y WebKit de Playwright. Duración contra la base: unos 22 minutos con los dos motores (1301 s contra la base, 1276 s con el prototipo); Chromium solo, unos 10; WebKit, unos 11.

## Los 20 casos (uno o más por punto del alcance)

| Caso | Punto del spec | Qué lee (y falla en la base porque lee otra cosa) |
|---|---|---|
| m-01 | 6l M 1 y 3, bienvenida | escribir 520000 / 40000 / 1450000 en las 3 preguntas: «5,200», «52,000», «520,000» tecla a tecla; `inputmode` `decimal` (hoy `numeric`); el borrador guarda el número; «Atrás» y recargar traen «520,000» |
| m-02 | 6l M 1 y 3, todos los campos | 28 campos de monto (hojas, Ajustes, Armá tu plan pasos 1/2/3/5, Tu plata): 1234567 tecla a tecla da `1,234,567` y `inputmode` `decimal`. **Mismos casos con los campos que M deja fuera** (tasa, día de pago, cuotas que faltan, horas, % de aumento): quedan sin coma y con su teclado de hoy. `presupuesto.html` sin cambios (sha256 de la base) |
| m-03 | 6l M 2 y 3, decimales | «1500.50» → `1,500.50` tecla a tecla (con `1,500.` en medio); «1500» no agrega «.00»; la coma tocada es el decimal; con dólares el tercer decimal no entra |
| m-04 | 6l S P8 b | en colones «520.000» y «520,000» → `520,000`; «1,500» → 1500; «2.500.000» → `2,500,000`; «1,50» sigue decimal (1.5) y un 0 después da `1,500`. En dólares «1,50» y un 0 sigue en 1.5 (ejemplo literal de 6l M 3) |
| m-05 | 6l M «Borrar el punto borra los decimales» | `1,500.50` con el cursor después del punto + Borrar → `1,500` (no `150,050`); Suprimir antes del punto igual; borrar un decimal solo quita ese número |
| m-06 | 6l M «el cursor no salta» | posiciones exactas de `selectionStart` al escribir y borrar en medio de `1,234` (aparece y desaparece una coma), al principio y al final; **(crítica)** Borrar justo después de una coma no se traba (en `1,\|298,734`, a lo sumo en 2 pulsaciones el `1` se fue y el cursor quedó al principio) |
| m-07 | 6l M «misma forma al abrir… no cuenta como cambio» (v7.43) | cada campo trae `620,000`, `edited()` falso al abrir, al enfocar y salir, y al escribir un 7 y borrarlo; lo que llega de otro teléfono no se pisa; «Atrás» en Ajustes sin tocar no pregunta; «Ya pagué» trae el interés como `18,600` (spec 6l U2) y baja a `15,000` sin contar como escrito; Armá tu plan trae con coma lo que llena por código (tocar una deuda ya anotada, «lo de más» y el ahorro prellenados) |
| m-08 | 6l M «lo pegado, dictado o sugerido se lee entero» | texto que entra de un golpe: `num()` lo lee entero («1.5000» es 1.5, no 15,000) y el campo lo muestra con coma; **(crítica)** también con invisibles de WhatsApp y Android (U+200E, U+202A/202C, espacio duro: v7.51 V750-3) y con **Ctrl+V de verdad** (`insertFromPaste`, sin `data`; solo Chromium) |
| m-09 | 6l M (lo que se guarda es el número) | bienvenida, deuda nueva con `1234567.5`, «Ya pagué» con Deshacer exacto y Armá tu plan, todo tecla a tecla: lo guardado es exacto y cada campo se ve con su coma |
| m-10 | 6l M 2 y «no en datos guardados ni archivos» | céntimos guardados (100000.75, 20000.5, 1234.5) siguen exactos tras recorrer la app, abrir y guardar sin tocar, restaurar un archivo, cambiar solo el pago, pagar y Deshacer, recargar; el campo los muestra con coma y las pantallas siguen sin decimales («₡100,001») |
| m-11 | 6l M, riesgos («320 px y de noche») | en inglés, 320 px, de noche: coma al escribir, los de «fuera» sin coma, un número de 12 cifras no saca el campo de la pantalla ni agranda el ancho de la página; **(crítica)** 25 cifras: sin «e+», NaN ni redondeo de coma flotante (V750-4) |
| m-12 **(crítica)** | 6l M «misma forma» (spec l. 876 y 1077) + CLAUDE.md «tocar el tema o recargar…» | cuando la app **redibuja** un campo ya escrito conserva la coma: aguinaldo al salir del campo (`change` → guarda → `render`), Siguiente y Atrás en Armá tu plan, tema en el armado, idioma y tema en la bienvenida. **En WebKit, si `input` reescribe el `value`, el `change` de salir del campo no se dispara** (comprobado con una página mínima, `critica/chg/t.py`): el aguinaldo dejaría de guardarse en Safari |
| a-01 | cierre v7.59 · A (la frase de Deudas) | con solo compras a cuotas y plata de más: «Pagás ₡100,000 al mes: ₡30,000 más que tus pagos.» **sin** «Eso de más va a una sola deuda a la vez»; con una cuota: «…más que tu cuota.» sin «baja tu deuda más rápido»; EN igual. Controles: tarjeta + cuota, préstamo al 0 % + cuotas una tarjeta sola y **(crítica) «Faltan de anotar» + cuotas** conservan su frase; **(crítica)** una tarjeta ya pagada (saldo 0) + cuotas cuenta como «solo cuotas» |
| a-02 | cierre v7.59 · A («Cuál va primero») | con solo cuotas y plata de más no sale «Cuál va primero» ni los dos botones; con tarjeta + cuota, o con «Faltan de anotar» + cuotas, sí; **(crítica)** también se esconde con una tarjeta ya pagada |
| a-02b | cierre v7.59 · A, **versión recomendada de CIERRE.md** | tampoco «¿Por qué este orden?»; «Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.» se queda |
| a-03 | cierre v7.59 · A (Armá tu plan) | con solo cuotas ningún paso muestra el campo de «lo de más» ni «¿Cuánto más podés pagar…?», ni hacia delante, ni con «Atrás», ni por el «Cambiar» del paso 5; llega al paso 5. Controles: tarjeta + cuota y «Faltan de anotar» + cuotas sí preguntan en el paso 2. **(crítica)** Se agregó una cuota sola y una tarjeta ya pagada + cuotas. La rama del «Cambiar» del paso 5 buscaba `wiz-to-pay`, que ninguna plantilla pinta (**comprobación vacía**, no podía fallar): ahora toca el `wiz-more5` real y exige que no lleve al paso 2 ni muestre la pregunta |
| a-03b **(crítica)** | cierre v7.59 · A (Armá tu plan de una persona nueva) | nada guardado, plan sin hacer, la primera deuda es una compra a cuotas: el paso 1 va al 3 (no pregunta), «Atrás» del 3 vuelve al 1, el plan se termina y se guarda; con una tarjeta sí pregunta. Atrapa la implementación que mira solo `S.debts` (vacío) y no las deudas del borrador |
| c-01 | cierre v7.59 · C | `#planOrder` es exactamente «Primero Prestamo, la más pequeña. Ninguna cobra intereses.» / «First Prestamo, the smallest. None charge interest.» (préstamo chico o grande, con 1 o 2 cuotas, con o sin plata de más; el nombre va con `esc()`). Controles: tarjeta al 36 %, préstamo al 10 % y dos préstamos al 0 % sin cuotas conservan su frase |
| b-01 | cierre v7.59 · `.btn` | `text-align` calculado `center` en todos los `.btn` de las 4 pestañas, 6 hojas, Ajustes y todos los pasos de Armá tu plan; un botón de varias líneas (uno de prueba y «Revisar mi plan paso a paso» a 320) deja cada línea centrada (desvío ≤ 1,5 px) |
| s-01 | regla 3 | `sw.js` dice `homecoming-v7.60` y un solo `const CACHE` (solo Chromium: lee el archivo) |

(19 de los 20 corren en los dos motores; s-01 solo lee `sw.js`. Ctrl+V de m-08 solo en Chromium.)

## Contra la base (proto/v760 @ 46f5f1d, v7.59)

Salida completa: `corrida_base.txt` (la del autor, 18 casos) y `critica/final_base.txt` (archivo final, 20 casos). Con el archivo final: **`{'FALLA': 39}`, cero PASA, cero EXCEPCION** (20 casos en Chromium + 19 en WebKit, 1301 s). Todo falla por valor: los campos leen `520000` donde se espera `520,000`, la frase de Deudas trae «Eso de más va a una sola deuda…», Armá tu plan pasa por el paso 2, `#planOrder` termina en «Queda en cero en…», `sw.js` dice `v7.59`. Fallas / comprobaciones por caso:

| Caso | Chromium | WebKit | Primera diferencia que ve |
|---|---|---|---|
| m-01 | FALLA 18/30 | FALLA 18/30 | es/390/light · paso 2 · el campo después de cada tecla: obtuve '5\|52\|520\|5200\|52000\|520000', esperaba '5\|52\|520\|5,200\|52,000\|520,000' |
| m-02 | FALLA 32/108 | FALLA 32/108 | es/390/light · Ya pagué · total · después de cada tecla: obtuve '1\|12\|123\|1234\|12345\|123456\|1234567', esperaba '1\|12\|123\|1,234\|12,345\|123,456\|1,234,567' |
| m-03 | FALLA 14/18 | FALLA 14/18 | hoja · ₡ · 1500.50 tecla a tecla: obtuve '1\|15\|150\|1500\|1500.\|1500.5\|1500.50', esperaba '1\|15\|150\|1,500\|1,500.\|1,500.5\|1,500.50' |
| m-04 | FALLA 8/28 | FALLA 8/28 | hoja · ₡ · «520.000» queda: obtuve '520.000', esperaba '520,000' |
| m-05 | FALLA 16/16 | FALLA 16/16 | hoja · ₡ · el campo antes de borrar: obtuve '1500.50', esperaba '1,500.50' |
| m-06 | FALLA 20/20 | FALLA 20/20 | hoja · base: obtuve '1234', esperaba '1,234' |
| m-07 | FALLA 52/100 | FALLA 52/100 | es/390/light · Ya pagué · total · trae la misma forma al abrir: obtuve '140000', esperaba '140,000' |
| m-08 | FALLA 26/60 | FALLA 18/42 | hoja · pegar «'520000'» · el campo se ve: obtuve '520000', esperaba '520,000' |
| m-09 | FALLA 8/21 | FALLA 8/21 | bienvenida · deuda · se ve: obtuve '400000', esperaba '400,000' |
| m-10 | FALLA 3/17 | FALLA 3/17 | hoja de la deuda · el saldo y el pago con céntimos se ven con su coma: obtuve ['100000.75', '20000.5'], esperaba ['100,000.75', '20,000.5'] |
| m-11 | FALLA 9/31 | FALLA 9/31 | en/320/dark · Ya pagué · total · después de cada tecla: obtuve '1\|12\|123\|1234\|12345\|123456\|1234567', esperaba '1\|12\|123\|1,234\|12,345\|123,456\|1,234,567' |
| m-12 | FALLA 6/11 | FALLA 6/11 | es/390/light · aguinaldo · al salir del campo la app guarda y redibuja: sigue «1,234,567»: obtuve ['1234567', 1234567], esperaba ['1,234,567', 1234567] |
| a-01 | FALLA 12/52 | FALLA 12/52 | es/390 · dos cuotas · lo que ya no es cierto: aparece 'Eso de más va a una sola deuda a la vez' en 'TU PLAN ₡100,000 al mes, a tus deudas Tus pagos ₡70,000 Lo de más ₡30,000 Al mes, en total ₡100,000 Pagás ₡100,000 al mes: ₡30,000 |
| a-02 | FALLA 36/64 | FALLA 36/64 | es/390 · dos cuotas · no sale «cuál va primero» (visto: 'TU PLAN ₡100,000 al mes, a tus deudas Tus pagos ₡70,000 Lo de más ₡30,000 Al mes, en total ₡100,000 Pagás ₡100,000 al mes: ₡30,000 más que tus pagos. Eso de más va a una sol |
| a-02b | FALLA 2/6 | FALLA 2/6 | es · dos cuotas · no sale la puerta de “por qué este orden”: obtuve 1, esperaba 0 |
| a-03 | FALLA 24/72 | FALLA 24/72 | es/390 · solo cuotas · en ningún paso hubo campo de “lo de más” (#wBudget): obtuve [2], esperaba [] |
| a-03b | FALLA 4/16 | FALLA 4/16 | es/390 · nueva · solo una cuota · del paso 1 se pasa al 3: obtuve 2, esperaba 3 |
| c-01 | FALLA 20/44 | FALLA 20/44 | es/390 · préstamo chico + 2 cuotas · la frase de Tu plan: obtuve 'Primero Prestamo, la más pequeña. Queda en cero en 1 mes.', esperaba 'Primero Prestamo, la más pequeña. Ninguna cobra intereses.' |
| b-01 | FALLA 10/20 | FALLA 12/20 | es/320 · botones .btn que no tienen text-align:center: obtuve ['today: «Ya pagué» = left', 'today: «» = left', 'today: «» = left', 'debts: «Cambiar mi pago» = left', 'debts: «¿Y si…?» = left', 'debts: «Revisar mi plan paso a paso» |
| s-01 | FALLA 1/1 | — | sw.js · el nombre del caché: obtuve ['homecoming-v7.59'], esperaba ['homecoming-v7.60'] |

Con la versión original de las pruebas (18 casos, Chromium, 472 s) la crítica reprodujo 18 FALLA por valor. Los controles que no fallan en la base (campos de «fuera», tarjeta + cuota, «Faltan de anotar» + cuotas, tarjeta al 36 %, Guardar sin tocar) están dentro de los mismos casos.

## Lo que el spec no dice y estas pruebas suponen (confirmar o discutir ANTES de construir)

1. **Forma en pantalla:** coma para miles, punto para decimales, sin símbolo, nunca «.00» (los ejemplos literales de 6l M: «520,000», «1,500.50»). Un decimal tocado con coma no se exige con punto: solo que `num()` lo lea (1500.5) y que el campo tenga un único separador decimal.
2. **P8 b solo en colones.** Tres números después del punto o la coma son miles (m-04). **En dólares** (`$`) sigue 6l M 3: decimal con dos cifras, el tercero no entra («1.50» y un 0 queda 1.50). Lo dice la tarea, no el spec; para € / £ / MX$ no hay prueba.
3. **«2.500.000» → `2,500,000`** se deriva de aplicar P8 b dos veces; el spec solo da «520.000».
4. **«520.00» sigue siendo decimal** (520) hasta el tercer número; recién ahí pasan a ser miles.
5. **Lo pegado se muestra con coma** (m-08, `520000` → `520,000`). El spec dice «se lee entero, como hoy (`num()`)». Se exige la coma por «misma forma»; si el constructor decide dejar lo pegado como llegó, que lo diga y se quita solo esa comprobación (la lectura con `num()` queda).
6. **«Borrar el punto borra los decimales»:** `1,500.50`, cursor después del punto, Borrar → `1,500`; cursor antes, Suprimir → `1,500`.
7. **Fuera de M (por «tasas, cuotas que faltan, días, horas»):** `dApr`, `wApr`, `dDue`, `wDue`, `dLeft`, `wLeft`, `sHrs`, `sPay` y el % de «Si me aumentan» de ¿Y si…? (`wAmt` con el chip «aumento»: es un porcentaje; **derivado**, no está nombrado en M). Su `inputmode` queda como hoy.
8. **A:** el spec decide tres cosas (frase cierta, sin «Cuál va primero», Armá tu plan no pregunta). **No se prueba**: el texto nuevo del paso 2 («Tus cuotas se terminan solas», que CIERRE.md dice que Wilmer tiene que aprobar y el spec no trae), el número de paso al que pasa Armá tu plan, qué dice el paso 5 en la fila «Lo de más», ni el caso de solo cuotas **sin** plata de más. a-02b usa lo recomendado en CIERRE.md («¿Por qué este orden?» también se esconde); si Wilmer decidió solo «Cuál va primero», a-02b se quita. Con solo cuotas «Tus compras a cuotas no cobran intereses…» se queda (la prueba e8-03 de v759test ya lo exige con 2 cuotas y ₡200,000).
9. **C:** solo un préstamo (`type:'loan'`) al 0 % con compras a cuotas; igualdad exacta de `#planOrder`. No se prueba tarjeta al 0 %, el camino avalancha, ni dos préstamos al 0 % con cuotas.
10. **«Escondido»** se lee como no visible (`offsetParent`/`innerText`), no como ausente del DOM.
11. **El ancho de la página** se compara contra el que ya tenía la pantalla (el WebKit de Playwright desborda 18 px en la bienvenida a 320 con la base; no es de v7.60), no contra cero.

12. **(crítica) a-02b** sale de `CIERRE.md` A1, no de la línea 1222 del spec («se esconde “Cuál va primero”»): si Wilmer eligió solo eso, se quita esa aserción. «Tus compras a cuotas no cobran intereses…» se queda por `v759test` e8-03.
13. **(crítica) Suprimir** (m-05, forward delete) es una extensión: el iPhone no tiene esa tecla. Se deja porque cuesta poco; es la aserción más débil de M (el mutante `solo_borrar_atras` falla solo ahí).
14. **(crítica) € / £ / MX$**: el spec no dice si P8 b aplica. Las pruebas fijan colones y dólares; el constructor decide el resto y lo anota como regla que salió al construir.
15. **(crítica) No se prueba**: `1500.505` en colones (4 cifras antes del punto, 3 después), el placeholder de «Lo de más» (`#wMore5`, sale pelado), la fila «Lo de más · Cambiar» del paso 5 con solo cuotas (el spec no dice si se queda), ni los botones «Usar», «Máximo» y «0», que escriben el campo por código.

## No comprobado (y no se puede aquí)

iPhone real: el cursor al reescribir el campo (el riesgo que nombra 6l M 4), qué tecla de coma o punto sale con el teclado `decimal` según la región, y el dictado. Safari instalado. **El `change` que WebKit no dispara cuando `input` reescribió el valor** (m-12) se comprobó en el WebKit de Playwright, no en Safari. Estas pruebas corren en Chromium y WebKit de Playwright; **«no comprobado en iPhone»**.

## Pruebas que ya existen y M deja desactualizadas (ponerlas al día en el mismo commit que M)

Leen el **texto** de un campo de monto y esperan los dígitos pelados (o su `inputmode`): `onbtest.py` (back_keeps_value), `journey.py` (typed_value_kept, wiz_budget_kept), `primerusotest.py` (idioma_toque), `hoytest.py` (wiz_edit_filled: `+$('wBal').value` daría NaN con comas), `wiztest.py` (budget_default), `qtest.py` (campo de `wBudget`), `v729test.py` (p2_prefill_more, p2_zero_button), `v734test.py` (back_keeps_value), `cambiartest.py` (`wMore5` valor y `inputmode`, `onbIn` «4200000»), `campostest.py` (`wBal`), `cuotastest.py` (`wMin`, `dMin`), `syncfix.py` (`wBal === '123456'`), `lista6l/l31.py`, `tui/u04.py` (`sSal`), `v751/r2-08.py`, `v751/r7-01.py`, `v751/r7-04.py` y `v751/v750-4.py` (compara el valor de cada campo y su `inputmode`); **(crítica) y tres que la lista no traía**: `v751/r2-03.py` (`fill('#pTotal','12345')` y espera `'12345'`), `v751/en-01-t4.py` (espera `onbIn` `'300000'` tras volver a dibujar) y **`v751/v750-3.py`, que exige que el campo conserve el U+200E pegado (`assert LRM in campo`): con M el campo no puede conservarlo; hay que leer con `num()` y comprobar que no se divide entre mil**. La lista no es exhaustiva: la suite completa dirá el resto. Para leer el número se usa `num('id')`, como pide el spec (6l U2).

Con A, además: `v759test.py` e8-03 y e8-04 miran `#planCard` con solo cuotas / tarjeta + cuotas (la frase T9 se queda; lo que se esconde es «Cuál va primero»).

## Cómo se comprobó que estas pruebas pueden fallar y pueden pasar (regla 12)

- **Fallan con la base** (ver arriba), por valor, en los dos motores.
- **Pasan con un prototipo desechable** (`../validacion/ref/`, lo mínimo de M, A, C, `.btn` y caché hecho a mano sobre una copia de la base; se rehace con `python ../validacion/ref_patch.py`). **No es la implementación de v7.60** y no se debe copiar: solo prueba que ningún caso exige algo imposible o contradictorio. Con el archivo final: **39 de 39 PASA** (20 Chromium + 19 WebKit, 1276 s). Las corridas del autor encontraron tres defectos de las pruebas (m-03 con dólares, desborde absoluto en WebKit, forma del decimal con coma); la crítica, uno más: el prototipo no guardaba el aguinaldo en WebKit (m-12 lo vio) y se parchó en `ref_m.js`.
- **Cada caso detecta su mutación.** Las del autor (`../validacion/mutantes_resumen.txt`, 18 mutantes) se volvieron a correr con el archivo final. La crítica agregó 14 (`../validacion/mutantes_critica_resumen.txt`): A cuenta tarjetas pagadas (Deudas y Armá tu plan), A ignora «Faltan de anotar» (los dos), A solo con 2 o más cuotas, Armá tu plan mira solo las deudas guardadas, Borrar tras la coma se traba, no atiende `insertFromPaste`, los invisibles envenenan la lectura, se formatea el % de aumento, solo Borrar y no Suprimir, formatea con `Number()` (25 cifras), y dos implementaciones **válidas** pero asíncronas (`requestAnimationFrame` y 50 ms) que **no** deben fallar. Detalle en `CRITICA.md` §5 y §6.
- Un caso que pasaría con cualquier implementación **no hay**; una *comprobación* sí había (la rama `wiz-to-pay` de a-03) y se reparó. Los controles van en la misma corrida y cada uno tiene su mutación.

**Nota del 8 oct (commit 9f72bc7, «M (P8 b): tres números después del punto o la coma son miles en todas las monedas, no solo en colones»):** lo de arriba que dice que P8 b vale solo en colones (el punto 2 de «Lo que el spec no dice» y la fila m-04) quedó viejo: P8 b cambió a **todas las monedas**. Wilmer lo aclaró el 8 oct (spec, «Decidido en el cierre de v7.60», punto 5): su respuesta P8 b no distingue moneda, y la restricción a colones salió del guion de v7.60, no de una decisión suya. Ahora, en dólares también, tres números después del punto o la coma son miles («1,500» es 1,500 y no 1.50), y `v760test.py` m-03 y m-04 cambiaron a eso. Un campo que ya trae céntimos cuando se toca sigue con el punto como decimal (regla 3 de M, que se corrigió después: `v760b.py`, casos r3-*). Lo anterior se deja como estaba, para que se vea qué se supuso y qué cambió.
