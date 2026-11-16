# Términos y privacidad · 14 nov 2026

Estado: APROBADO por Wil (tarjeta, 14 nov 07:54:25Z, «Aprobar, operador: mi nombre»). Operador y correo ya puestos (del borrador de octubre). Provincia: San José (Wil, 14 nov 07:55:50Z). Falta solo [fecha], que pone el constructor el día que se publica.

- `terminos-privacidad.html`: la página que vota Wil (texto final, maqueta, textos de la app ES/EN, riesgos, fuentes).
- `terminos.frag.html`, `privacidad.frag.html`: el texto final de las dos páginas (irán como `app/terminos.html` y `app/privacidad.html`). Los `[corchetes]` los llena Wil.
- `politica_vs_codigo.py`: prueba que falla si el código empieza a mandar algo que la política no dice. Uso: `python3 -I politica_vs_codigo.py app/index.html app/encuesta.html`. Pasa en v8 y beta-prueba (14 nov); falla con 3 cambios inventados por el revisor (montos en el calendario, «Borrar todo» sin borrar el servidor, URL armada por pedazos).
- `maqueta.js`: cómo se sacaron las fotos (Playwright sobre la v8, inyecta la línea, la fila y la hoja).
- Encuesta: Wil eligió (14 nov 07:55:42Z) quitar las 3 preguntas de plata (pago, rebajos, bancos); la política ya no las nombra.
- Citas: Wil aprobó (tarjeta de la encuesta, 08:03:33Z, «Sí, todo, con citar») la frase de citas; «Lo usamos solo para mejorar la app» pasa a «Lo usamos para mejorar la app» para no contradecirla.
- Borrado de la encuesta: Wil votó (08:14:35Z) «al terminar la beta», como el aviso de la encuesta. En `privacidad.frag.html` la frase de la encuesta se parte: la encuesta se borra al terminar la beta (la cita con permiso se queda, como dice el aviso); «Contanos» sigue con los 12 meses. Lo hizo el segundo constructor (14 nov 08:16Z); `terminos-privacidad.html` (la página que se votó) no se cambió.
