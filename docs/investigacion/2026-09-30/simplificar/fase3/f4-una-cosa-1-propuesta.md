# Frente 4 · «Una cosa grande por pantalla» — propuesta (Hoy, Progreso, elegir camino)

2026-09-30 · medido sobre v7.50 con el ejemplo **«Tarjeta cara»** (el que vio la tester donde los dos caminos difieren) y, para comparar, «Tarjeta, préstamo y carro». Nada del repo se tocó. Todo lo de aquí es propuesta: **va al spec y lo aprobás vos antes de que exista código.**

Carpeta: `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/simplificar3/f4-una-cosa/`

- `0-antes/` — capturas de la app real (430×932 y 320×568, día y noche) y `medidas.json` con el texto exacto de cada pantalla.
- `<variante>/index.html` + `430-dia-abrir.png`, `430-dia-todo.png`, `320-dia-*.png`, `*-noche-*.png` — nueve maquetas, tres por pantalla.
- `_comun/app.css` — el CSS de la app copiado tal cual (tokens incluidos). `_comun/mock.css` — lo único que las maquetas cambian, con comentario por regla. `_comun/arte.js` — arte aprobado copiado de la app (nada dibujado nuevo).
- `medidas-despues.json`, `generar.py`, `capturar.py`, `capturar_antes.py`.

La regla para juzgar es la tuya: **intuitivo = saber qué hacer sin leer.** Por eso cada variante contesta cuatro preguntas: qué es lo único grande, qué acción única va debajo, qué queda a un toque (y cómo se ve esa puerta), y qué se elimina.

---

## 0. Qué hay hoy (medido, no opinión)

| Pantalla (Tarjeta cara) | Palabras | A la vista al abrir, 430 / 320 | Número grande visible, 430 / 320 | Alto en pantallas, 430 / 320 |
|---|---:|---:|---|---:|
| Hoy | 171 | 76 / 34 | «1,268 h» y «₡93,750» (dos grandes compiten) / **ninguno** | 1,9 / 3,8 |
| Progreso | 568 | 74 / 15 | «137 h» / «137 h» (con 15 palabras) | 3,4 / 5,9 |
| Elegir camino (paso 4) | 178 | 172 / 86 | ninguno | 1,2 / 2,5 |

Con «Tarjeta, préstamo y carro»: Hoy 158, Progreso 472, camino 164 (m1 midió 159/177, 453/467 y 164; calza). Cifras a la vista al abrir Hoy a 430: **13**. La puerta «Ver de dónde sale ›» mide 15 px azul en Hoy y 13 px gris en Tu plata; el «¿Qué es?» de camino, 11 px gris (r4).

Dos cosas que vi al capturar y que no son de este frente, pero conviene que sepás:
- En **«Tarjeta cara», el paso 4 marca «Sugerido» en «La más cara» pero deja seleccionada «La más pequeña»** (el plan de ejemplo ya venía con bola de nieve, y v7.27 arranca con el camino que ya tenías). El botón dice «Seguir con «La más pequeña primero»» debajo de una sugerencia que dice lo contrario. Confunde.
- A **320 px la lista «Pagos de este mes» parte los nombres letra por letra** («Présta / mo / familiar») en la app real (`0-antes/hoy-cards-320-dia-todo.png`). Viene de `overflow-wrap:anywhere` de v7.25 más el botón «Ya pagué» en la misma fila. `hoy-C` lo hereda porque usa la misma lista.

---

## 1. La puerta: una sola forma para toda la app

Antes de las variantes, una decisión que las atraviesa. Hoy hay tres aspectos distintos para «tocá aquí y ves más». Propongo **uno**:

- Una fila al pie de la tarjeta: texto de **16 px (1rem), peso 650, color `--accent`**, flecha «›» a la derecha, **44 px de alto mínimo**, y **toda la tarjeta se toca** (como ya hace `card-tap`).
- El texto dice **qué hay detrás**, no «más»: «Ver de dónde sale», «Ver deuda por deuda», «Ver los 4 pagos del mes», «Ver el álbum», «Ver los 18 pagos».
- Opcional, una segunda línea gris de 15 px con el dato corto («2 ya pagados», «9 de 26 stickers»).

