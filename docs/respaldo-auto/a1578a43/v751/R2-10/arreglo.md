# R2-10 (y R6-06) · frases armadas en el código, regla 7

## Qué pasaba
Tres frases se veían bien pero no salían enteras del diccionario:
- `sav_goal`, `when`: `monthName(...)+' '+d.getFullYear()` → «llegás en noviembre 2026» (R2-10).
- `fmtDate`: el orden y el «de» en el código (`${w} ${d.getDate()} de ${m}` / `${w}, ${m} ${d.getDate()}`) (R6-06).
- Gastos del año: `money(y.amount/12)+' '+t('per_mo_short')` → «₡17,500 al mes» (R6-06).

## Arreglo (app/index.html, comentarios `/* v7.51 · R2-10 … */`)
Tres claves nuevas en ES y EN, con el mismo texto que ya se veía:
- `date_my_plain`: «{month} {year}» / «{month} {year}»
- `date_wdm`: «{wd} {day} de {month}» / «{wd}, {month} {day}»
- `per_mo_amt`: «{amount} al mes» / «{amount} a month»

Y los tres lugares pasan a `t(clave,{…})`. `per_mo_short` queda en el diccionario sin uso (regla 2; borrarla es de R6-07 y lo decide Wilmer). `ordDay` (sufijos ingleses th/st/nd/rd) no se tocó: R6-06 lo anota solo como observación y no hay clave que lo exprese sin lógica.

Sin cambio visible: se comparó lo que se ve antes y después («miércoles 30 de septiembre», «julio 2027», «₡17,500 al mes» y sus versiones en inglés). No se subió el caché de `sw.js`: lo hace quien cierre v7.51 con todos los parches.

## Prueba nueva: pruebas/v751/r2-10.py
Envuelve `t()` y guarda cada frase que devuelve; lo que se ve en Hoy (fecha), Tu plata (meta del ahorro y filas de gastos del año) tiene que ser una de esas frases, en ES y EN. Además revisa que el código ya no tenga los tres pedazos.
- Sin parche: falla en `fmtDate` («miércoles 30 de septiembre»); quitando esa comprobación falla en `when` («julio 2027»); quitando las dos falla en «₡17,500 al mes». Las tres se comprobaron con `git checkout app/index.html` y copias recortadas de la prueba.
- Con parche: pasa, 0 errores de consola.

## Pruebas existentes corridas con el parche (valores leídos, todos en verde)
- invariantes.py: i1–i8 true, i18n es 782 = en 782 ok (eran 779; +3 claves), errors [].
- hoytest.py: todo true (lead_today_is, h1_english…), errores [].
- v734test.py (Tu plata): ningún false, errores [].
- v729test.py (ahorro por escalones, sav_goal): ningún false, errores [].
- v725test.py (matemática en pantallas, gastos del año): ningún false, errores [].
- mathcheck.py: 240 + 400 escenarios, 0 mismatches.

## Para Wilmer (decisión, no bloqueante)
R2.md sugería usar `date_my` («noviembre de 2026», como en Armá tu plan) en vez de «noviembre 2026». Eso cambia texto visible, así que quedó igual con `date_my_plain`. Si querés unificar, es cambiar `date_my_plain` por `date_my` en una línea.

## Cómo llegué aquí
- Supuse que «sin cambio visible» pesa más que la sugerencia de R2.md de usar `date_my`; por eso hay una clave nueva con el texto viejo.
- Pesé más la prueba en tiempo de ejecución (la frase visible salió entera de `t()`) que un grep del código, porque es la que atrapa el patrón, no el texto exacto.
- Duda: `ordDay` sigue con lógica en inglés en el código; lo dejé porque no hay forma de expresarlo como clave sin texto nuevo o sin lógica.
- Sesgo: la prueba usa el ejemplo `base` y el reloj del 30 de setiembre de 2026; otro mes o ejemplo daría otras frases, pero el mecanismo es el mismo.
