# Pruebas de v7.56 (spec 6l S, sin texto nuevo) · `listatest.py` y `lista6l/l01…l29`

Escritas desde el spec (`docs/HOMECOMING-v7-SPEC.md`, 6l S, tabla «Cómo se construye», fila v7.56), las imágenes A1, A2, A4, A5, A11, D2, D7 y D9 y el material de `docs/investigacion/2026-10-03/lista-6l/`. No leí ni escribí el arreglo: del código de 475c08b solo saqué los ganchos del DOM para tocar y leer (ids, `data-action`) y los textos del diccionario que ya existen.

**Segunda vuelta, con la crítica (`CRITICA.md`).** Un crítico que no escribió ni las pruebas ni el arreglo encontró que en cuatro grupos (11, 5, D7 y D2) una implementación equivocada pasaba todas las pruebas de su grupo, y propuso 8 casos (c01–c08). Entraron todos: seis como casos nuevos (l24–l29) y dos dentro de casos que ya estaban (c07 en l21, c06 en l23). Además: l21, l22 y l29 miden el tiempo con el reloj de la página y se repiten si la máquina no deja medir; l22 ya no tiene la clave que hacía fallar el control en una máquina lenta; l03 prueba el campo del día del paso 1 de Armá tu plan; l05 y l27 no dependen de las palabras que cambia D3. Lo que no apliqué, con el motivo, va al final.

## Qué hay

| Archivo | Va en el repo como |
|---|---|
| `listatest.py` | `pruebas/listatest.py` (corredor; busca los casos en `lista6l/` junto a él) |
| `lista6l/_comun.py` | `pruebas/lista6l/_comun.py` (servidor, navegador, ayudas, vigía de «Más abajo»; no es un caso) |
| `lista6l/l01.py … l29.py` | `pruebas/lista6l/` (un caso por archivo) |
| `contra-475c08b.txt` | no va: es la salida contra 475c08b |
| `CRITICA.md` | no va (o va a `docs/investigacion/2026-10-03/lista-6l/`): la crítica que llevó a l24–l29 |

Uso: `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python listatest.py [carpeta-de-la-app]` (o `APP=carpeta`; sin nada, `../app`). `SOLO=l04` corre uno; `SOLO=l04,l05` varios; `SOLO=l2` corre l20–l29. Un caso solo: `python lista6l/l04.py`. `REPETIR=1` vuelve a correr una vez cada caso que falla y dice si falló igual (`estable`) o no (`INESTABLE`).

Estilo de `qtest.py` / `iniciotest.py`: un JSON por caso, las claves `ok_*` tienen que ser verdaderas, `info_*` solo se imprimen, `errores*` (consola y página) tienen que estar vacíos, y `assert` al final. Cada caso levanta su propio servidor en un puerto al azar entre 20000 y 60000, con service workers bloqueados. Reloj fijo (`pg.clock.install`) en todos los casos: 2 nov 2026 y 2 feb 2027 (día 31), 21 y 26 oct 2026 (arreglo 5) y 2 o 6 oct 2026 en los demás. El corredor dice si cada caso falló por valor, por excepción, por la consola o quedó **inconcluso** (solo l21, l22 y l29: el tiempo de «Más abajo» no se pudo medir ni en 3 intentos; no pasa, pero no es un valor).

Preparar: la bienvenida, Deudas, «+ Agregar una deuda», Armá tu plan, «Cambiar mi pago», Ajustes y las hojas se tocan con clics. Cuando el estado no se arma con un par de clics (todo pagado este mes, solo compras a cuotas, días 31), va escrito a mano en el caso y se pone en localStorage desde una página del mismo origen que no es la app. `S.tips`/`save(true)` se usan solo para que los consejos del recorrido no tapen. Leer: la pantalla (`innerText` del DOM). `S` no se usa para ningún `ok_*`.

**«Más abajo» con el reloj de la página (l21, l22, l29).** Un vigía dentro de la página (`VIGIA_JS` en `_comun.py`) mira la píldora cada 50 ms y anota la hora de la página (`Date.now()`, el mismo reloj de sus temporizadores, que corre solo después de `clock.install`), si se ve y si se toca (`elementFromPoint` donde se vio por última vez). Las cuentas («a los 5 s sigue», «desde los 7,6 s no está») se hacen sobre esas horas, así que lo que tarde Python no las corre. Si a la página le faltan muestras en una ventana (huecos de más de 400 ms) o los pasos no alcanzan a hacerse a tiempo, ese intento no cuenta y se repite; a los 3 sale `inconcluso`.

RESULTADOS

## Cada caso

TABLA

## Lo que el constructor tiene que saber

CONSTRUCTOR

## Pruebas existentes que pueden cambiar con v7.56 (no las corrí contra un arreglo)
- `achtest.py` l. 91 espera «Tu primer sticker llega con tu primer pago.» con 0 ganados (arreglo 4).
- `primerusotest.py`, el bloque «Más abajo» (l. 223–263), si mira la píldora después de 6,5 s en la misma pantalla (D2).
- `v727test.py` l. 173–264 y `wiztest.py` l. 47 (una «No la sé»), si alguna de esas deudas queda arriba con empate o con la tasa supuesta (11).
- `cuotastest.py` l. 150 (`cmp_equal_cuo`): con l25, la variante con compras a cuotas también cambia cuando lo de arriba no es claro (11).
- No encontré pruebas que busquen «Nada más que hacer» (5) ni «toca pagar el 31» (2).

## Dudas del spec

Las marqué en las pruebas como lectura mía. Las cuatro primeras (D-1 a D-4) son de la crítica y hay que decidirlas **antes de construir**, no después.

