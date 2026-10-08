# Grupo textos y matemática (6l T1, T2, T3, T6 y 6l Q decidido): informe

Worktree `/home/user/Homecoming/.claude/worktrees/t-txt`, rama `proto/t-txt`. Base: 1ab6204 (v7.56). Punta: 22965fc. Hice push después de cada commit. No toqué `main` ni `claude/dreamy-faraday-wt46rh`, tampoco el spec ni el caché (`sw.js`).

**No comprobado en: iPhone, Safari de iPhone, visor de claude.ai.** Todo se midió en Chromium 1194 y en WebKit de escritorio (Playwright).

## Resultado
- **`ttxttest.py` (28 casos):** pasan los 28 en Chromium y en WebKit. Contra 1ab6204 fallaban 22, todos por valor, y pasaban los 6 controles (`antes.txt`).
- **`mathcheck.py`:** en verde. Trae 240 corridas nuevas con «Faltan de anotar»: `faltan_mismatches` 0, `faltan_first_in_rank` 0 y `faltan_extra_while_own_debts` 0. Contra 1ab6204 falla (230 / 199 / 214), así que la prueba puede fallar.
- **Suite completa de CLAUDE.md:** salen con código 0 las 32 pruebas, contando `ttxttest`.
  - Comparé valor por valor contra 1ab6204 con `tools/comparar.py`. El resultado está en `suite/COMPARACION.txt`.
  - Cada diferencia es un cambio pedido por el spec o un dato que cambia en cada corrida (lista abajo).
- **Humo en WebKit:** `ttxttest` completo, y T6 otra vez después del último arreglo de CSS. Además, capturas de Hoy, «Tu mes» a 320 de noche y el tarrito lleno de noche, sin errores de página (`shots/wk-*.png`).
- **`revisor-entrega` no corrió.** Este subagente no tiene la herramienta para lanzar agentes. Regla 12: falta esa revisión independiente antes de mostrarle esto a Wilmer.

## Commits (en orden)
| Commit | Qué |
|---|---|
| 7061de7 | `pruebas/ttxttest.py` copiada sin tocar las aserciones; su línea en CLAUDE.md, debajo de `listatest.py` |
| 67831fe | **T1 A.** La hoja «¿Cuál me conviene?» lleva `why_mine` primero, después `why_aval_a` y `why_snow_a`, con la negrita en el diccionario; `shWhy` ya no pone `<strong>`. Se quitan `why_ex`, `why_aval`, `why_snow`, `why_rule` y `why_rule_nosal`. En Tu plan, con empate arriba y órdenes distintos, la línea es `plan_first_only` (texto nuevo) |
| 7a78b1a | **T2.** `wz_cuo_note` en negrita desde el diccionario; `wz_type_cuo_h` de 14 palabras, sin «tasa cero, minicuotas, Credix», en ES y EN. `cuotastest` (7) se pone al día |
| 08744bd | **T3.** La noche del tarrito usa la cuenta de `noche2` del 5 oct, ahora en `herramientas/tarrito_niveles.py` (`noche`) y en `tarrito_v736.noche_lleno`. `tarrito_niveles.py --solo-noche` rehace solo la noche de `jarL1–7` y `jarF`. El día y `jarE` quedan idénticos byte a byte (t3c). Las PNG de noche en `arte/aprobadas/` salen iguales píxel por píxel a las del prototipo |
| 81a7ed0 | **T6 A.** Hoy queda solo con el número. «Ver de dónde sale ›» (`data-action=until`, que se comporta como pestaña) baja a «Tu mes» con el título arriba. Se quitan `shUntil` y sus 11 claves. Las salidas de «Tu mes» llevan «−» (U+2212) en el texto, con `.nw` para que no se parta del monto. El consejo corto aprobado (`r_short_b`, ES y EN) va en la tarjeta «No alcanza por». Las pruebas que leían el recibo cambian (detalle abajo) |
| b9cc5d2 | **6l Q (1).** En `rank`, la deuda con `onb:true` va última, después de las compras a cuotas. `mathcheck.py` cambia en el mismo commit. Si ella es más pequeña o más cara que la primera, el paso 4 dice «Se empieza por ella de cualquier forma.» (`wz4_why_either`, texto que ya existía) y Tu plan usa `plan_first_only`. `cazamodelo` y `cazatest` le pasan `onb` al motor; l08 y l14 se ponen al día |
| c461db2 | `cuotastest`: la línea en inglés de T2 (se escapó del commit de T2) |
| 4ba8993 | **6l Q (2).** `DEDO_MIN`: ₡5,000, o $10 en cualquier otra moneda. Con menos, `onbBack` sale antes de borrar `onbGone`. `cazamodelo` usa el mismo umbral; qtest q36 B espera ₡79,000 sin que vuelva. **Error mío:** el mensaje del commit dice «(0 en dólares…)», porque el shell se comió «$10» (comillas dobles). No reescribí la historia, que ya estaba publicada. |
| 12eb04c | `margenestest` sin `shUntil()` (se escapó del commit de T6) |
| 22965fc | T6: el «−» cuelga en el hueco entre columnas en todas las filas de «Tu mes» (`margin-left:-.6em`). Sin esto, a 320 en ES «Apartá tu ahorro de emergencia» pasaba a 3 renglones y en EN «Each month, in total» a 2. Ahora los renglones son los de 1ab6204: rtest r05 y r17 dan los mismos números, y lo vi en capturas |

