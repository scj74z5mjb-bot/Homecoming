# Revisor de entrega · v7.84 · lógica de `app/index.html` (6aa, 6aa.3, 6ab.1, pgTo, sw.js)

- **Qué se revisó:** `proto/v784` @ `7b16824a` (worktree `/tmp/claude-0/w784`) contra la v7.83.1 publicada (`00d7c54f`, copia congelada en `/tmp/claude-0/s784-base2/app`). Solo lectura y sondas: sin cambios en el worktree, sin commits ni push.
- **Qué no repetí:** la matemática del reparto (informe `revision/v784-pago-extra-reparto-revision-2026-10-31.md`). Miré que B1 y C1 quedaran bien y lo que esa revisión no cubrió: estados raros de la hoja, Deshacer con `grp`, logros, `okShared`, la raya de 6ab.1, `pgTo`, `sw.js`.
- **Rol:** `.claude/agents/revisor-entrega.md`, esfuerzo alto, otro modelo que el autor. Chromium 1243; no hay WebKit ni iPhone.
- **Hora:** 31 oct 2026, ~11:30Z.

## Veredicto

**No bloquea nada. Se puede entregar diciendo tres cosas:** antes de subir a `beta-prueba` hay que (1) traer el commit `00d7c54f` a la rama (H1), (2) cortar la parte de ₡0 que sale cuando la deuda elegida quedó en cero desde otro teléfono (H2), y (3) tener el sí de Wilmer a los textos de 6aa, que el spec dice que no se suben sin él (H7).

Lo central de 6aa está bien hecho: B1 y C1 quedaron como dice el spec, el reparto, Deshacer con partes juntas y no contiguas, los logros, `okShared`, la raya de 6ab.1, `pgTo` y la caché. Las dos pruebas nuevas pasan en la v7.84 y fallan en la v7.83.1 con los controles en verde.

## Hallazgos (del más grave al menos grave)

### H1 · arreglar antes de subir · `proto/v784` no trae la v7.83.1 publicada (`00d7c54f`)
- **Dónde:** la rama. `git merge-base 00d7c54f HEAD` → `3f18376d`. `00d7c54f` **no** es ancestro de `HEAD`; `3f18376d` sí. `origin/proto/v7831` está en `00d7c54f`.
- **Qué pasa:** `00d7c54f` («revisores de entrega: ultimo_pago (A) en tiempo real pasa a informe…; spec 6z.5 y 6z.7 dicen lo que hace el código») cambió 4 líneas del spec y 15 de `pruebas/v7831/ultimo_pago.py`. La v7.84 nació un commit antes, así que `git diff 00d7c54f HEAD` muestra esas correcciones **como quitadas**: el spec pierde las dos frases corregidas de 6z.5 y 6z.7, y `ultimo_pago.py` vuelve a exigir la medida (A), la que el revisor de la v7.83.1 halló inestable (regla del 21 oct: una prueba inestable no es verde).
- **No toca `app/`:** `00d7c54f` no cambia `index.html` ni `sw.js`, así que la app de la v7.84 no revierte nada publicado. El daño es al spec y a la suite.
- **Arreglo:** `git merge proto/v7831` (o cherry-pick de `00d7c54f`) en `proto/v784` antes de publicar.
- **Comprobado:** `git merge-base --is-ancestor`, `git show --stat 00d7c54f`, `git diff 00d7c54f HEAD -- docs/HOMECOMING-v7-SPEC.md | grep '^-'`.

