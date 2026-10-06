# E · Tres direcciones de interfaz, con maquetas en copia

Fecha: 2026-10-06. Para Wilmer. Lo construyeron tres agentes (uno por dirección) sobre copias de la v7.55 (`git archive e6f8b37 app`) en el scratchpad, con un brief escrito por el modelo que dirige (`maquetas/E-brief.md`). **`app/` del repo no se tocó.** Lo que queda en el repo: las capturas (`imagenes/e1-*`, `e2-*`, `e3-*`, `e-comparar-*`), las notas de cada maqueta y los scripts de edición (`maquetas/E1`, `E2`, `E3`), y mis dos scripts de verificación (`maquetas/verificar-maq.py`, `medir-maq.py`).

*Corregido el 6 oct con el veredicto del escéptico (`escepticos/E-direcciones.md`), que corrió las pruebas del repo contra las tres copias y midió por su cuenta: 15 errores aplicados. Lo que cambió de fondo: «lo que menos rompe» no estaba medido (corrido: E1 6, E3 7, E2 al menos 9; en las 11 comparables, 4, 7 y 4); E1 muestra **más** palabras que hoy en la primera pantalla (menos en la página entera) y E3 la que menos; en E1 y E2 la tarifa por hora **desaparece** de la app (no «baja un toque»); las tres pierden una línea de cuotas; la captura de la pregunta 6 no mostraba ninguna barra; `medir-maq.py` da 12/18 en E3 (las 6 del carrusel); los scripts no reproducen del todo las maquetas; el CSS de E1 toca toda la app; la recomendación es criterio y va dicha así.*

Marcas: [V] medido en la copia o visto en la captura · [V esc] medido por el escéptico · [I] inferencia o gusto · [NV] no verificado.

**No comprobado en iPhone ni en Safari real.** Todo es Chromium a 390, 360 y 320 px de ancho, con 844 px de alto: **ningún teléfono de 320 mide eso**; lo que se ve «a 320» no es lo que ve un iPhone SE de 2016 (320 × 568), que solo se midió en E3 y, por el escéptico, en E1. Hay capturas en el WebKit de Playwright (motor de Safari en Linux, sin la letra del iPhone ni el táctil). Lo que digo del movimiento sale del código, no de un teléfono.

---

## Lo esencial

- Las tres direcciones atacan lo que D encontró «por debajo» (palabras y pulido) y traen un patrón que ninguna de las 26 apps muestra, pero sí Tabs y Desdeuda (apps de deudas, fuera de las 26) en sus capturas (barra por deuda, fecha de fin): el avance por deuda. Las dos competidoras cercanas lo tienen, lo que pesa a favor de traerlo. Ninguna toca la paleta, el logo, la barra de pestañas ni el motor [V, verificación propia abajo].
- **E1 «Un número» (foco y aire)**: el cambio más chico en código y se queda el arte. Pero en la primera pantalla de Hoy muestra **más** palabras que hoy (48 contra 44; menos en la página entera) [V esc], rompe un poco menos que E3 en las pruebas corridas (6 contra 7, contando `iniciotest` y `qtest`; 4 y 4 en las 11 comparables), y la tarifa por hora y el aviso de tasa supuesta se van de la vista.
- **E2 «Lista» (WhatsApp)**: lo más familiar; Hoy cabe en una pantalla y es la única que corta mucho el scroll (Deudas, de 2401 a 1059 px) [V esc]. Rompe más pruebas (7 de 11 comparables; al menos 9 en total), **pierde el arte en Hoy, Deudas y casi todo en Tu plata**, a propósito, y también pierde la tarifa por hora.
- **E3 «Arte adelante» (Instagram)**: lo más distinto de cualquier banco, sobre todo de noche, y la que menos palabras muestra en la primera pantalla (30) [V esc]; 7 pruebas rotas (4 de las 11 comparables); el carrusel esconde deudas y «Ya pagué» queda bajo las pestañas en un iPhone SE de 2016. Pide arte nuevo.
- **Horas estimadas por cada agente** [I]: E1 9–13, E2 22–32, E3 13–18 más arte (sin contar iPhone ni caché). No las verifiqué.
- **Mi recomendación es criterio, no dato** [I]: E1 como base porque es el cambio más chico y no sacrifica el arte; antes hay que devolverle a Hoy lo que quita (ver «qué baja un toque»). E3 aporta dos cosas que E1 no tiene (la pantalla con menos palabras y la tarjeta de arte) y una idea de vanguardia 7 las junta: el arte grande solo cuando todo el mes está pagado. E2 enseña que Hoy cabe en una pantalla y que el scroll puede ser la mitad. Nada se construye sin spec ni sin tu visto bueno.
- Lo que no sé: cómo se siente cualquiera de las tres con el dedo, con la letra del iPhone y con el gesto de atrás. Solo en tu teléfono, con un enlace de prueba aparte.

---

## De dónde salen

Lo que pediste: «bonita, sencilla, directa, intuitiva, dinámica, moderna, timeless»; «intuitivas, como WhatsApp, Instagram o Facebook»; «la menor cantidad de palabras». Lo que D encontró y las tres aprovechan: número grande con rótulo chico; listas con icono, título, bajada gris y monto a la derecha (bancos ticos, Monzo, finerd); la fila que es barra (finerd, para gasto); ✓ de «listo»; tono de persona; lo que la gente odia: gris pálido, ventas en la barra, mover las cosas de lugar. Lo que casi nadie hace (horas, plan al centro) y lo único que no vimos en ninguna app (arte propio con historia tica): hay que cuidarlo (`D-veredicto.md`).

