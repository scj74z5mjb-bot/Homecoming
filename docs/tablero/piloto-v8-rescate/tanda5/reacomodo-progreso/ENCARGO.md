# Encargo · Reacomodo de «Progreso» (14 nov 2026)

Leé primero `../LEEME-REACOMODO.md` completo. Tu carpeta: `tanda5/reacomodo-progreso/`. Tus puertos: **8161** (v8) y **8162** (7.114). Otro agente arma «Hoy» a la vez: no toqués su carpeta.

## Lo que ya decidió Wil y tenés que respetar (leé las filas en `../../PASE-V8.md`)
- Fila 25: «Anotar» vive en la barra de abajo, en las cuatro pestañas. Su hoja ya trae las acciones del ahorro (`sh_fund_add`, `sh_fund_use`): mirá `$HC_SCRATCH/wv8/v8/js/11-anotar.js`.
- Fila 31: Deudas es «El camino a casa»: una línea con paradas, una por deuda, en el orden en que terminan, con la fecha de cada una. Su capa está en `../reacomodo-deudas/reac.css` y `reac.js` (`data-reac="camino"`). Es el lenguaje visual que Wil escogió; 14 nov 07:07Z dijo: «todas me gustaron, tomando riesgos… innovando, es el design language perfecto».
- Tu plata quedó en «Barritas con porcentaje» y «¿Y si…?» en «Deslizar y ver» (fila 33).
- Fila 14: sin dibujo en las hojas. Regla 8 del repo: el código no dibuja ilustraciones. Los stickers de los logros son arte que la app ya trae: se pueden mostrar, no redibujar.

## Cómo está hoy (v8, ejemplo «base»; imagen `v8-progreso-440-dia-referencia.png`)
De arriba a abajo: franja índigo con «Progreso», «56 h · Horas a casa», «Faltan 117 h para un mes de trabajo.» y la barra «Cuánto del camino llevás · 2 %»; bloque «Tus intereses» (₡331,949 pagaste este año; «Con tu plan te ahorrás ₡2,340,015»; «Ver tus intereses»); bloque «Tu lista» (las deudas en orden, con «en 4 meses · mar. 2027»); bloque «Ahorro de emergencia» (₡1,800,000, «2.2 meses de lo básico», barra con 1, 2 y 3 meses, y cinco filas: «Agregué», «Usé», «Siguiente paso · faltan ₡600,000», «Entradas y salidas · 4», «¿Querés ahorrar? Acá te ayudo»); y dos filas sueltas al final: «Tus logros · 8 de 26» e «Historial de pagos · 5».

## Lo que veo mal
1. «Tu lista» dice lo mismo que el camino de Deudas (fila 31): el orden y cuándo termina cada deuda. Con la fila 31 construida, sale dos veces en la app.
2. El bloque del ahorro tiene cinco filas. «Agregué» y «Usé» ya están en «Anotar», en la barra, a la vista en las cuatro pestañas.
3. Lo que la persona YA hizo (pagos anotados, logros ganados, plata que entró al ahorro) está al final, en dos filas sin nada adentro, y en tres lugares distintos. Progreso es la pestaña de lo ya hecho y casi no lo enseña.
4. Son tres bloques y dos filas sueltas, cada uno con forma distinta.

Comprobá cada punto en la app antes de darlo por bueno. Si alguno no es cierto, decilo.

## Propuesta ordenada: «Lo que llevás» (`data-reac="lo-que-llevas"`)
1. La franja queda igual.
2. «Tu lista» sale de Progreso. Contá los toques para ver esa información antes y después (hoy 0; después, la pestaña Deudas). Si en el diccionario existe una frase que sirva de entrada a Deudas, proponela; si no, no pongás fila.
3. El bloque del ahorro queda con el monto, la barra, «Siguiente paso» y UNA entrada a lo demás. «Agregué» y «Usé» salen del bloque (quedan en «Anotar»: medí los toques). Decí qué pasa con «Entradas y salidas» y con «¿Querés ahorrar? Acá te ayudo»: adónde van y a cuántos toques quedan.
4. «Tus logros» sube y deja de ser una fila vacía: enseña los últimos stickers ganados (el arte que la app ya trae, del tamaño que ya use en alguna parte) y «8 de 26». Tocar abre lo mismo que hoy.
5. «Tus intereses» e «Historial de pagos» quedan con su contenido de hoy, en el orden que mejor se lea. Proponé el orden y decí por qué.

