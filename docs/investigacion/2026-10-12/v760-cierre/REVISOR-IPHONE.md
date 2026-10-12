# Revisor iPhone · v7.60, segunda tanda (D1, D2, D3, R3)

Punta `b4fff4e` (proto/v760) contra la base `46d8af1`, y en el caso 4 también la v7.59.1 publicada (`origin/beta-prueba`, d525276).
Copias en `iph/nueva`, `iph/vieja`, `iph/publicada`. No toqué código, ni el spec, ni el repo, ni el worktree. Corrí un solo navegador a la vez.

**Límite:** esto es Chromium 141 con tamaño, toque y agente de iPhone. **No es Safari.** La letra, los campos de fecha y los menús de iOS se ven un poco distinto. Si una captura del iPhone de Wilmer dice otra cosa, manda la captura.

No comprobado en: iPhone, Safari, visor de claude.ai. Tampoco en WebKit de Playwright.

---

## Resumen

| # | Qué | Dónde | Gravedad | ¿De esta tanda? |
|---|---|---|---|---|
| 1 | El marco del recorrido parte «Primero Tarjeta, la más pequeña.» y la tarjeta del consejo tapa el resto | Deudas, recorrido paso 1, 360 y 390, día y noche | importante (se ve feo en la primera vez de Deudas) | **viene de antes** (igual en 46d8af1 y en v7.59.1) |
| 1b | Mismo patrón: la raya cruza «…una sola deuda a la vez.» (paso 2), y en Progreso asoma medio «0 h» | Deudas paso 2; Progreso paso 1 | menor | viene de antes |
| 1c | Con solo cuotas (D1), «Tus compras a cuotas no cobran…» asoma a medias entre el marco y la tarjeta | Deudas, recorrido «1 de 1», 360 y 390 | menor | cambia de forma con D1 (antes era el caso 1) |
| 2 | Paso 5 con solo cuotas: el recibo queda a 4 px del título «Así arrancás» (antes había 20 px) | Armá tu plan paso 5, 320/360/390, día y noche, ES y EN | menor, de gusto | **sí, lo trae D1** |
| 3 | `margenestest.py` y `botonestest.py` dicen medir Armá tu plan 0–5, pero su «wiz:5» es el paso 4 | las dos pruebas | importante para las pruebas | viene de antes |
| — | D1 y D2: nada fuera de pantalla, márgenes de 20 px, pie de pestañas sin tapar, botones de borde a borde, sin errores de consola | Deudas, Tu plan, paso 5, Cambiar mi pago, ¿Y si…? | ok | — |

Ninguno de los hallazgos rompe una regla escrita de «Diseño» de CLAUDE.md (filas de dos campos, nada fuera de pantalla a 390/360/320, claro y oscuro). El 1 es un defecto visible: «texto que se monta» y «algo tapado». El 2 es de gusto. Todos los arreglos son cambios visuales: regla 1, primero el spec y el visto bueno de Wilmer.

---

## Casos 1 y 2 · D1 y D2 en Deudas, Tu plan y Armá tu plan paso 5

Datos: Ropa ₡60,000, cuota ₡20,000 (día 5) y Tele ₡100,000, cuota ₡50,000 (día 20). Pago ₡100,000 y ₡70,000. Para D2, Préstamo al 0 % de ₡500,000 con cuota ₡25,000 (el pedido no daba la cuota; usé la de v760b.py), pago ₡100,000 y ₡95,000. Reloj fijo: 3 oct 2026. 320×568, 360×780 y 390×844, día y noche, español; inglés solo a 320. Script: `iph/scripts/casos.py`, datos en `fotos/casos/*-casos.json`.

**Textos que se ven (390, día; iguales en todos los tamaños y temas):**

| Caso | Base 46d8af1 | Punta b4fff4e |
|---|---|---|
| Solo cuotas, ₡100,000 · Tu plan | «Pagás ₡100,000 al mes: ₡30,000 más que tus pagos.» + «Primero Ropa, la más pequeña. Queda en cero en unos 3 meses.» | solo «Pagás ₡100,000 al mes: ₡30,000 más que tus pagos.» |
| Solo cuotas, ₡70,000 · Tu plan | «…justo lo necesario. Si algún mes podés pagar más, vas a terminar antes.» + «Primero Ropa…» | «Pagás ₡70,000 al mes: justo lo necesario.» |
| Solo cuotas · paso 5 | «Tu plan empieza por Ropa» y «…Ahí los ₡50,000 que le pagabas pasan a Ropa.» | sin las dos; queda «Tele queda en cero en 2 meses (noviembre de 2026).» |
| Préstamo 0 % + cuotas · Tu plan | «Primero Préstamo, la más pequeña. Ninguna cobra intereses.» | «Primero Préstamo. Ninguna cobra intereses.» |
| EN, préstamo 0 % | — | «First Préstamo. None charge interest.» |

