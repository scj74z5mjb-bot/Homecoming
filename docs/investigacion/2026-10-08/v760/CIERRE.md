# CIERRE · v7.60

> **Nota del 8 oct (después de este cierre):** la regla 2 y el punto 1 de «Necesita a Wilmer» quedaron viejos. P8 b pasó a todas las monedas (9f72bc7): la restricción a colones venía del guion, no de Wilmer. Wilmer decidió los puntos 2–5 con fotos (spec, «Decidido en el cierre de v7.60»). La regla 3 de M se corrigió en el spec (céntimos al tocar el campo). (`proto/v760`, base `proto/v759` @ 46f5f1d)

Worktree `/home/user/Homecoming/.claude/worktrees/v760`. Todo con commit y push a `origin/proto/v760`. No toqué `main`, `claude/dreamy-faraday-wt46rh`, `proto/l-cambiar` ni `beta-prueba`; no abrí ningún `.xlsx`; no imprimí la línea `const WEBP=`; no hay nombres de modelos de IA en archivos. **El spec no se tocó** (vive en otra rama): las reglas de abajo se pegan en 6l S / 6l U cuando Wilmer dé el visto bueno. `app/sw.js` y `app/presupuesto.html` no cambiaron en esta ronda.

**Veredicto:** se puede probar en el enlace de prueba aparte, **nunca** en el que Wilmer ya usa. Esta ronda arregló un defecto real (teclado que compone los dígitos) y cerró un hueco de pruebas. Lo demás que encontraron los tres revisores es texto o decisión de Wilmer: está abajo, con opciones, sin tocar.

## Commits (46f5f1d..HEAD)

| hash | qué |
|---|---|
| 525df29 | `v760test.py` (20 casos) + guía + crítica (del constructor; contra v7.59: 39 FALLA, 0 PASA) |
| b7b0aad | **M** (6l M + 6l S P8 b): coma de miles al escribir en los 23 campos de monto |
| ebe21d5 | **A (Deudas):** solo compras a cuotas con plata de más → solo la parte cierta de la frase, sin «Cuál va primero» ni «¿Por qué este orden?» |
| b17859e | **A (Armá tu plan):** con solo compras a cuotas no pregunta «¿Cuánto más podés pagar?» (1→3 y 3→1) |
| 17aadc4 | **C:** `plan_cuo_zero` «Primero {name}, la más pequeña. Ninguna cobra intereses.» / «First {name}, the smallest. None charge interest.» |
| 2fd982e | `.btn { text-align:center }` |
| ce8aa8b | caché `homecoming-v7.60` (`app/sw.js`) |
| e4c98d0 | `journey.py` al día con M |
| **4068d1e** | **esta ronda:** `pruebas/v760fix.py` + línea en CLAUDE.md. Escrita antes del arreglo: ime-01/02/03/06/08 FALLAN contra e4c98d0 |
| **c13050d** | **esta ronda, H2:** un teclado que compone los dígitos ya no duplica el número (`app/index.html`, +8 −4 líneas) |
| **a541565** | **esta ronda:** ime-07 (el orden de los eventos al confirmar) e ime-08 (la bienvenida); solo pruebas |

El commit de caché **no** es el último de la rama (después van `journey.py` y esta ronda). El caché sigue en `homecoming-v7.60`: no lo subí porque lo que cambió después es de la misma versión v7.60 y, según `sw.js`, la app se vuelve a bajar cuando cambia su ETag (regla 3 de CLAUDE.md pide subir el caché por versión, no por commit; en v7.59 se hizo igual). Si v7.60 ya se abrió en un iPhone, no comprobado que la copia nueva llegue sin subir el caché.

## Qué arreglé y qué no, hallazgo por hallazgo

