# Adversario · F2 primer uso (proto/union) — 2026-10-02

Prototipo: `.claude/worktrees/union/app/index.html`. Comparación: v7.51 (`v751.html`, de `claude/dreamy-faraday-wt46rh`).
Scripts: `adv1.py` … `adv5.py` (Playwright, Chromium 1194, reloj fijo 2026-10-01 10:00 CR). Resultados crudos: `r1.json`.
`pruebas/primerusotest.py` en el prototipo: 32/32 en true, sin errores de consola.

## BLOQUEA
Ninguno. No logré romper el recorrido, perder datos al recargar ni dejar a nadie sin salida con algo que haya traído el prototipo.

## MENOR, del prototipo

1. **A 320 px, «Más abajo» tapa el aviso de la pregunta 3.** Pasa en español y en inglés, de día y de noche, con el aviso de pago («Pagás más de lo que te llega. Si está bien, tocá «Ver mis horas» otra vez.») y con el de ingreso bajo («Eso da ₡289 por hora…»). Es justo el texto que explica por qué no avanzó; además «Ver mis horas» queda cortado (540–592 con 568 de alto). A 360 y 390 no sale. No es «una línea al abrir», que Wilmer aceptó en 6l G: el aviso aparece después de tocar.
   Cómo: 320×568, pregunta 3 con deuda 3,500,000 y pago 180,000, escribir 80000 y tocar «Ver mis horas» (o pago 30,000 e ingreso 50,000).
   Capturas: `proto-q3-pension-es-320.png`, `proto-q3-bajo-dark-320.png`.
   Por qué no lo ve la prueba: `primerusotest` solo cuenta botones y campos, no `#onbErr` (role=alert). Arreglo posible: contar `.onb-err` entre lo que no se tapa, o bajar la página hasta el botón cuando sale el aviso.
2. **La tarjeta del nombre no es «chica».** A 320 ocupa la primera pantalla después del recorrido (≈210 px más «Hola», la fecha y la puerta), y «Tu próximo pago», lo principal de Hoy A, queda abajo, detrás de «Más abajo». A 390 sí se ve el pago (591–643 con las pestañas en 764).
   Captura: `proto-nombre-320.png` (`proto-hoy-390-nombre.png` para comparar).
3. **La píldora del idioma no está «siempre visible».** El encabezado no se queda fijo: a 320, en la bienvenida, apenas bajás para buscar «Empezar» la píldora queda fuera de la pantalla (top −280). Después de «Entrar» desaparece: en el recorrido, en Hoy y en Armá tu plan el idioma solo se cambia en Ajustes, y durante el recorrido Ajustes no se puede tocar. `primerusotest` exige que se esconda, así que fue una decisión. Toca preguntarle a Wilmer si «siempre visible» quería decir «en toda la bienvenida» o «hasta el final del primer uso».
   Captura: `proto-bienvenida-320-bajada.png`.
4. **«Vuelve si se cerró a medias» solo funciona al recargar.** Si se cierra con atrás o Escape se guarda `S.tourStep`, y solo vuelve al arrancar la app. En el iPhone, con la app instalada, volver a abrirla casi siempre sigue la sesión sin recargar, así que puede pasar días sin aparecer. Mientras tanto Deudas, Tu plata y Progreso tampoco dan sus consejos, porque `S.tips` no existe hasta que termina el de Hoy. Lo probé en Chromium; en el iPhone no lo verifiqué.
   Capturas: `proto-tour-320-tras-atras.png`, `proto-tour-320-deudas-tras-medias.png`, `proto-tour-320-tras-recarga.png` (aquí sí vuelve, en «2 de 4»).
5. **Para quien no tiene salario, las palabras no siguen a la pregunta 3.** La pregunta ya dice «salario, pensión, alquileres o lo que sacás de tu negocio», pero un pensionado ve después «₡462 la hora de trabajo» en la revelación y «Tu deuda, en horas de trabajo» en Hoy (lo decidió D2-A). El paso 3 del recorrido, cuando ya hay gastos básicos (`ct_today3_b`), dice «lo que te queda de tu salario», y ¿Y si…? dice «Me sube el salario» y «Sin salario…». No es falso para quien tiene salario, pero choca con la pregunta. Lo tiene que ver Wilmer.
6. El nombre que escribiste en la tarjeta se pierde si recargás antes de tocar «Listo». Enter guarda; cambiar el tema no lo borra. Es muy menor.

## MENOR, ya pasaba en la v7.51

7. **Sin ingreso no hay manera de seguir.** Con 0, «Poné un monto mayor que cero.». Una persona desempleada tiene que inventar un número; con ₡1 la app sigue y muestra 605,500,000 h, sin desbordar a 320 (`proto-sal1-reveal.png`, `proto-sal1-hoy.png`). En la v7.51 es igual (`v751-sal1-*.png`). La única otra salida es «Datos de ejemplo».
8. **Con el teclado, el foco se sale de la tarjeta del recorrido.** Tab llega al logo, al tema, a Ajustes, a la puerta y al campo del nombre detrás de lo oscuro; Enter sobre el tema cambia el tema con el recorrido abierto, y el recorrido no se rompe. En la v7.51 es igual.

## Lo que intenté romper y aguantó (prototipo)
- Teléfono en inglés (en-US): arranca en español. La píldora a 320 y 360, ES/EN, claro/oscuro, en los 5 pasos: no desborda (scrollWidth = ancho) y no toca el nombre.
- Recargar a media bienvenida: con el monto escrito sin «Siguiente», después de cambiar a English, con el aviso de la pregunta 3 a la vista (vuelve a avisar, en el idioma nuevo) y en la revelación (vuelve al paso 4). Atrás del navegador retrocede un paso. Sin errores.
- Durante el recorrido, tocar Progreso, Deudas, Tu plata, el logo, Ajustes y el tema no lo cierra (en la v7.51, tocar Progreso lo cerraba y te llevaba ahí). Recargar a mitad vuelve al mismo paso. En el último paso, tocar Deudas lo da por visto y abre los consejos de Deudas.
- «Más abajo» en la bienvenida y en Hoy a 320/360: nunca encima de un botón ni de un campo. Lo único que tapa es texto, y eso Wilmer lo aceptó, salvo el caso 1.
- El nombre con `<img onerror>` se escapa; «Ahora no» deja «Hola»; con datos de ejemplo desde la bienvenida en un teléfono en inglés sale en español, con la tarjeta del nombre y el recorrido.
- Ingreso de ₡1: sin desborde a 320.
