# ref_h9 · referencia de «Me entra más» (spec 6bu.22)

Referencia aparte, en Python, de ¿Y si…? › «Me entra más».
La escribí solo desde el spec (commit 806fc426) y el anexo H9 de ese mismo commit.
No leí ni corrí el código de la app.
Sirve para revisar lo que construya otra persona.

Los «l. N» son renglones del spec en el commit 806fc426. Hasta l. 7666 son los mismos de 356de614. De ahí para abajo corren 6 renglones, porque llegaron las respuestas a las preguntas (l. 7668 a 7672).

## Cómo se corre

Solo Python 3, sin paquetes. No usa la red ni abre un navegador.

```
python3 -I ref_h9.py              # autoprueba: termina con «X de Y»; sale con 1 si algo falla (unos 15 s)
python3 -I ref_h9.py --casos      # escribe casos.json en esta misma carpeta
python3 -I ref_h9.py --mutantes   # corre la autoprueba con cada mutante (unos 3 min)
REF_H9_MUTANTE=3 python3 -I ref_h9.py   # un mutante solo
```

- Hoy la autoprueba da **643 de 643**.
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
| 4 | Va de 1 a 100, los dos incluidos. Fuera de eso, vacío o si no se entiende: solo `wi_raise_hint`, sin cajitas. | l. 7649, 7690 |
| 5 | `amt = S.salary × pct ÷ 100`, en ese orden. Con más de dos decimales se usan todos. | l. 7662, 7689 |
| 6 | `M = Math.round(amt)`: el número de «Más al mes». Las mitades van hacia arriba (el `round()` de Python las manda al par; aquí no se usa). | l. 7664 |
| 7 | «Va al plan» = `floor(M/2)`; «Para vos» = `M − floor(M/2)`. Unidades enteras, también en dólares. Suman `M`. | l. 7664, ejemplos l. 7674 |
| 8 | Se simula `simulate(S.debts, S.budget + plan, S.method)`, con el `plan` que se ve. Ya no con `amt/2`. En todas las monedas. | l. 7666 |
| 9 | Tienen que terminar los dos planes, el de hoy y el del aumento (`!P.ok || !R.ok`). Si alguno no termina: solo `wi_no_plan`, en su caja, sin cajitas. | l. 7666; P2, l. 7670; l. 7619; 6n.11 e, l. 2593; l. 2676 |
| 10 | `n = max(0, P − R)`, los meses de «Terminás antes»; `tarde = max(0, R − P)`, los de «Terminás después». P y R son los meses del plan de hoy y con el aumento. | T5, l. 2691; P1, l. 7669 |
| 11 | Cajitas en este orden: «Más al mes» · «Va al plan» · «Para vos» · y en el cuarto lugar «Terminás antes» si R < P, o «Terminás después» (`wi_later`) si R > P. | T5, l. 2691; P1, l. 7669 |
| 12 | `wiSame()` sale solo si R = P. Es el texto de `wi_same`: «El mes en que terminás todo no cambia.». Va debajo de las cajitas. | T5, l. 2691; l. 7666; P1, l. 7669; P3, l. 7671 |
| 13 | Meses: «1 mes» con 1 (`month_one`) y «{n} meses» con 2 o más (`wi_months`). Nunca «1 meses». Vale también para los de «Terminás después» (`wiMo`). | T5, l. 2678; P1, l. 7669 |
| 14 | `money()`: el símbolo y comas de miles, sin decimales, igual en los dos idiomas («₡175,813», «$17»). | l. 58, 879, 883, 4320 |
| 15 | En la v8, la respuesta grande es «Terminás antes» o «Terminás después» si sale; si no, la primera cajita. Las demás van en filas. | PASE fila 33, l. 5405; P1, l. 7669 |
| 16 | ¿Y si…? no guarda nada: la función no toca el estado. La autoprueba lo mira. | l. 7666 |

### Textos

