# Auditoría de la regla 6 y choques entre ramas · 14 nov 2026

**Pedido.** La directora me pasó a las 07:15:31Z dos mensajes de Wil del chat del project:
- «TODO» (07:13:55Z, cmsg_0133ZathTTJuAGqCPyYETvPGX3H7A6XSHbCWSA5Z4Dxoh3);
- «Necesito que revises bien que no suban nada sin antes verificar que NO hay conflicto» (07:14:34Z, cmsg_0133ZathTTJuAGqCPyYETvPGDvuf513LcTwoCBBaNvKqD4).

Me pidió dos cosas: la auditoría semanal de la regla 6 (P033), que compara `docs/PENDIENTES.md` contra git, y revisar si chocan los cambios en `app/index.html` de los dos constructores v8 y de App (v7.116).

**Qué audité.** Solo leí. No toqué ninguna rama.
- **La lista:** `claude/tablero` @ a295ee69 (07:11:49Z, `PENDIENTES.md` md5 0cb7a0b4). La repetí sobre fb7e2f24 (08:42:54Z, md5 47a159b8) y sobre acf4d54a (09:13:48Z, md5 b1b85ce0): ninguna fila «hecho» cambió. En acf4d54a solo entró K103 (abierta) y cambió el texto de P140.
- **Los choques:** los medí tres veces, a las 07:35Z, a las 08:53Z y a las 09:33Z, sobre `beta-prueba` @ 4aacf93d (v7.115) y estas ramas:

| Rama | Quién | 07:35Z | 08:53Z | 09:33Z |
|---|---|---|---|---|
| `claude/project-thread-lni42k` | v8, constructor 1 | acbce98b | acbce98b | 0ed1af8c |
| `claude/v8-paralelo` | v8, constructor 2 | 76d35dd0 | 4b9b2581 | 7efe1950 |
| `proto/v7116` | App | 249ee3d9 | d542fde4 | e104b0ae |
| `claude/v8-galeria` | nueva | — | 7f42d54d | 7f42d54d |
| `claude/tiendas` | nueva | — | 1b532b1a | 1b532b1a |

A las 09:33Z los choques tienen la misma forma que a las 08:53Z. Lo que cambió: el constructor 1 arregló R3, y R4 en su rama.

## En corto

- **La lista está sana.**
  - Las 155 filas «hecho» tienen evidencia.
  - Existen los 153 commits que citan, si se bajan todas las ramas.
  - De lo que una fila dice que está en una rama, cuadran 177 de 177 frases con «beta-prueba» y 86 de 86 pares «rama @ hash».
- **Barrido:** revisé 810 archivos `.md` distintos en 8 ramas. Los 2 que dicen INCOMPLETO o PARADO tienen su fila.
- **Choques:**
  - Los dos v8 chocan entre sí en el `index.html` armado. Se resuelve con `armar_v8.py`.
  - Cualquiera de los dos v8 con la v7.116 choca en 9 archivos.
  - Hubo un choque que git no marca: el mismo pago decía «pagado el 28» en «Tus cuotas» y «pagado el 28 nov.» en «Pagos de este mes». **Arreglado** a las 09:22Z (fuente en 71ef7899, app armada en 4f2e37a4). Sobre la unión de 09:33Z, «Pagos de este mes», «Tus cuotas» y la parada de Deudas dicen «pagado el 28 nov.».
  - La prueba de versión del v8 salía en rojo. **Arreglado** en el constructor 1 (4f2e37a4, 09:22Z). El constructor 2 sigue en rojo hasta que ponga la misma versión o se una.
  - La v7.116 se une limpia sobre `beta-prueba`, pero su caché todavía dice v7.115.
