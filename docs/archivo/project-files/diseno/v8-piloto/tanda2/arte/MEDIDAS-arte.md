# Arte: dónde se queda y dónde sale · medidas

Tanda 2, `tanda2/arte/`. Inicio 22:17:34Z, fin 23:27:18Z (12 nov). Maqueta = la configuración «final» de `piezas-sueltas.js` (misma lista de CSS y JS, mismos `dataset`). No cambié ni moví nada más que el dibujo; ningún texto nuevo. No decido: doy imágenes y medidas.

## Archivos
- `INVENTARIO-arte.md` — todos los lugares con dibujo (21 se ven en la 7.114) y el conteo del recorrido.
- `comun.js` (versiones, las 11 hojas y cómo se abre cada una con toques), `lugares.js`, `dib.js` (clave y caja de cada dibujo), `inventario.js`, `armar.js`, `lado.js`, `medir.js`, `tabla.js`.
- `arte-sin-dibujo.css` — «sin dibujo» de las 3 hojas del gasto del año (la final las muestra con el recibo aprobado). Las otras 8 hojas: «sin dibujo» = la final tal cual (`corredor.css` l. 274).
- `hc-dibujo-al-lado.css` de `tanda1/hojas-con-campos/`, cargado al final, **sin editarlo**. No hizo falta ninguna regla extra (ver abajo lo del título).
- `arte-se-queda.css` — solo para comparar: devuelve la tarjeta «Armá tu plan» y la taza que la final esconde (INVENTARIO, nota 1).
- `falla.css`, `falla2.css` — fallas a propósito.
- Capturas: `capturas/hojas/<hoja>-<ancho>-<tema>-<versión>.png` (132: 11 hojas × 440 × 956 y 320 × 568 × día y noche × 3 versiones); `capturas/lugares/<lugar>-440-<tema>-<versión>.png` (48: 11 lugares en `app` y `final`, más `final-con-dibujo` en la tarjeta y la taza). Recortes: `lado/<hoja>-<ancho>-<tema>-<versión>.png` (132) y `lado/<hoja>-<ancho>-<tema>.json` (44, cajas en px de CSS, cada versión con su caja).
- Datos: `datos/medir.json` y `.log`, `medir-falla*.{json,log}`, `medir-lista-vieja.json`, `inventario.json`, `armar.json`, `tabla.md`.
- Exploración (solo para hallar caminos, no son entregables): `explorar*.js`, `estructura.js`.

Versiones por hoja: 8 hojas → `app` · `sin-dibujo` · `al-lado`. Las 3 del gasto del año → `app` · `aprobada` · `sin-dibujo`. Los nombres de las hojas en los archivos: `pago-extra`, `por-dia`, `que-podes-mover`, `queres-ahorrar`, `siguiente-meta`, `camino`, `cual-conviene`, `lo-basico`, `gasto`, `gasto-de-cual`, `gasto-ya-anotaste`.

## Prueba (`medir.js`): **198 de 198** casos pasan (11 hojas × 9 anchos × día y noche; cada caso con sus 3 versiones), salida 0
1. «sin-dibujo» contra la 7.114 con `textos-lib.js`: solo puede faltar el renglón del dibujo de esa hoja (lista abajo). Además el renglón tiene que estar en la 7.114 y no estar en «sin-dibujo», y el `.card-art` no se ve.
2. «al-lado» contra la 7.114: lista vacía. «aprobada» contra la 7.114: lista vacía.
3. «al-lado» y «aprobada»: el dibujo se ve, dentro de la pantalla, sin cruzar texto, campos ni botones (cajas de cada línea de texto y de cada control).
4. En las versiones de la maqueta: nada fuera, cortado ni encimado (`revisar5.js`), todo lo que se toca de 44 × 44 o más, 0 errores de consola.

