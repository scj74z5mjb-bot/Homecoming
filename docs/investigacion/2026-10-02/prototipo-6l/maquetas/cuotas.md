# Compra a cuotas: tres rediseños y las cuatro frases de Hoy (spec 6l, B.5)

2026-10-01 · Maquetas estáticas para que Wilmer elija. No toqué ningún worktree ni el repo: `git status` sale vacío en los dos.

## En corto

1. **(b) y (c) no se excluyen.** (b) cambia lo que pasa al guardar una compra. (c) cambia cómo se ve el grupo en Deudas. Se pueden hacer las dos.
2. **(b) evita un error de datos.** En (a), después de guardar una compra, la siguiente vuelve a «Tarjeta». Esa pantalla trae saldo, tasa y «No la sé». Si la hija no cambia el tipo, la compra queda como tarjeta, y con «No la sé» la app le pone 36,48 %. En (b), la que sigue ya viene como «Compra a cuotas».
3. **(b) no ahorra toques en Armá tu plan.** En las dos opciones son 13 toques para 6 compras. En la hoja de Deudas sí ahorra: 14 toques contra 18. Lo que (b) quita en Armá tu plan es leer el formulario de tarjeta entre una compra y otra (144 palabras).
4. **(c) acorta Deudas un 15 %.** Son 574 px menos a 430 y 658 a 320, y 39 palabras y 23 números menos. Con más compras, la diferencia crece: (a) agrega una fila por compra y (c) se queda en una sola fila.
5. **La frase (i) dice algo que el plan no hace.** «Desde noviembre te quedan ₡15,000 más al mes» no es cierto: con el pago fijo de ₡585,000, el motor manda esos ₡15,000 a Préstamo de la cooperativa (lo medí, abajo). En la misma pantalla de Hoy, la tarjeta de abajo dice «No alcanza por ₡71,250».
6. **Recomiendo (b) + (c) y la frase (ii), «Zapatos: última cuota este mes».** Si Wilmer quiere que la frase hable de plata, la versión que cuadra con el motor es la (v). La (v) no está en la lista del spec y es propuesta mía.

## De dónde sale cada cosa

- **CSS:** el de la app unida, copiado sin cambiar nada (`.claude/worktrees/union/app/index.html`, líneas 16–407, commit `bdb94fb`). Letra B: 14, 17 y 22 px. En ninguna captura hay letra bajo 14 px.
- **HTML de partida:** el que pinta la app unida, no uno escrito a mano. Lo saqué con Playwright de una copia de solo lectura (`_src/extraer.py`), con el reloj fijo en el jueves 1 de octubre de 2026 a las 10 a. m. Lo que es de la opción está marcado en `_src/generar.py` con `# (b)` o `# (c)`. Lo demás es la app tal cual.
- **Datos:** el ejemplo «Tarjeta cara» con `loadDemo('cards')`. Tiene 4 deudas:
  - Préstamo de la cooperativa ₡244,950
  - **Tarjeta principal** ₡4,890,411
  - Préstamo familiar ₡740,000
  - Préstamo personal ₡3,055,777

  Los saldos ya traen el historial de pagos del ejemplo.
- **«Tarjeta BAC» no existe en el ejemplo.** La tarjeta se llama «Tarjeta principal». «Tarjeta BAC» solo sale como texto de ejemplo dentro del campo Nombre.
- **«Tarjeta cara» no trae compras a cuotas.** Le sumé las 6 de la maqueta de minicuotas, que dan los ₡165,000 del spec:

  | Compra | Cuota | Faltan | Día |
  |---|---|---|---|
  | Zapatos | ₡15,000 | 1 | 12 |
  | Lentes | ₡25,000 | 4 | 20 |
  | Ropa | ₡20,000 | 6 | 12 |
  | Refri (Monge) | ₡35,000 | 8 | 5 |
  | Colchón | ₡30,000 | 9 | 20 |
  | Celular en Gollo | ₡40,000 | 10 | 5 |

  Lo de más del ejemplo (₡30,000) se mantiene, como lo guarda Armá tu plan (pagos + lo de más). Los pagos dan ₡555,000 y el pago al mes, ₡585,000.
