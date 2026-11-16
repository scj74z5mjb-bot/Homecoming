# Propuesta de fila del spec: escenarios propios en «¿Y si…?»

Estado: PROPUESTA de Diseño (14 nov 2026). No se sube a ninguna rama hasta que Wil apruebe las convenciones de la matemática con sus palabras (tarjeta en el hilo «Diseñar escenarios propios en ¿Y si…?»). La tomará el constructor paralelo (`claude/v8-paralelo`, dueño de la fila 33) después de la beta. Su cálculo: pesa de 2 a 3 veces la fila 35.

**OJO, MAQUETA ATRASADA:** `esc.js`, sus capturas, videos y `herramientas/probar.js` NO tienen los tres últimos votos: «De lo que te queda» usa lo que queda de ESTE mes (mes 1 = `leftNow()`), si este mes no alcanza se empieza el mes que viene, y las pólizas se juntan en «Más intereses y pólizas». Tampoco tienen el texto híbrido. Se ponen al día al construir, después de la beta (pedido de la directora, 14 nov 16:13Z). Lo que manda es este archivo, no la maqueta.

## Lo votado (Wil, 14 nov)

- Propuesta: «La parada en el camino» (tarjeta, 16:03:22Z). Página: https://claude.ai/artifact/QceziL4Nt8kRki2V6j1Css
- Regla «Primero tus deudas» (en palabras, 16:04:37Z, cmsg_0133ZathTTJuAGqCPyYETvPGKaueHHwADWf6fpAf8tESA4: «está Italia y luego terminan las deudas, pero si se pasa está primero el plan y después las deudas… dinámico a gusto del usuario»).
- CUÁNDO: se construye DESPUÉS DE LA BETA. Wil primero dijo «Metámoslo en la B8» (16:05:41Z) y después, en el chat del project, con el mapa de alcance, «ok hagamoslo así» (16:09:11Z, cmsg_0133ZathTTJuAGqCPyYETvPG5XqXQCDX1BtyiYaw7exgST), según la directora. Ahora solo se votan textos, regla y convenciones, para dejarlo listo.
- «Nada se guarda.» (`sh_whatif_sub`) se queda mientras no haya escenarios guardados (tarjeta, 16:03:38Z). Con escenarios guardados (tarjeta, 16:10:20Z): «Soñá con números de verdad. Probar no cambia tu plan, y lo tuyo se guarda.» / inglés propuesto: «Dream with real numbers. Trying things doesn't change your plan, and what's yours is saved.» (el inglés no se votó).
- Límite: 2 escenarios guardados gratis; más con PRO (en palabras, 16:02:53Z, cmsg_0133ZathTTJuAGqCPyYETvPG35ZSBvSf2oryhx63tddCZZ). La frase del candado: SIN VOTAR. Las cuatro preguntas de hoy siguen sin límite.
- Carro con préstamo (cuota al mes): SIN VOTAR (tarjeta abierta; recomendado después).

## Convenciones de la matemática (a aprobar)

Ejemplo de la app (demo «base»): pago a deudas ₡520,000 al mes; mínimos ₡435,500; lo de más ₡84,500; el plan termina en el mes 41 del motor («en unos 40 meses»); lo que te queda en un mes cualquiera ₡41,292; la hora ₡8,381.50.

1. **Cuánto apartar al mes:** monto ÷ meses, hacia arriba al colón. Italia ₡1,500,000 en 18 meses: ₡83,333.33 → ₡83,334. Se juntan ₡1,500,012 (₡12 de más, nunca de menos).
2. **Cuándo se aparta:** desde este mes. «En 18 meses» = se aparta este mes y los 17 siguientes (18 veces) y el escenario cae en el mes 19 del motor. Es el mismo conteo de «en {n} meses» de Tu plan (`calN`).
3. **«De tu pago a deudas»:** sale de lo de más, nunca de los mínimos ni del ahorro. Esos 18 meses las deudas reciben ₡520,000 − ₡83,334 = ₡436,666; después, ₡520,000 otra vez. Resultado: el plan termina en el mes 46 del motor («en unos 45 meses»), 5 meses más, con ₡923,867 más de intereses.
   - Si lo de un mes pasa de lo de más: «No alcanza por {lo que falta} al mes». Italia en 12 meses pide ₡125,000; lo de más es ₡84,500; no alcanza por ₡40,500.
