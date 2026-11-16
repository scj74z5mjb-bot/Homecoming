# Para «el paso» (unir la v8 con la v7.116) · notas del constructor principal (rama claude/project-thread-lni42k)

Al día: 14 nov 2026, ~14:45Z. Lo hace App. Esta lista dice qué trae la v8 que puede chocar y qué falta.

## Pendiente, sin hacer en la v8 (a propósito)
- **Los arreglos de la v7.115 y la v7.116 no están en la v8.** La directora pidió no portarlos antes del paso (Revisión, punto 4). Chocan en unos 9 archivos.
- **Nombre:** hoy `APP_V='8.0-vista2'` y el caché es `homecoming-v8.0-vista2`. Wil decidió `homecoming-v8.0` al unir (spec 6v8.9). Las pruebas que piden `vista2`: v760b.py, v760test.py, v758test.py, v764/q24.py, v7100/cache.py, v8/sinperdidas.cjs (regex), v7112/u4_contanos.py (acepta `-vista\d+`).

## Choques que hay que resolver a mano
1. **6bz de la v7.116 («pagado el …» en Deudas y «Tus cuotas», Wil 09:11:20Z) contra la fila 32 de la v8** (`v8/js/19-cuotas-pagado.js`, que envuelve `shCuotas`). En la v8 queda UNA de las dos. Si 6bz pinta lo mismo en el núcleo, se borra 19-cuotas-pagado.js y se deja `pruebas/v8/cuotaspagado.cjs` para medir el resultado. Ojo: la capa usa `paidOn()` si existe (6bt.1).
2. **P130 (6bx.2), nombres sin marca:** en la v7.116 k1 es «Tarjeta de crédito», pero la tarjeta U de Wil (14 nov 08:55:03Z) dice «Tarjeta de la tienda». Además, 6bx.2 dice «iguales en ES y EN», y Wil votó a las 09:02:45Z que salgan en el idioma de la app al cargar el ejemplo. La directora (09:32Z) lo dejó para App en la v7.116. La v8 no tiene lógica de nombres.
3. **Ajustes en grupos (fila 24):** respaldo, CSV, «Borrar todo» y «Quitar los recordatorios» ya no están en la hoja «Más». Ya adapté u4_contanos.py, v785/calendario.py y margenestest.py. Si la v7.116 agrega pruebas que abren «Más» para eso, hay que adaptarlas igual (`window.AJ_ABIERTOS=['num','app','datos','ayuda']`).
4. **Textos en inglés (6v8.11 a) y US$4.99 (6v8.11 b):** van en `v8/js/20-ingles.js` con Object.assign. Si la v7.116 cambia las mismas claves en el núcleo, gana la capa. Revisar que no se pisen.

5. **Capas nuevas que el paso tiene que conservar** (14 nov, tarde): `v8/js/23-wiz-cero.js` (6v8.13, «Listo» en Armá tu plan con todas en ₡0), `24-tasa-en-blanco.js` (6v8.14, tasa en blanco = «No la sé»), `25-dos-copias.js` (6v8.15, dos copias abiertas no se pisan; envuelve `save`). Si la v7.116 arregla lo mismo en el núcleo, se borra la capa y se deja su prueba (`wizcero.cjs`, `tasablanco.cjs`, `doscopias.cjs`). Ojo: 25 envuelve `save` y 24 cambia `save` un momento; cualquier capa nueva que envuelva `save` va después.
6. **v8-paralelo ya está unida** (7f6b8b3a, 14 nov). Trae las capas 50 («¿Y si…?»), 51 (legal) y 52 (Tu plata, fila 35), `app/privacidad.html` y `app/terminos.html`.
7. **Capas 26–29 (14 nov, noche):** `26-doble-clic.js` (6v8.19), `27-copia-ios.js` (6v8.21, envuelve `nudgeCard`), `28-contanos-linea.js` (6v8.22, envuelve `shFb` y `fbOffNow`), `29-dia-rueda.js` + `css/38-dia-rueda.css` (6v8.23). También `app/sw.js` (6v8.16, la red gana solo si baja entera), vidrio .09 (6v8.17, css 34) y «Tus horas» (6v8.18, js 17). Si la v7.116 toca `sw.js` o la frase de «Contanos» en la política, gana la versión de la v8.
8. **La rueda (29) rompe `fill()` en las pruebas viejas de Python:** unos 75 `pg.fill('#onbDay'|'#wDue'|'#dDue'|'#sPay', …)` en unos 40 archivos (wiztest, onbtest, journey, campostest…). Playwright no deja `fill` en un `<select>`. Hay que pasarlos a `select_option`; los casos que escriben días malos (0, 32, letras) quedan viejos por regla. `v8/sinperdidas.cjs` ya está adaptado.

