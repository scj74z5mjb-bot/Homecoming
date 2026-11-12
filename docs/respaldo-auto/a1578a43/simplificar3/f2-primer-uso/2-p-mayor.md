# Primer uso · lo que vio Doña (la persona mayor, haciendo de la beta tester)

2026-09-30. Soy un agente haciendo de la tester: mujer de más de 60, anteojos, iPhone 17 Pro Max con la app instalada, vivo de una renta, le debo ₡80,000 a doña Marta y le pago ₡20,000 al mes. Leo despacio, palabra por palabra. Si algo no lo entiendo, no lo toco: pregunto o me quedo quieta.

Miré las 28 maquetas de A, B y C (las 112 capturas, y las volví a abrir con Playwright a 430×932 y 320×568, día y noche) y volví a pasar por la app de hoy (v7.50) con mis números y con el teléfono en inglés, a los dos tamaños, día y noche. Mis capturas y medidas: `../p-mayor-primer-uso/` (`app/` es la app de hoy, `maquetas/` las maquetas, `medidas.json` lo que medí en cada una).

La palabra que manda es **intuitivo**: si sé qué tocar sin leer. Por eso primero cuento qué haría, y después qué entendí.

---

## 0. En corto

- **Prefiero C.** Es la única en la que, al llegar a Hoy, sé qué tocar: hay una tarjeta, un botón azul y un «Hoy no». A 430 cabe entera, no hay que bajar. Y el botón «¿Qué hago primero?» es justo la pregunta que yo tenía en la cabeza.
- **B es la mitad buena de C.** Las cuatro pantallas hasta las horas son las mismas y son las mejores que he visto: «¿De dónde te entra la plata?» → Alquileres → «Lo que te pagan de alquiler en un mes». Ahí no tuve que pensar. Pero después de «5 meses» me suelta en el mismo Hoy de siempre, con 174 palabras, y ahí vuelvo a estar perdida.
- **A me arregla los golpes** (idioma arriba, el recorrido ya no se cierra solo, «Más abajo»), pero me deja las mismas palabras que no entendí: «plan», «horas de tu trabajo», «tasa de 20 %», «Vence el 15».
- **Lo que le pido a C antes de creérmela:** que el primer paso no diga «Anotá una deuda» cuando yo ya dije cuánto debo (ver 4); que a 320 el botón «Guardar» del paso 2 se vea; y que Wilmer piense si «una deuda por día» le sirve a la hija de la tester, que tiene muchas cuotas y quiere verlas todas juntas.
- **Ninguna me quita lo de la letra.** En las tres, lo que explica va en gris de 15 px y las notas en 12–13. Yo eso no lo leo. B y C tienen menos de eso; A tiene igual que hoy.

---

## 1. La app de hoy, otra vez (para comparar)

Volví a hacer el camino con el teléfono en inglés. Lo que medí a 430×932:

- «Español | English» **sí se ve** sin bajar (termina en y = 723 de 932; instalada la app tiene menos alto, pero igual cabe). Y aun así no lo vi. Lo entiendo mirando la captura: es una barrita gris al final, después de tres botones grandes, y «Español» está en gris claro y sin negrita, como si fuera lo apagado. Yo miré la casa, las letras grandes y el botón azul. Lo de abajo no lo leí. **A 320×568 no se ve** (y = 698, la pantalla termina en 568). (`app/01-bienvenida-en-430-dia.png`, `app/01-bienvenida-en-320-dia.png`)
- Pregunta 3: «Tu salario neto: lo que te depositan después de las cargas sociales.» Yo no tengo salario ni me depositan. Me quedé. (`app/06-pregunta-3-430-dia.png`)
- Tus horas: 55 h, y debajo, en letra chiquita: «Arrancamos con un solo total y una tasa de 20 % al año. En Deudas podés separar cada deuda con su tasa real, y en Ajustes, tus gastos básicos.» Eso no lo leí. Y doña Marta no me cobra intereses.
- Recorrido: la tarjeta arriba (y = 8 a 239) y lo iluminado abajo (y = 324 a 518): 106 px entre «Saltar» y lo que ilumina; a 320 son 166. Debajo de la tarjeta se lee «Ya pagué», «Me cayó plata extra» y, más abajo, «Tus próximos pasos · 0 de 4 listos · 01 Armá tu plan». Yo me puse a leer eso. Toqué «Hoy» y el recorrido se fue (`tourHidden: true`, `S.toured: true`) y quedé en la misma pantalla. Es exacto lo que me pasó.
- Hoy mide 1,740 px a 430 (casi dos pantallas) y 2,104 a 320 (3,7). Nada dice que sigue.
- Ajustes: 294 palabras, 2,222 px de alto. Idioma, tema, «Tus números», «Salario neto al mes», «Horas que trabajás al mes · 173», «Gastos básicos», «Día en que te pagan», «Ahorro al mes», Moneda… Yo no sé para qué sirve la mitad, y «173» no sé de dónde salió. (No es de este frente; lo dejo anotado porque lo vi.)
- El ícono de «Tu plata»: lo volví a mirar y sigo viendo una campanita. (Tampoco es de este frente.)
- Detalle para Wilmer: el ejemplo «Dos caminos distintos» trae «Préstamo del celular», «Tarjeta» y «Préstamo personal». **El del préstamo familiar es «Tarjeta cara»**, no «Dos caminos distintos». Lo digo por si en la sesión se cargó uno y se recordó el otro.

---

## 2. Variante A · «Lo mismo, pero no se rompe»

**Qué creo que es.** La misma app que ya vi, con tres arreglos: el idioma arriba, el recorrido pegado a lo que enseña, y una pastilla que dice «Más abajo».

**Qué haría primero.**
- Con el teléfono en inglés: arriba a la derecha hay una pastilla que dice **«Español»**. Es la única palabra en mi idioma y está donde miro primero, al lado del solcito. Creo que la tocaría. No estoy segura: es pequeña y con borde fino, parece un rótulo. Pero es mucho mejor que la barrita de abajo. A 320 también se ve (aunque el nombre «homecoming» casi choca con el botón del sol: el encabezado queda apretado, `A/capturas/01b-…-320-dia.png`).
- Después: «Empezar». Está claro.

**Qué no entendí (palabras exactas).**
- Bienvenida: «Tu ritmo. Tu plan.» y «Un plan puede cambiar. Tu valor no.» — ¿cuál plan? Todavía no hay nada.
- «¿Cómo te gustaría que te llame?» — ¿quién me llama? Puse Rosa y seguí. «Saltar» ahora sí lo vi: es un botón grande celeste debajo de «Siguiente». Antes no lo vi porque estaba en otra parte.
- Paso 2: «¿Cuánto pagás al mes, en total, a tus deudas?» lo entiendo. Pero abajo: **«Tu plan empieza con este número.»** Otra vez «plan». Yo no pedí un plan; quiero saber cuánto me falta.
- Paso 3 (texto nuevo): «Lo que te entra en un mes normal: salario, pensión, **alquileres** o lo que sacás de tu negocio.» Ahí sí estoy yo. Esto sí lo arregla. «Si cambia, poné el de un mes flojo»: se entiende.
- Tus horas: «55 h». ¿55 horas de qué? La frase de abajo lo dice: «Rosa, tu saldo es información. No dice nada de tu valor. Cada pago que **registrés** trae horas de vuelta a casa.» «Saldo» y «registrés» son palabras de banco. Y la nota de la «tasa de 20 %» está en letra de 13 px: 36 de las 68 palabras de esta pantalla van en menos de 14 px (lo medí). Yo no la leo. Entonces nunca me entero de que la app se inventó un interés que doña Marta no me cobra.
- Recorrido, tarjeta 1: **«Es lo que debés, contado en horas de tu trabajo.»** Yo no trabajo. Con esa sola palabra ya no es para mí.
- Recorrido, tarjeta 4: «Tu plan está en Deudas. Abajo están las 4 pantallas.» ¿Cuáles cuatro? Veo cuatro dibujitos abajo; supongo que son esas.
- Hoy: **«Todas mis deudas · ₡20,000 · Vence el 15.»** ¿Quién dijo que vence el 15? Yo no puse ningún día. Le pago a doña Marta cuando me cae el alquiler. Y «Ya pagué» sale dos veces (arriba y abajo en «Pagos de este mes»). Y «Tus próximos pasos · 0 de 4 listos · 01 Armá tu plan · Anotá tus deudas una por una». Otra vez anotar. Ya anoté.