4. **«De lo que te queda»:** el plan no se toca. Sale de lo que te queda en un mes cualquiera (`freeCash()`: lo que te llega, menos lo básico, el pago a deudas, el ahorro y lo del año; NO resta lo que ya gastaste este mes, a diferencia de «Lo que te queda» de Hoy). Italia en 40 meses: ₡37,500 al mes; te quedan ₡3,792. En 36 meses: ₡41,667, no alcanza por ₡375 al mes.
5. **«Primero tus deudas»:** si el escenario cae después de terminar, los meses libres son meses del escenario − (mes en que termina el plan). Si esos meses, con todo el pago a deudas, alcanzan para el monto, el plan no se mueve y se aparta monto ÷ meses libres (hacia arriba al colón) al terminar. Vale para las dos fuentes.
   - Italia en 48 meses: libres 48 − 41 = 7; ₡1,500,000 ÷ 7 = ₡214,286 al mes durante 7 meses. El plan no se mueve.
   - En 44 meses: libres 3; ₡500,000 × 3. En 43: libres 2 (₡1,040,000 no alcanza) y se usa la regla 3: ₡34,884 al mes desde hoy, 4 meses más, ₡488,454 más de intereses. El salto entre 43 y 44 es real y se ve al arrastrar.
   - Un solo mes libre: «Al terminar tus deudas, apartá {monto} en un solo mes.»
6. **Meses de más e intereses de más:** la diferencia contra el plan sin escenario, con el mismo motor. Las pólizas del préstamo (₡18,000 al mes en el ejemplo) corren esos 5 meses más (₡90,000) y NO se suman a «Más intereses». A decidir si se dicen.
7. **Horas:** monto ÷ (salario ÷ 173), redondeado al entero: ₡1,500,000 ÷ ₡8,381.50 = 178.97 → 179 h. Es la cuenta de «Tu deuda en horas».
8. **El motor:** `simulate` acepta un pago a deudas distinto por mes (`opts.bud(mes)`); sin `opts.bud`, el resultado es idéntico al de hoy (la prueba lo compara con 5 pagos distintos). `pruebas/mathcheck.py` se amplía con la misma regla y casos fijos. Casos fijos (de un modelo independiente en Python): 18 meses → ₡83,334, 5 meses, ₡923,867; 12 → no alcanza por ₡40,500; 43 → 4 meses; 44 → ₡500,000 × 3; 48 → ₡214,286 × 7; «Parejo siempre» 48 → ₡31,250, 4 meses, ₡431,313 (solo referencia); lo que te queda 40 → ₡37,500 y ₡3,792; 36 → falta ₡375.
9. **Un escenario guardado** guarda nombre, monto, mes del escenario y de dónde sale. PROPUESTA a votar: se guarda el MES (por ejemplo, mayo 2028), no «18 meses», así cuenta hacia atrás solo cada mes. Cuando el mes pasa, el escenario queda marcado como pasado y se puede borrar o mover.

## Decisiones de cálculo que pidió el constructor (a votar, con ejemplo)

