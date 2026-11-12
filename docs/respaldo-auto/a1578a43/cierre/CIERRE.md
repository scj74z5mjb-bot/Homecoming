# Cierre: arreglos del presupuesto (6eab4a1) y tarrito por niveles (v7.41)

2026-09-29. Revisaron cuatro: tres verificadores (V1, V2, V3) y el cazador de regresiones (Caz). Aparte, una revisión del tarrito.
`app/presupuesto.html` no cambió desde 6eab4a1 (HEAD 462b1fd). No toqué el repo.

Pruebas corridas hoy:
- `presupuestocheck.py`: OK, 512 escenarios y 40,924 comparaciones. Aparte quedan los pendientes de decisión: D2 (2), D7 (92) y D9 (96 + 129).
- `presupuestotest.py`: las 18 verificaciones dan `true` y no hay errores de consola.
- Ninguna de las dos atrapa las regresiones de abajo ni el campo sin etiqueta de B4.

## 1. Arreglos

✓ cierra · ? dudoso · ✗ no cierra. La regla: cierra con 3 o 4 ✓; no cierra con 2 o más ✗; si no, dudoso.

| Arreglo | Qué es | V1 | V2 | V3 | Caz | ✓ | Veredicto |
|---|---|---|---|---|---|---|---|
| A1 | Montos, % y día se leen como en la app | ✓ | ✓ | ? | ✓ | 3 | **cierra** |
| A2 | El primer toque no se pierde (escribir no re-dibuja) | ✓ | ? | ✓ | ? | 2 | **dudoso** |
| A4 | El sobre sale del peor mes | ✓ | ✓ | ✓ | ✓ | 4 | **cierra** |
| A6 | Orden: falta → sobre → quincena | ✓ | ✓ | ✓ | ✓ | 4 | **cierra** |
| M6 | Un solo % con «Según lo que gana» | ✓ | ✓ | ✓ | ✓ | 4 | **cierra** |
| B2 | Colones enteros: todo suma igual | ✗ | ✗ | ✗ | ✓ | 1 | **no cierra** |
| M8 | Gastos del año como la app | ✓ | ✓ | ✓ | ✓ | 4 | **cierra** |
| M15 | Mínimo como lo cobra el banco (`dueMin`) | ✓ | ✓ | ✓ | ✓ | 4 | **cierra** |
| M11 | Opción elegida visible de noche y anunciada | ✓ | ✓ | ? | ✓ | 3 | **cierra** |
| M12 | Una columna a menos de 360 px | ✓ | ✓ | ✓ | ✓ | 4 | **cierra** |
| B4 | Cada campo con su etiqueta | ✓ | ✗ | ✗ | ✓ | 2 | **no cierra** |
| B5 | Abrir una fila la trae a la vista | ✓ | ✓ | ✗ | ✓ | 3 | **cierra** (con bug N5) |
| T1 | `touch-action: manipulation` | ✓ | ✓ | ✓ | ✓ | 4 | **cierra** |
| C1 | CSV sin fórmulas | ✓ | ✓ | ✓ | ✓ | 4 | **cierra** |
| O1 | Un borrador viejo se completa | ✓ | ✓ | ✓ | ✓ | 4 | **cierra** |

Resultado: **12 cierran, 1 dudoso (A2), 2 no cierran (B2, B4).**

Notas:
- **A1.** En 29 a 55 entradas raras, la lectura da igual que `num()` de la app, sin diferencias. V3 lo dejó dudoso por lo que pasa alrededor de «Otro» cuando lleva decimales, no por la lectura (N1, N2).
- **A2.** El toque sí cierra: 0 fallas en 306 casos (320, 360 y 390 px, día y noche, clic, toque y toque lento). Queda dudoso por dos cosas:
  - Enter hace blur a propósito y el foco queda en BODY. En Chromium, el Tab siguiente sí va al campo que sigue. En Safari no se probó.
  - Trajo 4 regresiones (R1 a R4).
