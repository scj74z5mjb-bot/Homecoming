# Segunda revisión: arreglos de la maqueta O y página de preguntas (9 oct 2026)

Revisor: `revisor-entrega` con el grande, esfuerzo xhigh, 22 pasos. Texto tal cual (lo guarda la coordinación).

**Veredicto:** A no se entrega todavía. B se puede entregar después de 3 arreglos de texto (puntos B1–B3), pero enlaza a la navegable de A, que tiene una falla que bloquea.

## A. Maqueta O: los 6 arreglos y la navegable

1. **Bloquea. «¿Y si…?» se cae en la navegable publicada.** No viene de los 6 arreglos: ya estaba en `index.sinwebp.antes_o2.html`. Ninguna revisión lo vio, tampoco `o-func`.
   - **Causa:** `pxMini` y `pxDuo` están definidas dos veces en `$SP/maq-O/index.sinwebp.html`. Las de N están en las líneas 1973 y 1974 (`pxMini(lab,num,sub)`, `pxDuo(a,cls)`). Las de O están en las 2199 y 2202, y como van después, ganan. N tenía una sola de cada una.
   - **Prueba:** en `$SP/maq-O-pub/index.html`, cargué el ejemplo y toqué `data-action="whatif"` en Deudas. Error: `Cannot read properties of undefined (reading 'next')` en `pxDuo`, y la hoja no abre. Además, `pxMini('ETIQUETA','123','sub')` devuelve `id="ETIQUETA"` con el número `undefined`.
   - **Otras funciones que llaman con la forma vieja:** `bvHtml` (1980), `pxExtra` (1987), `renderOnb` (2003), `wizFundPreview` (2814), `renderWiz` (2861) y `shWhatIf` (3118–3120). No comprobé cómo se ven la bienvenida ni Armá tu plan.
   - **Arreglo:** renombrar las de O (por ejemplo `pxMiniO` y `pxDuoO`) y sus 5 llamadas. Sumar una prueba que abra ¿Y si…?, la bienvenida y Armá tu plan con `menos-texto` y busque errores de página y el texto «undefined».

2. **Nota. «faltan · fecha» funciona.**
   - **Lo que medí:** a 390 y 414 sale en dos renglones sin punto, y a 320 en una línea con «·». Pasa igual en español y en inglés.
   - **Se recalcula solo:** cambié el ancho y el idioma, y se volvió a acomodar sin recargar. Lo hacen `MutationObserver`, `ResizeObserver` y `resize` (línea 2227).
   - **Riesgo:** la clase `two` choca con la `.two{display:grid;grid-template-columns:1fr 1fr}` global (línea 139). Hoy la salva la especificidad de `.px-mw.two{display:block}` (línea 650), pero es frágil. Arreglo: llamarla `px-two`.

3. **Nota. `pxMini` y `pxFitDuo`.** Solo `wkMini` le pasa `amt` a `pxMini`. «Hasta que te paguen» sí baja a 18 px sin necesitarlo a 384 y en inglés, porque `pxFitDuo` iguala las dos cajitas. Es a propósito (NOTAS §7, punto 4), pero es una decisión del que arregló, no de Wilmer: conviene decírselo.

4. **Bien.**
   - **Lo que cambió en el código:** el diff contra `antes_o2` tiene solo los 6 cambios.
   - **`#mnTop`:** solo envuelve la tarjeta y las cajitas, y únicamente si `e>0`. Si no, el recorrido usa `alt:#moneyCard`.
   - **La navegable publicada tiene los arreglos:** `calc(100% + 24px)`, `mnTop`, `pxFitDuo`, `.card .doors .door` y «Mirá Tu plata y Progreso.».
   - **Copia vieja:** `$SP/maq-O/pub/barra-O.html` todavía dice «Mira». No afecta, porque `armar_pub.py` usa la copia del repo, pero no hay que rearmar desde la del scratchpad.

5. **No lo vi yo.** La raya única en «Qué podés mover» solo aparece en el «Ejemplo que no alcanza», y yo usé el ejemplo base. Me fío de las 50/50 puertas que midió el que arregló.

## B. Página de preguntas (`$SP/preguntas-O/index.html`)

