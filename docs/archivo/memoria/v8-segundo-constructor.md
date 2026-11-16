---
name: v8-segundo-constructor
description: Segundo constructor de la v8 (14 nov 2026): rama claude/v8-paralelo, fila 33 «¿Y si…?» con deslizador; cómo se une con la rama del primero sin choque
metadata:
  type: project
  modified: 2026-11-14T14:40:00Z
---

- Hilo «Construir la v8 en paralelo» (cmsg_0133ZathTTJuAGqCPyYETvPGDhH6KnwbXuSaizJJwXP4xV), abierto por la directora 14 nov 07:15Z tras el «TODO» de Wil. Rama `claude/v8-paralelo`, sale de `claude/project-thread-lni42k` (a5f8bde3). No hace push a la rama del otro; la unión la coordina la directora.
- Fila 33 (PASE 33, spec 6v8.1 fila 33, commit 3cd73f72): «Deslizar y ver». Código en `v8/js/50-y-si.js` y `v8/css/50-y-si.css` (número 50 a propósito, para no chocar con los 19-…, 37-… del otro). Commit 76d35dd0.
- TOPE Y SALTO SIN DECIDIR: `YS_TOPE` al principio de `v8/js/50-y-si.js` (regla de la maqueta: 2 × salario, en «extra» hasta lo que se debe; saltos 10k/5k/1k/100). Cuando Wil vote, cambiar solo eso y la fila 33 del spec.
- CHOQUE CONOCIDO: al unir con la rama del otro, solo choca el bloque armado `/*v8:js:…*/` de `app/index.html` (los dos agregan un archivo al final). Se resuelve tomando su index.html y corriendo `python3 herramientas/armar_v8.py` (queda = el suyo + 133 líneas). El spec une solo: la fila 33 va después de la fila 14 a propósito.
- Prueba: `pruebas/v8/ysi.cjs` (la escribe un agente desde el spec, sin ver el código).
- Fila 35 Tu plata «Barritas con porcentaje»: subida 14 nov 5614cb76 (prueba independiente v8/tuplata.cjs 17708/17708). Sin construir hasta que Diseño ponga al día la fila 35: los 4 votos (rótulo «% de lo que te llega», fila sin monto, mitades, inglés). Diseño decide: a dónde apunta el recorrido del PRO (c), el paso ct_mn2 (e), a dónde lleva «Hasta tu día de pago» de Hoy (f). Fallas de la v7 a propósito: pruebas/v8/tuplata-LEEME.md.
- CHOQUE NUEVO (14 nov): el spec también choca: 6v8.10 (esta rama) y 6v8.11 (la otra) en el mismo lugar. Se dejan las dos, 6v8.10 primero.
- Política: frases de los 90 días y la huella del IP APROBADAS (Wil, tarjeta B, 14 nov 16:13:46Z) y subidas (7b59abf6, 7b828792). En la rama sola politica_vs_codigo.py falla 9 y 10 (S2 está en la otra rama); en la unión pasa.
- ESCENARIOS PROPIOS de «¿Y si…?» (P138): Wil 14 nov 16:09Z (cmsg_0133ZathTTJuAGqCPyYETvPG5XqXQCDX1BtyiYaw7exgST) los dejó para DESPUÉS de la beta; no van en la v8. No tocar simulate por esto. Votado para cuando se haga: «La parada en el camino», «Primero tus deudas» (esc.js calc), 2 gratis y más con PRO, texto híbrido. Fuentes: /mnt/project-files/diseno/escenarios/ (regla2.js es otra variante, no la votada).
- Ritmo normal desde 14 nov 14:28Z (Fable 100 %): sin agentes extra.

**Why:** dos constructores tocan `app/index.html`; Wil pidió (14 nov 07:14:34Z) que nada suba sin verificar que no hay conflicto.
**How to apply:** antes de cada push o unión: `git merge-tree --write-tree` contra la rama del otro, y pruebas sobre la copia unida. Ver [[v8-construir-rama]], [[v8-reacomodo-por-area]].
- MATEMÁTICA CONGELADA hasta la beta (Wil 14 nov 16:20:09Z, cmsg_0133ZathTTJuAGqCPyYETvPGUawpjKNdp6cq14HN1ijD9R): ninguna fórmula nueva sin su sí explícito; arreglos de errores sí. En la fila 35, «las mitades de una fila partida» se quedan como están (cada mitad se redondea sola).
- CERRADA (14 nov 16:35Z): el constructor principal unió v8-paralelo (7f6b8b3a, en local). v8-paralelo CONGELADA: no subir más. Lo que falta de la fila 35 quedó en PASE-V8.md fila 35 («ESTADO … segundo constructor»). Lo que siga va en la rama principal.
