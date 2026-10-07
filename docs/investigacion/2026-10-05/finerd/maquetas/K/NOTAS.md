# K · Hojas de plata, avance y ajustes (maqueta, 7 oct)

Base: v7.57 (`proto/l-cambiar` @ 10ded26). Copia de trabajo: `scratchpad/maq-K/app/index.html`. No se tocó `app/`, `pruebas/`, `servidor/` ni el spec. Sin commit ni push.

## 1. Qué es

Las diez pantallas de K con el lenguaje de H2 y menos texto. Lo que va **siempre puesto** y lo que se **prende con una clase en `<body>`**:

| | Cómo se prende | Qué hace |
|---|---|---|
| Cajitas 2 × 2 | siempre | «Cuánto del camino llevás» (pagado, semanas con pagos, pagos anotados) y «Entradas y salidas» (lo que ya tenías, tenés hoy). Fondo azul claro, sin flecha porque en las hojas se leen y no se tocan. A menos de 360 px van en columna. |
| Barras más gruesas | siempre | Camino y ahorro de Tu plata de 8 a 14 px; álbum de 6 a 12 px (+6 px). |
| Flechitas en 347 | siempre | Ajustes y «Más» (las únicas pantallas de K con flechitas) pasan de 370 y 367 a 347. |
| `hoja-franja` | clase | El mismo dibujo de cada hoja, recortado en franja de 104 px justo debajo de la rayita y desvanecido hacia el contenido. Aplica a: lo básico (cartera), entradas y salidas (chanchito), gasto del año (recibo), camino (lámpara) y Ajustes (llavero). Las demás hojas no tienen dibujo y no se les puso. |
| `menos-texto` | clase | Textos propuestos, con claves `px_` en español e inglés (tabla en 4). |
| `atras-arriba` | clase | En el respaldo, «‹ Atrás» arriba (mismo botón de Ajustes) y sin el botón grande de abajo. |

Prender una variante: `document.body.classList.add('hoja-franja')` (o `menos-texto`, `atras-arriba`) antes de abrir la hoja. Las hojas leen la clase al dibujarse.

**Imágenes** (todas en `docs/investigacion/2026-10-05/finerd/imagenes/`, 390 × 844 a 2x, reloj fijo, `loadDemo('base')`, cada columna rotulada):
- `k-cajitas-entradas.jpg`, `k-cajitas-camino.jpg`: hoy | con cajitas | cajitas + franja.
- `k-barras.jpg`: las tres barras, antes y después, con su alto medido.
- `k-franja-chica.jpg` y `k-franja.jpg`: lo básico, gasto del año y Ajustes, chica (hoy) y en franja.
- `k-flechitas.jpg`: Ajustes hoy | Ajustes | «Más», con una línea roja en 347.
- `k-menos-pago-basico.jpg`, `k-menos-ahorro-anio.jpg`, `k-menos-camino-album.jpg`, `k-menos-mas-respaldo.jpg`: hoy y con `menos-texto` (el respaldo también con `atras-arriba`).
- `k-noche.jpg` (entradas, camino y respaldo con todo prendido) y `k-320.jpg` (lo mismo a 320 de ancho).

**Efecto de cada cosa en alto** (medido a 390 × 844): la franja suma 72 px a lo básico, entradas y salidas y gasto del año, 96 px al camino y 110 px a Ajustes. Con la franja, «Entradas y salidas» llega a 767 px y pasa el tope de la hoja (760): se desplaza 7 px. `menos-texto` baja lo básico de 576 a 423 px y entradas y salidas de 694 a 618 px.

## 2. Líneas tocadas

Números de línea en `maq-K/index.sinwebp.html` (la copia sin la línea `WEBP`). El parche `index.html.patch` son 193 líneas contra `maq-v757/index.sinwebp.html`; `patch --dry-run` y después `patch` dan la copia **idéntica** (`cmp` sin diferencias).

