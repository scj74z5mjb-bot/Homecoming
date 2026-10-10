# Datos de la pagina «Lo que espera tu decision» y de lista.md (los dos salen de aqui, asi no se separan).
# Cada fuente es (archivo desde la raiz del repo, frase EXACTA que aparece en ese archivo): probar.py comprueba que la frase exista.
OT = '@otra:'   # archivo de la otra rama (origin/claude/dreamy-faraday-wt46rh): probar.py lo lee con git show
E = 'docs/ESTADO.md'
CL = 'CLAUDE.md'
LG = 'docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md'
NN = 'docs/investigacion/2026-10-05/finerd/maquetas/N/NOTAS.md'
ON = 'docs/investigacion/2026-10-05/finerd/maquetas/O/NOTAS.md'
PR = 'docs/investigacion/2026-10-08/presupuesto-rediseno/'
R3 = PR + 'revision-O-3.md'
CM = PR + 'comentarios-wilmer-maqueta-O.md'
AU = PR + 'auditoria-feedback.md'
BV = 'docs/investigacion/2026-10-08/bienvenida-viva/maqueta-brief.md'
AN = 'docs/investigacion/2026-10-08/bienvenida-viva/animacion-natural.md'
LB = 'docs/DECISIONES.md'   # el libro de decisiones: manda sobre esta pagina

MAQ_O = 'https://claude.ai/artifact/7XPmSz1Tq3Vy8ocBWuza6k'
PAG_BV = 'https://claude.ai/artifact/9mEC5vMm1nsZdnXz6y2qKR'

GRUPOS = [
 ('o', 'De la maqueta O y el presupuesto', 'Se ven en la maqueta O (enlace arriba). Cargá los datos de ejemplo desde su panel.'),
 ('b', 'Bienvenida y animación', 'La escena viva de la bienvenida.'),
 ('a', 'Ajustes y respaldo', ''),
 ('r', 'Arte', 'Lo que genera Wilmer en ChatGPT o Astra, y lo que decide sobre arte.'),
 ('s', 'La app real y el spec', 'Pasar lo de las maquetas a la app, y errores que se ven en la app.'),
 ('x', 'Del otro chat (v7.57 a v7.60): parecen abiertas', 'Las encontré en los cierres y el spec de la otra rama (cada una dice de cuál). Nadie te las había pasado y no hay respuesta tuya escrita: marcá «Ya la contesté» si ya lo hiciste. Ninguna tiene captura en esa rama.'),
 ('v', 'Viejas: ¿siguen abiertas?', 'Salen de documentos de antes. Las que ya estaban contestadas en el otro chat quedan arriba, plegadas, con tu respuesta (también están en docs/DECISIONES.md). De las demás no hay respuesta escrita: marcá «Ya la contesté» si es así. Las fechas son de donde salen.'),
]

