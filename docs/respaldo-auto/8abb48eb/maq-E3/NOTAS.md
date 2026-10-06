# Maqueta E3 · «Arte adelante» (Instagram)

Copia: `scratchpad/maq-E3/app/` (sale de `copia/app`, v7.55). El `app/` del repo no se tocó. Sin git.
Capturas: `capturas/` (390, 360 y 320, de día y de noche), `capturas-largas/` (390, página entera), `capturas-webkit/` (390 de día), `capturas-extra/` (compras a cuotas con nombre largo y una deuda en cero, Hoy con todo el mes pagado, inglés).
Herramientas: `tools/e3edit.py` y `tools/e3edit2.py` (las ediciones exactas: cada texto tiene que aparecer una sola vez o paran), `tools/e3.css`, `tools/medir.py` (desbordes, parallax, carrusel), `tools/correr.sh` (pruebas del repo contra esta copia y contra la base).

**No comprobado en iPhone ni en Safari real.** El WebKit de Playwright no es el iPhone.

## Qué cambió (todo en `app/index.html`)
- **CSS**: un bloque nuevo al final del `<style>` (líneas 454–489). Solo tokens que ya existen (`--hero`, `--cta`, `--apricot`, `--on-apricot`, `--card`, `--hair`, `--line`, `--muted`, `--ring-1…6`). `:root` no cambió.
- **`render()`** (línea 1573): una sola cosa, `v.dataset.tab=tab`, para que el CSS sepa en qué pestaña está (las tarjetas pierden el borde solo en Hoy, Deudas y Tu plata). En Armá tu plan la marca se queda con la última pestaña, pero ahí no hay `.card` (lo revisé): no cambia nada.
- **Parallax y puntitos** (líneas 1582–1586, antes de `vToday`): un solo oyente de scroll, pasivo. Al bajar, el arte de fondo se queda hasta 10 px atrás de la tarjeta; con «reducir movimiento», nada. Los puntitos siguen al carrusel.
- **`vToday()`** (líneas 1592–1593): «Tu próximo pago» lleva la ventana (`art('sunrise')`) de fondo a todo el ancho, recortada arriba, con un velo de `--hero` al 85 % que va de transparente arriba a lleno donde empieza el texto. Rótulo 14, número 56 (`min(3.5rem, 14.4vw)`: 46 a 320), nombre y día 17, «Ya pagué» en `--apricot` con letra `--on-apricot`, la puerta debajo. Las dos ramas (pago pendiente y «Todo lo de este mes está pagado»). Las otras tarjetas, sin borde.
- **`vDebts()`** (líneas 1639–1647): sale la tarjeta «Tus deudas» con su lista y entra un carrusel con `scroll-snap`, entre «Debés en total» y «Tu plan» (que queda igual). Una tarjeta por deuda, 86 % del ancho (a 320 también se ve una sola y un pedacito de la que sigue): franja de 6 px con el color de su anillo (el mismo puesto que en «Debés en total»: de la más grande a la más pequeña), nombre, saldo 32, «toca pagar el 15», barra de 4 px y «28% pagado». La barra sale del capital pagado de esa deuda (`principalOf` de sus pagos) entre capital pagado más saldo; los datos no traen saldo original. Debajo, puntitos y «+ Agregar una deuda».
- **`moneyTop()`** (línea 1711): «Lo que te queda» con la mesa (`art('wallet')`) de fondo, igual que Hoy, número 56. Si faltan los gastos básicos queda la tarjeta de antes.
- **I18N**: una clave nueva (ver abajo).

Lo que el brief pedía y no se pudo hacer igual:
- **Arte en cada tarjeta del carrusel:** las filas de deudas no tienen arte propio, así que, como dice el brief, van sin arte. Deudas queda con un solo dibujo (el reloj de arena de «Debés en total»).
- **«Escalada a cubrir»:** si el arte cubre toda la tarjeta, el sol queda detrás del texto. Por eso cubre el ancho y se recorta arriba (el marco de la ventana se pierde): sol y montañas arriba, y el alféizar y la taza quedan bajo el velo.
- **«Ya pagué» a 320 × 568 (iPhone SE de 2016):** la tarjeta crece de 303 a 391 px y el botón termina en y = 552, abajo de las pestañas (que empiezan en 488). Hay que bajar para verlo. En la base se veía (terminaba en 461). A 375 × 667 se ve justo (584 contra 587) y a 390 × 844 sobra espacio. No encontré cómo arreglarlo sin achicar el arte a una tira o sin juntar nombre y día en una frase nueva.

