# tuplata.cjs · spec 6v8.1 fila 35, Tu plata «Barritas con porcentaje» (prueba independiente)

La escribí desde la fila 35 de la spec y desde la prueba de la maqueta (`diseno/v8-piloto/tanda5/pagina-tu-plata/probar-barritas.js`, `NOTAS-barritas.md`, `../reacomodo-tu-plata/h.js` y `MEDIDAS-…`). No abrí `v8/js/52-tu-plata.js` ni `v8/css/52-tu-plata.css` hasta tener la prueba escrita y corrida. Después los leí, solo para armar los sabotajes.

Hay dos excepciones:
- Para ubicar las cosas miré el DOM que pinta la app (`.tp-q`, `.tp-q-r`, `.tp-pct`). La prueba no usa esos nombres: busca el riel por su forma (6 px de alto, sin texto) y el porcentaje por su texto.
- Un `grep` sobre `app/index.html` me mostró dos líneas de la capa (el selector que intercepta los toques). No las usé.

## Uso

Desde `pruebas/`:

`NODE_PATH=$(npm root -g) CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome node v8/tuplata.cjs`

- `APP=carpeta`, o su `index.html`, prueba otra app.
- `ANCHOS=440,320`, `TEMAS=light` y `ESTADOS=base,ui-pago` hacen una corrida corta.
- `DETALLES=20` muestra más fallas por regla.

La prueba levanta su propio `python3 -m http.server` en un puerto libre (nunca 8765, 8791 ni 8792) y lo mata por su PID. Usa reloj fijo (11 nov 2026, 10:00, Costa Rica). Sale con 1 si algo falla e imprime «X de Y». La corrida entera tarda unos 13 minutos.

## De dónde sale cada número

- **El porcentaje:** la prueba lo calcula con otra cuenta, en BigInt (cociente y resto; la mitad sube). No usa `TP_PCT` ni `data-m`. Los controles de la cuenta van al principio del archivo: 145 000 de 1 000 000 da «15 %» y 800 000 de 80 000 da «1000 %».
- **El monto de cada fila:** sale de los datos, no del texto pintado:
  - `S.salary`;
  - `monthParts()`: `.ess`, `.debt`, `.fund` y `.yr`;
  - `bgState().G`;
  - «Pagado ✓»: `mpSplit(monthPayments()).paid`, y «Por pagar» es el resto;
  - «Apartado ✓»: la prueba suma `S.fund.log` (los positivos desde `paydays().last`) y redondea `mín(a, ahorro al mes)`. «Por apartar» es el resto.

  Aparte, se exige que el monto pintado sea ese mismo.
- **La cuenta:** lo que te llega menos las filas tiene que dar `leftNow()` y también el número pintado en la franja.

## Estados

Son 32, cada uno a 440, 390 y 320, de día y de noche:
- Los de la maqueta: base, gastos, pro, pro-gastos, sin-anual, cero, negativo, sin-ahorro, sin-deudas (con «Quitar»), largo, pro-largo, pasado, ingreso-bajo, ingreso-alto, mil-por-ciento, mitad-14-5, mitad-57-5 y ahorro-chico.
- Otros que agregué: pro-pasado, bg-pasado (lo básico pasado sin PRO), otros-sin-pro, anual-pagado (a toques), dos-millones (2 000 000 con 1 035 000 y 155 000) y sin-basico.
- Seis con el camino real, a toques:
  - «Tus deudas» › «Ya pagué» › «Anotar el pago», con el pago entero, a medias (₡100 000 y «No») o todas («Sí, era todo»);
  - Progreso › «Agregué», con ₡25 000, con ₡12 345,6 y con ₡4 999,5 de ₡1 000 000 (borde: tiene que decir «1 %», no «<1 %»);
  - y mezclas con el PRO y con un gasto anotado.

Aparte de esos estados, la prueba corre:
- ingreso 0;
- la guarda, sumándole 7 a `leftNow()` en la página;
- inglés (4 estados);
- los toques;
- el movimiento, y «Reducir movimiento» a 440.

## Reglas de la revisión (spec, fila 35: «Decidido en la rama (14 nov), sin voto, por la revisión independiente»)

