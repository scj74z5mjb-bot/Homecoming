# v7.112: handoff (pausa por uso, 7 nov 16:00Z)

Nada subió a beta-prueba. Todo está empujado.

## Ramas
- **proto/v7112 @ 5be47d6c:** la versión entera. Trae K066, U4, K060, T (6bk.3), el CSV al céntimo (6bk.4), cents() con montos enormes (6bk.5) y las pruebas nuevas o al día.
- **proto/v7112-tanda2 @ 1c6846e3:** pruebas de la tanda 2 que el agente dejó a medias, sobre cd7bfb28.
  - Commits que se pueden revisar: k002, k003, v760d y v760test. Su informe no llegó, así que no los integré.
  - El último commit dice «A MEDIAS»: no está verificado.

## Lo que falta antes de subir
1. **El sí de Wil a los textos de T.** Están en `app/ahorro-sin-monto/LEEME.md`, con fotos. No se sube sin ese sí.
2. **Tanda 2 de las rojas:** v760d, v760test, v763 p08, v765 p27/p28, v7661, v7662 k20, v780 c11, v7821 k002/k003 y tourtest «chica».
   - Todas parecen pruebas viejas, por 6cb, U4 o 6bh. Para k002 y k003 eso todavía no está confirmado.
   - Por cada una: correrla con la v7.111, confirmar la causa, ponerla al día con un mutante e integrarla.
   - tourtest «chica»: el desfase de 2.98 px acostado en Deudas falla igual con la v7.111.
3. **Segunda vuelta de la lista completa** sobre el HEAD final, y reporte «X de Y en verde».
   - Corredor: `/tmp/claude-0/v787s/todas.py` (el contenedor puede perderse). La lista está en `lista_total.txt`: CLAUDE.md más las pruebas de versión, unas 150 corridas.
   - Primera vuelta: 149 corridas, 132 en verde. Las 8 rojas de la tanda 1 ya están arregladas.
4. **Fable**, una vuelta, sobre K066, U4, T, 6bk.4, 6bk.5 y los cambios de pruebas.
5. **Subir** (con el procedimiento de siempre), y escribir `v7112-proba-esto.md`.

## Ya hecho, con evidencia
- **Las 10 rojas de la Revisión K063:** ninguna era error real. cazatest dio 0 diferencias en 756 comparaciones, t66-dia pasó 421 de 421, y v7702 está al día.
- **Las 9 cifras de la sección 3 y la lista 1b** tienen una prueba que se pone roja con un mutante.
- **`v7112/igual7111.py`:** en 338 estados, la v7.112 muestra lo mismo que la v7.111, salvo U4 y 6bk.3 a 6bk.5.
- **Revisión xhigh de 6bk.5:** bien.
- **Filas para Tablero:**
  - ruido en los céntimos entre 9×10^13 y 10^15;
  - presupuesto.html todavía usa el cents() viejo;
  - las reglas de fecha F4 y R2-09 se contradicen (decide Wil);
  - achMissText es código muerto.
