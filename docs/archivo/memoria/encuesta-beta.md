---
name: encuesta-beta
description: Encuesta de la beta (14 nov 2026): qué votó Wil, dónde está el texto y qué falta para que App la construya
metadata:
  type: project
  modified: 2026-11-14T08:03:45.611Z
---
- Hilo: cmsg_0133ZathTTJuAGqCPyYETvPG6apxs3323cNaan95dgzqih. Texto + prueba: `docs/narrativa/encuesta/` en `claude/narrativa` (último commit del 14 nov). Página: https://claude.ai/artifact/D7D1KP3B8Kx5qw1qr42Dgm
- Wil 14 nov 07:55:42Z (tarjeta del hilo legal): QUITAR «¿Cada cuánto te pagan?», «rebajos» y «bancos». Esto cambia el spec U4/U5 y la prueba 9, que decían que `pago` se queda.
- Wil 14 nov 08:03:33Z (tarjeta): aprueba los textos nuevos CON «¿Podemos citarte?». La política suma: «Si nos das permiso en la encuesta, podemos citar lo que escribiste, con tu nombre de pila o sin nombre.»
- Wil 08:05:12Z (tarjeta): DEJA «¿Llevan la plata en pareja?» (Sí/No).
- Wil 08:05:18Z (tarjeta): NO va a pegar respuestas en Claude; el aviso no nombra herramientas de IA. Si eso cambia, el aviso y la política cambian antes. Texto final: commit del 14 nov ~08:07Z.
- El aviso de arriba sigue la Ley 8968 art. 5.1. El enlace va a privacidad.html (hilo legal). Responsable: el que figura en la política.

**Why:** el nombre de WhatsApp viajaba junto con datos de plata (dato sensible, art. 3.e).
**How to apply:** App edita la `app/encuesta.html` real y no copia la página, para no perder `?v=` ni el plan B para copiar. Antes pone al día el spec. Corre `prueba-encuesta.js`.