## Propuesta arriesgada: «El camino recorrido» (`data-reac="camino-recorrido"`)
La idea: Deudas enseña el camino que falta. Progreso enseña el camino que ya se caminó. Mismo dibujo, hacia atrás.
1. La franja queda igual: «56 h» y «Cuánto del camino llevás».
2. Debajo va UN bloque con una línea y paradas, la más nueva arriba. Cada parada es algo que la persona ya hizo y que la app ya guarda con su fecha:
   - un pago anotado (lo que hoy sale en «Historial de pagos»),
   - un logro ganado, con su sticker (lo que hoy sale en «Tus logros»),
   - una entrada o salida del ahorro (lo que hoy sale en «Entradas y salidas»).
   Cada parada usa el texto y las cifras que ya pinta su hoja de hoy. Averiguá primero si cada una de esas tres cosas guarda fecha. Si alguna no la guarda, decilo y proponé cómo queda sin inventar fechas.
3. Tocar una parada abre lo mismo que abre hoy su fila en su hoja. Decí qué abre cada una.
4. El camino enseña las últimas 5 paradas. Para las demás, proponé la regla y la frase (en Deudas se votó «Ver las otras {n}»; mirá si sirve la misma) y anotala como voto de Wil.
5. Con el camino a la vista, las filas «Historial de pagos», «Entradas y salidas» y «Tus logros» ya no hacen falta como filas vacías. «8 de 26» y la entrada al álbum tienen que quedar a un toque: decí dónde.
6. «Tu lista» sale (es el camino de Deudas). El ahorro y los intereses quedan como en la propuesta ordenada.
7. Movimiento: al entrar, la línea se dibuja de arriba a abajo una sola vez (600 ms o menos). Con «reducir movimiento», aparece ya puesta.
8. Ninguna cifra nueva: toda cifra y toda fecha sale de la función o del nodo que hoy la pinta en su hoja. Decí cuál.

## Casos que hay que mostrar y medir
Ejemplo «base»; persona nueva sin ningún pago anotado ni logro (estado vacío: mirá qué dice hoy cada hoja vacía y respetalo; no inventés una frase); con muchos pagos (más de 20); sin ahorro; ahorro con los 3 meses completos; sin deudas; todas las deudas pagadas; nombres y montos largos; PRO encendido; 320 px.

## Datos de ejemplo sin marcas
El ejemplo «base» trae «Préstamo Popular». En tus capturas renombralo a «Préstamo personal» desde el script (como hace `../reacomodo-revisar/ver.js`) y decilo en el informe.

## Lecciones de hoy para tus scripts
- Corré `node` con ruta completa desde `/home/user`. Un script largo que hace `cd` a la carpeta de red falló con `uv_cwd` y todas sus corridas salieron 1 sin probar nada. Un código de salida no es un resultado: leé la salida.
- Un navegador a la vez. La máquina tiene 4 núcleos y hay otros trabajos corriendo.
- `../reacomodo-tu-plata/h.js` es un arnés que ya funciona (servir, página nueva, estados, reloj fijo). Podés copiarlo a tu carpeta y cambiarle los puertos. No usés los puertos 8141 a 8144.

## Qué quiero ver al final
- Progreso entera a 440, 390 y 320, de día y de noche, para la v8 de hoy y para cada propuesta, en cada caso de la lista.
- Las tablas de `MEDIDAS` del LEEME. En especial: toques a cada hoja antes y después, cuántas veces sale cada monto, cuántos bloques y el alto a 440 y a 320.
- Qué decisiones son de Wil (máximo 3, con la que recomendás). Yo ya veo estas: sacar «Tu lista» de Progreso; sacar «Agregué» y «Usé» del bloque del ahorro; y juntar pagos, logros y ahorro en un solo camino.
- Tu opinión sin adornos: qué propuesta se ve mejor, qué se ve mal en cada una, qué harías distinto. Si la arriesgada no funciona, decilo y proponé otra idea arriesgada en dos líneas.
