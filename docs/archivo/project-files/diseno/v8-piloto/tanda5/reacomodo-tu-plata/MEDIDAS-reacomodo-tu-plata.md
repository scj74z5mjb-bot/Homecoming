# MEDIDAS · reacomodo de «Tu plata» y del presupuesto por grupo (tanda 5)

Capa sobre la v8 real (`wv8/app`, sin tocarla): `reac.css` + `reac.js`. `data-reac="una-cuenta"` (ordenada) o `data-reac="mes-en-barra"` (arriesgada) en `<html>`. Puertos 8141 (v8) y 8142 (7.114).
Scripts: `medir.js` (sale con 1 si algo falla), `toques.js`, `medidas.js`, `armar.js` (capturas y cuadros), `todo.sh` (sirve y corre medir + armar), `contraste-tp.py`, `colores.py`.
Cada número de abajo sale de esos scripts (`datos/*.log`, `datos/*.json`).

## Qué se quita y qué se mueve (las dos propuestas)

| Qué | Hoy (v8) | En la propuesta | Cómo llega la persona ahora |
|---|---|---|---|
| Bloque «Lo básico hasta tu día de pago» (`#bgCard`): rótulo, ₡X grande, «te quedan de ₡Y», barra | bloque propio entre el vidrio y «Tu mes». El bloque no abre nada al tocarlo (no tiene acción); sus filas sí | sale como bloque. La barra (clon de `.bar.bg-big`) y la frase pasan a la fila «Lo básico» de «Tu mes», en un renglón propio, solo cuando X ≠ Y: «Te quedan ₡663,000 de ₡800,000» (`bg_left_of`, frase entera de la app). Pasado: «−₡X te pasaste de ₡Y» (`bg_over_of`, como `shBgGroup`). Con X = Y la fila queda como hoy: ni barra ni frase | se ve en la fila, sin tocar |
| «Lo que anotaste ₡X ›» (`#bgAll`) | fila dentro de `#bgCard`, 1 toque | hoja «Lo básico»: sin PRO, la de la app (`shEss`) con el rótulo «Lo básico hasta tu día de pago» y la fila debajo de su frase; con PRO, en la hoja de grupos | 2 toques (fila «Lo básico» → fila) |
| Con PRO: frase «Lo que te queda en cada grupo…», 5 cajitas de grupo, «Lo básico al mes · Cambiar montos, colores y emojis», «Otros, hasta tu día de pago» | dentro de `#bgCard`, en Tu plata | hoja «Lo básico hasta tu día de pago», armada **clonando los nodos ya pintados de `#bgCard` y pasando el toque al original escondido** (la app pinta los grupos solo dentro de Tu plata). Grupos como filas: punto y nombre, lo que le queda en grande (20/700), su barrita, flecha | 2 toques (fila «Lo básico» → grupo) |
| Fila «Lo que te queda ₡41,292» (`#mnTot`) con raya gruesa | última fila de «Tu mes» (no se toca: es un `div`) | sale; el número sigue en la franja. La nota del ✓ se queda (a 16 px de la última fila) | franja |
| Bloque «Gastos del año» (`#yearlyCard`): rótulo, «Los que llegan una vez al año», cajita «Apartá al mes ₡28,708 · y ninguno te agarra desprevenido», «Ver los 3 gastos del año ›», «+ Agregar un gasto del año» | bloque propio | sale de Tu plata. La fila «Gastos del año −₡28,708 ›» abre la pantalla «Gastos del año» (`shYrList`), que ahora lleva arriba la frase y la cajita (clon) y al final «+ Agregar un gasto del año» (clon que toca el botón original escondido). «Ver los 3 gastos del año» sobra: la fila hace lo mismo | lista: 1 toque (igual); agregar: 2 (antes 1) |
| Sin gastos del año | bloque con «Marchamo, Riteve…» y «+ Agregar» | **el bloque se queda**: sin gastos no hay fila en «Tu mes» y es la única entrada para el primero | igual que hoy |
| Fila del PRO | «PRO · Presupuesto por grupo ›» / «Presupuesto PRO · Activo ›» | igual, al final | igual |
| Barra del mes (solo «El mes en una barra») | — | nueva, arriba de las filas de «Tu mes»; dibujo de interfaz, sin texto; cada fila lleva el punto de su color | se toca un segmento = su fila |
| Con PRO, la barra por grupo (solo «El mes en una barra») | — | arriba en la hoja de «Lo básico»: el segmento «Lo básico» abierto, ancho de cada grupo = su monto al mes (`g.a`), color de cada grupo; un grupo pasado lleva el aro y las rayas de `.bg-b.over` | se toca = su fila |

