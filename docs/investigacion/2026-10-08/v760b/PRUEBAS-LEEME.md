# v760b.py · segunda tanda de v7.60

Escritas desde el spec por quien NO construye (regla 12). El constructor las corre, las ve fallar y arregla la app hasta que pasen. **Si cree que una prueba está mal, lo dice y se discute; no se relaja un `assert` en silencio.**

Alcance (tarea del 8 oct): spec 6l, «Decidido en el cierre de v7.60 (Wilmer, 8 oct, con fotos)» puntos 1–4 y «Reglas de M que salieron al construir v7.60» regla 3 (`docs/HOMECOMING-v7-SPEC.md`). Base: `proto/v760` @ 46d8af1 (v7.60 ya construida). Caché: sigue `homecoming-v7.60`. **No entra** U3–U6 ni el rediseño de Tu plan (no hay prueba de ellos). Tampoco los puntos 6–8 que el spec ganó el 8 oct (`ab81015`: fecha quieta, «unos N meses», paso 4 con empate).

**Revisión crítica (8 oct): `CRITICA.md`.** Corrió todo contra la base y contra el prototipo, escribió implementaciones equivocadas aparte y corrigió esta prueba sin bajar ninguna exigencia: +4 casos (d1-06 el recorrido de Deudas, t1-02, t3-01, t3-02), +comprobaciones en d3-01 (pegar sobre «0», «0» y otro 0), d3-02 (`#dBal`), r3 (cada toque mira el campo de nuevo), d1-02 (D4), un «lo dice» de t1-01 menos estrecho y líneas **«PARA EL CIERRE (no falla)»** con las frases que el spec manda leer y listar. Lo marcado **agregado** abajo es de esa revisión.

> Nota al copiar al repo: `v760b.py` va en `pruebas/` junto a `v760test.py` y `v760fix.py`; sin argumento prueba `../app`. Fuera del repo (donde se escribió) cae en `base/app`, una copia de 46d8af1.

## Cómo se corre

```
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
python v760b.py [carpeta-de-la-app]       # sin argumento: ../app; si no existe, base/app junto a este archivo
SOLO=d3-01 python v760b.py                # casos cuyo id o nombre contiene el texto; coma para varios
MOTORES=chromium python v760b.py          # por defecto chromium y webkit (todos los casos de pantalla y de escribir corren en los dos)
MAX=100 python v760b.py                   # muestra todas las diferencias (por defecto 6 por caso)
LISTAR=1 python v760b.py                  # lista los casos
V760TEST=ruta/v760test.py python v760b.py # solo t1-01 y t1-02: qué v760test.py lanzar (por defecto el de al lado, o base/pruebas/)
MD_DIR=carpeta python v760b.py            # solo t2-01: dónde están v760-LEEME.md y v760-CRITICA.md (por defecto, junto a este archivo)
```

Reloj fijo (3 oct 2026, 10:00), puertos al azar entre 20000 y 60000, un navegador a la vez. Sale con código 1 si algo FALLA o se CAE (**EXCEPCION es un defecto de la prueba, no de la app**: avisar). Duración: unos 15 minutos con los dos motores (890 s contra la base, 20 casos: Chromium ~9 con t1-01 y t1-02, WebKit ~6; el autor medía 771 s con 16 casos).

ES y EN en todo; 390 y 320 donde hay pantalla: d1-01, d1-03 y d2-01 en los dos anchos y los dos idiomas; d1-02 y d1-04 en 390 (los dos idiomas); d3-* y r3-* en dos combinaciones de idioma, ancho y moneda cada uno (la etiqueta de cada comprobación dice cuál: «es/390/₡», «en/320/$»…).

## Los 20 casos (16 del autor + 4 de la revisión crítica, ver `CRITICA.md`)

