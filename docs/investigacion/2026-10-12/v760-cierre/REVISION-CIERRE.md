# Revisión del cierre de v7.60 (segunda tanda) · `origin/proto/v760`, b4fff4e a de7990f

Revisor: otro modelo que el autor. Solo informé: no cambié archivos del repo, no hice commits ni push. No abrí .xlsx. No imprimí `const WEBP=`.
Copias de trabajo: `antes` (b4fff4e) y `despues` (de7990f), borradas al final. Mis guiones y capturas están en esta carpeta (fuera del repo).

## Veredicto

**Se puede unir en `beta-prueba`**, diciendo cuatro cosas (ninguna es un número equivocado que meta esta rama):
1. Las 8 reglas nuevas y las 6 filas del registro de errores del informe todavía no están en el spec ni en ESTADO §7b. Van en la misma unión.
2. Tres cambios se ven y Wilmer no los vio: «pasan a {next}» (H6a), «Tu plan empieza por Faltan de anotar» (H6b) y los 20 px del recibo en el paso 5. Son arreglos de frases falsas o de un hueco; no piden decisión, pero hay que mostrárselos con foto. Las fotos del autor no existen (están en el scratchpad del chat viejo). Saqué cuatro capturas: `foto-dos-cuotas-antes.png`, `foto-dos-cuotas-despues.png`, `foto-faltan-y-cuotas-antes.png`, `foto-faltan-y-cuotas-despues.png` (390 px, día).
3. Siguen en pie, ya estaban en la v7.59.1 publicada y esta rama no los empeora: la deuda equivocada en «pasan a {next}» / «libera … para {next}» en planes sin cuotas (5 a 7 % de las mezclas), y las frases H1 a H5 con solo cuotas.
4. Lo de WebKit y lo de iPhone lo tiene que decir como «no comprobado» (abajo).

Después de unir: suite completa en `beta-prueba`. La tabla «Corrida final» del informe no se puede comprobar desde aquí (ver punto 7).

## 1. Cada commit hace lo que dice (regla 2) · bien, con una salvedad

Leí `git show --stat` y el diff de los 12. Todos hacen lo que dice su mensaje. `app/index.html` tiene unas 95 líneas de diff (con `-U0`), todas explicadas por la tabla. Solo se tocaron 8 archivos (CLAUDE.md, index.html, CIERRE.md, 4 pruebas, v760d.py nuevo). `sw.js` y el diccionario no se tocaron.

| Commit | Qué | Veredicto |
|---|---|---|
| ec00de9 | H10 (`keepA`, `keepV`, `numK`; `num()` y `numS()` intactos) | bien |
| 8a30e04 | H8 (retorno temprano en `amtEdit`) | bien |
| caf1240 | H9 (`_ba`, `_ca`) | bien |
| abcce4a | H6a (`wizNext5`) | **mal, menor**: también trae la prueba x5-01 de H6b (`git show abcce4a:pruebas/v760d.py \| grep -c x5-01` da 1; H6b no toca v760d.py) |
| 31710a0 | controles de v760b | bien (ver punto 4) |
| 3571308 | H6b (`wizTarget`) | bien |
| 3100087 | CSS 20 px | bien |
| 16b1b90 | `int(m//1000)` | bien |
| f45a629 | margenestest y botonestest llegan al paso 5 | bien |
| 12c5d36 | v760d.py: errores de consola y contextos | bien |
| d02b2a8 | `field()` arma el texto una vez y dos comentarios | bien: no cambia comportamiento (leí el diff) |
| de7990f | informe | bien |

**Mal (menor):** abcce4a deja rojas dos cosas hasta los commits siguientes: los controles de `v760b.py` (d1-03, d2-01) hasta 31710a0, y x5-01 hasta 3571308. Choca con la lección del 3 oct («la prueba se pone al día en el mismo commit») y con «un commit por cambio». El autor lo dice en el informe. Solo molesta si alguien hace bisect o cherry-pick suelto; unida entera no importa.

