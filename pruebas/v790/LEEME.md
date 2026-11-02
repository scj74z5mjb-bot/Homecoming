# Prueba independiente de la v7.90 (spec 6ah, arreglos de la ronda P059)

La escribió un agente que no construye la v7.90 (regla 12), desde el texto de `## 6ah, v7.90` de `docs/HOMECOMING-v7-SPEC.md` y las líneas que cita («Gestos», 6e8 «Volver a donde estabas», 6l M con P8 b, 6q.2 R2 y R11, 6u.2 B1 y 80-Q3/80-Q9, nota a7 de la v7.50), sin leer el código que 6ah arregla. De `app/index.html` solo se buscaron ids, `data-action` y funciones de entrada (`shBgGroup`, `shBgSplit`, `shHand`, `shEss`, `shDebt`, `shPay`, `wizOpen`, `closeSheet`, `render`, `isDark`, `I18N`). Para reproducir se miraron los guiones de quienes encontraron los errores (`/mnt/project-files/revision/p059/b-hojas-scripts/` y `d-datos-scripts/`), que son referencia, no la prueba.

```
export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
cd pruebas && python v790/arreglos.py ../app                  # todo (unos 10 min)
SOLO=b1 python v790/arreglos.py ../app                         # un caso; SOLO=b3,d4 varios
FONTCONFIG_FILE=$PWD/letra-angosta.conf python v790/arreglos.py ../app   # con la letra angosta (b1, b2 y b4 miden posiciones)
V789=<carpeta>/app                                             # la v7.89 congelada para d2 (si no, sale de `git archive 7e6aba4d app`)
pruebas/v790/mutantes.sh [carpeta]                             # mutantes: cada uno tiene que hacer fallar su caso
MAQUETA=1 pruebas/v790/mutantes.sh ../app                      # lo mismo sobre la v7.89 + maqueta.js (una v7.90 de mentira)
```

Cada caso imprime un JSON con `ok_*` (tienen que ser verdaderos), `info_*` (lo que se vio cuando algo falla, o datos) y `errores` (consola y página: tiene que estar vacío); al final un resumen y `assert`. **Los `ok_control_*` pasan con la v7.89 y con la v7.90**: muestran que la prueba llega a donde dice y mide lo que dice. Los demás `ok_*` son el arreglo: fallan con la v7.89. El resumen dice, por caso, `arreglo: pasa|falla` y `controles: pasan|fallan`.

Reloj fijo: miércoles 28 oct 2026, 10:00 en Costa Rica (`RELOJ` de `pruebas/v780/_v780.py`). Estado: salario ₡1,150,000, lo básico ₡800,000 repartido como la maqueta A de 6u.6 (Casa ₡300,000, Comida 250,000, Pasajes 100,000, Familia 60,000, Gustitos 90,000), PRO prendido, día de pago 24, una tarjeta «Tarjeta BAC». Reducir movimiento (las hojas no se animan: se mide dónde quedan). Toques de verdad: Chromium con `hasTouch` e `isMobile` y CDP `Input.dispatchTouchEvent`, con uno o dos dedos. Pegar de verdad: el texto en el portapapeles y Ctrl+V (evento `paste`).

## Casos

