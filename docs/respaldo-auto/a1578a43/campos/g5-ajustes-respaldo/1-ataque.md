# g5-ajustes-respaldo · Ataque a los campos de Ajustes y del respaldo

Revisado sobre v7.49 (el repo no se tocó). Chromium 1194 con Playwright, `http.server` en un puerto al azar (30000–39999), service worker bloqueado, reloj fijo 2026-09-28, datos de ejemplo `base`. Para el respaldo levanté `servidor/local.mjs` en otro puerto al azar, con `window.HC_API`. Los servidores se apagaron al terminar.
Las líneas son de `app/index.html` **sin** contar la línea WEBP (en el archivo real, sumá 1 a las que pasan de la 374).
Scripts: `t1_nombre.py`, `t1b_ancho.py`, `t2_sync.py`, `t2b_sync.py`, `t3_restaurar.py`, `t4_detalle.py`, `t5_neg.py`, `t6_propaga.py`, `t7_numajustes.py`, `t8_fund.py`, `t9_largo.py`, `t10_min0.py`. Los archivos de restaurar están en `files/` y las capturas en `shots/`.

## Los campos del grupo

| Campo | Dónde | Tipo | inputmode | pattern | maxlength | Quién lo lee |
|---|---|---|---|---|---|---|
| Tu nombre `#sName` | Ajustes (1866) | text | — | — | 30 | `settings-save` (2039): `.trim().slice(0,30)` |
| Idioma | Ajustes | botones `data-action=lang` | — | — | — | `S.lang=b.dataset.l` (solo es/en) |
| Moneda | Ajustes | chips `data-action=currency` | — | — | — | `S.cur=b.dataset.c` (₡ $ € £ MX$) |
| Salario, horas, lo básico, día de pago, ahorro al mes (`sSal sHrs sEss sPay sFund`) | Ajustes, `field()` 1532 | text | decimal | — | — | `num()` 1529 en `settings-save` 2039 |
| Confirmá tu clave `#syConf` | 1958 | text | — | — | **4** | `syncConfirm` 1962 → `normKey` 1892 |
| Código o clave `#syIn` | 1959 | text | — | — | — | `syncJoin` 1970 → `normKey` 1892 |
| Restaurar un respaldo `#restoreFile` | 364 | file (.json) | — | — | — | `restoreFromFile` 1464 → `okFile` 1916 → `okShared` 1908 |

Idioma y moneda no dejan escribir: solo se pueden atacar desde un archivo o desde otro teléfono (ver A2).

## Hallazgos

### g5-ajustes-respaldo-A1 · media · CONFIRMADO: el archivo de respaldo (y el otro teléfono) acepta negativos, salario 0 y fechas imposibles; salen montos con «-» y se ganan stickers solos
- **Dónde:** `okShared` 1908–1915 (`n=x=>x==null||typeof x==='number'&&isFinite(x)` solo pide que sea finito; `D` y `dt` aceptan `2026-13-45`, `1900-01-01`, `3000-01-01`, `1/2/3`). Lo usan `restoreFromFile` 1464 (vía `okFile` 1916), `syncNow` 1940 y `syncJoin` 1973.
- **Carga:** un respaldo válido con una sola cosa cambiada (t3, t5):
  - deuda con `balance:-500000` → Deudas: «Tarjeta BAC | mín. ₡55,500 · 36% · día 5 | **₡-500,000** | 0 h»; «Debés en total» baja de ₡16,220,000 a ₡15,100,000; se gana el sticker **`debt1`** (primera deuda pagada);
  - `salary:-1000000` → Hoy: «₡16,220,000 · a **₡-5,780 la hora**», «0 h»;
  - `salary:0` u `hours:0` → «**0 h** · a ₡0 la hora», «Son 0 horas de tu trabajo» y «No alcanza por ₡1,408,708»;
  - `min:-31000` → «mín. **₡-31,000**»; `apr:-50` → «**-50%**»;
  - `budget:-100000` → «Pagás **₡-100,000** al mes, pero los mínimos suman ₡435,500. Faltan ₡535,500…»;
  - `fund.balance:-1800000` → «AHORRO DE EMERGENCIA | **₡-1,800,000**» y en Progreso «**-2.3 de 3 meses**»;
  - `yearly.amount:-90000` → «Marchamo | diciembre | **₡-90,000** | ₡-7,500 al mes»;
  - un pago con fecha `3000-01-01` o `1900-01-01` → se gana el sticker **`s_early`** («Madrugador»);
  - `payments.total:-100000` → «Ya de vuelta en casa» baja de 58 h a 50 h.
