# Hallazgos del adversario · v7.60, segunda tanda (punta b4fff4e contra base 46d8af1)

Carpeta de trabajo: `.../cierre760/adv/` (copias en `nueva/` y `vieja/`; guiones en `g/`). No se tocó nada en el repo ni en el worktree.
Navegadores: Chromium 1194 y WebKit de Playwright, un navegador a la vez, reloj fijo 3 oct 2026 10:00 (salvo donde se dice).
Cada hallazgo dice si pasa también en la base. Ninguno **bloquea**.

## Resumen

| # | Gravedad | Qué | En la base |
|---|---|---|---|
| H1 | importante | Con solo compras a cuotas, «Anotar un pago extra» (Hoy) sigue diciendo «Tu plan sugiere Ropa: con esa terminás antes.» | igual |
| H2 | importante | Con solo compras a cuotas, ¿Y si…? «Me entra más» sigue diciendo «Con ₡40,000, Ropa queda pagada. Los otros ₡25,000 van a Tele.» (con 3 cuotas sale al abrir la hoja) | igual |
| H3 | menor | El recorrido de Hoy (paso 4) promete «a cuál le toca primero» en Deudas; con solo cuotas Deudas ya no lo dice | igual |
| H4 | menor | Tu plata, aguinaldo: «…₡60,000 a Ropa…» manda plata a una cuota | igual |
| H5 | menor | Consejos del día tip04 y tip42 («la deuda que va primero», «pasá lo que pagabas a la siguiente») salen con solo cuotas | igual |
| H6 | importante (decide Wilmer; D1 pide no tocarlo) | Armá tu plan paso 5 con una deuda que sí recibe lo de más: «pasan a Ropa» y «Tu plan empieza por Ropa» cuando Ropa es una cuota | igual |
| H7 | menor | D2 solo cubre `cuoZero`: con «No la sé» o con dos préstamos al 0 % + cuotas, Tu plan sigue diciendo «Primero X, la más pequeña» aunque las cuotas sean menores | igual |
| H8 | menor | R3: teclear dentro de los céntimos mete el dígito y corta el último céntimo («4,876.32» → «4,876.53») en vez de «no entra» | wiz: peor (4,876,532); hoja: igual |
| H9 | menor | R3: seleccionar todo y teclear «.505» sobre un campo con céntimos de Armá tu plan deja «0.50» (el spec dice que al escribir todo de nuevo vuelve P8 b) | wiz: daba «0,505»; hoja: igual |
| H10 | menor (impacto alto, probabilidad muy baja) | Un dato con exactamente 3 decimales (importado) se lee ×1000 sin tocarlo: «Ya pagué» y Armá tu plan | igual |

Lo que no es hallazgo (D2, D3, el resto de R3, la matemática) está al final.

---

## H1 · importante · «Anotar un pago extra» sugiere una deuda con solo cuotas (D1 incompleto)

- **Pasos:** ES, ₡. Ropa ₡60,000 cuota ₡20,000 (día 5) + Tele ₡100,000 cuota ₡50,000 (día 20), pago ₡70,000 (o ₡100,000). Hoy → «Anotar un pago extra» (hoja `shExtra`).
- **Esperado (regla de construcción de D1):** ninguna frase que nombre una deuda como la que va primero o la sugerida.
- **Obtenido:** ES «Tu plan sugiere Ropa: con esa terminás antes.» · EN «Your plan suggests Ropa: with that one you finish sooner.» (clave `extra_tip`, `shExtra` línea ~2188; la lista del select también deja marcada a Ropa). Pasa con 1, 2 y 3 cuotas. Contradice a ¿Y si…? de la misma app: «El mes en que terminás todo no cambia».
- **Base:** pasa igual (el texto es el mismo; D1 no lo vio porque el informe del constructor leyó Hoy y Tu plata pero no esta hoja).
- **Guion:** `g/h_d1.py` (línea «H1») → `g/out_h_d1.txt`; también `g/sweep.py` + `g/anal.py` (clave `shExtra`, todos los escenarios solo cuotas).

