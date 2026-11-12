# Crítica de ttxttest.py (grupo textos y matemática)

Revisé las pruebas contra el spec 6l T (decidido el 6 oct), 6l Q (decidido el 5 oct) y `para-wilmer.md`. Las corrí contra 1ab6204 y contra el mutante.

**No comprobado en: iPhone, Safari de iPhone, visor de claude.ai.** Corrí todo en Chromium 1194 y en WebKit de escritorio (Playwright).

## Corridas
- **1ab6204** (`base/` es idéntica byte a byte a `git show 1ab6204`):
  - Antes de mis cambios, mi corrida repitió la del autor: fallan 19, pasan los 6 controles.
  - Después (27 casos, `corrida2-1ab6204-chromium.txt` y `-webkit.txt`): fallan 21, todos por valor y ninguno por excepción. Pasan los 6 controles: t1f, t3c, t6c, t6f, q2b y q2d. Chromium y WebKit dan lo mismo.
- **Mutante** (`corrida2-mutante-chromium.txt`): pasan 22.
  - t1e **ahora falla, y está bien que falle.** El mutante dice «Primero Ahorro, la más pequeña», y es falso: Tienda (₡50,000) es más pequeña. La versión anterior de la prueba lo dejaba pasar.
  - t3a, t3b, t6d y q1c fallan por lo que ya decía el autor.

## Lo que corregí en `ttxttest.py`
El original está en `../critica-txt/ttxttest.original.py`.

1. **t1e: «la más pequeña».** Si al haber empate arriba se cae en `plan_snow`, la app dice «Primero Ahorro, la más pequeña…», y es falso. El mutante hacía justo eso y pasaba. Ahora la prueba exige `ok_no_dice_la_mas_pequena`.
2. **t1g (caso nuevo): la hoja «¿Cuál me conviene?» abierta desde el paso 4 de Armá tu plan.** Ahí `shWhy` arma `first` con `wizTarget`, por otra rama del código. Antes nadie la probaba.
3. **t6d: las claves de shUntil.** Ahora se acepta una clave que se reusa en lo nuevo, siempre que aparezca entre comillas en el código fuera de `shUntil`. El spec pide quitar las claves de shUntil, no prohibir que lo nuevo use, por ejemplo, `r_left`. Antes eso salía como falso fallo. Con 1ab6204 sigue fallando: lo comprobé.
4. **q1b: el paso 4.**
   - Antes exigía que el paso 4 no nombrara «Faltan de anotar». El spec dice otra cosa: «no la ofrece ni la sugiere como primera».
   - Ahora pide tres cosas: Tarjeta aparece antes, ningún botón nombra a «Faltan de anotar» y la hoja del paso 4 no empieza por ella.
   - Si el constructor salta el paso 4 (con una sola deuda tuya no hay nada que elegir), la prueba pasa. Antes caía en el paso 5, donde «Faltan de anotar» sale como fila fija, y fallaba en falso.
5. **q1c: mathcheck.** Antes bastaba con que la `rank` de mathcheck dijera «onb», y eso es una condición sobre el código, no una prueba.
   - Ahora exige que el mathcheck nuevo pase contra la app nueva y **falle contra el motor de 1ab6204**: lo copia a una carpeta aparte, junto a la app vieja.
   - Demostración en `demo-q1c/pruebas/mathcheck.py`, un mathcheck con escenarios `onb` y la regla en `rank` y `sim`:
     - con el motor del mutante, pasa;
     - contra 1ab6204 sale con 50 diferencias de orden y 50 de `hits`.
   - Que su `rank` diga «onb» queda solo como dato informativo.
6. **q2e (caso nuevo):**
   - Corregir a 95,001 deja faltando ₡4,999: no vuelve.
   - Después, corregir a 94,000 deja faltando ₡6,000: vuelve con ₡6,000, un pago de ₡1,200 y el aviso.
   - Atrapa al constructor que, cuando falta poco, borra `onbGone`: con eso, «Faltan de anotar» ya no puede volver nunca.

