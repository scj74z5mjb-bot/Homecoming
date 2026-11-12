# 6l R construido en `proto/r-tumes`: informe

Fecha: 2026-10-05. Worktree `/home/user/Homecoming/.claude/worktrees/r-tumes`, rama `proto/r-tumes`, base `e6f8b37` (v7.55 arreglada). Todo está empujado a `origin/proto/r-tumes`.
**No subí el caché** (`app/sw.js` sigue igual): lo sube quien une. No toqué el spec, `main` ni `claude/dreamy-faraday-wt46rh`.

## En corto

- Construí 6l R completo en 10 commits chicos, cada uno empujado al terminarlo.
- `rtest.py` pasa entero: 30 de 30 (r01–r21 y rc1–rc9), sin errores de consola. Salida: `despues.txt`.
- Contra la base fallaba por valor, como tenía que fallar: r01–r21 caían en sus `ok_*` y rc1–rc9 pasaban, sin excepciones. Salida: `antes.txt`.
- `mathcheck.py` en verde después de cada cambio de matemática (240 + 400 escenarios, 0 diferencias). No toqué `simulate` ni el motor.
- La suite completa, comparada valor por valor con la base, no tiene regresiones. Las diferencias son las anunciadas, más tiempos y puertos (detalle abajo).
- Cambié 3 pruebas viejas a propósito, las que anuncian 6l R y el diseño: `v734test` (4 clics), `v751/r2-10` (espacio duro) y `v751/r2-08` (aguinaldo del ejemplo). Las aserciones de `rtest.py` no las toqué.

## Commits (de `e6f8b37` a la punta)

| Commit | Qué hace |
|---|---|
| `e709f67` | (ya estaba) `rtest.py` copiado sin cambios y su línea en CLAUDE.md |
| `a092a2b` | **Partes redondeadas.** `monthParts()` da las cinco partes del mes, cada una redondeada como `money()`. `freeCash()`, el recibo y el paso 3 de Armá tu plan restan esas partes. Con céntimos cambia ₡1: ₡96,817 pasa a ₡96,816 en Hoy y en el recibo |
| `b80756e` | **R6 a.** Sin deudas con saldo, la parte de deudas es lo pagado desde el último día de pago, sin contar los pagos «extra»; desde el siguiente día de pago, 0. En el recibo, «Pago a deudas» no sale cuando esa parte es 0 |
| `8ccdced` | **Lista «Tu mes»** (R1 a, R3, R8): título nuevo, sin bajada, la fila «Te llega al mes» (abre la hoja del ingreso), los montos de las filas salen de las partes y el total `#mnTot` va en texto plano, con raya de 2 px. Sale «Lo que te queda: unos … por semana.». Sin deudas con saldo, «Tus deudas» abre el historial |
| `5e29123` | **R2.** Sin «Ver de dónde sale ›» en Tu plata; `v734test`: el clic de la línea 29 pasa a Hoy |
| `fc31e64` | **R4 a.** La fila del ahorro dice «₡60,000 / al mes» en dos renglones y baja a la tarjeta del ahorro. `per_mo_amt` lleva espacio duro. `v734test`: los clics de las líneas 53 y 56 pasan a «Agregué». `v751/r2-10`: espera el espacio duro |
| `0767b17` | **R5.** «Tus deudas · Al mes, en total» abre «Pagos de este mes» encima de Tu plata; sin pagos del mes, «Cuánto pago al mes». `v734test`: el clic de la línea 62 cambia, y la clave pasa a `debts_row_opens_month_here` |
| `ef9375c` | **R7.** Aguinaldo 0 en los 7 ejemplos. `v751/r2-08`: el caso 1 anota el aguinaldo después de cargar el ejemplo |
| `f1faff6` | **R9.** El consejo del día va debajo del ahorro, antes de «Gastos del año». A 390 px el ahorro empieza a 1,056 px; antes, a 1,311 |
| `abc1f2c` | **Recorrido, paso 2.** Ilumina `#payOrder` entero, con los textos aprobados en ES y EN |
| `65c65bb` | **Inglés.** «What comes in each month» en `brk_income` y `f_salary` |

## Qué falló antes (`antes.txt`, contra la base `e6f8b37`)

- **r01–r21:** los 21 fallan en sus `ok_*` (los mismos motivos que da el LEEME de la prueba). Por número caen:
  - r08–r11: ₡41,292 en vez de ₡561,292, ₡511,292 o −₡38,708.
  - r13: céntimos, «por día» y «por semana».
  - r14: Hoy y el recibo dicen ₡96,817.
  - r21: ₡41,292 en vez de ₡91,292.
- **rc1–rc9:** pasan.
- No hubo excepciones, y todas las `pre_*` dieron verdadero.

## Suite completa, valor por valor (`suite/base/` contra `suite/final/`)