**Adversario**
- **H1 · P8 b solo en colones** · **no tocado: decide Wilmer** (abajo, 1). Lo fija `v760test` m-03/m-04 y lo pidió la tarea, así que no es un arreglo mecánico.
- **H2 · composición de teclado duplica dígitos** · **arreglado** (c13050d). Reproducido con CDP (`Input.imeSetComposition` + `Input.insertText`): «1234» quedaba «12,341,234»; en la bienvenida el borrador guardaba 520052000520000500000. Mientras el navegador dice `isComposing` el campo no se toca; la coma se pone en `compositionend` o, si no llega, al salir del campo (`focusout`). Casos ime-01..08. **No comprobado en un teclado real de Android, ni en Safari, ni en iPhone.** Costo conocido: en un teclado que no cierra la composición hasta salir del campo, la coma aparece al salir.
- **H3 · ceros a la izquierda a la vista («050,000», «01,500»)** · **no tocado: decide Wilmer** (abajo, 4). Ya se veía «050000» en v7.59; con la coma, «01,500» se puede leer como 1,5. Es a propósito (IBAN de 20 dígitos, V750-5).
- **H4 · A deja frases que contradicen P2 b** · **no tocado: texto, decide Wilmer** (abajo, 3). La decisión del 8 oct dice «con plata de más», «Deudas» y «Armá tu plan no pregunta»; lo construido la cumple al pie de la letra.
- **H5 · «la más pequeña» es falso si el préstamo al 0 % es mayor que las cuotas** · **no tocado**, el texto lo eligió Wilmer (abajo, 5).
- **H6 · «¿Por qué este orden?» también se esconde** · **no tocado: decide Wilmer** (abajo, 2).
- **H7 · proceso:** (a) los 8 commits de la construcción y los 3 míos llevan en `Co-Authored-By` el modelo que realmente los hizo, que es el que fija la atribución de la sesión; la tarea pedía otro nombre. Reescribirlas toca la historia ya publicada: lo decide quien orquesta, no lo hice. (b) El caché no es el último commit (arriba). (c) Las reglas nuevas viven aquí, no en el spec (abajo, para pegar). (d) `revisor-entrega` y `revisor-iphone` no se pudieron lanzar desde el constructor; el `revisor-iphone` corrió después (abajo) y al `revisor-entrega` lo sustituyen la revisión de código (skill `code-review`, dos pasadas), los mutantes y esta lectura.

**Revisor de entrega**
1. **Con solo compras a cuotas queda «Primero Ropa, la más pequeña. Queda en cero en unos 3 meses.»** · **reproducido** (Ropa ₡60,000 con cuota ₡20,000 y Tele ₡100,000 con cuota ₡50,000, presupuesto ₡100,000: Tele termina en 2 meses) · **no tocado: decide Wilmer** (abajo, 3). En Armá tu plan, paso 5, queda «Tu plan empieza por Ropa». El cierre de v7.59 (punto A) cuenta esa línea entre las que «dicen otra cosa»; la decisión de Wilmer dice «la parte cierta de la frase» y no se sabe si la incluía.
2. Las dos decisiones pendientes (H6 y P8 b en otras monedas) · abajo.
3. **Las pruebas pueden fallar** · el hueco que señaló (escribir o pegar «18000» sobre «18,000» sin que `v760test` lo vea; solo `v750-5` lo veía) **está cubierto**: `v760fix.py` fill-01, Chromium y WebKit; falla con el mutante `del=true` (`const del=/^delete/.test(kind)` sin mirar el `inputType`).
4. `tuitest` u15 en WebKit era inestable antes de v7.60 · **sin tocar**, fuera del alcance (abajo, la suite).
5. Textos y reglas, bien.
6. Menores: faltaba «no comprobado en el visor de claude.ai» y «Cómo llegué aquí»: están al final. Regla 11: abajo.

**Revisor del iPhone** · limpio. Las dos cosas de gusto que dejó vienen de antes de v7.60: a 320×568 el botón «Más abajo» tapa el final del texto en la primera vista («Acro[ss]» en Deudas, «Tus pago[s]» en el paso 5), y a 320 en inglés «Each month, in total» se parte en dos líneas. Recomendado: mirar en el iPhone antes de cambiar nada (igual que F del cierre de v7.59).

