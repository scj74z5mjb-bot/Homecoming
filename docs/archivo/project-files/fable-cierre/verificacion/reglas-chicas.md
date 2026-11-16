# Verificación: reglas chicas (K004, K017, K025)

Verificación independiente del 9 nov 2026 sobre la v7.112 (copia extraída de proto/v7112). Solo lectura; corrí en una copia mía.
Mi carpeta: `scratchpad/tmp-verif-reglas-chicas/` (`modelo.py` = mi cuenta desde el spec; `app_check.py` = la app; `*.json` = salidas; `fotos/`).

## Veredicto corto

| Fila | ¿De acuerdo? | Lo que cambio |
|---|---|---|
| K004 | Sí | Nada de fondo. En la opción angosta, decir «quien paga en el mes del gasto o el anterior»: quien paga 3 meses antes igual ve la pregunta. |
| K017 | Sí | El caso de control tiene tres filas, no dos. La prueba existente sí puede fallar (lo vi con un mutante). |
| K025 | No (a medias) | Cerrar sin Wil, sí. Pero `p15.py` no prueba que un número grande quepa: falta una prueba corta de medidas. |

## Hechos del investigador: 12 comprobados, 2 con error

- **Comprobados:** 6t.6 «DECIDIDO C» con la cita de las 15:03:51Z (spec 3581–3582); «no se hace sin su sí» (spec 3587); la condición en `index.html:4352`; las fechas del Riteve; `t01-sale.py` pasa (la corrí: `"fallan": []`); K004 sigue abierto (PENDIENTES:115; nada en DECISIONES ni en avisos); PRO-CAJ en DECISIONES:192; 24 A en spec 3162; `p.tg&&p.toDebt>0` en 2694; 1 A en 3154; `money(dy)` en 2637; `fitCajitas` en 2254; las medidas de K025; 66-Q9 y 66-Q10 en 2833–2834.
- **Error 1 (K017):** «Con deuda de ₡250,000: «A Tarjeta ₡70,000» y «Para vos ₡30,000»». Mi corrida da tres filas: «A tu ahorro ₡0», «A Tarjeta ₡70,000», «Para vos ₡30,000». La fila del ahorro en ₡0 sale siempre (su estado tenía el ahorro lleno).
- **Error 2 (K025):** «la hoja sigue con «unos»». Ya no: desde la v7.101 la hoja dice «₡1,300 por día», sin «unos» (spec 5118, 6ba.8 4, Wilmer 5 nov 07:16:17Z; `t70-c04.py` líneas 81–86).

## Mi cuenta desde el spec (no desde el JS)

**K004** (spec 6t.5 punto 5 y 6t.6): `k`, `ciclo`, `cubre`, `Y`, gracia. 26 casos en el modelo, 19 corridos en la app: **los 19 coinciden**.
- Riteve (mes 9) pagado el 15 set 2026: 30 nov 2026 sin botón (gracia, «Pagado ✓»); 1 dic 2026, 31 jul, 1 ago, 10 set y 30 set 2027 sale «¿Es otro pago?»; 1 oct 2027 sale «¿De cuál?». Con la regla angosta, 1 ago a 30 set guardarían directo.
- Borde de fin de año, Marchamo (mes 12) pagado el 10 dic 2026: pregunta del 1 mar al 31 dic 2027; angosta, guarda directo en nov y dic 2027. Mes 1 pagado el 10 ene 2027: angosta, guarda directo del 1 dic 2027 al 31 ene 2028. `yrMonthsLeft` da 1 y 0 en esos meses: el cruce de año funciona.
- Bordes que no cambian: con «El próximo» (`next=1`) no hay botón; con `cubre` dos años atrás guarda directo (como pide 6t.6).

