# 08-textos-ingles · Síntesis y verificación (v7.49, commit 3e01769)

Reloj fijo: **30-09-2026 10:00** (`page.clock.install`). Chromium 1194, locale en-US, 390×844. Scripts propios: `en/08-textos-ingles/sin/v.py` (→ `v.json`, capturas `welcome.png`, `base_progress.png`, `c2_pound.png`, `c4_debts.png`) y `sin/v2.py`. Cero errores de consola. No toqué el repo.

Revisé los títulos de R1–R10 para no repetir: C1 no está en R6 (R6 dice que «colón» en inglés es correcto, y lo es con ₡; con $ no). C4 no está en R1 (R1 buscó NaN con todo pagado, no leyó los textos). T5 se relaciona con R6-02 pero no es lo mismo.

## Tabla final

| id | título | sev. | estado | lo corrí yo | Wilmer |
|---|---|---|---|---|---|
| C2 | Con €, £ o MX$, «I don't know it» usa 36.48 % y cita «the maximum the law allows in Costa Rica» | media | CONFIRMADO | sí (`capRate()`=36.48 con £; texto en pantalla, `c2_pound.png`) | sí |
| C3 | Bienvenida: «Your financial entries stay on this phone.» contradice el respaldo de la misma pantalla | media | CONFIRMADO | sí (`welcome.png`) | sí |
| C1 | Con $ (u otra moneda) dice «Every colón…», «interest per colón», ejemplos con ₡ | media | CONFIRMADO | sí (Progress y hojas de avalancha y bola de nieve con $) | sí |
| C4 | Todo pagado: «Across 3 debts», «₡520,000 more than the minimums… one debt at a time», «ATTACK ORDER»; sin deudas «Across 0 debts.» | media | CONFIRMADO | sí (`c4_debts.png`) | sí |
| T6 | Frases literales en inglés (lo peor: «How much reaches you each month?», «never finishes going down», «Lowered the debt», «tick “I don't know it”», «Other 3», «Attack order») | media | CONFIRMADO | parcial: «ATTACK ORDER» en pantalla; los demás con `t()` en la app | sí |
| T1 | Palabras solo de Costa Rica: «Marchamo, Riteve» sin traducir en Hoy (y en «yearly_empty» sí: «Car tax, inspection»); «Your aguinaldo» sin explicar | baja (antes media) | CONFIRMADO | sí | sí |
| T9+C5 | «It arrives by 20 December.»: único día-antes-de-mes, y sigue en futuro después del 20/12 | baja | CONFIRMADO (formato yo; la fecha pasada la midió el crítico en 11 fechas) | sí el texto | sí |
| T3 | «Two months in a row.» no dice de qué; «Every debt paid within a month.» ambiguo. Lo de los stickers «1 MONTH» repetidos se descarta | baja (antes media) | CONFIRMADO en parte | sí | sí |
| T2 | «Your jar toward A month of your life» (mayúscula a mitad de frase; igual en ES) | baja (antes media) | CONFIRMADO | sí | sí |
| T4 | «about 1 more months at the end.» | baja | CONFIRMADO | sí (¿Y si…? gasto sorpresa 1,950,000) | no |
| T7 | «Milestones» y debajo «Every achievement sticks a sticker» | baja | CONFIRMADO | sí | sí |
| T8 | «Your plan built» | baja | CONFIRMADO | sí (lista y aviso) | sí |
| T5 | «All my debts reaches zero…» (igual en ES; ligado a R6-02) | baja | CONFIRMADO por tester y adversario | no | sí |
| T10 | «Add your basic expenses and we tell you…» vs «essentials»/«we will tell you» | baja | CONFIRMADO en el diccionario | no (solo claves) | sí |
| T11 | «What would you like me to call you? … so we can say hi.» | baja | CONFIRMADO en el diccionario | no (solo claves) | sí |
| C6 | «Remove the other phones» se confirma con «Create new key» (igual en ES) | baja | CONFIRMADO | solo `t()`; el flujo lo corrió el crítico | sí |
| T12 | Stickers de Astra en español con la app en inglés | — | DESCARTADO | leí spec 6i | no |

## Razones de lo que cambié
- **T1 a baja:** CIC sí se explica («CIC credit report»). El público es de Costa Rica y R6-03 ya aceptó nombres propios. Lo real: «st_year_b» dice «Marchamo, Riteve» y «yearly_empty» dice «Car tax, inspection»; hay que elegir uno. Y «aguinaldo» no se explica.
- **T2 a baja:** la clave es igual en español. Es cosmético.
- **T3 a baja y en parte descartado:** `WEBP` trae `stk_ontime1/2/3/6/12`, así que `stickerFR` pinta la imagen de Astra y el «1 MONTH» de código nunca se ve. Queda la frase «Two months in a row.», que en español sí dice «con todo pagado».
- **T6 se queda en media:** es una tanda de 17 textos; varios son de la bienvenida y de Armá tu plan, lo primero que ve alguien en inglés. «Come in» y «Attack order» son gusto; «How much reaches you», «never finishes going down», «Lowered the debt» y «Other 3» son errores de inglés. «wz2_total_q» está escrito igual en el spec (línea 481): cambiarlo es cambiar el spec.
- **T9 y C5 van juntos:** misma clave `agui_sub`, un solo arreglo.
- **T12 descartado:** spec 6i: «Mientras no exista el set en inglés, la app en inglés muestra los stickers en español» (decisión del 2026-09-27).
- **C4:** en mi corrida «sin deudas» Progress dijo «₡492,000 paid of ₡492,000 · 100% of the way» (el ejemplo trae pagos), no «₡0 paid of ₡0» como el crítico; depende del historial. El resto igual.
- **C2 es lo más serio:** no es estilo, es una afirmación falsa («tu tasa real es igual o menor») para quien use £, € o MX$.

## Cómo llegué aquí
- **Supuse** que los datos de ejemplo cargados con `loadDemo` y saldos en 0 a mano representan lo que se ve pagando de verdad. El crítico mostró que con un pago real pasa lo mismo.
- **Pesé más** lo que dice algo falso (C2 la ley, C3 la privacidad, C4 «seguís pagando») que lo que suena raro.
- **Dudas:** T6 es gusto en parte; no soy hablante nativo, y un nativo puede aceptar alguna frase. No verifiqué topes legales de otros países (C2 solo dice que cita Costa Rica). T5, T10, T11 y C6 no los vi en pantalla yo.
- **Sesgos:** leí primero los tres informes, así que busqué lo que ellos ya señalaban; no busqué hallazgos nuevos.
