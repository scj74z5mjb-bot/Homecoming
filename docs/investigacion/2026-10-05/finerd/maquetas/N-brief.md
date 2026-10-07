# Encargo N: lo que Wilmer pidió al ver la ronda M (7 oct)

## Lo que dijo Wilmer
Las decisiones están en `LENGUAJE.md`, puntos 23 a 28, con sus palabras. **Leelo entero primero.** Este encargo es **solo** eso. Lo que no esté acá va como pregunta en NOTAS.

## Base
- **Scratchpad:** `/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad`.
- **Copia de trabajo:** `cp -r scratchpad/maq-M scratchpad/maq-N`. M ya trae los arreglos de su revisión.
- **Para buscar:** solo en `grep -v '^const WEBP=' maq-N/app/index.html > maq-N/index.sinwebp.html`. **La línea `const WEBP=` nunca se imprime:** ya se escapó cuatro veces. Nunca uses `grep`, `cat`, `head`, `sed -n` ni `awk` sobre un `index.html` real, ni imprimas el `src` de las imágenes del DOM.
- **Para editar:** Python, con reemplazos exactos (cada texto aparece una vez).
- **Notas y guiones de M, para copiar el cómo:**
  - `maquetas/M/NOTAS.md` y `maquetas/M/REVISION.md`;
  - `scratchpad/maq-M/guiones/` (del constructor) y `scratchpad/rev-M/` (del revisor; usá estos para medir).

## Qué construir
1. **Barras a 18 px** (punto 23), en el camino, el ahorro de Tu plata y el álbum. Queda por defecto; sin variantes.
2. **«Ya pagué» = yp-3 por defecto** (punto 24). Las otras variantes (`yp-1`, `yp-2`) se pueden quitar. La frase no se elige todavía: dejá la que tiene yp-3 (F4) y anotá que es falsa con comisión (ver `M/NOTAS.md` §10 b).
3. **Deudas: dos tarjetas** (punto 25).
   - «Tu plan» queda en una tarjeta: el pago al mes, tus pagos, lo de más, el orden y sus botones.
   - «Cuánto va a cada deuda este mes» pasa a una tarjeta aparte, debajo.
   - Mismo contenido, sin texto nuevo. Medí cuánto mide cada tarjeta a 390.
4. **Color de las cajitas de las hojas** (punto 27).
   - Hoy son celestes (`--accent-soft`) en «Sus datos» del gasto del año, yp-3 y las demás hojas con cajitas.
   - Hacé **3 opciones**, cada una con una clase en `<body>` (`caja-1`, `caja-2`, `caja-3`), **solo con tokens que ya existen en `:root`**. No inventes colores nuevos: eso pide aprobación.
   - Ideas, no órdenes:
     - blanca con borde fino, como las cajitas de Hoy;
     - sin fondo, solo líneas que separan (como una lista);
     - el durazno o el tono cálido que ya exista en los tokens.
   - Probá cada una de día y de noche.
   - **Medí el contraste** del rótulo y del número de la cajita contra su fondo: 4,5:1 o más.
   - **El botón «Cambiar» del gasto del año choca con las cajitas:** arreglalo en las tres opciones. Por ejemplo: más espacio arriba de la cuadrícula, o «Cambiar» en la línea del título «Sus datos» con su alto completo de 44 px, sin pisar nada.
5. **Ajustes más corta** (punto 26).
   - Medí el alto de la página de M a 390 (es el «antes»).
   - **Obligatorio:** «Datos de ejemplo» pasa a ser **una fila** que abre su propia pantalla, con la lista y el aviso del respaldo. Usá la misma forma en que Ajustes ya es pantalla en la v7.57.
   - Además, hacé **2 propuestas** para acortar más (`aj-1` y `aj-2`) y explicá cada una en NOTAS:
     - `aj-1`: solo lo obligatorio;
     - `aj-2`: lo obligatorio, más agrupar «Tu respaldo» y «Archivos» en filas que abren su pantalla, o lo que vos propongas con la misma idea.
   - Lo que pide escribir un valor sigue abriendo su hojita, como ahora.
   - Medí el alto con cada una.
