# Revisión independiente de la maqueta M (7 oct 2026)

# Revisión de la maqueta M

**Veredicto: no se entrega todavía.** Faltan dos cosas baratas:
1. Arreglar la llama de la vela en la franja de Deudas (una línea en el CSS) y regenerar `m-deudas.jpg` y `m-noche.jpg`.
2. Decirle a Wilmer, antes de que escoja, que tres de las cuatro frases nuevas (F2, F3 y F4) dicen algo falso con pólizas, y que F1 dice algo falso por defecto. NOTAS no lo dice; incluso afirma lo contrario en un punto.

Con eso, se puede entregar. El resto del trabajo está bien.

Guiones míos: `/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/rev-M/`. No cambié nada del repo ni hice commit.

## Tus dos preguntas

**1. La llama de la vela es un defecto del recorte.**
- El «^» es la punta de la llama del dibujo original. Se ve a 320, 360 y 390, de día y de noche, en Chromium y en WebKit.
- Causa: la llama empieza al 53 % de la altura del dibujo, y a esa altura el velo está al 75 % (va de 42 % a 57 %). Deja pasar el 25 %.
- Mover el fondo no lo evita. El velo es un `:after` del mismo `.e3-art` y se mueve con el dibujo.
- Medí cuántos píxeles de rastro quedan a la derecha del reloj, encima del rótulo. Hoy dan 156, 133 y 103 píxeles (390, 360, 320, de día), y 184, 152 y 121 de noche. Con cualquiera de los dos arreglos dan 0 en las seis combinaciones.
- **Arreglo A (el que recomiendo):** en la línea 507 de `maq-M/index.sinwebp.html`, `.e3-hero.e3-reloj .e3-art:after`, cambiar `transparent 42%,var(--hero) 57%` por `transparent 42%,var(--hero) 52%`.
  - El contraste no cambia: 5,78, 7,26, 11,10 y 10,84.
  - El reloj se desvanece un poco antes.
- **Arreglo B:** recorte lateral. Se pone al dibujo `mask-image:linear-gradient(to right,#000 62%,transparent 64%)`. Da 0 píxeles de rastro y deja el reloj como está, pero es un recurso más. Si se quiere el reloj más entero, es la opción.
- NOTAS (pregunta 10) dice «la vela queda debajo del velo». Eso es falso por la punta de la llama.

**2. «Tu plan» sigue ahí, pero 407 px más abajo.**
- Medido a 390 × 844:

| | v7.57 | M |
|---|---|---|
| «Debés en total» | 232–440 | 180–478 |
| «Tus deudas» (carrusel, «Ver todas en lista», «+ Agregar») | no existe; la lista iba al final (1801–2271) | 496–847 |
| «Tu plan» | 458–1783 | 865–2190 |
| «¿Cómo funciona esta pantalla?» | 174–218 | 2209 |

- El orden no nació en M. La línea `${car}` entre `totalCard` y `planCard` está en H2 e I. J, K y L no la traen, porque salen de la v7.57.
- Viene de E3. Sus notas dicen «carrusel entre “Debés en total” y “Tu plan” (que queda igual)».
- Wilmer aprobó el carrusel: «que arranque en carrusel», G2. Pero ninguna nota registra que se le haya preguntado si «Tu plan» baja debajo.
- NOTAS de M no lo menciona. `m-deudas.jpg` lo esconde: el «Después» se corta antes de «Tu plan».
- No es un cambio de M sin pedir. Sí es un cambio visible nunca preguntado. Va como pregunta.

## Hallazgos, del más grave al menos grave

**1. Las frases F1 a F4 dicen algo falso en algunos casos.**
- Texto exacto, `px_pf1`, `px_pf1_ins`, `px_pf1_0` y `px_pf2` a `px_pf4`, probado con `shPay` en la maqueta:

