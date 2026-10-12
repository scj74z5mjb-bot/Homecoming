# Estado del proyecto Homecoming

**Actualizado:** 2026-10-05 (noche), por Claude: **v7.56 publicada en el enlace de prueba, versión 5** (`proto/l-cambiar` @ 1ab6204: 6l R «Tu mes» + tanda v7.56 de 6l S + cierre), después del revisor Sonnet («publicar»), el revisor iPhone (recibo en columna en 16 casos) y la primera prueba en **WebKit** (cero errores de consola, números iguales a Chromium; riesgos de letra a 320 px: el logo empuja el engranaje, recibo apretado; en `docs/investigacion/2026-10-05/v756/WEBKIT.md`). Propuestas de los comentarios del 5 oct mandadas a Wilmer (`docs/investigacion/2026-10-05/propuestas/`): espera 5 respuestas (¿Cuál me conviene? A/B, Ajustes hoja o pantalla, círculo del recorrido, recibo opción A, cómo le pagan al barbero) y W1–W11 del cierre de v7.56 (`docs/investigacion/2026-10-05/v756/CIERRE.md`). Chat de finerd corriendo (`session_019RneYDSAYs98XyRqCZuzyd`, rama `claude/investigacion-finerd`). Decidido: lo de más nunca a «Faltan de anotar», umbral ₡5,000, no reescribir historia.
**6 oct:** Wilmer decidió T1 A, Ajustes a pantalla completa, «Atrás» y textos no-rótulo en blanco de noche, círculo siempre, recibo A, barbero gana diario (spec 6l T); v7.57 en construcción: `wf_ff6d8212-793` hizo pruebas (txt 28 casos, ui 17) y los dos grupos (proto/t-txt 12 commits; proto/t-ui ~22 commits, suite verde y tourtest verde hasta que 420a7ca rompió tuitest); se detuvo y sigue en `wf_2982caa5-942` (`v757-seguir.js`, agentes del modelo rápido: terminar UI, unir, verificar, cerrar). **7 oct:** v7.58 (textos) cerrada y publicada en `beta-prueba` (f54e81c; sw v7.58, noindex, bóveda de prueba comprobados); Wilmer aprobó las 15 variantes de «de las que anotaste». **v7.59 (matemática) cerrada y en `beta-prueba`** (bee9a6e; sw v7.59; el adversario comparó modelos propios en ~4.000 escenarios con 0 diferencias; informes en `docs/investigacion/2026-10-08/v759/`). Wilmer decidió todo lo recomendado (8 oct; en el spec antes de 6l U); A, C y `text-align` entran en v7.60. **`beta-prueba` en v7.59.1 (8 oct):** doble toque sin acercar (94c47e6, causa no confirmada) y flecha de la etiqueta pegada a la burbuja (d525276); 16 de 18 pruebas en verde, `v758test` p20 (spec viejo en esa rama) y `tuitest` u15 (inestable de antes: 1 de 3 sola, salto de 218 px en WebKit). **Wilmer lo confirmó en su iPhone (8 oct): «ya revisé, arreglado».** **Pasar 94c47e6 y d525276 a `proto/v760` cuando termine v7.60.** **v7.60 (miles al escribir, P8 b «520.000», A, C, `text-align`) en construcción** en `proto/v760` desde 46f5f1d (`wf_12a908cf-108`, script `v760.js` en el scratchpad). **6l S sin pendientes (Wilmer, 6 oct):** contestó T1–T9 y P1–P9 de `lista-6l/para-wilmer.md` con lo recomendado (P2 b, P3 A, P6 a, P8 b); anotado al inicio de «Arreglos» de 6l S. Sigue v7.58. **v7.57 cerrada** (`proto/l-cambiar` @ 10ded26; revisor: «se puede entregar»; Wilmer decidió los 4 puntos del cierre, ver spec antes de 6l U). **`beta-prueba` publicada con v7.57** (c79826a: v7.57 + bóveda + sin `presupuesto.html` + `noindex`; comprobado con GET: sw v7.57, `x-robots-tag: noindex`, presupuesto 404, `x-hc-boveda: boveda-prueba`). Espera que Wilmer la mire en su iPhone. **Causa probable de los reinicios (6 oct):** la máquina siguió encendida desde la 1:14; a las 14:11 solo arrancó de nuevo el proceso de la sesión: la plataforma suspende la sesión sin turno en curso aunque haya workflows de fondo. Remedio probado: un latido (Monitor) cada 20 min. **Corrección (7 oct, 00:24):** con el latido corriendo se reinició igual, y esta vez fue la máquina entera (arrancó a las 00:24 con otro kernel). Hay dos tipos: la sesión suspendida y la máquina reemplazada por la plataforma. Ninguno se evita desde aquí; se mitiga con commits frecuentes y reanudando los workflows. **Wilmer (8 oct): «el latido no sirve de mucho, dejémoslo morir».** No se pone más latido; se mitiga solo con commits y push seguidos, resultados de la suite guardados apenas salen, y al reanudar se le dice al agente nuevo dónde quedó el anterior. Error: un agente imprimió 260 caracteres de la línea `const WEBP=` (sin escribirlos en archivos). **Lección de uso (6 oct):** un constructor con ~700k de contexto que espera pruebas largas vuelve a cargar todo el contexto en cada espera de más de 5 min; las esperas largas van en un solo `until` y las tandas son más cortas. Pidió hacer **los 5 puntos de T7 antes de la beta** («el beta lo quiero lanzar bien construido»), incluido el ingreso sin día de pago; propuestas listas y mandadas (`docs/investigacion/2026-10-06/beta5/para-wilmer.md`: Netlify, 3 pruebas en iPhone en la vista previa del PR #1, 8 preguntas, W1–W11 con capturas); el borrador del spec es `spec-borrador.md` (6l U), se pega cuando decida. **Decidido (Wilmer, 6 oct, beta5):** respaldo automático escondido en la beta (queda la copia en archivo; cambia lo de 6j del 29 set); «Ya pagué» con interés calculado (A); la bienvenida pide instalar en iPhone (B); «Contanos» por WhatsApp al número de la encuesta; encuesta recortada; ingreso sin día fijo con enlace en la pregunta del ingreso y en Ajustes; W1–W11 todas «a» («voy a confiarte»). **Horas (Wilmer, 6 oct):** preguntarle a todos, como última pregunta de la bienvenida, «de una forma cute o bonita… no sé, ideas»; **eligió B** («quedó bello, la opción recomendada definitivamente»): «¿Cómo es tu semana de trabajo?» con tarjetas 20/40/48/60 h y «Otro número», reloj de arena, «No sé» = 40 h (173); detalle en `docs/investigacion/2026-10-06/horas/opciones.md` (incluye «Borrar todo» reinicia `hw`, prueba 19). **Prueba 1 del iPhone (6 oct, en `beta-prueba`):** al abrir el ícono «salieron mis números» (contra lo que decía Apple en 2020; abrió como app, en pantalla completa, sin barra de Safari: los datos de Safari sí pasan a la app instalada en su iOS). **Por eso Wilmer cambió la pregunta 3 (6 oct):** la bienvenida no pide instalar; una tarjeta en Hoy invita a ponerla en el inicio y un recordatorio de copia cada 30 días (opción A de U3). **Pruebas 2 y 3 (6 oct):** la 2 no se hizo: Wilmer buscó una opción de WhatsApp dentro de la app («no hay opción de whatsapp… creo que no lo construiste»): es «Contanos», decidido hoy y todavía sin construir; la prueba era mandarse el enlace por WhatsApp y ver si abre Safari (pendiente; yo la había leído mal como hecha); la 3, la app queda en el inicio (sin capturas de los botones: los textos de la tarjeta de instalar se escriben con los nombres de iOS y se prueban con la beta). Falta: Netlify (ramas `beta` y `beta-prueba`, Deploy Previews None, Usage) Netlify: Wilmer activó los branch deploys `beta` y `beta-prueba` en `nacatamal`; permiso para subir `beta-prueba` («ahora qué») y `beta` («para la beta, tenés mi bendición», 6 oct). `beta-prueba` publicada (087c583: v7.56 + bóveda por contexto; GET dice `x-hc-boveda: boveda-prueba`). **Créditos de Netlify (cuenta gratis, 6 oct):** 192.5 gastados (10 «Production deploys» × 15 = 150; ancho de banda 22.3; IA 15.2, de una vez que Wilmer la usó); si el tope es 300 quedan ~107 y al acabarse se pausa todo el sitio. Después de subir `beta-prueba` seguían quedando 107.5 de 300 (período del 11 set al 11 oct; se recarga el 11 de cada mes, supuesto). **Wilmer delegó los créditos a Claude (6 oct: «administra esto vos»).** Regla: hasta el 11 oct, a lo sumo una subida a `beta-prueba` por versión lista y una a `beta`; nunca `main`; vistas previas apagadas; antes de cada subida, pedir a Wilmer el saldo solo si hace falta (él no quiere pensar en esto). Si los créditos bajan de 40, no se sube nada hasta la recarga. `beta` se sube cuando v7.57 y lo de beta5 estén construidos, verificados y vistos por Wilmer en `beta-prueba` (regla 12). Hallazgo: la vista previa del PR #1 ya escribe en la bóveda `boveda` de todo el sitio. Ultracode siempre. **8 oct (tarde): v7.60.** El workflow de v7.60 terminó (`proto/v760`; CIERRE en `scratchpad/build760/CIERRE.md`, por pasar a `docs/investigacion/2026-10-08/v760/`). Error mío hallado al leerlo: el guion limitó P8 b a colones (Wilmer no lo dijo); corregido en 9f72bc7 (m-03/m-04 fallan con lo anterior). 94c47e6 y d525276 pasados a `proto/v760` (88ccb74, 9a964ae). Unión en `beta-prueba` hecha en local (f5db83f, sw v7.60), **sin subir**: el revisor de entrega halló que en Armá tu plan un saldo con céntimos más una tecla se multiplicaba por 1000 (wizFill deja `defaultValue` vacío) y que la regla 3 del constructor daba 1.50 al escribir «1,500» sobre céntimos. **Wilmer decidió (8 oct, con 3 fotos):** solo cuotas sin «Primero…»; «Primero {name}. Ninguna cobra intereses.» y pidió **opciones de rediseño de esa parte de Tu plan** (agente del modelo grande corriendo, lee el chat de interfaz, salida en `scratchpad/tuplan/`); quitar el cero de la izquierda; «¿Por qué este orden?» escondida. Spec al día (c109370). Construcción de eso en `wf_af538fc6-b27` (`scratchpad/v760b.js`, salida `build760b/`). Después: unir otra vez en `beta-prueba`, suite completa, revisión final, subir y verificar con curl. tourtest falló una vez en la suite cargada (girar, un cuadro con animación a los 900 ms); solo, pasó dos veces. **12 oct: pase al chat nuevo de la app.** Wilmer (12 oct): «revisar este chat homecoming que siento que está demasiado grande y te toca releerlo con demasiados tokens no?», y pidió seguir las instrucciones del chat de diseño (latido de tokens, handoff, trabajos separados por rama). En el cierre: memoria corta `docs/MEMORIA-CORTA.md` (la carga el hook, menos de 10,000 caracteres), latido de tokens y pase traídos de la rama de diseño, `.claude/settings.json` con el modelo grande y esfuerzo xhigh para los chats nuevos, handoff en `docs/handoff/2026-10-12-app.md`, informes de v7.60b y su guion en `docs/investigacion/2026-10-08/v760b/`. v7.60: construida en `proto/v760` @ b4fff4e (D1, D2, D3, R3, T1, T2; `v760b.py` 35 PASA); faltan adversario, revisores y cierre (cortados el 8 oct por el límite de uso; Wilmer: «metí 50 usd veamos que tal nos va»). `beta-prueba` sigue en v7.59.1. Lo que sigue, en orden: cerrar y subir v7.60; W23 y N58-5 del mensaje del chat de diseño (`docs/investigacion/2026-10-12/mensaje-chat-app.md` en su rama); v7.61 (Tu plan B, fecha quieta, empate). **12 oct (noche), chat nuevo de la app:** arrancó (Wilmer: «quiero que arranques»). Corren, solo informan: `revisor-entrega` sobre el pase y los hooks (d47743a a 8423cff), un adversario y `revisor-entrega` sobre v7.60b (46d8af1..b4fff4e); después `revisor-iphone`. Informes en el scratchpad `cierre760/`, se copian a `docs/investigacion/2026-10-12/v760-cierre/` al cerrar. **Página de preguntas para Wilmer (decidido 12 oct, «A+B»: «Sigo tu recomendación todo bien, empezá»):** página nueva de claude.ai (no toca sus enlaces) con en qué estoy y una tarjeta por pregunta; sus respuestas se guardan en la página (capacidad `db`, las leo con ArtifactData) y, si guardar falla en su iPhone, «Copiar mis respuestas» para pegarlas en el chat. La construye un agente del modelo rápido; la revisa otro modelo (`revisor-entrega` con el modelo grande), porque `revisor-entrega` corre con el mismo modelo que construye. Primera tanda: prueba de guardado, «cuándo terminás» (`ct_debts1_b`) y el visto bueno de las reglas de M. No se pregunta otra vez «Más abajo» a 320 px: ya decidido (1 y 3 oct: se queda y se va a los 6,5 s).
**No se carga solo** (desde el 12 oct): el hook `.claude/hooks/cargar-memoria.sh` carga `docs/MEMORIA-CORTA.md`, que pide leer este archivo entero con Read. La historia, las decisiones con las palabras de Wilmer y las lecciones están en `docs/BITACORA.md`, que se lee solo cuando hace falta historia.
**Regla de este archivo:** se actualiza en cada hito (termina un workflow, sale una versión, Wilmer decide algo, antes de arrancar algo largo). Si algo de aquí choca con el repo, manda el repo y este archivo se corrige. Lo que no está escrito en un archivo en git se puede perder.

---

## 1. Dónde estamos, en diez líneas

> **Ojo (12 oct):** las secciones 1 a 10 son del 2 oct y no se pusieron al día (dicen v7.51 y `proto/union`). Lo vigente está en el encabezado de arriba, en `docs/MEMORIA-CORTA.md` y en el handoff más nuevo de `docs/handoff/`. Las reglas de §7 y el registro §7b sí siguen vigentes.

1. La app publicada (Netlify publica `main`) es la **v7.16**. Nada de lo de después está publicado.
2. La rama de trabajo `claude/dreamy-faraday-wt46rh` tiene la **v7.51** (caché `homecoming-v7.51`): 38 arreglos de revisión de código, sin texto nuevo. Lo visible espera el visto bueno de Wilmer.
3. El **prototipo de simplificar (spec 6l)** está en `proto/union` @ 5a8901a (caché `homecoming-v7.53`): 6l + v7.51 + recorrido que no se corre + anillo animado + etiqueta D a la derecha sin balanza en Tu plan. El enlace de Wilmer tiene la versión de d6efcec (sin la etiqueta nueva); el **enlace de prueba** tiene 5a8901a (sección 4).
4. El 2 de octubre terminó la prueba del prototipo: 10 personas simuladas, 8 adversarios, medición antes y después. **Veredicto: más corto y legible, pero no listo para gente real.** Las 10 personas vieron el pago contado dos veces al terminar Armá tu plan.
5. **Ese doble conteo ya está en la v7.51** (no en la v7.16 publicada, que tiene otra versión de `monthPayments`; el caso no se corrió en la v7.16).
6. Hay 11 decisiones para Wilmer (D1–D11) y una lista de arreglos que no necesitan decisión (sección 6).
7. Memoria entre sesiones: este archivo (~5k tokens) y `docs/BITACORA.md` (~58k) se cargaban solos; total ~63k de un tope de 100k (desde el 12 oct el hook carga solo la memoria corta). Falta la prueba de preguntas (sección 5).
8. Hay un candado: ningún push de Claude puede tocar `main` (`.claude/hooks/no-main.sh`).
9. Wilmer va a seguir desde su propia computadora cuando la tenga (sección 8). No usar la Mac del empleador.
10. La idea de deudas en colones y dólares está guardada como idea, **sin decisión y sin implementar** (`docs/propuestas/2026-10-02-colones-dolares.md`).

---

## 2. Ramas y commits

| Rama | Commit | Qué es | ¿En GitHub? |
|---|---|---|---|
| `main` | 3ab9535 | v7.16, la publicada. Último cambio: README de Wilmer, 28 set. **No se toca.** | sí |
| `claude/dreamy-faraday-wt46rh` | ver `git log -1` | Rama de trabajo. v7.51 + spec + investigación + herramientas + memoria | sí |
| `proto/union` | 5a8901a | Prototipo 6l completo (unión de v7.51, recorrido, anillo, etiqueta D sin balanza). Caché v7.53 | sí |
| `proto/tour` | 7989cb7 (GitHub) / e56c9d0 (local) | Arreglo del recorrido; ya unido en `proto/union` | sí |
| `proto/anillo` | fbb7d2e | Anillo animado; ya unido en `proto/union` | sí |
| `proto/carril-1`, `proto/carril-2` | c64aaac, 86f0b8a | Carriles de construcción del prototipo; ya unidos | no |
| `claude/keen-newton-oi0v5e` | 9ffc3a4 | **No es de esta sesión.** No tocar | sí |
| `adv-*`, `r10-08`, `worktree-wf_*` | varios | Restos de workflows anteriores. Sin valor propio | no |

- **PR:** scj74z5mjb-bot/Homecoming#1 existe. **Nunca mergearlo.**
- **Worktrees** (solo en este contenedor): `.claude/worktrees/union`, `tour`, `anillo`, `carril-1`, `carril-2` y ~40 `wf_*` viejos. Todo lo importante ya está en GitHub.
- **Commits clave del 1–2 de octubre** en la rama de trabajo: bbc864a (spec 6l G, recorrido), b8bbe4d (spec 6l H anillo e I balanza), bb59c87 (idea colones/dólares), 276e059 (candado de main), 9c35e78 (espejo), 088b230 (plan de memoria), abf532c (informes del prototipo), c06ee88 (hooks de memoria), 06e9426 (herramientas del prototipo).

---

## 3. Lo último que pasó (1–2 de octubre)

- **1 oct:** Wilmer mandó dos videos del recorrido «pulgoso» que se corría al bajar. Pidió animaciones fluidas, cajas quietas, y que en «Tu plan» se vea la tarjeta entera con otras formas de destacar el monto. Se mantiene «Más abajo» («por el momento sí me gusta»). Quedó en el spec 6l G.
- **1–2 oct:** workflow `wf_ad926c86-66e` (32 agentes, ~10,5 h, 0 errores, tres cortes del contenedor en el camino): unión de v7.51 con el prototipo (1 bloqueante arreglado: R2-09, el año solo en pagos de otro año), recorrido «quieto y pegado» (3 rondas de adversario), suite 27/27, 10 personas, 8 adversarios, medición y síntesis.
- **1 oct:** anillo de «Debés en total» que se dibuja al aparecer (pedido de Wilmer: «añade una animación de carga cuando aparezca»). Spec 6l H. Prueba `pruebas/anillotest.py` (12 casos).
- **1 oct:** prompts para cambiar o redibujar la balanza de «Tu plan» (`arte/prompts/plan-v753.md`, spec 6l I). Wilmer los tiene; falta que genere en ChatGPT y elija.
- **2 oct:** idea de colones y dólares analizada (Paso 0) y guardada sin decisión. Candado de `main`. Script de espejo (`herramientas/espejo.sh`). Plan de memoria acordado (tope 100k). Hooks de memoria instalados y probados.
- **2 oct, tarde:** `pruebas/tourtest.py` esperaba la etiqueta D vieja (9 casos rojos). Puesta al día en `proto/union` 2267834 (vista fallar con d6efcec, pasa completa con 5a8901a, 0 errores de consola). Revisor: falta un ancho entre 321 y 389 con D (375/393); el umbral 375 de la prueba es aproximado (la app mide).
- **2 oct, tarde:** Wilmer reportó tres cosas; propuestas en el spec 6l K (deuda del inicio sumada a las propias desde Deudas: reproducido, 100k + 50k + 50k = 200k), L («Cambiar» del paso 5 obliga a repasar todo; propuesta «Volver a tu plan» y deudas tocables) y M (coma de miles al escribir; Wilmer tenía al revés lo del inglés: en-US es 1,234.56, igual que la app hoy). Commits b2dee32 y c1f195e. Esperan su sí; recomendado K y L primero, M aparte.
- **2 oct, noche:** K y L construidos en `proto/l-cambiar` (sobre `proto/union` 2267834). Workflow de búsqueda: el caso de Wilmer puede ser D1 («Ya pagué» antes del plan) o dos copias abiertas (total 200 mil exacto). Pruebas independientes desde el spec (`cambiartest.py` 32 casos, `iniciotest.py` 14), 17 pruebas de siempre sin cambios; la revisión adversarial halló 2 bloqueantes en K (Guardar vacío quitaba la deuda; datos viejos renombrados se borraban al abrir) y 4 más: arreglados en 6 commits (91a0633…e65c630). Falta: ronda 2 (casos de la revisión dentro de las pruebas + segunda revisión), caché v7.54 y enlace de prueba.
- **2 oct, ~9:30 UTC:** publicados el prototipo nuevo y la página de resultados. Informes copiados a `docs/investigacion/2026-10-02/prototipo-6l/`.

---

## 4. Artefactos publicados (claude.ai, privados de Wilmer)

| Qué | Enlace | Cómo se actualiza |
|---|---|---|
| **Enlace de prueba** del prototipo (aquí va todo cambio antes del de Wilmer; regla 12) | https://claude.ai/artifact/Pq23PKGVgP7S62pxtwghxU (versión 5, 1ab6204: v7.56, 5 oct) | igual que el de abajo, sin `url` la primera vez y con la misma ruta después; título «Homecoming prototipo prueba» |
| Prototipo de Wilmer (protegido: publicar pide su permiso) | https://claude.ai/artifact/CK7ei7Vd3XkQqp75rb82nx (versión 5, d6efcec, app como página principal) | `bash herramientas/prototipo/armar.sh proto/union <carpeta>`, probar con `herramientas/prototipo/probar.py`, publicar `index.html` con `files` = app.html, stk/*, icons/* en la misma URL |
| Resultados de la prueba del prototipo | https://claude.ai/artifact/BZButdaEDYUjUm6kB3gnjf | `docs/investigacion/2026-10-02/prototipo-6l/pagina/gen.py` genera el HTML desde `datos.json`; las imágenes y videos salen de los informes |
| Abanico de opciones de simplificar | https://claude.ai/artifact/6bbHrxc6VnHYDEmVcHSuRe | versión 2, con imágenes embebidas y zoom |
| Voces (presupuesto, dos rondas) | https://claude.ai/artifact/6ppsezodMUVsdcLKcfsiYF | versión 4 |

El prototipo publicado es la app misma como página principal (sin iframe ni saltos de archivo: la v2 con iframe se iba para abajo en iPhone y la v3 con salto no cargaba en el visor), sin sus etiquetas doctype/html/head/body, sin service worker ni manifiesto. Arriba lleva una barra «Prototipo · no es tu app», un selector A–E de la forma de destacar el monto (arranca en D) y «De cero» con confirmación propia. Las descargas (CSV, .ics, respaldo) no funcionan dentro del visor. **Pendiente de Wilmer:** confirmar en su iPhone que la v5 carga y ya no se va para abajo (la causa nunca se reprodujo), y ver la etiqueta D en el enlace de prueba antes de pasarla a su enlace.

---

## 5. Próximos pasos, en orden

1. **Wilmer lee la página de resultados** y decide D1–D11 (sección 6). Lo que cambie texto pasa por el spec y por él antes del código (reglas 1 y 7).
2. **Prueba de la memoria — EN PAUSA hasta el fin de semana del 3–4 oct.** Wilmer quiere conectar GPT con Claude para que la hagan juntos (Wilmer, 2 oct: «dejemos pendiente esto para conectarlos el finde, quiero conectar gpt a vos y que hagan esto juntos»). Ya existen 344 preguntas con su clave en el scratchpad (`memoria/prueba-memoria-preguntas.txt`: 30 de Claude, 197 de un agente del modelo grande desde las fuentes, 117 del modelo rápido independiente); si el scratchpad se perdió, se rehacen con el mismo método (preguntas desde la conversación y git, sin leer ESTADO ni BITACORA). Para conectar GPT hace falta una clave de API de OpenAI como secreto del entorno o un conector; Claude no puede llamar a otros servicios sin eso. Plan previo: mostrarle a Wilmer las 20–30 preguntas (él agrega las suyas), correr un agente sin la conversación que solo lea ESTADO.md, BITACORA.md y el repo, comparar con lo que pasó, agregar lo que falte. Tope 100k entre los dos archivos; si no alcanza, se sube con motivo.
3. **Tanda de arreglos sin decisión del prototipo** (sección 6.1), en `proto/union`, un commit por arreglo, cada uno con su prueba que falle antes.
4. **D1 y D2** cuando Wilmer decida: son los que más sintieron las 10 personas.
5. **Prueba con 5 personas reales**, incluidas la tester y su hija. Tarea central: «pagá en Hoy y después armá tu plan». Ver `docs/investigacion/PLAN-PRUEBAS-BETA.md`.
6. Después de esa prueba: cerrar D5, D6 y D7 (maquetas B.3–B.5), y decidir si el prototipo pasa a la rama de trabajo como versión.
7. Pendientes de antes que siguen vivos: los de CLAUDE.md («Pendientes») y la sección 6.3.

---

## 6. Decisiones de Wilmer pendientes

### 6.1 No necesitan decisión (arreglan algo que dice una cosa falsa)
F3 B1 (la deuda «Todas mis deudas» se llama «Tu cuota») y B2 (día 31 en un mes de 30); F4 B1 («Seguir con X» aunque el plan empieza por otra), B2 (frase del primer sticker falsa con nada ganado) y B3 (pagos que vencen antes de «hasta que te paguen»); recorrido G: los 2 bloqueantes de la ronda 4 (dedo apoyado al abrir el consejo; salto de la página al volver); cuotas B2 («termina en» y el .ics cuentan solo la cuota) y B3 (pago de más guardado como «Intereses»); el campo del día que viene en «1» (escribir 20 da 120 → 31); «la que cobra más intereses» con tasas iguales o «No la sé». Detalle en `docs/investigacion/2026-10-02/prototipo-6l/SINTESIS.md` (c) y `adversarios/`.

### 6.2 D1–D11 del prototipo (recomendación de la síntesis entre paréntesis)
- **D1** Pagos anotados a «Todas mis deudas» al armar el plan, el doble conteo (b: lo pagado este mes cuenta como el pago del mes del plan nuevo; cambia lo decidido en 6e5).
- **D2** «Más abajo» encima de la fecha del pago (que esquive el texto de la tarjeta principal y los avisos, y se vaya sola a los 3 s o al primer movimiento). Ojo: Wilmer dijo el 1 oct que «Más abajo» le gusta y se queda; D2 no lo quita, lo corrige.
- **D3** Palabras para quien no tiene salario (neutras: «el día en que te llega la plata»; las horas se quedan).
- **D4 — DECIDIDO y CONSTRUIDO 2 oct:** forma D a la derecha del número en dos líneas, sin balanza en la tarjeta de Tu plan (abajo solo a 320). Spec 6l J; `pruebas/etiquetadtest.py`. Falta que Wilmer lo vea en el enlace de prueba.
- **6l K, L, M — DECIDIDO 2 oct:** K recomendada (pero primero reproducir su caso: la deuda del inicio le apareció **al terminar Armá tu plan**); L puntos 1 y 2 con «Volver a tu plan» (quiere ver variantes dinámicas); M después de K y L, en el enlace de prueba, forma «₡520,000», pantallas sin decimales.
- **Etiqueta D:** le gusta en su iPhone, «pero centrala»; falta mostrarle qué se centra. **Prototipo en su enlace:** carga y ya no se va para abajo (confirmado por Wilmer, 2 oct).
- **D1:** explicado el 2 oct con ejemplo y hoja de capturas (a, b, c, d; recomendado b si alcanza y preguntar si no). Espera su elección.
- **Decidido 3 oct (spec 6l N):** K-1 «Lo que falta anotar», K-2 pago proporcional, aviso K-5, «Lo de más» en el mismo paso, logo a Hoy (no en la bienvenida), vuelve la pantalla del nombre, topes 30/40 con sacudida, etiqueta C. Todo por construir en `proto/l-cambiar` cuando termine la ronda 3 de pruebas.
- **Por hacer (Wilmer, 3 oct):** tocar el logo o el nombre de la app vuelve a Hoy desde cualquier lugar (spec 6l N).
- **Respuestas de Wilmer (3 oct, spec 6l N):** 1–3 nota y seguir; 4 «explicame otra opción» (no quiere que el total baje a lo anotado); 5 sí, con aviso; 6 cambiar «Lo de más» ahí mismo en el paso 5; 7 D1 espera; 8 opción C.
- **D5** Camino C, B.3 (b: frase y dos botones, nombrando la otra opción).
- **D6** Ajustes, B.4 (b: una fila por dato, más un aviso al guardar).
- **D7** Compra a cuotas, B.5 ((b)+(c) y la frase (ii) «Zapatos: última cuota este mes»; la (i) actual es falsa).
- **D8** Lo de más al agregar una deuda (mantenerlo y avisar «Tu pago al mes pasa a ₡X» antes de guardar).
- **D9** Solo compras a cuotas: «₡0» en Hoy (que las horas cuenten las cuotas si no hay deudas con interés).
- **D10** «¿Te cayó plata extra?» contra «un pago que ya hiciste» (que el botón diga lo que hace).
- **D11** Píldora del idioma «siempre visible» (dejarla como está).

### 6.3 Otras pendientes
- **v7.51, lo que se ve:** oscurecer la hoja bajo la confirmación, «vence el 30», fecha larga en el historial, letra de los stickers de código, aguinaldo cada año, recarga sola con versión nueva; correcciones de a3. **F7** (volver a donde estabas en la hoja madre; el prototipo ya lo hace). **F9** (IBAN sin aviso; necesita texto nuevo).
- **«setiembre» o «septiembre»** (6e5 D; el spec 6l F4 escribe «setiembre», la app dice «septiembre»).
- **Spec 6l B.1–B.5 y las reglas de 6l F**, con el resto de este informe.
- **Palabra para lo de más** (Lo de más / El empujón / El extra) y **dónde va «Me cayó plata extra»** (6l B.1 y B.2).
- **Lista b de campos** (textos de la revisión de v7.50) y **la foto del estado de cuenta de la hija** para las minicuotas.
- **La balanza de «Tu plan»:** generar en ChatGPT el chorreador (recomendado) o la balanza redibujada (`arte/prompts/plan-v753.md`), mirar a 96×72 y elegir; después noche con `herramientas/noche_nueva.py`.
- **Las decisiones viejas de CLAUDE.md «Pendientes»** (6e5 D, 6e7 B y D, v7.29, respaldo 6j paquetes 3–4, peso de la app, contraste del rojo de noche, tasa «No la sé» a actualizar en enero 2027).
- **Computadora propia** (sección 8) y, opcional, **GitHub Pro** para proteger `main` en GitHub (repo privado: la protección de ramas solo existe en planes de pago).

---

## 7. Reglas de trabajo vigentes (además de CLAUDE.md)

**Con Wilmer**
- Español de Costa Rica con voseo, frases cortas, voz activa, sin relleno. Al final de cada respuesta, «Cómo llegué aquí» (supuestos, qué pesé, dudas, sesgos). Fuentes listadas y evaluadas cuando se consulta algo externo. Decir cuándo se equivoca y no ceder solo porque insiste (pasó con el tamaño de la memoria: 200k y 250k no; 100k sí, porque cambió el número).
- Avisar antes de acciones que no se pueden deshacer o que salen afuera. Contar los errores propios sin que pregunte.
- **Todo lo que ve Wilmer va en español, también los avisos cortos de avance** («Estoy revisando…»). El 1–2 oct varios salieron en inglés; él no lo reclamó, pero va contra su preferencia (lo notó el agente de la bitácora).
- Skills (regla 11): revisar la lista antes de cada entregable, cargar los que apliquen y decir cuáles se usaron. Para páginas: `artifact-design` (o `Artifact` quickstart) y `dataviz` si hay gráficos (validar la paleta con su script).

**Modelos (Wilmer, 2 oct; nombres de modelos fuera del repo, ver regla de Git):** tres niveles: el **rápido**, el **grande** y el **más grande**. Wilmer: «cuando sea necesario para ahorrar, PERO SIN COMETER ERRORES, sentite en la libertad de delegarle [al rápido] código, por ejemplo en workflows de código menor, o agentes; una combinación [del grande y del rápido] es un buen approach». Regla: el rápido para código menor y tareas acotadas con instrucciones exactas; el grande para diseño, decisiones, matemática y revisión final. Lo que haga el rápido pasa por las mismas pruebas y por la revisión del grande antes de entregarse. El revisor de entregas (`revisor-entrega`) corre con el rápido porque es otro modelo que el autor.
**Menos palabras (Wilmer, 3 oct):** «siempre me inclino a la menor cantidad de palabras y deberías de pensar así para este proyecto». Al proponer textos, nombres o pantallas: la versión más corta que se entienda.
**Desde el 6 oct, por el uso (Wilmer: «debido al usage, volvemos a [el grande] comandando y [el rápido] haciendo»):** la sesión principal corre con el grande y orquesta, decide y revisa al final; los agentes de los workflows corren con el rápido (`model` del rápido en cada `agent()` que no tenga `agentType`). Sin errores sigue mandando: todo lo del rápido pasa por pruebas que pueden fallar, revisor y la revisión final del grande. v7.57 ya tenía sus constructores corriendo con el grande; se dejan terminar y lo demás pasa al rápido.
**Cuando la sesión corre con el más grande (Wilmer, 3 oct):** «usa [al grande] para workflows y tareas medianas y pequeñas». O sea: el más grande decide, diseña y hace la revisión final; el grande hace los workflows y las tareas medianas y pequeñas. Sin errores sigue mandando sobre ahorrar. **Una foto por cosa (Wilmer, 3 oct):** «dame una foto por cosa», «dame las imágenes en orden y con su respectiva pregunta».

**Git**
- Push a la rama de trabajo cuando haga falta. Otras ramas se pueden subir si no tocan `main` (Wilmer, 2 oct: «no tengo problema siempre y cuando no afecte la rama principal»). **`main` nunca:** lo bloquea `.claude/hooks/no-main.sh` (mira solo los pedazos del comando que son un push; 16 casos probados).
- El hook PreCompact sube solo su carpeta `docs/respaldo-auto/<sesión>/` a la rama de trabajo (Wilmer lo autorizó).
- Mensajes de commit en español, con el trailer de la sesión (`Co-Authored-By` y `Claude-Session`, que pide el entorno). Fuera de ese trailer, nunca nombres ni identificadores de modelo en commits, código o documentos.
- Mensajes de commit largos o con palabras como «main»: escribirlos en un archivo y usar `git commit -F` (el candado lee el comando).

**Privacidad**
- Hay un Excel privado con el presupuesto familiar de Wilmer en las subidas de la sesión. No se sube, no se pasa a agentes, no se nombra el archivo (lleva apellidos), no se copian sus montos. A todo agente: «NO abras ningún .xlsx».
- **Montos que Wilmer pasa en sus mensajes o prompts** (por ejemplo, el AMEX del prompt de colones y dólares): **no son datos privados** y pueden ir al repo. Wilmer, 2 oct: «Me da igual los números que te paso, no son pii y si lo fueran ya están filtrados en internet». Esto no cambia lo del Excel privado ni los apellidos (siguen fuera), hasta que él diga otra cosa.
- Nunca imprimir la línea `const WEBP=` de `app/index.html` (megas de base64): usar `grep -v '^const WEBP='` o rangos de líneas.
- El registro crudo de la conversación no se sube a git.

**Workflows y agentes**
- En este contenedor corren 2 agentes a la vez (4 procesadores − 2). La suite completa tarda ~64 min (v751test 16 min, tourtest 22 min). No hacer que cada agente repita la suite entera: correrla una vez por etapa y pasar el resultado.
- El contenedor se corta solo (SIGTERM de la plataforma, sin OOM; 1 oct: 00:21, 05:07, 05:24, 05:32, 19:49, 22:45). Retomar con `resumeFromRunId`; revisar los worktrees por trabajo sin commit de agentes cortados y guardarlo si es coherente. Preferir workflows más cortos.
- Al relanzar, un paso ya terminado puede repetirse (pasó con «recorrido:construir»).
- Los agentes que corren pruebas desde la raíz dejan capturas sueltas (`a1.png`…): moverlas al scratchpad, no subirlas.
- Que la suite pase no alcanza: las personas encontraron el doble conteo que ninguna prueba ve. Leer cada valor.

**Contenedor y archivos**
- El scratchpad es temporal (llegó a 9 GB, con copias del repo de los agentes). Lo importante va a `docs/` a mano; el hook PreCompact copia los `.md`.
- Chromium: `export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. ffmpeg: `pip install imageio-ffmpeg` (binario en `/usr/local/lib/python3.11/dist-packages/imageio_ffmpeg/binaries/`). El Chromium de Playwright no reproduce h264: en páginas con video, poner también `.webm`.
- Memoria de trabajo de Claude en esta sesión: ~1 millón de tokens; compacta al 80 % (`CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=80`).
- **No escribirle (SendMessage) a un agente de un workflow mientras corre** (8 oct): el agente contesta aparte y el workflow se queda esperando su resultado para siempre (pasó con la crítica de v7.60b: 3 h y el guion no avanzó). Si un agente se alarga, se detiene el workflow, se reemplaza su llamada en el guion por su informe (o se le pone un tope en el prompt) y se retoma con `resumeFromRunId`. A los críticos de pruebas: «no corras las pruebas viejas contra una implementación; eso es del constructor».

---

## 7b. Registro de errores (lo que se escapó hasta Wilmer y la regla que lo evita)

| Fecha | Error | Patrón | Regla o candado |
|---|---|---|---|
| 1 oct | Subí `proto/anillo` sin permiso | actuar sin chequear la regla | Candado `no-main.sh` (main) y CLAUDE.md regla 12 |
| 1 oct | Me creí `UNION-v751.md` viejo | no revisar lo que se entrega | Revisor de entregas, punto 1 |
| 2 oct | El candado se bloqueó a sí mismo | probar con un solo caso | Prueba con 16 casos, incluidos los que deben pasar |
| 2 oct | Prueba del espejo mal escrita (`echo 1>a`) | prueba que no puede fallar | Regla 12: ver fallar la prueba |
| 2 oct | Copia de la conversación cortada a las 09:37 | no revisar la fuente | Revisor, punto 8 |
| 2 oct | Prueba de memoria circular (mismo autor pregunta y responde) | corregirse a sí mismo | Preguntas desde las fuentes, otro modelo corrige |
| 2 oct | Clave del examen y preguntas a punto de entrar al repo | archivo en el lugar equivocado | Material de examen en `.txt` en el scratchpad; revisor, punto 3 |
| 2 oct | Avisos de avance en inglés | no revisar lo que se entrega | Revisor, punto 7 |
| 2 oct | Prototipo v3 («Couldn't load this Artifact»): saltaba a `app.html` y solo se probó en una imitación local del visor | suponer que la imitación es el visor real | Regla 12: lo arriesgado a un enlace de prueba aparte; decir «no comprobado en el visor» |
| 2 oct | Prototipo v1 «se pasa yendo para abajo» y la v2 «sin iframe» publicada como arreglo **sin reproducir el fallo** (diagnóstico por hipótesis; sigue sin confirmarse la causa) | diagnosticar por hipótesis | Decir «es una hipótesis» al entregar; pedir grabación antes de dar algo por arreglado |
| 2 oct | v4 y v5 publicadas directo en el enlace de Wilmer el mismo día que se escribió la regla 12 | regla de texto que se salta | **Candado** `enlace-de-wilmer.sh`: publicar en sus enlaces pide su permiso |
| 2 oct | El revisor se corrió **después** de publicar, no antes | proceso en el orden equivocado | Revisor antes de publicar o mostrar; el candado de enlaces obliga a pasar por un enlace de prueba |
| 2 oct | Commit 9187c9f mezcla proceso y prototipo | dos cambios en un commit | Regla 2; el revisor lo mira en el punto 4 |
| 8 oct | El guion de v7.60 limitó P8 b a colones («en dólares sigue el decimal»), algo que Wilmer no dijo; con dólares «1,500» quedaba 1.50. No llegó a Wilmer (lo vi al leer el cierre) | Agregar una restricción «por seguridad» al escribir la tarea, sin marcarla como mía | Toda condición de un guion que no esté en el spec va marcada «supuesto mío» y se le pregunta a Wilmer o se quita; el cierre compara el guion contra el spec |
| 8 oct | Un teclado que compone los dígitos duplicaba el número («1234» → «12,341,234»); escribir o pegar «18000» sobre «18,000» perdía un cero. Hallados por la revisión, no llegaron a Wilmer | Las pruebas de M escribían tecla a tecla con `keyboard.type`, que nunca compone ni pega encima | `v760fix.py` (CDP `Input.imeSetComposition`; fill-01). No comprobado en un teclado real |
| 8 oct | Con solo compras a cuotas, A dejó «Primero Ropa, la más pequeña…» (falso si otra termina antes) y C dijo «la más pequeña» de un préstamo mayor que las cuotas | Se aplicó la decisión a la frase nombrada sin leer cada frase de cada pantalla en el caso extremo | Cuando una decisión esconde o cambia algo en un caso, se abre cada pantalla en ese caso y se leen todas las frases (spec, cierre de v7.60) |
| 8 oct | Volvió el acercamiento con doble toque de v7.12: en el recorrido de Tu plan la pantalla quedó acercada sobre la etiqueta «Esto pagás / al mes»; lo vio Wilmer en su iPhone | **Causa no confirmada (hipótesis):** v7.12 puso `touch-action:manipulation` solo en `html` y en los botones; la propiedad no se hereda (la etiqueta quedaba en `auto`), aunque en teoría Safari cruza el valor de `html` con los de adentro, así que puede ser otra cosa (un pellizco, el navegador de otra app). Ninguna prueba lo miraba: Chromium y WebKit de escritorio no acercan con doble toque | `touch-action:manipulation` en todos los elementos y un respaldo que cancela el segundo toque rápido fuera de botones; `zoomtest.py` falla si algún elemento visible queda en `auto` o si el segundo toque no se cancela; si vuelve, pedir grabación. Un error que Wilmer ya reportó una vez lleva prueba que lo vigile, y una causa sin comprobar se dice como hipótesis |
| 7 oct | En `beta-prueba` (Netlify) Tu plan mostraba la raya (forma A) bajo el monto, no la etiqueta D que Wilmer decidió el 2 oct; lo vio Wilmer | El código dejaba A cuando no había nada guardado; en el enlace de prueba de claude.ai la barra del prototipo guardaba D y lo escondía. Ninguna prueba abría la app sin la barra | Lo decidido es lo que sale sin elegir nada; toda opción «solo del prototipo» se revisa antes de publicar fuera del prototipo (prueba: `tourRs()` en origen limpio da D) |
| 3 oct | Construí «Lo que falta anotar vuelve aunque ya se haya ido» contra lo que yo mismo escribí en el spec, y le pregunté a Wilmer después en vez de esperar; causó 4 errores (pago ₡0, revive en plan terminado, datos sin validar, respaldo distinto) | código antes que spec (regla 1) | Si el código va a hacer algo distinto del spec, primero se cambia el spec y se espera el sí de Wilmer; la revisión adversarial compara código contra spec |
| 3 oct | Le dije a Wilmer «8–14 h» para la lista aprobada (1–11, D1–D11, 6/7/14, M) sin haberla planeado; el plan con el código dio 60–82 h y para el domingo no cabe todo | estimé de memoria, por cantidad de ítems, sin reproducir ninguno | Una estimación de tiempo se da después de planear contra el código, o se dice «sin plan todavía, no sé»; nunca un rango sin base |
| 3 oct | Deshacer no devolvía «Faltan de anotar» cuando el pago la dejaba en cero (desde v7.54) | Ningún caso de Deshacer probaba con la de la bienvenida | Cada regla de 6e5 (Deshacer exacto, horas, logros) se prueba también con «Faltan de anotar» |
| 3 oct | primerusotest en rojo desde 62c6c0e | Se aceptó «falla desde antes» en dos entregas | Si un cambio aprobado rompe una prueba, la prueba se pone al día en el mismo commit |
| 3 oct | Pruebas de dos teléfonos con esperas fijas (q39 cayó con la máquina cargada) | Se copió el patrón de synctest | Esperar la condición (el código, `SY.ver`), no un tiempo |
| 3 oct | v7.55 salió del constructor con 8 errores que bloqueaban (paso 5 distinto de lo guardado, lo pagado volvía como deuda); los atrapó la revisión antes de Wilmer | El constructor se revisó a sí mismo y sus pruebas tenían sus mismos supuestos | Toda tanda pasa por revisores con verificador y un modelo propio de la cuenta antes de publicarse, aunque la suite esté verde |
| 3 oct | Un agente verificador dejó `mc2.py` suelto en la raíz del repo | Escribió con la carpeta de trabajo equivocada | Las instrucciones a agentes dan rutas absolutas del scratchpad; antes de cerrar se mira `git status` en la raíz |
| 5 oct | D7 (`cdcc149`): la memoria «la siguiente es compra a cuotas» sobrevivía a «Borrar todo», «Datos de ejemplo», restaurar y conectarse | Estado de sesión nuevo sin pensar en los caminos que reemplazan los datos | Todo estado de sesión nuevo se revisa contra `reset`, `loadDemo`, `restoreFromFile` y `syncJoin`; prueba `l30` |
| 5 oct | D7 (`cdcc149`): tocar el tema borraba la línea calculada de la compra a cuotas | El tema repone los campos, pero una vista previa que se calcula al cambiar el tipo no se recalcula si el tipo ya venía puesto | Después de reponer campos, el tema recalcula toda vista previa que dependa de ellos; prueba `l31` |
| 5 oct | Recibo en inglés a 320 con los «Cambiar» fuera de columna, desde antes de v7.56 | `botonestest` mide la columna solo en español | Las medidas de diseño corren en los dos idiomas; `l32` cubre el recibo; falta `botonestest` en inglés |
| 5 oct | `a283e37` dejó `v727test` y `v751/r2-04` en rojo durante 8 commits | La suite se corrió al final de la tanda, no con el commit | Antes de cada commit, `grep` en `pruebas/` del texto o dato que se toca y correr esas pruebas (la regla del 3 oct ya pide ponerlas al día en el mismo commit) |
| 5 oct | La unión dejó CLAUDE.md sin la línea de `listatest.py` (al agente le bloquearon la edición) | Choque en un archivo que el agente no puede editar | El orquestador lee «Lo que falta» de cada informe de unión antes de seguir |
| 5 oct | El constructor de 6l R imprimió 30 caracteres de la línea `const WEBP=`, y yo en este cierre 8 («const WE», con `cut -c1-12`) | Ubicar la línea con `grep -n … \| cut -c` | Para ubicarla: `grep -n '^const WEBP=' app/index.html \| cut -d: -f1` (solo el número) |
| 5 oct | Ningún informe de v7.56 dijo «no comprobado en el visor de claude.ai» | La plantilla de informe nombra solo iPhone y Safari | Toda tarea a agentes pide «No comprobado en: iPhone, Safari, visor de claude.ai» |
| 5 oct | El mensaje de `467fbc4` dice «12 commits» y son 11 | Contar a mano | Contar con `git rev-list --count` |

**Qué es candado y qué es intención:** candados (no dependen de Claude): `no-main.sh` (main), `enlace-de-wilmer.sh` (enlaces de Wilmer). Lo demás (revisor, ver fallar las pruebas, nombrar supuestos) depende de que Claude lo haga; el revisor lo controla, pero nadie controla al revisor. Lo que sigue sin cubrir: probar solo en el entorno del autor (Chromium) cuando Wilmer usa iPhone; no hay WebKit en el contenedor.

## 8. Computadora y respaldo

- Wilmer trabaja desde una **MacBook M4 de su empleador** (10 núcleos: 4 de rendimiento y 6 de eficiencia, 16 GB). Recomendación: **no usarla para Homecoming** (propiedad del trabajo, datos familiares, software de control de la empresa). Mientras no tenga una propia, se sigue en la nube.
- Opciones que se vieron para comprar (precios de EE. UU., verificar en Costa Rica): Mac mini **M4 Pro 24 GB / 512 GB** (favorita si el precio está bastante por debajo de su original de $1.399), Mac mini M6 con 24–32 GB (nueva, desde $899 con 16 GB), M2 Pro usada (solo si es barata; revisar bloqueo y MDM). Mac Studio: demasiado para esto. Mac y no PC: por Safari de iPhone y el simulador.
- En la Mac propia: `claude remote-control` en la carpeta del repo, `caffeinate -i` para que no se duerma, `brew install jq` (lo necesitan los hooks), y hasta ~4 agentes con pruebas a la vez con 16 GB.
- **Espejo:** `bash herramientas/espejo.sh [carpeta]` guarda una copia del repo sin borrar ramas, rescata historias reescritas y crea un paquete fijo por fecha (~100 MB cada uno; `GUARDAR=N` deja los últimos N). Probado con un repo falso.

---

## 9. Riesgos y bugs conocidos

- **«Todas mis deudas» se suma a las deudas agregadas desde Deudas** (total doble; spec 6l K, propuesta).
- **Doble conteo de «Todas mis deudas»** al armar el plan (v7.51 y prototipo; `monthPayments`). Es D1.
- **«Más abajo» tapa la fecha del pago** en Hoy (9 de 10 personas) y a medias un botón a 320.
- **El recorrido no está probado en un iPhone real.** Todo se imitó en Chromium. Hay 2 bloqueantes de la ronda 4.
- **La tarjeta del nombre empuja «Ya pagué» fuera de la pantalla** a 320 la primera vez.
- **Armá tu plan no se simplificó** (1 de 10 lo logró del todo; ~30 toques).
- **Con el respaldo encendido, un teléfono en v7.51 recibe compras a cuotas y calcula distinto** (menor, F-cuotas).
- **Peso de la app:** ~5,4 MB (`app.html` del prototipo, 5.417.053 bytes).
- **Ninguna persona simulada dijo «sí, la usaría»:** las 10 dicen «quizá». Son simuladas por el mismo modelo que construyó.

---

## 10. Índice de documentos

- Producto: `docs/HOMECOMING-v7-SPEC.md` (6l = simplificar: A decidido, B elige Wilmer, C cómo se prueba, F reglas del prototipo, G recorrido, H anillo, I balanza).
- Prueba del prototipo (2 oct): `docs/investigacion/2026-10-02/prototipo-6l/LEEME.md` → SINTESIS, MEDICION, SUITE, personas/, adversarios/, recorrido/, maquetas/.
- v7.51 (1 oct): `docs/investigacion/2026-10-01/v751/` (LEEME, CIERRE, revisión de código F1–F10, crítico, palabras ticas).
- Presupuesto ronda 2: `docs/investigacion/2026-09-30/presupuesto-r2/SINTESIS-R2.md`.
- Abanico de simplificar: `docs/investigacion/2026-09-30/simplificar/fase3/ABANICO.md`; la sesión de la tester real: `docs/investigacion/2026-09-30/simplificar/00-sesion-beta-tester.md`.
- Idea colones y dólares: `docs/propuestas/2026-10-02-colones-dolares.md`.
- Arte: `arte/prompts/` (stickers de Astra, arte v7.29, balanza v7.53), `arte/aprobadas/`.
- Herramientas: `herramientas/espejo.sh`, `herramientas/prototipo/` (armar, envoltura, probar), scripts de arte y noche.
- Hooks: `.claude/hooks/no-main.sh`, `cargar-memoria.sh`, `respaldo-antes-de-compactar.sh`; configurados en `.claude/settings.json`.
- Respaldo automático de informes: `docs/respaldo-auto/<sesión>/`.