- **B2.** Lo que se arregló cuadra al colón en 200 a 2,400 escenarios por verificador: El mes, Quincenas, 6 meses, los totales de grupo y el CSV. Lo que falla es «todas las pantallas y el CSV suman igual»: en pareja, «Quién pone qué» se va por ₡1 cuando lo compartido da x,5 (Y1). Ya estaba antes. El cazador lo vio igual (210 de 600 tarjetas), pero lo dejó fuera del arreglo.
- **B4.** Los 4 vieron el mismo hueco: en «Otro», el campo gris «{b} pone» (`<input disabled>`) no tiene `id`, `for` ni `aria-label`. VoiceOver lo lee como «campo de texto, atenuado, 50». La prueba no lo ve porque filtra `input:not([disabled])`. Se arregla en una línea.
- **B5.** Por la regla, cierra. Pero reproduje lo de V3: con otra fila abierta arriba, la fila nueva queda bajo las pestañas (N5).
- **M11.** V3 marcó que la app distingue la opción elegida también con el peso (600 contra 400). En el borrador todas van en 600: sin el color, solo queda un borde de 1,51:1. Para seguir el patrón de la app, las no elegidas tendrían que ir en 400.
- **T1.** Está en el CSS. El efecto real solo se ve en el iPhone.

## 2. Bugs nuevos y regresiones

Solo los que tienen reproducción. Los que venían de un solo revisor los reproduje yo con `scratchpad/cierre/verif.py`. Todos son del borrador del presupuesto, no de la app. No hay ninguno de gravedad alta.

### Regresiones (funcionaba en 1f57918 y falla en 6eab4a1)

Las cuatro tienen la misma causa. Desde A2, al salir de un campo no se re-dibuja la página, y `refresh()` solo pone al día los totales, `#pairLine` y `#pairOut`. Arreglo propuesto: que `refresh()` también actualice esos textos y el valor del campo. No hace falta volver a re-dibujar, que era lo que se comía el primer toque.

| # | Gravedad | Qué pasa | Reproducción | Lo vieron |
|---|---|---|---|---|
| R1 | media | En «Otro», el campo gris de la pareja se queda con el número viejo. La pantalla dice «Ana pone 30» y «Luis pone 50», que suman 80 %. | `D=example();D.reparto='otro';D.pct1=50;save();tab='result';render()` → escribir 30 en `#pct1` y salir. El campo de Luis sigue en `'50'`, pero `#pairLine` ya usa 30. En 1f57918 daba `'70'`. | 4 de 4 |
| R2 | baja | Al cambiar un gasto del año, el total de Ahorro no suma sus filas. | `D=example();tab='build';OPEN=D.anuales[2].id;render()` → monto 240000 y salir. El total dice ₡96,250 y las filas suman ₡91,250. La fila automática sigue en ₡31,250 y «₡375,000 al año ÷ 12». Se corrige al tocar «Listo». | 4 de 4 |
| R3 | baja | Al cambiar «Tu nombre» o «Tu pareja», queda el nombre viejo en la etiqueta del aguinaldo, en los subtítulos («Ana · Por quincena», «lo paga Ana») y en los menús «Es de» y «Lo paga». | `D=example();tab='build';OPEN='';render()` → escribir Sofía en `#n1` y salir. `label[for=agui1]` sigue diciendo «Ana». | 4 de 4 |
| R4 | baja | El campo muestra lo que escribiste, no lo que se guardó. | En una fila, escribir «45000,50» y salir: se guarda 45001, pero el campo sigue diciendo «45000,50». Lo verifiqué. Lo mismo pasa con el día «abc» (se guarda 30) y con «1000» en «Otro» (se usa 100). | Caz |

### Nuevos (salen de lo que el arreglo cambió)

