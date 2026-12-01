# MEDIDAS · reacomodo de «Deudas» (tanda 5, 14 nov 2026)

Base: la v8 real (`wv8/app`, servida en 8143). «Antes»: 7.114 (8144). Capa: `reac.css` + `reac.js`; `<html data-reac="orden">` = «Una lista, un plan», `data-reac="camino"` = «El camino a casa». Sin `data-reac`, la v8 de hoy queda intacta (es la referencia de todas las pruebas). Reloj fijo 2026-11-11 10:00 (-06). Ejemplo «base» de la app salvo que se diga otro estado (`estados.js`).

Estados: base · una (solo «Tarjeta») · ocho (8 deudas con nombres largos, una de ₡1,116,220,000; datos inventados sin marcas) · pagada («Ya pagué» de Tarjeta por la hoja real) · no-termina (Tarjeta con ₡12,000,000: los intereses pasan el pago, sale el aviso `plan_under`) · vacio (bienvenida completa y «Quitar» la única deuda, como `lib.js`) · poliza (ejemplo `house`: Hipoteca y Carro con póliza; trae Microcrédito en ₡0) · nieve y avalancha (ejemplo `split`, con cada camino).

**Marcas en los datos de ejemplo de la app (no se cambiaron):** «Préstamo **Popular**» del ejemplo «base» sale en todas las capturas. El ejemplo `cuotas` (Credix, Gollo) no se usó.

## Qué se quita y qué se mueve

### «Una lista, un plan»
| Qué | De dónde | A dónde | Cómo llega la persona ahora |
|---|---|---|---|
| Fila «Al mes, en total ₡520,000» y su raya | recibo de «Tu plan» | sale | es el número grande de arriba de «Tu plan» (`#planHead .big`, misma cifra `S.budget`) |
| «Pagás ₡520,000 al mes: ₡84,500 más que tus pagos. Eso de más va a una sola deuda a la vez.» (`plan_budget`; con una deuda, `plan_budget_one_*`) | «Tu plan» | sale (solo si hay recibo y lo de más > 0; los avisos `plan_under`, `plan_eq`, `plan_budget_short` y `plan_budget_min` se quedan) | las cifras siguen en «₡520,000», «Tus pagos» y «Lo de más». La idea «va a una sola deuda a la vez» se dice además en: Armá tu plan, paso 2 (`wz2_b` «Va a una sola deuda a la vez y terminás antes.») y en el «?» de Deudas, paso 2 (`ct_debts2_b` «Todas reciben sus pagos. Cuando una se termina, va a la siguiente.», solo con más de una deuda y lo de más > 0). **No** se dice en «Cambiar mi pago» (`sh_budget_q` «¿Cuánto más podés pagar?») ni en «¿Qué es?». Con una sola deuda («Eso de más baja tu deuda más rápido.») no se dice en ningún otro lugar de Deudas: **pérdida que Wil tiene que ver**. |
| Bloque «Cuánto va a cada deuda este mes» (3 filas, nota «Suman…») | Deudas | sale | fila nueva «Cuánto va a cada deuda este mes ›» (primera de las acciones de «Tu plan», `data-action="month"`, la misma de Hoy «Ver los 3 pagos del mes») → hoja `shMonth` |
| Fila «Cuánto va a cada deuda este mes ›» | — | «Tu plan», primera fila de acciones | sale solo cuando el bloque salía hoy (más de una deuda con saldo y plan que termina) |

Diferencias entre el bloque de hoy y la hoja que abre la fila (`listas.js`, base, pagada y ocho):
| | Bloque en Deudas (v8 de hoy) | Hoja «Pagos de este mes» (`shMonth`) |
|---|---|---|
| Título | «Cuánto va a cada deuda este mes» | «Pagos de este mes» (la fila dice una cosa y la hoja se titula otra) |
| Filas y montos | 3 filas, ₡140,000 · ₡165,000 · ₡215,000 | las mismas 3 filas y los mismos montos, mismo orden (día de pago) |
| Línea chica | «mínimo ₡55,500 + ₡84,500 · toca pagar el 5», «cuota · toca pagar el 15» | solo «toca pagar el 5»: **se pierde el desglose «mínimo + lo de más»** (el «+ ₡84,500» de Tarjeta) |
| A la derecha | nada | «Por pagar» o ✓ (pagada) |
| Total y nota | «Suman ₡520,000, tu pago del mes. Es la misma lista…» | «Por pagar ₡520,000 · Pagaste ₡0» (con Tarjeta pagada: ₡380,000 y ₡140,000) |
| Tocar una fila | abre la hoja de la deuda | elige la fila para «Ya pagué»; la «›» abre la deuda |
| De más | — | botón «Ya pagué» y «Recordármelos en el calendario» |

### «El camino a casa»
| Qué | De dónde | A dónde | Cómo llega la persona ahora |
|---|---|---|---|
| Bloque «Tus deudas» y su título | Deudas | sale; sus filas pasan a ser las paradas del camino (los mismos nodos, con «Ya pagué» al deslizar) | en «Tu plan» |
| Orden de las deudas | orden en que se anotaron | orden del plan: `wiOrder()` de la app (el de ¿Y si…? «Pongo un pago extra»: primero la que nombra «Lo de más va a», después el orden del mes 1 del motor, al final las compras a cuotas); las que están en ₡0 (que `wiOrder` deja fuera) van arriba, ya caminadas | — |
| Línea chica de cada deuda «mínimo ₡55,500 · 36% · toca pagar el 5» | fila de «Tus deudas» | sale; en su lugar la línea de «Cuánto va a cada deuda» («mínimo ₡55,500 + ₡84,500 · toca pagar el 5», nodo movido) con «Este mes ₡140,000 ·» delante | **la tasa (36%, 18%, 11.5%) ya no se ve en Deudas**: está en la hoja de cada deuda (1 toque). El «cuota ₡165,000» pasa a «Este mes ₡165,000 · cuota». |
| Monto de cada deuda en «Cuánto va» (₡140,000…) | bloque de abajo | dentro de la parada, rótulo `wz5_month_l` «Este mes» + la cifra (nodo movido) | en pantalla |
| «Lo de más va a **Tarjeta**.» | «Tu plan» | sale: lo dice la parada resaltada (punto más grande con aro de su color, nombre en negrita) y su «+ ₡84,500» | en pantalla, sin palabras |
| «Terminás todo en unos 40 meses.» | «Tu plan» | al final de la línea, junto a la marca (es el mismo `#planOrder`; la app une `plan_more_to` y `plan_end_about` en un solo párrafo: se esconde solo la primera frase, no se escribe nada) | en pantalla |
| «Al mes, en total» y «Pagás…» | «Tu plan» | salen (lo mismo que en la ordenada) | — |
| Bloque «Cuánto va a cada deuda este mes» y su nota | Deudas | sale; sus cifras quedan en las paradas | la hoja `shMonth` sigue en Hoy (2 toques) |
| «Cambiar mi pago», «¿Y si…?», «Revisar mi plan paso a paso», «+ Agregar una deuda» | «Tu plan» y «Tus deudas» | un bloque aparte debajo del camino | 1 toque, igual que hoy |
| «Cuál va primero», los dos botones, «Si pagás primero…», «¿Por qué este orden?» | «Tu plan» | se quedan en «Tu plan», debajo de la marca | igual |

