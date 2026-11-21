# ref_h9 · referencia de «Me entra más» (spec 6bu.22)

Referencia aparte, en Python, de ¿Y si…? › «Me entra más».
La escribí solo desde el spec (commit 356de614) y el anexo H9.
No leí ni corrí el código de la app.
Sirve para revisar lo que construya otra persona.

Los «l. N» son renglones del spec en ese commit.

## Cómo se corre

Solo Python 3, sin paquetes. No usa la red ni abre un navegador.

```
python3 -I ref_h9.py              # autoprueba: termina con «X de Y»; sale con 1 si algo falla (unos 6 s)
python3 -I ref_h9.py --casos      # escribe casos.json en esta misma carpeta
python3 -I ref_h9.py --mutantes   # corre la autoprueba con cada mutante (unos 2 min)
REF_H9_MUTANTE=3 python3 -I ref_h9.py   # un mutante solo
```

- Hoy la autoprueba da **561 de 561**.
- Si `casos.json` está al lado, la autoprueba lo compara con lo que da el guion. Si no está, avisa y sigue.
- Con un mutante puesto, la autoprueba no compara `casos.json` y `--casos` no escribe nada. Así a cada mutante lo atrapan las cuentas, no el archivo.
- `--mutantes` cuenta como atrapado solo un mutante que termina con «X de Y» y sale con 1. Si se cae, dice «SE CAE» y no cuenta.

## La función

`me_entra_mas(estado, porcentaje, idioma, regla='plan')`

- `estado`: `cur`, `salary`, `budget`, `method` y `debts` (lo que en la app es `S.cur`, `S.salary`, `S.budget`, `S.method` y `S.debts`).
- `porcentaje`: lo que se escribe en el campo, como texto («12,125», «10 %»), o un número.
- `idioma`: `'es'` o `'en'`.
- `regla='mitad'` hace la cuenta vieja, con `amt/2`. Es solo para comparar.

### De dónde sale cada paso

| Paso | Regla | Renglón |
|---|---|---|
| 1 | El plan de hoy es `simulate(S.debts, S.budget, S.method)`. | encargo; motor en §3, l. 41–50 |
| 2 | Si el pago no cubre los mínimos, sale solo `wi_short`, antes que el aviso del porcentaje, también con el campo vacío. | l. 7621, 7637, 7649 |
| 3 | Leer el porcentaje: se quitan los espacios y un «%» al final; quedan cifras con un separador como mucho, coma o punto, y ese separador es el decimal. | l. 7651–7660 |
| 4 | Va de 1 a 100, los dos incluidos. Fuera de eso, vacío o si no se entiende: solo `wi_raise_hint`, sin cajitas. | l. 7649, 7684 |
| 5 | `amt = S.salary × pct ÷ 100`, en ese orden. Con más de dos decimales se usan todos. | l. 7662, 7683 |
| 6 | `M = Math.round(amt)`: el número de «Más al mes». Las mitades van hacia arriba (el `round()` de Python las manda al par; aquí no se usa). | l. 7664 |
| 7 | «Va al plan» = `floor(M/2)`; «Para vos» = `M − floor(M/2)`. Unidades enteras, también en dólares. Suman `M`. | l. 7664, ejemplos l. 7668 |
| 8 | Se simula `simulate(S.debts, S.budget + plan, S.method)`, con el `plan` que se ve. Ya no con `amt/2`. En todas las monedas. | l. 7666 |
| 9 | Si esa simulación no termina: solo `wi_no_plan`, en su caja, sin cajitas. | l. 7666, 7619; 6n.11 e, l. 2593; l. 2676 |
| 10 | `n = max(0, meses de hoy − meses con el aumento)`. | encargo (ver pregunta 1) |
| 11 | Cajitas en este orden: «Más al mes» · «Va al plan» · «Para vos» · «Terminás antes», esta solo si `n > 0`. | T5, l. 2691 |
| 12 | Con `n = 0`, debajo va «El mes en que terminás todo no cambia.» (`wi_same`; en l. 7666, `wiSame()`). | T5, l. 2691; l. 7666 |
| 13 | Meses: «1 mes» con 1 (`month_one`) y «{n} meses» con 2 o más (`wi_months`). Nunca «1 meses». | T5, l. 2678 |
| 14 | `money()`: el símbolo y comas de miles, sin decimales, igual en los dos idiomas («₡175,813», «$17»). | l. 58, 879, 883, 4320 |
| 15 | En la v8, la respuesta grande es «Terminás antes» si sale; si no, la primera cajita. Las demás van en filas. | PASE fila 33, l. 5405 |
| 16 | ¿Y si…? no guarda nada: la función no toca el estado. La autoprueba lo mira. | l. 7666 |

### Textos

