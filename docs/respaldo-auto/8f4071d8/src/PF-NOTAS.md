# El PRO, en opciones (PF1, PF2, PF3, PF4, PF6) · 12 oct

Encargo: `brief.md` (esta carpeta). Wilmer vio la maqueta P y no la quiere así (libro P1); eligió «Página de opciones» (W37) y dio el «dale» a las 12:58 p. m. Se armaron las variantes sobre la P, se midieron y se juntaron en una página de opciones. **Nada publicado, nada commiteado.** No se tocó `app/`, `pruebas/`, `servidor/`, `arte/` ni el spec. La línea `const WEBP=` nunca se imprimió: se trabajó en `index.sinwebp.html` y se volvió a poner con el mismo md5 (`196524d9` con su salto, `843b34cf` sin él). No se abrió ningún `.xlsx`. No se tocó `SP/oa/`.

**No comprobado en: iPhone, Safari de iOS, visor de claude.ai.** Todo se midió en Chromium (Playwright), con el reloj fijo en el lunes 5 oct 2026, 15:00. **La revisión independiente (`revisor-entrega`, regla 12) no se corrió:** desde este agente no se puede lanzar otro. Además, las medidas las diseñó el mismo que armó las variantes: falta que otro las mire.

## 0. Base (§1 del encargo)
- `git fetch origin proto/l-cambiar`; `app/` de `10ded26` → `SP/pro-op/maq-v757/`; copia sin WEBP **md5 `fab0cd3a`** (cuadra).
- `maquetas/O/index.html.patch` → O cerrada **md5 `cbee521a`** (cuadra); `maquetas/P/index.html.patch` → P **md5 `1179a92a`** (cuadra).
- La P de base, comprobada antes de tocarla: `p-igual.py` de la P da **260 de 260 iguales** a la O con el PRO apagado y 12 distintas con la puerta (solo «Lo básico»), lo mismo que dice `P/NOTAS.md`.
- PF6 compara contra la v7.60 de `origin/proto/v760` @ **`abcce4a`** (la rama se movió durante el día, `ec00de9` → `abcce4a`; `estInterest`, `payInt` y `payIntText` son idénticas en las dos). Las tres están en la línea ~2174 de la copia sin WEBP, no en la 2160 que decía el encargo.

## 1. Qué se armó
Una sola copia con selector, como `INGV` de la hoja del ingreso: `SP/pro-op/maq-PF/` (`index.sinwebp.html`, md5 `8fb70f06`, y `app/`). La variable `PFV` (también `?pf=e-a,w-1,…` en la dirección) elige la variante de cada tema; **con todo en `p` es la P** y **sin `pp-on` ni `pp-door` en `<body>` es la O cerrada** (medido, §3). `index.html.patch` va de la P a esta copia (10 bloques, 61 083 bytes; da la copia exacta con y sin la línea WEBP).