- **Pruebas sobre la unión de prueba v8 + v7.116:**
  - Ninguna da una cifra o un texto mal.
  - Pruebas v8: 16 de 18 en verde. `atras` da lo mismo que en el v8 solo. `sinperdidas` da las mismas 25 pérdidas que el v8 solo y una más, que viene de la v7.116, no del v8. Contra la v7.116 sola, la capa v8 pierde lo mismo que el v8 solo, salvo 4 rutas donde «Contanos» muestra otro número de versión: la prueba solo acepta 7.114 y 8.0-vista1.
  - 5 pruebas de la v7.115 y la v7.116 no corren sobre el acomodo del v8: tocan botones que el v8 movió o cuentan como falla lo que el v8 movió con aprobación. Hay que pasarlas al acomodo nuevo antes de subir la v8, por la regla de la garantía.
- **Para arreglar:** 3 cosas de la lista (C1–C3) y 3 de las ramas (R1, R2 y R5). R3 ya está; R4 está en el constructor 1 y falta en el 2. Dos son decisiones de Wil: cerrar el PR #1 y cuál regla manda en K033.

## 1. La lista contra git (regla 6, P033)

| Prueba | Resultado |
|---|---|
| Estados (a295ee69, 240 filas) | 155 hecho, 33 abierto, 23 unida, 22 después, 4 en curso, 3 descartado. En fb7e2f24 son 242 filas: entraron P139 y P140, y 155 siguen en «hecho» |
| Cada fila «hecho» tiene commit, aviso o `cmsg_` (regla 2) | 155 de 155 |
| Commits citados en filas «hecho» existen | 153 de 153, con todas las ramas bajadas. Con menos ramas fallan (C1) |
| Commit nombrado en una frase que dice «beta-prueba» está en `beta-prueba` | 177 de 177. La búsqueda marca otros 5 pares, pero esas frases no dicen que el commit esté ahí: P085 nombra beta-prueba más adelante, y K033 cuenta commits |
| Pares «rama @ hash» (el hash es ancestro de esa rama) | 86 de 86 |
| Avisos citados existen | 19 de 19 |
| Lectura a mano: 111 filas «hecho» nuevas desde el 1 nov y 13 viejas con texto cambiado (`nuevas.py`); el asunto de cada commit contra lo que dice la fila | 124 de 124 cuadran. C2 y C3 son sobre los hechos que la fila afirma, no sobre sus commits |
| Filas «hecho» cuyas últimas 3 frases dicen «falta», «espera» o «queda» | 24. En 23 lo resuelve una frase más adelante de la misma fila; en K062 no (C3) |
| Muestra de mensajes citados: P016, P095, K004, K034 y K062, más la tarjeta de P135 (`decide` con `chosen_by` de Wil, 13 nov 22:31:23Z) | 6 de 6 son de Wil, con la hora y las palabras que dice la fila. En K062 el mensaje existe, pero la captura no la vi. La tarjeta de K083 no la comprobé |
| `tools/pendientes-check.sh` con todas las ramas `claude/*` bajadas | `OK` y `barrido: OK`, en las dos versiones de la lista |
| `PUERTA_BETA=1` | fb7e2f24: «puerta de la beta: CERRADA, 38 fila(s) abiertas» |

### C1 · conviene arreglar (Tablero) · la prueba de la lista no baja todas las ramas que la lista cita

- `pendientes-check.sh` baja App, Diseño, Tablero, `beta-prueba` y `proto/*`. No baja `claude/narrativa`, los dos v8 ni `claude/tiendas`.
- En un clon que no tiene esas ramas (por ejemplo, uno hecho con `--single-branch`), el escéptico contó 20 fallas en 12 filas sobre a295ee69:
  - P089–P094, que citan bfc58e90, solo en `claude/narrativa`;
  - K096, K101, P127, P131 (en «hecho»), P134 y P137, con 13 commits que solo están en las ramas v8.
- En fb7e2f24 se suma P140: 1b532b1a solo está en `claude/tiendas`.
- Con un `git clone` normal, que trae todas las ramas, la prueba pasa.
- Además, el barrido solo mira `docs/` de App, Diseño y Tablero. Yo barrí a mano 8 ramas y todas sus carpetas (`barrido.py`): 0 archivos sin fila.
- **Arreglo:** que el `git fetch` y el barrido usen `+refs/heads/claude/*`.

