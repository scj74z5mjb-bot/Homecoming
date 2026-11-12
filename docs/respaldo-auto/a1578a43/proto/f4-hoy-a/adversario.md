# Adversario · F4 · Hoy A (primero el pago) + puerta a «Me cayó plata extra» + el nombre al llegar a Hoy — pasada 2

Worktree `/home/user/Homecoming/.claude/worktrees/carril-1`, rama `proto/carril-1`, HEAD `19ff832` (sin cambios míos: `git status` limpio al terminar). Revisé el paso entero: la pasada 1 (`cf5fc49`…`c8cb991`, sobre `59f6614`) y la pasada 2 del constructor (`e965433`…`19ff832`, sobre `ce94ed4`). Reloj fijo 20/9/2026 (hora de Costa Rica) salvo donde digo otra fecha, Chromium 1194, `device_scale_factor` 2.

Los informes anteriores del adversario quedan en `adversario-pasada1-ronda1.md` (copia del `adversario.md` viejo) y `adversario-2.md`.

## Veredicto

**No encontré nada que bloquee.** El spec 6l A (F4 · Hoy A), B.2 (a) y la parte de Hoy de F2 · D2 están construidos punto por punto. Los números cuadran entre Hoy, la hoja del mes, Tu plan, Tu plata, el recibo y Deudas en los 6 ejemplos y en 6 casos más. Nada se sale de la pantalla a 320 px ni de noche. Las cuatro puertas miden 44 px y 17 px, son `<button>` y van a todo el ancho de su tarjeta. No hay texto bajo 14 px, ni `(?<`, ni claves sin par (797/797). No se quitó ningún assert ni ningún caso. Las cinco verificaciones nuevas de la pasada 2 fallan en `ce94ed4` y pasan ahora: lo comprobé corriéndolas yo.

Los tres bloqueantes de las rondas anteriores siguen arreglados:
- B1: después de pagar, Hoy muestra el pago que sigue.
- B2: v727 y v729 ya no se caen.
- B3: v710 corre entera.

Quedan 15 menores. Uno es nuevo de este paso y se arregla en una línea (M1). Los demás son decisiones, cosas que vienen de antes o cosas para la unión.

## Spec 6l, punto por punto

