---
name: v8-ronda3-vidrio
description: Ronda 3 del rediseño v8 (12 nov 2026): «Vidrio completo» con las tarjetas al nivel de Corredor, con y sin crema, y el prototipo del fondo que se mueve; qué espera voto
metadata:
  type: project
  modified: 2026-11-12T05:39:31.144Z
---

- Pedido de Wil del 12 nov 03:54Z (texto en [[v8-rediseno-direccion]]). ENTREGADA el 12 nov 04:45Z en el hilo de la v8 con 5 fotos y el prototipo.
- Hecho por el agente de Opus en `/mnt/project-files/diseno/v8-piloto/` (`ronda3/` con 13 hojas `r3-*.png`; sección «Ronda 3» de `MEDIDAS.md`; `vidrio-sin-crema.css`; `vidrio-accesos.css` solo para comparar; scripts `armar3.js`, `hojas3.js`, `nivel.js`): tarjetas de «Vidrio» al nivel de «Corredor» (0 px de diferencia en las 4 pestañas, a 440 y 320); para eso Hoy perdió los dos accesos redondos (con ellos baja 72 px). Hoja oscura de pantalla completa sin división arriba, ahora opaca. «Sin crema» casi no se nota en «Vidrio». El rótulo gris sobre vidrio quedó en 4,85:1 de día (pasa con poco margen).
- El espacio que Wil vio era a propósito: «Vidrio» tenía 120 px bajo la franja y «Corredor» 92.
- Prototipo del fondo que se mueve (lo armó Fable; revisor-entrega con otro modelo): https://claude.ai/artifact/GKc4JqTf9wsqsTBHjcMUKP ; fuente y pruebas en `/mnt/project-files/diseno/v8-piloto/fondo-vivo/`. Texto de la franja sobre índigo fijo (`.masa`); queda quieto con «reducir movimiento». SOLO para la app nativa (Wil 03:59:35Z). VERSIÓN 1 FALLÓ: Wil 12 nov 05:57Z «no veo que se mueva ni aquí ni en el cel»; medido: 0 % de píxeles cambiaba en 3 s (38–62 s por recorrido, colores claros sobre crema). VERSIÓN 2 (publicada 06:20Z en el mismo enlace; de noche el movimiento es débil y por pulsos, 5–23 %; APROBADA por Wil 06:26:34Z, cmsg_0133ZathTTJuAGqCPyYETvPG9HkuBBujGQs8f73jUZFmwn: «se ve bien, entonces podemos dejarlo para cuando sea el momento del build»; no tocar más hasta el build nativo): 13–23 s, recorridos largos, celeste más azul, dos olas índigo (`.m-ola1/2`) bajo la franja; prueba nueva `percibir.js`+`percibir.py` (umbral 8 % de píxeles en 3 s; v2 da 10–21 %); contraste con `medir-denso.js`+`contraste.py`: 154 cuadros por variante, 0 fallas, peor texto 5,13:1 (flecha «›» 4,53:1). LECCIÓN: «los cuadros son distintos» no prueba que un ojo lo note; medir cuánto cambia en 3 s.
- DECIDIDO por Wil (tarjeta, 12 nov 05:08:51Z): «Vidrio con crema». ACCESOS REDONDOS (Wil 05:11:31Z, cmsg_0133ZathTTJuAGqCPyYETvPGGCQvHskLuG4stUTwuFXHcy): «me gusta la B [con accesos] pero exploremos en otras páginas que impacto tendrían… quiero saber antes de darte el si final». Ronda 4 (accesos en las otras pestañas): ver [[v8-ronda4-accesos]].
- Adjuntos: al hilo de la v8 le queda 1 de 24. Las fotos que sigan necesitan otro hilo (pedirlo a la directora).
- Después del voto: pase escrito para construir la v8 de verdad en hilo nuevo, rama propia, después de publicar la 7.114 y con permiso de Wil para commits. Pendientes de contenido: montos repetidos y dónde va el arte (ver [[v8-ronda2-maquetas]]).

**Why:** evita rehacer la ronda y recuerda los límites del hilo.
**How to apply:** leer las tarjetas del hilo antes de seguir; no construir sin el voto.
