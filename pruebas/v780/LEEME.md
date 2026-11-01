# Prueba independiente de la v7.80 (spec 6u, «El presupuesto del PRO por cajitas»)

La escribió alguien que no construye (regla 12), **solo desde el texto de `## 6u, v7.80` de `docs/HOMECOMING-v7-SPEC.md`** (y lo que 6u nombra de antes: 6q.2 y 6q.3 N7, 6o.1, 6t.1), sin ver el código de la v7.80 al escribir cada lectura. Se probó contra la rama de la v7.70.4 (commit `7d08c17f`): **tiene que fallar, y falla** (ver «Contra la v7.70.4»).

**Puesta al día del 1 nov (v7.87, spec 6ad «anotar gratis»):** la regla cambió a propósito y las pruebas siguen a 6ad, no a 6u, donde se contradicen. 6ad.2 reemplaza B1d y 6u.6 («con `ok` falso, `G = 0`»): hay tarjeta con `inc > 0` y `ess > 0`, con el PRO prendido o apagado; sin grupos válidos `M = ess`, `X = M − Sg` y `G = máx(0, Sg − M) + O`; `bgState()` trae además `on` y `card`. La cajita de la quincena de hoy resta el mismo `G` (`qh − G`, no `Gh` desde el 1 o el 16), y la quincena es gratis (6ad.1). 6ad.3: la tarjeta sin grupos tiene número, barra azul, «Lo que anotaste · {Sg + O} ›» y, con el PRO prendido, la puerta «Repartí…» (`[data-action="bg-split"]`, que es donde c11 toca ahora); la frase del ✓ depende de la tarjeta. 6ad.5: textos nuevos en `_textos780.py`. Cambian el modelo (`modelo()`, `quincena()`) y `comparar()` de `_v780.py`, y los casos c01, c02, c06, c07, c08, c10, c11, c12 y c13; cada cambio cita su punto de 6ad. Lo que las tablas de abajo dicen de B0 «sin número», de B1d y de `Gh` desde el 1 o el 16 ya no vale.

**Puesta al día del 29 oct, tarde (v7.80.1):** Wilmer decidió «1A 2B 3A 4A» el 29 oct 08:14:42Z (spec de `proto/v780-wip` @ `ba2b7033`; 6u.1, última línea de «Decidido», 6u.4 2 y 2b, la tabla de 6u.5, 80-Q1 y 80-Q9). Cambia la prueba así: **1A**, en la hoja de un grupo «Ver los {n} gastos ›» sale solo con más de 2 gastos, con 1 o 2 no sale, y `bg_all_one` ya no está en el diccionario (c11, c12; c07 le pone 3 gastos a la casa para llegar a la lista); **2B** sin cambio (`bg_log` en inglés es «Log in {group}»); **3A**, el nombre de cada grupo en «Cuánto va a cada grupo» lleva el borde y el fondo de los otros campos (c11); **4A**, el total de «Tu mes» con `free − G < 0` dice «No alcanza por {G − free}» también con `free ≥ 0` (c02, c03, c13 por `comparar`). El caché es `homecoming-v7.80.1`. Contra `f57a8929` (la v7.80 de beta-prueba) fallan 6 de 13 (c02, c03, c06 y c13 por 4A; c11 por 1A y 3A; c12 por 1A y por `bg_all_one`) y los otros 7 pasan (ver «Contra la app construida»).

**Puesta al día del 29-30 oct** (spec de `proto/v780-wip` @ `b0a3b925`, que no cambió desde `8c346a3d`): entran 6u.5b (las decisiones de quien construye, 80-Q1 a 80-Q11), las decisiones de Wilmer del 29 oct 03:38:12Z (1A, 2B, 3B, 4Sí), los tres textos nuevos de 6u.5 (`bg_over_row`, `bg_de`, `bg_all_one`) y los ganchos nuevos del contrato de 6u.6 (`.bg-b`, `.bg-b > i`, `.bg-big`, `[data-action="bg-c"]`, `.bg-ci`, `.bg-cbtn`). Los números de línea de abajo son de ese spec (`spec_wip`), no del de `7d08c17f`. Cada cambio de la prueba dice la regla del spec que lo manda. Lo que el spec no decide queda en «El spec no dice». Para probar la prueba hay mutantes con un error a propósito: contra la app construida (`../v780mutantes_app.py`, los que valen hoy) y, de la primera versión de la prueba, contra una maqueta de v7.80 escrita aparte (`maqueta/`, `../v780mutantes.py`; ver «La maqueta ya no está al día»).

## Cómo se corre

Desde `pruebas/`:

```
export CHROME=/opt/pw-browsers/chromium            # (la prueba lo usa solo si no hay otro)
python v780test.py                                  # todos los casos contra ../app
python v780test.py <carpeta-de-la-app>              # o APP=carpeta
SOLO=c05 python v780test.py                         # uno o varios (coma): SOLO=c03,c10
V780_N=50 python v780test.py                        # menos estados al azar en c02 (la cobertura solo se exige con 500)
FONTCONFIG_FILE=$PWD/letra-angosta.conf python v780test.py   # con la otra letra (nunca FONTCONFIG_FILE vacío)
python v780mutantes_app.py <carpeta-de-la-app> [mutante ...]   # 33 mutantes de 2B, 3B y 80-Q contra la app construida (PARALELO=3; LISTAR=1)
python v780mutantes.py [mutante ...]                # los 41 mutantes de la maqueta de la primera versión (ver abajo)
```

Cada caso imprime un JSON (`ok_*` booleanos, `info_*` datos, `_resultado`, `_segundos`) y el corredor termina con `assert not fallan`. Un caso que no puede ni empezar (falta `bgState`) falla con `ok_existe_bgState: false` y cosas parecidas, no con una excepción de la prueba. Reloj fijo: 28 oct 2026, 10:00 hora de Costa Rica (`_v780.RELOJ`).

## Cómo está hecha