| Pide el spec | Estado | Evidencia |
|---|---|---|
| Lo grande es el pago que sigue: monto, nombre, «toca pagar el 22» | Está | `.focus-card .big` = `money(next.amount)` en los 13 casos de `adv-p3-A.json` (`big == next`). Ejemplo «Tarjeta cara»: ₡40,000 · Préstamo familiar · «Toca pagar el 22.» |
| Un solo botón «Ya pagué» | Está | Uno solo en la tarjeta. A 320 queda en la primera pantalla (394–446 px; la barra de pestañas empieza en 488), salvo cuando está la tarjeta del nombre (M7) |
| Rótulo «Tu próximo pago» | Está | `eb_next`. «Lo que sigue» solo sobrevive en la clave muerta `hero_pay_done` (M2) |
| Fila-puerta «¿Te cayó plata extra? ›» siempre visible mientras haya deuda (B.2 a) | Está | `#extraCard` cuando hay alguna deuda con saldo. Con todo en cero desaparece (`E_todas-cero`, `adv-p3d`) |
| Horas y «Te quedan ₡X hasta el 15» en dos tarjetas chicas con puerta | Está | `#hoursCard` («Ver deuda por deuda ›», escondida cuando se debe ₡0) y `#untilCard` («Ver de dónde sale ›») |
| Los dos estados de «Te quedan»: «No alcanza por ₡X» y «Agregá tus gastos básicos» | Está, el segundo con otras palabras | «Pago apretado»: «No alcanza por ₡43,000». Sin lo básico: «Anotá lo básico para ver cuánto te queda.», la misma frase de Tu plata, más «Anotar lo básico ›». Es el SUPUESTO 2 del constructor, con las palabras de G0 (M12) |
| La lista del mes a un toque («Ver los 4 pagos del mes ›») | Está | «Tarjeta cara»: «Ver los 4 pagos del mes · 2 ya pagados». La hoja `shMonth()` pinta las filas de `monthPayments()`, iguales a las de Tu plan en los 13 casos (diferencias [] en `cruce`) |
| Con una deuda, sin puerta a la lista | Está | La puerta a la lista no aparece. En su lugar va «Recordármelo en el calendario ›» (SUPUESTO 1), que no lleva a nada cuando esa deuda está en ₡0 (M1) |
| «Tus próximos pasos» solo cuando falta algo, y con un solo paso | Está | `slice(0,1)`. Los ejemplos completos no lo muestran. Sin lo básico, «Pago apretado» y el ejemplo de ₡48 M muestran un paso |
| Puerta única: 17 px, azul, flecha, 44 px, se toca la fila | Está en Hoy | 4 puertas en cada una de las 52 vistas (208): alto mínimo 44, letra 17 px, todas `BUTTON`, ancho igual al ancho útil de la tarjeta (diferencia máxima 0 px). Las otras «puertas» de Hoy son del carril 2 (M11) |
| Los números cuadran con Tu plata y el recibo | Está | Para cada caso, el número de «Te quedan» es el mismo que `money(freeCash())`, que `#moneyCard .big` y que el del recibo (`receipt has free: True`). El total de horas y la deuda cuadran con Deudas |
| La lista del mes sigue saliendo del motor | Está | La suma de `monthPayments()` es igual a `S.budget` en los 6 ejemplos (`mpSum == budget`). `v725test` `inv1_ok` da true en 7 escenarios |
| ¿Y si…? dice dónde está «Me cayó plata extra» | Está | ES: «…anotala en Hoy, debajo de tu próximo pago («¿Te cayó plata extra?»), así, una vez por deuda…». EN: «…log it on Today, under your next payment (“Did extra money come in?”)…» (`adv-p3-ysi-*.png`) |
| F2 · D2: tarjeta chica «¿Cómo te gustaría que te llame?», opcional, con «Ahora no», cuando no hay nombre; `nameAsked` para no repetir; Hoy se titula «Hola» | Está | 211 px a 320 y 186 a 390. La etiqueta mide 17 px, está en negrita y apunta al campo con `for=hName`. El campo mide 48 px. «Listo» y «Ahora no» van lado a lado (112×44 a 320). Enter guarda, «Ahora no» marca y no vuelve. `nameAsked` no viaja con el respaldo y no hace falta, porque el nombre tampoco viaja (`SH_KEYS`) |
| No quitar la pregunta de la bienvenida (carril 2) | Respetado | `renderOnb()` no cambió |

## Pruebas que corrí (en el worktree, valor por valor)

| prueba | resultado |
|---|---|
| `hoytest.py` | Exit 0, 40 true / 0 false. `orden` es H1 · lead · how · focus-card · extraCard · hoursCard · untilCard. `cards_order`, `month_list_in_sheet`, `after_pay_focus_shows_next`, `after_pay_tab_back_still_next`, `steps_after_cards_one_step`, `until_no_ess_ok` (Hoy y Tu plata dicen «Anotá lo básico para ver cuánto te queda.»), `tour_until_says_payday` y `settings_says_your_payday` dan true. Carretes alineados de día y de noche (0/0). Errores [] en todos los contextos |
| `v734test.py` | Exit 0, 41 / 0. `today_same_number`, `left_equals_freecash`, `receipt_same_number`, `debts_row_goes_to_today` y `no_overflow_320_dark` dan true. Errores [] |
| `v725test.py` | Exit 0, 92 claves true arriba (100 contando las anidadas), 0 false. `split_left_says_where` y `split_sum_names_door` dan true. `inv1_ok` da true y la suma es 520,000 en los 7 escenarios. Errores [] en los 17 contextos |
| `journey.py` | Exit 0, 12 / 0. `reminder_button` true. El .ics trae 3 eventos y 5 alarmas, con líneas ≤ 73 octetos. `toggle_failures` [], `errors` [] |
| `invariantes.py` | Exit 0. De i1 a i6 e i8 dan true, `i6_leaks` []. i18n: es 797 / en 797, ok. Deshacer: 6 → 5, saldo 9,200,000. Confirmación: {open: True, still: 3}. Recorrido: «Tu deuda, en horas de trabajo» → «Hasta que te paguen», `hidden` False. Errores [] |
| `nametest.py` | Exit 0, 30 claves true (32 con las anidadas), 0 false. `hoy_name_card_small_320` da {h: 211, fila: true, dentro: true, ancho: 320}. `hoy_name_card_saves`, `hoy_name_later_hides` y `hoy_name_later_sticks` dan true. `layout` [], errores [] |
| `botonestest.py` (320/360/390, día y noche) | Exit 0. Hoy no aparece en ningún ancho, o sea que no tiene nada fuera de pantalla ni cortado, tampoco a 320. Solo aparecen los dos controles permitidos de Ajustes y «Bola de nieve»/«Avalancha» a 390 en Deudas, que vienen de antes y son del carril 2. Errores [] |
| Extra: `v727test.py` | Exit 0, 79 / 0, errores [] |
| Extra: `v729test.py` | Exit 1: solo `tour_never_covers` da false. También da false en la base `59f6614` (`adv-log-base-v729.txt`), y medí la misma geometría del recorrido en la base (M10) |
| Extra: `v710.py` | Exit 0. 10 true. Los 9 `*_insurance_shown` en false son los esperados (hojas que no son de préstamo) y salen igual en la base. `layout_problems` [] |
| Extra: `wiztest.py`, `onbtest.py` | Exit 0. `layout_problems` [], errores [] |
| Extra: `margenestest.py` | Exit 0, sin false. **No mide la hoja nueva `shMonth`** (M9). En una copia con `shMonth()` agregada: pad 22/22, `fuera` [] y `anchos` [] en los 8 contextos (`p3logs/margenestest-con-shMonth.txt`) |
| Extra: `seguridadtest.py` | Exit 0. Todos los `*_hits` dan []. Los dos false (`1_cur_joined`, `5_clave_joined`) son los esperados: el plan malo no se conecta |
| Las pruebas nuevas de la pasada 2 contra la base `ce94ed4` | Fallan como deben: `hoy_name_card_small_320` {h: 366, fila: false}; `until_no_ess` «Falta anotar lo básico.» ≠ «Anotá lo básico para ver cuánto te queda.» (`p3logs/base-ce94ed4-*.txt`) |