**K017** (spec 6o.2 c, C15): `ahorro = round(min(max(0, 3×básico − ahorro), round(A×0,5)))`, `deuda = min(round(saldo), round(resto×0,7))`.
- ₡0.40: deuda 0 → sin fila; app igual (2 filas). ₡0.49: igual. **Borde ₡0.50:** `round` da ₡1 → «A Tarjeta ₡1», «Para vos ₡99,999»; app igual. Con ahorro por llenar (básico ₡400,000): 50,000 + 35,000 + 15,000; app igual. Ejemplo del spec (₡10,000.50): 50,000 + 10,001 + 39,999.
- Mutante sin `&&p.toDebt>0`: con ₡0.40 salen 3 filas («A Tarjeta ₡0»). `ok_24a` de `t70-c04.py` (pide 2) fallaría. La corrí con la v7.112: pasa.

**K025** (spec 6o.1 a, C2): `floor(libre ÷ días ÷ 100) × 100`. Libre = salario − básico. ₡3,700,000/31 → ₡119,300; ₡39,600,000/31 → ₡1,277,400; ₡399,600,000/31 → ₡12,890,300. **App igual en los 24 casos.** Ejemplos del spec (₡41,292/30 → 1,300; ₡2,999/30 → 0; ₡3,099/31 → 0) dan lo que dice el spec.

## Medidas K025 (cajita «Por día», Tu plata)

| Ancho | 7 cifras, Inter | 8 cifras, Inter | 7 y 8 cifras, letra angosta |
|---|---|---|---|
| 320 | 22 px, en columna | 22 px | 22 px |
| 360 | 22 px, sobran 3.7 px | 18 px | 22 px |
| 390 | 22 px, sobran 12.7 px | 18 px | 22 px |
| 440 | 22 px | 22 px | 22 px |

Sin desborde de página ni de cajita en ningún caso. Fotos: `fotos/k025-{inter,angosta}-siete-{320,390,440}.png`.
Mutante sin achique (sin `fitCajitas` ni la clase por largo de `cajita()`, línea 2238): a 360 el número de 8 cifras mide 137 px en una caja de 126. Una prueba de `scrollWidth ≤ clientWidth` lo agarra.

## Ataque a cada decisión

- **K004.** Bien clasificada: no es error contra el spec ni regla de cálculo (si toca «Sí» el resultado es el mismo); cambia algo aprobado (6t.6 C) → Wil. «Dejarla como está» también necesita su palabra para cerrar la fila. La prueba propuesta falla hoy: `t01-sale.py` casos `c_20ago27` y `d_30set27` esperan la pregunta. Matiz: con datos de beta-prueba (gasto de mes 7 u 8 marcado en su gracia, ago–oct 2026) la diferencia llega en jun–ago 2027, no «cerca de agosto». Igual no bloquea.
- **K017.** Ya decidida (24 A cierra 66-Q9, con la cita de Wil). No mete texto ni cuenta. Prueba que puede fallar: sí.
- **K025.** 1 A = la segunda opción de 66-Q10 («Por día sin unos»); la cajita ya no dice «unos». Cerrar sin Wil es correcto. Lo que no cuadra: «la prueba ya existe». `p15.py` solo *salta* los números achicados; ninguna prueba de la suite pone un monto de 7–8 cifras en `#mnDay`. Falta esa prueba (S, sin tocar la app).

## Lo que falta

- La fuente de K004 sí existe: `docs/handoff/2026-10-28-app.md` en `claude/dreamy-faraday-wt46rh`, punto 1: «Lo sabe. Una regla más angosta necesita su sí.» Coincide.
- Fila vecina: «A tu ahorro ₡0» sale siempre (ahorro lleno o sin lo básico). El spec 6o.2 c pide tres filas («nada al ahorro»): el código lo cumple. Esconderla cambia algo aprobado → solo Wil, si alguien lo propone.
- Borde no cubierto por 24 A: deuda de ₡0.50 a ₡0.99 sin pagos da «A Tarjeta ₡1». Cumple C15. No pido nada.
- Hoja «Por día» a 320 con 8 cifras: el número se pasa 2 px de su caja (276 contra 274), dentro de la hoja. Monto irreal.
- No probé 375 px (66-Q10 lo nombraba), ni de noche, ni en inglés para K004 y K017. No comprobado en iPhone (SF Pro).
- Corrí con el Chromium 1243; el 1194 de la ruta dada no está.
