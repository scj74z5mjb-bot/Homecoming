# AVANCE maqueta O (9 oct)
- Paso 1-5: leídos brief, LENGUAJE 32, informe, NOTAS N. Copiado maq-N -> maq-O (app/). guiones en maq-O/guiones-o/.
- Paso 6-12: leí código de N: vSavings, moneyTop, shMonth, vProgress, stkCardHTML, paysCardHTML, shSetField('sal'). Hallazgo: en la base el .stk-tira es grilla de 3 (NO desliza); el brief dice "se sigue deslizando": lo construyo como carrusel con peek. pd.days = largo del período, no los días que faltan.
- WEBP línea guardada en maq-O/webp.line.txt (no imprimir), posición en webp.pos.txt. Copia de N sin WEBP: maq-O/index.sinwebp.N.html. Editar: guiones-o/ed_o.py -> index.sinwebp.html; armar_app.py reconstruye app/index.html.
- Paso 14: ed_o.py escrito y corrido (todas las ediciones de Tu plata y Progreso aplicadas a index.sinwebp.html; app/index.html rearmado con armar_app.py). Falta: probar, medir, NOTAS, parche, pub.
- Paso 18: armar_app.py ahora ancla WEBP tras 'const ART={' (roundtrip con N = md5 igual). smoke1 sin errores de consola; capturas en cap/s1-*
- Paso 20: .px-duo sin subgrid (cada cajita sola). o-desbordes.py (copia de N con casos de O) creado en guiones-o; falta correrlo.
