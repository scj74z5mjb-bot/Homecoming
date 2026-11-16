# Revisión final de la v7.80 antes de beta-prueba

Rama `proto/v780` = `origin/proto/v780-wip` @ `0978e0c8`, contra lo publicado (v7.70.4, `78174e6`). Solo leí e informé: no toqué `app/`, el spec ni git.

## Veredicto

**No bloquea la subida a beta-prueba.** No encontré nada que rompa la cuenta, meta HTML sin escapar, tumbe la app con datos de otro teléfono o de un archivo, ni que contradiga 6u o las 80-Q. Lo que hallé son restos sin uso, detalles de pantalla que Wilmer debería ver con las fotos, y dos pulidos chicos que pueden ir en la v7.80.1.

Resumen: 0 que bloquean · 0 «arreglar antes» · 7 «puede esperar» · 4 observaciones para Wilmer (sin error de código).

## Cómo comprobé

- Leí el diff línea por línea y las funciones que toca (`esc`, `t`, `cajita`, `door`, `closeSheet`, `monthParts`, `freeCash`, `okFile`, `okShared`, `applyTheme`).
- Serví `app/` con el servidor de las pruebas y abrí la app en Chromium (Playwright, sin WebKit) a 440×956, 390×844 y 320×568, de día y de noche, en español e inglés, con reloj fijo (28 oct 2026) y el estado de la maqueta de 6u.6 (₡800,000 de lo básico, ₡279,100 que quedan, Gustitos −₡8,900), más «Otros», nombres con `&`, comillas y HTML, y un comercio `<i>x</i>`. 53 capturas en el contenedor (carpeta `scratchpad/shots`), leídas una por una.
- Sondeé con `page.evaluate`: `bgState()`, `okFile()` con 14 archivos rotos, `bgBoot()` con `S.pro.grp` roto, el listener del nombre con `<` y `>`, «Quitar» desde la lista (80-Q11), la quincena (B9), dólares con céntimos, prender el PRO, día de pago hoy, `free < 0` con `G > 0`.
- Cero errores de consola y cero `pageerror` en todas las páginas abiertas (`i18n missing` incluido).
- No repetí lo que ya pasó: la Revisión de la cuenta, `v780test.py` (13 casos, dos letras) y `v770test.py`.

## 1. Reglas de CLAUDE.md en el diff

| Regla | Resultado | Cómo |
|---|---|---|
| 6 · `esc()` en todo texto de la persona | **Cumple.** Nombres de grupo: `bgName()` (l. 2197) y `value="${esc(g.n)}"` en «Cuánto va a cada grupo» (l. 2244); comercios: `bgRow()` (l. 2230) y títulos de hojas (l. 2238, 2266). `aria-label` del botón de color también con `esc`. | Grupo «Casa & "mía"» y comercio `<i>x</i>`: en pantalla se leen tal cual (capturas `A-440-light-es-*`); `casaLabel` devuelve `Mi casa &amp; hogar`. |
| 7 · paridad ES/EN | **Cumple.** 1056 = 1056 claves, ninguna solo en un idioma. Las 11 claves que 6u.3 manda borrar (`pp_s2a_n`, `pf_g_rec`, `pf_nog`, `pf_wk_h`, `pf_none_wk`, `px_wk_eb`, `pp_logged`, `pp_until`, `pp_today`, `pp_over`, `pp_spent_amt`) salieron de los dos diccionarios y nadie las llama. | `Object.keys(I18N.es/en)` en la página; `grep` de cada clave vieja y de `'pf_g_'+`. |
| 7 · frases armadas con pedazos | **Cumple, con una nota.** Todo sale de claves completas. La hoja del grupo arma «**−₡11,400** te pasaste de ₡90,000» como número + `bg_over_of` (l. 2232); es lo que pide 80-Q2 y en inglés lee bien («−₡11,400 over your ₡90,000»). | Capturas `A-440-light-es-hoja-gustos`, `A-320-dark-en-hoja-gustos`. |
| 5 · lookbehind | **Cumple.** Ningún `(?<` en `index.html`. | `grep -n '(?<'` sobre el archivo entero. |
| 3 · caché | **Cumple.** `app/sw.js`: `homecoming-v7.80`. | Diff de `sw.js`. |
| Diseño · colores nuevos en `:root` | **Cumple.** Solo `--g-dorado … --g-violeta` (l. 691–692), con los hex exactos de D4 (noche en `:root`, día en `:root.light`, igual que `--ring-*`). El azul de la barra grande es `--cta` (l. 697). | Diff del CSS; en las capturas de noche los puntos y barritas cambian de tono. |
| 2 · nada borrado que funcione | Lo que salió es lo que 6u.3 lista (Por semana, Esta semana, Sin grupo, barras de «Tu mes», Recibos). Quedaron restos: ver hallazgo H1. | |

