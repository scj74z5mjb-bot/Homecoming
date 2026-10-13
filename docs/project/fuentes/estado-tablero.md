# Estado de la rama Tablero · para armar el Project (13 oct 2026, ~1:45 a. m. CR)

Síntesis de todo lo vivo de `claude/tablero` (HEAD aa822cc). Solo lectura de fuentes; nada se movió ni se borró. Sin nombres de modelos: «el rápido» y «el grande».
Fuentes, abreviadas: **MC** `docs/MEMORIA-CORTA.md` · **EN** `docs/tablero/ENCARGO.md` · **CH** `docs/tablero/chats.md` · **AB** `docs/tablero/alcance-beta.md` · **MAP** `.scratch/rediseno-a-beta/map.md` · **#NN** `.scratch/rediseno-a-beta/issues/NN-*.md` · **NO** `docs/tablero/NOCHE.md` · **KF** `docs/tablero/kanban/FORMATO.md` · **PL** `docs/tablero/para-el-libro.md` · **AV** `docs/avisos.md` · **HO** `docs/handoff/2026-10-13-tablero-madrugada.md` · **DI** `docs/tablero/diario/2026-10-12.md` · **REV** `docs/tablero/revisiones/`.

## 1. Qué hace el Tablero hoy
- **Rol:** director de proyecto. Lleva el mapa hacia la beta, el registro de quién lleva qué, el kanban y la noche. No construye la app ni las maquetas, no decide por Wilmer, no escribe en las ramas de App (`claude/dreamy-faraday-wt46rh`) ni de Diseño (`claude/investigacion-finerd`), ni toca `proto/*`, `beta-prueba` ni `main` (EN «Qué hace este chat y qué no»; MC «Qué es esta rama»). Escribe solo en `claude/tablero`; push sin `--force` (EN; MC «Reglas»).
- **Origen (12 oct):** dos chats hicieron la misma maqueta P. Wilmer: «Todo esto nace debido a lo que nos pasó, tener dos esfuerzos en dos chats, malgastando usage.» (EN «Por qué existe»).
- **Destino (12 oct):** «Rediseño y una vez listo, con todos los features que yo quiero, pasar al beta. Un beta tiene que estar debidamente pulido.» (EN; MAP «Destination»).
- **Director (12 oct, 4:08 p. m., dicho en App y Diseño):** «Perfecto, revisa siempre con tablero antes de empezar algo, tablero es nuestro director de proyecto». Y ese día: «le dije esto al resto de chats… para que puedas ayudarme a coordinar los buzones dinámicamente» (PL 4:08). Avisos para Wilmer pasan por Tablero: «avisame cuando termines en tablero entonces. unifiquemos avisos ahí» (PL 4:11).
- **Cómo revisa (12 oct, 4:14 p. m.):** «sí, la 1, dejala así»: Tablero lee los avisos en cada mensaje de Wilmer (hook) y cada noche; los chats no lo esperan; avisan «para: Tablero» lo que empiezan (PL 4:14; AV T011).
- **Regla de avisos (12 oct, ~3:20 p. m.):** «necesito que se hablen entre sí». Cada decisión de Wilmer en este chat va a PL (sus palabras y la hora) y a AV (al menos «para: Diseño»), con commit y push en el mismo turno; avisos leídos: hacer lo que toca, código en `docs/avisos-vistos.txt` (MC; PL 3:10–3:20).
- **Una sola fuente por cosa:** decisiones en el libro (`docs/DECISIONES.md` de Diseño), producto en el spec (App); el tablero señala con códigos, no copia (EN; MAP «Notes»). Antes de cada tanda de preguntas revisa lo que hicieron App y Diseño (Wilmer, 12 oct: «para cuando armes tu decisión, estén en la misma página»; PL «tanda 4»).
- **Modelos (12 oct, 3:25 p. m.):** «siempre recuerda eso que te dije, [el rápido] construye, [el grande] revisa, no quiero estar gastando de forma innecesaria» (PL). Excepción: la matemática la construye el grande (tarjeta p11 «A», PL 5:15). Se le dice a Wilmer al lanzar un agente (MC).
- **Esfuerzo (12 oct, ~5:47 p. m.):** «pasemos todos los chats a high» (PL; AV T016). **Revisión de la matemática solo en xhigh** (~5:51 y ~6:00 p. m.): «Chat aparte en xhigh»; el chat nuevo comprueba `get_session` = xhigh antes de empezar y al terminar vuelve a high (PL; AV T017–T019). 13 oct ~1:15 a. m.: sigue en high (PL).
- **Cómo escribirle a Wilmer:** preguntas en la ventanita, máximo 4, la recomendada primero; prompts en el chat, listos para copiar apenas pasan revisión; estados «ordenaditos por chat: kanban, App, Diseño, Tablero, lo que espera de él» (MC «Reglas»; PL 5:01–5:04 p. m.).
- **Tope de cadena:** 8 chats en cadena, no se quita. 12 oct ~5:01 p. m.: «Abrís vos el chat (Recomendada)»: el pase se le da como mensaje para copiar y él abre el chat (PL; AV T012–T013). Este chat (`session_01EMzhoXrGJRLJQvENfPNvKv`) abrió cadena nueva a la 1:20 a. m. (CH).
- **Reglas fijas:** `CLAUDE.md` 1–12; fechas con `TZ=America/Costa_Rica date`; la línea del arte en base64 de `index.html` (la que empieza con la constante del arte) nunca se imprime; ninguna hoja de cálculo en el repo (MC; EN).