**Qué me sobra.** «TU COMPAÑERO FINANCIERO». «Un plan puede cambiar. Tu valor no.» El renglón de «No necesitás cuenta…» en letra chica. La nota de la tasa. El enlace «¿Cómo funciona esta pantalla?». La segunda lista de pagos.

**Dónde me trabo.**
- En el recorrido ahora la tarjeta está pegada a lo iluminado (10 px, lo medí en la maqueta; hoy son 106–166). Eso ayuda: veo la caja y la explicación juntas. Pero siguen siendo cuatro tarjetas y yo me canso en la segunda. Y a 430, entre la tarjeta y el borde, sigo leyendo atenuado «Tus próximos pasos · 0 de 4 listos · 01 Armá tu plan». Me voy a poner a leer eso otra vez.
- Si toco afuera y **no pasa nada** (D8), yo pienso que el teléfono se pegó. No sé que estoy «bloqueada»; solo sé que toqué y no respondió. Prefiero eso a que se cierre sin avisar, sí. Pero no me parece amable. Si la tarjeta se moviera un poquito o me señalara «Siguiente» cuando toco afuera, entendería.
- «Más abajo» en Hoy: sí, esto me lo hubiera ahorrado. Con eso sé que la pantalla sigue. Es lo mejor de A.
- Al final de A estoy en el mismo Hoy: 179 palabras, un botón azul que dice «Ya pagué» (y yo no he pagado nada), «Me cayó plata extra» (no me cayó), y una lista de cuatro pasos. ¿Qué hago? No sé. Probablemente cierro la app y le pregunto a Wilmer.

**Veredicto A.** Entendí a medias. Sé cómo pasar las pantallas (los botones están claros y a la vista), pero no sé qué hacer cuando llego. Me sirve como parche esta semana; no me sirve para quedarme sola con la app.

---

## 3. Variante B · «Primero las horas»

**Qué creo que es.** Una app que me va a decir cuántas horas debo, y me lo pide con dos números. Después me pregunta cuánto pago y me dice cuándo termino.

**Qué haría primero.**
- Bienvenida: dos renglones y «Empezar». No hay nada que leer de más. Tocaría «Empezar». «Ver un ejemplo» lo entiendo mejor que «Ver con datos de ejemplo», pero igual no lo tocaría: eso lo hizo Wilmer por mí.
- 1 de 3: «¿Cuánto debés en total? Más o menos está bien. Tarjetas, préstamos, cuotas, **lo que le debés a alguien**: todo junto.» «Lo que le debés a alguien» soy yo con doña Marta. Y «más o menos está bien» me quita el susto de poner mal el número. Pongo 80000.
- 2 de 3: **«¿De dónde te entra la plata?»** con cinco botones grandes: Salario, Pensión, **Alquileres**, Negocio o trabajo por día, De varias cosas. Toco Alquileres. **Aquí no tuve que leer nada más.** Esta es la pantalla más intuitiva de todo lo que vi. (Ojo: a 320 el quinto botón queda cortado y sale «Más abajo»; a 430 caben los cinco.)
- 3 de 3: «¿Cuánto te entra al mes? **Lo que te pagan de alquiler en un mes, todo junto.**» Habla de mí. Pongo 250000. Veo «No lo sé bien» abajo: yo sí lo sé, pero me gusta que esté; mi vecina no sabe cuánto le queda al mes.
  - Los rangos («Menos de ₡300 mil»…): yo estaría en «Menos de ₡300 mil» y la app tomaría ₡150 mil; con eso mis horas saldrían al doble (92 h en vez de 55). No es grave porque yo pongo el número. Pero el primer corte le queda grande a quien vive de poco (D7).
