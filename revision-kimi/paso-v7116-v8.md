# Paso de v7.115/v7.116 a v8

Preparación de comprobaciones posteriores a la unión. Se compararon únicamente los dos extractos del spec. Los detalles ejecutables están en `paso-v7116-v8.json`.

## Lo que debe seguir pasando

### 6cc · Datos dañados
- Conservar `.danado` y `.danado2`, no escribir el plan principal sin copia y borrar ambas con «Borrar todo».
- Mostrar el aviso aprobado con «Restaurar un respaldo»; no sincronizar el ejemplo de rescate al respaldo o calendario.
- **Matemática:** no; sí protege los datos desde los que se calcula.

### 6ca · Tasa no sabida
- Editar una deuda «No la sé» sin tocar la tasa conserva `d.apr`, meses, intereses y «Terminás»; la pista muestra esa tasa.
- **Matemática:** sí, tasas, intereses y meses.

### 6bz · Filas pagadas
- Deudas y «Tus cuotas» dicen «pagado el…» con la misma condición/fecha de `monthPayments`; un pago parcial no cambia el texto y el mes siguiente vuelve a «toca pagar».
- **Matemática:** no cambia cifras; depende de fechas de pago ya calculadas.

### 6by · N2 y F3
- Completar el pago de una N2 no adelanta «Terminás». Sumar interés/póliza no cubiertos solo con capital normal cero, saldo positivo y faltante de al menos una unidad.
- Mantener la excepción F4 y no reabrir deudas en cero.
- **Matemática:** sí, saldos, intereses y meses.

### 6bx · Atrás, ejemplos, marca, Ajustes y logros
- Atrás/adelante/atrás vuelve al mismo lugar; las rutas secundarias regresan a su origen.
- Ejemplos nuevos sin marcas salvo Riteve; nombres EN/ES fijados al cargar, sin traducir lo ya guardado.
- Marca de bienvenida sin rol botón ni foco; fuera de bienvenida recupera su acción.
- Ajustes general no se abre dentro de bienvenida/armado; campos individuales sí.
- Avisos en fila, sin destellos ni capas sobre hojas; logros no vistos sobreviven recarga una vez.
- **Matemática:** no; ids y cifras de ejemplos permanecen.

### 6bw · Quincenas y rótulo
- Sin deudas vivas, pagos regulares del período anteriores al día 1 pesan en la primera quincena y se excluyen de `w` para no duplicarse. Con deudas vivas no cambia.
- Mostrar «Pagadas ✓» / «Paid ✓» en ambos casos de `debtsDone`.
- **Matemática:** sí, distribución de montos entre quincenas; el total libre no cambia.

### 6bv · Destino de lo de más
- Con `more0`, nombres y meta salen de la primera lista útil del mes 2; sin `more0`, comportamiento previo. Ninguna cifra cambia.
- **Matemática:** no cambia cálculo, pero sí deuda objetivo del plan.

### 6bu · Campos, plan y logros
- Rechazo de pegado ambiguo; topes por moneda; confirmación de tasa >100; rango salarial; avisos persistentes y foco correcto.
- Fórmula B al corregir mínimo; fila `dueMin`; monto mínimo «paga todo» que satisface plan y filas; datos viejos intactos.
- Póliza menor que cuota; mínimo de una unidad con excepción de cierre exacto; `startAt`; días 1–31.
- Retiro selectivo de stickers al corregir en siete días; validaciones de «¿Y si…?» y porcentaje decimal; mensaje correcto de gasto sorpresa.
- **Matemática:** sí en topes/montos, presupuesto, `dueMin`, pago total, fechas, porcentaje y plan; validaciones de texto y logros por sí solas no cambian fórmulas.

### 6bt · Pago de otro mes
- Las cuatro listas usan día y mes corto para otro mes/año, sin año, con una sola función y formato EN aprobado.
- **Matemática:** fechas visibles; no cambia saldos.

### 6br · Logros con adelantos y hojas
- Adelantos ya iniciados reciben el logro «Al día» en `gave` para que Deshacer lo retire si deja de cumplirse.
- Un logro nunca queda sobre hoja/confirmación; avisos comunes conservan la excepción de 300 ms.
- **Matemática:** no cambia saldos ni cifras.

