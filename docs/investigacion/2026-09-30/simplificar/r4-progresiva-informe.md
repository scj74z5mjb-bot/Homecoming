# R4 · Revelación progresiva y «un número por pantalla»

Homecoming v7.50 (`app/index.html`), solo español, reloj fijo 2026-09-30. Medido con Playwright a 390×844 y 320×568, tema claro, cero errores de consola. No toqué el repo. `app/presupuesto.html` queda fuera.

«Revelación progresiva» quiere decir: mostrar primero lo que casi todos necesitan y dejar el resto detrás de un toque («¿Qué es?», «Ver de dónde sale ›»). «Un número por pantalla» quiere decir: un dato grande, una línea que lo explique y una acción.

Esta ronda mide e investiga. No propone cómo reescribir la app.

---

## 0. En corto

1. **Mostrar menos sí ayuda a entender, sobre todo a quien maneja poco los números.** La prueba más cercana a Costa Rica: en México y Perú (unas 1.700 personas), con una hoja corta de datos clave la gente eligió el préstamo más barato 65 % de las veces; con los folletos de siempre, 42 %. La hoja corta ayudó más a quien sabía menos de finanzas (Giné y otros, Banco Mundial, 2017). Evidencia **media-fuerte**.
2. **Esconder la explicación sí baja la comprensión cuando lo escondido es algo que casi todos necesitan.** En avisos «en capas» (lo corto arriba, lo largo detrás de un enlace) la gente contestó más rápido pero **con menos aciertos** (McDonald y otros, 2009, ~750 personas). Casi nadie abre lo escondido: ocultar el menú de un sitio corta casi a la mitad cuánto se encuentra (NN/g, 179 personas). Evidencia **media**.
3. **Un número solo puede parecer arbitrario.** Sin una referencia, la gente no sabe si un número es mucho o poco (Hsee, 1996). Poner una marca de «bueno / malo» junto al número hizo que las personas con menos manejo de números lo usaran más (Peters y otros, 2009). Lo que arregla eso en los estudios es **una referencia corta**, no un párrafo. Evidencia **media**.
4. **Confianza: ni poca ni mucha explicación.** Cuando un resultado sorprende, explicar *cómo* se calculó devuelve la confianza; agregar todo el detalle la vuelve a bajar (Kizilcec, 2016, 103 personas). Con modelos «más claros» la gente detectó **menos** errores grandes, por sobrecarga (Poursabzi-Sangdeh y otros, 2021, 3.800 personas). No encontré ningún estudio revisado por pares sobre apps de deudas o presupuesto y cuánta explicación necesitan para dar confianza. Evidencia **media** en general, **nula** para apps como Homecoming.
5. **En Homecoming compiten muchas cifras.** Hoy (datos de ejemplo, 390 px): **11 cifras a la vista al abrir, 8 de plata u horas**, y un solo número grande («1,935 h»). A 320 px no se ve **ningún** número grande: lo primero es «Carro · ₡215,000». Progreso: **66 cifras** (41 distintas); a 320 px, cero a la vista al abrir. La hoja de una deuda: **23 cifras** en menos de una pantalla.
6. **La app ya usa el patrón en tres lugares:** «Tus horas» antes de entrar («115 h», una línea, «Entrar»), la tarjeta «Debés en total» con «Ver deuda por deuda ›», y «Lo que te queda» con «Ver de dónde sale ›». Pero cada una va seguida de otra tarjeta con otro número grande.
7. **Las puertas a la explicación no se ven igual.** «Ver de dónde sale ›» mide 15 px azul en negrita en Hoy y **13 px gris** en Tu plata. El «¿Qué es?» del paso de elegir camino mide **11 px gris**, dentro de un botón de 20 px de alto. Para una persona de 60 con anteojos, eso casi no existe.
8. **Se nombra antes de explicar.** A una persona nueva con una sola deuda, Deudas le dice «Pagás ₡30,000 al mes: justo los mínimos.» La palabra «mínimo» se explica recién dentro de Armá tu plan («Lo menos que el banco te pide pagar este mes.»). «Tus horas» le dice «una tasa de 20 % al año», un número que ella nunca dio. «Plan» aparece en la bienvenida, tres pantallas antes de que exista un plan.
9. **Nada se acorta con el tiempo.** El código no guarda cuántas veces entraste ni desde cuándo usás la app. Solo cambian: el recorrido (una vez), los consejos por pestaña (una vez), «Tus próximos pasos» (se van los que ya hiciste) y el consejo del día (56 que rotan).
10. **Casi toda la literatura es de EE. UU., Reino Unido o Alemania**, con estudiantes o personas con estudios. Las excepciones que sirven: México y Perú (Giné; Seira), Filipinas (CGAP), un ensayo en 11 idiomas (START) y un metaanálisis con estudios de varios países (Tetzlaff). En Costa Rica, según la prensa sobre la encuesta CAF-SUGEF 2023, **86 %** contestó mal una pregunta de interés simple al 2 % (no leí el informe).

---

## 1. Qué hice y con qué límites

**Medí** en la app, con dos juegos de datos:
- **«como la beta tester»:** bienvenida → sin nombre → debe ₡300,000, paga ₡30,000 al mes, le entran ₡450,000 (su renta; no tiene salario) → Hoy.
- **«datos de ejemplo»:** el botón «Ver con datos de ejemplo» (3 deudas).

Para cada pantalla conté:
- **Cifras:** cada número que aparece en texto (₡, horas, meses, %, días). No cuento «Paso 1 de 4», la fecha de «Hoy es…» ni el «No. 12» de las cajitas del álbum.
- **A la vista al abrir:** la cifra cae en la pantalla sin desplazar y no queda debajo de la barra de pestañas.
- **Número grande:** letra de 22 px o más.
- **Puertas a una explicación:** «¿Qué es?», «Ver de dónde sale ›», «Ver deuda por deuda ›», «¿Dónde la encuentro?», «¿Cómo funciona esta pantalla?», «Entradas y salidas».

También seguí, pantalla por pantalla, **dónde aparece por primera vez** cada palabra clave («mínimo», «plan», «tasa», «saldo», «horas») para una persona nueva, y revisé en el código si algún texto cambia con el tiempo.

**Leí** la evidencia con búsqueda web. **Límite fuerte:** el proxy bloqueó casi todas las descargas (ACM, arXiv, FCA, GOV.UK, las páginas de los autores). Por eso, de la mayoría de los estudios leí **el resumen o lo que dicen los buscadores**, no el texto completo. Lo marco en cada fuente. Los artículos de NN/g sí los leí completos, de las copias que guardó R1 en `r1-mayores/fuentes/`.

**No** hice pruebas con personas. **No** medí en iPhone real (Chromium con los mismos px).

---

## 2. La sesión de la beta tester, leída desde este tema

