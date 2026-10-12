# Handoff · chat «Homecoming · Tablero» · 12 oct 2026, ~4:20 p. m.

Del tercer chat del tablero (`session_01U7gk2sY5HVFB3jrAtVLZxP`, cerrado por el latido a los ~520 mil tokens) al que siga. Leé antes `docs/MEMORIA-CORTA.md`, `docs/tablero/ENCARGO.md`, `docs/tablero/chats.md`, `.scratch/rediseno-a-beta/map.md`, `docs/tablero/para-el-libro.md` (las secciones del 12 oct, tarde) y `docs/avisos.md`. Aquí va solo lo que no está ahí.

## Rol (Wilmer, 12 oct, 4:08 p. m.)
«tablero es nuestro director de proyecto». App y Diseño revisan con Tablero antes de empezar algo y le avisan todo («para: Tablero»); Tablero se lo muestra a Wilmer («unifiquemos avisos ahí», 4:11 p. m.). Tablero lee los avisos en cada mensaje de Wilmer (el hook los muestra) y cada noche; los chats no lo esperan («sí, la 1, dejala así»). **Modelos:** «[el rápido] construye, [el grande] revisa»: cada agente que construye sale con `model: "sonnet"` y se le dice a Wilmer; `revisor-entrega` ya trae el suyo.

## Foco de la próxima sesión, en orden
1. **Publicar el kanban** (Wilmer: «dale, avisame cuando esté publicado»; App espera la URL para sus urgentes p10 y p12, aviso A009).
   - Arreglos de la revisión (`docs/tablero/revisiones/2026-10-12-kanban.md`): un agente del modelo rápido los hizo en el chat viejo. Si están en git (commit «Kanban: arreglos de la revisión…»), revisalos vos (sos el grande): `git diff` de `docs/tablero/kanban/`, `python3 prueba/correr.py > salida; tail -3 salida` y `--sabotajes` (sin tubería directa: `| tail` da un BrokenPipe falso). Si no están, relanzalos con `model: "sonnet"` desde la revisión (B1, A1, A3, A4, A5, A6; A2 y A7 esperan a Wilmer).
   - Publicar `docs/tablero/kanban/publicar.html` (armado con `armar.py --real --datos tarjetas-real.json`) en un **enlace nuevo**, `capabilities: {"db": {}, "user": {}, "assets": {}}`, ícono de una palabra. Sembrar `meta/tablero`, `meta/camino` y `meta/chats` con un `ArtifactData` `batch` desde `tarjetas-real.json`; un `list` de cada colección para comprobar.
   - Llenar `<URL>` en `FORMATO.md`, commit, y aviso «para: App y Diseño» con la URL y `FORMATO.md`. App manda p10 y p12 primero; Diseño las del PRO (T009).
   - Decirle a Wilmer el enlace, que lo abra en el iPhone y qué mirar (supuestos a–g al final de la revisión del kanban: «Al día» y no «Copia guardada», una tarjeta que llega sin recargar, tocar una letra y que quede al reabrir).
   - Agregar el enlace a `.claude/enlaces-de-wilmer.txt` (candado) después de que Wilmer lo use.
2. **La noche:** en `docs/tablero/NOCHE.md` cambiar `<URL del kanban>` por la URL. Crear el Routine (encargo, paso 4): `create_new_session_on_fire: true`, cron `CRON_TZ=America/Costa_Rica 45 21 * * *`, nombre «Homecoming · Tablero · noche», `initiation: human_request`, prompt: «Leé entero, con Read, `docs/tablero/NOCHE.md` en la rama `claude/tablero` y hacé lo que dice.» (más la URL). Después `update_trigger` con el modelo rápido (Wilmer lo pidió: «Noche, chat nuevo, [el rápido]»). Ojo: `.claude/settings.json` fija `model` del grande y puede ganarle; mirar `last_served_model` después de la primera noche y decírselo a Wilmer con la cifra.
3. **Buzón:** la segunda revisión dice «se entrega» (`docs/tablero/revisiones/2026-10-12-buzon-2.md`). Antes de que Wilmer lo pegue: arreglos 1 y 3 del hook y 2 del pedido, con el modelo rápido, y revisarlos vos. Después darle a Wilmer, **en el chat y listo para copiar**, el contenido de `docs/tablero/prompts/instalar-avisos.md`: primero en Diseño, comprobar un mensaje, después en App.
4. **El prompt de stickers corregido** (las formas sin letras, 3f55877): dárselo a Wilmer en el chat, listo para copiar, cuando vaya a hacerlos (espera suya).

## En curso al cerrar
- Nada corriendo. Los arreglos del kanban están en git (commit «Kanban: arreglos de la revisión…»), sin revisar: revisalos vos antes de publicar. Notas del agente: `publicar.html` dice «Dudas de Claude Code (Wilmer)» en «Qué chat abrir» (choca con «no decir Wilmer» de `FORMATO.md`; cambialo a «Tus dudas de Claude Code» o similar) y el tramo «Beta» no tiene nombre.

## Probado y descartado
- **Escribirle directo a otro chat** (`SendMessage` a la sesión de Diseño): «No agent … is reachable». Solo se puede con los agentes propios. El canal es el buzón.
- **Despertar este chat cada hora** para leer avisos: unos 6 millones de tokens leídos al día aunque no haya nada. Si hiciera falta, un chat chico con el modelo rápido (~0,5 millones al día). Wilmer eligió no hacerlo por ahora.
- **Horas escritas sin mirar el reloj:** el aviso del servidor salió con «3:45 p. m.» y fue a las 3:12 (corregido en 51eff1e). Siempre `TZ=America/Costa_Rica date`.
- **Nombres de modelos en archivos:** se coló en T007, la memoria corta, `para-el-libro.md` y `NOCHE.md` (corregido en 0bb7ec5) y en el mensaje de d9e76a3 (no se reescribe). Se escribe «[el rápido]» y «[el grande]».

## Espera a Wilmer
- Los 4 stickers en Astra (paso 20); archivar él «Análisis de stocks WDAY».
- Pegar el pedido del buzón en Diseño y en App (cuando pasen los arreglos del punto 3).
- Lo de los pasos del mapa, en el orden de versiones (resumen que se le dio a las ~3:30 p. m.; desde que exista el kanban, como tarjetas de cada chat).

## Auditoría de decisiones
Releí los mensajes de Wilmer de este chat (no se compactó). Todos están en `docs/tablero/para-el-libro.md` (secciones del 12 oct de 3:10 p. m. a 4:20 p. m.) y avisados a Diseño para el libro: el aviso del servidor (T005), la regla de avisos (T005), «[el rápido] construye, [el grande] revisa» (T007), «Todo en el kanban» (T008), director de proyecto (T009), «sí, la 1» (T011), «unifiquemos avisos ahí» (llegó por A011 y D006). «cómo va el kanban?» y «dale, avisame cuando esté publicado» son pedidos, no decisiones: el segundo es el foco 1. Falta que Diseño pase al libro lo que no esté.

## Skills sugeridos
`revisor-entrega` antes de mostrar cualquier cosa; `artifact-capabilities` y el quickstart de Artifact (guía de diseño) para publicar el kanban; `wayfinder` para el mapa (`.claude/skills/wayfinder/SKILL.md`, con Read).

## Sin datos privados
Sin claves, sin `.xlsx`, sin la línea `const WEBP=`, sin nombres de modelos.