Corrí 35 pruebas: las 29 de la lista de CLAUDE.md, rtest y las 5 que están en `pruebas/` sin línea en esa lista (tourtest, primerusotest, ntest, iniciotest y cambiartest).
- La base corrió en un worktree suelto en `e6f8b37` (`basewt/`); la final, en `r-tumes`.
- **En la final, las 35 salen con código 0**, rtest incluida (30/30). Leí cada diferencia con `comparar.py`.
- **Sin diferencia:** journey, wiztest, v710, mathcheck, stktest, nametest, hoytest, v725test, v727test, synctest, v740test, presupuestocheck, presupuestotest, botonestest, margenestest, campostest, cuotastest, etiquetadtest, anillotest y primerusotest.
- **Diferencias que no son de la app:** rutas, puertos, segundos, códigos al azar e ids.
  - qtest, ntest, iniciotest, cazatest: la ruta del RESUMEN.
  - cambiartest: la ruta y el puerto, ids al azar, y c19 a 341.3 → 341.4 px (`ok` en las dos).
  - syncfix: solo `segundos`.
  - seguridadtest: el código al azar (`1_cur_code`).
  - onbtest: un tiempo de render.
  - v729test: la ruta en un aviso de Pillow.
- **Diferencias esperadas por 6l R:**
  - invariantes y v751/R6-01: `i18n` 862 → 863 en ES y EN (la clave nueva `mn_month`; la paridad sigue `ok`).
  - v734test: `card_no_door` nueva, y `debts_row_goes_to_today` pasa a `debts_row_opens_month_here` (`true`). Son los cambios a propósito de R2 y R5.
  - v751/R2-10: el espacio duro en `permo`. En inglés `frases_t` baja de 86 a 85, porque Tu plata ya no llama a `t('mn_see')`.
  - v751/EN-10-T1: en inglés a 320 el recibo mide 866 → 892 px de alto, porque «What comes in each month» ocupa más renglones (ver Dudas). Pasa: el título se ve y abre arriba.
  - v751/V750-6 y V750-8: lo guardado justo después de recargar ya no sale normalizado (`due` 8.5 en vez de 9; `interest` null en vez de 0). En la final también hay menos versiones al conectar (6 → 4).
    - La causa es R7: antes `sample()` traía aguinaldo, y `load()` guardaba al ponerle el año (`aguiYear`).
    - Ahora `load()` no guarda, que es lo que dice el comentario de la misma prueba («load() no guarda: lo guardado sigue como estaba hasta el próximo cambio»).
    - En memoria y en pantalla todo sale normalizado; las aserciones pasan.
  - v751/R9-05: bytes y etag de `index.html` (el archivo cambió). `vez` 3 ↔ 4 se intercambia entre los dos servidores de la prueba.
  - tourtest: `malos: []` en las dos. Cambian los datos del paso 2 de Tu plata, como tenía que pasar: ahora ilumina la lista entera, que es «muy alta» (`lado: tall`, `muy_alto`, `compacta` a 320 × 568 y acostado). Como el paso 1 ya no tiene el enlace, acostado a 932 × 430 pasa de `tall` a `below`. Lo demás es cantidad de cuadros y subpíxeles.
- **Falsas alarmas de la base, repetidas:**
  - **achtest:** la base marcó `abajo` 721/727/693 en «nueva» y la final 719/719/692. La repetí en las dos con la máquina más libre: salen idénticas (`trabajo/achtest-base2.out` = `trabajo/achtest-final2.out`). Era la carga.
  - **v751test:** en la base, R9-01 y V750-6 cayeron por puerto ocupado (EADDRINUSE: otra suite corría a la vez). Repetidas solas, pasan (`suite/base/v751test-repetidas.out`). En la final pasan las 38.

## Reglas que salieron al construir (esperan el visto bueno de Wilmer; no las puse en el spec)

1. **El recibo sin pago a deudas.** Cuando la parte de deudas es 0, el recibo de Hoy no muestra «Pago a deudas», igual que ya pasaba con «Ahorro» en 0. Pasa sin deudas con saldo y sin pagos en el período, o sin deudas nunca. Antes decía «−₡0». Lo tomé del diseño (1.6); el spec no lo dice.
2. **Corte del período.** Lo pagado sin deudas con saldo cuenta los pagos con fecha desde el último día de pago (incluido) hasta hoy (incluido). Un pago con fecha futura no cuenta hasta su día. Es el mismo modelo de `rtest.py`.
3. **El paso 3 de Armá tu plan resta el ahorro escrito, redondeado.** Lo resta como lo va a restar después Tu plata. Lo que se guarda sigue siendo lo escrito, como antes.
4. **El ✓ de «Tus deudas» sin deudas con saldo.** Sale si lo pagado llega al pago al mes menos ₡0.5, la misma tolerancia del ✓ de hoy. Si el pago al mes es 0 y hay algo pagado, sale ✓. Ese caso es raro: no hay plan y sí hay pagos en el período.
5. **El total de «Tu mes».** Negrita 700 y 17 px; las filas van a 650. La flecha escondida tiene la misma letra que las de las filas. Medido: el monto del total queda en la misma columna exacta (329.33 px a 390).
6. **Pagar desde «Pagos de este mes» abierta en Tu plata vuelve a la hoja, encima de Tu plata.** Es la pila de hojas que ya existía. Medido con un toque real.

