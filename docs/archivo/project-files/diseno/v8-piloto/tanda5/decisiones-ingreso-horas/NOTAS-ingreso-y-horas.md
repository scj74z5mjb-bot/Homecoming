# Decisiones 1B y 2B · ingreso por semana, deudas sin cuota, y horas que salen de lo que trabajás

14 nov 2026, segunda versión (responde a la revisión independiente del hilo de Diseño, que dijo «no se entrega todavía»). Esta versión no ha vuelto a pasar por revisión.
Maqueta sobre la v8 real (`wv8/app`, puerto 8203), Chromium, reloj fijo 11 nov 2026 10:00 CR.
Nada de esto se construye sin el voto de Wil y sin la opinión del hilo de la app (matemática).

**Todo lo dibujado en «Propuesta» es un retoque para la captura.** La capa no cambia la app. Las cuentas de 2B están en la sección 4 y tienen una prueba que puede fallar.
**Todo lo que es regla queda como pregunta (sección 7). Aquí no se decide ninguna.**

Archivos: `capa.js` y `capa.css` (los retoques), `h.js` (arnés), `capturas.js` (35 capturas y comprobaciones; última corrida: «capturas: 35 · fallas: 0»), `prueba-2b.js` (la prueba de las cifras de 2B), `contraste-seg.py` (mide el selector en los píxeles), `imagenes.sh` (arma las 15 imágenes), `posiciones.json` (medidas y cuentas).
Los números de línea del código son los de `idx-v8-leer.html`; en `wv8/app/index.html` las que comprobé (3163, 3365, 3518, 4960–4998) son una más.

---

## 0. Qué decisión de Wil toca cada dibujo

Los dos dibujos **vuelven a abrir decisiones que Wil ya tomó por escrito.** No son ideas nuevas en un terreno vacío. Spec: `wv8/docs/HOMECOMING-v7-SPEC.md` (l. = línea).

### 1B · ingreso por semana, quincena o mes → toca U5, D4 y H1

| Decisión | Línea y cita | Qué le hace el dibujo |
|---|---|---|
| **U5** (6 oct) | l. 1886–1891: «U5 · Ingreso sin día de pago fijo. **Decidido (Wilmer, 6 oct):** «el barbero gana diario y es su propio jefe» (6l T7). Por eso se construye la variante **por día**. En la pregunta del ingreso aparece el enlace «¿Te entra por día o por semana?»…» y «Hay **dos modos**: «un día fijo del mes» (como hoy) y «no tengo día fijo». La quincena y la semana con su propio día de pago quedan para después.» | Mi dibujo es justo lo que U5 dejó «para después»: semana y quincena con su propio día de pago. Y no cubre lo que U5 sí decidió: el que gana por día. |
| **U5 salió de la beta** (14 oct, T059) | l. 2192: «~~v7.67 · Ingreso sin día fijo~~ · **Sale de la beta** (Wilmer, 14 oct, 6:21 p. m. CR, «todo lo recomendado»…; T059): U5 y el salario escolar (P35, PM9), salvo que alguna de las 5 a 8 personas gane así; ninguna lo dijo (T062)». l. 2790: «U5 salió de la beta (T059) y su código no existe.» | 1B lo vuelve a meter. La condición escrita era «alguna de las 5 a 8 personas». **La señal de ahora no viene de esas personas: viene de personas simuladas (agentes)**, en `/mnt/project-files/revision/2026-11-14-v8-persona-nueva.md`. La beta con gente no ha pasado. Si eso alcanza para reabrir U5 lo decide Wil. |
| **D4, 3bA** (20 oct) | l. 5918: «D4 · 20 oct, 01:56:57Z · «v7.66: 1A 2A 3aB 3bA» · 3bA: el campo «Día de pago» en la bienvenida, junto con «¿Ya pagaste?»». l. 6060–6061: «Va en la pantalla «¿Cuánto te llega al mes?», al lado del monto, en una fila de dos campos. Rótulo `f_payday`…» y vale un entero de 1 a 31. | Con «Semana», el campo deja de ser un número y pasa a ser una lista de días. Con «Quincena», el campo no sale. Con «Mes» queda como D4. |
| **H1 «A»** (12 oct) | l. 513: «salen de la pregunta del salario «Si lo que te entra cambia, poné lo de un mes flojo.» y «Si tenés negocio…»; queda la de quincena (en inglés «If you are paid twice a month, add both.», `ing_quin`, aprobada)». Y en la misma línea: «**Después de la beta**: «¿Cada cuánto te pagan?» (cada mes, cada quincena, cada semana, por mes con adelanto) y cuánto llega en cada pago (no «la mitad»); cambia `paydays()`, el recibo y `mathcheck.py`.» | 1B adelanta ese «después de la beta». Con «Quincena» como opción, la nota aprobada «Quincena: sumá las dos.» ya no tiene sentido y sale (texto 8). A mi dibujo le falta «por mes con adelanto». |
| **«Twice a month»** (12 oct) | l. 1257–1258: ««Every two weeks» es cada dos semanas (26 pagos al año), no la quincena (24)» y `ob_h3note` (en): «Paid twice a month: add both. If it changes, use a slow month.» | Mi inglés usa «Twice a month» en el selector, pero «each paycheck» en la pregunta. Duda abierta, sección 5. |

**Mi dibujo y el formulario de U5 (l. 1894–1938), lado a lado:**

