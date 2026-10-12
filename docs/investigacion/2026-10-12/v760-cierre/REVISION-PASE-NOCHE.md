# Revisión del pase de la app (commit af205b4), 12 oct 2026

Revisor: `revisor-entrega` (otro modelo que el autor). Solo informa.

## Qué revisé y cuándo
- Entrega: `docs/handoff/2026-10-12-app-noche.md`, línea 4 de `docs/ESTADO.md` y `docs/MEMORIA-CORTA.md`, tal como quedaron en af205b4 (20:50 UTC).
- Empecé a las ~21:05 UTC. **El repo se movió mientras revisaba:**
  - `claude/dreamy-faraday-wt46rh` pasó de af205b4 a 0743485 (el chat nuevo ya escribió: 646cd33, 78effa3, ee16ede, 0743485).
  - `origin/proto/v760` pasó de 12c5d36 a de7990f (d02b2a8 y el CIERRE.md llegaron mientras tanto).
  - `origin/claude/tablero` y `origin/claude/investigacion-finerd` también avanzaron.
  - Donde importa, leí af205b4 con `git show af205b4:ruta`, no el árbol de trabajo.
- Lo que toqué: ningún archivo del repo, ningún commit, ningún push. **Sí hice un `git fetch --depth=50 origin proto/v760`** (para ver de7990f): movió `refs/remotes/origin/proto/v760` de 12c5d36 a de7990f y agregó una línea a `.git/shallow` (3 a 4). Lo digo porque me pediste no cambiar nada y esto es un cambio de refs, no de archivos.
- Lo demás lo hice en el scratchpad: un repo bare aparte (`rem/r2.git`, con los objetos del clon como alternates), `git archive` de proto/v760 (`v760/`), de la página (`pp/`) y de mathcheck (`mc/`).

## Veredicto
**Se puede entregar diciendo X.** X son estas cuatro cosas (y corregir los textos):
1. Las 12 pruebas del foco 2 no corren tal cual: no están en la rama de trabajo y `v760d.py` y `v760fix.py` piden WebKit, que este contenedor no tiene.
2. ESTADO línea 4 sigue con frases viejas que chocan con git (la memoria corta ya se arregló en 78effa3 y 0743485).
3. Falta H1 («twice a month» y las otras piezas del libro de Diseño).
4. El rango `ec00de9..f45a629` que escribe ESTADO da 8 commits y deja fuera H10.

Lo que el handoff dice de commits, rutas, citas de Wilmer y del sitio publicado es cierto. Eso lo comprobé una por una (abajo).

## Punto por punto

| # | Punto | Resultado |
|---|---|---|
| 1 | Commits, rangos, ramas | **bien**, con tres matices (9 inclusivo; 12c5d36 y dos más; `..` da 8) |
| 2 | CIERRE.md y cómo saber si el agente murió | **mal** (la regla «si no está, murió» no sirvió; el informe llegó 25 min después) |
| 3 | Las 12 pruebas existen en `origin/proto/v760:pruebas/` | **bien** (existen), pero **mal** en cómo se corren (WebKit; no están en la rama de trabajo) |
| 4 | Rutas citadas | **bien**, salvo «la revisión de la tanda 2» (no existe como archivo) |
| 5 | Tanda 2 = p6, p8, p9 | **bien** |
| 6 | Auditoría de decisiones | **bien** (las citas están donde dice), con un hueco: p0/p2 no tienen cómo llegar al libro |
| 7 | Memoria corta y encabezado de ESTADO al día | **mal** en af205b4. Memoria corta ya corregida en HEAD; ESTADO línea 4, no |
| 8 | Lo que falta en el handoff | **mal**: H1 y otras cosas (lista abajo) |
| 9 | Privacidad y reglas | **mal** en una cosa: «el nombre de un modelo» dos veces en el handoff, que dice no traer nombres de modelos. Lo demás **bien** |

## 1. Commits, rangos y ramas

**Rango.** `git rev-list --count ec00de9..f45a629` da **8**. `ec00de9^..f45a629` da **9**. El handoff dice «9 commits, de ec00de9 a f45a629» (inclusivo): es verdad. ESTADO línea 4 escribe `(ec00de9..f45a629)` con dos puntos: con eso git deja afuera ec00de9, que es H10, el arreglo del ×1000. Es el mismo error del 5 oct («12 commits» que eran 11): contar a mano. Hoy, `b4fff4e..origin/proto/v760` da 12.

