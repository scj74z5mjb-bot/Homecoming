# Bienvenida v2, décima pasada: notas (13 nov 2026)

## Décima pasada: sale el colchón (13 nov 2026)

Wil aprobó la primera pantalla (23:07:33Z): «Aprobado, solo ese icono tiene que irse, es muy feo». Se refería al colchón.

### Qué cambió
- **La línea lleva 34 íconos.** El colchón ya no está en el archivo: ni en la lista ni como imagen.
- **Las 34 WebP embebidas pesan 717 282 bytes.** `opciones.html` pesa 1,53 MB.
- **La `semilla=1` da el mismo orden de antes, sin el colchón:** sol, cuadro, llave, sombrilla, perrita, lámpara, mapa… La perrita pasa al puesto 5.
  - Cómo: el barajado deja un lugar vacío donde iba el colchón (`HUECO_BARAJADO`) y lo quita al final. Así cada semilla da su orden de antes.
  - Si al quitarlo el cuadro y la perrita quedan en el puesto 1 o en puestos seguidos, se vuelven a poner en sus lugares sorteados. Con 2000 semillas, ninguna rompe la regla.
- **La sombrilla queda en el puesto 4**, que es mediana. La captura de 440 la muestra cortada por el borde derecho, donde antes estaba el colchón.
- **La vuelta dura 227 s a 440×956**; antes duraba 233,5 s. Quedan 38 imágenes animadas: 34 más la cola.

### Pruebas
- **«Todos una vez»** cuenta 34.
- **Zigzag sin excepción.** La costura del bucle ya no tiene excepción: con 34 piezas, número par, el último puesto (33) queda abajo y el primero (0) arriba. Quité la excepción.
  - El barrido de una vuelta completa, que pasa por la costura, no encontró ninguna falla.

### Resultados (Chromium, Playwright)
- **`node medir.js`:** **780 de 780** (`tres` 130, `linea` 650).
- **Barrido:** `tres` 524 de 524; `linea` 1881 de 1881.
- **Salida:** `tres` 8 de 8; `linea` 16 de 16.
- **Sin cruces (`linea`):** 24 de 24.
- **Prioridad, no pegados y todos una vez:** 40 de 40 cada una.
- **Al azar:** bien.
- **Aparte, 320×487:** 72 de 72.
- **`FALLA=7`** (todas en la línea central): zigzag detectado en 3154 cuadros del barrido, sin la excepción.

### Capturas
Rehechas con `semilla=1`: `capturas/flotando-linea-{440,320}-{dia,noche}.png`. No grabé video.

### No comprobado
No comprobado en iPhone ni en Safari.

## Novena pasada: el cuadro y la perrita nunca seguidos, y la salida como dos cortinas (13 nov 2026)

Dos arreglos que halló la revisión independiente. Lo demás de la octava pasada queda igual: la línea, sus tamaños, la velocidad, `tres`, los textos y los botones.

### Qué cambió
- **El cuadro y la perrita nunca quedan en puestos seguidos.**
  - Cada uno sigue cayendo al azar entre los puestos 2 y 6, nunca en el 1.
  - Si el sorteo los deja juntos, se sortean otra vez sus dos puestos. El resto del orden no cambia.
  - La `semilla=1` da el mismo orden de antes (cuadro en el 2, perrita en el 6), así que las capturas no se rehicieron.
- **La salida se abre como dos cortinas.**
  - Las piezas con el centro a la izquierda del centro de la pantalla se corren todas hacia la izquierda; las otras, hacia la derecha.
  - Cada cortina recorre lo que hace falta para que su pieza más cercana al centro quede toda afuera.
  - Todas arrancan juntas, sin escalonado, con la misma curva y los mismos 520 ms de antes.
  - Siguen el giro de 12° hacia su lado y el límite vertical que evita el recorte.
- **Un ajuste a «la misma distancia».** El giro ensancha la caja de cada pieza unos px por lado. Si todas recorrieran exactamente lo mismo, dos vecinas se acercarían; calculado, hasta unos 20 px con el giro completo.
  - Por eso cada pieza recorre además lo que se ensanchan ella y las que tiene hacia el centro, más 1,5 px.
  - Son unos 15 a 25 px por pieza, sumados hacia afuera.
  - Una cortina se nota igual: las de afuera se abren un poquito más.

