# 02-hoy · Tester en inglés · Today (v7.49)

Reloj fijo: **2026-09-30 10:00 (America/Costa_Rica)**; también 2026-10-01 (frase tipo «c») y 2026-11-10 (aguinaldo). Chromium 1194, `locale=en-US`, 390×844 (más 320, 360 y 375), día y noche. Scripts: `t1.py`…`t6.py`; capturas en `shots/`; salidas en `t1.json`, `t2.json`, `strings.json` (todo en esta carpeta). Las líneas son de `app/index.html`.

## Hallazgos

### 02-hoy-T1 · media · CONFIRMADO — Los datos de ejemplo salen en español con la app en inglés
- **Repro:** bienvenida → «English» → «Explore with sample data». Today muestra `Carro · ₡215,000`, `Tarjeta BAC ›`, `Préstamo Popular ›`. En «What you owe, debt by debt»: `Carro is more than half of what you owe.` Con la tasa desconocida, el paso dice `Tarjeta BAC uses 36.48%, the legal maximum…`. El anillo lee al lector de pantalla `Ring of what you owe: Carro 57%, Préstamo Popular 39%, Tarjeta BAC 4%.`
- **Evidencia:** `t1.json` (`light_today_text`, `light_ring`, `light_ring_svg`), `t2.json` (`steps_many`), `shots/light-01-today.png`, `shots/dark-tour-1.png`, `shots/w320-dark-ring.png`. Además la lista de ejemplos dice «Card, loan and car» (línea 950), pero las deudas se llaman «Tarjeta», «Préstamo» y «Carro».
- **Dónde:** `sample()` línea 1096 (y `demoData`, que parte de él); `loadDemo` línea 1149 solo conserva idioma, tema y nombre.
- **Arreglo:** que los nombres de ejemplo (deudas y gastos del año: Marchamo, Riteve, Regalos de diciembre) salgan del diccionario según `S.lang` (p. ej. «Car», «Popular loan», «BAC card», «December gifts»). Cambia texto visible: lo decide Wilmer.

### 02-hoy-T2 · baja · CONFIRMADO — Los botones del encabezado se anuncian en español
- **Repro:** app en inglés; leer `aria-label` de los botones del encabezado.
- **Evidencia:** `t5.py`: `BUTTON.icon :: Tema` y `BUTTON.icon :: Ajustes`, con `<html lang="en">`. VoiceOver dice «Tema» y «Ajustes» con pronunciación inglesa.
- **Dónde:** líneas 354–355 (etiquetas fijas en el HTML).
- **Arreglo:** poner esas etiquetas desde I18N en `render()`/`renderNav()` (ya se actualiza `themeIcon` ahí). No cambia nada que se vea.

### 02-hoy-T3 · baja · CONFIRMADO — El recorrido dice «basic expenses» y la tarjeta dice «essentials»
- **Repro:** onboarding en inglés sin gastos básicos → recorrido paso 3: `Add your basic expenses and we tell you what you have left until payday.` La tarjeta de abajo dice `Add your essentials to see what you have left.` y el botón `Add essentials`.
- **Evidencia:** `t2.json` → `onb_tour[2]`, `onb_today`.
- **Dónde:** `ct_today3n_b`, línea 974. En español es coherente («gastos básicos» en los dos).
- **Arreglo:** «Add your essentials and we will tell you what you have left until payday.» (texto: aprueba Wilmer).

### 02-hoy-T4 · baja · CONFIRMADO — «Marchamo, Riteve» sin traducir en un paso, «car tax» en las frases
- **Repro:** sin gastos del año: `Costs that come once a year :: Marchamo, Riteve, December gifts. Set aside month by month, they weigh less.` Las frases 12, 39 y 46 traducen marchamo como «car tax».
- **Evidencia:** `t2.json` → `all_steps`; `strings.json` (`st_year_b`, `tip12`, `tip39`, `tip46`).
- **Dónde:** `st_year_b`, línea 853.
- **Arreglo:** elegir una forma y usarla igual en todos lados, p. ej. «Car tax (marchamo), vehicle inspection (Riteve), December gifts.» Lo decide Wilmer.

### 02-hoy-T5 · baja · CONFIRMADO — Etiquetas en inglés que suenan raras
- `A TIP, SINCE THERE IS ROOM` (título de la frase tipo consejo después de «I paid»; captura `shots/tip-c-oct1.png`, 2026-10-01). En inglés «since there is room» no se entiende. Propuesta: «A tip» o «Quick tip». `tip_eb`, línea 977.
- `Free after essentials, debts, savings and yearly costs, until the 24th.` «Free» suena a «gratis». Propuesta: «Left after essentials, debts, savings and yearly costs, until the 24th.» `until_body`, línea 982.
- `Other 2 · 2% of what you owe` (anillo con 7 deudas, `t2.json` → `320_light_ring`). Suena a traducción literal de «Otras 2». Propuesta: «2 others · 2% of what you owe». `tot_other`, línea 982.
- **Arreglo:** los tres son texto visible: aprueba Wilmer.

