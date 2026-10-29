# Las 43 filas abiertas del libro de Diseño, contra el spec y la app (29 oct 2026)

Lo hizo un agente del rápido, solo lectura, contra `docs/DECISIONES.md` de `claude/investigacion-finerd`, el spec y `app/index.html` de `beta-prueba` (v7.80.1, ce42b63d), `docs/ESTADO.md` de App y los commits. «HECHO» = está en el spec y en el código publicado; no se miró en el iPhone. Tablero comprobó a mano 6 filas (W47 `--red:#E32C1E` en la app; W19 en spec 6m.13 e y Q16; X1 en la tabla de versiones, «Sale de la beta»; W38 en la nota de la v7.50; N-T8 en 1e0d556a; T7, 26 claves `stk_`). Las filas que siguen abiertas tienen su fila en `docs/PENDIENTES.md`.

Son 43 filas del libro más X1, que va dentro de PM: 44 en la tabla. Resultado: 25 HECHO (TB y O5 con evidencia floja: TB es este mismo trabajo; O5 solo dice «ya arreglado»), 6 REEMPLAZADO, 12 ABIERTO, 1 NO SÉ. Corrección de Tablero después de la revisión: X2 y X4 no están abiertos del todo; Wil dijo «done todo bien» el 15 oct 00:21:41Z (para-el-libro). Falta solo la captura de X4.

