# Frente f6 · «Tu plata»: el ícono y el nombre de la pestaña

2026-09-30 · medido sobre v7.50 · nada del repo se tocó. Maquetas y capturas en esta misma carpeta.

## 1. Qué hay hoy (medido)

**El ícono es un chanchito que no se lee como chanchito.** El spec lo pide así (6e9 B, línea 495: «con el mismo ícono del chanchito para que quien buscaba Ahorro lo encuentre»). El SVG dibuja:

- una cúpula (medio círculo de radio 7 que baja recto y cierra con esquinas redondas),
- un palito arriba (`M12 5V3`),
- dos patitas abajo (`M9 19v2 M15 19v2`).

Sin trompa, sin oreja, sin ojo, sin ranura para la moneda. Cúpula + palito arriba = **campana**. Cúpula + dos cosas colgando = **medusa** (o enchufe). La tester vio exactamente eso.

| | Hoy (casa) | Deudas (tarjeta) | Tu plata (chanchito) | Progreso (gráfico) |
|---|---|---|---|---|
| Caja del SVG | 26×26 | 26×26 | 26×26 | 26×26 |
| Lo que pinta (ancho×alto, en unidades de 24) | 18×18 | 18×13 | **14×18** | 20×16 |
| Trazo | 1.6 | 1.6 | 1.6 | 1.6 |

Es el más angosto de los cuatro (14 de ancho contra 18–20) y el único vertical: hasta la silueta desentona.

Colores (son los tokens, iguales en las cuatro pestañas): de día gris `--muted` #53596A y activa azul `--cta` #304DB5 sobre `--accent-soft` #DBE5F1; de noche `--muted` #CFD2DC y activa `--cta` #B5C6FF sobre #343F60. Letra de las pestañas 13 px. Cada pestaña mide 100,5 px de ancho a 430 y 73 px a 320. La barra mide 78,5 px de alto en los dos anchos. Nada cambia entre 430 y 320 salvo el ancho de cada pestaña.

Capturas del actual: `actual/barra-{430,320}-{light,dark}.png`, con Hoy activa `…-hoy.png`, el ícono solo `actual/icono-*.png`, la pantalla completa `actual/pantalla-*.png`.

**Un dato más que pesa:** la primera tarjeta de la pestaña («Lo que te queda») ya lleva la ilustración aprobada de una **billetera sobre una mesa** (`art('wallet')`). El chanchito aparece hasta la tercera tarjeta. El ícono de abajo (chanchito) y lo primero que se ve arriba (billetera) no coinciden.

## 2. Las tres variantes

Las tres son interfaz, no ilustración (regla 8): SVG de trazo, `viewBox 0 0 24 24`, mismo trazo 1.6, misma caja de 26 px, mismos tokens de color. **Ninguna cambia un token ni un tamaño.** Lo único que cambia es el `path` dentro de `renderNav()` (línea 1281). Las tres caben sin desborde a 430 y 320, de día y de noche (medido: `medidas.json`).

Cada carpeta trae: `maqueta.html` (tokens de la app copiados tal cual, líneas 17–32 y 115–119 de `index.html`), `barra-{430,320}-{dia,noche}.png` (Tu plata activa), `…-hoy.png` (Tu plata apagada), `maqueta-*.png` (la hoja completa con las opciones de nombre) y `app-{430,320}-{dia,noche}.png` (la app real con el ícono cambiado en memoria, sin tocar el archivo).

### A. Billetera — `a-billetera/`

- **Qué cambia:** el chanchito pasa a una billetera cerrada con su bolsillo para la moneda.
- **Por qué:** es lo mismo que ya está dibujado arriba en «Lo que te queda». El ícono y la primera tarjeta dicen lo mismo. Es el ícono que usan Apple Wallet y Google Wallet: mucha gente ya lo tiene aprendido como «mi plata».
- **Riesgo:** de lejos es otro rectángulo junto a la tarjeta de Deudas. Se distingue por la solapa arriba y el bolsillo a la derecha; a 26 px se ve (capturas), pero es el punto a mirar en iPhone.
- **Pinta:** 18×16 (como la casa y la tarjeta).
- **SVG:**
  ```
  <path d="M18 7V4H5a2 2 0 0 0 0 4h14a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6"/><path d="M15.5 12H21v4h-5.5a2 2 0 0 1 0-4z"/>
  ```

### B. Dos monedas — `b-monedas/`

