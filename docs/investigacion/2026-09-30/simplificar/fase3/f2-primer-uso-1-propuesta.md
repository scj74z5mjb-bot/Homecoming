# Primer uso · tres variantes (bienvenida → preguntas → Hoy)

Frente «Primer uso» de simplificar3. 2026-09-30. Propuestas, no código: nada del repo se tocó. Maquetas con el CSS real de la app (`_comun/base.css` es `app/index.html` líneas 16–373 sin cambios; lo nuevo está aparte en `_comun/mock.css`, cada clase `mk-*` marcada). Capturas a 430×932 y 320×568, día y noche, en `A/capturas`, `B/capturas`, `C/capturas`. Números de palabras y de botón visible en `medidas.json` (los generan `armar.py` y `capturar.py`).

La palabra que manda es **intuitivo**: que la persona sepa qué hacer sin leer. Cada variante se juzga por eso primero, y después por palabras, decisiones y qué tanto mueve el diseño.

## 1. De dónde partimos (lo medido, verificado)

- Con el teléfono en inglés la app sale en inglés. «Español» está al final de la bienvenida, en gris de 15 px: no se ve en la app instalada (a 797 px de alto se ven 16 de sus 43 px) ni en Safari. Después de «Begin» no hay ningún control de idioma: hay que volver con «‹ Back» hasta el inicio.
- La pregunta 3 dice «salario neto» y «cargas sociales». No nombra renta ni pensión y no acepta «no sé». La ayuda de 30 palabras va en 13 px.
- El recorrido: tocar cualquier pestaña lo cierra sin aviso, lo marca como visto y no vuelve. La capa oscura no bloquea (5–9 botones activos debajo). «Saltar» queda 97–550 px lejos de lo iluminado. Si se cierra la app a medias, no vuelve. Al tocar «Listo» la página queda 792–830 px abajo.
- Nada avisa que Hoy sigue hacia abajo (2,4–4,3 pantallas). El corte del borde es la única pista.
- Antes de hacer nada se leen 553 palabras: bienvenida 276 (6 pantallas), Hoy 177, recorrido 100. Cinco decisiones.

## 2. Las tres, lado a lado

| | Hoy (v7.50) | **A · Mínima** | **B · Primero las horas** | **C · Guiada** |
|---|---|---|---|---|
| Una línea | — | Lo mismo, pero no se rompe | Dos números y ves tus horas; lo demás después | La app dice qué hacer hoy, una cosa a la vez |
| Pantallas hasta poder usar Hoy | 10 (6 + 4 del recorrido) | 10 | 7 (8 con rangos) | 5 |
| Decisiones antes de Hoy | 5 | 5 | 5 | 4 (+1 en Hoy: hacerlo o «Hoy no») |
| Palabras antes de hacer nada | **553** | **528** (249 + 179 + 100) | **370** (196 + 174 de Hoy) | **203** (149 + 54) |
| Palabras de la bienvenida completa | 276 | 249 | 196 | 149 |
| Recorrido | 4 tarjetas, se rompe | 4 tarjetas, no se rompe | Ninguno | Ninguno; una tarjeta «Hoy hacé esto» y un aviso en la página la primera vez por pestaña |
| Idioma | Al final, no se ve | Píldora arriba, siempre | Igual que A | Igual que A |
| Renta, pensión, ingreso variable | No | Solo el texto de la pregunta | Pantalla «¿De dónde te entra la plata?» + «No lo sé bien» con rangos | Igual que B |
| Señal de que la pantalla sigue | No | «Más abajo» | «Más abajo» | «Más abajo» (a 430 Hoy cabe entero) |
| Cambia el flujo | — | No | Sí (orden, sin nombre, «cuánto pagás» después de las horas) | Sí (sin nombre, sin «cuánto pagás» en la bienvenida, Hoy arranca con un solo paso) |
| Mueve el diseño | — | Poco: píldora, señal, botones del recorrido lado a lado a 320, casa más chica a 320 | Lo de A + botones de opción grandes | Lo de B + Hoy con una sola tarjeta al inicio |
| Toca el spec | 6e (idioma), 6e8 C (recorrido), texto de la pregunta 3 | 6e (textos y orden), 6e2 (nombre), 6e8 C se elimina | 6e, 6e2, 6e3 (orden de Hoy), 6e4 («Tus próximos pasos»), 6e8 C se elimina |
| Riesgo | Bajo | Medio: nuevos textos, la deuda «Todas mis deudas» sigue igual | Alto: Hoy cambia de forma y depende del frente de Armá tu plan |