| | U5 (escrito, sin código) | Mi dibujo |
|---|---|---|
| Dónde | La misma pantalla del ingreso | La misma pantalla del ingreso |
| Cómo se entra | Un enlace debajo del campo: `ob_h3_door` «¿Te entra por día o por semana?» | Un selector de tres arriba del monto: Semana, Quincena, Mes |
| Qué pide | Lo de un día (`ob_q3d`) y cuántos días a la semana (`ob_q3days`) | Lo de una semana o de una quincena, y el día de pago |
| Qué guarda | `S.salary = round(día × días × 52 ÷ 12)`, `S.payEvery` `'free'`/`'fixed'`, `S.workDays` | Nada: es un dibujo. Qué se guarda es pregunta para el hilo de la app |
| Día de pago | No hay: en modo libre el período es el mes del calendario y no hay «Hoy te pagan» | Cada frecuencia tiene el suyo (sábado; quincena sin decidir; 1–31) |
| Lo flojo | «Se pide lo de un día flojo, como el «mes flojo»» | «Semana floja», «quincena floja», «mes flojo» |
| Ajustes | El `.seg` con `pay_fixed` / `pay_none` | No dibujado |
| El que cobra por semana | «Quien cobra por semana (asalariado) pone su semana ÷ días. Es un costo conocido» | Escribe su semana |
| El que gana por día (el barbero) | Es el caso para el que se hizo | **No cubierto** |

Se parecen en: una sola pantalla, la idea de «lo flojo» y el `.seg`. La cuenta × 52 ÷ 12 es la de U5; yo no la uso ni la propongo, queda como pregunta 1. Son distintos en lo de fondo: U5 quitaba el día de pago; el mío pone uno por frecuencia, que es lo que U5 dejó fuera a propósito.

### 1B · deuda sin cuota fija

No hallé en el spec ninguna decisión escrita sobre deudas sin cuota. Busqué «sin cuota», «informal», «vecino», «familiar» y `wz_err_min`: solo sale el «préstamo familiar sin intereses» de los escenarios de ejemplo (l. 229). No leí el spec entero.

### 2B · las horas salen de lo que trabajás → toca U6, la tarjeta «Meses de trabajo» y la regla de 40 horas

| Decisión | Línea y cita | Qué le hace el dibujo |
|---|---|---|
| **U6** | l. 2053: «La regla de la avalancha («una semana de trabajo, 40 horas») y las metas de horas 8/40/173 siguen en 40 h y 173 h para todos. Se mira en la beta si alguien lo nota.» l. 2796: «**g. Lo que no cambia** (U6): las metas 8/40/173 h, la regla de 40 horas de la avalancha…» | 2B cambia justo lo que U6 dijo que no cambia. Y «se mira en la beta»: la beta no ha pasado; lo notó una persona simulada. |
| **Tarjeta «Meses de trabajo»** (3 nov) | l. 4832: ««unos {m} meses de trabajo», con {m} = las horas de la cajita ÷ 173, redondeado (Wilmer, tarjeta «Meses de trabajo», 3 nov 03:54:43Z).» | 2B cambia el 173 de esa tarjeta por las horas de la persona (`d2-hoy-meses-de-trabajo-440-dia.png`). |
| **Regla de 40 horas** | l. 226: «la más cara primero si ahorra una semana de trabajo (40 horas) o más en intereses; si no, la más pequeña primero… La regla de 40 horas es una decisión de producto: ningún estudio da ese número». l. 605: «Se recomienda la avalancha solo si ahorra al menos una semana de trabajo (40 horas) en intereses; si no, la bola de nieve.» | Si «una semana» pasa a ser la de cada quien, **cambia qué camino recomienda la app** a quien trabaja más o menos de 40 h. Caso con cifras en la sección 4 y dibujado en `d2-orden-recomendado-440-dia.png`. Es lo más importante de 2B. |

---

## 1. Diagnóstico (comprobado en el código de la v8 y en pantalla)

### Decisión 1 · el ingreso

| Qué | Hoy |
|---|---|
| Qué pregunta | Bienvenida, «Paso 3 de 4»: `ob_q3` «¿Cuánto te llega al mes?», `ob_h3hint` «Salario, pensión, alquileres o tu negocio.», campos `ob_amount` «Monto (₡)» y `f_payday` «Día de pago», nota `ob_h3note` «Quincena: sumá las dos. Si cambia, poné un mes flojo.» (línea 3381–3382). |
| Qué exige | Un monto y un día entero del 1 al 31 (`onbDayOk`, línea 3394). Con «sabado» sale `wz_err_due` «El día que toca pagar va del 1 al 31.» (habla de pagar, no de cobrar). Lo vi en pantalla: `capturas/c-bv-ingreso-esta-440-dia.png`. |
| Qué guarda | `S.salary` (al mes) y `S.payday` (1–31) (`onbFinish`, línea 3442). No hay ningún dato de «cada cuánto». |
| Lo que ya existe y no está en la bienvenida | La hoja «Lo que te llega al mes» (Ajustes y Tu plata) ya pregunta `pp_q_ask` «¿Cada cuánto te pagan?» con dos opciones: `pp_q_m` «Una vez al mes» y `pp_q_q` «Por quincena», y con quincena pide `pp_q_first` «Lo que te llega del 1 al 15» (`pfQAsk`, línea 3896). Guarda `S.pro.q = {on, a}`. La quincena de la app es fija: «Del 1 al 15» y «Del 16 al fin de mes» (`proQuin`, línea 3719). Semana no existe en ningún lado. |
| Quién lee el dato | `S.salary`: la tarifa por hora (`hourly`, línea 3143: salario ÷ `S.hours`) y con ella todas las horas de la app; «lo que te queda» (`monthParts`, línea 3340); la quincena; ¿Y si…? «aumento» (línea 5315); Ajustes. `S.payday`: «Hasta tu día de pago» (`paydays`, línea 3639), «¿Te pagan el 30?» (línea 4142), el recordatorio del día de pago en el calendario (línea 5086), Ajustes. |

### Decisión 1 · la deuda sin cuota fija