## H2 · importante · ¿Y si…? dice que lo que sobra «va a» otra cuota (D1 incompleto)

- **Pasos:** ¿Y si…? → «Me entra más». Con Ropa + Tele (pago ₡70,000) y ₡45,000, ₡65,000 u ₡80,000. Con Ropa + Tele + Celular ₡360,000/₡40,000 (pago ₡110,000) sale al abrir la hoja con el monto por defecto (₡300,000).
- **Esperado:** el alcance nombra ¿Y si…? y dice que ninguna frase puede decir que un pago pasa a otra.
- **Obtenido (ES):** «Con ₡40,000, Ropa queda pagada. **Los otros ₡25,000 van a Tele.** Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.» Con 3 cuotas y el monto por defecto: «Con ₡90,000 quedan pagadas Ropa y Tele. **Los otros ₡210,000 van a Celular.**…». (EN: «The other ₡25,000 goes to Tele.») Claves `wi_extra_spill`, `_same`, `_n`, `_n_same`. Además la instrucción de abajo (`wi_extra_how`: «₡40,000 a Ropa y ₡25,000 a Tele») repite el orden.
- **Nota:** el informe del constructor (punto 2 de «lo que leí y NO escondí») solo lista `wi_extra_how` («dice cuánto a cada cuota»), no estas frases, que sí dicen «van a {next}». Si se decide que están bien, que quede escrito; si no, `shWhatIf` línea ~2705, ramas `clr.length&&rest>=1`.
- **Base:** pasa igual.
- **Guion:** `g/h_d1.py` (línea «H2»).

## H3 · menor · Recorrido de Hoy promete algo que Deudas ya no muestra

- **Pasos:** ES, Ropa + Tele (o 1 cuota). Recorrido real de Hoy (`g/tour.py`), 4.º paso.
- **Obtenido:** «Abajo están las 4 pantallas. En «Deudas» ves a cuál le toca primero y cuándo terminás.» (`ct_today4_b`). Con 2 o más cuotas Deudas no tiene «Primero…» (D1) y su recorrido queda en «1 de 1».
- **Base:** mismo texto (allí era cierto). No nombra una deuda, por eso menor.
- **Guion:** `g/tour.py` → salida en la terminal (pasos «4 de 4»).

## H4 · menor · Aguinaldo manda plata a una cuota

- **Pasos:** ES y EN, Ropa + Tele, pago ₡100,000, aguinaldo ₡300,000. Pestaña Tu plata.
- **Obtenido:** «Con ₡300,000, te sugiero: ₡150,000 a tu ahorro, **₡60,000 a Ropa**, y ₡90,000 para vos.» / «…₡60,000 to Ropa…» (`agui_plan`, usa `targetDebt()`). El motor no le manda nada a ninguna cuota (P2 b).
- **Base:** igual. Tu plata no está en la lista del alcance, pero la regla de construcción dice «ninguna frase de ninguna pantalla».
- **Guion:** `g/misc.py` (línea «aguinaldo»), `g/h_d1.py` («H4»).

## H5 · menor · Consejos del día que contradicen D1

- **Pasos:** con solo cuotas, Tu plata muestra el consejo del día (rota por fecha, `tipOfDay`). Reloj 11 oct 2026: tip04 «Si este mes te sobra plata, ponela en la deuda que va primero en tu plan. Así se termina antes.» Reloj 18 nov 2026: tip42 «Cuando terminés una deuda, pasá lo que pagabas a la siguiente. Así el plan avanza más rápido.» (EN igual). Hoy los muestra después de un pago (`justPaid`).
- **Base:** igual. No nombran una deuda; son consejos generales. Lo anoto porque dicen que el pago «pasa a otra».
- **Guion:** `g/misc.py` (líneas «consejo tip04», «consejo tip42») y `g/misc2.py` (18 nov).

## H6 · importante (decide Wilmer; D1 dice que con deuda que recibe lo de más «todo queda como hoy») · pasos 5 con préstamo al 0 % o «Faltan de anotar» + cuotas

Es lo que D1 manda NO cambiar, y es idéntico a la base; lo dejo porque es la misma falsedad que D1 quita en el caso de solo cuotas.