## Abierto (14 nov, 20:10Z)
- Sinperdidas sobre la unión: 36 de 45 y 579 de 626, igual que antes de unir. Lo nuevo es «movido» de Tu plata (fila 35, a propósito). Contraste viejo sin arreglar: «PRO» 2,56:1 en Tu plata y el «3»/«4» de Progreso a 2,5:1 (440, día).
- PARADO por uso 96 % (20:15Z). Subido e8772298. Falta: `sinperdidas.cjs` todavía no perdona por regla «Quitar esta línea» (6v8.22) ni el campo `sPay` que ahora es lista (6v8.23); en la corrida corta salen como pérdidas a propósito. Agregarlas a PERMITIDO/CONTROL_PERMITIDO y correr la larga.
- ABIERTO 16 nov 03Z: pruebas viejas a la rueda (Wil «Dale pasala»). 41 archivos: **19 de 41 pasan**. 18 fallan igual sin la rueda (comparado con 8098132d): nametest, ttxttest t6a, campostest, rtest, v7114/color, v7114/onb_k2a, v750-7, qtest, cuotastest, l23, en-01-t4, listatest, v760test, u03, syncfix, v758test, cazatest, v759test. 2 viejos por regla (día malo): onbtest day_rejected, v751/en-06-t6 (también qtest q13). 2 sin terminar: v766test (más de 25 min) y v766/mutantes. La rueda tenía 2 errores que hallaron journey y en-10-t1: arreglados (21ce6660, 802c4f5d). Sospecha sin comprobar: cuotastest y en-01-t4 fallan por el seguro del doble clic (6v8.19: dos wiz-add en menos de 700 ms), no por la rueda.
- 16 nov 05Z: las 18 que ya fallaban, **18 de 18 clasificadas** (`docs/v8/clasificacion-18-pruebas-viejas.md` en la rama): 17 desactualizadas (6 por ritmo contra el seguro del doble clic), 1 dudosa (v7114/color.py: punto blanco en «Tu lista»), 0 errores reales. Revisión: 21ce6660 y 802c4f5d.
- Una sola deuda viva: la parada del camino deja la línea vieja con la tasa (sin `splitCard`). Para Wil o el constructor.
- `pruebas/v7112/u4_contanos.py`, caso `esconde_frase_linea_y_boton`: viejo por regla (6v8.22).
- Pruebas viejas aún en rojo por cosas de antes (Ajustes en grupos, «Anotar», reskin); R2-04 `sep_reparto`.
- Lunes: montos enteros (6v8, convención aprobada), arte en archivos + pantalla de carga.
- Nada probado en iPhone ni Safari real.

## Lo que la v8 cambia fuera de app/ (puede chocar)
- `netlify.toml`: CSP y Referrer-Policy (6v8.11 f).
- `servidor/calendario.mjs`, `servidor/boveda.mjs` (tiendaMemoria.list), `servidor/local.mjs` (sinTope), `netlify/functions/cal.mjs` (rateLimit, context.ip), `netlify/functions/cal-limpiar.mjs` (nueva, programada a diario) (6v8.11 g).
- Pruebas viejas adaptadas al camino (fila 31) y a Ajustes en grupos (fila 24): ver los commits de la rama con «fila 31» y «fila 24».

## Pruebas de la v8 (lista en CLAUDE.md)
Correr todas después del paso, con `X de Y`: atras, recorrido, sinperdidas, camino, cuotaspagado, ingles, camino44, csp, calendario-tope, csvformula, iconos, y las demás de la lista.
