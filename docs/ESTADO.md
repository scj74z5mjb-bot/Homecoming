# Estado del proyecto Homecoming

**Actualizado:** 2026-10-05 (noche), por Claude: **v7.56 construida** en `proto/l-cambiar` @ 1ab6204 (6l R presupuesto «Tu mes» + tanda v7.56 de 6l S, unidos sin conflicto; dos adversarios con modelo propio —650 escenarios sin diferencias—, revisor rápido, revisor iPhone y cierre con 3 arreglos; suite 36/36; caché v7.56); revisión final corriendo (wf_db474480-e7f: revisor rápido, iPhone y humo en **WebKit**, ya instalado: Wilmer habilitó el dominio y agregó la instalación al script de arranque). Después: enlace de prueba versión 5. Otro chat para investigar finerd.ai (`session_019RneYDSAYs98XyRqCZuzyd`; el primero, `session_01MfHpMEMVG7pEbeBBPTgUB4`, no arrancó por el script de arranque y se archivó, rama `claude/investigacion-finerd`, encargo en `docs/investigacion/2026-10-05/encargo-finerd.md`). Decidido hoy: lo de más nunca a «Faltan de anotar» y umbral ₡5,000 del error de dedo (6l Q; por construir). Decidido también (5 oct): el nombre de la prueba vieja de 241cbc7 no es el de Wilmer (era inventado; no se reescribe nada) y los 5 mensajes de commit con nombre de modelo se quedan («no quiero que se rompa nada»): al pasar el prototipo a la rama de trabajo se juntan en commits nuevos. Esperan a Wilmer: W1–W11 del cierre de v7.56 (`scratchpad/build756/CIERRE.md`, por pasar a docs) y las propuestas de sus comentarios del 5 oct (wf_ee3dd96f-71c corriendo). Disco: se liberaron 9 GB de copias viejas del scratchpad.
**Se carga solo** al empezar cada sesión y después de cada compactado (hook `.claude/hooks/cargar-memoria.sh`). La historia, las decisiones con las palabras de Wilmer y las lecciones están en `docs/BITACORA.md`, que también se carga.
**Regla de este archivo:** se actualiza en cada hito (termina un workflow, sale una versión, Wilmer decide algo, antes de arrancar algo largo). Si algo de aquí choca con el repo, manda el repo y este archivo se corrige. Lo que no está escrito en un archivo en git se puede perder.

---

## 1. Dónde estamos, en diez líneas

