# Crítica del plan A (arreglos 1–11 y 4b) contra `proto/l-cambiar` @ 475c08b (v7.55)

Cómo lo comprobé: copia de la app en `plan-lista/trabajo-critA/app` (idéntica a la del worktree, `cmp`), servida en un puerto al azar, Chromium 1194, reloj fijo. Corrí los scripts del plan (`p1`, `p1b`, `p29`, `p4`, `p6`, `p7`, `p8`, `p11`) y escribí los míos: `c1.py` (todas las pantallas y hojas con la deuda de la bienvenida), `c5.py` (5, 3 y 4a, que el plan no reprodujo con script), `c8.py` (hoja y formulario de cuotas en A8) y `c11.py` (empates y «No la sé»). El diccionario lo saqué con node a `i18n.json` (860 = 860). Leí el spec 6l completo (F, K–R), ESTADO §6 y §9, la SINTESIS, los adversarios (nombres, una-cosa, cuotas, recorrido), las maquetas, el plan B y las imágenes A1–A11, D5 y D7. Nada probado en iPhone.

## Lo que el plan tiene bien (comprobado)
- **Los 11 siguen pasando en 475c08b.** 1: «Tu cuota», «cuota ₡150,000 · 20%», «Tu cuota es…», «Cuota del mes», «Póliza al mes» (ES y EN), y lo mismo con «Faltan de anotar». 2: «toca pagar el 30» y «el 31» en la misma pantalla; la hoja dice 31. 3: «Tu plan empieza por Tarjeta / Seguir con Tarjeta» con el plan guardado por snowball. 4a: `[plan, ess]` y la frase. 5: el 26 oct, «Nada más que hacer hasta que te paguen el 24». 6: Progreso 320×568 con la página en 861, la tarjeta en −503…−236 y «Siguiente» fuera. 7: salto de 859→0 y de 901→0. 8: «faltan 9», COUNT=9 y el motor en cero en el mes 4. 9: se guarda `[30000, 15000]`. 10: el campo arranca en «1» y queda «120». 11: «…y también la que cobra más intereses» y `cmp_equal`.
- **Las claves que el plan da por existentes existen con ese texto.** `wz5_row_mins`, `plan_budget`, `plan_budget_short`, `sh_budget_sub`, `per_mo_amt`, `due_on`/`due_day`, `sh_budget_h`, `wz4_go`, `stk_empty`, `focus_done_t`/`_b`, `extra_over`, `wz_err_due`, `f_due`, `wz4_why_equal` («empecés», bien visto) y `cmp_same`. El texto nuevo va marcado: `dv_min_all`/`f_min_all`, `pay_more_all`, «Empezás por», «Es la más pequeña.» y quitar «(1–31)».
- Las líneas citadas son correctas: 1454, 1523, 1596, 1601, 1604, 1605, 1945, 1955, 1770, 2668, 2002/2005, 2027, 2399/2404/2409, 2392 y 1992 (`edited` ya lee `select`). La lista de 16 pruebas que usan los campos de día también está bien.

## Hallazgos

### 1 · Lo que el plan supone de D5 para el arreglo 3 no es lo que construye el plan B
- **Evidencia.** El arreglo 3 de A da por hecho el D5 de la maqueta: el título «Empezamos por {name}. ¿Dale?» y el botón «Mejor la otra». El D5 del plan B es otro: deja `wz4_sug_h`/`wz4_mine_h`, pone dos botones «Por {name}», quita `wiz-pick`, `wiz.pick`, `wz4_go` y `wz4_keep`, y con un toque pasa al paso 5. La prueba de 3 dice «tocar la fila-puerta» y que «sirve con o sin D5», pero con el D5 de B esa fila ya no existe. El camino «3 antes de D5» agrega texto («Empezás por {name}») y reusa `wz4_go`, y D5 borra los dos.
- **Arreglo al plan.** Que 3 no se construya solo. Va como criterio de aceptación de D5: ningún estado del paso 4 dice «Tu plan empieza por / Seguir con» si lo elegido no es `wiz.base.method` con el plan armado, y la prueba toca `wiz-choose` del otro. Sacar «Empezás por {name}» de los textos por aprobar. Las dos maquetas de D5 tienen que quedar en una sola antes de construir.
- **Gravedad:** media. Hoy deja trabajo y texto que se tiran, y una prueba que no se puede correr.

### 2 · El 11 deja la frase falsa en dos lugares más (Wilmer dijo «tasas iguales **o «No la sé»**»)
- **Evidencia (`c11.py`).**
  - (a) Con empate y el método guardado en la más cara, Tu plan en Deudas dice «Primero Tarjeta Popular, la más cara (36.48% al año): la que cobra más intereses por cada colón que debés.» (`plan_aval`, l. 1584). El plan no lo nombra.
  - (b) Con una sola «No la sé» (36,48 % supuesto) y la otra al 14 %, el paso 4 dice «Es la más pequeña y también la que cobra más intereses. Se empieza por ella de cualquier forma.». Afirma algo que solo es un supuesto. El plan lee «No la sé» solo como empate.
  - (c) En las ramas `nx`/`gen`, `wz4_why_first_cuo` dice lo mismo. El plan lo deja como «resto» y propone texto nuevo.
