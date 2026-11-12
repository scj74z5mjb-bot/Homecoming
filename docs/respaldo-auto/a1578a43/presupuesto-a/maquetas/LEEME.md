# Maquetas v3 de «Tu plata» (A con tres cosas de D)

21 imágenes PNG. Los nombres siguen el orden de `para-wilmer.md` (a, b, r1…r9, t, v), así que cualquier visor las ordena igual. Las de v1 y v2 están fuera de esta carpeta: `../trabajo-arreglos/maquetas-v1/` y `../trabajo-arreglos2/maquetas-v2/`.

| Imagen | Para qué |
|---|---|
| `a-antes.png` | Tu plata como está |
| `b-despues.png` | Con todo lo recomendado |
| `r1-tu-mes.png` | R1 |
| `r2-ver-de-donde-sale.png` | R2 |
| `r3-te-llega-al-mes.png` | R3 |
| `r4a-fila-del-ahorro.png`, `r4b-ahorro-al-tocar.png` | R4 |
| `r5a-tus-deudas-antes.png`, `r5b-tus-deudas-despues.png` | R5 |
| `r6a-sin-deudas.png`, `r6b-sin-deudas-ese-mes.png` | R6 |
| `r7a-aguinaldo.png`, `r7b-aguinaldo-noviembre.png` | R7 |
| `r8-total.png` | R8 |
| `r9a-consejo-antes.png`, `r9b-consejo-despues.png` | R9 |
| `t1-textos-recorrido.png`, `t2-textos-ingles.png` | Textos para aprobar |
| `v1-centimos.png` | Va incluido (decime si no lo querés) |
| `v2-despues-noche.png`, `v3-despues-320.png` | Va incluido |

**Cómo se leen en iPhone** (medido en cada imagen: `../trabajo-maquetas3/legibilidad3.json`):
- Una columna. Como máximo dos teléfonos, uno arriba del otro. Las capturas no se achican (deviceScaleFactor 2).
- La letra más chica de la app, en cualquier recorte, mide 14 px CSS, o sea 28 px en la imagen.
- Ajustada al ancho: 13.2 pt, y 15.9 en las de 320 px.
- Entera en la pantalla (Fotos, Archivos, el visor de una app): 11.5 pt o más en todas, con 724 pt de alto útil (el supuesto de Sonnet). Con 844 pt, 13.2 o más. La más alta mide 2.41 veces su ancho.
- Igual, `para-wilmer.md` dice «ampliala con dos dedos».

**Cómo se hicieron:**
- App: copia de `475c08b` (`../trabajo-arreglos/punta/app`), sin tocar `index.html`. «Después» es la misma app con `../trabajo-final/mock.js` (v3) inyectado en la página abierta; `window.__V` elige la opción.
- Chromium, http local en un puerto al azar, service workers bloqueados. 390×844 (320×568 en las de 320). Reloj fijo: 3 de octubre de 2026, 10:00 de Costa Rica (`r7b`: 15 de noviembre).
- Datos: ejemplo «base», nombre «Ana», recorrido visto, logros dados por ganados.
  - `r6a`: las 3 deudas en ₡0, sin pagos desde el 24 de setiembre.
  - `r6b`: las 3 en ₡0 y un pago de ₡50,000 a Carro hoy.
  - `v1`: salario ₡452,317.48, lo básico ₡300,000, mínimo ₡55,500.50.
- Todo número y texto sale de la página; encima solo hay rótulos y marcas de color. Se escondieron el aviso «Logro nuevo» y la píldora «Más abajo», y en los recortes de página la barra de pestañas fija.
- Los recortes de hojas empiezan debajo de la manija y de las esquinas redondeadas, o entre dos renglones. Así no se ve una franja de la página de atrás.
- Consola: 0 errores.

**Para rehacerlas:** `cd ../trabajo-maquetas3 && python3 capturas3.py && python3 componer3.py`.

**No comprobado en iPhone ni en Safari.** La letra es la de Chromium en Linux y puede partir distinto a 320. Por ejemplo, «Te llega al mes» usa 113 de sus 116 px.

## Lo que no se arregló de las dos revisiones, y por qué

Lo arreglado está en `../diseno-final.md`, sección 9d.

| Hallazgo | Qué queda | Por qué |
|---|---|---|
| Sonnet 5: 6 de las 9 preguntas (R2, R4, R5, R6, R7, R9) no son «las tres cosas de D» | Siguen las 9 | Cada una cambia algo que se ve o cómo funciona, y la regla 1 pide que Wilmer lo apruebe. Para que no lo bloqueen: «sí a todas»; solo R1, R6 y «Your month» son indispensables; las demás, sin respuesta, quedan como hoy |
| Sonnet 2: céntimos como pregunta de sí o no | Queda como «va incluido, decime si no lo querés» | El revisor aceptaba las dos formas, y esta no suma una pregunta. Ya no dice «falso», y dice qué cambia y cuánto da la cuenta exacta |
| Sonnet 1: la fila dice «este mes» cuando la última deuda se pagó a fin del mes pasado | La fila sigue con «Tus pagos de este mes» | Cambiarlo pide un texto nuevo. El «mes» de la cuenta es el período de pago, el mismo que nombra el recibo («del 24 de septiembre al 24 de octubre»). Se le dice a Wilmer en R6. Lo que sí cambió es la hoja que abre la fila (historial) |
| revisor-iphone: «Comes in each month» en 2 renglones a 320 y 360 | Ahora es «What comes in each month», en 2 renglones también a 390 (fila de 80 px; antes 55) | Es el texto que pide D3 en la lista de 6l, y Sonnet pidió una frase con sujeto. No se sale nada. Si Wilmer quiere uno más corto, se elige junto con D3 |
| Medido en v3: en inglés, a 320, con ahorro de $50 o ₡500, «Set aside your emergency savings» pasa de 2 a 3 renglones (103 → 129 px) | Igual | «a month» va pegado al monto (espacio duro) y es más ancho que «$50». Es lo mismo que pasa hoy en inglés a 320 con ₡60,000. Nada se sale ni se parte |
| revisor-iphone: lo que ya estaba así en la punta (en `r7a`, el renglón corto junto al dibujo; el recibo a 320 con «Lo básico (tu cálculo)» en 4 renglones y «Gastos del año…» en 6; «LO QUE TE QUEDA» en 2 renglones a 320; el campo dice «1450000» sin comas) | Igual | No lo causa este diseño ni lo pide 6l R; cambiarlo sin pedido rompe la regla 1. El campo sin comas va con M (coma de miles) en la lista de 6l |
| revisor-iphone: «Te llega al mes» a 320 usa 113 de 116 px | Igual | No se puede medir sin iPhone. Anotado como riesgo en `diseno-final.md`, sección 6 |
| revisor-iphone: en `r3`, el título de la hoja queda a unos 5 px del borde del recorte | Igual | Subir el recorte deja ver las esquinas grises de la hoja, que el mismo revisor marcó. No se corta nada |
| Sonnet, «lo que no pude revisar»: la suite entera, R6 (b) y el paso 3 de Armá tu plan | Igual | La suite y el paso 3 se corren al construir (`diseno-final.md` §7; r05). R6 (b) es otra tanda. Lo demás de esa lista sí lo medí: sin salario, ,5 exacto y las «no» de R3 y R5 |
| Los dos: iPhone y Safari | No comprobado en iPhone | No hay WebKit aquí |
| Los dos: `revisor-entrega` (regla 12) | Sin correr | Desde este agente no se puede lanzar otro; lo corre el orquestador antes de mostrárselo a Wilmer |