| Qué | Hoy |
|---|---|
| Qué pregunta | Armá tu plan, «Paso 1 de 4 · Tus deudas» (línea 4984–4990): `f_type` «Tipo» con un selector de tres (`type_card` «Tarjeta», `type_loan` «Préstamo», `type_cuotas` «Compra a cuotas»), `f_name`, `wz_bal_l` «¿Cuánto debés hoy?», `wz_rate_l` con la casilla `wz_rate_unknown` «No la sé», `wz_min_loan_l` «Cuota del mes» y `f_due` «Día que toca pagar», `f_insm` «Pólizas al mes (opcional)». |
| Qué exige | `wizRead` (línea 4807–4808): saldo, tasa (o «No la sé»), pago mayor que 0 (`wz_err_min` «Falta el pago del mes.») y día del 1 al 31 (`wz_err_due`). La hoja de «+ Agregar una deuda» y «Cambiar» en Deudas exige lo mismo (línea 5252). Lo que llega de otro teléfono o de un archivo también exige `min` y `due` numéricos (línea 5470 y 5475). |
| Qué guarda | Por deuda: `type, balance, apr, aprUnknown, min, due, ins`. |
| Quién lee `min` y `due` | El motor (`simulate`) y la lista del mes (`monthPayments`, línea 3326); Hoy (el pago que sigue, `focus_body` «Toca pagar el {date}.», «¿Ya pagaste?», «Ver los N pagos del mes»); Deudas (fila, «Cuánto va a cada deuda este mes», deuda por deuda, hoja de la deuda con `dv_min_loan` y `dv_due`); la quincena (`dueThisMonth ≤ 15`, línea 3721); el calendario .ics (línea 5070); «Ya pagué» (propone la cuota). |
| Probado en pantalla | Escribí en `S` una deuda con `min: 0` (sin pasar por el formulario). **El motor de hoy no se cae**: con ₡10,000 de más, se los da al vecino (es la más pequeña, bola de nieve) y dice «Terminás todo en unos 9 meses»; sin nada de más, el vecino espera a que termine la refri y dice «unos 11 meses» (`capturas/c-deudas-rafa-prop.png` y `c-deudas-rafa-prop0.png`). Esto no está validado con `mathcheck.py`. Con `due: 0`, Hoy dice **«Toca pagar el 0 de noviembre.»** y saca «¿Ya pagaste? Vecino · 0 de noviembre» (`capturas/hallazgo-hoy-toca-pagar-el-0.png`, de un estado de exploración). O sea: quitar la validación no alcanza. |

### Decisión 2 · las horas

| Qué | Hoy |
|---|---|
| ¿La bienvenida pregunta las horas? | **Sí, ya existe.** «Paso 4 de 4»: `ob_h_q` «¿Cómo es tu semana de trabajo?», `ob_h_lead`, cuatro opciones (20, 40, 48, 60 h con `ob_h_c20…c60`), `ob_h_other` «Otro número» (abre `ob_h_label` «Horas a la semana»), `ob_see` «Ver mis horas» y `ob_h_skip` «No sé» (línea 3386–3389). Ajustes tiene además `f_hours_w` «Horas que trabajás a la semana». Por eso **no uso «¿Cuántas horas trabajás por semana?»**: la pregunta ya tiene frase en el diccionario. |
| Qué guarda | `S.hours` = horas al mes = `round(horas por semana × 52 ÷ 12)` (`onbHm`, línea 3395; Ajustes, línea 5391). 48 h → 208. «No sé» → 40 h → 173. |
| Dónde SÍ se usan sus horas | La tarifa por hora: `hourly = S.salary ÷ S.hours` (línea 3143). Con eso salen «1,741 h», «36 h» y «a ₡X la hora de trabajo». |
| Dónde se usan 173 y 40 fijos | (a) Hoy, «unos {m} meses de trabajo»: `Math.round(th/173)` (línea 3518). (b) Las metas de horas: `MS=[8,40,173,346,519,1038,2076]` (línea 3365), que mueven «Faltan N h para …» en Progreso y el tarrito (`jarState`, línea 3163) y los 7 logros de horas (línea 5124). (c) **El orden recomendado, en cuatro lugares:** `recA=hourly()>0&&dh>=40` en `renderWiz` (línea 4998) decide cuál camino se sugiere; y `dh<40` tres veces en `wizWhy` (líneas 4960, 4965 y 4970) decide si la frase dice «menos de una semana de tu trabajo». La primera versión de estas notas solo citaba la 4998. (d) Textos con el número escrito: `achh_h40` «40 horas de vuelta a casa.», `achh_h173` «173 horas de vuelta.», `achh_h346`, `achh_h519`, `achh_h1038`, `achh_h2076`, `stk_h8` «8 HORAS», y el consejo `tip11` «Un mes de trabajo de 40 horas por semana tiene unas 173 horas. La app usa las tuyas para medir tu deuda.» |

---

## 2. Lo dibujado (15 imágenes)

A 440 × 956, deviceScaleFactor 2, de día, salvo las que dicen 320 o noche. «Como está» lleva banda oscura y «Propuesta» banda índigo, con el rótulo dentro. Toda imagen con texto nuevo lo dice en el rótulo: «texto nuevo, sin aprobar». Las miré todas después de armarlas.

### Decisión 1