| Clave | Español | Inglés | Renglón |
|---|---|---|---|
| `wi_more` | Más al mes | More a month | l. 2672 |
| `wi_plan` | Va al plan | Goes to the plan | l. 2672 |
| `wi_yours` | Para vos | For you | l. 2672 |
| `wi_sooner` | Terminás antes | You finish sooner | l. 2672 |
| `wi_later` | Terminás después | You finish later | l. 2672 (T3); P1, l. 7669 |
| `wi_same` | El mes en que terminás todo no cambia. | The month you finish everything stays the same. | l. 2672; P3, l. 7671 |
| `wi_no_plan` | Con tu pago de ahora la deuda no empieza a bajar. Primero hay que subir el pago. | With your current payment, the debt won't start going down. You need to raise your payment first. | l. 5212 |
| `wi_raise_hint` | Escribí un porcentaje entre 1 y 100. | Enter a percentage from 1 to 100. | l. 7258 |
| `month_one` | 1 mes | el del diccionario | l. 2678; P4, l. 7672 |
| `wi_months` | {n} meses | el del diccionario | l. 2678; P4, l. 7672 |
| `wi_short` | el del diccionario | el del diccionario | P4, l. 7672 |

«El del diccionario» quiere decir que el spec no escribe el texto: es el que ya está en la app, sin cambio (P4, l. 7672). Ahí la función devuelve la clave y el número, con el texto en `null`, y la prueba compara la clave y el número. No inventé ningún texto.

## Lo que copié de mathcheck.py

- Los renglones **7 a 73** de `mathcheck.py` en el commit **356de614**, tal cual: `cents`, `rank`, `rank_x`, `est_interest`, `due_min` y `sim`.
- Están entre las marcas «COPIA» y «FIN DE LA COPIA». La autoprueba mira que el bloque tenga el mismo md5 (`31f5a71237a0e072ee5176c25a406116`).
- No importo el archivo: al importarlo arranca un navegador.
- Uso `sim` y `due_min`. `est_interest`, `one_time`, `seq` y `hits` quedan sin uso.
- Honestidad: el comando con que leí la copia me mostró los renglones 1 a 80. Vi también, sin usarlos, el encabezado (1 a 6) y el comienzo de `cobro_mes1` (74 a 80). Nada de eso está en `ref_h9.py`.

**Cuenta aparte.** `meses_una_deuda` cuenta los meses de una deuda sola sin póliza (C1 a C3, l. 1279–1281): interés al céntimo y después el pago. Usa el `cents` de la copia. La autoprueba la compara con `sim` en los 4 casos de dólares y en la tarjeta con «2».

## Qué trae casos.json

Lo genera `python3 -I ref_h9.py --casos`. UTF-8, con sangría. Sale igual cada vez.

Cada caso tiene:
- `entrada`: `hoy` (la cuenta no lo usa), `cur`, `salary`, `pct` tal como se escribe, `budget`, `method` y `debts` completas.
- `esperado`: la salida en `es` y en `en`.
- `regla_vieja` (en los que la comparación sirve): la misma cuenta con `amt/2`, en `es` y en `en`.
- `meses`: `plan_hoy`, `con_plan`, `con_mitad`, `n_con_plan`, `n_con_mitad` (los de «Terminás antes»; los de «Terminás después» están en `tarde` de cada salida).
- `iguales_en_pantalla`: si la regla vieja muestra lo mismo.

La salida trae `amt`, `M`, `plan`, `tuyo`, `pago_simulado`, `meses_plan_hoy`, `plan_hoy_termina`, `meses_con_aumento`, `con_aumento_termina`, `diferencia_meses` (P − R, sin tope), `n`, `tarde`, `resultado` (`cajitas`, `wi_short`, `wi_raise_hint` o `wi_no_plan`), `cajitas` en orden (clave, rótulo, valor y texto), `sale_terminas_antes`, `terminas_antes`, `sale_terminas_despues`, `terminas_despues`, `sale_wi_same`, `sale_wi_no_plan`, `mensaje` y `v8` (grande, filas, abajo). El campo `como_leer` del archivo lo explica.

Secciones:

1. **`dolares`** (4): los de `casos_entrada.json`.

   | Caso | M · plan · tuyo | Plan de hoy | Con `plan` | Con `amt/2` | Se ve |
   |---|---|---|---|---|---|
   | tarjeta | $17 · $8 · $9 | 16 | 16 (pago $158) | 15 ($158.50) | `wi_same`; antes, «Terminás antes 1 mes» |
   | un_mes_mas | $58 · $29 · $29 | 32 | 28 ($267.40) | 29 ($267.26) | «Terminás antes» 4; antes, 3 |
   | dos_meses | $7 · $3 · $4 | 108 | 98 ($78.16) | 96 ($78.71) | «Terminás antes» 10; antes, 12 |
   | plan_cero | $1 · $0 · $1 | 100 | 100 ($10) | 98 ($10.25) | `wi_same`; antes, «Terminás antes 2 meses» |

2. **`spec_ejemplos`** (35):
   - la tarjeta con «2» («1 mes»);
   - las 20 entradas de la tabla y de la prueba de 6bu.22 con salario ₡1,450,000 (l. 7676–7692);
   - los 7 repartos de l. 7674 (con «100», así «Más al mes» es el salario);
   - tres con el pago bajo los mínimos (`wi_short`);
   - `sin_plan`: no termina ninguno de los dos planes → `wi_no_plan`;
   - `hoy_no_termina`: el plan de hoy no termina y con el aumento sí (termina en 123 meses) → `wi_no_plan` (P2, l. 7670);
   - `mas_tarde_colones`: hoy 21 meses, con el aumento 22 → «Terminás después 1 mes» (P1, l. 7669);
   - `mas_tarde_dolares`: hoy 40 meses, con el aumento 42 → «Terminás después 2 meses» (P1, l. 7669).

   La deuda de la tabla la puse yo: las cajitas no dependen de ella.
3. **`controles_colones`** (20): al azar, semilla 356. Todos con `plan` ≠ `amt/2` (si son iguales, el control no mide nada). 14 con «Terminás antes», 5 con `wi_same` y 1 con `wi_no_plan` (es de los de P2: el plan de hoy no termina y con el aumento sí). En los 20, la regla nueva y la vieja muestran lo mismo, en español y en inglés.
4. **`sorteo_controles`**: se sortean siempre 10,000 estados en colones, aunque los 20 lleguen antes. Ninguno mostraba otra cosa con `amt/2` (el spec dice 0 de 1,903, l. 7666). 24 eran de P2. Ninguno terminaba más tarde (P1).

Ya no hay sección `sin_respuesta_del_spec`: sus dos casos pasaron a `spec_ejemplos`.

Para leerlo desde node: armar `S` con la `entrada` (más lo que la app pida: idioma, horas, etc.), abrir ¿Y si…? › «Me entra más», escribir `entrada.pct` y comparar las cajitas en orden, los rótulos, los montos, si sale «Terminás antes» o «Terminás después» y con qué meses, y si sale `wi_same`, `wi_no_plan`, `wi_raise_hint` o `wi_short`. Donde `texto` es `null`, comparar el número y la clave.

## Qué mira la autoprueba