- **Arreglo al plan.**
  - Que la condición sea «empate arriba **o** la tasa de arriba es supuesta (`aprUnknown`)».
  - En la rama `same`, «Da casi igual» siempre es cierto, porque los dos órdenes son el mismo. Sirve también para (b).
  - En `plan_aval` con empate, usar la línea de la más pequeña (`plan_snow`/`plan_snow_last`). No pide texto nuevo.
  - Preguntarle a Wilmer si «No la sé» quería decir esto. Agregar (a) y (b) a la prueba.
- **Gravedad:** media.

### 3 · 4b: tres cosas que el «Cambio» no dice y que rompen reglas que ya existen
- **Evidencia.**
  - (a) `fig()` (l. 2389–2391) pinta `t('ach_'+a.id)` y `achProgText(a)`. Si las sorpresas sin ganar entran al carril, salen su nombre y su avance, y el spec 6l A F4 dice que son secretas. El álbum las tapa con `ach_secret`/`ach_secret_h` (l. 2380–2382); `fig` no.
  - (b) `fig()` consume la marca de caída (`achDrop.delete`) de todo lo que pinta. Con 26 en el carril, los tres de un mismo pago caen fuera de la vista y el álbum ya no los hace caer (6h). Se rompe `stktest.py` l. 90–93 (`drop_tira_one`, `drop_ok`), y el plan solo nombra la l. 65.
  - (c) «Con reducir movimiento, el salto inicial es instantáneo» da a entender que, sin esa opción, el carril se anima cada vez que se abre Progreso. Eso no está aprobado.
  - (d) Cualquier `render(true)` vuelve a armar el carril y lo regresa al principio: tema, respaldo que llega, cambio de día.
- **Arreglo al plan.**
  - Una sorpresa sin ganar va con `ach_secret` y sin avance.
  - Solo la cajita visible (el último ganado) consume la caída; las demás caen en el álbum, como hoy.
  - La posición inicial es instantánea siempre.
  - Guardar `scrollLeft` cuando se vuelve a dibujar en la misma pestaña, o decir que vuelve al principio.
  - Agregar stktest l. 90–93 a «se rompen».
- **Gravedad:** media.

### 4 · 6: un contador de dedos se puede quedar trabado y el consejo no abre nunca
- **Evidencia.** El plan cuenta con `touchstart` y `touchend`/`touchcancel`, y abre el consejo solo con 0 dedos. El tope de 1,5 s «cuenta desde que se levanta». Si se pierde un `touchend`, el consejo no sale más: pasa con un gesto del sistema en iOS, al cambiar de app o al bajar el centro de notificaciones. Sería peor que hoy. En Chromium no se puede reproducir; no comprobado en iPhone.
- **Arreglo al plan.**
  - Leer `e.touches.length` en cada evento en vez de sumar y restar.
  - Poner el contador en 0 con `visibilitychange`, `pagehide` y `blur`.
  - Poner un tope duro (unos 6 s) aunque no llegue el `touchend`.
  - Agregar a la prueba un `touchStart` sin `touchEnd` seguido de `visibilitychange`: el consejo abre.
- **Gravedad:** media.

### 5 · 8 (a): la recomendada crea un desajuste nuevo justo donde Wilmer pidió que cuadre
- **Evidencia (`c8.py`).** En A8, con (a), la fila diría «₡40,000 al mes · faltan 4» al lado de ₡360,000, y la hoja, en la misma deuda, «Cuotas que faltan 9». Wilmer pidió «necesito que matcheen», y en D7, «con mate que matchee». El plan lo dice como costo, pero igual recomienda (a). Hay además un hueco: para una compra **nueva** en el formulario, el «Termina en» no puede salir de `R.payoff`, porque la compra todavía no está en `S.debts`. Habría que simular con ella adentro y con la regla del pago de D8 (lo de más se queda), que es de otro grupo.
- **Arreglo al plan.**
  - Presentarle a Wilmer (b) como la única que cumple lo que pidió al pie de la letra, y (a) con el desajuste fila contra hoja a la vista, con captura.
  - Para (a), definir el «Termina en» de una compra nueva: simular con la compra y con el pago que deja D8. Va después de D8.
- **Gravedad:** media. Es una decisión de Wilmer, pero la recomendación tiene que pesar sus palabras.

### 6 · 1: un cambio no aprobado y dos bordes que el plan no nombra
- **Evidencia.**
  - (a) La fila nueva de «Tus deudas» quita el «20%». Eso no está aprobado y va contra 6l A F1, que dice que la tasa supuesta se dice, no se esconde. Las demás filas lo muestran.
  - (b) El formulario de «Todas mis deudas» sigue con el tipo «Préstamo» marcado (`c1.py`). Es la misma causa: `type:'loan'`.
  - (c) Si a «Todas mis deudas» le cambiás el saldo, pasa a ser tuya por K-5 (`onb=false`, l. 2420). Sigue llamándose igual, es préstamo y vuelve a decir «Tu cuota».
  - (d) La prueba («ninguna línea dice cuota… ni Póliza») falla en falso por el botón «Compra a cuotas» del tipo, en el mismo formulario.