| Línea | Qué |
|---|---|
| 467–490 | CSS nuevo, una sola entrada antes de `</style>`: cajitas (`.e1-duo`, `.mini`, copiadas de H2 sin la flecha ni la compacta), `.bar.thick`, flechitas, `hoja-franja`, `atras-arriba`. Sin tocar `:root`. |
| 933–943, 1342–1352 | 29 claves `px_` en español y en inglés (antes de `days:`). |
| 1730 | `shFundLog`: cajitas «Lo que ya tenías» y «Tenés hoy» arriba, la lista de movimientos debajo. Con ₡0 antes de anotar, una sola cajita ancha. |
| 1771 | `vSavings`: la barra del ahorro lleva `thick` (único cambio en esa pantalla). |
| 1795 | `shWay`: tres cajitas (la primera ancha), barra gruesa. |
| 2537 | `achievementsHTML`: sin la frase de arriba con `menos-texto`. |
| 2588–2591 | Ayudas: `kMT()`, `kAA()`, `tm(hoy, propuesto, params)`, `kMini()`. Son `function`, no `const`. |
| 2592, 2626, 2628, 2641 | `shBudget`, `shFund`, `shYearlyView`, `shEss`: el texto cambia con `menos-texto`; los dibujos llevan una clase (`a-wallet`, `a-lamp`…) para el punto de recorte de la franja. |
| 2680 | `shSync`: «‹ Atrás» arriba con `atras-arriba`. |
| 2682 | `shMore`: los ejemplos con `menos-texto`. |
| 2771 | `syncBlock`: los tres textos del respaldo. |

Reglas del repo: sin `(?<`; el único dato del usuario que entra a un texto nuevo (el nombre de la deuda en «Cuánto pago al mes») sigue pasando por `esc()`; letra de las cajitas de 14 px o más; «‹ Atrás» y los botones de 44 px o más.

## 3. Medidas

`tools/medir-K.py` (en `scratchpad/maq-K/tools/`), con Chromium y reloj fijo. Cada una se mostró fallando una vez (`tools/fallar-K.py`).

| # | Medida | Resultado | Cómo se vio fallar |
|---|---|---|---|
| 1 | Sin desborde horizontal: documento, hoja y cada elemento visible, las 12 pantallas, a 390 y 320 de día, variantes apagadas y prendidas, y 390 de noche (4 pantallas) | **ninguno** | Se metió un bloque de 520 px en «camino»: la hoja desbordó 154 px y la medida nombró el `DIV` (23–543). |
| 2 | `right` de las `.chev` a 390 | Ajustes 10 de 10 en 347, «Más» 6 de 6 en 347, Tu plata 9 de 9 en 347 | En `maq-v757`: Ajustes en 370 (10 de 10) y «Más» en 367 (6 de 6): falla, como debe. |
| 3 | Errores de consola | **ninguno** en todas las corridas | `t('px_no_existe')` produce `i18n missing es px_no_existe` y la medida lo recoge. |
| 4 | Paridad de las claves `px_` | 29 en español, 29 en inglés, ninguna vacía, mismas marcas `{x}` | Se quitó una clave del inglés y se cambió una marca en el español: la medida marcó las dos. |
| 5 | Letra de las cajitas ≥ 14 px; botones y «‹ Atrás» ≥ 44 px | 14 px; 44 px (el menor) | Con la bajada forzada a 12 px la medida da 12 y falla. |
| 6 | Alto de las barras (antes → después) | camino 8 → 14, ahorro 8 → 14, álbum 6 → 12 | — (es una medida, no una condición) |

Además, `tools/casos-K.py` (con `assert`, español e inglés): una cajita ancha con ₡0 en «Entradas y salidas», dos con saldo inicial y en orden, tres en el camino sin «pagados de», camino sin pagos ni deudas sin `NaN`, las dos redacciones de «Cuánto pago» con una deuda en cero y de gasto pagado, respaldo encendido con y sin `atras-arriba`, que «‹ Atrás» arriba cierre la hoja, «Más» con y sin ejemplo cargado, y las 9 hojas con las tres variantes sin `⟨clave⟩`, `undefined` ni `NaN`. **Contra `maq-v757` fallan 7 de 14 casos; contra K pasan los 14, en español y en inglés.**

## 4. Tabla de textos (`menos-texto`)

En las 30 frases tocadas: 463 → 305 palabras (−34 %). Lo que se quita sin reemplazo está marcado (se quita). No se tocó ningún botón ni etiqueta de campo.

