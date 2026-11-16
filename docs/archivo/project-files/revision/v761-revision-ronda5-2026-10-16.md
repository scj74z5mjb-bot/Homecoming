# Revisión de la matemática v7.61 · ronda 5 (16 oct)

- **Qué revisé:** rama `proto/v761`, commit `8230c36`. Las reglas: spec 8e.7 (H6) y 8e.8 (H7), rama App, commit `0ababa1`. El spec de `8230c36` es igual (lo comparé byte por byte). La nota de App `/mnt/project-files/app/v761-ronda5-para-el-revisor.md`, entera, con el agregado de `cazatest` semilla 1013.
- **Control:** `46ef836`, el commit de la ronda 4. Para ver si algo es viejo, también la v7.60.2 (la que está publicada).
- **Quién:** el hilo «Revisión de la matemática v7.61». Solo leí: no cambié nada en git.
- **Modelo y esfuerzo:** `get_session` de esta sesión a las 09:01 UTC: `model` = `claude-opus-5-5[1m]`, `last_served_model` = `claude-opus-5-5`, `effort_level` = `xhigh`. **Sin subagentes.** No consulté a Fable.
- **Mi modelo:** le puse 8e.7 leyendo el spec, no el parche de App (no abrí `scratchpad/h6m/`).
- **Pruebas y salidas:** `/mnt/project-files/revision/v761-pruebas/ronda5/` (salidas en `salidas/`). Los archivos de prueba no nombran modelos (regla W53).
- **Horas:** pruebas del 16 oct, 07:30–09:05 UTC; informe a las 09:06–09:25 UTC (1:30–3:25 a. m., hora de Costa Rica).

## 1. Veredicto

- **H6, los 4 casos están arreglados** (semilla 1: 147, 266, 777 y 809). Tu plan, el paso 5, ¿Y si…? y «Me cayó plata extra» nombran la misma deuda. Con `46ef836` fallan los 4.
- **H6 no está cerrado en dos esquinas (conviene arreglar).** El spec 8e.7 dice que la deuda pagada con céntimos no es la de «Empezás por» del paso 5 ni la que sugiere «Me cayó plata extra». Falla en estos dos casos:
  - **(a)** Solo quedan compras a cuotas y una deuda pagada con céntimos. El paso 5 dice «Empezás por» la deuda con céntimos.
  - **(b)** Todo está pagado y alguna deuda quedó con céntimos. El paso 4 y el paso 5 la nombran, y Hoy muestra «Me cayó plata extra» con esa deuda marcada. Con todo en ₡0, Hoy no muestra ese botón.
  - **Ningún número cambia.** Con 2 o más deudas de verdad no falló nada.
- **H7 está arreglado.** El caso 598 dice «Terminás 1 mes antes, pero pagás ₡3,701 más de intereses.», y en inglés «You finish 1 month sooner, but you pay ₡3,701 more in interest.» Las 16 frases calzan con el spec. Al azar vi 3 de las 8 variantes con «más».
- **`cazatest` semilla 1013: el error está en `cazamodelo.py`, no en la app.** A ese modelo de prueba le falta 8e.5. La app y mi modelo dan lo mismo: Tarjeta 1 ₡73,200 y Préstamo 2 ₡35,600.
- **Las 6 diferencias de App en la semilla 20261015 no son errores del parche.** Son del tipo «cero-bola», que el spec prevé en 8e.5. Las comprobé con mi modelo. Mi error de la ronda 4: esa semilla la corrí solo con 5 casos, no con los 1,000.
- **Encontré algo nuevo (H8, conviene arreglar antes de la beta con personas).** El caso es este: la persona ya pagó la deuda del mes y después anota plata extra a otra deuda. Entonces la app puede pedir «lo de más» otra vez. Hoy dice «Tu próximo pago ₡120,001», aunque el pago del mes ya está completo. ¿Y si…? puede decir «quedan pagadas todas tus deudas» cuando no es cierto. **No es nuevo:** está igual en `46ef836` y en la v7.60.2 publicada (ahí pasa más).
- **beta-prueba:** desde la matemática, `8230c36` puede subir. Nada de esta ronda bloquea la subida: H6 es de nombres y H8 ya está publicado. No revisé la v7.62.
- **Beta con personas:** recomiendo arreglar las dos esquinas de H6 y H8 antes. H6 no necesita texto nuevo. H8 necesita una regla nueva en el spec: la propone App y la aprueba Wil. La tarjeta está en este hilo.
- **La decisión de subir es de Wil.**

