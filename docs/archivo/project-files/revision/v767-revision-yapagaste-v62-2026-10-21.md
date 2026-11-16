# Revisión de la matemática · borrador v7.67 «¿Ya pagaste?», versión 6.2 · 21 oct 2026

Ronda corta en xhigh, solo de R2: dónde va la marca de la 6 B. La escribí el 21 oct a las 05:32 UTC (23:32 del 20 oct en Costa Rica).

- Base: rama de App `claude/dreamy-faraday-wt46rh`, del `30b2293` al `55c68fd`, con el aviso A093. Esos commits solo tocan `docs/`: `git diff --stat 30b2293 55c68fd -- app/` sale vacío.
- La app que corrí es el PRO (`proto/v770` @ `8c7d826`), sin tocarlo, con su servidor local (`servidor/local.mjs`), encendido como en `pruebas/synctest.py`. La salida 2 no existe en código: la imité en copias del PRO.
- Pruebas: `/mnt/project-files/revision/v767-pruebas/v62/`.
- R1, R3, la C, «Este mes» y el bloque de choques los leí solo para buscar contradicciones con mi informe de la 6.1. No encontré ninguna (ver al final).

## Veredicto

**Nada bloquea.** La salida 2 funciona por las dos puertas. Lo corrí con la clave de rescate, con un código de 10 caracteres y restaurando archivos. Con archivos y respaldos de antes de la v7.67 (sin la clave), la pregunta sale. Con un respaldo que trae la marca, no sale. Una respuesta en un teléfono llega al otro.

Una parte no es segura tal como está escrita: **rechazar un valor raro.** Con esa regla, una marca rota hace que un respaldo entero no se pueda restaurar, y deja el plan sin sincronizar en los dos sentidos. Conviene cambiarla por «lo que no es `true` cuenta como sin contestar».

K7 cubre las dos puertas. Le faltan los valores raros, el caso de dos teléfonos y dos mutantes.

En resumen:
- **Conviene arreglar:** los valores raros (punto 2) y lo que le falta a K7 (punto 4).
- **Notas:** el costo con un teléfono viejo, y la línea del costo de la B que depende de la salida (punto 3). Un detalle opcional de R1 (al final).

App recomienda la salida 2, no Wilmer. Yo no elijo entre las dos salidas: es diseño. Abajo está el costo corrido de cada una.

## Lo que pidió la directora

### 1 · Archivos y respaldos viejos, sin la clave · bien (corrido)

En todos los casos el teléfono ya tenía la bienvenida hecha con el día 15 y la marca puesta.

| Puerta | Lo que llega | Después | Caso |
|---|---|---|---|
| Restaurar un archivo | 30, sin la marca | «Respaldo restaurado.», 30, sin marca: pregunta | S5 |
| Restaurar un archivo | 30, con `true` | 30, con la marca: no pregunta | S5 |
| Traer tus datos, con la clave | 30, sin la marca | 30, sin marca: pregunta | S1 |
| Traer tus datos, con un código | 30, sin la marca | 30, sin marca: pregunta | S6 |
| Traer tus datos, clave o código | 30, con `true` (a un teléfono sin marca) | 30, con la marca: no pregunta | S6b |

- **Por qué funciona.**
  - `applyShared` (:3468) borra cada clave de `SH_KEYS` que no llega.
  - Restaurar arma `S` entero desde el archivo (:2364).
- **La premisa de la salida 1 también está corrida (S6a).** Con la marca fuera de `S` (`KEY+'.diaOk'`), «Traer tus datos» trae el 30 y la marca se queda puesta. App lo había leído en el código. Ahora está corrido.

### 2 · Valores raros · conviene arreglar (corrido)

El borrador dice: «`true` o ausente; algo raro se rechaza con los textos de error que ya existen». Lo imité en una copia (`s2_estricta`) y probé dos valores raros: `'v2'` (una versión futura) y `false`.

- **Restaurar un archivo** con `'v2'` o con `false`: sale «Ese archivo no es un respaldo de Homecoming.», y el teléfono se queda con sus datos de antes (S5).
- **Traer tus datos con la clave:** sale «No encontramos datos con esa clave. Revisala letra por letra.», aunque el respaldo sí existe (S4). Con un código saldría «Ese código no existe o ya venció» (`sy_err_code`). Ese texto lo leí, no lo corrí.
- **La sincronización de siempre:** un teléfono sube `'v2'`. Desde ahí, el otro teléfono queda en error y deja de recibir y de mandar (S4):
  - no recibió el presupuesto nuevo;
  - su cambio de lo básico no llegó al primero;
  - la versión del respaldo se quedó en 1.

**Por qué importa.** La marca solo muestra o esconde una pregunta. Si la marca se rompe con esta regla, se pierde mucho más: el respaldo entero o la sincronización. Hoy ningún código escribe otro valor, así que nadie lo ve al salir la v7.67. El riesgo es que una versión futura, o una falla al construir, escriba otro valor. Un ejemplo es una línea que guarde `false` en vez de no guardar nada.

