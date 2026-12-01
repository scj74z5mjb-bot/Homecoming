# Encargo: corregir la maqueta, la prueba y la página de «El plan primero» (14 nov 2026, 08:00Z)

Wil votó «El plan primero» a las 07:39:37Z (tarjeta cmsg_0133ZathTTJuAGqCPyYETvPG1u36QoVH2bmGzP9g6GfSq8). Una segunda revisión encontró errores. Ya se le dijo a Wil (08:00Z) que hay tres errores y que se corrigen antes de pasar a construcción. Tu trabajo es corregirlos y dejar todo listo para que el hilo de diseño lo publique. NO publicás nada, NO le escribís a Wil, NO hacés commits.

## Leé primero
1. `/mnt/project-files/diseno/v8-piloto/tanda5/LEEME-REACOMODO.md` y `/mnt/project-files/diseno/v8-piloto/tanda1/LEEME-AGENTES.md` (reglas de la carpeta compartida, de `app/index.html` y de las maquetas).
2. `NOTAS.md` de esta carpeta (historia de la maqueta).
3. `reac.js`, `reac.css`, `probar.js` de esta carpeta; `../pagina-revisar/revisar.json`, `armar.sh`, `imagenes.sh`, `grabar.js`.
4. Los hallazgos completos: el archivo `/root/.claude/projects/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/subagents/workflows/wf_3ed1e452-f34/journal.jsonl` (JSON por línea; los `type:"started"` traen `label` y `key`; los `type:"result"` traen `result`). Te interesan los `label` que contienen `revisar:` (buscar y verificar). Algunos pueden no haber llegado todavía: volvé a leer el archivo antes de terminar y corregí también lo que un «verificar» confirme. Los scripts del revisor están en `$HC_SCRATCH/rev-wf/reac/` (`r1.js` a `r4.js`): sirven para reproducir.

## Reglas duras
- `export HC_SCRATCH=/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad` al inicio de cada comando. Correr node con ruta absoluta desde `/home/user` (con `cd` a la carpeta compartida falla con `uv_cwd`).
- NUNCA leer ni imprimir la línea `const WEBP=` de `app/index.html` (para leer la v8 usá `$HC_SCRATCH/idx-v8-leer.html`), ni líneas `@font-face` con base64, ni hacer `cat` de páginas armadas.
- NUNCA `pkill`, `killall` ni matar procesos que no lanzaste: hay otras pruebas corriendo en esta máquina. Cerrá solo tu navegador y tu servidor. No uses los puertos 8141, 8142, 8143, 8151, 8152, 8161, 8162, 8171, 8172, 8181, 8182 si no son los de esta carpeta (mirá `h.js` o lo que use `probar.js`; si comparte puerto con otra carpeta, usá uno propio, por ejemplo 8191/8192).
- Carpeta compartida: rutas con barra final, no buscar en toda la carpeta, esperar unos 10 s antes de releer un archivo recién escrito. Antes de cambiar un archivo, copia de respaldo en `$HC_SCRATCH/resp-revisar-0800/`.
- Texto visible: solo frases que YA existen en el diccionario de la app (ES y EN). Si una corrección pide texto nuevo, NO lo inventes: dejalo anotado como pregunta para Wil.
- Datos de ejemplo sin marcas («Préstamo personal», no «Préstamo Popular»).
- Español de Costa Rica, frases cortas y literales, sin rayas largas ni cadenas de flechas.

