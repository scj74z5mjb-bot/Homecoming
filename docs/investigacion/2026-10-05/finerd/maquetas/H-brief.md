# Encargo H: 4 cajitas en G1 y en G2, y la dona más grande (7 oct)

## Lo que dijo Wilmer (palabras exactas)
- Antes: «g1 me gusta con las cajitas y las opciones horizontales / g2 el arte reducido se ve top … y que arranque en carrusel, en iphone se pues que tengan que scrollear, no? y si agregamos 4 cajitas de informacion? … en vez de tanto texto como el ver deuda por deuda o de donde sale, es más el aspecto de ponerle flechas para que el usuario lo tome».
- Ahora: «1. enseñame que tal queda con 4, pero si tienes razón con lo de las dos cajitas. 1.1 dame todas las opciones para ver / 2. esas 4 me gustan / 3. por cierto para lo que es el gráfico del círculo en deudas, de la dona, quiero que sea más grande como finerd».
- Y: «recuerda de ser mindful con los agentes y usage, si hay que durar, mejor durar a consumir sin sentido». **Un solo agente, sin subagentes.**

## Regla de esta ronda (aprendida en la ronda F)
Construí **solo** lo que dice este encargo, con las piezas como Wilmer las vio. Nada de horas en grande, nada de cambios de arte, colores, textos o pantallas que no estén acá. Si algo no se puede sin decidir otra cosa, no lo decidas: anotalo en NOTAS como pregunta para Wilmer.

## Qué construir (todo en copias del scratchpad; `app/` del repo no se toca)
Scratchpad: `/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad`.

**Dos copias:**
- `maq-H1`: copia de `maq-G1`. Es G1 con 4 cajitas.
- `maq-H2`: copia de `maq-G2`. Es G2 con 4 cajitas.

En ambas copias va todo lo que sigue.

### 1. Hoy: 4 cajitas en 2 × 2 en vez de las 2 de ahora
Las cuatro, en este orden (izquierda-derecha, arriba-abajo). Los rótulos ya existen en el diccionario: **cero texto nuevo**.

| Cajita | Rótulo (clave) | Número y línea de abajo | Al tocarla |
|---|---|---|---|
| 1 | `eb_hours` | lo mismo que hoy (1,935 h) | lo mismo que hoy hace «Ver deuda por deuda» |
| 2 | `eb_until` | lo mismo que hoy (₡41,292 · «Te quedan hasta el 24») | lo mismo que hoy hace «Ver de dónde sale» |
| 3 | `eb_fund` | el mismo número y la misma línea que la app ya muestra con ese rótulo en Tu plata (`#fundCard`, ~l.1780 de la copia) | la misma acción que esa fila (`data-action="fund-log"`) |
| 4 | `eb_way` | el mismo número que la app ya muestra con ese rótulo en Progreso (`way_pct`, ~l.1800) | la misma acción que ese «door» de Progreso (abre la hoja «Cuánto del camino llevás») |

- **Sin el texto de enlace.** Se quitan «Ver deuda por deuda» y «Ver de dónde sale» de la vista. Toda la cajita es un botón y lleva la flecha «›» que ya usa la app (mismo carácter y estilo que las puertas), arriba a la derecha o al lado del número; elegí lo que se vea más claro y decí por qué.
- **Lector de pantalla:** cada cajita es un `<button>` con `aria-label`. Para las cajitas 1 y 2, reusá los textos de enlace que ya existen. Para la 3 y la 4, usá el rótulo más el número.
- **ids:** se quedan `hoursCard` y `untilCard`; las nuevas son `fundMini` y `wayMini` (no repitas `fundCard`, que ya existe en Tu plata).
- Si la línea de abajo de la 3 o la 4 no cabe o queda rara en una cajita, no inventes otra: dejala fuera y anotalo.

**Dos variantes de las 4 cajitas:**
- **Normal:** como las cajitas de E1 de ahora, sin el enlace.
- **Compacta:** menos relleno, menos espacio entre cajitas y letra del número algo menor, para que quepan más. **Sin texto nuevo** (los rótulos siguen de dos líneas si hace falta), sin bajar de 14 px ninguna letra y sin que ningún botón baje de 44 px de alto.

Se cambian con una clase en `<body>` (por ejemplo `body.h-compacta`) para sacar las capturas de las dos. La copia queda en «normal» por defecto.

Medido por el autor en G1 a 390 × 844 (Chromium): `#untilCard` va de 475 a 709; adentro, `.sub` termina en 613; relleno de abajo 20, espacio entre cajitas 12 y barra en 764. Sin el enlace, cada cajita mide unos 158 px y dos filas terminan unos 39 px bajo la barra. En G2 las cajitas empiezan en 630. Medí vos y confirmá o corregí estos números.

### 2. Deudas arranca en carrusel
- En `maq-H1`, Deudas arranca en carrusel; hoy G1 arranca en lista. El cambio a lista sigue igual.
- En `maq-H2`, G2 ya arranca en carrusel: no cambia.

### 3. La dona de «Debés en total», más grande
Está en la hoja `shTotal()` (~l.1730–1745 de la copia de G1). Es un SVG `.ring` de 250 px de ancho (`viewBox 0 0 250 190`), con R=64 y trazo 22. El aro mide unos 150 px de diámetro, con los % afuera.

