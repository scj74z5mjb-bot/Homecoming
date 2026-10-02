# 02-hoy · Crítico (app en inglés, v7.49)

Relojes fijos (America/Costa_Rica): **2026-09-30 10:00**, **2026-10-02 10:00** y **2026-11-02 10:00** (este último con `clock.set_system_time` y recarga). Chromium 1194, `locale=en-US`, 390 y 320 px, día y noche. Entrada siempre por la interfaz: bienvenida → «English» → «Explore with sample data». Scripts `crit/c1.py`…`crit/c5.py`, salidas `crit/c*.json`, capturas `crit/shots/`. Sin errores de consola en ningún script.

## Lo que el tester no miró y probé
1. Dólares con montos enormes en el centro del anillo y en Today (hueco que él mismo declaró).
2. El paso «Your payment does not cover the interest» (hueco declarado): texto, adónde lleva.
3. Centavos que quedan en una deuda en dólares, y el mes siguiente.
4. Quitar todas las deudas desde Debts y volver a Today.
5. Tocar Tema, Ajustes y atrás en medio del recorrido.
6. Salario en 0 (estado inyectado).

## Hallazgos nuevos

### 02-hoy-C1 · media · CONFIRMADO — En dólares, una deuda con $0.30 queda viva para siempre y se muestra como «$0»
- **Repro:** $; Visa $500, Car loan $8,000 (2026-10-02). «I paid» en Visa → «Total amount paid» `499.70`. La vista previa dice `$500 comes off Visa. That is 36 hours home.` Queda `Visa 0.3` en el estado.
- **Qué se ve:** en Debts, `Across 2 debts`; en «What you owe, debt by debt», `Visa · less than 1% of what you owe · … · 0 h of work · $0`, al lado de `Car loan · 100% of what you owe` (100 % + «less than 1%»), y el anillo dibuja una tajada naranja de 1,5 % para Visa. El 2026-11-02 Visa ya no aparece en «This month's payments» (el reparto da 0), así que no hay botón para cerrarla; solo «Extra money came in» con 0.30, que nadie va a adivinar.
- **Consecuencia:** el logro `debt1` exige `balance<=0` (línea 1732) y el `debtall` igual: la persona pagó la tarjeta, la app le dijo «$500 comes off», pero nunca recibe «primera deuda en cero» y la deuda fantasma sigue en la lista y en el anillo.
- **Evidencia:** `crit/c4.json` (`K_prev`, `K_bal`, `K_ring`), `crit/c5.json` (`oct_bal`, `nov_mp`), `crit/shots/K-ring.png`.
- **Dónde:** `payConfirm` línea 1542 (resta exacta, `cents()`), `money()` línea 1166 (redondea a entero), `shTotal` línea 1355 (vivas = `balance>.005`).
- **No está en R\*** ni en 09-numeros-fechas (T2–T6 hablan de mínimos, metas y sumas, no de saldo residual).
- **Arreglo:** al anotar un pago o un extra, si lo que queda es menor que la unidad que se muestra (menos de 1 en la moneda), dejar el saldo en 0 y contar esos centavos como pagados; o que «vivas» sea `balance>=0.5`. Cambia comportamiento: lo decide Wilmer.

### 02-hoy-C2 · baja · CONFIRMADO — Sin deudas, Today dice «Nothing else to do» y a la vez pide «Build your plan»
- **Repro:** ejemplo en inglés, 2026-09-30 → Debts → quitar las tres deudas con «Remove from my plan» (confirmación real) → Today.
- **Qué se ve:** `Everything for this month is paid` / `₡305,000 in total. Nothing else to do until payday on the 24th.` y, dos tarjetas abajo, `Your next steps · 3 of 4 done · 01 Build your plan`. La tarjeta de horas dice `0 h` / `₡0 · at ₡8,382 an hour`. Si además no hay pagos del mes, dice `₡0 in total.` y la tarjeta «This month's payments» queda solo con el título y «Remind me in my calendar» (que ofrece recordatorios de deudas que no existen).
- **Evidencia:** `crit/c4.json` (`N_today`), `crit/c1.json` (`C2_today`), `crit/shots/N-nodebts-ui.png`, `crit/shots/C2-nodebts.png`.
- **Dónde:** `vToday` línea 1350 (`focus_done_b` sin condición de deudas), `stepsList` línea 1581 (`needsPlan()` con 0 deudas).
- **Arreglo:** sin deudas vivas, la tarjeta de arriba no debería decir «Nothing else to do»; y cuando todas llegaron a cero después de pagar, sería el momento de celebrar («You are debt-free»). Texto y comportamiento nuevos: lo decide Wilmer.

