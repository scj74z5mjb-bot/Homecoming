# Las horas de trabajo, última pregunta de la bienvenida: tres opciones

Estado: **propuesto, espera decisión de Wilmer.** No se tocó el repo, ni git, ni los worktrees. Lo de «Qué dice el código hoy» está leído en `app/index.html` del worktree `l-cambiar` (@ 1ab6204, v7.56), con número de línea. La pantalla nueva sí se corrió, pero en una **maqueta** (copia de la app con un parche, fuera del repo) en Chromium y, solo para B, en el WebKit del contenedor. **No se comprobó en iPhone, ni en el visor de claude.ai, ni con personas** (sección 9).

Pedido de Wilmer (6 oct): preguntar las horas a **todos**, como **última** pregunta de la bienvenida, «de una forma cute o bonita». Ya decidido: el barbero gana por día y es su propio jefe (U5, `docs/investigacion/2026-10-06/beta5/spec-borrador.md`, línea 308).

Las tres siguen siendo distintas:

| | Cómo se contesta | Lo bueno | Lo flojo |
|---|---|---|---|
| **A · Una última, con calma** | Un campo, un botón, «No sé» | Lo más simple de construir; la ternura va en el dibujo y el texto | Lo más frío de contestar; el barbero multiplica solo |
| **B · Tocá la que más se parezca** | Tarjetas con la semana contada en días y horas, sin teclear | Lo más simple de contestar: la persona reconoce su semana | Más código y más pruebas a 320 px |
| **C · Número directo con atajos** | Un campo con cuatro atajos de número | Un solo campo, y un toque para quien no quiere escribir | La menos «cute»; tres maneras de contestar |

Las tres llevan el mismo dibujo arriba (el reloj de arena que ya está en la app) y el contador «Paso 4 de 4» (sección 2.9). Eso es aparte de A, B y C.

**Recomendada: B**, porque la persona reconoce su semana («6 días de 8 horas») en vez de sumar un total que nunca ha sumado, y el número exacto sigue a un toque en «Otro número».
Si B no convence en el iPhone o cuesta mucho, la segunda es C.

---

## 1. Qué dice el código hoy (leído en el código)

| Dato | Dónde |
|---|---|
| `onbFinish` guarda `hours:173` fijo | línea 1546 |
| La revelación calcula `onbData.sal/173` | línea 1542 |
| El aviso «por hora» y el de «pagás más de lo que te llega» se calculan en el paso 4 con 173, y el botón del paso 4 se llama «Ver mis horas» (`ob_see`) | línea 1545 y 1541 |
| Pasos: 0 bienvenida, 1 nombre, 2–4 plata, 5 revelación. El contador dice «Paso {n} de 3» con el 3 escrito en el código | línea 1539 |
| Al recargar, el paso se acota a lo ya respondido: con `sal>0` llega hasta 5 (la revelación) | línea 2808 |
| `Enter` en `#onbIn` o `#onbName` llama a `onbNext()` | línea 2691 |
| Cambiar de idioma conserva lo escrito en `#onbIn` y apaga `onbWarned` | línea 2700 |
| `S.hours` ya está en `SH_KEYS`, en `dataSig()` y `okShared`/`okFile` solo exigen número finito mayor que 0 | líneas 2573, 1365, 2603 |
| Ajustes pide «Horas que trabajás al mes» (`f_hours`) y guarda `num('sHrs')\|\|173` | líneas 858, 2553 |
| El error de los pasos de plata sale en `#onbErr` y **no** sacude el campo (la sacudida `input.shake` es de los topes de texto) | líneas 1545, 308 |
| Ya existe `hrs:"{n} h"` en los dos idiomas | líneas 829, 1228 |
| Plurales se hacen con dos claves (`cuo_end_one` / `cuo_end_many`), no con frases armadas | línea 886 |
| Hay cosas atadas a 40 h y 173 h: la regla de la avalancha («una semana de trabajo (40 horas)»), las metas `MS=[8,40,173,…]` («Una semana de trabajo», «Un mes de trabajo») y `tip11` («Así calcula esta app tus horas») | líneas 2253, 2277, 1523, 828, 762 |

Lo que **no** existe todavía: `onbData.days` ni `S.workDays`. Son de U5, que es un borrador sin construir. Todo lo que dependa de ellos se dice «si U5 está».

---

## 2. Común a las tres

### 2.1 Pasos y datos

- Pasos: 0 bienvenida · 1 nombre · 2–4 plata · **5 horas** · **6 revelación**.
- `onbData` suma `hw` (horas a la semana, 0 = sin responder) y `hwSup` (true si tocó «No sé»). B suma además `hwOther` (true si vino del campo «Otro número»).
- **Sin claves nuevas en `S`.** `hours` ya viaja, se firma y se valida. No hay que tocar `SH_KEYS`, `dataSig`, `okShared` ni `okFile`. **«Borrar todo» sí cambia:** el caso `reset` hoy reinicia `onbData` campo por campo (`debt`, `pay`, `sal`, `name`); tiene que reiniciar también `hw`, `hwSup`, `hwOther` y `onbWarnedH`. Si no, quien borra todo y vuelve a empezar encuentra la tarjeta o el número de antes, y recargar en el paso 5 salta a la revelación con las horas viejas (el mismo error del 5 oct: estado de sesión que sobrevive a «Borrar todo»; regla en ESTADO §7b, prueba `l30`).
- **No queda marca de «supuesto» después de la bienvenida.** La diferencia entre contestar 40 y tocar «No sé» solo vive en la revelación (la frase `ob_reveal_hint_h`). Guardarla pide una clave nueva en cuatro lugares; no la recomiendo (decisión D-H4).
- Recarga: `onbDraft` guarda `hw`, `hwSup` y `hwOther`. Al arrancar se aceptan solo números finitos de 1 a 112 y booleanos. El tope del paso queda así: con `sal>0`, 5 si `hw` es 0; 6 si `hw>0`. Sin ese cambio, recargar en el paso 5 saltaría a la revelación con 173.
- El campo de horas usa **el mismo id `onbIn`**. Así `Enter`, el cambio de idioma y el foco ya funcionan. Solo se agrega la rama que guarda `hw` en el borrador.
- «Atrás» desde la revelación vuelve al paso 5 **con lo contestado**. Si venía de «No sé», vuelve sin nada marcado (el campo vacío, ninguna tarjeta): la persona vuelve a contestar o vuelve a tocar «No sé».

### 2.2 Regla de cálculo (igual en las tres)