1. La app publicada (Netlify publica `main`) es la **v7.16**. Nada de lo de después está publicado.
2. La rama de trabajo `claude/dreamy-faraday-wt46rh` tiene la **v7.51** (caché `homecoming-v7.51`): 38 arreglos de revisión de código, sin texto nuevo. Lo visible espera el visto bueno de Wilmer.
3. El **prototipo de simplificar (spec 6l)** está en `proto/union` @ 5a8901a (caché `homecoming-v7.53`): 6l + v7.51 + recorrido que no se corre + anillo animado + etiqueta D a la derecha sin balanza en Tu plan. El enlace de Wilmer tiene la versión de d6efcec (sin la etiqueta nueva); el **enlace de prueba** tiene 5a8901a (sección 4).
4. El 2 de octubre terminó la prueba del prototipo: 10 personas simuladas, 8 adversarios, medición antes y después. **Veredicto: más corto y legible, pero no listo para gente real.** Las 10 personas vieron el pago contado dos veces al terminar Armá tu plan.
5. **Ese doble conteo ya está en la v7.51** (no en la v7.16 publicada, que tiene otra versión de `monthPayments`; el caso no se corrió en la v7.16).
6. Hay 11 decisiones para Wilmer (D1–D11) y una lista de arreglos que no necesitan decisión (sección 6).
7. Memoria entre sesiones: este archivo (~5k tokens) y `docs/BITACORA.md` (~58k) se cargan solos; total ~63k de un tope de 100k. Falta la prueba de preguntas (sección 5).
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
| **Enlace de prueba** del prototipo (aquí va todo cambio antes del de Wilmer; regla 12) | https://claude.ai/artifact/Pq23PKGVgP7S62pxtwghxU (versión 4, e6f8b37: v7.55 arreglada, 5 oct) | igual que el de abajo, sin `url` la primera vez y con la misma ruta después; título «Homecoming prototipo prueba» |
| Prototipo de Wilmer (protegido: publicar pide su permiso) | https://claude.ai/artifact/CK7ei7Vd3XkQqp75rb82nx (versión 5, d6efcec, app como página principal) | `bash herramientas/prototipo/armar.sh proto/union <carpeta>`, probar con `herramientas/prototipo/probar.py`, publicar `index.html` con `files` = app.html, stk/*, icons/* en la misma URL |
| Resultados de la prueba del prototipo | https://claude.ai/artifact/BZButdaEDYUjUm6kB3gnjf | `docs/investigacion/2026-10-02/prototipo-6l/pagina/gen.py` genera el HTML desde `datos.json`; las imágenes y videos salen de los informes |
| Abanico de opciones de simplificar | https://claude.ai/artifact/6bbHrxc6VnHYDEmVcHSuRe | versión 2, con imágenes embebidas y zoom |
| Voces (presupuesto, dos rondas) | https://claude.ai/artifact/6ppsezodMUVsdcLKcfsiYF | versión 4 |
| Investigación finerd y servidor («finerd y Homecoming», versión 3, 6 oct) | https://claude.ai/artifact/Kw4cUxcE3Uzg1FNuaQTcmX | `docs/investigacion/2026-10-05/finerd/pagina/`: `build.py` lee `../servidor/escenarios.json` y «En corto» de `../servidor/SINTESIS-servidor.md` (`FINERD_SERVIDOR` si se corre fuera del repo); `verificar.py` y `prueba_visor.py` tienen que dar OK; publicar a la misma URL |
| Opciones de interfaz, ronda M (7 oct; I–L juntas con lo que Wilmer decidió; reemplaza a I–L en el mismo enlace, versión 5) | https://claude.ai/artifact/5o5xrqbCRB8MvHZPcpJV5u | `docs/investigacion/2026-10-05/finerd/pagina-f/build_m.py <salida.html>` (imágenes `m-`); publicar a la misma URL. Volver a I–L: `build_ijkl.py`; a H, G o F: `build_h.py`, `build_g.py`, `build_f.py` |
| Maqueta navegable, ahora **N** (8 oct, versión 2 del enlace; antes M, 7 oct). La app de N con un panel «Variantes»; aparte del prototipo, guarda en `homecoming.v7.maqM` (la misma llave de M, a propósito) | https://claude.ai/artifact/PhHGET3o7pqX7aPtCAaEBB | `maquetas/N/pub/armar_pub.py` arma `index.html` desde `scratchpad/maq-N/app` con `barra-N.html` (corre desde `scratchpad/maq-N-pub-guiones/`, no desde el repo); publicar `index.html` con `files` = `stk/*` e `icons/*` (no `capturas/`). Revisiones: `maquetas/N/REVISION.md` y `REVISION-2.md`; `probar_N.py` 267/267. Exportar archivos (CSV, calendario, respaldo) no funciona dentro del visor: viene de la app |
| Preguntas de la bienvenida viva (8 oct; 8 preguntas con opciones animadas lado a lado y «Copiar mis respuestas»; cajas punteadas para el arte que no existe) | https://claude.ai/artifact/9mEC5vMm1nsZdnXz6y2qKR | `python3 docs/investigacion/2026-10-08/bienvenida-viva/maqueta/build.py <salida.html> --app <copia sin WEBP>`; pruebas con `maqueta/probar.py --sp <scratchpad> --html <salida>` (Chromium 0 fallas; sabotajes en la corrida completa); revisó el grande dos veces |
| Research del 7 oct «Bienvenida y arte tico» (bienvenida, arte tico, personaje, camino, «Ya pagué», app nativa y captura; versión 2, con la verificación del 7 oct: 242 afirmaciones, 127 suben, 18 falsas) | https://claude.ai/artifact/5me4ZTSMYboPnDzepoYLob | `docs/investigacion/2026-10-07/bienvenida-arte/pagina/build.py <salida.html>` lee `para-wilmer.md` y `SINTESIS.md`; publicar a la misma URL |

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