- **D-1 · 11 con órdenes distintos y la tasa de arriba supuesta (sin probar).** Dos deudas: Tarjeta 230,000 al 18 % dado y Otra 1,400,000 en «No la sé». Con «La más cara primero», 475c08b dice «Primero Otra, la más cara (36.48% al año): la que cobra más intereses por cada colón que debés.» La regla general de 11 dice que eso no se dice; el spec solo da reemplazo cuando los órdenes coinciden, y `plan_snow` mentiría («Otra» no es la más pequeña). Sin texto nuevo, v7.56 no puede cumplir la regla ahí. plan-final (11a) dice que con órdenes distintos `plan_aval` queda como hoy «y se anota en el spec», pero 6l S no lo anota. Hay que escribir en 6l S que ese caso espera (como T7) o darle texto. No lo probé: cualquier prueba elegiría por Wilmer.
- **D-2 · ¿«Con 3 o más deudas» (T7) cuenta las compras a cuotas?** Si las cuenta, el paso 4 de l25 (dos con intereses y una compra) espera T7. Por eso en l25 el paso 4 va solo como `info_`.
- **D-3 · D9 con un préstamo al 0 % (l16 c).** «Sin deudas con intereses» lo incluye por las palabras, y plan-final usa la misma regla (`apr>0`). Wilmer solo vio el caso de las compras a cuotas. Confirmar con él. Si dice que «con intereses» quiere decir «que no es compra a cuotas», l16 (c) pide de más y se quita.
- **D-4 · D2: ¿salir de una pantalla y volver trae la píldora otra vez?** El spec no lo dice. plan-final usa `cueKey` por pestaña (no volvería), pero eso es del plan. No lo probé.
- **2:** leo «en toda la app» también para el día de pago de la persona (31 → «hasta el 30»), menos la fila de Ajustes. Con 475c08b eso ya pasa; lo único que dice 31 es el día de las deudas.
- **5:** «la tarjeta dice solo «Todo lo de este mes está pagado»». Exijo eso en el texto. La puerta «Ver los 3 pagos del mes» queda libre (`info_*`), como dice plan-final. «Vence» lo leo como «tiene algo que pagar»: una deuda en ₡0 o una compra a cuotas terminada no vence (l27).
- **11:** «la línea de la más pequeña en Tu plan» la leo como la misma línea que dice Tu plan con «La más pequeña primero» (l24 y l25 lo comparan así; l06 y l08 miran que empiece con «Primero {nombre}, la más pequeña»). «Esa tasa» es la tasa máxima, la de arriba: una tasa supuesta más abajo no cambia nada (l26).
- **1:** que la fila de «Faltan de anotar» en el paso 5 no diga «cuota» es lectura mía del título del arreglo («La deuda de la bienvenida no dice «cuota» ni «mínimo»»). Va en l14, condicionada a que la fila exista. Leo que «₡20,000 + ₡5,000» lleva « · toca pagar el 15» después, como hoy. Solo exijo que empiece con los montos, que tenga el día y que no tenga la palabra.
- **D7:** «la siguiente» la probé dentro de la misma sesión, en Armá tu plan y en Deudas por separado, y solo para deudas nuevas: corregir una que ya existe trae su propio tipo (l28). Si se recuerda después de recargar o de una pantalla a la otra, el spec no lo dice. No lo probé.
- **D2:** no dice si los 6,5 s cuentan desde la primera vez que sale o desde cada vez que vuelve después de subir. l21 no baja la página antes de medir, así que sirve con las dos lecturas. «Esa pantalla» la leo como «cada pantalla tiene su reloj»: el de Deudas no acorta la píldora de Progreso (l29). Los avisos de error solo los probé en la pregunta 3 de la bienvenida a 320. Es donde hoy tapa. En Armá tu plan, el error sube la página y la píldora no sale.

## Riesgos que conozco
- Las pruebas dependen de ganchos del DOM de hoy (lista en «Lo que el constructor tiene que saber»). Si v7.56 cambia un id, el caso falla por excepción, no por valor; el corredor lo dice aparte.
- **Tiempo:** l21, l22 y l29 miden con el reloj de la página y se repiten hasta 3 veces; una máquina muy cargada da `inconcluso`, no un valor. Si el arreglo hiciera que la píldora se fuera con una animación CSS de más de 1 s después de los 6,5 s, l21 la vería todavía a los 7,6 s (margen de 1,1 s).
- **Esperas fijas** de 150–900 ms después de cada clic, como el resto de la suite. Con la máquina atrasada, un rojo puede verse como «valor». Antes de leer un rojo como un error de la app, correr con `REPETIR=1`.
- La navegación espera hasta 45 s porque la app pesa ~5 MB.
- **Tandas siguientes:** `terminar_wiz` toca el primer `wiz-choose`; con D5 (v7.58, dos botones) el plan guardado puede cambiar. l06, l09, l24 y l25 tocan después el chip de Tu plan y no dependen de eso; l07 y l08 miran Deudas. Hay que revisarlo en v7.58. El arreglo 8 (v7.59) cambia `rank` con compras a cuotas: l25 hay que releerla entonces.
- 6l R (Tu plata «Tu mes») se construye en paralelo. l01 y l02 leen Tu plata sin buscar nada fijo, y l21 acepta Progreso o Tu plata. Ninguna depende de cómo quede Tu plata.
- Nada comprobado en iPhone (D2 sobre todo: en Safari los tiempos y la opacidad pueden comportarse distinto).

COMO

## Lo que no apliqué de la crítica, o apliqué distinto (con el motivo)

RECHAZOS
