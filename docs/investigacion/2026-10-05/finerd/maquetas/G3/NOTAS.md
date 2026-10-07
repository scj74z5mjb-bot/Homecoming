# Maqueta G3 · «F2 híbrido con el arte de F3», con el próximo pago en la banda

**De dónde sale (palabras de Wilmer, 7 oct):** «un f2 híbrido con el arte del f3 es algo que podemos también darle al cliente» y enseguida «digo, agente» (o sea, para que lo armara el agente). Por eso G3 trae los sobres de F2, aunque el resto de F2 se descartó.

Copia: `scratchpad/maq-G3/app/` (sale de `maq-F3/app`, la F3 igualada del 6 oct, que sale de v7.55). El `app/` del repo no se tocó. Sin git, sin publicar.
Parche contra v7.55 sin la línea `const WEBP=`: `index.html.patch` (comprobado: aplicado a la base da la copia exacta; `patch --dry-run` limpio).
**No comprobado en iPhone ni en Safari real.** El WebKit de Playwright (una captura de Hoy a 375 × 667) dibuja la banda y el velo bien, pero no es el iPhone: usa una letra de repuesto más ancha y las cajitas le quedan más altas.

Capturas: `capturas/` (390 × 844) y `capturas-se/` (375 × 667), día y noche, Hoy, Deudas y Tu plata; `capturas-banda/` (Hoy a 375 × 667 con la banda a la mitad y encogida); `capturas-extra/` (todo pagado, nombre largo, monto largo, inglés, sin nombre, reducir movimiento). Imágenes para mirar en el repo: `../imagenes/g3-hoy-390-dia.jpg` y `../imagenes/g3-hoy-375x667-dia.jpg`.

## Qué pidió Wilmer y qué se hizo
No va la frase grande de horas («Te faltan 1,935 horas…»). Lo que le gustó de F2 (sobres con números grandes, cambio entre lista y carrusel) y de F3 (el arte) queda tal cual.

## Qué cambió respecto de F3 (solo Hoy)
Orden de Hoy: título → **banda con el próximo pago** → **«Ya pagué»** → «Ver los 3 pagos del mes» → **las dos cajitas de E1** → «¿Te cayó plata extra?» → cuotas que terminan → tarjeta del nombre (solo si falta) → próximos pasos → consejo del pago → «¿Cómo funciona esta pantalla?».

1. **La banda lleva el próximo pago** en vez de las horas: «Tu próximo pago», ₡140,000 (56 px, como el monto de E3) y «Tarjeta BAC · Toca pagar el 5.». La banda es la ventana de F3 (sticky, 200 → 64 px al bajar, 160 en pantallas bajas). Ya no es un botón ni lleva «›»: la puerta a «deuda por deuda» está en la cajita de horas. Archivo `app/index.html`, `vToday()` (`bandIn`, `band`); `id="payCard"` pasó a la banda.
2. **«Ya pagué»** justo debajo de la banda, ancho completo, del color normal (`--cta`). Debajo, la puerta «Ver los 3 pagos del mes» (la que ya existía). Sale la tarjeta compacta del pago (`.f3-pay*`).
3. **Las dos cajitas de E1, tal cual** (`<section class="card mini">` con `id="hoursCard"` y `id="untilCard"`; CSS `.e1-duo` y `.mini` copiado de `maq-E1`): «Tu deuda, en horas de trabajo» (1,935 h · «Ver deuda por deuda») y «Hasta que te paguen» (₡41,292 · «Te quedan hasta el 24» · «Ver de dónde sale»). El rótulo es el del diccionario (`eb_hours`), no la versión corta «Tu deuda en horas». Una sola diferencia con E1: a `.e1-duo>.card` se le puso borde transparente, sin sombra y radio 20 en su propia regla, porque en E1 eso lo hacía una regla de todo `.card` que F3 no tiene. Con eso el recorrido de Hoy vuelve a señalar «Tu deuda, en horas de trabajo» en el primer paso.
4. **Salen:** la frase de horas (`hrsFrase`, `.hh`, `.hh-n`), la cajita de F1 (`f1mini`, `f1cajas`, `.f1-*`) y la tarjeta compacta del pago. Claves que salen del diccionario, en español y en inglés: `hrs_left`, `hrs_left_1` y `until_to` (solo la usaba la cajita de F1). **I18N: 868 y 868 → 865 y 865** (es = en). `f2_due_mo`, `f2_list` y `f2_one` se quedan: las usan los sobres de Deudas.
5. **Deudas y Tu plata: igual que F3 igualada.** Comparadas pixel a pixel (390 × 844 y 375 × 667, día y noche): las 8 capturas son idénticas a las de F3.

