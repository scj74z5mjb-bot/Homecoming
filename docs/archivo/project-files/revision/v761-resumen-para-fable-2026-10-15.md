# Resumen para Fable · revisión de la matemática de la v7.61

Te pido una segunda opinión como asesor. No hace falta código: todo lo que necesitás está acá.

## Qué es Homecoming

- Es una app de finanzas personales para Costa Rica. Su público no tiene educación financiera.
- La persona anota sus deudas: tarjetas, préstamos y compras a cuotas. Para cada una pone saldo, tasa anual, mínimo o cuota, y póliza si es un préstamo.
- Elige cuánto paga al mes en total y un método:
  - **bola de nieve:** lo de más va primero a la deuda más chica;
  - **avalancha:** lo de más va primero a la de tasa más alta.
- La app arma el plan y muestra en cuántos meses termina, a cuál deuda va «lo de más» y cuánto pagar a cada una este mes.
- Todo es en colones y se muestra sin céntimos.
- La regla del dueño: **los números tienen que ser correctos siempre**. La simpleza es el producto, así que no se agrega texto nuevo.

## Reglas del motor (ya revisadas: están bien)

- **Interés del mes:** saldo × tasa ÷ 1200, redondeado al céntimo.
- **Orden de pago:**
  1. Las pólizas.
  2. Cada mínimo.
  3. Lo que sobra (lo de más) va a una sola deuda según el método. Si esa deuda queda en cero, el resto pasa a la siguiente ese mismo mes.
- Las compras a cuotas nunca reciben lo de más.
- **«Fecha quieta» (F1–F6):** la fecha de fin no se mueve si la persona paga lo planeado. Por eso el plan del mes arranca desde una base: el saldo de hoy más lo que ya se pagó de capital este mes.
  - Si este mes pagó más que la parte que le tocaba a esa deuda, lo de más sí adelanta la fecha (F5 A).

## Lo que encontré y lo que el dueño ya aprobó

**1. Deuda quitada con un pago este mes.**

- El caso:
  - Tarjeta ₡200,000 al 36 % (mínimo ₡20,000) y Préstamo ₡900,000 al 24 % (cuota ₡40,000). Paga ₡100,000 al mes, con bola de nieve.
  - Este mes ya pagó ₡40,000 a un préstamo chico, lo terminó y lo quitó de la lista.
- Lo que muestra la app:
  - «Cuánto va a cada deuda» resta esos ₡40,000 y dice Tarjeta ₡20,000 y Préstamo ₡40,000.
  - La fecha cuenta los ₡100,000 enteros para las dos deudas que quedan y dice octubre de 2027.
  - La persona paga lo que le dicen. El mes siguiente, la fecha dice noviembre de 2027.
  - Si deja la deuda en ₡0 en vez de quitarla, dice noviembre de 2027 desde el principio y no se mueve.
- **Regla aprobada (A):** lo pagado este mes a una deuda quitada sale del pago del mes, solo este mes. Vale para la fecha y para la parte de cada deuda, igual que en «Cuánto va».

**2. Dos pantallas, dos deudas.**

- El caso: bola de nieve con ₡50,000 al mes. Una tarjeta ya quedó pagada hoy. Quedan Tarjeta Media ₡300,000 y Préstamo Chico ₡20,000. El plan de este mes ya termina el Préstamo Chico.
- Lo que muestra la app hoy:
  - «¿Y si… pongo un pago extra?» dice que esa plata va a Tarjeta Media. Se salta la que el plan ya termina este mes.
  - «Me cayó plata extra» sugiere Préstamo Chico, que es la meta del mes.
- **Aprobado:** que «Me cayó plata extra» sugiera la misma deuda que ¿Y si…?.

**3. Lo de más en ₡0.** Pasa cuando el pago es igual a la suma de mínimos.

- La app nombra la deuda que encabeza el orden de este mes: la más chica, o la de tasa más alta.
- **Aprobado:** escribirlo así en el spec.

**4. Pago anotado antes de armar el plan.** Ese primer mes, la fecha se calcula como en la versión anterior. **Aprobado.**

**5. Todas las deudas quedaron en cero este mes.** ¿Y si…? dice «Esa plata va a —».

- Propuesta, sin texto nuevo: si ninguna deuda tiene saldo, ¿Y si…? no ofrece «pongo un pago extra». Tu plan tampoco dice «eso de más va a una sola deuda».

**6. Medio céntimo.** En un préstamo de ₡53.5 millones a 20 años hubo un mes con interés exacto de ₡71,242.385. La app redondeó a .38 por cómo guarda los decimales.

- Propuesta: «medio céntimo sube».

## Lo que te pregunto

1. ¿La regla A da números correctos en todos los casos? Pensá en estos:
   - un pago a la deuda quitada mayor que lo de más del mes;
   - un pago a la deuda quitada que era solo su mínimo;
   - una deuda quitada que todavía tenía saldo (la persona la sacó sin terminarla);
   - el mes siguiente.
2. En el punto 2, ¿hay algún caso en que sugerir la deuda de ¿Y si…? sea peor para la persona que sugerir la meta del mes? Por ejemplo, si después no paga lo planeado del mes.
3. En los puntos 3 y 5, ¿ves algo que confunda a alguien sin educación financiera, sin agregar frases?
4. En el punto 6, ¿«medio céntimo sube» es lo más razonable para coincidir con un banco en Costa Rica? Si no sabés cómo redondean los bancos de aquí, decilo.
5. ¿Qué otra cosa revisarías para que los números sean correctos siempre, que esta revisión no cubrió?
   - Lo que sí cubrió: el motor contra un modelo aparte en 160 estados al azar (cuotas, pólizas, céntimos, pagos a medias y de más) y 9 casos reales de bancos.
   - Lo que no cubrió: iPhone real y los modos especiales del primer mes.

Respondé corto, en español, con tu recomendación en cada punto y qué tan seguro estás.
