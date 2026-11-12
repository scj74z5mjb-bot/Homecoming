# Revisión v7.33–v7.34 · lente PANTALLAS

Revisado: `app/index.html` del commit HEAD 585fc6a (copia congelada en `scratchpad/revision-734/head/app/`), porque durante la revisión el árbol de trabajo cambió sin commit (ver nota al final). Reloj fijo 2026-09-28 10:00 CR.

## Qué se corrió
- `cap.py`: 372 pantallas (Tu plata, paso 2, paso 3, paso 5, «Cambiar mi pago») × 320/360/390 × claro/oscuro × ES/EN × base/tight/split × lo básico normal / 0 / «no alcanza» / «ni con mínimos». Capturas en `capturas/`, medidas en `medidas.json`.
- Mediciones automáticas en cada una: ancho del documento, elementos que se salen del ancho, recortes (`scrollWidth>clientWidth`), superposición de hijos en filas (`.row-btn`, `.brk-row`, `.wz-row`, `.two`), contraste de todo texto con fondo real.
- `crop.py`: recortes de «Tu plata» (tarjetas nuevas) a 320 y 390 en los dos temas y los dos idiomas (`capturas/recorte/`).
- Pruebas puntuales: `step2.py` (línea del paso 2 con 7 montos en 6 ejemplos), `never.py`/`never2.py` (plan que no termina), `flow.py` (tema, recargar, filas que llevan a otro lado, recorrido), `tour.py` (recorrido de Tu plata a 320×568, 360×640, 375×667, 390×844), `s3.py` (paso 3, rama «volvé al paso 2»), `ess.py` (hoja de lo básico, ✓), `sum.py` (fila «Tus deudas» contra Hoy), `set.py`/`onb.py` (Ajustes y bienvenida con la línea de quincena).

## Lo que está bien (medido)
- 0 pantallas con scroll horizontal, 0 elementos fuera del ancho, 0 recortes, 0 superposiciones en las 372.
- 0 errores de consola.
- Contraste de todo el texto nuevo ≥ 4,5:1 (oscuro: 9,0 gris y 8,4 verde del ✓; claro: 6,6 y 6,9).
- Los ✓ se ven sin tachar: la fila usa `.ok` (verde, negrita), no `.done` (tachado).
- Filas de dos campos en Ajustes alineadas abajo a 320/360/390, ES y EN (bordes inferiores iguales).
- Tema en el paso 2 y 3 conserva lo escrito.
- Sin lookbehind en el diff.

## Hallazgos (de más a menos grave)

1. **Paso 2: si la persona escribe el total, primero la felicita con un número falso** (media). `index.html:1566-1575`. Base, paso 2, escribir 520000 → «Con eso terminás unos 33 meses antes que pagando solo ₡435,500 al mes.» y después «¿Escribiste el total?…». Los 33 meses salen de pagar ₡955,500. Justo el error que el spec quiere atajar recibe primero un premio. Debería salir solo el aviso, o el aviso primero y sin la frase de meses.

2. **«Cambiar mi pago» no avisa cuando el plan no termina** (media). `index.html:1751-1753`. Con la Tarjeta BAC en ₡12,000,000 y un mínimo de ₡100,000, abrir la hoja y escribir 0: solo dice «En total: ₡480,000 al mes.» y deja guardar. El paso 2 con los mismos datos dice «Escribí por lo menos ₡256,000 aquí». CLAUDE.md (estado v7.33) dice que «Cambiar mi pago» «avisa si el plan no termina». La tarjeta de Tu plan avisa, pero solo después de guardar.

3. **Tu plata, «no alcanza»: la lista manda a apartar lo que no hay** (media). `index.html:1350`. Base con lo básico subido hasta que falten ₡50,000: arriba «No alcanza por ₡50,000… podés bajar el ahorro»; abajo «Apartá para imprevistos ₡60,000 ›». En tight: «Short by ₡43,000» y «Set aside for surprises: what you can». Las dos tarjetas se contradicen.

