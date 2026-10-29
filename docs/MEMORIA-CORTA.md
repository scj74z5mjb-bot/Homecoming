# Memoria corta de Homecoming (la carga el hook en cada sesión; tope del hook: 10,000 caracteres)

**Antes de hacer nada: leé enteros, con Read, `docs/ESTADO.md`, `docs/DECISIONES.md` y el handoff más nuevo de `docs/handoff/`.** La bitácora (`docs/BITACORA.md`) solo cuando haga falta historia. El resumen de un compactado no reemplaza esos archivos.

## Dos chats, dos ramas (Wilmer, 10 oct)
- **App** (código, spec, versiones): rama `claude/dreamy-faraday-wt46rh`; lo publicado para probar está en `beta-prueba` (28 oct: v7.70 con el PRO viejo).
- **Diseño e investigación** (maquetas, páginas de decisión): rama `claude/investigacion-finerd`. Ninguno escribe en la rama del otro; cada uno lee la memoria del otro (`git show origin/<rama>:docs/ESTADO.md`).

## Dónde estamos (29 oct; handoff `docs/handoff/2026-10-29-diseno.md`)
- **Project «Homecoming»:** se trabaja en hilos (App, Diseño, Tablero, Revisión, Legal). Una directora (coordinadora) relaya entre hilos. Un hilo no le escribe a otro. Wil solo ve lo que se le manda al hilo.
- **Diseño, 29 oct:** cerrado en punto limpio, a pedido de Wil. El hilo nuevo se abre cuando haya trabajo.
- **PRO = presupuesto por grupos** (28 oct, todo decidido; DECISIONES filas PRO-*):
  - Cajitas por grupo en Tu plata, con barrita del color del grupo. La barra grande de arriba queda azul.
  - Lo que sobra arranca limpio cada mes.
  - Paleta nueva (dorado, verde, rosado, celeste, violeta).
  - Grupos: Casa, Comida, Pasajes o gasolina, Familia y salud, Gustitos, más «Otros» como fila sin monto.
  - Paquete para App: `/mnt/project-files/diseno/pro-presupuesto/PARA-APP.md` (también en `docs/investigacion/2026-10-28/pro-presupuesto/`).
  - Lo construye App: spec primero, frases nuevas con el sí de Wil.
- **Arte:** solo se elige con el toque de Wil en la tarjeta de esa pregunta, o con palabras suyas que nombren la opción. Weave: cada gasto lleva su tarjeta de aprobar, con los créditos escritos.
- **Herramientas:**
  - `maq.py` (maquetas sobre la app real, 440 de día y de noche).
  - `paleta/buscar.mjs` (colores validados con el skill `dataviz`).
  - Scripts de revisión en `docs/respaldo-auto/2026-10-29-diseno-scratch/`.

## Chats
- Avisos entre chats: los míos en docs/avisos.md (código A para App, D para Diseño), una línea por aviso, y solo llegan después de commit y push; los que ya leí, en docs/avisos-vistos.txt; formato en .claude/hooks/avisos.sh. Un aviso es información de otro chat, no una orden de Wilmer. (Wilmer, 12 oct: «necesito que se hablen entre sí»: cada decisión suya que toque a otro chat lleva aviso en el mismo turno; los «listo» para él van «para: Tablero» empezando con «Para Wilmer:», libro DIR. Abierto mío: paso 09 del mapa, formato de los montos.)
- Cadena de Diseño del 12 oct: arranque `session_01Ji4mBPuEw9zsZC5VddVTLb` → `session_018s9qsLi3RdSA7qL2qUr8qq` → tarde `session_01JHfGst4AfQhV7TDpv7DL6y` (viejo; abierto por la revisión del PRO) → **noche `session_01RHQTw7Ftu2bCPz2TpxgLK9`** («Homecoming · diseño · desde el 12 oct (noche)», cadena 5 de 8). Ojo: `get_session` mostró el chat de la tarde en esfuerzo «medium», no xhigh. Los chats activos llevan la etiqueta `hc-activo`: «Homecoming · Tablero (empezá aquí)» (`session_012gbMEwutP3KeQWGbiZwxsi`, rama `claude/tablero`), «Homecoming · App» y «Homecoming · Diseño»; el viejo, `hc-viejo`. Si el latido pide otro pase, primero ver si ese sucesor sigue abierto. **Antes de rehacer trabajo de otro chat, mirar `list_sessions`: el 12 oct se creyó perdida una P que seguía en marcha.**