Qué abre hoy cada cosa (leído en el código y con clics):
- Fila «Lo básico» de «Tu mes»: sin PRO abre la hoja «Lo básico» (`shEss`: frase, campo «Lo básico al mes», Guardar, «Presupuesto por grupo ›»). Con PRO listo (`pfReady()`) llama `bgGo()`: no abre hoja, baja hasta `#bgCard` dentro de Tu plata. En la propuesta, con PRO abre la hoja de grupos; también la abren «Lo básico» desde Hoy, `bg-go` y la fila «Otros y lo que te pasaste» (`data-scroll="bgCard"`), que hoy bajaban a `#bgCard`.
- Fila «Gastos del año»: hoy solo baja al bloque (`data-scroll="yearlyCard"`). «Ver los 3 gastos del año» abre `shYrList` (pantalla, sin «+ Agregar»).

## Toques (440, día; clics reales; «misma hoja» = mismo título de hoja o misma pestaña) · `toques.js`: 35 de 35 llegan a lo mismo

| Función | v8 hoy | Las dos propuestas | Barra (arriesgada) |
|---|---|---|---|
| Por día · Hasta tu día de pago · Te llega al mes | 1 | 1 | — |
| Lo básico (hoja, sin PRO) | 1 | 1 | 1 |
| Lo que anotaste (sin PRO / con PRO) | 1 / 1 | 2 / 2 | — |
| Tus deudas («Pagos de este mes») | 1 | 1 | 1 |
| Ahorro de emergencia (pestaña Progreso) | 1 | 1 | 1 |
| Gastos del año (la lista) | 1 («Ver los 3») | 1 (la fila) | 1 |
| Un gasto del año (Marchamo) | 2 | 2 | — |
| + Agregar un gasto del año | 1 | **2** | — |
| Grupo Comida (PRO) | 1 | **2** | 2 |
| Cambiar montos, colores y emojis (PRO) | 1 | **2** | — |
| Presupuesto por grupo / PRO · Activo | 1 | 1 | — |

Regla «de ₡X» en la hoja de grupos (`toques.js`): 10 de 10 (Casa, Pasajes y Familia sin gastos: sin «de»; Comida con gastos: «de ₡200,000»; Gustitos pasado: «te pasaste», como la app).

## Cifras repetidas (en la pantalla Tu plata, 440, día) · `medidas.js`

| Monto | sin PRO: v8 → propuestas | con PRO: v8 → propuestas | con PRO y gastos: v8 → propuestas |
|---|---|---|---|
| ₡41,292 (lo que te queda) | 2 → 1 | 2 → 1 | 2 → 1 |
| ₡800,000 (lo básico) | 3 → 1 | 4 → 1 | 3 → 2 (la fila y «de ₡800,000» en su frase) |
| ₡28,708 (gastos del año al mes) | 2 → 1 | 2 → 1 | 2 → 1 |
| montos de los grupos (₡320,000, ₡200,000, ₡120,000, ₡80,000) | — | 2 cada uno (₡80,000: 4) → 0 (viven en la hoja) | 1–2 → 0 |
| ₡1,450,000 · ₡520,000 · ₡60,000 · ₡1,300 | 1 → 1 | 1 → 1 | 1 → 1 |

Las dos propuestas dan las mismas cuentas (la barra no tiene texto).

## Largo (bloques con fondo y alto total de la página) · `medidas.js`

| Estado | Ancho | v8 hoy | Una sola cuenta | El mes en una barra |
|---|---|---|---|---|
| sin PRO | 440 | 5 · 1590 px | 3 · 1100 px | 3 · 1145 px |
| sin PRO | 320 | 5 · 1599 px | 3 · 1105 px | 3 · 1150 px |
| con PRO | 440 | 5 · 2162 px | 3 · 1100 px | 3 · 1145 px |
| con PRO | 320 | 5 · 2200 px | 3 · 1105 px | 3 · 1150 px |
| con PRO y gastos | 440 | 5 · 2227 px | 3 · 1158 px | 3 · 1203 px |
| con PRO y gastos | 320 | 5 · 2265 px | 3 · 1163 px | 3 · 1232 px |

Bloques hoy: vidrio + `#bgCard` + «Tu mes» + «Gastos del año» + fila del PRO. Después: vidrio + «Tu mes» + fila del PRO. Con PRO, Tu plata mide lo mismo que sin PRO (salvo la frase de la fila cuando hay gastos).

