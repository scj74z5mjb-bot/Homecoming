# Adversario, verificación 3 · F4 · Progreso B («corto a la vista») con «los dos que siguen»

- **Worktree:** `/home/user/Homecoming/.claude/worktrees/carril-1`, rama `proto/carril-1`.
- **Qué revisé:** HEAD `c64aaac`, que son los 7 commits del paso, los 3 de la ronda 1 y los 3 de la ronda 2 (`887d590`, `34c6233`, `c64aaac`), encima de `19ff832`.
- **No hice commits en el worktree ni toqué sus archivos.** Corrí todo sobre copias sacadas con `git archive`, en `scratchpad/adv3-f4b/`:
  - `head` (`c64aaac`)
  - `prev` (`55abaef`, la versión que revisé en la verificación 2)
  - `base` (`19ff832`)
- **Dónde está lo mío:** los scripts y las salidas, en `scratchpad/adv3-f4b/` (salidas de la suite en `out/`); las capturas, en esta carpeta como `adv3-*.png`.

## Veredicto

**No hay hallazgos que bloqueen.**

Lo que marqué en la verificación 2 quedó arreglado, y lo comprobé con mis propios recorridos:
- **N1, que bloqueaba:** las hojas largas ya no se abren a media altura.
- **M-N1:** «Madrugador» ya no se parte a media palabra.
- **M-N2:** la prueba de la puerta en las pantallas altas volvió a exigir lo que debe.
- **M-N3:** al volver de una hoja, la de antes queda donde estaba.

**Las pruebas nuevas detectan el defecto:** el achtest nuevo falla en `55abaef` y pasa en `c64aaac`.

**Busqué regresiones del cambio en `openSheet()`** (lo usan todas las hojas) y no encontré ninguna:
- las 8 hojas que se apilan;
- las 6 hojas que se vuelven a dibujar en su lugar;
- atrás y adelante del navegador;
- «Cambiar» al campo exacto;
- el historial que baja al pago marcado.

**Lo nuevo de esta ronda es menor:** una nota para la unión, una línea de spec y dos notas más.

**Además, un incidente mío fuera del paso: lo cuento abajo, primero, porque hay que limpiarlo en la rama principal.**

---

## 0. Incidente mío: cuatro archivos basura entraron a un commit de la rama principal

- **Qué pasó.** Lancé tres scripts en paralelo con `( … ) &`, y el `cd` quedó solo en el primero. Los otros dos corrieron desde `/home/user/Homecoming` y crearon ahí `scroll3.err`, `scroll3.out`, `scroll4.err` y `scroll4.out`. Los `.err` dicen «can't open file … scroll3.py»; los `.out` están vacíos.
- **El commit.** Segundos después, otro agente hizo commit en la rama principal (`claude/dreamy-faraday-wt46rh`): el `1d41170`, «Arreglo: el lector dice qué pestaña y qué opción quedaron elegidas», a las 13:02:41. Ese commit se llevó los cuatro archivos a la raíz del repo.
- **Lo que ya hice.**
  - Borré mis copias.
  - Al ver que estaban versionados, los devolví con `git checkout --` al contenido de ese commit, para no dejar la copia de trabajo del otro agente con cambios.
  - No hice ningún commit ni otro cambio en la rama principal.
- **Lo que falta.** Quien maneje la rama principal tiene que hacer `git rm scroll3.err scroll3.out scroll4.err scroll4.out` y un commit propio. No lo hice yo porque esta tarea me prohíbe tocar `/home/user/Homecoming`.
- **Evidencia:** `git show --stat 1d41170` y `git ls-files | grep '^scroll[34]\.'`, ambos en `/home/user/Homecoming`.
- **De ahí en adelante** usé rutas absolutas en cada comando.

