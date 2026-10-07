# Maqueta F3 · «Arte que se encoge» (E3 sin perder información)

> **Ojo (6 oct):** esta nota se escribió **antes** de igualar las tres maquetas. La sección «Igualada el 6 oct», al final, manda donde se contradice con lo de arriba; lo que ya no vale está listado ahí.

Copia: `scratchpad/maq-F3/app/` (sale de `maq-E3/app`, que sale de `copia/app`, v7.55). El `app/` del repo no se tocó. Sin git, sin publicar.
Parche contra v7.55 sin la línea `const WEBP=`: `index.html.patch` (comprobado: aplicado a la base da la copia exacta; `patch --dry-run` limpio).
**No comprobado en iPhone ni en Safari real.** El WebKit de Playwright da lo mismo que Chromium en la banda (sticky, 200 → 64 px), pero no es el iPhone.

## Respuesta corta: ¿se resolvió el problema de E3 en 375 × 667?
**Sí en Hoy y en Deudas, con condiciones; no a 320 × 568 (las cajitas no caben).** Medido con la regla del brief: un elemento cuenta como visible si su rectángulo entero queda arriba de la barra de pestañas (y = 587 a 375 × 667).

| 375 × 667, sin bajar | E3 | F3 |
|---|---|---|
| Hoy · la cifra de horas | **no**: está en y = 807–831 y las pestañas empiezan en 587 | **sí**: banda 113–273 |
| Hoy · tarjeta del pago | no entera (falta 69 px); el botón «Ya pagué» sí, justo (533–584) | **sí**, entera 283–427, botón 298–349 |
| Hoy · «Hasta que te paguen» | no (está en y = 1015–1193) | **sí**, cajita 437–579 (sobran 8 px) |
| Hoy · cajita «Horas a casa» | no existe | **sí**, 437–579 |
| Deudas · «Debés en total» | sí (258–465) | **sí** (113–238) |
| Deudas · una deuda entera con su saldo | **no**: la primera tarjeta falta 111 px y su saldo 28 | **sí**: sobre 250–446, saldo 291–337, «Ya pagué» 380–432 |
| Deudas · «+ Agregar una deuda» | no (falta 190 px) | **sí** (535–581) |

Ni a 390 × 844 mostraba E3 las horas sin bajar (la cifra está en y = 816–840 y las pestañas empiezan en 764). F3 las muestra a 390 × 844 y a 375 × 667 (a 320 × 568 también: banda 113–273).

**Lo que costó** (hay que decirlo): a menos de 700 px de alto la fecha («Hoy es lunes 5 de octubre.») se esconde, el título baja de 34 a 26 px, los espacios se aprietan 2–4 px y la banda mide 160 en vez de 192; y las cajitas no llevan la puerta de texto (toda la cajita se toca, con ›). Sin los apretones de las pantallas bajas, a 375 × 667 faltaban 16 px para ver las cajitas enteras (medido antes de agregarlos, ya sin la puerta de texto). El margen que queda es de 8 px: no aguanta ni una línea más (un nombre largo, la letra grande del sistema). Y todo esto mide el viewport de 667; Safari con sus barras deja menos (no medido).
A 320 × 568 se ven la banda y el pago con su botón (la tarjeta termina en 486, las pestañas empiezan en 488: sobran 2 px), pero las cajitas empiezan en 496: **no se ven**. Con 568 px de alto, banda de 160 + pago + cajitas no caben aunque se aprieten más; habría que achicar la banda a ~100 px o quitar algo.

## ¿Qué se ve sin bajar? (medidas completas, modo claro; de noche las cajas son las mismas)
Arriba de las pestañas: y = 764 (390 × 844), 587 (375 × 667), 488 (320 × 568). «sí» = el rectángulo entero está arriba de las pestañas. Salen de `tools/visible.py` (salidas en `medidas/`).

**Hoy**
| elemento | 390 × 844 | 375 × 667 | 320 × 568 |
|---|---|---|---|
| Horas (la banda) | sí · 162–362 | sí · 113–273 | sí · 113–273 |
| Tarjeta del próximo pago | sí · 374–529 | sí · 283–427 | sí · 283–486 |
| Botón «Ya pagué» | sí · 393–445 | sí · 298–349 | sí · 384–435 |
| Cajita «Horas a casa» | sí · 541–688 | sí · 437–579 | no (falta 149 px) · 496–637 |
| Cajita «Hasta que te paguen» | sí · 541–688 | sí · 437–579 | no (falta 149 px) · 496–637 |
| Fila «¿Te cayó plata extra?» | sí · 696–740 | no (falta 42 px) | no (falta 199 px) |

**Deudas** (demo de 3 deudas)
| elemento | 390 × 844 | 375 × 667 | 320 × 568 |
|---|---|---|---|
| «Debés en total» | sí · 180–305 | sí · 113–238 | sí · 113–254 |
| Primer sobre entero | sí · 321–531 | sí · 250–446 | sí · 266–462 |
| Saldo del primer sobre | sí · 366–412 | sí · 291–337 | sí · 307–353 |
| «Ya pagué» del primer sobre | sí · 464–515 | sí · 380–432 | sí · 397–448 |
| Puntitos y «1 de 3» | sí · 541–562 | sí · 456–477 | no (falta 5 px) |
| «Ver todas en lista» | sí · 564–608 | sí · 479–523 | no (falta 51 px) |
| «+ Agregar una deuda» | sí · 620–666 | sí · 535–581 | no (falta 109 px) |
| sobres enteros / asomando / total | 1 / 1 / 3 | 1 / 1 / 3 | 1 / 1 / 3 |

**Tu plata**
| elemento | 390 × 844 | 375 × 667 | 320 × 568 |
|---|---|---|---|
| Banda «Lo que te queda» | sí · 188–388 | sí · 113–273 | sí · 113–273 |
| «Por semana…» | sí · 400–453 | sí · 283–336 | sí · 283–336 |
| Primer renglón de «Cuando te pagan» | sí · 580–679 | sí · 464–562 | no (falta 74 px) |