### Pruebas
- **«prioridad»** pasa a 40 semillas, con el chequeo nuevo **«no pegados»**: el cuadro y la perrita nunca en puestos seguidos.
- **`FALLA=12`** pone el orden de la octava pasada.
- **«salida sin cruces»** (nueva):
  - Corre en `linea` a 440×956 y 320×568, semillas 1 a 6, con el lienzo detenido a los 9 s y a los 24,4 s.
  - Se toca «Empezar», se detienen las transiciones y se recorren cada 16 ms, de 0 a 528 ms.
  - Entre dos vecinas que salen por el mismo lado, la separación entre cajas nunca baja más de 1 px de la que tenían antes del toque.
  - En `tres` corre como dato y no cuenta: la constelación tiene vecinas una encima de otra.
- **`FALLA=13`** pone la salida de la octava pasada.

### Resultados (Chromium, Playwright)
- **`node medir.js`:** **780 de 780** (`tres` 130, `linea` 650). Barrido: `tres` 524 de 524 y `linea` 1939 de 1939. Corrió completo una vez, al final.
- **Salida (abre, vuelve, segundo toque, sin recorte):** `tres` 8 de 8, `linea` 16 de 16.
- **Prioridad, no pegados y todos una vez:** 40 de 40 cada una.
- **Al azar:** bien.
- **Salida sin cruces, `linea`:** **24 de 24**. Lo más que bajó una separación fue 0,2 px.
- **En `tres` (dato):** 2 de 4 casos bajan más de 1 px. El peor, 112,7 px a 440×956, entre vecinas de distinta altura.
- **Los sabotajes:**
  - `FALLA=12`: «no pegados» falla en **14 de 40** semillas.
  - `FALLA=13`: «salida sin cruces» falla en **24 de 24** casos. Las vecinas se acercan desde los 48 a 64 ms, y en el peor caso se acercan 121,7 px: se cruzan.
- Aparte, 320×487: 72 de 72. El peor contraste es 4,57:1, igual que antes.
- Datos: `datos/medir.json`, `datos/medir-falla12.json` y `datos/medir-falla13.json`.

### Lo que miré
Miré cuadros de la salida a 440×956 de noche con `semilla=1`. El sol y el cuadro se van juntos a la izquierda, y la llave y el colchón juntos a la derecha. A los 700 ms el cielo está vacío, y vuelven igual.

### No repetí
- Los sabotajes de `FALLA` 1 a 11.
- Las capturas: el orden de la semilla 1 no cambió.

### No comprobado
- No comprobado en iPhone ni en Safari.
- No grabé video.

## Octava pasada: «Una sola línea» por defecto, con los 35 íconos al azar (13 nov 2026; sigue vigente salvo el orden del cuadro y la perrita y la salida)

Wil escogió «Una sola línea». Después pidió (21:18:15Z): «aleatorio, dándole prioridad nada más a… el cuadrito y la perrita… entre los primeros».

### Qué cambió
- **`forma=linea` es la forma por defecto.** `?forma=tres` sigue en el código, sin tocar, solo para comparar.
- **Las piezas.** La línea lleva los 35 íconos de `objetos-weave/juego-v8/`: todos los `.webp` menos `casita.webp`, porque la casita usa `casita-grande`. El chorreador es el que estaba en la carpeta después de las 21:22Z (archivo de las 21:19:25Z).
- **El orden.**
  - Sale al azar cada vez que se abre la pantalla.
  - `?semilla=N` lo deja fijo. Las capturas usan `semilla=1`.
  - El cuadro y la perrita caen cada uno al azar entre los puestos 2 y 6, nunca en el 1. Pueden quedar juntos o separados.
  - El resto va barajado.
- **Los tamaños van por puesto, no por pieza.**
  - El patrón se repite cada cinco puestos: grande, mediana, chica, mediana, chica. Los puestos alternan arriba y abajo de la línea central (42 % del cielo).
  - Cada puesto tiene un área (el lado del cuadrado de igual área), un tope de ancho y un tope de alto. A 440 px: grande 140/175/150, mediana 104/140/118, chica 74/115/90.
  - Además, ninguna pieza pasa de un tercio de su ancho natural. Así se ven nítidas en 3x.
  - La escala de la línea sale de los topes de cada puesto, no de las piezas. Una pieza alta, como la perrita (262×469), se achica sola por el tope de alto y no achica toda la línea.