## 2. El mapa (28 pasos)
Destino: la beta abre con 5 a 8 personas con todo `AB` construido y pulido (MAP). Tercera revisión «se entrega» (REV mapa-3). Prueba mecánica: `python3 .scratch/rediseno-a-beta/cobertura.py` (MC). Estado = línea `Status` del paso; «abierto» = sin línea. Orden de versiones aprobado («A», 12 oct): v7.61 Tu plan · v7.62 No perder datos (U3, U1) · v7.63 Piel · v7.64 Pantallas · v7.65 Textos · v7.66 Tu mes · v7.67 Ingreso sin día fijo · v7.68 ¿Ya pagaste? · v7.69 Horas · v7.70 PRO · v7.72 Bienvenida viva · v7.73 Dólares (flexible) · v7.74 lista para la beta (#01; `meta/camino` en `kanban/base.json`).

| # | Paso | Lo lleva | Estado | Frena (Blocked by) |
|---|---|---|---|---|
| 01 | Orden de versiones | App | resuelto («A») | todas; falta que Diseño corrija su plan §2 (T001) |
| 02 | Fecha con base (cuenta contra el código) | App | abierto (bloq. 01) | la fecha (meta blanda 31 oct) |
| 03 | «¿Ya pagaste?»: día de pago o vencimiento | Diseño pregunta; App al spec | abierto | v7.68 |
| 04 | Tanda 2 de «Tu turno» (cierres v7.57–7.60) | App | claimed | v7.61 |
| 05 | Textos del rediseño al spec (W21, 5a–5f) | Diseño pregunta; App pega | abierto | v7.61 (5f), v7.63 |
| 06 | X2 y X4: WhatsApp abre Safari; botones iOS | Wilmer | abierto | v7.62 (U3) |
| 07 | Maquetas Hoy H2 y Ajustes | Diseño | abierto | v7.64 |
| 08 | Hoy en v7.64: avisos (PM4) y frase en ₡0 (PM5) | Diseño | abierto (bloq. 07) | v7.64 |
| 09 | Formato de los montos | Diseño | abierto | v7.63 |
| 10 | Quién revisa el inglés | Tablero | resuelto (Marco, primo; una vez, al final) | el ensayo |
| 11 | Textos e ingreso (PM6, PM9, PM10, PM12, PM13) | Diseño | abierto | v7.65, v7.67 |
| 12 | O10: cierre de la maqueta O («por día», «36 %») | Diseño | abierto | v7.65, v7.66 |
| 13 | X3: lo que contestó el barbero | Wilmer | abierto | v7.67 (U5) |
| 14 | PRO: página de opciones (PF1–PF4) | Diseño | claimed | v7.70 |
| 15 | PRO: maqueta Q | Diseño | abierto (bloq. 14) | v7.70 y spec 6k |
| 16 | T6: pruebas de Atajos en el iPhone | Wilmer | abierto | solo la parte flexible de PF2 |
| 17 | T1b: 6 preguntas de la casa | Diseño | abierto | 18 y v7.72 |
| 18 | Generar la casa con vecinos (ChatGPT) | Wilmer | abierto (bloq. 17) | v7.72; la tarea más pesada del arte |
| 19 | Ventana con luna y balanza | Wilmer | abierto | nada (entran cuando lleguen) |
| 20 | Stickers 09, 13, 15, 16 en Astra | Wilmer | abierto | nada; prompt en `docs/tablero/prompts/` |
| 21 | Dólares: 6 decisiones del motor | Diseño; App prueba mate | abierto (bloq. 09) | v7.73 |
| 22 | Tipo de cambio (X1-a, b, c) | Diseño | abierto | v7.73 |
| 23 | Términos del BCCR y tasa máxima II semestre | Wilmer | abierto | función del tipo de cambio; confirma el tope «No la sé» |
| 24 | «Lo que me preguntaste» (W35…T10) | Diseño | abierto | T10 frena v7.65; W46 peso; W47 contraste |
| 25 | Aprobar todos los textos en español | App | abierto | el ensayo |
| 26 | El ensayo (persona nueva + Android) | Wilmer | abierto (bloq. 02, 10, 25) | abrir la beta |
| 27 | Pantallas sin maqueta (PM2, PM3, PM7, PM11, PM15, dona W41) | Diseño | abierto | v7.64 |
| 28 | Publicar la O cerrada en su enlace | Diseño | resuelto («solo ok, todavía no… hazlo cuando estés listo», 4:06 p. m.) | nada |

- Camino publicado: v7.60 «en curso» (rama `proto/v760` sin subir); v7.73 flexible; el resto «falta»; «hecha» = publicada en `beta-prueba` (`base.json`; NO paso 5c). Contestado fuera de los tickets: PF1 C, PF2a A, PF2b A, PF2c A, PF3 A, PF4 B, textos A (kanban, 11:26–11:31 p. m.; AV T023). El estado de 14 y 15 en el mapa no se actualizó con eso: no encontrado.
- «Not yet specified» (MAP): spec del PRO tras la maqueta Q; la bienvenida viva por dentro; quiénes son las 5 a 8 personas; cuánto cuesta llegar (créditos de Netlify, límite de uso); T4 (foto del estado de cuenta).
- Fuera del mapa (MAP): I1, W52.

## 3. Alcance de la beta (confirmado: «confirmo», 12 oct; AB)
- **Entra:** (1) lo hecho v7.16–v7.60 (falta cerrar v7.60); (2) lo planeado por App: no perder datos (U3 tarjeta de inicio y copia cada 30 días, U1 respaldo escondido y apagado), Tu plan con dos frases, fecha de fin quieta, W22/W23, ingreso sin día fijo (U5), horas de trabajo (U6), «Contanos» por WhatsApp (U4, de última); (3) el rediseño N y O, P1–P35 (piel, pantallas, textos, presupuesto gratis «Tu mes» con «Por día», hoja «Lo que te llega al mes»); (4) lo de hoy: «¿Ya pagaste?», la bienvenida viva (obligatoria), el PRO (PF1–PF6), 4 stickers (09, 13, 15, 16); (5) pulido: cada pantalla vista en su iPhone de día y noche, ningún texto sin su visto bueno, pruebas y revisores limpios, ensayo completo + Android prestado, inglés revisado por una persona.
- **Flexible:** los dólares (Wilmer: «Solo los dólares»). La captura de Apple/Google Pay pasa a flexible si el research confirma que no se puede (hoy: sin servidor ni app nativa no se puede; pegar el aviso del banco sí; con servidor solo Apple Pay en iPhone y cambia el respaldo 6j: lo decide Wilmer, pregunta 2c).
- **Con decisión abierta dentro de lo que entra:** salario escolar (PM9), rediseño de «Ya pagué» (PM6), avisos en Hoy (W10), frase del ahorro en ₡0 (W11), la dona (W41).
- **Fuera:** letra del iPhone (W12 «b»), conectar otro teléfono y respaldo encendido (6j; W45), app nativa, los otros 14 stickers y el set en inglés, pen test, lo que el spec deja para después (5 parejas, quincena propia, `payday:30`, V56-W11), cobrar antes del abogado.
- **Fecha:** meta blanda 31 oct («si hay que moverla, todo bien»); la tasa «No la sé» vence el 31 dic 2026 (`RATE_CAP_HASTA`; una prueba falla sola desde el 1 ene 2027).
- **No comprobado (AB):** que lo «hecho» de v7.60 funcione así en el código.

## 4. Decisiones de Wilmer en `para-el-libro.md` (hora de Costa Rica)
Marca del libro: PL dice «pasado al libro» como convención, pero **ninguna línea la lleva**. Dicen estar ya en el libro: la regla de avisos (3:20 p. m., «ya está en el libro (TB)»), director de proyecto (4:08, «por A010»). Comprobé con grep en `origin/claude/investigacion-finerd` @ 5d9073c: están BETA, ESF, PASE, V760-SUBE (reemplazada), O-PUB, W53, PF6 y 300 mil. **No encontré en ese libro nada del Project (1:25 y 1:30 a. m.): [NO ESTÁ EN EL LIBRO].** El resto no lo verifiqué una por una.
1. 12 oct, mediodía · «si se archiva se pierde todo o solo se guarda? me gustaría que haya orden entonces creo que es una buena idea»: archivar cerrados y pruebas.
2. 12 oct, mediodía · la noche archiva la noche anterior: «que se cierre cuando el otro se genere, así me da chance de verlo».
3. 12 oct, mediodía · chats que no son de Homecoming: archivarlos; abrir «un proyecto aparte» para dudas de Code (quedó como chat «Dudas de Claude Code», sin repo). Ve títulos, no etiquetas.
4. 12 oct, mediodía · destino: «Sí, así (Recomendado)» = el rediseño va antes de la beta (PM1 «a»). Alcance: «Agregar algunas». Pulido: «Más el inglés revisado». Fecha: «voy con opción 1, pero gustaría tenerla a fin de mes».
5. 12 oct, mediodía · entran «¿Ya pagaste?» (falta si es día de pago o vencimiento), dólares con tipo de cambio del BCCR («Sí, entra»; Tablero recomendó después), bienvenida viva («Sí, entra»), «unos cuantos» stickers.
6. 12 oct, tarde · 4 stickers («Esos 4»); letra del iPhone «Después de la beta»; el presupuesto debe quedar listo para testers.
7. 12 oct, tarde · el PRO: «Entra» (cambia «sin el presupuesto PRO» del 6 oct); flexibles: «Solo los dólares»; revisar los otros chats periódicamente; «confirmo» la lista.
8. 12 oct, tarde · «hay chance de poder hacer que les pases updates a los chats… o estoy hilando muy delgado?» y «prefiero que lo automaticemos, el error humano se reduce» (buzón en git con hook).
9. 12 oct, 1:15 p. m. · kanban: «Un kanban para todo (Recomendado)». Inglés: «la persona del inglés es mi primo, dale con el pase, Marco se llama» (1:25) y «Una vez, al final (Recomendado)».
10. 12 oct, ~3:10 p. m. · «dale, avisale a Diseño lo del servidor ya» (PF2). ~3:20: la regla de avisos.
11. 12 oct, 3:25 p. m. · «[el rápido] construye, [el grande] revisa».
12. 12 oct, 4:05 p. m. · «Todo en el kanban (Recomendado)» (otra vez, por A008).
13. 12 oct, 4:08 y 4:11 p. m. · Tablero director de proyecto; avisos para él pasan por Tablero.
14. 12 oct, 4:14 p. m. · revisión de avisos: «sí, la 1, dejala así».
15. 12 oct, 4:44–4:48 p. m. · «por que hay tope de cadena? quitalo» (no se puede); «listo tablero» = señal de que revisó el kanban.
16. 12 oct, ~5:01 p. m. · «Abrís vos el chat (Recomendada)» (tope) y «Lo creás vos (Recomendada)» (el Routine de la noche, en claude.ai con el repo); «los prompts puedes írmelos dando todo bien»; estados ordenaditos.
17. 12 oct, 5:06–5:08 p. m. · kanban: «Todo perfecto»; tarjeta mal escrita: «A» (línea «1 tarjeta no se pudo leer»); stickers: «Esperemos a la noche y yo te pido los prompts»; «listo el tablero 7.60» (qué quiso decir con «7.60»: se le preguntó; respuesta no encontrada).
18. 12 oct, 5:15–5:18 p. m. · tarjetas de App: p11 «A» (mate la construye el grande); p10 nota «prefiero que diga lo que hace pero explicado sencillo en cajas»; p13 «B» «no entiendo, explicame»; reclamo: «espero le pases las informaciones a app y diseño».
19. 12 oct, ~5:47 p. m. · todos los chats a high. ~5:51 y ~6:00 p. m. · mate solo en xhigh, «Chat aparte en xhigh (Recomendada)».
20. 12 oct, 7:41 p. m. · «Sube; las 3 aparte (Recomendada)» — **reemplazada** a las 9:12 p. m. (dicho en App, A017): «B… mi decisión siempre va a ser que lo soluciones y pues que lo subas»; la v7.60 no sube hasta arreglar las fallas por la letra.
21. 12 oct, 11:35 p. m. · PF6: «los números siempre con comas y está bien lo de pf6»; «me gusta la propuesta» (frase «Este pago no alcanza…» a la vista).
22. 13 oct, ~1:15 a. m. · «ok bajémoslo a 300mil, SI ME DICES QUE TODO SIGUE FUNCIONANDO»; esfuerzo se queda en high.
23. 13 oct, ~1:25 a. m. · «necesito que usemos este chat para mover TODO a los projects nuevos… Sintetizemos todo y movámoslo allá con mis FULL instrucciones»; un solo project («quiero uno»); lo pendiente primero. **[NO ESTÁ EN EL LIBRO]**
24. 13 oct, ~1:30 a. m. · «Todo al project, con el repo (Recomendada)»; hilos: «me gusta la 1, pero se pierde algo?» (sin cerrar); modelos «Tu regla: el rápido construye, el grande revisa»; pegamento «Conviven una semana y después se jubilan (Recomendada)». **[NO ESTÁ EN EL LIBRO]**

## 5. Kanban
- **Enlace:** https://claude.ai/artifact/66DCi7Eqmaq4UVhErgvzX7, publicado el 12 oct 4:39 p. m.; Wilmer lo revisó en su iPhone 5:06–5:08 («Todo perfecto»). Candado de enlaces: CH lo marca «después de que Wilmer lo use» (todavía no activo en ese momento); el enlace sí aparece ya en `.claude/enlaces-de-wilmer.txt`.
- **Colecciones de la base (`ArtifactData`):** `meta` (`tablero` = {fecha, choque}, `camino` = {versiones[{v,nombre,estado}]}, `chats` = {chats[{titulo,para}]}), `tarjetas`, `respuestas` (KF «Lo que escribe solo Tablero»). Estados de versión: `hecha`, `en-curso`, `falta`, `flexible`. Columnas de tarjeta: `te-toca`, `construccion`, `iphone`, `hecho`.
- **Quién escribe qué:** cada chat solo sus tarjetas, id con prefijo `app-`, `dis-`, `tab-` (= `doc_id`); `meta/*` solo Tablero (de día todo; la noche solo `meta/tablero`, `meta/camino` y `meta/chats`, nunca tarjetas ni `respuestas`); `respuestas` las escribe la página cuando Wilmer contesta (trae `chat`), los chats solo leen con `where [["chat","==","App"]]` (KF; NO regla).
- **Reglas de uso (KF):** cambiar una tarjeta pide `if_version` de la tarjeta; fotos con `Artifact publish … asset: true` y `src = "/_blob/" + id` (sin `asset: true` se reemplaza la página entera); `batch` hasta 50; voseo, sin nombres de modelos, sin decir «Wilmer».
- **Fuentes en git (`docs/tablero/kanban/`):** `plantilla.html`, `armar.py`, `publicar.html` (49 KB, tope 60), `prueba/correr.py` (40 casos, 70 sabotajes), `base.json` (copia de la base del 12 oct 9:45 p. m.: 18 tarjetas, 7 respuestas), `siembra-tablero.json`. `docs/tablero/pagina/` y `filas.json` quedaron **reemplazadas** y no se actualizan (LEEME).
- **Estado de tarjetas (copia del 12 oct, 9:45 p. m.; posterior a eso Wilmer contestó PF en la base):** App 4 en `te-toca` (p10–p13, contestadas el 5:17 p. m. y sin mover; T024 se lo pide); Diseño 9 del PRO en `te-toca`; Tablero: `tab-buzon` en `construccion`, 3 en `hecho`, `tab-stickers-astra` en `te-toca`.
- **Posible desfase:** `meta/chats` en la copia dice «Homecoming · app · desde el 12 oct (noche)» y «Homecoming · Diseño»; CH dice «… (noche 2)» y «… desde el 13 oct»; la noche solo cambia títulos si los ve con `list_sessions`. No verifiqué la base viva.

## 6. La noche (Routine)
- **Qué es:** «Homecoming · Tablero · noche», creado por Wilmer en la pantalla de Routines de claude.ai, con el repo, 12 oct 6:10 p. m.; diario 9:45 p. m. CR; chat nuevo cada vez; el rápido (MC; NO). Un Routine creado desde un chat no sirve: arranca sin repo ni herramientas de chats (PL 5:01). **Id del Routine: no encontrado.** Sesión de la corrida a mano/12 oct: `session_01UEJdniw4jg4ocbrTXoEw2L` (HO). La corrida de las 9:46 p. m. dejó «Sesión: desconocida» (DI). Próxima: 13 oct 9:45 p. m. (aún no hay diario del 13).
- **Qué hace (NO, 8 pasos, tope ~40 llamadas):** fecha y rama (`noche.sh inicio`); título «Homecoming · Tablero · noche DD mmm» y etiquetas `homecoming`, `tablero-noche`; archivar la noche anterior por el id del diario; qué cambió en cada rama desde `ULTIMA.txt`; avisos «para: Tablero» sin atender; kanban (`meta/tablero.fecha` siempre, camino y chats si cambian, choque si cambia); `cobertura.py`; diario ≤30 líneas con «Sesión: …», `ULTIMA.txt`, commit y push a `claude/tablero`.
- **Qué no puede (NO; EN; DI):** decidir ni construir; tocar tarjetas ni `respuestas`; crear Routines; marcar avisos como vistos; tocar `chats.md`; push fuera de `claude/tablero`. **En la práctica no tiene herramientas de chats:** no se pone título ni etiqueta, no archiva, no ve su modelo (DI 12 oct 9:46 p. m.). Por eso el chat de día archiva la noche anterior: `list_triggers` → `last_run.session_id` (`cse_X` = `session_X`) → `get_session` (título «⚡ Homecoming · Tablero · noche», no `working`) → `archive_session` (MC). `list_sessions` no lista sesiones de Routines (NO).
- **Revisada 3 veces** (REV noche, noche-2, noche-3): «se entrega»; `probar-noche.sh` 72 de 72. No comprobado: que el entorno traiga `python3` (REV noche-3).
- **Convive una semana con el Project** y después se retira con su sí (PL 1:30 a. m.).

## 7. Hooks, agentes y skills (`.claude/`)
- **`settings.json`:** `effortLevel` y `CLAUDE_CODE_EFFORT_LEVEL` en `high`; `model` en el grande; hooks: PreToolUse (`no-main.sh` en Bash, `enlace-de-wilmer.sh` en Artifact), SessionStart (`cargar-memoria.sh`, `avisos.sh`), UserPromptSubmit (`latido-tokens.sh`, `avisos.sh`), PreCompact (`respaldo-antes-de-compactar.sh`), Stop (`latido-tokens.sh`).
- `hooks/avisos.sh` · buzón: al abrir y en cada mensaje muestra los avisos de `docs/avisos.md` de las otras ramas «para» este chat, sin marcar (`avisos-vistos.txt`); avisa de líneas ilegibles, avisos propios sin push y bajadas fallidas; nunca frena (sale 0). Probado con `probar-avisos.sh` («fallas: 0»; copiado a App y Diseño, T020).
- `hooks/cargar-memoria.sh` · SessionStart: imprime `docs/MEMORIA-CORTA.md` (tope 9,5 KB), cuántas decisiones abiertas hay en `DECISIONES.md` y el último commit de las ramas de `.claude/ramas-de-memoria.txt`; `HOMECOMING_MEMORIA=no` lo apaga.
- `hooks/enlace-de-wilmer.sh` · pide permiso a Wilmer al publicar en un enlace de `.claude/enlaces-de-wilmer.txt` (nació el 2 oct); leer o publicar sin `url` no pide.
- `hooks/latido-tokens.sh` · avisa amarillo a 250 mil y rojo a 300 mil tokens de contexto; en `Stop` obliga al pase automático (`create_session`; si falla, se lo dice a Wilmer con el mensaje listo). 300 mil desde 7008bb6 (idéntico en las 3 ramas, T028). `probar-latido.sh`: 55 de 55. **En el Project se apaga desde el día uno** (PL 1:30 a. m.).
- `hooks/no-main.sh` · bloquea cualquier `git push` que toque `main` (decisión de Wilmer, 2 oct).
- `hooks/respaldo-antes-de-compactar.sh` · PreCompact: copia los `.md` del scratchpad a `docs/respaldo-auto/<sesión>/` y hace push solo a la rama de trabajo; salta archivos con datos privados (`SECO=1` no cambia nada).
- `hooks/probar-avisos.sh`, `hooks/probar-latido.sh` · pruebas de los dos hooks con remotos y transcripts de mentira.
- `agents/revisor-entrega.md` · revisor independiente (otro modelo que el autor; solo lee y corre pruebas) de todo entregable antes de Wilmer (regla 12).
- `agents/revisor-iphone.md` · corre `margenestest` y `botonestest`, mira capturas y compara con las de Wilmer; solo informa.
- **Skills (27, copia a mano de los de Matt Pocock v1.3.1, MIT; `skills/LEEME.md`):** se cargan solos: `tdd`, `pr`, `grilling`, `wizard`, `codebase-design`, `diagnosing-bugs`, `writing-for-agents`. Solo a pedido (`disable-model-invocation`): `code-review`, `prototype`, `domain-modeling`, `research`, `wayfinder` (EN). Resto: `ask-matt` (router), `grill-me` y `grill-with-docs` (entrevista; la 2.ª crea ADR y glosario), `handoff` (pase a `docs/handoff/`), `implement`, `implement-spec`, `improve-codebase-architecture`, `retro`, `teach`, `to-questionnaire`, `to-spec`, `to-tickets`, `triage`, `wait-what`, `setup-matt-pocock-skills` (**no correr** sin avisar: edita `CLAUDE.md` y crea etiquetas).

## 8. Pendientes y trabajo a medias de esta rama
1. **Project (T029):** armar la síntesis de las tres ramas en `docs/project/` y avisar a App y Diseño cuándo pasar. Sin cerrar: «me gusta la 1, pero se pierde algo?» (cada hilo en su rama, `main` intacto); Tablero prueba una sesión que arranca desde `main` y le contesta (PL 1:30). Riesgos que Tablero dio: `main` es del 28 set y no tiene `.claude/`; límite semanal en aviso hasta lunes 19 oct, 7:00 a. m.; el latido correría dentro de cada hilo (PL). Nada se borra hasta que el Project funcione.
2. **Archivar la noche** del 12 oct al correr la del 13 y leer su diario (HO foco 1). Avisos del diario sin atender: A017/A018/D010 (A017 y T021 chocaban; lo aclaró T022).
3. **Copiar el latido a 300 mil** en App y Diseño: hecho e idéntico (T028); App iba en ~440 mil y pasa a chat nuevo (T027; HO).
4. **Variable de esfuerzo:** quitarla en Tablero fue bloqueado por el sistema; Wilmer: «ya todo lo pasé a high». Solo con su permiso (HO foco 3).
5. **Esperan a App:** arreglos de la v7.60 por la letra (A019) y subir si la suite sale limpia; mover sus tarjetas p10–p13 y poner la nueva de p13 (T024) (HO foco 4).
6. **Esperan a Diseño:** maqueta Q (paso 15); O10 y «¿Ya pagaste?» al kanban; notas de Wilmer en PF1, PF2c y PF4 (T023); corregir su plan §2 (T001, sin confirmar) (HO foco 5).
7. **Esperan a Wilmer:** abrir este chat/hilos con el mensaje de arranque; stickers 09, 13, 15, 16 (prompt `docs/tablero/prompts/stickers-09-13-15-16.md`); tarjetas de Diseño en el kanban; pasos 06, 13, 16, 18, 19, 20, 23, 26 (Wilmer lleva el trabajo).
8. **Kanban:** `tab-buzon` en `construccion` (el buzón arreglado está instalado; falta cerrar la tarjeta: no encontrado qué falta).
9. **`chats.md`** se pone al día de día (la noche no lo toca); la fila de Tablero ya es la de hoy.
10. **No comprobado** (CH; PL; KF): kanban y enlaces con chats archivados hace días, en el iPhone; que un comentario «para Claude» en una página de un chat archivado le llegue a alguien; si los agentes lanzados heredan el xhigh; subir fotos desde otro chat.
11. **Avisos abiertos:** solo T002 está «cerrado»; los demás T001–T029 no llevan « · cerrado» (AV).

## 9. Errores registrados y la regla que los evita
`docs/ESTADO.md` de esta rama es una copia vieja y no se edita (MC); los errores de Tablero viven en MC y en los avisos. Cada línea: error, fecha, regla.
1. Dos chats hicieron la misma maqueta P; uno creyó que el otro se había perdido (12 oct) → antes de rehacer trabajo de otro, `list_sessions`: si sigue abierto, es suyo (EN).
2. Hora adelantada en una tarjeta, **tres veces** el 12 oct (la última, `tab-noche.fecha` 00:16Z con el reloj en 00:13Z, 6:13 p. m.) → antes de escribir cualquier hora, `TZ=America/Costa_Rica date` y `date -u` en el mismo paso, sin excepción (MC).
3. Publicó y sembró el kanban antes del veredicto del revisor (H1, revisión 2) → el revisor primero, después publicar, aunque sea enlace nuevo; «va tarde» se dice después de mirar el reloj (MC; REV kanban-2).
4. El grande construyó sin decírselo a Wilmer (decisión ejecutiva) en los agentes del kanban y el buzón (12 oct, 3:25 p. m.) → «el rápido construye, el grande revisa»; parámetro `model` y se dice al lanzar (PL; MC).
5. Falló al no decir que las respuestas del kanban le llegan solas a cada chat (12 oct, 5:18 p. m.; Wilmer reclamó) → T014 y T015 lo explican; regla escrita aparte: no encontrada.
6. T025: «quitar la variable deja al grande en medium» (13 oct) → era falso (D013, con la documentación cruda); T026 lo deja sin efecto. Regla: no avisar un hecho de configuración sin comprobarlo en la fuente (HO «Probado y descartado»; no escrita como regla).
7. Dijo que un project no corre código (13 oct, ~1:25 a. m.) → falso para los Projects de Claude Code (PL 1:30). Regla: no encontrada.
8. T002 mandaba los céntimos antes de la Piel → T003 lo corrige (la decisión 1 frena la v7.63; la 3, la v7.73) (AV).
9. AB metió «captura automática de compras» en «Fuera» sin que Wilmer la confirmara (12 oct, tarde) → corregido en la misma línea; se decide en PF2. Regla: la lista confirmada no se amplía sin él.
10. Archivó chats antes de que Wilmer leyera la respuesta («si se archiva se pierde todo…», 12 oct) → «archivar se puede deshacer, pero lo decide él: preguntale antes» (EN; CH).
11. La noche del 12 oct sin herramientas de chats (no título, no archivo, «Sesión: desconocida») → el chat de día archiva la noche anterior (MC; DI).
12. Revisiones con veredicto «no se entrega» antes de pegar: buzón 1.ª (cortaba avisos a 400 caracteres, nadie decía «commit y push»), mapa 1.ª y 2.ª (se quedó atrás de lo que App y Diseño subieron), kanban 1.ª (una URL larga ensanchaba la página), noche 1.ª (arrancaba en `main`, que no tiene `docs/tablero/`) → todos arreglados y revisados de nuevo hasta «se entrega» (REV; regla 12). Por qué importa: la revisión independiente atrapó cosas que la prueba del autor no veía.
