# Color de cada deuda (P007) — análisis para el cierre

Fecha: 2026-11-09. Solo lectura: no se construyó nada. Versión mirada: v7.112 (copia extraída de `proto/v7112`).

## Resumen

- Hoy la app **no guarda** un color por deuda. El color sale del puesto por saldo y cambia cuando cambia el orden.
- Wil ya dijo que la gente escoge el color y que va en las barritas («Las dos», 28 oct). Por eso la opción G (nadie escoge) no responde al pedido.
- De las cuatro opciones, la mejor es **D**: «Color ›» en la hoja de la deuda, con los 5 colores de los grupos, y con el riel nuevo de la barrita (D8).
- Tamaño real: **M**. No bloquea la beta. Necesita a Wil igual: trae texto nuevo y cambia algo que él aprobó (los colores del anillo por puesto).
- Recomendación: preguntarle a Wil si entra antes o justo después de la beta. Yo recomiendo justo después.

## Hechos, con su fuente

Código (`scratchpad/v7112/app/index.html`, 4389 líneas, caché `homecoming-v7.112` en `app/sw.js:2`):

1. No existe `d.c` ni `debtC(`: grep sin resultados. No se guarda color por deuda.
2. `index.html:2713` — `ringColor(d)` da `--ring-1…6` según el puesto por saldo (de mayor a menor); la 6.ª en adelante, con más de 6 deudas, va en `--line`.
3. `index.html:2368–2393` — `shTotal()` (anillo de «Debés en total» y sus puntitos) repite esa cuenta aparte, sin llamar a `ringColor`.
4. `index.html:2719` — «Tu lista» (`tlCardHTML`) usa `ringColor(d)`.
5. `index.html:824–825` — la barrita del carrusel de Deudas: riel `--hair`, relleno `--cta` (azul), 4 px de alto. Igual para todas las deudas.
6. `index.html:2476` — `BG_C` tiene los 5 colores de los grupos del PRO; `index.html:2547` — `shBgColor`, la hoja de color de grupos que D copiaría.
7. `index.html:4102` — `okD` (lo que llega de otro teléfono o de un archivo) no mira ninguna clave de color: hoy deja pasar cualquier valor ahí.
8. `index.html:4125` — `merge3` existe; cómo junta un color cambiado en dos teléfonos no está probado.
9. Siete archivos de `pruebas/` tocan `--ring-`, `ringColor`, `ring-dot` o `dcar-bar` (`v7702/t01-ahorro.py`, `t02-deudas.py`, `t12-marca.py`, `LEEME.md`, `v782test.py`, `v7661test.py`, `v764/raiz_v763.json`).

Palabras de Wil:

10. `PENDIENTES.md:42` (P007), 28 oct 06:15:18Z: «si la gente escoge colores para sus deudas, ese color debe de ir en las barritas, excepto en la principal superior»; tarjeta 06:16:05Z: «Las dos».
11. Spec línea 3627 (6u.1): «06:16:05Z: el color va en «Las dos», deudas y grupos. La barra grande de arriba queda azul.»
12. Spec línea 3387 (6r.12), 27 oct 07:37:19Z: «quiero que las personas puedan escoger los colores de sus deudas, recuerdo que habíamos hablado esto para el carrusel».
13. Spec línea 288: los seis colores del anillo «se asignan por puesto, de la más grande a la más pequeña, y no se usan en otra pantalla» (decisión W41, 10 oct, `DECISIONES.md` fila 110). D y H cambian esto.
14. `DECISIONES.md` fila 225 (28 oct 06:27:16Z): paleta nueva de grupos, «El azul no se ofrece». Fila 249 (29 oct 20:54:37Z, «ok démosle a la A»): hoja de colores de los grupos y el texto «en {grupo}».
15. Spec línea 3975: «Un color fijo por deuda es una decisión aparte de Wilmer (P007).»

Propuesta y revisión:

16. `app/p007-color-deuda/PROPUESTA.md` recomienda D. Textos nuevos: «Color», «Color de {debt}», «Va en su barrita, en el anillo y en Tu lista.» (ES y EN). Con H, además «Azul», «Naranja», «Morado».
17. `revision/p007-revisor-2026-11-07.md`: dos rondas, las dos «no se puede mostrar todavía». La propuesta de hoy dice que arregló los hallazgos; no hay tercera ronda.
18. No encontré constancia de que Wil haya visto la propuesta: las dos rondas dicen que no se le puede mostrar, y en `PENDIENTES.md` y `DECISIONES.md` no hay respuesta suya sobre D, H, E o G.

Contraste (corrí `contraste.py` contra el `index.html` de v7.112; da lo mismo que dice la propuesta):