| # | Qué | En `8230c36` | En `46ef836` | Clase |
|---|---|---|---|---|
| H6 | Deuda pagada con céntimos: los 4 casos | arreglado | falla | — |
| **H6 (a)** | Solo cuotas + una pagada con céntimos: «Empezás por» la nombra | falla | falla | **conviene arreglar** |
| **H6 (b)** | Todo pagado con céntimos: paso 4, paso 5 y «Me cayó plata extra» la nombran | falla | falla | **conviene arreglar** |
| H7 | «₡-N menos de intereses» | arreglado | falla | — |
| **H8** | Plata extra a otra deuda después del pago del mes: Hoy pide lo de más dos veces; ¿Y si…? «quedan pagadas todas» falso | falla | falla (y en v7.60.2) | **conviene arreglar** |
| — | `cazatest` 1013 | la app está bien | — | error de la prueba |
| — | Cero-bola: ¿Y si…? y «Lo de más va a» nombran deudas distintas | igual | igual | ya en el spec (8e.5) |
| N9 | Una deuda real y una con céntimos: la app cuenta 2 deudas | igual | igual | nota |
| N10 | ¿Y si…? con −₡0.50 dice «₡1 menos» | — | — | nota |
| N11 | «Me entra más» dice «terminás 0 meses antes» y «1 meses antes» | igual | igual | nota (visto de pasada) |
| N4, N5, clase 511, ₡1 a ₡3, banco 1 de 9 | como en la ronda 4 | igual | igual | nota |

## 2. Mi modelo con 8e.7, desde el spec

8e.7 dice: «una deuda con menos de ₡1 de saldo hoy y con un pago normal anotado este mes se nombra como una deuda que ya quedó en ₡0». En `modelo.py` (copia de la ronda 4 en `modelo-ronda4.py`) agregué `nombrable(d, pagos, ym)`:
- No se nombra una deuda en ₡0.
- No se nombra una deuda con saldo menor que ₡1 y un pago normal este mes (no «Me cayó plata extra»).
- Las demás sí se nombran.

`nombres_b` usa `nombrable` donde antes usaba «saldo > 0», en los tres lugares (mes 1 desde la base, meses siguientes, plan de «Terminás»). Los números no cambian: el motor sigue llevando los céntimos, como dice 8e.7.

En `nombres.py` también cambié lo que espera la prueba:
- Las deudas vivas y la meta del mes 1 usan `nombrable`.
- Sumé «Me cayó plata extra» en Hoy: lee la deuda marcada.
- Chequeos nuevos:
  - `[8e.7]`: ningún lugar nombra una deuda pagada con céntimos. Los lugares son «Lo de más va a», «Empezás por», ¿Y si…? y «Me cayó plata extra».
  - `[8d.2]`: «Me cayó plata extra» marca la misma deuda que nombra ¿Y si…?.

## 3. Qué corrí

Todo sobre `8230c36`, en Chromium, con el reloj en el 14 oct a las 10:00 (hora de Costa Rica), salvo `cazatest`, que usa la fecha real.

