# Las 18 pruebas viejas que ya fallaban sin la rueda (16 nov 2026)

Solo lectura: nada se arregló. Rama `claude/project-thread-lni42k`. Logs del contenedor: `/tmp/claude-0/log-*.txt` (con la rueda) y `base-log-*.txt` (8098132d, sin la rueda); las dos fallan igual.
Clases: **Desactualizada** = la v8 cambió eso a propósito (fila o spec citada). **Error real** = la v8 hace algo mal. **Dudosa** = no alcanza la evidencia; para Revisión.

| # | Prueba | Clase | Evidencia corta |
|---|---|---|---|
| 1 | nametest.py (l. 112) | Desactualizada | Busca `#yrSee` en Tu plata; está dentro de `#yearlyCard`, que tiene `tp-fuera` (escondido). Spec 6v8.1 fila 35: «Gastos del año» sale de la pantalla y se abre desde su fila. |
| 2 | ttxttest.py t6a | Desactualizada | Pide «Hasta tu día de pago ₡…»; la tarjeta dice «HASTA TU DÍA DE PAGO ₡51,292» (mayúsculas del reskin). El número está. |
| 3 | campostest.py a9 | Desactualizada (ritmo) | El 2.º «Agregar» llega ~500 ms después del 1.º y el seguro del doble clic (6v8.19, 700 ms por acción) lo frena. Sonda: con el seguro, «Préstamo Popular» no cambia; sin el seguro, queda «Préstamo pagado». Nota para Revisión: el seguro es por acción, no por formulario. |
| 4 | rtest.py r03, r05, r12, rc1 | Desactualizada | «Tu mes» de la fila 35: la última fila «Lo que te queda» (`#mnTot`) sale de la pantalla (r03 total al final, r12 raya y toque del total). r05 (renglones a 320) y rc1 (toque que no halla) son de la misma pantalla nueva; no los abrí uno por uno. |
| 5 | v7114/color.py | Dudosa | Cada deuda tiene el MISMO color en anillo, pedazo e historial, pero no es el token de la v7.114 (p. ej. Tarjeta A rgb(202,157,51) donde espera el 4). En «Tu lista» el punto sale blanco rgb(255,255,255): puede ser error real. |
| 6 | v7114/onb_k2a.py | Desactualizada | Las cifras que sí lee están bien: Tu plata 78,529 y la hoja del mes 78,529 = lo esperado. Falla solo donde lee Deudas: `fila_tus_deudas` y `filas` salen null (fila 31, «El camino a casa», cambió esa pantalla). |
| 7 | v751/v750-7.py | Desactualizada | No puede tocar `[data-action=sync-sheet]` (no visible): Ajustes en grupos (fila 24) lo deja en un grupo cerrado; el respaldo además está apagado para la beta. |
| 8 | qtest.py q11, q12, q15, q16, q43, q46, q49, q50 | Desactualizada | Todas buscan la lista vieja de Ajustes (`#view .set-scr .door`, `.doors`, `.card-art`): fila 24 la cambió a grupos. q13 es viejo por regla (escribe 45 y 0 en el día). |
| 10 | lista6l/l23.py | Desactualizada | Lo que mide pasa (la píldora no sale, no tapa el aviso). Falla el control «la primera pantalla sigue más abajo»: la bienvenida de la fila 28 cabe entera, así que el control ya no aplica. |
| 13 | v760test.py b-01 | Desactualizada | Pide `text-align:center` en todo `.btn`; la v8 pone los botones de las hojas como filas de acción a la izquierda con «›» (`v8/css/01-corredor.css` l. 116–118). m-02 y m-11 ya pasan (802c4f5d). |
| 14 | tui/u03.py | Desactualizada | Solo «Tu nombre» no se abre (guardar, campo y título en null); las otras 5 filas de Ajustes pasan. Con Ajustes en grupos (fila 24) esa fila queda en un grupo cerrado. |
| 18 | v759test.py d1-01, -02, -04, -06, -08 | Desactualizada | Busca el rótulo «Este mes» y la v8 lo pone en mayúsculas («ESTE MES»). Las cifras coinciden: 40,000, 27,000 y 77,000 como espera; S.budget 44,655 = Hoy. El «None» sale de no hallar el rótulo. |
