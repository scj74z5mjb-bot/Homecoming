# R7-04 · Adversario 1 · APROBADO

**Parche:** `scratchpad/v751/R7-04/parche.diff` (copia idéntica guardada como `adversario-1.diff`, `cmp` sin diferencias).
**Worktree:** `wf_781f4aea-675-38`, movido a la punta de `claude/dreamy-faraday-wt46rh` (7e2ce8c; está un commit de spec adelante de 6ed1d74). `git apply --check` y `git apply`: limpios.

## 1. ¿Arregla lo que dice el hallazgo?
Sí, la parte (a) de R7-04 y R3-06 completo. La parte (b) (formulario de Armá tu plan) el arreglador la deja fuera a propósito y lo dice.
- Sin parche (`APP=` copia de `HEAD:app/index.html`): la prueba nueva cae en b1 (`lang: 'es'`, `langOn: 'Español'` tras recargar) y, corriendo `SOLO=b2…b6` uno por uno, los seis casos terminan en `AssertionError`.
- Con parche: `pruebas/v751/r7-04.py` pasa entera, `errores: []`. Leído el JSON: b2 retoma paso 4 con `{debt:500000,pay:60000,sal:0,name:'Ana'}`, final en 91 h, `S` correcto y borrador borrado; b5 acota el paso (5 sin salario → 4; negativo → 0), montos con HTML/1e400/-5 → 0, `<b>Ana</b>` no se ejecuta; b6 ignora y borra el borrador viejo.

## 2. ¿Rompe algo alrededor? (valores leídos, no solo el exit)
- `onbtest.py`: todo `true`, `reload_stays_in_app`, `reset_back_to_welcome`, `demo_loads_sample`; errores `[]`.
- `nametest.py`: todo `true` (`reload_keeps`, `reset_clears`, `escape_*`); `layout: []`.
- `journey.py`: `after_reset_welcome`, `demo_survives_reload` true; `toggle_failures: []`, `errors: []`.
- `invariantes.py`: 8 invariantes true, i18n 779/779 `ok`, `errors: []`. El único «False» es `tour.hidden: False`, idéntico a la corrida del arreglador (tarjeta del recorrido visible): preexistente.
- `v734test.py`: `reload_keeps_wizard`, `draft_cleared` true; `errors_*: []`. El borrador de Armá tu plan no se ve afectado.
- `hoytest.py`: todo true, `errors_*: []`.
- `mathcheck.py`: 240 escenarios, 0 desajustes; 400 nuevos, `{}`; `split_sum_bad: 0`. (No toca números; corrido igual.)

## 3. Reglas
- Regla 4: los tres textos reemplazados aparecen una vez en el `index.html` sin parche (`grep -c` = 1, 1, 1). `KEY+'.onb'` no existía antes.
- Regla 5: `grep -c '(?<' app/*.html` → 0 en los cuatro.
- Regla 6: el nombre del borrador pasa por `cleanName().slice(0,30)` al leer y por `esc()` en `renderOnb` (campo y frase del resultado), como ya pasaba. Verificado con `<b>Ana</b>` (b5), `<i>` tras 2000 letras (E8) y `<img onerror>` en un monto (b5): nada se ejecuta.
- Regla 7: diccionario I18N (líneas 383–1087) byte a byte igual antes y después (`cmp`). En las 9 líneas que cambian no hay ninguna `t('…')` nueva. Sin texto ni diseño nuevo.
- Regla 10: `mathcheck.py` pasa (arriba).
- La validación del borrador (`+x` finito y > 0, si no 0) es la misma que `num()` hace con lo que se escribe (sin tope más allá de `isFinite`), así que un borrador no mete nada que el teclado no pudiera meter.

## 4. Casos borde propios (`adv/adv.py`, 8 casos, todos pasan, `errores: []`)
- E1 · 320 px, paso 3 con deuda anotada, tocar el tema (noche) y recargar: paso 3, deuda 1250000, tema `dark`, sin desborde.
- E3 · «Datos de ejemplo» desde la bienvenida en inglés → Borrar todo → recargar: bienvenida paso 0, inglés, respuestas en cero, `KEY` borrado; el borrador se había borrado al cargar el ejemplo.
- E5 · tema guardado con `S.lang='es'` y borrador con `en`: gana el borrador; volver a español y recargar también se retoma (`<html lang="es-CR">`).
- E6 · paso 5 en inglés, dos recargas y «Entrar»: `S.lang='en'`, nombre, saldo, salario y pago correctos, deuda «All my debts», saludo «Hi, Ana», borrador borrado.
- E7 · `localStorage.setItem` que lanza: la bienvenida sigue avanzando sin errores de consola.
- E8 · borrador con nombre de 2000 letras: queda en 30; paso acotado.
- El cambio de `prefers-color-scheme` llama `render(true)`, así que también guarda el borrador.
- «Otro teléfono» (`syncJoin`): pone `onboarded=true` y llama `render()`, que borra el borrador; no se probó con servidor (la prueba b6 cubre el mismo camino: app armada + borrador viejo).

## Observaciones (no bloquean; el arreglador no prometió lo contrario)
1. **Solo se guarda al avanzar.** Un monto escrito sin tocar «Siguiente» no vuelve (E2: paso 2, campo vacío). Y si salió el aviso «pagás más de lo que te llega», `onbNext` pone `onbData.sal` pero vuelve antes de `render()`, así que el borrador queda con `sal:0`: al recargar se mantiene el paso y lo anterior, pero el salario hay que escribirlo otra vez (E4; después de reescribirlo el aviso sale una vez más y el resultado da 1730 h, correcto). El hallazgo sugería guardar también en `input`. Si se quiere cerrar, es una línea en el `input` de `#onbIn` o un `onbDraft()` antes del `return` del aviso; decisión del integrador.
2. `app/sw.js` sigue en `homecoming-v7.50`: subir a v7.51 una sola vez al juntar los parches (regla 3), como dice el arreglador.
3. Falta la nota «v7.51» en el spec (regla 1). La conducta nueva es la que CLAUDE.md ya promete («recargar nunca saca de la bienvenida»), pero el hallazgo la marcó como cambio de comportamiento: dejarla escrita.
4. El borrador vive en `localStorage`, igual que el de Armá tu plan: quien deje la bienvenida a medias y vuelva días después cae en «Paso 2 de 3» sin ver la casa. Hay botón «Atrás». Es la misma decisión que ya se tomó para el plan.

## Cómo llegué aquí
- Supuse que la vara es la del flujo v7.51: sin texto visible nuevo, reglas 4–7 y 10, pruebas vecinas leídas valor por valor. Con esa vara el parche cumple.
- Pesé más reproducir el hallazgo con y sin parche y leer las salidas que confiar en el `exit=0`; por eso corrí b2–b6 por separado sin parche y busqué cada `false`.
- Dudas: la observación 1 podría considerarse parte del hallazgo («en cada onbNext/input»); no la cuento como falla porque el arreglador acotó el alcance por escrito y el caso realista (ir al banco antes de escribir) queda cubierto. No probé en iPhone real.
- Sesgos: el arreglador escribió una prueba amplia y bien hecha, y eso predispone a aprobar; traté de compensar con casos que no salían de su lista (tema de noche a 320, aviso de salario, storage que falla, nombre de 2000 letras).