Las reglas del brief, una por una [V salvo marca]: tokens de `:root` intactos (claro y oscuro, sin colores a mano); logo y barra intactos; regla 7 con paridad ES/EN (E2 y E3 agregan una clave en los dos idiomas), **pero las tres pegan pedazos en algún lugar** (abajo); regla 8: E3 reusa el arte existente como provisional y escribe el prompt; **E2 dibuja en código 8 iconos nuevos de trazo** (interfaz, de la misma clase que los 4 de la barra que ya son SVG; el brief lo permitía; como la regla 8 tiene historia, **lo decidís vos**); regla 5 (sin `(?<`); sin desborde a 320/360/390 día y noche; sin errores de consola; `simulate` sin tocar (pero hay un número nuevo en pantalla: abajo); ediciones exactas según las notas de los agentes [notas; los scripts no traen los arreglos finales].

Para comparar: `imagenes/e-comparar-hoy-390-dia.jpg`, `e-comparar-hoy-390-noche.jpg`, `e-comparar-deudas-390-dia.jpg`, `e-comparar-plata-390-dia.jpg` (v7.55 · E1 · E2 · E3, lado a lado, 390 px).

![Hoy a 390 px, día](imagenes/e-comparar-hoy-390-dia.jpg)
*Hoy a 390 px de día: v7.55, E1, E2 y E3 lado a lado · capturas de las maquetas*

![Hoy a 390 px, noche](imagenes/e-comparar-hoy-390-noche.jpg)
*Hoy a 390 px de noche: v7.55, E1, E2 y E3 lado a lado · capturas de las maquetas*

![Deudas a 390 px, día](imagenes/e-comparar-deudas-390-dia.jpg)
*Deudas a 390 px de día: v7.55, E1, E2 y E3 lado a lado · capturas de las maquetas*

![Tu plata a 390 px, día](imagenes/e-comparar-plata-390-dia.jpg)
*Tu plata a 390 px de día: v7.55, E1, E2 y E3 lado a lado · capturas de las maquetas*

---

## E1 · «Un número» (foco y aire)

**Idea.** Una cosa por pantalla: lo primero que se ve es un número y un botón. Lo demás, filas cortas o tarjetas chicas.

**Qué se ve** (`imagenes/e1-hoy-390-dia.png`, `e1-hoy-390-noche.png`, `e1-deudas-390-dia.png`, `e1-plata-390-dia.png`, `e1-hoy-320-dia.png`):
- Hoy: «Tu próximo pago» con el número a 55 px a 390 (50 a 360, 42 a 320: se achica con el ancho y con las cifras), «Tarjeta BAC · Toca pagar el 5.» en una línea, «Ya pagué» y la puerta. «¿Te cayó plata extra?» es una fila. Abajo, dos tarjetas chicas lado a lado: «Tu deuda, en horas de trabajo · 1,935 h» y «Hasta que te paguen · ₡41,292 · Te quedan hasta el 24» (a 320, en columna). «¿Cómo funciona esta pantalla?» bajó al final [V].
- Deudas: «Debés en total» a 40 px (no cabe a 56 con 8 cifras), «Tu plan» a 55; las filas de deudas con una barra fina de avance debajo del nombre. **La lista empieza en y = 1315 a 390 (hoy en 1245): en la primera pantalla no se ve ninguna deuda ni ninguna barra**, y Deudas se alarga de 2401 a 2505 px [V esc]. En el repo no hay captura de la barra de E1: se ve en `e-comparar-deudas-390-dia.jpg` solo en E2 y E3.
- Tu plata: «Lo que te queda» a 56 [V].
- Rótulos sin mayúsculas sostenidas ni espaciado (ya eran de 14 px); tarjetas sin borde ni sombra, radio 20, 24 px de aire; entrada con fundido de 160 ms escalonado, nada con «reducir movimiento» [V código].

![E1 Hoy 390 día](imagenes/e1-hoy-390-dia.png)
*Hoy a 390 px de día · maqueta E1 sobre la v7.55*

![E1 Hoy 390 noche](imagenes/e1-hoy-390-noche.png)
*Hoy a 390 px de noche · maqueta E1 sobre la v7.55*

![E1 Deudas 390 día](imagenes/e1-deudas-390-dia.png)
*Deudas a 390 px de día · maqueta E1 sobre la v7.55*

![E1 Tu plata 390 día](imagenes/e1-plata-390-dia.png)
*Tu plata a 390 px de día · maqueta E1 sobre la v7.55*

![E1 Hoy 320 día](imagenes/e1-hoy-320-dia.png)
*Hoy a 320 px de día · maqueta E1 sobre la v7.55*

![E1 Deudas 320 día](imagenes/e1-deudas-320-dia.png)
*Deudas a 320 px de día · maqueta E1 sobre la v7.55 · sin cita en el texto; se muestra por completitud*

![E1 Deudas 390 noche](imagenes/e1-deudas-390-noche.png)
*Deudas a 390 px de noche · maqueta E1 sobre la v7.55 · sin cita en el texto; se muestra por completitud*

![E1 Tu plata 390 noche](imagenes/e1-plata-390-noche.png)
*Tu plata a 390 px de noche · maqueta E1 sobre la v7.55 · sin cita en el texto; se muestra por completitud*

