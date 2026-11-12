# Crítica de `diseno-v1.md` contra las reglas, el spec y el código

Fecha: 2026-10-03. Crítico adversarial. Base: la copia de la app en `actual/app/index.html` (igual byte a byte a `241cbc7`, comprobado con `cmp`).
Reloj fijo: 3 de octubre de 2026, America/Costa_Rica. Chromium 1194. **No comprobado en iPhone ni en Safari.**
No toqué nada dentro de `/home/user/Homecoming`. Todo lo mío está en `trabajo-critica-reglas/`.

**Cómo lo medí**
- `claves.py`: cada clave que el diseño dice «existente», leída de `I18N.es` e `I18N.en` en la página abierta.
- `medir.py` → `medir.json`: 10 estados × 2 idiomas. Por estado: Hoy, el recibo, Deudas › Tu plan, Tu plata de hoy y la maqueta del diseño (su propio `MOCK`, sacado de `trabajo-diseno/maqueta.py`).
- `centimos.py`: céntimos realistas. `estres.py` → `estres.json`: 320 y 390, día y noche, ES y EN, montos raros (48 combinaciones). `palabras.py`: palabras.
- `sim-control/` y `sim-diseno/`: las pruebas de `241cbc7`, corridas contra la app de hoy y contra la app con la maqueta y el aguinaldo en 0 ya puestos. Salidas en `res-control/` y `res-diseno/`; comparación con `comparar.py`.

---

## Lista corta

| # | Gravedad | Qué |
|---|---|---|
| 1 | **Alta** | Con céntimos reales, la lista no cuadra: «Te llega» − filas ≠ «Lo que te queda» |
| 2 | **Media-alta** | «₡60,000 / a / month» sale en tres renglones (EN, en todo ancho) y «₡500 / al / mes» (ES) |
| 3 | Media | «TU MES ₡41,292»: el número grande pierde su nombre |
| 4 | Media | La regla 9b muestra «Tus deudas ₡520,000» sin deudas |
| 5 | Media | Hay decisiones que no van en las preguntas a Wilmer (regla 1) |
| 6 | Media | La red de pruebas que el diseño da por buena no corre: `primerusotest` y `v729test` ya se caen hoy, y la base `241cbc7` no pasa la suite |
| 7 | Media | Pruebas nuevas: r04 y r07 no atrapan los hallazgos 1 y 2; r03, r06 y r02 pueden pasar sin el cambio |
| 8 | Baja-media | El aguinaldo en 0 sí cambia Hoy (del 1 de noviembre al 20 de diciembre) |
| 9 | Baja-media | Dos cuentas iguales con nombres distintos, a un toque una de otra |
| 10 | Baja | «Take-home pay» no sirve para pensión, renta ni negocio |
| 11 | Baja | No baja palabras: 264 → 266 (ES), 267 → 268 (EN) |
| 12 | Baja | La maqueta medida no es la que describe el texto: falta la raya arriba del total, y «una deuda» eran 4 |

Lo que salió bien está al final.

---

## Hallazgos

### 1. Con céntimos reales, la cuenta no cuadra (regla 10) — **Alta**
**Qué.** El diseño vende la lista como «una cuenta que cuadra con el número grande». Pero cada fila redondea por su lado y el total sale de `freeCash()` sin redondear. Con dos montos con céntimos que redondean en sentidos contrarios, la resta de lo que se ve no da el total.

**Evidencia (medida, `centimos.py`):**
- Salario de planilla ₡452,317.48, mínimo de tarjeta ₡55,500.50, básico ₡300,000:
  - la lista dice 452,317 − 300,000 − 55,501 = **96,816**;
  - el total y Hoy dicen **₡96,817**.
- Salario ₡1,450,000.40 y básico ₡800,000.60:
  - la lista da 1,450,000 − 800,001 − 520,000 − 60,000 − 28,708 = **41,291**;
  - el total dice **₡41,292**.
