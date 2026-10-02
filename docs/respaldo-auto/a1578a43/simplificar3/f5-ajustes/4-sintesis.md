# Ajustes · el abanico para Wilmer

2026-09-30 · frente «Ajustes» de simplificar Homecoming · medido sobre v7.50 · solo español.
Nada de esto toca el repo. El spec va antes que el código y lo aprobás vos.

Lo que junto aquí: `1-propuesta.md` (tres variantes con maquetas), `2-p-mayor.md` (la tester de la beta, simulada desde la sesión real), `2-p-hija.md` (su hija, simulada), `3-critica.md` (qué se pierde con cada una). Miré las capturas que citan y verifiqué los textos y el contraste por mi cuenta (al final).

Carpeta: `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/simplificar3/f5-ajustes/`

---

## 0. Qué le pasó a la tester y qué puede arreglar este frente

De la sesión real salen dos cosas sobre Ajustes: «quedó muy confundida con todo lo que hay ahí» y no supo dónde cambiar el idioma. Nada más; no hay una palabra concreta que la trabara.

Lo que hay hoy, medido en su teléfono (430 px): 308 palabras, 24 botones del mismo celeste, 2,4 pantallas de alto. Al abrir se ven 66 palabras. En un teléfono de 320 px, al abrir solo se ve «Idioma» y «Tema» y la hoja mide 4,4 pantallas. El 74 % de las palabras es de cosas que se tocan una vez o nunca (ejemplos, respaldo, archivos). «Guardar» está a tres botones de «Borrar todo y empezar de cero», iguales.

**Lo que este frente NO arregla, y los cuatro informes coinciden:** «Salario neto al mes» y «Horas que trabajás al mes» dejan afuera a quien vive de una renta. Ninguna variante toca esos campos. Eso es del frente de primer uso; Ajustes es donde ella los vuelve a ver.

Mejor captura de hoy: `p-mayor-ajustes/real-ajustes-430-light-abre.png` (la app real al abrir) y `f5-ajustes/hoy/ejemplo-430-light-entera.png` (la hoja completa).

---

## 1. Variante A · «La misma hoja, ordenada, y lo raro bajo Más»

**Qué cambia.** Ajustes sigue siendo una sola hoja, pero en orden de uso: arriba idioma y tema, después tus números con «Guardar», después «Tu respaldo», y al final una lista corta llamada «Más» con filas y flecha (Moneda, Datos de ejemplo, Respaldo en un archivo, Ver el recorrido otra vez, y «Borrar todo» en rojo). Cada fila abre una hoja chica con lo mismo de hoy. Con el respaldo encendido, tres de los cinco botones se van a una hoja «Más del respaldo».

**Números.** 308 → 149 palabras en la hoja (124 con respaldo encendido); 24 → 13 botones; 2,4 → 1,6 pantallas a 430. Pero sumando las hojas hijas son 321 palabras: el total no baja, se reparte. Al abrir se ve exactamente lo mismo que hoy (medido: «Idioma» en la misma altura).

**Qué dijo la tester (la mayor).** «No noto que cambió nada.» Al abrir es igual que hoy; a 320 sigue viendo solo idioma y tema. La hoja sigue larga. Se traba en «dos respaldos» («Tu respaldo» arriba y «Respaldo en un archivo» abajo): no sabe cuál es cuál. «Tengo un código o una clave»: ¿qué código? Lo único que le ayudó de verdad: **«Borrar todo» en rojo y de último**, eso lo entiende sin leer. Su frase: «me ordena la despensa, pero sigo sin saber qué hay en los frascos». La pone segunda: B > A > C.

**Qué dijo la hija.** Sabría cambiar su día de pago (es lo mismo de hoy: bajar, campo, Guardar). Entiende «Más» con flechitas y el rojo. Se traba en los dos «respaldo». Encontró un texto que queda falso: dentro de «Datos de ejemplo» dice «antes tocá «Descargar respaldo», más abajo» y abajo ya no hay nada, está en otra hoja. Entendido a medias.

