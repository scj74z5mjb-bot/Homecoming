# K287 · referencia independiente, versión 2 (spec 6v8.129 en ff0e3aa8)

Fuente de la regla: el spec en `ff0e3aa8` (rama `claude/project-thread-lni42k`), sección 6v8.129, con los cambios H2 y H7 que Wil aprobó por escrito el 2 dic a las 03:42:14Z (9:42 p. m. del 1 dic en Costa Rica). La escribió el hilo de Kimi, que no construye la app. Fecha: 2 dic 2026. Reemplaza la versión 1 (`c7ea78bb`, spec `ace78de2`).

## Resultado

- La referencia: **20 de 20** casos fijos. **14 de 14** mutantes de la referencia tumban al menos un caso fijo.
- La app en `4552470f` contra la referencia: ****216 de 218** casos (sin mutante): **200 de 200** al azar y **16 de 18** fijos; 1,019 fotos comparadas. Los dos fijos que fallan son los bordes de 6v8.121 punto 10 (abajo). `hueco_n2_poliza` no cuenta (hueco HA) y `bienvenida` no se corre.**
- Las diferencias y los huecos están abajo, cada uno con un caso en colones.

## Qué leí y qué no

- **Leí, del spec en `ff0e3aa8`** (`docs/HOMECOMING-v7-SPEC.md`):
  - 6v8.129 entero (puntos 1 a 8, con H2 y H7 ya escritos);
  - 6v8.126 punto 3 (K281) y 6v8.121 puntos 1, 9 y 10 (K257, K267 y K279: `estInterest`);
  - 6by.2 (N2), 8e.1 B y 8e.4 (el fin del mes 1 y la póliza que falta), F1 (el capital de un pago).
- **No abrí:** el código de `app/index.html` ni de `v8/js/`; las pruebas del Constructor (`v8/k287.py` u otras); `/mnt/project-files/constructor/2026-12-01-k287/`; ningún commit del Constructor fuera del spec de `ff0e3aa8`.
- **Lo que sí miré de la app, y cómo (hay que pesarlo):** para escribir `prueba_app.cjs` abrí la app de `4552470f` en Chromium y miré el estado **mientras corría**, sin leer su código:
  - los campos de `S.debts` (`balance`, `apr`, `min`, `ins`, `b0`, `balAt`) y de `S.payments` (`debt`, `date`, `total`, `interest`, `ins`, `extra`);
  - `S.k287` (`desde`, `n` con `d`, `ym`, `a`, `at`, y `s`);
  - que existen `loadDemo`, `save` y `render`, y el botón `[data-action=dhist]` de la hoja de la deuda;
  - que la app no guarda un `desde` de un mes que todavía no llegó (lo baja al mes del reloj).
  - Nada de eso entra en la regla de `k287_ref.py`. Una corrección de la referencia salió de comparar con la app (ver «Lo que corregí»); la decide el texto del spec, que cito.

## Archivos

- `k287_ref.py`: la referencia. Solo usa la biblioteca de Python y `Decimal` (sin floats). Al correrla comprueba los casos fijos y escribe `casos-k287.json`.
- `casos-k287.json`: 20 casos fijos y 200 al azar (`N=200`, `SEMILLA=287`; 216 intentos, porque se descartan los que caen en un hueco o dejan un saldo negativo). Sale igual cada vez (md5 `4b95e980`).
  - Cada caso trae `deudas`, `eventos` con fecha (`alta`, `abrir`, `pago`, `pago_atrasado` con `para`, `deshacer`, `extra`, `saldo` a mano) y `esperado`:
    - `fotos`: en cada `abrir`, ya con los cierres, el saldo y el `b0` de cada deuda y las notas (deuda, mes, monto);
    - `filas`: las filas del historial (fecha, mes, monto, «+₡…», clave) y las que 8 d rehízo (`rehecho`, `antes`);
    - `huecos`: las cuentas que el spec no decide (la referencia no las llena);
    - `otra_mitad`: las mismas fotos redondeando la mitad hacia abajo (H1), o nada si no hay empates.
- `prueba_app.cjs`: arma cada caso en la app y compara (abajo).
- `mutantes_ref.py`: los 14 mutantes de la referencia.

## La regla, como la lee la referencia

Para cada deuda que no sea compra a cuotas ni «Faltan de anotar» (8 b), y para cada mes M terminado desde `desde` (8 a), el cierre corre la primera vez que se abre la app en un mes posterior; si pasaron varios meses, cada uno en orden (punto 2).

