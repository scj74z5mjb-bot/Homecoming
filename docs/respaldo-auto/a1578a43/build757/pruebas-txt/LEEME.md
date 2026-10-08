# ttxttest.py · pruebas del grupo «textos y matemática» (spec 6l T y 6l Q, decidido 5–6 oct)

Escritas desde el spec y las maquetas 01, 13 y 14, por un agente que no construye. Para el que construye: estas pruebas no se tocan para que pasen; si una pide algo que no calza con lo aprobado, se avisa.

**No comprobado en: iPhone, Safari de iPhone, visor de claude.ai.** Corrido en Chromium 1194 y WebKit de escritorio (Playwright), 390 px.

## Cómo se corre

```
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
python ttxttest.py ruta/a/app            # o APP=ruta; sin nada: ../app
SOLO=t6 python ttxttest.py ruta/a/app    # un caso o un prefijo (SOLO=t1a,q2)
MOTOR=webkit python ttxttest.py ruta/a/app
```
- Un JSON por caso; las claves `ok_*` tienen que ser verdaderas, `info_*` solo informan, `errores` (consola) vacío. `assert` al final.
- Reloj fijo: 6 oct 2026, 10:00 (Costa Rica), con `timezone_id='America/Costa_Rica'` (2.ª crítica). Puertos al azar entre 20000 y 60000.
- `t3a` y `t3b` también necesitan la app de 1ab6204 (la referencia del vacío), como t3c.
- `t3c` necesita la app de 1ab6204: `REF=carpeta`, o la saca de git (`git show 1ab6204:app/index.html`).
- `q1c` busca `../pruebas/mathcheck.py` junto a la carpeta de la app, y lo corre.
- Va en el repo como `pruebas/ttxttest.py` (con `APP` por defecto en `../app`). No depende de otro archivo de pruebas.

## Corridas guardadas
- **Después de la segunda crítica (28 casos):** `corrida4-base-chromium.txt` y `corrida4-base-webkit.txt`: iguales, **22 fallan por valor, 0 por excepción, pasan los 6 controles**. `corrida4-mutante-chromium.txt`: pasan 23; fallan t1e, t3a, t3b, t6d y q1c, por lo mismo de antes. `corrida4-t3-mutantes-y-prototipo.txt`: t3 contra dos tarritos mal hechos (noche = día; todo oscurecido, contorno incluido) y contra el prototipo `noche2`. `corrida4-mut-t1h.txt` y `corrida4-mut-t2c.txt`: los casos nuevos fallan con un error sembrado. Ver `CRITICA.md`, «Segunda crítica».
- **Después de la crítica (27 casos):** `corrida2-1ab6204-chromium.txt` y `corrida2-1ab6204-webkit.txt`: iguales, 21 fallan por valor, 0 por excepción, pasan los 6 controles. `corrida2-mutante-chromium.txt`: pasan 22; fallan t1e (el mutante dice «Primero Ahorro, la más pequeña», falso), t3a, t3b, t6d y q1c (sin `pruebas/`). Ver `CRITICA.md`.
- `corrida-1ab6204-chromium.txt` y `corrida-1ab6204-webkit.txt`: iguales. **19 fallan por valor, 0 por excepción; pasan los 6 controles** (t1f, t3c, t6c, t6f, q2b, q2d).
- `corrida-mutante-chromium.txt`: una copia de 1ab6204 con un arreglo rápido mío (`mutante/app`; no es para construir), para ver que las pruebas **pueden pasar**. Pasan 21. Fallan t3a y t3b (no cambié imágenes), t6d (no quité claves) y q1c (la copia no trae `pruebas/`).
- `corrida-t3-prototipo-noche2.txt`: t3a, t3b y t3c pasan con el prototipo del tarrito (`wilmer-5oct/tarrito/app-despues`, la conversión `noche2.py`).
- t3c también lo vi fallar: con la imagen de noche del 24 % cambiada por la del lleno, difieren 3,329 píxeles de forma.

## Caso → cita del spec → por qué falla con 1ab6204 → qué espera