## Dos implementaciones equivocadas por grupo: ¿se atrapan?
| Grupo | Implementación equivocada | ¿La atrapa? |
|---|---|---|
| T1 | why_mine con el texto viejo, o al final (como hoy) | Sí: t1a, t1b y t1d (orden y texto) |
| T1 | `shWhy` sigue poniendo `<strong>` y además el diccionario lo trae (negrita anidada) | Sí: la lista de `strong` no calza (t1a) |
| T1 | Con empate arriba se cae en `plan_snow` («la más pequeña», falso) | **Antes no, ahora sí** (t1e) |
| T1 | La hoja del paso 4 queda con el texto viejo | **Antes no, ahora sí** (t1g) |
| T2 | Se arregla Armá tu plan pero no la hoja de Deudas | Sí: t2c (solo en ES) |
| T2 | Negrita en una parte nomás, o la nota visible también con Tarjeta | Sí: `boldTodo` y el control de t2a/t2b |
| T3 | Vidrio transparente (alfa 0) en vez de pasarlo a noche | Sí: t3c (cambia la forma de lo opaco) |
| T3 | Oscurecer todo el frasco, contorno incluido | Sí: t3b |
| T6 | Lleva a Tu plata pero no baja a «Tu mes» | Sí: sin bajar, el título queda en y = 477 con 700 de alto; el tope es 69 + 233 |
| T6 | Se quita la tarjeta entera (opción B) | Sí: t6a (`ok_sin_billetera` necesita la tarjeta) |
| T6 | «-» (guion) en vez de «−» (U+2212) | Lo marca como error. El spec y la maqueta 13 usan «−»; ver la nota para el constructor |
| Q1 | `rank` la pone última, pero `simulate` igual le da lo que libera una deuda pagada | Sí: `hits` en q1a |
| Q1 | `simulate` la salta, pero `rank` sigue poniéndola primera (Tu plan y el paso 4 la nombran) | Sí: q1a (`rank`) y q1b |
| Q1 | mathcheck sin escenarios con «Faltan de anotar» | **Antes no, ahora sí** (q1c contra 1ab6204) |
| Q2 | Umbral de ₡5,000 también en dólares | Sí: q2d |
| Q2 | Con menos del umbral se borra `onbGone` | **Antes no, ahora sí** (q2e) |

## Lo que queda abierto (no lo corregí: necesita decisión o es de otro grupo)
1. **«La más pequeña» que es falso (decisión de Wilmer).** Con «Faltan de anotar» en ₡20,000 y Tarjeta en ₡80,000, el mutante dice dos cosas:
   - en el paso 4, «Es la más pequeña: la ves en cero en 6 meses»;
   - en Tu plan, «Primero Tarjeta, la más pequeña».

   Las dos son falsas, porque «Faltan de anotar» es más pequeña. Hay un caso parecido que ya existe: «la más pequeña, sin contar las compras a cuotas» (`plan_snow_cuo`). Hace falta un texto nuevo, por ejemplo «la más pequeña de las tuyas», y lo aprueba Wilmer. q1b lo informa en `info_paso4_dice_la_mas_pequena` y en `info_tu_plan_dice_la_mas_pequena_*`, pero no lo exige.
2. **t1e: qué decir con empate arriba y órdenes distintos.** No hay texto aprobado: `plan_aval`, `plan_snow` y `plan_cuo_*` no sirven. La prueba exige nombrar a Ahorro sin «cobra más intereses», sin «la más cara» y sin «la más pequeña».
   - Lo más cercano a lo aprobado es «Primero {name}.», sin motivo. Es texto nuevo: se anota como regla que salió al construir, en ES y EN.
   - Otra salida sería no mostrar la línea, pero esa no pasa `ok_nombra_la_primera`.
3. **t1e: el empate con tasa supuesta.** El spec dice que plan_aval «se coordina con 11b (`topUnclear`)», y `topUnclear` también cuenta la tasa supuesta (No la sé, o el 20 % de la bienvenida). La prueba solo cubre el empate real. Si el constructor usa `topUnclear`, la tasa supuesta queda incluida sin prueba.
4. **q1a: lo de más después de la última deuda tuya.** El spec no dice qué pasa con lo de más en el mes en que se paga la última deuda tuya, ni después. Hoy no se exige (`info_meses_con_lo_de_mas_cuando_ya_no_hay_tuyas`). Es una decisión de Wilmer, como anotó el autor.
5. **Q1 con compras a cuotas.** Si todas tus deudas son compras a cuotas al 0 % y «Faltan de anotar» cobra intereses, q1a exige que lo de más vaya a las cuotas. Va contra «las cuotas van de últimas», pero es lo que dice «nunca». El constructor tiene que saberlo.
6. **q2c y q2d: $10.** El spec dice: «el equivalente que se fije al construir y se anote aquí». Lo fijó el que escribió la prueba. El constructor usa $10. Si elige otro monto, avisa: no puede tocar el spec.
7. **t6e: «−» (U+2212).** Se exige ese signo porque es el del spec. Con «-» (guion) falla.
8. **t2c: solo en español y sin control.** No revisa que la nota se esconda con Tarjeta en la hoja de Deudas. Es poco riesgo.
9. **t3: lee los datos de `WEBP`, no la pantalla.** Si el constructor pone las imágenes de noche con claves nuevas, t3a y t3b fallan en falso. Que use `WEBP[jarX].night`.
10. **t1c necesita `shWhy`:** con una sola deuda, si no hay puerta, abre la hoja llamando `shWhy()`. Si la función cambia de nombre, falla en falso. Con 1ab6204 sí hay puerta.