| Imagen | Qué enseña |
|---|---|
| `d1-bienvenida-ingreso-440-dia.png`, `-320-dia.png`, `-440-noche.png` | Arriba, lo que le pasó a Don Rafa: ₡300,000 adivinados, «sabado» y el error. Abajo: la pregunta cambia a «¿Cuánto te llega por semana?», un selector de tres (Semana, Quincena, Mes), el monto (₡90,000) y «Día de pago» como lista de días (sábado). |
| `d1-bienvenida-ingreso-tres-estados-440-dia.png` | Los tres estados lado a lado. Semana: monto y día de la semana. Quincena: solo el monto; **el día de pago queda sin decidir** (lo dice el rótulo; ya no sale la frase «Usamos el 15 y el último día del mes», que afirmaba una regla que nadie decidió). Mes: monto y día del 1 al 31, como hoy; **la nota sí cambia** («Si cambia, poné un mes flojo.», sin «Quincena: sumá las dos.»). El rótulo anterior decía «como hoy» y era falso. |
| `d1-formulario-deuda-440-dia.png` (tres paneles), `-320-dia.png`, `-440-noche.png` (dos) | Arriba: el vecino, «Falta el pago del mes.». En medio (solo a 440 de día): la casilla «Sin cuota fija» **debajo de «Tipo»**, antes de los campos, sin marcar. Abajo: marcada; cuota, día y pólizas no salen. |
| `d1-deudas-camino-440-dia.png` (tres paneles) | «El camino a casa» (`data-reac="camino"`, la capa de `reacomodo-deudas` leída tal cual). Arriba: «Este mes ₡10,000 · cuota · toca pagar el 30» (cuota y día inventados). En medio: «Este mes ₡10,000 · lo de más · sin cuota fija»: los ₡10,000 son lo de más (arriba dice «Lo de más ₡10,000»), no una cuota. El aro grande no es mío: lo pone la capa del camino en la deuda que recibe lo de más. Abajo: sin nada de más, solo «Sin cuota fija», y el plan dice 11 meses. |
| `d1-hoy-dos-formas-440-dia.png` (tres paneles, lado a lado) | Con la refri ya pagada este mes. Como está: «₡10,000 · Tu próximo pago · Vecino · Toca pagar el 30 de noviembre.». **Forma A:** igual, con «Sin fecha de pago.». **Forma B:** una deuda sin cuota nunca es «Tu próximo pago»; Hoy dice «Todo lo de este mes está pagado · ₡50,000 en total…» y el vecino vive solo en Deudas. Antes de pagar la refri, la forma B enseña la refri con su fecha, igual que hoy (`capturas/c-hoy-formaB-refri-pendiente.png`). |

Cómo se arman Deudas y Hoy: el vecino va en `S` con `min: 0`. Las cifras (₡10,000 este mes, 9 meses, 11 meses) **las pinta la app con su motor de hoy**; yo solo cambio la línea chica y la frase de la fecha.
**Ojo con la forma B:** está capturada sin nada de más (₡50,000 al mes) y la pinta la app sola, sin retoque. La forma A y «Como está» van con ₡60,000 (₡10,000 de más). No es el mismo estado. Con ₡10,000 de más, el motor de hoy se los da al vecino y lo pone como próximo pago: qué hace Hoy con lo de más en la forma B es la pregunta 11.

### Decisión 2

| Imagen | Qué enseña |
|---|---|
| `d2-bienvenida-horas-440-dia.png`, `-320-dia.png`, `-440-noche.png` | Un solo panel: la pregunta de las horas **ya existe** y no cambia. Con 48 h marcada. |
| `d2-hoy-meses-de-trabajo-440-dia.png` | Marce (48 h, ₡950,000, debe ₡7,950,000). Arriba «1,741 h · unos 10 meses de trabajo». Abajo «unos 8 meses de trabajo». |
| `d2-progreso-semana-de-trabajo-440-dia.png` | Marce con sus dos pagos. Arriba «36 h · Faltan 4 h para una semana de trabajo.». Abajo «Faltan 12 h para una semana de trabajo.» |
| `d2-orden-recomendado-440-dia.png` | **Lo más importante de 2B.** Armá tu plan, paso 4, una persona de ejemplo con 48 h. Arriba: «Te sugiero empezar por Tarjeta» (la más cara). Abajo: «Te sugiero empezar por Préstamo» (la más pequeña). Mismos datos; cambia solo cuánto vale «una semana». Cuenta en la sección 4. |

---

## 3. Por qué esta forma (y la otra que vi)

**Ingreso.** La pregunta sigue siendo una sola pantalla y el mismo paso («Paso 3 de 4»). El selector va arriba del monto, así que se pasa por él antes de escribir. La pregunta cambia con lo que tocás: nadie tiene que traducir «semana» a «mes». Para semana, «Día de pago» es la lista del teléfono con los siete días, y el error de «sabado» ya no puede pasar. Campos: hoy 2; semana 2 + un toque; quincena 1 + un toque; mes 2.
*La otra forma (no dibujada):* una pantalla aparte antes del monto, «¿Cada cuánto te pagan?» (frase que ya existe), con opciones grandes como la de las horas. Se lee más fácil y no depende de ver un selector, pero es una pregunta más (5 pasos en vez de 4). No tengo ninguna frase de Wil sobre cuántos pasos quiere; la primera versión decía «Wil pidió menos» y eso no tenía fuente: lo quité.
*Y la de U5* (enlace debajo del campo): tabla en la sección 0.

**Monto variable.** Dibujé «Si cambia, poné una semana floja.», igual que la regla aprobada para el mes («poné un mes flojo») y que U5 («lo de un día flojo»). Para Don Rafa da ₡90,000, un número del informe. Queda como pregunta para Wil: ¿semana floja o semana normal?

**Deuda.** Una casilla «Sin cuota fija», el mismo componente que «No la sé». Sale solo en «Préstamo». La revisión pidió probarla **antes** de los campos de cuota y día: ahora va debajo de «Tipo» y de su ayuda. Medido: 12 px arriba, 20 px abajo, 44 px de alto, a 440 de día, 320 de día y 440 de noche (`posiciones.json`, `casilla-espacio-*`). Lo bueno: la persona decide antes de llegar a los campos y nunca ve los que no le tocan. Lo malo: queda justo debajo de la ayuda que dice «Préstamo: cuota fija.» (sección 5, textos por cambiar).
*La otra forma (no dibujada):* un cuarto tipo en el selector («Sin cuota»). Con tres opciones «Compra a cuotas» ya ocupa dos renglones; cuatro no probado.