### H2 · arreglar antes de subir · Se anota un pago de ₡0 si la deuda elegida quedó en cero desde otro teléfono con la hoja abierta
- **Dónde:** `app/index.html:2935–2936` (`extraParts`): el bucle mete `{d:x,k:Math.min(rem,x.balance)}` sin mirar si `k` es 0; `app/index.html:2941–2943` (`extraConfirm`) guarda cada parte tal cual. La lista `R` sí filtra por `liveName`, pero la elegida `d` entra siempre.
- **Escenario:** la hoja «Anotar un pago extra» abierta con Tarjeta BAC (₡50,000) elegida; el otro teléfono la paga entera; el respaldo llega y hace `applyShared` + `render(true)` (`syncNow`, 3730), que **no cierra ni rehace la hoja** (medido: `sheetOpen()` sigue `true`, `#xAmt` conserva «51,400»). La persona escribe ₡51,400 y toca el botón.
- **Medido (sonda `c1` y sonda b, Chromium 390):** aviso «Tarjeta BAC debe ₡0. Te sugiero pasar los otros ₡51,400 a Préstamo Popular.» en letra normal, cajitas «₡51,400» y «6 h»; al guardar quedan **dos pagos**: `{debt:d1,total:0,extra:true,grp:…}` y `{debt:d2,total:51400}`; `extraCount` 1; `gave` con `pay1`, `extra1`, `debt1`. En la v7.83.1 el mismo estado no anotaba nada (`extra_over`). El registro de errores de ESTADO (3 oct) ya tiene un «pago ₡0» como error que costó caro.
- **Arreglo chico (decide el autor):** en `extraParts`, `if(k>.005)P.push(…)` (y si la elegida no recibe nada, que la primera parte sea la del campo), o en `extraConfirm` tratar `d.balance<=.005` como F6 (cerrar sin guardar, como cuando la quitaron). Lo mismo cubre H3 si además se vuelve a correr `upd()` al entrar lo del otro teléfono.

### H3 · después · La deuda del campo «¿A dónde va lo que sobra?» la quitaron desde otro teléfono: el aviso y el campo dicen una deuda y la plata va a otra
- **Dónde:** `app/index.html:2935` (`extraParts`: `R.find(x=>x.id===rid)||R[0]`), `2925–2929` (`upd` solo corre con `input`/`change`; nada lo llama cuando llega el respaldo).
- **Medido (sonda `c2` y sonda b):** campo en «Carro» (`dataset.mine=1`), aviso «…pasar los otros ₡1,400 a Carro.»; el otro teléfono quita Carro (`render(true)`); sin tocar nada, el campo y el aviso siguen diciendo Carro; al guardar, los ₡1,400 van a **Préstamo Popular** sin aviso. Misma clase que B1 (el aviso dice una deuda y se anota otra), pero necesita el otro teléfono en esos segundos. En la v7.83.1 no se anotaba nada.
- **Qué haría:** que `applyShared`/`render(true)` vuelvan a correr `upd()` si `#xRest` existe (o que `extraConfirm` compare `$('xRest').value` con `R` y, si no está, muestre el aviso de nuevo en vez de guardar).

### H4 · después · Tocar el botón cuando ya no se puede anotar deja la hoja a medias
- **Dónde:** `app/index.html:2941` (`extraConfirm`, rama `!P`): pone `innerHTML` en `#xPrev` pero no toca las clases `warn`/`hint`, el botón, el campo ni las cajitas, que solo cambia `upd()`.
- **Medido (sonda `c10`):** aviso en letra normal, el otro teléfono deja las otras dos deudas en 0; al tocar «Anotar y pasar lo que sobra» sale «Tarjeta BAC debe ₡50,000.» **sin rojo** (`class="yp-warn hint"`), el botón sigue diciendo «Anotar y pasar lo que sobra», el campo sigue visible y las cajitas dicen «₡51,400» y «6 h». No se anota nada (bien), pero la hoja contradice al spec 6aa.1 punto 2 («el rojo queda para lo que no se anota»).
- **Arreglo:** en esa rama llamar a `upd()` (o repetir el `toggle`).

### H5 · después (proceso) · Commits que juntan cambios y pruebas rojas entre commits
- `435dd34f` («6aa … caché v7.84») junta el código, la caché y 2 líneas del spec (6aa.1 punto 2: «en letra normal, sin el rojo…»): spec dentro del commit de código (regla 1).
- La caché subió en `435dd34f`, pero `v760test`, `v760b` y `q24` (miran la caché) y `v758 p04` (texto `extra_over`) se pusieron al día en `09a34f10`, cinco commits después; `09a34f10` a su vez junta el CSS de 6ab.1 con esas pruebas de 6aa. Es el patrón del registro (19, 20 y 27 oct: «la prueba se pone al día en el mismo commit»).
- `99d08a5a` junta B1, C1, N2 y N6 (cuatro cambios) en un commit (regla 2).
- **Comprobado:** `git show --stat` de cada commit y sus mensajes. **No comprobado:** no corrí las pruebas en `435dd34f`; lo leo de los mensajes y de qué archivos toca cada commit.

