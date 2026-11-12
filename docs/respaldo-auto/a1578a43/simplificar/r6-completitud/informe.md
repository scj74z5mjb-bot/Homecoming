# R6 · Crítico de completitud: ¿qué falta?

Wilmer: esto no propone cómo reescribir la app. Solo dice qué quedó sin medir en esta ronda, qué medí yo para cerrar lo más pesado y qué hace falta antes de tocar un solo texto.

Leí primero la sesión con la tester (`docs/investigacion/2026-09-30/simplificar/00-sesion-beta-tester.md`). Después los 4 informes de medición (M1–M4), sus 4 verificaciones y los 4 de investigación (R1–R4). Todo lo comparo contra la sesión.

Medí con Playwright sobre `app/index.html` v7.50, en español, reloj fijo 2026-09-30 (y fechas posteriores donde lo digo), tema claro salvo en la parte de noche. No toqué el repo. Cero errores de consola en las corridas que cuento (el detalle está en la sección 6).

---

## 0. En corto

1. **Los 8 momentos de la sesión tienen números sobre la pantalla. Ninguno tiene un número sobre la persona.** Nadie midió tiempo, ayudas, qué leyó ni qué entendió. Eso no se puede medir sin gente, y la sesión no se grabó.
2. **Casi todos los «se ve sin desplazar» de M1–M4 salen de dos altos: 844 y 568 px** (M3 y R1 miraron también 375×667, la pantalla entera de un iPhone SE). Ninguno es el alto que de verdad le queda a la app en un iPhone de 390 de ancho. Instalada, la app tiene unos 797 px. En Safari, unos 664 (los dos son aproximados, de tablas de desarrolladores). Con esos altos cambian cosas que la sesión cuenta:
   - Con el teléfono en inglés, «Español» se ve entero solo con la pantalla completa (844 o 852). A 797 se ven 16 de sus 43 px (la palabra cortada por la mitad). A 664 no se ve.
   - A 797, el borde de abajo de Hoy corta «Tus próximos pasos» por la mitad. Es justo lo que ella contó. A 844 no hay nada cortado: hay un hueco de 8 px.
   - A 664, «Entrar» (Tus horas) y «Confirmar pago» (Ya pagué) quedan a medias.
3. **Después de tocar «Begin» en inglés no hay cómo cambiar a español.** En las preguntas no hay botón de idioma y el engranaje de Ajustes está escondido. Hay que volver con «‹ Back» hasta la bienvenida. Medido: 0 controles en los pasos 1, 2 y 3.
4. **Lo que explican los consejos de cada pestaña muchas veces no cabe en la ventana iluminada.** «Tu álbum» se ve al 41 % a 664 px y al 16 % a 320. «Tu tarrito», al 29 % a 320. «Lo que te queda», al 27 % a 320. Ella no entendió los consejos; esto no lo explica todo, pero nadie lo había medido.
5. **Nada se acorta con el uso.** Con los datos de la tester, Hoy tiene 177 a 199 palabras el día 0, el 7, el 35, el 90 y el 365. **Progreso crece sin tope:** con los datos de ejemplo pasa de 453 palabras y 6,5 pantallas (a 664) a 588 y 9,6 en un año y a 738 y 12,3 en dos (15,0 pantallas a 320; 58 filas de historial).
6. **Los estados de fin y de apuro dicen cosas que se contradicen, y nadie los había visto.** Con 0 deudas: «Hoy tu plan usa un solo total…» y «Orden de ataque». Con todo pagado: «Revisá una tasa · Préstamo de doña Marta usa 36.48 %…» sobre una deuda en ₡0. Con un préstamo gota a gota que no alcanza: «Subir el pago o hablar con el banco cambia eso.», para alguien sin banco. Y en Armá tu plan, con su renta: «…hablá con el banco antes de atrasarte…», para un préstamo de doña Marta.
7. **Con 8 deudas la app se estira:** Hoy 279 palabras (5,8 pantallas a 320), Deudas 395 (6,35 a 320). En Armá tu plan, a 320, 5 de los 8 nombres se cortan con «…» y se pierde el monto.
8. **La tester vio los mismos textos que medimos.** Entre v7.40 y v7.50 no cambió ninguna clave del diccionario ni el código del recorrido. Eso cierra una duda que M3, V3 y R3 dejaron abierta.
9. **Faltan tres mediciones antes de reescribir:** los datos de su teléfono (5 minutos con Wilmer), una línea base con personas sobre la versión de hoy con marcas para lo que le pasó a ella, y las palabras que usa la gente de aquí para «mínimo», «cuota», «saldo» y compañía. Sin eso, una reescritura no tiene contra qué compararse.

---

## 1. Los 8 momentos: qué tiene número y qué solo está comentado

«Medido» = alguien lo contó en la app con Playwright. «Comentado» = se dijo, se supuso o se explicó con una hipótesis, sin número. Entre paréntesis, quién lo midió.

