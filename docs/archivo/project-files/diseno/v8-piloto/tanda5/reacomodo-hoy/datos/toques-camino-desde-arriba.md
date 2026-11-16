| Función | Estado | Propuesta | Toques antes | Toques después | Llega a lo mismo | A dónde llega |
|---|---|---|---|---|---|---|
| «Ya pagué» del próximo pago | base | camino-desde-arriba | 1 | 1 | sí | hoja «Ya pagué» (null) |
| Ver los pagos que faltan en el mes (con fecha y monto) | base | camino-desde-arriba | 1 | 0 | sí | los 3 pagos a la vista |
| Hoja «Pagos de este mes» | base | camino-desde-arriba | 1 | 1 | sí | hoja «Pagos de este mes» (month) |
| Hoja «Pagos de este mes» con uno pagado (ver el ✓) | uno-pagado | camino-desde-arriba | 1 | 1 | sí | hoja «Pagos de este mes» (month) |
| Hoja de una deuda que falta pagar (Carro) | base | camino-desde-arriba | 2 | 1 | sí | hoja «Carro» (hist:d3) |
| Hoja de la deuda del próximo pago (Tarjeta) | base | camino-desde-arriba | 2 | 2 | sí | hoja «Tarjeta» (hist:d1) |
| Hoja de una deuda ya pagada (Tarjeta) | uno-pagado | camino-desde-arriba | 2 | 2 | sí | hoja «Tarjeta» (hist:d1) |
| «Ya pagué» de un pago que no es el próximo (Carro) | base | camino-desde-arriba | 3 | 3 | sí | hoja «Ya pagué» (null) |
| «Recordármelos en el calendario» (baja el archivo) | base | camino-desde-arriba | 2 | 2 | sí | baja homecoming-recordatorios.ics |
| «Tu deuda, en horas de trabajo» | base | camino-desde-arriba | 1 | 1 | sí | hoja «Lo que debés, deuda por deuda» (total) |
| «Hasta tu día de pago» (va a Tu plata) | base | camino-desde-arriba | 1 | 1 | sí | pestaña savings |
| «Hasta tu día de pago» sin lo básico (hoja de lo básico) | sin-basico | camino-desde-arriba | 1 | 1 | sí | hoja «Lo básico» (null) |
| Paso «Tu aguinaldo» | base | camino-desde-arriba | 1 | 1 | sí | hoja «Lo que te llega al mes» (set:sal) |
| «Anotar» de la barra | base | camino-desde-arriba | 1 | 1 | sí | hoja «¿Qué querés anotar?» (anotar) |
| Con una sola deuda: «Recordármelo en el calendario» (baja el archivo) | una-deuda | camino-desde-arriba | 1 | 1 | sí | baja homecoming-recordatorios.ics |
| Con una sola deuda: hoja de la deuda desde Hoy | una-deuda | camino-desde-arriba | — | — | sí | no existe en esta versión |
| Compras a cuotas: hoja de una compra que falta pagar (Lentes) | cuotas | camino-desde-arriba | 2 | 1 | sí | hoja «Lentes» (hist:k5) |
| 7 pagos: hoja de una deuda ya pagada (Mueblería; la variante, plegada) | siete | camino-desde-arriba | 2 | 2 | sí | hoja «Mueblería» (hist:s2) |

toques: 18 de 18 llegan a lo mismo y sin errores
