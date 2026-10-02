# 02-hoy · Adversario (app en inglés, v7.49)

Reloj fijo: **2026-09-30 10:00 America/Costa_Rica**. Chromium 1194, 390×844 (y 320/360). Script: `adv/a1.py`; capturas `adv/a1-today-en.png`, `adv/a1-focus-320-en.png`, `adv/a1-focus-320-es.png`. Entré por la interfaz real: bienvenida → «English» → «Explore with sample data». Sin errores de consola.

| id | veredicto | por qué |
|---|---|---|
| 02-hoy-T1 | **duplicado** (R6-03) | Reproducido: `S.debts` = Tarjeta BAC, Préstamo Popular, Carro; `S.yearly` = Marchamo, Riteve, Regalos de diciembre, con `lang=en`. Pero R6-03 ya reporta exactamente esto (`sample()`/`demoData`, mismo arreglo con claves I18N). Lo del anillo y el paso de la tasa son consecuencias del mismo nombre. Además R6-03 lo pone **baja**; el tester lo sube a **media** sin dato nuevo. |
| 02-hoy-T2 | **duplicado** (R6-01) | Reproducido: `icon :: Tema`, `icon :: Ajustes`. Es R6-01 palabra por palabra (líneas 354–355, mismo arreglo). |
| 02-hoy-T3 | **se sostiene** (baja) | `ct_today3n_b` = «Add your basic expenses and we tell you what you have left until payday.» frente a `until_need_ess` «Add your essentials to see what you have left.» y `until_add_ess` «Add essentials». En español es parejo («gastos básicos» en las dos). Es solo del inglés. No está en R*. |
| 02-hoy-T4 | **se sostiene** (baja, decide Wilmer) | `st_year_b` «Marchamo, Riteve, December gifts…» y `tip12/39/46` «car tax». La incoherencia es real y solo del inglés. Matiz: R6-03 opina que Marchamo y Riteve pueden quedar como nombres propios; entonces lo que falla es que las frases digan «car tax» y el paso «Marchamo», no que no se traduzca. |
| 02-hoy-T5 | **se sostiene** (baja) | `tip_eb` «A tip, since there is room» es traducción literal del título aprobado en el spec («Un consejo, ya que hay espacio»); en español el título está aprobado, en inglés suena raro. Refuerza el hallazgo: la misma frase del día en Tu plata ya usa `mn_tip_eb` = «A tip». «Free after…» y «Other {count}» son más discutibles (se entienden), pero no idiomáticos. Tres ajustes de texto, baja. |
| 02-hoy-T6 | **se sostiene**, pero **no es de inglés** | Medido: en 320 `I paid L43 T390` / `Extra money came in L51 T440`. En español es peor: `Me cayó plata extra L51` también a **360** (T413); en inglés a 360 caben en una línea. Causa `.focus-card .btn+.btn{margin-left:8px}` (línea 223). `botonestest.py` y `margenestest.py` no miran `.focus-card`, por eso no salió. Es defecto visual general, no de idioma. |
| 02-hoy-T7 | **refutado** | El spec 6f (aprobado por Wilmer, 2026-09-26) nombra el paso 3 «Pagos de este mes», y el paso lleva a esa misma lista (`data-scroll="payList"`). En español sale igual: `01Pagos de este mes…` y luego el título `Pagos de este mes`. Es el diseño aprobado, no un error del inglés. Cambiarlo es una propuesta, no un hallazgo. |

## Cómo llegué aquí
- **Supuse** que lo aprobado en el spec manda sobre el gusto (por eso T7 cae) y que un hallazgo ya escrito en R* es duplicado aunque el tester le suba la severidad (T1, T2).
- **Pesé más** la reproducción en la interfaz real y la comparación con español, para separar lo que es del inglés de lo que no (T6).
- **Dudas:** en T5, «Free after…» puede ser aceptable para un angloparlante; lo sostengo por «A tip, since there is room», que es el más claro. En T4, si Wilmer quiere «marchamo» sin traducir a propósito, el arreglo es cambiar las frases, no el paso.
- **Sesgos:** como adversario busqué motivos para tumbar; no encontré ninguno para T3, T4, T5 y T6.