**El código ya resuelve casos parecidos:**
- `okFile` (:3466, v7.62, spec U3 regla 6): «bkAt y nudge rotos se descartan; el resto del archivo entra igual». Son marcas de tarjetas, como esta.
- El mismo borrador, en Y5 (l. 130): «Una marca que no tiene la forma … cuenta como «no hay marca»».
- La v7.46 (:3455) deja entrar una moneda desconocida «para que un teléfono viejo no se desconecte».
- **En contra:** `onbNo` (:3460) se rechaza si no es `true` o `false`. El código hace las dos cosas. Pesé más la U3 regla 6, por dos razones: es la regla de las marcas de tarjetas, y rechazar cuesta el respaldo entero.

**Arreglo:** «Contestada es `S.diaOk === true`. Otro valor cuenta como sin contestar y no rechaza el archivo ni el respaldo.»
- Si además se quiere limpiar el valor, va en `normPlan` (:1624), que corre en todas las puertas:
  - al cargar (:1622);
  - al restaurar (:2364);
  - al sincronizar (:3490);
  - al traer tus datos;
  - dentro de `applyShared`.
- Lo corrí en la copia `s2_normaliza`:
  - los cuatro archivos entran;
  - `'v2'` y `false` cuentan como sin marca;
  - traer tus datos funciona;
  - la sincronización sigue en los dos sentidos (S4, S5).
- **El costo de limpiar:** un teléfono de hoy borra el valor que escriba una versión futura. Por eso, si una versión futura necesita otro valor, tiene que usar otra clave. Las claves desconocidas ya entran (:3455). Esto es **inferido**.

### 3 · La vuelta por syncJoin y por la sincronización · bien; dos notas sobre el texto del costo (corrido)

- **Dos teléfonos con la salida 2 (S2):** «Sí» en uno llega al otro. Lo que dice la página en el costo de la B es cierto aquí: «Contestada en un teléfono, no vuelve a salir en otro con el mismo plan».
- **Con un teléfono viejo en el mismo plan (S3):** contestás «Sí» en el teléfono nuevo. Después, el primer cambio que guarda el teléfono viejo borra la marca (versión 3 del respaldo). Sigue borrada después de otros dos cambios.
  - El borrador dice: «ahí la pregunta puede salir una vez más (**inferido**)».
  - Lo corrido dice otra cosa: la pregunta vuelve cada vez que la contestás y el teléfono viejo guarda algo después. Pasa hasta que ese teléfono se actualice.
  - *Por qué:* el teléfono viejo no conoce la clave y no la sube. Una vez que bajó la respuesta, lo próximo que sube la borra. Si nadie más cambió nada, sube su copia tal cual (:3490: `M = rv===sy.ver ? L : merge3(…)`). Si otro sí cambió algo, `merge3` (:3476) también le da la razón al viejo, porque esa clave no cambió en el servidor desde la copia común.
  - *Cuánto dura:* la app baja la versión nueva cuando se abre con internet, y se recarga sola (:3723, v7.51 R9-01). Por eso la ventana suele ser corta. Esto es **inferido**: no corrí una actualización.
  - *Hoy:* el respaldo está apagado en la beta (`SW_RESPALDO`, :713). Esto no le pasa a nadie todavía.
  - **Nota 1.** Conviene que la línea del costo diga: «con un teléfono que todavía no se actualizó, la respuesta se puede borrar y la pregunta vuelve, hasta que ese teléfono se actualice».
- **La salida 1 no tiene este costo.** Su marca es de cada teléfono, así que un teléfono viejo no la toca. A cambio, la pregunta sale en cada teléfono.
- **Nota 2 · La línea del costo de la B depende de la salida.** «Contestada en un teléfono, no vuelve a salir en otro con el mismo plan» vale solo con la salida 2. Con la salida 1 vuelve el texto de la 6.1: «En otro teléfono sale otra vez». La página tiene que mostrar las dos líneas, o atar la línea a la salida elegida.

### 4 · ¿K7 cubre las dos puertas? Sí. Le faltan cuatro cosas · conviene arreglar

**Lo que ya cubre.** Las dos puertas: (a) restaurar y (b) traer tus datos, con la clave y con un código. También el caso «con la marca, no pregunta» y el mutante «la marca fuera de `S`, o dentro de `S` pero fuera de `SH_KEYS`».
- Lo corrí (`fuera_sh`).
- El caso (b) lo ve fallar, con la clave y con el código: la marca se queda puesta y no pregunta.
- El caso (a) no lo ve: restaurar cambia `S` entero.
- Basta así, porque (b) está en K7.

**Lo que falta:**
1. **Valores raros, con el arreglo del punto 2.** Un archivo y un respaldo con `'v2'` y con `false`: entran y preguntan. Mutantes:
   - `okShared` u `okFile` que rechaza un `diaOk` raro. Falla: es la copia `s2_estricta` de S4 y S5, corrida.
   - «Contestada» leída como `!!S.diaOk`. Falla con `'v2'`, porque no preguntaría. Esto es **inferido**, no lo corrí.
