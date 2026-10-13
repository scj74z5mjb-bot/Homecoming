# CRITICA · `v760test.py` (revisión independiente, 8 oct 2026)

Quién: un crítico que no escribió las pruebas ni va a construir. Qué miré: `v760test.py` (18 casos al empezar), `LEEME.md`, `corrida_base.txt`, `validacion/` (prototipo + 18 mutantes), el spec (`/home/user/Homecoming/docs/HOMECOMING-v7-SPEC.md`, que en `proto/v760` es más viejo: lo leí de la rama de trabajo), `docs/investigacion/2026-10-08/v759/CIERRE.md`, la base (`pruebas/base/app` = `46f5f1d`, mismo md5 que `git show 46f5f1d:app/index.html`).

Lo que cambié (todo marcado «(crítica)» en el código; el original queda en `critica/v760test_orig.py` (en esta carpeta)): **18 casos pasan a 20** (+m-12, +a-03b), siete casos reforzados (m-06, m-08, m-11, a-01, a-02, a-03), una comprobación vacía reparada, esperas que se asientan, `LEEME.md` al día (tenía seis `()` dañados) y el parche del aguinaldo en el prototipo (`validacion/ref_m.js`; copia del original en `ref_m_orig.js`). Ninguna aserción se relajó.

## 1. Veredicto

Las pruebas eran buenas y no se bajó nada. Tenían seis huecos reales (una implementación equivocada podía saltárselos), una comprobación que nunca podía fallar y esperas fijas que fallan con una implementación válida pero un poco lenta. El hallazgo que más pesa: **en WebKit, si `input` reescribe el valor, `change` no se dispara al salir del campo, y el aguinaldo se guarda con `change`** (§7). Todo está arreglado y cada arreglo se vio fallar con una versión equivocada (§5).

Con el archivo final: **prototipo 39/39 PASA** (20 Chromium + 19 WebKit, 1276 s); **base v7.59: 39 FALLA, 0 PASA, 0 EXCEPCION** (1301 s). Las 18 mutaciones del autor y las 14 mías se detectan en el caso que les toca (§5).

## 2. Contra la base: por valor

Reproducido por mi cuenta con el archivo original (Chromium, 472 s): 18 FALLA, 0 PASA, 0 EXCEPCION; cada falla lee un valor distinto del esperado (no una excepción). Con el archivo final (20 casos, Chromium y WebKit): 39 FALLA por valor, ninguna excepción (`critica/final_base.txt`).

## 3. Cada aserción contra el spec

Líneas de `docs/HOMECOMING-v7-SPEC.md`: **M** 873 (coma de miles), 874 (decimales, sin «.00», tasas no cambian), 875 (teclado decimal; la coma o el punto que tocás es el decimal, dos números como máximo), 876 (riesgos: cursor, `edited()`), resumen 1071–1078; **P8 b** 1004; **cierre v7.59** 1222; **orden de construcción** 1887; U2 «18,600» 1381. `CIERRE.md` = `docs/investigacion/2026-10-08/v759/CIERRE.md`.

