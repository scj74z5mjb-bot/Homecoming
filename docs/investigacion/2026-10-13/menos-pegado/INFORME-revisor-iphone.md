# Revisión de pantallas v7.60 (beta-prueba @ ae7a121): arreglos por la letra (spec 12 oct, puntos 18 a 22)

Chromium 1194 con tamaño, toque y agente de iPhone. **No comprobado en WebKit ni en iPhone.** Dos letras: Inter (la del contenedor) y Liberation Sans (`letra-angosta.conf`).

## Veredicto: no se sube así
Hay un error nuevo en Tu plata a 340 px o menos: el «−» de los montos se monta sobre el texto de la fila.

## Error (nuevo en v7.60)
**Tu plata, «Cuando te pagan, en este orden», a 340 px o menos, día y noche, con las dos letras.**
- Qué pasa: el «−» toca o se monta sobre la última palabra del nombre. Se lee «pasajes−₡800,000», «ahorro de−₡60,000», «and−₡800,000».
- Medida (borde del «−» menos el último carácter del nombre a la misma altura):
  - v7.60: Inter 340 es −3,9 px (Apartá…), −1,2 (Lo básico); Inter 320 en −3,2 (Your debts); Inter 320 es +1,0 (ahorro).
  - v7.60: Liberation 320 es −3,0 (Lo básico); 330 es −3,9; 340 en −4,0 (Essentials).
  - v7.59.1: el mínimo es +4,3 px. Nunca se monta.
- Causa: `#payOrder .amt .nw{margin-left:-.6em}` (línea 101) cuelga el «−» 10,2 px fuera de la caja del monto, dentro del espacio entre columnas. La línea 104 (`@media (max-width:340px){#payOrder .row-btn,#payOrder .mn-tot{gap:6px}}`) baja ese espacio a 6 px. El signo invade 4,2 px la caja del nombre. El informe `tres-fallas-fuente` calculó «5 px de aire» sin contar el signo que cuelga.
- Ninguna prueba lo mide. letratest, margenestest y botonestest pasan.
- Arreglo propuesto (A, probado inyectando CSS en la página, sin tocar la app): cambiar la línea 104 por
  `@media (max-width:340px){#payOrder .row-btn .chev,#payOrder .mn-tot .chev{margin-left:-8px}}`
  Los 12 px entre nombre y monto vuelven, y la flecha queda a 4 px del monto. Medido a 320, 330 y 340 px, es/en, con las dos letras: nunca se monta (mínimo +2,4 px). «Apartá tu ahorro de emergencia» sigue en 2 renglones. Los montos siguen en columna (0 / 0,8 px, igual que hoy).
  - Opción B, dejar 6 px y colgar el signo −2 px: descartada. Con Inter a 320 el ahorro vuelve a 3 renglones (deshace el punto 20).
  - A cambia lo que se ve (la flecha más cerca): spec primero y foto a Wilmer.
  - Prueba que falta: en letratest, distancia del «−» al texto del nombre ≥ 2 px. Hoy falla (−3,9). En v7.59.1 pasa (+4,3). Con A pasa (+2,4).

## Lo que está bien
- margenestest, con las dos letras: 248 medidas, todas limpias. Margen de 22 px en todas las hojas, 20 px en Ajustes. Campos de 48 px (304 medidos). Nada fuera de pantalla. Filas de dos campos parejas. Sin errores de consola. Igual que la v7.59.1.
- botonestest, con las dos letras: 0 errores a 320/360/390, día y noche.
- letratest, con las dos letras: TODO PASA. Montos en columna (Inter: la fila del ahorro queda 0,8 px corta, igual que antes).
- Punto 18, Progreso: a 320, «December» y «Diciembre» quedan enteros (en v7.59.1, «Decembe / r»). 8 px a 320 y 12 px a 360. Nada cortado, día y noche.
- Punto 19, recorrido de Deudas, en inglés, ₡1,250,000, con Inter: a 375 el número baja de 33,6 a 30 px y la etiqueta cabe al lado. Centro a −1 px, 5 px dentro del margen de la tarjeta, dentro de lo iluminado. A 390 no se achica (sobran 1,3 px). Al pasar de paso y al terminar vuelve a 33,6 px. A 320 y 340 la etiqueta baja. Con Liberation no hace falta achicar a 375 ni a 390. Se ve bien.

## Gusto (decide Wilmer)
- A 341–374 px, con Inter, ₡520,000 se achica a 28 px. En cambio ₡1,250,000 no cabe ni a 28: la etiqueta baja y el número queda en 33,6 px. El monto chico se ve más chico que el grande.
- Progreso a 320, con 8 px: «You have it» y «saved» de la columna de al lado quedan en la misma línea y casi se leen juntos.
- Inglés a 320/340 con Inter: «Set aside your emergency savings» va en 3 renglones (el punto 20 habla solo del español).

## Viene de antes (no es de v7.60)
- «Compra a cuotas» en Nueva deuda a 320 con Inter: 3 renglones, segmentado de 95 px, igual que en v7.59.1.

Capturas: `iph/ancha/`, `iph/angosta/`, `iph/base759/`, `iph/propuestaA/junta.png`, `iph/ancha/montaje/junta.png`, `iph/angosta/montaje/junta.png`. Scripts en `iph/scripts/`.