| | Español | Inglés |
|---|---|---|
| F1 | «Pagaste {total}: {interes} de intereses y {baja} que bajan tu deuda.» | «You paid {total}: {interes} in interest and {baja} that lowers your debt.» |
| F1 con pólizas | «Pagaste {total}: {interes} de intereses y pólizas y {baja} que bajan tu deuda.» | «…in interest and insurance and…» |
| F1 sin intereses | «Pagaste {total} y todo baja tu deuda.» | «You paid {total} and all of it lowers your debt.» |
| F2 | «Los intereses se van al banco. Lo demás baja tu deuda y trae horas a casa.» | «Interest goes to the bank. The rest lowers your debt and brings hours home.» |
| F3 | «Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa.» | «What you pay above the interest lowers your debt and brings hours home.» |
| F4 | «Tu comprobante dice cuánto fue de intereses. Eso no baja la deuda; lo demás, sí.» | «Your receipt shows how much was interest. That does not lower the debt; the rest does.» |

- **F1 sin intereses, falsa por defecto.**
  - El campo de intereses de una tarjeta arranca en 0 (línea 2512, `field('pInt',…,0)`).
  - Al abrir yp-1 sin escribir nada sale «Pagaste ₡140,000 y todo baja tu deuda.» Eso es falso en casi cualquier tarjeta.
  - NOTAS dice que F1 «aparece solo cuando ya escribiste». Es falso: sale al abrir.
  - Las imágenes muestran el caso con ₡17,000 ya escrito. Solo el cuadro «F1 con intereses en 0» muestra el caso por defecto, y como hipótesis.
- **F1, pago mayor que el saldo.** Con saldo ₡620,000, pago ₡900,000 e intereses 0, dice «₡280,000 de intereses». Nadie escribió intereses: lo que sobra se cuenta como intereses en el código (v7.25).
- **F2, F3 y F4 con pólizas, falsas por defecto.**
  - En un préstamo, la hoja trae el campo de pólizas ya lleno con el valor de la deuda (Carro: ₡18,000).
  - Con pago de ₡215,000 y intereses de ₡88,000, la cuenta es 109,000 que bajan y 127,000 «lo demás». «Lo demás baja tu deuda» es falso por ₡18,000.
  - Con yp-2 la contradicción se ve: la cajita dice «Bajó la deuda ₡109,000» y la frase dice que baja «lo demás».
  - Solo F1 tiene variante para pólizas, y esa dice la verdad.
- **F2, «banco».** Falso para cooperativa o familiar. Los ejemplos de la propia app traen «Préstamo de la cooperativa» y «Préstamo familiar».
- **F4, «Tu comprobante dice».** El escéptico de F3 (fila 2) halló que Popular y BCR muestran el desglose en el estado de cuenta, no en un comprobante de pago. Es falso en un préstamo a un familiar y no verificable en tarjeta.
- **Tarjeta con comisión o cargos.**
  - La hoja solo pregunta «Pólizas y cargos» en préstamos (línea 2512: `ty==='loan'`).
  - En una tarjeta con comisión, las cuatro frases son falsas, incluida F1 con números, salvo que la persona meta la comisión en «Intereses». Entonces F1 la llama «de intereses».
  - Esto coincide con el escéptico de F3 (fila 4 y punto 1 de «lo que dejó afuera»). Ya pasaba con la hoja de hoy; las frases lo repiten con más seguridad.
- **Arreglo propuesto:**
  - La frase viva solo habla cuando la persona tocó el campo de intereses, o muestra «Anotá cuánto fue de intereses» sin cifra, como sugiere el escéptico.
  - Usar F1 para préstamos (ya cubre pólizas). No ofrecer F2 a F4 sin decir «y pólizas».
  - En tarjeta, la pista tiene que decir «intereses, comisiones y cargos». Eso es texto nuevo: pide decisión de Wilmer.
  - Que lo que sobra del saldo no se cuente como «intereses» en la frase.
  - Decirle a Wilmer todo esto antes de que escoja entre F1 y F4.

**2. Llama de la vela visible.** Es la pregunta 1 de arriba. Arreglo A o B y regenerar las dos imágenes.

**3. NOTAS afirma «WebKit: sin scroll horizontal», y no es cierto a 320.**
- En WebKit a 320 hay 11 px de scroll horizontal en todas las pantallas. Es el encabezado: la píldora «English» y el engranaje terminan en 331.
- Es igual en la v7.57, así que no es culpa de M. Sí es una afirmación que no se cumple. No es iPhone: es WebKit de Linux, con otra letra.
- A 390 sí está sin desborde.

