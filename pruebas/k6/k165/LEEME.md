# ref_k165.py · referencia aparte de 6v8.98 (K165)

## Qué es

Un modelo en Python de lo que pasa al tocar «Guardar» en la hoja «Nueva deuda» con la regla de K165: cuándo sale la pregunta «¿Eso ya incluye esta deuda?», qué pago al mes queda con cada respuesta, cuándo sale el aviso «Tu pago al mes pasa a {amount}.» y cuándo no sale la línea de antes de guardar.

La escribió Revisión solo desde el spec, sin ver el código de K165 (todavía no existía: la punta era aa4b3ba8, con la app eacd3a13, la misma de 243c048f). Por eso sirve para compararla con lo que construya el Constructor.

Junto a la referencia van dos archivos para comparar con la app: `comparar.cjs` lleva escenarios por la hoja como una persona y `cruzar.py` compara lo que pasó con la referencia y con una corrida base.

**Qué spec.** Los renglones («spec:NNNN») son los de `docs/HOMECOMING-v7-SPEC.md` en aa4b3ba8. 6v8.98 va del 9268 al 9304; su texto es el mismo que en aebf01cf. También leí D8 (spec:1075 y 1076) y 6bu.7 (spec:7173 a 7210), para el piso `S.budget ≥ mins()`.

**Montos exactos.** Con `Decimal`. Un número de JavaScript entra por su forma más corta (la de `repr` en Python, que es la misma que da JavaScript), así 0.1 es 0.1. Se redondea solo donde el spec dice `cents()`: en `N`.

**Revisión independiente.** Un revisor aparte (K139, esfuerzo high, contexto nuevo, con las reglas de `revisor-entrega`) leyó la referencia y la prueba el 29 nov, de 3:50 a 4:26 a. m. hora de Costa Rica. No encontró una mala lectura del spec en la referencia. Encontró huecos en la prueba que compara (la hoja que no guarda, lo de «como hoy» sin mirar, lo de dentro de la pregunta) y dos frases falsas en este LEEME. Todo eso está arreglado abajo, y cada hueco tiene un control que lo hace fallar. Un segundo revisor (`revisor-entrega`, esfuerzo high, contexto nuevo) leyó los arreglos el 29 nov, de 5:32 a 5:38 a. m. hora de Costa Rica. Pidió más: rechazar una base mal elegida, contar el aviso por lo que se ve, la regla de «como hoy» solo para deudas nuevas, los tres fijos de 6bu.7, `sessionStorage`, las esperas y dos cifras de este LEEME. También está arreglado, con los controles de abajo («avisodoble», «escondido» y los mal llamados). Un tercer revisor (`revisor-entrega`, contexto nuevo) miró la entrega final el 29 nov, de 7:06 a 7:11 a. m.: cada cifra de este LEEME sale de los archivos, y encontró una frase falsa sobre los mutantes 11 y 16 (arreglada abajo) y detalles de forma, también arreglados.

## Cómo se corre

Los comandos están en `correr.sh`, y las salidas en `corridas/`. Lo que usa las apps de mentira está en `correr.sh` como comentario, porque necesita armar esas apps antes (ver «Controles»).

```
python3 -I -B ref_k165.py                  # autoprueba: «X de Y»
python3 -I -B ref_k165.py --mutantes       # la autoprueba con cada uno de los 17 mutantes: todos la tienen que hacer fallar
REF_K165_MUTANTE=3 python3 -I -B ref_k165.py
python3 -I -B ref_k165.py --json < entradas.json > salidas.json
python3 -I -B ref_k165.py --azar 165 300 > azar-165-300.json   # escenarios al azar
python3 -I -B ref_k165.py --fijos > fijos.json                  # los ejemplos del spec y unos bordes
```

`REF_K165_QUIEN=<nombre>` pone quién la corrió en la primera línea. El mutante sale de `REF_K165_MUTANTE` y solo al correr el archivo solo: al importarlo no se lee.