- **Pasa al otro teléfono (t6):** A y B conectados. A restaura un archivo con saldo negativo, salario 0, moneda «9», pago del año 3000 y mes 0. B, después de `syncNow`, tiene `balance:-500000`, `salary:0`, `cur:"9"`, la fecha `3000-01-01` y `earned` con **`debt1` y `s_early`** que no se ganó. Hoy de B: «0 h | 915,100,000 · a 90 la hora». Ningún error de consola.
- **Qué no es nuevo:** `null` o campos que faltan, `month:13` y `name` objeto ya están en **R3-04**; `month:0` y `month:6.5` dan el mismo «undefined» en Tu plata (misma familia). Un saldo de `1e308` desborda Hoy y Deudas (familia de **R8-10**).
- **Arreglo mínimo:** en `okShared`, que los montos sean ≥ 0 (`balance apr min ins`, `total interest ins`, `amount`, `fund.balance/monthly`, `salary essentials budget aguinaldo`), `hours` > 0, `payday` y `due` enteros de 1 a 31, `month` entero de 1 a 12, y fechas que existan (año entre 2000 y el año que viene). Si no pasa, se rechaza con los textos que ya existen («Ese archivo no es un respaldo de Homecoming.», `sy_err_*`). Antes de endurecer, correr el corpus de 3.994 estados de v7.45, como pide R3-04. Sin lookbehind.
- **Prueba:** los casos de `t3_restaurar.py` y `t6_propaga.py` en `seguridadtest.py`: tienen que salir rechazados y `S.earned` no cambia.

### g5-ajustes-respaldo-A2 · baja · CONFIRMADO: la moneda de un archivo o del otro teléfono puede ser un dígito y los montos se leen mil veces más grandes
- **Dónde:** `okShared` 1910: `/^[^\s<>&"'`=]{1,5}$/` deja pasar dígitos, puntos y comas. `money` 1165 la pega delante.
- **Carga:** `"cur":"9"` en el archivo (t4, t6).
- **Qué pasa:** Hoy dice «Carro · **9215,000**», «**916,220,000** · a 98,382 la hora»; Deudas dice «DEBÉS EN TOTAL **916,220,000**». Pasa igual al otro teléfono.
- **Arreglo:** aceptar solo las 5 monedas de los chips (`['₡','$','€','£','MX$'].includes(o.cur)`), o al menos rechazar `[0-9.,]`.

### g5-ajustes-respaldo-A3 · baja · CONFIRMADO: el nombre que llega en un archivo no se recorta ni se revisa: con 5000 letras el saludo mide 18 mil píxeles
- **Dónde:** `restoreFromFile` 1464 (`S=Object.assign(sample(),d)`); `okFile` 1916 no revisa `name`. En Ajustes y en la bienvenida sí se corta a 30 (2039, 1271).
- **Carga (t9, a 320 px):** `name` de 5000 «A» → el `h1` «Hola, AAAA…» mide **18,197 px** de alto y Hoy mide 20,060 px (antes, 1,903). `name:["a","b"]` → «Hola, a,b». `name:true` → «Hola, true». El campo de Ajustes muestra lo mismo.
- Un nombre de deuda de 5000 letras en el archivo deja Deudas en **26,225 px**. Los nombres de deuda sí viajan al otro teléfono.
- **Relación:** R3-04 ya dice «`name:{"a":1}` → [object Object]». Esto lo amplía: largo y otros tipos.
- **Arreglo:** al restaurar, `S.name=typeof d.name==='string'?d.name.trim().slice(0,30):''`; en `okShared`, que el nombre de deuda y de gasto del año tengan como máximo 60 caracteres (el número lo decide Wilmer).

### g5-ajustes-respaldo-A4 · baja · CONFIRMADO: «Guardando ₡0 al mes, llegás en undefined NaN.» en Tu plata
- **Dónde:** `goalLine` en 1401: `if(S.fund.monthly>0){const n=Math.ceil(miss/S.fund.monthly);…d.setMonth(d.getMonth()+n)…}`. Con `n` enorme la fecha no existe: `monthName` da `undefined` y el año `NaN`.
- **Carga (t7, t8; a 390 y 320 px):**
  - Ajustes → «Ahorro al mes» `0,05`, `0.01` o `0.0001` → Tu plata: «Te faltan ₡600,000 para el siguiente paso. Guardando **₡0** al mes, llegás en **undefined NaN**.» Queda igual al recargar.
  - Ajustes → «Gastos básicos» con 13 dígitos o más (`9999999999999`) → «…Guardando ₡60,000 al mes, llegás en undefined NaN.» Con 19 dígitos o más, Tu plata se sale a 430 px (a 320) y a 662 px (con 30 nueves). El desborde es de la familia de R8-10; el «undefined NaN» es nuevo.
- **Arreglo sin texto nuevo:** guardar `S.fund.monthly=Math.round(num('sFund'))`, y en 1401 usar `sav_goal` solo si `S.fund.monthly>=1` y la fecha es válida (`isFinite(d)`) y `n<=1200`. Si no, usar `sav_goal_nomo`, que ya existe.

### g5-ajustes-respaldo-A5 · baja · CONFIRMADO: «Confirmá tu clave» corta lo pegado con un espacio o un guion y dice «No coinciden»
- **Dónde:** `#syConf` con `maxlength="4"` (1958). `normKey` quita espacios y guiones, pero después del corte.
- **Carga (t2b, con fill, type y paste):** « DJDW» (pegado con espacio adelante, como sale al copiar de Notas) queda « DJD»; «7B-38» queda «7B-3». En los dos casos sale «No coinciden. Revisá tu clave.» aunque la clave está bien. Minúsculas, salto de línea al final y O por 0 sí funcionan.
- **Arreglo:** subir `maxlength` (por ejemplo a 12) y comparar `normKey(v).slice(-4)===p.r.slice(-4)`. Así también sirve pegar la clave entera.