- El caso que eligió el diseño (todo en .6) cuadra por casualidad: los tres redondeos van para arriba.
- Los céntimos son normales en Costa Rica: el salario de planilla y el mínimo del estado de cuenta los traen, y 6l M acepta decimales en todos los campos.
- El recibo ya falla así hoy. La diferencia es que ahora la cuenta queda en la pantalla principal, presentada como cuenta.

**Precedente del proyecto.** Ya decidimos que lo que se suma en pantalla tiene que cuadrar exacto:
- las horas se reparten con `lrRound` (spec 6e7 E);
- en el anillo, «Otras N» es la suma de sus filas (spec, línea 304);
- el presupuesto PRO suma las filas ya redondeadas (N6, `presupuestotest.py`).

**Arreglo.** Una sola función: `freeCash()` = suma de las partes ya redondeadas, cada una con `Math.round`. Hoy, el recibo y Tu plata siguen diciendo lo mismo entre sí, y la resta que se ve cuadra.
- **Medido** (`centimos_fix.py`, `freeCash` reemplazada en la página): los tres casos cuadran y Hoy = recibo = Tu plata. Con planilla + mínimo, los tres dicen ₡96,816.
- Cambia ₡1 en esos casos, así que lo aprueba Wilmer.
- Falta revisar el borde: `money()` redondea con `Intl` y `Math.round` redondea los ,5 negativos al revés.
- No toca `simulate` ni `mathcheck.py`.
- Hay que comprobar `v734test.left_equals_freecash` y `weekAmount`.
- r04 tiene que usar el caso planilla + mínimo. Contra la maqueta falla hoy, o sea que puede fallar.

### 2. «₡60,000 / a / month» en tres renglones — **Media-alta**
**Qué.** `#payOrder .amt.mo{width:min-content}` encoge la columna al ancho de «₡60,000». Entonces «a month» o «al mes» se parte en el espacio.

**Evidencia (`estres.json`, renglones contados con `Range.getClientRects`):**
- EN «₡60,000 a month»: **3 renglones** a 320 y a 390, de día y de noche.
- ES «₡500 al mes» y «$50 al mes»: 3 renglones.
- La captura del propio diseño, `diseno-v1/13-tarjeta-390-en.png`, muestra «₡60,000 / a / month». Su §6 dice «₡60,000 / a month».
- Captura mía: `trabajo-critica-reglas/estres_320_dark_es_fondo_500.png`.

**Arreglo (dos opciones):**
- **Solo CSS, sin tocar la clave (recomendada):** `#payOrder .amt.mo{width:min-content;min-width:5em}`.
  - **Medido** (`minw.py`, las mismas 48 combinaciones): siempre 2 renglones («₡60,000 / a month», «₡500 / al mes»).
  - Nada se sale, ninguna palabra se parte y los montos siguen en una columna. La columna mide 85–88 px.
- **Espacio duro en la clave**, como ya hace `until_left` («hasta\xa0el\xa0{payday}»): `per_mo_amt` = «{amount} al mes» / «{amount} a month».
  - Ojo: `per_mo_amt` también se usa en las filas de gastos del año (`.amt small`).
  - `v751/r2-10.py` exige el texto «₡17,500 al mes» con espacio normal (líneas 33 y 37). Con el espacio duro se cae, y habría que ajustarla.

Que r07 cuente renglones (≤ 2) y no solo palabras partidas.

### 3. «TU MES ₡41,292»: el número pierde su nombre — **Media**
**Qué.** Hoy el número grande dice «LO QUE TE QUEDA». En el diseño dice «TU MES».
- «Lo que te queda» sale solo en la fila del total, 618 px más abajo (medido a 390: el número empieza en y = 316 y el total en y = 934). Con 844 de alto, no se ve al abrir.
- En inglés, «YOUR MONTH ₡41,292» se lee como el ingreso o el presupuesto del mes.
- En la ronda 2, la gente lo nombró por el rótulo: «Arriba dice "Tu mes ₡21,292"» (informes R2). Hoy llama al mismo número «Te quedan».