Palabras contadas con `innerText` de cada maqueta (símbolos sueltos como «›» no cuentan). Las de Hoy en A y B son las de Hoy de hoy: **Hoy es otro frente**; aquí solo cambia lo que el primer uso le pone encima.

## 3. Lo que las tres comparten

1. **Idioma a la vista.** Una píldora arriba a la derecha, donde hoy está el engranaje escondido, con el nombre del *otro* idioma: en español dice «English»; con el teléfono en inglés dice «Español». Está en la bienvenida y en todas las pantallas de las preguntas. Un toque, sin buscar. Se va el par «Español | English» del final. Mismo estilo que el botón de tema (44 px, borde `--line`, texto `--cta`).
2. **«Más abajo».** En Hoy (y en cualquier pantalla del primer uso que no quepa), un degradado al fondo y una píldora con flecha y dos palabras. Se esconde al primer desplazamiento y no vuelve a salir en esa pantalla. Solo aparece si de verdad falta más de 120 px por ver; en la bienvenida, solo si el botón principal no se ve.
3. **La casa más chica en pantallas bajas** (`max-height: 640px`): así «Empezar» se ve entero a 320×568 (hoy le faltan 7 px).
4. **El favicon 404** que se ve en `medidas.json` en la primera captura es del servidor de las maquetas, no de la app.

## 4. Variante A · «Mínima: lo mismo, pero no se rompe»

**Qué cambia:** idioma visible, recorrido que no se cierra por accidente y vuelve, señal de desplazamiento, y el texto de la pregunta 3 sin «salario neto». Todo lo demás queda como está: mismas 6 pantallas, mismos textos aprobados de 6e, mismo recorrido de 4 tarjetas.

**Cuándo elegirla:** si querés arreglar lo que le pasó a la tester esta semana sin abrir la discusión de textos, o como primer paso antes de B o C.

### Guion

| # | Pantalla | Texto exacto | Palabras | Decisión |
|---|---|---|---|---|
| 1 | Bienvenida | Píldora **English** arriba. Casa. «TU COMPAÑERO FINANCIERO» · «Tu ritmo. Tu plan.» · «Entendé tu deuda, planeá según tu vida y mirá tu progreso. Sin juicios, sean como sean tus números.» · «Un plan puede cambiar. Tu valor no.» · [Empezar] · [Ver con datos de ejemplo] · Ya uso Homecoming en otro teléfono · «No necesitás cuenta. Tus datos financieros se quedan con vos.» | 55 | 1 |
| 1b | Con el teléfono en inglés | Igual, en inglés, y la píldora dice **Español**. Un toque y todo pasa a español. | 56 | — |
| 2 | Tu nombre | «¿Cómo te gustaría que te llame?» · «Tu nombre o un apodo, para saludarte. Es opcional.» · Nombre o apodo · [Siguiente] · [Saltar] | 22 | 1 |
| 3 | Paso 1 de 3 | «¿Cuánto debés en total?» · «Sumá tarjetas, préstamos, todo. Un número aproximado sirve; después lo podés separar por deuda.» · Monto (₡) · [Siguiente] | 27 | 1 |
| 4 | Paso 2 de 3 | «¿Cuánto pagás al mes, en total, a tus deudas?» · «Sumá lo que pagás de tarjetas y préstamos en un mes normal. Tu plan empieza con este número.» · [Siguiente] | 36 | 1 |
| 5 | Paso 3 de 3 | «¿Cuánto te llega al mes?» · **«Lo que te entra en un mes normal: salario, pensión, alquileres o lo que sacás de tu negocio. Si cambia, poné el de un mes flojo.»** · Monto (₡) · [Ver mis horas] | 42 (hoy 66) | 1 |
| 6 | Tus horas | Igual que hoy: puerta, «TU DEUDA EN HORAS DE TU VIDA», «55 h», «₡80,000 · a ₡1,445 la hora», «Rosa, tu saldo es información…», nota de la tasa de 20 %, [Entrar] | 67 | 0 |
| 7–10 | Recorrido 1–4 de 4 | Mismos textos de 6e8 C. Cambia dónde está la tarjeta y qué pasa al tocar (abajo). | 100 | 0 |
| 11 | Hoy | Igual que hoy + «Más abajo». | 179 | — |