2. **Dos teléfonos con la v7.67:** «Sí» en uno y el otro no pregunta (S2). Es lo que promete la línea del costo. El mutante `fuera_sh` también falla aquí, porque `shared()` no sube la marca. Esto es **inferido**.
3. **`sample()` con la marca.** Restaurar hace `Object.assign(sample(), archivo)` (:2364). Si `sample()` trajera la marca, un archivo viejo la tomaría de ahí y no preguntaría.
   - Lo corrí (`s2_muestra`): (a) lo ve fallar (queda la marca) y (b) no (`applyShared` la borra).
   - El caso (a) ya lo atrapa. Conviene nombrarlo como mutante, para que alguien lo vea fallar.
4. **«Cambiar» y guardar sin tocar el 30.**
   - `setSave` (:3404) e `ingSave` (:3394) guardan el día solo `if(edited('sPay'))`.
   - Si la marca se pone dentro de ese `if`, guardar con el 30 sin tocar no la pone, y la pregunta vuelve.
   - La regla (l. 564: «`setSave` e `ingSave` al guardar el día») tiene que decir si eso cuenta. Le corresponde un caso en K7.
   - Esto es **inferido**, porque no está construido.

**Opcional:** el caso del teléfono viejo con el PRO tal cual como uno de los teléfonos, para fijar el texto del costo. S3 de `marca_rev.py` muestra cómo armarlo.

## Lo demás de la versión 6.2: sin contradicciones

- **R1.** Ahora:
  - nombra la 8e.4;
  - dice «solo con la 1 B y la 5 A»;
  - tiene su propia fila, B·a y B·b, con el costo corrido.

  Es lo que pedí. Un detalle opcional: el costo de B·b dice «jul. 2028 en vez de ago. 2028». Eso vale desde el 1 de noviembre. El 30 de octubre sigue diciendo ago. 2028 (N1 de la 6.1).
- **La cita de mi corrida** (`mut_sync_fecha` de `e19b_rev.py`: ₡26,145 al escribir el monto, ₡0 después de cambiar la fecha, «Bajó la deuda» ₡55,500) es correcta.
- **R3.** Dice que la marca es una sola, que solo sale con `proOn()` y qué muestra la cajita mientras nadie contesta. Con la salida 2, la marca es `S.diaOk`.
- **La C.** Dice «hasta que la conteste».
- **«Este mes».** Va como dato, sin pregunta.
- **El orden.** «La pieza va junto con el PRO» está en el bloque de choques, como pedí en la N5.

## Lo que corrí

| Archivo | Qué mira | Resultado |
|---|---|---|
| `marca_rev.py` | La salida 2 en cuatro copias del PRO (`vieja`, `s2_estricta`, `s2_normaliza`, `libre`) y dos mutantes de K7 (`fuera_sh`, `s2_muestra`), con el servidor local. Cubre las dos puertas, la sincronización de siempre y un teléfono viejo. | Lo de arriba. Hice cuatro corridas, sumando casos; los casos que ya estaban dieron lo mismo en cada una (S6a está solo en la última). |

- **Consola.** Solo hay dos clases de mensajes, y los dos vienen de la prueba:
  - `icon-192.png`, porque la copia temporal tiene solo `index.html`;
  - el 404 con que el servidor contesta cuando una bóveda todavía no existe. La app lo trata como «no existe» (:3484).

  No hubo ningún error de página.
- **Lectura de código, sin correr:**
  - `okShared` (:3452–3465);
  - `merge3` (:3476);
  - `syncNow` (:3490);
  - `setSave` (:3404);
  - `ingSave` (:3394);
  - la recarga al cambiar de versión (:3723).

## Fuentes

- **El código del PRO** (`8c7d826`, leído en una copia sin la línea del arte). Es la fuente primaria. Límite: la salida 2 no existe en código. La imité con uno a tres cambios de texto por copia, listados en el script. App la puede escribir de otra forma, por ejemplo revisando solo en `okFile`.
- **`servidor/local.mjs`** (`8c7d826`). Según su comentario, es «la misma lógica de la función de Netlify». No lo comparé con esa función.
- **El borrador** (`55c68fd`). Es lo que reviso.
- **Mi informe de la 6.1.** Es mío, y el sesgo es confirmarlo. Por eso corrí la puerta en vez de repetir lo leído.
- No consulté nada externo.

## Cómo llegué aquí

- **Qué supuse:** que las copias se portan como el código que escribiría App. Probé los tres lugares que deciden: `SH_KEYS`, `okShared` y `normPlan`.
- **Qué pesé más:** que una marca que solo muestra o esconde una pregunta no pueda dejar sin restaurar un respaldo ni cortar la sincronización.
- **Dónde tengo dudas:**
  - si alguna vez se va a escribir `false`. Hoy nada lo escribe;
  - cuánto dura un teléfono con la versión vieja. Lo inferí de :3723;
  - si el servidor local se porta igual que la función de Netlify.
- **Sesgos:** recomiendo tolerar los valores raros, y ese principio lo traje yo de la v7.46. Hay un precedente en contra (`onbNo`, :3460) y lo dejo escrito para que App y Wilmer lo pesen.
