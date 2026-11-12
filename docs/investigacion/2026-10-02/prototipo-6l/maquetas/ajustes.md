# Ajustes B: tres rediseños (spec 6l, B.4)

Maquetas estáticas para que Wilmer elija. No toqué ningún worktree ni el repo.

## De dónde sale cada cosa

- **CSS:** el de la app unida (`.claude/worktrees/union/app/index.html`, líneas 16–407), copiado sin cambiar nada. Letra B: 14, 17 y 22 px. Medí las tres opciones y no hay nada bajo 14 px.
- **Textos y números:** los que pinta la app unida con «Tarjeta cara». Los saqué con `loadDemo('cards')` y `shSettings()`, con Playwright y solo leyendo (`_src/extraer.py`). Ajustes muestra lo que te llega (₡1,200,000), las horas (173), lo básico (₡650,000), el día de pago (15) y el ahorro (₡20,000). En «Más», el ejemplo «Tarjeta cara» sale marcado con ✓.
- **Las 4 deudas no salen en Ajustes.** En ninguna de las tres opciones. Otra cosa: la tarjeta del ejemplo se llama «Tarjeta principal», no «Tarjeta BAC».
- **El nombre «Ana» lo puse yo.** El ejemplo no trae nombre.
- **La opción (a) es lo que la app unida ya pinta hoy.** Es el mismo HTML. Cambian dos cosas: «Auto» marcado en vez de «Claro», y el campo del nombre sin el anillo azul. La app enfoca ese campo a los 300 ms de abrir. Lo comparé con capturas de la app real en `_src/real-ajustes-*.png`.
- **«Más» es igual en las tres opciones.** Por eso solo lo capturé en `a/`. Trae moneda, 7 ejemplos, archivos y recorrido, y de último «Borrar todo y empezar de cero» en rojo (`door danger`).
- **Cada `index.html` se navega.** Las puertas cambian de pantalla con el `#`: `#ajustes`, `#mas`, `#respaldo`, `#dato-pago`, `#dato-llega`, `#numeros`.

## Medidas (Playwright, 430 × 932 y 320 × 568, día y noche, device_scale_factor = 2)

Para contar, separé así:
- **Palabras:** todo lo que tiene letras (títulos, rótulos, botones, ayudas).
- **Datos:** los números de los campos y de las filas.

«Al abrir» es lo que se lee sin desplazar. Una «pantalla» es la altura que se ve de la hoja. 0 errores de consola y 0 desbordes a lo ancho en las 40 capturas.

| | Ajustes, todo | Al abrir a 430 | Al abrir a 320 | Pantallas a 320 | Toques para cambiar el día de pago | Llegar a «Más» |
|---|---|---|---|---|---|---|
| (a) tal cual | 73 palabras + 6 datos | 64 + 6 | **24 + 3** | **2,13** | 3 (⚙, campo, Guardar) + desplazar a 430 y a 320 | desplazar en las dos (a 320, unas 2 pantallas) |
| (b) una fila por dato | 42 + 6 | 42 + 6 (cabe entera) | 28 + 4 | 1,49 | 3 (⚙, fila, Guardar); a 320 un desplazamiento corto | a 430 a la vista; a 320 desplazar |
| (c) dos pantallas | pantalla 1: **31 + 0**; pantalla 2: 57 + 6 | 31 (cabe entera) | 31 (cabe entera) | 1,00 y 1,38 | **4** (⚙, «Tus números», campo, Guardar); a 320 desplazar hasta Guardar | a la vista en las dos |
| «Más» (igual en las tres) | 197 + 10 | 123 + 8 | 59 + 4 | 3,25 | — | — |

Hojitas de un dato en (b):
- «Día de pago»: 4 palabras y 1 dato.
- «Lo que te llega al mes»: 37 palabras y 1 dato, porque lleva la ayuda de la quincena.

Las dos caben enteras y con «Guardar» a la vista, a 430 y a 320.

## (a) B tal cual

**Qué cambia:** nada. Es lo que construyó el carril 2 y quedó en la unión:
- arriba, idioma y tema;
- después, «Tus números» con 6 campos y un solo «Guardar»;
- al final, «Tu respaldo ›» (sin estado) y «Más ›».

**Qué se gana:**
- No hay que escribir código, ni textos nuevos, ni cambiar las 11 pruebas que tocan esos campos.
- Si cambiás tres números, lo hacés en una sola hoja y con un solo «Guardar».
- La ayuda de la quincena está a la vista junto al campo.

**Qué se pierde:**
- **Es la hoja más larga:** 73 palabras.
- **«Guardar» no se ve completo al abrir, ni a 430:** empieza en y = 924 de 932. Para guardar siempre hay que desplazar.
- **Los montos se ven sin separador de miles** («1200000»), porque son campos. En el resto de la app la plata sale como «₡1,200,000».
- **«Tu respaldo» y «Más» quedan abajo de todo.** A 430 empiezan en y = 1053, ya fuera de la vista. Para llegar a «Borrar todo» hay que desplazar dos veces, una en Ajustes y otra en «Más».