| # | Momento | Medido con número | Solo comentado (sin número) |
|---|---|---|---|
| 1 | Bienvenida en inglés | El idioma sale del teléfono (M3, V3). «Español» empieza en y = 776–781 (M3, V3). 57 palabras en inglés antes del cambio; «Español» a 15 px, gris, sin negrita (M3). **R6:** «Español» se ve 43/43 px a 844, **16/43 a 797**, 0 a 664, 548, 680 y 568. Después de «Begin», 0 controles de idioma en los pasos 1–3. | «No leyó la pantalla»: qué leyó, nadie lo puede saber. Qué teléfono tenía y si era Safari o la app instalada: nadie lo preguntó. Cuántos teléfonos ticos están en inglés: sin fuente. |
| 2 | Las 3 preguntas | 27, 36 y 68 palabras (M1). Pista de 30 palabras a 13 px con tres «Si…» (M4, V4). «Mínimo» no aparece en ninguna de las 84 versiones (V4). «Plan» sale 3 veces antes de que exista (V1). No nombra renta ni pensión (M3). Obliga a un monto mayor que cero (R3). **R6:** mismos textos en v7.40–v7.50. | Qué quiso decir «la primera pregunta» y «el texto de la segunda pantalla»: la segunda pantalla de la app es «¿Cómo te gustaría que te llame?», no la pregunta 2. Todos lo leyeron como pregunta 1 y 2; nadie lo revisó. Dónde oyó «los mínimos» (¿en la explicación de Wilmer?). Cuánto tardó. Qué número puso contra el real. El teclado. |
| 3 | Hoy y el recorrido | Tarjeta 55–60 % de la pantalla a 320 (M1). «Saltar» a 97–550 px de lo iluminado (R3). Velo al 62 % (V1). Legible alrededor: 6–19 palabras a 320, 45–53 a 390 (V1). Tocar una pestaña lo cierra sin aviso y no vuelve (M3, V3). Tocar lo atenuado abre «Ya pagué» (R3). 12 de 24 vistas sin señal de que sigue (R1). **R6:** a 797 el borde corta «Tus próximos pasos» por la mitad; a 664 corta «₡80,000 · a ₡1,445 la hora»; a 844 no corta nada. | Por qué no vio «Saltar» ni «Siguiente». Hay una hipótesis (la vista se va a lo iluminado, abajo). Nadie la probó con personas. |
| 4 | Resto de pantallas y consejos | 19–35 palabras por consejo sobre 129–467 detrás (M1). Legibilidad 78–105, «muy fácil» (M4). «Cada logro trae un sticker.» dos veces seguidas (M2). **R6:** parte de lo explicado que cabe en la ventana: «Tu álbum» 70 % (844), 41 % (664), 16 % (320); «Tu tarrito» 87 % (664), 29 % (320); «Lo que te queda» 27 % (320); Hoy 1 y 3: 43 % y 23 % (320). | «No los entendió»: no hay medida de comprensión. Cuántas veces la llevó Wilmer de la mano: no se anotó. |
| 5 | Armá tu plan, «muchas cajas» | 8 cajas (tarjeta) o 9 (préstamo); 89–154 palabras (V3). El botón para seguir fuera de la vista en todos los pasos a 320 (M3). La deuda se escribe dos veces (M3). Primero sale el formulario de tarjeta (V3). La cuota tiene 5 nombres (V2). **R6:** a 664, «Ya anoté todas» en y = 1160 (1,75 pantallas abajo); con 8 deudas, en y = 1456. | Qué datos ficticios le mostró Wilmer y qué pasos hizo ella sola. Cuánto tardó. |
| 6 | Letra pequeña que compite | 40 % de las palabras bajo 14 px y 89 % bajo 16, contando cada pantalla una vez (V1). 66 % en gris (V1). Tinta real del gris de 13 px, unos 4:1 (V1). 4 a 9 tamaños por pantalla (M3). 11 cifras a la vista en Hoy (R4). Al 150 % se salen botones (R1). La app no sigue el tamaño de letra del iPhone (R1). **R6:** de noche el mismo gris da 9–10:1 y la distancia con el texto principal se achica (sección 2.8). | «Compiten» no tiene una medida directa: se aproxima con tamaños, gris y cifras. Su graduación, el brillo, si usaba modo noche o letra grande en el sistema: nadie lo sabe. |
| 7 | Elegir camino | 164 palabras, 27 repetidas en las dos tarjetas, 4 nombres, «¿Qué es?» a 11 px (M1, M2, R4). Hasta 419–445 palabras con las dos hojas (V3). Con una deuda el paso se salta, pero Deudas igual muestra «Orden de ataque» (V2). «Primera en caer» parece contradecir el título (M3). **R6:** con 8 deudas, 184 palabras y el botón a 1,7 pantallas; «Orden de ataque» sale también con 0 deudas y con todo pagado. | Qué ejemplo le cargó Wilmer (con su única deuda no pudo llegar ahí). Qué palabra exacta la trabó. |
| 8 | Progreso y la tabla de pagos | 453–566 palabras; 4,7–10,4 pantallas contando la caja de logros (V1). Tabla de 1 a 3,5 pantallas (M3). Filas de 72–96 px (V3). Fechas «2026-09-15» (R4). La tabla no tiene tope (R2). **R6:** crece con el uso: 12 meses, 588 palabras y 9,6 pantallas (664); 24 meses, 738 y 12,3 (15,0 a 320), 58 filas. | «No le encontró sentido»: nadie preguntó para qué quiere la gente el historial ni qué buscaría ahí. |

**Resumen:** 8 de 8 momentos tienen números sobre la pantalla. 0 de 8 tienen un número sobre ella. En 2 momentos la medición choca con el relato o no lo explica: «los mínimos» (la palabra no está en las 3 preguntas en ninguna versión) y «no vio los botones» (son grandes y tienen buen contraste).

---