### El recorrido, arreglado (5 cambios de comportamiento, 0 de texto)

1. **La tarjeta se pega a lo iluminado.** Debajo si cabe; si no, encima; si no cabe de ninguna forma, la app sube lo iluminado al tope y pone la tarjeta debajo. En las maquetas: 31 px entre lo iluminado y «Saltar» a 430 (pasos 1 y 4) y a 320 (paso 4); 190 px en el paso 1 a 320 (la tarjeta de horas mide 193 px). Hoy son 97–550 px.
2. **Lo que parece bloqueado, está bloqueado.** Una capa completa con recorte (no la sombra de hoy, que deja pasar los toques). Tocar afuera no hace nada. Solo se puede tocar lo iluminado, «Saltar» y «Siguiente». En el paso 4 lo iluminado es la pestaña Deudas: tocarla termina el recorrido y abre Deudas, que es lo que la tarjeta dice.
3. **Las pestañas no cierran el recorrido.** Se quita `case 'tab': if(tourI>=0) endTour()` para las pestañas no iluminadas (quedan bajo la capa). El logo y el engranaje también quedan bajo la capa.
4. **Si se interrumpe, vuelve.** Se guarda el paso (`S.tourStep`); al abrir la app otra vez sigue donde estaba. Solo «Saltar» o «Listo» lo marcan como visto.
5. **«Listo» sube la página al inicio** y «Saltar» y «Siguiente» van lado a lado también a 320 px (`min-width: 0` en la tarjeta del recorrido; son dos palabras). Hoy a 320 van apilados y la tarjeta mide 330 px.

### Lo que A no arregla
- La pregunta 3 sigue sin «no sé» y sin rangos (regla 7 de R3).
- «Tus horas» sigue con 67 palabras y «Entrar» fuera de la vista a 320 (por eso ahí sale «Más abajo»).
- Hoy sigue con 179 palabras y la tarjeta 1 del recorrido sigue diciendo «horas de tu trabajo» a quien no trabaja.
- La deuda se sigue anotando dos veces (bienvenida y Armá tu plan).

### Diseño y spec
- Mueve el diseño (aprueba Wilmer): píldora de idioma; «Más abajo»; botones del recorrido lado a lado a 320; casa a 230 px de ancho en pantallas de menos de 640 px de alto.
- Spec: 6e (dónde está el idioma; el texto nuevo de la pregunta 3), 6e8 C (comportamiento del recorrido: capa, pestañas, volver, «Listo»). Decisión D1 (idioma por defecto, abajo).

Maquetas: `A/01-bienvenida.html` … `A/09-hoy.html`; capturas en `A/capturas/`.

## 5. Variante B · «Primero las horas»

**Qué cambia:** la bienvenida dice una sola cosa; dos números (cuánto debés, cuánto te entra) y ya ves tus horas; «cuánto pagás» se pregunta después, y responde con algo propio («terminás en 5 meses»); la pregunta del ingreso empieza por *de dónde* te entra la plata y acepta «No lo sé bien»; no hay recorrido ni nombre. Hoy queda como está (otro frente) menos el enlace «¿Cómo funciona esta pantalla?».

**Cuándo elegirla:** si querés que la primera pantalla ya prometa lo único que Homecoming hace distinto (deuda en horas) y que nadie tenga que leer para llegar ahí.

### Guion

