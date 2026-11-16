# Revisión de la v7.80.1 antes de subirla a beta-prueba

Rama `proto/v780` @ `0f177e17` (= `origin/proto/v780-wip`) contra lo que está en beta-prueba, `f57a8929` (v7.80). Solo lectura; no cambié nada.

## Veredicto

**No bloquea la subida.** Los tres cambios de Wilmer (1A, 3A, 4A) hacen lo que dice el spec y nada más; el caché subió a `homecoming-v7.80.1`; no queda rastro de `bg_all_one` ni de `pfBar`/`.pfbar` en `app/`; paridad ES/EN intacta; sin `(?<`; el cursor del nombre no salta al sacar «<» y «>» (ni al pegar en medio); 4A no cambia nada sin el PRO ni con `free − G = 0`. Queda **una incoherencia del spec que 4A deja a la vista** (hallazgo 1, decisión de Wilmer, no bloquea) y un detalle cosmético (hallazgo 2).

## Lo que cambió en `app/` (de verdad)

`git diff 7b4d4f8b HEAD -- app/` (7b4d4f8b es el padre de f57a8929 del lado de `proto/v780`): 12 líneas de `index.html` y 1 de `sw.js`.

| Cambio | Dónde | Qué hace |
|---|---|---|
| 1A | `shBgGroup`, l. 2232 | La puerta «Ver los {n} gastos ›» sale solo con `L.length > 2`; `bg_all_one` sale del diccionario ES (l. 1164) y EN (l. 1573). |
| 3A | CSS `.bg-name`, l. 701 | Se quitan `border:0`, `background:transparent`, `padding:0` y `min-height:32px`: el campo hereda el estilo base de `input` (borde `--line` de 1 px, fondo `--card`, 48 px, radio 11). `.bg-sp{margin:0 0 20px}` (l. 699) pone 20 px entre grupos. |
| 4A | `moneyTop`, l. 2329 | El rótulo y el monto del total `#mnTot` miran `LN` (= `free − G`) y no `free`: `LN >= 0 ? mn_left_eb : mn_short`, con `pfSigned(LN)` o `money(−LN)`. Igual que la tarjeta de arriba (l. 2302). |
| Caché | `sw.js` l. 2 | `homecoming-v7.80.1`. |

**Ojo al unir en beta-prueba:** `git diff f57a8929 HEAD` también muestra `app/presupuesto.html` (338 líneas «nuevas»), `netlify.toml` (sin el `X-Robots-Tag: noindex`), `netlify/functions/sync.mjs` (sin `nombreBoveda`) y `pruebas/bovedatest.mjs`. No es de la v7.80.1: son commits que solo viven en beta-prueba (`7bd0d98b`, `c79826a4`, `087c583c`), y `proto/v780` no toca esos archivos, así que la unión los conserva como está hoy (igual pasó con la v7.80). Vale mirar después de unir que `app/presupuesto.html` no reaparezca y que el `noindex` siga.

## Hallazgos

### 1 · 4A deja el spec en contra de sí mismo: «No alcanza por» sin «Qué podés mover ›» — baja, decisión de Wilmer, no bloquea
- **Comprobado.**
- Código: la puerta «Qué podés mover ›» (l. 2329, `${e>0&&free<0?…door('move'…)`) y el consejo corto de arriba `#mnShortTip` (l. 2303, `${free<0?…r_short_b…}`) siguen mirando `free`, el plan. El total (4A) ahora mira `LN = free − G`.
- Spec: 6n.7 a dice «**Cuando no alcanza («No alcanza por», `mn_short`), debajo de ese total**, en Tu mes, va una fila-puerta «Qué podés mover ›»». 80-Q1 (4A) hace que el total diga `mn_short` con `free ≥ 0` y `G > free`, pero no dice nada de la puerta. Leídos juntos, 6n.7 a pide la puerta y el código no la pone.
- Cómo lo vi: PRO prendido, grupos de la maqueta A, un gasto de ₡300,000 en «Otros», salario ₡1,150,000, lo básico ₡800,000, ahorro ₡100,000 (`free` = ₡250,000, `G` = ₡300,000). El total dice «No alcanza por ₡50,000», la tarjeta de arriba también, la fila «Otros −₡300,000» queda encima, y **no hay** «Qué podés mover ›» ni el consejo corto (`move: false`, `tip: false`). Con `free < 0` (lo básico ₡1,100,000) sí salen los dos, como antes.
- Cómo falla: la persona lee «No alcanza por ₡50,000» y no tiene la fila que el spec promete debajo de esa frase. No es regresión: en la v7.80 tampoco salía la puerta en ese caso (el total decía «Lo que te queda −₡50,000», así que 6n.7 a no aplicaba al pie de la letra).
- Por qué no bloquea: las tres puertas de «Qué podés mover» mueven el plan (ahorro al mes, cuánto pago al mes, lo básico); aquí lo que falta viene de lo gastado en «Otros» o de pasarse de un grupo, que ya se explica en la fila de arriba. Puede ser lo que Wilmer quiere. Pero hay que decidirlo y escribirlo en una línea (en 80-Q1 o en 6n.7 a): A, la puerta y el consejo siguen con `free < 0` (lo de hoy; el spec 6n.7 a se aclara); B, salen también cuando el total dice «No alcanza por» (`LN < 0`), un cambio de dos condiciones en `moneyTop`.