### C2 · conviene arreglar (Directora + Tablero; decide Wil) · lo que dice K033 ya no es cierto, y hay dos reglas escritas que se contradicen

- K033 está en «hecho». Dice: «Desde el 31 oct 20:46Z hay 0 en las cuatro ramas» (commits con el nombre de un modelo en la línea `Co-Authored-By`).
- Esa frase entró el 1 nov a las 23:15:36Z (0c2718d5). Ya era falsa cuando entró:
  - ee1edc77 (1 nov, 10:42:50Z, hoy en `beta-prueba`) lleva un nombre de modelo;
  - 478a9591 (Diseño, 1 nov, 23:14:52Z, 44 s antes) también.
- Conteo de hoy (`modelo.sh`, por fecha de autor desde el 31 oct 20:46Z):

| Rama | Con nombre de modelo |
|---|---|
| Diseño | 70 de 72 |
| Tablero | 251 de 306 |
| Narrativa | 19 de 22 |
| `beta-prueba` | 26 |
| v8, constructor 1 | 137 |
| v8, constructor 2 | 148 |
| `proto/v7116` | 26 |
| App (`claude/dreamy-faraday-wt46rh`) | 0 de 11 |
| **Distintos en esas 8 ramas** | **492**, de tres modelos |

- **De dónde viene:** la instrucción de firma que el entorno le da a cada hilo pide el nombre del modelo en esa línea. La vi en este hilo.
- **Dos reglas escritas que se contradicen:**
  - K033 y la memoria del project (`commits-sin-nombre-de-modelo`) dicen que la línea sea `Co-Authored-By: Claude <noreply@anthropic.com>`, sin modelo.
  - `docs/ESTADO.md` de Tablero, línea 186, permite el nombre dentro de esa línea («con el trailer de la sesión […] que pide el entorno»).
- **Arreglo:** volver a abrir K033 con esta cuenta. Wil decide cuál de las dos reglas manda y si va el candado (un hook `commit-msg`). Lo publicado no se reescribe.

### C3 · conviene arreglar (Tablero; decide Wil) · K062 está en «hecho», pero cerrar el PR #1 no tiene fila

- K062 termina así: «Queda para App: corregir el spec (el noindex se queda en main) y, con el sí de Wil, cerrar el PR #1».
- Lo del spec ya está: la línea 2214 dice «Cambia el 11 nov», en `beta-prueba`, en los dos v8 y en `proto/v7116`.
- Lo del PR #1 no está en ninguna fila. El PR #1 sigue abierto, de `claude/dreamy-faraday-wt46rh` contra `main`, con `mergeable_state: clean` (GitHub, 14 nov 08:2xZ).
- **Por qué importa:**
  - `main` sirve la v7.16. El PR trae la v7.51. Unirlo por error publicaría la v7.51 en producción sin el sí de Wil.
  - La rama del PR es la rama viva de App. Lo que App suba ahí entra al PR.
- **Arreglo:** abrir una fila «cerrar el PR #1 sin unir» que espere el sí de Wil.

## 2. Barrido: archivos que dicen INCOMPLETO o PARADO

La regla es la de `pendientes-check.sh`: «INCOMPLETO», «PARADO» o «parado por el límite» en las 5 primeras líneas de un `.md`, sin contar `docs/respaldo-auto/` ni la bitácora.

- **Ramas** (`barrido.py`): App, Diseño, Tablero, Narrativa, los dos v8, `proto/v7116` y `beta-prueba`, en todas las carpetas.
  - Suman 2,353 archivos rama por rama: 810 distintos por ruta y contenido.
  - Tienen la marca 2: `docs/investigacion/2026-10-21/cajitas-barrido/LISTA.md` y `docs/investigacion/2026-10-21/yapagaste-binario/LEEME.md`. Los 2 tienen su fila.