## Fragilidad
- **Tiempos:**
  - Todo se espera con pausas fijas, de 250 a 1,200 ms. En la máquina de hoy, 27 casos tardan unos 2 minutos, y q1c corre mathcheck dos veces.
  - En una máquina lenta, la bajada suave de t6 (1,200 ms) y el aviso de q2 (250 ms antes de leer el toast) son lo primero que podría fallar sin culpa.
  - No vi tropiezos en 4 corridas completas, pero 4 corridas no lo prueban.
- **Puertos:** se eligen al azar entre 20000 y 60000 y se prueban antes de usarlos. Entre la prueba y el `bind` puede colarse otro proceso, aunque es poco probable; para eso se reintenta hasta 20 veces. El servidor de la copia de 1ab6204 en t3c no se cierra si hay una excepción. No hace daño: el hilo es daemon.
- **Reloj:**
  - Fijo, en `2026-10-06T10:00-06:00`. El contexto no fija la zona horaria (`timezone_id`), así que corre en la del contenedor (UTC). A las 10:00 de Costa Rica son las 16:00 UTC del mismo día, así que hoy no cambia nada.
  - Si alguien mueve el reloj a la noche, el día podría cambiar. Recomiendo `timezone_id='America/Costa_Rica'`. No lo cambié, porque las demás pruebas del repo tampoco lo fijan.
- t6 toca el botón por su texto en español («Ver de dónde sale»). En inglés no se prueba.

## Lista final de casos (27)
- **T1:**
  - t1a, t1b: hoja corta en ES y EN.
  - t1c: una sola deuda.
  - t1d: el diccionario.
  - t1e: empate arriba, sin «cobra más intereses» ni «la más pequeña».
  - t1f: control.
  - t1g: la hoja desde el paso 4.
- **T2:**
  - t2a, t2b: Armá tu plan en ES y EN.
  - t2c: hoja de Deudas.
- **T3:**
  - t3a: vidrio.
  - t3b: contorno.
  - t3c: control de la regla 8.
- **T6:**
  - t6a: alcanza.
  - t6b: no alcanza, con el consejo arriba y el EN.
  - t6c: control.
  - t6d: shUntil y sus claves.
  - t6e: «−».
  - t6f: control de que el número cuadra.
- **Q1:**
  - q1a: el motor, 320 corridas.
  - q1b: paso 4, hoja y Tu plan.
  - q1c: mathcheck pasa y atrapa el motor viejo.
- **Q2:**
  - q2a: ₡4,999.
  - q2b: borde de ₡5,000, control.
  - q2c: $9.99.
  - q2d: $10, control.
  - q2e: no se pierde.

## Lo que el constructor tiene que saber
- **Cómo correrlas:** las pruebas no se tocan para que pasen. Corren con `python ttxttest.py app` y van al repo como `pruebas/ttxttest.py`. Para t3c y q1c, la copia de 1ab6204 sale de git.
- **Textos de T1 y T2:** van con la negrita **dentro del diccionario** (`<strong>`), y `shWhy` ya no pone `<strong>`. `why_mine` va primero y entero en negrita. Se quita `why_ex` en ES y EN.
- **Tu plan con empate arriba:** no puede decir «cobra más intereses», «la más cara» ni «la más pequeña» si no es cierto. Hace falta un texto (punto 2 de arriba).
- **Q1:** se cambian `rank` y `simulate` de la app y `mathcheck.py` en el mismo commit. Los escenarios de mathcheck tienen que incluir deudas `onb:true`: q1c corre tu mathcheck contra 1ab6204 y espera que falle.
- **Q1 con compras a cuotas:** lo de más va a tus compras a cuotas antes que a «Faltan de anotar», aunque esta cobre intereses.
- **Error de dedo (Q2):** el umbral es ₡5,000 o más; en dólares, $10. Con menos, no se borra lo guardado (`onbGone`), así que una corrección después la puede traer de vuelta.
- **«Tu mes»:** las salidas llevan «−₡» con U+2212. «Te llega al mes» y el total van sin signo.
- **Tarrito de noche:** solo cambia la conversión, en `WEBP[jarE, jarL1–7, jarF].night`, con las mismas claves. El día queda idéntico byte a byte.
- **Tu plata cuando no alcanza:** `r_short_b` va dentro de la tarjeta cuyo rótulo dice «No alcanza por», antes de `#payOrder`.
- **Decide Wilmer:** el texto de «la más pequeña» con «Faltan de anotar» más pequeña (paso 4 y Tu plan) y adónde va lo de más cuando ya no queda ninguna deuda tuya. No se inventa texto visible sin anotarlo como regla que salió al construir.

