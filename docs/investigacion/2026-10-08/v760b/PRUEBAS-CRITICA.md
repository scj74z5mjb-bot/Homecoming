# CRITICA · `v760b.py` (revisión independiente, 8 oct 2026)

Quién: un crítico que no escribió las pruebas ni la app. Qué tenía: `v760b.py`, `LEEME.md`, `validacion/`, la base (`proto/v760` @ 46d8af1, copia en `base/app`; comprobé que `index.html` y `sw.js` son byte a byte los del commit) y el spec. Qué hice: leí cada aserción contra el spec, corrí todo contra la base, rehice el prototipo en mi propia carpeta, escribí implementaciones equivocadas aparte de las 17 del autor y corrí las pruebas viejas y nuevas contra ellas. Corregí `v760b.py` y `LEEME.md` donde hacía falta, sin bajar ninguna exigencia (el original está en `/…/build760b/critico/v760b.orig.py`).

Líneas del spec que cito (`docs/HOMECOMING-v7-SPEC.md`, HEAD `ab81015`): **l.1225** punto 1 (solo compras a cuotas), **l.1226** punto 2 (0 %), **l.1227** punto 3 (cero a la izquierda), **l.1228** punto 4, **l.1235** regla 3 de M («Céntimos de un dato»). T1 y T2 salen de la tarea, no del spec. El spec ganó hoy los puntos 6–8 (l.1230–1232: fecha quieta, «unos N meses», paso 4 con empate); **no entran** en esta tanda y ninguna prueba los toca.

## 1. Contra la base: fallan por valor, reproducido

`python v760b.py base/app` (original del autor): `{'FALLA': 30}` en 764 s, igual que su corrida (771 s). Cero PASA, cero EXCEPCION. Leí los mensajes de todos los casos en Chromium: cada uno lee un valor distinto del esperado (`'05|050|0,500|05,000'` donde va `'5|50|500|5,000'`, `'Primero Ropa, la más pequeña…'` donde no debe haber línea, `'4,876,325'` donde va `'4,876.32'`, `⟨plan_budget_min_cuo⟩` más «i18n missing» en consola, `FileNotFoundError` en m-02). Ningún fallo es de la prueba (sin excepciones, sin selectores que no existen). Los controles que no deben cambiar (tarjeta + cuota, préstamo al 10 %, «Faltan de anotar», «0.5», pegar 20 dígitos…) pasan en la base y están dentro de los mismos casos.

Con mis cambios (20 casos): ver §6 para los números finales.

## 2. Cada aserción contra el spec

| Caso | Qué afirma | Spec | Veredicto |
|---|---|---|---|
| d1-01 | con solo cuotas no hay línea «Primero {name}…» en Deudas; la línea de pago es exactamente `plan_budget_min_cuo` con lo de más en 0 (sin «Si algún mes podés pagar más…») | l.1225: «Se esconde la línea “Primero {name}…” en Deudas… Con lo de más en 0, la frase queda en su primera mitad» | literal |
| d1-01 | con ₡100,000 queda «…₡30,000 más que tus pagos.»; queda «Tus compras a cuotas no cobran intereses…»; quedan «Cambiar mi pago», «¿Y si…?» y la lista de cuotas | l.1225 no los toca | control (lo que el spec no manda cambiar se queda) |
| d1-01 | Cambiar mi pago y las 4 pestañas de ¿Y si…? sin «Primero»/«empieza por»/«pasan a» | l.1225, regla de construcción: «toda frase que nombre una deuda “primero” o diga que el pago… pasa a otra» | literal, pero **solo con tres regex** (ver §3, H1 y H10) |
| d1-01 | D4: ni «¿Por qué este orden?» ni los botones de orden | l.1228 | literal |
| d1-02 | misma condición que `cuoSolo` (toda deuda **con saldo** es compra a cuotas); una cuota, tarjeta pagada, avalancha guardado, préstamo pagado; controles con préstamo al 10 %, «Faltan de anotar», tarjeta | tarea D1: «misma condición que cuoSolo y wizCuoOnly» | literal |
| d1-03, d1-04 | ni «Tu plan empieza por {name}» ni «…pasan a {next}» en ninguna pantalla visible de Armá tu plan; pantallas vistas 0, 1, 3, 5 | l.1225 y regla de construcción | literal; la lista de pantallas es de la base («como hoy») |
| d1-05 | la clave `plan_budget_min_cuo` en ES y EN con el texto exacto | l.1225 | literal |
| d2-01, d2-02 | «Primero {name}. Ninguna cobra intereses.» / «First {name}. None charge interest.»; también tarjeta al 0 % (la condición de `cuoZero` no mira el tipo); nombre con `esc()` | l.1226 + regla 6 de CLAUDE.md | literal |
| d3-01, d3-02 | campo que dice exactamente «0» y se teclea 5000 → `5`, `50`, `500`, `5,000`; en 6 campos distintos; pegar 20 dígitos los conserva | l.1227 | literal |
| d3-01 | con el cursor **antes** del 0, el 5 deja «5» | l.1227 no habla del cursor | **derivada** (el spec dice «exactamente “0”», sin mirar el cursor). Sigue; si el constructor o Wilmer la rechazan se quita esa comprobación |
| r3-01…r3-04 | saldo con céntimos tocado: un tercer número no entra; borrar el punto o escribir todo de nuevo, vuelve P8 b; hoja y Armá tu plan; $ y ₡ | l.1235, regla 3 | literal |
| r3-05 | lo mismo con céntimos **escritos a mano** y vueltos a tocar | l.1235 dice «cuando lo tocás (un saldo guardado, en una hoja o en Armá tu plan)» | **derivada** (la regla es de “un dato”; el mecanismo, `focusin`, también cubre lo tecleado). Se discute con el constructor |
| t1-01 | m-02 no se cae sin `presupuesto.html`, PASA y lo dice | tarea T1 | literal; el «lo dice» era demasiado estrecho (ver H6) |
| t2-01 | la nota fechada está, en un mismo párrafo, y lo anterior no se borró | tarea T2 | literal |