### g5-ajustes-respaldo-A6 · baja · CONFIRMADO: el error viejo «No coinciden» se queda en pantalla mientras la clave buena se activa
- **Dónde:** `syncConfirm` 1962 no limpia `#syErr` cuando la clave coincide.
- **Carga (t2b):** escribir `ZZZZ` → Confirmar → «No coinciden. Revisá tu clave.». Después escribir los 4 buenos → Confirmar con la red lenta (2 s). Durante la espera sigue diciendo «No coinciden. Revisá tu clave.» (captura `shots/conf_stale_err.png`), y después se activa bien (`SY.ver` existe).
- **Arreglo:** `syErr('')` apenas coincide, antes de las esperas.

### g5-ajustes-respaldo-A7 · baja · CONFIRMADO: «Traer tus datos» rechaza un código bueno con raya «—», guion corto «–», punto final, comillas, espacio invisible o dígitos anchos
- **Dónde:** `normKey` 1892 quita solo `\s` y `-`; `syncJoin` 1970 revisa `/^[0-9A-HJKMNP-TV-Z]*$/`.
- **Carga (t2b; cada intento con un código nuevo):** `E030E—3R45C`, `JS0BS–KGJN3`, `XE36VA8K97.`, `"2XJ5JVD2HT"`, `8GB9D​TN7DR` (con U+200B), `ＹＶＲＴＹＨＤＴＶＢ`. La clave de 32 con «—» entre grupos, lo mismo. Todos dan «Eso no parece un código ni una clave. El código tiene 10 caracteres y la clave 32.», aunque los 10 o 32 caracteres están bien.
- **Sí funcionan:** minúsculas, espacios, espacio duro, salto de línea, tabulador, O/I/L, la clave en grupos, en minúsculas o con saltos. Nada da error de consola.
- **Por qué importa:** el código se manda por WhatsApp o se copia de una frase («el código es XXXXX-XXXXX.»). Algunos teclados o apps cambian el guion por una raya.
- **Arreglo:** `s.normalize('NFKC').toUpperCase().replace(/[^0-9A-Z]/g,'')` y después O→0, I/L→1. El largo (10 o 32) se sigue revisando, así que la basura sigue rechazada.

### g5-ajustes-respaldo-A8 · baja · CONFIRMADO: «mínimo ₡-0 + ₡215,000»
- **Dónde:** `money` 1165: `Math.round(-0).toLocaleString()` da «-0». Se ve en «Cuánto va a cada deuda este mes» (1326) y en el paso 5 de Armá tu plan (1685).
- **Carga (t10):** Deudas → Carro → mínimo `abc` → Guardar (el camino de **R8-02**: el mínimo queda en 0). Deudas muestra «**mínimo ₡-0** + ₡215,000 · vence el 20». Pasa igual con `min:0` en un archivo.
- **Arreglo:** `money=n=>esc(S.cur||'₡')+(Math.round(n)||0).toLocaleString('en-US')`. Es del grupo de Deudas, pero lo reproduje acá.