**Deudas.** La línea decía «Este mes ₡10,000 · sin cuota fija», que se contradice y no dice de dónde salen los ₡10,000. Ahora dice «Este mes ₡10,000 · lo de más · sin cuota fija», con `row_more` («Lo de más», en minúscula a media línea). Si se construye, tiene que ser una sola frase del diccionario con sus huecos, no pedazos pegados.

**Hoy.** Dos formas, las dos dibujadas (antes solo la A). No elijo: depende de la pregunta 11.
- **A:** la deuda sin fecha puede ser «Tu próximo pago» si el plan le asigna lo de más, y dice «Sin fecha de pago.». Un lector sin contexto leyó «₡10,000 · Tu próximo pago» como una obligación que la app inventó.
- **B:** una deuda sin cuota nunca es «Tu próximo pago». Sale la siguiente que sí tiene fecha, o «Todo lo de este mes está pagado». Es más fiel a «le pago cuando puedo», pero esconde al vecino donde la app empuja a pagar.

---

## 4. Las cuentas de 2B y la prueba que puede fallar

### Meses y semana (datos del informe, perfil F, Marce)

48 h por semana, ₡950,000 al mes, carro ₡7,500,000 al 11 % y tarjeta ₡450,000.

- Mes de trabajo de ella: 48 × 52 ÷ 12 = 208 h (es `S.hours`, lo que la app ya guarda).
- Tarifa: 950,000 ÷ 208 = ₡4,567.31 la hora (`hourly()`, la app).
- Deuda en horas: 7,950,000 ÷ 4,567.31 = 1,740.6 → **1,741 h** (la app).
- **Como está:** 1,741 ÷ 173 = 10.06 → «unos **10** meses de trabajo» (pintado por la app).
- **Propuesta:** 1,741 ÷ 208 = 8.37 → «unos **8** meses de trabajo» (la capa, con la frase `h_months`).
- Pagos anotados por «Ya pagué»: carro ₡210,000 y tarjeta ₡40,000. Baja la deuda ₡167,570. 167,570 ÷ 4,567.31 = 36.69 → **36 h** (la app; coincide con el informe).
- **Como está:** 40 − 36 = «Faltan **4** h para una semana de trabajo.» (pintado por la app).
- **Propuesta:** 48 − 36 = «Faltan **12** h para una semana de trabajo.» (la capa, con `jar_left` y `ms_40`).

### El orden recomendado: un caso donde cambia

**Con los datos de Marce no cambia:** su tarjeta es a la vez la más pequeña y la más cara; los dos caminos dan lo mismo (diferencia ₡0). Armé una persona de ejemplo donde sí cambia (estado `orden` de `h.js`):

- ₡950,000 al mes, 48 h por semana (₡4,567.31 la hora).
- Tarjeta: debe ₡2,000,000 al 36.48 %, mínimo ₡80,000. Préstamo: debe ₡1,000,000 al 15 %, cuota ₡40,000.
- Paga ₡150,000 al mes (₡30,000 de más).

Lo que dio **el `simulate` de la app, en la página** (no a mano; `posiciones.json`, `orden-cuenta`):

| | La más pequeña primero (Préstamo) | La más cara primero (Tarjeta) |
|---|---|---|
| Intereses | ₡1,363,843 | ₡1,160,191 |
| Meses | 30 | 28 |

La más cara ahorra ₡203,652 = 203,652 ÷ 4,567.31 = 44.59 → **45 h**.

- **Como está:** 45 ≥ 40 → «Te sugiero empezar por Tarjeta. Te ahorra ₡203,652 de intereses frente a empezar por la más pequeña.»
- **Propuesta:** 45 < 48 → «Te sugiero empezar por Préstamo. Es la más pequeña: la ves en cero en 15 meses. La más cara te ahorraría ₡203,652 de intereses, menos de una semana de tu trabajo.»

O sea: con 2B, a esta persona la app le sugiere el camino que le cuesta ₡203,652 más y dos meses más. Pasa con cualquiera que trabaje más de 40 h y cuyo ahorro caiga entre 40 y su semana. Al revés, a quien trabaja 20 h la app le sugeriría la más cara con ahorros de 20 a 39 h (no lo capturé). Si esto es lo que se quiere es la pregunta 19.

Cómo lo capturé: solo en la página de la captura cambié el 40 por `hoursW()` en `renderWiz` (una vez) y en `wizWhy` (tres veces). Todo lo demás, frases incluidas, lo pinta la app. `capturas.js` falla si no halla el 40 exactamente una vez en `renderWiz`, si el ahorro no cae entre 40 y la semana de la persona, o si la pantalla no cambia.

### La prueba: `prueba-2b.js`

- «Como está» **se lee del texto que pintó la app**, antes de tocar nada, y se compara con `round(th ÷ 173)` y con `40 − h`, calculados en node (no en la capa). Las horas (`th`, `h`) se leen de la app; no las recalculo.
- «Propuesta» se lee del texto que quedó después de la capa y se compara con `round(th ÷ S.hours)` y `hoursW() − h`.
- Si la capa no halla la frase de la semana (`D.semana()` nulo), cuenta como falla.
- Dos estados para los meses: Marce (1,741 h) y `filo` (1,471 h: 1,471 ÷ 173 = 8.50 → 9, pero ÷ 174 = 8.45 → 8).