| # | Gravedad | Qué pasa | Reproducción | Lo vieron |
|---|---|---|---|---|
| N5 | media | B5 quedó a medias. Con otra fila abierta arriba, la fila nueva queda con la etiqueta y medio campo bajo las pestañas, y ese campo es el que tiene el foco. Pasa igual en pantallas bajas. | Abrir una fila, bajar hasta que la siguiente quede justo bajo las pestañas y tocarla. Lo verifiqué: la etiqueta quedó tapada en 21 de 21 filas a 320×568 y en 18 de 21 a 390×700. Con 568×320 (acostado), el foco queda en y=35 y las pestañas llegan a 64. Causa: `scrollIntoView({block:'nearest'})` sin espacio para las pestañas pegajosas. Arreglo: `.row{scroll-margin-top:72px}`. | V3, V2 |
| N1 | baja | En «Otro» con decimales, el campo de la pareja muestra basura de coma flotante: «35.900000000000006». | `D=example();D.reparto='otro';D.pct1=64.1;tab='result';render()`. Pasa con 272 de los 1001 valores de un decimal. Sale de `value=${100-D.pct1}` sin redondear. | V2, V3, Caz |
| N2 | baja | En «Otro» con decimales, las tarjetas dicen 34 % y 67 %, que suman 101 %. | `D=example();D.reparto='otro';D.pct1=33.5;tab='result';render()`. Cada tarjeta redondea `share*100` por su lado. | V1, V3 |
| N3 | baja | En «Otro», borrar con retroceso guarda el último dígito, contra la regla «vacío no cambia». | Con pct1=70: tocar el campo, End, Backspace dos veces y Tab. Lo verifiqué: `D.pct1` queda en 7 y el campo, vacío. El `input` guarda cada paso intermedio. | V2 |
| N4 | baja | El sobre nombra todos los gastos hasta el peor mes, aunque ya estén cubiertos, y repite la «y». | Salario 800,000, sobreIni 120,000, Riteve oct 15,000, Seguro nov 90,000, Marchamo y Regalos en dic. Lo verifiqué: «…−₡183,750 por Riteve y Seguro y Marchamo y Regalos». Antes nombraba solo los del mes en rojo. Cómo nombrarlos es D3, que está pendiente. | V3, V1 |
| N6 | baja | B2 a medias en Armar: el total del grupo no redondea fila por fila. | Deudas de 20000.5 y 15000.5. Lo verifiqué: el encabezado dice ₡35,001 y El mes, ₡35,002. Solo pasa con borradores que traen céntimos (los de «Empezar con mis números» de v7.38). | V2 |
| P1 | baja (proceso) | Hay dos cambios de pantalla que no están en «Arreglos sin decisión» del spec 6k: la fila automática con borde punteado (B6) y «Quitar» de 44 px (M13/D15). Va contra la regla 1. | `git diff 1f57918 6eab4a1 -- app/presupuesto.html`, líneas `div.line{…border-style:dashed}` y `.row .x{min-height:44px;min-width:64px…}`. El de 44 px sí cumple la regla general del spec. Hay que anotarlos en 6k o deshacer el punteado hasta que lo apruebes. | Caz |

### Ya estaban (no son de este arreglo)

| # | Gravedad | Qué pasa | Reproducción | Lo vieron |
|---|---|---|---|---|
| Y1 | media | Es lo que deja B2 abierto. En pareja, «Quién pone qué», las cuentas y el CSV se van por ₡1. Es matemática (regla 10). | Ana y Luis con ₡100,000 cada uno, Alquiler de los dos ₡44,399, mitad y mitad. Lo verifiqué: «Ana ₡22,200 y Luis ₡22,200» (suman 44,400) y «Le queda ₡77,801» cuando 100,000 − 22,200 = 77,800. Las cuentas dan +22,200 y −22,199. Arreglo: redondear una sola vez la parte de cada uno (la primera hacia abajo y la segunda el resto, como las quincenas) y usar ese número en todos lados. | V1, V2, V3, Caz |
| Y2 | baja | Con «+ Agregar» cerca del pie, «Listo» queda fuera de la pantalla. Ese camino no llama a `scrollIntoView`. | Lo verifiqué a 320×568 en Ahorro: «Listo» queda en y=805 con una pantalla de 568. Se arregla con lo mismo de N5. | V1, V3 |
| Y3 | baja | Los nombres de 20 letras se cortan dentro de «Es de» y «Lo paga» (a 360 px o más) y en «Tu nombre» y «Tu pareja». | «María Fernanda Rojas» ocupa 159 px en un campo de 96 px. | 4 de 4 |
| Y4 | baja | Solo con teclado: después de cambiar un menú, o de Enter en «Listo» o en una pestaña, el foco queda en BODY y el Tab siguiente vuelve a «Armar». | Cambiar «Es de» con las flechas y después Tab. | V2 |

