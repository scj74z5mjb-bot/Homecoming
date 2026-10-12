# «Resumen del lunes» (12 oct): la página de entrega del día

Una página con nueve bloques para que Wilmer decida viendo: cada cambio con su captura (Antes y Después, de día; la de noche plegada), una marca rápida («Bien» o «Cambiar»; «Va la recomendada» u «Otra cosa» en las preguntas) y una caja para comentar. La barra fija «Copiar mis comentarios (N)» junta marcas y cajas, cada una con su rótulo, en texto plano y en el orden de la página. **Nada publicado.** Sin commit ni push. Solo se escribió en esta carpeta y en `$SP/resumen/`.

## Qué trae
| Bloque | Qué | Cajas |
|---|---|---|
| 1 Maqueta O cerrada | 13 cambios con captura (O3c, O4c, O6c, S1b, W23, W2, W4, W6, W7, W8, W11, W19, N58-5), lo que ya estaba en O, lo que es de la app, 12 dudas | 25 |
| 2 Hoja del ingreso | una línea por opción, recomendación A, enlace `__ENLACE_INGRESO__` | 0 (están en esa página) |
| 3 Maqueta del PRO | marcador `__PRO__` | 1 |
| 4 Prompts de la casa | 13 prompts (P0 a P12), qué adjuntar, P1 con «Copiar», 6 preguntas | 6 |
| 5 Plan de las maquetas a la app | 43 puntos en 6 fases, 7 choques, 17 decisiones del plan y 3 de X1 | 20 |
| 6 Instrucciones personales | el bloque con «Copiar», ¿con enlaces o sin?, C.1 y C.2 | 3 |
| 7 Mensaje para el chat de la app | el mensaje con «Copiar» | 1 |
| 8 W52 | ¿sacar también `a1578a43/`? | 1 |
| 9 Lo que pediste copiar | prompt de la luna, 3 bloques de la balanza (cada uno con «Copiar»), 56 frases en 3 listas | 4 |

Total: 61 cajas, 44 de ellas con marcas rápidas. 60 capturas (JPG tal cual de `docs/investigacion/2026-10-05/finerd/imagenes/o4-*.jpg`), sin base64.

## Cómo se rearma
```
export SP=/tmp/claude-0/-home-user-Homecoming/<sesión>/scratchpad CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
python build.py              # $SP/resumen/pagina/index.html y $SP/resumen/pagina/imagenes/ (solo las 60 que usa)
python probar.py             # 27 pruebas y sus sabotajes (≈ 3 min); --sin-sabotaje, --solo=nombre
```
Para completar los marcadores antes de publicar (sin tocar el código):
- `ENLACE_INGRESO=https://... python build.py` reemplaza `__ENLACE_INGRESO__` (queda como `href` del bloque 2).
- `PRO_HTML=/ruta/pro.html python build.py` reemplaza `__PRO__` por ese HTML (ruta absoluta).
- O, ya armada la página, reemplazar el texto `__ENLACE_INGRESO__` (una vez) y `__PRO__` (una vez) en `index.html`.

Publicar: `index.html` más la carpeta `imagenes/` (rutas relativas, `imagenes/o4-...jpg`). `index.html` pesa unos 150 KB y es ASCII puro.

Los textos de cada «Copiar» los lee `build.py` de los archivos fuente en cada armado (no están copiados a mano):
- instrucciones: primer bloque de código de `instrucciones-wilmer.md`;
- mensaje: lo que viene después de la línea `---` de `mensaje-chat-app.md`;
- P1: el bloque de «## P1.» de `prompts-casa.md`;
- luna: la cita (líneas con `>`) de `prompt-ventana-luna.md`;
- balanza: los tres bloques de `arte/prompts/plan-v753.md`;
- frases: `frases-consejos-v757.md` (22 consejos, 19 «¿Sabías que…?», 15 «para vos»).

Las citas de Wilmer se comprueban contra su archivo al armar (si una no está, el armado se detiene). Los números de las fases, los códigos de las decisiones y de los cambios se comprueban en las pruebas contra el plan y contra las NOTAS de la maqueta O.

