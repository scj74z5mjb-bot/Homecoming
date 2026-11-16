---
name: v8-galeria-estados
description: Galería de estados de la v8 (salvaguarda 4, P034): rama claude/v8-galeria, carpeta pruebas/galeria-v8/, cómo se corre y qué falla — 14 nov 2026
metadata:
  type: project
  modified: 2026-11-14T09:25:15.064Z
---

- Hilo «Armar la galería de estados de la v8» (cmsg_0133ZathTTJuAGqCPyYETvPGUrYvaHu8vPMdJD5fBvZjCc), pedido de la directora 14 nov 07:50Z con «Los tres se puede» de Wil. Rama `claude/v8-galeria` (sale de lni42k); solo archivos nuevos en `pruebas/galeria-v8/`, no toca app ni v8/.
- Correr desde `pruebas/galeria-v8/` con `NODE_PATH=$(npm root -g)`: `node galeria.cjs` (~29 min, 4 a la vez), `python3 pagina.py` (salida/pagina/index.html + pliegos WebP), `node comprobar.cjs` (sale 1 si falta algo). `JUNTAR=1` con `ESTADOS=`/`VISTAS=` rehace solo eso.
- 19 estados con datos fijos en `datos/` (los 9 pedidos + 7 ejemplos de demoData + inglés, dólares, terminadas, recién llegado). Sin marcas: Préstamo Popular, Tarjeta Credix y Celular en Gollo renombrados.
- comprobar.cjs: A cobertura contra el código (sh*, PANT, TIPS, SET_F, barra), B estados cumplen su promesa, C sin marcas, D fotos de esta app (huella) sin fallas ni consola, E barrido de toques. FALLA=1/2/3 la hacen fallar. Recorridos y Armá tu plan tienen un paso centinela.
- Hallazgo de app: con todas las deudas en 0, Armá tu plan quedaba sin botón en «Así arrancás». ARREGLADO en lni42k (6c8bdb8a, spec 6v8.13, botón «Listo», prueba v8/wizcero.cjs). Galería unida a lni42k el 14 nov (51e118f9); corrida entera con TRABAJOS=2: 58 min, comprobar en verde.
- Revisión 14 nov 09:43Z halló que comprobar daba verde con fotos cambiadas; desde entonces D mira huella por estado (app+scripts+datos), sha y nombre de cada foto, fotos sueltas, id de lo abierto (`idEs` y `esperado.json`, se reescribe con `ACTUALIZAR=1` tras mirar la galería) y fotos repetidas entre vistas (`IGUALES`). `CAMBIAR=a..e` repiten la revisión. «Riteve» se queda en los datos como en la app (Wil lo aprobó el 14 nov, por la directora; permitido en comprobar C).
- `arte-viejo.cjs` (14 nov, 37964ca1): lista vistas con arte de la v7. Contra 7e216f1f solo el álbum y el sticker de cerca (votados «se quedan», VOTOS.md línea 11). EN ESPERA: la directora avisa cuando la v8 unida esté subida para correr la galería entera otra vez.
- Lección: `node -e "require('./galeria.cjs')"` CORRE la galería entera; para revisar sintaxis, `node --check`. Nunca `pkill` (memoria [[v8-reacomodo-por-area]]).

**Why:** el constructor principal tiene que usarla antes de subir la v8; un hilo nuevo no sabría dónde está ni cómo se lee.
**How to apply:** antes de subir a beta-prueba, corrida entera + comprobar en verde + revisor mirando la página entera. Ver [[v8-construir-rama]].
