# V750-4 · «1e+21» en los campos que se llenan solos: arreglo

Base: `claude/dreamy-faraday-wt46rh` (9666926, v7.50). Parche: `parche.diff`. Aplica limpio sobre esa rama. Lo probé con `patch --dry-run` en una copia sacada con `git archive`, y el resultado quedó idéntico al worktree.

## Qué pasaba
Con 21 dígitos, `String()` escribe «1e+21». Seis campos se llenaban así, y `num()` lo leía como 121. Guardar sin tocar dejaba 121. a9 (v7.50) solo lo había arreglado en `wizFill` y en el aguinaldo.

Lo reproduje en el worktree, en los 3 modos (fill, type y pegar) a 390 y 320. Salió igual que en el informe (salidas `sin-*.out`):
- Lo básico: 1e21 → **121**, y sigue así al recargar.
- Pago al mes: 1e21 → **435.621** (los mínimos + 121).
- Bienvenida, Armá tu plan (paso 2 y paso 3): **121**.
- «Ya pagué» con una tarjeta de mínimo 1e21: guarda un pago de **₡121**.
- Stickers: fund1, fund2 y fund3 regalados. Siguen ahí después de corregir y recargar.
- Encontré un caso más: el botón del máximo en el paso 3 (`wiz-fund-max`). Su `data-v` también salía «5e+21» y guardaba **521**. Pasa solo con un salario de 22 dígitos, pero es el mismo error en el mismo campo, así que lo incluí.

## El arreglo (sin cambio visible)
`app/index.html`: 7 líneas. Cada texto reemplazado aparecía una sola vez (lo verifiqué con `grep -c`). No hay lookbehind, ni texto nuevo, ni CSS. La matemática no cambia.
- Nuevo ayudante, junto a `fmtIn`: `const plainIn=x=>{const s=String(x??'');return s.indexOf('e')<0?s:fmtIn(x);};`
  - Escribe lo mismo que antes.
  - Solo pasa por `fmtIn` lo que `String()` pondría con «e».
- Se usa en 5 lugares:
  - `field()`, que cubre las 22 llamadas: Lo básico, Ajustes, Pago al mes, Ya pagué, la deuda, el gasto del año y ¿Y si…?;
  - `value=` de `onbIn`, `wBudget` y `wFund`;
  - `data-v` de `wiz-fund-max`.
- Dos comentarios `/* v7.51 · V750-4 · … */`: uno en `field()` y otro en `plainIn`.

**Por qué no puse `fmtIn` directo, como sugería el hallazgo.** Lo hice primero así. Pero `/code-review` notó que `fmtIn` redondea a 2 decimales: 36,485 se vería «36,49». Y en Lo básico y en la póliza de «Ya pagué», Guardar sin tocar cambiaría el dato en silencio. Con `plainIn`, todo número que hoy se ve bien se ve exactamente igual. La prueba lo controla con 3 decimales.

## Prueba nueva: `pruebas/v751/v750-4.py`
APP y CHROME salen del entorno. Usa reloj fijo y assert, e imprime JSON. `SOLO=caso` corre uno solo.

| caso | qué revisa | sin parche | con parche |
|---|---|---|---|
| basico | Ajustes → hoja Lo básico → Guardar sin tocar → recargar; 3 modos × 390/320 | falla: «1e+21» → 121 | 1e21 en todo; el campo muestra «1000000000000000000000» |
| stickers | Lo básico de 21 nueves, ₡50.000 al ahorro, Guardar sin tocar, corregir y recargar; 390/320 | falla: fund1–3 | solo ess y fund0 |
| pago_al_mes | `bAmt`; 3 modos × 390/320 | falla: 435.621 | sin cambio |
| bienvenida | `onbIn`: Siguiente, Atrás, Siguiente; 3 modos × 390/320 | falla: 121 | 1e21 |
| arma | `wBudget` y `wFund`: adelante, atrás, adelante; 3 modos × 390/320 | falla: 121 y 121 | 1e21 y 1e21 |
| arma_max | botón del máximo del paso 3 con un salario de 5e21; 390/320 | falla: 521 | 5e21 |
| pago | botón real «Ya pagué» de Hoy (`data-amount` «1.0000000000000001e+21») y una tarjeta con mínimo justo de 1e21; 390/320 | falla: «1e+21», pago de ₡121 | el campo dice el número entero y se guarda ese número; nunca ₡121 |
| normales | control: 21 campos con números de siempre, incluidos 36,485 y 400000,125; Guardar sin tocar en Lo básico no redondea | pasa | pasa (igual a v7.50) |

Resultado: sin el parche fallan los 7 casos del error, cada uno en su assert. Con el parche pasa todo, sin errores de consola.

