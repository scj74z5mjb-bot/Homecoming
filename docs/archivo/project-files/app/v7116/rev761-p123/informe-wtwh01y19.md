# Verificación de modelo.py 6bh.3 (App, 14 nov)

## Verificación contra la app

**Veredicto: la regla es la misma.** La regla de 6bh.3 en `partes_mes` y en `monthSplit` es igual línea por línea, y con el mismo pago dan lo mismo en 11,184 de 11,184 estados. Las diferencias que encontré no salen de la regla. Salen del pago que cada parte de la app le pasa a `monthSplit`. Una es del modelo (P1) y la corregí en una carpeta nueva. Las otras dos (P2 y P3) son de la app y no las copié al modelo.

**La regla, línea por línea** (modelo m6bh3 contra `app/index.html` de HEAD e8560588):
- **c (lo que cobra el banco):** `alloc.min` en la app y `r['c1']` en el modelo. Es la póliza más el mínimo antes de lo de más, con el interés ya anotado (8e.5). Igual.
- **Termina:** `d.balance>.005 && payoff[d.id]===1` en la app y `saldo>0 y saldo del mes 1 ≤ 0` en el modelo. Igual con montos en céntimos.
- **Piso, parte y colones que sobran:** `lo = max(⌈c⌉, ⌈a⌉ si termina)`, `r = max(⌊a⌋, lo)`, `left = redondeo(Σa) − Σr`. Igual.
- **De dónde sale el colón (left<0):** de las que tienen r>lo, por a−c de mayor a menor, con empate por índice (sort estable en los dos). Si ninguna puede dar, el total sube. Igual.
- **left>0:** a las que tienen a>0, por a−r de mayor a menor, uno a cada una. Igual.
- **Lo único distinto es aritmética de la app:** `Math.round` sobre una suma en flotante, y `a−c` y `a−r` en flotante.

**Cuántos estados**
- **Barrido de punta a punta (`page.evaluate`):** 12,000 estados al azar (semillas 7 y 12, y 11 y 21 con el sesgo BORDE). Incluyen mínimos con céntimos que no terminan en .45, empates de decimales y de saldos, deudas que terminan, quitadas, int1, xc (8e.9), pagos con céntimos, compras a cuotas y la deuda de la bienvenida. Se compararon 11,184; los 816 restantes salen cortos en el modelo y también en la app.
  - `monthSplit` con el mismo pago del modelo: 0 diferencias.
  - Camino de «Cuánto va» (`monthPayments`) contra m6bh3: 27 diferencias, todas P1, y todas del barrido sesgado (11 y 21). En las semillas 7 y 12, ninguna.
  - Camino de `f5Base` contra m6bh3: 34 diferencias, todas P2 o P3.
  - Diferencias de motor: 0. Diferencias de regla: 0.
- **La regla sola, con `simulate` y `simular` cambiados por stubs:** 6,000 estados, 28 diferencias, todas de flotante.
  - 24 son sumas que terminan en .50 exacto: la suma en flotante da 154,139.49999999997 y `Math.round` le quita ₡1.
  - 4 son empates de a−r que el ruido del flotante rompe cuando hay dos o más deudas con decimales positivos.
  - Ninguna de las 28 sale del motor con un pago entero. Medí cuántas veces cae cada rama en los estados reales: left>0 nunca, y «varias pueden dar el colón» nunca. Las ramas de empate solo se prueban con los stubs.
- **Cobertura de las otras ramas:** c con céntimos 10,861; la que termina sube su piso 1,545; left<0 con alguna que da 4,167; sin ninguna que dé 989; el total sube 997.

**Diferencias, con ejemplo**
- **P1 (diferencia del modelo; corregida en m6bh3v).** Pasa con quitadas cuando el pago redondeado menos lo de las quitadas no alcanza los mínimos.
  - «Cuánto va» entra en el modo corto de 6bh.3: cada fila pide su `dueMin`.
  - El modelo pone el piso de 8d.1 y simula. Los céntimos de redondeo pasan como lo de más. Si terminan una deuda que debe más que ⌈c⌉, la regla de «termina» le sube ₡1.
  - Ejemplo: T debe ₡100.60, mínimo ₡99.30; tres tarjetas con mínimo ₡50.01; pago ₡300; ₡100 a una quitada. El modelo da [101,51,51,51] y «Cuánto va» da [100,51,51,51].
  - En el final del mes, `monthEnd` deja T en ₡0.60 y el `fin_mes1_b` de m6bh3 la deja en ₡0.
  - Otro caso del barrido (k=210): el modelo pide ₡13,058 y la app ₡13,057.
  - `f5Base` sí da 101, así que la app misma dice dos cosas distintas.
