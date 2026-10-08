# INFORME · v7.59 «Matemática» (rama `proto/v759`, base 15b76bc = v7.58)

Worktree: `/home/user/Homecoming/.claude/worktrees/v759`. Todo con commit y push a `origin/proto/v759`. No toqué `main`, `claude/dreamy-faraday-wt46rh`, `proto/l-cambiar` ni `beta-prueba`. No abrí ningún `.xlsx`. No imprimí la línea `const WEBP=`. No hay nombres de modelos de IA en archivos (solo en los trailers de los commits, como pidió la tarea).

## Commits (en orden)
| hash | qué |
|---|---|
| 07a8844 | `v759test.py` copiado sin cambiar aserciones + su línea en CLAUDE.md. Contra la base (Chromium): 41 FALLA, 9 PASA (los 9 controles), 0 EXCEPCION; salida en `build/base_chromium.txt` |
| 3bac868 | 6l S 8 / P2 b: `simulate` deja las compras a cuotas fuera del reparto de lo de más; T9 (`cmp_cuo_none`, se quita `cmp_cuo_one_then` y `cuoGetsExtra`); `mathcheck.py` (`rank_x`, préstamos al 0 %); `cuotastest` B8/M18/B1/M3 |
| 8aefa6f | `ttxttest` q1a al día con P2 b |
| e3d12fe | P6 a, pago a medias: `monthPayments` con saldos de inicio de mes, `part`, `monthDone`; `mathcheck.py` con 80 escenarios de pago a medias |
| ac05246 | D1 con P1 a/b/c: `d1State`, marca `pre`/`to`, pregunta «¿A qué deuda fue?», mes cubierto, fechas, racha, `okShared`; `mathcheck.py` con 300 escenarios de D1 |
| 5944e83 | D7 (fila): «Tus cuotas · … al mes» + «La próxima termina en {mes}» (`cuo_next`, texto T6) y hoja «Tus cuotas» |
| accc24e | W1 (Hoy cuenta el período como Tu plata); W2 sin código (control) |
| efc1ba2 | pruebas viejas al día (P2 b, P6, D1, D7) + arreglo de la fila de cuotas sin deuda viva |
| 8d05c3e | U2 entero: `payInt`/`estInterest`/`payIntText`, 7 textos ES/EN, `RATE_CAP_HASTA`, saldo de inicio de cualquier mes; `mathcheck.py` con `est_interest`; `campostest`, `v751/r4-03`, `v751/v750-4` al día |
| 57e22d8 | `iniciotest` c4 y `ntest` n02 al día con U2 (escriben 0 en «Intereses incluidos»). Corrige el mensaje de 8d05c3e: las pruebas que cambiaron por U2 fueron 5, no 3 |
| 89fd2cf | caché `homecoming-v7.59` en `app/sw.js` (commit propio) + `v758test` p19 acepta v7.58 o posterior |

## Reglas que salieron al construir (el spec no las decía; esperan el visto bueno de Wilmer)
1. **P2 b: `rank` no cambió, cambió el reparto.** `rank` sigue ordenando para decir cuál va primera (Tu plan, paso 4, `firstToFall`). `simulate` hace `rank(...).filter(no es compra a cuotas)` para repartir lo de más y para la meta del mes. `mathcheck.py` lo escribe aparte (`rank_x`). Con solo compras a cuotas no hay meta del mes (`target` = null) y Tu plan cae a `rank`.
2. **P2 b con «Faltan de anotar»:** si tus únicas deudas con saldo son compras a cuotas, «Faltan de anotar» sí recibe lo de más (las cuotas no la frenan). La invariante de Q («nunca antes de que termine la última deuda tuya») ahora cuenta solo tus deudas que sí reciben lo de más (`mathcheck`, `ttxttest` q1a).
3. **P6: el plan del mes se calcula con los saldos de inicio del mes** (supuesto de la suite, no del spec) y pagar de más a una deuda **no** baja lo que piden las otras (p6-06). La suma de lo que se ve en la lista del mes ya no es el pago del mes cuando hay una fila a medias: `amount` es lo que falta y `part` lo ya pagado; la suma de `amount + part` sí es el pago del mes (Deudas, paso 5). La lista de Hoy y la de Deudas muestran lo que falta.
4. **P6 y las fechas:** «Terminás en…» (pasos 2 y 5), la cuota de la hoja de la compra a cuotas y el `.ics` corren un mes solo con el pago del mes **completo** (`monthDone`), no con cualquier pago. Con la última cuota a medias Hoy sigue avisando «última cuota este mes» (cambia 6l F).
5. **D1, definiciones:** huérfano = pago `pre` regular de este mes cuya deuda ya no está en la lista. NC = pago del mes − lo que cobran las compras a cuotas; P = lo pagado; R = NC − P; A = deudas vivas que no son compras a cuotas y sin pago este mes. R ≤ 0 cubierto; R ≥ lo que cobra A, se reparte B − P; si no, se pregunta (con una sola deuda posible se asigna sola). La respuesta se guarda como `to` en todos los pagos huérfanos. Si «Faltan de anotar» se queda no hay huérfano ni pregunta (P1 b). Sin respuesta (por Deudas) se pide el pago completo de cada una.
6. **D1, la marca `pre`** la pone `payConfirm` cuando `isOnbDebt(d) && needsPlan()`. Una deuda de la bienvenida que se quitó sola por «+ Agregar deuda» también deja un pago `pre` huérfano; al abrir Armá tu plan después puede salir la pregunta aunque la persona no vea «antes del plan» como algo especial (cazatest 1025/4017 lo mostró). Es lo que dice el spec; conviene que Wilmer lo mire.
7. **D1, el paso 5:** «Este mes pagás {x}:» usa la suma de `amount + part` y, con el mes cubierto, nunca el texto «distintos a tu plan».
8. **D7:** la fila-puerta sale con 2 o más compras a cuotas contando las terminadas; el mes es solo el nombre del mes (como pide `{month}`); si no hay cuota viva la fila dice «Tus cuotas» a secas y no «₡0 al mes». La hoja ordena por mes de fin (las terminadas al final) y al cerrar una deuda vuelve a «Tus cuotas».
9. **W1:** sin deudas con saldo la tarjeta usa `monthParts().paid` (los pagos regulares desde el último día de pago). Con deudas, sigue la suma de las filas.
10. **U2:** `{date}` de `pay_int_done` sale de `dateWords` (que usa `date_dm` el año en curso); `d.aprUnknown` se mira antes que `aprAssumed(d)`; «Cambiar la fecha» recalcula con `okDate`.

