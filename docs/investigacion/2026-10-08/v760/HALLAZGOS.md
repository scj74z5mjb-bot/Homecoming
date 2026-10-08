# Adversario de v7.60 · HALLAZGOS

Rama `proto/v760` @ e4c98d0 (copiada con `git archive` a `adv/nueva`) contra 46f5f1d (`adv/vieja`). No toqué `/home/user/Homecoming`; no abrí `.xlsx`; no imprimí la línea `const WEBP=`; no hice commits. Mis scripts: `adv/w/*.py` (arnés propio `h.py`, no usa `v760test.py`). Motores: Chromium 1194 y el WebKit de Playwright (no iPhone, no Safari, no Android).

Solo cambiaron `app/index.html` y `app/sw.js`. `num()`/`numS()`, `fmtIn`, `plainIn`, `okFile`, `okShared`, `edited()` y `money()` son **idénticos byte a byte** a v7.59 (md5 de cada línea): el cambio de M vive solo en lo que se escribe a mano.

## Hallazgos (todos reproducidos)

### H1 · IMPORTANTE (decisión de Wilmer) · Con $, €, £ o MX$ la coma o el punto de miles tecleados se tragan el resto: «45,000» queda 45.00
Reproducción (`w/dolar.py`, Chromium y WebKit, las 4 monedas, ES y EN): en el campo de «Lo del ahorro» (`fAmt`), tecla a tecla:

| tecleado | v7.59 (num lee) | v7.60 (campo → num) |
|---|---|---|
| `1,500` | 1500 | `1.50` → 1.5 |
| `1.500` | 1500 | `1.50` → 1.5 |
| `1,234.56` | 1234.56 | `1.23` → 1.23 |
| `1.234,56` | 1234.56 | `1.23` → 1.23 |
| `2,500,000` | 2500000 | `2.50` → 2.5 |

Es una regresión frente a v7.59 (que leía tres números como miles en cualquier moneda) y es el mismo formato que la app muestra (`$45,000`). El tercer número simplemente no entra: se ve como una tecla muerta, pero quien no mire guarda 45.00. **Lo pegado** (`insertText` de varios caracteres) sí da 1,500 / 1,234.56 en las mismas monedas: pegar y teclear dan distinto.
Causa: P8 b se aplica solo con `(S.cur||'₡')==='₡'` (`input` del bloque de eventos, `col`). Sale del ejemplo literal de 6l M 3 («1,50» y un 0 no es 1,500) y de la instrucción de la tarea («en dólares sigue el decimal con 2 cifras»), y `v760test` m-03/m-04 lo fijan; por eso es decisión de Wilmer, no un arreglo mecánico. La respuesta de Wilmer (P8 b) dice «tres números después del punto o la coma son miles» sin distinguir moneda; en cualquier moneda un tercer decimal nunca es válido, así que tomarlo como miles no le quita nada a nadie. Propuesta: aplicar P8 b en todas las monedas (se pierde solo «1,50» + 0 = 1.50, que ya se perdió en colones) o, si no, que el tercer número se rechace con la sacudida que la app ya tiene, no en silencio. Si se cambia, m-03/m-04 cambian en el mismo commit.
Gravedad: importante (un monto 1000× menor; visible en el campo, no en silencio total). No es «bloquea» porque ₡ es el caso de la beta.

### H2 · MENOR (no comprobado en Android real) · Una composición de IME duplica dígitos
`w/ime.py` (Chromium, CDP `Input.imeSetComposition` + `Input.insertText`, como un teclado que compone los dígitos): con v7.59, «1234» queda 1234; con v7.60, al reescribir el campo a media composición («1,234») la composición se pierde y el texto que confirma el teclado se inserta otra vez: `12,341,234`, y al seguir `1,234,123,455,656`. El teclado numérico de iPhone y el de Gboard confirman cada tecla sin componer (no lo comprobé en ninguno), así que lo pondría como riesgo para otros teclados (Samsung, SwiftKey, IME asiáticos, dictado). Arreglo sugerido: no reformatear con `e.isComposing` y hacerlo en `compositionend`.

