# K287 · referencia independiente (spec 6v8.129)

Fuente única: el spec en `ace78de2` (rama `claude/project-thread-lni42k`), sección 6v8.129 puntos 1 a 8, más las reglas que esa sección nombra. La escribió el hilo de Kimi, que no construye la app. Fecha: 1 dic 2026.

## Qué leí y qué no

- **Leí (solo el spec, `docs/HOMECOMING-v7-SPEC.md` en `ace78de2`):**
  - 6v8.129 entero, con el punto 8 (los «Detalles de construcción»);
  - 6v8.126 (regla Y, sobre todo el punto 3, K281);
  - 6v8.121 (K257, K267 y K279, sobre todo los puntos 1, 9 y 10: `estInterest`);
  - 6by.2 y 6by.3 (N2 este mes, el umbral de ₡1);
  - 8e.1 B y 8e.4 (el final del mes 1 y la póliza que falta);
  - F1 (la base del mes y el capital de un pago);
  - C2 y C3 (el orden del mes y el redondeo a céntimos);
  - lo que el spec dice de `balAdv` y de la regla 9 de 6bo.7, solo para saber qué es un adelanto.
- **No abrí:**
  - `app/index.html` ni `v8/js/` para esta tarea;
  - las pruebas del Constructor para K287;
  - nada de `/mnt/project-files/constructor/2026-12-01-k287/`, ni siquiera el borrador que cita el spec;
  - ningún commit del Constructor después de `ace78de2`. De `ace78de2` leí solo el spec.
- **Código de la app que vi antes, en otras tareas:**
  - el 30 nov leí `slotRoll`, `jarState`, `hoursFloor`, `loadDemo` y el `render` que hace rodar los números;
  - el 29 nov leí `extraConfirm` y `payCommit` en `v8/js/99d-pago-del-mes.js`, cerca de la línea 128.
  - Nada de eso es `monthEnd`, `monthEnd0`, el interés del mes ni el cierre del mes.

## Archivos

- `k287_ref.py`: la referencia. Solo usa la biblioteca de Python. Todas las cuentas son con `Decimal`; no hay floats.
  - Al correrla, comprueba los casos fijos con `assert` y escribe los casos al azar.
  - Hoy da **18 de 18** casos fijos.
- `casos-k287.json`: los casos que la prueba usa para comparar la app con la referencia. Son **18 fijos y 200 al azar** (`N=200`, `SEMILLA=287`). En los casos al azar hay **243 filas K287**. El md5 es `3a01912f` y no cambia al correrla otra vez.
  - **Cada caso trae:**
    - `deudas`;
    - `eventos` con fecha: `alta`, `pago`, `extra`, `saldo` a mano, `deshacer`, `pago_atrasado` y `abrir`;
    - `desde`;
    - `esperado`, con cuatro partes:
      - `saldos_al_abrir`: el saldo de cada deuda el primer día que se abre la app en cada mes, ya con la suma;
      - `filas`: las filas del historial, con la fecha, el mes, el monto, el texto «+₡…», la clave y si cuentan en «Pagaste»;
      - `notas`;
      - `b0_sube`.
  - La prueba arma el mismo estado en la app con los mismos eventos y reloj, y compara.
- La cuenta de una deuda en un mes es `cuenta_del_mes()`. Devuelve también los pasos (F1, el interés, `pi`, `pf`, lo pagado, `n2`, `k281` y la razón), para que una diferencia se pueda ubicar.

## La regla, como la lee la referencia

Para cada deuda que no sea compra a cuotas ni «Faltan de anotar» (8 b), y para cada mes M ya terminado desde el mes `desde` (8 a), el cierre corre la primera vez que se abre la app en un mes posterior (punto 2):

1. Los pagos que cuentan son los normales de M a esa deuda. Si no hay ninguno, no se suma nada (punto 2).
2. El capital de cada pago es `max(0, total − interés − póliza)` (F1, 14 oct).
3. La base es `F1 = saldo guardado al terminar M + Σ capital` (F1).
4. El interés de la base es `cents(F1 × tasa ÷ 1200)` (6by.2, 6v8.126 punto 3).
5. `pi = max(0, interés de la base − Σ interés escrito)` (6by.2, 8e.1 B).
6. `pf = max(0, póliza del mes − Σ póliza escrita)` (8e.4).
7. Hace falta la fila pagada: algún pago de M dice «Sí, era todo», o el caso trae `_cubre` (punto 1; ver H2).
8. Hace falta una de estas dos condiciones:
   - N2: `Σ capital ≤ 0.005` y saldo `> 0.005` (6by.2);
   - K281: `Σ (total − póliza) < estInterest − 0.005`. `estInterest` va en colones enteros, o en céntimos si es en dólares (6v8.126 punto 3 y 6v8.121 punto 10).