Plan que no termina: la app no muestra «Lo de más va a» ni «Terminás» (no hay `#planOrder`) y deja el aviso «Con ₡520,000 al mes, los intereses… así la deuda crece.». En el camino: el aviso se queda arriba, la línea va punteada entera, no hay parada resaltada y **no hay marca al final** (la casa no se promete si el plan no llega). Sin deudas: se queda como hoy (prueba «perdido»: 0 diferencias en `vacio`).

## Toques (440, día, ejemplo base; clics reales; «misma hoja» = la huella de texto de lo que abre es igual a la de la v8 de hoy) · `toques.js`

| Función | v8 de hoy | Una lista, un plan | El camino a casa | ¿misma hoja? |
|---|---|---|---|---|
| Abrir la hoja de una deuda (Tarjeta) | 1 | 1 | 1 | sí / sí |
| Lista «Cuánto va a cada deuda este mes» (la hoja de Hoy «Ver los 3 pagos del mes») | 2 | 1 | 2 | sí / sí |
| Ver cuánto va a cada deuda este mes (las cifras, en la pantalla) | 0 | 1 | 0 | sí / sí |
| Cambiar mi pago | 1 | 1 | 1 | sí / sí |
| ¿Y si…? | 1 | 1 | 1 | sí / sí |
| Revisar mi plan paso a paso | 1 | 1 | 1 | sí / sí |
| + Agregar una deuda | 1 | 1 | 1 | sí / sí |
| Ver deuda por deuda | 1 | 1 | 1 | sí / sí |
| ¿Cómo funciona esta pantalla? (el «?») | 1 | 1 | 1 | sí / sí |

misma hoja 18 de 18. El «?» recorre los mismos 3 pasos en las tres (Tu plan → A cuál le toca primero → Atajo para «Ya pagué»).

## Largo y cifras repetidas · `medir.js` → `tablas.js`

### Largo (alto total de la pantalla en px y bloques que se ven), de día

| Estado | Ancho | v8 de hoy | Una lista, un plan | El camino a casa |
|---|---|---|---|---|
| base | 440 | 1826 px · 3 (debtsBlk, planCard, splitCard) | 1421 px · 2 | 1227 px · 2 (planCard, card.rc-acciones) |
| base | 320 | 1970 px · 3 (debtsBlk, planCard, splitCard) | 1477 px · 2 | 1313 px · 2 (planCard, card.rc-acciones) |
| una | 440 | 1222 px · 2 (debtsBlk, planCard) | 1126 px · 2 | 1031 px · 2 (planCard, card.rc-acciones) |
| una | 320 | 1246 px · 2 (debtsBlk, planCard) | 1128 px · 2 | 1069 px · 2 (planCard, card.rc-acciones) |
| ocho | 440 | 3152 px · 3 (debtsBlk, planCard, splitCard) | 2260 px · 2 | 2015 px · 2 (planCard, card.rc-acciones) |
| ocho | 320 | 4000 px · 3 (debtsBlk, planCard, splitCard) | 2768 px · 2 | 2353 px · 2 (planCard, card.rc-acciones) |
| pagada | 440 | 1809 px · 3 (debtsBlk, planCard, splitCard) | 1422 px · 2 | 1209 px · 2 (planCard, card.rc-acciones) |
| pagada | 320 | 1935 px · 3 (debtsBlk, planCard, splitCard) | 1478 px · 2 | 1295 px · 2 (planCard, card.rc-acciones) |
| no-termina | 440 | 1306 px · 2 (debtsBlk, planCard) | 1306 px · 2 | 1187 px · 2 (planCard, card.rc-acciones) |
| no-termina | 320 | 1412 px · 2 (debtsBlk, planCard) | 1412 px · 2 | 1293 px · 2 (planCard, card.rc-acciones) |
| vacio | 440 | 1087 px · 3 (wizBanner, debtsBlk, planCard) | 1087 px · 3 | 1087 px · 3 (wizBanner, debtsBlk, planCard) |
| vacio | 320 | 1103 px · 3 (wizBanner, debtsBlk, planCard) | 1103 px · 3 | 1103 px · 3 (wizBanner, debtsBlk, planCard) |
| poliza | 440 | 2296 px · 3 (debtsBlk, planCard, splitCard) | 1832 px · 2 | 1625 px · 2 (planCard, card.rc-acciones) |
| poliza | 320 | 2496 px · 3 (debtsBlk, planCard, splitCard) | 1962 px · 2 | 1749 px · 2 (planCard, card.rc-acciones) |
| nieve | 440 | 2027 px · 3 (debtsBlk, planCard, splitCard) | 1652 px · 2 | 1469 px · 2 (planCard, card.rc-acciones) |
| nieve | 320 | 2247 px · 3 (debtsBlk, planCard, splitCard) | 1796 px · 2 | 1603 px · 2 (planCard, card.rc-acciones) |
| avalancha | 440 | 2045 px · 3 (debtsBlk, planCard, splitCard) | 1652 px · 2 | 1487 px · 2 (planCard, card.rc-acciones) |
| avalancha | 320 | 2263 px · 3 (debtsBlk, planCard, splitCard) | 1774 px · 2 | 1621 px · 2 (planCard, card.rc-acciones) |

Dos pantallas a 440 × 956 = 1912 px.

### Cifras repetidas en Deudas (440 de día): cuántas veces sale cada monto en la pantalla

**base** (solo las que salen más de una vez o cambian)

| Monto | v8 de hoy | Una lista, un plan | El camino a casa |
|---|---|---|---|
| ₡55,500 | 2 | 1 | 1 |
| ₡165,000 | 2 | 1 | 1 |
| ₡215,000 | 2 | 1 | 1 |
| ₡520,000 | 4 | 1 | 1 |
| ₡84,500 | 3 | 1 | 2 |
| ₡140,000 | 1 | 0 | 1 |
| **todas las cifras ₡** | 19 | 10 | 12 |

