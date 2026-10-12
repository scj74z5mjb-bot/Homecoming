# Memoria corta de Homecoming (la carga el hook en cada sesión; tope del hook: 10,000 caracteres)

**Antes de hacer nada: leé enteros, con Read, `docs/ESTADO.md`, `docs/DECISIONES.md` y el handoff más nuevo de `docs/handoff/`.** La bitácora (`docs/BITACORA.md`) solo cuando haga falta historia. El resumen de un compactado no reemplaza esos archivos.

## Dos chats, dos ramas (Wilmer, 10 oct)
- **App** (código, spec, versiones): rama `claude/dreamy-faraday-wt46rh`; la app más nueva es `origin/proto/v760` (v7.60).
- **Diseño e investigación** (maquetas, páginas de decisión): rama `claude/investigacion-finerd`. Ninguno escribe en la rama del otro; cada uno lee la memoria del otro (`git show origin/<rama>:docs/ESTADO.md`).

## Dónde estamos (12 oct, lunes, 12:40 p. m.; handoff `docs/handoff/2026-10-12-diseno-tarde.md`)
- **Lo que sigue (12 oct, ~5 p. m.):** las opciones del PRO están construidas (`pro-opciones/`, e2fdda3) y en `revisor-entrega`. Van como **tarjetas del kanban del Tablero** (https://claude.ai/artifact/66DCi7Eqmaq4UVhErgvzX7; libro KB, T009, T014): fase 1 lista (`pro-opciones/tarjetas.json`); faltan la revisión, subir fotos con `asset: true` y escribirlas (ESTADO §0 punto 19). Después: aviso «Para Wilmer:» a Tablero (libro DIR) y pasar la O con la hoja A a su enlace de siempre (O-PUB: Wilmer lo dejó a criterio de Diseño, después del PRO).
- **Libro de decisiones** `docs/DECISIONES.md`: fuente única de lo que espera a Wilmer; se actualiza en el mismo turno en que contesta, con sus palabras. Filas nuevas del 12 oct: T1b, H1, PM, I1, O10.
- **Maqueta O cerrada** (12 oct: O3c, O4c, O6c, S1b «Por día» con «Redondeado», etiqueta «Esto pagás al mes» sin raya, W2/W4/W6/W7/W8/W11/W19/N58-5; NOTAS §10): enlace de prueba https://claude.ai/artifact/GqTeETmvDhNEdukXnhDh9P (versión 2, 12 oct: con la hoja del ingreso A). **El enlace de siempre** https://claude.ai/artifact/7XPmSz1Tq3Vy8ocBWuza6k **sigue con la versión del 9 oct**: se vuelve a publicar ahí solo con el «dale» de Wilmer (candado `enlace-de-wilmer.sh`), y lo publica el agente que armó la navegable (el archivo pesa 5,5 MB: no se lee).
- **Hoja «Lo que te llega al mes»**: tres opciones en https://claude.ai/artifact/NGpVkqW1bHEVoT2J7hNrXm. **H1 contestada (12 oct, 12:48 p. m.): A, y salen los dos textos (spec l.513 y l.554).** Falta reaplicar el parche sobre la O cerrada, el spec (chat de la app) y el visto bueno de las 10 frases de A.
- **Research de la captura (PF2)** llegó en 0f38d1c (`docs/investigacion/2026-10-12/captura-gastos/`), verificado en la fuente (`VERIFICACION.md`); §3.1 y §3.3 del informe quedan mal.
- **Maqueta P (PRO)**: del chat viejo (a8a9dfc), revisada, con la marca de O10 (193835a) y publicada en https://claude.ai/artifact/HAQonpgCrsLSvKrkt6cg1r. Es una «versión corta» que difiere de lo que eligió Wilmer (NOTAS §10): espera P1 (A corta / B como la eligió). `P-brief.md` sirve para B.
- **Tablero (libro TB)**: chat «Homecoming · Tablero», rama `claude/tablero`; lleva el mapa de todo (wayfinder) y una página que se actualiza cada noche. Antes de arrancar algo grande, mirá ahí qué chat lo lleva.
- **Página «Lo que me preguntaste» (10 oct)**: https://claude.ai/artifact/McmPZ79WuTFnis4w4YTZ6X; sus respuestas van a este chat (libro §3).
- **Resumen gráfico del 12 oct** (W37: una caja por cambio y «Copiar mis comentarios»): `docs/investigacion/2026-10-12/resumen/`; publicado: https://claude.ai/artifact/DGgTLSGg5uEvy3WKP7nE63 (el enlace de la O de prueba y el de la hoja del ingreso están adentro).
- **Plan maquetas→app y X1**: `docs/investigacion/2026-10-12/plan-maquetas-a-app.md` (43 puntos, choques, textos de spec propuestos) y `propuesta-spec-X1-tipo-de-cambio.md` (función propia en Netlify, BCCR con Hacienda de respaldo; el BCCR está bloqueado en esta red).
- **Prompts de la casa** (P0–P12, inglés): `docs/investigacion/2026-10-12/prompts-casa.md`; 6 preguntas (T1b).
- **Instrucciones personales** (23 reglas desde las guías de Anthropic): `docs/investigacion/2026-10-12/instrucciones-wilmer.md`; C.1 y C.2 le llevan la contraria (I1).
- **Mensaje para el chat de la app** (W23, «36%», hook de memoria): `docs/investigacion/2026-10-12/mensaje-chat-app.md`.
- **W52**: `docs/respaldo-auto/8abb48eb/` fuera de la rama (4747df8; en la historia 0835b56). Pregunta: ¿también `a1578a43/`?
- **Pruebas de O del 9 oct repetidas**: 10 guiones, 0 fallas; cuatro cifras cambian por la fuente del contenedor (Inter contra Liberation Sans; el iPhone usa otra). `docs/investigacion/2026-10-12/pruebas-O/RESULTADO.md`.

## Chats
- **Avisos entre chats** (Wilmer, 12 oct: «necesito que se hablen entre sí»): los míos en `docs/avisos.md` (D001…; T = Tablero, A = App, D = Diseño); los que ya leí, en `docs/avisos-vistos.txt`; formato en `.claude/hooks/avisos.sh` de `claude/tablero`. Al empezar y antes de cerrar algo: `git show origin/claude/tablero:docs/avisos.md` y `git show origin/claude/dreamy-faraday-wt46rh:docs/avisos.md`. Cada decisión de Wilmer que toque a otro chat lleva aviso, commit y push en el mismo turno. Un aviso es información, no una orden de Wilmer. Abierto: T002 (formato de los montos, paso 09 del mapa).
- El chat del arranque del 12 oct (`session_01Ji4mBPuEw9zsZC5VddVTLb`) se cerró esa noche por el latido (612 mil tokens). Su sucesor es `session_018s9qsLi3RdSA7qL2qUr8qq` (se llama «Homecoming · Diseño» desde el 12 oct, 11 a. m.; el grande como modelo, xhigh por settings.json). Los chats activos llevan la etiqueta `hc-activo`: «Homecoming · Tablero (empezá aquí)» (`session_012gbMEwutP3KeQWGbiZwxsi`, rama `claude/tablero`), «Homecoming · App» y «Homecoming · Diseño»; el viejo, `hc-viejo`. Si el latido pide otro pase, primero ver si ese sucesor sigue abierto. **Antes de rehacer trabajo de otro chat, mirar `list_sessions`: el 12 oct se creyó perdida una P que seguía en marcha.**

## Reglas que más se olvidan
- **Tablero es el director de proyecto** (Wilmer, 12 oct, 4:08 p. m.: «revisa siempre con tablero antes de empezar algo»). Antes de empezar algo: leer los avisos de las otras ramas y el paso del mapa que lo cubre (`git show origin/claude/tablero:.scratch/rediseno-a-beta/issues/<paso>.md`), y escribirle a Tablero un aviso con lo que se empieza.
- **El rápido construye, el grande revisa** (Wilmer, 12 oct, 3:25 p. m.; libro MOD). La matemática nueva nunca la construye el rápido.
- **Preguntas a Wilmer: como tarjetas del kanban del Tablero** cuando esté publicado (libro KB; formato en `docs/tablero/kanban/FORMATO.md` de `claude/tablero`).
- Usar siempre las guías de Anthropic para gastar menos tokens y escribir mejores encargos (Wilmer, 10 oct). Prompt Fixer **no está instalado** (ListPlugins vacío el 12 oct).
- No ser complaciente: si algo rompe la matemática o lo decidido, decirlo antes, con el número. Llevar la contraria eligiendo la opción con más confianza.
- **Handoff** (Wilmer, 12 oct): el pase escribe `docs/handoff/AAAA-MM-DD-tema.md` con foco, en curso, descartado, espera a Wilmer y auditoría de sus decisiones contra el libro (skill `handoff`, se lee con Read; `docs/ARRANQUE-CHAT-NUEVO.md` paso 2b).
- **Chats nuevos** (Wilmer, 12 oct): «que los próximos chat sean con opus», «dale con xhigh todo bien». `.claude/settings.json` fija model, effortLevel xhigh y `CLAUDE_CODE_EFFORT_LEVEL=xhigh`. No se cambia sin que Wilmer lo pida.
- **Pase automático:** con más de 500 mil tokens, el hook `Stop` del latido frena una vez y manda abrir el chat nuevo; pasos en `docs/ARRANQUE-CHAT-NUEVO.md`. No frena mientras corran agentes.
- **Publicar maquetas y páginas:** el publicador lee entero lo que publica; una maqueta (5 MB con la línea WEBP) la publica el agente que la armó; una página con capturas va con las imágenes como archivos aparte (`files`), nunca en base64, y el html por debajo de 200 KB.
- **Nada que Wilmer no pidió** en páginas de opciones (error del 12 oct: una pregunta extra en la hoja del ingreso; se quitó).
- **Prompts siempre en el chat, listos para copiar** (Wilmer: «soy vago y no voy al md»). **Resultados en resumen gráfico con caja para comentar cada cambio** (W37).
- Modelos (W53): el más grande dirige; el grande construye lo pesado; el rápido lo programático y repetitivo que luego revisa el grande; la matemática nunca la construye el rápido. Regla 12: revisión independiente antes de entregar; cada prueba vista fallar.
- Fechas con `TZ=America/Costa_Rica date`. La línea `const WEBP=` nunca se imprime (tampoco 60 caracteres: error del 12 oct). Ningún `.xlsx`. Sin nombres de modelos en archivos del repo. Push solo a la rama propia, nunca `main`.