Para correr «sin el parche» no usé `git stash`, porque la pila es compartida con otras sesiones. Guardé una copia de `index.html`, hice `git checkout -- app/index.html`, corrí la prueba y después devolví la copia.

## Pruebas existentes (leí los valores, no solo el código de salida)
Corrí `mathcheck`, `invariantes`, `campostest`, `onbtest`, `v710`, `wiztest`, `nametest`, `hoytest`, `v725test`, `v727test`, `v729test`, `v734test`, `journey` y `margenestest`. Lo hice con el parche y también sobre una copia limpia de v7.50, y comparé las salidas.
- Todas salen con 0.
- **13 de 14 salidas son idénticas byte por byte a v7.50.** La única diferencia es `onbtest.underwater_render_s`: 0,10 contra 0,14 s, que es tiempo de render.
- `mathcheck`: 240 escenarios con 0 diferencias, 400 nuevos sin diferencias, split_sum_bad 0.
- `invariantes`: i1–i8 en true, idioma 779 = 779, sin errores.
- `campostest`: a9 igual (saldo de 1e25 escrito entero).
- `wiztest`: `budget_default` vacío, sin desbordes ni errores a 390, 360 y 320.
- `v729test` deja en stderr un aviso de Pillow (`getdata` obsoleto). No viene de la app.

## Lo que queda abierto (no lo toqué)
1. **Choque con EN-06-T6.** Su parche cambia la misma línea de `field()`. Al unir los dos, la línea queda así:
   ``function field(id,label,val,extra=''){/* EN-06-T6 … */ /* V750-4 … */return `<div><label for="${id}">${label}</label><input id="${id}" ${/\binputmode=/.test(extra)?'':'inputmode="decimal"'} value="${esc(plainIn(val))}" ${extra}></div>`;}``
2. **Caché.** No subí `app/sw.js`. Se sube una sola vez al armar v7.51.
3. **Spec.** No lo edité, para no chocar con los otros parches que tocan la nota. Propongo esta línea para la nota v7.51: «V750-4: los campos que se llenan solos (hojas, bienvenida, pasos 2 y 3 de Armá tu plan, Ya pagué) ya no escriben «1e+21»; guardar sin tocar deja el mismo número (antes 121, y en Lo básico regalaba fund1–fund3). Completa a9.»
4. **Stickers ya regalados.** Si alguien ya ganó fund1–fund3 por este error, los conserva. Quitarlos sería un cambio de comportamiento y lo decide Wilmer. Es muy poco probable que haya pasado: hacen falta 21 dígitos.
5. **Un pago de ₡1e21 ahora sí se guarda** con el número que se ve, en vez de ₡121. Rechazar pagos de 20 dígitos o más es rc-03, otro hallazgo. Si ese arreglo entra, esta prueba sigue pasando, porque acepta «no se guarda».
6. **Números muy chicos.** `String(5e-7)` es «5e-7» y `num()` lo leía 57. `plainIn` lo escribe «0». No lo agregué a la prueba porque no es parte del hallazgo, y en la app no vi forma real de llegar a ese valor.

## Skills
- **Usé `code-review` (nivel bajo) dos veces.**
  - La primera revisó mi cambio. Encontró el redondeo de `fmtIn` y por eso cambié a `plainIn`. Su otra duda, que algún llamado a `field()` pase texto, no aplica: revisé los 22 y todos pasan números.
  - La segunda revisó otro diff (la rama contra `main`), no el mío, así que no sirvió. Revisé el diff final a mano.
- **No aplicaban:** artifact-design, dataviz, docs, docx, pdf y los demás. No hay página, gráfico ni documento. El informe va en .md porque la tarea pide ese archivo.

## Cómo llegué aquí
- **Supuse** que había que partir de `claude/dreamy-faraday-wt46rh`. El worktree venía de un commit viejo (f4146a1), así que lo moví a esa rama antes de tocar nada.
- **Lo que más pesé** fue «mínimo y sin cambio visible». Por eso dejé el `fmtIn` directo que sugería el hallazgo y pasé a `plainIn`, aunque es una línea más: solo cambia lo que hoy sale con «e».
- **Me salí un poco del hallazgo** al incluir el botón del máximo del paso 3. Es el mismo campo y el mismo error, y es un cambio de una palabra. Si se prefiere estricto, se puede sacar.
- **Duda:** lo vi en Chromium de Linux, no en un iPhone. La lógica no depende del navegador (`String`, `indexOf` y el `toLocaleString` que a9 ya usa), pero no lo medí en Safari.
- **Sesgo posible:** la prueba la escribí yo para mi arreglo. Lo compensé de dos formas: el control con 3 decimales falla si se vuelve a `fmtIn` directo, y comparé 14 pruebas existentes contra v7.50 byte por byte.