Descartados porque no son bugs o no tienen reproducción real:
- «33.333» en «Otro» da 100 %. Es la regla de la app: tres cifras después del punto son miles.
- «-5» da 5, y el día «0» da 1. El spec pide un entero de 1 a 31.
- Borradores con `[null]` adentro dejan la página en blanco, pero ninguna versión los guardó.
- La tabla de 6 meses se pasa 2 px dentro de su propio scroll con montos de 8 cifras.
- D2, D7, D9 y D3 esperan tu decisión.

## 3. Tarrito

### Qué calza
- Los niveles nunca bajan. Se probaron 10,001 valores y el lleno sale solo con f ≥ 1. Con NaN, un negativo o undefined sale el vacío.
- De noche, los lentes quedan oscuros en el 100 % de los casos y el borde crema cubre del 98,5 al 100 % del vidrio. Nariz y boca van bien en 6 de los 7 niveles.
- No hay nada suelto: ni islas de alfa ni puntitos en el vidrio. Las sombras calzan con la del vacío (unos 1,4 px en pantalla).
- El contorno en promedio calza a unos 1 px en pantalla. Los lentes se corren 2,4 px del arte o menos, salvo en 46 y 52 %.
- La animación completa funciona y sin errores de consola.

### Qué no calza

| Problema | Gravedad | De qué es | Se arregla con |
|---|---|---|---|
| Los 7 niveles tienen el contorno unas 3 veces más grueso que el vacío y el lleno: 16 a 23 px del arte contra 6, o sea 4 a 6 px en pantalla contra 1,6. El tarrito pasa de fino a grueso y otra vez a fino. Lo vi en la grilla: se nota a simple vista. | alto | imagen | repedir (prompt 1) |
| Faltan niveles. De 0 a 12 % se ve vacío, y de 72 a 99,9 % se queda en 74 %. Con el ejemplo, 13,5 % se ve como 24 %. | alto | imagen (el spec ya pide 12 y 87) | prompts 2 y 3 |
| De noche, en el 70 %, la nariz queda mitad crema encima de una moneda. | alto | código: la máscara de monedas en `noche()` de `herramientas/tarrito_niveles.py` | rellenar la máscara por columna, desde la moneda más alta hasta el fondo |
| La cara salta: la sonrisa sube unos 6 px en pantalla en el 52 % y un poco en el 46 %. | medio | imagen | queda cubierto por el prompt 1 |
| De noche hay un halo crema en el borde de la pila de monedas. | medio | código: `noche()` agranda la máscara 3 px, pero el trazo mide 5 a 6 | agrandar la máscara unos 6 a 8 px, solo sobre la tinta |
| Cuando la tapa salta, se corta contra el borde de la tarjeta: `.jar-hero` tiene `overflow:hidden`. | medio | CSS | más aire arriba; es movimiento, así que lo aprobás vos |
| Las esquinas de abajo cambian en 34, 46, 52 y 70 % (hasta 4,6 px en pantalla). | bajo | imagen | queda cubierto por el prompt 1 |
| Queda una rayita de 1 px bajo la tapa en todos los estados. Viene desde v7.36. | bajo | código: el corte en la fila 396 de `tarrito_v736.py` | cortar en la fila 400 a 402, o que la tapa se solape 1 a 2 px |
| La tapa que vuela lleva dos «patitas» del hombro del vidrio (unos 2 px). | bajo | imagen e integración | no repedir ahora (ver abajo) |
| De noche, el lleno deja el vidrio celeste de día, y al pasar del 74 % al lleno el tarrito «se prende». | bajo | criterio de v7.36 | lo decidís vos |
| Al final de la animación, el tarrito nuevo pasa de golpe a su nivel. El spec dice «se llena hasta lo que ya llevás». Además, la tapa se va arrastrada con el frasco. | bajo | código (`jarDemo`) | llenar nivel por nivel ya es lo que dice el spec. Mover `jar-out` a 1,500 ms o más es movimiento: lo aprobás vos |

