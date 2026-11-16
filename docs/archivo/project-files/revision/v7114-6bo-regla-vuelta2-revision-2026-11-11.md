# Revisión · «¿Ya pagaste?» (spec 6bo), segunda vuelta, antes del código

- **Qué revisé:** `docs/HOMECOMING-v7-SPEC.md` de `proto/v7114` @ `893f7028` (diff contra `346f4e39`: solo el spec, +44 −5 líneas). Y el resumen para Wil que mandó App.
- **Contra qué:** mi primera vuelta (`v7114-6bo-regla-revision-2026-11-11.md`) y el código de la v7.114 (`app/index.html` de `48424533`).
- **Cuándo:** 11 nov 2026, 01:30Z (10 nov, 7:30 p. m. en Costa Rica).
- **Quién:** hilo de Revisión, Opus 5.5, sin subagentes.

## En corto

App cerró bien A1, A2, A4, A5 y A6. A3 quedó bien escrito, pero su ejemplo no trae el pago al mes. Encontré **2 medias nuevas y 1 baja**. Ninguna pide texto nuevo en pantalla. El resumen para Wil **no es exacto**: abajo va uno corregido.

## Lo de la primera vuelta

| # | Estado | Dónde quedó |
|---|---|---|
| A1 «Al día» | Cerrado | 6bo.7.6: `onTimeStreak` va por `mesDe`; caso 16 con su mutante |
| A2 La fecha de la hoja | Cerrado | 6bo.6.3: el campo va del día 1 a hoy y `okDate` lo revisa; caso 17 |
| A3 Condiciones del invariante | Cerrado, con B3 | 6bo.7.8 a, b y c; casos 18 y 19 |
| A4 La lista de `mesDe` | Cerrado, con B1 y B2 | La tabla de 6bo.7.2. Las 15 funciones que halló mi búsqueda están en ella |
| A5 La deuda de la bienvenida | Cerrado | 6bo.3.7; caso 20 |
| A6 Fecha futura sin `mes` | Cerrado | 6bo.7.3; caso 21 |
| N1 Intereses de diciembre | Escrito para Wil | 6bo.7.6 |

Sobre A2: en el iPhone, el selector de fecha de Safari puede dejar elegir fuera de `min` y `max` (inferido; no comprobado en un iPhone). Lo que de verdad cuida la regla es `okDate`. El caso 17 tiene que probar `okDate` también, no solo el campo.

## Hallazgos nuevos

| # | Severidad | Qué | Dónde |
|---|---|---|---|
| B1 | Media | Hay 2 logros más por la fecha, que el 1 pueden dar distinto | 6bo.7.6 y 6bo.7.8 |
| B2 | Media | `monthEnd` decide por la fecha si hay pagos este mes | 6bo.7.2 (tabla) y 6bo.7.4 |
| B3 | Baja | Al ejemplo de 6bo.7.8 c le falta el pago al mes | 6bo.7.8 c y caso 19 |

### B1 · Media · «Dos de un solo» y «Diciembre con plan» también van por la fecha

El invariante dice que el 1 quedan iguales los logros, «menos “Madrugador”». En el código hay tres logros sorpresa que leen la fecha del pago (l. 3763–3765 de la v7.114):

```
{id:'s_early', ... done:()=>S.payments.some(p=>!p.extra&&+p.date.slice(8,10)<5)}       «Madrugador»
{id:'s_double', ... return (c[p.date]=(c[p.date]||0)+1)>=2; ...}                        «Dos de un solo»
{id:'s_dec', ... done:()=>S.payments.some(p=>p.date.slice(5,7)==='12')}                 «Diciembre con plan»
```

- **«Dos de un solo»** (dos pagos el mismo día): con la tarjeta, el 30 oct anotás la fila de octubre y el adelanto de noviembre. Son dos pagos con la misma fecha y ganás el logro. Anotando el adelanto el 1 nov, no lo ganás. La tarjeta lo hace más fácil de ganar.
- **«Diciembre con plan»** (un pago con fecha de diciembre): un adelanto del 30 nov para diciembre no lo gana. Anotado el 1 dic, sí.
- **Arreglo propuesto:** en 6bo.7.6 y en el invariante, nombrar los tres logros sorpresa como excepción («por la fecha»). Agregar una fila «logros sorpresa | fecha» a la tabla. No hay texto nuevo en pantalla. Si Wil prefiere que un adelanto de diciembre cuente para «Diciembre con plan», ese es otro cambio, y lo decide él.

### B2 · Media · La guarda de `monthEnd` va por la fecha

- `monthEnd` empieza así (l. 3397): `if(!S.payments.some(p=>p.date.startsWith(ym)))return null;`. Su comentario dice: «sin ningún pago este mes… devuelve null y el plan es el de siempre».
- La tabla dice `monthEnd | regla 4`. La regla 4 habla de la base, pero no de esta guarda.
- **Qué pasa el 1 nov, si la guarda queda por la fecha:**
  - Camino A, el adelanto del 30 oct: no hay ningún pago con fecha de noviembre. `monthEnd` da null y «Terminás» sale del plan desde la base.
  - Camino B, el pago anotado el 1 nov: sí hay. `monthEnd` calcula el fin de mes.
