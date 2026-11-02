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
SOLO=borra_logo,borra_todo,borra_ejemplo,borra_arma,borra_restaurar,raya,desde python v792/aj.py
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

### Casos agregados (2 nov): 6aj.2.2, 6aj.2.5 y 6aj.3.3

Los escribió otro agente que tampoco construyó la v7.92, desde el texto de 6aj.2.2, 6aj.2.5 y 6aj.3.3 (corregidos por los dos revisores).

| Caso | Qué comprueba |
|---|---|
| `borra_logo`, `borra_todo`, `borra_ejemplo`, `borra_arma`, `borra_restaurar` | 6aj.3.3. Tu plata → fila del ahorro → Progreso (Atrás recordaría Tu plata) → el camino: el logo del encabezado; Ajustes › Más › «Borrar todo y empezar de cero»; Ajustes › Más › «Tarjeta, préstamo y carro» (datos de ejemplo); Armá tu plan abierto con `wizOpen()` y recorrido con sus botones hasta «Listo»; Ajustes › Más › «Restaurar un respaldo» con el selector de archivos (se queda en Progreso). (a) `*_atras_no_vuelve_a_tu_plata`: Atrás hasta la base, ninguna parada es Tu plata. (b) `*_sonda_atras_hoy_no_tu_plata` (todos menos restaurar): justo después, otro dibujo de Progreso que no pasa por la barra ni por una fila (`tab='progress';render()`) y Atrás: Hoy. Después de «Borrar todo» se sale de la bienvenida con «Ver con datos de ejemplo» y se marcan los consejos como vistos (si no, Progreso abre sus consejos, que son otro paso de Atrás). 390, día, ES. |
| `raya` | 6aj.2.2. `#mnFree` (todas las deudas en ₡0, pago ₡520,000) contra las filas de «Tu mes» con raya (todas menos la última): mismo padding de arriba y de abajo, mismo margen, raya de abajo de 1 px con el mismo estilo y color, y sin hueco con la fila de antes. 320/390/440 día y noche (EN también a 390). |
| `desde` | 6aj.2.5. `sample()` con las tres deudas en ₡0 y su último pago el 20 oct (₡140,000 + ₡165,000 + ₡215,000 = ₡520,000; día de pago 24). Relojes 21 y 23 oct (mismo mes): fila «Tus deudas» (en ES con «Pagadas este mes ✓»), sin la línea, y el 21 oct «Lo que te queda» ₡41,292. Relojes 24 oct (el día de pago) y 2 nov: la línea con ₡520,000 y sin la fila. ES y EN, 390, día. |

Medido el 2 nov (salida: `_resultado` de cada caso; las dos letras, la del contenedor y `FONTCONFIG_FILE=$PWD/letra-angosta.conf`, dan lo mismo):

| Caso | 0c7cc30c | 4ed3cfbf | 53fc4de6 | v7.91 (d1fb4d0c) |
|---|---|---|---|---|
| `borra_logo` | FALLA `ok_borra_logo_sonda_atras_hoy_no_tu_plata` (Atrás: Tu plata) | pasa | pasa | no se corrió |
| `borra_todo` | FALLA `ok_borra_todo_sonda_atras_hoy_no_tu_plata` | pasa | pasa | no se corrió |
| `borra_ejemplo` | FALLA `ok_borra_ejemplo_sonda_atras_hoy_no_tu_plata` | pasa | pasa | no se corrió |
| `borra_arma` | FALLA `ok_borra_arma_sonda_atras_hoy_no_tu_plata` | pasa | pasa | no se corrió |
| `borra_restaurar` | FALLA `ok_borra_restaurar_atras_no_vuelve_a_tu_plata` (después de restaurar, Atrás: Tu plata, otro Atrás: Hoy) | FALLA, la misma clave | pasa | no se corrió |
| `raya` | FALLA `ok_raya_*_mismo_padding`, `*_mismo_margen`, `*_raya_de_abajo_1px_igual`, `*_sin_hueco_con_la_fila_de_antes` en los 8 montajes (32 claves; la línea tenía 0 px de padding, 8 px de margen arriba y sin raya) | pasa | pasa | no se corrió |
| `desde` | pasa | pasa | pasa | FALLA solo `ok_desde_{es,en}_{24oct,2nov}_mes_siguiente_linea` (la línea no existía); lo del mismo mes ya pasaba |

`desde` pasa en todas las partes de la v7.92: 6aj.2.5 escribió en el spec lo que el código ya hacía (el commit 5c5325d1 es solo del spec). Que puede fallar se
comprobó con los pagos movidos al 20 set (otro período): en el mismo mes salen la línea y no la fila, y fallan `*_mismo_mes_*`.

Lo que no se pudo comprobar o se comprobó de otra forma:
- 6aj.3.3, la sonda: la única fila real que cruza de una pestaña a otra va a Progreso, y después del logo, «Borrar todo», el ejemplo o Armá tu plan la app no
  vuelve a Progreso sin la barra de abajo (que ya borraba lo recordado). Con un Atrás real lo recordado que quedó vivo en la 0c7cc30c no se ve (la parte (a)
  pasa con la 0c7cc30c en esos cuatro); se ve con la sonda, que dibuja Progreso con `tab` y `render()`. No hay un camino real de la app que lo muestre hoy.
- Armá tu plan no tiene botón en Progreso: se abre con `wizOpen()` y se termina con sus botones (Siguiente ×4, elegir camino, Listo); si los botones no lo
  terminan, `wizFinish()` y queda `arma_con_wizFinish` en info (no pasó en ninguna corrida).
- 6aj.2.5 no dice qué pasa si el día de pago cae en fin de semana: se usa el 24 tal cual (24 oct 2026 es sábado) y la prueba dice que la línea sale ese día.
- No hay otra fila real que cruce de Progreso a una tercera pestaña (solo la del ahorro cruza). 6aj.3.4 («recordar es un solo paso») se prueba con un botón
  `data-action="tab" data-tab="debts"` puesto a mano en Progreso, sin `data-scroll`. No comprobado con una fila real.
- Atrás es `page.go_back()` en Chromium (popstate); no comprobado con el gesto del iPhone, como dice 6aj.3.6.
- Un caso que el spec no fija: pago de ₡20,001 con intereses de ₡20,000.60 (se ven iguales, pero el pago es mayor): no se prueba.
- La segunda parte de «un solo paso» (otro Atrás desde la segunda pestaña: Hoy) es lectura del spec («Recordar es un solo paso»).
