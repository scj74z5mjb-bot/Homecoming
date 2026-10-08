# f1 · Lo decidido, construido, rechazado y abierto sobre el presupuesto y Progreso (barrido de ramas, 8 oct 2026)

Marcas: **[V repo]** = leído en el repo (archivo:línea, o rama@commit). **[I]** = inferencia mía. «spec-df» = `docs/HOMECOMING-v7-SPEC.md` de `origin/claude/dreamy-faraday-wt46rh` (2168 líneas); «spec» a secas = el de esta rama (`claude/investigacion-finerd`, 1339 líneas). Las ramas `proto/*` y `beta-prueba` traen un spec de 1070 líneas, sin 6l T ni U [V repo, `git show <rama>:docs/HOMECOMING-v7-SPEC.md | wc -l`].

---

## 1. Spec 6l R («Tu plata» con «Tu mes») y T6 A: qué dicen, qué está construido, qué sigue abierto

### Takeaway
6l R está aprobado entero (R1–R9, textos y céntimos, 3 oct) y construido desde v7.56; T6 A (6 oct) quitó el recibo de Hoy y dejó «Ver de dónde sale ›» bajando a «Tu mes». De R1–R9 no queda ninguna abierta; lo abierto son los «detalles fijados al construir» que esperan visto bueno, R6 b (adónde va la plata al terminar las deudas) y tres pendientes de T6.

### Cited Findings
**La decisión**
- Wilmer, 3 oct: «la a entonces, a ver qué tal nos va». Tu plata sigue siendo la pestaña (A) con tres cosas de D: la lista empieza con «Te llega al mes»; una sola cosa se llama «Tu mes»; «Lo que te queda» pierde el cuadrito. El ahorro queda a la vista como tarjeta. — [V repo, spec:953-954; commit 52b35e3]
- Base: la recomendación 3 de `SINTESIS-R2.md`. No es el PRO (6k). — [V repo, spec:954, 956]
- «Tu mes» es un solo lugar: el título de la lista de Tu plata. No es pestaña, ni hoja, ni enlace «Ver tu mes ›». Motivo: en la prueba simulada una pantalla aparte llamada «Tu mes» confundió a 35 de 36. — [V repo, spec:957]
- Respuesta de Wilmer, 3 oct: «Vi todas las fotos y estoy de acuerdo con todas las recomendaciones»: R1 a, R2 a R9 sí, textos y céntimos. — [V repo, spec:987; commit db2614b]

**Las nueve preguntas (todas contestadas)** — [V repo, `docs/investigacion/2026-10-03/presupuesto-a/para-wilmer.md`]
- R1 a: «Tu mes» como título de la lista (no encima del número).
- R2: sin «Ver de dónde sale ›» en Tu plata; Hoy lo conserva.
- R3: «Te llega al mes» abre la hoja del ingreso.
- R4 a: fila del ahorro «₡60,000 / al mes» en dos renglones; baja a la tarjeta del ahorro.
- R5: «Tus deudas · Al mes, en total» abre «Pagos de este mes» encima de Tu plata, sin ir a Hoy.
- R6 a: sin deudas con saldo, resta lo pagado desde el último día de pago; desde el siguiente, 0. Con (a), la fila abre el historial. R6 b (preguntar si va al ahorro) quedó «para otra tanda».
- R7: aguinaldo en blanco en los 7 ejemplos; del 1 nov al 20 dic Hoy lo pide.
- R8: el total «Lo que te queda» en texto plano reemplaza «…por semana».
- R9: el consejo del día pasa debajo del ahorro.

**El diseño aprobado** — [V repo, spec:956-985]
- Dos tarjetas. Arriba «Lo que te queda»: el número y «Por semana: unos {week}…».
- La lista «Tu mes», sin bajada. Reemplaza «Cuando te pagan, en este orden».
- Filas: «Te llega al mes» → «Lo básico» → «Tus deudas · Al mes, en total» → «Apartá tu ahorro de emergencia · {monto} al mes» → «Gastos del año».
- Al final, «Lo que te queda {monto}» / «No alcanza por {monto}»: texto plano, raya más gruesa, no se toca.
- Recorrido, paso 2: ilumina la lista entera. Texto: «Lo que te llega, menos lo que sale, es lo que te queda.».
- Regla 10: «Te llega al mes» − filas = total = Hoy = recibo = paso 3 de Armá tu plan. Una sola función (`monthParts`) da las cinco partes ya redondeadas.
- **No entra** (rechazado en el diseño): una sola tarjeta, barra y puntos de color, hoja «Tu mes», partes de lo básico, signos «−», nombres nuevos en el recibo, línea que explique «Al mes, en total». — [V repo, spec:984]
  - Ojo: los signos «−» los trajo después T6 A (ver abajo). — [V repo, spec-df:1177-1181]
- **Va en otra tanda:** «Toca pagar el 20» sin mes, con el total en «Pagos de este mes»; adónde va la plata al terminar las deudas (R6 b). — [V repo, spec:985]

**Construido**
- Rama `proto/r-tumes`, unida a `proto/l-cambiar` en 454325a; caché v7.56 en d7a4dee (5 oct). — [V repo, `git log --all`]
- Un commit por punto: 8ccdced (R1 a, R3, R8), 5e29123 (R2), fc31e64 (R4 a), 0767b17 (R5), b80756e (R6 a), ef9375c (R7), f1faff6 (R9), a092a2b (una función para las partes), abc1f2c (recorrido), 65c65bb (inglés «What comes in each month»). — [V repo, `git log --all -i --grep`]
- Pruebas `pruebas/rtest.py` (r01–r21, rc1–rc9), escritas por un agente que no construye (e709f67). — [V repo, spec:986]
- Detalles fijados al construir (5 oct, @4a6c47c; **esperan visto bueno**): el recibo sin «Pago a deudas» cuando es 0; corte del período; el paso 3 resta el ahorro redondeado; el ✓ con tolerancia de ₡0.5; total en 700 y 17 px; gastos del año redondeados uno por uno; «Apartado ✓» con ahorro al mes 0. — [V repo, spec:988-997]
- 8ccdced está en `beta-prueba`, `l-cambiar`, `r-tumes`, `t-txt`, `t-ui`, `v758`, `v759` y `v760`. — [V repo, `git branch -r --contains 8ccdced`]