## 2. Lo que nadie había medido, con mis números

### 2.1 El alto real del teléfono

M1–M4 midieron sobre todo a 390×844 y 320×568 (M3 y R1, algunas cosas a 375×667). Pero 844 es la pantalla entera del iPhone 12/13/14, sin barras, y 667 la del SE. Agregué 4 altos (los de Safari e instalada son aproximados; no los medí en su teléfono):

| Qué | 390×844 (lo de M1–M4) | 390×797 (instalada) | 390×664 (Safari) | 375×548 (iPhone SE en Safari) | 360×680 (Android de 360) | 320×568 |
|---|---:|---:|---:|---:|---:|---:|
| Bienvenida: palabras a la vista (de 56) | 56 | 46 | 38 | 32 | 38 | 33 |
| «Empezar» entero a la vista | sí | sí | sí | **no** | sí | a medias |
| «Español \| English» a la vista (en español) | sí | sí | **no** | no | no | no |
| Pregunta 3: «Ver mis horas» entero | sí | sí | sí | sí | sí | a medias |
| Tus horas: «Entrar» entero | sí | sí | **a medias** | no | sí | no |
| Recorrido 1: palabras legibles fuera de la tarjeta | 53 | 46 | 28 | 21 | 26 | 19 |
| Recorrido 4: de «Saltar» a lo iluminado (px) | 551 | 504 | 371 | 232 | 364 | 226 |
| Hoy: palabras a la vista (de 177) | 64 | 60 | 50 | 35 | 44 | 31 |
| Hoy: renglón cortado en el borde de abajo | ninguno (hueco de 8 px) | **«Tus próximos pasos»** | «₡80,000 · a ₡1,445 la hora» | ninguno (hueco de 49 px) | «55 h» | «Me cayó plata extra» |
| Hoy: pantallas de alto | 2,14 | 2,27 | 2,72 | 3,39 | 2,87 | 3,70 |
| Deudas: palabras a la vista (de 129) | 58 | 53 | 50 | 38 | 45 | 35 |
| Tu plata: palabras a la vista (de 202) | 89 | 78 | 55 | 40 | 52 | 37 |
| Progreso: palabras a la vista (de 467) | 41 | 37 | 18 | 13 | 24 | 13 |
| Progreso: pantallas de alto, con la caja de logros | 4,66 | 4,93 | 5,92 | 7,21 | 5,96 | 7,80 |
| Armá tu plan, paso 1: palabras a la vista | 74 | 67 | 61 | 40 | 61 | 40 |
| Ya pagué: «Confirmar pago» entero | sí | sí | **a medias** | no | a medias | no |

Con el teléfono en inglés, el botón «Español» (43 px de alto) empieza en y = 781:

| Tamaño | 390×844 | 393×852 (iPhone 15/16) | 390×797 (instalada) | 393×805 (15/16 instalada) | 390×664 (Safari) | 393×659 (15/16 en Safari) | 375×548 | 360×680 | 320×568 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| px de «Español» a la vista | 43 | 43 | **16** | 24 | 0 | 0 | 0 | 0 | 0 |

Qué cambia contra lo que ya se dijo:
- V3 corrigió a M3: «a 390×844 sí se ve». Es cierto a 844. En la app instalada (797) se ve la parte de arriba de la palabra, cortada. En Safari (664) no se ve. **El «no supo dónde cambiar» calza con 797 y con 664, no con 844.**
- M3 infirió que el corte de «próximos pasos» sale a 844. A 844 lo que se ve abajo es «Tus próximos pasos» y «0 de 4 listos» enteros, y luego un hueco (R1 y V3 ya lo decían). **El corte exacto que ella contó sale a 797**, la app instalada en un iPhone de 390 de ancho (captura `E1b-hoy-390x797.png`). Es una inferencia, no un dato: depende de su modelo.
- El plan de pruebas pide que la gente use la app instalada. Si ella la usó instalada, **797 es la columna que vale**, no 844.

Qué no medí: el teclado del iPhone (Chromium no lo muestra). Con el teclado abierto se pierden unos 250–300 px (estimado); con eso, hasta el «Siguiente» de las preguntas podría quedar tapado. Se cierra con una captura de Wilmer.

### 2.2 El idioma después de tocar «Begin»

Con el teléfono en inglés (390×664 y 390×844):
- Bienvenida: «Español» y «English» existen (abajo, ver 2.1).
- Pasos 1, 2 y 3 («What would you like me to call you?», «How much do you owe, all together?», «How much do you pay toward your debts each month, in total?»): **0 botones de idioma y el engranaje escondido** (`body.onb-mode .icons [data-action=settings]{visibility:hidden}`).
- La única salida es «‹ Back» hasta la primera pantalla. Nadie lo había medido: todos miraron solo la bienvenida.

### 2.3 Los consejos de cada pestaña: ¿cabe lo que explican?

Cada consejo ilumina una parte de la pantalla («la ventana»). Medí cuánto de esa parte cabe dentro de la ventana:

| Consejo | 390×844 | 390×797 | 390×664 | 375×548 | 360×680 | 320×568 |
|---|---:|---:|---:|---:|---:|---:|
| Hoy 1 «Tu deuda, en horas» | 100 % | 100 % | 100 % | 65 % | 100 % | **43 %** |
| Hoy 3 «Hasta que te paguen» | 99 % | 99 % | 99 % | 79 % | 100 % | **23 %** |
| Tu plata 1 «Lo que te queda» | 100 % | 100 % | 100 % | 67 % | 96 % | **27 %** |
| Progreso 1 «Tu tarrito» | 100 % | 100 % | 87 % | 44 % | 71 % | **29 %** |
| Progreso 2 «Tu álbum» | 70 % | 63 % | **41 %** | 23 % | 34 % | **16 %** |
| Los otros 5 (Hoy 2 y 4, Deudas 1 y 2, Tu plata 2) | 98–100 % | 98–100 % | 98–100 % | 98–100 % | 98–100 % | 98–100 % |

«Tu álbum» dice «Cada logro trae un sticker. Tocá una cajita para ver cómo se gana.» A 664 px, dentro de la ventana se ve «Logros», «0 de 26», una frase y una sola cajita, cortada (`E1-390x664-progress-consejo2.png`).

### 2.4 La segunda semana y después (el recorrido ya no sale)

Estado de la tester después de Armá tu plan: «Préstamo de doña Marta», ₡80.000 al 36,48 % («No la sé»), cuota ₡20.000, renta ₡250.000, sin gastos básicos. Un pago por mes.

| Día | Hoy: palabras (a la vista a 664) | Deudas | Tu plata | Progreso | ¿Sale el recorrido? |
|---|---:|---:|---:|---:|---|
| 0 (primer pago) | 199 (53) | 116 | 199 | 454 | no |
| 7 | 182 (51) | 116 | 201 | 454 | no |
| 35 | 182 (51) | 116 | 206 | 456 | no |
| 90 | 199 (53) | 119 | 200 | 460 | no |
| 365 (todo pagado) | 185 (56) | 103 | 194 | 449 | no |

- **Nada se acorta.** La persona que vuelve lee casi lo mismo cada día. Lo único que cambia son los próximos pasos que ya hizo (R4 lo dijo mirando el código; ahora está medido).
- La persona nueva que nunca hace Armá tu plan: el día 7, Hoy tiene 177 palabras, igual que el día 0.

### 2.5 Progreso con el tiempo

Datos de ejemplo (3 deudas) y después 12 y 24 meses de pagos:

| Meses de uso | Palabras | Filas del historial | Pantallas de alto a 664 (con la caja de logros) | a 320 | a 844 | El historial solo, en pantallas a 664 |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 453 | 5 | 6,45 | 8,27 | 5,07 | 0,76 |
| 12 | 588 | 34 | 9,63 | 11,97 | 7,57 | 3,95 |
| 24 | 738 | 58 | 12,27 | 15,03 | 9,65 | 6,59 |

Unas 2,4 filas y 0,26 pantallas más por mes a 664. La tester se quejó con 5 pagos. En dos años de uso normal son 58.

### 2.6 Ocho deudas y nombres largos

8 deudas reales en forma («Tarjeta BAC Credomatic Visa Platinum», «Préstamo personal del Banco Popular y de Desarrollo Comunal», «Tarjeta Gollo», «Microcrédito»…) y el nombre más largo que acepta la app, 30 letras: «María de los Ángeles Rodríguez».

| Pantalla | Palabras | Pantallas de alto 390×664 | 360×680 | 320×568 |
|---|---:|---:|---:|---:|
| Hoy | 279 | 4,06 | 4,15 | **5,80** |
| Deudas | 395 | 4,36 | 4,47 | **6,35** |
| Tu plata | 227 | 3,20 | 3,48 | 4,40 |
| Hoja «Lo que debés, deuda por deuda» | 220 | la hoja mide 2,2 veces lo que se ve | 2,2 | 3,2 |
| Armá tu plan, paso 1 | 156 | 2,49 | 2,43 | 2,99 |
| Elegir camino | 184 | 1,98 | 2,00 | 2,51 |

- Armá tu plan, paso 1: la lista «Ya anotaste» corta con «…» **3 de 8 nombres a 390, 4 a 360 y 5 a 320**; en esos se pierde el monto («Tarjeta Davivienda · ₡560…», «Préstamo de mi hermana …», captura `_recorte_paso1.png`). Cada fila lleva su «Quitar» en rojo: 8 en la lista. «Ya anoté todas» queda en y = 1456 (a 390 y 360) y 1499 (a 320).
- «Hola, María de los Ángeles Rodríguez» ocupa 2 renglones a 34,4 px.
- Nada se sale por el costado a 320, 360 ni 390.

### 2.7 Sin deudas, todo pagado, no alcanza, no cubre lo básico

Textos exactos a 390×664:

- **Sin deudas** (la persona quitó su única deuda). Hoy, 175 palabras: «Todo lo de este mes está pagado · ₡0 en total. Nada más que hacer hasta que te paguen el 30.», «TU DEUDA EN HORAS DE TU VIDA · 0 h». Deudas, 106: «Hoy tu plan usa un solo total. Anotá tus deudas por separado para saber cuál pagar primero.», «En 0 deudas. Son 0 horas de tu trabajo.», «Pagás ₡20,000 al mes, ₡20,000 más que los mínimos. Esa diferencia va a una sola deuda a la vez.», «ORDEN DE ATAQUE · La más pequeña primero · La más cara primero».
- **Todo pagado** (la tester, un año después). Hoy, 185: sigue «Tus próximos pasos», y el paso 03 dice «Revisá una tasa · Préstamo de doña Marta usa 36.48 %, el máximo legal, porque no sabías la tasa. Con la real, tu plan es más exacto.» sobre una deuda en ₡0. Deudas, 103: «DEBÉS EN TOTAL ₡0», «Pagás ₡20,000 al mes, ₡20,000 más que los mínimos…», «ORDEN DE ATAQUE». Progreso: «₡80,000 pagados de ₡80,000 · 100% del camino».
- **No alcanza** (préstamo gota a gota de ₡500.000 al 60 %, cuota ₡20.000; el perfil de la tester). Hoy lo avisa en el paso 01 de «Tus próximos pasos», que queda abajo del borde: «Tu pago no cubre los intereses · Así la deuda crece. Mirá tu plan.» Deudas: «Con ₡20,000 al mes, los intereses (unos ₡25,000) son más que tu pago: así la deuda crece. **Subir el pago o hablar con el banco cambia eso.**» Para un préstamo informal no hay banco.
- **Lo que entra no cubre lo básico** (renta ₡250.000, lo básico ₡300.000). Hoy: «HASTA QUE TE PAGUEN · No alcanza por ₡70,000». 206 palabras.

Esto es de su caso y no solo de su caso: quien presta o pide informal cae en «no alcanza» más fácil, y cualquiera que termine de pagar llega a «todo pagado».

### 2.8 Noche

La app sigue el modo del teléfono (`theme:'auto'`). Nadie sabe si ella lo tenía oscuro. Mismas 4 pantallas a 390×664:

| Pantalla | Palabras en gris | Contraste del gris, día | Contraste del gris, noche | Texto principal, día → noche |
|---|---:|---|---|---|
| Hoy (tester, recién entrada) | 116 de 177 | 5,49 · 6,21 · 6,59 | 6,86 · 9,00 · 10,13 | 12,6–13,3 → 12,1–13,6 |
| Deudas (ejemplo) | 158 de 221 | 6,21 · 6,59 | 9,00 · 10,13 | igual |
| Progreso (ejemplo) | 276 de 453 | 5,67 · 6,21 · 6,59 | 8,61 · 9,00 · 10,13 | igual |
| Elegir camino (ejemplo) | 120 de 164 | 6,21 · 6,59 | 9,00 · 10,13 | igual |

- De noche el gris pasa el 7:1 (AAA), salvo sobre el celeste oscuro (6,86).
- Pero la distancia entre el texto principal y el gris baja de unas 2 veces (13,3 contra 6,6) a 1,3–1,5 veces (13,6 contra 9–10). De noche «qué es principal» se nota menos por el color.
- Las palabras bajo 14 px son las mismas de día y de noche.

### 2.9 Textos que ninguna medición alcanzó

M2 y M4 buscaron el texto de cada clave en sus capturas. Yo hice otra cosa: envolví la función `t()` de la app para anotar cada clave que la app pide, y recorrí 9 estados tocando cada botón de la vista, cada botón de cada hoja que se abre y un nivel más (1.144 toques), más la bienvenida con errores, Armá tu plan completo y los 6 ejemplos de Ajustes. No toqué nada que borre, ni el respaldo, ni el idioma.

| | Claves |
|---|---:|
| En el diccionario | 779 |
| Sin uso en el código (R6-07 corregida por V4) | 26 (194 palabras) |
| Vistas por M2 o M4 | 494 |
| Pedidas por la app en mi recorrido | 570 |
| Alcanzadas por alguien | 594 |
| **Vivas que nadie alcanzó** | **164 (1.813 palabras)** |

Las 164, por zona:

| Zona | Claves | Palabras | Ejemplo |
|---|---:|---:|---|
| Consejo del día | 55 | 829 | 53 de los 56 consejos y 2 rótulos. Sale uno por día, y solo en Hoy después de anotar un pago. Entre todas las mediciones se vieron 3. |
| Respaldo y otro teléfono | 29 | 270 | «Se borra la copia cerrada del servidor y se apaga el respaldo…» |
| Respaldo en archivo | 6 | 32 | «¿Restaurar este respaldo? Reemplaza los datos que tenés ahora.» |
| Armá tu plan cuando no alcanza, errores y variantes | 10 | 141 | «Aun sin ahorro, la plata del mes no alcanza por {gap}. Podés volver al paso 2…» |
| ¿Y si…? con resultados distintos | 7 | 99 | «Con {need} quedan pagadas {names}. Los otros {rest} van a {next}…» |
| Calendario | 6 | 48 | Lo medí aparte (sección 2.10) |
| Tu plan (Deudas), variantes | 5 | 79 | «…los intereses y las pólizas (unos {interest}) son más que tu pago: así la deuda crece. Subir el pago o hablar con el banco cambia eso.» |
| Ahorro (avisos y metas) | 5 | 39 | «¡Ya tenés una semana de lo básico guardada! Siguiente paso: un mes.» |
| Otras 14 zonas | 41 | 276 | Borrar todo, ejemplos, historial de una deuda, stickers… |

Mi recorrido agregó 100 claves que M2 y M4 no habían visto: sobre todo errores y variantes de Armá tu plan (13), resultados de ¿Y si…? (8), logros (10), gastos del año (5) y los avisos de «no alcanza» en Próximos pasos y Deudas.

