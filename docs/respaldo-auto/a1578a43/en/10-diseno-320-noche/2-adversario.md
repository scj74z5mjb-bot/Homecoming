# 10-diseno-320-noche · Adversario · v7.49 (commit 3e01769, app sin cambios desde e442bbc)

Traté de tumbar los tres hallazgos. No pude con ninguno. Los tres se reprodujeron con mis propios scripts, pero ninguno es solo del inglés, y T1 alcanza a más teléfonos de lo que dice el tester.
Reloj fijo: **30 set 2026, 10:00 (America/Costa_Rica)**, `page.clock.install`. Chromium 1194 con toque y `is_mobile`, de noche. Scripts y capturas en `adv/` (`a1.py`…`a5.py`, `t1-*.png`, `t2-*.png`, `t3-*.png`). Cero errores de consola.
Duplicados: busqué `scrollTop`, recorrido/tour, `ellipsis`/`wz-ed` en R1–R10. No aparecen. R7-08 (foco al abrir y cerrar la hoja) y R10-02 (diálogos sin nombre) tocan `openSheet()`, pero por otra razón. R7 revisó la ventana del recorrido con el tema, no cuánto se ve.

## T1 · se sostiene (media): la hoja se abre con el scroll de la anterior
- **Repro (`a1.py`):** con scroll real (rueda) en Settings hasta el final, cierro tocando el fondo y abro «Until payday» tocando `#untilCard`.
  - 320×568 EN: `scrollTop` 219 (el máximo). «You have ₡41,292 left» queda en y=−105.
  - 320×568 ES: 199, y=−85.
  - Control (recargar y abrir sin pasar por Settings): `scrollTop` 0.
  - Captura `adv/t1-320x568-en.png`.
- **Busqué por qué no sería un bug:**
  - El spec no dice nada de guardar el scroll entre hojas distintas. 6e8 «Volver a donde estabas» habla de volver a la hoja *de donde vino*, no de heredar el scroll de otra.
  - `shHist` ya pone `scrollTop=0`: el código mismo asume que una hoja empieza arriba.
  - Queda una defensa: 320 es un iPhone SE de primera generación, poco común. **No aguanta** (`a2.py`, abro la hoja, `scrollTop=99999`, cierro y abro otra):
    - 375×667 (iPhone SE 2/3): Settings→Total 111 (título en −54 respecto de la hoja), Settings→deuda 106 (−74).
    - 390×664 (iPhone 13 en Safari con barras): Settings→Total 113 (−56), Settings→deuda 106 (−74), deuda→Total 18.
- **Diferencia con el tester:** a 390 el tester solo midió 844 de alto (sin las barras de Safari) y ahí no lo vio. En Safari real el viewport ronda 664, y ahí sí pasa. El alcance es más amplio que «320».
- No es del inglés: en español pasa igual.
- La severidad media es justa. El título y el número principal quedan escondidos, y (por lo que se lee en el código, línea 1524) arrastrar para cerrar no arranca hasta que la hoja vuelve arriba.

## T2 · se sostiene (baja): a 320×568 el recorrido de Hoy casi no deja ver el número
- **Repro (`a3.py`):** `loadDemo('base')`, `startTour('today')`. Mido cuánto de lo iluminado y cuánto de su número (`.big`) queda dentro de la ventana:

  | Paso | 320 EN | 320 ES | 360×640 | 375×667 |
  |---|---|---|---|---|
  | «Your debt, in hours» | 34 %, «1,935 h» 8 % | 42 %, 52 % | 82 %, 100 % | 100 % |
  | «Until payday» | 34 %, «₡41,292» 54 % | 21 %, **0 %** | 73 %, 100 % | 100 % |

  Captura `adv/t2-320-en-0.png`: solo se ve «YOUR DEBT IN HOURS OF YOUR LIFE».
- **Busqué por qué no sería un bug:**
  - El spec, línea 349, acepta iluminar solo una parte en lo muy alto. Pero la misma casa ya trató como defecto que a 320 se viera solo el título. Spec línea 544, Tu plata: «ilumina el número y la primera fila (a 320 px se veía solo el título)». O sea, lo buscado es que el número se vea.
  - La prueba `v729test` solo pide una ventana de 20 px o más.
- **No es del inglés:** en español el paso «Hasta que te paguen» es peor (0 % del número). El inglés empeora solo el primer paso, porque el rótulo va en dos líneas.
- Baja y con decisión de Wilmer está bien: es solo a 320×568 y el recorrido sale una vez.

## T3 · se sostiene (baja), pero mal enmarcado: no es de 320 ni del inglés
- **Repro (`a4.py`):** `wizOpen(); wizNext()`.
  - 320 EN: «Préstamo Popular · ₡6,400,000» mide 211 px en una caja de 178, con «Remove» de 62 px.
  - 320 ES: la caja es de 191, con «Quitar» de 49 px. También se corta.
  - A 360 no se corta.
- **Busqué por qué no sería un bug:** el `text-overflow:ellipsis` de la línea 236 es a propósito, para que un nombre largo no desborde. Eso no lo discuto. Lo que el tester señala es *qué* se pierde: el monto, no el nombre.
- **Lo que cambia el marco (`a5.py`):** con un nombre real largo, «Préstamo de mi hermana María», a **390** en los dos idiomas el texto mide 302 px en una caja de 248 (EN) o 261 (ES). El monto se corta igual.
  - Es un defecto general de la fila: cualquier nombre largo, en cualquier ancho.
  - El inglés solo le quita 13 px por «Remove».
- El arreglo propuesto (monto con `flex:none`, o en una segunda línea) sigue sirviendo, y es cambio visual: decide Wilmer. Baja está bien, porque el monto se ve al tocar la fila para editarla.

## Cómo llegué aquí
- **Qué supuse:**
  - Que Chromium con `is_mobile` y toque se porta como Safari en el scroll de un `position:fixed; overflow:auto` que se oculta con `transform` y `visibility`. No lo probé en un iPhone.
  - Que 390×664 representa un iPhone 13 en Safari con barras.
- **Qué pesé más:**
  - Si el spec lo pide (no) y si la misma casa ya trató algo igual como defecto (sí, spec 544 para T2).
  - Si el alcance real es más chico o más grande que lo que dice el tester. En T1 resultó más grande; en T3, más general.
- **Dónde tengo dudas:**
  - Cuánto de T1 se ve en un iPhone real: Safari podría reiniciar el scroll de un elemento con `visibility:hidden`. No lo creo, pero no lo medí.
  - Para T2 usé el primer `.big/.num/strong` de lo iluminado como «el número».
- **Sesgos:**
  - Mi papel es refutar. Al no poder, pude inclinarme a ampliar los hallazgos (T1 a 375/390, T3 a 390). Por eso lo digo con números, no con adjetivos.
  - Reusé la idea de los scripts del tester, aunque escribí los míos: comparto su punto de partida (datos `sample()` y `loadDemo('base')`).