**Es cambio de diseño que aprobás vos:** sube `.card-link` de 15 a 16 px, cambia el «Ver de dónde sale ›» gris de 13 px de Tu plata al mismo estilo, y reemplaza el «¿Qué es?» de 11 px. No cambia ningún token. Contraste (calculado con los valores de los tokens): `--accent` sobre `--card` da 6.9:1 de día y 8.1:1 de noche; sobre la tarjeta azul de «Lo que sigue» (`--accent-soft`), 5.8:1 y 6.2:1. Todos pasan 4,5:1; los de la tarjeta azul no llegan a 7:1, lo recomendado para vista mayor (r1).

Por qué: NN/g (revelación progresiva) dice que la puerta tiene que verse y decir qué hay detrás; r4 midió que la puerta más chica de la app está en la pantalla que más querés arreglar. Para una persona de 60 con anteojos, 11–13 px casi no existe (r1).

---

## 2. Hoy

Contexto: la tester no supo que la pantalla seguía; a 320 no se ve ningún número grande; 13 cifras compiten; Hoy tiene lo mismo el día 1 y el día 365 (r6). Las tres variantes comparten: sale «Hoy es miércoles 30 de septiembre» (el teléfono ya lo dice), sale la pista de 30 palabras del calendario (se va dentro de la hoja de recordatorios), «Tus próximos pasos» solo aparece cuando falta algo de la configuración (gastos básicos, ahorro, tasa) y con **un** paso, no tres, y el consejo del día sigue saliendo solo después de pagar, como hoy. «¿Cómo funciona esta pantalla?» no está en las maquetas: es del frente de primer uso; lo que se decida ahí se pone encima.

### Hoy A · «Primero el pago»
**Qué cambia en una línea:** lo grande es **el pago que sigue**; horas y plata quedan en dos tarjetas compactas con puerta; la lista del mes queda a un toque.

Textos exactos:
```
Hola
LO QUE SIGUE
₡40,000                          ← .big (la clase que ya existe)
Préstamo familiar
Vence el 22
[ Ya pagué ]                     ← botón ancho, el único
Ver los 4 pagos del mes ›
2 ya pagados

TU DEUDA, EN HORAS DE TU TRABAJO
1,268 h · 137 ya en casa         ← 16 px negrita, no compite
Ver deuda por deuda ›

HASTA QUE TE PAGUEN
Te quedan ₡93,750 hasta el 15
Ver de dónde sale ›
```
- Acción única: «Ya pagué» del pago que sigue. «Me cayó plata extra» pasa dentro de «Ver los 4 pagos del mes» (y sigue en Deudas). Es ocasional; no es de «casi todos, todos los días».
- A un toque: la lista del mes con sus «Ya pagué» por fila, el recordatorio de calendario, las 14 cifras de «Hasta que te paguen», la deuda por deuda.
- Se elimina de Hoy: la fecha, «₡8,795,300 · a ₡6,936 la hora» (queda en la hoja de deuda por deuda), «Libres después de lo básico, deudas, ahorro y gastos del año» (queda en la hoja), la pista del calendario.
- Cuando todo está pagado, la tarjeta grande dice «Todo lo de este mes está pagado» con «Nada más hasta que te paguen el 15» (textos que ya existen).
- Palabras: **171 → 56**. A 320 se ven 41 (antes 34) **y el número grande sí se ve** (antes ninguno). Cifras al abrir a 430: 13 → 8. Alto: 1,9 → 1,0 pantallas (3,8 → 1,7 a 320).
- Riesgo (r4): la lista del mes deja de estar a la vista. Para la hija de la tester, con «MUCHOS» de tasa cero, la lista es lo que usa el día de pago; queda a un toque con una puerta de 16 px que dice cuántos pagos hay y cuántos van. Si eso te preocupa, C la deja a la vista.

### Hoy B · «Primero las horas»
**Qué cambia en una línea:** lo grande son **las horas** (la idea del producto), con una referencia para que el número no quede solo; el pago que sigue va justo debajo con su botón.

