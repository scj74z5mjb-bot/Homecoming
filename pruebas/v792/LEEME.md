# pruebas/v792 · pago igual a los intereses, la plata libre y Atrás que regresa (spec 6aj, v7.92)

`aj.py` es la prueba independiente de 6aj.4. La escribió un agente que no construyó la v7.92, desde el texto de 6aj.1 a 6aj.4 y el diagnóstico
K016, K013 y P064 (`tablero-2026-11-01/filas.md`). Los textos nuevos (plan_eq, plan_eq_ins, st_eq_t, st_eq_b, mn_free_b) están escritos en la
prueba, copiados del spec; no se leen de la app. De la app se usa lo que ya existía en la v7.91 para llegar y leer (estado en localStorage,
`sample()`, pestañas, la fila del ahorro de «Tu mes», `#fundMini`, `[data-step=under]`, `S`, `tab`, `history`, `simulate()`, `monthCost()`).

```
cd pruebas
export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
python v792/aj.py                      # la app de ../app
python v792/aj.py /ruta/a/otra/app     # otra carpeta (la v7.91: git archive origin/proto/v791 app)
SOLO=k016,libre,atras python v792/aj.py
FONTCONFIG_FILE=$PWD/letra-angosta.conf python v792/aj.py     # las medidas, con la otra letra
```

Reloj fijo: 21 oct 2026, 10:00 (el del diagnóstico). Anchos 320×568, 390×844 y 440×956, día y noche (color-scheme y `S.theme`).
Cada caso imprime un JSON con lo que falla (los `ok_*` que pasan solo se cuentan) y termina con un assert. `ok_control_*` pasan con la v7.91
y con la v7.92 (prueban que el montaje es el correcto); los demás `ok_*` son lo nuevo y fallan con la v7.91.

| Caso | Qué comprueba |
|---|---|
| `k016` | Tarjeta ₡1,000,000 al 24 %, pago ₡20,000 (igual): Deudas dice plan_eq (texto exacto sin etiquetas, el `<span class=warn>` aparte, los dos montos en negrita, una sola frase) y Hoy el paso st_eq_t / st_eq_b, ES y EN, 320/390/440, día y noche; préstamo con póliza igual usa plan_eq_ins; ₡19,999 y póliza ₡24,999 siguen «crece»; ₡20,001 sin aviso ni paso; redondeo: intereses ₡20,000.40 con pago ₡20,000 es igual, ₡20,000.50 no. Controles: simulate no termina (o sí, con ₡20,001), el paso de Hoy abre Deudas, nada se desborda. |
| `libre` | `sample()` con todas las deudas en ₡0 y pago ₡520,000: la línea de «Tu mes» (texto exacto ES/EN), no es un botón, cabe, va entre lo básico y el ahorro; sin fila «Tus deudas»; «Lo que te queda» sigue en ₡561,292 (con deudas, ₡41,292). Sin deudas anotadas, o con pago de ₡0,40, o con una deuda de ₡1: no sale. Con pago ₡1 sale con «₡1»; saldos de ₡0.004 cuentan como cero. |
| `atras` | Tu plata (bajada ~170 px) → fila del ahorro → Progreso → Atrás: Tu plata a la misma altura (±4 px); otro Atrás: Hoy. Con la pestaña de abajo, con la cajita de Hoy, recargando en Progreso, con la pestaña de abajo o el logo después de la fila: Hoy. «Un solo paso»: ver abajo. |

Lo que no se pudo comprobar o se comprobó de otra forma:
- No hay otra fila real que cruce de Progreso a una tercera pestaña (solo la del ahorro cruza). 6aj.3.4 («recordar es un solo paso») se prueba con un botón
  `data-action="tab" data-tab="debts"` puesto a mano en Progreso, sin `data-scroll`. No comprobado con una fila real.
- Atrás es `page.go_back()` en Chromium (popstate); no comprobado con el gesto del iPhone, como dice 6aj.3.6.
- Un caso que el spec no fija: pago de ₡20,001 con intereses de ₡20,000.60 (se ven iguales, pero el pago es mayor): no se prueba.
- La segunda parte de «un solo paso» (otro Atrás desde la segunda pestaña: Hoy) es lectura del spec («Recordar es un solo paso»).
