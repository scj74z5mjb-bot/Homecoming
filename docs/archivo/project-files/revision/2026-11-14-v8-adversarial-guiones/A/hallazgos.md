# Atacante A · Entradas por la interfaz real · v8 @ acbce98b

Rama `claude/project-thread-lni42k`, commit `acbce98b`. Solo leí y corrí copias. No toqué el repo.
Todo se hizo escribiendo con Playwright (`fill`/`type`) y tocando los botones de verdad. Chromium sin opciones, en local.

## Resumen

| Id | Título | Gravedad |
|---|---|---|
| A3 | «+ Agregar una deuda» guarda la tasa en blanco como 0 %: el plan sale con la mitad del tiempo y sin intereses | **bloquea la beta** (la gravedad la decide Wil) |
| A1 | «Tus horas»: el número se sale de la pantalla y la «h» desaparece con cifras de varios «1» | después |
| A2 | Un monto de 307 cifras deja «₡∞» e «Infinity»; en «Agregué a mi ahorro» el ahorro vuelve a 0 al recargar | después |
| A4 | «+ Agregar una deuda» sin escribir nada guarda «Nueva deuda» en ₡0 | después |

Más 9 notas que son comportamiento del spec o menores (sección «Notas»).

**Campos: probé 46 de 58.** Son 46 de los 55 que se alcanzan en la beta. Los otros 3 están apagados (`SW_PEGAR`, `SW_RESPALDO`). Detalle en «Inventario».

---

## A3 · «+ Agregar una deuda» (Deudas) guarda la tasa en blanco como 0 %: el plan sale con la mitad del tiempo y sin intereses

- **Pasos en el teléfono.**
  1. Abrí Deudas y tocá «+ Agregar una deuda».
  2. Elegí Tarjeta. Nombre «BAC», «Cuánto debés» ₡2,000,000, pago ₡80,000, día 10.
  3. Dejá la tasa en blanco. Es lo que hace quien no la sabe, y esta hoja no tiene «No la sé».
  4. Tocá Guardar.

  Deudas dice **«Terminás todo en unos 24 meses.»** y el plan da **₡0 de intereses**.

  La misma tarjeta en Armá tu plan, marcando «No la sé», da **«Terminás todo en unos 47 meses.»** y **₡1,812,639** de intereses.

  No sale «Supuse un … % de interés» ni ningún otro aviso. La deuda queda guardada con `apr: 0` y sin `aprUnknown`.
- **Guion:** `tasa-vacia.cjs`. Salida real (`tasa-vacia.out`):
  ```
  "hojaDeudas": { "apr": 0, "presupuesto": 80000, "meses": 25, "intereses": 0,
                  "deudas": "Terminás todo en unos 24 meses.", "nota": "" },
  "pasoFinal": 5,
  "armaNoLaSe": { "apr": 36.48, "aprUnknown": true, "presupuesto": 80000, "meses": 48,
                  "intereses": 1812639, "deudas": "Terminás todo en unos 47 meses.", "nota": "" }
  errores []
  ```
  `deuda-vacia.out` muestra lo mismo con otros números. Una tarjeta de ₡300,000 sin tasa da ₡4,173,719 de intereses en el plan, contra ₡4,207,139 si hubiera usado el tope.
- **Qué tendría que pasar.** Lo mismo que en Armá tu plan (`wizRead`, `app/index.html:4968-4969`). Sin tasa no se guarda y sale `wz_err_rate`, o se ofrece «No la sé» y se usa el tope legal con su nota.

  El spec 6g (`docs/HOMECOMING-v7-SPEC.md:602`) dice: «"No la sé" usa la tasa máxima legal… Es el peor caso, así el plan no queda corto». Aquí el plan queda corto a la mitad.
- **Dónde.** Es código v7:
  - `debtSave`, `app/index.html:5408`: `apr=C?0:num('dApr')`, y `num('')` da 0;
  - `app/index.html:5420`: la deuda nueva se guarda sin revisar la tasa;
  - la hoja es `shDebt`, `app/index.html:5399`.

  En la ronda v7.87 no lo encontré, así que no es «sigue vivo».