## 2. Reglas de CLAUDE.md en el diff · bien

- Sin `(?<`: `grep -c '(?<' app/index.html` da 0, y 0 en el diff.
- `esc()`: lo nuevo que va a HTML son números (`keepA` usa `esc(String(+n))` y `esc(txt)`); los nombres de deudas de `wizNext5` salen por el `esc(nx5.name)` que ya existía.
- Frases nuevas: ninguna. El tramo de `index.html` desde la línea 514 (donde empieza `I18N`) hasta antes del primer cambio de código es idéntico byte por byte entre b4fff4e y de7990f (md5 `e65585832c75…` las dos).
- Paridad: en el navegador, `Object.keys(I18N.es).length` y `.en` dan 881 y 881 en las dos copias; 0 claves de una sola lengua.
- Caché: `app/sw.js` no está en el diff; sigue `homecoming-v7.60`. `origin/beta-prueba` está en `homecoming-v7.59.1`, así que v7.60 no se publicó antes.
- `num`, `numS`, `fmtIn`, `okFile`, `okShared`, `money` no aparecen en el diff (regla 12 de M).
- Datos privados: `grep -ciE` con el patrón del filtro del hook sobre todo el diff da 0; ningún .xlsx.
- Lugar: el informe está en `docs/investigacion/2026-10-12/v760-cierre/`; nada de claves ni material de examen; nada en `main`.

**Pendiente (mal, menor, de proceso):** regla 1 y regla 12. Las 8 reglas nuevas no están en `docs/HOMECOMING-v7-SPEC.md` y las 6 filas del registro no están en `docs/ESTADO.md` §7b. El autor lo dice. Hay que pegarlas en la unión.

## 3. Regla 1: qué necesita a Wilmer y qué no

| Cambio | ¿Necesita decisión? | Por qué |
|---|---|---|
| H6a «pasan a {next}» del motor | No (arreglo de frase falsa, ESTADO 6.1) | P2 b: lo de más nunca va a una compra a cuotas; «pasan a Ropa» era falso. Se ve distinto: el 25 % de las mezclas con cuotas cambia de deuda (mi cuenta: 617 de 2,499; la del autor, 557 de 2,194). Con tarjeta que queda en cero y después solo cuotas, se esconde la mitad «pasan a…» (misma regla que D1, punto 1 del 8 oct, sin texto nuevo). **Mostrar con foto.** |
| H6b «Tu plan empieza por Faltan de anotar» | No | El spec v7.59 ya lo dice (línea 1208: con solo cuotas, «Faltan de anotar» sí recibe lo de más, y la invariante de Q «cuenta solo tus deudas que sí reciben lo de más»). El informe exagera al decir que cambia 6l Q. En mi foto la frase cuadra con la tabla de la pantalla (₡80,000 en «Faltan de anotar», ₡20,000 de cuota en Ropa). **Mostrar con foto.** |
| 20 px en el paso 5 con solo cuotas | No (devuelve el hueco que D1 se llevó) | El revisor de iPhone lo marcó «gusto» y pidió foto. |
| Reglas 1, 7, 8 del informe (numK, pruebas) | No | Internas. |
| Reglas 2 y 3 (H8, H9) | No | Cumplen la regla 3 de M que Wilmer aprobó el 12 oct. Solo la lectura «seleccionar todo y escribir = escribir todo de nuevo» es interpretación, y es la natural. |

## 4. Pruebas que se validan solas (regla 12)

**Lo que corrí.** `v760d.py` de la punta nueva contra cada app, Chromium (`MOTORES=chromium`), un navegador a la vez. Para la punta vieja copié `v760d.py` a `antes/pruebas/` para que `x8-01` lea los `margenestest.py` y `botonestest.py` viejos.

| App | Resultado |
|---|---|
| b4fff4e | 9 FALLA, 0 EXCEPCION, 0 PASA. Todas por valor. |
| de7990f | 9 PASA, rc 0, sin errores de consola. |