**Un segundo choque, también mío.**
- **Qué pasó.** Corrí el `syncfix.py` de la copia `head` entre las 13:16:27 y las 13:18:46. Usa puertos fijos (8840 + n para la bóveda, 8890 y 8891 para los archivos), que comparte con cualquier otro agente que corra `syncfix` a la vez.
- **El choque.** Mi corrida no pudo levantar la bóveda en 8851 ni en 8852, porque otro proceso ya los usaba. Para esos dos casos, mis teléfonos de prueba hablaron con la bóveda de ese otro proceso.
- **Lo que hice.** Detuve mi corrida al verlo. Después la repetí en otra copia (`syncfix_p.py`, solo en mi carpeta) con `PUERTO=28840`, que estaban libres.
- **Lo que hay que revisar.** Si otro agente vio fallas raras en `syncfix` o `synctest` en esos minutos, conviene repetirlas antes de culpar al código.
- **Sugerencia aparte.** Que `syncfix.py` tome el puerto de una variable de entorno, para que corridas en paralelo no se pisen.

---

## 1. Lo que marqué en la verificación 2, ¿quedó arreglado?

| # | Hallazgo de la verificación 2 | Estado | Evidencia (mía, en `c64aaac`) |
|---|---|---|---|
| **N1** (bloqueaba) | «Tu álbum ›» y «Ver los 18 pagos ›» abrían a media altura después de pasar por Ajustes o por el álbum | **Arreglado** (`887d590`) | Detalle debajo de la tabla |
| M-N1 | «Madrugad / or» a 320 y 340 | **Arreglado** (`c64aaac`), con un guion suave en `I18N.es.ach_s_early`. Queda «Madru- / gador» a 320 y 340, y «Madrugador» entero a 360 o más | Detalle debajo de la tabla |
| M-N2 | `tocable_al_abrir_ok` no exigía la puerta a 390 × 844 y 430 × 932 | **Arreglado** (`34c6233`). Se agregó la condición y no se quitó nada | achtest: los 8 casos de esos tamaños, `ve` true |
| M-N3 | Al volver de una hoja, la de antes perdía su lugar | **Arreglado** (`887d590`) | `scroll3.out`: álbum 1500 → cajita → atrás **1500**; lista 600 → historial → atrás **600**. Con el botón atrás del navegador (`atras.py`), igual: 1500 y 500 |
| M-N4 | A 320, en la celebración, la tapa cruza la frase unos 0,3 s | Sin cambio. Queda para Wilmer, y lo acepto: cambiarlo es tocar la animación | — |
| M-N5 | «16 %» en el spec, «16%» en la app | Sin cambio (SUPUESTO R1-2), coherente con toda la app | — |
| M1, M2, M5–M9, M10 | Esperan a Wilmer o vienen de antes | Siguen igual, y el constructor las listó en su informe | — |

**N1, detalle.**
- **El recorrido de Wilmer** (`scroll2.out`): Ajustes, bajar con la rueda, «Tarjeta cara», Progreso, «Tu álbum ›», atrás, «Ver los 18 pagos ›».
  - A 320 × 568 y a 390 × 664, el álbum abre con `scrollTop` **0** y el título a la vista (top 89 y 98).
  - Los pagos abren en **0**, con «Tarjeta principal · 12 de septiembre» a la vista (top 121 y 131).
  - Errores [].
  - En la verificación 2 abrían en 1200/1070 y 1097/882.
- **Las hojas de antes** (`scroll4.out`):
  - `shTotal` pasa de 288 a 0, `shMonth` de 62 a 0 y `shUntil` de 64 a 0.
  - Ajustes, abierto otra vez, pasa de 86 a 0.
  - `shHist` sigue en 0.
- **Capturas:** `adv3-B1-*` y `adv3-hoja-{album,pays}-*`. Ahora abren con el título arriba.

**M-N1, detalle.**
- **La fila de tres** (`cortes3.py`): los 26 nombres, en español y en inglés, a 320, 340, 360, 375, 390 y 430. `out` [] en todos los anchos.
- **La cajita de cerca:** tampoco hay cortes, en los mismos anchos.
- **En el álbum** el nombre va en una fila ancha (`.ach-t strong`) y cabe.
- **Capturas:** `adv3-tira-madrugador-{320,340,430}-{dia,noche}.png`.

