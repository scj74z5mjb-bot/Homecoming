# Revisión · fecha quieta en «Tu lista» y «Se va primero» (v7.82, spec 6w.12.1 y 6w.12.2)

Revisión (hilo de Revisión), 30 oct 2026, 16:06Z (10:06 a. m. CR). Solo lectura. Esfuerzo xhigh.
Pedido: la directora reenvió el pedido de App a las 15:18:27Z. Tres preguntas: (1) ¿Q.R.payoff por deuda es correcto cuando Q.q es true? ¿Puede faltar en E una deuda viva? (2) ¿Pasa algo raro con deudas quitadas, en ₡0 este mes o a cuotas? (3) ¿Cuadra con el paso 5 (firstToFall sobre Z)?

Qué revisé:
- Rama `proto/v782-app`. El código está en `cf5da032`; el spec en `6e6cb3f9`. La punta ahora es `3cd8af1f`, que agrega la prueba `pruebas/v782/fechaquieta.py` y una nota en 6w.12.2. `3cd8af1f` no cambia `app/` (lo comprobé con `git diff --stat cf5da032 3cd8af1f -- app`: vacío).
- Base de comparación: `fca724d8`.
- El cambio en `app/index.html` es `tlData` (3 líneas) y el texto `ct_prog2b_b` en ES y EN. `planEndQ`, `simulate`, `firstToFall` y el paso 5 no cambiaron.
- La elección de Wilmer (A a las 15:15Z) la tomo del spec `6e6cb3f9` y del mensaje de App de las 15:15:53Z. No vi la tarjeta misma.

## Veredicto

La regla está bien construida. La fecha de cada fila sale del mismo plan que «Terminás». No salta al anotar un pago. La última fila dice el mismo mes que «Terminás». Nada **bloquea**.

Hay dos hallazgos **«conviene arreglar»**. En los dos, Hoy («Se va primero») y el paso 5 nombran deudas distintas. El spec 6w.12.2 dice que son la misma. Los dos pasan solo con un empate de mes. Cada arreglo es una expresión. No hay cuenta nueva ni texto nuevo. Los probé en una copia.

Hay tres **notas**.

## Respuestas a las tres preguntas

### (1) Q.R.payoff por deuda: correcto. Ninguna deuda viva falta en E.

Por el código:
- `E = f5Base(S.debts, …)` hace un `map` sobre todas las deudas. Tiene la misma cantidad, el mismo orden y los mismos id.
- El saldo de cada deuda en E nunca es menor que el de hoy. `monthBase` le suma el capital de los pagos normales del mes. `f5Base` usa `Math.max(ds[i].balance, …)`. Una deuda viva tiene más de ₡0,005 hoy, así que también en E.
- `simulate` da `ok:true` solo si todos los saldos llegan a ₡0,005 o menos. Anota `payoff[id]` el primer mes en que eso pasa, también el mes 1 (la rama `opts.first`).
- Entonces, con `Q.q`, cada deuda viva tiene `QP[id] ≥ 1`. El respaldo `qm || R.payoff[id]` no se usa con `q`.

Medido: 595 estados al azar (2 a 4 deudas, tarjetas, préstamos con y sin póliza, compras a cuotas, bola de nieve y avalancha, pagos del mes al azar, 20 % con pago a una deuda quitada). Las 595 dieron `q`. Ninguna deuda viva quedó sin mes quieto.

### (2) Quitadas, ₡0 este mes y cuotas: nada raro por esta regla.

Lo vi en la app real, con la pantalla y el paso 5 real:

| Caso | Base `fca724d8` | Nueva `cf5da032` |
|---|---|---|
| Deuda quitada con ₡95,000 pagados este mes | Lista: Préstamo B mar. 2027. «Terminás»: abr. 2027. No cuadran. | Lista: abr. 2027 = «Terminás». Igual después de pagar la Tarjeta A. |
| Una deuda queda en ₡0 este mes | Pasa a «Tachadas»; la otra sigue. | Igual. La otra no cambia de mes. Su número es 2 («La próxima»), como pide 6w.2 punto 4. |
| Avalancha, compra a cuotas que termina antes (Tele) | «La próxima» y Hoy: Tarjeta A (may. 2027). Al pagar, abr. 2027 y otra vez may. 2027. | Tele, ene. 2027, en la lista, en Hoy y en el paso 5. No cambia al pagar la cuota ni la tarjeta. |
| Pago a medias y después lo que falta | Préstamo B pasa de mar. a feb. 2027. | Nada se mueve. |
| Pago de más (F5 A) | — | Las dos fechas se adelantan un mes, y «Terminás» también. Es correcto: lo de más cuenta como plata extra. |
| Ejemplo (sample), con bola de nieve y avalancha; se pagan las 3 filas | Popular ene./feb. 2029; Carro ene./feb. 2030; salta en cada pago. | Feb. 2027, feb. 2029 y feb. 2030 en los 4 momentos. |

Sin fecha quieta (`q` false: D1 cubierto o asignado, o el plan quieto que no cierra), la fila usa `debtEndDate`, como dice 6w.12.1. Con D1 cubierto no salta nada. Ahí todas las deudas están hechas y corren un mes juntas.

Céntimos (K002): la v7.82 todavía no tiene K002. K002 está en `proto/v7821`. Esta regla no toca `liveName` ni `ceroFix`. Supongo que no chocan, pero no lo medí sobre una versión unida (inferido).

### (3) ¿Cuadra con el paso 5? El mes sí. La deuda, no siempre: C1 y C2.

En los 10 casos y en los 595 al azar, la primera fila y el paso 5 dan la misma deuda y el mismo mes. Las excepciones son dos casos con empate:

**C1 · conviene arreglar. Empate con fecha quieta: un pago da vuelta el desempate.**
- Pasos:
  1. Bola de nieve, ₡50,000 al mes, dos préstamos al 0 %. Préstamo X ₡60,000 (cuota ₡20,000). Préstamo Y ₡65,000 (cuota ₡30,000). Los dos terminan en dic. 2026.
  2. Antes de pagar: Hoy, la lista y el paso 5 dicen X.
  3. Se anota «Ya pagué» a Y por su fila exacta (₡30,000).
  4. Hoy pasa a decir «Se va primero dic. 2026 Préstamo Y», y la lista pone Y primero.
  5. El paso 5 real sigue diciendo «Préstamo X queda en cero en diciembre de 2026».
- Pasa igual pagando ₡40,000 a un Y de ₡90,000.
- Causa: `tlData` desempata con `rank` sobre los saldos de hoy (Y ₡35,000 < X ₡60,000). `firstToFall` del paso 5 desempata con `rank` sobre Z, los saldos con que empezó el mes (X ₡60,000 < Y ₡65,000). 8e.9 (H8) dice que el orden del mes 1 sale de esos saldos.
- Efecto: la fecha no salta, pero el nombre de «Se va primero» sí salta al pagar. Eso va contra 6w.12.2 y contra la idea de la fecha quieta.
- La prueba de App no lo ve: su caso de empate no tiene pagos este mes.
- Arreglo C1, solo en `tlData`, y solo cuando hay fecha quieta: desempatar con `rank` sobre `Q.E` de las deudas vivas. Es lo mismo que hace el paso 5. Sin `q` queda igual que hoy. Diff: `arreglo-C1.diff`.

**C2 · conviene arreglar. Empate sin fecha quieta: el paso 5 nombra una deuda que termina después.**
- Pasos:
  1. Préstamo X y Préstamo Y: ₡60,000 cada uno, cuota ₡20,000, 0 %, ₡40,000 al mes.
  2. El pago «Todas mis deudas» de la bienvenida (D1) está asignado a X. Eso deja `q` false, y X queda hecha este mes.
  3. En el plan de hoy, las dos terminan en el mes 3.
