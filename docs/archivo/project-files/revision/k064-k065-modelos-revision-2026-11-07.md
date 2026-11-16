# K064 y K065 en los modelos, y las 16 pruebas nuevas · Revisión xhigh, 7 nov 2026

**Pedido.** La coordinación, 10:25Z. App puso al día con K064/K065 los modelos de cazatest, t66-dia y v7702 `d_*`, y agregó 16 pruebas para las cifras de la sección 3 y la lista 1b de mi revisión anterior. Hay que revisar dos cosas:

- que los modelos sigan al spec y no al código;
- que las pruebas fallen de verdad.

**Versiones.**

- Pruebas: proto/v7112 @ 07da0b81.
- Mutantes: la v7.111. Es la app de beta-prueba @ 49e133fd: el mismo `index.html` que proto/v7111 @ 2a312312, md5 igual.
- Controles: con la v7.111 y con la v7.112 (07da0b81).

Solo leí y corrí copias. No toqué ninguna rama.

## Respuesta corta

1. **Los tres modelos siguen al texto del spec.** Revisé cada fórmula contra 6bh.2, 6bh.3 y 6bh.3 b (sección 1). No copian el código de la app. Tienen dos límites:
   - t66-dia prueba K065 solo sin deudas con saldo. Con deudas, toma lo de deudas de las filas de la pantalla.
   - El modelo de v7702 no tiene K065. Ningún caso de v7702 tiene un pago con fecha futura, así que hoy no da un resultado falso.
2. **Las 18 pruebas pasan con la app sin cambio, en las dos versiones: 36 de 36.** Entre ellas, cazatest (0 diferencias en 756 comparaciones), t66-dia, v7702 `t05`/`t11` y las 9 nuevas de `pruebas/v7112/`.
3. **Las pruebas fallan de verdad.** Escribí 27 mutantes propios en la v7.111. Los 27 mueren en al menos una prueba (tabla 2). App dijo que cada modelo se pone rojo con un mutante de K064 o K065. Es cierto:
   - cazatest muere con K1 y K3;
   - t66-dia muere con J2 y J3;
   - v7702 `t05` muere con K5 y K8.
   Dos reglas solo las agarra v7109test, que no está en el pedido. La primera es K065 en Tu mes (J1, 90 estados). La segunda es la parte de K064 que dice «si termina este mes, lo que falta para terminarla» (K6, 1 fila de 5,035).
4. **«La v7.111 en vivo no tiene un error de cifra»: no lo puedo afirmar así.** Hay un error conocido en vivo:
   - En el CSV de la v7.111, la columna «Capital» sale con ruido de coma flotante: `36339.130000000005` (registro `c111_csv`). La v7.112 lo arregla (6bk.4). El valor es correcto al céntimo; el texto no.
   - La frase vale solo para las cifras que estas pruebas cubren. Además, corrí con Chromium 1194, sin WebKit y sin iPhone.

## 1. Los modelos contra el spec

**cazamodelo R11 (cazatest), 4f879bb4.**

- c sale de `cobro_8e5`: la póliza más lo menor entre lo que se debe (saldo de inicio más el interés, el mayor con el ya anotado, 8e.5) y el mínimo menos la póliza. Es la frase de 6bh.3: «la póliza y el mínimo, sin pasar de lo que se debe; con el interés ya anotado». No usa el `cDue` ni el `alloc.min` de la app.
- El reparto usa `split` de mathcheck.py con c y con «termina» (escrito desde 6bh.3 el 6 nov, 2892025d). Tiene el orden del spec:
  1. primero la regla de antes;
  2. después los pisos: c hacia arriba, o lo que falta para terminar;
  3. el colón sale de la deuda que recibe más «lo de más» y no termina;
  4. si nadie puede dar el colón, el total sube.
- Faltan = máx(0, parte − pagado al colón, ⌈c − pagado⌉, ⌈lo que falta para terminar − pagado⌉ si termina). Es el «texto final» de 6bh.3.
- En modo corto, el modelo no pone el término «termina». Ahí c ya es lo que falta para terminar cuando la deuda termina con su mínimo. Inferido: da lo mismo.

**_v766 (t66-dia), 07da0b81.**

- `pagado_periodo` cuenta los pagos desde el último día de pago, también los de este mes con fecha después de hoy. Los de un mes que no empieza no cuentan. Es 6bh.2 palabra por palabra.
- Límite: con deudas con saldo, `libre()` toma lo de deudas de las filas de «Pagos de este mes» de la página (`filas_mes`, 6y.1). Por eso t66-dia prueba K065 solo sin deudas con saldo. Así eran los 4 estados que fallaban: todos con saldo ₡0. J1 (K065 en `pm`) vive en t66-dia.

