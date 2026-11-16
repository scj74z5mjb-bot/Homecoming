# Revisión 4 de la cuenta · presupuesto del PRO (v7.80) · 28 oct 2026

Solo lectura. Esfuerzo xhigh, visto en la sesión a las 07:53Z.
- **Borrador:** `docs/investigacion/2026-10-28/pro-presupuesto/spec-borrador.md` en `claude/dreamy-faraday-wt46rh` @ **f91a8b6**. Ahí App aplicó la Revisión 3.
- **Alcance:** solo las fórmulas nuevas (P4 B, la quincena con `Oh`, P1 B con `Gs`), las 8 combinaciones de P1, P2 y P4, y qué sostengo en P2.
- **Revisión 3:** `v780-revision-presupuesto-pro-2026-10-28.md`.
- **Prueba nueva:** `v780-pruebas/presupuesto/r4/`.

## Veredicto

**Las fórmulas nuevas están bien, cada una por su lado.**
- **P4 B:** `X = M − Sg`, `X = Σ r_i` y `G = máx(0, −X) + O`. El caso de la tele da ₡279,100 en la tarjeta y ₡300,000 menos en «Lo que te queda».
- **La quincena:** `Gh = máx(0, Sgh − eh) + Oh` cuenta igual que `G`, y no resta dos veces.
- **P1 B:** `Gs` es `máx(0, −X)` con P4 A y `G` con P4 B.
- **B0:** quedó como lo propuse.

**Bloquea: 3 de las 8 combinaciones tienen un hueco.** Pasa cuando P2 es A y además algo resta de «Lo que te queda» (P4 B o P1 B). Lo probé día por día con pago el 15, el 24 y el 30. Las otras 5 combinaciones no tienen hueco.

**En P2 sostengo B,** como recomienda ahora App.

## P2: sostengo B

Primero corrijo cómo quedó. En la Revisión 3 no recomendé A. Puse el pago el 15 como el riesgo fuerte de A, y anoté dos razones a favor de A sin elegir. Una de esas razones era débil: dije que A «no depende del día de pago que la persona quizá no escribió». Pero con el 30 que pone la app, B da casi lo mismo que A. Entonces esa razón no favorece a A. El texto nuevo de App ya lo dice bien.

**Sostengo B por cuatro razones:**
1. **Con el día de pago anotado, B acierta siempre.** A mezcla dos salarios a quien cobra a mitad de mes. Los ejemplos de la app cobran el 15, el 24 y el 25.
2. **Sin el día de pago anotado, B no es peor que A.** La app pone el 30, y B cuenta desde el 30. Eso es 1 o 2 días de diferencia con A.
3. **Es la única que funciona con P4 B y con P1 B** (abajo). «Lo que te queda» va de un pago al siguiente: así lo dice Hoy («hasta tu día de pago») y así divide «Por día» (6o.1 C1). Lo que se resta tiene que contar en la misma ventana.
4. **No cambia nada aprobado.** B es R4 (T1 A). Solo A cambia una regla. La tarjeta a Wil puede decirlo así: «B no cambia nada de lo que ya aprobaste; A sí».

**Lo que pierde B:** «este mes» es más fácil de entender que «hasta tu día de pago». Además, «Tu mes» ya usa el mes de calendario para las deudas (6t.1), así que la pantalla tendría dos ventanas. Me pesa menos que la plata, pero es un costo real para un producto donde la simpleza manda.

## Bloquea · El hueco de P2 A con P4 B o P1 B

**El problema.** Con P2 A, lo gastado vuelve a 0 el día 1. Pero «Lo que te queda» y «Por semana» son plata del período de pago, que no empieza el 1. Por eso pasan dos cosas:
- **El día de pago,** «Lo que te queda» todavía resta lo que se gastó con el salario anterior.
- **El 1 del mes,** «Lo que te queda» sube sin que entre plata.

**Ejemplo** (`r4_combinaciones.py`):
- **Datos.** Combinación P1 A, P2 A, P4 B. Cobra el 24. Lo que te queda es ₡250,000 y lo básico es la maqueta (₡800,000).
- **El 21 oct,** en el período anterior, anotó ₡150,000 en «Otros» y ₡50,000 de más en lo básico.
- **El 25 oct** anotó ₡100,000 en «Otros».

| Día | Con P2 A | Con P2 B |
|---|---|---|
| 24 oct (día de pago) | ₡50,000: trae ₡200,000 del período anterior | ₡250,000 |
| 25 al 31 oct | −₡50,000 | ₡150,000 |
| 1 nov (no entró plata) | **₡250,000**: los ₡100,000 del 25 desaparecen | ₡150,000 |

**Las 8 combinaciones** (pago el 15, el 24 y el 30; da igual en los tres):

| P1 | P2 | P4 | ¿Hueco? |
|---|---|---|---|
| A | A | A | no: solo se mueve la tarjeta |
| A | A | B | **sí**, en «Lo que te queda» |
| B | A | A | **sí**, en «Por semana» |
| B | A | B | **sí**, en los dos |
| A, B | B | A, B | no (las 4) |