**Las pruebas nuevas detectan el defecto.** Corrí el `achtest.py` de `c64aaac` sobre la copia de `55abaef` (`out/achtest-nuevo-en-prev.*`). Falla con `['hoja_arriba_album_ok', 'hoja_arriba_pagos_ok', 'hoja_vuelve_ok', 'tira_cortes_ok']`:
- el álbum abre en y 129 y 86, sin el título a la vista;
- los pagos, en 1097 y 882;
- al volver de la cajita, el álbum queda en 0;
- al volver del historial, la lista queda en 644 y 348;
- la fila parte «Madrugad|or» y «Madrugado|r».

`hoja_redibujada_ok` da true en las dos versiones, como corresponde: verifica que no se rompa lo que ya funcionaba.

**Commits de la ronda 2.** Revisé los tres con `git show`. Cada uno trae solo lo que dice su mensaje. Los tres terminan con `Co-Authored-By: Claude Fable 5.1` y `Claude-Session`, sin otros identificadores de modelo.

---

## 2. Spec 6l (F4 · Progreso B), punto por punto, en HEAD `c64aaac`

| Pide el spec o la tarea | Estado |
|---|---|
| Tarrito | Está. 190 px; 104–108 px a menos de 360 px de ancho |
| Tres stickers: el último ganado y los dos que siguen | Está (`stkPick`). La ronda 2 no tocó `achNext`, `achAvance` ni `stkPick` |
| La regla: no ganados, por `prog`, sin sorpresas; si empatan, `ACH_GROUPS` y después el más chico | Está. La reimplementé desde el texto del spec (`regla.py`) y da lo mismo que la app en los 6 ejemplos y en una deuda sola. Por ejemplo, `base` [fund3, ontime2] y `tight` [ontime6, h173]. achtest: `siguen_a…f_ok` true |
| Con 0 ganados, los dos que siguen y «Tu primer sticker llega con tu primer pago» | Está. Persona nueva por la bienvenida, ES y EN: [plan, ess] y la frase (`probe2` → `nueva_*`) |
| Con todo ganado, los tres últimos | Está (`siguen_e`, `siguen_d`) |
| Los tres últimos pagos con la fecha en palabras | Está. Dice «12 de septiembre» y no «setiembre» (M6, espera a Wilmer). En inglés, «September 12» |
| «Ver los 18 pagos ›» abre la lista completa | Está, **y ahora abre arriba** (N1 arreglado) |
| «Cuánto del camino llevás › 16 %» | Está («10%», sin espacio: M-N5) |
| El sticker que cae se ve en la tarjeta de los tres | Está (achtest `drop_in_tira_ok`; stktest `drop_tira` [svg]) |
| El álbum detrás de «Tu álbum › 9 de 26» | Está, **y ahora abre arriba** |
| A 320 hay algo tocable al abrir | Está. En los 6 ejemplos, ES y EN, en una deuda sola y en una persona nueva, lo primero tocable es «¿Cómo funciona…?» y «Cuánto del camino llevás» |
| Puerta única: 17 px, azul, flecha, 44 px | Está. La ronda 2 no tocó CSS |
| La función y los 5 casos en achtest | Están, con assert |

---

## 3. Pruebas que corrí

Corrí todo con Chromium 1194, sobre la copia de `c64aaac`, y leí cada valor.