**T6 A, «recibo repetido» (solo en spec-df)**
- Wilmer, 6 oct: «T6 **opción A** ("me gusta ese cambio")». — [V repo, spec-df:1117]
- Qué cambia (cambia 6l R2, R1 a y D) — [V repo, spec-df:1177-1185]:
  - Hoy queda con el número, sin la billetera.
  - «Ver de dónde sale ›» lleva a Tu plata y baja a «Tu mes» (`#payOrder`), con el título a la vista.
  - Se quitan `shUntil()` y sus claves.
  - «Tu mes» lleva «−» en las salidas.
  - Cuando no alcanza, el consejo corto (`r_short_b`) va arriba en Tu plata.
- Opciones descartadas: B «Hoy sin esa tarjeta»; C «el recibo se queda, más corto. Sigue repetido». — [V repo, spec-df a través de `docs/investigacion/2026-10-05/propuestas/para-wilmer.md:61-66` en dreamy-faraday]
- Pendientes de T6, sin respuesta — [V repo, spec-df:1182-1185]:
  - Atrás vuelve a Hoy arriba: ¿a la tarjeta?
  - Probar el paso 3 del recorrido, que cambia de pestaña en medio.
  - Los atajos de ahorro y de pago quedan en Ajustes y Deudas.
- Construido: 81a7ed0 (T6 A), 22965fc (el «−» cuelga entre columnas), 0ba78d6 (claves sin uso fuera), 12eb04c (margenestest). Está en `beta-prueba`, `l-cambiar`, `t-txt`, `v758`, `v759` y `v760`. **No está en `r-tumes`, `t-ui` ni `v756`.** — [V repo, `git branch -r --contains 81a7ed0`]

**Lo que vino después en la beta (6l U, solo en spec-df)**
- W1: con las deudas en ₡0, la tarjeta de Hoy cuenta el período como Tu plata y el recibo: «un solo "mes" en toda la app (6l R6 a)». Construido en v7.59 (accc24e). — [V repo, spec-df, tabla W de 6l U; commit accc24e]
- W2: «Cambiar» de «Pago a deudas» sin deudas abre «Historial de pagos», como la fila de Tu plata. — [V repo, spec-df, tabla W]
- W3: en pantallas de menos de ~740 px de alto, el marco del recorrido de Tu plata puede dejar afuera las últimas filas y el total. «Queda así». — [V repo, spec-df, tabla W]
- Ingreso sin día de pago fijo (el barbero, T7 punto 5, U5): con `payEvery:'free'` ninguna pantalla dice «hasta el», «te paguen» ni «día de pago»; «Tu mes» cuenta el mes del calendario. Clave nueva `sav_lead_nf`: «Lo que te queda, tu mes y tu ahorro de emergencia.». Va en v7.62, sin construir todavía. — [V repo, spec-df:1241-1245 y la tabla de U5]
- La frase de quincena de Tu plata salió en 880eb10 («demasiado texto») «y no vuelve». — [V repo, spec-df:1607]

### Inferences
- [I] Para el rediseño, «Tu mes» es una palabra cerrada: un solo lugar, título de lista. Una hoja o pantalla aparte con ese nombre choca con la decisión de R1 a.
- [I] T6 A volvió a Tu plata la única casa del desglose del mes. Hoy solo tiene el número y una puerta. Si el rediseño cambia Tu plata, cambia también adónde baja «Ver de dónde sale ›» (`#payOrder`).
- [I] El modo «sin día de pago» (U5) todavía no está construido. Un rediseño de Tu plata tiene que tener dos versiones de los textos («hasta el 24» y la del mes del calendario).

### Gaps
- No encontré si Wilmer aprobó los «detalles fijados al construir» de 6l R (5 oct). Siguen marcados «esperan el visto bueno». [V repo, spec:988]
- R6 b (adónde va la plata al terminar las deudas) no tiene fecha ni encargo.

---

## 2. Spec 6k (presupuesto PRO aparte), sus dos rondas de revisión y 6l U1

### Takeaway
El PRO es una página aparte (`app/presupuesto.html`) con pareja, quincenas, 6 meses, coach «Te sugiero» y CSV. Nunca se aprobó. La matemática cuadra (₡0 de diferencia en 40.869 comparaciones). Lo que falló fue el coach, la lectura de montos, la quincena y la pareja. D1–D15 siguen sin respuesta. El 6 oct salió de la beta (U1), pero sigue en el prototipo (v7.60).

### Cited Findings
**Origen y qué tiene**
- Wilmer, 29 set: «Quiero verlo. Aunque sea un draft. Tiene potencial para el PRO». La forma sale de la estructura del Excel privado de Wilmer (sin sus montos). Guarda en su propia llave y solo **lee** los datos de Homecoming. Solo en español. — [V repo, spec:703-705; commits dec4dea, 0faa039]
- Contenido — [V repo, spec:707-716]:
  - solo yo o en pareja;
  - ingresos con persona, monto y cada cuánto;
  - salidas en 6 grupos (Casa, Comida, Transporte, Familia y salud, Deudas, Ahorro), con de quién es, quién paga y en qué quincena;
  - resultado del mes con porcentajes;
  - quién pone qué en pareja;
  - quincenas;
  - próximos 6 meses con el sobre de los gastos del año;
  - «Te sugiero»: una regla por vez, nunca felicita;
  - filas compactas;
  - CSV para Excel.
- Reparto por porcentaje, Wilmer, 29 set: «siempre va a haber disparidad económica y eso es lo único que lo equipara». Opciones: según lo que gana (por defecto), mitad y mitad, u «Otro porcentaje». — [V repo, spec:716; commit 1f57918]
- Qué no hace: no baja deudas mes a mes, no guarda meses pasados, no se sincroniza, no está en inglés. — [V repo, spec:732]
- Preguntas que se le dejaron a Wilmer: ¿va dentro de Tu plata o como pestaña propia? ¿qué grupos sobran o faltan? ¿se entiende «quién lo paga de su cuenta»? — [V repo, spec:733]

