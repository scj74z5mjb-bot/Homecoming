# Frente f6 · «Tu plata: ícono y pestaña» · síntesis para Wilmer

2026-09-30 · v7.50 · nada del repo se tocó. Leí los cuatro informes de este frente (`1-propuesta.md`, `2-p-mayor.md`, `2-p-hija.md`, `3-critica.md`), la sesión real (`00-sesion-beta-tester.md`), el LEEME de la fase 1–2, y miré las capturas que citan. Verifiqué contra el código y el spec lo que los cuatro afirman (claves de texto, línea 495, decisión del ¢, prueba `v734test.py`, guía). Todos los caminos de abajo son absolutos dentro de `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/simplificar3/f6-tu-plata/` salvo que diga otra cosa.

---

## 0. En tres líneas

1. **El dibujito de «Tu plata» no es un chanchito.** Es una cúpula con un palito arriba y dos patitas. Ella vio una campana o una medusa; tenía razón. Y arriba, lo primero que sale en esa pantalla es una billetera dibujada: el ícono de abajo y el dibujo de arriba no dicen lo mismo.
2. **Hay tres íconos nuevos (billetera, dos monedas, bolsa de plata).** Ninguno cambia colores, tamaños ni un solo texto. Los dos perfiles simulados prefieren la bolsa; el crítico deja empatadas bolsa y billetera y descarta las monedas.
3. **El nombre «Tu plata» no es el problema.** Nadie lo vio como problema. Cambiarlo a «Plata» es gusto, no comprensión, y toca cinco piezas, no dos.

Lo que este frente arregla es pequeño y seguro. Lo que la trabó de verdad en esa pantalla («cuando te pagan» para alguien que vive de una renta; las minicuotas de la hija) es de otros frentes.

---

## 1. Lo que hay hoy

| | Captura |
|---|---|
| La barra con el ícono actual, apagado, de noche a 320 (es donde peor se ve) | `actual/barra-320-dark-hoy.png` |
| La pantalla completa: billetera arriba, campana abajo | `actual/pantalla-430-light.png` |

Medido: cuatro íconos de 26 px, trazo 1,6, mismos colores. El de Tu plata es el más angosto (14 de 24) y el único vertical. El nombre sale en la pestaña, en el título grande de la pantalla y en el recordatorio del día de pago.

---

## 2. El abanico

Las tres variantes son interfaz, no ilustración (regla 8): un trazo SVG, como el sol y la luna del botón de tema. En código, cambia **un solo `path`** en `renderNav()` (línea 1282 de `index.html`), sube el caché en `sw.js` y se corren `botonestest.py`, `margenestest.py` e `invariantes.py`. Ninguna toca una cuenta (regla 10) ni la paridad de idiomas (regla 7).

### A. Billetera

- **Qué cambia:** el chanchito pasa a una billetera cerrada, con su tapa arriba y el bolsillito de la moneda a la derecha. Es lo mismo que ya está dibujado arriba en «Lo que te queda» y en «Hasta que te paguen» de Hoy. Nada más cambia.
- **La tester (doña):** «Una cartera. Se entiende: eso es donde va la plata.» La tocaría. Cuando entra y ve la billetera azul arriba, se tranquiliza: «sí, aquí es». Su traba: con Hoy encendida, la tarjeta de Deudas y la billetera quedan lado a lado y son «dos cajitas parecidas»; de noche a 320, con anteojos, tiene que leer la palabra. En el teléfono grande sí las distingue. La pone **segunda**.
- **La hija:** «Una billetera, sin dudar.» La tocaría «para ver cuánto me queda antes de meterme a Credix». Misma traba: apagada, a 320 de noche, «tuve que mirar dos veces» para separarla de la tarjeta; tocando rápido, «un toque perdido». La pone **segunda**, y dice que si en el iPhone se distinguen, empata con la bolsa.
- **Qué se pierde (crítico):** casi nada. Una sola pérdida de comprensión, y solo con la barra apagada a 320 de noche. Gana lo que ninguna otra tiene: coincide con la ilustración de arriba y con la de Hoy, y es el mismo número en los dos lugares. Duda del crítico, sin medir: quien usa mucho Apple Wallet puede buscar ahí sus tarjetas, que están en Deudas.
- **Mueve el diseño:** no cambia tokens ni tamaños (pinta 18×16, como la casa y la tarjeta). **Sí es un cambio visual: lo aprobás vos** y hay que cambiar la línea 495 del spec antes del código.
- **Esfuerzo:** chico.
- **Mejor captura:** `a-billetera/app-430-dia.png` (la app real con el ícono, Tu plata activa). **La del riesgo:** `a-billetera/barra-320-noche-hoy.png` (apagada, junto a la tarjeta).

