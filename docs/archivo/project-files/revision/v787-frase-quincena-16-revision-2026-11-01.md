# Revisión · la frase de la quincena desde el 16 (6ad.2, v7.87)

- **Hora del informe:** 1 nov 2026, 10:50Z (04:50 en Costa Rica).
- **Quién:** hilo Revisión. Modelo `claude-opus-5-5`. Esfuerzo **xhigh**. No usé subagentes.
- **Pedido:** App, por la directora, 1 nov 10:15:11Z. Es una regla de cálculo nueva. Según el pedido y el commit `2b880849`, Wil eligió «A: usar la cajita» en una tarjeta a las 10:11:41Z. La tarjeta no la vi.
- **Solo lectura:** no hice commits ni push.

## Las llamadas que cuentan (punto 4)

Todas corrieron en esta sesión. El registro de la sesión marca cada una con el modelo `claude-opus-5-5` y el esfuerzo `xhigh`. Las horas son UTC, del registro.

| Llamada | tool_use id | Empieza | Termina | Qué hizo |
|---|---|---|---|---|
| Leer el spec | `toolu_01JaNLzsM7AYHCiu3BQYeyyq` | 10:16:31 | 10:16:32 | diff del spec, `e75c56d7` → `2b880849` |
| Leer el código | `toolu_01Jrd6jQGHRQUxNQSi8cY8mX` | 10:16:38 | 10:16:39 | diff de `app/index.html`, `2b880849` → `2883cd89`, sin WEBP |
| Sonda | `toolu_01CwVgTY9wPLRhuMyGA4T54D` | 10:19:29 | 10:22:45 | 560 estados al azar en el código nuevo y los mismos 560 en la base (segundo plano) |
| Cuentas | `toolu_01TETNuP1QqoBXVUvDi6xLzB` | 10:22:55 | 10:22:57 | `compara_v787b.py`, `versiones.py` y `frases.py` sobre las dos salidas |
| Pruebas del repo | `toolu_01Vbb1g9Sdj4xJ4P3767Hsd4` | 10:23:13 | 10:42:51 | `v787/gratis.py`, `v780test.py` (`V780_N=50`) y `v770test.py` en el código nuevo (segundo plano) |
| Casos a mano | `toolu_01QE1gUJJXVzDHfTduPqeh5P` | 10:24:01 | 10:24:57 | 10 casos fijos en la base y en el código nuevo |
| Mutante | `toolu_01TxNTVkoZzhU5hYNLwo5pKD` | 10:47:32 | 10:47:57 | los 10 casos en una copia que deja «Esta quincena no alcanza» desde el 16 |

## Veredicto

1. **La regla está construida tal como dice 6ad.2. No encontré ninguna frase engañosa desde el 16.** En 360 estados desde el 16, el código nuevo da 0 diferencias contra un modelo que escribí desde el texto del spec. Eso incluye la frase que se ve en pantalla. Hubo 0 errores de consola.
2. **Del 1 al 15 no cambia nada.** En 200 estados del 1 al 15, la base y el código nuevo dan lo mismo en todo. Para `h = 1` el código es el mismo de antes.
3. **La prueba del otro agente todavía no está en la rama.** A las 10:44:57Z la punta de `proto/v787` era `2883cd89`, y `pruebas/v787/` solo tiene `LEEME.md`, `_g787.py`, `gratis.py` y `mutantes.sh`. No la pude revisar. En la sección 4 dejo lo que tiene que traer.
4. **B1 · bloquea la subida, no el código.** `gratis.py` (g03, g04 y g05), `v780test.py` (c10) y `v770test.py` (t70-r10b) fallan. Revisé un ejemplo de cada una. Todas fallan porque su modelo todavía pide la regla vieja desde el 16. La app hace lo que dice 6ad.2.
5. **Una nota para Wil (E).** Desde el 16, en 2 de 130 estados, «Pasá» pide mover plata de la primera quincena a la segunda, cuando en realidad fue la primera la que gastó de más. El total está bien. Viene de la regla `qh − G` (00:17:46Z), no de este cambio. Antes de este cambio, esos mismos casos decían «Esta quincena no alcanza», que era falso. Detalle en la sección 6.