## «El mes en una barra»: colores (solo tokens que ya existen) · `colores.py` y `contraste-tp.py`

| Segmento | Token | Por qué | Contra el bloque día / noche |
|---|---|---|---|
| Lo básico | `--accent` | es el color de la barra de lo básico que ya pinta la app (`.bar.bg-big i`) | 6,94 / 8,08 |
| Tus deudas | `--ring-2` | de la familia del anillo de Deudas (SISTEMA: «solo como barrita, ficha, punto o segmento»); cálido, lejos del azul | 4,26 / 5,22 |
| Ahorro de emergencia | `--green` | SISTEMA: verde = lo que mejora, marcas del ahorro | 6,94 / 8,36 |
| Gastos del año | `--g-dorado` | color de grupo del PRO; dorado lejos del verde | 3,78 / 3,84 |
| Otros y lo que te pasaste (solo si existe la fila) | `--g-rosado` | color de grupo | 3,53 / 4,07 |
| Lo que te queda | `--apricot` | lo pide el encargo | **1,71 (día, no pasa 3:1)** / 7,49 |

Vecinos (sin contar el hueco de 2 px, que es del color del bloque): básico|deudas 1,63/1,55; deudas|ahorro 1,63/1,60; ahorro|año 1,83/2,18; año|otros 1,07/1,06; otros|queda 2,06/1,84. Ningún par de vecinos llega a 3:1 (todos son ≥ 3:1 contra el bloque, así que cualquier par de colores oscuros queda entre 1 y 2,3); lo que los separa es el hueco de 2 px del color del bloque y el tono distinto. Probé un aro de 1,5 px de `--on-apricot` en el segmento albaricoque de día (no lo medí con `contraste-tp.py`): con «lo que te queda» chico se veía como una «D» con borde; lo quité.
Medidas: alto 12, hueco 2, mínimo 6 px (flex con `min-width:6px`: si un monto es muy chico se pinta de 6 y los demás ceden, p. ej. a 320 Gastos del año se pinta de 6,0 px y Lo que te queda de 7,0; a 440, 7,0 y 10,0 (`zoom.js`)), extremos en píldora (999, el radio de las barras). Con la cuenta negativa no hay segmento albaricoque y la barra se llena con lo que sale (el ancho completo ya no es «Te llega al mes»: es lo que sale); sin color de alarma: la franja ya dice «No alcanza por». Con 0 no hay segmento albaricoque.
Movimiento: al entrar a la pestaña, `clip-path` de izquierda a derecha, 600 ms, una sola vez (un `render()` más en la misma pestaña no la repite); con «reducir movimiento», sin animación. Cuadros en `cuadros/`.
Zona de toque: 44 de alto siempre; de ancho, cada zona contiene el centro de su segmento y las chicas le quitan a las grandes. Con segmentos de 6 a 15 px juntos no cabe 44 de ancho: ver prueba de toques.

## medir.js · resultados (9 anchos × día y noche × 11 estados × 2 propuestas = 396 casos) · `datos/medir-resumen.log`

Corre por tandas (`medir.sh`: un ancho por tanda, una sola página a la vez; `datos/tandas/medir-<ancho>.json`) y `node medir.js --resumen` junta y corre el contraste. Salida: **1** (falla).
Estados: base · gastos (sin PRO, ₡45,000 en Comida con `proAdd`) · pro · pro-gastos (Comida ₡45,000 y Gustitos ₡92,000, que se pasa) · sin-anual · cero · negativo · sin-ahorro · sin-deudas (las tres deudas quitadas con «Quitar» y su confirmación) · largo (salario ₡11,162,200 y un gasto del año de nombre largo) · pro-largo (además, grupos «Pasajes, gasolina y parqueo» y «Familia, salud y medicinas»).

| Regla | Total | Una sola cuenta | El mes en una barra |
|---|---|---|---|
| Nada fuera de pantalla ni cortado | 396 de 396 | 198 de 198 | 198 de 198 |
| Todo con su espacio (8 px; `espacio-lib.js` sobre «Tu mes»; permitido exacto: dos segmentos de la barra a 2 px) | 396 de 396 | 198 de 198 | 198 de 198 |
| Toques de 44 × 44 | **252 de 396** | 198 de 198 | **54 de 198** |
| No se pierde nada (contra la v8 de hoy, mismo estado; lista exacta en `medir.js`, `PERMITIDOS_SALEN`) | 396 de 396 | 198 de 198 | 198 de 198 |
| Lo que sale llega a su destino (clic real a la hoja o pantalla y búsqueda del texto; 440 y 320, día) | 156 de 156 | | |
| Consola sin errores | 396 de 396 | | |
| Contraste del texto (peor píxel, `contraste-tp.py`) | 396 de 396 | 198 de 198 | 198 de 198 |
| Contraste de segmentos, puntos y barra de la fila (3:1) | **1665 de 1746** | 54 de 54 | **1611 de 1692** |