Ojo: la píldora «Más abajo» (lógica de la app, no la toqué) flota arriba de las pestañas durante unos 6 segundos y tapa un pedazo de las cajitas o del primer renglón; las medidas son de cajas, no de píxeles sin tapar. Las capturas `capturas-limpias/` la esconden; las de `capturas/` no.

## La banda que se encoge (medida)
Altura de la banda (lo que se ve, de borde de arriba a su borde de abajo; en el layout siempre mide lo mismo porque es `sticky` con `top` negativo):

| pantalla | en reposo | a la mitad (p ≈ 0,5) | pegada arriba |
|---|---|---|---|
| 390 × 844 | **200 px** | 132 px | **64 px** |
| 375 × 667 | **160 px** | 112 px | **64 px** |
| 320 × 568 | **160 px** | 112 px | **64 px** |

- **Con los datos de ejemplo, Hoy a 390 × 844 no se puede bajar 300 px**: la página mide 910 px y `window.scrollTo(0,300)` se queda en 66; la banda sigue en 200 porque ni siquiera toca el borde de arriba (no hay nada que ganar: todo cabe). A 375 × 667 la página mide 799, baja 132 y la banda queda en 141 px al final; a 320 × 568 llega a 64. Para ver el 64 a 390 hay que tener más contenido abajo: las capturas `capturas-banda/hoy-*` usan Hoy con la tarjeta del nombre (usuario sin nombre) y el consejo del pago hecho (la página mide 1307), y ahí `scrollTo(0,300)` sí llega y la banda mide 64. En Tu plata (página de 2832 px) baja en los tres tamaños.
- **Cómo funciona:** la banda es un solo elemento (`.f3-band`, un botón si hay deuda) con `position:sticky` y `top` = 64 px − su alto (negativo): sube con la página hasta que solo se le ven los 64 de abajo y ahí se queda. El resto lo hace `--p` (0 a 1), que un solo oyente de scroll pasivo (con `requestAnimationFrame`) calcula con `getBoundingClientRect`: la cifra se escala de 100 % a 45 % (de 56 a 25 px), el rótulo baja a pegarse a ella, el dibujo se corre hacia abajo para que el sol quede dentro de la tira, y el velo cambia de «abajo, de arriba a abajo» a «izquierda, de izquierda a derecha» para que el dibujo se asome a la derecha.
- **Con «reducir movimiento»** (`emulate_media(reduced_motion='reduce')`): la banda nace de 64 px, con la cifra a 25 px y el dibujo corrido, y no cambia: medido 64 px en todas las posiciones (`medidas/medidas-banda-hoy-reducir.txt`; capturas en `capturas-reducir/`). **Decisión mía:** sigue pegada arriba (la cifra siempre a la vista); si Wilmer entiende «no se mueve» como «que no se pegue», es borrar un `position:sticky`.
- Sin parallax: E3 tenía uno de 10 px que no se veía en ninguna captura; el movimiento de F3 es el que se encoge.

## Qué cambió (todo en `app/index.html`; líneas de la copia)
- **CSS, líneas 454–534**: el bloque de E3 se reemplaza por uno de F3 (el `.e3-hero` ya no existe). Solo tokens que ya existen (`--hero`, `--cta`, `--accent`, `--apricot`, `--on-apricot`, `--card`, `--hair`, `--line`, `--muted`, `--text`, `--green`, `--ring-1…6`); `:root` no cambió. Ningún color escrito a mano (ningún `#hex` en las líneas agregadas). Rótulos de 14 px sin mayúsculas sostenidas en Hoy, Deudas y Tu plata (como E1). Lo nuevo:
  - `.f3-band` (banda), `.f3-art`/`.f3-pic` (el dibujo, que se corre), `.f3-txt` (rótulo y cifra), `.f3-chev`; con `@media (prefers-reduced-motion:reduce)` nace chica.
  - `.f3-pay` (pago compacto), `.f3-duo` + `.mini` (las cajitas con subgrid), `.f3-row` (fila-puerta de «plata extra»).
  - Deudas: `.f3-total`, `.dcar`/`.dcar-card` (sobres al 82 % del ancho de la pantalla), `.f3-open`, `.f3-top`, `.f3-ico`, `.f3-paid`, `.f3-dots`, `.f3-lbar` (la barra de la lista).
  - Un bloque `@media (max-height:700px)` en Hoy/Tu plata y otro en Deudas: lo que se aprieta en pantallas bajas.
- **JS, líneas 1628–1640**: `f3par()` (pone `--p`), `let f3List` (sobres o lista) y un solo oyente de scroll (pasivo) más uno de `resize`; los puntitos y el «2 de 3» siguen al carrusel.
- **`render()`**: al final de dibujar llama `f3par()` (para que la banda tome su tamaño si la página no quedó arriba).
- **`vToday()` (1641…)**: nuevo orden: título → banda → pago → dos cajitas → «¿Te cayó plata extra?» → «próximos pasos» → (consejo del pago) → «¿Cómo funciona esta pantalla?» al final. La tarjeta del nombre (cuando falta) baja a después de la fila de plata extra.
- **`vDebts()` (1672…)**: sale la tarjeta «Debés en total» (con el reloj de arena) y «Tus deudas»; entra el total sin tarjeta (44 px), los sobres, los puntitos con «1 de 3», la fila «Ver todas en lista» y «+ Agregar una deuda»; «Tu plan» queda igual; «¿Cómo funciona…?» al final.
- **`moneyTop()` (1767)**: la banda de la mesa (un botón que abre «de dónde sale», como la puerta de antes) y «Por semana…» debajo. **`vSavings()`**: «¿Cómo funciona…?» al final.
- **Click**: un `case 'f3-list'` (alterna sobres y lista; `render(true)` deja la página donde estaba).
- **Recorrido**: `body.touring .f3-band{position:relative;top:0}`, `f3par()` no hace nada mientras dura y un `MutationObserver` sobre la clase del `body` la vuelve a llamar al empezar o terminar (ver Pruebas).
- **I18N**: dos claves nuevas (abajo). Se quitó `e3_pct` de E3 (ya no se usa).