## 3. Lo que faltaba y lo que cambié

**H1 · El recorrido de Deudas no estaba cubierto (d1-06 nuevo).** Con solo cuotas, el segundo paso del recorrido de Deudas ilumina `#planOrder` y se llama «A cuál le toca primero» («Cuando una se termina, va a la siguiente»: es justo una frase que “dice que el pago pasa a otra”). Lo leí en la base: 2 pasos, el segundo anclado a la línea. En mi prototipo (la línea no se dibuja) el paso se cae solo: «1 de 1». Pero `ORDER_JS` solo mira lo **visible**: una implementación que deje `#planOrder` en el DOM con `display:none` pasaba las 16 pruebas originales y dejaba un paso del recorrido iluminando nada. d1-06 exige que ningún paso sea ese, que todos los pasos ilumines algo visible, y tiene controles (tarjeta + cuota, «Faltan de anotar» + cuotas: el paso sigue y se ve). El `LEEME` decía «no existe (ni vacío ni oculto)»; no era cierto, lo corregí.

**H2 · «Quitar el cero también al pegar» no se atrapaba.** El único pegado probado era sobre un campo **vacío** (no activa la regla). d3-01 agrega, solo en Chromium, Ctrl+V de `5000` y de `5` sobre «0»: quedan `05,000` y `05` («Lo pegado no cambia», lectura literal, l.1227). Es **derivada**; en el prototipo `insert_text('5')` (inputType `insertText`, como un dictado) sí quita el 0 y no se prueba: el spec no distingue.

**H3 · «0» y otro 0.** El 0 también es un número: queda «0», nunca «00», y un 5 después da «5». Una regla escrita para 1–9 daba «00» y no se veía. Derivada de l.1227.

**H4 · R3 miraba el campo una vez.** Una bandera de céntimos que se calcula en el primer toque y no se vuelve a mirar pasaba todo (los pasos de r3_barrido la apagaban antes de probar el siguiente toque). Se agregaron (1d) y (1e): se sale de un campo con céntimos a medio editar, el campo pasa a no tenerlos y al tocarlo otra vez «.505» son miles; y al revés. l.1235 dice «cuando lo tocás».

**H5 · Falta el campo de saldo de una deuda ya pagada.** `#dBal` trae «0» (lo comprobé: base `05,000`, prototipo `5,000`). Entra a d3-02.