| Prueba | Qué mira | En `8230c36` | Control |
|---|---|---|---|
| Suite de App | `invariantes`, `mathcheck`, `fechaquieta_ref`, `ronda2test`, `v761rev`, `esconder`, `quitada`, `sueltos`, `segunda_opinion`, `banco` | todo pasa; 892 frases en ES y en EN; `v761rev` 206 de 206; `banco` 1 de 9, igual que antes | — |
| `nombres.py`, semillas 1 y 20261015 (2,000 casos, completos) | Tu plan, paso 5, ¿Y si…?, «Me cayó plata extra» contra mi modelo | 20 marcados: 5 de H6 (esquinas), 14 cero-bola, 1 clase 511 | 4 casos de H6 y 598 de H7: los 5 fallan con `46ef836` |
| `centimos_azar.py` (nueva), semillas 1 y 2, 290 estados | metamórfica, sin modelo: el mismo estado con la deuda de céntimos y en ₡0 tienen que nombrar lo mismo | semilla 2: 52 de 146 con falla, todas en las esquinas (18 de (a), 34 de (b)); semilla 1: 35 en las esquinas | `46ef836`, semilla 1: 125 de 144, en todos los lugares |
| `centimos_azar.py`, modo sin pago, semilla 3, 100 estados | céntimos sin pago normal este mes: tienen que nombrarse como antes | 0 fallas de esa regla; 7 nombres distintos, todos por otra deuda con céntimos que sí tiene pago normal (8e.7, bien) | contra `46ef836` |
| `ysi_azar.py`, semillas 11 y 12 | ¿Y si…? anotado de verdad; 8e.6; meses e intereses | 0 y 1 falla (la de ₡1 del caso 69, conocida) | — |
| `ysi_azar.py` con sesgo H7 (nuevo), semillas 41 y 42 | ¿Y si…? cuando la plata extra sube los intereses | 1 y 1: H8 (41, caso 97) y ₡3 de mi modelo (42, caso 114) | `46ef836`, semilla 41: el caso 97 y el 111 con «₡-6,844» |
| `medias_extra.py`, semilla 21 | pago normal y después plata extra a la misma deuda | 0 fallas | — |
| `quitadas_azar.py`, semilla 2 | deudas quitadas; 8d.1, 8d.2, 8d.5 | 1: mi prueba no tenía 8e.7 (abajo) | — |
| `extras_azar.py`, semilla 1 | «Terminás», F3, F4 | 1: N4, el mismo caso 14 de las rondas 3 y 4 | — |
| `cazatest.py 1 1013 1` | la prueba de App | 1 diferencia (sección 7) | `51417c6`: 0 |
| `extra_cambia.py` (nueva), semilla 1, 3,000 estados | H8: después de la plata extra, ¿las filas del mes suman más que el pago del mes? | 537 de 2,962 | v7.60.2: 1,006 de 2,963 |

## 4. H6 · Arreglado en los 4 casos; quedan dos esquinas

**Los 4 casos.** 147, 266, 777 y 809 de la semilla 1 nombran la misma deuda en Tu plan, el paso 5, ¿Y si…? y «Me cayó plata extra». En el 147, todos dicen Moto Verde, como pide el spec. Con `46ef836`, los 4 fallan.

**Esquina (a): solo compras a cuotas y una deuda pagada con céntimos.**
- Ejemplo: `nombres.py` semilla 1, caso 487.
  - Visa Roja: préstamo con ₡0.20; se pagaron ₡482,227 el 5.
  - Banco Azul: en ₡0.
  - Moto Verde: compra a cuotas de ₡105,000.
  - Pago al mes ₡67,002, avalancha.
- El paso 5 dice «Empezás por Visa Roja».
- ¿Y si…? ya se lee como «solo compras a cuotas», como dice 8e.7.
- Más casos: semilla 20261015, caso 431. `centimos_azar` semilla 2: 18 estados.
- **Causa en el código** (`app/index.html:2584`, `8230c36`):
  - `fz=(e5.q&&firstToFall(Z.filter((o,i)=>W[i].balance>.005),RZ,wiz.method))||f`.
  - El filtro es «saldo > ₡0.005», no `liveName`.
  - Cuando las demás búsquedas de `tg5` no dan nada (solo cuotas), queda `fz`.
  - En la línea 2586 pasa lo mismo con `only5`, `ok5` y `n5`.

**Esquina (b): todo pagado y alguna deuda con céntimos.**
- Ejemplo: semilla 1, caso 191.
  - Visa Roja: préstamo con ₡0.20; pagó ₡456,467 el 5.
  - Banco Azul: compra a cuotas en ₡0.
- El paso 5 dice «Empezás por Visa Roja».
- Hoy muestra «Me cayó plata extra» y marca Visa Roja.
- Con la misma deuda en ₡0, Hoy no muestra el botón y el paso 5 no la nombra.
- Más casos: semilla 20261015, casos 292 y 969. `centimos_azar` semilla 2: 34 estados. El botón de Hoy cambia en 34 de 146.
- **Causa** (`app/index.html:2213`):
  - `shExtra()` toma las deudas «vivas» con `d.balance>.005`.
  - Si no hay otra, sugiere `targetDebt()||live[0]`, sin `liveName`.
  - El botón de Hoy sale con la deuda de céntimos y no sale con todo en ₡0 (34 de 146 estados). No busqué la línea.
  - El paso 4 y el paso 5 usan el mismo filtro de la esquina (a).

