# Ajustes · crítica: qué se pierde con A, B y C

2026-09-30 · sobre `1-propuesta.md`, `2-p-mayor.md` y `2-p-hija.md` · medido contra v7.50 · solo español · `presupuesto.html` fuera.
Mi única pregunta: **¿qué se pierde con cada variante?** Nada de esto toca el repo.

Lo que medí yo, aparte de lo que ya midieron el proponente y las dos personas: `f5-ajustes-critica/verificar.py`, `medidas.json` y `caps/` (430×932 y 320×568, día y noche, reloj fijo 2026-09-30, cero errores de consola en las 32 corridas).

---

## 0. En corto

| | A · misma hoja, ordenada | B · lo tuyo; respaldo y datos aparte | C · sin Ajustes; cada dato donde se ve |
|---|---|---|---|
| ¿Resuelve lo de la tester? | Casi no: al abrir se ve lo mismo que hoy | A medias: la hoja se entiende de un vistazo a 430; el idioma baja | Resuelve «hay mucho» y crea «no encuentro mis números» |
| Lo que más pierde | Nada grave. Sigue larga; «Datos de ejemplo» queda con un texto falso | «Idioma» bajo el pliegue a 320 | La tester tal como la deja la bienvenida **no tiene dónde cambiar el día de pago ni el ahorro** (medido) |
| Matemática (regla 10) | No cambia | No cambia | No cambia, si las hojas de un dato copian las tres reglas del «Guardar» de hoy |
| Regla 7 | 7 textos nuevos ES/EN | 4 + 1 cambio | 9 + 1 cambio + 1 que queda huérfano |
| Diseño | Fila roja: pide ok | Nada nuevo | Tres lugares de Hoy pasan a tocarse: pide ok y una señal visible |
| Spec | 6j (pantalla encendida), 6e8 G (texto de ejemplos) | 6j (dónde vive), texto del código | §1, 6e2, 6e3, 6e8 A, 6e8 B, 6e8 G, 6j |
| Riesgo | bajo | bajo | alto |

**Lo justo:** ninguna toca la matemática, ninguna cambia un token, y las tres dejan intactas la clave de rescate, el código de 10 y las confirmaciones. Lo que se pierde es de orden, de puertas y de textos que dejan de ser ciertos.

---

## 1. Primero: qué le pasó a la tester y qué puede arreglar Ajustes

De `00-sesion-beta-tester.md` salen dos cosas sobre Ajustes: «quedó muy confundida con todo lo que hay ahí» y que no sabía dónde cambiar el idioma (Wilmer le dijo que en el engranaje). Nada más. No hay palabra concreta.

Las dos personas simuladas dicen lo mismo, y con razón: **lo que la para en «Tus números» («Salario neto al mes», «Horas que trabajás al mes») no lo cambia ninguna variante**, porque ninguna toca esos campos. Eso es del frente de primer uso. Así que la pregunta justa para este frente es más chica: ¿al abrir el engranaje, entiende qué hay y encuentra el idioma y sus números?

- **A:** al abrir se ve exactamente lo mismo que hoy (medido: «Idioma» en y = 172 a 430 y 136 a 320, igual que hoy; a 320 al abrir siguen siendo 22 palabras). Ella no notaría el cambio. Lo que mejora está abajo, donde ella no llegó.
- **B:** a 430 la hoja cabe casi entera (948 px de hoja en 932 de pantalla): ve sus números, «Guardar», idioma, tema y dos filas. Es la única donde «todo lo que hay» se convierte en algo que se puede abarcar. El precio: «Idioma» pasa a y = 682 (430) y **708 a 320, bajo el pliegue de 568**. Con el teléfono en inglés, a 320 no lo ve al abrir.
- **C:** el engranaje se entiende entero (506 px de hoja; cabe a 320). Pero sus números ya no están ahí, y las puertas nuevas son un saludo y una línea gris. Ella no descubrió ni que la pantalla bajaba (sesión, punto 3).

Ojo con una cosa: las dos personas simuladas prefieren B y piden lo mismo (idioma arriba, rojo en «Borrar todo», «Apagado» fuera). Eso no es evidencia: son el mismo modelo que escribió la propuesta (r5). Lo tomo como dos lecturas razonables, no como dos votos.

---

## 2. Variante A · qué se pierde

