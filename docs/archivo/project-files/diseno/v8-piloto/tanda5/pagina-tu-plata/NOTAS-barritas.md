# Tu plata · «Barritas con porcentaje» · notas para pasarla a construcción (14 nov 2026, 07:30Z)

## Qué votó Wil
- 14 nov 05:08Z, en palabras: no entendió «El mes en escalones» y propuso barritas de 0 a 100, una por fila.
- 14 nov 07:01:52Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPG7LzLVftiqQMcgVRFq8ByNV: «Barritas con porcentaje». Lo vio en la página https://claude.ai/artifact/4mAjoAGjixvY8TmEnV75he (imágenes `t-barritas.png` y `t-barritas-casos.png`). Era un boceto: no tenía prueba ni revisión.
- 14 nov 07:25:58Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGLExPQPk3KcGg4p33EU6X7N: la frase «Te quedan ₡755,000 de ₡800,000» en «Lo básico» sale «Solo con un gasto anotado».

## Qué es
Capa sobre la v8: `../reacomodo-tu-plata/reac.js` y `reac.css`, con `<html data-reac="barritas" data-reac-pct="1">`. La función es `escalones(po, entra)` con `simple` y `conPct`.
- En el bloque «Tu mes» de Tu plata, cada fila lleva debajo una barrita que empieza en cero. El ancho completo es «Te llega al mes».
- «Te llega al mes» va llena y dice «100 %». Cada fila dice a la derecha de su barrita qué parte de lo que te llega se va ahí: `Math.round(monto de la fila ÷ lo que te llega × 100) + ' %'`.
- El porcentaje es una CIFRA NUEVA (la app no la pinta hoy). Los montos salen de `monthParts()`, `bgState().G` y `leftNow()`.
- Lo demás de Tu plata es lo de la propuesta «Una sola cuenta» (ver `../reacomodo-tu-plata/ENCARGO.md` y `MEDIDAS-reacomodo-tu-plata.md`).

## Prueba (`probar-barritas.js`; registros `probar-barritas.log` y `probar-barritas-falla1..5.log`)
16 estados (los 11 de `../reacomodo-tu-plata/h.js` más una-pagada, todas-pagadas, medio-ahorro, pagada-y-medio-ahorro, pro-pagada-y-medio-ahorro), anchos 440, 390 y 320, de día y de noche. Corrida completa del 14 nov 07:26Z: 11 reglas en verde, 0 errores de consola. Cinco sabotajes, cada uno falla en su regla (el quinto se cambió de 30 a 80 px porque con 30 no fallaba).

## Lo que la prueba encontró y falta decidir (reglas de una cifra nueva: las vota Wil)
1. Una fila con plata puede decir «0 %»: en el estado `largo`, «Gastos del año» ₡28,708 de un ingreso muy grande.
2. Con lo que te queda en negativo (`negativo`), los porcentajes suman 103: las filas pasan de lo que te llega. No es un error de cuenta.
3. El código topa cada fila en 100 % (`Math.min(1, …)`): una fila mayor que lo que te llega diría «100 %». Ningún estado de la prueba lo ejercita.

## Lo que no se ha hecho
- Revisión independiente de esto (regla 12).
- Fila en `../../PASE-V8.md`.
- `medir.js` general (8 px, toques de 44, nada perdido) no corre con `data-reac-pct`: `h.capa` no pone ese atributo.
- No comprobado en iPhone, en Safari ni con lector de pantalla.

## Reglas del porcentaje, a voto (14 nov 07:40Z)
- Página (boceto, sin revisión): https://claude.ai/artifact/GW2kyyXtihTjKZq3gzjjvB (`../pagina-pct/`; capturas con `ver-pct-reglas.js`, en `../reacomodo-tu-plata/capturas/pct-regla-*.png`).
- Tarjeta 1, fila con muy poca plata: cmsg_0133ZathTTJuAGqCPyYETvPGTYg4nB1hbDiw8qiw3UnGhC («<1 %» recomendada; «1 %»; «0 %»).
- Tarjeta 2, fila mayor que lo que te llega: cmsg_0133ZathTTJuAGqCPyYETvPG9W56rWnNyd12sjUhYX5CYW («El porcentaje real» recomendada; «Tope en 100 %»). Comprobado con `S.salary = 400000` sobre «base»: con tope, «Lo básico» ₡800,000 y «Tus deudas» ₡520,000 dicen «100 %»; lo real es 200 % y 130 %.
- Las variantes están escritas en `ver-pct-reglas.js` (`V.uno`, `V.menos`, `V.real`): la capa `reac.js` todavía no cambia. Tras el voto: cambiar la capa, agregar el estado «pasado» y la regla a `probar-barritas.js`, y correrla.
- Revisión independiente: workflow `wf_3ed1e452-f34` (reglas, cuenta independiente, lector sin contexto), corriendo.
- Según el constructor (07:27Z), Tu plata la construye el segundo constructor en la rama `claude/v8-paralelo`.

