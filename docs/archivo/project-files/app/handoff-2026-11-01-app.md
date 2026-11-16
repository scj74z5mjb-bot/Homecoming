# Handoff App · 1 nov 2026 (~05:30Z)

Leé primero: CLAUDE.md, docs/ESTADO.md (línea «1 nov, ~05:20Z») en la rama de App `claude/dreamy-faraday-wt46rh`, y la memoria del project.

## Estado
- **beta-prueba = v7.86** (3bc13bf3 = proto/v786 @ 98d4c3f3; md5 index.html 9a5a77fa; caché homecoming-v7.86). Solo trae 6af: pantallas completas (`#sheet.full`) sin el `.card-art` de arriba. Nota: /mnt/project-files/app/v786-proba-esto.md.
- **6ae SACADO** (935542ec): la causa del «Por qué brinca?» que le di a Wil era falsa (Safari 18 sí manda `hasUAVisualTransition`; MDN browser-compat-data). Anotado en el registro 7b de ESTADO.

## Esperan a Wil (tarjetas en el hilo de App)
1. **Emojis (spec 6ac, aún no en el spec):** quiere la C (lista + «Otro»). Tarjeta con 4 formas: C2 una fila que se desliza (recomendada), C1 cuadrícula, C3 dos filas sin cajas, C4 detrás de un botón. Fotos y maqueta: /mnt/project-files/app/emoji-grupos/variantes-c/ (maqueta2.js, fotos2.py; correr con V780_INIT=archivo con `window.__MODO='C2'`). Propuesta base y textos (necesitan su «textos sí»): /mnt/project-files/app/emoji-grupos/propuesta.md. Emoji de fábrica 🏠 🍚 🚌 ❤️ 🍦. Sets libres verificados si algún día quiere dibujos iguales en Android: Twemoji CC-BY 4.0, Fluent MIT.
2. **Brinco:** ¿video en la app instalada o en Safari? y versión de iOS. Sin eso no se diagnostica. Hipótesis sin medir (revisor 2): Safari muestra la página viva un instante entre su foto del gesto y el `popstate`.

## v7.87 (P079, anotar gratis) — lista para construir, no depende de Wil
- Spec 6ad en proto/v786 (commits f427dcf9, 9b4eb685). Revisión xhigh hecha (informe /mnt/project-files/revision/v787-pro-gratis-invariante-revision-2026-11-01.md): invariante OK; N1 tabla de 10 puertas; guarda sin `S.pro` en proQuin/pfQDirty/pfQSave.
- Wil decidió: quincena gratis; gasto sin grupo → «Otros»; **la cajita de la quincena de hoy resta el mismo G que «Lo que te queda»** (`qh − G`; cambia N7 y B9). Es regla de cálculo: la construcción vuelve a Revisión xhigh.
- Textos de 6ad.5 los aprueba Wil con fotos de lo construido.
- Pruebas viejas que cambian a propósito: lista en 6ad.8. Prueba nueva la escribe otro agente desde 6ad.8 y tiene que fallar con la v7.86.

## Pruebas
- Pasada completa de la v7.86: verde salvo lo que ya fallaba con la v7.85: `hoytest` (`cards_order`), `v7821/k002.py`, `v7821/k003.py` (conviene revisarlas aparte), y 6 que piden WebKit (paso3test, v759test, flechatest, v758test, v760test, parte de tuitest).
- Una pasada secuencial no entra en 2 h: usar dos carriles y una copia congelada de la app (el revisor 2 vio una corrida contaminada por un commit en medio).
- CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome.