- **Con esas compras, el ejemplo no alcanza.** Hoy dice «No alcanza por ₡71,250» en «Hasta que te paguen». No es un error de la maqueta. Es lo que la app calcula: ₡1,200,000 − ₡650,000 de lo básico − ₡585,000 − ₡20,000 de ahorro − ₡16,250 al mes de gastos del año. No lo escondí.
- **El nombre «Ana» lo puse yo.** El ejemplo no trae nombre.
- **Capturas:** 430 × 932 y 320 × 568, día y noche, `device_scale_factor = 2`. Hay cuatro tipos:
  - `abre`: lo que se ve sin desplazar.
  - `entera`: la página o la hoja completa, sin la barra de pestañas encima.
  - `tusdeudas`: Deudas con la tarjeta «Tus deudas» arriba.
  - `grupo`: Deudas con el grupo de cuotas arriba.
- **Resultado técnico:** 112 capturas, 0 errores de consola y 0 desbordes a lo ancho.
- **Letra:** Chromium en Linux no tiene San Francisco. Los cortes de línea en el iPhone pueden caer distinto.
- **Cómo conté:** «palabras» es todo lo que tiene letras. «Datos» son los números y montos. «Al abrir» cuenta solo las palabras enteras a la vista, sin lo que tapa la barra de pestañas. La cabecera y las pestañas no cuentan, porque son iguales en todas.

## Medidas

| Pantalla | Palabras + datos | Al abrir a 430 | Al abrir a 320 | Alto a 430 | Alto a 320 | Dónde queda el botón que importa |
|---|---|---|---|---|---|---|
| (a) Armá tu plan, compra llena (4 anotadas) | 123 + 9 | 83 + 7 | 34 + 7 | 1,71 pantallas | 3,08 | «Guardar y agregar otra» en y = 1339 (430) y 1492 (320) |
| (a) lo que sale después de guardarla | 144 + 10 | 72 + 8 | 36 + 8 | 1,79 | 3,17 | vuelve a «Tarjeta»; «Ya anoté todas» en y = 1476 y 1603 |
| (b) la pregunta en Armá tu plan | **28 + 4** | 28 + 4 | 28 + 4 | 1,00 | 1,17 | los tres botones a la vista; «Ya anoté todas» en y = 434 y 468 |
| (b) después de «Sí, anotar otra» | 119 + 8 | 85 + 8 | 36 + 8 | 1,65 | 2,98 | ya viene como «Compra a cuotas» |
| (a) hoja «Nueva deuda» con la compra llena | 75 + 2 | 74 + 2 | 51 + 0 | 1,08 | 1,98 | «Guardar» en y = 927 de 932: hay que desplazar en los dos tamaños |
| (b) la pregunta en la hoja | **18 + 2** | 18 + 2 | 18 + 2 | cabe | cabe | los dos botones a la vista |
| (b) hoja después de «Sí, anotar otra» | 69 + 0 | 69 + 0 | 51 + 0 | cabe | 1,77 | «Guardar» a la vista a 430; a 320 hay que desplazar |
| (a) Deudas | 325 + 77 | 64 + 8 | 23 + 2 | 3 701 px (3,97) | 4 632 px (8,15) | grupo en y = 2871 / 3676; «+ Agregar una deuda» en 3502 / 4433 |
| (c) Deudas, grupo cerrado | **286 + 54** | 64 + 8 | 23 + 2 | 3 127 px (3,36) | 3 974 px (7,00) | grupo en y = 2853 / 3658; «+ Agregar» en 2928 / 3775 |
| (c) Deudas, grupo abierto | 331 + 78 | 64 + 8 | 23 + 2 | 3 718 px | 4 670 px | 17 y 38 px más que (a): la fila-puerta es más alta que el rótulo |
| Hoy con la frase (i) | 87 + 11 | 51 + 6 | 21 + 3 | 1,44 | 2,64 | la tarjeta de cuotas en y = 615–741 (430) y 636–789 (320) |

Toques para anotar 6 compras seguidas, con los 4 campos de cada una aparte:

| Dónde | (a) | (b) |
|---|---|---|
| Armá tu plan | 13: tipo + «Guardar y agregar otra» por compra, y «Ya anoté todas» | 13: tipo una vez, «Guardar y agregar otra» ×6, «Sí» ×5 y «Ya anoté todas» en la pregunta |
| Hoja de Deudas | 18: «+ Agregar», tipo y «Guardar» por compra | 14: la primera igual (3), las otras 5 con «Sí» y «Guardar» (10), y «No, ya está» al final (1) |