**Medidas** (las 24 combinaciones de cada versión y las 8 en inglés):
- Ancho de página = ancho de pantalla (320, 360, 390). Ningún elemento fuera.
- Texto más cerca del borde: 20 px a la izquierda y 20 px a la derecha, en todo.
- Pie de pestañas: al bajar hasta el final, lo último de Deudas queda 50 px por encima de las pestañas. En el paso 5 (sin pestañas), lo último queda 112 px sobre el borde de abajo. Nada tapado.
- «Empezar mi plan»: 0 px de cada margen, 52 px de alto.
- Errores de consola: ninguno.
- Medidas de `botonestest` y `margenestest` aplicadas a estos casos (`scripts/extra.py`): nada fuera, nada cortado. Hojas a 22 px por lado; los 36 campos medidos son de 48 px. La única marca de «columnas» son los chips de ¿Y si…? («Me entra más», «Gasto sorpresa», «Sin ingreso»), que fluyen en dos o tres renglones. Son chips, no una columna de botones iguales: no es defecto.
- Espacios entre bloques de la tarjeta Tu plan: con solo cuotas, `#planHead` → «Tus compras a cuotas…» = 8 px, el mismo que había entre «Primero…» y esa frase. Bien.
- D2 a 320, de noche: «Primero Préstamo. Ninguna cobra intereses.» en 2 renglones. Antes eran 3. Bien.

### Hallazgo 2 · Paso 5 con solo cuotas: el recibo pegado al título (lo trae D1)
- **Pantalla:** Armá tu plan, paso 5 «Así arrancás», con solo compras a cuotas.
- **Tamaño y tema:** 320, 360 y 390, día y noche, español e inglés.
- **Qué pasa:** el título termina y 4 px después empieza «Tus pagos ₡70,000». En la base, el título iba a 4 px de «Tu plan empieza por Ropa» y esa frase a 20 px del recibo. En los otros pasos el título lleva una frase debajo a 4 px (pasos 1 y 3) o a 8 px (paso 2), nunca un bloque de cuentas pegado.
- **Causa:** `app/index.html` línea 2510. `${wizCuoOnly(W)?'':`<p class="lead wz-starts">…`}` quita el párrafo y su espacio de 20 px se va con él.
- **Arreglo mínimo que propongo:** `.wiz .onb-q+#wSum{margin-top:20px}`. Lo probé inyectado en el navegador, sin tocar código: el hueco pasa de 4 a 20 px a 320, 360 y 390. Con una tarjeta o un préstamo no aplica, porque ahí el título va seguido de `.wz-starts`.
- **Fotos:** `fotos/clave/d1-paso5-base-vs-nueva-390-dia.png`, `d1-paso5-base-vs-nueva-320-noche.png`, `propuesta-paso5-antes-y-con-css.png`.
- **Error o gusto:** gusto. Pero es un cambio que se ve y que Wilmer no ha visto: conviene enseñárselo con la foto.

---

## Caso 3 · margenestest.py y botonestest.py contra la punta

**margenestest.py** (`SHOTS`, salida `iph/margenes-nueva.txt`): rc=0 y 248 vistas leídas una por una.
- 0 con algo fuera de pantalla, 0 con campos o botones que no van de borde a borde, 0 filas de dos campos disparejas.
- Márgenes: pantalla 20/20 (8 vistas), hojas 22/22 (184), Armá tu plan 0/0 (48; ahí la prueba solo mide el margen).
- Los 304 campos medidos son de 48 px. Errores de consola: ninguno.
- La base da exactamente lo mismo (`iph/margenes-vieja.txt`).

**botonestest.py** (salida `iph/botones-nueva.txt`): rc=0. Ninguna vista con botones fuera, cortados ni en columna sin calzar, a 320/360/390, día y noche. Las 6 listas de errores están vacías.

