# v758test.py · pruebas de v7.58 «Textos»

Escritas desde el spec (6l U «Orden de construcción», 6l S, 6l U7 W4–W8, «Decidido en el cierre de v7.57») y desde
`docs/investigacion/2026-10-03/lista-6l/para-wilmer.md`, por quien no construye (regla 12). Corrida:
`CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v758test.py [carpeta-de-la-app]` (`SOLO=p05`, `MOTOR=chromium|webkit`,
`SPEC=ruta`). Usa los ayudantes de `lista6l/_comun.py`. Sin app dada, mira `../app` y, si no, `base/app`. Reloj fijo; puertos al azar.
Claves `ok_*` = lo que debe ser verdad; `ok_control_*` = lo que NO debe cambiar (pasan con la base); `errores*` = consola.

## Casos (cada uno dice el punto del spec en su nombre)

| Caso | Punto | Mira | Falla con la base porque |
|---|---|---|---|
| p01 | 6l S 1 (hoja), T1 | «Todas mis deudas»: hoja y formulario dicen «Pago al mes» / «Payment a month» (ES, EN); el préstamo tuyo sigue con «Cuota» | dice «Cuota del mes» / «Cuota al mes» |
| p02 | T5 (aprobado; el alcance no lo nombra, ver Supuestos) | «Día que toca pagar» sin «(1–31)» en el diccionario, Deudas y paso 1 | f_due trae «(1–31)» |
| p03 | 6l S 9 y T2 | «Ya pagué» en compra a cuotas con más que el saldo: aviso «{name} debe {balance}.» (una deuda) o el completo (varias), y no guarda | guarda el pago y dice «Bajan ₡100,000…» |
| p04 | T2 | «Anotar un pago extra» con una sola deuda: «{name} debe {balance}.» | dice «…y los otros ₡50,000 en otra deuda» |
| p05 | D10, P5 | botón de Hoy y título de la hoja «Anotar un pago extra» / «Log an extra payment» | dicen «¿Te cayó plata extra?» / «Me cayó plata extra» |
| p06 | D3, P3 A | 17 claves del diccionario (ES y EN) y Hoy, Tu plata y ¿Y si…? en pantalla | «Hasta que te paguen», «Me sube el salario»… |
| p07 | D8, T4 | agregar deuda desde Deudas: Visa ₡50,000 con pago ₡80,000 + préstamo ₡20,000 → «Tu pago al mes pasa a ₡100,000.» antes de guardar, `S.budget` 100000, lo de más ₡30,000 | deja ₡80,000 y lo de más ₡10,000 |
| p08 | D7 frase, T6 | Hoy: «Zapatos: última cuota este mes.», «Zapatos y Ropa: últimas cuotas…», tres con «y»; EN | dice «Este mes terminás 2: Zapatos, Ropa.» |
| p09 | D6 y cierre (4) | atrás del navegador con dato sin guardar en Ajustes → «¿Salir sin guardar?»; «Seguir aquí» deja lo escrito; atrás otra vez vuelve a preguntar; «Salir» cierra sin guardar. Controles: sin cambios cierra directo; guardar no dice «Guardado.» | cierra sin preguntar |
| p10 | 11/T7, W4 | paso 4 con 2 y con 3 deudas y la tasa de arriba supuesta: «Es la más pequeña.» / «It is the smallest.», sin «también la que cobra más intereses». Control con tasa clara | dice «Es la más pequeña y también la que cobra más intereses.» |
| p11 | W5 | Tu plan, tres deudas, dos empatadas al 36 %, «La más cara primero»: «Primero Tarjeta A, una de las más caras (36% al año).»; claves `plan_aval_tie`. Controles: tasa supuesta sin empate sigue `plan_first_only`; «la más pequeña» no cambia | dice «Primero Tarjeta A. Queda en cero en unos 35 meses.»; no existe la clave |
| p12 | W6 | préstamo ₡2,400,000 con cuota ₡500,000 contra tarjeta ₡2,000,000: «Con los pagos de este mes, es la más pequeña.» y no «Es la más pequeña…»; clave `wz4_why_small_month` | dice «Es la más pequeña: la ves en cero en 5 meses.» |
| p13 | D5 y arreglo 3 | paso 4: dos botones «Por {name}» / «Start with {name}», mismo tamaño (±1 px), dentro de la pantalla a 320 y 390, sin «Dale, por esa» ni «Mejor empezar por»; un toque pasa al paso 5, que dice «Tu plan empieza por {name}» y se guarda ese camino; al revisar el título es «Tu plan empieza por…» y el botón lleno (color `--cta`) es el tuyo | hay un botón «Dale, por esa» y una fila-puerta |
| p14 | D5, T8 | rótulos «Después, por {name}» / «Then {name}» y «Siempre por la más cara» + «Pasarme a la más pequeña» (EN: «Always the most expensive», «Switch to the smallest»), mismo tamaño | no existen |
| p15 | W8 | a 320 px, ES y EN, alto 470 y 480, «Todo lo de este mes está pagado»: el rectángulo de «Más abajo» no se cruza con el del título en 6,8 s (62 muestras) | se cruza en las 45 muestras con la píldora a la vista (desde la v7.64, 6m.1 m, en Hoy no sale: esta parte pasa sin píldora; el control pide que no salga en Hoy y que siga en Deudas) |
| p16 | cierre (1) | «Faltan de anotar» (₡50,000) más pequeña que lo anotado: «Es la más pequeña de las que anotaste: la ves en cero en…»; al menos 10 claves ES con «de las que anotaste»; EN con complemento entre «smallest» y «:» | dice «Es la más pequeña: …» |
| p17 | cierre (2) | `plan_first_only` tal cual aprobado. **CONTROL**: ya pasa con la base | — |
| p18 | U7 prueba 8, regla 7 | paridad ES/EN de `plan_aval_tie` y `wz4_why_small_month` (`{name}`, `{apr}`) y de todo el diccionario | faltan las dos claves |
| p19 | caché | `app/sw.js` con `homecoming-v7.58` | trae v7.57 |
| p20 | W3 y W7 (spec) | en 6l R la frase de W3 y en 6l S (D9) la de W7 (frase entera) | las frases viejas siguen |
| p21 | regla 6 de CLAUDE.md (añadido por la crítica) | deudas llamadas «<u>…</u>» en los textos nuevos con {name}: botones de D5, «Tu plan empieza por», «{name} debe…», «últimas cuotas», `plan_aval_tie` | no hay textos nuevos (falla por valor) |
| p22 | regla 5 de CLAUDE.md (añadido por la crítica) | ni `index.html` ni `sw.js` traen `(?<` | **CONTROL**: pasa con la base; se vio fallar con un mutante que lo trae |