- **Commits** desde el 14 oct que dicen «parado por el límite»: son 3 (39253994, 46b4ab70 y 5b3ba5b7), y los 3 están en la lista.
- **Carpeta del project:** 247 archivos `.md` desde el 1 nov, en 8 carpetas y hasta 4 niveles (el comando está en el LEEME). Ninguno tiene la marca.

## 3. Choques entre ramas

Hice uniones de prueba con `git merge-tree --write-tree` (`choques.sh`). Solo crean objetos en mi copia: ninguna rama cambió.

| Par (08:53Z y otra vez 09:33Z, mismo resultado) | Base | Resultado |
|---|---|---|
| v8 constructor 1 + v8 constructor 2 | a5f8bde3 | **Chocan** en `app/index.html`: 1 bloque |
| cualquiera de los dos v8 + `proto/v7116` | 7cb5675d (v7.114) | **Chocan** en 9 archivos |
| `proto/v7116` sobre `beta-prueba` | — | Unión limpia; el árbol unido es igual al de `proto/v7116` |
| `claude/v8-galeria` + v8 constructor 1 | acbce98b | Limpia. Solo agrega `pruebas/galeria-v8/` y hereda el choque de R1 con el constructor 2 |
| `claude/tiendas` + `proto/v7116` | — | Limpia. Es `beta-prueba` más 3 commits fuera de `app/`, así que con el v8 hereda los choques de la v7.115 (R2) |

### R1 · Los dos v8 chocan en el `index.html` armado
- **De dónde sale:**
  - El constructor 1 agregó `v8/js/19-cuotas-pagado.js` (fila 32). El constructor 2 agregó `v8/js/50-y-si.js` (fila 33).
  - `herramientas/armar_v8.py` pone los módulos en orden por nombre, al final de la capa. Después de `18-camino.js`, los dos nuevos quedan juntos, y eso da un bloque de choque.
  - Las fuentes son archivos distintos y no chocan. El spec y el resto se unen solos.
  - Va a volver a pasar cuando dos módulos nuevos caigan juntos en el orden.
- **Cómo se resuelve:**
  1. Unir la otra rama, por ejemplo con `git merge origin/claude/v8-paralelo` en una copia de la rama del constructor 1. La unión de los dos v8 la coordina la directora.
  2. No tocar el bloque a mano. Correr `python3 herramientas/armar_v8.py`, que reescribe la capa entera desde `v8/js` y `v8/css`.
  3. Correr `python3 herramientas/armar_v8.py --comprobar`.
  4. Correr las pruebas v8 enteras.
- **Comprobado** (escéptico, sobre el árbol unido de 08:53Z): «capa v8 armada», «index.html tiene la capa v8 al día», 0 marcas de choque, módulos 18, 19 y 50.
- **Otra vez a las 09:33Z** (0ed1af8c + 7efe1950): los mismos pasos dan «index.html tiene la capa v8 al día» y 0 marcas. Entran 22 módulos, igual que a las 08:53Z.
- **Ojo con el caché:** los dos salen de `homecoming-v8.0-vista2`. Si cada uno lo sube por su cuenta, pueden terminar con el mismo nombre y cosas distintas.

