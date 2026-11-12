# INFORME · v7.60, segunda tanda (D1, D2, D3, R3, T1, T2)

Rama `proto/v760`, base 46d8af1, todo subido (HEAD b4fff4e). Caché sigue `homecoming-v7.60` (`app/sw.js` no cambió). Retomé el trabajo cortado a mitad de D1: revisé el diff sin commit contra el spec, lo completé y lo probé.

## Commits (en orden)

| Hash | Qué |
|---|---|
| d252bc6 | (ya estaba) `pruebas/v760b.py` y su línea en CLAUDE.md. Contra la base 46d8af1: `{'FALLA': 32, 'PASA': 3}` en 885 s, cero EXCEPCION; los 3 PASA son los controles t1-02, t3-01, t3-02 (`out/v760b_base_FINAL.txt`) |
| d43672b | **D1** solo compras a cuotas |
| e06da15 | **D2** préstamo al 0 % con cuotas: «Primero {name}. Ninguna cobra intereses.» |
| aeeca12 | **D3** cero a la izquierda |
| ab78764 | **R3** céntimos de un dato (regla 3 de M) |
| 2038ffa | **T1** `v760test.py` m-02 salta el sha256 de `presupuesto.html` si no existe, y lo dice |
| 5c3b6a3 | **T2** nota fechada (8 oct, 9f72bc7) en `v760-LEEME.md` y `v760-CRITICA.md`, sin borrar lo anterior |
| b4fff4e | **D3 (arreglo)** error mío en D3, hallado por `campostest.py` a2 al correr la suite (ver abajo); agrega `pruebas/v760c.py` y su línea en CLAUDE.md |

Un commit por punto, mensaje en español con `git commit -F`, terminados con las dos líneas exactas. Push después de cada uno.

## D1: qué escondí (pantalla, clave, ejemplo)

Condición: toda deuda con saldo es compra a cuotas (la de `cuoSolo` y `wizCuoOnly`). Con una tarjeta o un préstamo con saldo todo queda como hoy (controles en d1-01, d1-02, d2-01).

| Pantalla | Qué se esconde | Clave | Ejemplo (Ropa ₡60,000/₡20,000 + Tele ₡100,000/₡50,000) |
|---|---|---|---|
| Deudas > Tu plan | la línea `#planOrder` entera (con 2 o más cuotas) | `plan_snow` / `plan_snow_last` / `plan_first_only` | «Primero Ropa, la más pequeña. Queda en cero en unos 3 meses.» / «First Ropa, the smallest. It reaches zero in about 3 months.» |
| Deudas > recorrido | el paso 2 «A cuál le toca primero» (no se tocó el recorrido: sin `#planOrder` el paso se cae solo; el recorrido queda de 1 paso, «1 de 1») | `ct_debts2_t`/`_b` | «A cuál le toca primero · Todas reciben sus pagos. Cuando una se termina, va a la siguiente.» |
| Armá tu plan, paso 5 | el encabezado `.wz-starts` | `wz4_mine_h` | «Tu plan empieza por Ropa» / «Your plan starts with Ropa» |
| Armá tu plan, paso 5 | la segunda mitad de `wz5_first` | `wz5_first` | «Ahí los ₡50,000 que le pagabas pasan a Ropa.» |
| Armá tu plan, paso 5 | la primera mitad (`wz5_one`) solo si hay empate | `wz5_one` | con Lentes y Tele que quedan en cero el mismo mes no sale «Tele queda en cero en 1 mes» |
| ¿Y si… > Me entra más (el resultado corto) | «Esa plata va a {name}.» | `wi_extra_none`, `wi_extra_r` (queda `wi_extra_gain` / `wi_extra_gain_same`, claves que ya existían) | «Esa plata va a Ropa. Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.» pasa a «Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.» |

Línea de pago con lo de más en 0: clave nueva `plan_budget_min_cuo` en ES y EN, «Pagás <strong>{budget}</strong> al mes: justo lo necesario.» / «You pay <strong>{budget}</strong> a month: just what is needed.» (la primera mitad de `plan_budget_min`, sin «Si algún mes podés pagar más, vas a terminar antes»). Con lo de más mayor que 0 no cambia («…₡30,000 más que tus pagos.»).

**H12 (decisión mía, como pidió la tarea):** en el paso 5, «{name} queda en cero en {m}.» se queda solo si `{name}` es de verdad la que queda en cero primero según el motor: su `R.payoff` es estrictamente menor que el de todas las demás con saldo. Con un empate se esconde la línea entera. «Ahí los {min} que le pagabas pasan a {next}» se esconde siempre con solo cuotas. Sin texto nuevo. Con una sola cuota, `wz5_one` como siempre.

