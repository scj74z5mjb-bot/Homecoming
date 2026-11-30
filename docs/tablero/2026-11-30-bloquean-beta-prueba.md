# Lo que falta para subir la v8 a beta-prueba · 30 nov 2026

Sale de `docs/PENDIENTES.md` en la rama claude/tablero, leído el 30 nov a las 16:40Z (10:40 a. m. CR). Para cada fila abierta, Tablero leyó la última «Espera:» y la última «La destraba:» de su nota. Siete filas no tienen «Espera:»: K076, K078, K128, P137, P188, P191 y P194; para esas, el grupo sale del resto de la nota.

Orden fijo (regla 4): Kimi sube → hilo Kimi comprueba git → Revisión revisa → Constructor une → galería entera → Fable → Wil prueba en iPhone → beta-prueba.

**Cuenta:** hay 64 filas abiertas (K207 y K208 se abrieron a las 11:39 a. m.; K202 quedó hecha y K206 se abrió a las 11:39 a. m.; K205 se abrió a las 11:36 a. m.; K167 quedó hecha a las 11:35 a. m.; K204 se abrió a las 10:43 a. m. y K128 quedó hecha a las 10:48 a. m.; P199, K200, K199 y P210 quedaron hechas a las 11:33 a. m.). 41 frenan la subida. Otras 16 solo esperan que Wil apruebe la lista «después de la beta» (archivo aparte: `2026-11-30-lista-despues-de-la-beta.md`). 6 no frenan la subida y 1 está sin aclarar. 41 + 16 + 6 + 1 = 64.

Qué fila «frena» es lectura de Tablero según la «Espera:» de cada nota, no una decisión de la directora.

## 0. Antes de Revisión: Kimi y el Constructor (6 de 41)

| Fila | Qué falta | La destraba |
|---|---|---|
| K063 | Que Kimi suba la tanda 13 (Wil se la pegó el 30 nov a las 10:02 a. m.) y que el hilo de Kimi la compruebe en git. Según la directora, frena la beta. | Kimi, después el hilo de Kimi |
| K179 | La matemática calza (Revisión 2, 29 de 29). Falta la manera 1 del hallazgo 1 (una deuda posible; la cubren 116-Q56 y la línea 7231), con el parche de mathcheck. | El Constructor, después Revisión 2 |
| K208 | Pruebas de las convenciones 7 («¿Ya pagaste?» no pregunta por d) y 4 (horas, historial y CSV) de K179. Lectura de Tablero: frena por K063. | El Constructor, después Revisión |
| P177 | Que el Constructor construya los tres textos de donar en privacidad.html y privacy.html. | El Constructor, después Revisión |
| P205 | Que el Constructor construya la caja de «No se pudo guardar» con sus dos textos. | El Constructor, después Revisión |
| P194 | La fecha al pie de la política (LEGAL_FECHA). Wil ya eligió «La del día que sale la beta»; la nota dice «Falta el commit y Revisión». | El Constructor, después Revisión |

## 1. Revisión revisa (13 de 41)

Esperan el informe de Revisión. K188 no es algo construido: es la otra mirada que pide la regla 12. K164 no nombra hilo en su nota; Tablero la pone en Revisión 2 por la cola nueva de la directora (30 nov 8:30 a. m.).

| Hilo | Filas | Cuántas |
|---|---|---|
| Revisión 2 | P196 (high, con el sí de Wil del 30 nov 10:02 a. m.), P176, P178, K164, P038, K136, K175 (high), K188 (la otra mirada de la regla 12) | 8 |
| Revisión de siempre | P119 (construida, 038527b0; la directora la da por cubierta por dos votos), P206 y P207 (faltan los textos), K203; después K198 (matemática de K134; gratis.py en xhigh con el sí de Wil del 30 nov 10:02 a. m.) | 5 |

Dos dependencias:
- P038 también espera que la directora decida sobre bu_fila.

## 2. La corrida de cierre (11 de 41)

Son K123, K147, K148, K149, K150, K151, K152, K153, K154, K155 y K157 (los bajos que no van a la lista «después»).

- La corrida se hace una sola vez, sobre la punta que ya tenga K179 construida y revisada.
- La destraba el Constructor, cuando K179 quede arreglada y revisada (K202 quedó hecha a las 11:39 a. m.).
- Después de la corrida, cada fila pasa por Revisión 2, por Wil si hay voto, y por Kimi si hay arreglo.