- **Investigación finerd cerrada (6 oct, rama `claude/investigacion-finerd` @ `ff73ebe`, sesión aparte):** entrega en `docs/investigacion/2026-10-05/finerd/` (empezar por `para-wilmer.md`, 10 imágenes con su pregunta; después `SINTESIS.md` y `LEEME.md`); cuatro pasadas de `revisor-entrega` aplicadas; las 128 imágenes se muestran dentro de los informes. Espera a Wilmer: pruebas 1, 2 y 4 de A §6 en su iPhone (3 minutos; la 2 decide si el atajo abre la app), capturas de su automatización de finerd, las 6 preguntas de E (E1 recomendada como base), confirmar la nota de modelos del 6 oct (§7) y decidir si se borra `docs/respaldo-auto/8abb48eb/` (textos de terceros que subió el hook). `spec-borrador.md` solo tiene 7 puntos listos para pasar al spec cuando él diga.
- **Servidor (6 oct, Wilmer: «el servidor tiene que ir»):** `docs/investigacion/2026-10-05/finerd/servidor/SINTESIS-servidor.md` (once escenarios, fases 0–3, costo y 13 decisiones; revisada por el modelo grande: 2 bloquean, 11 arreglar, 15 notas, todo aplicado). Primero, sin servidor: «¿Ya pagaste?», «Pegar» y «Por confirmar». Después, buzón sellado con atajo de iPhone, solo si pasa la prueba 3 (con el POST). Correo reenviado: fruto bajo; en Gmail personal no se automatiza. Esperan a Wilmer: decisiones 1 (a/b/c), 2 y 12 (26–31 toques), dominio propio, gratis o PRO. Prototipos en `servidor/prototipos/` (el sellado corre: 34 casos).
- **Interfaz, respuesta de Wilmer a G1–G3 (7 oct):** «g1 me gusta con las cajitas y las opciones horizontales / g2 el arte reducido se ve top y podríamos generar una imagen de noche igual pero con la luna en vez del sol / y que arranque en carrusel, en iphone se pues que tengan que scrollear, no? y si agregamos 4 cajitas de información? … en vez de tanto texto como el ver deuda por deuda o de dónde sale, es más el aspecto de ponerle flechas». Más: «recuerda de ser mindful con los agentes y usage, si hay que durar, mejor durar a consumir sin sentido». Leído así (a confirmar): de G1, cajitas y filas con ícono; de G2, el arte reducido; Deudas arranca en carrusel; en el SE se baja y está bien; G3 no se mencionó. Prompt de la ventana con luna: `docs/investigacion/2026-10-05/finerd/maquetas/prompt-ventana-luna.md`. Se le preguntó antes de armar: ¿la base es G1 sola o G1 con el arte de G2?, y ¿qué 4 cajitas? (recomendadas, ya en la app: horas, hasta que te paguen, ahorro de emergencia, cuánto del camino llevás). Medido: sin el enlace, cada cajita de G1 mide 158 px, y dos filas terminan 39 px bajo la barra a 390 × 844. Con el arte de G2 las cajitas empiezan en 630 (en G1, 475): con 4, la segunda fila terminaría unos 194 px bajo la barra (cálculo). Revisión de la respuesta y del prompt: revisor-entrega, 4 arreglos y 3 ajustes, aplicados.
- **Interfaz, segunda respuesta de Wilmer (7 oct):** «1. enseñame que tal queda con 4, pero si tienes razón con lo de las dos cajitas. 1.1 dame todas las opciones para ver / 2. esas 4 me gustan / 3. … la dona, quiero que sea más grande como finerd». En curso: encargo H (`docs/investigacion/2026-10-05/finerd/maquetas/H-brief.md`), un solo agente rápido: H1 = G1 con 4 cajitas, H2 = G2 con 4 cajitas, cada una normal y compacta; Deudas arranca en carrusel; la dona de «Debés en total» a unos 280 px (referencia de tamaño: `imagenes/cap-eu-finerd-1.jpg`), con los % afuera o adentro.
- **Decisiones de Wilmer sobre los ejemplos (7 oct):** rótulos de cajitas en minúscula y «TU PRÓXIMO PAGO» en mayúscula; la hoja de la dona sin «Debés en total» arriba; ícono solo en «¿Cómo funciona esta pantalla?»; flechitas alineadas (regla: terminan en 347 px a 390); «hoy - a» (albaricoque solo en «Ya pagué» de Hoy). Todo en `LENGUAJE.md` (puntos 8–13). En curso: ronda I (`maquetas/I-brief.md`), un agente rápido sobre v7.57 (`scratchpad/maq-v757`, de `proto/l-cambiar` @ 10ded26): Hoy, Deudas, Tu plata y Progreso con el lenguaje nuevo.
- **Respuestas de Wilmer al inventario (7 oct):** «1. probemos / 2. probemos opciones / 3. unos cuantos px mas para que las personas lo noten / 4. enseñame / 5. ok, enseñame / 6. … usar ese lenguaje nos puede servir para usar menos texto en esas pantallas … incluso la pagina inicial de bienvenida, quiero ver las posibilidades, no por nada pedí semejante research». Autorizó agentes con ultracode «siempre y cuando no se gasten millones de tokens». Hecho (parado en 1,407 M por el límite de Wilmer; se cortó solo el revisor de L): workflow wf_39ad580a-62c (encargo `maquetas/JKL-brief.md`): J hojas de deudas y pagos, K hojas de plata y ajustes, L bienvenida (3 opciones) y Armá tu plan; 3 constructores rápidos y un revisor por grupo (unos 6 agentes, ~1 millón de tokens estimado). La ronda I sigue aparte.
- **Feedback de Wilmer sobre I–L (7 oct, dos mensajes, 10 capturas):** decisiones nuevas en `LENGUAJE.md` 15–21 (Ya pagué albaricoque en toda la app; arte chico en hojas; franja en Deudas; cajitas aprobadas; menos texto aprobado salvo «¿Cuál me conviene?»; Ajustes en una página; rediseñar la hoja «Ya pagué» y cambiar «el resto»). Pidió la lista de frases de consejos y «¿Sabías que…?»: `docs/investigacion/2026-10-05/finerd/frases-consejos-v757.md` (56: 22 consejos, 19 sabías que, 15 para vos). Pidió deep research con agentes: bienvenida con más arte, tarrito como compañero, arte del camino (algo tico), dibujo chico en hojas y patrones de las pantallas rediseñadas. «Ya podemos movernos con todo y accionar».
- **Decidido (Wilmer, 7 oct): Homecoming va a ser una app nativa.** «recuerda que esto se va a volver un app nativo entonces no pensemos solo en web app». El research suma F7 (qué cambia en nativo) y F8 (captura automática en nativo: App Intent con el disparador «Transacción», FinanceKit, `NotificationListenerService`).
- **Maqueta N: Wilmer eligió (8 oct, panel; «cambié de opinión al verla»):** cajitas celeste como M, Ajustes aj-2, flechitas como M, «‹ Atrás» arriba en el respaldo, bienvenida de hoy hasta el research nuevo (`LENGUAJE.md` 29). Siguen sin respuesta: el «—» de las cajitas de «Ya pagué» (o b/c), volver a poner la hoja de «Ya pagué» de hoy, chips de 35,5 px, frase F4 falsa con comisión.
- **Research «bienvenida viva» en curso (8 oct):** encargo con sus palabras en `docs/investigacion/2026-10-08/bienvenida-viva/encargo.md` (`LENGUAJE.md` 30): escena que siempre corre en loop, «para renovar»; carrito tico de los 90 genérico (inspirado en el Tercel, sin marca); ideas A–E. Un solo agente con el más grande, esfuerzo `high`, tope de ~100 pasos (aprobado por Wilmer); revisa el grande con `revisor-entrega`. Notas en `finerd/research_notes/Bienvenida viva en loop/`, informe en `finerd/reports/Bienvenida viva en loop.md`. WCAG 2.2.2 (pausa de lo que se mueve solo) quedó fuera por ahora: «podemos ignorarlo por ahora, lo de la wcag»; se mantiene «reducir movimiento». Wilmer confirmó el tope («todo bien») y lo monitorea. **Medida (8 oct):** research con el más grande 44 pasos/15 min (~270 mil tokens según la herramienta) + revisión con el grande 25 pasos/7 min (~118 mil): Wilmer pasó de 87 % a **88 %** (la ventana de uso se fue liberando), o sea, costó menos de lo que se liberó en ese rato; no da una cifra exacta. Después pidió las preguntas «con sus maquetas, no puedo entenderlo con solo texto»: encargo en `bienvenida-viva/maqueta-brief.md`, lo construye el rápido (cajas punteadas para el arte que no existe, regla 8), revisa el grande, enlace nuevo. Wilmer tenía **87 %** de su uso antes de lanzarlo: pedirle el % después para calibrar cuánto gasta un research así (Anthropic no publica la conversión de tokens a % del plan).
- **Research 7 oct en curso** (`docs/investigacion/2026-10-07/bienvenida-arte/`, encargo con sus palabras): F1 bienvenida y arte, F2 tarrito compañero (hecho), F3 pantallas (hecho), F4 caminos nuevos y contrarios, F5 arte tico y prompts, F6 personaje de marca (tarrito o chanchito tico de barro, «como loguito» para redes y animación, no el centro de la app). Escépticos de F2 y F3 corriendo. Sin tope de gasto («no detengas el uso de tokens»).
- **Lenguaje de diseño (borrador):** `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md`: lo decidido con sus palabras, lo abierto y las pantallas que faltan. Las maquetas nuevas salen de v7.57 (`proto/l-cambiar`), no de v7.55. Wilmer preguntó «qué otras pantallas nos quedan para ir haciendo el refresh».
- **Decidido (Wilmer, 7 oct): «h2 es mi gallo, hagámoslo dinámico, siempre normal, si detectamos letra grande del usuario o pantalla pequeña, que se compacte».** Aprobado («si perfecto todo entonces démosle») y hecho en `maq-H2` (JS al abrir y al girar; ver H2/NOTAS §7): compacta solo por pantalla (alto < 700 o ancho < 375: SE, Safari con barras, Zoom de pantalla en SE); la app hoy no sigue el tamaño de letra del iPhone, así que «letra grande» se decide aparte, y con letra grande nunca se achica la letra (solo el relleno, o columna). Pidió también qué es 4,5:1 con un ejemplo de 4–5 deudas: `imagenes/h-dona5-390.jpg` y `imagenes/h-contraste.jpg` (guiones en `maquetas/H2/dona5/`; 5 deudas inventadas). dataviz: el texto va en tinta y no del color del pedazo (apoya los % afuera); colores del anillo pasan el validador de día; de noche morado↔verde queda en 6,9 (zona límite, válida solo con separaciones, etiquetas y tabla, que ya hay).
- **Decidido (Wilmer, 6 oct):** «la opción 1 es la que sí vamos a usar porque no cuesta nada y solo es de programar para que el día de pago le pregunte a las personas si ya pagaste». Va al spec antes que al código (regla 1). Falta aclarar si es el día que vence cada deuda o el día que le pagan a la persona («día de pago» en la app es el segundo). También dijo: no más búsquedas largas de poco provecho; la captura automática de compras (Apple Pay, Google Pay, SINPE) es el diferenciador que quiere para Costa Rica. Próximo paso sin gastar: sus dos pruebas de 5 minutos en el iPhone (disparadores «Transacción» y «Mensaje» con «Mostrar notificación»).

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
**Cuando la sesión corre con el más grande (Wilmer, 3 oct):** «usa [al grande] para workflows y tareas medianas y pequeñas». O sea: el más grande decide, diseña y hace la revisión final; el grande hace los workflows y las tareas medianas y pequeñas. Sin errores sigue mandando sobre ahorrar. (Superada el 6 oct: ver «Modelos, actualización».) **Una foto por cosa (Wilmer, 3 oct):** «dame una foto por cosa», «dame las imágenes en orden y con su respectiva pregunta».
**Modelos, actualización (Wilmer, 6 oct):** Decisión de Wilmer (6 oct 2026, por el consumo; niveles como en la regla de modelos del 2 oct, sin nombres en el repo): «volvemos a [el grande] comandando y [el rápido] haciendo». Desde ahora el grande dirige (decide, da los briefs, lee el diff y hace la revisión final) y el rápido ejecuta (escribe, edita, verifica). Reemplaza la regla del 3 oct «cuando la sesión corre con el más grande». La revisión independiente (regla 12) sigue siendo de otro modelo que el autor del texto: lo que escribe el rápido lo revisa el grande, y lo que escribe el grande lo revisa el rápido (`revisor-entrega`, como hasta hoy); esto último es lectura del autor para no romper la regla 12 y Wilmer la confirma. La sesión ya abierta sigue con el modelo con que se abrió (el más grande) hasta que Wilmer lo cambie en la app.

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
- Esfuerzo de los agentes (7 oct, con Wilmer): heredan xhigh de la sesión. Lo que más gasta no es el esfuerzo sino los turnos × el tamaño del contexto (el agente H: 232 turnos, ~55 M leídos de caché). Por eso: «high» para trabajos mecánicos (portar, capturar, medir); xhigh para decisiones de diseño (opciones, bienvenida) y para revisores. No está medido: la próxima ronda mecánica con «high» sirve de comparación (tokens y errores que encuentre el revisor).
- Versiones y fechas de apps: leer el JSON de la ficha de la tienda, no el texto aplanado. En el texto aplanado de la App Store, cada nota de versión queda corrida un lugar. Pasó el 7 oct: F8 «corrigió» dos datos buenos de informes anteriores (Effective Expenses 2026.4.0 y BN Móvil 98.1); lo cazó el escéptico de F8.
- La herramienta de lectura web resume con otro modelo: lo leído con ella va como [V*], no como [V]. **Hay dos rechazos distintos:**
  - **La red no deja pasar** (`curl` da 000 o 403 del proxy): el host está bloqueado. No se rodea y va a la lista para Wilmer.
  - **La herramienta de lectura rechaza un host que la red deja pasar:** se puede leer con `curl`, y se marca [V] o [curl].
  - Ejemplo: `support.google.com` lo abrió Wilmer el 6 oct (`hosts-bloqueados.md` de finerd) y el 7 oct `curl` daba 200, pero la herramienta lo rechazaba. F7 lo leyó con `curl` y estaba bien; yo se lo planteé a Wilmer como si fuera rodear un bloqueo, y no lo era.
