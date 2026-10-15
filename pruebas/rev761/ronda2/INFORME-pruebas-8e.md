# Pruebas aparte para el spec 8e (ronda 2 de la revisión de la matemática, v7.61)

- **Base:** worktree en `e9506e3`. La sección 8e del spec es la del worktree:
  - 8e.1 ya trae la regla B («el mes 1 termina donde quedás si pagás lo que falta»);
  - 8e.3 trae la regla más angosta del 15 oct.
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
  - **B:** `scratchpad/w761/app/index.html`.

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
  - **fila con algo que falta:** el saldo de hoy menos el capital de lo que falta, como lo anota la hoja;
  - **sin fila:** queda el saldo de hoy.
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
  - **«Exacto o a medias = sin pagos»** salta 4 casos de N2 (un préstamo cuyo mínimo no cubre el interés más la póliza). Ver la ambigüedad 3.
- **`pruebas_8e1` revisa cuatro cosas:**
  - **El ejemplo del spec:** el mes 1 cierra en ₡228,925 y la fecha es set. 2027, que es la del 1.º de noviembre.
  - **El mes 1 deuda por deuda:** una fila entera, una fila con póliza y una fila a medias.
  - **Sin pagos este mes, nada cambia.**
  - **1,500 estados al azar** (647 con una deuda quitada). F4 falla así:

    | Regla | Fallas de F4 |
    |---|---|
    | De antes | 18 |
    | A | 4 (2 con una deuda quitada) |
    | B | **0** |

  - Ojo: en el modelo, que B pase F4 es casi una tautología, porque el pago de noviembre se anota igual que el mes 1 de B. La prueba que vale es contra la app.

## `mathcheck.py` contra las tres versiones de la app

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

## Resultados de `ronda2test.py` (17 casos)

| Versión | Fallan | Cuáles |
|---|---|---|
| antes (`e9506e3`) | **11** | h1-12, h1-a, h1-b, h1-c, h1-d, h1-q1, h1-q2, h2-34, h2-34s, h2-594 y h3-34. Pasan q72, q80 y los 4 controles: en `e9506e3` esos dos casos ya salían bien, como dice la revisión. |
| A | **4** | h1-q1 y h1-q2 (la fecha sale un mes antes, igual que la regla A del modelo, y se corre el 3 nov), y h1-q72 y h1-q80 (sale ene. 2027 y abr. 2027, un mes más tarde, y el 3 nov vuelve atrás). H2 y H3 pasan. |
| B | **0** | Todos pasan; sale con código 0. |

## Dónde 8e.1 B no es claro

Cada supuesto quedó escrito en el código.

1. **«Nunca más que lo que falta»: ¿lo que falta con o sin la póliza?**
   - Lo leí como «el interés que se anota no pasa de lo que falta menos la póliza». Así el capital nunca es negativo, como en la hoja de «Ya pagué».
2. **Céntimos.**
   - Las filas de «Cuánto va» van en colones enteros y los saldos en céntimos.
   - Si el plan del mes deja una deuda en cero, pagar la fila redondeada puede dejar ₡0.33, y eso agregaría un mes entero.
   - Supuse que pagar la fila de una deuda que «queda en cero» la deja en ₡0. El spec no lo dice.
   - No sé si la app B hace lo mismo: `mathcheck` dio 0 diferencias, pero no comprobé que ese caso aparezca entre sus 297 escenarios.
3. **N2 (un pago menor que el interés más la póliza).**
   - El spec dice «Queda N2», pero con B la diferencia cambia de forma. El mes 1 de B termina donde deja la hoja, que no suma al saldo el interés que el pago no cubre. El plan de siempre sí lo suma.
   - Con una deuda así y cualquier pago este mes, la fecha de B puede salir un mes antes que la de «sin pagos».
   - Seguí la letra del spec («como lo anotaría la hoja»). Falta decidir si eso es lo que se quiere.
4. **Deudas quitadas.**
   - Leí «Cuánto va» como las partes de 8d.1 (el pago del mes menos lo de las quitadas, con piso).
   - Del mes 2 en adelante, el pago entero.
   - Un pago a una deuda quitada, por sí solo, ya activa B.
5. **«Sin fila» y deudas en ₡0.**
   - Una deuda con saldo de hoy en 0 a la que todavía «le falta» algo (porque se pagó con plata extra) termina el mes en ₡0.
   - El spec no dice cuándo una deuda con saldo no tiene fila.
6. **F6.**
   - «Los meses que siguen» lo leí así: el mes 1 sale del plan desde la base de antes y los meses 2 en adelante salen del plan de B.
7. **Plan sin salida.**
   - Si el plan desde la base no se puede simular (pago bajo los mínimos, o un plan que nunca termina), no apliqué B.
8. **H2 sigue sin garantizar un ahorro positivo.**
   - Con B, en el caso 34 con la quitada, si los ₡15,000 van a Banco Azul el ahorro sale **₡-5,155**.
   - Solo sale positivo porque 8e.3 manda la plata a Moto Verde.
   - El spec no dice qué mostrar si la diferencia es negativa.
9. **H3 con dos deudas en F6** (pasa cuando una deuda termina y sobra): no está definido qué deben nombrar las otras pantallas. Solo comparo el primer nombre.

## No comprobado

- iPhone y Safari.
- Que la regla B sea la que Wilmer elija. La tarjeta A o B sigue abierta.