## Qué corregir en la capa (`reac.js`, solo `data-reac="plan-primero"`)
1. **Atrás del teléfono (historial).** Hoy `navLevels()` cuenta `1 + wiz.step`, así que el resumen queda 6 niveles adentro y el gesto de atrás recorre los pasos 4, 3, 2, 1, 0 sin preguntar. Tiene que quedar así, que es lo que se le va a pedir a construcción: (a) el resumen abierto al revisar es UN nivel; (b) lo que se abre desde el resumen (ahorro con «Cambiar», elegir camino, una deuda, agregar deuda) es un nivel más; (c) atrás del teléfono en el resumen hace lo mismo que «‹ Atrás» del resumen (`salir`: sale; con un cambio sin guardar pregunta «¿Salir sin guardar?»; si la pregunta queda abierta el ciclo de `popstate` se corta devolviendo `false`, como hace Ajustes en `navBackOne`); (d) atrás del teléfono en la pregunta del ahorro o en elegir camino hace lo mismo que su «‹ Atrás» (`alResumen`, guarda lo escrito); (e) la consulta `dosCaminos` (pinta el paso 4 y vuelve) no deja entradas en el historial. En la maqueta se puede envolver `navLevels` y `navBackOne` (son funciones globales; el `popstate` de la app las busca por nombre al llamar). Leé `navSync`, `navBackOne` y el `popstate` en `$HC_SCRATCH/idx-v8-leer.html` (líneas ~4474 a ~4508).
2. **«Guardar cambios» sin cambios.** `foto()` compara los objetos enteros; el formulario de la app agrega `onb:false` y `aprUnknown:false` aunque no se toque nada. La comparación tiene que tratar igual un campo ausente y uno en `false`, `null`, `undefined` o `''`. Un cambio de verdad (nombre, saldo, tasa, pago, `aprUnknown` de `true` a `false`) sí tiene que contar.
3. **Dos botones «Guardar cambios».** En el formulario de una deuda abierta DESDE el resumen al revisar, el botón que hoy dice «Guardar cambios» (`wz_save_edit`) solo vuelve al resumen. Ponerle «Volver a tu plan» (`wz_back_plan`), como ya se hizo en la pregunta del ahorro. «Cancelar» queda igual. La primera vez (sin `_rv0`) no se toca.

## Qué corregir en la prueba (`probar.js`)
- Reglas nuevas: abrir una deuda y cerrarla sin tocar nada deja «Listo» y «‹ Atrás» no pregunta; el botón del formulario de la deuda dice «Volver a tu plan» al revisar y «Guardar cambios» la primera vez; el historial crece UN nivel al abrir el resumen desde el botón real de Deudas; `page.goBack()` en el resumen sin cambios sale en un gesto; con un cambio pregunta «¿Salir sin guardar?»; `page.goBack()` en la pregunta del ahorro vuelve al resumen con lo escrito.
- Un sabotaje por cada regla nueva y por cada cosa nueva que no tenía sabotaje propio («Listo», fila «Ahorro al mes ₡0», «Volver a tu plan», «‹ Atrás» del ahorro guarda lo escrito). Cada sabotaje tiene que verse fallar en SU regla.
- Los sabotajes corren en todos los casos (incluido `sin-ahorro`) y al menos a 440 y 320.
- Quitar el código muerto (`G0`, `GV8`) o usarlo.
- Corrida completa y sabotajes: registros en esta carpeta (`probar-salida.log`, `probar-fallaN.log`), con la hora real (`date -u`).

## Qué corregir en la página (`../pagina-revisar/revisar.json`; armar con `bash armar.sh`)
- El punto del gesto de atrás: decir lo que hace AHORA la maqueta (lo de arriba) y que al construirlo tiene que quedar así. Decir con claridad que la versión que Wil vio decía otra cosa y estaba mal.
- Decir a dónde llevan «Listo» (sale a Deudas sin aviso) y «Guardar cambios» (guarda, va a Deudas y sale el aviso «Tu plan está listo.»).
- El conteo de frases que ya existen en lugar nuevo: contarlas bien (incluye «Cambiar» en dos lugares nuevos, «Salir», «Seguir aquí», «Volver a tu plan» ahora también en el formulario de la deuda).
- La contradicción sobre recargar: el revisor lo probó en Chromium (vuelve al resumen y mantiene «Guardar cambios»). Decir «probado en Chromium, no comprobado en iPhone» y agregar la regla a la prueba si no está.
- La línea de la prueba, con los números nuevos. La línea de la revisión: decir que hubo una segunda revisión, qué encontró y que está corregido.
- Una sección corta arriba: «Qué cambió desde que la viste» (tres puntos, con imagen antes y después EN UNA imagen con rótulos adentro para el botón «Volver a tu plan» del formulario de la deuda).
- Volver a grabar el video (`grabar.js`) si algún cuadro muestra algo que ya no es así (el formulario de la deuda con «Guardar cambios»). Mirar los cuadros exportados antes de dar el video por bueno.
- Mirar la página armada a 440 de ancho con `node $HC_SCRATCH/claros/pag/ver-local.js <ruta absoluta del html>` desde una carpeta de scratch y leer las imágenes.

## Qué entregar (informe final, en texto)
- Qué cambió en cada archivo, con el antes y el después de cada regla.
- Resultado de la corrida completa («X de Y» por regla) y de cada sabotaje.
- Lo que NO se pudo hacer, lo no comprobado (iPhone, Safari, lector de pantalla) y cualquier pregunta que necesite voto de Wil (texto nuevo, comportamiento nuevo).
- Actualizá `NOTAS.md` con un bloque «Corrección tras la segunda revisión» y la hora.