### H6 · después (proceso) · Memoria y lista de pruebas
- `CLAUDE.md` no lista `pruebas/v784/pago_extra.py` ni `pruebas/v784/una_raya.py` (`grep v784 CLAUDE.md` vacío); la lista de CLAUDE.md es la que corre la suite.
- `docs/ESTADO.md` no se tocó en la rama (`git diff --stat 00d7c54f HEAD -- docs/` solo trae el spec). CLAUDE.md pide actualizarlo en cada hito.

### H7 · condición de entrega · Los textos de 6aa esperan el sí de Wilmer
- Spec 6aa, cabecera: «Textos de esta sección: mandados a Wilmer el 31 oct 04:32Z; **esperan su sí** (no se suben sin él)». `99d08a5a` agrega `extra_pass_n` también «espera el sí». Los seis textos nuevos (`f_extra_rest`, `confirm_extra_pass`, `pay_toast_n`, `extra_pass`, `extra_pass_n`, `extra_over_all`) están en ES y EN y coinciden letra por letra con 6aa.1 y 6aa.3. Mientras no haya sí, la v7.84 no sube al enlace de Wilmer (regla 12).

### H8 · nota · Dos vara distintas para «deuda con saldo» en la misma hoja
- `app/index.html:2918` (`shExtra`): «¿A qué deuda fue?» lista `balance>.005`. `2932` (`extraRest`): «¿A dónde va lo que sobra?» y el total de `extra_over_all` usan `liveName` (excluye saldo < ₡1 con pago este mes). Una deuda con ₡0,40 y pago del mes aparece en el primer campo pero no en el segundo ni en «Tus deudas suman». Es lo que dice 6aa.1 punto 3 (`liveName`); lo anoto porque la persona la ve en una lista y no en la otra. **No comprobado en pantalla.**

### H9 · nota · Dólares y compras a cuotas
- Medido (sonda `c8`, `S.cur='$'`, Visa $100.40 y «Tele a cuotas» $300, monto $101): aviso «Visa debe $100. Te sugiero pasar los otros $1 a Tele a cuotas.»; se anotan $100.40 y $0.60; saldo de la tele $299.40; «Pago anotado en 2 deudas. 0 horas a casa.» La cuenta está bien; el «$1» por $0.60 es el redondeo de `money()` de siempre (N5 de la otra revisión). Las compras a cuotas sí reciben lo que sobra (`wiOrder` las pone al final); el spec no las excluye.

## Lo que sí está bien (comprobado)

