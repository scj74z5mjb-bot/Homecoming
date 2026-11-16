# Revisión de la matemática · PRO v7.70 · arreglos de pantalla (t70-c05 y t70-c06) · 21 oct 2026

Hilo Revisión. Esfuerzo xhigh. Solo leo: sin commits, sin push.
Rama `proto/v770`. Dos diffs, en un solo informe como pidió la directora:

- **A.** `git diff 0a2f2ed b8f651e`: 6 commits, 12 archivos (pedido de las 06:34Z).
- **B.** `git diff b8f651e 8cf3252`: 1 commit, 4 archivos (pedido de las 07:24Z).

Después de 8cf3252 la rama tiene 757effd, que solo cambia un renglón de `CLAUDE.md` (lo vi con `git show --stat`; no lo revisé más).
Informe escrito el 21 oct, 07:46Z (1:46 a. m. CR).

## Veredicto

**Nada bloquea. La cuenta no se mueve en ninguno de los dos.**

| # | Pregunta | Respuesta |
|---|---|---|
| A1 | ¿Las 19 líneas de la app de b8f651e tocan solo pantalla? | Sí. Mi modelo, los 48 fijos, R6 y mathcheck dan lo mismo que en 8c7d826. |
| A2 | ¿Qué cambian las 10 líneas del spec? ¿Se aparta alguna de lo que aprobó Wil? | 5 renglones. Ninguno se aparta. 70-Q1 y 70-Q24 quedan como Wil eligió. |
| A3 | ¿t70-c05 falla con 0a2f2ed y pasa con b8f651e, con las dos letras? | Sí, las dos cosas. |
| A4 | ¿Las pruebas de App agarran mis 6 mutantes C1? | Sí, cada uno en su caso. **La C1 de mi revisión del PRO construido queda cerrada.** |
| B1 | ¿8cf3252 mueve la cuenta? | No. Mi modelo, los 48 fijos, R6 y mathcheck dan lo mismo otra vez. |
| B2 | ¿Y si…? | El texto del resultado es idéntico antes y después en 5700 lecturas (300 estados × 19 entradas). Solo cambia la altura de los números. |
| B3 | ¿t70-c06 falla donde App dice? | Sí. Con b8f651e falla en inglés a 375 y 390, de día y de noche, con las dos letras, y en nada más. Con 8cf3252 pasa con las dos. |

Hay cinco notas abajo. Ninguna le pide algo a Wil ahora. La N3 conviene llevarla en la próxima tanda, con una foto.

## A · b8f651e (t70-c05)

### A1 · Las 19 líneas de la app

Son 7 renglones que salen y 12 que entran. Uso las líneas reales de b8f651e; la línea del arte es la 716.

| Línea | Qué cambia | ¿Toca una cuenta? |
|---|---|---|
| :553 | CSS. El aguinaldo va a lo ancho solo si queda solo en su fila. Con «Del 1 al 15», 2 × 2 (6q.4 10, cajitas 19 A). | No |
| :657 | CSS. Los 22 px de la «›» solo en `button.cajita`, las que la tienen. | No |
| :666 (nueva) | CSS. `#pxWkC{clear:both}`: el dibujo de la esquina no aprieta la primera fila de «Por semana» (N3, cajitas 15 A). | No |
| :1913–1918 | `fitPairs` cuenta los renglones de cada rótulo (`eyeLines`). Un rótulo con espacios y menos renglones que el de al lado se parte con `eyeWrap`. Es 70-Q24. | No |
| :2174 y :2219 | «Pegar lo del banco»: de `btn wide` a `btn soft wide` (70-Q19). | No |
| :2235 | Con el PRO, la frase del ✓ (`mn_o_hint`) debajo de «Gastaste {G}». Es 70-Q1. La clave ya existe en español y en inglés. | No |

No cambia ninguna función de la matemática. En b8f651e corrí:

| Prueba | Resultado |
|---|---|
| Mi modelo desde el spec, 1500 estados al azar | 0 diferencias. Los mismos conteos que en 8c7d826. El único movimiento de C6 es el estado 528: el ₡1 que ya está anotado. |
| Los 48 casos fijos | 48 de 48 pasan. |
| R6 | 386 estados, 0 distintos. |
| `mathcheck.py` | El mismo JSON que en 8c7d826 (240 escenarios, 0 diferencias). |

### A2 · Las 10 líneas del spec

| Línea (b8f651e) | Qué cambia | Lo que Wil eligió | ¿Se aparta? |
|---|---|---|---|
| 2968 · «Tu mes» con el PRO | La lista nombra la frase del ✓ debajo del total (10 A). | PRO-CAJ: «todo lo recomendado, salvo 2 B · 6 B · 8 B» (20 oct, 18:57:34Z), o sea 10 A. En la foto «Con todo lo recomendado» (todo-tu-mes-390), la frase está debajo de «Lo que te queda». | No |
| 3059 · 25 B | Explica «como C»: el rótulo corto también va en 2 renglones («Por / día»), cortado lo más tarde posible y sin hueco. | Q25 B de la tanda: las parejas sin rótulo corto van como C, «Los dos rótulos en 2 renglones». En la foto q25-c-dias-390, «Por / semana» va en 2 renglones. | No |
| 3069 · 70-Q1 | Corregido. Sin el PRO, 23 A pasa la frase al recorrido. Con el PRO, 10 A la deja debajo de «Lo que te queda». | Q10 (A) es de «Tu mes» con el PRO. Q23 (A) es de «Tu mes» sin el PRO. | No. La primera versión sí se apartaba (dejaba 10 A sin efecto). |
| 3086 · 70-Q19 | Corregido. «Pegar lo del banco» es `btn soft wide`, celeste. | Las fotos todo-tu-plata-390 y 16 A muestran el botón celeste. 6m.10: los botones no se cambian sin Wil. | No. La primera versión, azul, sí se apartaba. |
| 3091 · 70-Q24 | Corregido. El número queda a 10 px del texto («Por día» pasa de 31 a 10 px). | 25 B con 2 B, como C. | No (ver N2) |

### A3 · t70-c05 contra los dos commits

Cada corrida tarda unos 445 s (`SOLO=t70-c05 N=40`).

| Commit | Letra | rc | Qué cae |
|---|---|---|---|
| 0a2f2ed | contenedor | 1 | 52 claves. `a_ingreso` a 375, 390 y 440 (12). `b_porsemana` y `b_porsemana_hastael` de 320 a 440 (16 + 16). `b_porsemana_noalcanza` a 375 y 390 (8). En español e inglés, de día y de noche. |
| 0a2f2ed | angosta | 1 | 48 claves. Las mismas, salvo `b_porsemana_noalcanza`, que cae solo en español (4). |
| b8f651e | contenedor | 0 | Ninguna. |
| b8f651e | angosta | 0 | Ninguna. |

Con 0a2f2ed, `a_ingreso` no cae a 320. Es lo esperado: a 320 las cajitas van en columna (6m.2) y la regla vieja da la misma forma.

### A4 · Mis 6 mutantes C1 contra las pruebas de App

Usé mis textos de `hacer_mutantes70.py`, no la copia de App. Cada texto aparece una sola vez en b8f651e. La línea base pasa: t70-r07, r09, r10 y r10b dan rc 0.

| Mutante | Qué rompe | Prueba de App | Claves que caen | ¿Agarra su caso? |
|---|---|---|---|---|
| M17 | `d` desde la hora de ahora, sin medianoche | t70-r07 | `ok_ejemplo_20_15h` | Sí |
| M18b | «Hasta el día» al millar más cercano | t70-r07 | `ok_hasta_614600` | Sí |
| M52 | Barra de deudas también sin deudas con saldo | t70-r09 | `ok_sin_filas_llena` | Sí |
| M28c | y1 = ⌈yr ÷ 2⌉ | t70-r10 | `ok_yr_impar` | Sí |
| M41 | La hoja con «Pasá…» del plan | t70-r10b | `ok_dia15_hoja`, `ok_n2_10_450_hoja`, `ok_n2_10_520_hoja`, `ok_p3_1_hoja` | Sí |
| M42 | «desde el 16» en la primera | t70-r10b | las 4 de M41, más `ok_dia16_gasto_hoja` y `ok_n2_20_hoja` | Sí |

