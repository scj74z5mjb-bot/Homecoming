# Lo que falta para subir la v8 a beta-prueba · 30 nov 2026

Sale de `docs/PENDIENTES.md` en la rama claude/tablero, leído el 30 nov a las 16:40Z (10:40 a. m. CR). Para cada fila abierta, Tablero leyó la última «Espera:» y la última «La destraba:» de su nota. Siete filas no tienen «Espera:»: K076, K078, K128, P137, P188, P191 y P194; para esas, el grupo sale del resto de la nota.

Orden fijo (regla 4): Kimi sube → hilo Kimi comprueba git → Revisión revisa → Constructor une → galería entera → Fable → Wil prueba en iPhone → beta-prueba.

**Cuenta:** hay 67 filas abiertas (K179 y K208 quedaron hechas y K222 se abrió a las 2:20 p. m.; K221 se abrió a la 1:42 p. m.; Wil votó K207 a la 1:27 p. m.; K219 quedó hecha y K220 se abrió a la 1:16 p. m.; K219 se abrió a las 12:55 p. m.; K218 se abrió a las 12:30 p. m.; P139 quedó hecha a las 12:30 p. m.; K188 quedó hecha, K217 se abrió y K205 se reabrió en parte a las 12:25 p. m.; K205 quedó hecha a las 12:24 p. m.; K136 quedó hecha y se abrieron K209 a K216 a las 12:15 p. m.; P176, P178, K164 y P038 quedaron hechas a las 12:14 p. m.; P119 quedó hecha a las 11:53 a. m.; K207 y K208 se abrieron a las 11:39 a. m.; K202 quedó hecha y K206 se abrió a las 11:39 a. m.; K205 se abrió a las 11:36 a. m.; K167 quedó hecha a las 11:35 a. m.; K204 se abrió a las 10:43 a. m. y K128 quedó hecha a las 10:48 a. m.; P199, K200, K199 y P210 quedaron hechas a las 11:33 a. m.). 36 frenan la subida. Otras 16 solo esperan que Wil apruebe la lista «después de la beta» (archivo aparte: `2026-11-30-lista-despues-de-la-beta.md`). 15 no frenan la subida. 36 + 16 + 15 = 67.

Qué fila «frena» es lectura de Tablero según la «Espera:» de cada nota, no una decisión de la directora.

## 0. Antes de Revisión: Kimi y el Constructor (6 de 36)

| Fila | Qué falta | La destraba |
|---|---|---|
| K207 | Que el Constructor construya «No avisar hasta saber» (manera 2 del informe de K179), que Wil eligió a la 1:27 p. m. (según la directora). Incluye también el hallazgo 1 de la revisión de K179 manera 1: owedAll no es monótona (₡44,000 «este mes», ₡48,000 «en 1 mes»). Según la directora lo cubre 116-Q56, así que no va en tarjeta. Es matemática nueva: después va a Revisión 2, con referencia aparte y en xhigh. Frena la corrida de cierre (la directora). | El Constructor, después Revisión 2 |
| K221 | Que el Constructor arregle los cinco detalles de prueba de la revisión xhigh de K198: g08 de gratis.py (hoy 10 de 11, por un texto de 6v8.89), el «11 de 11» del LEEME, g04, g08 a y b, y los LEEME de v787. Según Revisión no mueven cifras; frena porque gratis.py roja frena la corrida de cierre (lectura de Tablero que la directora confirmó a la 1:43 p. m.). Va detrás de K207. | El Constructor, después Revisión |
| K063 | Que Kimi suba la tanda 13 (Wil se la pegó el 30 nov a las 10:02 a. m.) y que el hilo de Kimi la compruebe en git. Según la directora, frena la beta. | Kimi, después el hilo de Kimi |
| P177 | Que el Constructor construya los tres textos de donar en privacidad.html y privacy.html. | El Constructor, después Revisión |
| P205 | Que el Constructor construya la caja de «No se pudo guardar» con sus dos textos. | El Constructor, después Revisión |
| P194 | La fecha al pie de la política (LEGAL_FECHA). Wil ya eligió «La del día que sale la beta»; la nota dice «Falta el commit y Revisión». | El Constructor, después Revisión |

## 1. Revisión revisa (10 de 36)

Esperan el informe de Revisión. K188 no es algo construido: es la otra mirada que pide la regla 12. K164 no nombra hilo en su nota; Tablero la pone en Revisión 2 por la cola nueva de la directora (30 nov 8:30 a. m.).

| Hilo | Filas | Cuántas |
|---|---|---|
| Revisión 2 | K220 (el plan de la corrida de cierre en versión 3, punta 83d7b144; va antes de la corrida), K213 («¿Ya pagaste?» en columna a 320, b60be4bf y 25f97dcd), K206 (v7702 al día, b9c06d8f) y K211 (pago_extra, 330e5f57), después de K179 manera 1, P196 (high, con el sí de Wil del 30 nov 10:02 a. m.), K175 (matemática; K179 ya quedó revisada) | 6 |
| Revisión de siempre | En este orden: K198 (matemática de K134; la parte xhigh de gratis.py quedó hecha a la 1:42 p. m.; falta la parte high: c06, los 22 mutantes de v770 y m08). Además P206 y P207 (faltan los textos) y K203. | 4 |

Dos dependencias:

## 2. La corrida de cierre (11 de 36)

Son K123, K147, K148, K149, K150, K151, K152, K153, K154, K155 y K157 (los bajos que no van a la lista «después»).