- **Gravedad: bloquea la beta.** Muestra una cifra falsa, la fecha de fin y el total de intereses, en la pantalla principal de Deudas. La causa es un paso que hace cualquiera que no sabe su tasa, y el público no tiene educación financiera: no saber la tasa es lo normal.
- **Arreglo propuesto (no lo apliqué).** En `debtSave`, para una tarjeta o un préstamo nuevo, hay dos opciones:
  - con la tasa vacía no se guarda y sale `wz_err_rate` en `#dErr`;
  - o se agrega la casilla «No la sé», la misma de Armá tu plan (`capRate()`, `aprUnknown`).

  Al editar una deuda que ya existe, un campo vaciado tampoco debería quedar en 0. Hoy `edited('dApr')` lo guarda en 0 %, y lo mismo pasa con el saldo y el mínimo.
- **Confianza:** alta en lo que pasa. Media en la gravedad: lo decide Wil. Puede que él piense que quien deja la tasa en blanco sabe que es 0.
- **Cómo intenté tumbarlo.**
  - Revisé si Deudas muestra algún aviso de tasa supuesta: `nota` sale vacía.
  - Revisé si el plan corrige solo el 0: `simulate` usa 0 tal cual.
  - Revisé si la hoja exige la tasa como hace con las cuotas: no la exige.

---

## A1 · «Tus horas» (bienvenida): el número se sale de la pantalla y la «h» desaparece cuando la cifra tiene varios «1»

- **Pasos en el teléfono, de 320 a 440 px.**
  1. Abrí la app nueva y tocá Empezar. Poné un nombre.
  2. En «¿Cuánto debés?» poné ₡32,113,000. Pago ₡50,000.
  3. En «¿Cuánto te llega?» poné ₡500,000, día 15, 40 h.
  4. Tocá «Ver mis horas».

  Sale «11,111» en grande y **sin la «h»**: la «h» queda cortada fuera del borde derecho.

  Con ₡3,000,000 y ₡467,000 sale «1,111 h». A 320 y 360 px la «h» queda mordida.

  Esa «h» es la que en la página dos «se vuelve la puerta» (fila 29), así que esa animación arranca fuera de la pantalla.
- **Guiones:** `revelacion.cjs` (con `MUTANTE=1` para el mutante) y `revelacion-barrido.cjs`. Salida real (`revelacion.out`, recortada). `cajaDer` es el borde de la caja con su margen de 16 px. `tintaDer` es dónde termina la tinta.
  ```
  !! 320 reduce deuda 32113000 salario 500000 → {"txt":"11,111 h","fs":"96px","cajaDer":304,"tintaDer":385,"vw":320,…} FUERA ["t300: h 385 …","t1500: h 385 …","t4000: h 385 …"]
  !! 320 reduce deuda 3000000 salario 467000 → {"txt":"1,111 h","fs":"96px","cajaDer":304,"tintaDer":331,"vw":320,…} FUERA
  !! 360 reduce deuda 32113000 salario 500000 → {"txt":"11,111 h","fs":"110px","cajaDer":340,"tintaDer":443,"vw":360,…} FUERA
  !! 390 reduce deuda 32113000 salario 500000 → {"txt":"11,111 h","fs":"112px","cajaDer":370,"tintaDer":451,"vw":390,…} FUERA
  !! 440 reduce deuda 32113000 salario 500000 → {"txt":"11,111 h","fs":"112px","cajaDer":420,"tintaDer":451,"vw":440,…} FUERA
     440 reduce deuda 172000000 salario 450000 → {"txt":"66,124 h","fs":"106px","cajaDer":420,"tintaDer":428,…}
  == MUTANTE (font-variant-numeric:normal)
     320 reduce deuda 32113000 salario 500000 → {"txt":"11,111 h","fs":"96px","cajaDer":304,"tintaDer":296,…}
     440 reduce deuda 32113000 salario 500000 → {"txt":"11,111 h","fs":"112px","cajaDer":420,"tintaDer":378,…}
  ```
  Con movimiento activado da lo mismo (`revelacion-movimiento.out`: 385 a 320 px, 451 a 390 px).

  Barrido (`revelacion-barrido.out`): 408 cifras, 400 al azar entre 10 y 200 000 h en escala logarítmica con semilla fija, más 8 fijas.
  ```
  320 {"casos":408,"fueraDePantalla":27,"dentroDelMargen16":89,"pierdeMedioDigitoOMas":7, "peor":["11,118 h [16,362] 90px","11,111 h [16,385] 96px","111,111 h [16,396] 86px","21,111 h …"]}
  390 {"casos":408,"fueraDePantalla":18,"dentroDelMargen16":70,"pierdeMedioDigitoOMas":7, …}
  440 {"casos":408,"fueraDePantalla":25,"dentroDelMargen16":56,"pierdeMedioDigitoOMas":1, "peor":["111,111 h [20,514] 112px"]}
  ```
  Los casos que pierden medio dígito o más son las cifras con muchos «1» (11,111 · 11,118 · 21,111 · 111,111). Las fotos `rev-320-reduce-500000.png` y `rev-390-reduce-500000.png` muestran la «h» cortada.