## AL DÍA · 14 nov 08:06Z (lo de arriba queda como historia; donde choque, vale esto)

### Votos de Wil sobre el porcentaje
- 07:39:08Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGTYg4nB1hbDiw8qiw3UnGhC: una fila con plata que redondea a cero dice «<1 %».
- 07:39:47Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPG9W56rWnNyd12sjUhYX5CYW: «El porcentaje real» (sin tope en 100). La barrita sí queda llena: no pasa del borde.
- 07:42:12Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPGV5ExxqmJ4NiMAedBn8yk18: se escribe «<1 %» y «36 %» (con espacio). Wil vio la forma de la app («menos de 1%», `tot_lt1`; «36%», `way_pct`) y NO la eligió. Quedan dos formas en la app.

### La capa (`../reacomodo-tu-plata/reac.js`, `escalones()`; cambiada 07:45Z y 07:53Z)
- Porcentaje = entero más cercano a monto × 100 ÷ lo que te llega, con enteros y la mitad hacia arriba: `Math.floor((200 * mto + p.inc) / (2 * p.inc))`. ₡145,000 de ₡1,000,000 dice «15 %» (con decimales daba 14).
- Si la fila tiene plata y el entero es 0: «<1 %». «0 %» solo sin plata.
- Sin tope en 100. El ancho de la barrita sí topa en el riel.
- El `<b class="reac-pct">` se inserta antes del bloque de la frase («Te quedan ₡X de ₡Y»), para que el lector de pantalla lea «Lo básico −₡800,000 55 % Te quedan…». A la vista no cambia.
- Sin «Te llega al mes» (ingreso 0) no se pinta ninguna barrita.
- PARA CONSTRUIR: el texto del porcentaje hoy se arma pegando pedazos (`ent + ' %'`). Regla 7: tiene que ir al diccionario en ES y EN (dos llaves nuevas, por ejemplo «{pct} %» y «<1 %»). El inglés espera voto de Wil. En las filas partidas («Pagado ✓» / «Por pagar») la capa lee el reparto de los montos pintados; al construir, sacarlo de los datos.

### La prueba (`probar-barritas.js`; registros `probar-barritas.log` y `probar-barritas-falla1..8.log`)
- 22 estados: los 11 de `h.js`, cinco con algo anotado (una-pagada, todas-pagadas, medio-ahorro, pagada-y-medio-ahorro, pro-pagada-y-medio-ahorro) y seis nuevos (pasado, ingreso-bajo, ingreso-alto, ahorro-chico, mitad-14-5, mitad-57-5). Anchos 440, 390 y 320; día y noche: 132 pantallas.
- Lo esperado se calcula en la prueba con otra cuenta (un ciclo con enteros) y el número de arriba se lee de la pantalla (`#moneyCard .big`), no de `leftNow()`.
- Corrida completa, termina 14 nov 08:04:18Z: 14 reglas en verde, salida 0, 0 errores de consola. El porcentaje sale del monto de su fila 552 de 552; ancho de la barrita 546 de 546; no toca otro texto 552 de 552; a 8 px o más de su barrita 552 de 552; contraste 552 de 552; nada fuera de pantalla 132 de 132; lo que te llega menos las filas da el número pintado arriba 132 de 132; «<1 %» 30 de 30; más de 100 18 de 18; «0 %» solo sin plata 6 de 6.
- Ocho sabotajes, cada uno falla en su regla. Corren en 7 estados (base, largo, pasado, ingreso-alto, mitad-14-5, gastos, una-pagada), a 440 y 320, día y noche (28 pantallas), NO en la matriz completa. 1: redondeo hacia abajo (68 de 116). 2: barrita 20 % más ancha. 3: porcentaje de lo acumulado. 4: sin contraste (0 de 116). 5: 80 px fuera (0 de 28). 6: vuelve el tope en 100 (0 de 8 en «más de 100»). 7: vuelve «0 %» con plata (0 de 12). 8: vuelve el redondeo con decimales (112 de 116).
- Los sabotajes 1 a 5 corrieron con la capa de las 07:45Z; el 6, 7, 8 y la corrida completa, con la de las 07:53Z (solo cambió el orden del porcentaje en el DOM). El 6 se repitió a las 08:05Z porque otro proceso de la máquina cerró su navegador.
- Informe, no regla (OJO en el registro): los porcentajes más lo que te queda no siempre suman 100 (negativo 103; mitad-14-5 101; pasado 352); en `sin-ahorro` la fila «Ahorro de emergencia» no tiene monto pintado y dice «0 %».
- Lo que la prueba todavía comparte con la capa: las dos leen el monto pintado con la misma expresión (`replace(/[^\d]/g, '')`). Riesgo bajo: la app pinta enteros.

