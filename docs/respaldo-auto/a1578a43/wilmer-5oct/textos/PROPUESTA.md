# Textos · comentarios de Wilmer del 5 oct

Frente: textos. Base: el prototipo que probaste (`proto/l-cambiar` @ e6f8b37), de noche, a 390 px, en Chromium.
**Nada de esto está comprobado en iPhone.** El inglés no está maquetado.

---

## 1. «¿Cuál me conviene?»

Lo que sobra hoy: el ejemplo inventado («Debés ₡90,000 en una tarjeta al 36 %… Por cada ₡1,000…»). Lo quito en las tres opciones.
Palabras en la hoja, con el título: hoy **76**. A **45**, B **42**, C **40**.

### A · Dos líneas y la regla (recomendada)

| | Español | English |
|---|---|---|
| línea 1 | **La más cara primero** (la que cobra más intereses): pagás menos en total. | **Most expensive first** (the one that charges the most interest): you pay less in total. |
| línea 2 | **La más pequeña primero:** la ves en cero antes. | **Smallest first:** you see it at zero sooner. |
| regla | Te sugiero la más cara solo si te ahorra una semana de trabajo ({week}). | I suggest the most expensive only if it saves you a week of work ({week}). |
| regla sin ingreso | Sin lo que te llega al mes, te sugiero la más pequeña. | Without what comes in each month, I suggest the smallest. |
| final | **Tu plan empieza por {name}.** | **Your plan starts with {name}.** |

Por qué A: corta el texto casi a la mitad, no inventa deudas, no agrega cálculos ni casos nuevos. Solo cambian textos.

### B · Con tus deudas

| | Español | English |
|---|---|---|
| línea 1 | **La más cara primero:** {name}. Te ahorra {amount}. | **Most expensive first:** {name}. It saves you {amount}. |
| línea 1, sin ahorro | **La más cara primero:** {name}. No te ahorra nada. | **Most expensive first:** {name}. It saves you nothing. |
| línea 2 | **La más pequeña primero:** {name}. La ves en cero en {m}. | **Smallest first:** {name}. You see it at zero in {m}. |
| las dos son la misma | **{name}** es la más cara y la más pequeña: se empieza por ella. | **{name}** is both the most expensive and the smallest: you start with it. |
| regla y final | como A | como A |

Lo bueno: es tu plata, sin nada abstracto. Lo malo: repite lo que ya dice el paso 4, y hay casos raros (los dos órdenes empiezan igual y se separan después; compras a cuotas) donde diría «Tarjeta» en las dos líneas. Necesita código nuevo y pruebas.

### C · Dos filas

| | Español | English |
|---|---|---|
| fila 1 | La más cara primero · *la que cobra más intereses* → **Pagás menos** | Most expensive first · *the one that charges the most interest* → **You pay less** |
| fila 2 | La más pequeña primero → **Se acaba antes** | Smallest first → **Ends sooner** |
| regla y final | como A | como A |

Lo bueno: se lee de un vistazo, como las filas de Ajustes. Lo malo: forma nueva en la app; a 320 px los rótulos bajan a dos renglones (medido en español; en inglés no).

### Claves I18N (ES y EN, siempre las dos)

- **A:** cambian `why_aval`, `why_snow` (la negrita pasa adentro del texto), `why_rule`, `why_rule_nosal`, `why_mine`. Se quita `why_ex`. `why_h` y `why_order_door` quedan. En el código, `shWhy()` deja de envolver en `<strong>` y de pegar `why_ex`.
- **B:** lo de A más cuatro nuevas (`why_b_aval`, `why_b_aval_none`, `why_b_snow`, `why_b_same`), y `shWhy()` calcula los dos órdenes también desde Deudas.
- **C:** lo de A más tres nuevas (`why_row_aval_h`, `why_row_aval_v`, `why_row_snow_v`); los rótulos reusan `order_aval` y `order_snow`.

### Dónde más sale