- **Los huecos** salen de la caja real de cada pieza ya girada, más 18 px por cada px de escala (12 px como mínimo). Así valen para cualquier orden.
- **La velocidad es la misma que antes: 18,1 px/s a 440 px.**
  - La vuelta dura unos 234 s a 440×956 (233,5 s con `semilla=1`; 234,7 s con `semilla=2`).
  - Dura entre 240 y 245 s en las pantallas más chicas.
- **Las copias.** La pista tiene la línea una vez, más una cola con las primeras piezas, solo las que hacen falta para tapar la pantalla en la costura.
  - Quedan **39 imágenes animadas** (35 más 4) a 440, 390, 375 y 320 px. Antes eran tres copias.
- **Peso.** Los 35 WebP pesan **734 074 bytes** (717 KiB); en base64, unos 979 KB. `opciones.html` pasó a 1,55 MB.
- **Cielo bajo (menos de 150 px, p. ej. 320×568 y 320×487).** La misma línea de 35 en una sola fila, sin zigzag. La fila vieja de seis piezas queda solo para `tres`.
- **5a, segundo toque.** Mientras dura la salida o la vuelta (1750 ms), otro toque en «Empezar» no hace nada.
- **5b, salida sin recorte.**
  - Cada pieza sigue saliendo de lado, pero su movimiento vertical se limita para que, con el giro de la salida (12°) más el de su vaivén y su vaivén vertical, se quede dentro del cielo.
  - Así nada se corta con una línea recta contra el borde del cielo, y nada pasa por encima del texto, porque el cielo no deja salir nada.
  - No hice que las piezas pasaran por detrás del texto: el cielo recorta (`overflow:hidden`), y quitar ese recorte justo durante la salida era más arriesgado. Lo que se ve: las de arriba y las de abajo salen más planas que antes.
- **No se tocaron** los textos, los botones, el vaivén, la velocidad ni `tres`.

### Pruebas nuevas o cambiadas en `medir.js`
Los casos de `linea` corren con 5 semillas (1 a 5): 10 tamaños × día y noche × ES y EN × 3 momentos, más «reducir movimiento».

| Prueba | Qué revisa |
|---|---|
| «todos una vez» | Los 35 están en la línea, una vez cada uno. La cola no cuenta. |
| «nitidez 3x» (ahora regla en `linea`) | Ninguna pieza de la pista pasa de un tercio de su ancho natural, la puerta entreabierta también. En `tres` sigue como dato. |
| «arte contra arte» en `linea` | 10 px o más entre cajas giradas. En `tres` siguen siendo 8. |
| «zigzag» | La costura del bucle (último puesto → primero) queda fuera. Con 35 piezas, un número impar, ahí dos quedan del mismo lado. |
| «flotando» en `linea` | Un solo lienzo, que avanza a 18,1 px/s por cada px de escala. El recorrido se lee de los keyframes reales. También revisa que haya dos copias, la línea y su cola. |
| «tres a la vista» en `linea` | Rige también en una sola fila. |
| «prioridad» | Con 20 semillas, el cuadro y la perrita están en los puestos 2 a 6. El orden se lee de la pantalla. |
| «al azar» | 20 semillas dan 20 órdenes distintos, y dos cargas sin semilla dan órdenes distintos (con un reintento). |
| Barrido de `linea` | Semillas 1 y 2, cada 1 s, durante una vuelta completa, en los 4 tamaños de siempre. |
| «segundo toque» | Un toque a los 300 ms (salida) y otro a los 1400 ms (vuelta) no mueven ninguna pieza en ese mismo cuadro. |
| «salida sin recorte» | A los 150, 300 y 450 ms, ninguna pieza que se vea se sale del cielo por arriba o por abajo, ni toca un texto o un botón. |

La salida se prueba con 4 tamaños × día y noche, en `tres`, y en `linea` con las semillas 1 y 2.