Logs: `p3logs/*.txt`.

## ¿Se debilitaron pruebas?

No.
- `git diff ce94ed4..19ff832 -- pruebas/` agrega 23 líneas y quita 3.
- En `nametest`, `hoy_name_card` lee `label[for=hName]` en vez del `<strong>` que ya no existe. Verifica el mismo texto.
- En `v727test`, `payday_real_end` cambia los espacios que no se cortan por espacios normales antes de buscar «hasta el 30». Sigue exigiendo «hasta el 30» y que no aparezca «hasta el 31».
- Se agregan `hoy_name_card_small_320(_ok)`, `until_no_ess_same_as_tu_plata`/`until_no_ess_ok`, `split_left_says_where` y `split_sum_names_door`.
- La pasada 1 ya estaba revisada en `adversario-2.md` («¿Pruebas debilitadas? No») y no cambió.

## Cómo intenté romperlo

- **`adv-p3.py`, parte A.** 11 casos: el de siempre, «Tarjeta cara», «Muchas deudas pequeñas», «Hipoteca…», «Pago apretado», «Dos caminos», una deuda, sin lo básico, nombres larguísimos, un pago de ₡48 M y la tarjeta del nombre. «Tarjeta cara» y la tarjeta del nombre también en inglés. Cada uno a 430 y 320, de día y de noche: 52 vistas. En cada vista medí desbordes, letra bajo 14 px, puertas y el número grande contra el dibujo, y crucé los números con la hoja del mes, Tu plan, Tu plata, el recibo y Deudas. Resultado: 0 fuera, 0 chicos, 0 errores y todas las cifras iguales.
- **Parte C.** «Muchas deudas pequeñas» de noche: pagar desde Hoy hasta que no queda nada. El número grande pasa a la deuda siguiente. «N ya pagados» sube de 2 a 4. Tu plan dice «Ver los 4 pagos del mes», igual que Hoy. La suma se mantiene en ₡185,000. «Horas a casa» sube 159 → 165 → 171.
- **Parte D.** ¿Y si…? con ₡700,000, en español y en inglés: la frase dice dónde anotarlo.
- **Parte E.** Sin deudas, todas en cero, una en cero, el 30/9, el 1/10, el pago del mes en ₡1,000 y horas = 1. Sin errores ni desbordes (`adv-p3-E.json`).
- **`adv-p3b.py`.** La primera llegada de verdad (bienvenida → «Saltar» el nombre → 3 preguntas → Hoy) a 320, 390 y 430, de día y de noche, con el recorrido paso a paso. Repetí lo mismo contra la base `59f6614` (`p3-tourbase.json`).
- **`adv-p3c.py`.** El número grande con 7 y 8 cifras, en dólares, y un nombre de 43 letras sin espacios como próximo pago, en español y en inglés, a 320 y 360.
- **`adv-p3d.py`.** Una sola deuda que queda en ₡0 al pagarla, y después tocar la puerta del calendario.
- **Revisión de código.** Con el skill `code-review`, sobre los dos rangos del paso, solo leyendo. Encontró M1 y yo lo confirmé con Playwright.
- **Búsquedas.** Busqué las palabras que el spec quita: «Lo que sigue», «Vence», «pago a deudas», «Me cayó plata extra» y «Pagos de este mes». En pantalla quedan solo donde corresponde: el título de la hoja de plata extra y el de la hoja del mes. Busqué también `(?<` (0 en el archivo y 0 en el diff), claves sin par (797/797) y `esc()` en cada lugar nuevo con texto de la persona (`next.d.name`, filas e ids de `shMonth`; `wi_part` con `esc`).