| Caso | Punto de 6ah | Qué mide (el arreglo) | Controles (pasan con las dos versiones) |
|---|---|---|---|
| b1 | B1 | «Pegar lo del banco» con un aviso largo pegado (el cuadro queda abajo, con texto escondido arriba). Un dedo empieza dentro del cuadro y baja 130 px: la hoja no se cierra, no se mueve mientras el dedo está abajo (≤ 3 px), el texto pegado sigue entero y el cuadro se desliza (su `scrollTop` baja 20 px o más). A 440×956 y 320×568. | El cuadro sí puede subir; es una hoja de abajo (no pantalla completa); con un texto corto el mismo gesto (200 px) cierra la hoja; con el texto largo y el cuadro arriba del todo, cierra; empezando en el título (fuera del cuadro), cierra; y el método: con nada encima, un dedo de CDP desliza un cuadro de texto de verdad. |
| b2 | B2 | En «Ya pagué», la hoja de Casa (con «¿Cuánto gastaste?» escrito) y «Lo básico»: (a) pellizco (un dedo baja 120 px, el otro sube 120), (b) dos dedos que bajan juntos 160 px, (c) un dedo baja 40 px, entra el segundo y los dos bajan 120 más. La hoja no se cierra y no se arrastra con los dos dedos abajo (≤ 3 px; en (c), desde que entra el segundo dedo); en Casa lo escrito se queda. A 440×956 y 320×568. | Es una hoja de abajo; un dedo que baja 200 px la cierra («Gestos»). |
| b3 | B3 | Tu plata › Casa › escribir 15000 en «¿Cuánto gastaste?» › abrir encima un gasto de «Lo último» (o «Ver los 3 gastos») › volver con «Listo», con atrás del navegador, arrastrando la hoja hacia abajo, desde la lista con atrás, con «Quitar» y «Sí», o cambiando el grupo del gasto y «Listo». Al volver el campo dice «15,000». 440×956 en español, 320×568 en inglés. | Encima hay otra hoja (sin el campo); se vuelve a Casa; el número de arriba se pone al día («Te quedan ₡221,000» antes; ₡241,000 después de quitar el de ₡20,000; ₡230,000 después de pasar el de ₡9,000 a Comida); y «Cuánto va a cada grupo» › color › «Listo» conserva un monto escrito (ya pasaba). |
| b4 | B4 | «Cuánto va a cada grupo» bajada hasta el fondo › círculo de Gustitos › un color › «Listo» (o atrás del navegador). Durante 1,35 s después de volver (450, 850 y 1350 ms): el `scrollTop` de la hoja y la posición del círculo de Gustitos no cambian más de 2 px; la página (`scrollY`, `visualViewport.offsetTop`) no se mueve; el foco queda en el círculo de Gustitos. A 320×568, 440×560 (alto con teclado) y 440×956. | Al abrir la pantalla por primera vez el foco va al primer campo (`bgA_casa`); el color se abre; se vuelve al reparto. |
| b5 | B5 | Tema de la app «Automático» (`S.theme = 'auto'`). Armá tu plan, paso de las deudas, nombre y saldo escritos sin guardar; el teléfono pasa de claro a oscuro (y, aparte, de oscuro a claro): nombre y saldo se quedan. También en una hoja: Casa con «¿Cuánto gastaste?» escrito y el formulario de la deuda con nombre y saldo cambiados (estas dos ya se cumplían en la v7.89; quedan para que el arreglo no las rompa). A 440×956 y 320×568. | El tema cambió de verdad (`isDark()`); se sigue en el mismo paso; con el botón de tema del encabezado lo escrito se queda. |
| d1 | D1 | Pegar «₡350.000.», «350.000.», «350.000,», «₡12.500,00.» y «₡12.500.» en 6 campos de monto (Lo básico, «Anotar a mano», Casa, saldo de una deuda, «Ya pagué», el campo de Casa en «Cuánto va a cada grupo»): el campo muestra ₡350,000 o ₡12,500, y donde hay botón, se guarda eso (`S.essentials`, el gasto, `S.debts[0].balance`). | «₡350.000» y «₡12.500,00» sin punto al final; «350.000.» escrito con el teclado en Lo básico y en «Anotar a mano» (ya daba 350,000). |
| d2 | D2 | Pegar «CRC 12.500,00», «12.500,00 colones», «Total: 12.500,00», «CRC 12 500,00» y «CRC 350.000,00» en los mismos 6 campos: ₡12,500 (o ₡350,000), en el campo y guardado. | «₡12.500,00», «12.500,00», «  12.500,00  » y «₡ 12.500,00» (ya se leían bien); con dos números («12.500 y 3.000», «Total: 12.500,00 CRC 3.000,00») el campo y lo guardado son iguales a los de la v7.89 congelada («queda como hoy»). |
| d3 | D3 | «Pegar lo del banco» con espacio fino (U+2009) entre los miles: «Compra ₡12 500 en SODA LA ESQUINA», «Compra en SODA ₡12 500» y «Compra CRC 1 250 000,00 en FERRETERIA» dan ₡12,500, ₡12,500 y ₡1,250,000 (el gasto y su hoja); el comercio, SODA LA ESQUINA y FERRETERIA. | Lo mismo con espacio, espacio duro (U+00A0) y U+202F, y que el cuadro recibió el texto tal cual. |
| d4 | D4 | Restaurar un archivo con OTRO (`a1`), PRIMERO (`dup`, ₡1,111) y SEGUNDO (`dup`, ₡2,222) en «Otros»: los ids quedan distintos, SEGUNDO recibe uno nuevo; en la lista de «Otros», tocar SEGUNDO abre SEGUNDO (₡2,222), la pregunta es «¿Quitar este gasto de ₡2,222?» (`I18N` en ES y EN) y «Sí» deja OTRO y PRIMERO, en `S` y en localStorage. ES y EN. | El archivo entra; entran los tres; PRIMERO y OTRO guardan su id; con ids distintos (`u1`, `u2`) todo eso ya pasaba. |
| d5 | D5 | En «Cuánto va a cada grupo», escribir como nombre U+2060 (Casa), U+3164 (Pasajes) y U+2060 U+3164 U+200B (Familia) y guardar: el nombre queda vacío en `S.pro.grp` y la cajita dice el de fábrica (`I18N`: «Casa», «Pasajes o gasolina», «Familia y salud» / «Home», …). Lo mismo desde un archivo. En deudas, un nombre U+2060, U+3164 o la mezcla se guarda igual que un nombre vacío («Nueva deuda» / «New debt»). 440×956 en español y 320×568 en inglés (deudas a 440, ES y EN). | Que los invisibles sí se escribieron en el campo; U+200B solo (Comida y deuda) ya quedaba vacío; un nombre vacío desde el archivo da el de fábrica; una deuda sin nombre ya recibía uno. |

