# P118 · La quincena cuando te pagan desigual

**Lo que pasa hoy.** Te llegan ₡600,000 del 1 al 15 y ₡400,000 del 16 al fin de mes. Lo básico ₡700,000, ahorro ₡100,000. El día 20, Tu plata dice «Lo que te queda ₡200,000», y justo abajo «Esta quincena −₡50,000 te falta». Pasa porque lo que sobró del 1 al 15 (₡250,000) no pasa a la segunda quincena. Foto `HOY-dia.png`. Las fotos L, M y R son maquetas: solo cambia el texto de la cajita.

**¿Qué hacemos?**
- **L (recomendada): lo que sobra pasa a la segunda.** Desde el 16, la cajita suma lo que sobró. Del 1 al 15 no cambia. El día 20 dice «₡200,000 te queda». Foto `L-dia.png`.
- **M: repartir según el salario (60 / 40).** El día 20 dice «₡80,000 te queda». Ese número no sale en ninguna otra pantalla, y puede decir «te queda» cuando no alcanza. Foto `M-dia.png`.
- **R: mismo número, otra frase.** Sigue «−₡50,000», con «la otra quincena lo cubre» abajo (texto nuevo). Foto `R-dia.png`.

**Lo malo de L:** desde el 16, la cajita dice siempre lo mismo que «Lo que te queda»: mismo número, misma palabra. Solo sirve para abrir el detalle de las dos quincenas. Además cambia lo que elegiste el 3 nov (que lo que sobra en una quincena no pase a la otra), solo del 16 en adelante.

**Por qué L:** ningún número choca entre pantallas. Lo que sobró ya lo tenés en la bolsa. Del 1 al 15 sigue avisando si la segunda no alcanza. No tiene texto nuevo.

Después de tu sí: spec, referencia de otro modelo, prueba de otro agente y Revisión. No comprobado en iPhone ni en inglés.

| Te pagan | Día | Lo que te queda | Cajita hoy | L | M |
|---|---|---|---|---|---|
| 60/40 | 20 | ₡200,000 | −₡50,000 falta | ₡200,000 | ₡80,000 |
| 40/60 | 20 | ₡200,000 | ₡150,000 | ₡200,000 | ₡120,000 |
| 50/50 | 20 | ₡200,000 | ₡50,000 | ₡200,000 | ₡100,000 |

El día 10, L da lo mismo que hoy. Las tablas completas, con el día 10, están en `tablas.md`.

---

## Detalle para App

*Letras: en este detalle y en `tablas.md`/`modelo.py`, A = L, B = M y C = R (se cambiaron para no repetir letras del día).*

**Cómo se calcula hoy** (`app/index.html`):
- `proQuin()` (~línea 2442): `a1 = mín(round(S.pro.q.a), inc)`, `a2 = inc − a1`; `e1 = ⌊ess/2⌋`, `e2 = ess − e1`; `y1`, `y2` igual con `yr`; `dA` = filas de `monthPayments()` que vencen el 15 o antes, `dB = debt − dA`; el ahorro entero en la segunda. `q1 = a1 − (e1+dA+y1)`, `q2 = a2 − (e2+dB+y2+fund)`. `G = bgState().G` se reparte por fecha (nota E de 6ad.2): `G1` hasta el 15, `G2 = G − G1`. `q1p = q1 − G1`, `q2p = q2 − G2`.
- `pfMonthExtra()` (~2577), la cajita `#pfQNow`: `h=1 → q1p + mín(0, q2p)` (6an.5); `h=2 → q2p + mín(0, q1p)` (6an.4). Lo que sobra en `q1p` no pasa.
- `shQuin()` (~2613) muestra las dos cajas; `pfQPhrase()` la frase «Pasá…» / «Esta quincena no alcanza…».
- Invariante (6ad.2): `q1p + q2p = freeCash() − bgState().G = leftNow()`.

