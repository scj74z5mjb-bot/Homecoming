# Encargo · chat «Homecoming · Tablero»

Lo escribió el chat de diseño el 12 oct 2026. Es el pedido de Wilmer con sus palabras (libro de decisiones, fila TB, en `claude/investigacion-finerd`).

## Por qué existe este chat
- El 12 oct dos chats construyeron la misma maqueta P al mismo tiempo. Uno creyó que el otro se había perdido.
- Wilmer: «Todo esto nace debido a lo que nos pasó, tener dos esfuerzos en dos chats, malgastando usage.»
- Su pedido: «Quiero que abras otro chat y con opus en xhigh, usa el skill /wayfinder para poder trackear todo lo que estamos haciendo y confirmar que nada se nos está escapando, si puedes hacerme un diagrama de todo lo que estamos llevando en un artifacto sería genial, piensa en este artifacto de forma liviana que se pueda updatear después de cada sesión diaria, con un reminder que programemos y así poder observar que llevamos, que falta, que se hizo, que se está haciendo si fuera el caso y que se logró. Con liviano es para usar la menor cantidad de tokens.» También: «no dudes en usar a Sonnet si hay cosas sencillas que hacer».

## Destino del mapa (palabras de Wilmer)
«Rediseño y una vez listo, con todos los features que yo quiero, pasar al beta. Un beta tiene que estar debidamente pulido.»

## Qué hace este chat y qué no
- **Sí:**
  - lleva el mapa (wayfinder);
  - lleva el registro de qué chat lleva qué, para que nadie duplique ni pise;
  - mantiene la página liviana;
  - programa la actualización de cada noche.
- **No:**
  - no construye la app ni las maquetas;
  - no escribe en la rama de la app (`claude/dreamy-faraday-wt46rh`) ni en la de diseño (`claude/investigacion-finerd`);
  - no toca `proto/*`, `beta-prueba` ni `main`.
- Escribe solo en `claude/tablero`. Push con `git push -u origin claude/tablero`, nunca `--force`.
- **Una sola fuente por cosa:**
  - Las decisiones de Wilmer viven en el libro: `docs/DECISIONES.md` de `claude/investigacion-finerd`, que lleva el chat de diseño.
  - El producto vive en el spec de `claude/dreamy-faraday-wt46rh`.
  - El mapa y la página **señalan** con el código del libro y el enlace. Nunca copian la decisión (wayfinder: «The map is an index, not a store»).
  - Si Wilmer te contesta aquí algo que va al libro, escribilo en `docs/tablero/para-el-libro.md` con sus palabras y la fecha. El chat de diseño lo pasa al libro.

## Paso 1 · Quién lleva qué (antes que el mapa)
- Escribí `docs/tablero/chats.md`: cada chat abierto, con su título, su rama, lo que lleva y lo que no toca.
- Sacalo de `list_sessions` (`mine: true`), `get_session` y la memoria de cada rama:
  - `git show origin/<rama>:docs/MEMORIA-CORTA.md`
  - `git show origin/<rama>:docs/ESTADO.md`
  - y su handoff más nuevo.
- Hoy (12 oct) hay, por lo menos, tres chats:
  - **«Homecoming · App»**: app, spec, versiones, `beta-prueba`.
  - **«Homecoming · Diseño»**: maquetas, páginas de decisión, el libro.
  - **«Homecoming · Tablero»**: este.

  El chat viejo «Prompts diseño» cerró el 12 oct, después de subir la maqueta P.
- **Orden de chats.** Wilmer: «con etiquetas o folders para saber que chat debo de ver, luego tengo muchos y no sé cual ver. Quiero un orden optimizado.»
  - Proponele los títulos y las etiquetas (`set_session_title`, `set_session_tags`).
  - Proponele qué chats viejos archivar. Archivar se puede deshacer, pero lo decide él: preguntale antes.

## Paso 2 · El mapa (wayfinder)
- **Cargar el skill:** `wayfinder` no se carga solo (`disable-model-invocation`). Si Wilmer escribe `/wayfinder`, se carga. Si no, leé `.claude/skills/wayfinder/SKILL.md` con Read y seguilo.
  - También `grilling` (en la lista de skills) y `domain-modeling`.
  - Y cuando un ticket los pida, `research` y `prototype` (`.claude/skills/<nombre>/SKILL.md`).
- **Tracker:** local en markdown (`.claude/skills/setup-matt-pocock-skills/issue-tracker-local.md`, «Wayfinding operations»). El mapa va en `.scratch/rediseno-a-beta/map.md` y los tickets en `.scratch/rediseno-a-beta/issues/NN-<nombre>.md`. No uses GitHub Issues.
- **Una sesión, una tarea:** «Chart the map» en una sesión; después, un ticket por sesión.
  - Los tickets de grilling y prototype son con Wilmer. Nunca contestes por él.
  - Las preguntas van en la ventanita, máximo 4 por tanda, con la recomendada primero y marcada. Si la ventanita falla, repetilas en texto, numeradas.