### B. Dos monedas con ¢

- **Qué cambia:** dos monedas, una delante de la otra; la de adelante lleva el signo del colón. Nada más cambia.
- **La tester:** primero vio **dos anillos** («como la Mastercard sin colores»). Solo acercando el teléfono vio la «c pequeñita con una raya». La tocaría **por la palabra, no por el dibujo**. «Dos círculos, para mí, no son plata. Lo que las vuelve monedas es la letrita, y la letrita es lo que peor veo.» La pone **última**.
- **La hija:** monedas, pero «a 320 de noche el ¢ es un garabato; sin él leería dos aros o el logo de una tarjeta». Le sobra el aro de atrás. Y una lectura suya: ¢ le suena a «céntimos, poquito», y «Tu plata» con símbolo de centavos puede sonar a «lo poquito que te queda». La pone **última**.
- **Qué se pierde (crítico):** es la que más pierde. Su lectura depende de una marca de 4 unidades en 24, que es lo primero que se pierde a 26 px y en Retina. Además **amplía dos decisiones tuyas de v7.31** (spec línea 335): el ¢ era «solo en las monedas del tarrito» y «un carácter de texto, no un dibujo»; aquí va en otro lugar y dibujado como trazo. La propuesta solo mencionó la primera.
- **Mueve el diseño:** no cambia tokens ni tamaños (pinta 20,5×13, como el gráfico). Cambio visual: lo aprobás vos, más la decisión del ¢.
- **Esfuerzo:** chico.
- **Mejor captura:** `b-monedas/app-430-dia.png`. **La del riesgo:** `b-monedas/barra-320-noche-hoy.png`.

### C. Bolsa de plata con ¢

- **Qué cambia:** una bolsa amarrada arriba, con el signo del colón en la panza. La de las caricaturas. Nada más cambia.
- **La tester:** «Una bolsita de plata, la del Pato Donald.» La reconoció de una, de día y de noche, grande y pequeña. La tocaría. «La forma sola ya dice bolsa de plata, por el nudo de arriba; la c es un regalo, no una necesidad.» Es la única de las cuatro pestañas que no se parece a otra. Le calza con su vida: «me llega la renta y de ahí reparto». La pone **primera**.
- **La hija:** «El saco de plata de las caricaturas. Lo reconozco antes que la billetera porque no se parece a ninguna otra pestaña.» Es el que más le provoca tocar. Su reparo, de sentido y no de dibujo: el saco lleno es «tengo mucha», y arriba puede decir «te quedan ₡4.000» o «No alcanza»; «me puede sonar a burla». Dice que no le pesa tanto: «lo que me duele es el número, no el dibujo». La pone **primera**.
- **Qué se pierde (crítico):** poco, y de sentido. (1) No coincide con la billetera de arriba: ninguna de las 20 ilustraciones aprobadas es una bolsa. Es un desfase menor que el de hoy, pero es un desfase; A no lo tiene. (2) El saco «promete» cuando la tarjeta dice «No alcanza», que es el estado natural del perfil de la tester (renta de ₡250.000 contra ₡240.000 de lo básico). (3) Mismo tema del ¢ que B, con una diferencia: aquí el ¢ sobra para entender; sin él sigue siendo bolsa, con el riesgo de «pera» que nadie probó a ciegas. (4) Es tan angosta y vertical (13×18) como el chanchito que la propuesta critica por eso mismo.
- **Mueve el diseño:** no cambia tokens ni tamaños. Cambio visual: lo aprobás vos, más la decisión del ¢ (opcional en esta variante).
- **Esfuerzo:** chico.
- **Mejor captura:** `c-bolsa/app-430-dia.png`. **La del riesgo:** `c-bolsa/barra-320-noche-hoy.png` (apagada de noche; ahí se ve que la forma aguanta sin el ¢).

