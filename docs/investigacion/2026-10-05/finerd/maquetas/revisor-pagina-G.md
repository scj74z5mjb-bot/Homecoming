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