Corrida normal: «todo ok (7 de 7)», sale con 0. **La vi fallar tres veces, a propósito:**

| Sabotaje | Qué imita | Qué pasó |
|---|---|---|
| `MES=174` | La regla de hoy mal escrita | Falla en `filo` («unos 9 meses» contra 8 esperado). Sale con 1. Con las 1,741 h de Marce **no** falla (174 también da 10): por eso existe `filo`. |
| `SEM=41` | La semana de hoy mal escrita | Falla («Faltan 4 h» contra 5). Sale con 1. |
| `CAPA=173` | La capa pinta la propuesta con 173 | Dos fallas (pinta 10 y 9 en vez de 8 y 7). Sale con 1. |

La prueba y los sabotajes los diseñé yo solo; no los diseñó otro.

---

## 5. Textos

### Ya existen (clave del diccionario)
`ob_step`, `ob_q3` (pregunta, en «Mes»), `ob_h3hint`, `ob_amount`, `f_payday`, `days` («lunes,martes,…,domingo»; de ahí sale la lista), `ob_next`, `pp_q_ask` (nombre del selector para el lector de pantalla; no se ve), todo el formulario de deuda (`f_type`, `type_*`, `wz_*`, `f_due`, `f_insm`), `wz5_month_l` («Este mes»), `row_more` («Lo de más»), `h_months`, `jar_left`, `ms_40`, las frases del paso 4 (`wz4_why_*`) y toda la pantalla de las horas (`ob_h_*`).

### TEXTO NUEVO, sin aprobar (10 frases, todas de la decisión 1; la 2 no trae ninguna)
Ojo: el LEEME de la tanda pone un máximo de 3 por propuesta. Aquí no cabe: lo decide Wil.

| # | Dónde | Español | Inglés |
|---|---|---|---|
| 1 | Bienvenida, pregunta con «Semana» | ¿Cuánto te llega por semana? | How much reaches you each week? |
| 2 | Bienvenida, pregunta con «Quincena» | ¿Cuánto te llega por quincena? | How much reaches you each paycheck? **(duda, abajo)** |
| 3 | Selector | Semana | Weekly |
| 4 | Selector | Quincena | Twice a month |
| 5 | Selector | Mes | Monthly |
| 6 | Nota, semana | Si cambia, poné una semana floja. | If it changes, use a slow week. |
| 7 | Nota, quincena | Si cambia, poné una quincena floja. | If it changes, use a slow paycheck. **(duda, abajo)** |
| 8 | Nota, mes. Es `ob_h3note` sin su primera mitad, «Quincena: sumá las dos.», que H1 dejó aprobada (l. 513) | Si cambia, poné un mes flojo. | If it changes, use a slow month. |
| 9 | Casilla del formulario y línea chica de la deuda (la misma frase; a media línea va en minúscula) | Sin cuota fija | No fixed payment |
| 10 | Hoy, forma A, en lugar de «Toca pagar el {date}.» | Sin fecha de pago. | No due date. |

Cambio desde la primera versión: la 7 ya no dice «Usamos el 15 y el último día del mes.». Era una regla sin decidir.

**Duda del inglés de la quincena (sin resolver, la decide Wil):** ¿«each paycheck» o «twice a month»? El spec dice que «Every two weeks» no es la quincena (l. 1257) y aprobó «twice a month». El diccionario ya tiene las dos formas para la misma frase en español: `pp_q_eb` «Por quincena» / “By paycheck” y `pp_q_q` «Por quincena» / “Twice a month”. «Paycheck» no dice cada cuánto (el que cobra por semana también recibe un «paycheck»), y aquí va al lado de «Weekly». Con «twice a month» la 2 sería “How much reaches you twice a month?”, que se puede leer como el total, y la 7 no tiene forma corta («a slow half-month»). No elegí.

### Textos que ya existen y habría que cambiar si se construye (no los reescribí)
- 1B, deuda: **`wz_type_h` «Tarjeta: pago mínimo. Préstamo: cuota fija. Compra a cuotas: sin intereses.»** (en inglés «Loan: fixed installment.»). Queda justo encima de la casilla «Sin cuota fija» y la contradice. Se ve en las tres imágenes del formulario.
- 1B, ingreso: `wz_err_due` «El día que toca pagar…» sale en el campo del día de pago. `ob_h3note` y `ing_quin` («Si te pagan por quincena, sumá las dos.», aprobada en H1). `ob_reveal_hint_h`. `pp_q_m` y `pp_q_q` (la hoja del ingreso tendría tres opciones).
- 1B, Deudas: la línea chica de la capa del camino se arma con pedazos; con «lo de más» y «sin cuota fija» necesita su propia frase.
- 2B: `achh_h40`, `achh_h173`, `achh_h346`, `achh_h519`, `achh_h1038`, `achh_h2076` (traen el número fijo), `tip11`, y los stickers con número (`stk_h8`).

---

## 6. Todas las pantallas que cambiarían (el tamaño)

### 1B · ingreso por semana, quincena o mes
1. Bienvenida, «Paso 3 de 4» (dibujada).
2. Bienvenida, «Tus horas»: la tarifa sale del ingreso al mes.
3. Hoy: «Hasta tu día de pago» y su recibo; «¿Te pagan el 30?».
4. Tu plata: lo que te queda, por día y por semana, «Cuando te pagan, en este orden», la cajita y la hoja de la quincena.
5. Hoja «Lo que te llega al mes» (Ajustes y Tu plata): «¿Cada cuánto te pagan?» pasa de dos a tres opciones.
6. Ajustes: filas del ingreso y del día de pago.
7. Recordatorio del día de pago en el calendario.
8. ¿Y si…? «aumento».
9. Todas las horas de la app (dependen de la tarifa).
10. Por debajo: `paydays()`, el recibo y `mathcheck.py` (lo dice H1, l. 513); respaldo y validación de lo que llega, CSV, datos de ejemplo, borrador del PRO. No comprobado uno por uno.