**H6 · T1.** (a) «Lo dice» exigía `omitid|saltad|salta ` (con espacio) o «no está … presupuesto»: un `print('(m-02: no hay app/presupuesto.html, se salta)')` falla la prueba sin motivo. Ahora basta una línea que nombre el presupuesto y diga omit/salt/skip/no existe/no hay/no está (y que no sea la línea de resultado). (b) Un arreglo que **quita** la revisión del sha256 por completo pasaba t1-01. t1-02 (nuevo, control derivado de «que lo salte»): con el archivo presente pero cambiado, m-02 sigue fallando con «app/presupuesto.html no cambia».

**H7 · T2.** Normalicé espacios dentro del párrafo (una nota partida en dos líneas no debe fallar por el salto de línea). Probado con cinco notas (§5).

**H8 · Dos controles que la tarea pide y nadie probaba.** t3-01: el caché **sigue** `homecoming-v7.60` (regla 3 de CLAUDE.md empuja a subirlo por costumbre; la tarea dice que no). t3-02: ningún `(?<` en `index.html` (regla 5; la base tiene 0).

**H9 · “Terminás todo en 3 meses”.** d1-03 comparaba el texto literal. Los puntos 6 y 7 del spec (l.1230–1231, fuera de esta tanda) cambian el mes y el «unos». La comprobación acepta «Terminás todo en (unos )?3 meses» y la versión en inglés.

**H10 · Lo que el spec manda “listar en el cierre” no puede ser un `assert`.** Agregué `o.nota(...)`: líneas **«PARA EL CIERRE (no falla)»** debajo del caso con cada frase que nombra una de las cuotas en las pantallas abiertas, y qué dice `#planOrder` con una sola cuota. Con mi prototipo salen, por ejemplo, «(una sola vez) Esa plata va a Ropa.» / «That money goes to Ropa.» (¿Y si… me entra más?) y «Si te cae esa plata, anotala en Hoy… ₡40,000 a Ropa y ₡50,000 a Tele». La primera dice que lo de más **va a una cuota**, justo lo que Deudas dejó de decir con solo cuotas; el spec pide que el constructor la decida y la liste. La prueba no la fija en ningún sentido.

**H12 · Qué queda de `wz5_first` (la más discutible).** El original aceptaba que se escondiera `wz5_first` entera o que quedara `wz5_one`. Corrí las pruebas viejas contra el prototipo del autor (que la esconde entera) y `cuotastest.py` falla: l.243 exige, con solo compras a cuotas, «Zapatos queda en cero en 3 meses (diciembre de 2026).» en el paso 5. Además el spec escribe el ejemplo como «… Ahí los {min} que le pagabas pasan a {next}»: el «…» deja la primera mitad fuera de lo que se esconde. Con la regla 2 de CLAUDE.md (no borrar lo que funciona) lo derivo así: **se esconde «Ahí los… pasan a…» y se queda «{name} queda en cero en {m}.»** (`wz5_one`, ya existe, sin texto nuevo). d1-03 y d1-04 lo exigen (ES y EN, una y dos cuotas, persona nueva incluida). Es una lectura mía: si el constructor o Wilmer prefieren esconder todo, hay que actualizar `cuotastest.py`, decirlo, y quitar esta comprobación; no se baja en silencio.

**H11 · D4 solo estaba en d1-01.** Entra también a d1-02 (una cuota, tarjeta pagada, avalancha guardado, préstamo pagado).

## 4. Dos implementaciones equivocadas por punto (y si se atrapan)

Las 17 del autor (`validacion/mutantes.txt`) siguen atrapadas con el script final (§6). Las mías, sobre el mismo prototipo, solo Chromium (`critico/mutantes_mios.py`; salidas en `critico/mutantes_mios_{orig,nueva}.txt`). «Original» = `v760b.py` del autor; «nueva» = la corregida.