**_v7702 (t05 `d`), 6c546b19.**

- `sube` = máx(parte − pagado al colón, ⌈c − pagado⌉) − (parte − pagado al colón), y T sube en esa diferencia («esa fila cuenta así en T»).
- La parte y c van escritas a mano: ₡40,000 y ₡40,000.
- El modelo se niega (ValueError) cuando lo pagado tiene céntimos de .50 o más, o el mínimo tiene céntimos, y no le dieron c. Comprobé que con c entero y menos de .50 la regla nueva da lo mismo que la vieja. Así que esa negativa es la condición correcta.
- Cuenta lo pagado solo hasta hoy (`mes1 <= fecha <= hoy`), sin K065. Con el reloj de siempre (28 oct), ningún caso de `pruebas/v7702/` tiene un pago del 29 al 31 de octubre ni de noviembre (grep). Por eso hoy no da un resultado falso. Los casos con otro reloj (t10, t12) no los revisé uno por uno: inferido.

## 2. Mutantes en la v7.111

Hice un cambio por mutante, en un lugar que sale una sola vez, y lo comparé con su control (la misma prueba con la app sin cambio, en verde). Casi todos son propios. Repetí cinco de mi revisión anterior: M19, M20, M21, M24 y M25 (marcados abajo).

| | Mutante | Muere en | Vive en |
|---|---|---|---|
| K1 | c del reparto hacia abajo (`Math.ceil(x-1e-9)` → `Math.floor(x+1e-9)`) | cazatest (2 de 80 escenarios), reparto_dos | v7702 (sus c son enteros) |
| K3 | sin el piso de la que termina | cazatest (2 de 80), reparto_dos | — |
| K5 | Faltan: ⌈c − pagado⌉ → ⌊c − pagado⌋ | v7702 `t05 d` | cazatest |
| K6 | Faltan: sin «lo que falta para terminar» | v7109test (ref6bh: 1 fila de 5,035, ₡1) | cazatest, v7702 |
| K8 | T: la fila pendiente cuenta su parte, no lo que pide | v7702 `t05 d` | — |
| J1 | `pm` solo hasta hoy (K065 en Tu mes) | v7109test (90 estados) | t66-dia, v7702 |
| J2 | lo pagado del período solo hasta hoy | t66-dia | — |
| J3 | lo pagado del período cuenta también meses que vienen | t66-dia | — |
| F1 | `.ics` +₡1 (M19, que vivía) | ics_monto | — |
| F2a/F2b | «N h» y «Faltan N h» +1 (M20, M21) | achtest | — |
| F3a/F3b/F3c | plata extra: «Bajó la deuda», «Horas a casa», monto de «Deshacer» +1 | pago_extra | — |
| F4a/F4b | «{n} h menos», «unos {m} meses de trabajo» +1 | v794/al | — |
| F5 | «Por día»: la fila de la hoja +₡1 | t66-dia | — |
| F6 | «¿Pagaste todo?»: «Tu parte del plan» +₡1 | v7702 `t11` | — |
| F7 | «Tus logros · {have}» +1 | v782 `c22` (contra la cuenta propia) | — |
| F8a | logro de ahorro «te faltan ₡X» +₡1 (M24) | v770 `t70-p8` | **achtest** |
| F8b | «{have} de {need} h» +1 (M25) | achtest | — |
| F9 | paso 4 «¿Por qué?» +₡1 (M27) | por_que_paso4 | — |
| B1 | PRO, sexta cajita: suma −₡1 | pro_sexta | — |
| B2 | «Lo que te llega»: quincena +₡1 en el cálculo | ingreso_hoja | — |
| B3 | racha: cualquier pago del año cuenta | racha_al_dia | — |
| B4 | historial: el día −1 | historial_fechas | — |
| B5 | logro «extra5» con 4 | logros_umbral | — |

Qué quiere decir:

- **K064 y K065 tienen una prueba que falla con cada una de sus reglas.** Pero dos reglas dependen de una sola prueba larga, v7109test. Si App la saca de la lista, esas dos reglas quedan sin prueba.
- cazatest agarra K1 y K3 en solo 2 de 80 escenarios. La semilla es fija, así que no es suerte, pero el margen es poco.
- El «te faltan ₡X» del logro de ahorro no lo cubre achtest. Lo cubre v770 `t70-p8`, que llama a `achMissText` directo y no lee la pantalla.