**Añadido por la crítica (ver `CRITICA.md`):** controles en p03 (tarjeta), p07 (segunda deuda, pago 0, sin lo de más), p09 (nombre, día de pago, mismo día), p10 (dos deudas con tasa clara), p11 (empate con órdenes iguales; tasa clara), p12 (la más pequeña a la vista), p14 (cada rótulo elige su camino), p15 (la píldora sigue saliendo a 640 y 844); p05, p06 y p20 más estrictas (ICS, claves olvidadas, frase entera).

Todo en Chromium; p01–p16 y p21 también en WebKit (p17–p20 y p22 no miran pantalla).

## Corridas (en `corridas/`)

- **Versión final de las pruebas (tras la crítica), `corridas/v2_*`:** base 38 corridas (sin p22, que se añadió después y pasa con la base), 37 fallan por valor y pasa p17; referencia (con `spec_ref.md`) 36 de 38, los dos rojos son los de WebKit a 320 px (p13 y p14, EN). Ninguna excepción ni error de consola.
- **Primera versión (antes de la crítica):** base (10ded26), Chromium y WebKit: 36 corridas, 35 fallan, **todas por valor** (ninguna por excepción ni por consola); la que pasa es p17 (control).
  Salida: `corridas/base_10ded26.stderr.txt` y `.stdout.json.txt`.
- **Una implementación de referencia desechable** (la base más un parche mínimo, en `scratchpad/build758/pruebas/ref/`; no es código de v7.58 y no se entrega)
  para ver que cada caso **puede pasar**: Chromium 20/20 (p20 con una copia del spec ya corregida: `SPEC=…/spec_ref.md`); WebKit 14/16. Los dos rojos de WebKit son
  reales: a 320 px los dos botones de D5 miden distinto en WebKit (el texto de uno baja de renglón y el otro no: 51,8 contra 75,6 px). Hay que igualar el alto.

## Supuestos (nombrados, regla 12)

1. **Textos de claves sin nombre en el spec** (T1, T2, T3, T4, T5, T6, T7, T8, D3): se prueban por lo que se ve en pantalla o por la clave que ya existe (`f_due`, `extra_door`, `eb_until`…). Si el que construye
   renombra una clave del diccionario, las comprobaciones de p06 por clave (`ok_dic_*`) hay que leerlas; las de pantalla no cambian.