**Qué hace cada uno** (todos de 12 oct, verifiqué cada mensaje y `--stat`):

| Commit | Qué hace |
|---|---|
| ec00de9 | H10: dato guardado con 3 decimales («99.999») ya no cambia al abrir y guardar (`numK`, `data-n`, `data-nt`); `v760d.py` x1 |
| 8a30e04 | H8: dentro de los céntimos de un dato, un número tecleado no entra (x2) |
| caf1240 | H9: seleccionar todo y escribir «.505» vuelve a P8 b (x3) |
| abcce4a | H6a: el paso 5 dice a qué deuda pasa la plata según el motor, no según `rank` (x4) |
| 31710a0 | H6a (pruebas viejas): 3 controles de `v760b.py` esperaban el «pasan a» falso |
| 3571308 | H6b: con «Faltan de anotar» y solo cuotas, el paso 5 empieza por «Faltan de anotar» (x5) |
| 3100087 | recibo del paso 5 a 20 px de «Así arrancás» (x6) |
| 16b1b90 | `mathcheck.py` con Python 3.12+ (`int(m//1000)`) |
| f45a629 | `margenestest.py` y `botonestest.py` llegan de verdad al paso 5 (x8) |

La lista del handoff nombra 8 cosas para 9 commits porque junta 31710a0 con H6a. Está bien.

**Python 3.13.** Comprobé que el arreglo hacía falta: `mathcheck.py` de b4fff4e en este contenedor (Python 3.13.16) muere con `TypeError: 'float' object cannot be interpreted as an integer`. Con la punta (12c5d36) corrió completo: `mismatches` 0 (240), `new_mismatches` {} (400), `hits_mismatches` 0, `d1`, `cuotas`, `plan_end` y `split_sum` en 0, rc 0.

**12c5d36 (el «commit de más»).** Toca solo `pruebas/v760d.py` (+27/−15). No cambia la app. Sí cambia qué quiere decir «v760d pasa»: ahora los errores de consola de todo el caso cuentan. Corrí `v760d.py` con 12c5d36 solo en Chromium: 9 casos, 0 con problema.
Después llegaron d02b2a8 (cambia `app/index.html`: `field()` arma el texto una vez; dice «sin cambio de comportamiento») y de7990f (el informe). El rango que debe revisar `revisor-entrega` es `b4fff4e..origin/proto/v760` y ya incluye todo.

**d525276 (lo publicado en `beta-prueba`).** Lo comprobé en el lugar real, con curl a `https://beta-prueba--nacatamal.netlify.app`: `sw.js` dice `homecoming-v7.59.1`; `x-robots-tag: noindex`; `presupuesto.html` 404; `x-hc-boveda: boveda-prueba`; y el `index.html` publicado tiene el mismo sha256 que `git show d525276:app/index.html`. `git ls-remote` da d525276 como punta de `beta-prueba`. **Bien.**
Pero: **d525276 no existe como objeto en el clon** (`git cat-file -t d525276` → «Not a valid object name»), porque `origin/beta-prueba` no está bajada. El handoff no dice `git fetch origin beta-prueba`. El clon es superficial (`.git/shallow` lista 5f6f466, 97cb05e, c239c1e).

**b4fff4e, 46d8af1, 3caaa1d.** Existen y dicen lo que se dice.
- b4fff4e: «D3 (arreglo)…», 8 oct, punta de v7.60b; ancestro de proto/v760.
- 46d8af1: «CLAUDE.md: v760test dice que P8 b vale en todas las monedas». `46d8af1..b4fff4e` son 8 commits; el ADVERSARIO dice «punta b4fff4e contra base 46d8af1».
- 3caaa1d: «Spec: orden de versiones de la v7.61 a la beta (Wilmer, 12 oct: «A»)». El spec trae «Orden de construcción» en la línea 1900 (en af205b4) con la tabla de v7.61 a v7.74.

**«f5db83f no existe».** Cierto en este clon (`git cat-file -t` falla). Bajé a un repo aparte los 19 heads del remoto: tampoco está. La bajada tuvo un error de lectura de un objeto de una frontera superficial (c823df7); no toca estas ramas, pero no puedo jurar que la prueba sea completa. Lo más probable: era un commit local de la máquina vieja que nunca se subió. **Bien.**
Ojo: ESTADO línea 4 sigue diciendo «Unión en `beta-prueba` hecha en local (f5db83f, sw v7.60), sin subir». Choca con el handoff.