### H3 · MENOR · Ceros a la izquierda quedan a la vista: «050,000», «01,500»
Los campos prellenados con «0» (`bAmt` «Lo de más», `dIns`, `pIns`) y el usuario que toca y teclea al final: `w/cero.py`: v7.59 mostraba `050000` y v7.60 `050,000` / `01,500`. El número es correcto (num lee 50000 y 1500), pero «01,500» se puede leer como 1,5 con coma decimal. Es a propósito (el IBAN de 20 dígitos de V750-5 cuenta dígitos); bastaría quitar un cero solo cuando se **teclea** un dígito sobre un entero que es exactamente «0». Parecido: en colones `0.500` tecleado da `0,500`.

### H4 · MENOR (decisión) · A deja tres frases con solo compras a cuotas que dicen lo contrario de P2 b
Con solo cuotas (`w/ac.py`, `w/a2.py`): (1) con lo de más en 0, Deudas dice «Pagás ₡70,000 al mes: justo lo necesario. **Si algún mes podés pagar más, vas a terminar antes.**» (`plan_budget_min`): con P2 b pagar más cada mes no acelera nada; (2) «Cambiar mi pago» sigue preguntando «¿Cuánto más podés pagar cada mes, además?» y ¿Y si…? «Aumento» dice «terminás 0 meses antes»; (3) el paso 5 de Armá tu plan sigue con la fila «Lo de más · Cambiar ₡30,000». La decisión de Wilmer dice «con plata de más» y «Armá tu plan no pregunta», así que lo construido la cumple al pie de la letra; lo anoto para que lo decida él. Además, Armá tu plan muestra «Paso 1 de 4» y luego «Paso 3 de 4» (el mismo salto que ya había con el paso 4).

### H5 · MENOR (texto decidido; ya estaba en v7.59) · «la más pequeña» es falso si el préstamo al 0 % es mayor que las cuotas
`w/ac.py`: préstamo ₡500,000 al 0 % con cuotas de ₡90,000 y ₡360,000 → «Primero Prestamo, la más pequeña. Ninguna cobra intereses.» (ES y EN exactos del spec). La frase de v7.59 tenía el mismo defecto. CIERRE C proponía «sin contar las compras a cuotas»; Wilmer eligió la corta.

### H6 · MENOR (ya avisado por el constructor) · A esconde también «¿Por qué este orden?»
El spec dice solo «se esconde “Cuál va primero”»; el código (y `v760test` a-02b) también esconde la puerta «¿Por qué este orden?» (versión A1 de CIERRE). Falta que Wilmer confirme.

### H7 · MENOR · Proceso
- Los 8 commits terminan con `Co-Authored-By: el modelo rápido`; la tarea pedía «el modelo grande» exacto (el constructor lo dice en INFORME.md).
- El commit de caché (ce8aa8b) no es el último: después va e4c98d0 (`journey.py`).
- Las reglas nuevas de M, A y C (solo colones, ceros, `col` por céntimos, `1500.505`…) viven en `build/INFORME.md`, no en el spec (CLAUDE.md regla 1).
- `revisor-entrega` y `revisor-iphone` no corrieron; este informe y la crítica de las pruebas los sustituyen.

### Rarezas que no cuento como defecto
- Pegar un trozo con separador en medio de un número ya escrito corta lo que sigue (`w/pastemid.py`: `2,786,247` + «1.5» en la posición 1 → `21.57`); la lectura de lo pegado por `num()` entero se cumple cuando se pega sobre un campo vacío o seleccionado.
- Con una cifra con más de dos decimales, editar el campo recorta a dos (los datos guardados con más no cambian si no se toca: probado).
- Un campo que se redibuja con «12.5» a medias (cambio de idioma en la bienvenida) queda con P8 b apagado para siempre: ya vacío y vuelto a teclear, «12.500» da `12.50` y no `12,500` (`w/mid.py`; `col` mira `defaultValue`, que ahora trae punto).

