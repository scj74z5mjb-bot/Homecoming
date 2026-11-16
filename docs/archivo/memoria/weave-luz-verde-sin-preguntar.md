---
name: weave-luz-verde-sin-preguntar
description: Wil dio luz verde general para gastar créditos de Weave (26 oct); solo queda la tarjeta Aprobar que exige la herramienta, sin más preguntas
metadata:
  type: feedback
  modified: 2026-10-26T16:02:06.969Z
---

Wil, chat del project, 26 oct 16:01:45Z: «tienes luz verde, hay muchos créditos entonces no atrasemos pidiendo permiso, si no solo seguí adelante con lo que tengas que hacer». Antes, 16:00:54Z: «ya astra no se usa, estamos todo con weave».

**Why:** las preguntas de costo atrasaban el trabajo y quedaban unos 3.276 créditos de Weave (26 oct).

**How to apply:**
- No se pregunta si conviene gastar. Se sigue con el trabajo.
- La herramienta de Weave (`weave_run_model`) exige un Aprobar/Cancelar estructurado del usuario antes de cada corrida. Esa tarjeta se manda igual: una sola, con el número de créditos, sin pregunta extra ni discusión.
- Todo arte nuevo se hace en Weave. Astra ya no se usa.
- Los stickers 01–26 ya están hechos en Weave y tienen el sí de Wil (DECISIONES STK-VB y STK-VB2, 15 oct). Están en /mnt/project-files/diseno/weave-15oct/listos/; los 10–12 van con colchón (/mnt/project-files/diseno/colchon-21oct/listos/).

**Referencias para Weave (1 nov):** `weave_run_model` solo acepta URLs https para las imágenes, y el arte de la app vive en base64 dentro de index.html. Lo que funcionó: subir las referencias a un archivo de Figma propio (upload_assets, POST con curl) y pedir `download_assets` para tener la URL del rawImage. Esas URLs duran poco, así que se piden de nuevo justo antes de correr. El archivo es «Homecoming · referencias Weave (pila)», cqnN6Zwz1oUgGpfipE8LrN: nodo 1:2 = ventana de Hoy de día, 1:3 = tarjetas de día. Cotización del 1 nov, Nano Banana 2.1: 10 créditos a 2K y 7 a 1K, en 4:3.
