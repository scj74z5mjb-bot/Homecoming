# Página (artefacto) de la investigación finerd

Artefacto privado de Wilmer: https://claude.ai/artifact/Kw4cUxcE3Uzg1FNuaQTcmX («finerd y Homecoming»). Sale de `../para-wilmer.md` y `../A5-camino-por-correo.md`; 19 imágenes de `../imagenes/` como data URIs (≈1,5 MB).

Cómo se rehace (desde una carpeta de trabajo, no en el repo):
1. `python imgs.py` → `imgs.json` (lee `../imagenes/`, reduce a 900 px, JPEG 72; recorta en la copia la línea del esquema `a2-camino-portapapeles.png` que nombraba al asistente que lo dibujó).
2. `python build.py` → `finerd-y-homecoming.html` (texto de la página dentro del script, con `estilo.css` y `visor.js`).
3. `python verificar.py` (19 imágenes con pie, sin «7 oct», sin nombres de modelo, sin doctype, tokens en los tres bloques) y `python prueba_visor.py` (Chromium a 390/360/320, claro y oscuro: sin scroll horizontal ni errores de consola).
4. Publicar con el tool Artifact a la misma URL (`url` del artefacto, misma ruta de archivo). Cada cambio de texto se hace en `build.py`, no en el HTML.

Lo armó un agente el 6 oct a partir de los dos archivos fuente; revisado con `revisor-entrega` antes de dárselo a Wilmer (`../escepticos/revisor-entrega-5.md`). No comprobado en iPhone ni en el visor de la app de Claude.
