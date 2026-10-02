# Recorrido guiado: revisión del borrador y versión corregida (ítem 21)

**Veredicto.** El diseño del borrador está bien: 4 tarjetas en Hoy una sola vez, y después 2 consejos la primera vez que abrís cada pestaña. Corregí seis cosas:

1. **El arreglo de la ilustración ya está hecho, pero sin commit.** La causa que da el borrador es correcta para la última versión subida (v7.28). Pero la copia de trabajo de v7.29 ya trae ese arreglo y una prueba que lo revisa. No es un pendiente nuevo: hay que terminar esa tanda.
2. **La tarjeta tapa las pestañas en todos los tamaños**, no solo a 1280 px. Lo medí.
3. **Había una contradicción.** La tarjeta 4 seguía directo a Deudas: eran 6 tarjetas seguidas, contra la regla de «máximo 4».
4. **Fuentes marcadas «leída completa» que no se pudieron abrir.** Hoy el proxy bloquea NN/g, Chameleon y Teletica. De Apple sí leí el texto completo.
5. **La emisora de radio de la niña Pochita no está confirmada.** La saqué.
6. **Textos corregidos:** el inglés de «Deshacer el último pago» y una frase hecha en inglés. La lista de pruebas que hay que cambiar estaba incompleta.

No toqué el repo. Las capturas y el script de medición están en `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/r729/`: `m.py`, `head_1280.png`, `wt_1280.png` y las de 390 px.

---

## La niña Pochita
- **Quién fue:** Petra (Gracia) Arrieta Ramírez, de Pacayas de Alvarado, Cartago (1923–2016). A mediados de los 40 hizo el programa de radio «La hora de la niña Pochita». Hacía de maestra que enseñaba inglés a gente que se iba para Estados Unidos.
- **No era una clase de verdad:** según Teletica era un programa de humor, pero mucha gente creía que eran clases.
- **Emisora:** no la pude confirmar. El borrador decía «Radio América Latina». Lo que encontré dice que ella fue locutora de Radio City, pero no dice que el programa saliera ahí. Por eso no pongo emisora.
- **Qué quiere decir la frase:** en Costa Rica a la maestra de escuela se le dice «la niña». Lo entiendo como «explicalo como una maestra paciente a alguien que no sabe nada».
- **Duda:** no encontré el dicho documentado. Busqué «como la niña Pochita» y solo salieron notas sobre ella. Hay que preguntarle a Wilmer, aunque las dos lecturas llevan al mismo diseño.

## El error de la ilustración gigante (lo medí yo)
Medí en Chromium, con datos de ejemplo y el recorrido abierto.

| Versión | Pantalla | Ilustración | Tarjeta (y, alto) | Pestañas (y) |
|---|---|---|---|---|
| v7.28 subida | 1280 px | 1200×900, empieza en x=811 | 555, 231 | 722 |
| v7.28 subida | 390 px | 1200×900, empieza en x=287, sale de pantalla | 529, 257 | 722 |
| copia de trabajo | 1280 y 390 px | 72×54 | igual | 722 |

- **Causa (v7.28):** el CSS solo le daba tamaño a `.tour .tour-art svg`. Pero `art()` (línea 356) devuelve un `<img>` webp, y ese `<img>` quedaba sin tamaño.
- **Arreglo:** la copia de trabajo ya tiene `.tour .tour-art svg,.tour .tour-art img{width:100%;height:100%;object-fit:contain;display:block}` en la línea 135. También tiene la prueba `tour_art_small` en `pruebas/v729test.py`. Todo eso está sin commit.
- **Las pestañas:** la tarjeta va de y=529–555 hasta y=786, y las pestañas empiezan en y=722. Las tapa a 390 px y a 1280 px. El spec 6e7 B1 ya lo anotaba.
- **Lo que propongo:** quitar la ilustración de las tarjetas del recorrido. Es una cosa menos en pantalla. Decide Wilmer.
- **El aviso de logro:** el borrador dice que «Logro nuevo: Tu plan armado» tapa lo iluminado. No lo volví a ver con mis ojos. Lo que sí vi en el código: durante el recorrido los avisos se pasan arriba (`.touring .toast`, línea 137). Coincide con lo que dice el borrador.
- **Accesibilidad:** la tarjeta de hoy no tiene `role="dialog"`. Las hojas sí lo tienen.

---

## (a) Diseño recomendado
Es la opción 2 del spec 6e7 B1, con dos cambios: 4 tarjetas en Hoy en vez de 3, y 2 consejos por pestaña.