## Con la v7.89 (`proto/v790` @ 637de9cf, app de 7e6aba4d, caché `homecoming-v7.89`)

Salida completa: `salida-v789.jsonl` (2 nov, Chromium 1243, letra Inter del contenedor; unos 10 min). **Los 10 casos fallan por el arreglo, en los 10 los controles pasan y no hay errores de consola ni excepciones.** Lo que se vio con la v7.89, por caso:

| Caso | Falla con la v7.89 | Lo que se vio |
|---|---|---|
| b1 | sí | a 440 y 320 la hoja baja 130 px con el dedo y se cierra; el texto pegado se pierde; el cuadro no se desliza |
| b2 | sí | en las 3 hojas y los 2 anchos, pellizco, dos dedos y segundo dedo a mitad cierran la hoja; en Casa se pierde «15,000» |
| b3 | sí | en los 6 caminos y los 2 anchos el campo vuelve vacío; el número de arriba sí se pone al día (control) |
| b4 | sí | a 320×568 y 440×560 la pantalla salta de 284 (266) a 0 y Gustitos baja de 386 a 670; en los 3 tamaños el foco queda en `bgA_casa` |
| b5 | sí | Armá tu plan: nombre y saldo vacíos al pasar a oscuro y a claro; con el botón del encabezado se quedan (control). En las hojas (Casa, deuda) ya se quedaban |
| d1 | sí | en los 6 campos «₡350.000.» → «350.00» (se guarda 350); «₡12.500.» → «12.50» (se guarda 13 en los gastos y 12.5 en Lo básico y el saldo) |
| d2 | sí | «CRC 12.500,00», «12.500,00 colones», «Total: 12.500,00» → se guarda 13 (gastos) o 12.5 (Lo básico, saldo); «CRC 12 500,00» → 1,250,000; «CRC 350.000,00» → 350 |
| d3 | sí | con U+2009: ₡12, ₡12 y ₡1; con espacio, espacio duro y U+202F, bien (control) |
| d4 | sí | los dos quedan con `dup`; tocar SEGUNDO abre PRIMERO, pregunta por ₡1,111 y «Sí» borra los dos |
| d5 | sí | U+2060 y U+3164 se guardan y la cajita sale sin nombre (por escrito y por archivo); en deudas también se guardan |

