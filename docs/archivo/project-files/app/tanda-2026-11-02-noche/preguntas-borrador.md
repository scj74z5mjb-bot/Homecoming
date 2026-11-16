# Tanda siguiente para Wil (borrador, 2 nov ~21:45Z)

Filas: A-R1 = K039, K036, K037 + K038 (juntas, son dos textos chicos de los pagos del mes). La tarjeta de la quincena ya está abierta en el hilo, así que con estas 3 son 4 preguntas (máx. 4).
Medido en la v7.92 (proto/v792 @ 02062f67) con los datos de ejemplo: salario ₡1,450,000, lo básico ₡800,000, deudas ₡520,000 (Tarjeta BAC ₡140,000 el 5, Préstamo Popular ₡165,000 el 15, Carro ₡215,000 el 20), día de pago 24. Script: /tmp/claude-0/k036/k036.py.

## 1 · A-R1 (K039) · Un «Ya pagué» de más a una deuda que no es la última
Fuente: /mnt/project-files/revision/p059/a-plata-2026-11-02.md R1, reproducido por App (cuenta-ronda-chica.md).
Ejemplo del informe: salario ₡1,000,000, lo básico ₡400,000, pago al mes ₡30,000. Tarjeta A pide ₡10,000 y Tarjeta B ₡20,000. Anotás ₡25,000 a la Tarjeta A.
- Hoy: «Tu mes» dice «Pagado −₡25,000» y «Por pagar −₡5,000», pero a la Tarjeta B le faltan ₡20,000. «Lo que te queda»: ₡570,000.
- Cuando pagás también la B: Hoy dice «₡60,000 en total» pagados y «Hasta tu día de pago ₡570,000». 1,000,000 − 400,000 − 60,000 = 540,000. La misma pantalla no cuadra.
- Causa: la regla 6t.1 usa p = mín(P, D): lo pagado de más se come lo que falta de otra deuda. 6y.1 dice «una fila pagada de más cuenta su parte».
Opciones:
- **A (recom.): lo pagado de más también sale de «Lo que te queda».** «Tu mes» dice «Pagado −₡25,000» y «Por pagar −₡20,000». «Lo que te queda» baja a ₡555,000. Con las dos pagadas (₡25,000 y ₡20,000), Hoy dice «₡45,000 en total» y ₡555,000. Con ₡40,000 y ₡20,000, «₡60,000 en total» y ₡540,000. Cambia una regla de la cuenta: necesita tu sí y Revisión xhigh antes de construir.
- B: lo de más no baja «Lo que te queda» (cuenta como plata que te cayó aparte), pero «Por pagar» dice lo que falta de verdad (₡20,000) y Hoy dice solo la parte del plan como total pagado. También es regla de cálculo.
- C: dejarlo.
Por qué A: la plata que pagaste de más salió de tu bolsillo; si vino de otro lado, para eso está «Me cayó plata extra».

## 2 · K036 · El 1 del mes, lo del mes pasado sin anotar desaparece
Medido: 31 oct, con los pagos de octubre sin anotar: Hoy «TU PRÓXIMO PAGO · ₡140,000 · Tarjeta BAC · Toca pagar el 5.» «Tu mes»: «Tus deudas · Por pagar −₡520,000». 1 nov: la misma tarjeta y la misma fila, ahora de noviembre. Lo de octubre no sale en ningún lado y no hay aviso. El saldo de cada deuda se queda como si no hubieras pagado.
Opciones:
- **A (recom.): una tarjeta en Hoy desde el día 1, solo si quedó algo del mes pasado sin anotar.** «¿Pagaste lo de octubre?» con la deuda y el monto, y dos botones: «Sí, lo pagué» (lo anota con fecha del último día del mes pasado) y «No lo pagué» (la tarjeta se va; la deuda queda con su saldo). Es tu idea del «¿Ya pagaste?» con dos botones, pero solo para lo que quedó atrás. Textos nuevos. Anotarlo con fecha del mes pasado puede mover «Lo que te queda» si cae después de tu día de pago: Revisión xhigh antes de construir.
- B: lo del mes pasado sin anotar sigue en «Pagos de este mes» como «Atrasado» hasta que lo anotés. Cambia qué cuenta en el mes (regla de cálculo).
- C: dejarlo.

## 3 · K037 + K038 · Dos textos de los pagos del mes
- K037: «Toca pagar el 5.» no dice el mes. El 21 oct, el 5 ya pasó y parece un día que viene.
- K038: la hoja «Pagos de este mes» no trae el total.
Opciones:
- **A (recom.): las dos.** «Toca pagar el 5 de noviembre.» y, al final de la hoja, «En total: ₡520,000.» (el mismo número de «Tus deudas» en «Tu mes»). Un texto cambia y uno nuevo, en ES y EN.
- B: solo el mes.
- C: ninguna.

## Lo que falta antes de mandarla
- Revisor (Fable high) de este borrador.
- Fotos de cómo está hoy (1, 2, 3) y una maqueta de la tarjeta de 2 A, a 440 px, día y noche.