| Caso | Punto del spec | Qué lee (y falla en la base porque lee otra cosa) |
|---|---|---|
| d1-01 | cierre v7.60 · 1, Deudas | Ropa ₡60,000/₡20,000 + Tele ₡100,000/₡50,000. Con pago ₡70,000 (lo de más en 0) y ₡100,000: no hay `#planOrder` (la línea «Primero {name}…»), la línea de pago es exactamente «Pagás ₡70,000 al mes: justo lo necesario.» / «You pay ₡70,000 a month: just what is needed.» (con ₡100,000 queda «…₡30,000 más que tus pagos.»), sin «Si algún mes podés pagar más…»; Cambiar mi pago y las cuatro pestañas de ¿Y si…? no nombran una deuda «primero» ni dicen que el pago pasa a otra. **D4** (no se rompe): «¿Por qué este orden?» y los botones de orden siguen escondidos. Controles: se quedan «Cambiar mi pago», «¿Y si…?», la lista de las dos cuotas y «Tus compras a cuotas no cobran intereses…»; con tarjeta + cuota sigue «Primero Tarjeta, la única que cobra intereses.», la frase larga de `plan_budget_min` y los tres controles de orden |
| d1-02 | cierre v7.60 · 1, misma condición que `cuoSolo` (toda deuda **con saldo**) | una sola cuota, una tarjeta ya pagada (saldo 0) + dos cuotas, dos cuotas con «avalancha» guardado, un préstamo pagado + una cuota: sin «Primero {name}…» y con lo de más en 0 la línea nueva. Controles: una cuota con ₡100,000 («…₡60,000 más que tu cuota.»); «Faltan de anotar» + cuotas (con plata de más y con pago justo), préstamo al 10 % + cuotas, tarjeta + cuota y una tarjeta sola siguen como hoy |
| d1-03 | cierre v7.60 · 1, Armá tu plan | desde Deudas con las dos cuotas y pago ₡100,000 y ₡70,000: las pantallas que se ven son 0, 1, 3 y 5 (el 2 y el 4 se saltan, como hoy); ninguna dice «Tu plan empieza por {name}» ni «… pasan a {next}» / «starts with» / «moves to»; el paso 5 no tiene `.wz-starts`; se queda «Terminás todo en 3 meses…» y «Empezar mi plan». Lo mismo después de «Cambiar» lo de más (se teclea 5000 + Intro), de volver de cambiar una deuda (`wiz-edit5` → «Guardar cambios») y al terminar el plan (Deudas sin línea de orden). Controles: tarjeta + cuota y «Faltan de anotar» + cuotas siguen con «Tu plan empieza por …» y «pasan a …» |
| d1-04 | cierre v7.60 · 1, Armá tu plan | una sola cuota, tarjeta pagada + dos cuotas y una **persona nueva** (nada guardado, plan sin hacer) que anota una cuota y la que anota dos: el paso 5 no dice «Tu plan empieza por…» ni «pasan a…»; el 2 no se pregunta |
| d1-05 | cierre v7.60 · 1, clave nueva | `t('plan_budget_min_cuo',{budget})` en ES y EN: «Pagás <strong>₡70,000</strong> al mes: justo lo necesario.» / «You pay <strong>₡70,000</strong> a month: just what is needed.»; `plan_budget_min` no cambia. Sin la clave `t()` devuelve `⟨plan_budget_min_cuo⟩` y la consola dice «i18n missing» |
| d1-06 | cierre v7.60 · 1, regla de construcción («se lee cada frase»); **agregado por la crítica** | el recorrido de Deudas (los 2 consejos de la pestaña): su 2.º paso ilumina `#planOrder` y se llama «A cuál le toca primero» («Cuando una se termina, va a la siguiente»). Con solo cuotas (dos, con pago justo y con plata de más, y una sola) ningún paso es ese ni ilumina algo que no se ve; con tarjeta + cuota y con «Faltan de anotar» + cuotas el paso sigue y se ve |
| d2-01 | cierre v7.60 · 2 | préstamo al 0 % de ₡500,000 + dos cuotas (con lo de más y con pago justo), préstamo chico, préstamo mayor que las cuotas, préstamo + una cuota y **tarjeta** al 0 % + dos cuotas: `#planOrder` es exactamente «Primero Prestamo. Ninguna cobra intereses.» / «First Prestamo. None charge interest.» (sin «la más pequeña» / «the smallest»); el nombre va con `esc()`. Controles: tarjeta al 36 %, préstamo al 10 %, dos préstamos al 0 % sin cuotas, siguen los dos botones de orden, la frase larga de `plan_budget_min` y, en Armá tu plan, «Tu plan empieza por Prestamo» y «pasan a Ropa» |
| d2-02 | cierre v7.60 · 2 | `t('plan_cuo_zero',{name:'N'})`: «Primero N. Ninguna cobra intereses.» / «First N. None charge interest.» |
| d3-01 | cierre v7.60 · 3 | la póliza de «Ya pagué» de un préstamo (`#pIns`) trae «0»: se teclea 5000 y se ve `5`, `50`, `500`, `5,000` (no `05`, `050`, `0,500`, `05,000`); lo mismo con el cursor **al principio** («\|0» y un 5 → «5», cursor en 1) y tecleando primero el 0 en un campo vacío. Controles: «0» + `.5` / `,5` / `.05` son decimales; `100`, «10»+5 → 105, «0.5»+5 → 0.55; pegar `01234567890123456789` y `CR05015202001026284066` (insert_text) y Ctrl+V (solo Chromium) dejan los 20 dígitos (V750-5). **Agregado por la crítica:** «0» y otro 0 → «0» (nunca «00»), y un Ctrl+V de verdad de `5000` / `5` sobre «0» no quita el 0 (`05,000` / `05`, «lo pegado no cambia», lectura literal; solo Chromium) |
| d3-02 | cierre v7.60 · 3 | los otros campos de monto que traen «0»: póliza de la deuda (`#dIns`), el saldo de una deuda ya pagada (`#dBal`, **agregado**), «Cuánto pago al mes» (`#bAmt`) con lo de más en 0, lo básico (`#sEss`) y el ahorro al mes (`#sFund`) de Ajustes, «Lo de más» del paso 2 de Armá tu plan (`#wBudget`): 5000 → `5`, `50`, `500`, `5,000` |
| r3-01 | reglas de M · 3 (corregida) | Armá tu plan, tocar la deuda ya anotada (`wizFill` llena con `.value`, `defaultValue` queda vacío), saldo **$4,876.32** y pago mínimo $150.75: el 5 al final no entra (queda `4,876.32`, no `4,876,325`; la app lee 4876.32; el cursor se queda al final); un segundo 5 tampoco; en el pago mínimo igual; Borrar un decimal y escribir 1 y 2 → `4,876.31`; seleccionar todo y teclear «1,500» → `1\|1.\|1.5\|1.50\|1,500`; seleccionar todo y teclear «1500.505» → `…\|1,500,505`; borrar el punto (los decimales se van) y teclear «.505» → `4,876,505`. Control: un saldo sin céntimos (`4,876`) + «.505» → `4,876,505`; «Guardar cambios» sin tocar deja 4876.32 y 150.75. **Agregado por la crítica (1d, 1e):** cada toque mira el campo de nuevo: se sale de un campo con céntimos a medio editar, el campo pasa a no tenerlos y al volver a tocarlo «.505» son miles; y al revés (sin céntimos → con céntimos, el 5 no entra). Vale también en r3-02, r3-03 y r3-04 |
| r3-02 | ídem, en colones | saldo **₡100,000.75**, pago mínimo ₡20,000.25: lo mismo (el 5 no da `100,000,755`) |
| r3-03 | reglas de M · 3 (corregida), hoja | la hoja de la deuda ($4,876.32): el 5 al final no entra (esto ya pasa en la base: `defaultValue` tiene el punto); seleccionar todo y teclear «1,500» → `1,500` (la base deja `1.50`); «1500.505» → `1,500,505`; borrar el punto y «.505» → `4,876,505`; saldo sin céntimos + «.505» → miles |
| r3-04 | ídem, en colones | la hoja con ₡100,000.75 y ₡20,000.25 |
| r3-05 | reglas de M · 3 (**derivada** de «cuando lo tocás (focusin)») | un campo con céntimos que la persona **escribió** y vuelve a tocar: «1,500.50» y un 5 no entra (la base: `1,500,505`); con «1,500» sin céntimos, «.505» sigue siendo miles. En Armá tu plan (persona nueva) y en la hoja de una deuda nueva |
| t1-01 | T1 (extra) | lanza `v760test.py` m-02 (solo Chromium, ~1 min) contra una copia de la app **sin** `presupuesto.html`: no hay EXCEPCION ni `FileNotFoundError`, m-02 PASA y una línea de la salida que nombra el presupuesto dice «omitido» / «saltado» / «no está … presupuesto» |
| t2-01 | T2 (extra) | `v760-LEEME.md` y `v760-CRITICA.md` conservan lo que decían («P8 b solo en colones»…) y tienen una nota (en un mismo párrafo) con «8 oct», «todas las monedas» y «9f72bc7» |
| t1-02 | T1 (**agregado**, control derivado de «que lo salte») | con `presupuesto.html` presente pero **cambiado** (se le agrega una línea a una copia), `v760test.py` m-02 sigue FALLANDO con «app/presupuesto.html no cambia». Pasa con la base (control); falla si el arreglo de T1 salta la revisión siempre o la quita |
| t3-01 | tarea («Caché: sigue homecoming-v7.60») **agregado** | `app/sw.js` trae `const CACHE='homecoming-v7.60'`. Control: pasa con la base; falla si se sube el caché por costumbre (regla 3 de CLAUDE.md) |
| t3-02 | regla 5 de CLAUDE.md **agregado** | `app/index.html` no tiene «(?<» (lookbehind). Control: pasa con la base |

## Contra la base (proto/v760 @ 46d8af1)

**Versión del autor (16 casos):** `{'FALLA': 30}` en 771 s: los 16 casos fallan en Chromium y los 14 de pantalla y de escribir en WebKit (t1-01 y t2-01 leen archivos y corren una sola vez, en Chromium). **Cero PASA, cero EXCEPCION.** La crítica lo reprodujo (764 s). **Versión revisada (20 casos):** `{'FALLA': 32, 'PASA': 3}` en 890 s; los 3 PASA son los controles t1-02, t3-01 y t3-02, que deben pasar con la base; d1-06 falla en los dos motores (base: el recorrido trae «A cuál le toca primero»). Lo de abajo es de la versión del autor, y sigue siendo cierto. Todo falla por valor: los campos leen `05,000` donde se espera `5,000`, Deudas trae «Primero Ropa, la más pequeña…», Armá tu plan trae «Tu plan empieza por Ropa», `t()` devuelve `⟨plan_budget_min_cuo⟩`, el 5 en un saldo con céntimos lo vuelve `4,876,325`. Salida completa: `validacion/corrida_base.txt`.

| Caso | Primera diferencia que ve (Chromium; WebKit es igual) |
|---|---|
| d1-01 | es/390 · dos cuotas · pago ₡70,000 · no hay línea de orden: obtuve `'Primero Ropa, la más pequeña. Queda en cero en unos 3 meses.'`, esperaba `None` |
| d1-02 | es/390 · una cuota · la línea «Pagás … al mes»: obtuve `'Pagás ₡40,000 al mes: justo lo necesario. Si algún mes podés pagar más, vas a terminar antes.'`, esperaba `'Pagás ₡40,000 al mes: justo lo necesario.'` |
| d1-03 | es/390 · dos cuotas · pago ₡100,000 · paso 5: aparece «empieza por» en `'‹ Atrás TU PLAN Así arrancás Tu plan empieza por Ropa …'` |
| d1-04 | es/390 · una cuota · paso 5: aparece «empieza por» en `'… Tu plan empieza por Celular …'` |
| d1-05 | es · `plan_budget_min_cuo`: obtuve `'⟨plan_budget_min_cuo⟩'`, esperaba `'Pagás <strong>₡70,000</strong> al mes: justo lo necesario.'` |
| d2-01 | es/390 · préstamo ₡500,000 + dos cuotas: obtuve `'Primero Prestamo, la más pequeña. Ninguna cobra intereses.'`, esperaba `'Primero Prestamo. Ninguna cobra intereses.'` |
| d2-02 | es · `plan_cuo_zero`: obtuve `'Primero N, la más pequeña. Ninguna cobra intereses.'` |
| d3-01 | es/390/₡ · póliza: obtuve `'05\|050\|0,500\|05,000'`, esperaba `'5\|50\|500\|5,000'` |
| d3-02 | ídem en `dIns`, `bAmt`, `sEss`, `sFund` y `wBudget` |
| r3-01 | es/390/$ · «4,876.32» y un 5 al final: obtuve `['4,876,325']`, esperaba `['4,876.32']` |
| r3-02 | en/390/₡ · «100,000.75» y un 5 al final: obtuve `['100,000,755']`, esperaba `['100,000.75']` |
| r3-03 | es/390/$ · hoja · seleccionar todo y teclear «1,500»: obtuve `'1\|1.\|1.5\|1.50\|1.50'`, esperaba `'1\|1.\|1.5\|1.50\|1,500'` |
| r3-04 | en/390/₡ · hoja · lo mismo |
| r3-05 | es/390/$ · volver a tocar «1,500.50» y teclear un 5: obtuve `['1,500,505']`, esperaba `['1,500.50']` |
| t1-01 | m-02 da EXCEPCION con `FileNotFoundError: …/presupuesto.html` |
| t2-01 | no hay una nota con «8 oct», «todas las monedas» y «9f72bc7» |

Los controles que **no** fallan en la base (tarjeta + cuota, préstamo al 10 %, «Faltan de anotar», el 5 al final en la hoja con céntimos, «0.5», «100», pegar 20 dígitos, saldo sin céntimos en Armá tu plan…) están dentro de los mismos casos.

## Pasan con un prototipo desechable (y no con la base)

`validacion/ref_patch.py` hace lo mínimo de D1, D2, D3 y R3 sobre una copia de la base (trece cambios de texto o de una línea; las rutas de los dos scripts son absolutas, del scratchpad donde se escribieron). **No es la implementación de v7.60b y no se debe copiar**: solo prueba que ningún caso exige algo imposible o contradictorio. Con él: **28 PASA** (los 14 casos de D1/D2/D3/R3, en Chromium y en WebKit; `validacion/corrida_prototipo.txt`, 769 s), y t1-01 / t2-01 fallan porque en la copia no se arregló `v760test.py` ni los `.md`. **Versión revisada** (con `v760test.py` y `.md` de ejemplo en `critico/val/`): **35 PASA** en 891 s (los 20 casos en Chromium y los 15 de pantalla y de escribir en WebKit). Con un `v760test.py` que salta el sha256 de `presupuesto.html` («omitido: no está app/presupuesto.html») y con los `.md` con la nota, t1-01 y t2-01 PASAN.

## Cada caso detecta su mutación («Se rompe si…»)

Diecisiete mutantes del prototipo (`validacion/mutantes.py`), cada uno con los casos que tienen que verlo fallar, solo en Chromium. Salida: `validacion/mutantes.txt`.

| Mutante | Qué rompe | Lo ven fallar |
|---|---|---|
| m01 | la línea «Primero {name}…» sale también con solo cuotas | d1-01, d1-02, d1-03 |
| m02 | `plan_budget_min_cuo` sale siempre con lo de más en 0 (también con una tarjeta o un préstamo con saldo) | d1-01, d1-02, d2-01 |
| m03 | Armá tu plan deja «… Ahí los {min} que le pagabas pasan a {next}» con solo cuotas | d1-03, d1-04 |
| m04 | Armá tu plan deja «Tu plan empieza por {name}» con solo cuotas | d1-03, d1-04 |
| m05 | Deudas cuenta una tarjeta con saldo 0 como deuda que no es compra a cuotas | d1-02 |
| m06 | Armá tu plan hace lo mismo con `wizCuoOnly` | d1-04 |
| m07 | Armá tu plan decide con las deudas ya guardadas (`S.debts`) y no con las del borrador | d1-04 (persona nueva) |
| m08 | la frase nueva de D2 solo para `type:'loan'` (no para una tarjeta al 0 %) | d2-01 |
| m09 | `plan_cuo_zero` conserva «la más pequeña» | d2-01, d2-02 |
| m10 | el 0 se va también cuando lo que se teclea es «.» o «,» | d3-01 |
| m11 | el 0 se va solo si el cursor está al final | d3-01 |
| m12 | se quitan siempre los ceros de la izquierda (pegar 20 dígitos da 19) | d3-01 |
| m13 | la marca «ya tenía céntimos» no se borra al borrar el punto ni al escribir todo de nuevo | r3-01 a r3-04 |
| m14 | la regla de la base: mira `defaultValue` y no lo que el campo trae al tocarlo | r3-01 a r3-05 |
| m15 | nunca hay marca (el tercer número siempre son miles) | r3-01, r3-02 |
| m16 | el tercer número nunca son miles (antes de P8 b) | r3-01 a r3-05 |
| m18 | el tercer número no entra siempre que haya un punto, también en un número tecleado de cero | r3-01 a r3-05 |

**Mutantes de la crítica** (`/…/build760b/critico/mutantes_mios.py`, sobre el mismo prototipo; tabla completa en `CRITICA.md` §4). Los cuatro que la prueba original **no** atrapaba y ahora sí: dejar `#planOrder` en el DOM con `display:none` (d1-06), quitar el 0 también al pegar (d3-01, Ctrl+V), quitar el 0 solo con dígitos 1–9 (d3-01, «00»), mirar los céntimos del campo una sola vez (r3-01…r3-04, pasos 1d y 1e). Además, un arreglo de T1 que quita la revisión del sha256 ya no pasa (t1-02), y uno que dice «se salta)» ya no falla sin motivo (t1-01).