- **B1 y C1 (99d08a5a):** `app/index.html:2926` conserva el campo solo con `dataset.mine`; `2927` lo marca en `change`; `2938–2940` nombra la deuda del campo (`P[1].d.name`) y, con 3 o más partes, cada parte con `wi_part` y `andList`. La prueba del autor `campo_sugerida` lo mide en los dos sentidos (cambia la deuda antes y después de elegir en el campo).
- **Deshacer con `grp` (`3846`):** partes **no contiguas** (`pa`, otro pago `px`, `pb` con el mismo `grp`, como deja la fusión): la pregunta dice ₡51,400 (la suma), se van las dos partes, queda `px`, los tres saldos vuelven exactos, `extraCount` baja de 2 a 1 (sonda `c3`). El `forEach(last=>…)` sombrea `last`; después del bucle `last.gave` es el del último del arreglo: si ese no es el que lleva `gave` (sonda `c4`), cae al camino viejo (`was.has`) y quita `extra1`, `debt1` y `pay1`, que ya no se cumplen. Correcto.
- **«Faltan de anotar» en el reparto (sonda `c5`):** Tarjeta BAC ₡50,000 (b0) + «Faltan de anotar» ₡30,000 (o0 ₡80,000); ₡80,000 a BAC → la sugerida es «Faltan de anotar», dos partes, `dropOnb` se la lleva (`onbGone` con su id), toast «Pago anotado en 2 deudas. 9 horas a casa.», seis logros. Deshacer: vuelve con ₡30,000, `o0` 80,000, `min` 3,000, `onbGone` null, pagos vacíos, logros como antes. Solo cambia el orden de `S.debts` (`unshift` la pone primera): viene de la v7.55, no de este cambio.
- **Logros:** `extraCount` (`3377`) cuenta un `grp` una vez; `s_double` (`3370`) cuenta un `grp` una vez por fecha (dos repartidos el mismo día sí lo ganan, como dice 6aa.3 «por sí solo»). Lo midió además la prueba del autor (`dos_partes` con 3 extras previos: no llega `extra5` ni `s_double`).
- **`okShared` (`3697`):** `(p.grp===undefined||id(p.grp))` con `I=/^[\w-]{1,40}$/`; `gid=uid()+uid()` da 14 caracteres base36. `okFile` pasa por `okShared`; `shared()` copia los pagos enteros (sin lista blanca), así que `grp` viaja en el respaldo y en el archivo.
- **Estados raros de la hoja:** 20 dígitos (sonda `c7`): `extra_over_all` en rojo, cajitas «—», no se anota, la hoja sigue abierta, sin errores de consola; después ₡470,001 reparte en 3 con `extra_pass_n` («₡120,001 a Préstamo Popular y ₡300,000 a Carro»). Una sola deuda y tres con dos en ₡0 → `extra_over_one` (prueba del autor `una_deuda`). Campo escondido con valor viejo: `upd` lo rehace solo si cambian los ids y `extraParts` ignora `rid` cuando no se pasa, así que un valor viejo no se usa (leído; la prueba del autor `campo_sugerida` cubre esconder y volver). Deuda elegida quitada desde otro teléfono: F6 sigue (`!d` → cierra sin guardar).
- **Costo por tecla:** `upd` llama `wiOrder()` (que corre `simulate`) tres veces por tecla (`extraRest`, `extraParts`, `extraWarn`). Con 10 deudas: 1–5 ms por tecla en Chromium (sonda `c9`). No es problema; lo dejo escrito por si en iPhone viejo se nota.
- **6ab.1 (`189`):** `.card .doors.mv-row>.door{border-top:0;margin-top:0}`; `.doors.mv-row` solo se arma en `#payOrder` (`2376`), dentro de una `.card`; especificidad (0,4,0) sobre `.card .door` (0,2,0); no toca colores, así que noche igual. `una_raya.py`: **1 raya en los 12 casos** (320/390/440 × día/noche × con/sin PRO) en la v7.84; **2 rayas en los 12** con la v7.83.1; los controles (inyectar 2, apagar a 0) pasan en las dos. Sin errores de consola.
- **`pgTo` (`2827`, f581a2d3):** con el álbum (pantalla completa, `LK.m=true`, `html.lk-oculto`) abierto desde Progreso y `pgTo(0)`, `LK.y` pasa a 0 y al cerrar la página queda en 0 (sonda `c6`). Es lo que pedía el hallazgo 2 del revisor de la v7.83.1 («que `pgTo` en modo oculto también guarde `LK.y`, como la v7.83»). Único `pgTo` que corre con el candado puesto: `setClose` (`3609`, Ajustes con R4-03). Sin cambio para el candado fijo (`!LK.m`).
- **`sw.js:2`:** `homecoming-v7.84`. Las menciones a «7.83.1» que quedan en `index.html` son comentarios (9).
- **Reglas de CLAUDE.md:** sin lookbehind nuevo; `esc()` en cada nombre que entra a `innerHTML` (`esc(x.id)`, `esc(x.name)` en las opciones; `esc(d.name)`, `esc(P[1].d.name)`, `esc(x.d.name)` en el aviso; `money()` escapa la moneda); seis textos nuevos en ES y EN; `extra_over` sigue en uso en «Ya pagué» (`overMsg`, 2877 y 2897), no quedó muerta; spec 6aa antes del código (8c756437 → 435dd34f) y 6ab antes (d1299368 → 09a34f10); nada en `main`; sin datos privados en el diff. `git status` limpio.
- **Pruebas del autor, corridas por mí:** `v784/pago_extra.py`: PASA en la v7.84 (151 ok + 52 controles, 0 errores de consola); con la v7.83.1 fallan 126 de 198 y los controles pasan. `v784/una_raya.py`: PASA (12/12); con la v7.83.1 fallan las 24 `ok_*_una`/`una_despues` y los controles pasan. `v7662/k5-extra.py` (N6): PASA. `v758test.py` SOLO=p04: PASA en Chromium (termina con exit 1 porque también intenta WebKit, que no está instalado; no es de la v7.84). Las dos pruebas nuevas las escribió otro agente desde el spec y dicen qué sacaron del código (solo ids y selectores); el modelo del reparto está escrito aparte y toma `wiOrder()` de la app, igual que la revisión de la matemática.