### Lo que leí y NO escondí (a Wilmer le toca decidir)

Abrí Deudas, Tu plan, Armá tu plan (pasos 0, 1, 3 y 5; el 2 y el 4 se saltan con solo cuotas), Cambiar mi pago y las cuatro pestañas de ¿Y si…?, en ES y EN, con dos cuotas (pago justo y con plata de más) y con una (`build/leer/leer.py`, `leer2.py`). Quedan:

1. **Una sola cuota en Deudas:** «Celular queda en cero en unos 9 meses.» (`plan_one`). No dice «primero» ni que el pago pasa a otra. Con una sola deuda el recorrido usa el paso «Probá sin miedo», no «A cuál le toca primero».
2. **¿Y si… me entra más? cuando alcanza para dejar cuotas en cero:** «Si te cae esa plata, anotala en Hoy, … una vez por deuda: ₡40,000 a Ropa y ₡50,000 a Tele.» Dice cuánto a cada cuota para dejarla en cero, no un orden.
3. **Cambiar mi pago:** «¿Cuánto más podés pagar cada mes, además?» con solo cuotas. El cierre de v7.59 (A) la quitó de Armá tu plan, no de esta hoja. Con solo cuotas, lo de más no va a ninguna.
4. **El recorrido de Deudas con 2 o más cuotas queda en un solo paso, «Tu plan»** (lo medí con `startTour('debts')`: con una cuota son «Tu plan» y «Probá sin miedo»; con tarjeta + cuota, «Tu plan» y «A cuál le toca primero», como hoy). Se podría poner en su lugar «Probá sin miedo», como con una deuda: no lo hice (es comportamiento nuevo).
5. Hoy, Tu plata y Progreso: leí Hoy y Tu plata en inglés con dos cuotas; no tienen frases de orden. Fuera de lo que nombra el spec.
6. **«Esa plata va a Ropa» fue una lectura mía** de «toda frase que nombre una deuda “primero”»: la plata de ¿Y si…? va a la primera del orden, y el motor (P2 b) no le manda nada a ninguna cuota, así que la frase se contradecía con «El mes en que terminás todo no cambia». Si Wilmer la quiere de vuelta, es una línea (`else out=wizCuoOnly(S.debts)?gain:…`).

## Reglas que salieron al construir (para el spec, esperan visto bueno)

1. **D1, regla de construcción:** una frase se esconde si nombra una deuda «primero» o dice que el pago de una cuota pasa a otra; las que solo dicen cuánto o cuándo se quedan, y se listan arriba.
2. **D1, empate:** «{name} queda en cero en {m}» exige que `{name}` sea la única con el mes más bajo; con empate se esconde (el test viejo `cuotastest` b6 lo esperaba, se cambió).
3. **D1, ¿Y si…? con solo cuotas** usa `wizCuoOnly(S.debts)`, la misma condición que Deudas y Armá tu plan.
4. **D3 solo vale sin selección.** `amtEdit` compara el texto de antes con el de ahora por prefijo y sufijo. Con el «0» seleccionado y un texto que entra de golpe y termina en 0 («100000», un teclado que compone «5000», el autocompletar), el último 0 «coincide» con el 0 de antes y D3 quitaba un 0 de más (₡100,000 → ₡10,000). Por eso `beforeinput` guarda `_bs` (¿había selección?), la composición lo guarda al empezar (`_cs`) y `amtEdit` recibe `sel`. Con selección, el texto nuevo reemplaza al 0. «00» de un golpe sobre el 0 seleccionado queda «00» (no se quitan ceros de la izquierda salvo el caso de D3); tecleado número por número da «0». No lo decidió Wilmer y no se prueba.
5. **R3:** `focusin` mira si el texto del campo ya tiene punto (`_cts`); mientras lo tenga y el texto de antes aún traiga el punto, un tercer número después del punto no entra. Si el texto nuevo ya no tiene punto, `_cts` se apaga y vuelve P8 b. Cada toque vuelve a mirar. Ya no se usa `defaultValue`.
6. **T1:** la prueba imprime «(m-02: no hay app/presupuesto.html en esta app, se omite la revisión de su sha256)» y sigue; con el archivo presente y cambiado sigue fallando (t1-02).

## Pruebas viejas que choqué y cambié (en el mismo commit)

- **D1:** `cuotastest.py` b6 (3 casos con empate: `cuotas_cero`, `tarjeta_cero`, `control_con_saldo`) esperaba «Tele queda en cero en 1 mes» aunque Lentes también quedaba en cero ese mes. Ahora espera solo «Terminás todo en…» y comprueba que no salga «queda en cero». La línea ~243 (Zapatos, strictly first) no cambió y pasa.
- **D2:** `v760test.py` c-01 (`C_FRASE` y título) y `v727test.py` `cuo_one_loan_at_0` («Primero Mamá. Ninguna cobra intereses.»).
- **T1:** `v760test.py` m-02.