| # | Pantalla | Texto exacto | Palabras | Decisión |
|---|---|---|---|---|
| 1 | Bienvenida | Píldora **English**. Casa. «¿Cuántas horas de tu vida debés?» · «Con dos números te lo decimos. No hace falta cuenta: todo se queda en tu teléfono.» · [Empezar] · [Ver un ejemplo] · Ya uso Homecoming en otro teléfono | 33 | 1 |
| 2 | 1 de 3 | «¿Cuánto debés en total?» · «Más o menos está bien. Tarjetas, préstamos, cuotas, lo que le debés a alguien: todo junto.» · Monto (₡) · [Siguiente] | 28 | 1 |
| 3 | 2 de 3 | «¿De dónde te entra la plata?» · «Tocá una.» · [Salario] [Pensión] [Alquileres] [Negocio o trabajo por día] [De varias cosas] — tocar una avanza | 25 | 1 |
| 4 | 3 de 3 | «¿Cuánto te entra al mes?» · ayuda según lo que tocó (tabla de la sección 7; para alquileres: «Lo que te pagan de alquiler en un mes, todo junto.») · Monto (₡) · [Ver mis horas] · No lo sé bien | 30 | 1 |
| 4b | No lo sé bien | «¿Cuánto te entra al mes?» · «Elegí lo que más se parezca. Después lo afinás.» · [Menos de ₡300 mil] [Entre ₡300 mil y ₡600 mil] [Entre ₡600 mil y ₡1 millón] [Más de ₡1 millón] · Mejor pongo el número | 44 | 1 |
| 5 | Tus horas | Puerta. «TU DEUDA EN HORAS DE TU VIDA» · «55 h» · «₡80,000 · a ₡1,445 la hora» · «Tu saldo es información. No dice nada de tu valor.» · [Seguir] | 28 (hoy 67) | 0 |
| 6 | Cuánto pagás | «¿Cuánto pagás al mes a tus deudas?» · «Todo junto, en un mes normal.» · Monto (₡) · [Siguiente] | 18 | 1 |
| 7 | Así terminás | «SI SEGUÍS PAGANDO ₡20,000 AL MES» · «5 meses» · «Terminás en febrero de 2027.» · «Cada pago trae 14 horas de vuelta a casa.» · «Es un cálculo aproximado. Lo afinás en Deudas.» · [Entrar] | 34 | 0 |
| 8 | Hoy | Como hoy, sin «¿Cómo funciona esta pantalla?» y sin recorrido; con «Más abajo». | 174 | — |

Con «No lo sé bien» la app toma el punto medio del rango (₡150 mil, ₡450 mil, ₡800 mil, ₡1,2 millones), marca el ingreso como aproximado, y en Hoy la línea «a ₡1,445 la hora» dice «a unos ₡1,445 la hora»; en Deudas aparece el paso «Afiná cuánto te entra». El número exacto del rango de arriba (₡1,2 millones) es una propuesta: lo decide Wilmer.

### Por qué así
- Las horas salen después de 3 toques y 2 números. Hoy: 5 pantallas y 3 números (más el nombre).
- Ninguna pregunta pide cuentas de cabeza salvo la primera, que ya dice «más o menos está bien» (Peytchev, R3 regla 6).
- El recorrido se va: lo único que no se descubre usando (las horas) ya se explicó en la pantalla 5 con el número de la persona (R3 regla 1). «Ya pagué» está a la vista en Hoy y no necesita tarjeta.
- El nombre se va de la bienvenida y queda en Ajustes («Cómo te llamo»). Hoy saluda «Hola». Es opcional hoy; solo cambia dónde se pide.
- «¿Cuánto pagás?» después de las horas: la persona ya vio algo suyo antes de que le pidan el tercer número, y el tercer número le devuelve otra cosa suya (cuándo termina). Si prefiere no ponerlo, «Atrás» y «Entrar» funcionan igual; sin ese número Hoy no tiene «Lo que sigue» y el paso 01 pasa a ser «¿Cuánto pagás al mes?».

