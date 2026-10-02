export const meta = {
  name: 'homecoming-proto-final-2',
  description: 'En paralelo: terminar de juntar la v7.51 con el prototipo (con adversario) y arreglar el recorrido que se corre al bajar la pantalla (investigación, construcción con cuatro formas de destacar el monto, adversario con scroll táctil); después unir el recorrido, la suite, 10 personas, adversarios por frente, medición y síntesis',
  phases: [
    { title: 'Unir v7.51', detail: 'continuar el merge en proto/union y su adversario' },
    { title: 'Recorrido', detail: 'diagnóstico con los videos de Wilmer, investigación, construcción en proto/tour, adversario con scroll táctil' },
    { title: 'Unir recorrido', detail: 'proto/tour dentro de proto/union' },
    { title: 'Suite', detail: 'todas las pruebas una por una' },
    { title: 'Personas', detail: '10 personas con tareas cerradas en el prototipo' },
    { title: 'Adversarios', detail: 'uno por frente: 320 de noche, seis deudas, sin salario, una deuda' },
    { title: 'Medir', detail: 'palabras, letra, gris y pantallas: v7.51 contra el prototipo' },
    { title: 'Síntesis', detail: 'datos para la página de resultados' },
  ],
}
const REPO = '/home/user/Homecoming'
const WT = REPO + '/.claude/worktrees/union'
const SCR = '/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad'
const OUT = SCR + '/proto/final'
const TRAILER = 'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01WEdMmkYV1hKNKXYf6FrFtv'
const REGLAS = `Reglas: no toques ${REPO} directamente (es la rama claude/dreamy-faraday-wt46rh; otra sesión puede estar ahí) ni otros worktrees. No hagas push nunca. No abras ningún .xlsx. No imprimas nunca la línea «const WEBP=» de app/index.html (grep -v '^const WEBP=' o rangos de líneas). Chromium: export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome (Playwright de Python, executable_path=CHROME). El spec del prototipo es la sección 6l de docs/HOMECOMING-v7-SPEC.md.`
const ADV = { type: 'object', properties: { ok: { type: 'boolean' }, bloqueantes: { type: 'array', items: { type: 'object', properties: { titulo: { type: 'string' }, como: { type: 'string' } }, required: ['titulo', 'como'] } }, menores: { type: 'array', items: { type: 'string' } }, informe: { type: 'string' } }, required: ['ok', 'bloqueantes', 'menores', 'informe'] }