Resultado en aa4b3ba8, 29 nov, 7:04 a. m. hora de Costa Rica (md5 db453766): **autoprueba 139 de 139; los 17 mutantes la hacen fallar (17 de 17).**

## La entrada: `k165(B, M0, M1, saldos_antes, camino, respuesta, apagado)`

| Campo | Qué es | Spec |
|---|---|---|
| `B` | `S.budget` antes de tocar «Guardar» | 9274 |
| `M0` | `mins()` antes de agregar la deuda | 9275 |
| `M1` | `mins()` después de agregar la deuda y de `dropOnb`. Se lee de la app después de guardar: `mins()` no depende del pago al mes | 9276 |
| `saldos_antes` | el `balance` de cada deuda de `S.debts` antes de guardar, la de la bienvenida incluida. Una deuda quitada ya no está en `S.debts` | 9281 |
| `camino` | `'nueva'`: `debtSave` de una deuda nueva en la hoja «Nueva deuda», venga de donde venga el botón. `'editar'`: una deuda ya guardada. `'otro'`: Armá tu plan, un archivo, otro teléfono | 9280 |
| `respuesta` | `'si'`, `'no'` o `'cerrar'` (también `'fondo'`, `'escape'`, `'atras'`). `None`: antes de contestar, para saber si la pregunta sale y si la línea de antes se esconde | 9292, 9293 |
| `apagado` | `True` si `window.__v8PreguntaPago = false` | 9304 |

Los montos pueden ir como número, texto o `Decimal`. Un monto que no es finito, un camino o una respuesta que no está en la lista levantan error.

## La salida

| Campo | Qué es |
|---|---|
| `pregunta` | `True` si salen las cuatro condiciones (spec:9279 a 9284) y no está apagado |
| `condiciones` | las cuatro por separado (`nueva`, `sin_saldo`, `hay_pago`, `subiria`) y `apagado` |
| `N` | lo de hoy, D8: `max(B, cents(M1 + max(0, B − M0)))`, sin el piso |
| `pago` | `S.budget` después de guardar. Con la pregunta: `Y = max(B, M1)` con «Sí»; `N` con «No» o al cerrar. Sin la pregunta, en una deuda nueva: `N` con el piso de `mins()` (como hoy). En `'editar'` y `'otro'`: `None` (esta referencia no modela esas reglas; ver «Cómo comparar») |
| `otros_pagos` | el otro pago que la app puede dar en un borde de medio céntimo (ver `bordes`) |
| `aviso` | el monto de `sh_debt_budget_up` al guardar, o `None` si no sale. Solo cuenta con `como_hoy` en `False` |
| `como_hoy` | `True`: la referencia no decide; la app con K165 tiene que hacer lo mismo que con `__v8PreguntaPago = false` |
| `nota_antes` | `'no sale'` con la pregunta (spec:9289); si no, `'como hoy'` |
| `texto` | con la pregunta: `{'clave': 'add_first_q', 'budget': B, …}`. `{budget}` es `money(B)` de la app |
| `lo_de_mas` | con la pregunta y la respuesta: `pago − M1`, el «Lo de más» de «Tu plan» del ejemplo de spec:9298 |
| `bordes` | lo que está a menos de 1e-9 de un umbral o a menos de 1e-6 de medio céntimo: ahí la app, que suma dobles, puede dar el otro lado |
| `avisos_spec` | cosas que el spec dice que no pasan (por ejemplo `M0` > 0 con la pregunta) |

