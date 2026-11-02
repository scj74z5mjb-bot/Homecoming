# Propuesta de spec: la pila de pagos de Hoy, con un dibujo por tipo de deuda (P068)

Lo escribe Diseño el 2 nov 2026 para que App lo pase a `docs/HOMECOMING-v7-SPEC.md` (sección nueva, la letra que siga), **antes del código** (regla 1). No trae texto nuevo para la pantalla: «Pagado ✓» ya existe (`yv_row_paid`, ES y EN).

## Lo que aprobó Wilmer

- **La forma:** «A · Pila con bordes» (tarjeta, 2 nov 01:58:54Z; anotada en NOTAS.md). La página que vio decía: «cada pago del mes es una tarjeta, con su propio dibujo. La de arriba es el próximo pago. Al tocar “Ya pagué”, esa tarjeta se va de lado y aparece la siguiente», y para la A: «Debajo de la tarjeta asoman dos bordes finos: uno por cada pago que falta… Cada pago que hacés quita un borde» (página de la forma, commit de717b70).
- **Los dibujos:** el juego final de 16, de día y de noche, con las luces de noche: «listo aprobado todo» (2 nov 09:18:33Z). La lista y las horas de cada elección están en `docs/DECISIONES.md`, fila PILA-ELEGIDOS.
- **La rotación:** «Cada mes» (tarjeta, 2 nov 09:28:19Z). La opción decía: «El mismo dibujo todo el mes en cada categoría. En cuotas, si el nombre dice tele, refri o compu, sale ese dibujo.»
- La página que vio Wilmer: https://claude.ai/artifact/9eZEuYrJZjJMxxGF5w5Be7 (v10).

## a. La forma

1. La tarjeta grande de «Tu próximo pago» es la de arriba de la pila. Lo que dice y lo que abre no cambia. Los pagos que faltan salen de `monthPayments().filter(x=>!x.paid)`, como hoy (`pend` en `vToday`).
2. Debajo asoman bordes finos, uno por cada pago que falta **después** del de arriba (`pend.length − 1`). En la maqueta, el primer borde va 12 px más adentro que la tarjeta a cada lado y asoma 9 px; el segundo va 24 px adentro y asoma 18 px. Usan el color y el borde de la tarjeta (`--accent-soft` y `--cta`), un poco más oscuros: de día al 97 % y 94 % de brillo; de noche al 88 % y 78 %. Con 2 bordes, la pila ocupa 18 px más que la tarjeta de hoy.
3. **Como máximo 2 bordes** (supuesto de Diseño; ver «Preguntas abiertas», 1). Con un solo pago pendiente, sin bordes. La tarjeta de «Todo lo de este mes está pagado» va sin bordes.
4. Los bordes son decorativos: van con `aria-hidden="true"`, como el arte de la franja.
5. «Ver los N pagos del mes ›» queda igual.

## b. Al anotar un pago desde la tarjeta

«Ya pagué» abre la hoja del pago (`shPay`), como hoy. La pila se mueve **cuando el pago queda anotado y la hoja se cierra**, no al tocar el botón.

1. Lo que vio Wilmer (cuadro 2 de la página, clase `.mk-half` de `maq_pila.py`): la tarjeta pagada muestra «Pagado ✓» y sale **hacia la derecha**, corrida un 36 % y girada **+5°** (sentido del reloj), con sombra. Al mismo tiempo, la siguiente sube a su lugar y queda un borde menos. La duración la decide App; la página decía «un movimiento de menos de un segundo».
2. La tarjeta no cambia de dibujo en el lugar: se va y queda la siguiente, con su propio dibujo. Así no hay destello.
3. Hoy ya se redibuja con `startViewTransition` (`transition()`). App decide cómo convive el deslizamiento con ese fundido, sin que se vean los dos a la vez.
4. Con «reducir movimiento», la app ya apaga todas las transiciones (`prefers-reduced-motion`): la siguiente tarjeta aparece sin animación. No se pide una excepción.
5. **Deshacer** (`undo-pay`): la tarjeta vuelve arriba sin animación y reaparece su borde. Esto es un supuesto de Diseño; ver «Preguntas abiertas», 4.
6. El lector de pantalla anuncia lo mismo que hoy al anotar un pago; la animación no agrega anuncios.
7. Cuando todo el mes está pagado, queda la tarjeta de «Todo lo de este mes está pagado» con la ventana del amanecer, como hoy.

## c. El dibujo de cada tarjeta