### D. Chanchito legible (descartado por la propuesta; lo dejo porque es el único que cumple el spec tal cual)

- **Qué cambia:** el chanchito de hoy pasa a uno con trompa, oreja y ranura para la moneda, que sí se lee como chanchito a 26 px.
- **La tester:** no lo probó. **La hija:** «mejor un chanchito que parezca chanchito que la campana de hoy; pero el chanchito me dice ahorro, y yo no vengo a ahorrar, vengo a ver cuánto me queda».
- **Qué se pierde (crítico):** sigue diciendo «ahorro» bajo la palabra «plata» y bajo una billetera. El ahorro es una de cuatro cosas en esa pestaña, y la que tiene cuatro nombres. Es el camino de menos fricción con el spec y el de más fricción con el sentido.
- **Mueve el diseño:** no. **No contradice la línea 495.** Igual es cambio visual: lo aprobás vos.
- **Esfuerzo:** chico.
- **Captura:** `comparacion/descartes-dia.png` (segundo de la fila).

### Lo que se probó y no sirve (para que no te lo propongan otra vez)

La **mano con moneda** (era la sugerencia del encargo) a 26 px se lee «persona acostada» o «saludando»; tres intentos en `taller/candidatos-light.png` (`mano`, `mano2`, `mano3`). Lo confirmé mirando la lámina. Billete, pila de monedas y bolsillo se leen como otra tarjeta, base de datos y escudo (`comparacion/descartes-dia.png`).

---

## 3. El nombre de la pestaña

Sale en tres lugares: la pestaña, el título grande de la pantalla (misma clave) y el recordatorio del día de pago. Ninguna de las dos pruebas lo vio como problema; las dos lo dijeron sin que se les preguntara.

| Nombre | Qué cambia | Tester | Hija | Qué se pierde (crítico) | Spec | Esfuerzo |
|---|---|---|---|---|---|---|
| **Tu plata** (dejarlo) | Nada. | «Lo entiendo. Me gusta que diga tu, siento que me hablan a mí.» | «Me sirve.» | Nada. Es la única pestaña con «Tu»; nadie lo notó. | No cambia. | ninguno |
| **Plata** | La pestaña, el título de la pantalla y una frase del recordatorio; también una línea de la guía y una prueba. En inglés queda «Money». | «Igualito. Si me lo cambian mañana no lo noto.» | «Las dos entiendo igual. Si me preguntan cuál se ve mejor, Plata. No vale una decisión aparte.» | El «tu». Cinco piezas que cambian (dos claves, guía, `v734test.py`, spec §1 y 6e9 B), no dos como dice la propuesta. **No mejora la comprensión: es estética.** | Sí: §1 y 6e9 B. | medio (por las piezas y porque hay que escribir y aprobar una frase nueva) |
| **Mi plata** | Igual que Plata. | «Así hablo yo, pero la app me habla de vos en todo lado; desentona.» | «Suena a que la app habla de la plata de ella.» | La voz de la app. | Sí. | — (descartada por las dos) |
| **Mes** | Igual que Plata. | «Esta no. ¿Cuál mes? Ya está Hoy al lado. No la tocaría.» | «¿Mes de qué? Ya hay Hoy.» | La pregunta que contesta la pestaña; se cruza con Hoy. | Sí, y contra el §1. | — (descartada por las dos) |

