# Lo que falta para subir la v8 a beta-prueba · 30 nov 2026

Sale de `docs/PENDIENTES.md` en la rama claude/tablero, leído el 30 nov a las 16:40Z (10:40 a. m. CR). Para cada fila abierta, Tablero leyó la última «Espera:» y la última «La destraba:» de su nota. Siete filas no tienen «Espera:»: K076, K078, K128, P137, P188, P191 y P194; para esas, el grupo sale del resto de la nota.

Orden fijo (regla 4): Kimi sube → hilo Kimi comprueba git → Revisión revisa → Constructor une → galería entera → Fable → Wil prueba en iPhone → beta-prueba.

**Cuenta:** hay 54 filas abiertas (K235 pasó a frenar a las 3:52 p. m., decisión de la directora por K063; K206 quedó hecha a las 3:51 p. m. y se abrió K235, que no frena; P177 quedó hecha a las 3:38 p. m. y se abrió K234, que no frena; K203 quedó hecha a las 3:33 p. m.; K229 se construyó a las 3:23 p. m. y espera tres toques de Wil; se abrió K233, que frena la corrida; K211 quedó hecha a las 3:17 p. m. y se abrió K232, que no frena; K213 quedó hecha a las 3:14 p. m. y se abrió K231, que no frena; Wil pidió arreglar K228 antes de la beta a las 3:12 p. m.; Wil votó K229 a las 3:10 p. m.; K230 se abrió a las 3:11 p. m.; P177 y P205 resultaron construidas a las 3:07 p. m.; K228 y K229 pasaron a tarjeta de Wil a las 3:03 p. m.; K221 quedó hecha a las 3:00 p. m.; K227 quedó hecha a las 2:59 p. m.; K191, K192, K196 y K197 pasaron a después de la beta a las 2:52 p. m., con el voto de Wil; K228 y K229 se abrieron a las 2:43 p. m.; K191, K192, K196 y K197 pasaron a la tarjeta de Wil; K220 quedó hecha y K227 se abrió a las 2:43 p. m.; K218 quedó hecha a las 2:33 p. m.; K198 quedó hecha y K226 se abrió a las 2:29 p. m.; K223, K224 y K225 se abrieron a las 2:22 p. m., con la comprobación de la tanda 13; a las 2:19 p. m. Wil aprobó la lista «después de la beta» menos cuatro, y 12 filas pasaron a después; votó también que la beta no espera la tanda 13, así que K063 ya no frena; K179 y K208 quedaron hechas y K222 se abrió a las 2:20 p. m.; K221 se abrió a la 1:42 p. m.; Wil votó K207 a la 1:27 p. m.; K219 quedó hecha y K220 se abrió a la 1:16 p. m.; K219 se abrió a las 12:55 p. m.; K218 se abrió a las 12:30 p. m.; P139 quedó hecha a las 12:30 p. m.; K188 quedó hecha, K217 se abrió y K205 se reabrió en parte a las 12:25 p. m.; K205 quedó hecha a las 12:24 p. m.; K136 quedó hecha y se abrieron K209 a K216 a las 12:15 p. m.; P176, P178, K164 y P038 quedaron hechas a las 12:14 p. m.; P119 quedó hecha a las 11:53 a. m.; K207 y K208 se abrieron a las 11:39 a. m.; K202 quedó hecha y K206 se abrió a las 11:39 a. m.; K205 se abrió a las 11:36 a. m.; K167 quedó hecha a las 11:35 a. m.; K204 se abrió a las 10:43 a. m. y K128 quedó hecha a las 10:48 a. m.; P199, K200, K199 y P210 quedaron hechas a las 11:33 a. m.). 35 frenan la subida y 19 no frenan. 35 + 19 = 54.

Qué fila «frena» es lectura de Tablero según la «Espera:» de cada nota, no una decisión de la directora.

## 0. Antes de Revisión: el Constructor (5 de 32)

| Fila | Qué falta | La destraba |
|---|---|---|
| K229 | La frase de la planilla que votó Wil a las 3:10 p. m.: «Si te rebajan un préstamo de la planilla, sumalo aquí y anotalo como deuda.». Construida a las 3:23 p. m. (b8f33dcb; planilla.cjs 152 de 152). Wil votó las tres tarjetas a las 3:37 p. m. (según la directora): sale en la bienvenida, sale siempre, y en inglés con «paycheck». Frena la corrida. | El Constructor ajusta, después Revisión |
| K233 | Las pruebas viejas de la corrida del 29 nov, la lista entera (constructor/2026-11-30-pruebas-viejas.md, 35 filas; 22 sin arreglo, con las cuatro de hoy). El plan v3 las espera rojas, así que la corrida no cerraría. Puede salir una espera a Wil por las «VIEJA por clave». Frena la corrida. | El Constructor, después Revisión |
| K228 | Pólizas al comparar órdenes: Wil pidió arreglarlo antes de la beta, en high o medium (3:12 p. m.). El Constructor trajo las frases a las 3:30 p. m. (regla única «de intereses y pólizas» en 31 frases); Wil votó «Sí, «de intereses y pólizas»» a las 3:36 p. m. (según la directora); antes, el Constructor subió el spec 6v8.112 (81040b1d) y la prueba k228.py, que falla a propósito hasta construir; después se construye. Frena la corrida, detrás de K229. | El Constructor construye en high, después Revisión 2 en high con referencia aparte |
| K235 | La cajita «Apartá al mes» de la hoja «Gastos del año» no la mide ninguna prueba (hueco de K206). Frena por la nota de K063, «Las cifras sin prueba se cubren antes de abrir la puerta»: decisión de la directora, 3:52 p. m.; Wil la puede revertir. | El Constructor, después Revisión |
| P194 | La fecha al pie de la política (LEGAL_FECHA). Wil ya eligió «La del día que sale la beta»; la nota dice «Falta el commit y Revisión». | El Constructor, después Revisión |

