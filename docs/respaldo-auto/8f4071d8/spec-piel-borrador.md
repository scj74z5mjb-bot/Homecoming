<!-- REEMPLAZA l. 73 y 77 de §6 (5a del plan de Diseño, recortado a lo decidido) -->
Regla (Wilmer, 10 oct, W21 «a»): se reemplaza la regla del 25 set «el lenguaje visual de v6.15 se conserva tal cual». Lo que cambia está en 6m (maquetas N y O, decisiones del 7 al 10 oct). W21 solo quitó la regla: lo demás de v6.15 que ninguna decisión toca se conserva, y los tokens de color no cambian de valor.

Todo cambio visual nuevo se propone en este documento y Wilmer lo aprueba antes de tocar el CSS.

<!-- SECCIÓN NUEVA, antes de «## 7. Proceso» -->
## 6m. Lenguaje de diseño: la Piel (v7.63)

Base: `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` (rama Diseño, las palabras de Wilmer) y el plan `docs/investigacion/2026-10-12/plan-maquetas-a-app.md` (P7 a P17, 5b). Aquí va solo lo decidido que entra en la v7.63. Lo de las pantallas (orden de Hoy, Deudas, la dona, la hoja «Ya pagué», Tu plata y Progreso: 6m.1, 6m.4, 6m.5, 6m.14, L32) se pega con la v7.64 y la v7.65, con lo que esté por decidir marcado. Manda sobre 6l cuando choca.

- **6m.2 · La cajita (LENGUAJE 2, 18 y 29).** Una cajita es un botón entero, con «›» arriba a la derecha y sin texto de enlace. Rótulo arriba y número debajo, a 12 px. Van en 2 × 2; debajo de 360 px de ancho, en columna. Blancas en las pestañas, celestes (`--accent-soft`) en las hojas. Dentro de una tarjeta (las dos cajitas de la quincena del PRO, en «Tu mes»): color papel con borde `--hair`, como en la Q (Wilmer, 17 oct, tanda única, «10A»; entra con el PRO). La pieza entra con su primer uso, en la v7.64 (prueba: `pruebas/v763/p16.py`, que hasta entonces falla porque no hay cajitas).
- **6m.3 · Densidad (LENGUAJE 3).** Siempre normal. Con pantalla de menos de 700 px de alto o de 375 de ancho se compacta; se decide al abrir y al girar, no al bajar. Nunca se achica la letra: se quita relleno o las cajitas van en columna. La letra grande espera W12.
- **6m.6 · Arte en las hojas (LENGUAJE 16).** En las hojas, el arte va chico arriba a la derecha y nunca en franja. La franja de las pestañas entra con cada pantalla (v7.64).
- **6m.7 · Rótulos (LENGUAJE 8; L32 3a).** Los de las cajitas van con mayúscula solo en la primera letra (CSS; el diccionario no cambia). «TU PRÓXIMO PAGO» y los rótulos de las tarjetas siguen en mayúscula.
- **6m.8 · Íconos (LENGUAJE 10).** En las filas, solo el «?» de «¿Cómo funciona esta pantalla?».
- **6m.9 · Flechitas (LENGUAJE 11 y 29; W8 «a»).** Todas terminan en la misma línea: ancho − 43 px (347 a 390, 277 a 320). La caja de «Cuánto va a cada deuda este mes» pierde borde y relleno. En «Pagos de este mes», la flechita va pegada al nombre de la deuda.
- **6m.10 · Botones (LENGUAJE 15; L32 5c).** «Ya pagué» va en albaricoque en toda la app, igual que «Ya lo pagué» (gasto del año) y «Anotar el pago», con letra `--on-apricot`. Los demás botones principales siguen azules. Los tokens no cambian.
- **6m.11 · «¿Cómo funciona esta pantalla?» (LENGUAJE 13; W9 «a»; L32 15a).** Al final de las cuatro pestañas, con el «?». Cuando entren la fila del PRO al final de Tu plata (PF1 C) y el consejo «¿Sabías que…?» al final de Hoy (pf4b B), la ayuda queda debajo de ellos. El texto ya existe (`ct_help`).
- **6m.13 · Ajustes, lo de la Piel (LENGUAJE 29; W7 «a»).** Las monedas miden 44 px de ancho. «‹ Atrás» va arriba, también en la pantalla del respaldo (detrás de `SW_RESPALDO`: en la beta no se ve).
- **6m.15 · Barras de avance (LENGUAJE 23).** 18 px de alto en el camino, el ahorro de Tu plata y el álbum. Las del carrusel de Deudas quedan como están hasta PM13. Al volver a dibujar, salen de donde estaban (W22, ya en la v7.61).

Sin texto nuevo. Sin matemática. Pruebas: `pruebas/v763test.py` (un caso por punto, de otro agente, vistas fallar con la v7.62).