- **Qué cambia:** dos monedas, una delante de otra; la de adelante lleva un «¢».
- **Por qué:** «plata» en Costa Rica se dice con monedas: es la imagen más directa de la palabra. El «¢» es la misma marca que ya llevan las monedas del tarrito (decisión de v7.31).
- **Riesgo:** dos círculos solos se leen «anillos» o «Mastercard»; el «¢» es lo que las vuelve monedas, y a 26 px es una marca de 4 unidades. De noche se sigue leyendo (captura `barra-320-noche.png`), pero es lo más fino de las tres. Ojo: la decisión de v7.31 fue «¢ solo en las monedas del tarrito»; usarlo aquí la amplía.
- **Pinta:** 20,5×13 (la más ancha y baja; como el gráfico).
- **SVG:**
  ```
  <circle cx="9" cy="14.5" r="6.5"/><path d="M14.4 8.4A6.5 6.5 0 1 1 15.6 21"/><path d="M11 12.6a2.6 2.6 0 1 0 0 3.8M9 11.5v6"/>
  ```

### C. Bolsa de plata — `c-bolsa/`

- **Qué cambia:** una bolsa amarrada arriba con un «¢» en el cuerpo.
- **Por qué:** es el dibujo de «plata» de toda la vida (caricaturas, juegos, emoji 💰). Se reconoce sin haber usado ninguna app. Es la silueta más distinta de las otras tres pestañas: no hay nada rectangular ni cuadrado que compita.
- **Riesgo:** es la más angosta (13 de ancho, igual que el chanchito de hoy) y vertical. Sin el «¢» podría leerse como una pera o un globo. Misma nota sobre el «¢» que en B.
- **Pinta:** 13×18.
- **SVG:**
  ```
  <path d="M9.5 3h5l-2 3.5h-1z"/><path d="M11.5 6.5h1c3.8 3.4 6 6.5 6 9.4A4.8 4.8 0 0 1 13.7 21h-3.4A4.8 4.8 0 0 1 5.5 15.9c0-2.9 2.2-6 6-9.4z"/><path d="M13.6 12.5a2.6 2.6 0 1 0 0 3.8M12 11.5v6"/>
  ```

### Las que probé y descarté (`comparacion/descartes-{dia,noche}.png`)

- **Mano con moneda** (la sugerencia del encargo): a 78 px se entiende; a 26 px es una mancha con una bolita arriba, se lee «persona acostada» o «persona saludando». Tres intentos (`taller/candidatos-*.png`). No la propongo.
- **Chanchito legible** (con trompa, oreja y ranura): sí se lee como chanchito a 26 px, pero es el ícono de «ahorro», y la pestaña ya no es Ahorro: dice «plata», y arriba muestra una billetera. Mantendría el desfase de hoy. Si Wilmer quiere conservar el chanchito, esta es la versión que se lee; la dejo en la lámina.
- **Billete:** se lee, pero es un rectángulo con una línea al lado de otro rectángulo con una línea (Deudas).
- **Pila de monedas:** se lee «base de datos» o «tambor».
- **Bolsillo:** se lee «escudo» o «insignia».

## 3. Prueba ciega (leé esto con la advertencia)

**Advertencia primero.** Las cinco lecturas las hice yo, el mismo modelo que dibujó los íconos y que ya sabía qué era cada uno. Eso no es una prueba ciega de verdad; el escéptico (r5) ya dijo que las personas simuladas no son evidencia, y aquí es peor, porque estoy contaminado. Lo que vale es la lámina `comparacion/ciega-26px-{dia,noche}.png`: siete íconos sin nombre, en orden barajado (1 monedas, 2 casa, 3 bolsa, 4 gráfico, 5 billetera, 6 tarjeta, 7 el actual), a tamaño real. **Protocolo para 5 personas reales (2 minutos):** mostrar la lámina en el iPhone, preguntar «¿qué es cada dibujito?», anotar la primera palabra. Un ícono pasa si 4 de 5 dicen «plata», «dinero», «monedas», «billetera» o «bolsa de plata». Con la de 60 años, además: «¿cuál tocarías para ver cuánta plata te queda este mes?».

Lo que yo leí, en cinco pasadas con distintos encuadres (26 px de día, 26 px de noche, 78 px, la barra completa a 320 con Hoy activa, y la descripción en palabras sin ver el dibujo):