**Qué cambió.** Un bloque de CSS al final del `<style>` y unas 15 líneas en las funciones que dibujan (`vToday`, `vDebts`, `moneyTop`, `vSavings`); dos ayudantes que solo leen datos. Sin claves nuevas (862/862) [V]. **Ojo: el CSS no está limitado a las tres pestañas**: `.card`, `.eyebrow` y `#view.view-in` cambian toda la app. Progreso pierde los bordes, los rótulos de las hojas pasan a minúscula y el fundido entre pestañas (diseño aprobado en CLAUDE.md) se cambia por la entrada de las tarjetas. Las medidas no se rompen (`margenestest` idéntico, `botonestest` pasa), pero **nadie miró Progreso ni las hojas** [V esc]. E2 y E3 sí limitaron su CSS (`.lstv`, `data-tab`). Detalle: `maquetas/E1/NOTAS.md`.

**Pros** [V salvo marca]
- Hoy arranca con pago, botón y listo; en la página entera hay menos palabras que hoy (999 px de alto contra 1181).
- Se queda el arte de Hoy (la ventana) y de Deudas; se quita la billetera chica.
- Es el cambio más chico en código; `simulate` ni se toca.
- Día, noche, 320, 360, 390 de ancho: sin desborde, sin errores.

**Contras**
- **En la primera pantalla hay más palabras que hoy** (48 contra 44), porque suben las dos tarjetas chicas [V esc]. Para «la menor cantidad de palabras» no gana.
- En Deudas compiten dos números grandes: «Tu plan» (₡520,000 a 55 px) se ve más grande que «Debés en total» (₡16,220,000 a 40 px) [V]. Arreglo posible: «Tu plan» a 32 px.
- De día, las tarjetas sin borde casi no se distinguen del fondo (1,06:1 entre `--card` y el fondo) [V esc].
- **La tarifa por hora («a ₡8,382 la hora de trabajo») desaparece de la app** después de la bienvenida: era la única frase con ese dato fuera del onboarding. «Horas a casa» queda solo en Progreso. El aviso «Supuse un X %…» queda solo en la hoja de cada deuda (Deudas → bajar → tocar la deuda); la hoja «Ver deuda por deuda» no trae ni la tarifa, ni «Horas a casa», ni el aviso [V esc].
- Se pierde en Hoy la línea «Más ₡X en compras a cuotas, sin intereses: no entran en estas horas» (`hours_cuo`): explica por qué las horas no cuentan las cuotas; falla `cuotastest` [V esc].
- Las puertas de las tarjetas chicas se parten en dos renglones a 390 y 360 («Ver deuda / por deuda»); la tarjeta de horas trae una línea vacía (`<p class="sub"></p>`) [V].
- «Más abajo» también tapa texto acá: a 390 «Te quedan hasta el 24»; a 360 los números de las tarjetas chicas; a 320 × 568 «Tarjeta BAC · Toca pagar el 5.» [V esc]. Es de la app, no de la dirección.
- A 320 × 568 se ve la tarjeta del pago y nada más [V esc].
- Pega «nombre · Toca pagar el 5.» con « · » (regla 7); por eso falla `v751/r2-04` [V esc].

**Costo, estimación del agente [I]: 9–13 h.** Spec y tu visto bueno 1 h; CSS y dibujo 2 h; pruebas 4–6 h; revisores 1–2 h; iPhone 1 h; subir el caché. No incluye una prueba independiente del porcentaje nuevo ni revisar Progreso y las hojas.

**Qué rompe (corrido por el escéptico, pruebas de la v7.55, mismo contenedor que la base):** fallan `v725test` (`#hoursCard`), `cuotastest` (línea de cuotas en Hoy), `hoytest` (`.runway`), `achtest` (`#hoursCard .dato`) y `v751/r2-04` (el « · »); en `iniciotest`, 1 caso (busca «Horas a casa» en Hoy). **Pasan** `botonestest`, `margenestest` (idéntica), `v727test`, `v729test` (idéntica), `v734test`, `journey` e `invariantes` (JSON idéntico), `v751/r7-08` [V esc]. La lista anterior de este informe (8–9 por nombre, sin correr) tenía 5 nombres mal.

**Arte.** Ninguno nuevo. Dibujos visibles por pestaña (Hoy/Deudas/Tu plata): base 2/2/4, E1 1/2/4 [V esc].

---

## E2 · «Lista» (WhatsApp)

**Idea.** Todo es una lista de filas, como un chat: círculo con icono, título, bajada gris, monto a la derecha, flecha. Sin tarjetas. La gente ya sabe tocar una fila.

**Qué se ve** (`imagenes/e2-hoy-390-dia.png`, `e2-deudas-390-dia.png`, `e2-plata-390-noche.png`, `e2-hoy-320-dia.png`, `e2-deudas-320-dia.png`):
- Hoy: fila destacada «Tarjeta BAC · Toca pagar el 5. · ₡140,000» con borde izquierdo azul; «Ya pagué» de ancho completo; filas «Ver los 3 pagos del mes», «¿Te cayó plata extra?», «Tu deuda, en horas de trabajo · 1,935 h» (bajada ₡16,220,000), «Hasta que te paguen · ₡41,292» (bajada «hasta el 24»), «¿Cómo funciona esta pantalla?». **Cabe entero en una pantalla a 390** (844 px de alto de página) [V].
- Deudas: «Debés en total» a 44 px como cabecera; una fila por deuda (la primera en y = 422) con «toca pagar el 15 · ₡165,000 al mes», el saldo y una barra de 2 px; «Tu plan» es una fila que se despliega con todo lo de antes adentro. La página baja de 2401 a 1059 px [V esc].
- Tu plata: «Lo que te queda» a 44; «Cuando te pagan» con icono y ✓ en círculo; el ahorro es una fila con el chanchito a 40 px [V].
- Deslizar una fila de deuda a la izquierda muestra «Ya pagué» (funciona con mouse en Chromium; con dedo, [NV]) [V].