### g5-ajustes-respaldo-A9 · baja · CONFIRMADO: «Tu nombre» guarda caracteres de control; U+202E da vuelta el saludo
- **Dónde:** `settings-save` 2039 y `onbNext` 1271 solo hacen `trim().slice(0,30)`.
- **Carga (t1, t1b):** `‮ana maria` → Hoy dice «Hola, **airam ana**» (captura `shots/nombre_rlo_390.png`). `a\u0000b` se guarda con el NUL en localStorage. No hay error y `esc()` funciona bien. Solo le afecta a la persona que lo escribió, porque el nombre no viaja al otro teléfono.
- **Arreglo:** quitar `[\u0000-\u001F\u007F​-‏‪-‮⁦-⁩]` al guardar.

## Qué no rompió nada (con evidencia)
- **Tu nombre**, 51 cargas × fill, type y paste, a 390 px: sin errores de consola. El HTML sale como texto («Hola, "><img src=x onerror=alert(1)>» sin `<img>` en el DOM). Queda igual al recargar. Solo espacios da «Hola». El corte de 30 no parte emojis (Chromium respeta el par sustituto; no hubo sustitutos sueltos). A 320 px, 30 «W», 30 «Ｗ» anchas, 15 🔥, familias ZWJ y zalgo parten línea sin desbordar (el `h1` mide 280 de 280).
- **Confirmá tu clave:** vacío, espacios, `abc`, `0000`, emoji, `<b>`, anchos → «No coinciden. Revisá tu clave.» y `SY` sigue en null.
- **Código o clave:** las 38 cargas de la lista (letras, `NaN`, `1e400`, 400 dígitos, árabes, anchos, emoji, HTML, comillas, NUL, U+202E, 5000 letras) → `sy_err_fmt`, sin errores de consola. U de más, 31 o 33 caracteres → rechazados.
- **Restaurar:** montos como texto (`"abc"`, `"620000"`), arrays y objetos en montos, `fund` null o array, `debts` objeto, `earned` string, `dismissed` array, `__proto__`, raíz array, `null`, texto, archivo vacío, `lang:"fr"`, `cur:"<b>"`, `fund.log` con fecha rota → «Ese archivo no es un respaldo de Homecoming.» sin tocar nada. Nombres con `<img onerror>` en deuda o en tu nombre → no se ejecutan (`window.__x` sigue en 0). 3000 deudas → se restaura sin error (Hoy mide 108 mil caracteres).
- **Campos numéricos de Ajustes** (255 combinaciones, t7): sin NaN ni errores, salvo A4. El salario 0 o inválido no se guarda. Las horas 0 o inválidas vuelven a 173. El día de pago se acota de 1 a 31. Lo de `num()` ya está en R8-01/02/05/06/10.
- **Nota:** activar el respaldo deja «Failed to load resource: … 404» en la consola. Es el GET normal de una bóveda que todavía no existe; no lo cuento como hallazgo.

## Tabla campo × carga

Leyenda: **ok** = se rechaza o se guarda tal cual, sin daño · **fmt** = «Eso no parece un código ni una clave…» · **nc** = «No coinciden. Revisá tu clave.» · **n/a** = no aplica.

| Carga | Tu nombre (fill/type/paste) | Confirmá tu clave | Código o clave | Números de Ajustes (`num`) |
|---|---|---|---|---|
| abc, 12abc, abc12, 1a2b3, uno mil | se guarda tal cual, saludo ok | nc | fmt | R8-01 (0 o dígitos sueltos) |
| vacío / solo espacios | «Hola» | nc | fmt | salario se queda; horas 173; lo básico y ahorro 0 (R8-02) |
| 0 | «Hola, 0» | nc | fmt | igual que arriba |
| -5000 / −5000 | tal cual | nc | fmt | R8-06 |
| 1e9, 1e400, Infinity, NaN, 0x1F | tal cual | nc | fmt | R8-01 |
| 30 nueves | tal cual (30) | se corta a 4, nc | fmt | desborde (R8-10) y, en lo básico, **A4** |
| 400 dígitos | se corta a 30 | nc | fmt | 0 (v7.45) |
| 1.000.000 … 1'000.000 | tal cual | n/a | fmt | R8-01 |
| ₡/¢/CRC/colones/$20/20 dólares | tal cual | n/a | fmt | R8-01 |
| ١٢٣, １２３, ½, ² | tal cual | nc | fmt (y **A7** con un código ancho válido) | 0 o dígito suelto |
| 💸, 🔥100 | tal cual; 🔥×20 sin partir | nc | fmt | R8-01 |
| `<b>1</b>`, `"><img…>` | texto escapado, sin `<img>` | nc | fmt | 0 |
| ' y " | tal cual | nc | fmt (y **A7** con comillas alrededor) | 0 |
| salto de línea | se cambia por espacio (fill/paste) o se quita (type) | un salto al final funciona | un salto al final funciona | ok |
| tabulador | se guarda; el saludo lo muestra como espacio | n/a | adelante funciona | ok |
| \u0000, ‮ | se guarda; **A9** | nc | fmt | 0 |
| 5000 letras | se corta a 30 | se corta a 4 | fmt | n/a |
| espacio o guion dentro de los 4 | n/a | **A5** | espacio y guion funcionan; «—» y «–» dan **A7** | n/a |
| 0,05 en Ahorro al mes | n/a | n/a | n/a | **A4** |
| 13+ dígitos en Gastos básicos | n/a | n/a | n/a | **A4** |
| Día de pago 0, 32, 15.5, -1, a | n/a | n/a | n/a | 1 / 31 / 15.5 (R8-05) / 1 / 1 |

**Restaurar desde archivo** (84 casos, t3):

| Carga en el .json | Resultado |
|---|---|
| monto `"abc"`, `"620000"`, `[1,2]`, `{a:1}` | rechazado, ok |
| monto `null` o que falta | aceptado (R3-04) |
| monto negativo, salario u horas en 0 o negativos, tasa negativa | aceptado → **A1** |
| `1e308` y `1e300` | aceptado, desborde (R8-10) |
| fecha `2026-13-45`, `31/02/2026`, `""`, `1/2/3` | aceptado, sin error visible |
| fecha año 1900 o 3000 | aceptado, sticker «Madrugador» → **A1** |
| `month` 0 o 6.5 | «undefined» en Tu plata (familia R3-04) |
| `payday` 0, 32, -1, 15.5, 1e9; `due` 0, 99, 15.5 | aceptado; la pantalla lo acota («hasta el 30») |
| `cur` «9», «💸», U+202E | aceptado → **A2** |
| `cur` `<b>`, `lang` «fr» | rechazado, ok |
| `name` 5000 letras, array, `true`, número | aceptado → **A3** |
| nombres con HTML | escapados, ok |
| `__proto__`, raíz array o null, texto, archivo vacío | rechazado, ok |
| `earned` con logros no ganados | aceptado (es el respaldo de la persona; no lo cuento) |
| 3000 deudas | aceptado, sin error |

## Cómo llegué aquí
- Leí R8.md y R3.md primero para no repetir lo que ya se sabe (R8-01, 02, 05, 06, 10 y R3-04). Después leí el código de cada campo sin imprimir la línea WEBP: `shSettings`, `settings-save`, `normKey`, `syncConfirm`, `syncJoin`, `okShared`, `okFile`, `restoreFromFile`, `money` y `goalLine`.
- Cada hallazgo marcado CONFIRMADO lo reproduje con Playwright y lo leí en `S`, en localStorage y en el texto de la pantalla. La propagación (A1, A2) la probé con dos teléfonos reales contra `servidor/local.mjs`, no a mano sobre `S`.
- Pesé más A1 porque junta tres cosas del pedido: la matemática deja de cuadrar, se ganan stickers solos y el otro teléfono recibe basura. Lo dejé en «media» y no en «alta» porque dentro de la app no encontré cómo escribir esos valores: hace falta un archivo editado a mano o de una versión futura rota. Es la misma duda que R3-03.
- A4 y A5 a A9 son bajos: dependen de cargas poco probables o solo afectan a quien las escribe. Los incluyo porque se ven feo («undefined NaN», «₡-0») o confunden («No coinciden» cuando sí coinciden).
- Dudas: no probé en iPhone real; el recorte de `maxlength` y el pegado pueden portarse distinto en Safari. Con `page.fill`, Chromium respetó `maxlength`; no sé si Safari hace lo mismo al pegar. El «paste» lo hice con Ctrl+V sobre el portapapeles de Chromium, no con el menú de iOS.
- Sesgo posible: buscar cosas «rotas» me empuja a contar casos de archivo editado a mano. Por eso separé lo nuevo de lo que ya estaba en R3-04 y R8-10.
- No abrí ningún .xlsx, no imprimí la línea WEBP y no modifiqué el repo.
