# INFORME · v7.60 (rama `proto/v760`, base `proto/v759` @ 46f5f1d)

Worktree: `/home/user/Homecoming/.claude/worktrees/v760`. Todo con commit y push a `origin/proto/v760`. No toqué `main`, `claude/dreamy-faraday-wt46rh`, `proto/l-cambiar` ni `beta-prueba`; no abrí ningún `.xlsx`; no imprimí la línea `const WEBP=`; no hay nombres de modelos de IA en archivos (solo en los trailers de los commits). **El spec no se tocó** (vive en otra rama): las reglas de abajo se pegan en 6l S / 6l U.

**Trailers de los commits.** La tarea pedía `Co-Authored-By: el modelo grande`; los commits llevan `Co-Authored-By: el modelo rápido` (el modelo que los hizo, como dice la atribución de esta sesión) y la línea `Claude-Session` pedida. Si el guion necesita las líneas exactas de el modelo grande, hay que reescribirlas fuera de este trabajo.

## Commits (46f5f1d..HEAD)

| hash | qué |
|---|---|
| 525df29 | `v760test.py` (20 casos) + guía + crítica + página mínima de `change` (`pruebas/v760-*`), copiados sin cambiar aserciones; línea en CLAUDE.md. **Contra la base v7.59: 39 FALLA, 0 PASA, 0 EXCEPCION** (Chromium 20 + WebKit 19, 1317 s; salida en `build/v760test_base.txt`) |
| b7b0aad | **M** (6l M + 6l S P8 b): coma de miles al escribir en todos los campos de monto; pruebas viejas al día en el mismo commit |
| ebe21d5 | **A (Deudas):** solo compras a cuotas → solo la parte cierta de la frase, sin «Cuál va primero» ni «¿Por qué este orden?» |
| b17859e | **A (Armá tu plan):** con solo compras a cuotas no pregunta «¿Cuánto más podés pagar?» (1→3 y 3→1); `cuotastest` y `cazatest` al día |
| 17aadc4 | **C:** `plan_cuo_zero` «Primero {name}, la más pequeña. Ninguna cobra intereses.» / «First {name}, the smallest. None charge interest.»; `v727test` al día |
| 2fd982e | `.btn { text-align:center }` |
| ce8aa8b | caché `homecoming-v7.60` (`app/sw.js`), commit propio |
| e4c98d0 | `journey.py` al día con M (se me escapó en b7b0aad; ver errores) |

No entró: U3–U6 (no estaban en el alcance). `app/presupuesto.html` no cambia (sha256 verificado por `v760test` m-02). Claves nuevas: 3 por idioma (`plan_budget_cuo`, `plan_budget_cuo_one`, `plan_cuo_zero`); `invariantes` 877 → 880 = 880. `index.html` pesa +8,3 KB.

## Reglas que salieron al construir (para pegar en el spec; esperan el visto bueno de Wilmer)

**M**
1. El punto o la coma que se toca es el decimal, con dos números como máximo, y nunca se agrega «.00». Si ya hay decimal, o el signo partiría un número con más de dos cifras a su derecha, no hace nada.
2. **P8 b solo en colones** (₡): tres números después del punto o la coma son miles («520.000» y «2.500.000» quedan 520,000 y 2,500,000; «1,50» y un 0 queda 1,500). Con $, € , £ y MX$ el tercer decimal no entra («1,50» y un 0 sigue 1.50). Lo dice la tarea, no el spec; para €, £ y MX$ elegí lo más seguro (decimal con dos cifras).
3. Si el campo **abrió con céntimos** (un dato guardado como 100,000.75 en colones, por ejemplo después de cambiar el símbolo desde dólares), el punto sigue siendo decimal en ese campo; si no, un 5 al final lo volvería 100,000,755.
4. En colones, `1500.505` (cuatro cifras, punto, tres) queda 1,500,505: es lo que exige «2.500.000» → 2,500,000 de m-04, porque el campo ya puso la coma después de «2.500». Quien escriba así lo ve al instante.
5. Lo que entra de un golpe (pegar, dictar) se lee como `num()` (que no cambió): «1.234,56» queda 1,234.56; «1.5000» queda 1.50; «1.500» queda 1,500 **en todas las monedas** (así lo leía `num()` antes); los invisibles de WhatsApp y Android no llegan al campo (se leen igual).
6. Borrar el punto borra los decimales; Borrar o Suprimir sobre una coma de miles se lleva también el número de al lado (el cursor no se queda trabado). Solo con un `inputType` de borrado: escribir o pegar «18000» sobre «18,000» es otra cosa (ver errores).
7. **No se quitan los ceros de la izquierda**: un IBAN pegado con 20 dígitos tiene que seguir contando 20 (la prueba V750-5 y el tope de 20 dígitos de «Ya pagué»). Un punto que queda al final se quita al salir del campo.
8. El campo muestra el dato **completo, sin redondear** (400,000.125); «Guardar sin tocar» no lo cambia (v750-4). Lo que se escribe a mano sí tiene dos decimales como máximo.
9. **WebKit no dispara `change` al salir de un campo cuyo valor se reescribió en `input`** (comprobado con `pruebas/v760-chg/t.py` y con un mutante de la app: sin la línea, `m-12` falla en WebKit y el aguinaldo no se guarda). La app dispara `change` ella al salir si el valor cambió. En Safari real: no comprobado.
10. Lista de campos: `data-amt` en 23 ids (`onbIn`, `agui`, `pTotal`, `pInt`, `pIns`, `xAmt`, `dBal`, `dMin`, `dIns`, `bAmt`, `wAmt` en «plata de más» y «plata inesperada», `fAmt`, `yAmt`, `eEss`, `sSal`, `sEss`, `sFund`, `wBal`, `wMin`, `wIns`, `wBudget`, `wFund`, `wMore5`). Quedan fuera: tasa, día de pago, cuotas que faltan, horas, % de aumento. El `placeholder` de «Lo de más» (paso 5) también va con coma. `inputmode="decimal"` en todos los de monto.