**Ronda 1 de revisión (29 set)**
- Muestra: 16 hogares, 512 escenarios, 4 revisiones y 3 verificadores por lote.
- 133 hallazgos, 79 confirmados, 28 problemas. — [V repo, `docs/investigacion/2026-09-29/presupuesto-revision-SINTESIS.md:3-11`; commit a8a7dbc]
- Hallazgos altos — [V repo, misma síntesis:21-95]:
  - A1: montos con decimales ×100.
  - A2: el primer toque se pierde.
  - A3: cuando falta plata, la sugerencia manda a recortar la pensión alimentaria, la guardería o el alquiler.
  - A4: la sugerencia del sobre pide lo imposible.
  - A5: un gasto del año de este mes no aparece.
  - A6: el orden del coach no sigue el spec.
  - A7: «Quincenas» pinta de rojo algo que es solo de cuándo llega la plata.
- Medios: M1–M15, entre ellos M3 «Rosa el —» y M5 «₡5,000 por quincena» fijo. Bajos: B1–B6. — [V repo, misma síntesis:113-286]
- Matemática: 512 escenarios contra un modelo con fracciones exactas, diferencia ₡0.0. — [V repo, misma síntesis:370-380]
- Las 15 decisiones (sección 5) — [V repo, misma síntesis:397-472; spec:731]:
  - D1: quincena corta como acomodo, sin rojo.
  - D2: no nombrar un gasto cuando falta plata.
  - D3: frases del sobre.
  - D4: el aguinaldo cubre diciembre.
  - D5: campo «Aparto de más».
  - D6: gasto del año de este mes.
  - D7: no entra plata.
  - D8: en pareja, a uno no le alcanza.
  - D9: uno de los dos no gana.
  - D10: ahorro de emergencia con unidad propia.
  - D11: sobra plata.
  - D12: gastos del año en pareja.
  - D13: «Solo yo» con datos de pareja.
  - D14: pago por semana.
  - D15: deshacer al quitar una fila.
  - Orden propuesto del coach: no entra plata → falta plata → gasto del año de este mes → en pareja a uno no le alcanza → sobre → acomodo de quincenas → ahorro → sobra plata.

**Ronda 2, de cierre (29 set)**
- De 15 arreglos, 12 cierran.
- «El primer toque» quedó dudoso (nadie lo probó en Safari) y trajo 4 regresiones con una sola causa.
- «Colones enteros» y «etiquetas» no cerraban del todo.
- Después vino la tanda 2: redondear una sola vez la parte de cada uno en pareja; campos al día al salir. — [V repo, spec:721-729; `docs/investigacion/2026-09-29/presupuesto-cierre.md`; commits ca11cdd, 67f1cb4, 461821c]
- Dos cambios de pantalla entraron sin anotarse: la fila automática con borde punteado y «Quitar» de 44 px. «Wilmer decide si el punteado queda». — [V repo, spec:730]
- Las pruebas que siguen marcando lo que espera decisión: `presupuestocheck.py` (D2, D7, D9 se listan aparte). — [V repo, CLAUDE.md, lista de pruebas]

**6l U1 (6 oct): fuera de la beta**
- Wilmer, 6 oct: la beta sale del prototipo «sin el presupuesto PRO». — [V repo, spec-df:1251-1253]
- «Sin `app/presupuesto.html`: no está aprobado (6k, 6l R).» Se quita de `beta-prueba` en un commit propio. «El archivo y su historia siguen en el prototipo». — [V repo, spec-df:1262]
- Commit 7bd0d98 «Quita app/presupuesto.html de la beta (spec 6l U1); sus pruebas se saltan y lo dicen». Solo está en `origin/beta-prueba`. — [V repo, `git branch -r --contains 7bd0d98`]
- Hoy `presupuesto.html` existe en `proto/v760`, `v759`, `v758`, `v756`, `l-cambiar`, `t-ui`, `t-txt`, `union`, `r-tumes`, `keen-newton` y `dreamy-faraday`. No existe en `beta-prueba` ni en `main`. — [V repo, `git cat-file -e <rama>:app/presupuesto.html`]
- «Queda para después de la primera tanda: … el presupuesto PRO». — [V repo, spec-df:1917]
- Research previo del PRO (29 set) — [V repo, `docs/BITACORA.md:355`, sobre `presupuesto-SINTESIS.md`]:
  - no armar un flujo largo: el informe A tenía 14 pantallas;
  - lo siguiente es preguntar al cierre del período: «¿Te alcanzó?»;
  - coach sin felicitar: un estudio en México vio subir la morosidad al felicitar;
  - repartir según lo que gana no tiene estudio contra el 50/50.

**Visto en la captura de hoy (v7.60)**
- En «Quincenas», con pago una vez al mes el 24, «Del 1 al 15: Queda −₡677,104» sale en rojo. Es el A7/D1 que sigue sin decidir. — [V repo, captura `f1-presupuesto-pro-mis-3-v760-dia.jpg`, proto/v760@46d8af1]
- «Te sugiero» del sobre: «En diciembre el sobre de los gastos del año queda en −₡272,584 por Marchamo y Regalos de diciembre. Te sugiero apartar ₡137,000 más cada mes desde ahora.» — [V repo, captura `f1-presupuesto-pro-mis-2-v760-dia.jpg`]
- «El mes» trae una barra apilada de colores: Gastos 55 %, Deudas 36 %, Ahorro 6 %. — [V repo, misma captura]
  - Ojo: 6l R dejó «barra y puntos de color» fuera de la app. — [V repo, spec:984]

### Inferences
- [I] El PRO tiene dos piezas que la app no tiene y que el research de la ronda 2 pide: un horizonte de meses (el sobre) y la pareja. Todo lo demás del PRO ya existe en «Tu mes», más simple.
- [I] Antes de mostrar un PRO rediseñado hay que contestar D1 (quincena sin rojo) y D2 (no nombrar gastos). Son las dos fallas que una persona ve primero.
- [I] La barra apilada del PRO está en la pantalla «El mes» y no en la app. Si el rediseño la trae a Tu plata, contradice 6l R «No entra».

### Gaps
- No hay ninguna respuesta de Wilmer a D1–D15 en ninguna rama (busqué en los specs, ESTADO, BITACORA y el log de todas las ramas).
- Tampoco a las tres preguntas de spec:733 (dónde vive, grupos, «quién lo paga»).
- No se sabe si el PRO irá en la app nativa ni con qué modelo de cobro. «No se cobra nada antes del abogado» [V repo, CLAUDE.md, Estado].

