# Handoff · 13 oct 2026 (martes, ~2:15 a. m.), chat de diseño → hilo de diseño del Project «Homecoming»

Leé primero `docs/MEMORIA-CORTA.md`, `docs/ESTADO.md` §0 (puntos 26 y 27) y `docs/DECISIONES.md` (PF1–PF6, PF-TXT, O10, BETA-YAPAGASTE, ESF, PASE, PROJ). Aquí va solo lo que no está ahí. Este chat no abrió sucesor: se muda al Project (avisos T030 y T032 de Tablero; libro PROJ).

## Foco de la próxima sesión
1. **Revisar la maqueta Q** (paso 15 del mapa) con el modelo grande y `revisor-entrega`: `docs/investigacion/2026-10-13/Q/NOTAS.md` (medidas, choques del merge, 7 dudas). La construyó el rápido; **sin revisión independiente**. Se rehace desde git con `docs/investigacion/2026-10-13/Q/guiones/preparar_base.sh` (la copia del scratchpad `SP/q/` se pierde con el contenedor). Q final: md5 sin WEBP `df4920b7`, con WEBP `cb839747`. Después, publicarla en un **enlace nuevo de prueba** (la publica el agente que la arma: pesa 5,5 MB), con `pub/` y su prueba `probar_Q.py`, y una tarjeta en el kanban con las dudas que piden a Wilmer.
2. **Leer las respuestas de las 6 tarjetas nuevas** (`dis-o10-*`, `dis-yapagaste-dia`, «Te toca», desde 2026-10-13T07:16Z) con `ArtifactData query` en `respuestas` (`chat == "Diseño"`, `fecha > 2026-10-13T07:01:52.601Z`) y pasarlas al libro.
3. **El sello «PRO»:** Wilmer tiene el prompt (`docs/investigacion/2026-10-13/sello-pro/prompt.md`, revisado). Cuando mande las imágenes: achicarlas a 44 y 72 px, mirarlas de día y de noche, medir los colores reales, y cambiar la caja punteada `pfSeal` de la Q por la imagen.
4. Después: O-PUB (la O a su enlace de siempre; avisarle antes) y el formato de los montos (paso 09, con `grilling`; «los números siempre con comas»).

## En curso al cerrar
- Nada sin commit. Ningún agente corriendo.

## Dudas de la Q que piden a Wilmer (de NOTAS; recomendación del constructor)
- «Anotá lo que gastás» (aprobado) contra pegar: proponer «Pegá lo que gastás».
- El consejo sale dos veces con el PRO apagado (Tu plata conserva «¿Sabías que…?» porque el encargo pedía Tu plata igual a la O; Hoy lo trae por pf4b B): recomendado quitarlo de Tu plata siempre.
- Montos al escribir sin coma (falta portar las reglas M de la v7.60): hacerlo cuando la Q pase a la v7.60.
- «PRO» dos veces en la fila hasta que llegue el sello.
- Texto nuevo `pf_seal_alt` («Sello PRO · arte por llegar» / «PRO seal · art coming»), inglés por aprobar.
- Choque PF3 A contra PF4 B: cajitas dentro de «Tu mes», con `?q=fila` y un botón para comparar (decisión de la coordinación, dicha a Wilmer).
- La maqueta arranca sin el PRO (decisión del constructor).

## Probado y descartado
- **Reglas de la Q tomadas del brief viejo:** `3b6f36d` no existe en un clon corto; `53ad22c^` da el mismo parche y el md5 `cbee521a`.
- **El riesgo de quitar `CLAUDE_CODE_EFFORT_LEVEL`** (T025) no era real: el `effortLevel` del proyecto cuenta en la nube (documentación cruda; aviso D013; Tablero lo aceptó en T026).
- **El commit 7008bb6 del latido** no estaba en este contenedor (clon corto): se comparó con el archivo actual de Tablero.

## Espera a Wilmer
- Las 6 tarjetas de O10 y «¿Ya pagaste?».
- Las imágenes del sello «PRO».
- Las dudas de la Q (cuando esté revisada y publicada).
- PM, T1b, I1, W10, W52 (`a1578a43/`) y «Lo que me preguntaste».

## Auditoría de decisiones (obligatoria)
Releí este chat completo (no se compactó). Mensajes de Wilmer del 13 oct, 12:43 a. m. a ~2:10 a. m.:
- «Dale a lo que tengas que hacer» → maqueta Q, tarjetas de O10 y «¿Ya pagaste?» (ESTADO §0 punto 26).
- «con las tres tarjetas a que te refieres» → pregunta; sus respuestas del kanban (pf1b A, pf2c-b A, pf4b B) → libro PF1, PF2, PF4.
- «quitemos el effort level entonces o hay una razon detras de esto?» → libro ESF.
- «el o10 debería de preguntar cuando te pagan? donde es esto, lo busqué en el tablero sin verlo» → libro O10 y BETA-YAPAGASTE (pregunta, no decisión).
- «revisa el board por que di respuestas, que te pueden servir» → hecho; libro PF1–PF4.
- «Leé el aviso T027 de Tablero y hacelo…» → libro PASE.
- «dame el prompt para mover esto al proyecto de homecoming» → pedido; libro PROJ.
- Decisiones que llegaron por avisos (T026–T032) → libro ESF, PASE, PROJ.
Agregado en este cierre: T032 a la fila PROJ.

## Errores de este chat
- Le dije a Wilmer que las tarjetas de O10 y «¿Ya pagaste?» estaban «en el tablero» de hecho, y no lo estaban: vivían en el libro y en el resumen del 12 oct. Ya son tarjetas.
- La primera versión del prompt del sello le atribuía a Wilmer el texto de la tarjeta; lo cazó el revisor antes de entregar.
- El constructor de las tarjetas escribió que «la app no pregunta cuándo te pagan»: es la bienvenida la que pone el 30; se corrigió antes de subir.

## Skills sugeridos
- `revisor-entrega` (en el Project, como agente general con el texto de `.claude/agents/revisor-entrega.md`) para la Q; `revisor-iphone` si algo pasa a la app.
- `artifact-design` si se arma una página; `grilling` para el formato de los montos.

## Sin datos privados
Sin claves, sin `.xlsx`, sin la línea `const WEBP=` y sin nombres de modelos.