## 3. De dónde sale lo esperado en las pruebas nuevas

- Leí las 9 de `pruebas/v7112/`, más los cambios de achtest, pago_extra, v794/al, v782 y v7702 `t11`.
- Lo esperado sale de cuentas escritas en la prueba desde el spec:
  - `_motor_propio.py`: el motor de §3 en céntimos, sin `simulate()`;
  - `reparto()` de reparto_dos;
  - `horas_propias` de achtest;
  - el reparto propio de pago_extra;
  - la cuenta de 6h de v782 `c22`.
- De la app solo usan tres cosas:
  - el estado, para llegar a cada pantalla;
  - el DOM, para leer lo que se ve;
  - I18N, que es texto.
- Dos excepciones, ninguna de cifras:
  - v794/al toma de la app el margen 0 de `#intCard .big`. La prueba lo dice: el spec no lo escribe.
  - reparto_dos llama a `monthSplit` en 3,000 estados para compararlo con su `reparto()`. Eso está bien: lo esperado es lo propio.
- **El spec y la prueba no dicen lo mismo:**
  - 6bk.4 dice que csv_pagos «exige como mucho dos decimales en Capital… falla con la v7.111».
  - En 07da0b81, csv_pagos dice «no se exige nada del formato» y pasa con la v7.111.
  - App tiene esa prueba en curso (su lista: «Prueba del CSV al céntimo», otro agente).

## 4. La v7.112 tiene la misma matemática que la v7.111

Leí el diff de `app/index.html` de 2a312312 a 07da0b81, sin la línea WEBP. Lo que cambia:

- `savSug(why)`: `savSug()` sin argumento devuelve lo mismo que antes; solo `savSug(1)` dice el motivo (6bk.3).
- El capital del CSV, redondeado al céntimo (6bk.4).
- El PRO en el respaldo (6bk.1).
- «Contanos» (U4) y el tope de letras en un cuadro de texto.

Ninguna otra cuenta cambia. Lo que App dice es cierto, salvo el CSV.

## Lo que no comprobé

- Chromium 1194 y la letra del contenedor. App usa 1243. Nada en WebKit ni en iPhone.
- Los mutantes de App de cada prueba nueva (sus tablas). Corrí solo los míos.
- Los mutantes, solo en la v7.111. La v7.112 tuvo solo controles.
- v7109test con su semilla de siempre (200 estados × 6 meses). No probé otras semillas.
- El resto de las 131 pruebas de la lista de App.

## Archivos

En `/mnt/project-files/revision/k064-k065-modelos-revision-2026-11-07-guiones/`:

- `run.py`: el corredor. Copia el árbol, cambia un pedazo que sale una sola vez y corre la prueba.
- `ctl.json` y `ctl.jsonl`: los 36 controles.
- `muts*.json` y `muts.jsonl`: los mutantes y sus resultados.
- `registros/`:
  - los registros de los que viven;
  - los de K6 y J1 en v7109test;
  - el CSV de la v7.111 con el ruido (`c111_csv.log`).

Llamadas: modelo claude-opus-5-5, esfuerzo xhigh, sin subagentes. Empecé a las 10:26Z y terminé a las 11:59Z.

## Fuentes

- `app/index.html` de 2a312312 (la v7.111 = beta-prueba 49e133fd) y de 07da0b81. Las pruebas y `docs/HOMECOMING-v7-SPEC.md` de 07da0b81: 6bh.2, 6bh.3, 6bh.3 b, 6bk.3 y 6bk.4. Son primarias (git).
- Los registros de mis corridas. Son primarios.
- El estado del hilo App y la nota de la coordinación. Son de otros hilos: los usé para saber qué revisar, no como prueba.

## Cómo llegué aquí

Supuse que «sigue al spec» quiere decir dos cosas:

- cada fórmula del modelo se puede leer en el texto de 6bh;
- el modelo no llama a la app.

Lo comprobé fórmula por fórmula. No comprobé quién lo escribió.

Pesé más los mutantes propios que las tablas de App. Si uso los mismos mutantes con los que App armó la prueba, no aprendo nada nuevo.

Lo que más me preocupa es que dos reglas de 6bh solo las agarra v7109test, y K6 en una sola fila. Una prueba larga con una sola fila que falla es fácil de perder. La frase «la v7.111 en vivo no tiene un error de cifra» es más fuerte que lo que medí. El CSV es un contraejemplo chico pero real.