---

## 3. SINTESIS-R2 y la página «Voces»: los hallazgos que más pesan

### Takeaway
Con el prototipo reparado, A ganó 23–13. Pero 34 de 36 dijeron «por poco», y entre los perfiles de la beta quedó 9–7. Lo que pesa no es A contra D, sino lo que falla en las dos:
- el ahorro leído como «₡60,000»;
- dos nombres para el ahorro;
- «según el plan» y «mínimos»;
- «Vence el 20» sin mes;
- dos «Tu mes»;
- querer el gasto real y una orden para hoy.

Todo es simulación (el mismo modelo haciendo de 36 personas).

### Cited Findings
- Ronda 1 (prototipo con errores): D 32 de 39 informes. Ronda 2 (reparado): A 23 de 36, D 13. «Clara» 2 de 36, «por poco» 34 de 36. 18 de 34 cambiaron de bando. — [V repo, `docs/investigacion/2026-09-30/presupuesto-r2/SINTESIS-R2.md:15-24, 229`]
- Conteo por grupo:
  - corporativos A 14–6;
  - primera tanda A 5–0;
  - jóvenes D 3–1;
  - las dos personas «reales» simuladas (T1, T2), D 2–0.
  - Entre los perfiles de la beta, A 9 y D 7: empate. — [V repo, misma síntesis:26-34, 230]
- Las quejas que crecieron con el texto real de la app — [V repo, misma síntesis:89-117]:
  - **vence20**: 36 de 36.
  - **dostumes**: 35 de 36.
  - **ingreso** («el 24», salario fijo): 32.
  - **desconfianza**: 32, por el aguinaldo igual al salario.
  - **dosnombres** del ahorro: 30.
  - **gastoreal**: 26, «Esto es lo que planeé, no lo que gasté».
  - **ahorro60**: 19.
  - **suma**: 16.
  - **minimos**: 15.
  - **ordenes**: 15.
  - **letra**: 11.
- «Tus deudas» salta a Hoy sin aviso: 29 informes. — [V repo, misma síntesis:112]
- Tareas — [V repo, misma síntesis:174-202]:
  - Las únicas donde A y D se separan son T4 (¿cuánto llevás ahorrado?: A 9 fallan, D 14, 2 sin salir) y T7 (¿qué tocás para ver lo que gastás?).
  - T3 (deudas y de dónde sale) falla 11 y 11. T8 (qué te dice la app que hagás) falla 15 y 15.
  - Toques perdidos: A 36, D 62. «¿La usarían?» 36 de 36 «quizá».
- T1 (62, renta): «₡41,292. Dice hasta el 24. A mí nadie me paga el 24». «¿Según cuál plan? Yo no hice ningún plan». «¿Y esto para qué tiene cuadrito?». «Me muestra números. Yo quiero que me diga: hoy guardá tanto, hoy pagá tanto». — [V repo, misma síntesis:131-136]
- T2 (30, minicuotas): «Tu plata no sé si es ahorro o gasto. Tu mes sí me dice qué hay ahí». «Que pague el carro, 215 mil. Pero no me dice qué hago con los 21 mil que me quedan». — [V repo, misma síntesis:156-163]
- El tercer diseño que piden sin que nadie lo proponga: la lista de D con la tarjeta del ahorro a la vista y una sola cosa llamada «Tu mes». Es la base de 6l R. — [V repo, misma síntesis:214]
- Recomendación del sintetizador — [V repo, misma síntesis:240-248]:
  1. No decidir A contra D con esto.
  2. Arreglar antes lo que falla en las dos.
  3. Si se construye, A con tres cosas de D.
  4. El nombre de la pestaña sigue abierto.
  5. La frecuencia de uso no sale de ninguna simulación.
- Límites declarados: mismo modelo; los datos de ejemplo distorsionan; el reloj del 30 de setiembre infla «vence el 20»; no se probó Progreso, la bienvenida, Armá tu plan ni Ajustes. — [V repo, misma síntesis:227-238]
- Hallazgos que ya entraron después — [V repo, spec-df 6l S y T; commit ef9375c]:
  - «vence el 30» en v7.51;
  - el aguinaldo en blanco (R7);
  - «Tus deudas» ya no saca a Hoy (R5);
  - una sola «Tu mes» (R1 a).
- La página «Voces» (dos rondas) está publicada como artefacto (versión 4). Se genera con `presupuesto-r2/voces.py` y `voces_r2_datos.py`. — [V repo, `docs/ESTADO.md:65`; `ls docs/investigacion/2026-09-30/presupuesto-r2/`]
- Antes, la investigación A contra D (30 set) concluyó: «D no esconde menos que A: esconde otras cosas». Veredicto híbrido: construir A de modo que pasar a D sea renombrar y reordenar. — [V repo, `docs/BITACORA.md:483-488`]
- «Dónde vive el presupuesto» (29 set) tenía 5 opciones — [V repo, `docs/BITACORA.md:458-465`]:
  - A: tarjeta «Tu mes» que abre una hoja (recomendada).
  - B: Tu plata en tres partes.
  - C: quinta pestaña. No, porque «Presupuesto» no cabe a 320.
  - D: Tu plata pasa a ser «Tu mes».
  - E: dentro de Hoy.

### Inferences
- [I] Para un rediseño, los hallazgos que más limitan son cuatro:
  1. El ahorro mensual no puede leerse como el total (ahorro60, dosnombres).
  2. El gasto real no existe, y 26 de 36 lo extrañaron. El rediseño tiene que decir «planeado», o abrir la fase 2 de 6e9 B: «¿Te alcanzó esta semana?».
  3. «Una orden para hoy» (T1, T2, 15 fallas en T8).
  4. El nombre «Tu plata» no está resuelto: 13 de 36 no saben qué hay adentro. Aun así, el abanico del 30 set dejó «Tu plata».
- [I] Las tareas que discriminan con gente real son T4 y T7. Sirven como criterio para el rediseño.

