# Frente «Ajustes» · lo que vio la hija de la tester

2026-09-30 · persona simulada: Dani, mujer de 25–35, muy endeudada. Siete deudas: Credix zapatos, Credix ropa, Tasa Cero BAC (tele), Minicuotas celular, Gollo refri (todas a 0 %, anotadas como «Préstamo» porque no hay otra cosa), Tarjeta BAC al 36 % y Tarjeta Davivienda al 34 %. Salario ₡850,000, me pagan el 25, pongo ₡230,000 a deudas. Hice una bola de nieve por mi cuenta. Me siento abrumada. Quiero que el teléfono me diga qué hacer; si una pantalla tiene mucho texto la paso y toco lo primero que parece botón.

Lo que miré:
- Las maquetas del frente (`f5-ajustes/A/`, `B/`, `C/`): los PNG del proponente y además las abrí yo con Playwright a 430×932 y 320×568, día y noche (`p-hija-ajustes/mirar.py`; capturas en `p-hija-ajustes/caps/`, medidas en `p-hija-ajustes/medidas.json`). Sin errores de consola, sin desborde horizontal en ninguna.
- La app actual (v7.50) con **mis números** (el script de arriba los carga), a los mismos tamaños: `caps/actual-ajustes-*` y el recibo `caps/actual-recibo-430.png`. También las capturas del proponente con «Dos caminos distintos» (`f5-ajustes/hoy/`).

---

## 0. ¿Para qué abriría yo Ajustes?

Antes de juzgar, lo honesto: yo casi no entro ahí. Entraría por tres cosas:
1. **Cambiar el día en que me pagan** (a veces me adelantan la quincena).
2. **Buscar dónde meter mis minicuotas como minicuotas.** No están en Deudas, entonces uno piensa «será en Ajustes». Hoy no están ahí tampoco. Ninguna de las tres variantes lo arregla y ninguna tiene por qué: Ajustes no es el lugar. Pero lo digo porque es la primera razón por la que yo tocaría el engranaje.
3. **Apagar cosas que me asustan** (el respaldo, que no sé qué es).

Y una vez, por curiosidad, a ver qué hay.

## 1. La app de hoy, con mis números

Toco el engranaje. A 430 (`caps/actual-ajustes-430-light-abre.png`) veo: «Idioma», «Tema», «Tus números» con mi nombre y mi salario. Bien, hasta ahí. Bajo: «Guardar», «Moneda» con cinco botoncitos, y después **una lista de seis cosas con flechita: «Tarjeta, préstamo y carro», «Tarjeta cara», «Muchas deudas pequeñas»…** Yo tengo muchas deudas pequeñas. Eso lo tocaría creyendo que es para mí. Encima dice en gris «Estás viendo datos de ejemplo…» que no leo. Sé que sale una confirmación, pero el susto ya me lo llevé. Después: «Respaldo y otros teléfonos» con un párrafo de «servidor», «llave», y dos botones; «Tus datos» con cinco botones del mismo celeste, el último «Borrar todo y empezar de cero» igualito a «Restaurar un respaldo». A 320 (`caps/actual-ajustes-320-dark-abre.png`) al abrir solo veo Idioma y Tema y el nombre: no sé que abajo hay cuatro pantallas más.

Lo que sí uso hoy: en el recibo «Hasta que te paguen» cada fila tiene «Cambiar». Lo probé: **«Cambiar» en «Te llega al mes» abre TODA la hoja de Ajustes** con el cursor en el salario (`caps/actual-recibo-cambiar-430.png`). Me sirve, pero de repente estoy en una hoja larga que no pedí.

Contra eso juzgo las tres.

---

## Variante A · La misma hoja, ordenada, y lo raro bajo «Más»

**Qué creo que es:** el mismo Ajustes de hoy, más corto. Arriba Idioma y Tema, después mis números y «Guardar», después «Tu respaldo», y al final una listita: «Moneda», «Datos de ejemplo», «Respaldo en un archivo», «Ver el recorrido otra vez», «Borrar todo y empezar de cero» en rojo.

**Qué haría primero:** bajar hasta «Día en que te pagan», cambiar el 25, tocar «Guardar». Igual que hoy: el botón azul es el único que manda.

**Qué entendí:** «Más» con flechitas. Entiendo que ahí hay cosas que no son para todos los días. **«Borrar todo y empezar de cero» en rojo** lo entiendo al instante: rojo = no tocar. Es lo mejor de A. Los ejemplos escondidos bajo «Datos de ejemplo ›» ya no me tientan.

