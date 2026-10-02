# Unión del recorrido (proto/tour) en proto/union

- Worktree `/home/user/Homecoming/.claude/worktrees/union`, rama `proto/union`. Sin push. No toqué `/home/user/Homecoming` ni otros worktrees. Para comparar usé una copia de `proto/tour` hecha con `git archive` en `scratchpad/proto/final/tourcopia/`.
- Base común: `e1bc9ed`. `proto/union` tenía 2 commits después: `3ddf8d4` (V750-4 en #wLeft) y `13dfeae` (R2-09 en Progreso B: las fechas del año en curso van sin año). `proto/tour` tenía las 3 rondas del adversario (hasta `e56c9d0`).
- **HEAD final: `17ec9cb`**, árbol limpio.

## 1. Merge
`git merge --no-ff proto/tour` → `4a6536e`. **Sin conflictos.** Git unió solo `app/index.html` (los cambios no se tocan), el spec (6l G al final de la sección y F4 de la unión en otro lugar), `primerusotest.py`, `v729test.py` y el nuevo `tourtest.py`.
Lo revisé después del merge:
- 0 marcadores de conflicto.
- `node --check` del script pasa.
- 0 `(?<`.
- I18N 857 = 857: las 856 de la unión más `ct_debts1_tag`.
- Los cambios de `3ddf8d4` y `13dfeae` siguen en su lugar (`dateWords` con `date_dm`/`date_dmy`, `plainIn` en #wLeft).

## 2. Lo que encontré al correr la suite, y los arreglos (commits aparte)

### `003c519`: el marco quedaba 1 px corrido en Progreso a 320 (regresión que aparece solo con la unión)
- **Qué falló:** `tourtest animacion`, caso `320_progress0_a_1`, con desfase_final **1.14 px** (el límite es 1). Falló en 3 de 3 corridas. Con la copia de `proto/tour` daba 0.5 y pasaba.
- **Causa:** con R2-09 (13dfeae), Progreso es 32 px más corta (las fechas sin año caben en una línea). Por eso, en el paso «Deshacer el último pago», la página queda justo al fondo (scrollY 893 = máximo).
  - Algo de arriba se encoge 0.63 px y el ResizeObserver llama a `tourGo` → `tourLay`.
  - `tourLay` mide lo iluminado y **después** deja la capa en 0 px de alto para medir la página. Con la página al fondo, el navegador la sube 1 px.
  - El marco se calculaba con el `scrollY` de después y la medida de antes, así que quedaba 1 px corrido hasta el próximo resize.
- **Arreglo:** guardar `rsy = scrollY` al medir y usarlo en `off`. Son dos sustituciones de una sola aparición cada una y no hay cambio visible.
- **Medido con una sonda propia:**
  - Antes: marco en la página en 896 contra 897 esperado; un `resize` lo corregía.
  - Después: 897 desde el primer momento.
  - `tourtest animacion` 320_progress0_a_1: 1.14 → **0.5**, igual que la base del recorrido.

### `17ec9cb`: la prueba v750-4 se colgaba con la máquina cargada
- **Qué falló:** en la primera corrida completa, `v751test` dio 37 de 38. V750-4, caso «stickers»: Playwright esperó 30 s a `[data-action=fund][data-k=add]` porque «#tourB1 intercepts pointer events».
- **Causa:** con 6l G los paños del recorrido bloquean el toque afuera, a propósito: sacuden la tarjeta.
  - El consejo de Tu plata se abre a los 700 ms. La prueba tocaba a los 300 ms y, con la suite completa, el toque llegó tarde.
  - Con el recorrido viejo, ese toque pasaba. Sola, la prueba pasa (2 de 2 completas y SOLO=stickers, en la unión y en la copia del recorrido).
- **Arreglo:** solo en la preparación del caso, el consejo de Tu plata se marca como visto antes de `render()`. Ningún assert ni caso quitado: siguen siendo 26 `assert`.
- No lo cambié en la app: el bloqueo es lo que pide el spec 6l G.

## 3. Pruebas
Corridas una por una, en serie y sin otras a la vez. Están en `scratchpad/proto/final/rec/` (primera corrida, antes de los arreglos) y en `rec2/` (final, sobre `17ec9cb`).

| Prueba | Final (rec2) |
|---|---|
| `tourtest.py`, las 14 partes por separado (`SOLO=`) | todas exit 0, `"malos": []`. pegado: peor desfase 0.48 px. animacion: los 12 casos ≤ 0.5 px (los mismos números que la base `r3/fin` del recorrido). girar: 0 cuadros dudosos. 0 errores de consola. |
| `invariantes.py` | i1–i8 true, i6_leaks [], i18n es 857 = en 857 ok, deshacer ok, confirmación ok, recorrido ok, errors []. Igual a la base del recorrido. |
| `hoytest.py` | ningún false, todos los errors_* vacíos. Sin diferencias contra la base del recorrido. |
| `v729test.py` | ningún false ni error. Sin diferencias contra la base. |
| `primerusotest.py` | ningún false ni error. Sin diferencias contra la base. |
| `achtest.py` | los mismos 21 false que la base del recorrido (20 «ve», 1 «img», de antes). Única diferencia contra la base: las fechas sin año y el caso `date_other_year` (true), que es lo que trajo `13dfeae`. |
| `botonestest.py` | 0 false. Sin diferencias contra la base. |
| `v751test.py` | 38 de 38, errores_consola vacíos. |

Entre la primera y la segunda corrida, las seis que no son tourtest ni v751test dan los mismos valores.

## 4. Lo que no hice o queda abierto
- **Caché:** sigue en `homecoming-v7.52` (de la unión v7.51). No lo subí porque el prototipo todavía no se publicó con v7.52 y el spec dice que la versión se numera al unir y publicar (6l, «versión y caché» va después de `/code-review`). Si se publica algo que ya salió como v7.52, hay que subirlo a v7.53.
- **Lo pendiente del informe del recorrido sigue igual:** decisiones de Wilmer (técnica de bloqueo, tarjeta compacta, formas A–E, «Lo que te queda» entera, pantalla muy baja sin marco) y la prueba en iPhone/Safari.
- **Otras carreras parecidas:** varias pruebas de `pruebas/v751/` (r1-02, r2-10, r10-03, v750-8…) cambian de pestaña con `tab=…;render()` y tocan al rato. Hoy pasan, pero con la máquina muy cargada podrían toparse con el consejo de la pestaña como v750-4. No las toqué porque no fallaron.
- **`/code-review` del merge:** no lo corrí. La tarea pedía integrar y probar, y el paso de revisión es aparte en el plan 6l.

## 5. Cómo llegué aquí
- **Supuse** que el 1.14 era una regresión real y no ruido, porque falló 3 de 3 en la unión y pasó en la copia del recorrido con la misma máquina. La sonda lo confirmó: el marco quedaba fijo 1 px corrido. Para v750-4 supuse lo contrario, una carrera de la prueba: pasó sola 3 veces y la causa es un comportamiento pedido por el spec.
- **Pesé más** no cambiar nada visible ni ningún assert. El arreglo de la app es de dos líneas, en el mismo lugar donde nace el error.
- **Dudas:** que el mismo «medir y después cambiar el largo de la página» pueda correr el marco en otros caminos (el modo fijo usa la misma variable y quedó cubierto); todo esto es Chromium, no Safari.
- **Sesgo:** las pruebas que validan el arreglo las escribió el constructor del recorrido. Por eso comparé valor por valor contra su corrida base y medí aparte con una sonda propia.
- **Skills:** no cargué ninguno. Era merge, pruebas y dos arreglos chicos, sin página, gráfico ni documento para publicar. `code-review` aplicaría a la revisión del merge, pero queda para el paso siguiente.
