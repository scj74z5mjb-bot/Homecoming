# P007 · El color de cada deuda en sus barritas

**Hoy:** las barritas de los grupos llevan su color; las de las deudas son azules. El anillo y Tu lista colorean por saldo: si el orden cambia, el color cambia (fotos HOY).
- **D (recomendada):** «Color ›» en la hoja de la deuda abre la hoja de colores de los grupos, sin emoji (D1–D5).
- **H:** D con los 6 colores del anillo. El anillo conserva sus colores; peor para daltónicos (H1).
- **E:** los 5 colores dentro de «Cambiar» (E1).
- **G:** el color de hoy queda fijo; nadie escoge (G1).

El color va en la barrita, el anillo y Tu lista, también en compras a cuotas. Desde la 6.ª deuda (7.ª en H) se repiten; con 7 o más, el anillo pone en gris las pequeñas.

**Contraste contra el riel:** el azul de hoy pasa. Con el riel de hoy, de los colores nuevos de día pasa solo Verde (fallan 4 de 5) y de noche ninguno (Violeta 1,75: D6, D7). Riel del color del fondo, con borde, sin tocar tokens (D8): pasan los 5 de D y E; en H fallan 2 de día. Wil decide.

**Por qué D:** hoja y nombres que ya existen; con el riel nuevo pasa.

**Texto nuevo, Wil decide:** «Color», «Color de {deuda}», «Va en su barrita, en el anillo y en Tu lista.»; con H, «Azul», «Naranja», «Morado».

Supuse que es para todos, no solo PRO. Maquetas; no probadas en iPhone.

---

## Detalle para App

**Lo que hay hoy (worktree `/tmp/claude-0/wt007`, f7e07f34, v7.111):**
- Barritas por deuda: solo `.dcar-bar` del carrusel (`debtsBlock()`, ~línea 2340; CSS ~824–825, `background:var(--cta)`). No hay barritas en la vista en lista (`row()`), en las compras a cuotas (`cuoRow`, `shCuotas`), en «Cuánto va a cada deuda este mes» (`#splitCard`, ~2331) ni en «Tu lista».
- Color por deuda: `ringColor(d)` (~2710), que ordena por saldo y da `--ring-1…5`; con más de 6 deudas, `--line`. También lo usan `shTotal()` (~2370 los pedazos y ~2391 los puntitos, con la misma cuenta escrita aparte) y `tlCardHTML()` (`--c` del círculo y del fondo `color-mix` de `.tl-next`). No se guarda nada en `S.debts`. El spec ya lo dice en la línea 3956: «Un color fijo por deuda es una decisión aparte de Wilmer (P007)».
- Barras que no son de una deuda, que se quedan: `#bgCard .bar.bg-big` (`--cta`, «la principal superior» del PRO), `wbar` de Progreso (verde), `mxBar(…,'var(--cta)')` de «Pagos de este mes» (`shMonth`, ~2274) y `mx-split` de `mxPaySum` (`--accent` / `--apricot`, una leyenda de dos significados).
- Grupos: `bgB()`, `bgCaj()`, `shBgGroup()` y `shBgList()` ya usan `var(--g-${c})`. No falta nada para P007.

**D, en código (después del spec; propongo la sección 6bl):**
- Dato: `d.c` opcional, uno de `BG_C`. `debtC(d)` devuelve `d.c` si vale; si no, el primero de `BG_C` que no usa otra deuda anterior en `S.debts`, o `BG_C[i % 5]`. Hay que guardarlo al crear la deuda (`shDebt` nuevo, Armá tu plan, la bienvenida, `loadDemo`) y al cargar, para las que no tienen. Si se calcula cada vez, quitar una deuda cambia el color de las siguientes. Desde la 6.ª deuda, dos deudas comparten color (los grupos son 5 y de fábrica nunca repiten: no es lo mismo). Con 7 o más, el anillo junta las más pequeñas en «Otras N», en gris (`--line`), aunque en Tu lista y en sus barritas lleven su color. Si Wil lo prefiere, otra salida es usar gris desde la 6.ª en todas partes.
- `ringColor(d)` → `var(--g-${debtC(d)})`. `shTotal()` usa `ringColor` en vez de `'var(--ring-'+(i+1)+')'`. «Otras N» (más de 6) sigue en `--line`. Los tokens `--ring-*` quedan sin uso; no se borran sin aprobación.
- Carrusel: `<span class="dcar-bar" style="--c:var(--g-${debtC(d)})">` y `.dcar-bar i{background:var(--c,var(--cta))}`.
- Hoja: `shDebtColor(id)`, copia de `shBgColor` sin `bg-el`, `bg-ef` ni `bg-pk`. Las marcas usan `bg_in` con los nombres de las otras deudas vivas, pasados por `esc()` (regla 6), y `fitCu`. Muestra: la tarjeta del carrusel. Fila nueva en `#dvRows` de `shHist`, en toda deuda con saldo, también en las compras a cuotas: no tienen barrita, pero `shTotal` y `ringColor` las pintan en el anillo y en Tu lista, y salen como «en {compra}» en la hoja de las otras. Acciones nuevas: `dc-color`, `dc-c`, `dc-c-ok`. Con «Listo», `save()` + `render(true)`, y vuelve a la hoja de la deuda (como la hoja de un grupo vuelve a «Cuánto va a cada grupo»).
- Respaldo y archivo: `okD` (en `okShared`, ~4077) hoy deja pasar cualquier clave. Hay que agregar `(d.c===undefined||BG_C.includes(d.c))`, porque `c` va dentro de un `style`. `okFile` ya llama a `okShared`, así que con eso quedan los dos. Una versión vieja que reciba `d.c` no se desconecta (no mira claves de más), y `debtSave` edita en el lugar, así que `c` sobrevive a un «Cambiar» hecho en un teléfono viejo. Hay que ver `merge3` con dos teléfonos que asignan el color de fábrica a la vez: como sale del orden de `S.debts`, debería dar lo mismo en los dos (no comprobado).
- `app/sw.js`: subir `homecoming-v7.N`.