1. Lo escrito se lee con `num()` (acepta «40», «40 horas», «37,5»).
2. `h = Math.round(x)`; las mitades suben.
3. Válido: `1 ≤ h ≤ 112` (7 días de 16 horas; más es imposible). Fuera de rango o vacío: error en `#onbErr`, el foco al campo, no avanza.
4. `S.hours = Math.round(h × 52 ÷ 12)`. Con `h` entero nunca cae en .5.
5. «No sé»: `h = 40`, o sea **173**, igual que la app de hoy. Quien contesta 40 también guarda 173: nadie ve un cambio.
6. La revelación y el aviso «por hora» usan `salario ÷ S.hours`. `onbFinish` deja de escribir 173 fijo.

Comprobado con un cálculo aparte (no con la app):

| h por semana | horas al mes | Con ingreso ₡650,000 y deuda ₡1,000,000: la hora | La deuda en horas |
|---|---|---|---|
| 20 | 87 | ₡7,471 | 134 h |
| 40 | 173 | ₡3,757 | 266 h |
| 48 | 208 | ₡3,125 | 320 h |
| 54 | 234 | ₡2,778 | 360 h |
| 60 | 260 | ₡2,500 | 400 h |
| 112 | 485 | ₡1,340 | 746 h |

- Ida y vuelta con Ajustes en semana: `round(round(h×52÷12)×12÷52) = h` para **todos** los h de 1 a 112 (revisado uno por uno).
- **Quien trabaja más ve más horas de deuda** (60 h: 400 h en vez de 266 h). Es lo correcto para la idea del producto, pero puede asustar. La bajada de A y de B lo cuida; la revelación ya dice «Tu saldo es información».
- Barbero (U5, variante D): ₡25,000 por día × 6 días × 52 ÷ 12 = ₡650,000 al mes. Con 6 × 9 = 54 h ve **360 h**. Si toca «No sé» ve 266 h, un 26 % menos que lo real.

### 2.3 Los dos avisos (cada uno vive donde ya se tiene lo que necesita)

- **«Pagás más de lo que te llega»** compara dos respuestas de plata. Se queda en el paso 4, donde se puede arreglar. Cambia el botón del paso 4 a «Siguiente» (`ob_next`), así que cambia el texto.
- **«Por hora»** necesita las horas. Se mueve al paso 5 y usa las horas reales. Así el número del aviso es el de la revelación. Aplica al botón principal y a «No sé» (es un guardia contra un cero de menos en el ingreso, no contra las horas).
- Bandera aparte, `onbWarnedH`: se apaga cuando cambia la respuesta de horas o el ingreso, y con el cambio de idioma.

| Clave | Español | English | Cambio |
|---|---|---|---|
| `ob_warn_pay` | Pagás más de lo que te llega. Si está bien, tocá «Siguiente» otra vez. | You pay more than what reaches you. If it is right, tap “Next” again. | texto cambia (hoy dice «Ver mis horas») |
| `ob_warn_low` | Con lo que te llega, salen {hourly} por hora de trabajo. Si está bien, tocá otra vez el mismo botón. | With what reaches you, that comes to {hourly} per hour of work. If it is right, tap the same button again. | texto cambia; hoy dice «Eso da…», que en el paso de horas no se entiende. Dice «el mismo botón» porque el aviso sale con «Ver mis horas» y con «No sé», y quien tocó «No sé» tiene el campo vacío: «Ver mis horas» le daría el error de número |

### 2.4 Revelación y «No sé»

| Clave | Español | English |
|---|---|---|
| `ob_reveal_hint_h` (nueva; reemplaza a `ob_reveal_hint` **solo** si tocó «No sé») | Arrancamos con un solo total, una tasa de 20 % al año y 40 horas a la semana. En Deudas podés separar cada deuda con su tasa real, y en Ajustes, lo básico y tus horas. | We start with one total, a 20% yearly rate and 40 hours a week. In Debts you can split each debt with its real rate, and in Settings, your essentials and your hours. |

Es una frase completa que reemplaza a la otra, no una línea extra: sigue la regla F1 de 6l («donde la app usa algo que la persona no dio, lo dice»).

### 2.5 Ajustes

Para que la persona vea el mismo número que contestó (si contestó 48 y Ajustes dice 208, no entiende).

| Clave | Español | English |
|---|---|---|
| `f_hours_w` (reemplaza a `f_hours`) | Horas que trabajás a la semana | Hours you work a week |

- La fila y la hoja muestran `round(S.hours × 12 ÷ 52)`: 173 → 40, 208 → 48, 260 → 60.
- Guardar: `S.hours = round(round(h) × 52 ÷ 12)`. Vacío o 0 sigue dando 173, como hoy. Fuera de 1–112: no guarda y el campo se sacude (la sacudida de 6l N).
- **Si se abre y se guarda sin tocar, `S.hours` no cambia** (ya lo cubre `edited('sHrs')`). Importa para datos viejos: 170 se muestra como 39 y se queda en 170 si no lo tocan.
- Es opcional si Wilmer quiere dejar Ajustes para después, pero mientras tanto dos pantallas hablan en dos unidades (decisión D-H2).

### 2.6 Quien gana por día (barbero), válido para A, B y C

Se necesita U5 para saber sus días. Si U5 está y guardó `onbData.days` (1 a 7):

| Clave | Español | English |
|---|---|---|
| `ob_h_note_d1` | Dijiste 1 día. Sumá sus horas, también las de espera. | You said 1 day. Add up its hours, waiting hours too. |
| `ob_h_note_dn` | Dijiste {days} días. Sumá las horas de todos, también las de espera. | You said {days} days. Add up the hours of all of them, waiting hours too. |

- El marcador es `{days}` en los dos idiomas. Esta nota **reemplaza** a la nota general: nunca salen dos.
- Si no hay días (U5 en variante S, o U5 sin construir), sale la nota general de cada opción.
- «Las de espera» incluye al barbero que espera clientes y al que espera trabajo; no supone que tenga clientes.
- No se propone preguntar «horas por día» y multiplicar por `S.workDays`: serían dos caminos, más claves y más pruebas. Va contra «la simpleza».

### 2.7 Textos comunes de las tres

| Clave | Español | English |
|---|---|---|
| `ob_h_skip` (botón suave, clase `btn soft wide onb-2nd`, como «Saltar») | No sé (espacio sin corte) | I don't know (espacios sin corte) |
| `ob_h_err` (campo vacío, 0 o fuera de 1–112) | Poné un número entre 1 y 112, o tocá «No sé». | Enter a number between 1 and 112, or tap “I don't know”. |
| `ob_h_label` | Horas a la semana | Hours a week |
| `ob_see` (ya existe, botón principal) | Ver mis horas | See my hours |

«I don't know» sigue el inglés que la app ya usa en `wz_rate_unknown` («I don't know it»).