| Ícono | Pasada 1 (26 px día) | 2 (26 px noche) | 3 (78 px) | 4 (barra 320, apagado) | 5 (solo descrito en palabras) | Lecturas «plata» |
|---|---|---|---|---|---|---|
| Actual | campana | enchufe | campana / medusa | campana | «cúpula con palito arriba y dos patitas»: campana, sombrero | **0 de 5** |
| A billetera | billetera | billetera | billetera | billetera (se distingue de la tarjeta por la solapa) | «rectángulo con solapa arriba y bolsillito con moneda»: billetera | 5 de 5 |
| B monedas | monedas | monedas | monedas con ¢ | dos círculos, monedas | «dos círculos, uno delante, con una c cruzada»: monedas o anillos | 4 de 5 |
| C bolsa | bolsa de plata | bolsa de plata | bolsa de plata | bolsa | «forma de gota con nudo arriba y una c cruzada»: bolsa de plata o pera | 4 de 5 |

Tomalo como «yo no encontré una lectura equivocada obvia en A, y una posible en B y C». Nada más.

## 4. El nombre: ¿«Tu plata» ayuda o estorba?

**Lo medido en m2 y su verificación:**

- El ahorro de emergencia tiene 4 nombres («ahorro de emergencia», «ahorro / tu ahorro / tus ahorros», «apartá para imprevistos», «colchón» en 5 logros), se menciona en unas 20 claves y solo se explica en 2 pantallas (paso 3 de Armá tu plan y Hoy, y Hoy no le sale a la persona nueva).
- «Ahorrar» también quiere decir «pagar menos intereses» en 12 claves. «Apartar» sirve para el ahorro y para los gastos del año en la misma pestaña.
- «Plata» sale 21 veces en el diccionario en español y siempre quiere decir dinero en general («Me cayó plata extra», «la plata del mes no alcanza», «para que la plata alcance», «tranquilidad con tu plata»). Nunca quiere decir «ahorro».
- El nombre de la pestaña es también el título grande de la pantalla (`t('tab_savings')` en el `h1`, línea 1407) y sale en el recordatorio del día de pago («seguí la lista de Tu plata», `rem_pay_desc`).

**Lo que eso dice:** el nombre «Tu plata» es el que menos problemas tiene de toda la pestaña. Es la palabra tica, es la más ancha (abarca lo que te queda, el orden cuando te pagan, el ahorro, los gastos del año y el aguinaldo) y ya se usa en el mismo sentido en el resto de la app. **El que estorba es el ícono:** un chanchito (= ahorro, una de las cuatro cosas de la pestaña, y la que tiene 4 nombres) debajo de la palabra «plata» (= todo). Con la tester, el ícono ni siquiera llegó a leerse como chanchito; pero aunque se leyera, estaría diciendo «ahorro» donde el nombre dice «plata».

Las cuatro opciones, con el ancho del texto a 13 px (medido en las maquetas; la pestaña mide 73 px a 320):

| Nombre | Ancho del texto | Palabras en pantalla (pestaña + título) | Qué le hace a la app |
|---|---|---|---|
| **Tu plata** (hoy) | 48,9 px | 2 + 2 = 4 | Es la única pestaña con «Tu» (las otras: Hoy, Deudas, Progreso). Único texto que cambiaría: ninguno. |
| **Plata** | 31,1 px | 1 + 1 = 2 | Calza con el patrón de las otras tres (un sustantivo, sin posesivo). Cambia el título de la pantalla y `rem_pay_desc` («la lista de Plata» suena raro; habría que decir «la lista de la pestaña Plata» o reescribir). El inglés queda «Money» igual. |
| **Mi plata** | 48,4 px | 2 + 2 = 4 | Rompe la voz: la app le habla a la persona de vos («Tu plan», «Tus deudas»); la primera persona se usa solo en botones de cosas que la persona hizo («Ya pagué», «Agregué», «Usé»). Una pestaña es un lugar, no una acción. No lo recomiendo, pero lo dejo medido. |
| **Mes** | 25,3 px | 1 + 1 = 2 | Se cruza con Hoy: según el spec, Hoy contesta «¿Qué hago este mes?» y ahí está «Pagos de este mes». Una pestaña «Mes» junto a «Hoy» pregunta por sí sola «¿y cuál es la diferencia?». El ahorro y el aguinaldo tampoco son «del mes». No lo recomiendo. |

