# Revisión de `tarjetas.json` (12 oct, 5:50 p. m., coordinación del chat de diseño)

Revisé las 8 tarjetas contra `FORMATO.md` (rama `claude/tablero`), `brief.md`, `NOTAS.md`, el libro y LENGUAJE 32. Las 15 fotos existen. Los 32 textos de la tarjeta de textos coinciden con NOTAS §2. Las recomendadas coinciden con `brief.md` §2 (PF1 A, PF2c A, PF2a A, PF2b A, PF3 A, PF4 B).

Las dudas del preparador (ESTADO §0 punto 19), comprobadas:
- PF4 dice que el consejo «se quita»: bien (Wilmer: «el sabías que, sobra»).
- PF3 A, «cajitas… que pediste»: bien (libro PF5: «no veo cajitas como en el resto del app»; S2: «con cajitas se puede simplificar»).
- PF4, «aprobaste en 4b (9 oct)»: bien (LENGUAJE 32: «4b ahorro con dos cajitas»).
- PF1 con 3 fotos: bien (una por lugar, no una por opción; cada pie dice a qué opciones sirve).

## Arreglos (se hacen después de `REVISION.md`, en una sola pasada)
1. **PF4 B, la recomendada, esconde un problema que NOTAS sí dice (duda 9):** quedan juntas dos cifras de lo gastado, «Esta semana anotaste ₡12,000» y «Gastaste ₡20,000» (del mes). Wilmer lo va a ver en la foto. Decirlo en el `porque` de B.
2. **PF4, «Tu plata de hoy mide 3,767 px» y «contra hoy»:** es la P que vio, no la app de hoy. Y «esto de hoy» en sus palabras era «Gasto de hoy». Cambiar a «la P que viste».
3. **PF2a, «los nombres son los de 8b»:** él eligió 8c. Quitar la referencia («los nombres salen de la página del 9 oct»).
4. **PF2b, contexto de 800 caracteres:** explica en detalle una opción que no se recomienda, con un «₡7,000» que no se entiende sin NOTAS. Dejarlo en una línea: «La B pone dos “por semana” distintos en la misma pantalla; por eso no se recomienda.»
5. **PF2c, contexto de 844 caracteres:** sacar «salvo que el atajo lo cifre (sin verificar)» y traducir la cita de PayShare («las automatizaciones de Apple no siempre corren»).
6. **PF1 A, «B… la que menos gente encuentra»:** no hay dato. Cambiar a «B es la más limpia, pero hay que ir a buscarla a Ajustes».
7. **PF6 (así quedaría):** NOTAS duda 11, cuando el pago no alcanza ni para los intereses, las cajitas dicen ₡0 y la frase que lo explica queda escondida. Agregar una línea con la propuesta de mostrarla a la vista.
8. **Textos:** la tarjeta trae los 32 `pf_`, pero no los textos de la P que estas opciones usan y nunca se aprobaron (`pp_off_*`, «Por quincena», «Del 1 al 15», «Pasá {amount} de la otra quincena.», NOTAS §2 al final). Van en una tarjeta aparte (`dis-pro-textos-p`): la de los 32 ya está en 1494 de 1500 caracteres.
9. **Al subir:** sacar `doc_id` de `data` (va en la escritura), poner `version: "v7.70"` en PF1–PF4 y textos (mapa, paso 14), y `fecha` con el reloj real.

No comprobado en: iPhone, visor de claude.ai (las tarjetas no se subieron).
