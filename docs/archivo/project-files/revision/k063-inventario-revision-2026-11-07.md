# K063 · Revisión del inventario de cifras · Revisión xhigh, 7 nov 2026

**Pedido.** App, 07:25Z (lo mandó la coordinación): revisar `/mnt/project-files/app/k063-inventario.md` y contestar tres preguntas. Versión: v7.111 (beta-prueba @ 49e133fd, el mismo árbol que proto/v7111 @ 2a312312). Pruebas de proto/v7112 @ 48d34068: la app es la misma, solo cambian las pruebas. Solo leí y corrí copias. No toqué ninguna rama.

## Respuesta corta

1. **Sí, faltan cifras.** El inventario se hizo sobre la v7.107. Le faltan 11 cifras nuevas de la v7.108 a la v7.111. Las 11 tienen una prueba que mata su mutante (tabla 1). También le faltan cifras más viejas. Una no tiene prueba: el monto de «¿Por qué?» del paso 4 (tabla 1b).
2. **Sí, hay MUERE que hoy no prueban la cifra.**
   - 14 mutantes se midieron sobre código que ya no existe en la v7.111.
   - 10 pruebas en las que se apoyan varios MUERE están **rojas con la v7.111 sin cambio**. Una prueba roja no puede avisar de nada.
   - Varios MUERE solo comparan una pantalla con otra pantalla de la misma app (tabla 2).
3. **Sin una prueba en verde que pueda fallar (v7.111):** el monto del `.ics`; el «N h» del tarrito y «Te faltan N h»; «Me cayó plata extra» («Bajó la deuda», «Horas a casa» y su aviso); «{n} h menos» y «unos {m} meses de trabajo»; la hoja «Por día»; «¿Pagaste todo?»; «Tus logros · {have} de {need}»; los textos de los logros; el monto de «¿Por qué?» del paso 4. Detalle en la sección 3.

## 1. Cifras que faltan en el inventario

### 1a. Nuevas de la v7.108 a la v7.111: las 11 tienen prueba

Un mutante por fila, con control verde (la misma prueba con la app sin cambio).

| Cifra | Código (v7.111) | Prueba | Mutante → resultado |
|---|---|---|---|
| Progreso › «Tus intereses»: total del año | `intCardHTML` `money(Y.T)` | v7111test `intereses` (contra la referencia aparte) | +₡1 → MUERE (M01) |
| «Tus intereses»: «Con tu plan te ahorrás» | `money(V.save)` y `V.save>0` | v7111test `intereses` | +₡1 → MUERE (M02); fila con ₡0 → MUERE (M03) |
| Progreso › «Historial de pagos · N» | `paysRowHTML` | k063/hueco10 `k10-historial` | h5 de App, medido en la v7.111 |
| Progreso › «Siguiente paso · faltan ₡X» | `fundProgHTML` `sav_miss` | hueco10 `k10-siguiente` | s7 de App, medido en la v7.111 |
| Progreso › «Entradas y salidas · N» | `String(fm)` | v7111test `ahorro` | +1 → MUERE (M08) |
| Hoja de intereses: «terminás {t}» bajo cada fila | `tlIn(V.mA)`, `tlIn(V.mB)` | v7106test `ejemplo,referencia,bordes` | +1 mes → MUERE (M04, M05) |
| Hoja de intereses: tasa supuesta «({rate}% al año)» | `intGuessHTML` | v7108test | 36.48 → 36: MUERE (M06) |
| Hoja de intereses: mes de «Desde el 1 de {month}» | `int_from` | v7108test | +1 mes → MUERE (M07) |
| Hoja de ahorro Q: «subir a ₡X», el mes de «Así llegás», el monto que escribe el botón | `savSug`, `shAhorrar` | v7111/q_ahorro.py (tabla de 6bz.7); v6bz/sugerir.py (sug7_ref) | +₡1,000 → MUERE (M09, M09s); +1 mes → MUERE (M10, M10s); B redondeado → MUERE (M10b, 4 de 60 estados); botón +₡1,000 → MUERE (M10c) |
| Cuota y mínimo hacia arriba (6bh.6) en Deudas, Tus cuotas, la hoja de la deuda y Hoy «te quedan» | `minUp` | v7109minup.py; cuotastest.py | `ceil`→`round` → MUERE (M11); +₡1 en Hoy → MUERE (M15, M15m) |
| «Ya pagué»: «Bajó la deuda» y «Horas a casa» con `red` (6bh.3 b) | `ypB`, `ypH`, `hoursNew` | v765 `t65-p33` | +₡1 / +1 h → MUERE (M12, M13) |