## 1. El cambio

En `proQuin()`, una sola línea (2221 en `2883cd89`):

- Antes: `move = Gh>0 && h===1 ? pl(q1p,q2) : pl(q1,q2)`, y `short = move==null && qh>=0 && qhp<0 ? -qhp : null`.
- Ahora: `move = h===2 ? pl(q1,q2p) : Gh>0 ? pl(q1p,q2) : pl(q1,q2)`, y `short = h===1 && move==null && qh>=0 && qhp<0 ? -qhp : null`.
- `pl(u,v)` da `−u` si `u < 0` y `v ≥ −u`; da `−v` si `v < 0` y `u ≥ −v`; si no, nada.

Lo que eso significa:

- Con `h = 1` (del 1 al 15), las dos expresiones dan lo mismo, texto por texto.
- Con `h = 2` y `G = 0`, `q2p = q2`, así que `pl(q1,q2p) = pl(q1,q2)`: igual que antes.
- Las dos condiciones de `pl` no pueden darse a la vez. Por eso el orden de los argumentos no cambia el resultado.
- La frase sale de una sola función, `pfQPhrase(Q)`. La usan las cajitas de Tu plata y la hoja de la quincena, así que dicen lo mismo.
- 6ad.2 dice: «Pasá…» con `q1` y `q2'`; sin «Esta quincena no alcanza…» del 16 al fin de mes; del 1 al 15, nada cambia. El código hace eso.

## 2. Punto 1 · ninguna frase engañosa desde el 16

**La sonda.** 560 estados al azar. Cada estado se lee con el PRO apagado y prendido. Hay 14 relojes: 1, 2, 10, 15, 16, 17, 20, 24, 30 y 31 de octubre; 15 y 30 de noviembre; 16 y 28 de febrero de 2027. El modelo sale del texto de 6ad.2, no del código.

Desde el 16 hubo 260 lecturas con quincena. Sobre ellas revisé cuatro reglas:

| Regla | Código nuevo | Base (`2b880849`) |
|---|---|---|
| A · después de «Pasá», las dos cajitas quedan en ₡0 o más | 0 fallas en 54 | 10 fallas |
| B · si sale «Pasá», arriba dice «Lo que te queda» (no «No alcanza por») | 0 fallas | 2 fallas |
| C · una cajita en rojo sin frase va con «No alcanza por» arriba | 0 fallas en 74 | 10 fallas |
| D · no sale «Esta quincena no alcanza» desde el 16 | 0 | 16 veces |

La base falla, así que la sonda sí ve el error viejo. Contra el modelo, la base difiere en «Pasá» en 10 estados, en «no alcanza» en 8 y en la frase en pantalla en 13 (en cada lado).

**Lo que la sonda cubrió desde el 16** (en lecturas):

- `G = 0`: 180. `G > 0`: 80.
- «Pasá» hacia la primera (`q1 < 0`): 32. «Pasá» de la primera a la segunda: 22.
- Día de pago a mitad de mes (15, 16 o 24): 128. Día de pago el 1, 30 o 31: 132.
- Con una deuda que vence después del 15: 134.

**Los casos a mano.** Diez casos fijos, con 0 errores de consola:

| # | Caso | Día | `q1` | `q2'` | Antes | Ahora |
|---|---|---|---|---|---|---|
| 1 | La foto del spec (Otros ₡300,000) | 20 oct | ₡600,000 | −₡650,000 | «Pasá ₡350,000» (la segunda sigue en −₡300,000) | sin frase; arriba «No alcanza por ₡50,000» |
| 2 | La tele de ₡100,000 | 20 oct | ₡600,000 | −₡450,000 | «Pasá ₡350,000» (la segunda sigue en −₡100,000) | «Pasá ₡450,000» (queda ₡150,000 y ₡0) |
| 3 | `G = 0` | 20 oct | ₡600,000 | −₡350,000 | «Pasá ₡350,000» | igual |
| 4 | `q1 < 0`, `G = 0` | 20 oct | −₡100,000 | ₡750,000 | «Pasá ₡100,000» | igual |
| 5 | `q1 < 0`, `G` ₡900,000 | 20 oct | −₡100,000 | −₡150,000 | «Pasá ₡100,000» (las dos en rojo) | sin frase; «No alcanza por ₡250,000» |
| 6 | Deuda que vence el 20, `G` ₡120,000 | 24 oct | ₡250,000 | −₡20,000 | «Esta quincena no alcanza por ₡20,000» (falso: alcanza) | «Pasá ₡20,000» |
| 7 | Pago el 15, hoy 20, `G` ₡300,000 | 20 oct | ₡250,000 | −₡50,000 | «no alcanza por ₡50,000» | «Pasá ₡50,000» |
| 8 | Pago el 24, gasto del 26 sep de ₡350,000 | 20 oct | ₡250,000 | −₡100,000 | «no alcanza por ₡100,000» | «Pasá ₡100,000» (ver E) |
| 9 | Día 15 | 15 oct | `q1'` −₡50,000 | `q2` ₡250,000 | «Pasá ₡50,000» | igual |
| 10 | Día 10 | 10 oct | `q1'` −₡150,000 | `q2` ₡400,000 | «Pasá ₡150,000» | igual |

La foto de App `/mnt/project-files/app/v787-fotos/1-desde-el-16-frase-y-cajita.png` (10:13:31Z) muestra el caso 1 con la regla nueva: Primera ₡600,000, Segunda −₡650,000, sin frase y «No alcanza por ₡50,000». La miré y coincide con mi caso 1.

## 3. Punto 2 · del 1 al 15 no cambia nada

- `versiones.py` compara la base y el código nuevo, estado por estado y lado por lado.
- Del 1 al 15 (relojes 1, 2, 10 y 15 de octubre y 15 de noviembre): 200 estados y 0 cambios en todo lo leído. Eso incluye las cajitas, la frase, «Lo que te queda» y la hoja.
- Desde el 16: 360 estados. Cambian 13 estados (26 lados), y solo en tres campos: «Pasá» (20), «no alcanza» (16) y la frase en pantalla (26). Nada más se movió.
- Los bordes: el día 15 queda como antes (caso 9 y los relojes del 15). El día 16 ya usa la regla nueva (relojes 16 oct y 16 feb).

## 4. Punto 3 · la prueba que escribe otro agente

No está en la rama, así que no la revisé. Cuando llegue, la corro contra estos puntos. Tiene que traer:

1. **Casos que cambian:** 1, 2, 5 y 6 de la tabla. **Casos que no cambian:** 3, 4, 9 y 10.
2. **Un caso como el 5**, con `q2 ≥ 0` en el plan, `q2' < 0` por lo gastado y `q1` que no alcanza. Es el único de los diez que ve al mutante que deja «Esta quincena no alcanza» desde el 16 (le quité `h===1&&` a `short`). Los casos 1, 2 y 6 no lo ven: en el 1, `q2` ya es negativo; en el 2 y el 6, sí sale «Pasá».
3. **La regla vieja como mutante.** Es la base `2b880849`. Los casos 1, 2, 5, 6, 7 y 8 la ven.
4. **Un día de pago a mitad de mes** (casos 7 u 8) y el borde del 15 y el 16.
5. **La frase en la hoja de la quincena**, no solo debajo de las cajitas. Hoy las dos salen de `pfQPhrase`; leer las dos protege si un día se separan.
6. **Dos mutantes que no cuentan**, porque dan lo mismo: cambiar el orden de los argumentos de `pl`, y usar `pl(q1p,q2p)` con `h = 2` (ahí `q1p = q1`).