**A**
11. «Solo compras a cuotas» = toda deuda con saldo es una compra a cuotas. Una tarjeta ya pagada (saldo 0) no cuenta; «Faltan de anotar» sí cuenta como deuda que recibe lo de más, así que con ella no cambia nada.
12. Se esconde el orden («Cuál va primero» y sus botones) aunque no haya plata de más: con solo cuotas el orden nunca cambia nada. La frase nueva solo sale con plata de más porque solo ahí existe.
13. **Se esconde también «¿Por qué este orden?»** Esto viene de la versión recomendada de `CIERRE.md` (A1), no de la decisión de Wilmer (que nombra solo «Cuál va primero»); `v760test` a-02b lo exige. Hay que preguntarle: si prefiere dejarla, se quita esa línea de a-02b y una condición.
14. En Armá tu plan el paso 5 no cambia: «Lo de más» y su «Cambiar» siguen (el «Cambiar» escribe en el mismo lugar, sin la pregunta). Un borrador que llegue al paso 2 con solo cuotas sigue de largo al 3.

**C**
15. La condición no mira el tipo: la única deuda con saldo que no es compra a cuotas, con tasa 0 y sin «No la sé», más una o más compras a cuotas con saldo. Una tarjeta al 0 % cuenta igual; el camino por la más cara (avalancha) da la misma frase (verificado en el navegador). Con tasa de verdad, «No la sé» o sin compras a cuotas, la frase de siempre se queda.

## Pruebas viejas que cambié (y por qué)

Todas chocaban con una forma o un texto aprobado; **ningún `assert` se relajó**, cambia el valor esperado (o se lee con `num()`).

- **Por M** (b7b0aad): `onbtest` (back_keeps_value), `hoytest` (wiz_edit_filled), `primerusotest` (idioma_toque, q3_aviso_tras_idioma), `qtest` (q17, q27), `v729test` (p2_prefill_more), `v734test` (back_keeps_value), `v758test` (p09), `cuotastest` (wiz_fill, b4_campos, termina_lentes, b4h_abre), `cambiartest` (c38), `lista6l/l31`, y de `v751`: `en-01-t4`, `r2-03`, `r7-01`, `r7-04`, `v750-3`, `v750-4`. `v750-3` ya no exige que el campo **guarde** el U+200E pegado (con M no puede): exige que el campo diga «950,000» / «150,000» y que el salario o el pago guardado sea el entero; la lectura de `num()` con invisibles sigue probándose en la misma prueba.
- **Por A** (b17859e): `cuotastest` (6d a y los cuatro casos de 6e que quedan en solo cuotas: del paso 1 al 3, sin «Pagando… terminás en…» del paso 2) y `cazatest` (el arnés esperaba el paso 2 siempre; ahora el modelo sabe cuándo no hay pregunta; mismas 756 comparaciones menos la que ya no existe).
- **Por C** (17aadc4): `v727test` «cuo_one_loan_at_0» esperaba «…Queda en cero en unos…»; ahora el texto aprobado.
- **journey.py** (e4c98d0): `typed_value_kept` espera «535,656».

## La suite completa (HEAD ce8aa8b, 45 programas de CLAUDE.md, Chromium y WebKit de Playwright donde la prueba los usa)

Corrida en una copia sin tocar (2 hilos, `build/suite.py`), salidas en `build/outFinal/`; la misma suite sobre v7.59 con sus propias pruebas en `build/outBase/`. **Leída así:** `rc` de cada programa y, para los que solo imprimen JSON, `diff` línea por línea entre la salida sobre v7.59 y sobre v7.60 (`build/cmp.py`). Las líneas distintas son solo: formas con coma («400,000»), `inputmode` decimal, las 3 claves nuevas, el caché, los tiempos, un 1 px de desplazamiento del título «TU MES» (la posición en el documento es la misma: 477 = 460+17 = 461+16), ids al azar y el paso 2 que ya no existe con solo cuotas.

