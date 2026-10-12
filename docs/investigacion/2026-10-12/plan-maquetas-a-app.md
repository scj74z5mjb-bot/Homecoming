# Plan: pasar las maquetas a la app (12 oct 2026)

Para Wilmer y para el chat de la app. Es una lista para tachar.

**No es el spec.** Cada punto pasa al spec antes del código (regla 1) y vos lo aprobás. Los textos de spec que propongo están en la sección 5, listos para pegar cuando digás que sí. Este chat no empuja a las ramas de la app (`arranque-lunes.md`): lo construye el chat de la app.

---

## 0. De dónde parto (medido hoy)

- **La app más nueva es la v7.60** (`origin/proto/v760`, b4fff4e, 8 oct). Hay otra línea: `beta-prueba` (v7.59.1, d525276). Tiene 10 commits que la v7.60 no tiene, pero solo 3 cambian algo propio: la bóveda por contexto (087c583), sin `presupuesto.html` (7bd0d98) y el `noindex` (c79826a). Uno más (fdf6c9c) es la prueba de la bóveda. Otros tres (3222d6a, 94c47e6 y d525276) repiten lo de 46f5f1d, 88ccb74 y 9a964ae de la v7.60, salvo el número del caché (lo comparé con `git show`). Los últimos tres son uniones (da9c321, f54e81c y bee9a6e). Antes de portar hace falta una sola línea.
- **Las maquetas** salen de la v7.57 (`proto/l-cambiar` @ 10ded26). La O trae adentro H2, I, J, K, L, M y N: `docs/investigacion/2026-10-05/finerd/maquetas/O/index.html.patch` (45 bloques, 248,594 bytes).
- **El parche no se aplica sobre la v7.60.** Lo probé con `patch --dry-run` sobre una copia sin la línea del arte: **entran 26 bloques y fallan 19** (16 con `--fuzz=3`). Fallan el diccionario (bloques 7, 9, 11 y 13), Hoy y «Pagos de este mes» (17), Deudas (18), Tu plata (20), las hojas (25–27, 35 —editar una deuda— y 36–38), Armá tu plan (30–32), Ajustes (39) y la bienvenida (15). Se porta por partes, a mano.
- **Textos.** El parche agrega por idioma 161 claves `px_` y 4 sin prefijo (`e3_pct`, `f2_list`, `f2_one`, `r_left`). Entre v7.57 y v7.60 el diccionario en español cambió 23 claves, quitó 9 y agregó 40. Los textos cortos de las maquetas se escribieron sobre la v7.57.
- **Matemática.** Las maquetas no tocan `simulate`: con los mismos datos, N y O dan los mismos 14 montos (`O/NOTAS.md` §3). Solo cambian cuentas S1b (Fase 3) y, si lo decidís, el salario escolar (7c).
- **Horas de trabajo:** **sin plan contra el código todavía**, en todos los puntos. Lo de arriba es tamaño, no tiempo (registro de errores del 3 oct: nunca un rango sin base).

## 1. Cómo se porta (para quien construye)

1. Una versión por fase (tabla de la sección 2) y un commit por punto. El caché sube en cada versión (regla 3).
2. Cada prueba la escribe otro agente leyendo el spec. Antes del arreglo se la ve fallar (regla 12). La suite se lee valor por valor. Después pasan `revisor-iphone` y `revisor-entrega`, y todo va primero a `beta-prueba`.
3. **El andamiaje de las maquetas no entra:**
   - el panel «Variantes», la barra «Maqueta · no es tu app» y la llave `homecoming.v7.maqM`;
   - las clases de variante en `<body>`: `aj-1`/`aj-2`, `yp-*`, `pf-1…4`, `fl-1`/`fl-2`, `caja-1…3`, `menos-texto`, `atras-arriba` y `bienv-1…3`;
   - los helpers dobles (`pxMini`/`pxMiniO`, `pxDuo`/`pxDuoO`, `MT`/`kMT`/`pt`/`tm`), `px_pay_hint` (sin uso) y `.mini-in`.

   Lo elegido queda fijo, sin clase.
4. **Ningún texto entra como `px_…`.** El texto aprobado reemplaza al de la clave de siempre, y la clave vieja se borra si nadie la usa. Antes, cada texto se compara con el de la v7.60 (P25).
5. **Se vuelve a medir en la app** lo que las maquetas ya midieron:
   - `esc()`: N, 52 casos y 0 inyectados (`N/NOTAS.md` §4);
   - sin `(?<`: O, 0;
   - sin colores nuevos: O, los 7 bloques `:root` iguales a la v7.57;
   - letra de 14 px o más y toques de 44 × 44 o más: O, 360 casos y 0 fallas.

   Todo se mide en los dos idiomas (ESTADO §7b, 5 oct).
6. «Sin bajar» se mide con las áreas seguras: 47 px arriba y 34 abajo (`LENGUAJE.md`, «Cómo se mide»).
7. Antes de cada commit, `grep` en `pruebas/` de cada texto o selector que se toca, y esas pruebas se ponen al día en el mismo commit (ESTADO §7b, 3 y 5 oct).

## 2. Versiones (si elegís PM1 «a»: el rediseño entra antes de abrir la beta)

El plan del chat de la app ya numera de la v7.61 a la v7.64 (otra rama, spec 6l U, «Orden de construcción»). Esto lo corre. Lo confirman vos y ese chat.

| Versión | Qué entra | Espera |
|---|---|---|
| v7.61 | Lo del chat de la app: U3 (no perder datos) y U1 (respaldo escondido y apagado). En commits propios: P5 (W23) y P6 (W22), porque dijiste «ya», con sus líneas de spec pegadas antes (5f) | los nombres de los botones de iOS (X4) |
| v7.62 · Piel | Fase 1: P7 a P17 | P1 y P2 (spec) |
| v7.63 · Pantallas | Fase 1b: P18 a P24 | PM2 a PM5, PM7, PM11 y PM14 |
| v7.64 · Textos | Fase 2: P25 a P33 | PM6, PM10, PM12 y PM13 |
| v7.65 · Por día | Fase 3: P34 (S1b) | el spec de S1b (5c) |
| v7.66 | U5 (ingreso sin día fijo) y P35 (salario escolar): `dataSig()` cambia una sola vez | las respuestas del barbero (X3), PM9 |
| v7.67 | U6 (horas) | — |
| v7.68 · Tipo de cambio | X1, en versión propia y chica, si elegís X1-a y X1-c «a» (`propuesta-spec-X1-tipo-de-cambio.md`) | los términos y el token del BCCR |
| v7.69 | U4 («Contanos», guía y encuesta): va de última porque describe la app terminada | todo lo de arriba |

Si elegís PM1 «b» (después de la primera tanda de la beta), las fases 1 a 3 van de la v7.65 en adelante y U4 se rehace después.

**Dependencias de orden:**
- **S1b (v7.65) y U5 (v7.66).** S1b no necesita a U5 para construirse: usa `paydays().days`, y U5 hace que en el modo sin día fijo esa función devuelva el mes del calendario. La dependencia va al revés: el spec de U5 (otra rama, 6l U5, «No cambia la fórmula de `weekAmount()`») y sus pruebas 2 y 3 hablan de «Por semana», y se ponen al día con S1b. Si U5 saliera antes, S1b se construye igual después.
- **P5 y P6 (v7.61)** entran solo si antes se pegan sus líneas de spec (5f, W23 y W22).
- **X1 (v7.68)** no depende del rediseño; va antes de U4 porque la guía de la beta tiene que nombrarlo si se ve en Ajustes.

---

## 3. La lista para tachar

Cada punto dice: código; qué cambia (pantalla y pieza); maqueta; texto nuevo; matemática; pruebas; versión y tamaño. Las líneas son de `app/index.html` en `origin/proto/v760`.

### Fase 0 · Antes del código

- [ ] **P1 · W21 «a»: la regla de la línea 73.** Spec §6, `docs/HOMECOMING-v7-SPEC.md:73` (igual en la otra rama). Pegar el texto 5a. La app no cambia. Ya dijiste «a»: falta tu sí al texto.
- [ ] **P2 · Sección 6m y spec viejo.** Pegar 5b a 5f. En el mismo commit se corrige lo que quedó viejo. Las líneas son del spec de la otra rama (`claude/dreamy-faraday-wt46rh`), que es donde se pega; hasta la l. 700 son iguales en las dos:
  - 6e7 A, l. 231: el recibo con «unos ₡1,376 por día»;
  - 6e9 B, l. 492, 501, 507 y 527: «Por semana»;
  - 6l A, l. 753: «el número grande de Hoy» son las horas;
  - 6l A, l. 756: la puerta «dice qué hay detrás»;
  - 6l F, l. 802: el orden de Hoy;
  - 6l J (otra rama, l. 831–835): la forma D queda fija.

  Ver la tabla de choques.
- [ ] **P3 · Decisiones de la sección 6.** Sin ellas, P18 a P24 no arrancan.
- [ ] **P4 · Una sola línea de la app.** El chat de la app une `beta-prueba` y `proto/v760` (su v7.61). El pase arranca de esa versión, no de la v7.60.

### Fase 1 · Sin matemática ni texto nuevo (piel)

- [ ] **P5 · W23: la raya bajo el monto de «Tu plan» en el recorrido.**
  - Qué cambia: `tourRs()` (l. 1984) devuelve siempre `'D'` y ya no lee `homecoming.proto.resalte`.
  - Maqueta: ninguna. El arreglo de O (quitar `mark:'.big'`) en la v7.60 también quita la etiqueta D, así que no se copia.
  - Texto: no. Matemática: no.
  - Pruebas: `docs/investigacion/2026-10-10/w23-raya-recorrido/w23test.py` (hoy fallan 16 de 24 casos; con el parche, 0). Se ajustan `tourtest.py` (l. 356, 401, 438 y 557) y `etiquetadtest.py`, que guardan las formas A, B, C y E.
  - Versión: v7.61. Tamaño: el parche ya está hecho (una línea); las pruebas, sin plan contra el código todavía. Spec: 5f.
