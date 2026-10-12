# El tipo de cambio: ¿por dónde llega (X1-a), dónde se ve (X1-b) y cuándo (X1-c)?

Nombre: Tipo de cambio
Type: grilling
Blocked by: —
Lo lleva: Diseño, con Wilmer.
Frena: v7.73 Dólares (flexible). X1-c «a» lo pondría en una versión propia antes de la beta; el orden de App lo pone en la v7.73.

## Question

El tipo de cambio: ¿por dónde llega (X1-a), dónde se ve (X1-b) y cuándo (X1-c)?

## Contexto

- `docs/investigacion/2026-10-12/propuesta-spec-X1-tipo-de-cambio.md` §6 (rama de Diseño). X1-a recomienda una función propia en Netlify que le pide el tipo al BCCR y, si falla, a Hacienda.
- Los términos (23) solo hacen falta si X1-a es «a» o «b». Conviene leerlos antes de decidir (ver el punto siguiente y el paso 23).
- Ojo al decidir: buena parte de lo que gana (a) es el BCCR. Si después los términos no dejan usarlo, la función queda pidiéndole solo a Hacienda; ahí (c), el teléfono directo a Hacienda, hace lo mismo sin servidor, pero Hacienda ve la IP de cada teléfono (§3).
- Wilmer, 10 oct (libro X1): «yo quería que pudiéramos estar haciendo daily calls del api del bccr».