**Mueve el diseño:** ninguno de los nombres toca tokens, tamaños ni íconos. Son texto. Igual necesitan spec antes y tu aprobación (regla 1).

**Captura de los cuatro nombres, con la bolsa:** `c-bolsa/maqueta-320-dia.png` (también en `a-billetera/` y `b-monedas/`).

Una corrección a la hija: dijo que «Tu plata» es «lo más largo de los cuatro nombres» y que «se ve apretado». No: en las capturas «Progreso» es más ancho, y el texto (48,9 px) cabe en la pestaña (73 px a 320 en la app). No hay apretura que arreglar.

---

## 4. Textos: cuáles existen completos en español

| Texto | ¿Existe completo? | Dónde |
|---|---|---|
| Íconos A, B, C, D | No llevan texto. | — |
| «Tu plata» (pestaña y título) | Sí. `tab_savings:"Tu plata"` (ES) / `"Money"` (EN). | `index.html` líneas 637 y 989 |
| Recordatorio del día de pago | Sí. `rem_pay_desc:"Abrí Homecoming y seguí la lista de Tu plata: primero lo básico y las deudas, después lo que apartás."` | línea con `rem_pay_desc` |
| Guía | Sí. `guia.html` la nombra una vez («Tu plata: …»). | línea 9 |
| «Plata» como pestaña | La palabra sí (una clave). **La frase nueva del recordatorio no está escrita**: la propuesta solo dice que «la lista de Plata» suena raro y que «habría que reescribir». Si elegís «Plata», falta ese texto. Candidato mío, para que tengas algo concreto (necesita tu aprobación): «Abrí Homecoming y seguí la lista de la pestaña Plata: primero lo básico y las deudas, después lo que apartás.» En inglés no cambia nada. | — |
| «Mi plata», «Mes» | La palabra sí; el recordatorio tampoco está reescrito. Descartadas por las dos pruebas, así que no hace falta. | — |
| Línea nueva del spec (495) | **No está escrita.** Hay que decir por qué se abandona «el mismo ícono del chanchito». Candidato: «… en el lugar de Ahorro. El ícono es una bolsa de plata [o una billetera]: el chanchito decía “ahorro”, que es una de cuatro cosas en esta pestaña, y el dibujo de v7.34 no se leía como chanchito (sesión con la beta tester, 2026-09-30).» | — |
| Si lleva ¢: nota en la decisión de v7.31 (línea 335) | **No está escrita.** Habría que ampliar «¢ solo en las monedas del tarrito» a «y en el ícono de Tu plata, dibujado como trazo». | — |

Todo lo que cambia con el ícono solo: 0 palabras en pantalla. Con «Plata»: −2 palabras (pestaña y título) y una frase reescrita.

---

## 5. Los dos perfiles: ¿coinciden?

**Sí, y demasiado.** Las dos ponen la bolsa primera, la billetera segunda y las monedas última; las dos aceptan «Tu plata» o «Plata» y rechazan «Mi plata» y «Mes». La única diferencia real es de motivo: la tester elige la bolsa porque **la entiende sin leer** (ella lee palabra por palabra y no toca lo que no entiende); la hija porque **no se confunde tocando rápido** (mira el dibujo antes que la letra). Son las dos caras de «intuitivo».

Por qué digo «demasiado»: los tres informes y este son el mismo modelo que dibujó los íconos. Que coincidan vale menos de lo que parece. El crítico lo dijo y lo repito: la prueba ciega con 5 personas reales vale más que estas cuatro opiniones.

Dónde sí se separan, aunque ninguna lo puso como preferencia: la hija tiene iPhone y seguramente usa Wallet; para ella la billetera es un dibujo aprendido. La tester probablemente no. Es una duda, no un dato. Y una corrección a la propuesta: el ícono de Apple Wallet muestra tarjetas en abanico, no una billetera cerrada; el argumento «ya lo tienen aprendido» es más débil de lo que dice, y apoya la duda del crítico («Wallet = tarjetas»).