| Caso | Qué exige | Spec | ¿Dice eso el spec? |
|---|---|---|---|
| m-01 | coma tecla a tecla en las 3 preguntas; `inputmode=decimal`; el borrador guarda el número; «Atrás» y recargar traen la misma forma | 873, 875, 876 | Sí. «El borrador guarda el número» y «Atrás/recargar» son consecuencia de «misma forma» (876) |
| m-02 | los 28 campos de monto pasan a coma y `decimal`; los de fuera no cambian; `presupuesto.html` igual | 875 («esos campos pasan a decimal»), 1078 («Fuera: tasas, cuotas que faltan, días, horas y el presupuesto aparte») | Sí. El **% de aumento** de ¿Y si…? (`wAmt` en modo aumento) es **derivado**: es un porcentaje, M no lo nombra |
| m-03 | `1500.50` → `1,500.50`; no agrega «.00»; la coma tocada es decimal; en dólares el 3.er decimal no entra | 874, 875, 1073 | Sí |
| m-04 | en colones `520.000`, `520,000`, `1,500`, `2.500.000` son miles; `1,50`+`0` → 1,500; en dólares `1,50`+`0` sigue en 1.5 | 1004 (P8 b), 875 | Colones: sí. **Dólares: lo dice la tarea, no el spec.** `2.500.000` y «520.00 sigue decimal» son derivados |
| m-05 | Borrar tras el punto, y Suprimir antes, deja `1,500` | 1076 | Borrar: sí. **Suprimir es una extensión**: el iPhone no tiene tecla Suprimir (ver §8) |
| m-06 | `selectionStart` exacto al escribir y borrar en medio de `1,234`; Borrar tras una coma no se traba | 876, 1076 | Sí («el cursor no salta»). Las posiciones son la definición natural (cifras antes del cursor) |
| m-07 | cada campo trae la misma forma al abrir; `edited()` falso; lo de otro teléfono no se pisa; «Ya pagué» trae `18,600` | 876, 1077, 1381 | Sí |
| m-08 | lo que entra de un golpe se lee entero con `num()`; **y el campo lo muestra con coma** | 1075 | `num()`: sí. **Mostrarlo con coma es suposición 5 del LEEME** (coherente con «misma forma») |
| m-09, m-10 | lo guardado es el número; céntimos y archivos exactos; las pantallas siguen sin decimales | 874, 1075; tarea («no en datos guardados ni archivos») | Sí |
| m-11 | EN, 320, noche; número largo no agranda la página | 876 («a 320 px y de noche») | Sí |
| m-12 (nuevo) | el campo conserva la coma cuando la app lo redibuja | 876, 1077 (derivado), CLAUDE.md «tocar el tema o recargar…» | Derivado de «misma forma» |
| a-01 | la frase de Deudas dice solo lo cierto; textos ES/EN exactos | 1222 (A), CIERRE A1 («con tus mismas palabras») | Sí; la redacción exacta es la de CIERRE |
| a-02 | sin «Cuál va primero» ni sus dos botones | 1222 | Sí |
| a-02b | sin «¿Por qué este orden?»; T9 se queda | **CIERRE A1, no 1222**; T9 por `v759test` e8-03 | **No está en el spec** (ver §8) |
| a-03, a-03b | Armá tu plan no pregunta «¿Cuánto más podés pagar?» | 1222 | Sí |
| c-01 | `#planOrder` exacto, ES y EN; el nombre con `esc()` | 1222 (C); CLAUDE.md regla 6 | Sí |
| b-01 | `.btn` con `text-align:center` | 1222 (D, última parte) | Sí |
| s-01 | `const CACHE='homecoming-v7.60'` | CLAUDE.md regla 3; 1887 | Sí |

## 4. Lo que faltaba (encontrado, agregado, visto fallar)

