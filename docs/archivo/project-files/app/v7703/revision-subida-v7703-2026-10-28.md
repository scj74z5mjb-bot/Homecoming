# Revisión de la subida de la v7.70.3 · 28 oct 2026

Revisor: agente general con el rol de `.claude/agents/revisor-entrega.md`, modelo fable, esfuerzo high, solo lectura. Rama revisada: `proto/v7703` @ c68c643. Subida a beta-prueba: 4fcc841, 20:19Z.

**Veredicto:** se puede entregar diciendo tres cosas (dichas a Wilmer en el hilo de App, 20:2xZ).

## Comprobado
- rtest r20 y v7702 t02 g, a mano contra 6t.7: Tarjeta 36 %, parte 50,000 × 1,03 = 51,500, resto 1,500 → «Por pagar» 468,500 y queda 42,792; t02 g: parte 15,450, resto 450 → «Por pagar» 84,550. Los números están escritos a mano, no leídos de la app. Las dos fallan con la v7.70.2 y pasan con la v7.70.3.
- Ninguna prueba vieja pasa por casualidad (comparación inversa de claves `ok_*`).
- La prueba independiente pruebas/v7703 falla con la v7.70.2 solo en lo de 6t.6 y 6t.7.
- El código cumple 6t.6 y 6t.7 (Revisión 3, puntos 1 a 6). Caché correcto, sin lookbehind, paridad ES/EN, `esc()` en el nombre.

## Hallazgos
1. Regla 1: el commit 539b6c2 trajo `DEUDA_EN_CERO=1` antes de que Wilmer decidiera (17:18:31Z). Anotado en ESTADO 7b.
2. Regla del 3 oct: las pruebas viejas se pusieron al día en commits posteriores. Anotado en ESTADO 7b.
3. Céntimos el mes siguiente: una deuda con ₡0,60 muestra una fila de ₡1 en noviembre. Ya pasaba en la v7.70.2. Queda para otra tanda.
4. Dólares: `DEUDA_EN_CERO=1` vale $1 con `cur:'$'`, igual que `liveName` (8e.7).
5. 6t.6 «lo que cuesta»: quien paga a tiempo el año siguiente ve la pregunta una vez. Dicho a Wilmer.
6. ESTADO.md vive en la rama App, no en proto/v7703.

## No comprobado
iPhone, Safari, SF Pro, VoiceOver. El respaldo entre dos teléfonos con una fila `fin`. El modo «cubierto».

## Después del revisor
La pasada salió de una lista armada a mano y le faltaban 14 `*test.py`. Se corrieron antes de subir, todas sin claves nuevas en falso (ESTADO 7b, 28 oct). Logs en el scratchpad de la sesión de App: m7703.