| Prueba | Resultado leído |
|---|---|
| `achtest.py` | Sale con 0 y el assert pasa. Las 22 claves `*_ok` booleanas dan true (`en_ok` es texto: «Getting started»), incluidas `hoja_arriba_album_ok`, `hoja_arriba_pagos_ok`, `hoja_redibujada_ok`, `hoja_vuelve_ok` y `tira_cortes_ok`. Hay 21 false y todos se esperan: `date_html_escaped.img`, y `tocable_al_abrir.*.ve` en los 20 tamaños de 360–430 × 640–740 (la puerta queda bajo la barra con el tarrito de 190, igual que en la base). A 320 × 568, 390 × 844 y 430 × 932, `ve` da true en los 12 casos. `hojas_al_abrir` da, a 320 y a 390: Ajustes abajo (2334 y 2016) y redibujada igual; el título del álbum con y 0 y a la vista; el álbum en 2000, redibujado 2000 y vuelto de la cajita 2000; los pagos con y 0 y a la vista; y la lista en 600, vuelta del historial 600. `tira_cortes` da `out` [] a 320, 340 y 360. `layout` []. Errores [] en rm, 390, 360, 320 y siguen |
| `stktest.py` | Sale con 0 y el assert pasa. Todos los booleanos dan true; no hay ningún false. `drop_tira` [svg], `drop` [svg, img, img]. Errores [] |
| `invariantes.py` | Sale con 0. i1–i6 e i8 true, `i6_leaks` []. i18n **802 = 802**, `ok` true. Deshacer 6 → 5 con saldo 9,200,000. Confirmación {open True, still 3}. Recorrido sin `hidden`. Errores [] |
| `v725test.py` | Sale con 0: 100 true, 0 false. `hours` {floor 132, payHours 132, hoy 132, jar 132, rows 132}. Errores [] |
| `v729test.py` | Sale con 1: 87 true y 1 false, **`tour_never_covers`**. Con `tour2.py`, la lista de fallas es **idéntica** en `19ff832` y en `c64aaac`: a 320, el paso 3 de Hoy (`#untilCard`, 13 px) y el paso 1 de Tu plata (`#moneyCard .big`, 15 px). Ningún paso de Progreso falla. Viene de antes del paso |
| `botonestest.py` (Progreso a 320) | Sale con 0. `fuera` [] y `cortado` [] en las 4 pestañas y las 18 hojas (`shAlbum`, `shPays` y `shWay` incluidas), a 320/360/390, de día y de noche. En `columnas` solo sale lo de antes: idioma y tema en Ajustes, y «Bola de nieve»/«Avalancha» en Deudas a 390, que es del carril 2. Errores [] |
| Extra: el achtest de `c64aaac` sobre `55abaef` | Falla en las 4 claves nuevas, como se espera (sección 1) |
| Extra: `syncfix.py` y `journey.py` | Ver la sección 3b |

Lo estático:
- `(?<` aparece 0 veces.
- La ronda 2 no trae CSS nuevo: no hay `font-size` ni `font:` nuevos. En todo el paso, el único `font:` nuevo usa `--t-rotulo`.
- La paridad de I18N sigue en 802 = 802. La ronda 2 no agregó ni quitó claves; solo cambió el valor de `ach_s_early` en español.
- El único `­` del archivo es el de `ach_s_early`.
- Ninguna herramienta ni prueba lee los nombres `ach_` para compararlos: busqué en `herramientas/*.py` y `pruebas/*.py`.
- **Pruebas debilitadas:** comparé `git diff 55abaef..c64aaac -- pruebas/`. Solo cambia `achtest.py`, con agregados y una condición más en `tocable_al_abrir_ok`. No se quitó ningún assert ni caso.

## 3b. Pruebas extra por el cambio en `openSheet()`

| Prueba | Resultado leído |
|---|---|
| `syncfix.py` (copia con `PUERTO=28840`, ver la sección 0) | Sale con 0: 80 true, 0 false, `errores` []. Pasan los 16 casos, incluido `syn06_hojas_abiertas`, el de hojas abiertas mientras llega lo del otro teléfono, y los dos del service worker |
| `journey.py` | Sale con 0: 14 true, 0 false. `toggle_failures` [], `errors` [] |

El constructor ya había corrido `v727test`, `hoytest`, `seguridadtest`, `campostest`, `synctest` y `margenestest` sobre `c64aaac`. No los repetí.

---

## 4. Intenté romperlo, ronda 3

Los scripts están en `scratchpad/adv3-f4b/`.

