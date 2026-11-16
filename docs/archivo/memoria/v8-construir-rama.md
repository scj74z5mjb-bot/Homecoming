---
name: v8-construir-rama
description: Dónde y cómo se construye el reskin v8 (rama, armado por familias, pruebas propias de la v8) — 12 nov 2026
metadata:
  type: project
  modified: 2026-11-16T03:10:00Z
---

- Rama `claude/project-thread-lni42k` (hilo «Construir la v8 en rama nueva», sí de Wil 20:10:03Z cmsg_0133ZathTTJuAGqCPyYETvPGXtNBqhYHRPFxSXxHPKNLuB). Base beta-prueba v7.114 (b7c29897). Nunca main, nunca --force, sin PR.
- Armado: fuentes por familia en `v8/css/*.css` y `v8/js/*.js`; `python3 herramientas/armar_v8.py` las mete en app/index.html entre marcas `/*v8:css:inicio*/…` y pone los data-* aprobados en <html>. `--comprobar` sale 1 si index.html está viejo.
- Spec: sección 6v8 del spec (lista cerrada de pérdidas a propósito en 6v8.6; lo no aprobado en 6v8.7).
- Pruebas de la v8 (node, desde pruebas/, necesitan V7= una copia de la v7.114, p. ej. `git worktree add /tmp/w114 b7c29897`):
  - `v8/sinperdidas.cjs`: v7 contra v8 hoja por hoja. MODO=igual compara contra la maqueta (CAPA7=../v8/maqueta).
  - `v8/recorrido.cjs`: la app BORRA callada un paso del recorrido si su selector no halla nada; esta prueba lo hace fallar.
  - `v8/atras.cjs`: atrás e historial en cada toque de cada pestaña.
  - `v8/copiahoja.cjs`, `anotar.cjs`, `cifras.cjs`, `marca.cjs`, `ajustes.cjs`, `partes.cjs`, `transparencia.cjs`.
- Vista1 a beta CANCELADA (Wil 13 nov 23:54Z): la v8 sube solo completa.

- La capa v8 corre síncrona después de render() (`window.__v8runs`, v8/js/06-render-al-momento.js): sin eso el recorrido mide antes del acomodo.
- `correr_todas.py`: SOLO elige; REANUDAR=1 sigue tras reinicio. Sin WebKit: MOTOR=chromium MOTORES=chromium.
- K097 (paso 4, botón lleno vuelve al sugerido con Atrás): entra en la v8 con la fusión de la v7.116 de App; su prueba se corre sobre la v8.
- 13 nov 23:40Z: fila 28 (PASE 29) «Objetos flotando» (992b5a2e, v8/flotando.cjs). 14 nov 03:45Z: fila 29 (PASE 28) «Tus horas» en dos páginas (e2b25965, v8/tushoras.cjs) y fila 30 logo con pellizco ICONO-B (3a2c677b, v8/logo.cjs, íconos -v3, caché vista2). Pruebas viejas tocan «Entrar» con V8_ENTRAR. Ya fallaban antes: v751 (8), onb_k2a, t65-p25, achtest, precarga. Página por área: https://claude.ai/artifact/Uu1fg9AsKsJXq2XUNbHtE6
- Bricolage FUERA (fila 27). La coma suelta de PJS: NO tocar hasta que Wil diga.
- 13 nov 16:30Z: PASE fila 25 = spec 6v8.1 fila 26 construida («Anotar» en la barra, sin círculo, nombres an_yearly/an_hand; extra de Hoy y «Anotar a mano» escondidos, se tocan con JS en las pruebas). Prueba v8/anotar.cjs. NO construir el radio 12 de la pestaña elegida.
- 14 nov 07:15Z (Wil, cmsg_0133ZathTTJuAGqCPyYETvPGDvuf513LcTwoCBBaNvKqD4): nada sube sin verificar que no hay conflicto: antes de cada push, `git pull --rebase` limpio y pruebas después. Otro constructor hace filas 33+ en `claude/v8-paralelo`; esta rama no toca la 33. Esta rama es la principal (v8-paralelo ya unida).
- Fila 31 copia (no mueve) las líneas de #splitCard: el bloque queda escondido y las pruebas viejas lo leen. Fila 32: v8/js/19-cuotas-pagado.js, prueba v8/cuotaspagado.cjs.
- No usar nombres de marca (BCR, etc.) en datos nuevos de pruebas o capturas (P130).

- 14 nov noche: unida v8-paralelo (7f6b8b3a; capas 50–52). Capas 26 doble clic, 27 copia iOS, 28 Contanos sin «Quitar esta línea», 29 rueda del día (select) + sw.js 6v8.16. Detalle y choques en ENTREGA-PASO.md. 16 nov: 41 pruebas Python viejas pasadas a la lista (19 de 41 pasan; 18 ya fallaban sin la rueda; detalle en ENTREGA-PASO.md). Con versiones viejas (REF, a74c4c9) los ayudantes eligen según la etiqueta. `git pull --rebase` aplana merges: si es avance rápido, no rebasar.

**Why:** el próximo hilo necesita saber cómo armar y medir la v8 sin repetir el trabajo.
**How to apply:** tocar solo v8/css y v8/js, correr armar_v8.py, y las tres pruebas de la v8 antes de mostrar nada. Ver [[v8-plan-pantallas]] y [[v8-rediseno-direccion]].