Los mutantes `c1m17` a `c1m42` del `mutantes.py` de App son iguales a mis textos (lo comparé con `ast`). Las pruebas nuevas solo agregan comprobaciones; no vi ninguna aflojada.

## B · 8cf3252 (t70-c06)

### B1 · Lo que cambia y la cuenta

App: 8 líneas (4 salen y 4 entran), solo en dos lugares:

| Línea (8cf3252) | Qué cambia | ¿Toca una cuenta? |
|---|---|---|
| :1913–1916 `fitPairs` | Borra también `paddingTop`. Si un rótulo sigue con menos renglones que el de al lado (una sola palabra), le pone arriba el relleno que falta. Así su texto baja al último renglón del otro y su número queda a 10 px. | No. Solo escribe estilos. |
| :3343 `shWhatIf` | Después de dibujar el resultado llama `fitPairs(wr)`. | No. `run()` calcula igual; la llamada va después de escribir el HTML. |

Spec: 4 líneas (2 salen y 2 entran). Cambia la última frase de 25 B y se agrega «Corregido otra vez» en 70-Q24.

En 8cf3252 volví a correr:

| Prueba | Resultado |
|---|---|
| Mi modelo, 1500 al azar | 0 diferencias. Mismos conteos y el mismo estado 528 que en b8f651e. |
| Los 48 fijos | 48 de 48 pasan. |
| R6 | 386 estados, 0 distintos. |
| `mathcheck.py` | El mismo JSON que en 8c7d826. |

### B2 · ¿Y si…?

`wi_compara.py` abre las dos versiones al mismo tiempo. Usa 300 estados al azar (los de mi modelo, con otra semilla), las cuatro opciones de ¿Y si…? y varios montos: 19 entradas por estado. En cada lectura compara el texto entero del resultado, la opción marcada, cuántas cajitas lleva y si va sin la caja de color.

| Medida | b8f651e | 8cf3252 |
|---|---|---|
| Lecturas | 5700 | 5700 |
| Lecturas con alguna diferencia entre las dos | 0 | 0 |
| Lecturas con cajitas | 3690 | 3690 |
| Filas de cajitas con los números a distinta altura (más de 1 px) | **821** | **0** |
| Errores de consola | 0 | 0 |

Corrí a 390 px. Las opciones de la muestra fueron 1239 «Pago extra», 2661 «Me suben el salario», 1500 «Me cae plata» y 300 «Pierdo el trabajo».
Las filas desparejas de b8f651e no eran solo en inglés. En español también: en «Me cae plata», «Tu ahorro cubre» al lado de «Sale de tus pagos», con los números a 21 px de distancia (ver N4).

### B3 · t70-c06 contra los dos commits

`SOLO=t70-c06 N=40`. La prueba es la de 8cf3252, corrida contra la app de cada commit.

| App | Letra | rc | Qué cae | Tiempo |
|---|---|---|---|---|
| b8f651e | contenedor | 1 | 8 claves: `gap` y `numeros` en inglés a 375 y 390, de día y de noche. «Spent» a 31 px de su número en «Por semana». En ¿Y si…?, «You finish sooner» y «Less interest» a 21 px de altura distinta (592,5 y 571,5 a 375; 767,5 y 746,5 a 390). | unos 440 s |
| b8f651e | angosta | 1 | Las mismas 8 claves. «Spent» a 32 px. | 438 s |
| 8cf3252 | contenedor | 0 | Ninguna. | 437 s |
| 8cf3252 | angosta | 0 | Ninguna. | 439 s |

En las cuatro corridas, los 4 controles `ok_control_*_una_palabra` dan verdadero: la pareja de «Spent» existe, así que la prueba sí prueba algo. Ninguna corrida tuvo errores de consola.
Falla exactamente donde App dice: inglés, 375 y 390, de día y de noche, con las dos letras. Español y los anchos 320 y 440 pasan en los dos commits.