## Lo que no pude revisar

- **iPhone ni WebKit:** nada de esto se comprobó en el teléfono de Wilmer. La hoja con el campo nuevo a 320 la midió la prueba del autor en Chromium; no la miré en capturas.
- **El respaldo con dos teléfonos de verdad:** H2–H4 los simulé con `evaluate` (cambiar `S.debts`, `save(true)`, `render(true)`, el mismo camino que `syncNow` → `applyShared`), no con `servidor/local.mjs`. El camino leído coincide (`3730`: `applyShared(M);save(true);…render(true)`).
- **La suite completa** (~64 min): no la corrí. Corrí las dos nuevas, `k5-extra` y `v758 p04`. `v729test` (7b16824a) y `v760/v760b/q24` no.
- **6ab.2** (calendario en la app instalada): no hay código en `app/` de esta rama; está en `beta-prueba` (`adb31e99`) y lo prueba Wilmer.

## Cómo llegué aquí

- Lo que más pesé: dinero que se anota distinto de lo que la hoja dice (H2, H3) y el estado del repo que se publica (H1). H1 lo encontré por el diff de `ultimo_pago.py`, que nadie había tocado en la rama: la única explicación era que la base de la comparación no estuviera en la rama, y `merge-base` lo confirmó.
- Dudas: H2 y H3 necesitan el otro teléfono en los segundos en que la hoja está abierta; por eso H3 va en «después». H2 lo subo a «antes de subir» porque deja un pago de ₡0 guardado (y en el registro ya hay uno) y el arreglo es una condición.
- Sesgos posibles: leí el informe de la otra revisión antes del código, así que pude buscar lo que ella dejó fuera y no lo que ella ya miró; para compensar, volví a comprobar B1 y C1 con la prueba del autor y con mis sondas. No tengo iPhone: todo lo de pantalla queda «no comprobado en iPhone».

## Re-verificación (31 oct, ~12:10Z) · `proto/v784` @ `f7a49d75`

Pedido del coordinador: volver a correr mis sondas de H2, H3 y H4 contra el arreglo (`f7a49d75`, spec `edae4b51`) y contra la versión de antes (`7b16824a`, copia con `git archive` en el scratchpad), y mirar el diff `7b16824a..f7a49d75` de `app/index.html`. Sonda: `scratchpad/sonda784c.py` (usa los mismos pasos que las sondas c1, c2 y c10: la hoja abierta, el cambio del otro teléfono con `save(true)` + `render(true)`, el toque). Sin cambios en el worktree, sin commits ni push.