### Gaps
- No abrí la página «Voces» publicada: este frente no sale a internet. Me basé en la síntesis y en los archivos que la generan.
- No hay ningún dato con personas reales sobre «Tu mes» ya construido (v7.56 en adelante).

---

## 4. Progreso: la decisión 6l F4 «Progreso B, corto a la vista», el abanico, la maqueta I y lo construido

### Takeaway
Wilmer eligió Progreso B el 1 oct, con la regla de «los dos que siguen» escrita en el spec. Está construido desde v7.52. El 3 oct se ajustó en 6l S 4: se quitó la frase del primer sticker y se agregó la tira que se desliza con los 26. La maqueta I (7 oct) solo movió «¿Cómo funciona…?» al final y alineó flechitas; el tarrito no se tocó. Siguen abiertos el tarrito como compañero, el arte del camino, las cajitas en Progreso y los rótulos.

### Cited Findings
**El abanico (30 set)** — [V repo, `docs/investigacion/2026-09-30/simplificar/fase3/ABANICO.md:86-88`]
- Problema medido: con la persona nueva, Progreso tiene 467 palabras, y el 79 % es la lista de 26 logros. A los dos años, 12–15 pantallas. — [V repo, ABANICO.md:24]
- **A · Tarrito y tres puertas** (568 → 43 palabras). La tester la prefirió («no hay que bajar»). Contra: «una lista de menú»; el sticker que cae queda escondido; a 320 no hay nada tocable.
- **B · Corto a la vista** (568 → 98, 1,5 pantallas). La tester la puso última: «siete números antes de llegar a mis pagos», «dos cajitas vacías me muestran lo que no tengo». La hija: «la que más informa; fechas en palabras "por fin"». El crítico: «la regla "los 2 que siguen" no existe».
- **C · Lo ganado a la vista**: tablero de stickers ganados. La hija la prefirió: «la única que me da ganas de abrir, como el álbum de la Selección». Contra: elimina el capital pagado (§1).
- La recomendación del abanico era **C con la frase de A**. Wilmer eligió B. — [V repo, ABANICO.md:219, 238; spec:758]

**La decisión** — [V repo, spec:758; spec:785]
- Wilmer, 1 oct, 6l A F4: «Progreso B, "corto a la vista"». Tarrito; tres stickers (el último ganado y los dos que siguen); los tres últimos pagos con la fecha en palabras; «Ver los 18 pagos ›».
- Regla escrita: «los que siguen» son los dos logros no ganados más cerca de ganarse por `prog`, sin sorpresas. Si empatan, manda `ACH_GROUPS`.
- «Cuánto del camino llevás» se queda como fila-puerta («› 16 %»), porque C se descartó y §1 pide el capital pagado.
- El sticker que cae (6h) sigue a la vista.
- Progreso A y C, descartados por Wilmer el 1 oct.
- D2-A: las horas solo en dos lugares, Hoy y Progreso. Wilmer: «decimos las horas por todo lado; en Progreso está súper». — [V repo, spec:751]

**Ajuste del 3 oct (6l S, punto 4)** — [V repo, spec:1012-1016]
- Se quita «Tu primer sticker llega con tu primer pago»: contradecía las dos cajitas, que se ganan sin pagar. Commit 2eaaf30.
- Wilmer pidió «que se puedan deslizar de forma lateral los stickers» y «que se deslice correcto». — [V repo, spec:900 (O 4), spec:915 (P 4)]
- La tira se desliza de lado con los 26: primero los ganados, después los que siguen, al final las sorpresas sin nombre. La cuarta cajita asoma. El sticker cae en la cajita que se ve.

**Otros cambios construidos**
- T3: tarrito de noche sin dos tonos (08744bd). — [V repo, spec-df:1137-1142]
- T4a: el valor de la puerta (`.door .val`) en `--text`, también en Progreso (2c57795). — [V repo, spec-df:1144-1145]
- La fecha de un pago de otro año lleva el año (13dfeae, a062ba8). — [V repo, `git log --all`]
- Medido en la prueba con 10 personas simuladas: «Progreso enorme — Resuelto: 3,42 → 1,95 pantallas; 467 → 71 palabras». — [V repo, `docs/BITACORA.md:1390`]
- El tarrito se llena por niveles (v7.41, 7 niveles intermedios). En Progreso no se recorta en franja: «es arte aprobado y se llena por niveles». — [V repo, CLAUDE.md, Estado; `LENGUAJE.md:108`]

**Maqueta I (7 oct)** — [V repo, `docs/investigacion/2026-10-05/finerd/maquetas/I/NOTAS.md`, §1 b, §3 y §5]
- Hecha sobre v7.57.
- En Progreso, solo dos cosas: la fila «¿Cómo funciona esta pantalla?» al final, con el «?»; y 16 px entre el título y el tarrito.
- Flechitas a 347 (antes 347, 351 y 370). «El tarrito no se tocó».
- Preguntas que dejó abiertas para Progreso: 5 (¿cajitas en Tu plata y Progreso?) y 7 (¿te sirven los 16 px?).

**Research del 7 oct (bienvenida, arte, compañero)** — [V repo, `docs/investigacion/2026-10-07/bienvenida-arte/SINTESIS.md:106, 204, 216`]
- Separar el tarrito que se llena (el indicador de Progreso, 6e9 G) del personaje de marca.
- Faltan los niveles 12 % y 87 %, y la línea sale tres veces más gruesa.
- «¿Dónde vive el camino?»: «un espacio grande en Progreso u Hoy». A 96 × 72 px un camino con hitos no se lee.
- Wilmer sobre el arte del camino: «el del hoodie creo que no promete tanto… algo tico no suena mal». Sobre las hojas: «hay arte muy lindo que no me gustaría perder». — [V repo, `LENGUAJE.md:105`]

**Visto en la captura de hoy (v7.60, «base», 8 oct)** — [V repo, `f1-progreso-v760-dia.jpg`]
- Tarrito grande, «58 h», «horas a casa», «Tu tarrito hacia Un mes de trabajo. Faltan 115 h…», «Cuánto del camino llevás 3 % ›».
- Tarjeta «Logros»: tres cajitas «homecoming No. NN», «Tu álbum 8 de 26 ›».
- «Historial de pagos»: «Deshacer el último pago», tres pagos con fecha en palabras y horas, «Ver los 5 pagos ›».
- El título está en mayúscula de oración; la flechita de «¿Cómo funciona…?» sigue arriba.