**ocho** (solo las que salen más de una vez o cambian)

| Monto | v8 de hoy | Una lista, un plan | El camino a casa |
|---|---|---|---|
| ₡9,800,000 | 2 | 1 | 1 |
| ₡42,000 | 2 | 1 | 1 |
| ₡190,000 | 2 | 1 | 1 |
| ₡98,000 | 2 | 1 | 1 |
| ₡88,000 | 2 | 1 | 1 |
| ₡36,000 | 2 | 1 | 1 |
| ₡25,000 | 2 | 1 | 1 |
| ₡61,000 | 2 | 1 | 1 |
| ₡10,424,500 | 4 | 1 | 1 |
| ₡84,500 | 3 | 1 | 2 |
| ₡109,500 | 1 | 0 | 1 |
| **todas las cifras ₡** | 35 | 21 | 23 |

**pagada** (solo las que salen más de una vez o cambian)

| Monto | v8 de hoy | Una lista, un plan | El camino a casa |
|---|---|---|---|
| ₡55,500 | 1 | 1 | 0 |
| ₡165,000 | 2 | 1 | 1 |
| ₡215,000 | 2 | 1 | 1 |
| ₡520,000 | 4 | 1 | 1 |
| ₡84,500 | 2 | 1 | 1 |
| ₡140,000 | 1 | 0 | 1 |
| **todas las cifras ₡** | 17 | 10 | 10 |

**poliza** (solo las que salen más de una vez o cambian)

| Monto | v8 de hoy | Una lista, un plan | El camino a casa |
|---|---|---|---|
| ₡385,000 | 2 | 1 | 1 |
| ₡185,000 | 2 | 1 | 1 |
| ₡95,000 | 2 | 1 | 1 |
| ₡82,000 | 2 | 1 | 1 |
| ₡1,020,000 | 4 | 1 | 1 |
| ₡273,000 | 3 | 1 | 2 |
| ₡355,000 | 1 | 0 | 1 |
| **todas las cifras ₡** | 24 | 14 | 16 |

### «No se pierde nada»: lista EXACTA de lo que sale (−) o entra (+) contra la v8 de hoy, por estado (permitidos.json; la prueba falla si cambia una sola cuenta)

<details><summary>camino|avalancha · 36 renglones</summary>

- -3 txt: ›
- -1 txt: Tus deudas
- -1 txt: Préstamo del celular
- -1 txt: cuota ₡18,000 ·
- -1 txt: 14% ·
- -1 txt: toca pagar el 6
- -2 txt: Tarjeta
- -1 txt: mínimo ₡65,000 ·
- -1 txt: 36% ·
- -1 txt: toca pagar el 14
- -1 txt: Préstamo personal
- -1 txt: cuota ₡80,000 ·
- -1 txt: 19% ·
- -1 txt: toca pagar el 22
- -2 txt: ₡260,000
- -1 txt: ₡97,000
- -1 txt: Al mes, en total
- -1 txt: Pagás
- -1 txt: al mes:
- -1 txt: más que tus pagos. Eso de más va a una sola deuda a la vez.
- -1 txt: Lo de más va a
- -1 txt: . Terminás todo en unos 19 meses.
- -1 txt: Cuánto va a cada deuda este mes
- -1 txt: Suman ₡357,000: más que tu pago del mes (₡260,000). Es lo que ya pagaste este mes más los pagos que faltan, que se pagan igual.
- -1 toca: dhist ¦ préstamo del celular cuota ₡18,000 · 14% · toca pagar el 6 ₡365,165 ›
- -1 toca: dhist ¦ tarjeta mínimo ₡65,000 · 36% · toca pagar el 14 ₡1,416,327 ›
- -1 toca: dhist ¦ préstamo personal cuota ₡80,000 · 19% · toca pagar el 22 ₡2,440,939 ›
- -1 toca: dhist ¦ préstamo del celular pagado el 6 ₡115,000 ›
- -1 toca: dhist ¦ tarjeta mínimo ₡65,000 + ₡97,000 · toca pagar el 14 ₡162,000 ›
- -1 toca: dhist ¦ préstamo personal cuota · toca pagar el 22 ₡80,000 ›
- +3 txt: Este mes
- +3 txt: ·
- +1 txt: Terminás todo en unos 19 meses.
- +1 toca: dhist ¦ tarjeta este mes ₡162,000 · mínimo ₡65,000 + ₡97,000 · toca pagar el 14 ₡1,416,327 ›
- +1 toca: dhist ¦ préstamo personal este mes ₡80,000 · cuota · toca pagar el 22 ₡2,440,939 ›
- +1 toca: dhist ¦ préstamo del celular este mes ₡115,000 · pagado el 6 ₡365,165 ›

</details>

<details><summary>camino|base · 36 renglones</summary>

- -3 txt: ›
- -1 txt: Tus deudas
- -2 txt: Tarjeta
- -1 txt: mínimo ₡55,500 ·
- -1 txt: 36% ·
- -1 txt: toca pagar el 5
- -1 txt: Préstamo Popular
- -1 txt: cuota ₡165,000 ·
- -1 txt: 18% ·
- -1 txt: toca pagar el 15
- -1 txt: Carro
- -1 txt: cuota ₡215,000 ·
- -1 txt: 11.5% ·
- -1 txt: toca pagar el 20
- -2 txt: ₡520,000
- -1 txt: ₡84,500
- -1 txt: Al mes, en total
- -1 txt: Pagás
- -1 txt: al mes:
- -1 txt: más que tus pagos. Eso de más va a una sola deuda a la vez.
- -1 txt: Lo de más va a
- -1 txt: . Terminás todo en unos 40 meses.
- -1 txt: Cuánto va a cada deuda este mes
- -1 txt: Suman ₡520,000, tu pago del mes. Es la misma lista que abrís en Hoy con «Ver los 3 pagos del mes».
- -1 toca: dhist ¦ tarjeta mínimo ₡55,500 · 36% · toca pagar el 5 ₡620,000 ›
- -1 toca: dhist ¦ préstamo popular cuota ₡165,000 · 18% · toca pagar el 15 ₡6,400,000 ›
- -1 toca: dhist ¦ carro cuota ₡215,000 · 11.5% · toca pagar el 20 ₡9,200,000 ›
- -1 toca: dhist ¦ tarjeta mínimo ₡55,500 + ₡84,500 · toca pagar el 5 ₡140,000 ›
- -1 toca: dhist ¦ préstamo popular cuota · toca pagar el 15 ₡165,000 ›
- -1 toca: dhist ¦ carro cuota · toca pagar el 20 ₡215,000 ›
- +3 txt: Este mes
- +3 txt: ·
- +1 txt: Terminás todo en unos 40 meses.
- +1 toca: dhist ¦ tarjeta este mes ₡140,000 · mínimo ₡55,500 + ₡84,500 · toca pagar el 5 ₡620,000 ›
- +1 toca: dhist ¦ préstamo popular este mes ₡165,000 · cuota · toca pagar el 15 ₡6,400,000 ›
- +1 toca: dhist ¦ carro este mes ₡215,000 · cuota · toca pagar el 20 ₡9,200,000 ›

