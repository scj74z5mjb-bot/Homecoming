# Revisión · la regla de «¿Ya pagaste?» (spec 6bo, v7.114), antes del código

- **Qué revisé:** `docs/HOMECOMING-v7-SPEC.md` de `proto/v7114` @ `346f4e39`, sección «## 6bo». Sobre todo 6bo.4 (montos del mes siguiente), 6bo.7 (`mes`, `mesDe`, la base nueva) y el invariante 6bo.7.8.
- **Contra qué:** la regla F1 del 14 oct (spec, l. 1293) y el código de la v7.114 (`app/index.html` de `48424533`; `346f4e39` solo cambia el spec).
- **Cuándo:** 11 nov 2026, 00:47Z (10 nov, 6:47 p. m. en Costa Rica).
- **Quién:** hilo de Revisión, Opus 5.5. El esfuerzo pedido es xhigh; no lo puedo leer desde adentro del hilo.
- **No hay código de 6bo todavía.** Lo que mido abajo es la app de hoy, para mostrar qué pasaría con la regla tal como está escrita.

## En corto

La idea sirve: con la etiqueta `mes`, anotar el 30 lo de noviembre puede dejar el 1 de noviembre lo mismo que anotarlo ese día. Pero la regla escrita **no está completa**. Encontré **2 fallas altas y 4 medias**, más 2 notas. Recomiendo no construir 6bo.7 hasta cerrar A1 y A2.

## Lo que cambia de F1, en palabras simples (para Wil)

**Hoy (F1, «La base del mes», la aprobaste el 14 oct):** un pago cuenta para el mes de su fecha. Lo que pagás el 30 de octubre es de octubre.

**Con 6bo.7:**
1. Si anotás desde «¿Ya pagaste?» un pago de una fila de noviembre, ese pago lleva una etiqueta: «es de noviembre». La fecha guardada sigue siendo el 30 de octubre.
2. Para el plan, ese pago es de noviembre. El 30 de octubre no se mueven «Terminás» ni los meses que faltan. Lo que debés sí baja ese día.
3. El 1 de noviembre todo queda como si lo hubieras anotado ese día.
4. Nada más cambia de etiqueta: «Ya pagué» de siempre y «Me cayó plata extra» cuentan por su fecha, como hoy.
5. El historial, el CSV, «Intereses en {año}» y los logros siguen por la fecha. **Ojo:** eso rompe el logro «Al día» de quien paga antes (A1).

Lo que tenés que aprobar es el punto 2: un pago puede contar para un mes distinto del de su fecha. Hoy eso no pasa nunca.

## Hallazgos

| # | Severidad | Qué | Dónde |
|---|---|---|---|
| A1 | **Alta** | «Al día» se pierde si pagás antes. La regla 6 choca con el invariante 8 | 6bo.7.6 y 6bo.7.8 |
| A2 | **Alta** | Cambiar la fecha en la hoja deja un pago que pierde su `mes` al abrir la app | 6bo.6.3 y 6bo.7.7 |
| A3 | Media | El invariante 8 no dice sus condiciones; con dos casos reales no se cumple | 6bo.7.8 y 6bo.4.2 |
| A4 | Media | La lista de funciones que pasan a `mesDe` está incompleta: faltan 4 de 14 | 6bo.7.2 y 6bo.4.4 |
| A5 | Media | La deuda de la bienvenida (sin plan) con un adelanto no tiene regla | 6bo.2.9, 6bo.13.6 |
| A6 | Baja | «Sin adelantos da lo mismo que F1» no vale con un pago de fecha futura | 6bo.7.3 |
| N1 | Nota | Un adelanto del 30 dic suma sus intereses a «Intereses en 2026» | 6bo.7.6 |
| N2 | Nota | Comprobé que «Deshacer» no puede dejar un adelanto sin su pago del mes | 6bo.6.8 |

### A1 · Alta · «Al día» se pierde si pagás antes

- **La regla 6** dice que los logros van por la fecha. **El invariante 8** dice que anotar el 30 da los mismos logros que anotar el 1, menos «Madrugador». Las dos no pueden ser ciertas para «Al día» (los logros `ontime1` a `ontime12`).
- **Por qué:** `onTimeStreak()` (l. 3772–3775) mira, para cada mes, si cada deuda tiene un pago normal **con fecha** en ese mes. Un pago de noviembre con fecha 30 oct no cuenta para noviembre.
- **Medido con la app de hoy** (`g/racha.py` en los guiones): una Visa con pagos el 10 sep, el 10 oct y el de noviembre.

| El pago de noviembre con fecha | `onTimeStreak()` el 15 nov | el 3 dic |
|---|---|---|
| 1 nov | 3 | 3 |
| 30 oct (el adelanto) | 2 | **0** |

- Quien paga antes pierde la racha entera en diciembre. Es lo contrario de lo que la app quiere premiar.
- **Arreglo propuesto:** «Al día» usa `mesDe`. «Madrugador» sigue por la fecha (Choques A). Escribirlo en la regla 6 y agregar el caso a 6bo.13.7.

