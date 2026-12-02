# Cruce de Tablero · K265: las 18 pruebas, voto por voto

2 dic 2026, 4:28 a. m. (Costa Rica). Fuente: `/mnt/project-files/revision/2026-12-02-k265/INFORME.md` (Revisión 3, punta e014e78a; su revisor independiente sigue corriendo). Spec leído en la punta de `claude/project-thread-lni42k` (83531ea5).

**La regla.** Salvaguarda 2 (Wil, 29 oct 15:44:55Z, «Todas por el momento, no queda de otra»): «Ningún hilo achica ni pospone un pedido sin las palabras de Wil». El pedido de la directora decía «salvaguarda 1», pero la que habla de achicar es la 2. Marcar una prueba VIEJA deja de medir algo, así que eso necesita palabras de Wil. Actualizar una prueba a la pantalla que Wil votó, sin dejar de medir, no achica nada (6v8.5 punto 2).

## Con un voto de Wil (se actualizan, no se achica)

| Prueba | Qué falla | Voto | Qué hacer |
|---|---|---|---|
| `tuplata` (c), 3 reglas | el recorrido del PRO, `#bgCard` | 6v8.29, fila 39: Wil 16 nov 23:06:29Z, 23:07:26Z, 23:08:06Z y 23:08:07Z | actualizar a la fila «Lo básico» |
| `tuplata` H «Lo que anotaste ›» | la hoja trae «Lo gastado» | 6v8.61 punto 6, P196: Wil 24 nov 01:32:39Z | actualizar |
| `tuplata` H sin PRO | pieza C | «Sin PRO»: Wil 19 nov 23:26Z | ya es regla del LEEME |
| `hoytest` `tour_until_says_payday` | `ct_today3_b` dice otra cosa | 6v8.73: Wil 24 nov 17:12:30Z, «Cambiar cuatro» | actualizar al texto votado |
| `v7105test` teclado | la hoja es oscura | tabla de 6v8, fila 1: Wil 12 nov 03:54:05Z y «Vidrio con crema» 05:08:51Z | actualizar al color votado; los 15 puntos del relleno siguen midiéndose |
| `v7105test` pro-a a pro-d | el PRO | «Sin PRO» | VIEJOS por su renglón (ya dicho) |
| `cuotastest` | «toca» contra «tocaba pagar el 5» | 6v8.86 T1, K151: Wil 25 nov 14:34:08Z, «Sí, los dos» | **actualizar y hacerla correr entera**: hoy se cae en l.280 de 622 (K345) |
| `v7116/bu_fechas` f_dos | dos teléfonos | 6v8.49: Wil 20 nov 06:39:43Z, «Solo tu teléfono» (el informe cita el punto 3 sin hora; la hora es del título de 6v8.49) | VIEJOS por su renglón: la parte está apagada por voto |
| `v7802test` p01 a p06 | «Pegar lo del banco» | 6az.8: Wil 4 nov 21:19:02Z | VIEJOS por su renglón: no va en la beta por voto |
| `v734test` `short_no_week` | lee `#moneyCard`, y «No alcanza por» está en la franja | fila 35 de 6v8.1, votos del 14 nov (tuplata «I c», 54 de 54) | **no es vieja**: la regla se cumple; la prueba tiene que leer la franja |

## Sin cita de Wil (no se marcan VIEJAS: se actualizan o van a Wil)

| Prueba | Lo que hay | Qué hacer |
|---|---|---|
| `tuplata` (b) | «TABLA-95, clase S». No encontré TABLA-95 en el spec. | El Constructor dice de dónde sale; si no hay voto, a Wil |
| `v6bz/ahorrar` | causa probable: capa 58 (6), Wil 17 nov 20:33:57Z. No medida en pantalla. | medir primero; si la causa se confirma, tiene cita |
| `v7111/pestanas_z` | la barra de la v8 es una pastilla flotante. No hay fila exacta. | el Constructor busca la fila de 6v8.1 de la barra; si no la hay, a Wil |
| `v729test` | se cae en l.105 (`#yrSee` escondido por la fila 35, TABLA-95 S) | actualizar y hacerla correr entera (K345): unos 37 estados sin medir |
| `v8/ysi` | error de la prueba: la app «sin la capa» no dibuja cajitas (lectura del Constructor del 29 nov) | arreglar la prueba; no es vieja |
| `v8/sinperdidas` | 224 pérdidas sin clasificar | clasificarlas una por una; las que no tengan voto van a Wil |
| `hoytest` `reel_rolling` | posible error de la app | no es prueba vieja: K342 |
| `tuplata` I b | dudoso | K343 |

## Qué frena la corrida de cierre

- K345, K344 y K346 frenan la corrida o el día de la subida. K342 es un error visual de una pantalla votada. K343 está sin aclarar.
- Orden que propone Tablero, antes de K304, que no frena:
  1. K346 (chico; destapa el último paso de K339).
  2. K342 (la app).
  3. K345 (estados de la beta sin medir).
  4. K344 (las pruebas con cita, y separar las sin cita para Wil).
- El orden lo decide la directora.
