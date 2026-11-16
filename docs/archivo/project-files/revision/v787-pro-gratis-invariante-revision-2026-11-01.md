# Revisión · v7.87 (spec 6ad): ¿prender o apagar el PRO cambia «Lo que te queda» o la quincena?

- **Hora:** 1 nov 2026, 00:04Z (31 oct, 6:04 p. m. en Costa Rica).
- **Quién:** hilo Revisión. Modelo `claude-opus-5-5`. Esfuerzo **xhigh**.
- **tool_use id de la sonda:** `toolu_01JtepaQNT6tAqM5LpUNRpcS` (las dos corridas: v7.86 y la copia mínima).
- **Pedido:** App, por la directora, 31 oct 23:49:34Z. Es antes de construir la v7.87 (P079; decisión de Wil del 31 oct, 22:23:34Z).
- **Solo lectura:** no hice commits ni push.

## Veredicto

1. **El invariante se cumple con el texto de 6ad.2.** No encontré contraejemplos en la cuenta. Hice una copia mínima, con las puertas de la cuenta movidas de `ok` (o del PRO) a `card`. Corrí 200 estados al azar en 5 días distintos. Resultado:
   - 0 diferencias entre el PRO prendido y apagado;
   - 0 diferencias contra el modelo que escribí desde el spec;
   - 0 errores de consola.
2. **Hay un contraejemplo a otra frase de 6ad.2:** «Así "Lo que te queda" y las cajitas de la quincena cuadran». La frase es falsa en 13 de 72 casos con tarjeta y quincena. Clasificación: **conviene arreglar**, antes de que otro agente escriba la prueba desde el texto (6ad.8). Cambiar la regla necesita el sí de Wil (C1).
3. **La v7.86 rompe el invariante, como se espera** (es lo que cambia 6ad): «Lo que te queda» cambia en 24 de 200 casos y la quincena en 89 de 200.
4. **Nada bloquea por la cuenta.** Hay 10 puertas que tienen que cambiar juntas. Si queda una sin cambiar, sale un contraejemplo (N1).

## 1. Cómo lo probé

- **Modelo** (`modelo_6ad.py`): lo escribí desde B4, B5, B7, B9 y 6ad.2. Tomo de la app solo lo que 6ad no cambia: `free` (R6), el último día de pago `L` (B4) y `q1` y `q2` (R10).
- **Sonda** (`toggle.py`, Chromium). El generador arma cada estado al azar:
  - salario: 0, ₡600,000, ₡900,000, ₡1,300,000 o ₡2,500,000;
  - lo básico: 0, ₡150,000, ₡400,000, ₡800,000, ₡800,001 o ₡1,200,000;
  - día de pago: 1, 15, 16, 24, 30 o 31;
  - de 0 a 3 deudas y un ahorro;
  - de 0 a 10 gastos, de hoy hasta 45 días atrás, 25 % en «Otros»;
  - grupos válidos (60 %), inválidos (20 %) o ninguno (20 %);
  - la quincena prendida en el 60 %.

  Los 5 días son 2, 15, 16, 24 y 31 de octubre, a las 10:00. Primero dibuja Tu plata y Hoy con el PRO apagado y lee las funciones y la pantalla. Después prende el PRO y lee lo mismo. Para prender el PRO uso `S.pro.on = true`, que es lo único que `pfToggle` cambia en los datos (línea 2326; después solo cambia de pestaña y abre `shBgSplit`).
- **Copia mínima** (`minima_6ad.py`): son 5 reemplazos, cada uno único. No es el código de App. Sirve para ver si el texto del spec ya da el invariante:
  1. `bgState`: devuelve `card` y calcula `G` con `card`;
  2. `proQuin`: sin la puerta del PRO, y con una guarda para cuando no hay `S.pro`;
  3. `Gh` con `card`;
  4. «Tu mes» suma la fila `−G` con `card`;
  5. `pfMonthExtra` para todos.
- **Cuentas:** `compara_6ad.py` y `quincena_reglas.py`. Todo está en `v787-pro-gratis-pruebas/`.

## 2. Resultados

| | v7.86 (`a94813a5`) | copia mínima de 6ad.2 |
|---|---|---|
| casos (con grupos válidos y el PRO prendido) | 200 (83) | 200 (83) |
| **prendido ≠ apagado:** «Lo que te queda» y `G` | 24 | **0** |
| «Por día» | 14 | **0** |
| Hoy (`#untilCard`) | 24 | **0** |
| quincena (`proQuin`) | 89 | **0** |
| cajitas de la quincena en pantalla | 72 | **0** |
| frase de la quincena | 14 | **0** |
| fila `−G` de «Tu mes» y su nombre | 24 | **0** |
| **contra el modelo:** `G` apagado / prendido | 37 / 13 | **0 / 0** |
| `Gh` prendido | 6 | **0** |
| la quincena existe con el PRO apagado | 89 | **0** |
| errores de consola | 0 | 0 |