</details>

<details><summary>camino|nieve · 36 renglones</summary>

- -3 txt: ›
- -1 txt: Tus deudas
- -2 txt: Préstamo del celular
- -1 txt: cuota ₡18,000 ·
- -1 txt: 14% ·
- -1 txt: toca pagar el 6
- -1 txt: Tarjeta
- -1 txt: mínimo ₡65,000 ·
- -1 txt: 36% ·
- -1 txt: toca pagar el 14
- -1 txt: Préstamo personal
- -1 txt: cuota ₡80,000 ·
- -1 txt: 19% ·
- -1 txt: toca pagar el 22
- -2 txt: ₡260,000
- -1 txt: ₡97,000
- -1 txt: Al mes, en total
- -1 txt: Pagás
- -1 txt: al mes:
- -1 txt: más que tus pagos. Eso de más va a una sola deuda a la vez.
- -1 txt: Lo de más va a
- -1 txt: . Terminás todo en unos 20 meses.
- -1 txt: Cuánto va a cada deuda este mes
- -1 txt: Suman ₡260,000, tu pago del mes. Es la misma lista que abrís en Hoy con «Ver los 3 pagos del mes».
- -1 toca: dhist ¦ préstamo del celular cuota ₡18,000 · 14% · toca pagar el 6 ₡365,165 ›
- -1 toca: dhist ¦ tarjeta mínimo ₡65,000 · 36% · toca pagar el 14 ₡1,416,327 ›
- -1 toca: dhist ¦ préstamo personal cuota ₡80,000 · 19% · toca pagar el 22 ₡2,440,939 ›
- -1 toca: dhist ¦ préstamo del celular pagado el 6 ₡115,000 ›
- -1 toca: dhist ¦ tarjeta mínimo · toca pagar el 14 ₡65,000 ›
- -1 toca: dhist ¦ préstamo personal cuota · toca pagar el 22 ₡80,000 ›
- +3 txt: Este mes
- +3 txt: ·
- +1 txt: Terminás todo en unos 20 meses.
- +1 toca: dhist ¦ préstamo del celular este mes ₡115,000 · pagado el 6 ₡365,165 ›
- +1 toca: dhist ¦ tarjeta este mes ₡65,000 · mínimo · toca pagar el 14 ₡1,416,327 ›
- +1 toca: dhist ¦ préstamo personal este mes ₡80,000 · cuota · toca pagar el 22 ₡2,440,939 ›

</details>

<details><summary>camino|no-termina · 1 renglones</summary>

- -1 txt: Tus deudas

</details>

<details><summary>camino|ocho · 70 renglones</summary>

- -8 txt: ›
- -1 txt: Tus deudas
- -1 txt: Préstamo para la remodelación de la casa de mi mamá
- -1 txt: cuota ₡9,800,000 ·
- -1 txt: 9% ·
- -1 txt: toca pagar el 3
- -1 txt: Tarjeta de crédito de la tienda de electrodomésticos
- -1 txt: mínimo ₡42,000 ·
- -2 txt: 36% ·
- -1 txt: toca pagar el 5
- -1 txt: Préstamo del carro que usamos para trabajar
- -1 txt: cuota ₡190,000 ·
- -1 txt: 12% ·
- -1 txt: toca pagar el 8
- -1 txt: Tarjeta oro
- -1 txt: mínimo ₡98,000 ·
- -1 txt: 34% ·
- -1 txt: toca pagar el 12
- -1 txt: Préstamo personal con la cooperativa del trabajo
- -1 txt: cuota ₡88,000 ·
- -1 txt: 19% ·
- -1 txt: toca pagar el 15
- -1 txt: Crédito de la mueblería para la sala y el comedor
- -1 txt: cuota ₡36,000 ·
- -1 txt: 30% ·
- -1 txt: toca pagar el 18
- -2 txt: Préstamo de mi hermana
- -1 txt: cuota ₡25,000 ·
- -1 txt: 0% ·
- -1 txt: toca pagar el 22
- -1 txt: Tarjeta
- -1 txt: mínimo ₡61,000 ·
- -1 txt: toca pagar el 27
- -2 txt: ₡10,424,500
- -1 txt: ₡84,500
- -1 txt: Al mes, en total
- -1 txt: Pagás
- -1 txt: al mes:
- -1 txt: más que tus pagos. Eso de más va a una sola deuda a la vez.
- -1 txt: Lo de más va a
- -1 txt: . Terminás todo en unos 226 meses.
- -1 txt: Cuánto va a cada deuda este mes
- -1 txt: Suman ₡10,424,500, tu pago del mes. Es la misma lista que abrís en Hoy con «Ver los 8 pagos del mes».
- -1 toca: dhist ¦ préstamo para la remodelación de la casa de mi mamá cuota ₡9,800,000 · 9% · toca pagar el 3 ₡1,116,220,000 ›
- -1 toca: dhist ¦ tarjeta de crédito de la tienda de electrodomésticos mínimo ₡42,000 · 36% · toca pagar el 5 ₡845,000 ›
- -1 toca: dhist ¦ préstamo del carro que usamos para trabajar cuota ₡190,000 · 12% · toca pagar el 8 ₡7,400,000 ›
- -1 toca: dhist ¦ tarjeta oro mínimo ₡98,000 · 34% · toca pagar el 12 ₡2,150,000 ›
- -1 toca: dhist ¦ préstamo personal con la cooperativa del trabajo cuota ₡88,000 · 19% · toca pagar el 15 ₡3,100,000 ›
- -1 toca: dhist ¦ crédito de la mueblería para la sala y el comedor cuota ₡36,000 · 30% · toca pagar el 18 ₡640,000 ›
- -1 toca: dhist ¦ préstamo de mi hermana cuota ₡25,000 · 0% · toca pagar el 22 ₡450,000 ›
- -1 toca: dhist ¦ tarjeta mínimo ₡61,000 · 36% · toca pagar el 27 ₡1,300,000 ›
- -1 toca: dhist ¦ préstamo para la remodelación de la casa de mi mamá cuota · toca pagar el 3 ₡9,800,000 ›
- -1 toca: dhist ¦ tarjeta de crédito de la tienda de electrodomésticos mínimo · toca pagar el 5 ₡42,000 ›
- -1 toca: dhist ¦ préstamo del carro que usamos para trabajar cuota · toca pagar el 8 ₡190,000 ›
- -1 toca: dhist ¦ tarjeta oro mínimo · toca pagar el 12 ₡98,000 ›
- -1 toca: dhist ¦ préstamo personal con la cooperativa del trabajo cuota · toca pagar el 15 ₡88,000 ›
- -1 toca: dhist ¦ crédito de la mueblería para la sala y el comedor cuota · toca pagar el 18 ₡36,000 ›
- -1 toca: dhist ¦ préstamo de mi hermana cuota ₡25,000 + ₡84,500 · toca pagar el 22 ₡109,500 ›
- -1 toca: dhist ¦ tarjeta mínimo · toca pagar el 27 ₡61,000 ›
- +8 txt: Este mes
- +8 txt: ·
- +1 txt: Terminás todo en unos 226 meses.
- +1 toca: dhist ¦ préstamo de mi hermana este mes ₡109,500 · cuota ₡25,000 + ₡84,500 · toca pagar el 22 ₡450,000 ›
- +1 toca: dhist ¦ crédito de la mueblería para la sala y el comedor este mes ₡36,000 · cuota · toca pagar el 18 ₡640,000 ›
- +1 toca: dhist ¦ tarjeta de crédito de la tienda de electrodomésticos este mes ₡42,000 · mínimo · toca pagar el 5 ₡845,000 ›
- +1 toca: dhist ¦ tarjeta este mes ₡61,000 · mínimo · toca pagar el 27 ₡1,300,000 ›
- +1 toca: dhist ¦ tarjeta oro este mes ₡98,000 · mínimo · toca pagar el 12 ₡2,150,000 ›
- +1 toca: dhist ¦ préstamo personal con la cooperativa del trabajo este mes ₡88,000 · cuota · toca pagar el 15 ₡3,100,000 ›
- +1 toca: dhist ¦ préstamo del carro que usamos para trabajar este mes ₡190,000 · cuota · toca pagar el 8 ₡7,400,000 ›
- +1 toca: dhist ¦ préstamo para la remodelación de la casa de mi mamá este mes ₡9,800,000 · cuota · toca pagar el 3 ₡1,116,220,000 ›

