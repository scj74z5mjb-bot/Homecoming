# Revisión · «¿Ya pagaste?» (spec 6bo), tercera vuelta corta

- **Qué revisé:** el diff `893f7028..fd4adfc9` de `proto/v7114`. El spec cambia +21 −6 líneas (6bo y 6bn). La app cambia 1 línea, el arreglo de G1 (`1b32780c`).
- **Cuándo:** 11 nov 2026, 01:34Z (10 nov, 7:34 p. m. en Costa Rica).
- Los números de línea son de `app/index.html` entero (corregí los de mis informes anteriores, que estaban corridos en 1).
- **Quién:** hilo de Revisión, Opus 5.5, sin subagentes.

## En corto

B1, B2 y B3 quedaron cerrados. No encontré nada nuevo. El resumen de 85 palabras para Wil sigue exacto. El arreglo de G1 en la app da lo que pide C15 en 3 de 3 casos. Falta su prueba escrita aparte.

## B1 a B3

| # | Estado | Dónde |
|---|---|---|
| B1 Logros sorpresa | Cerrado | 6bo.7.6 nombra `s_early`, `s_double` y `s_dec`; el invariante los excluye; hay fila en la tabla; caso 15b |
| B2 Guarda de `monthEnd` | Cerrado | La tabla tiene una fila aparte con `mesDe`; el caso 19 mira «Terminás» el 1 nov y trae el mutante «guarda por la fecha» |
| B3 Pago al mes del ejemplo | Cerrado | ₡16,000 en 6bo.7.8 c y en el caso 19. Las filas (A ₡5,000 y B ₡11,000; A ₡6,000 y B ₡10,000) son las que medí (`a3c.out` de la segunda vuelta) |

Una nota para quien escriba el caso 15b: «Dos de un solo» cuenta una sola vez los pagos con el mismo `grp` (l. 3764). El caso vale si la fila de octubre y el adelanto se guardan como dos pagos sin `grp` en común. Así lo hace hoy «Ya pagué» de una fila (inferido; no hay código de 6bo para medirlo).

## El resumen para Wil

Lo comparé frase por frase con el spec de `fd4adfc9`:

| Frase | Regla |
|---|---|
| «Con “¿Ya pagaste?”, si anotás antes un pago del mes que viene, queda marcado para ese mes.» | 6bo.7.1 |
| «Ese día baja lo que debés, pero no se mueven “Terminás” ni los meses que faltan.» | 6bo.7.9 y 6bo.7.4 |
| «El 1 todo queda igual… también “Al día”, si anotaste solo lo que decía la tarjeta.» | 6bo.7.8 (a, b, c) y 6bo.7.6 |
| «Siguen por la fecha el historial, el CSV, los intereses del año y tres logros sorpresa (uno es “Madrugador”).» | 6bo.7.6 |

**Sigue exacto.** Con B2, «Terminás» también queda igual el 1 cuando el adelanto pasó la fila. La nota de App (intereses del 30 dic en 2026) también es exacta.

## G1 en la app (`1b32780c`)

```
$ python3 tofund_app.py <fd4adfc9>/app
{"app": "tfd4adfc9", "caso": "colones", "visto": "Con tu aguinaldo, te sugiero A tu ahorro ₡159,319 A Tarjeta ₡168,477 Para vos ₡72,204", ... "spec_C15": [159319, 168477, 72204]}
{"app": "tfd4adfc9", "caso": "dolares", "visto": "Con tu aguinaldo, te sugiero A tu ahorro $2,514 A Tarjeta $2,440 Para vos $1,046", ... "spec_C15": [2514, 2440, 1046]}
{"app": "tfd4adfc9", "caso": "control_colones", "visto": "Con tu aguinaldo, te sugiero A tu ahorro ₡159,319 A Tarjeta ₡168,477 Para vos ₡72,204", ... "spec_C15": [159319, 168477, 72204]}
```

- Es el arreglo que propuse: `Math.max(0,cents(...))`. Pasa de 0 de 2 a 2 de 2 casos con empate, y el control sigue bien. md5 de la app de `fd4adfc9`: `33792208…`.
- **Falta:** la prueba de 6bn.5 no está en `pruebas/v7114/`, que tiene los mismos 3 archivos de antes. Siguen abiertos P1 (`c33_centimos.py` sin H6) y P2 (`v751/r2-08.py`).
- Mis corridas de pruebas viejas son con la app de antes de este arreglo (`c6bdaa5c…`). Por la regla 6 del handoff, la lista completa va con la v7.114 final.
- 6bn.5 y 6bn.6 del spec dicen bien G1 y la pregunta G2. 6bn.2 ya trae N1 y N2.

## Fuentes

- `proto/v7114` @ `fd4adfc9`: spec y `app/index.html`. Primaria.
- Mis dos vueltas anteriores y `a3c.out`.

## Cómo llegué aquí

- Leí el diff entero. Comparé cada arreglo con su hallazgo. Volví a correr `tofund_app.py` con la app nueva.
- No corrí las 3 pruebas nuevas con la app de `fd4adfc9`. El cambio toca solo `toFund` y mi lector lo mide directo. La lista completa lo cubre antes de subir.
- **Duda:** lo del `grp` en 15b depende de cómo App guarde los pagos de la tarjeta.
