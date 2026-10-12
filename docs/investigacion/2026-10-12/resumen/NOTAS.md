# «Resumen del lunes» (12 oct): la página de entrega del día

Una página con nueve bloques para que Wilmer decida viendo: cada cambio con su captura (Antes y Después, de día; la de noche plegada), una marca rápida («Bien» o «Cambiar»; «Va la recomendada» u «Otra cosa» en las preguntas) y una caja para comentar. La barra fija «Copiar mis comentarios (N)» junta marcas y cajas, cada una con su rótulo, en texto plano y en el orden de la página; la salida empieza con la línea «Resumen del lunes 12 oct». **Nada publicado.** Sin commit ni push. Solo se escribió en esta carpeta y en `$SP/resumen/`.

Segunda ronda (arreglos del revisor independiente): bloque 3 con el texto único y sin caja ni marcador; el enlace de la hoja del ingreso ya va puesto (`https://claude.ai/artifact/NGpVkqW1bHEVoT2J7hNrXm`); las dudas de §10 salen tal cual de NOTAS; «Sin recomendación escrita todavía» donde no hay; PM6 y la duda 7 con las dos propuestas juntas; los botones de W6; los 19 bloques de prompts; los detalles menores.

## Qué trae
| Bloque | Qué | Cajas |
|---|---|---|
| 1 Maqueta O cerrada | 13 cambios con captura (O3c, O4c, O6c, S1b, W23, W2, W4, W6, W7, W8, W11, W19, N58-5), lo que ya estaba en O, lo que es de la app, las dudas de §10 (hoy 13) | 26 |
| 2 Hoja del ingreso | una línea por opción, recomendación A, enlace a su página | 0 (están en esa página) |
| 3 Maqueta del PRO | el texto único (en `build.py`, `TEXTO_PRO`) | 0 |
| 4 Prompts de la casa | 13 prompts (P0 a P12), qué adjuntar, 6 preguntas y los 19 bloques en orden, cada uno con «Copiar» | 6 |
| 5 Plan de las maquetas a la app | 43 puntos en 6 fases, 7 choques, 17 decisiones del plan y 3 de X1 | 20 |
| 6 Instrucciones personales | el bloque con «Copiar», ¿con enlaces o sin?, C.1 y C.2 | 3 |
| 7 Mensaje para el chat de la app | el mensaje con «Copiar» | 1 |
| 8 W52 | ¿sacar también `a1578a43/`? | 1 |
| 9 Lo que pediste copiar | prompt de la luna, 3 bloques de la balanza (cada uno con «Copiar»), 56 frases en 3 listas | 4 |

Total: 61 cajas, 45 de ellas con marcas rápidas. 60 capturas (JPG tal cual de `docs/investigacion/2026-10-05/finerd/imagenes/o4-*.jpg`), sin base64. `index.html` pesa unos 170 KB y es ASCII puro.

## Cómo se rearma
```
export SP=/tmp/claude-0/-home-user-Homecoming/<sesión>/scratchpad CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
python build.py              # $SP/resumen/pagina/index.html y $SP/resumen/pagina/imagenes/ (solo las 60 que usa)
python probar.py             # 32 pruebas y sus sabotajes (≈ 4 min); --sin-sabotaje, --solo=nombre
```
El enlace de la hoja del ingreso es la variable `ENLACE_INGRESO` de `build.py` (por defecto, el publicado; también se puede pasar por entorno). Ya no hay marcadores `__…__` en la página.

Publicar: `index.html` más la carpeta `imagenes/` (rutas relativas, `imagenes/o4-...jpg`).

Los textos de cada «Copiar» los lee `build.py` de los archivos fuente en cada armado (no están copiados a mano):
- instrucciones: primer bloque de código de `instrucciones-wilmer.md`;
- mensaje: lo que viene después de la línea `---` de `mensaje-chat-app.md`;
- los 19 bloques de P0 a P12 de `prompts-casa.md` (sin el plan B), cada uno con su título y lo que el archivo dice justo antes;
- luna: la cita (líneas con `>`) de `prompt-ventana-luna.md`;
- balanza: los tres bloques de `arte/prompts/plan-v753.md`;
- frases: `frases-consejos-v757.md` (22 consejos, 19 «¿Sabías que…?», 15 «para vos»).

Los tamaños de ESTADO y DECISIONES (bloque 6) y los de `a1578a43/` (bloque 8) se miden en cada armado. Las dudas se leen de `NOTAS.md` de la maqueta O en cada armado: si NOTAS suma una duda, sale sin recomendación; si cambia un texto, hay que volver a armar.

