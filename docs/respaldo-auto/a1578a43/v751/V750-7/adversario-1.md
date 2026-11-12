# V750-7 · adversario 1 · **APROBADO**

Parche: `parche.diff`, una línea nueva en `okShared` (`app/index.html:1927`) y la prueba `pruebas/v751/v750-7.py`.
Base: `claude/dreamy-faraday-wt46rh` en 9666926. Mi worktree estaba en f4146a1; lo pasé a esa punta con `git switch --detach` antes de aplicar.
- `git apply --check` y `git apply` corren limpios.
- Mi parche guardado (`adversario-1.diff`) es **idéntico byte por byte** a `parche.diff`. No cambié nada.

Material: `adv1/` (sondas, salidas y las 84 versiones extraídas).

## 1 · ¿Arregla el hallazgo? Sí
**rc-06:** una clave que falta pasaba donde `null` no pasaba.

**Reproducción propia** (`adv1/repro.py`) por el camino real: Ajustes → Restaurar, con FileReader, y después recargar. Corrí 9 casos, de día y de noche, a 390 y 320 px.

| | v7.50 | con el parche |
|---|---|---|
| ¿entra? | entran los 9, «Respaldo restaurado.» | no entra ninguno, «Ese archivo no es un respaldo de Homecoming.» |
| pago sin `ins` o sin `interest` | Hoy «Ya de vuelta en casa **NaN h**», Progreso «**NaN NaN h**» | plan igual, sin NaN |
| deuda sin `balance` | «TU DEUDA EN HORAS **NaN h**», «Son **NaN** horas» | plan igual |
| ahorro sin `balance` | «**NaN** de 3 meses» | plan igual |
| gasto sin `month` | «Marchamo **undefined**» | plan igual |
| deuda sin `min`, `apr` o `due`; gasto sin `amount` | entran (daño por dentro) | no entran |

- Con el parche: ancho del documento igual al de la pantalla en los 4 modos, y `errores: []`.
- **El otro teléfono.** La prueba del arreglador **falla con v7.50** (`SOLO=telefono`, `APP`=v7.50):
  - C aplica y muestra «NaN h» y «Son NaN horas de tu trab…»;
  - D se conecta con los datos rotos.

  Con el parche pasa completa. Todo lo que dice el arreglador lo confirmé valor por valor:
  - 13 archivos rotos no entran (`revisa [false,false]`, aviso de siempre, plan igual, sin raros);
  - el control bueno se restaura;
  - el `null` en pagos sigue sin entrar;
  - C queda en `err` con su plan igual;
  - D no se conecta y ve el aviso de siempre;
  - 12 estados reales dan `[true,true]`;
  - consola vacía. El único 4xx es el `GET /v/… 404` esperado.

## 2 · ¿Rompe algo alrededor? No encontré nada
**Sonda de 202 mutaciones** (`adv1/sonda.py`): borré o puse `null` en cada clave de cada objeto del plan (arriba, deudas, pagos, gastos del año, ahorro y log del ahorro).
- Comparé `okShared` y `okFile` de v7.50 contra el parche.
- **Solo cambian las 54 esperadas**, todas de entrar a no entrar: `balance`, `min`, `apr` y `due` de deudas; `interest` e `ins` de pagos (borrados); `amount` y `month` de gastos; `fund.balance`. Nada pasa de no entrar a entrar.
- Lo que sigue entrando lo apliqué como el otro teléfono y miré las 4 pestañas y las hojas (deuda, gasto, ahorro, pagar, plata extra): **sin NaN, undefined ni Infinity**.
- Salieron 4 «raros» que son de mi sonda, no de la app. Apliqué el plan sin `debts`, `fund`, `yearly` o `payments` sin pasar por `sample()`. `restoreFromFile` sí rellena con `sample()` y exige `debts` y `payments`.

**¿Deja fuera algo que la app de verdad escribe?** Este es el riesgo de endurecer el validador. `load()` no migra nada, así que un teléfono guarda lo que escribió cualquier versión. Revisé las **84 versiones** de `index.html`:
- **Pagos:** las 7 formas de `payments.push` traen `interest` e `ins`. `ins` siempre es `$('pIns')?num('pIns'):0` o `d.ins||0`.
- **Deudas:**
  - la bienvenida usa `apr:20,due:15`, y `debt`/`pay` exigen más que 0;
  - `debtSave` usa `num()` y `due=Math.min(31,Math.max(1,…)||1)`;
  - `wizRead` usa `num()`, `capRate()` y `due:Math.round(num())` con error si no queda entre 1 y 31;
  - los ejemplos traen todo.
- **Gastos del año:** `amount` sale de `num()` y `month` del `select`.
- **Ahorro:** siempre `fund:{balance,monthly}`.
- `num()` nunca da NaN: `||0` en las viejas y finito desde v7.45.

**Versiones mezcladas** (`adv1/cruce.py`): A con v7.50 (caché vieja) y C con el parche. De día a 390 px y de noche a 320 px.
- C entra con el código de A.
- A manda un pago de préstamo con póliza, plata extra, una entrada al ahorro, un gasto del año y una deuda nueva con día y tasa vacíos. C los recibe igual.
- C saca del ahorro y paga; A lo recibe igual.
- A manda una deuda sin `balance`. C no la aplica (`err`, plan igual, sin NaN).
- A la corrige con «Cambiar». **C vuelve a aplicar** (saldo 777 000) y lo mantiene al recargar. El rechazo no deja el par trabado cuando el dato se corrige.
- `errores: []`.