### Hoy
- **Banda** (200 / 160 px): el arte existente (`art('sunrise')`, la ventana) recortado, con «Tu deuda, en horas de trabajo» y la cifra de horas encima (`th`: la deuda dividida entre lo que vale tu hora de trabajo; las compras a cuotas no entran, como ya decía el spec 6l D2). Toda la banda se toca y abre «Lo que debés, deuda por deuda» (la puerta `hours_open` de antes). Alto: `max(160px, min(51.3vw, 24vh, 200px))`: 200 a 390 × 844, 160 a 375 × 667 y a 320.
- **Pago**: «Tu próximo pago», el monto a 32 px (no a 56: la cifra grande de Hoy son las horas), «Tarjeta BAC · Toca pagar el 5.», y a la derecha «Ya pagué» en albaricoque (como E3). A menos de 360 px el botón baja, de borde a borde, porque el monto no cabe a su lado. La puerta «Ver los 3 pagos del mes» sigue adentro de la tarjeta (44 px de alto para el dedo, metida 10 px en el aire de abajo). Con todo el mes pagado sale «Todo lo de este mes está pagado» (lo miré en captura).
- **Cajitas** (las de E1: rótulo 14, número 22, línea 14, subgrid para que queden parejas):
  - **«Horas a casa» · 58 h**, que lleva a Progreso; **«Hasta que te paguen» · ₡41,292 · «Te quedan hasta el 24»**, que abre «de dónde sale». Con la lista de lo básico vacía, la segunda pide anotarlo (como en E1).
  - **No son exactamente «las dos de E1»:** E1 llevaba «Tu deuda en horas» y «Hasta que te paguen». Aquí «Tu deuda en horas» ya es la banda, y repetirla en una cajita al lado era ruido; puse «Horas a casa» (lo que ya ganaste), que hoy estaba en la tarjeta de las horas y E1 había quitado de Hoy. Además **toda la cajita es el botón** (con teclado: Enter y espacio, `.card-tap`), con un › arriba a la derecha, en vez de la puerta de texto: la puerta de E1 se partía en dos renglones («Ver de dónde / sale») y medía 63 px de alto; la cajita de E1 mide 234 px a 375 × 667 (medido) y la de F3, 143. Con la puerta no cabían a 375 × 667.
- **Arte**: solo el de la banda (la ventana). Se quitan la billetera de «Hasta que te paguen» y la ventanita de la tarjeta del pago.

### Deudas
- **No estaban listos los sobres de F2** (`maq-F2/NOTAS.md` no existía cuando llegué): los armé con la regla del brief, partiendo del carrusel de E3. Si F2 sale con otro diseño, el de aquí es el de la regla y habría que unificar.
- **«Debés en total»** sin tarjeta, número a 44 px (baja solo si no cabe: `cqi`), «En 3 deudas.» a la izquierda y «Ver deuda por deuda ›» a la derecha. Se quitó el reloj de arena para ganar alto.
- **Sobres** al 82 % del ancho de la pantalla (320 px a 390), con el siguiente asomando (38 px a 390, 35 a 375, 26 a 320); `scroll-snap`. Cada uno: franja de 6 px del color de su pedazo en el anillo (`--ring-1…6`, el mismo orden de «Debés en total»), nombre (corta a 3 renglones: el entero está en la hoja de la deuda), **arte chico a la derecha**, **saldo a 40 px**, «toca pagar el 5 · ₡140,000 al mes» (el monto es lo que el plan manda a esa deuda este mes, el mismo de Hoy y de «Los pagos del mes»), barra del capital pagado y **«Ya pagué» adentro**. Si ya se pagó este mes, en lugar del botón sale «✓ pagado el 5». Deuda en cero: «Esta deuda ya está en cero.», barra llena, sin botón. Compra a cuotas: «toca pagar el 12 · ₡70,000 al mes · faltan N».
- **Arte chico por deuda (provisional):** las filas no tienen arte propio. Reusé los que ya existen, por tipo: tarjeta → `cards`, préstamo → `receipt`, compra a cuotas → `calendar` (52 px). Es una solución mía; el brief decía «si ya existe». El dibujo es por tipo de deuda, no por deuda. Pedido de arte propio al final.
- **Puntitos con «1 de 3»** (`ach_prog_n`, el «{have} de {need}» que ya existe; se actualiza al pasar y con `aria-live`).
- **«Ver todas en lista»** cambia a la lista de siempre (nombre, barra fina de 2 px, «mínimo ₡55,500 · 36% · toca pagar el 5», saldo a la derecha, y el grupo «Tus cuotas · ₡115,000 al mes»), y la fila pasa a decir «Ver una por una». Solo en memoria: al recargar vuelve a los sobres. No es la lista de E2 (esa no está en esta base): es la que ya tenía la app.
- «Tu plan» queda como estaba, más abajo (arranca en y = 680 a 390 × 844: asoma).

### Tu plata
- **Banda de la mesa** (la billetera, `art('wallet')`) con «Lo que te queda» y la cifra; también se encoge y queda pegada. «Por semana: unos ₡9,000…» va debajo, como texto. La puerta «Ver de dónde sale» desaparece: la banda se toca y abre lo mismo.
- Lo demás (Cuando te pagan, ahorro, gastos del año, aguinaldo) igual a E3.

## Lo que el brief pedía y no se hizo igual (o decidí yo)
- **Cajitas:** ver arriba (cambié una, quité la puerta de texto).
- **Banda de 200/160:** a 375 × 667 y a 320 mide 160, no 192 por interpolar el ancho: lo decide la altura (24 vh). Es lo que hace caber el pago y las cajitas.
- **Título y fecha:** el título de Hoy y de Tu plata baja a 26 px y sin fecha en pantallas bajas (menos de 700 px de alto). En las altas queda como estaba (34 px y fecha). No es un cambio de marca, es responsivo, pero la fecha desaparece en iPhone SE.
- **Tarjeta del nombre:** baja al final de Hoy (antes iba arriba). Con ella arriba, la banda quedaba unos 190 px más abajo (medido: a 390 × 844 y 300 px de scroll la banda seguía en 200) y el pago y las cajitas dejaban de verse sin bajar. A cambio, menos gente la va a ver: si importa el nombre, hay que decidir otro lugar.
- **Pago a 32 px**, no 56: dos cifras de 56 compiten, y D2-A dice que la grande es la de horas.
- **Sin parallax** (E3 lo tenía; no se veía).
- **Arte en Deudas:** el reloj de arena del total se quita. Los sobres llevan arte por tipo (provisional).

