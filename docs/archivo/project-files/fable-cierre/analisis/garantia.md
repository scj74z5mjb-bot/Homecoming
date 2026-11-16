# Garantía (K063) · análisis para el cierre

**Fecha:** 9 nov 2026 · **Base:** `proto/v7112` @ 0152db65 (v7.112, copia de solo lectura) · Solo leí y corrí reproducciones cortas en una copia; no construí nada.

## En una línea

Las ocho cifras que la Revisión listó el 7 nov ya tienen prueba en `proto/v7112`; siete contra una cuenta propia y una («{n} h menos») solo contra el tarrito. Yo vi fallar dos con su mutante. Para cerrar faltan: la segunda mirada de la Revisión, una línea de App, dos respuestas de Wil y que las pruebas suban.

## 1. Las ocho cifras: ¿hay prueba que lea la pantalla y compare con una cuenta propia?

Rutas bajo `pruebas/` de `proto/v7112`. Todas entraron el 7 nov, después de la Revisión (09:21Z).

| Cifra | Prueba y línea | Cuenta propia | ¿La vi fallar yo? |
|---|---|---|---|
| Monto del `.ics` | `v7112/ics_monto.py` l. 92–93 (lee la descripción del archivo que baja) | sí: mínimo hacia arriba, en céntimos | **sí**: +₡1 → 10 claves rojas; sin cambio, verde |
| «N h» del tarrito y «Faltan N h» | `achtest.py` l. 246–279 (`horas_propias`; lee `#jarHero`) | sí: 137, 188 y 1,038 h a mano | no; lo dice el commit 2dcae35c |
| «Me cayó plata extra» (bajó la deuda, horas, aviso, pregunta de Deshacer) | `v784/pago_extra.py` l. 502–504, 384–388, 393 | sí: modelo de 6aa.1 y 6aa.2 | no; commit a14bc66b |
| «{n} h menos» | `v794/al.py` l. 409–413 | **no**: lo esperado sale de `hoursFloor()` de la app y del texto del tarrito | no; commit 6853fb50 |
| «unos {m} meses de trabajo» | `v794/al.py` l. 464, 479–483 | a medias: redondeo propio sobre las horas que muestra la cajita | no |
| Hoja «Por día» | `v766/t66-dia.py` l. 115–170 con el modelo de `v766/_v766.py` | sí: modelo aparte de 6o.1 (421 estados) | no; commit 07da0b81 |
| «¿Pagaste todo?» | `v7702/t11-pagaste-todo.py` l. 158–165, partes a mano en l. 33 | sí | no; commit f7bff41a |
| «Tus logros · {have} de {need}» | `v782test.py` caso c22, l. 1370 (`cuenta_propia`: 1, 5 y 9 de 26) | sí | no; commit aab10a40 |
| Monto del «¿Por qué?» del paso 4 | `v7112/por_que_paso4.py` l. 144–146 con `_motor_propio.py` | sí | **sí**: +₡1 → 2 claves rojas; sin cambio, verde |

- «{n} h menos» queda cubierta por cadena (el tarrito tiene cuenta propia en `achtest`, y `al.py` exige que la línea diga lo mismo que el tarrito). No es lo que pide la garantía al pie de la letra: falta una comparación directa.
- En «¿Por qué?» la frase `wz4_why_then_snow_cheaper` no se prueba: la prueba dice que no halló un estado que la muestre.
- Lista 1b de la Revisión: hay pruebas nuevas en `pruebas/v7112/` (`csv_pagos`, `historial_fechas`, `ingreso_hoja`, `logros_umbral`, `pro_sexta`, `racha_al_dia`, `reparto_dos`). No las corrí.

## 2. El % del camino en 100 % con deuda

Lo reproduje en la copia (Chromium, 390 px, reloj 28 oct 2026):

| Caso | Hoy (cajita) | Progreso | Hoja | Tarjeta de la deuda |
|---|---|---|---|---|
| Pagó ₡300,000, debe ₡1,000 | no sale | «100%» | «₡300,000 pagados de ₡301,000 · 100% pagado» | «99% pagado» |
| Igual, con un plan que no termina | «100%» | «100%» | «… · 100% pagado» | «99% pagado» |
| Pagó ₡1,500 de ₡300,000 (0,5 %) | no sale | «1%» | «… · 1% pagado» | «0% pagado» |

