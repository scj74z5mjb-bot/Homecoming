# Datos de la pagina «Lo que me preguntaste» (10 oct 2026). build.py y probar.py leen de aqui.
# Fuente = (archivo, frase EXACTA). Prefijos: sin prefijo = esta rama (working tree); '@otra:' = origin/claude/dreamy-faraday-wt46rh;
# '@beta:' = origin/beta-prueba. probar.py comprueba que cada frase exista.
E = 'docs/ESTADO.md'; DEC = 'docs/DECISIONES.md'; CL = 'CLAUDE.md'
LG = 'docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md'
SP = '@otra:docs/HOMECOMING-v7-SPEC.md'; OB = '@otra:docs/BITACORA.md'; OE = '@otra:docs/ESTADO.md'
F9 = '@otra:docs/investigacion/2026-10-01/v751/revision-codigo/F9.md'
F7 = '@otra:docs/investigacion/2026-10-01/v751/revision-codigo/F7.md'
PLAN = '@otra:docs/investigacion/2026-09-30/campos/PLAN.md'
SIN = '@otra:docs/investigacion/2026-09-29/respaldo-revision-SINTESIS.md'
SERV = 'docs/investigacion/2026-10-05/finerd/servidor/SINTESIS-servidor.md'
S1 = 'docs/investigacion/2026-10-05/finerd/servidor/S1-buzon-sellado.md'
APS = 'docs/investigacion/2026-10-05/finerd/A-pagos-solos.md'
PAR = '@otra:docs/investigacion/2026-10-06/beta5/para-wilmer.md'
CMP = '@otra:docs/investigacion/2026-10-06/beta5/comprobado.md'
COL = 'docs/propuestas/2026-10-02-colones-dolares.md'
F1B = 'docs/investigacion/2026-10-07/bienvenida-arte/F1-bienvenida.md'

# Parte A: tarjetas. t=titulo, w=palabras de Wilmer, q=que era, r=respuesta (lista de parrafos), ya=que dice la otra rama, ops=[(letra,texto)], rec=recomendacion
A = []
def card(**k): A.append(k)

card(code='W35', t='F7 y F9 de la v7.51: qué son y qué pinta el IBAN',
 w='enseñame que no entiendo que tiene que ver lo del iban',
 q='La v7.51 arregló 38 cosas. Dos quedaron esperando tu visto bueno porque cambian algo que se ve: F7 y F9.',
 r=['**F7, volver a donde estabas.** Estás en «Hasta que te paguen» (el recibo), bajás, tocás «Cambiar», guardás, y al volver el recibo aparece arriba, no donde estabas. Pasa sobre todo en pantallas chicas (a 320 px el recibo tiene scroll). El informe lo llama «volver a la hoja de origen la abre arriba».',
    '**F9, el IBAN.** Un IBAN es el número de cuenta bancaria en formato largo; en Costa Rica empieza con «CR» y tiene 22 caracteres. Se cuela en la app así: alguien paga por SINPE, copia el aviso del banco (que trae el IBAN de la cuenta a la que pagó) y lo pega en «Monto total pagado» de la hoja «Ya pagué». Son más de 20 dígitos: no es un monto. Desde la v7.50 la app no guarda ese pago (antes guardaba basura, por ejemplo ₡50,00005), pero **no dice nada**: tocás «Confirmar pago» y no pasa nada. Además la vista previa dice «Bajan ₡3,500,000» como si fuera a saldar la deuda.',
    'O sea, el IBAN es solo el ejemplo de un monto que no se entiende. Lo mismo pasa con «0» o con un SMS pegado. F9 es: que la app avise en vez de quedarse callada.'],
 ya='**F7 ya está construido en el prototipo** (otra rama, BITÁCORA: «F7 de v7.51 ya está construido en el prototipo, aunque esperaba decisión.»). **F9 no lo encontré construido**: el texto «No entendí ese monto» no está en `beta-prueba` ni en el `app/index.html` de la otra rama.',
 ops=[('a','F7 queda como está en el prototipo (vuelve a donde estabas). F9: aviso con el texto «No entendí ese monto. Escribilo solo con números, por ejemplo 150.000.» y la vista previa deja de prometer el pago.'),
      ('b','F7 como en a. F9 se queda como hoy (calla).'),
      ('c','Las dos se dejan para después de la beta.')],
 rec='Recomiendo a. El informe de F9 recomienda el texto nuevo más que la vista previa avise (opciones 2 y 3 juntas).',
 src=[(F9,'Confirmado, pero no es regresión de v7.51 y no tiene arreglo invisible.'),(F9,'Recomiendo 2 y 3 juntas, dentro de b1-1.'),(F9,'No entendí ese monto. Escribilo solo con números, por ejemplo 150.000.'),(F7,'F7: volver a la hoja de origen la abre arriba'),(OB,'F7 de v7.51 ya está construido en el prototipo, aunque esperaba decisión.'),(DEC,'enseñame que no entiendo que tiene que ver lo del iban')])

card(code='W38', t='La «lista b de campos» de la v7.50: los textos, antes y después',
 w='que de esto?',
 q='En la v7.50, 8 agentes intentaron romper los campos con letras y números raros. Salieron 49 hallazgos. Lo que no cambia nada visible se arregló ya (lista a). Lo que sí cambia lo que se ve, o rechaza cosas que hoy se aceptan, quedó esperando tu aprobación: esa es la lista b.',
 r=['**Causa de casi todo:** hoy la función `num()` adivina. Si no entiende un texto, devuelve 0 o un número equivocado, y casi ningún «Guardar» revisa si entendió. La lista b dice qué mensaje sale en cada caso.',
    'TABLA',
    '**Otros cambios que se ven y no traen texto** (también esperan tu sí): largo máximo de 40 en nombres; stickers que se ganan con un error de dedo (salario ₡650): opción a, se anotan «dados por ese guardado» y se quitan si corregís el dato (recomendada, no agrega pantallas) u opción b, pedir confirmación si el salario cambia más de 10 veces; el mínimo que cuadra en Deudas; el pago del mes que sube con un mínimo mal escrito; fechas viejas en «Ya pagué»; el porcentaje del presupuesto con coma decimal.'],
 tabla=[('b2-1 · Todo campo de monto (Ajustes, lo básico, pago al mes, aguinaldo, gasto del año, ahorro)',
         'Se acepta en silencio: «¢150.000» se guarda como ₡150, «325000+325000» como 325 mil millones, «1e9» como 19; un aguinaldo con letras se borra.',
         '«No entendí ese monto. Escribilo solo con números, por ejemplo 150.000.» y no se guarda.'),
        ('b2-2 · Monto por encima del tope','No tiene tope: 1e308 pasa.','«Ese monto es demasiado grande. Revisalo.»'),
        ('b2-3 · Salario fuera de ₡10.000 a ₡100.000.000','Un salario de ₡650 se guarda y regala stickers.','«Revisá el salario: tiene que ser lo que te entra al mes, por ejemplo 450.000.»'),
        ('b2-4 · Horas al mes fuera de 1 a 744','Se acepta.','«Las horas al mes van de 1 a 744.»'),
        ('b2-5 · Póliza igual o mayor que la cuota (Armá tu plan)','La app recorta la póliza sin avisar.','«La póliza tiene que ser menos que la cuota.»'),
        ('b2-6 · Tasa de más de 100 %','Se acepta.','«Revisá la tasa: ¿es {rate} % al año?»'),
        ('b2-7 · Paso 2 de Armá tu plan, cuando lo de más paga todo de una vez','No dice nada (no bloquea).','«Con ese monto pagás todas tus deudas de una vez.»'),
        ('b2-8 · ¿Y si…? con monto vacío o raro','No explica.','«Escribí un monto, solo números.»'),
        ('b2-9 · ¿Y si…? «Me sube el salario» fuera de 1 a 100 %','Se acepta.','«Escribí un porcentaje entre 1 y 100.»'),
        ('b2-10 · ¿Y si…? gasto sorpresa que hace que el plan no termine','No lo dice.','«Con un gasto así, el plan no termina con tu pago de ahora.»')],
 ya='**No lo encontré construido.** El texto `num_bad` no está en `beta-prueba` ni en el `app/index.html` de la otra rama. En la otra rama sigue marcado como pendiente de tu decisión («Lista b de campos (textos de la revisión de v7.50)»). Cada texto va en español y en inglés (regla 7); el inglés está en el plan.',
 ops=[('a','Aprobás los 10 textos como están (ES y EN) y los rechazos de montos que no se entienden (b1-1 a b1-4). Se construye después de la beta.'),
      ('b','Aprobás solo b2-1 (el texto general «No entendí ese monto…») y el resto queda como hoy.'),
      ('c','Querés cambiar alguna frase: escribí cuál en la caja.')],
 rec='Recomiendo b: un solo texto cubre casi todo y es lo único que importa para la beta. Los demás se ven con gente real.',
 src=[(PLAN,'Casi todo sale de **6 causas**.'),(PLAN,'**b1-1 · `numOk()`: un monto que no se entiende no se guarda'),(PLAN,'«No entendí ese monto. Escribilo solo con números, por ejemplo 150.000.»'),(PLAN,'**b2-12 · Stickers por error de dedo con números buenos'),(OE,'**Lista b de campos** (textos de la revisión de v7.50)'),(DEC,'que de esto?')])