### Lo que B no arregla
- Hoy sigue con 174 palabras y 3,6 pantallas a 320. Solo cambia lo que el primer uso le pone encima.
- La deuda sigue siendo «Todas mis deudas» a 20 %, y en Armá tu plan se vuelve a anotar (frente de Armá tu plan).
- «Hasta que te paguen» sigue diciendo «paguen» aunque la persona tenga pensión o alquileres (sección 7 propone qué decir; es de otros frentes).

### Diseño y spec
- Mueve el diseño: lo de A más los botones de opción grandes (`mk-opt`: 56 px de alto, una por fila, mismo borde y radio que los campos). No cambia ningún token.
- Cambia textos aprobados en 6e: el título, la línea de la bienvenida, «Ver con datos de ejemplo» → «Ver un ejemplo», la frase de privacidad se funde en la línea, la pregunta 3 se vuelve dos pantallas, «Tus horas» pierde la nota de la tasa, y se agrega «Así terminás». 6e2 (el nombre) sale del primer uso. 6e8 C (recorrido de Hoy) se elimina; «Ver el recorrido otra vez» en Ajustes desaparece o abre lo de C.
- Decisiones: D1–D5.

Maquetas: `B/01-bienvenida.html` … `B/08-hoy.html`; capturas en `B/capturas/`.

## 6. Variante C · «Guiada: hoy hacé esto»

**Qué cambia:** las mismas 4 pantallas cortas de B hasta las horas, pero el botón dice «¿Qué hago primero?» y Hoy arranca con **una sola tarjeta**: «Hoy hacé esto», con una acción y «Hoy no». Nada de recorrido en capa, nada de «Tus próximos pasos 0 de 4», nada de «cuánto pagás» en la bienvenida: cada dato se pide el día que sirve, dentro de esa tarjeta. La primera vez que se abre otra pestaña hay un aviso *en la página* (no encima), con «Entendido».

**Cuándo elegirla:** para quien confía en el teléfono para que le diga qué hacer (la hija de la tester, según Wilmer) y para quien no va a explorar. Es la que más se parece a lo que funcionó en la sesión: alguien que muestra una cosa a la vez.

### Guion

| # | Pantalla | Texto exacto | Palabras | Decisión |
|---|---|---|---|---|
| 1 | Bienvenida | Píldora **English**. Casa. «Salí de tus deudas, un paso a la vez.» · «Te preguntamos dos cosas y te decimos qué hacer hoy. Todo se queda en tu teléfono.» · [Empezar] · [Ver un ejemplo] · Ya uso Homecoming en otro teléfono | 36 | 1 |
| 2 | 1 de 3 | Igual que B-2 | 28 | 1 |
| 3 | 2 de 3 | Igual que B-3 | 25 | 1 |
| 4 | 3 de 3 | Igual que B-4 (y B-4b si toca «No lo sé bien») | 30 (44) | 1 |
| 5 | Tus horas | Igual que B-5, con el botón **[¿Qué hago primero?]** | 30 | 0 |
| 6 | Hoy · paso 1 | «Hola» · «Hoy es martes 30 de setiembre.» · Tarjeta «HOY HACÉ ESTO» · «Anotá una deuda» · «Con una basta para empezar. Después seguimos con las otras.» · [Anotar una deuda] [Hoy no] · Tarjeta de horas «55 h · ₡80,000 · a ₡1,445 la hora · Ya de vuelta en casa 0 h». Nada más. | 54 | 1 |
| 7 | Hoy · paso 2 (después de anotar) | «HOY HACÉ ESTO» · «¿Cuánto podés pagar al mes?» · «A todas tus deudas juntas, en un mes normal. Con eso armamos tu plan.» · Monto (₡) · [Guardar] [Hoy no] · La tarjeta de horas ahora lista «Préstamo de doña Marta · anotada hoy · ₡80,000» | 59 | 1 |
| 8 | Deudas, primera vez | Arriba de la página, tarjeta punteada «PRIMERA VEZ AQUÍ» · «Aquí ves a cuál pagar primero y cuándo terminás. Tocá una deuda para ver sus datos.» · [Entendido]. Debajo, Deudas normal. | 63 (el aviso: 17) | 0 |