**H (D con los 6 colores del anillo), en código:** lo mismo que D, pero `d.c` es `1`…`6` y el color es `var(--ring-${c})`. De fábrica, el color que la deuda tiene hoy en el anillo, guardado. Lo que no cambia es la paleta, no cómo se ve el anillo: hoy el azul es siempre la deuda más grande; con H, cuando dos deudas cambian de lugar por saldo, cada una se queda con su color y el anillo ya no se ve como hoy. Hoja con 2 filas de 3 (H1). En 6 columnas, «en Préstamo Popular» se corta a «en…» a 440 px. A 320 px no está medido. Nombres nuevos: `c_azul` Azul / Blue (ring-1), `c_naranja` Naranja / Orange (ring-2), `c_morado` Morado / Purple (ring-4); ring-3, ring-5 y ring-6 podrían usar Verde, Dorado y Rosado, pero nombrarían tonos distintos de los de los grupos con el mismo nombre: con el PRO prendido, «Verde» serían dos verdes. Habría que darles otros nombres (más texto nuevo) o aceptarlo. Se repite desde la 7.ª deuda. Contra el riel nuevo, de día no pasan ring-2 (2,95) ni ring-5 (2,90).

**E y G:** E es el mismo dato y la misma paleta que D, pero los 5 círculos van dentro de `shDebt` (debajo de «Nombre», también al agregar una deuda y en las compras a cuotas). G guarda el color de hoy en el anillo (`--ring-*`) y no tiene hoja: la barrita lo toma. G no responde al pedido («con el color que elige la persona»); queda como la opción de no escoger.

**El riel (D8; cambio visible, decide Wil):** `.dcar-bar{background:var(--ink);box-shadow:inset 0 0 0 1px var(--hair)}`. Se usan dos tokens que ya existen en un lugar nuevo, sin cambiar ningún token. El relleno tapa el borde. **Pasa a medias:** la barra mide 4 px; con 1 px de borde arriba y 1 abajo, solo quedan 2 px de `--ink`. Donde termina el relleno, toca `--ink` en esos 2 px y `--hair` en los otros 2, y contra `--hair` los números son los de hoy (Violeta de noche, 1,75). Los 3:1 de la tabla valen para la mitad del borde del relleno. El riel `--ink` contra la tarjeta da 1,03 de día y 1,13 de noche: lo dibuja el borde `--hair` (1,5:1 contra la tarjeta, como el riel de hoy). Si se quiere que pase entero: barra más alta, o borde por fuera (`outline`); las dos cosas se ven distinto y deciden Wil o Diseño. El riel de los grupos (`.bg-b`, 8 px) tiene el mismo problema: se puede usar la misma regla, pero eso cambia los grupos y Wil no lo pidió.

**Claves I18N nuevas (texto nuevo, Wil decide):**
| clave | ES | EN |
|---|---|---|
| `dv_color` | Color | Color |
| `dc_color_t` | Color de {debt} | {debt} color |
| `dc_color_b` | Va en su barrita, en el anillo y en Tu lista. | It goes on its bar, in the ring and in Your list. |

Se reusan `c_dorado`…`c_violeta`, `bg_in` y `tour_done`. «Tu lista» / «Your list» son `tl_t`. Con E, solo `dv_color` (de rótulo). Con G, ninguna.