- Resultado en la v7.82:
  - Hoy: «Se va primero dic. 2026 Préstamo Y».
  - La lista: Y dic. 2026, X ene. 2027.
  - El paso 5 real: «Préstamo X queda en cero en enero de 2027».
- Causa: sin `q`, el paso 5 elige con `R.payoff` sin el mes de corrimiento (`f = firstToFall(W,R)`), pero muestra la fecha con corrimiento (`debtEndDate`). La lista ordena con corrimiento.
- En la base, Hoy y el paso 5 decían X los dos. Las dos estaban mal según 6w.12.2, pero coincidían. Con la v7.82 no coinciden.
- Cuándo pasa: en el primer mes de una persona nueva que contestó D1 con un pago, y solo con un empate en el plan de hoy.
- Arreglo C2, solo en el paso 5: sin `q`, elegir con el mes que se muestra, `R.payoff + 1` si el pago del mes está hecho. Diff: `arreglo-C2.diff`.
- C2 cambia qué deuda nombra el paso 5 en ese caso. Yo lo leo dentro de la A de Wilmer («la que de verdad termina primero, como dice el paso 5»). Si App lo lee como un cambio nuevo, es una pregunta corta a Wilmer.

Medido con los arreglos (copia `fix` = C1; copia `fix2` = C1 + C2):

| | Nueva | C1 | C1 + C2 |
|---|---|---|---|
| Prueba de App `v782/fechaquieta.py` (3cd8af1f) | 100 de 100 | 100 de 100 | 100 de 100 |
| Misma prueba con la base `fca724d8` | falla 23 (igual a lo que dice App) | — | — |
| C1, pago de ₡40,000 y fila exacta: Hoy / paso 5 | Y / X | X / X | X / X |
| C2, D1 asignado: Hoy / paso 5 | Y / X (ene.) | Y / X | Y / Y (dic.) |
| Mis 10 casos | — | iguales a la nueva salvo C1 | iguales salvo C1 y C2 |
| 595 al azar: falta en E / última ≠ «Terminás» / primera ≠ paso 5 / desorden | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 (los 595 tienen `q`; C2 no se activa ahí) |
| Errores de consola | 0 | 0 | 0 |

Base en los mismos 595: 506 saltos de fecha en 827 pagos exactos, 188 «última ≠ Terminás», 152 «primera ≠ paso 5», 196 listas fuera de orden. La regla nueva arregla todo eso.

## Notas

- **N1 · La fecha quieta se adelanta cuando la fila no cubre el interés.** En 6 de 827 pagos exactos al azar, una fecha se movió 1 o 2 meses antes. En los 6, la fila no cubre el interés del mes más la póliza.
  - Ejemplo: préstamo ₡548,000 al 24 %, cuota ₡15,200, póliza ₡13,000. Antes de pagar: 42 meses. Después de pagar ₡15,200: 41.
  - Causa: `monthEnd` supone que el interés que no se paga sube el saldo (₡556,760). Pero `payCommit` nunca sube el saldo: la hoja limita el interés a lo que se pagó (₡2,200), y el saldo queda en ₡548,000.
  - No viene de 6w.12: `planEndQ` no cambió, y «Terminás» ya lo hacía desde la v7.61. Ahora también se ve en cada fila.
  - Solo pasa con un mínimo que no cubre el interés y sin plata extra para esa deuda. No pido nada ahora. Va a la lista de después de la beta.
- **N2 · Texto del spec.** Si App toma C1, conviene que 6w.12.2 diga qué es «el orden del plan» en un empate: el del paso 5, con los saldos con que empezó el mes (8e.9).
- **N3 · Ramas.** La v7.82 (`proto/v782-app`) y la v7.82.1 (`proto/v7821`: K002, K003 y F1) siguen separadas. App ya lo tiene en su lista. Después de unirlas, conviene correr de nuevo `fecha_quieta.py`, porque K002 cambia qué deudas con céntimos están vivas.

