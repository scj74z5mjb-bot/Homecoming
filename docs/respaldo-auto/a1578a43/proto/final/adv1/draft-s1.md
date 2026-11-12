## 1. Arreglos de v7.51: ¿siguen haciendo lo que hacen?

**Cómo lo comprobé, en tres capas:**
1. **Código.** Por cada commit de v7.51 saqué lo que agrega (carácter por carácter) y lo busqué en HEAD (`adv1/frag.py`). 214 pedazos están tal cual. 18 no aparecen literalmente:
   - 8 los reemplazó la misma v7.51 en un commit posterior: R2-03 por F3/F4, R7-08 (2) por F2, R9-01 por F8, EN-05-T3 (2) por F10, y EN-06-T6 y V750-6 por V750-4;
   - 10 los busqué a mano. R4-02 está igual (el pedazo arrastraba un salto de línea). Los otros 9 están adaptados a la pantalla nueva: `headLabels()` en `renderOnb` y `renderWiz`, `plainIn` en `#onbIn` con la nota de la pregunta 3, `dueThisMonth` en el pago grande de Hoy A, el borrador de la bienvenida con los pasos 0–4, la entrada del nombre (ahora es el monto), el comentario de R2-09 y EN-10-T1 dentro de la regla de `openSheet` del prototipo.
   - Además, cada marca `v7.51 · <id>` del código está en HEAD al menos tantas veces como en v7.51 (`F1` y `V750-4` tienen una más: `dateWords` y `#wLeft`).
   - `sw.js` (R9-02, R9-05) y `manifest.webmanifest` (R6-08) son idénticos a v7.51 salvo el caché `v7.52`.
2. **Las 38 pruebas de `pruebas/v751/`** sobre una copia limpia de HEAD, una sola corrida, nada más corriendo: **38 de 38**, exit 0 (≈ 15 min). Los 434 `false` que imprimen son exactamente los mismos, uno por uno, que en la corrida final del integrador, y todos son datos (rechazos, `pend`, `B_queda_fuera`, «no se desborda»). Ninguna lista de errores con contenido.
3. **Las pruebas de la revisión de código F1–F6, F8 y F10** (`scratchpad/v751/cr/F*/prueba.py`), sobre HEAD. Están escritas para la pantalla de v7.51, así que cinco necesitaron cambiar cómo llegan a la pantalla o el texto que esperan (copias en `adv1/F/`; ninguna condición quitada):

| Prueba | Qué tuve que cambiar | Resultado en HEAD |
|---|---|---|
| F1 | el historial entero vive en «Ver los N pagos» (`shPays`), no en Progreso | **pasa**: 5 fechas raras salen tal cual, sin «NaN» ni «undefined», en la lista y en la hoja de la deuda, ES y EN |
| F2 | «Hasta que te paguen» se abre con su puerta (`#untilCard [data-action=until]`) | **el arreglo pasa** (el foco vuelve al botón en los 7 casos con teclado, sin anillo con mouse ni dedo, Escape devuelve el foco, un render sin hoja no lo mueve). Falla una sola condición, «la página se movió [57, 427]» en «Agregar al ahorro» con mouse y con dedo, **que falla igual en el prototipo sin la unión** (`2d409ae`). Ver M1 |
| F3 | nada | **pasa**: 0 relojes en la bienvenida y en Armá tu plan; uno solo con la hoja abierta; al cerrarla, Hoy dice «jueves 1 de octubre» |
| F4 | nada | **pasa**: 5 casos, el aguinaldo a medio escribir no se borra al cambiar el día |
| F5 | «Ya pagué» desde la tarjeta grande de Hoy A; la tarjeta se queda (6l F4) | **pasa**: Hoy rueda 2 carretes al pagar y 0 con tema, tema, `render(true)` y cambio de día; Progreso rueda una vez; ES y EN |
| F6 | nada | **pasa** (`OK F6`), dos teléfonos con `servidor/local.mjs` |
| F8 | el aviso dice «Pago anotado» (G0, verbo «anotar»), no «Pago registrado» | **pasa**: el aviso del pago se ve 2870 ms y el del ahorro 2833 ms antes de recargar; con Ajustes abierto no recarga |
| F10 | Progreso B dibuja 3 stickers, no el álbum: el `h8` no está dibujado antes de su zoom. Tal cual, falla `ok_zoom_sin_medir` (el primer zoom de `h8` mide: 25 llamadas), que es lo correcto: es la primera vez que se dibuja. Agregué el segundo zoom de `h8` y el zoom de un sticker que Progreso sí dibujó (`adv1/F/F10/prueba_adapt.py`) | **pasa**: segunda vista de Progreso 0 medidas, segundo zoom 0, zoom de un sticker ya dibujado 0, inglés mide una vez; los 216 stickers de código salen **idénticos** a v7.51 (`bbc864a`) |

**Por arreglo** (los 39 de CIERRE más sus alias R6-06 y R10-05, y F1–F6, F8, F10 con C1):

