# Encargo · arreglos de las tarjetas del PRO (12 oct, 7 p. m.)

Lo escribe la coordinación del chat de diseño. El rápido construye y el grande revisa (libro MOD).

## Reglas
- Repo `/home/user/Homecoming`, rama `claude/investigacion-finerd`. Trabajá solo en `docs/investigacion/2026-10-12/pro-opciones/tarjetas.json`. Scratchpad para lo tuyo: `/tmp/claude-0/-home-user-Homecoming/dd386146-5326-54dc-91ab-cd02d7f9df2a/scratchpad/tarjetas2/`.
- **No subas nada al kanban, no publiques, no hagas commits.** Ningún `.xlsx`. La línea `const WEBP=` nunca se imprime (si buscás en un `index.html`, primero `grep -v '^const WEBP='` a una copia). Sin nombres de modelos de IA en los textos.
- Español de Costa Rica con voseo, frases cortas, sin «Wilmer» (la página le habla de vos). Lo que digás de sus palabras va con su cita exacta del libro (`docs/DECISIONES.md`, filas PF1–PF6).
- Leé enteros antes: `tarjetas-revision.md` y `REVISION.md` (los dos en esta carpeta), y el formato: `git show origin/claude/tablero:docs/tablero/kanban/FORMATO.md`.

## Qué hacer
Aplicá los 9 arreglos de `tarjetas-revision.md` y estos de `REVISION.md`:
1. **PF4 (hallazgo 1):** el ahorro de A no es solo el consejo. Medido: sin el consejo, Tu plata de la P mide 3,570 px (−197). El resto de lo que baja A viene de cambiar «Gasto de hoy» por la línea de PF2 y la tabla de la quincena por las dos cajitas de PF3. Decilo así en el contexto. Usá «se quita», nunca «sale». Las comparaciones van «contra la P que viste», no «contra hoy».
2. **PF2c (hallazgo 2):** la A no «funciona hoy»: se puede construir sin servidor, pero no se ha probado con avisos reales de bancos ticos, y si el texto no trae monto, hay que escribirlo a mano. Decilo en el texto de A y en su `porque`. Quitá los códigos «W50» y «T6» del texto (decí «el servidor» y «tus pruebas en el iPhone»).
3. **PF2b (hallazgo 3):** las tres capturas son de un lunes: «esta semana» cuenta solo lo de hoy (1 de 3 gastos) y la barra de B sale llena («Te quedan unos ₡0»). Decilo en los pies de las fotos.
4. **PF1 (hallazgo 4):** el rótulo «Anotá lo que gastás» suena al hábito diario que dijiste que nadie va a tener, y PF2 cambia a «Pegar lo del banco». Agregá una línea en el contexto que lo diga. No inventés el texto nuevo.
5. **PF4 (hallazgo 5):** quitá «Dijiste que Tu plata «vamos bien»» del `porque` de B.
6. **PF3 (hallazgo 7):** en la C, la barra de la primera quincena sale llena aunque queda −₡19,354: decilo en el pie de su foto.
7. **PF6 (hallazgo 7):** la captura sale de una versión vieja de la app («₡100000» sin comas); en la app se ve con comas. Decilo en el pie. Sumá la línea de `tarjetas-revision.md` punto 7.

Para el punto 8 de `tarjetas-revision.md` (tarjeta `dis-pro-textos-p`): sacá los textos de la P que usan estas opciones (`pp_off_*`, «Presupuesto PRO», «Por quincena», «Del 1 al 15», «Del 16 al fin de mes», «Entra», «Sale», «Queda», «Pasá {amount} de la otra quincena.», «Anotado: {amount}») con su inglés, de `docs/investigacion/2026-10-12/pro-opciones/index.html.patch` o de `docs/investigacion/2026-10-05/finerd/maquetas/P/`. Misma forma que `dis-pro-textos` (A «Sí, todos», B «Todos menos los que anoto en la nota»), `orden` 28. Si no encontrás alguno, decilo; no lo inventés.

## Comprobar antes de entregar
- `contexto` ≤ 1500, `titulo` ≤ 200, `pregunta` ≤ 400 caracteres en todas.
- Ninguna tarjeta dice «contra hoy», «funciona hoy», «W50», «T6», «vamos bien», «8b» ni «Wilmer».
- Letras sin repetir, una sola recomendada con `porque`, las fotos existen en `imagenes/`.
- Un guion `validar2.py` en tu scratchpad que falle con cada cosa de arriba. Velo fallar con una tarjeta rota a propósito y pasar con la buena.

## Entrega (10 líneas como máximo)
Qué cambiaste por tarjeta, la salida de `validar2.py` (y su falla vista) y lo que no pudiste hacer. No comprobado en: iPhone, visor de claude.ai.