**A 320:**
- Al abrir se leen 24 palabras: idioma, tema, «Tus números», el nombre y los rótulos de la primera fila.
- «Día de pago» está en y = 744, en una hoja que se ve hasta 568.
- Tres rótulos se parten en dos líneas: «Lo que te llega al mes», «Horas que trabajás al mes» y «Lo básico al mes». Quedan alineados abajo, como pide la regla de las filas de dos campos.

Capturas: `a/ajustes-{430,320}-{dia,noche}-{abre,entera}.png` y `a/mas-{430,320}-{dia,noche}-{abre,entera}.png`.

## (b) B con una fila-puerta por dato

**Qué cambia:**
- Los 6 campos pasan a ser 6 filas-puerta con su valor: «Cómo te llamo · Ana ›», «Lo que te llega al mes · ₡1,200,000 ›», «Horas que trabajás al mes · 173 ›», «Lo básico al mes · ₡650,000 ›», «Día de pago · 15 ›» y «Ahorro al mes · ₡20,000 ›».
- Cada fila abre una hojita con el nombre del dato de título, un campo y «Guardar».
- La ayuda de la quincena se va a la hojita de «Lo que te llega al mes», que es el único dato del que habla.
- Idioma, tema, «Tu respaldo ›» y «Más ›» quedan igual que en (a).

**Qué se gana:**
- **42 palabras en vez de 73.** A 430 cabe todo en una pantalla, «Más» incluido (y = 856).
- **Los montos se leen como en el resto de la app** («₡1,200,000»), sin campos a la vista. Es lo que pidió la hija.
- **Cualquier dato se cambia con 3 toques, y «Guardar» siempre se ve.**
- **El «Cambiar» del recibo calza:** «Hasta que te paguen» ya abre Ajustes en un campo exacto (`data-f="sSal"` y `data-f="sFund"`). Con (b), ese «Cambiar» abre la hojita de ese dato y nada más.
- **La hojita enfoca su único campo, que es justo lo que se quiere.** Hoy `openSheet` enfoca el primer campo de la hoja, que en Ajustes es el nombre.
- **No hay textos nuevos.** Los títulos de las hojitas son los rótulos que ya existen en español y en inglés.

**Qué se pierde:**
- **Cambiar tres números son tres hojitas y tres «Guardar».**
- **Se ven 8 filas azules seguidas.** La puerta única (F4) pinta de azul el rótulo, el valor y la flecha. La pantalla queda casi toda en azul. Si es demasiado, lo decide Wilmer mirando la captura.
- **El campo de la hojita no tiene rótulo propio.** El título de la hoja cumple esa función, y para lectores de pantalla va con `aria-labelledby`.
- **Hay más código:**
  - una hojita con parámetro;
  - guardar un solo dato, con la misma validación de `settings-save`;
  - volver a Ajustes con el valor nuevo (6e8 ya vuelve a la hoja de origen);
  - actualizar las 11 pruebas que hoy escriben en `#sSal`, `#sPay` y los demás.
- **No pude medir el teclado del iPhone sobre una hoja corta.** Con Chromium no se puede.

**A 320:**
- La hoja ocupa 1,49 pantallas.
- **«Día de pago» queda 18 px bajo el borde** (y = 586, la hoja se ve hasta 568). Hay que desplazar un poco para encontrarlo. Si se sube al segundo lugar de la lista, se ve al abrir. No lo cambié: la maqueta respeta el orden de los campos.
- «Lo que te llega al mes» se parte en dos líneas al lado de «₡1,200,000» (fila de 67 px). Las demás filas miden 44 px.

Capturas:
- `b/ajustes-{430,320}-{dia,noche}-abre.png`
- `b/ajustes-320-{dia,noche}-entera.png` (a 430 no hace falta: la hoja cabe)
- `b/dato-pago-{430,320}-{dia,noche}-abre.png`
- `b/dato-llega-{430,320}-{dia,noche}-abre.png`

## (c) B en dos pantallas

**Qué cambia:**
- La primera pantalla trae idioma, tema y tres puertas: «Tus números ›», «Tu respaldo ›» y «Más ›».
- «Tus números» abre la segunda pantalla con los 6 campos y un «Guardar», igual que en (a).
- **Hay un texto nuevo:** la segunda línea de la puerta, «Tu nombre, lo que te llega, lo básico, día de pago y ahorro» (EN: «Your name, take-home pay, essentials, payday and savings»). Sin esa línea, quien busca «día de pago» no tiene cómo saber que está detrás de «Tus números».

**Qué se gana:**
- **La primera pantalla es la más corta de las tres:** 31 palabras, y cabe entera a 430 y a 320.
- **«Tu respaldo», «Más» y el camino a «Borrar todo» están siempre a la vista.**
- **Se queda el «Guardar» único** para cambiar varios números.

