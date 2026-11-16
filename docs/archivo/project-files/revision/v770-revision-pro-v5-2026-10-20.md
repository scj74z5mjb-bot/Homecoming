# Revisión de la matemática · v7.70 PRO, borrador v5 (commit 370930f) · 20 oct 2026

- **Cuándo:** 20 oct, 02:37 UTC (19 oct, 8:37 p. m. en Costa Rica).
- **Quién:** hilo Revisión. `get_session` a las 02:31 UTC: `session_context.model` claude-opus-5-5[1m], `last_served_model` claude-opus-5-5, `effort_level` xhigh. Sin subagentes.
- **Qué miré:** todo lo que cambió de la v4 (38b771e) a la v5 en `docs/investigacion/2026-10-20/v770/`: el borrador, `m29.py` y `ej.py`. El commit trae también el borrador de la v7.67; no lo miré.
- **Contra qué:** `proto/v764` @ f4a47a6 (`app/index.html`, md5 c9c1d0b9e140d89d579ce63b2492b914), en Chromium con reloj fijo y hora de Costa Rica. Solo lectura.
- **Pruebas:** `/mnt/project-files/revision/v770-pruebas/v5/`.

## Resumen

Nada bloquea la subida: todavía no hay código. El arreglo de la v4 quedó bien: `dA` sale de las filas, S1 y S3 no se mueven, y `m29.py` falla con cada mutación como dice App. **Hay 2 «conviene arreglar», los dos antes de la tanda,** y salen del mismo hueco: el borrador no dice qué pesa una deuda ya pagada cuando no quedan deudas con saldo, y la promesa «pagar no mueve las cajitas» está escrita sin condición.

| | Resultado |
|---|---|
| `m29.py` de la v5 | Pasa (5 casos, sin errores de consola). Con la cuenta buena cambiada por M50 para en el control con (100,000, 200,000); sin el control, en S1 con (100,000, 450,000); sin S1, en S3 con (100,000, 450,000). Por M29, (−200,000, 750,000); por M29 solo en la cubierta, (40,000, 510,000). Lo mismo que dice App. |
| N6, T10 A y B, K5, C6 | La regla nueva está bien dicha para S1, S3 y el control. Hallazgos 1 y 2 para los otros casos. |
| Notas menores de la v4 (bienvenida, M7, M26, K17) | Hechas y bien. |

## Conviene arreglar (antes de la tanda)

### 1. Sin deudas con saldo, ¿una deuda ya pagada pesa con su parte del plan o con lo que le pagaste?

La v5 dice dos cosas distintas:
- **N6 (l. 167):** «Sin deudas con saldo, `debt` es lo pagado y las filas son las de lo pagado: cada pago pesa en la quincena de su fila». **T10 A (l. 401):** «cada pago pesa en la quincena de su deuda». Eso es **lo pagado**.
- **K5 (l. 495, propuesta sin fuente):** el campo nuevo da «la parte del plan en las filas pagadas que no son de deudas quitadas», sin excepción. Eso es **la parte del plan**, también sin deudas con saldo.

Con S1 y S3 da lo mismo, porque cada deuda recibió justo su parte. Da distinto cuando pagaste de más. Corrido por la hoja de pago de la v7.64 (`sondas_v5.py`; la parte del plan, que la app no expone, sale de la fila del mismo mes sin pagos). Mismo plan que S1 y S3: ₡1,000,000 al mes, ₡300,000 del 1 al 15, lo básico ₡400,000, día de pago 30, pago al mes ₡50,000.