## Pros
- **Resuelve lo que dijo Wilmer de E3** (medido): la cifra de horas, el pago con su botón y las cajitas se ven sin bajar a 390 × 844 y a 375 × 667; en Deudas, el total y una deuda entera con su saldo y su botón a los tres tamaños.
- **El realce del arte se queda**, de día y de noche, y ahora trabaja: la banda es la cara de Hoy (y de Tu plata) sin empujar nada; al bajar se vuelve una tira con la cifra siempre a la vista.
- La cifra de horas (la cara del producto, D2-A) se ve **siempre**, no solo arriba.
- **Sobres con números grandes** (saldo a 40 px), «Ya pagué» en el sobre (un paso menos que ir a la hoja del mes) y lista a un toque si se quiere comparar.
- Casi sin texto nuevo (2 claves, ES y EN), la matemática no se tocó, y `:root` tampoco.
- Pasa los tres tamaños, de día y de noche, sin desborde y sin errores de consola (ver abajo), también con inglés, 6 deudas con nombres larguísimos, todo pagado, una deuda, ninguna y sin salario.

## Contras (honestos)
- **Es la más complicada de las tres.** `position:sticky` con `top` negativo, un oyente de scroll, `vh`, `cqi` (Safari 16+), `subgrid` (Safari 16+) y `color-mix` (16.2+; sin él el velo queda al 100 %). Cada una de esas cosas necesita probarse en el iPhone. En iPhone con barras de Safari, `vh` es el alto grande (sin barras), así que la banda puede quedar más alta de lo medido. **No comprobado en iPhone.**
- **El margen a 375 × 667 es de 8 px** y a 320 × 568 las cajitas no caben (ver arriba). Cualquier cosa más (un nombre que parte en dos renglones, el tamaño de letra grande de iOS) rompe la promesa en el iPhone SE.
- **La banda solo se encoge si la página baja lo suficiente.** A 390 × 844 con los datos de ejemplo no se encoge nunca (no hay a dónde bajar). No es un defecto, pero Wilmer no lo va a ver en su iPhone con ese ejemplo.
- **Se pierde información en Hoy** (E1 hizo lo mismo con algunas): «₡16,220,000 · a ₡8,382 la hora de trabajo», el aviso de tasa supuesta y el de compras a cuotas (están en «deuda por deuda», un toque más), la fecha y la puerta de texto «Ver de dónde sale» en las cajitas (a cambio la cajita entera se toca; hay que ver si se entiende sin la frase). **Ojo con el aviso de tasa supuesta: es información honesta que antes se veía sin tocar nada.**
- **Se pierde información en Deudas:** el mínimo y la tasa de cada deuda solo están en la lista (y en la hoja); «Tus cuotas · ₡115,000 al mes» solo en la lista; con 6 deudas hay que pasar 5 veces (como en E3), aunque «Ver todas en lista» lo arregla con un toque.
- La tarjeta «¿Cómo te gustaría que te llame?» baja al final: la va a contestar menos gente.
- En pantallas bajas el título es más chico y no hay fecha.
- El texto «Te quedan hasta el 24» se parte en dos renglones y deja «24» solo en la segunda línea; la cajita «Horas a casa» tiene una línea vacía debajo del número. Hay que probar si molesta.
- Arte provisional: la ventana recortada pierde el marco y el velo lava la taza. Para que el 64 funcione bien el dibujo tiene que ser panorámico (prompt abajo).
- El arte repetido: cada sobre lleva su `<img>` con el arte en el HTML (3 copias del mismo dibujo con 3 deudas del mismo tipo); en la app habría que usar clases.
- **El recorrido y la banda no se llevan:** la primera F3 lo rompía (el marco que ilumina se desfasaba hasta 178 px porque la banda pegada no se mueve con la página). Arreglado soltando la banda mientras dura el recorrido (ver «Un error mío que atrapó una prueba»); `tourtest` pasa en `pegado`, `quieto`, `sigue` y `tuplan`. No lo vi con mis ojos en un iPhone.
- **El oyente de scroll en iPhone:** la propia app dice (en el comentario del recorrido) que en el iPhone el aviso de scroll «llega tarde». Lo que depende del oyente (la cifra que se achica, el rótulo, el corrimiento del dibujo, el velo) puede ir atrasado o a saltos en el teléfono; lo nativo (pegarse y que la caja se achique) no. Alternativa donde exista: `animation-timeline: scroll()` (Safari 26), que no usa JS. No comprobado en iPhone.

## Costo para llevarlo a la app (con pruebas): ~24–31 h
- Spec (nota nueva en 6l) y visto bueno de Wilmer: 1–2 h.
- CSS y funciones bien hechas (sin variables de maqueta ni `data-tab`; `svh` o JS en vez de `vh`): 4–5 h.
- Banda: oyente de scroll, medida en iPhone real y en la PWA instalada (el borde de arriba, las muescas, el color de la barra de estado): 3–4 h.
- Sobres accesibles (foco que mueve el carrusel, «2 de 3» para el lector, teclado, «Ya pagué» con la hoja del pago) y lista: 4–5 h.
- Cajitas tocables y teclado: 1 h.
- Arte: 4 dibujos panorámicos de ChatGPT, noche con `herramientas/noche_nueva.py`, integrar en `WEBP`, medir el peso (index.html ya pesa ~5,3 MB): 3–4 h, más el tiempo de Wilmer.
- Pruebas: arreglar las que se rompen (lista abajo) y escribir las nuevas (los tres tamaños de «qué se ve sin bajar», que tienen que fallar con E3 y con v7.55; banda 200→64 y reducir movimiento; sobres, puntitos, color igual al anillo; cajitas con teclado): 6–8 h.
- `revisor-entrega` y `revisor-iphone`: 2 h.

