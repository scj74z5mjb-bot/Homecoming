# F7: volver a la hoja de origen la abre arriba

**Veredicto: confirmado, pero no es regresión de v7.51.** Gravedad baja. El arreglo correcto cambia conducta visible, así que no va parche: decide Wilmer.

## El hallazgo

`openSheet` (app/index.html:1518, commit 67d7f8b) ahora siempre pone `$('sheet').scrollTop=0`. Eso incluye cuando `closeSheet` vuelve a la hoja de origen con `r.f()`. Según el hallazgo, la hoja de origen abre arriba y no donde estaba la persona. El ejemplo es «Hasta que te paguen»: bajar, tocar «Cambiar», guardar y volver arriba.

## Qué hice

1. Leí `openSheet` y `closeSheet` en HEAD y en 9666926.
   - El cambio entró en d727a8f («Arreglo: una hoja abre arriba, no con el scroll de la anterior», EN-10-T1). Agregó solo `$('sheet').scrollTop=0;` después de `innerHTML`.
   - En v7.50 no había reinicio. La hoja de origen heredaba el scroll de la hija, recortado al alto de la hoja nueva. Nadie guardaba la posición de la persona; coincidía o no por casualidad.
   - `shHist` (la hoja de cada deuda) ya ponía `scrollTop=0` por su cuenta desde antes, en las dos versiones.
   - Solo cuatro hojas se apilan como origen (`{k:…,f:…}`): `until`, `total`, `hist:id` y `yv:id`.
2. `repro.py` usa clics reales, reloj fijo (2026-09-30), `loadDemo` y una ventana de 320×568, en ES y EN.
   - A) En el recibo, para cada «Cambiar» (Te llega al mes → Ajustes en sSal; Lo básico; Pago a deudas; Ahorro → Ajustes en sFund), probé tres arranques: arriba, a 100 px y al fondo. En cada uno guardé la hoja hija sin cambiar nada. Comparé el scroll **en el momento del toque** con el scroll al volver. Un listener de captura anota el scroll real del toque, porque Playwright mueve la hoja si el botón está tapado.
   - B) En «Debés en total» con «Muchas deudas pequeñas»: bajé al fondo, toqué la última deuda y volví con atrás.
   - C) Medí el alto con scroll del recibo en 320, 375 y 390.
   - Lo corrí contra HEAD (`out_v751.json`), contra v7.50 (`app750/`, `out_v750.json`) y contra un prototipo de la opción B (`proto/`, `out_opcionB.json`). Resumen en `resumen.txt`.

## Resultado (320×568; «=» es que vuelve donde estaba al tocar)

| Caso | v7.50 | v7.51 | Opción B |
|---|---|---|---|
| Recibo, 24 casos (4 «Cambiar» × 3 arranques × 2 idiomas) | 6/24 | **10/24** | 24/24 |
| Lo básico y Pago a deudas, desde 100 o desde el fondo | vuelve a 0 (X) | vuelve a 0 (X) | = |
| Te llega al mes y Ahorro, desde arriba | **vuelve al fondo, 199** (X: título y «Te llega al mes» tapados) | 0 (=) | = |
| Te llega al mes y Ahorro, desde 100 | 199 (X) | 0 (X) | = |
| Ahorro desde el fondo | 199 (= por casualidad) | **0 (X)** | = |
| «Debés en total», tocar la última deuda desde el fondo (416/397) | 0 (X) | 0 (X) | = |
| Errores de consola | [] | [] | [] |

Cuánto scroll tiene cada hoja (`alto_total.json`, HEAD):

| Hoja | Dónde tiene scroll |
|---|---|
| Recibo | Solo a 320 (199–219 px). A 375, 390 y 430 cabe entero. A 320, con el recibo arriba, los 5 «Cambiar» se ven todos (y entre 177 y 391 de una ventana de 510). |
| «Debés en total» | 306–440 a 320, 130–227 a 375, hasta 67 a 390 |
| Hoja de deuda | Tiene scroll, pero se reinicia a 0 sola en las dos versiones |

## Conclusión

- **Lo que dice el hallazgo es cierto.** Al volver, la hoja de origen abre arriba y no donde estaba la persona. Pasa en 14 de 24 casos del recibo y en «Debés en total».
- **No es regresión de v7.51.** v7.50 tampoco volvía a donde estaba la persona:
  - En «Lo básico», «Pago a deudas» y «Debés en total» ya volvía arriba.
  - En «Te llega al mes» y «Ahorro» volvía al fondo, estuviera donde estuviera la persona.
  - v7.51 acierta en 10 de 24 casos del recibo; v7.50 acertaba en 6.
- El único caso que v7.51 empeora es «Ahorro» tocado con el recibo bajado del todo (2 de 24, ES y EN), y solo a 320 px. Ahí v7.50 acertaba por casualidad.
- El hueco real viene de v7.29 (spec 6e8): la pila nunca guardó el scroll de la hoja de origen.

## Por qué no hay parche

El arreglo correcto es la opción B: la hoja de origen guarda su scroll al apilarse y lo recupera al volver. Eso cambia lo que la persona ve, comparado con v7.50 y con v7.51. Por ejemplo, «Debés en total» volvería al fondo y no arriba. También hay una tensión con el spec 6e8:

- «después de cambiar algo uno vuelve a donde estaba» pide la opción B;
- «con los números al día» se ve mejor arriba: a 320 px, volver al fondo del recibo tapa el titular «Te quedan ₡X», que es justo el número que cambió.

Regla 1 de CLAUDE.md: esto lo decide Wilmer.

Opciones:

- **A. Dejar v7.51.** Siempre arriba. Se ve el titular al día y es simple. A 320 px, en el recibo, todo «Cambiar» queda a la vista; en «Debés en total» con muchas deudas hay que volver a bajar.
- **B. Volver al scroll exacto.** Son 2 cambios de una línea:
  - en `openSheet`: `{SHCUR.y=$('sheet').scrollTop;SH.push(SHCUR);}`
  - en `closeSheet`: `if(SHCUR){if(r.y)$('sheet').scrollTop=r.y;return;}`
  - Lo probé en `proto/`: 24/24 y 2/2. `en-10-t1.py` y `v729test.py` pasan (código 0, ningún `false`, `errors_*` vacíos).
  - Diff de referencia: `opcionB-referencia-NO-APLICAR.diff`. **No aplicar sin aprobación.**
- **C. Mixta.** Arriba en el recibo (cabe casi entero y el titular es lo que cambió) y scroll exacto en «Debés en total» (es una lista).

No toqué el worktree: `git status` está limpio y no hice commits.

## Archivos

Todos en /tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/v751/cr/F7/:
`repro.py`, `out_v750.json`, `out_v751.json`, `out_opcionB.json`, `resumen.py`, `resumen.txt`, `alto_total.py`, `alto_total.json`, `explora.py`, `proto_aplicar.py`, `proto/` (HEAD con la opción B), `proto_en10.out`, `proto_v729.out`, `opcionB-referencia-NO-APLICAR.diff`, `app750/`, `v750.html`.
