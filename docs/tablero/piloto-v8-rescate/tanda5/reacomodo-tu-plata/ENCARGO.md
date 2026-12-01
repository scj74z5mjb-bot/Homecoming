# Encargo · Reacomodo de «Tu plata» y del presupuesto por grupo (14 nov 2026)

Leé primero `../LEEME-REACOMODO.md` completo. Tu carpeta: `tanda5/reacomodo-tu-plata/`. Tus puertos: **8141** (v8) y **8142** (7.114).

## Cómo está hoy (v8, ejemplo «base», sin PRO)
De arriba a abajo: franja con «₡41,292 · Lo que te queda»; bloque de vidrio con «Por día ₡1,300» y «Hasta tu día de pago · 13 días»; bloque «Lo básico hasta tu día de pago ₡800,000 · te quedan de ₡800,000» con su barra; bloque «Tu mes» (Te llega al mes, Lo básico, Tus deudas, Ahorro de emergencia, Gastos del año, y abajo «Lo que te queda ₡41,292» y la nota del ✓); bloque «Gastos del año» («Los que llegan una vez al año», «Apartá al mes ₡28,708», «Ver los 3 gastos del año», «+ Agregar un gasto del año»); fila «PRO · Presupuesto por grupo».

Con el PRO encendido, el bloque de «Lo básico» crece dentro de Tu plata: cinco grupos (Casa, Comida, Pasajes o gasolina, Familia y salud, Gustitos), cada uno con «de ₡320,000», «₡320,000», su barra y su flecha, y la fila «Lo básico al mes · Cambiar montos, colores y emojis · ₡800,000».

Lo que sobra hoy: ₡41,292 sale dos veces; ₡800,000 tres veces (cuatro con el PRO); ₡28,708 dos veces; cada grupo dice su monto dos veces. Son cinco bloques para una sola cuenta.

## Propuesta ordenada: «Una sola cuenta»
La pantalla queda en franja, bloque de vidrio y UN bloque: «Tu mes».
1. Franja y bloque de vidrio («Por día», «Hasta tu día de pago»): igual que hoy.
2. El bloque «Lo básico hasta tu día de pago» deja de ser un bloque. Su barra pasa a la fila «Lo básico» de «Tu mes», debajo del nombre. Lo que te queda de lo básico se dice con una frase que ya exista en el diccionario; averiguá cómo arma la app «₡X · te quedan de ₡Y» y proponé cómo queda en la fila sin repetir el monto cuando X = Y. Si el bloque de hoy abre algo al tocarlo, la fila tiene que abrir lo mismo; decí qué abre cada uno hoy.
3. El bloque «Gastos del año» sale de Tu plata. Su entrada es la fila «Gastos del año −₡28,708 ›» de «Tu mes». Comprobá qué abre hoy esa fila y qué abre «Ver los 3 gastos del año». «+ Agregar un gasto del año» tiene que quedar a un toque dentro de esa pantalla; si hoy no está ahí, llevá el botón que ya existe y anotalo.
4. En «Tu mes» sale la última fila, «Lo que te queda ₡41,292», con su raya gruesa: es el número de la franja. La nota del ✓ se queda.
5. La fila del PRO queda al final, igual.

## Propuesta arriesgada: «El mes en una barra»
Todo lo de «Una sola cuenta», más una idea: la persona VE a dónde se va lo que le llega.
1. Arriba de las filas de «Tu mes», una barra de un solo renglón, del ancho del bloque. El ancho completo es «Te llega al mes». Se parte en segmentos proporcionales: Lo básico, Tus deudas, Ahorro de emergencia, Gastos del año y, al final, lo que te queda en albaricoque (`--apricot`), que es el color del número que manda.
2. Cada fila lleva un punto del color de su segmento: las filas son la leyenda. Ningún texto nuevo.
3. Colores: solo tokens que ya existen (mirá los del anillo de Deudas y los de los grupos del PRO; decí cuáles usás y por qué). Vecinos distinguibles: medí el contraste entre segmentos vecinos y contra el bloque, de día y de noche.
4. Medidas de partida: alto 12 px, separación de 2 px entre segmentos, ningún segmento de menos de 6 px (si el monto es muy chico, se pinta de 6 px y los demás ceden; decilo), extremos con el radio chico del sistema.
5. Al entrar a la pestaña, los segmentos crecen de izquierda a derecha una sola vez (600 ms o menos). Con «reducir movimiento», aparecen ya puestos.
6. Tocar un segmento hace lo mismo que tocar su fila (zona de toque de 44 px de alto aunque la barra mida 12).
7. Casos que hay que mostrar: lo que te queda en 0, lo que te queda negativo (la app ya tiene ese estado: mirá qué muestra hoy y no inventés un color de alarma), sin gastos del año, sin ahorro, sin deudas, montos largos (₡11,162,200), y 320 px.

## El presupuesto por grupo: «El presupuesto vive dentro de Lo básico»
Vale para las dos propuestas. Hoy el PRO alarga Tu plata. Propongo que el PRO dé profundidad y no largo.
1. Con el PRO encendido, Tu plata se ve igual que sin PRO: los grupos ya no salen ahí. Solo cambia la fila del final («Presupuesto PRO · Activo ›»).
2. Los grupos se ven en la pantalla que abre la fila «Lo básico» de «Tu mes». Decí qué pantalla u hoja es hoy y qué trae. Arriba van los grupos como filas (nombre con su punto de color, lo que le queda en grande, su barra, flecha); después, lo que esa pantalla ya trae.
3. En cada grupo, «de ₡320,000» se muestra solo cuando es distinto de lo que le queda. Es una regla nueva de qué se muestra: anotala para el voto de Wil y mostrá los dos casos (sin gastos anotados y con gastos anotados).
4. En la propuesta arriesgada, esa pantalla abre con la misma barra, ahora partida por grupo con el color de cada grupo: es el segmento «Lo básico» de la barra del mes, abierto. Si un grupo se pasó de su monto, mirá cómo lo muestra hoy la app y respetalo.
5. Si la capa no puede mover los grupos a otra pantalla porque la app los pinta solo dentro de Tu plata, armalo clonando los nodos ya pintados y pasando el toque al original escondido, y decilo con esas palabras.
6. Para encender el PRO en la maqueta: mirá `proOn()` y `S.pro.on` en el código y cómo lo hacen las pruebas (`$HC_SCRATCH/wv8/pruebas/`). Para tener gastos anotados en un grupo, usá la función de la app que los anota.

## Estados para capturas y medidas
Sin PRO y con PRO; sin gastos anotados y con gastos anotados en dos grupos; sin gastos del año; lo que te queda en 0 y negativo; sin deudas (estado vacío por el camino real); nombres y montos largos.

## Qué quiero ver al final
- Para cada propuesta: Tu plata entera a 440, 390 y 320, de día y de noche, sin PRO y con PRO; la pantalla de «Lo básico» con los grupos; y la pantalla de gastos del año con «+ Agregar».
- Las tablas de `MEDIDAS` del LEEME. En especial: cuántas veces sale cada monto antes y después, cuántos bloques, y el alto total a 440 y a 320.
- Qué decisiones son de Wil. Yo ya veo estas: quitar la fila «Lo que te queda» de «Tu mes»; cuándo se muestra «de ₡X» en un grupo; y la barra. Si ves otra, decila.
- Tu opinión sin adornos: qué propuesta se ve mejor, qué se ve mal en cada una y qué harías distinto.