| Clave | Español | Inglés | Renglón |
|---|---|---|---|
| `wi_more` | Más al mes | More a month | l. 2672 |
| `wi_plan` | Va al plan | Goes to the plan | l. 2672 |
| `wi_yours` | Para vos | For you | l. 2672 |
| `wi_sooner` | Terminás antes | You finish sooner | l. 2672 |
| `wi_same` | El mes en que terminás todo no cambia. | The month you finish everything stays the same. | l. 2672 |
| `wi_no_plan` | Con tu pago de ahora la deuda no empieza a bajar. Primero hay que subir el pago. | With your current payment, the debt won't start going down. You need to raise your payment first. | l. 5212 |
| `wi_raise_hint` | Escribí un porcentaje entre 1 y 100. | Enter a percentage from 1 to 100. | l. 7258 |
| `month_one` | 1 mes | **no está en el spec** | l. 2678 |
| `wi_months` | {n} meses | **no está en el spec** | l. 2678 |
| `wi_short` | **no está en el spec** | **no está en el spec** | l. 2593 lo corta |

Cuando el spec no da el texto, la función devuelve la clave y el número, y el texto en `null`. No inventé ninguno.

## Lo que copié de mathcheck.py

- Los renglones **7 a 73** de `mathcheck.py` en el commit **356de614**, tal cual: `cents`, `rank`, `rank_x`, `est_interest`, `due_min` y `sim`.
- Están entre las marcas «COPIA» y «FIN DE LA COPIA». La autoprueba mira que el bloque tenga el mismo md5 (`31f5a71237a0e072ee5176c25a406116`).
- No importo el archivo: al importarlo arranca un navegador.
- Uso `sim` y `due_min`. `est_interest`, `one_time`, `seq` y `hits` quedan sin uso.
- Honestidad: el comando con que leí la copia me mostró los renglones 1 a 80. Vi también, sin usarlos, el encabezado (1 a 6) y el comienzo de `cobro_mes1` (74 a 80). Nada de eso está en `ref_h9.py`.

**Cuenta aparte.** `meses_una_deuda` cuenta los meses de una deuda sola sin póliza (C1 a C3, l. 1279–1281): interés al céntimo y después el pago. Usa el `cents` de la copia. La autoprueba la compara con `sim` en los 4 casos de dólares y en la tarjeta con «2».

## Qué trae casos.json

Lo genera `python3 -I ref_h9.py --casos`. UTF-8, con sangría.

Cada caso tiene:
- `entrada`: `hoy` (la cuenta no lo usa), `cur`, `salary`, `pct` tal como se escribe, `budget`, `method` y `debts` completas.
- `esperado`: la salida en `es` y en `en`.
- `regla_vieja` (en los que la comparación sirve): la misma cuenta con `amt/2`, en `es` y en `en`.
- `meses`: `plan_hoy`, `con_plan`, `con_mitad`, `n_con_plan`, `n_con_mitad`.
- `iguales_en_pantalla`: si la regla vieja muestra lo mismo.

La salida trae `amt`, `M`, `plan`, `tuyo`, `pago_simulado`, `meses_plan_hoy`, `meses_con_aumento`, `diferencia_meses` (sin tope), `n`, `resultado` (`cajitas`, `wi_short`, `wi_raise_hint`, `wi_no_plan` o `sin_regla`), `cajitas` en orden (clave, rótulo, valor y texto), `sale_terminas_antes`, `terminas_antes`, `sale_wi_same`, `sale_wi_no_plan`, `mensaje` y `v8` (grande, filas, abajo). El campo `como_leer` del archivo lo explica.

Secciones:

1. **`dolares`** (4): los de `casos_entrada.json`.

   | Caso | M · plan · tuyo | Plan de hoy | Con `plan` | Con `amt/2` | Se ve |
   |---|---|---|---|---|---|
   | tarjeta | $17 · $8 · $9 | 16 | 16 (pago $158) | 15 ($158.50) | `wi_same`; antes, «Terminás antes 1 mes» |
   | un_mes_mas | $58 · $29 · $29 | 32 | 28 ($267.40) | 29 ($267.26) | «Terminás antes» 4; antes, 3 |
   | dos_meses | $7 · $3 · $4 | 108 | 98 ($78.16) | 96 ($78.71) | «Terminás antes» 10; antes, 12 |
   | plan_cero | $1 · $0 · $1 | 100 | 100 ($10) | 98 ($10.25) | `wi_same`; antes, «Terminás antes 2 meses» |