| Hallazgo | Qué tiene que pasar (spec 6aa.3, línea nueva) | `f7a49d75` | `7b16824a` (antes) |
|---|---|---|---|
| **H1** | `00d7c54f` ancestro de HEAD | **pasa** (`89af79d1`; `git log` lo muestra) | no (ver H1) |
| **H2** · elegida en ₡0 | la hoja se cierra sin guardar | **pasa**: `pagos: []`, `sheetOpen() false`, saldos intactos | **falla**: anota `{d1, ₡0}` + `{d2, ₡51,400}` |
| **H3** · quitaron la del campo | 1.er toque no anota y rehace la hoja con la sugerencia nueva; 2.º anota | **pasa**: 1.er toque `pagos: []`, hoja abierta, campo «Préstamo Popular» (única opción), aviso «…pasar los otros ₡1,400 a Préstamo Popular.»; 2.º toque anota d1 ₡50,000 + d2 ₡1,400 con el mismo `grp` y cierra | **falla**: el 1.er toque anota ₡1,400 en d2 con el aviso diciendo «Carro» y cierra (la sonda no encuentra el botón para el 2.º toque) |
| **H4** · ya no alcanza con todas | rojo, botón «Anotar el pago extra», campo escondido, cajitas «—» | **pasa**: `class="yp-warn warn"` (rgb 179,38,30), botón «Anotar el pago extra», campo escondido, «—» y «—», `pagos: []` | **falla**: letra normal, botón «Anotar y pasar…», campo visible, «₡51,400» y «6 h» |

Sin errores de consola en las seis corridas. Cada sonda falla con la versión de antes con el error que busca.

**Diff `7b16824a..f7a49d75` de `app/index.html`** (dos líneas: `extraParts` 2936 y `extraConfirm` 2941): sin lookbehind (`grep '(?<'` en lo agregado: 0), sin texto nuevo (ninguna clave en `I18N`), sin `innerHTML` nuevo (el aviso se rehace con `dispatchEvent(new Event('input'))` → `upd`). La guarda de H2 (`!(d.balance>.005)`) va antes de leer el monto, como F6. La de H3 compara el `value` del campo con `extraRest(d)` solo si `P.length>1`, así que con una parte el campo escondido no estorba. `sw.js` no cambió (sigue `homecoming-v7.84`, correcto: misma versión).

**Lo nuevo que vi (después, cosmético; nada se guarda):** con la elegida en ₡0 y la persona **siguiendo escribiendo** (así `upd` corre con la deuda en cero), el filtro `k>.005` deja a la elegida fuera de `P` y `extraWarn` arma el aviso con `P[1]`/`P.slice(1)`: con ₡51,401 dice «Tarjeta BAC debe ₡0. Te sugiero repartir los otros ₡51,401 así: .» (lista vacía); con ₡200,000 dice «…pasar los otros ₡200,000 a Carro» cuando irían a Préstamo Popular y Carro. El toque cierra sin guardar (H2), así que no hay dinero mal anotado; es texto raro en un estado de dos teléfonos. Arreglo chico: en `upd`, tratar `d&&!(d.balance>.005)` como `!d` (sin aviso, cajitas «—»), o en `extraWarn` usar `P[0].d!==d` para elegir la rama. Medido con la sonda (archivo `rv_new.json` + corrida aparte); `7b16824a` no lo tenía porque metía la parte de ₡0.

**No comprobado:** iPhone/WebKit; dos teléfonos reales (`servidor/local.mjs`); la suite completa después del merge de `89af79d1` (no la corrí: `ultimo_pago.py` vuelve a (A) como informe, lo leí en el diff).

**Segunda vuelta (`c59379c5`, ~12:40Z):** el caso nuevo (elegida en ₡0 y seguir escribiendo ₡51,401 y ₡200,000; sonda `scratchpad/sonda784d.py`) **pasa** en `c59379c5` (aviso vacío, cajitas «—», campo escondido, botón «Anotar el pago extra», el toque cierra sin guardar) y **falla** en `f7a49d75` («…repartir los otros ₡51,401 así: .» y «…a Carro»); sin errores de consola. El diff `f7a49d75..c59379c5` es una línea de `upd` (`d0&&d0.balance>.005?d0:null`), sin lookbehind ni texto nuevo.
**H2, H3 y H4 repetidos contra `c59379c5`: pasan los tres**, sin errores de consola (`rv_c59.json`).