---

## 6. Lo que este frente no arregla (lo dijeron los tres sin que se les pidiera)

- **«Cuando te pagan».** A ella no le pagan, le llega una renta. El ícono la lleva bien a la pantalla y adentro «se vuelve a sentir fuera». Es del frente del primer uso y las 3 preguntas.
- **Las minicuotas de la hija** no tienen dónde anotarse; «Tus deudas» en la lista da un número que no es el suyo, con cualquier ícono. Decisión de producto pendiente en la sesión.
- **El ahorro** sigue con 4 nombres y sin explicación; con A, B o C se queda sin ninguna señal en la barra. Es del frente «un nombre por cosa».
- **Una duda honesta del crítico que comparto:** la sesión dice que ella no supo qué era el dibujo. No dice que por eso no entrara. Lo de «por eso no la tocó» lo agregaron los agentes. El arreglo es correcto y barato, pero no es de los que cambian la sesión.

---

## 7. Antes de tocar código

1. **Spec:** cambiar la línea 495 (y la 335 si lleva ¢). Si cambia el nombre, §1 y 6e9 B.
2. **Vos aprobás** el ícono (cambio visual) y, aparte, si el ¢ sale del tarrito.
3. **Dos minutos en tu iPhone:** abrir `a-billetera/barra-320-noche-hoy.png` y `c-bolsa/barra-320-noche-hoy.png` y ver si de un vistazo, apagadas, se distinguen de la tarjeta de Deudas. Eso decide entre A y C mejor que cualquier informe.
4. **Prueba ciega con 5 personas (2 minutos):** la lámina `comparacion/ciega-26px-dia.png` en el teléfono, sin nombres: «¿qué es cada dibujito?». Orden barajado: 1 monedas, 2 casa, 3 bolsa, 4 gráfico, 5 billetera, 6 tarjeta, 7 el actual. Un ícono pasa si 4 de 5 dicen «plata», «dinero», «monedas», «billetera» o «bolsa de plata». Con personas mayores, además: «¿cuál tocarías para ver cuánta plata te queda este mes?».
5. **Código:** un `path` en `renderNav()`, caché en `sw.js`, `botonestest.py`, `margenestest.py`, `invariantes.py`; si cambia el nombre, también `v734test.py` línea 23 y la guía.

---

## 8. Recomendación (separada; podés ignorarla)

**Ícono: C, la bolsa de plata. Nombre: dejar «Tu plata».** Confianza: **media**.

Por qué C y no A: la regla es «intuitivo», que la persona sepa qué es sin leer. La bolsa es la única que se lee por la forma sola (el nudo), sin depender de un detalle fino (la tapa de la billetera, el ¢ de las monedas) y la única silueta que no se parece a otra pestaña. Las dos pruebas la pusieron primera por motivos distintos. Lo que pierde (no coincide con la billetera de arriba; el saco «promete») es de sentido, y me pesa menos: un ícono de pestaña es una etiqueta de categoría, no una promesa de cuánto hay; el 💰 se usa así en todos lados.

Por qué media y no alta: (1) las cuatro opiniones son del mismo modelo que dibujó los íconos; (2) todo se vio en Chromium, no en tu iPhone; (3) si en el teléfono la billetera y la tarjeta se distinguen de un vistazo, A queda a la par de C y gana por coincidir con la ilustración y por no prometer nada. Esa es la única cosa que cambiaría mi recomendación, y la ves vos en dos minutos.

Sobre el ¢ en la bolsa: dejarlo si aceptás ampliar v7.31 a «también en el ícono de Tu plata, como trazo». Si no, la bolsa sin ¢ sigue siendo bolsa, pero ahí sí hace falta la prueba ciega para descartar «pera».