| Id | En el código de HEAD | Prueba |
|---|---|---|
| R4-03 | `payConfirm`, `debtSave`, yearly y quitar: cierra sin guardar | `r4-03` pasa |
| R4-01 | deshacer del ahorro por id | `r4-01` pasa |
| R4-02 | `syncConfirm` trae la bóveda vieja (`o.r===p.old`) | `r4-02` pasa (llega a «Sacar a los otros teléfonos» por «Tu respaldo ›») |
| R1-02 (R3-04, R5-03) | `okShared`/`okFile` con lo del prototipo (tipo `cuotas`) | `r1-02` pasa |
| R7-04 (R3-06) | borrador `KEY.onb` con los pasos 0–4 del prototipo | `r7-04` pasa (adaptada: b3 es el monto, no el nombre) |
| R7-01 (R3-05) | `wizFill` al arrancar si `wiz.edit` | `r7-01` pasa |
| R7-03 | atrás cierra «Ya uso Homecoming…» | `r7-03` pasa |
| R7-06 | `body.asking .shade{z-index:22}` | `r7-06` pasa |
| R2-04 | `dueThisMonth` en Hoy A, `shMonth` y Tu plan | `r2-04` pasa; mutación: ver sección 3 |
| R2-03 | `dayCheck`/`dayTimer` (con F3/F4) | `r2-03` pasa |
| R2-08 | `aguiYear` en `load`, pasos y acción `tab` | `r2-08` pasa |
| R2-09 | `dateWords` siempre con año (Progreso B) | `r2-09` pasa. **Pisa 6l F4: B1** |
| R2-10 (R6-06) | `date_wdm`, `date_my_plain`, `per_mo_amt` | `r2-10` pasa |
| R6-01 (R10-05) | `headLabels()` en `render`, `renderOnb`, `renderWiz` | `r6-01` pasa |
| R10-03 | `#toast role=status aria-live` | `r10-03` pasa |
| R10-04 | `aria-labelledby` en hoja, confirmación y recorrido | `r10-04` pasa, ahora con las 6 hojas nuevas del prototipo |
| R10-06 | `aria-current` y `aria-pressed` (también en cuotas y en la moneda de «Más») | `r10-06` pasa (c5 adaptado a la píldora) |
| R10-08 | `prefers-reduced-motion` en la acción `tab` | `r10-08` pasa |
| R7-08 | foco atrapado, Escape, `focKey`/`focTwin` | `r7-08` pasa (puerta de «Hasta que te paguen») |
| R6-09 | `csv` igual a v7.51 | `r6-09` pasa |
| R6-08 | manifiesto igual a v7.51 | `r6-08` pasa |
| R9-01 | `swPend`/`swFresh`/`swGo` igual a v7.51 | `r9-01` pasa |
| R9-02 | `sw.js` igual | `r9-02` pasa |
| R9-05 | `sw.js` igual | `r9-05` pasa |
| EN-03-T1 | `justPaid=false` al cambiar de pestaña; `rolled` se vacía al pagar | `en-03-t1` pasa (la tarjeta se queda, 6l F4) |
| EN-10-T1 | una hoja distinta abre arriba (`stay`) | `en-10-t1` pasa |
| EN-01-T4 | el tema guarda el aviso | `en-01-t4` pasa |
| EN-05-T3 | `stkPoly`, `stkTextW`, `stkWide` | `en-05-t3` pasa (álbum en su hoja) |
| EN-06-T6 | `field()` respeta `inputmode` | `en-06-t6` pasa; los campos nuevos (`wLeft`, `dLeft`, `dDue`) son `numeric` |
| V750-1 | `cleanName`/`icsEsc` dejan U+200D; también en el nombre de Hoy (`#hName`) | `v750-1` pasa |
| V750-2 | salario 0 entra | `v750-2` pasa |
| V750-3 | `num` igual a v7.51 | `v750-3` pasa |
| V750-4 | `plainIn` en `field()`, bienvenida, pasos 2 y 3, `dMin` y `#wLeft` | `v750-4` pasa, con el caso nuevo `cuotas` |
| V750-5 | 20 dígitos en `payConfirm` | `v750-5` pasa |
| V750-6 | `normPlan` igual | `v750-6` pasa |
| V750-7 | `rq` en `okShared`/`okFile` | `v750-7` pasa (Camino C) |
| V750-8 | `cleanPays` igual | `v750-8` pasa |
| V750-9 | `isOnbDebt` de v7.51 | `v750-9` pasa (Camino C) |
| A5b | `docs/investigacion/PLAN-PRUEBAS-BETA.md` idéntico a v7.51 | documento |
| F1 | `fmtLong` de v7.51 y la misma regla en `dateWords` | F1 pasa |
| F2 | `focKey`/`focTwin`/`SHRET` | F2: el arreglo pasa (ver M1) |
| F3, F4 | `dayWait`, `lastDay`, campo de `#view` | F3 y F4 pasan |
| F5 | `rolled` sin `||justPaid` | F5 pasa |
| F6 | `extraConfirm` y yearly con algo quitado | F6 pasa |
| F8 (y C1) | `swBusy`/`swGo` esperan el aviso | F8 pasa |
| F10 | `STK_FIT` igual a v7.51 | F10 pasa (adaptada) |
