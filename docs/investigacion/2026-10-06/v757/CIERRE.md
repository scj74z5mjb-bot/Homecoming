# Cierre de v7.57 (proto/l-cambiar) — arreglos de las tres verificaciones

Rama `proto/l-cambiar`, empujada a `origin` después de cada commit. No toqué `main`, `claude/dreamy-faraday-wt46rh` ni el spec. No abrí ningún .xlsx ni imprimí `const WEBP=`.
Base: 717332f (v7.57). El caché sigue en `homecoming-v7.57` (ver «Necesita a Wilmer», punto 9).

**No comprobado en: iPhone, Safari de iPhone, visor de claude.ai.** Todo lo de abajo es Chromium (con dedo) y WebKit de escritorio de Playwright.

## 1. Commits nuevos

| Commit | Qué | Prueba que falla antes |
|---|---|---|
| `05547f6` | T5: el paso 3 del recorrido ya no queda pegado oscuro al volver de «Ya pagué» (adversario de interfaz, hallazgo 1). `tourFd` lleva su propia lista de animaciones (`tourTv`) y las cancela por ella | `pruebas/tui/u18.py` (8 veces seguidas): con 717332f falla (veil en 1 y piezas en 0 en 3 a 6 de 8, Chromium); con el arreglo pasa 8/8, 12/12 y 12/12, Chromium y WebKit |
| `c8cdd9b` | 6l Q (1): el paso 4 no sugiere «Faltan de anotar» como primera aunque los mínimos del mes cierren las deudas tuyas (adversario de textos, hallazgo 2). `wizTarget` usa la primera deuda tuya de `rank()` | `ttxttest.py` caso `q1d` (3 escenarios × 2 caminos × ES/EN): con 717332f 8 de 12 encabezados dicen «Faltan de anotar» / «Still to write down»; ahora 0 |
| `0ba78d6` | T6: se quitan `until_body`, `until_gap` y `mn_see` (sin uso) en ES y EN (adversario de textos, hallazgo 3, menor) | `ttxttest.py` caso `t6g`; paridad 853 → 850 por idioma |
| `731302f` | Pruebas (revisor el modelo rápido, 7): `CLAUDE.md` lista `cambiartest`, `iniciotest`, `ntest`, `primerusotest`, `tourtest`; el LEEME de `ttxttest` entra al repo como `pruebas/ttxt-LEEME.md` (con `q1d` y `t6g`); `u18` en `tuitest.py` y `tui/LEEME.md` | — |
| `10ded26` | `tourtest.py` «animacion»: `bordes()` usa `>` y no `>=` (carrera del propio arnés, ver 3.2); `paso3test.py` entra al repo (era `paso3.py` de la unión) y su línea a `CLAUDE.md` | ver 3.2; `paso3test` falló con dos mutantes de la rama (`paso3-mut1/2.txt`) |

Pie de los commits: usé `Co-Authored-By: el modelo rápido` (el modelo que soy y lo que pide el recordatorio de atribución de esta sesión), no «el modelo grande» como decía la orden de la unión. Los commits anteriores de la rama dicen el modelo grande. Si Wilmer quiere uno solo, se cambia al unir.

## 2. Qué hice con cada hallazgo

**Adversario de interfaz**
- 1 (importante, paso 3 pegado) → arreglado en `05547f6`. Reproducido con `ACC=none MS=1500 N=7 python3 tr4.py` (4 de 7 pegados) y con `u18`.
- 2 (menor, atrás del gesto con dato sin guardar cierra sin preguntar) → no se toca: ambigüedad del spec. Va a Wilmer (punto 4).

**Adversario de textos y mate**
- 1 (importante, «la más pequeña / la más cara» cuando «Faltan de anotar» lo es más) → no se toca: arreglarlo bien necesita texto nuevo. Va a Wilmer (punto 1).
- 2 (importante, sugiere «Faltan de anotar» como primera) → arreglado en `c8cdd9b`. La parte «el texto `wz4_why_first_month` sigue falso» queda resuelta: con el arreglo el paso 4 dice «Se empieza por ella de cualquier forma» y es cierto (visto en ES y EN en los tres escenarios).
- 3 (menor, claves muertas) → arreglado en `0ba78d6`.