| Archivo | Qué es |
|---|---|
| `_v780.py` | **El modelo en Python, escrito solo desde 6u.2** (`modelo()`: período `L ≤ d ≤ hoy`, `s_i`, `O`, `Sg`, `X = M − Sg`, `r_i = a_i − s_i`, `G = máx(0, Sg − M) + O`, «Lo que te queda» = `free − G`, «Por día» = `⌊⌊(free − G) ÷ días⌋ ÷ paso⌋ × paso` con paso 100 en ₡ y 1 en otra moneda, B0, B1b, las barras; `quincena()` con B9). Los lectores de pantalla (`LEER_JS`) y el comparador (`comparar()`), que usan **solo el contrato de 6u.6**: `bgState()`, `bgSave()`, `#bgCard`, `[data-g]`, `#bgOther`, `#bgCard .big`, `#moneyCard .big`, `#bgMore`, `BG_ARRIBA` y, desde el 29 oct, las barritas (`.bg-b` y su relleno `.bg-b > i`, la grande `#bgCard .bg-big`) y los botones de color (`[data-action="bg-c"]` con su círculo `.bg-ci`, y `.bg-cbtn` en «Cuánto va a cada grupo»). Lo que 6u.6 no nombra (la hoja de un grupo, la de colores) se reconoce por los textos de 6u.5, que la prueba lee del diccionario de la app. |
| `_azar780.py` | Los estados al azar (semilla fija). |
| `_rev780.py`, `_ui780.py` | Ayudantes: revisar un estado entero contra el modelo; tocar y leer hojas por lo que dicen. |
| `_textos780.py` | Las tablas de 6u.3 y 6u.5, copiadas tal cual del spec. |
| `maqueta/` | La v7.80 de mentira (`cuerpo.js`, `hojas.js`, `decl-var.js`, `decl-const.js`) que se pega en memoria al `index.html` con `V780_MAQUETA=…` (el archivo del disco no se toca). **No es código de la app**: sirve para ver que la prueba pasa con algo que cumple 6u y falla con algo que no. |

`BG_ARRIBA` se cambia asignándola antes de `render()`; si la app la declara `const` (no se puede asignar), la prueba reescribe esa declaración en el `index.html` que sirve (`decl-const.js` ejercita ese camino).

## Los casos