- Tus horas: «55 h · ₡80,000 · a ₡1,445 la hora · Tu saldo es información. No dice nada de tu valor.» 28 palabras. Se lee de un vistazo. Sigo sin saber bien qué son «horas de mi vida» si yo no trabajo por hora, pero el número es chiquito y no me asusta. «Seguir».
- «¿Cuánto pagás al mes a tus deudas? Todo junto, en un mes normal.» Pongo 20000.
- **«SI SEGUÍS PAGANDO ₡20,000 AL MES · 5 meses · Terminás en febrero de 2027.»** Esto sí lo entendí de una vez, y es lo que yo quería saber. Es lo mejor de B.

**Qué no entendí.**
- Bienvenida: **«¿Cuántas horas de tu vida debés?»** A mi edad, «horas de tu vida» suena a que me queda poco. Me dio cosa. Entiendo que engancha a alguien joven; a mí me suavizaría (D4: «Tu deuda, en horas de tu vida» me cae mejor, o mejor aún lo de C).
- «Con dos números te lo decimos. No hace falta cuenta: todo se queda en tu teléfono.» «Cuenta» lo leí como «hacer cuentas» y después como «cuenta de banco». Son dos cosas. Es un detalle, pero me hizo releer.
- Así terminás: **«Cada pago trae 14 horas de vuelta a casa.»** ¿A casa? Yo estoy en mi casa. Esa frase la app la repite mucho («Ya de vuelta en casa 0 h» en Hoy) y no la entiendo. Supongo que «casa» quiere decir «sin deudas».
- «Es un cálculo aproximado. Lo **afinás** en Deudas.» Letra de 13. No la leí.
- Hoy: igual que A, sin el enlace. «Hola» a secas (no me importa que no diga Rosa). Pero abajo: «Todas mis deudas · Vence el 15», «Tus próximos pasos · 0 de 4 listos · 01 Armá tu plan · Anotá tus deudas una por una». Después de que la app me trató tan bien en siete pantallas, me vuelve a hablar como antes.

**Qué me sobra.** Nada en el camino hasta «5 meses». En Hoy, todo lo de siempre.

**Dónde me trabo.**
- En Hoy. La propuesta lo dice honesta: «Hoy es otro frente». Pero yo no sé de frentes: yo llego a Hoy y otra vez hay «plan», «vence el 15», dos «Ya pagué» y una lista de cosas por hacer que no pedí. B me lleva bien hasta la puerta y me deja ahí.
- Si en «Cuánto pagás» no quiero poner nada y toco atrás, no sé qué pasa (la propuesta dice que «Entrar» funciona igual; en la maqueta no se ve).

**Veredicto B.** Entendí sí, hasta «5 meses». En Hoy, no sé qué hacer: lo mismo que en A. Si Wilmer no quiere tocar Hoy todavía, B es lo que yo probaría. Pero la sensación es de una app que empieza bien y después cambia de tono.

---

## 4. Variante C · «Guiada: hoy hacé esto»

**Qué creo que es.** Una app que me dice cada día una sola cosa que hacer, con un botón para hacerla y otro para no hacerla hoy.

