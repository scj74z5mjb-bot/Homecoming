# F9 · «Confirmar pago» con un IBAN no hace nada y no avisa

Commit revisado: 67d7f8b (v7.51). Línea: `app/index.html:1563`, `payConfirm`. Base: 9666926 (v7.50).

## Veredicto

**Confirmado, pero no es regresión de v7.51 y no tiene arreglo invisible.**
- El código sale con `return` sin escribir nada en `#pPrev` ni mostrar un toast. Lo reproduje.
- Con el mismo IBAN, v7.50 ya hacía lo mismo: no pasaba nada y no avisaba (lo frenaba el control de precisión g3-X1 de v7.50).
- Lo que v7.51 cambió son los casos en que v7.50 **guardaba basura**. Ahora esos casos tampoco hacen nada y tampoco avisan.
- Gravedad: baja. Para que pase, alguien tiene que pegar 20 dígitos o más en «Monto total pagado». Escribir «0» y tocar «Confirmar pago» ya fallaba igual de callado desde antes.
- Esto ya estaba decidido: el spec (nota v7.50 a2 y V750-5) dice que ese pago «no se guarda, igual que hoy uno en 0». El rechazo con mensaje está en la lista b (b1-1, con los textos b2-1 y b2-2 de `docs/investigacion/2026-09-30/campos/PLAN.md`) y espera la decisión de Wilmer.

## Qué hice

1. Leí `payConfirm` en HEAD y en 9666926. Lo introdujo el commit `1c5bb36` («Arreglo: un pago de 20 dígitos o un IBAN pegado ya no se guarda», V750-5). Ese commit agregó una sola condición, que no avisa:
   `if(!(Math.max(tot,i,ins)<1e19)||['pTotal','pInt','pIns'].some(k=>$(k)&&$(k).value.replace(/\D/g,'').length>=20))return;`
   `upd()`, que arma la vista previa, no cambió. Sigue diciendo «Bajan ₡X de …» aunque el pago se vaya a rechazar.
2. Escribí `repro.py`. Hace la bienvenida con reloj fijo (2026-09-30) a 390 px y toca el botón real «Ya pagué» de Hoy. Llena «Monto total pagado», toca «Confirmar pago» y lee cuatro cosas: si se guardó el pago, si la hoja sigue abierta, si `#pPrev` muestra un aviso y si sale un toast.
3. Corrí el mismo script contra HEAD y contra v7.50 (`v750app/app/`, sacado con `git archive 9666926 app`).

## Salida (`repro.out`)

| Caso | v7.50 | v7.51 (HEAD) | Vista previa antes de tocar (las dos versiones) |
|---|---|---|---|
| IBAN `CR05015202001026284066`, saldo 3.500.000 | no guarda, sin aviso | no guarda, sin aviso | «Bajan ₡3,500,000 … 637 horas» |
| IBAN con espacios, saldo 3.500.000 | no guarda, sin aviso | no guarda, sin aviso | igual |
| IBAN, saldo 512.000 (múltiplo de 128.000) | **guarda**: salda la deuda entera, total 5,0e18 y 6 stickers (pay1, ontime1, h8, h40, debt1, debtall) | no guarda, sin aviso | «Bajan ₡512,000 … 93 horas» |
| SMS pegado «Pago ₡50.000 a CR05…» | **guarda ₡50,00005** (pay1, ontime1) | no guarda, sin aviso | «Bajan ₡50 …» |
| `00000000000000050000` (20 dígitos con ceros) | guarda ₡50.000 | no guarda, sin aviso | «Bajan ₡50,000 …» |
| 22 nueves | no guarda, sin aviso | no guarda, sin aviso | «Bajan ₡3,500,000 …» |
| control «0» | no guarda, sin aviso | no guarda, sin aviso | «Bajan ₡0 …» |
| control «180.000» | guarda | guarda | «Bajan ₡180,000 …» |

«Sin aviso» quiere decir cuatro cosas a la vez: la hoja sigue abierta, `#pPrev` no tiene `.warn`, no hay toast y `#pPrev` dice lo mismo que antes de tocar. No hubo errores de consola en ninguna de las 16 corridas.

Cómo leer la tabla:
- El escenario del hallazgo («pega un IBAN en Total») ya pasaba en v7.50 con cualquier saldo que no sea múltiplo de 128.000. Por eso `regresion_v751 = false`.
- Lo nuevo de v7.51 es más limitado. Tres entradas que v7.50 guardaba (dos mal y una bien) ahora no hacen nada y no avisan: el IBAN con saldo múltiplo de 128.000, el SMS pegado y los 20 dígitos con ceros adelante. Solo la de los ceros adelante era un monto bien entendido, y nadie escribe eso.
- La vista previa engañosa no es nueva. Ya en v7.50 decía «Bajan ₡3.500.000» con el IBAN, y eso agranda la confusión: la persona lee que salda la deuda y el botón no responde.

## Por qué no escribí un parche

Arreglarlo es mostrar algo nuevo, o sea un cambio visible (regla 1 de CLAUDE.md; el spec v7.50 dice que «rechazar montos que no se entienden con un mensaje» espera decisión de Wilmer, lista b). Hay tres opciones:
1. **Mostrar `pay_bad`**, que ya existe. Era lo que proponía la a2 del PLAN. Su texto («Los intereses y las pólizas no pueden ser más que el pago.») es falso para un IBAN que está solo en Total. No lo recomiendo.
2. **Texto nuevo b2-1 `num_bad`** («No entendí ese monto. Escribilo solo con números, por ejemplo 150.000.» / «I couldn't read that amount. Use numbers only, for example 150,000.»). Sería el arreglo b1-1 `numOk()`, aplicado también a `payConfirm`. Si se pone un tope, b2-2 `num_big`. Necesita spec, ES/EN y la aprobación de Wilmer.
3. **Que `upd()` use la misma condición que `payConfirm`**: en vez de «Bajan ₡X», la vista previa muestra el aviso de la opción 2, o queda vacía. Esto también se ve.

Recomiendo 2 y 3 juntas, dentro de b1-1. Así el «0» y el IBAN avisan los dos, y la vista previa no promete un pago que no se va a guardar.

## Archivos
- `repro.py`: reproducción contra HEAD y v7.50.
- `repro.out`: salida completa en JSON más el resumen.
- `v750.html`, `v750app/`: la app de 9666926.
- Sin `parche.diff` ni `prueba.py`: el arreglo cambia algo visible.