## 5. B1 · las pruebas viejas

| Prueba | Falla en | Un ejemplo que leí | ¿La app está bien? |
|---|---|---|---|
| `v787/gratis.py` g03 | `ok_g03_frase` | 29 oct, pago el 10: `q1'` ₡15,444, `q2'` −₡1,038,600. La app no pone frase; el modelo viejo pide «no alcanza por ₡1,038,600». | sí: `q1 + q2' < 0` |
| `v787/gratis.py` g04 | `prendido_frase`, `apagado_frase` | 20 feb 2027, pago el 9: `q1` ₡1,275,114, `q2'` −₡2,186,692. La app no pone frase; el modelo viejo pide «Pasá ₡895,114». | sí |
| `v787/gratis.py` g05 | `frase`, `azar_frase` | 16 oct, pago el 30, `G` ₡80,000: `q1` ₡500,000, `q2'` −₡180,000. La app dice «Pasá ₡180,000»; el modelo viejo pide ₡100,000. | sí |
| `v780test.py` c10 | el caso `el_20_cuenta_desde_el_dia_de_pago_6ad` (frase, hoja), `azar_todo_igual_al_modelo` | `Gh` ₡600,000, `q1` ₡300,000, `q2'` −₡500,000. La app no pone frase; el modelo viejo pide «Esta quincena no alcanza por ₡500,000». | sí |
| `v770test.py` t70-r10b | `dia16_gasto` (y su hoja), `n2_20_gasto`, `azar` | `dia16_gasto` espera «no alcanza por ₡50,000» con `q2'` −₡50,000 y `q1` ₡350,000. La app dice «Pasá ₡50,000». | sí |

El resto pasa: 7 de 10 casos en `gratis.py`, 12 de 13 en `v780test.py` y 16 de 17 en `v770test.py`.

**Qué falta:** en los tres modelos, desde el 16, poner `move = pl(q1, q2')` y `short = None`. Los lugares:

- `pruebas/v787/_g787.py`, `quincena87`, líneas ~148–151;
- `pruebas/v780/_v780.py`, líneas 187–188;
- `pruebas/v770/pro_ref.py`, líneas 345–346.

Después hay que cambiar lo que esperan los casos fijos de c10 y de t70-r10b. Mientras estén en rojo, la v7.87 no está en verde para subir. Sobre la subida decide Wil.

## 6. Notas

- **E · nota (para Wil; viene de `qh − G`, no de este cambio).** Desde el 16, `G` también trae los gastos de antes del 16: de la primera quincena, o del mes pasado si el día de pago es a mitad de mes. La regla de las 00:17:46Z los resta todos de la cajita de hoy, la segunda. Entonces «Pasá» pide mover plata de la primera a la segunda, aunque fue la primera la que gastó.
  - En la sonda: 12 lecturas (6 estados) desde el 16 con gastos de antes del 16 en `G`. En 4 lecturas (2 estados), «Pasá» pide más de lo que la primera guardó.
  - Ejemplo: 16 oct, pago el 30. `q1` ₡250,000 y `q2` ₡218,150. Hay ₡372,000 de Otros, todos antes del 16. Entonces `q2'` = −₡153,850 y sale «Pasá ₡153,850». Después de pasarlo, Primera ₡96,150 y Segunda ₡0.
  - Lo que pasó en realidad: la primera se pasó por ₡122,000, y a la segunda le quedan ₡96,150. El total es el mismo. La historia está al revés.
  - Antes de este cambio, ese mismo caso decía «Esta quincena no alcanza por ₡153,850». Eso era falso, porque arriba quedaban ₡96,150. El cambio lo mejora.
  - Para arreglar la dirección habría que repartir `G` por la fecha de cada gasto. Es una regla de cálculo nueva y la decide Wil. Mi recomendación: dejarlo así para la beta. El total está bien, el caso necesita gastar más que toda la primera cajita, y la regla nueva sumaría trabajo y riesgo justo antes de subir.