card(code='W42', t='«Mínimos y cuotas» y «Me cayó plata extra» para lo que sobra del pago del mes',
 w='que era el texto? siento que esto ya lo cubrimos en el spec nuevo',
 q='En el spec 6e7 D había dos preguntas tuyas: (1) la frase «Tus deudas ya tienen su pago de este mes; los otros {rest} … anotalos con «Me cayó plata extra»» usa el botón de la plata de sorpresa para algo que no es sorpresa: ¿se deja o se agrega un botón propio? (2) para quien solo tiene préstamos, «pagos mínimos» suena raro: ¿«Mínimos y cuotas»?',
 r=['**Sí, el spec nuevo lo cubre, las dos.**',
    '**(2) La palabra:** el spec 6l F3 decidió «cuota» para préstamos y compras a cuotas, «mínimo» para tarjetas, y «pagos» cuando se habla de varias deudas juntas («Tus pagos suman {mins} al mes»). Tus palabras del 6 oct fueron «sí a todos» a los textos T1 a T8. Ya está en `beta-prueba`: la fila del paso 5 dice «Tus pagos» (antes «Mínimos y cuotas»), y las filas dicen «Tu mínimo» o «Tu cuota» según el tipo.',
    '**(1) El botón:** 6l S D10 y P5: el botón de Hoy y la hoja se llaman **«Anotar un pago extra»**, y «¿Te cayó plata extra?» queda como fila debajo de la tarjeta («h2 es mi gallo»). La frase de la pregunta ya cambió en `beta-prueba`: «…los otros {rest} de tu pago del mes podés anotarlos en Hoy, con «Anotar un pago extra».»'],
 ya='Cubierta en la otra rama (citas abajo). Lo único que sigue abierto es lo que ya estaba en 6e7 D: probar «¿Qué quiere decir este número?» con 5 personas (T9, que dijiste que todavía no).',
 ops=[('a','Cerrada: queda como está en el spec nuevo.'),('b','Quiero cambiar alguna palabra: escribí cuál en la caja.')],
 rec='Recomiendo a. Es de las que ya se contestaron sin que quedara apuntado que cerraban esta.',
 src=[(SP,'¿«Mínimos y cuotas»? Hay que probarlo con personas.'),(SP,'la app dice **«cuota»** cuando la deuda es préstamo o compra a cuotas y **«mínimo»** cuando es tarjeta'),(SP,'P5: la hoja se llama «Anotar un pago extra»'),(SP,'**D10 · El botón de Hoy dice lo que hace:** «Anotar un pago extra»'),('@beta:app/index.html','wz5_row_mins:"Tus pagos"'),('@beta:app/index.html','podés anotarlos en Hoy, con «Anotar un pago extra»'),(DEC,'que era el texto? siento que esto ya lo cubrimos en el spec nuevo')])

card(code='W44', t='Tres decisiones de la v7.29: lo que ya se hizo o decidió',
 w='me suena a que hemos podido sacar cosas en este chat que no se han comunicado entre chats… revisemos lo que se ha hecho',
 q='CLAUDE.md (de esta rama) todavía lista tres decisiones de la v7.29 como abiertas: que «Me cayó plata extra» reparta sola entre deudas, el signo ₡ de las monedas del tarrito, y la semana del ahorro (lo básico × 12 ÷ 52).',
 r=['**Tenías razón: CLAUDE.md está atrasado.** Revisé las dos ramas:',
    '**1. El ₡ de las monedas: decidido.** Tu decisión de la v7.31: el signo de las monedas del tarrito es **¢**, solo en esas monedas; los montos de la app siguen con ₡. Está en la BITÁCORA y en el spec de la otra rama.',
    '**2. Semana = lo básico × 12 ÷ 52: decidido y construido.** El spec 6e8 lo fija como «decisión de producto» para el ahorro por escalones (una semana, un mes, dos, tres), porque cuadra con las 173 horas. En Ajustes, las horas por semana usan la misma cuenta. La función «Por semana» tiene su propia página y tus respuestas S1b y S2a del 10 oct (LENGUAJE 34).',
    '**3. Que «Me cayó plata extra» reparta sola: NO está decidido.** Hoy, si te cae plata para dos deudas, la app dice «anotala en dos veces, una por deuda»; en `beta-prueba` ese texto ya dice «anotala en Hoy… («Anotar un pago extra»), así, una vez por deuda». Nadie contestó si debe repartir sola.'],
 ya='Dos de tres ya cubiertas en la otra rama (citas abajo). La tercera sigue abierta.',
 ops=[('a','Que no reparta sola: una vez por deuda, como hoy (más simple, el usuario decide a cuál va).'),
      ('b','Que reparta sola: la app propone cuánto a cada deuda y la persona confirma con un toque.'),
      ('c','Después de la beta, según lo que digan las personas.')],
 rec='Recomiendo c: empezar con a, que es lo que ya está, y mirar si alguien se queja. Repartir sola agrega una pantalla y la regla del producto es la simpleza.',
 src=[(CL,'**Decisiones de v7.29:** «Me cayó plata extra» que reparta sola entre deudas'),(OB,'**Decisión de Wilmer:** el signo de las monedas del tarrito es **¢**, solo en esas monedas.'),(SP,'una semana de lo básico (lo básico × 12 ÷ 52, que cuadra con las 173 horas; decisión de producto)'),(SP,'Si te cae esa plata, anotala con «Me cayó plata extra» en dos veces'),('@beta:app/index.html','una vez por deuda: {parts}'),(LG,'S1b · S2a'),(DEC,'revisemos lo que se ha hecho por que siento que ya se pudo cubrir esto')])