// ---------- 1. Unir la v7.51 (continuación) ----------
const MERGE_TASK = `Hay que traer la v7.51 al prototipo. El prototipo vive en el worktree ${WT}, rama proto/union (sale de 7e2ce8c). La v7.51 es la rama claude/dreamy-faraday-wt46rh (la ves desde el worktree porque comparten refs; su HEAD es 53b78a4 o posterior): 42 commits de arreglos más 7 arreglos de una revisión de código, encima de 9666926. Qué es cada arreglo: ${REPO}/docs/investigacion/2026-10-01/v751/CIERRE.md y LEEME.md de esa carpeta (léelos con git show claude/dreamy-faraday-wt46rh:docs/investigacion/2026-10-01/v751/CIERRE.md). Qué es el prototipo: ${SCR}/proto/UNION.md y ${SCR}/proto/cierre/informe.md.
Las dos ramas tocan casi todo app/index.html. La intención es conservar las DOS: cada arreglo de la v7.51 tiene que seguir haciendo lo que hace (las 38 pruebas de pruebas/v751/ son la vara), y cada cambio del prototipo (spec 6l) tiene que seguir igual. Cuando un arreglo de la v7.51 toca un texto o una pantalla que el prototipo reescribió, aplicá la intención del arreglo a la pantalla nueva (por ejemplo: «vence el 30» en setiembre en el pago grande de Hoy A; la fecha larga del historial en Progreso B; el foco que vuelve al botón con las puertas nuevas; la recarga sola que no corta el aviso). El diccionario I18N se une clave por clave (como hizo la unión en ${SCR}/union/i18n3.js), ES y EN 1:1. Las pruebas de pruebas/v751/ que esperen texto o selectores viejos se adaptan al prototipo SIN debilitarlas (nunca quitar un assert ni un caso: cambiar lo que esperan).`
async function mergeChain() {
let merge = await agent(`Sos INTEGRADOR. ${MERGE_TASK}
${REGLAS}
OJO, CONTINUACIÓN: un intento anterior se cortó por un reinicio del contenedor. Ya hizo el merge (7b5485b), subió el caché (fd3381c) y llevó varios arreglos a las pantallas nuevas y las pruebas v751 al prototipo (hasta 3e1f858); sus notas están en ${OUT}/UNION-v751.md y en ${OUT}/ (runall.sh, t0, t1, *.out). No rehagas el merge: revisá lo hecho, completá lo que falte de la lista de abajo, y terminá el informe. Pasos (si no estuviera hecho): en ${WT}, git merge claude/dreamy-faraday-wt46rh (estilo diff3). Resolvé cada conflicto a mano y anotá cómo. 0 marcadores al final, node --check del script pasa, 0 (?<. Después subí el caché de app/sw.js a homecoming-v7.52 (regla 3) en un commit aparte. Corré: invariantes.py, mathcheck.py, wiztest.py, hoytest.py, v725test.py, v727test.py, v729test.py, v734test.py, cuotastest.py, primerusotest.py, campostest.py (solo), achtest.py y v751test.py, una por una, y leé cada valor. Lo que falle por la unión, arreglalo en commits aparte (mensaje en español terminado con:\n${TRAILER}\n). Escribí ${OUT}/UNION-v751.md (conflictos y cómo, pruebas con valores, commits, lo que no pudiste conservar y por qué). Devolvé ruta, HEAD y LISTO o INCOMPLETO: motivo.`, { label: 'unir', phase: 'Unir v7.51' })
let madv = null
for (let r = 1; r <= 3; r++) {
  madv = await agent(`Sos ADVERSARIO de la unión de la v7.51 con el prototipo (ronda ${r}). ${MERGE_TASK}
${REGLAS} No hagas commits: probás y escribís.
Informe del integrador: ${OUT}/UNION-v751.md. Buscá: (1) arreglos de la v7.51 que se perdieron o quedaron a medias: para cada uno de los 46 ids de CIERRE.md más F1–F6, F8, F10, comprobá en el código y con su prueba de pruebas/v751/ o de ${SCR}/v751/cr/F*/prueba.py (pasales la ruta ${WT}/app/index.html o APP/APPDIR según el script) que sigue; (2) cambios del prototipo que la unión pisó (compará contra ${SCR}/proto/cierre/ y la sección 6l); (3) pruebas debilitadas (asserts o casos quitados: git diff de pruebas/ entre los dos padres del merge y HEAD); (4) paridad ES/EN y claves sin uso o faltantes; (5) la matemática: mathcheck.py y cuotastest.py. BLOQUEA: un arreglo perdido, un cambio del prototipo pisado, una prueba debilitada, una diferencia de números. Escribí ${OUT}/adversario-union-${r}.md y devolvé el objeto.`, { label: `adversario-union-${r}`, phase: 'Unir v7.51', schema: ADV })
  if (!madv || madv.ok || !madv.bloqueantes.length) break
  log(`unión, ronda ${r}: ${madv.bloqueantes.length} bloqueantes`)
  merge = await agent(`Sos el INTEGRADOR otra vez (arreglo ${r}). Bloqueantes del adversario: ${JSON.stringify(madv.bloqueantes)}. Informe: ${madv.informe}. ${MERGE_TASK}\n${REGLAS}\nReproducí, arreglá (un commit cada uno), demostralo; si uno es falso, demostralo y no lo cambies. Agregá «Ronda ${r}» a ${OUT}/UNION-v751.md. Devolvé ruta, HEAD y LISTO o INCOMPLETO.`, { label: `unir-arreglo-${r}`, phase: 'Unir v7.51' })
}
return { merge, madv }
}