## Pruebas del repo (corridas en esta copia, no supuestas)
Las mismas pruebas que usó E3 (commit `e4defbd`, v7.55; las de la rama actual son de v7.51 y no calzan), copiadas a `maq-F3/pruebas/` y corridas contra F3 en el mismo contenedor que la base. La base ya estaba corrida (`maq-E3/pruebas-salida*/…-base.txt`); no la repetí salvo `tourtest` parte «pegado». Salidas: `pruebas-salida/` (primera tanda, antes del arreglo del recorrido) y `pruebas-salida-final/` (la F3 definitiva, `app/index.html` con md5 `196f27dff94a75d057a498e63908fea0`, el mismo de las mediciones y las capturas). **Una prueba que se corta se detiene en el primer paso que falla: lo que viene después no se probó.**

**Se rompen con F3 (en la base pasan):**
- `botonestest`: solo en Deudas (a 320, 360 y 390, de día y de noche): los sobres 2 y 3 salen «fuera de pantalla» (están a la derecha a propósito, dentro del carrusel). `cortado` y `columnas` quedan vacíos en todo. Pide una excepción para el scroll horizontal (igual que E3).
- `hoytest`: se corta en `#hoursCard .runway` (la fila «Horas a casa» ya no está en la tarjeta de las horas: es la cajita `#homeCard`).
- `v725test`: se corta en `#hoursCard .runway strong` (lo mismo).
- `achtest`: se corta en `#hoursCard .dato` (la cifra de la banda ya no es un `.dato`; los carretes están en `#hoursCard .big [data-roll]`).
- `v727test` y `v729test`: se cortan en `#untilCard .door` (la cajita no tiene puerta de texto; se toca toda). Además leen `#view .row-btn[data-action=dhist]` (las filas de Deudas, que ahora solo existen en la lista) y `#totalCard .card-art` (el total ya no es tarjeta ni lleva el reloj de arena); esas lecturas darían vacío.
- `v734test`: se corta en `#moneyCard .door` («Ver de dónde sale» ya no existe: la banda se toca); además lee `#moneyCard .body` y `#moneyCard p`, y «Por semana…» ahora va fuera de `#moneyCard`.
- `cuotastest`: `hoy_cuo_line` falso (el aviso «las compras a cuotas no entran en las horas» ya no está en Hoy) y `#cuoGroup ~ .row-btn` (el grupo de cuotas ahora solo sale en la lista).
- `tourtest` parte `chica`: busca «Ver de dónde sale» dentro de lo iluminado (`#untilCard`), que ya no tiene esa frase.
- `iniciotest`: fallan 18 casos (c1, c1en, c2, c2b, c3–c7, c10, k1, k2, k4–k7, k9); la base falla solo k3 (necesita el servidor local). **Son los mismos 18 que E3**: leen `[data-action=dhist] .name` de las filas de Deudas.
- `qtest`: la base falla q10, q35, q38 y q39 (entorno: servidor y versión anterior). F3 falla además q01, q03, q06 y q37 (los mismos que E3; leen nombres y saldos de las filas de Deudas).
- Por selectores, sin correr: `v751test` (`R2-04` lee `#view .row-btn .name small`), `v751/r7-08` (`#untilCard` como tarjeta con `data-action=until`: aquí sí lo es), `margenestest` (el aire de las tarjetas y las filas de dos campos no cambian, pero Hoy sí).

**Pasan (igual que en la base, salvo donde se dice):** `etiquetadtest`, `anillotest`, `tourtest` partes `sigue` y `tuplan` (el consejo «Lo que te queda»), `pegado` (con el arreglo; la base también pasa) y `quieto` (no la corrí contra la base), `invariantes` (solo cambia la cuenta de claves I18N, 862 → 864, con es = en) y `journey` (el JSON sale idéntico al de la base).

**Un error mío que atrapó una prueba:** la primera F3 **rompía el recorrido**. `tourtest` parte `pegado` falló con la banda (el primer paso de Hoy y el primero de Tu plata, a 320, 390 y 430 de ancho): cuando la página se desplaza sola, el marco que ilumina se quedaba entre 9 y 178 px corrido, y la tarjeta tapaba lo iluminado en hasta 27 cuadros de 61. La causa: la capa del recorrido va en la página (se mueve con lo iluminado y se coloca una vez por paso; lo dice su comentario), y una banda pegada no se mueve con la página, se queda quieta arriba. Control: la base **pasa** esa parte (`malos: []`). Arreglo (una regla de CSS y una línea de JS): `body.touring .f3-band{position:relative;top:0}` y `f3par()` no hace nada mientras dura el recorrido. Con eso la parte `pegado` pasa (`malos: []`), y también `quieto`, `sigue` y `tuplan`. **Regla para el registro de errores de `docs/ESTADO.md`:** un elemento pegado (`sticky` o `fixed`) que pueda ser lo iluminado del recorrido tiene que soltarse mientras dura el recorrido; hay que correr `tourtest` entero (no solo las partes que corrió E3) con cualquier maqueta que mueva cosas al desplazarse.

**No las corrí:** `mathcheck` (la matemática no se tocó), `wiztest`, `onbtest`, `nametest`, `v710`, `campostest`, `v740test`, `ntest`, `cambiartest`, `primerusotest` (según E3, se cuelga en los dos lados), `stktest` (según E3, falla en los dos lados por falta de `herramientas/`), `presupuesto*` y las del respaldo.

Para llevarlo a la app habría que: cambiar los selectores de `hoytest`, `v725test`, `v727test`, `v729test`, `v734test`, `achtest`, `iniciotest`, `qtest` y `v751/r2-04` (o dejarle la clase `name` al nombre del sobre y la clase `runway`/`dato` a lo que corresponda), meter la excepción del carrusel en `botonestest`, decidir qué pasa con el aviso de cuotas y el grupo de cuotas (`cuotastest`), y agregar la puerta de texto a la cajita si Wilmer la quiere (`tourtest` parte `chica`).