Valores de b4fff4e (no del guion):
- x1-01: `a · total anotado: obtuve 99999, esperaba 99.999`, saldo quedó en 0.
- x1-02: cuota 99.999 → 99999, tasa 30.125 → 30.13, saldo de la cuota 250 → 299997.
- x1-03: Lo básico 400.125 → 400125; cuota de la hoja: saldo 250 → 300; paso 3: 50.125 → 50125.
- x2-01: `['4,876.53', 7]` en vez de `['4,876.32', 6]`; `99.999` + 5 → `99.99`.
- x3-01: `0.50` en vez de `0,505`.
- x4-01: «…pasan a Ropa» en vez de «…pasan a Prestamo».
- x5-01: `Tu plan empieza por Ropa` en vez de `…por Faltan de anotar`.
- x6-01: 4 en vez de 20.
- x8-01: `[0, 1, 2, 3, 4, 4]` en vez de `[0, 1, 2, 3, 4, 5]`.

El `ins: 300.5` raro de x1-02 en b4fff4e no es un fallo del guion: la app vieja lee la póliza «12.345» como 12345 y la topa en la cuota (300.5). Lo comprobé abriendo la app.

**WebKit: no se puede saber.** `pw.webkit.launch()` falla aquí (`/opt/pw-browsers/webkit-2359/pw_run.sh` no existe) y no corrí `playwright install`. Los 5 casos de WebKit del autor no los vi. De los 14 PASA del informe, vi 9.

**¿Las pruebas pueden fallar con el error que buscan?** Sí. Hice 12 copias mutantes de la app nueva (un cambio cada una, el patrón apareció una sola vez en cada una). Cada mutante cae por valor en el caso esperado:

| Mutante | Cae en |
|---|---|
| `numK('wFund')` → `num` | x1-03 (c) |
| `numK('pIns')` → `num` | x1-01 (b) |
| `numK('dMin')` en `debtCuoSame` → `num` | x1-03 (b) |
| `numK('wIns')` → `num` | x1-02 (Carro) |
| `numK('eEss')` → `num` | x1-03 (a) |
| `numK('wApr')` → `num` | x1-02 |
| sin restaurar `data-n` al cambiar el tema | x1-02 (tema) |
| sin `_cts=false` de H9 | x3-01 |
| sin el retorno temprano de H8 | x2-01 |
| CSS 20 px → 4 px | x6-01 |
| `nx5` otra vez por `rank` | x4-01 |
| `wizTarget` sin excluir cuotas | x5-01 |

**Los tres controles de `v760b.py` que cambió 31710a0 (y 3571308): bien, no esconden nada.** Corrí `SOLO=d1-03,d2-01` en las cuatro combinaciones:

| Pruebas | App | Resultado |
|---|---|---|
| punta | punta | 2 PASA |
| base | base | 2 PASA |
| base | punta | 2 FALLA: justo los cuatro controles que cambiaron los commits (d2-01 «pasan a Ropa»; d1-03 tarjeta + cuota «pasan a Celular»; d1-03 «Faltan de anotar» + cuotas, «Tu plan empieza por Ropa» y «pasan a Ropa»), y ninguno más |
| punta | base | 2 FALLA: los mismos controles, por valor |

Cada control nuevo concuerda con el motor: x4-01 imprime el reparto del motor (`RECIBEN_JS`) y coincide con la frase. Solo cambiaron esos tres controles, nada más de `v760b.py`.

**No son circulares.** Además de `v760d.py`, comprobé con mis propios guiones (en esta carpeta):
- `indep_nx5.py`: 2,499 mezclas al azar con compras a cuotas (algunas con «Faltan de anotar»). Comparé `wizNext5` de la app con una selección escrita por mí sobre el modelo independiente de `mathcheck.py` (su función `sim`, con `hits` y `payoff`): 0 diferencias. La regla vieja (`rank`) difiere del motor en 617.
- `indep_target.py`: 2,498 mezclas. Invariante escrita por mí desde el spec (línea 1208 y P2 b): «el objetivo no es una compra a cuotas si hay otra deuda; no es «Faltan de anotar» si hay deuda tuya que reciba lo de más». Punta: 0 violaciones. Base: 382.
- `mathcheck.py` de la punta: rc 0, `mismatches` 0 (240), `new_mismatches` {}, `hits_mismatches` 0 en 8,226 meses, `faltan_mismatches` 0, `plan_end_mismatches` 0.