**Qué no entendí / qué me sobra:**
- **«Tu respaldo»** y más abajo **«Respaldo en un archivo»**. ¿Son dos respaldos? ¿Cuál es el bueno? Yo leería los dos títulos y me quedaría sin saber cuál tocar.
- **«Tengo un código o una clave»**: ¿qué código? Nadie me dio nada. Lo paso, pero me deja la duda de si me perdí un paso.
- El párrafo de «Tu respaldo» (47 palabras, «servidor», «llave») lo salto entero. Lo que veo es un botón azul grande «Activar respaldo automático». Como es azul, lo tocaría sin saber para qué. Eso ya pasa hoy; A no lo cambia.
- Adentro de «Datos de ejemplo» el texto dice «antes tocá «Descargar respaldo», más abajo» y **abajo no hay ningún «Descargar respaldo»**: está en otra hoja. Si lo leyera, me perdería.
- La hoja «Moneda» dice «Moneda» dos veces (título y rótulo).
- Sigue siendo larga: 1,6 pantallas a 430 y casi 3 a 320. A 320 al abrir sigo viendo solo «Idioma» y «Tema».

**Dónde me trabo:** en los dos «respaldo». Y en que a 320 no sé que hay más abajo.

**Entendido:** a medias. **Sabría qué hacer:** sí para cambiar mi día de pago (es lo mismo de hoy); no para el respaldo.

---

## Variante B · Ajustes solo con lo tuyo; «Tu respaldo» y «Datos» aparte

**Qué creo que es:** abro y **lo primero es mi nombre y mi salario**. Es «mis números». Abajo un botón azul «Guardar», Idioma, Tema, y dos filas con flechita: «Tu respaldo — Apagado» y «Datos — Moneda, ejemplos, archivos, borrar todo».

**Qué haría primero:** tocar «Día en que te pagan», poner 25, «Guardar». A 430 lo veo todo sin bajar (`caps/B-ajustes-430-light-abre.png`). A 320 al abrir veo nombre, salario y horas, y bajo una vez. No hay nada más que un botón azul. Es la primera de las tres donde no tengo que buscar.

**Qué entendí:** la hoja entera. Las dos filas de abajo dicen a dónde van. «Tu respaldo» sola en su hoja: leo el título, salto el párrafo, veo «Activar respaldo automático» azul y lo toco. Con el respaldo encendido, la hoja son cinco botones celestes del mismo tamaño («Conectar otro teléfono», «Ver mi clave de rescate», «Sacar a los otros teléfonos», «Apagar en este teléfono», «Borrar mi copia del servidor»): ahí no tocaría nada sin leer, y como leo poco, me daría miedo y cerraría. Pero es una hoja a la que entré por mi cuenta, no algo que me estorba.

**Qué no entendí / qué me sobra:**
- **«Apagado»** debajo de «Tu respaldo». Lo leo como «algo está mal, tengo que encenderlo». No sé si es bueno o malo. Si es a propósito para que lo encienda, funciona; si no, me deja inquieta.
- **«Datos»**. Para mí «datos» son mis deudas. Yo entraría a «Datos» buscando dónde poner las minicuotas, y me encuentro «Moneda», «Datos de ejemplo» con «Muchas deudas pequeñas ›» (la misma trampa de hoy, solo que un toque más adentro), y cinco botones celestes iguales donde el último es «Borrar todo y empezar de cero» pegado a «Ver el recorrido otra vez». La hoja «Datos» es el Ajustes viejo recortado; no mejora nada, solo lo aparta. Con el rojo de A para «Borrar todo» quedaría bien.
- El texto del ejemplo sigue diciendo «antes tocá «Descargar respaldo», más abajo». Aquí sí está más abajo, así que calza. Bien.
- Idioma queda debajo de «Guardar». A mí no me importa (mi teléfono está en español). A mi mamá sí: con el teléfono en inglés, ella no vio «Español» ni en la bienvenida. A 320 aquí queda tapado. Es un problema de ella, no mío, pero es real.

**Dónde me trabo:** en «Datos» (nombre) y en «Apagado» (tono). No me trabo en lo que vine a hacer.

**Entendido:** sí. **Sabría qué hacer:** sí.

---

## Variante C · Sin Ajustes: cada dato se cambia donde se ve

**Qué creo que es:** toco el engranaje y sale una hoja chiquita: Idioma, Tema, «Tu respaldo — Apagado ›», «Más — Moneda, datos de ejemplo, archivos ›» y un botón grande celeste **«Borrar todo y empezar de cero»**. Cabe entera hasta a 320.

**Qué haría primero:** buscar mi día de pago. **No está.** Toco «Más ›» porque suena a «más ajustes»: Moneda, ejemplos, «Respaldo en un archivo». Tampoco. Vuelvo. Lo único que parece botón de verdad en el engranaje es «Borrar todo y empezar de cero», celeste, grande, solo. Yo no lo toco, pero es lo que la hoja me ofrece. Con mi regla de «toco lo primero que parece botón», C me pone el botón peligroso como el único botón.