### 1B · deuda sin cuota fija
1. Armá tu plan, paso 1 (dibujada) y su validación.
2. Hoja de «+ Agregar una deuda» y «Cambiar» en Deudas (misma validación).
3. Deudas: la fila (dibujada), «Tus pagos / Lo de más», «Cuánto va a cada deuda este mes», deuda por deuda, hoja de la deuda («Cuota del mes», «Día que toca pagar»).
4. Hoy: el pago que sigue (dibujadas las dos formas), «¿Ya pagaste?», «Ver los N pagos del mes».
5. Armá tu plan, pasos 2 a 4 y el resumen («además de esos {mins}», el orden, el porqué).
6. Tu plata: «Cuando te pagan, en este orden» y la quincena (reparte por día de vencimiento).
7. Progreso: «Tu lista» (fechas de fin) y los logros de pagar a tiempo.
8. Anotar y «Ya pagué» (hoy propone la cuota).
9. Calendario .ics de las deudas.
10. El motor y `mathcheck.py`; la validación de otro teléfono y de archivo (hoy exige cuota y día).

### 2B · las horas salen de lo que trabajás
1. Hoy: «unos N meses de trabajo» (dibujada).
2. Progreso: «Faltan N h para …» (dibujada).
3. **Armá tu plan, paso 4: cuál camino se sugiere y la frase del porqué** (`renderWiz` l. 4998 y `wizWhy` l. 4960, 4965, 4970) (dibujada).
4. El tarrito: se llena contra la meta siguiente; cambia el nivel.
5. Tus logros: los 7 de horas (meta, «36 de 40 h», frase con número, sticker).
6. El consejo `tip11`.
7. Avisos de logro nuevo.
No cambian: la bienvenida, Ajustes y la tarifa por hora.

---

## 7. Preguntas para el hilo de la app (sin contestar)

**Antes de todo**
0. ¿Se reabren U5, D4, H1 y U6 con una señal que viene de personas simuladas y no de la beta? Lo decide Wil; las citas están en la sección 0.

**Ingreso**
1. ¿Cómo se pasa de semana a mes: × 52 ÷ 12 (₡90,000 → ₡390,000; es la cuenta de U5) o × 4 (₡360,000)? ¿Y de quincena: × 2, o × 26 ÷ 12 si cobra cada 14 días?
2. ¿Se guarda lo que la persona escribió (monto y cada cuánto) y el mes se calcula, o se guarda solo el mes? U5 guardaba solo el mes y `S.payEvery`.
3. Con semana, ¿qué es «Hasta tu día de pago»: el sábado que viene? ¿Y «lo que te queda»: del mes o de la semana? U5 lo resolvía sin día de pago (mes del calendario).
4. Con quincena, ¿cuál es el día de pago: se asume el 15 y el último día (como ya hace «Del 1 al 15») o se pregunta? En el dibujo quedó sin decidir. J cobra por quincena y se quejó de tener un solo día.
5. La hoja del ingreso ya guarda la quincena en `S.pro.q` con «lo que te llega del 1 al 15». ¿La bienvenida escribe ahí mismo? Con semana no hay nada parecido.
6. Las horas: ₡90,000 por semana y 48 h por semana dan la tarifa directo (90,000 ÷ 48). ¿Se sigue pasando todo a mes?
7. ¿Qué pasa con el aguinaldo y con «¿Te pagan el 30?» si cobra por semana? ¿Y el que gana por día (el barbero de U5) y el de «por mes con adelanto» (H1)?

**Deuda sin cuota**
8. ¿Entra en el orden del plan? Hoy, con `min: 0`, entra: recibe lo de más si es la más pequeña, o espera a que otra termine.
9. ¿Cuánto se le asigna si no hay nada de más? Hoy: nada hasta que otra deuda termina. ¿Eso se dice en pantalla?
10. ¿Cuenta en «lo que te queda» y en «Tus pagos»? Hoy no suma a «Tus pagos» (cuota 0).
11. ¿Puede ser «Tu próximo pago» en Hoy (forma A) o nunca (forma B)? En la forma B, ¿dónde ve la persona lo de más que el plan le asignó al vecino? ¿Sale en «¿Ya pagaste?», en los pagos del mes, en el calendario y en la quincena, que usan el día?
12. ¿Qué se guarda en `due`? Con 0, Hoy dice «Toca pagar el 0 de noviembre». La validación de otro teléfono exige número.
13. ¿Cuenta para los logros de pagar a tiempo?
14. Si solo hay deudas sin cuota y nada de más, el plan no termina nunca. ¿Qué dice la app?
15. ¿Con tasa? El vecino va al 0 %; un prestamista sin cuota fija cobra intereses. ¿Se deja la tasa como está?

**Horas**
16. ¿El mes de trabajo es `S.hours` (round(h × 52 ÷ 12)) también para las metas? Con 48 h: 208, 416, 624, 1,248 y 2,496 en vez de 173, 346, 519, 1,038 y 2,076.
17. ¿La semana es `hoursW()` (48)? ¿Y «una jornada completa» (hoy 8 h)? La app no sabe cuántos días trabaja.
18. Los logros ya ganados se guardan con el número en el nombre (`h40`, `h173`). Si alguien cambia sus horas en Ajustes, ¿pierde o gana logros? ¿Qué pasa con los stickers?
19. **La regla de 40 horas (l. 226 y l. 605; código l. 4998 y l. 4960–4970): ¿pasa a las horas de cada quien?** Con el caso de la sección 4, la app deja de sugerir la más cara y la persona paga ₡203,652 más. ¿O la regla se queda en 40 para todos aunque el resto de 2B cambie? El spec dice que el 40 «es una decisión de producto».
20. Con «No sé» (40 h), ¿todo queda como hoy?

