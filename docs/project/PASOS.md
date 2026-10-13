# Pasos para armar el project «Homecoming»

Los hace Wilmer, en claude.ai/code o en la app de escritorio (pestaña Code). El chat Tablero se los da también en el chat, listos para copiar. Fuente: https://code.claude.com/docs/en/claude-projects (beta; puede cambiar).

## Antes
- **Requisitos (de la documentación):** plan Pro o Max; «Projects» aparece en la barra (ya lo ves); la cuenta de GitHub conectada puede subir al repo; y la **Claude GitHub App** instalada en el repo. Los hilos la necesitan aunque las sesiones de hoy funcionen sin ella. No comprobado si ya está: si al crear el project sale «Claude can't access», tocá el botón de instalar y elegí `Homecoming`.
- **Tu límite semanal está en aviso hasta el lunes 19 oct, 7:00 a. m.** Un project gasta más rápido que un chat. Para ver cuánto: engranaje > **Usage**. Para frenar todo de una vez: engranaje > **General** > **Pause**.

## 1. Crear el project
- Barra > **Projects** > **New project**.
- **Name:** `Homecoming`.
- **Goal:** `Llevar Homecoming del rediseño a la beta pulida (meta blanda: 31 oct)`.
- **Context:** **Add** > el repo `scj74z5mjb-bot/Homecoming`. No subás archivos: todo está en git.
- **Create project.**
- Si Claude arranca solo con **Setup recommendations**, apagá todas y no toqués **Update setup**: las armaría sin las reglas. Si ya abrió un hilo que explora el repo, paralo con **Stop**.

## 2. Instrucciones
- Engranaje > **Memory** > **Project instructions** > pegá el texto de `docs/project/INSTRUCCIONES.md` entero > **Save changes**. Tiene unos 12 mil caracteres; el tope es 16 mil.
- Revisá que la última sección («Preferencias de Wilmer») sea igual a tus preferencias de tu perfil.

## 3. Modelos
Engranaje > **General**:
- **Coordinator model:** el grande; **Coordinator effort:** high.
- **Thread model:** el rápido; **Thread effort:** high.
La matemática nueva la pide el project con el grande, tarea por tarea. Para la revisión de la matemática, el project te va a pedir subir **Thread effort** a xhigh y bajarlo al terminar (no comprobado que el menú tenga xhigh).

## 4. Entorno (apaga el latido)
Engranaje > **Environment** > entorno de nube:
- No se crea un entorno nuevo. Se edita el que ya existe, `Homecoming` (la pantalla dice «Edit environment»; Wilmer, 13 oct, 2:09 a. m.: «me da igual si nos vamos a mover projects, lo dejamos así?»). Su configuración de hoy está copiada en `docs/project/entorno-hoy.md` (dominios, script de inicio, «default list» marcado). Agregale dos variables: `LATIDO_ROJO=999999999` y `LATIDO_AMARILLO=999999999`. Tocá también **Add Artifact content domains** (deja leer los artifacts, como el kanban; no comprobado que haga falta). Guardá con **Save changes**.
- En el project, **Settings > Environment > Cloud environment**: dejalo en `Homecoming` (cambiá `Default` si hace falta).
- Como es el entorno de siempre, los chats viejos también lo reciben cuando su contenedor arranque de nuevo: el latido deja de pedirles abrir un chat nuevo, que es lo que ya pide el aviso T030. Comprobado en el hilo del arranque (13 oct): las variables llegan al hilo. No comprobado que los chats viejos las reciban.

## 5. Primer mensaje
Pegá en la conversación del project el texto de `docs/project/ARRANQUE.md` (también va en el chat de Tablero). Abre un solo hilo de Tablero que lee la síntesis, guarda la memoria inicial y te dice en cinco líneas dónde estamos.

## 6. Mover los tres chats
Las tres áreas van a correr en paralelo, un hilo cada una. Cada chat viejo se mueve cuando no tiene nada corriendo:
- **Tablero:** este chat, cuando el project conteste bien el primer mensaje. Menú del chat > **Move to project** > `Homecoming`. Después se archiva.
- **App:** cuando termine la suite de la v7.60 y suba, o se pare en un punto estable. Pegale el mensaje para App (abajo). Cuando te diga «listo», **Move to project** y se archiva.
- **Diseño:** cuando termine la maqueta Q (corre en el contenedor de ese chat y se pierde si se corta). Pegale el mensaje para Diseño (abajo). Mismo paso.
- Hasta que un chat se mueva, su área no se trabaja en hilos.

### Mensaje para App y para Diseño (pegalo en cada chat)
```
Nos pasamos a un Project de Claude Code (aviso T030 de Tablero). No abrás un chat nuevo aunque el latido lo pida: terminá lo que tenés corriendo, dejá todo en git con commit y push, poné al día tu memoria corta y tu handoff, y decime «listo para mover». Yo muevo este chat al project.
```

## 7. La semana de convivencia (13 al 20 oct)
- La rutina «Homecoming · Tablero · noche» sigue como está.
- El 20 oct el project te pregunta si se jubilan los avisos, `chats.md` y la noche.

## No toqués
- **«Merge it»** ni **«Create PR»** en las tarjetas de los hilos: unir a `main` publica en Netlify. El PR #1 no se une nunca.

## Qué no se mueve
- El kanban: queda igual, con su enlace.
- Tus enlaces y artifacts: son tuyos, no del chat.
- Git: todo sigue en las mismas ramas.