1. **Comprobación vacía en a-03.** El «Cambiar del paso 5» buscaba `[data-action=wiz-to-pay]`; **ninguna plantilla de la base lo pinta** (solo existe el manejador en el `switch`). La rama `else` hacía `o.si(..., True)`: no podía fallar. Ahora toca el `wiz-more5` que sí existe y exige que no lleve al paso 2 ni muestre la pregunta. Si el paso 5 no lo ofrece, queda dicho que el spec ni lo pide ni lo prohíbe.
2. **Armá tu plan de una persona nueva (a-03b).** a-03 solo abre «Revisar mi plan» con la deuda ya guardada. Una implementación que mire `S.debts` (vacío para quien arma el plan por primera vez) en vez de las deudas del borrador pasaba a-03 y seguía preguntando. Mutante `wiz_solo_guardadas`: a-03 PASA, a-03b FALLA.
3. **Dos bordes de «solo compras a cuotas».** (a) Una tarjeta ya pagada (saldo 0) no es una deuda que quede (6l S 8: «si solo quedan compras a cuotas»): la mayoría de las personas llegan a «solo cuotas» así. Mutantes `deudas_cuenta_pagadas` y `wiz_cuenta_pagadas` los atrapan. (b) «Faltan de anotar» sí recibe lo de más aunque haya cuotas (regla 2 de v7.59): con ella la frase de siempre y «Cuál va primero» se quedan. Mutantes `deudas_ignora_onb` y `wiz_ignora_onb`. También `a_solo_dos_cuotas` (A solo con 2 o más) y la cuota sola en a-03.
4. **Borrar justo después de una coma (m-06).** Una implementación que calcula el cursor por diferencia de largos y no salta la coma deja el cursor *después* de la coma y cada Borrar vuelve a borrar la coma: el campo no se puede vaciar hacia atrás. El m-06 original lo pasaba (mutante `borrar_coma_trabado`: original PASA, nuevo FALLA). No se exige cómo se resuelve (1 o 2 pulsaciones).
5. **Pegado (m-08).** (a) Con invisibles de WhatsApp/Android (U+200E, U+202A/202C, espacio duro): v7.51 V750-3 existe porque ya fallaron. Mutante `invisibles_envenenan`: original PASA, nuevo FALLA. (b) **Ctrl+V de verdad** (`insertFromPaste`, sin `data`; solo Chromium): `insert_text` no lo reproduce. Mutante `sin_insertFromPaste`: nuevo FALLA.
6. **El campo se redibuja (m-12).** El spec pide «misma forma» al abrir (876), pero un campo se vuelve a pintar también al volver con «Atrás», al cambiar tema o idioma y al guardar el aguinaldo. El prototipo lo resuelve con un observador global y no se ve; un constructor que formatea plantilla por plantilla puede olvidar una. En la base falla por valor en 6 sitios. **Hallazgo de WebKit** (§7).
7. **25 cifras (m-11).** V750-4 («1e+21», NaN) ya pasó una vez; formatear con `Number()` lo reabre. Ahora: sin «e+», NaN ni cifras cambiadas por redondeo.
8. **`LEEME.md` tenía un daño**: seis `()` (`num()`, `edited()`, `esc()`) quedaron como «`num(, 18 mutantes, todos detectados por su caso)`». Arreglado. Además faltaban en la lista de pruebas viejas que M rompe: `v751/r2-03.py` (`fill('#pTotal','12345')` y espera `'12345'`), `v751/en-01-t4.py` (`onbIn` `'300000'`) y **`v751/v750-3.py`, que exige que el campo conserve el U+200E pegado** (`assert LRM in campo`): con M el campo no puede conservarlo, hay que reescribir esa aserción (leer con `num()`).

## 5. Dos implementaciones equivocadas por punto: ¿se atrapan?

«Corrido» = lo armé y lo corrí; «análisis» = lo razoné leyendo la prueba.