# tipo q = pregunta con captura; tipo v = vieja (opciones fijas); tipo t = tarea
# op = (letra, nombre corto para el resumen, texto, recomendada)
ITEMS = [
 # ------------------------------------------------------------------ maqueta O
 dict(g='o', k='q', t='Los meses dentro de las frases: ¿mayúscula o minúscula?',
  ctx='Pediste los meses de «Gastos del año» con mayúscula. En la lista y en la cajita «Mes» ya dice «Diciembre». Pero en la frase de arriba sigue «Se paga en diciembre: faltan 2 meses» y abajo «hasta diciembre».',
  pasos='Maqueta O → Tu plata → Gastos del año → tocá «Marchamo».', img=[('g-gasto', 'La hoja de «Marchamo»: «Se paga en diciembre» y «hasta diciembre» en minúscula.')],
  ops=[('a', 'minúscula en las frases', 'Como está: «Se paga en diciembre». Es lo correcto en español; así lo dejó quien la construyó.', False),
       ('b', 'mayúscula también en las frases', 'Como pediste, sin excepciones: «Se paga en Diciembre».', False)],
  src=[(R3, 'hay que preguntárselo a Wilmer con esas palabras')]),
 dict(g='o', k='q', t='«Esta deuda ya está en cero.» en dos renglones: ¿se deja así?',
  ctx='En la lista de deudas, a 390 px, la frase de Microcrédito pasó de una línea a dos porque la columna de los montos quedó más ancha. Mirá «Microcrédito» abajo en las dos capturas.',
  pasos='Maqueta O → Deudas → Ver todas en lista.', img=[('g-lista', 'Lista de deudas, antes y después de alinear los montos.')],
  ops=[('a', 'dos renglones', 'Se deja así: los montos quedan alineados.', False),
       ('b', 'que quepa en uno', 'Se busca que la frase quepa en una línea (hay que cambiar algo en la columna).', False)],
  src=[(R3, '«Esta deuda ya está en cero.» de Microcrédito pasa de una línea a dos')]),
 dict(g='o', k='q', t='Texto nuevo «Cualquier monto cuenta.»: ¿lo aprobás?',
  ctx='Sale en la hoja «Agregué a mi ahorro», debajo del título. En inglés: “Any amount counts.” Se ve bien; falta tu visto bueno (regla 1).',
  pasos='Maqueta O → Tu plata → Ahorro de emergencia → «Agregué».', img=[('g-ahorro', 'La hoja «Agregué a mi ahorro» con la frase nueva.')],
  ops=[('a', 'aprobada así', 'Se queda: «Cualquier monto cuenta.» / “Any amount counts.”', False),
       ('b', 'otra frase', 'Otra frase: escribila en el chat con el código de esta pregunta.', False),
       ('c', 'sin frase', 'La hoja queda sin esa línea.', False)],
  src=[(R3, 'pero Wilmer tiene que aprobar el texto')]),
 dict(g='o', k='q', t='La frase de «Ya pagué» que reemplaza «Solo el resto baja la deuda»',
  ctx='Dijiste que «solo el resto no es muy claro ni para mí». Hay cuatro frases probadas. La F4 es la que quedó puesta, pero es falsa en una tarjeta con comisión (y la F2 y la F3 en un préstamo con pólizas). Arreglarla pide un texto nuevo: «intereses, comisiones y cargos».',
  pasos='Maqueta O → Hoy → Ya pagué → mirá la frase bajo «Intereses incluidos».', img=[('g-frases', 'La frase de hoy y las cuatro opciones, en la hoja «Ya pagué».')],
  ops=[('a', 'F1 con los números', '«Pagaste ₡140,000: ₡17,000 de intereses y ₡123,000 que bajan tu deuda.»', False),
       ('b', 'F2 se van al banco', '«Los intereses se van al banco. Lo demás baja tu deuda y trae horas a casa.»', False),
       ('c', 'F3 por encima de los intereses', '«Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa.»', False),
       ('d', 'F4 tu comprobante dice', '«Tu comprobante dice cuánto fue de intereses. Eso no baja la deuda; lo demás, sí.» Hoy puesta. Falsa con comisión.', False),
       ('e', 'otra, con comisiones y cargos', 'Una frase nueva que diga «intereses, comisiones y cargos»: te la propongo.', False)],
  src=[(LG, '«solo el resto no es muy claro ni para mí»'), (NN, 'sigue sin elegir. F4 es falsa en una tarjeta con comisión')]),
 dict(g='o', k='q', t='«Ya pagué»: ¿«—» en las cajitas hasta que toques intereses?',
  ctx='Para que no engañe, las cajitas «Bajó la deuda» y «Horas a casa» muestran «—» hasta que tocás intereses o pólizas. El costo: quien solo cambia el monto no ve cuánto baja la deuda. La captura es la hoja ya con números.',
  pasos='Maqueta O → Hoy → Ya pagué.', img=[('g-yp3', 'La hoja «Ya pagué» con las dos cajitas (aquí ya con números).')],
  ops=[('a', '«—» hasta tocar intereses', 'Como está en la maqueta N.', False),
       ('b', 'números como hoy, y decirlo', 'Se deja el pago entero mientras los intereses estén en 0 (como la v7.57) y se avisa.', False),
       ('c', 'abrir «Cambiar intereses o fecha»', 'Se abre de entrada en tarjeta y préstamo, para que se vea el campo (deshace lo de dejarlo detrás de «Cambiar»).', False)],
  src=[(NN, 'se resolvió con «—» en las dos cajitas hasta que toques intereses o pólizas')]),
 dict(g='o', k='q', t='¿Dejamos en la maqueta una variante «como hoy» de la hoja «Ya pagué»?',
  ctx='En la maqueta N se quitó la hoja de «Ya pagué» de hoy. En la app real sigue la de hoy, así que ya no se pueden comparar lado a lado. La captura es la de hoy.',
  pasos='Maqueta O → Hoy → Ya pagué (solo está la nueva).', img=[('g-yphoy', 'La hoja «Ya pagué» de hoy (v7.57, con «menos texto»).')],
  ops=[('a', 'sí, dejarla en el panel', 'Se agrega «como hoy» al panel para comparar.', False),
       ('b', 'no hace falta', 'Se queda solo la nueva.', False)],
  src=[(NN, '¿Se deja una variante «como hoy» en el panel?')]),
 dict(g='o', k='q', t='Monedas de Ajustes de 35,5 px: ¿se ensanchan a 44?',
  ctx='Los botones $, £, € de la moneda miden 35,5 px de ancho (vienen de la v7.57). Los demás botones de la app llegan a 44.',
  pasos='Maqueta O → ⚙ arriba a la derecha → «Moneda».', img=[('g-aj', 'Ajustes: la moneda y las filas de abajo.')],
  ops=[('a', 'ensanchar a 44', 'Todas las monedas a 44 px.', False), ('b', 'dejarlas', 'Se quedan en 35,5 px.', False)],
  src=[(NN, '¿se ensanchan a 44?')]),
 dict(g='o', k='q', t='«Cuánto va a cada deuda este mes»: ¿le quitamos el borde a la caja?',
  ctx='Es una caja con borde dentro de la tarjeta (una caja dentro de otra). Sin borde y sin relleno, sus flechitas terminarían en 347 px, alineadas con las demás; hoy terminan en 332.',
  pasos='Maqueta O → Deudas → bajá hasta «Tu plan».', img=[('g-caja', 'En Deudas: «Cuánto va a cada deuda este mes» y, abajo, «¿Cómo funciona esta pantalla?».')],
  ops=[('a', 'quitar borde y relleno', 'La lista queda directo sobre la tarjeta.', False), ('b', 'dejarla como está', 'Se queda la caja con borde.', False)],
  src=[(NN, '¿le quitamos el borde y el relleno de la caja?')]),
 dict(g='o', k='q', t='«¿Cómo funciona esta pantalla?» al final de Deudas: ¿sí?',
  ctx='Ya confirmaste el «?» al final de Hoy, Tu plata y Progreso. Falta Deudas, que lo trae abajo (se ve en la misma captura).',
  pasos='Maqueta O → Deudas → bajá hasta el final.', img=[('g-caja', 'La fila «¿Cómo funciona esta pantalla?» al final de Deudas.')],
  ops=[('a', 'sí, también en Deudas', 'Queda como en las otras pestañas.', False), ('b', 'no en Deudas', 'Se quita de Deudas.', False)],
  src=[(AU, 'Falta confirmar Deudas.')]),
 dict(g='o', k='q', t='Avisos que salieron de Hoy: la tasa supuesta, las compras a cuotas y lo que vale tu hora',
  ctx='En el rediseño ya no están en Hoy. Hoy solo están en la hoja de cada deuda o en ninguna parte. ¿Vuelven?',
  pasos='', img=[],
  ops=[('a', 'vuelven a Hoy', 'Alguno o todos regresan a Hoy (decime cuáles).', False), ('b', 'quedan en la hoja de cada deuda', 'Se quedan como están.', False)],
  flag='Las opciones las armé yo desde la pregunta; la fuente no trae opciones.',
  src=[(LG, 'Hoy solo están en la hoja de cada deuda o en ninguna parte.')]),
 dict(g='o', k='q', t='Cajita de ahorro con ₡0: ¿qué muestra y qué abre?',
  ctx='Con ₡0 la cajita abre una lista vacía. La frase de la app («Todavía no tenés ahorro de emergencia. Empezá con lo que puedas…») no cabe en la cajita, así que queda solo el número.',
  pasos='', img=[],
  ops=[('a', 'como hoy', 'Número sin línea; abre una lista vacía.', False), ('b', 'con la frase', 'Que al abrir (o en la cajita) diga «Todavía no tenés ahorro de emergencia. Empezá con lo que puedas…».', False)],
  flag='Las opciones las armé yo desde la pregunta; la fuente no trae opciones. Sin captura: no tengo una con ₡0.',
  src=[(LG, 'hoy abre una lista vacía')]),
 dict(g='o', k='q', t='La letra del iPhone: ¿la app debe seguir el tamaño de texto del teléfono?',
  ctx='Hoy la app no sigue el tamaño de letra del iPhone. Si la seguís, con letra grande nunca se achica la letra: solo el relleno, o se pasa a columna (decidido para la vista compacta).',
  pasos='', img=[],
  ops=[('a', 'como hoy', 'No sigue el tamaño del teléfono.', False), ('b', 'que la siga', 'Sigue el tamaño de texto del iPhone.', False)],
  flag='Las opciones las armé yo desde la pregunta; la fuente no trae opciones.',
  src=[(LG, 'hoy la app no lo sigue. ¿Debería?')]),
 dict(g='o', k='q', t='Textos nuevos bajo los stickers de Progreso (13b): «falta 1 mes» y «faltan {n} meses»',
  ctx='Los logros de «a tiempo» cuentan meses, y «pago» no sería cierto. En inglés: “1 month to go” / “{n} months to go”. Hay otros dos textos solo para lector de pantalla (no se ven). Los textos nuevos necesitan tu aprobación.',
  pasos='', img=[],
  ops=[('a', 'aprobados', 'Se quedan: «falta 1 mes» / «faltan {n} meses» y los dos del lector.', False), ('b', 'otros', 'Los cambio: escribime cuáles.', False)],
  flag='Sin captura: no hace falta (son frases cortas).',
  src=[(ON, 'tres textos que hay que aprobar')]),
 # contestadas (10 oct): quedan en la pagina, plegadas, con su respuesta (YA, abajo). No se borra nada: regla de ESTADO 7b.
 dict(g='o', k='c', code='O2', t='«Por semana»: ¿con cuántos días se divide?',
  ctx='Elegiste la O2c el 9 oct y quedó en pausa por la matemática. El 10 oct la reemplazaron S1b (gratis) y S2a (PRO). Lo que falta de «Por semana» se ve en su página.',
  enlace=('https://claude.ai/artifact/VptQwM7QvPCK7JunKUuxWV', 'Abrir «Por semana»'),
  ya=('10 oct', 'reemplazada por S1b (gratis) y S2a (PRO).', 'reemplazada por S1b (gratis) y S2a (PRO)'),
  src=[(E, 'O2c en pausa'), (LB, '9 oct eligió 2c; en pausa por la matemática')]),
 dict(g='o', k='c', code='S1', t='«Por semana» gratis: ¿qué cuenta y qué unidad?',
  ctx='Elegiste S1b (1 por día). Del lado mío queda: pasarlo al spec primero y cambiar «hacia abajo a la centena» por «redondeado» (la cuenta sigue redondeando hacia abajo).',
  ya=('10 oct', '«S1b · 1 por día».', 'S1b · 1 por día'),
  src=[(LB, 'Lo de hacia abajo a la centena, apesta')]),
 dict(g='o', k='c', code='S2', t='«Por semana» en el PRO, con lo gastado',
  ctx='Elegiste S2a (2 con lo gastado). Del lado mío queda: rehacer la hoja con cajitas y menos texto, spec primero (cambia la matemática del PRO).',
  ya=('10 oct', '«S2a · 2 con lo gastado».', 'S2a · 2 con lo gastado'),
  src=[(LB, 'Rehacer la hoja de S2a con cajitas y menos texto')]),
 # ------------------------------------------------------------------ bienvenida
 dict(g='b', k='t', t='Contestar las 7 preguntas que siguen abiertas de la bienvenida',
  ctx='Ya contestaste la 6 (6b, el loop largo). Faltan la 1 (tamaño de la casa), 2 (el carrito), 3 (de noche), 4 (al tocar «Empezar»), 5 (el cielo), 7 (qué cosas pasan) y 8 (el carrito en toda la app). Están en su propia página, con las opciones animadas; ahí copiás tus respuestas y me las pegás.',
  img=[('g-bv', 'El principio de la página «Bienvenida viva».')], enlace=(PAG_BV, 'Abrir las preguntas de la bienvenida'),
  src=[(LG, 'Las otras siete preguntas siguen abiertas.'), (BV, 'Mis recomendaciones')]),
 dict(g='b', k='q', t='La bici sin ciclista parece que anduviera sola: ¿qué hacemos?',
  ctx='En la escena, la bici del panadero sin nadie encima se ve rara.', pasos='', img=[],
  ops=[('a', 'quitar la bici', 'Quedan 7 cosas y sigue siendo un loop largo. Es lo único que no pide arte nuevo.', True),
       ('b', 'panadero de espaldas', 'Sin cara, pedaleando. Cambia el «no rider» del prompt 7 y pide poses de pedaleo.', False),
       ('c', 'algo rígido que cruza', 'Por ejemplo, otro carro que pasa de largo. No pide poses, pero puede confundir cuál es «tu» carrito.', False)],
  rec='Recomienda (a) por ahora, porque es lo único que no pide arte nuevo.', flag='Sin captura: la escena con estas piezas todavía no existe (son cajas punteadas).',
  src=[(AN, 'La bici sin ciclista parece que anduviera sola.'), (AN, 'porque es lo único que no pide arte nuevo')]),
 dict(g='b', k='q', t='El zaguate y el pájaro: ¿más poses o una sola pose con rebote?', ctx='Lo que camina o vuela necesita varias poses; con una sola «patina».', pasos='', img=[],
  ops=[('a', 'más poses de ChatGPT', 'Más arte y más natural.', True), ('b', 'una pose con rebote', 'Más barato; se ve de juguete.', False)],
  rec='Recomienda (a), si la prueba de poses sale bien.', flag='Sin captura: no hace falta (depende de la prueba de poses).',
  src=[(AN, 'El zaguate y el pájaro'), (AN, 'Recomiendo (a), si la prueba sale bien.')]),
 dict(g='b', k='q', t='¿Corrés la prueba de poses del zaguate en ChatGPT?', ctx='Se pide una sola imagen con varias poses del zaguate (patas) para ver si ChatGPT las entrega iguales entre sí. Si decís que sí, te paso el prompt.', pasos='', img=[],
  ops=[('a', 'sí, pasame el prompt', 'Te paso el prompt y vos lo corrés en ChatGPT.', False), ('b', 'todavía no', 'Se deja para después.', False)],
  flag='Sin captura: no hace falta. El prompt todavía no existe: se escribe cuando digas que sí.',
  src=[(AN, '¿Corrés la prueba de poses del zaguate en ChatGPT?')]),
 dict(g='b', k='q', t='Rive: ¿mover y deformar el arte de ChatGPT cuenta como «el código dibuja»?',
  ctx='La regla 8 dice que el código no dibuja ilustraciones. Rive mueve patas separadas y puede deformar con malla. Hoy no hace falta decidirla; sirve para cuando la app sea nativa.', pasos='', img=[],
  ops=[('a', 'sí cuenta (no se usa)', 'Se considera que el código dibuja.', False), ('b', 'no cuenta (se puede usar)', 'Mover arte ya hecho no es dibujar.', False), ('c', 'decidirla después', 'Se deja abierta hasta la versión nativa.', False)],
  flag='Las opciones las armé yo desde la pregunta; la fuente solo la plantea. Sin captura: no hace falta.',
  src=[(AN, '¿mover y deformar el arte de ChatGPT cuenta como «el código dibuja» (regla 8)?')]),
 # ------------------------------------------------------------------ ajustes
 dict(g='a', k='q', t='Ajustes: ¿la fila «Tu respaldo» muestra el estado?',
  ctx='Elegiste «el estado del respaldo se ve al entrar». Pero en Ajustes (aj-2) el respaldo es una fila que abre su pantalla. ¿La fila dice el estado, por ejemplo «Respaldado hoy…»?',
  pasos='Maqueta O → ⚙ arriba a la derecha → fila «Tu respaldo».', img=[('g-aj', 'Ajustes aj-2: «Tu respaldo ›» es una fila sin estado.')],
  ops=[('a', 'la fila muestra el estado', 'Por ejemplo «Respaldado hoy…» a la derecha.', False), ('b', 'solo abre su pantalla', 'Como está.', False)],
  src=[(NN, '¿querés ver el estado del respaldo en la fila («Respaldado hoy…»)?'), (E, 'preguntar si la fila muestra el estado')]),
 dict(g='a', k='q', t='Al terminar de activar el respaldo: ¿dónde te deja?',
  ctx='Hoy, al activarlo, sale a Hoy (igual que en la v7.57).', pasos='Maqueta O → ⚙ → Tu respaldo → Activar respaldo automático.', img=[],
  ops=[('a', 'en «Tu respaldo»', 'Te queda en la pantalla del respaldo, para ver que quedó activo.', False), ('b', 'en Hoy', 'Como hoy.', False)],
  flag='Sin captura: no hace falta (es a dónde vuelve).',
  src=[(NN, 'que al terminar de activar el respaldo te deje en la pantalla «Tu respaldo» en vez de en Hoy')]),
 # ------------------------------------------------------------------ arte
 dict(g='r', k='t', t='Generar en ChatGPT la ventana con luna (la noche en vez del sol)',
  ctx='Dijiste que podríamos generar una imagen de noche igual a la del arte reducido pero con la luna en vez del sol. El prompt está escrito.',
  donde='docs/investigacion/2026-10-05/finerd/maquetas/prompt-ventana-luna.md',
  src=[(LG, 'la ventana con luna (`prompt-ventana-luna.md`, por generar)')]),
 dict(g='r', k='t', t='Generar la balanza de «Tu plan» y elegir (chorreador o balanza redibujada)',
  ctx='Se generan en ChatGPT las dos, se miran a 96×72 y elegís. Después se hace la noche con `herramientas/noche_nueva.py`.',
  donde='arte/prompts/plan-v753.md',
  src=[(E, 'generar en ChatGPT el chorreador (recomendado) o la balanza redibujada')]),
 dict(g='r', k='q', t='La casa de noche es la casa de día: ¿la subida del 26 de setiembre estuvo mal?',
  ctx='El archivo `house-night.png` es idéntico a `house-day.png`; por eso la app de noche muestra la casa de día. No se oscurece por código (regla 8). Las otras diez parejas día/noche sí son distintas.',
  pasos='', img=[],
  ops=[('a', 'estuvo mal: hay que generarla', 'Generás la casa de noche en ChatGPT y la integramos (tarea tuya).', False), ('b', 'era a propósito', 'La casa de día se queda de noche.', False)],
  flag='Sin captura: no tengo una de la casa de noche; son dos archivos iguales.',
  src=[(E, 'Preguntarle a Wilmer si la subida estuvo mal')]),
 dict(g='r', k='t', t='La foto del estado de cuenta de la hija (la de la prueba con personas), para las minicuotas',
  ctx='Está en la lista de pendientes de Wilmer. Es una foto privada: no la subas al repositorio; mandala por el chat si querés que la mire.',
  src=[(E, 'la foto del estado de cuenta de la hija')]),
 # ------------------------------------------------------------------ app real
 dict(g='s', k='q', t='¿El lenguaje nuevo reemplaza la regla del spec «el lenguaje visual de v6.15 se conserva tal cual»?',
  ctx='Esa regla (línea 73 del spec) choca con el rediseño. Todo LENGUAJE 1–33 vive en las maquetas, no en `app/`, y no hay plan escrito para pasarlo. Sin esto no se puede escribir el spec ni construir en la app.',
  pasos='', img=[],
  ops=[('a', 'sí, reemplaza esa regla', 'LENGUAJE pasa al spec (regla 1) y después se construye en la app por partes.', False),
       ('b', 'todavía no', 'La regla de v6.15 sigue y el rediseño se queda en maquetas.', False)],
  rec='ESTADO recomienda que el modelo más grande escriba el plan de pasada a la app después del PRO.', flag='Sin captura: no hace falta.',
  src=[(E, '«el lenguaje visual de v6.15 se conserva tal cual»'), (E, 'Recomendación a Wilmer: que el más grande escriba ese plan después del PRO.')]),
 dict(g='s', k='q', t='La barra del ahorro de emergencia se reinicia al tocar «Ya pagué»: ¿se arregla en la app?',
  ctx='Dijiste que esperabas que fuera solo de la maqueta. La causa no está verificada: en la maqueta O la barra no se reinició en las pruebas (Chromium; no comprobado en iPhone, que es donde la viste). Si es de la app (v7.57), es un error.',
  pasos='App o maqueta → Hoy → Ya pagué → Anotar el pago → mirá la barra del ahorro.', img=[],
  ops=[('a', 'sí, arreglarla en la app ya', 'Primero se busca la causa con una prueba que falle, después se arregla.', False), ('b', 'esperar al pase de las maquetas', 'Se arregla cuando se pase el rediseño.', False)],
  flag='Sin captura: no tengo una que lo muestre; solo sale en tu iPhone.',
  src=[(CM, 'cuando toco ya pagué, como que se reinicia la barra de ahorro de emergencia y vuelve donde estaba'), (AU, 'Sin verificar la causa.')]),
 dict(g='s', k='q', t='La raya bajo el monto de «Tu plan» en el recorrido: ¿se arregla en la app?',
  ctx='«₡520,000» sale subrayado cuando hacés el recorrido (vos ya lo habías dicho). En la captura, «Antes» tiene la raya bajo el monto y «Después» (maqueta O) no la tiene. Está anotado como error que se escapó.',
  pasos='App → Ajustes → «Ver el recorrido otra vez» → paso «Tu plan».', img=[('g-recorrido', 'El paso «Tu plan» del recorrido, antes y después.')],
  ops=[('a', 'sí, arreglarla en la app ya', 'Se arregla en la app, con una prueba que falle antes.', False), ('b', 'esperar al pase de las maquetas', 'Se arregla cuando se pase el rediseño.', False)],
  src=[(CM, 'sigues mostrando el monto en tu plan subrayado cuando hago el tour, wtf'), (E, 'El monto de «Tu plan» sale subrayado en el recorrido')]),
 dict(g='x', k='q', code='N57-5', t='Gusto del revisor de iPhone en v7.57 (G1–G3, D1–D3)', ctx='G1: el marco del recorrido termina 12 px antes del borde a 320. G2: la luna de Ajustes queda a 52 px del margen. G3: en «Más» → «Tus datos» los dos botones miden 76 px y su texto va a la izquierda. D1: «Atrás» en blanco. D2: anillo naranja de foco en «Siguiente». D3: a 320 la tarjeta del recorrido es compacta. El cierre recomienda dejarlos, salvo G3 (una línea de CSS) y confirmar D1.', pasos='', img=[], ops=[('a', 'ya la contesté', 'Ya la contesté (decime cómo).', False), ('b', 'sigue abierta: mostrámela', 'Sigue abierta: mostrámela.', False)], flag='Sin captura: no hay una en la otra rama.', src=[('@otra:docs/investigacion/2026-10-06/v757/CIERRE.md', '5. **Gusto del revisor de iPhone**')]),
 dict(g='x', k='q', code='N57-6', t='Cambios de v7.57 que ningún texto tuyo pide literalmente', ctx='Abrir un paso o consejo cerca vuelve a la animación de 300 ms; «Ver de dónde sale ›» en el paso 3 termina el recorrido; el atrás desde «Tu mes» vuelve a Hoy arriba y no a la tarjeta (esto incluye N-T6); lo de más va a «Faltan de anotar» cuando no queda ninguna deuda tuya. Confirmar o pedir cambio.', pasos='', img=[], ops=[('a', 'ya la contesté', 'Ya la contesté (decime cómo).', False), ('b', 'sigue abierta: mostrámela', 'Sigue abierta: mostrámela.', False)], flag='Sin captura: no hay una en la otra rama.', src=[('@otra:docs/investigacion/2026-10-06/v757/CIERRE.md', '6. **Cambios de comportamiento que ningún texto de Wilmer pide literalmente**')]),
 dict(g='x', k='q', code='N57-iPhone', t='Probar v7.57 en tu iPhone: 6, 7, 10, la tira de 4, T4c, T4d, instalar, sin internet, subir de versión, atrás, 4G', ctx='Solo consta que confirmaste el doble toque (8 oct: «ya revisé, arreglado»). Lo demás de la lista no tiene respuesta escrita.', pasos='', img=[], ops=[('a', 'ya la contesté', 'Ya la contesté (decime cómo).', False), ('b', 'sigue abierta: mostrámela', 'Sigue abierta: mostrámela.', False)], flag='Sin captura: no hay una en la otra rama.', src=[('@otra:docs/HOMECOMING-v7-SPEC.md', '6, 7, 10, la tira de 4, T4c, T4d, instalar, sin internet, subir de versión, atrás, 4G'), ('@otra:docs/ESTADO.md', 'ya revisé, arreglado')]),
 dict(g='x', k='q', code='N58-1', t='Textos «de las que anotaste» (14 en español, 15 en inglés): ¿los leés antes de `beta`?', ctx='Solo aprobaste una frase; el resto lo escribió el constructor. Ejemplo: «Es la más pequeña de las que anotaste: la ves en cero en {m}.» Recomendado: leerlos antes de `beta`.', pasos='', img=[], ops=[('a', 'ya la contesté', 'Ya la contesté (decime cómo).', False), ('b', 'sigue abierta: mostrámela', 'Sigue abierta: mostrámela.', False)], flag='Sin captura: no hay una en la otra rama.', src=[('@otra:docs/investigacion/2026-10-07/v758/CIERRE.md', '1. **Textos «de las que anotaste» (14 en ES, 15 en EN)**')]),
 dict(g='x', k='q', code='N58-2', t='Tres nombres en inglés: ¿con coma o sin coma?', ctx='Hoy: «A, B and C».', pasos='', img=[], ops=[('a', '«A, B and C», como hoy', 'Sin coma antes de «and».', True), ('b', '«A, B, and C»', 'Con coma antes de «and».', False), ('c', 'ya la contesté', 'Ya la contesté (decime cómo).', False)], rec='Recomendada: la de hoy, sin coma.', flag='Sin captura: no hay una en la otra rama.', src=[('@otra:docs/investigacion/2026-10-07/v758/CIERRE.md', '2. **Tres nombres en inglés**')]),
 dict(g='x', k='q', code='N58-3', t='«El día de pago, en este orden»: ¿se queda o vuelve «Cuando te pagan, en este orden»?', ctx='El spec decía «sin efecto» para ese cambio y v7.58 lo hizo; ya aprobaste P3 A («tu día de pago»).', pasos='', img=[], ops=[('a', 'dejarlo', 'Se queda «El día de pago, en este orden».', True), ('b', 'volver a «Cuando te pagan, en este orden»', 'Se deshace ese cambio.', False), ('c', 'ya la contesté', 'Ya la contesté (decime cómo).', False)], rec='Recomendada: dejarlo.', flag='Sin captura: no hay una en la otra rama.', src=[('@otra:docs/investigacion/2026-10-07/v758/CIERRE.md', '3. **D3 «El día de pago, en este orden»**')]),
 dict(g='x', k='q', code='N58-4', t='«Todas mis deudas»: tocar el tipo cambia «Pago al mes» a «Cuota al mes» o «Pago mínimo al mes»', ctx='Es lo normal del tipo, según el cierre.', pasos='', img=[], ops=[('a', 'dejarlo', 'Cambia con el tipo, como en cualquier deuda.', True), ('b', 'fijar «Pago al mes» para esa deuda', 'Esa deuda siempre dice «Pago al mes».', False), ('c', 'ya la contesté', 'Ya la contesté (decime cómo).', False)], rec='Recomendada: dejarlo.', flag='Sin captura: no hay una en la otra rama.', src=[('@otra:docs/investigacion/2026-10-07/v758/CIERRE.md', '4. **«Todas mis deudas»: tocar el tipo cambia «Pago al mes»**')]),
 dict(g='x', k='q', code='N58-5', t='«36 %» (paso 4) y «36%» (Tu plan): ¿unificamos?', ctx='Recomendado: «36 %» en español y «36%» en inglés, en las dos pantallas.', pasos='', img=[], ops=[('a', 'ya la contesté', 'Ya la contesté (decime cómo).', False), ('b', 'sigue abierta: mostrámela', 'Sigue abierta: mostrámela.', False)], flag='Sin captura: no hay una en la otra rama.', src=[('@otra:docs/investigacion/2026-10-07/v758/CIERRE.md', '5. **«36 %» (paso 4) y «36%» (Tu plan)**')]),
 dict(g='x', k='q', code='N58-6', t='Hoja «Anotar un pago extra» a 320: el título se parte en dos; botones de «¿Salir sin guardar?» en columna a 360 y 320', ctx='Recomendado: dejarlos así.', pasos='', img=[], ops=[('a', 'ya la contesté', 'Ya la contesté (decime cómo).', False), ('b', 'sigue abierta: mostrámela', 'Sigue abierta: mostrámela.', False)], flag='Sin captura: no hay una en la otra rama.', src=[('@otra:docs/investigacion/2026-10-07/v758/CIERRE.md', '6. **Hoja «Anotar un pago extra» a 320 px**')]),
 dict(g='x', k='q', code='N59-F', t='«Más abajo» tapa el final del texto del paso 4 a 320 px (de antes)', ctx='Recomendado: mirar en el iPhone si se va al deslizar antes de cambiar nada.', pasos='', img=[], ops=[('a', 'ya la contesté', 'Ya la contesté (decime cómo).', False), ('b', 'sigue abierta: mostrámela', 'Sigue abierta: mostrámela.', False)], flag='Sin captura: no hay una en la otra rama.', src=[('@otra:docs/investigacion/2026-10-08/v759/CIERRE.md', '**F. «Más abajo» tapa el final del texto del paso 4 a 320 px**')]),
 dict(g='x', k='q', code='N60-6', t='De gusto, de antes de v7.60: «Más abajo» a 320×568 y «Each month, in total» partiendo la línea en inglés', ctx='Recomendado: mirar en el iPhone antes de cambiar nada.', pasos='', img=[], ops=[('a', 'ya la contesté', 'Ya la contesté (decime cómo).', False), ('b', 'sigue abierta: mostrámela', 'Sigue abierta: mostrámela.', False)], flag='Sin captura: no hay una en la otra rama.', src=[('@otra:docs/investigacion/2026-10-08/v760/CIERRE.md', '6. **De gusto, de antes de v7.60:**')]),
 dict(g='x', k='q', code='N60-7', t='Probar en tu iPhone el miles al escribir (M): 520000 en la bienvenida, borrar en medio, pegar «520.000», salir del aguinaldo', ctx='Y, si tenés un Android con otro teclado, escribir 1234567 en «Ya pagué». Dos minutos.', pasos='', img=[], ops=[('a', 'ya la contesté', 'Ya la contesté (decime cómo).', False), ('b', 'sigue abierta: mostrámela', 'Sigue abierta: mostrámela.', False)], flag='Sin captura: no hay una en la otra rama.', src=[('@otra:docs/investigacion/2026-10-08/v760/CIERRE.md', '7. **Cosas de M que el constructor ya dejó pendientes:**')]),
 dict(g='x', k='q', code='N60-9', t='El consejo del recorrido de Deudas dice «el mes en que terminás» y Tu plan ya no dirá el mes', ctx='El texto (`ct_debts1_b`) pide tu visto bueno para cambiarse.', pasos='', img=[], ops=[('a', 'ya la contesté', 'Ya la contesté (decime cómo).', False), ('b', 'sigue abierta: mostrámela', 'Sigue abierta: mostrámela.', False)], flag='Sin captura: no hay una en la otra rama.', src=[('@otra:docs/HOMECOMING-v7-SPEC.md', 'Pendiente de Wilmer: el consejo del recorrido de Deudas dice «el mes en que terminás»')]),
 dict(g='x', k='q', code='N-T8', t='E14: el aviso de logro espera a que cierre la hoja', ctx='Es de los errores de los videos del 5 oct (spec 6l T8); dice «Espera decisión».', pasos='', img=[], ops=[('a', 'ya la contesté', 'Ya la contesté (decime cómo).', False), ('b', 'sigue abierta: mostrámela', 'Sigue abierta: mostrámela.', False)], flag='Sin captura: no hay una en la otra rama.', src=[('@otra:docs/HOMECOMING-v7-SPEC.md', 'E14: el aviso de logro espera a que cierre la hoja. Espera decisión.')]),
 dict(g='x', k='q', code='N-T6', t='Tu plan: «Atrás» vuelve a Hoy arriba, ¿o a la tarjeta?', ctx='El cierre de v7.57 lo lista dentro de N57-6; se contesta con esa.', pasos='', img=[], ops=[('a', 'ya la contesté', 'Ya la contesté (decime cómo).', False), ('b', 'sigue abierta: mostrámela', 'Sigue abierta: mostrámela.', False)], flag='Sin captura: no hay una en la otra rama.', src=[('@otra:docs/HOMECOMING-v7-SPEC.md', 'Atrás vuelve a Hoy arriba; ¿a la tarjeta?')]),
 dict(g='x', k='t', code='X1', t='El cuadro 5508 del BCCR, fila «II semestre 2026», desde tu teléfono (para el tope de la tasa)', ctx='v7.59 trae `RATE_CAP_HASTA`; no sé si ya lo mandaste.', src=[('@otra:docs/HOMECOMING-v7-SPEC.md', 'El cuadro 5508 del BCCR, fila «II semestre 2026», desde su teléfono (U2)')]),
 dict(g='x', k='t', code='X2', t='Mandarte el enlace por WhatsApp y tocarlo: ¿abre Safari o se queda en WhatsApp? (prueba 2 de U3)', ctx='Prueba de la otra rama; sin respuesta escrita.', src=[('@otra:docs/HOMECOMING-v7-SPEC.md', 'Prueba 2 de U3: mandarse el enlace por WhatsApp y tocarlo')]),
 dict(g='x', k='t', code='X3', t='Las respuestas del barbero sobre el local y la Caja (ingreso sin día fijo, U5)', ctx='Bloquea la v7.62 de la otra rama.', src=[('@otra:docs/HOMECOMING-v7-SPEC.md', 'Las respuestas del barbero sobre el local y la Caja (U5)')]),
 dict(g='x', k='t', code='X4', t='Los nombres de los botones de iOS al agregar a inicio, con captura (U3)', ctx='Sin respuesta escrita.', src=[('@otra:docs/HOMECOMING-v7-SPEC.md', 'Los nombres de los botones de iOS al agregar a inicio, con captura (U3)')]),
]