**Segunda lectura de código** (skill `code-review`, nivel alto, sobre `46f5f1d..proto/v760`; la primera pasada leyó otro árbol y sus hallazgos no tocan v7.60):
- «Armá tu plan se salta el paso 2 pero no reinicia `wiz.more`»: si alguien escribió lo de más con una tarjeta y después deja solo compras a cuotas, el monto queda en el presupuesto y en la fila «Lo de más» del paso 5. **Es de la misma familia que H4** (abajo, 3); no lo toqué.
- «Otras pantallas siguen ofreciendo lo de más con solo cuotas» (Cambiar mi pago, la fila «Lo de más» de Tu plan, ¿Y si…?): H4, abajo.
- «`amtIn` con 20 decimales muestra el ruido de coma flotante; `wizFill` pasó de `fmtIn` a `amtIn`»: **visto, no tocado**. Los saldos que calcula la app se redondean con `cents()` y lo que se escribe tiene a lo sumo dos decimales (pegar «123.125» se lee 123125), así que ningún camino normal guarda 3 decimales; solo un archivo o respaldo hecho a mano. La regla «el campo muestra el dato completo» (v750-4) es del constructor.
- «`amtNorm` copia la normalización de `numS`»: cierto; hoy no se vieron diferencias (m-08 y los 62 textos pegados del adversario). Si alguien cambia una, tiene que cambiar la otra: queda anotado como regla 13.
- «`compositionend` antes del último `input` deshace la coma»: **era cierto en un orden de eventos** (si `beforeinput` guardó «1234» antes de `compositionend`); el arreglo ya anulaba `_bv` y **ime-07 lo prueba** con los tres órdenes (falla en Chromium si se quita esa línea; en WebKit ese tipo de evento se lee como pegado y ya era seguro).
- «`ime-*` solo cubren un campo»: se agregó ime-08 (bienvenida). El oyente es uno solo para los 23 campos.

## La suite

(Nota del 8 oct, de quien orquesta: esta sección quedó sin llenar en el cierre. La suite de la ronda de arreglos corrió sobre c13050d (`build760/fix/outSuite`): 38 programas, todos con código 0 salvo `v758test` p20 (spec viejo en la rama, esperado); no llegó a correr paso3test, primerusotest, ttxttest, v758b, v759fix, modelosindependientes, tuitest ni v760fix. La suite completa se corre otra vez sobre la versión final, unida en `beta-prueba`.)

## Reglas que salieron al construir (para pegar en el spec; esperan el visto bueno de Wilmer)