**Qué podría hacer App (sin texto nuevo):**
- Usar `liveName` también en `fz`, `only5`, `ok5` y `n5`, y en `shExtra` y el botón de Hoy.
- El estado (b) tiene que verse igual que con todo en ₡0.
- No lo probé.

**Clase:** conviene arreglar. El spec nombra estos lugares, así que la app no cumple 8e.7 aquí. Ningún número cambia. Es raro: 5 de 2,000 casos de `nombres.py`.

## 5. H7 · Arreglado

- **598:** sección 1. En `46ef836` decía «Terminás 1 mes antes y pagás ₡-3,701 menos de intereses.».
- **Las 16 frases** (8 variantes, ES y EN) en el diccionario de `8230c36` calzan con 8e.8.
- **La regla en el código** es la del spec: «más» cuando `Math.round(di)<0`, con el número sin signo.
- **Vistas al azar con «más»:** 3 de las 8 variantes.
  - La de 598 (`nombres.py` semilla 1): «Esa plata va a…», con cambio de mes.
  - Semilla 41, caso 111: «Esa plata va a Visa Roja. Pagás ₡6,844 más de intereses. El mes en que terminás todo no cambia.» En `46ef836` el mismo caso decía «₡-6,844 menos».
  - Semilla 42, caso 22: «Con ₡22,500, Moto Verde queda pagada. Los otros ₡37,500 van a Visa Roja. Terminás 1 mes antes, pero pagás ₡145 más de intereses.»
  - Las otras 5 variantes con «más» no salieron al azar. Solo las leí en el diccionario.
- **Ningún número negativo** en 3,646 lecturas de ¿Y si…? de 17 corridas sobre `8230c36`.

## 6. H8 · La plata extra a otra deuda hace que Hoy pida lo de más otra vez (nuevo para la revisión; viene de la v7.59)

**Ejemplo** (`ysi_azar.py` con sesgo H7, semilla 41, caso 97):
- Bola de nieve, pago al mes ₡152,001.
- Al inicio del mes: Visa Roja ₡181,000 al 12 % (mínimo ₡5,000.45) y Banco Azul ₡268,000 al 30 % (cuota ₡27,000).
- El plan del mes da ₡125,001 a Visa Roja (es la deuda del mes) y ₡27,000 a Banco Azul.
- La persona paga las dos filas el 14 con «Ya pagué». El pago del mes está completo.
- Después anota ₡100,000 de «Me cayó plata extra» a Banco Azul.

**Qué muestra la app (8230c36):**
- Hoy: «Tu próximo pago ₡120,001 Banco Azul. Toca pagar el 15.»
- Tu plan, «Cuánto va a cada deuda»:
  - «Banco Azul cuota ₡27,000 + ₡93,001 · ₡120,001». La cuota ya se pagó.
  - «Suman ₡272,002: más que tu pago del mes (₡152,001). Es lo que ya pagaste este mes más los pagos que faltan, que se pagan igual.»
- ¿Y si…? con ₡91,000:
  - Dice: «Con ₡85,508 quedan pagadas todas tus deudas. Los otros ₡5,492 son tuyos: ponelos en tu ahorro.»
  - Partes: ₡57,809 a Visa Roja y ₡27,699 a Banco Azul.
  - Anoté las dos partes. Banco Azul queda con **₡120,001**, Hoy ya no pide nada este mes, y «Terminás» sigue en 2 meses.
  - La frase dijo que no quedaba deuda.