// ---------- Recorrido ----------
const TWT = REPO + '/.claude/worktrees/tour'
const TOUT = SCR + '/proto/tour'
const VID = SCR + '/video-tour'
const TOUR_TASK = `Wilmer grabó el prototipo en su iPhone 17 Pro Max (app de Claude, artefacto publicado, modo oscuro) y dice: «el recorrido o tour sigue muy pulgoso: mirá cómo se comporta cuando hago scroll, eso se ve terrible porque se corre y se rompe. No quiero que eso pase; aprendé cómo solucionarlo para que el usuario tenga animaciones fluidas, las cajas no se muevan tanto, y que cuando muestra la caja de Tu plan muestre toda la cajita y no solo el monto. Sé que quiere destacarlo, pero quiero otras formas de destacar ese número cuando muestres esa caja.» Los cuadros de sus dos videos están en ${VID}/a/f*.png y ${VID}/b/f*.png (6 por segundo; hojas de contacto en ${VID}/hoja-*.png): MIRALOS antes de proponer nada. Lo que se ve: con el recorrido abierto la página se baja; el marco iluminado (#tourHole y los cuatro #tourB*) y la tarjeta (#tour) se quedan atrás y saltan, el marco termina alrededor de otra cosa, la tarjeta tapa lo que explica, al soltar vuelve de golpe; en Deudas el consejo «Tu plan» ilumina solo «₡520,000» y la tarjeta tapa el resto de la tarjeta del plan. El código: startTour, tourEl, tourPlace, tourBlock, tipsMaybe, TIPS y el addEventListener('scroll',…tourPlace) en app/index.html (líneas ~1700–1790 y el HTML de la línea ~430). Lo que se pide está en el spec 6l G de docs/HOMECOMING-v7-SPEC.md (léelo de la rama claude/dreamy-faraday-wt46rh: git show claude/dreamy-faraday-wt46rh:docs/HOMECOMING-v7-SPEC.md).`

