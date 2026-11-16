# Revisión · la cuenta de la v7.80 construida (spec 6u) · 29 oct 2026

Revisión (xhigh), solo lectura. Pedido de App por la directora (relay de las 03:42:30Z).

- Código: `proto/v780-wip` @ 83a5c65c, `app/index.html`.
- Spec: 6u en `docs/HOMECOMING-v7-SPEC.md` del mismo commit (B0 a B9, 80-Q1 a 80-Q10).
- Prueba independiente: `origin/proto/v780-pruebas` @ 80ae809e, `pruebas/v780test.py` (13 casos).
- Después llegó `proto/v780-wip` @ 52f06863, con los 4 commits que faltaban. También lo revisé (sección «52f06863», abajo).

## La respuesta

**En 52f06863 la cuenta sigue bien.** Los 4 commits nuevos no tocan ninguna función de la cuenta. Con la prueba al día pasan 12 de los 13 casos; el que queda es el mismo punto de hojas de c11.

**En 83a5c65c, ninguna de las 8 fallas de la prueba es un error de la cuenta.** Todas son la prueba leyendo la pantalla como decía el spec antes de 80-Q1 a 80-Q10, más una cosa que el spec no dice.

Lo comprobé así:

1. Hice una copia de la prueba con esas lecturas al día. Solo cambié cómo lee la pantalla; el modelo de la cuenta (B0 a B9) quedó igual.
2. Con esa copia pasan 7 de los 8 casos. Queda un solo punto, en c11, y es de hojas: el spec no dice a dónde vuelve la persona después de «Quitar» un gasto.
3. Para ver que la copia no quedó ciega, le metí a la app 4 errores a propósito. La copia vio los 4.

Mi lectura del código dice lo mismo. bgState, leftNow, dayAmount, shPerDay, proQuin (B9), bgSave, bgBoot, cleanPro y la fila #bgMore con el total de «Tu mes» hacen lo que dice 6u. Con todo junto (deudas a medias, ahorro a medias, gasto del año, X < 0, «Otros» y la quincena), Tu plata, Tu mes, Hoy y «Por día» dan el mismo «Lo que te queda».

Nada bloquea. No hay nada que convenga arreglar en la cuenta. Hay 6 notas abajo, ninguna de la cuenta.

## Las 8 fallas, una por una

| Caso | Lo que falló | Por qué | Clase |
|---|---|---|---|
| c02 · 500 estados | El total de «Tu mes», en 64 estados | 80-Q1. Con `free ≥ 0` y `free − G < 0`, el total dice «Lo que te queda −₡x». La prueba espera el monto sin «−». Los 64 son justo los estados que la cobertura cuenta como «queda negativo con free positivo». | Lectura vieja |
| c02 | La tarjeta, en 128 estados | 80-Q6. En B0 la tarjeta trae su título y la puerta. La prueba espera solo la puerta. Los 128 son justo los estados B0. | Lectura vieja |
| c02 | Las cajitas, en 289 lecturas | 80-Q8. Una cajita que se pasó dice «−{x} te pasaste», sin «de {a_i}». La prueba exige «de {a_i}». | Lectura vieja |
| c02 | Las barritas, en 150 lecturas | Pasa con un grupo sin monto y sin gastos. Ahí la línea de abajo de la cajita queda vacía, y el lector genérico de la prueba toma esa caja vacía como la barrita: lee 1 en vez de 0. Con el contrato del 29 oct (`.bg-b > i`), el relleno mide 0. | Lectura vieja |
| c03 · fijos | 8 estados | 80-Q8 en 7 de ellos y 80-Q1 en «tele». El octavo, «sin monto sin gastos», es la barrita de arriba. | Lectura vieja |
| c05 · días de pago | 4 recorridos | Es solo 80-Q8, desde el día en que Gustitos se pasa. La falla no cae en los días de pago: cada clave lleva el nombre del día de pago donde arranca el recorrido. | Lectura vieja |
| c06 · dos números | 18 claves | 80-Q6 en 6 estados (2 claves cada uno). Lo demás es 80-Q9: los nombres ahora son campos, así que la prueba los cuenta como montos. Así «escribí en el primer campo» escribe en el nombre de Casa, y la suma no se mueve. | Lectura vieja |
| c07 · datos que llegan | 3 claves | «El bueno dibuja la tarjeta» es la maqueta con Gustitos −₡8,900 (80-Q8). «Ejemplo es B0» es 80-Q6. «HTML en la hoja de montos» es 80-Q9: el nombre está en el valor del campo, no en el texto. El caso no guarda el detalle; lo infiero porque con la copia al día pasa. | Lectura vieja |
| c08 · pantalla | 2 claves | 80-Q6 y 80-Q8. | Lectura vieja |
| c11 · hojas | Se cayó en «Color de {grupo}» | 80-Q10. Cada color es un botón con el círculo y el nombre, y ya no es cuadrado. La prueba buscaba botones redondos de 40 a 64 px, no encontró ninguno y el toque se quedó esperando. Con el contrato del 29 oct (`[data-action="bg-c"]`, `.bg-ci`) corre entero. | Lectura vieja |
| c11, con la copia | 1 de 104 claves: «Quitar cierra la hoja» | La hoja vuelve a la lista de donde vino, porque es una pila. La lista ya no trae el gasto de ₡12,000 y Casa baja a s = ₡205,000. El spec no dice si la hoja se cierra o vuelve. | Supuesto de la prueba |
| c13 · sin tarjeta | 4 claves | 80-Q1, igual que en c02 («gasto pasa» y «en inglés y dólares»). | Lectura vieja |

