## 6ad, v7.87 (borrador, 31 oct) · Anotar gastos y ver cuánto te queda pasan a gratis

**Decisión de Wilmer** (tarjeta del hilo de Tricount, 31 oct, 22:23:34Z, opción A, `cmsg_0133ZathTTJuAGqCPyYETvPGJPHyovBDJSpH6t3cbLT5Az`): «Sí, gratis; PRO lo demás». Lo que decía la opción: «Anotar gastos queda gratis. El PRO es el presupuesto por grupo, el respaldo automático, varios teléfonos y la pareja. US$4,99 y US$29,99.». Informe: `docs/investigacion/2026-10-31/tricount/INFORME.md` de `claude/investigacion-finerd` (4a7e667f), sección 5. Después, a las 22:23:45Z: «Y pensemos luego en como fortalecer el pro» (fila aparte en la lista de pendientes, no va en esta versión).

**Estado:** borrador. No se construye hasta que Wilmer conteste 6ad.4 y apruebe los textos de 6ad.5. La cuenta (6ad.2) pasa por Revisión en xhigh antes de construir. El emoji de los grupos (6ac) es otro borrador, en `/mnt/project-files/app/emoji-grupos/propuesta.md`; todavía no está en este spec.

### 6ad.1 · Qué es gratis y qué es PRO
- **Gratis, para todos:** anotar un gasto a mano, «Pegar lo del banco» (antes era idea del PRO, `docs/PRO-IDEAS.md`; la tarjeta no lo nombra en el PRO, así que pasa a gratis), la hoja de un gasto, quitarlo, la lista de lo anotado y la tarjeta «Lo básico hasta tu día de pago» con un solo número y una sola barra. Lo anotado en «Otros» y lo que te pasás de lo básico bajan «Lo que te queda», «Por día», Hoy y «Tu mes» (6ad.2).
- **PRO:** repartir lo básico en 5 grupos con su monto, su color (y su emoji, 6ac), sus cajitas y sus barritas; el respaldo automático; varios teléfonos; la pareja. El respaldo, los teléfonos y la pareja siguen escondidos en la beta (`HC_RESPALDO`); no cambian aquí.
- **Precio** (de la opción que eligió Wilmer): US$4,99 al mes y US$29,99 al año. En la beta no se cobra (CLAUDE.md). «Activar el PRO» sigue siendo un botón que lo prende y lo apaga. El texto del precio va en 6ad.5.
- **La quincena es gratis** (6ad.4, pregunta 1): las cajitas «Primera» y «Segunda», su hoja y la pregunta «¿Cada cuánto te pagan?» de la hoja del salario, para todos.

### 6ad.2 · La cuenta sin grupos (cambia B1d y B9 de 6u.2)
Es la cuenta de B5 a B7 con **un solo grupo del tamaño de lo básico**. No hay fórmula nueva; cambia cuándo se aplica.
- **Hay tarjeta** cuando `inc > 0` y `ess > 0`, con el PRO prendido o apagado. Sin salario o sin lo básico, como B1b: no hay tarjeta y nada resta (`G = 0`).
- **Con el PRO prendido y grupos válidos (B0):** todo igual a 6u (B6 y B7 con los 5 grupos).
- **En cualquier otro caso con tarjeta** (PRO apagado, o PRO prendido sin grupos válidos):
  - `M = ess`.
  - `Sg = Σ a` de los gastos del período con `k` en uno de los 5 grupos. `O = Σ a` de los de «Otros».
  - Número grande: `X = M − Sg`. Con `X < 0`, «−{−X}» y «te pasaste de {M}».
  - Barra grande, azul: `Sg ÷ M`, de 0 a 100 %.
  - `G = máx(0, Sg − M) + O`. «Lo que te queda» es `free − G`, en Tu plata, en Hoy y en «Por día», como en B7.
  - «Tu mes» suma la fila `−{G}` con el nombre de B7 («Otros», «Lo que te pasaste» u «Otros y lo que te pasaste»).