**Pruebas existentes** (leí cada valor):
- `campostest.py`: sale con 0 y `errores_consola: []`.
  - `a3_buenos` todos `[true,true]` (6 ejemplos, sample, uso real);
  - `a3_malos` los 7 rechazados con `igual: true`;
  - `a3_bueno_se_aplica: true`;
  - el resto, igual a lo que la prueba espera.
- `seguridadtest.py` (copia con puerto al azar): todos los `hits` vacíos.
  - Ataques rechazados: `1_cur_joined` y `5_clave_joined` en false, y 4 de `13_validador`.
  - `13_validador_ok: true` y `errores_de_pagina: []`.
- `synctest.py` (copia): 41 valores en true, `errors: []`.
- `syncfix.py` (copia): 16 casos, 99 valores, 0 false, `errores: []`.
- `invariantes.py`: los 8 invariantes en true, idioma 779 = 779, deshacer ok, `errors: []`.
- `mathcheck.py`: 240 escenarios con 0 diferencias, 400 nuevos sin diferencias, `split_sum_bad: 0`.

## 3 · Reglas
- `grep -c '(?<'`: 0 en los 4 HTML de `app/`.
- **I18N:** sin cambios. El diff contra v7.50 (sin la línea WEBP) es **una sola línea agregada**, en la 1927, y el diccionario empieza en la 383. Paridad 779 = 779.
- **Sin texto visible nuevo:** los rechazos usan `restore_bad` y `sy_err_code`/`sy_err_key`, que ya existían.
- `esc()`: no aplica, no se pinta nada nuevo.
- **Edición no ambigua:** la línea nueva aparece 1 vez (`V750-7`) y el parche aplica por contexto.
- **Sintaxis:** un solo `/*` y un `*/` en la línea, y la cadena `&&` sigue en la línea siguiente.
- **La línea nueva no puede tirar error:** va después de `L(o.debts)`, `L(o.payments)`, `L(o.yearly)` y `ob(o.fund)`, que ya exigen arreglos de objetos y un objeto.
- La matemática no cambia (mathcheck arriba).

## 4 · Casos borde
- **Recargar:** después de un rechazo, el plan sigue igual y sin NaN (repro, 4 modos). En dos teléfonos, C recarga con el respaldo activo.
- **Noche y 320 px:** probado en repro y en cruce.
- **Sin deudas:** `debts:[]` y `payments:[]` entran (`[].every` da true).
- **Datos de ejemplo:** los 6 entran.
- **El otro teléfono:** ya conectado, conectando con código, con versiones mezcladas y con recuperación.
- **Fuera de alcance:** `due:0` y `month:1.5` siguen entrando. Es rc-05, que no toca este parche.

## Lo que queda (no bloquea)
1. **Un `null` viejo que ya está guardado.** Antes de v7.45, un monto de 309 dígitos o más se volvía infinito y en JSON quedaba `null`.
   - **Qué pasa:** ese plan ya no se restaura. Si está en el teléfono A, B lo rechaza para siempre (`err`, reintenta cada 30 s) y A no se entera.
   - **Quién lo vio:** el arreglador lo dejó escrito y el skill `code-review` lo volvió a sacar.
   - **Por qué no bloquea:** es lo mismo que v7.50 ya decidió para el `null` en pagos (a3). No encontré otro camino real a NaN o `null` en esos campos. Pide escribir 309 dígitos en una versión de hace días y no haberlo corregido nunca, y la deuda sí se corrige con «Cambiar», como mostré arriba.
   - **Decide Wilmer:** limpiar esos `null` al cargar.
2. **Spec (regla 1):** falta la nota de v7.51 en a3: «tampoco entran si faltan», con la lista de campos. El arreglador no la escribió para no chocar con V750-2. La tiene que juntar quien arme v7.51, junto con subir el caché en `sw.js` y sumar la prueba a la lista de CLAUDE.md.
3. `p.interest!==null&&p.ins!==null` quedó redundante. Es inofensivo y la regla 2 dice no borrar.

## Skills
- **Usé `code-review` (medio)** sobre el diff. Sacó un hallazgo bajo, el `null` viejo del punto 1. Lo pesé y no bloquea, por lo que explico ahí.
- **No aplicaban:** `artifact-design`, `dataviz` y los de documentos. El informe es un `.md` que pide el flujo, no una página.

## Cómo llegué aquí
- **Qué supuse:** que el riesgo de endurecer un validador está en lo que deja fuera, no en lo que deja entrar. Por eso no me quedé con el corpus del arreglador. Miré cómo escribe cada versión esos campos, porque `load()` no migra nada y un teléfono puede tener un plan de cualquier versión.
- **Qué pesé más:**
  - la reproducción por el camino real (FileReader, recargar, dos teléfonos), no solo `okShared` suelto;
  - las versiones mezcladas, porque el caché viejo es lo normal mientras el teléfono no actualice.
- **Dónde tengo dudas:**
  - no probé en un iPhone real;
  - estados de versiones anteriores al primer commit del repo (antes de ccc7fa1) no los pude ver;
  - mi sonda no detecta un NaN que `money()` disfraza de «₡0» (rc-07).
- **Sesgos posibles:**
  - el parche es corto y la prueba del arreglador es buena, y eso empuja a aprobar. Por eso escribí pruebas propias en vez de solo correr la suya;
  - pudo pesar el empujón contrario, rechazar por el riesgo del `null` viejo sin un caso real. Lo dejé como nota.
