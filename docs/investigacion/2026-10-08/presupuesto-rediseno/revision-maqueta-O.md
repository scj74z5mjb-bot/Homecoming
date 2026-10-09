# Revisión independiente de la maqueta O (9 oct 2026)

Revisor: `revisor-entrega` con el grande, esfuerzo xhigh, 38 pasos. Texto tal cual lo entregó (lo guarda la coordinación porque el revisor no escribe archivos).

**Veredicto: todavía no se entrega.** Primero hay que arreglar los puntos 1, 3, 5 y 6. Son cambios de una línea cada uno. Después se puede mostrar, si se le dice a Wilmer lo de los puntos 2, 4, 8 y 9.

## Hallazgos (del más grave al menos grave)

1. **Arreglar. «Pagos de este mes» está desalineado. Es real.**
   - **Qué medí:** a 390, 360 y 320, la fila va de x=11 a 355, mientras el título y «Ya pagué» van de 23 a 367. Los montos terminan 24 px antes del borde del botón. De noche pasa igual (lo vi en la captura).
   - **Causa:** dos reglas que chocan:
     - `.row-btn{…width:100%…}`, en la línea 93 de `maq-O/index.sinwebp.html`;
     - `#payList .prow{…margin:0 -12px…}`, en la línea 627.
     - Con el ancho fijo, el −12 de la izquierda corre la fila y el de la derecha no hace nada.
   - **Arreglo (probado):** `#payList .prow{width:calc(100% + 24px)}`. Queda la fila de 11 a 379, el nombre en 23 y el monto en 367, que coinciden con el título y con el botón. Ojo: `width:auto` no sirve, la fila se encoge a 244 px.
   - **Medida que lo caza:** en cada hoja, `|.pnw.left − h3.left| < 1` y `|.pamt.right − #mYa.right| < 1`. Hoy falla por 24 px en los tres anchos y con el arreglo pasa: la vi fallar y pasar. El `o-desbordes.py` del constructor no lo ve porque la fila no se sale de la pantalla.

2. **Pregunta para Wilmer, pero no se muestra sin decirlo. «Por semana» no cuadra con su propio texto.**
   - **La cuenta:** `weekAmount()` (línea 2172) es lo que te queda del mes ÷ 30 días × 7. Da 41,292 → 9,635 → «unos ₡9,000».
   - **El texto:** la hoja dice «Lo que te queda, repartido en las semanas hasta que te paguen», y la cajita de al lado dice «19 días». Quien divida 41,292 en 19 días saca unos ₡15,200 por semana.
   - **Lo que pedía el informe (1b):** que la hoja «muestre la cuenta» y que la cajita «no se quede muda». La de O muestra solo «Lo que te queda ₡41,292 / Por semana unos ₡9,000», sin la cuenta. Es justo el problema de «cuadre» que tuvieron 6 de 36 simulados.
   - **El recorrido:** el consejo `ct_mn1_b` habla de «cuánto es por semana», pero ilumina `#moneyCard` y la cajita ya quedó afuera.
   - **Arreglo propuesto:** que el texto diga «del mes» y la hoja muestre la cuenta (necesita texto nuevo, lo aprueba Wilmer), y sumar `#mnDuo` a lo que ilumina el recorrido.

3. **Arreglar. La doble raya es real.**
   - **Qué medí:** en el ejemplo que no alcanza hay líneas en y=973 y en y=986, encima de «Qué podés mover».
   - **Causa:** `.card .door{margin-top:12px;border-top:1px…}` (línea 151) más `.doors{border-top:1px…}` (línea 153). Las dos reglas vienen de antes de O.
   - **¿Nuevo o heredado?** En Tu plata es nuevo, porque la fila «Qué podés mover» es nueva. En Progreso de O sigue arriba de «Ver los 13 pagos» (líneas 1286 y 1299). En N era otra combinación: la raya de la última fila más la de la puerta (1339 y 1351).
   - **Arreglo (probado):** `.card .doors .door{margin-top:0;border-top:0}`. Queda una sola línea, y arregla los dos lugares de O.

4. **Pregunta para Wilmer. «Una línea» no cabe sin cambiar el diseño.**
   - **Qué medí:** «faltan ₡600,000 · ago 2027» a 14 px necesita 170 px. Hay 126 a 390 y 99 a 360. La cajita entera mide 146 y 133. Solo cabe a 320, donde las cajitas van una debajo de otra (200 px).
   - **Conclusión:** no hay forma de respetar las tres cosas a la vez (una línea, 14 px o más, dos cajitas).
   - **Para que el «·» no cuelgue:** cuando no cabe, dos renglones sin punto («faltan ₡600,000» y debajo «ago 2027»). También se puede devolver la fecha a la hoja, como decía el informe en 4b.

