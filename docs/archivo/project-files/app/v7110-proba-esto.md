# v7.110: probá esto en el iPhone

Enlace: https://beta-prueba--nacatamal.netlify.app (caché `homecoming-v7.110`). Si ves la versión vieja, cerrá la app del todo y abrila otra vez.

La v7.110 es la v7.109 (`v7109-proba-esto.md`) con una sola cosa nueva.

## Lo nuevo: la hoja de ahorro sugiere cuánto apartar (tu 1b y 2c)
- En Progreso › «¿Querés ahorrar? Acá te ayudo», debajo de la fila 1: «Te sugiero subir a ₡X al mes», la fecha en que llegás a la meta y el botón «Apartar ₡X».
- 1b: la sugerencia sigue a Hoy. Baja cuando anotás gastos en «Otros» y vuelve el día de pago. Son las fotos que viste: `v7110-1b/`.

## Probá esto
1. Ajustes › Datos de ejemplo › «Muchas deudas pequeñas». En la hoja de ahorro tiene que decir ₡51,000 (si probás antes del 30 de noviembre).
2. En Tu plata, anotá ₡60,000 a mano. La hoja tiene que bajar a ₡21,000.
3. Tocá «Apartar ₡21,000» y después «Guardar». Hoy tiene que pasar de ₡33,333 a ₡22,333 (ya apartabas ₡10,000, así que baja ₡11,000).

## Revisado
- Todas las pruebas en verde con las dos letras, y `mathcheck` en verde. Las pruebas del ahorro, `sugerir` y `sug7_compara`, comparan la app con dos referencias aparte y no encontraron ninguna diferencia.
- Fable: «se puede entregar» (`revision/v7110-revisor-2026-11-06.md`). Comprobó que la unión no perdió nada de ninguna de las dos ramas y que tus fotos dan los números de la regla.
- Después de Fable: el arreglo de dos pruebas que ella pidió y una línea del spec.

## No comprobado en el iPhone
Todo se probó en Chromium.
