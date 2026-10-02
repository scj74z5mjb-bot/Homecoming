## Menores (no bloquean)

- **M1 · La única condición de F2 que falla es de la prueba, no de la app.** «La página se movió [57, 427]» en «Agregar al ahorro», con mouse y con dedo:
  - falla igual en el prototipo sin la unión (`2d409ae`);
  - en v7.51 no pasaba porque ahí el botón está arriba (scroll 0);
  - lo medí (`adv1/probe/salto.py`, `tapa.py`). Después de `scroll_into_view_if_needed`, el botón queda en 741–844 y la barra de pestañas empieza en 764. En el centro del botón está `nav`. La app no llama ningún `scrollBy`, `scrollTo` ni `scrollIntoView`: es Playwright el que vuelve a bajar la página para poder hacer clic, antes de abrir la hoja.
  Si F2 pasa a `pruebas/`, el caso tiene que llevar el botón al centro antes de medir.
- **M2 · Lo que la unión decidió y el spec no dice (regla 1).** El spec no tiene una nota de v7.52 (la unión). Sin escribir quedan:
  - el monto a medio escribir de la bienvenida que vuelve al recargar (`e9178b1`; antes, en v7.51, volvía el nombre);
  - la hoja que se redibuja o a la que se vuelve ya no salta al primer campo (`917fad0`);
  - la tarjeta del pago de Hoy A que se queda después de «Ya pagué» (EN-03-T1 adaptado);
  - la píldora del idioma sin `aria-pressed` (R10-06 adaptado).
  Ninguno pisa al prototipo ni a v7.51, pero son cambios que se ven o se oyen.
- **M3 · F7 de v7.51 ya está construido por el prototipo.** v7.51 dejó F7 («al volver a una hoja madre, abre arriba y no donde estabas») esperando a Wilmer porque cambia lo que se ve. El prototipo (`SHCUR.y` en `closeSheet`) ya vuelve a donde estabas, y la unión lo conserva. El spec 6l no lo nombra. Hay que avisarle a Wilmer que esa decisión ya está tomada en el código del prototipo.
- **M4 · 7 claves sin uso por idioma, de antes de la unión:**
  - del prototipo: `ob_name_hint`, `ob_name_label`, `ob_skip`, `ob_reveal_worth_name`, `until_body`, `until_gap`;
  - de v7.51: `per_mo_short`.
  La unión no agregó ninguna.
- **M5 · Las pruebas F de la revisión de código no están en `pruebas/`.** Viven en el scratchpad y están escritas para la pantalla de v7.51: cuatro no corren tal cual sobre la unión (F1, F2, F5, F10) y una espera el texto viejo (F8). Las copias adaptadas están en `adv1/F/`. Si se quieren como red para lo que sigue (spec 6l G toca `openSheet`, el recorrido y el scroll), conviene pasarlas a `pruebas/`.
- **M6 · `CLAUDE.md`.** El «Estado» sigue en v7.51 y no nombra la unión (v7.52) ni el prototipo; `primerusotest.py` no está en la lista de pruebas. Ya lo dijo el integrador.
- **M7 · Dos pruebas fijan pasos viejos.** `r7-04` b4 y `v750-2` ponen `onbStep=5` para el resultado de la bienvenida (ahora es el 4). Funciona porque `renderOnb` muestra el resultado con cualquier paso de 4 en adelante, pero `en-01-t4` sí se cambió a 4. Conviene dejarlo igual en las tres.