![E2 Hoy 390 día](imagenes/e2-hoy-390-dia.png)
*Hoy a 390 px de día · maqueta E2 sobre la v7.55*

![E2 Deudas 390 día](imagenes/e2-deudas-390-dia.png)
*Deudas a 390 px de día · maqueta E2 sobre la v7.55*

![E2 Tu plata 390 noche](imagenes/e2-plata-390-noche.png)
*Tu plata a 390 px de noche · maqueta E2 sobre la v7.55*

![E2 Hoy 320 día](imagenes/e2-hoy-320-dia.png)
*Hoy a 320 px de día · maqueta E2 sobre la v7.55*

![E2 Deudas 320 día](imagenes/e2-deudas-320-dia.png)
*Deudas a 320 px de día · maqueta E2 sobre la v7.55*

![E2 Hoy 390 noche](imagenes/e2-hoy-390-noche.png)
*Hoy a 390 px de noche · maqueta E2 sobre la v7.55 · sin cita en el texto; se muestra por completitud*

![E2 Deudas 390 noche](imagenes/e2-deudas-390-noche.png)
*Deudas a 390 px de noche · maqueta E2 sobre la v7.55 · sin cita en el texto; se muestra por completitud*

![E2 Tu plata 390 día](imagenes/e2-plata-390-dia.png)
*Tu plata a 390 px de día · maqueta E2 sobre la v7.55 · sin cita en el texto; se muestra por completitud*

**Qué cambió.** CSS al final del `<style>`, limitado a `.lstv`; 11 iconos de trazo en `LICO` (3 son los de la barra, **8 nuevos dibujados en código**: reloj, calendario, más, ayuda, billetera, lista, pastel, check); `lrow()` y `debtPct()`; `vToday`, `vDebts`, `moneyTop`, `vSavings`; un oyente de `pointerdown/move`. Una clave nueva en los dos idiomas (`until_to`, 863/863) [V]. Pega pedazos en dos lugares: la fila de deuda (`due_day` · `per_mo_amt`) y la fila de gastos del año (mes · «₡X al mes») [V esc]. Detalle: `maquetas/E2/NOTAS.md`.

**Pros**
- Es lo más parecido a WhatsApp: no hay nada que aprender [I].
- Hoy entero en una pantalla; 39 palabras en la primera pantalla (hoy 44) [V esc].
- **Es la única que corta mucho el scroll:** Hoy 1181 → 844 px, Deudas 2401 → 1059, Tu plata 2829 → 2292 [V esc].
- Montos alineados a la derecha; las tres deudas con su avance sin bajar [V].

**Contras**
- **Pierde el arte en Hoy, en Deudas y casi todo en Tu plata**: quedan 0/0/1 dibujos (solo el chanchito a 40 px; se van la billetera, el recibo y las alas) [V esc]. Es lo único que no vimos en ninguna app (D); sin arte se parece a cualquier app de banco [I].
- Pierde la tarifa por hora y la línea de cuotas de Hoy, igual que E1 [V esc].
- La barra casi no se ve en préstamos grandes (Popular 2 %, Carro 1 %), y va sobre el fondo: 1,39:1 [V esc]. En Progreso ya hay avance total; lo nuevo es por deuda.
- Los iconos repiten significados: la casa de «Hoy» sirve para «Préstamo Popular», «Carro» y «Lo básico»; la bolsa de «Tu plata» para las cuotas y el ahorro. Un carro con una casita no se entiende [V esc · I].
- Mucha negrita: 17 px semibold en cada título; ya a 390 se parten «Tu deuda, en horas de trabajo» y «Apartá tu ahorro de emergencia»; a 320, cuatro títulos y la bajada «Toca pagar / el 5.» [V esc].
- «Tu plan» plegado esconde el orden de ataque y «¿Y si…?» [V/I].
- El recorrido se rompe (`TIPS` busca `#planHead` y `#payOrder .row-btn`) [V].
- Deslizar es un gesto escondido; IDEO.org y NN/g lo evitan para este público (vanguardia 6) [I].
- El chanchito a 40 px no se entiende, sobre todo de noche [V].

**Costo, estimación del agente [I]: 22–32 h.** CSS y tres funciones, `TIPS`, claves enteras, chanchito 6–8 h; deslizar con dedo de verdad 4–6 h; pruebas 8–12 h; revisores e iPhone 4–6 h.

**Qué rompe (corrido por el escéptico):** fallan `v725test`, `v727test`, `v729test` (`#untilCard .door`), `v734test` (`#moneyCard .door`), `cuotastest`, `hoytest`, `achtest`, `v751/r7-08` y `r2-04`. **Pasan** `botonestest`, `margenestest` (idéntica), `journey` e `invariantes` (solo 862 → 863 claves) [V esc]. Es la que más rompe (7 de 11 comparables).

**Arte.** Ninguno nuevo; si se adopta, un icono de 40 px del ahorro recortado del chanchito aprobado.

---

## E3 · «Arte adelante» (Instagram)

**Idea.** La ilustración manda: el número vive sobre el arte; las deudas son tarjetas que se pasan de lado.

