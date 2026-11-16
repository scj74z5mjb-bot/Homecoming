# Para App: ícono nuevo de la pantalla de inicio (29 oct 2026)

**Decisión:** Wil tocó «A · H de la app, fondo papel» el 29 oct a las 21:49:22Z (3:49 p. m. CR). Antes había escrito (20:57:29Z): «el que tenemos me gusta, que es esta H abstracta». Fila ICONO-A en `docs/DECISIONES.md`.

**Qué es A:** la misma marca del encabezado de la app (`.brand i`: barra índigo #304DB5 y puerta albaricoque #F1B38C), dibujada con el CSS real en Chromium, sobre papel #F6F1E7. Reemplaza al logo 01 (la «h» serif con puerta) solo como ícono.

## Archivos (en `docs/investigacion/2026-10-29/icono/final/`, rama Diseño, y en la carpeta del project `diseno/icono-29oct/final/`)
| Archivo | Tamaño | Para qué |
|---|---|---|
| `icon-180-v2.png` | 180×180 | `apple-touch-icon` (iPhone) |
| `icon-192-v2.png` | 192×192 | `rel=icon` y manifest |
| `icon-512-v2.png` | 512×512 | manifest |
| `icon-maskable-512-v2.png` | 512×512 | manifest, `purpose: maskable` (marca más chica: cabe en el círculo del 80 %, radio 0,277 de 0,40) |

Todos RGB, sin transparencia (iOS pinta de negro lo transparente). La prueba `rayita.py` da 0 píxeles sueltos en los dos dibujos de 1024.

## Pasos
1. **Regla 1 antes del código:** el spec, `CLAUDE.md` («Logo 01: la «h» con la puerta») y `docs/DECISIONES.md` §8 («ninguna lo reemplaza») dicen que el ícono es el logo 01. Diseño ya anotó ICONO-A en DECISIONES; App actualiza el spec y CLAUDE.md.
2. Copiar los 4 PNG a `app/icons/`. **Nombres nuevos (`-v2`)** a propósito: el service worker sirve `./icons/*` desde el caché primero, y un nombre nuevo evita que un teléfono siga con el viejo.
3. Cambiar las referencias:
   - `app/index.html`: `<link rel="apple-touch-icon" href="icons/icon-180-v2.png">` y `<link rel="icon" href="icons/icon-192-v2.png">` (líneas 12 y 13 en v7.80.x).
   - `app/manifest.webmanifest`: los tres `src` a `-v2`.
   - `app/sw.js`: la lista `CORE` a `-v2` y subir `CACHE` (regla 3).
   - `guia.html`, `encuesta.html` y `presupuesto.html` no usan íconos (comprobado en beta-prueba).
4. Los PNG viejos se pueden dejar en `app/icons/` hasta la beta (no estorban); borrarlos es aparte.
5. Prueba que puede fallar: que el HTML, el manifest y `CORE` no nombren ningún `icon-*.png` sin `-v2`, y que cada `src` exista en `app/icons/`.

## Lo que Wil tiene que hacer en el iPhone
iOS guarda el ícono cuando se agrega a la pantalla de inicio y no lo cambia después. Con la versión nueva en beta-prueba: mantener presionado el ícono → Eliminar app → Quitar de la pantalla de inicio; abrir beta-prueba en Safari → Compartir → Agregar a inicio. **Ojo:** si la app guarda datos en ese ícono, quitarlo puede borrarlos en iOS (cada app agregada tiene su propio almacenamiento). En beta-prueba son datos de prueba; con `beta` (datos reales) hay que exportar antes.

## No comprobado
Nada se vio en un iPhone real. Las fotos de pantalla de inicio son una imitación (fondo, tamaño 62 pt, esquina 0,2237), no iOS. La marca sola puede leerse como una «b»; Wil la eligió viéndola así.
