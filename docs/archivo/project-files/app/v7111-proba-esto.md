# v7.111: probá esto en el iPhone

Enlace: https://beta-prueba--nacatamal.netlify.app (caché `homecoming-v7.111`). Si ves la versión vieja, cerrá la app del todo y abrila otra vez.

## Probá esto
1. **K046 (la hoja partida).** De noche, en Tu plata, abrí la hoja donde está «Gustitos» y tocá ese campo. Con el teclado abierto no se tiene que ver Tu plata entre la barra (˄ ˅ ✓) y el teclado. Mandame captura: K046 no se cierra sin tu foto.
2. **Hoja de ahorro (tu Q).** Ajustes › Datos de ejemplo › «Muchas deudas pequeñas». En Progreso, abrí «¿Querés ahorrar? Acá te ayudo». Tiene que salir un solo botón: «Te sugiero subir a ₡51,000 al mes», con la fecha abajo y «›». Tocarlo abre «Ahorro al mes» con 51,000. Abajo: «Atrás» y «Agregué», lado a lado.
3. **Recorrido de Progreso.** Ajustes › «Ver el recorrido otra vez», y andá a Progreso. Son 5 pasos. El 1 dice «Tus horas». El 2 dice «Tus intereses». Si la tarjeta muestra «Con tu plan te ahorrás», el paso dice «Tocá para ver cuánto te ahorrás». Si no, dice «Tocá para ver más».
4. **Pestañas.** En Progreso, bajá despacio hasta que la barra del ahorro pase por detrás de las pestañas. «Deudas» ya no se tiene que ver como «De.udas». Foto: `pestanas-z/pestanas-antes-ahora.png`.
5. **Deshacer desde el historial.** Anotá un pago, abrí «Historial de pagos» y deshacelo. La hoja tiene que cambiar en ese momento.

## Revisado
- Todas las pruebas en verde con las dos letras, y `mathcheck` en verde. Las pruebas nuevas las escribió otro agente, y fallan con la versión anterior.
- Revisión (Opus xhigh): A1 y A2 en verde (`revision/v7111-arreglos-revision-2026-11-07.md`). No revisó K046, Q, pestañas ni el texto del paso, porque no tocan la matemática.
- Fable, 4 rondas: «se puede entregar» (`revision/v7111-revisor-2026-11-07.md` y `revision/v7111-revisor-ronda4-2026-11-07.md`). En la ronda 4 comprobó que el paso 2 y la tarjeta deciden con la misma regla: 0 diferencias en 1,200 casos.
- Una falla vieja sigue igual que en la v7.110: en `tourtest`, el paso «Lo que te queda» a 320 px.
- Fable anotó dos cosas sin arreglar, y ninguna se ve: CSS que ya no se usa, y que a 320 px el renglón de la sugerencia se parte en dos.

## No comprobado en el iPhone
Todo se probó en Chromium. K046 también se probó en WebKit.