| Punto | Implementación equivocada | Original | Nueva |
|---|---|---|---|
| D1 | esconder «Primero» también con tarjeta + cuotas (`cuoN>0`) | atrapada (d1-01, d1-02, d2-01) | atrapada |
| D1 | esconderlo con CSS y dejar `#planOrder` en el DOM | **NO** | atrapada (d1-06) |
| D1 | `plan_budget_min_cuo` con cualquier cuota (también tarjeta + cuota) | atrapada | atrapada |
| D1 | «Tu plan empieza por» escondido con cualquier cuota | atrapada (d1-03) | atrapada |
| D1 | clave nueva solo en español | atrapada (d1-05) | atrapada |
| D2 | texto nuevo solo en español (EN viejo) | atrapada | atrapada |
| D2 | sin el punto final | atrapada | atrapada |
| D3 | quitar el 0 también al pegar (`/^\d+$/` sin `!paste`) | **NO** | atrapada (d3-01, Ctrl+V) |
| D3 | quitar el 0 solo con 1–9 («0» + 0 = «00») | **NO** | atrapada (d3-01) |
| R3 | bandera de céntimos calculada una sola vez por campo | **NO** | atrapada (r3-01…r3-04) |
| R3 | borrar un decimal apaga la protección (el 2 después de Borrar+1 da miles) | atrapada | atrapada |
| R3 | apagar P8 b para siempre en un campo que tuvo céntimos (m13 del autor), usar `defaultValue` (m14), bloquear siempre (m18) | atrapadas | atrapadas |
| D1 | esconder `wz5_first` entera (la mitad que dice cuándo termina la primera también) | **NO** (y rompe `cuotastest.py`) | atrapada (d1-03, d1-04; H12) |
| T1 | arreglo que no dice que salta | atrapada | atrapada (t1-01) |
| T1 | arreglo que salta la revisión del sha256 siempre | **NO** | atrapada (t1-02) |
| T1 | arreglo que dice «se salta)» (válido) | **falla sin motivo** | pasa |
| T2 | nota sin el commit / partida en dos párrafos / sin «8 oct» / borrando lo viejo / sin nota | atrapadas | atrapadas |

## 5. Fragilidad de tiempos

Leí el código de la prueba buscando esperas fijas:

- Casi todas las esperas (`esperar(450…600)`) vienen **después** de un cambio síncrono (el render de la app es `innerHTML`) y con `reduced_motion='reduce'` (la app apaga `.onb` y las transiciones con ese media query, l.248 y l.352 de `index.html`). Una lectura antes de tiempo exigiría que el render se vuelva asíncrono.
- Teclear usa `keyboard.type` por carácter y `sosiego` (dos lecturas iguales del valor y del cursor); el manejador de `input` de la app corre dentro del mismo evento, así que cuando `type` regresa el campo ya está reescrito. `sosiego` es una red de seguridad, no el mecanismo.
- `lista()` espera `S`, `render` y `num` con tope de 30 s pero **traga** el tiempo agotado; si la app no arranca, el caso falla por valor o por EXCEPCION, no se cuelga. Los topes por acción son de 15 s.
- t1-01 y t1-02 lanzan m-02 (~60 s cada una, 28 campos): son los casos más lentos y los únicos que dependen de otro archivo de pruebas.
- Prueba de carga: ver §6.

## 6. Números finales (todo con reloj fijo. **Ojo:** las corridas completas de abajo son del script con md5 34305ec2… (más el extractor de frases afinado, que se re-corrió en d1-01…d1-04). Después se agregó H12 (el script final es c03f98b5…): solo se re-corrieron d1-03 y d1-04 (Chromium) contra tres apps; **la corrida completa con H12 no se hizo** (el orquestador pidió parar). El constructor la corre)

| Qué | Resultado |
|---|---|
| **Contra la base** (`base/app`, Chromium + WebKit, 20 casos) | `{'FALLA': 32, 'PASA': 3}` en 890 s. Los 3 PASA son controles que deben pasar con la base (t1-02, t3-01, t3-02). Cero EXCEPCION. Los 32 fallos son por valor |
| **Contra el prototipo** (con arreglos de ejemplo de T1 y T2 en `critico/val/`) | `{'PASA': 35}` en 891 s |
| Los 17 mutantes del autor, contra el script final | 17 de 17 atrapados (`critico/final_mutantes_autor.txt`) |
| Mis 11 implementaciones equivocadas | 11 de 11 atrapadas con la nueva; 7 de 11 con la original |
| T1: arreglo sin decirlo / sin guardia / «se salta)» | t1-01 falla / t1-02 falla / pasan las dos (la original fallaba esta última sin motivo) |
| T2: nota sin commit / partida / sin base / borrando lo viejo | las cuatro fallan; la buena pasa |
| **Carga** (6 bucles de CPU en 4 núcleos, promedio de carga 5,5): d1-03, d1-06, d3-01, r3-01 contra el prototipo en Chromium y WebKit | 8 PASA en 239 s, sin una sola diferencia |
| Después de afinar el extractor de frases: d1-01…d1-04 | base: 4 FALLA (Chromium); prototipo: 8 PASA (Chromium + WebKit) |
| Después de H12: d1-03 y d1-04, Chromium | prototipo que **esconde `wz5_first` entera** (`critico/ref`): FALLA, por la comprobación nueva; prototipo que deja `wz5_one` (`critico/ref2`): PASA; base: FALLA (por lo de siempre; la comprobación nueva pasa con la base) |