Un caso de esta zona pesa para la tester, y lo medí aparte (E5). Con su renta de ₡250.000 y ₡240.000 de lo básico, el paso 3 de Armá tu plan dice: «Aun pagando solo los mínimos y sin ahorro, la plata del mes no alcanza por ₡10,000. Revisá tus gastos básicos, y hablá con el banco antes de atrasarte: casi siempre quedan más opciones.» (81 palabras en esa pantalla; `e5_plan_no_alcanza.json`). Otra vez «el banco», para un préstamo de doña Marta.

Lo que el mapa no dice: una clave «pedida» no siempre se ve (puede ir a un lector de pantalla o al CSV). Y la lista de «vistas» de M2 y M4 sale de buscar texto, con errores conocidos (V2, V4).

### 2.10 Otros huecos chicos que medí

- **La versión que usó.** Entre v7.40 y v7.50: 0 claves del diccionario cambiaron y el código del recorrido no cambió. Solo cambiaron de diseño «Hasta que te paguen» (v7.47), «Orden de ataque» (v7.48) y el campo de fecha (v7.49). Lo que midieron M1–M4 es lo que ella leyó.
- **Avisos que se van solos.** Duran 2,6 s, en letra de 14 px. El más largo tiene 12 palabras: «¡Ya tenés una semana de lo básico guardada! Siguiente paso: un mes.». Uno es una instrucción: «Abrí el archivo para agregar los recordatorios a tu calendario.» (10 palabras). No hay fuente de cuánto lee por segundo una persona de 60+ en español en pantalla. Si fueran 2 a 3 palabras por segundo (supuesto mío), 10–12 palabras piden 3,3 a 6 s.
- **El calendario.** «Pago del mes: ₡55,500» para Tarjeta BAC, cuando Hoy dice ₡140,000 (datos de ejemplo). Ya estaba hallado en la revisión de código (`revision-codigo/R2.md`, R2-07), pero ningún informe de esta ronda miró el texto que la gente lee fuera de la app cada mes.

---

## 3. Preguntas de investigación que quedaron sin fuente

**Sobre Costa Rica (las que más pesan para reescribir):**
- Qué palabras usa la gente de aquí para «mínimo», «cuota», «saldo», «intereses», «tasa», «lo básico», «imprevistos», «apartar», «quincena». M4 usó frecuencias de español general (no tico) y personas simuladas, que no cuentan como evidencia.
- Comprensión lectora de adultos en Costa Rica: el país no está en PIAAC (R1).
- Cuántos teléfonos ticos están en inglés, cuántos son iPhone y de qué tamaño, y cuánta gente instala la app en vez de usarla en Safari. Nadie lo buscó.
- Cuántas personas tienen una sola deuda y cuántas varias. Decide si «elegir camino» le toca a la mayoría o a pocos. Nadie lo buscó.
- Estudios de uso de una app de finanzas o de un recorrido hechos en Costa Rica o Centroamérica: no se encontró ninguno (R2, R3).
- Tres cifras locales solo por resumen del buscador o prensa: 36,8 % de informalidad y ~39 % de mayores sin pensión (R3), 86 % que falla una pregunta de interés (R4).

**Sobre personas mayores y pantallas:**
- Si los mayores ven las señales de que una pantalla sigue hacia abajo en el teléfono: no hay estudio revisado por pares (R1).
- Por qué no se ve el «Saltar» de un recorrido: ningún estudio lo mide (R3).
- Cuánto lee por segundo una persona de 60+ en español en una pantalla. R1 cita un estudio español de 2026 solo por su resumen. Hace falta para los avisos de 2,6 s y para cualquier límite de palabras.
- Tamaño de letra: no hay cifra única; el «≈ 20 px» de R1 depende de una conversión que no verificó.

**Sobre diseño:**
- Cuántas palabras tienen otras apps en su primera pantalla: sin respuesta, no hubo capturas (R2).
- Cuánta explicación da confianza en una app de deudas: nada (R4).
- «Un número por pantalla» contra dos o tres; acortar textos con el tiempo en apps de plata: nada (R4).
- Bloquear o no los toques durante el recorrido, y si los mayores aprenden mejor con demostración o explorando: la evidencia se contradice (R3).

**Sobre cómo se leyó:** casi todas las fuentes de R1–R4 se leyeron por resumen, porque el proxy bloqueó revistas, GOV.UK, W3C y PubMed Central. Completas: NN/g, Apple, Medhi 2011, Andersen 2012 y la línea de tiempo del CFPB.

---

## 4. Lo que hay que medir antes de que alguien proponga textos nuevos