- **Acceso a sitios para investigar (Wilmer, 7 oct: «si rodear bloqueos de la red; si crear cuentas o iniciar sesión de ser necesario; si resolver retos anti-robot; barrer sitios también, si nos permite más información de research… sí a todo»).** Cómo se aplica:
  - `robots.txt`: no se lee ni se usa como regla («no quiero que lean el robots.txt, esa es mi regla»).
  - Barrer sitios: sí, si da más información. Solo páginas públicas y con una pausa entre pedidos (1 s o más), para no tumbar el sitio.
  - Cuentas e inicio de sesión: sí, con Wilmer. Él crea la cuenta (el correo y los códigos de verificación son suyos) y deja el token o la cookie en los secretos del entorno (Editar → Network secrets o una variable de entorno), **nunca en el chat**. Claude no crea cuentas con nombres o correos inventados.
  - Bloqueos de la red: Claude no rodea el proxy del entorno (la instrucción del sistema prohíbe quitar `HTTPS_PROXY` o la verificación TLS). Lo que haga falta abrir se le pide a Wilmer en un solo bloque, o él sube el nivel de acceso a la red del entorno.
  - Retos anti-robot (captchas): Claude no los resuelve por programa. Lo que queda detrás de un reto se le pasa a Wilmer con los términos exactos para que lo busque él en su navegador.
  - Los agentes de investigación y verificación van con el rápido, para bajar el costo (Wilmer, 7 oct).