**M**
1. El punto o la coma que se toca es el decimal, con dos números como máximo, y nunca se agrega «.00». Si ya hay decimal, o el signo partiría un número con más de dos cifras a su derecha, no hace nada.
2. **P8 b se aplica hoy solo en colones** (₡): tres números después del punto o la coma son miles («520.000» y «2.500.000» quedan 520,000 y 2,500,000; «1,50» y un 0 queda 1,500). Con $, €, £ y MX$ el tercer decimal no entra («1,50» y un 0 sigue 1.50; «1,505» queda 1.50 y el 5 se pierde). **La respuesta de Wilmer (P8 b) no distingue moneda; la restricción vino de la tarea. Pendiente (abajo, 1).**
3. Si el campo **abrió con céntimos** (un dato guardado como 100,000.75 en colones, por ejemplo después de cambiar el símbolo desde dólares), el punto sigue siendo decimal en ese campo; si no, un 5 al final lo volvería 100,000,755. (Se mide con `defaultValue`: un campo que se redibuja con «12.5» a medias, por ejemplo al cambiar de idioma en la bienvenida, queda con P8 b apagado hasta que se redibuje otra vez.)
4. En colones, `1500.505` (cuatro cifras, punto, tres) queda 1,500,505: es lo que exige «2.500.000» → 2,500,000, porque el campo ya puso la coma después de «2.500».
5. Lo que entra de un golpe (pegar, dictar) se lee como `num()` (que no cambió): «1.234,56» queda 1,234.56; «1.5000» queda 1.50; «1.500» queda 1,500 **en todas las monedas**; los invisibles de WhatsApp y Android no llegan al campo (se leen igual). Pegar un trozo con separador en medio de un número ya escrito corta lo que sigue.
6. Borrar el punto borra los decimales; Borrar o Suprimir sobre una coma de miles se lleva también el número de al lado (el cursor no se queda trabado). **Solo con un `inputType` de borrado**: escribir o pegar «18000» sobre «18,000» es otra cosa (v760fix fill-01).
7. **No se quitan los ceros de la izquierda**: un IBAN pegado con 20 dígitos tiene que seguir contando 20 (V750-5 y el tope de 20 dígitos de «Ya pagué»). Un punto que queda al final se quita al salir del campo. (Pendiente: quitar un cero solo cuando se teclea un dígito sobre un campo que vale exactamente «0»; abajo, 4.)
8. El campo muestra el dato **completo, sin redondear** (400,000.125); «Guardar sin tocar» no lo cambia (v750-4). Lo que se escribe a mano sí tiene dos decimales como máximo.
9. **WebKit no dispara `change` al salir de un campo cuyo valor se reescribió en `input`** (comprobado con `pruebas/v760-chg/t.py` y con un mutante): la app dispara `change` ella al salir si el valor cambió. En Safari real: no comprobado. Dos `change` seguidos no hacen daño (los que existen ponen valores absolutos).
10. Lista de campos: `data-amt` en 23 ids (`onbIn`, `agui`, `pTotal`, `pInt`, `pIns`, `xAmt`, `dBal`, `dMin`, `dIns`, `bAmt`, `wAmt` en «plata de más» y «plata inesperada», `fAmt`, `yAmt`, `eEss`, `sSal`, `sEss`, `sFund`, `wBal`, `wMin`, `wIns`, `wBudget`, `wFund`, `wMore5`). Quedan fuera: tasa, día de pago, cuotas que faltan, horas, % de aumento. `inputmode="decimal"` en todos los de monto.
11. **(esta ronda) Teclado que compone.** Mientras `isComposing` es verdadero el campo de monto no se toca; la coma se pone en `compositionend` o, si no llega, al salir del campo. El texto de antes se guarda al empezar la composición y se anula al terminar, así el último `input` (que en Safari llega después de `compositionend`) no ve «1234» contra «1,234» y no deshace la coma. Reescribir el campo a media composición pierde la composición y duplica el número.
12. **(esta ronda) El valor de lo guardado no se reformatea:** `num()`, `numS()`, `fmtIn`, `plainIn`, `okFile`, `okShared`, `edited()` y `money()` son idénticos byte a byte a v7.59 (el adversario comparó línea por línea). M vive solo en lo que se escribe a mano.
13. **(esta ronda) `amtNorm` (lo pegado en un campo) y `numS` (lo que se lee al guardar) normalizan igual;** si se cambia una regla en una, se cambia en la otra (`v760test` m-08 las compara).

**A**
14. «Solo compras a cuotas» = toda deuda con saldo es una compra a cuotas. Una tarjeta ya pagada (saldo 0) no cuenta; «Faltan de anotar» sí cuenta como deuda que recibe lo de más, así que con ella no cambia nada.
15. Se esconde el orden («Cuál va primero» y sus botones) aunque no haya plata de más: con solo cuotas el orden nunca cambia nada. La frase nueva solo sale con plata de más porque solo ahí existe.
16. **Se esconde también «¿Por qué este orden?»** Viene de la versión recomendada de `CIERRE.md` (A1) del cierre de v7.59, no de la decisión de Wilmer (que nombra solo «Cuál va primero»); `v760test` a-02b lo exige. Pendiente (abajo, 2).
17. En Armá tu plan el paso 5 no cambia: «Lo de más» y su «Cambiar» siguen. Un borrador que llegue al paso 2 con solo cuotas sigue de largo al 3. «Paso 1 de 4» va seguido de «Paso 3 de 4».

**C**
18. La condición no mira el tipo: la única deuda con saldo que no es compra a cuotas, con tasa 0 y sin «No la sé», más una o más compras a cuotas con saldo. Una tarjeta al 0 % cuenta igual; el camino por la más cara da la misma frase. Con tasa de verdad, «No la sé» o sin compras a cuotas, la frase de siempre se queda.

## Filas para el registro de errores (docs/ESTADO.md 7b)