Lo que ya se cumplía en la v7.89 dentro de un caso y quedó como comprobación del arreglo (no tiene que romperse): b5 en las hojas.

## Supuestos (comprobados en Chromium; nada en iPhone)

1. **«Automático» es `S.theme = 'auto'`** (lo que usó el revisor B y lo que la app acepta: `isDark()` sigue al teléfono, comprobado por el control de b5).
2. **Los toques de CDP hacen lo que hace un dedo:** el navegador desliza lo que se desliza (control `metodo_cdp_desliza_un_cuadro` de b1) y la app recibe `touchstart/move/end` con `touches` de uno o dos dedos. No comprobado en Safari: el orden de los dedos en `touches` y si Safari deja empezar el zoom.
3. **«Un arrastre largo» es 200 px** en los controles (la v7.89 cierra pasados los 90 px; el spec no da número).
4. **«No se mueve»** es ≤ 3 px de la hoja (`#sheet`, `getBoundingClientRect().top`) leído con los dedos abajo, a la mitad y al final del gesto.
5. **Pegar** es Ctrl+V con el portapapeles de Chromium (evento `paste`, `insertFromPaste`). El menú «Pegar» de iOS no se comprobó.
6. **«Queda como hoy» (D2)** se compara contra la v7.89 congelada (`git archive 7e6aba4d app`, o `V789`), no contra lo que la prueba cree. Si no hay forma de tenerla, falla `ok_control_v789_disponible`.
7. **Los nombres de fábrica** salen del diccionario de la app que se prueba (`g_casa`, `pf_g_com`, `pf_g_pas`, `g_familia`, `pf_g_gus`), y la cajita «empieza con» ese nombre (después vienen los montos).
8. **Los campos de nombre de «Cuánto va a cada grupo»** son `#bgN_<grupo>` (los que no tienen `data-amt`, 80-Q9).

## Cómo leí lo que el spec no dice del todo (avisado a quien pidió la prueba)

- **A1 · B2, el segundo dedo a mitad del arrastre.** «Con dos dedos o más en la pantalla, la hoja no se arrastra ni se cierra»: lo leí como que desde que entra el segundo dedo la hoja no baja más y, al soltar, no se cierra (puede volver a su lugar). Lo que pasó con un solo dedo antes (40 px) no se mide.
- **A2 · B1, «lo desliza a él».** Se mide que el `scrollTop` del cuadro baja. Si la v7.90 arreglara B1 haciendo que el cuadro crezca sin deslizarse por dentro, b1 falla (`control_…_cuadro_puede_subir`): eso cambia el diseño y no es lo que dice B1.
- **A3 · B3 y «Pegar lo del banco» sin monto.** B3 dice que al volver, los campos de la hoja de abajo traen lo escrito; 6u.8 c2 dice que al cerrar «Anotar a mano» «se vuelve al cuadro para probar otra vez», que se puede leer como cuadro vacío (el revisor B lo marcó dudoso). **No lo puse como `ok_`, solo `info_pegar_sin_monto`** (con la v7.89 el cuadro vuelve vacío). Lo decide Wilmer: si B3 vale también ahí, se pasa a `ok_`.
- **A4 · B4 fuera de «Cuánto va a cada grupo».** «Solo al abrir una hoja por primera vez el foco va al primer campo» es general, pero B4 nombra solo esa pantalla y el color. La prueba mide solo ese camino (con «Listo» y con atrás).
- **A5 · D1, «todos los campos de monto».** Se prueban 6 de los 23 campos `data-amt` (los de las hojas donde se pega plata a diario). La coma al final («350.000,») la tomé como D1 («un punto o una coma al final»).
- **A6 · D2, cuál es el número.** «CRC 350.000,00» → ₡350,000 sale de P8 b, no está escrito en D2. «USD 15,50» (que el revisor D vio dar 1,550) no está en D2 y no se prueba.
- **A7 · D4 con tres repetidos.** 6ah dice «dos gastos»; con tres, la lectura natural es que el segundo y el tercero reciben uno nuevo. Queda como `info_tres_repetidos`, no como `ok_`.
- **A8 · D5, qué invisibles.** «Por ejemplo U+2060, U+3164, U+200B»: se prueban esos tres (y una mezcla). U+115F, U+FFA0, U+2061–2064 y U+FEFF no se prueban. Los nombres de gastos del año y tu nombre (mismo tipo de dato) tampoco: 6ah dice «grupo» y «deudas si hoy les pasa». En deudas, «se usa el de fábrica» lo leí como «lo mismo que un nombre vacío», que en la v7.89 es «Nueva deuda» / «New debt».