| Grupo | Qué | De dónde |
|---|---|---|
| copia | el bloque copiado tiene el md5 de los renglones 7–73 | mathcheck.py, 356de614 |
| A | tarjeta: $17, $8, $9, `wi_same`, sin «Terminás antes», pago simulado $158, v8; con `amt/2` («$8.50»), «Terminás antes 1 mes»; meses contra la cuenta aparte | l. 7666 |
| A2 | tarjeta con «2»: «1 mes» (`month_one`), cuatro cajitas en orden, «Terminás antes» grande en la v8 | l. 2678, 2691, 5405 |
| B | los 7 repartos, con `repartir` y en pantalla, en ₡ y en $ | l. 7664, 7674 |
| C | la tabla de ₡1,450,000 y las entradas que dan el aviso | l. 7651–7662, 7676–7692 |
| D | `plan` = 0: los meses del plan de hoy y `wi_same`; con `amt/2` daba otra cosa | l. 7666; P3, l. 7671 |
| E | un_mes_mas: «Terminás antes» sube 1 contra `amt/2`; dos_meses: baja 2; meses contra la cuenta aparte | l. 7666; anexo H9 |
| F | 20 controles en colones iguales con las dos reglas; `|plan − amt/2| < 1`; 0 distintos en los 10,000 sorteados | l. 7666 |
| G | en todos: `plan + tuyo = M`, `plan = floor(M/2)`, se simula con `plan`, `n = max(0, P − R)` y `tarde = max(0, R − P)`, «Terminás antes» si y solo si R < P, «Terminás después» si y solo si R > P, `wi_same` si y solo si R = P, `wi_no_plan` si y solo si alguno de los dos planes no termina, el estado no cambia | l. 7664, 7666, 7669, 7670, T5 |
| H | `wi_short` primero, con «5», «150» y vacío | l. 7621, 7637, 7649 |
| I | `wi_no_plan` sola cuando no termina ninguno, y también cuando solo no termina el de hoy | l. 7666, 7619; P2, l. 7670 |
| J | con el aumento el plan termina más tarde: los meses de l. 7669 (21 → 22 y 40 → 42), «Terminás después» de cuarta cajita con «1 mes» y «2 meses», sin `wi_same` ni «Terminás antes», grande en la v8; ES y EN; el texto de `wi_later` | P1, l. 7669 |
| K | cada clave tiene los dos idiomas, o le faltan los dos (salvo los meses en inglés) | regla 7 |
| L | `casos.json` al día | — |

## Mutantes

`python3 -I ref_h9.py --mutantes`. Cada uno hace fallar la autoprueba.

| n | Mutante | Lo atrapa |
|---|---|---|
| 1 | simula con `amt/2` (la regla vieja) | A, D, E |
| 2 | `M` con el `round()` de Python | C («12,125»: 175,812.5 da 175,812), D ($0.50 da $0) |
| 3 | `plan = M − floor(M/2)` | A, B |
| 4 | `n` sin `max(0, …)` | G y J (solo con los casos de P1: lo que se ve no cambia, pero `n` da negativo) |
| 5 | «Terminás antes» también con `n = 0` | A, D |
| 6 | `wi_same` también con `n > 0` | A2, E, G |
| 7 | «1 meses» | A, A2 |
| 8 | el porcentaje leído como monto, con `num()` | C |
| 9 | deja fuera el 100 | B, C |
| 10 | `M` con `floor` | C, D |
| 11 | el aviso del porcentaje antes que `wi_short` | H |
| 12 | `wi_no_plan` solo con `!R.ok` (el plan de hoy que no termina no cuenta) | G, I |
| 13 | sin «Terminás después»: `wiSame()` cuando el plan termina más tarde | G, J |

Los mutantes 4 y 13 no los atrapa ningún caso natural: con los 4 de dólares, la tabla, los 20 controles y los 10,000 sorteados, el plan nunca termina más tarde. Los atrapan `mas_tarde_colones` y `mas_tarde_dolares`, que hallé buscando y que ahora están en el spec (l. 7669).

## Diferencias entre el anexo y el spec

- No hallé contradicciones. Seguí el spec.
- El anexo de 806fc426 trae la línea de código con «Terminás después» (`tarde = max(0, R − P)`, `!P.ok||!R.ok`, `wiSame()` solo sin ninguna de las dos cajitas). Dice lo mismo que l. 7669 y l. 7670.
- El anexo y el spec dicen `wiMo(R − P)`, y el spec no define `wiMo`. Lo leí como el formato de meses de T5 (l. 2678): «1 mes» o «{n} meses». Ver la pregunta 10.
- El anexo viejo decía «`plan` da un mes **más** que `amt/2`». Se prestaba a dos lecturas. El spec nuevo lo aclara (l. 7666): con la regla nueva, «Terminás antes» sube 1 mes en 22 casos y baja 2 en 3. Es lo que dan `un_mes_mas` (4 contra 3) y `dos_meses` (10 contra 12).

## Las preguntas

