---
name: recordatorios-webcal
description: Recordatorios de calendario por suscripción (webcal, spec 6ab.2): v7.85 en beta-prueba 31 oct; falta que Wil pruebe en iPhone y diga «Quitar alertas»
metadata:
  type: project
---

En la app instalada del iPhone, el .ics se abría en blanco. Wil probó https://beta-prueba--nacatamal.netlify.app/prueba-cal/calendario.html y le encantó el 9 (webcal, 31 oct 16:14:35Z). Eligió «Nombre y fecha, sin montos» (tarjeta 17:26:25Z), aprobó textos (17:41:06Z) y dijo «no es PII».
v7.85 en beta-prueba 31 oct ~19:52Z (6cbda6bc = proto/v785 @ ecbaa71a; md5 ce051b4d). Netlify Blobs en /api/cal/*; servidor comprobado con curl en Netlify real. Nota app/v785-proba-esto.md; handoff app/handoff-2026-10-31-app.md.
**Why:** el nombre de las deudas y las fechas quedan sin cifrar en el servidor; Wil lo aceptó.
Wil 31 oct 23:55:17Z: «Calendario, done» (funciona en su iPhone). No dijo nada de «Quitar alertas»: cal_alerts no se agregó.
**How to apply:** si un usuario dice que no le suena, revisar «Quitar alertas» y cal_alerts (texto aprobado). Ver [[app-orden-navegacion-b]].