**Salvedades de las pruebas (menores):**
- `x3-01` solo teclea con `keyboard.type`. La rama `_ca` (composición) de H9 no la ejerce ninguna prueba. Probé a mano con CDP (`h9comp.py`): da lo mismo que la base y no se rompe nada. En la práctica `_ca` casi no cambia nada, porque un texto con punto y más de un carácter entra por el camino «bulk», que no mira `_cts`.
- `x1-01 (a)` llama `shPay('c','99.999')`, algo que la app no hace sola. El autor lo dice. Lo que sí se alcanza es la póliza (b).
- El informe dice «x1 a x8», pero no hay x7.

## 5. H10 en la v7.59.1 publicada · bien (leyendo `d525276`, sin correr la app)

En `d525276`:
- «Ya pagué»: `field('pTotal',…)`, `field('pInt',…)`, `field('pIns',…)` llenan con `plainIn(x)` = `String(x)` → «99.999». `payConfirm` lee con `num()` (línea 2165). `numS("99.999")` cae en `/^\d{1,3}(\.\d{3})+$/` y da 99999.
- Lo básico: `field('eEss',…)` + `num('eEss')` en `ess-save` (línea 2864).
- Paso 3: `value="${plainIn(wiz.fund||'')}"` + `wiz.fund=num('wFund')` (línea 2322).
- Hoja de la cuota: `plainIn(d.min)` y `debtCuoSame` con `num('dMin')` (línea 2311).
- Armá tu plan: `wizFill` usa `fmtIn` (`maximumFractionDigits:2`): redondea (99.999 → 100, 30.125 → 30.13) y no multiplica.
No existe `amtIn` en `d525276`. Todo coincide con lo que dice el informe. Solo se alcanza con datos importados (la app no escribe 3 decimales).

## 6. Hallazgos nuevos y «NO hice»: ninguno frena la unión

Lo que yo vi:

**Hallazgo nuevo 1 (el informe lo subestima un poco).** «pasan a {next}» (paso 5) y «libera … para {next}» (Deudas) salen de `rank` en planes sin cuotas. Mi guion `rankvsmotor.py`: en 1,431 mezclas de 2 a 4 deudas sin cuotas, 99 (6.9 %) nombran una deuda distinta de la del motor. Ejemplo: D0 préstamo 685,000 al 30 %, D1 préstamo 680,000 al 40 %, D2 tarjeta 155,000; snowball; ₡123,000. La frase dice D1; el motor le da lo de más a D0 (payoff D0 11 meses, D1 16). Ya estaba en la v7.59.1. **No frena** (esta rama no lo empeora y no es un número). Pero es una afirmación falsa sobre el plan que la app misma calcula, y el arreglo ya está probado: `wizNext5` sin la condición de cuotas. Recomiendo hacerlo en un commit aparte antes de abrir la beta a otras personas, y decírselo a Wilmer.

**Hallazgo nuevo 2 (`cuoNext`).** El informe dice «no lo reproduje». Lo reproduje (`cuonext_check.py`): 9 de 1,870 mezclas con cuotas, p. ej. D1 y D0 terminan ambas en 21 meses y Deudas nombra a D0 como la que recibe la plata de D1. Raro (0.5 %) y de antes. No frena.

**Hallazgos nuevos 3 y 4 (`bAmt` redondea; `okFile` acepta 3 decimales):** coinciden con lo que leí. No frenan.