### Inferences
- [I] Progreso B en el lenguaje nuevo pide decidir tres cosas que Wilmer no ha visto:
  1. ¿El tarrito queda grande, o se le arma una franja propia que respete los niveles?
  2. ¿«Cuánto del camino llevás» y las horas van en cajitas 2 × 2, como en Hoy?
  3. ¿«Deshacer el último pago» se queda en Progreso?
- [I] La tira de stickers de B es lo que más se parece a la «C» que prefirió la hija. Es el punto donde más puede crecer sin traicionar B.

### Gaps
- No hay ninguna maqueta de Progreso en el lenguaje nuevo (I no lo rediseñó; M y N no tocaron Progreso, según sus briefs). [V repo, `M-brief.md:69`, `N-brief.md:49`]
- No hay prueba con personas reales de Progreso B construido.

---

## 5. El lenguaje de diseño (LENGUAJE.md) aplicado a Tu plata y Progreso

### Takeaway
Casi todas las reglas valen para las dos pantallas:
- franja de arte en las tarjetas grandes y arte chico en las hojas;
- cajitas tocables con «›» y celestes en las hojas;
- «Ya pagué» en albaricoque, único resaltado;
- flechitas a 347 px;
- barras de 18 px;
- menos texto;
- «¿Cómo funciona…?» al final;
- densidad dinámica.

Lo que no está decidido para estas dos pantallas: cajitas 2 × 2, rótulos en minúscula de las tarjetas, el tarrito y los datos en cajitas.

### Cited Findings
**Decidido y aplicable** (los números son los puntos de `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md`)
- 2: cajitas 2 × 2. Toda la cajita se toca, «›» arriba a la derecha y sin texto de enlace; en columna bajo 360 px. «es más el aspecto de ponerle flechas para que el usuario lo tome». — [V repo, LENGUAJE.md:10-15]
- 3: densidad dinámica, normal siempre. Se compacta con menos de 700 px de alto o 375 de ancho, sin achicar la letra. — [V repo, LENGUAJE.md:16-20]
- 5: gráficos grandes. La dona a ~72 % del ancho; % afuera en tinta; el color al lado del número. — [V repo, LENGUAJE.md:24-28]
- 6 y 16: el arte lo dibuja el modelo de imagen. En las tarjetas va en franja; en las hojas, chico, nunca en franja: «innecesario poner las imagenes tan grandes en estos toast o tabs». — [V repo, LENGUAJE.md:29-30, 47-48]
- 7: en pantallas chicas se baja, «y está bien». — [V repo, LENGUAJE.md:31-32]
- 8: rótulos de las cajitas en minúscula; «TU PRÓXIMO PAGO» en mayúscula; «los demás rótulos de tarjetas y hojas quedan como están». — [V repo, LENGUAJE.md:33-35]
- 9: sin rótulos que repiten el título. — [V repo, LENGUAJE.md:36-37]
- 10: íconos en filas solo en «¿Cómo funciona esta pantalla?». — [V repo, LENGUAJE.md:38-39]
- 11: flechitas terminan a 347 px en 390 (el borde de adentro de las tarjetas). — [V repo, LENGUAJE.md:40-41]
- 13: «¿Cómo funciona…?» al final de cada pestaña (en las otras pestañas, «hay que confirmarlo con él»). — [V repo, LENGUAJE.md:44]
- 15: «Ya pagué» en albaricoque en toda la app, el único botón con resaltado: «mantengamoslo system wide». — [V repo, LENGUAJE.md:45-46]
- 17: franja en Tu plata, «Lo que te queda», con el velo lleno para llegar a 4,5:1. La maqueta I midió 4,23:1 antes y 5,78:1 después. — [V repo, LENGUAJE.md:49-50; I/NOTAS.md, «Revisión independiente»]
- 18 y 29: las cajitas de las hojas van celestes (`--accent-soft`); en las pestañas, blancas. El celeste se quedó al ver opciones (8 oct). Ya aprobadas: entradas y salidas del ahorro («todo bien»), ¿Y si…? («me encanta como se ve»), el historial de una deuda; «Sus datos» del gasto del año pasa a cajitas. — [V repo, LENGUAJE.md:51-56, 77-83]
- 19: menos texto aprobado en todas las hojas: «los textos reducidos todos queda super». — [V repo, LENGUAJE.md:57-59]
- 23: barras de avance a 18 px (camino, ahorro de Tu plata, álbum): «y la barra de 18px queda aprobada». — [V repo, LENGUAJE.md:64-65]
  - Ojo: el research del 7 oct recomendaba 14 y decía que ninguna guía respalda 14 ni 18. Wilmer eligió 18 después. — [V repo, `2026-10-07/bienvenida-arte/SINTESIS.md:237`]
- 28 y 29: flechitas en «Pagos de este mes», «como en M» (pegadas al nombre). — [V repo, LENGUAJE.md:75-83, 120]
- Regla de Wilmer, 3 oct: «siempre me inclino a la menor cantidad de palabras y deberías pensar así para este proyecto». — [V repo, spec:914]
- **Rechazado** — [V repo, LENGUAJE.md:89-92]:
  - las horas como cifra gigante en Hoy;
  - los «sobres» del BCR como dirección («fue un comentario, no un pedido»);
  - los % dentro del aro.