- **Hojas apiladas, una por una** (`pila.py`, 390 × 664). Abrí cada hoja con `k` (`shMonth`, `shUntil`, `shTotal`, `shWay`, `shPays`, `shHist('d1')`, `shAlbum` y `shYearlyView`), la bajé al 60 %, toqué cada botón visible que abre otra hoja y volví con `closeSheet()`.
  - **Lo nuevo abre arriba:** «Ya pagué», «Lo básico», «Cuánto pago al mes», «Deuda», «Gasto del año», la cajita de cerca y el historial desde «Lo que debés».
  - **Hay dos excepciones, y son a propósito:**
    - «Cambiar» → Ajustes (`fo`) baja al campo, que queda a la vista (`focusVe` true).
    - El historial abierto desde «Ver los N pagos» baja al pago marcado (y 214 a 390; 544 y 432 en `atras.py`). Es la conducta de 6e8/v7.29 (`shHist` con `pid`) y no la cambió este paso; a 320 deja el título fuera de la vista, como antes.
  - **Al volver, la hoja de abajo queda donde estaba, en todos los casos:** `shUntil` 38, `shTotal` 83, `shHist` 96 y el álbum 1364.
  - Errores [].
- **Hojas que se vuelven a dibujar en su lugar** (`redraw.py`, 320 × 568, `55abaef` contra `c64aaac`). Probé Ajustes (idioma, tema, moneda), el tipo de deuda, las pestañas de ¿Y si…? y «se repite» del gasto del año.
  - **Dan lo mismo en las dos versiones.** La regla del título (SUPUESTO R2-1) no cambió nada de lo que ya funcionaba.
  - **El único caso que cambia el título al redibujar es el idioma** («Ajustes» → «Settings»). Sube arriba, pero ese botón está en la primera pantalla (y 0 antes y después).
  - La moneda baja de 538 a 129 en las dos versiones: viene de antes.
- **Atrás y adelante del navegador** (`atras.py`, 320 × 568 y 390 × 664, con toque):
  - álbum → cajita → atrás: el álbum en 1500;
  - atrás otra vez: la hoja se cierra;
  - pagos → historial → atrás: la lista en 500;
  - adelante: no reabre el historial, como antes;
  - el último atrás va a Hoy, como dice 6e7.
  - Errores [].
- **Los 6 ejemplos cargados desde Ajustes**, a 320 × 568 de noche, ES y EN (`probe2.py`):
  - **Sin errores, sin desborde y nada fuera de pantalla** (`docW` 320, `offscreen` [], `clip` []). Tampoco hay letra bajo 14 px en Progreso ni en sus 3 hojas.
  - **Los números cuadran:**
    - En los 6, lo que debés en Deudas (`totalDebt`) es igual a lo inicial menos lo pagado, como dice la hoja del camino. Por ejemplo, `cards`: 9,750,000 − 954,700 = 8,795,300.
    - La suma de horas de la hoja de pagos es igual al tarrito: 58, 137, 159, 168, 112 y 149.
    - «Ver los N» es igual al número de pagos, a las filas de la hoja y a «Pagos anotados».
    - El «N de 26» de la puerta es el mismo que el del álbum.
    - «Faltan N h» es la meta menos las horas, igual a la cajita («137 de 173 h» y «Faltan 36 h»).
  - **El tarrito mide 190 px desde 360 de ancho** (14 tamaños), y menos solo debajo.
- **Una sola deuda, sin gastos básicos, con un nombre de 113 letras con HTML** (`<img src=x onerror=…><b class=inj>…`), ES y EN, a 320 y a 430 de noche (`una.py`):
  - **El HTML no corre:** 0 `img` inyectadas en Progreso, en Hoy y en la hoja de pagos, y ningún diálogo. El nombre sale como texto (`adv3-una-deuda-es-320-noche-pagos.png`).
  - **Los números cuadran:**
    - el tarrito, 58 h; la suma de horas de los pagos, 58; Hoy, «Horas a casa 58 h»;
    - lo que debés, ₡1,850,000, en Hoy y en la cuenta;
    - el camino, 21 %: 490,000 de 2,340,000.
  - **Nada desborda;** lo primero tocable es la puerta del camino.
  - Errores [].
- **Deshacer el último pago desde Progreso** (`deshacer.py`, «Tarjeta cara», 320 de noche).
  - **Antes:** 137 h, «Ver los 18 pagos», 10 %.
  - **Después:**
    - 125 h, «Ver los 17 pagos», 9 %;
    - las tres filas corren («8 de septiembre», «27 de agosto», «22 de agosto»);
    - la suma de horas, 125, es igual al tarrito;
    - el álbum sigue en 9 de 26, y los stickers no se pierden (§6h);
    - el aviso dice «Último pago deshecho.» y la hoja tiene 17 filas.
  - Errores [].
