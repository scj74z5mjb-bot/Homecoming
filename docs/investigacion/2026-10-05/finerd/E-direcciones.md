# E · Tres direcciones de interfaz, con maquetas en copia

Fecha: 2026-10-06. Para Wilmer. Lo construyeron tres agentes (uno por dirección) sobre copias de la v7.55 (`git archive e6f8b37 app`) en el scratchpad, con un brief escrito por el modelo que dirige (`maquetas/E-brief.md`). **`app/` del repo no se tocó.** Lo que queda en el repo: las capturas (`imagenes/e1-*`, `e2-*`, `e3-*`, `e-comparar-*`), las notas de cada maqueta y los scripts que la reproducen desde la v7.55 (`maquetas/E1`, `E2`, `E3`), y mis dos scripts de verificación (`maquetas/verificar-maq.py`, `medir-maq.py`).

Marcas: [V] medido en la copia o visto en la captura · [I] inferencia o gusto · [NV] no verificado.

**No comprobado en iPhone ni en Safari real.** Todo es Chromium a 390, 360 y 320 px; hay capturas en el WebKit de Playwright (motor de Safari en Linux, sin la letra del iPhone ni el táctil). Lo que digo del movimiento sale del código, no de un teléfono.

---

## Lo esencial

- Las tres direcciones atacan lo que D encontró «por debajo» (palabras por pantalla y pulido) y traen un patrón que ninguna app mostró: el avance por deuda. Ninguna toca la paleta, el logo, la barra de pestañas ni la matemática [V, verificación propia abajo].
- **E1 «Un número» (foco y aire)**: lo más barato (9–13 h) y lo que menos rompe; Hoy queda casi en una pantalla; se queda el arte. Pierde contexto en Hoy (el monto de la deuda y «Horas a casa» bajan un toque).
- **E2 «Lista» (WhatsApp)**: lo más familiar y lo que más cabe de un vistazo; lo más caro (22–32 h) porque cambia el dibujo de tres pestañas y rompe más pruebas; **pierde el arte en Hoy y Deudas**, a propósito.
- **E3 «Arte adelante» (Instagram)**: lo más distinto de cualquier banco, sobre todo de noche; 14–20 h más arte nuevo por pedir a ChatGPT; el carrusel esconde deudas y «Ya pagué» queda bajo las pestañas en un iPhone SE de 2016 (320 × 568).
- **Mi recomendación** [I]: E1 como base, ya; probar con 5 personas la tarjeta de Hoy de E3 (arte a todo el ancho) como variante; de E2 tomar solo la idea de que cada cosa secundaria sea una fila de una línea, que E1 ya hace en parte. La barra de avance por deuda (las tres la traen) es una decisión aparte: mide desde que se anotó en la app, y un préstamo grande sale «2 %».
- Lo que no sé: cómo se siente cualquiera de las tres con el dedo, con la letra del iPhone y con el gesto de atrás. Eso solo se sabe en tu teléfono, con un enlace de prueba aparte.

---

## De dónde salen

Lo que pediste: «bonita, sencilla, directa, intuitiva, dinámica, moderna, timeless»; «intuitivas, como WhatsApp, Instagram o Facebook»; «la menor cantidad de palabras». Lo que D encontró y las tres aprovechan: número grande con rótulo chico; listas con icono, título, bajada gris y monto a la derecha (bancos ticos, Monzo, finerd); la fila que es barra (finerd); ✓ de «listo»; tono de persona; lo que la gente odia: gris pálido, ventas en la barra, mover las cosas de lugar. Lo que casi nadie hace (horas, plan al centro) y lo único que no vimos en ninguna app (arte propio con historia tica): hay que cuidarlo (`D-veredicto.md`).

Las reglas del brief que las tres cumplen [V]: tokens de `:root` intactos (claro y oscuro), logo y barra intactos, regla 8 (el código no dibuja: E3 reusa el arte existente como provisional y escribe el prompt), regla 7 (paridad ES/EN), regla 5 (sin `(?<`), sin desborde a 320/360/320 día y noche, sin errores de consola, matemática sin tocar, ediciones exactas (cada texto a reemplazar aparece una sola vez).