1. **Arreglar. O4b le pregunta otra vez algo que ya decidió.** Wilmer eligió «2c estado en cada salida» (LENGUAJE.md, punto 32), y O4b, «Sin estado: la bajada de antes», lo deshace.
   - **Dudoso:** O4c («Por apartar») vuelve a usar «apartar», y él pidió «cambiemos el texto de aparta y mejor que sea solo Ahorro de emergencia». Él hablaba del título, pero la página debería avisarlo.
   - **Arreglo:** quitar O4b o etiquetarla «deshace lo que elegiste en 2c», y mencionar lo de «apartar» en O4c.

2. **Arreglar. O3b deshace el carrusel que él pidió**, «que se puedan mover los stickers en carrusel», y la página misma lo cita.
   - **Las capturas no muestran la diferencia:** o3b y o3c se ven casi iguales, y el pedacito de 13 px del cuarto sticker en o3c casi no se nota. El aviso escrito está, pero Wilmer decide viendo.
   - **Arreglo:** etiquetar O3b «quita el carrusel que pediste» y marcar en o3c con un recuadro (como en O5) el sticker que asoma.

3. **Arreglar. El cuadro de O2 está mal en un dato.** Dice «(al colon entero en dólares)», pero en dólares la cuenta redondea al dólar entero (`st=1`, línea 2174), y además «colon» va sin tilde. Arreglo: «(al dólar entero si usás dólares)».

4. **Bien. La matemática de O2 cuadra.**
   - **Ejemplo base:** 41,292 ÷ 30 = 1,376; × 7 = 9,632; queda «unos ₡9,000».
   - **De dónde salen los 30:** son los días de un pago al siguiente (`paydays().days`, línea 2144).
   - **O2c:** 41,292 ÷ 19 × 7 = 15,211, unos ₡15,000.
   - **El texto de O2b:** dice lo que hace la cuenta, sin tú, y el inglés está bien.
   - **Nota:** es largo para lo que pide Wilmer («menos palabras»).

5. **Nota. Frase de proceso interno en O2.** El cuadro dice «Quien dijo «÷ 30 días × 7» acertó… quien dijo…». Wilmer no sabe quiénes son. Quitarla.

6. **Nota, dudosa. Los «19 días» salen de un reloj fijo.** Si Wilmer abre la maqueta hoy, puede ver otro número de días. No lo comprobé.

7. **Nota. O5a muestra cómo quedó, no el espacio del que él se quejó.** Para reconocerlo le serviría ver el antes (N).

8. **Nota.** En la parte de arriba de o2b se asoman letras cortadas del fondo, detrás de la hoja.

9. **Bien. Cada captura muestra lo que dice su opción:** O1a, b y c; O2a, b y c; O3a (asoma el cuarto); O4a, b y c; O5a y b. Las recomendadas (O1a, O2b, O3c y O4c; O5 sin) coinciden con la razón escrita. «Elegiste «una línea»» se confirma en ESTADO, línea 102.

10. **Bien. Contrato del visor.**
    - **`probar.py`:** lo corrí una vez y dio 13/13 OK. Cada sabotaje falla como debe.
    - **Lo que miré en el archivo:**
      - Sin `<html>`, `<head>` ni `<body>`, y con `<title>`.
      - Los colores van solo en `:root`, y el fondo de `body` es `var(--ink)`.
      - Sin `alert` ni descargas, y copiar tiene respaldo.
      - El voseo está bien («Tocá», «copiá», «Pegalo», «sabés»).
      - Sin nombres de modelos: el único «claude» es el enlace.
    - **Ojo:** `probar.py` es del mismo autor y no revisa que la captura corresponda a la opción. Eso lo revisé yo a mano.

**No comprobado:** iPhone y Safari de iOS; el visor de claude.ai (no abrí el artifact publicado, así que no sé si es idéntico a `maq-O-pub/index.html`, ni si «Abrir la maqueta O» con `target=_blank` abre desde el visor); cómo se ven la bienvenida y Armá tu plan con las llamadas viejas (solo vi caerse ¿Y si…?); la doble raya en el «Ejemplo que no alcanza»; VoiceOver; los apellidos de Wilmer (no los conozco). No abrí ningún .xlsx ni `webp.line.txt`. Mis guiones están en `$SP/revB/s/` (`chk.py` y `chk2.py`) y las hojas de contacto en `$SP/revB/`.
