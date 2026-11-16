# Números de referencia: intereses del año y ahorro con tu plan (spec 6bf)

Salen de `pruebas/v7106intereses_ref.py`, escrito solo desde el texto del spec (6bf.1, 6bf.2 y 6bd.3), sin leer el código de la app. Los números completos están en `numeros.json` (los montos que terminan en `_c` van en céntimos). Hoy, para todos los casos: 6 de noviembre de 2026.

## Datos de ejemplo de la app
- **Intereses este año: ₡331,949.** Tarjeta ₡47,705, Préstamo Popular ₡195,044, Carro ₡89,200. Las pólizas del Carro (₡18,000) no cuentan.
- **Con tu plan** (₡520,000 al mes, la más pequeña primero): ₡4,125,247 de intereses, 41 meses.
- **Solo el mínimo** (₡55,500 + ₡165,000 + ₡215,000 = ₡435,500 al mes, sin pasar de una a otra): ₡6,465,262, 63 meses.
- **Te ahorrás ₡2,340,015** y terminás 22 meses antes.

## Los otros casos (una línea cada uno)
1. **Una tarjeta:** este año ₡37,500 (el pago de diciembre de 2025 no cuenta). Plan ₡67,602 en 9 meses; mínimo ₡247,476 en 31 meses. Ahorro ₡179,874.
2. **Préstamo con póliza y tarjeta:** este año ₡90,400 (las pólizas, ₡24,000, quedan fuera). Plan ₡720,849 en 29 meses; mínimo ₡1,252,593 en 50. Ahorro ₡531,744.
3. **Compra a cuotas y tarjeta:** este año ₡9,000 (las cuotas dan ₡0 y el «Me cayó plata extra» también). Plan ₡46,653 en 9 meses; mínimo ₡116,073 en 24. Ahorro ₡69,420.
4. **El mínimo no cubre los intereses:** la Tarjeta Davivienda cobra ₡30,000 al mes y su mínimo es ₡25,000. Tu plan termina en 11 meses (₡202,283), pero con solo el mínimo esa tarjeta no termina: no hay número, se dice cuál.
5. **Una deuda y el pago igual a su mínimo:** el ahorro es ₡0 (₡181,286 en los dos, 25 meses). Los pagos son de 2025, así que este año da ₡0: «todavía no hay pagos anotados este año».
6. **Céntimos y una deuda quitada:** este año ₡3,401: Tarjeta ₡1,400, Préstamo coop ₡2,000 y Tarjeta vieja (quitada) ₡1. La Tarjeta vieja tenía ₡0.30: el colón que falta para llegar al total va a ella, porque si no diría ₡0. Un pago de 2025 y otro con fecha 12 de diciembre de 2026 no cuentan. Plan ₡266,693 en 25 meses; mínimo ₡404,093 en 39. Ahorro ₡137,400.
7. **El pago no cubre los mínimos:** no hay comparación (la app ya tiene su aviso).
8. **Dos deudas y el pago igual a la suma de los mínimos:** igual hay ahorro, ₡100,387 (plan ₡209,181 en 26 meses; mínimo ₡309,568 en 41). Es porque en tu plan, cuando termina la tarjeta, sus ₡15,000 pasan al préstamo; con solo el mínimo, no.

## Cómo se comprueba
- En todos los casos con número, solo el mínimo cobra igual o más intereses que tu plan (también en 400 casos al azar).
- Las filas por deuda suman el total que se muestra.
- Si a propósito se deja pasar lo de una deuda que terminó a otra (`MUTANTE=rollover`), la prueba falla: el caso 8 da ₡0 y 276 de los casos al azar no cuadran.