- [ ] **P6 · W22 «a»: la barra del ahorro vuelve a 0 al tocar «Ya pagué».**
  - Qué cambia: `render()` (l. 1620). Cada `.bar i` sale de donde estaba (`BARW`, `O/NOTAS.md` §9, punto 4). Al entrar a la pestaña sigue arrancando de 0.
  - Maqueta: O. Texto: no. Matemática: no.
  - Pruebas: pasar `O/pub/guiones/o3-barra.py` a `pruebas/` (la v7.57 y N fallan 6 de 6; O pasa).
  - Versión: v7.61. Tamaño: sin plan contra el código todavía. Spec: su línea propia en 5f, pegada antes.
- [ ] **P7 · LENGUAJE 23: barras de avance de 18 px** (camino, ahorro y álbum).
  - Qué cambia: CSS (`.bar.thick` y `.ach .steps-count .bar`, `N/NOTAS.md` §2.1).
  - Queda sin respuesta si las barras del carrusel de Deudas (4 px) suben (`M/NOTAS.md` §10 e): PM13.
  - Texto: no. Matemática: no.
  - Pruebas: `margenestest.py`, `botonestest.py` y una medida nueva del alto.
  - Versión: v7.62. Tamaño: sin plan contra el código todavía.
- [ ] **P8 · LENGUAJE 11 y W8 «a»: flechitas en una sola línea.**
  - Qué cambia: el `.chev` de filas, cajitas y hojas termina en ancho − 43 (347 a 390, 277 a 320). La caja de «Cuánto va a cada deuda este mes» pierde borde y relleno: era la excepción, en 332.
  - En «Pagos de este mes» la flechita va pegada al nombre (LENGUAJE 29).
  - Maqueta: N. La medida de las flechitas no está en el repo: se reescribe.
  - Texto: no. Matemática: no.
  - Pruebas: una nueva, de otro agente; `botonestest.py`.
  - Versión: v7.62. Tamaño: sin plan contra el código todavía.