| Tema | PFV | Qué es |
|---|---|---|
| PF1 entrada | `e` = a · b · c | La misma hoja en las tres (`shPro`): «Presupuesto PRO», las tres líneas de la P, precio en caja punteada, «Activar el PRO» y «Ahora no» del mismo tamaño, peso y color (medido), nada marcado. Con el PRO, la entrada dice «Activo» y la hoja trae «Apagar el PRO». **A**: fila en Ajustes (aj-2 y aj-1) y fila al final de Tu plata, antes de «¿Cómo funciona esta pantalla?» (LENGUAJE 13), con la flechita en 347 (LENGUAJE 11, medido). **B**: solo Ajustes. **C**: solo Tu plata. La puerta 11b de «Lo básico» sigue y abre la misma hoja. Las entradas salen con `pp-door` (sin el PRO) y con `pp-on`; en la O, nada. |
| PF2c ¿cómo llega? | — | Agregada al encargo mientras se construía (commit `9bdb1b8`, aviso del chat Tablero con el «dale» de Wilmer). Va antes de 2a, sin capturas (no existen): cada ruta en tres pasos, su costo y si entra en la beta. **1 Pegar** (recomendada para la beta: hoy, sin servidor), **2 Con servidor (buzón)** (meta flexible: el servidor ve comercio y monto y cambia la promesa del respaldo salvo cifrado sin verificar; Android no sirve sin app nativa; depende de W50 y T6), **3 App nativa** (después de la beta; costos del research del 5 oct; «Apple's automations do not always run»). |
| PF2a ¿cuenta? | `c` = a · b | «Gasto de hoy» sale. «Pegar lo del banco» (en la maqueta pega un aviso inventado: «SUPER EL EJEMPLO» ₡6,450 y «SODA LA PRUEBA» ₡3,200; `maqPegar(n)` es el botón de maqueta). La hoja después de pegar: comercio (con `esc()`), monto, fecha, 4 grupos para tocar con el último de ese comercio ya marcado. **A**: ya cuenta; «Quitar» y «Listo». **B**: va a `S.pro.p` («Por confirmar»), no cuenta; «Después» y «Confirmar». |
| PF2b lo gastado | `w` = 1 · 2 · 3 | **1**: fila «Esta semana anotaste ₡12,000 · 1 sin grupo ›» (abre la lista de la semana con «Cambiar» y «Quitar», 44 px) y «Pegar lo del banco». **2**: la misma fila con una barra de 12 px (`--ring-5`) y «Te quedan unos ₡0 de ₡12,000» (ver duda 1). **3**: tarjeta «Cuadre de la semana» con «¿Cuánto tenés hoy en la cuenta?»; responde «Gastaste unos ₡72,000 esta semana.» y «De eso, ₡55,000 con detalle.». |
| PF3 quincena | `q` = a · b · c | Las cuentas de la P (`ppQuin`) sin tocar. **A**: dos cajitas (`pxMiniO`, blancas) con lo que queda y «Pasá ₡19,354 de la otra quincena.» debajo. **B**: fila «Por quincena · −₡19,354 y ₡60,646 ›» dentro de «Tu mes». **C**: barra partida en dos (`--ring-1`, 2 px de separación), lo que queda en texto debajo; toda la tarjeta abre el detalle (eso lo agregué yo). Las tres abren la misma hoja del detalle (Entra / Sale / Queda, el mismo marcado de la tarjeta de la P). Sin rojo (medido). |
| PF4 más corta | `t` = a · b · c | En las tres sale «¿Sabías que…?» (`moneyTip`). Con `t` puesto, la copia usa PF2·1 y PF3·A. **A**: solo eso. **B**: la fila de lo gastado y la de la quincena pasan dentro de «Tu mes»; «Pegar lo del banco» queda debajo de las cajitas. **C**: B y el ahorro y los gastos del año pasan a dos filas cortas que abren su hoja (`shPfFund`, `shPfYear`, el mismo marcado de las tarjetas); las filas de «Tu mes» del ahorro y de los gastos del año abren esas hojas. |
| PF6 Ya pagué | `y` = si | `estInterest`, `payInt` y `payIntText` copiadas de la v7.60 sin cambios (el guion compara su fuente al armar). En yp-3, «Intereses» arranca con el interés del mes y se recalcula al cambiar el monto, la póliza o la fecha si la persona no lo escribió (v7.59 U2, reglas 4 y 5); las cajitas «Bajó la deuda» y «Horas a casa» se llenan desde el primer número; la frase de adentro es la de la v7.60. No es del PRO: sale aunque el PRO esté apagado. |

**El ejemplo del PRO** (`maqProDemo`) tiene los mismos tres gastos de la P (montos, fechas y de dónde salen), con comercio y grupo inventados (₡35,000 «SUPER EL EJEMPLO» Comida; ₡8,000 «SODA LA PRUEBA» Gustitos; ₡12,000 «TIENDA INVENTADA» sin grupo) y el saldo de hace una semana para el cuadre (₡150,000). Con eso los montos de la P no cambian (medido).

**Matemática SOLO MAQUETA** (funciones `pf*`; no toca `simulate`, `weekAmount`, `freeCash`, `paydays` ni las `pp*` de la P; va al spec antes que a la app, regla 1):
- Grupo → de dónde sale para la cuenta de la P: Comida, Pasajes o gasolina y Recibos de lo básico (`g:'b'`); Gustitos y «Sin grupo» de lo que te queda (`g:'q'`).
- «Esta semana» = del lunes a hoy.
- Barra (2b·2): lo que tocaba para la semana al empezarla = la cuenta S2a de la P desde el lunes (o desde el día de pago, si fue después), con lo gastado antes de ese día: ⌊7 × ⌊(lo que te queda − lo gastado antes) ÷ días desde ese día al pago⌋ ÷ 1000⌋ × 1000 (con menos de 7 días, todo lo que queda). Lo pintado = lo gastado desde ese día que cuenta para «por semana».
- Cuadre (2b·3): gastaste = lo que tenías la vez pasada + salario si hubo día de pago en medio − pagos a deudas − lo apartado al ahorro − lo que tenés hoy, redondeado al millar; «con detalle» = lo pegado en esos días. Sale si el último cuadre tiene 7 días o más.

## 2. Textos nuevos (32 claves `pf_` por idioma; 1065 → 1104 con las 7 `pay_int_` de la v7.60; mismas claves y mismos `{marcadores}`, medido). **Todos texto nuevo, los aprueba Wilmer**
| Clave | Español | Inglés |
|---|---|---|
| `pf_on` | Activar el PRO | Turn on PRO |
| `pf_off` | Apagar el PRO | Turn off PRO |
| `pf_active` | Activo | On |
| `pf_row` | Anotá lo que gastás | Log what you spend |
| `pf_tag` | PRO | PRO |
| `pf_paste` | Pegar lo del banco | Paste from your bank |
| `pf_grp` | Grupo | Group |
| `pf_g_com` | Comida | Food |
| `pf_g_pas` | Pasajes o gasolina | Bus fares or gas |
| `pf_g_rec` | Recibos | Bills |
| `pf_g_gus` | Gustitos | Little treats |
| `pf_nog` | Sin grupo | No group |
| `pf_a_hint` | Ya cuenta. Si no elegís un grupo, queda sin grupo. | It already counts. If you don't pick a group, it stays without one. |
| `pf_b_hint` | No cuenta hasta que lo confirmés. | It doesn't count until you confirm it. |
| `pf_later` | Después | Later |
| `pf_week` | Esta semana anotaste {amount} | This week you logged {amount} |
| `pf_nog_1` / `pf_nog_n` | 1 sin grupo / {n} sin grupo | 1 without a group / {n} without a group |
| `pf_pend_1` / `pf_pend_n` | 1 por confirmar / {n} por confirmar | 1 to confirm / {n} to confirm |
| `pf_wk_h` | Esta semana | This week |
| `pf_pend_h` | Por confirmar | To confirm |
| `pf_none_wk` | Esta semana no anotaste nada. | You haven't logged anything this week. |
| `pf_wk_left` | Te quedan unos {amount} de {week} | About {amount} left of {week} |
| `pf_wk_over` | Te pasaste por {amount} de {week} | You went over {week} by {amount} |
| `pf_k_eb` | Cuadre de la semana | Weekly check |
| `pf_k_q` | ¿Cuánto tenés hoy en la cuenta? | How much is in your account today? |
| `pf_k_res` | Gastaste unos {amount} esta semana. | You spent about {amount} this week. |
| `pf_k_det` | De eso, {amount} con detalle. | {amount} of that is itemized. |
| `pf_q_left` | queda | left |
| `pf_q_two` | {a} y {b} | {a} and {b} |
| `pf_q_left_amt` | queda {amount} | {amount} left |

Los nombres de los grupos son los de 8b (página de decisiones del 9 oct, que Wilmer vio dentro de 8c). Se reusan claves que ya existían: «Presupuesto PRO», las tres líneas y el precio de la P (`pp_off_*`, texto nuevo de la P, también por aprobar), «Cambiar» (`r_change`), «Quitar» (`pp_rm`), «Listo» (`tour_done`), «Confirmar» (`sy_conf_btn`), «Anotado: {amount}» (`pp_added`), «Por quincena», «Del 1 al 15», «Del 16 al fin de mes», «Entra», «Sale», «Queda», «Pasá {amount} de la otra quincena.» (P). PF6 usa las 7 `pay_int_*` de la v7.60 tal cual (no son nuevas en la app).

## 3. Medidas (cada una vista fallar; salidas en `SP/pro-op/salidas/`)
Todas sobre la copia final (`maq-PF/index.sinwebp.html` md5 `8fb70f06`). `correr-medidas.sh` corre cada una normal y con `--romper`.

| Medida | Qué mide | Resultado | La vi fallar así |
|---|---|---|---|
| `pf-func.py` | Lo que dice cada opción, una comprobación por cosa (29): PF1 (la fila de Ajustes, la de Tu plata con la flechita en 347, solo B, solo C, la hoja con los dos botones iguales y nada marcado, «Activar el PRO» → «Activo» en las dos entradas y «Apagar el PRO», «Ahora no», la puerta 11b abre la misma hoja, en la O no sale nada); PF2 (sin «Gasto de hoy» en 1, 2, 3 y PF4 A, B, C; pegar cuenta de una con el grupo del comercio marcado; un comercio nuevo sin grupo cuenta en lo que te queda; tocar el grupo y volver a tocarlo; «Por confirmar» no cuenta hasta «Confirmar»; «Quitar» pregunta; el comercio pasa por `esc()`; la línea y la lista con «Cambiar» y «Quitar» de 44 px; la barra con ₡12,000 calculados a mano; el cuadre con ₡72,000 y ₡55,000 a mano y que no sale a los 3 días); PF3 (cajitas, fila, barra con 100 % y 91.9 % a mano, el detalle igual a la tarjeta de la P, sin rojo); PF4 (sin consejo en A, B y C y con consejo en la P; lo de B dentro de «Tu mes»; C sin tarjetas del ahorro y de los gastos del año, con sus hojas); PF6 (las cajitas con ₡121,400 y ₡81,400 a mano); diccionario (1104 claves en cada idioma, mismos marcadores, 39 nuevas, ninguna vacía); código (sin `(?<`, sin WEBP, `:root` igual a la P, sin colores escritos a mano, solo tokens que existen, ninguna clave `pf_` sin uso) | **29 de 29**, consola sin errores | Un sabotaje por comprobación (cambiar la variante, romper la memoria del comercio, `esc` que no escapa, la barra contra «Por semana», el cuadre sin el saldo anterior, la quincena al revés, rojo en la quincena, un marcador cambiado, un color a mano…): **29 de 29 fallan** |
| `pf-montos.py` | PF3 y PF4 dan los mismos montos que la P: «Lo que te queda», las cajitas, cada monto de «Tu mes», el total y lo gastado, el detalle de la quincena (Entra, Sale, Queda, «Pasá…»), lo que se ve sin abrir (cajitas, fila o barra) y, en PF4 C, las filas cortas contra las tarjetas. 7 ejemplos × 3 montos del 1 al 15 + dólares, en 6 variantes | **132 de 132 iguales** | La quincena repartida al revés en las variantes: **297 diferencias** |
| `pf6-mate.py` | PF6 contra la v7.60 (abcce4a): `payInt` y `payIntText` (es y en), el campo «Intereses» al abrir y después de escribir otro monto, y lo que baja la deuda y las horas (cajitas contra la frase de la v7.60). 36 casos: tarjeta y préstamo, ₡ y $, «No la sé», tasa supuesta, tasa 0, monto menor e igual al interés, póliza mayor que el monto, intereses ya pagados entero o en parte, pagos extra y del mes pasado, saldos chicos y grandes. Cubre las claves `pay_int_est`, `pay_int_done`, `pay_int_eq`, `pay_int_over` y sin clave | **36 de 36 iguales**, consola sin errores | Una cifra cambiada en `estInterest` de una copia (`/1200` → `/1100`): **59 diferencias** |
| `pf-alto.py` | PF4: alto de Tu plata con el PRO y el «Ejemplo del PRO» a 390 × 844 con las áreas seguras (47 arriba y 34 abajo, inyectadas con `:root{padding-top:47px!important}` y `nav.tabs`); comprueba que las áreas entraron | **P de hoy 3,767 px (4.5 pantallas) · A 2,916 (−851, −23 %) · B 2,725 (−1,042, −28 %) · C 1,909 (−1,858, −49 %)**. Sin áreas seguras, 47 px menos en cada una (los 34 de abajo van en la barra de pestañas, que es fija). En las cuatro, sin bajar se ven enteras «Lo que te queda» y las dos cajitas | Medido sin las áreas seguras: **4 de 4** «no entraron» |
| `pf-igual.py` | 1) Con el PRO apagado, la copia es la O cerrada (la medida `p-igual.py` de la P: 4 pestañas y las hojas que toca el PRO, 7 ejemplos × es y en × día y noche), con dos combinaciones de PFV que prenden todo; y «Ya pagué» (que no es del PRO) cambia solo con PF6. 2) Con todo en «p» y el PRO encendido, la copia es la P (4 pestañas, Ajustes y 6 hojas, es y en, día y noche) | **520 de 520 iguales**; «Ya pagué» distinta de la O 0 de 28 sin PF6 y 28 de 28 con PF6; **44 de 44 iguales** a la P | PRO encendido: **344 de 520** distintas; con `t=b`: **4 de 44** (Tu plata) |
| `pf-humo.py` | Prueba de humo: las 15 variantes × con y sin el PRO × es y en: 4 pestañas, Ajustes, las 37 funciones de hoja de la copia y lo que se toca en PF2 (pegar, grupo, otro aviso, la lista, el cuadre, el detalle de la quincena). Falla con un error de página o de consola, o si se ve «undefined», «NaN», «null», «Infinity» o una llave sin llenar | **2,700 estados, 0 con algo malo, 0 errores** | Una llave mal escrita en «Esta semana anotaste {amount}»: **43 estados con «{monto}» a la vista** (se detiene en la primera variante que falla) |
| `pf-desbordes.py` | La función de medir de `p-desbordes.py` (comprobada igual a la de la O al arrancar): sin scroll de lado, nada fuera de pantalla, letra de 14 px o más, botones, filas y campos de 44 px, texto dentro de su cajita, y la pieza del caso presente. 33 casos (Tu plata y las hojas de cada variante, también con montos de 9 cifras y un comercio de 51 letras) × 320, 360, 390 × día y noche × es y en | **396 de 396 sin falla**, consola sin errores | Letra de 70 px en las cajitas, 11 px en textos, botones y filas de 30 px: **396 de 396 fallan** |

