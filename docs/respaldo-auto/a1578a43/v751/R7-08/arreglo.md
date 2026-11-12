# R7-08 · Teclado: la hoja atrapa el foco, Escape la cierra y el foco vuelve

**Estado:** listo (parche y prueba nueva verificados con y sin el cambio). Las suites existentes quedaron corriendo cuando el harness cerró el turno: ver «Pendiente».

## Qué se reprodujo
Con `pruebas/v751/r7-08.py` sobre la rama tal cual (`claude/dreamy-faraday-wt46rh`, 6ed1d74): al abrir «Hasta que te paguen» con Enter, `document.activeElement` se queda en `#untilCard` (`foco_al_abrir: 'fondo:untilCard'`). Escape no hace nada y al cerrar el foco cae en BODY. Igual que describe R7.md.

## Arreglo (app/index.html, sin cambio visible, sin textos nuevos)
1. `#sheet` lleva `tabindex="-1"`; CSS `#sheet:focus{outline:0}` para que no aparezca ningún anillo nuevo.
2. `openSheet`: si la hoja no estaba abierta, guarda quién la abrió en `SHFOC`; pone `inert` a `.app` (encabezado y `#view`) y a `.tabs`; después de abrir enfoca `#sheet` con `preventScroll`. El foco al primer `input` a los 300 ms queda igual que antes. (Enfocar antes de agregar `.open` no funciona en Chromium: la hoja está fuera de pantalla por el `translateY(105%)`.)
3. `closeSheet`: al cerrar del todo quita `inert` y devuelve el foco a `SHFOC` (o a `$(id)` si se volvió a dibujar), nunca a `body`.
4. `keydown`: `Escape` con hoja, confirmación o recorrido abiertos hace `navBackOne();navSync()` (lo mismo que atrás o arrastrar).

Nuevo estado global: `SHFOC`. Comentarios `/* v7.51 · R7-08 · … */` en cada punto. No toqué `sw.js`: el caché lo sube quien cierre v7.51 para no chocar con los otros parches.

## Prueba nueva: `pruebas/v751/r7-08.py`
Reloj fijo, 390×844, es-CR, `assert`, JSON. Sin el parche falla en la primera aserción (`foco_al_abrir`). Con el parche:
- `foco_al_abrir: sheet`; Tab ×20 nunca cae en `.app` ni `.tabs` (17 en la hoja, 3 en BODY: el salto al navegador en headless), la pestaña sigue en Hoy;
- Escape cierra, `navLevels()===0`, foco en `untilCard`;
- abierta con clic y cerrada tocando el fondo: el foco también vuelve a `untilCard`;
- Ajustes con Enter: el foco termina en un `input` de la hoja; Escape cierra y devuelve el foco al botón de Ajustes;
- Escape con confirmación responde «no» (`[askOpen(), resultado] = [false, false]`); Escape durante el recorrido lo cierra; Escape sin nada abierto no cambia nada;
- cero errores de consola.

## Pendiente
- Las suites `v729test v727test journey invariantes hoytest botonestest wiztest campostest mathcheck` estaban corriendo (script `correr.sh`, salidas en `*.txt` de esta carpeta) cuando el harness pidió cerrar; no alcancé a leer sus valores. Riesgo concreto a revisar: alguna prueba que toque con Playwright un botón de `.app` o `.tabs` mientras hay una hoja abierta (con `inert` ya no recibe eventos, aunque antes tampoco: el `shade` lo tapaba).
- Nota: por error maté todos los procesos `chrome` de la máquina una vez (`pkill -f chrome-linux/chrome`) mientras buscaba un cuelgue que resultó ser de mi prueba (`evaluate` devolvía la promesa de `ask()`). Si otro agente vio una prueba cortada cerca de las 23:35 UTC, fue eso.

## Cómo llegué aquí
- Seguí el arreglo mínimo que propone R7.md casi literal; la única variación es enfocar `#sheet` siempre (no solo cuando no hay `input`), para que el lector de pantalla entre al diálogo de una vez.
- Elegí `inert` sobre `.app` y `.tabs` en vez de un ciclo de Tab a mano: menos código y sirve también para VoiceOver. `inert` no existe en Safari < 15.5: ahí Tab sigue saliendo, pero nada se rompe.
- Dudas: si algún flujo abre una hoja con un `input` del fondo enfocado, al cerrar el foco vuelve a ese `input` (en iPhone no abre el teclado sin gesto, así que lo di por aceptable).
- Sesgo: probé casi todo con datos de ejemplo y una sola hoja de cada tipo; las hojas apiladas solo las cubre la lógica (`SHFOC` no se sobreescribe si la hoja ya estaba abierta), no una prueba.