- **P2 (de la app).** `bud1` suma `dueMin(d)` sin el interés anotado. 8e.5 dice que ese interés «también cuenta para el piso de 8d.1», y el modelo y `simulate` lo cuentan.
  - Con eso, `monthSplit` sale corto dentro de `f5Base` donde el modelo no. En ese caso `f5Base` toma como «de más» todo lo pagado.
  - Ejemplo: deuda de ₡1,000 al 24 %, mínimo ₡5,000, ₡500 de interés anotado; pago ₡5,000 y ₡4,000 a quitadas. `bud1` da ₡4,020, que es menos que los ₡4,500 de mínimos con ese interés, y sale corto.
  - Junto con P1 cambia un monto (k=757: el modelo da ₡78,111 y la app ₡78,110).
- **P3 (de la app).** Con g=0, `bud1` pasa el pago sin redondear, y `f5Base` reparte los céntimos.
  - Ejemplo: con ₡101,248.57, «Cuánto va» y el modelo dan [67,401, 26,723, 7,126] y `f5Base` da [67,401, 26,722, 7,126].
  - Con .50 exacto, `f5Base` reparte ₡1 menos.

**Lo que cambia entre los modelos**
- **Del viejo a m6bh3:** solo `partes_mes`, el `import` de `ROUND_FLOOR` y el campo `c1` de `simular`. Nadie más lee `c1`.
- **De m6bh3 a m6bh3v:**
  - `partes_mes` tiene un parámetro nuevo, `filas=False`. Con `filas=True`, quitadas y Σmínimos ≤ pago < Σmínimos + lo de las quitadas, devuelve `[minimo_visible(d, saldo, int1)]`, que es el modo corto de 6bh.3.
  - `fin_mes1_b` (fuera de `partes_mes`) lo llama con `filas=True`. En ese caso «queda en cero» solo la deuda con `minimo_visible < min − 0.005`, igual que `clears` en el modo corto de la app.
  - `base_f5a` no cambia: sigue con el piso, como `f5Base`.

**Verificación de m6bh3v**
- Contra «Cuánto va» en los 11,184 estados: 0 diferencias, incluidos los 27 de P1.
- En el caso de T, `fin_mes1_b` da ₡0.60, igual que la app.
- `rev761/ronda2/quitadas_azar` en una copia: SEMILLA=23 caso 63, 29 caso 16 y 2 caso 33 pasan con m6bh3 y con m6bh3v. Con el modelo viejo, el caso 63 falla, así que la prueba sí puede fallar.
- Lo que espera `quitadas_azar` (Terminás, «Lo de más va a» y lo demás), en 4,800 casos (semillas 1–40 × 120): 0 diferencias entre m6bh3 y m6bh3v.

**Ruta del modelo final:** /tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/q45v/m6bh3v/modelo.py (md5 81a73344…). Los scripts del barrido están en /tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/q45v/esc6bh3/. Borré la copia /dev/shm/esc6bh3v.

**Cómo llegué aquí**
- **Supuesto:** que «Cuánto va» es `monthPayments` (pago redondeado menos las quitadas, sin piso) y no `f5Base`. La app usa las dos y no coinciden.
- **Lo que pesé más:** el texto de 6bh.3 «Modo corto» para las filas, y 6bv.1 para `bud1` en `f5Base`.
- **Dudas:**
  - Si Wilmer quiere el piso o el modo corto en ese caso de borde. El spec da apoyo a los dos.
  - Las ramas de empate no se pueden probar con estados reales.
  - Nada de esto está comprobado en iPhone.
- **No probado contra la app (solo leí el código):**
  - `fin_mes1_b` usa `max(0, parte − pagado)` y no los ⌈c − pagado⌉ ni ⌈a − pagado⌉ del «Pago a medias» de 6bh.3. Con pagos enteros, como en `quitadas_azar`, no cambia nada. Con pagos que tienen céntimos de .50 o más sí puede: con c = 200.90, parte 201 y pagado 100.50, la app pide 101 y el modelo 100.
  - El motor (`cents`) redondea hacia abajo cerca del 7 % de los intereses que caen justo en medio céntimo, y el modelo hacia arriba. Por ejemplo, ₡213.50 al 12 % da 2.13 en la app y 2.14 en el modelo. En los barridos no hizo diferencia.