- **Qué leer para trazar** (leé y señalá; no copies):
  - De diseño: `docs/ESTADO.md` §0, `docs/DECISIONES.md` entero, `docs/investigacion/2026-10-12/plan-maquetas-a-app.md` (43 puntos, choques, PM), `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` y `docs/investigacion/2026-10-12/sincronizacion-chats.md`.
  - De la app: `docs/ESTADO.md`, `docs/MEMORIA-CORTA.md`, el handoff más nuevo y el spec 6l U, «Orden de construcción».
  - De `CLAUDE.md`: «Pendientes».
- **«Todos los features que yo quiero»:** no tenés la lista. Armala con él, en el grilling del destino, desde el libro (abiertas, contestadas, en maqueta), el plan de 43 puntos y el spec. No la des por cerrada sin su sí.

## Paso 3 · La página (liviana)
Antes de escribirla, cargá `artifact-design` y `artifact-capabilities`. Si dibujás barras o avances, también `dataviz`.

- **Qué muestra:**
  - un diagrama del camino hacia el destino;
  - carriles por chat (Diseño, App, Tablero) y uno «Espera a Wilmer»;
  - estados: Hecho · En curso · Falta · Espera a Wilmer · Logros;
  - arriba, «Qué chat abrir» (cada chat con su título y para qué es);
  - un aviso «Choque» cuando dos chats llevan lo mismo.

  Español de Costa Rica, voseo y pocas palabras.
- **Liviana:**
  - La página se escribe una vez. Los datos van en la base de la página (capacidad `db`; se escribe con `ArtifactData`), así que cada noche se escriben solo filas y no se vuelve a publicar.
  - Copia de las filas en git: `docs/tablero/filas.json`.
  - Sin imágenes ni bibliotecas pesadas; el HTML por debajo de 60 KB.
  - Funciona de día y de noche, de 320 a 414 px.
- **Antes de mostrarla:** `revisor-entrega` (regla 12). Va en un enlace nuevo.

## Paso 4 · Cada noche (recordatorio)
- **Programación:** Wilmer eligió «Noche, chat nuevo, [el rápido]». **Cambió el 12 oct:** un Routine creado desde un chat (`create_trigger`) arranca sin el repositorio y sin las herramientas de chats (probado). Wilmer eligió crearlo él en la pantalla de Routines de claude.ai, con el repo («Lo creás vos (Recomendada)», `para-el-libro.md`, ~5:01 p. m.). **No crees otro Routine con `create_trigger`.** El prompt que pega Wilmer está arriba de `docs/tablero/NOCHE.md`: cron 9:45 p. m. de Costa Rica, chat nuevo cada vez, modelo rápido.
- **El encargo de cada noche** va completo en el prompt del Routine y en `docs/tablero/NOCHE.md`:
  1. Ponerse el título «Homecoming · Tablero · noche DD mmm» y la etiqueta `tablero-noche`.
  2. Leer `docs/tablero/ULTIMA.txt` (último commit visto de cada rama).
  3. Mirar qué cambió desde ahí: `git log --stat` de las ramas de la app y de diseño, de `proto/*` y de `beta-prueba`, y `list_sessions` para ver qué chats trabajaron. Sin leer archivos enteros grandes.
  4. Escribir solo las filas que cambian (`ArtifactData`, en un `batch`).
  5. Escribir `docs/tablero/diario/AAAA-MM-DD.md` (30 líneas como máximo), `filas.json` y `ULTIMA.txt`.
  6. Commit y push a `claude/tablero`.
  7. Si dos chats tocaron lo mismo, poner una fila «Choque» arriba.
  8. Nada de decidir ni de construir.
  9. Tope de unos 40 pasos.
- **Primera noche:** con `get_session` de esa sesión, mirá `last_served_model`. Si no es el modelo rápido (puede ganar el `model` de `.claude/settings.json`), decíselo a Wilmer con la cifra y proponé el arreglo. No lo cambies sin su sí.

## Reglas que aplican aquí
- `CLAUDE.md` 1–12, sobre todo la 11 (skills) y la 12: revisión independiente antes de entregar y pruebas que se vean fallar.
- Español de Costa Rica con voseo. Al final, «Cómo llegué aquí» corto.
- Nunca imprimir la línea `const WEBP=`. Ningún `.xlsx`. Sin nombres de modelos en archivos del repo, salvo el trailer del commit.
- Modelos (W53): el grande dirige y diseña; el rápido hace lo mecánico y lo repetitivo. Este chat corre con el grande.
- **Antes de rehacer el trabajo de otro chat**, mirá `list_sessions`: si el otro sigue abierto, el trabajo es suyo (error del 12 oct).