**Abierto, y toca justo estas pantallas** — [V repo, LENGUAJE.md:94-120]
- «¿Cajitas 2 × 2 también en Tu plata y Progreso? Por ejemplo "Lo que te queda" y "Por semana"… hay que preguntar.» (línea 107)
- El tarrito de Progreso sigue grande, sin franja. (línea 108)
- Los rótulos LO QUE TE QUEDA, TU MES, AHORRO DE EMERGENCIA siguen en mayúscula «hasta que Wilmer diga otra cosa». (línea 109)
- La cajita de ahorro con ₡0 abre una lista vacía.
- Datos en cajitas: los bloques de 2–4 números, como «Tenés hoy» del ahorro y el camino, ¿van en cajitas 2 × 2? Recomendado: sí. (línea 114)
- «Ya pagué» en «Pagos de este mes» son pastillas azul claro con las mismas palabras que el botón albaricoque. Recomendado: albaricoque. (líneas 117-118)
- ¿«Ya lo pagué» (gasto del año) y «Anotar el pago» también en albaricoque? (línea 101)
- La letra del iPhone (tamaño de texto): la app no la sigue.
- Avisos que salieron de Hoy (tasa supuesta, cuotas, lo que vale tu hora).
- Pantallas que faltan: «Tu plata (`vSavings`, con "Tu mes") · Falta» y «Progreso (`vProgress`: camino, tarrito, logros) · Falta». — [V repo, LENGUAJE.md:139-140]
- Base de las maquetas: la versión más nueva del prototipo. LENGUAJE decía v7.57 en `proto/l-cambiar`; hoy la más nueva es v7.60. — [V repo, LENGUAJE.md:126-130; `proto/v760:app/sw.js`]

**Medidas que hay que respetar**
- iPhone instalada: 47 px arriba y 34 abajo (valores de Apple, no medidos). Se simulan con `:root{padding-top:47px!important}`. — [V repo, LENGUAJE.md:124-125]
- Toda medida corre en español e inglés (ESTADO §7b). — [V repo, spec-df:1247]

### Inferences
- [I] En Tu plata, la franja de arte ya está decidida para «Lo que te queda» (punto 17). La pregunta 4 de la maqueta I sigue abierta: ¿y la tarjeta sin lo básico?
- [I] El «Agregué» y el «Usé» del ahorro y los «Ya pagué» de «Pagos de este mes» son los botones donde choca la regla 15 (albaricoque solo en «Ya pagué»). Las pastillas de «Pagos de este mes» dicen «Ya pagué»: por la regla 15 deberían ir en albaricoque. Lo recomienda LENGUAJE, pero falta el sí de Wilmer.
- [I] La fila del ahorro en «Tu mes» («Apartá tu ahorro de emergencia −₡60,000 al mes · Apartado ✓») es la que la ronda 2 marcó como «ahorro60». Con cajitas, el «al mes» tiene que seguir pegado al monto (6l R).

### Gaps
- LENGUAJE no tiene punto 14: la lista salta del 13 al 15. No sé si se borró o se numeró mal. [V repo, LENGUAJE.md:44-45]
- Nada dice cómo se ve «Tu mes» (una lista de 5–6 filas con total) en el lenguaje nuevo: ¿lista en tarjeta blanca, cajitas, o las dos?

---

## 6. Barrido de ramas: dónde está cada decisión

### Takeaway
Las decisiones de presupuesto y Progreso que **no** están en esta rama viven en `claude/dreamy-faraday-wt46rh`, en spec 6l T y U (T6 A, U1, U5, W1–W3 y los cierres de v7.57–v7.60). El código más nuevo está en `proto/v760` (v7.60), y `beta-prueba` (v7.59) es el único sin `presupuesto.html`. No encontré decisiones de presupuesto o Progreso fuera de esas dos fuentes.

### Cited Findings
**Ramas y versiones** — [V repo, `git log -1` y `sw.js` de cada rama]

| Rama | Último commit | Versión | ¿`presupuesto.html`? |
|---|---|---|---|
| `claude/dreamy-faraday-wt46rh` | ab81015, 8 oct | spec 2168 líneas; `app/` quedó en v7.51 (91f0745, 2 oct) | sí |
| `proto/v760` | 46d8af1, 8 oct | v7.60 | sí |
| `proto/v759` | 46f5f1d, 7 oct | v7.59 | sí |
| `beta-prueba` | d525276, 8 oct | v7.59 | **no** (7bd0d98) |
| `proto/v758` | 15b76bc, 7 oct | v7.58 | sí |
| `proto/l-cambiar` | 10ded26, 6 oct | v7.57 | sí |
| `proto/t-txt` / `t-ui` | 22965fc / 81e7d02, 6 oct | v7.56 | sí |
| `proto/r-tumes` | 65c65bb, 5 oct | v7.55 + 6l R | sí |
| `proto/v756` | ff48a15, 5 oct | v7.55 | sí |
| `proto/union` | 2267834, 2 oct | v7.53 | sí |
| `claude/keen-newton-oi0v5e` | 9ffc3a4, 30 set | v7.50 | sí |
| `main` | 3ab9535, 28 set | v7.16 | no |

**Decisiones que solo están en `dreamy-faraday` (spec-df)**
- T6 A, recibo (6 oct). — [V repo, spec-df:1117, 1177-1185]
- U1, beta sin presupuesto PRO (6 oct). — [V repo, spec-df:1251-1262]
- U5, ingreso sin día de pago (`sav_lead_nf`, «Tu mes» del mes calendario). — [V repo, spec-df, sección U5]
- W1–W3, un solo período en Hoy, el recibo y Tu plata. — [V repo, spec-df, tabla W]
- La frase de quincena de Tu plata que «no vuelve» (880eb10). — [V repo, spec-df:1607]
- «Queda para después de la primera tanda: … el presupuesto PRO». — [V repo, spec-df:1917]
- Rediseño de Tu plan pedido por Wilmer el 8 oct (Deudas, no Tu plata): «el porqué debería de estar en una zona más detallada»; «Terminás todo en unos {n} meses», «Sin el mes». — [V repo, spec-df, cierre de v7.60, puntos 2, 7 y 8; `docs/investigacion/2026-10-08/tu-plan-rediseno/OPCIONES.md` en dreamy-faraday]
- Documentos que solo están ahí: `docs/investigacion/2026-10-05/propuestas/para-wilmer.md` (opciones A/B/C del recibo), `2026-10-06/beta5/*`, `2026-10-06/v757/CIERRE.md`, `2026-10-07/v758/*`, `2026-10-08/v759/*`, `2026-10-08/v760/*` y `2026-10-08/tu-plan-rediseno/*`. — [V repo, `git diff --name-status claude/investigacion-finerd origin/claude/dreamy-faraday-wt46rh -- docs`]