6. **Flechitas en filas con botón** (punto 28; «Pagos de este mes» y cualquier otra fila con pastilla o botón).
   - Antes, mirá cómo lo resuelven las guías. La Human Interface Guidelines de Apple se lee con `curl` en `developer.apple.com/design/human-interface-guidelines/…`; buscá «disclosure indicator» y las filas con botón o accesorio. Material 3, si abre.
   - Escribí en NOTAS lo que dicen, con la cita y la URL.
   - Hacé **2 opciones** (`fl-1` y `fl-2`). Por ejemplo:
     - la flechita en la misma línea del nombre, a la derecha y centrada en la fila, con la pastilla en otro lugar;
     - o sin flechita, con el nombre tocable.
   - Lo que pidió Wilmer: «¿no debería ser en la misma línea del texto pero a la derecha?». Una de las dos opciones tiene que ser eso.

## No tocar
- La bienvenida, el tarrito y el camino.
- `:root`, sin colores nuevos.
- Sin arte nuevo ni dibujado con código (regla 8).
- Sin `(?<`.
- `esc()` en todo lo que escribe el usuario.
- La matemática.
- Sin textos nuevos, salvo lo que haga falta para la pantalla de «Datos de ejemplo». Lo nuevo va con clave `px_` en español y en inglés, con voseo.
- `app/`, `pruebas/`, `servidor/` y el spec del repo.
- Sin commit, sin nombres de modelos y sin abrir ningún `.xlsx`.

## Medidas (cada una tiene que poder fallar; mostralo una vez)
- **Desbordes, letra de 14 px o más y botones de 44 × 44 px o más** (los de moneda de 35,5 px ya son pregunta):
  - en Deudas, «Sus datos» del gasto del año, yp-3, Ajustes (aj-1 y aj-2), la pantalla de ejemplos y «Pagos de este mes» (fl-1 y fl-2);
  - con las tres opciones de cajitas;
  - a 320, 360, **384, 390 y 414** (en Costa Rica los anchos más comunes son 414 y 384–385 px, según StatCounter);
  - de día y de noche.
- **Contraste de las cajitas** (punto 4).
- **Flechitas:** dónde termina cada una a 390 y a 414.
- **Hoy con las barras del iPhone:** `:root{padding-top:47px!important} nav.tabs{padding-bottom:calc(6px + 34px)}` a 390 × 844.
- **Paridad del diccionario, toques de Ajustes y consola sin errores.**
- **WebKit** (`/opt/pw-browsers/webkit-2359`): una captura de control de Ajustes y de yp-3.

## Entrega
1. **Imágenes `n-*.jpg`** en `docs/investigacion/2026-10-05/finerd/imagenes/`, con antes (M) y después, máximo 3 columnas y rótulo arriba. Miralas una por una.
   - `n-deudas.jpg`: página entera, partida si hace falta.
   - `n-cajitas.jpg`: las 3 opciones en «Sus datos» y en yp-3, de día; otra de noche si cabe.
   - `n-ajustes.jpg`: M, aj-1, aj-2 y la pantalla de ejemplos, página entera.
   - `n-flechas.jpg`: «Pagos de este mes» con M, fl-1 y fl-2.
   - `n-barras.jpg`: las tres barras a 18 px.
2. **`docs/investigacion/2026-10-05/finerd/maquetas/N/NOTAS.md`**, con:
   - qué es;
   - lo construido, punto por punto;
   - las variantes;
   - lo que dicen las guías sobre las flechitas;
   - las medidas;
   - los textos nuevos;
   - lo que no se pudo;
   - las preguntas para Wilmer;
   - «No comprobado en iPhone ni en Safari de iOS».
   
   Al lado va `index.html.patch` contra `maq-v757/index.sinwebp.html`, comprobado con `patch --dry-run` y `cmp`. La línea WEBP tiene que tener el mismo md5.
3. **Resumen final** de 15 líneas como máximo.