| Caso | Spec | Falla con 1ab6204 porque | Espera |
|---|---|---|---|
| t1a | T1 opción A; textos de la tabla de `para-wilmer.md`; maqueta 01 | La hoja trae why_ex, la regla de la semana y «Con tus deudas, empieza por…»: 74 palabras | Hoja de Deudas (`data-action=method-info`): los párrafos visibles son, en orden, «Tu plan empieza por Tarjeta.», «Primero la que cobra más intereses: casi siempre pagás menos.» y «Primero la más pequeña: la ves en cero antes.». Negritas (`strong`/`b`): la primera línea entera y los dos rótulos. Sin «₡90,000» ni «semana de trabajo». Título + párrafos + botón ≤ 30 palabras |
| t1b | ídem, EN | ídem (76 palabras) | «Your plan starts with Tarjeta.», «Highest interest first: you usually pay less.», «Smallest first: you see it at zero sooner.» |
| t1c | T1: «Sin `why_mine` (una sola deuda viva) la hoja queda con las dos líneas» | Con una deuda salen 3 párrafos (why_ex y la regla) | Exactamente los dos párrafos A y B. Si con una deuda no hay puerta, la prueba abre la hoja con `shWhy()` (solo para preparar) |
| t1d | T1: «En las dos se quita `why_ex`», «La negrita va dentro del diccionario» | why_ex existe; why_aval_a/why_snow_a no existen | `I18N.es/en.why_ex` sin definir; `why_aval_a`, `why_snow_a` con `<strong>` adentro y el texto aprobado; `why_mine` = «Tu plan empieza por {name}.» / «Your plan starts with {name}.» (sin etiquetas) |
| t1e | T1: «`plan_aval` se coordina con 11b (`topUnclear`): no dice “la que cobra más intereses” cuando hay empate arriba» | Con empate en 30 % y órdenes distintos dice «Primero Ahorro, la más cara (30% al año): la que cobra más intereses…» | `#planOrder` sin «cobra más intereses» ni «la más cara», sin «la más pequeña» (Ahorro no lo es; agregado por la crítica: caer en `plan_snow` dice algo falso), y nombra la primera (Ahorro) |
| t1g | (crítica) T1 A desde el paso 4: la hoja es la misma | Trae why_ex, la regla y why_mine al final | Desde `.wiz [data-action=method-info]` con DOS: exactamente las tres líneas, why_mine con Tarjeta |
| t1h | (2.ª crítica) T1: `why_mine` «Tu plan empieza por {name}», el resultado del plan | Con 1ab6204 why_mine va al final y dice «Con tus deudas, empieza por…» | Ahorro y Banco al 30 %, Tienda ₡50,000 al 10 %: en bola de nieve el primer párrafo es «Tu plan empieza por Tienda.»; en avalancha, «…por Ahorro.» (la primera de `rank` con `S.method`) |
| t1f | control | — (pasa) | Sin empate (36 % y 12 %) sigue diciendo «cobra más intereses» |
| t2a | T2: `wz_cuo_note` «**Anotala acá solo si no viene en el pago de tu tarjeta.**»; `wz_type_cuo_h` de 14 palabras sin «tasa cero, minicuotas, Credix» | Trae los textos de antes, sin negrita | Armá tu plan, paso 1, «Compra a cuotas»: `#wTypeH` = «Pagás lo mismo cada mes hasta que se acaba. Si cobra intereses, es Préstamo.»; `#wCuoNote` = la nota, entera en negrita (peso ≥ 600). Control adentro: con Tarjeta, la nota se esconde |
| t2b | ídem, EN | ídem | «You pay the same each month until it ends. If it charges interest, it's a Loan.» y «Record it here only if it's not part of your card payment.» |
| t2c | ídem, en la hoja de Deudas | ídem | En «+ Agregar una deuda» con «Compra a cuotas», las mismas dos líneas (busca entre las `.hint`/`p` visibles por texto). Control (2.ª crítica): con Tarjeta la nota no se ve |
| t3a | T3: «el vidrio claro de noche mide ≤ 1,3 × el del vacío. Con lo actual falla en 8 de 8» | Vacío 995; niveles 2,077 a 5,252 | En `WEBP[jarL1–7 y jarF].night`, píxeles con b > r + 10 y r + g + b > 500 ≤ 1,3 × los de `jarE.night` **de 1ab6204** (995; 2.ª crítica: antes era el vacío de la app probada, y una noche igual al día pasaba). Además el vacío nuevo ≤ 1,3 × 995 |
| t3b | T3: «El contorno del vidrio queda crema en todo el frasco» | jarL3, L5, L6 y L7 con 2,75 a 4,8 píxeles de tinta por renglón junto a la pared | En cada renglón, del 35 % al 85 % del alto, los 12 px de adentro desde el borde opaco de cada lado: tinta (r + g + b < 180) por renglón ≤ 3 × la del vacío **de 1ab6204** + 2 (tope 2,53), en los 9 incluido el vacío; y crema (r + g + b > 540, b ≤ r + 10) por renglón ≥ 0,75 × la del vacío de 1ab6204 (piso 5,45; 2.ª crítica: un frasco oscurecido entero pasaba) |
| t3c | T3: «Es solo conversión de color (`noche2`), sin imágenes nuevas»; regla 8 | — (control; pasa) | Día idéntico byte a byte a 1ab6204; noche del mismo tamaño y con la misma forma (opacos que cambian ≤ 0,5 %) |
| t6a | T6 A: «Hoy queda con el número, sin la billetera. “Ver de dónde sale ›” lleva a Tu plata y baja a “Tu mes” (`#payOrder`), con el título a la vista» | La tarjeta tiene la billetera; el botón abre el recibo (hoja) y se queda en Hoy | La tarjeta de Hoy con rótulo «Hasta que te paguen» (buscada por texto) sin `.card-art`, `img` ni `svg` (salvo `.chev`) **visibles** (2.ª crítica), con «Te quedan ₡…». Tocar «Ver de dónde sale» (por texto): ninguna hoja abierta; pestaña `savings` activa (`.tabs .on` o `aria-current`); el `.eyebrow` de `#payOrder` dice «Tu mes», queda bajo el `header` y en el tercio de arriba de la pantalla (390 × 700) |
| t6b | T6 A + «Cuando no alcanza, el consejo corto (`r_short_b`) va arriba en Tu plata. En EN dice “what you add on top”, no “extra”»; maqueta 14 | Ídem t6a; además `r_short_b` tiene el texto largo y va en el recibo | Con lo básico en ₡950,000: lo de t6a, y en la tarjeta de Tu plata cuyo rótulo es «No alcanza por» (antes de `#payOrder`) el texto «Podés bajar el ahorro o lo de más, o revisar lo básico. Si ni así alcanza, hablá con quien te prestó antes de atrasarte.»; `I18N.en.r_short_b` = el de la tabla, sin «extra» |
| t6c | control | — (pasa) | Cuando alcanza, Tu plata no muestra ese consejo |
| t6d | T6: «Se quitan `shUntil()` y sus claves» | `shUntil` existe y sus 11 claves también | `typeof shUntil==='undefined'`. (Crítica: una clave reusada en lo nuevo, entre comillas fuera de shUntil, se acepta.) Sin `r_h_left, r_lead, r_ess, brk_debts, brk_fund, r_yearly, r_left, brk_short, r_day, r_honest, r_honest_short` en ES ni EN (las que en 1ab6204 solo usa shUntil). `r_short_b` sigue |
| t6e | T6: «“Tu mes” lleva “−” en las salidas»; maqueta 13 | Las salidas van sin signo | En `#payOrder`, filas `.row-btn` y `.mn-tot`: «Te llega al mes» y el total empiezan con «₡»; Lo básico, Tus deudas, Ahorro y Gastos del año con «−₡» (U+2212) |
| t6f | control (6l R) | — (pasa) | El número de Hoy = el total de «Tu mes» |
| q1a | 6l Q decidido (1): «lo de más nunca va a “Faltan de anotar”: va a tus deudas, y “Faltan de anotar” solo recibe su pago proporcional (cambia `rank`/`simulate`…)» | En 320 corridas (160 escenarios × 2 caminos): rank la pone primera 203 veces y le llega lo de más antes de tiempo en 261 | Con deudas `onb:true` y `onb:false`: `rank()` nunca la pone primera; si una deuda tuya sigue con saldo después del mes 1, en el mes 1 `alloc` ≤ su pago; en `opts.hits` no aparece antes del mes en que la última deuda tuya queda en cero |
| q1b | ídem + «El paso 4 no la ofrece ni la sugiere como primera» | El paso 4 dice «Te sugiero empezar por Faltan de anotar»; Tu plan, «Primero Faltan de anotar» | Bienvenida ₡100,000 y Tarjeta ₡80,000 al 10 % en Armá tu plan (Faltan queda en ₡20,000 al 20 %: la más pequeña y la más cara). (Crítica: el spec dice «no la ofrece ni la sugiere como primera», no «no la nombra».) Si hay paso 4 («CÓMO PAGAR»): Tarjeta va antes que «Faltan de anotar» y ningún botón la nombra; la hoja «¿Cuál me conviene?» del paso 4 no empieza por ella. Si no hay paso 4, pasa. Al terminar, `#planOrder` empieza por Tarjeta con los dos caminos. Informa (`info_*`) si dice «la más pequeña» de Tarjeta: es falso y espera texto de Wilmer |
| q1c | ídem: «y `mathcheck.py` en el mismo commit» | La `rank` de mathcheck no menciona `onb` (la corrida sí pasa) | (Crítica.) `mathcheck.py` habla de `onb`, sale con 0 contra la app nueva **y sale distinto de 0 contra el motor de 1ab6204** (se copia a una carpeta aparte con la app vieja). Que su `rank` diga `onb` solo se informa. Demostración: `demo-q1c/pruebas/mathcheck.py` pasa con el mutante y atrapa 1ab6204 |
| q2a | 6l Q decidido (2): «solo si falta ₡5,000 o más; con menos, no vuelve y no sale aviso» | Faltan ₡4,999 → vuelve con aviso | Bienvenida 100,000 → Tarjeta 300,000 → corregir a 95,001: solo Tarjeta y ningún aviso |
| q2b | ídem, el borde | — (control del borde; pasa) | A 95,000: vuelve con ₡5,000, pago 1,000, aviso «Volvió «Faltan de anotar»: ₡5,000.» |
| q2e | (crítica) ídem: con menos no vuelve, pero no se pierde | Vuelve con ₡4,999 en la primera corrección | 95,001 (no vuelve, sin aviso) y después 94,000: vuelve con ₡6,000, pago 1,200 y el aviso |
| q2c | ídem, «en dólares, el equivalente» | Faltan $9.99 → vuelve | Con `cur:'$'` (bienvenida $1,000 escrita a mano), Tarjeta $3,000 → corregir a 990.01: no vuelve, sin aviso |
| q2d | ídem | — (control; pasa) | A 990: vuelve con $10 y el aviso con «$10» |