1. Cada tarjeta lleva la franja de arte (6m.6) con el dibujo del tipo de su deuda: `card` usa los de tarjeta, `loan` los de préstamo y `cuotas` los de cuotas.
2. Tarjeta (6): t3 cuaderno, t5 estado de cuenta, t6 billetera, t7 datáfono, t8 cuenta en la soda, t9b celular.
3. Préstamo (6): p2 moto, p3 carro, p4 sala, j frente enrejado, k2 dos pisos con portón, l2 muro bajo con verja.
4. Cuotas (4): cuotas (cocina con licuadora), c2 tele, c3 refri, c4 compu.
5. De día, el dibujo de día. En modo oscuro, el de noche, con el mismo mecanismo que ya usa la ventana.
6. El código no dibuja (regla 8): solo integra los archivos aprobados.

## d. La rotación: cada mes

1. El dibujo de cada categoría se elige por el mes de `today()` (hora local del teléfono): índice = `today().getMonth() % n`, con el mes de 0 (enero) a 11 y `n` = cantidad de dibujos de la categoría. Todo el mes sale el mismo y el día 1 cambia. Como 6 y 4 dividen a 12, cada mes del año sale siempre el mismo dibujo: enero, el primero de la lista; los 6 de tarjeta y de préstamo dan dos vueltas al año, y los 4 de cuotas, tres. Se acepta así: es simple y se puede probar.
2. El orden de la lista es el de la sección c.
3. Si hay dos deudas del mismo tipo en la pila, las dos llevan el dibujo del mes (supuesto de Diseño; ver «Preguntas abiertas», 3).
4. **Cuotas por nombre.** Wilmer eligió «si el nombre dice tele, refri o compu». Cómo leerlo es decisión de Diseño; App la puede afinar:
   - El nombre se pasa a minúsculas, se le quitan las tildes y se parte en palabras de letras y números (`[a-z0-9]+`). Así, «Tele,» y «tele-samsung» cuentan.
   - Se mira palabra por palabra, de izquierda a derecha; **gana la primera que calce**. «Tele y refri» da la tele.
   - Tele (c2): la palabra es «tele» o «tv», o empieza con «televis». Refri (c3): la palabra es «refri», o empieza con «refrigerad» (refrigerador, refrigeradora). Compu (c4): la palabra es «compu», o empieza con «computador» (computadora), o es «laptop».
   - Se compara la palabra entera o su comienzo, nunca un pedazo de adentro: «teléfono», «telecable», «refrigerio» y «cómputo» no calzan. Queda un caso raro aceptado: «Televisora» da la tele.
   - Si no calza ninguna, sale el dibujo de cuotas del mes.
   - El nombre solo se lee para elegir el dibujo: no se muestra en ningún lado nuevo.
5. Tarjeta y préstamo no miran el nombre. Una deuda «Carro» de tipo préstamo no fuerza el dibujo del carro, porque Wilmer no lo pidió.

## e. Qué parte del dibujo se ve (recorte por tema)

La franja muestra solo una banda del dibujo. Medido en la maqueta (franja de 118 px de alto y `object-position` vertical), cada dibujo tiene su recorte. **De noche cambian 3**, para que se vea la lámpara que pidió Wilmer. Por eso la app tiene que poder tener un recorte distinto para cada tema.

| Dibujo | Día | Noche | Lo que tiene que verse |
|---|---|---|---|
| t3 cuaderno | 78 % | **56 %** | cuaderno con la tarjeta; de noche, también la lámpara |
| t5 estado de cuenta | 62 % | **45 %** | el papel y la tarjeta; de noche, también la lámpara (al menos la parte de abajo) |
| t6 billetera | 60 % | 60 % | la billetera con la tarjeta |
| t7 datáfono | 64 % | 64 % | el datáfono con la tarjeta |
| t8 soda | 66 % | **30 %** | la bandeja con la tarjeta; de noche, el cono de luz que baja de arriba |
| t9b celular | 80 % | 80 % | el celular y la tarjeta |
| p2 moto | 70 % | 70 % | la moto entera |
| p3 carro | 75 % | 75 % | el carro |
| p4 sala | 72 % | 72 % | el sillón; de noche, la lámpara de la mesita |
| j, k2 | 50 % | 50 % | el frente de la casa |
| l2 | 52 % | 52 % | el frente de la casa |
| cuotas cocina | 60 % | 60 % | la licuadora y el calendario |
| c2 tele | 62 % | 62 % | la tele |
| c3 refri | 52 % | 52 % | la refri |
| c4 compu | 75 % | 75 % | la compu |