async function tourChain() {
  const inv = await agent(`Sos INVESTIGADOR del recorrido de Homecoming. ${TOUR_TASK}
${REGLAS}
Hacé tres cosas y escribí ${TOUT}/INVESTIGACION.md:
1. Diagnóstico: mirá los cuadros (al menos las hojas de contacto y los cuadros donde se rompe) y leé el código actual (worktree ${WT}, solo lectura). Para cada síntoma del video, la causa en el código, con la línea y el número de cuadro del video. Ojo con lo que es propio de Safari en iPhone: desplazamiento con inercia que no avisa cada cuadro, barra de direcciones que cambia el alto, position:fixed dentro de un iframe, visualViewport.
2. Cómo lo resuelven otros: buscá en la web (WebSearch/WebFetch) cómo lo hacen driver.js, Shepherd, Intro.js, Reactour y el patrón de «spotlight»/coach marks en iOS y Android: si bloquean el desplazamiento, si el marco va pegado al contenido (position:absolute en el documento) o fijo, cómo evitan el salto, cómo animan (transform, FLIP, View Transitions), cómo eligen dónde va la tarjeta (arriba/abajo, voltear), qué hacen con lo iluminado más alto que la pantalla, y cómo lo prueban. Listá cada fuente con su enlace y evaluala (documentación oficial, código fuente, blog, foro; qué tan confiable).
3. Propuesta: el diseño concreto para esta app (sin librerías externas: la app es un solo archivo sin red), qué técnica para que nada se quede atrás (comparar al menos dos: bloquear el desplazamiento mientras el paso está abierto, o marco y tarjeta dentro del flujo del documento que se mueven con el contenido sin JavaScript al bajar), cómo animar entre pasos, dónde va la tarjeta, cómo se ilumina la tarjeta entera de «Tu plan» y las cuatro formas de destacar el monto (A subrayado que se dibuja una vez, B fondo de resaltador, C el monto crece un poco y vuelve, D etiqueta corta con flecha «Esto pagás al mes»; si encontrás una mejor, agregala como E), cómo se comporta con «reducir movimiento», a 320/390/430, de día y de noche, y cómo se prueba en Chromium imitando el desplazamiento táctil con inercia (CDP Input.synthesizeScrollGesture con gestureSourceType touch, o Input.dispatchTouchEvent) midiendo cuadro por cuadro (requestAnimationFrame) la distancia entre el marco y lo iluminado.
Devolvé un resumen de 10 líneas con la técnica elegida y por qué.`, { label: 'recorrido:investigar', phase: 'Recorrido' })

  const BUILD = `Construí el arreglo del recorrido según ${TOUT}/INVESTIGACION.md y el spec 6l G. ${TOUR_TASK}
Worktree: ${TWT}, rama proto/tour. Si no existe, creala desde la punta actual del prototipo: git -C ${REPO} worktree add -b proto/tour ${TWT} 3e1f858 (si la rama ya existe: git -C ${REPO} worktree add ${TWT} proto/tour). No toques ${WT}: ahí trabaja otro agente.
${REGLAS}
Lo que tiene que quedar:
- Ningún desfase entre el marco y lo iluminado mientras la pantalla se mueve con el dedo (inercia incluida) ni al soltar; ningún salto.
- Pasar de un paso a otro: el marco se desliza y cambia de tamaño (solo transform/opacity, 250–350 ms, curva suave); la tarjeta se desvanece y aparece en su lugar. Con prefers-reduced-motion, sin animación.
- La tarjeta del recorrido nunca tapa lo iluminado; si no cabe arriba ni abajo, lo iluminado arriba y la tarjeta abajo, fija.
- «Tu plan» (consejo de Deudas) ilumina la tarjeta entera. El monto se destaca con la forma elegida en localStorage 'homecoming.proto.resalte' = 'A'|'B'|'C'|'D'(|'E'); sin valor, 'A'. Es un selector SOLO del prototipo: ninguna frase visible nueva fuera de lo que piden las formas (la etiqueta de D va en I18N es y en, «Esto pagás al mes» / «This is what you pay each month»).
- Todos los pasos de Hoy y los consejos de las otras tres pestañas con el mismo comportamiento.
- No se rompe: el recorrido no se cierra al tocar una pestaña y vuelve si se cerró a medias (6l A, F2); Saltar y Siguiente a la vista; foco y lector de pantalla como en v7.51 (R10-04, R7-08); 0 errores de consola.
Escribí una prueba nueva pruebas/tourtest.py (assert, reloj fijo) que: con Input.synthesizeScrollGesture táctil a 320, 390 y 430, de día y de noche, mida en cada cuadro la distancia entre el marco y lo iluminado (máximo 1 px) y que la tarjeta no se monte sobre lo iluminado; que pase por todos los pasos y consejos; que en «Tu plan» la tarjeta entera quede dentro del marco; que cada forma A–D se vea (captura) y no tape nada; reduce-motion sin animación. Tiene que fallar con 3e1f858 y pasar con lo tuyo. Grabá videos cortos con Playwright (record_video_dir) del antes y el después haciendo scroll con el dedo en cada paso, y sacá cuadros a ${TOUT}/video/ (hay un ffmpeg en /usr/local/lib/python3.11/dist-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2). Capturas de cada forma A–D a 430 y 320, día y noche, en ${TOUT}/resalte/.
Corré invariantes.py, hoytest.py, v729test.py, primerusotest.py, achtest.py, botonestest.py, v751test.py (SOLO de las que toquen recorrido, foco o movimiento) y tourtest.py; leé cada valor. Un commit por cambio, en español, terminado con:\n${TRAILER}\nEscribí ${TOUT}/informe.md y devolvé ruta, commits y LISTO o INCOMPLETO.`
  let tb = await agent(`Sos CONSTRUCTOR. ${BUILD}`, { label: 'recorrido:construir', phase: 'Recorrido' })
  let tadv = null
  for (let r = 1; r <= 3; r++) {
    tadv = await agent(`Sos ADVERSARIO del arreglo del recorrido (ronda ${r}). Tu trabajo es hacer que se corra, salte, tape o se rompa. ${TOUR_TASK}
Construcción en ${TWT} (rama proto/tour); informe ${TOUT}/informe.md. ${REGLAS} No hagas commits.
Probá como Wilmer: scroll táctil con inercia (Input.synthesizeScrollGesture, varias velocidades, hacia arriba y abajo, a media animación entre pasos), a 320/390/430, día y noche, con «Tarjeta cara», «El de siempre» y una persona nueva, con la tarjeta del nombre arriba, con «Más abajo» visible, girando el teléfono (cambio de tamaño), con el teclado abierto en el campo del nombre, y dentro de un iframe aislado como el artefacto (usá ${SCR}/proto/pub/_probar.py como modelo: el prototipo corre dentro de un iframe). Medí cuadro por cuadro con requestAnimationFrame el desfase marco/iluminado y si la tarjeta tapa lo iluminado. Mirá los videos y capturas del constructor y hacé los tuyos. Revisá «Tu plan» entero y las formas A–D (¿se ven en las dos claridades? ¿la D tapa algo a 320?). Revisá que no se haya debilitado ninguna prueba. BLOQUEA: cualquier desfase visible (>2 px) o salto, una tarjeta que tapa lo iluminado, un paso al que no se llega, error de consola, prueba debilitada. Escribí ${TOUT}/adversario-${r}.md y devolvé el objeto.`, { label: `recorrido:adversario-${r}`, phase: 'Recorrido', schema: ADV })
    if (!tadv || tadv.ok || !tadv.bloqueantes.length) break
    log(`recorrido, ronda ${r}: ${tadv.bloqueantes.length} bloqueantes`)
    tb = await agent(`Sos el CONSTRUCTOR otra vez (arreglo ${r}). Bloqueantes: ${JSON.stringify(tadv.bloqueantes)}. Informe: ${tadv.informe}. ${BUILD}\nReproducí cada uno, arreglalo y demostralo; si uno es falso, demostralo. Agregá «Ronda ${r}» al informe.`, { label: `recorrido:arreglar-${r}`, phase: 'Recorrido' })
  }
  return { inv, tb, tadv }
}