**Qué se ve** (`imagenes/e3-hoy-390-dia.png`, `e3-hoy-390-noche.png`, `e3-deudas-390-dia.png`, `e3-plata-390-dia.png`, `e3-deudas-320-dia.png`):
- Hoy: la ventana a todo el ancho de la tarjeta, recortada arriba, con un velo que va de transparente a `--hero` al 85 % donde empieza el texto; «TU PRÓXIMO PAGO», ₡140,000 a ≈ 56 px (del CSS de la maqueta; 46 a 320), «Ya pagué» en albaricoque (`--apricot`, letra `--on-apricot`), la puerta debajo. **30 palabras en la primera pantalla: la que menos** [V esc]. De noche, el rótulo da 7,3:1 sobre `--hero` y «Ya pagué» 7,8:1 [V esc]; que sea la captura más bonita de las tres es gusto [I].
- Deudas: «Debés en total» igual; debajo, «Tus deudas» como carrusel con `scroll-snap`: una tarjeta por deuda al 86 % del ancho (301 px a 390), franja de 6 px con el color de su pedazo del anillo (mismo orden que en `shTotal`), nombre, saldo a 32 px, «toca pagar el 5», barra de 4 px y «28% pagado»; puntitos y «+ Agregar una deuda». La primera deuda sube de y = 1245 a 498 y la página baja de 2401 a 2226 px [V esc].
- Tu plata: «Lo que te queda» con la mesa y la billetera de fondo; la franja del dibujo es más baja que en Hoy (32 % del ancho; a menos de 360 px, 24 %), para que el consejo del recorrido cupiera. **A 390 la billetera queda cortada arriba, el borde de la mesa pasa debajo de «LO QUE TE QUEDA» y las patas quedan junto a «₡41,292»** [V esc].
- Parallax de 10 px al bajar (nada con «reducir movimiento»); el arte es provisional (el existente estirado) [V código].

![E3 Hoy 390 día](imagenes/e3-hoy-390-dia.png)
*Hoy a 390 px de día · maqueta E3 sobre la v7.55*

![E3 Hoy 390 noche](imagenes/e3-hoy-390-noche.png)
*Hoy a 390 px de noche · maqueta E3 sobre la v7.55*

![E3 Deudas 390 día](imagenes/e3-deudas-390-dia.png)
*Deudas a 390 px de día · maqueta E3 sobre la v7.55*

![E3 Tu plata 390 día](imagenes/e3-plata-390-dia.png)
*Tu plata a 390 px de día · maqueta E3 sobre la v7.55*

![E3 Deudas 320 día](imagenes/e3-deudas-320-dia.png)
*Deudas a 320 px de día · maqueta E3 sobre la v7.55*

![E3 Hoy 320 día](imagenes/e3-hoy-320-dia.png)
*Hoy a 320 px de día · maqueta E3 sobre la v7.55 · sin cita en el texto; se muestra por completitud*

![E3 Deudas 390 noche](imagenes/e3-deudas-390-noche.png)
*Deudas a 390 px de noche · maqueta E3 sobre la v7.55 · sin cita en el texto; se muestra por completitud*

![E3 Tu plata 390 noche](imagenes/e3-plata-390-noche.png)
*Tu plata a 390 px de noche · maqueta E3 sobre la v7.55 · sin cita en el texto; se muestra por completitud*

**Qué cambió.** CSS al final del `<style>`, limitado por `data-tab`; `v.dataset.tab` en `render()`; un oyente de scroll pasivo; `vToday`, `vDebts`, `moneyTop`. Una clave nueva en los dos idiomas: `e3_pct` «{pct}% pagado» / «{pct}% paid» (863/863) [V]. Pega `cuo_row · due_day` en las cuotas del carrusel, igual que la base [V esc]. Detalle y prompt de arte: `maquetas/E3/NOTAS.md`.

**Pros**
- Arte propio con historia tica al frente; «bonita, moderna» y distinta de un banco [V/I].
- La cifra manda (≈ 56 px, del CSS de la maqueta, sobre el dibujo) y «Ya pagué» en albaricoque no se confunde con los botones azules [V].
- Las deudas suben (498 contra 1245) y cada una trae su saldo grande y su avance [V esc].
- El color de cada tarjeta es el de su pedazo del anillo: se reconoce de una pantalla a otra [V].
- Pierde solo un dibujo (el de «Tus deudas» en Deudas: 2/1/4) [V esc]. Casi sin texto nuevo.

**Contras**
- **El carrusel esconde deudas**: se ve una y un pedacito de otra; con 6 hay que pasar 5 veces, y se pierde compararlas de un vistazo [V].
- Se pierde el mínimo o la cuota y la tasa de cada deuda en la pestaña (quedan en la hoja), y la línea del grupo «Tus cuotas · ₡X al mes» (`cuo_group`) [V esc].
- «% pagado» puede desanimar: cuenta solo el capital pagado desde que se anotó en la app; el Popular sale «2 %» tras dos cuotas [V]. Hay que probarlo con personas.
- El arte provisional sufre en Hoy (el velo lava la taza y el alféizar) y en Tu plata (billetera cortada, patas junto al número); el definitivo tiene que dejar libre el 40 % de abajo [V esc].
- Toca el techo de arte en una pantalla diaria: ≈20 % de la pantalla contra ≈1 % en v7.55 (umbral para probar, no hecho; vanguardia 7). Las apps de plata con dibujo lo ponen en mensajes y momentos, no encima del saldo [R/V · I].
- La tarjeta de Hoy crece (282 → 433 px a 390) y **a 320 × 568 «Ya pagué» termina en y = 552, abajo de las pestañas (488)**. En la base terminaba en 461 [V esc].
- Los puntitos inactivos del carrusel (`--line` sobre el fondo) dan 2,33:1 [V esc].
- Teclado y lector: las tarjetas se alcanzan con Tab, pero falta que el carrusel siga al foco y diga «2 de 3» [V].
- Parallax: sutil, no se ve en capturas, y en iPhone un oyente de scroll puede trabarse; aporta poco [I].
- Peso: 4 imágenes nuevas (ventana y mesa, día y noche) en un `index.html` de ~5,3 MB [V ESTADO].
- `color-mix` pide Safari 16.2 o más; en uno viejo el velo queda al 100 % (se lee igual, se ve menos arte) [V].

