### S. Cómo se construye la lista aprobada (O, P y Q; plan del 3 oct)

Base: las respuestas de Wilmer del 3 oct (O, P, Q) a los 11 arreglos y a D1–D11, más M. Plan detallado, con cada hallazgo de las dos críticas: `docs/investigacion/2026-10-03/lista-6l/plan-final.md`. Lo marcado **(espera)** no entra al código hasta que Wilmer conteste: textos T1–T9 y preguntas P1–P9 de `para-wilmer.md` en la misma carpeta.

**Arreglos**
- **1 · La deuda de la bienvenida no dice «cuota» ni «mínimo».**
  - Con «Todas mis deudas» o «Faltan de anotar», las filas dicen «₡150,000 al mes · 20% · toca pagar el 15». El 20 % supuesto se queda (A F1).
  - Tu plan y «Cambiar mi pago» usan el plural («Tus pagos»).
  - Con lo de más, la fila dice «₡20,000 + ₡5,000», sin palabra.
  - Su hoja y su formulario dicen «Pago al mes» (T1, espera).
  - El tipo «Préstamo» y la póliza de su hoja no cambian.
  - Si se vuelve tuya (K-5), es un préstamo y dice «Tu cuota».
- **2 · El día que toca pagar es el del mes.** En un mes de 30, una deuda del 31 dice 30 en toda la app. Donde se escribe el día (el campo y la fila «Día de pago» de Ajustes) se ve el dato, 31 (P9, espera).
- **3 · Va dentro de D5:** el paso 4 dice «Tu plan empieza por…» solo con el plan armado y ese mismo camino.
- **4 · Progreso.**
  - Se quita «Tu primer sticker llega con tu primer pago»: contradice las dos cajitas que muestra, que se ganan sin pagar. Esto corrige A F4.
  - La tira se desliza de lado con los 26 stickers: primero los ganados, después los que siguen y al final las sorpresas sin ganar, que se ven como en el álbum (sin nombre ni avance).
  - Al abrir, se ve lo mismo que hoy, sin animación. Cada cajita encaja y la cuarta asoma un poco.
  - El sticker que cae, cae en la cajita que se ve. La página no se mueve de lado.
- **5 · Con todo pagado**, si alguna deuda vence el mes que viene antes del día de pago, la tarjeta dice solo «Todo lo de este mes está pagado». No sale «Nada más que hacer…» ni el total (P9, espera).
- **6 · El consejo del recorrido no abre con un dedo en la pantalla** (`SW_APOYADO`).
  - Abre al soltar el dedo, o a los 6 s aunque el teléfono no avise que lo soltaste.
  - Si al soltar lo iluminado quedó fuera, se trae.
- **7 · Al cerrar una hoja abierta desde el recorrido, la página se queda donde estaba** (`SW_BRINCO`).
- **8 · «Faltan N», el calendario y «Terminás en» cuentan igual (P2, espera).** Recomendado:
  - Lo de más nunca va a una compra a cuotas. Si solo quedan compras a cuotas, lo de más queda libre.
  - Todo cuenta las cuotas de la tienda.
  - Cambian `rank`, `simulate` y `mathcheck.py` en el mismo commit (regla 10), y una frase (T9). Corrige la segunda mitad de A «Minicuotas D1».
- **9 · En una compra a cuotas, «Ya pagué» no deja anotar más que el saldo.**
  - Sale el aviso de «Me cayó plata extra». Con una sola deuda, el aviso es «{name} debe {balance}.» (T2, espera).
  - Los préstamos al 0 % no cambian.
- **10 · Los tres campos del día del mes son una lista 1–31:** la deuda en Deudas, el paso 1 y el día de pago de Ajustes. En iPhone abre la rueda nativa.
  - Una deuda nueva arranca sin día. Guardarla sin día muestra «El día que toca pagar va del 1 al 31.» Hoy Deudas la guardaba en el 1 sin avisar.
- **11 · Cuando lo de arriba no es claro, no se dice «la que cobra más intereses».** Pasa cuando otra deuda tiene la misma tasa máxima o cuando esa tasa es supuesta («No la sé» o el 20 % de la bienvenida).
  - Si los dos órdenes coinciden: «Da casi igual por cuál empecés…» en el paso 4, «Con tus deudas, los dos órdenes cuestan casi lo mismo…» en Deudas, y la línea de la más pequeña en Tu plan.
  - Con 3 o más deudas, el paso 4 dice «Es la más pequeña.» (T7, espera).

**D1–D11**
- **D1 (e) · Un pago a la deuda de la bienvenida anotado antes de armar el plan** se guarda marcado. Lo que pasa depende de cuánto falta del pago del mes, después de restar lo pagado:
  - **Nada:** el mes queda cubierto. Hoy dice «Todo lo de este mes está pagado».
  - **Alcanza para los pagos de las otras deudas:** el plan reparte lo que falta (P1a, espera).
  - **No alcanza:** Armá tu plan pregunta «¿A qué deuda fue?» antes del último paso. Con una sola deuda posible, no pregunta.
  - En los tres casos:
    - Las fechas del paso 2, del paso 5, de Deudas y del calendario corren un mes para las deudas cubiertas.
    - El paso 5 dice «Este mes pagás {lo pagado}:».
    - La racha cuenta el mes.
  - Si «Faltan de anotar» se queda, el paso 5 la muestra con su pago, y se guarda lo que ese paso dice (P1b, espera; cierra el «Abierto» de Q).
  - Las compras a cuotas no quedan cubiertas (P1c, espera).
  - `monthPayments`, las fechas y `mathcheck.py` cambian juntos. El motor no cambia.