## Lo que intenté romper y aguantó
- **Escribir tecla a tecla** (`w/fuzz.py`, modelo independiente escrito desde el spec): unas 160 secuencias de 40 teclas (dígitos, `.`, `,`, Borrar, Suprimir, flechas, Inicio/Fin) en Chromium (₡ y $) y WebKit: texto, cursor y `num()` iguales al modelo, 0 diferencias. **Con selección** (`w/fuzz2.py`): 741 + 376 ediciones, 0. El fuzz **falla con dos mutantes** que le hice a la app (borrar punto sin regla, cursor al final): 7 y 18 diferencias. Pegado (`w/paste.py`, 62 textos, Chromium y WebKit idénticos): `520.000`, `520,000`, `1.234,56`, `1,234.56`, `1.5`, `0,50`, `1e5` (15, como `num()` de antes), `₡`/`$`/`US$`, invisibles de WhatsApp, 400 y 200 000 dígitos (0,15 s, num=0 sin colgarse). Deshacer/cortar/rehacer del navegador no duplican nada.
- **Un monto guardado no cambia** (`w/rt.py`): 19 valores (0, 12.345, 999.999, 0.001, 1234.5678, 100000.75, 5e-7, 1e21, 1.2e23, 0.1+0.2, 33333.333333333336, negativo…) en las hojas de deuda y los tres datos de Ajustes: abrir, no tocar, guardar deja el dato igual y `edited()` en falso, igual que v7.59 (12.345 se lee 12345 en las dos versiones: es de antes). Bienvenida (`w/onb.py`): idioma a medias, recargar, Atrás/Siguiente conservan «1,234,567». Armá tu plan de punta a punta con `1.250.000`, `45.000`, `30.000`: guarda 1250000, 45000, 30000. Aguinaldo: una sola vez `save()` en los dos motores (el `change` de WebKit).
- **Los 23 campos de monto** (`w/inv.py`): todos con `data-amt` e `inputmode="decimal"`; fuera y sin cambio: tasa, día, cuotas que faltan, horas y «Aumento (%)».
- **Desborde** (`w/ovf.py`): con 12 cifras agrupadas los campos de media fila (pInt, pIns, dBal, dMin, yAmt) cortan unos 23 px a 320; con 9 cifras caben. Nada fuera de pantalla.
- **A** (`w/ac.py`, `w/rnd.py`, capturas `w/shots/*`): frase exacta «Pagás ₡100,000 al mes: ₡30,000 más que tus pagos.» (una cuota: «…más que tu cuota.»), sin «Eso de más va…», sin «Cuál va primero»; Armá tu plan va del 1 al 3 y vuelve del 3 al 1; con tarjeta viva o «Faltan de anotar» todo sigue igual. 60 conjuntos de deudas al azar (Chromium 40, WebKit 20, ES/EN): 0 errores de consola.
- **C**: ES y EN exactos del spec; también con tarjeta al 0 % y con avalancha; dos préstamos o tasa real no lo disparan.
- **`.btn`**: `text-align:center` en todos los botones visibles de las 4 pestañas a 320 y 360; el único de dos líneas («Revisar mi plan paso a paso») queda centrado, día y noche, ES y EN.
- **Regla 3/5/6/7**: `sw.js` solo cambia el caché a `homecoming-v7.60`; sin `(?<`; 880 = 880 claves ES/EN (`invariantes`); el nombre va con `esc()`; ningún nombre de modelo en archivos.
- Suite parcial sobre `nueva` (Chromium): `invariantes`, `campostest`, `seguridadtest` (con `servidor/`), `onbtest`, `wiztest`, `journey`, `hoytest`, `v751test` (38 de 38), `v710`, `botonestest`: todo rc=0; `v760test` m-03, m-04 y s-01 pasan.

## No comprobado
iPhone y Safari instalado (cursor al reescribir, tecla de coma/punto por región, dictado), Android y teclados con composición reales, revisor-iphone/revisor-entrega, `margenestest` (no lo corrí), el resto de la suite de CLAUDE.md (el constructor dice que la corrió entera).