const [M, T] = await parallel([() => mergeChain(), () => tourChain()])
const merge = M && M.merge, madv = M && M.madv

phase('Unir recorrido')
const tjoin = await agent(`Sos INTEGRADOR del arreglo del recorrido. Traé la rama proto/tour (worktree ${TWT}, informe ${TOUT}/informe.md) a proto/union (worktree ${WT}, que ya tiene la v7.51; informe ${OUT}/UNION-v751.md). En ${WT}: git merge proto/tour. Resolvé conflictos conservando las dos intenciones. ${REGLAS} Después corré tourtest.py, invariantes.py, hoytest.py, v729test.py, primerusotest.py, achtest.py, botonestest.py y v751test.py una por una y leé cada valor. Arreglos en commits aparte (trailer:\n${TRAILER}\n). Escribí ${OUT}/UNION-recorrido.md y devolvé ruta, HEAD y LISTO o INCOMPLETO.`, { label: 'unir-recorrido', phase: 'Unir recorrido' })

// ---------- 2. Suite ----------
phase('Suite')
const suite = await agent(`Corré la SUITE COMPLETA del prototipo en ${WT} (rama proto/union, HEAD actual), una prueba a la vez (no en paralelo), sin cambiar código. ${REGLAS} Todas las de la lista de CLAUDE.md de ese worktree, más cuotastest.py y primerusotest.py. Para cada una: código de salida, tiempo y lo leído (cada false explicado: esperado o no; cada lista de errores vacía o no). Si una falla, decí si es de la unión o venía de antes. Escribí ${OUT}/SUITE.md y devolvé un resumen corto: cuántas pasan, cuáles fallan y por qué.`, { label: 'suite', phase: 'Suite' })