</details>

<details><summary>camino|pagada · 36 renglones</summary>

- -3 txt: ›
- -1 txt: Tus deudas
- -2 txt: Tarjeta
- -1 txt: mínimo ₡55,500 ·
- -1 txt: 36% ·
- -1 txt: toca pagar el 5
- -1 txt: Préstamo Popular
- -1 txt: cuota ₡165,000 ·
- -1 txt: 18% ·
- -1 txt: toca pagar el 15
- -1 txt: Carro
- -1 txt: cuota ₡215,000 ·
- -1 txt: 11.5% ·
- -1 txt: toca pagar el 20
- -2 txt: ₡520,000
- -1 txt: ₡84,500
- -1 txt: Al mes, en total
- -1 txt: Pagás
- -1 txt: al mes:
- -1 txt: más que tus pagos. Eso de más va a una sola deuda a la vez.
- -1 txt: Lo de más va a
- -1 txt: . Terminás todo en unos 40 meses.
- -1 txt: Cuánto va a cada deuda este mes
- -1 txt: Suman ₡520,000, tu pago del mes. Es la misma lista que abrís en Hoy con «Ver los 3 pagos del mes».
- -1 toca: dhist ¦ tarjeta mínimo ₡55,500 · 36% · toca pagar el 5 ₡498,600 ›
- -1 toca: dhist ¦ préstamo popular cuota ₡165,000 · 18% · toca pagar el 15 ₡6,400,000 ›
- -1 toca: dhist ¦ carro cuota ₡215,000 · 11.5% · toca pagar el 20 ₡9,200,000 ›
- -1 toca: dhist ¦ tarjeta pagado el 11 ₡140,000 ›
- -1 toca: dhist ¦ préstamo popular cuota · toca pagar el 15 ₡165,000 ›
- -1 toca: dhist ¦ carro cuota · toca pagar el 20 ₡215,000 ›
- +3 txt: Este mes
- +3 txt: ·
- +1 txt: Terminás todo en unos 40 meses.
- +1 toca: dhist ¦ tarjeta este mes ₡140,000 · pagado el 11 ₡498,600 ›
- +1 toca: dhist ¦ préstamo popular este mes ₡165,000 · cuota · toca pagar el 15 ₡6,400,000 ›
- +1 toca: dhist ¦ carro este mes ₡215,000 · cuota · toca pagar el 20 ₡9,200,000 ›

</details>

<details><summary>camino|poliza · 43 renglones</summary>

- -4 txt: ›
- -1 txt: Tus deudas
- -1 txt: Hipoteca
- -1 txt: cuota ₡385,000 ·
- -1 txt: 8.5% ·
- -1 txt: toca pagar el 1
- -1 txt: Carro
- -1 txt: cuota ₡185,000 ·
- -1 txt: 12% ·
- -1 txt: toca pagar el 15
- -1 txt: Asociación solidarista
- -1 txt: cuota ₡95,000 ·
- -1 txt: 9% ·
- -1 txt: toca pagar el 28
- -2 txt: Tarjeta
- -1 txt: mínimo ₡82,000 ·
- -1 txt: 36% ·
- -1 txt: toca pagar el 20
- -2 txt: ₡1,020,000
- -1 txt: ₡273,000
- -1 txt: Al mes, en total
- -1 txt: Pagás
- -1 txt: al mes:
- -1 txt: más que tus pagos. Eso de más va a una sola deuda a la vez.
- -1 txt: Lo de más va a
- -1 txt: . Terminás todo en unos 64 meses.
- -1 txt: Cuánto va a cada deuda este mes
- -1 txt: Suman ₡1,020,000, tu pago del mes. Es la misma lista que abrís en Hoy con «Ver los 4 pagos del mes».
- -1 toca: dhist ¦ hipoteca cuota ₡385,000 · 8.5% · toca pagar el 1 ₡38,143,526 ›
- -1 toca: dhist ¦ carro cuota ₡185,000 · 12% · toca pagar el 15 ₡6,802,081 ›
- -1 toca: dhist ¦ asociación solidarista cuota ₡95,000 · 9% · toca pagar el 28 ₡4,252,231 ›
- -1 toca: dhist ¦ tarjeta mínimo ₡82,000 · 36% · toca pagar el 20 ₡772,032 ›
- -1 toca: dhist ¦ hipoteca pagado el 1 ₡385,000 ›
- -1 toca: dhist ¦ carro cuota · toca pagar el 15 ₡185,000 ›
- -1 toca: dhist ¦ tarjeta mínimo ₡82,000 + ₡273,000 · toca pagar el 20 ₡355,000 ›
- -1 toca: dhist ¦ asociación solidarista cuota · toca pagar el 28 ₡95,000 ›
- +4 txt: Este mes
- +4 txt: ·
- +1 txt: Terminás todo en unos 64 meses.
- +1 toca: dhist ¦ tarjeta este mes ₡355,000 · mínimo ₡82,000 + ₡273,000 · toca pagar el 20 ₡772,032 ›
- +1 toca: dhist ¦ asociación solidarista este mes ₡95,000 · cuota · toca pagar el 28 ₡4,252,231 ›
- +1 toca: dhist ¦ carro este mes ₡185,000 · cuota · toca pagar el 15 ₡6,802,081 ›
- +1 toca: dhist ¦ hipoteca este mes ₡385,000 · pagado el 1 ₡38,143,526 ›