**Pruebas a escribir (otro agente, desde el spec; cada una tiene que fallar con la v7.111):**
1. Carrusel: el `background-color` calculado de `.dcar-card[data-id=X] .dcar-bar i` es el hex de `--g-{c}` de esa deuda, de día y de noche. Hoy da `--cta`.
2. Lo que no cambia: `#bgCard .bg-big i` sigue en `--cta`, `wbar` en verde, la barra de `shMonth` en `--cta` y `mx-split` en `--accent`/`--apricot`.
3. Colores fijos: anotar pagos hasta que dos deudas cambien de lugar por saldo. El color de cada deuda en el anillo, en sus puntitos, en Tu lista y en su barrita no cambia. Hoy cambia.
4. De fábrica: tres deudas nuevas dan Dorado, Verde y Celeste. Quitar la primera no cambia el color de las otras dos. La sexta repite.
5. Hoja: elegir Rosado → Listo → recargar → sigue Rosado. «en {deuda}» nombra a las otras. Una deuda llamada `<b>x</b>` sale escapada. A 320, 360 y 390 nada se sale, con las dos letras (`FONTCONFIG_FILE=letra-angosta.conf`).
6. Lo que llega: un `d.c` raro (`'x;background:url(y)'`, `'__proto__'`, `5`) no se conecta ni se aplica (`seguridadtest`). Un `d.c` válido viaja entre dos teléfonos (`synctest`).
7. Paridad ES/EN (`invariantes.py`). `botonestest` y `margenestest` con la fila nueva.
8. Compras a cuotas: su hoja tiene «Color ›», y el color elegido sale en el anillo y en Tu lista.
9. Riel (si Wil aprueba D8): con cada uno de los 5 colores, el contraste calculado entre el relleno y el riel es de 3:1 o más, de día y de noche. Hoy falla con todos de noche.

**Contraste (`contraste.py`, lee los hex de `index.html`; WCAG 2.x, 1.4.11 pide 3:1; ✗ = falla).** La barrita es `aria-hidden` y el porcentaje va en texto, así que WCAG no la exige. Pero una barra de 4 px a 1,75:1 se ve poco.

| | Día, riel de hoy | Noche, riel de hoy | Día, riel D8 (`--ink`) | Noche, riel D8 |
|---|---|---|---|---|
| Hoy, `--cta` | 4,69 | 5,13 | — | — |
| Dorado | 2,55 ✗ | 2,43 ✗ | 3,56 | 4,32 |
| Verde | 3,36 | 1,96 ✗ | 4,67 | 3,48 |
| Celeste | 2,19 ✗ | 2,52 ✗ | 3,05 | 4,47 |
| Rosado | 2,39 ✗ | 2,58 ✗ | 3,32 | 4,58 |
| Violeta | 2,68 ✗ | 1,75 ✗ | 3,73 | 3,11 |
| ring-1…6 (G, H) | 4,69 / 2,12 ✗ / 2,26 ✗ / 3,39 / 2,08 ✗ / 2,65 ✗ | 2,01 ✗ / 2,45 ✗ / 2,41 ✗ / 2,05 ✗ / 2,69 ✗ / 2,24 ✗ | 6,54 / 2,95 ✗ / 3,14 / 4,72 / 2,90 ✗ / 3,69 | 3,57 / 4,35 / 4,28 / 3,64 / 4,78 / 3,97 |

**Daltonismo** (Machado 2009, severidad 1, ΔE76 del par más parecido): los grupos dan 13,7 como mínimo (tritan de noche, Verde/Celeste); el anillo de hoy da 8,3 (deutan, ring-3/ring-6). Ojo: Diseño (28 oct) midió con el validador del skill `dataviz` y le dio Dorado/Verde ΔE 7,0. Es otro método, y ese validador no está en el contenedor para repetirlo. No es una medida cerrada. Con las dos cuentas, los grupos quedan iguales o mejor que el anillo. Contraste entre pedazos vecinos del anillo: no medido.

**Archivos (esta carpeta):**
- `fotos.py`: las fotos, 440×956 a 2×, día y noche. HOY es la app real. D, E, G y H son maquetas: se cambian estilos y HTML en la página abierta. Uso: `WT=/tmp/claude-0/wt007 CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python3 fotos.py <salida>` (`SOLO=D1-deudas` saca una sola). Sin errores de consola en las 34. Las letras grandes van a 76 px del borde de arriba, para no tapar el engranaje de Ajustes.
- `contraste.py`: los números de contraste (riel de hoy y riel D8) y de daltonismo de arriba.
- Letras: D, E, G y H; no hay A, B, C ni F (las letras las puso App para no repetir las de otras tandas).

**Revisión:** la primera versión la revisó Fable (`/mnt/project-files/revision/p007-revisor-2026-11-07.md`); esta versión arregla sus hallazgos 1 a 10 y no volvió a pasar por revisión. Sin commits ni push.
