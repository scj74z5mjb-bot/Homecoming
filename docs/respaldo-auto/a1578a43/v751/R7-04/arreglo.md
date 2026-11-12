# R7-04 · Recargar en la bienvenida ya no vuelve al paso 0 (v7.51)

**Estado:** listo. Sin cambio visible, sin texto nuevo, sin tocar el motor.

## Qué pasaba
`onbStep` y `onbData` vivían solo en memoria y `onb-lang` cambiaba `S.lang` sin guardar. Recargar en cualquier paso de la bienvenida (o después de «Borrar todo», R3-06) volvía al paso 0, en el idioma del teléfono, con nombre y montos en cero. Reproducido con Playwright antes de tocar nada (los seis casos de la prueba nueva fallan con la app de `HEAD`).

## Qué cambié (`app/index.html`, 3 ediciones, cada una sobre un texto único)
1. `onbDraft()` junto a `wizDraft()`: mientras `onb()`, guarda `{s:onbStep, d:onbData, l:S.lang}` en `KEY+'.onb'`; si no, lo borra. `render()` la llama al inicio, igual que a `wizDraft()`. Así se cubre cada paso, cada cambio de idioma, «Borrar todo» (deja paso 0 con el idioma actual) y se limpia sola al entrar a la app, al cargar un ejemplo o al conectar con código.
2. El `input` de `#onbName` también guarda el borrador (el nombre a medio escribir vuelve).
3. Al arrancar, después de `load()`: si `onb()`, se lee el borrador con validación: montos `+x` finitos y > 0 o 0; nombre `cleanName(...).slice(0,30)` (sale por `esc()` como ya salía); paso acotado a lo ya respondido (`debt>0 ? (pay>0 ? (sal>0 ? 5 : 4) : 3) : 2`, y nunca negativo); idioma solo si es `es` o `en`. Todo en `try`, como los demás accesos a `localStorage`.

No toqué `reset` ni `onb-lang`: con el borrador escrito en `render()` no hace falta. No toqué la parte (b) del hallazgo (formulario de Armá tu plan): es otro arreglo.

## Prueba nueva: `pruebas/v751/r7-04.py` (usa `assert`, reloj fijo, `APP`/`CHROME` del entorno, imprime JSON, `SOLO=b2` corre uno)
- b1 · English → recargar: sigue en inglés (`S.lang`, `<html lang>`, botón marcado).
- b2 · «Ana», 500000, 60000 → recargar en el salario: paso 4, «Paso 3 de 3», mismas respuestas; atrás muestra 60000; el resultado da 91 h con el nombre; al entrar, `S` correcto y el borrador borrado; recargar sigue en la app.
- b3 · nombre a medio escribir vuelve.
- b4 · app en inglés → «Borrar todo» → recargar: bienvenida en inglés, paso 0, respuestas en cero.
- b5 · borrador roto o malicioso (JSON inválido, montos con HTML/1e400/negativos, paso 5 sin salario, paso negativo, nombre con `<b>`, arreglo en vez de objeto): arranca sin errores, paso acotado, nada se ejecuta; y un borrador válido en inglés retoma el resultado con las horas correctas.
- b6 · con la app ya armada, un borrador viejo se ignora y se borra.

Sin parche (copia de `HEAD:app/index.html` por `APP=`): los 6 casos fallan con `AssertionError`. Con parche: pasa completa, `errores: []`.

## Pruebas existentes corridas con el parche (valores leídos, no solo el código de salida)
onbtest, journey, nametest, invariantes (i18n 779/779, ok), v734test (`reload_keeps_wizard`, `draft_cleared` en true), hoytest, campostest, mathcheck (240 + 400 escenarios, 0 desajustes). Ningún `false` inesperado, ningún error de consola.

## Para quien integre
- `app/sw.js` sigue en `homecoming-v7.50`: lo subo a v7.51 quien junte los cinco parches, una sola vez (regla 3), para no chocar entre parches.
- Spec: falta la nota «v7.51» al estilo de la de v7.50 (línea ~890) diciendo que la bienvenida se retoma al recargar. El hallazgo lo marcaba como cambio de comportamiento; la conducta nueva es la que CLAUDE.md ya promete.
- Parche: `parche.diff` en esta carpeta; aplica limpio sobre `claude/dreamy-faraday-wt46rh` (6ed1d74), comprobado con `git apply --check` sobre un índice temporal de esa rama.

## Cómo llegué aquí
- Supuse que el modelo correcto es el borrador de Armá tu plan (`wizDraft` en `render()`), porque el hallazgo y CLAUDE.md lo señalan; guardar el idioma dentro del borrador, en vez de `save(true)` en `onb-lang` y `reset`, evita escribir `S` de muestra bajo `KEY` y arregla R3-06 de paso. Pesé más no tocar `reset`.
- Pesé la validación al leer: es lo mismo que se pide a lo que llega de otro teléfono (v7.45); la cota del paso evita un resultado con salario 0.
- Dudas: `onbWarned` no se guarda; si la persona vio el aviso de «pagás más de lo que te llega» y recarga, lo verá una vez más. Lo dejé fuera por mínimo. No probé en iPhone real: la recarga de iOS al volver del banco es la motivación, pero la simulé con `reload()` en Chromium.
- Sesgos: al escribir la prueba yo mismo, pude cubrir lo que arreglé y no lo que no vi; por eso metí los casos de borrador roto y el de la app ya armada, que no salen del hallazgo.