| código | clasificación | evidencia | qué falta |
|---|---|---|---|
| W2 | HECHO | Spec 6n.8: «ya se cumple en la v7.64», un renglón a 320–440 px. | Nada. |
| W4 | HECHO | Spec 6n.10 g, «W4 c»; clave `pay_hint`; v7.65 015aad15. | Nada. |
| W6 | HECHO | Spec 6n.10 n: «No entran… el panel W6». | Nada. No se encontró la cita exacta de su «a». |
| W7 | HECHO | Spec 6m.13 b: moneda como fila en Ajustes, monedas de 44 px. | Nada. |
| W8 | HECHO | Spec 6m.9: sin borde ni relleno; v7.64 (bdb43b91). | Nada. |
| W10 | HECHO | Spec 8f 3 «B» (17 oct) y 6m.1 h; `apr_note` en Hoy. | Nada. Solo vuelve la tasa supuesta. |
| W11 | HECHO | Spec 8f 4 «A» y 6m.1 i; `sav_hero_zero`, `eb_fund`. | Nada. |
| W19 | ABIERTO | Spec 6m.13 e y Q16: «va con el respaldo, después de la beta». | Con el respaldo (PENDIENTES P031). |
| W23 | HECHO | Spec 6l punto 14; 0fee61c0; v7.61 af7540fe. | Nada. |
| PM | HECHO | PM2–PM7, PM10–PM13, PM15 en 8f 1–14 (v7.64, v7.65). PM9 salió de la beta (6o). PM14 en v7.61 y 6m.4 g. | X1, abajo. |
| X1 | REEMPLAZADO | Spec, tabla de versiones: «v7.73 Dólares · Sale de la beta» (Wil, 14 oct 6:21 p. m. CR, «todo lo recomendado»; T059). | Después de la beta (P012). |
| I1 | ABIERTO | Sin respuesta de Wil; commits f56d3768 y 2b76b0b4. | Wil decide (P036). |
| TB | HECHO | Rama `claude/tablero` y `docs/PENDIENTES.md`. | Nada. |
| O1 | HECHO | Spec 6n.5 «O1 a»; v7.65.1 3846381c. | Nada. |
| O3 | HECHO | Spec 6m L32, 13b-a/b; 3bb56de7. | Nada. |
| O4 | HECHO | Spec 6n.4 d; `mn_o_fund_to` = «Por apartar» (8baadfb5). | Nada. |
| O5 | HECHO | La fila dice «ya arreglado / Nada». | Nada. |
| O6 | HECHO | Spec 6n.3; `f_budget` = «Lo de más, a tus deudas». | Nada. |
| S1 | HECHO | Spec 6o.1 (C1, C2): «Por día», «Redondeado». | Nada. |
| S2 | REEMPLAZADO | Spec 6u.3: salen «Por semana» y «Esta semana» (Wil 29 oct 00:27:31Z, «1A 2B 3Sí 4B»); f57a8929. | Nada. |
| L32 | HECHO | Spec «6m L32», 6m.7, 6m.9–6m.11; v7.64. | Nada. |
| W35 | ABIERTO | F7 hecho (6e8). F9: el IBAN ya no se guarda (V750-5), pero sin aviso. | Wil decide (P037). |
| W38 | ABIERTO | Nota de la v7.50: «espera decisión de Wilmer: lista b». | Mostrarle los textos (P038). |
| W42 | HECHO | D10 «Anotar un pago extra» (v7.58); «cuota/mínimo» según el tipo (6l F3 D1, f4ceb635). | Nada. |
| W44 | NO SÉ | El ¢ hecho (v7.31); «Por semana» salió; no hay decisión sobre el reparto automático de «Me cayó plata extra». | Wil dice (P039). |
| W45 | ABIERTO | El respaldo sigue apagado en la beta. | Después de la primera tanda (P031). |
| W46 | ABIERTO | Peso «Después de beta» (Wil, 20 oct 03:04:09Z). | Después de la beta (P040). |
| W47 | HECHO | «A: rojo vivo» (Wil 20 oct 03:04:04Z); 015aad15; `--red:#E32C1E` de noche. | Nada. |
| W49 | HECHO | Valores por defecto aceptados el 28 sep, construidos en v7.34. | Nada. |
| W50 | REEMPLAZADO | Wil 16 oct 06:44:01Z: «En cuanto a no tener servidor, creo que mejor» (T065, T066). | Sueltos: «restaurar el respaldo», «gratis o PRO» (K018). |
| N58-5 | HECHO | Spec 6n.2: «36%» sin espacio; 940a1537, 015aad15. | Nada. |
| N-T8 | HECHO | 1e0d556a y 20b0a4bd (6 oct), con lo recomendado. | El spec dice todavía «Espera decisión» (K019). |
| N-T6 | REEMPLAZADO | Spec 6m.1 g: «Ver de dónde sale» salió de Hoy. | Nada. |
| X2 | HECHO | Wil, 15 oct 00:21:41Z: «done todo bien» (para-el-libro de Tablero). El spec todavía dice «todavía no hecha». | Poner el spec al día. |
| X3 | REEMPLAZADO | U5 sale de la beta (Wil 14 oct, «todo lo recomendado»; T059, T062). | Nada. |
| X4 | ABIERTO | Wil, 15 oct 00:21:41Z: «done todo bien», sin captura. El spec pide la captura para revisar `inst_s1`–`inst_s3`. | La captura (P014). |
| RAYAS-PRESTAMO | HECHO | Spec 6p.9 c (Wil 21 oct 09:13:12Z, «A»); d1ce4718. | Nada. |
| 70-Q1 | HECHO | Wil 27 oct 09:03Z, «1 Sí»; fcfd6c4b; 6q.10. | Nada. |
| YAPAGASTE-BINARIO | ABIERTO | Wil 27 oct 09:03Z «4 A y que le vuelva a recordar en 3 días por última vez»; no hay «Recordame» en la app. | App (P006). |
| LIQUID-GLASS | ABIERTO | Para la app nativa. | P008. |
| T4 | ABIERTO | El texto `wz_type_cuo_h` «lo decide la foto del estado de cuenta»; sin foto. | Wil (P014). |
| T6 | REEMPLAZADO | Spec 6q.1: el buzón y la app nativa no entran (PF2c A). | Nada para la beta. |
| T7 | HECHO | 26 stickers en la app; v7.61. | `CLAUDE.md` viejo (K020). |
| T10 | ABIERTO | Spec 6n.14 c (Wil, 20 oct, «65-P5 A»): propuesta en diciembre. | P013. |

**Lo que no se revisó:** nada en un iPhone ni en Safari; las respuestas originales de Wil (solo las citas copiadas en el spec, el libro y los avisos); `NOTAS §10`, `revision-O-3.md`, `LENGUAJE.md` ni `plan-maquetas-a-app.md` completos. Si un «HECHO» depende solo de una maqueta, queda sin comprobar.
