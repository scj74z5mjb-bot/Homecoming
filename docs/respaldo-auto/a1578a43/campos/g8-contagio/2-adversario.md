# g8-contagio · Adversario: ¿se sostienen los hallazgos?

Revisado sobre v7.49 (`3e01769`), sin tocar el repo. Chromium 1194 con Playwright, `http.server` en puerto al azar (apagado), service worker bloqueado, respaldo con `servidor/local.mjs`. Mis scripts, JSON y capturas: `campos/g8-contagio/adv/` (`a1a2.py`, `a4578.py`, `a36.py`, `a6q.py`). Líneas de `index.html` sin la línea WEBP. Ningún error de consola ni `pageerror` en mis corridas, salvo el 404 del primer respaldo (esperado) y el 400 de A6.

## Primero, el método del atacante
- Todos los campos son `<input>` de texto con `inputmode="decimal"` (`field`, 1532). No hay `type=number`: `fill`, `keyboard.type` y pegar (portapapeles real + Ctrl+V) dan el mismo valor. Lo comprobé en `sSal`, `sEss` y `eEss` con 9 cargas × 3 formas: mismo resultado en las 81.
- **Lo que el iPhone real no deja:** con `inputmode="decimal"` el teclado del iPhone trae solo los 10 dígitos y el separador decimal del país (en es-CR, la coma). No trae «¢», letras, espacio ni «-». Así que «¢450.000», «450 mil», «12abc» o «-5000» **no se pueden teclear** en el teclado normal. Caminos reales: **pegar** (lo más probable: copiar el monto de la app del banco, un SMS, WhatsApp o un comprobante, donde «¢» es común), teclado externo, o un teléfono Android (Gboard trae «-», «,», «.» y espacio en el teclado numérico; no lo probé). «0,01» y «0,1» **sí** se teclean en el iPhone.

## Veredictos

### A1 · Salario mal escrito regala los 5 stickers de horas — **exagerado** (reproducido; bajaría a media)
- **Reproducido (a1a2.json, capturas `a1_sSal_paste_390.png`, `a1_prog_sSal_paste_320.png`):** pegar «¢450.000» en Salario → `S.salary=450`, Hoy «6,235,689 h» y «₡16,220,000 · a ₡3 la hora», toast «Logro nuevo: Un mes de tu vida», `S.earned` gana `h173 h346 h519 h1038 h2076`. Corrijo a 1.450.000 y recargo: horas 58, los 5 stickers siguen en localStorage. Igual con «¢450.000,00», «450 mil», «CRC 450.000», «12abc», «-5000», «0,01», a 390 y 320 px, con fill, keyboard.type y pegar.
- **Por qué no es alta:**
  1. **La permanencia es del spec, no un error:** §B línea 161 «Stickers ganados se quedan: un logro ganado no se pierde aunque cambie el salario (§6h)», y 163: «los que … se guardaron al cambiar el salario, se quedan». Lo comprobé: un salario **correcto** más bajo («₡450.000,00» o «450,000») también deja `h173` para siempre. Lo que propone el atacante («solo al anotar un pago») es cambiar el spec, no arreglar un error.
  2. **La causa ya está en R8-01 y R8-06** (num: «¢»→÷1000, «-» ignorado). El arreglo de R8-01 ya resuelve «¢», «CRC» y «colones». Lo nuevo de A1 es la consecuencia (stickers) y los casos que R8-01 no cubre: «450 mil», «12abc», «0,01».
  3. **En el iPhone solo se llega pegando** (o con teclado externo); el teclado decimal no trae «¢» ni letras.
  4. El daño que queda es cosmético (stickers de más). Las horas en pantalla vuelven a estar bien al corregir el salario. La matemática no queda rota.
- Sigue valiendo la pena arreglarlo: pegar desde el banco es un camino real, y una persona ve «6,235,689 h» y se asusta.

### A2 · Lo básico mal escrito regala «Tres meses de colchón» — **se sostiene** (media)
- **Reproducido:** «Lo básico» (hoja de Tu plata, `eEss`) y Ajustes (`sEss`), pegando «¢800.000» → `S.essentials=800`, `fundMonths()` = 2250, toast «Logro nuevo: Tres meses de colchón»; al corregir a 800.000 y recargar, `fund3` sigue. Igual a 320 px.
- **Ojo con el ejemplo del atacante:** con los datos de ejemplo (ahorro ₡1.800.000), «¢350.000» bien leído (350.000) da 5,1 meses: `fund3` se ganaría **igual**. Su ejemplo no demuestra un sticker regalado. Con un valor real mayor que ahorro ÷ 3 (por ejemplo ₡800.000) sí se regala, y eso es lo que reproduje. El hallazgo se sostiene; la evidencia citada no era la buena.
- Solapa con R8-01 (que ya cita «¢350.000» en lo básico → 350), pero la consecuencia (`fund3`) es nueva.

### A3 · Los stickers y montos mal leídos pasan al otro teléfono — **duplicado** (de A1/A2)
- **Reproducido (a36.json, `a3_B_prog.png`):** A pega «¢450.000» y «¢800.000»; B recibe `salary 450`, `essentials 800` y `fund3, h173…h2076`. A corrige y respalda: B vuelve a 1.450.000 y 800.000, pero los 6 stickers se quedan en B (también después de recargar).
- Es la misma falla de A1 y A2: compartir `earned` y los montos es lo que pide el spec 6j («el mismo plan»). El arreglo es el mismo (que no entre la basura).
- **El arreglo opcional no serviría:** probé en B qué ganaría por su cuenta, sin `earned` recibido. Con el salario compartido de 450, B se gana solo `fund3, h8, h40, h173 … h2076`. Que cada teléfono recalcule sus stickers no evita nada.

