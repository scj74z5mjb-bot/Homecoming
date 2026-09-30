# Frente f6 · «Tu plata: ícono y pestaña» · crítica

2026-09-30 · v7.50 · Nada del repo se tocó. Leí la propuesta (`1-propuesta.md`), las dos pruebas (`2-p-mayor.md`, `2-p-hija.md`), la sesión real, el LEEME, el spec (§1, 6e9 B, la decisión del ¢ de v7.31), `renderNav()` en `index.html` (línea 1282), las claves que nombran la pestaña, las pruebas que la nombran y las capturas del proponente (lámina ciega, barras a 320 de noche con Hoy activa, la app con cada ícono).

Mi única pregunta: **¿qué se pierde con cada variante?** Y al final: ¿resuelve lo que le pasó a la tester, o solo se ve más limpia?

---

## 0. Lo que verifiqué antes de opinar

| Qué | Resultado |
|---|---|
| El ícono de hoy no tiene rasgos de cerdo | Cierto. El `path` es una cúpula, un palito arriba y dos patitas (`M12 5V3M9 19v2M15 19v2`). En `actual/barra-320-dark-hoy.png` se ve una campana o un enchufe. La tester lo dijo antes de que nadie lo midiera. |
| Las tres variantes solo cambian el `path` | Cierto. Mismo `viewBox`, mismo trazo 1.6, misma caja 26 px, mismos tokens (`medidas.json`). |
| Los tokens de las maquetas son los de la app | Cierto. `maqueta.html` copia las líneas 17–32 y 115–119 de `index.html` tal cual; los comparé línea por línea. |
| La matemática (regla 10) | Ninguna variante toca `simulate`, `freeCash`, `monthPayments` ni nada que calcule. `renderNav()` solo pinta. Cambiar el nombre toca `tab_savings` y `rem_pay_desc`, que son texto. **Nada de lo propuesto cambia una cuenta.** |
| Regla 7 (paridad ES/EN, nada por pedazos) | Los SVG no llevan texto. Los nombres son una clave entera (`tab_savings`). Si se elige «Plata», el inglés queda «Money»: la paridad sigue 1:1. **Ninguna variante la rompe.** |
| Regla 8 (el código no dibuja ilustraciones) | Un ícono de pestaña es interfaz, como el sol y la luna del botón de tema (spec v7.7). Las tres variantes están dentro de la regla. |
| Dónde más sale el nombre | Solo dos claves en el diccionario dicen «Tu plata»: `tab_savings` (pestaña y `h1`) y `rem_pay_desc` (recordatorio del día de pago). `guia.html` lo dice una vez. `v734test.py` comprueba el texto exacto «Tu plata» (línea 23): si cambia el nombre, esa prueba hay que actualizarla. La propuesta omite la guía y la prueba. |

---

## 1. Lo que pierden las tres variantes por igual

1. **Se pierde la razón que puso el spec.** 6e9 B, línea 495: «con el mismo ícono del chanchito para que quien buscaba Ahorro lo encuentre». Esa razón existía para quien ya usaba la app en setiembre. La beta no ha empezado: hoy no hay nadie que «buscara Ahorro». La pérdida real es cero, pero **el spec hay que cambiarlo antes del código** (regla 1), y la línea tiene que decir por qué se abandona la continuidad con Ahorro.
2. **Se pierde el único ícono que apuntaba al ahorro.** Con el chanchito (si se leyera), la pestaña decía «aquí está tu ahorro». Con A, B o C dice «aquí está tu plata». Es lo correcto (el ahorro es una de cuatro cosas ahí, y m2 midió que «plata» siempre quiere decir dinero en general en la app), pero conviene decirlo: **el ahorro de emergencia se queda sin ninguna señal en la barra**. Eso no se arregla con el ícono; es del frente «un nombre por cosa» (LEEME §4.3), y la propuesta lo reconoce.
3. **Nada más.** No cambia un token, un tamaño, una cuenta ni un texto (si el nombre se queda). Los estados raros de r6 (0 deudas, todo pagado, 8 deudas, nombres largos, 2 años) no tocan la barra: el ícono es el mismo en todos y la pestaña mide lo mismo. Lo comprobé en las medidas: el ancho de la pestaña depende solo del ancho de pantalla.

---

## 2. Variante por variante

### A. Billetera

**Qué se pierde: casi nada, con un riesgo medible.**