**Unión en `beta-prueba` (foco 3), probada en el repo aparte.** `git merge-tree` de `proto/v760` (12c5d36) sobre `beta-prueba` (d525276), base 46f5f1d:
- Choques: **solo `CLAUDE.md`** (ambos lados agregan líneas de pruebas: hay que conservar las dos series, `zoomtest`/`flechatest` y `v760*`) y **`app/sw.js`** (`homecoming-v7.59.1` contra `homecoming-v7.60`).
- `app/index.html` se une sin choque y queda **idéntico byte a byte** al de proto/v760.
- `app/presupuesto.html` no vuelve (no está en la unión); el `noindex` de `netlify.toml` se queda.
- El handoff no menciona los dos choques. El 5 oct la unión dejó CLAUDE.md sin una línea de pruebas (registro 7b): este es el mismo riesgo.

## 2. CIERRE.md y el agente

- A las 21:08 UTC no existía en `origin/proto/v760`. Hoy sí: `de7990f` (21:15 UTC), en la ruta exacta que el handoff dice. El chat nuevo ya lo copió (0743485).
- **Forma de saber si el agente murió:** el handoff solo dice «si no está, el agente murió con la sesión vieja». Eso es la ausencia de un archivo: no da hora límite, ni id del agente o workflow, ni qué mirar en git. En este caso la regla habría dado falso: 12c5d36 (20:58), d02b2a8 (21:10) y de7990f (21:15) salieron **después** del handoff (20:50). Los tres llevan el `Claude-Session` de la sesión vieja (`session_01LhMkep…`, la misma de af205b4; lo verifiqué en cada uno).
- Riesgo que el handoff no dice: mientras el agente vive sigue empujando a `proto/v760`. Quien revise `b4fff4e..origin/proto/v760` revisa un blanco que se mueve, y dos escritores en la misma rama chocan. Habría que decir «no empujes a `proto/v760` hasta que llegue CIERRE.md o pasen N minutos sin commits».
- Los otros cuatro informes del cierre viven en la rama de trabajo (`docs/investigacion/2026-10-12/v760-cierre/`, commit f62d5d3); el CIERRE.md nació en `proto/v760`. El handoff no dice que hay que copiarlo (el chat nuevo lo hizo).
- **H10 «¿ya pasaba en la v7.59.1 publicada?»** Sí, y lo comprobé aparte: `numS('99.999')` da 99999 tanto con la función de d525276 como con la de proto/v760 (`/^\d{1,3}(\.\d{3})+$/` quita los puntos). El CIERRE dice lo mismo: «Ya pagué», Lo básico, el ahorro del paso 3 y la hoja de la cuota ya lo hacían; Armá tu plan solo redondeaba a dos decimales. No corrí el recorrido completo en la app publicada.

## 3. Las 12 pruebas