## La maqueta y los mutantes (probar la prueba)

- `maqueta.js` es una **v7.90 de mentira**: se pega antes de la app (v7.89) y hace por fuera, con eventos, campos, `S`, `save` y `render`, lo que 6ah pide. Sirve para ver que la prueba **puede pasar** (que no falla por un selector mal puesto o una espera corta). No es la v7.90 ni dice cómo hacerla. La escribí yo, igual que la prueba: si leímos mal el spec, las dos se equivocan juntas.
- `mutantes.js` trae un error a propósito por caso (`window.__MUT`): cerrar la hoja al deslizar el cuadro (b1) o con dos dedos (b2), vaciar el campo al volver (b3), subir la pantalla y poner el foco en Casa (b4), borrar los campos al cambiar el tema (b5), leer el punto final como decimal (d1), quitar la coma decimal con letras (d2), cortar el número en el espacio fino (d3), repetir el id (d4) y guardar el nombre invisible (d5). Solo mira lo que se ve.
- `mutantes.sh` hace una copia de la app en `mktemp`, pega el mutante (y con `MAQUETA=1` la maqueta) justo después de `<head>`, corre solo ese caso y espera que falle. Con `MAQUETA=1` corre antes la maqueta sin mutante y espera que todo pase. Sobre la v7.90, cuando exista: `pruebas/v790/mutantes.sh ../app`.
- **Resultado (2 nov, `MAQUETA=1` sobre la v7.89):** con la maqueta sola, **los 10 casos pasan** (la prueba puede pasar); con cada mutante, **su caso falla** (10 de 10). En d2 y d4 el mutante también hace fallar un control (el de dos números y el de ids distintos), porque el mutante es burdo y toca esos textos también; el arreglo falla igual. La primera maqueta no pasaba d5: vaciaba el nombre sin avisar con `input`, y la app guarda los nombres de lo que se escribe; se corrigió la maqueta, no la prueba.
- **Lo que esto no prueba:** que la v7.90 real pase. La maqueta arregla por fuera y con esperas; la v7.90 lo hará adentro. Si la v7.90 falla un caso, hay que mirar el `info_` antes de decidir si el error es de la app o de la prueba.

## No comprobado

- **Nada en iPhone.** Todo es Chromium 1243 con toques de CDP. No se comprobó: el pellizco de Safari (y si `touch-action` lo deja empezar), el orden de `touches`, el teclado de iOS (que mueve la vista y puede hacer que B4 se vea distinto), el menú «Pegar» de iOS, el espacio fino en un aviso real (el revisor D no vio uno), ni el cambio de «Apariencia: Automático» de iOS al atardecer.
- Con la letra angosta (`letra-angosta.conf`, Liberation Sans) se corrieron solo b1, b2 y b4 (los que miden posiciones): fallan igual con la v7.89 (controles bien) y pasan con la maqueta. Los demás casos solo con la letra del contenedor (Inter).
- La prueba no corre las pruebas viejas que pide 6ah.3 (v727test, v729test, journey, v751test, campostest, …): eso es aparte.
