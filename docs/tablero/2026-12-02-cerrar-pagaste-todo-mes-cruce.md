# Cerrar «¿Pagaste todo?» en una fila del mes siguiente: el pago queda sin mes (fila K321). Cruce con los votos (Tablero, 2 dic 2026, 04:50Z = 10:50 p. m. del 1 dic, hora de Costa Rica)

Fuentes leídas a esta hora:
- `docs/HOMECOMING-v7-SPEC.md` en la punta de lni42k f366e3c4 (bajado 04:43Z): 6t.8 (líneas 3615 a 3626), 6bo.0 (tabla de votos, D5 y D8), 6bo.6 regla 7 (línea 8153), 6bo.7 reglas 1 y 2, 6v8.122 punto 10 c (línea 9667) y 6v8.129 punto 1.
- El caso es del Constructor (mensaje de 04:42:58Z, por la directora). Tablero no lo corrió.

## El caso

Estado t18/p006, reloj 30 oct. En la fila de noviembre de Visa, la persona anota «Ya pagué» de ₡50,000 y sale «¿Pagaste todo?».
- Con «No»: el pago guarda el mes 2026-11, y el 5 nov la fila pide ₡60,000.
- Si cierra la hoja (Esc): el pago queda sin mes y cuenta en octubre. El 5 nov la fila pide ₡110,000, porque los ₡50,000 adelantados no cuentan para noviembre.
- Causa, según el Constructor: `closeSheet` llama a `payCommit` sin `P.mes`.

## ¿Son votos y cubren el caso?

| Regla | ¿Voto de Wil? | Qué dice | ¿Cubre? |
|---|---|---|---|
| 6t.8 A | Sí. Wilmer, project chat, 28 oct 20:19:01Z: «ok toma la recomendada entonces». La opción decía: «A (recomendada): guarda el pago como «No, me falta pagar». Lo que anotó no se pierde.» | Punto 2: cerrar la pregunta de cualquier forma (tocar afuera, arrastrar, atrás, Esc) «es lo mismo que tocar «No, me falta pagar»: el pago se guarda como lo escribió». Punto 6: «es la misma rama que «No»». | Sí, en lo que importa: cerrar = «No». No nombra el mes, porque es del 28 oct y el campo `mes` llegó con la v7.114 (11 nov). |
| 6bo.6 regla 7 y 6bo.7 regla 1 | Sí. D5, Wilmer, 21 oct 09:24:13Z (audio transcrito): «Tanda: 1 B2 · 2 B·a · 3 D · 4 B · Choques A». Lo que leyó de 2 B·a: «cuenta para el mes de la fila; la fecha no cambia el mes». D8 (14 oct 20:19Z, «Aprobar todo») es la F1 que 2 B·a cambia. | 6bo.6 regla 7: «¿Pagaste todo?» y «Sí, era todo» funcionan igual en una fila del mes siguiente, con su mes. 6bo.7 regla 1: el pago de una fila del mes siguiente guarda `mes: 'AAAA-MM'`. | Sí: el pago de una fila del mes siguiente cuenta para ese mes. |

Juntas cubren el caso tal cual. Cerrar es «No». «No» en una fila de noviembre guarda el mes de noviembre. Entonces cerrar en esa fila también guarda noviembre. Con lo de hoy, el mismo pago cambia de mes según cómo se cierre la hoja. Eso choca con «es lo mismo que tocar «No»» y con «cuenta para el mes de la fila». Lectura de Tablero: es un error contra dos votos, no hace falta un voto nuevo. Sin texto nuevo.

## ¿Algún voto dice otra cosa sobre cerrar sin contestar?

- **6v8.122 punto 10 c (K298, Wil, 2 dic 00:50:36Z, «Guardar lo escrito y preguntar»):** «Si se cierra sin contestar: queda lo escrito, sin `to` y sin aviso». Es de otra hoja («¿A qué deuda fue?» en «Cambiar mi pago»), y también guarda lo escrito. No choca.
- **6v8.129 punto 1 (K287, Wil, 1 dic 22:35:20Z):** pone «cerrar la pregunta sin contestar» junto a «No, me falta pagar» como casos de una fila no pagada. Va en la misma dirección.
- **6t.8 punto 5:** si la app se cierra o se recarga con la pregunta abierta, el pago no se guarda. Es otro caso (no es cerrar la hoja) y no cambia.
- No encontré ningún voto que diga que cerrar la hoja deja el pago sin mes o lo cuenta en el mes de la fecha.

## Lo que no comprobé

- No corrí el caso. Las cifras son del Constructor.
- No leí el código (`closeSheet`, `payCommit`).
- Desde cuándo pasa: según el Constructor, desde la v7.114. No lo comprobé.