**4. Flechitas que no terminan en 347.**

| Dónde | A 390 |
|---|---|
| «Cuánto va a cada deuda este mes» (Deudas), 3 flechitas | 332; NOTAS lo reconoce (pregunta 8) |
| yp-3, «Cambiar intereses o fecha ›» | 374,3, que son 4 px más allá del borde de la hoja (370); NOTAS no lo menciona |
| Hoja de la dona, «Debés en total» | 367; igual a la v7.57 |

- Las hojas quedan sin criterio común: «Pagos de este mes» e «Historial de pagos» en 347, la dona en 367 y yp-3 en 374.
- Todo lo demás da 347: Hoy, Deudas (carrusel y lista), Tu plata, Progreso y los 13 de Ajustes. En Hoy las dos de las cajitas de la izquierda dan 166 (23 px de su propio borde): está bien.

**5. Botones de moneda de 35,5 px de ancho.**
- En Ajustes, `$`, `£` y `€` miden 35,5 × 45,5 y `₡` 38,3 × 45,5. Menos de 44 de ancho.
- Es igual en la hoja «Más» de la v7.57, así que no es regresión. Ahora están en la página.
- NOTAS dice «botones ≥ 44, 0 fallas»: se cumple en alto, no en ancho.
- Todo lo demás pasa 44 × 44.

**6. Preguntas: cosas que no estaban en el encargo.**
- Cajitas del camino y de «Tus horas» (pasos 2 y 3 de Armá tu plan): NOTAS las declara (pregunta 1).
- La puerta «Más opciones del respaldo» abre una hoja que repite «Conectar otro teléfono» (lo vi: la hoja trae 6 botones, el primero es ese). NOTAS la declara (pregunta 7).
- `e3-xlong`, `.xx` y el nombre de la deuda arriba en los rediseños de «Ya pagué». Son arreglos o ideas razonables, no pedidos.
- «Pagos de este mes» en dos líneas viene de J y su pregunta 2 sigue sin respuesta. M la mantuvo. Aparece solo dentro de la pregunta 11 de NOTAS.
- Las barras de la v7.57 miden 8, 8 y 6 px (camino, ahorro, álbum). LENGUAJE y el encargo dicen «hoy de 14», y eso es lo que K ya había cambiado. Las barras del carrusel de Deudas miden 4 px y no están en la comparación.
- Después de activar el respaldo (confirmar la clave) la persona termina en Hoy, no en Ajustes. Es igual en la v7.57.

**7. Regla 11, skills.** NOTAS dice «ninguno aplicaba». Se entregan un informe y ocho gráficos. No puedo ver la lista de skills de esta sesión, así que no sé si aplicaba alguno.

**8. Lo que se ve en un teléfono.**
- Las imágenes tienen 2436 px de ancho y 3 columnas. Al ancho de un iPhone la letra queda en unos 4 a 5 pt (cálculo, no medido en teléfono). Se leen con zoom.
- Las imágenes salen de la copia armada: comparé el panel «Después · 390» de `m-deudas.jpg` con una captura mía y dio diferencia media 0,2 sobre 255. No están viejas.

## Lo que comprobé y está bien

- **Parche.** `patch --dry-run` limpio y `cmp` igual (md5 `55ffd6e5…`). También aplica sobre `maq-v757/app/index.html` con la línea WEBP y da exactamente `maq-M/app/index.html`. La línea WEBP tiene el mismo md5 en `maq-M` y `maq-v757` (`196524d9…`, línea 679 contra 504). `sw.js`, `manifest`, `guia`, `encuesta` y `presupuesto` son idénticos a la base. `app/`, `pruebas/` y `servidor/` no tienen cambios en git.
- **`shWhy` idéntico a la v7.57.** Texto y HTML iguales en 28 comparaciones (7 ejemplos, 2 caminos, 2 idiomas). Control: base contra house sí da distinto.
- **«Ya pagué».**
  - Es albaricoque en Hoy, en las pastillas de «Pagos de este mes» y en el botón al deslizar de la lista de Deudas, en español, en inglés, de día y de noche.
  - «Ya lo pagué» y «Anotar el pago» quedan azules.
  - En yp-1, yp-2 y yp-3 el botón de anotar es albaricoque, como el encargo permitía.