// ---------- 3. Personas ----------
phase('Personas')
const PERS = args.personas
const TAREAS = `Tareas (en este orden, cada una desde donde quedó la anterior salvo que se diga):
T0 · Primer uso: abrí la app nueva con el teléfono en inglés (contexto de Playwright con locale en-US). Completá la bienvenida con tus propios números aproximados (lo que te entra, lo que debés, lo que pagás al mes). Medí: ¿en qué idioma salió?, ¿encontraste cómo cambiarlo?, ¿la pregunta del ingreso calza con tu vida?, ¿qué número te dio y lo entendiste?
T1 · El recorrido: seguilo o saltalo como lo haría tu persona. ¿Viste «Saltar» y «Siguiente»? Tocá una pestaña a media guía: ¿qué pasó?
T2 · En Hoy, sin tocar nada: ¿cuánto te toca pagar ahora, a qué deuda y para cuándo? ¿Sabés que la pantalla sigue hacia abajo?
T3 · Anotá ese pago con «Ya pagué». ¿Qué te confirmó la app?
T4 · Te cayeron ₡50,000 de un trabajo extra: anotalos. ¿Dónde lo buscaste primero?
T5 · Armá tu plan con tus deudas reales de tu perfil (si tenés una sola deuda, decilo: el paso de elegir no sale). En el paso de elegir por cuál empezar: ¿qué te sugiere, por qué, y cómo elegirías la otra?
T6 · ¿Qué es «cuota» y qué es «mínimo» en tus deudas? ¿Dónde lo dice?
T7 · Anotá una compra a cuotas (si tu perfil no tiene, inventá una tele de ₡20,000 al mes con 10 cuotas). ¿Entendiste las tres cajas? ¿Dónde aparece después?
T8 · Cambiá tu día de pago en Ajustes. Después cambiá el idioma y volvelo a poner.
T9 · Sin leer el nombre de la pestaña: ¿qué es el dibujito de «Tu plata»? Cambiá la moneda a dólares en Ajustes → Más: ¿cambió algo en el dibujito?
T10 · En Progreso: ¿cuántas horas llevás de vuelta, cuál es tu próximo sticker y cuánto has pagado del total?
T11 · El recorrido y los consejos: durante el recorrido de Hoy y el consejo de Deudas, bajá la pantalla con el dedo como lo haría tu persona. ¿Se movió algo raro, se tapó algo, saltó? En el consejo «Tu plan» de Deudas, ¿qué número es tu pago al mes? Mirá las cuatro formas de destacarlo (capturas en ${SCR}/proto/tour/resalte/; o poné localStorage 'homecoming.proto.resalte' en A, B, C y D y volvé a ver el consejo): ¿cuál entendés sin leer y por qué?
Para cada tarea: logrado (sí / a medias / no), toques (contados con el log de tu script), toques perdidos, dónde buscó primero, palabras que lo trabaron (textuales), y una cita en primera persona.`
const PERS_SCHEMA = { type: 'object', properties: {
  id: { type: 'string' }, nombre: { type: 'string' },
  tareas: { type: 'array', items: { type: 'object', properties: { t: { type: 'string' }, logrado: { type: 'string', enum: ['si', 'a medias', 'no', 'no aplica'] }, toques: { type: 'number' }, perdidos: { type: 'number' }, trabas: { type: 'array', items: { type: 'string' } }, cita: { type: 'string' } }, required: ['t', 'logrado', 'toques', 'perdidos', 'trabas', 'cita'] } },
  lo_mejor: { type: 'string' }, lo_peor: { type: 'string' },
  intuitivo: { type: 'number', description: '1 a 5: ¿supo qué hacer sin leer?' },
  usaria: { type: 'string', enum: ['si', 'quiza', 'no'] },
  citas: { type: 'array', items: { type: 'string' } },
  supuestos: { type: 'string', description: 'qué parte de tu juicio es suposición del modelo y no de la persona' },
  informe: { type: 'string' },
}, required: ['id', 'nombre', 'tareas', 'lo_mejor', 'lo_peor', 'intuitivo', 'usaria', 'citas', 'supuestos', 'informe'] }
const per = await parallel(PERS.map(p => () => agent(`Hacé de esta persona y usá el PROTOTIPO de Homecoming de verdad, con Playwright (no mires el código antes de terminar las tareas; solo capturas y lo que ves): ${JSON.stringify(p)}.
Prototipo: ${WT}/app/index.html (abrilo con file://; teléfono de 390×844 a 2×, salvo que tu persona use letra grande o un teléfono chico: entonces 320×568; T1 usa 430×932, que es su iPhone 17 Pro Max; T2 usa 390×844 y toca rápido). Reloj fijo 2026-10-15 10:00 -06:00. Guardá tu script en ${OUT}/personas/${p.id}/pasos.py, capturas ${OUT}/personas/${p.id}/NN-*.png y un log de toques.
${TAREAS}
Mantenete en el personaje: si tu persona no toca lo que no entiende, no lo toques; si lee poco, no leas los textos largos. Contá los toques de verdad. Al final, fuera del personaje: qué parte de tu juicio es suposición del modelo, y qué viste que una persona real probablemente no vería (o al revés).
${REGLAS}
Escribí ${OUT}/personas/${p.id}/informe.md con todo y devolvé el objeto.`, { label: `persona:${p.id}`, phase: 'Personas', schema: PERS_SCHEMA })))