Los sabotajes nuevos y cambiados:
- `FALLA=8` ahora usa los puestos 2 y 3 de la línea, sea cual sea el orden.
- `FALLA=10` (nuevo): la línea sin prioridad, todas las piezas barajadas.
- `FALLA=11` (nuevo): el segundo toque vuelve a lanzar la salida, como en la séptima pasada.

### Resultados (Chromium, Playwright)
| Prueba | `tres` | `linea` |
|---|---|---|
| `node medir.js` | **130 de 130** | **650 de 650** (5 semillas) |
| Barrido de una vuelta | **524 de 524** (cada 0,5 s) | **1939 de 1939** (semillas 1 y 2, cada 1 s) |
| Salida (abre, vuelve, segundo toque, sin recorte) | **8 de 8** | **16 de 16** |
| Prioridad, 20 semillas | — | **20 de 20** |
| Todos una vez, 20 semillas | — | **20 de 20** |
| Al azar | — | **bien**, sin reintento |

- Aparte, 320×487: 72 de 72.
- El peor contraste es 4,57:1, el mismo de antes.
- **Las pruebas sí pueden fallar:**
  - `FALLA=10` hace fallar «prioridad» en **20 de 20** semillas, aunque en algunas una de las dos piezas cae entre el 2 y el 6 por azar.
  - `FALLA=11` hace fallar «segundo toque» en **24 de 24** casos de salida.
  - La maqueta de la séptima pasada (`HTML=…`, forma `tres`) falla «segundo toque» en 8 de 8 casos, y «salida sin recorte» en 6 de 8: la moneda sale de 1 a 8 px fuera del cielo entre los 200 y los 250 ms, y el sol 3 o 4 px a los 300 ms. Con 150, 300 y 450 ms no lo veía, porque el segundo toque de la séptima pasada devolvía las piezas; por eso ahora mira cada 50 a 100 ms.
  - `FALLA=4`: `linea` falla en los 650 casos y en los 1939 cuadros del barrido (nitidez 3x, arte contra arte y tamaño natural).
  - `FALLA=7`: zigzag detectado (3154 cuadros del barrido).
  - `FALLA=8` (puestos 2 y 3 a 5 px): `linea` falla en 250 de 650 casos.
  - `FALLA=5`: en `linea` solo lo agarra el barrido (212 cuadros con menos de tres a la vista); en los tres momentos de los casos no se nota.
  - `FALLA=1`, `2`, `6` y `9`: detectadas, como antes.

Los datos están en `datos/medir.json`, `datos/medir-otro.json` (la séptima pasada), `datos/medir-falla.json` (FALLA=1) y `datos/medir-falla{2,4,5,6,7,8,9,10,11}.json`.

### Lo que miré
Miré las capturas de `semilla=1` y `semilla=7` a 440 y 320, de día y de noche. También miré la línea entera a 440×956, cada 22 s durante una vuelta, de día con las dos semillas y de noche con la 7.

- **Se pierden sobre el índigo de día.**
  - La balanza: el poste y la barra son índigo oscuro y se ven solo los platos. De noche se ve entera.
  - Las tarjetas: la de atrás es índigo traslúcido y casi no se ve de día.
  - La perrita (café) sí se lee sobre el índigo, de día y de noche.
- **Tamaños raros.**
  - El tope de un tercio del ancho natural aplana la jerarquía. A 440, las grandes quedan entre 84 y 131 px de ancho (la perrita 84×150, por el tope de alto; la puerta entreabierta 118, su tope de nitidez). Las medianas van de 94 a 140, y las chicas de 63 a 96.
  - Por eso hay medianas más anchas que las grandes vecinas: el eslabón (140) o el dominó (134) contra la calculadora (106).
  - Como el tamaño va por puesto y el orden es al azar, la casita, la mano o la puerta pueden tocar de chicas (unos 70 px) y se ven poca cosa al lado de una grande. El tendedero de chico es una rayita (96×57).
- **Huecos.** No vi huecos grandes; el barrido no encontró ningún cuadro con menos de tres a la vista ni sin grande o mediana. Pero quedan dos huecos de antes:
  - el aire de arriba y abajo de la línea a 440×956 (la línea va al 42 % del cielo, con un zigzag de ±30 px);
  - en algunos tramos hay solo tres piezas a la vista, con una chica.