**Revisor el modelo rápido**
- 1 (pruebas inestables, u15 en WebKit) → medido, no arreglado (ver 3.3). Va a Wilmer (punto 8).
- 2 (`plan_first_only` es texto nuevo que Wilmer no aprobó) → va a Wilmer (punto 2).
- 3 (umbral de dólares $10 lo fijaron las pruebas; el mensaje de 4ba8993 dice «0 en dólares») → va a Wilmer (punto 3). Está en las reglas que salieron al construir y en el registro de errores.
- 4 (cambios de comportamiento sin pedido literal) → van a Wilmer (punto 6); están en las reglas para pegar.
- 5 (pruebas viejas cambiadas) → informo, sin cambio (punto 10).
- 6 (registro de errores de `docs/ESTADO.md`) → las filas están abajo, listas para pegar; no edité `docs/ESTADO.md` (orden: informe aparte).
- 7 (documentación de pruebas) → arreglado en `731302f` y `10ded26`. La sección «Estado» de `CLAUDE.md` no menciona v7.57: no la toqué (la unión lo hace al publicar).
- 8 (falta la revisión independiente) → no la puedo hacer: no tengo la herramienta para llamar a `revisor-entrega` ni a `revisor-iphone`. Los tres informes de arriba son la revisión independiente de 717332f; los cinco commits nuevos no tienen revisor propio (punto 11).

**Revisor iPhone**
- G1, G2, G3, D1, D2, D3 son de gusto o diferencias con las maquetas: no los toqué. Van a Wilmer (punto 5). No hubo errores contra las reglas de Diseño de CLAUDE.md.

## 3. Lo que aprendí al arreglar (importante para quien mantenga el recorrido)

**3.1 Causa del paso 3 pegado.** El estado pegado (veil en 1, piezas del marco en 0, sin animaciones visibles en `getAnimations()`) viene de la animación de apagado de «Siguiente» (120 ms, `fill: forwards`, id `tv`). Cuando terminó, `getAnimations()` ya no la devolvía, así que `tourFd` y `tourVjEnd` no la cancelaban, y quedaba aplicada debajo de todo lo demás: invisible mientras el recorrido está cerrado (capa escondida) y a la vista cuando el paso 3 abre con el viaje largo. Evidencia: el estilo en línea no la vence (probado: `style.opacity='0'` y el computado sigue en 1) y **guardar una referencia a cada animación la quita** (mi instrumentación la escondía: 0 de 6 pegados). Mi lectura es que Chromium suelta animaciones terminadas con `fill: forwards` que nadie referencia sin quitar su efecto, pero esa causa es hipótesis; lo comprobado es la reproducción, el efecto de guardar referencias y que WebKit nunca lo mostró (0 de 6 y 0 de 12). La corrección guarda la lista y cancela por ella. Dos intentos anteriores (estilo en línea para el sostén oscuro; `fill: none` en el encendido) NO lo arreglaron y los descarté.

**3.2 La corrección hizo aflorar una carrera del arnés de `tourtest`.** Con la corrección, `SOLO=animacion` fallaba cerca de 3 de cada 8 corridas con «encendido fuera de lugar» a los 0–16 ms; sin ella 0 de 15. Medí con A/B (la app con y sin `tourTv`, 8 corridas cada una, en paralelo): con la lista 3/8, 2/8 y 3/8 según la variante; sin ella 0/8. Los cuadros mostraron que el cuadro «0» es de ANTES del toque (con `tourI` del paso anterior y el marco en la caja vieja) pero con la misma hora que `t0`, porque `performance.now()` viene redondeado a 100 µs; `bordes()` lo aceptaba por `>=`. Retener las animaciones cambia la fase de los cuadros y por eso se ve más. Con `>` pasó 10 de 10. El cambio de la prueba solo quita un cuadro tomado antes del toque; no relaja ninguna medida.

**3.3 u15 en WebKit.** Con tres suites a la vez falló una vez (`ok_la_pagina_se_queda_donde_estaba_wk`, el tope de 60 px por cuadro); sola, 5/5 y en `tuitest` completo con la máquina quieta pasó 18/18 (la corrida de 673 s). Es sensible a la carga. No toqué el tope de 60 px.