// ---------- 4. Adversarios por frente ----------
phase('Adversarios')
const FRENTES = [
  { id: 'letra', q: 'F1 letra B: nada bajo 14 px, gris solo en rótulos, 17 de lectura, 22 títulos; «Cambiar mi pago» y «¿Y si…?» en columna; la nota del 20 % supuesto. Probá a 320 de noche, con nombres largos, en inglés, con seis deudas.' },
  { id: 'primer-uso', q: 'F2 primer uso: español por defecto con la píldora del idioma siempre a la vista; «Más abajo» que no tape botones; el recorrido que no se rompe al tocar una pestaña y vuelve si se cerró a medias; la pregunta 3 sin «salario neto»; el nombre preguntado al llegar a Hoy. Probá recargando a media bienvenida, con teléfono en inglés, a 320, sin salario (renta, pensión).' },
  { id: 'nombres', q: 'F3 nombres: «cuota» en préstamos y compras a cuotas, «mínimo» en tarjetas, «pagos» para varias; horas solo en Hoy y Progreso; «toca pagar el X» y «día de pago»; Tu plan con tres filas. Buscá en TODAS las pantallas y hojas, ES y EN, cualquier palabra vieja o mezclada, y frases falsas con una sola deuda, todo pagado, todo en cero o seis deudas.' },
  { id: 'una-cosa', q: 'F4 Hoy A (primero el pago, ¿Te cayó plata extra?, tarjetas chicas), Progreso B (los dos que siguen), Camino C (Te sugiero… Dale; al revisar arranca tu camino, 6e7 A), puerta única. Probá con una deuda, con seis, con todo pagado, con 0 pagos, con pago apretado (No alcanza), a 320 de noche; ¿la acción principal se ve sin bajar? ¿alguna puerta no lleva a nada?' },
  { id: 'ajustes', q: 'F5 Ajustes B: idioma y tema arriba, tus números con un Guardar, «Tu respaldo ›» sin estado, «Más ›» con Borrar todo en rojo de último. Probá a 320, con respaldo encendido (servidor/local.mjs), cambiando moneda, cargando ejemplos, borrando todo; ¿se pierde algo que antes estaba?' },
  { id: 'tu-plata', q: 'F6 ícono de la bolsa con el símbolo de la moneda (₡→¢, $, €, £, ¥, MX$→$, otra moneda rara): de día y de noche, activa y apagada, a 26 px; ¿se confunde con otra pestaña? ¿el lector de pantalla lo lee bien?' },
  { id: 'recorrido', q: 'El recorrido y los consejos (spec 6l G): con scroll táctil con inercia, a media animación, girando, con teclado abierto y dentro de un iframe como el artefacto; ¿algo se corre, salta o tapa? ¿«Tu plan» se ve entero? ¿las formas A–D del monto se ven y no tapan nada?' },
  { id: 'cuotas', q: 'Compra a cuotas: tres cajas, saldo derivado, tasa 0, D1 (lo de más no va a una compra a cuotas mientras haya deuda con intereses), grupo en Deudas, aviso en Hoy, okShared/okFile/respaldo/CSV/.ics. Probá con 8 compras, una que termina este mes, pagada a medias, solo compras a cuotas, una cuota dentro del mínimo de la tarjeta, archivos viejos sin el tipo. La matemática tiene que cuadrar en todas las pantallas.' },
]
const advs = await parallel(FRENTES.map(f => () => agent(`Sos ADVERSARIO del frente «${f.id}» del prototipo de Homecoming. Tu trabajo es hacer que la opción falle de verdad, en el prototipo: ${f.q}
Prototipo: ${WT}/app/index.html (rama proto/union, ya unida con la v7.51). Para comparar, la v7.51 sin prototipo: git -C ${WT} show claude/dreamy-faraday-wt46rh:app/index.html > ${OUT}/adv/${f.id}/v751.html.
${REGLAS} No hagas commits.
Cada hallazgo con cómo reproducirlo, captura en ${OUT}/adv/${f.id}/ y si es BLOQUEA (rompe algo, dice algo falso, deja a alguien sin salida, números distintos entre pantallas) o MENOR. Separá lo que es del prototipo de lo que ya pasaba en la v7.51. Escribí ${OUT}/adv/${f.id}/informe.md y devolvé el objeto.`, { label: `adversario:${f.id}`, phase: 'Adversarios', schema: ADV })))

