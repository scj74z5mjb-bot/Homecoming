# Encargo · Reacomodo de «Deudas» e inventario de cifras repetidas entre pestañas (14 nov 2026)

Leé primero `../LEEME-REACOMODO.md` completo. Tu carpeta: `tanda5/reacomodo-deudas/`. Tus puertos: **8143** (v8) y **8144** (7.114).

## Cómo está hoy (v8, ejemplo «base»)
De arriba a abajo: franja con «₡16,220,000 · Debés en total», «En 3 deudas.» y «Ver deuda por deuda ›»; bloque «Tus deudas» con una fila por deuda (nombre; «mínimo ₡55,500 · 36% · toca pagar el 5»; saldo; flecha) y «+ Agregar una deuda»; bloque «Tu plan» («₡520,000 · al mes, a tus deudas»; filas «Tus pagos ₡435,500», «Lo de más ₡84,500», «Al mes, en total ₡520,000»; párrafo «Pagás ₡520,000 al mes: ₡84,500 más que tus pagos. Eso de más va a una sola deuda a la vez.»; párrafo «Lo de más va a Tarjeta. Terminás todo en unos 40 meses.»; filas «Cambiar mi pago», «¿Y si…?», «Revisar mi plan paso a paso»); bloque «Cuánto va a cada deuda este mes» con las mismas deudas otra vez (lo que va este mes a cada una) y la nota «Suman ₡520,000, tu pago del mes. Es la misma lista que abrís en Hoy con «Ver los 3 pagos del mes».»

Lo que sobra hoy: ₡520,000 sale cuatro veces; ₡84,500 tres veces; las deudas se listan dos veces; y el último bloque es, según su propia nota, una lista que ya existe en otra pantalla.

## Propuesta ordenada: «Una lista, un plan»
1. Franja y bloque «Tus deudas»: igual que hoy.
2. «Tu plan»: se quedan «₡520,000 · al mes, a tus deudas», las filas «Tus pagos» y «Lo de más», y el párrafo «Lo de más va a Tarjeta. Terminás todo en unos 40 meses.» Salen la fila «Al mes, en total» con su raya (es el número de arriba) y el párrafo «Pagás ₡520,000 al mes…». Buscá en la app dónde más se explica eso mismo (el «?» de arriba, «¿Qué es?», Armá tu plan, «Cambiar mi pago») y decilo; si no se explica en ningún otro lugar, decilo también: es una pérdida que Wil tiene que ver.
3. El bloque «Cuánto va a cada deuda este mes» sale de la pantalla. En «Tu plan», como primera fila de acciones, entra una fila con ese mismo título, «Cuánto va a cada deuda este mes ›», que abre la lista que hoy abre Hoy con «Ver los 3 pagos del mes». Compará las dos listas (filas, montos, total, nota) y anotá cada diferencia.
4. Orden de las filas de «Tu plan»: «Cuánto va a cada deuda este mes», «Cambiar mi pago», «¿Y si…?», «Revisar mi plan paso a paso».