2. **`spec_ejemplos`** (32): la tarjeta con «2» («1 mes»); las 20 entradas de la tabla y de la prueba de 6bu.22 con salario ₡1,450,000 (l. 7672–7686); los 7 repartos de l. 7668 (con «100», así «Más al mes» es el salario); tres con el pago bajo los mínimos (`wi_short`); uno con `wi_no_plan`. La deuda de la tabla la puse yo: las cajitas no dependen de ella.
3. **`controles_colones`** (20): al azar, semilla 356. Todos con `plan` ≠ `amt/2` (si son iguales, el control no mide nada). 14 con «Terminás antes», 5 con `wi_same` y 1 con `wi_no_plan`. En los 20, la regla nueva y la vieja muestran lo mismo, en español y en inglés.
4. **`sorteo_controles`**: para llegar a esos 20 se sortearon 13,966 estados en colones. Ninguno mostraba otra cosa con `amt/2` (el spec dice 0 de 1,903, l. 7666). 37 caían en la pregunta 2.
5. **`sin_respuesta_del_spec`** (3): `mas_tarde_colones`, `mas_tarde_dolares` y `sin_regla`. Llevan mi lectura. Una prueba los debería reportar, no hacer fallar, hasta que Wilmer decida.

Para leerlo desde node: armar `S` con la `entrada` (más lo que la app pida: idioma, horas, etc.), abrir ¿Y si…? › «Me entra más», escribir `entrada.pct` y comparar las cajitas en orden, los rótulos, los montos, si sale «Terminás antes» y con qué `n`, y si sale `wi_same`, `wi_no_plan`, `wi_raise_hint` o `wi_short`. Donde `texto` es `null`, comparar el número y la clave.

## Qué mira la autoprueba

| Grupo | Qué | De dónde |
|---|---|---|
| copia | el bloque copiado tiene el md5 de los renglones 7–73 | mathcheck.py, 356de614 |
| A | tarjeta: $17, $8, $9, `wi_same`, sin «Terminás antes», pago simulado $158, v8; con `amt/2` («$8.50»), «Terminás antes 1 mes»; meses contra la cuenta aparte | l. 7666 |
| A2 | tarjeta con «2»: «1 mes» (`month_one`), cuatro cajitas en orden, «Terminás antes» grande en la v8 | l. 2678, 2691, 5405 |
| B | los 7 repartos, con `repartir` y en pantalla, en ₡ y en $ | l. 7664, 7668 |
| C | la tabla de ₡1,450,000 y las entradas que dan el aviso | l. 7651–7686 |
| D | `plan` = 0: los meses del plan de hoy y `wi_same`; con `amt/2` daba otra cosa | l. 7666 |
| E | un_mes_mas da un mes más de «Terminás antes» que `amt/2`; dos_meses, dos menos; meses contra la cuenta aparte | anexo H9; conteos de l. 7666 |
| F | 20 controles en colones iguales con las dos reglas; `|plan − amt/2| < 1` | l. 7666 |
| G | en todos: `plan + tuyo = M`, `plan = floor(M/2)`, se simula con `plan`, `n ≥ 0`, «Terminás antes» si y solo si `n > 0`, `wi_same` si y solo si `n = 0`, `wi_no_plan` si y solo si no termina, el estado no cambia | l. 7664, 7666, T5 |
| H | `wi_short` primero, con «5», «150» y vacío | l. 7621, 7637, 7649 |
| I | `wi_no_plan` sola; el caso de la pregunta 2 queda marcado | l. 7666, 7619 |
| J | lectura del encargo: con diferencia negativa, `n = 0` y `wi_same` | pregunta 1 |
| K | cada clave tiene los dos idiomas, o le faltan los dos (salvo los meses en inglés) | regla 7 |
| L | `casos.json` al día | — |

## Mutantes

`python3 -I ref_h9.py --mutantes`. Cada uno hace fallar la autoprueba.

| n | Mutante | Lo atrapa |
|---|---|---|
| 1 | simula con `amt/2` (la regla vieja) | A, D, E |
| 2 | `M` con el `round()` de Python | C («12,125»: 175,812.5 da 175,812), D ($0.50 da $0) |
| 3 | `plan = M − floor(M/2)` | A, B |
| 4 | `n` sin `max(0, …)` | G y J (solo con los casos de la pregunta 1) |
| 5 | «Terminás antes» también con `n = 0` | A, D |
| 6 | `wi_same` también con `n > 0` | A2, E, G |
| 7 | «1 meses» | A, A2 |
| 8 | el porcentaje leído como monto, con `num()` | C |
| 9 | deja fuera el 100 | B, C |
| 10 | `M` con `floor` | C, D |
| 11 | el aviso del porcentaje antes que `wi_short` | H |

El mutante 4 no lo atrapaba ningún caso natural: con los 4 de dólares, la tabla y los 20 controles, la diferencia nunca da negativa. Agregué `mas_tarde_colones` y `mas_tarde_dolares`, que hallé buscando. Ojo: lo que atrapa es mi lectura de la pregunta 1, no una regla del spec.