| Caso | Qué mide |
|---|---|
| `c01-contrato` | 6u.6 «Contrato» y 6u.1: existen `bgState`, `bgSave`, `BG_ARRIBA` (vale `false`); `bgState()` trae `{ok, M, X, Sg, O, G, grp}` y `grp` los 5 en el orden de D1 con `{id, n, a, c, s, r}`; con `ok` falso `G = 0`; existen `#bgCard`, los 5 `[data-g]` en orden y `#bgCard .big`; los tokens `--g-dorado … --g-violeta` valen lo de D4 de día y de noche y `--cta` no es ninguno; los números de la maqueta de 6u.6 (₡800,000, ₡279,100, Gustitos −₡8,900). La pantalla se mide aunque falte `bgState`. |
| `c02-modelo-500` | **500 estados al azar** (semilla 780): día de pago 1 a 31, hoy entre sep 2026 y abr 2027, colones y dólares, ES y EN, día y noche, PRO prendido o no, grupos buenos / que no suman (B0) / en cero / sin grupos, sin salario o sin lo básico (B1b), deudas, ahorro, gastos del año, gastos de antes, de dentro y de después del período, nombres con HTML. Se compara con el modelo: `bgState()`, «Lo que te queda» (y su rótulo), «Por día», Hoy, la tarjeta (número grande, «te quedan de»/«te pasaste de», cajitas, `r_i`, «de a_i», «te pasaste» en negrita, «sin monto», colores, puntos), las barras (**2B:** rayadas a 135° con 6 px de color y 4 de fondo y un borde de 1,5 px en el color del grupo cuando `r_i < 0` o `a_i = 0` con gastos; lisas si no), `#bgOther`, «Tu mes» (`#bgMore` con su nombre según 3B, el total con 80-Q1, la cuenta que cuadra, sin barras). **Exige cobertura** (que el azar haya tocado cada rama); si no, falla. |
| `c03-fijos` | Los casos fijos de 6u.6 con los números que escribe el spec: la maqueta (₡800,000 / ₡279,100 / Gustitos −₡8,900), arranca limpio, la tele de ₡300,000 en «Otros» (₡250,000 → «No alcanza por ₡50,000»), la tele con más sueldo (₡14,500 por día), el alquiler entero en cada mitad (3, 20 y 30), `X < 0`, `a_i = 0` con y sin gastos. **Nuevo (29 oct):** 80-Q1 (4A, 29 oct 08:14:42Z: con `free − G < 0` el total de «Tu mes» dice «No alcanza por ₡50,000», también con `free ≥ 0` y sin «−»; con `free < 0`, «No alcanza por {G − free}» = ₡350,000, caso `tele_free_negativo`); 3B (la fila `#bgMore` se llama «Otros», «Lo que te pasaste» u «Otros y lo que te pasaste» según lo que trae); 80-Q8 (la cajita que se pasó no dice «de ₡300,000»). |
| `c04-invariantes` | Los 5 invariantes de 6u.6 (más el del día de pago exacto) sobre estados al azar con tarjeta: `X = Σ r_i`; `ess = M`; «Lo que te queda» baja exactamente lo que sube `G`; al empezar el período todo vuelve al monto; el día de pago no trae nada del período anterior. |
| `c05-dias-de-pago` | **Día por día de un pago al siguiente, con pago el 15, el 24 y el 30** (y el 30 con febrero: 30 ene → 1 mar 2027): en cada día se dibuja Tu plata y Hoy y se compara todo con el modelo; exige que haya `X < 0`, `G > 0`, «Otros» y «Por día» en 0 en algún día. |
| `c06-dos-numeros` | B0 y «Dos números de lo básico»: Ajustes con el PRO apagado, la hoja «Lo básico», cerrar sin guardar, prender el PRO por primera vez, un archivo con `Σ a = 0`, otro con `Σ a ≠ essentials`, subir de la v7.70, el respaldo que trae `essentials` sin `S.pro`. En todos la tarjeta queda en B0 (**80-Q6:** su título «Lo básico hasta tu día de pago» y la puerta «Repartí lo básico en grupos ›», sin número, barra ni cajitas), `G = 0`, y la hoja abre con los montos guardados y «Hoy tenés {ess} de lo básico.». **Nuevo:** en B0 «Pegar lo del banco» va debajo de la tarjeta, lo pegado se guarda y no resta nada (B1d); con cajitas el botón va debajo de la tarjeta y de «Otros». |
| `c07-llegan` | Datos que llegan: la migración de los gastos de la v7.70 (`com`→`comida`, `pas`→`pasajes`, `rec`→`casa`, `gus`→`gustos`, `''`→`otros`, otro `k` se descarta) al abrir y en un archivo; 18 maneras de romper `S.pro.grp` en un archivo (se descarta **entero**, lo demás del archivo entra); colores que no existen (naranja, azul, DORADO, vacío, nulo, sin la llave) y los cinco buenos; `__proto__` propio en `S.pro`, en un grupo, en un gasto y en `q`; nombres con HTML en la tarjeta, las hojas, la lista, el gasto, «Anotar a mano» y por un archivo (`esc()`, nada se ejecuta); «Cargar un ejemplo» (B1c: deja nombres y colores, montos en 0, lista vacía, PRO prendido, B0). **Nuevo (29 oct):** 80-Q3 (un nombre con `<` o `>` de un archivo queda vacío y no descarta los grupos; en una mezcla solo se limpia el malo); 80-Q4 (lo guardado en el teléfono con todos los montos en 0 conserva nombres y colores al abrir la app otra vez; de un archivo `Σ a = 0` sigue descartándose entero). |
| `c08-pantalla` | **A 440, 390, 360 y 320, de día y de noche, con `BG_ARRIBA` en `false` y `true`** (y en inglés a 320 y 390; con las dos letras si se corre con `letra-angosta.conf`), con nombres de 30 letras, montos de 8 cifras y B0: la página no se mueve de lado, la tarjeta cabe, las 5 cajitas y la sexta caben, no se pisan, nada de adentro se sale ni queda recortado, las cajitas de una misma fila miden igual (y las de `#mnTop`), 2 × 3 a 440/390/360, el número grande y la fila de `G` no se cortan, la tarjeta va donde dice `BG_ARRIBA` y los números siguen siendo los del modelo; de noche el texto se distingue del fondo. |
| `c09-guardar` | B8 y `bgSave(montos)`: `S.essentials = Σ a`, los montos quedan en `S.pro.grp`, nombres y colores no cambian, queda guardado al recargar; **«cambia lo mismo que hoy cuando se cambia lo básico en Ajustes»**: Hoy entero, «Lo que te queda», «Por día», `monthParts()`, `freeCash()`, `dayAmount()`, `fundStep(1..3)` y `aguiParts()` son idénticos por `bgSave` y por la hoja de Ajustes (meta del ahorro en 1, 2 y 3 meses, aguinaldo, subir y bajar, dólares); de cero crea los 5 grupos con nombre de fábrica y color de D4; **$850.50 → $851**; con la suma en 0 no guarda. |
| `c10-quincena` | B9 con el modelo (`quincena()`): `Gh = máx(0, Sgh − eh) + Oh` desde el 1 o el 16, las cajitas «Primera»/«Segunda» salen de `q1` y `q2` del plan (no restan dos veces), la frase «Pasá…» o «Esta quincena no alcanza por…», la hoja «Por quincena» (Entra − Sale − Lo gastado = Queda = la cajita); 17 casos fijos (los días 1, 10, 15, 16, 20, 30, febrero, B0, dólares, inglés, cuenta desde el 16 aunque sea antes del día de pago) y 120 al azar; sin cajitas con la quincena apagada, `a ≥ inc` o `a = 0`. Solo sin deudas ni pagos del mes. |
| `c11-hojas` | Lo que la persona toca: la hoja de un grupo («Te quedan {r} de {a}», «Anotar en {grupo}», «Lo último» con los 2 más recientes, «Ver los {n} gastos ›»), **«Anotar lleva 2 toques y el monto»**, la lista de gastos (2b: del más nuevo al más viejo, solo el período, sin «Pegar lo del banco»), la hoja de un gasto (2 × 3, cambiar de grupo, el marcado lo deja en «Otros», quitar pide confirmar), «Anotar a mano» (2 × 3, sin grupo va a «Otros»), «Cuánto va a cada grupo» (campos con lo guardado, botón de color de 48 px, la suma se mueve mientras escribís, renombrar con tope de 30 y vacío = de fábrica, la suma en 0 no guarda), «Color de {grupo}» (5 círculos, borde de 3 px en `--text` solo en el elegido, nunca el azul), las puertas (la fila «Anotá lo que gastás» lleva a la tarjeta; con el PRO apagado sigue como hoy). **Nuevo (29 oct):** 80-Q2 (la hoja del grupo que se pasó dice «−₡30,000 te pasaste de ₡90,000», no «Te quedan −₡30,000 de…»); 1A (en la hoja de un grupo con 1 o 2 gastos no sale ningún «Ver…gastos ›»; con 3 sale «Ver los 3 gastos ›» y lleva a la lista de 3 filas; la fila de «Otros» sigue llegando a su lista con 2); 3A (los 5 nombres de «Cuánto va a cada grupo» tienen borde, y el mismo grosor, estilo, color y fondo que un campo de monto sin foco); 80-Q9 (los nombres son 5 campos de texto siempre a la vista, el escrito como valor y el de fábrica como `placeholder`, la hoja abre con el foco en el primer monto); 80-Q10 (cada color es un botón `[data-action="bg-c"]` con su círculo `.bg-ci` de 48 px y el nombre abajo adentro del mismo botón; el elegido lleva el borde de 3 px en `--text` y los otros el mismo borde transparente; en «Cuánto va a cada grupo» el botón de color es `.bg-cbtn`, un círculo de 48 px); 80-Q3 al teclear y al pegar un nombre; 80-Q5 (toda puerta `ess` de las cuatro pestañas y la fila de «Tu mes» lleva a la tarjeta); 80-Q11 (después de confirmar, «Quitar» vuelve a la lista de donde se abrió —la del grupo o la de «Otros»— ya sin el gasto y con el total nuevo, y abierta sola se cierra). |
| `c12-textos` | Regla 7: las 29 claves de 6u.5 (con `bg_over_row` y `bg_de`; `bg_all_one` salió, 1A) con el texto exacto del spec en ES y EN, `bg_de` en cada cajita, «Ver…gastos ›» con 1, 2 y 3 gastos (1A: con 1 o 2 no sale, con 3 dice `bg_all`) y el nombre de la fila `#bgMore` (3B) en los dos idiomas, las 3 que cambian (6u.3), las 4 «que ya existen», las que salen (`pp_s2a_n`, `pf_g_rec`, `bg_all_one`, «Sin grupo», «Esta semana», «Por semana»), paridad 1:1 de claves y de `{marcadores}`, y en unas 50 pantallas y hojas (4 estados × 2 idiomas) nada de `undefined`, `NaN`, `{marcador}`, ni frases del otro idioma, ni errores `i18n missing`; los nombres de fábrica en la tarjeta. |
| `c13-sin-tarjeta` | B1b y B1d: PRO apagado con grupos y gastos guardados, un teléfono que nunca tuvo el PRO, sin salario, sin lo básico (queda solo «Presupuesto PRO · Activo ›» y no se resta nada); `free < 0` («No alcanza por…», `r_short_b`, «Qué podés mover ›», rótulo del total, y con «Otros» encima `G − free`); `free ≥ 0` y `G > free` (la tele); `free − G = 0`; inglés y dólares. |

