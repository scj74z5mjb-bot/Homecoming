# g4-tu-plata · Verificación final (v7.49)

Lo reproduje con mis propios scripts:
- `ver/ver.py`: un caso por hallazgo, corrido a 390 y a 320 px. Resultados en `ver/ver_390.json` y `ver/ver_320.json`, capturas `ver/*.png`.
- `ver/barrido.py`: 47 cargas × 10 campos = 470 casos a 390 px, **pegados con un evento `paste` de verdad**. Resultados en `ver/barrido_390.json`.

Condiciones: Chromium 1194, reloj fijo 2026-09-28, datos de ejemplo `base`, service worker bloqueado. Escribí de tres maneras: con teclas (`keyboard.type`), con `fill` y pegando. Ningún campo del grupo es `type=number`, todos son `inputmode="decimal"`, así que las tres maneras dan el mismo valor. **Errores de consola y pageerror: 0** en todas las corridas (470 del barrido más los dos anchos). No salió ningún `alert`. No toqué el repo y apagué el servidor.

## Confirmados hoy

| id | sev. | qué reproduje (390 y 320) | línea culpable | arreglo mínimo | visible |
|---|---|---|---|---|---|
| A1 | media | Salario «650 mil» (pegado) o «abc1» → `salary` 650 / 1. Hoy dice «4,317,015 h» y «₡16,220,000 · a ₡4 la hora». `earned` suma `h173 h346 h519 h1038 h2076`. Al corregir a 1450000 y recargar vuelve a 58 h, pero los 5 stickers quedan. El barrido lo da con 26 cargas en sSal (`12abc`, `-5000`, `1e9`, `0x1F`, `¢150.000`, `$20`, `<b>1</b>`…) y con 12 en sHrs (`1.000.000`, `₡150.000`, 30 nueves…). | 2039 `settings-save`: `const v=num('sSal');if(v>0)S.salary=v;` y `S.hours=num('sHrs')\|\|173` | `numOk(id)` (R8-02): después de quitar ₡, espacios, puntos y comas, si queda algo que no es dígito, error en la hoja y no guardar. Aplicarlo a sSal y sHrs. | sí |
| A2 | media | «Lo básico» «800 mil» → `essentials` 800. Tu plata dice «2250 meses de gastos básicos» y «Tres meses: listo». Se gana `fund3` y queda después de corregir y recargar. El barrido da `fund3` con 26 cargas en sEss y 26 en eEss. | 1995 `ess-save` (`S.essentials=Math.max(0,num('eEss'))`); 2039 (`sEss`) | El mismo `numOk` en eEss y sEss. | sí |
| A3 | media | «Agregué» con 30 nueves → `fund.balance` 1e+30, «₡1,000,000,000,000,000,000,000,000,000,000» y «1.25e+24 meses de gastos básicos», con contenido hasta 662 px. «Deshacer el último» deja el saldo en 0 pero `fund0–fund3` siguen ganados, también al recargar. **Pasa igual con un monto correcto** (2400000 → deshacer). | 2071 `fund-undo`: no toca `S.earned`; 2073 (el movimiento no guarda qué stickers dio) | En `fund-save`, igual que `markGave` (1546): guardar en el movimiento `gave=ACH.filter(a=>a.done()&&!e.includes(a.id))` después de sumar. En `fund-undo`, `S.earned=S.earned.filter(x=>!(x.gave\|\|[]).includes(x))`. El tope del monto va con R8-10. | no |
| A4 | media | Ahorro al mes «0,01» o «0,1» (se escribe con el teclado del iPhone) → la tarjeta dice «Te faltan ₡600,000 para el siguiente paso. Guardando ₡0 al mes, llegás en undefined NaN.», y sigue igual al recargar. Con lo básico en 30 nueves: «…Guardando ₡60,000 al mes, llegás en undefined NaN.» | 1401 `vSavings`: `n=Math.ceil(miss/S.fund.monthly)`, `d.setMonth(d.getMonth()+n)` da una fecha inválida | Si `n>1200 \|\| isNaN(d)`, usar `sav_goal_nomo` (texto que ya existe). | no |
| A5 | baja | Salario «325000+325000» (pegado) → `salary` 325000325000. Tu plata dice «₡324,998,916,292» y «Por semana: unos ₡75,833,080,000…». Lo básico «200000+150000» → 200000150000. En iPhone solo pasa pegando. | 1529 `num`: el `replace(/[^\d.]/g,'')` final pega los dos números | `numOk` (el mismo de A1). Si se acepta sumar con «+», lo decide Wilmer. | sí |
| A6 | media | Gasto del año que ya existe (Marchamo): borrar el monto o pegar «doscientos mil» → `amount` 0, «₡0 al mes», y «Apartá» baja a ₡11,208. «Cambiar mi pago» con «ochenta mil» pegado → `budget` de 520000 a 435500 (se pierde lo de más). «Lo básico» con palabras, `１２３`, `½` o `²` → 0 y Tu plata vuelve a «Agregá tus gastos básicos para ver cuánto te queda.» | 2077 `yearly-save` (`if(edited('yAmt'))o.amount=amount`); 2067 `budget-save`; 1995 `ess-save` | `numOk` en yAmt (también al editar), bAmt y eEss. Vacío en un gasto que ya existe = error. Vacío en bAmt y eEss puede seguir siendo 0, como dice el spec. | sí |
| A7 | baja | Día de pago «a», «0» o vacío → 1: Hoy dice «…hasta el 1.» sin aviso. «32» y «15 y 30» → 31. Horas «abc» → vuelven a 173. «15.5» se guarda como 15.5 (ya se sabe: R8-05). | 2039: `Math.min(31,Math.max(1,num('sPay')\|\|1))` | Si no es un entero entre 1 y 31, error y no guardar (como `dDue` en Armá tu plan). | sí |
| A9 | baja | Nombre de gasto del año de 5000 letras: se guarda (length 5000) y la tarjeta mide 8036 px de alto a 390 y 13082 px a 320. «‮Marchamo 2026» se guarda con U+202E. `okShared` = true, así que viaja al otro teléfono. El HTML sí se escapa. | 1851 `shYearly` (`<input id="yName">` sin `maxlength`); 2077 | `maxlength="40"` en yName y, al guardar, `.replace(/[\u0000-\u001F‪-‮⁦-⁩]/g,'').slice(0,40)` (sin lookbehind). | sí (corta lo que se escribe) |
| X1 | media | Solo números, con el teclado del iPhone: salario «650» → h173–h2076; horas «1730» → h173–h519. Al corregir y recargar, las horas vuelven a 58 pero los stickers quedan. Lo básico «800» → fund3. El barrido también da fund3 con «Agregué» «1.000.000» (saldo 2,800,000). | 2039 y 1995 más 1776 `checkAchievements`, que corre en cada render | Decide Wilmer (choca con la regla del spec «Stickers ganados se quedan»). Hay dos opciones. (a) Guardar en `S.earned` los stickers de horas o de ahorro que se ganan en el mismo guardado de Ajustes o de «Lo básico», con una marca `via:'settings'`, y quitarlos si ese dato se corrige. (b) Pedir confirmación si el salario o lo básico cambia más de 10 veces. | sí |

