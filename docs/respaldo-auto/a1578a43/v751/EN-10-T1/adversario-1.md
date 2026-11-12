# EN-10-T1 · adversario 1

**Veredicto: APROBADO.** El parche aplica limpio sobre `claude/dreamy-faraday-wt46rh` (9666926), arregla lo que dice el hallazgo, no rompe las pruebas cercanas y no toca textos ni reglas. Una observación menor, sin bloquear.

## Qué hace el parche
Una línea en `openSheet()`: `$('sheet').scrollTop=0` justo después de poner el HTML de la hoja. Más la prueba `pruebas/v751/en-10-t1.py`.

## 1. ¿Arregla el hallazgo? Sí
Medí con mi propio script (`adv1/medir.py`) la copia de HEAD sin parche y la versión con parche, a 320×568 salvo donde se indica. `scroll` = scrollTop de la hoja al abrir; `tituloY` = borde superior del `<h3>` en pantalla.

| Caso | Sin parche | Con parche |
|---|---|---|
| A. Ajustes al fondo → cerrar → «Hasta que te paguen» 320×568 | (la hoja cabe entera a 320 con el ejemplo base: scroll 0) | scroll 0, título 114 |
| C. Noche, Ajustes al fondo → «Debés en total» directo | scroll 306, título **−192** (escondido) | scroll 0, título 114 |
| D. Sin deudas (salario 500 000), Ajustes al fondo → cerrar → «Hasta que te paguen» | scroll 228, título **−114** | scroll 0, título 114 |
| F. Hoja de deuda al fondo → «Cambiar» | scroll 105, título **−16** | scroll 0, título 89 |
| F. Cerrar «Cambiar» → vuelve a la deuda | scroll 0 (shHist ya lo hacía) | scroll 0 |
| A. 360×780 y 390×844 | — | scroll 0, título 222 / 367 |
| E. Recargar con Ajustes bajado | la hoja no vuelve abierta (tab Hoy); la siguiente abre en 0 | igual |

«Cambiar» al campo exacto (`shSettings('sPay')`) sigue bajando al campo: la prueba nueva lo mide (`cambiar: [scrollTop>0, 'sPay']`) y pasa.

## 2. ¿Rompe algo alrededor?
- `pruebas/v751/en-10-t1.py`: pasa, ES y EN, consola limpia.
- `invariantes.py`: 8 invariantes true, I18N es 779 / en 779 ok, errores [].
- `v729test.py`: exit 0, ningún `false`, todos los `errors_*` vacíos.
- `v727test.py`: exit 0, ningún `false`, todos los `errors_*` vacíos (hojas base 390, casa 320, apretado 320, nav, demo).
- `v725test.py`: exit 0, ningún `false`, todos los `errors_*` vacíos (historial, ahorro, revisiones).
- El otro teléfono: lo que llega llama `render(true)` (línea 1955), no `openSheet`, así que una hoja abierta no se re-dibuja ni salta por este parche.

## 3. Reglas
- `grep -c '(?<' app/*.html` → 0 en los cuatro.
- `function openSheet` aparece una vez; la edición no es ambigua.
- Diccionario I18N: el diff no toca ninguna línea entre 383 y 1087; ninguna clave nueva ni cambiada. Sin texto visible nuevo.
- Sin texto de usuario nuevo en HTML: no aplica `esc()`.
- No toca números: `mathcheck.py` no aplica (no corrido).
- `app/sw.js` sigue en `homecoming-v7.50`: el parche no sube el caché. Entiendo que se sube una vez al cerrar v7.51; si este parche se publicara solo, haría falta.

## 4. Observación (no bloquea)
Las hojas que se re-dibujan en sitio con `openSheet` ahora vuelven arriba:
- **Historial del ahorro, «Deshacer»** (botón al pie de la lista): con 34 entradas, sin parche el scroll quedaba en 2166 de 2239 (cerca del botón); con parche va a 0. La persona que bajó hasta el fondo a tocar Deshacer queda arriba, donde sí ve la lista ya sin la última entrada. Con el ejemplo base (4 entradas) la hoja cabe y no se nota.
- **Ajustes, moneda** (botón bajo el pliegue a 320): sin parche ya saltaba (684 → 115); con parche 684 → 0. No es regresión nueva.
- **Gasto del año, «Ya lo pagué»**: la hoja cabe entera; sin cambio.

Si Wilmer quiere que Deshacer del ahorro conserve la posición, es un parche aparte (guardar el scroll antes de re-dibujar), no motivo para frenar este.

## Lo que hice en el worktree
- `git reset --hard claude/dreamy-faraday-wt46rh` (el worktree venía en un commit viejo, f4146a1, donde `openSheet` ni tenía `re,fo`; ahí el parche no aplicaba). Sobre 9666926 aplica limpio.
- Apliqué el parche tal cual; no cambié nada más. Mi script de medición quedó en `scratchpad/v751/EN-10-T1/adv1/medir.py`.

## Cómo llegué aquí
Supuse que «arregla» significa scroll 0 y título visible al abrir cualquier hoja desde cualquier estado, y lo medí en vez de confiar en el relato. Pesé más los casos que el arreglador no mencionó (noche, sin deudas, hoja desde otra, recargar, el otro teléfono) y busqué los lugares donde una hoja se re-dibuja en sitio, porque ahí un `scrollTop=0` incondicional sí cambia conducta. Encontré uno real (Deshacer del ahorro con lista larga) y decidí que no alcanza para rechazar: es una pérdida de posición menor en un caso raro, y el hallazgo original esconde el título en casos comunes. Duda: no probé en iPhone real; el momentum scroll de Safari podría comportarse distinto, pero `scrollTop=0` antes de abrir es lo más seguro que hay. Sesgo posible: el parche es de una línea y tiende uno a aprobarlo rápido; por eso insistí en medir sin y con parche.