- **La costura del zigzag.** En la costura del bucle, el último puesto (34) y el primero (0) quedan los dos arriba de la línea, porque 35 es impar. Se ve como dos piezas seguidas arriba una vez por vuelta (cada unos 234 s). La prueba de zigzag no mira esa costura.
- **Con «reducir movimiento» y en la captura**, la primera pieza puede quedar rozando el borde izquierdo por el giro (el recibo con la semilla 7).
- **Cielo bajo (320×568 y 320×487).** La línea queda en una fila de piezas de 40 a 60 px. Se lee, pero chiquita.
- **5b, en la práctica.** Las piezas de arriba y de abajo salen casi horizontales, porque el tope vertical les quita el abanico. Falta que Wil diga si así se siente como «se abre».

### No comprobado
- No comprobado en el iPhone ni en Safari, en especial `var()` dentro de `transform` con transición, y 39 imágenes con vaivén en un teléfono viejo.
- No grabé video.
- No pasó por `revisor-entrega` (lo hace el hilo de diseño).

## Séptima pasada: salida al tocar «Empezar» (sigue vigente salvo el segundo toque y el recorte)

Wil pidió (13 nov, 20:36:55Z): «los iconitos todos, puff, se brincan hacia los lados, como que se abre… más inmersivo».

### Qué cambió
Solo cambió `salir()` en `opciones.html`, en las dos formas. Lo demás de la sexta pasada sigue igual: arte, formas, tamaños, capturas.

- **La capa ya no sube.** Quité la regla `.op-flotando.sale .capa{transform:translateY(-120cqh)}` y su `transition`.
- **Cada pieza sale hacia su lado.**
  - En el momento del toque, cada `.f-obj` (las tres copias de la pista) se mide con `getBoundingClientRect()`.
  - La pieza que tiene el centro a la izquierda del centro de la pantalla sale por la izquierda; las demás, por la derecha.
  - Recorre lo necesario para quedar toda afuera: su borde más un margen de un cuarto de su tamaño más 40 px. El margen cubre el giro, el vaivén y lo que el lienzo avanza mientras tanto.
  - **Vertical:** hacia arriba si está arriba del centro del cielo y hacia abajo si está abajo. Va del 25 al 50 % del horizontal, más cuanto más lejos del centro está.
  - **Giro extra:** 12° hacia el lado al que sale.
- **Ritmo.**
  - Arrancan las del centro y después las de afuera, con un escalonado de 0 a 50 ms en total.
  - Cada pieza tarda 520 ms, con `cubic-bezier(.55,0,1,.45)`: arranca suave y acelera.
  - Sin rebote ni brillo.
- **La vuelta.**
  - A los 1200 ms del toque vuelven a su lugar en 500 ms, frenando (`cubic-bezier(0,0,.2,1)`).
  - A los 1750 ms se limpia la transición.
  - El desplazamiento del lienzo y el vaivén nunca se detienen.
- **«Reducir movimiento»:** no hay salida, como antes.
- Los textos y los botones no se mueven.

### Pruebas nuevas en `medir.js`
Se corren con 4 tamaños (440×956, 390×844, 375×667, 320×568) × día y noche × las dos formas = 16 casos, sin pausa.
- **«salida abre»:** a los 700 ms del toque, ninguna pieza que estaba a la vista toca la caja visible del cielo. Las que tenían el centro a la izquierda quedaron a la izquierda de la pantalla, y las otras a la derecha.
- **«salida vuelve»:** a los 2000 ms ninguna `.f-obj` tiene `transform`, y pasan las reglas de flotando de siempre: arte contra arte, tamaño natural, dentro del cielo, cinco o tres a la vista, zigzag o sin filas, aire.
- **`FALLA=9`:** a los 20 ms del toque, las piezas pasan a moverse solo 40 px.

### Resultados (Chromium, Playwright)

| Prueba | `tres` | `linea` |
|---|---|---|
| `node medir.js` | **130 de 130** | **130 de 130** |
| Barrido de una vuelta | **524 de 524** | **524 de 524** |
| Salida | **8 de 8** | **8 de 8** |