card(code='W45', t='Respaldo (6j): las otras decisiones, en simple',
 w='lo de conectar otro telefono, no urge. que otras cosas mencionas?',
 q='Antes de ofrecer «Conectar otro teléfono» a la gente de la beta, el respaldo cifrado tenía decisiones tuyas pendientes. Dijiste que conectar otro teléfono no urge. Estas son las demás:',
 r=['**1. Datos de ejemplo con el respaldo encendido.** Si tenés el respaldo prendido y cargás un ejemplo («Tarjeta cara»), el ejemplo reemplaza tus datos reales en todos tus teléfonos y en la copia del servidor. La pregunta de confirmación no lo dice. Arreglo mínimo: con el respaldo encendido no se pueden cargar ejemplos, o avisa «Apagá el respaldo primero».',
    '**2. Restaurar un archivo con el respaldo encendido.** Si restaurás una copia vieja, el pago que anotó tu otro teléfono desaparece en los dos sin aviso. Opciones: restaurar vuelve atrás para todos (y la pregunta lo dice) o restaurar apaga el respaldo en este teléfono.',
    '**3. Textos nuevos** de los avisos del respaldo (por ejemplo «Lo que llegó del otro teléfono está dañado. No lo usamos.»).',
    '**4. Próximos pasos cerrados:** si cuando cerrás un «próximo paso» en un teléfono también se cierra en el otro, o es de cada teléfono (como los consejos vistos).',
    '**5. La CSP.** Es una regla de seguridad del sitio (`connect-src \'self\'`) que impide que la app mande datos a otro lado si alguien logra meter código. No bloquea el código inyectado; corta la salida de datos. Va en `netlify.toml`.',
    '**6. Los paquetes 3 y 4 de la revisión:** probar el servidor en Netlify real, que una subida cortada se pueda repetir, que el saldo salga de los pagos, y validar lo que llega.'],
 ya='Todo sigue pendiente y la otra rama lo marca «no es de la beta»: el respaldo está escondido en la beta (interruptor `SW_RESPALDO=false`), «Tu respaldo» no aparece en Ajustes. Lo que sí se hizo: validar lo que llega de otro teléfono o de un archivo (v7.44 a v7.46).',
 ops=[('a','Todo queda para después de la beta, junto con «Conectar otro teléfono».'),('b','Quiero decidir alguna ahora: escribí el número en la caja.')],
 rec='Recomiendo a. Con el respaldo escondido en la beta, ninguna de las seis le pega a nadie. Sí hay que decidirlas antes de prenderlo.',
 src=[(SIN,'**Arreglo mínimo, que decide usted:** con `SY` activo, no cargar ejemplos, o avisar «Apagá el respaldo primero».'),(SIN,'Usted decide: restaurar vuelve atrás para todos (y la pregunta lo dice), o restaurar apaga el respaldo en este teléfono.'),(SIN,'Lo que sí sirve es `connect-src \'self\'`'),(OB,'También si los próximos pasos cerrados se comparten entre teléfonos.'),(SP,'Sigue pendiente, y no es de la beta: datos de ejemplo y restaurar con el respaldo encendido, los paquetes 3–4 de la síntesis de 6j y la consulta al abogado (Ley 8968).'),(DEC,'lo de conectar otro telefono, no urge. que otras cosas mencionas?')])

card(code='W46', t='El peso de la app (5,3 MB) y la app nativa',
 w='no habías dicho que como va nativa todo bien con el tamaño? aunque sea web app no podemos estar reduciendo solo por eso. revisa lo que hemos conversado. revisa por que no se están guardando las respuestas a mis preguntas.',
 q='CLAUDE.md lista como pendiente el peso de `index.html` (~5,3 MB por el arte a resolución completa) con una opción medida: bajar el arte a 480×360 sin cambiar los dibujos.',
 r=['**Lo que sí dijiste (7 oct):** «recuerda que esto se va a volver un app nativo entonces no pensemos solo en web app». Está en ESTADO y en el informe F1 de la bienvenida.',
    '**Lo que NO encontré:** una frase tuya que diga «con la nativa el tamaño no importa» ni que cierre la opción de 480×360. Lo más cercano es un informe (F1, marcado como inferencia): «En nativo el arte puede ir dentro del paquete y la carga de 5 MB se achica». Eso lo escribió el asistente, no vos.',
    '**Qué se midió:** (v7.7) primera apertura en 4G, 1,2 s con el arte chico, 2,2 s con 480 y 4,8 s con resolución completa. «La decisión de peso quedó pendiente y lo sigue estando.» Nadie midió la primera apertura en 4G con la v7.41 en adelante.',
    '**Tu otra frase:** «aunque sea web app no podemos estar reduciendo solo por eso». Eso es una instrucción clara: **no se reduce el arte por el peso.** Con eso queda cerrada la opción de 480×360.',
    '**Sobre «no se guardan mis respuestas»:** tenés razón en parte. La decisión del 7 oct sobre nativa quedó en ESTADO pero nadie la ató a la pregunta del peso, y CLAUDE.md siguió listándola abierta. Por eso volvió a salir. Ahora queda en `docs/DECISIONES.md` con tus palabras.'],
 ya='La otra rama conserva la pregunta abierta («Peso de la app: ~5,4 MB»). No hay decisión tuya escrita sobre el peso; sí sobre la nativa.',
 ops=[('a','Cerrada: no se reduce el arte por el peso, ni ahora ni en la beta. Se mide la primera apertura en 4G (prueba 7 de tu iPhone) solo para saberlo.'),
      ('b','Cerrada, y además no se mide.'),
      ('c','Se mide y, si la primera apertura pasa de cierto tiempo (decime cuál), se vuelve a hablar.')],
 rec='Recomiendo a: tu frase ya lo decide; medir es gratis y evita sorpresas el día de la beta.',
 src=[(E,'«recuerda que esto se va a volver un app nativo entonces no pensemos solo en web app»'),(F1B,'En nativo el arte puede ir dentro del paquete y la carga de 5 MB se achica [I].'),('docs/BITACORA.md','La decisión de peso quedó pendiente y lo sigue estando.'),(CL,'Opción medida: reducir a 480×360 sin cambiar dibujos. Decide Wilmer.'),(SIN,'Nadie midió la primera apertura en 4G con v7.41.'),(DEC,'aunque sea web app no podemos estar reduciendo solo por eso')])