- **Qué tendría que pasar.** El spec, en la fila 29 (2), pide «el número con su «h» (112 px; 96 con 720 px de alto o menos; **baja de 2 en 2 hasta caber**)». Tiene que caber entero, con su «h», dentro de los 16 px de margen.
- **Dónde.**
  - `v8/js/17-tus-horas.js:66-67` mide el ancho con `canvas.measureText`:
    ```js
    const ancho = p => { cv.font = cs.fontWeight + ' ' + p + 'px ' + cs.fontFamily; return cv.measureText(fin).width * 1.02 - fin.length * .035 * p; };
    while (px > 36 && ancho(px) > w) px -= 2;
    ```
  - El CSS del número (`v8/css/35-tus-horas.css:22`) usa `font-variant-numeric:tabular-nums`. En pantalla un «1» ocupa lo mismo que un «8», pero el canvas no conoce `tabular-nums` y mide el «1» angosto. Con muchos «1» la cuenta dice que cabe, y no cabe.
  - El mutante lo confirma: con `normal`, los mismos casos caben.
- **Por qué no lo vio `pruebas/v8/tushoras.cjs`.** Esa prueba usa ₡500,000 / ₡2,883,340 y ₡99,999,999 / ₡250,000, y ninguna de esas cifras de horas tiene un «1».
- **Gravedad: después**, pero antes de abrir la beta a más gente. No cambia datos ni la cifra: en las 400 al azar todos los dígitos se ven. Lo que se pierde es la «h», en la primera pantalla que ve más o menos 1 de cada 15 personas. Es la pantalla de la promesa del producto, así que conviene arreglarlo pronto.
- **Arreglo propuesto (no lo apliqué).** En la medida, después de poner el tamaño, medir la caja real del texto (un `Range` sobre `.big`, o el `scrollWidth`) y bajar de 2 en 2 mientras no quepa. Otra opción es medir en canvas el texto con todos los dígitos cambiados por «0», que da el ancho tabular. Además, agregar a `tushoras.cjs` los casos 11,111 h y 1,111 h.

  El mismo patrón de canvas está en `01-corredor.js:86`, `07-bienvenida.js:27,37` y `03-anillo-centro.js:18`. Con lo que se puede escribir ahí no lo vi fallar (`campos-unos.cjs`: 24 casos, todos caben), pero conviene revisarlo junto.
- **Confianza:** alta en Chromium. En Safari la letra puede medir distinto; no lo vi en un iPhone.

---

## A2 · Un monto de 307 cifras o más deja «₡∞» e «Infinity» en pantalla, y en «Agregué a mi ahorro» borra el ahorro al recargar