## Textos nuevos (regla 7)
- `f3_list` · ES: «Ver todas en lista» · EN: «See all as a list». `f3_one` · ES: «Ver una por una» · EN: «See one by one». Van junto a `way_pct` en los dos bloques.
- Reusa (sin cambiar): `eb_hours`, `hours_home_l`, `eb_until`, `r_left`, `mn_short`, `until_need_ess`, `eb_next`, `focus_body`, `paid_btn`, `focus_list`, `focus_done_t/b`, `extra_door`, `ct_help`, `eb_total`, `debts_hero`, `tot_open`, `due_day`, `per_mo_amt`, `cuo_row`, `cuo_done`, `dh_zero`, `paid_on`, `cuo_group`, `cuo_eb`, `min_mo`, `add_debt`, `your_debts` (solo como `aria-label`), `mn_left_eb`, `mn_week`, y **`ach_prog_n`** («{have} de {need}») para el «1 de 3»: es el texto de los logros prestado para otra cosa; si ese cambia, este cambia con él.
- Sin la clave `e3_pct` de E3 (ya no se usa).
- Paridad: 864 claves en español y 864 en inglés, 0 de un solo lado (`verificar-maq.py`).

## Prompt de arte (para ChatGPT, regla 8; en la maqueta va el arte existente recortado: **arte provisional**)
En F3 el dibujo se ve de dos maneras con el mismo archivo: como banda de 200 px de alto (390 × 200, relación 1,95 : 1) y, al bajar, como tira de 64 px (390 × 64, 6 : 1) que se asoma a la derecha del número. Por eso el dibujo nuevo tiene que ser una **banda panorámica**, con lo importante en una franja horizontal que aguante el recorte.

Cuatro dibujos: ventana (Hoy) y mesa (Tu plata), cada uno de día y de noche. 1560 × 800 px, sin transparencia: el fondo va lleno de borde a borde.

> **Ventana (Hoy).** Ilustración plana con línea de tinta, del mismo estilo que las ilustraciones aprobadas de Homecoming (adjunto la ventana actual como referencia). Una ventana abierta de una casa tica vista desde adentro, pero **en panorámica**: el sol saliendo sobre las montañas índigo y el lago es una **franja horizontal baja y ancha**, centrada al 35 % de la altura de la imagen, a la derecha del centro (del 50 % al 100 % del ancho). La franja mide 30 % de la altura: tiene que leerse completa aunque la imagen se recorte a una tira de 1560 × 200 (6 : 1). Cielo celeste liso arriba de la franja. Cortina índigo a la izquierda, pero que no pase del 30 % del ancho. Una taza pequeña en el alféizar, pegada al borde derecho. Paleta estricta: línea tinta #252B3A, índigo #304DB5, celeste #DBE5F1, albaricoque #F2A97E, durazno #F8DCC8, papel #F6F1E7. **El 55 % de abajo y el 50 % de la izquierda quedan tranquilos** (alféizar ancho y liso, celeste o papel, sin objetos): ahí va el texto con un velo encima. Sin texto, letras, números ni marcas. Sin borde ni sombra de tarjeta.

> **Mesa (Tu plata).** Mismo estilo, paleta y encuadre panorámico. La billetera índigo abierta con dos monedas y un recibo doblado, sobre una mesita de madera clara (durazno y albaricoque), todo dentro de una franja baja y ancha centrada al 40 % de la altura, a la derecha del centro. Misma regla de la franja: aguanta el recorte a 1560 × 200. El 55 % de abajo y el 50 % de la izquierda, tranquilos (el frente de la mesa liso, sin patas a la vista). Sin texto, letras, números ni el símbolo ₡.

> **Noche (los dos).** El mismo dibujo, con el mismo encuadre y los mismos objetos, en la versión de noche del arte de Homecoming (adjunto la ventana y la billetera de noche que ya existen): fondo azul noche, línea clara en vez de tinta, índigo y albaricoque iguales, y el 55 % de abajo oscuro y liso. Para la noche no se dan colores de la interfaz: las dos paletas no se mezclan (CLAUDE.md). Otra opción: sacarla del dibujo de día con `herramientas/noche_nueva.py`, como el resto del arte. Wilmer decide.

(Opcional, para los sobres de Deudas: hoy van tres dibujos que ya existen, la tarjeta, el recibo y el calendario, a 52 px. Si Wilmer quiere uno propio por tipo de deuda: tres dibujitos de 240 × 180 con fondo transparente, uno para tarjeta, otro para préstamo y otro para compra a cuotas, misma paleta y estilo, sin texto.)

