# Adversario del recorrido, ronda 1 (proto/tour @ add3584)

Veredicto: **NO pasa**. Hay dos bloqueantes.

Material: scripts y capturas en `adv-r1/` (`probe.py` es la matriz, `prog2.py` el tarrito, `rot.py` el giro y el teclado, `trans.py`, `skip.py`, `how.py`, `toast.py`). Todo corre dentro de un iframe aislado igual que el artefacto: visor > página con la barra «Prototipo» > iframe `app.html`.
Antes de probar miré los cuadros de Wilmer (hojas a-01 y b-02). Ahí se ve el marco corrido y la tarjeta tapando «Tu plan».

## Lo que aguanta (medido con requestAnimationFrame, cuadro por cuadro)
- Matriz de 18 casos: 320×568, 390×664 y 430×751; día y noche; «El de siempre» (base), «Tarjeta cara» y persona nueva (una deuda, con la tarjeta del nombre arriba). Recorrí los 4 recorridos y todos los pasos.
- Probé 4 arrastres con inercia a distintas velocidades, hacia arriba y hacia abajo, más `synthesizeScrollGesture` táctil y de ratón, más la rueda. Resultado: **la página no se movió ni 1 px**. El desfase quieto entre el marco y lo iluminado fue **≤ 0,5 px** y la tarjeta no tapó nada en los pasos «below/above/tab».
- «Siguiente» con un arrastre a los 90 ms de empezar la animación: el marco vuela con la página y llega pegado (≤ 0,5 px).
- «Saltar» a media animación, atrás a media animación, 5 «Siguiente» seguidos y tocar una pestaña no iluminada: no queda capa, ni fantasma, ni bloqueo, ni marcas sueltas.
- Girar el teléfono (430 → 932×430 → 430) y achicar la pantalla: al asentarse queda pegado.
- 0 errores de consola de la app (el único 404 es el favicon de mi servidor).
- «Más abajo» se esconde durante el recorrido.

## BLOQUEANTES
1. **A 320×568 la tarjeta tapa lo iluminado sin que lo iluminado sea «muy alto».** Pasa en `#hoursCard` (217 px), `#untilCard` (199 px) y `#moneyCard`, y en horizontal (932×430) también en `#hoursCard`.
   - Lo peor está en el paso 3 de Hoy: el texto dice «Tocá «Ver de dónde sale»» y ese enlace queda debajo de la tarjeta (`shots/rot-dark-t2-320.png`, `shots/rot-cmp.png`).
   - La causa es que la tarjeta del recorrido mide unos 320 px a 320 de ancho, así que el caso `tall` se activa por la tarjeta, no por lo iluminado. El spec 6l G permite tapar solo cuando lo iluminado es muy alto.
   - `v729test` (tour_never_covers) y `primerusotest` ahora aceptan «alto» si quedan 120 px a la vista. Eso deja pasar justamente este caso: en la práctica la prueba quedó **más débil**.
   - Arreglo propuesto: una tarjeta compacta cuando no cabe (título de una línea, menos padding, botones de 44). Otra opción: colocarla arriba bajando lo iluminado. Además, que la prueba exija que se vea entero lo iluminado cuando mide menos que la pantalla menos la tarjeta.
2. **Tarrito: el marco queda corrido 3–7 px en reposo y hay un salto de 7–8 px.**
   - Cómo se reproduce: Progreso, bajar al final, tocar «¿Cómo funciona esta pantalla?». El tarrito entra en vista y arranca `jarPop` (scale en `#jarHero`) más `coinSpill`. `ResizeObserver` llama a `tourGo()` a media animación. `tourFit` mide el rectángulo transformado, mueve la página 7 px **de golpe** con `scrollTo instant` y la tarjeta salta 8 px. Al terminar `jarPop` nadie vuelve a medir.
   - Medido en reposo (arriba, izquierda, derecha, abajo): 12 / 16 / 12 / 10 px contra 9 esperados a 430 y a 390, y 8 / 14 / 13 / 9 a 320 (`prog2.py`, `shots/jar-cmp.png`). Se reprodujo en 3 de 3 corridas de `prog2`. Depende del tiempo: con `how.py` salió en reposo bien, con un salto de 5,2 px.
   - Arreglo propuesto: medir sin transformaciones (offsetTop/offsetLeft acumulados, o esperar a que terminen las animaciones de los ancestros de lo iluminado y volver a medir al `animationend`). En las recolocaciones sin «Siguiente», no desplazar la página de golpe.

## Menores / decisiones
- **«Tu plan» entera** (#planCard mide 1,310–1,573 px). Cumple la letra del spec (`tall`), pero a 320 y 390 la tarjeta del recorrido **sigue tapando el resto de la tarjeta del plan**: a 320 queda tapado «Al mes, en total». Es la misma queja de Wilmer, ahora en teléfonos chicos. A 430 (su teléfono) se ve desde el monto hasta «Pagás…», bien. Sugerencia: iluminar solo el bloque resumen (de «TU PLAN» a «Al mes, en total»), que cabe con la tarjeta debajo en los tres anchos y probablemente es «la cajita» que él quiere decir.
- En el caso `tall` las rayas laterales del marco siguen hacia abajo por encima de la barra de pestañas oscurecida, hasta el borde. Se ve raro (`shots/base-430-dark-debts-0.png`).
- Al abrir un recorrido justo después de cerrar otro, el primer cuadro trae el marco viejo (1–5 cuadros, con la opacidad del fundido cerca de 0; casi invisible).
- Con la pantalla muy baja (simulé teclado: 320×300), la tarjeta fija queda con top −115 y el título se sale arriba. En iOS el teclado no cambia `innerHeight`, así que es poco probable.
- La forma B de día (albaricoque al 45 % sobre crema) es tenue. A, C, D y E se ven en las dos claridades. D a 320 no tapa nada (va en el flujo debajo del monto).
- El aviso «Logro nuevo» encima de la tarjeta (cuadro b#31 de Wilmer) no se reprodujo: cambiar de pestaña lo apaga antes de que abra el consejo.
- Sin iPhone no puedo cerrar esto: si `preventDefault` en `touchmove` dentro del iframe anidado del visor de Claude frena el gesto en iOS. Si no lo frena, el diseño en la página sigue pegado, pero la tarjeta `tall` fija y lo de abajo se separarían.

## Cómo llegué aquí
- Supuse que el visor de Wilmer mide unos 430×751, como el constructor, y que «persona nueva» = una deuda sin nombre.
- Pesé más lo que Wilmer va a ver en su teléfono y lo que el spec dice literal («nunca tapa»).
- Dudas: el caso del tarrito depende del tiempo, y Chromium no es Safari.
- Sesgo: como adversario busqué romperlo. Por eso también dejé escrito lo que aguanta.