Con pago el 30 también hay hueco: el 1 nov sube lo que se gastó el 31 oct.

**Arreglo, uno de dos:**
- **(Recomendado)** La tarjeta a Wil dice en la opción A de P2: «Con A, lo que gastás no puede bajar «Lo que te queda»: P4 y P1 van con A».
- O `G` y `Gs` siempre cuentan desde el día de pago, aunque la tarjeta arranque el 1. Funciona, pero la tarjeta y «Gastaste de más» contarían en ventanas distintas, y eso es más difícil de explicar.

Con B en P2 (la que sostengo), el hueco no existe.

## Conviene arreglar

### 1 · «Por día» con P4 B

El borrador escribe `⌊(free − G) ÷ d⌋`. En la notación de 6q.2, `d` son los días **que faltan** al pago. Pero «Por día» divide entre los días **del período**, nunca entre los que faltan (6o.1 C1, aprobada). Además redondea hacia abajo a la centena (C2).

Hay que escribirlo como `dayAmount()` con `free − G` en lugar de `free`: `⌊⌊(free − G) ÷ pd.days⌋ ÷ st⌋ × st`.

La hoja «Por día» también cambia. Su fila «Lo que te queda» pasa a `free − G`, para que siga igual al total de «Tu mes» (6o.1 c).

### 2 · El ejemplo de P2 no da sus números

La tarjeta dice: «le pagan el 15, hoy es 20 y pagó el alquiler el 3… con A ₡190,000, con B ₡770,000». Con solo el alquiler, A daría ₡420,000 y B ₡800,000.

Los números salen de mi caso, que tiene tres gastos: el alquiler de ₡380,000 el 3, ₡200,000 de comida el 10 y ₡30,000 el 16. Wil tiene que poder sacar la cuenta con lo que lee. Hay que poner los tres gastos o cambiar los números.

### 3 · «Gastaste de más» con P4 B

`G` lleva todo «Otros», también lo planeado, como la tele pagada con plata libre. «Gastaste de más · −₡300,000» le dice «de más» a algo que la persona sí planeó.

Propongo «Lo anotado aparte» o «Otros y lo que te pasaste». Es texto, y Wil lo aprueba.

## Notas

- **B0 y B1b con P4 B.** En B0 la cuenta sigue con `ess`, así que «Lo que te queda» bajaría con «Gastaste de más» sin una tarjeta que lo explique. Y B1b (sin salario o sin lo básico) no dice cuánto vale `G`. Propongo `G = 0` cuando no hay cajitas.
- **Con `free − G < 0`.** Hay que decir si sale «Qué podés mover ›» y si la etiqueta del total de «Tu mes» cambia. Hoy las dos miran `free < 0` (sinarte 2275). Las opciones de esa hoja («Bajar el ahorro al mes», «Bajar lo de más») son del plan, no de un gasto.
- **P1 B con P4 B.** «Tu mes» mostraría `G` dos veces: en la fila «Gastaste de más» y en la línea de la barra del total.
- **La quincena que va después.** Mi propuesta de la Revisión 3 («las dos cajitas suman lo mismo que la tarjeta») suponía el mes de calendario. Con P2 B, la tarjeta cuenta desde el día de pago y la quincena desde el 1 o el 16. Hay que escribirla otra vez cuando se pregunte.
- **P2 «necesito tu sí escrito».** Solo hace falta si Wil elige A, porque B es lo aprobado.

## Lo que corrí y lo que no

**Corrí** `r4_combinaciones.py`. Es mi prueba, escrita desde el texto de f91a8b6. Recorre un período de pago día por día para cada combinación y cada día de pago (15, 24, 30). Mira dos cosas:
- que nada suba sin que entre plata;
- que el día de pago no traiga nada del período anterior.

El resultado: 3 combinaciones con hueco, en los tres días de pago.

**Las fórmulas de P4 B y P1 B** las revisé con álgebra, sin correrlas: `X = Σ r_i`, `G = máx(0, −X) + O` y `Gs`.

**No corrí:** la v7.80 (no existe), las pantallas y el iPhone.

## Fuentes

- El borrador @ f91a8b6. Es fuente primaria, escrita por App.
- El spec 6o.1 y 6q de `proto/v7702-codigo`. Es fuente primaria.
- `app/index.html` de esa rama: `freeCash`, `dayAmount` y `moneyTop`. Lo leí en una copia sin el arte.
- Mi informe de la Revisión 3, para corregir lo que dije de P2.
- No consulté nada externo.

## Cómo llegué aquí

- **Lo que más pesó:** que «Lo que te queda» es plata de un pago al siguiente. De ahí sale el hueco y de ahí sale B.
- **Para las combinaciones,** busqué una propiedad que no dependa de opiniones: entre dos pagos no entra plata, así que nada sube. Después la recorrí día por día.
- **Dónde tengo menos certeza:** cuánto le cuesta a la gente leer «hasta tu día de pago» en lugar de «este mes». Eso lo decide Wil con las fotos, no la cuenta.
- **Posible sesgo:** peso más que la plata cuadre que la simpleza del texto. En este producto, la simpleza también es parte de la confianza.
