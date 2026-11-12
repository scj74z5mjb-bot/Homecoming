# R10-06 · El lector sabe qué opción quedó elegida (v7.51)

**Estado:** listo. Sin cambio visible, sin texto nuevo, sin tocar el motor ni el diccionario.

## Qué pasaba
Las cuatro pestañas, los seis grupos `.seg` (idioma en la bienvenida, tipo en Armá tu plan, tipo en la hoja de deuda, «Cada año / Una sola vez», idioma y tema en Ajustes) y los tres grupos `.chip` (orden de ataque, ¿Y si…?, moneda) solo cambiaban la clase `on`. VoiceOver leía cuatro botones iguales y no sabía cuál estaba activo.

Reproducido con Playwright antes de tocar nada (`repro.py`): `[["tab on", null], ["tab ", null], ...]`.

## Qué cambié (`app/index.html`, 14 textos de anclaje únicos, sin sw.js)
- `renderNav()`: la pestaña activa lleva `aria-current="page"`; las otras, nada. Ahí va el comentario `/* v7.51 · R10-06 · … */`.
- Cada botón de `.seg` y cada `.chip` lleva `aria-pressed="true|false"` calculado con la misma condición que la clase `on` (9 sitios de dibujo).
- Los tres `.seg` que cambian sin volver a dibujar (`wiz-type`, `yrep`, `dtype`) ahora ponen `aria-pressed` junto al `classList.toggle('on')`. El botón de tema en Armá tu plan repone «Préstamo» con `tb.click()`, así que pasa por el mismo camino y queda bien.
- No usé `role="radio"` (patrón del paso 4) porque cambiaría el rol de botones que ya existen; `aria-pressed` es lo que pide el hallazgo y no toca nada más.

## Prueba nueva: `pruebas/v751/r10-06.py` (assert, reloj fijo, APP/CHROME del entorno, JSON, `SOLO=c1` corre uno)
- c1 · pestañas: al tocar cada una, solo esa lleva `aria-current="page"` (4 botones, se comprueban las 4 y la vuelta a Hoy).
- c2 · Ajustes: idioma (2), tema (3) y moneda (5): cada `aria-pressed` coincide con la clase `on`, exactamente uno en `true`, y cambia al tocar (tema oscuro, `$`, English).
- c3 · Deudas: «Orden de ataque» (2) y los chips de ¿Y si…? (4), antes y después de tocar.
- c4 · los `.seg` que no se vuelven a dibujar: `#dType`, `#yRep`, `#wType`, cada uno antes y después de tocar; y `#wType` después de cambiar el tema dentro de Armá tu plan.
- c5 · bienvenida: Español / English.
- Sin errores de consola en ninguna.

Sin parche (`APP=` a una copia de `HEAD:app/index.html`): c1–c5 fallan con `AssertionError` (`sin_parche.out`, `sin_parche_c*.out`). Con parche: las 5 pasan, `errores_consola: []` (`con_parche.out`).

## Pruebas existentes corridas con el parche (valores leídos, `.out` en esta carpeta)
- mathcheck: 240 escenarios, 0 mismatches, 400 nuevos sin mismatches, `split_sum_bad: 0`.
- invariantes: i1–i6, i8 en `true`, `i6_leaks: []`, i18n es 779 / en 779 `ok: true`, deshacer ok, confirmación ok, recorrido ok, `errors: []`.
- journey: todo `true`, `toggle_failures: []`, ics 3 eventos / 5 alarmas, `errors: []`.
- wiztest: `errors_390/360/320: []`; los `false` del JSON son datos (bandera «No la sé», `banner`).
- botonestest: `fuera: []` y `cortado: []` en los 10 bloques, `errores: []` en todos; las `columnas` son informativas y los assert de anchos pasaron.
- v729test: ninguna lista de errores con contenido, ningún `false`.

## Para quien integre
- `app/sw.js` sigue en `homecoming-v7.50`: lo sube a v7.51 quien junte los parches, una sola vez (regla 3).
- El parche aplica limpio sobre `claude/dreamy-faraday-wt46rh` (`6ed1d74`); lo verifiqué con `git apply --check`.
- Nota: el pedido relayado por el harness («que tengan scroller y zoom…») no tiene que ver con este hallazgo; no lo toqué.

## Cómo llegué aquí
- Supuse que la verdad para el lector es la misma condición que decide la clase `on`; por eso la prueba compara `aria-pressed` contra `classList.contains('on')` en cada botón, no contra un valor fijo.
- Pesé más no cambiar roles ni HTML visible: `aria-pressed` y `aria-current` no alteran CSS ni texto.
- Duda: en VoiceOver real no lo probé; en Chromium los atributos están y se actualizan. `aria-pressed` con `setAttribute(..., boolean)` da «true»/«false» como cadena, que es lo que ARIA espera.
- Sesgo posible: seguí el arreglo mínimo del hallazgo tal cual; no evalué si `role="tablist"` sería mejor para las pestañas porque cambia más de lo pedido.
