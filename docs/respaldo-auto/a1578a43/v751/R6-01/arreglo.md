# R6-01 (y R10-05) · Tema y Ajustes con aria-label fijos «Tema» y «Ajustes» también en inglés

**Estado: listo.** Parche en `parche.diff` (aplica limpio sobre `claude/dreamy-faraday-wt46rh` en 6ed1d74). No hay cambio visible: solo los `aria-label` del encabezado.

## Reproducido
Playwright, app recién abierta (bienvenida) y después con la app en inglés: `aria-label="Tema"` y `aria-label="Ajustes"` en el sol/luna y el engranaje, en las 4 pestañas, la bienvenida y Armá tu plan. `<html lang>` sí cambiaba a `en`.

## Arreglo (app/index.html, 7 líneas)
- Dos claves nuevas, ES y EN: `aria_theme: "Tema: {state}" / "Theme: {state}"` y `aria_settings: "Ajustes" / "Settings"`. El `{state}` sale de las claves que ya existían `th_light` («Claro»/«Light») y `th_dark` («Oscuro»/«Dark»). Paridad 781 = 781.
- Una función `headLabels()` junto a `ICON_SUN`/`ICON_MOON`: pone el ícono (lo que ya hacían los tres `$('themeIcon').innerHTML=…`) y los dos `aria-label` con `t()`.
- `renderOnb`, `render` y `renderWiz` llaman `headLabels()` en vez de cambiar solo el ícono. Así el botón se actualiza al cambiar idioma, al tocar el tema (que ya llama `render(true)`) y al recargar.
- Comentarios `/* v7.51 · R6-01 · … */` en el diccionario y en la función. Sin lookbehind; no hay texto de usuario en juego (no hace falta `esc()`).
- El HTML fijo de las líneas 354–355 no se tocó: `render()` corre al cargar y lo reemplaza antes de que se vea.

Decisión que tomé: el botón dice el tema **que está aplicado** (`isDark()`: Claro u Oscuro), no la opción de Ajustes (Auto/Claro/Oscuro). El ícono muestra sol o luna según lo aplicado, y con «Auto» decir «Auto» no le dice nada al lector. Si Wilmer prefiere «Tema: Auto», es cambiar `isDark()?'th_dark':'th_light'` por `'th_'+S.theme`.

No subí el caché de `app/sw.js` (regla 3): son varios parches de v7.51 a la vez y el número lo sube quien junte todo, una sola vez.

## Prueba nueva: pruebas/v751/r6-01.py
Reloj fijo 2026-09-30, APP y CHROME del entorno, `assert`, imprime JSON. Revisa: bienvenida en ES y EN; las 4 pestañas en EN tras cambiar el idioma en Ajustes; tocar el tema cambia «Theme: Light» ↔ «Theme: Dark»; recargar; Armá tu plan y tocar el tema adentro (sigue en el wizard); volver a ES; tema Auto con el sistema de noche («Tema: Oscuro»); `i18nCheck().ok` y las dos claves en ambos idiomas; cero errores de consola.
- Sin el parche: falla en la primera aserción (`{'tema': 'Tema', 'ajustes': 'Ajustes', …}`).
- Con el parche: pasa, `errores_consola: []`.

## Pruebas existentes (leídas, no solo el código de salida)
- `invariantes.py`: i1–i8 true, `i6_leaks: []`, i18n 781/781 ok, undo ok, tour ok, `errors: []`.
- `journey.py`: `welcome_theme_x1/x2_fast/welcome_en_theme/reload_after_theme_still_welcome` true, `toggle_failures: []`, `errors: []`.
- `onbtest.py`: todo true, `en_lang: en`, `errors_es/errors_en: []`.
- `mathcheck.py`: 240 escenarios 0 mismatches, 400 nuevos sin mismatches, `split_sum_bad: 0`.
- `botonestest.py`: 16 combinaciones, 0 fuera, 0 cortados, sin errores de consola.

## Cómo llegué aquí
- Supuse que «mismo texto en ES» aplica a Ajustes («Ajustes») y que para el tema el pedido explícito de decir cuál está puesto manda: en español el aria-label pasa de «Tema» a «Tema: Claro». No es texto que se vea en pantalla; solo lo oye el lector.
- Pesé más el patrón de claves con `{state}` (regla 7: nada pegado a mano) frente a poner solo `t('set_theme')` como propone R10-05, porque así el botón sí dice el tema.
- Duda: mi elección de tema aplicado vs. opción «Auto». Lo dejo dicho arriba con el cambio de una expresión.
- El mensaje relayado del usuario («que tengan scroller y zoom, con el navegador no sirve») no habla de este hallazgo; no lo apliqué a nada.
- Sesgo posible: probé solo en Chromium; lo de VoiceOver sigue siendo por razonamiento, igual que en R6.