## 2. Lo construido contra 6u (con la línea del spec y la del código)

| Punto | Spec | Código | Comprobado |
|---|---|---|---|
| B0 · cuándo hay grupos | l. 3629–3632 | `bgState()` l. 2200: `ok = pfReady() && guardados && Σa > 0 && Σa === round(ess)` | Con `essentials = 810,000` y grupos que suman 800,000, la tarjeta queda en B0 y la hoja dice «Hoy tenés ₡810,000 de lo básico.» (`F-B0-split`). |
| B1d · sin cajitas no se resta | l. 3641 | `G: ok ? … : 0` l. 2202; quincena `Gh = ok ? … : 0` l. 2162 | B0 con ₡13,000 pegados: «Lo que te queda» sigue en ₡250,000 (`C-B0-tuplata`). |
| B3 · paso de los gastos viejos | l. 3642–3644 | `BG_OLD` l. 2185, `bgMigX` l. 2188, `bgBoot()` l. 2189 (teléfono) y `cleanPro()` l. 2150 (archivo) | `com→comida`, `rec→casa`, `''→otros`, `zzz` descartado, en el teléfono y en `okFile` (sondeo «viejos»). |
| B4/B5 · período y sumas | l. 3646–3650 | `bgSums(localISO(paydays().last), localISO())` l. 2199 | El día de pago (24 oct) el gasto del 23 no cuenta y el del 24 sí: X = ₡795,000. |
| B6 · tarjeta, cajitas, fila «Otros» | l. 3651–3658 | `bgCard()` l. 2222, `bgCaj()` l. 2219 | X, «te quedan de», barra azul `Sg ÷ M`, «de {a}», «−{x}» con **te pasaste** (80-Q8), «sin monto», fila «Otros, hasta tu día de pago · ₡19,000 ›» solo con O > 0. |
| B7 · «Lo que te queda» = free − G | l. 3659–3666 | `leftNow()` l. 2203; Hoy l. 1929; «Por día» l. 2137 y su hoja l. 2139; `moneyTop` l. 2299 | Maqueta + ₡19,000 en Otros: ₡231,000 en Tu plata, Hoy y el total de «Tu mes»; «Por día» ₡7,400. Con Otros ₡300,000: «No alcanza por ₡50,000» arriba y en Hoy, «Por día» no sale, total «Lo que te queda −₡50,000» (80-Q1). |
| 3B · nombre de la fila de «Tu mes» | l. 3663 | l. 2330: `O>0 && over=0 → bg_other`, `O=0 && over>0 → bg_over_row`, los dos → `bg_more_row` | Con solo Otros la fila dice «Otros −₡19,000»; con `free < 0` y Otros, «No alcanza por ₡70,000» con el consejo y «Qué podés mover ›» (`L-free-neg`). No vi «Lo que te pasaste» solo porque no armé un estado con over > 0 y O = 0; la lógica del ternario es la de 3B. |
| B8 · Guardar escribe `essentials` | l. 3668–3672 | `bgSave()` l. 2205 | Guardar 300/250/100/60/90 mil desde B0 deja `essentials = 800,000` y `ok = true`. En dólares, `400.50` se guarda 401 y lo básico 852 (entero). Suma 0 no guarda (sacude el campo). |
| B9 · quincena | l. 3673 | l. 2162 | `Gh = máx(0, 520,900 − 400,000) + 20,000 = 140,900` con la maqueta (ver observación O3). |
| 2B / D5 · barrita rayada | l. 3628 | CSS l. 695–696: `repeating-linear-gradient(135deg, var(--c) 0 6px, transparent 6px 10px)` + `inset 0 0 0 1.5px`; clase `over` solo con `s > a` (l. 2221) | Gustitos −₡11,400 sale rayado con borde; Pasajes con `r = 0` sale liso (`E-a0-r0-tuplata`); Gustitos con `a = 0` y ₡12,000 sale rayado. Las rayas alternan color del grupo y `--hair` (el fondo de la barrita), no el papel: lo leo como «4 px de fondo». |
| 6u.3 · salen Por semana, Esta semana, Sin grupo, barras, Recibos | l. 3675–3682 | `moneyTop` l. 2311–2313, `pfMonthExtra` l. 2254, `PF_K` l. 2208 | Ninguna referencia viva (`grep`). «Pegar lo del banco» sigue debajo de la tarjeta; la quincena sigue. |
| 6u.3 · 70-Q1 frase del ✓ debajo del total | l. 3684 | l. 2331 | Capturas de Tu plata. |
| 6u.3 · hoja del gasto y «Anotar a mano» 2 × 3 con «Otros» al final; tocar el marcado → «Otros» | l. 3685 | `PF_K` l. 2208, `pfSetK` l. 2270, `pfHandAdd` l. 2277 (`pfHandK || 'otros'`) | Capturas `*-gasto`, `*-amano`. |
| 6u.4 1 · la tarjeta debajo de «Lo que te queda» | l. 3702 | `BG_ARRIBA = false` l. 2186; `top + bc` l. 2315 | Capturas. A 320 las cajitas van en una columna por la regla general de `.cajitas` bajo 360 px (l. 626); el spec decía «se mide si caben 2»: quedó en 1, nada cortado, parejas del mismo alto a 390 y 440. |
| 6u.4 2 y 2b · hoja del grupo y lista | l. 3709–3710 | `shBgGroup` l. 2231, `shBgList` l. 2237, `bgList` l. 2229 (del más nuevo al más viejo) | Capturas `*-hoja-gustos`, `*-lista-otros`. Con 0 gastos no sale la puerta ni la fila. |
| 6u.4 3 y 4 · «Cuánto va a cada grupo» y «Color de» | l. 3711–3716 | `shBgSplit` l. 2242, `shBgColor` l. 2248 | Suma viva al escribir (₡800,000), círculo de 48 px (`.bg-cbtn` l. 701), elegido con borde de 3 px en `--text` por dentro (`.bg-ci` l. 706, `box-sizing: border-box`), cajita de muestra, «Listo». |
| 6u.4 5 · al activar el PRO | l. 3717 | `pfToggle` l. 2263 | Prender desde Tu plata abre «Cuánto va a cada grupo» con el foco en el primer monto (`J-prender`). |
| 6u.4 6 / 80-Q5 · las puertas «Lo básico» | l. 3718, 3760 | `case 'ess'` l. 3725; `shEss` l. 3495 | La fila «Lo básico» de «Tu mes» y «Qué podés mover › Lo básico» cierran la hoja y bajan a la tarjeta (`top` de `#bgCard` = 0). |
| 80-Q3 · `<` y `>` en el nombre | l. 3758 | listener l. 2253; `bgGrpClean` l. 2191 | Escribir «Mi <casa> & hogar» deja «Mi casa & hogar»; de un archivo, un nombre con HTML queda vacío y los grupos no se descartan. |
| 80-Q4 · ceros en el teléfono conservan nombres y colores | l. 3759 | `bgGrpClean(a, true)` desde `bgBoot`; `loadDemo` l. 1647 pone `a: 0` | `bgBoot()` con los 5 en 0 y «Mi casa» conserva el nombre; de archivo con Σ = 0 se descarta. |
| 80-Q7 · sin recorrido del PRO | l. 3762 | no hay nada nuevo de tour en el diff | — |
| 80-Q9 · el nombre es un campo siempre visible, con placeholder | l. 3764 | l. 2244 (`.bg-name`, `placeholder`, `maxlength=30`) | Capturas `*-split`. Ver observación O1. |
| 80-Q10 · círculos de 48 px, borde por dentro | l. 3765 | CSS l. 701, 705–706 | Capturas `*-color`: los cinco del mismo tamaño. |
| 80-Q11 · «Quitar» vuelve a la lista | l. 3766 | `pfRemove` l. 2271 (`closeSheet()` sin `true`) | Desde la lista de «Otros» con 2 gastos: tras confirmar, la hoja sigue abierta, título «Otros», 1 fila. |
| B1b · sin salario o sin lo básico | l. 3639 | `pro = pfReady()` l. 2311 | Con `pfReady()` falso no se dibuja `bgCard` ni «Pegar lo del banco»; queda la fila del PRO. |
| B1c · cargar un ejemplo | l. 3640 | `loadDemo` l. 1647 | Leído: copia `{id, n, c}` con `a: 0` solo si el PRO estaba prendido. |

