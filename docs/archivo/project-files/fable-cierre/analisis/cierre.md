# Cierre de la beta: P059, K062, P124, P047

Investigación de solo lectura, 9 nov 2026. No se tocó ninguna rama. Versión mirada: v7.112 (`proto/v7112`, 0152db65).

## Hechos, con su fuente

| # | Hecho | Fuente |
|---|---|---|
| 1 | Producción es `main` y sigue en v7.16. | `curl https://nacatamal.netlify.app/sw.js` y `main--nacatamal…/sw.js` dicen `homecoming-v7.16`; `origin/main` = 3ab95358 (28 set) |
| 2 | `beta-prueba` publica v7.111. v7.112 está hecha y sin subir. | `curl https://beta-prueba--nacatamal.netlify.app/sw.js`; `origin/beta-prueba` = 49e133fd; `v7112/app/sw.js:2` |
| 3 | `main` está 2351 commits atrás de `beta-prueba` y tiene 1 propio (una línea de `README.md`). | `git rev-list --count`; `git diff f4146a12 origin/main` |
| 4 | `beta-prueba` no es ancestro de `proto/v7112` (70 contra 73 commits). Se junta con commits de unión. | `git rev-list --count` en los dos sentidos |
| 5 | El PR #1 está abierto contra `main` desde `claude/dreamy-faraday-wt46rh`, que no es la app final (542 commits propios). Unirlo publicaría otra cosa. | lista de PR de GitHub; `git rev-list --count` |
| 6 | `netlify.toml` es idéntico en `main`, `beta-prueba` y v7.112: `publish = "app"`, sin comando, sin cabeceras. | `git show origin/<rama>:netlify.toml`; `v7112/netlify.toml` |
| 7 | El `noindex` que el spec da por puesto en `beta-prueba` no existe: ni en el archivo ni en las cabeceras en vivo. | spec 1550 y 2213; `curl -I` a beta-prueba |
| 8 | No hay rama `beta` ni etiquetas en el remoto. `beta--nacatamal…` da 404. | `git ls-remote`; `curl` |
| 9 | El candado bloquea todo `git push` que nombre `main`. Su mensaje dice: «pedile a Wilmer que lo haga él». | `/home/user/Homecoming/.claude/hooks/no-main.sh` |
| 10 | v7.112 lleva `BETA=true`. El spec dice dos veces: antes de pasar a `main`, `BETA=false`. Con `false`, «Contanos» no existe. | `v7112/app/index.html:939`; spec 1795, 1870, 2213 |
| 11 | Wil, 4 nov 06:06:02Z: «a main pensaba, beta o beta prueba solo lo he usado para probar y reportar bugs». | fila P059 de PENDIENTES |
| 12 | Wil, 4 nov 06:04:09Z: versión final, «le pasamos la revisión gigante adversarial… y de ahí yo doy mi listo para que podamos promover esto a prod». | fila P059 |
| 13 | Wil, 4 nov 15:58:54Z: «necesito que usemos tracer bullets». El tamaño de la ronda no está aprobado. | fila P059 |
| 14 | Wil, 9 nov 07:09:18Z: su otro LLM revisa cuando la beta esté lista, y «antes de que empieces a arreglar, revisas lo que él dice y me digas qué cosas sí, qué cosas no». | fila P124 |
| 15 | La ronda chica del 2 nov: 4 lentes, 11 hallazgos reales, cerca de 1,09 M de tokens, 2 horas. Hojas y datos que entran dieron 5 cada una; fechas, 0. | `/mnt/project-files/revision/p059/cuenta-ronda-chica.md` |
| 16 | PENDIENTES: 193 filas; 27 frenan la compuerta (18 abierto, 8 en curso, 1 sin comprobar). | conteo sobre `scratchpad/PENDIENTES.md`; coincide con `lo-que-falta.md` |
| 17 | Del paquete del 29 oct siguen sin cerrar 11: K001, K004, K017, K025, P006, P007, P038, K023, P005, P010, P045. | `docs/tablero/paquetes/2026-10-29-lo-abierto.md` (claude/tablero) contra PENDIENTES |
| 18 | Hay 9 hilos sin resolver; dos están trabados esperando a Wil. | lista de hilos del proyecto, 9 nov |
| 19 | Ya hay recorridos parciales (`journey.py`, `primerusotest.py`, `wiztest.py`), ninguno de punta a punta con cifras cruzadas. Ninguna prueba se llama «tracer». | `v7112/pruebas/` (109 `.py`) |