- **Sin `hoja-franja` ni `.fr`.** `grep` da 0. Tampoco queda la función `shMore`.
- **Sus datos del gasto del año en 2 × 2.**
  - Son celestes en la hoja, sin franja arriba, y «Cambiar» queda a la vista (de 25,6 px en la v7.57 pasa a ≥ 44).
  - A 360 van en 2 columnas y a 320 en una.
- **Franja de Deudas, contraste.** Mido píxel por píxel contra lo que hay debajo (texto oculto y captura).

| | Rótulo | Monto | «En 3 deudas» | «Ver deuda por deuda» |
|---|---|---|---|---|
| Día | 5,78 | 11,10 | 5,49 | 5,78 |
| Noche | 7,26 | 10,84 | 8,08 | 7,26 |

  - Son iguales a 390, 360 y 320, y no hay ningún píxel bajo 4,5.
  - Control que falla: con el velo corrido hacia abajo, el rótulo da 1,00 y el monto 1,00.
- **Ajustes en una página.** Las seis filas de datos abren la misma hoja que en la v7.57. Idioma, tema y moneda, y el borrar todo, dejan el mismo estado que antes.
  - Idéntico también: guardar el día de pago, descargar el respaldo y el CSV (mismo nombre y mismo md5), restaurar (abre el selector), los ejemplos (misma pregunta, cancelar y confirmar), el recorrido y las dos confirmaciones de borrar.
  - Probé el respaldo con `servidor/local.mjs`: «Tengo un código…» abre su hoja; activar muestra la clave; una clave mala da error; la buena enciende; «Conectar otro teléfono» da el código; «Más opciones» abre su hoja; «Ver mi clave» da la misma clave; apagar pregunta, cancelar no apaga, confirmar apaga y la página se pone al día al cerrar la hoja.
  - Control: un estado cambiado a propósito sí marca diferencia.
- **Matemática de «Ya pagué».**
  - Anoté el mismo pago en la v7.57 y en hoy, yp-1, yp-2 y yp-3: 7 casos × 4 variantes, 28 comparaciones, 0 distintas.
  - Casos: tarjeta con interés escrito, tarjeta con el interés por defecto, tarjeta pagando más que el saldo, tarjeta con fecha de hace 2 días, préstamo con pólizas escritas, préstamo con lo que trae la hoja y un pago imposible que no se guarda.
  - Comparé saldo, pagos guardados, horas y aviso.
  - Control: con 1 colón más de interés, la comparación marca la diferencia.
  - El aviso de pago imposible sale en las tres variantes.
- **Medidas en M** (Hoy, Deudas en carrusel y lista, Tu plata, Progreso, Ajustes, «Ya pagué» en tarjeta y préstamo con las cuatro variantes, «Sus datos» y 21 hojas), a 320, 360 y 390, de día y de noche, en español y en inglés. Sin errores de consola.
  - Desborde horizontal: 0.
  - Letra bajo 14 px: solo lo que ya traía la v7.57 (`¢` de 9,5 px, «1 SEMANA», «No. 16», las etiquetas del álbum).
  - Botones bajo 44: solo las monedas (hallazgo 5).
  - Control que falla: con CSS roto a propósito, el scroll horizontal marca 44 px y la letra sube a 3 fallas.