### A4 · 307+ dígitos se vuelven ∞ y al recargar la deuda cuenta como pagada — **se sostiene** (baja)
- **Reproducido (a4578.json, `a4_prog_390.png`, `a4_prog_320.png`):** saldo del Carro = 308 nueves pegados → `1e+308`; «Ya pagué» ₡100.000 → `Infinity` en memoria, `null` en localStorage. Hoy «₡∞ · a ₡8,382 la hora» y «∞ h»; Deudas «Son ∞ horas de tu trabajo», «(unos ₡∞)»; Progreso «₡574,000 pagados de ₡∞ · 0% del camino». Recargo: `balance:null`, total ₡7,020,000, toast «Logro nuevo: Una deuda menos» (`debt1`). Igual a 390 y 320 px.
- Solo pegando 308 dígitos; nadie lo hace sin querer. Baja está bien. Toca R8-10 (sin tope) y R3-04 (`okShared` acepta `null`); lo nuevo es la cadena ∞ → null → «pagada» → sticker.

### A5 · Horas o ahorro extremos: «∞», «Infinity», «undefined NaN» — **se sostiene** (baja)
- **Reproducido:** Ajustes → Ahorro al mes «0,01» **y también «0,1»** (las dos se teclean en el iPhone) → Tu plata: «Te faltan ₡600,000 para el siguiente paso. Guardando ₡0 al mes, llegás en undefined NaN.» (captura `a5_sfund001_390.png`, también a 320). Con «0,3»: «llegás en mayo 168693»; con «1»: «Guardando ₡1 al mes, llegás en septiembre 52026». Nadie ahorra ₡0,1 al mes; baja está bien.

### A6 · Un nombre enorme deja de guardar todo o traba el respaldo para siempre — **exagerado** (sigue baja)
- **Reproducido (a6q.json):** nombre de 6.000.000 de letras → en localStorage queda el nombre viejo (11 letras); «Pago registrado. 12 horas a casa.»; al recargar, 5 pagos en vez de 6. Con 5.000 letras todo bien. Es R3-01, al que se llega pegando megabytes.
- **Respaldo (a36.json, `a6_A_ajustes.png`):** con 900.000 letras, 400 en consola y «No se pudo respaldar. Se intenta de nuevo solo.»; B se queda con 5 pagos. **Pero no es «para siempre»:** al cambiar el nombre a «Tarjeta» y respaldar, el mensaje se va y B recibe el pago (6 pagos, nombre «Tarjeta»). La persona no sabría que la causa es el nombre, pero se puede arreglar. El `maxlength` que propone sigue siendo buena idea.

### A7 · Un nombre con llaves se cambia por números — **se sostiene** (baja)
- **Reproducido:** nombre «Tarjeta {hours} {amount} {rest}» → «Ya pagué»: «Bajan ₡100,000 de Tarjeta 12 {amount} {rest}. Eso son 12 horas a casa.» Nombre «Tarjeta 1 horas» → «Bajan ₡100,000 de Tarjeta 1 hora.» y el .ics «SUMMARY:Pagar Tarjeta 1 hora». «Casa {name}» no cambia (no hay `{name}` en esa frase). Nombres así son raros; baja está bien. El arreglo propuesto no usa lookbehind (regla 5).

### A8 · NUL y RLO crudos en el .ics y el CSV — **se sostiene** (baja, PLAUSIBLE el daño)
- **Reproducido:** «Tarjeta\u0000BAC» se guarda con el NUL; `remindersICS()` da «SUMMARY:Pagar Tarjeta\u0000BAC» y `csv()` la fila con el NUL; el RLO igual. La norma del calendario (RFC 5545) no permite caracteres de control en el texto, así que el archivo queda fuera de norma. Qué hace el Calendario del iPhone no lo probé. El NUL no se puede teclear en el iPhone; solo llega pegando o desde el otro teléfono.

## Nada nuevo que agregar
No encontré hallazgos nuevos fuera de lo del atacante, R3 y R8. Dos notas que cambian arreglos propuestos: el arreglo opcional de A3 no sirve, y A1 pide cambiar el spec 161/163.

## Cómo llegué aquí
- Reproduje todo con mis propios scripts, sin reusar los del atacante (solo copié la forma de conectar dos teléfonos). Probé las tres formas de escribir porque me lo pidieron, aunque los campos son de texto y no esperaba diferencia. No la hubo.
- Pesé más dos cosas: qué permite el teclado del iPhone (`inputmode="decimal"`) y qué dice el spec. Lo del teclado viene de cómo iOS muestra el teclado decimal (MDN, `inputmode`: «decimal» son dígitos y separador decimal; el signo menos es opcional según el aparato). **No lo probé en un iPhone real**, y el dictado por voz podría abrir otro camino que no revisé.
- La baja de A1 a media depende de que el daño sea cosmético y de que el spec pida que los stickers se queden. Si Wilmer considera que un sticker falso rompe la confianza tanto como un número falso, alta es defendible.
- En A2 corregí el ejemplo porque con los datos de ejemplo el sticker se ganaba igual. Sesgo posible: como adversario busqué motivos para bajar la gravedad, y puede que haya sido duro con A1 y A6.
- No abrí ningún .xlsx, no imprimí la línea WEBP, no toqué el repo y apagué mis servidores.
