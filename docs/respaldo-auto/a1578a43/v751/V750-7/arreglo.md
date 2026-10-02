# V750-7 · arreglo (v7.51)

Hallazgo: rc-06 de `verificacion-v750/romper-campos.md` («a3 incompleto: una clave que falta pasa donde null no pasa»).
Parche: `parche.diff`. Base: `claude/dreamy-faraday-wt46rh` en 9666926 (el worktree estaba en f4146a1; lo moví a esa punta antes de empezar). `git apply --check -R` limpio sobre la punta.

## Qué cambia (sin cambio visible, sin texto nuevo)
- `app/index.html`, `okShared`: **una línea nueva**, sin tocar las que ya estaban. Exige `typeof==='number'` en:
  - pagos: `interest`, `ins`;
  - deudas: `balance`, `min`, `apr`, `due`;
  - gastos del año: `amount`, `month`;
  - `fund.balance`.
  Ausente o `null` no entra. El rango lo siguen revisando `ps` y `ns`. `d.ins` y `fund.monthly` siguen opcionales (la app usa `d.ins||0`).
- Comentario `/* v7.51 · V750-7 · … */` en esa línea. Antes de editar, el texto de anclaje aparecía 1 vez (regla 4).
- Si no pasa, sale lo que ya existía: «Ese archivo no es un respaldo de Homecoming.» y «Ese código no existe o ya venció…». Ya conectados, el teléfono no aplica lo que llega y Ajustes muestra el error de respaldo de siempre.
- Por qué una línea aparte: V750-2 cambia la línea `return …` de la misma función. Si yo editaba la línea de deudas, que está pegada, al juntar habría conflicto. Comprobé que los parches de V750-1, 2, 3, 4 y 5 aplican encima del mío (`git apply --check`).

## Prueba nueva: `pruebas/v751/v750-7.py`
Usa `APP` y `CHROME` del entorno, reloj fijo y assert, e imprime JSON aunque falle. Levanta `servidor/local.mjs` en un puerto al azar (20000–59999) y lo apaga al final. `SOLO=archivo|telefono|buenos` corre una parte.
- **archivo:** Ajustes → Restaurar, con 9 claves que faltan y 4 `null`. Revisa que no entre, que salga el aviso de siempre, que el plan quede igual y que las 4 pestañas no muestren NaN, undefined ni Infinity. Control: un archivo bueno se restaura, y el `null` en pagos sigue sin entrar.
- **telefono:**
  - A y C conectados con código. A manda un pago sin `ins` y después una deuda sin `balance`. C no lo aplica y no muestra NaN.
  - D entra desde la bienvenida con datos rotos. No se conecta y sale el aviso de siempre.
- **buenos:** siguen entrando estos estados:
  - los 6 ejemplos y `sample`;
  - la bienvenida;
  - Armá tu plan;
  - una deuda nueva con el día de pago vacío;
  - un pago de tarjeta y uno de préstamo con póliza;
  - plata extra;
  - meter y sacar del ahorro;
  - un gasto del año.

| `index.html` | archivo | telefono | buenos |
|---|---|---|---|
| v7.50 (`git stash` solo de `app/index.html`) | falla: los 13 entran; «NaN h», «Son NaN horas», «NaN de 3 meses», «Marchamo undefined» | falla: C aplica y muestra «NaN h»; D se conecta con «NaN h» | pasa (control) |
| con el parche | pasa | pasa | pasa |

Con el parche: `errores_consola: []`. Único 4xx: `GET /v/… 404`, esperado (al activar se pregunta si la bóveda existe).

## Corpus contra el `okShared` real
`corpus.py` junta 481 estados de las 84 versiones de `index.html` (sample, ejemplos y un uso con pagos y plata extra; 5362 pagos en total). Los pasa por `okShared` y `okFile` de v7.50 y del parche.
Resultado: **0 rechazados en los dos** y 0 diferencias. El verificador había probado su propia regla; esto prueba la de verdad.

## Pruebas existentes con el parche (leí cada valor)
- `campostest.py`: sale con 0 y `errores_consola: []`. `a3_buenos` todo en `[true,true]`. Los 12 false son los esperados:
  - 7 `okShared` de «malos»;
  - 4 `malo` de a5;
  - `dice_ya_anotaste`.
- `invariantes.py`: los invariantes en true. Idioma 779 = 779. Deshacer ok. `errors: []`.
- `mathcheck.py`: 240 escenarios con 0 diferencias. 400 nuevos sin diferencias. `split_sum_bad 0`.
- Estas tres corrieron como copias en el scratchpad, con la raíz del worktree y puertos al azar:
  - `synctest.py`: 39 valores en true. `errors: []`.
  - `seguridadtest.py`: hits vacíos y `errores_de_pagina: []`. Los 6 false son ataques rechazados, igual que antes (`1_cur_joined`, `5_clave_joined` y 4 de `13_validador`).
  - `syncfix.py`: 16 casos, 98 valores, 0 false. `errores: []`.
- Reglas: `(?<` da 0 en el diff. I18N sin cambios. No hay texto visible nuevo. La matemática no cambia.
- Skill `code-review` (nivel bajo) sobre el diff: un punto, «¿la app escribe null o deja fuera esas claves?». Lo descarté:
  - `num()` siempre devuelve un número finito desde v7.45;
  - el día de pago vacío se guarda como 1;
  - el mes sale de un `select`;
  - el corpus da 0 rechazados.

## Lo que no toqué
- **Spec (regla 1):** la nota v7.50 a3 dice «pagos con intereses o póliza en null no entran». Hay que agregar en v7.51 que **tampoco entran si faltan**, y que lo mismo vale para deudas (`balance`, `min`, `apr`, `due`), gastos del año (`amount`, `month`) y `fund.balance`. No lo escribí para no chocar con V750-2, que edita esa misma línea del spec. Lo junta quien arme v7.51.
- No subí el caché de `app/sw.js` ni agregué la prueba a CLAUDE.md.
- `p.interest!==null&&p.ins!==null` en la línea de pagos queda redundante. No lo borré (regla 2).
- Fuera de alcance:
  - rc-05: el mes 13 y normalizar `payday`/`due`/`month`;
  - `salary` u `hours` ausentes por el otro teléfono.

## Riesgo que queda
- Antes de v7.45, un monto de 309 dígitos o más se guardaba como infinito, y en JSON queda `null`. Un teléfono que guardó eso en el saldo, mínimo o tasa de una deuda, en un gasto del año o en el ahorro ya no se puede restaurar ni conectar. Es lo mismo que v7.50 ya decidió para los pagos. Lo veo improbable, pero lo dejo dicho.
- Ya conectados, si el otro teléfono manda algo roto, este sigue reintentando cada 30 s y mostrando el error. Así funciona desde v7.45 con `null`; no lo cambié.