card(code='W47', t='El botón rojo de las confirmaciones, de noche',
 w='cual botón?',
 q='CLAUDE.md dice: «el botón rojo de las confirmaciones, de noche, tiene 2,4:1 (token --red oscuro #F08A82 con letra blanca)».',
 r=['**Contraste** = qué tan separadas se ven la letra y el fondo. Se mide de 1 a 21. Lo mínimo recomendado para letra normal es 4,5. Un 2,4 es poco: a un adulto con vista cansada o con sol en la pantalla le cuesta leer.',
    '**El botón:** el que sale en la hoja de confirmación cuando vas a hacer algo que no se deshace fácil, con el teléfono en modo noche. Dice, por ejemplo, **«Borrar todo y empezar de cero»** (Ajustes) o **«Quitar»** (una deuda, un gasto del año). De día es rojo oscuro (#B3261E) con letra blanca y se lee bien. De noche el rojo es claro, rosado (#F08A82), y la letra sigue blanca: blanco sobre rosado da **2,4 a 1** (lo calculé).',
    '**Arreglo posible** (cambia un color, por eso pide tu aprobación): de noche, letra oscura (la tinta #202532) sobre ese rosado. O un rojo de noche más oscuro con letra blanca.'],
 ya='Sigue pendiente en las dos ramas. No lo encontré construido ni decidido.',
 ops=[('a','Letra oscura sobre el rojo de noche (el rojo no cambia).'),('b','Rojo de noche más oscuro con letra blanca.'),('c','Se deja como está.')],
 rec='Recomiendo a: no cambia el color que ya conocés, solo la letra, y sube el contraste.',
 src=[(CL,'el botón rojo de las confirmaciones, de noche, tiene 2,4:1'),('@beta:app/index.html','.btn.danger{background:var(--red);color:#fff}'),('@beta:app/index.html','Borrar todo y empezar de cero'),('@beta:app/index.html','--red:#F08A82;'),(DEC,'cual botón?')])

card(code='W49', t='Las cinco preguntas del final de 6e9 B (Tu plata)',
 w='esto no lo respondimos hace poco? revisa bien y si no, dame las opciones',
 q='Al final de la propuesta 6e9 B había cinco preguntas: (1) ¿lo básico en un campo con ejemplos o también por partes? (2) Al agregar una deuda en Deudas, ¿se mantiene el total o lo de más? (3) ¿Los logros de meses al día siguen cortándose o pasan a solo sumar? (4) ¿Frase para préstamos rebajados por planilla? (5) ¿La semana empieza el día de pago o el lunes?',
 r=['**Sí las respondiste (28 set), con los valores por defecto:** 1 un solo campo con ejemplos; 2 se mantiene el total; 3 los logros quedan como están; 4 sin frase de planilla. Todo construido en la v7.34. Además la 2 la volviste a contestar con D8 («sí a las recomendadas», 3 oct), hecha en v7.58.',
    '**La 5 no se respondió.** La otra rama solo dice que «por semana» = 7 × el «por día» del recibo. Después, el 10 oct, elegiste S1b («1 por día»), que probablemente la deja sin sentido (ya no hay «semana» que empiece algún día), pero nadie lo dejó escrito.'],
 ya='Cuatro de cinco respondidas (citas abajo). La 5, probablemente moot.',
 ops=[('a','La 5 queda cerrada: con «1 por día» no hay semana.'),('b','Que la semana empiece el día de pago.'),('c','Que la semana empiece el lunes.')],
 rec='Recomiendo a, si «Por semana» sigue el camino de S1b.',
 src=[(SP,'**Preguntas para Wilmer:** (1) ¿lo básico en un campo con ejemplos (recomendado) o también por partes?'),(SP,'**Construido en v7.34 (fase 1), con los valores por defecto que Wilmer aceptó (2026-09-28)'),(OB,'que Wilmer aceptó (lo básico en un campo con ejemplos; logros de meses al día como están; sin frase de préstamos por planilla'),(SP,'**D8, D9, D10, D11 (18–21):** sí a las recomendadas.'),(LG,'S1b · S2a'),(DEC,'esto no lo respondimos hace poco? revisa bien')])

card(code='W50', t='Servidor (finerd): las decisiones 1, 2 y 12, dominio propio, gratis o PRO',
 w='dame estas preguntas no sé a que te refieres.',
 q='Del informe del 6 oct («el servidor tiene que ir»). Contexto en una línea: para que los pagos lleguen solos a la app (sin que los escribas), hace falta un servidor que reciba el aviso del banco. Estas son las preguntas completas:',
 r=['**Decisión 1. ¿Qué guarda el servidor?** (a) nada: la persona pega el aviso y listo, sin servidor. (b) un buzón sellado: el servidor ve el aviso un instante y lo guarda cerrado con una llave de tu teléfono, hasta 14 días; nada entra al plan sin un toque tuyo. (c) un buzón abierto: se guarda sin cerrar; más simple, pero si se filtra se lee todo. Con (b) y (c) no se puede decir «el servidor no ve el aviso».',
    '**Decisión 2. La compuerta.** El buzón se construye solo si tu prueba de 15 minutos con el atajo del iPhone sale bien (que el atajo pueda mandar un pedido al servidor sin que el iPhone pregunte). Sin esa prueba no se empieza. ¿Te parece esa condición? (la prueba está en la tarjeta T6)',
    '**Decisión 12. ¿Te sirve una configuración de 26 a 31 toques en 3 apps, una sola vez y con guía?** Es lo que cuesta armar la automatización del iPhone. Si decís que no, el buzón del iPhone queda fuera y quedan «¿Ya pagaste?» y «Pegar».',
    '**Dominio propio.** ¿Tenés un dominio (por ejemplo `homecoming.cr`) y dónde está su DNS? Solo lo pide el correo reenviado (el camino más caro y menos seguro). No hay que comprar nada todavía.',
    '**Gratis o PRO.** ¿El buzón y los avisos push son gratis o PRO? La regla de 6e9 C: lo gratis alcanza para salir de la deuda; PRO nunca toca los recordatorios. El buzón cuesta servidor, como el respaldo automático, que ya es PRO.'],
 ya='Es de este chat; la otra rama no lo menciona. Nada respondido.',
 ops=[('a','1: (b) · 2: sí, solo con la prueba · 12: sí · dominio: no tengo, no comprar · buzón y push: PRO'),
      ('b','1: (a), sin servidor por ahora (todo lo demás cae).'),
      ('c','Quiero otra combinación: escribila en la caja con el número de cada decisión.')],
 rec='Recomiendo a, que es lo que recomienda el informe (decisión 1, (b)); lo de gratis o PRO es solo mi lectura, decidís vos.',
 src=[(E,'Esperan a Wilmer: decisiones 1 (a/b/c), 2 y 12 (26–31 toques), dominio propio, gratis o PRO.'),(SERV,'1. **(a), (b) o (c).** Recomiendo **(b):** poco más código que (c) y lo guardado queda cerrado.'),(SERV,'2. **Compuerta de la fase 2:** buzón solo si tu prueba de 15 minutos con el POST sale bien.'),(SERV,'12. **¿Te sirve una configuración de 26–31 toques en 3 apps, una vez y con guía?**'),(SERV,'9. **Dominio propio:** ¿tenés uno y dónde está su DNS?'),(SERV,'13. **¿El buzón y el push son gratis o PRO?**'),(S1,'**(a) «nada»** no la diseñé: es «Pegar» y el camino 1 de A5.'),(DEC,'dame estas preguntas no sé a que te refieres.')])

