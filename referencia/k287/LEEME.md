# K287 · referencia independiente, versión 3 (spec 6v8.129 en 05a837fd)

Fuente de la regla: el spec en `05a837fd` (rama `claude/project-thread-lni42k`), sección 6v8.129. La sección es la misma en la punta `bad67a81`, y H8 (`705e8717`) es anterior. Trae:
- H2 y H7, que Wil aprobó por escrito el 2 dic a las 03:42:14Z;
- H3 en el punto 3: lo votó el 2 dic a las 05:35:50Z, «Guardar la hora ya», y aprobó la regla 3 a por escrito a las 06:30:34Z;
- H8 en el punto 4: lo votó a las 05:35:20Z, «Como hoy: devuelve el pago»;
- H5 y H6 en el punto 5: los cubrió la directora a las 04:28Z.

La escribió el hilo de Kimi, que no construye la app. Fecha: 2 dic 2026. Reemplaza la v2 (`0ef862a7` y `0fdbe180`, spec `ff0e3aa8`).

## Resultado

- **Referencia:** pasan 27 de 27 casos fijos. Los 18 mutantes de la referencia hacen fallar, cada uno, al menos un caso fijo (18 de 18).
- **La app en la punta `bad67a81` contra la referencia:** 225 de 226 casos. Pasan 200 de 200 al azar y 25 de 26 fijos (1,019 fotos comparadas).
  - Las cuentas coinciden en los 226 casos.
  - Lo único que falla es la fila del historial de `h8_mano_despues` (D2, abajo).
- **Mutantes de la app**, con los 26 fijos y los primeros 60 al azar. Cada uno pone su `window.__…` en `false`, y los cuatro hacen fallar la prueba:
  - `k287` (sin cierre): pasan 22 de 86;
  - `k287h2` (solo con la fila pagada): pasan 28 de 86;
  - `k287h3` (la regla del día): pasan 80 de 86, y caen `h3_tarjeta` y `h3_atrasado`;
  - `k287h7` (solo el mes cambiado): pasan 82 de 86, y cae `h7_octubre`.

## Qué leí y qué no

- **Leí, del spec en `05a837fd`:**
  - 6v8.129 entero;
  - 6v8.126 punto 3;
  - 6v8.121 puntos 1, 9 y 10;
  - 6by.2, 8e.1 B, 8e.4 y F1.
- **No abrí:**
  - el código de `app/index.html` ni el de `v8/js/`;
  - las pruebas del Constructor (`v8/k287.py`, `k287h3_barrido.py` u otras);
  - `/mnt/project-files/constructor/2026-12-01-k287/`.
- **Lo que miré de la app** (de `4552470f` y de `bad67a81`) **con la app corriendo, sin leer su código.** Esto hay que pesarlo:
  - **Al escribir el saldo en la hoja de la deuda** (`#dBal`, `debt-save`):
    - con un número distinto, la app guarda `balance`, `balAt` (el día) y `balT` (milisegundos), y mueve `b0` lo mismo que el saldo: ₡360,000 escrito con ₡5,000 pagados deja `b0` en ₡365,000;
    - con el mismo número que ya tiene, no guarda nada.
  - **Al anotar «Ya pagué»** (`pay`, `#pTotal`, `pay-confirm`): el pago guarda `anotT` (milisegundos). Con «Sí, era todo» guarda `all: 1`; con «No», no guarda `all`.
  - **«Deshacer el último pago»** está en Progreso › Historial de pagos (`undo-pay`). El caso H8 lo corrí entero por toques.
  - **La hoja «Moneda»** guarda `'₡'` o `'$'` (es la lección de D1 de la v2).
  - Nada de esto entra en la regla de `k287_ref.py`, salvo el `b0` al escribir el saldo. Eso no es regla de K287: es lo que la app ya hacía, y sigue el principio del punto 4 («para que lo pagado no cambie»). Antes la referencia ponía `b0` igual al valor escrito.

## La regla, como la lee la referencia

Para cada deuda que no sea compra a cuotas ni «Faltan de anotar» (8 b), y para cada mes M terminado desde `desde` (8 a), el cierre corre la primera vez que se abre la app en un mes posterior. Si pasaron varios meses, se cierra cada uno en orden (punto 2).

