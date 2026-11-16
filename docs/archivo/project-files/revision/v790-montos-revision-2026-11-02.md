# v7.90 · cómo se leen los montos pegados (6ah.2 D1–D3) · Revisión, 2 nov 2026

**Pedido.** La directora, 2 nov 13:45:28Z: revisar en xhigh, antes de subir la v7.90, los arreglos D1–D3 (`amtOne` en `numS` y `amtNorm`; U+2009 en `proParse`), en `proto/v790` @ 303d89e8. Diff `a41a34d5..303d89e8`; commits D3 55402a25 y D1/D2 45206e4f. Comprobar que la prueba falla sin el arreglo y buscar casos como «₡350.000.» y «CRC 350.000,00». Solo leí.

## Veredicto

**Nada bloquea por el spec: D1, D2 y D3 hacen lo que dice 6ah.2, y la prueba falla sin ellos.** Pero el arreglo D1 trae un error nuevo al escribir (C1). Recomiendo arreglarlo antes de subir. Es una línea, y la probé.

## Lo que comprobé

**La prueba `pruebas/v790/arreglos.py` con `SOLO=d1,d2,d3`.** La de 303d89e8 corrió sobre 6 versiones (toolu_01LTywjEWSEriwVh5kfofa6M, 13:48Z a 14:13Z):

| App | d1 (72 comprobaciones) | d2 (87) | d3 (44) |
|---|---|---|---|
| 303d89e8 (la v7.90) | pasa | pasa | pasa |
| a41a34d5 (sin los arreglos) | **40 fallan** | **50 fallan** | **6 fallan** |
| 55402a25 (solo D3) | 40 fallan | 50 fallan | pasa |
| 45206e4f (D3 y D1/D2) | pasa | pasa | pasa |
| 303d89e8 sin `amtOne` (mutante mío) | 40 fallan | 50 fallan | pasa |
| 303d89e8 sin U+2009 (mutante mío) | pasa | pasa | 6 fallan |

Cada caso falla solo sin su arreglo, y por la razón correcta: el monto en el campo, lo guardado o el gasto. En los dos mutantes, la línea final dice que fallan los tres casos. Eso es por errores 404 del manifest y del ícono, porque mi copia no los trae. Las comprobaciones de monto son las de la tabla. Además:
- **D3:** el espacio fino quedó escrito como U+2009 en los tres lugares (`PRO_SP`, `PRO_NUM`/`PRO_CH` y el `replace` de `proParse`). Revisé los bytes.
- **Regla 5:** sin lookbehind; `amtOne` usa solo `(?=` y `(?!`.
- **Regla 1:** el spec 6ah.2 (efae5975) va antes del código.
- **Textos:** el diff no trae ninguno nuevo.
- **`campostest.py`:** pasa con 303d89e8 y con a41a34d5.

**Mi sonda (`sonda.py`).** Leí 86 textos con la app de antes (a41a34d5) y la de después (303d89e8). Para cada uno miré tres lecturas:
- lo que se guarda (`numS`);
- lo que queda al pegarlo en un campo de monto vacío (`amtEdit` con `insertFromPaste`, como `amtApply`);
- lo que da «Pegar lo del banco» (`proParse`).

Resultado: 39 cambian y 47 quedan iguales.

| Texto | Antes (guardado / campo) | Después |
|---|---|---|
| «₡350.000.» | 0 / «350.00» | 350000 / «350,000» |
| «CRC 350.000,00» | 350 / «350.00» | 350000 / «350,000.00» |
| «CRC 12 500,00» (espacio, duro o fino) | 1250000 / «1,250,000» | 12500 / «12,500.00» |
| «Saldo al corte: ₡350.000,00.» | 0 / «350.00» | 350000 |
| «(₡350.000)», «₡350.000;», «₡350.000.-» | 350 o 0 | 350000 |
| «CRC.350.000,00» | 0 / «0.35» | 350000 |
| «Compra ₡12 500 en SODA» (U+2009), banco | ₡12 | ₡12,500 |
| «Compra CRC 1 250 000,00 en FERRETERIA» (U+2009), banco | ₡1 | ₡1,250,000 |

**Todo lo que ya se leía bien sigue igual.** Por ejemplo «350.000», «1.234.567,89», «1,234,567.89», «50.00», «50.000», «12,5», «0,5», «12 500», «40 horas» y «-5». Con dos números o más («12.500 y 3.000», «3 cuotas de ₡10.000», «Pago ₡25.000 el 15/11») queda como antes, como pide D2. 0 errores de página.

## Conviene arreglar

**C1 · Un teclado que entrega varias teclas juntas pierde el punto decimal.**
- **Dónde:** `amtEdit` usa `amtNorm` cuando lo que entra trae punto o coma y es más de una tecla (`bulk`), aunque no sea pegado. Ahora `amtNorm` pasa por `amtOne`, que quita el punto del final.
- **Reproducido en el campo real de «Lo básico»** (`#eEss`), con eventos de entrada de Chromium (`teclado.py`, `teclado.log`):