## Pruebas (32, cada una vista fallar con un sabotaje)
Desborde a 320, 360 y 390 con margen de 16 px; toques de 44 px; letra de 14 px (16 px en las cajas); consola limpia de día y de noche; nada de otro origen; las 60 imágenes (nombres, carpeta, md5 contra el original) y que cargan por http; cajas por bloque; marcas; «Copiar» junta todo en orden (se escribe a propósito en orden inverso) y empieza con «Resumen del lunes 12 oct»; si copiar falla queda seleccionado; los 25 bloques «Copiar» copian el texto exacto del archivo (extraído con otro código que el de `build.py`); los 19 prompts en orden y con su título; las 56 frases contra el archivo; el enlace de la hoja del ingreso; el texto del bloque 3 y que no tiene caja; los botones de W6; los textos de los arreglos menores (7,6 MB, 47,8 KB, X1, W21, el enlace de O, T8); las dudas contra NOTAS y «Sin recomendación escrita todavía»; sin recursos externos ni base64; sin nombres de modelos; noche y `data-theme` en los dos sentidos; contrato (título, tokens, fondo del body, colores solo de la app, ASCII, menos de 200 KB); citas; «No comprobado en…» al final; cobertura (códigos, fases, choques, títulos); Antes/Después; recordar al recargar; sin `localStorage`; `localStorage` con datos raros; barra fija.

**Lo que las pruebas no hacen:** miran estructura, cuentas, citas y copias exactas; no comprueban que cada tarjeta diga lo que dice NOTAS ni que la captura corresponda: eso lo comprobó a mano el revisor (7 cambios y los 15 pares de capturas). Excepción: el texto de las dudas sí se compara con NOTAS (prueba `dudas_notas`).

## Skills (regla 11)
- Usado: `artifact-design` (título de 3 palabras, tokens en `:root` con modo oscuro de las dos formas, fondo del body, sin recursos externos, margen de 16 px).
- No aplicaban: `dataviz` (no hay gráficos de datos; las fases van en una lista con su número) y `artifact-capabilities` (lo que se escribe vive solo en el navegador de quien abre la página y se copia a mano).

## Decisiones de diseño mías (para que el director las vea)
- **Antes/Después con selector** en el teléfono (se ve una captura a la vez, se alterna con un toque) y lado a lado desde 760 px. En W6 los botones se llaman «La nueva» / «Como hoy» en la hoja y «Antes» / «Después» en el panel (el panel sí es un antes y después).
- **Marcas rápidas** además de la caja («lo califico», Wilmer, W37). Son opcionales; si el director no las quiere, se sacan de `item()` en `build.py`.
- La página usa `loading="lazy"`: las capturas se bajan al llegar a ellas.

## Para el director: lo que encontré
1. **Sin recomendación escrita:** dudas 2, 6, 8, 9, 11 y 12 de §10 y PM4, PM11, PM12 y PM13 del plan. La duda 3 trae la propuesta del plan (l. 441) marcada; las 1, 4, 5, 7 y 10 traen la del plan (5c, 5c, PM15, C19 y C18, C5).
2. **El plan no tiene PM8**: su lista salta de PM7 a «S1» y a PM9. La página usa los códigos del plan: 17 decisiones más 3 de X1.
3. **NOTAS de la maqueta O tiene cambios sin commit de otro agente** (hay una duda 13, «Redondeado» siempre baja a la centena; el cierre de la hoja de S1b cambió; hay un texto nuevo en el recorrido). La página toma las dudas del archivo al armar: hoy salen 13, y la 13 sin recomendación. El texto de la tarjeta de S1b ya no cita el cierre de la hoja (dice «mirá la captura»), porque está cambiando. Las 60 capturas siguen siendo las del commit 6a60b16: si ese agente las vuelve a sacar, hay que armar de nuevo.
4. **La desventaja «Hacienda ve quién usa la app»** está en X1-a, opción (c) (el teléfono le pide directo a Hacienda), que es donde la dice el documento. No está en X1-c (el «cuándo»).
5. **`a1578a43/`:** 521 archivos `.md` y 7,6 MB (suma del tamaño de los archivos; el disco marca 9,1 MB). Tiene un solo mensaje de Wilmer (`mensaje-wilmer-k-d1.md`). No es evidente que sea «lo mismo» que `8abb48eb/`; no la revisé archivo por archivo.
6. **El mensaje para el chat de la app, copiado tal cual, nombra el producto de la terminal (dos palabras, la segunda es «Code») y, una vez, al asistente por su nombre**, y menciona la línea `const WEBP=` solo como texto (pide no tocarla). Los bloques «Copiar» no se editan; la prueba de nombres de modelos deja pasar ese nombre solo dentro de esos bloques.
7. **S1b**: la hoja de la maqueta muestra dos números (₡1,376 y ₡1,300); el plan (5c) propone que la hoja muestre solo el redondeado. Está en la duda 1.
8. Dos citas de Wilmer traían nombres de modelos y no se usaron (W52 se cita solo hasta «…en conjunto con el director»; la de W17 no se usó).

## No comprobado
- **iPhone, Safari de iOS, visor de claude.ai.** Todo se probó en Chromium (Playwright) a 320, 360, 390 y 1100 px, de día y de noche.
- El botón «Copiar» con el portapapeles real del iPhone (en Chromium se leyó con permiso de lectura; si el navegador lo niega, queda el texto seleccionado, probado con un portapapeles que falla).
- Que el visor deje cargar las capturas relativas (`imagenes/…`): se probó con http local.
- Que las capturas lazy se bajen rápido en 4G: 60 JPG, unos 3,8 MB en total (de a una o dos por pantalla).
- Revisión independiente de esta segunda ronda: no la pasé; desde aquí no se puede lanzar otro agente. Las pruebas las escribió quien armó la página (los textos esperados salen de las fuentes con código aparte).