**Qué haría primero.**
- Bienvenida: **«Salí de tus deudas, un paso a la vez. Te preguntamos dos cosas y te decimos qué hacer hoy.»** Esto lo entendí completo y me gustó: me dice qué va a pasar. «Empezar».
- Las tres preguntas son las de B (ver arriba). Igual de buenas.
- Tus horas: el botón dice **«¿Qué hago primero?»**. Es exactamente lo que yo tenía en la cabeza. Lo tocaría sin pensar.
- Hoy, paso 1: «Hola · Hoy es martes 30 de setiembre · **HOY HACÉ ESTO · Anotá una deuda** · Con una basta para empezar. Después seguimos con las otras. · [Anotar una deuda] [Hoy no]» y debajo mi caja de 55 h. **Cabe todo en la pantalla a 430**, sin bajar (lo medí: 932 px de página, 0 desplazamiento, 50 palabras a la vista). Un botón azul y uno claro. Sé qué tocar.
- «Hoy no» me da salida. Eso a mí me importa: no me siento obligada.
- Paso 2: «¿Cuánto podés pagar al mes? A todas tus deudas juntas, en un mes normal. Con eso armamos tu plan.» El campo está dentro de la misma tarjeta, con «Guardar» y «Hoy no». Aquí «plan» sí lo entiendo, porque viene después de mi número: plan = lo que van a hacer con mis ₡20,000.
- Deudas, primera vez: una tarjeta punteada arriba, «PRIMERA VEZ AQUÍ · Aquí ves a cuál pagar primero y cuándo terminás. Tocá una deuda para ver sus datos. · [Entendido]». Está en la página, no encima. No me tapa nada y no se va si toco otra cosa. Debajo: «TU PLAN · 5 meses · Pagás ₡20,000 al mes · terminás en febrero de 2027» y «Préstamo de doña Marta · ₡80,000 · 55 h». Esto lo entiendo todo.

**Qué no entendí.**
- **«Anotá una deuda»** justo después de que puse ₡80,000. Mi primera reacción: «¿otra vez? Ya lo puse». La propuesta dice que el paso abre Armá tu plan con el total ya puesto y con la frase «Debés ₡80,000 en total. Si es una sola deuda, ponele nombre y listo», pero **la tarjeta de Hoy no lo dice**. Si la tarjeta dijera algo como «¿A quién le debés los ₡80,000? Ponele nombre a tu deuda», yo sabría que no es repetir sino ponerle nombre. Es una frase; pero es la frase donde yo me trabo.
- «Con una basta para empezar. Después seguimos con las otras.» Yo tengo una sola. ¿Y las otras? Me quedo pensando si me falta algo. Para mí sobra la segunda frase; para la hija de la tester, con muchas cuotas, seguro no.
- «Hoy no»: ¿y mañana vuelve? ¿Y si quiero hacerlo hoy más tarde? No lo dice. Yo tocaría «Hoy no» con miedo de que desaparezca para siempre (como me pasó con el recorrido).
- La caja «TU DEUDA EN HORAS DE TU VIDA · 55 h · Ya de vuelta en casa 0 h». Lo de «de vuelta en casa» sigue sin entenderlo (igual que en B).

**Qué me sobra.** Casi nada. La fecha «Hoy es martes 30 de setiembre» la miro y sigo (aparte: el 30 de setiembre de 2026 es miércoles, no martes; la maqueta tiene ese detalle mal, la app lo pone bien).

**Dónde me trabo.**
- A **320×568**, en el paso 2 el campo se ve pero **«Guardar» y «Hoy no» quedan debajo del borde** (lo medí: los dos botones fuera de la vista; sale «Más abajo»). Con el teclado abierto es peor. En el Pro Max no pasa. Hay que acomodarlo para los teléfonos chicos: botones antes del texto de ayuda, o la ayuda más corta.
- Si toco «Hoy no» tres veces la propuesta manda el paso «al final de la lista». Yo no sé que hay una lista. Para mí sería mejor que la tarjeta dijera «Mañana te lo vuelvo a preguntar».
- Todo lo bueno de C depende de que «Anotar una deuda» abra un formulario que ya tenga mis ₡80,000 y no me pregunte nueve cajas (tipo, nombre, saldo, tasa, «¿Dónde la encuentro?», cuota, día, pólizas…). Si detrás del botón está el paso 1 de Armá tu plan tal como es hoy, C me lleva de la mano hasta la misma pared de «muchas cajas». La propuesta lo reconoce; yo lo subrayo porque es el paso que sí voy a tocar.
- Para la hija de la tester (muchas cuotas de tasa cero, quiere quitárselas de encima ya): una deuda hoy, la siguiente «día 2 o después del primer pago»… A ella eso le va a parecer lento. Ella ya hizo su bola de nieve en papel; quiere meterlas todas y ver el orden. C tendría que dejar «¿Tenés otra?» ahí mismo después de anotar la primera, sin esperar al día 2. Es una duda de ritmo, no del diseño.

