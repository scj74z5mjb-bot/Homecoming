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

## Fuentes
- Kettle, Trudel, Blanchard y Häubl (2016), JCR 43(3): https://ideas.repec.org/a/oup/jconrs/v43y2016i3p460-477..html
- Gal y McShane (2012), JMR 49: https://www.kellogg.northwestern.edu/academics-research/research/detail/2012/can-fighting-small-battles-help-win-the-war-evidence
- Amar y otros (2011), JMR 48: https://source.washu.edu/2011/07/to-reduce-debt-focus-on-high-interest-loans-first/
- Kivetz, Urminsky y Zheng (2006), JMR 43: https://business.columbia.edu/faculty/research/goal-gradient-hypothesis-resurrected-purchase-acceleration-illusionary-goal
- Agarwal y otros (2015), QJE (NBER w19484): https://www.nber.org/papers/w19484
- Cleveland y McGill (1984), resumen de curso: https://info3312.infosci.cornell.edu/slides/04-graphical-perception.html
- Undebt.it (comercial): https://undebt.it/how-undebt.it-works.php
- CRHoy sobre INEC: https://crhoy.com/nacionales/496-de-los-hogares-estan-endeudados-segun-inec/