## BLOQUEA

Ninguno.

## MENOR

**M1. La puerta «Recordármelo en el calendario» no lleva a nada cuando la única deuda queda en ₡0.** Es nuevo de este paso (sale del SUPUESTO 1). Lo encontró `code-review` y lo confirmé así:
- Reproducir: `adv-p3d.py`, una sola deuda de ₡150,000 sin interés. Se paga desde Hoy y queda `bal [0]`.
- Hoy queda en «Tu próximo pago · Todo lo de este mes está pagado · ₡168,000 en total… · Recordármelo en el calendario ›».
- Al tocar la puerta no baja ningún archivo y sale el aviso «Primero anotá tus deudas.».
- La persona acaba de terminar de pagar y la app le dice que anote deudas. La puerta promete algo que no hay detrás.
- El botón de la base hacía lo mismo en ese estado, pero estaba en la lista del mes, no en la tarjeta grande.
- Arreglo: `mp.length===1&&live` en `listDoor` (`app/index.html`, `vToday()`).
- Captura: `adv-p3-una-en-cero-recordatorio-390-light.png`.

**M2. Quedan claves muertas que dejó este paso.**
- `until_body` («Libres después de lo básico…») y `until_gap` («Es lo que falta este mes… Tocá para ver de dónde sale.») ya no se usan, ni en ES ni en EN. Solo aparecen sus definiciones.
- En la base las usaba `vToday()`.
- El constructor borró `until_missing` y `extra_btn` por la misma razón, pero no estas dos.
- `hero_pay_done` («Lo que sigue: …») ya estaba muerta desde antes.
- Quitarlas no rompe la paridad.

**M3. Sin lo básico, Hoy pide lo mismo dos veces.**
- La tarjeta «Hasta que te paguen» dice «Anotá lo básico…» con su puerta, y «Tus próximos pasos» dice «01 Lo básico · Casa, comida, pasajes y recibos…» (`adv-p3-hoy-sinbasico-430-light-todo.png`).
- Viene de antes: en la base salían las dos.
- Con «una cosa por pantalla» se nota más. Propuesta para Wilmer: que el paso «ess» no salga en Hoy cuando la tarjeta ya lo pide.

**M4. En «Pago apretado» el único paso choca con lo de arriba.**
- Debajo de «No alcanza por ₡43,000», el único paso dice «Empezá tu ahorro de emergencia · Aunque sea poquito…» (`adv-p3-hoy-tight-320-light-todo.png`).
- El orden de `stepsList()` viene de antes. Con `slice(0,1)` ahora es lo único que se sugiere. Es una opinión: decide Wilmer.

**M5. A 320, el número grande toca el dibujo.**
- Con un pago de 7 cifras (₡1,250,000, una cuota de hipoteca normal), la caja del número se mete 9×17 px en la del dibujo. El último 0 toca el alféizar (`adv-p3-grande-1.25M-320-dark.png`).
- Con 8 cifras se mete debajo de la ventana (`adv-p3-hoy-enorme-320-dark-abrir.png`).
- A 360 no pasa. No se sale de la tarjeta (`white-space:nowrap`, `scrollWidth` 320). Es cosmético.