## 3. Datos que llegan de un archivo o de otro teléfono

`okFile()` (l. 3603) pasa por `cleanPro()` (l. 2150) → `bgGrpClean(p.grp)` (sin `zero`) y `bgMigX` en cada gasto. `okShared` no toca `S.pro` (`SH_KEYS` l. 3564 no lo trae): del otro teléfono solo viaja `essentials`, y si deja de cuadrar con Σa la tarjeta cae a B0 sola (comprobado con el estado F). Sondeos con `okFile` sobre un archivo bueno al que le cambié `pro.grp`:

| Archivo | Resultado |
|---|---|
| grupos buenos | entra, 5 grupos |
| Σa = 0 | entra el archivo, los grupos se descartan |
| color `azul` · id repetido · `a` negativo · `a` 1.5 · `a` = 10¹² · `__proto__` como propiedad propia · `'hola'` · `{casa: 1}` · `[null, 1, 2, 3, 4]` | entra el archivo, los grupos se descartan, nada tira |
| nombre `<img src=x onerror=…>` | entra, el nombre queda vacío (de fábrica), los demás grupos siguen |
| nombre `A & B "q"` | entra y se ve escapado |
| gastos `com`, `''`, `zzz` | `comida`, `otros`, descartado |

`bgBoot()` en el teléfono con `S.pro.grp = 'x'` o con `__proto__`: borra `grp`, `render()` sigue bien. Ningún `pageerror` en todo esto.

