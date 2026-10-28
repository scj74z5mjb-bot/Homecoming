# v7701 · prueba independiente del atajo de «Ya pagué» (spec 6s, v7.70.1)

Escrita desde el texto de 6s por alguien que no construye (regla 12, 6s.7), sin ver el prototipo ni la prueba de quien construye.
Corre con `python v7701test.py` desde `pruebas/` (o un caso: `SOLO=y03-demo`, o `python v7701/y03-demo.py`).
Reloj fijo: 2 de octubre de 2026, 10:00 (Costa Rica). Datos: tres deudas; Tarjeta BAC pagada este mes, Préstamo a medias, Visa sin pagar.
La primera fila de la lista está pagada, así que la demo tiene que ir en la segunda («Préstamo»), la primera con pago pendiente.

## Qué mide cada caso

| Caso | Spec | Qué mide | Con la v7.70 |
|---|---|---|---|
| y01-lugar | 6s.1, 6s.3 | «3 de 3» al final de Deudas por los tres caminos (primera vez, «¿Cómo funciona esta pantalla?», «Ver el recorrido otra vez»); Hoy sigue igual; «2 de 2» con ₡0 de más; «3 de 3» después de «Probá sin miedo»; título, texto y «Listo» | falla |
| y02-ingles | 6s.3 | lo mismo en inglés, con “ ” | falla |
| y03-demo | 6s.2, 6s.4–6s.6 | la demo cuadro por cuadro (requestAnimationFrame dentro de la página): lista; quieta mientras aparece la tarjeta; ≥ 100 px con «Ya pagué» a la vista y en albaricoque; el círculo (el mismo de Hoy) sale sobre la fila, pasa sobre «Ya pagué» y se achica; el botón se oscurece; vuelve deslizándose; tiempos con holgura; ninguna hoja; una sola vez; aria-hidden; sin la pista vieja; la tarjeta no tapa la fila; el marco contiene la fila. «Listo»: vuelve el carrusel y la fila queda como estaba. Los datos, iguales | falla |
| y04-anchos | 6s.7 | 320 × 568 en inglés y 440 × 956: la tarjeta no tapa la fila ni «Ya pagué»; la fila en pantalla y dentro del marco | falla |
| y05-final | 6s.2, 6s.4 | «Saltar» a media demo y «Listo» al final, desde el carrusel y desde la lista: vuelve el carrusel (o se queda la lista); la fila cerrada, sin círculo, sin la clase de la demo y sin aria-hidden; los datos, iguales | falla |
| y06-no-sale | 6s.1, 6s.7 | no sale con todo pagado, con una deuda ni con solo cuotas agrupadas (y no hay «Ya pagué» ni círculo inventados); una compra a cuotas sola; después de un mes sin pendientes, sale con «¿Cómo funciona…?» | a–d pasan, e falla |
| y07-reducir | 6s.5 | «reducir movimiento»: abierta y quieta, con «Ya pagué» y el círculo quieto encima; cerrada al terminar («Listo» y «Saltar»); aria-hidden | falla |
| y08-noche | 6s.7 | de noche, «Ya pagué» con contraste ≥ 4,5:1, con y sin movimiento | falla |
| y09-dedo | 6s.2, 6s.4 | un dedo de verdad (eventos táctiles por CDP) corta la demo y el deslizar funciona; el «Ya pagué» de verdad abre su hoja y sin guardar no anota nada; control: el dedo de la prueba abre una fila fuera del recorrido | a y c fallan, el control pasa |
| y10-pista-vieja | 6s.6 | ni la tarjeta, ni el texto, ni el meneo de la pista P2, en español e inglés, y tampoco al día siguiente de «Ver el recorrido otra vez» | falla |

Claves: `ok_*` deben ser verdaderas; `ok_control_*` muestran que el caso llega a donde mide (pasan también con la v7.70); `info_*` solo se leen; `errores*` vacíos.
Si el atajo no sale, las claves que dependen de él quedan en `false` (no faltan), para que la lista de lo que falla esté entera.