**Cuándo sale**
- **Hoy:** sale sola una vez, 0,6 s después de «Entrar» o «Ver con datos de ejemplo». Hoy arranca en el acto (líneas 1225 y 1733). Se sigue guardando en `S.toured`.
- **Avisos de logros:** esperan a que termine el recorrido.
- **Las otras pestañas:** cada una muestra sus consejos la primera vez que la abrís, uno a la vez. No vuelven a salir.

**Cómo se ve**
- El fondo se oscurece un poco. Solo queda iluminado lo que dice el texto, con un contorno.
- La tarjeta va al lado contrario de lo iluminado y nunca tapa las pestañas.
- Lleva el contador «1 de 4», «Saltar» y «Siguiente» («Listo» en la última).
- Su estilo se distingue de las tarjetas de la app, para que nadie la toque creyendo que es parte de la pantalla.

**Hoy (4 tarjetas)**

| # | Se ilumina | ES | EN |
|---|---|---|---|
| 1 | `#hoursCard` | **Tu deuda, en horas.** Es lo que debés, contado en horas de tu trabajo. Cada pago trae horas de vuelta a casa. | **Your debt, in hours.** It is what you owe, counted in hours of your work. Each payment brings hours back home. |
| 2 | solo el botón «Ya pagué» | **Cuando pagués, tocá aquí.** ¿Hiciste el pago en el banco? Tocá «Ya pagué». Así baja tu deuda aquí. | **When you pay, tap here.** Made the payment at the bank? Tap “I paid”. That lowers your debt here. |
| 3 | `#untilCard` | **Hasta que te paguen.** Es un cálculo: lo que te queda de tu pago del mes. Tocalo para ver de dónde sale. | **Until payday.** It is an estimate: what is left of your monthly pay. Tap it to see where it comes from. |
| 3, si no hay gastos básicos | el botón «Agregar gastos básicos» | **Hasta que te paguen.** Anotá tus gastos básicos y te decimos cuánto te queda hasta el día de pago. | **Until payday.** Add your basic expenses and we tell you what you have left until payday. |
| 4 | la barra de pestañas, con «Deudas» marcada | **Tu plan está en Deudas.** Abajo están las 4 pantallas. En «Deudas» ves a cuál le toca primero y cuándo terminás. | **Your plan is in Debts.** The 4 screens are below. In “Debts” you see which debt goes first and when you finish. |

Cambio frente al borrador: la tarjeta 4 ya no manda a Deudas. «Listo» cierra el recorrido y la persona queda en Hoy. Los consejos de Deudas salen cuando ella misma abra Deudas. Así nunca hay más de 4 tarjetas seguidas que la app impone. No pido tocar «Ya pagué» ni «La más cara primero»: con datos reales eso registra un pago o cambia el plan.

**Deudas (2 consejos)**

| Se ilumina | ES | EN |
|---|---|---|
| `#planCard` | **Tu plan.** Cuánto pagás al mes y el mes en que terminás, si seguís así. | **Your plan.** How much you pay each month and the month you finish, if you keep going. |
| la opción de orden elegida (con 2 o más deudas) | **A cuál le toca primero.** Todas reciben su mínimo. Lo demás de tu pago a deudas va a esta. Cuando termina, a la siguiente. | **Which one goes first.** Every debt gets its minimum. The rest of your debt payment goes to this one. When it is done, the next. |
| «¿Y si…?» (con 1 deuda) | **Probá sin miedo.** Mirá qué pasa si te sube el salario o tenés un gasto sorpresa. No se guarda nada. | **Try it.** See what happens with a raise or a surprise expense. Nothing is saved. |

Nota: para una sola deuda, el spec B1 proponía «Separá tus deudas». Ese texto no existe hoy en la app. Uso «¿Y si…?», que sí está en pantalla. Decide Wilmer.

**Ahorro (2 consejos)**

| Se ilumina | ES | EN |
|---|---|---|
| la tarjeta principal del ahorro con sus marcas (hoy no tiene `id`; hay que ponerle uno) | **Tu colchón para imprevistos.** Juntá lo básico de 1 mes, después de 2 y de 3. Poco a poco. | **Your cushion for surprises.** Save 1 month of basics, then 2, then 3. Little by little. |
| «Entradas y salidas» | **Cuando ahorrés o lo usés.** Abrí «Entradas y salidas» y anotalo. Usar el ahorro no es fallar: para eso está. | **When you save or use it.** Open “Money in and out” and add it. Using savings is not failing: that is what it is for. |

**Progreso (2 consejos)**

