# g8-contagio — verificación final (2026-09-30)

Script propio: `v3/verif.py` (Playwright, Chromium 1194, servidor http.server en puerto al azar, `servidor/local.mjs` para el respaldo). Resultados: `v3/verif_a1.json`, `v3/verif_a2_a4_a5_a7.json`, salida de A3/A6 en consola (abajo). Capturas en `v3/`. Números de línea de `app/index.html` sin contar la línea WEBP. No se tocó el repo.

Errores de consola: ninguno en A1, A2, A4, A5, A7, A8. En A3, un 404 en el teléfono A al activar el respaldo (el primer GET de una bóveda que todavía no existe; esperado).

## Confirmados hoy

| id | qué reproduje (390 y 320 px) | severidad |
|---|---|---|
| A1 | «¢450.000» en Ajustes → Salario, con fill, keyboard.type y pegando con Ctrl+V: se guarda `salary:450`. Hoy: «6,235,689 h», «₡16,220,000 · a ₡3 la hora». Aviso «Logro nuevo: Un mes de tu vida». Se ganan h173, h346, h519, h1038 y h2076. Al corregir a 1.450.000 y recargar, las horas vuelven a 58 y los 5 stickers se quedan. En Horas al mes, «1.000.000» se guarda como 1000000 y da los mismos 5. En el otro teléfono (A3) pasa lo mismo: B recibe salary 450 y los 5 stickers, y se los queda después de que A corrige. | media (baja desde alta) |
| A2 | Lo básico real 800.000, ahorro 1.800.000 (2,25 meses, sin fund3). Poner «¢800.000» en Tu plata → Lo básico (fill y pegando): se guarda 800. Pantalla: «2250 meses de gastos básicos». Aviso «Logro nuevo: Tres meses de colchón». Al corregir y recargar: fundMonths 2.25, pero fund3 se queda. | media |
| A4 | Saldo de 308 nueves (pegado) y un pago de ₡100.000: saldo `Infinity` en memoria y `null` en localStorage. Hoy: «∞ h», «₡∞ · a ₡8,382 la hora». Al recargar, el total es ₡7,020,000, el Carro cuenta como pagado, aviso «Logro nuevo: Una deuda menos» y se ganan debt1 y ontime2. | baja |
| A5 | Ahorro al mes «0,01» o «0,1» tecleado: «Guardando ₡0 al mes, llegás en undefined NaN.». Con «1»: «llegás en septiembre 52026.». Horas al mes de 308 nueves: se guarda 1e308. Hoy: «∞ h» y «a ₡0 la hora»; el CSV trae 8.34e306 horas. | baja |
| A6 | Nombre de deuda de 6.000.000 de letras: «Pago registrado. 6 horas a casa.» y 6 pagos en memoria. Al recargar hay 5 pagos y el nombre vuelve a «Tarjeta BAC» (11 letras): se perdió todo lo de después, sin ningún aviso. Con 5.000 letras no pasa nada (6 pagos). No repetí el caso de 900.000 letras con el respaldo. | baja |
| A7 | Nombre «Tarjeta {hours} {amount} {rest}»: la vista previa del pago dice «Bajan ₡100,000 de Tarjeta 12 {amount} {rest}. Eso son 12 horas a casa.». Nombre «Tarjeta 1 horas»: «…de Tarjeta 1 hora.» y en el .ics «SUMMARY:Pagar Tarjeta 1 hora». | baja |
| A8 | Nombres con NUL y con RLO: `remindersICS()` y `csv()` los llevan tal cual («SUMMARY:Pagar Tarjeta\u0000BAC»). No sé qué hace el Calendario del iPhone con eso. Queda PLAUSIBLE. | baja |

## Descartado
- A3 como hallazgo aparte: lo reproduje (ver A1), pero es la misma causa y el mismo arreglo que A1 y A2. Que el plan se comparta lo pide el spec 6j. Queda como evidencia dentro de A1.

## Arreglos mínimos
- **A1 y A2.** Culpables: `settings-save` en la línea 2039 (`if(v>0)S.salary=v`, `S.hours=num('sHrs')||173`, `S.essentials=num('sEss')`) y `ess-save` en la 1995. La raíz es R8-01 (`num` en la 1529). Arreglo: un validador `numOk(id)` que devuelva null si, después de quitar ₡, $ y los espacios, el texto tiene algo que no sea un dígito, un punto o una coma. Si da null o está fuera de rango (salario de ₡10.000 a ₡100.000.000, horas de 1 a 744, lo básico de 0 a ₡100.000.000), no se guarda y la hoja muestra un mensaje nuevo en I18N (ES y EN). No hay que quitar stickers: el spec, líneas 161 y 163, dice que se quedan.
- **A4.** `num`, línea 1529: `isFinite(x)` deja pasar 1e308, y después `cents` (línea 1188, que multiplica por 100) y la resta desbordan. Arreglo: tope de `x<1e12` en `num`/`numOk`, con el mismo mensaje.
- **A5.** Rangos en la línea 2039 (horas de 1 a 744). En `sav_goal`, línea 1401: si `Math.round(S.fund.monthly)<1` o `n>600`, usar `sav_goal_nomo` en vez de calcular la fecha.
- **A6.** `debtSave` en la 1800 y `yearly-save` en la 2077 no limitan el largo. Arreglo: `maxlength="40"` en dName, yName (y wName) y `.slice(0,40)` al guardar, como ya se hace con sName (30). Aparte, `save()` en la 1157 se traga el error de cuota (R3-01).
- **A7.** `t()`, líneas 1088 y 1089, reemplaza las llaves una tras otra con split/join, así que también reemplaza las que trae un valor, y `plural()` corre sobre el texto ya armado. Arreglo en una pasada: `s=s.replace(/\{(\w+)\}/g,(m,k)=>k in v?String(v[k]):m)`, sin lookbehind. Para el plural: meter los valores que no son números como marcas `i`, correr `plural()` y después poner los valores en su lugar.
- **A8.** Al guardar el nombre (1800, 2077 y sName) y en `icsEsc` (1697) y `csv` (1463): `.replace(/[\u0000-\u001f\u007f‪-‮⁦-⁩]/g,'')`.

## Cómo llegué aquí
Supuse que el sample() de la app es un punto de partida justo. Por eso en A2 subí lo básico a 800.000 antes de probar: con los datos de ejemplo (350.000), fund3 ya se gana con el valor correcto, como señaló el adversario. Lo que más pesé fue que las capturas, localStorage y la recarga coincidieran. Bajé A1 a media: el dato se corrige solo, la matemática vuelve a cuadrar y que los stickers se queden lo pide el spec. Aun así, el número principal de Hoy queda falso hasta que alguien lo note. Dudas: el caso de 900.000 letras con el respaldo (A6) no lo repetí, y lo que hace el iPhone con el NUL (A8) no se puede probar aquí. El sesgo posible es que me quedara con lo que ya habían escrito el atacante y el adversario. Para evitarlo escribí mis propios pasos y leí cada valor.