1. Cuentan los pagos normales de M a esa deuda (no «Me cayó plata extra»). Sin ninguno, no se suma nada (punto 1, voto del 2 dic 00:50Z).
2. **La respuesta de la fila no entra** («Sí», «No» o sin contestar): H2.
3. Capital de un pago: `max(0, total − interés − póliza)` (F1).
4. `F1 = saldo guardado al terminar M + Σ capital`.
5. `interés_F1 = F1 × tasa ÷ 1200`, a céntimos. `est` es el mismo, a colones enteros (en dólares, a céntimos): el de la hoja «Ya pagué» (6v8.121 punto 10).
6. `pi = max(0, interés_F1 − Σ interés escrito)`; `pf = max(0, póliza del mes − Σ póliza escrita)` (8e.4).
7. Si `pi + pf < 1` (₡1 o US$1), nada.
8. Si lo pagado (`Σ (total − póliza)`) llega a `est`, con ₡0.005 de margen, «cubrió»: nada (punto 1). Con N2 y póliza que falta: hueco HA.
9. Si el saldo se escribió a mano en M después del último pago normal, nada (punto 3). El mismo día: hueco H3. Antes: caso H4.
10. Si no, se suma `pi + pf` en céntimos, sin redondear. `b0` sube lo mismo (punto 4). Queda la nota (deuda, mes, monto, día) y una fila.
11. **La fila** (punto 5 y 8 e): el día en que se sumó; `dh_row_k287` («Intereses de noviembre que el pago no cubrió»), o `dh_row_k287_ins` («Intereses y póliza de noviembre que el pago no cubrió») si se sumó póliza (`pf > 0`, H6); el monto a la unidad, «+₡10,606».
12. **8 d con H7.** Si se agrega o se deshace un pago de un mes cerrado M0: para M0 y cada mes cerrado después, en orden,
    - fin de M = saldo de hoy + capital de los pagos de los meses después de M (también los extras: ver «Lo que corregí») − las notas de M y de los meses después;
    - se rehace la cuenta de M; el saldo y `b0` cambian por la diferencia contra la nota; la nota se cambia o se quita.
    - Con un saldo escrito a mano en esa deuda, no se rehace: hueco H8.

## Casos fijos (20 de 20)

| Caso | De dónde | Saldo final |
|---|---|---|
| `borrador` | ₡353,524 al 36 %, ₡5,000 con ₡0 de interés, «Sí» | ₡359,129.72 |
| `borrador_con_no` | el mismo con «No, me falta pagar» (H2) | ₡359,129.72 |
| `n2_700000` | 6by.2: ₡700,000 al 36 %, ₡18,000 todo de interés | ₡703,000 |
| `llega` | 6v8.121 punto 5: ₡100,000 al 20 %, ₡30,000 | ₡70,000, sin suma |
| `borde_A`, `borde_B` | 6v8.121 punto 10 | A suma ₡10,605.60 (₡353,520.00); B no (₡342,908) |
| `poliza_no_llega`, `poliza_llega`, `poliza_falta` | 6v8.121 punto 10 y 8e.4 | ₡500,000.01; ₡490,000; ₡508,000 con póliza |
| `a_mano_despues` | punto 3 | ₡360,000, sin suma |
| `desde_diciembre` | 8 a | ₡348,524: noviembre no se cierra |
| `bienvenida` | 8 b | ₡348,524: no se cierra |
| `dos_meses`, `dos_cierres` | punto 2 | ₡359,129.72; ₡364,903.61 |
| `dolares`, `menos_de_1` | punto 1 (US$1) | US$2,030.00; US$40 |
| `deshacer` | 8 d | ₡353,524.00: la suma se quita |
| `h7_octubre` | H7: deshacer en diciembre un pago de octubre con noviembre cerrado | ₡359,129.72 |
| `extra_y_deshacer` | 8 d con un extra en diciembre | ₡259,129.72 |
| `hueco_n2_poliza` | hueco HA | ₡500,000 y un hueco |

**Mutantes de la referencia (14 de 14 tumban algo):** la hoja en céntimos (2 casos), el capital sin la póliza (2), sin H2 (1), `pf = 0` (2), sin el umbral de 1 (1), sin la guarda del saldo a mano (1), F1 sin el capital (9), sin `desde` (1), cerrar «Faltan de anotar» (1), sin H7 (1), sin rehacer al deshacer (2), comparar el interés escrito en vez de lo pagado (3), sin los extras en 8 d (1), `b0` sin subir (12).

**Casos al azar:** de 1 a 3 deudas (35 de 200 casos en dólares; 35 % préstamos con póliza), de septiembre a diciembre de 2026 y la apertura de enero. 1,392 pagos, 87 extras, 107 saldos a mano, 38 deshacer y 34 pagos con fecha vieja; 515 filas K287 y 62 rehechas por 8 d; 30 casos con un empate de H1. Lo que el generador evita: pagos de un mes por encima del mínimo (F5 A pide el plan), un saldo a mano el mismo día o antes de un pago del mes (H3, H4), un saldo a mano junto con deshacer o fecha vieja en la misma deuda (H8), y los casos con un hueco.