**Arreglo (para que Wilmer elija):**
- (a) «Tu mes» como rótulo de la lista, en lugar de «Cuando te pagan, en este orden». Se quita «Un orden sencillo para que la plata alcance.» y el número conserva «Lo que te queda». Son unas 10 palabras menos, pero se pierde «en este orden» (6e9 B).
- (b) El diseño tal cual. Medir con personas «¿qué es ese número?» en Tu plata, no solo en Hoy. En la ronda 2, T1 se contestó desde Hoy.

### 4. La regla 9b hace ver un error de antes — **Media**
**Qué.** Para que la lista cuadre, la fila «Tus deudas» sale también sin deudas, si el pago a deudas es mayor que 0. Medido con todas las deudas en 0:
- Tu plata: «Tus deudas · Al mes, en total · ₡520,000».
- Deudas: «Pagás ₡520,000 al mes: ₡520,000 más que tus pagos. Eso de más va a una sola deuda a la vez.»
- Hoy: «Te quedan ₡41,292».

La fila afirma un pago a deudas que no existen. Además, si la última deuda se pagó este mes, la fila no lleva ✓: `debtsDone` usa `mp`, que queda vacío cuando no hay deudas con saldo, aunque la hoja muestre todo pagado.

**Arreglo.** Decidir en esta tanda qué pasa con `S.budget` cuando no quedan deudas (pasa a 0, o pasa al ahorro). Si no, que sea la pregunta 5 a Wilmer, con la captura. No construir una fila nueva que muestre el error sin que él lo vea.

### 5. Decisiones que no van en las preguntas a Wilmer (regla 1) — **Media**
**Qué.** El diseño dice «cambia solo lo que pide la decisión, más lo justo para que funcione». Pero estas cosas no las pide 6l R, no son necesarias para que funcione y no están entre las 4 preguntas:
- (i) Quita la línea «Lo que te queda: unos ₡9,000 por semana», que es parte de la lista aprobada en 6e9 B.
- (ii) Lleva «Ver de dónde sale ›» del pie del número al final de una tarjeta de 867 px. Eso deshace el pedido de Wilmer de v7.34 («número, una línea y el enlace»), que es lo que miden `card_simple` y `card_one_font_line`.
- (iii) La regla 9b.
- (iv) Las fallas (b) y (c): cambian texto y toque. La síntesis las pone aparte, como recomendación 2, no dentro de la 3.

**Arreglo.** Que sean preguntas explícitas, o una lista de «incluido; decí que no si no lo querés». Para (ii), dejar la puerta dentro de `#moneyHead`, bajo la semana: cambia menos y no aleja la puerta del número.

### 6. Las pruebas que el diseño da por buenas no corren — **Media**
Corrí las pruebas de `241cbc7` contra la app de hoy (control) y contra la app con la maqueta.

| Prueba | Control (hoy) | Con el diseño | Diferencia |
|---|---|---|---|
| `hoytest` | pasa | pasa | 0 valores |
| `v725test` | pasa | pasa | 0 valores |
| `invariantes` | pasa | pasa | solo claves 860 → 861 (paridad bien) |
| `botonestest`, `margenestest` | pasan | pasan | 0 valores, 320/360/390, día y noche |
| `journey`, `nametest` | pasan | pasan | 0 valores |
| `v734test` | pasa (48 valores) | **se cae** en la línea 62 | Ver abajo |
| `primerusotest` | **se cae ya hoy** (línea 45, `#onbIn`: volvió la pantalla del nombre) | igual | nunca llega a `consejos_iluminado_sigue` |
| `v729test` | **se cae ya hoy** (línea 205, `[data-action=more]`: Ajustes 16a) | igual | `savings_tips_auto` sí corre; lo que viene después, no |
| `qtest` | pasa | pasa | 0 valores |
| `seguridadtest` | pasa | pasa | solo el código al azar del respaldo |
| `tourtest` | 1 caso de animación por tiempos (corrían 6 pruebas a la vez) | **8 casos `lo_que_te_queda`** | Solo por el selector (`#moneyHead` en vez de `#moneyCard`): «lado below», sin líneas cortadas. Lo predijo el diseño |
| `v751test` | **ya fallan** R6-01, R7-08 y V750-9 | las mismas, más **R2-08** | R2-08: el ejemplo con aguinaldo en 0 hace salir el paso «Tu aguinaldo» el 15 de noviembre (predicho). También falló R7-01, pero lo causó mi forma de inyectar la maqueta (un `render` de más al cargar): sin ese `render`, pasa |
| `ntest` | **ya falla** n03 | igual | 0 diferencias. Arreglada en `a02ff88` |
| `campostest` | **ya se cae** en a1 (línea 52, «Faltan de anotar») | igual | No llega a los casos de Tu plata. Arreglada en `a02ff88` |