### Capturas con la capa votada (`capturar-pct.js`, 07:55Z)
`../reacomodo-tu-plata/capturas/barritas-pct-tuplata-{base,base-pagada,negativo,largo,pasado}-440-dia.png` y `-gastos-440-noche.png`.

### Segunda revisión (workflow `wf_3ed1e452-f34`, lentes reglas, cuenta y lector, con verificador)
Resuelto por los votos: tope en 100; «0 %» con plata; redondeo con decimales; la prueba repetía la cuenta de la capa. Resuelto sin voto: orden para el lector de pantalla.
ABIERTO, va a Wil con imagen (página `../pagina-dudas/`, capturas con `ver-dudas.js`; las variantes son retoques para la captura, NO están en la capa):
1. El «%» no dice de qué es (un lector sin contexto pensó primero que era avance). Propuesta: rótulo «% de lo que te llega» a la derecha de «Tu mes» (texto nuevo; no existe en el diccionario).
2. Una fila sin monto pintado dice «0 %». Propuesta: sin monto, sin barrita ni porcentaje.
3. Una fila partida en dos redondea cada mitad sola: «Tus deudas» 36 % pasa a 14 % + 21 % con ₡210,000 pagados. Propuesta: que las mitades sumen lo de la fila (resto mayor, como `lrRound` del anillo).
4. Inglés: «<1%» y «36%» sin espacio (pedido de la directora, 07:50Z).
Hallazgos del lector que NO son de las barritas (pantalla de hoy): en «negativo» la franja dice «Lo que te queda este mes.» y debajo «₡50,000 · NO ALCANZA POR»; «Por día ₡1,300 · del mes, parejo» junto a «13 días»; «Lo de más» se lee «lo demás»; la nota del ✓ sale sin ningún ✓ en pantalla; «Tus deudas» dos veces parece dos deudas.

### Falta
Fila en `../../PASE-V8.md` (después de los votos de la página de dudas, o antes diciendo qué queda abierto), aviso a la directora y al constructor de `claude/v8-paralelo`. `medir.js` general no corre con `data-reac-pct`. No comprobado en iPhone, en Safari ni con lector de pantalla.

## AL DÍA · 14 nov 08:44Z

- Capa: un porcentaje de cuatro cifras («1000 %») se partía en dos renglones. Arreglo en `reac.css` (`.reac-pct` con `min-width:44px` y `white-space:nowrap`) y en `reac.js` (si el porcentaje mide más de 44,5 px, el riel de esa fila se acorta). Sabotaje nuevo `FALLA=9`.
- Prueba completa con la capa de las 08:30Z (corrió dos veces: terminó 08:38:45Z y, con la espera nueva, 09:03:01Z; registro `probar-barritas.log`, el de las 09:03Z): 16 reglas en verde, 24 casos, 440, 390 y 320, día y noche (144 pantallas); 606 de 606 porcentajes; «<1 %» 30 de 30; más de 100, 30 de 30; cuatro cifras 6 de 6; 0 errores de consola. Casos nuevos: `mil-por-ciento`, `partida-no-justa`.
- Revisión independiente (dos tandas, 8 agentes). Conteo aparte: 91 casos, 468 porcentajes, 0 diferencias.
- Página de dudas: `../pagina-dudas/` (`dudas.json`, `imagenes.sh`, `armar.sh`). CUATRO preguntas a Wil: rótulo «% de lo que te llega» (texto nuevo; EN «% of your income»); fila sin monto sin barrita ni porcentaje; «No alcanza por» en el lugar de «Lo que te queda este mes.»; inglés sin espacio. Los bocetos salen de `ver-dudas.js` (retoques a la pantalla; NO están en la capa ni tienen prueba).
- Fila partida (36 pasa a 14 + 21): NO se decide aquí. Va en la segunda tanda (`../pagina-lecturas/`), con la propuesta de una sola fila con barrita de dos tonos.