### R2 · Cualquiera de los dos v8 con la v7.116 choca en 9 archivos
- **`app/index.html`:** un solo bloque, la línea `APP_V` ('8.0-vista2' del constructor 1 o '8.0-vista1' del constructor 2, contra '7.115').
- **`app/sw.js`:** `CACHE` y los íconos de `CORE` (-v3 en el v8, -v2 en App).
- **Cinco pruebas** fijan el nombre del caché: `v7100/cache.py`, `v758test.py`, `v760b.py`, `v760test.py` y `v764/q24.py`. Al unir hay que poner el caché nuevo, no el de un lado ni el del otro.
- **`v751/v750-4.py`:** el choque es de fondo. El v8 cambió cómo la prueba espera la bienvenida (`.fl-cielo`). La v7.116 cambió qué pasa con 21 nueves (6bu.4: tope con `num_big`, no avanza). La prueba unida tiene que llevar las dos cosas.
- **`pruebas/v8/atras.cjs`:** la v7.116 copió una versión vieja del v8 (34bb279e). Se queda la del v8.
- **De fondo:** el v8 está armado sobre la v7.114. No trae la v7.115, que ya está en `beta-prueba`, ni la v7.116. La función `paidOn()` no está definida en ninguno de los dos v8. Sí está en `proto/v7116`.
- **Lo que no choca:** la v7.116 no agrega clases, ids ni `data-action`; solo agrega 10 textos. La capa v8 mueve nodos que la app ya dibujó, así que no pierde marcado nuevo.

### R3 · Un choque que git no marca: «pagado el 28» contra «pagado el 28 nov.» · ARREGLADO a las 09:22Z
- **El choque:**
  - La fila 32 del v8 (`19-cuotas-pagado.js`) escribe `t('paid_on', {day})` en «Tus cuotas».
  - La v7.115 (spec 6bt.1, V-1, R2 de Wil) manda todo «pagado el» por `paidOn()`, que agrega el mes cuando el pago es de otro mes.
  - Git une las dos cosas sin marca.
- **Cómo lo probé** (`sonda_cuotas_real.py`, por el camino de la app):
  1. Reloj en el 28 nov. Ejemplo «cuotas», con noviembre de Refri ya pagado.
  2. Abrí la hoja de pago con el mes de diciembre, escribí ₡35,000 y toqué «Anotar». Se guardó la fecha 2026-11-28 con mes 2026-12, y el saldo bajó de ₡245,000 a ₡210,000.
  3. Pasé el reloj al 1 dic y recargué.

| App (Chromium, 390 px) | «Pagos de este mes» | «Tus cuotas» |
|---|---|---|
| v7.116 sola (249ee3d9) | pagado el 28 nov. | ₡35,000 al mes · faltan 6 · toca pagar el 5 (sin la fila 32) |
| Unión de prueba acbce98b + 249ee3d9 (08:53Z) | pagado el 28 nov. | **₡35,000 al mes · faltan 6 · pagado el 28** |
| v8 sola 0ed1af8c (09:33Z) | pagado el 28 | ₡35,000 al mes · faltan 6 · pagado el 28 nov. |
| **Unión de prueba 0ed1af8c + e104b0ae (09:33Z)** | **pagado el 28 nov.** | **₡35,000 al mes · faltan 6 · pagado el 28 nov.** |

- En la unión de 08:53Z, el mismo pago decía dos cosas en dos pantallas. Eso rompía 6bt.1 y la regla de que ningún dato difiera entre pantallas.
- **Arreglo, 09:22Z:** la fuente cambió en 71ef7899 y el `index.html` armado en 4f2e37a4. `19-cuotas-pagado.js` usa `paidOn()` cuando existe. Sin la v7.115, usa la misma regla y la misma clave `paid_on_m`. La prueba `cuotaspagado.cjs` ya tenía el caso 3b (un pago de otro mes, forzado en lo que devuelve `monthPayments()`) desde decfc7fb (08:16Z).
- **Comprobado a las 09:33Z:**
  - «Pagos de este mes» y «Tus cuotas», por el camino de la app (`sonda_cuotas_real.py`). En la unión con la v7.116, las dos dicen «pagado el 28 nov.».
  - La parada de Deudas, con un adelanto puesto a mano en otra deuda, «Tarjeta» del ejemplo de siempre (`sonda_deudas.py`). En la unión dice «Este mes ₡140,000 · pagado el 28 nov.».