- La corrida se hace una sola vez, sobre la punta que ya tenga K179 construida y revisada.
- Preparada y sin correr (Constructor, 30 nov 12:55 p. m.): /mnt/project-files/constructor/2026-11-30-corrida-de-cierre/. Arranca con un SHA cuando la directora diga. Antes: K179 cerrada por Revisión 2 (hecha a las 2:20 p. m.), K220 resuelta (la directora: va antes de la corrida), P139 y K218 cerradas por Revisión, K207 construida y revisada (Wil votó a la 1:27 p. m.), K221 arreglada (la directora, 1:43 p. m.; va detrás de K207) y la respuesta sobre la tanda 13. Tarda de 8 a 10 h. Desde la 1:00 p. m. suma un paso 5, rev761 con N=60 (las 8 sondas que tocó la tanda 12), a pedido de la directora (12:51 p. m.); la condición para arrancar sigue igual: el SHA de la directora, K218 cerrada (K179 manera 1 ya quedó hecha), K207 construida y revisada, K221 arreglada y la respuesta de Wil sobre la tanda 13.
- La destraba el Constructor, cuando K179 quede arreglada y revisada (K202 quedó hecha a las 11:39 a. m.).
- Después de la corrida, cada fila pasa por Revisión 2, por Wil si hay voto, y por Kimi si hay arreglo.

## 3. Galería entera (1 de 36)

K204 (la abre la directora el 30 nov a las 10:43 a. m.): fotos a 440 px, de día y de noche, de todas las hojas y estados; el revisor mira la galería entera (salvaguarda 4). Va después de la corrida de cierre y antes de Fable. La destraba el Constructor, después el revisor.

## 4. Fable (2 de 36)

| Fila | Qué falta | La destraba |
|---|---|---|
| K139 | La revisión de Fable de la v8. Espera que la rama de la v8 quede comprobada y que Wil fije el día de Fable. | El Constructor, después Wil (día) |
| K165 | Unida y confirmada por Revisión. Solo falta que Fable la vea. | Fable, dentro de K139 |

## 5. K156, el caché (1 de 36)

K156: subir el caché de app/sw.js con el commit que va justo antes de publicar la v8 (regla 3 del CLAUDE.md). Lo destraba el Constructor. La nota no dice más; la cola de Revisión la tiene en «sin aclarar» porque Revisión debería verla antes de publicar (lectura de Tablero).

## 6. El iPhone de Wil (4 de 36)

| Fila | Qué falta |
|---|---|
| P190 | Una sola pasada de Wil en el iPhone por las filas de la v8. Espera a Fable (K139). |
| P133 | Que Wil vea cómo se abren los objetos flotando de la bienvenida, en la pasada de P190. |
| P134 | Que Wil vea cómo aparecen las cosas en la bienvenida, en la pasada de P190. |
| P169 | Que Wil vea la regla 10 del marco del recorrido a 320 px, en la pasada de P190. |

Las destraba Wil, después de Fable.

## 7. Tarjetas y fecha (1 de 36)

| Fila | Qué falta | La destraba |
|---|---|---|
| P212 | Fijar la fecha de la beta y el corte de alcance. | Wil |

## Solo esperan la lista «después de la beta» (16 filas)

Lectura de Tablero. K191, K192, K194, K195, K196 y K197 todavía dicen «Espera: que el Constructor compruebe si ya está decidida»; la sección 5 las tiene como candidatas desde el 29 nov.

K076, K078, K101, K160, K162, K166, K174, K177, K189, K191, K192, K194, K195, K196, K197 y K201. La lista también tiene pedazos de K179, K165, K157, P208 y K116; esas filas ya cuentan en otro grupo o están hechas.

## No frenan la subida (15)

**No frenan (lectura de Tablero):**
- P188: GitHub Actions corre las pruebas en cada push.
- P191: que dos hilos trabajen a la vez. Es coordinación.
- P216: el barrido, el rápido contra el intermedio. La nota dice «Espera: la palabra de Wil, ahora o después de la beta». Si Wil dice «ahora», frena.
- P137: el logo y los cuatro íconos ya están en la punta 38c5c39a (v8/logo.cjs, 18 casos, 0 fallas, según el Constructor). Queda el aviso a Wil el día de la subida: hay que quitar la app de la pantalla de inicio y agregarla otra vez.
- K209 y K210: color.py y k5-extra, al día (punta 71978d7d); Revisión 2 después de K179. K212: el arnés de v782 al día (4c416f78), espera Revisión 2. No miden cifras.
- K218: los cinco detalles de la revisión de P139, arreglados en 81c0171c; espera la Revisión de siempre. No frena: legal.cjs ya agarra las tres frases (la directora).
- K217: los huecos de la prueba de K188 (la Revisión de siempre, después de K198). La prueba ya falla con el arreglo apagado.
- K205: lo que quedó sin cubrir de «De lo que me llega al mes»: «¿Pagaste todo?» y las paradas del principio (hilo de Kimi).
- K214, K215 y K216: k101, achtest de Ajustes y destello no miden nada (hilo de Kimi, tanda siguiente a la 13). No miden cifras.
- K222: los menores de la revisión de K179 manera 1. Según Revisión 2, el primero no se ve y el hueco de conv4 no frena.
- K184: la sonda49 del respaldo. Espera que se encienda el respaldo, que va después de la beta.


## Cuenta

- Frenan la subida: 6 + 10 + 11 + 1 + 2 + 1 + 4 + 1 = 36.
- Solo esperan la lista «después»: 16.
- No frenan: 15. Sin aclarar: 0.
- Total: 36 + 16 + 15 = 67.