# viejas: (titulo, fecha de donde sale, texto, rec o None, [(archivo, frase)])
VIEJAS = [
 ('D1 · Pagos anotados a «Todas mis deudas» al armar el plan: el doble conteo', '2 oct', 'Al terminar Armá tu plan, el pago se cuenta dos veces. Wilmer dijo el 3 oct «7 D1 espera».', 'La síntesis recomienda la (b): lo pagado este mes cuenta como el pago del mes del plan nuevo.', [(E, '(b: lo pagado este mes cuenta como el pago del mes del plan nuevo; cambia lo decidido en 6e5)')]),
 ('D2 · «Más abajo» tapa la fecha del pago', '2 oct', 'Que esquive el texto de la tarjeta principal y los avisos, y se vaya sola a los 3 s o al primer movimiento. No lo quita: lo corrige.', 'La síntesis recomienda corregirlo así.', [(E, '(que esquive el texto de la tarjeta principal y los avisos, y se vaya sola a los 3 s o al primer movimiento)')]),
 ('D3 · Palabras para quien no tiene salario', '2 oct', 'Palabras neutras: «el día en que te llega la plata»; las horas se quedan.', 'La síntesis recomienda las neutras.', [(E, 'Palabras para quien no tiene salario (neutras: «el día en que te llega la plata»; las horas se quedan).')]),
 ('D5 · Camino C (spec 6l B.3)', '2 oct', 'Frase y dos botones, nombrando la otra opción. ESTADO dice que se cierra después de la prueba con 5 personas. Sin captura aquí.', 'La síntesis recomienda la (b).', [(E, 'Camino C, B.3 (b: frase y dos botones, nombrando la otra opción).')]),
 ('D6 · Ajustes (spec 6l B.4)', '2 oct', 'Una fila por dato, más un aviso al guardar. Ojo: el rediseño de Ajustes (aj-2) ya cambió esa pantalla.', 'La síntesis recomienda la (b).', [(E, 'Ajustes, B.4 (b: una fila por dato, más un aviso al guardar).')]),
 ('D7 · Compra a cuotas (spec 6l B.5)', '2 oct', 'La frase actual es falsa; la propuesta es «Zapatos: última cuota este mes».', 'La síntesis recomienda (b)+(c) y la frase (ii).', [(E, '(b)+(c) y la frase (ii) «Zapatos: última cuota este mes»; la (i) actual es falsa')]),
 ('D8 · Lo de más al agregar una deuda desde Deudas', '2 oct', 'Hoy se mantiene el total. Se propone mantenerlo y avisar «Tu pago al mes pasa a ₡X» antes de guardar.', 'La síntesis recomienda mantenerlo y avisar.', [(E, 'Lo de más al agregar una deuda (mantenerlo y avisar «Tu pago al mes pasa a ₡X» antes de guardar).'), (CL, 'falta decidir qué pasa con lo de más al agregar una deuda desde Deudas')]),
 ('D9 · Solo compras a cuotas: «₡0» en Hoy', '2 oct', 'Que las horas cuenten las cuotas si no hay deudas con interés.', 'La síntesis recomienda contarlas.', [(E, 'Solo compras a cuotas: «₡0» en Hoy (que las horas cuenten las cuotas si no hay deudas con interés).')]),
 ('D10 · «¿Te cayó plata extra?» contra «un pago que ya hiciste»', '2 oct', 'Que el botón diga lo que hace.', 'La síntesis recomienda que lo diga.', [(E, '(que el botón diga lo que hace)')]),
 ('D11 · Píldora del idioma «siempre visible»', '2 oct', 'Dejarla como está.', 'La síntesis recomienda dejarla.', [(E, 'Píldora del idioma «siempre visible» (dejarla como está).')]),
 ('Lo que se ve de la v7.51', '2 oct', 'Oscurecer la hoja bajo la confirmación, fecha larga en el historial, letra de los stickers de código, aguinaldo cada año, recarga sola con versión nueva; y las correcciones de a3. «vence el 30» ya la contestaste (3 oct: «si, solo usa el día que es»). Lo demás espera tu visto bueno.', None, [(E, 'oscurecer la hoja bajo la confirmación, «vence el 30», fecha larga en el historial')]),
 ('F7 y F9 de la v7.51', '2 oct', 'F7: volver a donde estabas en la hoja madre (el prototipo ya lo hace). F9: pegar un IBAN sin aviso; necesita texto nuevo.', None, [(E, '(IBAN sin aviso; necesita texto nuevo)')]),
 ('«setiembre» o «septiembre»', '28 set (6e5 D)', 'El spec 6l F4 escribe «setiembre»; la app dice «septiembre». La otra rama la dejó para después de la primera tanda de la beta.', None, [(E, '(6e5 D; el spec 6l F4 escribe «setiembre», la app dice «septiembre»)')]),
 ('La palabra para «lo de más» y dónde va «Me cayó plata extra»', '2 oct (spec 6l B.1 y B.2)', 'Lo de más / El empujón / El extra. El «dónde» ya quedó: Hoy H2 lleva «¿Te cayó plata extra?» como fila (7 oct, «h2 es mi gallo»). Falta la palabra; en O6c ya escribiste «Lo de más, a tus deudas».', None, [(E, '(Lo de más / El empujón / El extra)'), (LG, 'h2 es mi gallo')]),
 ('Lista b de campos', '30 set (v7.50)', 'Textos de la revisión de campos con letras y números raros. Cambian textos, esperan tu decisión.', None, [(E, 'Lista b de campos')]),
 ('Recorrido: opciones 0–4', '28 set (6e7 B y D)', 'Es de antes del recorrido nuevo (spec 6l G), que puede haber reemplazado esta pregunta.', 'La recomendada era mostrarla desde Safari con «Tarjeta cara», después consejos por pestaña.', [(CL, 'recorrido (opciones 0–4; recomendado: esta semana mostrarla desde Safari con «Tarjeta cara», después consejos por pestaña)')]),
 ('Gastos del año: sobre con lo apartado, o solo fecha y ✓', '28 set (6e6 y 6e7)', 'Sobre con lo apartado (6e6 corregido) o solo fecha y ✓.', None, [(CL, 'gastos del año (sobre con lo apartado, 6e6 corregido, o solo fecha y ✓)')]),
 ('Seis colores del anillo y barra del salario', '28 set (6e7 D)', 'Son de 6e7 D (28 set). No encontré respuesta en ninguna de las dos ramas.', None, [(CL, 'seis colores del anillo; barra del salario')]),
 ('«Me cayó plata extra» para lo que sobra del pago del mes, y «mínimos y cuotas»', '28 set (6e7 D)', 'Además: probar con 5 personas «la más cara» y «más que los mínimos».', None, [(CL, '«Me cayó plata extra» para lo que sobra del pago del mes; «mínimos y cuotas»')]),
 ('6e5 D: horas con el salario de cada pago, aguinaldo, «La siguiente meta son 6», pólizas en la comparación de órdenes', '26 set (6e5 D)', 'Los intereses estimados en «Ya pagué» ya los contestaste (6 oct, opción A). La fecha de fin: 8 oct «Sí, quieta» y «Sin el mes». Quedan estas cuatro.', None, [(CL, 'intereses estimados en «Ya pagué»; mostrar o no la fecha de fin; horas con el salario de cada pago')]),
 ('v7.29: que «Me cayó plata extra» reparta sola, el ₡ de las monedas, la semana', '29 set (v7.29)', 'Semana = lo básico × 12 ÷ 52. Ojo: «Por semana» está en pausa y tiene su propia página. El ₡ de las monedas pasó a ¢ en la v7.31.', None, [(CL, 'semana = lo básico × 12 ÷ 52')]),
 ('Respaldo (6j): decisiones antes de ofrecer «Conectar otro teléfono» a la beta', '30 set', 'Datos de ejemplo y restaurar con el respaldo encendido; textos nuevos; próximos pasos cerrados compartidos o no; y la CSP. En la otra rama sigue pendiente y «no es de la beta».', None, [(CL, 'datos de ejemplo y restaurar con el respaldo encendido, textos nuevos, próximos pasos cerrados compartidos o no'), (CL, 'la CSP, que decide Wilmer')]),
 ('Peso de la app: 5,3 MB', '1 oct', 'Opción medida: reducir las imágenes a 480×360 sin cambiar los dibujos.', None, [(CL, 'Opción medida: reducir a 480×360 sin cambiar dibujos. Decide Wilmer.')]),
 ('Contraste del botón rojo de noche (2,4:1)', '28 set', 'Cambiar el token rojo de noche requiere tu aprobación.', None, [(CL, 'cambiar el token requiere aprobación de Wilmer.')]),
 ('Dominó, bolinchas o piedras en la quebrada', '29 set (6e8 G)', 'Probar con 5 personas. La otra rama la dejó para después de la primera tanda de la beta.', None, [(CL, 'El dominó queda hasta decidir entre dominó, bolinchas o piedras en la quebrada (probar con 5 personas).')]),
 ('Cinco preguntas abiertas al final de 6e9 B (Tu plata)', '28 set (6e9)', 'Están al final de la propuesta 6e9 B del spec. La 2 (¿se mantiene el total o lo de más al agregar una deuda?) ya la contestaste con D8 (3 oct: «sí a las recomendadas»). Quedan las otras cuatro.', None, [(CL, 'Cinco preguntas abiertas al final de 6e9 B.')]),
 ('Servidor: decisiones 1 (a/b/c), 2 y 12, dominio propio, gratis o PRO', '6 oct', 'Las opciones están en `docs/investigacion/2026-10-05/finerd/servidor/SINTESIS-servidor.md`; no las copié aquí.', None, [(E, 'Esperan a Wilmer: decisiones 1 (a/b/c), 2 y 12 (26–31 toques), dominio propio, gratis o PRO.')]),
 ('Investigación finerd: las 6 preguntas de E', '6 oct', 'E1 recomendada como base. Las preguntas están en `docs/investigacion/2026-10-05/finerd/E-direcciones.md`.', 'E1 como base.', [(E, 'las 6 preguntas de E (E1 recomendada como base)')]),
 ('¿Se borra `docs/respaldo-auto/8abb48eb/`?', '6 oct', 'Son textos de terceros que subió el hook automático.', None, [(E, 'decidir si se borra `docs/respaldo-auto/8abb48eb/`')]),
 ('Confirmar la nota de modelos del 6 oct (ESTADO §7)', '6 oct', 'La regla de quién dirige y quién ejecuta, sin nombres en el repo.', None, [(E, 'confirmar la nota de modelos del 6 oct (§7)')]),
 ('Computadora propia y GitHub Pro', '2 oct', 'Computadora propia (ESTADO §8) y, opcional, GitHub Pro para proteger `main`.', None, [(E, 'opcional, **GitHub Pro** para proteger `main` en GitHub')]),
]