- **Se distingue peor de Deudas cuando está apagada.** Lo vieron las dos pruebas y lo vi yo en `a-billetera/barra-320-noche-hoy.png`: tarjeta (rectángulo con raya) y billetera (rectángulo con solapa y bolsillo) quedan lado a lado, las dos grises. A 430 se distinguen; a 320 de noche hay que leer la palabra. Para la persona mayor que lee palabra por palabra eso no la pierde; para la hija, que toca rápido, es un toque perdido. **Es la única pérdida de comprensión que tiene A, y solo en la barra apagada.**
- **Gana lo que ninguna otra tiene:** coincide con lo primero que se ve arriba, la billetera sobre la mesa (`art('wallet')`), que es también la ilustración de «Hasta que te paguen» en Hoy y de la hoja de lo básico. El ícono de abajo y el dibujo de arriba dicen lo mismo, y es el mismo número («lo que te queda», invariante de 6e9 B: Tu plata = Hoy = recibo). Eso apoya la confianza en el número: la persona ve la misma imagen en dos lugares y el mismo monto.
- **Diseño:** no cambia nada. Pinta 18×16, el mismo tamaño que la casa y la tarjeta.
- **Spec:** contradice solo la línea 495 («el mismo ícono del chanchito»).
- **Un riesgo que nadie midió:** Apple Wallet es donde la gente guarda tarjetas. Quien lo tenga muy aprendido (la hija) puede buscar ahí sus tarjetas, que están en Deudas. La hija simulada no lo dijo; lo apunto como duda, no como dato.

### B. Dos monedas con ¢

**Qué se pierde: comprensión sin la palabra, y una decisión de Wilmer se amplía.**

- **Sin el ¢ son dos aros.** Lo dicen el proponente, las dos pruebas y lo veo en `b-monedas/barra-320-noche-hoy.png`: apagadas, de noche, a 320, se ve un círculo con una manchita y otro círculo detrás. La persona mayor no llegó a leer el ¢ sin acercarse. **Es la que más depende de un detalle de 4 unidades en 24**, y el proponente ya advirtió que en Retina se ve más fino que en estas capturas. Es la única de las tres que puede leerse como «anillos» o «Mastercard», y Mastercard queda justo al lado de la pestaña de las tarjetas.
- **Amplía la decisión de v7.31.** El spec (línea 335) dice «¢ solo en estas monedas del tarrito; los montos siguen con ₡» y «El ¢ es un carácter de texto, no un dibujo nuevo». B lo pone en otro lugar **y lo dibuja como trazo** (`M11 12.6a2.6…M9 11.5v6`), no como texto. Son dos cosas que Wilmer decidió distinto. No es grave, pero la propuesta solo menciona la primera.
- **Un sentido no buscado:** la hija leyó «¢» como «céntimos, poquito». «Tu plata» con un símbolo de centavos, a quien le queda poco de verdad, puede sonar a «lo poquito que te queda». Es suposición de un agente; lo dejo porque el símbolo ₡ existe y la app lo usa en todos los montos.
- **Diseño y matemática:** no cambia nada. Es la más ancha y baja (20,5×13), como el gráfico.
- **Veredicto:** es la que más pierde. No por fea, sino porque su lectura depende de lo que peor se ve a 26 px.

### C. Bolsa de plata con ¢

**Qué se pierde: poco, y lo que pierde es de sentido, no de forma.**

