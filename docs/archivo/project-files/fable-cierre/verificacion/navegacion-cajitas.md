# Verificación: navegación y cajitas (P045, P104)

9 nov 2026. Solo lectura. Fuentes abiertas: el informe de análisis, PENDIENTES (P045, P046, P034, P035, P104, P107), DECISIONES, el spec de la v7.112 (6ba completo, 6bb, 6bc, 6az.8, 6v), el código de la v7.112 y el de la v7.100 (commit 0fba7736), `pruebas/v7101test.py`, el LEEME de Diseño (`origin/claude/investigacion-finerd`, `docs/investigacion/2026-11-05/cajitas-sin/LEEME.md`) y el hilo de Diseño del 5 nov, mensaje por mensaje.
No abrí las hojas en Chromium. No comprobado en iPhone.

## Hechos que se sostienen (11)
- Paso 1: `SW_PEGAR=window.HC_PEGAR===true` (l.940) y las tres funciones de pegar lo respetan (l.2610–2613). Spec 5021: «Esconderlo hasta después», 4 nov 21:19:02Z.
- Paso 2: `PANT` tiene 17 nombres (l.3108).
- Paso 3: CSS del teclado (l.550–555) y `shKb` (l.3173–3184). El spec 6aw empieza en l.4962.
- Pasos 4 y 5: recorrido del PRO de 4 entradas con la de pegar al final (l.2859); `#tuLista` (l.2726) y su paso (l.2856).
- Wil paró el paso 6 el 5 nov 06:19:15Z (PENDIENTES l.55).
- `shGasto` es la única de las 16 que sigue con cajita (l.2597, `gastoCaj`). La prueba `gasto-pro` la exige (`v7101test.py` l.779–786).
- 6ba.9 c (l.5131) registra el cruce `shGasto` / `shYearlyView`. 6ba.8 (l.5121) deja `shGasto` «con su cajita», esperando el sí de Wilmer.
- 6ba.4 (l.5145–5149) nombra las cuatro hojas y dice que no se hizo.
- `6ba.4` solo aparece en la fila P104. DECISIONES.md no tiene nada del 4 al 6 nov (lo último es del 2 nov).
- La frase de Súper es literal. Está en el mensaje de Wil del 5 nov 06:47:34Z (lo leí). PENDIENTES l.222 solo la resume.

## Lo que no se sostiene
1. **«Súper se lee de dos formas» y «el spec espera su sí».** La duda ya se contestó en el hilo de Diseño:
   - 06:50:24Z (directora): la versión de App lleva la cajita «Monto»; si Wil dice «sin cajita», lo que le gustó es la de **antes**.
   - 06:51:56Z y 07:04:50Z (Diseño, a Wil): «Súper lo leí como antes, sin cajita».
   - 07:16:17Z (Wil): «ok se ve perfecto… y si con tal cual me parece bien». No objetó.
   - App no vio esto y dejó la cajita (6ba.8). Es algo ya decidido que nadie aplicó.
2. **La hoja que propone el análisis no es la de antes.** En la v7.100, `shGasto` es `<div class="big pf-big">monto</div><p class="hint pf-date">fecha</p>`, sin rótulo. El `mxHero` con «Monto» arriba es una tercera versión que Wil no vio. Va contra la regla (c): cambia algo que él aprobó.
3. **«De la dona ya dijo "queda tal cual"» no contesta 6ba.4.1.**
   - Ese «tal cual» era la dona de App con una deuda.
   - A las 07:16:17Z Wil lo condicionó («excepto que los skills… digan lo contrario»).
   - 6ba.8 5 la devolvió a la v7.100.
   - 6ba.4.1 es otra cosa: la frase `tot_biggest`/`tot_half` en una cajita. Wil nunca la vio.

## P045: no estoy de acuerdo
- Pasos 1 a 5 construidos. El paso 6 lo cierran 6ba.7–6ba.10, 6bb y 6bc.
- Lo único que falta es que `shGasto` vuelva **exacto** a la v7.100, como el grupo del PRO, el álbum y la dona de una deuda (6ba.8 2, 3 y 5). Cero texto nuevo.
- `.pf-big` sigue en el CSS (l.891). Ojo: `#sheet h3+.big` le pone el aire de 6ba.9 3, ya aprobado.
- No es pregunta para Wil: ya lo dijo.
- Spec primero: la línea de 6ba.8 que deja la cajita pasa a «vuelve a la v7.100 (Wilmer, 5 nov 06:47:34Z; lectura de Diseño 07:04:50Z sin objeción 07:16:17Z)».
- Prueba que falla hoy: comparar el HTML de `shGasto('x1')` con la v7.100, como hace `_igual` (l.748). Más: cero `.cajita`, un `.big` con 35 000, la fecha de `dateWords`, sin desborde a 320/390, ES/EN, día y noche. La escribe otro agente.
- La pregunta «¿la navegación queda así?» es de **P046**, no de P045. Es válida: es su revisión pendiente y cerrarla sin él sería descartarla. P045 se cierra sin Wil.
- Tamaño S. No bloquea la beta.

## P104: de acuerdo, con la razón corregida
- Las cuatro quedan como están y se le pregunta una vez a Wil. Es correcto: 6ba.4 era parte del plan que él aprobó el 29 oct (4A), y dejarlo es descartar.
- La razón no puede ser «la dona queda tal cual» (ver punto 3). La razón válida:
  - Wil paró el paso 6 y pidió «menos AI» (07:16:17Z).
  - Diseño revisó «si hay que cambiar algo más» y no propuso ninguna de las cuatro.
  - Las cuatro piden texto nuevo.
- Para gastar menos su atención: la pregunta de P104 y la de P046 pueden ir en el mismo mensaje.
- Choca con «poco texto»: los avisos de Más tienen 20–25 palabras. La opción de acortarlos está bien planteada. El borrador de `set_demo_hint_own` pierde «Restaurar»; quien construya lo revisa.
- La prueba de guarda puede fallar (si alguien mete cajitas o cambia una frase). No prueba nada nuevo. Sirve.

## Lo que falta
- P034, unida a P045: la galería con «No alcanza», sin datos y con error. Nadie la revisó. El spec 6ad.8 (l.4265) pide una parecida, pero sin el estado «con error».
- No se buscó dónde entraron `intereses` y `yrlist` a `PANT`.
- P107 (la hoja que se parte con el teclado) toca el paso 3 y sigue abierta. P045 no debe decir «teclado resuelto».
- No miré si `t70-c05`, `t70-c06` o `c11-hojas` leen el HTML de `shGasto`. Volver a la v7.100 no debería romperlas: son de antes.
- Las decisiones de Wil del 5 nov siguen fuera de DECISIONES.md.
