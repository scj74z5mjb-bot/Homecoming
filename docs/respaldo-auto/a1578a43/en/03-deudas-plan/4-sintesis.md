# 03 · Deudas y plan (app en inglés) — síntesis y verificación

Versión: v7.49 (commit 3e01769). Relojes: 2026-10-02 10:00 (T1, T2, T4) y 2026-09-30 10:00 (C1), hora de Costa Rica.
Mi script: `sint/s1.py`, salida `sint/s1.json`, capturas `sint/shots/t1-after-tabs.png` y `sint/shots/c1-final.png`. Sin errores de consola.

## Lo que reproduje yo
- **T1** (media): datos de ejemplo → «I paid» en la primera fila → Confirm. Antes: 1 botón «Extra money came in» y la tarjeta «Next up». Después del pago y de pasar por las 4 pestañas: 0 botones, sin «Next up», con 2 «I paid» todavía pendientes y el consejo visible. En toda la app hay 0 botones «Extra money came in». Al recargar vuelven. En el código, `justPaid` solo se pone en `false` al cargar la página. El spec (línea 81) pide que la tarjeta salga y que el consejo quede «solo en esa sesión», así que la app cumple la letra del spec; el problema es que el spec no pensó que el único acceso a «Extra money came in» está en esa tarjeta. **CONFIRMADO, media, lo decide Wilmer.**
- **C1** (media): con las tres deudas pagadas por «Extra money came in», Debts → «Review my plan step by step». Paso 1 abre un formulario vacío «Debt 4»; paso 2 dice «How much more can you pay each month, on top of that ₡0?»; paso 5 «This is how you start» con un solo botón «‹ Back». La barra de pestañas está en `display:none`. Al recargar sigue en el paso 5 con solo «‹ Back». Hay salida (volver atrás hasta el paso 0 y «Not now», que sí existe allí), pero cuesta cuatro toques y no se ve. El texto «Your debts are already at zero» está en el spec (línea 185); lo malo es el camino para llegar y la falta de un botón para salir. **CONFIRMADO, media.**
- **T2** (el adversario lo llamó exagerado): Préstamo Popular y Carro son `loan`. En Debts dicen «minimum · due on the 15th» y «min. ₡165,000 · 18% · day 15», mientras el paso 5 dice «installment». El hecho es real. El adversario tiene razón en que «¿mínimos o cuotas?» es una decisión abierta del spec (6e7 D, línea 291) y que 6e9 A (línea 469) pide «cuota» solo en el paso 5. Queda **CONFIRMADO, baja**, como evidencia para esa decisión pendiente, no como falla nueva.
- **T4** (el adversario lo llamó exagerado): vi «New achievement: Your plan built» y «Tarjeta BAC owes ₡480,000. Log ₡480,000 here and the other ₡220,000 on another debt.» Le doy la razón al adversario: «on top of that ₡X» es gramatical, aunque torpe, y lo de la póliza son dos cosas distintas (la póliza al mes y la parte del pago que fue póliza y cargos). Quedan «owes» y «Your plan built»; este último ya está en 08-textos-ingles-T8 y en 05-progreso. **CONFIRMADO, baja, recortado.**

## Lo que no corrí yo (tester y adversario coinciden, con valores medidos)
- **T3**: «All my debts reaches zero in about 20 months.» Es el mismo que 08-textos-ingles-T5. No es R6-02 (ese es el idioma del nombre, no la concordancia).
- **T5**: con $, los ejemplos de Snowball y Avalanche siguen en «₡1,000» y «per colón». Los textos están aprobados en el spec 6e7 C, pero el spec no pensó en $.
- **T6**: sin salario (solo se llega con un archivo o con otro teléfono), «less than an hour of work» y «— hours». Además, Debts y el paso 4 se contradicen.
- **C2, C3**: con todo pagado, Debts sigue con plan, orden de ataque y «Change my payment», y «What if…?» dice «That money goes to —». Son de la misma familia que C1: la app no tiene un estado de «ya no debés nada».
- **C4**: «Mortgage reaches zero in about 279 months.» Es una sugerencia de lectura (años o fecha), no un error. Queda PLAUSIBLE.

## Duplicados
- T3 = 08-textos-ingles-T5.
- T4 «Your plan built» = 08-textos-ingles-T8 = 05-progreso.
- C1, C2 y C3 comparten causa (no hay estado de «todo pagado»); conviene arreglarlos juntos, pero los dejo separados porque cada uno es una pantalla distinta.
- Ninguno está en R1–R10.

## Tabla final
| id | título | gravedad | estado | ¿lo corrí? | Wilmer |
|---|---|---|---|---|---|
| T1 | Después de «I paid», «Next up» y «Extra money came in» desaparecen hasta recargar | media | CONFIRMADO | sí | sí |
| C1 | Con todo en cero, «Review my plan» lleva a un paso 5 sin salida visible (también al recargar) | media | CONFIRMADO | sí | sí |
| T2 | A los préstamos se les dice «minimum» fuera del paso 5 | baja | CONFIRMADO (decisión abierta del spec) | sí | sí |
| T4 | «Tarjeta BAC owes…» y «Your plan built» (lo demás, descartado) | baja | CONFIRMADO | sí | sí |
| C2 | Debts con todo pagado sigue con plan, orden de ataque y «If you lower it, you finish later» | baja | CONFIRMADO | no | sí |
| C3 | «What if…?» con todo pagado: «That money goes to —» | baja | CONFIRMADO | no | sí |
| T3 | «All my debts reaches zero…» (= 08-T5) | baja | CONFIRMADO | no | sí |
| T5 | Con $, los ejemplos siguen en ₡ y «per colón» | baja | CONFIRMADO | no | sí |
| T6 | Sin salario: «less than an hour of work» / «— hours» | baja | CONFIRMADO | no | sí |
| C4 | Planes largos solo en meses («279 months») | baja | PLAUSIBLE | no | sí |

## Cómo llegué aquí
- Supuse que la versión del repo es la que prueba Wilmer (v7.49) y que los números de línea de los informes corren unas pocas líneas (lo vi en `wz5_min`, que está en la 1327, no en la 1323).
- Le di más peso al spec que a la opinión de cada agente: T1 y T2 cumplen la letra del spec, así que el arreglo es una decisión de Wilmer, no un error de código.
- A C1 le dejé media aunque existe una salida (atrás hasta el paso 0 y «Not now»). No medí esa salida hasta el final; la vi en el paso 0. Si Wilmer la considera suficiente, bajaría a baja.
- T6 lo marco para Wilmer aunque el tester dijo que no: el arreglo cambia un texto visible (regla 1).
- Sesgo posible: tiendo a confiar en valores medidos por otros agentes; por eso separé en la tabla lo que corrí yo.
