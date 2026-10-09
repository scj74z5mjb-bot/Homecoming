# Tercera revisión (corta): arreglos de la maqueta O y página de preguntas (9 oct 2026)

Revisor: `revisor-entrega` con el grande, esfuerzo xhigh; se cortó una vez por el tope de gasto y se retomó. Texto tal cual (lo guarda la coordinación).

**Veredicto:** se puede entregar, siempre que le digás a Wilmer lo de los puntos 1 a 3. No encontré nada que bloquee.

**Hallazgos**

1. **Arreglar: decírselo.** Meses con mayúscula. En la lista y en la cajita «Mes» de la hoja quedó bien: dice «Marzo» y «Diciembre». Pero en esa misma hoja, justo encima, sigue «Se paga en diciembre: faltan 2 meses» y abajo «hasta diciembre» (captura `imagenes/o3-gasto-hoja.jpg`). Wilmer pidió los meses de «Gastos del año» con mayúscula, sin excepciones. Que en las frases vayan en minúscula lo decidió el autor; es gramática correcta, pero hay que preguntárselo a Wilmer con esas palabras, no dejarlo escondido en NOTAS §9.

2. **Arreglar o decir.** Lista de deudas. Las barritas y la columna de montos ahora calzan. Pero en la propia captura del autor (`o3-lista-390.jpg` contra `-antes`), a 390 px «Esta deuda ya está en cero.» de Microcrédito pasa de una línea a dos, porque la columna de texto quedó más angosta. NOTAS dice que eso pasa «a 320 con un monto de 8 cifras». Pasa también a 390 con el ejemplo de la captura.

3. **Nota (regla 1).** «Cualquier monto cuenta.» / “Any amount counts.” (`px_fund_add_sub`) es un texto nuevo. Se ve bien en la hoja «Agregué», pero Wilmer tiene que aprobar el texto.

4. **Nota.** El par `o3-gasto-hoja` muestra otra diferencia además de los meses: «Ya lo pagué» es azul en «antes» y albaricoque en «después». Viene de que «antes» es N y no O. Si Wilmer ve ese par, va a creer que el color cambió en esta ronda.

5. **Bien.** Mi propia prueba de humo con la navegable, en español, 390 px, de día y con el ejemplo cargado. La última corrida abrió 78 cosas: 4 pestañas y 74 botones con `data-action`, entre hojas, Ajustes, Armá tu plan (paso 1), los 26 stickers, el álbum y el historial. Una corrida anterior entró además a hojas dentro de hojas (las 3 deudas desde «Lo que debés», mrow-sel, yrep). Resultado: 0 errores de página o de consola, y 0 «undefined», «NaN», «[object» o «{» visibles.
   - Dudoso: «Hasta que te paguen» en Hoy (`until`) no abrió nada que yo pudiera detectar (no apareció ningún botón de cerrar). En v7.27 abría un recibo. Hay que mirarlo a mano.

6. **Bien, pero solo en Chromium.** La barra del ahorro en Hoy marcaba 0,155. Toqué «Ya pagué» y «Anotar el pago», y medí cada 50 ms durante 1,4 s: siempre 0,155, no volvió a 0. No comprobé que el pago quedara anotado. **No comprobado en iPhone**, que es donde Wilmer lo vio.

7. **Bien.** El resto de los pedidos de Wilmer, según las capturas en pares:
   - Recorrido: la raya bajo ₡520,000 está en «antes» y desapareció en «después».
   - «Agregué» ya tiene su leyenda.
   - «Pagos anotados» tiene una raya fina arriba y abajo, como él sugirió.
   - «Cuál va primero» a 414 px en inglés: antes los botones medían distinto; ahora van uno debajo del otro y del mismo ancho.
   - La hoja del ingreso no se tocó, como estaba acordado.

8. **Bien.** Página de preguntas, revisada abierta en el navegador y no solo buscando en el archivo:
   - O6: la captura de hoy dice «Lo de más, al mes» y las tres opciones dicen «al interés», «al plan» y «a tus deudas», cada una en su captura. Cada opción tiene su texto en español y en inglés, y la recomendada es O6c.
   - B1: O4b lleva la etiqueta, y O4c lleva el aviso de que vuelve a usar «apartar».
   - B2: dice «Quita el carrusel que pediste» y «asomado (unos 13 px). El recuadro de la captura lo marca.»
   - B3: está «al dólar entero si usás dólares».
   - B5: «Quien dijo» ya no aparece.
   - Las imágenes cargan al bajar por la página (se cargan a medida que se ven) y no hay errores de consola.

**No comprobado:**
- iPhone y Safari, en todo.
- La prueba de humo, en inglés, de noche y a 320 o 360 px.
- Los botones dentro de Ajustes y Armá tu plan después del paso 1.
- Si el pago de mi prueba de la barra quedó anotado.
- El recuadro dentro de la captura de O3c (solo leí el texto que lo describe).
- Las capturas de noche.
- Datos privados y lugar de los archivos (solo vi que `git status` está limpio y que la rama es `claude/investigacion-finerd`, no `main`).

Mis guiones (temporales) están en `/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/rev3/`: `humo3.py`, `barra.py`, `preg2.py`, y las capturas lado a lado `m1.jpg` a `m4.jpg` y `m6.jpg`.