Primera pasada: m10 y m13 salieron «NO ATRAPADO» por errores del mutante, no de la prueba (m10: la lista esperada incluía d3-02, que no tiene el control del punto; m13: era un mutante equivalente, no quitaba la línea que borra la marca). Se rehicieron y se agregó m18 (ver el encabezado de `validacion/mutantes.txt`). **Un caso que pasaría con cualquier implementación no hay**; sí hay comprobaciones sueltas que ningún mutante toca (las de formato de las hojas de ¿Y si…?, `wz_all`, la lista de cuotas).


## Lo que el spec no dice y estas pruebas suponen (confirmar o discutir ANTES de construir)

1. **D1, `#planOrder` en Deudas:** con dos o más compras a cuotas se prueba que **no se ve** (`ORDER_JS` solo mira lo visible: el elemento puede no estar en el DOM, o estar escondido; si sigue en el DOM, d1-06 mira que el recorrido de Deudas no tenga un paso apuntando a él). Con **una sola** cuota, la línea de hoy es `plan_one` («Celular queda en cero en unos 9 meses.»), que no empieza con «Primero»: el spec no dice si se queda o se esconde, y **no se prueba** (solo que no diga «Primero»; d1-02 imprime qué dice, «PARA EL CIERRE»).
2. **D1, Armá tu plan:** se prueba que ninguna pantalla visible dice «Tu plan empieza por {name}» (`.wz-starts`) ni «pasan a {next}» / «moves to». **Qué queda en su lugar (cambiado por la crítica, H12):** la primera mitad de `wz5_first` («Tele queda en cero en 2 meses (noviembre de 2026).», o `wz5_one` con una cuota) **se queda**; lo que se esconde es la otra («Ahí los ₡50,000 que le pagabas pasan a Ropa.»). Es una lectura derivada: el «…» del ejemplo del spec (l.1225: «… Ahí los {min} que le pagabas pasan a {next}») deja la primera mitad fuera de lo escondido; `cuotastest.py` l.243 ya exige «Zapatos queda en cero en 3 meses (diciembre de 2026).» con solo compras a cuotas (falla contra un prototipo que esconde todo `wz5_first`); y la regla 2 de CLAUDE.md es no borrar lo que funciona. Si el constructor decide esconder `wz5_first` entera, tiene que actualizar `cuotastest.py` y decirlo, y esta comprobación se discute (el original del autor aceptaba las dos). Se quedan «Terminás todo en (unos) N meses» y «Empezar mi plan». La fila «Lo de más · Cambiar» del paso 5 no se exige (si está, se prueba que tocarla y teclear no devuelve las frases escondidas).
3. **D1, pasos 2 y 4:** con solo cuotas no se llega a ellos (`wizCuoOnly` salta el 2 y no hay elección de camino): se prueba que las pantallas que se ven son 0, 1, 3 y 5 y no se fuerzan.
4. **D1, «Cambiar mi pago» y ¿Y si…?:** se prueba que no nombran una deuda «primero» ni dicen que el pago pasa a otra. **No se prueba (no falla)** «Esa plata va a Ropa» (¿Y si… me entra más?), pero d1-01 la imprime como «PARA EL CIERRE» junto con las demás frases que nombran una cuota; tampoco la pregunta «¿Cuánto más podés pagar cada mes, además?» de Cambiar mi pago con solo cuotas: el spec no las nombra; el constructor decide y las lista en su cierre.
5. **D1, «terminar antes»:** se exige que con solo cuotas y lo de más en 0 la línea no diga «Si algún mes podés pagar más, vas a terminar antes.» (`plan_budget_min_cuo` es solo la primera mitad).
6. **D2:** vale también para una **tarjeta** al 0 % (el spec: «la condición de cuoZero», que no mira el tipo). La frase se compara exacta, con punto, para el préstamo mayor y menor que las cuotas.
7. **D3, el cursor al principio:** con el campo «0» y el cursor antes del 0, un 5 deja «5». El spec dice «si el campo dice exactamente “0” y se teclea un número, el 0 se va», sin mirar el cursor. Si el constructor lo quiere solo al final, se quita esa comprobación.
8. **D3, pegar y «00»:** se prueba que pegar 20 dígitos (empiecen en 0 o salgan de un IBAN) en un campo vacío deja 20 dígitos. **Agregado por la crítica, derivado de «lo pegado no cambia»:** un Ctrl+V de verdad (inputType `insertFromPaste`, solo Chromium) de `5000` o `5` sobre «0» **no** quita el 0 (`05,000`, `05`), y «0» + teclear 0 queda «0», no «00». `insert_text` de un solo dígito sobre «0» (un dictado) **no** se prueba: el spec no distingue. No se prueba el campo oculto de póliza de una deuda nueva.
9. **D3, qué campos traen «0»:** los de d3-02 se midieron en la base (`pIns`, `dIns`, `dBal` de una deuda ya pagada, `bAmt`, `sEss`, `sFund`, `wBudget`; el placeholder de `wMore5` es «0» pero el campo viene vacío). Si en v7.60b otro campo trae «0», la regla ya lo cubre (vive en `amtEdit`).
10. **R3, qué cuenta como «tiene céntimos»:** se exige que sea lo que el campo **trae al tocarlo**, no su `defaultValue`. De ahí r3-03 («seleccionar todo y teclear 1,500» en la hoja) y r3-05, que es la consecuencia más lejana: un campo con céntimos escritos a mano, salir y volver a tocar también bloquea el tercer número. Si el constructor lo limita a datos guardados (hoja y `wizFill`), r3-05 se quita y se discute.
11. **R3, «el tercero no entra»:** se prueba solo el caso del spec, un dígito **al final** de un campo con dos decimales (queda igual y el cursor al final), y «Borrar un decimal y escribir dos»: con un solo decimal sí entra el segundo. No se prueba teclear un dígito **en medio** de los decimales (qué número se pierde).
12. **R3, borrar el punto o escribir todo de nuevo:** «seleccionar todo» es el primer toque que reemplaza el contenido; no es Borrar y después escribir (eso ya vaciaba el campo). «Borrar el punto» es Borrar con el cursor después del punto (regla 6 de M).
13. **R3, ₡ y $:** las pruebas fijan colones y dólares; € / £ / MX$ no tienen prueba (como en v760test).
14. **t1-01 y t1-02:** la salida del hijo debe tener una línea que nombre el presupuesto y diga omit-/salt-/skip/no existe/no hay/no está (la línea de resultado de m-02 no cuenta); si el constructor decide saltarlo sin decirlo, el spec («que lo salte y lo diga») no se cumple y la prueba falla a propósito. Tarda ~1 minuto cada una: m-02 recorre 28 campos. t1-02 (control): con el archivo presente pero cambiado, m-02 tiene que seguir fallando con «app/presupuesto.html no cambia»; saltar la revisión siempre la deja sin dientes.
15. **t2-01:** la nota tiene que estar en **un mismo párrafo** (sin línea en blanco entre medio) con «8 oct» (o «8 de octubre»), «todas las monedas» y «9f72bc7»; y las frases originales siguen ahí.