# Codigos estables: las viejas se numeran W24.. en el orden de arriba y NO se renumeran al sacar las contestadas.
RESUELTAS = ['W%d' % n for n in range(24, 34)]   # D1..D11 (menos D4): contestadas por Wilmer en el otro chat; estan en docs/DECISIONES.md
VIEJAS_COD = ['W%d' % (24 + i) for i in range(len(VIEJAS))]
_V_TODAS = list(VIEJAS)
_k = [(v, c) for v, c in zip(VIEJAS, VIEJAS_COD) if c not in RESUELTAS]
assert len(VIEJAS) - len(_k) == len(RESUELTAS), 'las resueltas tienen que ser las primeras de la lista'
VIEJAS = [v for v, c in _k]; VIEJAS_COD = [c for v, c in _k]
NOTA_RESUELTAS = '%d de las viejas ya estaban contestadas en el otro chat: están arriba, plegadas, y en docs/DECISIONES.md.' % len(RESUELTAS)
# Las contestadas del otro chat (D1..D11 sin D4) vuelven a la pagina como k='c': plegadas, con su respuesta (fecha, texto, frase EXACTA de su fila del libro, etiqueta).
_TODAS = list(zip(_V_TODAS, ['W%d' % (24 + i) for i in range(len(_V_TODAS))]))
_RESP = {
 'W24': ('3 oct: «sería un b+c»; 6 oct: «a no pregunta salvo que no alcance, b sí, c no».', 'sería un b+c'),
 'W25': ('3 oct: «Más abajo» se va solo a los 6–7 s, no a los 3; 6 oct: «lo cubre W8».', 'se va solo a los 6–7 s, no a los 3'),
 'W26': ('3 oct: «intentemos pero dejémoslo fácil de quitar si no me gusta»; 6 oct: opción A, «tu día de pago».', 'intentemos pero dejémoslo fácil de quitar si no me gusta'),
 'W27': ('3 oct: «sí»; 6 oct: los textos T1–T8, «sí a todos».', '3 oct: «sí» (D5, 15)'),
 'W28': ('3 oct: opción a, «definitivamente»; 6 oct: «hoja completa».', '«definitivamente»'),
 'W29': ('3 oct: sí, «pensando en cuotas y con mate que matchee»; 6 oct: los textos T1–T8, «sí a todos».', 'pensando en cuotas y con mate que matchee'),
}
for _c in ('W30', 'W31', 'W32', 'W33'): _RESP[_c] = ('3 oct: «sí a las recomendadas».', 'sí a las recomendadas')
for _v, _c in _TODAS:
    if _c in RESUELTAS:
        ITEMS.append(dict(g='v', k='c', code=_c, t=_v[0], ctx=_v[2], src=_v[4], ya=('3 o 6 oct', _RESP[_c][0], _RESP[_c][1], 'Contestada (otro chat)')))