**Capturas de noche** (120: SE, 14, ProMax y mini320). Las comparé por píxel con las de la base: 112 son idénticas. Las otras 8 son de dos hojas y cambian por el momento de la captura:
- «Lo que debés, deuda por deuda»: el anillo está a media animación.
- «Tu respaldo»: el aviso «Logro nuevo: Tu plan armado» se está desvaneciendo.

Además las miré en hojas de contacto (`fotos/contacto/hoja00…09.png`, los 4 iPhones lado a lado). Las filas de dos campos están parejas aunque la etiqueta se parta («Pago mínimo al mes», «Mes en que se paga»). No vi nada nuevo. Detalles que vienen de antes:
- El aviso «Logro nuevo: Tu plan armado» tapa el selector de idioma y el «Guardar» del salario en dos capturas. Es el logro que salta al cargar los datos de ejemplo: es más de la prueba que de la app.
- La pastilla «Más abajo» va sobre el texto del paso 0 a SE y 320. Es por diseño.
- En «Más», a ProMax, «al 51,5 / %» deja el «%» solo en el renglón (lo de «36 %», pendiente en O10).

### Hallazgo 3 · Las dos pruebas nunca llegan al paso 5 (viene de antes)
- **Qué pasa:** en las dos, «wiz:5» es `wizOpen()` y 5 veces `wizNext()`. Medido: `wiz.step` da 4 y el título es «Tu plan empieza por Tarjeta BAC». Las capturas de `wiz_4` y `wiz_5` son iguales por píxel en los 4 iPhones. El paso 5 («Así arrancás»), que es el que cambia D1, no lo mide ninguna de las dos. Tampoco usan solo cuotas (usan `sample()`), y `botonestest` no abre ¿Y si…?.
- **Causa:** `pruebas/margenestest.py` y `pruebas/botonestest.py`, en la lista de vistas `wiz:%d`. `wizNext()` no pasa del paso 4 sin elegir camino.
- **Arreglo mínimo:** desde el paso 4, tocar `[data-action=wiz-choose]` para llegar al 5, y comprobar que `wiz.step===5` antes de medir. Sumar un estado de solo cuotas y la hoja `shWhatIf('extra')`. Mi corrida propia cubre el paso 5 con sus mismas medidas; ahí da 0 problemas.

---

## Caso 4 · Recorrido de Deudas, paso 1 («Tu plan»), dos deudas, 390, día

Datos: Tarjeta ₡300,000 al 36 %, mínimo ₡15,000; Préstamo ₡1,000,000 al 18 %, cuota ₡40,000; pago ₡100,000. Abrí el recorrido de verdad: consejos de Deudas sin ver y toque en la pestaña. Medí con el marco quieto (dos lecturas iguales, 600 ms aparte), con y sin reducir movimiento. Script: `iph/scripts/tour.py`.

### Hallazgo 1 · El marco y la tarjeta parten «Primero Tarjeta, la más pequeña.» — **viene de antes**
**Lo mismo, al décimo de píxel, en la punta b4fff4e, en la base 46d8af1 y en la v7.59.1 publicada.** También de noche y con movimiento.

El renglón (caja de texto de 20 px, de y=343,7 a 363,7) queda así a 390:

| Parte del renglón | px |
|---|---|
| Limpio, dentro del marco | 3,3 |
| Debajo de la raya del marco (3 px) | 3,0 |
| En la franja oscura entre el marco y la tarjeta | 10,0 |
| Debajo de la tarjeta del consejo | 3,7 |

Fuera del marco quedan 13,7 de 20 px (68 %). Tapados del todo, entre la raya y la tarjeta, 6,7 px (34 %): las colas de «j», «q» y «ñ» y el pie de las letras. La raya cruza las letras a 3,3 px de su borde de arriba.

- **360:** igual (3 / 3 / 10 / 4 px).
- **320:** no pasa así. La cajita no cabe, el marco se corta entre dos filas adentro (spec 6l G, `tourCut`) y «Primero…» queda entero bajo la tarjeta. El renglón que asoma, «₡45,000 más que tus pagos…», queda entero en la franja de 17 px; solo 2,8 px de su caja (las colas) caen bajo la tarjeta.

