# 08-textos-ingles · Adversario (v7.49)

Reloj fijo: **30 de septiembre de 2026, 10:00** (`page.clock.install`). Chromium 1194, 390×844, locale en-US, `file://` a `app/index.html`. Script propio: `adv/adv.py` (salida en `adv/adv.json`, capturas `adv/today.png`, `adv/debts.png`, `adv/savings.png`, `adv/progress.png`). Ejemplos `base` y `tight` cargados con `loadDemo()` y `S.lang='en'`. Cero errores de consola. No toqué el repo.

Además leí las claves ES/EN en `app/index.html` (sin la línea WEBP), el spec y los títulos de `revision/R*.md`.

## Veredictos

| id | veredicto | resumen |
|---|---|---|
| T1 | exagerado | Se ve igual («YOUR AGUINALDO…», «Marchamo, Riteve, December gifts…» en `tight`). Pero CIC no queda sin explicar: los 5 consejos dicen «CIC credit report» / «CIC report» (`tip08`, `tip31`, `tip43`, `tip47`, `tip52`). R6-03 ya consideró «Riteve» y «Marchamo» nombres propios que pueden quedar, y el mismo ejemplo en inglés los trae como nombres de gasto del año. El público es Costa Rica. Lo que sí queda es que `st_year_b` en EN deja «Marchamo, Riteve» mientras `yearly_empty` traduce (en ES los dos dicen lo mismo), y que «aguinaldo» no se explica en ningún lado. Severidad: baja, no media. |
| T2 | exagerado | Se reproduce: «Your jar toward A month of your life 18 of 133 hours». Pero es igual en español (`jar_l` «Tu tarrito hacia {name}»), así que no es de inglés. Es cosmético y no cambia el sentido: baja. |
| T3 | exagerado | La parte de los stickers se refuta. `stickerFR()` (:1749) usa `t('stk_'+id)` solo si no hay imagen, y `WEBP` trae `stk_ontime1/2/3/6/12`: «1 MONTH», «2 MONTHS» y «3 MONTHS» de «On time» nunca se ven. Las otras repeticiones («2 MONTHS» en fund2, h346 y ontime2) también existen en ES («2 MESES» ×3). «Every debt paid within a month.» tiene la misma ambigüedad en ES («pagadas en un mes»), y el título «One month on time» la aclara. Solo queda algo de inglés: «Two months in a row.» pierde el «con todo pagado» del ES (`achh_ontime2/3/6/12`). Baja. |
| T4 | se_sostiene | Reproducido: «…comes out of debt payments: about 1 more months at the end.» (base, 1950000). `plural()` (:1091) en EN solo corrige `1 months`. En ES sale bien. Baja está bien. |
| T5 | se_sostiene | La clave `ob_debt_name` = «All my debts» con `plan_one` «{name} reaches zero» da la concordancia rota. Es igual en español («Todas mis deudas queda en cero»), no es de inglés. No es duplicado de R6-02 (esa es el idioma del nombre; la concordancia sigue aunque se arregle R6-02). Baja. |
| T6 | exagerado | Mezcla errores reales con preferencias de estilo. Un renglón se refuta: `wz2_total_q` («Did you enter the total? Here goes only what you add on top of {mins}.») está escrito tal cual en el spec (línea 481, textos en inglés de 6e9 A). Son errores reales: «Other 3» (`tot_other`), «never finishes going down» (`wz2_never`), «How much reaches you each month?» (`ob_q3`) y «Lowered the debt» (`dh_principal`). «Come in», «Attack order» (traduce «Orden de ataque», concepto con nombre en el spec), «Free after…», «In another account or a pocket» y «Set aside a month» son preferencias (el mismo tester dice que «Come in» es aceptable). Ninguno impide usar la app: baja, no media. |
| T7 | se_sostiene | Reproducido: «Milestones 9 of 26 Every achievement sticks a sticker.» y «New achievement: Your plan built». Es solo de inglés (en ES siempre «logro»). Baja. |
| T8 | se_sostiene | «Your plan built» en la lista y en el aviso. El ES «Tu plan armado» funciona como título; en EN suena raro. Es de estilo, baja. |
| T9 | se_sostiene | «It arrives by 20 December.» en Money. El resto de la app usa «Month day». Baja. |
| T10 | se_sostiene | Leí las claves: `ct_today3n_b` «Add your basic expenses and we tell you…» contra `ct_mn1n_b` «Add your essentials and we will tell you…». «we tell you» también está en `yearly_empty`. Solo de inglés. Baja. No lo vi en pantalla yo mismo (el tester sí, en `onb.py`). |
| T11 | se_sostiene | Solo en la bienvenida es de inglés: el ES «Tu nombre o un apodo, para saludarte.» no tiene persona, y el EN mete «so we can say hi» debajo de «me». Lo de «We use 36.48%» está igual en ES («Usamos»). Baja. |
| T12 | refutado | Es lo buscado: el spec (línea 628) dice «Mientras no exista el set en inglés, la app en inglés muestra los stickers en español», por decisión de Wilmer del 2026-09-27. No es defecto; el mismo tester lo dice. |

## Evidencia medida (de `adv/adv.json`)
- progress: «Your jar toward A month of your life 18 of 133 hours» · «ON TIME One month on time Every debt paid within a month. … Two months on time Two months in a row. 1 of 2 months» · «Milestones 9 of 26 Every achievement sticks a sticker.»
- savings: «YOUR AGUINALDO Your aguinaldo It arrives by 20 December. Enter the amount you already know. Aguinaldo amount» · «Riteve March … Marchamo December … Regalos de diciembre» (nombres del ejemplo, R6-03).
- tight/today: «03 Costs that come once a year Marchamo, Riteve, December gifts. Set aside month by month, they weigh less.»
- surprise: «Your savings cover ₡1,800,000. The other ₡150,000 comes out of debt payments: about 1 more months at the end.»
- today/debts/savings: «New achievement: Your plan built» · «ATTACK ORDER».

## Cómo llegué aquí
- **Supuse** que el público de la app en inglés sigue siendo gente en Costa Rica (el spec habla de Costa Rica en todo). Por eso bajé T1: «aguinaldo» y «Marchamo» son palabras que ese lector conoce. Si Wilmer apunta a lectores de afuera, T1 vuelve a media.
- **Pesé más** lo que se puede demostrar en el código o en el spec: que los stickers «On time» de código no se dibujan (T3), el texto EN del spec (T6) y la decisión de los stickers (T12). Para los demás, lo que decidió fue si el problema es solo de inglés o también de español.
- **Dudas:** T6 y T8 son juicio de inglés natural, el mío y el del tester. No hay una regla del spec que los mida. T10 no lo vi en pantalla; me basé en las claves y en la salida del tester.
- **Sesgos:** como adversario, busqué bajar severidades. Traté de no refutar lo que se reproduce: T4, T7, T9 y T10 se sostienen tal cual.
