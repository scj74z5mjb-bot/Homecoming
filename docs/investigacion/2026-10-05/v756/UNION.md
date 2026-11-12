# Unión de 6l R y v7.56 en `proto/l-cambiar`: informe

Worktree `/home/user/Homecoming/.claude/worktrees/l-cambiar`, rama `proto/l-cambiar`. La rama seguía en `e6f8b37`, sin arreglos nuevos de v7.55. La punta ahora es `d7a4dee`, igual a `origin/proto/l-cambiar`, y empujé después de cada commit.

No toqué `main`, `claude/dreamy-faraday-wt46rh` ni el spec. No abrí ningún .xlsx y no imprimí la línea `const WEBP=`.

## En corto

- **Las dos ramas están unidas**, con merge commits y sin rebase ni push forzado:
  - `proto/r-tumes` (`65c65bb`) y `proto/v756` (`ff48a15`) quedan dentro de `proto/l-cambiar`; lo comprobé con `git merge-base --is-ancestor`.
  - **app/index.html se unió sin conflicto.** Comparé línea por línea lo que entró en el segundo merge y es exactamente el diff de `proto/v756` sobre `e6f8b37`. El primer merge quedó idéntico a `proto/r-tumes`. Las dos ramas no tocan las mismas funciones: 6l R cambia `monthParts`, `freeCash`, `moneyTop`, `shUntil`, `vSavings`, el recorrido de Tu plata, `wizFundPreview` y los ejemplos; v7.56 cambia `vToday`, `vDebts`, `cueCheck`, `wizWhy`, `renderWiz`, `shHist`, `shDebt`, `shBudget` y `stkCardHTML`.
  - Tampoco chocan en el diccionario. R agrega `mn_month` y el espacio duro en `per_mo_amt`. V agrega `pay_more_all` y quita `stk_empty`. La paridad ES/EN da 863 y 863.
- **Hay un choque sin resolver: CLAUDE.md.** Las dos ramas agregan su prueba en la misma línea. El clasificador de permisos me bloqueó la edición de CLAUDE.md por ser «auto-modificación», así que lo dejé como estaba en la rama (con la línea de `rtest.py`). **Falta agregar la línea de `listatest.py`.** Es la línea 75 de `git show origin/proto/v756:CLAUDE.md`, y va debajo de la de `rtest.py`. La tiene que agregar quien tenga permiso para editar CLAUDE.md (el orquestador o Wilmer). La prueba sí está en la rama: `pruebas/listatest.py` y `pruebas/lista6l/`.
- **Caché:** `homecoming-v7.56` en `app/sw.js`, en un commit aparte.
- **La suite completa pasa:** son 36 pruebas, las 30 de CLAUDE.md más `listatest` y `tourtest`, `primerusotest`, `ntest`, `iniciotest` y `cambiartest`.
  - Las 36 salen con código 0. La única excepción fue `v751test`: el caso R4-03 cayó porque su servidor no pudo abrir un puerto al azar (EADDRINUSE 54344, con la otra fila de pruebas corriendo a la vez). Repetido solo, pasa, y sus valores son idénticos a los de 6l R sola. Con eso, `v751test` da 38 de 38.
  - Sin errores de consola en ninguna prueba.
  - `rtest` pasa 30 de 30 y `listatest` 29 de 29, sin inestables ni inconclusos.
  - `mathcheck` en verde: 0 diferencias en 240 + 400 + 88 escenarios.
- **No encontré nada roto por la unión, así que no hice arreglos.** Cada valor que cambia frente a una rama sola es, o un cambio anunciado de la otra rama, o ruido de tiempo, píxeles o puertos que ya varía entre dos corridas de la misma base.

## Commits (primer padre, de `e6f8b37` a `d7a4dee`)

1. `454325a` Unión de `proto/r-tumes`: 6l R, «Tu plata» con «Tu mes». Sin conflictos; el árbol queda igual a `proto/r-tumes`.
2. `467fbc4` Unión de `proto/v756`: v7.56, spec 6l S sin texto nuevo. index.html se unió solo; en CLAUDE.md, ver arriba.
3. `d7a4dee` Caché `homecoming-v7.56`.

## Suite, valor por valor

Comparé cada prueba contra tres referencias: la base `e6f8b37` (suite de R), 6l R sola y v7.56 sola. Saqué del conteo rutas, puertos, segundos, ids al azar y cuadros o milisegundos de animación. Detalle completo en `COMPARACION.txt`; salidas en `suite/union/`.