- `v760test`: **39 PASA** (20 Chromium + 19 WebKit), 0 FALLA, 0 EXCEPCION, 1294 s.
- `v759test` 92 PASA; `v751test` 38 de 38; `mathcheck`, `modelosindependientes` (7 corridas), `cazatest` (80 escenarios, 0 diferencias), `invariantes` (880 = 880), `botonestest`, `margenestest`, `tourtest` y el resto: `rc=0`.
- **Dos programas con `rc=1`, ninguno nuevo:** `v758test` p20 (`ok_w7_d9_sin_reemplazar_pendiente`: lee el spec y es de W7, igual que sobre v7.59) y `tuitest` u15 (`ok_la_pagina_se_queda_donde_estaba_wk`, solo en WebKit). u15 **es inestable por tiempos**: sobre v7.59, a solas, falló 1 de 2 veces; sobre v7.60, a solas, pasó 3 de 3 (y a solas con solo M también pasó); falló en las dos corridas completas con 2 hilos de v7.60 (con solo M y final) y no en la de v7.59. No lo atribuyo a v7.60 pero tampoco puedo decir «pasa»: queda abierto.
- **Pueden fallar (se vieron fallar):** contra v7.59, 39 de 39 casos de `v760test`; 7 mutantes de mi propio código los atrapan los casos que les tocan: A cuenta tarjetas pagadas (a-01), `wizCuoOnly` igual (a-03), sin «Atrás» 3→1 (a-03b), orden visible (a-02), P8 b en todas las monedas (m-03), tasa 0 sin mirar (c-01), `inputmode` numérico en un campo (m-02); sin el `change` de WebKit falla m-12 solo en WebKit; el IBAN con ceros quitados y «18000 sobre 18,000» los atrapa `v750-5` (no `v760test`).
- Fuzz del formateador en Node (no es parte del repo): 870 000 teclazos al final del campo contra un modelo aparte (colones y otras monedas) y 480 000 ediciones con el cursor en medio (formato válido, el dígito entra donde está el cursor): sin diferencias.

## Errores que se escaparon (para `docs/ESTADO.md` 7b)

| Fecha | Error | Patrón | Regla o candado |
|---|---|---|---|
| 8 oct | La regla «Borrar sobre una coma se lleva el número de al lado» corría también cuando se escribe o pega el mismo número sin la coma: «18000» sobre «18,000» quedaba «1,000» (Ya pagué con póliza guardaba 1,000) | Detectar un borrado por la diferencia de textos, sin mirar `inputType`; las 12 pruebas de M escriben tecla a tecla y ninguna pega encima de un campo ya formateado | La regla corre solo con `inputType` «delete…». Lo vieron `v750-5` y `v759test`, no `v760test`. Falta un caso de `v760test` que escriba con `fill` sobre un campo que ya trae coma |
| 8 oct | Quitar los ceros de la izquierda dejaba pasar un IBAN de 20 dígitos (19 tras el cero) | Normalizar un campo borra la información que otra regla usaba | No se quitan ceros (V750-5) |
| 8 oct | `journey.py` quedó con `typed_value_kept: false` y salió con código 0 | Una prueba que solo imprime no avisa | Comparar la salida de toda la suite contra la de la versión anterior (`build/cmp.py`) |
| 8 oct | `qtest` q38/q39 fallan en una copia sin `.git` («no hay versión anterior») | La prueba lee la historia de git | Las copias de la suite llevan el archivo `.git` del worktree y `arte/aprobadas` (`v740test`) |

## Lo que no comprobé

- **iPhone real y Safari instalado**: el cursor al reescribir el campo, la tecla de coma o punto según la región, el dictado, `beforeinput` y `inputType` en Safari de iOS; el `change` al salir (solo WebKit de Playwright). Android: no probado.
- **`revisor-entrega` y `revisor-iphone` no corrieron** (esta sesión no puede lanzar agentes). Los sustituyó: la crítica independiente de las pruebas (`pruebas/v760-CRITICA.md`), los mutantes, el fuzz, el diff de toda la suite contra v7.59 y dos capturas mías (Deudas con solo cuotas a 390 y los botones a 320). Sigue pendiente la pasada de `revisor-iphone` sobre `margenestest` y `botonestest` en inglés (corrí los dos en español: sin botones fuera de pantalla ni cortados).
- Rendimiento de `render` con el formateador en un teléfono: no medido.
- La regla 11 (skills): no hay página, informe visual ni gráfico; ningún skill aplicaba.

## Pendiente para Wilmer (corto)

1. **13**: ¿«¿Por qué este orden?» se esconde con solo cuotas (A1 de CIERRE.md) o se queda?
2. **2**: P8 b solo en colones (en $, € £ MX$ el punto es siempre decimal). ¿Sí?
3. **4**: en colones, `1500.505` da 1,500,505. ¿Sí?
4. Probar en el iPhone: escribir 520000 en la bienvenida (coma tecla a tecla, cursor), borrar en medio, pegar «520.000», salir del aguinaldo y ver que se guarda.
