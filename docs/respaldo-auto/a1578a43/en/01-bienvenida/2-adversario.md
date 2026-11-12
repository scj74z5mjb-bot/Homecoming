# 01-bienvenida · adversario (v7.49, 2026-09-30)

Script: `adv/a.py` (servidor http en puerto al azar, apagado al final; Chromium 1194; 390×844; service worker bloqueado; reloj fijo `2026-10-02T10:00:00-06:00`). Corrí cada caso en `en-US` y en `es-CR` para ver si es de inglés o de la app. Cero errores de consola en las dos corridas.

## Veredictos

### T1 · se sostiene (no es de inglés; se cruza con R8-01, pero no es duplicado)
- Reproducido: `25k`→25, `1.2M`→1.2, `25 mil`→25, `1e6`→16, `2.5M`→2.5; sin error, avanza a «Step 2 of 3». Con deuda `2.5M`, pago 150000, salario 600000, la revelación dice «₡3 · ₡3,468 an hour» y 0 h (`adv/T1-reveal-en-US.png`).
- **Igual en español** («Paso 2 de 3», «₡3 · a ₡3,468 la hora»; `adv/T1-reveal-es-CR.png`). «25 mil» es de hecho un hábito tico, no anglo.
- Por qué no es duplicado de R8-01: R8-01 trata «¢», «CRC» y «colones», y su arreglo propuesto (`replace(/[^\d.,\-−]/g,'')`) **seguiría leyendo** `25k`→25, `25 mil`→25 y `1.2M`→1.2. El arreglo del tester (error si quedan letras) sí cubre los dos. Conviene juntarlos en un solo arreglo de `num()`.
- Intenté bajarlo: la revelación muestra el número malo («₡3»), así que la persona tiene cómo notarlo y volver con «Back». Aun así es la primera pantalla importante y dice 0 h; media se sostiene.

### T2 · duplicado de R6-01 (y R10-05)
- Reproducido: `aria-label` = «Tema», «Ajustes» en inglés. Es exactamente R6-01 (misma línea 354–355, mismo arreglo) y R10 lo vuelve a citar. Tampoco es exclusivo de la bienvenida.

### T3 · duplicado de R6-03
- R6-03 ya lista «Carro», «Préstamo Popular», «Regalos de diciembre» con la app en inglés y deja a Wilmer los nombres propios. Mismo arreglo. No lo volví a correr.

### T4 · se sostiene (no es de inglés)
- Reproducido: «Enter an amount above zero.» → tema → vacío. Aviso de salario bajo («With that salary, one hour of your work would be worth ₡347…») → tema → vacío, `onbWarned=true`, y el siguiente «See my hours» pasa a la revelación (`onbStep` 5).
- **Igual en español** («Poné un monto mayor que cero.», «Con ese salario…»).
- No es duplicado: R7-02 es el tema dentro de Ajustes (borra lo escrito); aquí lo escrito se conserva y lo que se pierde es el mensaje. El spec (línea 109) solo pide que el tema conserve lo escrito, no los mensajes; aun así, que el aviso desaparezca y quede «ya avisado» es defecto. Severidad baja correcta: la persona ya vio el aviso una vez.

### T5 · se sostiene (sí es de inglés), muy baja
- Texto exacto en pantalla: «What would you like me to call you?» / «Your name or a nickname, so we can say hi. It's optional.» El spec (línea 109) aprueba la pregunta en inglés y dice que habla «en singular, más cercana»; el hint en español («para saludarte») es neutro, el inglés mete «we». En la misma pantalla solo el inglés mezcla.
- Matiz: fuera de esta pantalla, las dos lenguas mezclan voces («Arrancamos…», «Con esto sabemos…» junto a «Te sugiero»). O sea, el problema de fondo (¿la app es «yo» o «nosotros»?) es de producto, no de traducción. Solo el choque dentro de una pantalla es del inglés.

### T6 · se sostiene (sí es de inglés)
- Reproducido: revelación «₡2,500,000 · ₡3,468 an hour», Today «₡2,500,000 · at ₡3,468 an hour». En español las dos dicen «a ₡3,468 la hora» (`ob_reveal_body` y `hours_sub`). Es una traducción que perdió el «at» en una de las dos. Baja, correcta.

## Cómo llegué aquí
- **Supuse** que «duplicado» es mismo defecto y mismo arreglo; por eso T1 no lo es (el arreglo de R8-01 no lo cierra) y T2/T3 sí.
- **Pesé más** correr todo en los dos idiomas: tres de seis (T1, T4 y en parte T5) no son problemas del inglés.
- **Dudas:** T5 es casi gusto; lo dejo en pie porque el spec pide la voz singular. No probé en iPhone ni con VoiceOver; T2 lo dejé como duplicado sin mirar el lector real.
- **Sesgos:** como adversario busqué bajar severidades; no encontré base en el spec para refutar T1, T4 ni T6.