## Hallazgos

### H1 · Restos muertos de 6q que 6u.3 quitó — puede esperar
- Código: `pfBar()` (l. 2214) ya no la llama nadie; el CSS `.row-btn.pfb, .mn-tot.pfb {…}`, `.pfbar {…}` y `.pfbar i {…}` (l. 684, con el comentario «N5 · las barras de “Tu mes”» de l. 683) no tiene quién lo use; el parámetro `bar` de `row()` en `moneyTop` (l. 2322) ya nunca llega.
- Comprobado con `grep` de `pfBar(`, `pfbar`, `pfb`.
- Cómo falla: no falla; son unos 400 bytes y un comentario que miente. Se quitan en la v7.80.1 junto con la nota del spec.

### H2 · «Color de {grupo}»: cerrar sin «Listo» deja el color elegido «en el aire» — puede esperar
- Spec: 6u.4 4 (l. 3716) y 80-Q10 (l. 3765) no dicen qué pasa si la hoja se cierra arrastrando o con atrás.
- Código: `shBgColor` (l. 2248) guarda la elección en `bgCSel` y solo `bgColorOk` (l. 2252) la limpia. Cerrar la hoja por otro lado la deja.
- Reproducido: abrir el color de Casa, tocar Violeta, cerrar arrastrando (el borrador sigue en dorado, bien), volver a abrir el color de Casa: sale **Violeta marcado** mientras el círculo de la hoja de montos sigue dorado; «Listo» ahí aplica violeta. También queda `bgCSel` después de guardar y de cerrar «Cuánto va a cada grupo», así que la próxima vez que se abra el color de ese grupo arranca marcado el viejo.
- Arreglo chico: poner `bgCSel = null` al abrir `shBgSplit` sin `keep`, o leer siempre el color del borrador al abrir `shBgColor`.

