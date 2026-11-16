# App · estado (2 nov 2026, 21:20Z)

beta-prueba en v7.92 (9f8b78a2, proto/v792 @ 02062f67; Wil «7.92 aprobada» 20:09:18Z; textos de emojis «El resto, apruebo» 20:25:08Z; cajitas con emoji «Ok me sirve» 20:27:24Z). Revisores: Fable high (revision/v792-revisor-2026-11-02.md) y uno aparte (revision/v792-revisor2-2026-11-02.md, «se sube»; H1 restaurar arreglado en 53fc4de6 sin 3.ª revisión; H4 anotar en ESTADO que en-03-t1 estuvo rojo en la v7.91). Tarjetas abiertas (21:40Z): quincena (cmsg_0133ZathTTJuAGqCPyYETvPG9NbYo9GZ1kBrwCuD5AEdL7, recom. «B con detalle»); pago de más A-R1/K039 (cmsg_0133ZathTTJuAGqCPyYETvPG1YH3xMt14vW98kmn2giAGQ); día 1 K036 (cmsg_0133ZathTTJuAGqCPyYETvPG6nByhmAiRaPgVJujJotKA4); mes K037 (cmsg_0133ZathTTJuAGqCPyYETvPGV1y8kKU6i32N65YYE16H17). Página https://claude.ai/artifact/VYLHpUpHucmSyR9SMNrycT; borrador y revisor en /mnt/project-files/app/tanda-2026-11-02-noche/. Antes: v7.91 (117f21db). Subidas en orden con Wil «ok si se mueve bien, sigamos adelante entonces» (17:38:29Z): v7.88 997edfcd, v7.89 f8848c80, v7.90 4db7f23d, v7.91 117f21db, cada una verificada con curl (/tmp/claude-0/v787s/verificar.sh).

## Ramas (todas en origin)
- proto/v788 @ 1aa53ed6: hoja del PRO con ejemplo. Lista, revisada.
- proto/v789 @ a41a34d5: emojis por grupo (6ac). Lista, revisión 4 arreglada y probada.
- proto/v790 @ a198bb66: une v789; spec 6ah; B1–B5, D1–D6, C1 (Revisión xhigh), «.5», escapes. Revisor Fable high y Revisión xhigh hechos (informes en /mnt/project-files/revision/v790-*). Pruebas en verde: arreglos, teclado, rev790, campos, v760, v760b (MOTORES=chromium), v7661 (arreglada en a198bb66: dos textos del consejo, ct_mn1_b y pp_ct_mn1_b). v751, invariantes, mathcheck y gratis en verde; v7661 completa en verde con a198bb66 (16:45Z). La v7.90 queda lista para subir (/tmp/claude-0/v787s/bat790f/resumen.txt).
- proto/v791 @ d1fb4d0c: pila de Hoy (6ai). Arreglos del revisor H1, H2, H5 y spec; 6ai.1.4 (q24 halló que la pila tapaba las pestañas a 320×568: `.pila{isolation:isolate}`, f1118dd8). hoytest cards_order arreglado (fd53581c: fallaba desde el 1 nov por el paso del aguinaldo, también en la v7.87). pila.py con 14 casos (26b61bfe, otro agente: parcial, compacta, nombre_largo, pestanas fallan con el código viejo y pasan con el nuevo, las dos letras). Batería v7.91 en verde: pila (dos letras), hoytest, journey, v727, v780 c01–c13, invariantes, q24, botones y margenes (dos letras).
- Segunda revisión Fable high (effort high, 16:05Z→16:16Z, delta e3388c18..c978930c): «se sube». B1 spec 6ai.5.3 con 38,5 px (2026cf63), B3 hoytest más estricto (d1fb4d0c, falla con la v7.90). B2 (Safari 15: durante la salida el borde se ve como banda plana de 20 px) queda así: clip-path no evita que la página se ensanche. B5: falta v791/pila.py en la lista de CLAUDE.md (no se edita por pedido de un agente; decide Wil). Informe /mnt/project-files/revision/v791-revisor2-2026-11-02.md.
- Página de fotos para Wil: https://claude.ai/artifact/MWRBZPY1gcwr5JTzL84aq3 (fuente /tmp/claude-0/pila/pagina/pila-v791.html). Mensaje a Wil 16:24Z pidiendo probar la v7.87 o «seguí».
- 17:28Z Wil: «Necesito ver como funciona antes de tomar decisión». Enlace aparte con la app v7.91 (d1fb4d0c) como página: https://claude.ai/artifact/8XCpj69Sw178Z2DBvExhss (botones Ejemplo y De cero; sin service worker ni manifiesto; fuente en el scratchpad proto791/, barra en /tmp/claude-0/proto791-barra.html; armado como el viejo herramientas/prototipo/armar.sh de 9187c9f6). Probada en Chromium, no en el visor en iPhone.

## Fallas que vienen de antes (no son de estas versiones)
- v729 tour_never_covers a 320 en «savings» paso 0: falla igual en la v7.87.

## Fotos
/tmp/claude-0/pila/shots/ (hoy-320/390/440 día y noche, anim-500 = la tarjeta saliendo). El contenedor se puede perder: rehacer con /tmp/claude-0/pila/fotos.py y anim.py desde pruebas/ si hace falta.

## Para decirle a Wil
- v7.90, B3: «Pegar lo del banco» sin monto → «Anotar a mano» → al volver, el cuadro trae lo pegado.
- v7.89: con teclado, las flechas mueven la fila. Nada visto en iPhone.
- v7.91: la tarjeta de pago con dibujo, bordes de la pila, salida con «Pagado ✓». Un pago parcial no la saca.

## Preguntas a Wil que siguen abiertas
Tarjeta de la pila (3 preguntas, construida con la recomendada). Tanda: textos de emojis 6ac.1, K016, R6 b, P064. Quincena A/B/«B con detalle»/C. Siguiente tanda: K036, K037, K038, A-R1.