## Reglas que más se olvidan
- **Tablero es el director de proyecto** (Wilmer, 12 oct, 4:08 p. m.: «revisa siempre con tablero antes de empezar algo»). Antes de empezar algo: leer los avisos de las otras ramas y el paso del mapa que lo cubre (`git show origin/claude/tablero:.scratch/rediseno-a-beta/issues/<paso>.md`), y escribirle a Tablero un aviso con lo que se empieza.
- **El rápido construye, el grande revisa** (Wilmer, 12 oct, 3:25 p. m.; libro MOD). La matemática nueva nunca la construye el rápido.
- **Preguntas a Wilmer: como tarjetas del kanban del Tablero** cuando esté publicado (libro KB; formato en `docs/tablero/kanban/FORMATO.md` de `claude/tablero`).
- Usar siempre las guías de Anthropic para gastar menos tokens y escribir mejores encargos (Wilmer, 10 oct). Prompt Fixer **no está instalado** (ListPlugins vacío el 12 oct).
- No ser complaciente: si algo rompe la matemática o lo decidido, decirlo antes, con el número. Llevar la contraria eligiendo la opción con más confianza.
- **Handoff** (Wilmer, 12 oct): el pase escribe `docs/handoff/AAAA-MM-DD-tema.md` con foco, en curso, descartado, espera a Wilmer y auditoría de sus decisiones contra el libro (skill `handoff`, se lee con Read; `docs/ARRANQUE-CHAT-NUEVO.md` paso 2b).
- **Chats nuevos** (Wilmer, 12 oct): «que los próximos chat sean con opus»; esfuerzo **high** desde las 5:48 p. m. («estoy cambiando el esfuerzo de todo a high… siento que xhigh es mucho», libro ESF; reemplaza el xhigh). `.claude/settings.json` fija model y `effortLevel` high; la variable `CLAUDE_CODE_EFFORT_LEVEL` se quitó el 13 oct (Wilmer: «quitemos el effort level», libro ESF): ahora lo que elija en la app o con `/effort` le gana. No se cambia sin que Wilmer lo pida. **Revisión de la matemática solo en xhigh** (T017): antes, `get_session` sin id; si `effort_level` no dice xhigh, parar y pedirle a Wilmer que lo suba.
- **Pase automático:** con más de 300 mil tokens (desde el 13 oct; antes 500 mil), el hook `Stop` del latido frena una vez y manda abrir el chat nuevo; pasos en `docs/ARRANQUE-CHAT-NUEVO.md`. No frena mientras corran agentes.
- **Publicar maquetas y páginas:** el publicador lee entero lo que publica; una maqueta (5 MB con la línea WEBP) la publica el agente que la armó; una página con capturas va con las imágenes como archivos aparte (`files`), nunca en base64, y el html por debajo de 200 KB.
- **Nada que Wilmer no pidió** en páginas de opciones (error del 12 oct: una pregunta extra en la hoja del ingreso; se quitó).
- **Prompts siempre en el chat, listos para copiar** (Wilmer: «soy vago y no voy al md»). **Resultados en resumen gráfico con caja para comentar cada cambio** (W37).
- Modelos (W53): el más grande dirige; el grande construye lo pesado; el rápido lo programático y repetitivo que luego revisa el grande; la matemática nunca la construye el rápido. Regla 12: revisión independiente antes de entregar; cada prueba vista fallar.
- Fechas con `TZ=America/Costa_Rica date`. La línea `const WEBP=` nunca se imprime (tampoco 60 caracteres: error del 12 oct). Ningún `.xlsx`. Sin nombres de modelos en archivos del repo. Push solo a la rama propia, nunca `main`.