## 1. Revisión revisa (7 de 32)

Esperan el informe de Revisión. K188 no es algo construido: es la otra mirada que pide la regla 12. K164 no nombra hilo en su nota; Tablero la pone en Revisión 2 por la cola nueva de la directora (30 nov 8:30 a. m.).

| Hilo | Filas | Cuántas |
|---|---|---|
| Revisión 2 | K207 («No avisar hasta saber» y owedAll, punta ccc89828; referencia aparte y xhigh; va antes de la corrida), P196 (high, con el sí de Wil del 30 nov 10:02 a. m.), K175 (matemática; K179 ya quedó revisada) | 3 |
| Revisión 3 (hilo nuevo, la directora, 2:55 p. m.) | En high y en este orden: P206 y P207 (los textos). K206 quedó hecha a las 3:51 p. m. K213 quedó hecha a las 3:14 p. m., K211 a las 3:17 p. m. y K203 a las 3:33 p. m. | 2 |
| Revisión de siempre | P205 (la caja de «No se pudo guardar», 321ceefe). P177 quedó hecha a las 3:38 p. m. Las dos ya estaban construidas; la fila estaba vieja (el Constructor, 3:01 p. m.). Con P205 va K230, el arreglo de descargaaviso.cjs (bf8201f4). Van antes de lo que no frena. | 2 |

Dos dependencias:

## 2. La corrida de cierre (11 de 32)

Son K123, K147, K148, K149, K150, K151, K152, K153, K154, K155 y K157 (los bajos que no van a la lista «después»).

- La corrida se hace una sola vez, sobre la punta que ya tenga K179 construida y revisada.
- Preparada y sin correr (Constructor, 30 nov 12:55 p. m.): /mnt/project-files/constructor/2026-11-30-corrida-de-cierre/. Arranca con un SHA cuando la directora diga. Antes: K207 revisada por Revisión 2 (construida a las 2:28 p. m.) P205 revisada (ya estaba construida, en 321ceefe; P177 quedó hecha a las 3:38 p. m.), K230 revisada (bf8201f4), K229 construida y revisada (la frase de la planilla, votada a las 3:10 p. m.; construida a las 3:23 p. m.; Wil votó sus tres tarjetas a las 3:37 p. m.), K233 arreglada y revisada (las pruebas viejas del 29 nov, la lista entera), K235 arreglada y revisada (la cajita de la hoja «Gastos del año»), y detrás K228 construida y revisada en high (pólizas al comparar órdenes, votada a las 3:12 p. m.). K179 manera 1, P139, K218, K220 (el plan, confirmado por Revisión 2 a las 2:43 p. m.) K227 (el WebKit, confirmado a las 2:59 p. m.) y K221 (gratis.py 11 de 11, a las 3:00 p. m.) ya quedaron hechas. La tanda 13 ya no hace falta: Wil votó «No espera» a las 2:19 p. m. (según la directora), y la tanda entra en la versión siguiente a la beta. Tarda de 8 a 10 h. Desde la 1:00 p. m. suma un paso 5, rev761 con N=60 (las 8 sondas que tocó la tanda 12), a pedido de la directora (12:51 p. m.).
- La destraba el Constructor, cuando K179 quede arreglada y revisada (K202 quedó hecha a las 11:39 a. m.).
- Después de la corrida, cada fila pasa por Revisión 2, por Wil si hay voto, y por Kimi si hay arreglo.

## 3. Galería entera (1 de 32)

K204 (la abre la directora el 30 nov a las 10:43 a. m.): fotos a 440 px, de día y de noche, de todas las hojas y estados; el revisor mira la galería entera (salvaguarda 4). Va después de la corrida de cierre y antes de Fable. La destraba el Constructor, después el revisor.

## 4. Fable (2 de 32)

| Fila | Qué falta | La destraba |
|---|---|---|
| K139 | La revisión de Fable de la v8. Espera que la rama de la v8 quede comprobada y que Wil fije el día de Fable. | El Constructor, después Wil (día) |
| K165 | Unida y confirmada por Revisión. Solo falta que Fable la vea. | Fable, dentro de K139 |