`casos_al_azar(semilla, n)` (o `--azar`) da escenarios de estado para la prueba que compara: el pago, las deudas que ya están y la deuda nueva, en colones y en dólares, en español y en inglés. El 60 % cumple a propósito las condiciones 2 y 3; de los otros, una parte tiene una sola deuda con saldo entre deudas en 0. Las deudas de antes pueden ser tarjetas, préstamos, compras a cuotas (saldo = cuota × cuotas) o «Todas mis deudas». Trae bordes: `B` en 0, 0.004, 0.005 y 0.006, saldos de 0.004, 0.005 y 0.006, `B` con tres decimales, una deuda nueva en 0 o en 0.01, mínimos con céntimos, mínimos más altos que lo que se debe, la tasa en blanco («No la sé», 15 %), la tasa de más de 100 (5 %) y préstamos con la póliza igual a la cuota (un error de la hoja, la app no guarda). Uno de cada diez escenarios edita una deuda ya guardada. La deuda nueva nunca trae un tercer decimal, porque la hoja no lo deja escribir.

`casos_fijos()` (o `--fijos`) da 28 escenarios: los ejemplos de spec:9298 a 9302 con cada respuesta (también por el botón «+ Agregar una deuda» y en inglés), los casos sin pregunta de spec:9302 y de las condiciones, dos bordes que el spec no ordena (la tasa de 150 y la póliza igual a la cuota) y tres de editar una deuda con `budUp` (6bu.7, spec:7180 a 7187: el mínimo baja y el pago vuelve con aviso; baja a medias; la primera subida). Cada uno trae `esperado` (lo que dice el spec, sin pasar por la app) y, en los ejemplos, `M1_spec` (el `M1` del ejemplo). Los de 6bu.7 no son de K165: están para ver que K165 no rompe lo que pasa al editar.

`TEXTOS` trae los tres textos nuevos en los dos idiomas, con el espacio duro (U+00A0) antes de «deuda?» y de «debt?» y el apóstrofo recto de «it's», como los escribe el spec.

## Cómo comparar con la app

Hacen falta tres corridas por app. La base de cada una es otra corrida con **los mismos escenarios** (`cruzar.py` lo comprueba con el md5 del archivo de escenarios):

| Corrida | Base | Qué tiene que dar |
|---|---|---|
| la app con K165, `MODO=k165 APAGADO=1` | la app de antes de K165 (el commit anterior de la misma rama, o la de hoy), `MODO=hoy` | todo igual a la base, y los pagos de la referencia apagada |
| la app con K165, `MODO=k165` | la misma app con `APAGADO=1` (la corrida de arriba) | donde la referencia pregunta: la pregunta, el pago, el aviso y la línea de la referencia, y todo lo demás igual a la base; donde no pregunta, todo igual a la base |
| la app con K165, `MODO=k165 ABRIR=boton` | la misma app con `MODO=k165`, por la consola | todo igual, el pago también: por el botón «+ Agregar una deuda» pasa lo mismo que por `shDebt()` (spec:9280, «venga de donde venga el botón»). Es la única base que puede tener K165 prendido |

Las tres hacen falta. La segunda sola no ve un error que la app tenga prendida y apagada (por ejemplo, un aviso que sale siempre): ese lo ve la primera, y también las reglas de «como hoy» de abajo.

```
APP=… ESCENARIOS=azar-165-300.json MODO=k165 APAGADO=1 node comparar.cjs <carpeta-apagado> 0 300
APP=… ESCENARIOS=azar-165-300.json MODO=k165 node comparar.cjs <carpeta-k165> 0 300
python3 -I -B cruzar.py <carpeta-apagado>/medido-k165-apagado-0-300.json --base <la app de antes>/medido-hoy-0-300.json
python3 -I -B cruzar.py <carpeta-k165>/medido-k165-0-300.json --base <carpeta-apagado>/medido-k165-apagado-0-300.json
```

Lo mismo con `fijos.json` (0 a 28). Los comandos completos están al final de `correr.sh`.