## Qué falló antes (contra 1ab6204, `antes.txt`)
22 casos fallaron por valor: t1a–e, t1g, t1h, t2a–c, t3a, t3b, t6a, t6b, t6d, t6e, q1a–c, q2a, q2c y q2e. Pasaron los controles t1f, t3c, t6c, t6f, q2b y q2d.

## Pruebas viejas que cambié (cada una por una decisión del spec; dejé un comentario en el código)
- **T1:** en `v727test`, `method_sheet` ahora pide la hoja corta (≤ 30 palabras, sin «₡360» ni la regla).
- **T2:** `cuotastest` (7) y la línea en inglés de la hoja.
- **T6, el recibo se quitó:**
  - `v727test`: `receipt_*` pasa a `tumes_*`; `card_keyboard_opens` lleva a «Tu mes»; `payday_real_end` lee solo Hoy.
  - `v729test` (1): los casos del recibo salen. Nuevos: `door_goes_to_tu_mes`, `income_focuses_salary` desde «Tu mes» y `settings_save_closes`. «Borrar todo» queda con 2 hojas apiladas, ya no 3.
  - `v734test`: `card_opens_tu_mes` y `tu_mes_same_number`; sale `cambiar_before_amount`.
  - `botonestest` y `margenestest`: sin `shUntil`.
  - `qtest` q16: `ok_tu_mes_al_dia`.
  - `primerusotest`: el paso 3 del recorrido (ver reglas).
  - `rtest`:
    - el monto de la fila se lee sin signo, y el «−» cuenta como parte del monto en `renglonesFila`;
    - `cuadra` sin el recibo;
    - r02 pasa a `ok_hoy_lleva_a_tu_mes`;
    - r03 pasa a `ok_signos_solo_en_salidas` (T6 cambia el «No entra: signos «−»» de R);
    - salen r09 `recibo_resta`, los `*_por_dia` de r13 (el «por día» era del recibo), el recibo en inglés de r18 (la hoja del ingreso ahora se abre desde «Your month») y rc1;
    - en rc3, rc4 y rc8 sale la parte del recibo.
  - `l32`: queda solo el control `paso5_*`.
  - v751:
    - `en-10-t1`: la hoja larga ahora es `shDebt`;
    - `r10-04`: sin `shUntil`;
    - `r10-08`: mide el «Ver de dónde sale» nuevo (data-scroll=payOrder) y «Gastos del año» de «Tu mes»;
    - `r7-08`: la puerta es «Debés en total» (`#hoursCard`).
- **Q1:**
  - `l08`: pasa a `ok_linea_empieza_por_tarjeta_sin_la_mas`.
  - `l14`: pasa a `ok_reparto_faltan_solo_su_pago` (los ₡11,000 van a Tarjeta).
  - `cazatest` y `cazamodelo`: `onb`.
- **Q2:** `qtest` q36 B y `cazamodelo.volver`.

## Diferencias de valor contra 1ab6204 que no son cambio pedido (todas revisadas)
- `seguridadtest` `1_cur_code` (código al azar) y `onbtest` `underwater_render_s` (0,04 → 0,05 s): cambian en cada corrida.
- `listatest` l21 `info_vigia_muestras` 299 → 298: tiempo.
- v751 R9-05:
  - `vez` dio 4 en la corrida de la suite. Corrida sola dos veces, dio 3, igual que la base: es tiempo.
  - Los bytes y el etag cambian porque cambió `index.html`.