- **120 pagos de ₡12,345,679 con un nombre de 64 letras**, en inglés, a 320: «See all 120 payments», 120 filas en la hoja y el tarrito en 564,933 h. Nada se corta (`clip` []) y no hay errores.

---

## 5. Hallazgos nuevos

### BLOQUEA

Ninguno.

### MENOR

- **M3-1 · Nota para la unión: `openSheet()` y `closeSheet()` se reescribieron en tres lugares.**
  - **Qué pasa.** Estas dos líneas cambiaron en tres ramas a la vez. El conflicto en la unión es seguro y hay que resolverlo a mano.
    - **Rama principal, v7.51** (`fa196e8`, `f31bfc5`):
      - `inert` en lo de atrás;
      - `aria-labelledby` con el primer `h3`;
      - el foco que vuelve a quien abrió la hoja.
    - **Carril 2** (`81002a8`, «Hojas: al abrir una hoja desde el fondo de otra, el contenido empieza arriba»): arregló el mismo defecto que N1 de otra forma. Pone `if(!fo)$('sheet').scrollTop=0;` en **toda** hoja sin `fo`, y además agrega `cueSoon(30)`.
    - **Carril 1**, este paso: la regla de «la misma hoja» y el lugar al volver.
  - **Si en la unión gana la línea del carril 2 tal cual**, Ajustes vuelve arriba cada vez que se redibuja (tema, moneda, apagar el respaldo), y achtest falla en `hoja_redibujada_ok`. Lo que hay que hacer es combinar las tres:
    - el `cueSoon(30)` del carril 2;
    - lo de accesibilidad de v7.51;
    - la regla del carril 1.

    El regreso a la hoja de abajo sigue funcionando con cualquiera de las dos versiones, porque `closeSheet()` del carril 1 fija `r.y` después de `r.f()`.
  - **Qué hay que conservar del carril 1:**
    - en `openSheet()`: `SHCUR.y=sh.scrollTop` antes de `SH.push`, el cálculo de `redraw` y el `sh.scrollTop=0`;
    - en `closeSheet()`: `if(SHCUR){$('sheet').scrollTop=r.y||0;return;}`.
  - **Lo que va a avisar si se pierde.** achtest falla en `hoja_*` si cualquiera de esas partes se cae.
  - **No veo incompatibilidad de fondo:**
    - v7.51 enfoca la hoja con `preventScroll:true`, así que no la mueve;
    - si le pone `id` al `h3`, su texto no cambia, y la regla del título (R2-1) lo sigue reconociendo.
  - **Lo que no comprobé:** no hice la unión ni la probé.
- **M3-2 · El spec no dice cómo abren y vuelven las hojas.**
  - **Qué pasa.** Que una hoja nueva abra arriba y que al volver la de abajo quede donde la dejaste es un cambio de conducta, aunque arregla un defecto. La regla 1 de CLAUDE.md pide que el spec lo diga.
  - **Arreglo.** Una línea en 6e8 («una hoja abierta desde otra vuelve a ella») o en las notas de 6l, en la unión: «… y vuelve en el mismo lugar; toda hoja nueva abre arriba».
  - **Por qué es menor.** No cambia nada que Wilmer haya aprobado: devuelve lo que una persona espera.
- **M3-3 · El nombre del logro lleva un carácter invisible.**
  - **Qué pasa.** El guion suave de «Madru­gador» también va dentro del `aria-label` de la cajita y del aviso «Logro nuevo: …». No se ve: VoiceOver y Chromium lo ignoran.
  - **El riesgo.** Una búsqueda futura de «Madrugador» en el texto de la pantalla no lo va a encontrar tal cual; el constructor ya lo anotó.
  - **Por qué es menor.** No hay nada que hacer ahora; lo dejo escrito para quien escriba pruebas.