### Prompts para repedir en ChatGPT

**Cómo pedirlos:**
- En ChatGPT, subí `arte/aprobadas/tarrito-v736/jar-empty-day.png` y usá «Editar» con el pincel de selección.
- Marcá solo el interior del vidrio, desde el fondo hasta un poco arriba de la altura que pedís. No toques el contorno, la tapa ni el reflejo.
- Adjuntá `jar-full-day.png` como segunda imagen.
- Pedí solo la versión de día. La noche la hace la herramienta.

**Cuando lleguen:**
- Van a `arte/aprobadas/tarrito-niveles/` como `recibida-*.png`. Sacá antes las viejas.
- Corré `python herramientas/tarrito_niveles.py`.
- Subí el caché y corré las pruebas.

**Qué valores pedir:** la recomendación sin tocar el spec son los 7 de hoy más 12 y 87, o sea 9 pedidos.
- Si preferís una serie pareja (12, 25, 37, 50, 62, 75, 87), son 7 pedidos, pero antes hay que cambiar el spec 6e9 G y lo aprobás vos.

**1. Los 7 niveles de hoy con línea fina.** Un pedido por valor, con la misma plantilla. Cambian `{X}` y la frase `{CARA}`:

| X | {CARA} (como en la imagen de hoy) |
|---|---|
| 24 | The whole face stays over empty glass. |
| 34 | The whole face stays over empty glass. |
| 46 | The top of the pile stops clearly BELOW the smile and never touches it. |
| 52 | The top coins just touch the lower edge of the smile; the smile is drawn ON TOP of those coins and stays exactly where it is in image 1. |
| 63 | The coins cover the smile; the nose stays completely over empty glass, just above the pile. |
| 70 | The coins cover the smile and the WHOLE nose; the sunglasses stay over empty glass. |
| 74 | The coins cover the smile and the whole nose and reach just below the sunglasses. |

```
Attached: image 1 = jar-empty-day.png, the approved empty jar. This is the BASE: edit it, do not redraw it. Image 2 = jar-full-day.png, only a reference for what the coins look like.

EDIT image 1. Add a pile of coins inside the glass so that the TOP of the pile sits at {X}% of the inside height of the glass, measured from the inside of the bottom up to the lower edge of the lid. {CARA}

Everything else must stay IDENTICAL to image 1, pixel for pixel:
- Same 1254x1254 canvas, same jar size and position, same lid (shape, colour, knob, slot).
- Same glass outline with the SAME THIN LINE WEIGHT as image 1 (about 6 px on this canvas). Do NOT thicken the outline anywhere: not the sides, not the shoulders, not the bottom, not the corners.
- Same silhouette: same width at the shoulders and the sides. Keep the rounded bottom corners and the bottom line exactly on top of image 1's: same curve, same height, not wider, not lower.
- Same white reflection stripe on the left, same flat apricot floor shadow.
- Same dark sunglasses, nose and smile, in exactly the same place and size, with the same thin stroke. The coins never push the face up or down.
- Where the coins reach the face, the sunglasses, nose and smile are drawn ON TOP of the coins, unchanged. The nose is either completely over coins or completely over empty glass, never cut in half by the top edge of the pile.

Coins: exactly like image 2. Same apricot colour, same thin outline, same size, same inner ring. A natural, slightly uneven pile (some flat, some tilted), no coin floating above the pile, none outside the glass.

FORMAT: PNG 1254x1254, transparent background with real alpha, day version only.
AVOID: thicker lines, a new drawing style, any change to the lid, the face or the reflection, text, currency symbols, sparkles, stray dots or specks, halos, frames, extra shadows.
```