- `qtest` q38 y q39 fallaban en mi copia base porque `git archive` no trae `.git`, y ellas sacan a74c4c9 de git. En el worktree pasan. No es regresión.
- `qtest` q25 y q50: lo de más ahora va a Tarjeta y no a «Faltan de anotar». Es Q1 y pasan.
- `invariantes` y R6-01: 863 → 850 claves por idioma, con paridad. Salen 16 (5 de T1 y 11 de `shUntil`) y entran 3 (`why_aval_a`, `why_snow_a`, `plan_first_only`).

## Reglas que salieron al construir (esperan el visto bueno de Wilmer)
1. **`plan_first_only` (texto nuevo, ES/EN):** «Primero {name}. Queda en cero en unos **{months} meses**.» / «First {name}. It reaches zero in about **{months} months**.».
   - Se usa en Tu plan cuando decir «la más cara» o «la más pequeña» sería falso.
   - Un caso: con lo de arriba no claro (empate o tasa supuesta), avalancha y órdenes distintos.
   - El otro: cuando «Faltan de anotar» es más pequeña (bola de nieve) o más cara (avalancha) que la primera.
2. **Paso 4 con «Faltan de anotar» más pequeña o más cara**, y los dos caminos empezando por la misma deuda: dice solo «Se empieza por ella de cualquier forma.» (texto que ya existía). Antes diría «Es la más pequeña y también la que cobra más intereses», que es falso.
3. **Lo de más cuando ya no queda ninguna deuda tuya** va a «Faltan de anotar»: es la única con saldo. q1a lo informa: 875 meses en 320 corridas. **Decide Wilmer.**
4. **Umbral en dólares: $10** (lo fijaron las pruebas). Cualquier moneda que no sea ₡ usa 10.
5. **«Ver de dónde sale ›»** baja con `block:'start'`, así el título «Tu mes» queda arriba (t6a: 15 px desde arriba en 390 × 700).
6. **El «−» de «Tu mes» cuelga en el hueco entre columnas** (`margin-left:-.6em`) para no agregar renglones a las etiquetas.
   - Queda a unos 8–18 px del texto de la etiqueta.
   - No comprobado en iPhone.
7. **Recorrido de Hoy, paso 3** (el spec lo deja abierto): tocar «Ver de dónde sale» lleva a Tu plata y cierra el recorrido.
   - El paso siguiente queda guardado en `S.tourStep`, como pasa con Armá tu plan, y sale al abrir la app otra vez.
   - Antes abría el recibo y, al cerrarlo, el recorrido seguía en Hoy.
8. **Clases y CSS que quedaron sin uso:** `.receipt`, `.rc-row` y `.brk` del recibo, y el arte `wallet` en Hoy, siguen en el CSS. `.rc-edit` se sigue usando en otras hojas.

## Dudas y riesgos
- **Paso 4 con dos o más deudas tuyas y «Faltan de anotar» más pequeña o más cara:** las frases de un camino («Es la más pequeña…», «Es la que cobra más intereses…») hablan de tus deudas y pueden ser falsas contando a «Faltan de anotar». Solo arreglé el caso de los dos caminos iguales. Hace falta texto de Wilmer (lo anotaron las pruebas).
- **Atrás desde «Tu mes»** vuelve a Hoy arriba, no a la tarjeta. Es pendiente del spec y no lo cambié.
- **El error de dedo** solo se dispara desde la hoja de la deuda, igual que en 1ab6204. Lo que llega de otro teléfono con versión vieja usa el umbral viejo hasta que se actualice.
- **WebKit de escritorio usa otra letra:** a 320 de noche, «Apartá tu ahorro de emergencia» sale en 3 renglones con lo nuevo. No lo comparé contra 1ab6204 en WebKit, así que no sé si ya pasaba antes (en Chromium los renglones son los de 1ab6204).

## Archivos
- `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/build757/txt/antes.txt`: `ttxttest` contra 1ab6204.
- Suite, en `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/build757/txt/suite/`:
  - `base/` y `nuevo/`, con `_rc.txt` en cada una;
  - `COMPARACION.txt`;
  - `webkit-ttxttest.txt` y `webkit-t6-tras-22965fc.txt`;
  - `extras/`: `primerusotest` en base y nuevo, rc 0 las dos y 0 valores distintos. `tourtest` no está en la lista de CLAUDE.md y no lo corrí completo: lo paré a los 21 min. Lo que cambia en el paso 3 del recorrido lo mide `primerusotest`.
- `shots/`: capturas antes/después de «Tu mes» (390 y 320, ES y EN) y WebKit.
- `tools/`: `comparar.py`, `rep.py`, `lines.py` y `quitar_claves.py`.