| Pantalla | Hoy | Propuesto (es) | (en) | Por qué |
|---|---|---|---|---|
| Cuánto pago al mes | Tus pagos suman ₡435,500 al mes. ¿Cuánto más podés pagar cada mes, además? | `px_budget_sub` Tus pagos suman ₡435,500 al mes. ¿Cuánto más podés pagar? | Your payments add up to ₡435,500 a month. How much more can you pay? | «cada mes» y «además» ya los dice la etiqueta «Lo de más, al mes». |
| ídem, una tarjeta | Tu mínimo es {mins} al mes. ¿Cuánto más podés pagar cada mes, además? | `px_budget_sub_one_card` Tu mínimo es {mins} al mes. ¿Cuánto más podés pagar? | Your minimum payment is {mins} a month. How much more can you pay? | igual |
| ídem, un préstamo | Tu cuota es {mins} al mes. ¿Cuánto más podés pagar cada mes, además? | `px_budget_sub_one_loan` Tu cuota es {mins} al mes. ¿Cuánto más podés pagar? | Your installment is {mins} a month. How much more can you pay? | igual |
| ídem, deuda en cero | Incluye los {freed} de {name}, que ya está en cero. Si lo bajás, terminás más tarde. | `px_budget_freed` Incluye {freed} de {name}, que ya está en cero. Bajarlo alarga el plan. | It includes {freed} from {name}, now at zero. Lowering it makes the plan longer. | Se conserva el aviso de la consecuencia. |
| ídem, varias | Incluye {freed} de deudas que ya están en cero. Si lo bajás, terminás más tarde. | `px_budget_freed_many` Incluye {freed} de deudas que ya están en cero. Bajarlo alarga el plan. | It includes {freed} from debts now at zero. Lowering it makes the plan longer. | igual |
| Lo básico (1) | Casa, comida, pasajes y recibos. Con eso sabemos cuánto te queda. | `px_ess_b` Casa, comida, pasajes, recibos, salud, estudio y cuido. Con eso sabemos cuánto te queda. | Home, food, transport, bills, health, school and childcare. With that we know what you have left. | La lista de qué entra sube a la primera línea. |
| Lo básico (2) | Por ejemplo: comida de la casa (súper, pulpería, feria), casa (alquiler), pasajes y gasolina, recibos (luz, agua, internet, celular), salud, estudio y cuido. Si la casa o algún préstamo ya están en Deudas, no los sumés aquí. | `px_ess_help` Lo que ya está en Deudas, no lo sumés aquí. | Whatever is already in Debts, do not add it here. | Se queda lo que evita contar dos veces; los ejemplos (súper, pulpería, luz, celular…) se pierden: ver pregunta 6. |
| Lo básico (3) | ¿Y lo de vez en cuando? Si querés, sumalo a lo básico, o anotá los regalos de diciembre en los gastos del año. | `px_ess_help2` Lo de vez en cuando va en los gastos del año. | Once-in-a-while costs go in your yearly costs. | Se queda a dónde va; se quita la opción de sumarlo a lo básico. |
| Usé mi ahorro | Para eso está. No es un retroceso. | `px_fund_use_sub` Para eso está. | That is what it is for. | Ver pregunta 7: se pierde la frase que tranquiliza. |
| Entradas y salidas, bajada | Lo que agregaste y lo que usaste de tu ahorro de emergencia. | (se quita) | (se quita) | El título, el dibujo y las filas «Agregué» y «Usé» lo dicen. |
| Entradas y salidas, «ya tenías» | Antes de empezar a anotar | `px_fl_start_sub` Antes de anotar | Before logging | Cabe en la cajita en una línea. |
| Entradas y salidas, vacía | Todavía no anotaste entradas ni salidas. | `px_fl_empty` Nada anotado todavía. | Nothing logged yet. | |
| Gasto del año, si empezás hoy | Si empezás hoy de cero, necesitás ₡70,000 al mes hasta diciembre. | `px_yv_start` Si empezás hoy de cero: ₡70,000 al mes hasta diciembre. | If you start from zero today: ₡70,000 a month until December. | Se conserva «de cero» (el supuesto). |
| Gasto del año, pagado una vez | Pagado ✓ el {date}. Ya no hace falta apartar para este gasto. | `px_yv_paid_once` Pagado ✓ el {date}. Ya no hay que apartar. | Paid ✓ on {date}. Nothing more to set aside. | |
| Gasto del año, pagado cada año | Pagado ✓ el {date}. Desde {month} se empieza a apartar para el próximo. | `px_yv_paid_year` Pagado ✓ el {date}. Volvés a apartar desde {month}. | Paid ✓ on {date}. You start setting aside again from {month}. | |
| Camino, el pagado (con la cajita) | ₡492,000 pagados de ₡16,712,000 · 3% pagado | `px_way_paid` Pagado, y `px_way_of` de ₡16,712,000 · 3% (bajo ₡492,000 grande) | Paid, and of ₡16,712,000 · 3% | La frase la reemplaza la cajita. Estas dos claves van **siempre**, con o sin `menos-texto`. |
| Camino, al pie | Cada colón que baja tu saldo trae horas a casa. Los intereses y las pólizas no cuentan. | `px_prog_sub` Solo cuenta lo que baja tu saldo, sin intereses ni pólizas. | Only what lowers your balance counts, not interest or insurance. | Se queda la regla de qué cuenta; se quita la frase motivadora. |
| Álbum, arriba | Cada logro te pega un sticker. Los pendientes muestran cuánto falta. | (se quita) | (se quita) | Los casilleros vacíos ya muestran «0 de 1 mes». Los 26 textos de cada sticker quedan: ver pregunta 8. |
| Ajustes | (solo rótulos y valores) | sin cambio | sin cambio | No hay frases que acortar. «Moneda, ejemplos, archivos y recorrido» bajo «Más» dice qué hay adentro; ver pregunta 9. |
| Más, ejemplo cargado | Estás viendo datos de ejemplo. Elegí otro caso para ver cómo cambia el plan y por qué se sugiere cada orden. Lo que hayás cambiado en el ejemplo se reemplaza. | `px_demo_hint` Estás viendo datos de ejemplo. Elegí otro caso para ver cómo cambia el plan. Lo que cambiaste en el ejemplo se reemplaza. | You are looking at sample data. Pick another case to see how the plan changes. Whatever you changed in the sample is replaced. | Se conserva el aviso de que se reemplaza. |
| Más, sin ejemplo | Para probar la app con otros casos. Cargar un ejemplo reemplaza tus datos: antes tocá «Descargar respaldo», más abajo, y con «Restaurar un respaldo» volvés a lo tuyo. | `px_demo_hint_own` Cargar un ejemplo reemplaza tus datos: antes tocá «Descargar respaldo», más abajo. Con «Restaurar un respaldo» volvés a lo tuyo. | Loading a sample replaces your data: first tap “Download backup”, below. With “Restore a backup” you get yours back. | Se quita «Para probar la app con otros casos»; se conserva cómo no perder lo tuyo. |
| Más, ejemplo 1 | El de siempre: la más pequeña también es la más cara. | `px_demo_base_b` La más pequeña es también la más cara. | The smallest is also the most expensive. | |
| Más, ejemplo 2 | Una tarjeta grande al 36 % y un préstamo familiar sin intereses: la más cara primero ahorra mucho. | `px_demo_cards_b` Una tarjeta al 36 % y un préstamo sin intereses: primero la más cara. | A card at 36% and an interest-free loan: most expensive first. | |
| Más, ejemplo 3 | Cinco deudas pequeñas, una sin intereses: la más pequeña primero da victorias rápidas. | `px_demo_small_b` Cinco deudas pequeñas: la más pequeña primero da victorias rápidas. | Five small debts: smallest first gives quick wins. | |
| Más, ejemplo 4 | Deudas grandes con pólizas y un microcrédito al 51,5 %. | `px_demo_house_b` Con pólizas y un microcrédito al 51,5 %. | With insurance and a microloan at 51.5%. | El título ya dice «Hipoteca, carro y microcrédito». |
| Más, ejemplo 5 | Apenas alcanza para los pagos de las deudas y el salario no da. | `px_demo_tight_b` Apenas alcanza para los pagos. | It barely covers the payments. | |
| Más, ejemplo 6 | La primera deuda en caer cambia según el orden. Miralo en «Revisar mi plan». | `px_demo_split_b` El orden cambia cuál cae primero. Miralo en «Revisar mi plan». | The order changes which one falls first. See it in “Review my plan”. | Se conserva dónde verlo. |
| Más, ejemplo 7 | Una tarjeta al 36 % y cuatro compras a cuotas sin intereses: lo de más va a la tarjeta y una compra termina este mes. | `px_demo_cuotas_b` Una tarjeta al 36 % y cuatro compras a cuotas sin intereses. | A card at 36% and four interest-free installment purchases. | |
| Respaldo, sin internet | El respaldo necesita internet y abrir la app desde su dirección web. | `px_sy_na` Necesita internet y abrir la app desde su dirección web. | It needs internet and opening the app from its web address. | El título ya es «Tu respaldo». |
| Respaldo, iPhone | Para que funcione bien en iPhone, agregá Homecoming a la pantalla de inicio: en Safari, Compartir › Agregar a inicio. | `px_sy_install` En iPhone, agregá Homecoming a tu pantalla de inicio: en Safari, Compartir › Agregar a inicio. | On iPhone, add Homecoming to your Home Screen: in Safari, Share › Add to Home Screen. | |
| Respaldo, qué es | Tus números se guardan cerrados en nuestro servidor, con una llave que solo tienen tus teléfonos. Nosotros no la podemos abrir. Sirve si perdés el teléfono, si usás dos o si llevan las cuentas en pareja. | `px_sy_off_hint` Tus números se guardan cerrados en nuestro servidor; la llave solo la tienen tus teléfonos y nosotros no podemos abrirlos. Sirve si perdés el teléfono, usás dos o llevan las cuentas en pareja. | Your numbers are stored locked on our server; only your phones have the key and we cannot open them. It helps if you lose your phone, use two, or keep the accounts as a couple. | Se acorta, no se borra: dice que está cifrado, dónde está y quién tiene la llave. Es el recorte más chico (36 → 33 palabras) a propósito. |

