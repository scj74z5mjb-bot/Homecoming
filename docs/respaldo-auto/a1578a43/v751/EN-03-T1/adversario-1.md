# EN-03-T1 · adversario 1 — RECHAZADO (una regresión contra el spec 6h, chica pero medida)

Worktree: `/home/user/Homecoming/.claude/worktrees/wf_781f4aea-675-58`, movido a la punta de `claude/dreamy-faraday-wt46rh` (9666926). `git apply --check` y `git apply` limpios. Diff: una línea en `render()` (app/index.html:1281) y el archivo nuevo `pruebas/v751/en-03-t1.py`.

## 1. ¿Arregla lo que dice el hallazgo? Sí
- Prueba nueva sin parche (copia de HEAD): falla en `despues` con `justPaid: True, extra: 0, focus: 0, tip: True, extra_en_app: 0`. Es exactamente el hallazgo T1.
- Con parche: pasa en ES y EN, sin errores de consola. Reproduje aparte con mi script (`adv1/medir.py`, reloj 2026-10-02 10:00): tras el pago `tip: true, focus: 0`; al volver a Hoy `extra: 1, focus: 1, tip: false`.

## 2. ¿Rompe algo alrededor? Sí, una cosa: el tarrito de Progreso ya no rueda después del pago
Spec 6h (línea 613): los carretes ruedan «…y las horas del tarrito en Progreso: **la primera vez que se abre cada pantalla en la sesión y después de cada pago**».

Medido (`adv1/medir.json`, caso A: abrir Progreso y Hoy antes, pagar en Hoy, entrar a Progreso):

| | sin parche | con parche |
|---|---|---|
| Hoy justo tras el pago | reels 6, tip | reels 6, tip |
| Progreso después del pago | **reels 2** (rueda) | **reels 0** (no rueda) |
| Hoy de vuelta | tip, sin tarjeta (el bug) | tarjeta y «Me cayó plata extra» (arreglado) |

Por qué: la única condición que hacía rodar Progreso tras un pago era `justPaid` en `if(!rolled[tab]||justPaid||rollNext)`. El parche baja `justPaid` en el render de Hoy, antes de que Progreso lo vea. Es un cambio visible (una animación aprobada en 6h) que el informe del arreglador no menciona.

Arreglo de una línea que lo resuelve, comprobado en `adv1/var/` (`adv1/medir-var.json`): en `pay-confirm` (línea 1550), junto a `justPaid=true;`, vaciar `rolled` (`for(const k in rolled)delete rolled[k];`). Con eso cada pantalla con carretes rueda una vez después de cada pago (lo que dice 6h) y el consejo sigue saliendo una sola vez: Hoy `reels 6, tip`; Progreso `reels 2`; Hoy de vuelta `extra 1, focus 1, tip false`; errores `[]`. Alternativa equivalente: bajar `justPaid` solo cuando se entra a Hoy desde otra pestaña (`lastTab!==tab`), que además arregla lo de abajo.

## 3. Observación (no bloquea sola, pero suma)
Con el parche, cualquier `render(true)` en Hoy borra el consejo y devuelve la tarjeta sin que la persona cambie de pestaña: tocar el tema (línea 2044) lo hace, medido: antes `tip: true` → después `tip: false, focus: 1`. Sin parche el consejo se quedaba. Lo mismo pasaría cuando llega el respaldo del otro teléfono (`syncNow`, línea 1955, `if(ch&&!wiz)render(true)`). «Primer render» es un disparador frágil; «primera entrada a Hoy» sería más fiel a «una sola vez».

## 4. Reglas
- `grep -c '(?<' app/*.html`: 0 en los cuatro.
- Diccionario I18N: el diff no toca las líneas 383–1087; ninguna clave nueva ni texto cambiado. invariantes: idioma 779 = 779.
- `esc()`: no hay texto de usuario nuevo en HTML. Edición única: `grep -c "if(tab==='today')justPaid=false"` = 1.
- Matemática: no se toca (no corrí mathcheck por eso; el arreglador reporta 0 diferencias).
- Caché de `sw.js` sigue en v7.50: correcto para un parche parcial, se sube al cerrar v7.51.

## 5. Suites con el parche (valores leídos)
- hoytest: 0 `false`, todos los `errors_*` `[]`.
- v725test: 0 `false`, `errors_rev*` `[]`.
- invariantes: i1–i6, i8 `true`, i18n 779/779, deshacer ok, errores `[]`.
- achtest: 0 `false`, `reel_present: 2`, `reveal_reels: 3`, errores en 390/360/320 `[]`.
- Prueba nueva: pasa con parche, falla sin él (ver 1).

## 6. Casos borde del arreglo
- Recargar: igual que volver (tarjeta, sin consejo), ES y EN.
- Noche a 320×568: tras el pago `tip`, al volver `extra 1, focus 1`, `scrollWidth` 320, errores `[]`.
- Sin deudas (`S.debts=[]`, `justPaid=true` forzado): render sin error; al recargar `focus 1`.
- Datos de ejemplo: `loadDemo` → `render()` con `tab='today'` baja `justPaid`; sin efecto raro.
- Pago desde Deudas: no existe («Ya pagué» solo vive en Hoy; acciones de Deudas: budget, dhist, edit, method, total, whatif, wiz-open). La nota del arreglador sobre ese caso es inofensiva.
- Deshacer: no hay botón de deshacer después de «Ya pagué» en v7.50, nada que probar ahí.

## Veredicto
Rechazado por el punto 2: el parche apaga una animación que el spec 6h pide después de cada pago. Se arregla con una línea más en `pay-confirm` (o bajando `justPaid` solo al entrar a Hoy desde otra pestaña); con eso y la prueba nueva ampliada para medir `.reel` en Progreso tras el pago, aprobaría.

Archivos: `adv1/medir.py`, `adv1/medir.json` (sin/con), `adv1/medir-var.json` (variante), `adv1/nueva-sin.txt`, `adv1/nueva-con.txt`, `adv1/{hoytest,v725test,invariantes,achtest}.txt`. Los `ERR_FILE_NOT_FOUND` del lado «sin» son de mi copia suelta de `index.html` sin `sw.js`, no de la app.

## Cómo llegué aquí
Supuse que la letra del spec 6h («después de cada pago») manda sobre la conveniencia del parche; si Wilmer considera que el carrete de Progreso tras un pago no importa, el rechazo baja a observación. Pesé más lo medido (reels 2 → 0) que la lectura del código. Duda: no sé si el comportamiento previo (rodar en todas las pestañas para siempre) era intencional o un efecto del mismo bug; por eso la variante rueda una vez por pantalla y no para siempre. Sesgo posible: como el arreglo propuesto es mío, pude verlo más limpio de lo que es; lo probé con el mismo script, pero no con las suites completas.
