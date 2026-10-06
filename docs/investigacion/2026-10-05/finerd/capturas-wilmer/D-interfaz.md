# Capturas de Wilmer · D. La interfaz de finerd, con capturas reales, al lado de Homecoming

*Corregido el 6 oct con el veredicto del escéptico (`esceptico.md`): 18 correcciones aplicadas, 0 no aplicadas (ver su informe).*

5 oct 2026 (escrito el 6). Solo investigación: no toca la app. Marcas: [V] visto en la imagen o leído en fuente primaria · [I] inferencia mía · [NV] no verificado.

**No comprobado en iPhone.** Las cuatro imágenes de finerd son marketing con datos de ejemplo (marcas australianas), vistas en el visor de la App Store de tu teléfono. Las de Homecoming salen de Chromium (copia v7.55, la que probaste), no de Safari.

---

## 0. En corto

1. **Homecoming no tiene menos texto que finerd. Tiene 3 a 4 veces más palabras.** Primera pantalla: Hoy 42, Deudas 41, Tu plata 58. Los teléfonos dibujados de finerd: 10 a 14. [V conteo] Ojo: no es parejo. En la 2 se ve ≈48 % del alto del teléfono y en la 1 ≈93 %; la 3 sale cortada. La razón compara media pantalla de venta con una pantalla entera. [V medido; I la proporción] finerd pone cifras donde Homecoming pone frases: hasta 15 cifras en una pantalla. [V]
2. **Homecoming sí gana en jerarquía.** Las tarjetas principales tienen una cifra que manda (Tu próximo pago, Debés en total, Tu plan, Lo que te queda, Ahorro): 33,6 px contra 17 px. Otras siete no tienen ninguna. [V estilos medidos] En las cuatro de finerd no hay cifra grande: en el resumen de la 1, rótulo gris a la izquierda y cifra blanca a la derecha, del mismo tamaño; en el Sankey, el rótulo va arriba de la cifra. Ordenan la vista el color y las barras. [V]
3. **Lo mejor de finerd para mirar: la fila que es barra.** En el presupuesto, el fondo de cada fila se llena según lo gastado. Medí los rellenos: Total 81 %, Home 98 % y Fun 60 % calzan; Food llena ≈70 % y dice 72 %. [V medición] En Homecoming, «Tus deudas» no dice cuánto llevás pagado de cada deuda; la única barra de estas tres pestañas es la del ahorro. [V]
4. **Contraste: los dos pasan el mínimo (4,5:1).** El gris de finerd mide ≈5,2–5,5:1 en estas capturas; el de Homecoming, 6,59:1 de día y 9,00:1 de noche. [V CSS] Ojo: en la imagen de finerd.ai que usó D3 el gris es más oscuro (~2,4:1, pico 3,3:1). Son dos grises distintos; no es un error de D3. [I]
5. **finerd marca «te pasaste» solo con rojo** (Shopping $460 / $400): sin palabra ni ícono. Con daltonismo rojo-verde, el rojo y el verde de las filas se parecen mucho (simulación). Queda la cifra. [V imagen · I simulación]
6. **Solo se ve modo oscuro.** La ficha habla de un ajuste «Appearance» (modo compacto, esconder montos), pero no encontré «light mode». [V capturas y ficha · NV adentro de la app] Homecoming tiene claro y oscuro. [V]
7. **Tono de entendido y en inglés**: «money leaks», «boring stuff», «nerd». Le sirve a su público; al de Homecoming no. [V textos · I juicio]
8. **El movimiento no se ve** en imágenes fijas: ni el de finerd ni el de Homecoming (sus capturas son con «reducir movimiento»). [V]
9. **Tres flojeras de Homecoming que salieron al medir:** las horas (lo que nadie más hace) van a 17 px en Hoy; la burbuja «Más abajo» tapa 4 palabras al entrar en Deudas y 4 en Tu plata; los encabezados de tarjeta tienen tres estilos. [V]

---

## 1. Las cuatro capturas