## Diferencias entre el anexo y el spec

- No hallé contradicciones. Seguí el spec.
- Una palabra se presta a dos lecturas. El anexo dice «`plan` da un mes **más** que `amt/2`»; el spec cuenta «22 uno más» (l. 7666). Lo leí como «Terminás antes» con un mes más. Es lo que da `un_mes_mas`: con `plan` el plan termina en 28 meses y con `amt/2` en 29. O sea, con `plan` se termina un mes **antes**; el plan no dura un mes más.
- El anexo nombra `wiSame()`; el spec también (l. 7666), pero no la define. Ver pregunta 3.

## Preguntas que el spec no contesta

1. **Con el aumento, el plan termina más tarde.** Con bola de nieve, más plata puede cambiar a cuál le toca y terminar después.
   - `mas_tarde_colones`: hoy, 21 meses. Con ₡12,500 más al plan («2» con ₡1,250,000), 22. La Tarjeta A queda pagada un mes antes; lo de más se va al Préstamo B (1 %), que ya es más pequeño que la Tarjeta C (36 %); la Tarjeta C sigue sumando intereses. Los intereses del plan suben de ₡1,616,372 a ₡2,536,599.
   - `mas_tarde_dolares`: 40 meses; con $15 más, 42.
   - Pasa igual con la regla vieja: no viene del cambio de H9.
   - Es raro: 0 de 13,966 estados al azar. Sale buscando.
   - Mi lectura, la del encargo: `n = max(0, …)` y sale «El mes en que terminás todo no cambia.». **Eso es falso aquí**: el mes cambia, y para después.
   - Opciones para Wilmer: decir «Terminás después» (`wi_later`, ya existe en T3, l. 2672), o una frase nueva. Lo decide él.
2. **El plan de hoy no termina y con el aumento sí.** l. 7666 dice que `wi_no_plan` sale de la simulación con `plan`, y esa sí termina; pero «Terminás antes» necesita los meses de hoy, que no hay.
   - Ejemplo en `sin_regla`: tarjeta de ₡3,000,000 al 36 % (₡90,000 de interés al mes), pago ₡80,000, «5» con ₡500,000: con ₡12,500 más, termina en 123 meses.
   - 37 de 13,966 estados al azar en colones.
   - La función devuelve `resultado: "sin_regla"` y no pinta nada. Wilmer decide qué sale.
3. **`wiSame()`.** El spec la nombra (l. 7666) y no la define. La leí como el texto de `wi_same` (T3, l. 2672).
4. **`wi_short`.** El texto de hoy no está en el spec. l. 177 trae uno viejo con `{gap}`; l. 2593 lo corta («Primero hay que cubrir tus pagos…»). Devuelvo la clave. Tampoco sé si lleva un monto.
5. **Los meses en inglés.** T5 da «1 mes» y «{n} meses» en español, no el inglés de `month_one` ni de `wi_months`. l. 3952 tiene «{n} month» y «{n} months», pero para otras claves (Tu lista). Devuelvo la clave y `n`.
6. **¿`wi_short` con qué pago?** 6bu.21 dice «si el pago no cubre los mínimos» (l. 7621). Lo leí con `S.budget`, el pago de hoy, aunque con el aumento sí alcanzaría.
7. **Sin deudas con saldo.** El motor da 0 meses en los dos planes: `n = 0` y saldría `wi_same`. El spec no dice si «Me entra más» se ofrece ahí. No va en `casos.json`.
8. **Bordes de la lectura del campo.** «12.» y «12,» (separador sin decimales) y «,5» caben en «cifras con un separador como mucho»: leí 12 % y 0.5 % (este da el aviso). Quité todo espacio, también el de no separación. Un «%» al principio no se entiende.
9. **Meses de cuatro cifras.** ¿«{n} meses» con 1,000 o más lleva coma? Solo pasa cerca del tope de 1,200 meses. Lo dejé sin coma.
10. **La fecha quieta.** En «Pongo un pago extra», 17c (l. 1275) dice que «Terminás N meses antes» es lo que baja Tu plan desde la base del mes. Para «Me entra más», 6bu.22 dice `simulate(S.debts, …)` con los saldos de hoy, y eso seguí. Si ya hay pagos anotados este mes, los meses de ¿Y si…? y los de Tu plan pueden no cuadrar. Desde el spec no lo puedo ver.

## Lo que esta referencia no hace

- No escribe la prueba de node ni mide la pantalla.
- No sabe cómo la app arma `S.debts` (deudas quitadas, «Faltan de anotar»): usa las deudas tal como vienen en la entrada.
- No comprobado en la app ni en el iPhone.
