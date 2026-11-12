# A4 — presupuestocheck.py: el CSV que «no bajaba»

**Estado:** listo. La prueba completa pasa: `OK: 512 escenarios, 41948 comparaciones`, sin errores de consola, sin fallas, y las pendientes de Wilmer (D2, D7, D9) siguen listadas aparte. Solo cambia `pruebas/presupuestocheck.py`. La app no se toca. `mathcheck.py` pasa (240 + 400 escenarios, 0 diferencias).

## Qué pasaba

No era el escenario ni la app. Era la cantidad: **la descarga número 11 en un mismo segundo se pierde.** Blink (Chromium) tiene un freno para `<a download>`: `LocalFrame::ShouldThrottleDownload()`, `kBurstDownloadLimit = 10` por segundo por página. La descarga 11 se bota en silencio: sin error de página, sin mensaje de consola, el ancla se crea y se toca, pero el evento `download` nunca llega a Playwright. Pasado un segundo desde la primera del bloque, se abre otro bloque de 10.

La prueba baja un CSV por cada uno de los 12 escenarios fijos, seguidos, con la misma página, y entre uno y otro solo hay evaluaciones rápidas: los 10 primeros caben en menos de un segundo y el 11 (F11 «CSV con ; y comillas») se pierde. Por eso el nombre del escenario despistaba: F11 solo, en página limpia, baja perfecto.

Cómo lo confirmé (scripts en esta carpeta, `dbg1.py` a `dbg6.py`):
- F1 repetido 14 veces seguidas: falla la 11, la 12 vuelve a bajar (después de los 5 s del timeout).
- 24 seguidas sin pausa: fallan la 11 y la 22. Con 100 ms entre cada una: pasan las 24.
- Sin reloj fijo: igual (falla la 11). Con `--disable-ipc-flooding-protection` (apaga el `NavigationRateLimiter`, que también es de 10 por segundo): igual, o sea, no es ese; es el de Blink para descargas.
- `presupuestotest.py` (asíncrono) baja solo 2 CSV, en contextos distintos: nunca llega a 11. Sync contra async no tiene nada que ver.

Descartado: el reloj fijo (`set_fixed_time` deja correr los timers y el freno usa `TimeTicks`, no `Date`), la pestaña, el estado de la página, `csv()` de la app (no revienta: lo llamé directo con el D de F11 y devuelve el ancla con el blob).

## Qué cambié

`pruebas/presupuestocheck.py`, +20 −4:
- `import time`.
- `DESCARGAS` (lista de cuándo se tocó «Exportar», con `time.monotonic()`, el reloj de la máquina) y `bajar_csv(pg)`: antes de tocar, si ya hubo 10 descargas y la décima hacia atrás fue hace menos de 1,1 s, espera lo que falte; después toca y devuelve la descarga. La regla queda escrita en el docstring con el nombre del freno de Chromium.
- `revisar_csv` usa `bajar_csv` en vez del `expect_download` + `click` directo. Todo lo demás (BOM, `;`, filas, resumen, pareja) igual.

Costo: en la corrida completa espera menos de 2 s en total (solo los fijos van pegados; los 8 al azar vienen espaciados por los escenarios sin pantalla).

## Qué no hay

No hay bug en `csv()` de `app/presupuesto.html`. Nadie toca «Exportar» 11 veces en un segundo; y si lo hiciera, el navegador lo frena sin romper nada. No hace falta cambio en la app ni texto nuevo.

## Cómo llegué aquí

- Supuse primero que era el reloj fijo o algo en `revisar_pantalla`; los dos quedaron descartados con scripts chicos, no por lectura.
- Lo que más pesó: el escenario que falla cambia si se cambia el orden, y el mismo escenario repetido falla siempre en la 11. Eso apunta a cantidad, no a datos.
- Duda: el nombre exacto de la constante de Blink (`kBurstDownloadLimit`) lo digo de memoria del código de Chromium; el comportamiento (10 por segundo, la 11 botada, se reabre al segundo) sí está medido aquí, y el freno de IPC (`--disable-ipc-flooding-protection`) quedó descartado en vivo.
- El margen de 1,1 s es holgado a propósito: la regla de Blink cuenta desde la primera del bloque; yo cuento una ventana deslizante de 10, que es más estricta, así nunca hay más de 10 en un segundo aunque la máquina esté lenta o rápida.
- Sesgo posible: pude haber dejado un `wait_for_timeout(150)` fijo, más corto; preferí la espera calculada porque deja escrita la causa y no depende de cuánto tarde cada escenario.