Textos exactos:
```
Hola
TU DEUDA, EN HORAS DE TU TRABAJO
1,268 h
Son unos 7 meses de trabajo. Ya trajiste 137 h a casa.   ← referencia (1,268 ÷ 173)
Ver deuda por deuda ›

LO QUE SIGUE
Préstamo familiar · ₡40,000
Vence el 22.
[ Ya pagué ]
Ver los 4 pagos del mes ›
2 ya pagados

Te quedan ₡93,750 hasta el 15
Ver de dónde sale ›
```
- Acción única: «Ya pagué». Igual que A en lo demás.
- La referencia «unos 7 meses de trabajo» es lo que Peters (2009) encontró que ayuda a quien maneja poco los números: una marca junto al número, no un párrafo. Es texto nuevo; va al spec. Para quien vive de una renta (la tester), «horas de tu trabajo» sigue sin referencia propia: eso lo resuelve el frente de nombres o el de primer uso, no este.
- Palabras: **171 → 60**. A 320: 37 visibles y «1,268 h» grande a la vista. Cifras al abrir: 13 → 9. Alto: 1,0 / 1,7.
- Riesgo: la acción queda segunda. Si abrís para pagar, bajás la vista una tarjeta. Para la hija de la tester (que quiere que el teléfono le diga qué hacer), A o C son más directas; para quien abre a «ver cómo voy», B.

### Hoy C · «Solo el pago» (la más corta)
**Qué cambia en una línea:** Hoy es **el pago que sigue y la lista del mes, nada más**; horas y plata no se repiten aquí porque ya viven en Deudas, Progreso y Tu plata (m2 las contó repetidas).

Textos exactos:
```
Hola
LO QUE SIGUE
₡40,000
Préstamo familiar
Vence el 22
[ Ya pagué ]

Pagos de este mes
Préstamo de la cooperativa ›  pagado el 8    ₡55,000  ✓
Tarjeta principal ›           pagado el 12   ₡230,000 ✓
Préstamo familiar ›           vence el 22    ₡40,000  [Ya pagué]
Préstamo personal ›           vence el 27    ₡95,000  [Ya pagué]
Recordatorios en el calendario ›
```
- Acción única: «Ya pagué». La lista queda a la vista (respeta r4: lo que casi todos usan no se esconde).
- Se elimina de Hoy: la tarjeta de horas, «Hasta que te paguen», la fecha, la pista del calendario. Las horas siguen en Deudas («Son 1,268 horas de tu trabajo») y en Progreso; «Lo que te queda» sigue en Tu plata, que es su pestaña.
- Palabras: **171 → 57**. A 320: 26 visibles, número grande a la vista; alto 1,0 / 2,1.
- Riesgo: la tester «con una sola deuda» ve una lista de una fila debajo de una tarjeta que dice lo mismo. Propongo: **con una sola deuda, la lista no se muestra** (la tarjeta ya es la lista). Y Hoy deja de mostrar horas: si para vos las horas son la cara del producto, C te va a parecer poco. Es una decisión tuya, no técnica.

**Común a las tres, decisión de spec:** dónde queda «Me cayó plata extra» (dentro de la lista del mes, en Deudas, o las dos). Hoy está en la tarjeta grande de Hoy.

---

## 3. Progreso

Contexto: 568 palabras con «Tarjeta cara» (467 para la persona nueva); 79 % es el álbum de 26 cajitas; 5,9 pantallas a 320; 12–15 pantallas a los 2 años (r6). La tester «tuvo que desplazarse muchísimo». Las tres variantes comparten: el tarrito se queda como es (arte aprobado, se llena por niveles), «137 h» sigue siendo lo grande, sale «Cada pago que registrás trae horas de vuelta», y la caja de logros con su propio desplazamiento desaparece de la pantalla principal. Ninguna toca la matemática.

### Progreso A · «El tarrito y tres puertas»
**Qué cambia en una línea:** en pantalla queda **solo el tarrito con sus horas**; álbum, pagos y camino son tres filas tocables.