**Comprensión (r4).** No esconde nada que casi todos necesiten: lo que va a «Más» (moneda, ejemplos, archivos, recorrido, borrar) se toca una vez o nunca. Pero tampoco gana: al abrir, la hoja es la misma; sigue midiendo 1,6 pantallas a 430 y 2,75 a 320, y a 320 no hay señal de que sigue. **Con el respaldo encendido, «Ver mi clave» queda a tres niveles** (Ajustes › Tu respaldo › Más del respaldo › Ver mi clave); r4 §4.2 (Nielsen 2006): más de dos niveles, la gente se pierde. Es la única variante que mete un tercer nivel, y justo en lo de seguridad.

**Dos «respaldo».** «Tu respaldo» arriba y «Respaldo en un archivo» abajo. Las dos personas se trabaron ahí, y yo también lo veo: para alguien que no sabe qué es un respaldo, dos títulos con la misma palabra son una pregunta sin respuesta. Hoy el problema no existe porque «Tus datos» no dice «respaldo» en el título.

**Un texto que deja de ser cierto.** `set_demo_hint_own` dice «antes tocá «Descargar respaldo», **más abajo**». En A, «Descargar respaldo» está en otra hoja (Más › Respaldo en un archivo). Lo halló la hija; lo confirmo en `generar.py`: la hoja `A/ejemplos.html` usa ese texto tal cual. Cambiar el texto es un cambio de spec (6e8 G, línea 368, lo cita literal).

**Otro texto que se cae:** la hoja «Respaldo en un archivo» de la maqueta siempre dice «Se guardan solo en este celular». Con el respaldo encendido, 6j manda decir «Además del respaldo automático, podés descargar un archivo…» (`data_hint_sync`). La maqueta no lo contempla; el código sí lo haría si se reusa `t(SY?'data_hint_sync':'data_hint')`. Es un detalle de maqueta, no de la variante.

**Confianza en el número.** No cambia nada que muestre un número.

**Matemática (regla 10).** No toca ningún cálculo. El bloque «Tus números» y su «Guardar» son los mismos (`settings-save`, línea 2050 sin WEBP): salario en 0 se rechaza, horas en 0 vuelven a 173, día de pago se acota a 1–31, solo se guarda lo que cambiaste (syn-06).

**Regla 7.** Siete textos nuevos, todos frases enteras; ninguno armado por pedazos. La fila «Moneda ›» con «₡» debajo es dato, no frase. Bien.

