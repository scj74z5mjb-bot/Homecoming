# Revisión independiente de la página «Opciones de interfaz» (G1–G3), 7 oct

Revisor: agente `revisor-entrega` (otro modelo que el autor), sobre `pagina-f/build_g.py` @ f77809a. Informe tal cual; abajo, qué se hizo con cada punto.

**Veredicto: no se entrega todavía.** Cuento: 1 bloquea / 7 arreglar / 2 notas.

**Bloquea**
- G3 trae los «sobres» de F2 en Deudas. `docs/ESTADO.md:199` (registro del 7 oct) dice que F2 salió de convertir un comentario de Wilmer en una dirección entera. En el repo no hay ninguna cita de Wilmer que escoja «F2 con el arte de F3». Lo que él alabó fue el carrusel de E3, que es el que usan G1 y G2. El de G3 es distinto: lleva «Ya pagué» dentro de cada sobre y un dibujo por deuda. Hace falta su cita, o poner el carrusel de E3 en G3. No se puede saber sin su mensaje.

**Arreglar**
1. «Lo que Hoy deja de mostrar» está incompleto o mal.
   - G1 también pierde el aviso de tasa: `apr_note` solo está en la hoja de la deuda (maq-G1, línea 2125) y no en Hoy.
   - G2 y G3 también pierden «₡16,220,000» en Hoy (se ve en las imágenes; G2 NOTAS l.127).
2. G3 en el SE: la frase dice que faltan «las cajitas», pero también falta la fila «¿Te cayó plata extra?» (643–687, con las pestañas en 587). Por eso la tabla da 3 y no 4.
3. Pregunta 3: «(sigue en otro lado)» no tiene respaldo. En G3 `shMonth` solo se abre desde esa puerta (maq-G3, líneas 1691 y 2839). Tu plata muestra «₡520,000» y esa fila lleva a la pestaña Deudas. Además, «te armo un enlace… si querés» es un cuarto pedido.
4. El título «G2 · E3 sin perder información» choca con su propia tabla (4 y 3 de 6) y con G2 NOTAS l.127, que lista lo que se pierde.
5. «Cómo llegué aquí» tiene dos falsedades.
   - «Desde las copias originales de E»: G3 sale de la F3 igualada (G3 NOTAS l.3).
   - «Mismo guion para las tres»: G3 usó `sinbajar-g3.py`.
6. Supuesto sin decir: «iPhone 13/14 (390 × 844)» es pantalla completa. En Safari con barras mide unos 664. Medí 390×664 y da G1 4, G2 3 y G3 3. El revisor de F ya pedía esa fila.
7. Cosas que las maquetas hacen y la página no dice:
   - G3 esconde «Hoy es lunes 5 de octubre» bajo 700 px (compará las dos imágenes del SE).
   - G2 usa velo lleno, que es «decisión de gusto» (G2 NOTAS l.30), y rótulos en dos estilos.
   - G3 de noche no se muestra.
   - Regla 11: no se nombran los skills.

**Notas**
- La línea 52 dice «Solo con piezas del primer borrador» y enseguida suma piezas «de la ronda F».
- La página de Wilmer dice «sobres de F2» dos veces. No aparece «BCR».

**Bien**
- (1) Medí por mi cuenta con mi propio script, en Chromium a 390×844 y 375×667: G1 6 y 4, G2 4 y 3, G3 5 y 3. Coincide con la tabla.
- (3) Ninguna de las 8 imágenes trae horas como cifra grande. Solo está «1,935 h» en la cajita de E1.
- G3 Deudas es idéntica a F3 (PNG iguales; el jpg difiere 1,4 de media por la compresión).
- Reconstruí `build_g.py` y salió byte a byte igual a la página generada.
- (5) Hay voseo, no hay nombres de modelos, dice «No comprobado en iPhone, Safari ni visor de Claude» y «Cómo llegué aquí» va al final.
- Se puede volver atrás: `build_f.py` y sus imágenes siguen en el repo.

**No pude revisar:** iPhone, Safari ni el visor de claude.ai; WebKit; las citas de Wilmer («lo aprobaste hoy», «te dije que…»), que están en la conversación y no en el repo.

## Qué se hizo