// ---------- 5. Medir ----------
phase('Medir')
const medir = await agent(`Sos MEDIDOR. Repetí la medición de la fase 1 de simplificar sobre la v7.51 y sobre el prototipo, con los mismos scripts y criterios: ${SCR}/simplificar/m1-inventario, m3-primer-uso, m4-lectura y sus verificaciones v1, v3, v4 (léelas para usar el mismo método). Versiones: v7.51 = git -C ${WT} show claude/dreamy-faraday-wt46rh:app/index.html; prototipo = ${WT}/app/index.html.
Medí, con el perfil de la tester (renta, préstamo familiar, una deuda) y con «Tarjeta cara»: palabras que lee una persona nueva antes de hacer nada (bienvenida + Hoy + recorrido); palabras hasta anotar el primer pago y pantallas y decisiones; % de palabras bajo 16 px y bajo 14 px; % de texto gris; tamaños distintos de letra; Hoy a 320 en pantallas de alto y cuántas cifras compiten al abrir; Progreso a 320 en pantallas (persona nueva y con ejemplo); palabras del paso de elegir por cuál empezar; cuántos nombres distintos tiene «mínimo/cuota», las horas y el ahorro; si «Español» se ve sin bajar; si el recorrido sobrevive a tocar una pestaña. Una tabla antes/después con la diferencia, y la nota de qué no se puede comparar.
${REGLAS} Escribí ${OUT}/MEDICION.md y devolvé la tabla en Markdown.`, { label: 'medir', phase: 'Medir' })

// ---------- 6. Síntesis ----------
phase('Síntesis')
const sint = await agent(`Sos SINTETIZADOR para Wilmer (dueño del producto; español de Costa Rica con voseo, frases cortas, honesto). Juntá:
- Personas: ${JSON.stringify(per.filter(Boolean).map(x => ({ id: x.id, nombre: x.nombre, intuitivo: x.intuitivo, usaria: x.usaria, tareas: x.tareas.map(t => [t.t, t.logrado, t.toques, t.perdidos]), lo_mejor: x.lo_mejor, lo_peor: x.lo_peor })))}. Informes en ${OUT}/personas/*/informe.md (leé completos los de T1 y T2).
- Adversarios por frente: ${JSON.stringify(advs.filter(Boolean).map(a => ({ ok: a.ok, bloqueantes: a.bloqueantes.map(b => b.titulo), informe: a.informe })))}.
- Recorrido: investigación ${SCR}/proto/tour/INVESTIGACION.md, informe ${SCR}/proto/tour/informe.md, adversarios ${SCR}/proto/tour/adversario-*.md, capturas ${SCR}/proto/tour/resalte/ y lo que dijeron las personas en T11 (cuál forma de destacar el monto entienden).
- Medición: ${OUT}/MEDICION.md. Suite: ${OUT}/SUITE.md. Unión: ${OUT}/UNION-v751.md.
- Las maquetas de lo que Wilmer todavía elige (spec 6l B.3–B.5): ${SCR}/proto/maquetas/{camino,ajustes,cuotas}/informe.md.
- La sesión real: ${REPO}/docs/investigacion/2026-09-30/simplificar/00-sesion-beta-tester.md.
Escribí ${OUT}/SINTESIS.md con: (a) en una pantalla, qué mejoró y qué no respecto de lo que le pasó a la tester real, golpe por golpe (los 8 de la sesión); (b) tabla de tareas por persona; (c) lo que rompieron los adversarios, separado entre bloquea / menor / ya pasaba; (d) la medición antes/después; (e) lo que Wilmer decide ahora, con una recomendación aparte y su confianza; (f) qué sigue siendo simulación. Y ${OUT}/datos.json con: personas (id, nombre, edad, perfil, intuitivo, usaria, tareas[{t,logrado,toques,perdidos,trabas,cita}], citas, lo_mejor, lo_peor, supuestos), frentes (id, ok, bloqueantes[], menores[]), medicion (filas [{que, v751, proto, nota}]), golpes (los 8 de la sesión con antes/después y si quedó resuelto, a medias o no), decisiones ([{id, pregunta, opciones, recomendacion, confianza}]), resalte ({A:{prefieren:[ids], dicen:[citas]}, B:…, C:…, D:…}). Devolvé un resumen de 10 líneas.`, { label: 'sintesis', phase: 'Síntesis' })

return { merge, madv, recorrido: T, tjoin, suite, personas: per, adversarios: advs, medir, sint }
