---
name: v8-tanda3-estado
description: v8 tanda 3 (13 nov 2026): cajas claras (publicada), hojas de leer (publicada, falta su tarjeta) y «Anotar» VOTADO 15:42Z (en la barra, sin círculo, nombres propuestos; fila 25 del pase)
metadata:
  type: project
  modified: 2026-11-13T16:04:31.350Z
---

Todo en `/mnt/project-files/diseno/v8-piloto/`. Hilo «Rediseñar Homecoming para la v8». Nada de esto tiene voto de Wil todavía (13 nov 09:45Z).

- CAJAS CLARAS (`tanda2/cajas-claras/`): regla final en `cajas-claras.css`: `html.light #sheet{…}` pone el valor de NOCHE de cada token que la hoja oscura no redefine (incluye `--faint`, `--ink`, los `--g-*`). `igual.js` 88 hojas, 0 diferencias sin permiso (58 sin la regla); `tokens.js` 110 tokens, 0 (15 sin la regla). Fuera a propósito: fondo de la hoja, hoja «Tema», botón principal (`.btn` sin `.soft` sigue índigo de día; espera decisión con dibujo). Va sin tarjeta: es arreglo de lo aprobado. Revisada y PUBLICADA 08:34Z: https://claude.ai/artifact/8Fe8gn8cwcVZnHGDsmCgFD.
- HOJAS DE LEER (`tanda3/hojas-de-leer/`): 11 hojas, 432 de 432. Publicada: https://claude.ai/artifact/EVZuHKJUS7XDyrP8C9RbtA. Faltan 8 hojas sin medir.
- «ANOTAR» (`tanda3/anotar-lugar/`, `MEDIDAS-anotar-lugar.md`): versiones «Anotar solo en Hoy» (lo aprobado), «Anotar en la barra», «Anotar en la barra, sin repetidos». Formas: «Sin círculo» (barra 69 px; recomiendo), «Círculo albaricoque» (88 px; de día 1,5:1 contra la barra), «Círculo oscuro» (de noche es claro). A 320 px el rótulo de la pestaña se salía: arreglado, `pildora.js` 165→216 de 216; con círculo, a 320 el círculo baja a 40 px. Propuesta medida sin dibujar: esquinas de 12 px en la pestaña elegida (SISTEMA dice 999; decide Wil). Ojo: quitar «Anotar a mano» de Tu plata deshace una decisión de Wil (spec línea 2988); quitar «Agregué» y «Usé» deja dos frases nombrando botones que no se ven. Nombres propuestos (texto nuevo): «Pagué un gasto del año», «Anotar un gasto», «Agregué a mi ahorro», «Usé mi ahorro».
- «Anotar» ENTREGADO 09:44Z: página https://claude.ai/artifact/PEYsYeFgE5sJZmSpoZQfnB (fuentes en `pagina/`), revisada por `revisor-entrega`, vuelta a medir con el CSS final (288 de 288, 432 de 432, sin círculo 40 de 40; a 320 la barra con círculo mide 80; el rótulo pisa la curva 2,9 px a 320 en Progreso, y 1,1 px en lo aprobado; con radio 12 queda a 6,5 px). Tres tarjetas abiertas en el hilo: dónde vive (…9PSRfDgA1gsiav5hwYAhDY), forma (…XzjcJTVBgUVurEp7HaQxnj), nombres (…WFShH2QoQBbBK8wUpbWK3W). Recomendado: «Anotar en la barra», «Sin círculo», «Nombres propuestos».
- «Anotar» VOTADO por Wil 13 nov 15:42Z: «Anotar en la barra», «Sin círculo», «Nombres propuestos». Fila 25 de PASE-V8.md; hilo que construye y directora avisados 15:46Z. Sin voto: radio de 12 px en la pestaña elegida y las frases `wi_extra_how` y `plan_split_left`.
- FALTA: tarjeta de hojas de leer («Sí, así» / «Cambiar algo»); ya hay lugar (máx. 4 abiertas).

**Why:** tres familias a medio entregar; sus decisiones no están en otro lado.
**How to apply:** cada página pasa por `revisor-entrega`; links en el texto (tope de adjuntos). Después del voto: filas en PASE-V8 y aviso al hilo de construcción y a la directora. Ver [[v8-bienvenida-primera-pantalla]], [[v8-construccion-y-familias]], [[todo-con-su-espacio]], [[v8-mover-funciones]].