### La secuencia de «Hoy hacé esto»

Una tarjeta, un paso. El siguiente aparece cuando el anterior está hecho (o al día siguiente si tocó «Hoy no»). Reemplaza a «Tus próximos pasos» durante el primer uso; cuando la lista se acaba, Hoy queda como está hoy sin esa tarjeta.

| Orden | Título | Qué pasa al tocar | Sale cuando |
|---|---|---|---|
| 1 | Anotá una deuda | Abre el paso 1 de Armá tu plan con el total de la bienvenida ya puesto («Debés ₡80,000 en total. Si es una sola deuda, ponele nombre y listo.»). Al guardar, «Todas mis deudas» se reemplaza por la deuda anotada. | Siempre primero |
| 2 | ¿Cuánto podés pagar al mes? | Campo dentro de la tarjeta. Guarda el pago del mes y aparece «Lo que sigue». | Hay una deuda anotada |
| 3 | Cuando pagués, tocá «Ya pagué» | No pide nada: la tarjeta señala el botón de «Lo que sigue» y se va al primer pago o al tocar «Entendido». | Hay pago del mes |
| 4 | ¿Tenés otra deuda? | Abre Armá tu plan paso 1 para la siguiente. «No, esa es la única» la cierra. Con 2 o más deudas sigue el paso de elegir camino (otro frente). | Día 2 o después del primer pago |
| 5 | Anotá lo básico | La hoja corta de gastos básicos. Aparece «Hasta que te paguen». | Día 3 |
| 6 | ¿Cómo te llamo? | Campo dentro de la tarjeta. Opcional. | Día 4 |
| 7 | Apartá algo para imprevistos | El paso 3 de Armá tu plan (ahorro). | Día 7 |
| 8 | Gastos que vienen una vez al año | Como hoy en «Tus próximos pasos». | Día 14 |

«Hoy no» posterga hasta mañana. Tres «Hoy no» seguidos al mismo paso lo mandan al final de la lista. Todo esto es propuesta para el spec; los días son un punto de partida para probar con personas.

### Por qué así
- Una decisión por pantalla, siempre la misma tarjeta, en el mismo lugar, con el mismo botón azul. No hay que descubrir nada.
- El aviso por pestaña está en la página: no se puede cerrar tocando una pestaña, no tapa nada, no hay «Saltar» lejos. Se queda hasta «Entendido».
- A 430×932, Hoy del paso 1 cabe entero sin desplazar (50 de 54 palabras a la vista). A 320 sale «Más abajo».
- Los datos se piden cuando la app puede devolver algo por ellos: «cuánto pagás» → «Lo que sigue»; «lo básico» → «Hasta que te paguen».

### Lo que C no arregla
- Depende del frente de Armá tu plan: el paso 1 tiene que poder abrirse con el total ya puesto y reemplazar «Todas mis deudas». Sin eso, C se queda a medias.
- Quien quiere ver todo de una vez tiene que esperar días o ir a las pestañas. «Tus próximos pasos» completo podría quedar en Progreso o en Ajustes; no está resuelto.
- Hoy después del primer uso (día 15 en adelante) es el Hoy de siempre: otro frente.

### Diseño y spec
- Mueve el diseño: lo de B más Hoy con una sola tarjeta al inicio (usa `.focus-card` tal cual) y el aviso `.tip-card` (ya existe) al tope de cada pestaña la primera vez. Sin tokens nuevos.
- Spec: 6e y 6e2 como B; 6e3 (orden de Hoy: la tarjeta «Hoy hacé esto» va primero y «Lo que sigue» aparece con el paso 2); 6e4 («Tus próximos pasos» se reemplaza durante el primer uso); 6e8 C se elimina; una sección nueva con la secuencia de arriba.
- Decisiones: D1–D7.

Maquetas: `C/01-bienvenida.html` … `C/08-deudas-primera-vez.html`; capturas en `C/capturas/`.

## 7. El ingreso cuando no es salario (B y C; en A solo el texto)