- **El v8 solo** dice «pagado el 28» en «Pagos de este mes» y en Deudas. Es el texto de la v7.114, porque al v8 le falta la v7.115. Se va al unir; no es un choque.
- **Lo que viene:** el spec 6bz de la v7.116 (14 nov, 09:12Z; sí de Wil 09:11:20Z) pide «pagado el …» con `paidOn()` en la fila de Deudas y en «Tus cuotas». Su código todavía no existe. La regla de respaldo del v8 es igual a `paidOn()` (lo comprobó el revisor), así que los textos deberían calzar. Lo confirma la prueba de 6bz de la v7.116, punto 3, si corre sobre el acomodo del v8 al unir.
- **Para App:** el spec 6bz dice que la v8 usa `t('paid_on')` y el día. Desde 71ef7899 ya no es cierto: usa `paidOn()` si está.

### R4 · El v8 fallaba su propia prueba de versión · ARREGLADO en el constructor 1 a las 09:22Z
- En 3a2c677b (04:11:30Z) el caché pasó a `homecoming-v8.0-vista2`, y `APP_V` se quedó en '8.0-vista1'.
- Corrí `SOLO=appv python3 v7112/u4_contanos.py` sobre acbce98b y salió en rojo. Fallaban `ok_APP_V_igual_a_CACHE_sin_v` ([«8.0-vista1»] contra «8.0-vista2») y `ok_la_pagina_tiene_APP_V`.
- Las 5 pruebas de caché de R2 esperaban 'homecoming-v8.0-vista1'. `v7100/cache.py` salió en rojo (lo corrió el escéptico).
- **Arreglo, 4f2e37a4 (09:22Z):** `APP_V` = '8.0-vista2', y las 5 pruebas de caché piden vista2.
- **Comprobado a las 09:33Z** con la misma prueba:

| Árbol | `appv` |
|---|---|
| constructor 1 solo (0ed1af8c) | verde |
| unión de los dos v8 (0ed1af8c + 7efe1950, armada) | verde |
| constructor 2 solo (7efe1950) | rojo: sigue en '8.0-vista1'. Al unir queda en verde, porque solo el constructor 1 cambió esa línea. Pero mientras tanto, por la regla de la sección 4 (punto 2), el próximo push del constructor 2 queda frenado hasta que ponga '8.0-vista2' |

### R5 · La v7.116 se une limpia sobre `beta-prueba`, pero su caché sigue en v7.115
`proto/v7116` @ e104b0ae (09:12Z) todavía tiene `CACHE='homecoming-v7.115'` y `APP_V='7.115'`. Si se sube así, los teléfonos se quedan con la v7.115 (regla 3).

### Pruebas sobre la unión de prueba
La unión es v8 a5f8bde3 (06:42Z, de donde salió el constructor 2) + `proto/v7116` 249ee3d9 (07:17Z). Resolví los bloques con el lado del v8, salvo `v750-4.py`, que tomé del lado de la v7.116. Corrí con `corre.py`, en Chromium y con 4 a la vez.

Después de esa foto, `proto/v7116` agregó 92 líneas y quitó 34 en `app/index.html`, y el constructor 1 cambió 48 archivos desde a5f8bde3. Por eso esta tabla vale como aviso, no como prueba de la unión real. La unión real lleva otra corrida entera (regla de la sección 4, punto 5).

| Grupo | En la unión | Comparado con su rama sola |
|---|---|---|
| Pruebas v8 (18) | 16 de 18 en verde. A 3 las corrí otra vez con tope de 60 min: `cifras` en verde (552 pantallas, 0 fallas); `atras` y `sinperdidas` en rojo | Las 2 también son rojas en el v8 solo (a5f8bde3). `atras` da lo mismo; `sinperdidas` da 1 ruta más, que viene de la v7.116 (abajo) |
| v7.115 y v7.116 (32) | 11 de 32 en verde | De las 21 rojas, 17 también son rojas en la v7.116 sola: es trabajo en curso, con pruebas escritas antes que el código. En la unión no falla ningún caso que no falle sola. `bu_todo` se pasó del tope en la unión y no se puede comparar. `k096_atras` es roja en las dos. En la v7.116 sola, por los 30 toques que ya fallaban en la v7.115 (K096, que viene de la v7.114): en 249ee3d9, K096 todavía no estaba construido. En la unión falla, además, por el acomodo del v8 (abajo). En las dos se pasó del tope de 30 min después del primer caso |
| Rojas solo en la unión | 4 | `v1_pagado_mes` (9 casos de Deudas), `logro_una_vez` (16), `logros_recorrido` (5 controles), `k098_marca` (1 control) |