## (a) A tal cual

**Qué cambia:** nada. Es lo que construyó el carril 2 y quedó en la unión:
- tres cajas: cuánto pagás al mes, cuántas cuotas faltan contando la de este mes, y qué día te la cobran;
- la línea calculada: «Te faltan ₡100,000. Termina en enero de 2027.»;
- en Deudas, el rótulo «Tus cuotas · ₡165,000 al mes» con una fila por compra;
- en Hoy, la frase (i).

**Palabras:**
- Armá tu plan: 123 + 9.
- Hoja: 75 + 2. Casi la mitad son las dos ayudas: la del tipo (27 palabras) y la de «si ya viene dentro del pago mínimo» (14).
- Deudas: 325 + 77.
- Hoy: 87 + 11.

**Qué se gana:**
- No hay que escribir nada nuevo, ni textos ni pruebas.
- Cada compra está a la vista en Deudas, con cuánto falta («faltan 4»).
- Esto es lo que la hija quiere ver bajar.

**Qué se pierde:**
- **Después de guardar una compra, la que sigue vuelve a «Tarjeta».**
  - Esa pantalla trae saldo, tasa, «No la sé» y «¿Dónde la encuentro?»: 144 palabras.
  - Para anotar otra compra hay que volver a tocar el tipo, debajo de la lista de lo ya anotado.
  - Si no lo toca, la compra queda como tarjeta. Con «No la sé», la app le pone 36,48 %. Es la trampa 1 del informe de minicuotas, que el tipo nuevo vino a quitar.
- **En la hoja de Deudas, «Guardar» no se ve al abrir, ni a 430.** Queda en y = 927 de 932.
- **Deudas crece una fila por compra:** unos 100 px a 430 y 117 a 320 por cada una (sale de la resta entre (a) y (c)). Con 6 compras son 4 pantallas a 430 y 8 a 320.
- **Las compras salen dos veces en Deudas:**
  - en «Cuánto va a cada deuda este mes» (10 filas);
  - en «Tus deudas».

**A 320:**
- Al abrir Armá tu plan se leen 34 palabras: el título y la lista de lo anotado. El tipo queda fuera de la vista y sale «Más abajo».
- En la hoja, «¿Cuántas cuotas faltan, contando la de este mes?» se parte en 4 líneas. «¿Cuánto pagás al mes?» ocupa 2. Los campos quedan alineados abajo, como pide la regla.
- «¿Qué día te la cobran?» va solo en su fila, a media anchura.
- **En Hoy, la tarjeta de cuotas no se ve al abrir.** Empieza en y = 636 y la vista termina en unos 488 por las pestañas. Pasa con las cuatro frases. A 430 sí se ve.

**Capturas en `a/`:**
- `paso1-*` y `paso1-sigue-*`: Armá tu plan.
- `hoja-*`: la hoja de Deudas.
- `deudas-*`, en `abre`, `entera`, `tusdeudas` y `grupo`.
- `hoy-*`.

## (b) A con «¿Otra compra a cuotas?»

**Qué cambia.** Después de guardar una compra a cuotas, antes de seguir, la app confirma lo que guardó y pregunta. Es igual en los dos lugares:
- **Armá tu plan** (`paso1-otra`). Sale una pantalla corta:
  - el título «¿Otra compra a cuotas?»;
  - la confirmación «✓ Ya anoté Lentes: ₡25,000 al mes hasta enero de 2027.»;
  - tres botones: «Sí, anotar otra», «No, una tarjeta o préstamo» y «Ya anoté todas».

  Con «Sí», la que sigue ya viene como «Compra a cuotas» (`paso1-sigue`).
- **Hoja de Deudas** (`hoja-otra`). Al tocar «Guardar», la hoja no se cierra. Sale la misma confirmación con «Sí, anotar otra» y «No, ya está». Con «Sí», la hoja vuelve vacía y ya como «Compra a cuotas» (`hoja-2`).

**Lo que interpreté yo:**
- El spec dice «antes de salir», y eso calza con la hoja. En Armá tu plan no se sale: el botón ya dice «Guardar y agregar otra».
- Ahí había dos maneras de hacerlo:
  - **W1:** sin pantalla nueva. La que sigue viene como compra y el título dice «¿Otra compra a cuotas?».
  - **W2:** la pregunta con botones.
