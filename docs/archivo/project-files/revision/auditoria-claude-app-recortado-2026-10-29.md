# Homecoming — instrucciones para Claude

El spec `docs/HOMECOMING-v7-SPEC.md` es la fuente de verdad del producto. El estado de hoy está en `docs/MEMORIA-CORTA.md`, `docs/ESTADO.md` y el handoff más nuevo de `docs/handoff/`. Los pendientes viven en `docs/PENDIENTES.md` de `claude/tablero`.

## Qué es
App de finanzas personales (PWA) para Costa Rica. Muestra la deuda en horas de vida (deuda ÷ (salario ÷ 173)), arma un plan para pagarla (bola de nieve o avalancha) y un ahorro de emergencia. Público: personas sin educación financiera. **La simpleza es el secreto del producto.** Todo vive en el teléfono del usuario (localStorage).

## Estructura
- `app/` — lo que se publica. `index.html` es autocontenido (CSS, JS, textos ES/EN y arte en base64). `sw.js` es el service worker. `netlify.toml` publica `app/`.
- `docs/` — spec, estado, handoffs, investigación.
- `arte/aprobadas/` — ilustraciones finales. `arte/referencias-stickers/` — referencias para el arte.
- `pruebas/` — scripts Playwright.
- `servidor/boveda.mjs` — servidor del respaldo cifrado (spec 6j); `netlify/functions/sync.mjs` lo publica; `servidor/local.mjs` es la misma lógica para las pruebas.

## Reglas que no se rompen
1. **El spec se actualiza antes que el código.** Todo cambio visual o de comportamiento se propone y Wilmer lo aprueba. Lo que espera su respuesta va detrás de un interruptor con el valor de hoy.
2. **Nunca borrar ni sobreescribir lo que funciona.** Un commit por cambio, mensaje en español. Lo que está en rojo va en `proto/vNNN-wip`, no en la rama que se revisa.
3. **Cada versión sube el caché** en `app/sw.js` (`homecoming-v7.N`); si no, los teléfonos siguen con la versión vieja.
4. **Nada de expresiones regulares con lookbehind `(?<`**: rompen Safari viejo y tumban toda la app.
5. **Todo texto que escribe el usuario se escapa con `esc()`** antes de ir a pantalla como HTML. No en CSV, calendario ni `textContent`.
6. **Toda frase visible va en el diccionario I18N en español y en inglés** (paridad 1:1). Nada de frases armadas con pedazos.
7. **El código no dibuja ilustraciones.** El arte lo genera un modelo de imagen con prompt y referencias; el código solo integra, convierte a noche y verifica. Arte nuevo solo con el sí de Wilmer a esa imagen. Antes de cambiar una clave del mapa `WEBP`, buscá todos sus usos.
8. **No copiar el contorno de las etiquetas de Chiquita** (marca registrada).
9. **La matemática es lo más importante.** `simulate` tiene que coincidir con `pruebas/mathcheck.py`, cuyo modelo sale del spec, no del código.
10. **Ningún entregable llega a Wilmer sin revisión independiente:** una prueba que pueda fallar, vista fallar con el error que busca, y el revisor de `.claude/agents/revisor-entrega.md`. Lo que no se comprobó en el lugar real se dice: «no comprobado en iPhone / Safari / visor de claude.ai». Lo arriesgado va primero a un enlace de prueba aparte.

## Diseño (no cambiar sin aprobación)
- Dos paletas que no se mezclan. Arte generado: tinta #252B3A, índigo #304DB5, celeste #DBE5F1, albaricoque #F2A97E, durazno #F8DCC8, papel #F6F1E7. Interfaz: los tokens CSS de `app/index.html` (por ejemplo `--apricot` es #F1B38C).
- Todo funciona en claro y oscuro. Formularios: filas de dos campos alineadas abajo, nada fuera de pantalla a 440, 390, 360 y 320 px. Tocar el tema o recargar nunca saca al usuario de la bienvenida ni del armado del plan.

## Pruebas
- Antes de subir: **todos** los `pruebas/*test.py` y `*check.py`. `comm -23` entre `ls pruebas/*test.py pruebas/*check.py` y lo corrido tiene que salir vacío. Una prueba que falla a veces se investiga hasta la causa.
- Antes de cada commit: `grep` en `pruebas/` de cada texto, selector o función que tocás, y esas pruebas se ponen al día en el mismo commit.
- Muchas pruebas imprimen JSON y no usan `assert`: salir con código 0 no alcanza. Leé cada valor y que no haya errores de consola.
- Chromium del contenedor: `export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome` (sin eso, Playwright busca otra versión y falla).
- Las pruebas de medidas se corren también con `FONTCONFIG_FILE=$PWD/letra-angosta.conf` desde `pruebas/`. Nunca `FONTCONFIG_FILE` vacío. La letra de Apple no está: lo último lo mira Wilmer en su iPhone.
