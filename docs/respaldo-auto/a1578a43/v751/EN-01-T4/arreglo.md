# EN-01-T4 · tocar el tema borraba el aviso de la bienvenida (v7.51)

**Hallazgo:** `docs/investigacion/2026-09-30/ingles/01-bienvenida.md`, T4. Con el aviso «pago mayor que el salario» en pantalla, tocar el tema dejaba `#onbErr` vacío pero `onbWarned=true`: el siguiente toque pasaba a la revelación sin que la persona viera el aviso.

**Reproducido** con Playwright (Chromium 1194, es-CR y en-US, reloj fijo 2026-10-02): sin el parche `#onbErr` queda `''` después del tema; también `#wErr` en el paso de deudas de Armá tu plan.

**Arreglo mínimo** (`app/index.html`, `case 'theme'`, una sola edición, comentario `/* v7.51 · EN-01-T4 · … */`): antes de `render(true)` se guarda el `textContent` de `#onbErr`, `#wErr` y `#syErr` si tienen algo, y al final del caso se repone. Igual que ya se hacía con los campos escritos (`keep`). Sin texto nuevo, sin cambio visible, sin tocar el motor.

**Prueba nueva:** `pruebas/v751/en-01-t4.py` (APP y CHROME del entorno, assert, reloj fijo, JSON; `SOLO=t4a` corre uno).
- t4a: aviso de pago > salario, es-CR y en-US → tema → aviso igual, paso 4, campo «300000»; al escribir se borra como antes.
- t4b: error «Poné un monto mayor que cero» → tema → se queda, paso 2.
- t4c: Armá tu plan, «Falta cuánto debés» → tema → se queda y el nombre también; con «No la sé» marcada (el `change` que se vuelve a disparar) tampoco se pierde; al escribir se borra.
- t4d: respaldo, «Conectar» con código malo → el botón del tema queda bajo la sombra (`elementFromPoint` = `shade`), así que el tema solo cambia desde el sistema; ahí el error y el campo se quedan.

**Con y sin parche:** t4a, t4b y t4c FALLAN sin el parche (`despues_tema: ''`) y PASAN con él. t4d pasa en los dos: `render(true)` no vuelve a dibujar la hoja, así que `#syErr` nunca se perdía; lo dejo como guarda y `syErr` en la lista por si una hoja algún día se redibuja con el tema.

**Suite existente (leída, no solo el código de salida):** onbtest (todo true, errors []), wiztest (errors_390/360/320 [], layout_problems []), journey (welcome_theme_x1/x2, typed_value_kept, wiz_form_kept, toggle_failures [], errors []), invariantes (i1–i8 true, I18N 779/779 ok, errors []), mathcheck (0 mismatches). Sin errores de consola.

**Parche:** `parche.diff` (2 archivos). La rama `claude/dreamy-faraday-wt46rh` avanzó un commit (spec 6l) pero `app/index.html` y `pruebas/` son iguales al HEAD del worktree, así que aplica limpio. Falta subir el caché en `app/sw.js` cuando se junte la tanda v7.51 (regla 3; no lo hice aquí para que los parches no choquen entre sí).

## Cómo llegué aquí
- Supuse que `syErr` también se perdía porque el pedido lo nombra; medido, no se pierde (la hoja no se redibuja). Lo digo en vez de callarlo.
- Pesé más la medida en página (`textContent`, `onbStep`, `onbWarned`) que la descripción del hallazgo.
- Duda: el toque del tema con la hoja abierta no existe (la sombra tapa el botón); si en el iPhone real sí se toca, la guarda cubre.
- Sesgo: reusé el patrón `keep` que ya estaba en ese `case` en vez de pensar otra forma; es el cambio más chico y Wilmer ya lo aprobó antes para los campos.
