# Para el spec de App: textos de la hoja de intereses y Progreso «Y»

Decidido por Wil en el hilo de fotos, 6 nov: 16:41:36Z «Sí, los 9» (reemplazan los textos de C3, C5 y C8 de 6bf.5); 16:41:47Z Progreso = Y; 16:43:26Z sí definitivo a P111 y P113 con «Sí, y esconder la nota C8». Diseño no escribe en proto/*; App copia esto a su spec (propuesta de número: 6bf.6 y 6cb) y lo construye. Maqueta de referencia: `int2.js` y `lay.js` en esta carpeta.

## 6bf.6 · La hoja de intereses con menos texto (reemplaza 6bf.3 y los textos de 6bf.5)

Orden de la hoja:
1. Título `int_h`.
2. El total del año en grande, debajo `int_lab` (sin cambio). Sin pagos este año: `int_none` (sin cambio). Las filas por deuda, sin cambio.
3. Sección del ahorro, sin cajita (el número grande sin caja, como lo aprobado el 5 nov):
   - ahorro > 0: `int_save` arriba, el ahorro en grande;
   - ahorro ₡0 (mismas condiciones que hoy: el plan dura más de un mes y tiene intereses después de este): `int_same` en negrita, en vez del número;
   - una o varias deudas no terminan con solo el mínimo: `int_never` o `int_never_n` en negrita, sin filas de comparación.
4. Filas «Con tu plan» (`int_plan`) y «Solo el mínimo» (`int_min`) con los intereses a la derecha; debajo del rótulo, en gris chico, `int_end` con `tlIn(meses)`. No van en el caso «no termina».
5. Nota gris: `int_from` + espacio + `int_def`. **En el caso «no termina» no sale ninguna nota** (Wil, 16:43:26Z: «Sí, y esconder la nota C8»).
6. Si hay tasas supuestas (`aprAssumed`), en su propia línea gris: `int_guess` o `int_guess_n`. Sale también en «no termina».

Se van: `int_sec`, `int_slab`, `int_note` y el bloque «Terminás» con sus dos renglones.

| Clave | ES | EN |
|---|---|---|
| `int_h` | Tus intereses | Your interest |
| `int_save` (nueva) | Con tu plan te ahorrás en intereses | Interest your plan saves you |
| `int_end` (cambia) | terminás {t} | you finish {t} |
| `int_from` (nueva) | Desde el 1 de {month} hasta terminar. | From {month} 1 until you finish. |
| `int_def` (nueva) | Solo el mínimo: cada deuda paga su mínimo de hoy, nada más. | Only the minimum: each debt pays today's minimum, nothing more. |
| `int_guess` | La tasa de {name} la supusimos ({rate}% al año). Con la real, los números cambian. | We assumed the rate for {name} ({rate}% a year). With the real one, the numbers change. |
| `int_guess_n` | Las tasas de {names} las supusimos. Con las reales, los números cambian. | We assumed the rates of {names}. With the real ones, the numbers change. |
| `int_never` | Con solo el mínimo, {name} no termina. Tu plan sí. | With only the minimum, {name} never gets paid off. With your plan, it does. |
| `int_never_n` | Con solo el mínimo, {names} no terminan. Tu plan sí. | With only the minimum, {names} never get paid off. With your plan, they do. |
| `int_same` | Hoy pagás lo mismo que con solo el mínimo. Subí el pago y ahorrás. | Right now you pay the same as the minimum only. Pay more and you save. |

- `{t}` es `tlIn(n)` («en 3 años y 5 meses» / «in 3 years and 5 months»).
- `{month}`: el mes de la base del plan (el mes de hoy, fecha local con `localISO()`), con su nombre en el idioma de la app («noviembre» / «November»). Con reloj fijo en las pruebas.
- «Tu plan sí» es cierto porque la sección del ahorro solo sale si tu plan termina (6bf.2).
- Los números no cambian.

## 6cb · Progreso «Y» (Wil 16:41:47Z)

Orden de Progreso:
1. Título.
2. La tarjeta de las horas (`#jarHero`) **sin el dibujo del tarrito**: «91 h», «horas a casa», la frase y «Cuánto del camino llevás» con su barra, igual que hoy.
3. Tarjeta nueva «Tus intereses» (`#intCard`), donde hoy estaba el tarrito: rótulo, el total del año en grande, debajo «pagaste este año»; una fila «Con tu plan te ahorrás» con el ahorro a la derecha (solo con ahorro > 0); al final «Ver tus intereses ›», que abre la hoja de 6bf.6. Reemplaza la fila «Intereses en 2026».
4. Tu lista (igual).
5. Ahorro de emergencia (igual).
6. Fila «Tus logros · 6 de 26 ›» (igual; los stickers se quedan).
7. Fila «Historial de pagos ›» en vez de la tarjeta: abre la hoja de todos los pagos (`shPays`).
8. «¿Cómo funciona esta pantalla?» (igual).

**«Deshacer el último pago»:** hoy solo está en la tarjeta del historial de Progreso (`paysCardHTML`). En Y pasa al final de la hoja «Historial de pagos» (`shPays`), debajo de la lista, con el mismo botón y la misma confirmación. Queda a un toque más que hoy.

**El tarrito:** ya no está fijo. Sale chico solo cuando se gana un logro y después se va. Ese momento (tamaño, lugar, cuánto dura, reducir movimiento) todavía no tiene diseño: Diseño hace la maqueta aparte.

**Textos de la tarjeta (salieron en la foto que Wil eligió; falta confirmar el EN):** «Tus intereses» / «Your interest» · «pagaste este año» / «you paid this year» · «Con tu plan te ahorrás» / «Your plan saves you» · «Ver tus intereses» / «See your interest». Fila del historial: «Historial de pagos» (`history`, ya existe) con la cuenta a la derecha usando una clave que ya exista, si la hay.

**Otras cosas que cambian por esto:**
- El recorrido de Progreso (6az) usa `#jarHero` y `#stkCard`. Hay que revisar sus pasos.
- La animación del tarrito que se llena por niveles ya no se ve en Progreso.
- Fable sugiere que toda la tarjeta de intereses sea tocable, en vez del enlace «Ver tus intereses ›». No está decidido.

Medido en la maqueta, a 440 px: Progreso pasa de 2,229 a 1,785 px.

## 6cb.1 · El tarrito con el logro (Wil 16:59:30Z, «G»: hacé la maqueta)
- El aviso de logro nuevo (`ach_new`, el texto que ya existe) lleva el tarrito chico a la izquierda, dentro de la pastilla: unos 26 × 36 px, sin pasarse del alto del aviso. Sale y se va con el aviso.
- El aviso de logro dura 4 s (los otros siguen en 2.6 s): quien lee despacio tiene que leerlo y ver el tarrito (Fable).
- Con «reducir movimiento», aparece sin salto.
- Fotos: tarrito-logro-dia.jpg y -noche.jpg.

## 6cb.2 · Y2: ELEGIDA por Wil (6 nov 17:36:26Z). Reemplaza el orden de 6cb donde difiere
- «91 h» es el único número grande. Los montos de «Tus intereses» y de «Ahorro de emergencia» bajan un tamaño (1.625rem).
- En Ahorro de emergencia, las dos cajitas pasan a dos filas finas con ›: «Siguiente paso · faltan ₡12,308 ›» y «Entradas y salidas · 0 ›». La tarjeta baja de 507 a 418 px, y Progreso de 1,799 a 1,701 px.
- Sin texto nuevo. Fable: «Entradas y salidas 0» se ve raro en las dos versiones.
- Fotos: progreso-Y-vs-Y2-dia.jpg y -noche.jpg (izquierda Y, derecha Y2).