**Veredicto C.** Entendí sí. Sé qué hacer: tocar el botón azul de la tarjeta. Es la única de las tres donde, si Wilmer no estuviera al lado, yo no me quedaría quieta.

---

## 5. Lo que las tres comparten (y yo también noté)

- **La píldora de idioma** arriba: bien. Es la única cosa en español en una pantalla en inglés, y está donde miro primero. No prometo que la toque, pero la veo.
- **«Más abajo»**: bien. Con eso sé que hay más. Ojo a que se vaya al primer movimiento y no vuelva: si me distraigo y regreso, ya no está.
- **La letra.** En las tres, lo que explica sigue en gris de 15 px y las notas en 12–13. Medí las maquetas a 430: bienvenida A, 13 de 54 palabras bajo 14 px; bienvenida B y C, **0**. Tus horas A, 36 de 68; B y C, 7 de 28. Hoy de A y B, 57 de 175; Hoy de C (paso 1), 10 de 50. B y C no arreglan la letra, pero tienen mucho menos texto chiquito, y eso yo lo siento.
- **El encabezado a 320**: el nombre «homecoming» casi toca el botón del sol y la píldora queda apretada. En el Pro Max no pasa.
- **«Vence el 15»** aparece en A y B sin que yo haya puesto ningún día. En C no, porque el día lo pongo yo al anotar la deuda.

---

## 6. Cuál prefiero y por qué

**C**, y en este orden de razones:

1. Es la única en la que llego a Hoy y sé qué tocar sin leer: una tarjeta, un botón azul, «Hoy no».
2. Trae las cuatro pantallas de B, que son las que por fin me hablan a mí («Alquileres», «lo que le debés a alguien», «más o menos está bien»).
3. El botón «¿Qué hago primero?» es mi pregunta con mis palabras.
4. No hay capa oscura ni «Saltar» lejos: nada que se cierre solo si toco una pestaña.

Lo que le cambiaría antes de probarla con gente:
- La tarjeta del paso 1: en vez de «Anotá una deuda», algo que diga que ya tienen mi número («¿A quién le debés los ₡80,000? Ponele nombre.»). Y detrás del botón, un formulario que no me pida nueve cosas.
- Que «Hoy no» diga que vuelve mañana.
- A 320, los botones del paso 2 a la vista.
- Para quien tiene varias deudas, ofrecer «¿Tenés otra?» enseguida, no al día 2.

Si Wilmer no quiere depender de Armá tu plan todavía: **B**, y aceptar que Hoy sigue siendo la pared. **A** solo como parche de esta semana; no me la quedaría.

Ninguna me sirve si detrás de «Anotar una deuda» está el paso 1 de hoy con sus nueve cajas y la palabra «tasa».

---

## 7. Las decisiones D1–D8, vistas por mí

| # | Lo que yo elegiría | Por qué |
|---|---|---|
| D1 | (b) siempre español, «English» a un toque | Es una app para aquí. Yo con el teléfono en inglés no leí ni la barrita ni sé si tocaría la píldora. |
| D2 | (b) o (c): el nombre fuera de la bienvenida | No me hizo falta que me dijera Rosa. Una pregunta menos. |
| D3 | «Ver un ejemplo» | Menos palabras. Igual no lo toco yo; lo toca quien me enseña. |
| D4 | El título de C, «Salí de tus deudas, un paso a la vez» | «¿Cuántas horas de tu vida debés?» a mi edad me dio cosa. Si tiene que ser B, la afirmación suave. |
| D5 | (c) en Hoy, como paso 2 | Primero quiero ver algo mío. En B, (b) también me funcionó: «5 meses» fue lo que más entendí. |
| D6 | «de tu vida» | «Horas de tu trabajo» me deja fuera. Es una palabra. |
| D7 | Bajar el primer corte | Con ₡250 mil quedo en «Menos de ₡300 mil» y la app supondría ₡150 mil: mis horas al doble. Quien vive de poco es justo quien más usaría los rangos. |
| D8 | Que tocar afuera no cierre, pero que la tarjeta responda (se mueva o señale «Siguiente») | Si toco y no pasa nada, creo que el teléfono se pegó. Mejor todavía: C, sin capa. |