- **Hoy con las barras del iPhone** (`padding-top:47px!important` y la barra a 34 px, a 390 × 844). «Ya pagué» queda en 477–529 y «Ver los 3 pagos» en 539–583, enteros sobre la barra de pestañas, que empieza en 730. 0 de 4 cajitas enteras: es lo ya sabido. Control: con 400 px de relleno, «Ya pagué» baja a 838 y deja de caber.
- **Reglas de CLAUDE.md.**
  - `:root`: 69 variables en M y 69 en la v7.57, iguales.
  - Sin `(?<` en la copia ni en el parche. El parche no agrega ningún color `#hex` ni `rgb()`.
  - `esc()`: probé `<img src=x onerror=alert(1)>` y `"><img src=x onerror=alert(2)>` como nombre de deuda, de gasto del año y de la persona, en 4 pestañas, la lista de Deudas, los 4 «Ya pagué», 21 hojas y Ajustes, de día y de noche. 120 casos, 0 inyecciones, 0 alertas. Control: sin `esc()` salen 1 imagen y 1 atributo.
  - Paridad: 985 claves en español y 985 en inglés, mismos marcadores. Las 131 `px_` están en los dos idiomas. Las 3 vacías a propósito son las que NOTAS declara. Control que falla: quité una clave, cambié un marcador y vacié una, y las marcó.
  - No hay frases armadas con pedazos: busqué texto suelto en el código nuevo y solo salen los nombres «Español» y «English».
  - Voseo: sin tuteo en las `px_`. Salieron cuatro falsos positivos, como «toca pagar».
  - Sin nombres de modelos en NOTAS ni en el parche. El `grep` solo marcó «installment». Tampoco hay `.xlsx` ni datos privados.
  - `body.menos-texto` queda puesta tras tema, idioma, Ajustes, recorrido y pagos.
- **Bienvenida y onboarding.** Con `bienv-1`, `-2` y `-3` y con la de hoy, dejan el mismo estado que la v7.57 con las mismas respuestas.
- **Lugar.** Las notas, el parche y las imágenes están en `docs/investigacion/…`. Los guiones del constructor están en el scratchpad. `git status` limpio, salvo un archivo suelto que no es de esta ronda.
- **Imágenes.** Las miré una por una. Muestran lo que NOTAS dice, salvo lo del hallazgo 1 y 2.

## Lo que no pude comprobar

- **iPhone real y Safari de iOS.** Todo fue Chromium y el WebKit de Playwright para Linux. Falta: la letra de San Francisco, `subgrid` en iOS 15 (la fila de «Pagos de este mes» de J se desarmaría; NOTAS lo dice), `color-mix`, `<details>` de yp-3, el campo de 36 px, las áreas seguras, el gesto de atrás.
- **El visor de claude.ai.** No se publicó nada.
- **Netlify real.** Probé el respaldo solo con `servidor/local.mjs`.
- **Armá tu plan, el álbum, los stickers y la matemática del motor.** No los medí; mi comprobación fue solo lo que toca «Ya pagué».
- **Las pruebas del repo** (`pruebas/`) no las corrí; NOTAS tampoco.
- **El inglés** no lo revisó una persona. Solo verifiqué paridad y marcadores.
- **La lista de skills de esta sesión.**
- **Casos reales de comisión de tarjeta.** Dependo del escéptico de F3 y de que la hoja no tiene ese campo.

## Aclaraciones mías

- Al medir la franja imprimí por error los primeros 40 caracteres del `src` de una imagen del DOM (`data:image/webp;base64,…`). Viene de la constante WEBP, pero no es la línea `const WEBP=` y no volví a hacerlo. Todo lo demás se buscó en copias sin esa línea, y el `app/index.html` no se leyó ni se imprimió.
- Dos alarmas falsas fueron fallas de mi guion y las corregí:
  - Un filtro de ids dio una comparación «distinta».
  - Un cambio de idioma que no volví a poner dejó estados distintos en la prueba de Ajustes.
  Los números de arriba son los de las corridas corregidas.

## Cómo llegué aquí

- **Supuse** que el encargo manda sobre lo que dice NOTAS, y que una maqueta se juzga por lo que Wilmer va a ver y decidir, no como código de producción.
- **Pesé más** lo que puede llevar a Wilmer a una decisión equivocada: las frases y el orden de Deudas. Pesé menos lo de estilo.
- **Dudas.**
  - Si 44 px se mide solo en alto o también en ancho. Reporté los dos.
  - Si el orden de Deudas cuenta como «aprobado». Reporté los hechos y no decidí por él.
  - Si el verdicto debía ser «no todavía». La llama sola quizá no lo exigiría. Lo exige la combinación con las frases falsas.
- **Sesgos posibles.** Pude medir de más lo que ya sospechaba (llama, frases) y de menos lo que no (Armá tu plan, álbum). Todas mis pruebas son mías, con sus controles, pero comparten mis supuestos sobre qué abrir y qué esperar.