- Aparte, 320×487: 24 de 24.
- El peor contraste es 4,57:1, el mismo de antes.
- **`FALLA=9`:** «salida abre» detectada en **16 de 16** casos de salida (84 fallas en total). Los casos normales y el barrido siguen sin fallas.
- Nada de lo anterior dejó de pasar.

### Lo que miré
Miré cuadros a 440×956 de noche, a 0, 120, 250, 400, 700, 1350, 1500 y 2000 ms del toque, en las dos formas.
- Se abren desde el medio hacia los lados.
- A los 700 ms el cielo queda vacío.
- Entre 1350 y 2000 ms vuelven.

### Defectos que veo
- **Recortadas arriba y abajo.** Las piezas de arriba y de abajo del cielo, como el sol o la moneda en `tres`, se recortan contra el borde del cielo al salir, porque el cielo tiene `overflow:hidden`. Se ven cortadas arriba o abajo un instante mientras se van de lado. No llegan a tapar el título ni la frase.
- **Piezas vecinas.** Las piezas que salen por el mismo lado pueden acercarse entre sí durante la salida, y en esos 0,5 s no se mide la separación.
- **Toque repetido.** Si se toca «Empezar» otra vez durante la salida, la salida empieza de nuevo desde donde estén las piezas. No lo revisé a fondo.

### No comprobado
- No comprobado en el iPhone ni en Safari, en especial `var()` dentro de `transform` con transición en Safari.
- No grabé video: lo graba el hilo de diseño.
- Las capturas son las de la sexta pasada, con pausa, y no cambian.
- No pasó por el agente `revisor-entrega`.

---

## Sexta pasada (sigue vigente salvo la salida)

A Wil le gustó la animación de la quinta pasada. Ahora pidió dos cosas:
- ver una segunda disposición: «una arribita, otro abajo… en una sola línea… como se veía en Cushion»;
- cambiar el arte por el juego de la v8: «lo usamos en todas las hojas».

Solo cambió `o=flotando`. Las otras tres opciones quedaron como estaban.

### Arte
Las piezas salen del juego de la v8 (`objetos-weave/juego-v8/`). Se agregan con `armar.py` a `WEBP.v8`.

| Pieza | De dónde sale |
|---|---|
| llave, reloj, calendario, mapa, chanchito, tarrito | juego de la v8 |
| casita | `casita-grande` (673 px) |
| sol, moneda, puerta-entreabierta | no cambiaron |

- La puerta entreabierta sigue con su arte de 353 px. Es la única grande que queda blanda en 3x: ver «nitidez 3x» abajo.
- Las piezas nuevas tienen otras proporciones. La llave es más ancha y más baja (354 × 386). Las separaciones se volvieron a medir (abajo).
- No se dibujó ni se retocó nada.

### Dos formas: `forma=tres|linea`

### `tres` (la que se ve si no pedís otra)
- Es la quinta pasada tal cual, con el arte nuevo: una constelación en un lienzo de 800 × 504 a 440 px de ancho.
- Las grandes van cerca del centro del alto; las chicas arriba y abajo, alternadas.
- Una vuelta dura 65 s.

### `linea` (nueva)
- **Una línea** de las diez piezas que pasa de derecha a izquierda.
- Es el mismo lienzo que se desplaza junto, con la misma vuelta de 65 s y el mismo vaivén de cada pieza.
- **Zigzag:** una pieza arriba de la línea central y la siguiente abajo. A 440×956 quedan a 26–34 px de la línea.
- **Altura:** la línea va al 42 % del alto del cielo. Abajo queda aire, como en la referencia.
- **Tamaños:** van alternados grande, mediana, chica.
  - El orden es: puerta (grande, 150 px) · reloj (mediana, 104) · moneda (chica, 66) · chanchito (mediana, 118) · sol (chica, 80) · casita (grande, 150) · llave (mediana, 92) · calendario (chica, 70) · mapa (mediana, 104) · tarrito (chica, 62).
  - Las dos grandes quedan a media vuelta una de otra.
- **Separación:** 18 px entre ranuras en reposo.
  - A 440 se ven de 3 a 5 piezas con la mitad o más adentro. El encargo decía 3 o 4: a veces son 5.
- **Pantallas bajas:** se achica parejo. Con menos de 150 px de cielo (320×568) queda la fila sin zigzag de siempre.