## 5. Lo que no se pudo

- **Revisión independiente (regla 12):** esta maqueta **no pasó por el agente `revisor-entrega`**; no tengo cómo llamarlo desde aquí. Las pruebas y las capturas las hice yo, y las pruebas que escribí las diseñé yo mismo. Falta ese paso antes de mostrarla como entrega.
- **Respaldo ya encendido:** no hay captura. Está probado por código (caso 7: el botón de arriba y ninguno grande abajo, y que «‹ Atrás» cierre), pero la pantalla con estado y cinco botones no se vio con ojos. Las capturas del respaldo son la rama «sin internet» porque la maqueta se abre desde `file://`; la rama real de http no está capturada.
- **Hojas sin dibujo:** «Cuánto pago al mes», «Agregué / Usé», álbum, «Más» y respaldo no tienen dibujo, así que `hoja-franja` no les cambia nada (por la regla del encargo, no se les puso).
- **«¿Cómo funciona esta pantalla?»:** en Tu plata y Progreso termina en 370, no en 347. No es de K (es de la ronda I) y no lo toqué; lo vi al medir.
- **Un solo cambio en Tu plata:** la barra del ahorro lleva la clase `thick` en `vSavings` (línea 1771). Si la ronda I también edita esa función, el parche va a chocar en esa línea.
- **Cajitas en pantallas bajas:** la variante compacta de H2 (`h-compacta`) no se trajo; las hojas se desplazan, así que no hace falta para que se vea el botón.
- **Inglés:** las 29 frases nuevas en inglés no las revisó una persona. Las 9 hojas se dibujan en inglés sin claves rotas, nada más.