## Choques que faltan por decidir en la unión

1. **Ajustes como hoja — 6bx.4 contra 6v8.40 punto 7.** 6bx elimina la rama y dice que `shSettings()` sin campo no abre nada en bienvenida/armado. 6v8.40 dice «Ajustes como hoja (bienvenida y Armá tu plan) queda como está». Falta decidir si no existe, si queda la versión anterior o si solo se exceptúan hojas chicas de campos.
2. **Pago al mes en Ajustes — 6bu.7 y fila 24 contra 6v8.40.** La fórmula B necesita acceso comprensible al pago y la fila anterior lo incluía en Tus números; el nuevo bloque de seis datos lo omite. Falta decidir su ubicación sin violar «No se pierde nada».
3. **Atrás y jerarquía — 6bx.1 contra 6v8.1 fila 19.** 6bx prueba volver de una segunda hoja a la primera; v8 convierte gastos del año, ahorro y grupos PRO en pantallas y prohíbe hoja sobre hoja. Falta mapear cada antigua ruta a la nueva jerarquía y definir el origen esperado.
4. **Destino de lo de más — 6bv contra 6v8.31.** 6bv corrige la frase «Lo de más va a…» y `moreTo` con `more0`; el camino de v8 elimina esa frase y expresa la meta con una parada resaltada. Falta decidir cómo se comprueba la regla de mes 2 en la parada y en paso 5/¿Y si…? sin restaurar texto retirado.
5. **Fila `dueMin` — 6bu.8 contra 6v8.31.** 6bu exige que la fila de cada deuda muestre lo mismo que Tu plan; v8 quita la lista tradicional y mueve cada monto a una parada sin tasa. Falta decidir dónde vive el `dueMin` y cómo se compara con «Sus datos» y calendario.
6. **Cuotas pagadas — 6bz/6bt contra 6v8.1 fila 32.** La v8 ya implementa día con `paid_on`; v7.116 exige `paidOn()` y mes corto para adelantos. Falta sustituir la implementación parcial por la regla completa y evitar dos formatos en las cuatro listas y «Tus cuotas».
7. **Nombres de ejemplos e inglés — 6bx.2 contra 6v8.11 c.** 6v8.11 deja explícitamente la lógica en App/v7.116. Al unir hay que conservar nombres aprobados, traducción al cargar y no renombrar guardados; falta decidir qué capa es la única dueña para no traducir dos veces.
8. **Inglés de `ins_bad` — 6bu.11 contra 6v8.25.** El texto v7.116 ya registra «Insurance must be less than the installment», y 6v8.25 dice que antes la base usaba «payment» y la capa impone «installment». Falta dejar una sola fuente y retirar la capa redundante sin volver a «payment».
9. **Tasa no sabida — 6ca contra 6v8.27/6v8.33.** 6ca conserva la tasa guardada al editar; las secciones v8 agregan aviso, tasa real igual al máximo y flujo de revisión. Falta definir el orden para que esas mejoras no reemplacen una tasa vieja al abrir/guardar.
10. **Logros y recorrido — 6bx.5/6br.2 contra 6v8.29/6v8.31.** Cambian pasos, destinos y ubicación del álbum, mientras v7 exige persistencia, fila y ocultamiento sobre hojas. Falta decidir qué eventos cierran cada recorrido nuevo y dónde se muestran los logros pendientes sin duplicarlos.
11. **Logo de bienvenida — 6bx.3 contra 6v8.28/6v8.30.** v8 cambia toda la escena y la geometría de la marca; v7 fija semántica no interactiva. Falta una comprobación de accesibilidad sobre la nueva escena, sin exigir igualdad píxel a píxel con la bienvenida retirada.
12. **Datos dañados y varias copias — 6cc contra 6v8.15.** Una regla protege copias dañadas y frena sincronización; la otra recarga cambios externos entre pestañas. Falta definir precedencia para que una copia sana no restaure/pise el dato dañado ni reactive sincronización antes de tiempo.

Ningún choque se resuelve aquí.
