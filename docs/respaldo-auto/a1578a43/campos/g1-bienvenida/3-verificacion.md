# g1-bienvenida · Verificación final

Script propio nuevo: `v3.py` (recorrido real de la bienvenida con `fill`, `keyboard.type` y pegar con Ctrl+V → Hoy, Deudas, Tu plata → recargar; 390 y 320 px; servidor en puerto al azar, apagado al terminar). Datos: `v3.json`; capturas `v3_*`. El navegador salió en inglés (locale por defecto): cito los textos en EN y, donde lo tengo del atacante/adversario, en ES. **Cero errores de consola y cero pageerror en los 16 recorridos.** Todo lo guardado sigue igual al recargar.

## Confirmados

### A1 · baja (no media) — La bienvenida acepta una deuda menor a ₡1
- Cargas: `0,01` (pegado) con pago `10000`; `1,5` (pegado) con pago `60000`; `0.0000001`.
- Guardado: `balance:0.01, min:10000`; `balance:1.5, min:60000`; `balance:1e-07`.
- Pantalla (0,01): revelación «₡0 · ₡2,890 an hour» y «0 h»; Hoy «Everything for this month is paid · ₡0 in total»; Deudas «YOU OWE IN TOTAL ₡0», «You pay ₡10,000 a month, ₡9,999 more than the minimums», «All my debts reaches zero in about 1 month», fila «min. ₡10,000 · 20% · day 15 · ₡0». Con 1e-7: «₡60,000 more than the minimums» y deuda de ₡0 que sigue en la lista.
- Culpable: `index.html:1271` `onbNext`, `if(!(x>0))` acepta cualquier fracción.
- Arreglo mínimo: en `onbNext`, para los tres pasos redondear a colones y pedir al menos 1: `const x=Math.round(num('onbIn'));if(!(x>=1)){…ob_err…}`. Usa el texto `ob_err` que ya existe («Poné un monto mayor que cero.»), pero bloquea algo que hoy pasa: cambio de comportamiento, va al spec.
- Por qué baja: en el iPhone `inputmode="numeric"` no trae coma ni punto; solo entra pegando. La contradicción del mínimo es X1.

### A3 · baja — Nombre con U+202E se muestra al revés
- Carga: `‮Ana` escrito con `keyboard.type` y pegado.
- Guardado: `name:"‮Ana"`. Hoy «Hi, ‮Ana» (se ve «anA»), también la frase de la revelación; igual al recargar, 390 y 320. No ejecuta HTML. `name` no viaja al otro teléfono (no está en `SH_KEYS`).
- Culpable: `index.html:1271` (`onbData.name=(…).trim().slice(0,30)`), `1985` (input de `onbName`) y `2039` (`settings-save`, `S.name=…trim().slice(0,30)`).
- Arreglo mínimo: una función `cleanName=s=>String(s).replace(/[\u0000-\u001F\u007F‎‏‪-‮⁦-⁩]/g,'').trim().slice(0,30)` usada en esos tres lugares. Sin lookbehind. No cambia nada visible para un nombre normal.

### X1 · baja — Mínimo mayor que el saldo: tres números distintos
- Carga (se escribe con el teclado del iPhone): deuda `5000`, pago `60000`, salario `500000`.
- Guardado: `balance:5000, min:60000`; `dueMin`=5084.
- Pantalla: Deudas fila «min. ₡60,000 · 20% · day 15»; Tu plan «You pay ₡60,000 a month, ₡54,916 more than the minimums» (mínimo implícito 5,084); Hoy «All my debts · ₡5,083» y «This month you have paid ₡0 of ₡5,083». 60,000 / 5,084 / 5,083 para lo mismo.
- Culpable: `index.html:1329` (fila usa `money(d.min)`), `1168` `dueMin` (`Math.ceil` → 5,084) frente al mes 1 del motor que Hoy redondea (5,083).
- Arreglo mínimo: en 1329 mostrar `money(Math.min(d.min,dueMin(d)))`; y que la lista de Hoy use `dueMin` (o el mismo redondeo hacia arriba) para que diga 5,084. Cambia números visibles: spec.

## Descartados
- **A2** — Reproducido (308 nueves con salario 1: «∞ h», Deudas 6028 px de ancho a 390 y 320; 30 nueves: 560–662 px), pero es duplicado de R8-10: misma causa (`num` sin tope) y mismo arreglo. Agregar a R8-10 el «∞» y los anchos medidos.

## Cómo llegué aquí
- Leí los dos informes, R8-10 y el código de `num`, `onbNext`, `onbFinish`, `dueMin`, `mins`, `vDebts` (sin la línea WEBP).
- Reproduje todo con un script nuevo; no reutilicé el del atacante ni el del adversario.
- Pesé más si la carga llega con el teclado real del iPhone: por eso A1 queda baja y X1 importa más (llega con números normales).
- Supuse, sin iPhone, que `inputmode=numeric` en iOS no trae separador decimal.
- Duda: si Wilmer quiere que la fila muestre el mínimo del contrato a propósito; entonces X1 se reduce al ₡1 entre 5,083 y 5,084.
- Sesgo: el idioma del navegador salió en inglés; los textos ES los tomo de los informes previos.