**Costo, estimación del agente [I]: las partidas suman 13–18 h más el arte** (spec 1; CSS y dibujo 2–3; carrusel accesible 2; parallax 1; arte 2–3 más tu tiempo; pruebas 4–6; revisores 1–2); no cuenta iPhone ni caché.

**Qué rompe (corrido por su agente y confirmado por el escéptico en 8 pruebas):** fallan `botonestest` (las tarjetas 2 y 3 del carrusel «fuera de pantalla»; están ahí a propósito: la prueba necesita una excepción para el scroll horizontal), `v727test` (4 casos con selectores de la fila vieja), `v729test` (se corta al tocar la fila que ya no existe), `cuotastest` (el grupo de cuotas en Deudas), `iniciotest` (17 casos más que la base, por los nombres), `qtest` (4 casos) y `v751/r2-04`; `tourtest` parte `tuplan` pasa después de bajar la franja de Tu plata. **Pasan** `v725test`, `v734test`, `margenestest` (idéntica), `etiquetadtest`, `achtest`, `anillotest`, `hoytest`, `invariantes` y `journey`. Fallan igual en los dos lados (entorno): `stktest`, `primerusotest` [V esc · V agente].

**Arte (regla 8).** Dos dibujos de 780 × 480, día y noche, con la paleta del arte, lo importante arriba y el 40 % de abajo tranquilo: la ventana para Hoy y la mesa con la billetera para Tu plata. Prompt completo en `maquetas/E3/NOTAS.md`. La noche también puede salir de `herramientas/noche_nueva.py`; lo decidís vos.

---

## Las tres, lado a lado

| | E1 · Un número | E2 · Lista | E3 · Arte adelante |
|---|---|---|---|
| Palabras en la primera pantalla de Hoy a 390 × 844 (hoy ≈44; el valor cambia con el método, el orden no) [V esc] | **≈48** | ≈39 | **≈30** |
| Alto de página a 390 (hoy 1181 / 2401 / 2829) [V esc] | 999 / 2505 / 3003 | **844 / 1059 / 2292** | 1332 / 2226 / 2926 |
| Hoy cabe en una pantalla a 390 | casi (faltan las dos tarjetas chicas) | sí | no |
| Dibujos visibles Hoy/Deudas/Tu plata (hoy 2/2/4) [V esc] | 1/2/4 | **0/0/1** | 2/1/4, al frente; pide arte nuevo |
| Avance por deuda | barra de 2 px en la fila, debajo de «Tu plan» (no se ve sin bajar) | barra de 2 px en la fila, a la vista | barra de 4 px y «% pagado» en cada tarjeta |
| Deudas de un vistazo | **no**: la lista empieza en y = 1315 | sí (y = 422) | **una por vez** (carrusel, y = 498) |
| Tarifa por hora y aviso de tasa supuesta | se van de la vista (hoja de cada deuda) | ídem | se quedan como hoy |
| Línea de cuotas | se pierde en Hoy | se pierde en Hoy | se pierde en Deudas |
| Claves nuevas / pedazos pegados | 0 / nombre · día | 1 / fila de deuda, gastos del año | 1 / cuotas (como hoy) |
| CSS limitado a las tres pestañas | **no** (toca Progreso, hojas y el fundido) | sí | sí |
| Pruebas comparables que fallan (de 11 corridas por el escéptico) | 4 | 7 | 4 |
| Pruebas rotas en total, con `iniciotest`, `qtest` y `v751` [V esc] | 6 | al menos 9 | 7 |
| Horas (estimación del agente) [I] | 9–13 | 22–32 | 13–18 + arte |
| Riesgo más grande | tarjetas casi invisibles de día; dos números compiten; Progreso y hojas sin mirar | se parece a un banco; rompe el recorrido; gesto escondido | esconde deudas; «Ya pagué» bajo las pestañas en SE 2016; arte por pedir |
| Sin desborde ni errores, 320/360/390 × día/noche | 18/18 | 18/18 | 12/18 (las 6 son las tarjetas 2 y 3 del carrusel, a la derecha a propósito; la medición no las distingue) |

---

## Verificación propia (aparte de la de los agentes; el escéptico la repitió)

Dos scripts míos, en `maquetas/`, corridos sobre las tres copias finales [V, confirmado V esc]:

