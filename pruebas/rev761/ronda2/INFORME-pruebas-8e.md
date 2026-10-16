# Pruebas aparte para el spec 8e (ronda 2 de la revisión de la matemática, v7.61)

- **Base:** worktree en `e9506e3`. La sección 8e del spec es la del worktree, copiada otra vez del repositorio el 15 oct (tarde):
  - 8e.1 trae la regla B («el mes 1 termina donde quedás si pagás lo que falta»), con la corrección de N2 y F3;
  - 8e.3 trae la regla más angosta del 15 oct;
  - 8e.4 es nuevo: «Ya pagué» no repite la póliza.
- **Independencia:** los valores esperados salen del spec y del modelo, no del código de la app. De la app solo uso lo mismo que las pruebas del revisor:
  - la clave de localStorage;
  - `#planCard`;
  - `#wAmt` y `#wRes` (¿Y si…?);
  - `shExtra()` y `#xDebt` («Me cayó plata extra»);
  - el paso 5 (`.wz-starts .wz-v`);
  - `monthPayments()`, para leer «Cuánto va a cada deuda».
- **Nada se subió a git.**
- **Versiones de la app probadas** (ninguna se editó):
  - **antes:** `app/index.html` del worktree (`e9506e3`);
  - **A:** `scratchpad/dbg/indexA.html`;
  - **B sin corregir:** el commit `831e945` de `w761` (`scratchpad/index831.html`);
  - **B corregida:** `scratchpad/w761/app/index.html` (copia de trabajo sin commit).

## Última ronda: B corregida (N2 y F3) y 8e.4

| | antes (`e9506e3`) | A | B sin corregir (`831e945`) | B corregida |
|---|---|---|---|---|
| `ronda2test.py` (19 casos) | **12** fallan | 4 fallan (de 17, antes de agregar los 2 casos nuevos) | **2** fallan: n2-f3 y poliza-2 | **0**, sale con código 0 |
| `mathcheck.py`, diferencias de fecha quieta (de 297) | **5** | 2 (con el modelo anterior) | **0** | **0** |

- **n2-f3**, el ejemplo de la revisión del código:
  - Tarjeta A de ₡2,500,000 al 45 % con mínimo ₡75,000: el mínimo no cubre el interés (₡93,750), es N2.
  - Una compra a cuotas de ₡10,000 (cuota ₡1,000) y Tarjeta B de ₡2,500,000 al 30 % (mínimo ₡75,000, que el ejemplo de la revisión no daba).
  - ₡326,000 al mes, bola de nieve.
  - Anotar solo la cuota de ₡1,000 no puede mover «Terminás». El modelo da 23 meses (ago. 2028) con el pago y sin él.
  - **`831e945` falla:** «anotar el pago mueve "Terminás" de 2028-08 a 2028-07 (unos 23 -> 22 meses)».
  - **`e9506e3` y la corregida pasan.** No se revisa F4 después de pagar las filas, porque el spec deja N2 como excepción.
- **poliza-2**, la hoja de «Ya pagué» de verdad:
  - Préstamo de ₡1,200,000 al 24 % con póliza ₡3,000 y cuota ₡45,000.
  - El 5 oct se abre `shPay` con la mitad de la fila (₡22,500) y se confirma sin tocar nada. El 20 oct, igual, con lo que pide la fila.
  - Se leen `#pIns` y `#pInt` como vienen.
  - Lo que se espera:
    - póliza ₡3,000 en la primera mitad y ₡0 en la segunda (8e.4);
    - en el mes, ₡24,000 de interés y ₡3,000 de póliza;
    - el saldo queda en ₡1,182,000 (1,200,000 + 24,000 − 42,000);
    - la fecha no se mueve (F3) y es la misma el 3 nov (F4): abr. 2030, la del modelo.
  - **La corregida pasa.** La hoja trajo 3,000 y después 0, con interés de 19,500 y 4,500.
  - **`831e945` y `e9506e3` fallan con tres mensajes:**
    - «la segunda mitad trae póliza 3,000 y debería traer 0»;
    - «la hoja anotó ₡6000 de póliza»;
    - «el saldo queda en ₡1,185,000».
