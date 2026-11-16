# v8 · ronda 2 · el sistema que de verdad se usa

Maquetas «Corredor» y «Vidrio» sobre la 7.114. Solo presentación: ninguna frase ni cifra cambia.
Lo de abajo sale de dos lados: lo que dice `corredor.fuente.css` / `vidrio.css` y lo que **midió** `sistema.js` en las
páginas enteras de las 4 pestañas (ejemplo «base», 440 px, de día y de noche) y, aparte, en «Ya pagué» y la hoja de una deuda.
Datos crudos: `datos/ronda2/sistema.json`.

## Conteo medido (lo que se ve)

| | 7.114 | Corredor | Vidrio | meta |
|---|---|---|---|---|
| Tamaños de letra distintos, 4 pestañas | 9 | 7 | 7 | ≤ 7 |
| Tamaños de letra distintos, 4 pestañas + las dos hojas | 11 | 7 | 7 | ≤ 7 |
| Radios distintos, 4 pestañas + las dos hojas | 8 | 3 | 3 | ≤ 4 |
| Pesos de letra distintos | 7 | 4 | 4 | — |

Cómo se cuenta: un tamaño cuenta si hay al menos un elemento visible con texto propio en ese tamaño (encabezado, contenido
y barra de pestañas; no cuenta el «¢» que vive dentro del icono SVG de Tu plata, que es dibujo). Un radio cuenta si lo tiene
un elemento visible que tiene forma (fondo, borde o sombra); todo radio igual o mayor que la mitad del lado corto cuenta
como uno solo («píldora o círculo»). La 7.114 declara 28 tamaños y 23 radios en su CSS; acá se cuentan los que **se ven**
en estas pantallas, por eso sus números son más bajos que esos.

## Letra (las dos direcciones)

Dos familias: Bricolage Grotesque (cifras y la marca) y Plus Jakarta Sans (todo lo demás), embebidas, con cifras tabulares.

| Tamaño / interlínea | Peso | Para qué | Dónde |
|---|---|---|---|
| 68 / 72 | 700 (Bricolage) | **el dato que gana** en cada pestaña y el monto que escribís en «Ya pagué» | Hoy: próximo pago · Deudas: debés en total · Tu plata: lo que te queda · Progreso: horas a casa. Encoge de 2 en 2 hasta 36 si no cabe |
| 28 / 32–34 | 400 (saludo y títulos) · 700 (cifras) | saludo y títulos de pantalla («Hola», «Deudas», «Ya pagué»); la cifra de cada bloque («Tu plan», «Tus intereses»…) | encoge hasta 20 |
| 20 / 26 | 700 | cifras de las filas del recibo de «Ya pagué», número en la ficha de «Tu lista», la marca, las flechas | |
| 17 / 24 | 400 · 500 · 600 · 700 | lectura: filas, botones, enlaces | |
| 15 / 20–22 | 400 · 500 | apoyo: la fecha bajo «Hola», la línea bajo el dato, párrafos de los bloques | |
| 13 / 18 | 400 | lo pequeño: debajo del nombre de una fila, notas | |
| 12 / 16 | 600, mayúsculas, espaciado .08em | **rótulo**: la única voz en mayúscula (y el nombre de cada pestaña abajo) | |

Pesos: 400 (lectura), 500 (cifras de filas y la línea de la fecha: calma), 600 (rótulos, acciones en índigo), 700 (el dato,
las cifras de bloque, los totales). Ronda 2: las cifras de las filas bajaron de 700 a 500; solo los totales quedan en 700.

## Radios

| Radio | Para qué |
|---|---|
| 999 (píldora o círculo) | botones, barra de pestañas, la pestaña activa, barras de progreso, barritas de color, puntos |
| 24 | bloques, la hoja que sube, las hojas que suben de abajo |
| 12 | ficha de color de una deuda, número de un paso, campos |

## Espacio

Múltiplos de 4: 4 · 8 · 12 · 16 · 20 · 24 · 32. Margen de la pantalla 20 (16 bajo 360 px). Bloques: 16–20 adentro, 16
entre uno y otro. Filas: 14 arriba y abajo, mínimo 52 de alto (botón del dato: 56). La hoja sube 24 sobre la franja.

## Color · Corredor (con la función de cada uno)