Para comparar: `imagenes/e-comparar-hoy-390-dia.jpg`, `e-comparar-hoy-390-noche.jpg`, `e-comparar-deudas-390-dia.jpg`, `e-comparar-plata-390-dia.jpg` (v7.55 · E1 · E2 · E3, lado a lado, 390 px).

---

## E1 · «Un número» (foco y aire)

**Idea.** Una cosa por pantalla: lo primero que se ve es un número y un botón. Lo demás, filas cortas o tarjetas chicas.

**Qué se ve** (`imagenes/e1-hoy-390-dia.png`, `e1-hoy-390-noche.png`, `e1-deudas-390-dia.png`, `e1-plata-390-dia.png`, `e1-hoy-320-dia.png`):
- Hoy: «Tu próximo pago» con el número a 56 px, «Tarjeta BAC · Toca pagar el 5.» en una línea, «Ya pagué» y la puerta. «¿Te cayó plata extra?» es una fila. Abajo, dos tarjetas chicas lado a lado: «Tu deuda, en horas de trabajo · 1,935 h» y «Hasta que te paguen · ₡41,292 · Te quedan hasta el 24». A 320, en columna. «¿Cómo funciona esta pantalla?» bajó al final [V].
- Deudas: «Debés en total» a 40 px (no cabe a 56 con 8 cifras), «Tu plan» a 55; las filas de deudas con una barra fina de avance debajo del nombre [V].
- Tu plata: «Lo que te queda» a 56 [V].
- Rótulos a 14 px sin mayúsculas sostenidas; tarjetas sin borde ni sombra, radio 20, 24 px de aire; entrada con fundido de 160 ms escalonado, nada con «reducir movimiento» [V código].

**Qué cambió.** Un bloque de CSS al final del `<style>` y unas 15 líneas en las funciones que dibujan (`vToday`, `vDebts`, `moneyTop`, `vSavings`); dos ayudantes que solo leen datos. Sin textos nuevos (862 claves ES y 862 EN, igual que la base) [V]. Detalle: `maquetas/E1/NOTAS.md`.

**Pros** [V salvo marca]
- Se lee de un vistazo: pago, botón, listo. Cumple «la menor cantidad de palabras».
- Hoy cabe casi entero en una pantalla a 390; «Más abajo» solo para las dos tarjetas chicas.
- Las deudas muestran avance sin abrir nada (la barra), con datos que ya existen.
- Es lo más chico: un bloque de CSS y un puñado de líneas; la matemática ni se toca.
- Día, noche, 320, 360, 390: sin desborde, sin errores.

