| Función | Estado | Propuesta | Toques antes | Toques después | Llega a lo mismo | A dónde llega |
|---|---|---|---|---|---|---|
| «Ya pagué» del próximo pago | base | hoy-ordenado | 1 | 1 | sí | hoja «Ya pagué» (null) |
| «Ya pagué» del próximo pago | base | mes-en-el-camino | 1 | 1 | sí | hoja «Ya pagué» (null) |
| «Ya pagué» del próximo pago | base | mes-en-el-camino+todas | 1 | 1 | sí | hoja «Ya pagué» (null) |
| Ver los pagos que faltan en el mes (con fecha y monto) | base | hoy-ordenado | 1 | 1 | sí | hoja «Pagos de este mes» (month) |
| Ver los pagos que faltan en el mes (con fecha y monto) | base | mes-en-el-camino | 1 | 0 | sí | los 3 pagos a la vista |
| Ver los pagos que faltan en el mes (con fecha y monto) | base | mes-en-el-camino+todas | 1 | 0 | sí | los 3 pagos a la vista |
| Hoja «Pagos de este mes» | base | hoy-ordenado | 1 | 1 | sí | hoja «Pagos de este mes» (month) |
| Hoja «Pagos de este mes» | base | mes-en-el-camino | 1 | 1 | sí | hoja «Pagos de este mes» (month) |
| Hoja «Pagos de este mes» | base | mes-en-el-camino+todas | 1 | 1 | sí | hoja «Pagos de este mes» (month) |
| Hoja «Pagos de este mes» con uno pagado (ver el ✓) | uno-pagado | hoy-ordenado | 1 | 1 | sí | hoja «Pagos de este mes» (month) |
| Hoja «Pagos de este mes» con uno pagado (ver el ✓) | uno-pagado | mes-en-el-camino | 1 | 1 | sí | hoja «Pagos de este mes» (month) |
| Hoja «Pagos de este mes» con uno pagado (ver el ✓) | uno-pagado | mes-en-el-camino+todas | 1 | 1 | sí | hoja «Pagos de este mes» (month) |
| Hoja de una deuda que falta pagar (Carro) | base | hoy-ordenado | 2 | 2 | sí | hoja «Carro» (hist:d3) |
| Hoja de una deuda que falta pagar (Carro) | base | mes-en-el-camino | 2 | 1 | sí | hoja «Carro» (hist:d3) |
| Hoja de una deuda que falta pagar (Carro) | base | mes-en-el-camino+todas | 2 | 1 | sí | hoja «Carro» (hist:d3) |
| Hoja de la deuda del próximo pago (Tarjeta) | base | hoy-ordenado | 2 | 2 | sí | hoja «Tarjeta» (hist:d1) |
| Hoja de la deuda del próximo pago (Tarjeta) | base | mes-en-el-camino | 2 | 2 | sí | hoja «Tarjeta» (hist:d1) |
| Hoja de la deuda del próximo pago (Tarjeta) | base | mes-en-el-camino+todas | 2 | 1 | sí | hoja «Tarjeta» (hist:d1) |
| Hoja de una deuda ya pagada (Tarjeta) | uno-pagado | hoy-ordenado | 2 | 2 | sí | hoja «Tarjeta» (hist:d1) |
| Hoja de una deuda ya pagada (Tarjeta) | uno-pagado | mes-en-el-camino | 2 | 2 | sí | hoja «Tarjeta» (hist:d1) |
| Hoja de una deuda ya pagada (Tarjeta) | uno-pagado | mes-en-el-camino+todas | 2 | 1 | sí | hoja «Tarjeta» (hist:d1) |
| «Ya pagué» de un pago que no es el próximo (Carro) | base | hoy-ordenado | 3 | 3 | sí | hoja «Ya pagué» (null) |
| «Ya pagué» de un pago que no es el próximo (Carro) | base | mes-en-el-camino | 3 | 3 | sí | hoja «Ya pagué» (null) |
| «Ya pagué» de un pago que no es el próximo (Carro) | base | mes-en-el-camino+todas | 3 | 3 | sí | hoja «Ya pagué» (null) |
| «Recordármelos en el calendario» (baja el archivo) | base | hoy-ordenado | 2 | 2 | sí | baja homecoming-recordatorios.ics |
| «Recordármelos en el calendario» (baja el archivo) | base | mes-en-el-camino | 2 | 2 | sí | baja homecoming-recordatorios.ics |
| «Recordármelos en el calendario» (baja el archivo) | base | mes-en-el-camino+todas | 2 | 2 | sí | baja homecoming-recordatorios.ics |
| «Tu deuda, en horas de trabajo» | base | hoy-ordenado | 1 | 1 | sí | hoja «Lo que debés, deuda por deuda» (total) |
| «Tu deuda, en horas de trabajo» | base | mes-en-el-camino | 1 | 1 | sí | hoja «Lo que debés, deuda por deuda» (total) |
| «Tu deuda, en horas de trabajo» | base | mes-en-el-camino+todas | 1 | 1 | sí | hoja «Lo que debés, deuda por deuda» (total) |
| «Hasta tu día de pago» (va a Tu plata) | base | hoy-ordenado | 1 | 1 | sí | pestaña savings |
| «Hasta tu día de pago» (va a Tu plata) | base | mes-en-el-camino | 1 | 1 | sí | pestaña savings |
| «Hasta tu día de pago» (va a Tu plata) | base | mes-en-el-camino+todas | 1 | 1 | sí | pestaña savings |
| «Hasta tu día de pago» sin lo básico (hoja de lo básico) | sin-basico | hoy-ordenado | 1 | 1 | sí | hoja «Lo básico» (null) |
| «Hasta tu día de pago» sin lo básico (hoja de lo básico) | sin-basico | mes-en-el-camino | 1 | 1 | sí | hoja «Lo básico» (null) |
| «Hasta tu día de pago» sin lo básico (hoja de lo básico) | sin-basico | mes-en-el-camino+todas | 1 | 1 | sí | hoja «Lo básico» (null) |
| Paso «Tu aguinaldo» | base | hoy-ordenado | 1 | 1 | sí | hoja «Lo que te llega al mes» (set:sal) |
| Paso «Tu aguinaldo» | base | mes-en-el-camino | 1 | 1 | sí | hoja «Lo que te llega al mes» (set:sal) |
| Paso «Tu aguinaldo» | base | mes-en-el-camino+todas | 1 | 1 | sí | hoja «Lo que te llega al mes» (set:sal) |
| «Anotar» de la barra | base | hoy-ordenado | 1 | 1 | sí | hoja «¿Qué querés anotar?» (anotar) |
| «Anotar» de la barra | base | mes-en-el-camino | 1 | 1 | sí | hoja «¿Qué querés anotar?» (anotar) |
| «Anotar» de la barra | base | mes-en-el-camino+todas | 1 | 1 | sí | hoja «¿Qué querés anotar?» (anotar) |
| Con una sola deuda: «Recordármelo en el calendario» (baja el archivo) | una-deuda | hoy-ordenado | 1 | 1 | sí | baja homecoming-recordatorios.ics |
| Con una sola deuda: «Recordármelo en el calendario» (baja el archivo) | una-deuda | mes-en-el-camino | 1 | 1 | sí | baja homecoming-recordatorios.ics |
| Con una sola deuda: «Recordármelo en el calendario» (baja el archivo) | una-deuda | mes-en-el-camino+todas | 1 | 1 | sí | baja homecoming-recordatorios.ics |
| Con una sola deuda: hoja de la deuda desde Hoy | una-deuda | hoy-ordenado | — | — | sí | no existe en esta versión |
| Con una sola deuda: hoja de la deuda desde Hoy | una-deuda | mes-en-el-camino | — | — | sí | no existe en esta versión |
| Con una sola deuda: hoja de la deuda desde Hoy | una-deuda | mes-en-el-camino+todas | — | 1 | sí | hoja «Tarjeta» (hist:d1) |
| Compras a cuotas: hoja de una compra que falta pagar (Lentes) | cuotas | hoy-ordenado | 2 | 2 | sí | hoja «Lentes» (hist:k5) |
| Compras a cuotas: hoja de una compra que falta pagar (Lentes) | cuotas | mes-en-el-camino | 2 | 1 | sí | hoja «Lentes» (hist:k5) |
| Compras a cuotas: hoja de una compra que falta pagar (Lentes) | cuotas | mes-en-el-camino+todas | 2 | 1 | sí | hoja «Lentes» (hist:k5) |
| 7 pagos: hoja de una deuda ya pagada (Mueblería; la variante, plegada) | siete | hoy-ordenado | 2 | 2 | sí | hoja «Mueblería» (hist:s2) |
| 7 pagos: hoja de una deuda ya pagada (Mueblería; la variante, plegada) | siete | mes-en-el-camino | 2 | 2 | sí | hoja «Mueblería» (hist:s2) |
| 7 pagos: hoja de una deuda ya pagada (Mueblería; la variante, plegada) | siete | mes-en-el-camino+todas | 2 | 2 | sí | hoja «Mueblería» (hist:s2) |

toques: 54 de 54 llegan a lo mismo y sin errores