card(code='N-T6', t='Tu plan: ¿«Atrás» vuelve a Hoy arriba o a la tarjeta?',
 w='que es el comportamiento que harías si fuera el diseñador dueño del app?',
 q='Desde Hoy tocás «Ver de dónde sale ›» y llegás a Tu plata, bajado hasta «Tu mes». Tocás «Atrás». ¿Dónde caés? (a) Hoy, arriba del todo. (b) Hoy, en la tarjeta de la que saliste.',
 r=['**Si yo fuera el dueño, elegiría (b): volver a la tarjeta.** Razón: quien toca «Atrás» quiere seguir donde estaba, no empezar de nuevo. Es la misma regla de F7 (volver a donde estabas), y es lo que hace el iPhone con el gesto de atrás en casi todas las apps.',
    '**Costo:** hay que guardar la posición de scroll de Hoy. Si la persona cambió de pestaña en el medio, no hay a dónde volver y se queda arriba.'],
 ya='En la otra rama sigue como «Pendiente: Atrás vuelve a Hoy arriba; ¿a la tarjeta?» (6l S T6). No encontré que se haya decidido.',
 ops=[('a','Hoy arriba (como está).'),('b','Hoy, en la tarjeta de la que saliste.')],
 rec='Recomiendo b.',
 src=[(SP,'Atrás vuelve a Hoy arriba; ¿a la tarjeta?'),(SP,'«Ver de dónde sale ›» lleva a Tu plata y baja a «Tu mes»'),(F7,'F7: volver a la hoja de origen la abre arriba'),(DEC,'que es el comportamiento que harías si fuera el diseñador dueño del app?')])

card(code='N-T8', t='E14: el aviso de logro espera a que cierre la hoja',
 w='no lo recuerdo',
 q='Ganás un logro (un sticker) mientras tenés una hoja abierta, por ejemplo al confirmar un pago. ¿El aviso «¡Ganaste un sticker!» sale encima de la hoja o espera a que la cierres?',
 r=['**Hoy el aviso espera a que cierre la hoja.** El error E14 salió de los videos del 5 oct: la persona no entendía por qué no veía el aviso en el momento. El spec lo deja «Espera decisión».',
    '**Si yo fuera el diseñador:** dejarlo esperar. Un aviso encima de la hoja tapa lo que la persona está haciendo y puede tapar el botón. Lo bueno de un logro es que se vea cuando ya terminaste.',
    '**Lo que sí arreglaría:** que al cerrar la hoja el aviso salga enseguida, sin demora, para que se sienta conectado con lo que hizo.'],
 ya='En la otra rama sigue «Espera decisión». No encontré decisión.',
 ops=[('a','Espera a que cierre la hoja y sale enseguida (recomendada).'),('b','Sale encima de la hoja, apenas se gana.')],
 rec='Recomiendo a.',
 src=[(SP,'E14: el aviso de logro espera a que cierre la hoja. Espera decisión.'),(DEC,'este no sé, no lo recuerdo')])

card(code='X2', t='X2 · Prueba de WhatsApp: ¿abre Safari o se queda en WhatsApp?',
 w='no lo habías construido.',
 q='Es la prueba 2 de las 3 pruebas del iPhone de la beta. Sirve para saber qué pasa cuando alguien recibe el enlace de Homecoming por WhatsApp y lo toca: si abre Safari (donde se puede agregar a inicio) o se queda en el navegador de WhatsApp (donde no).',
 r=['**Sobre «no lo habías construido»:** no encontré qué cosa se esperaba construir. La prueba no necesita código nuevo: solo el enlace de prueba que ya existe, `https://deploy-preview-1--nacatamal.netlify.app` (dice que no toca tus datos). No sé si ese enlace sigue vivo: la orden era poner «Deploy Previews: None» después de las pruebas. **Si no abre, decímelo y armamos otro.**',
    '**Qué hacés, paso a paso (2 minutos):**',
    '1. Abrí WhatsApp en tu iPhone y entrá al chat contigo mismo («Tú» o «Mensajes guardados»).',
    '2. Pegá el enlace `https://deploy-preview-1--nacatamal.netlify.app` y mandalo.',
    '3. Tocá el enlace dentro del chat.',
    '4. Mirá: ¿se abre una ventana adentro de WhatsApp (arriba trae una «X» o «Listo» y abajo flechitas) o se abre Safari (barra de dirección abajo, con «aA»)?',
    '5. Si se queda en WhatsApp, tocá el ícono de brújula o los tres puntos y fijate si ofrece «Abrir en Safari». Mandame esa captura.',
    '6. Escribí en la caja: «Safari» o «WhatsApp» (y la captura, en el chat).'],
 ya='No hay respuesta tuya escrita. En la otra rama aparece como «Prueba 2 de U3», sin resultado.',
 ops=[], rec='',
 src=[(PAR,'2. Mandate el enlace por WhatsApp y tocalo. **¿Abre Safari o se queda en WhatsApp?**'),(PAR,'En **https://deploy-preview-1--nacatamal.netlify.app** (no toca tus datos).'),(PAR,'Deploy Previews: **None**'),(SP,'**WhatsApp no se puede reconocer:** su vista se ve igual que Safari.'),(DEC,'no lo habías construido.')])

card(code='X3', t='X3 · Las respuestas del barbero sobre el local y la Caja',
 w='no me lo diste ni nada, se específico',
 q='Dijiste: «el barbero gana diario y es su propio jefe». Para escribir el texto de la pregunta del ingreso («Si tenés negocio, lo que te queda después del local, los materiales y la Caja») hace falta saber qué paga él por su cuenta. Esto bloquea la v7.62 de la otra rama (ingreso sin día de pago fijo).',
 r=['**Lo que tenés que hacer (5 minutos, cara a cara o por WhatsApp con el barbero):**',
    '1. Preguntale: **«¿Pagás la Caja por tu cuenta?»** (sí o no).',
    '2. Preguntale: **«¿Pagás el local o el sillón?»** (sí o no, y más o menos cuánto al mes).',
    '3. Preguntale, **antes de mostrarle ninguna pantalla**: **«¿Cuántas horas trabajás a la semana?»** Anotá lo que diga. Es la prueba 18 del spec: se compara con lo que marque la app.',
    '4. Escribí las respuestas en la caja de abajo, tal cual las dijo.',
    '**Qué cambia según lo que diga:** si paga la Caja o el local, la pista de la pregunta pasa a «Si tenés negocio, lo que te queda después del local, los materiales y la Caja.» (no agrega claves nuevas).',
    '**No encontré** el texto de otras dos preguntas al barbero; el informe de ingreso habla de «cuatro preguntas», pero el spec solo trae estas tres con texto.'],
 ya='Sin respuesta escrita. La otra rama dice «Falta la respuesta del barbero».',
 ops=[], rec='',
 src=[(SP,'Falta la respuesta del barbero a «¿Pagás la Caja por tu cuenta?» (y a «¿Pagás el local o el sillón?»)'),(SP,'contesta cara a cara «¿cuántas horas trabajás a la semana?» **antes** de ver la pantalla'),(SP,'**Decidido (Wilmer, 6 oct):** «el barbero gana diario y es su propio jefe» (6l T7).'),(DEC,'no me lo diste ni nada, se específico')])