**Lo demás**
- `docs/BITACORA.md` es igual en las dos ramas (`diff` vacío). `docs/ESTADO.md` difiere: 276 líneas aquí y 233 allá. Las ramas `proto/*` no traen ESTADO ni BITACORA. — [V repo, `git show <rama>:docs/...`]
- Commits de presupuesto y Progreso en todas las ramas: 30 con «presupuesto» (`git log --all -i --grep`). Los del 6l R son los listados en la sección 1. — [V repo]
- 6l R y su diseño (52b35e3, 0865d3b) están en `dreamy-faraday` y en esta rama. — [V repo, `git branch -r --contains`]

### Inferences
- [I] Para el research de rediseño, la base de código correcta es `proto/v760`, y la de spec, `dreamy-faraday`. La rama `claude/investigacion-finerd` no ve T6 ni U.
- [I] Wilmer dijo «creo que todo está en el repo». El barrido lo confirma para presupuesto y Progreso: no apareció ninguna decisión que no esté escrita en algún spec o investigación.

### Gaps
- No revisé las ramas `proto/anillo`, `proto/tour` ni `proto/t-ui` más allá de la versión. Por nombre y fecha no son de presupuesto. [I]
- No pude ver los chats de claude.ai. Solo lo que quedó en git.

---

## 7. Capturas «antes» (v7.60, `proto/v760`@46d8af1)

### Takeaway
Las capturas están en `docs/investigacion/2026-10-08/presupuesto-rediseno/imagenes/f1-*.jpg`:
- 390 × 844 a 2×, con reloj fijo el 8 oct de 2026 a las 15:00;
- `loadDemo('base')`, recorrido y consejos vistos, en español, de día y de noche;
- cero errores de consola;
- todas pesan 400 KB o menos.

Muestran la v7.60, que **no** tiene el lenguaje nuevo (las maquetas I, M y N viven aparte).

### Cited Findings
**Cómo se hicieron**
- Guion: `scratchpad/bp-shots.py`. Copia: `git archive origin/proto/v760 app`.
- Las páginas largas se sacan con el viewport del alto de la página, para que la barra de pestañas quede abajo. En la primera corrida, la barra fija tapaba la fila del ahorro.
- Las páginas muy largas van partidas en columnas lado a lado. — [V repo, guion en el scratchpad]

**Archivos**
- `f1-tuplata-v760-dia.jpg` / `-noche.jpg`: Tu plata entera, partida en 4 columnas.
- `f1-tuplata-vista-v760-*.jpg`: lo que se ve sin bajar.
- `f1-hoja-pagosdelmes-v760-*.jpg`: la hoja «Pagos de este mes», abierta desde «Tus deudas» de «Tu mes». **No existe una hoja «Tu mes» ni recibo:** 6l R lo prohíbe y T6 A quitó el recibo.
- `f1-progreso-v760-*.jpg`: Progreso entero.
- `f1-hoy-v760-*.jpg`: Hoy entero, con «Hasta tu día de pago» y «Ver de dónde sale ›» (T6 A).
- `f1-presupuesto-pro-inicio-v760-*.jpg`: el PRO al abrir.
- `f1-presupuesto-pro-mis-1..4-v760-dia.jpg`: las pestañas Armar, El mes, Quincenas y 6 meses, con «Empezar con mis números».
- `f1-presupuesto-pro-mis-1-v760-noche.jpg`.
- `f1-presupuesto-pro-pareja-1` y `-3-v760-dia.jpg`: el ejemplo de pareja.

**Lo que muestran** — [V repo, capturas vistas con Read]
- **Tu plata:**
  - «Lo que te queda ₡41,292», «Por semana: unos ₡9,000, para lo que no está en lo básico.», dibujo chico de la billetera en la esquina (no franja).
  - «TU MES»: Te llega al mes ₡1,450,000 › / Lo básico −₡800,000 («Casa, comida, pasajes y recibos») › / Tus deudas −₡520,000 («Al mes, en total») › / Apartá tu ahorro de emergencia −₡60,000 al mes («Apartado ✓», en verde) › / Gastos del año −₡28,708 («Una parte cada mes») › / **Lo que te queda ₡41,292** / «El ✓ aparece solo cuando anotás el pago o lo que apartaste.».
  - Después: Ahorro de emergencia ₡1,800,000, «2.2 meses de lo básico», barra fina con marcas 1, 2 y 3 meses, «Siguiente paso: tres meses ₡2,400,000», «Te faltan ₡600,000… llegás en agosto 2027», «Agregué», «Usé», «Entradas y salidas».
  - Luego: UN CONSEJO; GASTOS DEL AÑO con Riteve, Marchamo y Regalos de diciembre; TU AGUINALDO con el campo vacío (R7).
  - Rótulos en mayúscula. La barra es más fina que 18 px.
- **Hoja «Pagos de este mes»:** tres deudas con «Ya pagué» en pastillas azul claro, no albaricoque; «Recordármelos en el calendario»; un párrafo largo.
- **Progreso:** ver la sección 4.
- **Hoy:**
  - «TU PRÓXIMO PAGO ₡140,000 Tarjeta BAC. Toca pagar el 5.» con fecha de hoy 8 de octubre: el caso «vence el 20» de la ronda 2, con otro número.
  - «Ya pagué» azul. «Anotar un pago extra ›».
  - «HASTA TU DÍA DE PAGO: Te quedan ₡41,292 hasta el 24 · Ver de dónde sale ›».
- **PRO:** «BORRADOR PRO» en albaricoque y pestañas Armar / El mes / Quincenas / 6 meses. El mes trae la barra apilada de colores y «TE SUGIERO» con borde albaricoque. En Quincenas, «Del 1 al 15 · Queda −₡677,104» sale en rojo.

### Inferences
- [I] El «antes» que importa para el rediseño es doble: v7.60 (lo construido, esta carpeta) y la maqueta M/N (el lenguaje nuevo en Hoy y Deudas, en `docs/investigacion/2026-10-05/finerd/imagenes/`). Tu plata y Progreso nunca se pasaron por M ni N.

### Gaps
- No comprobado en iPhone, Safari ni el visor de claude.ai. Las capturas son de Chromium y no llevan las barras del iPhone (47/34 px).
- Solo en español. No capturé a 320/360 ni en inglés.
- El ejemplo «base» tiene los pagos en agosto y setiembre, y ninguno en octubre. La hoja «Pagos de este mes» sale sin nada pagado.