Las agregué desde el texto de la spec, sin leer el diff de `v8/js/52-tu-plata.js`:
- **(a)** `#yearlyCard` se esconde solo si «Tu mes» trae la fila «Gastos del año». Para el caso sin la fila, el estado `anual-pagado` marca los tres gastos con toques de la app («Gastos del año» › cada gasto › «Ya lo pagué»). Al quedar en ₡0 la fila se va y el bloque tiene que verse. La regla A cambió: antes pedía «se ve solo sin gastos».
- **(b)** Sin el PRO listo, las filas «Otros» (estado `otros-sin-pro`) y «Lo que te pasaste» (`bg-pasado`) abren `shEss` con «Lo que anotaste ›» y su monto. Se compara con el título que da `shEss()`.
- **(c)** `startTour('pro')` con los grupos guardados:
  - durante el recorrido, `#bgCard` se ve y `#tourHole` la rodea: a menos de 16 px a la izquierda, a la derecha y arriba;
  - a 390, el hueco queda cerca de [11,5,368,515], el de la v7.114 (±12 px en x, y y ancho);
  - con «Siguiente», cada paso ilumina algo de `#bgCard`;
  - al terminar, `#bgCard` se esconde y las barritas siguen.
- **(d)** Con `setViewportSize` de 440 a 320, sin render (gastos, pro-gastos, bg-pasado, mil-por-ciento y largo, de día y de noche), la frase y los porcentajes quedan dentro de su fila, sin scroll de lado. Además, las barritas se miden otra vez y el porcentaje queda a 8 px o más de su barrita.
- **Riel corto:** si el porcentaje mide más de 44,5 px, el número va en un renglón y hay 8 px o más entre el riel y el número. El ancho se mide con canvas, como si fuera en una línea, para que la regla también salte cuando el número se parte en dos renglones.

## Lo que no mide o mide distinto

- **Distancia a otro texto:** «A 8 px o más» se mide contra su barrita, como en la maqueta. Contra otro texto se exige solo que no se toquen. La distancia más chica a otro texto sale como NOTA: hoy son 3 px a la «›» de arriba.
- **«Lo básico» en Hoy:** no lo encontré en ningún estado. `bg-go` se prueba con un botón `data-action="bg-go"` puesto en Hoy.
- **El contraste:** compone los colores de fondo con transparencia, pero no ve degradados ni imágenes.
- **«En cascada»:** se lee del `delay` de las animaciones de cada barrita (`getAnimations`).
- **Lo que no prueba:** iPhone, Safari o WebKit, lector de pantalla y la letra SF Pro.

## Resultado contra df42cd84 (14 nov)

16 298 de 16 304. Falla una regla, «el porcentaje en un solo renglón», 6 de 864. «1000 %» baja a dos renglones: queda «1000» arriba y «%» abajo, en 34 px de alto. Pasa en el estado mil-por-ciento (`S.salary = 80000`; «Lo básico» ₡800,000), a 440, 390 y 320, de día y de noche. La maqueta tuvo lo mismo y lo arregló a las 08:44Z (`white-space:nowrap`, y un riel más corto); su sabotaje es `FALLA=9`.

Contra 4002c2a3, sin la fila, fallan 29 reglas. Los sabotajes y sus registros están en `/tmp/claude-0/tp-sabotajes/` (`armar.py`, `*.log`).

## Pruebas de la v7 que cambian a propósito con la fila 35 (14 nov)

Las escribió quien construye, no quien escribió esta prueba. Las cuatro pasan con la app sin la fila 35 (7efe1950) y con la v7.114 (b7c29897). Con la fila 35 fallan por lo que la fila decide, no por un error:

- **`rtest.py` r03 (`ok_total_al_final`) y r12 (`ok_raya_mas_gruesa_arriba`, `ok_tocarlo_no_hace_nada`):** buscan la última fila de «Tu mes», «Lo que te queda». La fila 35 (1) la esconde (`#mnTot`, «el número ya está en la franja»). Sin la fila no hay raya que medir ni nada que tocar. `ok_raya_mas_gruesa_arriba` tiene además una segunda causa, también de la fila 35: aunque `#mnTot` se vea (durante el recorrido de Tu plata), la prueba cuenta las barritas de 6 px como rayas, y el CSS de la fila (`border-color:transparent` en las filas, que viene de `reac.css` de la maqueta y el texto del spec no menciona) deja en 0 las rayas entre filas.
- **`rtest.py` r05 (`ok_es_320_60000_no_mas_renglones_que_hoy`):** cuenta los renglones de texto de la fila del ahorro y el «4 %» de la barrita suma uno (4 contra 3 en Hoy). La etiqueta mide igual con y sin la fila (163 px, dos renglones a 320). El porcentaje en su propio renglón, debajo, es la fila 35 (2) y (3).
- **`rtest.py` rc1 (excepción):** toca «Gastos del año» y espera que baje al bloque. Con la fila 35 (1) abre la pantalla «Gastos del año» (`shYrList`), y el toque siguiente, a la barra de pestañas, queda tapado por la hoja.
- **`v8/atras.cjs`, parte F35 (nueva):** «Ver los gastos del año», «Agregar un gasto del año» y «Repartí lo básico en grupos» salían en `soloV7` (están en los bloques que la fila 35 esconde). Ahora están en `MOVIDOS`, y la parte F35 prueba su camino nuevo: fila › su hoja › el toque copiado › atrás vuelve a la hoja de la fila › atrás vuelve a Tu plata sin hoja. «Repartí» se prueba con el PRO encendido y sin grupos (la prueba lo enciende y lo deja como estaba). Con la fila 35 da 6 de 6. Falla con la app sin la fila (0 de 6) y con un sabotaje que abre cada hoja cerrando la anterior (0 de 6). Si F35 no halla ninguna fila, la prueba sale con 1.
- **`v8/atras.cjs`:** la clave de cada toque ya no lleva el texto del porcentaje, la barrita ni la cajita de «Lo básico» (`.tp-pct`, `.tp-q`, `.tp-ess`). Con ese texto, «Te llega al mes» y «Lo básico» no se hallaban en la v7, y tres fallas que ya tenía la v7.114 salían como nuevas.
- **`v8/sinperdidas.cjs`, 390-light tight, Hoy › «Hasta tu día de pago», contraste «PRO 2.58:1»:** no es un color nuevo. El sello «PRO» tiene los mismos colores con y sin la fila (#F6F1E7 sobre #304DB5, 6.53:1 medido a la vista en las dos). Sin «Lo que te queda», la página es más corta: el toque deja la pantalla en 480 en vez de 638. Sin la fila, el sello quedaba bajo la barra de pestañas y la prueba lo saltaba («tapado»). Con la fila queda arriba de la barra pero dentro del degradado fijo de papel del borde de abajo (`.app::after`, y = 716 a 844), y la prueba lo mide contra ese degradado. El aviso «Logro nuevo» no influye: la prueba lo esconde. Así lo halló un verificador independiente; mi primera explicación (el aviso) era falsa. Las otras pérdidas de la corrida completa 390-light salen iguales con la app sin la fila 35 en todos los estados: `dhist` «Bajó ₡X · ×3 / intereses ₡0», el dibujo de «¿Por qué este orden?» y el ejemplo «cuotas».
- **Sin decidir, para Diseño:** el toque «Hasta tu día de pago» de Hoy (`data-scroll="payOrder"`) lleva a «Tu mes». En la v7.114 ahí se veía «No alcanza por ₡43,000» / «Lo que te queda». Con la fila 35 esa fila está escondida y la franja, que trae el número, queda 232 px arriba, fuera de la pantalla. El spec no dice a dónde lleva ese toque ahora. No lo cambié.

## Los cuatro votos del 14 nov (16 nov, quien construye)

Esta parte NO es independiente: la escribí yo, que construí los votos (capa 52). La hice desde la fila 35 del PASE y la spec 6v8.1 fila 35 punto 4.

- **I a, el rótulo:** «% de lo que te llega» / «% of your income», una vez, hermano del título «Tu mes» (no dentro), en su renglón (±2 px), con su letra, el borde derecho en la columna de porcentajes (±1 px) y sin tocar el título.
- **I b, fila sin monto:** sin barrita, sin porcentaje y sin el hueco (del último texto al borde de abajo, 2 px o menos). Control: con el ahorro al mes en 0, la fila del ahorro no pinta monto.
- **I c, no alcanza:** «No alcanza por» arriba del número y el renglón de debajo no se ve; cuando alcanza, la frase de arriba no es esa. La distancia del número al consejo sale como NOTA (12 px a 390; la maqueta midió 15 a 440 en una captura).
- **J:** en inglés «36%» y «<1%»; claves en ES y EN.
- **Sabotajes** (`SABOTAJE=1..10`, se aplican después de cada render): 1 quita la barrita y el porcentaje de una fila con monto; 2 cambia la frase del rótulo en el diccionario; 3 pone el porcentaje encima del monto; 4 corre la barrita 12 px; 5 cambia una cifra del número de la franja; 6 mete el rótulo dentro del título; 7 corre el rótulo 24 px; 8 devuelve el hueco a la fila sin monto; 9 vuelve a mostrar el renglón de debajo; 10 pone el espacio en inglés. Con `ANCHOS=390 TEMAS=light ESTADOS=base,negativo,sin-ahorro`, cada uno hace fallar su regla (10 de 10). Así se ven fallar las cinco reglas que la revisión del 14 nov dijo que nunca fallaron: 1, 2 y 10, 3, 4 y 5.
- Contra la app sin los votos (4954728a), la corrida corta falla en 11 reglas.