## Cómo encuentra las cosas (sin clases ni ids nuevos)

- **La fila de la demo:** el nombre de la deuda que se ve en la lista, y su fila es el antepasado más cercano que tiene un botón «Ya pagué».
  Cuánto se corrió: el borde izquierdo del nombre comparado con el de una fila que no se mueve (Tarjeta BAC), medido antes en reposo.
- **«Ya pagué» a la vista:** visible y con opacidad, y la prueba de toque (`elementFromPoint`) en 5 puntos de su línea del medio da el botón en
  al menos 1 y el botón o el círculo en al menos 3 (el círculo tapa parte de «pagué», 6s.2).
- **El círculo:** un elemento redondo (radio ≥ 45 %), gris (los tres canales a 34 o menos uno de otro), de 20 a 90 px, a 30 px o menos de la
  fila; también un `::before`/`::after` dentro de la fila. «El mismo del paso 2 de Hoy»: mismo ancho (±2 px) y mismo color (±3), medido en Hoy.
- **El marco:** `#tourHole` (ya existía). **La tarjeta:** `#tour`. **Lista o carrusel:** `#dList` o `#dcar` (desde la v7.64).

## Lecturas donde 6s deja lugar a dudas

1. **«Dos deudas o más»** cuenta las deudas de la lista, también una que ya está en ₡0. Si contara solo las que tienen saldo, el «(o «Probá sin
   miedo»)» de 6s.1 no podría pasar nunca: «Probá sin miedo» sale solo con una deuda con saldo o menos. (y01 e)
2. **Una compra a cuotas sola como único pendiente.** 6s.1 excluye solo las cuotas agrupadas en «Tus cuotas ›»; una compra sola no va agrupada
   y su fila en la lista lleva «Ya pagué». 6s.7 dice «no sale… incluido el caso de una compra a cuotas sola…: el marco y la fila de la demo tienen
   que coincidir o el paso no sale». Se acepta cualquiera de las dos: no sale, o sale con la demo en esa fila («Lentes»), dentro del marco en
   cada cuadro, corrida ≥ 100 px y con «Ya pagué» a la vista. (y06 d)
3. **El «0» de la tabla de 6s.2** es cuando la tarjeta del atajo terminó de aparecer (primer cuadro con opacidad ≥ 0,99), como lo aclara
   582f436; antes contaba desde el cambio de título y medía también el viaje de la tarjeta (~0,75–0,95 s). Desde ese 0: empieza a correrse
   entre 0,5 y 1,2 s (tabla: 0,8); abierta (≥ 100 px) antes de 2,0 s (tabla: 1,7); el círculo sale entre 0,3 y 1,0 s (tabla: 0,5–0,8); todo
   como estaba antes de 4,2 s (tabla: 3,7; 0,5 s de holgura por temporizadores atrasados con la máquina cargada). Los tiempos medidos salen en
   `info_tiempos_desde_tarjeta_entera`.
4. **«La fila quieta, mientras aparece la tarjeta»:** ningún cuadro con la fila corrida más de 3 px mientras la tarjeta del atajo no está entera
   (opacidad < 0,99) ni en los primeros 300 ms. Una demo que arranca contando desde el toque de «Siguiente» puede correr la fila con la tarjeta
   todavía apareciendo, y esto la hace fallar.
5. **«Lo que mide «Ya pagué» (112 px)»:** ≥ 100 px, como dice 6s.7.
6. **«Se achica»:** el ancho del círculo baja a menos del 95 % de su máximo mientras está sobre «Ya pagué». **«El botón se oscurece»:** en algún
   cuadro, la luminancia del fondo (por `brightness()` si hay `filter`) baja a menos del 93 % de la de los otros cuadros, o aparece un
   `::before`/`::after` con fondo, o una sombra `inset`. Otra forma de oscurecer no la ve esta prueba.
7. **«Vuelve deslizándose (no de golpe)»:** entre el 95 % y el 5 % de lo que se corrió hay 3 cuadros o más, dura 300 ms o más y ningún cuadro
   salta más del 60 % del recorrido.