**2. Nivel 12 %.** Es el que el spec ya da por faltante. Usá la misma plantilla con `{X}` = 12 y esta `{CARA}`:

```
Coins lie almost flat, two or three coins high, covering the whole bottom from wall to wall. The whole face and all the glass above the coins stay empty.
```

**3. Nivel 87 %.** También lo da por faltante el spec. Misma plantilla con `{X}` = 87 y esta `{CARA}`:

```
The coins cover the smile, the whole nose and the lower half of the sunglasses. A clear band of empty glass stays between the coins and the lid.
```

**Qué no repedir, y por qué:**
- **70 % solo por la nariz de noche.** Es código: en la imagen de día la moneda está bien. El prompt 1 igual lo rehace.
- **Tapa sola**, para las «patitas». Son unos 2 px durante 1,3 s, y cortar más abajo por la rayita las cambia. Se pide solo si quedan después del arreglo de código.
- **Lleno sin tapa.** Es un dibujo nuevo, y el spec 6e9 G dice «no se dibuja nada nuevo». Primero lo tenés que aprobar.
- **Halo, rayita bajo la tapa, tapa cortada, lleno de noche y salto final.** Son código o criterio. Repedir imágenes no los arregla.

## 4. Conclusión

No todo cierra:
- De los 15 arreglos, 12 cierran, A2 queda dudoso y B2 y B4 no cierran.
- A2 trajo 4 regresiones pequeñas (R1 es media) con una sola causa y un arreglo corto.
- El tarrito necesita repedir los 7 niveles con línea fina, pedir el 12 y el 87, y 3 arreglos de código sin decisión: la nariz del 70, el halo y la rayita bajo la tapa.

## Cómo llegué aquí

- **Qué supuse.**
  - El orden de los resultados es V1, V2, V3 y después el cazador.
  - Apliqué la regla de la tabla al pie de la letra. Por eso B5 «cierra» aunque el problema de V3 se reproduce. Lo dejé visible como N5 en vez de cambiar el veredicto.
- **Qué pesé más.**
  - Lo que se reproduce. Todo bug que venía de un solo revisor lo corrí yo antes de ponerlo (N3, N4, N5, N6, R4, Y1, Y2 y P1).
  - Separé regresión, nuevo y «ya estaba», porque cambia la urgencia.
  - Subí Y1 a media por la regla 10, aunque es ₡1.
- **Dónde tengo dudas.**
  - A2 en Safari: nadie lo probó, y lo del foco con Enter puede portarse distinto.
  - T1 solo se confirma en el iPhone.
  - Las frases `{CARA}` de 63, 70 y 74 las saqué de mirar la grilla actual, no de medirla.
  - Si ChatGPT respeta el grosor de línea es la apuesta grande del prompt 1. Ya falló una vez con la v1 descartada.
- **Sesgos posibles.**
  - Cuatro revisores buscando fallas empujan a ver problemas que a 190 px o con datos normales casi no se notan (N1, N2, la rayita, las patitas).
  - En sentido contrario, la regla 3 de 4 puede esconder un hallazgo cierto de un solo revisor, como el de B5.
- **Archivos.**
  - Este informe: `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/cierre/CIERRE.md`.
  - Mi verificación: `…/scratchpad/cierre/verif.py`.
  - Las capturas del tarrito: `…/scratchpad/cierre/tarrito-*.png`.