## 6. Preguntas para Wilmer

1. **Cajitas del camino:** son tres (pagado ancha arriba, y semanas y pagos debajo). ¿Preferís cuatro, 2 × 2, con el porcentaje como cuarta cajita («3 %»)? Hoy el porcentaje va dentro de la primera.
2. **Fondo de las cajitas en las hojas:** azul claro, como «Sus datos» y los otros bloques de las hojas. En Hoy son tarjetas blancas con borde; en una hoja blanca no se verían. ¿Está bien?
3. **Grosor de las barras:** subí 6 px (14 y 12). Vos dijiste «unos cuantos px más». ¿Muy gruesas, o se notan lo justo? La barra del ahorro lleva las marcas de 1, 2 y 3 meses y se ve bien a 14.
4. **Franja:** los dibujos de las hojas son objetos sueltos (cartera, chanchito, recibo, lámpara, llavero), no escenas como la ventana de Hoy. Recortados en franja se reconocen, pero algunos quedan cortados (la lámpara sin el puff, la cartera sin la mesa). Suma de 72 a 110 px de alto. Mi lectura: sirve donde la hoja es de leer (camino, entradas y salidas, Ajustes) y estorba donde hay un campo (lo básico). ¿Franja en unas y chica en otras?
5. **«‹ Atrás» arriba:** lo hice solo en el respaldo, como pediste. «Más» y las hojas de cada dato de Ajustes (nombre, salario, horas…) siguen con el botón grande abajo. ¿Las paso también?
6. **Lo básico:** el texto nuevo pierde los ejemplos concretos (súper, pulpería, feria, luz, agua, celular, gasolina). Para quien no sabe qué meter, esos ejemplos pueden ser lo más útil de la hoja. ¿Los dejamos, o los pasamos a «¿Cómo funciona esta pantalla?»?
7. **«No es un retroceso»** (Usé mi ahorro): la quité porque es una frase de ánimo, no un dato. Pero es de las pocas frases con tono. ¿La dejamos?
8. **Álbum:** se quitó la frase de arriba, pero quedan 26 textos de logro («Terminaste Armá tu plan.», «Dos meses seguidos con todo pagado.»…). Son el 80 % del texto de esa hoja. ¿Los acortamos en otra ronda?
9. **Ajustes:** no tiene frases. ¿Quitamos la bajada de «Más» («Moneda, ejemplos, archivos y recorrido»)? Quedaría una fila sin pista de lo que hay adentro.
10. **Flechitas a 320:** al meter las filas de Ajustes hasta 347 queda menos ancho para el nombre, y a 320 «Lo que te llega al mes» y «Horas que trabajás al mes» bajan a dos renglones. No desborda, pero se nota.
11. **«Cuánto pago al mes» y «Gasto del año»:** no les puse cajitas (el encargo no las pedía; «Sus datos» sigue como lista). Si querés cajitas en «Cuánto pago al mes» («Tus pagos suman» y «En total»), es una ronda aparte.