- **Referencia de tamaño:** `docs/investigacion/2026-10-05/finerd/imagenes/cap-eu-finerd-1.jpg`. Ahí la dona ocupa cerca del 75–80 % del ancho de la pantalla, tiene un aro grueso y el total en el centro. **Solo el tamaño y la proporción.** No copies colores, textos, forma de las etiquetas ni nada más de finerd.
- **Meta:** el aro de unos 270–290 px de diámetro a 390 de ancho, y que a 320 quepa sin desborde. El grosor del aro, en la misma proporción que hoy (trazo ≈ 30 % del radio de afuera). El total del centro, más grande que hoy, sin salirse del hueco y con el mismo límite de caracteres que ya maneja el código.
- **Dos variantes de etiquetas:**
  - **Afuera:** las etiquetas de % afuera del aro, como hoy, más grandes y sin chocar entre sí.
  - **Adentro:** los % dentro de cada pedazo del aro, como hace la referencia. Cada etiqueta usa el color de texto (de los tokens que ya existen) que dé más contraste con su pedazo, de día y de noche. Calculá el contraste de cada pedazo; si ninguno llega a 4,5:1, esa etiqueta va afuera, y anotalo con los números.
- Las dos variantes se cambian con una clase en `<body>` (por ejemplo `body.dona-adentro`).
- Se mantiene todo lo demás de la hoja: los colores `--ring-*` (no se cambian ni se agregan), «Otras N», la regla de mostrar % solo desde el 8 %, la animación y «reducir movimiento», la tabla y el `aria-label`.
- La dona es la misma en las dos copias: hacela en `maq-H1` y pasala igual a `maq-H2`.

## Reglas que no se rompen
- **Archivos prohibidos:**
  - No abras ningún `.xlsx`.
  - **Nunca imprimas la línea `const WEBP=`** de ningún `index.html`: usá `grep -v '^const WEBP='` o leé por rangos de líneas sin esa línea.
- **Lo que no se cambia:**
  - `:root`: sin colores nuevos.
  - El logo y la barra de 4 pestañas.
  - El arte: sin arte nuevo y sin dibujar con código (regla 8). La luna de noche todavía no existe: H2 de noche sigue con el sol.
  - Textos: nada nuevo en el diccionario.
  - Expresiones regulares: sin `(?<`.
- **Lo que tiene que cumplirse:**
  - `esc()` en todo texto del usuario.
  - Ningún desborde a 320, 360 ni 390, de día ni de noche.
  - Sin errores de consola.
  - La matemática no se toca.
- **Repo:**
  - No toques `app/`, `pruebas/`, `servidor/` ni el spec.
  - No hagas commit ni push: eso lo hace quien te encargó.
  - Sin nombres de modelos en archivos.
- Chromium: `export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome` (Playwright Python ya instalado). WebKit de Playwright también está instalado: úsalo para una captura de control de Hoy de H1 y de la dona.

## Qué entregar
1. **Capturas** (PNG, con `device_scale_factor=2`, reloj fijo `2026-10-05T15:00:00`, `loadDemo('base')`, `S.name='Wilmer'`, recorrido y consejos marcados como vistos, como en `scratchpad/g-shot.py`):
   - Hoy a 390 × 844 y a 375 × 667, de día, en H1-normal, H1-compacta, H2-normal y H2-compacta. De noche, solo a 390 × 844, en las mismas cuatro.
   - Deudas de H1 a 390 × 844, de día (arranca en carrusel).
   - La hoja de la dona a 390 × 844, de día y de noche, en las dos variantes (afuera y adentro), y a 320 × 568 de día en las dos.
   - Guardalas en `maq-H1/capturas/` y `maq-H2/capturas/`. Miralas una por una antes de entregar.
2. **Medidas propias** (guiones en `maq-H1/`):
   - Cuántas de las 4 cajitas quedan enteras sobre la barra, a 390 × 844, 390 × 664 y 375 × 667, para las cuatro variantes. Usá el criterio de `scratchpad/g-sinbajar.py`: un elemento cuenta si su rectángulo entero queda por encima de `nav.tabs`.
   - Si el pago y «Ya pagué» siguen enteros sin bajar.
   - Desbordes a 320, 360 y 390, de día y de noche.
   - Errores de consola.
   - El contraste de cada etiqueta de la dona.
   - **Cada medida tiene que poder fallar:** mostrá una vez que falla cuando tiene que fallar (por ejemplo, con un CSS que fuerce desborde).
3. **Imágenes comparativas** para la página. JPG, en `docs/investigacion/2026-10-05/finerd/imagenes/`:
   - `h-hoy-390-dia.jpg`: G1, H1-normal, H1-compacta, G2, H2-normal, H2-compacta, lado a lado, con rótulo arriba de cada una (como `g-hoy-390-dia.jpg`). Si seis quedan muy chicas, partila en dos: `h1-hoy-390-dia.jpg` y `h2-hoy-390-dia.jpg`.
   - Lo mismo a 375 × 667: `h-hoy-375x667-dia.jpg` (o `h1-` y `h2-`).
   - `h-hoy-390-noche.jpg`: las cuatro H de noche.
   - `h-dona-390.jpg`: dona de ahora, afuera y adentro, de día; y debajo, las mismas de noche.
   - `h1-deudas-390-dia.jpg`.
   - Para armarlas podés copiar el estilo de `scratchpad/g-imagenes.py`.
4. **`docs/investigacion/2026-10-05/finerd/maquetas/H1/` y `H2/`**, cada una con:
   - `NOTAS.md`, con este orden:
     1. qué es (solo lo pedido);
     2. archivo y líneas tocadas;
     3. medidas con números;
     4. lo que no cabe o no se pudo;
     5. preguntas para Wilmer;
     6. «No comprobado en iPhone ni en Safari real».
   - `index.html.patch`, contra la v7.55 sin la línea `const WEBP=`, por el mismo método que `G1/NOTAS.md`: comprobá con `patch --dry-run` que aplicado da la copia exacta.
5. **Un resumen final corto** (máximo 25 líneas): qué hiciste, los números de «sin bajar» en una tabla, el contraste de la dona, lo que no cupo y las preguntas abiertas. Sin adornos.