8. **«Una vez; no se repite sola»:** desde que la fila está cerrada y sin círculo, 3 s o más sin moverse ni círculo.
9. **«La fila y el círculo de la demo van con aria-hidden»:** mientras la fila está corrida más de 50 px, el nombre está dentro de algo con
   `aria-hidden="true"` (la fila o su envoltura), y el círculo también. Al terminar, la fila ya no está escondida para el lector («queda como estaba»).
10. **«Sin la clase de la demo»:** sin saber su nombre, la fila de la demo tiene, al terminar, las mismas clases que otra fila con pago
    pendiente (Visa).
11. **«Vuelve el carrusel si el recorrido lo cambió»:** si ya estaba en lista antes de abrir los consejos, se queda en lista.
12. **«Sin que la tarjeta tape la fila»:** intersección 0 px² con la fila y con «Ya pagué» en cada cuadro; y la fila entera dentro de la
    pantalla (una fila fuera de la pantalla tampoco se ve). **«El marco ilumina la lista»:** `#tourHole` contiene la fila de la demo en cada
    cuadro con la tarjeta entera.
13. **«Un dedo de verdad corta la demo y el deslizar funciona»:** desde 300 ms después de soltar, ya no hay círculo, y la fila se queda donde
    la dejó el dedo (abierta ≥ 100 px, con «Ya pagué» a la vista) por 3,5 s, cuando la demo ya habría vuelto sola.
14. **«Reducir movimiento: la fila sale abierta y quieta»:** abierta desde que la tarjeta está entera (+100 ms) y por 2,5 s o más, sin variar
    más de 1 px; el círculo en todos esos cuadros, quieto (±1 px) y encima de la fila (si está sobre «Ya pagué» se informa, no se exige).
15. **La pista vieja (6s.6)** incluye el meneo de 44 px de la primera fila pendiente: era parte de P2 y se prendía con `swHintDue`.
16. **Los datos iguales:** deudas, pagos, ahorro (`fund`), pago al mes (`budget`), camino (`method`), salario, lo básico, gastos del año y día
    de pago. Otras claves que cambien se informan sin fallar (la v7.70 guarda `swDay` al terminar los consejos de Deudas).
17. **Contraste de noche:** la letra contra el fondo del botón (colores calculados, fondo opaco), en el cuadro de más apertura antes del toque
    de mentira, y con «reducir movimiento» con la fila quieta.
18. **Herramienta, no app:** en Chromium, un toque pegado al final de un deslizamiento solo frena el gesto y no da «click»; y09 c espera 600 ms
    (una pausa de persona) entre deslizar y tocar «Ya pagué».

## Cómo se probó la prueba

- Con la v7.70 (0f8005f) fallan los 10 casos; ningún `ok_control_*` falla y no hay errores de consola. Lo único que pasa con la v7.70 es lo que
  6s pide que NO cambie: Hoy igual, los datos iguales y los «no sale» de y06 a–d.
- Con una maqueta de 6s hecha por quien escribió la prueba (un guion puesto con `V7701_INIT=archivo.js`, fuera del repo; no es la construcción)
  pasan los 10. Y cada mutante de la maqueta tumba justo lo suyo: la vuelta de golpe (`ok_vuelve_deslizandose`), la demo que se repite
  (`ok_una_sola_vez`), dejar la lista al terminar (`ok_*_vuelve_carrusel`), arrancar con la tarjeta todavía apareciendo
  (`ok_quieta_mientras_aparece_la_tarjeta`), terminar sin limpiar la fila (y05 c), atajo con cuotas agrupadas (y06 c), marco que no contiene la
  compra a cuotas sola (y06 d), una demo que no hace caso al dedo (y09 a) y «Ya pagué» de letra blanca de noche (y08).

## Lo que esta prueba no ve

iPhone y Safari (Web Animations con `fill`), VoiceOver y el contraste del círculo de noche (6s, «No comprobado»). Los cambios de tourtest y de
v760b d1-06 que pide 6s.7 son de quien construye; esta prueba no los toca.
