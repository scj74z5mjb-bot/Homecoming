# Handoff de App, 31 oct 2026

Lo deja el hilo «Pasar la app a pantallas completas» en un punto limpio. Wil pidió pasar a un chat nuevo el 31 oct a las 17:53:58Z («Todo bien y ahora que hacemos? Pasamos de chat?»). Un hilo nuevo de App empieza leyendo esto, CLAUDE.md y el spec (secciones 6z, 6aa y 6ab).

## Dónde quedó
- **beta-prueba = v7.85** (31 oct ~19:52Z): `6cbda6bc` = proto/v785 @ ecbaa71a; md5 de index.html `ce051b4d…`; caché homecoming-v7.85. Servidor del calendario comprobado en Netlify real con curl: crear solo con ?nuevo=1, GET text/calendar no-store noindex, llave ajena 401, borrar 204 y luego 404; http da 301 a https. Pasada de pruebas cercanas (18) y pruebas/v785/calendario.py en verde. Antes: v7.84 (31 oct ~17:50Z, `0befe49e` = proto/v784 @ 60eaacb2, md5 de index.html `ea0f6fcf…`, caché homecoming-v7.84) y v7.83.1 (`d945d2c2`).
- Ramas: `proto/v784` (pago extra y la raya) y `proto/v785` (recordatorios por suscripción; sale de proto/v784). Worktrees en este contenedor: /tmp/claude-0/w784, /tmp/claude-0/w785 y /tmp/claude-0/wbp783 (beta-prueba). El contenedor se pierde: todo está en git.
- `main` y `beta` no se tocan. Nunca --force. Sin PR.

## Qué trae la v7.84 (spec 6aa y 6ab.1)
- **Pago extra más grande que la deuda (6aa):** sugiere a qué deuda pasar lo que sobra (campo «¿A dónde va lo que sobra?»), reparte en orden si alcanza para varias, «Deshacer» quita todas las partes juntas (`grp`). Decisiones de Wil: 01:54:25Z y 04:30:44Z; textos aprobados 17:41:26Z («Sipi»). Revisión de la matemática (xhigh): /mnt/project-files/revision/v784-pago-extra-reparto-revision-2026-10-31.md. Revisores: app/revisor-v784-codigo-2026-10-31.md y app/revisor-v784-pruebas-2026-10-31.md.
- **Una sola raya sobre «Qué podés mover» (6ab.1).**
- Pendiente de Wil, sin pedir todavía: con céntimos, una parte de ₡0,60 se ve «₡1» (lo guardado es exacto). Spec 6aa.3.

## Qué trae la v7.85 (spec 6ab.2)
- «Recordármelos en el calendario» no servía en la app instalada del iPhone (Safari en blanco). Página de prueba: https://beta-prueba--nacatamal.netlify.app/prueba-cal/calendario.html. A Wil le encantó el botón 9 (16:14:35Z): suscribirse por `webcal://`.
- Wil eligió «Nombre y fecha, sin montos» (tarjeta, 17:26:25Z) y aprobó los textos (17:41:06Z). Vive en Netlify Blobs (como el respaldo): `servidor/calendario.mjs`, `netlify/functions/cal.mjs`, ruta `/api/cal/*`. Solo iPhone y iPad; Android y computadora siguen bajando el archivo.
- Lo que sube: «Pagar {deuda}», el día que vence, los avisos, el día de pago y hasta qué mes avisa una compra a cuotas. Nunca montos. Sin cifrar; quien tenga el enlace lo ve.
- Revisor de código y seguridad (4 vueltas): app/revisor-v785-calendario-2026-10-31.md. Segundo revisor: app/revisor-v785-pruebas-2026-10-31.md. Prueba de otro agente: pruebas/v785/calendario.py (139 claves; falla con 32fab6c2 y con la v7.84).
- **No comprobado en iPhone (lo más importante):** que `webcal://` abra el Calendario desde la app instalada después de esperar la red (si no, el botón pasa a ser un enlace directo y el segundo toque lo abre); si «Quitar alertas» viene encendido al suscribirse (si sí, falta el texto `cal_alerts`, ya aprobado, en la hoja); cada cuánto el iPhone vuelve a leer el calendario. En Netlify real sí funciona la ruta con `.ics` (ver arriba); onlyIfMatch con dos subidas a la vez no se probó allá.

## Lo que espera a Wil
1. Probar la v7.85 desde la app instalada (nota app/v785-proba-esto.md) y decir si «Quitar alertas» venía encendido.
2. Probar el gesto atrás desde el álbum «Tus logros» (v7.83.1, nota app/v7831-proba-esto.md). P066 sigue abierta hasta que confirme.
3. Pagos deshechos que no volvían a Hoy: no se repitió en Chromium. Hace falta el segundo exacto de un video.
4. Wil no tiene avisos de hilos: darle un estimado en hora CR y avisarle por la directora.

## Lo que sigue en el orden (tabla vieja: app/orden-lo-abierto-29oct.md; los números de versión ya corrieron)
- «¿Ya pagaste?» binario (P006), Progreso «En qué orden se van» (P005), las 16 hojas en cajitas (K025), Bienvenida y «Lista para la beta» antes de `beta` (P010, K005).
- Tandas de preguntas A, B y C de esa tabla siguen sin mandar.
- Anotaciones de App van al hilo «Lista única de pendientes».

## Reglas que este hilo aprendió (además de CLAUDE.md)
- Commits sin nombre de modelo; terminan con `Co-Authored-By: Claude <noreply@anthropic.com>` y la línea `Claude-Session`.
- Spec antes que código; textos nuevos con el sí de Wil (ES/EN); reglas de cálculo con su sí explícito y Revisión xhigh.
- Antes de subir a beta-prueba: prueba de otro agente que falle con la versión anterior y dos revisores (modelo fable, esfuerzo alto). Máximo 2 agentes a la vez.
- Antes de una tarjeta, buscar si Wil ya lo decidió en palabras. Una pregunta va en tarjeta o se repite corta.
- Este hilo llegó al tope de 24 adjuntos: en el hilo nuevo, adjuntar; aquí solo rutas. A Wil, páginas como PNG, no HTML.

## Registro
- `docs/ESTADO.md` no está en las ramas proto/*: anotar v7.84 y v7.85 en la rama de trabajo (claude/dreamy-faraday-wt46rh) cuando toque.
- 31 oct 23:55:17Z Wil: «Calendario, done» (funciona en su iPhone). Anotado en spec 6ab.2 con 1c4a7764 en proto/v785 (solo spec, después de lo publicado). Tablero cierra P072 y P073. Video del brinco al volver de «Reparti lo básico en grupos» y la captura del dibujo de «Pagos de este mes» pasaron al hilo nuevo por la directora.