La 3 parece la primera del carrusel: no asoma otra a la izquierda y trae el logo. [I] Las horas: 3 y 4 a las 5:49, 1 y 2 a las 5:50. [V]

| # | Copia | Titular (fuera del teléfono) | Qué hay en el teléfono dibujado |
|---|---|---|---|
| 1 | `../imagenes/finerd-tienda-1-presupuesto.jpg` | «Find where / money leaks» | «July 2026» con ‹ ›; dona «81%»; Planned $6,500, Spent $5,265, Remaining $1,235 (en verde); «Expenses»; filas Total, Home, Fun, Shopping, Food, cada una con «gastado / tope» y relleno. Fun y Shopping salen del marco, agrandadas. [V] |
| 2 | `../imagenes/finerd-tienda-2-aburrido.jpg` | «Let finerd do / the boring stuff» y 5 pastillas: CATEGORISATION, ADD BY VOICE, ORDERS FROM EMAIL, LEARNS FROM EDITS, RECEIPT SCANNER | «Transactions»; «Saturday, 26 September»: Coles $84.52 (Groceries, Flowers); «Friday, 25 September»: Ampol $71.38 (Fuel), Stan $17.99 (Subscriptions). [V] |
| 3 | `../imagenes/finerd-tienda-3-flujo.jpg` | logo + «The most / automated / money tracker» (las dos últimas líneas en verde) | Teléfono inclinado; «Cash Flow»: diagrama de bandas (Sankey). Net Change $21,600; Expenses $72,000 → Housing $34,800, Food & Essentials $17,600, Travel $11,200, Other $8,400; Debts $9,600 → Lachie $5,700, Jack $3,900; Investments $18,000. [V] |
| 4 | `../imagenes/finerd-tienda-4-applepay.jpg` | «Track every / Apple Pay tap» | No hay pantalla de finerd: una tarjeta dibujada como aviso [I fuerte, A], «CommBank / Coles / $118.36» con un ícono morado (Atajos, según A [I fuerte]), una flecha, la fila «Coles · Groceries · $118.36», y la foto de una mano pagando en un datáfono. [V] |

![1](../imagenes/finerd-tienda-1-presupuesto.jpg) ![2](../imagenes/finerd-tienda-2-aburrido.jpg) ![3](../imagenes/finerd-tienda-3-flujo.jpg) ![4](../imagenes/finerd-tienda-4-applepay.jpg)
*Las cuatro imágenes de la ficha de finerd en la App Store, en orden (1 presupuesto, 2 lo aburrido, 3 flujo, 4 Apple Pay) · capturas que mandó Wilmer*

Las cuentas de las imágenes cuadran: 6,500 − 5,265 = 1,235; 5,265 ÷ 6,500 = 81 %; 34,800 + 17,600 + 11,200 + 8,400 = 72,000; 5,700 + 3,900 = 9,600. [V]

---

## 2. finerd, criterio por criterio

### Claridad (¿se entiende sin leer?)

- **Sí:** la lista de movimientos (2): logo, comercio, monto a la derecha, categoría con ícono abajo. Y el antes y después de Apple Pay (4): tarjeta, flecha, fila. [V]
- **A medias:** la dona dice «81%», pero no de qué. Hay que leer al lado «Planned» y «Spent». [V] En «$460 / $400» nada dice cuál es lo gastado y cuál el tope. [V]
- **No, para quien no sabe de finanzas:** el Sankey (3). Bandas que se abren de «Expenses» a cuatro destinos. «Debts» va a «Lachie» y «Jack» [V], que parecen personas [I], sin explicar. Leerlo pide práctica. [I]

### Cantidad de texto

Conté palabras (todo lo que tiene letras) y cifras aparte. Sin la barra de estado del teléfono dibujado. [V]

| Captura | Palabras en el teléfono | Cifras en el teléfono | Total | Palabras fuera del teléfono |
|---|---|---|---|---|
| 1 presupuesto | 10 | 15 | 25 | 4 |
| 2 «boring stuff» | 12 (más «coles» y «Stan.» dentro de los logos) | 5 | 17 | 18 (6 del titular, 12 de las pastillas) |
| 3 flujo | 14 (más «&») | 10 | 24 | 5 y el logo |
| 4 Apple Pay | 4 (en las dos tarjetas; no hay teléfono de finerd) | 2 | 6 | 5 |