card(code='X4', t='X4 · Los nombres de los botones de iOS al agregar a inicio, con captura',
 w='igual que x3',
 q='La app le explica a la gente cómo ponerla en la pantalla de inicio (tarjeta «Ponela en tu inicio»). Los textos de los pasos usan los nombres de los botones de iOS, pero nadie los comprobó en un iPhone real. Eso es la prueba 3 de las 3 pruebas.',
 r=['**Lo que tenés que hacer (3 minutos), en el mismo enlace de la prueba 2: `https://deploy-preview-1--nacatamal.netlify.app`**',
    '1. Abrí el enlace en **Safari** (no en la app instalada ni en WhatsApp).',
    '2. Tocá el botón de **Compartir** (el cuadrado con la flecha hacia arriba). **Captura 1.**',
    '3. Bajá en la lista hasta encontrar «Agregar a inicio» (o como lo diga tu iPhone). **Captura 2**, con el nombre exacto a la vista.',
    '4. Tocalo. Sale una pantalla con el nombre de la app y un botón arriba a la derecha («Agregar»). **Captura 3.**',
    '5. Tocá ese botón. Mirá la pantalla de inicio: ¿quedó el ícono? **Captura 4.**',
    '6. Mandame las capturas en el chat. Anotá en la caja la versión de iOS (Ajustes › General › Información).',
    '**Qué comparo:** los textos de la app dicen «1. Tocá Compartir», «2. Tocá «Agregar a inicio»». Si tu iPhone dice otra cosa, cambio el texto (y su inglés).'],
 ya='Sin respuesta escrita. En el spec: «Los nombres de los botones de iOS al agregar a inicio, con captura (U3)».',
 ops=[], rec='',
 src=[(PAR,'3. Captura de cada pantalla al agregar a inicio.'),(SP,'| `inst_s2` | 2. Tocá «Agregar a inicio». | 2. Tap “Add to Home Screen”. |'),(SP,'los pasos de `inst_s1`–`inst_s3` con los nombres reales de los botones'),(DEC,'igual que x3')])

card(code='T6', t='T6 · Las pruebas 1, 2 y 4 de finerd en tu iPhone, paso a paso',
 w='dámelas para hacerlo',
 q='Tres pruebas de 3 minutos que deciden si los pagos pueden llegar solos al iPhone. La 2 decide si el atajo abre la app instalada.',
 r=['**Prueba 1 · Tu versión de iOS (1 minuto)**',
    '1. Ajustes › General › Información.',
    '2. Mirá «Versión de iOS». Anotala (por ejemplo 26.0) y escribila en la caja.',
    '**Prueba 2 · ¿Un atajo puede abrir Homecoming? (2 minutos). Esta es la que decide.**',
    '1. Abrí la app **Atajos** (la de los cuadritos de colores).',
    '2. Tocá **+** (arriba a la derecha) para crear un atajo nuevo.',
    '3. Tocá «Agregar acción» y buscá **«Abrir app»**. Tocala.',
    '4. Tocá el texto azul «App» y mirá la lista: **¿aparece Homecoming?** Escribí sí o no.',
    '5. Si aparece, elegila, y tocá **▶** (abajo a la derecha). **¿Abre la app instalada (pantalla completa, sin barra de Safari) o abre Safari?** Escribí cuál.',
    '6. Si no aparece, no sigas: ya tenemos la respuesta (no hay camino sin servidor en iPhone).',
    '**Prueba 4 · ¿Qué disparadores tiene tu iPhone? (3 minutos)**',
    '1. En Atajos, tocá **Automatización** (abajo, en el medio).',
    '2. Tocá **+** y bajá por la lista. Anotá si ves: **«Transacción»**, **«Notificación»** (solo iOS 27) y **«Mensaje»**.',
    '3. Tocá «Mensaje». En «Remitente» escribí 7070-1222 (el número de SINPE). Mirá si acepta. No hace falta guardarlo.',
    '4. Fijate si hay una opción para que corra **sin preguntar** («Ejecutar de inmediato»). Anotá qué disparadores la dejan marcar.',
    '5. Escribí en la caja lo que viste. Si podés, una captura de la lista de disparadores en el chat.',
    '**Opcional:** capturas de tu automatización de finerd (la prueba 6): Más › Apple Wallet, la lista de automatizaciones, la que está abierta y sus acciones.'],
 ya='Sin respuesta escrita. En ESTADO: «pruebas 1, 2 y 4 de A §6 en su iPhone (3 minutos; la 2 decide si el atajo abre la app)».',
 ops=[], rec='',
 src=[(APS,'1. Ajustes → General → Información: **versión de iOS**.'),(APS,'2. Atajos → + → acción «Abrir app» → ¿aparece **Homecoming** en la lista? Si sí, ▶: ¿abre la app instalada o Safari?'),(APS,'4. Atajos → Automatización → + (en iOS 27, según la guía: abrir o crear un atajo → Editar → Automatización): ¿aparece «Transacción»?'),(APS,'Si el paso 2 falla, no hay camino sin servidor en iPhone'),(E,'pruebas 1, 2 y 4 de A §6 en su iPhone (3 minutos; la 2 decide si el atajo abre la app)'),(DEC,'dámelas para hacerlo')])

card(code='T10', t='T10 · La tasa «No la sé»: cómo explicárselo a la gente',
 w='pensemos en como se lo explicamos a la gente no? luego la mate no se ve bien. pensemos.',
 q='En Armá tu plan, si alguien no sabe la tasa de una deuda, toca «No la sé» y la app usa el tope legal: 36,48 % en colones y 30,11 % en dólares (BCCR, julio a diciembre de 2026). **Se actualiza en enero 2027.** Hoy el texto es: «Usamos {rate} %, el máximo que permite la ley en Costa Rica. Tu tasa real es igual o menor, así el plan no te queda corto. Después la podés cambiar.»',
 r=['**No sé a qué «mate» te referís** (no lo encontré escrito); creo que es una de dos cosas: (1) usar el máximo hace que el plan se vea más pesado de lo real, o (2) «36 %» y «36,48 %» se ven distintos en distintas pantallas (N58-5, donde dijiste «36% es lo que habíamos decidido»). Escribí cuál en la caja.',
    '**Tres formas simples de explicarlo (textos míos, propuestos; van al spec antes del código):**',
    '**Forma A, una línea honesta debajo del campo.** «Si no sabés la tasa, usamos el máximo que permite la ley: 36,48%. Tu plan puede salir mejor, nunca peor.»',
    '**Forma B, cómo encontrarla con una cuenta.** «Mirá en tu estado de cuenta cuánto pagaste de intereses el mes pasado. Dividilo entre lo que debés y multiplicá por 12.» Con ejemplo: «₡20,000 de intereses ÷ ₡800,000 × 12 = 30% al año.» La persona descubre su tasa en vez de suponerla.',
    '**Forma C, tres botones en vez de «No la sé».** «Es de tarjeta: casi siempre cerca del tope» / «Es un préstamo del banco: casi siempre menos» / «No sé». Cada botón pone una tasa y la deuda queda marcada «Revisá una tasa». (Los números de cada botón los tendría que decidir con datos; no los inventé.)'],
 ya='Hoy la app usa el texto de arriba (en `beta-prueba`). La regla del spec: «Es el peor caso, así el plan no queda corto. La deuda queda marcada y aparece el paso «Revisá una tasa». Hay que actualizar este número cada enero y julio.»',
 ops=[('a','Forma A (la más simple; cambia solo una frase).'),('b','Forma B (más simple de entender, un poco más de texto).'),('c','Forma C (tres botones; pide más decisiones y datos).'),('d','Se deja el texto de hoy.')],
 rec='Recomiendo A y B juntas: A es la frase corta, y B queda detrás de «¿Dónde la encuentro?» (el enlace que ya existe) para quien quiera la cuenta. C agrega una decisión más a un paso que ya tiene muchas.',
 src=[('@beta:app/index.html','wz_rate_unknown_h:"Usamos {rate} %, el máximo que permite la ley en Costa Rica. Tu tasa real es igual o menor, así el plan no te queda corto. Después la podés cambiar."'),(SP,'«No la sé» usa la tasa máxima legal vigente en Costa Rica para créditos que no son microcréditos: 36,48 % en colones y 30,11 % en dólares (BCCR, segundo semestre 2026).'),(SP,'Hay que actualizar este número cada enero y julio.'),(CL,'**Tasa «No la sé»:** tope legal BCCR 36,48 % colones / 30,11 % dólares (julio–diciembre 2026).'),(DEC,'luego la mate no se ve bien')])