## La prueba de la app (`prueba_app.cjs`)

- Para cada caso abre la app (440 × 956, hora de Costa Rica) el día del alta, escribe el estado (las deudas, sin pagos, con el plan armado) y aplica los eventos en orden. En cada `abrir` pone el reloj en ese día y recarga: ahí corren los cierres.
- Compara, deuda por deuda, el saldo, `b0` y las notas de `S.k287.n` con la foto de la referencia, a menos de ₡0.005. Con un empate de H1 vale también la otra forma de redondear.
- En los casos fijos con una sola fila al final, abre la hoja de la deuda y busca el renglón votado y «+₡…» (o que ya no esté, si 8 d lo quitó). El navegador del contenedor escribe «CRC» y «USD»: la prueba los toma como «₡» y «$».
- **Lo que no puede probar:**
  - la respuesta «Sí» o «No»: la prueba escribe los pagos en `S.payments` y no sabe dónde guarda la app la respuesta. H2 se prueba con pagos de menos del mínimo (la fila queda sin pagar). Ver el mutante `k287h2`.
  - `bienvenida`: cómo marca la app la deuda de «Faltan de anotar» no se ve en el estado. No se corre.
  - Con `desde`, el alta y lo de antes se escriben con el reloj en el día 1 del mes `desde`, como datos de la versión de antes.
- Un caso con hueco no cuenta como verde ni como rojo: se dice qué hizo la app.
- Mutantes de la app (`MUTANTE=k287`, `k287h2` o `k287h7` pone `window.__…=false`): medidos con los fijos y los primeros 60 al azar. Sin mutante pasan todos menos los dos bordes (D1).
  - `k287` (sin cierre): **13 de 78** (6 de 18 fijos, 7 de 60 al azar). La prueba lo agarra.
  - `k287h7` (rehace solo el mes cambiado): **71 de 78** (15 de 18, 56 de 60): caen `h7_octubre` y 4 al azar. La prueba lo agarra.
  - `k287h2` (suma solo con la fila pagada): **13 de 78**, igual que `k287`, caso por caso. Quiere decir que en esta prueba la app nunca ve una fila «pagada»: la respuesta «Sí» no llega al estado que escribe la prueba. Con H2 encendido la respuesta no cambia la cuenta, así que lo que se compara es la regla votada; pero el camino de la app con «Sí» contestado de verdad **no está probado aquí**. Lo tiene que cubrir `v8/k287.py` o un recorrido por toques.

## Lo que corregí en la referencia al comparar con la app

- **8 d y los extras.** La primera versión de hoy rearmaba el fin de M con el capital de los pagos *normales* de los meses siguientes. En el caso `azar-30` la nota de noviembre rehecha salió distinta de la de la app (₡28,260.32 contra ₡33,869.01), y la diferencia en F1 era justo el extra de ₡149,565 de diciembre. El texto de 8 d dice «más el capital de los pagos de los meses siguientes (sin adelantos, que ya cuenta `balAdv`)»: dice «los pagos», no «los pagos normales» como el punto 1, y solo saca los adelantos. Un extra baja el saldo por todo su monto, así que sin él el fin de M sale bajo. La app tenía razón. Corregí la referencia y agregué el caso `extra_y_deshacer` y el mutante M14.

## Diferencias de la app contra el spec

- **D1. Los bordes del interés de la hoja (casos `borde_A` y `borde_B`).** La app compara lo pagado con el interés **en céntimos**; el spec dice que se compara con el de la hoja «Ya pagué», **a colones enteros**.
  - Texto: 6v8.129 punto 1, «Si lo pagado cubrió el interés del mes (llega al de la hoja «Ya pagué»), no se suma nada»; 6v8.121 punto 10, «El interés con el que se compara lo anotado es el que dice la hoja «Ya pagué»: `estInterest` … en colones, redondeado a colones enteros».
  - A: tarjeta de ₡353,520 al 36 % (interés ₡10,605.60; la hoja dice «unos ₡10,606»), «Ya pagué» de ₡10,605.60 con ₡0 de interés. No llega a ₡10,606: el spec suma ₡10,605.60 el 1 dic (₡353,520.00). **La app no suma nada** (₡342,914.40) ni muestra la fila.
  - B: tarjeta de ₡353,513 al 36 % (interés ₡10,605.39; la hoja dice «unos ₡10,605»), «Ya pagué» de ₡10,605 con ₡0 de interés. Llega: el spec no suma (₡342,908). **La app suma ₡10,605.39** (₡353,513.39), aunque la hoja no le dijo a la persona que la deuda subía.
  - Diferencia máxima: un pago a menos de ₡0.50 del interés. En los 200 al azar no pasa: conté 0 cuentas de cierre donde céntimos y colones enteros deciden distinto. Por eso los 200 dan verde.
  - No sé si es un error de la app o un cambio que el spec no escribió: la cuenta del cierre puede estar usando `interés_F1` donde el spec dice `est`. Lo decide quien construye o la directora; la referencia sigue el texto.