## P059 · La ronda adversarial con tracer bullets

**Decisión:** 13 recorridos, uno por prueba de navegador, y 8 lentes más un verificador. El tamaño se le pregunta a Wil; recomiendo la mediana.

Recorridos (reloj fijo; cada cifra se lee en todas las pantallas donde sale y tiene que ser la misma):

1. Primer uso: bienvenida, nombre, 3 preguntas, horas, llega a Hoy, el recorrido sale una vez.
2. Armá tu plan de punta a punta; Hoy, Deudas, Tu plata y Progreso dicen lo mismo.
3. Un mes de pagos: «Ya pagué», plata extra, Deshacer, historial.
4. Tu plata: lo que te llega, lo básico, lo que te queda, semana y quincena, contra Hoy y el recibo.
5. Ahorro de emergencia: apartar, sacar, escalones, tarrito.
6. PRO: activar, grupos, cuánto va a cada grupo; la suma da el ingreso.
7. Vida de una deuda: agregar, cambiar, ¿Y si…?, intereses, pagar la última.
8. Cruce de mes y de año: día de pago 30 y 31, febrero, gastos del año, aguinaldo.
9. Datos: ejemplo, copia, borrar todo, restaurar; y datos de v7.16 abiertos con la final.
10. Navegación: las 17 pantallas de `PANT` y las hojas, Atrás, recargar, día y noche, a 320, 390 y 440.
11. Recorridos 1 y 2 en inglés: ni una frase en español, mismas cifras.
12. Subida de versión: de v7.16 y de v7.111 a la final se actualiza sola; sin internet abre.
13. Lo de la beta: «Contanos», guía, encuesta, recordatorio de calendario; con `BETA=false` la fila no existe.

Lentes: plata entre pantallas; datos que entran; hojas, Atrás, recargar y teclado; fechas y cruces; persona que no lee; inglés; versión vieja y service worker; privacidad y seguridad. El verificador reproduce cada hallazgo: sin reproducción no hay fila. Los recorridos los escribe alguien distinto del que construyó, y cada uno se ve fallar una vez con un error sembrado.

Tamaños (estimación mía, sacada de la ronda chica; no medida):
- Chica: 13 recorridos y 4 lentes. Cerca de 1,5 M de tokens.
- Mediana: 13 recorridos, 8 lentes y verificador, una pasada. Cerca de 3 M.
- Grande: la mediana dos veces, la segunda después de arreglar. Cerca de 6 M.

Recomiendo la mediana: la segunda pasada ya la hace la revisión de Wil con su otro LLM (P124).

## K062 · Cómo entra la final a `main`

