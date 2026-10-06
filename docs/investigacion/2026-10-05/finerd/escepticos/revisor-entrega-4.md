# Revisor de entrega · cuarta pasada (corta) · `finerd/`

**Cuento: 0 bloquea · 4 arreglar · 8 notas.** Leí `4f6b7e7` en `claude/investigacion-finerd`. `git status` está vacío y solo cambiaron 18 .md. Los 19 puntos (hallazgos 1–17 y filas 11 y 16 de A): 19 resueltos, 0 a medias, 0 sin resolver. Los hallazgos nuevos salen de frases que el arreglo tocó. Con las 4 de «arreglar» (unos 15 min) se puede entregar.

**Arreglar**
1. `LEEME.md` l.22: «todo está aplicado salvo lo que diga «no_pude» en su cierre». `grep -rn no_pude finerd/` da solo esa línea, y el cierre de `revisor-entrega-3.md` no lo dice. «Todo aplicado» tampoco es cierto: ver nota 3. Sacá la frase o escribí qué quedó afuera.
2. `para-wilmer.md` l.48: «Tabs (tica, voseo, colones, sin cuenta)». El arreglo borró «según su ficha de Play» y «tutea». `D2-costa-rica.md` l.288 y `SINTESIS.md` l.82 dicen que dentro de la app Tabs tutea («Si continúas así»). Wilmer lee que la competencia cercana ya vosea, y eso choca con «tono tico» de l.45.
3. `para-wilmer.md` l.12: «Cuánto: días con pruebas, sin plan contra el código». No dice de qué es el «cuánto» ni que es un orden de magnitud del autor. `A-pagos-solos.md` l.96 sí lo dice entero. La duda se repite en l.39 («Semanas el tercero, días los siguientes»). ESTADO 7b del 3 oct: nunca un rango sin base.
4. `ESTADO.md` l.155, con sus copias en encargo y LEEME. Si «el rápido ejecuta (escribe, edita, verifica)» y «el revisor-entrega sigue en el rápido», el revisor ya no es «otro modelo que el autor». Esa es la razón de l.127 y de la regla 12. Decilo en la nota o pasá el revisor al grande. Además l.129 («el grande hace los workflows…») queda contradicha sin decir que se reemplaza. La nota quedó al final de «Contenedor y archivos», lejos de l.127–129.

**Nota**
1. `para-wilmer.md` l.44: «las cinco cosas juntas» no dice cuáles son (`SINTESIS.md` l.76 las lista). En l.11, «Google US$25» perdió «(cuota única)» (`SINTESIS.md` l.36) y queda pegado a «Apple US$99 al año».
2. `imagenes/a2-camino-portapapeles.png` sigue con «automático» en los pasos 1–3 y «Revisás y listo». El pie de l.18 aclara los toques, pero no «si se activa (y quizá cada acción)», que es el arreglo del hallazgo 4.
3. Copias viejas fuera de lo cambiado:
   - `SINTESIS.md` l.5 dice «dos pasadas» (LEEME l.22 ya dice tres).
   - `A2-apple-verificado.md` l.61 (fila 18, Correo) dice «[V]… corre sin preguntar».
   - `vanguardia/SINTESIS-vanguardia.md` l.114: «Tabs y YNAB usan justo eso, lista con barra». Es avance por categoría, no por deuda.
4. `A3-android.md`: l.12 y l.19 siguen con «Compartir a Homecoming sí se puede» y recomiendan Share Target sin matiz. l.166 dice «No es un camino». `para-wilmer.md` l.9 dice «no está confirmado». Son tres tonos para lo mismo.
5. «0 toques» (`SINTESIS.md` l.32–36, `A-pagos-solos.md` l.50–52) convive con «siempre contando el de confirmar». `SINTESIS.md` l.35 (MacroDroid: 0) choca con `A3-android.md` l.170 («3 toques… contando el de confirmar»). Aclarar «0 = se guarda sin confirmar».
6. Fechas y números sueltos:
   - `D-veredicto.md` l.9, 29–36, 163–165 y 180 dicen «hasta el 6 oct… ahora». `SINTESIS.md` l.7 y `para-wilmer.md` l.82 dicen «hasta que abriste los hosts (6 oct, ~03:00 UTC)». Son dos formas, y la primera es la que el hallazgo 2 llamó contradictoria.
   - `D3-europa-internacional.md` l.238 y `D4-sudamerica.md` l.73 y l.384 siguen con «sin capturas» sin fecha.
   - Los siete barridos de `vanguardia/` dicen «no vi ni una captura» sin fecha. Lo explica `vanguardia/SINTESIS-vanguardia.md` l.10.
   - `D3-europa-internacional.md` l.309 y l.320 dan 5,2–5,5:1 para el set de Wilmer; D y SINTESIS dan 5,1–5,5:1. `capturas-wilmer/contraste.md` da 5,10–5,54.