- **Pasos en el teléfono.**
  1. Abrí Progreso y tocá «Agregué a mi ahorro».
  2. Pegá un número de 308 cifras, por ejemplo un texto copiado por error.
  3. Tocá Guardar.

  Sale el aviso «Ahorro actualizado: ₡∞.». Progreso dice «AHORRO DE EMERGENCIA ₡∞ · Infinity meses de lo básico», y se gana el logro «Tres meses de ahorro».

  Al recargar, el ahorro queda en **₡0** («Todavía no tenés ahorro de emergencia»): el ₡1,800,000 que había se pierde. La bitácora guarda `1e+308`.
- **Guion:** `ahorro-infinito.cjs`. Salida real (`ahorro-infinito.out`, recortada):
  ```
  "antes": { "bal": 1800000, "log": [-35000, 60000], "guardado": 1800000 },
  "campo1": "99,999,999,999,999,999,999,999,999,999,9… (410 letras)",
  "tras1": { "bal": null, "log": [60000, 1e+308], "guardado": null },
  "pantalla": [ "tras guardar/today: texto «∞»: … Ahorro actualizado: ₡∞.…",
                "tras guardar/progress: texto «∞,Infinity»: … AHORRO DE EMERGENCIA ₡∞ Infinity meses de lo básico …" ],
  "recargado": { "bal": null, "log": [60000, 1e+308], "guardado": null },
  "progreso": "… AHORRO DE EMERGENCIA ₡0 Todavía no tenés …",
  "err": []
  ```
  La misma clase de error aparece en otros campos (`hojas-440.log`, `bienvenida-440.log`):
  ```
  !! lo-basico eEss 300dig {"dif":["ess: 1e+308"],"mal":["pestañas/savings: desborde página 7514>440", …]}
  !! agregue fAmt 300dig {"dif":["fund: {\"balance\":null, …"]}
  !! aj-basico sEss 300dig {"dif":["ess: 1e+308"], …}
  !! pay 300dig {… "S":{"salary":400000,…,"budget":1e+308, …}}   ← Deudas dice «₡∞ al mes»
  ```
  También hay desbordes enormes de pantalla con `bAmt`, `sSal`, `sAgui`, `yAmt`, `sFund`, `wBudget`, `wFund` y `wMore5`. En esos casos se ven «faltan ₡∞» y cifras de miles de px de ancho, pero el dato no se pierde al recargar.
- **Qué tendría que pasar.** Como en R16: 10¹² o más no se guarda, el campo tiembla y la hoja sigue abierta. Nunca debe salir «∞» o «Infinity», ni un ahorro que vuelve a 0.
- **Dónde.**
  - `num()` acepta cualquier número finito (`app/index.html:4698`).
  - `fund-save` suma sin tope (`app/index.html:5874-5875`): `cents(1800000 + 1e308)` da `Infinity`, y `JSON.stringify` lo guarda como `null`.
  - El pago al mes de la bienvenida tampoco tiene tope (`onbNext`, `app/index.html:3600`).
  - Las deudas sí están cubiertas: tienen `fin()` y la prueba `c6` de iniciotest (revisión `cents-isfinite-revision-2026-11-09.md`). Los gastos del PRO tienen el tope de 10¹² (R16).
  - El ahorro, «Lo básico», el gasto del año y «Cuánto pago al mes» no tienen tope. Esto no sale en la ronda v7.87.
- **Gravedad: después.** Pierde datos, pero hace falta pegar 307 cifras: nadie lo escribe a mano. Lo pongo porque el arreglo es corto y cierra toda la clase de error.
- **Arreglo propuesto (no lo apliqué).** Un tope común en `num()` y `numS()`, por ejemplo que dé 0 o rechace si el valor es ≥ 10¹². La otra opción es usar el `fin()` de las deudas en cada guardado: `fund-save`, `ess-save`, `yearly-save`, `budget-save`, `onbNext`, `wizNext` (pasos 2 y 3) y `setSave`.
- **Confianza:** alta.