---

# Segunda crítica (6 oct)

**No comprobado en: iPhone, Safari de iPhone, visor de claude.ai.** Corrido en Chromium 1194 y WebKit de escritorio (Playwright). Copia anterior de la prueba: `../critica-txt2/ttxttest.antes-critica2.py`. Mutantes y corridas en `../critica-txt2/`.

## Corridas (28 casos)
- **1ab6204** (`base/`, idéntica a `git show 1ab6204`): `corrida4-base-chromium.txt` y `corrida4-base-webkit.txt` dan lo mismo. **Fallan 22, todos por valor, ninguno por excepción. Pasan los 6 controles** (t1f, t3c, t6c, t6f, q2b, q2d). Antes de mis cambios repetí la corrida de la primera crítica: 21 fallan, mismos 6 controles.
- **Mutante** (`corrida4-mutante-chromium.txt`): pasan 23. Fallan t1e, t3a, t3b, t6d y q1c, por lo que ya estaba anotado. Los casos que toqué (t1h, t2c, t6a, t6b) pueden pasar.

## Lo que corregí
1. **T3: la referencia se movía con lo que se prueba (el hallazgo grande).** t3a y t3b comparaban cada nivel con el vacío **de la misma app**. Armé dos tarritos mal hechos:
   - **noche = día** (las imágenes de día puestas de noche): t3a **pasaba** (el vacío de día tiene 136,200 de vidrio claro, y todo cabía bajo 1,3 ×). Solo t3b lo atrapaba, de casualidad.
   - **todo oscurecido**, contorno incluido (lo que T3 dice que no): **pasaban t3a, t3b y t3c.**
   
   Ahora la referencia es el vacío de noche **de 1ab6204** (995 de vidrio claro; tinta 0,18 y crema 7,26 por renglón junto a la pared). T3 no lo cambia: no tiene monedas, y con el prototipo `noche2` queda idéntico.
   - t3a: además exige que el vacío nuevo siga ≤ 1,3 × 995 (`ok_vacio_sigue_de_noche`).
   - t3b: el tope de tinta sale del vacío de 1ab6204 (2,53) y se aplica a los 9; y un piso de crema junto a la pared, ≥ 0,75 × la del vacío de 1ab6204 (5,45; `ok_hay_crema_junto_a_la_pared`). Así «el contorno queda crema» se mide en positivo, no solo como «no hay tinta».
   - Resultado (`corrida4-t3-mutantes-y-prototipo.txt`): noche = día falla en t3a y t3b; todo oscurecido falla en t3b (t3a pasa con razón: no queda vidrio claro); el prototipo `noche2` pasa los tres (crema 7,97 a 24 por renglón).
2. **t1h (caso nuevo): `why_mine` con el camino elegido.** Con DOS, las dos formas empiezan por Tarjeta, así que un `why_mine` que siempre nombra la primera de avalancha (o de bola de nieve) pasaba t1a, t1b y t1g. t1h usa órdenes distintos: bola de nieve → Tienda, avalancha → Ahorro. Lo vi fallar con un mutante sembrado (`corrida4-mut-t1h.txt`: t1a pasa, t1h falla).
3. **t2c: control con Tarjeta.** Igual que en t2a y t2b, con Tarjeta la nota de cuotas no se ve. Lo vi fallar con la nota siempre visible (`corrida4-mut-t2c.txt`). Cierra el punto 8 de la primera crítica.
4. **t6a y t6b: la billetera cuenta solo si se ve.** Antes contaba cualquier `.card-art`, `img` o `svg` dentro de la tarjeta, aunque estuviera escondido. La prueba lee la pantalla; la regla es «Hoy sin la billetera».
5. **Zona horaria fija** (`timezone_id='America/Costa_Rica'`): cierra el riesgo de reloj de la primera crítica. Con 10:00 de Costa Rica no cambia ningún resultado (comprobado: misma corrida).