Cada estado de c02, c03, c05, c06, c08 y c13 se compara entero con el modelo (`revisar`); c10 compara las cajitas, la frase y la hoja de la quincena con `quincena()`.

## Lo que el spec del 29 oct ya decide (antes estaba en «El spec no dice»)

Los números de línea son de `docs/HOMECOMING-v7-SPEC.md` en `proto/v780-wip` (`spec_wip`). El punto es el de la lista de abajo, que sigue con los números del spec de `7d08c17f`.

| Punto de abajo | Qué decide el spec ahora | Qué hace la prueba |
|---|---|---|
| 1 (cómo se leen las barras) | Línea 3796: cada cajita lleva `.bg-b` y su relleno es `.bg-b > i`; la barra grande es `#bgCard .bg-big`. | Lee solo esos ganchos (`barrasC` en `_v780.py`). |
| 3 (`a_i = 0` con gastos) | D5, línea 3628: con `a_i = 0` y gastos la barrita va rayada. Sigue sin decir si además sale «te pasaste». | Exige la barrita llena y rayada; acepta las dos en lo de «te pasaste». |
| 4 (el total de «Tu mes») | 80-Q1, línea 3757, con 4A (6u.1, línea 3615): con `free − G ≥ 0` el rótulo es «Lo que te queda» y el monto `free − G`; con `free − G < 0`, «No alcanza por {G − free}», también cuando `free ≥ 0` (antes: «Lo que te queda −₡x»). | c02 y c03 miden rótulo y monto. |
| 5 (archivo con nombres con HTML) | 80-Q3, línea 3758: un nombre con `<` o `>` queda vacío y no descarta los grupos. Línea 3759 (80-Q4): `Σ a = 0` de un archivo se descarta. | c07 mide las dos cosas. |
| 7 (cómo se cambia el nombre) | 80-Q9, línea 3765, con 3A: son campos de texto siempre a la vista (los que no llevan `data-amt`), con el borde y el fondo de los otros campos; vacío = el de fábrica como `placeholder`. | c11 lee los 5 campos y su borde y fondo. |
| 11 (`Ver los {n} gastos` con 1 o 2) | 1A, 6u.4 2 (línea 3711) y 2b (línea 3712): solo con más de 2 gastos; con 1 o 2 no sale y `bg_all_one` salió del diccionario (6u.1, línea 3615). | c11 (1, 2 y 3 gastos) y c12 (1, 2 y 3 en ES y EN, y la clave en `SALEN_CLAVES`). |
| 12 (`r < 0` en la hoja del grupo) | 80-Q2, línea 3757: «−₡8,900 te pasaste de ₡50,000» (`bg_over_of`). | c11. Con `a = 0` sigue sin decir la frase. |
| 14 (`ess`) | 80-Q5, línea 3760: toda puerta `ess` lleva a la tarjeta, también la fila de «Tu mes». | c11 las busca en las cuatro pestañas. Qué elemento de Hoy es «Lo básico» sigue sin decirse. |
| 20 (el título) | 1A, línea 3614: queda `bg_title`. | Sin cambio. |
| 3B (nombre de `#bgMore`) | B7, línea 3663 y tabla de 6u.5. | c02, c03 y c12. |
| 80-Q8 | Línea 3763: la cajita que se pasó no dice «de {a_i}». | c02 y c03. |

## Lo nuevo que el spec del 29 oct no dice (y la prueba no adivina)

