# Progreso: qué más poner y cómo equilibrar las pestañas (30 oct 2026, P051)

Pedido de Wil, 30 oct 01:10:47Z (cmsg_0133ZathTTJuAGqCPyYETvPGRmFBr2XqhJ5z8UiukhWSLj). Exploratorio: no se construye nada sin su sí. Lo que ve Wil es la página publicada; este archivo es su copia para el libro.

Base: tanda de Progreso contestada (1A, 2A, 3A, 4A; base de datos de la página «Progreso: 4 preguntas», 01:08Z).

Fotos: `/mnt/project-files/diseno/progreso-30oct/fotos/`. Maquetas sobre la app de `beta-prueba` (v7.80.2), a 440 × 956, de día y de noche. Textos sin aprobar. No comprobado en iPhone.

Para correr los scripts: en una carpeta aparte, `git show origin/beta-prueba:app/index.html > app.html`, copiar ahí los `.py` y correr `python3 medir.py`, `medir2.py`, `maqp.py`, `equi.py`, `anim.py`. Chromium en `/opt/pw-browsers/chromium`.

## 1. Carga medida (v7.80.2, datos de ejemplo)
| Pestaña | Pantallas (956 px) | Palabras | Cifras | Toques | Cajitas |
|---|---|---|---|---|---|
| Hoy | 1.28 | 71 | 6 | 8 | 4 |
| Deudas | 2.13 | 149 | 17 | 13 | 0 |
| Tu plata | 2.36 | 115 | 21 | 17 | 5 |
| Tu plata + PRO (5 grupos) | 3.24 | 175 | 34 | 25 | 11 |
| Progreso | 1.65 | 210 | 16 | 34 | 0 |

## 2. Equilibrio propuesto (medido con `equi.py`)
- Barra 1-2-3 meses, «Siguiente paso» y «Entradas y salidas» del ahorro: de Tu plata a Progreso. En Tu plata quedan el saldo, «Agregué», «Usé» y una fila nueva «Cómo va tu ahorro ›».
- Gastos del año: las 3 filas detrás de «Ver los 3 gastos del año ›». «+ Agregar un gasto del año» se queda.
- Tira de stickers: una fila «Tus logros · 8 de 26 ›». Esto invierte la recomendación de la tanda del 29 oct (dejar tarrito y stickers).
- Hoy: la cajita del 3 % pasa a «Se va primero · feb. 2027 · Tarjeta BAC». Hoy pierde una cajita que Wil usa; el 3 % sigue en el tarrito. Riesgo: «Se va primero» queda debajo de «Tu próximo pago».
- Resultado: Tu plata 2,260 → 1,858 px (2.36 → 1.94); Progreso 1,579 → 2,169 px (1.65 → 2.27); Hoy 1,225 px igual. Tu plata con PRO ≈ 2.8 (estimado, no medido).

## 3. Research
1. «Ya se fueron X de N» y sello «Pagada» (Gal y McShane 2012). Código. Contador solo desde la primera.
2. Cuánto llevás de cada deuda (Kettle y otros 2016). Ya existe: Deudas muestra «27% pagado» (`debtPaidPct`). No se repite.
3. «Este mes bajaste {n} h»: ya aprobado (3A).
4. Avance del ahorro de emergencia: se mueve de Tu plata.
5. Qué hizo tu último pago: «De ₡140,000, ₡117,864 bajaron tu deuda y ₡22,136 fueron intereses» (pago BAC del 5 set., ejemplo). Amar y otros 2011, según el resumen de la universidad; el artículo no se pudo abrir. Después de la beta.
6. «Tu fecha se adelantó»: Undebt.it lo usa; sin estudio independiente. Después de la beta.
7. Intereses ahorrados contra mínimos: efecto chico del aviso en EE. UU. (+0.5 puntos sobre 5.7 %; Agarwal y otros 2015). No por ahora.

Contexto CR: casi la mitad de los hogares con deudas; 1 de cada 4 paga cuotas de más del 30 % del ingreso (nota de prensa sobre INEC 2022). La cifra de la Sugef de la primera versión estaba al revés y se quitó.