**M6. «Toca pagar el 15.» con una fecha que la persona no dio y que ya pasó.**
- La deuda de la bienvenida nace con `due:15` fijo (`onbFinish`). El 20/9, la primera pantalla grande dice «₡180,000 · Todas mis deudas · Toca pagar el 15.» (`adv-p3-primera-llegada-ahora-no-320-light.png`).
- En general, un pago vencido no dice que está vencido: el 30/9 dice «Carro · Toca pagar el 20.» (`adv-p3-hoy-fin-mes-320-dark.png`).
- Viene de antes (la base decía lo mismo en letra más chica). Con Hoy A es lo más grande de la pantalla.
- Va para Wilmer y para F2 (carril 2), no para este paso.

**M7. Con la tarjeta del nombre arriba, «Ya pagué» no sale en la primera pantalla a 320.**
- A 320×568, el primer día «Ya pagué» queda en 623–675 px (`A_nombre-320-*`). A 430 sí se ve.
- «Listo» es azul lleno, igual que «Ya pagué». Tocado por reflejo con el campo vacío, cierra la tarjeta para siempre. Hace lo mismo que «Ahora no», y el nombre se puede poner en Ajustes.
- Es el SUPUESTO 3 del constructor y es defendible. Si Wilmer quiere bajar el riesgo: «Listo» suave o apagado mientras el campo esté vacío.

**M8. La tarjeta del nombre no es solo de la primera llegada.** Sale cada vez que se abre Hoy hasta que la persona la conteste. Me parece bien (ignorarla no es lo mismo que «Ahora no»), pero el informe del constructor no lo marca como supuesto.

**M9. `margenestest.py` no mide la hoja nueva «Pagos de este mes».** `botonestest` sí. En una copia con `shMonth()` agregada pasa: pad 22/22, nada fuera ni angosto en SE, 14, Pro Max y 320, de día y de noche. Hay que agregarla en la unión.

**M10. El recorrido a 320×568 deja lo iluminado casi debajo de la barra de pestañas.** En los pasos 1 y 3, `#hoursCard` y `#untilCard` empiezan en 455 px y la barra está en 488. En el 2 se ve media fila de «Ya pagué» (`adv-p3-recorrido-nombre-320-light-1.png`). En la base `59f6614` la geometría es la misma (`p3-tourbase.json`, `adv-p3-BASE-recorrido-*`). Es el `tour_never_covers` de v729, del carril 2 (F2).

**M11. En Hoy quedan dos «puertas» con otro aspecto:** «¿Cómo funciona esta pantalla?» (subrayado de puntos) y las filas de «Tus próximos pasos» (›, chico y gris). La puerta única en toda la app es del carril 2. En la unión tiene que quedar una sola clase (`.puerta` aquí y `.door` allá, como dice el constructor).

**M12. Hay textos fuera de la letra del spec que esperan aprobación** (regla 1):
- `plan_split_sum` («Es la misma lista que abrís en Hoy con «Ver los {n} pagos del mes».»)
- `plan_split_sum_one`
- `plan_split_left` («…en Hoy, con «¿Te cayó plata extra?»»)
- «Anotá lo básico para ver cuánto te queda.» en Hoy, en vez de «Agregá tus gastos básicos»

Los cuatro son correctos (arreglan frases que Hoy A dejó apuntando a cosas que ya no están a la vista). Hay que listarlos para Wilmer y anotarlos en el spec en la unión.

**M13. Sin deudas o con todas en cero, la tarjeta dice «Tu próximo pago · Todo lo de este mes está pagado».** Sin deudas dice además «₡0 en total». No se celebra. Viene de antes y ya lo anotaron las rondas anteriores.

**M14. `stepsList()` calcula `mp`, `pend` y `mi` y no los usa** desde que se quitó el paso «pay». Llama a `monthPayments()` para nada. Es limpieza.

**M15. `cleanName` no junta los espacios del medio:** «ana    maría» queda «Hola, ana    maría». Viene de antes y ya se había anotado.

## Otras verificaciones

- **Inglés.** Hoy completo sin nada en español salvo los nombres de las deudas: «Your next payment · ₡40,000 · Préstamo familiar · Due on the 22nd. · I paid · See the 4 payments this month · 2 already paid · Did extra money come in? · Your debt, in hours of work · at ₡6,936 per hour of work · Hours home · See debt by debt · Until payday · You have ₡93,750 left until the 15th · See how it adds up».
- **Nombres largos.** Un nombre de 43 letras sin espacios como próximo pago se parte dentro de la tarjeta, sin salirse, en ES y EN a 320 y 360 (`adv-p3-grande-nombre-sin-espacios-*`). Un nombre de 88 caracteres en la hoja del mes va en tres renglones (`adv-p3-hojames-largo-320-dark.png`).
- **Dólares.** «$1,041» sin desborde.
- **Errores de consola.** [] en todos los contextos de mis scripts.
- **Commits.** Los 7 de la pasada 2 y los 11 de la pasada 1 terminan con las dos líneas pedidas y no nombran ningún modelo en el texto.