**Causa:**
- `app/index.html` línea 1869: el paso 1 ilumina `#planHead`.
- Línea 1911: `TP=9`, el marco se abre 9 px por fuera de lo iluminado, y `TG=10`, la tarjeta va 10 px más abajo.
- Línea 1705: `<p class="body" id="planOrder">` empieza a **0 px** de `#planHead`, así que la raya cae dentro de su primer renglón.
- `tourCut` (línea 1897) ya pone la raya en el hueco entre filas, pero solo cuando lo iluminado no cabe. Con lo que sí cabe, nadie mira el renglón vecino.

En la base son las líneas 1867/1909/1703 y en la publicada 1857/1899/1693: mismo código.

**Mismo patrón en otros pasos** (`scripts/tourscan.py`, todos los pasos de las 4 pestañas a 320/360/390, con dos deudas y con datos de ejemplo):
- **Deudas, paso 2** «A cuál le toca primero»: la raya de arriba cruza «…una sola deuda a la vez.». De su caja de 20 px, 16,2 px quedan sobre la mitad de la raya y 3,8 px debajo. Pasa a 320, 360 y 390. Foto: `c4-mismo-patron-deudas-paso2-390.png`.
- **Progreso, paso 1** «Tu tarrito»: el número grande de horas («0 h», «58 h»; caja de 41 px) asoma entre el marco y la tarjeta. La raya cae a 2,5 px del borde de arriba de su caja y la tarjeta a 14 px. Foto: `c4-mismo-patron-progreso-paso1-390.png`.
- **Con solo cuotas (D1):** Deudas queda en «1 de 1». La raya ya no cruza texto, pero «Tus compras a cuotas no cobran…» asoma 8,7 px en la franja oscura y 11,3 px quedan bajo la tarjeta (360 y 390). Foto: `d1-recorrido-solo-cuotas-390-dia.png`.
- En otros pasos el borde de la tarjeta corta texto que está en lo oscuro, lejos del marco. Eso es normal en una capa encima y no lo cuento.

**Arreglo mínimo que propongo (A, recomendado):** mientras dura el recorrido, apartar lo que sigue a `#planHead`:
```css
body.touring #planHead+*{margin-top:20px}
```
Lo probé inyectado en el navegador (`scripts/prueba_arreglo2.py`), sin tocar código:
- Con dos deudas: 0 renglones partidos en los pasos 1 y 2, a 360 y 390.
- Con solo cuotas: 0 a 360 y 390.
- A 320 queda lo de siempre, los 2,8 px de colas bajo la tarjeta, por el corte de 6l G.
- Foto: `propuesta-recorrido-antes-y-con-css.png`.
- Costo: lo de abajo baja 20 px mientras dura el recorrido de Deudas y sube al cerrarlo. Está oscurecido o tapado, pero no medí cómo se ve ese salto al cerrar. Tampoco arregla Progreso.

**B (general):** en el código del recorrido, la misma regla de `tourCut` para los vecinos: la raya no cruza un renglón de afuera, y el borde de la tarjeta no parte un renglón pegado al marco. Arregla también Progreso, pero es más trabajo y necesita prueba propia.

**C:** dejarlo. Viene de antes y se ve una vez por persona.

Decide Wilmer (regla 1). Mi recomendación: A para la v7.61, sin frenar la v7.60.

**Fotos:** `fotos/clave/c4-nueva-390-dia-paso1.png`, `c4-base-46d8af1-390-dia-paso1.png`, `c4-publicada-v7591-390-dia-paso1.png`, los acercamientos `c4-zoom-nueva-390-dia.png` y `c4-zoom-publicada-390-dia.png`, y `c4-nueva-320-dia-marco-cortado-por-diseno.png`.

---

## Fuera de lo visual (para el cierre o el adversario; no lo verifiqué a fondo)
1. **Paso 5 con préstamo al 0 % + cuotas dice algo falso. Viene de antes; D1 no lo cubre, porque vale solo con todas cuotas.** Dice: «Tele queda en cero en 2 meses (noviembre de 2026). Ahí los ₡50,000 que le pagabas pasan a **Ropa**.»
   - En diciembre a Ropa le quedan ₡20,000, justo su última cuota.
   - Para el motor (`simulate` con los saldos de diciembre), la deuda que recibe lo de más es el Préstamo, y el fin en abril de 2027 solo cuadra si los ₡50,000 van al Préstamo.
   - Además, Tu plan dice «Primero Préstamo».
   - Causa probable: línea 2508, `nx5` sale de `rank()`, que cuenta las cuotas.
   - Igual en la base. Foto: `d2-paso5-base-vs-nueva-390-dia.png`.
