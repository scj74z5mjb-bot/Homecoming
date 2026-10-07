# Revisor de entrega · página «Opciones de interfaz» (7 oct 2026)

**Veredicto: no se entrega todavía.** Cuento: 1 bloquea / 9 arreglar / 5 notas. Repitió las mediciones en las copias F1–F3 y probó la página en Chromium y en WebKit de Playwright (no es Safari de iPhone).

**Bloquea.** 1. El visor de imágenes cortaba F1 (imagen en x=−171 sin poder desplazar, a 390 y 320, en los dos motores): centrado con `overflow:auto`. Arreglo: sin centrado, `margin:auto` en la imagen.

**Arreglar.** 2. La tabla medía 520 px en un contenedor de 358 y las columnas quedaban fuera sin pista. 3. «En la lista se desliza la fila» era falso para F2 y F3 (no tienen gesto ni botón) y «el mismo contenido en filas» también. 4. «Sale ¿Ya pagaste?»: las maquetas muestran «Ya pagué». 5. La cita del aviso de tasa estaba inventada; el texto real es «Supuse un {rate} % de interés al año. Si sabés tu tasa, cambiala en Deudas.». 6. La banda de F3 casi no se achica con los datos de ejemplo; la imagen «pegada arriba» usa un Hoy más largo sin decirlo. 7. Faltaba la fila 390×664 (6/3/5), la más probable en el iPhone de Wilmer. 8. «Las medidas las repitió el revisor al píxel» era engañoso (aquel revisor midió antes de igualar); «pedí al revisor ser más duro» no tiene rastro. 9. Demasiados pedidos (6 preguntas, más 2, más la prueba), dos sobre hechos falsos: dejar tres. 10. Faltaba «no comprobado en el visor de claude.ai».

**Notas.** F1 no tiene arte y no se decía; «Hoy de F1 con Deudas en sobres» no está construida; «reducir movimiento» queda chica y pegada (no «quieta»); `rgba` del visor fuera de los tokens; «Cómo llegué aquí» no era lo último y no nombraba los skills; `aria-label` repetía el pie.

**Bien.** Las 6 cosas por pantalla coinciden con F-comparacion.md y con su medición; solo se esconde la fecha con menos de 700 px; en el SE, F1 y F3 muestran horas, pago y cajitas y F2 no; las imágenes calzan con sus pies; banda 160→112→64; recomendación como criterio; contrato de la página cumplido; voseo, sin modelos ni datos privados.

*Nota del autor: los 10 puntos y las 5 notas se aplicaron en `pagina-f/build_f.py` antes de publicar (versión 1, https://claude.ai/artifact/5o5xrqbCRB8MvHZPcpJV5u). Comprobado en Chromium y WebKit a 390 y 320, claro y oscuro: el visor arranca en x=12 y se desplaza, la tabla entra, quedan 3 preguntas, sin errores.*
