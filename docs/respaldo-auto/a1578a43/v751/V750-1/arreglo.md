# V750-1 · Emojis compuestos partidos: arreglo

Base: `claude/dreamy-faraday-wt46rh` (9666926). Parche: `parche.diff` (aplica limpio sobre esa rama; probado con `patch --dry-run` en una copia extraída).

## Qué pasaba
`cleanName` (`app/index.html`), `icsEsc` (`app/index.html`) y `cleanName` de `app/presupuesto.html` borraban el rango `\u200B-\u200F`. Ese rango trae U+200D, lo que une los emojis compuestos (familia, persona con compu, corazón en llamas, bandera arcoíris). Resultado: el emoji se partía en tu nombre, en las deudas, en los gastos del año, en el .ics y en el CSV. Guardar Ajustes partía el nombre aunque no lo tocaras.

Lo reproduje en el worktree con el script del hallazgo (`un/zwj.py` apuntado a la app sin parche): pasos 1, 2, 4, 6 y 7 partidos, igual que el informe.

## El arreglo (sin cambio visible)
En los tres lugares, `\u200B-\u200F` pasa a `\u200B\u200C\u200E\u200F`. Solo U+200D deja de quitarse. Lo demás de v7.50 se sigue quitando: caracteres de control, U+200B, U+200C, U+200E, U+200F, U+202A–U+202E y U+2066–U+2069. Un comentario `/* v7.51 · V750-1 · … */` en cada lugar. Sin texto nuevo, sin CSS, sin tocar la matemática. Regla 4: cada texto reemplazado aparecía una sola vez (verificado antes de editar). Sin lookbehind.

## Prueba nueva: `pruebas/v751/v750-1.py`
Siete casos (`SOLO=caso` corre uno). Reloj fijo, `assert`, imprime JSON, APP/PRES/CHROME desde el entorno.

| caso | qué revisa | sin parche | con parche |
|---|---|---|---|
| bienvenida | nombre escrito en la bienvenida, saludo «Hola, …» y al recargar, a 390 y 320 px | falla (U+1F469 U+1F467) | pasa (U+1F469 U+200D U+1F467) |
| ajustes | cambiar solo el día de pago no toca el nombre | falla | pasa |
| arma | Armá tu plan, cambiar solo la cuota: nombre entero en el paso, guardado y en Hoy | falla | pasa |
| nuevas | deuda nueva y gasto del año nuevo con emoji | falla | pasa |
| ics_csv | .ics y CSV con datos que ya traen el emoji | falla | pasa |
| limpieza | lo que v7.50 quitaba se sigue quitando; 4 emojis compuestos quedan enteros en cleanName e icsEsc | falla (emojis) | pasa |
| presupuesto | nombre (n1), concepto y CSV del borrador | falla | pasa |

Comprobado: sin el parche fallan los siete, cada uno en su `assert`. Con el parche pasan todos, sin errores de consola.

## Pruebas existentes (leí los valores, no solo el código de salida)
- `campostest`: rc 0. a7 igual que antes: nombre «Ana», «Tarjeta BAC» ×2, guardado, .ics y CSV limpios; a7_viejos [True, True]; sin errores.
- `nametest`: todos true, sin errores.
- `presupuestotest`: todos true; a13_csv_sin_control y a13_cut_emoji true.
- `presupuestocheck`: 512 escenarios, 41948 comparaciones, diferencia máxima 0. Pendientes D2, D7 y D9 iguales que antes.
- `invariantes`: i1–i8 true, idioma 779 = 779, sin errores.
- `onbtest`, `wiztest` (390/360/320 sin errores ni desbordes), `journey` (.ics bien formado, líneas ≤ 73 octetos), `hoytest`: sin errores.
- `mathcheck`: 240 escenarios, 0 diferencias; 400 nuevos, 0 diferencias.
- `seguridadtest` y `synctest` (copias con puerto al azar, servidor apagado al terminar): seguridadtest idéntico a la corrida de base de v7.50 salvo el código al azar; synctest todos true.

## Lo que queda abierto (no lo toqué)
1. **Spec, nota v7.50 a7.** Dice «sin caracteres de control ni invisibles». U+200D es invisible, pero ahora se queda. Sugiero agregar: «salvo U+200D, que une los emojis compuestos (v7.51)». No lo edité para no chocar con R2, que toca la misma nota (a3).
2. **Caché.** No subí `app/sw.js`. Va una vez al armar v7.51; si cada parche lo sube, chocan.
3. **Nombre hecho solo de U+200D** (lo vio `/code-review`): ahora no queda vacío y Hoy diría «Hola, » con algo invisible. No es nuevo: v7.49 dejaba pasar cualquier invisible, y v7.50 ya deja pasar U+2060, U+3164, U+00AD o U+FE0F solos (lo medí). Pegar eso a propósito es raro. Si se quiere cerrar, es un cambio aparte: «si no queda nada que se vea, el nombre queda vacío».

## Skills
- Usé `code-review` (nivel bajo) sobre el diff. Encontró lo del punto 3. No encontró nada más.
- No aplicaban: artifact-design, dataviz, docs, docx, pdf y los demás (no hay página, gráfico ni documento). El informe va en .md porque la tarea pide ese archivo.

## Cómo llegué aquí
- Supuse que el worktree tenía que partir de `claude/dreamy-faraday-wt46rh`. Venía de un commit viejo (f4146a1), así que lo moví a esa rama antes de tocar nada.
- Lo que más pesé fue que el arreglo devolviera lo de v7.49 sin abrir otra puerta. Por eso la prueba revisa también que los invisibles peligrosos (U+202E y compañía) se sigan quitando.
- Tropiezo: la herramienta de escritura convirtió los `\u200B` en caracteres reales. Lo detecté, apliqué el arreglo con un script que arma la barra invertida al correr y cambié los invisibles de la prueba por secuencias de escape. El parche no lleva ningún invisible literal (verificado).
- Duda: el render de emojis lo vi en Chromium de Linux, no en un iPhone. Lo que sí es seguro es el dato: U+200D ya no se borra.
- Sesgo posible: el hallazgo traía el arreglo sugerido y lo seguí. Lo contrasté contra v7.49 y contra la prueba a7, pero no busqué otra forma de hacerlo.