Textos exactos:
```
Progreso
[tarrito]
137 h
Ya trajiste 137 horas a casa.
Faltan 36 para «Un mes de tu vida».     ← antes: «97 de 133 horas. Cuando se llena, se celebra y empieza el siguiente.»

Tu álbum ›                 9 de 26 stickers
Tus pagos ›                18 anotados · el último, el 12 de septiembre
Cuánto del camino llevás › 10 %
```
- Acción única: Progreso no tiene una acción (se paga desde Hoy). Lo que va debajo es la puerta más buscada: **el álbum**. «Deshacer el último pago» pasa dentro de «Tus pagos».
- A un toque: el álbum completo (las 26 cajitas, como hoy, en su propia hoja), el historial completo con «Deshacer», y la tarjeta «Cuánto del camino llevás» con su barra, semanas y pagos registrados.
- Se elimina de la pantalla: «Semanas con pagos», «Pagos registrados» y la pista «Cada colón que baja tu saldo te devuelve tiempo…» (quedan detrás de la tercera puerta).
- Palabras: **568 → 43**. Alto: 3,4 → 1,0 pantallas (5,9 → 1,8 a 320). **No crece con el tiempo.**
- Riesgo (r4, NN/g): lo escondido se ve la mitad. Los stickers son recompensa, no información necesaria: cada uno igual sale como aviso al ganarlo. Pero si el álbum es lo que hace volver a la gente, esconderlo puede bajar el uso. No hay dato; es de probar con 5 personas.

### Progreso B · «Corto a la vista» (recorte, no puerta)
**Qué cambia en una línea:** lo que casi todos miran queda a la vista pero **cortado**: 3 stickers (el último ganado y los 2 que siguen) y los 3 últimos pagos; lo demás a un toque.

Textos exactos:
```
Progreso
[tarrito]
137 h
Ya trajiste 137 horas a casa. Llevás 10 % del camino.
Faltan 36 para «Un mes de tu vida».

TUS STICKERS · 9 DE 26
[sticker]  Tres meses al día · Ya lo tenés
[No. 07]   Medio año al día · 4 de 6 meses
[No. 17]   Un mes de tu vida · 137 de 173 h
Ver el álbum ›

Tus pagos
Tarjeta principal            12 de septiembre   ₡230,000 · 12 h ›
Préstamo de la cooperativa    8 de septiembre    ₡55,000 · 7 h ›
Préstamo personal            27 de agosto        ₡95,000 · 6 h ›
Ver los 18 pagos ›
```
- Es el patrón del CFPB (r2, patrón 4: lo próximo arriba, la tabla completa a pedido y corta) y respeta r4: nada de lo que casi todos miran se esconde, solo se acorta.
- «Cuánto del camino llevás» pasa a **una frase** dentro del tarrito («Llevás 10 % del camino»); la barra, las semanas y los pagos registrados se eliminan. Fechas en palabras («12 de septiembre»), no «2026-09-12».
- Palabras: **568 → 98**. Alto: 1,5 / 2,5 pantallas. Con 2 años de uso sigue midiendo lo mismo (siempre 3 filas).
- Riesgo: a 320 la tira de 3 stickers queda apretada (ver `progreso-B-corto-a-la-vista/320-dia-todo.png`); funciona, pero con nombres largos («Préstamo de la cooperativa») las filas de pagos parten en dos líneas. Y son dos cajitas vacías a la vista: si lo que te molesta es ver lo que falta, C.

### Progreso C · «Lo ganado a la vista»
**Qué cambia en una línea:** se muestran **solo los stickers que ya tenés**, como tablero sin nombres (el nombre sale al tocar, como hoy); lo que falta queda a un toque. El texto del tarrito trae la referencia de escala.

Textos exactos:
```
Progreso
[tarrito]
137 h
Ya pasaste una semana de trabajo (40 h). A las 173 completás un mes.

TUS 9 STICKERS
[9 stickers en 3 filas, sin texto]
Los que faltan ›     17

Tus pagos ›          18 anotados
```
- Lo que hoy pesa (79 % de las palabras) son los nombres y pistas de los **17 pendientes**. Aquí no se leen; se ven 9 dibujos. El tablero crece hasta 26 y para.
- Se elimina de la pantalla: «Cuánto del camino llevás» entero (barra, %, semanas, pagos registrados, pista). **Decisión tuya:** si el % del camino te importa, va como fila con puerta (como en A) o se elimina de la app. El historial completo queda detrás de «Tus pagos».
- Palabras: **568 → 43**. Alto: 1,2 / 1,9 pantallas.
- Riesgo: la persona nueva sin pagos ve un tablero vacío; propongo que hasta el primer sticker la tarjeta diga solo «Tu primer sticker llega a las 8 horas en casa» (texto que ya existe: `stk_empty`). Y los 3 stickers de código (Primer ahorro, 8 horas, 1 semana) se ven distintos a los de Astra; ya lo sabés, es lo pendiente de stickers.