Cómo se corre todo está en `LEEME.md`. Duración de la corrida completa: ~15 minutos con los dos motores (no ~13: d1-06 y t1-02 se suman).

### Pruebas viejas contra el prototipo

Corridas con Chromium contra el prototipo del autor (`critico/ref`), copiando `base/pruebas`; lo que falla se re-corrió contra la base para separar lo que ya fallaba. Se cortó a mitad por orden del orquestador: **no son todas**.

| Prueba vieja | Contra el prototipo | Contra la base | Qué choca (para el constructor) |
|---|---|---|---|
| `v760test.py` (Chromium) | 19 PASA, **1 FALLA: c-01** | 0 fallas | D2 cambia la frase: `C_FRASE` (l.1068) y sus controles de ES/EN esperan «Primero {name}, la más pequeña. Ninguna cobra intereses.» |
| `v727test.py` | **falla `cuo_one_loan_at_0`** (único) | pasa | D2: l.235–236 esperan «Primero Mamá, la más pequeña. Ninguna cobra intereses.» |
| `cuotastest.py` | **falla l.243** | pasa | D1 con `wz5_first` escondida entera: exige «Zapatos queda en cero en 3 meses (diciembre de 2026).» en el paso 5 con solo compras a cuotas. Ver H12: con `wz5_one` en su lugar debería pasar (**no lo re-corrí** contra `ref2`) |
| `v759test.py` | pasa | — | (tiene e8-03, solo compras a cuotas) |
| `v729test.py` | pasa | — | |
| `v758test.py`, `tourtest.py`, `v725test.py`, `wiztest.py` | **no se corrieron** | — | `tourtest.py` l.337 busca `p.body` distinto de `#planOrder`; vale mirarlo por d1-06 (el recorrido de Deudas pierde su 2.º paso con solo cuotas) |

No corrí nada de D3/R3 contra las viejas más allá de `v760test.py` (que tiene M entero): no choca. No corrí `v751test.py`, `campostest.py`, `invariantes.py` ni el resto de la suite.

## 7. Abierto (no es culpa de las pruebas)

1. **`plan_one` con una sola cuota** («Celular queda en cero en unos 9 meses.» en Deudas): el spec no dice si se queda o se esconde; no se prueba, las líneas «PARA EL CIERRE» muestran lo que sale. (`wz5_first` sí se fija, ver H12.)
2. **«Esa plata va a Ropa»** (¿Y si… me entra más?) con solo cuotas: ver H10. Decisión del constructor (o de Wilmer), a listar.
3. **El recorrido de Hoy** (paso 4: «En “Deudas” ves a cuál le toca primero…») y los consejos 04 y 42 hablan de «la deuda que va primero» / «la siguiente», en general. Están fuera de las pantallas que nombra el spec (Deudas, Tu plan, Armá tu plan 1–5, Cambiar mi pago, ¿Y si…?). No los probé.
4. **Pruebas viejas** que el cambio deja desactualizadas, además de las dos que el autor lista (`v727test.py` l.235–236 y `v760test.py` c-01): ver §6 (corrida de `v760test.py` y `v727test.py` contra el prototipo).
5. El spec ganó los puntos 6–8 hoy; si el constructor los toma después, `d1-03` (ya relajada) y todo lo que mire «Terminás todo en…» se vuelve a leer.

## 8. No comprobado

iPhone real, Safari instalado, Android, el visor de claude.ai. Chromium y WebKit de Playwright no traen el teclado del teléfono: el cursor al reescribir y qué tecla de coma o punto sale con `inputmode=decimal` según la región siguen sin probarse; el pegado se prueba con Ctrl+V (Chromium) e `insert_text` (los dos). Tampoco probé con el constructor real: todo lo que digo de “pasa” es con el prototipo desechable del autor (o el mío, idéntico), que no es la implementación.
