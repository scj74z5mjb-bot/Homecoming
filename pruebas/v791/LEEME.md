# pruebas/v791 · la pila de pagos de Hoy (spec 6ai, v7.91)

`pila.py` es la prueba independiente de 6ai.6. La escribió un agente que no construyó la v7.91, desde el texto de 6ai.1–6ai.5.
Del código solo se tomaron nombres para llegar y leer (`.pila`, `.pila-e`, `.pila-band`, `.pila-out`, `data-action` pay, pay-confirm, pay-all,
month, undo-pay, `#mpPay`, `.sw-pay`, `#confirmYes`, y `S`, `I18N`, `WEBP`, `monthPayments()` para leer).
La regla de rotación (mes 0–11 % n) y la de cuotas por nombre están escritas de nuevo en Python, con una tabla de 30 nombres a mano.
El recorte se compara píxel por píxel con los dibujos **originales** de Diseño (`claude/investigacion-finerd` @ 904d35f9,
`docs/investigacion/2026-11-01/pila-e-icono/final`, sacados con `git archive`, o `PILA_ORIG=carpeta`): el original puesto con
`object-position` y el recorte del spec contra la captura de la banda. Se busca el recorte que mejor calza (±0,10 en pasos de 0,01 y el del
otro tema); tiene que ser el del spec. No se leen los números de recorte de la app.

```
cd pruebas
CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v791/pila.py ../app
SOLO=bordes,anotar ...      # solo esos casos
SHOTS=carpeta ...           # guarda las fotos de Hoy a 320, 390 y 440, de día y de noche, antes y después de pagar, y 390×699 compacta
```

Casos: `bordes` (1, 2, 3, 5 pendientes y todo pagado → 0, 1, 2, 2, 0; aria-hidden; 12/9 y 24/18 px; fondo y borde de la tarjeta; brillo de día
y de noche), `anotar` (la copia sin ids, inerte, aria-hidden, «Pagado ✓» de I18N, a la derecha, +5°, sombra, menos de 1 s, sin
view transition, sin desborde; arriba la siguiente con su dibujo y un borde menos; Deshacer la devuelve sin animación con su borde),
`anotar_en` («Paid ✓»), `pagaste_todo` (con «¿Pagaste todo?» en medio), `reducir` (sin copia, sin transform, sin animaciones),
`otros_lados` (lista del mes y Deudas no animan, aunque antes se tocó «Ya pagué» en la tarjeta), `rotacion` (enero, febrero, julio,
octubre, diciembre para los tres tipos; todo el mes igual, con la hora de Costa Rica, al recargar; el día 1 cambia; dos tarjetas el mismo),
`nombres` (cuotas por nombre, tarjeta y préstamo no miran el nombre, HTML en el nombre), `recorte` (16 dibujos × día y noche a 440;
118 px de borde a borde, fundida abajo; 92 px con `body.compacta` a 320×568 y 390×699), `medidas` («Ya pagué» entero a 320×568; sin
desborde a 320/390/440 de día y de noche, quieto y durante la salida).

Casos de la revisión del 2 nov (hallazgos H1, H2 y H4, y q24; arreglados en el código, se corren con `SOLO=parcial,compacta,nombre_largo,pestanas`):
`parcial` (6ai.2.7, H1: un pago desde la tarjeta que no deja la fila del mes pagada, sea ₡10,000 con «No, me falta pagar», ₡10,000 cerrando
«¿Pagaste todo?» con Esc o ₡1,000 bajo el mínimo, no saca la copia ni dice «Pagado ✓», y la misma deuda sigue arriba con sus 2 bordes; control:
el pago se anotó, la fila sigue pendiente y un pago completo desde la misma tarjeta sí anima), `compacta` (6ai.5.3, H2: con `body.compacta`, a
320×568 de día y de noche, 390×699 y 375×667, la banda arranca a 1 px o menos del borde de arriba de la tarjeta y `.focus-card.pila-top` tiene
relleno 0; control: la clase `compacta` está puesta, la banda mide 92, y a 440×956 mide 118 y también cumple) y `nombre_largo` (6ai.5.3, H4: a
320×568 compacta, con «Tarjeta Banco Nacional de Costa Rica» y con un nombre de 60 letras, «Ya pagué» termina arriba de las pestañas; control:
compacta, el nombre largo ocupa más renglones que «Tarjeta Uno»). Contra la app de e3388c18 (antes de los arreglos) fallan los tres:
`parcial` sale la copia con «Pagado ✓» y debajo queda «Tarjeta Uno» con 2 bordes; `compacta` da relleno 16 px y la banda a 17 px; `nombre_largo`
da −3 px (botón en 491, pestañas en 488). Con la actual pasan, con la letra del contenedor y con `letra-angosta.conf`
(`cd pruebas; FONTCONFIG_FILE=$PWD/letra-angosta.conf python v791/pila.py ../app`). Para ver el fallo: `git archive e3388c18 app | tar -x -C /tmp/x`
y `python v791/pila.py /tmp/x/app`.
`pestanas` (6ai.1.4, q24: `.pila{isolation:isolate}`; a 320×568 y 390×844, de día y de noche, con 3 pagos y con un nombre largo, se
agrega un bloque alto arriba de la pila y se hace scroll hasta que la tarjeta de arriba, z-index 3, cubra las pestañas: en el centro de cada uno
de los 4 botones de `nav.tabs`, `document.elementFromPoint` tiene que caer adentro de `nav.tabs`; controles: la página se desplazó, la tarjeta cubre el
centro de cada botón y un punto de la tarjeta arriba de las pestañas cae en la tarjeta). Falla con 8dee08e1 (las 8 combinaciones: cae en
`.focus-card.pila-top`, `.eyebrow` o `.pila-body`) y pasa con f1118dd8. Se corre contra el 8dee08e1 con `git archive 8dee08e1 app`.

`ok_*` es lo nuevo (falla con la v7.90); `ok_control_*` pasa con las dos. Termina con `assert`.
Salidas: `salida-v790.jsonl` (FALLA, controles pasan) y `salida-v791.jsonl` (PASA).

No comprobado en iPhone (Safari, la letra SF Pro, el movimiento real a 60 Hz): todo es Chromium.