- Hice W2 porque en W1 el título pregunta y la respuesta está unos 1 100 px más abajo («Guardar y agregar otra» en y = 1284). Además, el título queda mal si la persona cambia el tipo a tarjeta.
- W1 es más barato de construir y no agrega pantalla. Si Wilmer prefiere W1, es un cambio de 2 líneas.

**Palabras:**
- La pregunta: 28 + 4 en Armá tu plan y 18 + 2 en la hoja. Entra entera en los dos tamaños.
- El formulario que sigue: 119 + 8, contra 144 + 10 del de tarjeta que sale en (a).

**Qué se gana:**
- **Se quita el error de anotar una compra como tarjeta** cuando hay varias seguidas, que es el caso de la hija.
- **«Ya anoté todas» queda arriba** después de la última compra: y = 434 en vez de 1476 a 430, y 468 en vez de 1603 a 320.
- **La persona ve qué quedó guardado y hasta cuándo** antes de seguir. En (a) solo ve «Lentes · ₡100,000» en la lista. Eso es el saldo y no la cuota.
- **En la hoja de Deudas, 4 toques menos** con 6 compras (14 contra 18).

**Qué se pierde:**
- **Una pantalla más por compra en Armá tu plan, sin ahorrar toques** (13 contra 13). El toque del tipo pasa a ser el toque de «Sí».
- **Un toque más para cerrar la hoja** («No, ya está»), o deslizarla hacia abajo.
- **Tres botones en Armá tu plan.** «No, una tarjeta o préstamo» es el más flojo. Otra forma posible: «No, otro tipo de deuda».
- **Cinco textos nuevos con su inglés** (lista abajo) y una prueba nueva.
- **Ojo, viene de antes y (b) lo empeora.** Cada compra anotada desde la hoja de Deudas se come lo de más:
  - la hoja sube el pago solo si queda bajo los pagos (`if(S.budget<mins())`);
  - con «Tarjeta cara» (lo de más ₡30,000), anotar Zapatos lo baja a ₡15,000 y anotar Lentes después lo deja en ₡0;
  - es la decisión pendiente de 6e9 v2 («qué pasa con lo de más al agregar una deuda desde Deudas»);
  - (b) hace más fácil anotar muchas compras por ese camino, así que esto se nota más.

**A 320:**
- Las dos preguntas entran enteras, con todos los botones a la vista: el último termina en y = 520 en Armá tu plan y en y = 546 en la hoja.
- La hoja vacía de `hoja-2` mide 1,77 pantallas y «Guardar» queda abajo, igual que en (a).

**Capturas en `b/`:** `paso1-otra-*`, `paso1-sigue-*`, `hoja-otra-*` y `hoja-2-*`.

## (c) A con el grupo cerrado en Deudas

**Qué cambia.** El rótulo y las 6 filas se vuelven una sola fila-puerta, con la cara de la puerta única (17 px, azul, flecha, 44 px):
- primera línea: «Tus cuotas · ₡165,000 al mes»;
- segunda línea, en gris: «6 compras · la próxima termina en octubre».

Se abre ahí mismo al tocarla. La flecha gira hacia abajo y aparecen las mismas 6 filas de (a). Hoy, Armá tu plan y la hoja no cambian.

**Palabras:**
- Deudas, cerrado: 286 + 54.
- Deudas, abierto: 331 + 78.

**Qué se gana:**
- **574 px menos a 430 y 658 a 320**, que es un 15 % y un 14 % de la pantalla.
- **«+ Agregar una deuda» sube** de y = 3502 a 2928 a 430, y de 4433 a 3775 a 320.
- **El tamaño ya no depende de cuántas compras haya.** Con 12 compras, (a) agrega unos 600 px más. (c) no agrega nada.
- **La fila cerrada responde lo que la hija pregunta** («¿cuánto pago en cuotas y cuándo se me acaba una?») sin abrir nada.

**Qué se pierde:**
- **Ver cuánto le falta a cada compra cuesta un toque.** Para quien quiere verlas bajar, eso pesa.
- **Es una forma nueva de tocar.** Todas las demás puertas de la app abren una hoja; esta se abre en el mismo lugar. Wilmer tendría que decidir: ¿ahí mismo o en una hoja «Tus cuotas»?
  - Me inclino por ahí mismo. Así, tocar una compra abre su hoja directo, sin una hoja encima de otra.
  - Lo que no sé es si alguien que no lee la flecha entiende que se abre. Eso lo dice la prueba con personas.