## Reglas que salieron al escribir las pruebas (las anoto; el spec no lo dice exacto)
1. **Umbral en dólares: $10** (₡5,000 ÷ unos ₡500 por dólar). El spec dice «el equivalente que se fije al construir y se anote aquí»; el encargo me pidió fijarlo. Otras monedas: sin prueba.
2. **«Nunca» en Q (1):** la prueba exige que lo de más no le llegue a «Faltan de anotar» mientras haya una deuda tuya con saldo. Las dos cosas que el spec no dice quedan sin exigir:
   - qué pasa con lo que sobra el mes en que la última deuda tuya queda en cero;
   - adónde va lo de más cuando ya no queda ninguna tuya.

   Si va a «Faltan de anotar» o se queda sin usar, lo decide Wilmer. `q1a` lo informa en `info_meses_con_lo_de_mas_cuando_ya_no_hay_tuyas`.
3. **Las claves de shUntil:** tomé «sus claves» como las 11 que en 1ab6204 solo usa `shUntil`. `r_h_short` (la usa Hoy), `brk_income` (Tu mes), `r_change` (otros «Cambiar») y `r_short_b` (pasa a Tu plata) se quedan.
4. **«Arriba en Tu plata»:** es la tarjeta del número, la que dice «No alcanza por», como en la maqueta 14. No es la primera tarjeta de la pantalla: hoy esa es «¿Te cayó plata extra?».
5. **«Baja a Tu mes con el título a la vista»:** el título queda bajo el encabezado y en el tercio de arriba, en una pantalla de 390 × 700.
6. **why_mine:** en negrita entera, con el texto de la tabla («Tu plan empieza por {name}.»). Va primera, como en la maqueta 01. El ejemplo cuenta 29 palabras con un nombre de dos palabras; la prueba usa «Tarjeta», de una.
7. **Contorno del tarrito (t3b):** el tope (3 × el vacío + 2 píxeles de tinta por renglón) lo calibré contra el prototipo `noche2.py`, que da 0 a 1,69. Deja pasar el trazo de una moneda pegada a la pared. Si el que construye usa otra conversión, puede quedar cerca del tope en el lleno.

8. **(2.ª crítica) El «−» de «Tu mes» va en el texto**, no en CSS (`::before`): la prueba lee `innerText`, que no trae lo de CSS, y el lector de pantalla tampoco lo leería siempre.
9. **(2.ª crítica) Referencia del tarrito:** el vacío de noche (`jarE.night`) de 1ab6204 no cambia con T3 (no tiene monedas; con `noche2` queda idéntico). Si el constructor lo cambia, t3a lo acepta solo si sigue con ≤ 1,3 × 995 de vidrio claro.

## Lo que no cubren
- T4 y T5: candado, Ajustes y recorrido, con lo táctil (`has_touch`/`is_mobile`). Son del otro grupo (`pruebas-ui`).
- T6, puntos pendientes: Atrás a la tarjeta, el paso 3 del recorrido y los atajos de ahorro y pago. El spec los deja abiertos.
- T1 con el paso 4 de Armá tu plan: el paso 4 abre la misma hoja (`method-info`), pero la prueba la abre solo desde Deudas.
- Paridad de idioma completa: la cubren `invariantes.py` y las demás.