## 4. Suite completa (sobre 731302f; después solo cambió `tourtest.py`, `paso3test.py` y `CLAUDE.md`)

Todos con `export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`, en la carpeta del worktree. Leí el estado de salida de cada una; ninguna tuvo errores de consola.

| Prueba | Resultado |
|---|---|
| invariantes (paridad ES/EN 850 = 850), journey, onbtest, wiztest, v710, achtest, stktest, nametest, hoytest | pasan (código 0) |
| mathcheck | 0 diferencias en 240 + 400 + 240 escenarios, `faltan_first_in_rank` 0, `faltan_extra_while_own_debts` 0 |
| v725test, v727test, v729test, v734test, synctest, v740test, presupuestocheck, presupuestotest, syncfix, seguridadtest | pasan |
| botonestest, margenestest, campostest, cuotastest, v751test (950 s), etiquetadtest, anillotest, qtest (786 s), cazatest, rtest (557 s), listatest (428 s) | pasan |
| ttxttest (30 casos, Chromium) | pasa; también en WebKit (`MOTOR=webkit`) |
| cambiartest, iniciotest, ntest, primerusotest | pasan |
| tuitest (u01–u18) | 18/18 pasan en Chromium y WebKit con la máquina quieta (673 s). En la corrida con otras dos suites a la vez, u15 WebKit falló una vez (3.3) |
| humo en WebKit (`union/humo_wk.py`: Ajustes, «¿Salir sin guardar?», candado, paso 2, «Saltar», logro, día y noche) | sin errores de consola, todos los valores esperados |
| paso3test (nuevo) | 18 casos, 0 malos |
| tourtest completo (1249 s) | **pasa** con el arnés corregido (`malos: []`, código 0), corrido sobre 10ded26. La primera corrida, con el arnés de antes, falló una sola clave de «animacion» (`320_savings0_a_1`) por la carrera de 3.2 |

## 5. «Reglas que salieron al construir» para pegar

**En 6l T:**
- T4 · En Ajustes (pantalla), Escape cierra primero la hoja que esté abierta y después Ajustes.
- T4b · El botón «‹ Atrás» de la hoja de un dato pregunta «¿Salir sin guardar?» si el campo cambió; el atrás del navegador o del gesto del iPhone cierra la hoja sin preguntar y se pierde el número. *(Espera decisión: punto 4 del cierre.)*
- T5 · Abrir un paso o un consejo cerca (la página va a menos de 400 px) usa la animación de antes (aparece y sube con la página, 300 ms); solo viaja a oscuras si la página tiene que ir a más de 400 px (volver de «Ya pagué» al paso 3: unos 630 px, 650 ms). «Siguiente» siempre apaga, viaja 550 ms y enciende.
- T5 · Tras girar la pantalla a mitad de un paso, el marco puede quedar recortado en pantallas bajas (el recorte es por diseño).
- T5 · Las animaciones de apagado y encendido del marco (`id: tv`) se llevan en una lista (`tourTv`) y se cancelan por ella, no con `getAnimations()` (el paso 3 quedaba pegado oscuro; prueba `u18`).
- T6 · «Ver de dónde sale ›» desde el paso 3 del recorrido cierra el recorrido, deja guardado el paso 3 y lleva a «Tu mes» con el título a la vista (unos 16–19 px del borde de arriba); el atrás vuelve a Hoy, con la página arriba, y no a la tarjeta.
- T1/Tu plan · Texto nuevo: `plan_first_only` (ES «Primero {name}. Queda en cero en unos {months} meses.» / EN «First {name}. It reaches zero in about {months} months.») cuando hay una sola deuda tuya viva. *(Espera aprobación: punto 2.)*

**En 6l Q:**
- Q (1) · Cuando ya no queda ninguna deuda tuya con saldo, lo de más va a «Faltan de anotar» (único destino posible; mientras quede una tuya, nunca).
- Q (1) · El paso 4 sugiere siempre una deuda tuya: si los mínimos del mes dejan en cero todas las tuyas y el motor le tira lo de más a «Faltan de anotar», `wizTarget` usa la primera tuya de `rank()` (`c8cdd9b`; prueba `q1d`).
- Q (1) · «Faltan de anotar» puede ser más pequeña o más cara que la sugerida; el paso 4 sigue diciendo «la más pequeña» / «la más cara» de las que anotaste. *(Espera decisión: punto 1.)*
- Q (2) · El equivalente en dólares del umbral de ₡5,000 es **$10** (`DEDO_MIN`); lo fijaron las pruebas. El mensaje del commit 4ba8993 dice «0 en dólares» y está mal. *(Espera aprobación: punto 3.)*

