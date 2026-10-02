# 04 · Tu plata (Money) en inglés — síntesis y verificación

Versión revisada: v7.49. Reloj fijo: 2026-09-29, 2026-10-21, 2026-11-12 y 2026-09-30, 10:00 hora de Costa Rica.
Lo que corrí yo: `sint/s1.py` → `sint/s1.json`, capturas `sint/tip.png`, `sint/yv_oct.png`, `sint/use_abc.png`. Sin errores de consola.

## Lo que reproduje yo

- **C1 (media): CONFIRMADO.** Con los datos de ejemplo y sin ningún pago anotado hoy (`justPaid=false`, cero pagos con la fecha del día), el consejo de Money dice:
  - 29/9: «Celebrate this payment. No need to spend: a deep breath is enough.»
  - 21/10: «You just made a payment. That is taking care of yourself, even if it does not feel like it.»
  - 12/11: «You moved forward today. Now you can take a break from thinking about money.»
  La causa está en `moneyTop` (l.1395): usa `tipOfDay()` sin filtrar. En Hoy esas frases solo salen después de un pago (l.1295; spec l.81). No está en ninguna R*. En español pasa lo mismo porque son las mismas claves.
- **T1: CONFIRMADO, pero lo bajo a baja.** El 30/9, «Due in October: 1 month to go.» sale junto a «you need ₡60,000 a month until October» (₡120,000 ÷ 2). Diciembre: «3 months to go» con ₡52,500 (÷ 4). Noviembre: «2 months to go» con ₡30,000 (÷ 3). El código divide entre `left+1` (l.1843). El adversario tiene razón: el spec 6e8 pide esas frases y en español sale igual (además, «faltan 1 mes» en español, que es de otra área). Es un texto que confunde y lo decide Wilmer. No es un error del inglés.
- **T5: CONFIRMADO, es parte de R8-07.** En «I used», anoto 99999999 y guardo; después anoto «abc» y guardo, y sigue el error anterior: «You can't use more than you have saved (₡1,800,000).». El saldo queda igual (1,800,000). La línea es la misma que nombra R8-07. No lo cuento como nuevo: hay que agregarlo como paso de prueba de R8-07.

## Lo que no corrí (me apoyo en lo que midieron otros)

- T2, T3 y T4: el tester y el adversario coinciden y los dos los reprodujeron. T3 y T4 pasan igual en español. Quedan CONFIRMADO. De T2 saco dos puntos que no son errores: «what you can» en minúscula (en español es igual) y la línea semanal repetida.
- T6: el tester y el adversario no coinciden. Yo miré el diccionario: tip02 y tip13 sí explican el aguinaldo, así que «nunca se explica» es falso. La tarjeta, en cambio, no lo explica. Queda PLAUSIBLE: es criterio y nadie lo probó con personas.
- C2 a C5: el crítico guardó el JSON y las capturas (`crit/c1a.json`, `crit/c5.json`, `crit/sal_hint.png`). Leí c1a.json: «₡0 to —» sale tal cual. C2, C3 y C4 quedan CONFIRMADO. C5 es juicio de diseño y queda PLAUSIBLE.

## Tabla final

| id | qué pasa | sev. | estado | dónde | arreglo | Wilmer |
|---|---|---|---|---|---|---|
| C1 | Money felicita por un pago que no hiciste (tip14/36/48) | media | CONFIRMADO (lo corrí yo) | moneyTop l.1395, tipOfDay l.1299 | En Money, saltar las frases de «después de pagar», o mostrarlas solo si hubo un pago hoy | sí |
| T1 | «1 month to go» junto a «₡60,000 a month» para ₡120,000 | baja | CONFIRMADO (lo corrí yo) | shYearlyView l.1843–1848, yv_due/yv_start | Decir cuántos apartados son («this month and next») o dividir entre `left`; es ES y EN a la vez, spec 6e8 | sí |
| C2 | Aguinaldo: «₡0 to —» sin deudas; «₡0 to your savings» sin lo básico | baja | CONFIRMADO | agui_plan l.1402–1403 | Frase sin deudas; sin lo básico, pedir que se anote; textos nuevos ES/EN | sí |
| C3 | «paid every two weeks, add both» en inglés quiere decir 26 pagos al año, no la quincena | baja | CONFIRMADO | sal_hint l.1867 | «If you are paid twice a month, add both.» | sí |
| C4 | «a pocket at your bank» es un calco de «bolsillo» | baja | CONFIRMADO | mn_o_fund_s | «In a separate savings account, or a savings space in your bank's app.» | sí |
| T2 | Frases calcadas: «Its details», «Set aside a month», mn_week, «we tell you», «20 December», tip12 | baja | CONFIRMADO | dv_data, yv_monthly, mn_week, yearly_empty, agui_sub, tip12 | «Details», «Set aside each month», «for anything outside your essentials», «we'll tell you», «December 20» | sí |
| T3 | La sugerencia del aguinaldo no cambia mientras escribís (solo al salir del campo) | baja | CONFIRMADO | #agui, l.2080 (solo `change`) | Escuchar `input` y actualizar solo esa línea | sí |
| T4 | En dólares con centavos, el ahorro no cuadra por $1 ($1,235 → $1,500 dice «$266 more») | baja | CONFIRMADO | vSavings l.1402 (`Math.ceil`) | Restar los valores redondeados que se muestran; sumarlo a R1-03 | no |
| T5 | «I used» con texto inválido deja a la vista el error anterior | baja | CONFIRMADO (lo corrí yo); duplicado de R8-07 | fund-save l.2072 | Va dentro del arreglo de R8-07 | sí |
| C5 | Con «Short by», la lista y el ahorro siguen como si alcanzara | baja | PLAUSIBLE | #payOrder, #fundCard | Una línea que diga que este mes no alcanza todo y que empiece por arriba | sí |
| T6 | La tarjeta del aguinaldo no dice qué es (los consejos sí lo explican) | baja | PLAUSIBLE | agui_t, agui_sub | «Your aguinaldo (the December bonus)» | sí |

Nota fuera del área: en español sale «faltan 1 mes» (plural con 1). Lo encontró el adversario. Es del área de español.

## Cómo llegué aquí

- **Qué supuse:** que cargar el ejemplo con `loadDemo('base')` desde la consola da el mismo estado que el botón de Ajustes. Así lo hicieron el crítico y el tester. Para C1 no usé la interfaz de Ajustes.
- **Qué pesé más:** reproduje la única media (C1) y los tres puntos donde el tester y el adversario no coincidían (T1, T5 y, leyendo el diccionario, T6). Si los dos coincidían y los dos lo habían medido, no lo repetí.
- **Dónde tengo dudas:** en la severidad de C1. Es una frase de ánimo y no toca la plata, pero felicita por algo que no pasó, y el público sin educación financiera puede creer que la app registró un pago. Por eso la dejo en media. T1 lo bajé porque el spec lo pide así; el que decide si confunde es Wilmer.
- **Sesgos:** leo el inglés como hablante no nativo con criterio de manual de estilo. C3 y C4 tienen base, pero el tono de T2 lo tendría que confirmar una persona nativa. Además, tiendo a darle la razón al adversario cuando cita el spec.