**La causa:**
- La base del mes (F1) suma lo pagado con «Ya pagué», pero no la plata extra.
- Por eso Banco Azul arranca el reparto con ₡168,000, más chica que Visa Roja (₡181,000).
- El reparto del mes (`monthPayments`) le da lo de más a Banco Azul.
- Visa Roja ya recibió lo de más de este mes. Por P6, «pagar de más a una deuda no baja lo que piden las otras».
- Resultado: lo de más se pide dos veces.
- **La cuenta no cuadra con el spec:**
  - Invariante 1 dice «Pagos del mes = pago mensual».
  - P6 dice que `amount + part` «sí suma el pago del mes».
  - Aquí suman ₡272,002 contra ₡152,001.
- ¿Y si…? calcula las partes con la fila de ₡120,001. Al anotarlas, la base cambia otra vez: Visa Roja vuelve a ser la deuda del mes y esa fila desaparece.

**Desde cuándo:**
- Igual en `46ef836` y en la v7.60.2 publicada: las mismas filas, el mismo «Tu próximo pago ₡120,001».
- En la v7.60.2, ¿Y si…? dice «Con ₡89,201 quedan pagadas todas».
- Viene del reparto con la base del mes (v7.59, 6l S).

**Cuántas veces** (`extra_cambia.py`, semilla 1, estados al azar):
- Cada caso: se paga la fila de la deuda del mes y, la mitad de las veces, también las otras.
- Después, plata extra de ₡5,000 a ₡400,000, sin pasar del saldo. Va a otra deuda 7 de cada 10 veces, y a la que sugiere «Me cayó plata extra» 3 de cada 10.

| | `8230c36` | v7.60.2 |
|---|---|---|
| Filas que suman más que el pago del mes, después de la plata extra | 537 de 2,962 | 1,006 de 2,963 |
| Lo mismo sin la plata extra (control) | 0 | 0 |
| Con la plata extra a la deuda que sugiere la app | 23 de 919 | 387 de 926 |
| Bola de nieve | 510 de 2,073 | 827 de 2,069 |
| Avalancha (casos con tasas iguales: el desempate es el saldo) | 27 de 889 | 179 de 894 |

- Ojo: el generador pone la frecuencia. No sé cuántas personas reales anotan plata extra a una deuda que no es la sugerida.
- Hay una pista: con la deuda que sugiere la app también pasa (23 de 919).
- Y las tasas iguales son comunes: muchas tarjetas cobran el tope legal.

**Qué podría hacer App (regla nueva, la aprueba Wil; no la probé):**
- El orden y la parte de cada deuda en el reparto del mes salen de la base con la plata extra sumada, o sea, como estaban al inicio del mes.
- La plata extra solo baja lo que falta de su fila, sin bajar de 0.
- «Terminás» sigue con F1, así la plata extra sigue adelantando la fecha (F3).
- La otra salida es que App proponga otra regla con el mismo fin: la suma de las filas nunca pasa del pago del mes por culpa de una plata extra.

**Clase:**
- Conviene arreglar antes de la beta con personas: Hoy muestra mal el número principal.
- No bloquea la subida a beta-prueba: `8230c36` no lo empeora; pasa menos que en la v7.60.2.

## 7. `cazatest` semilla 1013 · de qué lado está el error

- **El caso:** Tarjeta 1 tiene tasa 0 y este mes un pago normal con «intereses ₡3,000» anotados.
- **Qué dice 8e.5:** en el mes 1, el interés de cada deuda es el mayor entre el de su base (₡0) y el ya anotado (₡3,000).
- **Las filas del paso 5:**
  - La app da Tarjeta 1 ₡73,200 y Préstamo 2 ₡35,600.
  - Mi modelo, escrito desde el spec, da lo mismo.
  - `cazamodelo.py` da ₡70,200 y ₡38,600, o sea, ₡3,000 menos de interés en Tarjeta 1: no tiene 8e.5.
- **Con `51417c6`** (antes de 8e.5) `cazatest` pasa, porque la app tampoco tenía 8e.5.
- **No depende de la fecha:** el 15 oct pasaba porque la app todavía no tenía 8e.5.
- **Le toca a App:** ponerle 8e.5 a `cazamodelo.py`, el interés del mes 1 = max(base, anotado). Es un error de la prueba, no de la app.

## 8. Las 6 diferencias de App en la semilla 20261015