---

## A4 · «+ Agregar una deuda» sin escribir nada guarda «Nueva deuda» en ₡0

- **Pasos en el teléfono.** Abrí Deudas, tocá «+ Agregar una deuda» y tocá Guardar sin escribir nada. Pasa lo mismo si escribís solo el nombre o un saldo 0.

  Queda una fila «Nueva deuda · Esta deuda ya está en cero. ₡0 ›», y sigue ahí al recargar.

  Con nombre y mínimo pero sin saldo pasa igual: queda «BAC … ₡0» con el mínimo de ₡15,000 guardado.
- **Guion:** `deuda-vacia.cjs`. Salida real (`deuda-vacia.out`, recortada):
  ```
  { "caso": "todo vacío", "seGuardo": true, "hojaAbierta": false, "error": "",
    "nueva": { "name": "Nueva deuda", "type": "card", "balance": 0, "apr": 0, "min": 0, "due": 1, … },
    "filaEnDeudas": ["Nueva deuda Esta deuda ya está en cero. ₡0 ›"],
    "logrosNuevos": [], "pagoAlMes": "520000 → 520000", "deudasTrasRecargar": 4 }
  { "caso": "nombre y mínimo, sin saldo", "seGuardo": true,
    "nueva": { "name": "BAC", "balance": 0, "min": 15000, … }, "filaEnDeudas": ["BAC Esta deuda ya está en cero. ₡0 ›"] }
  { "caso": "saldo 0 escrito", "seGuardo": true, … }
  errores []
  ```
- **Qué tendría que pasar.** El spec §2 (`docs/HOMECOMING-v7-SPEC.md:38`) dice: «Una deuda con saldo 0 y nombre por defecto no se crea. El formulario no guarda hasta que hay nombre y saldo.» Armá tu plan sí lo cumple (`wz_err_bal`, `wz_err_min`).
- **Dónde.** `debtSave`, `app/index.html:5420` (código v7). La deuda nueva se agrega si los números son finitos, sin revisar que el saldo y el mínimo sean mayores que 0. Desde la v7, solo las compras a cuotas tienen esa revisión (`:5412-5414`).
- **Gravedad: después.** No cambia el total ni el plan: en la prueba, el pago al mes y los meses quedan iguales y no sale ningún logro. Pero deja en la lista una deuda falsa «ya en cero», que se quita con «Quitar».
- **Arreglo propuesto (no lo apliqué).** En `debtSave`, para una tarjeta o un préstamo nuevo:
  - sin un saldo mayor que 0, mostrar `wz_err_bal` en `#dErr`;
  - sin un mínimo mayor que 0, mostrar `wz_err_min`.

  Son las mismas claves del paso 1 de Armá tu plan. Va junto con el arreglo de A3.
- **Confianza:** alta.

---

## Notas: comportamiento del spec o menores (decide Wil)