## 6. Filas para el registro de errores (`docs/ESTADO.md` 7b)

| Fecha | Error | Patrón | Regla o candado |
|---|---|---|---|
| 6 oct | El paso 3 del recorrido quedaba pegado oscuro al volver de «Ya pagué» (~50 % de las veces en Chromium); pasó la construcción, la unión y una revisión, y lo halló el adversario de interfaz | probar una escena con animaciones una sola vez; la unión dio por «heredada» una inestabilidad parecida (u15) | Repetir 8 veces cualquier camino con animación antes de darlo por bueno (`u18`, `VUELTAS=n`); una inestabilidad «heredada» se mide, no se acepta |
| 6 oct | El paso 4 sugería «Faltan de anotar» como primera cuando los mínimos cerraban las deudas tuyas | la prueba `q1b` solo cubría un escenario | `q1d`: tres escenarios, dos caminos, dos idiomas; las pruebas de «nunca» recorren los bordes (mínimo mayor que el saldo) |
| 6 oct | Quedaron tres claves del diccionario sin uso (`until_body`, `until_gap`, `mn_see`) al quitar el recibo | borrar una función sin buscar sus claves | `t6g`; al quitar una pantalla, `grep` de cada clave suya |
| 6 oct | `margenestest` y `cuotastest` seguían con `shUntil` y con el texto viejo en inglés (`12eb04c`, `c461db2`) | cambiar texto o función sin buscar quién la cita en `pruebas/` | Antes del commit: `grep` del nombre o la clave quitada en `pruebas/` y correr la prueba que la nombra |
| 6 oct | El mensaje de 4ba8993 dice «0 en dólares» y el código quedó en $10 | escribir el mensaje antes de fijar el valor | Releer el mensaje contra el diff antes de empujar |
| 6 oct | El informe de la unión imprimió 260 caracteres de `const WEBP=` | filtrar con `grep` sin `cut` | `grep -n '^const WEBP=' … \| cut -d: -f1` y nunca `-o` ni contexto sobre esa línea |
| 6 oct | Dos pruebas del adversario de interfaz dieron falsos hallazgos (suponer que se podía abrir Ajustes con la página bajada; comparar `scrollY` con el body ya fijo) | suponer el estado sin mirarlo | Mirar el estado antes y después del toque |
| 6 oct | Mi corrección de u18 (retener las animaciones) hizo fallar `tourtest` «animacion» ~3 de 8 por una carrera del arnés | arreglar y correr solo la prueba nueva | Después de tocar animaciones, correr `SOLO=animacion python tourtest.py` 10 veces antes y después; medir con A/B en paralelo |
| 6 oct | Mi instrumentación (guardar referencias a las animaciones) escondía el error que buscaba | el observador cambia lo observado | Si un error desaparece al instrumentar, sospechar de la instrumentación y reproducir con la app sin tocar (así salió la causa 3.1) |
| 6 oct | La revisión `revisor-entrega` y `revisor-iphone` no corrió sobre la unión (los constructores no tenían la herramienta de agentes) | confiar en la revisión de un tercero que no se puede llamar | Regla 12: lo que no tiene revisor se entrega diciendo «sin `revisor-entrega`» |

## 7. Necesita a Wilmer (con opciones; la recomendada primero)