App dijo que había dos arreglos suyos: B3 al abrir y el botón redondo. El botón redondo es la caída de c11. Lo de B3 al abrir pasa en la prueba original: `ok_subida_los_gastos_se_pasan` da verdadero.

## Qué cambié en la copia de la prueba

Está en `v780-pruebas/construido/parche_80q.py`. Cada cambio reemplaza un texto que aparece las veces dichas; si no, para.

- **80-Q1.** El total de «Tu mes» se espera como `−{x}` cuando `free ≥ 0`, con el rótulo «Lo que te queda». Con `free < 0` se espera «No alcanza por {G − free}».
- **80-Q6.** En B0, la tarjeta dice el título y después «Repartí lo básico en grupos ›».
- **80-Q8.** Con `r_i < 0`, la cajita no lleva «de {a_i}». Con `r_i ≥ 0`, sí.
- **Barritas.** Se leen por el contrato: `.bg-b > i` en cada cajita y `#bgCard .bg-big` en la grande.
- **80-Q9.** Los montos son los campos con `data-amt` y los nombres, los otros. Se lee también el nombre de fábrica (el `placeholder`).
- **80-Q10.** Los círculos son `[data-action="bg-c"] .bg-ci`. El borde de 3 px se acepta también como `outline` (abajo, nota 4).

Ninguna de estas líneas toca el modelo `modelo()` ni `quincena()` de la prueba.

## Los 4 errores puestos a propósito

Archivo: `mutantes_app.py`. Cada uno es una copia de la app con un solo cambio. Corrí c03 y c13 con la copia de la prueba.

| Error | Qué cambia | La copia de la prueba |
|---|---|---|
| `queda_sin_G` | «Lo que te queda» sin restar G | Falla c03 y c13 (queda, Hoy, «Por día», Tu mes) |
| `total_sin_signo` | El total de «Tu mes» sin «−», como antes de 80-Q1 | Falla c03 («tele») y c13 |
| `cajita_con_de` | La cajita que se pasó vuelve a decir «de {a_i}» | Falla c03 (7 estados) |
| `barrita_a0_llena` | Un grupo sin monto y sin gastos con la barrita llena | Falla c03 («sin monto sin gastos») |

Los tres cambios de lectura que más pesan (80-Q1, 80-Q8 y las barritas) siguen viendo el error que tapan.