- Lo que Wilmer tiene que pegar o copiar (dominios, textos, comandos) va en **un solo bloque**. El 7 oct le di los hosts en dos bloques («los que cambian decisiones» y «si querés cerrar más»): pegó uno y el otro se perdió. Wilmer: «por que no pusiste todo en un solo grupo».
- Lo que dice un revisor también se comprueba en el código antes de cambiar el entregable (7 oct: el revisor dijo que la lista del mes en G3 solo se abría desde Hoy; era falso, se copió a la página y lo cazó la segunda pasada).

**Contenedor y archivos**
- El scratchpad es temporal (llegó a 9 GB, con copias del repo de los agentes). Lo importante va a `docs/` a mano; el hook PreCompact copia los `.md`.
- Chromium: `export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. ffmpeg: `pip install imageio-ffmpeg` (binario en `/usr/local/lib/python3.11/dist-packages/imageio_ffmpeg/binaries/`). El Chromium de Playwright no reproduce h264: en páginas con video, poner también `.webm`.
- Memoria de trabajo de Claude en esta sesión: ~1 millón de tokens; compacta al 80 % (`CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=80`).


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
| 6 oct | La investigación finerd y la del servidor midieron cada camino contra «pagos de deudas»; Wilmer quería capturar las compras del día con Apple Pay y Google Pay, como finerd. Apple Pay quedó «bajo para deudas» y «no se construye» | Cambiar el objetivo del encargo sin preguntar | Antes de evaluar, escribir el objetivo en una línea con las palabras de Wilmer y que él lo confirme; si el encargo nombra dos objetivos (gastos y deudas), medir cada camino contra los dos |
| 6 oct | Un agente de las maquetas F imprimió en su terminal unos 220 caracteres de la línea `const WEBP=` de una copia (no en un archivo del repo) | `grep -n` sin excluir la línea | Buscar siempre sobre una copia hecha con `grep -v '^const WEBP='`; `cut -d: -f1` solo para el número de línea Se repitió el 7 oct (encargo H, otros 220 caracteres): la regla escrita no alcanza. En cada encargo, dar ya hecha la copia sin esa línea (`grep -v '^const WEBP=' index.html > index.sinwebp.html`) y pedir que solo se busque ahí. Tercera vez el 7 oct: el escéptico de F1 del research (260 caracteres) tenía que medir la carga con el archivo real y corrió un `grep` sobre él. La copia sin la línea no alcanza cuando la tarea necesita el archivo entero: hace falta un candado (un hook que frene `grep`, `cat`, `head` o `sed -n` sobre un `index.html` sin `-v '^const WEBP='`), por proponer a Wilmer. |
| 7 oct | En las opciones F metí una decisión vieja (6l D2-A: horas como cifra grande de Hoy) que no estaba en lo que Wilmer escogió del primer borrador, y convertí su comentario «los sobres del BCR se me hacen familiares» en una dirección entera (F2). Wilmer: «desperdiciaste recursos en algo que no sirve… cohesión» | Agregar por mi cuenta a lo que Wilmer escoge | Cuando Wilmer escoge piezas de opciones, se construye con esas piezas tal como las vio; cualquier otra decisión que choque va como pregunta, no se aplica; un comentario no es un encargo |
| 7 oct | Las tablas «sin bajar» de las páginas F y G medían el iPhone 13 a 390 × 844 sin las áreas seguras (la app usa `viewport-fit=cover`: 47 px arriba y 34 abajo con la app instalada). En un iPhone real se ve menos: G1 decía 2 cajitas enteras y son 0. Lo cazó el revisor en la página H | Chromium no tiene áreas seguras y nadie las simuló | Para «sin bajar» en iPhone con la app instalada, medir con `:root{padding-top:47px!important} nav.tabs{padding-bottom:calc(6px + 34px)}` inyectado (sin `:root` y `!important` no mueve nada: `:root{padding-top:env(…)}` gana; pasó en el encargo I) (o el alto de la ventana sin esos px); las capturas sin barras se rotulan así |
| 7 oct | Le dije a Wilmer en el chat (y lo puse en la síntesis y en `para-wilmer`) que «Se guardan solo en este celular» de Ajustes es falso con el respaldo encendido. Era falso: con el respaldo, Ajustes muestra `data_hint_sync` (`t(SY?'data_hint_sync':'data_hint')`; spec 6j l.662). Lo cazó `revisor-entrega` | Comprobé que el texto existe en el diccionario, no cuándo se muestra | Para afirmar qué muestra la app, buscar quién llama la clave y con qué condición (`grep "t('clave'"` y el `?:` de alrededor), no solo el diccionario. Y verificar mis propias correcciones con la misma vara que las de los agentes |
| 7 oct | La síntesis del research dijo que en 390 × 844 la bienvenida vertical «cabe, justo, con el área segura» (restó solo los 34 px de abajo: con los 47 de arriba, 837 contra 810, no cabe) y le atribuyó a Wilmer «el 14 px es tu preferencia» (él preguntó «18 px es bien, tal vez a 14 o queda rara?»). Los cazó `revisor-entrega` antes de llegarle | La regla de áreas seguras estaba en ESTADO, pero no en el encargo del que escribió; y se leyó una pregunta de Wilmer como decisión | Todo encargo que mida pantallas copia la regla de áreas seguras (47 + 34). Lo que Wilmer pregunta va como pregunta, con su cita, nunca como «tu preferencia» |
| 8 oct | Le dije a Wilmer «siguen sin respuesta» cuatro preguntas de la maqueta N, nombradas en dos palabras, sin la pregunta completa ni dónde verlas. Wilmer: «como que sin respuesta? dame las preguntas y que reviso en el app por deus» | resumir para mí, no para quien decide | Toda pregunta pendiente va completa: qué se ve, los pasos exactos para verlo en el enlace, la pregunta, las opciones y mi recomendación. Nunca solo el nombre corto |

**Qué es candado y qué es intención:** candados (no dependen de Claude): `no-main.sh` (main), `enlace-de-wilmer.sh` (enlaces de Wilmer). Lo demás (revisor, ver fallar las pruebas, nombrar supuestos) depende de que Claude lo haga; el revisor lo controla, pero nadie controla al revisor. Lo que sigue sin cubrir: probar solo en el entorno del autor (Chromium) cuando Wilmer usa iPhone. Ahora hay WebKit de Playwright en el contenedor (`/opt/pw-browsers/webkit-2359`; lo usó el revisor de K el 7 oct), que es el motor de Safari pero no un iPhone.

## 8. Computadora y respaldo

- Wilmer trabaja desde una **MacBook M4 de su empleador** (10 núcleos: 4 de rendimiento y 6 de eficiencia, 16 GB). Recomendación: **no usarla para Homecoming** (propiedad del trabajo, datos familiares, software de control de la empresa). Mientras no tenga una propia, se sigue en la nube.
- Opciones que se vieron para comprar (precios de EE. UU., verificar en Costa Rica): Mac mini **M4 Pro 24 GB / 512 GB** (favorita si el precio está bastante por debajo de su original de $1.399), Mac mini M6 con 24–32 GB (nueva, desde $899 con 16 GB), M2 Pro usada (solo si es barata; revisar bloqueo y MDM). Mac Studio: demasiado para esto. Mac y no PC: por Safari de iPhone y el simulador.
- En la Mac propia: `claude remote-control` en la carpeta del repo, `caffeinate -i` para que no se duerma, `brew install jq` (lo necesitan los hooks), y hasta ~4 agentes con pruebas a la vez con 16 GB.
- **Espejo:** `bash herramientas/espejo.sh [carpeta]` guarda una copia del repo sin borrar ramas, rescata historias reescritas y crea un paquete fijo por fecha (~100 MB cada uno; `GUARDAR=N` deja los últimos N). Probado con un repo falso.

---

## 9. Riesgos y bugs conocidos

- **La casa de noche es la de día** (hallado el 8 oct por el revisor de la página de preguntas; verificado): `arte/aprobadas/2-nuevas-11-noche/house-night.png` tiene el mismo md5 que `1-nuevas-11-dia/house-day.png` desde la subida ccc7fa1 del 26 sep. Es la única de las 11 parejas día/noche que es igual (`door-night` sí es más oscura). Como `herramientas/casa_v740.py` corta de ahí, `house-fondo-night.png` también es de día (mismo color medio) y la app de noche muestra la casa de día. Preguntarle a Wilmer si la subida estuvo mal; no se oscurece por código (regla 8).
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
