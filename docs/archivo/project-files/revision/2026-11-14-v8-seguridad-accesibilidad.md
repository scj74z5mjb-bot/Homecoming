# v8 · seguridad y accesibilidad antes de la beta

14 nov 2026, 08:40Z (02:40 CR). Rama `claude/project-thread-lni42k` en **acbce98b**. Solo lectura: no toqué archivos del repo, ni commit, ni push.
Guiones y salidas: `revision/2026-11-14-v8-seg-acc-guiones/` (piden axe-core 4.10.2 en `../ax/node_modules`; los corrí desde el scratchpad).

## Veredicto

**Nada bloquea la beta.** Hay 3 arreglos de accesibilidad y 3 de seguridad para después. Ninguno expone datos. El más serio es A3 (nivel A).

| # | Hallazgo | Clase | Dónde (fuente → index.html) | Arreglo propuesto |
|---|---|---|---|---|
| A3 | Bienvenida «Objetos flotando»: la franja se desliza **sin fin** al lado del título y los botones, sin pausa. Falla **WCAG 2.2.2 (nivel A)**. Solo la apaga «Reducir movimiento» del sistema, que no cuenta para 2.2.2. Lo halló el revisor. | Después, antes de abrir la beta a más gente | `v8/js/15-bienvenida-flotando.js:107` (`linear infinite`), `v8/css/34-bienvenida-flotando.css:55` | Que pare sola a los 5 s, o un botón de pausa. Toca un diseño aprobado (fila 28): decide Wil. |
| A1 | «Ver con datos de ejemplo» (bienvenida, de día): blanco sobre vidrio da **4,39:1** en promedio y **4,15:1** en el punto más claro (revisor); pide 4,5:1 (texto 16 px, 600). De noche, 5,51:1. | Después, antes de abrir la beta a más gente | `v8/css/34-bienvenida-flotando.css:5` (`--fl-vidrio:rgba(255,255,255,.14)`) → `app/index.html:2092` | Vidrio de día a `.10` (4,52:1 en el punto más claro; `.12` no alcanza). Es cambio visual: lo aprueba Wil. Volver a medir en el punto más claro. |
| A2 | «Cuánto del camino llevás» (Progreso) mide **400 × 34 px**. Pasa el mínimo de WCAG 2.2 AA (24 px), no los 44 px que pidió la directora (guía de Apple). | Después | `v8/css/01-corredor.css:75` (`min-height:0`) → `app/index.html:992` | `min-height:44px` con `padding-block:5px`. Cambia el alto de la franja: lo ve Wil. |
| S1 | Sin **CSP**. Hoy no hay XSS (ver abajo), pero si un día se cuela uno, nada impide sacar los datos de localStorage. | Primera semana | `netlify.toml:9-14` | Agregar `Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'`. `connect-src 'self'` e `img-src` sin dominios de afuera cortan la salida de datos aunque el script sea inline. El revisor lo probó en Chromium: 0 violaciones en la bienvenida, 56 hojas, CSV, `/api/cal`, encuesta y guía; el service worker sigue activo. Subir el caché en el mismo cambio, o los teléfonos siguen con la copia sin CSP. `Referrer-Policy: same-origin` (el valor por defecto del navegador ya es `strict-origin-when-cross-origin`). No probado en WebKit. |
| S2 | La función del calendario (**viva** en beta-prueba) deja crear calendarios sin límite: cualquiera puede mandar `PUT /api/cal/<id>?nuevo=1` con un id y una llave inventados (64 KB cada uno). Llena Netlify Blobs y puede costar. También deja alojar un .ics ajeno, con su texto y alarmas, en el dominio de Homecoming (sirve para engaños). | Primera semana | `servidor/calendario.mjs:64-72`, `netlify/functions/cal.mjs` | Tope por IP (Netlify rate limit en `config`) y borrar calendarios sin lectura en 90 días. |
| S3 | El CSV no neutraliza celdas que empiezan con `=`, `+`, `-`, `@`. Una deuda llamada `=HYPERLINK(…)` se vuelve fórmula al abrir el CSV en Excel o Sheets. El riesgo real es bajo: el nombre lo escribe la misma persona o llega en un respaldo suyo. | Después | `app/index.html:4348` `csv()` (código de la v7, no de una familia v8) | Anteponer `'` cuando el texto empieza con `= + - @` o tabulador. |

### Para que Wil confirme (no es falla del código; clase: después, decide Wil)
- **C1.** `FB_PHONE` (`app/index.html:2338`, código de la v7) es un número de WhatsApp de Costa Rica, visible para cualquiera que abra el código. Si es el personal de Wil, conviene un número aparte para la beta. No lo copio aquí.
- **C2.** El calendario guarda en el servidor el nombre de cada deuda y su fecha, sin cifrar. La app ya lo dice antes de activarlo (`cal_ask`, ES y EN). Falta que la política de privacidad lo diga, y cuánto tiempo se guarda: eso es del hilo de términos y privacidad.