## Pros
- Es lo que ninguna app de plata hace: arte propio con historia tica al frente. Se ve cálida y distinta de un banco («bonita, moderna»).
- La cifra del día manda: 56 px sobre el dibujo, con el rótulo encima. Se ve primero.
- «Ya pagué» en albaricoque se distingue de todos los botones azules: la acción del día no se confunde.
- En Deudas, las deudas suben: a 390 la primera deuda que se toca empieza en y = 498 (en la base, en y = 1245) y la página baja de 2401 a 2226 px. Cada deuda tiene su saldo grande y su avance.
- El color de cada tarjeta es el mismo de su pedazo en el anillo de «Debés en total»: se reconoce de una pantalla a la otra.
- Casi sin texto nuevo (una clave). La matemática no se tocó: solo se dibuja distinto.

## Contras (honestos)
- **El carrusel esconde deudas.** Se ve una deuda y un pedacito de otra. Con 6 deudas hay que pasar 5 veces, y se pierde lo que la lista daba de un vistazo: compararlas. Queda «Ver deuda por deuda» (el anillo) y «Cuánto va a cada deuda» en Tu plan, pero ya no en la misma vista.
- **Se pierde información de la fila:** el mínimo o la cuota y la tasa de cada deuda ya no se ven en Deudas (están en la hoja de la deuda). También se pierde la línea del grupo «Compras a cuotas: ₡X al mes».
- **«% pagado» puede desanimar o confundir:** cuenta solo lo que se pagó a capital desde que se anotó en la app, no desde que empezó el préstamo. El Popular sale «2% pagado» después de dos cuotas. Es lo mismo que mide Progreso, pero acá se ve por deuda. Hay que probarlo con personas.
- **El arte provisional sufre:** recortado a la fuerza, el velo lava la taza y el alféizar, y en inglés a 320 «YOUR NEXT PAYMENT» casi toca la taza, que se ve tenue detrás del velo. El arte definitivo tiene que dejar libre la parte de abajo (ver el prompt).
- **La tarjeta de Hoy crece** (282 → 433 px a 390) y a 320 × 568 «Ya pagué» queda abajo de las pestañas (ver arriba).
- **La píldora «Más abajo»** (lógica de la app, no la toqué) ahora cae sobre «Toca pagar el 5.» a 360 y 390, y sobre el título «Tus deudas» a 320 y 360. En la base caía sobre la tarjeta de las horas. Esquiva botones, no texto.
- **Tarjetas sin borde:** de día, `--card` (#FBF8F1) sobre el fondo (#F6F1E7) casi no se distingue. Pasa lo mismo en E1. Las del carrusel llevan una raya interna de 1 px (`--hair`) para que se vea dónde termina la que asoma.
- **Teclado y lector de pantalla:** las tarjetas son botones y se alcanzan con Tab, pero falta que el carrusel se mueva solo hacia la tarjeta con foco y que diga «2 de 3». Los puntitos son decorativos (`aria-hidden`).
- **Parallax:** es sutil (10 px) y no se ve en ninguna captura. En iPhone un oyente de scroll puede trabarse. Aporta poco: lo dejaría para el final o lo quitaría.
- **Peso:** el arte definitivo serían 4 imágenes nuevas (ventana y mesa, de día y de noche) dentro de un `index.html` que ya pesa ~5,3 MB.
- `color-mix` necesita Safari 16.2 o más nuevo. En uno más viejo el velo queda al 100 % (se lee igual, se ve menos arte).

## Costo para llevarlo a la app (con pruebas): ~14–20 h
- Spec (nota nueva en 6l) y visto bueno de Wilmer: 1 h.
- CSS y funciones de dibujo bien hechas (sin `data-tab` de maqueta, claves del recorrido revisadas): 2–3 h.
- Carrusel accesible (foco que mueve el carrusel, «2 de 3» para el lector, teclado): 2 h.
- Parallax medido en iPhone, o quitarlo: 1 h.
- Arte: pedirlo a ChatGPT, integrarlo de día y de noche (`herramientas/noche_nueva.py`), medir el peso: 2–3 h, más el tiempo de Wilmer.
- Pruebas: arreglar las que se rompen (abajo) y una nueva para E3 (snap, puntitos, color igual al anillo, «% pagado» igual al capital pagado de cada deuda, texto que no tapa el arte, reducir movimiento, 320 × 568). Después correr las 27: 4–6 h.
- `revisor-entrega` y `revisor-iphone`: 1–2 h.

## Pruebas del repo
PENDIENTE

## Texto nuevo (regla 7)
- `e3_pct` · ES: «{pct}% pagado» · EN: «{pct}% paid». Va junto a `way_pct` en los dos bloques. Lo demás reusa claves (`your_debts`, `due_day`, `cuo_row`, `cuo_done`, `dh_zero`, `add_debt`, `eb_next`, `mn_left_eb`, `mn_week`, `mn_see`).
- Sin la clave, la tarjeta decía solo «28%» (así salió en la primera vuelta de capturas). A mi juicio no se entiende de qué es; por eso la agregué.

## Prompt de arte (para ChatGPT, regla 8; en la maqueta va el arte existente estirado: **arte provisional**)
Dos dibujos, de día y de noche, 780 × 480 px (horizontal, 13:8), sin transparencia: el fondo va lleno de borde a borde. En la tarjeta el dibujo va a todo el ancho y el texto empieza a ~70 % de su alto, sobre un velo. Por eso lo importante va arriba y abajo tiene que quedar espacio tranquilo.

> **Ventana (Hoy, «Tu próximo pago»).** Ilustración plana con línea de tinta, del mismo estilo que las ilustraciones aprobadas de Homecoming (adjunto la ventana actual de referencia). Una ventana de madera abierta de una casa tica, vista desde adentro: cortina índigo que se mueve a la izquierda, postigos abiertos, afuera montañas índigo, un lago con reflejos y el sol saliendo. Una taza pequeña en el alféizar, pegada al borde derecho. Paleta estricta: línea tinta #252B3A, índigo #304DB5, celeste #DBE5F1, albaricoque #F2A97E, durazno #F8DCC8, papel #F6F1E7. Encuadre: el sol y las montañas en el 60 % de arriba, con el sol un poco a la derecha del centro. El 40 % de abajo, tranquilo: alféizar ancho y liso en celeste o papel, sin nada a la izquierda (ahí va el texto). Sin texto, letras, números ni marcas. Sin borde ni sombra de tarjeta.

> **Mesa (Tu plata, «Lo que te queda»).** Mismo estilo y paleta. Una mesita redonda de madera clara (durazno y albaricoque) con una billetera índigo abierta, dos monedas y un recibo doblado (adjunto la billetera actual de referencia). Encuadre: la billetera en el 60 % de arriba, un poco a la izquierda del centro; las monedas y el recibo a la derecha. El 40 % de abajo, tranquilo: el frente de la mesa liso, sin patas a la vista, o fondo papel, sin nada a la izquierda. Fondo papel o celeste de borde a borde. Sin texto, letras, números ni el símbolo ₡.

> **Noche (los dos).** El mismo dibujo, con el mismo encuadre y los mismos objetos, en la versión de noche del arte de Homecoming (adjunto la ventana y la billetera de noche que ya existen): fondo azul noche, línea clara en vez de tinta, índigo y albaricoque iguales, y el 40 % de abajo oscuro y liso. Para la noche no doy colores de la interfaz: las dos paletas no se mezclan (CLAUDE.md).

Otra opción para la noche: sacarla del dibujo de día con `herramientas/noche_nueva.py`, como el resto del arte. Wilmer decide.

(Opcional, el brief no lo pide: si Wilmer quiere arte en las tarjetas del carrusel, serían tres dibujitos de 240 × 180 con fondo transparente, uno por tipo (tarjeta, préstamo, compra a cuotas), con la misma paleta y estilo y sin texto.)

## Errores de consola y desbordes (medidos)
- **Errores de consola en Chromium:** ninguno (`shot.py` a 390, 360 y 320, de día y de noche; `tools/medir.py` con y sin «reducir movimiento»; los casos extra).
- **WebKit:** las capturas salen bien, pero aparece «Origin null is not allowed by Access-Control-Allow-Origin». La copia base sin cambios da el mismo error en WebKit, así que viene de abrir con `file://`, no de la maqueta.
- **Desborde horizontal** (`scrollWidth <= innerWidth`), Hoy, Deudas y Tu plata a 320, 360 y 390, día y noche, con y sin «reducir movimiento»: 0 desbordes (320/320, 360/360, 390/390). Después de pasar el carrusel, tampoco. La medición puede fallar: con `.dcar{overflow:visible}` da `scrollWidth` 766 a 320 y falla.
- **Botones cortados** (`right <= innerWidth`, sin contar las tarjetas del carrusel): 0. Las tarjetas 2 y 3 del carrusel quedan a la derecha de la pantalla a propósito, dentro de su contenedor. La primera se ve entera y el contenedor no se sale.
- **Carrusel:** 86 % medido (241 px a 320, 275 a 360, 301 a 390). Al pasar a la segunda, queda alineada a 20 px y el puntito cambia al 2.
- **Parallax:** 0 px arriba, 6 px a 60 px de scroll, tope de 10 px. Con «reducir movimiento», 0.
- **Casos extra:** compras a cuotas (6 tarjetas, 6 puntitos), nombre de 50 letras (baja en 3 renglones, no se sale), deuda en cero («100% pagado», franja gris), Hoy con todo pagado y la versión en inglés: sin desborde y sin errores.