- **El ahorro es menor de lo que parece.** Las compras siguen saliendo en «Cuánto va a cada deuda este mes», que tiene 10 filas. (c) no toca esa lista.
- **«La próxima termina en octubre» se lee raro en octubre.** Es el texto del spec. Hoy es 1 de octubre y lo natural sería «la próxima termina este mes». Eso es una clave más.
- **Faltan textos para dos casos:** cuando ya terminó todas, y cuando la que termina primero ya está en cero.
- **Choque con el número de arriba:** «Debés en total» dice «En 10 deudas» y el grupo dice «6 compras». Cuadra si uno suma, pero hay que sumar.

**A 320:**
- La fila cerrada ocupa 105 px.
- «Tus cuotas · ₡165,000 al mes» se parte en dos líneas y el gris en otras dos.
- La flecha queda centrada y a la vista.
- Abierta, son 8,22 pantallas, casi lo mismo que (a).

**Capturas en `c/`:**
- `deudas-*`: cerrado.
- `deudas-abierta-*`: abierto.
- Cada una en `abre`, `entera`, `tusdeudas` y `grupo`. Para comparar con (a), sirve `grupo`.

## La frase de Hoy cuando una termina este mes

Lámina en `frases/`. Muestra las cuatro frases una debajo de otra, en la tarjeta tal como sale en Hoy, con el rótulo «Tus cuotas». Debajo van las mismas cuatro cuando terminan dos, y aparte la (v).

Para ver el plural supuse que Ropa tiene una sola cuota. Los plurales de (ii), (iii) y (iv) los escribí yo: la app hoy solo tiene el de (i). En (ii) usé «últimas cuotas» porque «Zapatos y Ropa: última cuota» suena mal.

| | Frase | Palabras (sin el rótulo) | Líneas a 430 / 320 | Alto de la tarjeta a 430 / 320 | Con dos | Inglés propuesto |
|---|---|---|---|---|---|---|
| (i) | Este mes terminás una: Zapatos. Desde noviembre te quedan ₡15,000 más al mes. | 12 + 1 dato | 2 / 3 | 127 / 153 px | Este mes terminás 2: Zapatos, Ropa. Desde noviembre te quedan ₡35,000 más al mes. | This month you finish one: Zapatos. From November on you have ₡15,000 more a month. (ya está) |
| (ii) | Zapatos: última cuota este mes. | 5 | 1 / 2 | 100 / 127 | Zapatos y Ropa: últimas cuotas este mes. | Zapatos: last installment this month. |
| (iii) | Una menos este mes: Zapatos. | 5 | 1 / 2 | 100 / 127 | Dos menos este mes: Zapatos y Ropa. | One less this month: Zapatos. |
| (iv) | Este mes cerrás Zapatos. | 4 | 1 / 1 | 100 / 100 | Este mes cerrás Zapatos y Ropa. | This month you pay off Zapatos. |
| (v) aparte | Este mes terminás Zapatos. Desde noviembre, esos ₡15,000 van a Préstamo de la cooperativa. | 13 + 1 dato | 3 / 4 | 153 / 179 | Este mes terminás 2: Zapatos y Ropa. Desde noviembre, esos ₡35,000 van a Préstamo de la cooperativa. | This month you finish Zapatos. From November, that ₡15,000 goes to Préstamo de la cooperativa. |

**Lo que medí sobre (i).** Corrí el motor de la unión (`simulate` con `trace`) en `_src/verificar_libera.py`, con el pago fijo de ₡585,000:

| Orden | Octubre | Noviembre, sin Zapatos | Diferencia |
|---|---|---|---|
| La más pequeña primero | Préstamo de la cooperativa ₡55,000 | Préstamo de la cooperativa ₡70,000 | +₡15,000 |
| La más cara primero | Tarjeta principal ₡260,000 | Tarjeta principal ₡275,000 | +₡15,000 |

Los ₡15,000 de Zapatos no le quedan a la persona: van a la deuda que sigue. Es lo mismo que el spec ya dice en D1: «Cuando una se termina, va a la siguiente». «Hasta que te paguen» tampoco sube, porque usa el mismo pago fijo.