## Corridas

Con el modelo nuevo (m6bh3v) se van los tres rojos que venían del modelo: SEMILLA=2 caso 33, SEMILLA=23 caso 63 y SEMILLA=29 caso 16, en las cuatro rondas. No aparece ningún rojo nuevo por culpa del modelo. Quedan dos rojos que salen igual con los dos modelos: el caso 40 de la semilla 2, que es de la prueba, y banco.py, que es el límite conocido K014 del motor. Además, n4_f3 dio un rojo en la primera corrida con el modelo nuevo; es una prueba inestable y al repetirla pasó.

Ojo: corrí contra el HEAD actual, **5ff98c3e**. La verificación citaba e8560588.

## Tabla (pasan X de Y; Chromium, contra la app de HEAD)

| Prueba (semilla por defecto, salvo que diga otra) | Viejo (0d071263) | Nuevo (81a73344) |
|---|---|---|
| rev761/nombres.py | 150/150 | 150/150 |
| ronda2, 3, 4 y 5 · nombres.py (cada una) | 150/150 | 150/150 |
| ronda2, 3, 4 y 5 · quitadas_azar (cada una) | 119/119 | 119/119 |
| ronda2–5 · quitadas_azar SEMILLA=2 | 118/120 (rojos 33 y 40) | 119/120 (rojo 40) |
| ronda2–5 · quitadas_azar SEMILLA=23 | 119/120 (rojo 63) | 120/120 |
| ronda2–5 · quitadas_azar SEMILLA=29 | 119/120 (rojo 16) | 120/120 |
| ronda3, 4 y 5 · extras_azar | 59/59 | 59/59 |
| ronda3, 4 y 5 · medias_extra | 60/60 | 60/60 |
| ronda3, 4 y 5 · ysi_azar | 59/59 | 59/59 |
| ronda5/centimos_azar.py | 145/145 | 145/145 |
| rev761/banco.py | 8/9 (K014) | 8/9 (K014) |
| v7116/k064_nombres.py | 9/9 | 9/9 |
| v7116/n4_f3.py | 12/12 | 11/12 en la primera corrida; con `SOLO=barrido` otra vez, PASA |
| ronda5/sonda_mes1.py (no tiene assert; 39 estados de centimos_azar semilla 1) | 31/39 cuadran | 38/39 cuadran |

En la sonda, «cuadran» quiere decir que el final del mes 1 de la app y el del modelo son iguales, sin contar la regla de céntimos.

## Rojos y su causa

- **Casos 33 (S2), 63 (S23) y 16 (S29): eran del modelo.** El mensaje era «Tu plan «Lo de más va a …» y el modelo […]». Con m6bh3v pasan. Corrí sin navegador lo que espera quitadas_azar con los dos modelos, en las semillas 1, 2, 23 y 29 (120 casos cada una). Solo cambian esos tres casos, y siempre en `nombres`.
- **Caso 40 (S2): es de la prueba.** Sale con los dos modelos y no usa el modelo. El mensaje es «8d.5: «Pongo un pago extra» no está y a alguna deuda le falta algo».
  - En ese estado, Banco Azul quedó en ₡0.40 y tiene su pago normal del mes (fila pagada).
  - La función `falta()` de la prueba toma `ceil(0.40)`, que da ₡1, y por eso concluye que a alguna deuda le falta algo.
  - El spec dice lo contrario. 8e.7 dice que esa deuda «no cuenta para decidir si queda alguna deuda a la que mandar plata extra (8d.5)». 6bn.2 y 6t.7 punto 6 (`DEUDA_EN_CERO = 1`, decidido por Wilmer el 28 oct) cuentan como 0 un resto de menos de ₡1 cuando hay pago del mes.
  - La app hace bien en esconder el botón. Hay que poner al día `falta()` en las rondas 2 a 5.