| Se ilumina | ES | EN |
|---|---|---|
| `#jarHero` | **Tu tarrito.** Se llena con las horas que traés de vuelta, hacia tu siguiente logro. Cada logro trae un sticker. | **Your jar.** It fills with the hours you bring back, toward your next milestone. Each milestone brings a sticker. |
| el botón «Deshacer el último pago» (en «Historial de pagos») | **Si te equivocaste.** Tocá «Deshacer el último pago». El saldo vuelve a como estaba. | **If you made a mistake.** Tap “Undo the last payment”. The balance goes back to how it was. |

Corregí el inglés: en la app el botón dice “Undo the last payment”, no “Undo last payment”. El texto del tarrito ahora coincide con lo que dice la app («hacia tu siguiente logro»).

**Cómo se vuelve a ver**
- Debajo de la línea de entrada de cada pestaña: «¿Cómo funciona esta pantalla?» / “How does this screen work?”
- En Ajustes: «Ver el recorrido otra vez» / “See the tour again”. Reemplaza «Ver el recorrido (3 pasos)».

**Saltar.** Cierra los consejos de esa pantalla y cuenta como vistos. Las otras pestañas igual muestran los suyos la primera vez. Decide Wilmer si «Saltar» apaga todo.

**Gesto de atrás.** Una sola entrada del historial por grupo de consejos. Atrás hace lo mismo que «Saltar». Hoy ya pasa así: `navLevels` suma 1 con `tourI>=0` y `navBackOne` llama a `endTour` (líneas 1397 y 1401). No hace falta un gesto propio.

---

## (b) Reglas
1. Una idea por tarjeta. El título lleva 5 palabras o menos y el texto 20 o menos, en ES y en EN.
2. Nunca más de 4 tarjetas seguidas que la app impone.
3. Se ilumina exactamente lo que dice el texto. Nunca se habla de algo que no está en pantalla.
4. Si los datos cambian la pantalla, cambia el texto: con 1 deuda, sin gastos básicos o sin pagos.
5. La tarjeta nunca tapa las pestañas ni lo iluminado. Se prueba a 320, 360 y 390 px y en pantalla ancha. Los avisos esperan a que termine.
6. Solo se pide tocar lo que no cambia datos reales.
7. Siempre se puede saltar y siempre se puede volver a ver.
8. Palabras:
   - «extra» solo en «Me cayó plata extra»;
   - nada de «lo que sobra»;
   - «pequeña», nunca «chiquita»;
   - voseo;
   - todo en el diccionario I18N, en ES y EN.
9. Funciona en claro y oscuro. Botones de 44 px, `role="dialog"`, el foco en la tarjeta y sin animación si la persona pidió movimiento reducido.
10. Primero se aprueba en el spec y después se programa. `hoytest`, `invariantes`, `v725test`, `v727test` y `v729test` revisan el recorrido y hay que cambiarlas. Las demás pruebas solo ponen `S.toured` y hay que revisarlas.

Aparte: en «¿Y si…?», los textos «Hago un pago extra» y «Pago extra, una sola vez» (`wi_extra`, `wi_extra_amt`) ya rompen la regla del «extra». Es otro cambio y Wilmer lo aprueba.

---

## (c) Qué medir con 5 personas
Cada persona usa su propio iPhone, en Safari y también con la app instalada. Se mira sin ayudar y sin dar pistas.

1. Si termina o salta el recorrido, y en qué tarjeta.
2. Si toca la tarjeta creyendo que es parte de la app.
3. Qué palabras no entiende. Se anotan tal cual.
4. Después del recorrido, estas tareas sin ayuda. De cada una se anota si lo logra, en cuántos segundos y qué tan fácil fue, del 1 al 7:
   - «Acabás de pagar la tarjeta. ¿Qué hacés aquí?»
   - «¿Qué quiere decir este número de horas?», en sus palabras.
   - «¿A cuál deuda le toca primero y por qué?»
   - «¿Esto que te queda es lo que tenés en el banco?» (la respuesta correcta es no).
   - «Usaste ₡20,000 del ahorro. Anotalo.»
   - «Te equivocaste en un pago. Deshacelo.»
   - «Volvé a ver la explicación de esta pantalla.»
5. Criterio: si 2 de 5 fallan la misma tarea, se cambia ese texto o ese lugar.
6. Con 5 personas se encuentran problemas, pero no se prueba que el recorrido funcione. Comparar con quien lo salta, con tan poca gente, solo sirve a ojo.

---

## Qué hacen otras apps
No abrí ninguna de estas apps. Todo sale de análisis de terceros y de resúmenes del buscador (lo que tenía el borrador; hoy no lo pude volver a verificar).
- **Hacer la primera acción:** en vez de un recorrido largo con marcas sobre la pantalla principal, estas apps hacen que la persona haga algo importante primero.
  - Duolingo: una lección antes de crear la cuenta.
  - Fintual: una simulación antes de abrir la cuenta.
  - Headspace: una primera sesión corta.