**Contras**
- En Deudas compiten dos números grandes: «Tu plan» (₡520,000 a 55 px) se ve más grande que «Debés en total» (₡16,220,000 a 40 px) porque tiene menos cifras [V]. Arreglo posible: «Tu plan» a 32 px; lo decidís vos.
- De día, las tarjetas sin borde casi no se distinguen del fondo (`--card` #FBF8F1 sobre #F6F1E7). Es aire a propósito, pero a alguien mayor o con el brillo bajo le puede costar [V/I].
- Hoy pierde contexto: el monto de la deuda, lo que vale la hora y «Horas a casa» ya no se ven sin tocar. El aviso de tasa supuesta también se va a la hoja; hoy es información honesta que se ve sin tocar [V].
- Las puertas de las tarjetas chicas se parten en dos renglones a 390 y 360 («Ver deuda / por deuda») [V].
- El número cambia de tamaño según cuántas cifras tenga (56 → 40 px) [V].

**Costo para llevarlo a la app, con pruebas: 9–13 h.** Spec y tu visto bueno 1 h; CSS y dibujo 2 h; pruebas (ajustar las que se rompen y una nueva que falle con v7.55) 4–6 h; revisores 1–2 h; iPhone 1 h; subir el caché.

**Qué rompe (pruebas del repo, por nombre; el agente no las corrió, buscó los selectores):** `hoytest.py` (`#hoursCard .runway` y el orden), `v725test.py` («Horas a casa»), `achtest.py` (carretes de Hoy), `v727test.py` y `v751/r7-08.py` (`#untilCard` tocable), `v729test.py` (recorrido y `#view .how`), `margenestest.py` (aire 24 en vez de 22), `botonestest.py` (dos puertas lado a lado), quizá `journey.py` e `invariantes.py`. Las de matemática, respaldo y seguridad no cambian [I].

**Arte.** Ninguno nuevo. La billetera chica se quitó de la tarjeta de «Hasta que te paguen».

---

## E2 · «Lista» (WhatsApp)

**Idea.** Todo es una lista de filas, como un chat: círculo con icono, título, bajada gris, monto a la derecha, flecha. Sin tarjetas. La gente ya sabe tocar una fila.

**Qué se ve** (`imagenes/e2-hoy-390-dia.png`, `e2-deudas-390-dia.png`, `e2-plata-390-noche.png`, `e2-hoy-320-dia.png`):
- Hoy: fila destacada «Tarjeta BAC · Toca pagar el 5. · ₡140,000» con borde izquierdo azul; «Ya pagué» de ancho completo; filas «Ver los 3 pagos del mes», «¿Te cayó plata extra?», «Tu deuda, en horas de trabajo · 1,935 h» (bajada ₡16,220,000), «Hasta que te paguen · ₡41,292» (bajada «hasta el 24»), «¿Cómo funciona esta pantalla?». **Cabe entero en una pantalla a 390** [V].
- Deudas: «Debés en total» a 44 px como cabecera; una fila por deuda con «toca pagar el 15 · ₡165,000 al mes», el saldo y una barra de 2 px; «Tu plan» es una fila que se despliega con todo lo de antes adentro [V].
- Tu plata: «Lo que te queda» a 44; «Cuando te pagan» con icono y ✓ en círculo; el ahorro es una fila con el chanchito a 40 px [V].
- Deslizar una fila de deuda a la izquierda muestra «Ya pagué» (funciona con mouse en Chromium; con dedo, [NV]) [V].

**Qué cambió.** CSS al final del `<style>`; 9 iconos de trazo (tres son los de la barra); `lrow()` y `debtPct()`; `vToday`, `vDebts`, `moneyTop`, `vSavings`; un oyente de `pointerdown/move`. Una clave nueva en los dos idiomas (`until_to`, 863/863) [V]. Ojo: la fila de deuda pega `due_day` + « · » + `per_mo_amt`; la app ya lo hace así en «Tus deudas», pero para llevarlo a la app conviene una clave entera (regla 7) [V notas]. Detalle: `maquetas/E2/NOTAS.md`.

**Pros**
- Es lo más parecido a WhatsApp: no hay nada que aprender [I].
- Hoy entero en una pantalla; antes «Más abajo» tapaba las horas [V].
- Montos alineados a la derecha, se comparan de un vistazo; así lo hacen los bancos ticos y Monzo [V D2/D3].
- Las tres deudas se ven sin bajar, con su avance [V].
- La matemática no se tocó [V].

**Contras**
- **Pierde el arte en Hoy y Deudas.** Es lo que más distingue a Homecoming (D: nadie en finanzas cuenta una historia con dibujos de su país); sin arte se parece a cualquier app de banco [V/I].
- La barra casi no se ve en préstamos grandes: Popular 2 %, Carro 1 % [V]; y en Progreso ya hay una barra de avance total, así que no es «sin avance», es «sin avance por deuda» [V código].
- Mucho negrita: 17 px semibold en cada título; a 320, dos títulos ocupan dos líneas [V].
- «Tu plan» plegado esconde el orden de ataque y «¿Y si…?»; quien no toque la fila no lo ve nunca [V/I].
- El recorrido se rompe (`TIPS` busca `#planHead` y `#payOrder .row-btn`) [V].
- Deslizar es un gesto escondido: nadie sabe que existe si no se le muestra [I].
- El chanchito a 40 px no se entiende, sobre todo de noche [V].

**Costo: 22–32 h.** CSS y tres funciones con ediciones exactas, `TIPS`, clave entera, chanchito 6–8 h; deslizar con dedo de verdad (scroll vertical, Deshacer, lector de pantalla con acción alternativa) 4–6 h; pruebas que se rompen 8–12 h; revisores e iPhone 4–6 h.

**Qué rompe:** `botonestest.py`, `margenestest.py` (buscan `.card` y `.door`), `hoytest.py`, `v725test.py`, `v727test.py`, `v729test.py`, `v734test.py` (filas `.row-btn`, `#payOrder`, «Tus deudas», el recibo), `journey.py`, `invariantes.py`, `achtest.py`, probablemente `v751test.py`. Es la que más rompe [V por nombre].

**Arte.** Ninguno nuevo; si se adopta, un icono de 40 px del ahorro recortado del chanchito aprobado.

---

## E3 · «Arte adelante» (Instagram)

**Idea.** La ilustración manda: el número vive sobre el arte; las deudas son tarjetas que se pasan de lado.

**Qué se ve** (`imagenes/e3-hoy-390-dia.png`, `e3-hoy-390-noche.png`, `e3-deudas-390-dia.png`, `e3-plata-390-dia.png`, `e3-deudas-320-dia.png`):
- Hoy: la ventana a todo el ancho de la tarjeta, recortada arriba, con un velo que va de transparente a `--hero` al 85 % donde empieza el texto; «TU PRÓXIMO PAGO», ₡140,000 a 56 px, «Ya pagué» en albaricoque (`--apricot`, letra `--on-apricot`), la puerta debajo [V]. De noche es la captura más bonita de las tres maquetas [I].
- Deudas: «Debés en total» igual; debajo, «Tus deudas» como carrusel con `scroll-snap`: una tarjeta por deuda al 86 % del ancho, franja de 6 px con el color de su pedazo del anillo, nombre, saldo a 32 px, «toca pagar el 5», barra de 4 px y «28% pagado»; puntitos y «+ Agregar una deuda». «Tu plan» queda igual [V].
- Tu plata: «Lo que te queda» con la mesa y la billetera de fondo; la franja del dibujo es más baja que en Hoy (32 % del ancho; a menos de 360 px, 24 %), porque con la misma altura el consejo del recorrido no cabía a 390 × 664 ni a 320 × 568 [V].
- Parallax de 10 px al bajar (nada con «reducir movimiento»); el arte es provisional (el existente estirado) [V código].

**Qué cambió.** CSS al final del `<style>`; `v.dataset.tab` en `render()` para que el CSS sepa la pestaña; un oyente de scroll pasivo; `vToday`, `vDebts`, `moneyTop`. Una clave nueva en los dos idiomas: `e3_pct` «{pct}% pagado» / «{pct}% paid» (863/863) [V]. Detalle y prompt de arte: `maquetas/E3/NOTAS.md`.

**Pros**
- Es lo que ninguna app de plata hace: arte propio con historia tica al frente; «bonita, moderna» y distinta de un banco [V/I].
- La cifra manda (56 px sobre el dibujo) y «Ya pagué» en albaricoque no se confunde con los botones azules [V].
- En Deudas las deudas suben: la primera que se toca empieza en y = 498 (en la base, 1245); la página baja de 2401 a 2226 px [V].
- El color de cada tarjeta es el de su pedazo del anillo: se reconoce de una pantalla a otra [V].
- Casi sin texto nuevo; matemática intacta [V].

**Contras**
- **El carrusel esconde deudas**: se ve una y un pedacito de otra; con 6 hay que pasar 5 veces, y se pierde compararlas de un vistazo [V].
- Se pierde el mínimo o la cuota y la tasa de cada deuda en la pestaña (quedan en la hoja), y la línea «Compras a cuotas: ₡X al mes» [V].
- «% pagado» puede desanimar: cuenta solo el capital pagado desde que se anotó en la app; el Popular sale «2 %» tras dos cuotas [V]. Hay que probarlo con personas.
- El arte provisional sufre: recortado a la fuerza, el velo lava la taza y el alféizar; el definitivo tiene que dejar libre el 40 % de abajo (ver prompt) [V].
- La tarjeta de Hoy crece (282 → 433 px a 390) y **a 320 × 568 «Ya pagué» queda abajo de las pestañas** (termina en y = 552; las pestañas empiezan en 488). En la base se veía [V].
- «Más abajo» cae sobre «Toca pagar el 5.» a 360 y 390 y sobre «Tus deudas» a 320 y 360; esquiva botones, no texto (lógica de la app, no de la maqueta) [V].
- Teclado y lector: las tarjetas se alcanzan con Tab, pero falta que el carrusel siga al foco y diga «2 de 3» [V].
- Parallax: sutil, no se ve en capturas, y en iPhone un oyente de scroll puede trabarse; aporta poco [I].
- Peso: el arte definitivo son 4 imágenes nuevas (ventana y mesa, día y noche) en un `index.html` que ya pesa ~5,3 MB [V ESTADO].
- Toca el techo de arte en una pantalla diaria: ≈20 % de la pantalla contra ≈1 % en v7.55 (umbral para probar, no hecho; vanguardia 7). Las apps de plata con dibujo lo ponen en mensajes y momentos, no encima del saldo; donde el arte manda siempre, el personaje es el producto (Finch, Duolingo) [R/V · I].
- `color-mix` pide Safari 16.2 o más; en uno viejo el velo queda al 100 % (se lee igual, se ve menos arte) [V].

**Costo: 14–20 h, más el arte.** Spec 1 h; CSS y dibujo bien hechos 2–3 h; carrusel accesible 2 h; parallax medido o quitado 1 h; arte (pedir, integrar día y noche con `herramientas/noche_nueva.py`, medir peso) 2–3 h más tu tiempo; pruebas 4–6 h; revisores 1–2 h.

**Qué rompe (corrido, no supuesto):** el agente corrió las pruebas del commit de la copia (v7.55) contra E3 y contra la base, en el mismo contenedor; lo que falla en los dos lados es del entorno. **Se rompen con E3 y en la base pasan:** `botonestest` (las tarjetas 2 y 3 del carrusel salen «fuera de pantalla»; están ahí a propósito: la prueba necesita una excepción para el scroll horizontal), `v727test` (4 casos que buscan `.row-btn[data-action=dhist] .name small`; con los selectores del carrusel pasan, pero esa versión la escribió el mismo agente), `v729test` (se corta al tocar la fila que ya no existe), **`cuotastest` (pérdida real: la línea «Tus cuotas · ₡115,000 al mes» no está en el carrusel)**, `iniciotest` (18 casos que leen nombres con `[data-action=dhist] .name`), `qtest` (4 casos que leen nombres y saldos de las filas) y `v751/r2-04`; `tourtest` parte `tuplan` pasa después de bajar la franja de Tu plata. **Pasan igual que en la base:** `v725test`, `v734test`, `etiquetadtest`, `achtest`, `anillotest`, `hoytest`, `invariantes` (863 claves, es = en) y `journey` (JSON idéntico). **Fallan igual en los dos lados** (entorno): `stktest`, `primerusotest`. No corridas: `mathcheck` (la matemática no se tocó), `wiztest`, `onbtest`, `nametest`, `v710`, `margenestest`, `campostest`, `v740test`, presupuesto y respaldo [V salidas en `maquetas/E3`, `pruebas-salida*` en el scratchpad].

**Arte (regla 8).** Dos dibujos de 780 × 480, día y noche, con la paleta del arte, lo importante arriba y el 40 % de abajo tranquilo (ahí va el texto): la ventana para Hoy y la mesa con la billetera para Tu plata. El prompt completo está en `maquetas/E3/NOTAS.md`. La noche también puede salir de `herramientas/noche_nueva.py`, como el resto del arte; lo decidís vos.

---

## Las tres, lado a lado

| | E1 · Un número | E2 · Lista | E3 · Arte adelante |
|---|---|---|---|
| Palabras en Hoy a 390 (primera pantalla, antes 42) | menos: sin tarifa por hora, sin «Horas a casa», sin aviso de tasa, sin «¿Cómo funciona?» arriba | menos: lo mismo, en filas de una línea | igual que la base salvo el subtítulo: sigue «¿Cómo funciona?» arriba |
| Hoy cabe en una pantalla a 390 | casi (faltan las dos tarjetas chicas) | sí | no (la tarjeta creció) |
| Arte en Hoy y Deudas | sí (el de hoy) | **no** | sí, al frente; pide arte nuevo |
| Avance por deuda | barra de 2 px en la fila | barra de 2 px en la fila | barra de 4 px y «% pagado» en cada tarjeta |
| Deudas de un vistazo | sí (lista) | sí (lista) | **una por vez** (carrusel) |
| Textos nuevos | 0 | 1 (`until_to`) | 1 (`e3_pct`) |
| Lo que más la distingue | aire y foco | familiar | identidad |
| Riesgo más grande | tarjetas casi invisibles de día; dos números compiten en Deudas | se parece a un banco; rompe el recorrido | esconde deudas; «Ya pagué» bajo las pestañas en SE 2016; arte por pedir |
| Horas, con pruebas | 9–13 | 22–32 | 14–20 + arte |
| Pruebas que rompe | 8–9 (por nombre, sin correr) | 11–12 (por nombre, sin correr) | 7 corridas que fallan, 1 pérdida real (`cuotastest`), 8 pasan igual que la base |
| Día y noche, 320/360/390, sin desborde ni errores | ✓ | ✓ | ✓ (las tarjetas 2 y 3 del carrusel quedan a la derecha a propósito) |

---

## Verificación propia (aparte de la de los agentes)

Dos scripts míos, en `maquetas/`, corridos sobre las tres copias [V]:

- `verificar-maq.py`: la línea `const WEBP=` tiene el mismo md5 que en la v7.55 (**ninguna maqueta tocó el arte**); los 70 tokens CSS (`--…`, claro y oscuro) tienen los mismos valores que la base y no hay tokens nuevos; `I18N.es` e `I18N.en` tienen el mismo número de claves y ninguna suelta (E1 862/862, E2 863/863, E3 863/863); no hay `(?<`; `sw.js` y los demás archivos de `app/` son idénticos a la base. Resultado: las tres pasan.
- `medir-maq.py`: Hoy, Deudas y Tu plata a 320, 360 y 390, de día y de noche (18 casos por maqueta): `scrollWidth <= innerWidth`, ningún botón, puerta, fila ni número grande fuera de la pantalla, ningún `.big` recortado por dentro, cero errores de consola. Resultado: E1 18/18, E2 18/18, E3 18/18 (las únicas «cortadas» son las tarjetas 2 y 3 del carrusel, que viven a la derecha dentro de su contenedor, como debe ser). E3 cambió después de mi primera pasada (la franja de Tu plata bajó para que pasara `tourtest`): volví a correr las dos verificaciones sobre la copia final y dan lo mismo.
- **La medición puede fallar:** con `--romper` (número grande a 90 px sin partir), E1 da `scrollWidth` 407, 521 y 474 a 320 y marca los `.big` cortados. Los agentes también lo probaron en las suyas (E1: 56 px fijos → 341; E2: botones 16 px afuera con el plan abierto, que después arreglaron; E3: `overflow:visible` → 766).

Lo que **no** verifiqué: el táctil, el gesto de atrás, el lector de pantalla y la letra del iPhone [NV]. Y una cosa que vi y los agentes no: E1 pasa los rótulos a minúsculas con la primera en mayúscula (el brief lo pedía) y E3 los deja en mayúsculas sostenidas; si se mezclan ideas de las dos, hay que elegir una [V capturas].

---

## Lo que las tres piden decidir (y no decido yo)

1. **Barra de avance por deuda.** Las tres la traen (`capturas-wilmer/B-funciones.md` la propone como ítem 9, **después** de cuadrar con el estado de cuenta, porque «Ya pagué» arranca con intereses en 0 y la barra avanzaría de más). Mide capital pagado ÷ (capital pagado + saldo) desde que la deuda se anotó; no conoce el monto original. Con el ejemplo: Tarjeta BAC 28 %, Popular 2 %, Carro 1 %. Ojo: el gris de la barra vacía mide 1,48:1 (`contraste.md`); con ese gris no se ve. ¿Va en la fila, en la hoja de la deuda, o no va hasta cuadrar con el estado de cuenta?
2. **Tarjetas sin borde** (E1 y E3). Más aire, menos límite visible de día. ¿Sin borde, con una raya de 1 px (`--hair`), o como hoy?
3. **Rótulos**: «Tu próximo pago» (E1) o «TU PRÓXIMO PAGO» (hoy y E3).
4. **Qué baja un toque en Hoy**: el monto de la deuda, la tarifa por hora, «Horas a casa» y el aviso de tasa supuesta (E1 y E2 los mandan a la hoja). El aviso de tasa es honestidad a la vista; yo lo dejaría visible en alguna parte [I].
5. **«Ya pagué» en albaricoque** (E3) o azul (hoy, E1, E2).
6. **«¿Cómo funciona esta pantalla?»** arriba (hoy, E3) o al final (E1, E2).

---

## Recomendación [I]

E1, ahora, como base: es lo más barato, lo que menos rompe, ataca las tres cosas «por debajo» de D y no sacrifica el arte. Antes de cerrarla, tres ajustes que salieron de mirarla: «Tu plan» a 32 px para que no compita con «Debés en total»; decidir qué pasa con el aviso de tasa supuesta; y probar las tarjetas sin borde en tu iPhone con el brillo bajo.

E3 no se descarta: la tarjeta de Hoy con el arte a todo el ancho (sobre todo de noche) es lo más «Homecoming» que salió. Yo la probaría con 5 personas como variante de E1, con arte nuevo hecho para eso, y sin el carrusel (que esconde deudas). Y hay una forma de tener las dos sin pelear (vanguardia 7, idea para el spec): **el arte ocupa el espacio que lo urgente no usa**. Con un pago pendiente, Hoy como E1; cuando «Todo lo de este mes está pagado», la tarjeta de E3 a todo el ancho. El dibujo grande se vuelve premio y nunca tapa «Ya pagué». En la prueba con personas, medir tareas («anotá el pago», «¿cuánto debés?»), no «¿te gusta?»: lo bonito perdona errores de uso (NN/g [V]).

E2 la dejaría como referencia de filas: enseña que cada cosa secundaria cabe en una línea con el monto a la derecha, y que «Hoy cabe en una pantalla» es posible. Pero sin arte, Homecoming pierde lo que D dice que nadie más tiene.

Nada de esto se construye sin spec y sin tu visto bueno (regla 1), y lo arriesgado va primero a un enlace de prueba aparte (regla 12).

---

## Preguntas para vos (una por imagen)

1. `e-comparar-hoy-390-dia.jpg`: de las cuatro Hoy, ¿cuál abrirías todos los días?
2. `e1-hoy-390-dia.png` (E1): ¿te sirve que Hoy muestre solo el pago y un botón, y que las horas y lo que te queda bajen a dos tarjetas chicas?
3. `e2-hoy-390-dia.png` (E2): ¿preferís que todo sea una lista como WhatsApp, aunque Hoy y Deudas se queden sin dibujos?
4. `e3-hoy-390-noche.png` (E3): ¿querés el arte al frente, aunque haya que pedir dibujos nuevos y la tarjeta crezca?
5. `e3-deudas-390-dia.png` (E3): ¿deudas en tarjetas que se pasan de lado, viendo una por vez, o en lista?
6. `e1-deudas-390-dia.png` (E1 y E2): ¿una barra de avance por deuda, aunque el préstamo grande muestre «2 %»?

---

## Fuentes evaluadas

No hay fuentes externas nuevas en este frente. Entra lo que ya está evaluado en D (`D-veredicto.md` y sus informes) y lo que pediste en el encargo. Las notas de los tres agentes (`maquetas/E*/NOTAS.md`) son fuentes primarias de lo que midieron; las leí enteras y las contrasté con mis dos scripts y con las capturas. Las estimaciones de horas son de cada agente y no las verifiqué: tomalas como orden de magnitud [I].

---

## Cómo llegué aquí

- **Supuse** que «dos o tres direcciones» pedía opciones distintas entre sí, no tres variantes de la misma; por eso una quita, una aplana y una agranda. Supuse también que «como WhatsApp, Instagram o Facebook» hablaba de lo intuitivo (tocar una fila, pasar tarjetas), no de copiar su estética.
- **Pesé más** lo que se mide (desbordes, tokens, paridad, palabras, píxeles) que lo que se siente, y entre lo que se siente, lo que D encontró que la gente odia (perder lo que ya sabía usar) sobre lo que la gente dice que quiere.
- **Dudo** de la recomendación en dos puntos: el gusto (E3 de noche me gusta y eso no es un dato) y las horas (son estimaciones de agentes; la experiencia de v7.51 dice que las pruebas tardan más de lo que uno cree).
- **Sesgos:** mi formación empuja hacia «menos es más» y al número grande con rótulo chico, estética de apps de EE. UU.; lo compensé dejando E3 (más arte, más calor) viva como variante y marcando que E2 pierde identidad. Y la presión a quedar bien con vos pudo suavizar los contras; por eso cada maqueta trae su lista de contras con medidas, escrita primero por el agente y revisada por mí.