### A2 · Alta · La fecha de la hoja y la regla 7 no calzan

- La hoja «Ya pagué» deja elegir cualquier fecha hasta hoy: `<input id="pDate" type="date" max="${today}">`, sin `min` (l. 3222; `okDate`, l. 3265).
- 6bo.6.3 dice que si cambiás la fecha, **manda el mes de la fila**. Entonces se puede guardar `{date: '2026-09-28', mes: '2026-11'}`.
- 6bo.7.7 dice que `mes` vale solo si es el mes siguiente al de su fecha, y que lo aplica `cleanPays`. **`cleanPays` corre cada vez que se abre la app** (`load()`, l. 1869), no solo con archivos.
- **Resultado:** al recargar, ese pago pierde `mes` y cuenta para septiembre. El 1 de noviembre la fila de noviembre sale sin pagar otra vez, aunque el saldo ya bajó.
- **Arreglo propuesto (el más simple):** en la hoja de un adelanto la fecha va de **el 1 del mes de hoy** a hoy. Así `mes` siempre es el mes siguiente al de la fecha y la regla 7 nunca borra uno bueno. Decirlo en 6bo.6.3 y probarlo en 6bo.13.13.

### A3 · Media · El invariante 8 necesita sus condiciones

El invariante, como está, compara dos caminos que no siempre anotan el mismo pago. Le faltan tres condiciones y dos casos:

1. **El mismo pago en los dos caminos:** mismo total, intereses y póliza («con la hoja sin tocar» en los dos).
2. **Nada más a esa deuda entre el adelanto y el 1.** Caso que falta: adelanto el 30 y «Me cayó plata extra» a la misma deuda el 31. El interés del adelanto se calculó el 30 con la base de antes de la plata extra. Anotado el 1, el interés saldría de una base más baja. Los dos caminos dan distinto. Hay que decir cuál vale (con la regla A de 8e, l. 1409, ganaría el interés ya anotado).
3. **Las demás filas del mes de hoy anotadas como dice la tarjeta.** 6bo.4.2 calcula el monto de noviembre suponiendo que todas las filas de octubre se pagan. Pero 6bo.6.4 solo pide la fila de octubre de **la misma** deuda. Caso que falta: bola de nieve, tasas en 0 %. A debe ₡100,000 (mínimo ₡5,000) y ya pagó octubre: queda en ₡95,000. B debe ₡103,000 (mínimo ₡10,000). Si B paga octubre, queda en ₡93,000: es la más chica y es la meta de noviembre, y A recibe solo su mínimo. Si B no paga, sigue en ₡103,000: la meta es A, que recibe su mínimo más lo de más. El adelanto de A se calculó con una de las dos.
   - Opción a: pedir todas las filas del mes de hoy antes del primer «Ya pagué» de noviembre.
   - Opción b (la que recomiendo, porque no cambia la pantalla): dejarlo y escribir que el 1 la fila de A dice lo que falta, o que lo pagado de más cuenta como plata extra (F5 A) y «Terminás» se mueve el 1, no el 30.

### A4 · Media · La lista de 6bo.7.2 está incompleta

- 6bo.7.2 dice «todo lo que agrupa pagos por mes usa `mesDe`» y nombra 6 funciones. En la v7.114, **14 funciones** agrupan pagos por su fecha (búsqueda de `.date.startsWith`, `.date.slice(0,7)` y `.date >= / <=` en `app/index.html`).
  - Nombradas en la regla 2 (6): `monthRegular`, `d1State`, `goneOf`, `insLeft`, `payInt`, `k36Debts`.
  - Cubiertas en otra regla (3): `monthEnd` (regla 4), `yearInt` (regla 6), `xcOf` (sin cambio, regla 2).
  - No son pagos (1): `moneyTop` (es el ahorro).
  - **Sin regla (4):**
    - `monthParts` (l. 2066–2069): `pm`, lo pagado en el mes, que da la ✓ de «Tus deudas» en Tu mes. Por la regla 5 tiene que usar `mesDe`. `paid` (desde el día de pago) va por la fecha (regla 6, 6l R6 a).
    - `onTimeStreak` (l. 3772): ver A1.
    - `wizFinish` (l. 3544): asigna `to` solo a los pagos de la bienvenida con fecha de este mes. Ver A5.
    - `renderWiz` (l. 3696): el texto `wz5_month` del paso 5 cambia si hay un pago «este mes».
- Otros lugares que comparan el mes sin ese patrón:
  - `payAsk` (l. 3255): `dt0.slice(0,7)!==ym`. 6bo.6.7 pide «¿Pagaste todo?» en una fila de noviembre, con su mes. No está en la lista de 6bo.4.4.
  - `wiNeed` (l. 3908) arma su propia base con `monthRegular`. Tiene que ser la misma base de la regla 3.
  - La fila de una deuda quitada toma su día de la fecha del pago (l. 2046, `due:+L[0].date.slice(8,10)`): en noviembre diría «30».