### 02-hoy-T6 · baja · CONFIRMADO — A 320 px, «Extra money came in» baja de línea con 8 px de sangría
- **Repro:** Today con datos de ejemplo a 320 px: `I paid` queda en x=43; `Extra money came in` pasa a la línea de abajo en x=51.
- **Evidencia:** `t3.py`: `320 en ['I paid L43 T390', 'Extra money came in L51 T440 … ml=8px']`; `shots/focus-320-en.png`, `shots/w320-light-today.png`. En español pasa lo mismo a 320 **y a 360** (`Me cayó plata extra L51 T413`). No es solo del inglés; no encontré esto en las revisiones R*.
- **Dónde:** línea 223, `.focus-card .btn+.btn{margin-left:8px}`.
- **Arreglo:** poner los botones en un contenedor con `display:flex;flex-wrap:wrap;gap:8px` en vez del margen, así el de abajo queda alineado. Es un cambio visual: aprueba Wilmer.

### 02-hoy-T7 · baja · CONFIRMADO (observación) — «This month's payments» aparece dos veces seguidas
- **Repro:** Today con ejemplo. «Your next steps» → `01 This month's payments · 1 left to pay, ₡215,000 in total.` y dos tarjetas más abajo sale el título `This month's payments` con la misma lista.
- **Evidencia:** `t1.json` → `light_today_text`. El paso usa `t('this_month')` como título (`stepsList`, línea 1579). En español pasa igual.
- **Arreglo:** un título de acción para el paso, p. ej. «Record this month's payments». Lo decide Wilmer.

## Ya reportado, visto en inglés (no se cuenta otra vez)
- R1-04: `Next up · Carro · ₡215,000 — Due on the 20th.` el 30 de setiembre (fecha ya pasada). También `Store credit … Due on the 1st.`
- Nota, no es de otra revisión: el paso del aguinaldo dice `Decide where every colón goes before it arrives.` aunque la moneda sea `$` (`st_agui_b`, línea 856, visto el 2026-11-10). Ese paso quedó en el 6.º lugar y no se vio, porque solo salen los 3 primeros. Es menor; en español pasa igual.

## Revisado sin defecto
- Saludo: `Hi, Sarah`, `Hi` sin nombre, y un nombre largo a 320 px pasa a dos líneas sin desbordar. `Today is Wednesday, September 30.`
- Ordinales: 1st, 2nd, 3rd, 4th, 11th, 12th, 13th, 21st, 22nd, 23rd, 31st.
- Recibo «Until payday»: 1,450,000 − 800,000 − 520,000 − 60,000 − 28,708 = 41,292 ✓; `about ₡1,376 a day` (41,292/30) ✓; `62 of your 173 work hours` (520,000/8,381.5) ✓. El caso «Short by ₡108,708» también cuadra. Con día de pago 31 en setiembre: `September 30 to October 31`, bien.
- Anillo: los porcentajes suman 100; aparece «less than 1%»; las horas de las filas suman el total (1,935 y 2,058); los textos del SVG quedan dentro de 250 px; las filas de «Other» usan el color gris.
- Pago: `₡197,000 comes off Carro. That is 24 hours home.` → «Already back home» pasa de 58 a 82 y la deuda de 16,220,000 a 16,023,000 ✓. Después sale la frase del día (tip49 el 30/9, tip50 el 1/10, igual que `tipOfDay`).
- Recorrido: 4 pasos con textos en inglés, `1 of 4`…`Done`. La tarjeta nunca tapa lo iluminado (solapamiento 0 a 320, 360 y 390). `How does this screen work?` lo repite; Skip deja `toured=true`; al recargar no sale otra vez y sigue en inglés y en Today.
- Logo: desde Debts y Progress vuelve a Today.
- Sin desborde horizontal (scrollWidth = viewport) en Today, el recibo y el anillo a 320, 360 y 390, día y noche. Sin errores de consola en ningún script.

## No cubierto
- iPhone real y VoiceOver (lo de T2 lo razono desde el `aria-label`).
- Los 56 textos los leí todos (`strings.json`), pero solo vi en pantalla 3 frases.
- Deudas en dólares con saldos grandes en el centro del anillo; el paso «Your payment does not cover the interest».

## Cómo llegué aquí
- **Qué supuse:** que alguien que habla inglés entra por «Explore with sample data», así que tomé los datos de ejemplo como parte de lo que esa persona ve, no como datos internos. Por eso T1 es lo más grave.
- **Qué pesé más:** texto que queda en español o que suena raro en inglés, y números que no cuadran. Recalculé a mano el recibo, el anillo y el pago, y cuadraron.
- **Dónde tengo dudas:** si Wilmer quiere dejar «aguinaldo» y «marchamo» sin traducir a propósito, por ser cosas de Costa Rica (T4). Y si el paso repetido de T7 es a propósito.
- **Sesgos:** mi inglés es neutro-estadounidense; alguien de otro país puede leer distinto «Free after…». Las capturas de página completa muestran la barra de pestañas y el aviso a media página: eso es de la captura, no de la app, y no lo reporté.