Errores míos que cazaron las medidas: en la primera corrida de `pf-desbordes.py`, 12 casos fallaron porque el guion buscaba la fila de 2b·2 con la clase equivocada (`.pf-row` en vez de `.pf-line`); el sabotaje no alcanzaba a 4 casos (las listas y la hoja del ahorro); el sabotaje de `pf-humo.py` no se veía (`money()` convierte `undefined` en ₡0); y `pf-func.py` esperaba 9 h donde la app da 10 h (mi cuenta a mano estaba mal; ahora las horas se comparan con la v7.60 en `pf6-mate.py`). Los cuatro se corrigieron en el guion y todo se volvió a correr sobre la copia final.

**Colores de las barras** (`dataviz`, `validate_palette.js`): `--ring-1` (quincena, C) y `--ring-5` (semana, 2b·2) contra `--card`: de día y de noche, **todo PASS**. Contra el fondo de la barra (`--hair`), 2,0 a 2,7:1 (WARN): lo cubre el monto en texto al lado de cada barra (el alivio que pide el skill). Primero usé `--cta` en la barra de la quincena: de noche (#B5C6FF) falla «Lightness band» y «Chroma floor»; por eso pasó a `--ring-1`, que de día es el mismo color.

## 4. La página
`build.py` + `plantilla.html` → `SP/pro-op/pagina/` (`index.html` de 55,260 bytes, ASCII puro, y `img/` con 37 capturas, 2,303,088 bytes). Parte de la de la hoja del ingreso (tokens de la app, día y noche, barra fija «Copiar mis respuestas (n)», cajas de 16 px que crecen, se recuerda al recargar), con las capturas como archivos aparte. Título «El PRO, en opciones»; le habla de vos. Cada tema: sus palabras arriba (en 2c, además, su frase de PF2 sobre Apple Pay y Google Pay), lo común, la recomendación en una línea y las opciones lado a lado (captura de día a 390; «De noche» se abre al tocar), tres puntos, los textos nuevos («las aprobás vos», español, inglés y clave), «Elijo X» y una caja por opción. PF4 trae la tabla de altos y una tira con las cuatro Tu plata enteras a la misma escala. PF6, «así quedaría», con una captura y su caja. Lo que se copia, por ejemplo:
```
PF1: A — me gusta la de Ajustes
PF1 C — primera línea / segunda
PF2c: 1
PF2c 2 — el buzón después
PF2a: A
PF2b: 1 — con el sin grupo
PF3: A
PF4: B
PF6: — perfecto así
```
`probar.py`: **20 pruebas y 20 sabotajes**: desborde a 320, 360 y 390 con todo abierto (margen de 16 px), botones de 44 px, letra de 14 px o más, consola, las 37 capturas cargadas y todas de `img/` (sin pedir nada de afuera), la de noche solo al tocar, elegir (una por pregunta, «6 de 6»), recomendadas (A, 1, A, 1, A, B; nada elegido de entrada), copiar exacto, copiar que falla (queda seleccionado), cajas (18, con etiqueta, 16 px), recordar al recargar, sin `localStorage`, día y noche (sistema y `data-theme`), contrato del visor (título, sin html/head/body, sin recursos de afuera ni `alert`, sin WEBP ni base64, solo colores de la app), peso (HTML < 200 KB, capturas < 4 MB), **solo lo pedido** (temas PF1, PF2, PF3, PF4, PF6; preguntas PF1, PF2c, PF2a, PF2b, PF3, PF4 con esas opciones; ningún otro campo; no dice «Wilmer»; los títulos exactos), textos (los del diccionario de la copia), altos (los de `pf-alto.json`) y la barra fija que no tapa el final. **20 de 20 pasan; los 20 sabotajes se vieron fallar.**

## 5. Dudas (con mi recomendación)
1. **PF2b·2 no funciona tal como estaba pensada.** La cajita «Por semana» de la P ya resta lo anotado (₡7,000 en el ejemplo), así que una barra «contra por semana» cuenta dos veces lo de esta semana: con ₡12,000 anotados diría «te pasaste» y todavía te quedan ₡21,292 hasta el pago. La armé contra lo que tocaba al empezar la semana (₡12,000 este lunes) y lo dice la página («Cambio mío»). Igual quedan dos «por semana» distintos en la misma pantalla, y el lunes la barra sale llena. **Recomiendo 1**; si Wilmer quiere la barra, que reemplace la cifra de la cajita (cambia S2a, va al spec).
2. **Grupos y de dónde salen.** Los cuatro nombres y que Gustitos y «Sin grupo» resten de lo que te queda son decisión mía (lo básico ya está restado; contar «Sin grupo» ahí hace que «por semana» no prometa plata que no está). **Recomiendo** probarlos con 5 personas antes del spec.
3. **«Esta semana» es del lunes a hoy.** El lunes solo cuenta lo de hoy. La otra forma es «los últimos 7 días», que no es lo que dice «esta semana». **Recomiendo** lunes.
4. **El cuadre (2b·3)** cuenta desde el último cuadre, que puede tener más de 7 días, y la frase dice «esta semana». Solo suma el salario del día de pago (no aguinaldo ni otras entradas) y trata lo apartado al ahorro como plata que sale de la cuenta. Sin un saldo anterior, la primera vez solo guarda el número. Es idea nuestra y toca el motor: **recomiendo** no construirlo sin spec y `mathcheck.py`.
5. **«Cuenta de una» (2a A) con un aviso pegado.** `VERIFICACION.md`: un aviso de compra se parece más a un pendiente que a algo liquidado; YNAB no cuenta lo pendiente, PayShare sí. Está en la página. **Recomiendo A** igual.
6. **PF1: la puerta 11b sigue** en «Lo básico» y abre la misma hoja (Wilmer eligió 11b el 9 oct; el encargo no dice quitarla). Su texto es «Anotar lo que gastás» y la fila nueva «Anotá lo que gastás»: **recomiendo** igualarlos cuando elija. Con el PRO encendido, esa puerta lleva a Tu plata; en PF4 B y C no hay tarjeta de lo gastado debajo de las cajitas y no baja a ningún lado.
7. **PF1: «Activar el PRO» en la app** abriría el cobro; en la maqueta prende el PRO. Nada se cobra antes del abogado (pregunta 10 sigue abierta).
8. **PF3: la quincena corta** dice «−₡19,354 · queda» (como «Queda −₡19,354» de la P). **Recomiendo** probar «falta ₡19,354» con 5 personas; no lo cambié.
9. **PF4: recomiendo B con lo medido**: B le quita a A 191 px; C es la que de verdad acorta (816 px menos que B), pero deshace la tarjeta del ahorro que Wilmer aprobó en 4b (9 oct). En C, las filas de «Tu mes» del ahorro y de los gastos del año llevan a lo mismo que las dos filas cortas: se podrían juntar. En B, «Esta semana anotaste ₡12,000» queda junto a «Gastaste ₡20,000» (del mes, de la P): dos cifras de lo gastado con períodos distintos.
10. **PF4 y el encargo:** «usan lo recomendado de PF2 (1) y PF3 (A)», pero B pide la quincena como fila dentro de «Tu mes» (la forma de PF3·B). En B y C la fila abre el detalle de PF3 (el mismo en A, B y C). Lo dice la página.
11. **PF6 con un pago que no alcanza para los intereses**: las cajitas dicen ₡0 y la frase «Este pago no alcanza…» queda dentro de «Cambiar intereses o fecha», cerrado. Así lo hace la v7.60 (abajo del campo). **Recomiendo** mostrarla a la vista; no lo cambié.
12. **La memoria del comercio** usa el último grupo (YNAB lo cambia cuando 2 de las 3 últimas difieren y con un comercio nuevo pregunta). Para 3 a 5 grupos alcanza.
13. **La lista de lo gastado** muestra solo la semana. Lo de antes no se puede cambiar desde ahí.

## 6. Skills (regla 11)
- **Usados:** `artifact-design` (antes de escribir la página: título de 2 a 4 palabras, tokens de la app en `:root` con modo oscuro de las dos formas, sin recursos de afuera, margen de 16 px, sin desborde, página completa en reposo; las capturas no son `lazy`). `dataviz` (antes de las barras: un solo color por barra y el monto en texto al lado, barras de 12 px como las de la P, 2 px de separación en la barra partida, y el validador con los tokens que se usan; ver §3). De `dataviz` se dejó fuera: la pista de la barra no es un paso más claro del mismo color (no hay tokens así y no se escriben colores a mano; se usó `--hair`, como la P) y no hay «hover» (es una app de teléfono).
- **No aplicaban:** `artifact-capabilities` (la página solo guarda en el navegador lo que elegís, como las anteriores), `artifact-diagramming`, `docx`, `pdf`, `pptx`, `xlsx`, `theme-factory`, `deep-research` y los demás.

## 7. Dónde está todo
- En el repo, esta carpeta: `NOTAS.md`, `build.py`, `plantilla.html`, `probar.py`, `index.html.patch` (de la P a la copia), `imagenes/` (las 37 capturas de la página), `guiones/` (`ed_pf.py`, `armar_app.py`, `funcs.py`, `pf_comun.py`, `capturas.py`, `pf-func.py`, `pf-montos.py`, `pf6-mate.py`, `pf-alto.py`, `pf-igual.py`, `pf-humo.py`, `pf-desbordes.py`, `ver_pagina.py`, `correr-medidas.sh`).
- En el scratchpad (`SP/pro-op/`): `maq-v757/`, `maq-O/`, `maq-P/`, `maq-PF/` (`index.sinwebp.html` y `app/`), `maq-v760/` (la v7.60 entera, para PF6), `pagina/` (`index.html` e `img/`), `salidas/` (lo que imprimió cada medida) y `pub/guiones/` (copias de los guiones de la P y la O que usan `pf-desbordes.py` y la base).
- Cómo se rearma: los guiones esperan la carpeta de trabajo como `SP/pro-op` (la de arriba de `guiones/`): `python3 guiones/ed_pf.py && python3 guiones/armar_app.py PF`, después `./correr-medidas.sh`, `python3 guiones/capturas.py`, `python3 build.py`, `python3 probar.py`. Con `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`.