9. Además, `pi + pf ≥ 1` (₡1 o US$1).
10. Si el saldo se escribió a mano el día del último pago normal de M o después, no se suma (punto 3).
11. Se suma `pi + pf` en céntimos, sin redondear. El saldo de inicio (`b0`) sube lo mismo, y queda una nota con la deuda, el mes, el monto y el día (puntos 1, 2 y 4).
12. **La fila** (punto 5 y 8 e) lleva:
    - la fecha del día en que se sumó;
    - la clave `dh_row_k287`, o `dh_row_k287_ins` si `pf > 0` (H6);
    - el mes en minúscula en español;
    - «+₡10,606» redondeado a la unidad (H5);
    - que no cuenta en «Pagaste en total» ni en «Historial de pagos».
13. **Pago de un mes cerrado que se deshace o se agrega con fecha vieja** (8 d):
    - el saldo al final de M se rearma como el saldo de hoy, más el capital de los pagos normales de los meses siguientes, menos las sumas de M y de los siguientes;
    - se rehace la cuenta de M, y el saldo cambia por la diferencia contra la nota;
    - si el saldo se escribió a mano después de M, no se toca.

## Casos fijos (18 de 18)

| Caso | De dónde | Saldo esperado |
|---|---|---|
| `borrador_353524` | directora (borrador) y 6v8.126 caso (c): ₡353,524 al 36 %, ₡5,000 con ₡0 de interés, «Sí» | ₡359,129.72 el 1 dic |
| `borrador_con_no` | el mismo, con «No, me falta pagar» | ₡348,524 (H2) |
| `n2_700000` | 6by.2: ₡700,000 al 36 %, ₡18,000 todo de interés, «Sí» | ₡703,000 |
| `llega_100000` | 6v8.121 punto 5, con «Sí» | ₡70,000, sin suma |
| `borde_A` y `borde_B` | 6v8.121 punto 10, con «Sí» | A suma ₡10,605.60 (₡353,520.00); B no suma (₡342,908) |
| `poliza_no_llega`, `poliza_llega` y `poliza_falta` | 6v8.121 punto 10 y 8e.4 | ₡500,000.01; ₡490,000; ₡508,000 con `dh_row_k287_ins` |
| `a_mano_despues` y `a_mano_antes` | punto 3 | no suma; suma |
| `desde_diciembre` | 8 a | noviembre no se cierra |
| `bienvenida` | 8 b | no se cierra |
| `dos_meses` y `dos_cierres` | punto 2 | ₡359,129.72; ₡364,903.61 |
| `dolares` y `menos_de_1` | punto 1 (US$1) | US$2,030.00; US$40 (N2 con `pi` de US$0.50) |
| `deshacer` | 8 d | la suma se quita: ₡353,524.00 |

**La comprobación puede fallar.** Medí 10 mutantes de la referencia, y cada uno tumba al menos un caso fijo:
- estInterest en céntimos también en colones: 2 casos;
- quitar la póliza del capital: 2;
- no mirar «Sí»: 1;
- `pf = 0`: 1;
- sin el umbral de 1: 1;
- sin la guarda del saldo a mano: 1;
- F1 sin el capital: 7;
- sin `desde`: 1;
- cerrar «Faltan de anotar»: 1;
- no rehacer: 1.

**Las ramas en los 200 casos al azar** (cuentas de cierre por deuda y mes):
- se suma: 593 (365 con N2 y 567 con K281; algunas cumplen las dos);
- fila sin pagar: 1,548;
- lo pagado cubrió el interés: 523;
- mes sin pagos: 566;
- menos de 1: 146;
- saldo a mano: 28.

## Hallazgos: puntos que el spec no decide o donde se contradice

