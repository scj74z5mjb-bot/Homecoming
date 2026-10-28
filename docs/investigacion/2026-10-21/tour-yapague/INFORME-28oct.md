# Prototipo «tour y Ya pagué» al día (27–28 oct)

**Rama:** `proto/v770-yapague` desde dc966a0, subida a origin. Worktree en `scratchpad/wYP`. Commits: 4da8216 (app), 5c41244 (prueba), cd0a9c7 (guion de fotos y sonda), 40aeb96 (fotos sin el aviso de logro). sw.js sin tocar. No toqué simulate, monthPayments ni ningún monto.

**Lo que se movió al aplicar el diff:** 2 de 8 lugares. (1) En TIPS cambió la línea `savings` (v7.70 6q.10, `ct_mn2p_b`); la línea `debts` estaba igual. (2) `tourStep` ya no trae `cueSoon(30)` porque «Más abajo» se quitó (6r.2). Apliqué los 8 cambios a mano, cada texto una sola vez (`scratchpad/yp/aplicar.py`): 30 líneas nuevas y 8 cambiadas, igual que el original. El marcado de la fila (.sw-row, .row-btn, .sw-pay), #dList/#dcar, dList y TEASE/tourMo no cambiaron. El borrador entra sin cambios de diseño. Diff final en `scratchpad/yp/prototipo-v770.diff`.

**typtest** (`pruebas/tourYP/typtest.py`, copiado sin cambios: ningún selector se movió):
- Con dc966a0 sin cambios: y1, y2, y3 e y5 fallan en `ok_hay_paso_3` (y1 «1 de 2», el último título es «A cuál le toca primero»). y4 pasa (es el control).
- m1 (la demo toca el «Ya pagué» de verdad a los 0,5+1,63 s): y1 falla en ok_sin_hoja, ok_recorrido_sigue_abierto, ok_vuelve, ok_vuelve_deslizando y ok_texto_boton. y2 cae con excepción (se abrió la hoja y no hay fila).
- m2 (la fila vuelve de golpe, easing step-end): y1 e y2 fallan solo en `ok_vuelve_deslizando` (min −112 y vuelve_deslizando false).
- Con el prototipo pasan los 5 casos, con la letra del contenedor (Inter) y con letra-angosta.conf (Liberation Sans). Valores: min −112 px, dot/payVis/vuelve_deslizando/done en true, «1 de 3», a 320 la tarjeta no tapa la fila, datos iguales, vuelve el carrusel, sin #swHint, contraste de noche 7,79:1 (#252B3A sobre #F1B38C), sin errores de consola.

**tourtest** (solo, dos veces, 22 min cada una): **falla las dos veces igual.** Lo único que falla es `final` en `debts_listo` a 320, 390 y 430, de día y de noche, con movimiento. Todo lo demás da 0: max_por_cuadro 0, total 0, cerrado, sube 20, sin relleno. Falla solo `termina` en el paso 3: [true, true, false]. Con «reducir movimiento» pasa.
- Causa, medida con `pruebas/tourYP/sonda_quieto.py`: «quieto» exige que ninguna animación finita esté corriendo, y la espera es de 3 s después de los 700 ms. A los 700 ms la demo todavía tiene 2.983 ms (fila, círculo y botón). Queda quieta a los 3.039 ms, apenas pasado el tope.
- No es inestable: es un choque entre los 3,7 s del borrador y la regla de «quieto» de la v7.70. No toqué ni la prueba ni la duración. Decide quien construya: acortar la demo, contarla aparte en «quieto» o cambiar el tope.
- Ojo: tourtest **no mide el paso 3** en pegado, chica, aparece ni animación, porque `PASOS=('debts',2)` está fijo. El borrador decía que sí lo iba a medir; no es cierto. Solo `final` llega al paso 3.

**Otras pruebas con el prototipo:**
- v764test: 28 de 28 pasan (q09–q11, q22–q24, q26, q27 incluidas).
- invariantes: todo true, paridad 1022 = 1022 (el borrador decía 1013; la app creció).
- v7662 k2: pasa. Recorre la pestaña Deudas.
- k4 no lo corrí: es la hoja «Siguiente paso» y no toca las filas de Deudas.
- grep de sw_hint, swHintDue, .sw-hint, swHint, TIPS.debts y ct_debts en pruebas/: solo los nombran v758test (22/22 pasan), v763/t16 (pasa) y v760b (19 pasan, 1 falla).
- **v760b d1-06 falla:** «tarjeta + cuota con ₡0 de más» espera 1 paso y obtiene 2 (es y en). Con dc966a0 pasa. Viene del paso 3 nuevo, no de SW_PISTA: con dos deudas y un pago pendiente aparece «Atajo». Es un cambio esperado. Lo dejo listado y sin editar.