| Lo que pasó (según Wilmer) | Qué dice sobre mostrar y esconder | ¿De ella o de todos? |
|---|---|---|
| Las 3 preguntas: «mucho texto»; no entendió «los mínimos» ni «el plan» | «Plan» se nombra en la bienvenida («Tu ritmo. Tu plan.») y en la pregunta 2 («Tu plan empieza con este número.») antes de que exista. «Mínimo» no está en las 3 preguntas; su primera aparición es en Deudas: «Pagás ₡30,000 al mes: justo los mínimos.» Se nombra antes de explicarse. | **De todos.** Cualquiera ve los nombres antes que la explicación. |
| La pregunta del salario no le calzaba | «Tus horas» le mostró «115 h» y «a ₡2,601 la hora», calculados sobre un salario que no tiene. El número central de la app descansa en una premisa que en su caso es falsa. | **De ella** (sin salario). Pero cualquiera con ingreso irregular está cerca. |
| Leyó el primer paso del recorrido y después lo de abajo; no vio «Saltar» ni «Siguiente» | Detrás de la tarjeta del recorrido queda Hoy, con 10 cifras a la vista a 390. La explicación llegó en un orden que no era el de su mirada. | **De todos.** R3 lo mide a fondo. |
| Los consejos de cada pestaña no los entendió | Son explicaciones que llegan antes de que ella haga algo en esa pestaña. La evidencia dice que la ayuda sirve más cuando llega en el momento de usar la cosa (sección 4.6). | **De todos.** |
| Armá tu plan: «muchas cajas» | Es un asistente por pasos (lo que la evidencia recomienda), pero el paso de deudas junta 5 campos, 12 botones y 5 pistas (M1). | **De todos.** |
| Letra pequeña que compite | Las puertas a la explicación miden 11–15 px; el «¿Qué es?» de elegir camino, 11 px gris. | **Más grave para ella** (60+, anteojos), pero afecta a todos. |
| Elegir camino: «cantidades grandes de texto», terminología confusa | 13 cifras y 164 palabras en la pantalla; cada hoja «¿Qué es?» agrega 121–131 palabras. Con una sola deuda, Deudas igual le muestra «Orden de ataque», «La más pequeña primero», «La más cara primero» y «¿Qué es cada camino? Bola de nieve · Avalancha». | **De todos** en volumen. Que lo viera con una sola deuda es **de su caso**. |
| Progreso: la tabla de pagos, demasiado grande | 66 cifras con los datos de ejemplo; a 320 px, ninguna a la vista al abrir. Las fechas del historial salen como «2026-09-15» (el código imprime la fecha tal cual la guarda). | **De todos.** |

---

## 3. Lo medido en la app

### 3.1 Cuántas cifras compiten en cada pantalla

Archivo completo: `cifras.json` y `tabla_cifras.md`. «Número grande» = 22 px o más. En «Armá tu plan 2» el número grande es el título «Deuda 4», no una cifra de plata.

| Pantalla | Datos | Cifras en total (distintas) | A la vista al abrir, 390 / 320 | Números grandes a la vista, 390 / 320 | Pantallas de alto, 390 / 320 |
|---|---|---:|---:|---:|---:|
| Tus horas (antes de entrar) | beta | 4 (4) | 4 / 4 | 1 / 1 | 1,0 / 1,5 |
| Hoy | beta | 19 (16) | 10 / 4 | 1 / **0** | 2,1 / 3,7 |
| Hoy | ejemplo | 20 (18) | 11 / 4 | 1 / **0** | 2,0 / 3,4 |
| Deudas | beta | 10 (7) | 3 / 0 | **2** / 0 | 1,8 / 3,0 |
| Deudas | ejemplo | 30 (23) | 8 / 3 | **2** / 1 | 2,3 / 4,1 |
| Tu plata | beta | 3 (3) | 1 / 0 | 0 / 0 | 2,4 / 4,2 |
| Tu plata | ejemplo | 28 (25) | 5 / 2 | 1 / 1 | 3,0 / 5,1 |
| Progreso | beta (sin pagos) | 51 (26) | 6 / **0** | 1 / 0 | 2,2 / 3,4 |
| Progreso | ejemplo | **66 (41)** | 4 / **0** | 1 / 0 | 2,6 / 4,0 |
| Hoja «Hasta que te paguen» | ejemplo | 14 (11) | 14 / 11 | 1 / 1 | 0,6 / 1,3 |
| Hoja «Lo que debés, deuda por deuda» | ejemplo | 14 (14) | 14 / 4 | 0 / 0 | 0,8 / 1,4 |
| Hoja de una deuda | ejemplo | **23 (18)** | 23 / 10 | 0 / 0 | 0,8 / 1,4 |
| Hoja «Ya pagué» | ambos | 2 | 2 | 0 | 0,7–1,1 |
| Hoja «Cambiar mi pago» | ambos | 2 | 2 | 0 | 0,4–0,6 |
| Hojas «¿Qué es?» (bola de nieve / avalancha) | ambos | 3 / 4 | todas | 0 | 0,6–1,2 |
| Armá tu plan 3 (pago al mes) | ejemplo | 5 (3) | 5 / 3 | 1 / 1 | 1,1 / 1,7 |
| Armá tu plan 5 (elegir camino) | ejemplo | 13 (7) | 9 / 1 | 0 / 0 | 1,4 / 2,3 |
| Armá tu plan 6 (tu plan) | ejemplo | 15 (13) | 12 / 4 | 0 / 0 | 1,4 / 2,2 |

Lo que se ve al abrir, con los textos exactos:

- **Hoy, ejemplo, 390:** «Carro · ₡215,000» (20,8 px), «Vence el 20. Este mes ya pagaste ₡305,000 de ₡520,000.», «1,935 h» (33,6 px), «₡16,220,000 · a ₡8,382 la hora», «Ya de vuelta en casa 58 h», y «Tus próximos pasos» cortado abajo. Son 8 cifras de plata u horas. El único número grande está en la segunda tarjeta; arriba de él hay otro a 20,8 px. El otro número grande de Hoy («Hasta que te paguen», «₡41,292») queda fuera de la primera pantalla.
- **Hoy, beta, 320:** «Todas mis deudas · ₡30,000», «Vence el 15. Este mes ya pagaste ₡0 de ₡30,000.» y los botones. Ningún número grande. «115 h» queda abajo.
- **Deudas, ejemplo, 390:** dos números grandes en la misma vista: «₡16,220,000» (Debés en total) y «₡520,000» (Tu plan), más «En 3 deudas. Son 1,935 horas de tu trabajo.», «Pagás ₡520,000 al mes, ₡84,500 más que los mínimos.» y «…Queda en cero en unos 5 meses y libera ₡140,000 al mes…».
- **Tu plata, ejemplo, 390:** «₡41,292» grande, «Por semana: unos ₡9,000, para lo que no está en lo básico.», y la lista «₡800,000», «₡520,000», «₡60,000».
- **Progreso, ejemplo:** el tarrito ocupa la primera pantalla. A 390 se ven «58 h» y «18 de 133 horas. Cuando se llena, se celebra y empieza el siguiente.»; a 320, nada. De las 66 cifras, 31 son contadores de logros («0 de 1 mes») y fechas del historial en formato «2026-09-15».
- **Tus horas (beta):** «115 h» grande, «₡300,000 · a ₡2,601 la hora», «Tu saldo es información. No dice nada de tu valor…» y «Arrancamos con un solo total y una tasa de 20 % al año…», y el botón «Entrar». Es la pantalla que más se parece a «título + número + una línea + una acción», con un párrafo de más.

### 3.2 Las puertas a la explicación que ya existen

La app ya tiene revelación progresiva. Medí cómo se ven (390, datos de ejemplo; `enlaces.json`):