Un dato que no es un número: el tarrito chico del aviso de logro (6cb.1) se llena según `jarState().fill`. v7111test `aviso` mide su tamaño y su tiempo, pero no cuánto se llena.

### 1b. Más viejas y fuera del inventario (búsqueda con grep; inferido)

Busqué las funciones que escriben `money(`, `hrs(` o `String(` y que el inventario no nombra. Las que muestran un número en pantalla:

- Armá tu plan, paso 4: «¿Por qué?» con montos (`wizWhy`, `wz4_why_then_aval`, l. 3596). Le sumé ₡1 → **VIVE** en k063test `k6-armar` (M27). Ninguna prueba nombra la clave.
- Logros: «{have} de {need} h» (`achProgText`) y «te faltan ₡X» (`achMissText`). La única que los mira, achtest, está roja (sección 2): M24 y M25 viven.
- La pregunta de «Deshacer» con el monto de plata extra (`undo_confirm` del grupo). La mira v784/pago_extra, que está roja: M26 vive.
- La bienvenida: «ganás ₡X por hora» (`ob_warn_low`, l. 2122).
- Tus cuotas: «{n} cuotas» (`cuoLeft`). v7109minup sí mira el monto.
- La línea del presupuesto de Deudas (`plan_budget`, l. 2301) y la nota `sh_debt_budget_up` (l. 3881).
- La hoja «Lo que te llega»: quincena y aguinaldo (l. 4015).
- La racha de pagos a tiempo (`onTimeStreak`).
- Lo que el mismo inventario ya dice que no listó: CSV, `presupuesto.html`, fechas largas y umbrales de logros.

Solo corrí mutantes de las tres primeras.

## 2. MUERE que hoy no prueban la cifra

**a) Código que ya no existe.** El texto de 14 mutantes del inventario no sale en la v7.111: filas 10, 16, 20, 37, 45, 48 (×2), 55, 56, 72, 74, 75 y 78. Medí otra vez lo equivalente:

- Volvieron a morir:
  - fila 10 → M15;
  - fila 16 → M16 (`dueMin` redondeado; k063 `k1,k6,k7`);
  - fila 45 → M08;
  - fila 48 → M01 (ahora es la tarjeta);
  - filas 55 y 56 → M12 y M13;
  - fila 75 → M18 (v725 `hist_ok`).
- Las cubre hueco10 en la v7.111: filas 37 (n3), 72 (p1) y 74 (h6–h8).
- Viven:
  - Fila 20 (M17, el reparto `floor`→`round`). Con 6bh.3, solo la fila que recibe lo de más pasa de su piso, y `left` la devuelve a su lugar. Inferido: el mutante cambia algo solo si dos filas reciben lo de más el mismo mes. k063 `k7` no tiene ese caso.
  - Fila 78 (M19).

**b) La prueba está roja con la v7.111 sin cambio.** Con la app sin cambio corrí 28 pruebas, más los controles de los mutantes: Chromium 1194, la letra del contenedor, en `<trabajo>`. Diez fallan:

| Prueba | Qué falla | Por qué (comprobado en el registro) | Filas del inventario que pierden su MUERE |
|---|---|---|---|
| achtest.py (está en la lista de CLAUDE.md) | se cae | busca `#paysCard`, que la v7.111 quitó | 37, 38 |
| v784/pago_extra.py | `*_corrio` en 4 casos | lo mismo: `#paysCard` | 60, 62 |
| v766 `t66-dia` | 4 de 421 estados | pagos de este mes con fecha futura: la v7.109 (6bh, K065) los cuenta; el modelo de la prueba no. Lo comprobé con los 4: v7.107 da lo del modelo; v7.110 y v7.111 dan lo de K065 (`pordia.py`) | 30 |
| v794/al.py | `montos .card .big (arriba 9 / abajo 10)` | `#intCard .big` tiene margen 0 (6cb Y2) | 5 |
| v782 `c06`, `c07`, `c22` | `lugar_entre_tarrito_y_ahorro`, `tarrito_y_historial_siguen` | el orden nuevo de Progreso (6cb) | 46 (`c22`; `c05` sigue en verde, así que la 41 queda cubierta) |
| v7702 `t05`, `t11` | `d_pagos_con_centimos_*`, `f_deshacer_*` | `f_*`: «Deshacer» se fue a la hoja. `d_*`: inferido, K064 (céntimos) | 58 (`t11`) |
| v764 `q20` | `deshacer_al_final`, `ultimo_paso_ilumina_deshacer` | «Deshacer» se fue a la hoja | 39 (la cubre hueco10 `k10-camino`) |
| v764 `q17` | `*_papel`, `*_borde_hair`, `siguiente_paso_dice_el_escalon` | las cajitas pasaron a filas (6cb.2) | 44 y 45 (las cubren hueco10 y v7111test) |
| cazatest.py | 17 diferencias de ₡1/$1 en las filas del paso 5 | inferido: el colón que sobra va a otra fila con K064; `cazamodelo` es de antes | 70 (las filas las cubre k063 `k7`, en verde) |
| v759test.py | solo `u2-11` (tiempo agotado al tocar Deshacer) | «Deshacer» se fue a la hoja | ninguna: el caso de la fila 3 pasa |

Estas 20 siguen en verde: v783 `c01`, rtest, v734, v766 `t66-sug` y `t66-ing`, v795/an, v7662 `k7` y `k9`, v765 `t65-wi`, v761fecha, v727, v729, v7104centimos `p074`, mathcheck, invariantes, v6bz/ahorrar, v7101 `mover`, wiztest, v7602, v761rev, k063test entero y v7111test entero. Además, `modelosindependientes.py` ya está en verde. El hueco 9 se arregló: /1199 → MUERE (M28).

**c) Solo comparan pantallas de la misma app.** El MUERE es real para un mutante en una sola pantalla. Un error en la función que comparten no se vería. Leí de dónde sale lo esperado:

- con otra prueba independiente que sí lo cubre:
  - filas 16 y 17 (v725 `one_word_plan`: suma = `S.budget`; la cubre k063 `k6`);
  - fila 20 (`inv1`; la cubre k063 `k7`);
  - filas 22 y 28 (v734; la cubre rtest `r13`);
  - fila 51 (`f1_igual_ajustes`; la cubre k063 `k2`);
  - filas 56 y 59 (v725 `rev_toast_matches`: el aviso = la cajita; la cubre v765 `t65-p33`, M13);
- sin otra prueba independiente que yo haya visto:
  - fila 31 (v7101 `mover`: la hoja = Tu plata; además compara con la v7.100);
  - fila 32 (v795/an: la cajita = el «Queda» de la hoja);
  - fila 46 (v782 `c22`: = el álbum; además está roja);
  - fila 75 (v725 `hist_ok`: sumas y un literal de ₡280,000).

**d) Comparan con una versión vieja.** v7111test `ahorro`, `historial` y `deshacer` comparan con la v7.110. La cuenta de «Entradas y salidas» además se compara con las entradas del estado, así que esa sí es independiente. La pregunta de «Deshacer» solo se compara con la v7.110.

**e) Indirectos pero reales:**

- fila 2 (q19 busca el botón por su texto con n = 3; la clave que cae se llama `rem_hint`);
- fila 44 (q17: la clave dice «cajitas», pero los números salen de su modelo);
- M09 y M10 en q_ahorro (si no encuentra el texto esperado, caen las claves de diseño).

## 3. Cifras sin una prueba en verde que pueda fallar (v7.111)