La franja de la app no usa `object-position`, sino un margen negativo (`.franja>.fr-art`: `left:-9%`, `width:118%`, `margin-top:-36%`; 6m.6). App convierte estos valores. El criterio es que a 390 px se vea lo de la última columna en una banda de alto parecido a la ventana de hoy. Comprueba con fotos de día y de noche a 320, 390 y 440 px, también con la densidad compacta (`body.compacta`, que sube la franja). Los números están en `final/recortes.json`.

## f. Archivos

- `docs/investigacion/2026-11-01/pila-e-icono/final/dia/<id>.webp` y `final/noche/<id>.webp`: los 32 dibujos de 1200 × 896, 2,65 MB en total (calidad WebP de alrededor de 92). Cada WebP sale del PNG aprobado.
- Los PNG de 2400 × 1792 están en `/mnt/project-files/diseno/pila-icono-1nov/weave/`. La lista exacta está en `final/recortes.json`.
- **Peso:** metidos en `index.html` en base64, 2,65 MB pasan a ser unos 3,5 MB más. Si se achican con la misma calidad: a 900 × 672 serían unos 1,76 MB, y guardando solo la banda que se ve (1200 × 400), unos 1,96 MB. Con calidad 80 bajan a 1,09 MB y 1,23 MB. Ver «Preguntas abiertas», 2.

## g. Pruebas (que puedan fallar)

1. Con 3, 2 y 1 pagos pendientes, la pila muestra 2, 1 y 0 bordes; con 5 pendientes, 2. Con todo pagado, 0 bordes.
2. Anotar un pago desde la hoja deja arriba la siguiente, con su dibujo, y un borde menos. Deshacer devuelve la anterior y su borde. Con «reducir movimiento», no hay transform ni transición.
3. Rotación, con reloj fijo: en enero sale el dibujo 0 de cada categoría y en febrero el 1; en julio (mes 6) sale el 2 de cuotas (6 % 4) y el 0 de tarjeta y de préstamo (6 % 6). Recargar dentro del mismo mes no cambia el dibujo. La prueba falla si se usa el mes de 1 a 12.
4. Cuotas por nombre: «Tele a cuotas», «TV Samsung», «Televisor», «tele-samsung» dan c2; «Refri», «Refrigeradora», «Refrí» dan c3; «Compu del trabajo», «Computadora», «Laptop» dan c4; «Teléfono», «Celular», «telecable», «Refrigerio», «Cómputo», «Licuadora» dan el dibujo del mes; «Tele y refri» da c2 y «Refri y tele», c3. Un nombre con HTML no se ejecuta y no se muestra en ningún lado nuevo.
5. Tema: de noche, t3, t5 y t8 usan su recorte de noche; los otros 13 usan el de día.
6. Los bordes llevan `aria-hidden`. Botones y márgenes (`botonestest.py`, `margenestest.py`) siguen en verde a 320, 360 y 390, de día y de noche.

## Preguntas abiertas: DECIDIDAS como la recomendada

Wilmer, 2 nov 18:40:03Z, en el chat del project: «Estoy de acuerdo» (punto 3 de su mensaje; la directora lo leyó como respuesta a estas 4). Los «supuestos de Diseño» de a.3, b.5 y d.3 quedan así decididos.

1. **¿Cuántos bordes como máximo?** La maqueta dibujó 2 y la página decía «dos bordes finos». Recomendado: máximo 2, aunque falten más pagos. El número exacto está en «Ver los N pagos del mes».
2. **¿Qué tamaño de dibujo entra a la app?** Recomendado: que App lo compare con el tamaño de la ventana que ya está en la app y elija el menor que se vea nítido en el iPhone. No comprobado en un iPhone.
3. **¿Dos deudas del mismo tipo con el mismo dibujo?** Recomendado: dejarlo así, porque es lo que da «cada mes». La otra opción es que la segunda use el dibujo siguiente de la lista.
4. **¿Qué hace la pila al deshacer un pago?** Recomendado: la tarjeta vuelve arriba sin animación. La página no lo mostraba.

## Defectos conocidos del arte (dichos a Wilmer, se quedan)

- 8 lunas crecientes (t8, c3, t9b, p2, j, k2, l2, c4) y 6 menguantes. La tele y el datáfono no tienen luna.
- La cocina de noche perdió los circulitos del calendario.
- En t3 la lámpara parece flotar. En t8 el cono de luz pasa sobre la ventana.