a. VOTADO «Lo que queda de este mes» (tarjeta 16:11:39Z; Wil 16:11:37Z, cmsg_0133ZathTTJuAGqCPyYETvPGRu4cUUizraZYoJ94rMkQCp: «necesitamos que los números sean exactos… que muestre que los otros 39 sí va a alcanzar, pero en este no»). El mes 1 usa `leftNow()` (resta lo ya gastado); los demás, `freeCash()`. Solo afecta «De lo que te queda»; «De tu pago a deudas» y las pólizas no dependen de lo gastado. Si este mes no alcanza: VOTADO «Empezar el mes que viene» (tarjeta 16:12:57Z). Este mes no se aparta; se reparte en los meses que quedan, hacia arriba al colón. Ejemplo: Italia en 40 meses, este mes ya gastaste ₡20,000 de más (te quedan ₡21,292; Italia pedía ₡37,500): «Este mes no alcanza.» y ₡1,500,000 ÷ 39 = ₡38,462 al mes desde el mes que viene; te quedan ₡2,830 al mes (₡41,292 − ₡38,462). Si eso tampoco cabe: «No alcanza por {amount} al mes.» Frase nueva «Este mes no alcanza.» / «Not enough this month.» (inglés sin votar). Caso fijo nuevo para la prueba: el de este ejemplo. Antes: ¿un mes cualquiera (`freeCash()`, ₡41,292 en el ejemplo) o lo que queda de este mes (`leftNow()`, resta lo ya gastado)? Ejemplo: si este mes ya gastaste ₡20,000 de más, Italia en 40 meses diría ₡3,792 (mes cualquiera) o no alcanzaría este mes por ₡16,208 (lo que queda de este mes). Recomendado: mes cualquiera, porque el escenario dura muchos meses.
b. VOTADO (tarjeta, 16:10:44Z: «Sí, como Tu plan»). Contar los meses de calendario, como Tu plan: «en 18 meses» = este mes cuenta como el 1 de apartar; las deudas terminan «en unos 40 meses» (mes 41 del motor). Italia en 48: 7 meses libres (42 a 48), por eso 40 + 7 no da 48.
c. VOTADO «Juntarlas, como la app» (tarjeta, 16:10:56Z): fila «Más intereses y pólizas» = intereses de más + pólizas de los meses de más (Italia en 18 meses: ₡923,867 + ₡18,000 × 5 = ₡1,013,867). Frase nueva «Más intereses y pólizas» / «More interest and insurance» (inglés sin votar). Antes: el préstamo del carro paga ₡18,000 al mes de póliza. Si Italia atrasa el plan 5 meses, son ₡90,000 más. ¿Se juntan («Más intereses y pólizas ₡1,013,867»), van en fila aparte («Más pólizas ₡90,000»), o no se dicen? Recomendado: juntarlas, porque la app ya dice «Intereses y pólizas» juntos (`dh_cost_ins`, `yp_sum_ins`, `plan_eq_ins`).
d. El salto entre 43 y 44 meses (regla 5): se le muestra a Wil con el ejemplo.

## Pantalla (resumen; el detalle está en la maqueta)

`esc.js` y `esc.css` de esta carpeta son la referencia, no código para copiar. El camino: Hoy arriba; el mes 1 a 24 px de Hoy y cada mes a la misma escala (0 a 64 meses, o más si el plan es más largo); el punto de la parada SIEMPRE a escala; si algo se monta, se corren los rótulos y la casa, nunca el punto. Arrastre: solo desde el punto (área de 44 px), por lo que se mueve el dedo; un toque no cambia la fecha; deslizar sobre el texto baja la hoja. Teclado: deslizador escondido que aparece con el foco. Sin transiciones en el camino.

## Frases nuevas (español / inglés)

Las dos propuestas: «+ Agregar el tuyo» / «+ Add your own»; «¿Para cuándo?» / «By when?»; «Italia, un carro, la matrícula» / «Italy, a car, school fees»; «Al terminar tus deudas, apartá {amount} al mes durante {n}.» / «When your debts are done, set aside {amount} a month for {n}.»; «Al terminar tus deudas, apartá {amount} en un solo mes.» / «When your debts are done, set aside {amount} in a single month.»
Solo la parada: «¿De dónde sale?» / «Where does it come from?»; «De tu pago a deudas» / «From your debt payment»; «De lo que te queda» / «From what you have left»; «No alcanza por {amount} al mes.» / «Short by {amount} a month.»; «Son {n} más que sin {name}.» / «That is {n} more than without {name}.»; «Es 1 mes más que sin {name}.» / «That is 1 month more than without {name}.»
Ya existen: `f_name`, `yv_amount`, `yv_monthly`, `wi_more_int`, `wi_same`, `plan_end_about`, `plan_end_one`, `tl_in`, `tab_today`, `save`, `hrs`, `hours_sub`, `brk_left` («Te quedan al mes»; en el diccionario, la v8 no la muestra hoy).
Faltan: el texto híbrido y la frase del candado PRO.

## Lo que no está decidido o no se probó

- «Más intereses» (`wi_more_int`, frase de hoy) confundió a tres lectores: ¿de más o en total?
- El botón marcado de «¿De dónde sale?» se distingue poco (estilo de botón de la v8).
- No probado en iPhone, Safari, el visor de claude.ai ni con lector de pantalla. Las lecturas en frío las hizo otro agente, no personas.
- El recorrido: si la función nueva cambia el tour (regla del project: cada función nueva del hook lo cambia).