- **La forma sola se lee.** El nudo arriba la vuelve bolsa sin necesitar el ¢; es la única de las cuatro pestañas que no se parece a otra (casa, tarjeta, bolsa, barras). Lo confirmé en la lámina `ciega-26px-noche.png` y en `c-bolsa/barra-320-noche-hoy.png`: apagada y de noche sigue siendo un saco. Por eso las dos pruebas la pusieron primera. **En comprensión sin leer, no pierde nada.**
- **Pierde la coincidencia con la ilustración de arriba.** Con C, abajo hay un saco y arriba una billetera. Ninguna de las 20 piezas aprobadas es una bolsa de plata (la única bolsa está en `key`, el portallaves de Ajustes, y es índigo con el logo). La persona mayor dijo que no le molestó («las dos son plata»); es un desfase menor que el de hoy (campana contra billetera), pero es un desfase. A no lo tiene.
- **Pierde neutralidad cuando el número es malo.** El saco de plata de las caricaturas es «tengo mucha». La primera tarjeta puede decir «No alcanza por ₡X» (`mn_short`, en rojo no; en gris). Un saco lleno bajo un «no alcanza» puede sonar a burla. Lo dijo la hija y me parece la observación más fina de las dos pruebas. La billetera no promete nada. **Esto pesa más en el estado «no alcanza», que r6 midió como el estado natural del perfil de la tester** (renta de ₡250.000 contra ₡240.000 de lo básico).
- **Mismo tema del ¢ que B** (amplía v7.31 y lo dibuja como trazo). Diferencia: en C el ¢ sobra para entender; en B es imprescindible. Si Wilmer no quiere ampliar v7.31, C sin ¢ sigue siendo bolsa (con el riesgo de «pera» que el proponente marcó y que las dos pruebas no vieron; ninguna de las tres fuentes es ciega de verdad).
- **Es la más angosta y vertical (13×18), como el chanchito de hoy.** El proponente lo marcó como el defecto del actual («hasta la silueta desentona»); con C ese argumento se cae. No lo vi como problema en las capturas, pero la propuesta se contradice un poco ahí.
- **Diseño y matemática:** no cambia nada.

### Chanchito legible (descartado por el proponente, en `comparacion/descartes-dia.png`)

Lo dejo porque es la única variante que **no contradice el spec**: sigue siendo «el ícono del chanchito» de la línea 495. Se lee como chanchito a 26 px (con trompa, oreja y ranura). Lo que pierde: sigue diciendo «ahorro» bajo la palabra «plata» y bajo una billetera. Es el camino de menos fricción con el spec y el de más fricción con el sentido. Si Wilmer prefiere no cambiar la línea 495, es esta y no la campana.

---

## 3. El nombre

| Nombre | Qué se pierde | ¿Contradice el spec? |
|---|---|---|
| **Tu plata** (dejarlo) | Nada. Es la única pestaña con «Tu», pero ninguna prueba lo notó como problema. 48,9 px de texto en 64,5 px de pestaña a 320: apretado, no cortado. | No. |
| **Plata** | Se pierde el «tu» que a la persona mayor le gustó («siento que me hablan a mí»). Cambian `tab_savings`, el `h1`, `rem_pay_desc` («la lista de Plata» suena raro y hay que reescribirlo), una línea de `guia.html` y `v734test.py`. Gana que las cuatro pestañas sean un sustantivo solo y 18 px de aire a 320. | Sí: §1 y 6e9 B nombran «Tu plata». |
| **Mi plata** | Rompe la voz de la app (vos en todo lado). Lo dijeron las dos pruebas. | Sí. |
| **Mes** | Se pierde la pregunta que contesta la pestaña: se cruza con Hoy («¿Qué hago este mes?», §1). Las dos pruebas lo rechazaron y una no lo tocaría. | Sí, y contra el §1. |

Mi lectura: **el nombre no es el problema y ninguna prueba lo vio como problema.** «Plata» es una preferencia estética de Wilmer, no una mejora de comprensión. Si se cambia, que sea por eso y con las cinco piezas que cambian (dos claves, guía, prueba, spec), no las dos que dice la propuesta.

---

## 4. ¿Resuelve lo que le pasó a la tester, o solo se ve más limpia?

**Resuelve exactamente una cosa, y esa cosa sí le pasó:** «le pareció una medusa o una campana; no supo qué era». Con A o C, una persona que mira el dibujito sabe que es plata sin leer. Eso es «intuitivo» en el sentido que pide Wilmer.

**No resuelve nada de lo demás que le pasó en esa pestaña**, y las dos pruebas lo dijeron sin que se les pidiera:
- «Lo que te queda, qué hacer cuando te pagan» y «CUANDO TE PAGAN, EN ESTE ORDEN»: a ella no le pagan, le llega una renta. El ícono la lleva bien a la pantalla y adentro se vuelve a sentir fuera (frente del primer uso y de las 3 preguntas).
- Las minicuotas de la hija no tienen dónde anotarse: con cualquier ícono, «Tus deudas» en esa lista da un número que no es el suyo (decisión de producto pendiente en la sesión, punto «Minicuotas y tasa cero»).
- El ahorro sigue con 4 nombres y sin explicación (m2).