| Puerta | Dónde | Cómo se ve | Alto del toque | Qué abre |
|---|---|---|---:|---|
| «¿Cómo funciona esta pantalla?» | las 4 pestañas, arriba | 15 px, azul, subrayado punteado | 23 px | el recorrido de esa pestaña |
| «Ver de dónde sale ›» | Hoy, tarjeta «Hasta que te paguen» | 15 px, azul, negrita | toda la tarjeta | hoja con 14 cifras |
| «Ver de dónde sale ›» | Tu plata, «Lo que te queda» | **13 px, gris #53596A** | toda la tarjeta | la misma hoja |
| «Ver deuda por deuda ›» | Deudas, «Debés en total» | 15 px, azul, negrita | toda la tarjeta | anillo y tabla (14 cifras) |
| «¿Qué es?» | Armá tu plan, elegir camino | **11 px gris**, dentro de «Bola de nieve ¿Qué es?» (13 px) | 20 px | hoja de 121–131 palabras |
| «¿Qué es cada camino?» | Deudas, «Orden de ataque» | enlace | — | las mismas hojas |
| «¿Dónde la encuentro?» | Armá tu plan, tasa de interés | 14 px, azul, negrita | 44 px | se abre ahí mismo (la única de su tipo) |
| «Entradas y salidas» | Tu plata, ahorro | botón | 44 px | lista de movimientos |

Dos datos: la misma frase «Ver de dónde sale ›» se ve de dos maneras distintas; y la puerta de la pantalla que Wilmer más quiere arreglar (elegir camino) es la más pequeña de todas. A 320 px solo el primer «¿Qué es?» queda a la vista.

### 3.3 Nombrar antes de explicar

Seguí a una persona nueva con los datos de la beta tester por: bienvenida → nombre → 3 preguntas → Tus horas → recorrido de Hoy → Hoy → las otras 3 pestañas con sus consejos → Armá tu plan (`terminos.json`).

| Palabra | Primera vez que se nombra | Primera vez que se explica | ¿Antes de explicarse? |
|---|---|---|---|
| plan | Bienvenida: «Tu ritmo. Tu plan.» | Recorrido de Hoy, tarjeta 4: «Tu plan está en Deudas» / «Abajo están las 4 pantallas. En «Deudas» ves a cuál le toca primero y cuándo terminás.» | Sí, 3 pantallas antes |
| mínimo | Deudas: «Pagás ₡30,000 al mes: justo los mínimos.» | Armá tu plan, paso 1: «Tarjeta: el banco te pide un pago mínimo cada mes…» / «Lo menos que el banco te pide pagar este mes.» | Sí. Y ella nunca dio un mínimo: dio su pago total. |
| tasa | Tus horas: «…una tasa de 20 % al año.» | Armá tu plan, paso 1: «En el estado de cuenta dice «tasa de interés anual»…» | Sí. Es un número que la persona no escribió. |
| saldo | Tus horas: «Tu saldo es información…» | Armá tu plan, paso 1: «…aparece como «saldo actual» o «saldo total».» | Sí |
| horas | Pregunta 3: «Con esto sabemos cuánto vale una hora de tu trabajo.» | La misma frase, y otra vez en el recorrido 1 y en Hoy | No: es la única que se explica antes de mostrar su número |

M2 ya midió la otra cara: 15 de 17 conceptos se explican en 3 pantallas o más (horas en 6, mínimo en 7, plan en 7). O sea, **a la vez** se nombra antes de explicar y se explica varias veces.

### 3.4 ¿Algo se acorta con el tiempo?

No. Busqué en el código cualquier dato de fecha de inicio, visitas o «ya visto» que cambie un texto: no hay. Lo único que cambia con el uso:
- El recorrido de Hoy sale una vez (`S.toured`) y los consejos de cada pestaña una vez (`S.tips`).
- «Tus próximos pasos» muestra hasta 3 pendientes; los que ya hiciste desaparecen. Es la única parte que ya «se achica sola».
- El consejo del día rota entre 56 frases (`tipOfDay`), uno por día, sin importar lo que hiciste.

---

## 4. Qué dice la evidencia

Grados: **fuerte** = metaanálisis o varios ensayos grandes que coinciden; **media** = uno o pocos experimentos buenos, o fuerte pero en otro campo; **débil** = pocos casos, cualitativo o indirecto; **solo opinión** = guía sin datos publicados.

### 4.1 ¿Mostrar menos ayuda a entender?

**Sí, cuando lo que se quita es secundario.**
- **Peters y otros (2007):** en informes de calidad de hospitales, quitar información menos importante y resaltar lo clave mejoró comprensión y elecciones, **con más fuerza en quienes manejan poco los números**. Adultos de EE. UU. Leí el resumen.
- **Giné, Martínez Cuéllar y Mazer (2017, Banco Mundial):** ~1.700 personas en **México y Perú** eligieron entre préstamos y cuentas de ahorro. Con una hoja corta de datos clave, elegir el préstamo más barato subió de **42 % a 65 %**. El efecto del formato fue unas **3 veces** el de saber de finanzas, y ayudó **más a quien sabía menos**. Leí el resumen.
- **CFPB, «Know Before You Owe» (2013):** 858 personas en 20 ciudades de EE. UU. Con los formularios nuevos (los números clave en la primera página) dieron **28,8 % más respuestas correctas**. Leí la hoja de datos del CFPB (vía buscador).
- **Ensayo START (Grady y otros, 2017):** 4.229 personas en 154 sitios, **11 idiomas**. Un consentimiento **70 % más corto** se entendió igual que el largo (80,2 % contra 82 % en la pregunta clave) y dio la misma satisfacción. Leí el resumen.
- **Carroll y Carrithers (1984):** un procesador de texto con las funciones avanzadas bloqueadas («rueditas de entrenamiento»): la gente aprendió más rápido y entendió mejor; el grupo con todo abierto pasó casi un cuarto del tiempo saliendo de errores. Estudio pequeño, de oficina, años 80.
- **Mayer (principios de aprendizaje con pantallas):** partir la información en pedazos que la persona avanza a su ritmo mejoró el aprendizaje en 10 de 10 pruebas (efecto mediano-grande). Estudiantes universitarios, contenidos de ciencia.

**Grado: media-fuerte** para «menos y más claro». **Débil** para «exactamente un número»: ningún estudio que encontré prueba una sola cifra por pantalla contra dos o tres.

**¿Importa que sea anglosajón?** Menos que en otros temas: el estudio más fuerte es de México y Perú, en español, con productos de crédito. START tiene 11 idiomas. Lo que no sé es si vale igual para una persona mayor que lee con anteojos: ninguno separa por edad.

### 4.2 ¿Esconder la explicación hace que se entienda menos?

**Sí, cuando lo escondido es algo que casi todos necesitan.**
- **McDonald, Reeder, Kelley y Cranor (2009):** ~750 personas en línea (EE. UU.) leyendo políticas de privacidad. Con el formato «en capas» (resumen arriba, detalle detrás de un enlace) contestaron **más rápido pero con menos aciertos**. Leí el resumen y lo que dicen los buscadores.
- **NN/g, menús escondidos (Pernice y Budiu, 2016):** 179 personas, 6 sitios. Esconder el menú principal cortó **casi a la mitad** cuánto lo encontraban; lo usaban menos y más tarde. Consultora; no es revisión por pares. Leí el resumen.
- **GOV.UK Design System, componente «details»:** «No lo usés para esconder información que la mayoría necesita»; cita investigación de que el contenido escondido se pasa por alto. Guía de gobierno. Leí el resumen del buscador.
- **Baymard (tiendas en línea):** los usuarios pasan por alto contenido plegado o en subpáginas. Empresa que vende su investigación; no publica el método completo.
- **Novick y Ward (2006):** 25 entrevistas: la gente evita la ayuda; prefiere preguntarle a alguien o probar. **Carroll y Rosson (1987),** «la paradoja del usuario activo»: la gente se salta las instrucciones para ponerse a hacer.
- **Pero:** **Leung y otros (2012):** 131 personas en 3 grupos de edad. La preferencia por «probar a ver qué pasa» **baja con la edad**; más de la mitad de las personas mayores prefería el manual, aunque muchas tenían problemas para usarlo. O sea: la persona mayor sí quiere la explicación, pero que se pueda usar.
- **NN/g, revelación progresiva (Nielsen, 2006), leído completo:** funciona si (1) se acierta qué va arriba y qué va detrás, y (2) la puerta se ve y dice claro qué hay detrás. Más de dos niveles, la gente se pierde.