## Lo que decidí donde el pedido no decía (para que Wilmer lo vea)
- **Velo de la banda de Hoy.** Con el velo de F3 (medido en % de la banda) el rótulo, que es lo más alto del texto, quedaba sobre un velo de 23 a 55 %: el contraste calculado daba **2,1:1 de noche y 3,0:1 de día**. Lo pedido era ≥ 4,5:1, así que el velo de Hoy (`.g3-hoy`) se mide desde abajo en px: 80 % a 124 px del borde de abajo (donde empieza el rótulo) y 92 % a 94 px (casi donde empieza el monto). **Costo visible:** a 375 × 667 la banda mide 160 px y el texto ocupa unos 120, así que el arte se ve tenue (el sol casi no); a 390 × 844 se ve bastante más. La banda de Tu plata sigue con el velo de F3.
- **La línea «Tarjeta BAC · Toca pagar el 5.» se recoge al encogerse la banda** (a la mitad del encogimiento ya no está; queda rótulo y monto). Sin volverse transparente, para que el contraste no cambie. Con «reducir movimiento» la banda nace de 64 px y la línea no se ve (igual que pasaba con las horas en F3).
- **Nombre largo:** se corta con «…» y el día de pago se queda (probado con 55 letras a 375 y a 320).
- **Sin pagos pendientes:** la banda dice «Todo lo de este mes está pagado» (2 renglones de 24 px, no a 56) y la frase de siempre queda debajo; sin botón.
- **Tarjeta del nombre al final**, como en F3 (no arriba como F2): con ella arriba la banda bajaba unos 190 px y dejaba de estar arriba.
- **Recorrido:** el paso del botón cambia su `alt` de `.focus-card` a `#payCard` (solo cuando no hay pago pendiente). Probado: 4 pasos a 390 × 844 y a 375 × 667, todos señalan algo que existe y entra en pantalla.
- **Textos:** no hay ninguno nuevo. «Tarjeta BAC · Toca pagar el 5.» es el nombre, « · » y `focus_body`, como ya se arma en otras filas de la app (regla 7: el separador no es una frase).

## Sin bajar (rectángulo entero arriba de la barra de pestañas; Chromium, reloj fijo, datos de ejemplo)
`sinbajar-g3.py` (mismo criterio que `igualar/medir-igual.py`).

| Entero sin bajar | 390 × 844 | 375 × 667 |
|---|---|---|
| *Pestañas empiezan en (y)* | 764 | 587 |
| **Hoy** | | |
| Banda con el próximo pago | sí (162–362) | sí (113–273) |
| «Ya pagué» | sí (374–426) | sí (283–335) |
| «Ver los 3 pagos del mes» | sí (428–472) | sí (337–381) |
| Cajita «Tu deuda, en horas» | **sí** (484–718) | **no**: termina en 627, faltan 40 px |
| Cajita «Hasta que te paguen» | **sí** (484–718) | **no**: ídem |
| Rótulo, número y bajada de las dos cajitas | sí | sí (número 462–490, bajada hasta 531) |
| Puertas de las cajitas | sí | no (543–606) |
| «¿Te cayó plata extra?» | no (734–778; faltan 14 px) | no |
| **Deudas** | | |
| «Debés en total» | sí (180–305) | sí (184–309) |
| Sobre 1 entero | sí (321–535) | sí (321–535) |
| Saldo del sobre 1 | sí | sí |
| «Ya pagué» del sobre 1 | sí (468–519) | sí (467–519) |
| Puntitos y «1 de 3» | sí (547–567) | sí (547–567) |
| «Ver todas en lista» | sí (571–615) | no |
| «+ Agregar una deuda» | sí (627–673) | no |