En la v7.86 (lo esperado):
- Las 24 diferencias entre prendido y apagado tienen grupos válidos y `G > 0`. Con el PRO apagado, `G = 0` (B1d).
- Las 13 diferencias con el PRO prendido tienen `ok` falso: el PRO está prendido pero los grupos no son válidos. Hoy esos casos dan `G = 0`. Con 6ad, `G` se calcula con la tarjeta. Es lo que dice 6ad.7: «empieza a restar».

Revisé a mano los 3 casos de 6ad.2 y los tres están bien:
- ₡279,100, `G` = 0 y ₡250,000;
- la tele: `G` = ₡300,000 y «No alcanza por ₡50,000»;
- Casa y Comida: `Sg` = ₡700,000 y `G` = 0.

## 3. Hallazgos

### C1 · conviene arreglar · La frase «cuadran» de 6ad.2 es falsa

Las dos cajitas suman `q1 + q2 = free`. Eso pasa por álgebra, y la sonda lo confirma en 89 de 89 casos. La cajita de hoy resta `Gh`, pero «Lo que te queda» resta `G`. `Gh` y `G` son distintos por dos razones:

- **La ventana.** `G` cuenta desde el día de pago `L` (B4). `Gh` cuenta desde el 1 o el 16 (B9; N7: «cuenta desde `I` aunque `I < L`»). Un gasto que cae entre `L` y el 1 o el 16 cuenta en uno de los dos y no en el otro.
- **El tope.** `G` compara `Sg` con todo lo básico (`M`). `Gh` compara `Sgh` con la mitad (`eh`).

En 13 de 72 casos con tarjeta y quincena, las cajitas no suman «Lo que te queda»: en 12, lo anotado no es lo mismo (a veces además cambia el tope); en 1, lo anotado es lo mismo y solo cambia el tope. Tres casos de la sonda, con el PRO apagado y la copia mínima:

- **Una alarma falsa** (31 oct, `k` 12). Le pagan el 31, así que `L` es el 31 oct y la quincena de hoy cuenta desde el 16. Tiene ₡508,000 en «Otros» del 16 al 30, que son del período anterior. «Lo que te queda» dice ₡87,250. La quincena dice «Esta quincena no alcanza por ₡500,257.»
- **Una alarma que falta** (16 oct, `k` 37). Le pagan el 30, así que `L` es el 30 set. Desde el 30 set tiene ₡450,302 en grupos y ₡73,000 en «Otros». Desde el 16 no tiene nada. Arriba dice «No alcanza por ₡30,202». Las cajitas dicen ₡165,000 y ₡178,100, sin ninguna frase.
- **Solo el tope** (15 oct, `k` 32). Le pagan el 24 y lo básico es ₡400,000. Del 1 al 15 tiene ₡465,000 en grupos. `G` = ₡65,000 y `Gh` = ₡265,000. «Lo que te queda» dice ₡135,000, pero las cajitas suman −₡65,000 (−₡446,015 y ₡381,015).

**No es nuevo.** En la v7.86, con el PRO y grupos válidos, las cajitas ya no suman en 7 de 44 casos con quincena. Lo dije el 28 oct (`v780-revision-presupuesto-pro-2026-10-28.md`, §6, «alquiler el 30»). Propuse que las cajitas sumaran `free − G`. B9 en `a94813a5` sigue con la regla de N7, así que no entró. **Lo nuevo con 6ad:** la quincena es gratis y «Otros» resta sin el PRO. Así el caso llega a toda persona que cobra por quincena y anota gastos.

**Qué recomiendo:**
- **Sin el sí de Wil (es texto del spec, no una regla):** borrar «Así "Lo que te queda" y las cajitas de la quincena cuadran», o cambiarla por la verdad: «La quincena cuenta desde el 1 o el 16 y compara con la mitad de lo básico; por eso puede no sumar lo mismo que "Lo que te queda"». Además, 6ad.8 tiene que nombrar los dos casos, para que la prueba no exija que sumen igual.
- **Lo que elegiría yo, con el sí de Wil** (cambia N7 y B9, que están aprobados): **que la cajita de hoy reste el mismo `G` que «Lo que te queda»** (`qh' = qh − G`). Así las dos suman siempre igual, porque `q1 + q2 = free`. En los mismos 72 casos (`quincena_reglas.py`):

  | | B9 de hoy | «resta `G`» |
  |---|---|---|
  | no suman «Lo que te queda» | 13 | **0** |
  | «Esta quincena no alcanza» con «Lo que te queda» ≥ 0 | 2 | 1 |
  | cajitas en positivo con «No alcanza por» | 1 | 0 |

  La alarma falsa que queda (31 oct, `k` 20, le pagan el 16) sale igual con las dos reglas. En la segunda mitad, la frase no ofrece pasar plata de la primera (`move` usa el plan, N9 y N10). No tiene que ver con esto.
  **Lo que se pierde:** la cajita ya no avisa «te gastaste más de la mitad de lo básico en esta mitad». Ese aviso temprano es, creo, el motivo de `eh` en N7 (inferido). Wil decide si vale más el aviso o que los números sumen igual.
- La muestra es chica: 72 casos al azar. Lo único seguro es que «resta `G`» suma igual por construcción.

### N1 · nota · Las puertas que tienen que cambiar juntas

Las líneas son de `app/index.html` en `a94813a5`.