**Grado: media.** Nadie lo ha medido en una app de deudas.

**¿Importa que sea anglosajón?** Poco para «la gente no abre lo escondido»: pasa en todos lados. Sí importa para la edad: Leung es canadiense, con personas con estudios, y el dato de que los mayores prefieren el manual puede cambiar en Costa Rica.

### 4.3 ¿Un número solo parece arbitrario?

**Puede, si no trae una referencia.**
- **Hsee (1996), «evaluabilidad»:** un dato que se ve solo es difícil de juzgar si la persona no sabe qué es mucho o poco. Laboratorio, EE. UU.
- **Peters, Dieckmann, Västfjäll, Mertz, Slovic y Hibbard (2009):** agregar una marca de «bueno / malo» (líneas y etiquetas) a un número hizo que las personas con menos manejo de números **lo usaran más** y se dejaran llevar menos por el ánimo del momento. Varios estudios, adultos de EE. UU. Leí el resumen.
- **CGAP y el banco central de Filipinas:** grupos focales con 123 personas de bajos ingresos. Se fijan en **cuánto pagan y cuándo**, mucho menos en la tasa. Cualitativo.
- **El número que se muestra cambia lo que la gente hace:** mostrar el pago mínimo hace que la gente pague menos (Navarro-Martínez y otros, 2011, efecto «ancla»); con varias tarjetas, los mínimos se leen como una recomendación y la gente reparte de más y paga más intereses (Hirshman y Sussman, 2022, 4 experimentos).
- **Precisión:** una cifra exacta («₡2,601») se lee como señal de seguridad del que la dice (Jerez-Fernández y otros, 2014). Arma de doble filo: si la cifra exacta resulta mal, cae más.

**Grado: media.** El remedio probado es **una referencia corta junto al número**, no un párrafo.

**En Homecoming hoy:** «115 h» trae «₡300,000 · a ₡2,601 la hora»: dice **de dónde sale**, pero no si **es mucho o poco**. La app sí tiene una escala en horas, pero en otros lugares: los logros («Una jornada completa» = 8 h, «Una semana de trabajo» = 40 h, «Un mes de tu vida» = 173 h) y el paso de elegir camino («una semana de trabajo (40 horas) o más»).

**¿Importa que sea anglosajón?** Algo. «Mucho / poco» depende de la plata de cada país; la escala en horas de trabajo depende de cuántas horas se trabajan (la app usa 173 al mes). Para quien vive de una renta, como la beta tester, «horas de tu trabajo» no tiene referencia propia.

### 4.4 Confianza en apps de dinero y cuánta explicación

**Lo que hay es indirecto.**
- **Kizilcec (2016):** 103 estudiantes de un curso en línea recibieron su nota con tres niveles de explicación. A quienes la nota les salió **peor de lo que esperaban**, explicar **el procedimiento** les devolvió la confianza; darles además **todo el detalle** (las notas de cada compañero) **la volvió a bajar**. Conclusión del autor: ni poca ni mucha. Leí el resumen y lo que citan otros.
- **Rühr, Berger y Hess (2021):** experimento con un asesor automático de inversiones (autores alemanes). La transparencia sube la confianza, **sobre todo cuando la calidad es baja**. Congreso, no revista. Leí el resumen.
- **Poursabzi-Sangdeh y otros (2021):** 3.800 personas, preinscrito. Con un modelo «claro» la gente predecía mejor lo que haría, pero **no** lo siguió más, y detectó **menos** errores grandes, al parecer por sobrecarga. Leí el resumen.
- **Yeomans y otros (2019):** la gente desconfía de las recomendaciones de una máquina en parte porque no entiende cómo se hacen; «no basta con que acierten, también hay que entenderlos». Chistes, no plata. Leí el resumen; el efecto exacto de la explicación no lo verifiqué.
- **Dietvorst, Simmons y Massey (2015):** después de ver a un sistema equivocarse una vez, la gente lo abandona más rápido que a una persona que se equivoca igual. Aplica a cualquier número de la app que no calce con el banco. Homecoming ya lo previene en una hoja: «Este número sale de lo que anotaste, no de tu banco.»
- **Dar información no cambia mucho lo que la gente hace con su crédito:** en México, poner la tasa de interés bien visible **no tuvo efecto** en tarjetahabientes endeudados (Seira y otros, 2017, ensayo grande); en EE. UU., mostrar en el estado de cuenta cuánto pagar para salir en 3 años subió de 5,7 % a 6,2 % a quienes pagaban eso (Agarwal y otros, 2015). La revisión de Loewenstein, Sunstein y Golman (2014) resume: la atención es limitada; lo simple, estándar y vívido funciona mejor que lo completo.

**Grado: media** para «ni poca ni mucha»; **nula** para apps de deudas personales. No encontré un solo estudio revisado por pares que mida confianza contra cantidad de explicación en una app de presupuesto o deudas.

**¿Importa que sea anglosajón?** Sí. La confianza en bancos y en apps cambia mucho entre países, y en Costa Rica la app no mueve plata ni pide banco («Homecoming nunca mueve plata»). Los estudios son de inversionistas alemanes, estudiantes de cursos en línea y consumidores de EE. UU. El único latinoamericano (Seira, México) mide comportamiento, no confianza.

### 4.5 Explicar una vez y después solo nombrar; texto que se acorta con el tiempo

- **Aprender los nombres primero ayuda** (Mayer, «pre-entrenamiento»): enseñar el nombre y qué es cada pieza antes de la explicación grande mejoró el aprendizaje en 13 de 16 pruebas. Estudiantes.
- **Lo que ayuda al que empieza estorba al que ya sabe** («efecto de inversión por experiencia»). Metaanálisis de **Tetzlaff y otros (2025)**: 60 experimentos, 5.924 personas. El que sabe poco aprende más con mucha ayuda (efecto 0,51); el que ya sabe aprende más con poca (efecto −0,43). **No es simétrico:** dar ayuda al que empieza pesa más que quitársela al que ya sabe. Leí el resumen.
- **La educación financiera se olvida:** a los 20 meses el efecto de un curso es casi cero (Fernandes, Lynch y Netemeyer, 2014, 201 estudios); proponen explicar **justo cuando la persona va a decidir**. Otro metaanálisis más reciente, con 76 ensayos y 160.000 personas, sí encuentra efectos parecidos a los de otra educación (Kaiser y otros, 2022). Los dos coinciden en que la explicación pegada a la decisión rinde más.
- **Pantallas que cambian solas confunden:** menús que se reacomodan solos fueron más lentos que los fijos, y la gente prefiere decidir ella qué cambia (Findlater y McGrenere, 2004). Laboratorio, pocos participantes (N no verificado).

**Grado:** **media** para «explicar una vez, al principio o en el momento, y usar siempre el mismo nombre». **Débil** para «acortar el texto después del primer mes»: no encontré ningún estudio en apps de dinero; lo que hay apunta a que si se hace, conviene que no sorprenda y que la explicación siga a un toque.