Así que (i) promete plata que la lista del mes de noviembre va a mandar a otra deuda. Con «Tarjeta cara» más las compras, además, lo contradice la tarjeta de abajo («No alcanza por ₡71,250»).

**Qué gana y qué pierde cada una:**
- **(i):**
  - Gana: es la única de la lista que dice para qué sirve que una termine.
  - Pierde: lo que dice no pasa en el plan. Es la más larga: 3 líneas a 320.
- **(ii):**
  - Gana: usa «cuota», la palabra del estado de cuenta y la que la app ya usa para las compras (D1). Dice el hecho sin prometer nada. Su plural sale limpio.
  - Pierde: no dice qué pasa después ni qué día toca. Una variante igual de corta y más concreta sería «Zapatos: última cuota el 12». Esa es nueva y no está en la lámina.
- **(iii):**
  - Gana: tiene tono de logro.
  - Pierde: antes de pagar, «una menos» todavía no es cierto. Además, el nombre llega al final, después de los dos puntos.
- **(iv):**
  - Gana: es la más corta, la única que no se parte a 320, y pone la acción en la persona.
  - Pierde: tengo una duda que no pude confirmar. En Costa Rica, «cerrar» una tarjeta o una cuenta es darla de baja, y lo que se dice para pagar del todo es «cancelar». «Este mes cerrás Zapatos» podría leerse como que hay que ir a cerrar algo. Eso se resuelve preguntándole a la tester, no yo.
- **(v):**
  - Gana: dice lo que de verdad hace el plan.
  - Pierde: es la más larga (4 líneas a 320). El nombre de la deuda cambia con el orden: con «la más cara primero» es Tarjeta principal. Y cuando ya no quedan deudas con interés, va a la compra más pequeña (D1). Son tres claves y un caso más que probar.

**A 320, con cualquier frase:** la tarjeta de cuotas de Hoy no se ve sin desplazar. Queda debajo del pago, a y = 636. El largo de la frase no cambia eso. A 430 se ve con las cuatro.

## Recomendación

- **Hacer (b) y (c) juntas.**
  - (b), porque quita el único error de datos de este frente: que una compra quede como tarjeta con 36,48 %. Ese error aparece justo en el caso por el que existe el tipo, una persona con muchas compras. Además, pone «Ya anoté todas» a la vista.
  - (c), porque Deudas deja de crecer con cada compra, y la fila cerrada dice lo que la hija pregunta.
- **Si solo va una, que sea (b).** (c) solo acorta la pantalla.
- **Para la frase, la (ii).** Dice el hecho con la palabra del estado de cuenta, en 5 palabras, y no promete plata que el plan manda a otra deuda.
  - Si Wilmer quiere la plata en la frase, la (v), no la (i).
  - La (i), que usa hoy el prototipo, habría que cambiarla igual, aunque no se elija ninguna otra.
- **Antes de decidir (c), una pregunta:** ¿el grupo se abre ahí mismo o en una hoja? Lo ideal es probarlo con la tester y su hija.

## Textos nuevos que piden aprobación (regla 7: español e inglés juntos)

| Dónde | Español | Inglés |
|---|---|---|
| (b) título | ¿Otra compra a cuotas? | Another installment purchase? |
| (b) confirmación | ✓ Ya anoté {name}: {cuota} al mes hasta {month}. | ✓ Saved {name}: {cuota} a month until {month}. |
| (b) sí | Sí, anotar otra | Yes, add another |
| (b) no, en Armá tu plan | No, una tarjeta o préstamo | No, a card or a loan |
| (b) no, en la hoja | No, ya está | No, that's all |
| (c) segunda línea | {n} compras · la próxima termina en {month} | {n} purchases · the next one ends in {month} |
| (c) si es este mes | {n} compras · la próxima termina este mes | {n} purchases · the next one ends this month |
| frase (ii) | {name}: última cuota este mes. / {names}: últimas cuotas este mes. | {name}: last installment this month. / {names}: last installments this month. |
| frase (iii) | Una menos este mes: {name}. / Dos menos este mes: {names}. | One less this month: {name}. / Two less this month: {names}. |
| frase (iv) | Este mes cerrás {name}. | This month you pay off {name}. |
| frase (v) | Este mes terminás {name}. Desde {month}, esos {amount} van a {target}. | This month you finish {name}. From {month}, that {amount} goes to {target}. |

## Visto de paso (fuera de este frente, no lo toqué)

