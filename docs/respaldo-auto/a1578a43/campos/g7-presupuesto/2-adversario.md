# g7-presupuesto · Adversario: intento de refutar A1–A7

Repo v7.49 sin tocar. Scripts propios en `adv/rep.py` y `adv/rep2.py`, resultados en `adv/rep.json` y `adv/rep2.json`, capturas `adv/w390_A1.png`, `adv/w320_A1.png`, `adv/w390_A2.png`, `adv/w320_A2.png`. Chromium 1194, datos de «Ver un ejemplo» (Ana y Luis), a 390 y 320 px, con fill, keyboard.type y pegar de verdad (portapapeles + Ctrl+V).
En todo: 0 errores de consola, 0 pageerror. `homecoming.v7.proto` quedó en null (el borrador guarda en `homecoming.v7.presupuesto-borrador`).

## Primero, lo que baja todo un poco
- Los campos son `type=text` con `inputmode`, no `type=number`. Por eso fill, type y pegar dan lo mismo: no hay error del script por ese lado.
- En el iPhone, `inputmode="decimal"` saca un teclado de números con el separador decimal del país (en Costa Rica, la coma), sin letras ni signo menos. `inputmode="numeric"` (Día) no trae ni coma ni punto. Así que letras, «¢», «-» o 400 dígitos solo entran **pegando**, con teclado externo o con dictado. Lo que sí se escribe a mano: dígitos y comas.
- `presupuesto.html` es un borrador (spec 6k, «no aprobado, no está en la app»). No encontré ningún enlace a él en `index.html`. Hoy lo ve Wilmer, no la beta.

## Veredictos
- **A1 · exagerado (media → baja).** Lo reproduje igual a 390 y 320, con los tres métodos: el campo muestra «∞», El mes dice «Gastos Infinity %», «Infinity % de lo que entra», «Te falta −₡∞»; se guarda `monto:null` y al recargar dice «Te queda ₡624,750». Es real, pero hacen falta más de 309 dígitos, y eso solo se logra pegando basura. En un borrador no enlazado, es baja. El arreglo (`isFinite`) igual vale la pena porque es de una línea.
- **A2 · se sostiene, y es peor de lo que dice.** Con letras pegadas: `pct1=0`, «Ana pone el 0 % de lo que gana y Luis el 138 %: Ana ₡0 y Luis ₡858,250.», y sigue así al recargar. Lo nuevo: **no hace falta pegar**. Con el teclado decimal del iPhone (coma) se escribe «33,333» y el porcentaje salta a 100 en la última tecla (mientras: 3, 33, 33, 33.3, 33.33, **100**). «0,125» también termina en 100 («Ana pone el 101 % de lo que gana y Luis el 0 %»). Y «33.3333» da 33.3333, pero «33.333» da 100: incoherente. El spec 6k dice «el porcentaje de «Otro» acepta decimales entre 0 y 100», así que esto contradice el spec. «-40» → 40 solo pegando.
- **A3 · se sostiene (baja).** 320 px: 12 dígitos → 320, 13 → 329, 18 → 428 en «El mes». 390 px: 13 → 390, 18 → 428. Solo «El mes» desborda en mis pruebas. Camino real: pegar un número de cuenta o IBAN en el monto (las letras se quitan y queda un número de 20 dígitos). Nadie escribe 13 dígitos a mano.
- **A4 · se sostiene (media, en borrador).** «abc» pegado en el salario de Luis: 620000 → 0, campo vacío, «Te falta −₡345,250»; «¢150.000»→150, «-5000»→5000, «1e9»→19, «=1+1»→11, «1'000.000»→1000. Misma familia que R8-01/02/06, pero no es duplicado: `numD` es una copia aparte y R8 no la nombra. Camino real: solo pegando (el teclado decimal no trae letras ni ¢).
- **A5 · se sostiene (baja).** Con un ingreso nuevo al mes (día 30), tecleado: «-5000»→31, «¢150.000»→31, «33.333»→31, «1.000.000»→1, «15.5»→15, «abc»→30 sin cambio, «0»→1, «32»→31. Camino real: solo pegando (el teclado numérico no trae ni punto ni menos). Solo cambia la quincena.
- **A6 · se sostiene (baja).** «a»+40 «💸» pegado en el nombre del Alquiler: se guarda con un `\ud83d` suelto al final. Camino real: el teclado de emoji del iPhone, sin pegar (los nombres de filas no tienen maxlength). En cambio `#n1` (maxlength 20) no parte el emoji: probé y termina en 💸 entero.
- **A7 · se sostiene (baja, PLAUSIBLE en Excel).** `\x00=1+1` entra con fill, con type y pegando del portapapeles en Chromium, y el CSV trae `Casa;\x00=1+1;350000;De los dos;Ana;1 al 15`, sin apóstrofo. No abrí Excel. En la práctica, un NUL no se escribe con ningún teclado; solo llega si el portapapeles lo trae, o desde Homecoming («Empezar con mis números» con un nombre que llegó de otro teléfono, R5-01). Es de la misma familia que R5-02 (`c()` no mira `\r`), pero el carácter es otro: conviene arreglar los dos juntos en `c()`.

## Nada nuevo aparte
«0,125» y «33,333» con el teclado del iPhone agravan A2, pero son el mismo defecto: la regla de miles aplicada a porcentajes. Por eso no abro un hallazgo aparte.

## Cómo llegué aquí
- Supuse que el iPhone de la beta está en español de Costa Rica y que el teclado decimal trae coma. No lo verifiqué en un iPhone real. Si trae punto, «33.333» también se escribe sin pegar, y A2 queda igual de mal.
- Lo que más pesé fue el camino real de un usuario, no si el script lo logra. Por eso bajé A1, que necesita pegar 309 dígitos, y subí la confianza en A2, que sale del teclado normal.
- Duda: la severidad «media» de A4 en un borrador que la beta no ve. La dejé porque el arreglo de R8 no lo cubriría y el presupuesto va para PRO.
- Sesgo posible: como adversario, busqué bajar severidades. En A2 pasó lo contrario, y lo digo.