- **YNAB:** pasó a una lista de pasos a tu ritmo. Homecoming ya tiene eso: «Tus próximos pasos».
- **Nubank, Monzo y Revolut:** una acción por pantalla, lenguaje sencillo.
- **Cleo:** todo en chat. No lo pude leer.
- Los números de Duolingo que circulan («38 pantallas», «30–50 %») no se pueden verificar. No los uso.

## Fuentes
| Fuente | ¿La leí? | Evaluación |
|---|---|---|
| Apple, *Human Interface Guidelines: Onboarding*, actualizada el 10 de junio de 2024. https://developer.apple.com/design/human-interface-guidelines/onboarding | Sí, el texto completo (por la versión JSON de la página) | Dice tres cosas: enseñar haciendo («safely test an action»); consejos según la pantalla en vez de un solo recorrido; recorrido opcional, que no vuelve a salir pero queda en Ajustes o ayuda. Es una guía de diseño, sin datos. Respalda la opción 2. |
| Kendrick, NN/g, *Mobile Tutorials: Wasted Effort or Efficiency Boost?*, 2020. https://www.nngroup.com/articles/mobile-tutorials/ | No. Bloqueada; solo el resumen del buscador | El resumen confirma: 70 personas, 4 apps; con recorrido no les fue mejor (91 % contra 94 %) y las tareas les parecieron más difíciles (4,92 contra 5,49 de 7). Seria, pero chica y en inglés. |
| Laubheimer, NN/g, *Onboarding Tutorials vs. Contextual Help*, 2023. https://www.nngroup.com/articles/onboarding-tutorials/ | No. Bloqueada | No lo pude confirmar hoy. Por lo que se conoce de NN/g, recomienda ayuda en el momento en que se necesita. |
| Harley, NN/g, *Instructional Overlays and Coach Marks for Mobile Apps*, 2014. https://www.nngroup.com/articles/mobile-instructional-overlay/ | No. Bloqueada | Lo que dice el borrador (un consejo a la vez, que se distinga de la interfaz) no lo pude confirmar hoy. Es vieja. |
| Chameleon (vende recorridos), *What 550M data points say about your product tour*, 2025. https://www.chameleon.io/blog/mastering-product-tours | No. Bloqueada; solo el resumen del buscador | El resumen confirma 3 pasos: 72 %; 4 pasos: 74 %; 7 pasos: 16 %. No pude confirmar el 67 % contra 31 % (el recorrido que abre la persona contra el que sale solo). Es comercial, con programas de computadora para empresas y sin método publicado. Solo orienta. |
| Produktly, *Onboarding benchmarks* (dev.to) | No; solo el resumen de búsqueda del borrador | Mediana de terminados 29 %. Choca con Chameleon. Es comercial. |
| Teletica (2014 y la nota de su muerte); La Nación, Revista Dominical; Panorama Digital; Fotojuntin | No. Bloqueados; solo resúmenes del buscador | Medios ticos, confiables para saber quién fue ella. Ninguno documenta el dicho. |

## Cómo llegué aquí
- **Qué revisé en el código:**
  - la línea 135 (CSS de la tarjeta), la 356 (`art()`), las 1379–1386 (`TOUR`, `tourStep`, `endTour`) y las 1397–1401 (atrás);
  - los `id` de las tarjetas y los textos de los botones en ES y EN;
  - `git status`: `index.html` tiene cambios de v7.29 sin commit;
  - medí con Playwright las dos versiones, la subida (HEAD) y la copia de trabajo, a 1280 y 390 px.
- **Qué pesé más:** lo que medí yo y el texto de Apple, que es lo único externo que leí completo. Las otras fuentes las bajé a «solo el resumen», porque hoy el proxy las bloquea. No las puedo dar como leídas.
- **Qué supuse:**
  - que el arreglo del CSS en la copia de trabajo es de la tanda v7.29 que está en curso;
  - que el aviso de logro tapa lo iluminado, porque lo dice el borrador y el código lo hace creíble. No lo vi yo.
- **Dónde tengo dudas:**
  - el sentido exacto de «la niña Pochita» y la emisora del programa;
  - si 4 tarjetas en Hoy no son demasiadas: NN/g dice que un recorrido al entrar no ayuda, y aun así propongo uno corto;
  - cómo se ve el fondo oscurecido en el iPhone;
  - el inglés no lo revisó nadie nativo.
- **Qué sesgos pudieron influir:** casi todas las fuentes son de EE. UU. o del Reino Unido, con gente que ya usa apps de banco, y dos venden recorridos. Además partí de la recomendación que ya estaba en el spec: la corregí, pero no la puse a prueba desde cero.