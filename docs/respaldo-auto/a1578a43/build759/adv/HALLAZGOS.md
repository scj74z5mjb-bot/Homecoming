# Adversario de matemática · v7.59 (proto/v759 @ 57e22d8 contra 15b76bc)
Archivos de trabajo: este directorio (u2.py, mp.py, h.py, ui*.py, mut/, mutapp/). No se tocó /home/user/Homecoming.

## Lo que se comparó (modelos escritos desde el spec; el motor se leyó después)
- U2 (u2.py): 900 escenarios al azar (semillas 1, 2, 3, 4242; 300 c/u), 7 monedas, tarjeta/préstamo/cuotas, "No la sé", 20 % supuesto, pagos
  regulares y "extra", pagos de meses pasados, fecha vacía, futura y de otro mes. Campo, clave del texto, {apr}/{date}/{interest}: 0 diferencias.
- Motor con P2 b (mp.py sim): 600 escenarios, 0 diferencias (meses, intereses ±0.05/mes, reparto del mes 1).
- Pago a medias P6 (mp.py p6): 3 semillas x 300 (≈2200 filas), 0 diferencias (después de corregir mi modelo: el saldo de inicio no suma los "extra").
- D1 (mp.py d1): 300 escenarios, los 4 modos (cubierto / se reparte / pregunta / con respuesta), 0 diferencias.
- mathcheck.py de la app: pasa (d1 300, u2 110+62, p6 253, cuotas 168, 240+400). v759test.py: 92 PASA, 0 fallas (848 s).
- Mutaciones (¿pueden fallar las pruebas?): sin filtro de cuotas en el reparto -> mathcheck y mp.py fallan; P6 con capital en vez de total -> ambos fallan;
  redondeo entero en todas las monedas -> ambos fallan; saldo de inicio con monthRegular -> u2.py falla (19) pero mathcheck.py NO (solo v759test);
  aprAssumed antes de aprUnknown -> u2.py falla (17) pero mathcheck.py NO. Con 15b76bc, mathcheck "falla" solo por ReferenceError (estInterest), no por un assert.
- Textos: 9 claves nuevas o cambiadas, paridad ES/EN y marcadores iguales, coinciden con la tabla de U2 y con T9. Sin desborde a 320/360, claro/oscuro, ES/EN
  (fit.py: 48 hojas de "Ya pagué"; ui5.py: fila y hoja de "Tus cuotas"). Sin errores de consola.

## Hallazgos
### 1 · IMPORTANTE · Una deuda en ₡0 que se terminó este mes vuelve como pago pendiente fantasma (P6)
Repro (ui10.py): Tarjeta ₡50,000 al 36 %, Carro ₡900,000, pago al mes ₡100,000. "Ya pagué" ₡50,000 con "Intereses incluidos" en 0 (pago de contado;
también todo pago viejo anotado con 0 de interés, que era el valor por defecto hasta v7.58). El saldo queda en ₡0. v7.58 y 15b76bc: Hoy "1 ya pagado",
siguiente pago Carro ₡50,000. v7.59: Hoy "TU PRÓXIMO PAGO ₡1,500 · Tarjeta · Toca pagar el 5", "Ver los 2 pagos del mes", y Carro baja a ₡48,500.
monthPayments() da ['Tarjeta',1500,pagada=false,part=50000]. Causa: la parte del mes se calcula con el saldo de inicio (₡50,000 + capital pagado) y
incluye el interés del mes (₡1,500) que nunca se anotó; la deuda ya no debe nada. Pasa igual en inglés. Tocar "Ya pagué" sobre esa fila abre la hoja
para una deuda en ₡0. Spec 6l F: "Una deuda en ₡0 ya terminó". Sugerencia: si d.balance <= 0.005 y tiene pago regular este mes, la fila sale pagada (pend = 0).
Ninguna prueba lo ve (mathcheck y v759test siempre anotan intereses coherentes).

### 2 · IMPORTANTE · Con solo compras a cuotas, tres textos y un selector dicen lo contrario de P2 b
Repro (ui2.py): dos compras a cuotas (₡60,000 de cuotas) y pago al mes ₡100,000. Deudas dice "Eso de más va a una sola deuda a la vez.",
"Primero Ropa, la más pequeña. Queda en cero en unos 3 meses." y muestra "CUÁL VA PRIMERO / La más pequeña primero / La más cara primero". Con P2 b
(spec 6l S 8 y para-wilmer 2 b: "lo de más queda libre") los ₡40,000 no van a ninguna deuda; el selector no cambia nada. Mismo texto en inglés.
Lo único honesto es la línea de abajo ("podés anotarlos en Hoy, con «Anotar un pago extra»"). v7.58 decía lo mismo pero era cierto.
Consecuencia relacionada: sumar las filas de Hoy da ₡60,000, no el presupuesto (spec §5 invariante 1 "siempre"); el spec no lo excepciona.
Además el spec se contradice: 6l A "Minicuotas D1" dice que si solo quedan cuotas, lo de más sí va a la más chica; 6l S 8 dice que queda libre.
La app siguió 6l S 8 (bien, es lo último que Wilmer respondió), pero 6l A y la invariante 1 hay que ponerlos al día.

### 3 · MENOR · "La próxima termina en {mes}" sin año
14 cuotas que faltan desde el 3 de octubre de 2026 terminan en noviembre de 2027; la fila dice "noviembre" (ui5.py, ES y EN). Se lee como el noviembre
que viene. La cuenta es correcta (cuoEnd); falta año cuando pasan 12 meses. El spec pide solo {month}: decide Wilmer.

### 4 · MENOR · Las pruebas de la versión nueva no fallan "limpio" con la anterior
mathcheck.py contra 15b76bc se cae con ReferenceError (estInterest no existe), no con un assert. Y dos trampas que el spec nombra (saldo de un mes pasado
con monthRegular, aprAssumed antes de aprUnknown) no están en mathcheck.py; solo las cubre v759test.py. Regla 12 ("una prueba tiene que poder fallar con el error que busca").

### 5 · MENOR · Líneas de U2 sobre un campo que la persona ya cambió
Si la persona borra "Intereses incluidos" (campo 0) con total ₡18,600, la línea sigue diciendo "Este pago cubre justo los intereses que faltan este mes"
(ui4.py paso 11). Es la regla 4 del spec (la app no vuelve a tocar el campo), pero el texto describe el cálculo, no lo que está escrito. No cambia números.

## Sin hallazgo (intentado y no se pudo romper)
U2: cuotas sin campo, disponible ≤ 0, empate ₡123,450 al 12 %, dólares al céntimo, fecha vacía/futura, segundo pago de la quincena, texto con "No la sé"
tras cambiar de moneda, escritura en el campo y Deshacer. P6 con pago "extra" y de otro mes. D1 con pre/to validados por okShared. W1 (Hoy = recibo = Tu plata,
60 combinaciones de día de pago). Cuotas con tasa > 0 no entran (okD las rechaza).
