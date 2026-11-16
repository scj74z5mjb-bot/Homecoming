---
name: v790-ronda-chica
description: v7.90 (spec 6ah, B1–B5 y D1–D6 de la ronda chica) construida en proto/v790 el 2 nov; batería y revisores en curso; una sola subida tras v7.88/v7.89
metadata:
  type: project
---

Rama proto/v790 (worktree /tmp/claude-0/w790, temporal). Spec 6ah en docs/HOMECOMING-v7-SPEC.md. Commits 2 nov 01:00–03:30Z: D3 55402a25, D1/D2 45206e4f, B1 6d329542, spec D6 348288fe, D6 5b5d2f93, B5 2c3d00c8, B3 ce2a54e0, B2 84c7b15b, B4 5c5d23ec, D4 8839c31b, D5 f0c0fcf4, caché homecoming-v7.90 6166e5c2. Prueba de otro agente: pruebas/v790/arreglos.py (b1–b5, d1–d5 pasan).
- D6 = R1 de Revisión (respaldo que no cabe). Para comprobar sirve también /mnt/project-files/revision/ronda-adversarial-v787-2026-11-02-pruebas/b/bk2.py.
- Efecto de B3 a decirle a Wil (A3 de la prueba): «Pegar lo del banco» sin monto → «Anotar a mano» → al volver, el cuadro trae lo pegado («Hola, nos vemos mañana»). Antes se perdía.
- 2 nov 03:45Z PARADO (Wil: solo Diseño trabaja, uso 97 %). Handoff exacto: /mnt/project-files/app/handoff-2026-11-02-app.md. proto/v789 @ a41a34d5 (con rev4.py). v729 tour_never_covers a 320 falla igual en v7.87/v7.89 (viene de antes). No exportar APP con ruta (v751 la toma como URL).
- Falta: unir proto/v789 @ a41a34d5, batería completa con las dos letras, revisor Fable high, Revisión xhigh de D1–D3 (cuenta de montos), fotos. Subir solo después de v7.88 y v7.89 con la prueba de Wil o su «seguí».
**Why:** la directora pidió una sola v7.90 con B-R1..R5 y D-R1..R5; D1/D2 pasan por Revisión xhigh.
**How to apply:** ver [[revision-ronda-adversarial-v787]], [[emoji-grupos-pro]].

2 nov ~15:30Z RETOMADO: proto/v790 @ 5ade97bc une v7.89 (a41a34d5). Revisión xhigh D1–D3 (14:55Z): nada bloquea; C1 arreglado (d7e86f86, prueba v790/teclado.py). Revisor Fable high (15:01Z, /mnt/project-files/revision/v790-revisor-2026-11-02.md): «se puede subir diciendo X»; H1 «.5» arreglado (7bcbf4b5), H4 escapes (2d9a8d19), prueba v790/rev790.py. Pruebas viejas al día: v7661test ct_mn1_b (texto de v7.80), v760test cerrar_hojas sale de «¿Salir sin guardar?» (efecto de B3). Decirle a Wil: B3 (lo pegado vuelve) y que D6 no tiene prueba de otro agente salvo rev790 d6_no_cabe.

2 nov 16:45Z LISTA: batería completa en verde (v7661 arreglada a198bb66: ct_mn1_b y pp_ct_mn1_b son dos textos). v7.91 @ d1fb4d0c también lista (segundo revisor «se sube»). Fotos https://claude.ai/artifact/MWRBZPY1gcwr5JTzL84aq3. Espera la prueba de Wil de la v7.87 o «seguí» (pedido 16:24Z).
2 nov 17:40–17:55Z SUBIDAS a beta-prueba con Wil «ok si se mueve bien, sigamos adelante entonces» (17:38:29Z, cmsg_0133ZathTTJuAGqCPyYETvPG3E96cJ88xmsaNgeRQAzAUJ): v7.88 997edfcd, v7.89 f8848c80, v7.90 4db7f23d, v7.91 117f21db (merge --no-ff de cada proto; presupuesto.html fuera; prueba-cal y netlify quedan). Cada una verificada con curl: sw.js, noindex, presupuesto 404, x-hc-boveda en /api/sync/x, md5 de index igual a la rama. Scripts /tmp/claude-0/v787s/subir.sh y verificar.sh. Humo en vivo 440/320 sin errores.