### Lista de permitidos de «sin-dibujo» (exacta; un renglón por hoja y tema)
Porqué de todos: es el dibujo que se quiere sacar en esa opción; nada más puede faltar. Cambia de día a noche porque la app pinta otra imagen según el tema (`art()` usa `isDark()`), y la huella sale del `src`.

| Hoja | día | noche |
|---|---|---|
| Anotar un pago extra (`wings`) | `dibujo: img \| 94711-ev4tjv` | `dibujo: img \| 99147-nu3h6s` |
| Por día y Lo básico (`wallet_mini`, la misma imagen) | `dibujo: img \| 90879-ysnned` | `dibujo: img \| 96983-1gztgjd` |
| Qué podés mover (`coins_move`) | `dibujo: img \| 94395-1rqju38` | `dibujo: img \| 69303-1hrjz78` |
| ¿Querés ahorrar? y Siguiente paso (`piggy`) | `dibujo: img \| 83887-196bqr0` | `dibujo: img \| 87231-4qhn3r` |
| Cuánto del camino llevás (`lamp`) | `dibujo: img \| 132315-4wodrm` | `dibujo: img \| 132567-15gm8py` |
| ¿Cuál me conviene? (`calc`) | `dibujo: img \| 87495-15fvd3r` | `dibujo: img \| 91071-1vltkew` |
| Las 3 del gasto del año (`receipt`) | `dibujo: img \| 85007-1u17mc5` | `dibujo: img \| 86271-1ll3sei` |

### Verla fallar
- Lista vieja (primera corrida, a 440, con huellas puestas a mano que no eran las reales; `datos/medir-lista-vieja.json`): **FALLA, 32 fallas en 16 de 22 casos**, p. ej. «pago-extra-440-noche: el renglón permitido «dibujo: img | 94339-1q2ytvq» no está en la 7.114 (lista vieja); la 7.114 trae ["dibujo: img | 99147-nu3h6s"]» y «sin-dibujo: NO IGUAL A LA 7.114: faltan ["dibujo: img | 99147-nu3h6s"]».
- `FALLA=1` (`falla.css`, 390, día y noche): **salida 1, 106 fallas en 22 de 22 casos**. Cada renglón se vio: «el dibujo sigue ahí: no es «sin dibujo»» (20), «el dibujo cruza ["campo/botón xAmt"]», «["texto «₡60,000»"]», «["texto «₡16,695,051»","texto «· 2% pagado»"]» y en el gasto aprobado «["texto «Cambiar»","campo/botón yearly"]» (8), «NO IGUAL A LA 7.114: faltan ["txt: Pago extra que ya hiciste. Guardar para lo básico también vale."]» (20), «zonas de toque chicas» (24), «revisión … cortado ["sheetT 319>242"]» (10). Efecto de más: con los botones a 30 px, en «¿De cuál…?» el toque de «Guardar» no llegó y la hoja «no abrió» (4).
- `FALLA=falla2.css` (esconde el dibujo, 390): **salida 1, 44 fallas en 22 de 22**: «NO IGUAL A LA 7.114: faltan ["dibujo: img | …"]» en «al-lado» y «aprobada» (22) y «el dibujo no se ve» (22).
- El dibujo bajado 60 px no cruza nada en 5 de las 8 hojas (cae en el hueco a la derecha del dato); la prueba de cruce se vio fallar en las otras 3 y en el gasto.

## Medidas por hoja (de día; px desde el borde de arriba de la hoja; «alto» = lo que se ve de la hoja)