- **`mathcheck.py` no ve ninguno de los dos problemas** (`831e945` da 0). Sus escenarios no tienen una deuda N2 con fila sin pagar junto a un pago anotado, ni pagos en dos partes. Las pruebas nuevas de `ronda2test.py` sí los ven.

## Archivos

| Archivo | Qué es |
|---|---|
| `pruebas/rev761/ronda2/ronda2test.py` | Prueba con Playwright. Usa `assert` y sale con código 1 si algo falla. Reloj fijo: 14 oct y 3 nov de 2026, hora de Costa Rica. Imprime un JSON por caso. `APP=` elige la copia de la app; `SOLO=h1-q1,h3-34` corre solo algunos casos. |
| `pruebas/fechaquieta_ref.py` | El modelo aparte, ahora con la regla **B** de 8e.1 por defecto. La regla A y la de antes siguen disponibles, solo para comparar. |
| `pruebas/mathcheck.py` | Sin cambios. Ya le pasaba al modelo cada pago con su interés anotado. |

## El modelo: `fechaquieta_ref.py` con la regla B

### Qué cambió

- **`terminas(..., h1='B')`, la regla por defecto.** Si este mes hay algún pago (normal, de plata extra o a una deuda quitada), el mes 1 lo calcula `mes1_regla_b`, deuda por deuda, como dice el spec:
  - **fila pagada o pagada de más:** queda el saldo de hoy;
  - **fila con algo que falta:** el saldo de hoy menos el capital de lo que falta. El capital es lo que falta, menos la póliza que falta (8e.4), menos el interés que falta anotar. Con la corrección no tiene piso: con N2 el saldo sube;
  - **sin fila** (el plan no le da nada este mes y no tiene pagos normales): el saldo de hoy más el interés que falta anotar;
  - **fila que dice «con esto queda en cero»:** ₡0.
- **El interés del mes 1** es el ya anotado más el que falta.
- **Del mes 2 en adelante** se simula igual que siempre, con el pago al mes entero.
- **N = 1 + los meses que siguen.**
- **Para F6:** el mes 1 sale del plan desde la base de antes, y los meses que siguen salen del plan de B.
- **Otras reglas, solo para comparar:**
  - `h1='A'` es la primera propuesta (el máximo de los intereses);
  - `h1=False` es la regla de antes (`e9506e3`).

### Las pruebas del modelo

- **Las de siempre siguen y pasan:** C7, casos a mano, invariantes, F3/F4/F5, F5 A y 8d.1. Imprime «TODO PASÓ».
- **Dos cambios con motivo, los dos marcados en el código:**
  - **La prueba del piso de F5 A** ahora se corre con `h1=False`. Con la regla B, la fecha ya no sale de esa base cuando hay pagos. El piso sigue decidiendo el mes 1 de F6.
  - **«Exacto o a medias = sin pagos»:** con la corrección de N2 ya no salta ningún caso. La versión de B sin corregir fallaba aquí en 4 casos de N2.
- **`pruebas_8e1` revisa cuatro cosas:**
  - **El ejemplo del spec:** el mes 1 cierra en ₡228,925 y la fecha es set. 2027, que es la del 1.º de noviembre.
  - **El mes 1 deuda por deuda:** una fila entera, una fila con póliza y una fila a medias.
  - **N2 y F3:** el ejemplo de la revisión del código da 23 meses con el pago y sin él. Si se corta el interés, como hacía B sin corregir, daría 22. Así se ve que la prueba puede fallar.
  - **8e.4:** con dos mitades, la segunda trae ₡0 de póliza y el saldo queda en ₡1,182,000. `_anotar`, la hoja del modelo, usa ahora la póliza que falta (`poliza_que_falta`).
  - **Sin pagos este mes, nada cambia.**
  - **1,500 estados al azar** (647 con una deuda quitada). F4 falla así:

    | Regla | Fallas de F4 |
    |---|---|
    | De antes | 18 |
    | A | 4 (2 con una deuda quitada) |
    | B | **0**, más 1 caso N2 que el spec deja fuera |

  - Ojo: en el modelo, que B pase F4 es casi una tautología, porque el pago de noviembre se anota igual que el mes 1 de B. La prueba que vale es contra la app.

## `mathcheck.py` contra las tres versiones de la app (ronda anterior, con B sin corregir)