- **Qué son:** App vio 11 casos: 144, 332, 335, 359, 365, 511, 567, 569, 656, 703 y 878. Mi `nombres.py` de esta ronda marca los mismos 11.
- **10 de los 11 son cero-bola**, igual que los de la semilla 1: 512, 743, 879 y 965.
  - La deuda de «Lo de más va a» queda en ₡0 con su fila este mes.
  - ¿Y si…? se la salta, como piden 17c y 8d.2.
  - El spec lo prevé en 8e.5: «son preguntas distintas y pueden nombrar deudas distintas».
- **Lo comprobé con mi modelo, no con la app.** En los 14 casos cero-bola de las dos semillas, mi modelo deja en ₡0 al final del mes la deuda de «Lo de más va a».
- **511 es la clase 511 de las rondas 3 y 4.** Es una nota conocida.
- **Las 6 que App temía** (144, 332, 335, 365, 703 y 878) son cero-bola. El parche de App estaba bien.
- **Por qué no las vi en la ronda 4:** esa semilla la corrí solo con los 5 casos ya conocidos (sección 11).

## 9. Las otras fallas sueltas

- **`quitadas_azar.py` semilla 2, caso 40:** el error es de mi prueba.
  - El estado: Visa Roja en ₡0 y Banco Azul en ₡0.40, con pago normal este mes.
  - La app ya no muestra «Pongo un pago extra». 8e.7 lo pide: la deuda con céntimos «no cuenta para decidir si queda alguna deuda a la que mandar plata extra (8d.5)».
  - Mi prueba no tenía esa parte de 8e.7.
  - El mismo caso es de la esquina (b): «Empezás por» y «Me cayó plata extra» nombran Banco Azul.
- **`ysi_azar.py` sesgo H7, semilla 42, caso 114 (₡3):** el error es de mi modelo.
  - La app reparte el colón que sobra al redondear las filas para que sumen exacto el pago del mes (`lrRound`). El spec lo pide: «Montos en colones enteros; la suma es exacta».
  - Mi modelo redondea cada fila por su lado. Aquí Moto Verde: app ₡18,001, modelo ₡18,000.
  - Con los saldos de fin del mes 1 de la app, mi modelo da el mismo interés al céntimo (₡656,743.08).
  - Lo mismo explica el ₡1 de la semilla 12, caso 69.
- **`extras_azar.py` semilla 1, caso 14:** N4, el mismo caso de las rondas 3 y 4.
- **Modo sin pago, 7 nombres distintos:** en los 7 hay otra deuda con céntimos y pago normal este mes. `8230c36` la salta y `46ef836` la nombraba: es 8e.7 bien hecho. Ninguna de las 7 diferencias viene de una deuda con céntimos sin pago normal.
  - Dos estados con todo en céntimos (51 y 56) dicen en el paso 5 una deuda y en ¿Y si…? otra. Las dos tienen céntimos sin pago normal, así que 8e.7 permite nombrarlas. No lo seguí más.

## 10. Notas

- **N9 · Una deuda real y una con céntimos.** La deuda con céntimos no se nombra, pero cuenta como deuda:
  - el paso 4 sale;
  - «Lo de más va a» y «¿Por qué este orden?» salen;
  - Deudas dice «En 2 deudas».
  - Con esa deuda en ₡0, la app trata el estado como de una sola deuda.
  - 8e.7 habla solo de nombres, y p23 A dice que «N deudas» cuenta toda deuda con saldo. Por eso es nota, no falla. Lo decide Wil si molesta.
- **N10 · −₡0.50.** Si la diferencia de intereses es −₡0.50, `Math.round` da −0. La frase dice «₡1 menos», y es «₡0.50 más». Lo comprobé en node; no salió al azar.
- **N11 · «Me entra más» (visto de pasada).** El texto es «terminás {months} meses antes». Con 0 dice «terminás 0 meses antes» (caso 191) y con 1 diría «1 meses antes». Además, el cálculo sale de los saldos de hoy, no de la base de «Terminás». Arreglarlo necesita texto nuevo: lo decide Wil.
- **Clase 511, N4, N5 y `banco` 1 de 9:** igual que en la ronda 4.

## 11. Errores míos en esta ronda y en las anteriores