**Pruebas que cambian por SW_PISTA=false:** ninguna. Ninguna prueba de pruebas/ esperaba la pista vieja (#swHint, «Deslizá una deuda…»). Solo typtest la mira, y ahí se espera que no salga.

**Fotos y videos** en `/mnt/project-files/app/tour-yapague/v770/`: `tira-` y `fila-de-cerca-` de `440-es-dia`, `440-es-noche` y `320-en-dia` (.png), `demo-…webm` (8,8–9 s, desde el paso 1 hasta «Listo» y el carrusel), y `cuadros/` (7 por tamaño, 21 en total). Usan los datos de ejemplo de la app de verdad (loadDemo('base'); typtest usa una copia más corta). Guion: `pruebas/tourYP/cuadros-y-video.py`. Lo que vi:
- **El círculo tapa texto:** «,000» de ₡620,000 en los cuadros 2 y 3, y «a pa» / «pa» de «Ya pagué» en el 4 y el 5 («pa» de «I paid» a 320).
- **De noche** el círculo gris sobre la fila oscura se ve, pero con poco contraste.
- **La tarjeta no tapa la fila** en ningún cuadro. Pero a 440 su borde de arriba corta a la mitad «Ver de a una ›», que queda medio visible bajo la tarjeta, de día y de noche.
- **El marco calza con las 3 filas a 440:** empieza en la raya de arriba de la lista. «Tus deudas» queda fuera de pantalla, arriba, porque la página baja.
- **A 320** el marco toma solo Tarjeta BAC y Préstamo Popular (la regla 6l G de lo muy alto). «Carro» queda afuera, oscurecido y medio bajo la tarjeta. La tarjeta va compacta («3 of 3» al lado de los botones).
- **Nada cortado en la fila:** «Ya pagué» cabe entero dentro del marco. Con la fila abierta no se ve el nombre de la deuda, igual que con el deslizar de verdad.
- **Cuadro 6:** queda una tira albaricoque a la derecha mientras la fila se cierra. **Cuadro 7:** la fila igual que el 1.
- **En el video,** después de «Listo» vuelve el carrusel con «Ver todas en lista».
- Arreglé el aviso «Logro nuevo: Tu plan armado», que salía en el video: venía del guion, no de la app.

**Lo del borrador que ya no calza:**
1. tourtest no ilumina el paso 3 (PASOS fijo en 2) y su «quieto» choca con la demo de 3,7 s.
2. La paridad ya es 1022.
3. Con ₡0 de más, Deudas pasa de 1 consejo a 2 («Tu plan» y «Atajo»). El borrador habla de «sus 2 consejos de hoy» y no dice este caso.
4. El círculo también tapa el monto en los cuadros 2 y 3 (el borrador solo nombraba 4 y 5).
5. La tarjeta corta «Ver de a una ›».

**No comprobado:** iPhone/Safari, VoiceOver, WebKit (no está). No pasé nada por `revisor-entrega`: no tengo herramienta de agentes. La prueba sigue sin ser independiente: la escribió el mismo que hizo el prototipo.

## Revisión (revisor fable, 28 oct 00:54Z) · lo que queda para quien construya
- tourtest «quieto» (demo de 3,7 s contra 3 s de espera): sacar la demo de la regla «quieto» (la tarjeta sí está quieta) en vez de acortarla; si cambia la duración, avisarle a Wilmer.
- tourtest no ilumina el paso 3 (`PASOS=('debts',2)`): agregarlo al construir.
- v760b d1-06: con ₡0 de más, Deudas pasa de 1 consejo a 2 (se le dijo a Wilmer en la tarjeta).
- Caso raro: si lo único pendiente es una compra a cuotas sola (nc=1, cu=1), `swTourOK` da true, el marco ilumina `#dList` y la demo corre en una fila fuera del marco. Falta una prueba.
- De noche el círculo gris se ve poco sobre la fila oscura (el 7,79:1 es del texto «Ya pagué», no del círculo).
- La prueba typtest la escribió el mismo que hizo el prototipo: antes de construir, otro la escribe desde el borrador.

## Pregunta a Wilmer (28 oct ~01:00Z, tarjeta en el hilo de App)
Opciones: «Así» (recomendada) · «Que abra la hoja» · «En el tour de Hoy» · «Todavía no». Rama del ensayo: proto/v770-yapague (40aeb96). Fotos: /mnt/project-files/app/tour-yapague/v770/.