- `verificar-maq.py`: la línea `const WEBP=` tiene el mismo md5 que en la v7.55 (ninguna maqueta tocó el arte); los 70 tokens CSS (claro y oscuro) tienen los mismos valores y no hay tokens nuevos ni colores a mano; `I18N.es` e `I18N.en` tienen el mismo número de claves y ninguna suelta (E1 862/862, E2 863/863, E3 863/863); no hay `(?<`; `sw.js` y los demás archivos de `app/` son idénticos (el escéptico revisó también `icons/` y `stk/`). Las tres pasan.
- `medir-maq.py`: Hoy, Deudas y Tu plata a 320, 360 y 390, día y noche (18 casos por maqueta): `scrollWidth <= innerWidth`, ningún botón, puerta, fila ni número grande fuera de la pantalla, ningún `.big` recortado, cero errores de consola. E1 18/18, E2 18/18, **E3 12/18**: las 6 fallas son Deudas en los tres anchos y los dos temas, por las tarjetas 2 y 3 del carrusel, que viven a la derecha dentro de su contenedor; la medición no sabe distinguirlas (el `botonestest` del repo tampoco).
- **La medición puede fallar, pero solo se demostró con `.big`:** con `--romper` (número grande a 90 px sin partir), E1 da `scrollWidth` 407, 521 y 474 a 320. En E2 solo falla en 8 de 18 casos, porque el Hoy de E2 no tiene ningún `.big`: para ese Hoy la medición nunca se vio fallar [V esc]. Los agentes también la vieron fallar en lo suyo (E1 56 px fijos → 341; E2 botones 16 px afuera dentro de `<details>`, que después arregló; E3 `overflow:visible` → 766).
- **Los scripts de `maquetas/` no reproducen las maquetas del todo** [V esc]: `E1/e1edit.py` sobre una copia limpia deja 4 diferencias (factor 0,6 en vez de 0,68, sin `container-type:normal`, sin el rótulo al pie del dibujo, otra barra); los `edit*.py` de E2 dejan fuera el arreglo de `box-sizing`, `.lstv .eyebrow` y `text-wrap`; los de E2 y E3 escriben en rutas absolutas del scratchpad. Las copias completas (5 MB cada una) no están en git. Los parches `maquetas/E*/index.html.patch` sí reproducen las tres copias (md5 igual, comprobado por el revisor de entrega): si una dirección sigue, se parte del parche, no de los scripts.

`medir-maq.py` solo mide a 844 px de alto: no ve lo de 320 × 568 («Ya pagué» bajo las pestañas), que midieron el agente de E3 y el escéptico a mano. Lo que **no** verifiqué ni el escéptico: el táctil, el gesto de atrás, el lector de pantalla, la letra del iPhone [NV]. Y una cosa que vi y los agentes no: E1 pasa los rótulos a minúsculas con la primera en mayúscula (el brief lo pedía) y E3 los deja en mayúsculas sostenidas; si se mezclan ideas de las dos, hay que elegir una [V capturas].

**Un número nuevo en pantalla.** `simulate` no se tocó, pero las tres muestran un porcentaje que ninguna reimplementación independiente revisa (regla 10): capital pagado ÷ (capital pagado + saldo). Y lo redondean distinto: E3 corta hacia abajo con tope de 99 %; E1 y E2 usan un decimal en el ancho [V esc]. Antes de la app: una regla de redondeo en el spec y una prueba independiente (regla 12).

---

## Lo que las tres piden decidir (y no decido yo)

1. **Barra de avance por deuda.** Las tres la ponen en la pestaña, a 2 o 4 px. `capturas-wilmer/B-funciones.md` (ítem 9) la propone **distinto**: primero en la hoja de cada deuda y en «Lo que debés, deuda por deuda», con la barra de 8 px que ya existe, y **después** de cuadrar con el estado de cuenta (porque «Ya pagué» arranca con intereses en 0 y la barra avanzaría de más). Mide desde que la deuda se anotó; no conoce el monto original (Tarjeta BAC 28 %, Popular 2 %, Carro 1 %). El gris de la barra vacía mide 1,48:1 sobre tarjeta y 1,39:1 sobre el fondo (`contraste.md`, V esc): con ese gris no se ve. ¿Fila, hoja, o nada hasta cuadrar?
2. **Tarjetas sin borde** (E1 y E3): 1,06:1 de día. ¿Sin borde, con una raya de 1 px (`--hair`), o como hoy?
3. **Rótulos**: «Tu próximo pago» (E1) o «TU PRÓXIMO PAGO» (hoy y E3).
4. **Qué se va de la vista en Hoy** con E1 y E2: la tarifa por hora (desaparece de la app), «Horas a casa» (queda solo en Progreso), el aviso de tasa supuesta (queda solo en la hoja de cada deuda) y la línea de cuotas. La tarifa y el aviso son parte de explicar las horas con honestidad; yo los dejaría en alguna parte a la vista [I].
5. **Iconos de interfaz dibujados en código** (E2): ¿cuentan como regla 8 o no?
6. **«Ya pagué» en albaricoque** (E3) o azul (hoy, E1, E2).
7. **«¿Cómo funciona esta pantalla?»** arriba (hoy, E3) o al final (E1, E2).
8. **Regla de redondeo del «% pagado»** y su prueba independiente.

---

## Recomendación (criterio, no dato) [I]

E1 como base, por dos razones que sí se sostienen: es el cambio más chico en código y no sacrifica el arte. Y con tres condiciones que salieron de medirla: devolverle a Hoy la tarifa por hora, el aviso de tasa y la línea de cuotas (o decidir que se van); limitar su CSS a las tres pestañas y mirar Progreso y las hojas; y «Tu plan» a 32 px para que no compita con «Debés en total». Lo que E1 **no** hace: bajar las palabras de la primera pantalla (sube de 44 a 48) ni mostrar las deudas de un vistazo.

