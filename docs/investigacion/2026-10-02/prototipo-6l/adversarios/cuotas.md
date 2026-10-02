# Adversario · Compra a cuotas (spec 6l, prototipo proto/union)

Base: `.claude/worktrees/union/app/index.html`; comparación: `v751.html`. Reloj fijo (1, 10 y 29 de octubre y 2 de noviembre de 2026). Scripts: `h.py`, `s1.py`–`s9.py` en esta carpeta.
Antes de atacar: `cuotastest.py` y `mathcheck.py` pasan (88 escenarios de cuotas, 0 diferencias). No hay errores de consola en ningún caso.

## BLOQUEA (del prototipo)

### B1. El aviso de Hoy dice «Desde noviembre te quedan ₡15,000 más al mes», y eso es falso según la misma app
- Cómo: demo «Compras a cuotas» el 29/10, anotar los pagos de octubre y mover el reloj al 2/11 (`s2.py`). En octubre «Lo que te queda» es ₡110,000. En noviembre sigue en **₡110,000**. Los ₡15,000 de Zapatos se fueron a la tarjeta: lo de más pasa de ₡20,000 a ₡35,000 y la tarjeta, de ₡80,000 a ₡95,000.
- Con solo compras a cuotas (`s3.py`) el paso 5 dice «Zapatos queda en cero… Ahí los ₡15,000 que le pagabas **pasan a Tele**» y Hoy dice «te **quedan** ₡15,000 más al mes». «Cambiar mi pago» también dice «Incluye los ₡15,000 de Zapatos».
- O la frase cambia (que la plata se va a la siguiente deuda), o el pago del mes baja solo. Eso lo decide Wilmer (6l B5 y el pendiente «lo de más al agregar o quitar»).
- Capturas: `s2-nov-plata.png`, `s2-nov-deudas.png`, `s3-paso5-320n.png`, `s3-hoy-320n.png`.

### B2. «Termina en» y el calendario cuentan solo la cuota, pero el plan le mete lo de más a las compras
- Pasa con solo compras a cuotas. También pasa cuando la deuda con intereses termina y lo de más pasa a las compras (6l D1).
- Cómo (`s5.py`): tarjeta y 8 compras, pago = pagos + ₡50,000. «Juego de sala»: la hoja dice **«Termina en septiembre de 2028»**, el .ics trae COUNT=24 y la fila dice «faltan 24». El motor la deja en cero en el mes 11, y Tu plan dice **«Terminás todo en 11 meses (agosto de 2027)»**. Celular: 14 contra 10 meses. Tele: 11 contra 9.
- Solo compras (`s4.py`): Tele «Termina en marzo de 2027» y 6 recordatorios, pero el motor la deja en cero en noviembre de 2026. Refri «septiembre de 2027» y el paso 5 dice «Terminás todo en marzo de 2027».
- 6l F pide «todas las pantallas dicen el mismo mes».
- Capturas: `s5-hoja-juego.png`, `s4-hoja-tele.png`, `s4-paso5.png`.

### B3. Un pago de más en una compra a cuotas se guarda como «Intereses»
- Cómo (`s9.py`): «Ya pagué» en Zapatos (saldo ₡15,000), escribir ₡30,000 (o un cero de más). La misma hoja dice «Una compra a cuotas no cobra intereses: todo lo que pagás baja lo que debés». El pago se guarda con interest 15000. El historial muestra «Intereses ₡15,000» y el CSV `"30000","15000",…`. No hay aviso de que pasa del saldo, y «Me cayó plata extra» sí lo tiene (`extra_over`).
- El mecanismo viene de v7.25, pero la contradicción es nueva: el texto de cuotas promete lo contrario.
- Capturas: `s9-pago-de-mas.png`, `s9-historial.png`.

## MENOR (del prototipo)
- M1. Con solo compras a cuotas, Hoy dice «TU DEUDA, EN HORAS DE TRABAJO **0 h ₡0**» aunque se deben ₡795,000; la aclaración va en letra de ayuda. «Horas a casa», en la misma tarjeta, sí suma lo pagado en cuotas: la deuda en horas no baja y las horas a casa sí suben. Es lo que pide D2, pero se lee falso. Lo decide Wilmer. Captura: `s7-solo-cuotas-horas-320n.png`.
- M2. «Ver deuda por deuda» sale de una tarjeta que dice ₡900,000 y abre «Debés en total ₡3,016,500» (`s1-hoy-320n.png`).
- M3. La ayuda dice «tasa cero, minicuotas, **Credix**…» y el ejemplo tiene «Tarjeta Credix» como tarjeta al 36 %. Las tasa cero de Credix se cobran dentro del estado de la tarjeta: es justo el caso de contar doble que la nota quiere evitar. Ese texto viene del spec y lo decide Wilmer.
- M4. Paso 1 (`s3-paso1-320n.png`): la ayuda «La cuota que te cobran cada mes por esta compra.» sale debajo de «¿Qué día te la cobran?», no debajo de la cuota.
- M5. Última cuota pagada a medias: el .ics dice «Pago del mes: ₡15,000» cuando falta ₡7,500 (usa `d.min`, no `dueMin`). En las otras pantallas el mes cuadra (`s7.json`, b1).
- M6. `cuo_end_many` junta los nombres con comas («Zapatos, Bici, Lentes»), sin «y». ¿Y si…? usa `Intl.ListFormat`.
- M7. «Tus cuotas» lista las compras en el orden en que se anotaron, no por día de cobro ni por cuál termina primero. Con 8 compras, Deudas mide unos 4,000 px a 320.
- M8. Un respaldo con `type:'cuotas'` también entra en la v7.51 (`s8.py`), que lo trata como préstamo y sin D1. El mismo plan da ₡155,000/₡45,000 en un teléfono y ₡185,000/₡15,000 en el otro. Solo importa si hay teléfonos mezclados con el respaldo, que no se ofrece a la beta.
- M9. Un archivo viejo sin tipo restaura bien (okFile verdadero, sin errores). Pero «Cuotas Gollo» queda como préstamo al 0 %, fuera del grupo y sin D1. Es lo que dice el spec; la persona tiene que cambiarle el tipo a mano.

## Ya pasaba en la v7.51 (no es del prototipo)
- Tu plan dice «Primero Tele, la más pequeña» cuando Zapatos (₡15,000) termina este mes con su cuota. La v7.51 dice lo mismo con préstamos al 0 % (`s6.py`).
- Al agregar una deuda desde Deudas el pago solo sube hasta los pagos (`S.budget=mins()`) y se come lo de más. Con una compra nueva de ₡22,000, «Lo que te queda» baja solo lo que faltaba para los pagos. Con muchas compras a cuotas pasa más seguido. Es el pendiente «lo de más al agregar una deuda».
- Lo que pasa del saldo se guarda como intereses en todos los tipos (la raíz de B3).

## Lo que aguantó
8 compras y una tarjeta: el grupo suma ₡197,500, la lista del mes ₡292,500 (= el pago), «Tus pagos de este mes» en Tu plata ₡292,500. Sin desbordes a 320 de noche ni a 390. Las compras pagadas a medias dan el mismo mes en hoja, calendario, fila y motor. La que termina este mes sale en el aviso y deja de salir cuando se paga a medias. okShared/okFile/fusión aceptan el tipo. La paridad en inglés está bien. D1 se cumple en los dos órdenes.