## Pruebas (27, cada una vista fallar con un sabotaje)
Desborde a 320, 360 y 390 con margen de 16 px; toques de 44 px; letra de 14 px (16 px en las cajas); consola limpia de día y de noche; nada de otro origen; las 60 imágenes (nombres, carpeta, md5 contra el original) y que cargan por http; cajas por bloque (cuenta sacada de las fuentes); marcas; «Copiar» junta todo en orden (se escribe a propósito en orden inverso); si copiar falla queda seleccionado; los 7 bloques «Copiar» copian el texto exacto del archivo (extraído con otro código que el de `build.py`); las 56 frases contra el archivo; marcadores `__ENLACE_INGRESO__` y `__PRO__` en su lugar, y que se reemplazan al armar con las variables; sin recursos externos ni base64; sin nombres de modelos; noche y `data-theme` en los dos sentidos; contrato (título, tokens, fondo del body, colores solo de la app, ASCII, menos de 200 KB); citas y frases de la fuente; «No comprobado en…» al final; cobertura (códigos, dudas, fases, choques, títulos); Antes/Después; recordar al recargar; sin `localStorage`; `localStorage` con datos raros; barra fija.

## Skills (regla 11)
- Usado: `artifact-design` (título de 3 palabras, tokens en `:root` con modo oscuro de las dos formas, fondo del body, sin recursos externos, margen de 16 px).
- No aplicaban: `dataviz` (no hay gráficos de datos; las fases van en una lista con su número) y `artifact-capabilities` (lo que se escribe vive solo en el navegador de quien abre la página y se copia a mano).

## Decisiones de diseño mías (para que el director las vea)
- **Antes/Después con selector** en el teléfono (se ve una captura a la vez, se alterna con un toque) y lado a lado desde 760 px. Así cada cambio ocupa una pantalla en vez de dos.
- **Marcas rápidas** además de la caja («lo califico», Wilmer, W37). Son opcionales; si el director no las quiere, se sacan de `item()` en `build.py`.
- La página usa `loading="lazy"`: las capturas se bajan al llegar a ellas.

## Para el director: lo que encontré
1. **7 de las 12 dudas de §10 no traen recomendación en las NOTAS** (2, 3, 6, 8, 9, 11, 12). Dicen «no está en el archivo» y no tienen marca. Las que sí: 1, 4, 5, 7 y 10 (las saqué del plan: 5c, PM15, C19 y C5).
2. **El plan no tiene PM8**: su lista de decisiones salta de PM7 a «S1» (textos de 5c) y a PM9. La página usa los códigos del plan. Son 17 decisiones del plan más 3 de X1.
3. **`a1578a43/` no es evidentemente «lo mismo» que `8abb48eb/`**: tiene 521 archivos `.md` (9,1 MB) y un solo mensaje de Wilmer (`mensaje-wilmer-k-d1.md`), no un registro de 93. No la revisé archivo por archivo; la página lo dice así y no da recomendación.
4. **El mensaje para el chat de la app, copiado tal cual, nombra el producto de la terminal (dos palabras, la segunda es «Code») y, una vez, al asistente por su nombre**, y menciona la línea `const WEBP=` solo como texto (pide no tocarla). Los bloques «Copiar» no se editan; la prueba de nombres de modelos deja pasar ese nombre solo dentro de esos bloques.
5. **S1b**: la hoja de la maqueta muestra dos números (₡1,376 y ₡1,300); el plan (5c) propone que la hoja muestre solo el redondeado. Está en la duda 1.
6. **W6**: «Antes» es la hoja nueva (la única que había) y «Después» es «Como hoy»: no es un antes y después de la misma hoja. La página lo aclara en el pie de cada captura.
7. Dos citas de Wilmer traían nombres de modelos y no se usaron (W52 se cita solo hasta «…en conjunto con el director»; la de W17 no se usó).

## No comprobado
- **iPhone, Safari de iOS, visor de claude.ai.** Todo se probó en Chromium (Playwright) a 320, 360, 390 y 1100 px, de día y de noche.
- El botón «Copiar» con el portapapeles real del iPhone (en Chromium se leyó con permiso de lectura; si el navegador lo niega, queda el texto seleccionado, probado con un portapapeles que falla).
- Que el visor deje cargar las capturas relativas (`imagenes/…`): se probó con http local.
- Que las capturas lazy se bajen rápido en 4G: 60 JPG, unos 3,8 MB en total (de a una o dos por pantalla).
- Cómo se ve el marcador `__PRO__` ya completado: depende de lo que ponga el director.
- Revisión independiente (regla 12): no la pasé; desde aquí no se puede lanzar otro agente. Las pruebas de la página las escribió quien la armó (los textos esperados salen de las fuentes con código aparte).