---

## 4. Elegir camino (paso 4 de Armá tu plan)

Contexto: 178 palabras, 73 % gris; dos tarjetas con tres cifras cada una; con el ejemplo «base» las dos dicen lo mismo y la app igual pregunta («Elegí cualquiera»); el «¿Qué es?» mide 11 px. Vos lo marcaste como lo que más querés eliminar. **Una sola deuda:** hoy el paso se salta y el resultado dice «X queda en cero en unos N meses». Eso se mantiene en las tres. Además, las tres proponen lo mismo para el **empate** (los dos caminos dan igual): **no preguntar**; la app sigue con la más pequeña y el resultado no menciona caminos. Preguntar algo que da lo mismo no es intuitivo.

Nombres: las tres variantes **sacan «Bola de nieve» y «Avalancha» del paso** y dicen «la más pequeña» y «la que cobra más intereses» («más cara» se entendía como «más grande», m4/r4). Si los nombres se quedan en algún lado (las fichas de «Orden de ataque» en Deudas, la hoja «¿Qué es cada camino?»), lo decide el frente de nombres.

### Camino A · «La app elige; cambiás después» (r2, patrón 3)
**Qué cambia en una línea:** **el paso 4 desaparece.** Armá tu plan pasa a 3 pasos; la app arranca con el camino que hoy sugiere (la que cobra más intereses si ahorra 40 horas o más; si no, la más pequeña) y el resultado lo dice en una frase con la puerta para cambiarlo.

Textos exactos (pantalla de resultado, «Así arrancás»):
```
TU PLAN
Así arrancás
[cuadro] Empezás por Tarjeta principal: es la que cobra más intereses (36 %).
         Cuando quede en cero, lo que le pagabas pasa a la siguiente.
Este mes pagás ₡420,000:
  (las 4 filas que ya existen)
Terminás todo en 30 meses (febrero de 2029). Y apartás ₡20,000 al mes para imprevistos.
[ Empezar mi plan ]
Prefiero empezar por la más pequeña          ← enlace; cambia el camino y recalcula ahí mismo
```
Si la sugerencia es la más pequeña: «Empezás por Préstamo de la cooperativa, la más pequeña: queda en cero en 4 meses y lo que le pagabas pasa a la siguiente.» y el enlace dice «Prefiero empezar por la que cobra más intereses».
- Una sola deuda: nada cambia (ya se saltaba). El cuadro dice «X queda en cero en unos N meses» como hoy.
- Después se cambia en Deudas › «Orden de ataque» (las fichas ya existen).
- Palabras: **el paso pasa de 178 a 0**; el resultado pasa de 95 a 80 (la frase nueva reemplaza «Préstamo de la cooperativa queda en cero en 4 meses… Ahí los ₡55,000 que le pagabas pasan a…» y «Podés cambiar todo esto cuando querás en Deudas»).
- Evidencia: media. EveryDollar no pregunta (solo bola de nieve); las opciones por defecto pesan más en quien sabe menos (AFM, Brasil); Tetzlaff 2025: al que empieza le rinde más que le ayuden. Es lo que la tester hizo bien con Wilmer al lado: alguien decidió por ella con datos.
- Riesgo: la persona no sabe que había una decisión. La puerta «Prefiero empezar por…» está en la misma pantalla, a 16 px; y con «Cambiar mi plan» vuelve a verla. **Necesita spec** (cambia la cuenta de pasos, la regla de qué camino se toma, y el texto del resultado) y tu aprobación.

### Camino B · «Una pregunta, dos botones»
**Qué cambia en una línea:** se sigue preguntando, pero como **una pregunta y dos opciones de una línea**, cada una con el único número que la justifica; la sugerencia viene marcada y seleccionada.