### En las dos formas
- **«Reducir movimiento»:** la página busca el primer corrimiento del lienzo en que ninguna grande sale partida por el borde, hay una entera y se ven suficientes piezas (`componer()`). Ahí se queda quieta.
- **Capturas:** usan ese mismo instante (`window.__tComposicion`), igual de día y de noche.
- **Tamaño:** el tope sigue siendo la mitad del ancho natural. Eso alcanza para 2x, no para 3x.
- **Al achicar:** las piezas se achican un poco más que el lienzo, hasta que haya 10 px o más entre dos, contando el vaivén.
- Corregí el comentario del código («14 en reposo y 8 con vaivén»). Ahora dice lo medido:
  - `tres`: 19 px o más en reposo y 11 o más con vaivén a 440, y nunca menos de 10 al achicar;
  - `linea`: 18 px entre ranuras.
- En `medir.js`, «÷ 2 (nítida en 3x)» ahora dice «nítida en 2x».

### Resultados (Chromium, Playwright)

| Prueba | `tres` | `linea` |
|---|---|---|
| `node medir.js`: 10 tamaños × día y noche × ES y EN × 3 momentos, más 10 con «reducir movimiento» | **130 de 130** | **130 de 130** |
| Barrido: cada 0,5 s durante una vuelta de 65 s, a 440×956, 390×844, 375×667 y 320×568 | **524 de 524** | **524 de 524** |

- Separación mínima medida cada 0,25 s durante una vuelta:

  | Forma | 440×956 | 390×844 | 375×667 | 360×780 | 320×568 |
  |---|---|---|---|---|---|
  | `tres` | 11,5 px | 10,2 | 10,2 | 10,1 | 12,0 |
  | `linea` | 10,6 px | 11,6 | 11,6 | 10,7 | 12,0 |

- Piezas a la vista con la mitad o más adentro:
  - `tres`: 5–6 a 440 y 10–11 a 375×667;
  - `linea`: 3–5 en todos los tamaños con zigzag.
- El peor contraste es 4,57:1, en «Ver con datos de ejemplo» de día. No cambió.
- Aparte, 320×487: 24 de 24.

### Sabotajes: todos se vieron fallar

| `FALLA` | Qué hace | Resultado |
|---|---|---|
| 4 | una pieza corrida 80 px y la llave a 190 px | «arte contra arte» y «tamaño natural» detectadas; 0 de 260 |
| 5 | 700 px vacíos por vuelta | «cinco o tres a la vista» detectada |
| 6 | dos filas | «sin filas» detectada en `tres`; también falla «zigzag» en `linea` |
| 7 | todo centrado en la línea | «zigzag» detectada (941 cuadros del barrido) |
| 8 | sabotaje justo: dos piezas vecinas a 5 px en reposo (`tres`: reloj y casita; `linea`: puerta y reloj) | «arte contra arte» detectada en 192 casos y 676 cuadros del barrido |
| 1 y 2 | las de siempre | detectadas |

Pruebas nuevas en esta pasada:
- **«zigzag»**: a 440×956 y 390×844, en el orden de la línea, cada pieza al lado contrario de la línea central que la anterior, con 16 px o más entre centros vecinos;
- **«tres a la vista y una grande o mediana»**;
- **«grande cortada»**: con «reducir movimiento», ninguna grande partida por el borde.

### Nitidez 3x (dato, no regla)
Piezas pintadas a más de un tercio de su ancho natural:
- solo la puerta entreabierta (tope de 118 px);
- en `linea`, desde 360×780 (120 px) hasta 440×956 (150 px);
- en `tres`, desde 393×852 (118 px) hasta 440×956 (167 px).

Ninguna otra pieza pasa del tercio, tampoco la casita grande.

### Defectos que veo
- **Puerta blanda en 3x.** Ya se pidió aparte.
- **Una pieza de más en `linea`.** A veces se ven 5 piezas, y el encargo dice 3 o 4. Con más hueco entre piezas se verían 3 o menos en algunos momentos.
- **Aire en `linea`.** Queda mucho aire abajo, a propósito, como en la referencia.
- **La puerta en `tres`.** En el cuadro compuesto, la puerta queda fuera de la pantalla: se ve la casita entera. Con la regla de «ninguna grande partida», el primer corrimiento válido no muestra la puerta.
- **Pantallas bajas.** A 320×568 las dos formas se ven iguales: la fila sin zigzag.
- **`tres` a 375×667.** Todo queda chico: la casita mide 68 px.