Detalle de `v734test` con el diseño:
- Playwright espera 30 s el clic en `#payOrder [data-tab=today]`, se cae y no imprime JSON. Se pierden unos 25 valores, no solo «se invierte uno».
- Con ese clic quitado (`v734b.py`), cambian exactamente `card_simple`, `card_one_font_line` y `debts_row_goes_to_today`, como predijo el diseño.

En la punta de la rama (`a02ff88`), los archivos de `primerusotest` y de esas líneas de `v729test` no cambiaron. No los corrí ahí. El diseño cuenta con `primerusotest` para el recorrido sin lo básico y con `v729test`, y hoy esa red no existe.

La base tampoco pasa la suite: en `241cbc7` fallan `primerusotest`, `v729test`, `ntest` (n03), `campostest` (a1) y `v751` (R6-01, R7-08, V750-9). CLAUDE.md pide que todo pase antes de proponer un commit, así que sin una base limpia no se puede saber qué rompe el diseño.

**Arreglo.**
- Construir sobre `a02ff88`, no sobre `241cbc7`.
- Primero, correr ahí la suite entera y anotar qué falla.
- Un commit que arregle `primerusotest` (la pantalla del nombre) y `v729test` (Ajustes 16a), para que puedan atrapar regresiones.
- En el commit 2 del plan, reemplazar el clic de la línea 62 de `v734test`, no solo invertir el valor.
- Lo que el diseño rompe a propósito queda medido: `v734` (3 valores), `tourtest` (8 casos `lo_que_te_queda`) y `v751/r2-08`. No encontré otra regresión.

### 7. Las pruebas nuevas no atrapan lo que tienen que atrapar — **Media**
- **r04** (cuadra en 8 estados): con el caso de decimales del diseño pasa también con el error del hallazgo 1. Usar planilla ₡452,317.48 + mínimo ₡55,500.50.
- **r07** («ninguna palabra se parte»): no ve los 3 renglones del hallazgo 2. Agregar «monto en ≤ 2 renglones; "al mes"/"a month" en uno».
- **r03** (el total no es botón): sin la fila, «no tiene tabindex» pasa sin nada que medir. Que primero exija que la fila exista.
- **r06** («por semana» una vez): en inglés, hoy dice «Per week» y «a week». Contar «per week» da 1 y la prueba pasa sin el cambio. Contar «week».
- **r02** («Tu mes» una vez): en inglés hay que buscar palabra entera. La etiqueta del recorrido de Deudas dice «Your monthly\npayment» y contiene «Your month».
- **r11**: la parte del paso 2 pasa sin el cambio, porque hoy la primera fila ya es «Lo básico». Igual falla por el paso 1. Decirlo.
- **Faltan:** Hoy el 15 de noviembre con el ejemplo (hallazgo 8); un estado de una sola deuda en todos los anchos (hallazgo 12); «sin salario» en r04 (medido: cuadra, −₡1,408,708).
- **Regla 12:** los casos los diseñó el mismo que hizo el diseño. Que el agente que escribe `rtest.py` agregue casos propios, no solo los copie.

### 8. El aguinaldo en 0 sí cambia Hoy — **Baja-media**
**Qué.**
- Con `aguinaldo:0` en los 7 ejemplos, del 1 de noviembre al 20 de diciembre Hoy muestra el paso «Tu aguinaldo». Lo dispara `stepsHTML`, en la condición `!(S.aguinaldo>0&&…)`, cerca de la línea 2087 sin WEBP.
- El diseño dice «Cambios en Hoy: ninguno».
- `v751/r2-08`, caso 1, lo afirma lo contrario con `assert` y se cae (el diseño sí lo anota).
- Lo verían también los agentes y testers que usen el ejemplo en noviembre.