## Descartados
- **A8**: duplica R8-10 (sin tope). Lo reproduje: 662 px en Hoy y en Tu plata, a 390 y a 320. La parte de «undefined NaN» queda en A4.
- **A10**: no es un defecto aparte. `okShared` es true en los 470 casos del barrido y `shared().earned` lleva los stickers regalados, pero eso es copiar el estado como corresponde. Se arregla con A1, A2, A3, A6 y X1. No lo probé con dos teléfonos.

## Lo que el barrido no rompió
- 0 errores de consola.
- Ninguna pantalla en blanco.
- Ningún «NaN», «undefined» o «Infinity» salvo en A4 y A8. «Infinity» y «NaN» como nombre de gasto se muestran como texto literal, que es correcto.
- El HTML pegado no se ejecuta.
- `okShared` nunca falla.
- «1e400» se lee como 1400, porque `num` quita la «e» (ya se sabe: R8-01).

## Cómo llegué aquí
- **Qué supuse:** que pegar con `ClipboardEvent('paste')` + `insertText` se parece a pegar en Safari. No lo probé en un iPhone. También supuse que el teclado decimal de iOS solo trae dígitos y coma, como dijo el adversario.
- **Qué pesé más:** los datos que se pierden o que quedan mal para siempre (stickers en `S.earned`, el Marchamo en 0, lo de más del pago borrado). Por eso dejé A1 y A2 en media, igual que el adversario: la matemática vuelve a cuadrar al corregir, pero el álbum no.
- **Dudas:**
  - El arreglo de A3 cambia qué stickers se quitan al deshacer. El spec (línea 161) solo habla de pagos y salario, así que conviene que Wilmer lo mire aunque no se vea en pantalla.
  - X1 no tiene un arreglo que no choque con el spec.
- **Sesgos:** partí de los informes anteriores, así que busqué sobre todo confirmar. El barrido fue solo a 390 px. A 320 px repetí solo los casos de cada hallazgo.