## 7. No comprobado en iPhone ni en Safari real

Todo se midió y se vio en Chromium (Playwright de Python, sin WebKit). No comprobado en iPhone, en Safari ni instalada:
- `grid-template-rows: subgrid` de las cajitas (Safari 16 o más; si no lo soporta, las alturas de las cajitas de una fila no se igualan);
- el recorte de la franja con `mask-image` y `object-fit: cover` sobre una `<img>` (con prefijo `-webkit-` puesto);
- la rayita de la hoja sobre la franja, y cómo se ve el borde redondeado de la hoja;
- el tamaño real de las barras en la pantalla del teléfono y el gesto de atrás con «‹ Atrás» arriba;
- el 347 ± 1 contra un iPhone con letra grande (la app hoy no la sigue).

## Revisión independiente (7 oct)
Revisor: `revisor-entrega`, dentro del workflow wf_39ad580a-62c; guiones en `scratchpad/rev-K/`. **No bloquea nada.** Midió con su propio guion: flechitas a 347, barras de 14/12/14 px y ningún desborde en 3 anchos × día y noche × es y en.

**Correcciones a estas notas:**
- **`hoja-franja` toca más hojas de las que dice §1.** La regla es general. Con la clase prendida pasan a franja también «Debés en total», «Pagos de este mes», «Me cayó plata extra», el historial de una deuda, «¿Cuál me conviene?» y «¿Y si…?», con el recorte por defecto. Si se elige franja, hay que acotar la regla a cada dibujo.
- **WebKit sí corre en el contenedor** (`/opt/pw-browsers/webkit-2359`):
  - `subgrid`, `mask-image` y `object-fit` funcionan ahí.
  - Sigue sin comprobar en iPhone y en Safari de iOS.
- **K no entra limpio encima de la ronda I.** Chocan el trozo de CSS y `vSavings`. Hay que unirlos a mano.

**Agujero de antes de K:** «Cambiar» en «Sus datos» de un gasto del año mide 74 × 26 px, menos de los 44 de alto. Igual que en v7.57.

**Lo que `menos-texto` quita además de lo preguntado** (preguntas para Wilmer):
- `px_demo_cuotas_b` pierde «lo de más va a la tarjeta y una compra termina este mes».
- `px_demo_hint` pierde «por qué se sugiere cada orden».
- `px_yv_paid_year` pierde «para el próximo».

**El respaldo con «‹ Atrás» arriba:**
- Sin el botón grande, «Apagar en este teléfono» queda donde estaba «Atrás».
- «Borrar mi copia del servidor» sigue abajo, al lado.
- Los dos piden confirmación.

**Revisar con regla 7:** `px_way_paid` y `px_way_of` se leen juntos («Pagado ₡492,000 de ₡16,712,000 · 3%»), pero van en líneas separadas.