25. **Con qué CSS se dibuja el «borde fino de 1,5 px en el mismo color»** de la barrita rayada (D5, línea 3628). Se acepta un `border`, un `outline` o una sombra de 1,5 px sin desenfoque, puesta en `.bg-b` o en su relleno, en el color del grupo. La app construida usa `box-shadow: inset 0 0 0 1.5px` en `.bg-b`. Del fondo de las rayas («4 px de fondo») no se mide el color: solo que el degradado repite cada 10 px (`repeating-linear-gradient`, `135deg`, cortes en 6px y 10px).
26. **«Al escribir, esos dos signos no entran»** (80-Q3, línea 3758): no dice si el campo los esconde o si solo no llegan al nombre guardado. Se exige lo guardado (tecleando `a<b>c` y «Guardar», el nombre es `abc`; pegando `x<img>y`, no queda ningún `<` ni `>` y los 5 grupos siguen). Lo que muestra el campo se anota en `info_Q3_el_campo_muestra_tras_teclear`.
27. **«Quitar» abierta sola** (80-Q11, línea 3766: «Si se abrió sola, se cierra»): no dice cómo se abre una hoja de gasto sola. Se usa `shGasto(id)`, la función de la v7.70.4. Desde «Lo último» de la hoja del grupo el spec nombra solo las dos listas: a dónde vuelve se anota (`info_Q11_desde_Lo_ultimo_vuelve_a_la_hoja_del_grupo`) y no se exige.
28. **Qué elemento de Hoy es «Lo básico»** (6u.4 pantalla 6, 80-Q5): en Hoy no hay ningún `data-action="ess"`. Se prueban las puertas `ess` que haya en las cuatro pestañas y se anota a dónde lleva la cajita «Hasta tu día de pago» de Hoy (`info_puertas_Q5_Hoy_Hasta_tu_dia_de_pago_lleva_a`).
29. **El texto que se pega en B0** (80-Q6, línea 3761): se usa «Compra por ₡15,000 en FERRETERIA UNICA», que es lo que R2 de 6q describe; el teléfono de la prueba no deja leer lo copiado, así que se abre la hoja con el cuadro (70-Q9). Si Safari instalada leyera lo copiado, el camino sería otro (no comprobado en iPhone).
30. **El borde de 3 px del círculo elegido «por dentro de los 48 px»** (80-Q10, línea 3765): se mide que el círculo mida 48 × 48 con `box-sizing: border-box` y un `border` de 3 px (en `--text` el elegido, transparente los otros). Un `outline` no valdría (va por fuera).

## El spec no dice (y la prueba no adivina)

Cada punto dice la línea de `docs/HOMECOMING-v7-SPEC.md` (commit `7d08c17f`) y qué hace la prueba. Los puntos 1, 3 (en parte), 4, 5, 7, 11, 12 (en parte), 14 (en parte) y 20 ya los decide el spec de `proto/v780-wip`: ver la tabla de arriba.

1. **Cómo se leen las barras** (línea 3774 a 3778, el contrato no da ids para ellas). Se toma como barra un elemento sin texto de 3 a 24 px de alto y 24 px o más de ancho con un hijo que es el relleno, o un `<progress>` / `role=progressbar`. Si el relleno se dibuja de otra manera (un `<canvas>`, un `background` con degradado), el aspecto `barras` no lo ve.
2. **El color de fábrica de cada grupo** (línea 3619 a 3626, D4). Lista «Casa, dorado; Comida, verde; Pasajes, celeste; Familia y salud, rosado; Gustitos, violeta» y no dice que sean los de fábrica cuando `c` falta. La prueba supone que sí: c09 `de_cero_colores_de_fabrica_D4`.
3. **`a_i = 0` con gastos** (línea 3656): dice «−{s_i}» y la barrita llena; no dice si además sale «te pasaste». La prueba acepta las dos.
4. **El total de «Tu mes» y el consejo con `free ≥ 0` y `free − G < 0`** (línea 3663 y 3664): «Lo que sigue mirando el plan (`free < 0`): `r_short_b`, «Qué podés mover ›» y el rótulo del total». La prueba exige esos tres solo con `free < 0`; con `free ≥ 0` y `G > free` exige que NO salgan el consejo ni «Qué podés mover», pero **no mide el rótulo del total** (no dice si es «Te queda» o «No alcanza»).
5. **Un archivo con nombres con HTML o `__proto__`** (línea 3637: «no entran»): no dice si se rechaza el archivo entero o solo esa parte. La prueba solo exige que no contamine `Object.prototype`, que no quede un `__proto__` propio adentro, que nada se ejecute y que la app siga; `info_html_archivo_queda` anota qué quedó.
6. **Un nombre de más de 30 letras en un archivo** (línea 3634, «de 1 a 30»): no dice si se corta o se descarta el `grp`. No se prueba.
7. **Cómo se cambia el nombre de un grupo** (línea 3713, «se toca para cambiarlo»): no dice el gesto. La prueba toca el nombre y pide que aparezca algún campo de texto en la hoja; si la implementación abre otra cosa (un diálogo del navegador), c11 falla en `repartir_tocar_el_nombre_da_un_campo_de_texto` aunque cumpla el spec: es una duda de la prueba, no del producto.
8. **Si `bgSave()` vuelve a dibujar la pantalla** (línea 3776): dice «hace lo mismo que Guardar». La prueba llama `render()` después y anota en `info_vuelve_a_pintar_se_pone_al_dia_sola` si ya lo había hecho.
9. **`bgSave` con montos que no son números** (vacío, texto, negativos): no dice. Solo se exige que no deje la app en B0 ni a medias.
10. **Redondeo en otra moneda** (línea 3671, «$850.50 → $851»): no dice si se redondea cada grupo o la suma. Se prueba el caso del spec (un solo grupo con `.50`) y que, con tres montos de $100.40, `Σ a = essentials` y la tarjeta siga (`info_dolares_100.4_x3_*` anota qué hizo).
11. **«Ver los {n} gastos ›» con n = 1 o 2** (línea 3709 y 3710): solo dice que con 0 no sale. La prueba lo anota (`info_grupo_un_gasto_sale_Ver_los_1`) y no lo exige.
12. **«Te quedan {r} de {a}» con `r < 0` o `a = 0`** (línea 3709): no dice la frase. Se exige que el −{x} aparezca.
13. **Si la hoja de un grupo se cierra al anotar** (línea 3709): no dice. Se anota (`info_anotar_la_hoja_se_cierra`).
14. **«Tocar “Lo básico” en Hoy»** (línea 3718, 6u.4 pantalla 6): Hoy (v7.70.4) no tiene un elemento que se llame así. Se prueba la fila «Anotá lo que gastás» de la hoja «Lo básico» (hard) y la fila «Lo básico» de «Tu mes» (solo `info`).
15. **«Hoy tenés {ess} de lo básico.» con grupos buenos** (línea 3629): lo pide en B0; con grupos buenos no dice si sale. Solo se anota.
16. **`bgState()` con el PRO apagado** (línea 3774 dice «`ok` es falso en B0 y B1b»): el PRO apagado no es ninguno de los dos. La prueba exige `ok` falso y `G = 0` porque «con `ok` falso, `G = 0`» y 6u.4 pantalla 6 dice «todo queda como hoy».
17. **B9 en B0 y B1b**: B1d dice `G = 0`; B9 no lo repite. Se supone `Gh = 0`.
18. **La quincena con un gasto grande entero en una mitad** (línea 3783, 6u.7): el «no alcanza» falso está abierto y cambia N7. **No se prueba** (el modelo sigue 6q.3 N7 con B9 como dice 6u.2).
19. **El recorrido del PRO** (línea 3719, pantalla 7): «sus textos van en una tanda aparte». No se prueba.
20. **El título** (línea 3749): la consulta propone «En qué se te va lo básico» y espera a Wilmer. La prueba exige `bg_title` tal cual está en la tabla (línea 3724). Cuando Wilmer decida, hay que cambiar `_textos780.py`.
21. **Cifras de pantalla que 6u no da**: cajita de al menos 80 × 44 px, contraste de noche de al menos 3:1 en el texto de una cajita, 8 px de la barrita (se mide que haya una barrita, no su alto). Son pisos míos; ajustarlos es una decisión de quien arregla.
22. **«A 320 se mide si caben 2 columnas»** (línea 3708): la prueba anota cuántas columnas hay a 320 (`info_columnas_a_320`) y exige 2 × 3 solo a 440, 390 y 360.
23. **Orden de gastos con la misma fecha** (línea 3710, «como 70-Q12»): no se prueba (las fechas de la prueba son distintas).
24. **Nombres con «…»** en una cajita angosta: 6u.6 pide «ninguna cajita cortada»; un nombre de 30 letras con puntos suspensivos se anota (`info_nombres_con_elipsis_(el_spec_no_dice)`) y no hace fallar.