**Qué se pierde (crítico).** Poco y gana poco: al abrir es la misma hoja, y a 320 no hay señal de que sigue. Es la única variante que mete **tres niveles** para llegar a «Ver mi clave» (Ajustes › Tu respaldo › Más del respaldo), justo en lo de seguridad. Cambia la pantalla «encendido» del spec 6j (cinco botones pasan a dos más una hoja). Dos textos dejan de ser ciertos: el de ejemplos («más abajo») y el del código («en Ajustes»). Riesgo bajo.

**¿Mueve el diseño?** Sin tokens nuevos. Un uso nuevo del token `--red` como texto de una fila dentro de Ajustes: pide tu ok. Lo medí: 5,6:1 de noche (#F08A82 sobre la tarjeta #272E3D) y 6,2:1 de día; pasa el mínimo de 4,5, no llega a 7. Las filas con flecha dentro de Ajustes **ya existen** (la lista de ejemplos las usa hoy), así que eso no pide aprobación de diseño; la propuesta decía que no existían y el crítico lo corrigió.

**Esfuerzo.** Medio. El proponente estima 1 día de código, pero son 4 hojas hijas nuevas, 7 textos nuevos, y una pantalla de 6j que cambia.

**Mejor captura:** `f5-ajustes/A/ajustes-430-light-entera.png` (se ve el orden nuevo y la fila roja). Con respaldo encendido: `f5-ajustes/A/ajustes-on-430-light-entera.png`.

---

## 2. Variante B · «Ajustes solo con lo tuyo; el respaldo y los datos, aparte»

**Qué cambia.** Abrís el engranaje y lo primero es tu nombre y tus números, con un solo botón azul «Guardar». Debajo, idioma y tema. Al final, dos filas con flecha: «Tu respaldo» y «Datos». Todo lo del respaldo se va a su propia hoja (tal cual la describe el spec 6j, solo que sola), y moneda, ejemplos, archivos, recorrido y borrar todo se van a la hoja «Datos».

**Números.** 308 → 74 palabras en Ajustes; 24 → 8 botones; la hoja mide 1,02 pantallas a 430: cabe casi entera de un vistazo (la última fila queda justo bajo el borde). A 320 mide 1,8 y al abrir se ve nombre, salario y horas. Sumando las tres hojas: 302 palabras (tampoco baja el total).

**Qué dijo la tester.** «Es la primera vez que veo el final de Ajustes sin bajar.» Es la que prefiere, con condiciones: **«Idioma» arriba** (hoy es lo primero que busca; en B queda debajo de Guardar y a 320 no se ve al abrir); **que la fila del respaldo no diga «Apagado»** (le suena a falla, la llama a tocar y adentro está «servidor» y «llave»); **que «Datos» no diga «borrar todo»** en el subtítulo (parece que tocar la fila borra); y el rojo de A para «Borrar todo». Lo que sigue sin calzarle: salario y horas, ahora de entrada. Con esos cambios: «esta la entiendo sola».

**Qué dijo la hija.** «Abro y lo que vine a cambiar está ahí, con un solo botón azul. Es la única en la que no busco.» Entendido: sí. Sabría qué hacer: sí. Dos palabras la traban: **«Datos»** (para ella «datos» son sus deudas; entraría buscando dónde meter las minicuotas) y **«Apagado»**. La hoja «Datos» por dentro es el Ajustes viejo recortado (16 botones iguales, «Borrar todo» pegado a «Ver el recorrido»): no mejora, solo se aparta. Pide dos cosas de las otras: las hojitas de un dato de C para los «Cambiar» del recibo, y el rojo de A. B le sirve tal cual.

**Qué se pierde (crítico).** Es la que mejor cumple lo de no esconder lo que casi todos necesitan: nombre, plata, día de pago, idioma y tema quedan en la primera hoja, y las dos puertas dicen qué hay detrás. Dos niveles como máximo. La única pérdida real: **«Idioma» bajo el pliegue a 320** (medido: y = 708 con 568 de pantalla); a 430 sí se ve. Arreglo de una línea: idioma y tema arriba. Sobre «Apagado» agrega otra razón: el spec dice no ofrecer «Conectar otro teléfono» a la beta hasta cerrar los paquetes 3–4, y una fila que dice «Apagado» invita a encender. Un beneficio que la propuesta no dijo: hoy «Cambiar» en el recibo abre toda la hoja larga de Ajustes con el cursor en el campo; con B esa misma acción abre una hoja de una pantalla, sin código nuevo en el recibo. Riesgo bajo.

**¿Mueve el diseño?** No. Sin tokens nuevos, sin uso nuevo de tokens, las filas con flecha ya existen. Es la que menos pide. (Si le agregás el rojo de A, ese sí pide tu ok.)

**Esfuerzo.** Chico. 1 día según el proponente: dos hojas hijas, 4 textos nuevos y un cambio de texto. En el spec 6j solo cambia dónde vive la sección y cómo se llama.

**Mejor captura:** `f5-ajustes/B/ajustes-430-light-abre.png` (lo que se ve al abrir: cabe casi todo). La hoja escondida: `f5-ajustes/B/datos-430-light-entera.png`. El respaldo encendido: `f5-ajustes/B/respaldo-on-430-light-abre.png`.

---

## 3. Variante C · «Sin Ajustes: cada dato se cambia donde se ve»

**Qué cambia.** El engranaje queda chiquito: idioma, tema, «Tu respaldo ›», «Más ›» y «Borrar todo». Cabe entero hasta a 320. Tus números salen de ahí: el nombre se cambia tocando «Hola, Ana» en Hoy; salario y horas tocando la línea «a ₡5,202 la hora» debajo del número grande; día de pago y ahorro desde los «Cambiar» del recibo «Hasta que te paguen». Cada uno abre una hojita de un solo dato («Lo que vale tu hora», «Día en que te pagan», «Ahorro al mes», «Cómo te llamo»). «Ver el recorrido otra vez» se quita.

**Números.** 25 palabras y 8 botones en el engranaje (5 son idioma y tema); 0,5 pantallas a 430, 0,9 a 320. Sumando todo: 274 palabras, la que menos.

**Qué dijo la tester.** El engranaje sí lo entiende entero sin leer. Pero: **«¿Dónde están mis números?»** Quería cambiar 900000 por su renta y en el engranaje no hay dónde. Que una línea gris se toque no lo adivinaría nunca; tocar su propio nombre, tampoco. El otro camino, «Ver de dónde sale ›», lo midió en la app real: queda a 998 px en una pantalla de 932, **no se ve al abrir Hoy**; a 320 está dos pantallas abajo. Es justo la parte que no vio el día de la prueba. Y el único botón grande del engranaje es «Borrar todo», celeste, lo más llamativo. La fila que propone el proponente («Están en Hoy: tocá «Ver de dónde sale»») «no es una mitigación; es otra instrucción para leer». La pone de última.

**Qué dijo la hija.** Busca su día de pago: **no está**. Toca «Más ›» pensando que es «más ajustes»: tampoco. Lo único que parece botón es «Borrar todo». Lo que sí quiere de C: **las hojitas de un dato** («abrí, cambiá, listo»; hoy «Cambiar» la tira a la hoja larga). El camino por el recibo le funciona porque «Ver de dónde sale ›» es azul con flecha; el camino por «tocar la cifra» no existe para ella. Ojo con la fila del recibo «Te quedan hasta el 30 · Cambiar»: leyó que ese «Cambiar» cambia los ₡150,000, no el día. Sabría qué hacer: no, salvo que ya conozca el recibo.

**Qué se pierde (crítico).** Lo más grave, medido en la app real: **la persona que sale de la bienvenida tiene lo básico en 0**, y con lo básico en 0 no existe el recibo (la tarjeta dice «Agregá tus gastos básicos» y abre esa hoja) ni el «Cambiar» del ahorro en Tu plata. En C, para esa persona **no hay ninguna puerta** al día de pago ni al ahorro. Hoy sí: Ajustes › Tus números. Y no es un caso raro: es la tester el día de la prueba. Con todo pagado, la puerta del salario dice «₡0 · a ₡2,312 la hora»: tocar un ₡0 para cambiar el salario no lo adivina nadie. Además: cuatro hojas nuevas tienen que copiar las cinco reglas del «Guardar» de hoy (salario en 0 no se acepta, horas en 0 vuelven a 173, día entre 1 y 31, ahorro redondeado, solo se guarda lo que cambiaste): más lugares donde equivocarse, y hay que extender dos pruebas. Contradice siete partes del spec (§1 «Ajustes: idioma, tema, tus números, respaldo», 6e2, 6e3, 6e8 A, 6e8 B, 6e8 G, 6j). Riesgo alto.

**¿Mueve el diseño?** Sí, la que más: **tres lugares de Hoy pasan a tocarse** («Hola, Ana», la línea de la hora, la fila del día) y hay que señalarlos con algo visible. Sin señal, el proponente mismo dice que es peor que hoy. Con señal, Hoy gana tres cosas más en una pantalla que ya tiene 11 cifras compitiendo, y el frente «una cosa por pantalla» va en la dirección contraria. Sin tokens nuevos.

**Esfuerzo.** Grande. 3–4 días y pruebas nuevas.

**Mejor captura:** `f5-ajustes/C/engranaje-430-light-abre.png` (el engranaje entero) y `f5-ajustes/C/hoy-anotado-430.png` (dónde se tocaría cada cosa en Hoy; las marcas naranja son solo para explicar). La pérdida medida por el crítico: `f5-ajustes-critica/caps/hoy-nueva-430-light.png` (persona nueva: no hay «Ver de dónde sale») y `hoja-nueva-430-light.png` (lo que abre en su lugar).

---

## 4. Las tres, lado a lado

| | Hoy | A | B | C |
|---|---|---|---|---|
| Al abrir el engranaje se ve algo distinto | — | no | sí (430) | sí |
| Palabras al abrir, 430 / 320 | 66 / 22 | 67 / 22 | 67 / 55 | 25 / 25 (todo) |
| Botones en la primera hoja | 24 | 13 | 8 | 8 |
| Cabe sin bajar a 430 | no (2,4) | no (1,6) | casi (1,02) | sí (0,5) |
| Idioma visible al abrir a 320 | sí | sí | **no** | sí |
| Puerta a tus números que se ve | sí | sí | sí | **no** |
| Día de pago y ahorro con lo básico en 0 | sí | sí | sí | **sin puerta** |
| Toques para cambiar el salario | engranaje, bajar, campo, Guardar | igual | engranaje, campo, Guardar | Hoy › línea gris, campo, Guardar |
| Palabras en total, todas las hojas | 308 | 321 | 302 | 274 |
| Textos nuevos (ES y EN) | — | 7 | 4 + 1 cambio | 9 + 1 cambio + 1 huérfano |
| Textos que dejan de ser ciertos | — | ejemplos, código (encendido) | código | ejemplos, código |
| Pantallas del spec 6j que cambian | — | 1 (encendido) | 0 (se mueve) | 0 (se mueve) |
| Diseño que pide tu ok | — | fila roja | nada | tres toques nuevos en Hoy con señal |
| Esfuerzo | — | medio | chico | grande |
| Riesgo (crítico) | — | bajo | bajo | alto |
| Tester | 2.º | **1.º** | 3.º |
| Hija | «a medias» | **«me sirve tal cual»** | «no sabría qué hacer» |

Ninguna baja el total de palabras. Lo que baja es lo que hay que leer para lo de siempre. Lo que sí quita palabras es la sección 7 de la propuesta (acortar el aviso del respaldo 47 → 30, el de ejemplos 30 → 14, sacar «CSV»), y sirve con cualquiera de las tres. Es otra decisión tuya, aparte.

---

## 5. ¿Los dos perfiles prefieren cosas distintas?

**No: las dos eligen B.** Y por la misma razón: cada una entra a Ajustes a hacer una cosa (la mayor, el idioma; la hija, el día de pago) y B es la única donde lo que vienen a hacer está a la vista con un solo botón azul.

Donde sí se separan es en **qué le agregarían a B**:
- La mayor pide **idioma arriba** (a la hija no le importa: su teléfono está en español) y que se hable a quien no tiene salario.
- La hija pide **las hojitas de un dato de C** para los «Cambiar» del recibo (la mayor nunca llegó al recibo, así que ni las vio) y cambiar «Datos» por «Más».
- Las dos piden **el rojo de A** para «Borrar todo» y que **«Apagado»** no aparezca.

Y en C se separan de verdad: para la hija el camino por el recibo funciona (toca lo azul con flecha); para la mayor no existe (no supo ni que la pantalla bajaba). Por eso C es «capaz sí» para una y «no» para la otra.

**Una advertencia del crítico que comparto:** las dos personas son el mismo modelo que escribió la propuesta. Que coincidan es dos lecturas razonables, no dos votos. La única persona real dijo «confundida con todo lo que hay» y «no encontré el idioma». B responde a las dos frases; eso es lo que pesa.

---

## 6. Textos: verificados

Revisé que **cada texto propuesto exista completo en español** en las maquetas (`A/*.html`, `B/*.html`, `C/*.html`; saqué el texto visible con un script) y que **lo que se reusa exista tal cual en el diccionario** de `app/index.html` (sin abrir la línea del arte).

Textos nuevos, completos en español en las maquetas:
- **A:** «Tu respaldo» · «Más» · «Más del respaldo» · «Ver mi clave, sacar teléfonos, apagar, borrar la copia» · «Para probar la app con otros casos» · «Respaldo en un archivo» · «Descargar, exportar pagos, restaurar».
- **B:** «Tu respaldo» · «Apagado» · «Datos» · «Moneda, ejemplos, archivos, borrar todo». Cambio: el texto del código pasa a decir «(en Ajustes › Tu respaldo)».
- **C:** «Más» · «Moneda, datos de ejemplo, archivos» · «Tu respaldo» · «Apagado» · «Lo que vale tu hora» · «Con esto contamos tu deuda en horas.» · «Día del mes» · «Lo que apartás cada mes» · «Respaldo en un archivo». Se quita «Ver el recorrido otra vez» del engranaje (la clave sigue existiendo).
- Ninguno está armado por pedazos (regla 7). Todos necesitan su versión en inglés cuando se construyan.

Lo que se reusa y existe en español, una sola vez como valor: «Borrar todo y empezar de cero», «Ver mi clave de rescate», «Sacar a los otros teléfonos», «Apagar en este teléfono», «Borrar mi copia del servidor», «Descargar respaldo», «Restaurar un respaldo», «Conectar otro teléfono», «Activar respaldo automático», «Tengo un código o una clave», «Solo cambia el símbolo. No se convierte nada.», «Cómo te llamo», «Salario neto al mes», «Horas que trabajás al mes», «Gastos básicos al mes», «Día en que te pagan», «Ahorro al mes», «Tus números», «Datos de ejemplo», «Ver el recorrido otra vez», el aviso del salario y los avisos del respaldo y de ejemplos.

Dos textos de hoy **dejan de ser ciertos** según la variante:
- El aviso de ejemplos dice «antes tocá «Descargar respaldo», **más abajo**»: en A y C, «Descargar respaldo» queda en otra hoja. En B sigue más abajo, calza.
- El texto del código dice «Tengo un código o una clave» **(en Ajustes)**: en B, C y A con respaldo encendido, ese botón queda una hoja adentro. Es el texto que lee la persona del otro teléfono, que quizá tiene otra versión: «(en Ajustes › Tu respaldo)» vale para las dos.

Repeticiones que vi en las maquetas: «Moneda» dos veces en la hoja de moneda de A (título y rótulo); «Cómo te llamo» dos veces en la hoja del nombre de C. No rompen nada; se ven raras.

Solo maqueta, no código: las maquetas dibujan la llave de Ajustes en SVG (`key.svg`). Por la regla 8, en la app va el arte aprobado (el llavero con la bolsa). Que nadie lo copie.

---

## 7. Qué pide tu decisión

- **Cuál variante** (o ninguna).
- **Si B:** ¿idioma y tema arriba o abajo? ¿La fila del respaldo con o sin estado («Apagado»)? ¿La segunda fila se llama «Datos» o «Más», y con qué subtítulo?
- **Rojo para «Borrar todo»** (uso nuevo del token `--red` como texto de fila; contraste 5,6:1 noche, 6,2:1 día). Es el único cambio de diseño en A y B.
- **Hojitas de un dato desde «Cambiar»** (lo de C que las dos personas y el crítico rescatan), sin quitar el campo de Ajustes. Ya tiene precedente aprobado: 6e3 hizo eso con lo básico.
- **Acortar textos** (sección 7 de la propuesta): es lo único que de verdad quita palabras.
- Sigue tuyo y ya está en el spec: ofrecer o no «Conectar otro teléfono» a la beta; datos de ejemplo y restaurar con el respaldo encendido; «Tema» que está dos veces (Ajustes y el sol de la cabecera).

---

## 8. Mi recomendación (separada; podés ignorarla)

**B, con tres condiciones que no cambian la variante:**
1. Idioma y tema arriba, como hoy. Es lo primero que buscó la tester y arregla lo de 320.
2. La fila del respaldo sin estado: «Tu respaldo ›» a secas, el estado adentro. Mientras el spec diga que el respaldo no se ofrece a la beta, no hay que invitar a encenderlo.
3. «Borrar todo» en rojo y de último dentro de la hoja hija (el rojo de A). Pide tu ok de diseño; el contraste pasa.

Y una cuarta que es palabra, no estructura: la segunda fila como **«Más ›** — Moneda, ejemplos, archivos», sin «borrar todo» en el subtítulo. «Datos» le suena a deudas a la hija y «borrar todo» asusta a la mayor.

**Como segundo paso, aparte:** que «Cambiar» en el recibo y en el chanchito abra una hoja de un solo dato, **sin** quitar el campo de Ajustes. Es lo bueno de C sin su pérdida, y ya tiene precedente (6e3). No lo metería en el mismo commit que B.

**Por qué no A:** al abrir es igual que hoy; la tester no notaría nada. **Por qué no C:** deja sin puerta al día de pago y al ahorro a cualquiera que sale de la bienvenida sin anotar lo básico, y ese es el estado de la tester el día de la prueba. Es un dato medido, no una opinión.

**Confianza: media.** Alta en que B es la que menos pierde (está medido y los cuatro informes coinciden). Media en que resuelve lo de la tester, porque nadie real vio ninguna maqueta y las dos personas son el mismo modelo que la propuesta. Sube a alta con dos minutos de ella y de su hija frente a B en el teléfono: abrir el engranaje y decir qué harían.

---

## Cómo llegué aquí

- **Supuse** que «confundida con todo lo que hay» es cantidad y mezcla al abrir, no una palabra concreta. Los cuatro informes parten de ahí; la sesión real no da más detalle.
- **Pesé más** lo medido en la app real que lo dicho por las personas: la persona nueva con lo básico en 0 (hallazgo del crítico, que confirmé en sus capturas) es lo que más me alejó de C. Y pesé más lo que se ve al abrir que el total de palabras, porque eso es lo que la tester vio.
- **Verifiqué yo:** los textos de las 18 maquetas están completos en español; las frases reusadas existen en el diccionario; el contraste del rojo (5,6:1 noche, 6,2:1 día), que el crítico había dejado sin medir; que las filas con flecha ya existen en Ajustes (línea de la lista de ejemplos), como dijo el crítico y contra lo que decía la propuesta.
- **Una inconsistencia chica en los insumos:** la hija dice «sin errores de consola», pero sus medidas registran un 404 al abrir la maqueta A con respaldo encendido. Es un archivo que falta en la maqueta, no la app. No cambia nada.
- **Dudas:** todo se midió en Chromium, con otra letra que el iPhone; las alturas son aproximadas. No sé cuánta gente sale de la bienvenida y tarda en anotar lo básico, que es lo que define cuánto pesa la pérdida de C. No probé C con una señal visible; con una buena señal, sus puertas quizá sí se descubren.
- **Sesgos:** soy el mismo modelo que escribió la propuesta, las dos personas, la crítica y los textos de hoy. Me atrae C por limpia; por eso puse su pérdida en números y no en adjetivos. También tiendo a defender los textos existentes: separé «ordenar» (las variantes) de «acortar» (sección 7 de la propuesta) para que lo veas aparte. Y que los cuatro informes coincidan en B me tranquiliza menos de lo que debería, por lo de arriba.
