# Las 18 pruebas viejas que ya fallaban sin la rueda (16 nov 2026)

Solo lectura: nada se arregló. Rama `claude/project-thread-lni42k`. Logs del contenedor: `/tmp/claude-0/log-*.txt` (con la rueda) y `base-log-*.txt` (8098132d, sin la rueda); las dos fallan igual.
Clases: **Desactualizada** = la v8 cambió eso a propósito (fila o spec citada). **Error real** = la v8 hace algo mal. **Dudosa** = no alcanza la evidencia; para Revisión.

| # | Prueba | Clase | Evidencia corta |
|---|---|---|---|
| 1 | nametest.py (l. 112) | Desactualizada | Busca `#yrSee` en Tu plata; está dentro de `#yearlyCard`, que tiene `tp-fuera` (escondido). Spec 6v8.1 fila 35: «Gastos del año» sale de la pantalla y se abre desde su fila. |
| 2 | ttxttest.py t6a | Desactualizada | Pide «Hasta tu día de pago ₡…»; la tarjeta dice «HASTA TU DÍA DE PAGO ₡51,292» (mayúsculas del reskin). El número está. |
| 3 | campostest.py a9 | Desactualizada (ritmo) | El 2.º «Agregar» llega ~500 ms después del 1.º y el seguro del doble clic (6v8.19, 700 ms por acción) lo frena. Sonda: con el seguro, «Préstamo Popular» no cambia; sin el seguro, queda «Préstamo pagado». Nota para Revisión: el seguro es por acción, no por formulario. |
| 4 | rtest.py r03, r05, r12, rc1 | Desactualizada | «Tu mes» de la fila 35: la última fila «Lo que te queda» (`#mnTot`) sale de la pantalla (r03 total al final, r12 raya y toque del total). r05 (renglones a 320) y rc1 (toque que no halla) son de la misma pantalla nueva; no los abrí uno por uno. |
| 5 | v7114/color.py | Desactualizada (antes «dudosa»; investigada 16 nov) | El «punto blanco» no es un error: en la v8 el número de «Tu lista» lleva el color de la deuda como relleno (`background:var(--c)`) y el borde en 0 px (`v8/css/01-corredor.css` l. 154). La prueba lee `borderTopColor` de un borde de 0 px (sale el color del texto, blanco). Sonda, demo «base»: relleno = `--ring-1/2/3` exacto, de día (rgb(82,119,199)…) y de noche (rgb(123,163,246)…). La paleta funciona (12 nombres, el actual marcado, «Listo»). |
| 6 | v7114/onb_k2a.py | Desactualizada | Las cifras que sí lee están bien: Tu plata 78,529 y la hoja del mes 78,529 = lo esperado. Falla solo donde lee Deudas: `fila_tus_deudas` y `filas` salen null (fila 31, «El camino a casa», cambió esa pantalla). |
| 7 | v751/v750-7.py | Desactualizada | No puede tocar `[data-action=sync-sheet]` (no visible): Ajustes en grupos (fila 24) lo deja en un grupo cerrado; el respaldo además está apagado para la beta. |
| 8 | qtest.py q11, q12, q15, q16, q43, q46, q49, q50 | Desactualizada | Todas buscan la lista vieja de Ajustes (`#view .set-scr .door`, `.doors`, `.card-art`): fila 24 la cambió a grupos. q13 es viejo por regla (escribe 45 y 0 en el día). |
| 10 | lista6l/l23.py | Desactualizada | Lo que mide pasa (la píldora no sale, no tapa el aviso). Falla el control «la primera pantalla sigue más abajo»: la bienvenida de la fila 28 cabe entera, así que el control ya no aplica. |
| 13 | v760test.py b-01 | Desactualizada | Pide `text-align:center` en todo `.btn`; la v8 pone los botones de las hojas como filas de acción a la izquierda con «›» (`v8/css/01-corredor.css` l. 116–118). m-02 y m-11 ya pasan (802c4f5d). |
| 14 | tui/u03.py | Desactualizada | Solo «Tu nombre» no se abre (guardar, campo y título en null); las otras 5 filas de Ajustes pasan. Con Ajustes en grupos (fila 24) esa fila queda en un grupo cerrado. |
| 17 | cazatest.py | Desactualizada (ritmo) | Con el seguro: 70 de 80 escenarios no cuadran, 66 por «no_guardo» (el 2.º guardado seguido se frena). Con el seguro apagado: 1 de 80, semilla 1029, paso 9: la prueba no halla nada en el paso 5 (`app: []`, `null`), y lo guardado `wiz.budget` = 153,000 = el modelo. Es lectura de pantalla, no una cifra distinta; Revisión puede mirar esa semilla. |
| 18 | v759test.py d1-01, -02, -04, -06, -08 | Desactualizada | Busca el rótulo «Este mes» y la v8 lo pone en mayúsculas («ESTE MES»). Las cifras coinciden: 40,000, 27,000 y 77,000 como espera; S.budget 44,655 = Hoy. El «None» sale de no hallar el rótulo. |
| 9 | cuotastest.py (l. 446) | Desactualizada (ritmo) | Con el seguro del doble clic apagado (copia aparte, `__v8DobleClic=false`) PASA. Su 2.º «Agregar» llega antes de 700 ms. |
| 11 | v751/en-01-t4.py | Desactualizada (ritmo) | Con el seguro apagado PASA. Toca «Agregar», cambia el tema y vuelve a tocar «Agregar» en menos de 700 ms. |
| 12 | listatest.py (l23, l25) | Desactualizada | l23: ver fila 10. l25: con el seguro apagado PASA (ritmo). |
| 15 | syncfix.py syn06 «tarjeta_sin_poliza» | Desactualizada (ritmo) | Con el seguro apagado PASA (89 s, todo bien). |
| 16 | v758test.py p04, p05, p09, p13, p21 | Desactualizada | p04, p05 y p21 tocan `#extraCard`: fila 26 esconde el «extra» de Hoy («Anotar» en la barra). p09 abre una fila de Ajustes (fila 24, grupos). p13: el botón lleno SÍ es el tuyo («Por Prestamo Grande» en rgb(241,179,140)); falla porque compara con el color del botón de la v7. Sigue fallando igual con el seguro apagado. |

**Nota para Revisión (seguro del doble clic, 6v8.19):** frena cualquier repetición de la MISMA acción antes de 700 ms, aunque sea otro formulario u otra deuda (campostest a9: dos deudas distintas). Una persona no llega a eso, pero 6 pruebas viejas sí. Decidir si las pruebas esperan 700 ms o si el seguro mira también el formulario.

## Resumen: 18 de 18 clasificadas
- **18 desactualizadas** (17 + color.py): la v8 cambió eso a propósito. Por fila: 24 (Ajustes en grupos), 26 («Anotar»), 28 (bienvenida), 31 (camino), 35 (Tu plata), y por las mayúsculas y los botones del reskin. 6 de ellas (campostest, cuotastest, en-01-t4, l25, syncfix, cazatest) fallan por el ritmo contra el seguro del doble clic: con el seguro apagado pasan.
- **0 dudosas:** v7114/color.py se investigó (16 nov): el punto lleva el color como relleno; la prueba lee un borde de 0 px.
- **0 errores reales confirmados.**

Para Revisión, los dos arreglos de la rueda: **21ce6660** (redibujar no pierde el día; cambiarlo cuenta para «¿Salir sin guardar?») y **802c4f5d** («Cambiar» pone el foco en la lista).