1. **El signo menos se descarta.** «-5» avanza como 5; el spec lo documenta. Pero en los campos que no reformatean con `data-amt` (la tasa y el día), el campo sigue mostrando «-500» mientras se guarda 500 % o el día 31. Lo que se ve no coincide con lo guardado hasta que se reabre la hoja. *Comportamiento del spec, decide Wil.*
2. **Las letras se quitan.** «1e308» en la tasa queda como 1308 %. Una tasa de «1.000.000,50» se acepta tal cual. No hay tope de tasa en la hoja ni en Armá tu plan (200 % y 1000 % pasan). *Decide Wil* si va un tope, por ejemplo el de microcrédito (51,51 %) con un aviso.
3. **Fecha de pago 1900-01-01** en «Ya pagué»: se acepta. El spec 165 dice que solo se cambian las fechas vacías o futuras. *Comportamiento del spec.*
4. **Pagar más que la deuda** cuenta el exceso como interés (spec 159). *Comportamiento del spec.*
5. **Compra a cuotas con más de 1200 cuotas** (10000, o 1308 por la nota 2). El motor corta en 1200 meses, y el paso 2 pide «Con ₡1,099,511,627,776,000 al mes ya empieza a bajar». *Después*: la cifra es absurda, pero nadie tiene 1200 cuotas. Basta un tope de cuotas, por ejemplo 360.
6. **Saldo de 300 cifras en la hoja de Deudas:** la hoja se cierra sin guardar y sin decir nada (`fin()` lo frena, pero no avisa). *Después.*
7. **En la bienvenida, un número de 300 cifras** recibe el mensaje «Poné un monto mayor que cero.». El texto engaña, pero el dato no entra. *Después.*
8. **Una deuda de ₡500 muestra «0 h».** *Decide Wil* si se muestra «menos de 1 h».
9. **Desbordes con montos de 16 cifras.**
   - 9,999,999,999,999,999 se guarda como 1e16 (precisión de JavaScript).
   - Con 16 cifras, la pestaña Deudas se sale de pantalla a 440 px; ₡999,999,999,999 ya se sale a 320 px.
   - En «Ya pagué», con los detalles abiertos, la flecha queda 2–3 px fuera del cuerpo de la hoja, sin barra de desplazamiento.

   Los montos realistas, hasta ₡99 mil millones, caben a 320 px. *Después.*

---

## Inventario: probé 46 de 58 campos

Lo saqué del código, no de la pantalla. Un `grep` de `<input` en `app/index.html` (sin la línea WEBP) da 29 etiquetas `<input>`, 2 `<textarea>` y 3 `<select>`. A eso se suman los campos que arma `field()` (21 ids) y `SET_F` (Ajustes).

`contenteditable` aparece 0 veces fuera de un selector. `prompt(` para escribir: 0, porque los dos que hay son `beforeinstallprompt` de Android. La capa v8 (`v8/js/*.js`) no crea ningún campo: «Anotar» solo abre las hojas de siempre.

| Pantalla | Campos | Probé |
|---|---|---|
| Bienvenida | `onbName`; `onbIn` deuda, pago, salario y horas («Otro número»); `onbDay` | 6 de 6: 4 con la batería completa y día y horas con 25 casos |
| Armá tu plan | `wName`, `wBal`, `wApr`, `wUnk`, `wMin`, `wLeft`, `wDue`, `wIns`, `wBudget`, `wFund`, `wMore5` | 11 de 11 (`wUnk` solo en `tasa-vacia`) |
| Hoja de la deuda (tarjeta, préstamo con póliza, cuotas) | `dName`, `dBal`, `dApr`, `dMin`, `dLeft`, `dDue`, `dIns` | 7 de 7 |
| Ya pagué | `pTotal`, `pInt`, `pIns`, `pDate` | 4 de 4 |
| Me cayó plata extra | `xAmt`, `xDate`, `xDebt`, `xRest` | 2 de 4 (las dos listas no se escriben) |
| Cuánto pago al mes / ¿Y si…? | `bAmt`, `wAmt` | 2 de 2 |
| Lo que te llega | `sSal`, `sPay`, `sAgui`, `sQ1` | 3 de 4 |
| Ajustes | `sName`, `sHrs`, `sPay`, `sEss`, `sFund` | 5 de 5 |
| Tu plata | `eEss`, `yName`, `yAmt`, `yMon` | 3 de 4 |
| Progreso | `fAmt` (Agregué y Usé) | 1 de 1, en las dos hojas |
| PRO | `pfAmt`, `bgAmt`, `bgN_*`, `bgA_*`, `bgEI` | 2 de 5 |
| Comentarios (beta) | `fbTxt` | 0 de 1 |
| Respaldo | `restoreFile` | 0 de 1 (es de otra área) |
| Apagados en la beta | `pfTxt` (`SW_PEGAR`), `syConf`, `syIn` (`SW_RESPALDO`) | 0 de 3 (no se alcanzan) |

## Lo que probé y pasó

