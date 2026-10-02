# V750-4 · adversario 1: **aprobado**

Base: `claude/dreamy-faraday-wt46rh` (9666926, v7.50). Hice una rama nueva en ese commit dentro de mi worktree (el worktree venía de f4146a1).
- `git apply --check` pasó y `git apply` aplicó limpio.
- `git diff --cached --check` no encontró errores de espacios.
- Mi parche (`adversario-1.diff`) es idéntico byte por byte a `parche.diff`. No cambié nada.

Todo lo de este informe está en `scratchpad/v751/V750-4/adv/`.

## 1 · ¿Arregla lo que dice el hallazgo? Sí

**Mi prueba propia (`adv.py`),** con el parche y sin él. Corrí la v7.50 desde una copia de `app/`, sin `git stash`:

| caso | v7.50 | con el parche |
|---|---|---|
| Armá tu plan: 1e21 en los pasos 2 y 3, **recargar** dentro del plan, Atrás, Atrás, Siguiente, Siguiente (390/320) | campos «1e+21», `more` = **121**, `fund` = **121** | campos «1000000000000000000000», `more` y `fund` = 1e21 |
| **Noche**: Lo básico de 1e21 y Guardar sin tocar | «1e+21» → **121** | 1e21 |
| **Noche**: paso 2 con 1e21 y cambiar el tema con el campo abierto | «1e+21» → `more` **121** | 1e21 |
| **Archivo de respaldo** (pasa por `okFile`→`okShared`, igual que lo que llega del otro teléfono) con essentials, fund.monthly, saldo, mínimo y gasto del año de 21–22 dígitos | sEss, sFund, dBal, dMin y yAmt en «1e+21»/«5e+21» | todos con los dígitos; Guardar deja 1e21 y 5e21 |
| Bienvenida a 320 con 22 y 25 dígitos | «1e+22» → **122**; «1e+24» → **124** | 1e22 y 1e24 |
| Bienvenida con «123456,78», «1.000.000» y «0,5» | igual | igual |

**La prueba del arreglador (`pruebas/v751/v750-4.py`):**
- Con el parche pasa entera: 2 min 24 s, sin errores de consola.
- Contra la v7.50, caso por caso, falla en los 7 casos del error y con los mismos números del hallazgo:
  - basico: 121
  - stickers: fund1–fund3
  - pago_al_mes: 435.621
  - bienvenida: 121
  - arma: 121 y 121
  - arma_max: 521
  - pago: ₡121
- `normales` pasa en las dos versiones.

**Fuzz de `plainIn` + `num()` en node:**
- 200.000 números entre 1e21 y 1e308: 0 que no vuelvan iguales.
- 200.000 números menores que 1e21: `plainIn(x) === String(x)` en el 100 % (0 diferencias).

## 2 · ¿Rompe algo alrededor? No

Corrí 8 pruebas existentes con el parche y sobre la copia de v7.50, y comparé las salidas:
- **Idénticas byte por byte:** `invariantes`, `mathcheck`, `campostest`, `wiztest`, `v710` y `hoytest`.
- **`onbtest`:** solo cambia `underwater_render_s` (0,11 contra 0,14 s), que es tiempo de render.
- **`seguridadtest`:** solo cambia el código al azar del primer caso.
  - La primera corrida en paralelo falló porque las dos versiones usaban el puerto fijo 8870 (EADDRINUSE). La repetí desde una copia con puerto al azar (55923 y 30735). La prueba del repo no la toqué.

Leí los valores:
- `mathcheck`: 240 escenarios con 0 diferencias, 400 nuevos sin diferencias, `split_sum_bad` 0.
- `invariantes`: i1–i8 en true, idioma 779 = 779, `errors: []`.
- `seguridadtest`: todos los hits vacíos, `13_validador_ok` true, sin errores de página.
- `campostest`, `wiztest`, `v710` y `hoytest` traen algunos `false`. Son los esperados: okShared rechaza datos malos, sin póliza en tarjetas, `after.banner`. Son idénticos a v7.50.

## 3 · Reglas
- **Lookbehind:** `grep -c '(?<'` da 0 en index, presupuesto, guía y encuesta.
- **Regla 4:** los 6 textos reemplazados aparecían una sola vez en v7.50:
  - `value="${onbData[k]||''}"`
  - `value="${esc(val??'')}"`
  - `data-v="${max}"`
  - `value="${wiz.more!=null?wiz.more:''}"`
  - `value="${esc(wiz.fund||'')}"`
  - el ancla `const fmtIn=x=>`