</details>

<details><summary>camino|una · 7 renglones</summary>

- -1 txt: Tus deudas
- -2 txt: ₡520,000
- -1 txt: ₡464,500
- -1 txt: Al mes, en total
- -1 txt: Pagás
- -1 txt: al mes:
- -1 txt: más que tu mínimo. Eso de más baja tu deuda más rápido.

</details>

<details><summary>camino|vacio · 0 renglones</summary>


</details>

<details><summary>orden|avalancha · 23 renglones</summary>

- -3 txt: ›
- -1 txt: Préstamo del celular
- -1 txt: Tarjeta
- -1 txt: toca pagar el 14
- -1 txt: Préstamo personal
- -1 txt: toca pagar el 22
- -2 txt: ₡260,000
- -1 txt: ₡97,000
- -1 txt: Al mes, en total
- -1 txt: Pagás
- -1 txt: al mes:
- -1 txt: más que tus pagos. Eso de más va a una sola deuda a la vez.
- -1 txt: pagado el 6
- -1 txt: ₡115,000
- -1 txt: mínimo ₡65,000 + ₡97,000 ·
- -1 txt: ₡162,000
- -1 txt: cuota ·
- -1 txt: ₡80,000
- -1 txt: Suman ₡357,000: más que tu pago del mes (₡260,000). Es lo que ya pagaste este mes más los pagos que faltan, que se pagan igual.
- -1 toca: dhist ¦ préstamo del celular pagado el 6 ₡115,000 ›
- -1 toca: dhist ¦ tarjeta mínimo ₡65,000 + ₡97,000 · toca pagar el 14 ₡162,000 ›
- -1 toca: dhist ¦ préstamo personal cuota · toca pagar el 22 ₡80,000 ›
- +1 toca: month ¦ cuánto va a cada deuda este mes

</details>

<details><summary>orden|base · 23 renglones</summary>

- -3 txt: ›
- -1 txt: Tarjeta
- -1 txt: toca pagar el 5
- -1 txt: Préstamo Popular
- -1 txt: toca pagar el 15
- -1 txt: Carro
- -1 txt: toca pagar el 20
- -2 txt: ₡520,000
- -1 txt: ₡84,500
- -1 txt: Al mes, en total
- -1 txt: Pagás
- -1 txt: al mes:
- -1 txt: más que tus pagos. Eso de más va a una sola deuda a la vez.
- -1 txt: mínimo ₡55,500 + ₡84,500 ·
- -1 txt: ₡140,000
- -2 txt: cuota ·
- -1 txt: ₡165,000
- -1 txt: ₡215,000
- -1 txt: Suman ₡520,000, tu pago del mes. Es la misma lista que abrís en Hoy con «Ver los 3 pagos del mes».
- -1 toca: dhist ¦ tarjeta mínimo ₡55,500 + ₡84,500 · toca pagar el 5 ₡140,000 ›
- -1 toca: dhist ¦ préstamo popular cuota · toca pagar el 15 ₡165,000 ›
- -1 toca: dhist ¦ carro cuota · toca pagar el 20 ₡215,000 ›
- +1 toca: month ¦ cuánto va a cada deuda este mes

</details>

<details><summary>orden|nieve · 23 renglones</summary>

- -3 txt: ›
- -1 txt: Préstamo del celular
- -1 txt: Tarjeta
- -1 txt: toca pagar el 14
- -1 txt: Préstamo personal
- -1 txt: toca pagar el 22
- -2 txt: ₡260,000
- -1 txt: ₡97,000
- -1 txt: Al mes, en total
- -1 txt: Pagás
- -1 txt: al mes:
- -1 txt: más que tus pagos. Eso de más va a una sola deuda a la vez.
- -1 txt: pagado el 6
- -1 txt: ₡115,000
- -1 txt: mínimo ·
- -1 txt: ₡65,000
- -1 txt: cuota ·
- -1 txt: ₡80,000
- -1 txt: Suman ₡260,000, tu pago del mes. Es la misma lista que abrís en Hoy con «Ver los 3 pagos del mes».
- -1 toca: dhist ¦ préstamo del celular pagado el 6 ₡115,000 ›
- -1 toca: dhist ¦ tarjeta mínimo · toca pagar el 14 ₡65,000 ›
- -1 toca: dhist ¦ préstamo personal cuota · toca pagar el 22 ₡80,000 ›
- +1 toca: month ¦ cuánto va a cada deuda este mes

</details>

<details><summary>orden|no-termina · 0 renglones</summary>


</details>

<details><summary>orden|ocho · 44 renglones</summary>