- **La quincena de hoy (B9)** usa la misma regla: `Gh = máx(0, Sgh − eh) + Oh` siempre que haya tarjeta y quincena, con grupos o sin ellos. Así «Lo que te queda» y las cajitas de la quincena cuadran.
- **Invariante:** con los 5 grupos válidos, `Σ a_i = ess` (B0) y `G` usa el `Sg` total (un grupo pasado no cuenta aparte). Por eso prender o apagar el PRO no cambia «Lo que te queda» ni la quincena; solo cambia si la tarjeta se ve por grupos.
- **El período** es el de B4: cuenta un gasto si `L ≤ d ≤ hoy`.
- **Lo que devuelve `bgState()`** (para la prueba): `on` = el PRO prendido; `ok` = el PRO prendido y grupos válidos (B0), igual que hoy; `card` (nuevo) = `inc > 0` y `ess > 0`; `M` = `Σ a_i` con `ok`, si no `ess`; `Sg`, `O` y `X = M − Sg` siempre; `G = máx(0, Sg − M) + O` con `card`, si no 0.
- **Caso:** lo básico ₡800,000; `free` ₡250,000; en el período, ₡520,900 en los 5 grupos y ₡0 en «Otros» → tarjeta «₡279,100 · te quedan de ₡800,000», `G` = 0 y «Lo que te queda» ₡250,000. Con una tele de ₡300,000 en «Otros»: `G` = ₡300,000 y «No alcanza por ₡50,000», igual que el caso de B7. Con Casa en ₡600,000 de ₡500,000 y Comida en ₡100,000 de ₡300,000: `Sg` ₡700,000, `G` = 0, con grupos o sin ellos.

### 6ad.3 · Lo que cambia en pantalla
- **Tu plata, sin grupos** (PRO apagado, o prendido sin grupos): la tarjeta «Lo básico hasta tu día de pago» con el número y la barra azul de 6ad.2. Debajo de la barra, la fila **«Lo que anotaste · {Sg + O} ›»**, solo si hay algo anotado en el período. Abre la lista de todo lo anotado en el período, del más nuevo al más viejo (como 6u.4 2); cada fila abre la hoja del gasto, donde se cambia el grupo o se quita. Debajo de la tarjeta, «Pegar lo del banco».
- **PRO prendido sin grupos:** además, la puerta «Repartí lo básico en grupos ›». La tarjeta ya no sale vacía (cambia 80-Q6).
- **PRO prendido con grupos:** igual a 6u.
- **Al final de Tu plata:** «Anotar a mano ›» sale siempre que haya tarjeta (hoy, solo con el PRO). Debajo, la fila del PRO: apagado, «[PRO] Presupuesto por grupo ›» (6ad.5); prendido, «Presupuesto PRO · Activo ›».
- **La hoja del PRO** dice lo que trae el PRO y el precio (6ad.5).
- **La frase del ✓ debajo del total de «Tu mes»** (`mn_o_hint`, 70-Q1) y los consejos de Tu plata (`pp_ct_mn1_b` y `ct_mn2p_b`) dependen de que haya tarjeta, no del PRO. Cambian juntos.
- **No cambia:** la puerta de «Lo básico» (en «Tu mes», en «Qué podés mover», en los próximos pasos y con lo básico en 0). Con el PRO prendido lleva a la tarjeta; sin el PRO abre la hoja corta de lo básico (`shEss`), que trae «Cambiar». En esa hoja, la puerta de abajo dice el texto nuevo de `pf_row` y abre la hoja del PRO (sin el PRO) o la tarjeta (con el PRO).
- **«Cuánto va a cada grupo»** (`shBgSplit`) y prender o apagar el PRO (`pfToggle`) no cambian.
- **La quincena:** si es gratis (6ad.4, 1 A), la hoja del salario pregunta «¿Cada cuánto te pagan?» a todos (hoy, solo con el PRO); sin el PRO hoy dice «Si te pagan por quincena, sumá las dos.». Si sigue en el PRO (1 B), no cambia.

### 6ad.4 · Preguntas para Wilmer (en tarjeta)
1. **DECIDIDO: A, gratis** (Wilmer, tarjeta, 31 oct 23:48:58Z: «Gratis»). **La quincena** (las cajitas «Primera» y «Segunda», su hoja y la pregunta de la hoja del salario). **A, gratis (recomendada):** es «ver cuánto te queda» para quien cobra por quincena, y la opción que eligió no la nombra en el PRO. **B, se queda en el PRO.**
2. **DECIDIDO: A** (Wilmer, tarjeta, 31 oct 23:48:53Z: «Va a 'Otros', como hoy»). **Un gasto sin grupo** (hoy va a «Otros»; con el PRO apagado, «Otros» baja «Lo que te queda» de una vez). **A, como hoy (recomendada):** la hoja ya lo dice («Si no elegís grupo, va a "Otros"»), y equivocarse hacia «te queda menos» es más seguro en una app de deudas. **B, sin el PRO, hay que elegir grupo para guardar:** un toque más, pero ningún gasto cae en «Otros» sin querer.