7. `LEEME.md` l.57 usa «7 oct» fuera de «Fechas». Explica el error, así que es aceptable, pero no está en tus excepciones. Las copias del hook en `docs/respaldo-auto/8abb48eb/` (`D3-antes.md`, `D4-antes.md`, `d2cap`, `d3cap` y `d4cap` `/ed/seccion.md`, `A-pagos-solos.antes.md`) siguen con «7 oct»: solo lo anoto. Los «17 oct 2022» son falsos positivos.
8. `para-wilmer.md` §1 tiene 341 palabras; el hallazgo 1 pedía unas 250. El total (1 102) cumple tu tope.

**Estado de los 19**
- **1**: `wc -w` da 1 102. §3 son tres líneas (l.38–40) y §4 cinco ítems (l.44–48).
- **2**: `SINTESIS.md` l.7, `D-veredicto.md` l.123 y `para-wilmer.md` l.82 dicen «hasta que abriste los hosts (6 oct, ~03:00 UTC)».
  - Las notas de cotejo ya no dicen «el encargo dice»: `A2-apple-verificado.md` l.7 y 279, `A3-google-verificado.md` l.3 y 202, `C1-blog-finerd-verificado.md` l.3 y 292.
  - `git diff a87e5f8 4f6b7e7` de los tres `D*-capturas.md` da 0 líneas.
- **3**: `D-veredicto.md` l.19, 52 y 83; `SINTESIS.md` l.20, 79 y 81; `para-wilmer.md` l.47; `E-direcciones.md` l.15: «Tabs y Desdeuda (fuera de las 26)». YNAB salió. Queda 1 resto: nota 3, `vanguardia/SINTESIS-vanguardia.md` l.114.
- **4**: «puede correr sin preguntar (hay que activarlo… quizá cada acción)» en `para-wilmer.md` l.8, `SINTESIS.md` l.13 y 15, `A-pagos-solos.md` l.13 y 77, `spec-borrador.md` l.25 y `A2-apple-verificado.md` filas 4, 5 y 13. Resto: nota 3, fila 18.
- **5**: `para-wilmer.md` l.44; `SINTESIS.md` l.21; `D-veredicto.md` l.9 y l.29–36. Restos: nota 6.
- **6**: `D-veredicto.md` l.18, 50 y 55 y `SINTESIS.md` l.78 dicen «en el set que vio Wilmer… 1,8:1 en el de EE. UU.».
- **7**: `SINTESIS.md` l.150; `A-pagos-solos.md` l.50, 63–64 y 144; `A2-iphone.md` l.18, 25, 98 y 105; `A3-android.md` l.120, 165 y 166.
- **8**: `D-veredicto.md` l.65, igual que `D2-costa-rica.md` l.302.
- **9**: «6 de 9» en `D-veredicto.md` l.68, igual que `D4-sudamerica.md` l.276. «25 de las 26» en l.49.
- **10**: `D-veredicto.md` l.18 dice «[I medición; JPG de venta comprimidos]».
- **11**: `D-veredicto.md` l.65, 68 y 135 y `spec-borrador.md` l.3 y 33.
- **12**: `para-wilmer.md` l.51.
- **13**: `LEEME.md` l.36, l.22 y l.61; `hosts-bloqueados.md` l.7 y tabla.
- **14**: grep de modelos en cero.
- **15**: `A-pagos-solos.md` l.123–124 y `LEEME.md` l.58.
- **16**: `LEEME.md` l.46.
- **17**: `SINTESIS.md` l.31 y `A2-apple-verificado.md` l.45 citan las dos oraciones.
- **A11**: `D-veredicto.md` l.3 («1–7») y l.36.
- **A16**: `D-veredicto.md` l.18 y 55 ya dicen «el texto gris pasa AA; dos no pasan». `E-direcciones.md` l.114 y 123 dicen «≈ 56 px, del CSS de la maqueta». Eran dos maquetas distintas (E3 56, E1 55–56).

**Las cuatro comprobaciones**
1. `para-wilmer.md`: 1 102 palabras (≤ 1 110). `grep '^!\['` da 10, todas existen, cada una con su pregunta en cursiva. La primera línea (l.3) mantiene las tres frases. Toques y disparadores coinciden con SINTESIS y A. Lo que no coincide es Tabs «voseo» (arreglar 2) y «US$25» (nota 1).
2. `grep -rnwi` da cero en `finerd/`, `respaldo-auto/8abb48eb/`, el encargo y ESTADO (solo su l.3). Las tres notas (ESTADO l.155, encargo l.116, LEEME «Modelos») tienen el mismo md5 (83 palabras) y no nombran modelos. El trailer del commit sí nombra uno, pero la regla lo permite.
3. «7 oct» solo aparece donde dijiste, más `LEEME.md` l.57 (nota 7). `respaldo-auto` solo lo anoté.
4. Las frases de regla de toques, «puede correr sin preguntar», «Tabs y Desdeuda», los dos sets de finerd, «6 de 9», «25 de las 26», [I medición], el ojo [I] y 55–56 px están resueltas en todo `finerd/`. Los restos están en arreglar 2 y en las notas 3–6.

