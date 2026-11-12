# Maquetas de «Tu plata» (A con tres cosas de D)

Son 13 imágenes PNG. Todas miden 1600 px de ancho o menos y los rótulos tienen letra de 40 px o más.

**Cómo se hicieron**
- **App:** `maqueta/app` es una copia de la punta `4d690b8` (`trabajo-final/punta/app`). `index.html` no se tocó. Al lado va `mock.js`, igual al de `trabajo-final/`.
- **Antes:** la app sin nada inyectado.
- **Después:** se pone `window.__V` y se inyecta `mock.js` en la página abierta. Sin `__V`, sale todo lo recomendado.
- **Navegador:** Chromium, por http local, con los service workers bloqueados.
- **Pantalla:** 390×844, de día, deviceScaleFactor 2. Las de 320 px usan 320×568.
- **Reloj fijo:** 3 de octubre de 2026, 10:00, hora de Costa Rica. El tercer cuadro de m08 usa el 15 de noviembre de 2026.
- **Datos:** el ejemplo «base», con el nombre «Ana», el recorrido visto y los logros dados por ganados, para que no salga «Logro nuevo». Los otros estados son los de `ESTADOS` en `trabajo-final/maqueta.py`.
- **Real:** todos los números y textos salen de la app o de la maqueta en vivo. No hay nada pintado encima, salvo las marcas de color y los rótulos.
- **Consola:** 0 errores.

**Lo que se quitó de las capturas**
- El aviso «Logro nuevo» y la píldora «Más abajo». En la app salen encima del contenido.
- En las capturas de la página entera, la barra de pestañas fija. En m10 una franja azul marca dónde va (de 764 a 844 px). En las capturas de una sola pantalla, la barra sí sale.

| Archivo | Qué muestra | Qué es real y qué es maqueta |
|---|---|---|
| `m01-donde-va-tu-mes.png` | P1, cuatro columnas a 390 px, de arriba hasta el final de la lista: Hoy, (a) `__V={}`, (b) `{label:'a'}` y (c) `{label:'c'}`. Debajo de cada una, las palabras de la pestaña: 264, 251, 261 y 263 | «Hoy» es la app. (a), (b) y (c) son la maqueta. Las palabras se contaron en la página, igual que en el diseño |
| `m02-ver-de-donde-sale.png` | P2. Antes: la tarjeta con «Ver de dónde sale ›» marcada y el recibo que abre. Después: la tarjeta sin la puerta, con «Tu mes» debajo | El antes es la app: tocar la puerta abre el recibo de verdad. El después es la maqueta |
| `m03-te-llega-al-mes.png` | P3. La lista con «Te llega al mes ›» marcada y la hoja «Lo que te llega al mes» que abre al tocarla (campo 1450000) | Las dos son la maqueta. El toque es real: la maqueta usa la hoja que ya existe (`settings`, `sSal`) |
| `m04-fila-del-ahorro.png` | P4. Antes: «₡60,000 ›» y la hoja «Agregué a mi ahorro». Después: «₡60,000 / al mes ›» (medido: «₡60,000» arriba y «al mes» abajo) y la pantalla después del toque, con la tarjeta del ahorro (₡1,800,000) a 198 px del borde | El antes es la app. El después es la maqueta, y la pantalla sale de un toque real |
| `m05-tus-deudas.png` | P5. Antes: «Tus pagos de este mes»; al tocar, la hoja sale sobre Hoy; al cerrar, la pestaña activa es Hoy. Después: «Al mes, en total»; la hoja sale sobre Tu plata y al cerrar seguís en Tu plata | El antes es la app. El después es la maqueta. La hoja se cerró tocando lo oscuro (`#shade`), no arrastrando. La pestaña de cada cuadro la dice la app (`today` y `savings`) |
| `m06-centimos.png` | P6, con salario ₡452,317.48 y mínimo ₡55,500.50 (`centimos_planilla`). Sin el arreglo: 452,317 − 300,000 − 55,501 = 96,816, pero el total, el número de arriba y Hoy dicen ₡96,817. Con el arreglo: todo dice ₡96,816 | Los dos cuadros son la maqueta. El de la izquierda usa `__V={centimos:false,terminadas:'c'}`: la lista nueva con la resta de hoy. Hoy no tiene esa lista; su tarjeta de Hoy (₡96,817) sí es igual a la de la app. La cuenta escrita debajo usa los montos que muestran las filas |
| `m07-sin-deudas.png` | P7. Antes, con las 3 deudas en ₡0: Hoy dice ₡41,292 y el recibo resta «Pago a deudas −₡520,000». Después, en el período en que pagaste la última (`terminadas_periodo`): «Tus deudas · Pagadas este mes ✓» y ₡41,292. Después, desde el siguiente día de pago (`terminadas_antes`): sin la fila, ₡561,292 en la lista, arriba y en Hoy | El primer cuadro es la app (saldos 0, 0 y 0). Los otros dos son la maqueta. El recibo de la maqueta en ese estado tampoco tiene «Pago a deudas» (medido; no sale en la imagen) |
| `m08-aguinaldo-ejemplo.png` | P8. Antes: la tarjeta con ₡1,450,000 y el reparto. Después: el campo vacío y sin reparto. Además, Hoy el 15 de noviembre de 2026 con el paso «01 Tu aguinaldo» | El antes es la app. En el después, `S.aguinaldo=0` se pone después de cargar el ejemplo, porque la maqueta no cambia los 7 ejemplos. El tercer cuadro une dos recortes de la misma página (el saludo con la fecha y «Tus próximos pasos»), separados por «⋯» |
| `m09-total-lo-que-te-queda.png` | P9. Antes: la lista termina con «Lo que te queda: unos ₡9,000 por semana.». Después: el total con su raya en tres estados: ₡41,292, «No alcanza por ₡108,708» y sin lo básico (sin total) | El antes es la app. Los tres después son la maqueta |
| `m10-consejo-despues-del-ahorro.png` | P9. Tu plata entera, antes y después. La raya roja marca dónde empieza el ahorro: 1,311 px hoy y 1,056 px después. La raya azul marca el borde de la primera pantalla (844 px) | El antes es la app y el después es la maqueta. Las alturas se midieron en la página, no en la imagen. Las rayas y la franja son marcas |
| `m11-ingles-320.png` | Textos en inglés, a 320 px y de noche. Antes: «WHEN YOU GET PAID, IN THIS ORDER», «₡60,000» y «What you have left: about ₡9,000 a week.». Después (`__V={incomeEn:true}`): «YOUR MONTH», «Comes in each month», «₡60,000 / a month» y «What you have left ₡41,292» | El antes es la app y el después es la maqueta. A 320 px, «Comes in each month» y «What you have left» van en dos renglones, sin partir palabras |
| `m-noche.png` | El después de noche, a 390 px, de arriba hasta el final de la lista | Maqueta, `__V={}`, con el tema oscuro de la app |
| `m-320.png` | El después a 320 px (320×568), de día, de arriba hasta el final de la lista | Maqueta, `__V={}`. No se sale nada: el ancho de la página es igual al de la pantalla. «LO QUE TE QUEDA» va en dos renglones por el dibujo de la billetera, igual que hoy |