| # | Dónde | Hoy | Con 6ad |
|---|---|---|---|
| 1 | `bgState`, 2263 | `G:ok?…:0` | con `card` (y devolver `card`) |
| 2 | `proQuin`, 2215 | `if(!proOn()\|\|!P.q…` | sin el PRO. **Ojo:** con solo quitar `!proOn()\|\|`, queda `!P.q` primero. Sin `S.pro`, eso da TypeError y tumba Tu plata y Hoy. `S.pro` solo se crea en `proS()` o al cargar un ejemplo con el PRO, así que falta en quien nunca abrió el PRO (lo leí en el código; no lo corrí). Hace falta `proS()` o una guarda. |
| 3 | `proQuin`, 2219 | `Gh=bgState().ok?…` | con `card` |
| 4 | «Tu mes», 2384 | `BS=pro?bgState():null` y `${pro?pfMonthExtra():''}` | la fila `−G` con `card`; la quincena para todos |
| 5 | `proQA`, 2352 | `proOn()&&…` | sin el PRO (llena la hoja del salario, 3658) |
| 6 | hoja del salario, 3659 | `proOn()?pfQAsk():q` | `pfQAsk()` para todos (6ad.3) |
| 7 | `pfQDirty` y `pfQSave`, 2356 y 2358 | salen con `!proOn()`; `const P=S.pro` | sin el PRO, y con `proS()` (sin `S.pro`, `P.q` da error) |
| 8 | tarjeta, 2369 y 2282 | `pro?bgCard():''` y `if(!B.on)return ''` | con `card` (6ad.3; es pantalla, no cuenta) |
| 9 | consejos, 2561 | `pfReady()?'pp_ct_mn1_b'` y `ct_mn2p_b` | con `card` (6ad.3) |
| 10 | `pfDoors`, 2322–2323 | «Anotar a mano» solo con `pfReady()` | con `card` (6ad.3) |

La sonda cubrió los números (1, 2, 3 y 4). Las filas 5 a 10 son de pantalla o de hojas. Las leí, pero no las corrí.

### N2 · nota · A 6ad.7 le falta que la quincena vuelve

Si alguien prendió la quincena con el PRO y después apagó el PRO, `S.pro.q.on` sigue en `true`, porque `pfToggle` solo cambia `on` (línea 2326). Con 6ad, esas cajitas vuelven a salir el día de la actualización. En «PRO apagado», 6ad.7 no lo nombra.

### N3 · nota · Prender el PRO con grupos inválidos

Al prender el PRO con grupos inválidos, se abre «Cuánto va a cada grupo» con los montos guardados. Si la persona toca «Guardar», cambia `S.essentials` (B8), y con eso cambia «Lo que te queda». Eso lo hace la persona, no el PRO. Por eso la prueba del invariante (6ad.8) tiene que comparar antes de que se toque «Guardar».

### N4 · nota · La cabecera de 6ad.2 se queda corta

La cabecera dice «cambia B1d y B9». Pero 6ad.3 también cambia B0, que dice «sin número, sin barra y sin cajitas» (80-Q6). Conviene nombrar B0 en la cabecera, para que quien construya y quien escriba la prueba no lean B0 al pie de la letra.

### N5 · nota · Lo que no revisé

- No comprobé las líneas de las pruebas viejas que lista 6ad.8.
- No revisé los textos de 6ad.5.
- No probé en WebKit ni en Safari: aquí solo hay Chromium.

## Fuentes

- `proto/v786` @ `a94813a5`: `docs/HOMECOMING-v7-SPEC.md` (6u.2 B0–B9, N7, 6ad) y `app/index.html`. Es la fuente primaria y la leí directamente. Límite: es un borrador, y App lo puede cambiar.
- Mi informe del 28 oct, `revision/v780-revision-presupuesto-pro-2026-10-28.md`, §6. Es trabajo mío, así que no es una fuente independiente.
- La sonda y sus salidas, en `v787-pro-gratis-pruebas/`. Límites: 200 estados al azar con semillas fijas, solo Chromium y 5 días de octubre. Una sonda encuentra contraejemplos, pero no prueba que no existan.

## Cómo llegué aquí

- Leí el invariante como «con las mismas entradas»: mismos gastos, mismo lo básico y mismo día. Tocar «Guardar» en la hoja de los grupos no cuenta, porque cambia una entrada (N3).
- El invariante sale del álgebra. Con grupos válidos, `Σ a = ess`, así que `M` es igual con el PRO y sin él, y `G` usa el `Sg` total. La sonda solo confirma que el texto no deja un hueco.
- Mi duda principal es el sentido de «cuadran». Lo leí como «las dos cajitas suman "Lo que te queda"». Si App quiso decir otra cosa, C1 se reduce a cambiar la frase.
- En C1 pesé más que los dos números de la misma pantalla sumen igual que el aviso temprano por mitad. Wil puede pesarlo distinto.
- Posible sesgo: ya había propuesto en octubre que las cajitas sumaran `free − G`. Eso me empuja a ver este caso como prueba de que tenía razón. Por eso la regla queda como decisión de Wil y no como «bloquea».