**Qué hace `comparar.cjs` con cada escenario.** Chromium de Playwright, 440 × 956, de día, movimiento reducido y el reloj fijo de la galería de la v8 (`pruebas/galeria-v8/comun.cjs`). Corrí con la galería de lni42k en aa4b3ba8 (`comun.cjs` md5 7dd01141). La rama de Revisión trae una más vieja (71f17f1b): para correrla, copiá `pruebas/k6/k165/` a una rama con la galería al día, o poné `GALERIA=` con la carpeta buena.
1. Arma `S` desde el estado `sin-datos` de la galería, con `S.cur`, `S.lang`, `S.budget` y `S.debts` del escenario, y lo pone en `localStorage` antes de cargar la app. Con `APAGADO=1` pone `window.__v8PreguntaPago = false` también antes de cargar.
2. Envuelve `ask()` y `toast()` para anotar cada llamada (lo que piden y cuántas veces); las dos siguen haciendo lo mismo. Anota también cada vez que `#toast` se prende (clase `on`) con un texto: eso es lo que la persona ve.
3. Lee `B`, `M0` (`mins()`), los saldos, `money(B)`, `S.lang` y el color de `--red`.
4. Abre la hoja: con `shDebt()`, o con el botón «+ Agregar una deuda» de Deudas (`ABRIR=boton`, o el campo `abrir` del escenario), o `shDebt(id)` para editar, y espera a que esté abierta con su «Guardar». Escoge el tipo, llena los campos que se ven y lee la línea `#dBudNote` cuando se queda igual 300 ms.
5. Toca «Guardar» y espera a que la pantalla se quede quieta (el cuadro, la hoja, las deudas, el pago y los avisos sin cambiar por 400 ms; si en 5 s no se queda quieta, lo anota y `cruzar.py` falla). Si sale el cuadro de K165, anota el texto, los botones, su color y si se ve la línea, y contesta: «Sí», «No», un toque en el fondo, Escape o atrás. Otro cuadro de la app (la tasa de más de 100, el error de dedo) se contesta que sí y se anota.
6. Lee `S.budget`, `mins()` (es `M1`), la deuda guardada, los avisos, el aviso que está prendido al final, `t('sh_debt_budget_up', {amount: money(S.budget)})` y una foto de los datos: `S` entero, todo `localStorage` y `sessionStorage` (menos la marca de la propia sonda).

**Qué mira `cruzar.py` en cada escenario.**
- Que la deuda se guarde. Si la pregunta salió y la deuda no se guardó, falla (spec:9291, «la deuda se guarda igual en los dos casos»). Si no se guardó y la base sí, falla. Sin base, solo pasa si el escenario trae un error de la hoja (la póliza igual o mayor que la cuota).
- La pregunta sale si y solo si la referencia dice `pregunta`, y una sola vez.
- El texto y los botones, contra `TEXTOS` en el idioma de `S.lang`, con `money(B)` de la app. Ningún botón rojo: ni la clase `danger`, ni el color de `--red`, ni `ask()` con el tercer dato (spec:9288). Con el cuadro abierto, la línea no se ve.
- El pago, contra `pago` de la referencia (o `otros_pagos`).
- Donde la referencia decide el aviso: pedido una sola vez, igual a `sh_debt_budget_up` con el pago guardado (en español, la frase del spec: «Tu pago al mes pasa a {amount}.»), y prendido en pantalla al terminar. Si no lo pide, ninguno.
- **«Como hoy»** (D8, spec:9284), en una deuda nueva sin la pregunta: la línea de antes sale si y solo si `N` > `B` + 0.005, y no sale el aviso `sh_debt_budget_up` al guardar. Es lo que hace la app de hoy en las 263 deudas nuevas (ver abajo), y una deuda nueva no guarda `budUp` (6bu.7). Al editar, el aviso sí puede salir (6bu.7): ahí se mira contra la base y con los tres fijos de editar.
- Con base: los datos (`S`, lo guardado en `localStorage` y `sessionStorage`, con los `id` de las deudas cambiados por su lugar) iguales a la base, salvo `S.budget` donde la referencia pregunta (spec:9294, «ningún otro dato cambia por la respuesta»). Los avisos iguales a la base, salvo el aviso de K165. La línea de antes y las otras preguntas iguales a la base donde no pregunta. Con una base del mismo modo, todo igual, el pago también.
- En los escenarios de `fijos.json`: que el `M1` de la app sea el del ejemplo del spec (si no, el ejemplo no se está probando), y con K165 la pregunta, el pago y el aviso de `esperado`. Sin K165, «No» y cerrar tienen que dar el pago del ejemplo, porque es lo de hoy; y los de editar con `budUp`, el pago y el aviso de 6bu.7.
- La primera línea dice qué escenarios corrió (del 0 al 300 de los 300) y avisa «NO ES LA CORRIDA ENTERA» si es solo una parte.