- -8 txt: ›
- -1 txt: Préstamo para la remodelación de la casa de mi mamá
- -1 txt: toca pagar el 3
- -1 txt: Tarjeta de crédito de la tienda de electrodomésticos
- -1 txt: toca pagar el 5
- -1 txt: Préstamo del carro que usamos para trabajar
- -1 txt: toca pagar el 8
- -1 txt: Tarjeta oro
- -1 txt: toca pagar el 12
- -1 txt: Préstamo personal con la cooperativa del trabajo
- -1 txt: toca pagar el 15
- -1 txt: Crédito de la mueblería para la sala y el comedor
- -1 txt: toca pagar el 18
- -1 txt: Préstamo de mi hermana
- -1 txt: toca pagar el 22
- -1 txt: Tarjeta
- -1 txt: toca pagar el 27
- -2 txt: ₡10,424,500
- -1 txt: ₡84,500
- -1 txt: Al mes, en total
- -1 txt: Pagás
- -1 txt: al mes:
- -1 txt: más que tus pagos. Eso de más va a una sola deuda a la vez.
- -4 txt: cuota ·
- -1 txt: ₡9,800,000
- -3 txt: mínimo ·
- -1 txt: ₡42,000
- -1 txt: ₡190,000
- -1 txt: ₡98,000
- -1 txt: ₡88,000
- -1 txt: ₡36,000
- -1 txt: cuota ₡25,000 + ₡84,500 ·
- -1 txt: ₡109,500
- -1 txt: ₡61,000
- -1 txt: Suman ₡10,424,500, tu pago del mes. Es la misma lista que abrís en Hoy con «Ver los 8 pagos del mes».
- -1 toca: dhist ¦ préstamo para la remodelación de la casa de mi mamá cuota · toca pagar el 3 ₡9,800,000 ›
- -1 toca: dhist ¦ tarjeta de crédito de la tienda de electrodomésticos mínimo · toca pagar el 5 ₡42,000 ›
- -1 toca: dhist ¦ préstamo del carro que usamos para trabajar cuota · toca pagar el 8 ₡190,000 ›
- -1 toca: dhist ¦ tarjeta oro mínimo · toca pagar el 12 ₡98,000 ›
- -1 toca: dhist ¦ préstamo personal con la cooperativa del trabajo cuota · toca pagar el 15 ₡88,000 ›
- -1 toca: dhist ¦ crédito de la mueblería para la sala y el comedor cuota · toca pagar el 18 ₡36,000 ›
- -1 toca: dhist ¦ préstamo de mi hermana cuota ₡25,000 + ₡84,500 · toca pagar el 22 ₡109,500 ›
- -1 toca: dhist ¦ tarjeta mínimo · toca pagar el 27 ₡61,000 ›
- +1 toca: month ¦ cuánto va a cada deuda este mes

</details>

<details><summary>orden|pagada · 22 renglones</summary>

- -3 txt: ›
- -1 txt: Tarjeta
- -1 txt: Préstamo Popular
- -1 txt: toca pagar el 15
- -1 txt: Carro
- -1 txt: toca pagar el 20
- -2 txt: ₡520,000
- -1 txt: ₡84,500
- -1 txt: Al mes, en total
- -1 txt: Pagás
- -1 txt: al mes:
- -1 txt: más que tus pagos. Eso de más va a una sola deuda a la vez.
- -1 txt: pagado el 11
- -1 txt: ₡140,000
- -2 txt: cuota ·
- -1 txt: ₡165,000
- -1 txt: ₡215,000
- -1 txt: Suman ₡520,000, tu pago del mes. Es la misma lista que abrís en Hoy con «Ver los 3 pagos del mes».
- -1 toca: dhist ¦ tarjeta pagado el 11 ₡140,000 ›
- -1 toca: dhist ¦ préstamo popular cuota · toca pagar el 15 ₡165,000 ›
- -1 toca: dhist ¦ carro cuota · toca pagar el 20 ₡215,000 ›
- +1 toca: month ¦ cuánto va a cada deuda este mes

</details>

<details><summary>orden|poliza · 27 renglones</summary>

- -4 txt: ›
- -1 txt: Hipoteca
- -1 txt: Carro
- -1 txt: toca pagar el 15
- -1 txt: Asociación solidarista
- -1 txt: toca pagar el 28
- -1 txt: Tarjeta
- -1 txt: toca pagar el 20
- -2 txt: ₡1,020,000
- -1 txt: ₡273,000
- -1 txt: Al mes, en total
- -1 txt: Pagás
- -1 txt: al mes:
- -1 txt: más que tus pagos. Eso de más va a una sola deuda a la vez.
- -1 txt: pagado el 1
- -1 txt: ₡385,000
- -2 txt: cuota ·
- -1 txt: ₡185,000
- -1 txt: mínimo ₡82,000 + ₡273,000 ·
- -1 txt: ₡355,000
- -1 txt: ₡95,000
- -1 txt: Suman ₡1,020,000, tu pago del mes. Es la misma lista que abrís en Hoy con «Ver los 4 pagos del mes».
- -1 toca: dhist ¦ hipoteca pagado el 1 ₡385,000 ›
- -1 toca: dhist ¦ carro cuota · toca pagar el 15 ₡185,000 ›
- -1 toca: dhist ¦ tarjeta mínimo ₡82,000 + ₡273,000 · toca pagar el 20 ₡355,000 ›
- -1 toca: dhist ¦ asociación solidarista cuota · toca pagar el 28 ₡95,000 ›
- +1 toca: month ¦ cuánto va a cada deuda este mes

</details>

<details><summary>orden|una · 6 renglones</summary>

- -2 txt: ₡520,000
- -1 txt: ₡464,500
- -1 txt: Al mes, en total
- -1 txt: Pagás
- -1 txt: al mes:
- -1 txt: más que tu mínimo. Eso de más baja tu deuda más rápido.

</details>

<details><summary>orden|vacio · 0 renglones</summary>


</details>


## Inventario de cifras repetidas entre pestañas · `repetidos.js` (v8 de hoy, base, 440 de día)

Tabla completa (con y sin PRO) en `datos/repetidos.md`. Lo que sale, revisado a mano (los «4 meses» y «2 meses» de Progreso son pedazos de «2 años y 4 meses» y de las marcas del ahorro: no cuentan):

**Mismo número con dos nombres**
- ₡41,292: Hoy «Hasta tu día de pago» · Tu plata «Lo que te queda» (dos veces en Tu plata).
- ₡520,000: Deudas «al mes, a tus deudas», «Al mes, en total», «Suman ₡520,000, tu pago del mes» · Tu plata «Tus deudas · Por pagar». Con las dos propuestas queda una vez en Deudas, más la de Tu plata.
- ₡140,000: Hoy «Tu próximo pago» (Tarjeta) · Deudas fila de Tarjeta en «Cuánto va a cada deuda» (en el camino, «Este mes ₡140,000»; en «Una lista», ya no sale en Deudas).
- ₡84,500: Deudas «Lo de más» · y el «+ ₡84,500» de Tarjeta (el camino deja las dos; la ordenada deja solo «Lo de más»).
- ₡800,000: Tu plata «Lo básico hasta tu día de pago … de ₡800,000» · «Lo básico −₡800,000» (con PRO, además «Lo básico al mes»).
- ₡28,708: Tu plata «Gastos del año» · «Apartá al mes».
- Con PRO: ₡80,000 es a la vez «Familia y salud» y «Gustitos» (dos grupos con el mismo monto, no es repetición).