1. **Los datos de su sesión (5–10 minutos con Wilmer).** Modelo de teléfono; Safari o instalada; modo noche; tamaño de letra del sistema; idioma del teléfono; qué ejemplo cargó; qué era «la primera pregunta» y «la segunda pantalla»; si «mínimos» lo dijo él. Decide cuál columna de la sección 2.1 vale y si el problema de «mínimos» es de la app o de la explicación.
2. **Una línea base con personas sobre v7.50, antes de cambiar nada.** El plan de pruebas (`docs/investigacion/PLAN-PRUEBAS-BETA.md`) mide el paso 2, «mínimos y cuotas», Tu plata y «la más cara». No tiene marca para nada de lo que le pasó a ella en el recorrido, el desplazamiento, el idioma, la letra ni Progreso, y guarda solo audio. Faltan, por lo menos: (a) tocó «Saltar» o «Siguiente» sin ayuda; (b) tocó algo atenuado o una pestaña durante el recorrido; (c) segundos hasta desplazar por primera vez, sin ayuda; (d) acercó el teléfono o pidió letra más grande; (e) cuántas veces pidió ayuda, por pantalla; (f) llegó sola a «Ya pagué» y en cuánto tiempo. Y grabar la pantalla, no solo el audio. Sin esa línea base, ninguna reescritura se puede comparar.
3. **Las palabras de la gente.** El plan pregunta solo dos («¿Qué palabra usás para lo de un préstamo? ¿Y de una tarjeta?»). Hacen falta unas 12: mínimo, cuota, saldo, intereses, tasa, plan, lo básico, imprevistos, ahorro o colchón, apartar, quincena o día de pago, renta o pensión. Dos preguntas por palabra: «¿Qué quiere decir?» y «¿Cómo le dice usted?».
4. **El mapa de textos por estado.** Qué texto sale en qué pantalla y en qué situación. Sin eso, una reescritura deja textos viejos en los estados raros (sección 2.7). La sección 2.9 lo empieza.
5. **El presupuesto de palabras con el alto real.** La tabla de 2.1 ya es la línea base a 797, 664 y 548. Cualquier propuesta se debería medir contra esas columnas, no contra 844.
6. **El teclado.** Una captura del iPhone de Wilmer con el teclado abierto en la pregunta 1, en el paso 1 de Armá tu plan y en «Ya pagué».

---

## 5. Lista priorizada de huecos

| # | Hueco | Por qué importa | Cuánto cuesta cerrarlo | ¿Lo cerré? |
|---:|---|---|---|---|
| 1 | Qué teléfono usó ella, Safari o instalada, noche, letra, idioma, qué ejemplo | Decide cuál de las columnas de 2.1 vale. Cambia si «Español» se veía, si «próximos pasos» se cortaba y si el gris era de día o de noche | 5–10 min de Wilmer | **Medí todas las columnas.** Falta que Wilmer diga cuál |
| 2 | El alto real (797 instalada, 664 Safari) | Todo lo «a la vista» de M1–M4 salió de 844 o 568. A 797 y 664 cambian el idioma, «Entrar», «Confirmar pago» y el corte de Hoy | 1 h de agente | **Sí** (2.1). Los altos son aproximados |
| 3 | Línea base con personas y marcas para lo que le pasó a ella | Sin eso no hay contra qué comparar una reescritura. El plan de pruebas no mide recorrido, desplazamiento, idioma, letra ni Progreso | 30 min para agregar 6 marcas y la grabación de pantalla; las sesiones ya están planeadas (20–25 h) | No (necesita personas) |
| 4 | Las palabras de la gente de aquí | La reescritura va a elegir palabras. M4 muestra que el problema es de conceptos, no de largo de frase. No hay fuente tica | 5 min por sesión, o una encuesta de 12 palabras a 10 personas | No |
| 5 | Estados de fin y de apuro (sin deudas, todo pagado, no alcanza) | Dicen cosas que se contradicen («Revisá una tasa» con ₡0; «Orden de ataque» con 0 deudas; «hablar con el banco» a quien no tiene banco). Su perfil cae en «no alcanza» | — | **Sí** (2.7), medido y citado |
| 6 | Uso continuado y Progreso con el tiempo | Wilmer quiere algo directo, sin repetir. Nada se acorta (177–199 palabras todo el año) y Progreso crece sin tope (12,3 pantallas a dos años) | — | **Sí** (2.4, 2.5) |
| 7 | Consejos que iluminan algo que no cabe | Momento 4: no entendió los consejos. «Tu álbum» se ve al 16–41 % | — | **Sí** (2.3) |
| 8 | El idioma después de «Begin» | Momento 1. En inglés, pasada la bienvenida, no hay salida | — | **Sí** (2.2) |
| 9 | Mapa de textos por estado (qué claves no vio nadie) | Evita que la reescritura olvide pantallas: quedan 164 claves vivas y 1.813 palabras que nadie vio en pantalla | 1–2 h de agente: correr las 20 pruebas del repo con `t()` envuelto (el respaldo y los consejos del día son lo grueso) | **A medias** (2.9): subí de 494 a 594 claves alcanzadas |
| 10 | 8 deudas y nombres largos | Mucha gente tica tiene varias deudas. Hoy llega a 5,8 pantallas y se pierden montos en la lista | — | **Sí** (2.6) |
| 11 | El teclado del iPhone | Puede tapar «Siguiente» en las preguntas y en Armá tu plan | 5 min de Wilmer (3 capturas) | No (Chromium no lo muestra) |
| 12 | Qué quiso decir «la primera pregunta», «la segunda pantalla» y dónde salió «mínimos» | Es el único punto donde el relato choca con la app. Si «mínimos» vino de la explicación en voz, el arreglo es otro | 5 min de Wilmer | No |
| 13 | Noche | Si ella usaba modo oscuro, el gris no era el problema principal: la jerarquía por color se aplana | 1 h de agente para todas las pantallas | **A medias** (4 pantallas, 2.8) |
| 14 | Velocidad de lectura de 60+ en español | Hace falta para decidir cuántas palabras caben en un aviso de 2,6 s o en una pantalla | Buscar fuente (bloqueada aquí) o cronometrar en la beta | No |
| 15 | Fuentes leídas solo por resumen | Casi toda la evidencia de R1–R4. Un número mal copiado en un resumen pasa sin control | Abrir los PDF desde otra red; 2–4 h | No |
| 16 | Cuántos usuarios tienen 1 deuda y cuántos varias | Decide si «elegir camino» es de la mayoría o de pocos | Preguntarlo en la beta (1 pregunta) o buscar datos de SUGEF | No |
| 17 | La versión que usó | Duda que dejaron M3, V3 y R3 | — | **Sí**: textos iguales en v7.40–v7.50 |
| 18 | Avisos de 2,6 s | Una instrucción que desaparece | Depende del #14 | A medias (2.10) |
| 19 | El texto del calendario | Dice el mínimo, no el pago de Hoy | — | Ya estaba en R2-07; lo confirmé |