### Contestadas por el spec (l. 7668 a 7672)

1. **P1 · Con el aumento, el plan termina más tarde.** **Decidió Wil** (21 nov, 18:30:48Z, «Sí, antes de la beta»; l. 7669): si R > P, en lugar de `wiSame()` va la cajita «Terminás después» (`wi_later`) con `wiMo(R − P)`, en el mismo lugar que «Terminás antes» (en la v8, la grande). `wiSame()` sale solo si R = P. No hay texto nuevo: `wi_later` ya está en T3.
   - Con bola de nieve, más plata puede cambiar a cuál le toca y terminar después.
   - `mas_tarde_colones`: hoy, 21 meses. Con ₡12,500 más al plan («2» con ₡1,250,000), 22. La Tarjeta A queda pagada un mes antes. Lo de más se va al Préstamo B (1 %), que ya es más pequeño que la Tarjeta C (36 %), y la Tarjeta C sigue sumando intereses. Los intereses del plan suben de ₡1,616,372 a ₡2,536,599.
   - `mas_tarde_dolares`: 40 meses; con $15 más, 42.
   - Ahora dan «Terminás después 1 mes» y «Terminás después 2 meses»; en inglés, «You finish later» con la clave de los meses y el número.
   - Pasa igual con `amt/2`: no viene de H9. Es raro: ninguno en los 10,000 al azar. Sale buscando.
   - Los dos casos están en `spec_ejemplos`, en el grupo J y con el mutante 13.
2. **P2 · El plan de hoy no termina y con el aumento sí.** Sale `wi_no_plan`, como hoy: tienen que terminar los dos (`!P.ok || !R.ok`) (l. 7670). Antes esta referencia lo dejaba sin regla; ya no. Va en `spec_ejemplos` (`hoy_no_termina`), en el grupo I y con el mutante 12.
3. **P3 · `wiSame()`.** Es el texto de `wi_same` (l. 7671). Era mi lectura.
4. **P4 · `wi_short` y los meses en inglés (`month_one`, `wi_months`).** Son los textos del diccionario, sin cambio. La referencia compara la clave y el número (l. 7672). Es lo que ya hacía.

### Siguen abiertas (lecturas mías; el spec no las contesta)

5. **¿`wi_short` con qué pago?** 6bu.21 dice «si el pago no cubre los mínimos» (l. 7621). Lo leí con `S.budget`, el pago de hoy, aunque con el aumento sí alcanzaría.
6. **Sin deudas con saldo.** El motor da 0 meses en los dos planes: `n = 0` y saldría `wi_same`. El spec no dice si «Me entra más» se ofrece ahí. No va en `casos.json`.
7. **Bordes de la lectura del campo.** «12.» y «12,» (separador sin decimales) y «,5» caben en «cifras con un separador como mucho»: leí 12 % y 0.5 % (este da el aviso). Quité todo espacio, también el de no separación. Un «%» al principio no se entiende.
8. **Meses de cuatro cifras.** ¿«{n} meses» con 1,000 o más lleva coma? Solo pasa cerca del tope de 1,200 meses. Lo dejé sin coma.
9. **La fecha quieta.** En «Pongo un pago extra», 17c (l. 1275) dice que «Terminás N meses antes» es lo que baja Tu plan desde la base del mes. Para «Me entra más», 6bu.22 dice `simulate(S.debts, …)` con los saldos de hoy, y eso seguí. Si ya hay pagos anotados este mes, los meses de ¿Y si…? y los de Tu plan pueden no cuadrar. Desde el spec no lo puedo ver.
10. **`wiMo`.** l. 7669 dice `wiMo(R − P)` y el spec no define `wiMo`. Lo leí como «1 mes» o «{n} meses» (T5, l. 2678), igual que los meses de «Terminás antes».

## Lo que esta referencia no hace

- No escribe la prueba de node ni mide la pantalla.
- No sabe cómo la app arma `S.debts` (deudas quitadas, «Faltan de anotar»): usa las deudas tal como vienen en la entrada.
- No comprobado en la app ni en el iPhone.