**¿Importa que sea anglosajón?** Poco para el principio (hay estudios de muchos países en el metaanálisis). Mucho para el detalle: casi todo es con estudiantes aprendiendo ciencia, no con adultos mayores leyendo su deuda.

### 4.6 Ayuda en el momento contra recorrido al entrar

- **ToolClips (Grossman y Fitzmaurice, 2010):** ayuda corta pegada al botón (texto y video): la gente completó **7 veces** más tareas nuevas que con la ayuda de siempre, y lo recordaba una semana después. Laboratorio, software de diseño.
- **Tutoriales en juegos (Andersen y otros, 2012):** 45.000 jugadores. El tutorial solo ayudó en el juego más complejo (hasta 29 % más tiempo de juego); en los simples, nada.
- **NN/g, leído completo:** las tarjetas de bienvenida en fila «hacen que la interfaz parezca más complicada de lo que es» y cargan la memoria; en sus pruebas no mejoraron cómo se usaba la app. Las indicaciones sobre la pantalla se descartan rápido; la gente a veces intenta tocarlas.
- **Medhi y otros (2011):** personas con poca lectura en India: ninguna completó una transferencia con la interfaz de texto; con la interfaz gráfica, todas. En Costa Rica casi todos leen, así que esto aplica a medias.

**Grado: media.** R3 cubre el recorrido a fondo; aquí solo cuenta que la ayuda **en el momento** rinde más que la ayuda **por adelantado**.

**¿Importa que sea anglosajón?** Poco: el patrón se repite en software, juegos y en India.

---

## 5. La tabla

Evidencia: **fuerte / media / débil / solo opinión**. La última columna dice **dónde aplicaría** y cómo está hoy; no propone texto nuevo.

| Patrón | Qué gana | Qué se pierde | Evidencia | Dónde aplicaría en Homecoming (así está hoy) |
|---|---|---|---|---|
| **Título + número + una línea** (y una acción) | La vista va a una sola cosa; quien maneja poco los números entiende y elige mejor (Peters 2007; Giné 2017, México y Perú: 42 % → 65 %). Más rápido. | Si falta la referencia, el número parece salido de la nada (Hsee; Peters 2009). Las decisiones que necesitan comparar dos cosas no caben. | **Media** («menos y más claro»); **débil** («exactamente uno») | **Hoy:** 8 cifras de plata u horas a la vista a 390; dos tarjetas con número grande («Carro · ₡215,000» a 20,8 px arriba de «1,935 h»); a 320 ningún número grande. **Deudas:** dos números grandes juntos («₡16,220,000», «₡520,000»). **Tus horas** ya casi lo cumple («115 h», una línea, «Entrar», más dos párrafos). |
| **Número con una referencia** (dice si es mucho o poco, o contra qué se compara) | El número se puede juzgar; las personas con menos manejo de números lo usan más (Peters 2009). | Una línea más. Riesgo de sonar a juicio (la app promete «Sin juicios»). Si la referencia es falsa para esa persona, empeora. | **Media** | «115 h» / «1,935 h» traen «a ₡2,601 la hora» (de dónde sale), no si es mucho. La escala en horas existe en logros («Una jornada completa», «Una semana de trabajo»). Para quien no tiene salario (la beta tester), la referencia «horas de tu trabajo» no aplica. |
| **«¿Qué es esto?» que abre una hoja** | Saca el párrafo de la pantalla principal; quien quiere, lo lee. | La mayoría no lo abre (NN/g: casi la mitad menos lo encuentra; Novick y Ward). Si lo escondido es necesario, la comprensión baja (McDonald 2009: más rápido, menos aciertos). Enlaces chicos pesan más para mayores. | **Media** (que se pasa por alto); **débil** (que conserva la confianza) | **Elegir camino:** «¿Qué es?» a 11 px gris en un botón de 20 px; abre 121–131 palabras. **Deudas:** «¿Qué es cada camino?». **Armá tu plan:** «¿Dónde la encuentro?» (14 px, 44 px de alto: la puerta más visible de la app). |
| **«Ver de dónde sale ›»** (el cálculo a pedido) | Devuelve la confianza cuando el número sorprende (Kizilcec 2016; Rühr 2021). | Si detrás hay demasiado detalle, la confianza vuelve a bajar y se detectan menos errores (Kizilcec; Poursabzi-Sangdeh 2021). | **Media** | **Hoy** («Hasta que te paguen», 15 px azul) y **Tu plata** («Lo que te queda», 13 px gris: la misma frase, otro aspecto). Detrás: la hoja con **14 cifras** en 0,6 pantallas. **Deudas:** «Ver deuda por deuda ›» (14 cifras). |
| **Explicar una sola vez y después solo nombrar** | Menos texto repetido (hoy 15 de 17 conceptos se explican en 3+ pantallas, M2). Aprender el nombre primero ayuda (Mayer, 13 de 16 pruebas). | Quien se saltó esa única explicación no la vuelve a encontrar (la beta tester no leyó la bienvenida). Si el nombre sale **antes** que la explicación, confunde. | **Media** | «mínimos» se nombra en Deudas («justo los mínimos») y se explica en Armá tu plan paso 1. «tasa de 20 %» sale en Tus horas y se explica en Armá tu plan. «plan» sale en la bienvenida. «horas» es la excepción: se explica antes (Pregunta 3) y después 5 veces más. |
| **Texto que se acorta después del primer mes** (o de N visitas) | Menos texto para quien ya sabe (al que ya sabe, la ayuda de más le estorba: efecto −0,43, Tetzlaff 2025). | La pantalla cambia sola y eso confunde (Findlater 2004). Lo aprendido se olvida (Fernandes 2014). Dar ayuda al que empieza pesa más que quitársela al que sabe (asimetría). | **Débil** (nada en apps de dinero) | Hoy no existe: el código no guarda visitas ni fecha de inicio. Lo más parecido: «Tus próximos pasos» (los hechos desaparecen), el recorrido y los consejos (una vez). Textos largos que se repiten igual cada mes: la pista del calendario bajo «Pagos de este mes», «Agrega a tu calendario un recordatorio para cada deuda…» (33 palabras a 13 px, M1), «Tu saldo es información…». |
| **Ayuda en el momento, pegada a la cosa** | Rinde más que la ayuda por adelantado (ToolClips: 7 veces más tareas; Andersen: tutoriales solo sirven si es complejo). Las personas mayores sí quieren instrucciones (Leung 2012). | Hay que pensarla lugar por lugar. Si es un globito que se cierra, desaparece lo que la persona necesitaba (NN/g, tooltips). | **Media** | Las pistas bajo cada campo de **Armá tu plan** («Lo menos que el banco te pide pagar este mes.», «Lo que pagás cada mes por este préstamo.») ya lo son. Los **consejos de cada pestaña** llegan antes de usar la pestaña; ella no los entendió. |
| **Una cosa por paso** (asistente) | Cada paso se entiende solo (Mayer: 10 de 10 pruebas; Nielsen 2006). | Más toques; si los pasos dependen uno del otro, idas y vueltas (Nielsen 2006). | **Media** | **Las 3 preguntas** y **Armá tu plan** ya son pasos. Pero el paso de deudas junta 5 campos, 12 botones y 5 pistas (M1): «muchas cajas». |
| **Recorrido de tarjetas al entrar** (lo de hoy, como contraste) | Muestra dónde está cada cosa. | No mejoró el uso en pruebas de NN/g; carga la memoria; la beta tester no vio «Saltar» ni «Siguiente». | **Media, en contra** | **Hoy:** 4 tarjetas; **Deudas, Tu plata, Progreso:** 2 cada una. R3 lo mide. |
| **La app sugiere un camino y la explicación queda a pedido** | Quita la decisión más cargada de texto (elegir camino: 164 palabras, 13 cifras). | Si la sugerencia no se entiende, parece arbitraria (Yeomans 2019; Dietvorst 2015). La gente tiende a pagar primero la más pequeña aunque cueste más (Amar 2011), y eso a veces ayuda a terminar (Gal y McShane 2012). | **Débil** en este contexto | **Armá tu plan, elegir camino** (ya marca «Sugerido»); **Deudas**, «Orden de ataque», que sale aunque haya una sola deuda. |
| **Consejo del día que rota** (goteo) | Poco texto cada vez; cubre temas sin cargar una pantalla. | Llega sin relación con lo que la persona está haciendo; la educación suelta se olvida (Fernandes 2014). | **Débil** | 56 consejos, uno por día («¿Sabías que…?», «Un consejo, ya que hay espacio»). |