- **Bienvenida (`bienvenida.cjs`): 129 casos.** Fueron 16 de nombre, 31 de deuda, 31 de pago, 26 de salario, 12 de día y 13 de horas.
  - 0 errores de página. 0 código ejecutado (`window.__x` = 0). 0 HTML inyectado.
  - El día solo acepta de 1 a 31. Las horas, de 1 a 112, y 0.5 se redondea a 1.
  - Con salario 0 no avanza («Poné un monto mayor que cero.»). Con ₡1 sale una cifra finita, «86,500,000 h», con dos avisos («Pagás más de lo que te llega», «salen ₡0 por hora»). No sale «Infinity horas».
- **Hojas (`hojasA.cjs`): 21 escenarios y 42 campos.** A 440 px corrieron 476 de los 518 casos. A 320 px, con la lista GRANDE, corrieron 138 de 151.
  - 0 errores de página y 0 `__x`.
  - Lo único que cambió al recargar fue el caso Infinity de A2.
  - Los casos que no corrieron son de campos que no aparecen en esa hoja: `pIns` en el pago de una tarjeta, `bgAmt` en la hoja de grupo y `pfTxt`, que está apagado.
- **Armá tu plan (`arma.cjs`): 153 casos de punta a punta.** Cubren tarjeta, préstamo con póliza, compra a cuotas y los pasos 2, 3 y 5.
  - 0 excepciones, 0 errores de página y 0 `__x`.
  - Lo guardado es igual antes y después de recargar en todos los casos.
- **Inyección.** En todos los campos de texto (nombre, nombres de deuda, `wName`, `yName`, `sName`) probé `<img src=x onerror=…>`, `"><svg onload=…>`, `javascript:`, `{{7*7}}`, `${7*7}`, RTL, ancho cero, emojis 🏠💸, saltos de línea y 10 000 letras.
  - **0 ejecuciones y 0 HTML inyectado.** No sale 49 en lugar de `{{7*7}}`.
- **Fechas.**
  - El campo `date` no deja escribir fechas imposibles: 31 feb, 30 feb, 0000-00-00 y texto basura se rechazan.
  - 9999-12-31 y cualquier fecha futura quedan como hoy (`okDate`).
- **Palabras malas en pantalla.** Solo aparecen en A2: NaN, undefined, null y [object Object] salen 0 veces en todas las corridas, e Infinity solo en el caso de A2.
- **Guiones puntuales.**
  - Revelación: 16 casos, más 4 con el mutante y 4 con movimiento.
  - Barrido: 408 cifras a 3 anchos.
  - `deuda-vacia`: 5 casos. `tasa-vacia`: 2. `ahorro-infinito`: 1.
  - `campos-unos`: 24 casos, todos caben.
  - `yapague-ancho`: 6 casos; solo aparece la flecha de 2–3 px de la nota 9.

## Lo que no pude probar

- **Campos sin probar:**
  - `bgN_*`, `bgA_*` y `bgEI`: la hoja de grupo del PRO que abrí no tenía esos campos y no busqué otro camino;
  - `sQ1`, la quincena;
  - `fbTxt`;
  - las listas `xDebt`, `xRest` y `yMon`;
  - `restoreFile`, que es de otra área;
  - `pfTxt`, `syConf` y `syIn`, que están apagados en la beta.
- **iPhone y Safari:** no los probé. Todo corrió en Chromium. A1 depende de cómo mide la letra cada navegador.
- **Inglés:** corrí todo en español. No revisé si los mismos casos dan textos distintos en inglés.
- **Teclado real:** usé `fill` y `type`. No probé el teclado numérico de iOS ni el autocompletado.
- **Incidente: corté un proceso de otro atacante.**
  - Qué hice: a las 09:51:31 quise parar mi corrida lenta de hojas. Busqué los procesos por nombre (`ps | grep "[n]ode hojas.cjs"`) y maté 5 PIDs: 11142, 11155, 11156, 18688 y 18711.
  - A quién afectó: al menos uno era de D, que también tiene un `D/hojas.cjs`. Su `hojas.log` quedó cortado a las 09:51:31.
  - Qué hice después: avisé a la coordinación, y ella le avisó a D.
  - Antes de eso, del mismo modo, había cortado mis propias corridas de la bienvenida (PIDs 5474, 7456 y 7477).
  - Desde entonces no maté nada más. Cada corrida lleva `timeout` y termina sola, y renombré mi guion a `hojasA.cjs`.
  - La regla de ahora: guardar el PID de lo que arranco y cerrar solo esos.