1. **Texto del paso 4 cuando «Faltan de anotar» es más pequeña o más cara que la sugerida.** Hoy dice «Es la más pequeña…» o «Es la que cobra más intereses…» aunque «Faltan de anotar» (que no se ofrece, pero se ve) tenga menos saldo o más tasa; el adversario lo reprodujo (Mia3 ₡400,000 «la más pequeña» con «Faltan de anotar» ₡150,000). Hoy solo se corrige cuando los dos caminos empiezan igual (`onbHides`).
   - **A (recomendada):** una variante «de las que anotaste», igual que `_cuo` («sin contar las compras a cuotas»). Es texto nuevo ES/EN, unos 14 textos (los `wz4_why_snow*`, `wz4_why_aval*`, `wz4_why_equal`, `wz4_why_first`). Ejemplo ES: «Es la más pequeña de las que anotaste: la ves en cero en {m}.» / EN: «It is the smallest of the ones you logged: you see it at zero in {m}.»
   - B: dejarlo (el texto dice «la más pequeña» y es cierto entre las que anotó; se ve raro solo si mira «Faltan de anotar»).
   - C: sin superlativos cuando `onbHides` (mismo mecanismo de `wz4_why_either` que ya existe, pero dice «da casi igual», que puede ser falso).
2. **`plan_first_only`** («Primero {name}. Queda en cero en unos {months} meses.» / «First {name}. It reaches zero in about {months} months.»): texto nuevo de Tu plan con una sola deuda tuya viva, que no está en 6l T ni en 6l Q. Opciones: **aprobar tal cual (recomendada)** / cambiar la frase / volver a la frase anterior de Tu plan.
3. **Umbral del error de dedo en dólares: $10** (el spec dice «el equivalente que se fije al construir y se anote aquí»). Opciones: **$10, que es ₡5,000 a unos ₡500 por dólar (recomendada)** / $5 / $0 (como decía el mensaje del commit, vuelve con cualquier faltante).
4. **El atrás del navegador o del gesto del iPhone, con un dato sin guardar en una hoja de Ajustes.** Hoy cierra sin preguntar y se pierde el número; el botón «‹ Atrás» sí pregunta «¿Salir sin guardar?» (el comentario de v7.27 en `navBackOne` dice que el gesto «hace lo mismo que el botón»). Opciones: **A, que el gesto también pregunte (recomendada: es donde más fácil se pierde un dato en el iPhone; falta construirla y probarla en iPhone)** / B, dejarlo como está y anotarlo en T4b.
5. **Gusto del revisor de iPhone** (Chromium, no Safari):
   - **G1** recorrido, paso 2, solo a 320 × 568: el marco termina 12 px (ES) o 15 px (EN) antes que el borde de la tarjeta iluminada (`tourCut()`); se ve como un segundo borde y no tapa nada. Opciones: **dejarlo (recomendada: pantalla de 320 px, sin tapar contenido)** / que el marco llegue al borde de la tarjeta y achicar el relleno de abajo mientras dure el paso.
   - **G2** la luna del encabezado de Ajustes queda a 52 px del margen derecho porque el engranaje escondido ocupa su lugar; la maqueta 08 lo dejó así. **Dejarlo.**
   - **G3** en «Más» → «Tus datos», los dos botones lado a lado miden 76 px (99 en inglés a 360) y su texto partido va a la izquierda. Opciones: **agregar `.btnrow .btn{text-align:center}` (recomendada; un cambio de CSS; el revisor no verificó si viene de antes de v7.57)** / dejarlo.
   - **D1** «Atrás» de la hoja de un dato va en `--text` (la maqueta 06 lo tenía en celeste): sigue el commit 17a92ac. **Confirmar `--text`.**
   - **D2** anillo naranja de foco en «Siguiente» del recorrido (las maquetas 09–11 no lo tienen; el foco va ahí a propósito). **Dejarlo; ver en iPhone si se ve con el dedo.**
   - **D3** a 320 la tarjeta del recorrido pasa a modo compacto («2 de 4» junto a los botones, sin puntitos); no hay maqueta a 320. **Dejarlo.**
