# Tanda 1 · «Armá tu plan» en «Vidrio con crema» · medidas

Maqueta sobre la 7.114. Base: el orden de `armar10.js` + `vidrio-accesos.css` + `vidrio-titulo-hojas.css` (después de `vidrio-encabezado-390.css`, como pidió el hilo de diseño). Mi capa: `arma-tu-plan.css` + `arma-tu-plan.js`. Una sola versión (ver «Paso 4»).

## Qué hace la capa

- **Franja.** «‹ Atrás», el rótulo del paso («PASO 1 DE 4 · TUS DEUDAS»: 12/600, en mayúsculas, el mismo rótulo de las pestañas), la pregunta (28/400) y la frase que le sigue (15/500) van en blanco sobre el índigo. El resplandor se funde a crema bajo la frase. El JS **no mueve nodos**: solo pone clases y la altura del resplandor. Una primera versión los movía y eso le quitaba el foco al campo «Lo de más» del paso 5: la app lo cerraba solo. `medir.js` lo vio (falló el «no se pierde nada»). Ahora el orden que se ve lo pone `order` de flex.
- **Resplandor.** Se funde en 32 px, no en 96 como en las pestañas. En las pestañas lo primero bajo la franja es un bloque opaco. Acá suele ser un rótulo suelto («Tipo», «Monto (₡)»), y con 96 px daba 3,33:1 a 360 px (`contraste8.py`).
- **Formulario.** Rótulos 15/600. Campos de 52 px, radio 12, borde 1,5 `--cr-field`, fondo `--cr-block`. Al enfocar, borde índigo. Pistas 13 en tinta suave. Error (#wErr) 15/500 en `--cr-red`, sin caja. «Tipo» con la opción elegida en celeste e índigo, radio 12.
- **Botones.** Uno solo en albaricoque por paso, píldora de 56. Lo segundo («Ya anoté todas», «Ahora no», «Cancelar») va en índigo sin relleno. Las acciones chicas («Nada por ahora», «Usar …», «Llenar…») van en píldora con borde índigo, 44 de alto. Cuando el plan no termina en el paso 5, «Usar …» es la única acción y lleva el albaricoque (tabla en «Plan que no termina»).
- **Bloques.** Son los de las pestañas en «Vidrio» (opacos, radio 24, línea interior): «Ya anotaste», la cajita del paso 2, el resultado de los pasos 2 y 3, y en el paso 5 las dos cifras de arriba, el recibo y las filas de cada deuda. «Empezás por», «… queda en cero …» y «Ahorro al mes» van sin caja: pasan de 7 cajas a 4.
- **Deuda que se edita.** Lleva contorno índigo y no relleno: con relleno celeste, «Quitar» de noche daba 3,96:1. Los nombres de lo anotado bajan de renglón entre palabras. La 7.114 los cortaba con «…»: con 6 deudas a 320 px se cortaban 5 de 6 y se encimaban con «Quitar» (lo vio `falla-cortado.css`).
- **Hoja «¿Cuál me conviene?».** El título lo pone `vidrio-titulo-hojas.css` (sin regla mía). Mi capa pone «Empezás por» en 13, el nombre en 28/700 (antes 30,4–41,6 según el ancho), las explicaciones en 15 y «Entendido» en albaricoque.
- **Entradas.** La fila «Armá tu plan» de Hoy y «Revisar mi plan paso a paso» de Deudas ya son de la base aprobada. Esta capa no las toca. Se capturan y se miden.

## Qué se mueve o cambia de forma (de dónde a dónde)

Corrige la versión de la ronda 1, que decía que solo se movía la cajita del paso 2. Eso estaba mal: el dibujo del paso 0 también cambia de lugar, y varias cosas cambian de forma. Todo sale de `formas.js` → `datos/formas.json`: 31 estados, a 390 y 320 de día, en la 7.114 y en la maqueta. Medí letra, peso, mayúsculas, color, fondo, borde, radio y caja de cada pieza. Las cifras son de 390 salvo donde se dice.

### De lugar

| Qué | 7.114 | Maqueta |
|---|---|---|
| Dibujo del paso 0 (tarjetas) | **encima** del título: dibujo en y 95, título en y 392 (320: 87 y 339) | **debajo** del título y de la frase: título en y 96, dibujo en y 192 (320: 96 y 196). Mismo tamaño, 340 × 255 (320: pasa de 280 × 210 a 288 × 216, porque el margen baja de 20 a 16) |
| Rótulo del paso, pregunta y frase (todos los pasos) | sobre crema, debajo de «‹ Atrás» (rótulo en y 364 en el paso 0) | en la franja índigo, arriba (rótulo en y 72, pregunta en y 96) |
| Cajita «Tus pagos / Tu mínimo … ya está contado» (paso 2) | entre el rótulo del paso y la pregunta | debajo de la franja, lo primero de la crema (solo a la vista; el lector y el teclado siguen el orden de la 7.114) |
| «Si salís antes, no se cambia nada.» (paso 0) | y 516, encima de los botones | y 503, encima de los botones (mismo orden; cambia de tamaño, ver abajo) |

Nada más cambia de orden.

### De forma: cajas

| Qué | 7.114 | Maqueta |
|---|---|---|
| «Empezás por …» (paso 5) | caja crema, borde 1 #D3CEC4, radio 14, 350 × 73 | **sin caja**: fila de texto, 350 × 46 |
| «… queda en cero en …» (paso 5) | caja, 350 × 70 | **sin caja**, 350 × 48 |
| «Ahorro al mes» (paso 5) | caja, 350 × 73 | **sin caja**: fila con raya arriba (1 px #DDD6C8), 350 × 37 |
| Las dos cifras de arriba, el recibo y «Este mes» (paso 5) | cajas con borde 1, radio 14 | bloques de vidrio opacos, sin borde, radio 24 (cifras de 170 × 95 a 169 × 102) |
| «Ya anotaste» (paso 1) | caja con borde, radio 14 | bloque de vidrio, radio 24 |
| Cajita del paso 2 | sin caja | bloque de vidrio, radio 24 |
| Resultado de los pasos 2 y 3 (`.result`) | **celeste** #DBE5F1, borde 1 #ABBBD2, radio 16 | **blanco crema** #FBF8F3, sin borde, radio 24 |
| Deuda que se edita (`.wz-item`) | relleno **celeste** #DBE5F1, radio 10 | sin relleno, contorno índigo de 1,5 px |
| Fila «¿Cuál me conviene? ›» (paso 4) | sin raya, 44 de alto | raya arriba de 1 px, 53 de alto |
| Filas del recibo (paso 5) | sin raya | raya entre filas |

### De forma: botones

| Qué | 7.114 | Maqueta |
|---|---|---|
| Botón principal de cada paso | índigo relleno, radio 13, 52 de alto | albaricoque #F1B38C, píldora, 56 de alto, 17/700 |
| «Ahora no», «Ya anoté todas», «Cancelar» | fondo **celeste** #DBE5F1, 52, radio 13 | **sin fondo**, texto índigo, píldora, 52 |
| «Nada por ahora», «Usar ₡…» | índigo relleno, 133 × 44, 17/600 | **sin fondo**, borde índigo de 1, píldora, 133 × 44, 15/600 |
| «Cambiar» del recibo (paso 5) | píldora **celeste**, 76 × 26, 14/650 | **sin fondo**, enlace índigo, 78 × 44, 15/600 |
| Segundo camino del paso 4 («Por Tarjeta BCR») | fondo celeste, 52 | sin fondo, borde índigo de 1, 56 (mismo alto que el primero) |
| «Tipo» (Tarjeta / Préstamo / Compra a cuotas) | fondo gris #ECE7DD. La elegida va en crema con borde 1 e índigo 17/600. 116 × 69 | fondo blanco con borde 1. La elegida va en **celeste** #DBE5F1 sin borde, índigo 15/700. 111 × 56, radio 9 → 12 |

### De forma: mayúsculas

Medí todo texto que se ve con `text-transform: uppercase`. En la 7.114 no hay ninguno. En la maqueta hay siete, y son todos:
- los rótulos de paso: «ARMÁ TU PLAN» (paso 0), «PASO 1 DE 4 · TUS DEUDAS», «PASO 2 DE 4 · TU PAGO AL MES», «PASO 3 DE 4 · AHORRO DE EMERGENCIA», «PASO 4 DE 4 · CÓMO PAGAR» (14/650 gris → 12/600 en la franja);
- en el paso 5, «TU PLAN» y «ESTE MES» (`.wz-lbl`, 13/650 → 12/600).

Los rótulos de los campos («Nombre», «Monto (₡)», «Tipo»…) **no** pasan a mayúsculas: van como están escritos, 17/550 → 15/600.

### De forma: tamaños de letra (7.114 → maqueta)

| Qué | 7.114 | Maqueta |
|---|---|---|
| Pistas bajo los campos (`p.hint`: «Aparece como «saldo actual»…», «El mínimo que te piden este mes.», «Usamos 36.48%…», «Seguros o cargos…», «Tocá una para editarla.», «Podés cambiarlo en Deudas.», «Si salís antes…», 13 frases) | 17/400 tinta #252B3A | **13**/400 tinta suave #53596A |
| «¿Dónde la encuentro?» abierto (`.wz-help .hint`) | 17/400 tinta | **13**/400 tinta suave |
| «¿Dónde la encuentro?» (el toque) | 17/600 | 15/600 |
| Rótulos de los campos | 17/550 | 15/600 |
| «No la sé» | 17/500 | 17/400 |
| Frase bajo la pregunta (`.lead` y el `p.hint` que sigue a la pregunta) | 17/400 tinta | 15/500 blanco, en la franja |
| Pregunta (h1) | 29,6–34,4/700 | 28/400 |
| Error (#wErr) | 17/400 | 15/500 |
| Resultado de los pasos 2 y 3 (`.result p`) | 17 | 15 |
| «Este mes pagás …» (`p.body` del paso 2) | 17 | 15 |
| «al mes, ya está contado» (cajita del paso 2) | 14 | 13 |
| Cifra de la cajita del paso 2 | 18–22/700 | 20/700 |
| Rótulo de la cajita del paso 2 | 14/650 | 13/400 |
| «mínimo», «cuota», «con esto queda en cero» (filas del paso 5) | 14 | 13 |
| «Quitar» | 17/600 | 15/600 |
| Filas del recibo (`.brk-row`) | 17 | 15 |
| «Ahorro al mes» y «… queda en cero en …» (`.wz-k`) | **13** tinta suave | **15** tinta (suben: dejan de ser la etiqueta de una caja y pasan a ser la frase de la fila) |
| Hoja: «Empezás por» / nombre / explicación | 14/650 · 30,4/700 · 17 | 13/400 · 28/700 · 15 |

## Plan que no termina: cuál es el botón principal (medido, sin cambios)

No lo cambié. Medido con `formas.js` (alto × ancho, fondo, borde, radio, letra):

| Estado y ancho | Botón | 7.114 | Maqueta |
|---|---|---|---|
| p2-no-termina, 390 | «Usar ₡7,000» | 133 × 44, índigo relleno #304DB5, sin borde, radio 13, 17/600 | 133 × 44, sin fondo, borde índigo de 1, píldora, 15/600 |
| p2-no-termina, 390 | «Siguiente» | 350 × 52, índigo relleno, sin borde, radio 13, 17/600 | 350 × 56, **albaricoque** #F1B38C, píldora, 17/700 |
| p2-no-termina, 320 | «Usar ₡7,000» / «Siguiente» | 133 × 44 y 280 × 52, los dos índigo relleno | 133 × 44 con borde / 288 × 56 albaricoque |
| p5-no-termina, 390 | «Usar ₡7,000» (único botón) | 133 × 44, índigo relleno, radio 13, 17/600 | 310 × 56, **albaricoque**, píldora, 17/700 |
| p5-no-termina, 320 | «Usar ₡7,000» (único botón) | 133 × 44, índigo relleno | 256 × 56, albaricoque |

Lectura:
- En la 7.114, en el paso 2, los dos botones van con el mismo relleno índigo. Ninguno es «el» principal por color; «Siguiente» es el más grande.
- En la maqueta, en el paso 2, el principal es «Siguiente» y «Usar» pasa a acción chica con borde.
- En el paso 5 hay un solo botón en los dos. La maqueta lo hace principal: ancho del bloque y albaricoque.

Si se quiere que en el paso 2 «Usar ₡7,000» sea el principal (el plan no termina sin él), es una decisión; no la tomé.

## Paso 4 con el otro camino (estados nuevos)

- **p5-otro-camino** (tocar «Por Tarjeta BCR»): «Tu plan» dice «Empezás por Tarjeta BCR» y «Tarjeta BCR queda en cero en mayo de 2027». Las cifras de arriba no cambian: «Al mes ₡260,000 · 3 deudas» y «Terminás mar. 2028 · en 16 meses». Es igual en la 7.114 y en la maqueta.
- **p4-otro-camino-atras** (elegir BCR y volver con «‹ Atrás»): el albaricoque sigue en **«Por Tarjeta de tienda»**, el sugerido. «Por Tarjeta BCR», que es el elegido, queda con borde. Es lo mismo que hace la 7.114: ahí el relleno índigo también se queda en el primero (`formas.json`, 390 y 320). La capa solo pinta el botón que la app ya marca como principal. Ojo: el spec (6l S, D5) dice «el sugerido (o el tuyo) relleno», y la 7.114 no rellena el tuyo al volver. Lo anoto como duda de la base; no lo cambié.

## Pruebas (cada cifra sale de un script)

| Prueba | Resultado |
|---|---|
| `medir.js`: 31 estados × 9 anchos × día y noche | **540 de 558 pasan** (`python3 resumen.py` sobre `datos/medir-*.json`). Las 18 que fallan son todas «¿Cuál me conviene?»: `faltan: dibujo: img` (la calculadora, que la base v8 esconde en las hojas). No la puse en permitidos (ver «Pérdida»). Los 6 estados nuevos (108 casos) pasan todos. Se llega a cada uno con toques reales: «Compra a cuotas» vacía y llena (Refrigeradora a cuotas, 45000, 10, 5), «No la sé» marcada, «¿Dónde la encuentro?» abierto, el otro camino en el paso 5, y el paso 4 al volver. |
| Fuera, cortado o encimado (`revisar5.js`) y ancho del documento | 0 en los 558. Filtro: `cortado` no cuenta `.sr` (texto solo para lector de pantalla, recortado a 1 px por la 7.114). |
| Zonas de toque ≥ 44 × 44 | 0 debajo |
| Filas de dos campos alineadas abajo y del mismo alto | 0 diferencias. **Cambió la prueba en esta ronda.** Antes suponía que todos los campos de `.two` eran una sola fila. «Compra a cuotas» tiene 3 campos y el 3.º («Día que toca pagar») queda solo en su renglón, igual que en la 7.114 (capturas de los dos). Con la prueba vieja fallaban los 36 casos de cuotas («abajo 648/648/740»). Ahora mide por renglón: las celdas que se ven, de 2 en 2. Con `falla.css` sigue fallando: `fila 1: abajo 860/860 alto 52/44` (`datos/log-cob2-falla.txt`). |
| Las reglas `#sheet.atp-hoja` (las de las 23:16Z) no alcanzan los pasos | `formas.js` cuenta lo que esas 4 reglas tocan y se ve: **0** en los 28 estados de pasos (390 y 320, antes y maqueta), **5** solo con la hoja «¿Cuál me conviene?» abierta. No hay copia vieja del CSS para un `diff`; las 4 reglas empiezan todas con `#sheet.atp-hoja`, y la clase solo se pone cuando la hoja abierta tiene `[data-action=close]`. No toqué `arma-tu-plan.css` ni `.js` en esta ronda. |
| Alturas de los campos | 1.134 campos medidos, todos de 52 px. El de «Lo de más» del recibo (44) no cuenta: es parte de una fila, como en la 7.114. |
| Campos sueltos de borde a borde (margen 20, y 16 bajo 360) | 0 fuera |
| Un solo albaricoque por paso | 1 en cada uno de los 522 casos de pasos (504 + la hoja) |
| Borde del campo enfocado contra el fondo | de 6,54 a 9,9:1 (54 casos) |
| «No se pierde nada» (`textos-lib.js`, con dibujos) | Pasos: lista de permitidos vacía. Entradas: 3 renglones permitidos, que son de la base aprobada (fila 6, el «?»): `txt: ›`, y el nombre de la fila con flecha y sin flecha. |
| Contraste del peor píxel (`contraste8.py`, fotos con el texto transparente, como `prueba9.js`) | Pasos: 0 textos bajo el mínimo en 414 capturas. El peor de día es «›» a 4,89:1 (paso 4, 320). El peor de noche es «Quitar» a 5,19:1 (320). La hoja da 7,79:1 o más. Estados nuevos (`datos/contraste-cob.txt`): 0 textos bajo el mínimo en 108 capturas. El peor de día es «›» a 4,89:1 (paso 4 al volver, igual que el paso 4). El peor de noche es «Por Tarjeta BCR» a 6,15:1 (320). |
| Errores de consola | 0 (`armar.js` y `medir.js`) |

**Contraste de las entradas, no comprobado como mío.** En 22 de 36 capturas de Hoy y Deudas hay texto que no pasa. Casi seguro es texto que en la foto de página entera queda debajo de la barra de pestañas fija («Préstamo Coopenae» sobre #304DB5, que es la pestaña activa). Esas pantallas son de la base aprobada y esta capa no les cambia nada.

### Ver fallar cada prueba (`falla.css` y `falla-cortado.css`, 390 de día; `datos/log-falla.txt`, `datos/contraste-falla.txt`)

Las 4 de 4 fallaron. Lo que imprimió:
- fuera: `wz-list atp-c1 20→410`, `el documento mide 410 de ancho`
- fila de dos: `abajo 860/860 alto 52/44`; alturas: `{"44":1,"52":4}`
- borde a borde: `#wName … 20→335 (margen 20)`
- albaricoque: `×2: wiz-add «Guardar y agregar otra» ; wiz-next «Ya anoté todas»`
- foco: `{"borde":"rgb(246, 241, 231)","fondo":"#F6F1E7","ratio":1}`
- toque: `wiz-more5 «Cambiar» 78×24`
- no se pierde nada: `faltan: txt: ¿Dónde la encuentro? ; txt: En el estado de cuenta…`
- cortado y encimado (`falla-cortado.css`, la regla de la 7.114, 320): `cortado: SPAN 285>198 …`, `encimado: Préstamo Coopenae · ₡2,40 ✕ Quitar …`
- contraste: `«Tarjeta: pago mínimo…» 1.36`, `«Podés cambiarlo en Deudas» 1.56`

## Competencia (a tamaños · b rellenos · c negritas o color · d acciones · e mayor ÷ la que sigue), de día, en todo el paso

Sale de `armar.js` (`datos/armar.json`, `python3 resumen.py`). A 440 y a 320 da igual, salvo donde se dice.

| Estado | 7.114 | Maqueta |
|---|---|---|
| Paso 0 | 3·3·4·2·2,02 | 5·2·3·2·1,65 |
| Paso 1 (sin deudas) | 3·2·7·13·1,74 | 5·2·12·13·1,65 |
| Paso 1 (6 deudas) | 3·2·13·25·1,74 | 5·2·18·25·1,65 |
| Paso 2 | 4·3·7·4·1,35 | 6·1·6·4·1,40 |
| Paso 3 | 3·2·4·3·1,74 | 4·1·4·3·1,65 |
| Paso 4 | 4·2·7·4·1,35 | 5·1·5·4·1,40 |
| Hoja «¿Cuál me conviene?» | 4·2·6·1·1,38 | 440: 5·1·5·1·1,27 · 320: 4·1·5·1·1,65 |
| Paso 5 | 5·2·17·6·1,74 | 6·1·9·6·1,40 |

Lectura:
- Bajan los rellenos y las negritas o color.
- Suben los tamaños distintos, 3–5 → 4–6. La 7.114 usa pocos tamaños, pero fuera de la escala (rem). La maqueta usa solo tamaños de la escala: 28, 22 (título de hoja), 20, 17, 15, 13 y 12.
- El dato que manda en cada paso es la pregunta (28). La razón e queda en 1,40–1,65, contra 1,35–2,02 en la 7.114.
- Tamaños fuera de escala en todo lo medido: solo en las entradas, que son de la base (66 y 58 del total de Deudas encogido, 16 de Hoy y Deudas).

## Pérdida (no decidida)

- **El dibujo de «¿Cuál me conviene?» (calculadora).** La base v8 lo esconde en todas las hojas (`#sheet .card-art{display:none}` de `corredor.css`). Yo lo dejaría arriba a la derecha, al lado del título, a su tamaño de la 7.114 (96 × 72), igual que el recibo del gasto del año en `vidrio-hojas.css`. No lo armé.
- La pedida decía «dominó» y «calculadora». En la 7.114 el paso 4 abre una sola hoja, «¿Cuál me conviene?», con la calculadora. No encontré el dominó en Armá tu plan (`art('…')` no lo usa en ningún lado del archivo).

## Dudas

1. **La hoja «¿Cuál me conviene?» sube de abajo; no es de pantalla completa.** No está en `PANT`. La pedida decía «de pantalla completa». No la cambié: cambiar qué es hoja y qué es pantalla está fuera de las maquetas (pase 4b). De las reglas 7 a 10 se aplican el fondo «brillo suave», la hoja oscura de día y el título 22/17 (archivo común). La 10 no aplica: no hay colores de deudas.
2. **Paso 4: una sola versión.** El spec (6l S, D5) fija dos botones del mismo tamaño que nombran cada camino, con el sugerido (o el tuyo) relleno. Otra forma (dos tarjetas con explicación, o filas sin albaricoque) necesitaría texto nuevo o cambiar esa decisión. La maqueta deja el primero en albaricoque y el otro con borde índigo, del mismo alto.
3. El resplandor se funde en 32 px en Armá tu plan y en 96 en las pestañas. Es una diferencia con la regla de la ronda 5, hecha por el contraste del rótulo suelto. Si se prefiere 96, el primer elemento de cada paso tendría que ser un bloque.

## No comprobado

- **iPhone y Safari: nada.** No comprobado en iPhone: el teclado del iPhone (no se puede simular), el gesto de atrás y el desenfoque. Lo único que la maqueta suma con riesgo en Safari es `order` en flex. `:has()` no lo uso.
- La animación de los pasos que se deslizan no se toca (la sección conserva `data-dir`), pero no medí el resplandor durante el deslizamiento: el JS lo recalcula después de dibujar.
- Las capturas de página entera ponen las barras fijas donde estaba la ventana al capturar.
- `p5-no-termina` se arma poniendo `wiz.more = 0` y llamando a `render()`. Es lo mismo que escribir 0 en «Cambiar» del paso 5, pero no se recorre con los dedos. Los demás estados van por botones y campos reales.

## Archivos

`arma-tu-plan.css`, `arma-tu-plan.js` (la maqueta) · `comun.js` (estados y carga) · `armar.js` (`capturas/`, 1.116 PNG: 31 estados × 9 anchos × 2 temas × antes/después; `datos/armar.json`) · `medir.js` (`datos/medir-*.json`; fotos de contraste en `tmp-contraste/`) · `lado.js` (`lado/`: 12 cambios, `-antes.png`, `-despues.png` y `.json` con la caja en px de CSS) · `falla.css`, `falla-cortado.css` · `formas.js` (`datos/formas.json`: forma y caja de cada pieza, antes y maqueta, 390 y 320) · `cobertura.sh`, `cobertura2.sh` (ronda de cobertura) · `todo.sh`, `parcial.sh` (correr todo en paralelo con un servidor) · `resumen.py` · `explorar.js` y `explorar/` (borradores de mirar; no son entrega) · `tmp-chk/`, `tmp-falla/` (fotos de comprobación).
