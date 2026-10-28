# Borrador · El recorrido del PRO

28 oct 2026, hilo de App. Base: v7.70 en beta-prueba (proto/v770 @ 0f8005f). **Borrador: no entra al spec ni al código hasta el sí de Wilmer** (regla 1). Falta: prototipo, fotos a 440 de día y de noche y 320 en inglés, revisor, y la tanda a Wilmer.

## Lo que pidió
Wilmer, 28 oct 02:31:11Z, hilo de App: «Tenemos un tour de esto? Para que las personas sepan usarlo? Es vital pensaría yo, si estamos vendiendo un producto».

## Lo que hay hoy (v7.70)
- Nada enseña «Pegar lo del banco» ni «Anotar a mano».
- Con el PRO, los dos consejos de Tu plata cambian el texto: el 1 dice «por semana con lo que anotaste» (`pp_ct_mn1_b`) y el 2 quita la frase del ✓ (`ct_mn2p_b`, 70-Q1).
- «Activar el PRO» cierra la hoja y deja Tu plata con las piezas nuevas, sin decir qué cambió.

## Lo que propongo (recomendado en negrita; cada punto es una pregunta para la tanda)

### P1 · Cuándo sale
- **A: justo después de tocar «Activar el PRO»,** una sola vez. Vuelve con «¿Cómo funciona esta pantalla?» y «Ver el recorrido otra vez» mientras el PRO esté prendido.
- B: la próxima vez que abrís Tu plata.

### P2 · Qué pasos
- **A: tres pasos, solo de lo nuevo.**
  1. «Pegar lo del banco» (ilumina el botón).
  2. «Anotar a mano» (ilumina la fila de abajo; la página baja sola, como ya hace el recorrido con lo muy alto).
  3. La cajita de arriba, «Hasta el {día}» o «Por semana» (ilumina las dos cajitas).
- B: solo el paso de «Pegar lo del banco».
- Con «¿Cómo funciona esta pantalla?» y el PRO prendido: primero los 2 consejos de siempre y después estos 3 (5 en total). Alternativa: solo estos 3. Decide quien construye salvo que Wilmer diga.

### P3 · La demostración de «Pegar lo del banco»
- **A: animación de mentira, como la de «Ya pagué» (6s):** una burbuja gris con un aviso inventado y genérico («Compra por ₡6,450.00 en SUPER ÑANDÚ», sin nombre de banco) baja hasta el botón, el botón se oscurece un instante y la burbuja desaparece. No abre hojas, no lee lo copiado y no anota nada. ~3 s, una vez, se corta con un toque. Con «reducir movimiento», la burbuja quieta encima del botón.
- B: solo iluminar el botón, sin animación.
- Por qué A: lo difícil no es el botón, es entender que primero hay que copiar el aviso del banco. La burbuja lo muestra sin palabras.
- Sin nombre de banco real a propósito: la app no imita la marca de nadie.

### P4 · Los textos (regla 7: ES y EN, frases enteras)
| Clave | Español | Inglés |
|---|---|---|
| `pf_ct1_t` | Pegá el aviso del banco | Paste your bank's message |
| `pf_ct1_b` | Cuando el banco te mande el aviso de una compra, copialo y tocá «Pegar lo del banco». El gasto se anota solo. | When your bank sends you a purchase message, copy it and tap “Paste from your bank”. The expense is logged for you. |
| `pf_ct2_t` | Si pagaste en efectivo | If you paid cash |
| `pf_ct2_b` | Tocá «Anotar a mano» y escribí cuánto gastaste. | Tap “Log it by hand” and write how much you spent. |
| `pf_ct3_t` | Lo que te queda, al día | What you have left, up to date |
| `pf_ct3_b` | Arriba ves cuánto te queda hasta tu día de pago, ya restando lo que anotaste. | Up top you see what you have left until payday, after what you logged. |

## Preguntas abiertas para quien construya
- El paso 3 cambia de rótulo según el caso (70-Q3, 70-Q4: «No alcanza por», «Hasta el {día}», «Por semana»). El texto no nombra el rótulo para servir en los tres.
- ¿El recorrido del PRO cuenta como «visto» aparte de los consejos de Tu plata? Propuesta: sí, clave propia en `S.tips` (`pro`), para que salga aunque los de Tu plata ya se hayan visto.
- iPhone: si `navigator.clipboard.readText` pide permiso con un globo «Pegar» de iOS, el paso 1 tendría que decirlo. **No comprobado**; depende de la prueba de Wilmer en beta-prueba.

## Cómo se prueba (para quien escriba la prueba, que no sea quien construya)
- Sale una sola vez al activar; no sale con el PRO apagado; vuelve con «¿Cómo funciona esta pantalla?».
- La demo no abre hojas, no lee el portapapeles y no cambia datos (S.pro.g igual antes y después).
- 320×568 en inglés: ninguna tarjeta tapa lo que ilumina.
- Reducir movimiento; contraste de noche; paridad ES/EN.