1. Recordatorios `.ics`: el monto. +₡1 VIVE en journey (M19).
2. Progreso: «N h» del tarrito y «Te faltan N h para…». achtest está roja. M20 y M21 viven. v7111test `orden` solo mira la forma «N h».
3. «Me cayó plata extra»: «Bajó la deuda», «Horas a casa» y el aviso de horas (filas 60 y 62). pago_extra está roja. «los otros {rest}» sí está en verde (v7104centimos `p074`).
4. Hoy: «{n} h menos desde que empezaste» y «unos {m} meses de trabajo» (fila 5). v794/al está roja.
5. La hoja «Por día» (fila 30). `t66-dia` está roja por K065. La cajita sigue en verde con v734 `week_rule`.
6. «¿Pagaste todo?»: «Tu parte del plan», «Pagaste» y «Te faltan» (fila 58). v7702 `t11` está roja. No comprobé si v7109test (estados al azar) cubre estas tres.
7. «Tus logros · {have} de {need}» (fila 46). v782 `c22` está roja y solo compara con el álbum.
8. Logros: «{have} de {need} h» y «te faltan ₡X». Solo los mira achtest, que está roja.
9. Armá tu plan, paso 4: el monto de «¿Por qué?» (M27 VIVE).
10. El reparto cuando dos filas reciben lo de más el mismo mes (M17 VIVE; casi equivalente).
11. Del inventario sin correr: la tarjeta PRO de lo básico (fila 36), CSV, `presupuesto.html` y lo de 1b sin mutante.

Lo que haría falta: poner al día achtest, pago_extra, v794/al, v782 `c22`, v7702 `t11` y `t66-dia` con la v7.111. Las seis se rompieron por cambios aprobados: 6cb, 6bh y K065. Además, una prueba para el `.ics` y otra para «¿Por qué?» del paso 4. El arreglo de las pruebas lo decide App. Yo no cambié nada.

## Lo que no comprobé

- Corrí con Chromium 1194 y la letra del contenedor. App usa 1243. Las causas de la tabla 2b están en el código (ids que ya no existen, K065, el margen de `#intCard`), no en el navegador. Pero no corrí con 1243.
- Nada en WebKit ni en iPhone.
- v7109test (200 estados × 6 meses) no lo corrí.
- Los 137 mutantes del inventario no los volví a correr todos: solo los 14 cuyo código cambió, y 31 nuevos.
- App dice que sus 42 carriles dan rc=0. No sé cuáles son. Las 10 rojas de la tabla 2b no deben de estar entre ellos (inferido).

## Archivos

En `/mnt/project-files/revision/k063-inventario-revision-2026-11-07-guiones/`:

- `mut.py`: el corredor. Copia la app, cambia un pedazo que sale una sola vez y corre la prueba con control.
- `muts.json`, `muts2.json` y `ctl.json`: los mutantes y los controles.
- `res*.jsonl` y `run*.out`: los resultados.
- `pordia.py` y `pordia.json`: los 4 estados de `t66-dia` en v7.107, v7.110 y v7.111.
- `registros/`: los registros de los controles rojos y de los mutantes que viven.

Mutantes: 31. 25 tienen un control verde con el que compararlos. M08b, M20, M21, M24, M25 y M26 tienen el control rojo. Controles: 28 de la lista y los de cada mutante.

Llamadas: modelo claude-opus-5-5, esfuerzo xhigh, sin subagentes. El contenedor se reinició dos veces. Recuperé 17 resultados de sus registros (rc inferido del Traceback; marcado `rc_inferido`). Empecé a las 07:26Z y terminé a las 09:21Z.

## Fuentes

- `app/index.html` de la v7.111 (2a312312), de la v7.110 (4f826336) y de la v7.107 (2302b53d), y las pruebas de 48d34068 (git). Son primarias.
- `docs/HOMECOMING-v7-SPEC.md` de 48d34068: 6bh (K064, K065), 6bf.6, 6cb, 6bz.7 y 6bj.4. Es primaria.
- El inventario de App y la revisión de Fable del hueco 10. Son de otros hilos. Usé sus tablas como punto de partida, y medí lo que digo de la v7.111.

## Cómo llegué aquí

Supuse que «tener prueba» quiere decir esto: la prueba pasa con la app sin cambio y falla con un mutante. Por eso pesé más la tabla 2b que los MUERE viejos. Una prueba roja con la app buena no avisa de nada. Las causas de las 10 rojas las saqué de sus registros. Dos son inferidas: los ₡1 de cazatest y `d_*` de v7702. Las relacioné con K064 por el tipo de diferencia; no seguí el código línea por línea. La lista 1b sale de una búsqueda con grep. Puede tener funciones de más (ayudas que no muestran nada) o de menos (números armados sin `money`). El riesgo principal: no corrí con Chromium 1243. Si App ve en verde alguna de las 10, la diferencia está en el navegador o en la letra, y hay que mirarla.