E3 aporta lo que E1 no: la primera pantalla con menos palabras (30) y la tarjeta de arte. Pero «E3 sin el carrusel» deja a E3 sin lo único que subía las deudas, y la tarjeta de Hoy conserva el problema del SE (320 × 568). La salida que junta las dos viene de vanguardia 7: **el arte ocupa el espacio que lo urgente no usa**. Con un pago pendiente, Hoy como E1; cuando «Todo lo de este mes está pagado», la tarjeta de E3 a todo el ancho. En la prueba con personas, medir tareas («anotá el pago», «¿cuánto debés?»), no «¿te gusta?»: lo bonito perdona errores de uso (NN/g [V]).

E2 queda como referencia: enseña que Hoy cabe en una pantalla y que el scroll de Deudas puede ser la mitad. Sin arte, Homecoming pierde lo único que D no vio en ninguna app.

La síntesis de vanguardia (`vanguardia/SINTESIS-vanguardia.md` §5) llega a lo mismo (E1 de base, filas de E2 en Deudas, arte de E3 como premio) con dos cambios que acepto: las horas como la cifra grande de Hoy (ninguna de las tres lo hace; 6l D2-A ya lo decidió) y Deshacer y «Cancelar» antes que lo visual. Las horas de cada dirección son estimaciones de cada agente y no las verifiqué. El conteo «E1 6, E3 7» mezcla fuentes (lo de `iniciotest` y `qtest` en E3 lo corrió su agente; en E1, el escéptico): por eso digo «por poco» y la recomendación no se apoya en eso. Nada de esto se construye sin spec y sin tu visto bueno (regla 1), y lo arriesgado va primero a un enlace de prueba aparte (regla 12).

---

## Preguntas para vos (una por imagen)

1. `e-comparar-hoy-390-dia.jpg`: de las cuatro Hoy, ¿cuál abrirías todos los días?
2. `e1-hoy-390-dia.png` (E1): ¿te sirve que Hoy muestre solo el pago y un botón, y que las horas y lo que te queda bajen a dos tarjetas chicas, aunque la tarifa por hora se vaya?
3. `e2-hoy-390-dia.png` (E2): ¿preferís que todo sea una lista como WhatsApp, aunque Hoy, Deudas y Tu plata se queden sin dibujos?
4. `e3-hoy-390-noche.png` (E3): ¿querés el arte al frente, aunque haya que pedir dibujos nuevos y la tarjeta crezca? ¿O solo cuando todo el mes está pagado?
5. `e3-deudas-390-dia.png` (E3): ¿deudas en tarjetas que se pasan de lado, viendo una por vez, o en lista?
6. `e2-deudas-390-dia.png` (E2; en `e-comparar-deudas-390-dia.jpg` se ven E2 y E3): ¿una barra de avance por deuda en la pestaña, aunque el préstamo grande muestre «2 %», o primero en la hoja de cada deuda como propone B?

---

## Fuentes evaluadas

No hay fuentes externas nuevas en este frente. Entra lo que ya está evaluado en D (`D-veredicto.md` y sus informes), vanguardia 6 y 7, y lo que pediste en el encargo. Las notas de los tres agentes (`maquetas/E*/NOTAS.md`) son fuentes primarias de lo que midieron; las leí enteras y las contrasté con mis dos scripts y con las capturas. El escéptico (`escepticos/E-direcciones.md`, otro modelo) corrió las pruebas del repo contra las tres copias y midió palabras, altos, dónde empieza la primera deuda y qué tapa «Más abajo»; sus salidas están en su carpeta del scratchpad, no en git. Las estimaciones de horas son de cada agente y no las verificó nadie [I].

---

## Cómo llegué aquí

- **Supuse** que «dos o tres direcciones» pedía opciones distintas entre sí, no tres variantes de la misma; por eso una quita, una aplana y una agranda. Supuse también que «como WhatsApp, Instagram o Facebook» hablaba de lo intuitivo (tocar una fila, pasar tarjetas), no de copiar su estética.
- **Me corrigió el escéptico en lo que más pesa:** yo comparaba una lista supuesta de pruebas de E1 con una lista corrida de E3 y de ahí salía «lo que menos rompe»; con las pruebas corridas, E1 rompe un poco menos que E3 (6 contra 7) y E2 bastante más. Y di por «menos palabras» lo que en la primera pantalla son más. La recomendación sobrevive, pero con razones más chicas y dicha como criterio.
- **Pesé más** lo que se mide (desbordes, tokens, paridad, palabras, píxeles, pruebas corridas) que lo que se siente, y entre lo que se siente, lo que D encontró que la gente odia (perder lo que ya sabía usar) sobre lo que la gente dice que quiere.
- **Dudo** de la recomendación en dos puntos: el gusto (E3 de noche me gusta y eso no es un dato) y las horas (son estimaciones de agentes; la experiencia de v7.51 dice que las pruebas tardan más de lo que uno cree).
- **Skills:** revisé la lista; ninguno aplica (informe Markdown; las maquetas son copias HTML que no se publican).
- **Sesgos:** mi formación empuja hacia «menos es más» y al número grande con rótulo chico, estética de apps de EE. UU.; también me empujó a favorecer E1 (foco y aire) antes de tener los números, y el escéptico lo mostró. Lo compensé dejando E3 viva, dando a E2 el pro del scroll que le había negado y marcando la recomendación como criterio. La presión a quedar bien con vos pudo suavizar los contras; por eso cada maqueta trae su lista de contras con medidas, primero del agente, después del escéptico.