2. **¿Y si…? con solo cuotas y ₡30,000** ahora empieza con «Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.» Es cierto, pero suena raro. Es texto; lo decide Wilmer.
3. **El consejo del recorrido** dice «Cuánto pagás al mes y el mes en que terminás». Con solo cuotas, Deudas ya no muestra ningún mes, porque «Queda en cero en unos 3 meses» se fue con «Primero…». Va con la decisión del 10 oct sobre ese consejo.

## De antes, menores, de gusto (no son de esta tanda)
- A 320, «Revisar mi plan paso a paso» se parte en dos y deja «paso» solo.
- A 360, «cuota · toca pagar el / 5» deja el número solo, y «CUÁNTO VA A CADA DEUDA ESTE / MES» también parte el título.
- En inglés a 320, la fila del recibo dice «Each month, in / total».

## Para el registro de errores 7b (sugerencia; lo escribe el cierre)
- El marco del recorrido parte el renglón vecino (Deudas pasos 1 y 2, Progreso paso 1), por lo menos desde la v7.59.1. Regla: toda prueba del recorrido mide que ni la raya ni el borde de la tarjeta partan un renglón pegado al marco.
- `margenestest` y `botonestest` decían medir Armá tu plan 0–5, pero su «wiz:5» era el paso 4. Regla: una prueba que recorre pasos comprueba `wiz.step` antes de medir.

## Archivos
- Informe: `/tmp/claude-0/-home-user-Homecoming/02c601a3-4af7-51c1-8084-893bbb6b2139/scratchpad/cierre760/iph/INFORME.md`
- Fotos clave: `.../iph/fotos/clave/` (17). Todo lo demás está en `.../iph/fotos/{casos,tour,extra,arreglo,lado,contacto,margenes-nueva,margenes-vieja}/`.
- Salidas de las pruebas: `.../iph/margenes-nueva.txt`, `.../iph/margenes-vieja.txt`, `.../iph/botones-nueva.txt`.
- Mis scripts: `.../iph/scripts/` (`casos.py`, `tour.py`, `tourscan.py`, `extra.py`, `prueba_arreglo.py`, `prueba_arreglo2.py`, `pasos.py`). Datos: `fotos/casos/*.json`, `fotos/tour/*.json`, `fotos/extra/nueva-extra.json`.

## No comprobado
- iPhone, Safari y visor de claude.ai. Tampoco WebKit de Playwright.
- Inglés: solo a 320.
- D3 y R3 no cambian nada en pantalla y no los revisé. Son del adversario y de v760b.
- El salto de 20 px al cerrar el recorrido con el arreglo A.
- Skills: este agente no tiene herramienta para cargar skills. No cargué ninguno.

## Cómo llegué aquí
- **Supuse** que «Tu plan» es la tarjeta `#planCard` de Deudas, que la cuota del préstamo al 0 % es ₡25,000 (la de v760b), y que 360 se mide a 360×780.
- **Pesé más** los números medidos que mi ojo: lo que dije del recorrido sale de rectángulos del DOM, y lo confirmé con recortes ampliados. Pesé mucho la comparación por píxel con la base, porque esta tanda casi no cambia pantallas: si 112 de 120 capturas son idénticas, lo nuevo está en las 8 restantes y en mis casos propios.
- **Dudo** de cuánto molesta el hallazgo 1 en Safari: la letra del iPhone tiene otras métricas y los 3–4 px pueden moverse. El patrón, con 0 px entre `#planHead` y `#planOrder` y 9 px de marco, va a pasar igual. También dudo del salto del arreglo A, que no medí, y de lo del paso 5 con préstamo: lo razoné con el motor, pero no lo seguí mes a mes.
- **Sesgos:** me pidieron confirmar un hallazgo de otro agente, y eso empuja a encontrarlo. Para compensar lo medí en tres versiones y en todos los pasos del recorrido, y separé el «borde de la tarjeta sobre lo oscuro», que es normal, de la raya que cruza texto. Como revisor visual, tiendo a ver defectos en todo: por eso lo de gusto y lo de antes va aparte, y nada de eso frena la v7.60.