## Lo que no entró / límites
- No entró: coma de miles y «520.000» (v7.60), U3–U6, `focus_done_b_nf` (modo libre, U5). No toqué el spec (`6l S/U` viven en otra rama): las reglas de arriba van aquí.
- **Tu plan con un préstamo al 0 % y compras a cuotas, sin deudas que cobren intereses:** lo de más va al préstamo, pero la frase dice «la más pequeña» a secas aunque una cuota sea más pequeña (la salvedad «sin contar las compras a cuotas» solo sale con una deuda que cobra intereses). Anotado en `v727test`. No lo cambié porque el texto no está decidido.
- `v758test` p20 (`ok_w7_d9_sin_reemplazar_pendiente`) falla con la base y con esta versión: lee el spec y la línea de D9 todavía dice «Reemplazar «un préstamo al 0 % cuenta como hoy»». Es el cambio de solo-spec de W7, que no está en este árbol.
- `qtest` q38/q39 necesitan `.git` (versión anterior de la app): correrlas desde el worktree, no desde una copia.
- No pasó por el agente `revisor-entrega` ni por `revisor-iphone`: desde aquí no tengo cómo lanzar otros agentes; falta ese paso antes de mostrárselo a Wilmer. Skills de CLAUDE.md regla 11: no hay página, informe visual ni gráfico, no aplicaba ninguno.
- **No comprobado:** iPhone real, Safari instalado, personas. WebKit solo con el de Playwright (v759test en los dos motores).
- Rendimiento: `monthPayments` se llama más veces (Hoy, `cuoEnding`, `monthDone`, `.ics`); no medí.

## Cómo sé que las pruebas pueden fallar
- `v759test.py`: 41 FALLA / 9 PASA contra la base (Chromium); los 9 son controles.
- `mathcheck.py` falla con la versión anterior en cada commit de matemática (verificado con `APP_HTML=`): P2 b `cuotas_mismatches 110`, P6 `p6_mismatches 139`, D1/U2 por excepción (`estInterest` no existe) y `d1_mismatches`.

## Resultados de la suite completa
Corrida final sobre `proto/v759` (89fd2cf + 57e22d8; los dos archivos de 57e22d8 se corrieron completos aparte), Chromium salvo `v759test` (Chromium y WebKit), leída por código de salida y por los `assert`/JSON de cada prueba (sin errores de consola en ninguna):
- `rc=0` en las 42 de la lista de CLAUDE.md, incluidas `ttxttest`, `tuitest`, `tourtest`, `listatest` (32 casos), `rtest`, `qtest`, `mathcheck`, `cazatest` (80 escenarios, 0 diferencias), `v751test` (38 de 38) y `v759test`: **92 PASA** (50 casos en Chromium + 42 en WebKit), 0 FALLA, 0 EXCEPCION.
- Única que falla: `v758test` p20 (`ok_w7_d9_sin_reemplazar_pendiente`), que ya fallaba con la base 15b76bc (lee el spec; ver arriba). Las demás casos de `v758test` pasan.
- `iniciotest` y `ntest` fallaron en la primera corrida completa (c4 y n02, por U2), se arreglaron en 57e22d8 y pasan completos.
- Tiempos: la suite entera, en tres lotes en paralelo, tarda unos 70 minutos (`tourtest` 20 min, `v751test` 16, `v759test` 14).

## Dónde están las cosas
- Pruebas nuevas: `pruebas/v759test.py` (copiada sin cambiar aserciones), bloques nuevos de `pruebas/mathcheck.py` (P2 b, P6, D1, U2).
- Salida de la corrida contra la base: `build/base_chromium.txt`; corrida final: `build/full2/{A,B,C}/`.
- Código: `app/index.html` (`simulate`, `monthPayments`, `d1State`, `wizAsk`/`wizTo`, `cuoNextEnd`/`shCuotas`, `payInt`/`estInterest`), `app/sw.js`.