- **Préstamo 0 % + cuotas** (Prestamo ₡500,000 cuota ₡25,000 al 0 %, Ropa, Tele, pago ₡145,000), Armá tu plan paso 5: «Tu plan empieza por Prestamo… **Tele queda en cero en 2 meses. Ahí los ₡50,000 que le pagabas pasan a Ropa.**» Según el motor (`simulate`, `g/misc2.py`): `payoff = {Prestamo: 5, Ropa: 3, Tele: 2}`; Ropa sigue pagando su cuota y termina en 3 meses; lo de más va al préstamo («Prestamo cuota ₡25,000 + ₡50,000»). `nx5` toma «la siguiente por tamaño» (Ropa), no la que recibe lo de más.
- **«Faltan de anotar» + cuotas** (₡500,000 al 20 %, Ropa, Tele, pago ₡150,000): Deudas dice «Primero Faltan de anotar…»; Armá tu plan paso 5 dice «**Tu plan empieza por Ropa**… Ahí los ₡50,000 pasan a Ropa» (una cuota) y la fila muestra lo de más en «Faltan de anotar» (₡20,400 + ₡59,600).
- **Con tarjeta + cuotas** el paso 5 acierta («pasan a Tarjeta»).
- **Base:** idéntico. **Guion:** `g/sweep.py` (escenarios `prest0+cuotas`, `onb+cuotas`; ver `g/sweep_es_en_390.json`, claves `wiz-5`), `g/misc2.py`.

## H7 · menor · D2 quita «la más pequeña» solo en `cuoZero`

- **Pasos:** Prestamo ₡500,000 al 0 % con «No la sé» (`aprUnknown`) + Ropa + Tele; o dos préstamos al 0 % + cuotas.
- **Obtenido:** «Primero Prestamo, la más pequeña. Queda en cero en unos 5 meses.» (el préstamo es el mayor) y «Primero Otro0, la más pequeña… libera ₡65,000 al mes para Prestamo.» Es la falsedad que D2 corrigió, pero D2 se limita a la condición de `cuoZero` (hot===1, tasa conocida), así que cumple la letra.
- **Base:** igual. **Guion:** `g/d2.py` (casos «loan0 apr desconocida» y «2 loans 0%»).

## H8 · menor · R3: dentro de los céntimos el dígito entra y el último céntimo se pierde

- **Pasos:** Armá tu plan → editar deuda con saldo $4,876.32 (o ₡100,000.75) → cursor justo después del punto → teclear 5.
- **Esperado (regla 3 de M):** «un tercer número después del punto no entra» → se queda «4,876.32».
- **Obtenido:** «4,876.53» (el 3 y el 2 pasan a 5 y 3; se perdió el 2); ₡: «100,000.75» → «100,000.57». Entre los dos céntimos («4,876.3|2» + 5) da «4,876.35» en $ (se pierde el 2); en ₡ «100,000.75» queda igual solo porque el 5 tecleado coincide con el último dígito. La base daba «4,876,532» y «100,000,575», así que mejora, pero el dato cambia de céntimos con una tecla.
- **Base:** en la hoja de la deuda pasa igual que en la punta (la base ya cortaba así); en Armá tu plan la base era peor.
- **Guion:** `g/r3x.py` (líneas «tras el punto + 5», «entre céntimos + 5»), `g/out_r3x_nueva.txt` vs `g/out_r3x_vieja.txt`.

## H9 · menor · R3: «escribís todo de nuevo» no siempre devuelve P8 b

- **Pasos:** Armá tu plan → editar deuda con saldo con céntimos → seleccionar todo → teclear «.505» (tecla a tecla).
- **Esperado (spec, regla 3):** «si borrás el punto o escribís todo de nuevo, P8 b vuelve» → como un campo vacío con «.505» («0,505», que es lo que daba la base).
- **Obtenido:** «0.», «0.5», «0.50», «0.50» (el tercero no entra). `_cts` solo se apaga cuando el texto resultante no tiene punto; la primera tecla «.» deja «0.» y el candado sigue.
- **Base:** en Armá tu plan daba «0,505»; en la hoja pasa igual que en la punta. Muy rara a mano (casi nadie empieza por el punto).
- **Guion:** `g/r3x.py` (línea «todo seleccionado + «.505»»).