Textos exactos:
```
PASO 4 DE 4
¿Por cuál empezamos?
[TE SUGIERO ESTA] Por la que cobra más intereses
   Tarjeta principal, al 36 %. Pagás ₡404,354 menos de intereses: unas 58 horas de trabajo.
Por la más pequeña
   Préstamo de la cooperativa. Queda en cero en 4 meses.
[ Seguir ]
¿Cómo funciona esto? ›            ← la puerta de 16 px; abre UNA hoja que junta lo que hoy son wz4_b y las dos hojas «¿Qué es?»
```
Cuando la sugerencia es la más pequeña, la etiqueta va en esa y su línea dice «Préstamo de la cooperativa. Queda en cero en 4 meses y eso ayuda a seguir.»; la otra dice «Tarjeta principal, al 36 %. Ahorrás ₡X: menos de una semana de trabajo.»
- Se eliminan del paso: el párrafo de 45 palabras («A todas les pagás el mínimo…»), el cuadro azul de 40, «Primera en caer», «Terminás todo en», «Intereses: …» por tarjeta (6 cifras), los nombres técnicos y el «¿Qué es?» de 11 px. Lo seleccionado y lo sugerido son **lo mismo** al entrar (arregla lo que vi con «Tarjeta cara»).
- Una sola deuda y empate: se salta.
- Palabras: **178 → 52**, cabe en una pantalla a 430 y casi a 320 (1,4). Cifras: 18 → 6.
- Riesgo: sigue siendo una decisión que muchos no saben tomar. Pero es la variante que más respeta «no esconder lo que casi todos necesitan» (r4): la razón de cada opción está a la vista.

### Camino C · «Te sugiero… ¿dale?»
**Qué cambia en una línea:** la app **propone una** y pide un sí; la otra es un enlace.

Textos exactos:
```
PASO 4 DE 4
Te sugiero empezar por Tarjeta principal
Es la que cobra más intereses (36 %). Empezar por ella te ahorra ₡404,354: unas 58 horas de trabajo.
[ Dale, por esa ]
Prefiero empezar por la más pequeña: Préstamo de la cooperativa
```
Si la sugerencia es la más pequeña: «Te sugiero empezar por Tarjeta BAC» / «Es la más pequeña: queda en cero en 5 meses, y ver una deuda en cero ayuda a seguir. Empezar por la que cobra más intereses ahorraría solo ₡X.» / enlace «Prefiero empezar por la que cobra más intereses: Carro».
- Una sola deuda y empate: se salta.
- Palabras: **178 → 44**; una pantalla a 430 y a 320. Cifras: 18 → 5.
- Es el punto medio entre A y B: hay decisión, pero la app ya la tomó y solo pide confirmar (Peters 2007: resaltar lo clave ayuda más a quien maneja poco los números). «Dale, por esa» es voseo tico; si te suena informal, «Sí, por esa».
- Riesgo: el enlace de abajo es la única forma de ver la otra opción y no dice cuánto cuesta elegirla; quien quiera comparar tiene menos que en B.

---

## 5. Tabla resumen (palabras antes → después; alto en pantallas a 430 / 320)

| Pantalla | Antes | A | B | C |
|---|---:|---:|---:|---:|
| Hoy | 171 · 1,9 / 3,8 | **56** · 1,0 / 1,7 | **60** · 1,0 / 1,7 | **57** · 1,0 / 2,1 |
| Progreso | 568 · 3,4 / 5,9 | **43** · 1,0 / 1,8 | **98** · 1,5 / 2,5 | **43** · 1,2 / 1,9 |
| Elegir camino | 178 · 1,2 / 2,5 | **0** (paso eliminado; resultado 95 → 80) | **52** · 1,0 / 1,4 | **44** · 1,0 / 1,1 |

Número grande a la vista a 320 al abrir: Hoy antes **ninguno**; en A, B y C, sí. Sin desbordes horizontales en ninguna maqueta a 320 (medido). Todas se ven de día y de noche con los tokens actuales.

## 6. Qué necesita spec y tu aprobación