1. Cuentan los pagos normales de M. Sin ninguno, no se suma nada. La respuesta («Sí» o «No») no cambia la cuenta (H2).
2. El capital de un pago es `max(0, total − interés − póliza)`. `F1 = saldo al terminar M + Σ capital`.
3. `interés_F1 = F1 × tasa ÷ 1200`, redondeado a céntimos. `est` es el mismo interés a colones enteros (en dólares, a céntimos).
4. `pi = max(0, interés_F1 − Σ interés escrito)`. `pf = max(0, póliza − Σ póliza escrita)`.
5. Si `pi + pf < 1`, no se suma nada. Tampoco si lo pagado sin la póliza llega a `est`, con ₡0.005 de margen.
6. **El saldo escrito a mano (punto 3 con H3).** Se toma el último saldo de M que se escribió a mano y que cambió el número (H9). Se compara su día con el día del último pago normal de M:
   - **un día posterior:** gana lo escrito y no se suma nada (3 a);
   - **el mismo día:** se compara la hora del saldo con la hora en que se anotó el último pago de esa fecha (el más tardío). Si el saldo es posterior, gana lo escrito; si es anterior, se suma (el caso de la tarjeta).
     - Si el saldo o un pago de esa fecha no tiene hora, vale la regla del día: gana lo escrito (3 b).
     - La hora del pago es la de cuando se anotó, aunque la fecha del pago sea atrasada (3 a).
   - **un día anterior:** el punto 3 no frena y se suma.
7. Se suma `pi + pf` en céntimos. `b0` sube lo mismo. Queda una nota y una fila del historial:
   - la clave es `dh_row_k287_ins` solo si `pf` ≥ ₡0.005 (H6);
   - el monto va sin decimales: «+₡10,606» (H5).
8. **8 d con H7 y H8.** Al agregar o deshacer un pago de un mes cerrado M0, se repasa M0 y cada mes cerrado después, en orden:
   - Si la persona escribió el saldo a mano el día 1 del mes siguiente a ese mes o después, ese mes no se toca. Su nota queda igual, y deshacer igual devuelve el capital (H8).
   - Si no, se rearma el fin del mes:
     `fin = saldo de hoy + capital de los pagos y extras de los meses después − notas de este mes y de los siguientes`.
     Después se rehace la cuenta, con la guarda del punto 3, y el saldo y `b0` cambian por la diferencia contra la nota.

## Casos fijos (27 de 27)

| Caso | De dónde | Saldo final |
|---|---|---|
| `borrador`, `borrador_con_no` | ₡353,524 al 36 %, ₡5,000 sin interés; «Sí» y «No» (H2) | ₡359,129.72 |
| `n2_700000` | 6by.2 | ₡703,000 |
| `llega` | 6v8.121 punto 5 | ₡70,000 |
| `borde_A`, `borde_B` | 6v8.121 punto 10 | ₡353,520.00; ₡342,908 |
| `poliza_no_llega`, `poliza_llega` | 6v8.121 punto 10 (con la póliza entera) | ₡500,000.01; ₡490,000 |
| `a_mano_despues` | punto 3 | ₡360,000 |
| `desde_diciembre`, `bienvenida` | 8 a y 8 b | ₡348,524 |
| `dos_meses`, `dos_cierres` | punto 2 | ₡359,129.72; ₡364,903.61 |
| `dolares`, `menos_de_1` | punto 1 | US$2,030.00; US$40 |
| `deshacer`, `h7_octubre`, `extra_y_deshacer` | 8 d y H7 | ₡353,524.00; ₡359,129.72; ₡259,129.72 |
| `h3_tarjeta` | el caso de la tarjeta: saldo ₡353,524 a las 9 a. m. y pago a las 3 p. m. | ₡359,129.72 |
| `h3_inverso` | pago a las 9 a. m. y saldo ₡348,600 a las 3 p. m. | ₡348,600 |
| `h3_saldo_sin_hora`, `h3_pago_sin_hora` | 3 b | ₡348,524 |
| `h3_dia_despues` | 3 a: saldo escrito el 14 a las 8 a. m. y pago el 13 a las 3 p. m. | ₡348,600 |
| `h3_dia_antes` | saldo escrito el 12, pago el 13 | ₡359,129.72 |
| `h3_atrasado` | 3 a: saldo escrito el 13 a las 9 a. m.; pago con fecha del 13, anotado el 15 | ₡359,129.72 |
| `h9_mismo_numero` | se escribe el mismo número: no cuenta (H9) | ₡359,129.72 |
| `h8_mano_despues` | el caso medido de H8 | ₡365,000 |

Ya no hay casos de un préstamo cuyo pago no lleva la póliza entera. La directora pidió no armarlos (2 dic 06:36Z): en Costa Rica el pago de un préstamo siempre la lleva. Por eso salieron `poliza_falta` y `hueco_n2_poliza`, y el mutante «`pf = 0`».

**Mutantes de la referencia (los 18 hacen fallar algo):**
- la hoja en céntimos: 2 casos;
- el capital sin la póliza: 2;
- sin H2: 1;
- sin el umbral de 1: 1;
- sin la guarda del punto 3: 2;
- F1 sin el capital: 13;
- sin `desde`: 1;
- cerrar «Faltan de anotar»: 1;
- sin H7: 1;
- sin rehacer al deshacer: 2;
- comparar el interés escrito: 3;
- sin los extras en 8 d: 1;
- `b0` sin subir: 11;
- sin H3: 2;
- la hora desempata también otro día: 2;
- sin 3 b: 2;
- sin H8: 1;
- sin H9: 1.