---

## 6. Lo de ella y lo de todos

**De su caso (no generalizar sin probar):**
- **Sin salario.** El número central («115 h») y su explicación («a ₡2,601 la hora», «Con esto sabemos cuánto vale una hora de tu trabajo») se apoyan en un salario que no tiene. Para ella el número puede parecer arbitrario por la premisa, no por falta de explicación. Otra explicación no lo arregla.
- **Una sola deuda.** Deudas igual le muestra «Orden de ataque», «La más pequeña primero», «La más cara primero» y «¿Qué es cada camino?». Con una deuda no hay nada que elegir.
- **60+ y anteojos.** Las puertas de 11–13 px le pesan más. Y según Leung (2012) las personas mayores prefieren instrucciones; esconder la explicación podría costarle más a ella que a alguien de 25.

**De todos:**
- Muchas cifras compiten en la primera vista (Hoy, Deudas) y ninguna domina a 320 px.
- Nombres antes que explicaciones («plan», «mínimos», «tasa de 20 %», «saldo»).
- Las puertas a la explicación no se ven iguales («Ver de dónde sale ›» azul en Hoy, gris en Tu plata).
- Progreso con 51–66 cifras y fechas «2026-09-15».
- Nada se adapta a quien ya aprendió; todo se repite igual.

---

## 7. Fuentes, evaluadas

Formato: quién publica · qué gana con publicarlo · población y método · sesgo probable · ¿aplica a Costa Rica y al español? · cómo lo leí.

### Estudios revisados por pares

