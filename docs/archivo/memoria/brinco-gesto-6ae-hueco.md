---
name: brinco-gesto-6ae-hueco
description: «Por qué brinca?» (31 oct 23:53Z): 6ae SACADO (causa falsa, Safari 18 sí manda hasUAVisualTransition); causa real sin saber. Hueco: A construido (6af)
metadata:
  type: project
  modified: 2026-11-01T00:04:48.389Z
---

Brinco (Wil 31 oct 23:53:16Z, video): al volver con el gesto desde una pantalla completa, iOS anima y después la app animaba otra vez (Safari no manda hasUAVisualTransition). Spec 6ae + arreglo en proto/v786 (f25db2c9 spec, 7dcca9ff código): en iPhone (calIOS()) todo popstate usa nav-instant. El «‹ Atrás» de la app sigue animando. Medido en Chromium con UA de iPhone; NO comprobado en iPhone. Prueba de otro agente: pruebas/v786/gesto_iphone.py (debe fallar con /tmp worktree de 01f911c9).
Hueco (23:54:14Z): Wil eligió A «quitar el dibujo» (tarjeta 1 nov 00:17:34Z). Spec 6af (0d9a74fa) y CSS `#sheet.full .card-art{display:none}` en proto/v786. Quincena C1: Wil «Sí, que sumen siempre igual» 00:17:46Z (qh − G), spec 6ad 9b4eb685, va en v7.87 con Revisión xhigh.
1 nov ~01:15Z: revisor 1 halló que Safari 18+ SÍ manda hasUAVisualTransition (MDN compat, comprobado). 6ae sacado de v7.86 (935542ec). Corrección a Wil y tarjeta (cmsg_…MMJDFVDAX38XcUETSKCYny): ¿video en app instalada o Safari? y versión de iOS. Anotar en el registro de errores de ESTADO (diagnóstico por hipótesis).
**Why:** Wil tiene que verlo en su iPhone; la tarjeta decide un cambio visual.
**How to apply:** con la elección del hueco, escribirlo en el spec (6af) y construir en v7.86 junto con 6ae y emojis ([[emoji-grupos-pro]]). Ver [[app-orden-navegacion-b]].