### H3 · Nombre de grupo hecho solo de caracteres invisibles queda en blanco — puede esperar
- Spec: B1 (l. 3635) «de 1 a 30 caracteres… Vacío = el nombre de fábrica».
- Código: `bgSave` (l. 2205) y `bgGrpClean` (l. 2191) usan `trim()`; la app ya tiene `cleanName()` (l. 1669) que saca `​` y los demás invisibles (v7.51) y aquí no se usa.
- Reproducido: nombre `​​` en Comida → se guarda y la cajita sale sin nombre (rótulo vacío, solo el punto verde). Con solo espacios sí vuelve el de fábrica.
- Cómo lo ve la persona: casi nadie escribe eso a mano; llega más bien pegado. No tumba nada.

### H4 · La hoja de un grupo con monto 0 y gastos solo dice «sin monto» — puede esperar
- Spec: B6 (l. 3656) dice para la **cajita** «Con `a_i = 0`: “sin monto”. Si tiene gastos, “−{s_i}”»; 6u.4 2 (l. 3709) no dice nada de ese caso en la hoja.
- Código: `bgCaj` (l. 2219) pone «−₡12,000 / sin monto»; `shBgGroup` (l. 2232) solo `t('bg_none')`.
- Reproducido: Gustitos con 0 y ₡12,000 gastados: cajita «−₡12,000 sin monto», hoja «Gustitos · sin monto» y abajo el gasto de ₡12,000 (`E-hoja-gustos-a0`). Es incómodo: la cajita dice que gastaste y la hoja no.

### H5 · «Ver los 2 gastos ›» repite lo que ya está en «Lo último» — puede esperar, decisión de Wilmer
- Spec: 6u.4 2 (l. 3709): «Lo último» (los 2 más recientes) y «Ver los {n} gastos ›»; 2b solo saca la puerta con 0 gastos.
- Código: `shBgGroup` l. 2233 (`L.length ? … door('bg-list', L.length===1 ? bg_all_one : bg_all)`).
- Visto: con 1 o 2 gastos la hoja muestra los mismos gastos arriba y debajo «Ver el gasto ›» / «Ver los 2 gastos ›» (`A-320-light-es-hoja-casa`, `A-440-light-es-hoja-gustos`). Es lo que el spec dice; para quien no sabe de finanzas es una puerta que lleva a lo mismo. Propuesta para el spec: la puerta solo con n > 2.

### H6 · Inglés: «Log in Little treats» se lee como iniciar sesión — puede esperar, texto aprobado (4Sí)
- Spec: 6u.5 `bg_log` = «Log in {group}» (l. 3731).
- Visto: botón «Log in Little treats» (`A-320-dark-en-hoja-gustos`). Sugerencia: «Log it in {group}» o «Add to {group}», que es como la app ya dice «Log it» (`pp_add`). Decide Wilmer.