Existen las 12 en `origin/proto/v760:pruebas/` (`git cat-file -e`). **Pero:**
- **No están en la rama de trabajo.** `HEAD` no tiene `v760d.py`, `v760b.py`, `v760c.py`, `v760test.py`, `v760fix.py` ni `cuotastest.py`. La app de la rama de trabajo es v7.51 (`sw.js` → `homecoming-v7.51`); la v7.60 vive solo en `proto/v760`. El handoff nunca dice que las pruebas se corren desde un checkout o worktree de `proto/v760` (yo usé `git archive` a una carpeta aparte).
- **`v760d.py` y `v760fix.py` corren Chromium y WebKit por defecto** (`MOTORES=chromium,webkit`; `v760d.py` l. 504–508 sin `try`). Este contenedor no tiene WebKit (`/opt/pw-browsers` trae solo chromium; `p.webkit.launch()` → «Executable doesn't exist at /opt/pw-browsers/webkit-2359/pw_run.sh»). Con `MOTORES=webkit`, ambas mueren con rc 1 y el cartel «Please run … playwright install». Con el valor por defecto (por el código, l. 504–528, sin `try` al lanzar el navegador): corren todo Chromium, el lanzamiento de WebKit levanta la excepción y la línea final «--- n corridas, …» nunca se imprime. Esto último lo deduje del código; solo corrí `MOTORES=webkit` y `MOTORES=chromium` por separado. El CIERRE dice «14 PASA (9 Chromium, 5 WebKit)»: el contenedor viejo sí tenía WebKit.
  - Quien las corra tal cual verá un crash que parece una regresión. Hay que decir `MOTORES=chromium` (y «WebKit no comprobado aquí») o instalar WebKit.
  - Prueba de que solo es el motor: `MOTORES=chromium python v760d.py` en la copia de 12c5d36 → 9 corridas, 0 con problema, rc 0.
- **Otras pruebas que tocan lo que cambió el cierre y no están en la lista de 12:** `qtest.py`, `ttxttest.py`, `v727test.py`, `v729test.py`, `lista6l/l08.py` (leen «Faltan de anotar» y «Tu plan empieza por», que cambió H6b). El CIERRE dice que el agente las corrió (qtest 52/52, ttxttest, v727test, v729test). Yo corrí `ttxttest.py` en 12c5d36: «TODO PASA», rc 0. `qtest.py`: 52 de 52 PASA (50 en la primera corrida; q38 y q39 fallaron porque mi copia no tenía `.git` y esos casos hacen `git archive a74c4c9` desde la raíz; con `.git` pasan. `a74c4c9` sí existe en el clon superficial).
- La suite completa tarda ~64 min (ESTADO §7); el handoff la deja para la unión («una vez»). Está bien.

## 4. Rutas citadas

Todas existen donde corresponde (comprobado con `git cat-file -e`):
- Rama de trabajo: `pagina-preguntas/armar.py`, `prueba/correr.py`, `datos-tanda1.json`, `prueba/humo_tanda.py`, `datos.json`; `v760-cierre/ADVERSARIO.md`, `REVISION-ENTREGA.md`, `REVISOR-IPHONE.md`; `mensaje-para-tablero.md`; `orden-de-versiones.md`; `docs/investigacion/2026-10-06/beta5/p1-beta.md`; `docs/handoff/viejos/2026-10-12-app.md`.
- `claude/tablero`: `docs/tablero/para-el-libro.md` (trae la cita «confirmo, solo dame chance…»), `docs/tablero/alcance-beta.md`.
- Spec línea 1207 (en af205b4 y en HEAD): «P2 b: `rank` no cambió, cambió el reparto». Bien.
- `p1-beta.md` l. 11: «los deploys de rama no cobran; el tráfico sí». Es lo que dice. Es de la documentación de Netlify (extracto, «Depende de tu plan») más un dato de ESTADO (107,5 créditos antes y después de subir `beta-prueba`). El handoff lo pone en «Probado y descartado»: es más «leído y con un dato» que «probado». Aceptable.
- **No existe como archivo:** «la revisión de la tanda 2» (de donde salen «p3, p4, p5 y p7 se sacaron» y «el revisor tumbó 4 de 7»). El handoff dice «Detalle: ADVERSARIO.md H1–H5 y la revisión de la tanda 2». En git no hay nada de p3, p4, p5 ni p7 de esta tanda (grep en `docs/`). El contenido de esas 4 preguntas se perdió con el scratchpad. Daño bajo: la causa (las frases de ¿Y si…?) sí está en ADVERSARIO H1–H5.
- **La URL de la página** (`https://claude.ai/artifact/Fdiw4S8Bb7A8jd4fkR4bqe`, «versión 2»): no puedo abrirla ni leer ArtifactData desde aquí. **No se puede saber** si la versión publicada es la 2. ESTADO l. 64 y `LEEME.md` l. 152 siguen diciendo «versión 1, tanda 1».
- `correr.py` «con `datos-tanda1.json`»: correcto pero sin receta. `correr.py` lee **`datos.json`** (l. 34), no `datos-tanda1.json`; con el `datos.json` de hoy (tanda 2) sale con «datos.json no trae la pregunta «p2-reglas-montos»» (lo comprobé). Hay que copiar `datos-tanda1.json` sobre `datos.json` y correr `armar.py` antes (con eso: C01, C02 y C13 PASA). `datos-tanda1.json` no aparece en `LEEME.md` ni en el script. Con la tanda 2: `python prueba/humo_tanda.py` → «PASA []», 4 fotos sin rotas, sin desborde a 320 y 390. El `index.html` committed es idéntico al que arma `armar.py` desde `datos.json` (mismo sha256).

## 5. Tanda 2

`datos.json` trae exactamente `p6-paso5-empate`, `p8-pegar-cero`, `p9-marco-recorrido`; `datos-tanda1.json` trae `p0-prueba` y `p2-reglas-montos`. **Bien.**

## 6. Auditoría de decisiones

Busqué cada cita literal con `grep -F`:
- «quiero que arranques»: ESTADO (1). Bien.
- «Sigo tu recomendación todo bien, empezá»: ESTADO (1). Bien.
- «listo, ya toqué A»: ESTADO (1). «Sí, todas» de las reglas de M: spec l. 1243 («Aprobadas por Wilmer el 12 oct, «A: Sí, todas»»). Bien.
- «a y a»: ESTADO (1), con sus dos mitades (permiso fijo; apellidos del filtro se quedan). Bien.
- «confirmo»: ESTADO (1) y `para-el-libro.md` l. 40: «confirmo, solo dame chance para terminar lo que estoy haciendo en diseño o ya eso entra?». Bien.
- «A» del orden: `orden-de-versiones.md` l. 3 y el spec (l. ~1252 «Renumeración (Wilmer, 12 oct: «A»…)» y el mensaje del commit 3caaa1d). Bien.
- Las dos del kanban: ESTADO tiene las dos completas; la memoria corta tiene «acá es solo lo del app y tenemos otro de diseño» y «tipo kanban» (la primera no completa). El handoff dice «agregados en este cierre a ESTADO y a la memoria corta»: cierto (el diff de af205b4 lo muestra).

**Hueco:** «Para el libro de Diseño (lo pasa ese chat o el Tablero): p0/p2 de la tanda 1 y el orden aprobado». El orden sí llegó (aviso T001 del Tablero, D002 de Diseño: «T001 hecho»). **p0/p2 no tienen camino:** `mensaje-para-tablero.md` solo lleva el orden, el kanban y la tanda 2; `para-el-libro.md` y el libro de Diseño no mencionan «reglas de M» ni «p2». «Lo pasa ese chat o el Tablero» no nombra a nadie. El libro de Diseño dice que cada chat lo actualiza en el mismo turno, pero la app no puede escribir en esa rama.

## 7. Memoria corta y ESTADO (frases viejas contra git)

**Memoria corta en af205b4.** El chat nuevo tiene razón. Líneas 12 y 18 estaban viejas:
- «v7.60 en `proto/v760` @ b4fff4e» (la punta era 12c5d36; hoy de7990f).
- «Falta: adversario, `revisor-entrega`, `revisor-iphone` y cierre»: los tres informes existen desde f62d5d3 (12 oct 18:31 UTC) y los arreglos del cierre ya estaban en git.
- «Informes en `docs/investigacion/2026-10-08/v760b/`»: los nuevos están en `2026-10-12/v760-cierre/`.
- «Tanda 2 … Espera a Wilmer»: se contestó a las 3:10 p. m. (según 78effa3).
En HEAD (78effa3 y 0743485) la línea 12 y la 18 ya están corregidas. Esta memoria **se carga sola** con el hook (`cargar-memoria.sh`), así que pesa más que el handoff. En HEAD mide 7,269 caracteres: cabe en el tope de 10,000.
Lo que sigue viejo en la memoria corta de HEAD: el título «Dos chats, dos ramas» (hay tres: App, Diseño y Tablero) y `.claude/ramas-de-memoria.txt` no lista `claude/tablero`: el hook no muestra su último commit.

**ESTADO línea 4 (un párrafo de ~15 mil caracteres, cronología revuelta).** Frases que chocan con git, **todas siguen en HEAD**:
- `(ec00de9..f45a629)`: da 8 commits, no 9.
- «Unión en `beta-prueba` hecha en local (f5db83f, sw v7.60), sin subir»: f5db83f no existe.
- «**Pasar 94c47e6 y d525276 a `proto/v760` cuando termine v7.60.**»: ya está hecho (88ccb74 y 9a964ae, y lo dice la misma línea más adelante). 94c47e6 y d525276 no están en el clon.
- «faltan adversario, revisores y cierre (cortados el 8 oct)» y «**Corren, solo informan:** `revisor-entrega` … un adversario»: ya terminaron (informes en `v760-cierre/`).
- «Pregunta para Wilmer: `respaldo-antes-de-compactar.sh` filtra con un patrón que trae apellidos»: Wilmer contestó «a y a», parte (2): «se quedan». Dos frases opuestas en el mismo párrafo.
- «v7.61 (Tu plan B, …)»: el spec y la memoria dicen «opción 1».
- «Wilmer (8 oct): «el latido no sirve de mucho, dejémoslo morir». No se pone más latido»: es otro latido (un ping cada 20 min), pero con el «latido de tokens» del 12 oct (`latido-tokens.sh`) se lee como contradicción.
- La línea 3 dice «Actualizado: 2026-10-05 (noche) … v7.56 publicada»: viejo (hoy v7.59.1 en `beta-prueba`). El aviso «Ojo (12 oct)» de la sección 1 manda mirar «el encabezado de arriba» como lo vigente, y ese encabezado empieza con esa línea 3.
- ESTADO l. 64: «versión 1, tanda 1» de la página.
- La primera aparición de «el nombre de un modelo» (línea 3, «el revisor del modelo rápido») viene de antes de af205b4; no es del handoff.
Recomendación: una caja corta «Vigente hoy» arriba de la línea 3, o partir la línea 4 por fecha; y que `revisor-entrega` mire esa línea cada pase.

## 8. Lo que falta en el handoff

Lo que me pediste revisar y lo que encontré:

**A. H1 (libro de Diseño, fila H1; `DECISIONES.md` de `claude/investigacion-finerd`).** Confirmado, y más de lo que dijiste:
- Wilmer (12 oct, 12:48 p. m.): hoja del ingreso **A** (cajitas y «Cambiar») y salen los dos textos de la pregunta 2: spec **l. 513** («Si lo que te entra cambia, poné lo de un mes flojo. Si tenés negocio, poné lo que sacás para la casa.») y **l. 554** («Diciembre también es para vivir.»). Los dos textos están donde dice (verifiqué: l. 513 contiene «un mes flojo» y «Si tenés negocio…»; l. 554 contiene «Diciembre también es para vivir»). El spec es de la app (regla 1: spec antes que código).
- Con A también sale «Llega a más tardar el 20 de diciembre. Poné el monto que ya sabés.» (lo decía la página de Diseño).
- Las 10 frases `ing_*` de A aprobadas (NOTAS §5 de `hoja-ingreso/` en la rama de Diseño). Wilmer (12:58 p. m.): «1 sí, 2 sí, 3 dale, 4 dale».
- Inglés (2:50 p. m.): «Paid twice a month: add both. If it changes, use a slow month.» aprobada; `ing_quin`: «If you are paid twice a month, add both.».
- Comprobé que **v7.60 dice «every two weeks»** en `ob_h3note` y `sal_hint` (en inglés; `app/index.html` de proto/v760, l. 1169 y 1197 sin la línea WEBP). La revisión del inglés del 30 set ya lo había marcado (`docs/investigacion/2026-09-30/ingles/04-tu-plata.md`, C3 CONFIRMADO: «every two weeks» son 26 pagos, no la quincena) y nunca se aplicó.
- Nada de esto estaba en el handoff, la memoria corta ni ESTADO en af205b4 (grep de «twice a month», «biweekly», «mes flojo»: el spec solo trae «mes flojo» en la l. 513 y la l. 1649). **Atenuante:** la aprobación del inglés fue a las 2:50 p. m. (20:50 UTC), el minuto del commit del handoff (20:50:51); la decisión de A fue 2 h antes y no le llegó a la app hasta el aviso D003 (~21:18 UTC). El chat nuevo ya lo puso en el spec (646cd33, «twice a month» en la v7.61).
- Dónde cae: «twice a month» es texto y cabe en v7.61 o v7.65 (Textos); la hoja del ingreso es v7.66 («Tu mes», columna «Necesita»: H1, S1b, O10).

**B. PF6 y el orden de versiones.** El aviso T006 del Tablero (21:21 UTC, después del handoff): «PF6 («Se llenan solas») contesta solo la primera parte de PM6 (C18, las cajitas de «Ya pagué»). La segunda (C19, la frase F3 «por encima de los intereses», falsa con pólizas y comisiones) sigue abierta en Diseño. Tu orden de versiones dice «PF6 ya contestada» en la v7.65». Cierto: `orden-de-versiones.md` l. 23 dice «(P33; PF6 ya contestada)». Según Diseño, P33 no se construye hasta resolver C18 y C19. La decisión «Se llenan solas» (12 oct, en la ventanita) no está en el spec ni en ESTADO.

**C. Avisos entre chats.** El Tablero armó un buzón (`.claude/hooks/avisos.sh`, `docs/avisos.md` en cada rama) y un pedido para instalarlo: `docs/tablero/prompts/instalar-avisos.md` («Wilmer lo pega una vez en App y una vez en Diseño»; commit 61ce9fd, 19:09 UTC, anterior al handoff). La rama de la app **no tiene** `avisos.sh` (`git cat-file -e HEAD:.claude/hooks/avisos.sh` → no). Los avisos para App (Diseño D003, Tablero T006) viven en `git show origin/claude/investigacion-finerd:docs/avisos.md` y `origin/claude/tablero:docs/avisos.md`. El handoff no los menciona (D003 y T006 son posteriores; el buzón no).

**D. Kanban contra «Tu turno».** El handoff sigue diciendo «permiso fijo para republicarla [la página «Tu turno»] … para cada tanda». Pero el mensaje de la app al Tablero (item 2) dice «Si armás el kanban, la app deja de publicar tandas en «Tu turno» y manda sus tarjetas al tuyo», y el encargo del Tablero (`docs/tablero/kanban/ENCARGO-constructor.md`) ya lo da por hecho: «La página «Tu turno» del chat App deja de publicar tandas». El handoff no le dice al chat nuevo que mire `docs/tablero/kanban/FORMATO.md` cuando exista antes de publicar una tanda 3.

**E. Otras cosas de Diseño para la app que el handoff no nombra:**
- **W43a y W43b** (10 oct: «b» = «sigue abierta: mostrámela»): intereses estimados en «Ya pagué» y «horas con el salario de cada pago, aguinaldo, …». El handoff solo nombra W34.
- **W35** (F9, IBAN pegado: «pide texto nuevo: proponerlo») y **W38** (textos de la lista b: «mostrarle los textos»): Wilmer pidió explicación; Diseño publicó la página «Lo que me preguntaste» (`https://claude.ai/artifact/McmPZ79WuTFnis4w4YTZ6X`). No queda dicho quién de los dos chats lleva el lado de la app.
- **PF4** (quitar «¿Sabías que…?» de Tu plata) y **PF6**: el spec solo las nombra por código en la tabla del v7.70.
- **X1** (10 oct): «daily calls del api del bccr». Está en el spec solo como «X1 y deudas en dólares» (v7.73); la propuesta de Diseño es `propuesta-spec-X1-tipo-de-cambio.md`.
- **T10** (tasa «No la sé»: «pensemos en cómo se lo explicamos a la gente»): el spec lo lista como «Necesita» de v7.65.

**F. El mensaje del chat de diseño (`mensaje-chat-app.md`):**
1. **W23.** El handoff dice «W23» sin ruta. El parche está en `git show origin/claude/investigacion-finerd:docs/investigacion/2026-10-10/w23-raya-recorrido/index.html.patch` (el mensaje dice «contra proto/v760 @ b4fff4e; contra otra versión, primero el dry-run»). **Probé el dry-run contra `proto/v760` actual: aplica, con un desplazamiento de 1 línea.** Lo que el mensaje avisa y el handoff no: hay que ajustar `pruebas/tourtest.py` (comprobé las líneas 356, 401, 438 y 557 en proto/v760; la 431 guarda `'D'` y no molesta) y `pruebas/etiquetadtest.py` (l. 31 guarda `'D'`).
2. **N58-5.** El handoff dice «36% en el paso 4», consistente con ESTADO y el spec (paso 4 y Tu plan; los otros 14 esperan O10). El mensaje trae las claves (tres `nb:` del paso 4, `demo_*`, `ob_reveal_hint`, el tope legal, `tip23`) y el `grep -n '[0-9}] %' app/index.html | grep -v '^const WEBP='` (en v7.60: 24 líneas).
3. **Memoria (hook):** hecho en el cierre del 12 oct. El mensaje además pide: «Si algo de esto choca con lo que ya construiste después del 8 oct … decilo antes de cambiar nada».

**G. Cosas que sí están bien cubiertas** y no hace falta repetir: H1 en el orden (fila v7.66), X1 y dólares (v7.73), el formato de montos (antes de v7.63), W22/W12/W34/W36, PM14.

## 9. Privacidad y reglas

- **Claves:** ninguna (busqué `sk-`, `ghp_`, `api_key`, `secret`, `password`, `token=`, JWT, correos, teléfonos en las 45 líneas que agregó af205b4). Bien.
- **.xlsx:** ninguno rastreado en la rama de trabajo ni en proto/v760; la única mención es el texto «`.xlsx`» del handoff. Bien.
- **`const WEBP=`:** solo el nombre en el texto (dos veces); ninguna línea de datos. El diff de proto/v760 (`b4fff4e..`) no toca esa línea. Bien.
- **Apellidos del filtro:** no aparecen en lo que agregó af205b4 (grep con el patrón de `respaldo-antes-de-compactar.sh`). Bien.
- **Nada en `main`:** `git ls-remote` → `main` sigue en 3ab9535. Bien.
- **Nombres de modelos: mal.** `docs/handoff/2026-10-12-app-noche.md` dice «el nombre de un modelo» dos veces (l. 29: «y la página con el modelo rápido»; l. 38: «`revisor-entrega` (el modelo rápido; si el autor es el rápido, el grande)») y cierra con «no hay … nombres de modelos» (l. 42). La regla de ESTADO §7 y el skill `handoff` lo prohíben (la excepción es solo `.claude/settings.json` y `.claude/agents/*.md`). Es una afirmación falsa sobre el propio archivo. Dato curioso: los commits del cierre llevan el trailer de autor del modelo grande, así que «si el autor es el rápido» no aplica a esta tanda. Daño al chat nuevo: casi ninguno; daño a la regla: sí.
- **Idioma/forma:** el handoff está en español de Costa Rica con voseo, frases cortas, y trae las secciones que pide el paso 2b de `ARRANQUE-CHAT-NUEVO.md` (foco, en curso, descartado, espera a Wilmer, auditoría, skills, sin datos privados). Solo queda el handoff más nuevo en `docs/handoff/` (el viejo está en `viejos/`). Bien.
- **«Nada sin commit en `claude/dreamy-faraday-wt46rh`»:** cierto en af205b4 (`git status` limpio al empezar).
- **«No hay permiso de Workflow en este chat sin «ultracode»»:** no se puede saber desde aquí. Choca en apariencia con «Ultracode siempre» de ESTADO línea 4.

## Lo que no pude revisar
- La página de claude.ai (versión 2) y las respuestas de Wilmer (ArtifactData): no tengo la herramienta. Lo que ESTADO/memoria dicen de «las tres A del 3:10 p. m.» no lo comprobé.
- Que la unión en `beta-prueba` salga limpia **en el clon superficial del chat nuevo**: la probé en un repo aparte con los objetos del clon. Falta `git fetch origin beta-prueba` y ver si pide `--unshallow`.
- WebKit: no hay en este contenedor. No corrí `v760d.py` y `v760fix.py` en ese motor. No comprobado en iPhone, Safari ni visor de claude.ai.
- Los mensajes de Wilmer en el chat viejo: no tengo ese chat. Solo verifiqué que las citas existan donde el handoff dice, no que sean las únicas decisiones.
- El diff de código de los 12 commits de proto/v760: no es lo que se me pidió (lo revisa `revisor-entrega` sobre `b4fff4e..origin/proto/v760`).
- Quién escribe el lado de la app de W35, W38, W43 (el libro y el spec no lo dicen).

## Pruebas que corrí (todas en copias del scratchpad, nada en el repo)
| Qué | Resultado |
|---|---|
| `mathcheck.py` de b4fff4e con Python 3.13 | cae con `TypeError` (el arreglo 16b1b90 hacía falta) |
| `mathcheck.py` de 12c5d36 | rc 0; 240 y 400 sin diferencias; hits, d1, cuotas, plan_end, split_sum en 0 |
| `v760d.py` de 12c5d36, `MOTORES=chromium` | 9 corridas, 0 con problema, rc 0 |
| `v760d.py` y `v760fix.py`, `MOTORES=webkit` | rc 1: WebKit no está instalado |
| `ttxttest.py` de 12c5d36 | TODO PASA, rc 0 |
| `qtest.py` de 12c5d36 | 52 de 52 PASA (q38 y q39 necesitan `.git`: `git archive a74c4c9`; sin él fallan por `ok_hay_version_anterior`, en la copia mía) |
| `correr.py` con `datos.json` de hoy | sale: no trae `p2-reglas-montos` |
| `correr.py` con `datos-tanda1.json` copiado: C01, C02, C13 | PASA |
| `humo_tanda.py` con la tanda 2 | PASA, sin fotos rotas ni desborde a 320/390 |
| `patch --dry-run` del parche W23 sobre proto/v760 | aplica (offset 1) |
| `merge-tree` proto/v760 sobre beta-prueba | choca solo en `CLAUDE.md` y `app/sw.js`; `index.html` idéntico |
| curl a `beta-prueba--nacatamal.netlify.app` | v7.59.1, noindex, presupuesto 404, bóveda de prueba, mismo sha256 que d525276 |