# Preguntas de arriba que Wilmer ya contesto (por codigo): (fecha, su respuesta como se muestra, frase EXACTA del libro que la respalda).
# Siguen en la pagina, plegadas; probar.py comprueba que el libro las tenga como «contestada» con esa frase.
YA = {
 'W14': ('10 oct', '«que la bici este solo apoyada en la pared y que pase otro carro y se vaya en un hueco que está en la calle».', 'que la bici este solo apoyada en la pared y que pase otro carro y se vaya en un hueco que está en la calle'),
 'W17': ('10 oct', '«lo del codigo no dibuja es claude no sos el mejor haciendo imagenes, conectarse a figma o algun plugin o skill ayudaria o mejor seguir usando a gpt astra».', 'conectarse a figma o algun plugin o skill ayudaria o mejor seguir usando a gpt astra'),
 'W23': ('10 oct', '«w23 se arregla ya, es algo pequeño».', 'w23 se arregla ya, es algo pequeño'),
}

# tareas viejas (sin opciones; se marcan como hechas)
TAREAS_VIEJAS = [
 ('Probar en el iPhone, 2 minutos', 'Instalada, abrí Ajustes y deslizá desde el borde izquierdo: tiene que cerrar la hoja, no salir de la app. En Safari: atrás, adelante y recargar con una hoja abierta. Y mirá la fila «Ya de vuelta en casa» y el recorrido al entrar.', [(CL, '**Probar en iPhone (2 minutos):** instalada, abrir Ajustes y deslizar desde el borde izquierdo')], 'CLAUDE.md, 28 set'),
 ('Las pruebas 1, 2 y 4 de finerd en tu iPhone, y las capturas de tu automatización', 'Tres minutos. La 2 decide si el atajo abre la app. Están en `docs/investigacion/2026-10-05/finerd/A-pagos-solos.md`, sección 6.', [(E, 'pruebas 1, 2 y 4 de A §6 en su iPhone (3 minutos; la 2 decide si el atajo abre la app)')], 'ESTADO, 6 oct'),
 ('Generar los stickers con Astra', 'Primero los 26 en español. El prompt está en `arte/prompts/stickers-astra.md`; los subís a `arte/stickers/`.', [(CL, 'Wilmer los genera con Astra (`arte/prompts/stickers-astra.md`) y los sube a `arte/stickers/`')], 'CLAUDE.md, 27 set'),
 ('Revisar los 6 consejos con ojo tico', 'Y probar todo en un iPhone real.', [(CL, 'Revisar los 6 consejos con ojo tico')], 'CLAUDE.md'),
 ('Prueba con 5 personas reales', 'Incluidas la tester y su hija. Tarea: «pagá en Hoy y después armá tu plan». Plan en `docs/investigacion/PLAN-PRUEBAS-BETA.md`.', [(E, '**Prueba con 5 personas reales**, incluidas la tester y su hija.')], 'ESTADO §5, 2 oct'),
 ('Actualizar la tasa «No la sé» en enero 2027', 'Tope legal BCCR 36,48 % colones / 30,11 % dólares (julio–diciembre 2026). Los microcréditos pueden llegar a 51,51 %.', [(CL, '**Actualizar en enero 2027.**')], 'CLAUDE.md'),
]

NO_CONFIRMADO = [
 'Las respuestas de Wilmer en el otro chat las tomé de lo que quedó escrito en esa rama (spec, cierres, bitácora, estado) hasta su último commit del 8 oct. Si contestó algo que no se escribió, no lo vi.',
 'Que lo contestado esté construido en la app lo tomé del plan y de los cierres de esa rama; no lo verifiqué en el código.',
 'Los pasos para verlo en el enlace salen de las notas y de las capturas; no los probé en la maqueta publicada.',
 'No sé qué marcaste ya en esta página (se guarda en tu teléfono, no en el repo).',
]