| Punto | Equivocada 1 | Equivocada 2 | Atrapadas por |
|---|---|---|---|
| Coma de miles | formatea al salir del campo (blur) | `toLocaleString()` (en es-CR da `52 000` con espacio duro; lo comprobé con `node`) | m-01 tecla a tecla (análisis); el contexto ES usa `es-CR` a propósito |
| Decimales | `parseFloat`+`toLocaleString` pierde el punto de `1500.` | tres decimales en dólares / agrega «.00» | m-03 (corrido: `sin_tope_dec`, del autor) |
| Teclado | deja `numeric` | pasa a `decimal` también los días y las cuotas que faltan | m-01, m-02 (corridos: `sin_teclado_decimal`, `formatea_todo`) |
| P8 b | no existe | se aplica también a dólares, o solo con el punto, o solo una vez (`2.500.000`) | m-04 (corrido: `sin_p8b`; los otros: análisis) |
| Pegar | lo trata como tecla suelta | no atiende `insertFromPaste`; los invisibles de WhatsApp envenenan la lectura | m-08 (corridos: `pegar_como_tecla`, `sin_insertFromPaste`, `invisibles_envenenan`; con el m-08 original los dos últimos **pasaban**) |
| Borrar el punto | no borra decimales | solo con Borrar, no con Suprimir | m-05 (corridos: `sin_borrar_punto`, `solo_borrar_atras`) |
| Cursor | salta al final | queda detrás de la coma al borrar y no se puede vaciar hacia atrás | m-06 (corridos: `cursor_salta`, `borrar_coma_trabado`; con el m-06 original el segundo **pasaba**) |
| Misma forma al abrir | `value` formateado, `defaultValue` pelado | formatea al abrir pero no al redibujar (Atrás, tema, idioma, aguinaldo) | m-07 (corridos: `default_pelado`, `abre_pelado`); m-12 (falla en la base en los 6 sitios y en WebKit con el prototipo sin parchar) |
| Fuera de M | formatea tasas y días | formatea el % de aumento | m-02 (corridos: `formatea_todo`, `formatea_aumento`) |
| Cifras largas | formatea con `Number()` | recorta o redondea | m-11, 25 cifras (corrido: `formatea_con_Number`) |
| A, Deudas | cuenta tarjetas pagadas / ignora «Faltan de anotar» / solo con 2 o más cuotas | oculta los botones pero deja la puerta o la frase falsa | a-01, a-02, a-02b (corridos: `deudas_cuenta_pagadas`, `deudas_ignora_onb`, `a_solo_dos_cuotas`, `A_sin_orden`, `A_ancho`, `A_todo_sin`) |
| A, Armá tu plan | mira solo `S.debts` | cuenta tarjetas pagadas / ignora «Faltan de anotar» / no salta con «Atrás» | a-03, a-03b (corridos: `wiz_solo_guardadas`, `wiz_cuenta_pagadas`, `wiz_ignora_onb`, `A_sin_wizard`) |
| C | aplica también a tarjeta o préstamo con intereses | deja «Queda en cero en…» / no escapa el nombre | c-01 (corridos: `C_sin`, `C_ancho`; igualdad exacta y `esc()` en el caso) |
| `.btn` | solo `.btn.wide` | regla pisada por otra más específica | b-01 mide el estilo calculado en 4 pestañas, 6 hojas, Ajustes y los 5 pasos (corrido: `btn_sin`) |
| Caché | sin subir | dos `const CACHE` | s-01 (corrido: `sw_sin`) |
| **Válidas que no deben fallar** | reescribe en `requestAnimationFrame` | reescribe a los 50 ms | pasan m-01, m-03, m-04, m-05, m-06, m-08 y m-12 con el archivo final. Con el original, la de 50 ms fallaba en m-01, m-03, m-04 y m-06, y la de `requestAnimationFrame` en m-06 |

Resumen de corridas: `validacion/mutantes_resumen.txt` (18 del autor con el archivo final; ahora a-03b también ve las dos del paso 2) y `validacion/mutantes_critica_resumen.txt` (14 míos).

## 6. Fragilidad de tiempos

- **Esperas fijas de 40 y 60 ms** tras cada tecla. Una implementación válida que reescribe el campo en `setTimeout` (50 ms, sintética) hizo fallar el archivo original en m-01, m-03, m-04 y m-06 (el campo leído a medias); el archivo final pasa los siete casos de escritura (m-01, m-03, m-04, m-05, m-06, m-08, m-12). Ahora `sosiego()` espera a que valor y cursor se repitan en dos lecturas seguidas (no relaja nada: lee el mismo valor, ya quieto).
- **Dos Borrar sin pausa** en m-06 (`press; press`): una implementación válida que reescribe en `requestAnimationFrame` fallaba, y ninguna persona borra dos veces en el mismo milisegundo. Ahora una pulsación a la vez.
- **Arranque de la página**: 900 ms fijos para una página de 5 MB; con la máquina cargada podía caerse con `ReferenceError`. Ahora espera a que existan `S`, `render` y `num` (y después los 900 ms de antes).
- Prueba de estrés (4 procesos ocupados en los 4 núcleos; m-01, m-03, m-06, m-12 y a-03b en los dos motores contra el prototipo): **10 de 10 PASA** con el archivo final (167 s) y 6 de 6 con el original (66 s, sus tres casos de escritura). Con el prototipo síncrono las esperas fijas alcanzaban; lo que no alcanzaba era una implementación que reescribe después (arriba).
- Lo que sigue siendo fijo y se queda: 450–550 ms al navegar entre pasos y hojas (el render es síncrono; con «reducir movimiento» no hay animación que esperar).

## 7. Hallazgo: WebKit no dispara `change` si `input` reescribió el valor