**Espacio sin corte.** El nombre «No sé» («I don't know») lleva `\u00a0` entre sus palabras en `ob_h_skip`, `ob_h_err` y `ob_h_pick` (el diccionario ya lo hace en `ach_prog_h` y `per_mo_amt`). Sin eso, el error se parte «No / sé» en dos renglones; se vio en la primera maqueta y con el cambio ya no pasa (capturado). Las tres cadenas llevan el nombre idéntico, y la prueba 8 lo compara.

### 2.8 Lo que cambia por arrastre (hay que decidir o revisar)

- **Contador:** los pasos de plata pasan a «Paso n de 4» (`ob_step`, total 4) y la pregunta de horas dice «Paso 4 de 4» en las tres opciones (2.9).
- **`tip11`** dice «Así calcula esta app tus horas de trabajo». Con horas propias deja de ser cierto. Texto propuesto (misma clave): ES «Un mes de trabajo de 40 horas por semana tiene unas 173 horas. La app usa las tuyas para medir tu deuda.» / EN «A month of 40-hour weeks has about 173 hours of work. The app uses yours to measure your debt.»
- **Regla de la avalancha («una semana de trabajo (40 horas)») y metas de horas (8, 40, 173…, «Una semana de trabajo», «Un mes de trabajo»):** hoy se miden en horas de la persona pero se llaman con 40 y 173. Con 60 h a la semana, «una semana de trabajo» seguiría diciendo 40 h. **Recomiendo no tocarlas ahora** (son decisión de producto, arte con la cifra 173 y motor de `mathcheck`) y mirar en la beta si alguien lo nota (D-H3).
- **Guía** `app/guia.html` línea 6: «Respondé tres preguntas…» pasa a cuatro.
- **Spec:** 6l línea 117 (pasos de la bienvenida) y la línea del spec de U5, «Horas (pregunta 8, A): sin pregunta nueva en la app», que esta decisión reemplaza.
- **Pruebas que se rompen y se actualizan a propósito** (dicen «Paso 1 de 3», o saltan a `onbStep=5` para ver la revelación, o esperan `onbStep===5` después de «Ver mis horas»). La lista exacta sale de esta búsqueda, desde la raíz del worktree (a 6 oct, sobre `l-cambiar` @ 1ab6204, da **17 archivos**: 16 con `onbStep=5` —`achtest`, `campostest`, `onbtest`, `primerusotest`, `stktest`, `wiztest` y 10 de `pruebas/v751/`— más `nametest`, que dice «Paso 1 de 3»; `primerusotest` también tiene `onbStep===5` y «Paso 1 de 3»):

  ```
  grep -rlE "onbStep *= *5|onbStep *=== *5|Paso [0-9] de 3|Step [0-9] of 3" --include=*.py pruebas
  ```

  Con v7.57 la lista puede cambiar: repetir la búsqueda antes de construir. Faltan además las pruebas que no nombran el paso pero mencionan la revelación, `ob_see` o el 173 (por ejemplo `cambiartest`, `iniciotest`, `tourtest`, `qtest`, `rtest`, `v727test`): no las revisé una por una; hay que correr toda la suite. Si siguen en verde, la pregunta nueva no entró.
- `mathcheck.py` **no cambia**: el motor `simulate` no usa horas. Sí hay que probar los números que dividen por `S.hours` (sección 8, prueba 11).

### 2.9 Dibujo y contador (iguales en las tres)

- **Dibujo:** `art('hourglass')`, el reloj de arena que ya está en el archivo de la app y que hoy sale en «Debés en total». Va en un contenedor chico (`.onb-art onb-hrs`) de 132 px de ancho, y de 88 px si la pantalla mide menos de 700 px de alto, justo debajo de «Atrás» (el mismo orden que la revelación). Funciona de día y de noche (el arte ya trae las dos versiones). No suma peso al archivo.
- **Alternativa ya disponible:** el reloj de pared (`clock`) viene en el archivo pero hoy ninguna pantalla lo usa. Se vio en una captura de B de noche.
- **Nada se dibuja con código.** Si Wilmer quiere un dibujo hecho para esta pregunta, lo genera ChatGPT/Astra; solo propongo el concepto: una semana de siete hojitas de calendario, con las de trabajo pintadas en índigo.
- **Contador:** «Paso 4 de 4» (`ob_step` con `n:4,total:4`; no hay clave nueva). Los pasos de plata dicen «Paso 1 de 4» a «Paso 3 de 4». Antes de este cambio, A y B tenían un sobre-título propio («Una última…») y el cuarto paso no tenía contador mientras los otros sí.
- **Altura (medido):** el dibujo mide 66 px en pantallas bajas y 99 px en las altas. En 320 × 568 suma 70 px: sin dibujo «No sé» queda 101, 143 y 110 px bajo el borde (A, B, C); con dibujo, 171, 213 y 180. O sea, en 320 × 568 el botón queda bajo el borde en las tres, con o sin dibujo; ver 8b.

---

## 3. Opción A · Una última, con calma

Un campo, un botón y un «No sé» sin vergüenza. Lo más simple de construir.

### Textos

| Clave | Español | English |
|---|---|---|
| `ob_h_q` (título) | ¿Cuántas horas trabajás a la semana? | How many hours do you work in a week? |
| `ob_h_lead` (bajada) | La última, con calma. Con eso medimos tu deuda en horas de tu vida. Las tuyas, no las de otra persona. | The last one, no rush. We use this to measure your debt in hours of your life. Yours, not anyone else's. |
| `ob_h_note` (nota, clase `onb-note3`) | Un número aproximado sirve. Si trabajás por día, sumá todos tus días: 6 días de 9 horas son 54. | A rough number works. If you work by the day, add up all your days: 6 days of 9 hours make 54. |
| Comunes | `ob_h_label`, `ob_h_skip`, `ob_h_err`, `ob_see`, `ob_h_note_d1/dn`, `ob_warn_*`, `ob_reveal_hint_h`, `f_hours_w` (sección 2) | |

### Control exacto

- Pantalla: atrás · dibujo (2.9) · contador «Paso 4 de 4» · `ob_h_q` · `ob_h_lead` · etiqueta `ob_h_label` · campo `#onbIn` (`inputmode="numeric"`, `autocomplete="off"`, **vacío y sin pista gris**; una pista con «40» se lee como respuesta puesta) · una nota · `#onbErr` · botón «Ver mis horas» · botón suave «No sé».
- Sin símbolo de moneda. Sin tarjetas. Sin atajos.
- `Enter` avanza. Vacío, 0 o fuera de 1–112: error en `#onbErr` y foco al campo (sin sacudida, igual que los pasos de plata).
- La ternura va en el dibujo (2.9) y en el texto, no en el control: «con calma», «las tuyas, no las de otra persona» y el «No sé» sin culpa.

### Omitir o «No sé»

- **No hay omitir mudo.** O contesta, o toca «No sé».
- «No sé» guarda 40 h → 173 y salta a la revelación con `ob_reveal_hint_h`.
- Cerrar la app en este paso y volver: vuelve a este paso con lo escrito.
- Quedan dos casos que dan 173: contestó 40 (la revelación dice lo normal) y tocó «No sé» (la revelación dice que supuso 40). La app no los distingue después.

### Cómo calza con quien gana por día

- Tiene que multiplicar él, justo en la última pantalla. Es el costo de A.
- Con U5: la nota nombra su caso («Dijiste 6 días. Sumá las horas de todos, también las de espera.»). Sin U5: el ejemplo «6 días de 9 horas son 54».
- Escribe 54 → 234 → 360 h. Si no puede, «No sé» le muestra 266 h.

### Cálculo

La regla de 2.2, con lo escrito. 20 → 87, 40 → 173, 48 → 208, 54 → 234, 60 → 260.

### Qué cambió frente a la idea original (por los jueces)

- El error ahora **nombra la salida** («o tocá «No sé»»).
- El barbero con U5 recibe una nota con **su** dato y con las horas de espera (los jueces: «multiplica solo» y «la nota no le dice que cuente esperar»).
- Se confirma **sin pista gris** (juez sobre las ideas que traían el 40 puesto).
- El aviso «por hora» se mueve a este paso con las horas reales (juez: «el 173 antes de saber las horas»).
- Se corrige una frase de la idea: «así sabemos si el 173 fue elegido o supuesto» solo es cierto en la revelación; la app no lo guarda.
- Se corrige otra: el error de campo vacío **no sacude** el campo en la bienvenida; lo hace `#onbErr` como hoy.
- El sobre-título «Una última, con calma» se quitó: el contador «Paso 4 de 4» ocupa su lugar y «La última, con calma.» pasó a ser la primera frase de la bajada (revisor: los pasos de plata dicen «Paso n de 4» y este no tenía contador).
- La bajada en inglés dice «We use this to measure…» (antes «This is how we measure…», que sonaba a traducción).

### Pros y contras honestos

- Pro: casi cero código nuevo, un solo control, nada nuevo que probar a 320 px.
- Contra: el campo en blanco es lo menos «cute» de lo que pidió Wilmer (el dibujo de arriba ayuda, pero el control sigue siendo un formulario); «horas de trabajo» es ambiguo (almuerzo, viaje) y la nota no lo resuelve; un campo vacío da miedo a quien «no sabe de finanzas».

---

## 4. Opción B · Tocá la que más se parezca

Cuatro tarjetas con la semana contada en días y horas, más «Otro número» siempre a la vista. No hay que teclear.

### Textos

| Clave | Español | English |
|---|---|---|
| `ob_h_q` | ¿Cómo es tu semana de trabajo? | What is your work week like? |
| `ob_h_lead` | Tocá la que más se parezca a la tuya. Con eso medimos tu deuda en horas de tu vida. | Tap the one that looks most like yours. We use this to measure your debt in hours of your life. |
| `ob_h_c20` (tarjeta 20 h) | 5 días de 4 horas | 5 days of 4 hours |
| `ob_h_c40` (tarjeta 40 h) | 5 días de 8 horas | 5 days of 8 hours |
| `ob_h_c48` (tarjeta 48 h) | 6 días de 8 horas | 6 days of 8 hours |
| `ob_h_c60` (tarjeta 60 h) | 6 días de 10 horas | 6 days of 10 hours |
| `ob_h_other` (cuadro ancho) | Otro número | Another number |
| `ob_h_note` (solo con «Otro número» abierto) | Un número aproximado sirve. Si trabajás por día, sumá todos tus días: 6 días de 9 horas son 54. | A rough number works. If you work by the day, add up all your days: 6 days of 9 hours make 54. |
| `ob_h_pick` (botón principal sin elegir nada) | Tocá la que más se parezca, o «No sé». | Tap the one that fits best, or “I don't know”. |
| Comunes | `ob_h_label` (del campo de «Otro número»), `ob_h_skip`, `ob_h_err`, `ob_see`, `ob_h_note_d1/dn`, `ob_warn_*`, `ob_reveal_hint_h`, `f_hours_w` (sección 2) | |

La cifra grande de cada tarjeta es `t('hrs',{n:20})` («20 h»), la que ya existe. La frase de debajo es otra frase completa. No se arma ninguna oración con pedazos.

### Control exacto

- Pantalla: atrás · dibujo (2.9) · contador «Paso 4 de 4» · `ob_h_q` · `ob_h_lead` · cuadrícula · (campo, solo con «Otro número» abierto) · `#onbErr` · botón principal «Ver mis horas» · botón suave «No sé».
- Cuadrícula de **2 columnas**, separación de 8 px, dentro de un `role="group"` con nombre. Las cuatro tarjetas son botones del estilo `.chip` (borde, fondo de tarjeta, `.on` la elegida, `aria-pressed`), con la cifra grande arriba y la frase chica abajo (la frase a 0,875 rem), mínimo 44 px de alto (medido: 67 px). **Medido en la maqueta, Chromium:** cada tarjeta mide 136 px a 320, 156 a 360, 164 a 375 y 171 a 390. La frase más larga («6 días de 10 horas», 116 px de texto) cabe en un renglón desde 360 px; a 320 px solo la de 60 h baja a dos renglones (110 px disponibles) y las filas quedan de 68 y 86 px. Con la frase a 1 rem (la primera maqueta) las cuatro bajaban a dos renglones a 320 y a 360, y la de 60 h también a 375; por eso se bajó a 0,875 rem. **No comprobado en iPhone:** su letra es más ancha que la de este contenedor (en el WebKit del contenedor, con otra letra, las frases miden un 12 % más: a 320 las cuatro bajan a dos renglones; a 360 caben justo, 129,8 de 130 px; a 390 sobra), así que una frase podría bajar a dos renglones a 360 o a 390. Está bien si baja: la cuadrícula iguala la altura de cada fila.
- El quinto cuadro, **«Otro número»**, ocupa las dos columnas y es del mismo estilo. Al tocarlo: queda marcado (`aria-pressed`, `aria-expanded`), desmarca las cuatro, y debajo aparece `#onbIn` con `ob_h_label` y la nota. El foco va al campo.
- **Tocar selecciona; no avanza sola.** Un solo botón principal, como el paso 4 de Armá tu plan. Tocar otra tarjeta con el campo abierto lo cierra. Siempre hay uno solo marcado, o ninguno.
- **Nada viene elegido de antemano.**
- Botón principal sin elegir nada: `ob_h_pick` en `#onbErr`, sin avanzar. Con «Otro número» abierto y el campo vacío o fuera de rango: `ob_h_err`.
- `Enter` en el campo avanza.

### Omitir o «No sé»

- Igual que A: no hay omitir mudo; «No sé» guarda 40 h → 173 y muestra `ob_reveal_hint_h`.
- Recargar: vuelve a este paso con la tarjeta marcada (si `hw` es 20, 40, 48 o 60 y no vino del campo) o con el campo abierto y su número (si `hwOther`).
- «Atrás» desde la revelación después de «No sé»: sin nada marcado.

### Cómo calza con quien gana por día

- Se reconoce sin multiplicar: «6 días de 8 horas» o «6 días de 10 horas» le dicen «es mi semana, casi». Como las tarjetas hablan en **días × horas** y no en «largo/muy largo», no se siente juzgado.
- Si ninguna calza (6 × 9 = 54), toca «Otro número», que está a la vista, no escondido en un enlace. Con U5 la nota del campo es la suya (`ob_h_note_dn`).
- Costo: si toca la tarjeta más cercana en vez de escribir, entre 40 y 60 h se equivoca a lo más 6 h por semana (11 %: con 6 días de 9 horas, 54 h, y la tarjeta de 48 ve 320 h y no 360 h). Fuera de ese rango el error crece (cálculo aparte, error en la deuda en horas): 25 h → 19 %, 30 h → 33 %, 70 h → 14 %, 80 h → 25 %, 100 h → 40 %. «Otro número» lo evita.

### Cálculo

Cada tarjeta es un `h`: 20 → 87, 40 → 173, 48 → 208, 60 → 260. «Otro número» usa la regla de 2.2.

### Qué cambió frente a la idea original (por los jueces)

- Se quitaron las palabras «Tiempo completo», «Semana larga» y «Semana muy larga» (los jueces: suenan a juicio; y «tiempo completo = 40 h» puede no calzar). Ahora cada tarjeta cuenta la semana en días y horas, que es como la gente la piensa («de 7 a 5, de lunes a sábado»).
- «Otro número» **dejó de ser un enlace** y es un cuadro del mismo tamaño y estilo que las tarjetas (juez: «escondido detrás de un enlace»).
- El valor de «40» ya no se llama «tiempo completo». Verificado por búsqueda: el Código de Trabajo, art. 136, pone la jornada ordinaria diurna en 8 horas al día y **48 por semana** (con jornada acumulativa de hasta 10 horas al día sin pasar de 48). Fuentes: el comentario al artículo 136 en vLex Costa Rica, el compendio del Código en SALTRA (Universidad Nacional) y el Centro de Información Jurídica en Línea (UCR). Los vi como resultados de búsqueda, **no abrí el texto oficial** (intenté: el sitio oficial redirige a sinalevi.go.cr y el proxy del contenedor lo bloquea); confianza media-alta, y no es asesoría legal. Con eso, «40 h» es solo una semana común de cinco días, no «la jornada completa».
- El aviso suave de «no elegiste» se queda y nombra el «No sé».
- Se quitó el sobre-título «Una última, y ya casi» (no tenía verbo, y los pasos de plata dicen «Paso n de 4»): lo ocupa el contador «Paso 4 de 4».
- La frase de cada tarjeta pasó de 1 rem a 0,875 rem para que quepa en un renglón desde 360 px (medido, 8b).
- La bajada en inglés dice «We use this to measure…» (antes sonaba a traducción).

### Pros y contras honestos

- Pro: es la más amable para quien no sabe de finanzas: no escribe, no calcula, elige con un toque, y el «No sé» es un camino honesto y visible.
- Contra: más trabajo que A y que C (cuadrícula, estado elegido, cuadro que se vuelve campo, pruebas a 320/360/390 de día y de noche). Cuatro valores son burdos. «Nada viene elegido» y el aviso suave piden una pulsación extra a quien no lee.
- A 320 × 568 px «No sé» queda 213 px bajo el borde (medido); a 390 × 844 entra con 74 px de sobra. No comprobado en iPhone ni en Safari con barras (alto visible menor); la pantalla ya se desplaza en las otras preguntas. El botón flotante «Más abajo» (de la app) aparece encima del texto en 320 × 568.
- Los valores 20/40/48/60 y los textos de las tarjetas son lo que hay que probar con el barbero y con 5 a 8 personas.

---

## 5. Opción C · Número directo con atajos

El mismo molde que las tres preguntas de plata (etiqueta, campo, botón) y cuatro atajos de número encima del botón. Es la menos «cute», la más directa.

### Textos

| Clave | Español | English |
|---|---|---|
| Contador | «Paso 4 de 4» (`ob_step`, sin clave nueva) | «Step 4 of 4» |
| `ob_h_q` | ¿Cuántas horas trabajás a la semana? | How many hours do you work in a week? |
| `ob_h_lead` | Última pregunta, ya casi. Con eso sabemos cuánto te llega por cada hora de trabajo. | Last question, almost there. This tells us how much reaches you for each hour of work. |
| `ob_h_note` (nota, una sola línea) | Si trabajás por tu cuenta, contá también las horas de espera. | If you work for yourself, count the waiting hours too. |
| `ob_h_chip_a` (nombre accesible de cada atajo) | {n} horas a la semana | {n} hours a week |
| Comunes | `ob_h_label`, `ob_h_skip`, `ob_h_err`, `ob_see`, `ob_h_note_d1/dn`, `ob_warn_*`, `ob_reveal_hint_h`, `f_hours_w` (sección 2) | |

Los atajos son solo números, con la clave que ya existe: `t('hrs',{n:20})` · `t('hrs',{n:40})` · `t('hrs',{n:48})` · `t('hrs',{n:60})`. No llevan palabras.

### Control exacto

- Pantalla: atrás · dibujo (2.9) · «Paso 4 de 4» · `ob_h_q` · `ob_h_lead` · etiqueta `ob_h_label` · campo `#onbIn` (`inputmode="numeric"`, vacío, **sin pista gris**) · una fila `.chips` con los cuatro atajos (`.chip`, 44 px, `aria-pressed`; **medido** en la maqueta: una sola fila y sin texto cortado a 320, 360, 375, 390, 393 y 430 px, de 64 px de ancho cada uno a 320 y 45 px de alto) · una nota · `#onbErr` · botón «Ver mis horas» · botón suave «No sé».
- **Los atajos son atajos del mismo campo, no otra respuesta.** Tocar uno escribe su número en `#onbIn` y lo deja editable. El atajo queda `.on` solo mientras el campo diga ese número.
- `Enter` avanza. Vacío, 0 o fuera de 1–112: `ob_h_err`, foco al campo.
- Cada pantalla muestra **una sola nota**: la de los días (si U5 está) o `ob_h_note`.

### Omitir o «No sé»

- Igual que A y B: no hay omitir mudo; «No sé» guarda 40 h → 173 y muestra `ob_reveal_hint_h`.
- Recargar vuelve con el campo lleno.

### Cómo calza con quien gana por día

- Los atajos no suponen días, así que no le sirven ni le estorban: escribe 54.
- Con U5, la nota es la suya. Sin U5, la nota general le recuerda contar las horas de espera.
- Sigue multiplicando de cabeza (6 × 9), igual que en A, pero tiene el atajo de 60 a mano si es lo que más se acerca.

### Cálculo

La regla de 2.2. Atajos: 20 → 87, 40 → 173, 48 → 208, 60 → 260.

### Qué cambió frente a la idea original (por los jueces)

- Se quitó la pista gris del 40 (juez: «puede leerse como un valor puesto»).
- La bajada en inglés dice «This tells us…» (antes «With it we know…», que sonaba a traducción).
- Los atajos pasan de tres con palabras («Medio tiempo», «Tiempo completo», «Lunes a sábado») a **cuatro números** sin palabras: ya no suponen días fijos ni juzgan, y calzan con las tarjetas de B para poder compararlas (juez: «atajos con días fijos»).
- Se quitaron dos líneas extra: la de la revelación (ahora es la frase `ob_reveal_hint_h`, una sola) y la nota larga de esperar clientes (ahora una línea, y solo cuando no hay nota de días).
- El aviso «por hora» se mueve a este paso con las horas reales; `ob_warn_pay` se queda en el paso 4. Ajustes pasa a semana en el mismo cambio.
- El rango pasa de 1–100 a 1–112 para ser igual en las tres.

### Pros y contras honestos

- Pro: la más simple de entender y de probar después de A. Los atajos dan salida de un toque a quien no quiere escribir.
- Contra: es la menos «cute»; tres maneras de contestar (campo, atajos, «No sé») en una pantalla; mucha gente piensa «de 7 a 5, de lunes a sábado» y no en un total semanal.

---

## 6. Comparación y recomendada

| | A | B | C |
|---|---|---|---|
| Controles en pantalla | 3 | 7 (5 cuadros + 2 botones; el campo aparece solo si lo pide) | 7 (campo, 4 atajos, 2 botones) |
| ¿Hay que teclear? | Sí | No (salvo «Otro número») | Sí, o un atajo |
| ¿Cuenta mental? | Sí, la hace la persona | No para la mayoría | Sí |
| Código nuevo | Mínimo | El más | Poco |
| 320 px (medido, Chromium) | Sin desborde; el botón queda bajo el borde | Sin desborde; una frase baja a dos renglones; el botón queda bajo el borde | Sin desborde; los 4 atajos en una fila; el botón queda bajo el borde |
| «Cute» | Solo en el texto | Tarjetas tocables y semana reconocible | Lo menos |
| Error posible | El de lo que la persona adivine | Hasta 11 % entre 40 y 60 h si toca la más cercana (30 h: 33 %; 80 h: 25 %); nada si usa «Otro número» | El de lo que adivine |

**Recomendada: B.** Es la que menos cuenta mental le pide a quien no sabe de finanzas y la única que le habla de su vida («6 días de 8 horas») en vez de pedirle un total.
Honestidad: es mi juicio, **no probado con personas ni en iPhone**. Mi voto de reserva es C, y A es la barata y segura si las otras no convencen.

---

## 7. Borrador de spec (propuesto, espera decisión)

> **U6 · Última pregunta de la bienvenida: las horas de trabajo** *(propuesto, espera decisión de Wilmer)*
>
> **Decisión de Wilmer (6 oct):** preguntar las horas a todos, como última pregunta de la bienvenida, de una forma «cute o bonita».
>
> - **Pasos:** 0 bienvenida · 1 nombre · 2–4 plata («Paso n de 4») · 5 horas («Paso 4 de 4», con el reloj de arena que ya está en la app) · 6 revelación.
> - **Opción:** [A | B | C] (pendiente).
> - **Dato:** `S.hours` (horas al mes) = `round(round(h) × 52 ÷ 12)`, con `h` horas a la semana entre 1 y 112. 40 da 173, igual que hoy. No hay clave nueva en `S`; `SH_KEYS`, `dataSig`, `okShared` y `okFile` no cambian. «Borrar todo» reinicia también `hw`, `hwSup`, `hwOther` y `onbWarnedH`.
> - **«No sé»** guarda 40 h → 173 y la revelación lo dice con `ob_reveal_hint_h`. No hay omitir mudo. Después de la bienvenida no queda marca de «supuesto».
> - **Avisos:** «Pagás más de lo que te llega» se queda en el paso 4 (botón «Siguiente»). «Por hora» pasa al paso 5 y usa las horas reales.
> - **Quien cobra por día (U5):** si dio sus días, la nota del paso 5 los nombra y le pide sumar las horas de todos, también las de espera.
> - **Ajustes:** «Horas que trabajás a la semana» (`f_hours_w`); mostrar `round(S.hours × 12 ÷ 52)`; guardar con la misma regla; sin tocar no cambia.
> - **Revelación y la app:** el número grande, las horas a casa y las horas por deuda usan `salario ÷ S.hours`. Quien trabaja más ve más horas de deuda.
> - **No cambia:** el motor `simulate`, `mathcheck.py`, la regla de la avalancha (40 horas) ni las metas 8/40/173 (D-H3).
> - **Arrastre:** `tip11`, `app/guia.html` línea 6, spec 6l línea 117 y la línea «Horas (pregunta 8, A)» de U5.
> - **Sin comprobar:** iPhone; personas; B con la letra del iPhone (la frase de una tarjeta podría bajar a dos renglones).

Decisiones que quedan abiertas para Wilmer:

| # | Decisión | Mi recomendación |
|---|---|---|
| D-H1 | A, B o C | B |
| D-H2 | Ajustes en semana en el mismo cambio | Sí |
| D-H3 | La regla de la avalancha y las metas siguen en 40 h y 173 h para todos | Sí, y mirar la beta |
| D-H4 | Guardar una marca de «horas supuestas» | No |
| D-H5 | Decir en pantalla qué cuenta como «horas de trabajo» (almuerzo, viaje) | No; verlo con el barbero |
| D-H6 | Tope de 112 | Sí |
| D-H7 | Solo B: los cuatro valores y las frases de las tarjetas | Probar con el barbero y 5 a 8 personas |
| D-H8 | El dibujo de arriba: reloj de arena (ya se usa en la app), reloj de pared (está en el archivo, sin uso) o uno nuevo de ChatGPT/Astra | Reloj de arena ahora; uno nuevo si hay tiempo |

---

## 8. Pruebas que tienen que poder fallar

Principio: cada una se ve **fallar** antes de darla por buena, con el error que busca, y las diseña alguien que no construyó el cambio (el revisor independiente de la entrega). La columna «Se rompe si…» es la mutación que se le hace al código para ver el rojo. Todas usan reloj fijo y corren a 320, 360 y 390, de día y de noche, donde haya pantalla.

| # | Qué comprueba | Se rompe si… (mutación para ver el rojo) |
|---|---|---|
| 1 | Para cada entero `h` de 1 a 112, `S.hours = round(h×52÷12)`; `h=40` da 173; `h=48` da 208; `h=60` da 260. Ida y vuelta con Ajustes exacta para los 112 | se usa 4, 4,33 o `floor`; o 4,345 en vez de 52÷12 |
| 2 | Revelación con `h=40` da exactamente el número de hoy (`round(deuda÷(sal÷173))`) para varios pares deuda/ingreso; con `h=60` da 400 h para ₡650,000 y ₡1,000,000 | la revelación sigue dividiendo entre 173 |
| 3 | «No sé» guarda 173 y muestra el texto de `ob_reveal_hint_h`; contestar 40 también guarda 173 pero muestra `ob_reveal_hint`. Volver y escribir 50 apaga `hwSup` | la bandera no se limpia, o las dos rutas muestran la misma frase |
| 4 | Rango: vacío, 0, 113, 1000, «abc», «-5» dan error y no avanzan (`S` no se crea); 1, 112, «40 horas», «37,5» (→ 38) pasan | el rango queda en 1–100, o se permite 0 |
| 5 | Avisos: (a) ingreso menor que el pago avisa en el paso 4 con la palabra «Siguiente» y la segunda pulsación pasa; (b) ingreso de ₡120,000 con 40 h no avisa y con 60 h sí (₡462 la hora) y el número del aviso es el de la revelación; (c) volver, cambiar el ingreso y avisar otra vez; (d) el aviso «por hora» sale también con «No sé», y su segunda pulsación pasa con el mismo botón | el «por hora» sigue en el paso 4 con 173 |
| 6 | Recarga: en el paso 5 con 48 vuelve al 5 con 48; en el 6 vuelve a la revelación con 208; con `hw` 0, 113, «abc», `NaN` u objeto en `localStorage` no pasa del 5 | el tope de `onbStep` sigue en 5 (recargar salta a la revelación con 173) |
| 7 | Cambiar de idioma en el paso 5 conserva lo escrito o lo marcado y apaga las dos banderas de aviso | `onb-lang` solo apaga `onbWarned` |
| 8 | Paridad: cada clave nueva existe en español e inglés; los marcadores `{hourly}`, `{days}`, `{n}` son los mismos en las dos lenguas; `ob_warn_pay` contiene el texto de `ob_next`; `ob_warn_low` no nombra ningún botón («el mismo botón»); el nombre del botón entre comillas en `ob_h_err` y `ob_h_pick` es igual al de `ob_h_skip`, en cada idioma, con `\u00a0` entre sus palabras; ninguna frase del paso se arma en el código | se cambia «No sé» en el botón y no en el error (hoy `i18nCheck` solo compara nombres de claves, no marcadores) |
| 9 | Contador: «Paso 1 de 4», «2 de 4», «3 de 4» en los pasos de plata y «Paso 4 de 4» en la pregunta de horas, en las tres opciones; los archivos que hoy dicen «de 3» (lista en 2.8) se actualizan a propósito | queda el 3 fijo del código |
| 10 | Diseño a 320/360/390, día y noche: sin desborde horizontal; botones y tarjetas de al menos 44 px; ningún texto cortado (`scrollWidth ≤ clientWidth`); el botón principal alcanzable al desplazar. En B: las cuatro tarjetas y el cuadro ancho calzan y la frase de 18 caracteres no se corta | en B, ancho fijo en las tarjetas; en C, los atajos no envuelven |
| 11 | Con `S.hours = 260`: el número de horas de Hoy, Deudas y Progreso coincide con una cuenta aparte; `hoursAdd` y el tarrito usan 260, no 173. `mathcheck.py` sigue verde sin cambios | queda un 173 escrito en alguna pantalla |
| 12 | Ajustes: la fila muestra la semana; abrir y guardar sin tocar deja `S.hours=170` intacto; escribir 48 guarda 208; vacío guarda 173; 113 no guarda y sacude el campo | se guarda siempre al tocar «Guardar» |
| 13 | Datos: tras `onbFinish`, `Object.keys(S)` es igual a hoy (sin claves nuevas); un archivo con `hours` de 4 a 485 se acepta; los datos del otro teléfono con `hours` 0 siguen rechazados | se agrega una clave sin pasar por `SH_KEYS` y `okShared` |
| 14 | Barbero: con `onbData.days` de 1, de 6 y ausente salen `ob_h_note_d1`, `ob_h_note_dn` y la nota general, y nunca dos a la vez (si U5 no está, se fija el valor a mano; **no comprobado con U5 real**) | salen las dos notas, o «1 días» |
| 15 | Solo B: ninguna tarjeta viene marcada; marcar una desmarca las demás; `aria-pressed` correcto; el botón sin elegir muestra `ob_h_pick` y no avanza; «Otro número» abre el campo y desmarca las tarjetas; recargar restaura la tarjeta o el campo | viene una marcada de antemano, o dos a la vez |
| 16 | Solo C: tocar un atajo escribe su número en `#onbIn`; el atajo se desmarca cuando el campo cambia; sin pista gris (`placeholder` vacío) | queda un `placeholder="40"` |
| 17 | Atrás y gesto de atrás: de la revelación vuelve al paso 5; con «No sé» vuelve sin nada marcado; el historial tiene una entrada por paso | el paso 5 no suma una entrada |
| 18 | Una persona del tipo de la beta (el barbero) contesta cara a cara «¿cuántas horas trabajás a la semana?» **antes** de ver la pantalla, y se compara con lo que marca. Cuenta cuánto tarda y si encuentra «Otro número» | solo la hace una persona real; no se simula |
| 19 | «Borrar todo» y volver a empezar: contestar 48 (en B, tocar la tarjeta), terminar, «Borrar todo» en Ajustes, llegar a la pregunta de horas: nada marcado, campo vacío, sin aviso; recargar ahí no salta a la revelación | `reset` no reinicia `hw`, `hwSup`, `hwOther` ni `onbWarnedH` |

Para la prueba 8, los textos de `ob_h_err` y `ob_h_pick` llevan el nombre del botón dentro. Si más adelante se cambia el botón, la prueba rompe, que es lo que se busca.

---

## 8b. Lo medido en la maqueta (Chromium, de día; lo mide `medir.py`)

La maqueta es una copia de la app con un parche, fuera del repo. Mide el navegador de este contenedor, no un iPhone.

**¿Cuánto hay que deslizar para ver «No sé»?** (px que faltan; 0 = entra sin deslizar)

| Ancho × alto | A | B | C |
|---|---|---|---|
| 320 × 568 | 171 | 213 | 180 |
| 360 × 780 | 0 | 16 | 1 |
| 375 × 667 | 26 | 70 | 56 |
| 390 × 844 | 0 (sobran 118) | 0 (sobran 74) | 0 (sobran 88) |
| 393 × 852 | 0 | 0 | 0 |
| 430 × 932 | 0 | 0 | 0 |

- En Safari con barras el alto visible es menor que 844: no medido. A 390 de ancho, B necesita 770 px de alto visible para mostrar «No sé» sin deslizar (A, 726; C, 756).
- Sin desborde horizontal en ninguna de las 18 combinaciones (`scrollWidth` igual al ancho) y ningún elemento de la pantalla fuera del ancho.
- B: tarjetas de 136, 156, 164 y 171 px de ancho a 320, 360, 375 y 390; la frase cabe en un renglón desde 360 px; a 320 baja la de 60 h.
- C: los 4 atajos en una fila en las seis medidas, de 45 px de alto como mínimo, sin texto cortado.
- Botones y cuadros: 51 px de alto como mínimo (principal y «No sé»), 47 (cuadro «Otro número»), 67 (tarjetas), 45 (atajos).
- Dibujo: 66 px de alto en pantallas bajas (menos de 700 px de alto) y 99 px en las altas.
- **WebKit del contenedor** (solo B; otra letra): el encabezado de la app (logo, tema, idioma) se sale 12 a 27 px a 320, 360 y 375 de ancho. Pasa igual en la app **sin el parche**, así que no es de esta pantalla; no se ve en Chromium; no comprobado en iPhone. Las frases de B miden un 12 % más y a 320 las cuatro bajan a dos renglones.
- 27 capturas (las tres opciones de día y de noche a 390 y 320 de ancho, en español y en English; los estados de B, C y A; la revelación con «No sé», con 54 y con 60 horas; B a 360; B con el reloj de pared), todas sin errores de consola (queda solo el aviso de que Playwright bloquea el service worker, a propósito).
- El flujo se prueba con `probar_flujo.py` (33 comprobaciones con `assert`). Visto fallar con dos roturas puestas a propósito: la revelación dividiendo entre 173 (6 fallas) y el espacio de «No sé» cambiado por uno normal (1 falla).

---

## 9. Supuestos y lo que no comprobé

| Supuesto | Estado |
|---|---|
| El código es el de `l-cambiar` (leído, 2825 líneas, @ 1ab6204, v7.56) y los números de línea son de ese archivo | Leído; los números de línea de `index.orig.html` coinciden con ese archivo. La pantalla nueva se corrió en una maqueta (copia con parche), **no en la app real** |
| Reusar el id `onbIn` hace funcionar `Enter`, el idioma y el foco | Leído en las líneas 2691 y 2700. `Enter` y «Atrás» se probaron en la maqueta; el cambio de idioma con la pantalla abierta y la recarga con `onbDraft` **no** se probaron |
| No hace falta ninguna clave nueva en `S` | Leído en `SH_KEYS`, `dataSig`, `okShared` |
| La cuenta de 2.2 y las ida y vuelta | Calculado aparte con un script corto; no es la app |
| Art. 136: 48 horas por semana como máximo ordinario diurno | Búsqueda en fuentes secundarias (vLex, SALTRA-UNA, CIJUL-UCR); no abrí el texto oficial (el sitio oficial redirige a sinalevi.go.cr, bloqueado por el proxy del contenedor) |
| 320 px: tarjetas de 136 px y atajos en una fila | **Medido** en Chromium (maqueta), sección 8b. En iPhone, no comprobado; su letra es más ancha |
| `inputmode="numeric"` sin tecla de decimal en iPhone | No comprobado en iPhone (el spec 6l ya lo dice); como se redondea, no cambia el resultado |
| Los jueces eran simulados | Lente de modelo, no evidencia de gente real |
| U5 existe | **No**: es un borrador; la nota del barbero depende de `onbData.days` |
| La pantalla pasa por un revisor independiente (regla 12) | Un revisor independiente (otro agente) la revisó y encontró 8 problemas, ya arreglados. `revisor-entrega` **no lo corrí**: no tengo cómo lanzarlo desde aquí. Lo corre quien orquesta |
| Skills (regla 11) | Miré la lista: ninguno aplica a un `.md` de texto con capturas, así que no cargué ninguno. Si se publica como página, aplicaría `artifact-design` |
| Cómo choca con v7.57 (Ajustes a pantalla completa y la pregunta del ingreso, en construcción) | **No comprobado.** Esto se escribió sobre v7.56. Tocan v7.57 la sección 2.5 (Ajustes) y el enlace «¿Te entra por día o por semana?» de U5. Antes de construir, repetir la lectura de líneas y el `grep` de pruebas |
| Letra del iPhone | **No comprobado.** Se midió el WebKit del contenedor, que usa otra letra |

---

## Cómo llegué aquí

- **Supuse** que el pedido de Wilmer manda: horas para todos, al final, y las tres opciones se mantienen como A, B y C. Supuse también que los dos avisos del ingreso se reparten (uno se queda, otro se muda) en lugar de moverse juntos: es lo que menos rompe.
- **Pesé más** lo que dijeron los jueces cuando coincidían entre sí: la palabra «juicio» en las etiquetas, el 40 puesto de antemano, el aviso con el 173, el barbero que multiplica solo, y «Otro número» escondido. Con eso cambié B más que A y C.
- **Dudas:** no sé si cuatro tarjetas con días y horas (B) se sienten «cute» o «de formulario»; no sé si 20/40/48/60 son los valores correctos para Costa Rica (los dos más seguros son 40 y 48); y no sé si el barbero encuentra «Otro número» con facilidad. Las tres cosas se prueban con él. Las capturas y mediciones son de una maqueta en Chromium: iPhone, otra letra y personas siguen sin comprobarse.
- **Sesgos posibles:** me incliné por la opción que da más trabajo (B) porque resuelve mejor el problema de fondo; un criterio de costo me habría llevado a A. Las dos ideas de origen también la preferían, lo que puede reforzar el sesgo. Tengo más confianza en las correcciones de lo que el código ya hace (la sacudida, el tope de recarga, el id `onbIn`) que en las de diseño.
