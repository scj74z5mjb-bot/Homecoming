# Intereses de la deuda de ejemplo (`sample()`) · 21 oct 2026

Pedido: Wilmer mandó la hoja «Tarjeta BAC» (08:38Z) y el «Préstamo Popular» (08:58Z). La directora pidió la causa con evidencia. **Esto es matemática: va a Revisión xhigh antes de construir (el lunes 26 oct o después).** Nada del repo se cambió.

**Causa.** Los pagos de `sample()` están escritos a mano desde la primera subida (ccc7fa1, 26 set) y nunca se calcularon. La regla de interés de «Ya pagué» (U2) llegó en la v7.59 y nadie volvió a revisar el ejemplo contra ella. Los otros juegos de Ajustes (`demoData`: cards, small, house, tight, split, cuotas) sí cuadran: 107 pagos, todos iguales a «Ya pagué». Solo «base» (= `sample()`) está mal. Iguales en beta-prueba (d678a4e, `app/index.html:1547-1551`) y en proto/v770 (`:1568-1572`).

| pago | deuda | fecha | guardado | interés que cuadra | diferencia |
|---|---|---|---|---|---|
| p3 | Tarjeta BAC 36 % | 2026-08-05 | 19,000 | 25,569 | −6,569 |
| p6 | Tarjeta BAC | 2026-09-05 | 17,000 | 22,136 | −5,136 |
| p1 | Préstamo Popular 18 % | 2026-08-15 | 96,000 | 98,024 | −2,024 |
| p4 | Préstamo Popular | 2026-09-15 | 95,000 | 97,020 | −2,020 |
| p2 | Carro 11.5 %, póliza 18,000 | 2026-08-20 | 88,000 | 89,200 | −1,200 |

«Interés que cuadra» = round(tasa ÷ 1200 × (saldo de hoy + capital de los pagos de ese mes en adelante)), resuelto del más nuevo al más viejo; cada valor es la única solución entera (assert en `check.py`).

**Propuesta** (mismos ids, fechas, totales y pólizas; solo cambia `interest`):
```
{id:'p1',debt:'d2',date:'2026-08-15',total:165000,interest:98024,ins:0},
{id:'p2',debt:'d3',date:'2026-08-20',total:215000,interest:89200,ins:18000},
{id:'p3',debt:'d1',date:'2026-08-05',total:140000,interest:25569,ins:0},
{id:'p4',debt:'d2',date:'2026-09-15',total:165000,interest:97020,ins:0},
{id:'p6',debt:'d1',date:'2026-09-05',total:140000,interest:22136,ins:0}
```
La misma copia del ejemplo está en `pruebas/rtest.py`: cambiarla igual.

**Comprobado.** `check.py` (independiente, Python): OK con la propuesta; marca los 5 pagos de hoy; `CHECK_MUTAR=1` (₡1 más en p3) falla. `enapp.py` (copia parchada de la app en Chromium): el `payInt()` de la app da exactamente 25,569 / 98,024 / 89,200 / 22,136 / 97,020 y los saldos cierran en 620,000 / 6,400,000 / 9,200,000.

**Lo que cambia en pantalla:** BAC Bajó 244,000 → 232,295, Intereses 36,000 → 47,705, 29 → 27 h; Popular Bajó 139,000 → 134,956, Intereses 191,000 → 195,044 (16 h igual); Carro 109,000 → 107,800, «Intereses y pólizas» 106,000 → 107,200. Horas de vuelta a casa 58 → 56 h. «Tu camino» sigue en 3 %. Tarrito sigue en el nivel 1 (0.135 → 0.120, cerca del borde). Logros sin cambio. CSV: columnas de interés, capital y horas. Con reloj de setiembre, «Ya pagué» deja de inventar interés pendiente (BAC ₡5,290, Popular ₡2,050).

**Pruebas:** 66 archivos que cargan el ejemplo, más journey y mathcheck, corridos con y sin el cambio: ningún assert se rompe (los números no están fijados, por eso ninguna prueba agarró el error). Falta una prueba que sí falle: el ejemplo, pasado por «Ya pagué», tiene que cerrar en los saldos de hoy.

**Inferido:** que los millares redondos se inventaron para que se vieran creíbles; que lo correcto es mantener saldos y totales (la otra salida es mover los saldos). **Aparte, sin arreglar:** las fechas del ejemplo están fijas en ago.–set.: el 21 oct no hay pago de octubre aunque el día 5 de la BAC ya pasó (por eso falta `ontime1` con reloj de octubre).