## Propuesta arriesgada: «El camino a casa»
Idea: la lista de deudas ES el plan. La app se llama Homecoming y su marca es una «h» con una puerta. Las deudas se pagan en un orden; ese orden es un camino, y al final del camino está la casa.
1. Un solo bloque reemplaza a «Tus deudas», «Tu plan» y «Cuánto va a cada deuda este mes».
2. Las deudas van en el orden en que el plan las ataca (mirá cómo ordena la app según el camino elegido, bola de nieve o avalancha, y usá esa misma función; decí cuál). Una línea vertical a la izquierda las une, con una parada por deuda (el punto de color que cada deuda ya tiene).
3. Cada parada: nombre; debajo, la línea chica que hoy sale en «Cuánto va a cada deuda este mes» («mínimo ₡55,500 + ₡84,500 · toca pagar el 5»); a la derecha el saldo y la flecha. Tocarla abre la hoja de esa deuda, igual que hoy.
4. La parada que recibe lo de más va resaltada (es la deuda de «Lo de más va a Tarjeta»): proponé cómo, sin color nuevo y sin texto nuevo. La línea, de esa parada hacia arriba, va llena; de ahí hacia abajo, más suave.
5. Al final de la línea, la marca de Homecoming chica (las mismas formas de `.brand i`, hechas con CSS; no es una ilustración) y a su lado la frase que ya existe: «Terminás todo en unos 40 meses.» Si la app parte esa frase en una sola clave junto con «Lo de más va a…», usá la frase entera y decilo.
6. Encima de la línea, el encabezado del plan en un renglón: «₡520,000 · al mes, a tus deudas», con «Tus pagos ₡435,500» y «Lo de más ₡84,500» como dos datos chicos al lado o debajo. Sin «Al mes, en total» y sin el párrafo «Pagás…» (mismas notas que en la propuesta ordenada).
7. Debajo del bloque: las filas «Cambiar mi pago», «¿Y si…?», «Revisar mi plan paso a paso» y «+ Agregar una deuda».
8. Movimiento: al entrar a la pestaña, la línea se dibuja de arriba hacia abajo una sola vez y la marca aparece al final (600 ms o menos en total). Con «reducir movimiento», todo aparece puesto.
9. Casos que hay que mostrar: una sola deuda; ocho deudas con nombres largos (el camino no puede volver la pantalla eterna: medí el alto y, si pasa de dos pantallas a 440, proponé cómo se pliega); una deuda ya pagada este mes (✓); el plan que no termina (la app tiene ese aviso: mirá qué muestra hoy y qué va al final del camino en ese caso; no inventés texto); sin deudas (estado vacío por el camino real: se queda como hoy); deudas con póliza; y 320 px.
10. Cuidado con dos cosas. Una: cada parada muestra dos montos (lo que va este mes y el saldo); uno tiene que mandar y el otro ir chico, y hay que poder leerlos a 320. Dos: nada de fechas ni meses por deuda; hoy la app no los muestra y sería una cifra nueva.

## Inventario de cifras repetidas entre pestañas (segundo trabajo, corto)
Un script `repetidos.js` sobre la v8 de hoy, ejemplo «base», sin PRO y con PRO: recorre Hoy, Deudas, Tu plata y Progreso (solo la pantalla de cada pestaña, sin abrir hojas) y arma una tabla: cada monto o cifra visible (₡, horas, días, meses), con qué rótulo sale, en qué pestaña y cuántas veces. Después la misma tabla con tus dos propuestas puestas en Deudas. Quiero ver, por ejemplo, que «₡41,292» sale en Hoy como «Hasta tu día de pago» y en Tu plata como «Lo que te queda», y que en Tu plata «Hasta tu día de pago» muestra días. No arreglés nada fuera de Deudas: solo la tabla y una lista de «mismo número con dos nombres» y «mismo nombre con dos significados».

## Estados para capturas y medidas
Ejemplo «base»; una sola deuda; ocho deudas con nombres largos y montos largos (₡1,116,220,000); una deuda pagada este mes; plan que no termina; vacío; bola de nieve y avalancha.

## Qué quiero ver al final
- Para cada propuesta: Deudas entera a 440, 390 y 320, de día y de noche, y la lista que abre «Cuánto va a cada deuda este mes».
- Las tablas de `MEDIDAS` del LEEME: qué se quita y se mueve, toques, cifras repetidas, bloques y alto total.
- Qué decisiones son de Wil. Yo ya veo estas: quitar «Al mes, en total» y el párrafo «Pagás…»; sacar el bloque «Cuánto va a cada deuda este mes»; y «El camino a casa». Si ves otra, decila.
- Tu opinión sin adornos: qué propuesta se ve mejor, qué se ve mal en cada una y qué harías distinto.