**Y una duda honesta:** la sesión no dice que ella dejara de entrar a Tu plata por el ícono. Wilmer la llevó pantalla por pantalla. Lo que sabemos es que no supo qué era el dibujo; lo demás («por eso no la tocó») es lo que los dos agentes simulados agregaron. Así que el ícono es un arreglo pequeño, barato y seguro de algo que sí se vio; **no es de los que cambian la sesión**. Lo que la cambia está en f2 (primer uso) y f3 (nombres).

---

## 5. Resumen para Wilmer

| Variante | Qué pierde | Riesgo | Rompe regla o spec |
|---|---|---|---|
| A billetera | Se confunde con la tarjeta de Deudas apagada a 320 de noche; puede evocar «Wallet = tarjetas». Gana coincidencia con la ilustración de arriba y con Hoy. | bajo | Spec 6e9 B línea 495 (cambiar antes del código). Ninguna regla. |
| B monedas | Sin el ¢ son aros o Mastercard; el ¢ es lo que peor se ve a 26 px y en Retina. Amplía v7.31 (¢ solo en el tarrito, y como texto, no dibujo). Puede leerse «centavos, poquito». | medio | Spec línea 495 y decisión v7.31 (línea 335). Ninguna regla. |
| C bolsa | No coincide con la billetera de arriba; el saco «promete» cuando la tarjeta dice «No alcanza»; amplía v7.31 (opcional: sin ¢ sigue siendo bolsa). Es la que mejor se lee sin palabra y la única silueta distinta de las otras tres. | bajo | Spec línea 495 y, con ¢, v7.31. Ninguna regla. |
| Chanchito legible | Sigue diciendo «ahorro» bajo «plata» y bajo una billetera. | bajo | Nada: es el único que cumple la línea 495 tal cual. |
| Nombre «Plata» | El «tu»; cinco piezas que cambian (dos claves, guía, prueba, spec), no dos. No mejora la comprensión: es estética. | bajo | Spec §1 y 6e9 B. Ninguna regla. |
| «Mi plata», «Mes» | Voz y cruce con Hoy. Las dos pruebas los rechazan. | medio | Spec §1. |

Si tuviera que decir una: **A o C empatan; B no.** A gana si Wilmer pesa la coincidencia con la ilustración y la neutralidad ante un número malo; C gana si pesa que se lea sin palabra y sin parecerse a Deudas. Lo que decide entre las dos es el iPhone, no Chromium: mirar `a-billetera/barra-320-noche-hoy.png` en el teléfono y ver si la billetera y la tarjeta se distinguen de un vistazo. Y la prueba ciega con 5 personas reales (`comparacion/ciega-26px-dia.png`) vale más que las tres opiniones de aquí, que son del mismo modelo.

---

## Cómo llegué aquí

- **Supuse** que lo que pasó en Chromium a 2× y 3× se parece a lo que pasa en el iPhone. El proponente y las dos pruebas avisaron lo mismo: el ¢ se ve más fino en Retina y la letra es otra (SF). Por eso el riesgo de B lo puse «medio» y no «alto»: puede que en el Pro Max se lea.
- **Pesé más** la comprensión sin leer (la palabra que dirige: intuitivo) que la coincidencia con la ilustración. Por eso C queda a la par de A y no debajo.
- **Pesé más** lo que sale de la sesión real (una frase: «medusa o campana, no supo qué era») que lo que los agentes agregaron («por eso no la tocó»). Eso es lo que me lleva a decir que el arreglo es correcto pero pequeño.
- **Dónde tengo dudas:** (1) si la bolsa sin ¢ se lee como pera; nadie lo probó a ciegas; (2) si «Wallet = tarjetas» confunde a quien usa Apple Wallet; es una hipótesis mía; (3) si el «saco que promete» ante «No alcanza» es real o una lectura fina de un agente; (4) no corrí Playwright yo mismo: usé las capturas del proponente y verifiqué contra el código que las maquetas usan los tokens reales y que el `path` es lo único que cambia. Si Wilmer quiere capturas mías, se hacen en diez minutos.
- **Sesgos:** soy el mismo modelo que dibujó las variantes, escribió la propuesta y actuó de las dos personas. Tiendo a estar de acuerdo con lo que ya leí. Intenté compensarlo buscando lo que la propuesta omitió (la guía, la prueba `v734test`, que el ¢ va dibujado y no como texto, el estado «no alcanza» de r6, que C es tan angosta como el chanchito que se critica) y encontré cinco cosas, ninguna grave. También me atrae la bolsa por «distinta», igual que a los otros agentes; por eso la dejé empatada con A y no primera.