5. **Arreglar. «unos ₡9,000» es otro tamaño de letra, no es solo la palabra.**
   - **Causa:** `pxMini` (línea 2197) cuenta los caracteres con «unos » incluido. Son 11, entonces se le pone la clase `lg`: 18 px contra 22 px de «19 días» a 390, y 16 contra 20 a 360 y 320.
   - **Arreglo:** calcular la clase solo con el monto, y medir de 320 a 414 que no se salga de la cajita.

6. **Arreglar. Tuteo en la maqueta navegable.** En `pub/barra-O.html` el panel dice «Mira Tu plata y Progreso.»; tiene que ser «Mirá».

7. **Arreglar. Regla 11: NOTAS.md no nombra ningún skill** (`grep -ic skill NOTAS.md` da 0).

8. **Pregunta para Wilmer. Cosas que él no eligió.**
   - **El carrusel:** no existía y Wilmer creía que sí. Se construyó con los 26 stickers: los 3 de siempre, después los ganados, los que faltan y las sorpresas. En la práctica repite el álbum, y los stickers bajan a 87 px a 390.
   - **«Siguiente paso ›»:** abre una hoja nueva. El informe (4b) decía que abriera la hoja del ahorro.
   - **Tres textos fuera del informe:** «falta 1 mes» / «faltan {n} meses» y las dos etiquetas para lector de pantalla.

9. **Pregunta para Wilmer. 2c quedó a medias.** «Lo básico» y «Gastos del año» siguen con su bajada, sin estado. En el ejemplo que no alcanza, la fila se lee «Ahorro de emergencia · Por pagar · lo que puedas», y eso se lee raro.

10. **Nota. La prueba de matemática del constructor casi no puede fallar.**
    - La parte del motor compara la salida de un código igual en N y en O.
    - La de montos solo revisa que los montos de N estén en algún lado de O (conjunto incluido en otro). No detecta un monto bajo el rótulo equivocado, y los montos que sobran en O se guardan pero no se revisan.
    - Su `--romper` rompe el motor, no lo que se ve en pantalla.
    - **Mi comprobación:** con el ejemplo base y el que no alcanza, N y O dan igual: ₡41,292; ₡9,000; 115 h; 3 %; 61 h y 8 %; «faltan ₡600,000» = 2,400,000 − 1,800,000.

11. **Nota. Salario escolar.** Se guarda, pero no entra en las cuentas ni en el respaldo, y el informe (7c) decía que entraba. El constructor lo dice; hay que decírselo también a Wilmer.

12. **Nota. Lector de pantalla.** El botón de cada fila dice solo «Elegir Tarjeta BAC para anotar el pago». El monto y el estado van fuera del botón, así que no se oyen junto con él. No se probó con VoiceOver.

13. **Nota. Textos.** «Faltan 115 h para Un mes de trabajo.» lleva «Un» con mayúscula a media frase. `probar_O.py` tiene escritos los nombres de modelos de IA (como lista de lo prohibido); ninguno de los demás archivos los tiene.

14. **Nota. La maqueta navegable.**
    - En la primera visita, «Ejemplo que no alcanza» abre «Esto reemplaza todo lo que tenés… No se puede deshacer» con el botón rojo, aunque la persona no tiene nada anotado.
    - Usa la misma llave de datos que M y N (`homecoming.v7.maqM`).
    - La barra «Maqueta O · no es tu app» y los dos botones están bien.

15. **Nota. Repo.**
    - Ya hay commit `85d232e` en `claude/investigacion-finerd`, subido, no en `main`.
    - El parche aplica (`patch --dry-run`) y da exactamente `maq-O/index.sinwebp.html`.
    - En `O/` no está la línea WEBP ni hay base64.
    - Sin lookbehind `(?<` (0).
    - Las 29 claves `px_` están en español y en inglés, en voseo; `esc()` está en las etiquetas para lector de pantalla.

**Lo que sí está como lo eligió Wilmer:** 1b, 3a, 6b, 12b, 14b y 15a; en 4b, Agregué/Usé debajo de la barra; en 5c, el calendario y el dibujo se quedan y la flechita abre la deuda.

## No comprobado
- En iPhone ni en Safari de iOS; tampoco con VoiceOver.
- La línea del «faltan» a 384 y a 414.
- Las pantallas en inglés.
- El albaricoque de «Ya lo pagué» y de «Anotar el pago»: me fié de `o-func.py`, no lo vi.
- **Dudoso:** «mucho espacio arribita del monto principal» puede ser el espacio sobre ₡1,800,000 y no dentro de las cajitas, como lo entendió el constructor. Solo Wilmer lo aclara.
- Los apellidos de Wilmer: no los conozco, así que no los pude buscar.

Mis guiones y capturas quedaron en `/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/rev-O/` (`m1.py`–`m4.py`, `m1.json`, `m2.json`, capturas de noche).