| Fecha | Error | Patrón | Regla o candado |
|---|---|---|---|
| 8 oct | Un teclado que compone los dígitos duplicaba el número («1234» → «12,341,234»; la bienvenida guardaba 520052000520000500000) | Reescribir el valor de un campo a media composición; las 12 pruebas de M escriben con `keyboard.type`, que nunca compone | `isComposing` → el campo no se toca hasta `compositionend` o el `focusout`; `v760fix.py` ime-01..08 (CDP `Input.imeSetComposition`). **No comprobado en un teclado real** |
| 8 oct | La regla «Borrar sobre una coma se lleva el número de al lado» corría también al escribir o pegar el mismo número sin la coma: «18000» sobre «18,000» quedaba «1,000» (Ya pagué con póliza guardaba 1,000) | Detectar un borrado por la diferencia de textos, sin mirar `inputType`; las pruebas de M escriben tecla a tecla y ninguna pega encima de un campo ya formateado | La regla corre solo con `inputType` «delete…»; `v760fix.py` fill-01 (falla con el mutante `del=true`) |
| 8 oct | Quitar los ceros de la izquierda dejaba pasar un IBAN de 20 dígitos (19 tras el cero) | Normalizar un campo borra la información que otra regla usaba | No se quitan ceros (V750-5) |
| 8 oct | `journey.py` quedó con `typed_value_kept: false` y salió con código 0 (rojo entre b7b0aad y e4c98d0) | Una prueba que solo imprime no avisa | Comparar la salida de toda la suite contra la de la versión anterior; leer cada valor |
| 8 oct | `qtest` q38/q39 fallan en una copia sin `.git` («no hay versión anterior») | La prueba lee la historia de git | Las copias de la suite llevan el archivo `.git` del worktree y `arte/aprobadas` |
| 8 oct | Con solo compras a cuotas y plata de más, A dejó frases que dicen lo contrario de P2 b: «Primero Ropa, la más pequeña…» (falsa si otra cuota termina antes), «Si algún mes podés pagar más, vas a terminar antes», «Cambiar mi pago» pregunta cuánto más, la fila «Lo de más», ¿Y si…? | Se aplicó la decisión a la frase nombrada y no se leyó cada frase de la pantalla en el caso extremo (mismo patrón que la fila del 7 oct de v7.59) | **Abierto, espera decisión de Wilmer.** Regla: cuando una decisión esconde algo en un caso, se abre cada pantalla en ese caso (Deudas, Tu plan, Armá tu plan 1–5, Cambiar mi pago, ¿Y si…?) y se leen todas las frases, no solo la nombrada |
| 8 oct | Los trailers `Co-Authored-By` de los commits no coinciden con los que pidió la tarea | La tarea computada y la atribución de la sesión piden nombres distintos | El guion y la atribución de la sesión se ponen de acuerdo antes de lanzar; no se reescribe historia publicada |

## Necesita a Wilmer (corto)

1. **P8 b en dólares, euros y libras (importante).** Hoy, con $, €, £ y MX$, escribir «1,500» o «45,000» deja 1.50 y 45.00 (el tercer número no entra, parece una tecla muerta); v7.59 leía 1500 y 45000. Pegar sí da el valor correcto, así que pegar y teclear no coinciden. Tu respuesta P8 b («tres números después del punto o la coma son miles») no distingue moneda.
   - **a (recomendada):** P8 b en todas las monedas. Un tercer decimal nunca es válido, así que no le quita nada a nadie; se pierde solo «1,50» + un 0 = 1.50 (ya se perdió en colones). Cambian m-03 y m-04.
   - b: dejarlo como está (solo colones).
   - c: dejarlo, pero que el campo se sacuda al rechazar el tercer número.
2. **«¿Por qué este orden?» con solo compras a cuotas.** Se esconde junto a «Cuál va primero» (A1 del cierre de v7.59); tu decisión nombra solo «Cuál va primero». **a (recomendada):** que se quede escondida (explica dos botones que no están). b: dejarla.
3. **Otras frases con solo compras a cuotas** (todas dicen o piden algo que P2 b dejó sin efecto; los números están bien):
   - «Primero Ropa, la más pequeña. Queda en cero en unos 3 meses.» (Deudas) y «Tu plan empieza por Ropa» (Armá tu plan, paso 5): falsas si otra cuota termina antes (Tele: 2 meses).
   - «Si algún mes podés pagar más, vas a terminar antes.» (con lo de más en 0).
   - «Cambiar mi pago» pregunta «¿Cuánto más podés pagar cada mes…?»; la fila «Lo de más» (Tu plan y paso 5) y ¿Y si… «pagar más» siguen; un monto escrito antes con una tarjeta (`wiz.more`) queda en el presupuesto.
   - «Paso 1 de 4» y luego «Paso 3 de 4».
   - **a (recomendada, mínima):** esconder la línea «Primero …» y «Tu plan empieza por…» solo con solo cuotas (no hay texto nuevo) y poner en la frase de lo de más en 0 solo su primera mitad («Pagás ₡70,000 al mes: justo lo necesario.»; una clave nueva ES/EN). b: además esconder «Cambiar mi pago»/«Lo de más»/«pagar más» (más cambio visible). c: dejar todo para después de la beta.
