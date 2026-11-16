---
name: emoji-grupos-pro
description: Emoji por grupo del PRO; 1 nov 21:34Z Wil eligió C2·1+C2·2 con selector que gira y «?»; maqueta lista, falta decidir emoji de fábrica y spec
metadata:
  type: project
  modified: 2026-10-31T20:50:56.085Z
---

Wil, 31 oct 20:36:31Z: «en vez de solo colores, la gente pueda poner un emoji y escoger el color de su barrita»; «Sip» 20:38:39Z = barritas de los 5 grupos del PRO. «Sigue» 20:36:31Z = su seguí de la v7.85 (sin decir si «Quitar alertas» venía encendido).
Borrador spec 6ac y fotos: /mnt/project-files/app/emoji-grupos/ (propuesta.md, fotos/, maqueta.js). Revisor independiente ~20:50Z, 7 hallazgos corregidos (S.pro NO viaja por el respaldo cifrado: no está en SH_KEYS). Tarjeta en el hilo de App (cmsg_0133ZathTTJuAGqCPyYETvPG1ZPvW6mEMXcnBemNbaH5Fi) ~20:55Z: recomendada C (lista de 19 + «Otro» del teclado, emoji de fábrica 🏠 🍚 🚌 ❤️ 🍦). Textos de la sección 4 necesitan su sí aparte.
1 nov 00:18Z Wil: se inclina por C, preguntó por solo teclado (B) y «no me gustan los de Android… los de Apple o los universales». Explicado: Unicode es universal, el dibujo es de cada sistema; Apple no se puede usar en Android. Sets libres verificados 1 nov: Twemoji (jdecked) gráficos CC-BY 4.0 con crédito; Fluent (Microsoft) MIT; OpenMoji CC BY-SA. Tarjeta nueva ~00:22Z (cmsg_…2kSfh1C5haGh3ikzRV4jBy) con C (recom.), B, A, D (lista con dibujos propios). Tarjetas viejas retiradas.
**Why:** construir solo con su elección y textos aprobados (spec antes que código).
**How to apply:** al llegar la elección, pasar la propuesta al spec en proto/v786 (sale de proto/v785), prueba de otro agente que falle con la v7.85, dos revisores antes de beta-prueba. Ver [[app-orden-navegacion-b]], [[recordatorios-webcal]].

1 nov 21:34Z Wil eligió (chat del project, cmsg_0133ZathTTJuAGqCPyYETvPGLnz4Qf7ye91FyXwhutJffU): mezcla C2·1 + C2·2. Arriba cada círculo de color muestra el emoji del grupo que lo usa, «?» si no tiene; cambia en vivo. Abajo, fila que se desliza por detrás de un círculo fijo del color del grupo (picker con imán); el que queda dentro es el elegido; tocar uno también. «?» recomendado: signo blanco escrito, no ❔/❓. Maqueta interactiva: https://claude.ai/artifact/SEjurypeTCSeCvGbWLLu35 (fuente /mnt/project-files/app/emoji-grupos/selector/selector-emoji.html; probada en Chromium 440, no en iPhone). 22:06:11Z Wil «Justo así» (chat del project, cmsg_0133ZathTTJuAGqCPyYETvPG4XDrTfCkcErYfXJ2z75htM) = sí a la maqueta del selector tal cual. Tarjeta repuesta 22:07Z (cmsg_0133ZathTTJuAGqCPyYETvPGDNToVBB9sXPauxkV2hZmHT): ¿empezar sin emoji («?», recom.) o con emoji de fábrica? Choca con la propuesta vieja (fábrica 🏠🍚🚌❤️🍦). PENDIENTE: spec 6ac con esto, después código, prueba de otro agente y revisores. No construir sin su sí.

1 nov ~23:40Z: v7.89 en proto/v789 @ c9f895c0 (une proto/v789-viejas: c11, c12, t70-c01, t70-c05 al día, cambios a propósito). Efecto visible a mostrarle a Wil en las fotos: la sexta cajita («Cambiar montos, colores y emojis») crece un renglón a 320 (102→122 px) y a 390 ES (147→166; Gustitos crece igual y queda hueco bajo la barra). t70-r07/r08/r09 están retiradas (v770test.py no las corre). Subir solo tras v7.88 y el sí de Wil.

2 nov 03:15Z revisión 4 (Fable high, informe /mnt/project-files/revision/v789-emoji-revision4-2026-11-02.md): H1–H4 de la 2.ª revisión OK. Arreglados en proto/v789 @ 13c6ab6a: H-A maxlength 32, H-B flechas mueven la fila (preventScroll), H-C __to, H-E escapes en la regla. Pruebas de otro agente en curso (pruebas/v789/rev4.py, rama proto/v789-t5). Decirle a Wil: flechas del teclado ya no fallan; nada visto en iPhone. proto/v790 incluye 368f711c; hay que unir 13c6ab6a.