- **`atras` (v8), igual en la unión y en el v8 solo:** 84 de 111 toques bien, 0 fallas nuevas, las mismas 27 que la v7.114 ya tenía (K096) y las mismas 4 filas de compras a cuotas que en el v8 ya no están en Deudas. En acbce98b, después de esta foto, el v8 cambió su prueba para contarlas como movidas a la parada «Tus cuotas». No la corrí aquí.
- **`sinperdidas` (v8):** comparé tres corridas (`compara_perdidas.py`).
  - El v8 solo contra la v7.114: 25 rutas con pérdidas de 626.
  - La unión contra la v7.114: las mismas 25 y una más, «Hasta tu día de pago» vacío y «Guardar». Esa no la causa el v8: contra la v7.116 sola no sale, porque la v7.116 también deja la hoja abierta.
  - La unión contra la v7.116 sola: las mismas 25, iguales, y 4 más donde «Contanos» muestra «Homecoming 7.115». No es una pérdida: `sinperdidas.cjs` solo acepta las versiones 7.114 y 8.0-vista1 (`VERSION`, línea 317 en a5f8bde3; hoy acepta también vista2).
  - O sea, la capa v8 no pierde nada nuevo de la v7.116. Las 25 son del v8 y le tocan a su constructor; esta foto es vieja y no dice cuántas quedan hoy.
- **Las 4 rojas solo en la unión:**
  - En `v1_pagado_mes`, la prueba busca la fila vieja de «Cuánto va a cada deuda». El v8 la escondió y copió su texto al camino, y ese texto sale bien (R3).
  - Las otras 3 fallan porque un toque no llega en 10 a 30 s. Tocan botones que el v8 movió, por ejemplo `#view [data-action=tour]`: en el v8, el «?» del recorrido vive en el encabezado (6v8.2).
  - En ninguna hay una cifra o un texto mal.
  - A esas 4 se suma `k096_atras`: en la unión cuenta como falla las 4 filas de cuotas y los 6 toques que la fila 26 movió con aprobación a «Anotar» en la barra. Falla por cualquier toque movido, así que con la prueba nueva del v8 seguiría en rojo.
  - Mientras esas 5 no se pasen al acomodo nuevo, lo que la v7.115 y la v7.116 garantizan de los logros, el recorrido, «pagado el» en Deudas, el botón atrás (K096) y la marca del encabezado (K098) no tiene prueba que corra sobre el v8. Por la regla de la garantía, la v8 no sube sin eso.
- **Ojo:** la v7.116 sola la corrí con la máquina cargada, y en 5 pruebas falló más casos que en la unión (`bu_fechas`, `bu_fila`, `bu_igual`, `bu_pegar`, `bu_uno`). Puede haber pruebas sensibles a la carga. No las cuento como choque.

## 4. Regla para que nada suba con un choque (lo que pidió Wil)