- [ ] **P9 · W7 «a»: las monedas de Ajustes pasan de 35,5 a 44 px de ancho.** CSS de los chips. Pruebas: `botonestest.py`. Versión: v7.62.
- [ ] **P10 · LENGUAJE 15 y L32 5c: albaricoque.**
  - Qué cambia: van en albaricoque «Ya pagué» en toda la app, «Ya lo pagué» (gasto del año) y «Anotar el pago». Los demás botones principales siguen azules.
  - El token `--apricot` no cambia (CLAUDE.md, «Diseño»).
  - Contraste: el texto de «Ya pagué» es `--on-apricot` (#252B3A) sobre `--apricot` (#F1B38C): 7,79:1 con la fórmula de WCAG. Los dos tokens están una sola vez, en el `:root` de l. 22, y el tema claro no los cambia: vale de día y de noche, y pasa 4,5:1. Es cuenta sobre los tokens, no medido en pantalla.
  - Texto: no. Matemática: no.
  - Pruebas: `botonestest.py` y una de contraste.
  - Versión: v7.62. Tamaño: sin plan contra el código todavía.
- [ ] **P11 · LENGUAJE 8 y L32 3a: rótulos.**
  - Los de las cajitas van en minúscula (solo la primera letra en mayúscula). «TU PRÓXIMO PAGO» y los rótulos de tarjetas siguen en mayúscula.
  - Es CSS (`text-transform`): el diccionario no cambia.
  - Pruebas: `grep` en `pruebas/` de las que comparan rótulos.
  - Versión: v7.62.
- [ ] **P12 · LENGUAJE 10: íconos en filas, solo el «?» de «¿Cómo funciona esta pantalla?».** La auditoría lo deja «sin verificar» (`auditoria-feedback.md`, fila 10): primero se cuenta qué filas llevan ícono hoy. Versión: v7.62.
- [ ] **P13 · LENGUAJE 13, W9 «a» y L32 15a: «¿Cómo funciona esta pantalla?» al final de las cuatro pestañas.**
  - Hoy va arriba: `door('tour',t('ct_help')…)`, en `vToday` (l. 1640), `vDebts` (l. 1701), `vSavings` (l. 1789) y `vProgress` (l. 1808).
  - Texto: ya existe (`ct_help`).
  - Pruebas: `tourtest.py` y `hoytest.py`.
  - Versión: v7.62.
- [ ] **P14 · LENGUAJE 16: en las hojas, arte chico y nunca en franja.** Es como en la v7.57 (`M/NOTAS.md` §3, punto 3): queda como regla con su prueba. La franja va con cada pantalla (P18, P19 y P21). Versión: v7.62.
- [ ] **P15 · LENGUAJE 3: densidad dinámica.**
  - Normal; se compacta con alto menor de 700 o ancho menor de 375. Se decide al abrir y al girar (`h-compacta`, `H2/NOTAS.md` §7). No achica la letra.
  - La parte de «letra grande» espera P38 (W12).
  - Pruebas: `margenestest.py` (SE) y una nueva que gira la pantalla.
  - Versión: v7.62.
- [ ] **P16 · LENGUAJE 2, 18 y 29: la cajita, como pieza.**
  - Toda la cajita es un botón, con «›» arriba a la derecha y sin texto de enlace.
  - Rótulo arriba y número debajo, sin espacio de más (`o-gap.py`: 12 px).
  - 2 × 2; en columna debajo de 360 px.
  - Blancas en las pestañas; celestes (`--accent-soft`) en las hojas.
  - Solo la pieza y su CSS; cada pantalla la usa en Fase 1b.
  - Pruebas: pasar `O/pub/guiones/o-gap.py` y `o-desbordes.py`; `botonestest.py`.
  - Versión: v7.62. Tamaño: sin plan contra el código todavía.
- [ ] **P17 · LENGUAJE 29: «‹ Atrás» arriba en la pantalla del respaldo.**
  - Queda detrás de `SW_RESPALDO` (U1): en la beta no se ve.
  - Pruebas: `synctest.py` (con `window.HC_RESPALDO=true`) y `tuitest.py`.
  - Versión: v7.62.

### Fase 1b · Pantallas (con textos que ya existen o que viste en la maqueta)

- [ ] **P18 · Hoy H2 (LENGUAJE 1, 2 y 7).** Cambia `vToday()` (l. 1629–1652).
  - **La tarjeta del pago** (`.focus-card`) lleva arriba el arte de la ventana en franja, el monto grande, «Ya pagué» y «Ver los {n} pagos del mes».
  - **Debajo**, la fila de plata extra.
  - **Las 4 cajitas** (P16): horas, hasta tu día de pago, ahorro de emergencia y cuánto del camino llevás.
  - **Se van** la tarjeta de horas (`#hoursCard`, l. 1643) y la de «Hasta…» (`#untilCard`, l. 1645–1646).
  - **Se quedan:** la tarjeta del nombre, el aviso de compras a cuotas, los próximos pasos y el consejo después de pagar.
  - Las tarjetas de U3 (v7.61) no tienen lugar diseñado (choque C16).
  - Antes hay que decidir C13 (el texto de la fila), C14 (el rótulo), W10 (los avisos) y W11 (el ahorro en ₡0): PM2 a PM5.
  - Texto: ninguno nuevo si se usan `eb_until` y `until_left`. La maqueta usa `r_left` «Te quedan hasta el {payday}», que es nueva y choca con D3.
  - De noche la franja sigue con el sol hasta que exista la ventana con luna (P40).
  - Matemática: no. Los números ya existen: `hoursFloor()`, `freeCash()`, el ahorro y el capital pagado.
  - Pruebas: `hoytest.py`, `journey.py`, `tourtest.py`, `botonestest.py`, `margenestest.py`, `v727test.py`, `v729test.py`, `listatest.py` (l01 y l32), `v758test.py`, `v759test.py` (W1) y `v760test.py`. Otra mide «sin bajar»: el pago y «Ya pagué» enteros a 320 con áreas seguras.
  - Versión: v7.63. Tamaño: sin plan contra el código todavía.
- [ ] **P19 · Deudas (LENGUAJE 4, 5, 9, 17 y 25; W8).** Cambian `vDebts()` (l. 1672) y `shTotal()` (l. 1732).
  - «Debés en total» con franja (el reloj de arena) y velo.
  - Al abrir, carrusel; se cambia con «Ver todas en lista» / «Ver de a una» (`f2_list` y `f2_one`: nuevas, las viste en la maqueta, sin aprobar aparte).
  - En la lista, deslizar una fila muestra «Ya pagué». Viene de E2 y entró en M; lo aprobaste en bloque («lo demás de Deudas en M»), no como punto tuyo: C30.
  - La dona de «Lo que debés, deuda por deuda»: al 72 % del ancho (aro de 278 px a 390), con el % afuera, en tinta y el color al lado. Esa hoja pierde «DEBÉS EN TOTAL» arriba.
  - «Tu plan» y «Cuánto va a cada deuda este mes» van en dos tarjetas (`#planCard` y `#splitCard`).
  - `e3_pct` «{pct}% pagado» es nueva (la viste).
  - **Dependencia:** el rediseño de Tu plan «opción 1» (decidido el 8 oct; otra rama, 6l T, cierre de v7.60, punto 9) no está en la v7.60: no existen `plan_more_to` ni `plan_end_about`. Se construye dentro de la tarjeta nueva, en el mismo paso (C25).
  - Matemática: no.
  - Pruebas: `anillotest.py`, `v758test.py`, `v759test.py`, `v760b.py`, `lista6l` (l06, l08, l09, l12, l24 y l26), `etiquetadtest.py`, `flechatest.py`, `tourtest.py`, `zoomtest.py` y `cuotastest.py`.
  - Versión: v7.63. Tamaño: sin plan contra el código todavía.
- [ ] **P20 · Progreso: estructura (L32 12b, 14b y O3c).** Cambian `vProgress()` (l. 1803), `stkCardHTML()` (l. 2643) y `paysCardHTML()`.
  - La barra de 18 px va dentro de la fila «Cuánto del camino llevás › {pct}%».
  - **La tira de stickers** pasa de grilla fija de 3 (CSS, l. 446: tres columnas con 12 px entre ellas) a carrusel de 26 con el cuarto asomado (O3c). A 390, la tarjeta deja 304 px útiles (`main` con 20 px de cada lado, l. 49; `.card` con 22 px de relleno y su borde, l. 54): cada sticker de la grilla mide unos 93 px ((304 − 24) ÷ 3). Con tres de 93 no hay lugar para que asome un cuarto dentro de la tarjeta; la maqueta O lo resolvió achicándolos a 87. Hay que decidir si la tira puede salir del borde de la tarjeta (PM15).
  - Esto cumple de paso 6l S 4 («la tira se desliza de lado con los 26»), que el spec planeaba en la v7.57 y que no está en el código (C21).
  - «Deshacer el último pago» pasa del botón de arriba de la tarjeta de pagos al final, como fila, con la misma confirmación.
  - Sin stickers en los pagos (14b).
  - Texto: lo de 12b y 13b va en P28.
  - Pruebas: `achtest.py`, `stktest.py`, `v725test.py`, `v727test.py`, `v729test.py`, `lista6l/l10.py`, `tourtest.py` y `wiztest.py`.
  - Versión: v7.63.
- [ ] **P21 · Tu plata: estructura (L32 1b y 4b; 7c, el aguinaldo).** Cambian `moneyTop()` (l. 1759) y la tarjeta del ahorro.
  - «Lo que te queda» con franja. Debajo, la cajita «{eb_until}» (días que faltan y el día).
  - **La cajita «Por semana» no se construye:** la reemplaza «Por día» en P34. Mientras, queda la línea `mn_week` de hoy (l. 1763).
  - **Ahorro (4b):** monto, meses, la barra, «Agregué» y «Usé» debajo de la barra, y dos cajitas: «Siguiente paso ›» y «Entradas y salidas ›». Los textos van en P27.
  - **7c:** la tarjeta «Tu aguinaldo» sale de Tu plata. Su monto y su sugerencia van a la hoja «Lo que te llega al mes», y el paso «Tu aguinaldo» de Hoy abre esa hoja (C31).
  - **El recorrido:** el paso 1 ilumina la tarjeta y las cajitas juntas (`#mnTop`, `O/NOTAS.md` §7, punto 6).
  - Matemática: no.
  - Pruebas: `rtest.py`, `v734test.py`, `paso3test.py`, `qtest.py`, `v727test.py`, `v729test.py`, `hoytest.py`, `tourtest.py` y `v760test.py`.
  - Versión: v7.63.
- [ ] **P22 · Hojas con cajitas (LENGUAJE 18 y 29).**
  - El historial de una deuda (`shHist`, l. 2197), las entradas y salidas (`shFundLog`, l. 1751), ¿Y si…? (`shWhatIf`, l. 2689) y el camino (`shWay`, l. 1816) llevan cajitas celestes.
  - «Sus datos» del gasto del año (`shYearly`, l. 2728) va en 2 × 2, con «Cambiar» de 44 px a 6 px de las cajitas.
  - Pruebas: `v725test.py`, `v729test.py`, `v710.py`, `botonestest.py` y `margenestest.py`.
  - Versión: v7.63 (estructura) y v7.64 (textos).
- [ ] **P23 · «Pagos de este mes» (L32 5c; LENGUAJE 29).** Cambia `shMonth()` (l. 1655).
  - Una fila por deuda: «toca pagar el {día}» a la izquierda y su estado a la derecha.
  - Tocar la fila la elige. La flechita pegada al nombre abre la deuda (botón aparte, de 44 × 44).
  - Un solo «Ya pagué», albaricoque. El calendario y su dibujo se quedan.
  - **Falta un estado:** una deuda pagada a medias (6l S P6, v7.59: `amount` y `part`). La maqueta no lo tiene (C20).
  - Texto: los estados van en P26. Hay dos textos para lector de pantalla sin aprobar (`px_pick_row` y `px_open_debt`).
  - Pruebas: `v759test.py` (P6), `listatest.py`, `ntest.py`, `qtest.py`, `botonestest.py`, `margenestest.py` y `v751/en-03-t1.py`.
  - Versión: v7.63.
- [ ] **P24 · Ajustes aj-2 (LENGUAJE 20, 26 y 29; W18 «b»; W19 «a»).** Cambia `vSettings()` (l. 2750).
  - Una página, sin títulos de grupo.
  - «Datos de ejemplo» es una fila que abre su propia pantalla.
  - La fila «Tu respaldo» solo abre su pantalla, sin estado (W18 b).
  - Al terminar de activar el respaldo quedás en «Tu respaldo» (W19 a).
  - Va junto con tres cosas del chat de la app: U1 esconde el respaldo, U4 agrega «Contanos ›» y U5 agrega el `.seg` del día de pago (C26).
  - Pruebas: `tuitest.py` (u03 y u04), `qtest.py`, `nametest.py`, `journey.py`, `margenestest.py`, `botonestest.py`, `v760test.py`, `seguridadtest.py` y `synctest.py`.
  - Versión: v7.63.

### Fase 2 · Textos que ya aprobaste

- [ ] **P25 · LENGUAJE 19: menos texto** en las hojas, la bienvenida de hoy y Armá tu plan; «¿Cuál me conviene?» se queda igual.
  - Son unas 131 claves de J, K, L y M, más las de N y O en sus puntos.
  - **Medido:** de las 161 `px_`, 71 tienen la misma clave base en la v7.57, y 3 de esas cambiaron después (`f_due`, `rem_hint` y `wi_extra_how`).
  - `px_wz4_why_*` no cubre las ramas nuevas del paso 4 de la v7.58 (`_onb`, «de las que anotaste», W4–W6) ni la regla «solo el ahorro» del cierre de la v7.60 (punto 8).
  - `px_wi_extra_how` nombra «¿Te cayó plata extra?» (C13).
  - El inglés de las 131 no lo revisó una persona (`M/NOTAS.md` §7).
  - Pruebas: `invariantes.py` (paridad), `ttxttest.py`, `v758test.py`, `v758b.py`, `wiztest.py`, `onbtest.py`, `primerusotest.py` y `v729test.py`; `botonestest.py` y `margenestest.py` en los dos idiomas.
  - Versión: v7.64. Tamaño: sin plan contra el código todavía.
- [ ] **P26 · L32 2c y O4c: el estado de cada salida en «Tu mes».**
  - Deudas: «Por pagar» / «Pagadas {n} de {m}» / «Pagadas este mes ✓».
  - Ahorro: «Por apartar» / «Apartado ✓».
  - La fila «Apartá tu ahorro de emergencia» (`mn_o_fund`, l. 787) pasa a «Ahorro de emergencia» (C7).
  - **Regla que falta (propuesta):** una deuda cuenta como pagada con el pago del mes completo (`monthDone`, otra rama 6l T, regla 4); a medias, no.
  - Matemática: no. Cuenta lo que `monthPayments()` (l. 1555) ya da.
  - Pruebas: `rtest.py`, `v734test.py` y `v759test.py`.
  - Versión: v7.64.
- [ ] **P27 · L32 4b, O1a y W3 «a»: la cajita «Siguiente paso».**
  - Dice «faltan {amount}» y debajo el mes en tres letras y el año, sin punto: «ago 2027»; en inglés, «Aug 2027». Con W36 «a» (septiembre), setiembre se escribe «sep».
  - La frase larga va en su hoja.
  - «Agregué» lleva «Cualquier monto cuenta.».
  - A 320 la maqueta lo deja en una línea con «·» (`O/NOTAS.md` §7, punto 3): PM13.
  - Matemática: no. Sale de la cuenta de `sav_goal`.
  - Pruebas: `O/pub/guiones/o2-medidas.py` (3), `v729test.py` y `rtest.py`.
  - Versión: v7.64.
- [ ] **P28 · L32 12b, 13b y W13 «a»: lo que falta, en Progreso.**
  - El tarrito dice «Faltan {n} h para {name}.» (en singular, «Falta 1 h para {name}.»).
  - Debajo de cada sticker que sigue va lo que falta, en minúscula: «falta 1 pago», «faltan {amount}», «faltan {n} h», «falta 1 mes» / «faltan {n} meses».
  - El sticker que es la misma meta del tarrito no lleva línea.
  - Hoy dice lo que llevás («{have} de {need} h», `ach_prog_h`, l. 529): C8.
  - Pruebas: `achtest.py`, `v727test.py` y `lista6l` (l10 y l11).
  - Versión: v7.64.
- [ ] **P29 · L32 6b: «Qué podés mover ›».**
  - Cuando no alcanza, una fila-puerta dentro de «Tu mes» abre tres puertas: bajar el ahorro al mes, bajar lo de más y revisar lo básico. Termina con «Si ni así alcanza, hablá con quien te prestó antes de atrasarte.».
  - Se va el consejo corto de arriba (`r_short_b`, que puso ahí 6l T6).
  - Pruebas: `rtest.py`, `v734test.py` y `paso3test.py`.
  - Versión: v7.64.
- [ ] **P30 · O6c: `f_budget` «Lo de más, al mes» pasa a «Lo de más, a tus deudas».**
  - Es la hoja «Cuánto pago al mes» (l. 865).
  - El inglés que viste choca con 6l F (C29): PM10.
  - Pruebas: `cambiartest.py`, `v758test.py` y `v760test.py` (antes, `grep`).
  - Versión: v7.64.
- [ ] **P31 · N58-5 «b»: «36%» sin espacio.**
  - En español hay 19 claves con espacio antes del %, entre ellas 4 textos de U2 que aprobaste el 6 oct y la frase de 6l A F1. Lista en C5.
  - Pruebas: las que buscan « %»: `v758b.py`, `lista6l` (l09 y l26), `ttxttest.py`, `v759test.py`, `cuotastest.py`, `tui/u18.py`, `cambiartest.py`, `modelosindependientes.py`, `tuitest.py` y `listatest.py`.
  - Versión: v7.64, o sola antes.
- [ ] **P32 · W2 «b»: «Esta deuda ya está en cero.» en un renglón a 390.** La empuja la columna de montos de la lista de Deudas. Prueba nueva en los dos idiomas. Versión: v7.64.
- [ ] **P33 · «Ya pagué» yp-3 (LENGUAJE 21 y 24; W4 «c»; W5 «a»).** Cambia `shPay()` (l. 2157).
  - Monto grande; dos cajitas, «Bajó la deuda» y «Horas a casa»; los intereses y la fecha detrás de «Cambiar intereses o fecha»; «Anotar el pago» en albaricoque.
  - **No se construye hasta resolver C18 y C19.** U2 (v7.59) ya trae el campo de intereses con el interés calculado, y eso cambia lo que decidiste sobre la v7.57.
  - W6 «a» era para el panel de la maqueta: no entra a la app.
  - Texto (W4 c): «Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa.» / «What you pay above the interest lowers your debt and brings hours home.». Es falsa en un préstamo con pólizas y en una tarjeta con comisión (C19). Propuesta, para todos los tipos: «Lo que pagás por encima de los intereses, comisiones y cargos baja tu deuda y trae horas a casa.» / «What you pay above interest, fees and charges lowers your debt and brings hours home.» (texto nuevo, lo aprueba Wilmer).
  - Pruebas: `v759test.py` (U2), `modelo_ind_u2.py`, `campostest.py`, `achtest.py`, `stktest.py`, `botonestest.py`, `margenestest.py` y `N/pub/cierre/g_a1.py`.
  - Versión: v7.64 si se decide; si no, después.

### Fase 3 · Lo que cambia matemática o datos (spec primero y modelo independiente)

- [ ] **P34 · S1b: «Por día» en Tu plata.**
  - Qué cambia: una función nueva, `dayAmount()`, reemplaza a `weekAmount()` (l. 1758) en Tu plata. Una cajita «Por día» se suma a la de P21, y se va la línea `mn_week` (l. 1763).
  - El recorrido de Tu plata (`ct_mn1_b` y `ct_mn1n_b`, l. 787) deja de decir «por semana».
  - Spec: 5c.
  - Matemática: la cuenta es nueva, pero no toca `simulate`, `freeCash()` ni `paydays()`. `mathcheck.py` no cambia; cambia el modelo independiente de `rtest.py`.
  - Texto nuevo, sin aprobar: el rótulo «Por día», «Redondeado», la hoja y el recorrido, con su inglés (5c).
  - Pruebas: una nueva, `pruebas/pordiatest.py`, de otro agente. Se ponen al día `v734test.py`, `rtest.py` y `tourtest.py`, y las pruebas 2 y 3 de U5 (otra rama, 6l U5).
  - Versión: v7.65. Tamaño: sin plan contra el código todavía.
- [ ] **P35 · L32 7c: el salario escolar.**
  - Hoy, en O, se guarda (`S.escolar`) pero no viaja ni cuenta.
  - Para que sea un dato de verdad: va con su año, como `S.aguinaldo`, en `SH_KEYS` (l. 2790), `dataSig()` (l. 1402), `okShared`/`okFile` (l. 2815 y 2829), «Borrar todo» y quizá un paso en enero, como el del aguinaldo (l. 2273).
  - **Antes:** ¿para qué sirve? (PM9).
  - Cambiar `dataSig()` cuesta una vez: se pierde un borrador pausado de Armá tu plan y «Datos de ejemplo» vuelve a preguntar (otra rama, U5, «`dataSig()` cambia una vez»). Por eso va junto con U5.
  - Matemática: no toca `simulate` ni `freeCash()`.
  - Pruebas: `seguridadtest.py`, `synctest.py`, `syncfix.py`, `journey.py` y `v751/r2-08.py`.
  - Versión: v7.66.

### Fase 4 · Espera diseño, arte o tu decisión (no entra en el pase)

- [ ] **P36 · W10 «a»: alguno o todos los avisos vuelven a Hoy** (la tasa supuesta, las compras a cuotas y lo que vale tu hora). La opción «a» decía «Alguno o todos regresan a Hoy (decime cuáles)» (`docs/investigacion/2026-10-09/pendientes-wilmer/datos.py`, l. 93): falta que digás cuáles. En la v7.60 están en la tarjeta de horas (`hours_sub`, l. 781; `hours_cuo`, l. 910). H2 los sacó. No hay maqueta de dónde van: la hace este chat antes de la v7.63 (PM4).
- [ ] **P37 · W11 «b»: la cajita de ahorro con ₡0, con la frase** «Todavía no tenés ahorro de emergencia. Empezá con lo que puedas…» (`datos.py`, l. 99). La frase ya está; falta dónde va, porque entera no cabe en la cajita (l. 97): PM5.
- [ ] **P38 · W12 «b»: la app sigue el tamaño de letra del iPhone.** Choca con 6l A F1 (14, 17 y 22 px fijos) y con LENGUAJE 3. Pide investigar y una maqueta. Sin plan contra el código todavía.
- [ ] **P39 · W41: la dona.** Falta el % en los pedazos chicos (hoy sale solo desde el 8 %), y en tu iPhone la animación «se detenía, cargaba lento o a medias» (6l H). Se mide en el iPhone antes de tocar nada.
- [ ] **P40 · Arte (regla 8):** la ventana con luna (LENGUAJE 6, T2), la casa de noche (W20 «a»: hay que generarla) y la balanza o el chorreador (T3). Los genera el generador de imágenes; el código solo integra.
- [ ] **P41 · Bienvenida viva** (LENGUAJE 30, 31 y 35; W14–W16; T1). Lleva sección propia de spec cuando exista el arte.
- [ ] **P42 · PRO** (L32 8c, 9b, 10b y 11b; S2a). Sigue en 6k «no aprobado» y fuera de la beta (U1). Su maqueta todavía no existe.
- [ ] **P43 · X1: el tipo de cambio.** Documento aparte: `propuesta-spec-X1-tipo-de-cambio.md`.

---

## 4. Tabla de choques

Lo decidido en maquetas que choca con algo escrito en el spec o con la app de hoy. Las líneas de spec son de la otra rama (`claude/dreamy-faraday-wt46rh`), donde se pega; hasta la l. 700 son iguales en las dos. Las de la app son de `app/index.html` en `origin/proto/v760`.

| # | Decidido en maquetas | Choca con | Qué propongo |
|---|---|---|---|
| C1 | W21 «a»: el lenguaje nuevo reemplaza a v6.15 | Spec §6, l. 73 («se conserva tal cual»), l. 75 (la lista de v6.15: eyebrows en mayúscula, ilustración flotada 88×66) y l. 77 («lo único nuevo es el brillo de la lámpara») | Reemplazar l. 73–77 con 5a |
| C2 | S1b «por día» | 6e9 B: l. 492 y 501 («por semana» = 7 × el «por día» del recibo, hacia abajo a miles), l. 507 y la invariante semanal de l. 527. App: `weekAmount()` (l. 1758), `mn_week` (l. 1763), el recorrido `ct_mn1_b` y `ct_mn1n_b` («por semana»). Otra, 6l U5: «No cambia la fórmula de `weekAmount()`»; sus pruebas 2 y 3 hablan de «Por semana» | 5c; P34 |
| C3 | S1b «redondeado» (a la centena) | El recibo «unos ₡1,376 por día» sin redondear (6e7 A, l. 231; clave `r_day`). **Pero el recibo ya no existe en la app:** 6l T6 A (v7.57) quitó `shUntil()` y casi todas las claves `r_*` (quedan `r_change`, `r_h_short` y `r_short_b`, que no hablan de «por día»), y en la v7.60 no hay ningún «por día» (lo busqué). Dos números para lo mismo solo saldrían si la hoja de la cajita muestra la división sin redondear | Un solo número en toda la app: el redondeado. La hoja muestra lo que te queda, los días y «Por día, redondeado» (5c) |
| C4 | O2c (÷ los días que faltan) | En pausa por la matemática; la reemplazan S1b y S2a (libro, O2). En la maqueta O sigue la cajita «Por semana» con `px_wk_sheet` («repartido en las semanas hasta que te paguen»), que describe la cuenta de O2c, no la de la app (`O/NOTAS.md` §5, punto 2) | `px_wk_sheet` no entra |
| C5 | N58-5 «b»: «36%» sin espacio | 19 claves en español con espacio: `st_rate_b`, `apr_note`, `wz_rate_unknown_h`, `wz4_why_aval`, `wz4_why_aval_tiny`, `wz4_why_aval_costs` y sus 3 `_onb`, `demo_cards_b`, `demo_house_b`, `demo_cuotas_b`, `ob_reveal_hint`, `tip05`, `tip23` y los 4 `pay_int_est_*` de U2 (aprobados el 6 oct). En el spec, 6l A F1 «Supuse un 20 % de interés al año». En inglés no hay ninguna con espacio | Sin espacio en las 19 (P31). La Ortografía de la RAE recomienda el espacio, pero la app ya usa «36%» en 12 claves y vos ya lo decidiste |
| C6 | 7c: «Salario escolar (llega en enero)» | No está en `SH_KEYS` (l. 2790), `dataSig()` (l. 1402), `okShared`/`okFile` (l. 2815 y 2829) ni en «Borrar todo». El spec no dice qué hace (6e9 B solo lo nombra en el calendario tico, l. 515). En O se guarda y no cuenta ni viaja | PM9; P35 |
| C7 | 2c: la fila pasa a «Ahorro de emergencia» | Falta su inglés aprobado. La maqueta usa «Emergency savings», el mismo de `eb_fund` (l. 770) y `grp_cushion` (l. 523) | Usar «Emergency savings», que ya está en la app |
| C8 | 13b: lo que falta debajo de los stickers, en minúscula | Hoy dice lo que llevás: «{have} de {need} h» y «{have} de {need} meses» (`ach_prog_h`/`ach_prog_m`, l. 529). Aprobaste los de meses (W13 «a»); «falta 1 pago», «faltan {amount}» y «faltan {n} h» los viste en O, sin aprobarlos aparte. El carrusel «del tamaño de antes» (O3c) choca con la v7.60 (C21) | P28; PM12 |
| C9 | 14b sin stickers en los pagos | La opción 14b de la página traía «el sticker en el pago que cierra una deuda» (`finerd/reports/Rediseño del presupuesto y Progreso.md`, l. 138); vos la elegiste **sin** él. La v7.60 no pone stickers en los pagos | El spec lo dice explícito (5e), para que nadie construya la 14b de la página |
| C10 | W23: la app usa siempre la forma D | El spec de `proto/v760` (l. 825) dice «sin valor o con otro, A», y el código dice D (l. 1984). `tourtest.py` y `etiquetadtest.py` guardan A, B, C y E. El arreglo de O (quitar `mark:'.big'`) en la v7.60 también quita la etiqueta | 5f; P5 |
| C13 | H2 (7 oct): la fila «¿Te cayó plata extra?» | D10 y T3 (6 oct, «sí a todos»), construidos en la v7.58: `extra_door` «Anotar un pago extra» (l. 779) y la hoja con el mismo nombre. `px_wi_extra_how` cita el texto viejo | Recomiendo «Anotar un pago extra» en la fila de H2: D10 fue una decisión de texto, después de medir la confusión; H2 decidió el lugar. PM2 |
| C14 | La cajita con «Hasta que te paguen» | D3 (P3 A, v7.58): `eb_until` y `ct_today3_t` dicen «Hasta tu día de pago» (l. 782). En U5, sin día fijo: «Lo que te queda este mes». `r_left` y `px_until_day` de la maqueta dicen «hasta el {payday}» | El rótulo de D3. PM3 |
| C15 | LENGUAJE 2: la cajita sin texto de enlace | 6l A F4, l. 756: «Toda puerta … dice qué hay detrás. Se toca la fila, no la tarjeta entera» | Una excepción escrita: la cajita entera es puerta y su rótulo dice qué es (5b, 6m.2) |
| C16 | H2: pago, fila de plata extra, cajitas 2 × 2 | 6l F, l. 802, el orden de Hoy (el nombre, el pago, la plata extra, cuotas, horas, «Hasta…»). U3 (v7.61) agrega dos tarjetas en Hoy («Ponela en tu inicio» y la copia cada 30 días) que H2 no tiene | Orden nuevo en 6m.1; maqueta con las tarjetas de U3 antes de la v7.63 |
| C17 | H2: lo grande es el pago y las horas van en una cajita | 6l A D2-A, l. 753: las horas son «el número grande de Hoy (la cara del producto)». Ya lo había cambiado 6l A F4 (Hoy A, «primero el pago») | Corregir l. 753 |
| C18 | W5 «a»: «—» en las cajitas de yp-3 hasta tocar intereses | U2 (v7.59): el campo de intereses ya arranca con el interés calculado (`payInt`, l. 2170; `pay_int_est_*`). El «—» tapaba un dato falso con intereses en 0 (`N/NOTAS.md` §9.1), y con U2 ese dato ya no es 0 | Volver a preguntarte: recomiendo los números calculados, con la línea de U2 debajo. PM6 |
| C19 | W4 «c»: la frase F3, «por encima de los intereses» | U2, regla 8: cuando hay interés calculado, `pay_int_est_*` reemplaza a `pay_hint`, así que F3 casi no saldría. Además F3 es falsa en un préstamo con pólizas y en una tarjeta con comisión: la hoja solo pregunta «Pólizas y cargos» en préstamos (`M/NOTAS.md` §10 b, l. 344). `N/NOTAS.md` l. 98 ya pedía «intereses, comisiones y cargos» | F3 debajo de las cajitas, con una frase cierta para todos: «Lo que pagás por encima de los intereses, comisiones y cargos baja tu deuda y trae horas a casa.» / «What you pay above interest, fees and charges lowers your debt and brings hours home.» (texto nuevo, lo aprueba Wilmer). PM6 |
| C20 | 5c: el estado «Por pagar» / «Pagado ✓» | 6l S P6 (v7.59): un pago a medias deja `amount` (lo que falta) y `part` (lo pagado). La maqueta salió de la v7.57 y no tiene estado para eso | Un tercer estado, «Faltan {amount}» (texto nuevo). PM7 |
| C21 | O3c: carrusel con el cuarto asomado | La v7.60 tiene una grilla fija de 3 (CSS, l. 446; `stkCardHTML`, l. 2643). 6l S 4 (l. 1018) dice que la tira de 26 se desliza y la planeaba para la v7.57 (l. 1086); en el código no está | P20 construye las dos cosas |
| C22 | W12 «b»: seguir la letra del iPhone | 6l A F1, l. 743: escala fija de 14, 17 y 22 px. LENGUAJE 3: «a quien tiene letra grande no se le achica la letra» | P38 |
| C23 | W10 «a»: alguno o todos los avisos vuelven a Hoy (falta cuáles) | H2 los sacó; no hay maqueta | P36 |
| C24 | LENGUAJE 19: menos texto (161 `px_` sobre la v7.57) | La v7.58 a la v7.60 cambiaron 23 claves, quitaron 9 y agregaron 40, entre ellas las ramas del paso 4 y «de las que anotaste». El inglés de 131 no lo leyó una persona | P25: una por una |
| C25 | LENGUAJE 25: «Tu plan» y «Cuánto va» en dos tarjetas | Tu plan «opción 1» (otra, 6l T, cierre de v7.60, punto 9; decidido el 8 oct) cambia el contenido de esa tarjeta y no está en la v7.60 | Construir las dos juntas (P19) |
| C26 | Ajustes aj-2 | U1 (otra, 6l U1): `SW_RESPALDO=false` esconde «Tu respaldo» en la beta. U4: «Contanos ›» al final de Ajustes. U5: el `.seg` del día de pago | La maqueta de aj-2 se rehace con esas tres cosas antes de la v7.63 |
| C27 | S1b y las cajitas de Tu plata | U5 sin día fijo: `paydays()` devuelve el mes del calendario y el rótulo es `eb_until_nf` | 5c lo cubre: en ese modo, ÷ los días del mes |
| C28 | LENGUAJE 34: nada de «la app no ve lo que gastás» como si fuera para siempre | Spec 6e9 B, l. 501 («la app no ve lo que gastás»). En la app solo queda `ct_today2_b` «La app no ve tu banco.» (l. 774; T5, aprobado) | Borrar la frase del spec. `ct_today2_b`: te pregunto si pasa a «Por ahora, la app no ve tu banco.» (leve) |
| C29 | O6c en inglés | La página de preguntas mostró «Extra, toward your debts» (`preguntas-O/build.py`, l. 70). 6l F: en inglés, lo de más es «what you add on top», nunca «extra». Hoy `f_budget` en inglés es «On top, a month» | «On top, toward your debts» (sin aprobar). PM10 |
| C30 | Deslizar una fila de Deudas para «Ya pagué» (E2, puesto en M) | No está en el spec. El gesto de borde del iPhone para ir atrás (6e7 A) también es un deslizamiento: hay que probar que no se crucen | Escribirlo en 6m y probarlo en el iPhone. PM11 |
| C31 | 7c: el aguinaldo sale de Tu plata | 6e9 B, punto 4 (l. 510): «el ahorro…, los gastos del año y el aguinaldo» quedan en Tu plata | Corregir 6e9 B, punto 4 |
| C32 | LENGUAJE 29: «el estado del respaldo se ve al entrar» | W18 «b»: la fila solo abre su pantalla | Resuelto: el estado se ve dentro de la pantalla del respaldo |

C11 y C12 se quitaron: repetían C13 y C14. Los números no se renumeran.

---

## 5. Textos de spec propuestos (para pegar cuando digás que sí)

Marcas: **[sin aprobar]** = texto de pantalla nuevo que no aprobaste palabra por palabra; **[ya en la app]** = texto que ya existe en la v7.60; **[por decidir]** = regla o pieza sin decisión tuya. Lo que no lleva marca sale de una decisión tuya, con su código.

### 5a. Reemplazo de la regla de §6 (líneas 73 a 77, las tres)

Lugar: `docs/HOMECOMING-v7-SPEC.md`, «## 6. Sistema visual», l. 73–77 (en la otra rama, las mismas líneas).

> Regla (Wilmer, 10 oct, W21 «a»): se reemplaza la regla del 25 set «el lenguaje visual de v6.15 se conserva tal cual». Lo que cambia está en 6m (maquetas N y O, decisiones del 7 al 10 oct). W21 solo quitó la regla: lo demás de v6.15 que ninguna decisión toca se conserva.
>
> **Se conserva** (ninguna decisión lo cambia):
> - los tokens de color claro y oscuro, sin cambiar ningún valor (`--ink`, `--card`, `--hair`, `--cta` índigo, `--apricot`, `--green`, `--accent-soft`…);
> - Georgia para titulares, con tracking cerrado, y la letra del sistema para lo demás; los números grandes en sans a 700; la escala de 6l A F1 (14, 17 y 22 px);
> - las tarjetas con borde fino, radio 20 y sin sombra;
> - la tarjeta de foco en `--accent-soft` con borde índigo;
> - los chips de 10 px y los botones de 13 px (como dice la l. 75);
> - las filas numeradas 01/02/03 de «Tus próximos pasos»;
> - el héroe de Progreso (hoy el tarrito: 6b, l. 82, ya cambió la lámpara);
> - el arte del generador de imágenes, con su versión de noche (regla 8).
>
> **Cambia, con decisión** (detalle en 6m):
> - los rótulos de las cajitas van en minúscula; los demás eyebrows siguen en mayúscula (LENGUAJE 8; L32 3a);
> - la ilustración flotada de 88×66: en las tarjetas grandes de las pestañas pasa a franja (LENGUAJE 1 y 17); en las hojas sigue chica, arriba a la derecha (LENGUAJE 16);
> - las cajitas 2 × 2 (LENGUAJE 2 y 18);
> - las flechitas en una sola línea (LENGUAJE 11);
> - «Ya pagué», «Ya lo pagué» y «Anotar el pago» en albaricoque (LENGUAJE 15; L32 5c);
> - las barras de avance de 18 px (LENGUAJE 23);
> - la densidad dinámica (LENGUAJE 3);
> - las monedas de Ajustes de 44 px de ancho (W7 «a»).
>
> **Sin decisión todavía:**
> - la ilustración en las tarjetas que no son las grandes de las pestañas (Progreso, Ajustes…): ¿flotada como hoy? [por decidir];
> - la tarjeta de foco de Hoy con la franja adentro: ¿sigue en `--accent-soft` con borde índigo? [por confirmar en la maqueta H2];
> - la letra del iPhone (W12 «b») [por diseñar].
>
> Se quita, porque ya no es cierta, la frase de la l. 77 «Lo único nuevo en lo visual es el brillo de la lámpara proporcional al siguiente logro». Se queda la que sigue: todo cambio visual nuevo se propone en este documento y Wilmer lo aprueba antes de tocar el CSS.

### 5b. Sección nueva: «6m. Lenguaje de diseño (maquetas N y O, decisiones del 7 al 10 oct)»

Lugar: antes de «## 7. Proceso» (l. 1111 en esta rama; l. 1949 en la otra).

> ## 6m. Lenguaje de diseño (maquetas N y O, decisiones del 7 al 10 oct)
>
> Base: `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` (las palabras de Wilmer) y las maquetas N y O. Manda sobre 6l cuando choca; los choques están en `docs/investigacion/2026-10-12/plan-maquetas-a-app.md` §4.
>
> **6m.1 · Hoy (LENGUAJE 1 y 7).** De arriba abajo: la tarjeta del pago (el arte de la ventana en franja, «TU PRÓXIMO PAGO», el monto grande, «Ya pagué» y «Ver los {n} pagos del mes» adentro); debajo, la fila de plata extra; las cuatro cajitas; los próximos pasos; «¿Cómo funciona esta pantalla?» al final. El pago y «Ya pagué» se ven sin bajar; lo demás puede pedir bajar. Reemplaza el «Orden en Hoy» de 6l F. Dónde van la tarjeta del nombre, el aviso de cuotas y las tarjetas de U3: [por decidir]. Los avisos de W10: dijiste «a» (alguno o todos vuelven a Hoy); falta cuáles y dónde [por decidir].
>
> **6m.2 · Cajitas (LENGUAJE 2 y 18).** Una cajita es un botón entero, con «›» arriba a la derecha y sin texto de enlace; su rótulo dice qué es (excepción a la puerta única de 6l A F4). Van en 2 × 2; debajo de 360 px de ancho, en columna. Blancas en las pestañas, celestes (`--accent-soft`) en las hojas. En Hoy: horas de trabajo, hasta tu día de pago, ahorro de emergencia, cuánto del camino llevás. En las hojas: el historial de una deuda, entradas y salidas, ¿Y si…?, el camino, y «Sus datos» del gasto del año en 2 × 2, con «Cambiar» de 44 px a 6 px de las cajitas.
>
> **6m.3 · Densidad (LENGUAJE 3).** Siempre normal. Con pantalla de menos de 700 px de alto o de 375 de ancho se compacta, y se decide al abrir y al girar, no al bajar. Nunca se achica la letra: se quita relleno o las cajitas van en columna. La letra del iPhone: W12 «b» [por diseñar].
>
> **6m.4 · Deudas (LENGUAJE 4, 5, 9, 17 y 25).** «Debés en total» con el arte en franja y un velo que deja el texto en 4,5:1 o más. Las deudas arrancan en carrusel y cambian a lista con un toque; en la lista, deslizar una fila a la izquierda muestra «Ya pagué» [por confirmar: PM11]. «Tu plan» y «Cuánto va a cada deuda este mes» son dos tarjetas; la caja de la segunda no lleva borde ni relleno (W8 «a»).
>
> **6m.5 · La dona (LENGUAJE 5, 9 y 22).** Ocupa cerca del 72 % del ancho, con el total en el centro. Los porcentajes van afuera, en tinta, con el color al lado del número, nunca debajo de la letra. La hoja no repite «DEBÉS EN TOTAL» arriba del título. Los porcentajes de los pedazos chicos y la animación: W41 [por medir].
>
> **6m.6 · Arte (LENGUAJE 6, 16 y 17).** En las tarjetas grandes de las pestañas (Hoy, Deudas, Tu plata) el arte va en franja; en las hojas, chico a la derecha, nunca en franja. De noche cada franja tiene su versión (la ventana con luna, por generar: hasta entonces sale el sol). El código no dibuja (regla 8).
>
> **6m.7 · Rótulos (LENGUAJE 8 y L32 3a).** Los de las cajitas van con mayúscula solo en la primera letra. «TU PRÓXIMO PAGO» y los rótulos de las tarjetas van en mayúscula.
>
> **6m.8 · Íconos (LENGUAJE 10).** En las filas, solo el «?» de «¿Cómo funciona esta pantalla?».
>
> **6m.9 · Flechitas (LENGUAJE 11 y 29).** Todas terminan en la misma línea: ancho − 43 px (347 a 390, 277 a 320), el borde de adentro de las tarjetas. En «Pagos de este mes», la flechita va pegada al nombre de la deuda.
>
> **6m.10 · Botones (LENGUAJE 15 y L32 5c).** «Ya pagué» va en albaricoque en toda la app, igual que «Ya lo pagué» (gasto del año) y «Anotar el pago». Los demás botones principales, azules. El token no cambia.
>
> **6m.11 · «¿Cómo funciona esta pantalla?» (LENGUAJE 13; W9 «a»; L32 15a).** Al final de las cuatro pestañas, con el «?».
>
> **6m.12 · Menos texto (LENGUAJE 19).** Las hojas, la bienvenida y Armá tu plan usan los textos cortos aprobados el 7 oct; «¿Cuál me conviene?» queda como en 6l T1. Cada texto corto se compara con el de la versión vigente antes de entrar.
>
> **6m.13 · Ajustes (LENGUAJE 20, 26 y 29; W18 «b»; W19 «a»).** Una sola página, sin títulos de grupo y en grande. Solo sale a una hoja o pantalla lo que pide escribir un valor, el flujo de la clave del respaldo o confirmar un borrado. «Datos de ejemplo» es una fila que abre su propia pantalla. «Tu respaldo» es una fila que solo abre su pantalla, sin estado; al terminar de activar el respaldo, la persona queda en «Tu respaldo». Mientras `SW_RESPALDO` esté apagado (6l U1), la fila no se ve. «‹ Atrás» va arriba, también en el respaldo. Las monedas miden 44 px de ancho (W7 «a»).
>
> **6m.14 · «Ya pagué» (LENGUAJE 21 y 24; W4 «c»; W5).** La hoja es yp-3: monto grande, dos cajitas («Bajó la deuda», «Horas a casa»), y los intereses y la fecha detrás de «Cambiar intereses o fecha». La frase que elegiste (F3, W4 «c»): «Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa.» Es falsa en un préstamo con pólizas y en una tarjeta con comisión. Propuesta: «Lo que pagás por encima de los intereses, comisiones y cargos baja tu deuda y trae horas a casa.» / «What you pay above interest, fees and charges lowers your debt and brings hours home.» [texto nuevo, lo aprueba Wilmer]. Las cajitas con U2: [por decidir, PM6].
>
> **6m.15 · Barras de avance (LENGUAJE 23).** 18 px en el camino, el ahorro de Tu plata y el álbum. Al volver a dibujar, una barra sale de donde estaba y se mueve solo hasta el valor nuevo; al entrar a la pestaña arranca de 0 (W22 «a»).
>
> **6m.16 · No se hace (LENGUAJE 22).** Las horas como cifra gigante en Hoy; los «sobres» del BCR como dirección; los porcentajes dentro del aro de la dona.
>
> **6m.17 · Bienvenida (LENGUAJE 29 a 31 y 35; W14).** Hasta que exista el arte nuevo, la de hoy. Lo elegido para la bienvenida viva (casa al 93 % con franja de calle, el carrito que pasa de largo, de noche sin luces, «Empezar» acerca a la puerta, cielo de color, un loop largo de unas 8 cosas, y la bici apoyada en la pared con otro carro que cae en un hueco) va en su propia sección cuando haya arte (regla 8).
>
> **6m.18 · Tu plata, Progreso y Pagos de este mes:** L32, abajo (5e). «Por día»: 6m S1 (5c).

### 5c. S1b, con la cuenta exacta

Lugar: dentro de 6m, después de 6m.18. En 6e9 B (l. 492, 501, 507 y 527) se agrega «reemplazado por 6m S1».

> ### 6m S1 · «Por día» en Tu plata (S1b; Wilmer, 10 oct: «S1b · 1 por día»)
>
> Reemplaza «Por semana» de 6e9 B (puntos 1 y 2) y la línea `mn_week` de 6l R.
>
> - **Qué se ve.** Debajo de «Lo que te queda», la cajita «Por día» / «Per day» con «unos {amount}» / «about {amount}» y una línea chica: «Redondeado» / «Rounded» [texto nuevo, sin aprobar]. Al lado va la cajita de los días hasta tu día de pago.
> - **La cuenta.** Lo que te queda del período (`freeCash()`) ÷ los días del período, de un pago al siguiente (`paydays().days`: del último día de pago al siguiente; en el modo sin día fijo de 6l U5, los días del mes del calendario). **Nunca ÷ los días que faltan:** esa cuenta (O2c) promete plata ya gastada.
> - **El redondeo.** Hacia abajo: a la centena en colones (₡1,376 → ₡1,300) y a la unidad en las demás monedas ($27.07 → $27). Así nunca promete más de lo que queda.
> - **Fórmula.** `dayAmount() = free > 0 ? floor(floor(free ÷ pd.days) ÷ st) × st : 0`, con `st` = 100 en ₡ y 1 en las demás. Reemplaza a `weekAmount()` en Tu plata; `weekAmount()` se borra si nada más la usa.
> - **Cuándo no sale.** Si lo que te queda es 0 o menos, o si la cuenta da 0 (en colones, menos de ₡100 por día: con 30 días, menos de ₡3,000 en el mes), la cajita no sale. Que la otra cajita quede sola y ancha es lo que hizo la maqueta O, no una decisión tuya [por decidir].
> - **Invariantes que se prueban:** `dayAmount() × pd.days ≤ freeCash()`; la cajita y su hoja dicen el mismo número; en el modo sin día fijo da lo mismo que con `payday: 1`.
> - **La palabra.** «Redondeado» (Wilmer: «Lo de hacia abajo a la centena, apesta… algo como: redondeado»). La cuenta sigue yendo hacia abajo. Riesgo dicho: quien divide con calculadora ve 1,376 y lee «redondeado» en 1,300, cuando al más cercano sería 1,400. Se prueba con 5 personas.
> - **Lo que no se dice.** Nada de «la app no ve lo que gastás»: la app nativa podrá ver gastos (Wilmer, 10 oct). La hoja dice lo que hace la cuenta, en presente.
> - **La hoja de la cajita.** Tres filas: «Lo que te queda» / «What you have left» [ya en la app, `mn_left_eb`] {free} · «Días, de un pago al siguiente» / «Days, from one payday to the next» {days} · «Por día, redondeado» / «Per day, rounded» {amount}. Cierre: «Si un día gastás más, a los otros les toca menos.» / «If you spend more one day, the others get less.» [texto nuevo, sin aprobar]. No muestra la división sin redondear: en toda la app hay un solo número para «por día».
> - **El recibo.** La frase «Si lo repartís parejo, son unos {amount} por día» (6e7 A, l. 231; clave `r_day`) ya no está en la app: 6l T6 A la quitó en la v7.57, con `shUntil()`. Se tacha de 6e7 A y de 6e9 B. Si algún día vuelve, usa `dayAmount()` y dice «Redondeado».
> - **Tu pregunta, todavía sin responder (libro, S1): ¿«por día» es para quien gana al día?** Mi propuesta: es para todas las personas, y quien gana al día tiene su propio modo (6l U5), donde «por día» usa los días del mes [por decidir].
> - **El recorrido** cambia «por semana» por «por día» [texto nuevo, sin aprobar]. `ct_mn1_b`: «Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por día. Tu ahorro de emergencia sigue aquí, más abajo.» / «It is what is left of the month for what is not in your essentials, and how much that is per day. Your emergency savings are still here, further down.» `ct_mn1n_b`: «Anotá lo básico y te decimos cuánto te queda del mes y por día. Tu ahorro de emergencia sigue aquí, más abajo.» / «Add your essentials and we will tell you what is left of the month and per day. Your emergency savings are still here, further down.»
> - **Pruebas.** `pruebas/pordiatest.py`, de otro agente desde este texto: períodos de 28, 29, 30 y 31 días; ₡ y $; cero, negativo y la frontera de ₡100 × días. Tiene que fallar con dos cambios hechos a propósito: ÷ los días que faltan, y redondeo al más cercano. `rtest.py` (modelo independiente), `v734test.py` y `tourtest.py` se ponen al día; las pruebas 2 y 3 de 6l U5 dicen «Por día».
> - **El PRO (S2a, aparte, sin decidir):** si también dice «por día», no necesita el tope de 7 días: (lo que queda − lo gastado) ÷ los días que faltan × los días que faltan nunca pasa de lo que queda.

**Mi recomendación sobre el recibo: todo redondeado, un solo número.**
- La otra opción (recibo exacto y cajita redondeada, diciéndolo) deja dos números para lo mismo. W1 y 6l R costaron trabajo justo para que Hoy, el recibo y Tu plata dijeran lo mismo.
- Pide más palabras, y vos te inclinás por menos.
- Y hoy no hay recibo que mantener.
- Con la calculadora, lo que te queda ÷ los días da igual o más que el número de la cajita, y «Redondeado» explica la diferencia.

### 5d. O1a, O3c, O4c y O6c (con su inglés)

Lugar: dentro de 6m, después de S1.

> **6m O · Respuestas a la maqueta O (9 oct).**
> - **O1a.** En la cajita «Siguiente paso» del ahorro: «faltan {amount}» y, debajo, el mes en tres letras y el año, sin punto («ago 2027»). En inglés, «{amount} to go» y debajo «Aug 2027». Con «septiembre» (W36 «a»), «sep». A 320 px: [por confirmar si va en una línea con «·», como en la maqueta].
> - **O3c.** En Progreso, los stickers en carrusel: los 26 (los ganados, los que siguen y, al final, las sorpresas sin ganar, como en el álbum; 6l S 4), con el cuarto asomado. Se desliza de lado sin mover la página; al abrir se ve lo mismo que hoy; con «reducir movimiento», sin animación. El tamaño [por decidir, PM15]: con el de hoy (unos 93 px a 390) el cuarto no asoma dentro de la tarjeta; o la tira sale del borde de la tarjeta, o los stickers se achican (la maqueta O: 87 px).
> - **O4c.** En «Tu mes», la fila del ahorro dice «Por apartar» / «To set aside» cuando en el período no apartaste nada, y «Apartado ✓» / «Set aside ✓» cuando sí [ya en la app, `mn_o_fund_done`].
> - **O6c.** En la hoja «Cuánto pago al mes», `f_budget` pasa de «Lo de más, al mes» a «Lo de más, a tus deudas». En inglés: «On top, toward your debts» [sin aprobar: la página mostró «Extra, toward your debts», que choca con 6l F].

### 5e. L32 (1b a 15a) como reglas

Lugar: dentro de 6m, después de 6m O.

> **6m L32 · Tu plata y Progreso (Wilmer, 9 oct: «1b · 2c · 3a · 4b · 5c · 6b · 7c · 8c · 9b · 10b · 11b · 12b · 13b · 14b · 15a»).**
> - **1b.** «Lo que te queda», con franja, y dos cajitas debajo: «Por día» (6m S1) y la de los días hasta tu día de pago. Sin la línea `mn_week`.
> - **2c.** Cada salida de «Tu mes» dice su estado. Deudas: «Por pagar» / «To pay» y «Pagadas {n} de {m}» / «Paid {n} of {m}» [texto nuevo, sin aprobar], y «Pagadas este mes ✓» / «Paid this month ✓» [ya en la app, `mn_o_debts_done`]. Ahorro: O4c. Una deuda cuenta como pagada con el pago del mes completo (`monthDone`); a medias, no [regla propuesta, por decidir]. «Lo básico» y «Gastos del año» conservan su bajada. La fila se llama «Ahorro de emergencia» / «Emergency savings» [ya en la app, `eb_fund`].
> - **3a.** Los rótulos de las tarjetas, en mayúscula.
> - **4b.** Ahorro: el monto grande, «{n} meses de lo básico», la barra de 18 px con sus marcas, y «Agregué» y «Usé» debajo de la barra. Debajo, dos cajitas: «Siguiente paso ›» / «Next step ›» [texto nuevo, sin aprobar: hoy solo existe dentro de frases como «Siguiente paso: un mes»] con la meta y O1a, y «Entradas y salidas ›» / «Money in and out ›» [ya en la app, `fl_h`] con cuántas hay. «Agregué» dice «Cualquier monto cuenta.» / «Any amount counts.» (W3 «a»). Sin espacio de más arriba del monto (O5a).
> - **5c.** «Pagos de este mes»: una fila por deuda, con «toca pagar el {día}» a la izquierda y el estado a la derecha. Tocar la fila la elige (borde `--accent`, fondo `--accent-soft`); la flechita pegada al nombre abre la hoja de la deuda (un botón aparte de 44 × 44). Un solo «Ya pagué», albaricoque. El calendario y su dibujo se quedan. El estado de una deuda pagada a medias: [por decidir, PM7].
> - **6b.** Cuando no alcanza: dentro de «Tu mes», la fila-puerta «Qué podés mover ›» / «What you can move ›» abre tres puertas: «Bajar el ahorro al mes» / «Lower monthly savings», «Bajar lo de más» / «Lower what you add on top» y «Revisar lo básico» / «Review your essentials» [texto nuevo, sin aprobar]. Termina con «Si ni así alcanza, hablá con quien te prestó antes de atrasarte.» / «If it still falls short, talk to whoever lent you the money before you fall behind.» [ya en la app: es la segunda frase de `r_short_b`]. Al cerrar cada puerta se vuelve ahí. El consejo corto de arriba (`r_short_b`) sale.
> - **7c.** El aguinaldo (el monto, su frase y la sugerencia) vive en la hoja «Lo que te llega al mes»; el paso «Tu aguinaldo» de Hoy abre esa hoja. Corrige 6e9 B, punto 4. La fila opcional «Salario escolar (llega en enero)»: [por decidir qué hace, PM9].
> - **8c, 9b, 10b y 11b.** Son del PRO (6k, sin aprobar). No entran en la app gratis ni en la beta.
> - **12b.** El tarrito dice «Faltan {n} h para {name}.» / «{n} h to go for {name}.» y, en singular, «Falta 1 h para {name}.» / «1 h to go for {name}.» [texto nuevo, sin aprobar palabra por palabra: salió de la opción 12b que elegiste]. La barra de 18 px va dentro de la fila «Cuánto del camino llevás › {pct}%».
> - **13b.** Debajo de cada sticker que sigue, lo que falta, en minúscula: «falta 1 pago» / «1 payment to go», «faltan {n} pagos» / «{n} payments to go», «faltan {amount}» / «{amount} to go», «falta 1 h» / «1 h to go», «faltan {n} h» / «{n} h to go», «falta 1 mes» / «1 month to go», «faltan {n} meses» / «{n} months to go». Los de meses los aprobaste (W13 «a»); los otros son [texto nuevo, sin aprobar]. El sticker que es la meta del tarrito no lleva línea. Se deslizan en carrusel (O3c).
> - **14b.** «Deshacer el último pago» va al final de la tarjeta de pagos, como fila, con la misma confirmación. **Sin** sticker en los pagos (la 14b de la página lo traía; Wilmer lo quitó).
> - **15a.** «¿Cómo funciona esta pantalla?» al final, con el «?» (6m.11).

### 5f. W23 y W22

Lugar: W23 al final de 6l J (en la otra rama, después de la l. 835); W22 justo después. Las dos se pegan antes de la v7.61.

> **W23 (Wilmer, 10 oct: «w23 se arregla ya»; «maqueta, la raya se va con la etiqueta»).** En la app, el monto de «Tu plan» en el recorrido lleva solo la forma D, la etiqueta «Esto pagás / al mes». La app ya no lee `localStorage['homecoming.proto.resalte']`: A, B, C y E quedan como historia y ninguna raya sale aunque haya algo guardado. Prueba: `w23test.py`; `tourtest.py` y `etiquetadtest.py` dejan de probar A, B, C y E.
>
> **W22 (Wilmer, 10 oct: «a»).** Una barra de avance (el ahorro de emergencia y las demás) no vuelve a 0 cuando la pantalla se dibuja otra vez, por ejemplo al tocar «Ya pagué»: sale de donde estaba y se mueve hasta el valor nuevo. Al entrar a la pestaña arranca de 0, como hoy. Prueba: `o3-barra.py` de la maqueta O, pasada a `pruebas/`.

---

## 6. Lo que necesita tu decisión antes de empezar (en orden)

Los códigos del libro (`docs/DECISIONES.md`) no se renumeran. Los nuevos llevan «PM» (pase de maquetas).

1. **W21 (texto):** ¿pego 5a en el spec? (Lo de fondo ya lo dijiste: «a»).
2. **PM1 · ¿El rediseño entra antes de abrir la beta?**
   - **(a) Sí, recomendado:** después de la v7.61 y antes de U4. La primera impresión de cada persona se mide una sola vez, y gastarla en pantallas que se van a reemplazar la desperdicia. U5 igual espera al barbero (X3), así que no se pierde tiempo.
   - (b) No: después de la primera tanda.
3. **PM2 · C13:** la fila de plata extra en H2.
   - **(a) «Anotar un pago extra», recomendado** (tu D10).
   - (b) «¿Te cayó plata extra?», como en H2.
4. **PM3 · C14:** el rótulo de la cajita.
   - **(a) «Hasta tu día de pago», recomendado** (tu D3; en U5, «Lo que te queda este mes»).
   - (b) «Hasta que te paguen».
5. **PM4 · W10 «a»** («Alguno o todos regresan a Hoy (decime cuáles)»): ¿cuáles vuelven —la tasa supuesta, las compras a cuotas, lo que vale tu hora— y dónde van en H2? Te armo opciones con maqueta. Ojo: esas opciones las armó un agente desde tu pregunta (`docs/investigacion/2026-10-09/pendientes-wilmer/datos.py`, l. 94).
6. **PM5 · W11 «b»:** la frase ya la elegiste: «Todavía no tenés ahorro de emergencia. Empezá con lo que puedas…» (`datos.py`, l. 99). Falta dónde va: la opción decía «al abrir (o en la cajita)», y entera no cabe en la cajita (l. 97). Recomiendo: en la cajita, solo el número; la frase, al abrirla. Estas opciones también las armó un agente (l. 100).
7. **PM6 · C18 y C19, «Ya pagué» con U2:**
   - (1) **Recomendado:** las cajitas muestran los números calculados con el interés de U2, con la línea «Calculado con tu tasa…» debajo, y ya no el «—» de W5.
   - (2) La frase va debajo de las cajitas, con «intereses, comisiones y cargos» para que sea cierta en un préstamo con póliza y en una tarjeta con comisión (texto nuevo).
8. **PM7 · C20:** en «Pagos de este mes», una deuda pagada a medias dice «Faltan {amount}» (texto nuevo, recomendado), o «Por pagar» como las demás.
9. **S1 (textos de 5c):**
   - «Por día», «Redondeado», la hoja de tres filas y su cierre;
   - un solo número, recomendado;
   - en inglés, «Per day» y «Rounded».
10. **PM9 · C6:** el salario escolar.
    - (a) Solo guardarlo y que viaje, y en enero un paso como el del aguinaldo (recomendado, si lo querés útil).
    - (b) Que entre en el PRO (próximos 6 meses).
    - (c) Quitar la fila.
11. **PM10 · C29:** O6c en inglés: «On top, toward your debts» (recomendado) o el de la página.
12. **N58-5 «b» (C5):** confirmar que van sin espacio las 19, incluidas las 4 de U2 que aprobaste con espacio.
13. **PM11 · C30:** deslizar una fila en Deudas para «Ya pagué»: ¿se queda? Hay que probarlo con el gesto de atrás del iPhone.
14. **PM12 · Textos sin aprobar:**
    - `f2_list` / `f2_one`, `e3_pct`;
    - «Por pagar», «Pagadas {n} de {m}»;
    - los de 13b que no son de meses;
    - `px_pick_row` y `px_open_debt` (lector de pantalla);
    - `px_move_*` (6b), «Siguiente paso ›», los de 12b y los de la hoja de «Por día» (5c);
    - el inglés de las 131 de menos texto (se lo puedo pasar a un revisor de inglés).
15. **PM13 · Detalles chicos:** las barras del carrusel de Deudas (4 px o 18), y O1a a 320 (una línea con «·» o dos).
16. **PM14 · Tu plan opción 1 (C25):** confirmar que se construye junto con las dos tarjetas de LENGUAJE 25.
17. **PM15 · O3c (C21):** con el tamaño de hoy, a 390 el cuarto sticker no asoma dentro de la tarjeta.
    - **(a) La tira sale del borde de la tarjeta hasta el borde de la pantalla, con los stickers del tamaño de hoy (recomendado):** es la única forma de cumplir «del tamaño de antes» y «el cuarto asomado» a la vez. No lo vi dibujado.
    - (b) Se achican a unos 87 px, como en la maqueta O.

---

## Cómo llegué aquí

- **Supuse** que lo que está en las maquetas es lo que describen sus NOTAS. Lo crucé con el parche (bloque por bloque) y con la v7.60 (busqué cada función y cada texto).
- **Medí** el parche sobre la v7.60 en vez de suponerlo: por eso digo «se porta a mano».
- **Encontré tres cosas que no esperaba:**
  - el recibo con «por día» ya no existe (C3);
  - la tira de 26 stickers de 6l S 4 nunca entró al código (C21);
  - U2 cambia la base de dos decisiones tuyas sobre «Ya pagué» (C18 y C19).
- **Duda:** el orden de las versiones corre el plan del otro chat. Eso lo deciden vos y ese chat (PM1).
- **Sesgo posible:** las NOTAS las escribieron los mismos agentes que hicieron las maquetas.
- Una revisión independiente (12 oct) encontró citas a medias, líneas de la rama equivocada y textos sin marcar. Los corregí, y antes comprobé cada punto en el código.

Skills (regla 11): ninguno aplicaba, son dos .md.

## No comprobado:

- Nada de esto se probó en iPhone, Safari ni el visor de claude.ai. Las medidas de las maquetas son de Chromium y del WebKit de Playwright para Linux.
- No corrí la suite de la v7.60 ni las pruebas de las maquetas: solo leí el código y conté.
- El parche lo probé con `patch --dry-run`, no aplicado ni corrido.
- No abrí ninguna maqueta publicada. Lo de «cómo se ve» sale de las NOTAS.
- Si `beta-prueba` y `proto/v760` ya se unieron después del 8 oct en otra rama que no miré.
- Si «Tu plan opción 1» y «la fecha quieta» (otra rama, 6l T, cierre de v7.60) están en algún commit más nuevo que la v7.60. En la v7.60 no están las claves.
- El tamaño de 93 px de los stickers: es cuenta sobre el CSS, no medido en pantalla. Tampoco el contraste de 7,79:1 se midió en pantalla.
- La recomendación de la RAE sobre el espacio antes del %: la cito de memoria, no la abrí hoy.
- Este documento no pasó por `revisor-entrega` (regla 12): desde aquí no puedo lanzar agentes. Queda para la coordinación.