## H10 · menor (probabilidad) / alto impacto · un dato importado con 3 decimales exactos cambia ×1000 sin tocarlo

- **Pasos A (Ya pagué):** tarjeta $, saldo 5000.5, `min` 99.999 (de un respaldo editado o de un archivo; `okFile`/`okShared` aceptan cualquier número finito). Abrir «Ya pagué» con ese pago y tocar «Anotar el pago» sin tocar nada.
- **Obtenido:** el campo dice «99.999» pero `num()` lo lee 99,999 (punto + 3 cifras = miles): se anota un pago de 99,999 con 94,998.5 de intereses y el saldo queda en 0.
- **Pasos B (Armá tu plan):** editar esa deuda y «Guardar cambios» sin tocar: `min` 99.999 pasa a 99999 (y la tasa 30.125 a 30.13). La hoja de la deuda no lo hace (usa `edited()`).
- **Esperado:** regla 8 de M: «abrir y guardar sin tocar no cambia nada».
- **Base:** igual (no lo introduce esta tanda; D3 y R3 no cambian cómo se lee). Los datos normales de la app tienen como mucho 2 decimales (`cents()`), así que solo se ve con importados.
- **Guion:** `g/dec3.py` (A) y `g/rtw.py` (B; compara `nueva` y `vieja`).

---

## Probado sin encontrar nada

