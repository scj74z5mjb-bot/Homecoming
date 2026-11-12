# V750-2 · arreglo (v7.51)

Hallazgo: R2 de `verificacion-v750/uso-normal.md` (y la parte «salario» de H1 en `respaldo-y-fusion.md`). Un teléfono con salario 0 no se podía restaurar ni conectar en v7.50.
Parche: `parche.diff`. Lo generé con el worktree en 9666926, la punta de `claude/dreamy-faraday-wt46rh`. `git apply --cached --check` contra esa punta: aplica limpio.

## Qué cambia (sin cambio visible, sin texto nuevo)
- `app/index.html`, `okShared`, una línea: el salario pasa a `ps(o,['salary'])` (0 o más, o sin salario). Las horas siguen pidiendo > 0. Comentario `/* v7.51 · V750-2 · … */` en el mismo lugar. Antes de editar revisé que el texto apareciera una sola vez.
- Spec, nota v7.50 a3: «salario u horas en 0 … no entran» pasa a «horas en 0 …». Agregué que el salario en 0 sí entra, por qué, y que es una corrección de v7.51. **Es una línea del spec: conviene que Wilmer la vea** (regla 1). Vuelve a lo que decía el plan (`salary>=0`, PLAN.md línea 67) y a lo que aceptaba v7.49.
- `pruebas/campostest.py` a3: `salario_0` sale de «malos» y entra en «buenos» (`okShared` y `okFile` en true).
- Prueba nueva `pruebas/v751/v750-2.py`.

## La prueba nueva
Puerto al azar entre 20000 y 59999 para `servidor/local.mjs`, que se apaga al final. Reloj fijo. Imprime el JSON aunque falle. `SOLO=restaurar|conectar|rango` corre un caso.
- 0: teléfono A con salario 0, como lo dejaba v7.20. Recarga y la app abre normal.
- restaurar: A baja el respaldo desde Ajustes (`"salary": 0`). B restaura y le sale «Respaldo restaurado.». Queda el mismo plan, y las 4 pestañas no muestran NaN, undefined, Infinity ni null.
- conectar: A activa el respaldo y da un código. C entra desde la bienvenida y queda conectado, sin error y con el mismo plan. Ya conectados, un pago de A llega a C y un gasto del año de C llega a A. Los dos dicen «Respaldado hace un momento.».
- rango: salario 0 o null entra. Salario −1 y horas 0 no entran. Un archivo con horas 0 da «Ese archivo no es un respaldo de Homecoming.» y no cambia nada.

| `index.html` | restaurar | conectar | rango |
|---|---|---|---|
| v7.50 (sin parche, con `git stash` solo de `app/index.html`) | falla: «Ese archivo no es un respaldo…» | falla: «Ese código no existe o ya venció…» | falla: `salario_0` [false, false] |
| con el parche | pasa | pasa | pasa |

Con el parche: `errores_consola: []`. Hay un solo 4xx, `GET /v/… 404`. Es esperado: la primera vuelta de `syncNow` al activar pregunta si la bóveda existe y después hace el PUT.

## Pruebas existentes con el parche (leí cada valor)
- `campostest.py`: sale con 0 y `errores_consola: []`. `a3_buenos.salario_0` da [true, true]. Hay 11 false, todos esperados: 6 `okShared` de «malos» (antes eran 7, faltaba mover `salario_0`), 4 `malo` de a5 y `dice_ya_anotaste`.
- `synctest.py` (copia en un puerto al azar): 41 valores, 0 false, `errors: []`.
- `seguridadtest.py` (copia en un puerto al azar): todos los `*_hits` vacíos y `errores_de_pagina: []`. Los 6 false son ataques rechazados, igual que antes: `1_cur_joined`, `5_clave_joined` y 4 de `13_validador`.
- `syncfix.py` (copia en un puerto al azar): 16 casos, 99 valores, 0 false, `errores: []`.
- `invariantes.py`: los 8 en true. i18n es 779 = en 779. Deshacer ok. `errors: []`.
- `mathcheck.py`: 240 escenarios con 0 diferencias, 400 nuevos sin diferencias, `split_sum_bad 0`.
- Reglas: `(?<` da 0. I18N sin cambios. No hay texto visible nuevo.

## Lo que no toqué
- No subí el caché de `app/sw.js` ni agregué la prueba a CLAUDE.md. Eso lo hace quien junte v7.51, igual que en los otros arreglos.
- Los pagos con `interest` o `total` en null (la otra mitad de H1) no son parte de V750-2. Siguen rechazándose; eso espera decisión aparte.
- La línea del comentario v7.50 en `okShared` («salario u horas en 0») quedó como estaba. El comentario v7.51 de al lado la corrige. Así no reescribo lo que ya estaba.

## Un error mío
El primer intento de correr las pruebas en paralelo lo armé mal. Dejó dos archivos de 140 bytes en la raíz del contenedor, `/synctest.out` y `/seguridadtest.out`, que solo dicen «can't open file». El chequeo de seguridad no me dejó borrarlos. No tocan el repo. Si querés, borralos a mano.

## Skills
- **Usé `code-review`** a nivel bajo, sobre el diff sin commit. No encontró problemas. Avisó que, si las horas de vida dividieran por el salario sin revisar el 0, saldría Infinity. Lo revisé: `hourly()` y todos los que dividen por ella preguntan antes `hourly()>0`. Por eso sumé a la prueba las 4 pestañas sin NaN ni Infinity.
- **No aplicaban:** `artifact-design` y Docs (no hay página; el informe va en el archivo que pidió la tarea), `dataviz` (no hay gráfico) y los de Office.

## Cómo llegué aquí
- **Qué supuse.** Que el salario 0 es un estado válido: la app ya lo maneja y lo dejaban versiones viejas. También supuse que, como el plan a3 ya decía `salary>=0`, esto corrige v7.50 y no es una decisión nueva. Igual la línea del spec la tiene que ver Wilmer.
- **Qué pesé más.** Que el arreglo fuera de una línea y no aflojara el resto del rango. Las horas en 0 y el salario negativo se siguen rechazando, y la prueba lo afirma.
- **Dónde tengo dudas.** Reproduje el teléfono de v7.20 poniendo `S.salary=0` en el almacenamiento. No abrí la v7.20 de verdad. El verificador sí lo hizo, y el estado que dejaba es el mismo. Tampoco reproduje la pareja que ya estaba conectada antes de pasar a v7.50. Sí probé que, ya conectados, los cambios van y vienen.
- **Sesgos.** Tomé el informe del verificador y el plan a3 como correctos, y los confirmé corriendo la app. Mi prueba usa los datos de ejemplo. Con otros datos no la probé.