## 3. Galería entera (1 de 41)

K204 (la abre la directora el 30 nov a las 10:43 a. m.): fotos a 440 px, de día y de noche, de todas las hojas y estados; el revisor mira la galería entera (salvaguarda 4). Va después de la corrida de cierre y antes de Fable. La destraba el Constructor, después el revisor.

## 4. Fable (2 de 41)

| Fila | Qué falta | La destraba |
|---|---|---|
| K139 | La revisión de Fable de la v8. Espera que la rama de la v8 quede comprobada y que Wil fije el día de Fable. | El Constructor, después Wil (día) |
| K165 | Unida y confirmada por Revisión. Solo falta que Fable la vea. | Fable, dentro de K139 |

## 5. K156, el caché (1 de 41)

K156: subir el caché de app/sw.js con el commit que va justo antes de publicar la v8 (regla 3 del CLAUDE.md). Lo destraba el Constructor. La nota no dice más; la cola de Revisión la tiene en «sin aclarar» porque Revisión debería verla antes de publicar (lectura de Tablero).

## 6. El iPhone de Wil (4 de 41)

| Fila | Qué falta |
|---|---|
| P190 | Una sola pasada de Wil en el iPhone por las filas de la v8. Espera a Fable (K139). |
| P133 | Que Wil vea cómo se abren los objetos flotando de la bienvenida, en la pasada de P190. |
| P134 | Que Wil vea cómo aparecen las cosas en la bienvenida, en la pasada de P190. |
| P169 | Que Wil vea la regla 10 del marco del recorrido a 320 px, en la pasada de P190. |

Las destraba Wil, después de Fable.

## 7. Tarjetas y fecha (3 de 41)

| Fila | Qué falta | La destraba |
|---|---|---|
| P139 | Una tarjeta sobre la política, que habla de un respaldo que la beta no ofrece. Espera antes las frases y la propuesta del Constructor. | El Constructor, la directora, después Wil |
| P212 | Fijar la fecha de la beta y el corte de alcance. | Wil |
| K207 | K179, hallazgo 1 con dos o más deudas posibles y sin respuesta: el paso 2 dice «pagás todas tus deudas de una vez» con la cuenta vieja. Clase (a), ninguna regla lo cubre. | La directora (tarjeta), después Wil |

## Solo esperan la lista «después de la beta» (16 filas)

Lectura de Tablero. K191, K192, K194, K195, K196 y K197 todavía dicen «Espera: que el Constructor compruebe si ya está decidida»; la sección 5 las tiene como candidatas desde el 29 nov.

K076, K078, K101, K160, K162, K166, K174, K177, K189, K191, K192, K194, K195, K196, K197 y K201. La lista también tiene pedazos de K179, K165, K157, P208 y K116; esas filas ya cuentan en otro grupo o están hechas.

## No frenan la subida (6) y sin aclarar (1)

**No frenan (lectura de Tablero):**
- P188: GitHub Actions corre las pruebas en cada push.
- P191: que dos hilos trabajen a la vez. Es coordinación.
- P216: el barrido, el rápido contra el intermedio. La nota dice «Espera: la palabra de Wil, ahora o después de la beta». Si Wil dice «ahora», frena.
- P137: el logo y los cuatro íconos ya están en la punta 38c5c39a (v8/logo.cjs, 18 casos, 0 fallas, según el Constructor). Queda el aviso a Wil el día de la subida: hay que quitar la app de la pantalla de inicio y agregarla otra vez.
- K205: la prueba del camino «De lo que me llega al mes» del pago extra (hilo de Kimi, tanda siguiente). Lectura de Tablero: pago-del-mes.cjs ya nombra ese camino y pasó 1604 de 1604 hoy; no está comprobado que pueda fallar en ese camino.
- K184: la sonda49 del respaldo. Espera que se encienda el respaldo, que va después de la beta.


**Sin aclarar:**
- K206: pruebas/v7702test.py da 0 de 13 en la punta (#yrSee no aparece en 10 s); ya fallaba antes de K179. Espera que el Constructor diga si es vieja y si frena.

## Cuenta

- Frenan la subida: 6 + 13 + 11 + 1 + 2 + 1 + 4 + 3 = 41.
- Solo esperan la lista «después»: 16.
- No frenan: 6. Sin aclarar: 1 (K206).
- Total: 41 + 16 + 6 + 1 = 64.