### No comprobado
- No comprobado en el iPhone ni en Safari:
  - `ResizeObserver`;
  - las variables de CSS en `@keyframes`;
  - la nitidez real en 3x;
  - las cajas giradas de `getBoundingClientRect()`.
- La salida al tocar «Empezar» no se mide.
- No grabé video: lo graba el hilo de diseño. Con `VIDEO=1 node cap.js` sale el de `tres`.
- No pasó por el agente `revisor-entrega`.

### Archivos
- `opciones.html` (`?o=flotando&forma=tres|linea`), `medir.js` y `cap.js`.
- Capturas a 2x:
  - `capturas/flotando-tres-{440,320}-{dia,noche}.png`;
  - `capturas/flotando-linea-{440,320}-{dia,noche}.png`;
  - las de la quinta pasada (`flotando-440-…`) quedan sin tocar.
- `datos/medir.json` y `medir-falla{,2,4,5,6,7,8}.json`.
- `datos/medir-carriles.txt` es de la quinta pasada.

### Skills
Ninguno aplicaba: la pasada siguió las correcciones del hilo de diseño.

## Revisión independiente de la quinta pasada (13 nov 2026, 19:55Z), sin arreglar en la maqueta

- **Nitidez en 3x.** La regla «ancho natural ÷ 2» sirve para 2x. En un teléfono 3x (el de Wil), las grandes a 167 px piden unos 500 px reales y su arte mide 353 y 367 px: se agrandan 1,42 veces. Falta arte más grande de Weave para la puerta entreabierta y la casita.
- **«Sin filas» es floja:** el diseño va en tres bandas y la regla pide «3 alturas o más»; no puede fallar con este diseño.
- **Separación mínima medida por la revisión** (cada 0,1 s, 65 s): 10,2 px a 360×780; 10,3 a 390×844 y 375×667; 10,7 a 430×932; 11 o más a 440×956.
- **Tamaños:** la grande mide 116 px a 390×844 y 68 px a 375×667 (no «unos 75»).
- **«Reducir movimiento»** deja la puerta cortada por el borde izquierdo (cuadro de 4 s). A 48 s se ve entera.
- **Cambios frente a lo que Wil votó:** una sola capa en vez de dos velocidades; puerta entreabierta en vez de la puerta.
- El comentario del código dice «14 px en reposo y 8 px con vaivén»; lo medido es 19,5 y 11,6.
- Página para Wil: `pagina-pulida/` (el video lleva un aro que marca el toque; el aro solo existe en el video).


## Revisión independiente de la sexta y la séptima pasada (13 nov 2026, 20:38Z a 20:55Z), sin arreglar en la maqueta

- **Segundo toque a media salida:** `salir()` pone `transition:none` y `transform:""` antes de volver a empezar; las piezas vuelven de golpe y salen otra vez. En la app real «Empezar» cambia de pantalla; al construir, ignorar toques mientras dura la salida.
- **Recorte en la salida:** el cielo recorta lo que se sale; las piezas de más arriba y de más abajo se cortan con una línea recta (a 320×568, el sol y el reloj; a 440×956, la moneda de abajo). Al construir, que el recorte no aplique durante la salida.
- **«Una sola línea» a 440:** en el 25 % de la vuelta no hay ninguna pieza grande con la mitad o más a la vista.
- **Aire bajo la línea a 440×956:** de 179 a 234 px entre la pieza más baja y la frase.
- **Separación mínima medida por la revisión** (cada 0,2 s, 6 tamaños): `tres` 10,1 a 12,0 px; `linea` 10,3 a 12,0 px.
- **Nitidez 3x:** solo la puerta entreabierta pasa (167 y 150 px contra 118). La casita grande ya no.
- La salida acelera hacia afuera; no da un brinco con rebote. Falta que Wil diga si es lo que imaginaba.
- Página para Wil: `pagina-formas/` (video con las dos formas lado a lado y foto de tres momentos de la salida; la foto «Saliendo» se toma a los 333 ms con las animaciones detenidas).