- **I18N:** el diff solo toca las líneas 1270, 1537, 1612–1613 (nuevas), 1646, 1679 y 1681. No hay ninguna clave nueva ni cambiada, y la paridad sigue en 779 = 779.
- **Ningún texto visible nuevo.** Lo único que cambia en pantalla es el valor del campo: «1000000000000000000000» en vez de «1e+21». Ese es el arreglo.
- **6 escenarios de ejemplo a 320 px:** comparé 117 hojas y 334 campos (valor y `defaultValue`), más los pasos 2 y 3 de Armá tu plan con el HTML de `wFundR`. Todo es igual a v7.50.
- **Sin deudas:** bAmt, sEss y el paso del plan son iguales a v7.50.
- **`esc()`:**
  - `field()` y `wFund` lo conservan.
  - `onbIn` y `wBudget` nunca lo tuvieron y siguen igual. Son números, así que no es regresión.
  - Con un texto que traiga «e», `plainIn` hasta lo vacía.
- **Matemática:** no toca el motor. `mathcheck` sale idéntico.
- **Orden de carga:** `plainIn` es `const` en la línea 1613. El arranque (`render()`) está en la 2099, así que no hay TDZ. Además `onbData` no se guarda: al recargar, la bienvenida vuelve al paso 0.
- **Safari:** `??` ya estaba en `field()`, así que no agrega nada nuevo de compatibilidad.
- **320 y 360 px:** con valores de 22 y de 301 dígitos en eEss, sSal, sEss, dBal y dMin, `scrollWidth` es igual al ancho de la pantalla y ningún campo queda fuera.

## Observaciones que no bloquean
1. **Caché:** `app/sw.js` no se sube. Va una sola vez al armar v7.51.
2. **Choque con EN-06-T6** en la línea de `field()`. Se une a mano; el arreglador ya dejó la línea unida en su informe.
3. **Pago de 22 dígitos.** Con un mínimo de 1e21, el botón «Ya pagué» de Hoy ahora guarda un pago de 1e21. Antes no guardaba nada, o guardaba ₡121 con la tarjeta.
   - La nota v7.50 a2 del spec dice que un pago de 20 dígitos o más no se guarda. Pero en v7.50 ya se guarda igual si lo escribís a mano (`payConfirm` solo revisa la precisión).
   - Eso es rc-03. No es regresión de este parche.
4. **Números muy chicos.** Uno menor que 1e-6 ahora se ve «0»; antes se veía «5e-7» y `num()` lo leía como 57. Mejora, y en la app no se llega ahí: los saldos pasan por `cents()`.
5. **Stickers ya regalados** por este error: se quedan. Lo decide Wilmer.

## Skills
- **Usé `code-review` (nivel bajo)** sobre el diff sin commit. No encontró nada que falle; no revisó el archivo de prueba.
- **No aplicaban:** artifact-design, dataviz, docs y los demás. Es un informe .md que pide la tarea, no una página ni un gráfico.

## Cómo llegué aquí
- **Supuse** que «la rama tal como está hoy» es 9666926. Lo verifiqué con `git rev-parse` al final.
- **Lo que más pesé:**
  - que el ayudante no cambie nada de lo que hoy se ve bien. Por eso el fuzz de 200.000 números menores que 1e21 y la comparación de 334 campos en 6 escenarios;
  - los caminos que la prueba del arreglador no cubre: recargar en Armá tu plan, el tema con el campo abierto, el archivo o el otro teléfono, y 22–25 dígitos.
- **Dudas:**
  - Todo fue en Chromium de Linux. En Safari, `toLocaleString` con números enormes podría escribir otros dígitos. Igual `num()` los leería bien, porque solo salen dígitos.
  - El otro teléfono lo probé por el archivo, que pasa por el mismo `okShared`; no corrí `synctest`.
- **Sesgo posible:** el arreglador ya había comparado 14 pruebas. Me pudo llevar a confiar de más, así que repetí 8 yo mismo contra una copia limpia y escribí casos nuevos en vez de reusar los suyos.