`cruzar.py` sale con 0 si todo cuadra, con 1 si algo no cuadra y con 2 si se llamó mal: `MODO=k165` sin `--base`, la base igual al archivo que se cruza, una base con otros escenarios, o una base con K165 prendido (salvo la de la consola para `ABRIR=boton`).

Dos cosas de la salida de `cruzar.py` que se leen mal: «cuadran: X de Y escenarios guardados» cuenta en `Y` los que se tienen que guardar, también los que la app no guardó y debía guardar; y en «otras preguntas de la app» el número es el total, pero la lista muestra solo las primeras 8.

**Lo que esta prueba no hace:**
- Editar una deuda y los otros caminos: la referencia no los modela (`pago` en `None`); solo se comparan contra la base.
- Un segundo toque en «Guardar» con la pregunta abierta (6v8.19, spec:9295). Lleva otra sonda, como `v8/dobleclic.cjs`. Ahí hay que mirar también qué contesta ese segundo toque: si cae en el fondo del cuadro, contesta «No» sin que la persona haya leído la pregunta. El spec no dice nada de eso.
- La pregunta de la tasa de más de 100 siempre se contesta «Sí». El caso «K165 primero y después «No» a la tasa» no se prueba: ahí el pago podría cambiar sin que la deuda se guarde (ver la pregunta 12).
- Otros anchos, la noche, WebKit. No comprobado en iPhone ni en Safari.

## Lo que ya corrí contra la app de hoy

29 nov: las corridas de 5:42 a 5:52 a. m. hora de Costa Rica (la hora de los archivos; los `medido-*.json` no la traen), los cruces a las 6:25 y los controles de `corridas/hoy/` a las 6:26 y a las 7:04. App eacd3a13 (la de aa4b3ba8, sin K165), `comparar.cjs` md5 dbfcdc77, `cruzar.py` md5 2b79355b, `ref_k165.py` md5 db453766. Salidas en `corridas/hoy/`, `corridas/hoy-fijos/`, `corridas/hoy-boton/` y `corridas/repetida/`; cada `cruce.txt` dice en la primera línea la app, quién lo cruzó y la hora, y en la segunda qué escenarios corrió.