---

## 6. Archivos (en `simplificar/r6-completitud/`)

- `comun.py`: servidor, navegador y medidor propio. Una palabra «se ve» si su renglón cae arriba de la barra de pestañas y no debajo de la tarjeta del recorrido. No cuenta lo de un desplegable cerrado ni los dígitos de los carretes de números.
- `e1_alto_real.py` → `e1_alto_real.json`: el primer uso de la tester a 6 altos, el recorrido, los consejos, Armá tu plan, «Ya pagué», y el teléfono en inglés. `e1b_captura797.py`, `e1c_ingles.py` → `e1c_ingles.json`.
- `e2_estados.py` → `e2_estados.json`: uso continuado, 12 y 24 meses, 8 deudas, estados raros y noche. `e2b_textos.py` → `e2b_textos.json`: los textos completos de los estados raros. (`e2_estados_v1_con_carretes.json` es la primera corrida, que contaba los dígitos de los carretes; no la uso.)
- `e3_cobertura.py` → `e3_cobertura_a/b/c.json` (unidas en `e3_cobertura.json`) y `e3_analisis.py` → `e3_analisis.json`: qué claves del diccionario pide la app en 9 estados, y cuáles no alcanzó nadie. `e3b_nulo.py` prueba que los 9 avisos de consola «i18n missing es null» de E3 los causó mi envoltura (Playwright llama la función que devuelve mi código con `null`), no la app.
- `e4_calendario.py` → `e4_calendario.json`, `recordatorios_ejemplo.ics`.
- `e5_plan_no_alcanza.py` → `e5_plan_no_alcanza.json`: Armá tu plan con la renta de la tester y lo básico casi igual.
- `claves_M2_M4.json`: las claves que M2 y M4 vieron en pantalla.
- `capturas/`: 68 capturas y un recorte (E1, E1b, E1c, E2, E5).
- Errores de consola de la app: 0 en E1, E1b, E1c, E2, E2b, E4 y E5. En E3, 9, todos míos (ver arriba).
- Chequeo cruzado de mi contador: da lo mismo que M1 en Hoy (159 y 177), Deudas (221 y 129), Tu plata (202), Progreso (453 y 467) y Elegir camino (164), y lo mismo que V1 en las palabras a la vista a 390×844 (Hoy 64, Deudas 58).

## Cómo llegué aquí

- **Qué supuse.**
  - Los altos de Safari (664) y de la app instalada (797) salen de tablas públicas para desarrolladores y de restar la barra de estado. No los medí en su teléfono. Cambian unos px según el modelo y la versión de iOS.
  - La tester con los mismos datos que M3 y V3 (renta ₡250.000, préstamo de ₡80.000, cuota ₡20.000), para poder comparar. Un pago por mes, el 15.
  - Para 12 y 24 meses de uso armé los pagos yo (bola de nieve simple sobre los datos de ejemplo), no con el motor de la app. Lo que importa ahí es cuántas filas hay, no los montos.
  - Las 8 deudas y los nombres largos los inventé, con nombres de bancos y comercios ticos.
  - «Cabe en la ventana» = cuánto del alto de lo que el consejo ilumina queda dentro de la parte iluminada.
- **Qué pesé más.**
  - Lo que cambia cómo se lee la sesión: el alto real y el idioma. Es barato y cambia conclusiones de M3 y V3.
  - Después, los estados en los que ella caería con su perfil (no alcanza, uso continuado, todo pagado).
  - El mapa de claves lo hice porque responde con datos la pregunta «¿qué no midió nadie?», en vez de listarlo de memoria.
- **Dudas.**
  - No sé qué teléfono usó ella. Mi lectura de que el corte de «próximos pasos» calza con 797 es una inferencia.
  - Mi recorrido toca solo el primer botón de cada tipo y se salta el respaldo, restaurar, exportar y el idioma. Por eso el respaldo sale como el hueco más grande: no lo toqué a propósito.
  - Una clave pedida por `t()` no siempre es un texto que se ve.
  - No hay fuente para la velocidad de lectura de una persona de 60+ en español; los 2 a 3 palabras por segundo son supuesto mío.
  - La primera corrida de E3 se cayó al final por un error de mi script y perdí una hora; la repetí partida en tres. Los números de arriba son de la repetición.
- **Sesgos.**
  - Soy el crítico de lo que falta: busco huecos y tiendo a encontrarlos. Por eso separé lo que medí (con número y archivo) de lo que solo señalo.
  - Estados como «sin deudas» o «todo pagado» pueden ser raros. No sé con qué frecuencia los ve la gente; los incluí porque nadie los había mirado, no porque sean los más comunes.
  - Una sola persona real guía todo. Lo que pesé por «calza con la sesión» puede ser de su caso. Lo marqué donde pude.
  - Soy el mismo tipo de modelo que los demás agentes. Si todos pasamos por alto lo mismo, esta lista también.