### 02-hoy-C3 · baja · CONFIRMADO — Tocar Ajustes (o atrás) en el paso 2 del recorrido lo da por terminado para siempre
- **Repro:** primera entrada con ejemplo → recorrido `2 of 4` → tocar el engranaje (el encabezado sigue a mano durante el recorrido, a propósito). El recorrido se cierra y queda `S.toured=true`: los pasos 3 y 4 no se vuelven a ofrecer. Con el botón atrás del navegador pasa lo mismo. Tocar Tema, en cambio, lo deja seguir (`2 of 4`, ventana en su lugar).
- **Evidencia:** `crit/c4.json` (`T1_after_settings`, `T3_after_theme`, `T3_after_back_state`), `crit/shots/T-settings-during-tour.png`.
- **Dónde:** abrir la hoja de Ajustes o volver atrás cierra el recorrido con `endTour()`, y `endTour` (línea 1491) pone `toured=true` sin distinguir «Done»/«Skip» de una interrupción.
- **Nota:** queda «How does this screen work?» para repetirlo, así que es menor. Que una interrupción cuente como visto es decisión de producto: lo decide Wilmer.

### 02-hoy-C4 · baja · PLAUSIBLE — Con salario 0, la deuda en horas dice «0 h»
- **Repro (estado inyectado):** `S.salary=0` → Today: `YOUR DEBT IN HOURS OF YOUR LIFE · 0 h · ₡16,220,000 · at ₡0 an hour`, `Already back home 0 h`, y `Short by ₡1,408,708`.
- **Por qué PLAUSIBLE:** la interfaz no deja guardar 0 (R8-07); no verifiqué si un archivo o el otro teléfono lo pueden traer (`okShared` acepta números; R1-02 trata `null`, no `0`). Si llega, el número principal de la app dice que la deuda no cuesta ninguna hora.
- **Evidencia:** `crit/c1.json` (`D_today`), `crit/shots/D-salary0.png`.
- **Arreglo:** con `hourly()<=0`, mostrar «—» o pedir el salario en vez de «0 h». Cambia lo que se ve: Wilmer.

## Revisado sin defecto (lo que el tester no había mirado)
- **Centro del anillo con montos grandes:** `$47,901,123` a 14 px mide 75 de los 106 px del hueco; `₡3,679,011,233` a 12 px mide 82. A 320 y 390, noche: nada se sale. Today con `1,841,532 h` y `438,944 h` a 320 px: sin desborde.
- **«Your payment does not cover the interest»:** sale primero, dice `This way the debt grows. See your plan.` y lleva a Debts, donde está la explicación. Por la interfaz el pago nunca queda debajo de los mínimos (`budget-save` y `debtSave` lo suben a `mins()`), así que la lista del mes y «Until payday» cuadran; con intereses mayores que los mínimos el paso es cierto.
- **Agregar una deuda desde Debts:** el pago sube solo a los mínimos (₡520,000 → ₡555,500) y «Until payday» baja de ₡41,292 a ₡5,792 sin aviso en Today; eso es la decisión pendiente de CLAUDE.md («qué pasa con lo de más al agregar una deuda»), no lo cuento como hallazgo.
- **Tema durante el recorrido:** sigue en el mismo paso y la ventana queda donde va.

## Qué le faltó al tester
- Casos borde de estado: sin deudas, deuda con centavos, salario 0, montos enormes.
- Interrupciones del recorrido (Ajustes, atrás) y el mes siguiente con el reloj movido.
- El paso «does not cover the interest» y la moneda $ más allá de los ordinales.

## Cómo llegué aquí
- **Qué supuse:** que un angloparlante en Costa Rica usa dólares con centavos, y que paga lo que dice el estado de cuenta, no el saldo que anotó; por eso C1 me parece lo más probable de todo esto.
- **Qué pesé más:** lo que reproduje por la interfaz (C1, C2, C3). C4 lo marco PLAUSIBLE porque solo lo logré inyectando el estado.
- **Dudas:** C1 depende de si Wilmer quiere centavos en pantalla o no (se cruza con 09-numeros-fechas-T2); el arreglo que propongo sirve en los dos casos. C3 puede ser a propósito.
- **Sesgos:** busqué a propósito estados raros; una persona nueva quizá no llegue a quitar todas sus deudas (C2), aunque quien termina de pagar sí llega a algo parecido.
