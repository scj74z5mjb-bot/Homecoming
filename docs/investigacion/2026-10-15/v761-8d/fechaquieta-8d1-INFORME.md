# Informe: regla 8d.1 (deuda quitada con pagos de este mes) en el modelo de referencia

Archivo cambiado: `fechaquieta_ref.py` (sin leer `app/` ni commits; solo el spec).

## Qué cambié (líneas del archivo nuevo)
- L38-44 `simular(..., g=0)`: parámetro nuevo `g`. Con g = 0 recorre el mismo camino de antes.
- L80-88: en el mes 1 con g > 0, `pago_m = max(min(pago_mes, suma_min), pago_mes - g)`; del mes 2 en adelante, `pago_mes`. L95: el sobrante usa `pago_m`. La comparación «alcanza» (short) sigue con el pago entero.
- L195-202 `partes_del_mes(..., g=0)`: reparte la parte de cada deuda (F5 A) con el mes 1 reducido.
- L216-231 `pagado_a_quitadas`: g = suma de pagos normales (no extra) del mes de `hoy` a ids que ya no están en `deudas_hoy`; cada deuda quitada se redondea a colones (mitad sube) y luego se suman.
- L241, L243, L262 en `terminas`: calcula g y lo pasa a las partes (f5 A) y a la simulación de la fecha (también con f5 B).
- L655 en adelante: `pruebas_quitada_8d1()`, llamada desde el final del archivo, antes de «TODO PASÓ».
Todo lo agregado lleva el comentario «8d.1 (15 oct), agregado por otro agente desde el spec».

## Qué leí del spec
8d.1 completo (regla A y Piso), F1, F2 (en especial el párrafo de los pagos de la bienvenida), F5 A, F6, C2, C4, C6. No leí el informe `v761-revision-2026-10-15.md`, ni `pruebas/quitada.py`, ni `la prueba de la segunda opinión`.

## Dónde el spec no alcanzó y qué supuse (lo más literal)
1. **Pagos de la bienvenida asignados con «¿A qué deuda fue?»**: el modelo no los puede representar (un pago no trae su origen). Agregué la clave opcional `bienvenida_asignado: True` en el pago; esos no suman a g. Los de la bienvenida sin asignar son pagos comunes y entran. Quien compare con la app tiene que decidir cómo marcarlos; el modelo no sabe cuáles son.
2. **«Pólizas más los mínimos de las deudas que quedan»**: lo tomé como la suma de `dueMin` del mes 1 (mínimo en el sentido de C4, redondeado hacia arriba, con la póliza ya dentro porque el mínimo la incluye). Otra lectura posible: pólizas + mínimos con céntimos (lo que la cuenta paga de verdad). Solo difieren con mínimos con céntimos, por menos de ₡1 por deuda.
3. **El piso no cambia ninguna fecha en este modelo.** La simulación siempre paga primero pólizas y mínimos y recorta el sobrante a 0, así que `pago_mes - g` por debajo de los mínimos da el mismo mes 1 que el piso. Está escrito como dice el spec y las pruebas lo cubren, pero un mutante «sin piso» no se distingue aquí. Importa en la app si ahí el pago del mes 1 se usa como número (por ejemplo, para mostrar «Cuánto va a cada deuda»).
4. «Deudas que quedan» = las que tienen saldo en la base del mes. El spec no da otra pista.
5. El spec dice «los mismos que "Cuánto va a cada deuda" muestra como filas de deudas quitadas»: no pude mirar esa pantalla (no leo la app); usé la definición con palabras del spec.
6. Pagos «extra» o de otro mes a una quitada: no suman (el spec dice «regulares de este mes, no los extra»).