| Relleno contra riel | Día | Noche |
|---|---|---|
| Hoy: azul `--cta` sobre `--hair` | 4,69 | 5,13 |
| 5 colores de grupos sobre el riel de hoy | 2,19 a 3,36 (solo Verde pasa 3:1) | 1,75 a 2,58 (ninguno pasa) |
| 5 colores de grupos sobre el riel D8 (`--ink`) | 3,05 a 4,67 (pasan los 5) | 3,11 a 4,58 (pasan los 5) |
| 6 colores del anillo sobre el riel D8 | 2,90 a 6,54 (fallan 2: naranja y dorado) | — |

- Celeste de día (3,05) y Violeta de noche (3,11) pasan por poco.
- El riel D8 solo deja 2 px de `--ink` en una barra de 4 px: la propuesta misma dice «pasa a medias».
- Daltonismo (ΔE mínimo entre pares, cuenta de `contraste.py`): grupos 13,7; anillo 8,3. Los grupos se distinguen mejor.

## Las cuatro opciones

| Opción | Qué es | Veredicto |
|---|---|---|
| D | «Color ›» en la hoja de la deuda; 5 colores de los grupos; sin emoji | **La mejor.** Reusa hoja, nombres y paleta que Wil ya aprobó para los grupos. |
| H | Igual que D, con los 6 colores del anillo | Peor: 2 colores fallan de día, 3 nombres nuevos, se confunden más entre sí, y ofrece el azul que Wil dijo no ofrecer en grupos. |
| E | 5 círculos dentro de «Cambiar» | Peor: alarga un formulario que también sale al agregar una deuda. Va contra la simpleza. |
| G | Color de hoy, fijo; nadie escoge | No cumple «si la gente escoge». Solo sirve si Wil cambia de idea. |

## Decisión para la fila P007

- **Decisión:** opción D con el riel D8. No se construye sin la palabra de Wil.
- **Por qué necesita a Wil:** texto nuevo (3 frases), cambia algo aprobado (anillo por puesto, W41; y el riel de la barrita), y lo que recomiendo es dejarla para justo después de la beta, que es posponer.
- **Bloquea la beta:** no. La app funciona con barritas azules.
- **Tamaño:** M.
- **Trabajo que falta:** spec antes que código; tercera ronda de revisión de la propuesta; `d.c` y `debtC`; `ringColor` y `shTotal` con el color escogido; CSS de la barrita y del riel; hoja nueva y fila en «Sus datos»; `okD`; 3 frases ES/EN; caché; 9 pruebas nuevas; revisar las 7 pruebas del anillo; iPhone.
- **Prueba que puede fallar:** escoger Rosado en una deuda y medir el color de su barrita, su pedazo del anillo y su círculo en «Tu lista»: los tres dan el rosado; después pagar hasta que cambie el orden por saldo y medir otra vez: sigue rosado. Con v7.112 falla (barrita azul, color por puesto).
- **Riesgo:** de noche, sin el riel nuevo, ningún color pasa 3:1; dos teléfonos (`merge3`) sin probar; 320 px y iPhone sin mirar; con 6 deudas o más se repiten colores; cambia siete pruebas del anillo.

### Pregunta para Wil

«El color que cada persona escoge para sus deudas: ¿entra antes de la beta o justo después?»

- **Justo después de la beta** (recomendada): la beta sale con las barritas azules de hoy. Es lo primero que se construye después, con 5 colores y tres frases nuevas que vos aprobás viendo las fotos.
- **Antes de la beta:** hay que aprobar ya las tres frases, el riel nuevo de la barrita y que el anillo deje de pintar por puesto. Es un cambio mediano, sin probar con dos teléfonos ni en iPhone.
- **Dejarlo como está:** nadie escoge color; el anillo sigue por puesto y la barrita azul. Se cierra el pedido.

Por qué recomiendo «justo después»: es un cambio mediano que toca el anillo, «Tu lista», el carrusel, la validación y el respaldo, y la propuesta todavía no pasa la revisión. La beta no pierde nada que funcione.

## Lo que no pude comprobar

- **No comprobado en iPhone ni en Safari.** Las fotos son maquetas a 440 px.
- **No comprobado a 320 px ni en inglés** (la hoja de colores con «en {deuda}» en dos renglones).
- **No comprobado con dos teléfonos:** qué hace `merge3` si cada uno cambia el color de la misma deuda.
- **No comprobado el contraste entre pedazos vecinos del anillo** con los colores de los grupos.
- **No comprobado que los hallazgos de la ronda 2 estén arreglados:** miré 13 fotos y en esas la letra no tapa nada, pero no hubo tercera revisión.
- **No corrí la app ni ninguna prueba en navegador.** Solo `contraste.py` y grep.
- **No está decidido si es para todos o solo PRO.** La propuesta supone «para todos»; un aviso del tablero (T084, 21 oct) dice que las barritas de colores salen con el PRO, y lo marca como respuesta, no decisión.
- **La cuenta de daltonismo** es la de `contraste.py`; la propuesta misma dice que otro método dio números distintos.