---

## 8. Lo de la hija (minicuotas y tasa cero)

No es de este frente, pero lo vi desde el primer uso: si ella toca «Anotar una deuda» y el formulario le pide «Tasa de interés» a una compra a cuotas sin intereses, se traba en la segunda deuda. C es la variante que más le sirve a ella (le dicen qué hacer), y a la vez la que más rápido la lleva a esa pared. Va con la decisión de producto que ya está anotada en `00-sesion-beta-tester.md`.

---

## 9. Archivos

- Este informe: `f2-primer-uso/2-p-mayor.md`.
- `../p-mayor-primer-uso/capturar_app.py` → `app/` (la app de hoy, 13 pantallas × 430/320 × día/noche, con teléfono en inglés y mis números; también «Dos caminos distintos» y Ajustes).
- `../p-mayor-primer-uso/verificar_maquetas.py` → `maquetas/medidas.json` (por maqueta y tamaño: píldora visible, botones a la vista, «Más abajo», distancia tarjeta–iluminado, palabras por tamaño de letra) y capturas propias de las pantallas clave.
- Consola: 0 errores en la app y en las maquetas. El repo no se tocó. El servidor de las maquetas se apagó al terminar.

---

## Cómo llegué aquí

**Qué sale de la sesión real (lo que contó Wilmer):** que no vi el idioma; que «mínimos», «plan» y «qué monto poner» me confundieron; que no vi «Saltar»; que toqué Hoy y volví a la misma pantalla; que no sabía que la pantalla seguía hasta ver «próximos pasos» cortado; que había mucho texto y letra chiquita que competía; que Ajustes me abrumó; que el ícono de Tu plata parece campana; que vivo de una renta, debo poco y no tengo crédito. Todo eso lo usé tal cual, y lo volví a reproducir en la app con Playwright (idioma, recorrido, tocar Hoy, alto de Hoy).

**Qué es suposición mía:**
- Que tocaría la píldora «Español». En la sesión real no toqué nada que no entendiera; una píldora pequeña arriba puede correr la misma suerte que la barrita de abajo. Lo digo como «probable», no como hecho.
- Que «horas de tu vida» me daría cosa a mi edad. Es una lectura mía de cómo suena; la tester no dijo eso.
- Que doña Marta no me cobra intereses y que le pago cuando me cae el alquiler. La sesión solo dice «préstamo familiar» y «deuda pequeña». Lo inventé para tener con qué chocar contra «tasa de 20 %» y «Vence el 15».
- Que la hija querría meter todas las cuotas de una vez. Sale de que «ya hizo una bola de nieve por su cuenta»; el ritmo que le convenga no lo sabe nadie.
- Todo lo que dije sobre 320 px es para teléfonos que no son el mío: la tester tiene un Pro Max.

**Qué pesé más.** Si sé qué tocar sin leer (intuitivo) por encima de cuántas palabras hay. Por eso C gana aunque su Hoy dependa de otro frente, y por eso A pierde aunque sea la más segura de construir. Pesé lo medido (botones a la vista, píldora, distancia, letra por tamaño) por encima de mi gusto.

**Dónde tengo dudas.** No sé si a una persona mayor real «Hoy hacé esto» le parece ayuda o mando; a mí, haciendo de ella, me pareció ayuda, pero soy el mismo modelo que escribió la propuesta y eso me inclina a favor. No probé las maquetas en un iPhone ni con teclado. Las maquetas son estáticas: no pude tocar «Hoy no» ni «No lo sé bien» para ver qué pasa después; juzgué por lo que dice la propuesta.

**Sesgos posibles.** Soy un modelo, no la tester: leo rápido y entiendo «saldo» y «tasa»; tuve que frenarme a propósito en cada palabra. Es probable que haya sido más benévola con las palabras de banco de lo que sería ella. También tiendo a preferir lo más nuevo (C) porque se ve más limpio en captura; traté de compensarlo listando lo que C no resuelve y de qué depende.
