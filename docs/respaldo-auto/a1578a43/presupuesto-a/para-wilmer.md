# Tu plata con «Tu mes» (6l R)

Maqueta en la app, con números de verdad. No comprobado en iPhone.
Si una imagen se ve chiquita, ampliala con dos dedos.

Primero `a-antes.png` (como está) y `b-despues.png` (todo lo recomendado).

«Tu mes» queda como título de la lista, no como pantalla aparte: en la prueba con agentes simulados (el mismo modelo, no gente real), una pantalla aparte fue un segundo «Tu mes» y confundió a 35 de 36.

**Lo más corto:** «sí a todo lo recomendado» (preguntas y textos).
**Sin respuesta no empiezo:** R1, R6 y «Your month». Las demás, si no me contestás, quedan como hoy.
Van con R para no confundirlas con las preguntas 1–9 de la lista de 6l.

## Preguntas (Rec. = la que recomiendo)

- **R1** `r1-tu-mes.png` ¿Dónde va «Tu mes»? (a) título de la lista, Rec.; (b) encima del número.
- **R2** `r2-ver-de-donde-sale.png` ¿Quitamos «Ver de dónde sale ›» de Tu plata? En Hoy se queda. Rec.: sí.
- **R3** `r3-te-llega-al-mes.png` ¿«Te llega al mes» abre tu ingreso al tocarla? Rec.: sí.
- **R4** `r4a-fila-del-ahorro.png`, `r4b-ahorro-al-tocar.png` Fila del ahorro: (a) «₡60,000 al mes» y baja a tu ahorro, Rec.; (b) solo «al mes»; (c) como está.
- **R5** `r5a-tus-deudas-antes.png`, `r5b-tus-deudas-despues.png` ¿«Tus deudas» abre los pagos del mes sin sacarte a Hoy, y dice «Al mes, en total»? Rec.: sí.
- **R6** `r6a-sin-deudas.png`, `r6b-sin-deudas-ese-mes.png` Sin deudas, hoy sigue restando ₡520,000. (a) Hasta tu siguiente día de pago resta lo que pagaste; después, nada. Rec. (b) Que pregunte si va al ahorro (otra tanda).
  - Con (a), sin deudas, «Tus deudas» abre tu historial de pagos.
  - Ojo: si la última la pagaste el 28 de setiembre, el 3 de octubre la fila todavía dice «Tus pagos de este mes».
- **R7** `r7a-aguinaldo.png`, `r7b-aguinaldo-noviembre.png` ¿Aguinaldo de los ejemplos en blanco? Ojo: del 1 nov al 20 dic, Hoy lo pide. Rec.: sí.
- **R8** `r8-total.png` ¿El total «Lo que te queda» reemplaza la línea «…por semana»? Rec.: sí.
- **R9** `r9a-consejo-antes.png`, `r9b-consejo-despues.png` ¿El consejo del día pasa debajo del ahorro? Rec.: sí.

## Textos para aprobar

`t1-textos-recorrido.png`, `t2-textos-ingles.png`

| Dónde | Español | Inglés |
|---|---|---|
| Título de la lista | Tu mes | Your month |
| Recorrido, paso 2, título (ahora «Cuando te pagan») | Tu mes | Your month |
| Recorrido, paso 2, texto (ahora «Seguí este orden…»); ilumina la lista entera | Lo que te llega, menos lo que sale, es lo que te queda. | What comes in, minus what goes out, is what you have left. |
| Fila del ingreso y recibo de Hoy (ahora «Take-home pay») | Te llega al mes (igual) | What comes in each month |
| Hoja del ingreso (ahora «Take-home pay a month») | Lo que te llega al mes (igual) | What comes in each month |

Con la lista de 6l (pregunta 3, D3): «What comes in each month» es el mismo texto, así que un sí vale para las dos. Con R1 (a) y el texto nuevo del paso 2, D3 ya no cambia «Cuando te pagan, en este orden» ni «Cuando te pagan» del recorrido: salen de la app. Lo demás de D3 sigue igual.

## Va incluido (decime si no lo querés)

- Recibo con céntimos: hoy dice ₡96,817 (la cuenta exacta da 96,816.98) y sus filas restan ₡96,816. Propongo ₡96,816, para que la resta que ves cuadre. Cambia ₡1 en Hoy, el recibo, «por día» y «por semana». `v1-centimos.png`
- «al mes» nunca se separa del monto.
- A 320 px, «emergencia» ya no se parte.
- De noche y a 320 px no se sale nada. `v2-despues-noche.png`, `v3-despues-320.png`

## Cómo llegué aquí

- Supuse que «una sola pantalla se llama Tu mes» se cumple con un solo lugar con ese nombre. Nadie lo probó con gente real.
- Pesé más que la cuenta de la lista diga la verdad y las pocas palabras.
- Medí en Chromium, sobre una copia de la app. No en iPhone ni en Safari: la letra del iPhone puede partir distinto los renglones a 320.
- Dudo de si «Tu mes» se entiende dentro de «Tu plata», y de «Tus pagos de este mes» el período en que terminás.
- Sesgo: el mismo tipo de modelo hizo el diseño, las críticas y los agentes simulados. Lo revisaron dos agentes (Sonnet y un revisor de iPhone). Arreglé casi todo; lo que no, con su motivo, está en `maquetas/LEEME.md`.