- **Los 300 al azar (semilla 165), `MODO=hoy`: 291 de 291 escenarios guardados cuadran.** Los otros 9 no se guardan, y los 9 son préstamos con la póliza igual a la cuota: la app muestra el error de la hoja, como se esperaba.
- **El pago guardado es el de la referencia apagada (`N` con el piso) en 263 de 263 deudas nuevas.** Los 28 de editar se guardan y no se comparan contra la referencia.
- Con K165 la pregunta saldría en 153 de los 291 guardados: 51 con «Sí», 18 con «No» y 84 al cerrar (fondo, Escape o atrás). En esos 153, hoy no sale ningún aviso al guardar. Eso confirma «hoy no salía» de spec:9293.
- Hoy la línea de antes sale si y solo si `N` > `B` + 0.005: 239 con línea y subida, 24 sin línea ni subida, ninguno al revés. En los 300, ninguna deuda nueva muestra el aviso `sh_debt_budget_up` al guardar; el único aviso es «Listo: ahora «Todas mis deudas» cuenta como una deuda tuya.» (6 veces en español y 3 en inglés). Por eso esas dos son las reglas de «como hoy» para una deuda nueva. Al editar, el aviso sí sale cuando 6bu.7 baja el pago: lo muestran los fijos f26 y f27.
- La pregunta de la tasa de más de 100 salió en 14; se contestó que sí y la deuda se guardó.
- **Los 28 fijos: 27 de 27 guardados cuadran**, más la póliza igual a la cuota, que no se guarda. En los 16 ejemplos el `M1` de la app es el del spec, y sin K165 «No» y cerrar dan el pago del ejemplo (₡70,000, ₡540,000, ₡30,000, $125.50 y $126.50). Los tres de editar con `budUp` dan lo de 6bu.7: ₡50,000 con el aviso «Tu pago al mes pasa a ₡50,000.» y `budUp` en `null`; ₡55,000 con su aviso y `b1` en 55,000; y la primera subida, ₡70,000 sin aviso y `budUp` {50,000, 70,000}.
- **El botón «+ Agregar una deuda»** (`ABRIR=boton`, 60 escenarios: 54 por el botón, en español y en inglés, y 6 de editar): 60 de 60 iguales a la consola, datos, avisos, línea y preguntas.
- **La misma corrida dos veces** (los primeros 30 otra vez, contra los 300 como base, `corridas/repetida/`): 30 de 30 iguales. La foto de los datos no cambia de una corrida a otra, así que una diferencia contra la base no es ruido.
- **Visto de paso, no es de K165:** en 6 de las 263 la línea de antes dice un monto menor que el que se guarda. Los 6 tienen la tasa en blanco («No la sé») y un mínimo mayor que lo que se debe. Antes de guardar la línea cuenta solo el saldo; al guardar entra la tasa supuesta y `mins()` cuenta el saldo más el interés del mes. Ejemplo z177: la línea dice ₡3,468,947 y se guarda ₡3,567,036. D8 lo cubre por la letra. Para K165 quiere decir que `M1` tiene que salir de la deuda ya guardada, como dice spec:9276. `cruzar.py` lo lista como «LÍNEA DE HOY» y no falla por eso.

## Controles: la prueba puede fallar

Con la app de hoy (`corridas/hoy/`):
- La misma corrida, cruzada como si la app ya tuviera K165 (`control-como-k165.txt`): **153 de 291 no cuadran**, justo los de la pregunta. Sin `--base` (`control-sin-base.txt`): sale con 2, «MAL LLAMADO».
- Con cada mutante de la referencia (`control-mutantes.txt`): fallan el 5 (21), el 8 (14), el 9 (3) y el 14 (153). Los otros 13 no se notan sin K165: 11 cambian lo que pasa con la pregunta (las respuestas, el aviso, los textos, `Y`). El 11 cambia cómo se redondea el medio céntimo, y ahí `cruzar.py` acepta los dos lados a propósito (la app suma dobles y puede caer en cualquiera); eso lo ve solo la autoprueba. El 17 necesita mínimos con céntimos, y la app no los da.
- Mal llamado a propósito (`control-mal-llamado.txt`): con la base igual al archivo medido sale «MAL LLAMADO: la base es el mismo archivo.»; con una base con K165 prendido, «MAL LLAMADO: la base tiene K165 prendido…». Los dos salen con 2.

