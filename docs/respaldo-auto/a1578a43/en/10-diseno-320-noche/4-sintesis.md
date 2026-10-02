# 10 · Diseño a 320 px y de noche (app en inglés) — síntesis y verificación

Versión: v7.49. Reloj fijo: 2026-09-30 10:00 (Costa Rica). Chromium 1194, noche, datos de ejemplo.
Scripts y capturas míos en `sint/` (s1.py–s4.py, t1-320-en.png, t2-320-en-0.png, c1-320-en.png, c2-568x320.png, c3-today.png). Cero errores de consola en s1–s3.

## Lo que volví a correr yo
- **T1** (s1.py, s2.py): Ajustes bajado hasta el final (scrollTop 1946), cerrar tocando afuera, abrir «Until payday»: la hoja abre en scrollTop 219 y el título queda en y=-105 (320×568, EN); en ES 199 / -85. Settings→Total: 258 a 320×568, 154 a 360×640, 111 a 375×667, 113 a 390×664. A 375×667 y 390×844 «Until payday» abre en 0 porque cabe entera; el problema aparece en cualquier hoja más alta que la pantalla. Causa: `openSheet()` (index.html:1499) no reinicia `#sheet.scrollTop`; solo `shHist` lo hace (1571).
- **T2** (s2.py): recorrido de Today a 320×568: pasos 1 y 3 con 34 % de la tarjeta visible; el número «1,935 h» 8 %, «₡41,292» 54 %. A 360×640: 82 %/73 % de la tarjeta, número 100 %. A 375×667 y 390×664: 100 %.
- **T3** (wz.py del tester, corrido por mí): «Préstamo Popular · ₡6,400,000» mide 211 px en una caja de 178 (EN, «Remove» 62 px) y 191 (ES, «Quitar» 49 px); se corta el monto. A 360+ no se corta con este nombre (el adversario lo reprodujo a 390 con un nombre más largo).
- **C1** (s1.py): el aviso mide 160 px de ancho a 320, 188 a 375, 195 a 390, en los dos idiomas: nunca pasa de ~la mitad. «You have one week of essentials saved! Next step: one month.» ocupa 4–5 líneas a 320. Causa: `.toast` con `left:50%` y `translate(-50%)` sin `width`, así que el ancho se encoge a la mitad disponible. No es lo mismo que R10 (ahí el aviso no se anuncia al lector de pantalla); es otro defecto.
- **C2** (s3.py): en horizontal, 568×320: los 4 pasos del recorrido con 0 % visible; 667×375: pasos 1–3 en 0 %. El manifiesto dice `portrait`, así que instalada no pasa; en Safari sí se puede girar.
- **C3** (s4.py): con montos ×1000 y MX$, a 320 en Today se parten «MX$215,000,000», «Carro» y «20th» entre dos líneas. Es consecuencia directa de R8-10 (sin tope de montos); con montos normales el crítico no halló palabras partidas.

## Deduplicación
- C3 cuelga de **R8-10**: se arregla con el tope de montos. Lo dejo como nota de diseño (gap en `.runway`, ancho mínimo del nombre), no como defecto nuevo aparte.
- C1 es distinto de R10 (aviso del toast para lector de pantalla): se pueden arreglar juntos en la misma línea de CSS.
- T1 no está en R7 (hojas y navegación) ni en otra R.

## Tabla final

| id | título | sev. | estado | ¿lo corrí? | dónde | arreglo | ¿Wilmer? |
|---|---|---|---|---|---|---|---|
| T1 | Una hoja abre con el scroll de la anterior y el título queda escondido | media | CONFIRMADO | sí | index.html:1499 `openSheet()` | `$('sheet').scrollTop=0` al abrir; prueba en v729test (Ajustes al fondo → cerrar → shUntil a 320×568 → 0) | no (corrige a lo que ya pide el spec) |
| T2 | A 320×568 el recorrido de Today tapa el número que explica | baja | CONFIRMADO | sí | index.html:1479-1489 `tourPlace/tourStep` | Skip y Next en una fila a ≤360; correr para que se vea el `.big`; prueba ≥60 % o número visible | sí (cambia el diseño del recorrido) |
| T3 | Armá tu plan paso 1: el ellipsis corta el monto, no el nombre | baja | CONFIRMADO | sí | `.wz-ed` (CSS ~237) | monto en span `flex:none;white-space:nowrap`, o en segunda línea | sí |
| C1 | El aviso (toast) queda a media pantalla y ocupa 4–5 líneas a 320, tapa «I paid» | baja | CONFIRMADO | sí | index.html:144 `.toast` | `width:max-content` (ya tiene `max-width:90vw`); prueba: a 320 ancho >250 y ≤2 líneas | no (arreglo de maquetado, mismo texto y lugar) |
| C2 | En horizontal el recorrido de Today no deja ver nada (0 %) | baja | CONFIRMADO en Chromium; PLAUSIBLE en iPhone con Safari | sí | `tourPlace/tourStep` | con `innerHeight<420`, tarjeta a un lado o esperar a vertical | sí |
| C3 | Con montos absurdos, a 320 se parten palabras y montos | baja | CONFIRMADO (derivado de R8-10) | sí (Today) | Today pagos del mes / Next up; Money `.runway` | tope de R8-10; `gap:8px` en `.runway`, `min-width` del nombre | sí (tope nuevo con texto) |

## Resumen para Wilmer
Lo más importante: si bajás hasta el fondo en Ajustes, lo cerrás y abrís otra hoja, esa hoja aparece ya bajada y no ves su título ni el número principal. Pasa en teléfonos pequeños y también en iPhone normales con Safari; en inglés y en español. El arreglo es una línea y no cambia nada visible más que corregir eso.
Lo demás es menor: en iPhone SE el recorrido de Hoy tapa el número que está explicando; en la lista de Armá tu plan un nombre largo corta el monto en vez del nombre; los avisos que salen abajo quedan angostos (4–5 líneas) y tapan «I paid»; con el teléfono girado el recorrido no deja ver nada; y con montos gigantes (que hoy la app deja escribir, R8-10) se parten palabras. Esos cambian diseño, así que te toca decidir, salvo el ancho del aviso.

## Cómo llegué aquí
- Supuse que las tres opiniones (tester, adversario, crítico) medían bien, pero igual volví a correr los seis casos yo; todos dieron lo mismo que ellos, con diferencias de 1–2 px.
- Pesé más lo que tapa información (T1) que lo que se ve feo; por eso T1 es la única media.
- Duda: C1 lo marco sin decisión de Wilmer porque el texto y el lugar no cambian, solo el ancho; si él lo ve como cambio visual, pasa a su lista. C2 en iPhone real no lo probé: Safari gira, la app instalada no.
- Sesgo posible: medí en Chromium, no en Safari; el ancho del toast y el scroll de hojas deberían comportarse igual, pero no lo vi en un iPhone. En s4.py mi segundo paso falló por un nombre de pestaña mal puesto por mí (no es defecto de la app); Today alcanzó para confirmar C3.