- **M3-4 · (Visto, no es del paso.)** El historial de una deuda, abierto desde «Ver los N pagos», baja al pago que tocaste y deja el título fuera de la vista a 320. Es la conducta de v7.29 y este paso no la cambió. Lo anoto porque ahora se llega ahí desde Progreso.

Lo de las verificaciones 1 y 2 que espera a Wilmer (M1, M2, M5–M9, M10, M-N4 y M-N5) sigue igual.

---

## 6. Capturas

Todas están en esta carpeta, con device_scale_factor 2 y reloj fijo el 20/9/2026. Los ejemplos se cargaron desde Ajustes, como lo hace Wilmer.

- **Progreso:**
  - «Tarjeta cara»: `adv3-cards-{430,320}-{dia,noche}-{abrir,todo}.png`
  - El de siempre: `adv3-base-{430,320}-{dia,noche}-{abrir,todo}.png`
- **Hojas, abiertas arriba después de pasar por Ajustes:** `adv3-hoja-{album,pays,way}-{430,320}-{dia,noche}.png`
- **N1, el recorrido de la verificación 2, ahora con el título a la vista:** `adv3-B1-album-tras-ajustes-{320,390}-noche.png` y `adv3-B1-pagos-tras-album-{320,390}-noche.png`
- **M-N1:**
  - `adv3-tira-madrugador-{320,340,430}-{dia,noche}.png`: «Madru- / gador» a 320 y 340, entero a 430.
  - `adv3-zoom-s_early-{320,340}-noche.png`
- **Una deuda con HTML en el nombre:** `adv3-una-deuda-{es,en}-{320,430}-noche-{abrir,pagos}.png`
- **Deshacer:** `adv3-deshacer-320-noche.png`
- **Otros ejemplos a 320 de noche:**
  - `adv3-small-{es,en}-*`, `adv3-split-en-*`, `adv3-house-es-*`, `adv3-tight-es-*`, `adv3-muchos-en-*` y `adv3-nueva-{es,en}-*`
  - `adv3-tarrito-{430x740,390x664}-safari.png`
  - `adv3-jardemo-*`

**Las miré:**
- A 430, el tarrito grande queda entero, con la puerta del camino en la primera pantalla.
- A 320, la puerta del camino se ve al abrir, de día y de noche.
- La fila de tres no se sale.
- Las hojas abren con su título.
- La hoja del camino dice lo mismo que la puerta («10%»).

## 7. Skills (regla 11)

Revisé la lista y ninguno aplica a esta revisión, que es un informe .md que pidió el flujo:
- `code-review` y `simplify` los corre la unión (spec 6l E).
- `dataviz` no aplica: no hay gráfico.
- `artifact-design`, `docs` y los de Office no aplican: no hay página ni documento para compartir.

## Cómo llegué aquí

- **Supuse** que «Try again» pedía la verificación 3 completa. Por eso volví a correr todo sobre una copia nueva de `c64aaac`, en vez de usar las salidas del constructor (`r2/final/`).
- **Pesé más tres cosas:**
  - Probar que las pruebas nuevas detectan el defecto: las corrí sobre la versión anterior.
  - Buscar regresiones en `openSheet()`, que usan las 26 llamadas a hojas: apilar, redibujar, atrás del navegador, `fo` y el historial marcado.
  - Repetir mis recorridos de la verificación 2 tal cual, para comparar número con número.
- **Dudas:**
  - No probé en un iPhone real. Que `scrollTop` se fije en una hoja con `visibility:hidden` y `transform` es estándar, y en Chromium funciona.
  - No probé la unión con v7.51 (M3-1).
- **Sesgos:**
  - Soy el mismo modelo que escribió el paso y las dos verificaciones anteriores. Puedo tender a dar por bueno lo que yo mismo pedí arreglar.
  - Para compensar, medí cada arreglo contra `55abaef` en vez de leer solo el código.
- **Error mío:** el incidente de la sección 0. Mezclé un `cd` con trabajos en paralelo y ensucié la rama principal a través del commit de otro agente. Lo cuento para que se limpie, y desde ahí usé rutas absolutas.