Costa Rica: 36,8 % de quienes trabajan son informales; de los mayores de 65, ~39 % no tiene pensión y 17 % tiene la no contributiva (INEC 2026 y UCR 2024, leídos vía buscador en R3). La tester (renta) no es rara: es uno de los cuatro casos grandes.

| Tocó | Ayuda en «¿Cuánto te entra al mes?» | Qué dice después la app (propuesta para otros frentes) |
|---|---|---|
| Salario | «Lo que te depositan, ya con los rebajos. Si es por quincena, sumá las dos.» | «Hasta que te paguen» · día de pago 30 (como hoy) |
| Pensión | «Lo que te deposita la pensión cada mes.» | «Hasta que te depositen» · día de pago: se pregunta en lo básico («¿Qué día te depositan?») |
| Alquileres | «Lo que te pagan de alquiler en un mes, todo junto.» | «Hasta que te paguen el alquiler» · día: el que ponga |
| Negocio o trabajo por día | «Lo que sacás para la casa en un mes flojo.» | «Hasta fin de mes» · sin día de pago; Hoy marca el ingreso como «aprox.» |
| De varias cosas | «Sumá todo lo que te entra en un mes normal. Si cambia, poné el de un mes flojo.» | «Hasta fin de mes» |

- **Ingreso variable:** siempre «un mes flojo». Con eso las horas salen altas (una hora vale menos) y el plan no promete de más. Más adelante, el check-in mensual de los pendientes puede preguntar «¿Este mes te entró más o menos que ₡250,000?».
- **«No lo sé bien»:** rangos, no obligación. Juster y Smith (personas mayores) midieron que los rangos bajan a la mitad los datos en blanco; Décieux, que obligar sube el abandono. La app toma el punto medio y lo marca como aproximado.
- **Las horas se llaman siempre «de tu vida»**, nunca «de tu trabajo». La tarjeta 1 del recorrido de hoy dice «de tu trabajo»; en A queda igual (no toca textos) y hay que decidir si se cambia esa sola palabra (D6).
- Lo que sí cambia la fuente del ingreso en el motor: nada. Horas = deuda ÷ (ingreso ÷ 173) en todos los casos. Solo cambia cómo se pregunta y cómo se nombra.

## 8. Decisiones de Wilmer

| # | Decisión | Opciones | Qué pesa |
|---|---|---|---|
| D1 | Idioma por defecto | (a) seguir con el del teléfono, ahora con la píldora visible; (b) siempre español, «English» a un toque | Muchos iPhones en Costa Rica están en inglés y la app es para aquí; (b) es lo intuitivo para la tester, (a) para quien de verdad quiere inglés. La píldora hace que las dos funcionen. |
| D2 | El nombre | (a) sigue en la bienvenida (A); (b) sale, queda en Ajustes (B); (c) sale y se pide como paso 6 de «Hoy hacé esto» (C) | 6e2 lo aprobaste hace 3 días. Es opcional, así que quitarlo del inicio no quita nada. |
| D3 | «Ver con datos de ejemplo» | mantener, o «Ver un ejemplo» (B y C) | Menos palabras; «datos» asusta menos que «ejemplo»? No lo sé. |
| D4 | Bienvenida de B: título | «¿Cuántas horas de tu vida debés?» o «Tu deuda, en horas de tu vida» | La pregunta engancha más; la afirmación es más suave. Probar con 5 personas. |
| D5 | ¿Dónde va «cuánto pagás»? | (a) antes de las horas (hoy y A); (b) después de las horas, en la bienvenida (B); (c) en Hoy, como paso 2 (C) | (b) y (c) ponen algo propio antes del tercer número. (c) depende de Armá tu plan. |
| D6 | «horas de tu trabajo» en la tarjeta 1 del recorrido (A) | dejar o cambiar a «de tu vida» | Una palabra. Choca con quien no trabaja. |
| D7 | Rangos de «No lo sé bien» | los 4 propuestos, u otros cortes | Los corté en 300 mil, 600 mil y 1 millón por redondez, no por datos. El salario mínimo y la mediana del INEC darían cortes mejores; no los tengo verificados. |
| D8 | Recorrido en A: ¿bloquear del todo? | bloquear (propuesto) o dejar tocar pero sin cerrar | La evidencia se contradice (Kelleher contra Andersen). Lo medido es que hoy hace las dos cosas a medias. Bloquear es lo predecible. |

