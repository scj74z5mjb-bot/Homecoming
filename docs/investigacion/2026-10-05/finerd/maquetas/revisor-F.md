# Revisor (modelo grande) · maquetas F1, F2 y F3 (6 oct 2026)

**Cuento:** 2 bloquean (la comparación, no la app) · 6 para arreglar · 9 notas. Medido con Playwright (Chromium, reloj fijo, `loadDemo('base')`); guiones en el scratchpad de la sesión (`rev-F/`). Las cifras «sin bajar» de las tres NOTAS cuadran al píxel. Ninguna desborda ni da errores de consola. Ninguna muestra horas en Deudas ni en Tu plata.

## Bloquean (antes de mostrarlas)
1. **Hoy, las tres:** las cajitas no coinciden ni en contenido ni en alto (a 390: 104 px en F1, 147 en F3, 192 en F2 con puerta de texto). Lo que mide «sin bajar» termina siendo el diseño de la cajita, no la idea.
2. **F2 y F3, Hoy:** la píldora «Más abajo» no se va (la v7.55 no tiene los 6,5 s de D2). Tapa «Tarjeta BAC · Toca pagar el 5.» en F2 a 375 y 320 y en F3 a 320, y las cajitas a 390 y 375.

## F1
- Nota (para la app): «Te faltan» + número + «horas de trabajo para salir» con dos claves es frase armada; con 1,2 h dice «Te faltan 1 horas…». En la app, una clave con {hours} y su forma para 1.
- Nota: la cabecera y la cajita «Debés en total» abren la misma hoja; a 320 las cifras de las cajitas bajan a 16 px.
- A favor: la más robusta; a 375×548 y 390×664 (Safari con barras, supuesto) el pago y las dos cajitas siguen enteros.

## F2
- Arreglar: Hoy solo cumple a 390×844 con 8 px; a 375×667 y 390×664 las cajitas quedan abajo.
- Nota: el mismo «1 horas»; en inglés «You have 1,935 hours…» se puede leer como «tenés tiempo».
- Nota: la lista no tiene «Ya pagué»; con menos de 600 px de alto esconde la ventanita; con menos de 360 px de ancho, «En 3 deudas.».

## F3
- Arreglar: a 375×647 (app instalada con barra de estado, supuesto) las cajitas no caben; el «sí» vale solo con 667 exactos.
- Arreglar: a 390×844 con el ejemplo la banda nunca se encoge (la página baja 66 px).
- Arreglar: con la banda a medio encoger, de día, el rótulo da ~3,6–3,8:1 (estimado de captura; mínimo 4,5).
- Arreglar: «Ya pagué» albaricoque en Hoy y azul en los sobres.
- Arreglar: «hasta el / 24» deja el 24 solo.
- Nota: con menos de 700 px de alto esconde la fecha y la frase de abajo de Deudas; el título baja a 26 px; la tarjeta del nombre baja al final de Hoy.
- Nota, riesgo en iPhone: la escala y el velo dependen de un oyente de scroll (puede ir a saltos); pegarse arriba es del navegador. `24vh` usa el alto grande de Safari; `color-mix` pide iOS 16.2+.

## Las tres
- Sacan de Hoy el aviso de tasa supuesta (`apr_note`) y el de compras a cuotas (`hours_cuo`): información honesta; lo decide Wilmer.
- «Horas a casa» como cajita (F2, F3) no rompe D2-A al pie de la letra, pero deja dos cifras de horas en Hoy y «a casa» se confunde con «te faltan».
- Pruebas: los carruseles necesitan excepción en botonestest y medir-maq.py; las tres rompen hoytest, v725, achtest, v727, v729 y v734; F3 además iniciotest, qtest, cuotastest y tourtest «chica».

## Qué unificar antes de mostrarlas
1. Las mismas dos cajitas: «Hasta que te paguen» y «Debés en total»; sin «Horas a casa».
2. La misma cajita: se toca entera, con ›, sin puerta de texto.
3. F3 usa F2-SOBRE tal cual y solo le suma el arte.
4. La píldora con los 6,5 s de D2 en las tres (o apagada en las tres), y decirlo.
5. La misma regla de pantallas bajas en las tres.
6. Una sola clave con {hours} en F1 y F2.

## Veredicto
F3 es la única que junta arte, sobres y cajitas y ataca la queja de E3. F1 es la que mejor cumple «ver todo», con margen. F2 queda por debajo: en Deudas es F3 sin arte y en Hoy pierde contra ambas. Mostrar F3 como rumbo y F1 como respaldo; si la banda falla en el iPhone, F1 con los sobres en Deudas.

## Cómo llegué aquí
Supuso que Chromium representa al iPhone (no comprobado); las alturas 375×548, 375×647 y 390×664 son supuestas; pesó más la queja de Wilmer y que la comparación sea justa que la estética; el contraste salió de píxeles de captura; sesgo: prefiere lo robusto y desconfía del JS de scroll.

*Nota del autor: los 6 puntos de «Qué unificar» y los arreglos de F3 se mandaron a aplicar el 6 oct (ver `F-comparacion.md`).*