Todo. En concreto:
1. **La puerta única** (16 px, `--accent`, 44 px, toda la tarjeta se toca): cambio de diseño.
2. **Hoy:** qué es lo grande (pago u horas), si la lista del mes queda a la vista o a un toque, dónde va «Me cayó plata extra», quitar la fecha, un solo próximo paso.
3. **Progreso:** si el álbum se ve entero, cortado o solo lo ganado; qué pasa con «Cuánto del camino llevás»; fechas en palabras.
4. **Elegir camino:** si se pregunta (B), se confirma (C) o no se pregunta (A); no preguntar cuando da igual; sacar «Bola de nieve» y «Avalancha» del paso; en A, que Armá tu plan tenga 3 pasos.
5. **Textos nuevos** (todos en español; el inglés se hace cuando aprobés): «Son unos 7 meses de trabajo», «Faltan 36 para «Un mes de tu vida»», «Ya pasaste una semana de trabajo (40 h). A las 173 completás un mes.», «¿Por cuál empezamos?», «Te sugiero esta», «Por la que cobra más intereses», «Dale, por esa», «Prefiero empezar por…», «Empezás por …: es la que cobra más intereses», «Ver los 4 pagos del mes», «Tus pagos», «Los que faltan», «Ya lo tenés», «Recordatorios en el calendario».
6. Nada de esto toca el motor ni `mathcheck.py`. Las cifras de las maquetas son las que la app calcula hoy con «Tarjeta cara».

Lo que **no** decide este frente y le pasa a otros: cómo se llaman las horas, el mínimo y los caminos (nombres); «¿Cómo funciona esta pantalla?» y el recorrido (primer uso); el tamaño de letra base y el gris (letra y gris); minicuotas y tasa cero como tipo de deuda (spec, decisión de producto).

## 7. Cómo probarlo con personas (barato)

Cinco personas, cada una con la maqueta abierta en su teléfono, sin explicación: «¿Qué harías aquí?». Si dicen «pagar» o tocan «Ya pagué» en menos de 5 segundos, Hoy pasó. En Progreso: «¿Cómo vas?»; si contestan con las horas, pasó. En camino: «¿Qué te está pidiendo la app?». Comparar A, B y C rotando el orden. Es lo que el crítico de completitud pidió (línea base con personas reales) y no cuesta código.

---

## Cómo llegué aquí

- **Supuse** que «intuitivo» se juzga así: al abrir, una sola cosa grande, una sola acción, y las puertas dicen qué hay detrás. Todo lo demás lo subordiné a eso, incluida la cantidad de palabras (que bajó como consecuencia, no como meta: r5 dice que no hay un número de palabras defendible).
- **Pesé más** lo que le pasó a la tester (no vio que seguía, le compitieron los textos, le abrumó elegir camino, se desplazó «muchísimo») y lo medido en m1/r4/r6, que la literatura. De la literatura pesé más lo de México/Perú (mostrar menos ayuda a quien sabe menos) y r4 (esconder lo necesario baja la comprensión): por eso cada pantalla tiene una variante que **recorta sin esconder** (Hoy C, Progreso B, Camino B).
- **Usé «Tarjeta cara»** porque es lo que ella vio y porque ahí los dos caminos difieren; con «base» empatan y el paso 4 no se puede juzgar. Los números de «antes» con «base» están en `0-antes/` para comparar.
- **Dudas:** (1) No sé si la gente abre Hoy para pagar o para «ver cómo voy»; eso decide entre Hoy A y B, y no hay dato. (2) No sé cuánto pesa el álbum en que la gente vuelva; decide entre Progreso A y C. (3) «Son unos 7 meses de trabajo» es una referencia que inventé a partir de 173 h/mes; para quien vive de una renta no aplica. (4) Medí en Chromium, con otra letra que el iPhone; los altos en pantallas pueden moverse un poco. (5) Las maquetas son estáticas: no muestran los carretes ni el deslizar, y la lista del mes a 320 hereda el corte de nombres letra por letra que ya tiene la app.
- **Sesgos:** yo (el mismo modelo) escribí buena parte de los textos actuales, y eso empuja a defender que el problema es de orden y no de redacción; por eso dejé las cifras crudas para que vos juzgués. Y las variantes «la app elige» me resultan atractivas por la evidencia de opciones por defecto, que es de pensiones y tarjetas, no de bola de nieve contra avalancha: no la tomés como probada. No elegí por vos: las tres de cada pantalla están hechas con el mismo cuidado.