Ojo con comparar: son imágenes de venta, elegidas y recortadas. Una pantalla real de finerd puede tener más. [I] La imagen de finerd.ai (D3, `eu-finerd-1.jpg`) sí es más densa: patrimonio, gráfico, gasto, dona y cuatro categorías juntas. [V]

![finerd.ai, imagen más densa](../imagenes/eu-finerd-1.jpg)
*Imagen de la web de finerd.ai, recorte de 300 px · D3 · [V]*

### Jerarquía

- Lo más grande de cada imagen es el titular, fuera del teléfono. [V]
- **Dentro del teléfono no hay cifra grande.** Rótulo gris a la izquierda, cifra blanca a la derecha, la misma altura de letra: «Planned» 35 px de alto y «$6,500» 48 px, en píxeles de tu captura (el «$» sobresale arriba y abajo). [V medición] No es «rótulo chico arriba, cifra grande abajo». Ese patrón sí sale en finerd.ai: «Net Worth» chico, «$212,600» grande. [V `eu-finerd-1.jpg`]
- Escala dentro del teléfono: de ~14 pt (subtítulo de categoría) a ~20 pt (filas del presupuesto). Calibré con la hora «9:41» del teléfono dibujado (17 pt en iOS; 29 px de alto). [I]
- **El color manda:** lo que queda, en verde ($1,235); Shopping, roja; Fun, anaranjada. [V] Pero Fun va anaranjada al 60 % y Home verde al 98 %: el color no dice «qué tan cerca del tope». No sé si es color de categoría o puesto para la venta. [V cifras · I lectura]
- Fun y Shopping miden ~1,28 veces las otras filas: es un recurso de la imagen, no de la app. [V medición · I]

### Movimiento

No se ve animación en una imagen fija. [V] Lo que sugieren:
- tarjetas que «saltan» fuera del teléfono (1);
- teléfono inclinado en 3D y bandas que fluyen (3);
- flecha curva de un aviso a una fila, y una mano que paga (4).

El carrusel con capturas vecinas asomando es el visor de la App Store, no finerd. [V] Cómo se mueve la app de verdad: [NV].

### Tono

- «Find where money leaks»: la plata «se fuga»; habla de control. [V texto · I]
- «Let finerd do the boring stuff»: admite que anotar gastos aburre; voz de colega. [V · I]
- «The most automated money tracker»: superlativo que no se puede comprobar. [V · I]
- «Track every Apple Pay tap»: «every» promete de más; A2 halló fallas en el foro de Apple. [V texto · V A2]
- La marca es «fin + nerd». En España la ficha dice «finanzas modo friki»; en Costa Rica, «Control de Gastos». [V A1]
- «Categorisation» con s: inglés británico o australiano, como CommBank, Coles, Ampol y Stan. [V · I]

### Accesibilidad

| Qué | Ejemplo | Medida | Marca |
|---|---|---|---|
| Gris sobre verde oscuro | «Planned», «Expenses», «Saturday, 26 September», «Groceries», «Fuel» | 5,1–5,5:1 (pasa 4,5:1) | [I] medido en la captura |
| Blanco sobre verde oscuro | «$6,500», «Coles», «$84.52» | 14,9–17:1 | [I] |
| Blanco sobre rojo y sobre anaranjado | «Shopping», «Fun» | 10,1:1 y 7,6:1 (en P3; 10,3 y 7,6 leído como sRGB) | [I] |
| Verde de lo que queda | «$1,235» | 14,5:1 | [I] |
| Tamaño relativo | subtítulo ~14 pt, comercio ~15 pt, fecha ~16 pt, filas del presupuesto ~20 pt | | [I] calibración |
| Rojo para «se pasó» | Shopping $460 / $400 | Sin palabra ni ícono; quedan la fila llena y la cifra. Simulando daltonismo rojo-verde (Machado 2009), el rojo #682010 y el verde #203828 pasan a dos oliva oscuros: la diferencia baja de ~80 a ~26–35 (distancia RGB) | [V] · [I] simulación |
| Íconos con texto | canasta + «Groceries», bomba + «Fuel», flor + «Flowers» | Todos los de categoría llevan palabra. Las flechas ‹ › del mes van solas | [V] |
| Etiqueta de accesibilidad de la App Store | | Vacía | [V] D3 |
| Texto grande del sistema, VoiceOver | | | [NV] |