## 5. K156, el caché (1 de 32)

K156: subir el caché de app/sw.js con el commit que va justo antes de publicar la v8 (regla 3 del CLAUDE.md). Lo destraba el Constructor. La nota no dice más; la cola de Revisión la tiene en «sin aclarar» porque Revisión debería verla antes de publicar (lectura de Tablero).

## 6. El iPhone de Wil (4 de 32)

| Fila | Qué falta |
|---|---|
| P190 | Una sola pasada de Wil en el iPhone por las filas de la v8. Espera a Fable (K139). |
| P133 | Que Wil vea cómo se abren los objetos flotando de la bienvenida, en la pasada de P190. |
| P134 | Que Wil vea cómo aparecen las cosas en la bienvenida, en la pasada de P190. |
| P169 | Que Wil vea la regla 10 del marco del recorrido a 320 px, en la pasada de P190. |

Las destraba Wil, después de Fable.

## 7. Tarjetas y fecha (1 de 32)

| Fila | Qué falta | La destraba |
|---|---|---|
| P212 | Fijar la fecha de la beta y el corte de alcance. | Wil |

## La lista «después de la beta» ya tiene el voto de Wil

Wil tocó «Apruebo menos esas cuatro» a las 2:19 p. m. (según la directora; la tarjeta es cmsg_0133ZathTTJuAGqCPyYETvPGDDnFMQw9R8zKHDXDMjqq3d). 12 filas pasaron a después de la beta: K076, K078, K101, K160, K162, K166, K174, K177, K189, K194, K195 y K201. Los otros 13 pedazos de la lista también pasaron; son de filas que cuentan en otro grupo o que ya están hechas. K191, K192, K196 y K197 siguen abiertas, en la sección 1.

## No frenan la subida (22)

**No frenan (lectura de Tablero):**
- P188: GitHub Actions corre las pruebas en cada push.
- P191: que dos hilos trabajen a la vez. Es coordinación.
- P216: el barrido, el rápido contra el intermedio. La nota dice «Espera: la palabra de Wil, ahora o después de la beta». Si Wil dice «ahora», frena.
- P137: el logo y los cuatro íconos ya están en la punta 38c5c39a (v8/logo.cjs, 18 casos, 0 fallas, según el Constructor). Queda el aviso a Wil el día de la subida: hay que quitar la app de la pantalla de inicio y agregarla otra vez.
- K209 y K210: color.py y k5-extra, al día (punta 71978d7d); Revisión 2 después de K179. K212: el arnés de v782 al día (4c416f78), espera Revisión 2. No miden cifras.
- K217: los huecos de la prueba de K188 (la Revisión de siempre; K198 ya quedó hecha). La prueba ya falla con el arreglo apagado.
- K205: lo que quedó sin cubrir de «De lo que me llega al mes»: «¿Pagaste todo?» y las paradas del principio (hilo de Kimi).
- K214, K215 y K216: k101, achtest de Ajustes y destello no miden nada (hilo de Kimi, tanda siguiente a la 13). No miden cifras.
- K222: los menores de la revisión de K179 manera 1. Según Revisión 2, el primero no se ve y el hueco de conv4 no frena.
- K063: la tanda 13 de Kimi. Wil votó «No espera» (2:19 p. m., según la directora): entra en la versión siguiente a la beta. El hilo de Kimi la comprueba igual.
- K223, K224 y K225: de la comprobación de la tanda 13 (/mnt/project-files/kimi/tanda13-comprobacion-0-A.md). K223 es v782 con los logros encendidos; Revisión la ve al final de su cola. K224 son los hallazgos chicos y van a la tanda siguiente de Kimi. K225 es v7602, 53 px contra 48, y la decide el Constructor. No frenan porque la tanda entra después de la beta.
- K234: detalles de P177 para el Constructor (donar.cjs no abre la política; legal.cjs y privacy-en.cjs comparan contra referencias del mismo commit; politica-beta.md sin «Donar.»). No frena (la directora); va después de la corrida.
- K232: huecos de prueba de K211 para el Constructor (las 15 claves del aviso que midan peso y borde; `justo` a saldo + ₡0,51 que mire lo guardado, el aviso y la cajita). No frena (la directora); va después de la corrida.
- K231: cuatro detalles de K213 para el Constructor (sin nowrap en la capa; t14 no pide alineación ni un solo renglón; la hora en spec 6v8.110; las dos letras dan lo mismo). No frena (la directora); va después de la corrida.
- K226: t70-c01 y mutantes.py de v770 (de la revisión high de K198). No frena: mutantes.py no está en las listas de la corrida de cierre (lectura de Tablero). Hecha en fed152d3; espera a la Revisión de siempre, al final de su cola.
- K184: la sonda49 del respaldo. Espera que se encienda el respaldo, que va después de la beta.


## Cuenta

- Frenan la subida: 5 + 7 + 11 + 1 + 2 + 1 + 4 + 1 = 32.
- No frenan: 22. Sin aclarar: 0.
- Total: 32 + 22 = 54.