2. **Inferidos, no escritos en el spec:** (a) las dos frases que nombran el botón viejo (`wi_extra_how`, `plan_split_left`) pasan a «Anotar un pago extra» y ningún texto conserva «cayó plata extra» (p05);
   (b) en inglés, «Sin salario, …» (`wi_job_r`, `wi_job_zero`) ya no dice «salary» (p06); (c) T5 entra aunque el alcance de v7.58 no lo nombre (la lista de textos T1–T8 sí); (d) el inglés de «de las que anotaste» no está aprobado:
   p16 solo pide un complemento entre «smallest» y los dos puntos; (e) en p08, con tres nombres: «Zapatos, Ropa y Sala» (o «Zapatos y Ropa y Sala»); (f) en p13, «el botón lleno» se mide por el color de fondo igual a `--cta`;
   (g) en p13, tras tocar un botón el paso 5 «abre con» «Tu plan empieza por {name}» = esa frase está en el texto del paso 5.
3. **«Tu plan empieza por…» en paso 5 / en revisión:** el spec dice «paso 5, que abre con…» y, en arreglo 3, que el paso 4 lo dice «solo con el plan armado y ese mismo camino»; las dos cosas se prueban. La primera vez (plan sin armar) el título del paso 4 **no** lo dice (control).
4. **«Mismo tamaño»** = ancho y alto iguales con ±1 px y los dos dentro de la pantalla.
5. **Escenarios calculados contra la base** (los números están en el archivo, arriba): W4 (410,000 de pago con 60,000 + 300,000 de mínimos), W6 (cuota de ₡500,000), W5 (tres deudas), D8. Con otro motor pueden cambiar; no deberían: v7.58 no toca la matemática.
6. **No comprobado en iPhone ni en Safari real.** WebKit de Playwright no es Safari de iOS. El «gesto del iPhone» de p09 se simula con `history.back()` (`page.go_back()`), igual que el botón atrás del navegador.
7. **D8 toca lo que se guarda como pago al mes** (`S.budget`), no el motor `simulate`; por eso está en v7.58 (así lo dice la tabla de 6l U). Si el que construye lo considera matemática, p07 es lo que pasa a v7.59.
8. **p20 depende del spec.** La carpeta `.claude/worktrees/v758/docs/` (10ded26) **no tiene 6l**: p20 mira `SPEC`, luego `../docs/` de la app y luego `/home/user/Homecoming/docs/HOMECOMING-v7-SPEC.md`. En una rama sin 6l falla («línea no encontrada»).

## Lo que no se probó (y por qué)

- **D1 «solo textos»** (P1): los textos de D1 («¿A qué deuda fue?», «Este mes pagás {lo pagado}:») cuelgan del flujo de D1, que es matemática (v7.59); en `para-wilmer.md` no hay texto nuevo de D1. Sin caso.
- **T9 y P2 b** (lo de más nunca a cuotas), pago a medias, U2, W1, W2, «Tus cuotas · {amount} al mes» y «La próxima termina en» (D7 fila): v7.59. **M** (coma de miles): v7.60. **W9–W11:** sin cambio.
- **D3, «Cuando te pagan» del recorrido:** esa frase ya no existe en el recorrido de la base; `mn_order_eb`, `hero_all_done` y `hero_free` no se usan en la app. `mn_order_eb` se comprueba solo si sigue en el diccionario.
- **«Take-home pay» (EN):** la base ya dice «What comes in each month» (control en p06).
- **D6:** guardar ya no dice «Guardado.» en la base; queda como control dentro de p09. No hay nada más que pueda fallar.

## Qué toca la app que estas pruebas leen

`#confirm`, `#confirmText`, `#confirmYes`, `#confirmNo`, `#sheet`/`#sheetBody`, `#moreCue`, `.focus-title`, `#extraCard`, `#cuoCard`, `#planCard`, `.wiz`, `.wiz h1`, `.wiz .wz-why`,
`#sSal`, `#pTotal`, `#pPrev`, `#xAmt`, `#xPrev`, `#xDebt`, `[data-action=pay|pay-confirm|extra-confirm|set-save|wiz-finish|wiz-open|wiz-next|whatif]`, `S`, `I18N`, `wizAll()`, `shPay()` (solo para preparar la hoja de pago de una compra a cuotas con otra deuda viva) y `setScr`.