| Lo que entra | v7.89 | v7.90 |
|---|---|---|
| «1250.5», tecla por tecla | 1,250.5 | 1,250.5 |
| «1250.» de una vez (insertText), después «5» | 1,250.5 | **12,505** |
| «1250.» compuesto (IME), después «5» | 1,250.5 | **12,505** |
| «12.» de una vez, después «50» | 12.50 | **1,250** |

- **Qué tan probable:** no lo sé. El código de la v7.60 ya dice que hay teclados que componen los dígitos y los entregan juntos. El iPhone manda una tecla por vez, así que el de Wil no debería tenerlo (inferido, no probado). Si pasa, el error es de 10 a 100 veces y no se ve hasta guardar.
- **Arreglo probado (lo decide App):** que `amtOne` quite el punto del final solo al pegar. Son cuatro cambios en tres líneas:
  - `function amtOne(x,k)` y `return m&&m.length===1?(k?m[0]:m[0].replace(/[.,]+$/,'')):s;`
  - `function amtNorm(raw,k){let v=amtOne(raw,k)…`
  - en `amtEdit`, `split(amtNorm(raw,!paste))`.

  `numS` queda como está: al leer, el punto del final no importa. Con esa copia (`mFix`):
  - los 4 casos de la tabla dan lo de la v7.89;
  - los 10 textos pegados dan lo mismo que 303d89e8;
  - `arreglos.py` d1–d3 pasa: 72, 87 y 44 comprobaciones, sin errores de consola (14:50Z a 14:54Z, `log_mFix.txt`).
- **Para la prueba:** conviene agregar a d1 el caso «1250.» de una vez y después «5», que tiene que dar «1,250.5». Hoy falla con 303d89e8.

## Notas (no bloquean)

- **N1 · «.5» pegado ahora es 5** (antes 0,5). Pasa al pegar y al leer. Es raro: nadie escribe colones así, y una tasa de «.5» no se usa en Costa Rica. No es fácil de arreglar sin romper «CRC.350.000,00». Lo dejo anotado.
- **N2 · Con dos números, «queda como hoy» sigue dando montos malos.** «3 cuotas de ₡10.000» da ₡310 y «Pago ₡25.000 el 15/11» da ₡25. D2 lo pide así («el campo no adivina»), y no es nuevo. Pero «no adivinar» hoy significa juntar las cifras. Si Wil quiere, otra opción es dejar el campo vacío. Es una decisión de producto.
- **N3 · Mejoras que no estaban escritas.** «36,48 %» ahora se lee 36,48 (antes 3648); «-₡5.000» se lee 5000 (antes 5); «USD 15,50» se lee 15,50 (antes 1550). Las tres son mejores lecturas. Lo de dólares sigue igual: la app los toma como colones.
- **N4 · El spec se contradice.** H10 (línea 1311) dice «`num()` y `numS()` no cambian». La 6ah.2 sí cambia `numS`. Conviene que 6ah.2 diga que reemplaza esa línea.
- **N5 · `v751test.py`:** 7 casos fallaron igual con las dos versiones, porque mi copia no traía `servidor/local.mjs`. Los volví a correr con el servidor local (en memoria, en mi máquina): con 303d89e8 pasan los 7 (`log3_303d89e8.txt`), y con a41a34d5 también (control, 14:57Z). No corrí `v751test` completo con el servidor; los otros casos pasaron en la primera corrida.

## Archivos

Guiones y registros: `/mnt/project-files/revision/v790-montos-pruebas/` (`corre.sh`, `corre.out`, `log_*.txt`, `sonda.py`, `sonda.log`, `teclado.py`, `teclado.log`, `teclado_mFix.log`, `campostest` y `v751test`).

Llamadas: modelo claude-opus-5-5, esfuerzo xhigh, sin subagentes. Empecé a las 13:46Z y terminé a las 14:55Z. La corrida de la prueba es toolu_01LTywjEWSEriwVh5kfofa6M; la del arreglo propuesto, toolu_01JmswHR5rZH7nwTFDGgtfh7.

## Fuentes

- `proto/v790` @ 303d89e8, a41a34d5, 55402a25, 45206e4f y 7e6aba4d (git). Son primarias.
- El spec 6ah.2 y H10 en 303d89e8. Es la regla contra la que leí.
- `pruebas/v790/LEEME.md`, de App. Lo usé para saber qué afirma la prueba, y lo comprobé corriéndola.

## Cómo llegué aquí

Leí el diff y el spec, corrí la prueba con y sin cada arreglo, y después busqué lo que la prueba no mira. Le di más peso a lo que cambia en la plata guardada. Por eso C1 pesa más que las mejoras. La duda principal es si algún teclado real entrega «1250.» de una vez en el teclado de números. Eso solo se ve en un teléfono, y no probé ninguno. Los casos de la sonda los elegí yo, buscando bordes, así que no dicen qué tan seguido pasa cada cosa.