Sobre el ~2,7:1 de D3: medí la misma imagen de finerd.ai (`eu-finerd-2.jpg`) y da ~2,4:1, con pico 3,3:1. Probé el medidor con letra de 10 px reducida: el pico queda cerca del real. O sea, ese gris de la web sí es más oscuro que el de la tienda. [I]

![finerd.ai, medida de contraste](../imagenes/eu-finerd-2.jpg)
*La misma imagen de la web de finerd.ai que se midió, recorte de 300 px · D3 · [I]*

### Modo oscuro

- Las cuatro son oscuras: página negra (#000000), pantalla verde petróleo (#082020 arriba, #001010 al centro), piso con cuadrícula azul petróleo (#183848). [V muestreo de píxeles]
- Modo claro: no aparece en ninguna. Las notas de versión mencionan «Appearance» con «compact mode» y «Hide amounts»; no encontré «light mode» ni «dark mode». [V ficha guardada · NV adentro de la app]

### Primer uso

No se ve en ninguna captura. [V] De la ficha: prueba gratis y conectar bancos; ninguno de Costa Rica. [V A1]

---

## 3. Patrones de diseño de finerd

| Patrón | Dónde | Qué logra | ¿Para Homecoming? [I] |
|---|---|---|---|
| Fondo verde petróleo con degradado y piso de cuadrícula | todas | Marca que se reconoce; aire «tecnológico» | No. Homecoming es papel e índigo; la paleta no se cambia sin tu aprobación. |
| **Fila que es barra** (el fondo se llena según lo gastado) | 1 | Ver de un vistazo cuánto va de cada cosa | **Sí, como idea:** una barra por deuda con lo pagado. Spec primero. |
| Pastillas en mayúsculas, fondo oscuro saturado (#103860, #380010, #103820, #280838, #382808) y borde más claro | 2 | Lista de funciones rápida | Poco: frases largas en mayúsculas cuestan leer. |
| Logos de comercios redondos | 2 y 4 | Reconocer sin leer | No aplica: Homecoming no conecta bancos ni comercios. |
| Sankey | 3 | Ver adónde se va todo | No para este público. |
| Titulares en letra geométrica ancha y gruesa, con dos pesos (primera línea media, segunda negra) | 1 a 4 | Golpe en la tienda | Solo es de venta: dentro del teléfono la letra es una sans neutra, parecida a la del sistema. [V · I] |
| Teléfono inclinado, tarjetas fuera del marco, foto con mano | 1, 3 y 4 | Vender | Para una futura página, no para la app. |
| Mascota en el ícono (un nerd con lentes y una tarjeta amarilla) | 3 | Personalidad | Homecoming ya tiene arte propio y más rico. |

Corrección a D3: decía «no ilustra». Adentro no ilustra; el ícono sí es un dibujo. [V]

---

## 4. Homecoming con las mismas medidas

Estilos leídos con `getComputedStyle` en la copia v7.55, 390×844, datos de ejemplo. [V]

| Papel | Ejemplo | Tamaño y letra |
|---|---|---|
| Título de pantalla | «Hola, Wilmer», «Deudas», «Tu plata» | 34,4 px, Georgia, 700 |
| Cifra principal | «₡140,000», «₡16,220,000», «₡41,292» | 33,6 px, sistema, 700 |
| Título de tarjeta | «Tus deudas», «Los que llegan una vez al año» | 22 px, Georgia, 700 |
| Texto, filas, botones | «Tarjeta BAC», «₡800,000», «Ya pagué» | 17 px |
| Rótulo en mayúsculas y subtítulo | «TU PRÓXIMO PAGO», «Casa, comida, pasajes y recibos» | 14 px |
| **Las horas** | «1,935 h» en Hoy | **17 px**, 650 |

Contraste (medido en las capturas; calza con los colores de CSS): [V/I]

| Qué | Día | Noche |
|---|---|---|
| Rótulo gris («DEBÉS EN TOTAL», subtítulos) | 6,59:1 | 9,00:1 |
| «TU PRÓXIMO PAGO» índigo sobre celeste | 5,78:1 | 6,16:1 |
| Cifras | 11,10–13,33:1 | 9,21–12,08:1 |
| Pestaña sin elegir | 6,21:1 | 10,13:1 |

Palabras en la primera pantalla, entre el encabezado y la barra de pestañas, sin «homecoming», sin las pestañas y sin la burbuja «Más abajo» (conteo con script; Hoy revisado a mano): [V]

| Pestaña | Palabras | Cifras | Total | Tapadas por «Más abajo» |
|---|---|---|---|---|
| Hoy | 42 | 7 | 49 | 0 enteras (corta el borde de «a ₡8,382 la hora de») |
| Deudas | 41 | 6 | 47 | 4 («₡520,000 al mes: ₡84,500») |
| Tu plata | 58 | 3 | 61 | 4 («sencillo para que la») |

El subtítulo de pestaña y «¿Cómo funciona esta pantalla?» suman 9 palabras en Hoy, 13 en Deudas y 18 en Tu plata. [V]

Arte: ventana, reloj de arena, billetera en la mesa, chanchito en la cómoda, tarjetas; con versión de noche. [V capturas]

---

## 5. Lado a lado

Notas de 1 a 5 (5 = mejor). En «Texto», 5 = poco texto, con esta regla: palabras + cifras en la primera pantalla ≤15 → 5 · 16–25 → 4 · 26–40 → 3 · 41–60 → 2 · más de 60 → 1. «?» = no se puede ver en estas imágenes.

| Criterio | finerd (tienda) | Hoy | Deudas | Tu plata | Evidencia |
|---|---|---|---|---|---|
| Claridad | 3 | 4 | 4 | 3 | finerd: lista y Apple Pay se entienden solas; «81%» sin decir de qué, «$460 / $400» sin decir cuál es el tope, Sankey difícil. Hoy: un pago, una cifra, un botón; la línea «₡16,220,000 · a ₡8,382 la hora de trabajo» es densa. Deudas: «Debés en total… En 3 deudas.» claro; «Tus pagos / Lo de más / Al mes, en total» pide leer tres filas. Tu plata: «₡41,292» y «unos ₡9,000» por semana no se explican entre sí a primera vista (duda abajo). |
| Texto | 4 | 2 | 2 | 1 | finerd 17–25; Hoy 49; Deudas 47 (51 con lo tapado); Tu plata 61 (65). |
| Jerarquía | 3 | 4 | 4 | 4 | finerd: rótulo y cifra iguales, lado a lado; manda el color. Homecoming: rótulo 14 px → cifra 33,6 px → frase 17 px → acción, igual en las tres. Le resta: el título (34,4 px) casi igual a la cifra (33,6 px) compite, y las horas van chiquitas. |
| Movimiento | ? | ? | ? | ? | No se ve. finerd sugiere tarjetas que saltan, inclinación, flujo. Homecoming tiene carretes de 0,9–1,8 s, pasos que se deslizan, fundido entre pestañas y hojas que se arrastran [V CLAUDE.md], pero las capturas son con reducir movimiento. |
| Tono | 2 | 4 | 4 | 4 | finerd: inglés, «nerd», superlativos (bien para expertos). Homecoming: voseo y palabras de la casa («Toca pagar el 5.», «¿Te cayó plata extra?», «Un orden sencillo para que la plata alcance.»). No probado con personas. |
| Accesibilidad | 3? | 4 | 4 | 4 | finerd: gris 5,2–5,5:1, íconos con texto; rojo sin palabra, flechas sin texto, etiqueta de la App Store vacía. Homecoming: 5,78–13,33:1 de día y 6,16–12,08:1 de noche; letra mínima 14 px; «Apartado ✓» y «1 mes / 2 meses / 3 meses» con texto además del color. Le resta: «Más abajo» tapa texto; texto al 200 % y VoiceOver sin probar en iPhone; el botón rojo de confirmar mide 2,4:1 de noche [V CLAUDE.md] (no sale en estas pantallas). |
| Modo oscuro | 4 | 5 | 5 | 5 | finerd: oscuro cuidado, claro no visto. Homecoming: claro y oscuro con arte de noche, contrastes altos de noche. En Chromium. |
| Primer uso | 2 | ? | ? | ? | finerd: no se ve; ficha: prueba y conectar bancos, ninguno tico [V A1]. Homecoming: bienvenida y 3 preguntas [V CLAUDE.md]; no está en estas capturas y no la miré hoy. |

**Duda de claridad en Tu plata** [I]: Hoy dice «Te quedan ₡41,292 hasta el 24». Del 5 al 24 son unas 2,7 semanas; si alguien divide, le da ~₡15,000 por semana, no «unos ₡9,000». ₡41,292 × 12 ÷ 52 ≈ ₡9,500: parece «por semana de un mes». La prueba `v734test` dice que cuadra con Hoy y el recibo; no la revisé. Lo que señalo es la lectura, no la cuenta.

---

## 6. Veredicto honesto

**Homecoming está por encima en:**
1. **Una cifra que manda** en las tarjetas principales (casi el doble del texto); otras siete no tienen. En finerd no hay cifra dominante en estas pantallas. [V]
2. **Una acción a la vista**: «Ya pagué» grande en Hoy. En las capturas de finerd no se ve ningún botón de acción; solo el selector del mes («July 2026» con ‹ ›). [V]
3. **Arte propio** que cuenta algo (ventana, reloj de arena, billetera, chanchito). finerd muestra logos, íconos y gráficos; dibuja solo su ícono. [V]
4. **Claro y oscuro**. De finerd solo se ve oscuro. [V]
5. **Voseo y palabras de la casa**, contra inglés de entendido. [V]
6. **Estado con palabra o ✓**, no solo color. [V]

**A la par:**
- Contraste del gris: los dos pasan 4,5:1 en lo medido. [I]
- Tarjetas redondeadas con rótulo y cifra; lista con nombre a la izquierda, monto a la derecha y subtítulo gris abajo («Tus deudas» de Homecoming se parece a «Transactions» de finerd). [V]
- Íconos siempre con palabra (categorías en finerd, pestañas en Homecoming). [V]

**Homecoming está por debajo en:**
1. **Palabras por pantalla**: 41–58 contra 10–14. Lo de «menos texto» que traía el encargo no se sostiene. [V conteo]
2. **Densidad útil**: finerd muestra cinco categorías con su avance en una pantalla; Homecoming, unas dos tarjetas, y hay que bajar para ver cada deuda. [V] Ojo: más densidad choca con 6l (simplificar) y con «la simpleza es el secreto del producto». Es un dato, no una meta.
3. **Barras de avance en fila**: en finerd la fila misma es la barra. En Homecoming, «Tus deudas» y «Cuánto va a cada deuda este mes» no muestran cuánto llevás pagado. [V]
4. **Consistencia de encabezados**: tres estilos de tarjeta. Solo rótulo («TU PLAN»), solo título en Georgia («Tus deudas», 22 px), y rótulo más título que se repite («TU AGUINALDO» / «Tu aguinaldo»). Dentro del teléfono, finerd parece usar una sola letra. [V encabezados · I letra de finerd] La escala de Homecoming sí es ordenada (14 / 17 / 22 / 33,6 / 34,4 px); el roce es el título casi igual a la cifra. [V]
5. **Lo propio, chiquito**: las horas, que ninguna otra app muestra (D3), van a 17 px en Hoy. [V]
6. **«Más abajo» tapa texto** al entrar en Deudas y Tu plata. [V]

---

## 7. Fila de finerd corregida para la tabla de D3

Texto exacto para reemplazar la fila de finerd en «Tabla final: app × criterio» de `D3-europa-internacional.md`:

```
| finerd | 3 | 3 | 3 | ? | 2 | 3? | 4 | 2 | 4 capturas de la App Store (Wilmer, 5 oct) y 2 de finerd.ai: 10–14 palabras y 5–15 cifras por pantalla; rótulo y cifra del mismo tamaño, lado a lado, sin cifra grande; gris ≈5,3:1 en la tienda pero ~2,4–3,3:1 en finerd.ai; «se pasó» solo en rojo, sin palabra; solo se ve oscuro; el movimiento no se ve en imágenes fijas |
```

Qué cambia y por qué:
- **Texto 2 → 3**: los teléfonos de la tienda tienen pocas palabras, pero muchas cifras; la imagen de la web sí es densa.
- **Jerarquía 4 → 3**: en la tienda el rótulo va al lado y del mismo tamaño; el «rótulo chico arriba, cifra grande abajo» solo sale en la web.
- **Movimiento ?**: sigue sin verse.
- **Accesibilidad 2 → 3?**: el gris de la tienda pasa; pero la etiqueta sigue vacía, el rojo va sin palabra y el gris de la web falla.
- **Oscuro 3? → 4**: cuatro imágenes más, oscuro coherente; el claro sigue [NV].
- Claridad, Tono y Primer uso: igual.

Filas de la sección «finerd» de D3 que convendría corregir (texto sugerido):
- Cantidad de texto: «En la tienda, poco: 10–14 palabras y 5–15 cifras por pantalla. En la imagen de la web, mucho.»
- Jerarquía: «Web: etiqueta chica arriba y número grande. Tienda: rótulo gris y cifra blanca del mismo tamaño, lado a lado; manda el color.»
- Movimiento: «No se ve en imágenes fijas. La tienda sugiere tarjetas que saltan, flujo y una flecha de aviso a fila.»
- Accesibilidad: «Sin etiqueta. Gris ≈5,3:1 en la tienda, ~2,4:1 en la web. "Se pasó" solo en rojo.»
- Modo oscuro: «Las seis imágenes son oscuras; no vi claro ni lo encontré en las notas.»
- Ilustración: «El ícono es un dibujo (un nerd con lentes y una tarjeta); adentro, logos, íconos de categoría y gráficos.»

---

## 8. Ideas para el spec (no son cambios; regla 1: spec primero y vos decidís)

1. Una barra por deuda: cuánto llevás pagado. B propone empezar en la hoja de cada deuda y en «Lo que debés, deuda por deuda», no en la pestaña. Hay que elegir. Idea del patrón, sin copiar nada de finerd. [I]
2. Las horas más grandes en Hoy: el spec 6l D2-A ya dice que son «el número grande de Hoy», y la copia v7.55 las muestra a 17 px. Revisar si 6l está construido. [V spec y captura]
3. Probar con 5 personas sin el subtítulo de pestaña, o con «¿Cómo funciona esta pantalla?» más corto: 13 y 18 palabras en Deudas y Tu plata. [I]
4. Un solo estilo de encabezado de tarjeta; sacar la repetición «TU AGUINALDO / Tu aguinaldo». [I]
5. Que «Más abajo» no tape texto al entrar. [I]

---

## Fuentes evaluadas

| Fuente | Qué es · quién | Sesgo | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|
| Tus 4 capturas (`scratchpad/wilmer/tienda-*.png`, 1320×2868) | Imágenes de la ficha de finerd en la App Store, desde tu iPhone | Marketing con datos inventados; pasan por el visor y la captura (escala, compresión) | Sí, de lo que muestra la tienda | Sí, cada una varias veces y con recortes |
| Imágenes de finerd.ai (`eu-finerd-1.jpg`, `eu-finerd-2.jpg`) | Marketing de la web de finerd, recortes de 300 px | Marketing; recorte chico | Sí, de la empresa | Sí |
| Ficha de finerd en la App Store (`scratchpad/finerd-src/appstore.html`) | Texto y notas de versión que escribe finerd | Vende | Sí | Sí, búsqueda de «Appearance», «light mode», «Accessibility» |
| Capturas de Homecoming a 390 (`scratchpad/base/*-390-*.png`; `../imagenes/homecoming-*`) | La copia v7.55 en Chromium, día y noche | Chromium, no Safari; animaciones apagadas | Sí | Sí: Hoy, Deudas y Tu plata, día y noche |
| Mi propia carga de la copia v7.55 (`scratchpad/lenteD/cap.py`, `cuenta.py`) | Estilos computados y conteo de palabras | Mismo motor; letra del contenedor, no la del iPhone | Sí | Sí; sin errores de consola |
| D3, D1, A-mecanismo, A1, C1 (informes de hoy) | Trabajo de los otros agentes | Internos; pueden arrastrar errores | No | Sí (D3 completo; los demás, las partes que cito) |
| Mis mediciones (`scratchpad/lenteD/medir.py`) | Contraste, alto de letra, colores, simulación de daltonismo (matriz de Machado 2009) | Píxeles de imágenes de venta, no de la app | No | Sí. Probé el medidor con pares conocidos: da 4,48:1 y 2,16:1 donde tiene que fallar |
| `CLAUDE.md` del proyecto | Movimiento de Homecoming, botón rojo de 2,4:1 | Interno | Sí, para el proyecto | Sí |

No usé internet: mzstatic.com sigue bloqueado, por eso me sirvieron tus capturas.

## Lo que no sé

- Cómo se mueve finerd y si las pantallas reales se parecen a las de venta.
- Qué letra usa finerd adentro (parece la del sistema [I]) y si respeta el texto grande del iPhone.
- Si finerd tiene modo claro.
- Si el rojo y el anaranjado del presupuesto son «estado» o color de categoría.
- Qué significa la insignia celeste con una casita sobre el logo de Coles (¿gasto compartido?). [NV]
- El orden real del carrusel y cuántas imágenes tiene (la ficha nombra 8 en EE. UU. y 10 en Costa Rica; vimos 4).
- De Homecoming: cómo se ven estas tres pantallas en Safari del iPhone (letra, tamaños). **No comprobado en iPhone.** Ojo: el `app/` de esta rama dice v7.51; las capturas son de la copia v7.55.
- Si a tu público le pesan más 50 palabras claras o 15 cifras sin explicar. Eso solo lo dicen las pruebas con personas.

## Cómo llegué aquí

- **Supuestos:** el teléfono dibujado es un iPhone de 393 pt y su «9:41» mide 17 pt (con eso estimé los tamaños de finerd; si la maqueta está escalada, cambian). Conté como palabra todo lo que tiene letras, incluida la «h» de «1,935 h». En Homecoming conté solo lo que se ve entre el encabezado y las pestañas.
- **Lo que pesé más:** lo medido sobre la impresión. Por eso el conteo me hizo corregir la idea del encargo («menos texto») y el contraste me hizo matizar la nota de accesibilidad de D3.
- **Dudas:** las notas de 1 a 5 son juicio mío. La regla de «Texto» es arbitraria (la escribí antes de puntuar). Las medidas de finerd salen de una captura de una imagen reducida: el antialias y la compresión mueven los decimales.
- **Sesgos:** trabajo para Homecoming y el encargo ya sugería dónde estaba por encima. Para contrarrestarlo, conté antes de opinar y busqué sus flojeras con la misma regla. Puede que igual le haya dado de más en Tono y Modo oscuro.
- **Skills:** revisé la lista. Ninguno calza: no es un artefacto ni un documento del conector (la tarea pide este .md en esta ruta) y no hay gráfico (dataviz no aplica).
- **Revisión independiente:** este informe no pasó por `revisor-entrega` (no tengo ese agente acá). Tiene que pasar en el cierre, antes de llegar a vos (regla 12).
- No copié textos ni imágenes de finerd a la app. Las citas en inglés son textuales y cortas.
