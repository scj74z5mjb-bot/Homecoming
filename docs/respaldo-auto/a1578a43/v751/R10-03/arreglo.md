# R10-03 · El aviso (toast) se anuncia al lector de pantalla y al irse sale del árbol (v7.51)

**Estado:** listo. Sin cambio visible, sin texto nuevo, sin tocar el motor ni el diccionario.

## Qué pasaba
`<div class="toast" id="toast">` no tenía `role` ni `aria-live`: VoiceOver no anuncia «Último pago deshecho.» cuando sale. Y `toast()` solo quita la clase `on`, que maneja `opacity`; el nodo quedaba en `visibility:visible` con el texto adentro, así que el árbol de accesibilidad seguía trayendo el aviso viejo en cualquier pestaña.

Reproducido con Playwright antes de tocar nada (`repro.py` en esta carpeta): `attrs: [null, null]`; 3,5 s después del aviso `["toast","visible","0"]`, el texto seguía en el `aria_snapshot` y en 2 nodos del árbol de CDP.

## Qué cambié (`app/index.html`, dos textos de anclaje únicos)
1. Línea 366: `<div class="toast" id="toast" role="status" aria-live="polite"></div>`.
2. Después de `.toast.on{…}` (línea 146 nueva):
   `.toast:not(.on){visibility:hidden;transition:opacity .3s,transform .3s,visibility 0s .3s} /* v7.51 · R10-03 · … */`

Es el mismo patrón de `.sheet:not(.open)` (línea 296): el fundido de salida de 0,3 s queda igual (opacidad y desplazamiento), y al terminar el nodo pasa a `hidden`, que lo saca del árbol. Al volver a `.on` manda la transición de `.toast` (`.3s`), sin retraso: aparece igual que antes. Un `role="status"` ya implica `aria-live="polite"`; lo pongo explícito porque el hallazgo lo pide y no cuesta nada.

No toqué `toast()` ni borré el texto: no hace falta para el árbol y borrarlo cambiaría el fundido (se iría sin letras). Tampoco `.touring .toast` (solo mueve la posición).

## Prueba nueva: `pruebas/v751/r10-03.py` (usa `assert`, reloj fijo, `APP`/`CHROME` del entorno, imprime JSON, `SOLO=c1` corre uno)
- c1 · `role="status"` y `aria-live="polite"` desde el HTML.
- c2 · el camino del hallazgo: Progreso → «Deshacer el último pago» → «Deshacer». Con el aviso puesto: `toast on`, `visible`, opacidad 1 y el texto de `t('undo_done')`. 3,5 s después: clase `toast`, `hidden`, opacidad 0, y el texto no está en `aria_snapshot` ni en el árbol de CDP (`Accessibility.getFullAXTree`); tampoco después de ir a Hoy.
- c3 · control: mientras se ve (a 0,4 s y a 1,5 s) sigue visible, opaco y en el árbol; el arreglo no lo calla ni lo esconde antes de tiempo.
- c4 · dos avisos seguidos: el primero queda escondido, el segundo vuelve a mostrarse visible (también de noche) y luego se esconde.

Sin parche (copia de `HEAD:app/` por `APP=`): c1, c2 y c4 fallan con `AssertionError`; c3 pasa (es el control). Con parche: los 4 pasan, `errores_consola: []`. Salidas en `sin_parche.out` y `con_parche.out`.

## Pruebas existentes corridas con el parche (valores leídos)
Ver `suite.estado` y los `.out` en esta carpeta: invariantes, journey, achtest, v725test, botonestest, mathcheck. (Resumen al final de este archivo.)

## Para quien integre
- `app/sw.js` sigue en `homecoming-v7.50`: lo sube a v7.51 quien junte los parches, una sola vez (regla 3).
- Pendiente aparte y fuera de este hallazgo: el texto del aviso queda en el `div` escondido (no se ve ni se lee). Si algún día se quiere limpiar, `toast()` puede vaciar `textContent` al terminar la transición; no lo hice porque no hace falta.

## Cómo llegué aquí
- Supuse que «sale del árbol» se mide con `visibility:hidden` en Chromium (aria_snapshot y CDP lo confirman); en VoiceOver real no lo pude probar, pero `visibility:hidden` es lo que usa la propia app para las hojas.
- Pesé más no cambiar nada visible: dejé el fundido exacto de 0,3 s y no vacié el texto.
- Duda: la transición de `.toast` es `transition:.3s` (todas las propiedades); al volver a `.on`, `visibility` cambia de una vez, y c3/c4 lo confirman.
- Sesgo posible: seguí al pie el «arreglo mínimo» del hallazgo sin buscar otro; me pareció correcto y es el patrón que ya existe.

## Resumen de la suite (con parche, valores leídos)
- invariantes: i1–i8 en `true`, `i6_leaks: []`, i18n 779/779 `ok: true`, deshacer ok, `errors: []`.
- journey: `wiz_form_kept`, `wiz_budget_kept: "90000"`, `demo_survives_reload: true`, `toggle_failures: []`, `errors: []`.
- achtest: `toast_after_pay: "Logro nuevo: Primer pago anotado"` (el aviso sigue leyéndose mientras está), `count_text: "9 de 26"`, errores a 390/360/320 `[]`.
- v725test: 12 listas de errores vacías, ningún `false`.
- botonestest: 6 combinaciones (320/360/390 × día/noche), `fuera: []`, `cortado: []`, errores `[]`.
- mathcheck: 240 escenarios, 0 desajustes; 400 nuevos `{}`; `split_sum_bad: 0`.