**«NO hice»:**
- H1 a H5 (`extra_tip`, `wi_extra_spill` y sus tres hermanas, `ct_today4_b`, `agui_plan`, tip04, tip42). **Mal, menor, de alcance:** el punto 1 de «Decidido en el cierre de v7.60» ya dice que toda frase que nombre una deuda «primero» o diga que el pago de una compra a cuotas pasa a otra se esconde igual, sin texto nuevo. El informe los deja como «espera a Wilmer». Es D1 a medias, no una decisión nueva. H1 («Tu plan sugiere Ropa: con esa terminás antes.») es la más visible. No frena (estaban en la base). Decírselo a Wilmer.
- H12 y «Esa plata va a»: decisiones del constructor, sin cambio ahora. H12 ya está decidida (spec, 12 oct, punto 10).
- Pegar sobre «0» (decidido, punto 11, va en v7.61) y marco del recorrido (decidido, punto 12, v7.61).
- H7 (D2 con «No la sé»): una frase falsa con datos raros, de antes. No frena.

## 7. Supuestos sin comprobar en el lugar real

Los que el autor dice: iPhone, Safari, visor de claude.ai, teclado real, Netlify, `beta-prueba`. Estoy de acuerdo.

Los que añado:
1. **WebKit**: ver punto 4. Los 5 casos de WebKit no los pude correr.
2. **La tabla «Corrida final» del informe no se puede comprobar.** Sus salidas (`final/`, `final2/`, `x*_punta*.txt`, `fotos/`) están en `/tmp/claude-0/-home-user-Homecoming/02c601a3-…/scratchpad/`, que no existe aquí ni está en git. Yo corrí solo `v760d.py`, `v760b.py` (d1-03 y d2-01) y `mathcheck.py`. No corrí `v760b.py` entero (35), `v760test` (39), `v760fix`, `v760c`, `campostest`, `wiztest`, `cuotastest`, `invariantes`, `margenestest`, `botonestest` (así lo pediste). Deben correrse después de unir.
3. **H9 en iPhone**: depende de que `beforeinput` traiga la selección completa (`selectionStart` 0 y `selectionEnd` igual al largo). Es la misma suposición de D3 (`_bs`). Si Safari no la cumple, H9 queda como estaba (no hay regresión).
4. **Las fotos para Wilmer no existen** (punto 2 del veredicto).
5. **Se probó con reloj fijo (3 oct 2026)** y datos escritos por el autor; mis guiones usan mezclas al azar mías.

## 8. Otros «bien»

- Idioma y forma del informe: español, con «Cómo llegué aquí» al final. Honesto: dice que no pasó por `revisor-entrega`.
- Completo: cubre H6a, H6b, H8, H9, H10, los hallazgos 2 y 3 del revisor de iPhone y el 7 del revisor de entrega (mathcheck con Python 3.13). Lo que deja es lo que dice que deja.
- Skills: dice haber usado `code-review` y que los demás no aplicaban (no lo puedo comprobar).

## Los «mal», del más al menos dañino

1. Hallazgo nuevo 1: deuda equivocada en «pasan a»/«libera para» en 5 a 7 % de los planes sin cuotas. De antes; arreglo probado y disponible. No frena.
2. H1 a H5: D1 (ya decidido) a medias. No frena.
3. Spec y registro de errores sin tocar; tres cambios visibles sin spec ni foto de Wilmer (regla 1 y 12).
4. Las fotos y las salidas del informe no existen fuera del chat viejo (no se puede comprobar la corrida final).
5. Hallazgo nuevo 2 subestimado («no lo reproduje»: sí se reproduce, 0.5 %).
6. abcce4a deja pruebas rojas hasta los dos commits siguientes y trae x5-01 por adelantado.
7. `_ca` de H9 sin prueba; «x1 a x8» sin x7.

## No pude revisar

WebKit (no instalado aquí, no corrí `playwright install`), iPhone, Safari, Android, teclado real, visor de claude.ai, Netlify. El resto de la suite (punto 7.2). La salida del autor (scratchpad ajeno).