| Hoja | qué se mide | ancho | 7.114 | versión 2 | versión 3 |
|---|---|---|---|---|---|
| Anotar un pago extra | campo «Monto» | 440 | 168 · alto 635 | sin-dibujo: 146 · alto 621 | al-lado: 146 · alto 621 |
| | | 320 | 220 · alto 511* | sin-dibujo: 160 · alto 511* | al-lado: 160 · alto 511* |
| Por día | dato «Redondeado» | 440 | 102 · alto 383 | sin-dibujo: 77 · alto 367 | al-lado: 77 · alto 367 |
| | | 320 | 102 · alto 430 | sin-dibujo: 73 · alto 384 | al-lado: 73 · alto 384 |
| Qué podés mover | dato «No alcanza por» | 440 | 102 · alto 422 | sin-dibujo: 77 · alto 369 | al-lado: 77 · alto 369 |
| | | 320 | 102 · alto 422 | sin-dibujo: 73 · alto 383 | al-lado: 73 · alto 383 |
| ¿Querés ahorrar? Acá te ayudo | los pasos | 440 | 102 · alto 604 | sin-dibujo: 99 · alto 661 | al-lado: **127** · alto 689 |
| | | 320 | 148 · alto 511* | sin-dibujo: 95 · alto 511* | al-lado: **119** · alto 511* |
| Siguiente paso: tres meses | el monto | 440 | 72 · alto 345 | sin-dibujo: 77 · alto 369 | al-lado: 77 · alto 369 |
| | | 320 | 99 · alto 371 | sin-dibujo: 73 · alto 365 | al-lado: **97** · alto 389 |
| Cuánto del camino llevás | la barra | 440 | 70 · alto 332 | sin-dibujo: 77 · alto 289 | al-lado: 77 · alto 289 |
| | | 320 | 97 · alto 358 | sin-dibujo: 73 · alto 330 | al-lado: 73 · alto 330 |
| ¿Cuál me conviene? | dato «Empezás por» | 440 | 102 · alto 397 | sin-dibujo: 77 · alto 378 | al-lado: 77 · alto 378 |
| | | 320 | 102 · alto 449 | sin-dibujo: 73 · alto 426 | al-lado: 73 · alto 426 |
| Lo básico | primer campo | 440 | 261 · alto 466 | sin-dibujo: 232 · alto 447 | al-lado: 232 · alto 447 |
| | | 320 | 338 · alto 511* | sin-dibujo: 255 · alto 469 | al-lado: 255 · alto 469 |
| Un gasto del año | el monto | 440 | 196 · alto 533 | aprobada: 181 · alto 572 | sin-dibujo: 181 · alto 572 |
| | | 320 | 221 · alto 511* | aprobada: 197 · alto 511* | sin-dibujo: 177 · alto 511* |
| ¿De cuál {mes}…? | las dos cajitas | 440 | 131 · alto 334 | aprobada: 135 · alto 348 | sin-dibujo: 135 · alto 348 |
| | | 320 | 157 · alto 473 | aprobada: 158 · alto 482 | sin-dibujo: 131 · alto 456 |
| Ya anotaste… | la pregunta | 440 | 92 · alto 297 | aprobada: 97 · alto 311 | sin-dibujo: 97 · alto 311 |
| | | 320 | 92 · alto 323 | aprobada: 93 · alto 334 | sin-dibujo: 93 · alto 334 |

\* 511 = la hoja llega a su tope y se desliza (contenido total en la maqueta a 320: pago extra 720, ¿Querés ahorrar? 799 sin dibujo y 823 al lado, gasto 568 sin dibujo y 588 aprobada).
La diferencia entre la 7.114 y «sin dibujo» no es solo el dibujo: la final cambia títulos, letras y espacios. Lo que mide el dibujo es «al lado» contra «sin dibujo» (y «aprobada» contra «sin dibujo»).

### «Al lado» contra «sin dibujo»: cuánto baja lo primero que importa (px, de día)

| Hoja | 320 | 360 | 375 | 390 | 393 | 402 | 414 | 430 | 440 |
|---|---|---|---|---|---|---|---|---|---|
| Anotar un pago extra, Por día, Qué podés mover, Cuánto del camino, ¿Cuál me conviene?, Lo básico | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ¿Querés ahorrar? Acá te ayudo | 24 | 24 | 0 | 28 | 28 | 28 | 28 | 28 | 28 |
| Siguiente paso: tres meses | 24 | 0 | 0 | 28 | 28 | 28 | 0 | 0 | 0 |

