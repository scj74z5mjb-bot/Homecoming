# v7.61 · ronda 3 de la revisión de la matemática (para el revisor)

- **Qué revisar:** rama `proto/v761`, commit `51417c6`. La regla está en el spec, sección **8e** (rama App `claude/dreamy-faraday-wt46rh`, igual al spec de `51417c6`).
- **Qué pidió la ronda 2:** H1 (la fecha sale un mes antes con plata extra o un pago de más), H2 (¿Y si…? con ahorro negativo) y H3 (dos nombres para la deuda del mes). Informe: `/mnt/project-files/revision/v761-revision-ronda2-2026-10-15.md`.
- **Decisiones de Wilmer (15 oct):** «Esperar» la subida a `beta-prueba` (14:28:29Z); B para la fecha (18:39:18Z, y en la tarjeta 18:58:58Z); «Arreglar» la póliza repetida (18:27:56Z). `beta-prueba` sigue con la v7.60.2.

## Qué cambió (commits desde e9506e3)

| Commit | Qué |
|---|---|
| `c29f51a` | Pruebas de la ronda 2 (las del revisor tal cual) y `ronda2test.py` + `fechaquieta_ref.py` de otro agente, desde el spec |
| `831e945` | 8e.1 regla B (`monthEnd`, `opts.first` en `simulate`), 8e.2 (ahorro de ¿Y si…? de los planes de «Terminás»), 8e.3 (`more0`, `targetDebt`, `tg5`) |
| `43b2ee0` | Casos n2-f3 y poliza-2; modelo con 8e.1 B corregida y 8e.4 |
| `d601f22` | Correcciones de la revisión del código: N2 y F3 (el interés no se corta), deuda sin fila, D1 en `moreTo`, `wizNext5` del mismo plan, 8e.4 en la hoja |
| `1936249` | 8e.4: sin pagos este mes la póliza va tal cual (1.125) |
| `2bf0e51` | `v761rev.py` y `modelo_ind_u2.py` al día con 8e (otro agente, desde el spec) |
| `51417c6` | 8e.4: la póliza sigue la fecha del pago |

## Por qué B y no la regla de la ronda 2 (A)

La regla A (interés del mes 1 = el mayor entre el anotado y el de F1) la construí y la probé en la app: con `quitadas_azar.py` (150, semilla 2) arregló 4 fallas de F4 pero rompió otras 4 que antes salían bien (casos 72, 78, 80, 103: una deuda quitada más otra pagada de más; la fecha salía un mes después). Causa: el plan del mes 1 desde la base vuelve a pagarle a la deuda pagada de más con el pago del mes recortado por 8d.1. B define el mes 1 como «donde quedás si pagás lo que falta de Cuánto va», así que no depende de cómo se reparta el mes 1 desde la base.

## Pruebas (todas sobre `51417c6`, Chromium)

- Suite completa: 62 de 62 con Inter y 62 de 62 con Liberation Sans (con las repeticiones de abajo).
  - Primera letra: 3 fallas en la corrida completa (`v760d` por la póliza 1.125, arreglada en `1936249`; `v761rev` y `modelosindependientes` con la regla vieja, puestas al día en `2bf0e51`).
  - Segunda letra: `cambiartest` c20 (página de 328 px a 320), `tourtest` (tarrito) y `tuitest` u15 fallaron con otro agente corriendo a la vez; repetidas solas pasan. 27 corridas repetidas (las 12 pruebas que tocan «Ya pagué» con las dos letras, más esas 3) pasan todas.
- `ronda2test.py` (19 casos, otro agente): 0 fallas; 2 con `831e945`; 12 con `e9506e3`.
- `mathcheck.py`: 0 diferencias (297 escenarios de fecha quieta); 5 con `e9506e3`.
- `fechaquieta_ref.py`: TODO PASÓ.
- `quitadas_azar.py` (tuyo, 150, semilla 2): F4 0 de 150 (antes 5). Las 5 «fallas» que imprime son tu modelo con la regla vieja (meses de Tu plan +1); en las 5 las tres fechas son iguales.
- Del revisor del código (`scratchpad/rev831/`): `f3.py` 23 y 23 meses; `f4hoja.py` el saldo tras la hoja = el de `monthEnd`; `f4azar_sinpoliza2.py` 0 de 378; `ysi_sinpagos.py` 0 de 1,480 con meses distintos y 3 con intereses distintos hasta ₡0.68 (redondeo).
- `banco.py` 1 de 9: el medio céntimo de siempre.
- `nombres.py` N=1000 SEMILLA=20261015: ver al final.

## Lo que sé que queda

1. **N2** (pago menor que interés + póliza): la app no suma al saldo lo que no cubre; F4 puede fallar ahí. F3 sí se cumple.
2. **Céntimos:** la hoja de «Ya pagué» redondea el interés al colón; `monthEnd` usa céntimos. Diferencias de céntimos; una fecha justo en el borde podría correrse.
3. **H2** con planes coherentes no lo vi negativo en ninguna prueba, pero no está demostrado que no pueda pasar (con bola de nieve, mandar plata a una deuda puede cambiar el orden).
4. **Ambigüedades que el agente de pruebas anotó** (`pruebas/rev761/ronda2/INFORME-pruebas-8e.md`): lo que falta menor que la póliza que falta; «sin fila» con un pago normal; F6 mezcla el mes 1 desde la base con los meses del plan B.
5. **No comprobado:** iPhone, Safari, SF Pro; rendimiento en iPhone (`monthEnd` corre un plan más; en escritorio 13–22 ms por pantalla).

## Resultado de nombres.py N=1000 (SEMILLA=20261015, sobre 51417c6)

- 59 fallas contra tu `modelo.py` (que tiene la regla de F2 de antes de 8e):
  - 54 son «Tu plan dice N+1 meses y el modelo N» (y el paso 5 igual). Las 54 dan el mismo N que `fechaquieta_ref.terminas` con la regla B (script: `scratchpad/dbg/nomB.py`; 54 de 54 iguales).
  - 5 son las de siempre (359, 511, 567, 569, 656): iguales a las de e9506e3 y d58bcb1 (4 falsas alarmas de cuotas y la 511, de la clase de H3 de tu informe; 8e.3 no la cubre porque ahí no hay deudas quitadas: lo de más queda en ₡0 en el mes 1 por F5 A. Queda como nota).
- Los 1,000 casos contra el modelo B: 999 iguales; el 164 (las dos deudas en ₡0 hoy) da 1 en la app y en el modelo B, y Tu plan no muestra fecha.
- Ningún «₡-» en las 1,000 salidas de ¿Y si…?.
- Tu `modelo.py` y `quitadas_azar.py` necesitan la regla B para la ronda 3; no los toqué.