**Decisión:** pregunta para Wil. Recomiendo un PR nuevo (no el #1) que une él mismo desde GitHub.

Netlify publica `main` (hecho 1). El PR #1 no sirve (hecho 5). Mecanismo, igual para cualquier camino, después del «listo»:

1. `F` = el commit probado y congelado. Etiquetas: `prod-v7.16` en 3ab95358 (ancla de vuelta) y `final-v7.NNN` en `F`.
2. Commit de unión `U` con padres `main` y `F` y el árbol de `F`: `git commit-tree F^{tree} -p origin/main -p F`. Así no hay choque en `README.md`.
3. Comprobar: `git diff U F` vacío y `git merge-base --is-ancestor origin/main U`.
4. Subir `U` a una rama `produccion/v7.NNN`. El candado lo permite.
5. Camino a `main`: PR nuevo que une Wil; o, sin PR, `git push origin U:refs/heads/main` (avance simple, sin forzar), que hoy el candado bloquea.
6. Comprobar en vivo: `nacatamal.netlify.app/sw.js` dice la versión final.
7. Vuelta atrás: en Netlify, «Publish deploy» del despliegue anterior (no toca git); o revertir `U`. Nunca push forzado.

Sin PR solo hay dos caminos: levantar el candado una vez (cambia una decisión de Wil del 2 oct) o cambiar en Netlify la rama de producción (y `main` queda vieja).

**Segunda pregunta, pegada a esta:** ¿qué versión usan los probadores? Si usan la de `main` con `BETA=false`, se quedan sin «Contanos». No encontré que Wil lo haya contestado.

Antes del paso 5: decidir `BETA`, mirar Usage en Netlify (solo Wil lo ve) y pasar a mano la línea de `README.md` de `main`.

## P124 · Orden entre «beta lista», la revisión de Wil y el arreglo

**Decisión:** el orden lo fijan las palabras de Wil (hechos 12 y 14); no hay pregunta nueva. Son los pasos 7 a 11 de abajo. Falta armar el paquete para el otro revisor: enlace, commit, `index.html` sin la línea del arte (1,0 MB), `sw.js` y la lista de recorridos.

## P047 · Lo que dejaron abierto los hilos

**Decisión:** se cierra cuando las 27 filas estén en «hecho», «unida» o «descartado» (o en «después» con palabras de Wil), los 9 hilos estén resueltos y la compuerta diga ABIERTA. No hay pregunta nueva.

Pude comprobar: los estados en PENDIENTES, las 11 filas del paquete que siguen abiertas y la lista de hilos. No pude comprobar: que cada «hecho» sea cierto, el kanban, ni lo que solo se ve en el iPhone.

## Orden de cierre completo

1. Wil contesta lo pendiente: tamaño de P059, camino de K062, `BETA`, y lo del domingo (P118, K063, P007, P006).
2. Se terminan las filas de construcción; la versión sube a `beta-prueba`; suite completa con las dos letras y consola limpia.
3. Se escriben los 13 recorridos y se ve fallar cada uno. Quedan en la suite.
4. Ronda adversarial sobre ese commit. Cada hallazgo reproducido es una fila y una prueba que falla.
5. Arreglos; versión nueva; suite y recorridos en verde.
6. P047: todo cerrado menos P124 y K062; hilos resueltos.
7. Se congela el commit `F` y se le avisa a Wil: «beta lista», con enlace, commit y paquete.
8. Wil prueba en el iPhone y corre su otro LLM sobre `F`.
9. Se revisa cada punto del otro LLM (sí, no o duda, con reproducción) y se le lleva a Wil antes de arreglar.
10. Wil dice qué va; arreglos con prueba que falla; pasada corta solo sobre lo cambiado; nuevo commit congelado.
11. Compuerta: `PUERTA_BETA=1 bash tools/pendientes-check.sh` dice ABIERTA. Wil da su «listo».
12. Se pasa a `main` por el camino que Wil eligió (K062).
13. Se comprueba producción en vivo, se cierra el PR #1 si Wil quiere, y ESTADO y BITACORA quedan al día.

## No comprobado

- No comprobado en Netlify: la rama de producción del sitio (solo la vi por lo que responde en vivo), los créditos, y que las funciones (`/api/cal`, respaldo) corran en producción.
- No comprobado en iPhone: nada de esto.
- No comprobado: si `nacatamal.netlify.app` tiene datos reales de alguien en v7.16, ni que esos datos entren bien a la final (lo cubren los recorridos 9 y 12, que no existen todavía).
- No comprobado: cuánto uso semanal le queda a Wil; los tamaños en tokens son estimaciones.
- No corrí `pendientes-check.sh` ni la suite.
- No leí los 9 hilos enteros; solo títulos, estado y lo último.
- `docs/ESTADO.md` no existe en `proto/v7112`; usé el de `claude/tablero`, que es del 5 oct.
- No sé si `presupuesto.html` debe seguir publicada: el spec (1501) dice quitarla de `beta-prueba` y en vivo responde 200.
- No comprobé si Wil puede unir un PR desde su teléfono; él no tiene computadora (DECISIONES, W54, 10 oct).