Lo que baja es una línea más de título. Gasto del año, recibo aprobado contra sin dibujo: 0 a 440, 20 a 320 (el monto), 27 a 320 en «¿De cuál…?», 0 en «Ya anotaste…».

### Título en «al-lado» (líneas; día y noche igual)
1 línea en 6 de las 8 hojas en los 9 anchos. Pasa a 2:
- «¿Querés ahorrar? Acá te ayudo»: en 8 de 9 anchos (todos menos 375, donde la letra es 17). Sin dibujo va en 1.
- «Siguiente paso: tres meses»: a 320, 390, 393 y 402. Sin dibujo va en 1.
En la 7.114 (con el dibujo de 96 × 72 al lado) también va en 2: «¿Querés ahorrar?» de 320 a 414 (en 1 a 430 y 440) y «Siguiente paso» a 320 y 360. No escribí regla para evitarlo: achicar el dibujo o el título es una decisión de diseño.

### Tamaño del dibujo
7.114: 96 × 72 en las 11 hojas, a 440 y a 320. «Al lado»: 64 × 48. «Aprobada» (gasto): 96 × 72.

## Lo que hallé
- **`al-lado` sirve tal cual en las 8 hojas** según la prueba (no cruza nada, nada fuera ni cortado, toques bien, nada se pierde). El único costo: el título pasa a 2 líneas en «¿Querés ahorrar? Acá te ayudo» (8 de 9 anchos) y «Siguiente paso: tres meses» (4 de 9), y eso baja el primer dato 24–28 px.
- **La final esconde la tarjeta «Armá tu plan» y la taza**, que Wil dejó (11 nov 06:38:26Z). Causa: `corredor.css` l. 88. Capturas `final` y `final-con-dibujo` en `capturas/lugares/`.
- La regla propuesta («sale de las hojas que suben») **choca con el recibo aprobado** del gasto del año (fila 12 del PASE). Ver INVENTARIO.
- Hojas: 11, no 12. La tarjeta «Armá tu plan» está en Deudas, no en Hoy. El tarrito solo vive en el aviso de logro.
- Visto de paso, fuera de mi parte (no lo medí): en «¿Querés ahorrar?» de la final, la cajita «Vas bien: ya apartás ₡60,000 al mes» tiene letra clara sobre fondo claro (captura `capturas/hojas/queres-ahorrar-440-dia-sin-dibujo.png`).

## No comprobado
- **No comprobado en iPhone ni en Safari.** Todo es Chromium.
- Contraste del dibujo sobre la hoja oscura: no lo medí. En la hoja oscura de día se pinta la imagen de día (la app elige por tema); `MEDIDAS-hojas-con-campos.md` (parte 2) midió que la línea de tinta del avión queda a 1,18:1. Vale para todas las hojas con dibujo en la final, también para el recibo aprobado.
- Estados de las hojas: solo «como abre». No probé con montos largos, nombres largos ni con un campo enfocado.
- «Ya anotaste…»: el pago del 10 dic 2025 lo puse en los datos (`S.yearly`), no con toques.
- «¿Cuál me conviene?» y «Qué podés mover» solo salen con el ejemplo «tight» (con «base» no aparecen).
- `shYp` («Pagos hasta el {fecha}») y `shSettings` (Ajustes como hoja): no los abrí; lo de esas dos sale del código.
- La captura del aviso de logro se hace llamando `toast(t('ach_new', {name: t('ach_plan')}), true)`, el mismo llamado de la app; el texto da «Logro nuevo: Tu plan armado», igual al que sale solo al cargar el ejemplo.

## Dudas
- ¿El reloj de arena, la puerta, la llave de Ajustes y el primer paso de Armá tu plan entran en «se queda»? La regla no los nombra.
- ¿El recibo del gasto del año se queda (aprobado) aunque la regla diga que sale de las hojas con número?