| Prueba | Contra la base | Contra R sola | Contra V sola |
|---|---|---|---|
| rtest | r01–r21 fallaban en la base, ahora pasan; rc1–rc9 pasan en las dos | **0 diferencias** (841 claves) | no existe en V |
| listatest | 17 fallaban por valor en la base, ahora pasan los 29 | no existe en R | solo tiempos (6,45 s contra 6,46 s en l21) |
| qtest, ntest | «Faltan de anotar» sin «cuota» (ítem 1 de V) | lo mismo (es de V) | 0 |
| achtest | sin la frase del primer sticker (V) y ±1–8 px en «abajo» | solo la frase (V) | ±1 px en «abajo» (V y R lo vieron variar entre corridas de la base) |
| v727test | la fila del 31 dice 30 (V) | lo mismo (V) | V sola caía antes de su arreglo de la prueba; ahora pasa |
| invariantes | i18n 862 → 863 (`mn_month` de R) | 0 | 863 (R) |
| v734test | los 4 clics de R | 0 | los 4 clics de R |
| v751test | R2-04 (V), R2-10 espacio duro y `frases_t` 86 → 85 (R), R6-01 863 (R), EN-10-T1 recibo 866 → 892 px (R), V750-6 y V750-8 (aguinaldo 0 de R7), R9-02 y R9-05 caché v7.56 y bytes | R2-04 (V) y el caché y los bytes | las de R y el caché |
| tourtest | Tu plata paso 2 «muy alto» (R) y tiempos | solo ruido: `max_por_cuadro`, `botones_fuera` ±1–2, `gesto_mide` (varían igual entre las dos corridas de la base) | lo de R |
| cambiartest | 0 | c19 341,3 contra 341,4 px (R ya lo vio; subpíxel) | 0 |
| onbtest, seguridadtest | un tiempo de render / un código al azar | igual | igual |
| las otras 23 | 0 | 0 | 0 |

Las 23 sin diferencias contra las tres referencias: journey, wiztest, v710, mathcheck, stktest, nametest, hoytest, v725test, v729test, synctest, syncfix, v740test, presupuestocheck, presupuestotest, botonestest, margenestest, campostest, cuotastest, etiquetadtest, anillotest, cazatest, iniciotest y primerusotest.

## Reglas que salieron al construir

1. **CLAUDE.md en la unión.** Cuando el único choque es una línea de la lista de pruebas y no puedo editar CLAUDE.md, la unión se queda con la versión de la rama de destino y la línea que falta va en el informe. Lo más cercano a lo aprobado sería tener las dos líneas, pero eso requiere el permiso.
2. **La primera unión con `--no-ff`.** `proto/r-tumes` se podía unir por avance rápido. Usé `--no-ff` para que hubiera un merge commit, como pidió la tarea.

## Lo que se ve distinto al juntar las dos (no es error, pero conviene mirarlo)

- **La fila de la deuda de la bienvenida en Deudas lleva el espacio duro de R.** Esa fila nueva de V usa `per_mo_amt` y dice «₡150,000 al mes · 20% · toca pagar el 15»; con R, «al mes» queda en un solo bloque. Las pruebas normalizan ese espacio y pasan, y en Chromium no cambia nada que se vea. **No comprobado en iPhone.**

## Lo que falta (no lo puedo hacer como subagente)

- **Agregar la línea de `listatest.py` a CLAUDE.md** (ver arriba).
- **Revisores (regla 12):** `revisor-entrega` y `revisor-iphone` no corrieron; no tengo cómo lanzar agentes. Tampoco corrí `/code-review`. Le tocan al orquestador antes de mostrarle algo a Wilmer.
- **El enlace de prueba aparte** no lo publiqué.
- **No comprobado en iPhone ni en Safari:** todo se midió en Chromium 1194.
- **Siguen abiertas las dudas de los dos informes:**
  - R: recibo en inglés a 320, «Cambiar» de «Pago a deudas» sin deudas con saldo, y claves sin uso.
  - V: D9 con un préstamo al 0 %, «Más abajo» que tapa el título a 320, y la fila de «Faltan de anotar» en el paso 5.

## Cómo llegué aquí

- **Supuse** que «no se rompió nada» se prueba así: cada valor de la unión tiene que ser igual al de la rama que lo cambió, o al de la base si ninguna lo cambió. Lo que no cumple eso tiene que ser ruido que ya varía entre dos corridas de la misma base. Comprobé esa variación en tourtest, achtest y cambiartest con las corridas de base de R y de V, que son dos corridas de `e6f8b37`.
- **Pesé más** la comparación línea por línea del diff de index.html que el «se unió solo» de git. Un merge sin conflictos puede juntar dos cambios que se pisan sin que git lo diga. Por eso revisé qué funciones toca cada rama y corrí las pruebas de cada una sobre la unión.
- **Dudas:** el choque de CLAUDE.md queda a medias por un permiso, no por una decisión técnica. R4-03 la di por buena con una repetición, por el error de puerto, y sus valores repetidos son idénticos a los de R. Corrí en dos filas a la vez para ahorrar tiempo, y eso es lo que causó el choque de puertos.
- **Sesgos:** no construí ninguna de las dos ramas, pero soy el mismo tipo de modelo que las construyó y que escribió sus pruebas. Una revisión de otro modelo sigue faltando.
- **Skills:** no usé ninguno. Esto fue unir ramas, correr pruebas y escribir un informe para el orquestador; ningún skill de la lista cubre eso. `code-review` aplicaría a la revisión del contenido de las dos ramas, que queda para el orquestador junto con los revisores.

## Archivos

Todo en `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/build756/union/`:
- `INFORME.md`: este informe.
- `COMPARACION.txt`: la comparación completa contra la base, R y V, y `v751test` caso por caso.
- `suite/union/`: la salida de cada prueba y `_rc.txt`; `v751test-r4-03-repetida.out` es la repetición de R4-03.
- `ref/base`, `ref/R`, `ref/V`: copias de las salidas de referencia (de `R/suite`, `V/suite`, `R/antes.txt`, `R/despues.txt`, `V/antes.txt` y `V/despues.txt`).
- `comparar.py` y `cmp751.py`: los comparadores. `suite.sh`: el corredor.
- `diffR.txt` y `diffV.txt`: los diffs de index.html de cada rama, sin la línea `const WEBP=`.
