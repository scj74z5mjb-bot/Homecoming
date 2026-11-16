# v7.61 · ronda 4 de la revisión de la matemática (para el revisor)

- **Qué revisar:** rama `proto/v761`, commit `46ef836`. Las reglas están en el spec, sección **8e**, puntos **5 (H4)** y **6 (H5)**, y la nota **N4** (rama App `claude/dreamy-faraday-wt46rh`, commit `9161b51`; el spec de `46ef836` es igual).
- **Qué pidió la ronda 3:** H4 («con esto queda en cero» no la deja en cero) y H5 (¿Y si…? pide de más con un pago a medias). Informe: `/mnt/project-files/revision/v761-revision-ronda3-2026-10-15.md`.
- **Decisiones de Wilmer:** «Arreglar antes» en la tarjeta de Revisión (15 oct, 22:55:09Z). «Aprobar» las dos reglas en la tarjeta de App (16 oct, 00:23:11Z). «Con stickers» para la subida a `beta-prueba` (16 oct, 00:22:35Z): los stickers 09 a 26 van en otra rama (`proto/v761-stk`, sin cambios de cálculo) y pueden subir antes que H4 y H5.

## Qué cambió (commits desde 51417c6)

| Commit | Qué |
|---|---|
| `f49ba66`, `4b68299`, `835b60b` | Spec al día con la rama App |
| `e1f566d` | Tus pruebas de la ronda 3, tal cual, en `pruebas/rev761/ronda3/` |
| `6c0fee5` | 8e.5 (H4): en el reparto del mes 1 desde la base, el interés de cada deuda es el mayor entre el de su saldo de partida y el ya anotado en los pagos normales del mes. También en lo que se cobra (`dueMin`) |
| `582da9a` | 8e.6 (H5): `wiNeed` = hoy + interés pendiente (de F1, al colón, menos lo anotado, piso 0) + póliza que falta − lo que falta de la fila; hacia arriba, piso 0 |
| `4ba8a18` | 8e.5 también en el paso 5 de Armá tu plan («Empezás por» y la deuda que cae primero) |
| `c7b87e7` | `v761rev.py`, `fechaquieta_ref.py` y `modelo_ind_mp.py` al día con 8e.5 y 8e.6, desde el spec, por un agente que no construyó el arreglo |
| `46ef836` | 8e.5: una deuda que empieza ese reparto en ₡0 no lleva interés; lo que se cobra con la regla cuenta en el piso de 8d.1 (`liveMins`) |

Dónde está en `app/index.html`: `dueMin`, `simulate` (opción `int1`), `monthSplit`, `recInt`, `wiNeed`; las llamadas en `monthPayments`, `f5Base`, `monthEnd`, `moreTo`, `targetDebt`, `wizTarget` y el paso 5.

## Tu modelo necesita la regla nueva

Tu `modelo.py` de la ronda 3 tiene la regla de antes de 8e.5. Para comparar, le hace falta el interés anotado del mes 1 (`int1`) en cuatro lugares: el interés del mes 1 en `simular`, `minimo_visible`, el piso de 8d.1 en `partes_mes` y `fin_mes1_b`, y la base de F6 en `nombres_b`. También le hace falta la guarda de ₡0: una deuda en ₡0 no recibe `int1`. Yo lo parché aparte para probar (`scratchpad/h4runm/modelo.py`), pero no lo uses como referencia: tu modelo tiene que salir del spec.

Con mi parche, en `quitadas_azar` semilla 2 quedan 0 diferencias en los casos 36, 92, 114 y 138. Sin el parche de F6, el 92 y el 138 daban otro nombre.

## Pruebas sobre `46ef836` (Chromium, letra del contenedor)

- `mathcheck.py`: 0 diferencias (240 + 580 escenarios, 297 de fecha quieta).
- `fechaquieta_ref.py`: TODO PASÓ (F4 0 de 1,500 con B; 1 con N2).
- `rev761/ronda2/ronda2test.py`: 19 de 19.
- `v761rev.py`: 206 de 206 (casos por idioma). `modelosindependientes.py`: 7 corridas pasan.
- Tus pruebas de la ronda 3 (antes de `46ef836`, sobre una copia igual al código de `4ba8a18`): `fila_cero` da ₡11,510 y después ₡0, con la misma fecha; `medias_extra` (120, semilla 21) 0 fallas (43 con 51417c6).
- Tus pruebas al azar sobre `46ef836`, con mi parche del modelo:
  - `quitadas_azar` (150, semilla 3): 0 fallas.
  - `medias_extra` (120, semilla 21): 0 fallas (63 filas «en cero», 5 con N2).
  - `ysi_azar` (150, semillas 11 a 13): 0 fallas de meses; 2 de interés por ₡1 (semilla 12 caso 69: ₡354,276 contra ₡354,275; semilla 13 caso 117: ₡94,394 contra ₡94,393). Es el redondeo de siempre.

## Lo que sé que queda

1. **«Lo de más va a» y ¿Y si…? pueden nombrar deudas distintas** (caso cero-bola). Está escrito en el spec como consecuencia de 8e.5; no es un error nuevo.
2. **N4:** N2 es excepción de F3, además de F4 (1 de 299 casos).
3. **Céntimos:** `wiNeed` redondea el interés al colón; el motor usa céntimos. ¿Y si…? puede diferir por ₡1 (vi 1 caso en `ysi_azar`).
4. **No comprobado:** iPhone, Safari, SF Pro.