### PARA CONSTRUIR (de la revisión; no son decisiones de Wil)
- El porcentaje se calcula con enteros: `Math.floor((200 * monto + ingreso) / (2 * ingreso))`. No usar `Math.round(monto / ingreso * 100)`: ₡145,000 de ₡1,000,000 da 14 por el error de decimales.
- No llamar `lrRound` tal cual para repartir partes: suma con decimales y trae de vuelta ese error.
- Fila partida, mientras Wil no decida otra cosa: cada parte decide su «<1 %» con su propio monto.
- Tres filas pueden quedar sin monto: «Lo básico» sin anotar, «Por apartar, lo que puedas» y «Apartado ✓» con `fund.monthly` en 0. Solo la segunda está probada.
- Caso para la prueba de construcción: ingreso 2,000,000 con partes de 155,000 y 1,035,000.
- El texto del porcentaje hoy se arma pegando pedazos. En construcción van claves ES y EN (regla 7).
- Nueve sabotajes (08:40Z a 08:53Z; 8 casos, 440 y 320, día y noche): cada uno falló su regla; registros `probar-barritas-falla1..9.log`. El 4 (casi sin contraste) además midió una barrita a medio crecer en `mil-por-ciento` a 320: la máquina estaba cargada y los 1300 ms no alcanzaron. Arreglo en la prueba: espera a que terminen las transiciones de las barritas (tope 6 s). El 4 se repitió con esa espera (08:55Z): solo falla la regla de contraste, 0 de 132.

## AL DÍA · 14 nov 10:35Z · los cuatro votos de la página de dudas, en la capa

- VOTOS DE WIL (14 nov): 09:05:20Z «Con rótulo "% de lo que te llega"» (cmsg_0133ZathTTJuAGqCPyYETvPG2pufeX9rzZTpDBbMX7fenQ; EN «% of your income»); 09:06:10Z «Sin barrita y sin porcentaje» (cmsg_0133ZathTTJuAGqCPyYETvPG8tHPjzGqAPmRRPVK4dvM8H); 09:08:48Z «"No alcanza por" antes del número» (cmsg_0133ZathTTJuAGqCPyYETvPGDdFkeWLgjW7T7b96Tahmy8); 09:08:50Z «Sin espacio: "<1%" y "36%"» en inglés (cmsg_0133ZathTTJuAGqCPyYETvPGQyjbCGn5pbiUZMSLXQ2cPK).
- Los cuatro están en la capa (`../reacomodo-tu-plata/reac.js` y `reac.css`). Ya no son retoques de `ver-dudas.js`; `VARS=capa node ver-dudas.js` captura la capa real.
- Prueba completa (`probar-barritas.js`, termina 09:41:36Z, registro `probar-barritas.log`): 24 reglas en verde; 30 casos × 440, 390 y 320 × día y noche = 180 pantallas; 732 de 732 porcentajes; fila sin monto 18 de 18 (los tres casos: `sin-ahorro`, `basico-sin-anotar`, `apartado-sin-monto`); «No alcanza por» 42 de 42; cuando alcanza, la franja queda como antes 132 de 132; rótulo 180 de 180 y su contraste 180 de 180; inglés 18 de 18; 0 errores de consola.
- 17 sabotajes (`probar-barritas-falla1..17.log`): los 17 salen con 1 y cada uno falla su regla. Los nuevos: 10 y 11 (rótulo), 12 (vuelve la barrita en la fila sin monto), 13 (vuelve el espacio en inglés), 14 («No alcanza por» vuelve abajo), 15 («No alcanza por» sale cuando sí alcanza), 16 (rótulo sin contraste, 1,33), 17 (la fila sin monto desaparece).
- Revisión independiente (tres revisores: código, prueba e imágenes): cinco reglas de la prueba no podían fallar; se arreglaron y la prueba completa se corrió de nuevo. Después de ese arreglo no hubo otra revisión aparte de la prueba.
- Página de resultado para Wil: `../pagina-dudas/` (`resultado.json`, `resultado.sh`, `armar-resultado.sh`, `votos-en-la-maqueta.html`; imágenes `r-*.png`, hechas con las capturas de las 10:28Z).
- PARA CONSTRUIR: el rótulo es hermano del título «Tu mes», en el mismo renglón, alineado con la columna de porcentajes; claves nuevas en el diccionario ES y EN para el rótulo; el porcentaje en inglés sin espacio sale de su propia clave EN, no de quitar el espacio al pintar; la fila sin monto se decide con los datos, no con el texto pintado.
- SIGUE SIN VOTAR: la fila «Tus deudas» partida en dos (36 % pasa a 14 % + 21 %). Va en la tanda de lecturas (`../pagina-lecturas/`).
- No comprobado en iPhone, en Safari ni con lector de pantalla.