## Errores de consola y desbordes (medidos)
- **Errores de consola en Chromium:** ninguno (`shot.py` y `shot-limpio.py` a 390, 360 y 320 de día y de noche; `banda.py`; `extras.py`, 126 combinaciones; `interaccion.py`; `lista.py`).
- **Desborde horizontal** (`scrollWidth <= innerWidth`): ninguno en Hoy, Deudas y Tu plata a 320, 360 y 390, día y noche (`medir-maq.py`: `scrollW` = `W` en las 18 combinaciones); tampoco en inglés, con 6 deudas (nombres de 75 y 86 letras, una en cero, dos compras a cuotas), con todo pagado, con una sola deuda, sin deudas, sin salario, con un saldo de ₡1,234,567,890, ni en modo lista, ni después de pasar el carrusel (`tools/extras.py`, `tools/lista.py`).
- **`verificar-maq.py F3`:** `WEBP_igual: true`, `tokens_cambiados_o_quitados: {}`, `lookbehind: false`, `sw_igual: true`, `otros_archivos_igual: true`, I18N 864/864 sin claves de un solo lado. Lista 13 «tokens_nuevos» que **no son tokens de diseño ni están en `:root`**: son medidas locales de la banda (`--hf`, `--h`, `--min`, `--p`, `--fs`, `--k`, `--dy`, y sus versiones de `reducir movimiento` y `.f3-long`). Ningún color.
- **`medir-maq.py F3` tal cual** marca 6 casos (Deudas a 320, 360 y 390, de día y de noche) por 4 elementos cada uno: **el «Ya pagué» y el cuerpo de los sobres 2 y 3**, que quedan a la derecha de la pantalla a propósito, dentro del carrusel (`scrollW` = `W`, no hay desborde de la página). Es lo mismo que le pasa a E3 con `botonestest`. Con `tools/medir-f3.py` (copia de `medir-maq.py` con una sola diferencia: lo que está dentro de `.dcar` no cuenta como cortado, pero sí se exige que el carrusel y el primer sobre queden dentro de la pantalla) da **0 fallas en 18 combinaciones y sin errores**. Con `--romper` (que fuerza `.big{font-size:90px}`) **sí falla**, también la copia: hoy-320 con `scrollW` 403, deudas-320 con 491, plata-320 con 459, y los `big` cortados por dentro.
- **WebKit** (Playwright): la banda hace lo mismo (200/160 → 64, p = 1); a 320 `scrollWidth` da 331 (viene de la base: el logo con la letra de repuesto empuja los botones de arriba; E1 y E3 lo midieron igual). «Origin null…» es de abrir con `file://`.
- **Interacción** (`tools/interaccion.py`): la banda abre «deuda por deuda»; «Ya pagué» de Hoy y del sobre 2 abren la hoja del pago; las dos cajitas funcionan con clic, con Enter y con espacio; pagar desde el sobre 1 lo cambia a «✓ pagado el 5» y Hoy pasa a «Préstamo Popular · Toca pagar el 15.»; «Ver todas en lista» deja la página donde estaba (120 → 120 px); el tema no saca de Hoy.

## Archivos
- `capturas/` (`hoy|deudas|plata-{390,360,320}-{dia,noche}.png`, con `shot.py`; salen con la píldora «Más abajo»), `capturas-se/` (375 × 667, `ALTO=667`), `capturas-limpias/` y `capturas-se-limpias/` (lo mismo sin la píldora ni el aviso de logros).
- `capturas-banda/`: Hoy y Tu plata a 390 × 844, 375 × 667 y 320 × 568, día y noche, en reposo, a la mitad y pegada arriba (Hoy con más contenido, ver arriba). `capturas-reducir/`: con «reducir movimiento», en reposo y después de bajar.
- `pruebas-salida/` (primera tanda de las pruebas del repo, antes del arreglo del recorrido), `pruebas-salida-final/` (la F3 definitiva; las salidas son iguales, salvo `tourtest` parte `pegado`, que ahora pasa), `pruebas-salida-extra/` (`tourtest` parte `pegado` contra la base, que pasa, y contra la F3 con el arreglo). `pruebas/` es la copia de las pruebas del repo que se usó.
- `medidas/`: las salidas de las mediciones. `tools/`: `f3edit.py` (arma `app/index.html` desde `maq-E3/app` con ediciones exactas: cada texto aparece una sola vez o para; se puede correr de nuevo), `f3.css`, `f3-deudas.css`, `f3*.js`, `banda.py`, `visible.py`, `visible-e3.py`, `extras.py`, `lista.py`, `interaccion.py`, `medir-f3.py`, `shot-limpio.py`, `correr.sh`, `correr-final.sh`, `tabla.py`, `prompt-arte.md`.

## Igualada el 6 oct
Se le aplicaron a F1, F2 y F3 los **mismos 8 cambios** (decididos por el modelo que dirige) para que la comparación sea justa. El resumen de los tres, la tabla única «qué se ve sin bajar», el contraste de F3 y las pruebas están en [`../F-comparacion.md`](../F-comparacion.md). Todo se hizo con un solo guion de ediciones exactas (`../igualar/igualar.py`; cada texto a cambiar aparece una sola vez o para) sobre la copia de antes (`scratchpad/bak-igualar/`). **No comprobado en iPhone ni en Safari real**; 375×647 y 390×664 son alturas supuestas.

### Qué cambió en F3 (`app/index.html`)
1. **Dos cajitas en Hoy:** «Hasta que te paguen» (₡41,292, «hasta el 24») y «Debés en total» (₡16,220,000, «En 3 deudas.»). Sale «Horas a casa» (`#homeCard`). Hubo que agregar `until_to` al diccionario (F1 y F2 ya la tenían).
2. **La cajita de F1, tal cual** (`F1-CAJITA`, CSS y funciones). Se borraron `.f3-duo`, `.f3-duo>.card` y `.mini …` de F3. Margen: `.f3-pay+.f1-duo{margin:0 0 12px}` (10 px a 700 o menos).
3. **Sobres de F2 tal cual** (`F2-SOBRE` y `F2-LISTA`, CSS y JS, y el `case 'f2list'` del clic) + el arte chico por deuda que F3 ya tenía (`F3-ARTE`: `f3Art(d)`, `.f3-top`, `.f3-ico`; es lo único en que `f2Sobre` de F3 difiere de la de F2). `bigN` de E1, que F3 no tenía, se agregó (la usa el sobre). **Borrado el carrusel propio:** `.e3-deudas`, `.dcar*`, `.f3-open`, `.f3-paid`, `.f3-dots`, `.f3-n`, `.f3-toggle`, `.f3-lbar`, `f3List`, la lista propia, el oyente de los puntitos y las claves `f3_list`/`f3_one`. Los puntitos usan `tour_count` («1 de 3»), no `ach_prog_n`.
4. **«Más abajo»:** igual que F1 y F2.
5. **Pantallas bajas:** `@media (max-height:700px){… .lead{display:none}}` para Hoy, Tu plata y Deudas pasó a `@media (max-height:699.98px){#view[data-tab="today"]>.lead{display:none}}`: solo la fecha de Hoy y con menos de 700. La frase de Deudas y la de Tu plata ya no se esconden. Lo que sigue apretándose a 700 o menos (título de 26 px, banda de 160 px, tarjeta del pago más apretada) no esconde nada.
6. **La frase de las horas** en la banda: `<span class="hh">` con `hrsFrase(th)` (una clave, con plural), la cifra en un `<span>` que se achica con `--p` (de 56 a 25 px) y la frase se acomoda sola en dos o tres renglones. **Borradas** `f3_list` y `f3_one`; entran `hrs_left`, `hrs_left_1`, `f2_due_mo`, `f2_list`, `f2_one` y `until_to`. Ya no se usa `eb_hours` en la banda de Hoy (sigue en el diccionario de la app).
7. **«Ya pagué»:** `.f3-pay .btn` ya no es albaricoque; es el botón normal (`--cta`).
8. **Contraste de la banda a medio encoger** (calculado con tokens, ver `../igualar/contraste-f3.py` y `../F-comparacion.md`): de día, **antes 2,56:1** en el peor caso (rótulo azul sobre el velo con tinta debajo; 3,09:1 sobre el índigo del arte) y **ahora 5,86:1** (mínimo del barrido de 10 % a 100 %, español e inglés, tres pantallas). Cambios: letra de tinta (`--text`); el velo de izquierda a derecha, sólido hasta el 75 % del ancho (antes el 30 %); la caja del texto se angosta con `--p` hasta ese 75 % (`right:calc(48px + var(--p)*(25% - 48px))`). **La banda de Tu plata** (la mesa) comparte velo y su rótulo «Lo que te queda» era azul: ahora también de tinta (`.f3-band .eyebrow{color:var(--text)}`); peor caso del día 4,91:1 en todo el barrido (antes 2,53) y 6,07 a la mitad (antes 2,98). De noche el peor caso teórico (papel puro debajo, que el arte de noche no tiene ahí) es 4,21:1 en Hoy y 3,42:1 en Tu plata en reposo; no era lo pedido.