1. **Peters, Dieckmann, Dixon, Hibbard y Mertz (2007).** «Less is more in presenting quality information to consumers». *Medical Care Research and Review* 64:169–190. https://journals.sagepub.com/doi/10.1177/10775587070640020301 · Académicos (Decision Research, U. de Oregon) · prestigio; financiamiento de salud pública · adultos de EE. UU., experimentos con informes de hospitales · salud, no plata; autores con línea propia («menos es más») · aplica el principio; no hay datos de CR · **leí el resumen**.
2. **Peters, Dieckmann, Västfjäll, Mertz, Slovic y Hibbard (2009).** «Bringing meaning to numbers: The impact of evaluative categories on decisions». *J. of Experimental Psychology: Applied* 15:213–227. https://pubmed.ncbi.nlm.nih.gov/19751072/ · Académicos · ídem · varios estudios con adultos diversos de EE. UU. · salud · el principio aplica; «bueno / malo» cambia con la cultura · **resumen**.
3. **Hsee (1996).** «The evaluability hypothesis…». *Organizational Behavior and Human Decision Processes* 67:247–257. https://www.sciencedirect.com/science/article/abs/pii/S0749597896900771 · Académico (U. de Chicago) · teoría propia · laboratorio, estudiantes de EE. UU. · artificial · principio general · **resumen del buscador**.
4. **Giné, Martínez Cuéllar y Mazer (2017).** «Information disclosure and demand elasticity of financial products: Evidence from a multi-country study». Banco Mundial, WPS 8210. https://documents.worldbank.org/en/publication/documents-reports/documentdetail/513631507130361973 · Banco Mundial (documento de trabajo; revisión interna, no de revista) · promueve hojas de datos clave, que el Banco recomienda a reguladores · ~1.700 personas en **México y Perú**, elecciones en laboratorio de campo · puede sobrestimar lo que pasa en la calle · **el más cercano a CR y al español** · **resumen y blog del Banco Mundial vía buscador**.
5. **Seira, Elizondo y Laguna-Müggenburg (2017).** «Are information disclosures effective? Evidence from the credit card market». *AEJ: Economic Policy* 9(1):277–307. https://www.aeaweb.org/articles?id=10.1257/pol.20140404 · ITAM y Banco de México · ninguno obvio; resultado «no funciona» · ensayo aleatorio grande con tarjetahabientes endeudados en **México** · mide comportamiento, no comprensión ni confianza · **aplica a América Latina y al español** · **resumen**.
6. **Agarwal, Chomsisengphet, Mahoney y Stroebel (2015).** «Regulating consumer financial products: Evidence from credit cards». *Quarterly Journal of Economics* 130(1):111–164. https://academic.oup.com/qje/article-abstract/130/1/111/2338025 · Académicos y la OCC (regulador de EE. UU.) · evaluar su ley · datos de cuentas de tarjeta de grandes bancos de EE. UU. (N no verificado) · solo EE. UU. · aplica poco · **resumen**.
7. **Navarro-Martínez y otros (2011).** «Minimum required payment and supplemental information disclosure effects on consumer debt repayment decisions». *J. of Marketing Research* 48:S60–S77. https://journals.sagepub.com/doi/10.1509/jmkr.48.SPL.S60 · Académicos (Reino Unido, EE. UU.) · ninguno obvio · experimentos · Reino Unido y EE. UU. · el efecto «ancla» es general · **resumen**.
8. **Hirshman y Sussman (2022).** «Minimum payments alter debt repayment strategies across multiple cards». *J. of Marketing* 86(2):48–65. https://journals.sagepub.com/doi/10.1177/00222429211047237 · Académicos (Chicago) · ninguno obvio · 4 experimentos en línea, EE. UU. · personas en línea, no endeudadas reales · el mecanismo (mínimo = recomendación) es plausible en CR · **resumen**.
9. **Amar, Ariely, Ayal, Cryder y Rick (2011).** «Winning the battle but losing the war: The psychology of debt management». *JMR* 48:S38–S50. https://journals.sagepub.com/doi/10.1509/jmkr.48.SPL.S38 · Académicos · ninguno obvio · 4 experimentos · ojo: uno de los autores (Ariely) tiene trabajos retractados por datos dudosos; este no, que yo sepa · general · **resumen**.
10. **Gal y McShane (2012).** «Can small victories help win the war?». *JMR* 49(4):487–501. https://journals.sagepub.com/doi/abs/10.1509/jmr.11.0272 · Académicos (Northwestern) · ninguno obvio · datos reales de una empresa de arreglos de deuda, EE. UU. · correlacional · general · **resumen**.
11. **Kizilcec (2016).** «How much information? Effects of transparency on trust in an algorithmic interface». *CHI 2016*, 2390–2395. https://dl.acm.org/doi/10.1145/2858036.2858402 · Académico (Stanford) · ninguno obvio · 103 estudiantes de un curso en línea, experimento de campo · notas, no plata; muestra chica; nota corta de congreso · el principio aplica · **resumen y citas de terceros; no leí el texto**.
12. **Poursabzi-Sangdeh, Goldstein, Hofman, Wortman Vaughan y Wallach (2021).** «Manipulating and measuring model interpretability». *CHI 2021*. https://dl.acm.org/doi/10.1145/3411764.3445315 · Microsoft Research · la empresa vende IA «explicable»; publicar un resultado incómodo le resta sesgo · 3.800 personas en línea, preinscrito · tarea de estimar precios, no deudas · general · **resumen**.
13. **Yeomans, Shah, Mullainathan y Kleinberg (2019).** «Making sense of recommendations». *J. of Behavioral Decision Making* 32(4):403–414. https://onlinelibrary.wiley.com/doi/10.1002/bdm.2118 · Académicos · ninguno obvio · experimentos en línea con chistes · lejos de la plata · débil para CR · **resumen; el efecto de la explicación no lo verifiqué**.
14. **Dietvorst, Simmons y Massey (2015).** «Algorithm aversion». *J. of Experimental Psychology: General* 144:114–126. https://marketing.wharton.upenn.edu/wp-content/uploads/2016/10/Dietvorst-Simmons-Massey-2014.pdf · Académicos (Wharton) · ninguno obvio · experimentos con pronósticos · EE. UU. · general · **resumen**.
15. **Jerez-Fernández, Angulo y Oppenheimer (2014).** «Show me the numbers: Precision as a cue to others' confidence». *Psychological Science*. https://doi.org/10.1177/0956797613504301 · Académicos · ninguno obvio · 2 estudios, EE. UU. · laboratorio · débil para CR · **resumen**.
16. **McDonald, Reeder, Kelley y Cranor (2009).** «A comparative study of online privacy policies and formats». *PETS 2009*. https://link.springer.com/chapter/10.1007/978-3-642-03168-7_3 · Carnegie Mellon · el grupo propone formatos estándar (tiene interés en que el «en capas» no gane) · ~750 personas en línea (764 según un resumen, 749 según otro) · privacidad, no plata · el efecto «más rápido, menos aciertos» es general · **resumen; el detalle de las capas lo tomé de citas de terceros**.
17. **Grady y otros (2017).** «A randomized trial comparing concise and standard consent forms in the START trial». *Clinical Trials*. https://pmc.ncbi.nlm.nih.gov/articles/PMC5406127/ · NIH y red INSIGHT · promueve consentimientos cortos · 4.229 personas con VIH, 154 sitios, **11 idiomas**, ensayo por sitios · salud; población particular · aplica el principio en varios idiomas (no verifiqué si hubo sitios en Centroamérica) · **resumen**.
18. **Carroll y Carrithers (1984).** «Training wheels in a user interface». *Communications of the ACM* 27(8). https://dl.acm.org/doi/10.1145/358198.358218 · IBM Research · IBM vendía esos equipos · pocos participantes (N no verificado), oficina · antiguo · principio general · **resumen**.
19. **Carroll y Rosson (1987).** «Paradox of the active user». Capítulo en *Interfacing Thought* (MIT Press). https://www.semanticscholar.org/paper/Paradox-of-the-active-user-Carroll-Rosson/f560d34c1266abdea5a6fd2ddc11961995acf1a3 · IBM · ídem · observación · antiguo · general · **resúmenes de terceros**.
20. **Novick y Ward (2006).** «Why don't people read the manual?». *SIGDOC 2006*. https://dl.acm.org/doi/10.1145/1166324.1166329 · U. de Texas en El Paso · ninguno obvio · 25 entrevistas · chico, cualitativo · general · **resumen**.
21. **Leung, Tang, Haddad, McGrenere, Graf e Ingriany (2012).** «How older adults learn to use mobile devices». *ACM TACCESS* 4(3). https://www.researchgate.net/publication/262275480_How_Older_Adults_Learn_to_Use_Mobile_Devices · U. de British Columbia · ninguno obvio · encuesta a 131 personas (20–49, 50–64, 65+) y 6 en campo, Canadá · personas con estudios · **importante para la beta tester**; no hay datos de CR · **resumen**.
22. **Findlater y McGrenere (2004).** «A comparison of static, adaptive, and adaptable menus». *CHI 2004*. https://dl.acm.org/doi/10.1145/985692.985704 · U. de British Columbia · ninguno obvio · laboratorio, N no verificado · menús de escritorio · débil para CR · **resumen**.
23. **Grossman y Fitzmaurice (2010).** «ToolClips». *CHI 2010*. https://dl.acm.org/doi/abs/10.1145/1753326.1753552 · Autodesk Research · la empresa vende ese software · laboratorio, N no verificado · software de diseño · débil para CR · **resumen**.
24. **Andersen y otros (2012).** «The impact of tutorials on games of varying complexity». *CHI 2012*. https://dl.acm.org/doi/abs/10.1145/2207676.2207687 · U. de Washington · ninguno obvio · 45.000 jugadores en línea, experimento · juegos · el principio aplica · **resumen**.
25. **Medhi, Patnaik, Brunskill, Gautama, Thies y Toyama (2011).** «Designing mobile interfaces for novice and low-literacy users». *ACM TOCHI* 18(1). https://dl.acm.org/doi/pdf/10.1145/1959022.1959024 · Microsoft Research India · ninguno obvio · 90 personas en 4 países (etnografía) + 70 en India · poca lectura; en CR casi todos leen · aplica a medias · **resumen**.
26. **Tetzlaff, Simonsmeier, Peters y Brod (2025).** «A cornerstone of adaptivity – A meta-analysis of the expertise reversal effect». *Learning and Instruction* 98. https://www.sciencedirect.com/science/article/pii/S0959475225000660 · Académicos (Alemania) · ninguno obvio · 60 experimentos, 5.924 personas · sobre todo estudiantes · principio general; no hay estudios de CR · **resumen**.
27. **Kalyuga, Ayres, Chandler y Sweller (2003).** «The expertise reversal effect». *Educational Psychologist* 38:23–31. https://www.tandfonline.com/doi/abs/10.1207/S15326985EP3801_4 · Académicos (Australia) · teoría propia · revisión · estudiantes · principio general · **resumen**.
28. **Fernandes, Lynch y Netemeyer (2014).** «Financial literacy, financial education, and downstream financial behaviors». *Management Science* 60(8):1861–1883. https://pubsonline.informs.org/doi/10.1287/mnsc.2013.1849 · Académicos · ninguno obvio; conclusión escéptica · metaanálisis, 201 estudios · sobre todo EE. UU. · **efectos más débiles en bajos ingresos**, lo que importa para CR · **resumen**.
29. **Kaiser, Lusardi, Menkhoff y Urban (2022).** «Financial education affects financial knowledge and downstream behaviors». *J. of Financial Economics* 145(2):255–272. https://ideas.repec.org/a/eee/jfinec/v145y2022i2p255-272.html · Académicos; Lusardi dirige un centro que promueve la educación financiera · interés en que funcione · 76 ensayos, más de 160.000 personas, varios países · incluye países de ingreso medio · **resumen**.
30. **Loewenstein, Sunstein y Golman (2014).** «Disclosure: Psychology changes everything». *Annual Review of Economics* 6:391–419. https://www.annualreviews.org/doi/abs/10.1146/annurev-economics-080213-041341 · Académicos · Sunstein trabajó en regulación de EE. UU. · revisión · EE. UU. · principio general · **resumen**.
31. **Mayer (2017)** «Using multimedia for e-learning», *J. of Computer Assisted Learning*, https://onlinelibrary.wiley.com/doi/abs/10.1111/jcal.12197, y **Mayer y Pilegard (2014)**, capítulo del *Cambridge Handbook of Multimedia Learning*. · Académico (UC Santa Bárbara) · teoría propia; cuenta sobre todo sus propios experimentos · estudiantes de EE. UU. · efectos que cambian de edición en edición (coherencia 0,70–0,97 según la fuente) · principio general · **resúmenes; cifras no verificadas en el texto**.
32. **Rühr, Berger y Hess (2021).** «The ambivalent effect of transparency on trust in robo-advisors». *PACIS 2021* (congreso). https://aisel.aisnet.org/pacis2021/149/ · LMU Múnich · ninguno obvio · experimento, N no verificado · inversionistas, Alemania · débil para CR · **resumen**.

