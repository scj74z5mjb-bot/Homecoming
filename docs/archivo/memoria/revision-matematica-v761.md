---
name: revision-matematica-v761
description: Estado y lecciones de la revisión de la matemática v7.61/v7.62 (rondas 1–7) y v7.66 «Tu mes» (20 oct): informes, pruebas, qué quedó cerrado, notas conocidas y pendientes del revisor
metadata:
  type: project
  modified: 2026-10-17T02:26:06.513Z
---

- Hilo «Revisión de la matemática v7.61» (Opus xhigh, solo lee). Informes en `/mnt/project-files/revision/` (rondas 1 a 7). Pruebas en `revision/v761-pruebas/ronda6/` (modelo propio desde el spec: `modelo.py`, con 8e.5, 8e.7 y 8e.9) y lo nuevo en `ronda7/` (con LEEME.md).
- Ronda 7 (17 oct 02:25Z, sobre `9d6ad5e`, control `7ebd3dd`): informe `revision/v762-revision-ronda7-2026-10-17.md`. H9 cerrado (0 de 300 con sesgo; control 63-65). «Pasan a» = regla aprobada por Wil (línea 166), 0 de 838 cajitas; los 7 casos de App eran error de mi modelo (restaba mínimos con saldo de hoy; lo correcto es la base del plan, línea 157). Nada bloquea la subida; sin regla nueva ni tarjeta.
- Notas conocidas que siguen: clase 511 (mes 1 sin lo de más: Tu plan nombra al del mes 2; nombres 511 y 885); N4 (extras 14); `banco` 1 de 9 por ₡0.01. Nuevas en ronda 7: (3.3) «pasan a» cuenta el mínimo entero de otra deuda que termina el mismo mes con menos (7 de 372); (2.1) con 8e.9, lo que sobra en ¿Y si…? va a la siguiente por saldos del inicio del mes aunque hoy sea más grande (quitadas 65, nombres 409 y 691; 3 de 2,150). Es la regla; cambiarla traería de vuelta H9.
- cazatest 5026 cerrado (17 oct 02:33Z): la app está bien; al `cazamodelo.py` de `proto/v761` le faltaba 8e.5 en las filas (₡200 de interés anotado). Pendiente del revisor: mi modelo en `quitadas_azar.py` caso 92 (₡0,55 contados como lo de más) sigue sin arreglar.
- v7.66 «Tu mes» (20 oct 00:14Z, borrador `7798d4a` = v2 en N1–N4/N6, código `proto/v764` `f4a47a6`): informe `revision/v766-revision-tumes-2026-10-20.md`, pruebas en `revision/v766-pruebas/`. Nada bloquea. Conviene arreglar: C15 da «₡-1» con aguinaldo ≤ ₡1,49 (propuse redondear aguinaldo y ahorro primero); «A {name}» del aguinaldo ≠ «Me cayó plata extra» en 21 de 61 (extraTarget salta la que el plan termina este mes); M5 sin escenario fijo; U6 «0,4» y fila con hours null. «¿Ya pagaste?» (N5, K3, K4) espera las letras de Wil. Borrador v4 `5966ad9` (00:20Z, `v766-revision-tumes-v4-…`): los 4 calzan; quedan 3 de texto (C15 sin decir la mitad de qué aguinaldo, C33 con la única deuda de céntimos, C31 «nunca 0»).
- Lección: correr las semillas enteras y semillas nuevas, no solo las que App ya usó. **Why:** en la ronda 4 se me pasaron 6 casos por correr 5.
- Lección: ante una diferencia app-modelo, probar varias lecturas del spec y elegir por el texto, no por cuál coincide. **Why:** ronda 7, mi lectura de «pasan a» estaba mal.
- Lección: al recomendar una regla, mostrar con un ejemplo qué cambia en pantalla en casos raros. **Why:** H9 con 8e.9 cambió nombres que no mostré en la ronda 6.
- Lección: probar invariante 1 después de cada tipo de pago y el ORDEN de pagos en la misma deuda. **Why:** H8, H1 y H4 salieron solo así.
- Lección: «pantalla A = pantalla B» no ve mutaciones de un dato que las dos leen (S.hours): hace falta el modelo aparte o la prueba exhaustiva. **Why:** v7.66, 4,33 solo lo ve la prueba 1 de U6.
- Lección: comparar pantallas entre versiones y entre sí sin modelo (`coherencia.py`, diff de salidas) encuentra lo que el modelo no ve.
- Al cargar una prueba con exec, quitar la línea que la corre (`asyncio.run(main())` o `G['asyncio'].run(G['main']())`), no la primera coincidencia de texto.
- Nunca editar un script de bash mientras corre; para frenar una cola, un archivo `para`.
- Nunca imprimir la línea `const WEBP=` de `app/index.html`: cambia de número con cada versión (521 en la v7.62, 550 en la v7.63, 17 oct); filtrar con `grep -v "^const WEBP="`, no por número.