**Versión (decisión de proceso, Wilmer la puede cambiar):** la v7.86 trae los emojis (6ac), que son chicos y ya tienen fotos; la v7.87 trae esto, porque pasa por Revisión en xhigh y toca más pantallas.

### 6ad.5 · Textos que cambian (regla 7; Wilmer los aprueba con las fotos de lo construido)
| Clave | Hoy | Propuesto ES | Propuesto EN |
|---|---|---|---|
| `pf_row` (fila del PRO apagado y puerta de `shEss`) | Anotá lo que gastás | Presupuesto por grupo | Budget by group |
| `pp_off_1` | Anotá lo que gastás y mirá cuánto te queda en cada grupo. | Repartí lo básico en grupos y mirá cuánto te queda en cada uno. | Split your basics into groups and see what's left in each. |
| `pp_off_price` | Precio en colones: por definir | US$4,99 al mes o US$29,99 al año. En la beta es gratis. | US$4.99 a month or US$29.99 a year. Free during the beta. |
| `bg_all_row` (nueva) | — | Lo que anotaste | What you logged |
| `pp_off_t` | Presupuesto PRO | (igual) | (igual) |

El resto (la tarjeta, «Pegar lo del banco», «Anotar a mano», la hoja de un gasto) no cambia. Si al construir sale otra frase que habla del PRO como «anotar», se agrega aquí antes de construirla.

### 6ad.6 · Decisiones de quien construye (Wilmer las puede cambiar)
- Sin el PRO, la hoja de un gasto sigue pidiendo el grupo (los 5 y «Otros»). Si la persona prende el PRO después, lo anotado ya cae en su grupo.
- Apagar el PRO no borra los grupos ni los gastos: la tarjeta pasa a un solo número y vuelve a las cajitas al prenderlo.
- Cargar un ejemplo deja los nombres y colores de los grupos con montos en 0 (B1c), con el PRO prendido o apagado (hoy, sin el PRO, los borra).
- Los gastos siguen en `S.pro.g` y siguen fuera del respaldo cifrado y del CSV (6q.1).

### 6ad.7 · Qué cambia para quien ya usa la app (beta-prueba)
- **PRO prendido con grupos** (Wilmer): la cuenta no cambia. Cambian el texto y el precio de la hoja del PRO.
- **PRO prendido sin grupos:** la tarjeta ya no sale vacía, aparece «Lo que anotaste ›», y lo que pegaste en «Otros» o lo que te pasaste empieza a restar: ese día «Lo que te queda» y la quincena pueden bajar.
- **PRO apagado:** aparecen la tarjeta, «Lo que anotaste ›», «Pegar lo del banco» y «Anotar a mano»; la fila del PRO dice «Presupuesto por grupo»; la frase del ✓ sale debajo del total de «Tu mes»; con gastos en «Otros» o pasados, sale la fila `−{G}` en «Tu mes». Si alguien anotó gastos con el PRO y después lo apagó, vuelven a contar en el período.

### 6ad.8 · Cómo se prueba (la prueba la escribe otro agente desde este texto, sin ver el código)
- Con el PRO apagado: anotar a mano y pegar bajan la tarjeta; con «Otros» o pasándose, bajan «Lo que te queda», «Por día», Hoy, «Tu mes» y la quincena, con los números de 6ad.2. «Lo que anotaste ›» lleva a cada gasto y se puede quitar.
- El invariante de 6ad.2, con entradas al azar: con los mismos gastos, «Lo que te queda» y la quincena son iguales con el PRO prendido (con grupos válidos) y apagado.
- `bgState()` devuelve lo de 6ad.2 en los cuatro casos (PRO sí o no, grupos sí o no) y con `inc = 0` o `ess = 0`.
- PRO prendido sin grupos: la tarjeta de 6ad.2 con «Repartí…».
- La puerta de «Lo básico» sin el PRO sigue abriendo la hoja corta con «Cambiar».
- Los casos de 6ad.7.
- Galería de estados a 440, de día y de noche (salvaguarda 4): PRO prendido y apagado, con y sin grupos, «No alcanza», sin datos.
- La prueba tiene que fallar con la v7.86.
- **Pruebas viejas que dicen lo contrario y cambian a propósito** (se ponen al día en el mismo commit, citando 6ad): `pruebas/v780/c01-contrato.py` (línea ~39), `pruebas/v780/c06-dos-numeros.py` (~40, 176, 228), `pruebas/v770/t70-r05.py` (~90), `pruebas/v770/pro_ref.py` (~265–305) y `pruebas/v770/t70-r10b.py` (~59, «B1d aplicado a B9»). 6u.6 («con `ok` falso, `G = 0`») queda reemplazado por 6ad.2.