## Huecos: lo que el spec no decide (no los llené)

- **HA. N2 con póliza que falta y el interés cubierto.** Préstamo de ₡500,000 al 24 % (interés ₡10,000), póliza ₡3,000. «Ya pagué» de ₡10,000, todo escrito como interés y ₡0 de póliza. El punto 1 dice «Si lo pagado cubrió el interés del mes (llega al de la hoja «Ya pagué»), no se suma nada»: lo pagado sin póliza, ₡10,000, llega. Pero el mismo punto dice que vale «en los dos casos de `monthEnd`», también N2 (todo a interés), y 8e.4 suma la póliza que falta (`pf` = ₡3,000). Una lectura da ₡500,000; la otra, ₡503,000. **La app da ₡503,000.** Caso `hueco_n2_poliza`.
- **H3. El saldo a mano el mismo día del último pago.** El punto 3 dice «igual o posterior a su último pago del mes M» y compara días. Tarjeta de ₡353,524 al 36 %: la persona escribe ₡353,524 a mano el 13 nov en la mañana y anota «Ya pagué» de ₡5,000 (₡0 de interés) el 13 nov en la tarde. El saldo escrito no trae ese pago, pero por «igual» el 1 dic no se suma nada: ₡348,524 en vez de ₡359,129.72. ¿Gana el día o el orden?
- **H5. El monto de la fila en una mitad y en dólares.** 8 e da «+₡10,606» para ₡10,605.72. No dice qué pasa con ₡10,605.50, ni si en dólares lleva céntimos. Con US$2,000 al 30 % y US$20 sin interés, la app muestra «+US$50» (en el contenedor, «USD»). La referencia da la unidad, y la prueba no lo compara en una mitad exacta.
- **H6. Cuándo va «Intereses y póliza…».** La referencia usa `dh_row_k287_ins` solo si se sumó póliza (`pf > 0`). Préstamo de ₡500,000 al 24 %, póliza ₡3,000: «Ya pagué» de ₡5,000 con ₡0 de interés y ₡3,000 de póliza. Se suman ₡10,000 de interés y nada de póliza. ¿«Intereses de noviembre…» o «Intereses y póliza de noviembre…»?
- **H8. Rehacer con un saldo escrito a mano antes del día 1.** 8 d y el punto 4 dicen «si la persona escribió el saldo a mano después del día 1, no se toca». No dicen qué pasa si lo escribió antes. Tarjeta de ₡353,524 al 36 %; ₡5,000 en octubre (₡0 de interés); el 20 nov escribe ₡360,000 a mano; el 2 dic deshace el pago de octubre. ¿Se rehace octubre (−₡10,605.72) encima de un saldo que el banco ya dio? La referencia no lo llena: marca el hueco.
- **H4 (no lo pregunto: lo dejo fuera de los casos).** Un saldo escrito a mano antes de un pago del mes. F1 suma el capital de todos los pagos del mes, también los de antes del saldo escrito. No encontré un número que salga mal, pero tampoco lo probé contra la app.
- **H1 (lo arreglé en la referencia).** Un empate de medio céntimo o de medio colón: la referencia guarda las dos formas de redondear y la prueba acepta cualquiera.
- **Supuesto, no hueco de K287:** deshacer un pago devuelve su capital al saldo (es lo que la app ya hace; no está en 6v8.129).

## Fuera de la referencia

Adelantos (`balAdv`), las copias de los pagos de la bienvenida (6v8.108, K261) y K258, F5 A y el modo «cubierto», deudas quitadas, el archivo de respaldo con notas (8 c), si el plan deja de terminar (punto 6) y la parte de `monthEnd` durante el mes (punto 3).

## Cómo se corre

```
cd referencia/k287
python3 k287_ref.py          # 20 de 20 casos fijos y casos-k287.json (N=200, SEMILLA=287)
python3 mutantes_ref.py      # 14 de 14 mutantes
APP=ruta/a/app/index.html CHROME=/opt/pw-browsers/chromium node prueba_app.cjs      # fijos y 200 al azar
APP=… MUTANTE=k287h7 node prueba_app.cjs                                              # tiene que fallar
```
