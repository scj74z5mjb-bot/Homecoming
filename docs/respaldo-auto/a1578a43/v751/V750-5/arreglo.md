# V750-5 · arreglo (rc-03, «a2 incompleto»)

Base: `claude/dreamy-faraday-wt46rh` en 9666926. Worktree `wf_781f4aea-675-79`. Parche: `parche.diff` (aplica limpio sobre la rama; también encima de V750-1+V750-2 y encima de V750-3).

## Qué cambia
Una línea en `payConfirm` (app/index.html:1546), sin texto ni diseño nuevo:

```js
if(!(Math.max(tot,i,ins)<1e19)||['pTotal','pInt','pIns'].some(k=>$(k)&&$(k).value.replace(/\D/g,'').length>=20))return; /* v7.51 · V750-5 · … */
```

- Total, intereses o póliza de 20 dígitos o más no se guardan. Es lo que ya dice el spec (nota v7.50 a2).
- **Me aparté del arreglo sugerido (solo `≥ 1e19`), y explico por qué.** El spec dice «20 dígitos o más (o un IBAN pegado)». Un IBAN tico sin «CR» empieza con 0 cuando el dígito de control va de 02 a 09: `CR05015202001026284066` vale 5,0e18, debajo de 1e19. Con solo `≥ 1e19`, ese IBAN pegado en Total y en Intereses se seguía guardando (lo vi en la prueba). Por eso también cuento los dígitos que la persona escribió. Dejé el `≥ 1e19` para que el arreglo cubra todo lo que pedía la sugerencia (19 nueves se leen como 1e19).

## Hallazgo extra (v7.50, lo cierra la misma línea)
**Un IBAN pegado solo en Total saldaba la deuda entera** cuando el saldo es múltiplo de 128.000 (512.000, 640.000, 1.024.000; el «Préstamo Popular» del ejemplo tiene 6.400.000). A esa escala la resta sale exacta y el chequeo de precisión de v7.50 no lo atajaba. Resultado: saldo 0 y stickers regalados (`debt1`, `debtall`, `h8`, `h40`). Evidencia: `iban-base.json` y `sin-iban.out`.

## Prueba nueva: `pruebas/v751/v750-5.py`
APP y CHROME salen del entorno. Usa assert, reloj fijo (2026-09-30 10:00, -06:00) e imprime JSON. `SOLO=bienvenida|poliza|iban|control` corre una parte.
- **bienvenida (390 y 320):** 22+22, 20+20, 22+21 e IBAN+IBAN no se guardan. `S.earned` sigue vacío, Hoy no dice «pagado el», y recargar no cambia nada.
- **poliza:** total y póliza de 22 cifras, y total e intereses de 25 cifras, en un préstamo con póliza.
- **iban:** IBAN solo en Total (también con espacios) con saldo de 512.000 desde la bienvenida, y en el préstamo de 6.400.000 del ejemplo.
- **control:** ₡180.000 con ₡60.000 de intereses, y ₡215.000 con 80.000 de intereses y 18.000 de póliza, se guardan exactos.

Sin el parche (stash con etiqueta, solo de `app/index.html`): bienvenida, poliza e iban fallan; control pasa. Con el parche pasa todo, sin errores de consola. Salidas: `sin-*.out` y `con-parche.out`.

## Pruebas existentes (leí cada valor)
- `campostest.py`: pasa; a2_malos, a2_normal y a2_saldo308 igual que antes; errores [].
- `mathcheck.py`: 240 + 400 escenarios, 0 diferencias.
- `invariantes.py`: todo true; i8_badPaymentRejected true; paridad 779/779.
- `v725test.py`, `achtest.py`, `hoytest.py`, `v727test.py`, `v710.py`: todo true. Los `false` de v710 son los esperados (la póliza no sale en tarjetas).
- `syncfix.py`: corrido con un puerto al azar; todo true y errores [].
- `stktest.py`: **falla `drop_ok` (4 stickers caen en vez de 3), igual con y sin el parche** (`stktest-base.out`). No viene de este arreglo. stktest no fija el reloj (hoy es 1 de octubre); el sticker de más probablemente sea `s_early`. Queda para otro ticket.

## Lo que no toqué (necesita decisión de Wilmer o de otro ticket)
- **Debajo de 20 dígitos el spec deja pasar.** 18 nueves en Total y en Intereses todavía se guardan con capital 0 y dan pay1 y ontime1. Un Total de 16 a 18 nueves salda la deuda: lo que sobra va a intereses (regla de v7.25), igual que con un pago apenas más grande que el saldo. Bajar la línea (por ejemplo a 16 dígitos, donde los números dejan de ser exactos) no cambia nada visible, pero cambia el número que dice el spec: lo decide Wilmer.
- rc-04 (la vista previa promete y «Confirmar» no hace nada): es V750-4. Si `upd()` va a usar «la misma condición que `payConfirm`», conviene sacar esta línea a una función.
- Caché de `sw.js`: no lo subí. Ningún parche hermano lo sube; se sube una vez al juntar v7.51.
- V750-3 y V750-1 chocan entre sí en `app/presupuesto.html:141` (no me toca; lo vi al probar si mi parche aplica encima).

## Cómo llegué aquí
- Supuse que «20 dígitos» del spec habla de lo que la persona escribe, no del valor del número. Por eso cuento dígitos y además dejo `≥ 1e19`.
- Pesé más que el spec nombra el IBAN que seguir la sugerencia al pie de la letra. Mi propia prueba mostró que la sugerencia sola dejaba pasar el IBAN.
- Duda: contar dígitos también rechaza ceros a la izquierda raros (20 dígitos que valen ₡5). Nadie escribe así un pago.
- Duda: en el sondeo de 16 a 19 cifras hubo un caso que no entendí (18+18 con saldo 512.000 no se guardó; con 3.500.000 sí). No lo perseguí porque está fuera del arreglo.
- Sesgo posible: después de ver el IBAN saldar una deuda, me pudo tentar ampliar el arreglo. Me quedé en la línea que ya dice el spec.
