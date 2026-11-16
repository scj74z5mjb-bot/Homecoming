# Encargo · Reacomodo de «Hoy» (14 nov 2026)

Leé primero `../LEEME-REACOMODO.md` completo. Tu carpeta: `tanda5/reacomodo-hoy/`. Tus puertos: **8151** (v8) y **8152** (7.114). Otro agente arma «Progreso» a la vez: no toqués su carpeta.

## Lo que ya decidió Wil y tenés que respetar (leé las filas en `../../PASE-V8.md`)
- Fila 25: «Anotar» vive en la barra de abajo, en las cuatro pestañas. No se toca.
- Fila 31: Deudas es «El camino a casa»: una línea con paradas, una por deuda, en el orden en que terminan. Su capa está en `../reacomodo-deudas/reac.css` y `reac.js` (`data-reac="camino"`). Es el lenguaje visual que Wil escogió; 14 nov 07:07Z dijo: «todas me gustaron, tomando riesgos… innovando, es el design language perfecto».
- Fila 32: las compras a cuotas van en UNA parada («Tus cuotas»).
- Tu plata quedó en «Barritas con porcentaje» y «¿Y si…?» en «Deslizar y ver» (fila 33).
- Fila 4: el acceso redondo «Ver los N pagos del mes» está aprobado en Hoy. Cambiarlo es voto de Wil: anotalo.

## Cómo está hoy (v8, ejemplo «base»; imagen `v8-hoy-440-dia-referencia.png`)
De arriba a abajo: franja índigo con «Hola», la fecha, «₡140,000 · Tu próximo pago», «Tarjeta», «Toca pagar el 5 de noviembre.» y el botón «Ya pagué»; un acceso redondo suelto, «Ver los 3 pagos del mes»; un bloque de vidrio con dos filas que no tienen que ver entre sí («Tu deuda, en horas de trabajo · 1,935 h · 56 h menos desde que empezaste» y «Hasta tu día de pago · ₡41,292 · hasta el 24»); «Tus próximos pasos» (01 «Tu aguinaldo»); «Un consejo».

## Lo que veo mal
1. El mes tiene 3 pagos y Hoy enseña uno. Los otros dos están detrás de un acceso redondo que quedó solo (el otro acceso se fue a la barra con «Anotar»).
2. «Hasta tu día de pago ₡41,292» es el número grande de Tu plata («Lo que te queda»). Un número, dos nombres, dos pestañas.
3. Debajo de la franja hay cuatro cosas de forma distinta (acceso, bloque, lista numerada, consejo). No hay un orden que se lea.
4. Hoy no dice dónde está la persona en su mes: qué ya pagó, qué falta, cuándo le pagan.

Comprobá cada punto en la app antes de darlo por bueno. Si alguno no es cierto, decilo.

## Propuesta ordenada: «Lo de hoy primero» (`data-reac="hoy-ordenado"`)
1. La franja queda igual.
2. El acceso redondo sale. Su función pasa a ser la primera fila del bloque de vidrio, con la misma forma que las otras dos filas. La frase es la que el acceso ya dice. Si la app ya sabe cuántos van pagados y existe una frase para decirlo, usala a la derecha; si no existe, no la inventés.
3. El bloque queda con tres filas parejas: pagos del mes, tu deuda en horas, hasta tu día de pago. Cada una abre lo mismo que hoy.
4. «Tus próximos pasos» y «Un consejo» quedan, con el mismo espacio entre bloques.

## Propuesta arriesgada: «El mes en el camino» (`data-reac="mes-en-el-camino"`)
La idea: Deudas enseña el camino a casa (años). Hoy enseña el tramo de este mes. Mismo dibujo, otra escala.
1. La franja queda igual: el próximo pago y «Ya pagué» siguen siendo lo primero.
2. Debajo va UN bloque: una línea con paradas, de arriba a abajo, con el mismo lenguaje de `../reacomodo-deudas/` (no copiés a ciegas: mirá sus medidas y usá las mismas).
   - Una parada por cada pago del mes, en orden de fecha. La que ya se pagó lleva su ✓ (mirá cómo lo marca hoy la hoja de «Ver los N pagos del mes» y «Tus cuotas»). La próxima sin pagar va resaltada: es la misma de la franja.
   - La última parada es el día de pago: «hasta el 24» y «₡41,292». Así la fila «Hasta tu día de pago» ya no hace falta como fila aparte.
   - Tocar una parada abre lo mismo que abre hoy su fila en la hoja «Ver los N pagos del mes». Tocar la parada del día de pago abre lo mismo que la fila «Hasta tu día de pago».
3. El acceso redondo sale: sus pagos están a la vista.
4. La fila «Tu deuda, en horas de trabajo» queda sola debajo del camino, con su forma de hoy.
5. «Tus próximos pasos» y «Un consejo» quedan.
6. Movimiento: al entrar a Hoy, la línea se dibuja de arriba a abajo una sola vez (600 ms o menos). Con «reducir movimiento», aparece ya puesta.
7. Toda fecha, monto, nombre y ✓ sale de lo que la app ya calcula para la hoja de pagos del mes y para Hoy. Decí de qué función o nodo sale cada uno. Ninguna cifra nueva.

## Casos que hay que mostrar y medir
Con los 3 pagos sin pagar; con uno pagado; con todos pagados (mirá qué pone hoy la franja en ese caso y respetalo); con un pago atrasado (en «base» hoy es 11 y dice «Toca pagar el 5»); sin deudas (estado vacío por el camino real); con compras a cuotas (ejemplo `cuotas` de `loadDemo`); con 7 pagos o más en el mes (si hace falta plegar, proponé la regla y anotala como voto; en Deudas es «Ver las otras {n}»); el día de pago es hoy; sin día de pago anotado; nombres y montos largos; PRO encendido; 320 px.

## Datos de ejemplo sin marcas
El ejemplo «base» trae «Préstamo Popular». En tus capturas renombralo a «Préstamo personal» desde el script (como hace `../reacomodo-revisar/ver.js`) y decilo en el informe.

## Lecciones de hoy para tus scripts
- Corré `node` con ruta completa desde `/home/user`. Un script largo que hace `cd` a la carpeta de red falló con `uv_cwd` y todas sus corridas salieron 1 sin probar nada. Un código de salida no es un resultado: leé la salida.
- Un navegador a la vez. La máquina tiene 4 núcleos y hay otros trabajos corriendo.
- `../reacomodo-tu-plata/h.js` es un arnés que ya funciona (servir, página nueva, estados, reloj fijo). Podés copiarlo a tu carpeta y cambiarle los puertos. No usés los puertos 8141 a 8144.

## Qué quiero ver al final
- Hoy entera a 440, 390 y 320, de día y de noche, para la v8 de hoy y para cada propuesta, en cada caso de la lista.
- Las tablas de `MEDIDAS` del LEEME. En especial: toques para ver los pagos del mes y para llegar a cada hoja, cuántas veces sale cada monto, cuántos bloques y el alto a 440 y a 320.
- Qué decisiones son de Wil (máximo 3, con la que recomendás). Yo ya veo dos: quitar el acceso redondo aprobado en la fila 4, y que «Hasta tu día de pago» pase a ser la última parada.
- Tu opinión sin adornos: qué propuesta se ve mejor, qué se ve mal en cada una, qué harías distinto. Si la arriesgada no funciona, decilo y proponé otra idea arriesgada en dos líneas.