## 4. Formas
- A · Filas (1A, aprobada).
- B · Burbujas, la grande es la próxima. Riesgo: tamaño leído como monto.
- B2 · Burbujas del tamaño de cada deuda (la otra lectura de «una primera deuda más grande»). La próxima queda chiquita.
- C · El camino a casa (línea de tiempo).
- D · Cajitas (recomendada): 1A con tres cambios: cajitas, sello «PAGADA ✓», «Ya se fueron X de N» desde la primera. Sin barra ni %.
- Lo dinámico: secuencias de 3 cuadros `D-anim.gif` y `B-anim.gif` (no la animación final).

## 5. Preguntas a Wil (en la página)
1. Forma: D (recomendada) / A / B / B2 / C.
2. Equilibrio: todo (recomendada) / solo Tu plata y Progreso / nada.
3. Stickers: fila «Tus logros» (recomendada) / quitarlos de Progreso / la tira como hoy.
4. Cuándo: partido, la forma y lo que se mueve con el rediseño y lo nuevo después de la beta (recomendada) / todo después / todo antes.

## 6. Revisión
Revisor independiente (agente general, esfuerzo high, contexto nuevo), terminado 01:33Z: «no se entrega todavía», 10 hallazgos. Corregidos: cifra Sugef al revés; % por deuda ya existente; D cambiaba la 1A más de lo dicho; cita recortada de las burbujas (se agregó B2); el equilibrio medido no era el descrito (se rehízo y se volvió a medir); Hoy de noche y el choque con «Tu próximo pago»; contador en 0; posiciones de B con 5; fila de logros suelta; % inflado en «después»; fuentes sin evaluar; formas en vos y «Cómo llegué aquí» (en la página).

## 7. Ronda 2: A, C y D más a fondo (pedido de Wil, 30 oct 02:52:03Z)
Palabras de Wil (cmsg_0133ZathTTJuAGqCPyYETvPG4FiYmDjw4J22ZGTr4XtFVh): «podemos investigar la A C y D de las propuestas? … en cajitas me gustó ese sello de pagada pero ojalá centrado el sello y grande, exploremos».

Respuestas guardadas en la página al empezar la ronda 2: solo p4 = C («Todo antes de la beta», 02:49:36Z). p1, p2 y p3 no estaban guardadas.

Variantes (script `maqv.py`, fotos en `/mnt/project-files/diseno/progreso-30oct/fotos/ronda2/`; el sello es texto y borde con CSS, no arte):
- D1 · El sello en su cajita (recomendada): el sello cae grande y centrado en la cajita grande el mes que se va; después la pagada queda en una cajita chica con el nombre arriba y el sello centrado.
- D2 · Sello enorme a lo ancho, con el nombre adentro; una cajita a lo ancho por pagada (~135 px cada una).
- D3 · Sellos redondos, como de pasaporte, en «Tus sellos»; queda junto a los stickers.
- A2 · Filas con sello entre nombre y fecha.
- A3 · Lista numerada que se tacha (sin sello).
- C2 · Línea de metro de lado, paradas parejas (no a escala), 3 deudas pendientes a la vista.
- C3 · Camino hacia abajo a escala de tiempo (8 px por mes, mínimo 60 px entre paradas), sello en lo ya pasado.
Pregunta 5 de la página: cuál variante seguimos (D1 recomendada; también «Ninguna todavía»).

Hallazgos al armar: con escala de tiempo real, las deudas cercanas (ene. y abr. 2027) se enciman; C3 las separa y lo dice. En C de lado con escala real no cabían las etiquetas; C2 quedó sin escala. La página tenía desborde horizontal de 15 px a 360 desde la primera ronda (`main` en grid sin `min-width:0`); corregido.

Revisión independiente (agente general, esfuerzo high, contexto nuevo), 30 oct ~03:13Z: «se puede entregar diciendo X». Corregido: A2 se rompe a 320 px y con «Préstamo Popular» (dicho en la página); D2 se sale con nombres largos (dicho; refuerza D1); «llegaste» → «llegás»; preguntas 1 y 5 se pisaban (la 5 reemplaza a la 1); la página ahora dice que D2 es lo pedido al pie de la letra y por qué se recomienda D1; fotos del momento con contador y «La próxima»; sello encima de las cajitas en el cuadro que cae; línea de C3 desde el primer punto; «HOY» en mayúscula; letra del sello redondo. La página del repo apunta a `img/`; las fotos están en `/mnt/project-files/diseno/progreso-30oct/fotos/ronda2/` y en la página publicada.