- Hoy la persona ve «100%» y todavía debe. Con una sola deuda, el mismo número sale distinto en dos pantallas.
- Causa: el camino redondea sin tope (`wayPct().toFixed(0)`, `app/index.html` l. 2735, 2747 y `shWay` l. 2753); la tarjeta va hacia abajo con tope de 99 (`debtPaidPct`, l. 2338).
- Wil no la ha contestado: no está en PENDIENTES ni en DECISIONES; el spec solo trae el ejemplo «3% pagado» (l. 3278) y la regla de la tarjeta (l. 2409: «Tiene que haber una sola cuenta»).
- **Elegiría: la misma regla que la tarjeta (hacia abajo, tope de 99 mientras quede deuda).** Quita el «100%» antes de tiempo y también el «1%» contra «0%». Cumple el spec l. 160: «nunca se muestra un logro antes de ganarlo». El tope solo deja viva la segunda diferencia.
- Es regla de cálculo: la decide Wil. La prueba de hoy (`k063/hueco10.py`, `camino()`) bendice el 100 %; hay que cambiarla con la respuesta.

## 3. Qué falta para cerrar K063 y quién

1. **Revisión:** repetir en 0152db65 los mutantes de las cifras de arriba y de la lista 1b. La fila dice «Sin comprobar por la Revisión todavía»; yo repetí 2 de 8.
2. **App:** en `v794/al.py`, comparar «{n} h menos» con una cuenta propia (la misma de `achtest`).
3. **App:** inventario al día con la v7.112 (`/mnt/project-files/app/k063-inventario.md` sigue en la v7.107 con notas): volver a medir los 14 mutantes sobre código que ya no existe, terminar la tanda 2 de pruebas rojas viejas, y decir qué pasa con lo que queda de 1b (no encontré prueba por nombre de clave para `cuo_left` ni `sh_debt_budget_up`).
4. **Wil:** el % del camino (arriba).
5. **Wil:** cómo se cuenta «Semanas con pagos». Hoy la semana corre desde el 1 de enero (`activeWeeks`, l. 2096): en 2026 un pago el miércoles y otro el jueves cuentan 2 semanas. El spec no lo define y por eso ninguna prueba lo puede fijar.
6. **App:** las pruebas suben con la v7.112. En `beta-prueba` (v7.111) solo está `k063test.py`; no están `k063/hueco10.py` ni `pruebas/v7112/`. Y la lista de pruebas de CLAUDE.md de `proto/v7112` no nombra ninguna.
7. **App:** el orden de las filas de «Pagos de este mes» no lo mira `hueco10` (mutante vivo de la revisión). No es cifra; una línea.

## Decisión por fila

- **K063:** no se cierra hoy. Se cierra cuando pasen los puntos 1, 2, 3 y 6. Bloquea la beta: es la garantía que Wil pidió. Tamaño M. No necesita a Wil, salvo las dos preguntas.
- **K063-camino (pregunta para Wil):** recomiendo la misma regla que la tarjeta. Tamaño S. Bloquea la beta.
- **K063-semana (pregunta para Wil):** recomiendo de lunes a domingo. Tamaño S. No bloquea la beta, pero sin respuesta esa cifra queda sin prueba.

## Lo que no pude comprobar

- No comprobado en iPhone ni en WebKit: todo fue en Chromium 1243. El Chromium 1194 de la tarea no existe en este contenedor.
- No comprobado con la letra angosta.
- No corrí `achtest`, `pago_extra`, `al.py`, `t66-dia`, `t11`, `v782test` ni las pruebas de la lista 1b: lo de esas filas sale de leer el código y los mensajes de commit de App.
- No comprobé qué queda de la «tanda 2» ni de la «segunda vuelta» de App: solo vi los commits del 9 nov que ponen pruebas viejas al día.
- No leí el hilo de Wil directo: que no contestó sale de buscar en PENDIENTES, DECISIONES y el spec.

## Cómo llegué aquí

Supuse que la copia de la v7.112 es igual a la punta de la rama (comparé los hashes de cinco archivos). Pesé más ver fallar una prueba que leer que falla. La duda mayor es cuánto de lo que App dice del 7 nov aguanta una segunda mirada. Sesgo posible: confié en los mensajes de commit para seis de las ocho cifras.