- **Un texto de Tu plan que no dice nada útil.** Con estas compras, Tu plan dice: «Con los dos órdenes, la primera en quedar en cero es Zapatos: en 1 mes si pagás primero la más pequeña, en 1 mes si pagás primero la más cara.»
  - Zapatos termina sola, con su cuota, en cualquier orden.
  - La frase compara dos cosas iguales.
  - `firstToFall` debería saltarse las compras a cuotas.
- **El texto de ejemplo del campo Nombre** dice «Tarjeta BAC, préstamo, carro…» también cuando el tipo es «Compra a cuotas». Para compras podría decir «Zapatos, refri, celular…». Es una clave nueva.
- **Al abrir Armá tu plan para revisar** con «Tarjeta cara», las 4 deudas ya anotadas empujan el formulario fuera de la primera pantalla, aun a 430. Con 6 compras más, la lista llega a 10 filas: unos 520 px a 430, según lo que mide con 5. Pasa en las tres opciones.

## Archivos

- Informe: `cuotas/informe.md` (este).
- Maquetas, que se navegan por `#`:
  - `cuotas/a/index.html`: `#paso1`, `#paso1-sigue`, `#hoja`, `#deudas`, `#hoy`.
  - `cuotas/b/index.html`: `#paso1-otra`, `#paso1-sigue`, `#hoja-otra`, `#hoja-2`.
  - `cuotas/c/index.html`: `#deudas` (cerrado; se puede tocar el grupo) y `#deudas-abierta`.
  - `cuotas/frases/index.html`: `#lamina`.
- Comunes:
  - `cuotas/_comun/app.css` (la unión, sin tocar);
  - `maqueta.css`, con lo que agrega la maqueta, cada regla explicada;
  - `mock.js`, con el tema del teléfono, las pantallas por `#`, «Más abajo» copiado de la unión y el grupo de (c);
  - `art/`, las 5 ilustraciones de día y de noche que pinta la app.
- Scripts en `cuotas/_src/`:
  - `extraer.py`, `generar.py` y `capturar.py`;
  - `verificar_libera.py`, para lo de la frase (i);
  - `alturas.py`, para el alto de las tarjetas;
  - medidas en `medidas.json` y `frases.json`;
  - lista de capturas en `capturas.txt`.

## Skills

- **Usé `artifact-design`, a medias.** Usé «respetar lo que ya existe»: los tokens, la letra B y el CSS de la app sin cambiar. Dejé fuera lo de paleta y tipografía propias, el proceso editorial y publicar. Las maquetas tienen que verse como la app y no se publican como artefacto.
- **No aplicaba `dataviz`:** no hay gráficos.
- **Los demás skills de la lista** (documentos, presupuestos, código) no tienen que ver con maquetas HTML.

## Cómo llegué aquí

- **Supuse:**
  - Las 6 compras de la maqueta de minicuotas, encima de «Tarjeta cara», porque el spec habla de ₡165,000 y 6 compras, y el ejemplo no trae ninguna.
  - El nombre «Ana».
  - El reloj el 1 de octubre, para que Zapatos termine «este mes» como en el spec.
  - En (b), la pregunta con botones también en Armá tu plan (W2). Es una lectura mía del «antes de salir».
  - En (c), que el grupo se abre ahí mismo.
- **Pesé más:**
  - Que nada sea inventado: el HTML y los números salen de la app unida y del motor.
  - Los errores de datos (anotar una compra como tarjeta) por encima de los pixeles.
  - Que la frase de Hoy no diga algo que el plan no hace.
- **Dudas:**
  - Si «cerrás» se entiende como «pagar del todo» en Costa Rica.
  - Si alguien entiende que la fila de (c) se abre.
  - Si la pantalla extra de (b) en Armá tu plan cansa más de lo que ayuda: los toques son iguales.
  - Los cortes de línea en un iPhone real.
- **Sesgos posibles:**
  - Soy el mismo modelo que escribió las opciones de la sección B, y puedo tender a defender lo que es fácil de medir (palabras, pixeles) sobre lo que siente una persona.
  - Conté toques con un recorrido ideal, sin errores ni dudas.
  - El hallazgo sobre la frase (i) me pudo inclinar contra ella más allá de lo justo. Si el motor cambiara para devolver esa plata a la persona, la (i) volvería a ser cierta.