Fuera de alcance: el orden estable de `Array.prototype.sort` (los empates dependen de él) lo exige ECMAScript desde 2019. No lo probé en WebKit, porque el contenedor no lo tiene. El paso 5 usa `wiz.budget`, `wiz.method` y `wizTo()`. Mientras la persona cambia el plan en Armá tu plan, el paso 5 muestra el plan nuevo y Hoy el guardado. Solo tienen que coincidir con los valores guardados.

## Pruebas del paso 5 con C1 + C2

Corrí las pruebas viejas que miran el paso 5 sobre la copia `fix2`: wiztest, cuotastest, v7602test, v760d, v761fecha, v761rev, v763/t11 y v7662/k12-paso5. Resultado:
- Pasan: wiztest, cuotastest, v7602test, v761fecha, v763/t11 y v7662/k12-paso5.
- v760d falla en x1-01 («b · se anotó un pago»). Falla igual en la nueva sin arreglo, así que viene de antes. Además pide WebKit, que el contenedor no tiene; la corrí con `MOTORES=chromium`.
- v761rev se cortó a los 900 s, con 180 casos impresos. Corría junto con otras pruebas. La estoy corriendo otra vez con más tiempo. Aviso solo si falla algo.

## Archivos

Carpeta `/mnt/project-files/revision/v782-fecha-quieta-pruebas/`:
- `fecha_quieta.py`: la sonda (los casos, la lectura de la pantalla, el paso 5 real y el barrido al azar con semilla 7).
- `dbg/salto.py`: mira por dentro un caso de N1.
- `correr_paso5.sh`: corre las pruebas viejas del paso 5.
- `arreglo-C1.diff` y `arreglo-C2.diff`: los arreglos, en formato diff contra `cf5da032` (sin la línea del arte).
- `salidas/`: resultados en JSON y registros de la base, la nueva, `fix` y `fix2`.

Para repetir:
```
CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome PRUEBAS=<pruebas de cf5da032> python fecha_quieta.py <carpeta app> salida.json
```
Opcional: `SOLO=empate_bola_fila`, `N_AZAR=0`.

## Cómo llegué aquí

- Leí el diff de `cf5da032` y las funciones que usa: `planEndQ`, `f5Base`, `monthBase`, `monthEnd`, `simulate`, `rank`, `firstToFall`, el paso 5, `debtEndDate` y `hoyFirst`.
- Después medí en la app real, con Chromium, a 390 px y con el reloj fijo el 2 oct 2026. Leí lo que se ve en Progreso y en Hoy, y el texto real del paso 5.
- Supuestos:
  - Pagué como la hoja «Ya pagué»: el interés de `payInt` y la póliza de `insLeft`.
  - En el barrido escribí los pagos directo en `S`, sin `save` ni pintar. Hacen lo mismo que `payCommit` en saldo y registro. Lo que se ve en pantalla lo comprobé solo en los casos fijos.
  - Mis préstamos al azar a veces tienen cuotas que no cubren el interés. Eso no es realista, pero así apareció N1.
- Dudas:
  - No sé cuántas personas llegan a un empate de mes. Los dos hallazgos lo necesitan, y el barrido al azar no encontró ninguno en 595 estados. Los dos casos los armé a mano a partir del código.
  - Por eso los dejo en «conviene arreglar» y no en «bloquea».
- Sesgo posible: busqué donde el código desempata, porque ahí sospechaba. Puede haber casos sin empate que no imaginé. El barrido al azar es la defensa contra eso.

Fuentes:
- Código y spec del repo, en las ramas y commits citados. Fuente primaria.
- La prueba de otro agente (`pruebas/v782/fechaquieta.py`). La corrí. No la reviso a fondo.
- ECMA-262, 2019 en adelante, `Array.prototype.sort`: el orden tiene que ser estable. Es el estándar oficial (Ecma TC39), fuente primaria. Lo cito de memoria, no lo abrí hoy.