## No comprobado (y no se puede aquí)

iPhone real, Safari instalado, Android, el visor de claude.ai. Las pruebas corren en Chromium y WebKit de Playwright (sin teclado del teléfono): el cursor al reescribir el campo y qué tecla de coma o punto sale con `inputmode=decimal` según la región siguen sin comprobarse. Los casos de escribir usan `keyboard.type` (una tecla por vez, `insertText`) y `insert_text` / Ctrl+V para pegar; un teclado que compone los dígitos tiene sus propias pruebas en `v760fix.py` (`ime-*`).

## Pruebas que ya existen y esta tanda deja desactualizadas (ponerlas al día en el mismo commit)

Se buscó en `base/pruebas/` (grep de «Ninguna cobra intereses», «justo lo necesario», «Tu plan empieza por», «pasan a», `planOrder`):

- **D2** cambia a propósito la frase que esperan `v727test.py` (`cuo_one_loan_at_0`, l. 235-236: «Primero Mamá, la más pequeña. Ninguna cobra intereses.») y `v760test.py` c-01 (`C_FRASE` y sus controles de ES/EN). El constructor las actualiza a «Primero {name}. Ninguna cobra intereses.» y lo dice.
- **T1 / T2:** `v760test.py` m-02 (l. 410-411), `v760-LEEME.md` y `v760-CRITICA.md` (casos t1-01 y t2-01).
- **D1:** las que ya tocan «solo compras a cuotas» (`v759test.py` e8-03, `v760test.py` a-01 a a-03b, `cuotastest.py`, `cazatest.py`, `listatest.py`) no leen «Primero …», «Tu plan empieza por …» ni la frase de lo de más en 0, así que no deberían moverse; no se corrieron con el cambio (no existe todavía): correr toda la suite después de construir.
- **D3:** se buscó `'05`, `05000` y `'0,500'` en `base/pruebas/*.py` y `v751/*.py`: ninguna prueba espera un cero a la izquierda tecleado. No se buscaron las que teclean encima de un «0» sin nombrar el resultado; si alguna aparece al correr la suite, se discute.