4. **La tarjeta «Lo que te queda» es larga y repite** (media). `index.html:1343-1344`. A 320 px mide 442 px (483 en EN), con 7 bloques: periodo, por semana, por día, para qué es, quincena y el enlace. El «por semana» vuelve a salir en la lista («Lo que te queda: unos ₡9,000 por semana»). Además el periodo usa `r_lead` («Así sale, con lo que anotaste…»), que habla del recibo que aquí no está. Espaciado irregular: se alternan hint de 13 px y body de 15 px sin margen, y «Por semana» queda pegado al periodo. Nota: el árbol sin commit ya la recorta; ver la nota al final.

5. **Recorrido de Tu plata a 320×568: la ventana ilumina solo el título** (media-baja). `index.html:1422`. Visible de #moneyCard: 12 % a 320×568, 30–39 % a 360×640 y 53–62 % a 375×667. De #payOrder: 13 %, 30 % y 50 %. A 390×844 se ve 100 % y 92 %. A 320×568 se ve solo «LO QUE TE QUEDA», con el número tapado por la barra de pestañas (capturas `x_tour1/2_320x568.png`). Viene de la tarjeta larga: apuntar a `#moneyCard .big` o acortarla.

6. **«Tus deudas» en la lista no coincide con Hoy si se pagó más de lo planeado** (baja-media). `index.html:1349`. Base, con el pago de la Tarjeta BAC de septiembre en ₡400,000: Hoy dice «ya pagaste ₡540,000 de ₡755,000» y la fila dice «Tus deudas ₡520,000». La fila lleva a esa misma lista de Hoy. El paso 5 tiene la misma forma: «Total al mes» (S.budget) y justo debajo «Este mes pagás {mpSum}».

7. **Paso 2: el dato no va «arriba y en grande», y {mins} sale dos veces seguidas** (baja). `index.html:1612`. El dato va como `.lead` de 15 px y la pregunta como h1 de 29,6 px, que repite «₡435,500». El spec pide el dato en grande.

8. **Paso 2: «unos 52 meses antes» en vez de `monthsLabel`** (baja). `index.html:1573`. El spec pide {n} con `monthsLabel`. Con house y 500000 sale «unos 52 meses antes».

9. **«Nada por ahora» pegado al campo** (baja). `index.html:1613`. Medido a 320: borde de abajo del input = borde de arriba del botón (0 px). Se ve como parte del campo.

10. **Sin gastos básicos, tres llamados a lo mismo en una pantalla** (baja). `index.html:1342,1348` y la tarjeta del ahorro. «Agregar gastos básicos» en la tarjeta de arriba, en la fila «Lo básico —» y otra vez en «Ahorro de emergencia».

11. **Con lo que queda > 0 pero menos de unos ₡4,300 al mes, la tarjeta queda muda** (baja). `index.html:1336,1344`. `weekAmount()` da 0, así que desaparecen «por semana», la frase «para qué es» y la de quincena, y tampoco sale la fila final. Queda solo el número.

12. **Bienvenida, salario a 320×568: el botón queda fuera de pantalla** (baja). `index.html:1223`. La línea de quincena lo empuja: «Ver mis horas» termina en y=592 con 568 de alto, y más abajo todavía con el teclado. Hay que hacer scroll para verlo.

13. **Recargar en Armá tu plan saca del asistente y pierde lo escrito** (media; viene de antes, fuera del diff). `wiz` no se guarda en ningún lado. Paso 2 con 30000 → recargar → `wiz===null`, vuelve a la app. CLAUDE.md: «recargar nunca saca al usuario… del armado del plan». journey.py solo prueba recargar en la bienvenida.

## Nota: el árbol de trabajo cambió durante la revisión (sin commit)
`git diff` muestra un `moneyTop` más corto: número, «Por semana: unos {week}, para lo que no está en lo básico.» y el enlace. Quita `mn_for`, `mn_quincena`, el periodo y `r_short_b`. Eso arregla el hallazgo 4, pero **se sale del spec 6e9 B**:
- quita «Es un cálculo: la app no ve lo que gastás» (B.1);
- quita la frase de quincena de Tu plata (B, «Quincena… en Tu plata»);
- en «no alcanza» ya no dice qué hacer, y la lista sigue mandando a apartar (hallazgo 3).

Si se hace commit, hay que actualizar el spec antes (regla 1).