## Archivos

Están en `/mnt/project-files/revision/2026-11-14-v8-adversarial-guiones/A/`:

- **Base:** `lib.cjs` (ayudantes y barrido de pantalla) y `cargas.cjs` (las cargas).
- **Barridos y sus salidas:**
  - `bienvenida.cjs` → `bienvenida-440*.log`, `bienvenida-dia-horas.log`, `bienvenida-440.json`;
  - `hojasA.cjs` → `hojas-440.*`, `hojas-320.log`, `hojas-320-grande.json` (`hojas.cjs` es la versión lenta original);
  - `arma.cjs` → `arma-440.*`.
- **Guiones de cada hallazgo y sus salidas:**
  - `revelacion.cjs` → `revelacion.out`, `revelacion-movimiento.out`, fotos `rev-*.png`;
  - `revelacion-barrido.cjs` → `revelacion-barrido.out`;
  - `ahorro-infinito.cjs` → `ahorro-infinito.out`;
  - `tasa-vacia.cjs` → `tasa-vacia.out`;
  - `deuda-vacia.cjs` → `deuda-vacia.out`.
- **Otros:** `campos-unos.cjs`, `yapague-ancho.cjs`, `mapa.cjs` → `mapa.out`, `explora.cjs` y `explora-wiz.cjs`.

Para correrlos: `NODE_PATH=$(npm root -g) node <guion>.cjs`. `W=320` cambia el ancho.

## Fuentes

- `app/index.html`, `v8/js/*.js` y `v8/css/*.css` de `acbce98b`. Son primarias: leí el código.
- `docs/HOMECOMING-v7-SPEC.md` (§2 línea 38, 6g línea 602, líneas 159 y 165, fila 29, R16). Es primaria; es la fuente de verdad del producto.
- `pruebas/v8/tushoras.cjs`. Primaria: la usé para ver por qué no atrapó A1.
- `revision/ronda-adversarial-v787-2026-11-02.md` y `revision/cents-isfinite-revision-2026-11-09.md`. Son secundarias y me sirvieron para no repetir lo ya visto. Confío en ellas porque traen guiones.
- Mis corridas en Chromium. Son primarias, pero de un solo navegador.

## Cómo llegué aquí

- **Lo que supuse.**
  - Que la hoja de Deudas debe seguir las mismas reglas que Armá tu plan. El spec lo dice para el saldo (§2). Para la tasa lo inferí de 6g: el spec no dice en ningún lado que la hoja pueda guardar 0 % sin preguntar.
  - Que cerca del 7 % de la gente ve el error de A1. Ese número sale de cifras al azar en escala logarítmica, no de datos reales de salarios y deudas en Costa Rica.
- **Lo que pesé más.** Las cifras falsas en pantallas que la persona usa para decidir. Por eso A3 va arriba aunque el arreglo sea chico. A2 pierde datos, pero lo bajé a «después» porque nadie escribe 307 cifras.
- **Dónde tengo dudas.**
  - La gravedad de A3. Wil puede pensar que dejar la tasa en blanco es decir 0 %. Yo creo que en este público casi nunca lo es.
  - En Safari, A1 puede salir peor o mejor.
- **Sesgos posibles.** Como atacante, tiendo a subir la gravedad. Para compensar, intenté tumbar cada hallazgo, bajé A2 y A4 a «después» y mandé a notas lo que el spec ya decide. También pude no ver campos que solo aparecen con estados raros, porque partí casi siempre del ejemplo «base».