4. **Ceros a la izquierda a la vista** («050,000», «01,500» en los campos que traen «0»). **a (recomendada):** quitar el cero solo cuando se teclea un dígito sobre un campo que vale exactamente «0» (lo pegado y el IBAN no cambian). b: dejarlo (en v7.59 era «050000»).
5. **«la más pequeña» con un préstamo al 0 % mayor que las cuotas.** Elegiste la frase corta; es falsa en ese caso. a (recomendada): dejarla y mirarla en la beta. b: «…la más pequeña sin contar las compras a cuotas» (la que propuso el cierre de v7.59).
6. **De gusto, de antes de v7.60:** «Más abajo» tapa el final del texto a 320×568; «Each month, in total» parte la línea a 320 en inglés. Recomendado: mirar en el iPhone antes de cambiar nada.
7. **Cosas de M que el constructor ya dejó pendientes:** (regla 16) ya arriba; (regla 4) en colones `1500.505` da 1,500,505; (probar en iPhone, 2 minutos) escribir 520000 en la bienvenida (la coma tecla a tecla y el cursor), borrar en medio, pegar «520.000», salir del aguinaldo y ver que se guarda, y, si tenés un teclado distinto al de Apple en un Android, escribir 1234567 en «Ya pagué».

## No comprobado
iPhone real, Safari instalado, Android y teclados con composición reales, el visor de claude.ai, personas. WebKit solo el de Playwright. La composición se simuló con CDP en Chromium y con eventos escritos a mano (también en WebKit). El orden real de los eventos de Safari (`compositionend` antes del último `input`) es lo que recuerdo del estándar y de lo que se sabe de Safari, no algo que viera. Rendimiento del formateador en un teléfono: no medido.

## Skills (regla 11)
Cargué `code-review` (dos pasadas; la primera leyó otro árbol por el directorio de trabajo y se descartó, la segunda con la rama y los archivos de la app). No aplicaban: `dataviz`, `artifact-*`, `docs` y los de documentos (no hay página, gráfico ni documento para otros; este informe es para el guion y para Wilmer). `simplify` solo mira calidad y el arreglo es de 8 líneas: no lo corrí.

## Cómo llegué aquí
- **Qué supuse:** que «arreglá lo real y dentro de lo aprobado» deja fuera todo lo que cambia un texto, un comportamiento que Wilmer no vio o una decisión que los revisores marcaron para él; por eso solo toqué H2 y las pruebas. Supuse que `isComposing` y `compositionend` existen en los navegadores de los teléfonos (Chromium y WebKit sí; Safari de iOS: no comprobado).
- **Qué pesé más:** que un arreglo invisible (no cambia ningún texto ni número cuando escribís tecla a tecla) tiene poco riesgo, y que una prueba que no puede fallar no vale: cada caso nuevo se vio fallar con la versión anterior o con un mutante.
- **Dudas:** (1) si un teclado real compone los dígitos de un campo `inputmode="decimal"`; si no lo hace, el arreglo no se nota; si lo hace sin cerrar la composición, la coma sale al salir del campo. (2) Si «Primero Ropa…» entraba en lo que Wilmer decidió: lo leí estricto. (3) Si conviene subir el caché.
- **Sesgos posibles:** de confirmación (escribí las pruebas del arreglo yo mismo; las cuatro mutaciones las inventé yo); de anclaje en la lista de los revisores (no busqué otros defectos de M más allá de lo que me dieron y de la segunda lectura de código); de optimismo con los eventos de Safari.
