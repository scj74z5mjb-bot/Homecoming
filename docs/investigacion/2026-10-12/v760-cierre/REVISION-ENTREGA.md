# REVISION · v7.60 segunda tanda (proto/v760, base 46d8af1, punta b4fff4e)

Spec usado: `/home/user/Homecoming/docs/HOMECOMING-v7-SPEC.md` (rama de trabajo, HEAD 8423cff, 2177 líneas; «Decidido en el cierre de v7.60» l.1224 y «Reglas de M…» l.1243). El spec del worktree (1070 líneas) no trae ni el cierre de v7.60 ni el de v7.59: no chocan, solo falta. Copias en `rev/base`, `rev/punta`, `rev/prefix` (5c3b6a3 = D3 sin el arreglo), `rev/mix` (pruebas de la base con app de la punta). No se tocó el worktree.

## Veredicto
Se puede entregar diciendo: (a) las dos decisiones del constructor que no están en el spec (hallazgo 2) esperan el sí de Wilmer; (b) quedan frases de «primero» sin esconder ni listar (hallazgo 1). No bloquea nada.

## Hallazgos
### Bloquea
Ninguno.

### Importante
1. **La lista de lo que se leyó y se dejó está incompleta/falsa en un punto.** El informe dice que Hoy no tiene frases de orden. Con 2+ cuotas el recorrido de Hoy, paso 4, dice «En «Deudas» ves a cuál le toca primero y cuándo terminás.» (`ct_today4_b`, index.html l.774 ES / l.1184 EN), y Deudas ya no lo muestra (barrido propio, 6 estados × ES/EN, `rev/out_barrido_punta.json`: `tour_today`). Además, en ¿Y si… me entra más? con ₡45,000 sobre Ropa+Tele queda «Los otros ₡5,000 van a Tele.» / «The other ₡5,000 goes to Tele.» (`wi_extra_spill`) mientras «Esa plata va a Ropa» se escondió: criterio distinto para dos frases parecidas, y la segunda no está en la lista del informe. Hoy y los consejos no estaban en las pantallas que nombra el spec, pero la regla pide listar; hay que listarlas o decidir.
2. **Dos cambios que son del constructor, no del spec, y que Wilmer no ha visto:** (a) H12: en el paso 5 con solo cuotas, «{name} queda en cero en {m}.» se esconde si hay empate (`l5`, l.~2509); para que pasara, `cuotastest.py` b6 se reescribió con los tres casos fijados por nombre (`empate=caso in (...)`). El spec solo manda esconder lo que diga «primero» o «pasa a otra»; esa frase no lo dice. (b) ¿Y si… esconde «Esa plata va a {name}» con solo cuotas (también con UNA sola cuota; l.2713). Ninguna prueba lo vigila: `v760b.py` l.307 lo excluye a propósito y `grep` en `pruebas/` no encuentra la frase en otra; si se revierte, nada falla. El informe los marca «decisión mía / lectura mía», bien; falta que vayan a «Necesita a Wilmer» (ESTADO 7b, fila del 8 oct) o se quiten.

### Menor
3. **La selección (D3) la cubre una prueba del propio constructor.** `v760b.py` es independiente pero no ve el error: el mensaje de aeeca12 dice «d3-01 y d3-02: 4 PASA» con el error puesto. Lo que lo ve: `v760c.py` (del constructor) y `campostest.py` a2 (existente). Comprobado por mí: contra 5c3b6a3 v760c falla por valor (sel-01 `'10,000'`, sel-02 `'10,000'`, ime-sel `'500'`; 5 de 7 corridas) y pasa 7/7 en la punta; campostest a2 contra 5c3b6a3 falla (`pagado 610000`, espera 520000) y pasa en la punta. Está dicho en el informe y en CLAUDE.md.
4. **Papeles pendientes** (el informe lo dice): fila nueva en ESTADO 7b («una regla que lee el texto de antes y el de ahora se prueba con selección») y las reglas nuevas en el spec (H12, D3 sin selección, `_cts`, `plan_one` se queda con una cuota, ¿Y si…). Hoy el código de proto/v760 cita secciones que el spec de su propia rama no tiene.
5. **aeeca12 suelto está roto** (campostest a2 falla) y el arreglo llega 5 commits después (b4fff4e). Bien si la rama se entrega entera.
6. **Pegar «5000» sobre «0» deja «05,000»** (d3-01 lo exige; lectura literal de «lo pegado no cambia», derivada por el crítico, Wilmer no la vio). Pregunta barata para Wilmer.
7. `mathcheck.py` no corre con Python 3.13 (`randint` con float; igual en la base). En una copia con un parche de una línea: 0 diferencias. El diff no toca `simulate`.

## Lo que comprobé (todo reproducido por mí)
- `v760b.py` (md5 c03f98b5 = el de d252bc6, sin cambios después). **Base:** 32 FALLA, 3 PASA (t1-02, t3-01, t3-02), 999 s, ninguna EXCEPCION propia (las 4 «EXCEPCION» del texto son la salida de m-02 dentro de t1-01). **Punta:** 35 PASA, 1002 s.
- Pruebas viejas cambiadas: `v760test` c-01 (solo cambia la frase; el nuevo falla en la base, el viejo falla en la punta solo por D2); `v727test` `cuo_one_loan_at_0` true y ninguna otra clave en false; `cuotastest` (modificado): rc 0 en la punta, falla en la base (assert l.352); el original falla en la punta solo en b6 (los 3 empates) → sigue H12, no tapa un error de D1/D2, pero es H12 (hallazgo 2).
- `invariantes` rc 0, paridad 881/881; `campostest` rc 0; `wiztest` rc 0 sin problemas a 390/360/320; `v759test` e8-* 10 PASA (y 54 PASA/0 FALLA hasta el corte por tiempo); `tourtest` completo, solo, rc 0 `malos: []`; `mathcheck` 0 diferencias (con el parche).
- Barrido propio contra base y punta (6 estados × ES/EN): la punta quita exactamente lo de D1 (Primero…, Tu plan empieza por, Ahí los…, Esa plata va a, paso 2 del recorrido de Deudas) y con tarjeta+cuota no cambia nada.
- Escritura propia (17 pasos, Chromium y WebKit): D3 y R3 sin sorpresas; los datos con céntimos no pierden ni ganan decimales; quitar el punto vuelve a P8 b.
- Reglas: 0 `(?<` en base y punta; `sw.js` sin cambios (`homecoming-v7.60`); CLAUDE.md lista `v760b.py` una vez (l.92) y `v760c.py` una vez (l.93); sin nombres de modelo salvo los trailers Co-Authored-By; sin .xlsx; `esc()` en los nombres nuevos (d2-01 prueba nombre con HTML); `plan_budget_min_cuo` en ES y EN; un commit por punto. Nada subido a otra rama (`origin/proto/v760` = b4fff4e).

## Un error mío
Corrí `cuotastest` y `campostest` a la vez que `tourtest`: el completo falló una vez en `girar/light_debts0` (1 cuadro de 181). Solo, pasa; `SOLO=girar` pasó 6/6 en la punta y 3/3 en la base.

## No pude revisar
iPhone, Safari instalado, Android, un teclado real (D3 depende de que `beforeinput` traiga la selección y de cómo compone el teclado); la rama `beta-prueba` real (T1); `journey`, `onbtest`, `v760test` completo, `v760fix`, `tuitest`, `cazatest`, `etiquetadtest`, `botonestest`, `margenestest`, `v758test` (falla igual en la base según el constructor), `v751test`: no los corrí; el diff no toca CSS ni motor.