Sobre el nombre: no hay ninguna evidencia de que «Tu plata» confunda, y «Plata» toca cinco piezas por una preferencia estética. Si igual te gusta más «Plata» por parejo con las otras tres, es una decisión tuya legítima; solo que no la vendan como mejora de comprensión.

B no la recomiendo: es la que más depende de lo que peor se ve.

---

## Archivos

```
f6-tu-plata/
  1-propuesta.md      variantes, SVG exactos, medidas, prueba ciega (contaminada) y nombres
  2-p-mayor.md        la tester simulada (60+, renta, préstamo familiar)
  2-p-hija.md         la hija simulada (minicuotas, tarjetas, toca rápido)
  3-critica.md        qué se pierde con cada una; verificación contra código y spec
  4-sintesis.md       este informe
  actual/             hoy: barra, ícono y pantalla (430/320, día/noche, activa/apagada)
  a-billetera/  b-monedas/  c-bolsa/
                      maqueta.html, barra-*.png, maqueta-*.png (con los nombres), app-*.png (app real)
  comparacion/        ciega-26px (para 5 personas), ciega-78px, descartes
  taller/             las 20 pruebas de dibujo
  medidas.json        caja, trazo y ancho de texto por variante
../p-mayor-tu-plata/  capturas propias de la tester simulada
../p-hija-tu-plata/   capturas propias de la hija simulada (caps/), textos.json
```

---

## Cómo llegué aquí

- **Supuse** que lo que ella vio («medusa o campana») viene de la forma y no de la vista. Lo verifiqué en el `path`: no hay trompa, oreja ni ranura. Cualquiera lo vería así.
- **Pesé más** la comprensión sin leer (la palabra que dirige) que la coincidencia con la ilustración de arriba. Por eso C queda primera y A segunda, no empatadas como las dejó el crítico. Es la única diferencia entre mi lectura y la suya, y la marqué como lo que cambiaría con dos minutos en tu iPhone.
- **Pesé más** lo que sale de la sesión real (una frase: no supo qué era el dibujo) que lo que los agentes le agregaron (que por eso no tocó la pestaña). Por eso digo que el arreglo es correcto pero pequeño.
- **Verifiqué yo**, no de oídas: las dos claves que dicen «Tu plata», la guía, `v734test.py`, la línea 495, la 335, el `path` actual en la línea 1282 y que las maquetas usan los tokens de la app. Encontré que la propuesta dice línea 1281 (es 1282) y que da anchos de pestaña distintos al crítico (73/100,5 en la app, 64,5/92 en las maquetas): las maquetas van dentro de una tarjeta; son el caso más estrecho, no un error.
- **Corregí dos cosas de los informes:** el ícono de Apple Wallet muestra tarjetas, no una billetera (debilita el argumento de A y apoya la duda del crítico), y «Tu plata» no es el nombre más ancho de la barra («Progreso» lo es). Lo primero es conocimiento mío, no medido; lo segundo lo vi en las capturas.
- **Dudas:** (1) ninguna prueba ciega es real: las tres fuentes y yo sabíamos qué era cada ícono; (2) Chromium a 2× y 3× con otra letra, no Retina con SF; el ¢ se ve más fino en el iPhone; (3) si la bolsa sin ¢ se lee «pera», nadie lo sabe; (4) si el «saco que promete» es real o una lectura fina de un agente; a mí me parece lo segundo, pero no lo puedo probar.
- **Sesgos:** soy el mismo modelo que dibujó las tres variantes, escribió la propuesta, hizo de las dos personas y criticó. Tiendo a estar de acuerdo con lo que ya leí; por eso busqué lo que los cuatro omitieron y lo puse en §4 (dos textos que faltan) y §5 (Apple Wallet). También me atrae la bolsa por «distinta», como a los otros tres; lo compensé bajando la confianza a media y diciendo exactamente qué la cambiaría.