- **Pago a medias (P6, espera; cambia F):** lo anotado a una deuda que no llega a su pago del mes deja pendiente lo que falta este mes.
- **D2 · «Más abajo» se va sola a los 6,5 s** y no vuelve en esa pantalla. Antes de eso, bajar la esconde y subir la trae, como hoy.
  - No tapa los avisos de error.
  - El texto de la tarjeta del pago se puede tapar, como dice G (P4, espera).
- **D3 / 14 · Palabras que sirven sin salario** (`SW_NEUTRO`): «tu día de pago» o «te llega la plata» (P3, espera). Las horas de trabajo y «Día de pago» en Ajustes se quedan.
- **D5 · Paso 4: el título y su porqué, y dos botones del mismo tamaño** que nombran cada camino (T8, espera).
  - Un toque elige y pasa al paso 5, que abre con «Tu plan empieza por {name}».
  - Al revisar, el botón lleno es el tuyo.
  - Reemplaza «tocar selecciona, un botón» de 6e7 A y la fila «Mejor empezar por…» de A F4.
- **D6 · Ajustes queda como la opción a (Q).** Sin aviso al guardar (P7, espera). Si lleva aviso, sale solo si el dato cambió.
- **D7 · Compras a cuotas.**
  - Hoy: «Zapatos: última cuota este mes.» (T6, espera). Los nombres van con «y».
  - Después de guardar una compra a cuotas, la siguiente ya viene como compra a cuotas. Después de otro tipo, no cambia.
  - Con 2 o más, Deudas las junta en una fila «Tus cuotas · {amount} al mes» con «La próxima termina en {month}». Abre una hoja con las compras ordenadas por cuál termina primero. El mes sale de la misma cuenta que 8.
- **D8 · Al agregar una deuda desde Deudas, lo de más se queda.** El pago al mes es el mayor entre el de antes y los pagos nuevos más lo de más, así que nunca baja (cumple K).
  - Antes de guardar, la hoja dice «Tu pago al mes pasa a {amount}.» si cambia (inglés T4, espera).
- **D9 · Sin deudas con intereses, las horas de Hoy cuentan las compras a cuotas.**
- **D10 · El botón de Hoy dice lo que hace:** «Anotar un pago extra» (T3, espera). La hoja, igual (P5, espera).
- **D11 · Sin cambio.** Corrige A F2: «English» es visible en toda la bienvenida; adentro, el idioma está en Ajustes.

**M · Coma de miles al escribir.**
- El campo de monto pone la coma de miles mientras escribís («520,000», sin símbolo) y pasa a teclado decimal.
- La coma o el punto que tocás es el decimal, con dos números como máximo.
- «520.000» por costumbre (P8, espera): recomendado que tres números después del separador sean miles.
- Lo pegado, dictado o sugerido se lee entero, como hoy (`num()`).
- Borrar el punto borra los decimales. El cursor no salta.
- El valor que trae el campo al abrir tiene la misma forma, así que abrir y guardar sin tocar no cuenta como cambio (v7.43).
- Fuera: tasas, cuotas que faltan, días, horas y el presupuesto aparte.

**Cómo se construye**
- **Cinco tandas, una versión cada una**, primero en el enlace de prueba:

  | Versión | Qué entra |
  |---|---|
  | v7.56 | Sin texto nuevo: 2, 5, 11 (sin T7), 4 (la frase), 1 (filas), D9, D7 (la siguiente compra), D2 |
  | v7.57 | Para probar en el iPhone: 6, 7, 10, 4 (la tira) |
  | v7.58 | Textos: 1 (hoja), 9, D10, D3, D8, D7 (frase), D6, 11 (T7), D5 con 3 |
  | v7.59 | Matemática: 8, pago a medias, D1, D7 (fila) |
  | v7.60 | M |

- **Un commit por cambio.** La prueba la escribe otro agente leyendo este spec, se ve fallar con v7.55 y va en `pruebas/lista6l/` (corredor `listatest.py`, `SOLO=` para una). La regla de matemática en Python para `mathcheck.py` también la escribe otro agente.
- **Interruptores** junto a `SW_DEDO` (23): `SW_APOYADO` (6), `SW_BRINCO` (7), `SW_NEUTRO` (14). Con `false`, la app vuelve a v7.55 en eso, y la prueba lo comprueba.
- **Cada tanda cierra igual:**
  - caché arriba;
  - la suite completa leída valor por valor;
  - `revisor-iphone` si algo se ve distinto;
  - `revisor-entrega`.
- **No comprobado en iPhone:** 6, 7, 10, 4 (la tira) y M.
