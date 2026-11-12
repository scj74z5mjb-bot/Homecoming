# Adversario · Carril 2, paso «F2 · Primer uso» (spec 6l A)

Worktree `/home/user/Homecoming/.claude/worktrees/carril-2`, rama `proto/carril-2`, HEAD `5318fc2`, paso desde `3cf4bb1`. No toqué el worktree ni hice commits: copié `app/`, `pruebas/` y `servidor/` a `advcopy/` (mismo md5 de `index.html` que HEAD: `a5f5ff91…`) y corrí todo ahí. `arte/` y `herramientas/` van por enlace, solo lectura.

## Veredicto

**Un bloqueante (B1):** si la persona hace lo que la tarjeta del recorrido le pide («Tocalo para ver de dónde sale», «Tocá «Ya pagué»»), el recorrido queda «a medias». Vuelve en ese mismo paso cada vez que abre la app, y mientras tanto no salen los consejos de las otras pestañas.

Lo demás cumple 6l A. Las pruebas pedidas pasan, leídas valor por valor. No hay pruebas debilitadas. Quedan 13 menores. Los que más importan: M3 («Más abajo» encima de los números de cada pestaña en el 92 % de las pantallas) y M2.

## 1. Lo que pide 6l A (y el encargo), punto por punto

| Pide | Estado | Evidencia |
|---|---|---|
| La casa y su animación se quedan | **Está** | v740test: `house_*`, `fits_320/360`, `recompose_ok` en true (5,7 de diferencia media). |
| Español por defecto aunque el teléfono esté en inglés | **Está** | `load()`: `S.lang='es'`. onbtest `en_lang` true. Mi sonda con `en-US`: bienvenida en español. |
| Píldora «English»/«Español» arriba en la bienvenida y en las tres preguntas; después, el engranaje | **Está** | Medido a 320, 360 y 430, de día y de noche, con el teléfono en inglés y servido por HTTP: la píldora sale en las 6 pantallas, de 44 px, letra de 15–16 px. A 320 no toca nada: nombre 20–158, tema 174–218, píldora 224–300, `scrollWidth` = 320. En Hoy vuelve el engranaje y la píldora se oculta. En Armá tu plan no sale. |
| «Más abajo» cuando la pantalla sigue; se va al bajar; no tapa el último botón a 320 | **Está, con dos efectos** (M3, M13) | En 1,120 pantallas no tapa ningún botón, campo ni fila que se toca. Sí queda encima de texto en el 92 % de las pestañas, y no sale en 10 pantallas que siguen. |
| El recorrido no se cierra al tocar una pestaña; la capa bloquea fuera de lo iluminado | **Está** | Barrido de puntos en 8 casos × 320/360 × 4 pasos: 0 puntos libres fuera de la ventana y la tarjeta. Tocar una pestaña mueve la tarjeta y el recorrido sigue en el mismo paso. |
| «Saltar» y «Siguiente» pegados a lo que iluminan | **Está** | En los 64 pasos medidos: separación de 0 a 24 px, misma fila, tarjeta dentro de la pantalla y sobre las pestañas, sin tapar la ventana. |
| Si se cerró a medias, vuelve la próxima vez en el paso donde quedó | **Está, con un efecto que no sirve** (B1) | Atrás o una hoja → `S.tourStep={t:'today',i:1}` → al recargar vuelve en «Cuando pagués, tocá aquí». |
| Pregunta 3: «¿Cuánto te llega al mes?» + «salario, pensión, alquileres o lo que sacás de tu negocio», sin «salario neto» ni «cargas sociales» | **Está** | grep: «salario neto» ya no sale en el primer uso. Queda en Ajustes (M7). |
| Los dos avisos de seguridad en una línea corta debajo | **Está** (SUPUESTO 5 del constructor) | `ob_warn_pay`/`ob_warn_low` cortos, debajo de la línea de la quincena. Captura `adv-03-pregunta-3-aviso-320-noche.png`. |
| El nombre sale de la bienvenida; `S.nameAsked` se queda para la tarjeta del otro carril | **Está** | No hay pantalla del nombre, `onbFinish` guarda `name:''` y no toca `S.nameAsked`. Hoy dice «Hola». `proto/carril-1` sí tiene `S.nameAsked` (lo leí con `git show`, sin tocar ese worktree). |
| Medir las palabras antes y después | **Está y lo confirmo** | Mi conteo, independiente, a 390: hasta la pregunta 3, **194 → 156** (−38). El constructor: 197 → 159, también −38. La diferencia de 1 por pantalla es el «‹» de «Atrás». |
| `sw.js` y versión | No se tocan, a propósito (6l E: al unir) | `git diff --stat`: `sw.js` no aparece. |
| Reglas: (?<, esc(), paridad I18N, 14 px | **Cumplen** | `(?<`: 0. I18N 828/828 (invariantes). Lo nuevo va con `textContent`, no hay texto del usuario nuevo en HTML. CSS nuevo: píldora 16/15 px, «Más abajo» 16, `.onb-note3` 14. |

## 2. Pruebas que corrí (copia idéntica de HEAD, `CHROME=chromium-1194`)

| Prueba | Resultado leído |
|---|---|
| `onbtest.py` | Exit 0. Todo en true: `no_name_screen`, `q3_text`, `reveal_ok` (1,432 h = 1,432 h), `reveal_name`, `en_lang`, `en_pill_switches`. `after`: «Todas mis deudas:12000000:400000», `budget` 400000 = `sum` 400000. `after.onb` en false, que es lo esperado. `errors_*` vacíos. |
| `journey.py` | Exit 0. 13 true, ninguno en false. `pay_gt_salary_warned` = «Pagás más de lo que te llega. Si está bien, tocá «Ver mis horas» otra vez.». `toggle_failures` y `errors` vacíos. «reveal» sale con los dígitos del carrete, igual que en la línea base. |
| `v729test.py` | Exit 0. 88 true, 0 false: `today_tour_4`, `tips_pending_after_today`, `savings_tips_auto`, `back_ends_tips`, `tips_once`, `how_link_reopens`, `sheet_ends_tour`, `tour_never_covers`. 10 `errors_*` vacíos. |
| `nametest.py` (adaptada) | Exit 0 (assert). 31 true, `layout` vacío, `errors_*` vacíos. |
| `v740test.py` | Exit 0. La primera corrida falló por no encontrar `arte/` en mi copia. Con `arte/` enlazado, todo en true. |
| `invariantes.py` | Exit 0. i1–i6 e i8 en true, `i6_leaks` vacío, i18n 828 = 828. Deshacer 6 → 5 (9,200,000). Confirmación ok. Recorrido de «Tu deuda, en horas» a «Hasta que te paguen». `errors` vacío. |
| `botonestest.py` | Exit 0. `fuera` y `cortado` vacíos en 320/360/390, de día y de noche. Una sola `columnas`, la permitida de Ajustes. **Idéntico a la línea base del constructor** (`diff` vacío). |
| `primerusotest.py` (nueva) | Exit 0 (assert). 58 true. |
| Extra: `hoytest` | Exit 0. 32 true. `logo_ends_tour` ahora significa lo contrario de su nombre (M1). `reel_light`/`reel_dark` dan `{reels:0}`, lo que deja `reel_aligned` en true sin medir nada. No viene de este paso (ver M11). |
| Extra: `v725test`, `v727test`, `v734test`, `margenestest`, `mathcheck` | Exit 0. Ningún false fuera de las claves `*_no_false_after`. Mathcheck: 240/0, 400 sin diferencias, 88 cuotas/0. |
| Mis sondas (`advcopy/adv1.py`, `advshots.py`, `loop.py`, `loopbase.py`, `race.py`, `words.py`) | Sin errores de consola en ninguna. Salidas en `advcopy/out/adv_*.json` y en las secciones 3 y 5. |
| Extra: `wiztest` | **Exit 1 corrida junto con otras 5**, **exit 0 sola** e idéntica a la línea base. Es la carrera de M5. |

## 3. Hallazgos

### BLOQUEA

**B1 · Si la persona hace lo que la tarjeta pide, el recorrido vuelve en ese paso cada vez que abre la app, y los consejos de las otras pestañas no salen.**

- **Qué pasa.** El paso 3 dice «Tocalo para ver de dónde sale.» y el paso 2 dice «¿Hiciste el pago en el banco? Tocá «Ya pagué».». Lo iluminado se puede tocar, y abre una hoja. Con este paso, abrir una hoja deja el recorrido «a medias» (`endTour()` sin `done`): se guarda `S.tourStep`, `S.toured` sigue en false y `S.tips` no se crea.
  - Al abrir la app otra vez vuelve en el mismo paso. Si la persona otra vez hace lo que dice, se repite.
  - Mientras tanto, los dos consejos de Deudas, Tu plata y Progreso (6e8: «2 consejos la primera vez que se abre cada otra pestaña») no salen.
  - Antes de este paso, abrir esa hoja terminaba el recorrido (6e8 E, línea 349 del spec: «Abrir una hoja o una confirmación termina el recorrido») y dejaba los consejos pendientes.
- **Cómo reproducirlo** (`advcopy/loop.py`, 390×844):
  1. Bienvenida → «Ver con datos de ejemplo».
  2. «Siguiente» dos veces: queda en el paso 3, «Hasta que te paguen».
  3. Tocar «Ver de dónde sale ›», que está dentro de lo iluminado: se abre el recibo.
  4. Cerrar el recibo y recargar.
- **Salida, tres vueltas seguidas:**
  - `{"sheet": true, "tourI": -1, "step": {"t":"today","i":2}, "toured": false}`;
  - y después de recargar, `{"tourI": 2, "t": "Hasta que te paguen"}`, igual las tres veces.
  - En la misma vez, al ir a Deudas: `{"tourI": -1}` (sin consejos). La sonda `adv_resume.json` lo muestra igual con «Ya pagué» en el paso 2: `r_after_tap_lit` → `step {t:'today',i:1}`, `r_same_session_debts` → `tourI -1`.
  - **Lo mismo en `3cf4bb1`, antes del paso** (`advcopy/loopbase.py`): `{"toured": true, "tips": "{}"}`. En Deudas salen los consejos (`{"tourI": 0, "tourTab": "debts"}`) y al recargar no vuelve (`tourI -1`).
- **Por qué bloquea.**
  - Rompe lo que el recorrido promete a la persona que lo sigue al pie de la letra, que es justo la tester (6l: «que la persona sepa qué hacer sin leer»).
  - Cambia 6e8 E sin escribirlo en el spec.
  - El mismo constructor resolvió el caso en el paso 4: tocar la pestaña iluminada cuenta como «Listo», «porque la tarjeta lo pide» (SUPUESTO 10). Los pasos 2 y 3 también lo piden y quedaron al revés. Su SUPUESTO 8 dice que una hoja abierta desde lo iluminado cuenta como «a medias», pero no menciona este efecto.
- **Arreglo simple.**
  - Tocar algo dentro de lo iluminado no es cerrar a medias. Al cerrar la hoja, el recorrido sigue en el paso siguiente en esa misma vez; si no, se guarda el paso siguiente, no el mismo.
  - «A medias» queda para atrás, cerrar la app y Armá tu plan, que es lo que decía la propuesta A: «vuelve si cerrás la app a medias».
  - Hay que agregarlo a `primerusotest`: tocar «Ver de dónde sale», cerrar y recargar no debe volver al paso 3.

### MENOR

- **M1 · El logo, el tema y el engranaje ya no responden durante el recorrido.** El spec dice otra cosa, y una prueba quedó con el nombre al revés.
  - El spec dice en la línea 121 (6e3, «El logo lleva a Hoy»): «tocar el logo… cierra el recorrido si está abierto». Ahora la capa tapa todo el encabezado.
  - Mi sonda: `r_theme_during_tour` `auto → auto` (no cambia), `r_settings_during_tour` sin hoja.
  - Es coherente con «la capa bloquea fuera de lo iluminado» del encargo, y el commit `46e3364` lo dice. Pero el spec no se actualizó, y `hoytest` conserva la clave `logo_ends_tour` verificando lo contrario: que el logo no termine el recorrido.
  - Al unir: escribir la regla nueva en 6e3 y renombrar la clave, sin quitar la verificación. Que Wilmer decida si el tema debería quedar a mano.
- **M2 · Cambiar de idioma con el aviso de la pregunta 3 a la vista lo borra, y el siguiente toque pasa sin mostrarlo.**
  - Pasos: pregunta 3 con ₡100,000 y un pago de ₡180,000 → «Ver mis horas» (sale «Pagás más de lo que te llega…») → «English» → «See my hours».
  - Salida: `warn_after_lang` = `["", "100000", true]` (aviso vacío, `onbWarned` true) y `second_tap_after_lang` = `4` (ya está en «Tus horas»).
  - Antes no pasaba: el par de idiomas solo estaba en la bienvenida. Arreglo: volver a pintar el aviso si `onbWarned`, o poner `onbWarned=false` al cambiar de idioma.
  - Capturas: `adv-03-pregunta-3-aviso-*` y `adv-04-pregunta-3-english-*`.
- **M3 · «Más abajo» queda encima de texto e información** (lo que el constructor admite en su SUPUESTO 11):
  - a 320, en la bienvenida, sobre «Un plan puede cambiar. Tu valor no.» (`adv-01-bienvenida-telefono-en-ingles-320-noche.png`);
  - a 430, en Hoy con una deuda, sobre el título «Tus próximos pasos» y su barra (`adv-08-hoy-una-deuda-mas-abajo-430-dia.png`);
  - a 320, en Deudas, sobre «En 4 deudas. Son 1,288 horas de tu trabajo» (`adv-17-tarjeta-cara-deudas-320-noche.png`).
  - La sonda `adv_cue.json` midió 448 pantallas de pestaña y 672 de Armá tu plan: 4 tamaños (320/360/390/430), día y noche, español e inglés, y 7 casos (el de siempre, «Tarjeta cara», «Muchas deudas pequeñas», una deuda, sin gastos básicos, nombres largos, «Compras a cuotas»).
    - **Botones tapados: 0 de 1,120.** Lo que el spec pide se cumple.
    - **Texto debajo: en 410 de las 448 pantallas de pestaña (92 %).** No es la excepción, es lo normal, y casi siempre es el número de la pantalla:
      - Deudas a 320: «Son 1,288 horas de tu trabajo»;
      - Tu plata a 320: «Por semana: unos ₡21,000»;
      - Deudas a 390: «₡520,000 al mes»;
      - Progreso: «132 h horas a casa» y «26 % del camino»;
      - Hoy a 360/390: «Tu deuda en horas…».
  - Como «Más abajo» sale en todas las pestañas, cada vez que se abren y otra vez al volver arriba (SUPUESTO 11, más allá de «primer uso»), esto pasa en cada visita, no solo la primera.
  - La propuesta A decía «en Hoy y en cualquier pantalla del primer uso» y «no vuelve a salir en esa pantalla».
  - Sugerencia: limitarla al primer uso o a la primera visita de cada pestaña, o dejarla fija sobre las pestañas con fondo, sin subir. Lo decide Wilmer, mirándolo en el teléfono antes de la prueba con personas.
- **M4 · El aviso «Logro nuevo» se pone encima de «Más abajo».** Pasa en el camino real de «Ver con datos de ejemplo»: después de «Saltar» o «Listo» salen los avisos guardados, a 100 px del borde y con z 30. Capturas `adv-13-tarjeta-cara-hoy-320-noche.png` y `adv-15-…-320-dia.png`. Dura unos 3 s.
- **M5 · `wiztest` falla cuando corre junto con otras pruebas.** Es una carrera de la prueba, no de la persona.
  - Al terminar Armá tu plan la app va a Deudas y los consejos salen a los 700 ms. Si la máquina va lenta y la prueba cambia de pestaña por código (`tab='today';render()`) después de esos 700 ms, el consejo de Deudas queda abierto sobre Hoy. Antes los toques pasaban por debajo de la capa; ahora `#tourB1` los ataja.
  - `advcopy/race.py` lo reproduce siempre: con 600 ms, `tourI -1`; con 1000 ms, `tourI 0`, `tourTab 'debts'`, y lo que hay en el punto del botón es `tourB1`.
  - Arreglo en la prueba: marcar los consejos como vistos (`S.tips`) antes de esa parte. Así la suite no falla al azar cuando se corra completa en la unión.
- **M6 · La pregunta 3 se repite.** El título es «¿Cuánto te llega al mes?» y la línea de abajo, «Lo que te llega al mes: salario, …». Es el texto literal de 6l. Se pierde el «para qué» («cuánto vale una hora de tu trabajo»): lo dice el SUPUESTO 6. Lo decide Wilmer.
- **M7 · «Salario neto al mes» sigue en Ajustes** (`f_salary`), y en inglés `brk_income` dice «Take-home pay» mientras en español dice «Te llega al mes». No es de A (es de F2 B y F5), pero queda incoherente con la pregunta 3: la tester pasa de «lo que te llega» a «salario neto».
- **M8 · A 320, «homecoming» cambia de tamaño al salir de la bienvenida.** Durante el primer uso va a 1,3 rem y en Hoy vuelve al tamaño normal (SUPUESTO 2). Se nota como un salto.
- **M9 · Un solo lugar para el paso guardado.** Si se dejan a medias los consejos de Deudas en el paso 2 y después los de Tu plata, el paso de Deudas se pierde y la próxima vez empiezan desde el 1.
  - `loop.py`: `tras_deudas {"t":"debts","i":1}` → `tras_tu_plata {"t":"money","i":0}` → al volver a Deudas, `["debts",0]`.
  - Poco probable, y los consejos no se pierden.
- **M10 · Con teclado o VoiceOver, la capa no retiene el foco.** Con Tab se llega al encabezado, a las pestañas y a botones de abajo (`r_keyboard_focus_walk`: home, theme, settings, pay, extra, wiz-open, tab…). Un Enter en una pestaña cierra el recorrido a medias. No rompe nada, porque vuelve después, pero la capa no bloquea por teclado.
- **M11 · Pruebas que no miden lo que dicen** (ninguna la debilitó este paso):
  - `primerusotest` `abajo_en_ingles` pasa también si la píldora está oculta (`…||hidden`). Debería exigir que salga.
  - En `hoytest`, `reel_*` da `{reels:0}`, así que `reel_aligned` queda en true sin medir. Habría que comparar con la línea base.
- **M12 · Pendientes de la unión:**
  - en esta rama nadie pregunta el nombre (`/code-review` lo marca). Lo hace la tarjeta de `proto/carril-1`;
  - el spec 6e2/6e8 C/6e3 no recoge `S.tourStep`, la capa, el logo bloqueado ni «Más abajo» en todas las pestañas (regla 1). El constructor lo dejó para la unión. Tiene que escribirse antes de ir a `main`.
- **M13 · «Más abajo» no sale en 10 de 1,120 pantallas, aunque la pantalla sigue y hay botones abajo.** No encuentra hueco en el 40 % de abajo sin tapar un campo o una fila:
  - Armá tu plan, paso 1, a 320 en español con «Muchas deudas pequeñas», nombres largos y «Compras a cuotas», de día y de noche (6 casos): 11 botones abajo, 1,055 px por ver, y «Ya anoté todas» en 1,427–1,479;
  - Tu plata sin gastos básicos a 430, en español e inglés, de día y de noche (4 casos): 9 botones abajo, 1,430–1,458 px por ver.
  - Es lo que el constructor decidió («si no hay hueco, no sale»). Pero el paso 1 a 320 es justo «las muchas cajas» donde se perdió la tester.

## 4. ¿Debilitó pruebas?

No. Comparé las claves `R[...]` y los `assert` de las 7 pruebas que cambiaron contra `3cf4bb1`:

- `onbtest`, `hoytest`, `v727test`, `v729test` y `v734test` no pierden ninguna clave. `onbtest` gana 3.
- `journey` cambia `typed_name_kept` por `no_name_screen_q1_first`. Lo que sobrevive del tema y lo escrito sigue en `typed_value_kept`.
- `nametest` cambia las 7 claves de la pantalla del nombre por 10 equivalentes de la conducta nueva. El escape del nombre se sigue probando desde Ajustes y en Hoy.
- Ningún `assert` se quitó (mismo conteo antes y después).

Lo único discutible es `logo_ends_tour` (M1): verifica la conducta nueva, pero el nombre dice lo contrario.

## 5. Lo que intenté y no se rompió

- **Recorrido en 16 combinaciones:** «Tarjeta cara», «Muchas deudas pequeñas», una sola deuda, sin gastos básicos, nombres de 60 letras, inglés, «Hipoteca…» y «Pago apretado», a 320×568 y 360×640 de noche, más los consejos de las 3 pestañas.
  - En los 64 pasos de Hoy: ventana ≥ 20 px, tarjeta pegada, sin tapar, dentro de la pantalla, sobre las pestañas, botones en una fila, 0 toques que se escapen, `scrollWidth` igual al ancho.
  - En los 96 consejos: abiertos, sin tapar y dentro de la pantalla.
  - Con el paso 3 a 320, la ventana ilumina del 61 al 83 % de la tarjeta, recortada encima de la tarjeta del recorrido, como ya permitía 6e8 E.
- **`S.tourStep` raro** (de un archivo o del respaldo): `i:'__proto__'`, `99`, `-3`, `null`, un objeto, `'x'`, `t:{}`. Arranca en 0, recorta a 3 o no arranca, sin errores.
- **Primer uso a 320, 360 y 430, de día y de noche, servido por HTTP** (sale «Ya uso Homecoming en otro teléfono»): «Más abajo» no tapa ese enlace ni «Empezar», y no sale donde todo cabe. El aviso de la pregunta 3 deja «Ver mis horas» dentro de la pantalla a 320 (493–543 de 568).
- **Números:** el paso no toca `simulate`, `rank` ni `mins` (diff). `v725test` («la matemática cuadra en todas las pantallas») y `mathcheck` pasan.

## 6. Capturas (2×, `adv-*.png` en esta carpeta, 96)

Son de 430×932 y 320×568, de día y de noche:

- primer uso con el teléfono en inglés: bienvenida, pregunta 3, pregunta 3 con aviso, pregunta 3 en inglés, tus horas en inglés, recorrido 1 de 4 y la tarjeta moviéndose al tocar una pestaña;
- Hoy con una deuda y «Más abajo»;
- «Tarjeta cara»: los 4 pasos del recorrido, Hoy, el consejo de Deudas, Deudas, Tu plata, Progreso y Armá tu plan;
- «el de siempre»: pasos 2 y 3 y Hoy;
- «Muchas deudas pequeñas» con nombres largos: pasos 2 y 3 y Hoy.

Las miré una por una:

- `01` a 320 de noche;
- `03` a 320 de noche;
- `04` a 320 de día;
- `07` a 320 de noche;
- `08` a 430 de día;
- `10` paso 3 y paso 4 a 320 de noche;
- `12` paso 2 a 320 de noche;
- `13` a 320 de noche;
- `15` a 320 de día;
- `17` a 320 de noche;
- `20` a 320 de noche.

En las capturas de Hoy con ejemplo, el aviso de logro tapa «Más abajo» (M4).

## 7. Skills

- **Usé `code-review`** (nivel bajo, sobre `3cf4bb1..5318fc2`, sin `--fix`). Marcó un solo hallazgo, que ya era conocido: nadie pregunta el nombre en esta rama (M12). No encontró B1: salió de las sondas.
- **No aplicaban** `artifact-design` ni los de documentos: el entregable es este Markdown que pidió el orquestador, no una página. Tampoco `dataviz`: no hay gráficos.

## Cómo llegué aquí

- **Qué supuse.**
  - Que el encargo manda donde 6l no llega: la capa bloquea todo fuera de lo iluminado, y el nombre lo pone el carril 1.
  - Que «a medias» en 6l viene de la propuesta A: «vuelve si cerrás la app a medias».
- **Qué pesé más.**
  - Lo que reproduje con una sonda y una salida, por encima de lo que dice el informe del constructor. Confirmé sus números de palabras, de la píldora a 320 y de las pruebas, y encontré lo que su prueba no cubre: hacer lo que la tarjeta pide.
  - B1 lo marqué bloqueante porque le pega justo a la persona para la que se hizo el cambio: la mayor, que sigue las instrucciones al pie de la letra.
- **Dónde tengo dudas.**
  - B1 está en el borde: se puede leer como que el spec se cumple literalmente («se cerró a medias → vuelve») y el problema es de diseño. Si Wilmer lo ve así, pasa a menor, pero hay que decidirlo antes de la prueba con personas.
  - Nada de esto se probó en Safari ni con el dedo. La capa transparente con `data-action` depende de que iOS entregue el toque al `document`; el fondo de las hojas usa lo mismo y funciona en el iPhone de Wilmer, así que el riesgo es bajo.
- **Sesgos.**
  - Soy el mismo modelo que el constructor y que la propuesta: tiendo a encontrar coherente lo que ya está escrito. Lo compensé buscando casos que su prueba no recorre (tocar lo iluminado, cambiar de idioma con el aviso, carga en paralelo, HTTP en lugar de `file://`).
  - Como adversario tiendo a inflar la gravedad. Por eso dejé en menor todo lo cosmético o que el constructor ya había marcado como SUPUESTO.
