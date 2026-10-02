# T2 · La hija de la tester (30 años): informe de uso del prototipo

Teléfono 390×844 a 2×, táctil, contexto en-US, reloj fijo jueves 15 de octubre de 2026, 10:00 (-06:00).
Prototipo: `.claude/worktrees/union/app/index.html` (file://). No miré el código ni el spec hasta terminar las tareas. Al final consulté solo la línea del spec 6l que describe las formas A a E del resalte.
Script: `pasos.py`, que reproduce lo que se corrió en vivo con `drv.py`. Log: `toques.log`. Capturas: `NN-*.png`.

**Mis números (inventados según el perfil):** me entran ₡650,000; debo ₡3,800,000 en total y pago ₡280,000 al mes.
En Armá tu plan anoté estas deudas:
- Tarjeta BAC: ₡1,200,000 al 36 %, mínimo ₡60,000, se paga el 15.
- Promerica: ₡650,000, tasa «No la sé», mínimo ₡35,000, se paga el 20.
- Credix minicuotas: ₡45,000 al mes durante 20 cuotas, se paga el 5.

En T7 sumé la Tele Gollo: ₡20,000 × 10 cuotas.

Total de toques: 113. Cuentan tocar, escribir en un campo y deslizar. De esos, 14 son deslizamientos de prueba durante la guía.

---

## Tarea por tarea

### T0 · Primer uso: lo logré
- **Toques:** 8 (0 perdidos).
- **Idioma:** salió en **español** aunque el teléfono estaba en inglés (`navigator.language` = en-US). A mí no me molesta porque soy tica. Arriba a la derecha estaba el botón **«English»** para cambiarlo y lo vi. Después de «Entrar» ese botón desaparece y el idioma queda solo en Ajustes.
- **El ingreso:** «¿Cuánto te llega al mes?», con la nota «Si te pagan por quincena, sumá las dos. Si cambia, poné lo de un mes flojo». Sí calza con mi vida: salario más chambitas. Puse ₡650,000.
- **El número:** **1,011 h**, «₡3,800,000, a ₡3,757 la hora de trabajo». Lo entendí a medias: sé que es mucho, pero no sé qué hacer con eso.
- **Lo que no leí:** «Arrancamos con un solo total y una tasa de 20 % al año…».
- **Lo que me extrañó:** no me preguntó el nombre en la bienvenida. Lo pregunta después, en una tarjeta de Hoy.
- **Cita:** «¿Mil horas? Qué horror… bueno, ¿y ahora qué hago? Toqué Entrar».

### T1 · El recorrido: a medias
- **Toques:** 3 (1 perdido), más 4 deslizamientos de prueba.
- Vi «Saltar» y «Siguiente» con claridad; Siguiente es el azul. Toqué Siguiente una vez.
- En el paso 2 toqué la pestaña **Deudas**: **no pasó nada**. La guía bloquea el toque y no hay ninguna señal de por qué. Toque perdido.
- En el paso 2 la pantalla queda bajada (scrollY 577): se ve «Ya pagué», pero arriba queda cortado el monto y a qué deuda va.
- Al final toqué **Saltar**.
- **Cita:** «Toqué Deudas y nada. Me aburrí y le di Saltar».

### T2 · Hoy, sin tocar nada: lo logré
- **Toques:** 0.
- Lo que me toca: **₡280,000, «Todas mis deudas», «Toca pagar el 15»**, o sea hoy.
- La pastilla **«Más abajo»** tapa justo «Toca pagar el 15». Sigue ahí después de 5 s y sale en todas las visitas a Hoy (capturas 13, 16 y 53).
- Por esa pastilla sí sé que la pantalla sigue hacia abajo.
- La tarjeta «¿Cómo te gustaría que te llame?» empuja el pago hasta la mitad de la pantalla.
- **Cita:** «Tengo que pagar 280 mil… ¿cuándo? Ese botoncito "Más abajo" me tapa la fecha».

### T3 · Anotar el pago con «Ya pagué»: lo logré
- **Toques:** 2.
- La hoja ya trae ₡280,000 puestos. Interés y pólizas vienen en 0.
- La fecha sale como **10/15/2026** (formato de EE. UU.) en medio de la app en español.
- Antes de anotar, dice «Bajan ₡280,000 de Todas mis deudas. Eso son 74 horas a casa».
- Toqué «Anotar el pago». La app me confirmó tres cosas:
  - la tarjeta cambia a **«Todo lo de este mes está pagado · ₡280,000 en total. Nada más que hacer hasta que te paguen el 30»**;
  - sale un aviso, **«Logro nuevo: Primer pago anotado»**, que se va solo;
  - las horas ruedan de 1,011 a 937.
- Otra vez «Más abajo» tapa «hasta que te paguen el 30».
- **Cita:** «"Nada más que hacer". Eso es lo que quiero oír».

### T4 · Anotar ₡50,000 de un trabajo extra: lo logré
- **Toques:** 3.
- Lo busqué primero en **Hoy**: «¿Te cayó plata extra?» está justo debajo del pago.
- La hoja dice **«Para un pago extra que ya hiciste»**. No calza con «te cayó plata»: a mí me cayó la plata, todavía no la había pagado. No lo leí y anoté igual.
- «¿A qué deuda fue?» ya viene escogida.
- Confirmación: el aviso «Logro nuevo: Primer pago extra» y las horas de 937 a 924.
- **Cita:** «Puse 50 mil y listo. No sé si eso era "lo pagué" o "lo tengo"».

### T5 · Armá tu plan: lo logré, pero me asustó
- **Toques:** 37 (2 perdidos, buscando con el dedo), más 2 deslizamientos de prueba durante el consejo.
- **Dónde lo busqué:** toqué la pestaña Deudas. Primero salió el consejo «Tu plan» (2 pasos). Después, arriba, estaba «Armá tu plan · Empezar».
- **Paso 1:** tres tipos («Tarjeta / Préstamo / Compra a cuotas»), con una explicación que no leí. Para la Promerica marqué «No la sé».
- **Paso 1, Credix:** la anoté como «Compra a cuotas» porque el texto nombra «Credix». Debajo dice «Si esta cuota ya viene dentro del pago mínimo de tu tarjeta, no la anotés aparte». Una persona real con Credix probablemente cae aquí y la cuenta dos veces.
- **Paso 1, cerrar:** con los campos llenos toqué «Ya anoté todas» en vez de «Guardar y agregar otra». Igual guardó la tercera deuda.
- **Paso 2:** «Tus pagos suman ₡140,000… ¿Cuánto más podés pagar…?». Puse 140,000 para llegar a mis 280 mil.
- **Paso 3 (ahorro):** lo pasé vacío.
- **Paso 4: qué me sugiere y por qué.** **«Te sugiero empezar por Promerica»**, porque «sin contar las compras a cuotas, es la más pequeña y también la que cobra más intereses. Se empieza por ella de cualquier forma».
- **Paso 4: cómo elegiría la otra.** En mi caso **no se puede**: los dos órdenes dan lo mismo, así que solo sale «Dale, por esa» y «¿Cuál me conviene?». Abrí esa hoja solo porque la tarea lo pedía; mi persona no la habría tocado. Ahí explica la más cara y la más pequeña, y cierra con «Con tus deudas, empieza por Promerica».
- **Paso 5, el susto:** **«Este mes pagás ₡420,000, porque ya anotaste pagos distintos a tu plan»**. La lista suma Credix 45,000 + BAC 60,000 + «Todas mis deudas, pagado el 15» 280,000 + Promerica 35,000.
  - Me pareció que tenía que pagar 140 mil más este mes, y con ₡650,000 de salario eso no me da.
  - Lo que de verdad pasó: el pago de prueba de 280 mil va contra una deuda que ya no existe y los mínimos se suman encima.
- **Después del plan:**
  - «Debés en total» baja a ₡2,750,000. Yo había dicho 3,8 millones.
  - Las horas bajan de 1,011 a **492**, porque las compras a cuotas ya no cuentan. Nadie me dijo por qué bajaron a la mitad.
  - Aparece el aviso «Tu plan está listo».
- **Cita:** «¿420 mil este mes? ¡Si ya pagué 280! Me dio un vuelco. Le di "Empezar mi plan" igual, porque era el único botón».

### T6 · ¿Qué es «cuota» y qué es «mínimo»?: a medias
- **Toques:** 4 (0 perdidos). Dos de ellos fueron solo para cerrar hojas.
- **Dónde dice la palabra:** «cuota» o «mínimo» aparece en letra pequeña bajo cada deuda, en la lista del mes y en «Tus deudas» («mínimo ₡60,000 · 36 %…», «₡45,000 al mes · faltan 20»). La hoja de la deuda dice «Cuota al mes».
- **Dónde lo explica:** solo dentro del formulario de Armá tu plan o de «Agregar una deuda»:
  - el texto de los tipos: «Tarjeta: el banco te pide un pago mínimo cada mes. Préstamo: pagás una cuota fija…»;
  - la ayuda bajo cada campo: «Lo menos que el banco te pide pagar este mes» y «La cuota que te cobran cada mes por esta compra».
- En la pantalla de Deudas no hay nada que lo explique. Esos textos los vi, pero mi persona los pasó sin leer.
- **Cita:** «Mínimo es lo menos que pide el banco, eso lo sé de por sí. Pero en la app no lo vi explicado donde estaba mirando».

### T7 · Anotar una compra a cuotas: lo logré
- **Toques:** 10 (0 perdidos).
- **Dónde:** en Deudas, bajé hasta **«+ Agregar una deuda»**.
- **Las tres cajas:** «¿Cuánto pagás al mes?», «¿Cuántas cuotas faltan, contando la de este mes?» y «¿Qué día te la cobran?». Las entendí.
  - El día **ya viene en 1** y no lo cambié.
  - Antes de guardar dice «Te faltan ₡200,000. Termina en julio de 2027». Eso me sirve.
  - El botón «Guardar» quedó medio cortado abajo y tuve que deslizar.
- **Dónde aparece después:**
  - En Deudas, bajo «Tus cuotas · ₡65,000 al mes».
  - En la lista del mes, que ahora suma ₡440,000.
  - En **Hoy, como «Tu próximo pago ₡20,000 · Tele Gollo · Toca pagar el 1»**. Hoy es 15, así que ese día ya pasó: ¿estoy atrasada? Además «Más abajo» vuelve a tapar «Toca pagar el 1».
  - «Lo de más» bajó en silencio de ₡140,000 a ₡120,000 para que el total siguiera en ₡280,000.
- **Cita:** «Fácil anotarla. Pero ahora la app me dice que pague la tele "el 1"… si ya es 15».

### T8 · Cambiar el día de pago y el idioma: lo logré
- **Toques:** 9 (2 perdidos).
- El primer toque al engranaje falló: había bajado la pantalla y **el encabezado se va con el scroll**. Tuve que subir.
- **Día de pago:** en Ajustes, «Día de pago», pasé de 30 a 15 y toqué «Guardar».
  - Al guardar desapareció la tarjeta «¿Cómo te gustaría que te llame?». Supongo que el nombre vacío contó como «Ahora no».
- **Idioma:** está arriba en Ajustes. «English» cambia todo al instante («Hi», «Your next payment», «I paid»). «Español» lo devuelve, y el día 15 se mantuvo.
- **Cita:** «El idioma, de una. El engranaje se me escondió».

### T9 · El dibujito de «Tu plata»: lo logré
- **Toques:** 5 (0 perdidos).
- **Qué es:** una **bolsita de plata con «¢»**. Se entiende como plata sin leer nada.
- **Al pasar a dólares** (Ajustes → Más → «$»): la bolsa ahora lleva **«$»** (captura 66).
- Todos los montos cambian de símbolo sin convertir: «$650,000», «a $3,757 la hora». La app avisa: «Solo cambia el símbolo. No se convierte nada».
- En Progreso sigue diciendo «Cada colón que baja tu saldo…».
- **Cita:** «Es una bolsita de plata. Con dólares cambia el signo, nada más».

### T10 · Progreso: lo logré
- **Toques:** 3 (0 perdidos).
- Al entrar salió el consejo «Tu tarrito», que tapa el número. Le di Saltar.
- **Horas de vuelta:** **87 h** («Faltan 86 h»).
- **Próximo sticker:** **«Un mes de trabajo» (No. 17), 87 de 173 h**.
- **Cuánto he pagado del total:** «Cuánto del camino llevás» dice **10 %**. La hoja dice «$330,000 pagados de $3,280,000».
- El álbum dice «7 de 26».
- **Cita:** «87 horas y 10 %. Poquito, pero algo».

### T11 · Deslizar durante la guía y el consejo; las cuatro formas de resaltar: lo logré
- **Toques:** 23 en la tarea, más los 6 deslizamientos hechos durante T1 y T5. Perdidos: 2 (otra vez el engranaje fuera de vista). Los 14 deslizamientos durante la guía no movieron nada.
- **Deslizar:** volví a ver el recorrido desde Ajustes → Más → «Ver el recorrido otra vez» y deslicé con el dedo (toques reales por CDP) en los 4 pasos de Hoy y en el consejo de Deudas.
  - **La pantalla no se mueve nada.** scrollY quedó igual antes y después de cada deslizamiento. Nada saltó, nada se movió raro, nada nuevo se tapó.
  - Raro, sí: en el **paso 3** sobra un gran espacio gris vacío abajo.
  - En el **paso 2** el monto del pago queda cortado arriba.
  - En el **paso 1**, la tarjeta resaltada muestra «492 h» en letra pequeña, menos llamativa que en la pantalla de verdad.
- **El pago al mes en el consejo «Tu plan»:** **₡280,000** (salía «$280,000» porque yo había cambiado la moneda). Debajo vienen «Tus pagos 160,000 · Lo de más 120,000 · Al mes, en total 280,000».
- **Las formas de resaltar:** la carpeta `scratchpad/proto/tour/resalte/` **no existía**, así que las puse con `localStorage` y recargando (captura 82). Estos toques no cuentan como de la persona.
  - **A**, raya azul debajo del monto: se ve clara.
  - **B**, franja albaricoque detrás: tenue en la captura y se va. Casi no la noté.
  - **C**, el monto crece 8 % una vez: **no lo alcancé a ver** en capturas a 0,2–3,5 s. Si la animación pasa tan rápido, una persona que no está mirando el número se la pierde.
  - **D**, etiqueta «Esto pagás al mes» bajo el monto: es la que entiendo sin pensar.
- **Mi elección:** la **D**, porque me dice qué es ese número en cuatro palabras, como una orden. La A queda de segunda: se ve, pero no dice nada. La B y la C no las noté.
- **Cita:** «Que me lo diga: "esto pagás al mes". La rayita no me dice nada».

---

## Lo mejor
- «Ya pagué» y «¿Te cayó plata extra?» están justo donde los busqué, en Hoy.
- «Todo lo de este mes está pagado · Nada más que hacer hasta que te paguen el 30» es exactamente la orden clara que esta persona quiere.
- Armá tu plan sugiere una sola deuda con un botón «Dale, por esa». No me hizo decidir.

## Lo peor
- El paso 5 de Armá tu plan dice «Este mes pagás ₡420,000». El pago de prueba de 280 mil se suma a los mínimos nuevos y asusta a alguien que ya está abrumada.
- La pastilla «Más abajo» tapa siempre la fecha del pago en Hoy.
- La tele recién anotada sale como próximo pago «el 1», cuando hoy es 15.

## Hallazgos para Wilmer (ordenados por gravedad)
1. **El paso 5 suma el pago anotado contra «Todas mis deudas»** a los mínimos nuevos: «Este mes pagás ₡420,000» (y luego ₡440,000 en Deudas), con un salario de ₡650,000. Pasa con el orden natural: pagar en Hoy y después armar el plan. Capturas 38, 39 y 43.
2. **«Más abajo» tapa la fecha y la deuda** en «Tu próximo pago», no se va sola y sale cada vez (capturas 13, 16, 53, 59).
3. **Una compra a cuotas con día ya pasado** («Toca pagar el 1» el día 15) pasa a ser el próximo pago en Hoy (captura 53). Además el campo del día viene en 1.
4. **Las horas bajan de 1,011 a 492** al armar el plan, porque las cuotas «no entran en estas horas», y no se dice en el momento. «Debés en total» pasa de 3,8 M a 2,75 M (captura 40).
5. **El encabezado no se queda fijo:** dos veces toqué el engranaje y no estaba (toques 74 y 92).
6. **Tocar una pestaña durante la guía no hace nada y no explica por qué.** En el paso 2 el monto queda cortado arriba.
7. **El primer uso sale en español aunque el teléfono esté en inglés.** El botón «English» solo está en la bienvenida.
8. **La fecha sale en formato de EE. UU.** (10/15/2026) dentro de la app en español.
9. **«¿Te cayó plata extra?» lleva a «un pago extra que ya hiciste»**: la pregunta y la hoja dicen cosas distintas.
10. **Al cambiar la moneda a $ los montos no se convierten** («$3,757 la hora») y queda «Cada colón…». Está avisado, pero queda raro.

## Cómo llegué aquí (fuera del personaje)
- **Lo que supuse yo, no la persona:**
  - Los números de su vida, el nombre de las deudas, y que la Credix va como «Compra a cuotas».
  - Que ante «¿Cuánto más podés pagar?» calcularía 140,000. Una persona real tal vez pone 280,000 y duplica.
  - Que leería la etiqueta D «sin leer». Cuatro palabras igual se leen, aunque se lean de pasada.
  - Que el susto del ₡420,000 la frenaría emocionalmente. Puede que ni lo lea.
- **Lo que yo vi y una persona real probablemente no:**
  - Los valores de scrollY, que el toque a la pestaña lo atrapa una capa de la guía, y que la animación C existe (lo saqué del spec).
  - Que el 8 % de la animación C se me pasó por cómo tomé las capturas, no por la app.
- **Lo que una persona real vería y yo no:**
  - El teclado del iPhone tapando campos y botones (Playwright no muestra teclado).
  - El gesto de atrás de Safari.
  - La lentitud de abrir 5 MB.
  - Lo que sienta con la cifra de 1,011 horas.
- **Artefactos del método:**
  - Los dos primeros deslizamientos (toques 11 y 12) usaron el mouse y seleccionaron texto (captura 10). No es culpa de la app.
  - Un clic fallido de Playwright desplazó la página detrás de una hoja (scrollY 1307 en T6).
  - Una subida que hice con `scrollTo` en T5 la conté como un deslizamiento.
- **Toques:** cuento cada campo escrito como un toque y cada deslizamiento como uno.
- **Skills:** no cargué ninguno. Ninguno de la lista aplica a una prueba de uso con Playwright y un informe en Markdown que pidió el orquestador.