## Qué corrí y qué leí (HEAD b4fff4e, instantánea de `app/` y `pruebas/`, un navegador a la vez, resultados en `build/out/final2_*.txt`)

| Prueba | Resultado |
|---|---|
| `v760b.py` (Chromium y WebKit) | **35 PASA**, 880 s (contra la base: 32 FALLA, 3 PASA) |
| `v760test.py` (Chromium y WebKit) | **39 PASA** (20 + 19), 1259 s |
| `v760fix.py` | 12 corridas, 0 con problema |
| `v760c.py` (nueva) | 7 corridas PASA. **Antes del arreglo de D3: 5 FALLA por valor** (`'10,000'`, `'500'`, `'5'`, `'1'`), los controles sel-03 pasaban |
| `invariantes.py` | las 8 invariantes true, paridad de idioma 881/881 (era 880: la clave nueva) |
| `journey.py`, `onbtest.py`, `wiztest.py` | sin errores de consola; salida idéntica a la base salvo tiempos |
| `campostest.py` | rc 0, `errores_consola: []`. **Falló a2 con D3 sin el arreglo** (pagado 610000, esperaba 520000) |
| `v759test.py` | 92 PASA |
| `tuitest.py` | 18 de 18 |
| `cuotastest.py` | rc 0; solo difieren de la base las 4 salidas de D1 que esperaba |
| `cazatest.py`, `etiquetadtest.py`, `botonestest.py`, `margenestest.py` | rc 0; salida idéntica a la base |
| `mathcheck.py` | `mismatches: 0` (240 + 400 escenarios), idéntico a la base |
| Además | `v727test` (sin claves en false), `v729test`, `v725test`, `v734test`, `listatest` (32 de 32), `tourtest` (`malos: []`), `hoytest`, `nametest`, `v710`, `achtest`, `stktest` (en el worktree, usa `herramientas/`), `v751test` (38 de 38), `seguridadtest`, `syncfix`, `synctest`: todos rc 0 |
| `v758test.py` | **38 PASA, 1 FALLA: `p20_W3_W7_spec`**, falla igual con la base (46d8af1): lee el spec del checkout principal y su línea «D9 · el préstamo al 0 %» (l.1101) todavía dice «Reemplazar «un préstamo al 0 % cuenta como hoy»». No es de este trabajo; lo decide Wilmer o quien actualice el spec |

Comparé la salida de 22 pruebas contra la misma prueba corrida con la base: idéntica salvo tiempos, códigos al azar, el conteo de frases (880 a 881) y lo de D1 arriba descrito.

## Lo que no pude comprobar

- **iPhone real, Safari instalado, Android, un teclado real** (cursor al reescribir, qué tecla da la coma o el punto, dictado). La composición se simula con CDP (`Input.imeSetComposition`), solo Chromium. El comportamiento con `beforeinput` y la selección en un teclado real es una suposición.
- **La rama `beta-prueba` real:** T1 se probó con una copia de `app/` sin `presupuesto.html`, no con esa rama.
- **No pasó por el agente `revisor-entrega`** (regla 12): desde aquí no tengo cómo lanzarlo. La revisión independiente que sí hubo: las pruebas `v760b.py` (la crítica independiente las reescribió contra 17 mutantes del autor y 11 implementaciones equivocadas), y `campostest.py` a2, que atrapó mi error en D3. Esas pruebas no ven mi implementación de R3 más allá de r3-01 a r3-05. **`v760c.py` la escribí yo**; la vio fallar primero `campostest`, que no.
- **Errores que se me escaparon y para el registro de `docs/ESTADO.md`:** D3 se escribió y probó con la selección en el borde (cursor al final o al principio) y con teclear número por número; no con «seleccionar el 0 y entrar un texto de golpe», que es lo que hace `fill()` de Playwright, el autocompletar y los teclados que componen. Regla que lo evita: **una regla que lee el texto de antes y el de ahora debe probarse con selección, no solo con el cursor**; y correr la suite completa antes del commit, no después.
- Pegar «1500.505» no cambió: sigue cortando a 2 decimales (lo pegado se lee como `num()`, regla 5 de M); teclearlo número por número da 1,500,505 (regla 4 de M).
- No hay prueba de D3 con € / £ / MX$ (el código no distingue moneda).
- `docs/ESTADO.md` y el spec no se tocaron (no estaban en el alcance).