1. **Ronda 4, semilla 20261015:** la corrí solo con los 5 casos conocidos, no con los 1,000. Por eso no vi los 6 casos cero-bola que trajo 8e.5. Esta vez corrí las dos semillas enteras.
2. **H8 se me pasó en las rondas 1 a 4.** Nunca revisé que las filas del mes sumen el pago del mes después de anotar plata extra (invariante 1). Ya estaba en la v7.60.2.
3. **`nombres.py` compara ¿Y si…? con «Lo de más va a».** Después de 8e.5 pueden ser distintas. Marca 14 casos que están bien. Hay que compararla con el recorrido de 17c.
4. **`quitadas_azar.py`** no tenía la parte de 8e.7 sobre 8d.5 (caso 40).
5. **Mi modelo redondea cada fila por su lado.** El spec pide que sumen exacto. De ahí los ₡1 a ₡3.
6. **`centimos_azar.py`, versión 1 (semilla 1),** tomaba pocas deudas con céntimos y contaba las cuotas como deudas de verdad. La arreglé en la versión 2 (semilla 2) y reclasifiqué la semilla 1 con las reglas nuevas: 35 casos en las esquinas, 0 fuera.

## 12. No comprobado

- iPhone, Safari y la letra SF Pro. Todo fue en Chromium con la letra del contenedor.
- La v7.62: revisé `8230c36`.
- Las 5 variantes de H7 con «más» que no salieron al azar. Solo las leí.
- Cuántas personas reales caen en H8.
- La regla que propongo para H8 y el arreglo de las esquinas de H6: no los probé.

## 13. Qué le toca a quién

- **Wil:** elegir en la tarjeta de este hilo si se arreglan H8 y las dos esquinas de H6 antes de la beta con personas. Decidir si sube `8230c36` a beta-prueba.
- **App:**
  - Si Wil dice que sí: proponer la regla de H8 en el spec (Wil la aprueba antes del código) y cerrar las esquinas de H6 (sección 4).
  - Siempre: ponerle 8e.5 a `cazamodelo.py`.
- **Revisión:** cuando App termine, una ronda 6 sobre H8 y H6, con `extra_cambia.py`, `centimos_azar.py` y `nombres.py` arreglado.

## Cómo llegué aquí

- **Supuestos:**
  - El spec de `0ababa1` es la regla.
  - El caso de H8 es posible en la vida real: alguien paga su mes y después mete el aguinaldo a la deuda que le parece más cara.
  - La frecuencia de H8 depende de mi generador. Por eso doy también el número con la deuda que sugiere la app.
- **Lo que pesé más:**
  - Que cada falla tenga un lado: app, spec o prueba.
  - En 4 de las 7 fallas sueltas, el error era mío o de una prueba. Lo digo tal cual.
- **Dónde tengo dudas:**
  - Que la regla de H8 que propongo sea la mejor. App conoce mejor el reparto del mes.
  - Los estados con todo en céntimos son raros. Los encontré porque los busqué.
- **Sesgo:** busqué más en la parte que ya conocía (nombres y céntimos). H8 salió de una prueba nueva, no de un plan. Puede haber más cosas del mismo tipo en zonas que no medí, por ejemplo deudas agregadas o quitadas a mitad de mes junto con plata extra.

## Fuentes

- **Spec** `docs/HOMECOMING-v7-SPEC.md`, rama App, commit `0ababa1` (igual en `8230c36`). Secciones: 8e.5 a 8e.8, F1 a F6, invariante 1 («Pagos del mes = pago mensual»), P6 de 6l S, 17c y 8d.2. Fuente primaria del producto. La escribe App y la aprueba Wil, así que puede tener huecos que nadie probó, como el de H8.
- **Código** `app/index.html` de `8230c36`, `46ef836` y v7.60.2 (`git archive`): `monthPayments`, `f5Base`, `wiNeed`, `wiOrder`, `extraTarget`, `shExtra`, el paso 5 (líneas 2584 y 2586) y `lrRound`. Es primaria: es lo que corre.
- **Nota de App** `/mnt/project-files/app/v761-ronda5-para-el-revisor.md`. Es un relato de la parte que construyó. Comprobé cada dato que usé.
- **Mis pruebas y mi modelo** en `/mnt/project-files/revision/v761-pruebas/ronda5/`. Son mías, y la sección 11 dice dónde se equivocaron.
