# Revisión de la subida de la v7.70.4 · 28 oct 2026

Revisor: agente general con el rol de `.claude/agents/revisor-entrega.md`, modelo fable, esfuerzo high, solo lectura. Rama revisada: `proto/v7704` @ 78174e6. Subida a beta-prueba: abdafe3, 23:46Z. El index publicado tiene md5 5d346053, igual al de la rama.

**Veredicto:** se puede entregar diciendo X. X = el arrastre, el gesto de atrás y Safari no están comprobados en iPhone: aquí son un dedo de Chromium por CDP y `history.back()`.

## Comprobado
- Las 45 llamadas a `closeSheet`. Las que cierran todo solo se alcanzan desde atrás o desde Ajustes, y con la hoja abierta `.app` y `.tabs` están `inert`. Clics probados en logo, Ajustes y pestañas: ninguno llega.
- Llega un cambio del otro teléfono con la pregunta abierta, y después se toca afuera: se guarda un pago y el saldo cuadra.
- Recargar con la pregunta abierta no guarda nada (6t.8 punto 5).
- Si queda un `payPend` viejo, no guarda después: solo se consume cuando la pregunta (`#paCajitas`) está en pantalla.
- Cerrar de cualquier forma deja todo igual que tocar «No». Se compararon el historial, el foco, la hoja que queda, `SH`, el aviso y la pestaña: 0 diferencias en 8 comparaciones.
- La prueba independiente pruebas/v7704 falla con la v7.70.3 en t01–t05 y pasa con la v7.70.4, con las dos letras.
- Spec antes que código (65e1361 antes de 9666867). Un commit por cambio. Caché `homecoming-v7.70.4`. Sin lookbehind. Sin texto nuevo.
- Pasada completa (m7704): 0 claves `ok_*` en falso. `comm -23` entre las pruebas que hay y las corridas: vacío. flechatest solo con Chromium.

## No comprobado
- iPhone y Safari: el arrastre real, el gesto del borde y VoiceOver.
- La letra SF Pro.
- La llegada real del otro teléfono con servidor.