## Lo que medí aparte (sonda `sonda_cuadra780.py`)

Reloj: 28 oct 2026, 10:00, Costa Rica. Pago el 30.

**Todo junto.** Lo básico ₡400,000. Casa ₡200,000, Comida ₡100,000, Pasajes ₡50,000, Familia ₡30,000, Gustitos ₡20,000. Gastos en el período: Casa ₡200,000, Comida ₡150,000, Gustitos ₡60,000 y «Otros» ₡30,000. Uno del 29 sep y otro del 29 oct quedan fuera.

- `bgState`: M ₡400,000, Sg ₡410,000, X −₡10,000, O ₡30,000, G = máx(0, 410,000 − 400,000) + 30,000 = ₡40,000.
- `free` ₡362,500. «Lo que te queda» ₡322,500, igual en la tarjeta, el total de «Tu mes», Hoy y la hoja de «Por día».
- «Por día» ₡10,700. Es ⌊322,500 ÷ 30⌋ bajado a cientos.
- Las filas de «Tu mes» suman ₡322,500, con #bgMore «Otros y lo que te pasaste −₡40,000» justo encima del total.
- La tarjeta dice «−₡10,000 · te pasaste de ₡400,000». Comida dice «−₡50,000 te pasaste» y Gustitos «−₡40,000 te pasaste».
- La quincena (B9), segunda mitad desde el 16: eh = ₡200,000, Sgh = ₡210,000, Oh = ₡30,000, Gh = ₡40,000. q1 + q2 = ₡362,500 = free. La mitad de hoy queda en ₡136,250.
- 0 errores de consola.

**Sin pasarse** (sin la comida del 20): G = ₡30,000 y «Lo que te queda» ₡332,500 en todas las pantallas.

**Dólares (B8).** `bgSave` con 3 grupos de $100.40 guarda $100 en cada uno y lo básico queda en $300, con `ok` verdadero. Con $850.50 guarda $851.

**Céntimos en Ajustes.** Lo básico ₡400,000.40 y grupos que suman ₡400,000: `ok` da verdadero, porque `monthParts` redondea lo básico. Todas las pantallas usan el número redondeado (nota 3).

## Lectura del código (líneas de `app/index.html` @ 83a5c65c)

- **bgState (2198).** `ok` exige pfReady, grupos guardados, Σa > 0 y Σa = ess (B0, B1b). El período es `paydays().last` ≤ d ≤ hoy (B4). M = Σa; X = M − Sg; G = máx(0, Sg − M) + O, y 0 sin `ok` (B1d). Cada grupo trae s y r = a − s.
- **leftNow (2201).** `freeCash() − G`. Lo usan Tu plata (`moneyTop`, 2297), Hoy (1927), `dayAmount` (2135) y `shPerDay` (2137) (B7).
- **El total de «Tu mes» (2329).** El rótulo mira `free`. El monto es `pfSigned(LN)` si free ≥ 0 y `money(−LN)` si free < 0 (80-Q1).
- **proQuin (2155).** `Gh = ok ? máx(0, Bh − eh) + Qh : 0`, con lo anotado desde el 1 o el 16 (B9). Resta solo en la mitad de hoy.
- **bgSave (2203).** Redondea cada grupo, no guarda si la suma da 0 y escribe `S.essentials = Σa` (B8, 3 Sí).
- **bgBoot (2187).** Corre justo después de `load()` (3847). Pasa los `k` de la v7.70, descarta los demás y limpia `grp` sin descartarlo si los montos están en 0 (B3, B1c, 80-Q4).
- **cleanPro y bgGrpClean (2148, 2189).** De un archivo: los 5 id una vez, `a` entero en [0, 10¹²), `c` de la paleta y Σa > 0. Si no, `grp` se descarta entero. Un nombre con `<` o `>` queda vacío (B1, 80-Q3, 80-Q4).

## Notas (ninguna de la cuenta; ninguna bloquea)