## Dudas (no las decidí yo)

- **Inglés a 320 en el recibo de Hoy:** «What comes in each month» ocupa 4 renglones en la columna de la etiqueta. Antes, «Take-home pay» ocupaba 2.
  - La hoja crece 26 px (`v751/en-10-t1`: alto 866 → 892).
  - No se sale nada (botonestest y margenestest sin cambios), pero se ve apretado.
  - El texto está aprobado; cómo se acomoda a 320 lo decide Wilmer.
  - Captura: `trabajo/cap/recibo-en.png`, a la izquierda 320, a la derecha 390.
- **«Cambiar» de «Pago a deudas» en el recibo sin deudas con saldo:** sigue abriendo «Cuánto pago al mes». Ahí se cambia el plan, no lo pagado. El spec solo dice adónde va la fila de Tu plata (el historial). No lo cambié.
- **Deudas › Tu plan sin deudas con saldo:** sigue mostrando el pago al mes. Va con R6 b, en otra tanda.
- **Claves sin uso:** `mn_order_eb`, `mn_order_sub`, `mn_o_rest` y `mn_see`. Se limpian aparte, como `hero_free`; el diseño lo dice así.
- **Textos que nombran la lista vieja:** `sav_lead` («…qué hacer cuando te pagan…») y `rem_pay_desc` siguen iguales. El spec deja la bajada hasta D3.
- **Al unir con v7.56** puede haber choques en las líneas largas de I18N (cada línea trae muchas claves) y en `moneyTop()`. No lo probé.

## No comprobado

- **No comprobado en iPhone ni en Safari.** Todo se midió en Chromium 1194 de Linux. Hay que mirar ahí:
  - el `width:min-content` y el espacio duro de la fila del ahorro;
  - el marco del recorrido a 360 y a 320;
  - «Te llega al mes» a 320, que con la letra del iPhone puede pasar a 2 renglones;
  - el recibo en inglés a 320.
- **`revisor-entrega` y `revisor-iphone` no los corrí.** Como subagente no puedo lanzar agentes (regla 12); los tiene que correr el orquestador antes de mostrarle esto a Wilmer.
- **El enlace de prueba aparte no lo publiqué**, y el caché no lo subí: los dos le tocan a quien une.
- **Una vez imprimí los primeros 30 caracteres de la línea `const WEBP=`** (`grep -n … | cut -c1-30`) para ubicarla. No la imprimí entera.
- **Las pruebas viejas que cambié a propósito las cambié yo, que construí.** Lo anuncian 6l R y el diseño, pero no las escribió otro agente. Están en los commits de R2, R4, R5 y R7.

## Archivos

- `antes.txt`, `despues.txt`: rtest contra la base y contra la punta.
- `suite/base/`, `suite/final/`: salidas de cada prueba y `_rc.txt`. `suite/base/v751test-repetidas.out`: R9-01 y V750-6 repetidas en la base; la primera vez cayeron por puerto ocupado.
- `comparar.py`: la comparación línea por línea. `suite.sh`: el corredor.
- `basewt/`: era un worktree suelto (detached) en `e6f8b37` para la suite de la base. Ya lo quité con `git worktree remove`: las salidas quedaron en `suite/base/`, y `base/` (la copia exportada de `e6f8b37`) sigue en su lugar.
- `trabajo/`: comprobaciones sueltas, capturas (`trabajo/cap/`) y las corridas de achtest repetidas.

## Skills (regla 11)

Revisé la lista y no cargué ninguno. Es código de la app y pruebas, no hay página, documento ni gráfico:
- `artifact-*`, `docs`, `docx`, `pdf` y `dataviz` no aplican.
- `code-review` y `simplify` aplicarían a una revisión, pero la revisión independiente le toca a otro (regla 12) y no los corrí sobre mi propio trabajo.

## Cómo llegué aquí

- **Supuse:**
  - que «una sola función» se cumple con `monthParts()` usada por `freeCash()`, el recibo y el paso 3, que Tu plata y Hoy usan por `freeCash()`;
  - que el paso 3 cuenta siempre el pago del plan que se arma (no hay R6 dentro de Armá tu plan);
  - que donde el spec calla vale lo del diseño final aprobado con las maquetas (la fila del recibo en 0, los colores de la raya y la flecha escondida).
- **Pesé más:** la regla 10 (la resta que se ve cuadra en las cinco pantallas) y no tocar nada fuera de 6l R. Por eso no limpié claves ni cambié textos que nombran la lista vieja.
- **Dudas:** las de arriba; sobre todo el recibo en inglés a 320 y qué hace «Cambiar» de «Pago a deudas» sin deudas.
- **Sesgos posibles:** soy el mismo tipo de modelo que escribió el diseño, la maqueta y `rtest.py`; lo que los tres no vieron se me puede escapar a mí. Las pruebas viejas que cambié a propósito no las revisó otro.