## Lo que no se prueba

* **iPhone real**: no comprobado en iPhone (el spec también lo dice, línea 3786). El desenfoque de iOS y la letra SF Pro no se miden.
* El recorrido del PRO (punto 19) y las fotos que Wilmer usa para aprobar los textos.
* Pegar lo del banco (`pfPaste`, `pfFromText`): no cambia con 6u salvo que el grupo `''` ahora es «Otros»; no se recorre.
* La hoja «Por día» con `free − G` (6u.2 B7): «La fila “Lo que te queda” de su hoja también es `free − G`». Se cubre `#mnDay`, no la hoja.
31. **3A: «el borde y el fondo de los otros campos»** (80-Q9, línea 3765). La prueba compara el nombre con un campo de monto de la misma hoja **que no tiene el foco** (el primer monto abre con el foco y con su aro azul de 3 px: eso no es "el borde de los otros campos"). Mide grosor, estilo, color y fondo calculados; no mide el aro del foco, ni la altura, ni la letra. El spec no da el espacio entre un grupo y el siguiente; `ba2b7033` lo pone en 20 px («para que el nombre y su monto se lean juntos»), y la prueba **no** lo mide.
32. **4A y la tarjeta de arriba**: 80-Q1 dice que el total de «Tu mes» «lo dice también cuando `free ≥ 0`, como la tarjeta de arriba». La prueba ya medía la tarjeta (`#moneyCard .big`, rótulo y monto) con `free − G`; ahora el total de «Tu mes» pide el mismo rótulo `mn_short` y el monto sin signo. El texto pegado a un «−» ya no se acepta.
33. **1A con la lista de «Otros»**: 6u.4 2b dice que la fila de «Otros» abre su lista; con 1 o 2 gastos en «Otros» el spec no la esconde (solo la esconde con 0). La prueba lo exige (en c11 «Otros» tiene 2 gastos y la lista se abre).

* Armá tu plan y el plan de pagos «no cambian»: lo cubre `mathcheck.py`, no esta prueba.

## Contra la app construida y contra las anteriores (puesta al día del 29-30 oct)

| App | Resultado |
|---|---|
| `proto/v780-wip` @ `ba2b7033` (v7.80.1) | **Los 13 casos pasan**, con la letra del contenedor y con `letra-angosta.conf` (Chromium). |
| `f57a8929` (la v7.80 de beta-prueba, antes de 1A, 3A y 4A) | **Fallan 6 de 13**: c02 (`ok_modelo_tumes`), c03 (`ok_tele_igual_al_modelo` y `ok_tele_80Q1_4A_*`), c06 (`ok_cerrar_pantalla_igual_al_modelo`), c11 (`ok_1A_grupo_un_gasto_no_trae_Ver_gastos`, `ok_1A_grupo_dos_gastos_*`, `ok_repartir_80Q9_3A_*`), c12 (`ok_salen_es_claves` y `ok_salen_en_claves` por `bg_all_one`, `ok_1A_*` con 1 y 2 gastos) y c13 (`ok_gasto_pasa_tumes`). Pasan c01, c04, c05, c07, c08, c09 y c10 (no miden nada de lo nuevo: son los controles). |
| `proto/v780-wip` @ `50795516` (la de la ronda anterior) | Los 13 pasaban entonces; con la prueba de hoy ya no: vale lo de `f57a8929` en lo que cambió. |
| `83a5c65c` (lo que revisó Revisión, antes de 80-Q8 a 80-Q11, 2B y 3B) | **Fallan 10 de 13**: c02 (`tumes`, `barras`), c03, c05, c06 (`cerrar_pantalla_igual_al_modelo`), c07 (3 pantallas), c08 (`tumes`, `barras`), c11 (barritas, borde de los círculos, `.bg-ci`), c12 (las 30 claves, 3B) y c13 (`tumes`). Pasan c01, c04, c09 y c10 (no miden nada de lo nuevo). |
| `7d08c17f` (v7.70.4) | **Los 13 fallan** con mensajes claros (abajo). |