- La misma hoja se abre desde Deudas («¿Por qué este orden?»). Cambia sola.
- «¿Qué es?» ya no existe en el prototipo: lo reemplazó esta hoja.
- **Tu plan**, cuando vas por la más cara, también usa el «por cada»: `plan_aval` «Primero {name}, la más cara ({apr}% al año): la que cobra más intereses por cada colón que debés.» Propuesta: «Primero {name}, la que cobra más intereses ({apr} % al año).» / «First {name}, the one that charges the most interest ({apr}% a year).»
- Las frases del paso 4 (`wz4_why_*`, unas 30) son el siguiente candidato a simplificar. No las toqué.

**Spec primero (regla 1):** 6l A (D3-A) pide «un ejemplo con números redondos y reales» y «máximo 70 palabras». Con cualquiera de las tres, eso se cambia en el spec antes del código.

Maquetas: `maquetas/1-cual-me-conviene-antes-despues.png` (Antes y A, con tus datos de ejemplo) y `maquetas/2-cual-me-conviene-B-y-C.png`.

---

## 2. ¿La sugerencia y la explicación se contradicen?

**En la cuenta, no. A la vista, sí.** El título, la línea del paso 4 y el final de la hoja salen de la misma función y dicen lo mismo («Préstamo Popular»). El problema es el ejemplo fijo:

1. Está escrito como si fueran tus deudas («Debés ₡90,000 en una tarjeta al 36 %»). Tu Tarjeta BAC de ejemplo también es al 36 %: se lee como tu tarjeta, y la app te sugiere el préstamo.
2. En el ejemplo, la tarjeta es la más cara **y** la más pequeña: los dos órdenes empiezan por ella. No enseña ninguna elección. Probado: «De cero» y esos dos números en Armá tu plan dan «Te sugiero empezar por Tarjeta… Se empieza por ella de cualquier forma».
3. Cuando la app sugiere una deuda pequeña y barata, el único ejemplo defiende lo contrario. Ver `maquetas/3-lo-que-confunde.png`.

**Qué pasó en tu teléfono.** En el video de las 2:31, la tarjeta seguía en ₡480,000 (el total, ₡15,718,000, cuadra exacto). A las 2:34 el tarrito decía 118 h: cuadra exacto con tus tres pagos. A las 2:36 estabas en el paso 1 con «Compra a cuotas». A las 2:37 la tarjeta ya no competía. Sale igual de tres formas: pasar la Tarjeta BAC a Compra a cuotas en el paso 1 (la que más calza con tu captura), dejarla en ₡0 o quitarla. No sé cuál hiciste.

**Guion 1 (tu caso)**
1. Datos de ejemplo. «Ya pagué»: Tarjeta BAC ₡140,000, Préstamo Popular ₡165,000, Carro ₡215,000 (póliza ₡18,000).
2. Deudas › «Revisar mi plan paso a paso» › Siguiente › paso 1: tocá Tarjeta BAC › Compra a cuotas › 9 cuotas › guardar.
3. Siguiente hasta el paso 4: «Te sugiero empezar por Préstamo Popular» · «Sin contar las compras a cuotas, es la más pequeña y también la que cobra más intereses. Se empieza por ella de cualquier forma.»
4. «¿Cuál me conviene?»: el ejemplo habla de una tarjeta al 36 % que cobra el triple; el final dice Préstamo Popular.
- Esperado: la hoja habla de tu elección, o no inventa una.
- Real: la hoja explica una elección que no tenés, con una tarjeta que parece la tuya.

**Guion 2 (el que más confunde)**
1. «De cero». Bienvenida: debés ₡890,000, pagás ₡60,000, te llega ₡900,000.
2. Deudas › Armá tu plan › «Empezar» › paso 1: Préstamo ₡90,000 al 12 % (cuota ₡9,000) y Tarjeta ₡800,000 al 36 % (mínimo ₡40,000). Paso 2: ₡20,000 más.
3. Paso 4: «Te sugiero empezar por Préstamo… Empezar por la más cara te ahorraría ₡9,552, menos de una semana de tu trabajo.»
4. «¿Cuál me conviene?»: el único ejemplo dice que la tarjeta cobra el triple.
- Esperado: la hoja apoya la sugerencia.
- Real: la hoja parece decir que te conviene la otra.