**D1 (código):** con una tarjeta o un préstamo con saldo, todo igual a la base: 10 escenarios fijos (`g/sweep.py`: tarjeta + cuotas con pago justo / de más / avalancha, préstamo al 0 % y al 10 % + cuotas, «Faltan de anotar» + cuotas, 2 tarjetas, tarjeta sola, préstamo solo; ES, y EN en 3) comparados clave por clave en Hoy, Deudas, Tu plata, Progreso, Tu plan, Cambiar mi pago, 9 variantes de ¿Y si…?, hojas de deuda y de pago, paso 1 a 5 de Armá tu plan y recorridos: **idénticos** salvo la frase de D2 (`g/diff.py`). 14 mezclas al azar más (`g/rand.py`, semilla 7): las que tienen deuda con saldo que no es cuota, idénticas (salvo D2); las de solo cuotas, solo cambian por lo que esconde D1.
**D1 (solo cuotas):** 13 escenarios (1, 2, 3 cuotas, empate de meses, tarjeta ya pagada + cuotas, cuota ya pagada este mes, pago justo / de más / que no alcanza, avalancha, aguinaldo; ES y EN): `#planOrder` ausente, sin «Primero {name}…» ni «Tu plan empieza por», línea `plan_budget_min_cuo` exacta («Pagás ₡70,000 al mes: justo lo necesario.» / «You pay ₡70,000 a month: just what is needed.»), en el paso 5 nunca sale «pasan a {next}», con empate de meses sale solo «Terminás todo…», con un mínimo único queda «Tele queda en cero en 2 meses.», el paso 4 no se alcanza (adelante 0→1→3→5, atrás 5→3→1→0), recorrido de Deudas «1 de 1» sin error. A 320 y 360 px, ES y EN, ninguna de las 5 mezclas desborda (`g/px320.py`, scrollWidth = ancho, 20 corridas, capturas en `g/shots/`).
**Matemática:** el diff de `index.html` tiene 15 trozos (4 de diccionario, 2 de `vDebts`, 3 de `amtEdit`, 2 de `renderWiz`, 1 de `shWhatIf`, 3 de oyentes); `simulate`, `monthSplit`, `rank` y `money` no se tocaron. Los números de lo que se ve no cambian en ninguna comparación de arriba.
**D2:** ES y EN exactos con préstamo 0 % + 1, 2 y 3 cuotas, préstamo menor o mayor que las cuotas, tarjeta al 0 %, avalancha, «Faltan de anotar» al 0 %; con 0,5 % de tasa, un préstamo pagado o dos préstamos al 0 % la frase de siempre; nombre con HTML se escapa; a 320 px sin desborde (`g/d2.py`, 52 corridas).
**Diccionario:** 881 claves en ES y en EN, sin claves de una sola lengua, placeholders iguales; `plan_budget_min_cuo` y `plan_cuo_zero` con el texto del spec; sin `(?<`.
**D3:** el «0» de pIns, dIns, dBal (deuda pagada), bAmt, sEss, sFund y wBudget, más wBal (deuda pagada en Armá tu plan), en Chromium y WebKit, ₡ y $: seleccionar con Ctrl+A, doble clic, triple clic, Shift+Inicio, Shift+Izq y `select()`, y teclear 5000 / 100000; `insert_text` y `fill` de 100000, 5000, 50, 10, 1000, 0, 00, 9000000, 500.25, «5,000»; cursor al inicio y al final; Borrar y Suprimir sobre el 0; «00» y «000»; «0.5»; deshacer; teclear sin pausa; Tab y Shift+Tab hacia el campo (llega seleccionado); compositor CDP (`imeSetComposition`): al final, al inicio, con selección (5000, 100000, 10), cancelar, confirmar otro texto, «0» sobre «0». 733 comprobaciones (`g/tipB.py`, `g/tabtest.py`, `g/wins.py`); ninguna falla (las 16 «MAL» de `tipB` son un defecto de mi guion: la segunda selección con Shift+Izq toma solo el último dígito de «5,000»). La base da «05,000» donde la punta «5,000».
**D3, función pura:** 400,000 casos al azar de `amtEdit` (`g/fuzz_amt.mjs`): la punta y la base solo difieren cuando el texto de antes es exactamente «0», se inserta un número, no es pegar y no hay selección (el dominio de D3); con selección, idéntica.
**R3:** Armá tu plan y hoja, $4,876.32 / ₡100,000.75 / 0.5 / 12.3, Chromium y WebKit (resultados iguales entre motores): 5 al final no entra, Borrar y teclear 91, seleccionar todo y teclear «1,500» da 1,500, «1500.505», pegar sobre todo, Tab hacia el campo, compositor CDP (confirmar, cancelar, componer 12 al final, componer sobre todo): ninguno cambia el dato. Fuzz de teclas reales (`g/fuzzkeys.py`, 450 secuencias de 3–9 teclas, nueva contra vieja): las únicas diferencias son D3 y R3.
**Abrir y cerrar un campo:** 8 deudas con datos raros (céntimos, 3 decimales, 0, 0.07, 123,456,789.123) en `shDebt` y `shPay`, ₡ y $, Chromium y WebKit: enfocar y soltar cada campo no cambia ningún valor y «Guardar» sin tocar no cambia ningún dato de la deuda (`g/rt.py`). Excepciones: H10 (en Armá tu plan y en «Ya pagué»), que ya pasaba en la base.
**T1:** `v760test.py` m-02 con una copia de `app/` sin `presupuesto.html`: avisa «(m-02: no hay app/presupuesto.html en esta app, se omite la revisión de su sha256)» y PASA; con el archivo cambiado, FALLA. `app/presupuesto.html` es idéntico en la base y en la punta (sha256 d25ed42f…). T2: notas presentes. `sw.js` igual (caché v7.60). CLAUDE.md lista `v760b.py` una vez y los conteos (20 y 4 casos) coinciden.

## Observado conforme al spec (no es hallazgo)

- Sobre un campo que dice «0» sin selección, un **pegado** o un texto **dictado** con coma («5,000») deja «05,000» (el spec: «lo pegado no cambia»). Se lee 5000.
- Pegar «1,500.505» deja «1,500.50» (regla 5 de M, `num()`), como decía el informe.

## No comprobado en

iPhone, Safari (el WebKit de Playwright en Linux no es Safari), visor de claude.ai, teclado real de Android o iOS (la composición se simuló con CDP, solo Chromium; el dictado de iOS y la tecla de coma por región no se probaron), Netlify real.
