# v7.82.1 · probá esto (5 minutos)

Lo que cambia: dos reglas de la cuenta que aprobaste el 30 oct (K003 A y K002 A). No hay pantallas nuevas ni textos nuevos.

**Antes de empezar:** cerrá la app del todo y abrila otra vez para que baje la versión nueva.

## 1. «Tus deudas» resta lo que pide el mes (K003)
1. Andá a Tu plata › «Tu mes». El monto de «Tus deudas» es la suma de «Pagos de este mes» (tocá la fila para verla).
2. Donde más se nota es en el último mes de una deuda y cuando solo tenés compras a cuotas: antes restaba el pago al mes entero y ahora resta lo que de verdad pide la lista. «Lo que te queda», Hoy y «Por día» suben lo mismo.
3. Cuando pagás todas las filas del mes, sale «Pagadas este mes ✓».
4. Sin ninguna deuda con saldo, la fila dice lo que pagaste con «Pagadas este mes ✓» (antes «Tus pagos de este mes» sin ✓ si no llegabas al pago al mes).

## 2. Una deuda con menos de ₡1 queda en ₡0 (K002)
1. Anotá un «Ya pagué» que deje la deuda con céntimos (por ejemplo, debe ₡10,000.40 y pagás ₡10,300 con ₡300 de interés).
2. La deuda queda en ₡0: sale tachada en «Tu lista», salen los stickers de deuda pagada y «Terminás» no se corre un mes.
3. «Deshacer» la devuelve exacta, con los céntimos.

Lo que ya sé:
- No comprobado en iPhone: todo se midió en Chromium.
- En casos raros (una deuda quitada con pagos de este mes, o el pago de la bienvenida que cubre el mes) «Tus deudas» y las cajitas de la quincena del PRO pueden restar más que el pago al mes. Así lo aprobaste con la opción A.
- Una deuda de ₡0,01 sin ningún pago no tiene fila en el mes y «Tus deudas» no sale.

---
Para el registro (no hace falta leerlo):
- Rama proto/v7821. Spec 6y. Tus decisiones: 30 oct 08:45:40Z y 08:46:30Z. Tu «seguí» de la v7.82: 18:50Z.
- Revisiones: Revisión (xhigh) de la regla, con F1, ~10:45Z; revisor de entrega 1 (esfuerzo alto, tarde del 30 oct); revisor de entrega 2 (esfuerzo alto, noche del 30 oct) del tramo con las pruebas puestas al día y el arreglo de ceroFix, ~21:10–21:35Z. Nada bloqueó.
- Pruebas nuevas: v7821/k003 y k002 (otro agente; fallan con la v7.82) y k002b. La pasada completa encontró 8 pruebas viejas que esperaban la regla anterior; se pusieron al día con el spec y cada una falla con la v7.82.