---

## 8. Crítica de mis dibujos

**Lo que se ve mal o flojo**
- **El selector de la bienvenida puede no verse.** Viene marcado en «Mes» y la pregunta dice «al mes», igual que hoy. Don Rafa puede escribir sin tocarlo. No probado con nadie.
- **El selector, medido** (`contraste-seg.py`, sobre los píxeles): ahora va vestido como el de «Tipo» de Armá tu plan, con los mismos tokens (`--cr-field`, `--cr-block`, `--cr-celeste`, `--cr-indigo`, `--cr-ink`). De noche, antes, la opción marcada y la barra tenían el mismo color (39, 46, 61); ahora la marcada es (52, 63, 96). Letra marcada contra su fondo: 5.78:1 de día y 6.16:1 de noche. Letra sin marcar: 14.14:1 y 12.08:1. **El relleno de la marcada contra la barra sigue bajo: 1.27:1 de día y 1.31:1 de noche**, igual que el selector de «Tipo» de la app. La marca se sostiene en la letra (negrita y de color), no en el relleno. No inventé un color para subirlo.
- **A 320, el día de la semana baja a letra de 15** para que quepa «miércoles» (a 440 va en 20, como el monto). Con 7 cifras cabe (`capturas/c-bv-ingreso-prop-semana-largo-320-dia.png`).
- **La lista de días es el control del navegador** (el mismo `<select>` que la app usa para el mes de un gasto del año). En iPhone se ve y se abre distinto. No comprobado.
- **Quincena es el estado menos resuelto:** no pregunta día y no dice cuál usa.
- **La casilla queda debajo de «Préstamo: cuota fija.»**, que la contradice, y no dice qué va a hacer el plan con esa deuda. Esa frase no existe porque la regla no existe.
- **En Hoy, forma A, «₡10,000 · Tu próximo pago»** se lee como una cuota inventada. En la forma B, «Todo lo de este mes está pagado» mientras se le debe al vecino puede leerse como «ya no debo nada este mes». Ninguna de las dos está probada con nadie.
- **En Deudas, el vecino sale primero en el camino aunque no reciba nada** (panel de abajo). El orden es el del plan, pero se lee como «empezá por aquí».
- **La banda índigo de «Propuesta» se pega al encabezado índigo de la app** en las imágenes de Hoy, Progreso, bienvenida y el paso 4. Es la herramienta; el rótulo se lee, pero el corte no.
- **De 2B siguen sin dibujar** el tarrito, los 7 logros y los stickers.

**Dudas nuevas que abren**
- «Semana floja» da un ingreso bajo: con ₡90,000 × 52 ÷ 12 = ₡390,000 y lo básico real, «lo que te queda» puede salir negativo siempre. U5 ya lo sabía: «Flojo × 52 ÷ 12 da menos que un mes flojo real».
- ¿Y el que cobra por día, o por trabajo terminado? Tres opciones no lo cubren; U5 sí cubría al de por día.
- F no sabía si poner lo suyo o lo de la casa. Esto no lo toca.
- La refri (₡25,000 por quincena, saldo ₡420,000) sigue sin poderse anotar como es. En la maqueta va como préstamo al 0 %.
- Con 2B, «unos 8 meses» es mejor noticia que «unos 10», pero «Faltan 12 h» es peor que «Faltan 4 h», y la app puede sugerir el camino más caro (sección 4).

**Hallazgo de paso (no es de este encargo)**
- La capa de «El camino a casa» parte el nombre de una compra a cuotas: «Refri» sale «Ref / ri» (`capturas/hallazgo-camino-compra-a-cuotas-nombre-partido.png`). No la toqué.

---

## 9. No comprobado

**No comprobado en: iPhone, Safari, visor de claude.ai.** Todo es Chromium.

- Con personas: nada. La señal de 1B y 2B viene de personas simuladas.
- `medir.js` completo del LEEME (nueve anchos, «todo con su espacio» de 8 px con `espacio-lib.js`): no lo hice. Comprobé en las 35 capturas que nada queda fuera de pantalla, que los controles nuevos miden 44 × 44 o más, que la casilla tiene 8 px o más arriba y abajo, y que no hay errores de consola.
- Inglés: los textos nuevos están escritos, no capturados.
- 320 de noche, y 360 a 430: no capturados. El panel de la casilla sin marcar, solo a 440 de día.
- El motor con `min: 0`: lo vi dar 9 y 11 meses; no lo pasé por `mathcheck.py`.
- El orden recomendado con 20 h por semana (el cambio al revés): no capturado.
- La forma B de Hoy con lo de más: no capturada (no hay regla).
- Las cuatro opciones en el selector de «Tipo»: no probado.
- La lista de pantallas sale de leer el código por `S.salary`, `S.payday`, `.min`, `.due`, `173`, `40` y `MS`; no abrí cada pantalla. La primera vez se me escaparon los tres `dh<40` de `wizWhy`: puede haber más.
- El spec: leí las líneas citadas y busqué por palabras; no lo leí entero.
- La prueba de 2B la diseñé yo mismo.

Skills: usé `design:ux-copy` (los textos nuevos y la duda del inglés) y `design:design-critique` (la sección 8). No aplicaban los demás (no hay gráficos ni página publicada).

**Cómo llegué aquí:** partí de los hallazgos de la revisión, busqué en el spec cada decisión que nombran y copié la cita; supuse que «persona de ejemplo» para el orden es válido porque los datos de Marce no cambian la recomendación; mi duda más grande es la forma B de Hoy, que está capturada en un estado distinto (sin lo de más) al de la forma A.