- **N9/N10 · nota.** 6ad.2 dice que cambia N9 y N10 de 6q.3. Pero N9 (línea 3040 del spec en `2b880849`) todavía dice «desde el 16, con `q1` y `q2` del plan», y N10 no dice hasta qué día vale. Quien lea solo 6q.3 se lleva la regla vieja. Eso les pasó a los tres modelos de prueba. Basta con agregar «(desde el 16: ver 6ad.2)» en N9 y en N10.
- **Caché · nota.** En `2883cd89`, `app/sw.js` sigue en `homecoming-v7.87`. Está bien, porque la v7.87 todavía no subió. ~~`beta-prueba` tiene `homecoming-v7.81` (lo leí)~~ [Corrección, 11:30Z: eso salió de una copia local vieja de la rama. `beta-prueba` está en `3bc13bf3`, con `homecoming-v7.86`.]
- **Texto · nota.** «Pasá {amount} de la otra quincena.» no dice hacia dónde. Desde el 16, 32 de las 54 frases piden pasar hacia la primera. La cajita en rojo lo deja claro. El texto ya estaba aprobado y no cambió.
- **Lo que no corrí.** Esta vez no corrí `invariantes.py`, `mathcheck.py`, `journey.py`, `onbtest.py`, `wiztest.py`, `v710.py` ni `achtest.py`. El cambio es una línea de la frase, y la cuenta no la toca. No probé en WebKit ni en Safari.

## Fuentes

- `proto/v787` @ `2883cd89` y `2b880849`: el spec 6ad.2 y 6q.3, `app/index.html` y `pruebas/`. Es la fuente primaria y la leí directamente. Límite: la prueba nueva todavía no estaba.
- `origin/beta-prueba`, `app/sw.js`: para la versión del caché. Fuente primaria, pero la leí sin bajar la rama primero; la corrección está en la nota del caché.
- La foto de App `app/v787-fotos/1-desde-el-16-frase-y-cajita.png` (10:13:31Z). La hizo App, que es parte interesada; la usé solo para confirmar el caso 1, que también medí yo.
- El pedido de la directora (10:15:11Z). Es una nota de otra sesión, no la palabra de Wil. La elección de Wil la tomo del pedido y del commit `2b880849`; la tarjeta no la vi.
- Mi sonda (`v787-frase-quincena-pruebas/`). Es trabajo mío, así que no es una fuente independiente. Límites: 560 estados con semillas fijas, solo Chromium y 14 relojes. Encuentra errores, pero no prueba que no existan.

## Cómo llegué aquí

- El modelo lo escribí desde el texto de 6ad.2, sin copiar el código. De la app tomo solo lo que 6ad.2 no toca: `free`, el día de pago, `q1`, `q2` y `G`. Si esos estuvieran mal, la sonda no lo vería. La revisión de las 06:24Z y `mathcheck.py` cubren parte de eso.
- Para decir que una frase no engaña usé cuatro reglas: después de «Pasá», ninguna cajita en rojo; «Pasá» solo si alcanza; sin «Pasá» y con rojo, «No alcanza por» arriba; nada de «Esta quincena no alcanza» desde el 16. Son mi lectura de «engañosa». La nota E es un caso que pasa las cuatro y aun así cuenta la historia al revés; por eso la puse aparte.
- Clasifiqué las fallas viejas leyendo un ejemplo de cada `ok_` que falla y comparándolo con 6ad.2. No revisé uno por uno todos los casos al azar que fallan. Que todos sean de la regla vieja lo infiero de eso y de que la sonda da 0 diferencias con el modelo nuevo.
- B1 bloquea por la regla del proyecto: pruebas en rojo no son verde. El código en sí no tiene nada que bloquee.
- En la nota E recomiendo no tocar nada para la beta. Pesé más el riesgo de una regla nueva antes de subir que lo raro de la historia en un caso poco común. Puede que Wil lo vea distinto, porque la app es para gente sin educación financiera y la historia importa.