- **Arreglo propuesto:** cambiar la lista por una tabla sacada del código, con cada función y si va por `mesDe` o por la fecha.

### A5 · Media · La deuda de la bienvenida con un adelanto

- 6bo.2.9 dice que la tarjeta sale sin plan, con la deuda de la bienvenida. 6bo.13.6 pide esa deuda en los estados al azar. Pero 6bo.7 no dice qué pasa con un pago de la bienvenida (`pre:1`) que lleva `mes`.
- Hoy, `payAsk` guarda `pre:1` cuando la deuda es la de la bienvenida y falta el plan (l. 3260). Al armar el plan, `wizFinish` le pone `to` solo a los pagos `pre` **con fecha de este mes** (l. 3544). Un adelanto del 30 oct, con el plan armado el 3 nov, no recibe `to`. Ese pago queda fuera del modo «cubierto» y del arreglo de antes (F2) de noviembre.
- **Arreglo propuesto (el más simple):** la deuda de la bienvenida no tiene fila del mes siguiente en la tarjeta. Si se quiere, hay que escribir la regla para `pre:1` con `mes` en `d1State`, `wizFinish` y F2.

### A6 · Baja · Un pago de fecha futura sin `mes`

- 6bo.7.3 dice que sin adelantos la base nueva da lo mismo que F1. No es cierto con un pago de fecha futura: la base nueva lo suma (por «o después») y F1 no.
- Puede pasar: `okShared` revisa solo la forma de la fecha (l. 4097), no que no sea futura. Un archivo de un teléfono con el reloj adelantado lo trae.
- **Arreglo:** decir que el «o después» vale solo para pagos con `mes`, o aceptar el cambio y escribirlo.

### N1 · Nota · Diciembre para enero

Por la regla 6, un adelanto del 30 dic para enero suma sus intereses a «Intereses en 2026», aunque son de enero de 2027. Está escrito así. Lo dejo para que Wil lo sepa.

### N2 · Comprobado, sin falla · «Deshacer»

Pensé en deshacer el pago de octubre después de adelantar noviembre. No se puede: «Deshacer» solo quita el último pago (l. 4258). Para llegar al de octubre hay que quitar antes el adelanto.

## Casos que le faltan a 6bo.13

1. «Al día» con un adelanto: el 15 nov y el 3 dic (A1).
2. Fecha cambiada en la hoja de un adelanto: a un mes anterior, y recargar (A2).
3. Adelanto y «Me cayó plata extra» a la misma deuda antes del día 1 (A3.2).
4. Adelanto con otra deuda sin su fila de este mes, en bola de nieve con cambio de meta (A3.3).
5. Adelanto a la deuda de la bienvenida y armar el plan después del día 1 (A5).
6. Archivo con un pago de fecha futura sin `mes` (A6).
7. «¿Pagaste todo?» en una fila de noviembre (A4, `payAsk`).
8. Una deuda quitada después de un adelanto: su fila de noviembre y su día (A4).

## Lo que no revisé

- El texto de las tarjetas y los botones (es de Wil).
- Las reglas de cuándo sale la tarjeta (6bo.2 y 6bo.5) solo las leí. No vi contradicciones con la cuenta.
- 6bo.3.6 («54 de 35,526 combinaciones») y 6bo.4.3 (la foto del 24 nov): no tengo el modelo del borrador. **No comprobado.**
- Nada en iPhone ni en WebKit.

## Recomendación

Antes de construir: (1) A1, «Al día» por `mesDe`; (2) A2, la fecha del adelanto desde el 1 del mes de hoy; (3) escribir las condiciones del invariante 8 y los 8 casos de arriba; (4) la tabla de funciones de A4. Lo que Wil tiene que aprobar es una sola cosa: que un pago anotado antes cuente para el mes de su fila y no para el de su fecha. Lo demás son reglas para que eso funcione igual en todas las pantallas.

## Fuentes

- `docs/HOMECOMING-v7-SPEC.md` de `proto/v7114` @ `346f4e39`: 6bo (l. 5533–5738) y F1 a F7 (l. 1276–1300). Fuente primaria del proyecto.
- Guion `racha.py` (usa `dif6bn2.py` para levantar la app) en `v7114-6bo-regla-revision-2026-11-11-guiones/`. Chromium 1243 con reloj fijo, hora de Costa Rica.
- No consulté fuentes externas.

## Cómo llegué aquí

- Leí 6bo entera y F1 a F7. Busqué en el código cada lugar que agrupa pagos por fecha, porque la regla dice «todo».
- A1 y A2 son las que más pesé: A1 la medí en la app de hoy; A2 sale de leer tres líneas de código que ya existen.
- Supuse que la hoja de un adelanto es la de «Ya pagué» de hoy, con su campo de fecha. Si App la arma sin fecha, A2 desaparece.
- Dudas: A3.3 depende de cómo App calcule los montos de noviembre después de cada pago; lo razoné, no lo medí. N1 es una decisión, no un error.
- Sesgo posible: buscando fallas, pude darle más peso a casos raros (A6) que a lo que la gente va a hacer de verdad.
