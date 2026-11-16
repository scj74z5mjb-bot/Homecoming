---
name: v8-construccion-y-familias
description: v8 (12 nov 2026, desde 20:10Z): Wil dijo sí a construir ya; pase escrito; reacomodo antes de la beta; voto por familia con hoja de contacto; tanda 1 con 3 agentes a la vez y la prueba de «no se pierde nada»
metadata:
  type: project
  modified: 2026-11-12T20:46:05.111Z
---

- Wil 12 nov 20:10:03Z: «si» a construir la v8 ya. Hilo «Construir la v8 en rama nueva» (cmsg_0133ZathTTJuAGqCPyYETvPGXtNBqhYHRPFxSXxHPKNLuB), rama `claude/project-thread-lni42k`. Su prueba de pérdidas: `pruebas/v8/sinperdidas.cjs`.
- PASE: `/mnt/project-files/diseno/v8-piloto/PASE-V8.md`. Sección 4 = lo aprobado (11 filas con hora y archivos); 4b = todo lo que cambia de lugar; 7 = lo no aprobado. Cada pieza nueva aprobada se agrega a la 4; cada cosa que una maqueta mueva, a la 4b.
- REACOMODO: Wil 12 nov 20:14Z decidió que va antes de la beta; después dijo «También mover funciones» (ver [[v8-mover-funciones]]). CSS no alcanza: cambian las funciones que pintan, el recorrido, Atrás y pruebas.
- VOTO POR FAMILIA: Wil 20:11:08Z «si hagamoslo por familia»; 20:11:45Z le preocupa «que se pierdan cosas». Controles: prueba de pérdidas por hoja; 9 anchos, día y noche, estados; hoja de contacto por familia con TODAS sus hojas, antes arriba y después abajo, miniaturas que se agrandan (pedido de la directora); lo que no calce se muestra aparte.
- PRUEBA DE PÉRDIDAS: `textos-lib.js` (textos, campos, cosas que se tocan y dibujos, como bolsas; los agentes no la cambian), `textos-prueba.js` y `textos-prueba2.js`. Vista fallar con 3 fallas a propósito. Halló lo mismo que el hilo de construcción: la base v8 esconde el dibujo de «Anotar un pago extra» (`corredor.css`, `#sheet .card-art{display:none}`); el spec 6bq.5b dice que los dibujos siguen en las hojas.
- VARIOS AGENTES: tope de 3 constructores + 1 revisor («dale» de la directora 20:17Z). Lo lento fue esperar votos, no construir. Debo a la directora la ganancia real (minutos de agente contra reloj).
- Reglas de los agentes: `tanda1/LEEME-AGENTES.md` (puerto propio con `con-servidor-p.sh` y `HC_PUERTO`; carpeta propia).
- RONDA 11 (gasto del año): aprobada 12 nov 21:54:41Z (PASE filas 12 y 13; el recibo salió después con el voto de dibujos). Hueco de `textos-lib.js`: no ve texto agregado con CSS `content:` ni nodos nuevos sin texto (ejemplo: la ficha `.cr-ficha` de «Ya pagué»).
- Tiempos de agente (min): hojas con campos 64; bienvenida 226 en 4 pasadas; Armá tu plan 254; arte 70; hojas sobre hojas 143; Ajustes 73 + 93; «Anotar» 54; cajas claras 139; hojas de leer 150; «Anotar en la barra» 100; revisiones 2 a 3,5.
- TANDA 3 (13 nov): `tanda3/hojas-de-leer/` (puerto 8129), `tanda2/cajas-claras/` (8128), `tanda3/anotar-lugar/` (8130). Estado y resultados en [[v8-tanda3-estado]]. Faltan familias: elegir (c), respaldo (d), logros, álbum y recorrido (e).
- REGLA DE CAMPOS POR UNIFICAR antes de construir: las tres familias usan rótulo 15/600, ayuda 13/18, error 15/500 rojo, botón 56 px albaricoque. Difieren en el alto del campo (52 en Armá tu plan y hojas; 56 con número 20/700 en la bienvenida), en el color del borde (`--cr-field` contra `--cr-muted`) y en el anillo de foco (tres distintos).

**Why:** un hilo nuevo tendría que volver a preguntar qué se aprobó, qué se mueve y cómo se vota.
**How to apply:** no dar horas sin medida; agentes en paralelo solo con puerto y carpeta propios. Ver [[v8-plan-pantallas]], [[v8-ronda10-centro-anillo]].