1. **Antes de cada `git push`** en una de estas ramas, `git fetch` de las otras y de `beta-prueba`. Después, `bash choques.sh` con el par que se va a unir, no con todas. `choques.sh` solo lee y sale con 1 si el par choca.
2. **Push del v8 a su propia rama:** el choque conocido v8 × v7.116 (R2) no lo frena mientras no se unan. Sí lo frena cualquier prueba en rojo sobre esa rama, sea de `pruebas/v8/` o una vieja como `v7112/u4_contanos.py`. R4 se subió en rojo en acbce98b, y hoy el constructor 2 sigue en rojo en `appv`.
3. **Unión de los dos v8** (la coordina la directora): si el único choque es el bloque armado, se resuelve con los pasos de R1. Las pruebas v8 enteras van después, con reporte «X de Y». Si choca otra cosa, no se une, y el hilo avisa con el nombre del archivo.
4. **La v7.116 a `beta-prueba`:** antes, su caché tiene que decir `homecoming-v7.116` (R5). La unión tiene que salir limpia (hoy sale) y sus pruebas en verde. No toca las ramas v8.
5. **Traer la v7.115 y la v7.116 al v8:** la unión lleva R2 y R3. Las 5 pruebas de arriba pasan al acomodo del v8. Después corren, sobre lo unido, las pruebas de las dos versiones y las del v8. `sinperdidas` se corre con `V7=` la v7.116, no la v7.114, y con la versión de la v7.116 en su `VERSION`. Si no, los cambios de la v7.116 y su número de versión salen como pérdidas.

Guiones: `/mnt/project-files/revision/auditoria-2026-11-14-guiones/` (LEEME.md).

## Cómo llegué aquí

- **Método:** usé el de la auditoría del 1 nov (`extrae.py`, sin cambios). Le agregué la búsqueda por frase y por «rama @ hash», el barrido de 8 ramas y la lectura a mano de las 124 filas.
- **Límites de lo que revisé:**
  - Lo de «el commit dice lo que afirma la fila» lo comparé con el asunto de cada commit, no con su diff entero.
  - De los 224 mensajes citados revisé 6 y 1 tarjeta.
- **Revisión independiente** (regla 12): la hicieron dos agentes, `revisor-entrega` y un escéptico que intentó tumbar cada hallazgo. Los 7 hallazgos se sostienen.
  - Corregí lo que encontraron: el PR #1 no «baja» producción, la sube a la v7.51; las cifras del barrido y de K033 ahora tienen guion; la regla de la sección 4; el caché de la v7.116 (R5); la sonda de R3, que ahora sigue el camino de la app (la primera ponía el pago a mano y no bajaba el saldo).
  - Un tercer pase de `revisor-entrega` revisó lo de las 09:33Z y repitió las sondas y `appv`. Corregí 6 cosas: cómo se comprobó Deudas (la sonda de Deudas pone el pago a mano), los 22 módulos, la contradicción entre R4 y la regla del punto 2, «deberían calzar» en 6bz, una cita de R5 que no estaba en git, y el commit de la galería de las 09:36Z.
  - Un cuarto pase revisó los resultados de las pruebas largas. Corregí 6 frases: `sinperdidas` no da exactamente lo mismo que el v8 solo (1 ruta más, de la v7.116); las 4 de «Contanos» son por la lista de versiones de la prueba; el punto 5 de la sección 4; K098 en la lista de lo que queda sin prueba; K096 se comparó contra la v7.115; y el cambio de acbce98b no lo corrí.
- **Skills:** usé `workflow-authoring` para la revisión independiente. Los demás (páginas, documentos, gráficos) no aplicaban: el informe es un `.md` en la carpeta de Revisión.
- **Dudas:**
  - Los choques son una foto: las ramas seguían subiendo commits mientras trabajaba. Los medí otra vez a las 09:33Z. A las 09:36:45Z, `claude/v8-galeria` ya había subido a 2f46ec1f (solo `pruebas/galeria-v8/`), y su unión con el constructor 1 sigue limpia. Las pruebas largas son de una foto anterior (a5f8bde3 + 249ee3d9).
  - Las sondas corrieron en Chromium, no en el iPhone.
  - En las 3 pruebas que fallan por un toque, no comprobé si el botón movido se puede tocar con el dedo en el v8. Solo sé que la prueba no lo alcanza.
- **Sesgo posible:** busqué choques donde las dos ramas tocan la misma regla de texto o de cifra. Un choque de diseño, por ejemplo dos hojas que se tapan, solo lo verían las pruebas de pantalla.