## 9. Cómo probar cuál (antes de codificar)

Cinco personas por variante, con las maquetas en el teléfono (son HTML; se abren en Safari). Tres tareas sin ayuda: (1) ponelo en español; (2) llegá a ver tus horas; (3) decime qué harías primero. Se anota: toques, si pidió ayuda, si dijo «no entiendo», tiempo. Lo que le pasó a la tester tiene marca propia: ¿encontró el idioma?, ¿supo que la pantalla seguía?, ¿tocó una pestaña en medio de algo? `PLAN-PRUEBAS-BETA.md` no mide nada de eso todavía (R6).

## 10. Límites de esto

- Todo en Chromium, no en iPhone. 430×932 es la pantalla completa; instalada, la app tiene unos 873 px de alto y en Safari menos. Las maquetas se adaptan, pero no lo medí ahí.
- Las maquetas son estáticas: no se puede tocar «No lo sé bien» y ver los rangos; están como pantallas aparte (04b).
- Las palabras las cuenta el navegador (`innerText`); «a la vista» es aproximado (±2) porque se mide por nodo de texto.
- Los números de la persona son los de la tester según M3 (₡80,000 · ₡250,000 · ₡20,000): 55 h, ₡1,445 la hora, 5 meses al 20 %. No pasé el caso por `mathcheck.py`; la fecha «febrero de 2027» sale de la cuenta a mano (mes 5 desde octubre).
- No probé nada con personas. Lo intuitivo se afirma por diseño y por la evidencia de R3; se confirma solo con gente.

## 11. Archivos

- `1-propuesta.md` (esto)
- `armar.py` → genera `A/`, `B/`, `C/` · `capturar.py` → `capturas/` y `medidas.json`
- `_comun/base.css` (CSS real de la app) · `_comun/mock.css` (solo lo nuevo, comentado) · `_comun/mock.js` · `_comun/arte/` (casa, puerta, billetera, amanecer y calendario aprobados, día y noche; copiados, no dibujados)
- `A/` 10 pantallas, `B/` 9, `C/` 9; cada una en `capturas/` a 430 y 320, día y noche (112 PNG)

## Cómo llegué aquí

- **Qué supuse.** Que la tester es la persona de referencia (renta, una deuda informal, más de 60) pero que la hija (muchas cuotas, quiere que le digan qué hacer) es a quien más le sirve la app; C está pensada para ella. Que «intuitivo» quiere decir «sabe qué tocar sin leer», y por eso conté decisiones y botones visibles, no solo palabras. Que Hoy, Armá tu plan y Ajustes son otros frentes: no los rediseñé, solo dije qué les pide cada variante.
- **Qué pesé más.** Lo medido y verificado (M3, V3, R6) sobre la literatura. De la literatura, lo que calza con la sesión: ayuda en el momento, ninguna pregunta con cuentas, rangos para quien no sabe, y que a las personas mayores les sirvió que alguien les mostrara una cosa a la vez (por eso C existe aunque NN/g diga «sin recorrido»).
- **Dónde tengo dudas.** Si «¿De dónde te entra la plata?» como pantalla aparte vale el toque extra, o si va mejor como cinco botones dentro de la pantalla del monto. Si «Hoy hacé esto» aburre al día 5 a quien quiere ver todo. Los días de la secuencia de C son inventados. Los rangos de D7 también. Y el mayor riesgo de B y C: dependen de que Armá tu plan deje de pedir la deuda dos veces.
- **Sesgos posibles.** Yo escribí parte de los textos de hoy, y eso me empuja a defender A («solo hay que arreglarla»). Lo compensé haciendo B y C completas y con las mismas tablas. También tiendo a quitar texto porque es lo que pediste; puse en cada variante qué no arregla para que se vea el costo.