| Versión | Diferencias de fecha quieta (de 297) | Lo demás | Código de salida |
|---|---|---|---|
| antes (`e9506e3`) | **5** | 0 | 1 |
| A (`indexA.html`) | **2** | 0 | 1 |
| B (`w761`) | **0** | 0 | 0 |

- `mathcheck` imprime solo 4 ejemplos por corrida.
- **Antes:** de los 4 ejemplos impresos (de 5 diferencias):
  - en 3 hay plata extra, y la app da un mes antes que el modelo con B;
  - en 1, un pago trae anotado más interés que su total, y la app da un mes después.
- **A:** las 2 diferencias tienen un pago con más interés anotado que su total (₡20,478 con ₡25,175, y ₡4,218 con ₡5,417). Es de la familia de N2 (ambigüedad 3).

## `ronda2test.py`: los casos y qué esperan

**H1 (8e.1 B).** Para cada caso:

1. Lee la fecha de «Terminás todo» de Tu plan el 14 oct.
2. Paga con «Ya pagué» lo que pide «Cuánto va a cada deuda», anotado como lo anotaría la hoja.
3. Lee la fecha otra vez (F3) y la lee el 3 nov (F4).

Las tres lecturas tienen que ser iguales entre sí e iguales al modelo con B. Cada fila sin pagar de «Cuánto va» tiene que pedir lo que falta de su parte (F5 A con 8d.1), con ±₡1. El JSON anota además, para comparar, la fecha de la regla A, la de antes y la del modelo del revisor.

| Caso | Datos | Modelo B | Regla A | Antes |
|---|---|---|---|---|
| h1-12 | Caso 12 del revisor: una tarjeta, pago normal y ₡70,000 de plata extra | set. 2027 | set. 2027 | ago. 2027 |
| h1-a | Dos deudas y ₡120,000 de plata extra | may. 2028 | may. 2028 | abr. 2028 |
| h1-b | Una tarjeta pagada de más con «Ya pagué» | set. 2027 | set. 2027 | ago. 2027 |
| h1-c | Préstamo con póliza y ₡360,000 de plata extra | dic. 2028 | dic. 2028 | nov. 2028 |
| h1-d | Avalancha, una deuda pagada de más | ago. 2027 | ago. 2027 | jul. 2027 |
| **h1-q1** (nuevo) | Bola de nieve, ₡153,000. Una deuda quitada con ₡5,000 este mes, Moto Verde pagada de más (₡32,000; su parte es ₡27,000) y dos deudas a medias | **dic. 2027** | nov. 2027 | nov. 2027 |
| **h1-q2** (nuevo) | Bola de nieve, ₡101,000. Una deuda quitada con ₡25,000 este mes, Moto Verde pagada de más (₡30,000; su parte es ₡10,000) y ₡100,000 de plata extra a Visa Roja | **nov. 2027** | oct. 2027 | oct. 2027 |
| **h1-q72** (nuevo) | Caso 72 de `quitadas_azar.py` (semilla 2) | dic. 2026 | dic. 2026 | dic. 2026 |
| **h1-q80** (nuevo) | Caso 80 de `quitadas_azar.py` (semilla 2) | mar. 2027 | mar. 2027 | mar. 2027 |
| c1, c2 (controles) | Sin pagos este mes; solo plata extra | jul. 2028; ago. 2027 | igual | igual |

Sobre los casos nuevos:

- **h1-q1 y h1-q2** los encontré buscando con el modelo en 10,000 estados al azar. Pedí que tuvieran una deuda quitada y una deuda pagada de más, y ninguna deuda con N2.
  - Son los únicos 2 de esos 10,000 donde la regla A (del modelo) rompe F4 y B no.
  - En los dos, la regla A da un mes antes.
- **h1-q72 y h1-q80:** en mi modelo las tres reglas dan la misma fecha. Ahí la app A daba un mes más tarde, que es lo que dice el spec, pero mi modelo de la regla A no lo reproduce. O mi lectura de A es otra, o la app A cobraba el interés anotado sobre una base que ya casi no existía. Estos dos casos prueban la app, no la diferencia entre las reglas.

**H2, H3 y sus controles:** igual que antes. Con la regla B el modelo da los mismos números:

- caso 34 con la quitada: Moto Verde, el mes no cambia, ₡1,810 de ahorro;
- caso 34 sin la quitada: Banco Azul, 1 mes antes, ₡1,692 de ahorro;
- caso 34 sin pagos este mes: ₡1,727, igual que `e9506e3`;
- F6 del caso 34 con la quitada: Moto Verde.

## Resultados de `ronda2test.py` (17 casos, ronda anterior; los 19 de ahora están arriba)

| Versión | Fallan | Cuáles |
|---|---|---|
| antes (`e9506e3`) | **11** | h1-12, h1-a, h1-b, h1-c, h1-d, h1-q1, h1-q2, h2-34, h2-34s, h2-594 y h3-34. Pasan q72, q80 y los 4 controles: en `e9506e3` esos dos casos ya salían bien, como dice la revisión. |
| A | **4** | h1-q1 y h1-q2 (la fecha sale un mes antes, igual que la regla A del modelo, y se corre el 3 nov), y h1-q72 y h1-q80 (sale ene. 2027 y abr. 2027, un mes más tarde, y el 3 nov vuelve atrás). H2 y H3 pasan. |
| B | **0** | Todos pasan; sale con código 0. |

## Dónde 8e.1 B no es claro

Cada supuesto quedó escrito en el código.

1. **(Resuelto por la corrección del spec.)** «Nunca más que lo que falta» ya no está: con N2 el saldo sube.
   - Queda una duda chica: si lo que falta es menor que la póliza que falta, ¿sube también la póliza que no se cubre? Seguí la letra del spec (capital = lo que falta − póliza − interés, sin piso), así que sí sube. En el plan de siempre la póliza no entra al saldo.
   - Solo pasa si un pago anterior del mes no anotó la póliza.
2. **(Ahora lo dice el spec.)** Una fila que dice «con esto queda en cero» termina en ₡0. Era mi supuesto.
3. **N2 en F4.** El spec ya lo deja como excepción.
   - Si pagás la fila de una deuda N2, la hoja no suma al saldo el interés que no cubre, y el 1.º del mes siguiente la fecha puede adelantarse.
   - Mi prueba de N2 solo mira F3, que es lo que pide la corrección.
4. **«Sin fila».** Lo leí como «el plan no le da nada este mes y no tiene pagos normales».
   - Una deuda que la pagaste de más, pero el plan no le daba nada, queda en el saldo de hoy.
5. **8e.4 y el interés de la hoja.** El spec solo habla de la póliza.
   - La hoja real redondea el interés al colón. Con la mitad de la cuota anotó ₡19,500 (lo que alcanzaba después de la póliza) y después ₡4,500.
   - Mi modelo anota en céntimos. En el caso probado da lo mismo porque el interés es redondo (₡24,000).
6. **Deudas quitadas.**
   - Leí «Cuánto va» como las partes de 8d.1 (el pago del mes menos lo de las quitadas, con piso).
   - Del mes 2 en adelante, el pago entero.
   - Un pago a una deuda quitada, por sí solo, ya activa B.
7. **Deudas en ₡0.** Una deuda con saldo de hoy en 0 a la que todavía «le falta» algo (porque se pagó con plata extra) termina el mes en ₡0.
8. **F6.**
   - «Los meses que siguen» lo leí así: el mes 1 sale del plan desde la base de antes y los meses 2 en adelante salen del plan de B.
9. **Plan sin salida.**
   - Si el plan desde la base no se puede simular (pago bajo los mínimos, o un plan que nunca termina), no apliqué B.
10. **H2 sigue sin garantizar un ahorro positivo.**
   - Con B, en el caso 34 con la quitada, si los ₡15,000 van a Banco Azul el ahorro sale **₡-5,155**.
   - Solo sale positivo porque 8e.3 manda la plata a Moto Verde.
   - El spec no dice qué mostrar si la diferencia es negativa.
11. **H3 con dos deudas en F6** (pasa cuando una deuda termina y sobra): no está definido qué deben nombrar las otras pantallas. Solo comparo el primer nombre.

## No comprobado

- iPhone y Safari.
- Que la regla B sea la que Wilmer elija. La tarjeta A o B sigue abierta.
