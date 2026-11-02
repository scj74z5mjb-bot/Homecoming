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

`ok_*` es lo nuevo (falla con la v7.90); `ok_control_*` pasa con las dos. Termina con `assert`.
Salidas: `salida-v790.jsonl` (FALLA, controles pasan) y `salida-v791.jsonl` (PASA).

No comprobado en iPhone (Safari, la letra SF Pro, el movimiento real a 60 Hz): todo es Chromium.