Página mínima (`critica/chg/t.py`): un `<input>` cuyo manejador de `input` hace `e.value = coma(e.value)`. Teclear `1234` y salir del campo dispara `change` en Chromium y **no** en el WebKit de Playwright; sin reescribir, sí. El aguinaldo (`id="agui"`) se guarda con `document.addEventListener('change', …)`. Con M, **en Safari el aguinaldo dejaría de guardarse** si el constructor formatea con `.value = …` y no cambia ese manejador (guardar en `input`, o en `focusout`/`blur`). m-12 lo ve en WebKit; el prototipo lo tenía y quedó parcheado en `validacion/ref_m.js` (lanza el `change` al salir del campo). **No comprobado en un iPhone real**: es el motor de Safari, pero no el Safari instalado.

## 8. Lo que queda abierto (decide Wilmer o el constructor; las pruebas no lo fijan salvo donde se dice)

1. **a-02b** (sin «¿Por qué este orden?»): sale de CIERRE A1, no de la línea 1222. Si Wilmer eligió solo «Cuál va primero», se quita esa aserción. T9 («Tus compras a cuotas no cobran intereses…») se queda por `v759test` e8-03.
2. **Pegado con coma** (m-08): el spec dice «se lee entero»; mostrar `520,000` es suposición. Si el constructor deja lo pegado como llegó, se quita solo esa comprobación.
3. **Suprimir** (m-05): el iPhone no lo tiene; el spec dice «Borrar el punto». Se deja porque cuesta poco, pero es la aserción más débil de M.
4. **€, £ y MX$**: el spec no dice si P8 b aplica. Las pruebas fijan colones (P8 b) y dólares (decimal de 2 cifras). El constructor decide y lo anota como regla que salió al construir.
5. **`1500.505` en colones** (4 cifras antes del punto y 3 después) y similares: el spec no dice si son miles o si el tercer decimal no entra. No se prueba.
6. **Placeholder de «Lo de más»** (paso 5 de Armá tu plan, `#wMore5`): sale pelado (`30000`) y es el único placeholder numérico de la app. El spec habla del `value`. No se prueba; conviene mirarlo.
7. **Paso 5 con solo cuotas**: la fila «Lo de más ₡30,000 · Cambiar» sigue ahí en el prototipo. El spec no dice si se queda. Tampoco se prueba «Primero Zapatos, la más pequeña. Queda en cero en unos 3 meses.» (`#planOrder`) con solo cuotas, ni el texto nuevo del paso 2 de CIERRE A1.
8. **El spec se contradice en una línea:** la 1074 todavía dice ««520.000» por costumbre (P8, espera)» y la 1004 trae la decisión b de Wilmer (6 oct). Las pruebas siguen la 1004. Conviene corregir la 1074 al pegar la regla que salga al construir.
9. Los botones «Usar» (`wiz-use-need`), «Máximo» (`wiz-fund-max`) y «0» (`wiz-more-zero`) escriben el campo por código; no pude llegar a los dos primeros con un flujo normal. Un constructor que formatea plantilla por plantilla debe acordarse de ellos.

## 9. No comprobado

iPhone real (cursor, tecla de coma según la región, dictado, sugerencias de QuickType); Safari instalado; el visor de claude.ai. Las pruebas corren en el Chromium y el WebKit de Playwright.

**Nota del 8 oct (commit 9f72bc7, «M (P8 b): tres números después del punto o la coma son miles en todas las monedas, no solo en colones»):** lo de arriba que dice que P8 b vale solo en colones (la fila de m-04 en §3, «Dólares: lo dice la tarea, no el spec», y el punto 5 de §8, donde `1500.505` se dejó sin probar) quedó viejo: P8 b cambió a **todas las monedas**. Wilmer lo aclaró el 8 oct (spec, «Decidido en el cierre de v7.60», punto 5): su respuesta P8 b no distingue moneda, y la restricción a colones salió de la tarea que armó el guion de v7.60. Ahora, en dólares también, «1,500» es 1,500 y no 1.50, y `v760test.py` m-03 y m-04 cambiaron a eso. Lo que esta crítica dice del dólar fue cierto para la tarea de entonces y ya no lo es; no se borra para que se vea qué se supuso.