### Reguladores, organismos y guías

33. **CFPB (2013).** «Testing “Know Before You Owe” mortgage forms». https://files.consumerfinance.gov/f/201311_cfpb_factsheet_kbyo_testing.pdf · Regulador de EE. UU. · le conviene mostrar que su formulario funciona; la prueba la hizo un contratista (Kleimann) · 92 personas en pruebas cualitativas, 858 en la cuantitativa, 20 ciudades · no revisado por pares · EE. UU. (creo que hubo versión en español; **no verificado**) · **hoja de datos, vía buscador**.
34. **CGAP (blog, s. f.).** «Making disclosure work for low-income financial consumers». https://www.cgap.org/blog/making-disclosure-work-for-low-income-financial-consumers · CGAP (Banco Mundial y donantes) · promueve protección al consumidor · 123 personas en grupos focales, Filipinas, con el banco central · cualitativo · bajos ingresos, fuera de EE. UU. · **resumen del buscador**.
35. **FCA, Occasional Paper 23 (2016).** «Full disclosure». https://www.fca.org.uk/publications/occasional-papers/occasional-paper-no-23-experimental-research-giving-information · Regulador del Reino Unido · publica también lo que no funcionó (punto a favor) · 8 experimentos (5 de campo) · Reino Unido · **solo el resumen; no pude abrir el PDF**.
36. **GOV.UK Design System, «Details».** https://design-system.service.gov.uk/components/details/ · Gobierno del Reino Unido · ninguno comercial · guía basada en su investigación, que no publica completa aquí · **solo opinión con respaldo parcial** · **resumen del buscador; el sitio estaba bloqueado**.
37. **OCF, SUGEF y CAF (2024).** «Encuesta de Capacidades Financieras de Costa Rica 2023». https://www.ocf.fi.cr/investigacion/encuesta-de-capacidades-financieras-de-costa-rica---2023 · Reguladores de CR y banco de desarrollo · promueven educación financiera · 1.170 personas mayores de 18, en persona, metodología OCDE · **es de Costa Rica** · **no leí el informe (bloqueado)**; el dato de 86 % sale de la prensa (Delfino, El Financiero) vía buscador: **no verificado**.

### Consultoras

38. **Nielsen (2006), NN/g.** «Progressive disclosure». https://www.nngroup.com/articles/progressive-disclosure/ · Consultora · vende cursos y consultoría · experiencia de pruebas, sin datos publicados en el artículo · anglosajón · **leído completo** (copia de R1).
39. **NN/g, «Mobile-app onboarding», «Instructional overlays», «Tooltip guidelines».** https://www.nngroup.com/articles/mobile-app-onboarding/ · ídem · pruebas propias («deck-of-cards tutorials didn't improve task performance») sin N en el texto · **leídos completos** (copias de R1).
40. **Pernice y Budiu (2016), NN/g.** «Hamburger menus and hidden navigation hurt UX metrics». https://www.nngroup.com/articles/hamburger-menus/ · ídem · 179 personas, 6 sitios, con una empresa de pruebas remotas · método publicado aparte · **resumen del buscador**.
41. **Baymard Institute.** «Mobile UX: Avoid subpages on product pages»; «Truncation design». https://baymard.com/blog/avoid-using-subpages · Consultora que vende su investigación · método no público · tiendas en línea · **solo opinión con respaldo propio** · **resumen del buscador**.

---

## 8. Lo que no pude verificar o sigue abierto

- **Casi ningún texto completo.** El proxy bloqueó ACM, arXiv, FCA, GOV.UK, ScienceDirect y las páginas de los autores. Todo lo marcado «resumen» puede tener matices que no vi. Los N de Carroll 1984, Findlater 2004, ToolClips y Rühr 2021 no los verifiqué.
- **El diseño exacto de Kizilcec** (qué mostraba cada nivel) sale de citas de terceros.
- **El dato de Costa Rica (86 %)** sale de la prensa, no del informe.
- **No encontré** ningún estudio revisado por pares sobre apps de deudas o presupuesto que mida cuánta explicación da confianza. Tampoco sobre «un número por pantalla» exacto, ni sobre acortar textos con el tiempo en apps de dinero.
- **No hay** estudios con personas mayores de Costa Rica o Centroamérica sobre esto.
- Mis cifras son de Chromium; en Safari los cortes de línea cambian unas décimas de pantalla, no el número de cifras.
- Mi clasificación de cifras tiene ruido pequeño (por ejemplo, «20.» de «Vence el 20.» cuenta como fecha, y «Deuda 4» como número grande). No cambia los órdenes de magnitud.

## 9. Archivos (en esta carpeta)

- `medir.py` → `cifras.json`, `medir.log`, `tabla_cifras.md`, `capturas/` (44), `errores-consola.json` (cero errores).
- `enlaces.py` → `enlaces.json`: tamaño, color y alto de cada puerta a una explicación.
- `terminos.py` → `terminos.json`: el recorrido de una persona nueva y dónde aparece cada palabra.
- `i18n_es.txt`: el diccionario `I18N.es` sin la línea de imágenes.

---

## Cómo llegué aquí

**Qué supuse.** Que «competir» se puede medir contando cifras a la vista y cuántas son grandes. Es una aproximación: no mide qué mira la gente. Supuse que los datos de la beta tester son ₡300,000 / ₡30,000 / ₡450,000 (los mismos que usó M2); Wilmer no dio los reales. Supuse que la regla de «22 px» separa bien un número principal de uno secundario.

**Qué pesé más.** El estudio de México y Perú (Giné 2017), porque es crédito, en español y con gente de ingresos medios y bajos. Después, los que miden comprensión con muchas personas (START, CFPB, McDonald). Pesé menos a NN/g y Baymard por ser consultoras, aunque NN/g es lo único que leí completo.

**Dónde tengo dudas.** En confianza. La evidencia de «ni poca ni mucha» viene de notas escolares, inversiones y chistes, no de una app de deudas gratis que no mueve plata. Puede que en Costa Rica la confianza dependa más de otras cosas (que no pida el banco, que sea tica) que de cuánto explica. Tampoco sé si la beta tester habría preferido más explicación: Leung sugiere que las personas mayores quieren instrucciones, pero ella dijo «mucho texto».

**Sesgos que pudieron influir.** El pedido ya venía con la idea de que menos es mejor, y la mayoría de lo que encontré lo apoya; busqué a propósito lo contrario (McDonald, GOV.UK, Leung, Kizilcec con mucha información) y lo puse al mismo nivel. Leer solo resúmenes favorece los resultados «limpios»: los resúmenes rara vez cuentan lo que no funcionó. Casi todo es anglosajón y de personas con estudios; lo marqué regla por regla, pero no lo puedo corregir con datos. Y conté cifras porque se pueden contar: eso puede hacer parecer más importante el número de cifras que el orden en que llegan, que la sesión de la beta tester sugiere que importó igual o más.