- Con el pago exacto de la fila, las dos cuentas dan la misma fecha. Es la «fecha quieta» de F3 (inferido del diseño de 8e.1; no lo medí, porque no hay código de `mes`).
- Con lo de más (6bo.7.8 c, «al revés», caso 19), no dan lo mismo. La regla dice que «Terminás» se puede mover **el 1**. En el camino A se movería con el primer pago que tenga fecha de noviembre, que puede llegar días después.
- **Arreglo propuesto:** la guarda usa `mesDe` (`S.payments.some(p=>mesDe(p)===ym)`). Agregarla a la tabla como fila aparte. Y que el caso 19 «al revés» mire «Terminás» el 1 nov, antes de cualquier otro pago.

### B3 · Baja · Al ejemplo de 6bo.7.8 c le falta el pago al mes

- El ejemplo dice: tasas en 0 %, A ₡95,000 (mínimo ₡5,000) y B ₡103,000 (mínimo ₡10,000); «si B paga, la meta es B; si no, la meta es A». Pero no dice el pago al mes. Con ₡15,000, que es la suma de los mínimos, no hay lo de más y la meta no cambia nada.
- Lo medí con la app de hoy, el 1 nov, sin pagos de noviembre:

```
$ python3 a3c.py <v7.114>/app
{"pago_al_mes": 15000, "caso": "B_pago_oct", "filas_nov": [["A", 5000], ["B", 10000]]}
{"pago_al_mes": 15000, "caso": "B_sin_pagar_oct", "filas_nov": [["A", 5000], ["B", 10000]]}
{"pago_al_mes": 16000, "caso": "B_pago_oct", "filas_nov": [["A", 5000], ["B", 11000]]}
{"pago_al_mes": 16000, "caso": "B_sin_pagar_oct", "filas_nov": [["A", 6000], ["B", 10000]]}
```

- Con ₡16,000 (₡1,000 de más), la fila de noviembre de A es ₡5,000 si B pagó octubre y ₡6,000 si no. Así el adelanto de ₡5,000 queda corto por ₡1,000, que es lo que dice la regla.
- **El error es mío:** el ejemplo de A3.3 de la primera vuelta tampoco decía el pago al mes. App lo copió bien.
- **Arreglo:** agregar «pago al mes ₡16,000» al ejemplo y al caso 19.

## El resumen para Wil

**No es exacto en dos puntos:**
1. «El 1 del mes todo queda igual» vale solo con las condiciones de 6bo.7.8 (a, b y c). Sin ellas, la fila puede pedir lo que falta (B3).
2. «Lo demás sigue por la fecha: … y “Madrugador”». Faltan «Dos de un solo» y «Diciembre con plan» (B1).

«Solo lo que decía la tarjeta» junta las tres condiciones: el mismo monto (a), nada más a esa deuda antes del 1 (b) y las demás filas del mes pagadas (c).

También, «un pago anotado antes» se puede leer como cualquier pago anotado temprano. Solo cuenta el que anotás en «¿Ya pagaste?» para una fila del mes que viene.

**Versión corregida (85 palabras; la de App tiene 73):**

> Hoy un pago cuenta para el mes de su fecha. Con «¿Ya pagaste?», si anotás antes un pago del mes que viene, queda marcado para ese mes. Ese día baja lo que debés, pero no se mueven «Terminás» ni los meses que faltan. El 1 todo queda igual que si lo hubieras anotado ese día, también «Al día», si anotaste solo lo que decía la tarjeta. Siguen por la fecha el historial, el CSV, los intereses del año y tres logros sorpresa (uno es «Madrugador»).

La nota de App es exacta: un adelanto del 30 dic para enero suma sus intereses a «Intereses en 2026» (6bo.7.6, N1).

## Lo que no revisé

- Lo que App no cambió en 893f7028: el resto de 6bo (2, 4, 5, 8 a 12, 14). Ya lo leí en la primera vuelta.
- B2 está razonado leyendo el código de la v7.114. No lo medí, porque `mes` todavía no existe.
- Nada en iPhone.

## Recomendación

Arreglar B1, B2 y B3 en el spec. Los tres son cambios de texto del spec, sin pantalla nueva. Después, el resumen corregido va a Wil. Con su sí a 6bo.7, el código puede empezar. No hace falta otra vuelta mía antes del código para B1 a B3. Sí hace falta una después del código, con los casos 1 a 23 y mutantes.

## Fuentes

- Spec de `proto/v7114` @ `893f7028` y su diff contra `346f4e39`. Primaria. La escribe App.
- `app/index.html` de `48424533`, l. 3397 (`monthEnd`) y l. 3763–3765 (logros sorpresa). Primaria.
- Mi primera vuelta, `v7114-6bo-regla-revision-2026-11-11.md`. Tenía el hueco de B3.
- No consulté nada fuera del proyecto. Lo de Safari y `min`/`max` lo digo de memoria, sin fuente comprobada aquí: tratarlo como inferido.

## Cómo llegué aquí

- Leí el diff entero y cada regla nueva contra el hallazgo que cerraba.
- Volví a buscar en el código todo lo que lee `p.date` para comparar meses o días. Así salieron los logros sorpresa (B1) y la guarda de `monthEnd` (B2).
- Medí B3 con la app de hoy. Lo demás es lectura de código y del spec.
- **Dudas:** en B2 supongo que «fecha quieta» da la misma fecha con el pago exacto; si no, el caso 19 lo va a mostrar. B1 puede no importarle a Wil, porque son logros secretos. Lo marco igual, porque el invariante dice «logros» y la prueba lo va a medir.
- **Sesgo posible:** al revisar un arreglo de mis propios hallazgos, tiendo a darlo por bueno. Por eso volví a hacer la búsqueda en el código desde cero, en vez de revisar solo la lista de antes.