**Arreglo.** Decirlo en la pregunta 4 («en noviembre y diciembre, el ejemplo te pide el aguinaldo en Hoy») y medirlo en r12.

### 9. Dos cuentas iguales, con nombres distintos, a un toque — **Baja-media**
**Qué.** Ahora la tarjeta tiene ingreso, cuatro filas y un total. El recibo, a un toque, tiene los mismos números con otros nombres:

| Tarjeta | Recibo |
|---|---|
| Lo básico | Lo básico (tu cálculo) |
| Tus deudas | Pago a deudas |
| Apartá tu ahorro de emergencia | Ahorro |
| Gastos del año | Gastos del año (una parte cada mes) |
| Lo que te queda | Te quedan hasta el 24 |

Antes la lista no tenía total y no competía con el recibo. G0 (6l F3) pide un nombre por cosa. Además, «Ver de dónde sale» lleva a lo que la tarjeta ya muestra. Lo nuevo del recibo son los «Cambiar», el período y el «por día».

**Arreglo.** Pregunta a Wilmer:
- alinear las claves del recibo con las de la lista (sin texto nuevo, pero toca el recibo, que 6l R deja igual); o
- aceptar las dos cuentas y medir el toque perdido, como ya propone el diseño.

### 10. «Take-home pay» no sirve para todos — **Baja**
`brk_income` en inglés es «Take-home pay», palabra de asalariado. El diseño justifica la fila con 6l P (14): palabras que sirvan para pensión, renta o negocio. En español «Te llega al mes» cumple; en inglés, no. La hoja que abre se llama «Take-home pay a month» (`f_salary`).
**Arreglo.** Proponer «Comes in each month». Toca también el recibo, así que lo aprueba Wilmer.

### 11. No baja palabras — **Baja**
**Medido (`palabras.py`, pestaña entera, ejemplo «base»):** ES 264 → 266, EN 267 → 268. Coincide con el diseño. Wilmer pidió la menor cantidad.

**Opciones sin texto nuevo:**
- quitar «Un orden sencillo para que la plata alcance.» (−7);
- quitar el subtítulo de «Tus deudas» mientras no esté pagado (−4; pero ese subtítulo es el arreglo de la falla c);
- con la opción (a) del hallazgo 3, −10.

### 12. Lo medido no es lo descrito — **Baja**
- **Raya del total.** El texto dice que la fila del total lleva «una raya arriba propia (`border-top: var(--hair)`)». El CSS de la maqueta no la tiene y la captura 13 no muestra raya entre «Yearly costs» y «What you have left». Las 88 combinaciones se midieron sin esa raya.
- **«Una deuda».** En `maqueta.py`, el estado `una_deuda` es el ejemplo `small`, que tiene **4** deudas con saldo (medido: `live: 4`). Solo `una.py` prueba una deuda de verdad, y solo a 320, ES, día.
- **Arreglo.** Rehacer la maqueta con la raya y con una deuda real en las 88 combinaciones.

---

## Lo que salió bien (comprobado)

- **(1) Claves.** Todas las claves que el diseño llama existentes están, en ES y EN, con el texto que dice:
  - `brk_income`, `wz5_row_total`, `per_mo_amt`, `mn_left_eb`, `mn_short`, `r_h_short`;
  - `mn_o_*`, `mn_order_*`, `mn_week`, `mn_see`, `ct_mn1_*`, `ct_mn2_*`, `until_*`, `r_h_left`, `r_left`, `this_month`.
  - `mn_month` no existe. «Tu mes» no está en ningún texto; «Your month» solo dentro de «Your monthly\npayment».
  - `hero_free` tiene 0 usos en el código, como dice el diseño.
- **(2) Números.** El número de Tu plata = Hoy = recibo en los 10 estados × 2 idiomas. Cada fila = su fila del recibo. «Tus deudas» = Deudas › «Al mes, en total» donde Deudas la muestra.