6. **Cambios de comportamiento que ningún texto de Wilmer pide literalmente** (están en las reglas para pegar; confirmar o pedir cambio): abrir un paso o consejo cerca vuelve a la animación de 300 ms (solo viaja a oscuras si la página va a más de 400 px); «Ver de dónde sale ›» en el paso 3 termina el recorrido y lo deja guardado en el paso 3; el atrás desde «Tu mes» vuelve a Hoy arriba y no a la tarjeta; lo de más va a «Faltan de anotar» cuando no queda ninguna deuda tuya.
7. **Dos casos del adversario de interfaz que quedaron sin cubrir:** cerrar una hoja con la página arriba del todo (Y=0 y Y=1) en el candado de scroll. Solo se puede mirar en el teléfono.
8. **Tope de 60 px por cuadro de `u15`** (WebKit, «la página se queda donde estaba»): pasa con la máquina quieta y falla alguna vez con carga (3.3). Opciones: **dejar el tope y correr `tuitest.py` sola, sin otras pruebas en paralelo (recomendada)** / subirlo a 80–100 px (lo decide quien definió la medida de plan-final) / medirlo en el iPhone.
9. **Caché.** `app/sw.js` sigue en `homecoming-v7.57`. La regla 3 pide subirlo con cada versión: si 717332f ya está en el enlace de prueba, esos teléfonos no verán estos arreglos hasta subirlo. Opciones: **subirlo a `homecoming-v7.58` al publicar estos cinco commits (recomendada)** / dejarlo si el enlace de prueba todavía no se abrió.
10. **Tres pruebas viejas que cambiaron sin una decisión del spec detrás** (las vio el revisor el modelo rápido; no las toqué): `primerusotest` espera 1,1 s y no 0,5 s antes de tocar lo iluminado; `qtest corregir_saldo` quita el aviso «Logro nuevo» por JavaScript antes de guardar; `tourtest «animacion»` sube el tope `mueve_hasta` de 520 a 900 ms con `SW_VIAJE`. Y, mío: `tourtest` cambió `>=` por `>` (3.2). Confirmar o pedir que se revierta cualquiera.
11. **Revisión independiente de lo nuevo.** `revisor-entrega` y `revisor-iphone` no corrieron sobre estos cinco commits (no tengo la herramienta para llamarlos). Recomendada: pasar `revisor-entrega` sobre `717332f..10ded26` antes del enlace de prueba. Los cambios de app son pequeños: `tourFd`/`tourVjEnd`/`tourTv` (recorrido), `wizTarget` (paso 4) y seis entradas del diccionario.
12. **`docs/ESTADO.md` y la sección «Estado» de `CLAUDE.md`** no mencionan v7.57; las filas del registro de errores están arriba, listas para pegar.

## 8. Skills

No cargué ningún skill: no hubo página, informe visual, gráfico ni documento (código de la app, pruebas y este informe de texto). Los skills de la lista (artifact-*, dataviz, docx, pdf, pptx, xlsx, docs…) no aplicaban a medias ni del todo. No se usó `code-review` ni `simplify`.

## 9. Cómo llegué aquí

- **Qué supuse:** que «arreglá lo real y dentro de lo aprobado» deja fuera todo texto nuevo y todo gusto; que los tres informes de verificación describen el estado de 717332f tal cual (reproduje los dos importantes antes de tocar nada); que `proto/l-cambiar` sigue siendo la rama de trabajo.
- **Qué pesé más:** reproducir cada hallazgo antes de arreglarlo y ver fallar la prueba nueva con 717332f. Del paso 3 pegado dudé de mis tres primeras hipótesis; las descarté midiendo (la causa que quedó explica por qué la instrumentación lo esconde).
- **Dónde tengo dudas:** (a) la causa del paso 3 pegado: la corrección funciona y la evidencia es consistente, pero el mecanismo exacto de Chromium es hipótesis; en Safari de iPhone no sé si ocurre (WebKit de escritorio nunca lo mostró); (b) que la corrección cambie la fase de los cuadros me parece inocuo (los cuadros de la falla muestran un paso normal), pero lo medí solo con el arnés; (c) mi arreglo del paso 4 elige «la primera tuya de `rank()`» aunque el motor ese mes ponga lo de más en «Faltan de anotar»: el encabezado y el pago del mes del paso 5 pueden no coincidir en ese caso borde (no lo vi en pantalla; el paso 5 no se tocó).
- **Sesgos:** escribí la prueba y la corrección de u18 yo; la prueba es el guion del verificador con una aserción más, y la vi fallar antes con 717332f (4/7, 3/8 y 6/12 según la corrida). `q1d` y `t6g` también las escribí yo, y las vi fallar con 717332f. No hay revisor independiente de estas tres (punto 11).