### Lo de arriba que ya no vale
- «Respuesta corta» y las tres tablas de «¿Qué se ve sin bajar?»: las reemplaza esta (`../igualar/medir-igual.py`, mismo guion que F1 y F2). A 375×667 las cajitas terminan en 557 (antes 579: sobraban 8 px, ahora 30) y a 375×647 también caben:

| Entero sin bajar | 390x844 | 375x667 | 375x647 | 390x664 | 320x568 |
|---|---|---|---|---|---|
| *Pestañas empiezan en (y)* | 764 | 587 | 567 | 584 | 488 |
| **Hoy** | | | | | |
| La frase de las horas | sí | sí | sí | sí | sí |
| El próximo pago | sí | sí | sí | sí | sí |
| «Ya pagué» del pago | sí | sí | sí | sí | sí |
| Caja «Hasta que te paguen» | sí | sí | sí | sí | no |
| Caja «Debés en total» | sí | sí | sí | sí | no |
| «¿Te cayó plata extra?» | sí | no | no | no | no |
| **Deudas** | | | | | |
| «Debés en total» (cabecera) | sí | sí | sí | sí | sí |
| Sobre 1 entero | sí | sí | sí | sí | no |
| Saldo del sobre 1 | sí | sí | sí | sí | sí |
| «Ya pagué» del sobre 1 | sí | sí | sí | sí | no |
| Puntitos y «1 de 3» | sí | sí | sí | sí | no |
| «Ver todas en lista» | sí | no | no | no | no |
| «+ Agregar una deuda» | sí | no | no | no | no |

  Alturas de la banda (visibles), sin cambios: 200 → 132 → 64 px a 390×844; 160 → 112 → 64 px a 375×667 y a 320×568. Con «reducir movimiento» nace de 64 px y la frase cabe en dos renglones (`capturas-reducir/`).
- «Qué cambió», «Hoy», «Deudas», «Lo que el brief pedía…», «Pros» y «Contras» en lo que hablan de: las cajitas «Horas a casa» y «Te quedan hasta el 24»; los sobres armados por F3 y su lista propia («Ver una por una»); el reloj de arena quitado; «Ya pagué» albaricoque; la fecha y la frase de Deudas escondidas a 700 o menos; «Ya pagué» del sobre que dependía de `.dcar`. «El texto “Te quedan hasta el 24” se parte en dos renglones»: resuelto (nowrap).
- «Textos nuevos»: ahora `hrs_left`, `hrs_left_1`, `f2_due_mo`, `f2_list`, `f2_one`, `until_to`; ya no `f3_list` ni `f3_one`. `I18N`: 868 y 868 (la misma cuenta que F2).
- «Errores de consola y desbordes»: `verificar-maq.py F3` da `WEBP` igual, 0 tokens cambiados, sin `(?<`, 868/868 (los 13 «tokens_nuevos» son los mismos medidas locales de la banda de antes, ningún color). `medir-maq.py F3` tal cual marca los sobres 2 y 3 (están a la derecha a propósito) y `tools/medir-f3.py` **ya no sirve** (miraba `.dcar`): se usa `maq-F2/medir-carrusel.py F3` (18 casos, 0 fallas, sin errores de consola; `--romper` falla). Los guiones de `tools/` que miran `.eyebrow`/`.big` de la banda de Hoy o las cajitas viejas (`banda.py`, `visible.py`, `tabla.py`, `f3edit.py`, `capturas.sh`…) describen la versión de antes; valen `../igualar/banda-igual.py` y `../igualar/medir-igual.py`.
- «Pruebas del repo»: `tourtest` partes `pegado`, `quieto`, `sigue` y `tuplan` pasan (`malos: []`) con la F3 igualada; **no se corrió** `chica` (busca «Ver de dónde sale» en la cajita; ya no está desde F1). Se rompen, además de lo que ya decía: `hoytest`/`v725test`/`v727test`/`v729test`/`v734test` por `#homeCard` (ya no existe) y por la puerta de la cajita. `invariantes` y `journey` pasan con la JSON igual a la de la base salvo la cuenta de claves.
- Capturas nuevas (con la píldora ya ida): `capturas/`, `capturas-se/`, `capturas-568/`, `capturas-reducir/`, y los estados de la banda en `../imagenes/f3-banda-3-estados-375x667-dia.jpg`. Las de antes, en `antes-6oct/`.