**Guion 3 (sin ingreso; no encontré cómo llegar desde la app)**
- Con el ingreso en 0, la app siempre sugiere la más pequeña (el motor no puede medir una semana de trabajo). La hoja dice «Te sugiero la más cara si te ahorra una semana de trabajo o más». Probado con el ejemplo «Tarjeta cara»: sugiere el préstamo aunque la más cara ahorra ₡405,021.
- La bienvenida y Ajustes no dejan el ingreso en 0; podría llegar con datos viejos o de un archivo (no comprobado). A lo arregla con «Sin lo que te llega al mes, te sugiero la más pequeña.»

Con A se van los tres sin tocar la matemática.

---

## 3. Compra a cuotas: «no la anotés aparte»

**En una línea:** la frase dice que si la cuota ya te la cobran dentro del pago de tu tarjeta, no la anotés del todo, porque ya está contada en la tarjeta; «anotala acá» diría que sí la anoten, y esa cuota se contaría dos veces.

| | Español | English |
|---|---|---|
| **a (recomendada)** | **Anotala acá solo si no viene en el pago de tu tarjeta.** | **Record it here only if it's not part of your card payment.** |
| b | Si ya viene en el pago de tu tarjeta, **no la anotés: ya está contada.** | If it's already part of your card payment, **don't record it: it's already counted.** |
| c | ¿Ya viene en el pago de tu tarjeta? **Entonces no la anotés.** | Already part of your card payment? **Then don't record it.** |

Por qué a: usa tu «anotala acá» en negrita y no cuenta dos veces. «Pago mínimo» pasa a «pago»: menos palabras y vale igual.

Clave: `wz_cuo_note` (sale en Armá tu plan, paso 1, y en la hoja de la deuda en Deudas). La negrita va adentro del texto, como en otras frases.

**Ojo:** la ayuda de arriba (`wz_type_cuo_h`) pone de ejemplo «tasa cero, minicuotas, Credix», que casi siempre vienen dentro de una tarjeta. Con cualquier frase, esos casos quedan en «no la anotés». Sigue pendiente la foto del estado de cuenta de tu hija (spec 6l) para decidir eso.

Maquetas: `maquetas/4-compra-a-cuotas-antes-despues.png` y `maquetas/5-compra-a-cuotas-b-y-c.png`.

---

## Lo que falta antes de mostrártelo como cosa terminada

- No pasó por el agente `revisor-entrega` (regla 12): desde este frente no lo puedo lanzar.
- No comprobado en iPhone. El inglés no está maquetado; C en inglés a 320 px, sin medir.
- Skills: ninguno aplica (no es página, gráfico ni documento compartido).

## Archivos

Todo en `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/wilmer-5oct/textos/`:
- `PROPUESTA.md` (este)
- `maquetas/1-…` a `maquetas/5-…` (780 px de ancho: la letra de la app se ve a su tamaño en el iPhone)
- `repro.py`, `repro2.py`, `cero.py`, `nosal.py`, `horas.py` (cómo reproduje cada cosa), `mock.py` y `arma.py` (maquetas; capturas reales con el texto propuesto encima)

## Cómo llegué aquí

- **Supuse** que «la más cara» le dice poco al barbero sin una pista, así que dejé «(la que cobra más intereses)»: es la única pieza del ejemplo viejo que hace falta.
- **Pesé más** quitar el ejemplo que cualquier otra cosa: es la causa de lo largo y de la contradicción a la vista.
- **Duda:** «una semana de trabajo ({week})» sigue siendo una cuenta para el barbero. No encontré algo más corto que siga diciendo la regla de 40 horas, que 6l pide decir.
- **Duda:** no sé qué tocaste para que la tarjeta saliera; los tres caminos dan lo mismo.
- **Sesgo posible:** recomiendo A en parte porque es lo más fácil de construir. B podría entenderse mejor con gente real; solo una prueba con personas lo dice.