## Dos implementaciones equivocadas por grupo (además de la tabla de la primera crítica)
| Grupo | Implementación equivocada | ¿La atrapa? |
|---|---|---|
| T1 | `why_mine` nombra siempre la primera de un solo camino | **Antes no, ahora sí** (t1h) |
| T1 | why_mine al final, como hoy | Sí (t1a, t1b, t1h) |
| T2 | Nota de cuotas siempre visible en la hoja de Deudas | **Antes no, ahora sí** (t2c) |
| T2 | Texto nuevo sin negrita en EN | Sí (t2b) |
| T3 | Noche = día | **Antes solo t3b por casualidad; ahora t3a y t3b** |
| T3 | Oscurecer todo el frasco | **Antes no (pasaban los 3), ahora sí** (t3b) |
| T6 | Billetera escondida con CSS pero en el código | Pasa, y está bien: no se ve |
| T6 | «−» puesto con CSS `::before` | Falla (t6e lee el texto). Ver regla 8 del LEEME |
| Q1 | `rank` corregido solo en bola de nieve | Sí: q1a corre las dos formas |
| Q1 | El paso 4 usa otra función que `rank` para sugerir | Sí, en el escenario de q1b |
| Q2 | `>` en vez de `>=` (₡5,000 justo no vuelve) | Sí: q2b |
| Q2 | Umbral de 5,000 también en dólares | Sí: q2d |

## Lo que queda abierto (además de la lista de la primera crítica, que sigue igual)
1. **t3a con un frasco todo oscuro:** pasa, porque mide vidrio claro y no queda ninguno. Lo atrapa t3b. Así está bien: cada uno mide una frase de T3.
2. **El error de dedo solo se prueba desde la hoja de Deudas.** En 1ab6204, `onbBack()` se llama solo desde ahí. Si el constructor lo agrega en otro lado (Armá tu plan), ese camino queda sin prueba.
3. **plan_aval con tasa supuesta arriba** (punto 3 de la primera crítica): sigue sin caso. `topUnclear` cuenta la tasa supuesta. El spec habla solo de «empate arriba». Si el constructor usa `topUnclear` tal cual, con una deuda de tasa supuesta arriba Tu plan tampoco dirá «cobra más intereses». No es contrario al spec, pero no está escrito. Que lo anote como regla que salió al construir.
4. **Lo que dice Tu plan con empate arriba** (punto 2 de la primera crítica) sigue sin texto aprobado: hace falta texto nuevo en ES y EN.

## Fragilidad (revisada)
- **Tiempos:** pausas fijas, como dijo la primera crítica. En 4 corridas completas mías (2 Chromium, 2 WebKit) no hubo tropiezos. La corrida completa tarda unos 2–3 minutos; q1c corre mathcheck dos veces.
- **Puertos:** al azar entre 20000 y 60000; se prueban justo antes de usarlos y se reintenta. t3a, t3b y t3c ahora levantan cada uno un servidor para 1ab6204; se cierra con `shutdown()` (en t3a y t3b dentro de `finally`).
- **Reloj y zona:** fijos.
- **Referencia de 1ab6204:** t3a, t3b, t3c y q1c la sacan de git (`git show 1ab6204:app/index.html`) o de `REF=`. Sin ella, fallan con `ok_hay_referencia: false`: no pasan en falso.

## Lista final de casos (28)
- **T1:** t1a, t1b (hoja corta ES/EN), t1c (una deuda), t1d (diccionario), t1e (empate arriba), t1f (control), t1g (desde el paso 4), **t1h (why_mine con el camino elegido)**.
- **T2:** t2a, t2b (Armá tu plan ES/EN, con control), t2c (hoja de Deudas, **ahora con control**).
- **T3:** t3a (vidrio, **contra el vacío de 1ab6204**), t3b (contorno: sin tinta **y con crema**), t3c (control de la regla 8).
- **T6:** t6a, t6b, t6c (control), t6d, t6e, t6f (control).
- **Q1:** q1a, q1b, q1c.
- **Q2:** q2a, q2b (control), q2c, q2d (control), q2e.

## Lo que el constructor tiene que saber (además de lo de la primera crítica)
- **Tarrito:** no toques `WEBP.jarE` (el vacío). Es la referencia de t3a y t3b. Los niveles y el lleno tienen que quedar con contorno crema de verdad (r + g + b > 540) junto a la pared, no solo sin tinta.
- **`why_mine`** nombra la primera de **tu** plan con el camino guardado (`S.method`) en Deudas, y con el que está elegido en el paso 4.
- **«−» en «Tu mes»:** en el texto (U+2212), no en CSS.
- **La billetera de Hoy:** quitala; si queda escondida con CSS, la prueba pasa, pero es código muerto.