Con cinco apps de mentira: la app de hoy más un K165 escrito desde el spec, sin ver el código del Constructor (`controles/shim.js`; `controles/hacer.py` lo pega al final de una copia de la app, con la lista de errores que se plantan). El revisor (K139) escribió el K165 y siete errores; Revisión le agregó dos (`avisoDoble`: el aviso se pide dos veces; `avisoEscondido`: el aviso se apaga a los 50 ms). «bueno» no planta ninguno; «escapan» planta `siempreEs rojo marca avisoD8 lineaNunca avisoRaro doble`; «nonoguarda» planta `noNoGuarda`; «avisodoble» planta `avisoDoble`; «escondido» planta `avisoEscondido`. Las de errores corren los escenarios 0 a 110. «nonoguarda», «avisodoble» y «escondido» se cruzan contra «bueno» apagado. Los cruces están en `controles/`, con el nombre de la corrida y su base. Lo medido de estas corridas no se sube (se vuelve a sacar con `hacer.py` y `comparar.cjs`, como dice `correr.sh`).
- **«bueno» (sin errores plantados).** Apagado contra la app de hoy: 291 de 291. Prendido contra apagado: 285 de 299. Los 14 que no cuadran son de la app de mentira. Lo vi en lo medido, que no se sube: en 8 pregunta antes de que la hoja muestre el error de la póliza, y la deuda no se guarda (z117, z129, z132, z186, z223, z233, z234, z281); en 6, con la tasa de más de 100, la pregunta de K165 sale dos veces, antes y después de la de la tasa (z022, z061, z088, z106, z170, z173). Con los fijos, 26 de 28, por las mismas dos cosas (f24 dos veces, f25 la póliza). Por el botón contra la consola: 59 de 60 (z022, dos veces).
- **«bueno» con cada mutante de la referencia** (`controles/bueno-mutantes.txt`): 12 de los 17 suben de esos 14 (el 1 al 10, el 13 y el 15). El 14 se ve en la corrida apagada (153). El 11 no se puede ver en la app: cambia el medio céntimo, donde `cruzar.py` acepta los dos lados. El 16 (`Y` redondeado a céntimos) sí cambia un pago, el de z106 («Sí» con `B` ₡640,343.005: la referencia da 640343.01 y la app guarda 640343.005), pero z106 ya no cuadra en «bueno» por la pregunta dos veces, así que la cuenta no sube. Con una app sin ese defecto, z106 lo ve. El 17 necesita mínimos con céntimos: `M1` no trae céntimos en ninguna de las 263. El 12 cambia solo el texto que devuelve la referencia, y `cruzar.py` mira el texto contra `TEXTOS`; para eso hay dos controles con los datos (los comandos, como comentario al final de `correr.sh`): sin el espacio duro fallan 161, y con el apóstrofo curvo en «No, it's extra», 58.
- **«escapan», 7 errores plantados: 89 de 109 no cuadran, y cada error se ve.** Botón «Sí» rojo: 56 (el color y el dato `danger` de `ask()`). La pregunta en español con la app en inglés: 11 (texto y botones). Una marca `S.addFirst` guardada: 24. La deuda guardada dos veces: 24. Otro texto en el aviso: 32. El aviso al guardar en «como hoy»: 33. La línea de antes escondida en «como hoy»: 33. La corrida apagada contra la app de hoy: 89 no cuadran, por la línea y el aviso.
- **«nonoguarda»** («No» deja la hoja sin guardar): 34 de 109 no cuadran; 32 por «la pregunta salió y la deuda no se guardó» y 2 por la pregunta dos veces, como en «bueno».
- **«avisodoble»**: 39 de 109; 37 por «la app lo pidió 2 veces» y 2 por la pregunta dos veces.
- **«escondido»**: 39 de 109; 37 por «la app lo pidió pero no se ve al terminar» y 2 por la pregunta dos veces.
- Para que estas apps carguen, al lado de cada `index.html` van enlaces a los otros archivos de `app/`. Sin ellos cada página da «Failed to load resource» y `cruzar.py` falla en todo: eso también lo vi, y lo dejé dicho en `correr.sh`.

## Preguntas: lo que el spec no decide, con la lectura que tomé