card(code='X1', t='X1 · «Daily calls» del BCCR para el tipo de cambio: dos cosas distintas',
 w='no sabía que tenía que hacerlo, quiero que metamos en el spec del lunes construir este feature… yo quería que pudiéramos estar haciendo daily calls del api del bccr para que estuviera para cuando vieran la parte de dólares o tipo de cambio',
 q='Se mezclaron dos cosas con el mismo nombre («BCCR»). Hay que separarlas.',
 r=['**Cosa 1: el tope de la tasa de interés (semestral).** Es la tabla 5508 del BCCR, «Tasas de interés anuales máximas». Cambia **dos veces al año** (julio y enero). Hoy está escrita en el código (`RATE_CAP`: 36,48 y 30,11). Lo que te pedí (tarea X1) era solo **mirar esa fila desde tu teléfono** porque desde mi máquina el BCCR bloquea el acceso: cuatro medios coinciden, pero no lo vi en la fuente oficial. No es un feature.',
    '**Cosa 2: el tipo de cambio (diario).** Es lo que usaría la parte de dólares (propuesta `docs/propuestas/2026-10-02-colones-dolares.md`). Cambia todos los días. Esto sí sería lo de «daily calls».',
    '**Qué ofrece cada fuente (según la propuesta, probado el 1 oct):**',
    '**Hacienda** (no el BCCR): `GET https://api.hacienda.go.cr/indicadores/tc/dolar`, sin token. Probado: responde 200 con compra y venta del día, y permite llamarlo desde la app misma (CORS abierto). O sea, **la app puede pedirlo sola, sin servidor.** Límite publicado: 20 solicitudes por segundo.',
    '**BCCR** (respaldo): servicio web de indicadores. La API vigente sería la REST del SDDE, con un token que se pide registrándose en el BCCR; indicadores 317 (compra) y 318 (venta). El servicio viejo (SOAP) puede seguir vivo. **No lo probé; hay que investigarlo:** si deja llamarlo desde el navegador, y qué pide el registro.',
    '**El problema del servidor.** La app no tiene servidor propio, salvo la función del respaldo (`netlify/functions/sync.mjs`, escondida en la beta). Un token del BCCR **no puede ir en la app** (cualquiera lo lee). Para «llamar todos los días» con el BCCR haría falta una función programada que lo pida cada día y guarde el número. Con Hacienda no hace falta nada de eso, porque no pide token.',
    '**Lo que ya decidió la propuesta:** el caso A, la app llama a Hacienda directo; el adaptador del BCCR queda preparado, vacío, sin token.'],
 ya='La propuesta de colones y dólares existe en las dos ramas y dice «No se implementa todavía». No encontré que el spec del lunes ya la tenga en la lista. Eso lo agrego a «lo que suma el lunes».',
 ops=[('a','Tipo de cambio por Hacienda directo desde la app, sin servidor (lo que dice la propuesta). El BCCR queda de respaldo, sin construir.'),
      ('b','Tipo de cambio por el BCCR con una función programada en Netlify (hay que investigar el registro y el costo antes).'),
      ('c','Primero investigar los dos y decidir con datos.')],
 rec='Recomiendo a para el lunes: ya está probado y no necesita servidor ni token. El BCCR, solo si Hacienda falla. El tope de la tasa sigue siendo una constante que se actualiza en enero.',
 src=[(CMP,'El cuadro del BCCR, `https://gee.bccr.fi.cr/indicadoreseconomicos/Cuadros/frmVerCatCuadro.aspx?idioma=1&CodCuadro=5508` («Tasas de interés anuales máximas»), está bloqueado desde esta máquina'),(CMP,"const RATE_CAP={'₡':36.48,'$':30.11};"),(COL,'`GET https://api.hacienda.go.cr/indicadores/tc/dolar`, sin token.'),(COL,'`access-control-allow-origin: *`'),(COL,'«20 solicitudes/seg en 5 seg»'),(COL,'con token Bearer (registro en bccr.fi.cr/indicadores-economicos/servicio-web).'),(COL,'Indicadores 317 (compra) y 318 (venta).'),(COL,'Decisión tomada: **caso A**. El cliente llama a Hacienda directo, sin'),(DEC,'daily calls del api del bccr')])

# Tarjeta de la bienvenida (coordinador): cada respuesta en palabras, comprobada contra el build de la pagina
BV = dict(code='BV', t='Bienvenida: lo que elegiste',
 w='1b · 2b · 3b · 4b · 5b · 6b · 7abcdef · 8a / 7: Yigüirro, Nube, Bici del panadero, Zaguate, Cortina, Luz de ventana',
 filas=[('1b','Tamaño de la casa','Casa al 93 % y una franja de calle abajo.'),
        ('2b','El carrito','Pasa de largo (no se parquea).'),
        ('3b','De noche','Sin luces, igual que de día.'),
        ('4b','Al tocar «Empezar»','La escena se acerca a la puerta y aparece el logo.'),
        ('5b','El cielo','Cielo pintado por ChatGPT dentro de la escena (en la maqueta era un color plano para mostrar el lugar). Color: celeste #DBE5F1 de la paleta del arte.'),
        ('6b','Cuántas cosas pasan','Loop largo: unas 8, porque la escena también serviría en la tienda y en redes.'),
        ('7abcdef','Qué cosas pasan','a Yigüirro, b Nube, c Bici del panadero, d Zaguate, e Cortina, f Luz de ventana. Las cinco de afuera (camión del gas, tucán, perezoso, carreta, «Pura Vida») quedan apagadas.'),
        ('8a','El carrito en toda la app','Solo la bienvenida ahora (camino y deuda pagada, después).')],
 verif='Cada letra la comprobé contra el build de la página (`bv-preguntas/index.html`, las listas QS y THINGS), no solo contra el encargo. Coinciden. **No comprobé el enlace publicado** (https://claude.ai/artifact/9mEC5vMm1nsZdnXz6y2qKR): solo su build.',
 confirmar=['**(a) La bici quieta.** Con W14 («que la bici este solo apoyada en la pared») la bici del panadero deja de cruzar la calle. En tu 7c era una pieza que se mueve; ahora queda dibujada en la pared, quieta. ¿Confirmás que la 7c pasa de «cruza la calle» a «apoyada en la pared, quieta»?',
            '**(b) ¿Uno o dos carros?** Con 2b el carrito **pasa de largo**. W14 dice «que pase **otro** carro y se vaya en un hueco que está en la calle». Mi lectura: son **dos carros**, el carrito de siempre que pasa de largo y otro que cae en el hueco. ¿Es así, o es el mismo carrito el que cae en el hueco?',
            '**(c) Una cosa más que noté:** 3b dice «de noche, sin luces», pero 7f es «Luz de ventana» (en la maqueta, «solo de noche»). ¿La luz de la ventana sí se enciende de noche aunque no haya luces de carro? Escribí cómo lo querés.'],
 src=[('docs/investigacion/2026-10-08/bienvenida-viva/maqueta-brief.md','(b) casa al 93 % con una franja de calle abajo;'),('docs/investigacion/2026-10-08/bienvenida-viva/maqueta-brief.md','(b) un cielo de color detrás de la casa.'),('docs/investigacion/2026-10-08/bienvenida-viva/maqueta-brief.md','(b) largo, unas 8, porque la escena también se usaría en la tienda y en redes.'),(LG,'1b · 2b · 3b · 4b · 5b · 6b · 7abcdef · 8a'),(LG,'w14 que la bici este solo apoyada en la pared y que pase otro carro y se vaya en un hueco que está en la calle')])

