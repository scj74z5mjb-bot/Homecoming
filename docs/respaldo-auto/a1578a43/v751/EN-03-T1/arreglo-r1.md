# EN-03-T1 · «Lo que sigue» y «Me cayó plata extra» no volvían hasta recargar

**Qué pasaba.** `justPaid` se ponía en `true` al confirmar «Ya pagué» y solo volvía a `false` al cargar la página. `vToday()` esconde la tarjeta «Lo que sigue» (con sus dos botones) y muestra el consejo mientras `justPaid` sea `true`, así que después del pago, aunque pasaras por las cuatro pestañas, Hoy quedaba sin tarjeta y sin ningún «Me cayó plata extra» en toda la app.

**Reproducido** con Playwright (reloj 2026-10-02 10:00, datos de ejemplo, ES y EN): después del pago y de las 4 pestañas, `justPaid=true`, 0 botones «extra» en la app, consejo visible. Igual que el hallazgo.

**Arreglo (una línea en `render()`, `app/index.html`):** después del bloque de los carretes, `if(tab==='today')justPaid=false;` con el comentario `/* v7.51 · EN-03-T1 · … */`. El consejo sale en el primer render de Hoy tras el pago (una sola vez, como pide el spec línea 81); al volver a Hoy desde otra pestaña la tarjeta regresa con «Ya pagué» y «Me cayó plata extra», sin consejo. Solo se baja cuando se renderizó Hoy: si el pago se hace desde Deudas, el consejo todavía sale la primera vez que se entra a Hoy. Sin texto nuevo, sin cambio de diseño, la matemática no se toca, sin lookbehind.

**Prueba nueva:** `pruebas/v751/en-03-t1.py`. Falla sin el parche (`despues.extra=0, justPaid=true`) y pasa con él; comprueba también que un segundo pago vuelve a dar el consejo una vez y que recargar queda igual que volver. Sin errores de consola.

**Pruebas existentes corridas con el parche, valores leídos (0 `false`, errores `[]`):** hoytest, v725test, invariantes (i18n 779/779), mathcheck (0 mismatches en 240+400), achtest, v727test.

**No hice:** subir el caché de `app/sw.js` (regla 3): va una vez al cerrar v7.51, no por cada parche. Tampoco toqué el spec: la línea 81 sigue valiendo tal cual («solo en esa sesión y solo después de un pago»); el informe 03 decía «lo decide Wilmer», pero el LEEME sección 4 ya lo lista como arreglo sin decisión y la tarea lo pidió así.

**Nota del worktree:** venía en el commit viejo f4146a1; lo moví a 6ed1d74 (punta de `claude/dreamy-faraday-wt46rh`) antes de tocar nada. El parche aplica limpio ahí (`git apply --check`).

## Cómo llegué aquí
Supuse que «una sola vez» significa el primer render de Hoy, no la sesión entera; es la lectura que resuelve el hallazgo sin texto nuevo. Pesé más dejar la bajada solo en Hoy (para no perder el consejo si se paga desde Deudas) que bajarla en cualquier render. Revisé que `checkAchievements` solo hace toast y no re-renderiza, así que el consejo no se pierde antes de verse. Duda: Wilmer podría preferir que el consejo dure toda la sesión y que solo vuelva la tarjeta; eso sí pediría cambiar la hoja de Hoy y su decisión. Sesgo posible: confié en que el LEEME resume bien al informe 03, que era más cauto.