- **banco.py: es el límite conocido K014 del motor, no del modelo.** El mensaje es «(c) la app 240 m / 49937964.87 y el modelo 240 m / 49937964.88». Es el medio céntimo de 8d y 6y.3, y sale igual con los dos modelos.
- **n4_f3, barrido (solo en la primera corrida con el modelo nuevo): es de la prueba, que es inestable.** El mensaje es `ok_los_otros_56_igual_que_la_v7115` en falso. En el caso 36, ¿Y si…? leyó «Va a Banco Azul. Menos intereses ₡4,227…» en la app y «» en la v7.115.
  - La lectura de ¿Y si…? en extras_azar no usa el modelo.
  - Repetí el caso 36 tres veces contra HEAD y tres contra la v7.115. La v7.115 dio «» una vez y el texto completo dos veces. Las esperas fijas de 200 a 250 ms no alcanzan cuando la máquina está cargada.
  - El mismo vacío salió cuatro veces más en medias_extra y extras_azar de las rondas 4 y 5. Unas veces con el modelo viejo y otras con el nuevo, y en esas pruebas no cuenta como falla.
  - Al correr el barrido otra vez con el modelo nuevo, pasó.

**sonda_mes1.** No tiene assert. Usa estados del generador de centimos_azar, sin quitadas, porque sonda_mes1 llama a `fin_mes1_b` sin `gone`.
- Con el modelo viejo hay ₡1 de diferencia en 8 de los 39 estados (k5, k11, k19, k24, k25, k33, k34 y k38). Con el nuevo se arreglan 7.
- Lo que queda en los dos modelos viene de `DEUDA_EN_CERO`: la app deja en ₡0 las deudas con menos de ₡1 que ya tuvieron pago este mes, y el modelo no tiene esa regla. Eso explica todos los «0.00 contra 0.xx».
- También explica el k19. En avalancha, el modelo manda ₡1 a la deuda de ₡0.69 (Casa Gris), que cobra 36 %. Lo comprobé: si pongo Casa Gris en 0 en el modelo, sale 159,478.71, igual que la app.
- Es un hueco del modelo, aparte de 6bh.3.

**Cosas que cambian pero no se comprueban, todo en verde con los dos modelos:**
- En nombres.py, el campo `hits1` (de `plan_mes1`) cambia en 7 casos: 31, 40, 44, 46, 62, 76 y 117.
- En ysi_azar de las rondas 3 y 4, el campo `int_modelo` cambia unos céntimos en 8 casos, dentro de la tolerancia.

## Archivos

- Diff para `git apply` desde la raíz del repo: /tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/q45v/run/modelo-m6bh3v.diff
  - Cambia las 5 copias de `pruebas/rev761/**/modelo.py`.
  - Lo probé con `git apply --check` sobre HEAD y las cinco quedan con md5 81a73344…
- Logs, uno por prueba: /tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/q45v/run/logs/viejo/ y /tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/q45v/run/logs/nuevo/
  - Cada prueba tiene su `.log` y su `.fallas.json`.
  - La segunda corrida del barrido está en /tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/q45v/run/logs/nuevo/v7116_n4_f3_barrido_2.log
- Resumen: /tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/q45v/run/resumen.txt
- Repeticiones del caso 36: /tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/q45v/run/n4_36/
- Sonda: /tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/q45v/run/sonda/ (el archivo de estados es `arch_c1.json`).
- Predicción sin navegador: /tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/q45v/run/pred_quitadas.py

Borré mis copias de `/dev/shm`. También borré las 64 carpetas temporales que las pruebas dejan en `/tmp`: solo las que coinciden en prefijo y en segundo con el arranque de cada trabajo mío. Dejé sin tocar las que crean los subprocesos de k064 y n4 y las de otros agentes, porque no se pueden separar con seguridad.

## Cómo llegué aquí

- **Supuestos:**
  - Las pruebas que no usan `partes_mes` ni `fin_mes1_b` (banco y centimos) tienen que dar lo mismo con los dos modelos, y así fue.
  - Para que k064 y n4_f3 pudieran sacar la v7.115 y c1423d0d con `git archive` desde la copia, apunté `GIT_DIR` al worktree w7116. Es solo lectura.
- **Lo que pesé más:** que las diferencias de quitadas_azar coinciden exactamente con la predicción sin navegador, y el texto de 8e.7 y 6t.7.6 para el caso 40.
- **Corridas cortadas:** el corredor se cortó a las 2 h. Los trabajos que quedaron a medias los corrí otra vez enteros, y los logs son de corridas completas.
- **Dudas:**
  - La sonda solo cubre estados sin quitadas.
  - Que el barrido de n4_f3 falle a veces se ve también con el modelo viejo, pero no lo medí cuántas veces pasa.
- **No comprobado en iPhone:** nada de esto.
