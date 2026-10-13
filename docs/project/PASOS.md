# Pasos para armar el project «Homecoming»

Los hace Wilmer, en claude.ai/code o en la app de escritorio (pestaña Code). El chat Tablero se los da también en el chat, listos para copiar. Fuente: https://code.claude.com/docs/en/claude-projects (beta).

## Antes
- **Claude GitHub App en el repo.** Los hilos de un project la necesitan aunque las sesiones de hoy funcionen sin ella. Si al crear el project dice «Claude can't access», tocá el botón de instalar y elegí `Homecoming`. No comprobado si ya está.

## 1. Crear el project
- Sidebar > **Projects** > **New project**.
- **Name:** `Homecoming`.
- **Goal:** `Llevar Homecoming del rediseño a la beta pulida (meta blanda: 31 oct)`.
- **Context:** **Add** > el repo `scj74z5mjb-bot/Homecoming`. No subas archivos: todo está en git.
- **Create project.**
- Si Claude arranca solo con **Setup recommendations**, apagá todas y no toques **Update setup**: las armaría sin las reglas. Si ya abrió un hilo que explora el repo, pará ese hilo (**Stop**).

## 2. Instrucciones
- Engranaje del project > **Memory** > **Project instructions** > pegá el texto de `docs/project/INSTRUCCIONES.md` entero > **Save changes**. Tiene menos de 16 mil caracteres, que es el tope.

## 3. Modelos
Engranaje > **General**:
- **Coordinator model:** el grande; **Coordinator effort:** high.
- **Thread model:** el rápido; **Thread effort:** high.
Las revisiones se piden con el grande en cada tarea. La matemática, con el grande en xhigh.

## 4. Entorno propio (apaga el latido solo en el project)
Engranaje > **Environment** > entorno de nube:
- Creá uno nuevo, `Homecoming project`, con la misma red y el mismo script de inicio que el de hoy.
- Variables: `LATIDO_ROJO=999999999` y `LATIDO_AMARILLO=999999999`.
- Elegilo para el project.

No cambies el entorno de hoy: lo usan los chats que conviven esta semana.

## 5. Primer mensaje
Pegá en la conversación del project el mensaje de arranque (está en el chat de Tablero). Abre un solo hilo de Tablero que lee la síntesis, guarda la memoria inicial y te dice en cinco líneas dónde estamos.

## 6. Mover los chats, uno por uno
- **Tablero:** este chat, cuando confirmés que el project arrancó bien. Menú del chat > **Move to project** > `Homecoming`. Después se archiva.
- **App:** cuando termine la suite de la v7.60 y suba (o se pare en un punto estable), en vez de abrir chat nuevo: **Move to project**. Después se archiva.
- **Diseño:** cuando termine la maqueta Q (su constructor corre en el scratchpad de ese chat y se pierde si se corta). Mismo paso.
- Hasta que un chat se mueva, su área no se trabaja en hilos.

## 7. La semana de convivencia (13 al 20 oct)
- La rutina «Homecoming · Tablero · noche» sigue como está.
- El 20 oct el project te pregunta si se jubilan los avisos, `chats.md` y la noche.

## Qué no se mueve
- El kanban: queda igual, con su enlace.
- Tus enlaces y artifacts: son tuyos, no del chat.
- Git: todo sigue en las mismas ramas.
