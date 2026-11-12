# Maquetas v2 de «Tu plata» (A con tres cosas de D)

19 imágenes PNG, en el orden de `para-wilmer.md`. Las de v1 están en `v1/` (no se leen en iPhone: hasta cuatro teléfonos por imagen).

**Cómo se leen en iPhone (medido en cada imagen, `../trabajo-maquetas2/legibilidad.json`):**
- Una columna. Como máximo dos teléfonos, uno arriba del otro. Las capturas no se achican (deviceScaleFactor 2).
- La letra más chica de la app en cualquier recorte mide 14 px CSS = 28 px en la imagen. En 828 px de ancho eso da 13.2 px por cada 390 px de ancho (pedido: 11 o más); en las de 320 px (688 de ancho), 15.9. Los rótulos van a 28–34 px: también 13.2 o más.
- Recortadas a lo que cambia, salvo `antes.png`, `despues.png`, `despues-noche.png` y `despues-320.png` (de arriba hasta el final de la lista).
- La app como está se rotula «Antes». «Hoy» solo nombra la pestaña.

**Cómo se hicieron:**
- App: copia de `475c08b` (`../trabajo-arreglos/punta/app`), sin tocar `index.html`. Después = la misma app con `../trabajo-final/mock.js` inyectado en la página abierta; `window.__V` elige la opción (letras de las preguntas).
- Chromium, http local en un puerto al azar, service workers bloqueados, 390×844 (320×568 en las de 320), reloj fijo el 3 de octubre de 2026 a las 10:00 de Costa Rica (`7b`: 15 de noviembre).
- Datos: ejemplo «base», nombre «Ana», recorrido visto, logros dados por ganados. `6a`: las 3 deudas en ₡0 sin pagos desde el 24 de setiembre. `6b`: las 3 en ₡0 y un pago de ₡50,000 a Carro hoy. `incluido-centimos`: salario ₡452,317.48, lo básico ₡300,000, mínimo ₡55,500.50.
- Todo número y texto sale de la página. Encima solo hay rótulos y marcas de color. Se escondieron el aviso «Logro nuevo» y la píldora «Más abajo», y en los recortes de página entera la barra de pestañas fija.
- Consola: 0 errores.

**Para rehacerlas:** `cd ../trabajo-maquetas2 && python3 capturas2.py && python3 componer2.py`.

**No comprobado en iPhone ni en Safari:** la letra es la de Chromium en Linux.