# Parte B: prompts. fuente=archivo (esta rama), modo=como se arma el texto que se copia
PROMPTS = [
 dict(code='T2', t='La ventana de noche con luna', w='dame los prompts siempre para copiar, soy vago y no voy al md si uso el gui',
      nota='Adjuntá en ChatGPT: `arte/aprobadas/1-nuevas-11-dia/sunrise-day.png` (el dibujo) y `arte/aprobadas/2-nuevas-11-noche/sunrise-night.png` (los colores de noche). Pedido tuyo del 7 oct: «g2 el arte reducido se ve top y podríamos generar una imagen de noche igual pero con la luna en vez del sol». Si la querés creciente, cambiá «luna llena» por «luna creciente» y quitá el punto 3.',
      boxes=[dict(id='T2', rot='Prompt completo', fuente='docs/investigacion/2026-10-05/finerd/maquetas/prompt-ventana-luna.md', modo='cita')]),
 dict(code='T3', t='«Tu plan»: el chorreador o la balanza redibujada', w='dame los prompts siempre para copiar, soy vago y no voy al md si uso el gui',
      nota='Adjuntá: `arte/aprobadas/1-nuevas-11-dia/hourglass-day.png`, `arte/aprobadas/4-nuevas-v732/tendedero-day.png`, `arte/aprobadas/4-nuevas-v732/calc-day.png`; para la balanza, también `arte/aprobadas/3-v6-favoritas-9/scale-day.png`. Cada caja ya trae el bloque común pegado (el archivo dice «pegá el bloque común primero»); en el chorreador agregué «balance scale» a la lista AVOID, como pide el archivo. Después: mirarla a 96×72, noche con `herramientas/noche_nueva.py`, y vos aprobás.',
      boxes=[dict(id='T3a', rot='Opción 1 · chorreador de café (recomendada)', fuente='arte/prompts/plan-v753.md', modo='plan1'),
             dict(id='T3b', rot='Opción 2 · balanza redibujada', fuente='arte/prompts/plan-v753.md', modo='plan2')]),
 dict(code='T7', t='Los stickers de Astra que faltan (09 a 26)', w='mira la nota que dice soy vago para los prompts',
      nota='Ya están el 01 al 08 (`arte/stickers/stk-01.png` a `stk-08.png`, y en la app `app/stk/`). Faltan 18: del 09 al 26. Adjuntá en el mismo mensaje todo lo que hay en el zip de referencias (`arte/referencias-stickers/`): las 11 imágenes de Frutopia, las 5 de Homecoming y la hoja de formas; y, además, los stickers 01 a 08 que ya tenés, para que siga el mismo estilo. El texto es el del archivo con tres cambios: el nombre «26 stickers» queda, la lista empieza en el 09, y el final dice «Start with batch 1: stickers 09 to 12.» Después: `python herramientas/integrar_stickers.py`, revisar la ortografía mirándolos, subir el caché y correr las pruebas.',
      boxes=[dict(id='T7', rot='Prompt completo (09 a 26)', fuente='arte/prompts/stickers-astra.md', modo='stickers')]),
 dict(code='T1', t='T1 nuevo · La casa con vecinos, calle, acera y cables (dos posiciones)',
      w='me gustaría que generáramos casas a los lados con calle y acera, con cableado eléctrico como en costa rica. ahí es donde podrían estar los pájaros… quiero que probemos dos posiciones, así como está y viéndola de frente, directo',
      nota='Dos prompts, uno por posición. Los dos usan tus respuestas de la bienvenida: casa al 93 % con franja de calle (1b), cielo celeste #DBE5F1 pintado en la imagen (5b), sin luces de carro de noche (3b), la puerta limpia para el acercamiento al tocar «Empezar» (4b), y lugares vacíos para las seis cosas (7). Suman el hueco en la calle y la bici apoyada en la pared (W14, LENGUAJE 34). **Ojo:** la imagen sale opaca (con cielo), distinta de las demás, que son transparentes; y los prompts son míos, no hay uno anterior de la casa en el repo. Antes de integrar hay que volver a medir si «Empezar» queda en pantalla a 320, 360 y 390.',
      boxes=[dict(id='T1a', rot='Prompt 1 · la casa como está (vista 3/4)', fuente='docs/investigacion/2026-10-10/lo-que-preguntaste/prompt-t1-como-esta.md', modo='cerca'),
             dict(id='T1b', rot='Prompt 2 · de frente, directo', fuente='docs/investigacion/2026-10-10/lo-que-preguntaste/prompt-t1-de-frente.md', modo='cerca')]),
]

CONSEJOS_FILE = 'docs/investigacion/2026-10-05/finerd/frases-consejos-v757.md'
T8 = dict(code='T8', t='Los consejos de Homecoming, para revisar con ojo tico', w='no me los diste, dame los que tengan para descargarlo y no ir a buscar el md',
  nota='**No encontré «los 6 consejos» como lista.** Esa frase viene del pendiente de la v7 (spec, 26 set: «revisar los 6 consejos con ojo tico»). Hoy la app tiene **56 frases que rotan**, una por día (`tip01` a `tip56`, v7.57): 22 consejos, 19 «¿Sabías que…?» y 15 «Esto es para vos». Van todas, una por caja, en español; el inglés está en el archivo `docs/investigacion/2026-10-05/finerd/frases-consejos-v757.md`. Si querés revisar solo algo, empezá por los 22 consejos.')

PARTE_C = dict(code='T4', t='T4 · Recordatorio: la foto del estado de cuenta de la hija',
  w='ya casi lo busco, recordame en la proxima',
  txt='Te falta mandar **la foto del estado de cuenta de tu hija** (la de la prueba con personas). La necesito para las minicuotas: si las cuotas ya vienen dentro del pago mínimo de la tarjeta, anotarlas aparte las cuenta dos veces. Mientras tanto, el paso 1 dice «Si esta cuota ya viene dentro del pago mínimo de tu tarjeta, no la anotés aparte». Tapá el nombre completo y el número de cuenta antes de mandarla.',
  src=[(SP,'la foto del estado de cuenta de la hija'),(SP,'Si esta cuota ya viene dentro del pago mínimo de tu tarjeta, no la anotés aparte'),(E,'la foto del estado de cuenta de la hija'),(DEC,'ya casi lo busco, recordame en la proxima')])
