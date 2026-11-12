## 1. Lo que te pasó ayer: dos caminos, y no sé cuál fue
Dos agentes buscaron, cada uno por su lado. Cada camino que encontraron lo repitió otro agente desde cero, con la versión de tu enlace y con la de hoy. Todo en Chromium, no comprobado en iPhone.

**Camino 1: «Ya pagué» antes de armar el plan (es D1).**
- En el recorrido de Hoy tocás «Ya pagué» (el recorrido lo ilumina) y después armás el plan con tus deudas.
- Al terminar, «Todas mis deudas · pagado el 2» aparece en el último paso y en Deudas, y «Este mes pagás» suma ese pago más los pagos de las deudas nuevas.
- Le pasa a cualquiera que haga eso. **Pero el total de deudas queda bien: lo que se suma es el pago del mes.**

**Camino 2: el prototipo abierto dos veces.**
- Necesita dos copias abiertas a la vez, por ejemplo dos pestañas. En una hacés la bienvenida otra vez mientras la otra está en Armá tu plan, y después una se recarga.
- Al terminar queda «Todas mis deudas» y el total da **200 mil exactos**, como dijiste.
- No sé si el visor de claude.ai deja dos copias compartiendo los datos.

**Para saber cuál fue:**
1. ¿Tocaste «Ya pagué» antes de armar el plan?
2. Lo que viste sumado, ¿fue «Debés en total» o «Este mes pagás»?
3. ¿Tenías el prototipo abierto en dos lugares?

## 2. K: construido, falta que lo pruebe otro
Está en una rama aparte, todavía no en tu enlace.
- «Todas mis deudas» se quita sola cuando hay alguna deuda tuya: al guardar una deuda en Deudas, al terminar Armá tu plan (eso cubre el camino 2), al abrir la app y al restaurar un archivo.
- Los pagos que le anotaste quedan en el historial con su nombre.
- **Lo que pediste cuidar, «que no se haga una mala mate»:** la app cuenta lo que anotás. Ejemplo: bienvenida con 100 mil, anotás «Ya pagué» 20 mil (quedan 80 mil), y después agregás solo una tarjeta de 50 mil. El total pasa a 50 mil, no a 130 mil. Si te faltan deudas por anotar, el total baja hasta que las anotés. ¿Es lo que querés?
- **Regla que agregué al construir:** si a «Todas mis deudas» le cambiás el nombre o el saldo en su hoja, la app entiende que ya es tuya y no la quita. ¿Te parece?
- No toqué la fusión del respaldo entre teléfonos, porque es la parte más delicada. Lo que llega de otro teléfono se arregla la próxima vez que abrís la app.
- **Esto no arregla el camino 1.** Ese es D1, abajo.

## 3. L: construido, falta que lo pruebe otro
- Desde el último paso, «Cambiar» abre el paso del pago con el botón «Volver a tu plan», que te devuelve directo.
- Las deudas del último paso se tocan para cambiarlas. «Guardar cambios» y «Cancelar» te devuelven al último paso.
- **Agregado al construir, probalo en el iPhone:** si abriste algo desde el último paso, «‹ Atrás» y el gesto de atrás también te devuelven al último paso. Creo que, si no, el gesto saltaba varios pasos para atrás, pero no lo comprobé.
- Corregí un error mío: la fila de una deuda quitada con un pago (la de D1) parecía tocable y no hacía nada. Ahora no tiene «›».
- **«Dinámico»:** el botón ya cambia según de dónde venís: dice «Volver a tu plan» solo si viniste del último paso, y si no, «Siguiente». Si querés más, tengo dos variantes:
  - que diga el monto mientras escribís: «Ver mi plan con ₡20,000 al mes»;
  - que diga si cambiaste algo: «Volver a tu plan» si no tocaste nada, «Ver mi plan nuevo» si sí.
  - ¿Alguna, o lo dejamos así?