### 2 · 3A: la letra del nombre no es la de los otros campos — muy baja, cosmético, no bloquea
- **Comprobado.**
- Código: `.bg-name{… font:600 1rem/1.4 var(--ui) …}` (l. 701). Los demás campos llevan `font:400 1rem/1.4` (l. 148) y encima `font-size: var(--t-lectura)` = 1.0625rem (l. 477–479). Medido: el nombre sale a **16 px en negrita** y el monto a **17 px normal** en el mismo grupo, a 320 y a 440, de día y de noche.
- Spec 80-Q9 (3A) pide «el borde y el fondo de los otros campos»; de la letra no dice nada. Borde (1 px, `--line`), fondo (`--card`), radio (11 px), alto (48 px) y relleno (12 px) sí son idénticos entre el nombre y el monto (los cinco grupos). Se ve bien en las capturas; solo lo anoto porque «como los otros campos» puede leerse como «igual en todo». Si Wilmer lo quiere igual, es quitar `font:` de `.bg-name` (y decidir si el nombre va en negrita).

## Comprobado y sin hallazgo

- **Paridad ES/EN.** Leído `I18N` en el navegador: las claves de `es` y de `en` son el mismo conjunto (0 solo en uno, 0 solo en otro) y cada clave compartida tiene los mismos `{marcadores}`. `bg_all` = «Ver los {n} gastos» / «See all {n} expenses».
- **esc().** El nombre del grupo sigue pasando por `esc()` en `value`, en el `aria-label` del botón de color y en los títulos (l. 2242, 2246); 1A, 3A y 4A no meten texto del usuario nuevo en HTML. 4A solo imprime `money()`/`pfSigned()`.
- **1A.** Hoja de Casa con 1, 2 y 3 gastos del período: puerta `null`, `null`, «Ver los 3 gastos›»; «Lo último» trae 1, 2 y 2 filas. Es 6u.4 2 y 2b al pie de la letra. La lista por «Otros» no cambia.
- **4A, sin el PRO y en los bordes.** Con el PRO apagado o sin grupos (`G = 0`), `LN = free`: el total y la tarjeta dicen lo mismo que en la v7.80 (`free` ₡250,000 → «Lo que te queda ₡250,000»; `free` −₡50,000 → «No alcanza por ₡50,000», con «Qué podés mover ›» y el consejo). Con el PRO: `G = free` → «Lo que te queda ₡0» (no «No alcanza por ₡0»); `G = free − 1` → «Lo que te queda ₡1»; `G = free + 1` → «No alcanza por ₡1»; `free < 0` con `G > 0` → «No alcanza por {G − free}»; pasarse de un grupo sin «Otros» (`Sg − M` = 20,000) → «No alcanza por ₡20,000» con la fila «Lo que te pasaste». El total y `#moneyCard .big` coinciden en todos los casos.
- **4A y los céntimos.** No se llega a `LN = −0,4`: `free` sale de `monthParts()`, que redondea cada parte, y un gasto con decimales en los datos (`a: 250000.4`, como vendría de un archivo) se descarta al validar (`G` quedó en 0 en la prueba). `LN` es entero siempre. Si algún día entrara un decimal, `money()` redondea igual arriba y abajo, así que total y tarjeta seguirían iguales.
- **80-Q3, el cursor.** En `#bgN_casa`: tipear «ho<» deja «ho» con el cursor en 2; seguir «la» da «hola»; cursor en 2 y tipear «>» deja «hola» con el cursor en 2; **insertar «x<y>z» en medio** (`insert_text`) da «hoxyzla» con el cursor en 5 (justo después de la «z»); **pegar «<<ab>>» con un evento `paste` real en la posición 1** da «haboxyzla» con el cursor en 3; seleccionar todo y tipear «<» deja vacío; escribir «Mi casa» y «Guardar» guarda «Mi casa». El borrador (`bgDraft[].n`) coincide con el campo en cada paso. La cuenta de l. 2251 (resta los «<»/«>» que había antes del cursor) está bien.
- **3A, medidas y capturas.** A 320×568 y 440×956, día y noche (Chromium, letra Inter): nombre y monto con el mismo borde (1 px sólido, `rgb(157,159,173)` de día y `rgb(101,112,132)` de noche), el mismo fondo (`rgb(251,248,241)` / `rgb(39,46,61)`), 48 px de alto, 11 px de radio; 8 px entre el nombre y su monto; **20 px entre cada grupo y el siguiente** (los cuatro huecos) y 20 px del último al total (los márgenes se funden); el botón de color de 48 px alineado al borde de abajo del monto (0 px); nada se sale de la pantalla (`scrollWidth` = `clientWidth`, ningún elemento fuera de 0–320). Capturas en `/mnt/project-files/app/v780/capturas-v7801/` (`split_{320,440}_{light,dark}.png`, `split_*_fin.png` con el total y «Guardar», y `tumes_320_dark.png` (el total «No alcanza por ₡50,000» a 320 de noche, en un renglón, con el monto dentro de la tarjeta).
- **H2 del revisor anterior (color sin «Listo»).** Por la interfaz (tocar el botón de color, elegir verde, cerrar tocando la sombra, volver a abrir) arranca marcado el color del borrador (dorado): el `bgCSel=null` del despachador (l. 3789) hace su trabajo. Solo llamando `shBgColor()` a mano desde la consola queda el viejo, que no es un camino de la persona.
- **Prueba independiente.** `SOLO=c11,c12 python v780test.py` contra `app/`: c11 PASA, c12 PASA, `fallan: []`, sin errores de consola. (Las otras 11 y las demás suites las corrió quien construyó; no las repetí.)
- **Consola.** Ningún `pageerror` ni `console.error` en ninguna de las páginas que abrí.

## Sospechas (no comprobadas)

- **Teclado que compone (IME).** En l. 2251, si el evento llega con `isComposing`, el campo no se corrige en ese momento (se evita romper la composición) pero `g.n` sí queda limpio; si la composición termina sin otro evento `input`, el campo podría mostrar un «<» que no se va a guardar. Es el mismo diseño de `v760fix.py` para los montos y no lo probé con un teclado real. Guardar siempre usa el borrador, así que lo guardado nunca lleva «<» ni «>» (y `bgSave` lo vuelve a rechazar de todos modos).
- **WebKit.** Todo lo de arriba es Chromium; no corrí WebKit ni la letra angosta (la prueba independiente sí se corrió con las dos letras según el LEEME). Nada de lo cambiado depende del motor.
- **iPhone.** El borde y el fondo del nombre, de noche, los tiene que ver Wilmer en el teléfono (SF Pro no está en el contenedor).

## Cómo llegué aquí

- Supuse que lo que importa es `git diff 7b4d4f8b HEAD -- app/` (los 11 commits de `proto/v780` después de la v7.80) y no el diff contra `f57a8929`, que mezcla lo que beta-prueba tiene aparte; lo explico arriba para que no asuste.
- Pesé más lo que pude medir en el navegador (totales, cursor, estilos, puertas) que la lectura del código; donde solo leí, lo digo.
- El hallazgo 1 lo saqué de leer 6n.7 a junto con 80-Q1; puede que Wilmer ya lo tenga claro y sea solo una línea del spec. Lo pongo como decisión, no como error de código.
- Sesgo posible: como las pruebas ya pasaban, pude buscar menos fuerte; para compensar probé los bordes de 4A (0, ±1, céntimos, pasarse de un grupo) y el pegado con un evento real.
- Dudas: no probé el teclado que compone ni WebKit; no corrí las 13 pruebas completas, solo c11 y c12 (las que cambian con 1A y 3A).