**Lo que sí está bien**
- La regla de toques quedó igual en A, A2, A3, SINTESIS y `para-wilmer.md`: iPhone 3 (4), Android 4 (5), por tanda 4.
- Los tres escépticos de capturas están restaurados byte a byte contra `a87e5f8`.
- Ningún nombre de modelo en los archivos pedidos, y las tres notas del 6 oct son idénticas.
- No hay cambios fuera de `docs/`, no hay .xlsx y las 10 imágenes existen.
- La corrección de B7, B3 y B6 está aplicada en todos los archivos principales, con la cita en su sitio.

**Cómo llegué aquí**
- Supuse que el autor puede haber arreglado el texto principal y dejado la copia vieja en otro archivo, así que busqué cada frase en todo `finerd/`.
- Pesé más lo repetible (`wc`, `grep`, `md5`, `git diff` contra `a87e5f8`) que la lectura.
- Dudo de que la decisión de modelos del 6 oct sea tal cual la cita, porque no puedo verificar el mensaje de Wilmer. Solo comparé los textos entre sí.
- Sesgo: leí con los mismos documentos y el mismo contenedor que el autor, y soy más duro con las contradicciones entre archivos que con el gusto.
- No pude revisar iPhone ni Android, ni los skills (no tengo la lista; el diagrama PNG cuenta como gráfico para la regla 11). Tampoco repetí las fuentes de Apple y Google (sin red, y no hacía falta). No cambié archivos del repo; mi carpeta temporal está borrada.

---

**Respuesta al aviso del autor (líneas de imagen que se están agregando).** No cambia mi veredicto ni ninguna cita.

- **Con qué leí.** Todo lo que cité lo leí con el árbol limpio en `4f6b7e7`. `git status --short` dio vacío al empezar y otra vez al cerrar, antes de las ediciones nuevas. No vi ninguna línea agregada por otros agentes.
- **Qué comprobé ahora.** `git show 4f6b7e7:<archivo>` muestra, en las líneas que cité, el mismo texto que cité. Eso vale para `LEEME.md` l.22, `para-wilmer.md` l.12 y l.48, `SINTESIS.md` l.5, `A2-apple-verificado.md` l.61 y `ESTADO.md` l.155.
- **Qué significan mis números de línea.** Son del blob de `4f6b7e7`, no del árbol de trabajo. Si se agregan imágenes encima, ya no van a coincidir con el archivo abierto. Para ubicarlos, usá `git show 4f6b7e7:docs/investigacion/2026-10-05/finerd/<archivo>` o buscá la frase en cursiva.

**Los 4 «arreglar», por texto (sin número de línea)**
1. `LEEME.md`, viñeta de `escepticos/`: «todo está aplicado salvo lo que diga «no_pude» en su cierre». `no_pude` no aparece en ningún otro archivo de `finerd/`.
2. `para-wilmer.md`, §4 ítem 5: «Competencia cercana: Tabs (tica, voseo, colones, sin cuenta)…». Dentro de la app Tabs tutea: `D2-costa-rica.md` («En la app, tú: «Si continúas así»») y `SINTESIS.md`, viñeta «Tabs (RIP Wallet…)».
3. `para-wilmer.md`, §1: «**Cuánto:** días con pruebas, sin plan contra el código.». También §3: «Semanas el tercero, días los siguientes». `A-pagos-solos.md`, párrafo «Costo»: «Orden de magnitud, mío y sin plan…».
4. `ESTADO.md` §7: «**Modelos, actualización (Wilmer, 6 oct):**…», con sus copias en el encargo («Actualización 6 oct») y en `LEEME.md` («**Modelos.**»). Se contradice con «El revisor de entregas… corre con el rápido porque es otro modelo que el autor» y con «el grande hace los workflows y las tareas medianas y pequeñas».

**Las 8 notas, por texto.** Las líneas que se agreguen no deberían tocar las frases que cité en estas; si alguna se mueve, buscala por la frase.
- Las notas 1, 2 y 7 son de `para-wilmer.md` y del `.png`, que son del commit y no de las imágenes nuevas.
- Las de `A3-android.md` y `D-veredicto.md` se buscan por frase, por ejemplo «Compartir a Homecoming sí se puede» o «hasta el 6 oct; ahora».
- En `D3-europa-internacional.md` buscá «las demás filas siguen sin capturas» y «5,2–5,5:1».
- En `D4-sudamerica.md` buscá «No pude ver animaciones (sin capturas ni videos)».
- En `vanguardia/SINTESIS-vanguardia.md` buscá «Tabs y YNAB usan justo eso».

Un detalle para el autor: al agregar imágenes en esos archivos, que los pies en cursiva no repitan «hasta el 6 oct… ahora» ni «5,1–5,5:1» sin la cláusula del set. Así no se reabren los hallazgos 5 y 6. Eso ya cae fuera del diff `af03c1a..4f6b7e7`, y no lo revisé.