**Casos al azar:** de 1 a 3 deudas, de septiembre a diciembre de 2026, con la apertura de enero.
- Hay 1,236 pagos con hora (uno de cada diez, sin hora), 153 saldos escritos a mano, 84 extras, 53 deshacer y 14 pagos con fecha vieja. Hay 496 filas K287, 33 rehechas por 8 d y 26 casos con un empate de H1.
- **Saldo y pago el mismo día:** 34 veces, 15 con el saldo antes y 19 con el saldo después.
- Deshacer con un saldo escrito en la misma deuda: 29 veces.
- **Lo que el generador evita:**
  - pagos de un mes que pasan del mínimo (F5 A);
  - préstamos con más de un pago al mes, o con un pago que no lleva la póliza entera (por eso un préstamo no se deshace);
  - un pago con fecha vieja a una deuda con saldo escrito;
  - escribir el mismo número;
  - dos cosas a la misma hora.

## La prueba de la app (`prueba_app.cjs`)

- **Cómo arma cada caso:** abre la app el día del alta, a 440 × 956 y en hora de Costa Rica, y escribe el estado. Después, por cada evento, pone el reloj en su día y su hora y escribe el cambio como lo guarda la app (lo visto arriba):
  - un pago lleva `anotT` si tiene hora, y `all: 1` con «Sí»;
  - un saldo escrito lleva `balAt`, y `balT` si tiene hora, y mueve `b0`; con el mismo número no cambia nada;
  - deshacer quita el pago y devuelve su capital.
- **Qué compara:** en cada `abrir` recarga la app y compara el saldo, `b0` y las notas, a menos de ₡0.005. En los fijos con una fila mira además la hoja de la deuda.
- **Lo que no puede probar:**
  - `bienvenida` no se corre.
  - «Deshacer» se escribe directo en el estado. El caso H8 lo corrí aparte por toques y da lo mismo.
  - La parte del punto 3 durante el mes (`monthEnd`).

## D2. La fila de K287 no se ve después de deshacer el único pago (H8)

Lo confirmé por toques en `bad67a81`:
1. «Ya pagué» de ₡5,000 el 13 nov a las 3 p. m., con ₡0 de interés y «Sí».
2. El 1 dic la app suma ₡10,605.72 y el saldo queda en ₡359,129.72.
3. El 5 dic escribo ₡360,000 en la hoja de la deuda.
4. El 6 dic toco «Deshacer el último pago» en Progreso › Historial de pagos.

Resultado: el saldo queda en ₡365,000 y la nota de noviembre (₡10,605.72) sigue, como dice H8. Pero la hoja de la deuda dice «Todavía no anotaste pagos de esta deuda.» y no muestra «Intereses de noviembre que el pago no cubrió · +₡10,606».

El punto 5 pide esa fila «con la fecha del día en que se sumó». La cuenta está bien, pero la persona ve ₡365,000 sin la línea que explica los ₡10,606. Es pantalla, no matemática.

## Huecos y notas

- **H9 (sin voto: es una lectura mía, y la app hace lo mismo).** El punto 3 dice «el día en que la persona **cambia** el saldo». Escribir el mismo número que ya tiene no cuenta como saldo escrito.
  - Ejemplo: tarjeta de ₡353,524 al 36 %. «Ya pagué» de ₡5,000 a las 9 a. m.; el saldo queda en ₡348,524. A las 3 p. m. la persona escribe ₡348,524, el número del banco.
  - Ese número no queda guardado como saldo escrito, así que el 1 dic se suma: ₡359,129.72.
  - Si «gana lo escrito» valiera también con el mismo número, daría ₡348,524.
  - En el voto de H3, el caso de la tarjeta («saldo ₡353,524 escrito a las 9 a. m.») da ₡359,129.72 con las dos lecturas.
- **Para la directora, no es hallazgo (HA):** el spec sigue sin decir qué pasa con un préstamo cuyo pago no lleva la póliza entera: 8e.4 suma la póliza que falta, y «si lo pagado cubrió el interés, no se suma nada». Los casos lo evitan.
- **H1:** la referencia guarda las dos formas de redondear una mitad.
- **Supuesto:** deshacer devuelve el capital. Ahora es regla, por H8.

## Fuera de la referencia

- adelantos;
- las copias de los pagos de la bienvenida y K258;
- F5 A;
- deudas quitadas;
- el archivo de respaldo (8 c);
- el punto 6;
- `monthEnd` durante el mes.

## Cómo se corre

```
cd referencia/k287
python3 k287_ref.py          # 27 de 27 y casos-k287.json (N=200, SEMILLA=287, md5 314ea111)
python3 mutantes_ref.py      # 18 de 18
APP=ruta/a/app/index.html CHROME=/opt/pw-browsers/chromium node prueba_app.cjs
APP=… MUTANTE=k287h3 node prueba_app.cjs     # tiene que fallar (también k287, k287h2, k287h7)
```
