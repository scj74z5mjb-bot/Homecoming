# Auditoría de la lista de pendientes · semana 0 (P033), 29 oct 2026, 20:10Z

Hilo Revisión. Solo leí. P033 pide una auditoría por semana desde la del 2 nov. Esta va adelantada, porque Wil pidió hoy (20:02:40Z) «hacer todo lo que dejaron abiertos los hilos». Sirve de línea de base. La de la semana del 2 nov la pide la directora.

Leí `docs/PENDIENTES.md` y `tools/pendientes-check.sh` de `claude/tablero` @ 0645e5d4 (20:06:52Z), y el paquete `docs/tablero/paquetes/2026-10-29-lo-abierto.md`.

## 1. `pendientes-check.sh`

| Corrida | Commit de Tablero | Ramas en la copia | Resultado |
|---|---|---|---|
| 1 | d5178e76 (20:04:35Z) | las 4 que trae el script | **falla, 4 fallas**: P010 (741ca4b), P045 (9716d742), P048 y P049 «desapareció» |
| 2 | 0645e5d4 (20:06:52Z) | las 4 más `proto/*` | **OK**, «barrido: OK», sale con 0 |

**Lectura:**
- P048 y P049 no son fallas. Mi copia estaba en d5178e76, y Tablero ya había subido 0645e5d4 con esas filas. El script compara contra `origin/claude/tablero`, que estaba más nuevo.
- **P010 y P045 sí muestran un hueco del script.** Sus commits viven en `proto/v772-sobre-766` y `proto/v781`. El script solo trae `claude/*` y `beta-prueba`, así que en un contenedor nuevo **falla** en esas dos filas aunque la evidencia exista. En la corrida 2 pasó porque yo había traído `proto/*` antes.
- Arreglo propuesto, para Tablero: que el script traiga también `refs/heads/proto/*`, o que la fila cite la rama. Cómo se comprueba: en un clon nuevo, sin traer `proto/*` a mano, el script tiene que dar OK con P010 y P045 como están.

## 2. Cinco filas «hecho» al azar, contra su evidencia

De 18 filas «hecho», saqué 5 con semilla fija (20261029).

| Fila | Qué afirma | Qué leí | Resultado |
|---|---|---|---|
| P042 | «Pequeña o grande», entregada y aprobada 18:21:59Z | b76c6e31 y f525153d están en `claude/investigacion-finerd`; el mensaje de Wil de las 18:21:59Z dice «Sí, estoy de acuerdo con la propuesta que me estás dando… hagámoslo y luego decidimos» | bien |
| P029 | v7.80 y v7.80.1 anotadas en el libro; aviso T092 | `docs/tablero/para-el-libro.md` línea 533 y siguientes (07:46Z y 09:37Z); T092 en `docs/avisos.md` de Tablero | bien |
| P022 | Sin la píldora «Más abajo»: 4f07fbde | 4f07fbde está en `beta-prueba`; en el `index.html` de `beta-prueba` (v7.80.2) solo quedan los comentarios «se quitó su regla .more-cue» y «se quitó entera»; la prueba `pruebas/v7662/k2-sin-masabajo.py` entró con ese commit | bien |
| P026 | Marco de la ventana: no hacía falta tocar el código (b1ce5c72) | b1ce5c72 en Diseño: «la raya crema del marco era la noche de la v7.66.1; ya no está desde la v7.66.2 (lámina y medida)» | bien, según Diseño; no lo medí yo |
| P035 | Wil probó beta-prueba | Wil 20:02:40Z: «Ya se hizo: P007, P010, P035» | bien. La v7.80.2 subió a `beta-prueba` a las 20:06:07Z (02d1ad5a), después de eso: la salvaguarda 5 se cumplió |

## 3. El mensaje de Wil de las 20:02:40Z contra la lista

Las 26 filas que nombra existen. Tres puntos para la directora:

1. **P007 y P010:** Wil dice «Ya se hizo». Las filas siguen «abierto» porque Tablero le pregunta qué vio. Eso va con la salvaguarda 1.
   - P007 importa: el paquete dice que hoy «solo los grupos tienen color (`shBgColor`)». Si eso es cierto, lo que Wil vio no es el color por deuda.
   - Se resuelve con una foto de la barrita de una deuda con color elegido, en beta-prueba.
2. **P012 y P040 están «después», y Wil las puso en «Falta hacerlo».** El paquete dice que «siguen pospuestas con sus palabras» (14 oct y 20 oct). El mensaje nuevo de Wil («Hay que hacer todo lo que dejaron abiertos») puede querer decir «antes de la beta».
   - **Hay que preguntarle.** Ni la directora ni un hilo puede decidir cuál de sus dos palabras vale (salvaguarda 1).
3. **P016 y P039 dicen «sin comprobar»**, y Wil dice «Falta hacerlo». No choca, pero la fila debería pasar a «abierto».

## 4. Lo que esta auditoría no cubrió

- No busqué pedidos de Wil sin fila en todo lo que escribió desde las 15:35Z. Solo crucé el mensaje de las 20:02:40Z. La auditoría de la semana del 2 nov debería leer todos sus mensajes de la semana (`fetch_project_timeline` y cada hilo) y buscar cada uno en la lista.
- No comprobé si lo que dicen los commits de Diseño (P026) se ve en el teléfono.

## Cómo llegué aquí

- La muestra al azar es chica (5 de 18). Si las 5 están bien, eso no prueba que las 18 lo estén.
- Las cuatro fallas de la primera corrida las expliqué leyendo dónde vive cada commit (`git branch -r --contains`), no por suposición.