- **Arreglo al plan.**
  - Dejar la tasa con `per_mo_amt` · `dv_apr_v` · `due_day`, unidos con « · » como hoy. No pide texto nuevo.
  - Decidir si se esconde la fila Tipo para la de la bienvenida (sin texto nuevo) o anotarlo como fuera de este arreglo.
  - Nombrar el borde de K-5.
  - Que la prueba mire solo rótulos y filas.
- **Gravedad:** baja–media.

### 7 · 9: el texto que se reusa no calza en dos casos, y el arreglo va más allá de lo aprobado
- **Evidencia.**
  - El aviso `extra_over` dice «…y los otros {rest} en otra deuda». Es falso con una sola deuda; pasa igual hoy en «Me cayó plata extra».
  - En un préstamo al 0 % con póliza, el «Monto total pagado» incluye la póliza, así que «Anotá {balance} aquí» da un monto equivocado.
  - El plan extiende el arreglo a `!(apr>0)` (préstamos al 0 %), y A9 era sobre una compra a cuotas.
  - El umbral del plan es +0,005; `shExtra` usa +0,5.
- **Arreglo al plan.** Decirle a Wilmer que se extiende a los préstamos al 0 %, o limitarlo a `cuotas`. Usar el mismo umbral que `shExtra`. Anotar que el aviso no calza con una sola deuda.
- **Gravedad:** baja.

### 8 · 5: la recomendada también borra «{total} en total»
- **Evidencia.** Se quita `focus_done_b` entera, con el total. Eso cambia algo visible que no se aprobó. D3 del plan B (`SW_NEUTRO`) reescribe la misma clave y depende de A5.
- **Arreglo al plan.** Decirlo en la lista de decisiones. Construir A5 antes que D3, con el orden que pide B.
- **Gravedad:** baja.

### 9 · 4a: la razón que da el plan es falsa, aunque el arreglo sirve
- **Evidencia.** El plan dice «la frase es falsa siempre que sale». En el camino de casi todos (pagar en Hoy antes de armar el plan), el primer sticker sí llega con el primer pago (`pay1`). Lo que se contradice es la frase con las dos cajitas que muestra (`plan`, `ess`).
- **Arreglo al plan.** Corregir el porqué en el spec 6l S. Quitar la frase sigue bien.
- **Gravedad:** baja.

### 10 · 2: Ajustes también muestra 31
- **Evidencia.** En 16a, la fila «Día de pago» sale de `setVal` (l. 2483) y muestra `S.payday` tal cual. En noviembre dice 31, y Wilmer dijo «todo dice 30».
- **Arreglo al plan.** Agregarla a la decisión del 2, junto a «Cambiar».
- **Gravedad:** baja.

### 11 · 10: cambia comportamiento y choca con M
- **Evidencia.**
  - Hoy `debtSave` no revisa nada en tarjetas y préstamos (l. 2409–2421). El error por día vacío es comportamiento nuevo, y con «Guardar» vacío sale primero el error del día.
  - M (plan B) toca `field()`, las filas `.two` de `shDebt` y del paso 1, y las mismas 16 pruebas.
- **Arreglo al plan.** Poner el error nuevo en la lista para Wilmer. 10 va antes que M, como ya dice B, y sin construirlos en paralelo.
- **Gravedad:** baja.

### 12 · Cosas del proceso
- **Evidencia.**
  - El «Orden sugerido» pone «7 → 6», pero las secciones 6 y 7 dicen «6 primero».
  - El interruptor de 14 se llama `SW_SINSAL` en A y `SW_NEUTRO` en B.
  - La regla 12 pide que la prueba no la diseñe solo el que construye, y que el entregable pase por `revisor-entrega`. El plan no dice ni lo uno ni lo otro.
- **Arreglo al plan.** Elegir un solo orden y un solo nombre. Agregar quién escribe cada prueba y el paso por `revisor-entrega`.
- **Gravedad:** baja.

## Fuera del plan A (para el orquestador)
- **D6 (16a).** La recomendación (ESTADO 6.2) era «una fila por dato, **más un aviso al guardar**». 6l Q no menciona el aviso, y v7.55 no lo tiene: `setSave` hace `save();closeSheet();render(true)` sin aviso (l. 2493–2500). Lo cubre el plan B, como «con o sin aviso».
- `hero_all_done` dice la misma frase falsa que el 5, pero ninguna pantalla la usa: es una clave muerta.

## Cómo llegué aquí
- **Supuse** que «aprobado» cubre arreglar lo que la imagen muestra, y nada más. Por eso marqué como «más allá» quitar el 20 %, la póliza, el préstamo al 0 % y el total del 5.
- **Pesé más** lo que deja una frase falsa a la vista (2) y lo que puede romper algo que hoy funciona (3, 4).
- **Dudas:** cómo trata iOS el `touchend` perdido; si «No la sé» quería decir el caso de una sola; y qué D5 se construye al final.
- **Sesgo:** soy el mismo modelo que escribió el plan, y como crítico tiendo a subir la gravedad. Por eso no puse ninguna en «alta».