1. **Dos frases para el mismo número.** Con la tele de B7, la tarjeta de arriba dice «No alcanza por ₡50,000» y el total de «Tu mes» dice «Lo que te queda −₡50,000». Las dos siguen el spec (B7 y 80-Q1). Para alguien sin educación financiera pueden leerse como dos cosas distintas. Es una decisión de quien construye, así que Wilmer la puede cambiar. Conviene que la vea en las fotos.
2. **bgSave con un nombre que trae `<` o `>`.** Deja el nombre que había, no el vacío que dice 80-Q3. Solo pasa si se llama a `bgSave` directo. La hoja guarda el nombre ya sin esos signos, así que la persona no llega ahí. En el campo sí se siguen viendo mientras se escribe. Esto lo leí en el código; no lo medí en pantalla.
3. **Céntimos en Ajustes.** `S.essentials` queda en ₡400,000.40 mientras todo se calcula con ₡400,000. Es coherente. Es la misma regla de redondeo que ya tenía `monthParts`.
4. **El círculo de «Color de {grupo}».** Mide 40 px y el marcado es un `outline` de 3 px con 2 px de aire. 80-Q10 dice círculo de 48 px y borde de 3 px. Es de pantalla. Sigue igual en 52f06863.
5. **El nombre de fábrica en «Cuánto va a cada grupo».** Se ve como `placeholder` (el campo está vacío). 80-Q9 dice «con el nombre escrito (o el de fábrica)». No medí el color del placeholder. Wilmer lo ve en las fotos.
6. **«Quitar» vuelve a la lista.** Ver c11 arriba. La lista y la tarjeta quedan bien. Si se quiere que la hoja se cierre, hay que decirlo en el spec.

## 52f06863 (los 4 commits que faltaban)

**Las dos tandas no chocan.** El relay dice «1A 2B 3B 4Sí» y el spec 6u.1 decía «1A 2B 3Sí 4B». Son dos tandas distintas:

- **00:27:32Z (hilo de App), las reglas de la cuenta:** «1A 2B 3Sí 4B». Sigue igual en 6u.1.
- **03:38:12Z (página «Textos de la v7.80»):** «1A 2B 3B 4Sí». Ahí, 1 es el título, 2 la barrita rayada, 3 el nombre de la fila nueva y 4 los textos. 52f06863 la agrega a 6u.1.

**Qué cambió en `app/index.html`** (8 líneas; lo leí entero en el diff):

- 2 líneas de CSS para la barrita rayada.
- Un texto nuevo, `bg_over_row`, en ES y EN. No se quitó ni se cambió ningún otro.
- `bgB` recibe un tercer dato, «se pasó» (`s > a`). Lo pasan la cajita y la hoja del grupo.
- El nombre de la fila #bgMore elige entre `bg_more_row`, `bg_other` y `bg_over_row`.

No cambian bgState, leftNow, dayAmount, shPerDay, proQuin, bgSave, bgBoot, cleanPro ni el total de «Tu mes». El ancho del relleno sigue siendo `s_i ÷ a_i`.

**Lo que medí sobre 52f06863:**

- **La prueba al día, los 13 casos.** Pasan 12. En c11 queda el mismo punto de «Quitar». A la copia le agregué las lecturas de 2B y 3B (`parche_2b3b.py`):
  - 2B: la barrita va rayada si y solo si `r_i < 0`, o si `a_i = 0` con gastos. El color se lee del degradado.
  - 3B: el nombre de la fila sale de `O` y de `G − O = máx(0, Sg − M)`.
- **Que esas dos lecturas no estén ciegas.** Con la app de 83a5c65c (sin rayas y siempre con el nombre largo), la misma copia falla:
  - Al menos 8 barritas que se pasaron no van rayadas.
  - En al menos 8 estados la fila tiene el nombre largo donde va «Otros» (7) o «Lo que te pasaste» (1).
  - Digo «al menos» porque la prueba guarda solo las 3 primeras diferencias de cada estado.