**Las reglas, formales:**
- **A:** `h=2 → q1p + q2p` (= `leftNow()`). `h=1` sin cambio. Cambia una expresión en `pfMonthExtra()`. Spec: cambia 6an.4 punto 1 (segundo guion) y 6an.5 punto 2. «te falta» / «te queda» por el signo, igual. `shQuin`, frase, Hoy, recibo, «Por día», 6bz.7: sin cambio.
- **B:** `f1 = round((q1+q2+G) · a1/inc)` = `round(free · a1/inc)`, `f2 = free − f1`; `b1 = f1 − G1`, `b2 = f2 − G2`; cajita `h=1 → b1 + mín(0,b2)`, `h=2 → b2 + mín(0,b1)`. Rompe «Entra − Sale − Otros = Queda» de la hoja si la hoja no cambia; habría que rehacer la hoja.
- **C:** número de hoy; línea chica: si `v < 0` y `leftNow() ≥ 0` → texto nuevo (clave nueva ES/EN, regla 7); si no, `pf_q_falta` / `pf_q_queda`.
- **Descartada, D (cajita = `leftNow()` también del 1 al 15):** con 30/70 el día 10 diría «₡200,000 te queda» cuando la primera quincena no alcanza por ₡50,000.

**Con ₡150,000 en «Otros» el 8** (de `tablas.md`): 60/40 día 20: hoy −₡50,000 falta · A ₡50,000 · B ₡50,000 · arriba ₡50,000. 60/40 día 10: hoy y A ₡50,000 · **B −₡30,000 falta** (con la plata en la mano). 30/70 día 10: hoy y A −₡200,000 · B −₡90,000. 40/60 día 10: hoy y A −₡100,000 (real: lo gastado pasó lo que entró).

**Archivos (esta carpeta):**
- `reproducir.py` → `repro.json`: la app real (Chromium 1243, 440×956, 10 y 20 oct 2026 10:00 CR), 4 repartos × 2 días × con/sin ₡150,000 en «Otros». Lee de la pantalla `#pfQNow`, `#untilCard`, `#pfQB1`, `#pfQB2` y la frase. Sin errores de consola.
- `modelo.py` → `tablas.md`: el modelo aparte (regla de hoy, A, B, C). `python3 modelo.py repro.json` compara la regla de hoy con la app: 16/16, con `assert`.
- `barrido.py` → `barrido.json`: 200 estados al azar (semilla 118; 0–3 deudas, gastos del año, gastos en grupos y «Otros», también de setiembre; día de pago 1/5/15/16/24/30/31; fechas 3, 15, 16, 24 y 31 oct). Desde el 16, `q1p + q2p = leftNow()` en 120/120; Hoy muestra `leftNow()` en 200/200; del 1 al 15 la cajita ≤ el mes en 80/80. Control (la prueba puede fallar): con la regla de hoy, 70 de 120 desde el 16 difieren de «Lo que te queda» y 25 dicen «te falta» con el mes alcanzando. En una muestra de 25: 15 con deudas, 8 con gastos del año, 8 con gastos anotados, 10 con el mes en negativo.
- `capturas.py` → `HOY/A/B/C-dia.png` y `-noche.png`: 440×956 (a 2×). HOY es la app; L, M y R son maquetas: solo se cambió el texto de la cajita en la página abierta. `index.html` no se tocó.
- Usan `pruebas/v780/_v780.py` del worktree (`WT=/tmp/claude-0/wt118` por defecto). Uso: `CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python3 reproducir.py`.

**Pruebas que leen `#pfQNow`** (por grep; con A habría que revisar las que miran el 16 o después con `q1p > 0`; no las corrí contra A): `v795/an4.py`, `v797/an5.py`, `v787/_g787.py`, `v787/gratis.py`, `v787/medianoche.py`, `v770/t70-c01.py`, `v770/t70-c05.py`, `v793/pagodemas.py`, `v7109test.py`, `v7821/_k.py`, `v7702/_v7702.py`, `v7703/_v7703.py`.

**Falta (regla 12):** no pasó por `revisor-entrega`. Sin commits ni push.