**Qué entendí:** el engranaje se entiende entero de un vistazo, eso es cierto. Y las hojas de un dato son buenísimas: «Lo que vale tu hora» con «Con esto contamos tu deuda en horas.», dos campos y «Guardar» (`caps/C-hora-430-light-abre.png`); «Día en que te pagan» con un campo; «Ahorro al mes» con un campo. Eso sí es «abrí, cambiá, listo». Hoy «Cambiar» en el recibo me tira a la hoja larga; en C me abre una hojita. Ese pedazo lo quiero.

**Qué no entendí / qué me sobra:**
- **Que «Hola, Dani» se toque.** No lo descubriría nunca. Un saludo no es un botón. Tampoco descubriría que «₡3,016,000 · a ₡4,913 la hora» se toca: es una línea gris de explicación, igual que las que paso sin leer. Lo que sí tocaría es «Ver de dónde sale ›» (es azul y tiene flechita) y de ahí los «Cambiar». O sea: el camino por el recibo funciona; el camino por «tocar la cifra» no existe para mí.
- En el recibo, la fila **«Te quedan hasta el 30 · Cambiar»**: leo que ese «Cambiar» me deja cambiar los ₡150,000 que me quedan. Que sea el día de pago solo se entiende después de tocarlo. En la hoja que abre («Día en que te pagan») ya queda claro, pero el botón me mintió un segundo. Mejor que la fila se llame por el día: «Te pagan el 30 · Cambiar».
- «Cómo te llamo» aparece dos veces en su hoja (título y rótulo), igual que «Moneda» en A.
- La llavecita naranja arriba del engranaje: pensé que era algo de la clave del respaldo. No me estorba, pero tampoco me dice «Ajustes».
- Sigue «Tu respaldo — Apagado» con la misma duda que en B.

**Dónde me trabo:** en que el engranaje no tiene mis números y nada me dice dónde están. La fila que propone el proponente («Están en Hoy: tocá «Ver de dónde sale»») es una instrucción, no un botón: yo prefiero que esa fila **abra** la hojita del salario y del día de pago directamente, no que me mande a otra pantalla.

**Entendido:** el engranaje sí; el «dónde se toca» no. **Sabría qué hacer:** no, salvo que ya conozca el recibo.

---

## Cuál prefiero

**B.** Abro el engranaje y lo que vine a cambiar está ahí, con un solo botón azul. Es la única de las tres en la que no busco. A sigue larga y me deja con dos «respaldo»; C esconde mis números en lugares que no sé que se tocan.

Pero B con dos cosas de las otras:
1. **Las hojitas de un dato de C** para los «Cambiar» del recibo y de Tu plata (hoy me tiran a toda la hoja de Ajustes). Eso no le quita nada a B.
2. **El rojo de A** para «Borrar todo y empezar de cero» dentro de «Datos».

Y dos cambios de palabra, si Wilmer quiere:
- «Datos ›» por algo que no suene a mis deudas: «Más ›» (como en A y C) me dice mejor «cosas raras».
- «Apagado» por algo que no suene a error, o dejarlo si la intención es que lo encienda.

**Si ninguna:** no es el caso. B me sirve tal cual. Lo que ninguna resuelve, y no es de este frente, es dónde meto mis minicuotas.

## Cómo llegué aquí

- **De la sesión real:** que en Ajustes uno «queda muy confundido con todo lo que hay» (mi mamá, según Wilmer); que ella no encontró el idioma; que se pasa el texto y se toca lo primero. Que mi mamá usa el ejemplo del préstamo familiar. Y lo de las minicuotas y la bola de nieve, que Wilmer contó de mí.
- **Suposición mía:** que yo entraría a Ajustes por el día de pago y por las minicuotas; que «Muchas deudas pequeñas» me tentaría; que «Datos» me suena a deudas y «Apagado» a error; que no descubriría que «Hola, Dani» se toca. Nada de eso lo vio una persona real. Lo de «tocar la cifra» es lo que menos seguro tengo: hay gente que sí toca todo.
- **Medido, no supuesto:** cuántas palabras y botones se ven al abrir en cada tamaño (`medidas.json`); que «Cambiar» del recibo hoy abre Ajustes entero con el cursor en el salario; que el texto de ejemplos en A dice «más abajo» y no hay nada abajo; que ninguna maqueta desborda ni tira errores.
- **Pesé más** lo que se ve al abrir y qué botón manda, que el total de palabras. Por eso B gana aunque su hoja «Datos» sea igual de fea que hoy.
- **Sesgo:** soy el mismo modelo que escribió las propuestas y los textos; me atrae C por limpia, y lo compensé exagerando mi regla de «toco lo primero que parece botón». Puede que una persona real sea menos torpe que yo aquí.
- **Nota de agente, no de Dani:** las maquetas cambian el arte de Ajustes (el llavero con la bolsa) por una llave dibujada en SVG (`f5-ajustes/key.svg`). Es una ilustración hecha en código; por la regla 8, en la app real iría el arte aprobado, no ese SVG.
