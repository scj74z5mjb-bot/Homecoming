# K257: «Subí el pago y ahorrás» contra los votos · 1 dic 2026, 06:40Z (12:40 a. m. CR)

Hallazgo: anexo de Revisión 2 (revision/2026-12-01-k252-k253/INFORME.md, 06:30Z). En 198 de 1,600 pares, la hoja «Tus intereses» dice `int_same` y ningún pago más alto, hasta b más dos veces el saldo, baja «Con tu plan». Ya estaba en f14bbb74. Revisión 2 no los abrió uno por uno: **no se sabe la causa**.

## Los votos de la frase

| Voto | Cuándo y palabras | Qué fija |
|---|---|---|
| 6bf.3, primera forma: «Con tu pago de hoy, tu plan paga lo mismo que el mínimo. Si subís el pago, pagás menos intereses.» | Propuesta del 6 nov; escondida hasta el sí de Wil | Reemplazada por 6bf.6 |
| C8 de 6bf.5 | Wil, 6 nov 13:16:36Z, «C8. Si confirmo» | Las dos cuentas desde el inicio del mes |
| 6bf.6, la hoja con menos texto | Wil, 6 nov 16:41:36Z, «Sí, los 9»; 16:43:26Z «Sí, y esconder la nota C8» | `int_same`: «Hoy pagás lo mismo que con solo el mínimo. Subí el pago y ahorrás.» (EN «Right now you pay the same as the minimum only. Pay more and you save.»). Sale con ahorro ₡0, «mismas condiciones que hoy: el plan dura más de un mes y tiene intereses después de este» |
| K253 (6v8.117) | Wil, 1 dic 04:10:59Z, opción 1 | Si el interés no baja, la nota del paso 2 no dice «pagás menos intereses» y sale una frase que ya existe. **Solo para la nota del paso 2** («Afina 6e9 A solo para ese caso»). No toca `int_same` |

## Lectura

- **Ninguna regla votada lo arregla.** Wil votó el texto y la condición, y la app cumple esa condición. Para cambiar cuándo sale la frase, o qué dice, hace falta su voto.
- **Es clase (a) por la letra**, porque es algo falso sobre la plata: promete un ahorro que en esos casos no existe. Va a tarjeta, por la regla 8 de «Orden hasta la beta». Es leve y viene de antes.
- **El caso se parece a K253.** Ahí Wil eligió arreglarlo antes de la beta, con una frase que ya existe. Su voto no cubre esta hoja, pero dice hacia dónde se inclina él.
- **Antes de la tarjeta hay que medir la causa.** Con 198 pares sin abrir no se puede proponer un arreglo ni decir si hay una frase que ya existe para ese caso. Puede ser redondeo (como en K253), el último mes, o compras a cuotas: no lo sé.
- Recomendación de Tablero: no frena. Primero medir la causa (Revisión 2 o el Constructor, sin tocar la app). Después, una tarjeta con dos opciones: arreglar antes de la beta con un texto que ya exista, o mandarlo a la lista «después de la beta». No lo mandaría a la lista sin la tarjeta, porque es plata y la regla 8 (a) lo pone en tarjeta.

## Después de la medida de Revisión 2 (06:51Z, revision/2026-12-01-k257/INFORME.md)

- **Conteo:** 170 pares en la punta y 170 en beta-prueba (863400c2), no 198.
- **Causa en 105 de 115:** al subir el pago, la parte del mes deja de estar pagada y la app suma un mes de interés sobre el saldo del 1 (8e.1 B, Wil 15 oct 18:39:18Z, «BBBBBBaby»). Con la parte pagada cuenta lo anotado. El pago de la bienvenida a «Todas mis deudas» se guarda con interés 0 (57 de 105).
- **Mi lectura cambia: frena hasta la tarjeta.** Antes la leí como una frase falsa y leve. Ahora se sabe que la cifra también confunde (₡3,802 con ₡30,000 y ₡6,116 con ₡30,001). Además, el camino de la bienvenida es el más común al empezar. Si Wil dice «después de la beta», deja de frenar.
- **U2 regla 2** (Wil, 6 oct) dice «ni se cuenta dos veces ni se pierde», pero habla del campo de intereses de «Ya pagué», no del plan. No lo cubre por la letra. Coincido con Revisión 2: ninguna regla votada lo arregla.

## ¿K250 y K257 comparten causa?

**Comparten el tema, no el camino del código.** Las dos son el interés del mes de un pago de la bienvenida.
- **K250** (6v8.116) es el pago de la bienvenida **con respuesta**, asignado a una deuda d. La convención 3 de 6v8.108 le calcula interés y póliza (lectura 1, Wil 30 nov 15:51:36Z). Con dos pagos, cada uno cobraba el mes entero: **el interés se contaba dos veces**.
- **K257**, en 57 de 105, es el pago de la bienvenida **a «Todas mis deudas»**, que no pasa por la convención 3 y se guarda con interés 0. Ahí **el interés se pierde** mientras la parte del mes está pagada, y vuelve entero al subir el pago.
- 6v8.116 punto 3 dice que el arreglo de K250 no cambia «un solo pago de la bienvenida» ni «los pagos con `p.debt === d.id`». Así que **el arreglo de K250 no arregla K257.** Lectura mía del texto; no lo medí.
- Las 48 de 105 restantes son pagos normales a otra deuda con menos interés anotado. No tienen que ver con la bienvenida ni con K250.
- Para la tarjeta: un arreglo de K257 al estilo de la convención 3 (calcular el interés del mes del pago de la bienvenida) sería coherente con K250, pero cambia 8e.1 B o el pago guardado. Es matemática votada, así que es de Wil.