## 8. Ronda 3: A3 y C2, sin sello (Wil 30 oct 03:34:07Z, última ronda)
Palabras de Wil: «A3 y c2 profundicemos, el sello no me gustó»; 03:35:51Z: «demos chance a ver como queda la ultima iteración para meterlo y seguir construyendo». El sello grande (D1–D3, A2) queda descartado.
Variantes (`maqv3.py`, fotos en `/mnt/project-files/diseno/progreso-30oct/fotos/ronda3/`): A3a casillas que se marcan solas; A3b tachadas juntas abajo; A3c cuenta regresiva («en 4 meses», mes chiquito) — recomendada; C2a metro limpio (3 paradas y la casa); C2b el punto avanza con el % pagado de la próxima; C2c metro grande de a tres, se desliza. Pregunta 6 en la página; caja que pide confirmar la 4 (guardada C).
Revisión independiente (agente general, esfuerzo high) 30 oct ~03:46Z: «se puede entregar diciendo X». Corregido: «de la Préstamo Popular» → «de Préstamo Popular»; A3c a 320 px (el tiempo ahora baja de línea; los nombres todavía se parten: al construir, el tiempo va debajo del nombre); bolitas de C2c; nota de A3c («se tache»). Dicho en la página: A3a es la más fiel a «tachar»; las C2 se salen a 320 px (ancho fijo en la maqueta); qué es «todo» en la pregunta 4. Cuentas de «en N meses» verificadas por el revisor.

## 9. Elegida: A3b con cuenta regresiva (Wil 30 oct 04:10:27Z)
Palabras de Wil: «A3b con cuenta regresiva y ya respondí el resto revisa bien». Guardado en la página a esa hora: p4 = C (vuelta a guardar 04:10:12Z) y p6 = A3b. p1, p2, p3 y p5 no aparecen en la base.
Maqueta `maqv4.py` (función A3bc): lista pendiente numerada en el orden del plan; la próxima resaltada con su color; debajo del nombre, «en N meses · mes»; abajo «Tachadas» con pastillas tachadas y ✓; contador «Ya se fueron X de N»; sin sello. Fotos: `/mnt/project-files/diseno/progreso-30oct/fotos/elegida/`.
Revisión independiente (agente general, otro modelo, esfuerzo high), 30 oct ~04:13Z: «se puede entregar». Notas para construir: mes y año sin corte a 320 px; «Ya se fue 1 de 3» en singular; con avalancha la cuenta regresiva puede no subir fila a fila (el orden del plan no es el de fechas); pastilla tachada de día 4,46:1, apenas bajo 4,5.
Wil 04:22:45Z: «Quita ese texto de cuanto falta para que se tache, es innecesario»: nota de abajo quitada. Después, por tarjeta: equilibrio «Todo» (04:22:21Z) y fila «Tus logros · 8 de 26 ›» (04:22:28Z).

## Fuentes
- Kettle, Trudel, Blanchard y Häubl (2016), JCR 43(3): https://ideas.repec.org/a/oup/jconrs/v43y2016i3p460-477..html
- Gal y McShane (2012), JMR 49: https://www.kellogg.northwestern.edu/academics-research/research/detail/2012/can-fighting-small-battles-help-win-the-war-evidence
- Amar y otros (2011), JMR 48: https://source.washu.edu/2011/07/to-reduce-debt-focus-on-high-interest-loans-first/
- Kivetz, Urminsky y Zheng (2006), JMR 43: https://business.columbia.edu/faculty/research/goal-gradient-hypothesis-resurrected-purchase-acceleration-illusionary-goal
- Agarwal y otros (2015), QJE (NBER w19484): https://www.nber.org/papers/w19484
- Cleveland y McGill (1984), resumen de curso: https://info3312.infosci.cornell.edu/slides/04-graphical-perception.html
- Undebt.it (comercial): https://undebt.it/how-undebt.it-works.php
- CRHoy sobre INEC: https://crhoy.com/nacionales/496-de-los-hogares-estan-endeudados-segun-inec/