Hay una decisión previa que pesa más que el nombre: qué ícono. Con A (billetera) o C (bolsa), «Tu plata» y «Plata» se leen igual de bien; con B (monedas), «Plata» y monedas se refuerzan («plata» = monedas). Si Wilmer prefiere que las cuatro pestañas suenen parejas, «Plata»; si prefiere no tocar ningún texto ni el recordatorio, «Tu plata». **No elijo por él.**

Sobre los 4 nombres del ahorro: no se arreglan con el nombre de la pestaña. Eso es del frente de «un nombre por cosa» (LEEME §4.3). Lo único que este frente pide es que el ícono deje de nombrar el ahorro.

## 5. Qué necesita spec y aprobación

| Cambio | ¿Spec antes? | ¿Aprueba Wilmer? | ¿Mueve el diseño (tokens, tamaños)? |
|---|---|---|---|
| Ícono nuevo (A, B o C) | Sí: la línea 495 de 6e9 B dice «el mismo ícono del chanchito». Hay que cambiarla y decir por qué. | Sí (cambio visual). | No: mismo trazo 1.6, misma caja 26 px, mismos tokens. |
| El «¢» dentro del ícono (B y C) | Sí: amplía la decisión de v7.31 («¢ solo en las monedas del tarrito»). | Sí. | No. |
| Nombre «Plata» | Sí: §1 del spec y 6e9 B nombran la pestaña. | Sí. | No. Cambia `tab_savings` en ES (EN queda «Money») y `rem_pay_desc`. |
| Nombre «Mi plata» o «Mes» | Sí. | Sí. | No. |
| Código | `renderNav()`, un `path`; `sw.js` sube el caché; correr `botonestest.py`, `margenestest.py`, `invariantes.py` (paridad ES/EN si cambia el nombre). | — | — |

Palabras antes/después: con el ícono solo, 0 palabras cambian. Con «Plata», −2 palabras en pantalla (pestaña y título) y una frase del recordatorio reescrita.

## 6. Archivos

```
f6-tu-plata/
  1-propuesta.md                 este informe
  medir_actual.py                mide y captura el ícono de hoy en la app real
  gen.py                         genera maquetas, capturas, láminas y medidas.json
  medidas.json                   caja, trazo y ancho de texto de cada variante × 430/320 × día/noche
  actual/                        barra, ícono y pantalla de hoy (430 y 320, día y noche, activa y apagada)
  a-billetera/  b-monedas/  c-bolsa/
                                 maqueta.html + barra-*.png + maqueta-*.png + app-*.png (app real, en memoria)
  comparacion/                   ciega-26px / ciega-78px (sin nombres, para 5 personas) y descartes
  taller/                        las 20 pruebas de dibujo, para ver por qué se descartó cada una
```

## Cómo llegué aquí

- **Supuse** que la lectura de la tester («medusa o campana») viene de la forma y no de la vista: con anteojos leyó una forma coherente, solo que la forma no es un chanchito. Lo confirma que el SVG no tiene ningún rasgo de cerdo.
- **Pesé más** que el ícono coincida con lo primero que se ve en la pestaña (la billetera de «Lo que te queda») y con la palabra «plata», que la continuidad con «Ahorro» que pedía el spec en v7.34. Ese pedido tenía sentido para quien ya usaba la app en septiembre; la beta todavía no empieza.
- **Cambié una sugerencia del encargo:** la mano con moneda no funciona a 26 px con trazo 1.6 (tres intentos en `taller/`). La reemplacé por la bolsa de plata, que sí se lee. Está documentado, no escondido.
- **Dudas:** (1) la prueba ciega es mía y estoy contaminado; la de verdad son 5 personas con la lámina `ciega-26px`; (2) todo se midió en Chromium con otra letra que la del iPhone: el ancho de los textos varía unos píxeles en SF; (3) el «¢» a 26 px en pantalla Retina de iPhone se ve más fino que en estas capturas a 3×; hay que mirarlo en el teléfono; (4) la billetera junto a la tarjeta de Deudas es el riesgo real de A y solo se juzga en el iPhone.
- **Sesgos:** yo escribí «Tu plata» en v7.34, así que me inclino a defender el nombre y culpar al ícono. Los números de m2 apoyan eso, pero tenelo en cuenta. También tiendo a preferir íconos de bibliotecas conocidas (billetera tipo Wallet) porque los he visto miles de veces; la tester no.