## Seguridad: lo que se revisó

| Revisión | Resultado | Evidencia |
|---|---|---|
| Secretos en git (todas las ramas e historial: claves de AWS, GitHub, Anthropic, llaves privadas) | Pasa | `git log --all -p -G …` sin coincidencias; archivos `.env`/`key` agregados: solo imágenes y un hook de tokens que no existe en esta rama |
| XSS con nombres maliciosos: `<img onerror>`, `"><img…>`, `'><svg onload>` en tu nombre, deudas, gastos del año, gastos y grupos del PRO | **Pasa: 0 ejecuciones, 0 elementos inyectados** en 140 pantallas y hojas (4 pestañas, hojas de primer nivel, Anotar, Ajustes; ejemplos base y cuotas; día y noche) | `audit.cjs` → `audit-full.json`. **Visto fallar:** con `esc()` roto, `mutante.cjs` cuenta 8 ejecuciones y 7 elementos (sin romper: 0 y 0) |
| Capa v8 (`v8/js/*.js`): `innerHTML`, `location`, `fetch`, `localStorage`, `eval` | Pasa | Lo que pinta texto del usuario pasa por `esc()` (`11-anotar.js:35`); los `innerHTML` restantes son SVG fijos. La capa v8 no agrega red ni almacenamiento |
| Función del calendario: escritura | Pasa | PUT y DELETE piden llave; se guarda la huella SHA-256 y se compara en tiempo constante; tope 64 KB en bytes; solo propiedades .ics conocidas; CR/LF sueltos rechazados (`servidor/calendario.mjs:29-79`) |
| Función del calendario: lectura | Pasa, con C2 | Id de 128 bits al azar (`crypto.getRandomValues`); quien tenga el enlace lo lee, como dice la app |
| Service worker | Pasa | Solo mismo origen, nunca `/api/`, no guarda errores ni redirecciones encima de la app (`app/sw.js`) |
| Encabezados en vivo (beta-prueba, `curl -D -`) | HSTS, nosniff, X-Frame-Options DENY, noindex: sí. **CSP y Referrer-Policy: no** (S1) | La función sí manda `no-store` y `no-referrer` |
| Datos en el teléfono | Aceptado | localStorage y el respaldo .json van sin cifrar. Es el diseño (sin servidor ni cuenta). Quien tenga el teléfono desbloqueado los ve. Va en la política de privacidad |
| Respaldo cifrado (bóveda) | Fuera de alcance | Apagado y fuera del sitio desde la v7.113 (`servidor/pausa/`) |

## Accesibilidad: lo que se revisó (440 × 956, Chromium)