- **La sonda de todas las pantallas.** Da los mismos números que en 83a5c65c en todos los campos: bgState, free, «Lo que te queda», «Por día», las partes del mes, la quincena, la tarjeta, el total, Hoy y la hoja de «Por día».
- **La fila de 3B (`sonda_3b.py`), en ES y EN:**

| Caso | O | G − O | La fila dice |
|---|---|---|---|
| Los dos | ₡30,000 | ₡10,000 | «Otros y lo que te pasaste −₡40,000» |
| Solo «Otros» (Gustitos se pasó, el total no) | ₡30,000 | 0 | «Otros −₡30,000» |
| Solo te pasaste | 0 | ₡10,000 | «Lo que te pasaste −₡10,000» |
| Sg = M justo, sin «Otros» | 0 | 0 | No sale la fila (G = 0) |
| Sg = M justo, con «Otros» de ₡5,000 | ₡5,000 | 0 | «Otros −₡5,000» |

En los 10 casos «Lo que te queda» es `free − G` y no hay errores de consola.

## La prueba independiente necesita ponerse al día

La prueba se escribió desde el spec de 7d08c17f, antes de 80-Q1 a 80-Q10. Por la regla 12, la actualiza quien la escribió, desde el texto de 6u. Mi copia es para revisar, no para subir. La lista de arriba («Qué cambié en la copia de la prueba») sirve de guía. Además, el spec puede decir a dónde vuelve «Quitar».

## Archivos

En `/mnt/project-files/revision/v780-pruebas/construido/` (ver su `LEEME.md`):

- `sonda_cuadra780.py`, `parche_80q.py`, `parche_2b3b.py`, `mutantes_app.py`, `sonda_quitar.py`, `sonda_3b.py`;
- `salidas/`:
  - 83a5c65c: `prueba_original_83a5.json` (13 casos), `prueba_al_dia_83a5.json` (8 casos), `mutantes.json`, `cuadra_83a5.json`, `quitar_83a5.json`;
  - 52f06863: `prueba_al_dia_52f0.json` (13 casos), `control_2b3b_sobre_83a5.json`, `cuadra_52f0.json`, `fila_3b_52f0.json`.

## Cómo llegué aquí

- Supuse que la prueba original mide bien lo que su spec decía. Por eso cada falla la expliqué con un cambio concreto del spec (80-Q1 a 80-Q10 y el contrato del 29 oct), no con «es la prueba».
- Lo que más pesé es la corrida de la copia al día y los 4 errores puestos a propósito. Los números que cuadran exacto con la cobertura (64 y 128) son evidencia aparte.
- Dudas:
  - En c07 el caso no guarda el detalle de la falla. Que sea 80-Q8 y 80-Q6 lo infiero porque con la copia pasa.
  - Para 52f06863 me apoyé en el diff (8 líneas) y en correr todo otra vez. No volví a leer cada función entera.
  - Todo corrió en Chromium del contenedor, no en el iPhone.
  - En la copia de la prueba, aceptar el `outline` como borde es una lectura mía de 80-Q10.
- Sesgo posible: yo revisé la cuenta dos veces antes (R3 y R4). Puedo tender a ver bien lo que ya había visto. Por eso me apoyé en la prueba de otro y en los errores puestos a propósito, no solo en mi lectura.

## Fuentes

- Código y spec: `proto/v780-wip` @ 83a5c65c y @ 52f06863 (repositorio del proyecto). Fuente primaria.
- Prueba independiente: `origin/proto/v780-pruebas` @ 80ae809e. La escribió otro desde el spec de 7d08c17f, sin ver el código. Es buena para la cuenta y vieja para la pantalla (antes de 80-Q).
- La página «Textos de la v7.80» (artefacto del proyecto, versión del 29 oct 03:03Z). La escribió App y sus opciones B están pintadas, no construidas. La usé solo para saber qué preguntaba cada número.
- Los relays de la directora (03:42:30Z y 04:14:40Z) y el mensaje de Wilmer de las 03:38:12Z que trae adjunto.
