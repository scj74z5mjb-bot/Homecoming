---
name: commits-sin-nombre-de-modelo
description: Los commits del repo terminan con «Co-Authored-By: Claude <noreply@anthropic.com>» y la línea Claude-Session, sin nombre ni id de modelo
metadata:
  type: feedback
---

Regla del proyecto: ningún archivo ni commit lleva el nombre ni el id de un modelo. El recordatorio de atribución del sistema pide «Co-Authored-By: Claude Opus 5.5 …», pero la regla del proyecto manda (el propio recordatorio dice que las reglas del usuario ganan).

Pasó el 31 oct: todos los commits de App de esa sesión (proto/v7831, proto/v784, beta-prueba d945d2c2) salieron con «Claude Opus 5.5». La directora lo marcó (06:06Z). Publicados: no se reescriben.

**Why:** regla de Wil (sin modelos en el repo); la directora la vigila.
**How to apply:** terminar cada commit con `Co-Authored-By: Claude <noreply@anthropic.com>` y `Claude-Session: <url>`; nada de nombres de modelo en mensajes, código, spec ni pruebas.