| Criterio | Resultado | Evidencia |
|---|---|---|
| axe-core 4.10.2, reglas WCAG 2.0/2.1/2.2 A y AA | **0 fallas** en 140 pantallas y hojas + bienvenida y Armá tu plan, día y noche | `audit-full.json`, `onb.cjs`. axe deja el contraste «sin decidir» sobre el vidrio, por eso se midió en píxeles |
| 1.4.3 Contraste, medido en la captura (con texto y sin texto, DPR 2) | 1 falla real (A1). Otra que salió (`Cambiar mi pago` a 3,0:1) es el fundido debajo de la barra al bajar; en su lugar pasa | `pix.cjs`, `pix2.cjs`, `pix.py`: pestañas, hojas de primer nivel, Ajustes, Anotar, bienvenida pasos 0–4, Armá tu plan pasos 0–1 |
| Botón rojo de confirmar | Pasa: 6,54:1 de día, 4,52:1 de noche (el 2,4:1 viejo de CLAUDE.md ya no existe) | `conf.cjs` |
| 1.4.11 Bordes de campos | Pasa (campo de «Ya pagué»: borde #CBD6FF sobre la hoja oscura) | captura `pay-light.png` |
| 2.1.1 / 2.4.3 / 2.4.7 Teclado y foco | Pasa: 13–18 paradas por pestaña, en orden de arriba abajo, todas con anillo visible | `foco.cjs` → `foco.json` |
| Hojas | Pasa: el foco entra a la hoja, Escape la cierra y el foco vuelve al botón que la abrió | `foco.cjs` |
| 1.3.2 Orden de lectura | Pasa: en las franjas la pantalla muestra cifra → rótulo y el lector lee rótulo → cifra; no cambia el sentido | `orden.cjs` |
| 2.5.8 Tamaño de toque (24 px) | Pasa todo. Con 44 px falla solo A2. La casilla «No la sé» mide 24 px, pero su rótulo entero se toca (400 × 44) | `audit-full.json`, `wunk.cjs` |
| 2.2.2 Pausar lo que se mueve (nivel A) | **Falla en la bienvenida** (A3) | `v8/js/15-bienvenida-flotando.js:107` |
| Reducir movimiento (2.3.3 es AAA; aquí solo como dato) | Respetado: regla global; la bienvenida y «Tus horas» leen `prefers-reduced-motion` | `v8/js/15-…:14`, `17-…:17` |
| 3.1.1 Idioma | Pasa: `<html lang>` cambia con el idioma | |
| 4.1.3 Mensajes | Pasa: aviso con `role=status`; los carretes llevan el número en texto para el lector | |

### Menores (clase: después)
- ~~M1~~ retirado: dije que la hoja no tenía nombre leyendo solo el HTML fijo. `openSheet` le pone `aria-labelledby` con su título (`app/index.html:4624`); el revisor lo vio en 8 hojas.
- **M2.** `app/manifest.webmanifest:8` fija `"orientation": "portrait"`. WCAG 1.3.4 pide no fijarla. Android la respeta; no sé si el iPhone instalado la respeta. Arreglo: quitar la línea, si Wil acepta pantallas en horizontal.
- **M3.** Las letras están en px fijos: el tamaño de texto del iPhone (Dynamic Type) no las agranda. Pellizcar para acercar sí funciona, así que 1.4.4 se cumple.
- **M4.** En una prueba, el aviso «Logro nuevo» tapó la pregunta de una confirmación. Lo provocó la prueba (el logro y la confirmación al mismo tiempo). No sé si pasa usándola normal.

## Lo que NO se comprobó
- **No comprobado en iPhone** ni en WebKit: todo es Chromium. VoiceOver real, el anillo de foco de Safari, la letra SF Pro y Dynamic Type los tiene que ver Wil o `revisor-iphone`.
- Solo español. Inglés no se midió.
- Contraste en píxeles: no se midieron hojas abiertas desde otra hoja, Ajustes más allá de la primera pantalla, Armá tu plan pasos 2–6 (la prueba se quedó en el paso 1 con datos de relleno), ni estados como PRO apagado o «no alcanza».
- La fila 33 (`claude/v8-paralelo`, el deslizador de «¿Y si…?») no está en esta rama. Cuando se una, falta revisar que el deslizador se pueda usar sin arrastrar (WCAG 2.5.7) y con teclado.
- No se probó la función del calendario con escrituras reales (solo un GET a un id vacío: 404).
- El detector del anillo de foco no se vio fallar (no hice mutante para eso).

## Revisión independiente
Agente `general-purpose` en contexto nuevo, mismo modelo grande que el autor, esfuerzo high escrito en la llamada; id `toolu_016yjQ239KC2BNnSCZNe7Unk`; 08:40Z–08:54Z. Con el texto de `revisor-entrega.md`. Veredicto: «se puede entregar diciendo X». Corrigió tres cosas, ya aplicadas: faltaba A3 (2.2.2), M1 era falso, 2.3.3 estaba mal rotulado. Además repitió el XSS con otro barrido (56 funciones de hoja, ~845 llamadas, 0 ejecuciones; con `esc()` roto, decenas), probó el CSP y midió 581 botones de hojas (ninguno bajo 44 px). Fable no revisó: esto no es una subida a beta-prueba.

## Skills
Usados: `securitymaxxing:ship-check` (los 10 bloqueantes; aplican 1, 2, 4, 6, 8 y 10; no hay contraseñas, sesiones ni base de datos) y `design:accessibility-review` (lista de criterios y forma del informe). Corrección a ese skill: 44 px es WCAG 2.5.5, nivel AAA; el AA de WCAG 2.2 es 2.5.8, 24 px.

## Cómo llegué aquí
- Supuse que «bloqueante» es lo que expone datos o deja a alguien sin poder usar la app. Con esa vara, nada bloquea. A3 es nivel A, pero la persona puede tocar «Empezar» igual; si Wil quiere WCAG A estricto antes de la beta, A3 pasa a bloqueante. A1 queda corto en un botón secundario; A2 se toca bien a lo ancho.
- Me equivoqué en M1 por leer el HTML fijo y no la función que lo cambia. El revisor lo atrapó.
- Pesé más lo medido que lo leído: XSS con datos maliciosos reales y un mutante que lo hace fallar; contraste en píxeles porque axe no decide sobre vidrio.
- Duda principal: todo es Chromium a 440 px. Safari dibuja distinto el vidrio, el foco y la letra.
- Fuentes: WCAG 2.2 del W3C, citada de memoria, no la consulté hoy. Encabezados vivos de `beta-prueba--nacatamal.netlify.app` leídos con curl el 14 nov.
- Sesgo: axe y WCAG salen de un contexto anglosajón de escritorio. No miden si una persona sin educación financiera entiende la pantalla. Eso no se revisó aquí.