| Caso | Antes | Después, con la parte del plan | Después, con lo pagado | Con la excepción de la v4 |
|---|---|---|---|---|
| S4: una sola deuda de ₡80,000 (mínimo ₡50,000, vence el 10). Hoy el 10, la liquidás con ₡80,000. `free` baja de ₡550,000 a ₡520,000 | ₡50,000 / ₡500,000 | ₡50,000 / **₡470,000** | **₡20,000** / ₡500,000 | ₡100,000 / ₡420,000 |
| S5: el Celular (parte ₡30,000, vence el 5) liquidado el 5 con ₡40,000; la Tarjeta (₡20,000, vence el 20) es la última. Hoy el 20, la pagás con ₡20,000. `free` baja de ₡550,000 a ₡540,000 | ₡70,000 / ₡480,000 | ₡70,000 / **₡470,000** | **₡60,000** / ₡480,000 | ₡100,000 / ₡440,000 |

- **Con la parte del plan:** lo de más cae siempre del 16 en adelante. En S4 pagaste ₡80,000 hoy, el 10, y la cajita de hoy no baja; baja la del 16. En S5 la cajita de hoy baja ₡10,000 por un pago del 5.
- **Con lo pagado:** lo de más cae en la quincena en que vence la deuda que lo recibió. En S4 la cajita de hoy baja ₡30,000, lo que salió hoy. En S5 la de hoy no se mueve; los ₡10,000 del 5 caen del 1 al 15.

**Lo que recomiendo:** lo pagado, sin deudas con saldo. Es lo que ya dicen N6 y T10 A, y es lo que `m29.py` calcula (`paidTotal` en las filas pagadas). Con deudas con saldo sigue la parte del plan (K5). Hay que decirlo en tres lugares:
- K5: el campo nuevo vale **con deudas con saldo**; sin deudas con saldo, las filas pagadas pesan con lo pagado.
- N6, casos raros (l. 171): la frase «lo de más cae en la quincena en que vence esa deuda» solo es cierta con esta lectura. Hoy dice «inferido por la revisión, no corrido»: ahora está corrido (S4).
- C6: S4 o S5 como caso fijo, con una mutación nueva: «la parte del plan también sin deudas con saldo». Falla con S4 (₡50,000 / ₡470,000 contra ₡20,000 / ₡500,000) y con S5.

*Costo de lo pagado:* al pagar la última, cambia la cuenta de una deuda pagada antes (en S5, el Celular pasa de pesar ₡30,000 a pesar ₡40,000). Pero cambia en la quincena en que vence esa deuda, y la cajita de hoy dice lo que pasó hoy.

**Mi error:** en la v4 escribí que con las filas «lo de más cae en la quincena en que vence esa deuda», sin decir que eso depende de esta lectura. App lo copió así.

### 2. «Pagar no mueve las cajitas» está escrito sin condición, y no es cierto al pagar la última si pagaste de más antes

- **C6, invariante nuevo (l. 450):** «Anotar por la hoja de pago lo que pide el plan no cambia ninguna cajita, con deudas con saldo y al pagar la última». En S5 la Tarjeta se paga con justo lo que pide su fila, y una cajita cambia con **las dos lecturas**: con la parte del plan, la de hoy (₡480,000 → ₡470,000); con lo pagado, la del 1 al 15 (₡70,000 → ₡60,000). Pasa porque al pagar la última `debt` pasa de ser el pago al mes (₡50,000) a ser lo pagado (₡60,000), y `free` baja ₡10,000. Algo tiene que moverse. Una prueba escrita así falla con un código bien hecho.
- **T10 A (l. 401):** «…aunque ya la pagaste: pagar no mueve las cajitas». En S4 pagar la última mueve las cajitas, con cualquier lectura, porque `free` baja ₡30,000.

**Lo que recomiendo:**
- **C6:** el invariante vale cuando `free` no cambia, es decir, cuando lo pagado desde el día de pago es igual al pago al mes. Cuando cambia, la diferencia cae en la quincena en que vence la deuda que recibió de más (con la lectura de lo pagado del hallazgo 1). Las dos cosas se pueden comprobar con S1, S3 y S5.
- **T10 A, en palabras:** «Pagar lo que pide el plan no mueve las cajitas. Si pagás tu última deuda con más de lo que pedía, lo de más pesa en la quincena en que vence.». Va a Wilmer sin la cuenta.