**Lo que no se pudo mostrar igual al diseño, o hay que saber**
- **No comprobado en iPhone ni en Safari.** La letra es la de Chromium en Linux, no la de iOS.
- **La base no es `actual/app` (241cbc7).** El pedido general decía copiar `actual/app`, pero la lista de maquetas pide la punta `4d690b8`, y usé la punta. Entre las dos solo cambia Armá tu plan (12.1); Tu plata, Hoy y el recibo son iguales. La rama ya va en `475c08b`, que no toca `app/`.
- **En m04, la hoja «Agregué a mi ahorro» tiene el campo activo.** En el iPhone se abriría el teclado; en la captura no sale.
- **Diferencia en `mock.js`:** con `incomeEn` pone `f_salary` = «Comes in each month». El diseño (sección 4) dice «What comes in each month». No se ve en m11, porque ahí solo sale la fila. Hay que corregirlo antes de construir.
- **En m07, el período de pago y el mes del calendario no coinciden.** La fila dice «Pagadas este mes ✓» en el período del 24 de setiembre al 24 de octubre. Es el riesgo que el diseño ya anota (sección 6, P7).

**Archivos de trabajo:** `trabajo-maquetas/`.
- `comun.py`: el servidor y la carga de los datos.
- `capturas.py`: las capturas en `raw/` y las medidas en `medidas.json`.
- `componer_base.py` y `specs.py` (juntos, `componer.py`): arman las imágenes.

Para rehacerlas: `python3 capturas.py && python3 componer.py`.

**Cómo llegué aquí**
- **Supuse** que la lista específica manda sobre el pedido general. Por eso usé la punta y no `actual`.
- **Supuse** que se puede quitar la píldora «Más abajo» y el aviso de logros. Los dos tapan contenido.
- **Pesé más** que cada número salga de la página y no de mí. Todos los textos de las marcas y notas se leyeron en la página: m06 y m07 usan los montos medidos, y las alturas de m10 se leyeron en el navegador.
- **Revisé cada imagen al terminar.** Arreglé las marcas que tapaban la raya del total o el dibujo de la billetera, un rótulo que se salía de su columna en m01 y el anillo de foco del teclado que salía en m05 al cerrar con Escape.
- **Dudas:** en la letra de iOS los renglones pueden cortar en otro lugar, y eso no lo medí.
- **Skills:** revisé la lista. No usé ninguno, porque son imágenes PNG en una ruta fija y no llevan gráfico de datos ni página.
- **Revisor:** no pasé esto por `revisor-entrega`; lo decide el orquestador.
- **No toqué nada dentro de `/home/user/Homecoming`.**