- **Bloquea (sobres de F2 en G3):** la cita existe; está en la conversación, no estaba en el repo. Ahora va en la página y al principio de `G3/NOTAS.md`: «un f2 híbrido con el arte del f3 es algo que podemos también darle al cliente» / «digo, agente».
- **1.** Corregido: las tres dejan de mostrar en Hoy el aviso de tasa (en las tres `apr_note` solo se usa en la hoja de la deuda) y el total ₡16,220,000.
- **2.** Corregido: en el SE a G3 le faltan las cajitas y «¿Te cayó plata extra?».
- **3.** Quitado «(sigue en otro lado)»; la pregunta dice que es la única puerta a esa lista y que habría que moverla. Quitado el ofrecimiento del enlace de prueba (no es un cuarto pedido).
- **4.** G2 se llama «E3 con el arte más bajo».
- **5.** «Cómo llegué aquí»: G3 sale de F3 igualada; G1 y G2 se midieron con un guion y G3 con otro, mismo criterio.
- **6.** Fila nueva 390 × 664 (supuesto, Safari con barras). Repetida por el autor con `g-sinbajar.py` y `sinbajar-g3.py` puestos a 390 × 664: G1 4, G2 3, G3 3, igual que el revisor. Las otras dos filas dicen «pantalla completa».
- **7.** Dicho en la página: G3 esconde la fecha bajo 700 px (G1 y G2 no; comprobado en los parches); G2, velo lleno (gusto) y rótulos en dos estilos; G3 de noche se muestra (imagen nueva `g3-hoy-390-noche.jpg`, de `maq-G3/capturas/hoy-390-noche.png`, mirada). Los skills se nombran en el mensaje a Wilmer.
- **Notas:** la frase «Solo con piezas del primer borrador» se rehízo: separa lo del primer borrador de lo de la ronda F.

---

# Segunda pasada (sobre 8e25927)

Veredicto del revisor: no se entrega todavía. 1 bloquea, 2 para arreglar, 5 notas. Resumen y qué se hizo:

- **Bloquea:** «en G3 esa es la única puerta a la lista de pagos del mes» era falso. En las tres maquetas, Tu plata trae la fila «Tus pagos de este mes», que abre la misma hoja (`data-tab="today" data-sheet="month"`: G1 l.1765, G2 l.1779 y G3 l.1814 de las copias sin la línea WEBP). El revisor lo tocó en el navegador. El error venía de su primera pasada, punto 3 («lleva a la pestaña Deudas»), y el autor lo copió sin comprobar. **Hecho:** la pregunta 3 dice que la lista se seguiría abriendo desde Tu plata; también la fila de ESTADO. *Lección:* lo que dice un revisor también se comprueba antes de cambiar la página.
- **Arreglar 1:** Hoy también deja de mostrar el aviso de compras a cuotas (`hours_cuo`) y lo que vale la hora (`hours_sub`). Comprobado: 0 usos en G1, G2 y G3, 1 en E3. **Hecho:** van en «Lo que Hoy deja de mostrar», sin decir que están en otro lado.
- **Arreglar 2:** «Cómo llegué aquí» decía que todo lo no escogido se preguntó. **Hecho:** nombra lo que decidió el autor (velo lleno de G2; en G3, fecha escondida y título más chico bajo 700 px). La viñeta de G3 dice que achica el título y el espacio de arriba, también en Deudas y Tu plata (parche de G3, l.54 y l.105).
- **Notas:** el margen de las cajitas sin la puerta se midió aparte (375 × 667: 581 contra 587; 390 × 664: 581 contra 584) y la página dice «justo (sobran 6 px, medido en Chromium)». La cita completa de Wilmer va en la página. Se cambió el título de `G2/NOTAS.md`. La tabla tiene su propio título («Lo que se ve sin bajar»). «Sobres de F2» se queda: es el nombre de las tarjetas de F2; el BCR no se nombra a propósito (fue un comentario, no un pedido).

---

# Tercera pasada (sobre 276d12e, solo lo que cambió)

Veredicto del revisor: se entrega después de dos arreglos de texto. Confirmó con sus propios guiones: «sobran 6 px» (580,6 contra 587 a 375 × 667), que la lista del mes se abre desde Tu plata en G1, G2 y G3 con la puerta oculta, que G3 achica título y espacio bajo 700 px en Hoy, Deudas y Tu plata, y que `hours_cuo`/`hours_sub` tienen 0 usos en las tres. **Hecho:**
- «Lo que vale tu hora» sí aparece una vez, en la bienvenida (`ob_reveal_body`, `ob_warn_low`): la frase lo dice.
- Faltaban decisiones del autor en G3: velo de la banda más oscuro (contraste calculado 2,1:1 y 3,0:1 con el de F3), la banda ya no es botón, la línea de la tarjeta se recoge al bajar. Van en «Lo que conviene que sepás» y en «Cómo llegué aquí».
- La primera frase ya no dice «solo con lo que escogiste»: dice que lo decidido por el autor va en «Lo que conviene que sepás».
- Se agregó que el carrusel de Deudas de G1 y G2 (el de E3) no trae «₡140,000 al mes» ni el grupo de cuotas (G1/NOTAS l.24; ya pasaba en E3).