### B4 · Mi medición de los rótulos de una palabra

`sonda_unapalabra.py` mide, con los datos de ejemplo y el PRO prendido, las parejas de cajitas de Tu plata, Hoy y 8 hojas, a 360, 375, 390 y 440 px, en español y en inglés. Anota los renglones de cada rótulo, la distancia de su texto al número y si los números de la fila quedan a la misma altura. La corrí antes de que llegara el pedido B.

| Commit | «Spent» al lado de «You have left today» (EN, «Por semana») | Números a distinta altura |
|---|---|---|
| 0a2f2ed (solo la letra del contenedor) | a 73 px de su número a 360 y 375, a 52 a 390 y a 31 a 440 | (no medido aquí) |
| b8f651e | a 31 px (32 con la letra angosta) a 360, 375 y 390 | (lo mide t70-c06) |
| 8cf3252 | a 10 px (11 con la angosta) a 360, 375 y 390 | ninguna fila, con las dos letras, ¿Y si…? incluida |

Con esto, el arreglo también vale a 360 px, el ancho que t70-c06 no mide.
En 8cf3252 ya no hay ningún hueco entre un rótulo y su número: todas las distancias son 10 u 11 px.

## Notas (ninguna bloquea)

**N1 · Con el PRO, la frase del ✓ sale dos veces.** Sale en «Tu mes» (10 A) y en el consejo «Tu mes» del recorrido (`ct_mn2_b`, 23 A), que es igual con o sin el PRO. Las dos cosas están aprobadas y la repetición es poca. No hace falta preguntarle a Wil.

**N2 · 12 px en 6m.2 y 10 px en 70-Q24.** Es la misma distancia medida de dos formas: 6m.2 mide desde la caja del rótulo y t70-c04 desde el final del texto. Con la segunda medida, las parejas de un renglón también dan 10 (`info_en390_25b`). Conviene que 70-Q24 lo diga en una frase («10 px del texto = los 12 de 6m.2»), para que nadie lo lea como un cambio de la pieza.

**N3 · La forma nueva de la palabra sola no la vio Wil.** En 8cf3252, «Spent» queda en 1 renglón, abajo, con el espacio libre arriba del rótulo. Cumple lo que Wil eligió: los números quedan a la misma altura y no hay hueco sobre el número. Pero es un dibujo que no estuvo en ninguna foto de la tanda (C muestra los dos rótulos en 2 renglones). Pasa solo en inglés, en «Por semana», de 360 a 390 px. Conviene ponerle una foto en la próxima tanda; no hace falta parar nada. Si a Wil no le gusta, la otra salida es un texto de dos palabras en inglés, y eso es texto nuevo que necesita su sí.

**N4 · 70-Q24 dice «en inglés» para ¿Y si…?, pero pasaba en los dos idiomas.** El arreglo cubre los dos (B2: 821 → 0). Conviene que el spec diga «en español y en inglés». Además t70-c06 solo mide ¿Y si…? con su primera opción y los datos de ejemplo. La caída de «Me cae plata» la agarra `wi_compara.py`, no t70-c06.

**N5 · A 360 px, en Hoy, en español: dos rótulos en 3 renglones.** «Tu deuda, en horas de trabajo» ya iba en 3 renglones en 0a2f2ed. Ahora «Hasta tu día de pago», a su lado, también va en 3 (C llevado a 3 renglones). Los números quedan parejos y a 10 px. Ninguna foto de la tanda es de 360 y el spec no dice nada de 3 renglones en Hoy. Lo anoto para Diseño; no es de la cuenta.

## Lo que corrí

Árboles hechos con `git archive` de 0a2f2ed, b8f651e y 8cf3252 (app, pruebas, servidor), en una carpeta temporal. Chromium de Playwright, zona America/Costa_Rica, 4 CPU. Las pruebas y salidas están en `/mnt/project-files/revision/v770-pruebas/pantallas/`:

| Archivo | Qué hace | Salida |
|---|---|---|
| `c05_corre.py` | A3 y A4: t70-c05 en los 2 commits × 2 letras, la línea base y los 6 mutantes | `salidas/c05_corre.json` |
| `wi_compara.py` | B2: ¿Y si…? antes y después | `salidas/wi_compara.json` |
| `sonda_unapalabra.py` | B4: las parejas con un rótulo de una palabra | `salidas/sonda_*.json` |
| t70-c06 de App | B3 | `salidas/c06_*.json` |
| t70-c04 de App sobre b8f651e | pasa (para N2) | `salidas/c04_b8f651e.json` |
| Mis pruebas de `v770-pruebas/construido/` | A1 y B1: `r70_cuenta.py` 1500, `r70_fijos.py`, `r70_r6.py` y `mathcheck.py` | `salidas/b8f651e/` y `salidas/8cf3252/` |

## Lo que no corrí

- La suite entera de App. Solo t70-c04, c05, c06, r07, r09, r10 y r10b.
- `v763/p16.py`, la prueba de la pieza que nombra 70-Q24.
- Los mutantes en 8cf3252. No hacía falta: 8cf3252 no toca ni las líneas de los mutantes ni sus pruebas.
- ¿Y si…? a otros anchos que 390 en `wi_compara.py`. La sonda lo mide de 360 a 440, pero solo con los datos de ejemplo.
- Nada en un iPhone real.

## Fuentes

| Fuente | Qué saqué | Cómo la evalúo |
|---|---|---|
| `git diff 0a2f2ed b8f651e` y `git diff b8f651e 8cf3252` en `proto/v770` | El código, el spec y las pruebas | Primaria. Es el código mismo. |
| Spec en b8f651e y 8cf3252, l. 2224 (6m.2), 2968, 3057 (23 A), 3059 (25 B), 3069 (70-Q1), 3086 (70-Q19), 3091 (70-Q24) | Las reglas y las correcciones | Primaria, pero la escribe App, el mismo que construye. Por eso la comparé con lo que Wil vio. |
| `docs/DECISIONES.md` en 5746596, l. 190 (PRO-CAJ) | La respuesta de Wil, con hora | Primaria. Es copia literal de su mensaje. |
| Página de la tanda de cajitas (https://claude.ai/artifact/FK1nbUKd3h1wHQnxPyVxHZ) y sus fotos todo-tu-mes-390, todo-tu-plata-390 y q25-c-dias-390 | Qué decía cada opción y qué mostraba cada foto cuando Wil eligió | Primaria para saber lo que Wil vio. La armó App, así que muestra lo que App había construido ese día. |
| Mi informe del PRO construido (`v770-revision-pro-construido-2026-10-21.md`) | C1 y los mutantes | Mío. Solo lo usé para saber qué faltaba cerrar. |

## Cómo llegué aquí

- Supuse que «la cuenta no cambia» se prueba corriendo, no leyendo. Por eso volví a correr el modelo, los fijos, R6 y mathcheck en los dos commits, aunque ningún diff toca funciones de la matemática.
- En ¿Y si…? comparé el texto entero y no solo los números de las cajitas. Así, un cambio en una frase con monto también saltaría.
- Para saber lo que Wil eligió pesé más las fotos y las opciones de la tanda que el texto del spec. El spec lo escribe App; las fotos son lo que Wil vio.
- Corrí mis mutantes con mis textos, no con la copia de App. Así una copia mal hecha no podía esconder un mutante que se escapa.
- La sonda encontró el caso de «Spent» antes de que llegara el pedido B. App lo encontró por su cuenta y lo arregló igual. Eso le da peso a los dos hallazgos, pero no prueba que no haya otro caso: la sonda solo mide los datos de ejemplo.
- Duda: no probé en un teléfono. `eyeWrap` y el relleno dependen de cómo la letra parte los renglones. Las dos letras del contenedor dan lo mismo, pero Safari en iOS puede partir distinto.
- Sesgo posible: reviso el trabajo de mi propio equipo, con el mismo spec. Lo compensé con las fotos de la tanda y con pruebas escritas desde la regla, no desde la pantalla.