Contra la v7.70.4: `python v780test.py` contra `7d08c17f` (sin maqueta): **los 13 casos fallan** y con mensajes claros (`ok_existe_bgState: false`, `ok_existe_bgSave: false`, `ok_existe_BG_ARRIBA: false`, `ok_bgCard_existe: false`, `ok_nuevos_es_estan_las_29_claves: false` con la lista de las que faltan; c12 ya no cae en «excepcion»). Controles que sí pasan con la v7.70.4 (para ver que la prueba no falla por todo): `ok_moneyCard_big`, `ok_cta_no_es_de_los_grupos_*`, `ok_existen_los_cuatro_siguen_igual_en_es`, `ok_pantalla_ninguna_frase_del_otro_idioma`.

## Mutantes contra la app construida (los que valen hoy)

`python v780mutantes_app.py <carpeta app>` copia la app con UN cambio a propósito y corre los casos que lo tienen que ver. Contra `ba2b7033` (v7.80.1): **los 39 mutantes los ve la prueba** (los 33 de antes, ajustados al texto de la v7.80.1 donde cambió, menos `all_one_siempre_Ver_los_n` que ya no tiene de dónde, más 7 de 1A, 3A y 4A: 3 + 3 + 1 de 80-Q1; `q3_al_teclear_si_entran` necesitó un caso nuevo, escribir «hola<» con el signo al final, porque el campo ya esconde los signos y el mutante solo se notaba con la última tecla). Por tema: 80-Q1 con 4A (3: rótulo que mira `free` y no `free − G`, monto que vuelve al «−» con `free ≥ 0`, rótulo que nunca dice «No alcanza por»), 3B (3), 2B/D5 (7: sin rayas, rayas a 45°, de 3 px, sin borde, borde de 3 px, borde rojo, rayada también con `r = 0`), 80-Q8 y `bg_de` (2), 80-Q2 (1), 80-Q11 (1), 1A (3: «Ver los» siempre que hay gastos, con 2 o más, solo con 4 o más), 3A (3: nombre sin borde, sin fondo, con otro color de borde), 80-Q9 (3: sin `placeholder`, sin foco en el monto, el de fábrica como valor), 80-Q10 (4: botón de color cuadrado, los otros sin el borde transparente, borde de 2 px, borde en el azul), 80-Q3 (3: al teclear sí entran, un archivo descarta los grupos, un archivo deja el nombre), 80-Q4 (2), 80-Q5 (1) y 80-Q6 (2: «Pegar lo del banco» arriba, B0 sin título). Un mutante (`q4_archivo_con_suma_cero_entra`) lo ve c07 por una excepción, no por un `ok_*` limpio; vale, pero el mensaje es pobre. Los textos que cambian están en la tabla del mismo archivo (`M`).

## La maqueta ya no está al día

La maqueta de v7.80 de mentira (`maqueta/`) y sus 41 mutantes (`../v780mutantes.py`) son de la primera versión de la prueba (spec de `7d08c17f`). No se actualizó: no tiene las barritas rayadas, ni los campos de nombre, ni los botones de color con `.bg-ci`, ni `bg_over_row`, así que ya no pasa los casos nuevos. Se dejan como historia (el 41 de 41 de abajo vale para esa versión). Lo que valida la prueba de hoy son los 33 mutantes de arriba contra la app construida.

## Mutantes de la maqueta (primera versión de la prueba)

`python v780mutantes.py` corre cada mutante de la maqueta (`V780_MUT=nombre`) contra los casos que lo tienen que ver y dice cuál falla. Sin mutante la maqueta pasa los 13 casos (control). **Los 41 mutantes que se probaron los ve algún caso.** Cada fila: qué se cambió y qué falló (aspecto exacto en el JSON del caso).