**Qué se pierde:**
- **Los números no se ven en la primera pantalla.** Para saber cuánto tenés anotado hay que entrar.
- **Cambiar el día de pago cuesta 4 toques en vez de 3.**
- **La segunda pantalla mide lo mismo que la parte de abajo de (a)** (57 palabras): a 320 hay que desplazar para llegar a «Guardar» (y = 686–738).
- **La primera pantalla es casi solo idioma y tema, lo que menos se cambia.** El tema ya tiene botón arriba (sol o luna, en la barra de la marca), así que aquí está repetido. Eso pasa en las tres opciones, pero en (c) pesa más porque es casi lo único que hay.
- **Sigue con la letra sin formato en los campos** («1200000»).

**A 320:**
- La primera pantalla cabe entera: «Más» está en y = 492.
- La segunda línea de «Tus números» se parte en dos (fila de 83 px).
- En la segunda pantalla se ven 53 de las 57 palabras al abrir, y «Día de pago» está a la vista (y = 491).

Capturas:
- `c/ajustes-{430,320}-{dia,noche}-abre.png` (cabe entera, no hay «entera»)
- `c/numeros-{430,320}-{dia,noche}-abre.png`
- `c/numeros-320-{dia,noche}-entera.png`

## Recomendación: (b)

Por qué (b):
- **Es la única que muestra los números ya legibles** («₡1,200,000», no «1200000»). En las otras dos hay que leer el número dentro de un campo, sin separadores.
- **Cambia cualquier dato con 3 toques y con «Guardar» a la vista.** Es la tarea que el spec 6l C pone a prueba: «encontrar el día de pago en Ajustes».
- **A 430 cabe entera** con «Más» incluido.
- **Es la que mejor calza con el resto de la app:** puertas que dicen qué hay detrás (F4) y el «Cambiar» del recibo que abre un solo dato.
- **No trae textos nuevos.**

(c) gana en lo corto de la primera pantalla. Pero esconde los números detrás de un toque más, y su primera pantalla queda dedicada a lo que menos se usa.

(a) no cuesta nada y sirve si la gente cambia varios números de una vez. No tengo datos de que eso pase seguido. Lo que sí medí es que a 320 la hoja ocupa más de dos pantallas.

Lo que no sé:
- Si 8 filas azules seguidas se leen como lista o como ruido.
- Si alguien echa de menos poder cambiar todo de una vez.

Eso lo decide la prueba con cinco personas reales (spec 6l C), no yo. Los agentes son el mismo modelo que escribió las opciones.

Si se elige (b), hay dos cosas para decidir aparte:
- subir «Día de pago» al segundo lugar, para que se vea al abrir a 320;
- si el valor dice «15» o «el 15».

## Visto de paso (no es de estas maquetas)

- En «Más» de la app unida, a 430, «Descargar respaldo» y «Exportar pagos (CSV)» van lado a lado. Con la letra de 17 px el texto se parte en dos líneas y queda alineado a la izquierda. A 320 se apilan y se ven bien. Ver `a/mas-430-*-entera.png`.
- Ya lo conté arriba: al abrir Ajustes, la app enfoca «Cómo te llamo» (`openSheet` enfoca el primer campo). En Chromium se ve el anillo azul. No sé si en el iPhone saca el teclado, porque Safari suele no hacerlo cuando el enfoque llega con `setTimeout`. Hay que verlo en el teléfono.

## Skills

- **Usé:** `artifact-design`, a medias. Apliqué lo que pide respetar el sistema de diseño del proyecto (el CSS de la app tal cual), contenido real, los dos temas y nada desbordado a 320. Dejé fuera sus reglas de tokens propios, tipografía y publicación como artefacto: estas maquetas no se publican, y CLAUDE.md prohíbe cambiar el diseño sin aprobación.
- **No aplicaban:**
  - `dataviz`: no hay gráficos;
  - `docs`: el script pidió un `.md` en una ruta fija;
  - `artifact-capabilities`: las páginas son estáticas;
  - `run`: abrí la app unida con Playwright solo para leerla, sin cambiarla.

## Cómo llegué aquí

**Qué supuse:**
- Que «Tarjeta BAC» en el pedido era una forma de decir «el ejemplo de la tarjeta». En la app se llama «Tarjeta principal», y de todos modos no sale en Ajustes.
- Que la hojita de (b) usa el rótulo como título y no pregunta con una frase nueva. Así no hay textos que aprobar.
- Que «Más» es idéntico en las tres opciones.

**Qué pesé más:**
- Los números medidos: palabras, pantallas, posición de «Día de pago» y de «Guardar», toques.
- Que la cifra se lea como plata. Para gente sin educación financiera, ver «₡1,200,000» o «1200000» no es un detalle.

**Dónde tengo dudas:**
- El azul repetido de (b).
- El teclado del iPhone en una hoja corta.
- Cuánta gente cambia varios números a la vez. Eso favorecería (a).
- El conteo de palabras es por texto en pantalla. No mide cuánto cuesta entender cada palabra.

**Sesgos posibles:**
- Venía de leer que la hija pidió (b), y eso pudo inclinarme.
- Soy el mismo modelo que escribió las propuestas del abanico.
- Medí en Chromium, no en Safari.