## Notas

3. **T10 A, «Ojo» (l. 401):** «(…; si ya no te queda ninguna por pagar, lo que les pagaste)». Es lo pagado **desde tu día de pago**, no en el mes del calendario (`monthParts`, `:1755–1757`). Con el día de pago 15, lo pagado del 1 al 14 no cuenta. Conviene decirlo así en la tarjeta.
4. **`ej.py` quedó con una etiqueta vieja.** La línea de la v4 imprime «M29 control R10 (100000, 200000) con filas (M50) (-200000, 500000)». En la v5, M50 es la excepción, no las filas. La línea nueva («v5 control filas … M50 …») está bien. Los números de las dos están bien.
5. **Lo que quedó bien de la v4:**
   - T10 A dice «el pago de la bienvenida que no quedó en ninguna deuda», y K5 suma el reparto de ₡30,000 el 3.
   - M7: «desde 10¹² hasta menos de 10¹³», con el caso fijo de 10¹² justo.
   - M26: con la app de hoy solo el pago a medias lo separa; el de más espera al campo de K5.
   - K17: l. 412.
   - T10 B dice que, sin deudas con saldo, es igual que A. Con el hallazgo 1, eso hereda la misma lectura.
   - La barra de deudas no usa `dA`: no cambia (N5).
   - N6 dice bien el caso de 0 filas (la última pagada el día de pago del mes anterior): `dA` = 0 con las dos reglas.
   - Que la letra de R10 no vaya como opción en T10 me parece bien: no está aprobada (pro-reglas l. 185), y T10 A dice en una frase que se aparta de ella y por qué.

## Cómo llegué aquí

- **Supuse** que la parte del plan de una deuda es la fila sin pagar del mismo mes, con los mismos saldos de inicio. Es la cuenta de `monthPayments()` (`:1739–1742`: el reparto sale de los saldos de inicio, que no cambian al pagar), pero el campo de K5 no existe y lo emulé. Si App lo arma de otra forma, la columna «parte del plan» de la tabla puede cambiar.
- **Pesé más** las corridas por la hoja de pago real que mi modelo. Las cajitas no existen; `q1` y `q2` salen de la fórmula de N6 con lo que da la app.
- **Dudas:**
  - Recomiendo «lo pagado» porque la cajita de hoy dice lo que pasó hoy en S4 y S5. Es una preferencia de lectura, no una cuenta más correcta: las dos cumplen `q1 + q2 = free`.
  - No probé una deuda liquidada con **menos** de su parte (pasa cuando la parte trae el interés del mes y se paga de contado, `:1742`). Ahí `free` sube, y con lo pagado la diferencia vuelve a caer en la quincena de esa deuda; es inferido.
  - S4 y S5 son mis casos; no sé qué tan seguido alguien liquida una deuda con más de lo que pedía el plan. En la vida real, liquidar una deuda chica de un solo golpe es común.
- **Sesgos:** es la tercera ronda en que corrijo esta misma regla, y la v4 tenía un error mío. Eso me empuja a buscar más fallas acá. Por eso puse los dos hallazgos con números corridos y dejé claro qué es preferencia.

## Fuentes

Todo es del repo y de corridas propias; no consulté nada externo.
- `docs/investigacion/2026-10-20/v770/spec-v770-borrador.md`, `m29.py` y `ej.py` @ 370930f (App). Borrador sin aprobar: dice lo que se propone, no lo que vale.
- `docs/propuestas/2026-10-15-pro-reglas.md` (sin cambios desde f3cc49b). Sus cuentas de R10 dicen «propuesta, falta el sí de Wilmer».
- `app/index.html` de `proto/v764` @ f4a47a6: lo que corre en beta-prueba; la fuente del comportamiento de hoy.
- Corridas: `m29.py` con cinco copias mutadas y `sondas_v5.py` (`v5/salidas/`). Límite: S4 y S5 los diseñé yo para encontrar la falla.