### H7 · Campo del nombre sin ninguna señal de que se puede escribir — puede esperar, decisión de Wilmer (80-Q9)
- Spec: 6u.4 3 (l. 3713) «el nombre (se toca para cambiarlo)»; 80-Q9 (l. 3764) lo hizo un campo siempre visible sin borde.
- Código: `.bg-name` (l. 702): `border: 0 !important; background: transparent !important`, `outline: none`, `cursor: text`.
- Visto: en «Cuánto va a cada grupo» el nombre se ve como un rótulo gris sobre el campo del monto (`A-440-light-es-split`). Nadie que no lo sepa va a tocar «Casa» para cambiarle el nombre; el placeholder de fábrica tampoco se distingue de un valor escrito. No es error de código: es lo que 80-Q9 decidió. Si Wilmer quiere que se descubra, un lápiz chico o «Tocá el nombre para cambiarlo» en la línea de ayuda (hoy dice solo «Tocá el color para cambiarlo»).

## Observaciones (sin error; para mirar con las fotos)

- **O1 · Quincena con la maqueta:** con pago por quincena, los números de 6u.6 dan «Segunda −₡90,900 queda · Esta quincena no alcanza por ₡90,900» mientras arriba la tarjeta dice que quedan ₡276,600 de lo básico y ₡231,000 en total (`G-quincena`). Es exactamente lo que 6u.7 deja abierto (`alquiler_el_30`, cambia N7). No lo arreglaría ahora, pero quien pruebe la beta con quincena lo va a ver y preguntar.
- **O2 · B0 con gastos pegados:** sin grupos, «Pegar lo del banco» guarda y nada cambia en pantalla (80-Q6, B1d). La persona pega un gasto y no pasa nada visible salvo el «Logro nuevo»; la tarjeta solo tiene «Repartí lo básico en grupos ›». Está decidido así; lo anoto porque es lo primero que ve quien sube de la v7.70.4 con el PRO prendido (B3, l. 3644).
- **O3 · «Qué podés mover › Lo básico» con el PRO** cierra la hoja de consejos y baja a la tarjeta (80-Q5). Quien venía a «bajar lo básico» aterriza en la tarjeta y tiene que encontrar la cajita «Cambiar montos y colores». Cumple el spec.
- **O4 · «Por día» en dos renglones («Por / día»)** al lado de «Hasta tu día de pago» a 440 y 320: viene de `eyeWrap` (v7.70), no del diff. Lo nuevo de `eyeLines` (solo nodos de texto, l. 1972) hace lo que dice: el punto de color ya no cuenta como renglón y «Essentials» no se parte en inglés (`A-320-dark-en-tuplata`).

## Lo que no revisé

- iPhone, Safari y WebKit: no hay WebKit en el contenedor. Las rayas de la barrita, el `box-shadow` por dentro del círculo y el foco del campo del nombre los tiene que mirar Wilmer en su teléfono.
- La letra angosta (`letra-angosta.conf`): mis capturas son con la letra del contenedor; `v780test.py` sí corrió con las dos.
- `BG_ARRIBA = true`: solo leí el código (`bc + top`), no lo abrí.
- La vuelta de `bgSave` hacia la meta del ahorro, `fundStep`, `aguiParts` y Armá tu plan (B8): no la medí; es `S.essentials` como siempre y `v780test.py` c09 la cubre según su LEEME.
- La fila «Lo que te pasaste» sola (over > 0 con O = 0) en «Tu mes»: solo leí el ternario (l. 2330).
- El respaldo cifrado de verdad (servidor), el CSV y el .ics: el diff no los toca y `S.pro` no viaja.
- VoiceOver y el teclado: no probé el orden de foco en «Cuánto va a cada grupo» ni cómo se lee la cajita con «−».
- El recorrido (consejos de Tu plata): solo verifiqué que `pp_ct_mn1_b` cambió como dice 6u.3.
- Peso del `index.html` y tiempo de apertura.
