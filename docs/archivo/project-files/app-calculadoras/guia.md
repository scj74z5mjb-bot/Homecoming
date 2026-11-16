# Calculadoras de bancos contra la cuenta de la app

**Qué es.** Un banco dice: «con este monto, esta tasa y este plazo, pagás esta cuota». Metí lo mismo en la cuenta de la app para ver si calcula igual que el banco. Si no calcula igual, lo vemos antes de la beta.

**Resultado (14 oct, tarde).** En los 7 casos de Banco Popular, con la cuota del banco como pago, la cuenta de la app paga la deuda y el último pago queda a menos de ₡1 (o $1) de la cuota. En 2 de los 7 queda un resto de céntimos para un mes más. Se probó llamando la cuenta de la app (v7.60.2) en un navegador; no en la pantalla ni en el iPhone.

## Los casos

Un agente llenó las calculadoras en un navegador y guardó capturas en `capturas/` (caso-1.png a caso-7.png; los valores exactos en `resultados.json`).

| # | Calculadora | Monto del crédito | Tasa | Meses | Cuota del banco |
|---|---|---|---|---|---|
| 1 | Popular colones, Personal | ₡1,062,000 | 17 % | 12 | ₡96,859.45 |
| 2 | Popular colones, Personal | ₡1,062,000 | 17 % | 60 | ₡26,393.44 |
| 3 | Popular colones, Personal | ₡5,310,000 | 17 % | 84 | ₡108,514.12 |
| 4 | Popular colones, Micro Préstamo | ₡531,000 | 27 % | 24 | ₡28,875.90 |
| 5 | Popular colones, Vivienda | ₡53,500,000 | 7,5 % | 240 | ₡430,992.36 |
| 6 | Popular dólares | $10,000 (lo pedido; la página no muestra otro) | 24 % | 60 | $287.68 |
| 7 | Popular dólares | $3,000 (lo pedido) | 28 % | 18 | $206.02 |

- En Popular colones, el «Monto del crédito» es mayor que lo pedido (₡1,000,000; ₡5,000,000; ₡500,000; ₡50,000,000) porque suma gastos de formalización: 6,2 % en Personal y Micro Préstamo, 7 % en Vivienda. La cuota sale sobre ese monto. La cuota grande es «Cuota sin Seguros»; los seguros van aparte.
- En Popular dólares, la tasa la escribe uno, y la página no dice si la cuota incluye seguros.
- «Tipo de ingreso: Asalariado» lo eligió el agente; la página lo exige.

## Qué se comprobó

1. **Con la cuota exacta del banco como pago** (sin mínimo): la cuenta de la app paga la deuda en el plazo del banco en 5 de 7, y el último pago está a menos de ₡1 (o $1) de la cuota. En los casos 3 y 4 queda un resto de ₡0.66 y ₡0.02 para un mes más: es el redondeo de los céntimos, y la regla C7 del spec lo acepta.
2. **La prueba puede fallar:** con la tasa 0,25 puntos más alta o más baja, el último pago se aleja de la cuota en los 7 casos (la diferencia más chica es $8.21). Con el año de 365 días sobre 360 también falla en los 7, pero eso se probó con la cuenta aparte del revisor (r1.py), no con la app.
3. **Con la cuota de pago mínimo**, como lo anotaría una persona: la app redondea el mínimo hacia arriba al colón o dólar entero (₡96,860 en vez de ₡96,859.45), y termina en el plazo del banco en los 7. El último pago sale menor que la cuota: en colones unos ₡354 menos como mucho (caso 5: ₡430,637.87); en dólares, $36 menos en el caso 6 ($251.42) y $21 menos en el caso 7 ($185.34).
4. **Si la persona anota la cuota cortando los céntimos** (₡96,859): los 7 terminan un mes después, pero ese mes es un pago chico (entre ₡6 y ₡200 en colones; $0.43 y $79 en dólares). Redondeando al entero más cercano, los casos 4 y 6 sí terminan en el plazo.

Un revisor aparte corrió la misma cuenta con su propio script y la fórmula de cuota fija: las 7 cuotas calzan a menos de medio céntimo.

## Lo que falta

- **BCR** y **Banco Nacional** no abrieron desde aquí (BCR pide un control contra robots que el proxy de este entorno bloquea). Wilmer los hizo en su computadora: ver la sección de abajo.
- El método del BCR (días exactos / 360) está confirmado; sus tasas por producto no se encontraron publicadas.
- Tarjetas: no encontré calculadora pública.
- **Esto todavía no es una prueba fija.** Los scripts están en `scripts/` (motor7.py, r1.py y r2.py; se corren con `APP=ruta/a/app/index.html`). Propuesta: con la v7.61 pasan a `pruebas/` como casos fijos. Ya está decidido que la cuenta de referencia de la v7.61 la escribe otro modelo solo con el texto del spec.

