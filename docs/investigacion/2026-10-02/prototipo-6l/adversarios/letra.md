# Adversario · F1 letra B (prototipo proto/union, 2026-10-02)

Prototipo: `.claude/worktrees/union/app/index.html`. Comparación: `v751.html` (rama claude/dreamy-faraday-wt46rh).
Datos de ataque: seis deudas con nombres largos (50 caracteres: «Préstamo personal de la Cooperativa Coopeservidores», «Tarjeta Credix de la tienda de electrodomésticos»…), una con «No la sé» (36.48 %), una con 20 % supuesto, una compra a cuotas, nombre «Maria Fernanda de los Angeles». 320 × 568 de noche, español e inglés; también 360 y 390; 4 pestañas, 26 hojas, Armá tu plan pasos 0–5, bienvenida 0–4, recorrido de Hoy, confirmación y zoom de sticker.
Scripts: `scan.py` (tamaño, gris, desborde, palabras partidas), `scan2.py` (bienvenida, recorrido, confirmación, sticker), `nota.py` (nota del 20 %), `col.py` (botones en columna), `con.py` (contraste), `svgsz.py` (texto SVG).

## Lo que aguanta (no logré romperlo)
- **Nada bajo 14 px en HTML**: 0 elementos de texto bajo 14 px en ninguna vista, ni en es/en, ni a 320/360/390, ni en la bienvenida, el recorrido, la confirmación ni el sticker. En la v7.51 con los mismos datos había 16 en Hoy, 33 en Deudas, 98 en Progreso.
- **«Cambiar mi pago» y «¿Y si…?» en columna** a 320/360/390/430, en es y en en: mismo ancho, uno debajo del otro, sin corte. Con letra raíz de 20 px «Change my payment» pasa a dos renglones (88 px de alto contra 58 de su vecino); no es lo que hace Safari con Dynamic Type, así que no lo cuento.
- **Contraste**: ningún texto bajo 4,5:1 en las cuatro pestañas, de día y de noche.
- **`botonestest.py` y `margenestest.py`** pasan (salida 0, sin errores de consola).
- **Nota del interés supuesto**: sale en Hoy, letra normal de 17 px y color de texto: «Supuse un 20 % de interés al año. Si sabés tu tasa, cambiala en Deudas.» / «I assumed 20% interest a year…». Al cambiar la tasa en la hoja de la deuda, `aprAssumed` se apaga. Con «No la sé» dice el tope legal.

## Hallazgos

### M1 · MENOR · prototipo — gris de 17 px que ya no está bajo el número grande
Hoy, tarjeta «Tu deuda, en horas de trabajo»: «₡36,400,000 · a ₡8,382 la hora de trabajo» va en `.money` gris, 17 px, debajo de «4,343 h», que es un `.dato` de 17 px (ya no es el número grande: con Hoy A lo grande es el pago). La excepción de 6l F1 es «la cifra bajo el número grande sigue gris»; aquí es una línea gris del mismo tamaño que el dato y más larga. En Deudas, «A month, to your debts» y «Across 6 debts.» también van gris de 17 px (sí bajo el número grande, pero son frases, no cifras). Reproducir: `LANG2=en W=320 python scan.py` → clave `gris`. Captura: `c-hoy-horas-gris.png`, `proto-en-320-dark-tab_today.png`.

### M2 · MENOR · ya pasaba en v7.51, el prototipo lo mueve — palabras partidas sin guion a 320
Con 17 px, en Deudas («Cuánto va a cada deuda» y «Tus deudas») y en «Debés en total»: «Coopeservidor|es», «electrodoméstico|s». En la v7.51, con los mismos datos, se partían en Hoy (cinco palabras) y «electrodomésticos» en Deudas; el prototipo arregla Hoy y suma «Coopeservidores» en Deudas. A 360 y 390 no pasa. Reproducir: `LANG2=es W=320 python scan.py` → `partido`. Captura: `c-debts-reparto.png`, `c-debts-lista.png`.

### M3 · MENOR · prototipo — la nota dice una sola tasa y no dice de cuál deuda
`vToday` toma la primera deuda con tasa supuesta (`S.debts.find(...aprAssumed)`). Con dos (la de 20 % de la bienvenida y otra con «No la sé»), Hoy dice solo «I assumed 36.48%…» y la de 20 % no tiene aviso en ningún lado: la fila de Deudas dice «20%» sin marca y su hoja abre directo el formulario. Ojo: en el flujo normal es difícil juntarlas, porque Armá tu plan reemplaza la deuda de la bienvenida y solo Armá tu plan pone «No la sé». Con varias «No la sé» la tasa es la misma, pero «cambiala» en singular no dice cuál. Reproducir: `python scan.py` (datos con d2 `aprUnknown` y d5 `aprAssumed`), Hoy. Captura: `proto-en-320-dark-tab_today.png`.

### M4 · MENOR · prototipo — «20 %» en la nota y «20%» en la fila de Deudas
La nota en español separa el % («Supuse un 20 % de interés»); la fila de la deuda, la hoja y los pasos dicen «20%». Es la misma cifra escrita de dos formas en dos pantallas. Captura: `proto-es-320-dark-nota-hoy.png`, `proto-es-320-dark-nota-deudas.png`.

### M5 · MENOR · ya pasaba (arte de código) — texto de los stickers de código a 3–5 px
En la tira de Progreso a 320, el sticker de código «1 WEEK» se ve a 4,3 px, «homecoming» a 4,9 y «No. 16» a 2,7 (texto SVG escalado). Es arte provisional hasta que lleguen los de Astra, y el nombre va debajo a 14 px, así que no rompe «nada bajo 14» en la interfaz. Lo dejo dicho porque la regla dice «en ninguna pantalla». El ¢ de la bolsa de la pestaña mide 10,3 px: es un glifo dentro de un ícono. Captura: `proto-en-320-dark-progreso-tira.png`.

### Fuera del frente (anotado, no lo ataqué)
- Con `S.salary=0` (solo se llega desde un archivo: Ajustes no guarda 0), Hoy dice «0 h · a ₡0 la hora de trabajo» con ₡2,500,000 de deuda. La v7.51 hacía lo mismo con su tarjeta; no es de la letra. Captura `c-sinsalario.png`.
- La confirmación de «Borrar todo» con un aviso de logro abierto: el aviso tapa el primer botón por unos segundos (`proto-en-320-dark-confirm.png`). Tampoco es de la letra.

## Veredicto
No encontré nada que bloquee. La escala B cumple: nada bajo 14 px en HTML, los dos botones van en columna en todos los anchos e idiomas y la nota se dice en letra normal. Quedan cinco menores: dos son de criterio (el gris de 17 px, la nota de una sola tasa) y uno ya venía de la v7.51 (las palabras partidas).