## 4. D1, explicado con un ejemplo
Bienvenida: debés 300 mil y pagás 30 mil al mes. En Hoy anotás «Ya pagué» 30 mil a «Todas mis deudas». Después armás el plan: tarjeta de 200 mil (mínimo 15 mil) y préstamo de 100 mil (cuota 12 mil), sin nada de más.

**Lo que dice la app hoy:** «Este mes pagás ₡57,000»: los 30 mil que ya pagaste más 27 mil que te vuelve a pedir. Hoy te pide 15 mil el 15 y 12 mil el 20. Si esos 30 mil ya eran para esas dos deudas, la app te pide pagar dos veces. Es lo que asustó a las 10 personas simuladas.

**Las opciones (ninguna cambia el total que debés):**
- **a) Dejar los números y cambiar solo la frase.** Sigue pidiendo 27 mil de más. Es la primera columna de la hoja, con la frase de hoy.
- **b) Lo pagado este mes cuenta como el pago del mes del plan nuevo.** «Este mes pagás ₡30,000», y Hoy dice «todo lo de este mes está pagado».
  - Riesgo: si los 30 mil fueron todos a la tarjeta, el préstamo queda sin pagar y la app no avisa.
  - Si pagaste menos de lo que pide el plan, falta una regla para saber a cuál deuda va lo que falta.
  - La fecha de fin se tiene que correr un mes, y la prueba de la matemática se ajusta.
- **c) Preguntar a cuál deuda fue el pago.** Es lo más exacto, pero agrega una pantalla en Armá tu plan, que es donde peor le fue a la gente. En la hoja sale el caso «todo a la tarjeta» (₡42,000). Si lo repartís mitad y mitad, da ₡30,000.
- **d) Repartir el pago solo, según los pagos de cada deuda.** Inventa a dónde fue la plata y puede dejar mínimos sin cubrir.

**Mi recomendación:** b cuando lo que pagaste alcanza para el mes del plan nuevo, y preguntar como en c solo cuando no alcanza.
- **Su riesgo, en tu mismo ejemplo:** 30 mil alcanzan para los 27 mil, así que aplica b. Si los 30 mil fueron todos a la tarjeta, la app dice «todo pagado» y el préstamo queda sin pagar.
- La idea es de un agente y no está probada con personas.

**Sobre la hoja de D1:**
- Es de antes de L, por eso las filas no tienen «›».
- Las columnas b, c y d son maquetas: los montos del mes son los de cada regla, pero las frases son las de hoy. Por ejemplo, «porque ya anotaste pagos distintos a tu plan» no calza.
- En b, la fecha «noviembre de 2027» es la de hoy, sin corregir. Hecha bien, dice diciembre.

## 5. «Centrala»: ¿cuál de estas?
Te mando dos hojas: la primera con A, B, C y D, la segunda con A, B+C y D+C.
- **A:** como está hoy.
- **B:** el número y la etiqueta, juntos, centrados en la tarjeta.
- **C:** la etiqueta alineada a la mitad del número.
- **D:** B más «TU PLAN» centrado.
- La segunda hoja agrega B+C y D+C.

**Lo que hay que saber para elegir:**
- Hoy la etiqueta queda unos 4 px más arriba que la mitad de los números. C lo corrige. Te recomiendo C, sola o junto con B.
- Con B o D, «al mes, a tus deudas», que va justo debajo, sigue a la izquierda.
- A 320 px la etiqueta va debajo del número: ahí C no cambia nada, y B y D sí centran.
- Medido en Chromium, no comprobado en iPhone: la letra del iPhone puede mover un par de píxeles.

## 6. Lo que sigue
- Otro modelo está escribiendo las pruebas de K y L leyendo solo el spec. También corren una revisión del código buscando errores y las pruebas de siempre.
- Cuando pasen, subo la versión y la publico en el **enlace de prueba**, no en el tuyo.
- Después va la coma de miles (M), aparte.