## Fuentes

- Banco Popular, calculadoras de crédito en colones (https://www.bancopopular.fi.cr/calculadora-de-credito-en-colones/) y en dólares (https://www.bancopopular.fi.cr/calculadora-credito-dolares/), consultadas el 14 oct. Son la fuente primaria, pero la página dice que son «referencia», no oferta; las tasas cambian cuando el banco las cambia.

## BCR y Banco Nacional (capturas de Wilmer, 14 oct, 1:00 a 1:04 p. m. según el nombre de los archivos)

Capturas en `capturas-wil/` (wil-1 a wil-6). Scripts: `scripts/bcrbn.py` (la cuenta de la app) y `scripts/rev_bcr.py` (la búsqueda de tasas, del revisor).

**Banco Nacional calza al céntimo con la app.** ₡2,000,000 a 24 meses al 16,52 %: el banco da ₡98,423.87 y la fórmula con tasa ÷ 12 da ₡98,423.87. $4,000 a 24 meses al 18,4 %: el banco da $200.47 y la fórmula da $200.47. En la cuenta de la app, con esa cuota como pago, el último pago es $200.47; en colones queda un resto de ₡0.01 para un mes más (lo acepta C7). wil-6 es la tabla de tasas del Banco Nacional; el 16,52 % de la calculadora no aparece en ella (la más cercana es «BN Soluciones, cliente nuevo», 16,61 %).

**BCR: cobra el interés por días exactos sobre un año de 360 días (confirmado).** Sus páginas de préstamos lo dicen: «calculamos los intereses usando el método de "días exactos / año comercial"… se asume que el año tiene 360 días… Interés = Capital adeudado × (Tasa de interés / 360 × Número de días del período)». Copia en `fuentes/bcr-personal-consumo-14oct.txt`, bajada el 14 oct de https://www.bancobcr.com/wps/portal/bcr/bancobcr/personas/prestamos/personal-consumo (también lo dicen las de consolidación, vehículo nuevo y casa fácil). Un mes de 31 días cobra más que uno de 28; en promedio es la tasa × 365/360, lo mismo que se había deducido de las cuotas.
- La tasa de cada producto el BCR no la publica en esas páginas ni en la calculadora. Con 365/360, las cuotas dan 8,75 %, 9,25 %, 8,35 %, 8,65 % y 8,55 % (6 productos, 5 cuotas distintas). Un dato de prensa (El Financiero, 19 abr 2026, fuente secundaria) da 8,55 % para autos de energías limpias, igual que la deducción; para autos de combustión da 8,80 %, no 8,65 %, pero es de hace 6 meses.
- Con 365/360 calza a ₡0.21 como mucho, no al céntimo; la calculadora usa un promedio y el préstamo real cobra según los días de cada mes.
- Las tarjetas dicen «Inicial por mes»: la tasa puede cambiar después. La comparación vale para la cuota del principio.

**Qué pasa en la app con un préstamo del BCR, si el contrato dice 8,75 %:** con esa tasa y la cuota del banco, la app termina en el mismo plazo, pero el último pago le sale entre ₡22,000 y ₡128,000 menor que la cuota. La app usa una tasa del mes 1,4 % más baja, y en todo el préstamo cuenta cerca de 2 % menos de interés (en consolidación: ₡1,186,777 contra ₡1,208,822 del banco). La fecha de fin no cambia en estos casos.

Esto es lo que la regla C7 tenía que atrapar: mirando solo el plazo, BCR pasaba.

Las calculadoras de BCR y BN dicen que la cuota no incluye pólizas. En la app, las pólizas se anotan aparte en el préstamo.

## Tope legal (BCCR)

- **Vigente, julio a diciembre de 2026** (comunicado CP-BCCR-017-2026, 3 jul 2026; copia en `fuentes/`): 36,48 % en colones, 30,11 % en dólares; microcrédito 51,51 % en colones y 42,65 % en dólares. Es lo que usa la app.
- **Enero a junio de 2026** (CP-BCCR-001-2026, 6 ene 2026): 36,27 %, 30,39 %, 51,21 % y 43,03 %. Es lo que todavía dicen las páginas del BCR: no las actualizaron.