Lo que falla (las dos cosas son de la barra, no de la ordenada):
- Toques: la zona de un segmento chico no llega a 44 de ancho. Gastos del año: 12,5 a 320 y 13,3 a 390; con la cuenta en 0 o negativa, 7,0; con montos largos (₡11,162,200) los tres primeros quedan en 11–18 px porque lo que te queda ocupa casi toda la barra. Cada zona contiene el centro de su segmento; no caben 44 de ancho sin pisar al vecino. La fila de abajo sí mide 44 o más.
- Contraste: el segmento albaricoque de día, 1,58–1,60:1 contra el bloque (81 casos: 9 anchos × 9 estados con algo que queda). De noche pasa (7,49 en tokens). El peor de los demás: Gastos del año 3,40, Tus deudas 3,89, los puntos 3,68.

`contraste-tp.py` es `contraste8.py` con un cambio: en un bloque liso a 2× la tinta pasa del 3 % de los píxeles y `contraste8.py` la toma como fondo (daba 1,0 en todos los textos, también en los que la capa no toca, como «Tu mes» o «Te llega al mes»). Aquí un color a menos de 1,3:1 de la tinta no cuenta como fondo.

## Sabotajes (una falla por regla) · `falla.sh` → `datos/falla-<regla>.log`

`FALLA=<regla> ANCHO=440 ESTADOS=base,pro-gastos node medir.js` (8 casos: 2 estados × día y noche × 2 propuestas). Cada uno hizo fallar su regla y salió con 1:

| Sabotaje (CSS o JS que se agrega) | Regla que cae | Qué imprimió (primer caso) |
|---|---|---|
| `fuera`: montos de «Tu mes» con `margin-right:-90px` | nada fuera: 0 de 8 | `fuera amt 377→472` |
| `encima`: barra de la fila y barra del mes con `margin-top:-30px` | espacio 8 px: 6 fallas | `encimado div.bar.bg-big / «Lo básico» -6px` |
| `toque`: filas de «Tu mes» a 30 px de alto | toques: 8 fallas | `row-btn 360.0×30.0` |
| `contraste`: líneas chicas en #C9C3B8 | contraste del texto: 4 de 8 | `«Por pagar» 1.6; «Por apartar» 1.61` |
| `espacio`: punto de la leyenda a 12 px de la izquierda | espacio 8 px: 4 fallas | `encimado span.reac-dot / «Lo básico» -4px` |
| `perdido`: se esconde la fila «Te llega al mes» | no se pierde nada: 0 de 8 | `sale sin permiso: ["Te llega al mes","₡1,450,000"]` |
| `error`: un `console.error` en cada render de Tu plata | consola: 0 de 8 | `sabotaje \| sabotaje` |

(En esas corridas también salen las dos fallas que ya tiene la barra: zona de Gastos del año y albaricoque de día.)

## Hojas que la capa arma o completa · `hojas.js` → `datos/hojas-<ancho>.log`

«Lo básico» (base, gastos, pro, pro-gastos, pro-largo) y «Gastos del año»; 9 anchos × día y noche × 2 propuestas = 216 casos. Espacio medido en toda la hoja, arriba y deslizada hasta abajo; fuera y toques, en lo que agrega la capa.

| Regla | Resultado |
|---|---|
| Nada fuera de pantalla | 216 de 216 |
| Todo con su espacio (8 px) | 216 de 216 |
| Toques de 44 × 44 | **204 de 216**: la barra por grupo de la arriesgada a 320 y 360 (Familia y Gustitos, 10 % cada uno: zonas de 28,2–36,0 px). Desde 375, 44 o más |
| Consola sin errores | 18 de 18 |

Arreglado al mirar las capturas: en la hoja de grupos el punto quedaba centrado contra un nombre de tres renglones y había un hueco de más entre el nombre y la barrita (ahora el punto va con el primer renglón y la barrita a 8 px).

## Movimiento · `armar.js cuadros` → `cuadros/barra-crece-000ms…600ms-440-dia.png`

Duración 600 ms; un `render()` más en Tu plata no la repite (0 animaciones); con «reducir movimiento», 0 animaciones. Ancho pintado medido en los cuadros (px de 800 a 2×, sin contar los segmentos claros): 0 · 400 · 704 · 704 · 704 · 704 · 704. La curva carga casi todo en los primeros 200 ms; si se quiere más pareja, `ease-out` normal.