| Estado (ES) | Hoy | Lista de la maqueta | ¿Cuadra? |
|---|---|---|---|
| base | Te quedan ₡41,292 hasta el 24 | 1,450,000 − 800,000 − 520,000 − 60,000 − 28,708 = 41,292 | sí |
| sin salario (llega de un archivo; `okShared` acepta 0) | No alcanza por ₡1,408,708 | 0 − … = −1,408,708; «No alcanza por ₡1,408,708» | sí |
| sin deudas, nunca (pago 0) | Te quedan ₡561,292 | sin fila de deudas; 561,292 | sí |
| deudas terminadas (pago 520,000) | Te quedan ₡41,292 | con la regla 9b, 41,292 | sí (ver hallazgo 4) |
| compra a cuotas (`cuotas`) | Te quedan ₡110,000 hasta el 30 | 750,000 − 430,000 − 195,000 − 10,000 − 5,000 = 110,000; Deudas ₡195,000 | sí |
| `small` (4 deudas) | Te quedan ₡93,333 | 93,333 | sí |
| no alcanza | No alcanza por ₡108,708 | −108,708 | sí |
| sin lo básico | Anotá lo básico… | sin total | — |
| céntimos (.4/.6 y planilla + mínimo) | ₡41,292 / ₡96,817 | 41,291 / 96,816 | **no** (hallazgo 1) |

- **(4) 320 px y noche.** Nada se sale de la tarjeta ni de la página y no hay palabras partidas en 48 combinaciones (320/390 × día/noche × ES/EN × 6 estados, con montos de 7 cifras y en dólares). El único defecto es el de los renglones (hallazgo 2).
- **Reglas 3, 5, 6 y 8.** El plan sube el caché; no hay expresiones con `(?<`; la tarjeta no muestra texto de la persona; no hay arte nuevo.
- **Regla 7.** No hay frases armadas por pedazos: el `<span class="nw">` va como parámetro de `per_mo_amt`, no parte una frase.
- **Pruebas sin cambios.** `hoytest`, `v725test`, `botonestest`, `margenestest`, `journey`, `nametest`, `qtest`, `ntest` y `seguridadtest`: 0 diferencias, valor por valor (en `seguridadtest`, solo el código al azar).

- **Pruebas que terminaron después.** Ya están en la tabla del hallazgo 6. `qtest` y `seguridadtest` no cambian. `tourtest` y `v751/r2-08` fallan solo donde el diseño dijo que fallarían.

---

## Cómo llegué aquí
- **Supuse** que la copia `actual/app` es `241cbc7`. Lo comprobé con `cmp`. La punta de `proto/l-cambiar` ya es `a02ff88`: 6 commits más, ninguno toca Tu plata. Las pruebas que se caen hoy siguen igual allí.
- **Pesé más** la regla 10 y lo que se ve en pantalla. Por eso el hallazgo 1 va primero aunque el recibo ya falle igual: el diseño convierte la lista en una cuenta.
- **No construí el diseño.** La «app con el diseño» es su propia maqueta inyectada en una copia, con el aguinaldo en 0. Si el código final difiere de la maqueta, estos resultados pueden cambiar.
- La inyección agrega un `render` al cargar, y eso tumbó `v751/R7-01`. Lo comprobé: sin ese `render`, R7-01 pasa. No es del diseño.
- **Dudas:**
  - si «Tu mes» sobre el número confunde a personas reales (los agentes de la ronda 2 no lo dicen claro);
  - el `min-width` del hallazgo 2 lo medí en Chromium, no en Safari;
  - el arreglo de `freeCash()` cambia ₡1 en casos con céntimos: lo aprueba Wilmer.
- **Sesgos posibles:** como crítico, busqué fallas y pude darles más peso del que tienen. El hallazgo 3 es criterio, no medida. Usé el mismo modelo que hizo el diseño.
- **Skills:** revisé la lista. `artifact-design`, `docs` y `dataviz` no aplican: el pedido es un `.md` en una ruta fija para el paso siguiente.