| Mutante (qué cambia) | Casos que fallan |
|---|---|
| `X_menos_O`: `X = M − Sg − O` (Otros baja también las cajitas) | c03 (`tele_la_tarjeta_no_se_mueve`, `tele_bgState`), c04 (inv. 1: `X = Σ r_i`), **c02** (`modelo_bgState`, `modelo_tarjeta`) |
| `G_sin_O`: `G` sin Otros | c03 (`tele_no_alcanza_por_50000`, `tele_sin_por_dia`, `tele_hoy…`), **c02** (bgState, queda, pordia, hoy, tumes) |
| `G_sin_max`: `G = (Sg − M) + O` sin `máx(0, …)` | c03 (`maqueta_lo_que_te_queda_250000`), c04 (inv. 4 «vuelve al monto») |
| `G_solo_O`: `G = O` (olvida lo que pasa de `M`) | c03 (`pasado_G_100000_y_queda_150000`) |
| `G_doble`: lo que pasa de `M` cuenta dos veces | c03 (`pasado_G_100000…`) |
| `r_sin_negativos`: `r_i` nunca baja de 0 | c03 (`maqueta_gustos_menos_8900`), c04 (inv. 1) |
| `queda_sin_G`: «Lo que te queda» sin restar `G` | c03 (`tele_no_alcanza_por_50000`), c04 (inv. 3) |
| `pordia_sin_G`: «Por día» sin restar `G` | c03 (`tele_sin_por_dia`) |
| `pordia_sin_piso`: «Por día» redondea en vez de bajar al múltiplo de 100 | c03 (`tele_grande_antes_750000_y_24100…`), **c02** (`modelo_pordia`) |
| `pordia_dias_que_faltan`: «Por día» entre los días que faltan | c03, c05 (los tres pagos) |
| `hoy_sin_G`: Hoy no resta `G` | c03 (`tele_hoy_no_alcanza_por_50000`), **c02** (`modelo_hoy`) |
| `tumes_sin_fila`: «Tu mes» sin la fila `#bgMore` | c03 (`tele_tu_mes_fila_de_G`) |
| `tumes_total_sin_G`: el total de «Tu mes» no resta `G` | c03 (`tele_igual_al_modelo`…) |
| `barra_sin_tope`: la barra pasa del 100 % | c03, **c02** (`modelo_barras`) |
| `barra_color_fijo`: la barra no cambia de color | c03 |
| `color_cta`: un grupo usa el azul de la barra grande | c03 (colores) |
| `periodo_estricto`: el período empieza un día después del pago | c03 (`limpio_solo_cuenta_lo_del_dia_de_pago`), c05, **c02** |
| `hasta_manana`: cuenta los gastos de mañana | c03 (`futuro_igual_al_modelo`), c05 |
| `desde_el_1`: el período empieza el día 1 del mes | c03 (`limpio_…`), c05 |
| `ess_viejo`: `S.essentials` no sigue a la suma de los grupos (dos números de lo básico) | c06 (`ajustes_hoja_dice_hoy_tenes`, …) |
| `no_guarda_ess`: «Guardar» no escribe `S.essentials = Σ a` | c09 (`escribe_essentials_es_la_suma`) |
| `suma_cero_guarda`: `bgSave` con la suma en 0 sí guarda | c09 (`suma_cero_no_cambia_nada`) |
| `b0_con_cajitas`: en B0 la tarjeta sigue con cajitas | c06 (`…tarjeta_dice_solo_reparti`) |
| `activar_sin_hoja`: prender el PRO no abre «Cuánto va a cada grupo» | c06 (`activar_se_abre_la_hoja`) |
| `puerta_a_la_hoja`: la fila «Anotá lo que gastás» no lleva a la tarjeta | c11 (`puertas_fila_lleva_a_la_tarjeta`) |
| `mig_gus_a_otros`: la migración manda `gus` a Otros | c07 (`migra_al_abrir_cada_k`, `migra_en_archivo_cada_k`) |
| `ejemplo_conserva_montos`: cargar un ejemplo deja los montos | c07 (`ejemplo_es_B0`) |
| `quin_sin_O`: B9 sin Otros | c10 (`fijo_el_16_con_otros`) |
| `quin_sin_max`: B9 sin `máx(0, …)` | c10 (`fijo_N2_el_20_sin_gastos`) |
| `quin_todo`: B9 resta todo lo anotado sin descontar lo básico de la quincena | c10 (`fijo_N2_el_10_gustos_450`) |
| `quin_en_b0`: B9 resta aunque la tarjeta esté en B0 | c10 (`fijo_B0_no_resta`) |
| `anotar_va_a_otros`: «Anotar en {grupo}» guarda en Otros | c11 (`anotar_en_casa_12500…`) |
| `marcado_se_queda`: tocar el grupo marcado de un gasto no lo deja en Otros | c11 (`gasto_tocar_el_marcado_lo_deja_en_Otros`) |
| `lista_sin_ordenar`: la lista no va del más nuevo al más viejo | c11 (`lista_cuatro_filas_del_mas_nuevo…`, `grupo_dos_mas_recientes_en_orden`) |
| `lista_con_el_de_antes`: la lista trae gastos de antes del día de pago | c11 (`lista_total_del_periodo`) |
| `quedan_textos`: «Sin grupo», «Esta semana», «Por semana» siguen en el diccionario | c12 (`salen_*`) |
| `apagado_resta`: con el PRO apagado igual se resta `G` | c13 (`apagado_bgState_no_resta`) |
| `b1b_resta`: sin salario igual hay tarjeta y se resta `G` | c13 (`sin_salario_G_es_cero`) |
| `parejas_desiguales`: las cajitas de una fila miden distinto | c08 (`parejas`) |
| `scroll_de_lado`: la tarjeta se pasa del borde de la pantalla | c08 (`tarjeta`, `hscroll`) |
| `caja_recortada`: cajitas de alto fijo con lo de adentro cortado | c08 (`recortes`, `barras`) |
| `una_columna`: las cajitas en una sola columna | c08 (`dos_columnas`) |
| `caja_sale`: una cajita se sale de la tarjeta | c08 (`cajas`) |
| `numero_cortado`: el número grande de la tarjeta se corta | c08 (`numero`) |
| `contraste_noche`: de noche el texto de las cajitas casi no se lee | c08 (`noche_texto_se_distingue_del_fondo`) |

Los de arriba del pedido original: `X = M − Sg − O` lo ven c03, c04 y c02; `G` sin Otros lo ven c03 y c02.

Dos hallazgos de la propia prueba durante el trabajo: (1) `numero_cortado` pasó la primera vez porque `.big` es `display: table` y ignora el ancho; la maqueta se corrigió (`display:block`) y el mutante quedó visto; (2) `puerta_a_la_hoja` no lo veía c06 (la puerta es de c11); se movió en la tabla de `v780mutantes.py`.

## Tiempos

Con la maqueta, la letra del contenedor: **692 s (11 min 32 s) para los 13 casos**; c02 (500 estados) tarda unos 185 s, c04 80 s, c08 90 s, c05 25 s, el resto menos de 70 s cada uno. Contra la v7.70.4 (sin maqueta) los casos terminan enseguida: unos 55 s en total. Los 41 mutantes con `PARALELO=3`: unos 25 min.

Con la letra angosta (`FONTCONFIG_FILE=$PWD/letra-angosta.conf`, la maqueta): también pasan los 13 casos. Con la maqueta en modo `const` (`decl-const.js`) pasan c01, c13 y c08 (el camino que reescribe la declaración de `BG_ARRIBA`).

Puesta al día (29-30 oct), contra la app construida con la letra del contenedor: los 13 casos tardan unos 10 minutos (c02 180 s, c04 76 s, c05 50 s, c08 71 s, c10 57 s, c11 64 s; el resto menos de 30 s), solos; si corren dos corridas a la vez, c02 y c05 tardan el doble. Los 33 mutantes con `PARALELO=3`: unos 25 minutos.
