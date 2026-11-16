# v7.113: probá esto en el iPhone

Enlace: https://beta-prueba--nacatamal.netlify.app (caché `homecoming-v7.113`). Si ves la versión vieja, cerrá la app del todo y volvé a abrirla.

## Probá esto
Primero cargá un ejemplo: Ajustes › Datos de ejemplo › «Tarjeta, préstamo y carro».

1. **Meses.** En Deudas, «Terminás todo en N meses» dice un mes menos que antes. Ese número tiene que calzar con la fecha que sale al lado.
2. **Armá tu plan.** En el paso 2, el 4 y el 5, el número de meses es el mismo que en Deudas. Si falta poco, dice «este mes» o «en 1 mes».
3. **Progreso.** «Cuánto del camino llevás» redondea hacia abajo. Tiene que dar lo mismo en Hoy, en Progreso y en su hoja.
4. **Súper (PRO).** Al abrir un gasto anotado ves el monto grande y la fecha debajo, sin cajita.
5. **Desde el 16.** La cajita «Esta quincena» de Tu plata va a mostrar lo mismo que «Lo que te queda». Hoy es 10, así que todavía no se ve.

## Revisado
- **Lista completa:** 160 de 165 en verde. Detalle en `app/v7113-lista-completa.md`. Las 5 rojas:
  - tourtest, el marco con el teléfono acostado: tu S.
  - tuitest u10, tuitest u16 y v751 R9-05: pasan corridas solas.
  - ronda2test: falla igual con la v7.112.
- **Revisión (xhigh):** revisó la matemática en cinco vueltas. Sus informes están en `revision/v7113-*`.
- **Fable:** hizo dos vueltas.
  - En la primera dijo «todavía no»: había 3 pruebas viejas de la cajita en rojo y los márgenes de Súper no eran los de la v7.100. Las dos cosas se arreglaron.
  - En la segunda dijo «se puede entregar diciendo» lo de la sección siguiente.
- **En el sitio real:** `presupuesto.html` y la función del respaldo dan 404. Las cabeceras `noindex`, `DENY` y `nosniff` están puestas. La prueba de humo pasó a 440 y a 320 px, sin errores de consola.

## Lo que hay que decir
- Hay dos pruebas viejas que fallan desde antes:
  - ronda2test: algunas comprobaciones de «¿Y si…?» esperan un texto viejo. Mientras tanto, no vigilan las reglas 8e.2 y 8e.3.
  - pagodemas `azar`: difiere ₡1 de la v7.92 en 11 estados.
  - Las dos van al Tablero.
- **Reglas de trabajo saltadas:**
  - los textos de meses se construyeron 29 minutos antes de tu sí;
  - las pruebas viejas no entraron en el mismo commit del cambio;
  - un commit junta dos arreglos.
  - Quedó anotado.
- Con deudas de más de ₡10^12, el porcentaje puede salir 1 de más o de menos. Es tu N.

## No comprobado
- Nada en iPhone ni en Safari. Todo se probó en Chromium.
- Skills: ninguno aplicaba a esta subida, que fue código y pruebas.
