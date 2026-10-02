# R6-08 · manifiesto: `lang: es-CR` con la descripción en inglés

**Estado:** listo (con una nota para Wilmer, abajo).

## Qué pasaba
`app/manifest.webmanifest` decía `"lang": "es-CR"` y `"description": "Your debt in hours of your life, a plan that fits, and a cushion for surprises."`. En Android, al instalar, esa descripción sale en inglés a alguien que usa la app en español. Reproducido con Playwright: la prueba nueva lee el manifiesto por la URL del `<link rel=manifest>` y falla con v7.50 (`tiene_ingles: true`).

## Qué cambié
- `app/manifest.webmanifest`: solo la descripción. Ahora dice **«Tu deuda en horas de tu vida, un plan para pagarla y un colchón para que un imprevisto no se vuelva deuda nueva.»** No es un texto inventado: es la frase con la que el repo ya describe la app en `README.md` (línea 3), palabra por palabra. `lang` queda `es-CR`, igual que `<html lang="es-CR">`.
- No lleva el comentario `/* v7.51 · R6-08 */` porque JSON no admite comentarios y una clave extra (`"_comment"`) ensuciaría el manifiesto. El rastro queda en este informe y en la prueba.
- Prueba nueva: `pruebas/v751/r6-08.py` (APP y CHROME del entorno, reloj fijo, `assert`, imprime JSON). Comprueba: `lang` del manifiesto y del `<html>` en español; la descripción sin palabras del texto en inglés y con «deuda», «horas», «vida», «colchón»; el resto del manifiesto igual (name, short_name, display, start_url, 3 íconos); cero errores de consola.

## Corridas
- `python pruebas/v751/r6-08.py` sin el parche: **falla** en el assert 2 (`description: "Your debt in hours…"`, `tiene_ingles: true`).
- Con el parche: **pasa**, todo `true`, `errores_consola: []`.
- `pruebas/invariantes.py`: i1–i8 `true`, i6_leaks `[]`, i18n 779 = 779 ok, errors `[]`.
- `pruebas/syncfix.py` (el service worker sirve `.webmanifest`): todos los valores `true`, `errores: []`.

## Lo que queda para Wilmer
- El hallazgo decía «descripción en español o `lang: en`; decide Wilmer». El pedido de esta tanda fue español. Si prefiere otra frase, es cambiar una sola línea. En iPhone no se ve; solo Android la muestra al instalar.
- El manifiesto está en `CORE` del service worker: para que los Android instalados lo bajen hace falta el subidón de caché de v7.51 (`homecoming-v7.51` en `app/sw.js`), que no incluí para no chocar con los otros parches de la tanda.
- No toqué el spec; la nota de v7.51 la escribe quien cierre la versión.

## Nota aparte
El mensaje del usuario que llegó con esta tarea («necesito que tengan scroller y zoom…») no tiene relación con R6-08 y no pude atenderlo aquí; parece de otra conversación.