**Mismo nombre con dos significados**
- «Hasta tu día de pago»: en Hoy es plata (₡41,292); en Tu plata son días (13 días).
- «Tu plan»: en Deudas es el pago al mes (₡520,000); el paso 1 del «?» lo explica como «Cuánto pagás al mes, si seguís así»; en Progreso «Tu lista» es el orden y las fechas. (No es cifra; lo anoto porque el camino también se llama «Tu plan».)

**Cifras de Deudas que también salen en otra pestaña**: v8 de hoy ₡520,000 y ₡140,000 · «Una lista» ₡520,000 · «El camino» ₡520,000 y ₡140,000.

## Pruebas y sabotajes

`medir.js` (9 anchos × día y noche × 9 estados × 2 propuestas = 324 casos; la v8 de hoy se mide en el mismo estado como referencia), `toques.js`, `cuadros.js`. Cada regla se vio fallar con un sabotaje que solo se pone en las propuestas (`html[data-reac] …`), a 440, estado base:

| Sabotaje | Qué imprimió |
|---|---|
| FALLA=1 `#planCard` 60 px más ancho | `fuera 0 de 4` («se desliza a los lados: 480 px», `section#planCard … 20…480`), salida 1 |
| FALLA=2 la cifra de «Tu plan» en una caja de 40 px | `cortado 0 de 4` («div.big «₡520,000» ancho 40<140»), salida 1 |
| FALLA=3 la cifra de «Tu plan» con −22 px abajo | `encimado 2 de 4` (««₡520,000» / «al mes, a tus deudas»»; solo en «Una lista»: en el camino esa cifra va en un renglón con su rótulo al lado y no pisa nada), salida 1. Antes de este sabotaje la regla no lo veía (`espacio-lib` no mide texto contra texto): se agregó la prueba «texto encima de texto». |
| FALLA=4 filas de acción de 30 px | `toque 0 de 4` («button.btn.soft «Cambiar mi pago» 360.0×30.0»…), salida 1 |
| FALLA=5 «al mes, a tus deudas» en #C9C9C9 | `contraste 2 de 4` (««al mes, a tus deudas» 1.31 (mín 4.5)» de día; de noche ese gris sí pasa), salida 1 |
| FALLA=6 «¿Y si…?» escondido | `perdido 0 de 4` («txt: ¿Y si…?: esperado 0, hay -1», «toca: whatif…»), salida 1. La primera versión del sabotaje lo escondía también en la v8 de referencia y no fallaba: se corrigió el sabotaje, no la regla. |
| FALLA=7 la fila «Cuánto va…» abre el historial de pagos | `misma hoja 16 de 18` («NO LLEGA…», «cifras: » vacío), salida 1 |
| FALLA=8 la línea dura 900 ms y anima en cada render | `movimiento 0 de 3` (también «reducir»: el sabotaje va con `!important` fuera de la consulta de «reducir movimiento»), salida 1 |

Medida de la línea punteada (gráficos): la primera pasada daba 1,49:1 en algunos tramos. Se miró la captura ampliada (`ocho`, 390, día): las rayas son índigo lleno; la muestra caía en el borde de un hueco. Se cambió la muestra a un período entero de raya y hueco (±8 px). Con eso, 54 de 54. Es un cambio en cómo se mide, no en el diseño: decilo si no convence.

«Ya venía así» en la v8 de hoy (espacio-lib): en los estados con «Cuál va primero», la frase «Si pagás primero la más cara…» queda a 3–4 px del botón. En las dos propuestas se corrige a 12 px (`reac.css`, última regla).

## Texto nuevo propuesto
Ninguna frase nueva en la maqueta. Dos cosas que Wil tiene que ver:
- «Este mes ₡140,000 ·» en cada parada del camino junta el rótulo que ya existe `wz5_month_l` («Este mes» / «This month») con la cifra de la fila de «Cuánto va». No es frase nueva, pero es un pedazo armado (regla 7). Si se aprueba, conviene una clave propia, p. ej. `rc_month_amt: «Este mes {amount}» / «This month {amount}»`.
- Para plegar el camino con muchas deudas (abajo) haría falta una frase nueva, p. ej. «Ver las otras {n}» / «See the other {n}». **No está en la maqueta**; es solo propuesta.

## Ocho deudas: alto del camino
A 440 el camino con 8 deudas mide lo que dice la tabla de largo (más de dos pantallas = 1912 px). Propuesta (no construida): mostrar hasta la parada resaltada y las dos siguientes; el resto, plegado en una fila «Ver las otras {n} ›» que abre el camino entero en el mismo lugar; la línea sigue punteada por debajo de la fila plegada hasta la marca. Necesita la frase de arriba.

## Dudas
- El camino usa `wiOrder()` (orden de ¿Y si…?, primero la que recibe lo de más). «Tu lista» de Progreso usa otro orden (`tlData`: la que termina antes primero). Con el ejemplo «base» coinciden (Tarjeta, Préstamo Popular, Carro), pero pueden no coincidir: dos pantallas con «el orden de tu plan» distinto. No lo medí en todos los estados.
- El «?» de Deudas, paso 2 «A cuál le toca primero», en el camino ilumina `#planOrder`, que ahora solo dice «Terminás todo en unos 40 meses.»: el consejo habla del orden y el marco cae sobre la frase del final. Arreglarlo es cambiar a dónde apunta el recorrido (código de la app), no se hizo.
- La parada resaltada no tiene palabras: la dicen el punto más grande con su aro, el nombre en negrita y el «+ ₡84,500» de su línea. Puede no leerse como «aquí va lo de más» para alguien sin educación financiera. Probar con personas.
- Con la resaltada de primera (ejemplo base) la línea va punteada entera: «lo llena» solo se ve cuando hay deudas ya en ₡0 arriba (ejemplo con póliza). Lo hice como dice el encargo; visualmente la parte llena casi nunca aparece.
- El fundido entre pestañas de la v8 corre al mismo tiempo que la línea; los cuadros lo dejan terminar antes para ver solo la línea.

## No comprobado en
iPhone, Safari (en especial `overflow-x:clip` en la fila que se desliza —Safari 16 o más—, `:has()` para el largo de cada tramo —Safari 15.4 o más—, y el gesto de deslizar «Ya pagué» dentro del camino), lector de pantalla (la línea y la marca van `aria-hidden`; el orden de lectura es el del camino), inglés más allá de una captura a 440 (`capturas/*-EN.png`), con PRO en Deudas (Deudas no cambia con PRO), compras a cuotas en el camino (el ejemplo `cuotas` trae marcas y no se usó: el grupo «Tus cuotas» va dentro del camino, después de las paradas, sin punto; no se miró).