## Pruebas nuevas (a mano, explicadas en el comentario del código)
Caso del spec: Tarjeta 200,000 al 36 % (mín 20,000), Préstamo 900,000 al 24 % (cuota 40,000), 100,000 al mes, bola de nieve, hoy 2026-10-14, pago de 40,000 (interés 396) el 3 oct a «c», quitada.
- Con la regla, mes 1 = 100,000 - 40,000 = 60,000 = los mínimos. Tarjeta queda en 186,000, Préstamo en 878,000. Mes 2: 131,580 y 855,560. Mes 3: 75,527.40 y 832,671.20. Termina en el mes 14: nov. 2027 (N = 14).
- Sin la regla (mes 1 de 100,000): Tarjeta 146,000 al fin del mes 1, N = 13, oct. 2027. Es lo que el spec dice que decía Tu plan antes.
- Esos números los verifiqué con una cuenta aparte en coma flotante, escrita sin usar el módulo (N = 14 y N = 13, mismos saldos de los meses 1 a 3).
- (a) Quitada = «c» en la lista con saldo 0 (mín 40,000, 12 %): N = 14, 2027-11 en ambos. Elegí 12 % porque 39,604 de capital da 396.04 de interés y c queda en 0.04; con 0 %, F5 A cuenta los 396 de interés como «de más» y la comparación deja de ser limpia. Con 11.9988 % (interés 396.00 exacto) da lo mismo (corrida aparte).
- (b) Piso: 100,000 a la quitada. g = 100,000, `pago_mes - g` = 0 < mínimos 60,000. El mes 1 reparte exacto 20,000 y 40,000 y el resto no pasa al mes 2. Mismo N = 14 y 2027-11, también con c en la lista (base 99,604).
- Extras: g = 0 no cambia nada; extra, otro mes y `bienvenida_asignado` no suman; dos quitadas se redondean cada una (100.4 + 0.2 = 101 y 50.5 = 51, suman 152). La prueba puede fallar: ignorar g da N = 13.

## Salida de la corrida (`python3 fechaquieta_ref.py`, código de salida 0)
Todo lo anterior sigue pasando (C7, casos 1-13, invariantes, F3/F4/F5, F5 A con sus mutantes). Salida completa:

```
== C7 casos de banco ==
  5310000 @17% x84 cuota 108514.12 -> ok=True resto=0.65 (extracto: 0.65) ultimo=108514.12
  531000 @27% x24 cuota 28875.90 -> ok=True resto=0.02 (extracto: 0.02) ultimo=28875.90
  1062000 @17% x12 cuota 96859.45 -> ok=True resto=0.00 ultimo=96859.40
  1062000 @17% x60 cuota 26393.44 -> ok=True resto=0.00 ultimo=26393.03
  53500000 @7.5% x240 cuota 430992.36 -> ok=True resto=0.00 ultimo=430991.64
  10000 @24% x60 cuota 287.68 -> ok=True resto=0.00 ultimo=287.65
  3000 @28% x18 cuota 206.02 -> ok=True resto=0.00 ultimo=206.00
  2000000 @16.52% x24 cuota 98423.87 -> ok=True resto=0.01 ultimo=98423.87
  4000 @18.4% x24 cuota 200.47 -> ok=True resto=0.00 ultimo=200.47
  -- misma prueba con la tasa +-0.25 (tienen que dar NO ok, si no la prueba no puede fallar) --
    tasa -0.25 1062000 x12: ok=False resto=0.00 ultimo=95226.36 (cuota 96859.45)
    tasa +0.25 1062000 x12: ok=False resto=1637.99 ultimo=96859.45 (cuota 96859.45)
    tasa -0.25 1062000 x60: ok=False resto=0.00 ultimo=13145.09 (cuota 26393.44)
    tasa +0.25 1062000 x60: ok=False resto=13471.66 ultimo=26393.44 (cuota 26393.44)
    tasa -0.25 53500000 x240: ok=False resto=0.00 ultimo=53929.90 (cuota 430992.36)
    tasa +0.25 53500000 x240: ok=False resto=4691266.24 ultimo=430992.36 (cuota 430992.36)
    tasa -0.25 10000 x60: ok=False resto=0.00 ultimo=123.60 (cuota 287.68)
    tasa +0.25 10000 x60: ok=False resto=166.91 ultimo=287.68 (cuota 287.68)
    tasa -0.25 3000 x18: ok=False resto=0.00 ultimo=197.81 (cuota 206.02)
    tasa +0.25 3000 x18: ok=False resto=8.21 ultimo=206.02 (cuota 206.02)
    tasa -0.25 2000000 x24: ok=False resto=0.00 ultimo=91685.64 (cuota 98423.87)
    tasa +0.25 2000000 x24: ok=False resto=6781.51 ultimo=98423.87 (cuota 98423.87)
    tasa -0.25 4000 x24: ok=False resto=0.00 ultimo=186.61 (cuota 200.47)
    tasa +0.25 4000 x24: ok=False resto=13.99 ultimo=200.47 (cuota 200.47)
    tasa -0.25 5310000 x84: ok=False resto=0.00 ultimo=96282.56 (cuota 108514.12)
    tasa +0.25 5310000 x84: ok=False resto=123849.69 ultimo=108514.12 (cuota 108514.12)
    tasa -0.25 531000 x24: ok=False resto=0.00 ultimo=26771.67 (cuota 28875.90)
    tasa +0.25 531000 x24: ok=False resto=2117.85 ultimo=28875.90 (cuota 28875.90)
  OK: 9 casos pasan con su tasa y 18/18 variantes +-0.25 fallan
  (menos interés, 16.75%: saldado_en=83, ultimo=96282.56 -> falla por el último pago, no por el plazo)
== Casos chicos a mano ==
  caso 1 ok: 2 meses, interés 14.10 [{'a': Decimal('600')}, {'a': Decimal('414.10')}]
  caso 2 ok: 5 meses; mes 3 = {'A': Decimal('200.00'), 'B': Decimal('100.00')}
  caso 3 ok: 4 meses; mes 1 = {'X': Decimal('300'), 'C': Decimal('100')}
  caso 4 ok: saldos fin M1 {'A': Decimal('908.33'), 'B': Decimal('825.00')}
  caso 5 ok: mínimo ₡96,859.45 -> ₡96,860 (short con 96,859.45)
  caso 6 ok: never
  caso 7 ok: interés 10.005 -> 10.01
  caso 8 ok: póliza no baja el saldo, 10 meses
  caso 10 ok: mínimo con céntimos, alcanza con ceil y sobra < 1 a lo de más
  caso 11 ok: orden después de mínimos, empates por la lista, «faltan» de última
  caso 12 ok: sin deudas, 0 meses
  caso 13 ok: capital >= 0
  caso 9 ok: {'ok': True, 'short': False, 'never': False, 'N': 6, 'fin': '2027-03'}
== Invariantes del simulador ==
  OK: 493 planes: pago <= presupuesto, cuotas <= su cuota, pagado = capital + intereses + pólizas
== F3 / F4 / F5 (aleatorias, semilla 761) ==
   {'F3a_entero': 400, 'F3b_medias': 400, 'F3c_extra': 400, 'F3c_extra_estricto': 363, 'F4': 398, 'F5': 400, 'F5_extra_adelanta': 363, 'saltados': 18, 'saltados_capital_negativo': 93, 'ingenuo_F3_falla': 400, 'ingenuo_F4_falla': 398}
  OK: F3 (entero, a medias, extra), F4 y F5 pasan; dos mutantes fallan: simular desde el saldo de hoy rompe F3 (400 casos) y olvidar el filtro de mes rompe F4 (398 casos)
  F4 sin pagar: la fecha se corrió en 292 de 300 y nunca se adelantó
== F5 propuesta A (la parte del pago del mes) ==
  a mano ok: parte 100 -> sin cambio; 250 -> 2027-02 (B: 2027-03); 600 -> 2026-10
  piso: A = {'ok': True, 'short': False, 'never': False, 'N': 46, 'fin': '2030-07'} | base 5,780 = {'ok': True, 'short': False, 'never': False, 'N': 46, 'fin': '2030-07'} | sin piso (5,610) = {'ok': True, 'short': False, 'never': False, 'N': 45, 'fin': '2030-06'}
  piso ok: la base queda en el saldo de hoy (distingue 5,780 de 5,610)
   {'exacto_parcial': 403, 'sobrepago': 400, 'sobrepago_adelanta': 298, 'sobrepago_igual': 102, 'saltados': 14, 'mut_sin_parte_falla': 237, 'mut_sin_piso_falla': 1}
  OK: exacto/parcial da lo mismo que B (403); un sobrepago nunca atrasa la fecha (400, adelanta 298, igual 102)
  mutante «resta todo lo pagado» falla en 237 casos; mutante «sin piso» difiere en 1
  info: pagar lo planeado con céntimos del motor, A distinto de sin pagos: 0 de 308
== 8d.1 deuda quitada con pagos de este mes ==
  (a) caso del spec ok: quitada = c en la lista con saldo 0 -> N=14, nov. 2027 (sin la regla: N=13, oct. 2027)
  (b) piso ok: con ₡100,000 a la quitada el mes 1 queda en los mínimos (60,000) y el resto no pasa al mes 2 -> N=14, nov. 2027
  otros ok: g=0 igual, extra/otro mes/bienvenida asignada fuera, cada quitada redondeada a colones y sumadas
TODO PASÓ
```