**Diseño.** Ningún token nuevo. La fila roja usa `--red` como color de texto (medido: #B3261E de día, #F08A82 de noche, fondo transparente). Es un uso nuevo del token dentro de Ajustes: **pide ok de Wilmer**. No medí el contraste de #F08A82 sobre la tarjeta de noche; como texto sobre fondo oscuro debería pasar, pero hay que medirlo antes de aprobarlo. Las filas con flecha dentro de Ajustes **ya existen hoy**: la lista de ejemplos usa `row-btn` con `›` (línea 1882). La propuesta dice que el patrón no está en Ajustes; sí está. Eso le quita peso a la aprobación de diseño de A, B y C.

**Spec.** Contradice 6j «Pantallas › Encendido» (línea 649–653): los cinco botones están listados; A deja dos y manda tres a «Más del respaldo». Cambia el título «Respaldo y otros teléfonos» → «Tu respaldo». Con el respaldo encendido, «Tengo un código o una clave» ya no está en Ajustes, así que `sy_pair_b` («…«Tengo un código o una clave» (en Ajustes)») queda falso. Y 6e8 G por lo del «más abajo».

**Estados raros (r6).** Sin deudas, todo pagado, 8 deudas, nombres largos, 2 años: Ajustes no cambia con nada de eso, y A tampoco. Sin pérdida.

**¿Resuelve o solo se ve más limpia?** Se ve más ordenada abajo, donde la tester no llegó. Al abrir es lo mismo. Para ella, A no resuelve; para la hija (que baja hasta «Día en que te pagan»), quita los ejemplos que la tientan y pone rojo lo peligroso, y eso sí vale.

**Riesgo: bajo.** Lo que se pierde es poco; lo que se gana también.

---

## 3. Variante B · qué se pierde

**Comprensión (r4).** Nada de lo que casi todos necesitan se esconde: nombre, plata, día de pago, idioma y tema quedan en la primera hoja. Las dos puertas dicen qué hay detrás («Moneda, ejemplos, archivos, borrar todo»), que es justo lo que r4 §164 pide de una puerta. Dos niveles como máximo (Ajustes › Tu respaldo › Ver mi clave). Es la variante que mejor cumple r4.

**Lo que sí pierde: «Idioma» bajo el pliegue a 320.** Medido: y = 708 con 568 de pantalla. A 430 se ve (682 de 932). La tester tiene un 17 Pro Max, así que a ella le cabe; pero la persona de la bienvenida en inglés con un teléfono chico no lo ve al abrir. Se arregla poniendo Idioma y Tema arriba, como hoy (la mayor lo pide; cuesta nada y no rompe la variante). **Recomiendo ese cambio como condición de B.**

**«Apagado».** Las dos personas lo leen como falla. Yo agrego otra razón: el spec (6j, «Recomendación» y «Pendientes») dice **no ofrecer «Conectar otro teléfono» a la beta** hasta cerrar los paquetes 3–4. Una fila que dice «Apagado» invita a encender. Poner el estado del respaldo en la primera hoja le da al respaldo más presencia de la que tiene hoy, en la dirección contraria a esa cautela. Opción sin estado: «Tu respaldo ›» a secas, y el estado adentro.

**«Datos».** La hija entraría ahí a buscar dónde poner las minicuotas. Es plausible: en la app «datos» es lo que uno anota. Y el subtítulo «…borrar todo» asusta a la mayor. Palabras, no estructura; se cambian sin tocar la variante.

**La hoja «Datos» no mejora nada por dentro.** Es el Ajustes viejo recortado: 181 palabras, 16 botones del mismo celeste, «Borrar todo» pegado a «Ver el recorrido otra vez» y del mismo color. Lo que se gana es que nadie llega ahí sin querer. Si se toma el rojo de A para «Borrar todo», la hoja queda aceptable; si no, el peligro sigue igual que hoy, solo que escondido.

**Un beneficio que la propuesta no dice:** hoy «Cambiar» en «Te llega al mes» y en «Ahorro» del recibo abre **toda** la hoja de Ajustes con el cursor en el campo (6e8 A, línea 318; la hija lo probó). Con B, esa misma acción abre una hoja de una pantalla. Sin código nuevo en el recibo, «Cambiar» deja de tirar a la persona a una hoja larga.

**Confianza en el número.** No cambia nada.

**Matemática (regla 10).** Igual que A: el mismo bloque y el mismo «Guardar». Sin cambio.

**Regla 7.** Cuatro textos nuevos y un cambio (`sy_pair_b` → «(en Ajustes › Tu respaldo)»). La fila «Tu respaldo — Respaldado hace un momento» reusa `sy_st_now`, que termina en punto; la maqueta lo muestra sin punto. O se acepta el punto o es una clave nueva; no se recorta la frase (regla 7). Probé el estado más largo en esa fila («No se pudo respaldar. Se intenta de nuevo solo.»): a 430 cabe en una línea, a 320 en dos, sin desborde (`caps/B-largo-*`). Sin pérdida.

**Diseño.** Ningún token nuevo, ningún uso nuevo de token. Filas con flecha: ya existen en Ajustes (arriba). Es la variante que menos pide.

**Spec.** 6j dice «En Ajustes, una sección nueva «Respaldo y otros teléfonos», antes de «Tus datos»» (línea 649): B la saca a una hoja hija con el título «Tu respaldo». El contenido de esa hoja es 6j tal cual, así que lo que cambia es **dónde** y **cómo se llama**. Más el texto del código. §1 («Ajustes: idioma, tema, tus números, respaldo. Nada más.») se cumple mejor que hoy.

**Estados raros (r6).** Ajustes no depende de deudas ni de tiempo; B tampoco. El estado de error del respaldo en la fila, ya medido, cabe. Sin pérdida.

**¿Resuelve o solo se ve más limpia?** Resuelve la parte de Ajustes que se puede resolver desde Ajustes: al abrir se entiende qué hay. Lo que no resuelve (los dos campos que no le calzan a quien no tiene salario) no es de este frente. Con Idioma arriba, no veo qué pierde frente a hoy.

**Riesgo: bajo.** La única pérdida real (idioma a 320) tiene arreglo de una línea.

---

## 4. Variante C · qué se pierde

**Lo más grave, medido: la tester tal como la deja la bienvenida se queda sin puerta para el día de pago y el ahorro.** El spec 6e (línea 103) dice que la bienvenida crea la persona con **gastos básicos 0**. Con gastos básicos en 0, en la app real:
- la tarjeta «Hasta que te paguen» no tiene recibo: dice «Agregá tus gastos básicos» y el botón abre «Tus gastos básicos» (`shUntil()` → `shEss()`, línea 1349). No existe `data-action="until"`, no existe «Ver de dónde sale ›» (medido en los 4 tamaños y temas: `ver: null`, `until: false`);
- el chanchito de Tu plata muestra «Agregar gastos básicos» en vez de la barra (línea 1410), así que tampoco hay «Cambiar» del ahorro por ahí.

En C, el día de pago y el ahorro solo se cambian desde el recibo o desde el chanchito. Para esa persona **no hay ninguna puerta**: el engranaje ya no los tiene, y el recibo no existe. Hoy sí puede: Ajustes › Tus números. Esto no es un caso raro: es el estado de cualquiera que entra por la bienvenida y todavía no anotó lo básico, o sea la tester el día de la prueba. El salario le queda por la línea gris de Hoy (existe: «₡250,000 · a ₡2,312 la hora», y = 575 a 430; a 320 queda en 602, bajo el pliegue de 568) y el nombre por «Hola, Ana». Con «todo pagado», la puerta del salario dice «₡0 · a ₡2,312 la hora» (medido): tocar un ₡0 para cambiar el salario no lo adivina nadie.

**Comprensión (r4).** Es el caso de libro de lo que r4 advierte: lo que casi todos necesitan alguna vez (sus números) pasa detrás de una puerta que **no se ve** (un saludo, una línea gris). r4 §164: la puerta tiene que verse y decir qué hay detrás. La propuesta lo reconoce («sin señal visible, es peor que hoy») y ofrece una fila en el engranaje que dice dónde están; las dos personas responden lo mismo: una instrucción no es una puerta. La hija lo dice mejor: que esa fila **abra** la hoja, no que mande a otra pantalla. Y si esa fila abre la hoja, C se parece mucho a B con hojas de un dato.

**Confianza en el número.** Un riesgo chico y uno mediano:
- chico: quien toca la línea gris sin querer y cambia el salario ve rodar las horas sin saber por qué. Hoy nadie cambia el salario por accidente;
- mediano: la fila «Te quedan hasta el 30 · Cambiar» del recibo. La hija lo leyó como «cambiar lo que me queda». Un «Cambiar» al lado de un monto que es un cálculo hace pensar que el cálculo se edita. Se arregla nombrando la fila por el día («Te pagan el 30 · Cambiar»), pero esa fila es la línea de total del recibo (`tot`) y cambiarle el nombre es otro texto más.

**Matemática (regla 10).** Ninguna hoja de C cambia un cálculo, **siempre que** cada hoja copie las reglas que hoy viven juntas en `settings-save`: salario en 0 no se acepta (6e5 B, línea 168), horas en 0 vuelven a 173, día de pago entre 1 y 31 redondeado (v7.50, R8-05), ahorro redondeado, y solo se guarda lo que cambiaste (syn-06). Son cuatro hojas nuevas con cuatro copias de esas reglas: más lugares donde equivocarse, y `campostest.py` y `v734test.py` habría que extenderlos. No es una pérdida de matemática; es riesgo de regresión que A y B no tienen.

**Regla 7.** Nueve textos nuevos, un cambio y `tour_btn` que queda huérfano en ES y EN (la paridad se mantiene porque la clave sigue en los dos, pero es texto muerto). «Cómo te llamo» aparece dos veces en su hoja (título y rótulo): no rompe la regla, pero repite.

**Diseño.** Sin tokens nuevos, pero **tres lugares de Hoy pasan a ser tocables** («Hola, Ana», la línea de la hora, la fila del día) y hay que señalarlos con algo que ya exista. La propuesta deja la señal a Wilmer. Sin señal, C es peor que hoy (lo dice el proponente). Con señal (subrayado punteado o pastilla «Cambiar»), Hoy gana tres elementos más en una pantalla donde r4 ya contó 11 cifras compitiendo y que la tester no supo que bajaba. Es un cambio de diseño de Hoy, no solo de Ajustes, y el frente «una cosa por pantalla» (f4) va en la dirección contraria: quitar cosas de Hoy, no agregar.

Además, en el engranaje de C el único botón grande es «Borrar todo y empezar de cero», celeste (`btn soft`, medido: mismo fondo y color que cualquier botón suave). Lo más visible de la hoja es lo más peligroso. A lo pone rojo; C no.

**Spec.** Es la que más contradice:
- §1, línea 16: «Ajustes (tuerca): idioma, tema, tus números, respaldo. Nada más.» C saca «tus números».
- 6e2, línea 113: el nombre «se cambia en Ajustes, en «Tus números», campo «Cómo te llamo»». C lo mueve a «Hola, Ana».
- 6e3, línea 130: cuando lo básico salió de Ajustes a una hoja corta, el spec dejó **«El mismo campo sigue en Ajustes»**. Ese es el patrón aprobado: hoja corta **y** el campo en Ajustes. C hace la hoja corta y quita el campo. Ojo: 6e3 es también el mejor argumento a favor de las hojas de un dato de C; Wilmer ya aprobó una.
- 6e8 A, línea 318: «Cambiar» del recibo abre Ajustes con el cursor en el campo; C cambia el destino.
- 6e8 B, líneas 340 y 381: «En Ajustes, «Ver el recorrido otra vez»». C lo quita.
- 6e8 G, línea 368: «antes tocá «Descargar respaldo», más abajo» queda falso (igual que en A).
- 6j, línea 649: la sección se va a una hoja hija (igual que B) y `sy_pair_b` cambia.

**Estados raros (r6).** Persona nueva con lo básico en 0: pierde dos puertas (arriba). Todo pagado: la puerta del salario dice ₡0. Sin deudas: la tarjeta de horas sigue y la línea también (medido con `S.debts=[]`). 8 deudas, nombres largos («Hola, María de los Ángeles Rodríguez» ocupa dos líneas de 34 px; como botón funciona), 2 años: sin pérdida en Ajustes.

**¿Resuelve o solo se ve más limpia?** El engranaje sí resuelve «todo lo que hay»: 25 palabras, cabe a 320. Pero mueve el problema de la tester a otro lado: de «no entiendo qué hay» a «no sé dónde están mis números». Para el perfil de la hija (toca lo que parece botón) el camino por el recibo funciona; para la mayor (no toca lo que no entiende, no supo que bajaba) no hay camino. Y para cualquiera con lo básico en 0, no hay camino para dos de los cinco números.

**Riesgo: alto.** No por la idea (las hojas de un dato son buenas y ya tienen precedente en 6e3), sino por quitar la puerta que sí se ve.

---

## 5. Lo que las tres comparten

- **`sy_pair_b` «(en Ajustes)»**: en B, C y A con respaldo encendido, «Tengo un código o una clave» queda una hoja adentro. Texto y spec 6j cambian. Cambio chico, pero es el texto que lee la persona del **otro** teléfono, que quizá tiene otra versión de la app: «(en Ajustes › Tu respaldo)» vale para las dos.
- **Las maquetas dibujan la llave en SVG (`key.svg`).** Es una ilustración hecha en código, regla 8. En la app iría `art('key')`, el arte aprobado de v7.7. Solo afecta a las maquetas, pero que quede dicho para que nadie lo copie al código.
- **«Tema» está dos veces** (Ajustes y el sol de la cabecera). Ninguna variante lo decide; la propuesta lo deja en la sección 7. Quitarlo de Ajustes ahorra 4 palabras y una fila; quitarlo de la cabecera rompe algo aprobado (v7.7). Si se quita, de Ajustes.
- **Nada baja el total de palabras.** A: 321, B: 302, C: 274 sumando hojas. Lo que baja es lo que hay que leer para lo de siempre. La propuesta lo dice claro; lo repito porque «mucho menos texto» es lo que pidió Wilmer y este frente no lo da. Lo que lo daría es la sección 7 de la propuesta (acortar `sy_off_hint` 47 → 30, `set_demo_hint_own` 30 → 14, «CSV» fuera), que sirve para cualquiera de las tres y es lo único que sí quita palabras.
- **Los datos de ejemplo bajo una fila.** Wilmer los usa en demos. En A y B quedan a dos toques, y en C también. No lo veo como pérdida: la demo la maneja él.

---

## 6. Si tuviera que quedarme con lo que menos pierde

**B, con tres condiciones que no cambian la variante:**
1. Idioma y Tema arriba, como hoy (arregla lo de 320 y a la tester le calza: fue lo primero que buscó).
2. La fila del respaldo sin estado en la primera hoja («Tu respaldo ›» a secas), mientras 6j diga que no se ofrece a la beta.
3. «Borrar todo» en rojo dentro de la hoja hija, tomado de A (pide ok de diseño; es el único uso nuevo de un token en todo el frente).

Y de C, solo lo que ya tiene precedente aprobado (6e3): que «Cambiar» del recibo y del chanchito abra una hoja de un dato **sin** quitar el campo de Ajustes. Con eso las puertas que se ven siguen ahí y las que ya existen dejan de tirar a la hoja larga.

Lo que este frente no arregla y hay que decir en voz alta: «Salario neto al mes» y «Horas que trabajás al mes» para quien vive de una renta. Es de primer uso, pero Ajustes es donde lo vuelve a ver cada vez.

---

## 7. Tabla de pérdidas

| Qué se pierde | A | B | C |
|---|---|---|---|
| Al abrir, se ve algo distinto de hoy | no (0) | sí, a 430 | sí |
| Idioma visible al abrir a 320 | sí | **no** (y = 708) | sí |
| Puerta a salario/horas/día/ahorro que se ve | sí | sí | **no** (saludo y línea gris) |
| Día de pago y ahorro con lo básico en 0 | sí | sí | **sin puerta** (medido) |
| Niveles hasta «Ver mi clave» | **3** (encendido) | 2 | 2 |
| Textos que dejan de ser ciertos | `set_demo_hint_own`, `sy_pair_b` (encendido) | `sy_pair_b` | `set_demo_hint_own`, `sy_pair_b` |
| Matemática | igual | igual | igual si se copian 5 reglas en 4 hojas |
| Tokens nuevos | 0 (uso nuevo de `--red`) | 0 | 0 (tres toques nuevos en Hoy) |
| Pantallas de 6j que cambian | encendido (5 → 2 + hoja) | ninguna (se mueve) | ninguna (se mueve) |
| Secciones del spec que contradice | 6j, 6e8 G | 6j (lugar) | §1, 6e2, 6e3, 6e8 A, 6e8 B, 6e8 G, 6j |
| Estados raros de r6 | sin pérdida | sin pérdida | persona nueva y todo pagado |
| Riesgo | bajo | bajo | alto |

---

## Cómo llegué aquí

- **Supuse** que «confundida con todo lo que hay» es sobre cantidad y mezcla al abrir, y que lo que se toca cada tanto (idioma, números) pesa más que lo que se toca una vez. Por eso B gana aunque A cambie menos y C sea la más limpia.
- **Pesé más** lo medido en la app real que lo que dicen las maquetas: la persona nueva con lo básico en 0 sale del spec 6e (línea 103) y la medí con Playwright; es el hallazgo que más me cambió la lectura de C. Ninguna de las dos personas lo vio porque las dos cargaron datos con lo básico ya puesto.
- **Corregí a la propuesta en una cosa:** dice que las filas con flecha no existen en Ajustes; sí existen (la lista de ejemplos, `row-btn` con `›`). Eso hace más barata la aprobación de diseño de las tres.
- **Dudas:** no medí el contraste de `--red` de noche como texto; no probé C con una señal visible (subrayado o pastilla), que es lo que decidiría si sus puertas se descubren; y no sé cuánta gente entra por la bienvenida y tarda en anotar lo básico, que es lo que define cuánto pesa el hallazgo de C. Todo en Chromium con otra letra que el iPhone.
- **Sesgos:** soy el mismo modelo que escribió la propuesta, las dos personas y los textos de hoy. Me atrae C por limpia y me forcé a buscarle una pérdida medible, y la encontré; puede que la esté pesando de más porque la encontré yo. También tiendo a defender los textos existentes: por eso separé «qué se pierde» (este informe) de «qué se acorta» (sección 7 de la propuesta), que es lo que de verdad quita palabras.