## Capturas y salidas (en esta carpeta)

| Archivos | Qué tienen |
|---|---|
| `adv-p3-hoy-{siempre,cards,cards-en,small,house,tight,split,una,sinbasico,largo,enorme,nombre,nombre-en}-{430,320}-{light,dark}-{abrir,todo}.png` | Hoy en todos los casos. En las «-todo» la barra de pestañas sale cruzada por ser captura de página entera: es la barra fija, no un defecto |
| `adv-p3-hojames-*.png` | La hoja del mes |
| `adv-p3-hoy-{sindeudas,todas-cero,una-cero,fin-mes,oct-1,presupuesto-bajo,sin-salario-horas}-320-dark.png` | Los casos de la parte E |
| `adv-p3-recorrido-nombre-*`, `adv-p3-primera-llegada-*`, `adv-p3-BASE-*` | La primera llegada y el recorrido, y lo mismo en la base |
| `adv-p3-grande-*` | El número grande y los nombres largos |
| `adv-p3-ysi-{es,en}.png` | ¿Y si…? con plata extra |
| `adv-p3-una-en-cero-*.png` | M1 |
| `adv-p3*.py`, `adv-p3-{A,BCD,E}.json`, `adv-p3b.json`, `adv-p3c.json`, `p3-tourbase.json`, `p3logs/` | Scripts y salidas |

## Skills (regla 11)

- **`code-review` (usado).** Corrió sobre `59f6614..c8cb991` y `ce94ed4..19ff832`, solo `app/index.html` y `pruebas/`, sin tocar archivos. Quedó fuera lo que hace después: no apliqué arreglos (`--fix`) ni publiqué comentarios, porque aquí solo informo. Su único hallazgo es M1, confirmado.
- **No aplicaban:** `artifact-design`, `dataviz` y `docs`, porque el entregable es un .md que pidió el flujo, no una página ni un documento para compartir. Tampoco los de Office ni `simplify`, que aplica cambios y el spec 6l E lo deja para la unión.

## Cómo llegué aquí

- **Qué supuse.** Que «Try again» volvía a correr el paso y que mi trabajo era atacar lo que hay en `19ff832` completo, no solo la pasada 2. Por eso volví a cruzar todo el spec y no solo los siete commits nuevos. También supuse que lo que ya fallaba en la base (el recorrido a 320, `due:15`, «Todo pagado» sin deudas) no es de este paso. Esa división la saqué midiendo la base, no confiando en el informe.
- **Qué pesé más.** Lo que puede romper la confianza en los números: que Hoy, la hoja, Tu plan, Tu plata y el recibo digan lo mismo, porque la matemática es la regla 10. Después, lo que el spec escribe literal (un botón, la puerta a plata extra, una deuda sin lista, la tarjeta chica). Y después, lo que una persona toca en el primer minuto. Por eso corrí la bienvenida real y no solo estados armados.
- **Dónde tengo dudas.**
  - Todo es Chromium: en el iPhone la letra y la barra de pestañas instalada pueden mover los 455/488 px del recorrido y el roce del número con el dibujo.
  - M3, M4 y M7 son opinión de diseño, no fallas.
  - No corrí `synctest`, `syncfix`, `achtest`, `stktest`, `v740test` ni las del presupuesto: el paso no toca respaldo, logros, stickers, casa ni presupuesto (busqué `nameAsked` en todo el código y solo vive en Hoy, Ajustes y `loadDemo`).
- **Sesgos.** Soy el mismo modelo que construyó el paso y que hizo las rondas anteriores del adversario. Eso me empuja a dar por bueno lo que ya revisé. Para compensar, volví a medir todo desde cero con scripts nuevos, comparé contra la base en vez de contra el informe, y le pasé el código a `code-review`. El único hallazgo nuevo de verdad (M1) salió de ahí y no de mí, lo que dice algo de mi punto ciego: me fijo más en lo visual que en los estados raros de la lógica.