- **H2, importante. La fila sin pagar no suma nada, y eso deja abierto el problema de R3.**
  - El punto 1 dice «el mismo monto que `monthEnd` suma al fin de M **con la fila pagada (`x.paid`)**». Lo leí como una condición.
  - Entonces, si alguien anota ₡5,000 con ₡0 de interés, contesta «No, me falta pagar» y no paga más, el 1 dic no se suma nada: queda en ₡348,524.
  - El mismo pago con «Sí, era todo» sí suma: queda en ₡359,129.72.
  - En el caso de 6v8.121 punto 9, durante el mes el plan cuenta ese interés por la rama «con algo que falta». El día 1 la base no lo trae, y «Terminás» puede salir antes sin que la persona haga nada. Es el mismo problema que el «De dónde viene» de 6v8.129 quiere cerrar, pero para la fila sin pagar.
  - **Hay que decidir** si la fila que termina el mes sin pagar también suma el interés que lo pagado no cubrió. Es matemática, así que no lo adiviné.
  - Además, `x.paid` sin «Sí» depende de «lo que el plan le pide ese mes» (6v8.126 punto 3). La referencia no calcula el plan. Toma la fila como pagada solo con «Sí», o con `_cubre` en el caso. En los casos al azar, un mes sin «Sí» paga menos que el mínimo, y supongo que la fila pide al menos el mínimo (C4). Con «Sí», lo pagado no pasa del mínimo, para que F5 A no actúe.
- **H1. El redondeo de un empate no está escrito.** C3 dice «a céntimos» y 6v8.121 punto 10 dice «a colones enteros», pero no dice qué pasa con una mitad exacta. La referencia redondea la mitad hacia arriba, sobre el valor exacto. La app redondea con floats, así que en una mitad exacta las dos pueden diferir sin que haya error. Los casos al azar las evitan; los fijos no tienen ninguna.
- **H3. El punto 3 compara días, no horas.** Si el saldo se escribe a mano el mismo día del último pago, aunque sea antes de anotarlo, cuenta como «igual o posterior» y no se suma. Además, «su último pago del mes M» no dice si cuenta «Me cayó plata extra». Usé solo los pagos normales.
- **H4. Saldo escrito a mano a mitad de mes, antes de un pago.** F1 suma el capital de todos los pagos normales del mes, también los de antes del saldo escrito. Esos ya estaban en el número del banco. Entonces F1 sale más alto que el saldo de inicio real, y el interés también. El spec no lo dice. La referencia sigue F1 tal cual.
- **H5. Cómo se ve el monto de la fila.** 8 e da «+₡10,606» para ₡10,605.72, o sea, redondeado a colones. No dice si es la mitad hacia arriba, ni cómo va en dólares. La referencia da la unidad entera también en dólares («+$50»); ese texto no es parte de la cuenta.
- **H6. Cuándo va «con póliza».** Del punto 5 leí que `dh_row_k287_ins` va cuando la suma trae póliza que faltó (`pf > 0`). La otra lectura sería que va cuando la deuda tiene póliza, aunque `pf` sea 0.
- **H7. 8 d rehace solo «ese mes».** Si se deshace un pago de octubre cuando noviembre también está cerrado, la base de noviembre cambia, pero su nota no se rehace. El saldo queda distinto del que daría cerrar todo otra vez. No sé si es lo querido.
- **H8. Dos condiciones distintas para el saldo a mano.** El punto 4 dice «después del día 1» y 8 d dice «después de la nota». No dicen lo mismo cuando no hay nota: un mes que no sumó y que ahora suma por un pago con fecha vieja. La referencia usa «un saldo escrito en un mes posterior a M».

## Fuera de la referencia (no está en los casos)

- **Adelantos.** El punto 4 dice «no entran en la cuenta de M, como en `monthEnd` (`balAdv`)». Un adelanto es un pago de la cuota del mes que viene (6bo.7 regla 9). No modelé cómo se guarda ni a qué mes va.
- **Las copias de los pagos de la bienvenida** (6v8.108, K261) y **K258.** El punto 4 dice «como en `monthEnd`». Contarlas pide reglas que no leí enteras.
- **F5 A** (lo pagado de más que la parte del mes cuenta como extra) y el modo «cubierto» (D1). Las dos piden el plan.
- **Deudas quitadas** (el punto 4 dice «nada»). La referencia tiene la marca `quitada`, pero ningún caso la usa.
- **El archivo de respaldo** con notas (8 c).
- **Si el plan deja de terminar** (punto 6).
- **La parte del plan durante el mes** del punto 3 (que `monthEnd` tampoco sume ese interés).
- **«Debés en total» y las horas** (punto 5). Salen del saldo, así que basta comparar el saldo.

## Cómo se corre

```
cd referencia/k287
python3 k287_ref.py                    # 18 de 18 casos fijos y casos-k287.json (N=200, SEMILLA=287)
N=500 SEMILLA=7 python3 k287_ref.py --salida /tmp/otros.json
```
