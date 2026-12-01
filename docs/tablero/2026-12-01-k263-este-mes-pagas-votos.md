# K263 · «Este mes pagás» en el paso 5 con un pago a medias: cruce con los votos (1 dic, 2:2x a. m. CR)

Pedido de la directora (08:18:54Z). Hallazgo de Revisión 2 (revision/2026-12-01-k233/INFORME.md, «fuera de K233»). En azar57, arriba dice ₡19,763. Las filas suman ₡2,217 + ₡155 + ₡10 + ₡4,228 = ₡6,610. Los ₡13,153 ya pagados a Deuda 1 no salen en ninguna fila. Spec de lni42k (c6617431). Las horas que el spec no trae no las busqué en el chat.

## Los votos y reglas del tema
| # | Regla | Voto | Letra |
|---|---|---|---|
| V1 | 6e5 B, «Armá tu plan» (v7.25, 27 sep) | Sección de arreglos «el código no cumplía el spec»; no encontré su voto con hora | «El encabezado «Este mes pagás» es la suma de las filas.» |
| V2 | 6l S, P6 «Pago a medias» | Wilmer, 6 oct: «P6 pago a medias: a, Hoy pide lo que falta» (sin hora) | Lo anotado que no llega al pago del mes deja pendiente lo que falta este mes |
| V3 | Reglas de v7.59, regla 3 | «8 oct; aprobadas por Wilmer» (sin hora) | «`amount` es lo que falta y `part` lo ya pagado; `amount + part` sí suma el pago del mes (Deudas, paso 5). Hoy y Deudas muestran lo que falta.» |
| V4 | Reglas de v7.59, regla 7, «D1, el paso 5» | Igual que V3 | «Este mes pagás {x}:» usa la suma de `amount + part` |
| V5 | 6l S D1 (e) | Wilmer, 6 oct | Con el mes cubierto, «El paso 5 dice «Este mes pagás {lo pagado}:»» |
| V6 | 6e5 D, línea 542 | v7.33 y v7.34 | Con pagos del mes distintos al plan, «Este mes pagás {amount}, porque ya anotaste pagos distintos a tu plan:» «en vez de contradecir el total» |
| V7 | 6v8.100 punto 3 (K116), 6v8.108 punto 9b (K202) y 6v8.114 (K242) | Arreglos de error; 6v8.108 con el voto de Wil del 29 nov 18:46:15Z y 6v8.114 con el del 1 dic 00:46:48Z | Cuándo lleva «porque…» la línea. El pago de la bienvenida con respuesta cuenta para d |

## Lectura de Tablero
1. **El número de arriba cumple la letra más nueva.** ₡19,763 = ₡6,610 + ₡13,153. Es `amount + part`, lo que pide V4 (8 oct), que es posterior a V1 y más concreta. V1 («la suma de las filas») choca con V4 cuando hay una fila a medias. V3 lo explica: con una fila a medias, la suma de las filas ya no es el pago del mes.
2. **Lo que confunde son las filas, no la cifra.** V3 dice que «Hoy y Deudas muestran lo que falta». No nombra el paso 5 para las filas. Ningún voto dice que las filas del paso 5 muestren `part`. Así, en el paso 5 la cifra de arriba no se puede reconstruir con lo que se ve.
3. **V6 es la frase que debía explicarlo.** Hay que medir si en azar57 la línea lleva «porque ya anotaste pagos distintos a tu plan». Si la lleva, la app explica la diferencia con un texto votado. Si no la lleva, contradice el total, que es lo que V6 quiso evitar. Esto define la clase.
4. **¿Algún voto cubre un arreglo?** No encontré uno que lo cubra sin duda.
   - Mostrar `part` en la fila del paso 5 es vista o texto nuevo, y pide a Wil.
   - Poner arriba la suma de las filas choca con V4, y también pide a Wil.
   - Si falta el «porque» y V6 lo pide, ese arreglo sí lo cubre la línea 542.
5. **¿Viene de antes?** azar57 trae un pago de la bienvenida con respuesta (convención 2 de 6v8.108, K179). Que la referencia de igual_color dé lo mismo dice que la cuenta es vieja. Falta ver si el caso sin pago de la bienvenida (un «Ya pagué» a medias normal) da lo mismo.

## Qué pedirle a la medida de Revisión 2
- En azar57 y en un caso de «Ya pagué» a medias sin la bienvenida: ¿la línea lleva «porque…»? (V6).
- La misma cuenta en beta-prueba 863400c2.
- X de Y: en cuántos estados con una fila a medias la cifra de arriba no se reconstruye con las filas, y en cuántos de esos falta el «porque».