| Token | Día | Noche | Función |
|---|---|---|---|
| franja | #304DB5 | #343F60 | fondo del dato que gana; nada más lleva índigo de fondo |
| sobre la franja | #FFFFFF | #F6F1E7 | texto del dato, saludo, fecha |
| sobre la franja, segundo | #DCE3F7 | #CFD2DC | rótulo del dato |
| hoja | #F6F1E7 (crema, como en la ronda 1) | #202532 | fondo de todo lo demás |
| bloque | #FFFFFF | #272E3D | cada grupo de filas (sin borde) |
| tinta | #252B3A | #F6F1E7 | texto |
| tinta suave | #53596A | #CFD2DC | rótulos y texto pequeño |
| raya | #DDD6C8 | #3A4356 | entre filas |
| riel | #DDD6C8 | #3A4356 | fondo de las barras |
| índigo | #304DB5 | #B5C6FF | acciones en texto («Agregar…», «Cambiar mi pago»), pestaña activa |
| albaricoque | #F1B38C | #F1B38C | **un solo botón por pantalla** («Ya pagué» en Hoy, «Anotar el pago» en la hoja). Deudas, Tu plata y Progreso no tienen ninguno |
| verde | #285F55 | #A8D4C8 | lo que mejora: «56 h menos…», horas a casa en el recibo, marcas del ahorro |
| rojo | #B3261E | #F47C7C | solo avisos que ya existen |
| celeste | #DBE5F1 | #343F60 | ficha del número de paso |
| las 12 de las deudas | `--ring-1…12` de la 7.114 | igual | solo como barrita (4 × 40), ficha (40, radio 12), punto o segmento |

«Corredor sin crema» (extra, `corredor-sin-crema.css`): hoja #FBFAF8, bloque #F1F0EC, raya #E2DFD8, riel #DEDBD3, tinta suave
#575E6E. Nada más cambia.

## Lo que solo cambia entre Corredor y Vidrio

| | Corredor | Vidrio |
|---|---|---|
| Fondo de arriba | franja índigo plana que se funde a celeste y a la hoja | resplandor: masa índigo con forma de óvalo, bruma celeste, esquina albaricoque y durazno |
| Hoja | sube con radio 24 y color propio (crema / #202532) | no hay hoja: los bloques flotan sobre el resplandor; base #F6F1E7 / #1A1E29 |
| Bloques | planos, #FFFFFF / #272E3D, sin sombra | vidrio: blanco 52 % con desenfoque 24 y saturación 1,6 solo en los que quedan sobre el resplandor; los de abajo opacos (#FBF8F3 / #272E3D); línea interior de 1 px y sombra 0 8 30 |
| Capas con desenfoque a la vez | 1 (la barra de pestañas) | máximo 3 (dos bloques y la barra; con «Ya pagué» abierto, un bloque, la barra y la hoja) (ver MEDIDAS.md, ronda 2) |
| Hojas que suben | color de la hoja, sombra 0 −8 32 | vidrio oscuro y cálido: #252B3A al 74 % con desenfoque 30, brillo albaricoque arriba a la derecha e índigo abajo a la izquierda; la de una deuda también |
| Hoy: «Ver los 3 pagos del mes» y «Anotar un pago extra» | el primero bajo el botón, el segundo como fila al final | dos accesos redondos centrados (iconos de línea) |
| Alto de la franja bajo el dato | 92 | 120 (más resplandor) |
| Pestañas | píldora de vidrio, 72 % | píldora de vidrio, 55 % |
| Menos transparencia (`prefers-reduced-transparency`) | la barra se vuelve opaca | todo se vuelve opaco: bloques, hojas y barra |
| Sin `backdrop-filter` (`@supports`) | barra opaca | bloques, hojas y barra opacos |

## Ronda 3 (12 nov): lo que cambió en «Vidrio»

| | Ronda 2 | Ronda 3 |
|---|---|---|
| Alto de la franja bajo el dato | 120 | 92, igual que Corredor |
| Hoja montada sobre la franja | −12 / 12 | −24 / 24, igual que Corredor: el primer bloque empieza donde termina la franja, al mismo nivel que Corredor |
| Resplandor | índigo pleno hasta 100 px antes del final de la franja, se funde en 120 px | pleno hasta 80 px antes, se funde en 170 px, detrás de la parte de arriba del primer bloque |
| Hoy: «Ver los 3 pagos del mes» y «Anotar un pago extra» | dos accesos redondos | como Corredor (enlace en la franja y fila abajo); los accesos quedan en `vidrio-accesos.css` para comparar |
| Bloques con desenfoque | los que empiezan a menos de 300 px del final del resplandor | a menos de 200 px (máximo 3 capas con una hoja abierta) |
| Hoja de pantalla completa (una deuda) | translúcida al 96 % con desenfoque; barra de arriba opaca aparte; línea clara arriba | opaca, color de la hoja mezclado con el índigo de atrás (`--vd-sheet-full`); la barra lleva el mismo fondo y se desvanece abajo en 14 px; sin línea |
| Sin crema (extra) | — | `vidrio-sin-crema.css`: base #FBFAF8, bloques opacos #FFFFFF, solo de día |

La escala no cambia: 7 tamaños, 3 radios, 4 pesos (medido otra vez con `sistema.js`, día y noche).