1. **Medio céntimo en `cents()`.** El spec no dice hacia dónde. Tomé mitades hacia arriba. Solo pasa si `B` trae tres decimales (de un archivo o un respaldo; la hoja no deja escribir el tercero). La salida lo marca en `bordes` y da el otro pago en `otros_pagos`.
2. **Los umbrales son estrictos**, como los escribe el spec: un saldo de 0.005 no cuenta como saldo, un `B` de 0.005 no es un pago, y `N` tiene que pasar de `B + 0.005`. A menos de 1e-9 de un umbral se marca borde.
3. **`Y` no se redondea.** El spec dice `max(B, M1)` sin `cents()`, igual que el piso de hoy (`if(S.budget<mins())S.budget=mins()`, spec:7175).
4. **El piso `S.budget ≥ mins()` sigue después de D8** («queda como hoy», spec:9294). Sin la pregunta solo cambia algo cuando `M1` trae más de dos decimales y lo de más de antes, `max(0, B − M0)`, es menos de medio céntimo. En la app de hoy `mins()` da unidades enteras (`dueMin` sube cada mínimo a la unidad), así que el piso no se ve en la prueba con la app. Con la pregunta (`M0` = 0) nunca cambia nada: la autoprueba lo barre en 96 combinaciones.
5. **La pregunta sale solo si la deuda se va a guardar.** El spec dice «se guarda una deuda nueva» (spec:9280). Leo que, si la hoja tiene un error (por ejemplo la póliza igual a la cuota, 6v8.25), sale el error como hoy y no la pregunta.
6. **El monto del aviso** es el pago que queda: `Y` con «Sí» (si sube) y `N` con «No» o al cerrar (spec:9292, 9293).
7. **Qué deudas cuentan en la condición 2:** las de `S.debts`. Una deuda quitada sale de `S.debts` (`debtRemove` la filtra), así que no cuenta; la copia de `S.onbGone` tampoco.
8. **«Atrás»** cierra el cuadro como «No» (`answer(false)`, spec:9293). `comparar.cjs` lo hace con `history.back()`.
9. **`M0` distinto de 0 con la pregunta** no debería pasar (spec:9275). Si pasa, la referencia usa el `M0` que le dan y lo anota en `avisos_spec`.
10. **Una deuda nueva con saldo 0.01** tiene saldo (0.01 > 0.005), así que su mínimo cuenta y puede hacer salir la pregunta. Con saldo 0 no.
11. **Dólares en la pregunta.** `{budget}` es `money(B)` (spec:9287), y en dólares `money()` redondea a la unidad: con `B` $100.50 la pregunta dice «$101» y el aviso de «No» dice «$126» por $125.50. Es lo que pide el spec; lo dejo dicho porque la persona escribió $100.50.
12. **La tasa de más de 100 y K165.** Con la tasa en 150 la app de hoy pregunta «Revisá la tasa: ¿es 150% al año?» al guardar. El spec no dice en qué orden van esa pregunta y la de K165. La prueba contesta que sí a la de la tasa y mira la de K165 donde salga, una sola vez.
13. **Dos avisos a la vez.** Hoy, al guardar, sale un solo aviso (por ejemplo «Listo: ahora «Todas mis deudas» cuenta como una deuda tuya.»). Si en un mismo guardado salieran ese y el de K165, el spec no dice cuál se ve. En los 300 no pasa: los 9 «Listo…» son de escenarios sin la pregunta. Si pasa, `cruzar.py` lo marca como un aviso «de menos» contra la base, para que se decida.

## Qué leí y qué no

- Leí 6v8.98 entero, D8 y 6bu.7 del spec en aa4b3ba8, y la tarjeta 4 de `TARJETAS-2.md` (la escribió Revisión).
- Para la referencia, de la app de hoy (eacd3a13, sin K165) usé solo lo que se ve y lo que devuelven `mins()`, `dueMin()` y `money()` en la página, los `id` de los campos de la hoja y una línea de `debtRemove` (para el punto 7). No leí `debtSave`, `budgetAfterAdd` ni `dropOnb`.
- Para la prueba que compara, después de escribir la referencia, leí `ask()`, `answer()`, el comienzo de `toast()` y el token `--red` de la app de hoy. Al buscar `sh_debt_budget_up` vi de pasada dos renglones de la hoja de la deuda; no cambiaron nada de la referencia.
- No vi código de K165.
- No comprobado en iPhone ni en Safari.