A 320 × 568 (no se pidió, pero se midió): banda, «Ya pagué» y «Ver los 3 pagos» entran; las cajitas van en columna (regla de E1 a menos de 360 px) y no entran.
Lo que cambia contra F3: a 375 × 667 las dos cajitas de F3 terminaban en 557 y entraban; las de E1 miden 234 px y llevan puerta, y debajo del botón hay una puerta de 44 px. **Para que las cajitas entren enteras a 375 × 667 hacen falta 40 px.** Dos caminos, sin hacer: quitar la puerta «Ver los 3 pagos del mes» de ahí (44 px, justo alcanza; la lista del mes quedaría solo en otro lugar) o achicar las cajitas (ya no serían «tal cual E1»). Lo decide Wilmer.

## Contraste de la banda de Hoy (calculado con los tokens)
`contraste-g3.py`, que es el de F3 (`igualar/contraste-f3.py`) con la línea del pago agregada y las paradas del velo en px. Método: el color del texto (token) contra el velo (`--hero`, con la opacidad que el CSS da en ese lugar) puesto sobre el peor color del arte (tinta, índigo, papel, celeste, albaricoque, durazno), en el punto más débil del texto. 324 mediciones: 3 pantallas (390 × 844, 375 × 667, 320 × 568) × día y noche × español e inglés × 11 estados del encogimiento (0, 0,1 … 1).

| Mínimo | Día | Noche |
|---|---|---|
| Texto chico (rótulo y línea; piso 4,5) | **6,47** | **4,77** |
| Monto (texto grande; piso 3,0) | 6,50 | 4,80 |
| En reposo (sin encoger) | ≥ 6,27 en todos | |

Mediciones que no cumplen: ninguna. El peor es de noche, en inglés, a 375 × 667, con la banda a la mitad (rótulo 4,77): margen de 0,27. Es el peor caso teórico (papel puro debajo); el arte de noche no tiene ese color ahí. Lo que no mide: el botón «Ya pagué» y las cajitas (tokens de siempre, no se tocaron).

## Pruebas
- `verificar-maq.py G3`: WEBP igual, 0 tokens cambiados (los 13 «nuevos» son las medidas locales de la banda, ningún color, los mismos de F3), sin `(?<`, I18N 865 / 865, `sw.js` y demás archivos iguales.
- `medir-carrusel.py` (copia apuntada a G3): 18 casos (320/360/390 × día/noche × Hoy/Deudas/Tu plata), 0 fallas, sin errores de consola, el segundo sobre asoma 26/33/38 px. **Falla cuando tiene que fallar:** con `--romper` 18 de 18; con `--romper-carrusel` 6 de 18.
- `pruebas/invariantes.py` del repo, contra la copia: los 8 invariantes, deshacer, confirmación, recorrido y paridad de idioma, todo en verdadero y `errors: []`.
- Casos extra de Hoy (`extras-g3.py`, 390, 375, 360 y 320): pagar de verdad (el siguiente pago pasa a la banda), todo pagado (3 pagos), nombre de 53 letras, monto de ₡1,250,000 (la banda achica la letra sola), inglés, sin nombre (tarjeta del nombre), reducir movimiento. Sin desborde horizontal y sin errores de consola en todos.
- **No corrí** las otras pruebas del repo (`hoytest`, `v725test`, `v727test`, `v729test`, `v734test`, `achtest`…): se rompen por lo mismo que ya decían E1 y F3 (`#hoursCard .runway`, la puerta de la cajita, el orden de Hoy).
- Los guiones de trabajo (`g3edit.py`, `contraste-g3.py`, `sinbajar-g3.py`, `extras-g3.py`, `recorrido-g3.py`, `banda.py`, `medir-carrusel-g3.py`) están en `scratchpad/g3work/`, no en el repo.

## Reglas de las maquetas (E-brief)
Valores de `:root` sin cambiar y ningún color nuevo (solo `--hero`, `--text`, `--cta` y los de E1); logo y barra de 4 pestañas sin tocar; sin arte nuevo ni dibujado con código (la ventana y la mesa son el arte existente, provisional); ningún texto nuevo; sin `(?<`; sin desborde a 320, 360 y 390, día y noche; sin errores de consola; la matemática no se tocó (solo `vToday()` y CSS).