## Capturas · `capturas/` (246 archivos)
`antes-7114-tuplata-{base,pro}-{ancho}-{dia,noche}` · `v8-hoy-tuplata-{base,pro,pro-gastos}-…` · `v8-hoy-hoja-basico-base-…` · `v8-hoy-hoja-anual-…` · `{una-cuenta,mes-en-barra}-tuplata-{11 estados}-…` · `{…}-hoja-basico-{base,gastos,pro,pro-gastos,pro-largo}-…` · `{…}-hoja-anual-…`. Anchos 440, 390, 320.

## Texto nuevo propuesto
Ninguno en ninguna de las dos propuestas. Todo texto es del diccionario o un clon de un nodo ya pintado.

## Decisiones de Wil (con la que recomiendo)
1. **Quitar la fila «Lo que te queda» de «Tu mes».** Recomiendo sí: el número ya manda en la franja y la raya gruesa era un segundo total. Costo: la cuenta de «Tu mes» ya no «cierra» a la vista; la nota del ✓ queda como última línea.
2. **Regla nueva de qué se muestra:** en cada grupo, «de ₡X» solo cuando es distinto de lo que le queda; en la fila «Lo básico», barra y frase solo cuando ya anotaste algo (X ≠ Y). Recomiendo sí: es lo que más baja las cifras repetidas (₡800,000 de 3–4 veces a 1).
3. **La barra del mes:** (a) como la pide el encargo, con toques y albaricoque; (b) **la barra sin toques** (los segmentos de 6–15 px no llegan a 44 de ancho; las filas, que son su leyenda, están justo debajo) y con un color para «lo que te queda» que pase 3:1 de día; (c) sin barra. Recomiendo (b). Tal como está, la barra no pasa toques (54 de 198) ni el contraste del albaricoque de día (1,58–1,60:1).

## Dudas
1. La frase de la fila «Lo básico» («Te quedan ₡663,000 de ₡800,000») ya no lleva «hasta tu día de pago» a la vista en Tu plata (el rótulo vive en la hoja). La barra y el monto de la derecha hablan de períodos distintos (lo que queda hasta el pago contra lo básico del mes); hoy pasa lo mismo entre `#bgCard` y la fila, pero estaban en bloques separados.
2. `--ring-2` para «Tus deudas» es también el color de una deuda en el anillo; `--g-dorado` y `--g-rosado` son los de Casa y Familia en el PRO. No hay token neutro que pase 3:1 y se distinga del azul de noche (`--muted` de noche es casi el mismo lila que `--accent`).
3. El recorrido del PRO (`startTour('pro')`) ilumina `#view #bgC_*` y `#view #bgEdit`, que en la propuesta están escondidos: no lo reacomodé. Hay que moverlo a la hoja si se construye.
4. La hoja «Lo básico» sin PRO (`shEss`) enfoca el campo a los 300 ms: con «Lo que anotaste» arriba, el teclado tapa esa fila en el teléfono. Es de la app; no lo cambié.
5. El dato de ejemplo «Marchamo, Riteve, clases…» (bloque vacío de gastos del año, que se queda) nombra Riteve, que es una empresa. Es texto de la app; no lo cambié.

## No comprobado en
iPhone y Safari (todo se midió en Chromium con Playwright). VoiceOver (los segmentos son `aria-hidden` y `tabindex=-1`: las filas son el camino accesible). Inglés (no hay texto nuevo, pero las filas en inglés no se midieron). El gesto de atrás del iPhone desde la hoja de grupos.

## Opinión
«Una sola cuenta» es la que entregaría: pasa todo, Tu plata baja de 5 bloques a 3 y de 1590 a 1100 px (con PRO, de 2162 a 1100), y ₡800,000 sale una vez en vez de 3–4. Lo que se ve mal: la fila «Lo básico» con frase ocupa tres renglones a 320, y «+ Agregar un gasto del año» y cada grupo cuestan un toque más.
«El mes en una barra» se ve mejor de lejos: con algo que te queda grande (sin deudas, montos largos) la barra cuenta el mes de un vistazo. Con el ejemplo base, Ahorro, Gastos del año y lo que te queda son astillas de 6–15 px que casi no se leen, el albaricoque no pasa 3:1 de día y la sangría de 18 px para los puntos deja «Te llega al mes» corrido sin punto. Haría la barra sin toques, con «lo que te queda» en un color que pase de día, y la probaría con personas antes de decidir.
