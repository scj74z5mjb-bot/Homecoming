# Revisión independiente de la ronda N (regla 12)

Revisor: otro agente que no hizo el trabajo. Solo informó: no cambió nada del repo ni de `app/`; no hizo commit; no abrió ningún `.xlsx`; no imprimió la línea `const WEBP=` (todo se buscó en copias sin esa línea y el md5 se sacó con `grep … | md5sum`). El informe de una primera revisión que cortó el contenedor no se usó: se empezó de cero.

Guiones míos, en `scratchpad/rev-N/` (no usé los del constructor): `medidas_N.py`, `contraste_N.py`, `mate_N.py`, `cajita_falsa.py`, `flechas_N.py`, `cambiar_N.py`, `ajustes_N.py`, `subnav_N.py`, `esc_N.py`, `paridad_N.py`, `toques_fl.py`, `caja2_N.py`, `webkit_N.py`, `hoy_N.py`, `alturas_N.py`, `largo_N.py`.

## Veredicto: se puede entregar diciendo X

No hay nada que bloquee. Pero Wilmer no debería verla sin que NOTAS diga estas cuatro cosas (A1 a A4 de «Arreglar»):

1. La cajita «Bajó la deuda» (y «Horas a casa») de yp-3 muestra el pago entero mientras los intereses estén en 0, que es como viene. NOTAS no lo dice (solo habla de la frase F4).
2. Lo que NOTAS cuenta de las guías de Apple y de Material **no dice lo que NOTAS dice que dice**: la cita de Apple es real, pero habla de un índice alfabético, no de una pastilla; la conclusión es del autor.
3. `caja-2` queda mal en «Cuánto del camino llevás» (tres cajitas, la primera ancha): falta la línea vertical y una columna queda con sangría. Se arregla con CSS o se declara.
4. «Anotar el pago» en albaricoque no lo «aprobaste»: LENGUAJE lo deja abierto.

## Bloquea

Nada.

## Arreglar

**A1. «Bajó la deuda» y «Horas a casa» dicen algo falso por defecto (se confirma lo que vio la coordinación).**
- Prueba (`rev-N/cajita_falsa.py`, `loadDemo('base')`, N): al abrir yp-3 con la **Tarjeta BAC** y ₡140,000, `ypB` = «₡140,000» y `ypH` = «17 h»; la fila de abajo dice «Intereses ₡0 · 5 de octubre de 2026». Al teclear ₡17,000 de intereses: «₡123,000» y «15 h». Con el **Carro** (préstamo, pólizas ₡18,000 ya puestas, intereses 0): «₡197,000 · 24 h»; con ₡88,000 de intereses: «₡109,000 · 13 h».
- Causa: `upd()` calcula `k=min(tot-i-ins, saldo)` y lo pone en las cajitas siempre (`setN('ypB',bad?'—':money(k))`). Solo la frase F1 espera a `tch` (que se toque o escriba en intereses); las cajitas no.
- **Matiz que NOTAS no tiene:** no es nuevo. La hoja de hoy de la v7.57 ya dice «Bajan ₡140,000 de Tarjeta BAC. Eso son 17 horas a casa.» con intereses en 0 (misma prueba, motor `v757`). Lo que cambia en N es que el campo de intereses ya no se ve (queda detrás de «Cambiar intereses o fecha») y que el dato pasó a una cajita grande. Lo único que avisa es la línea «Intereses ₡0», que es lo que se va a guardar. La matemática es la misma de las dos formas (ver «Comprobé»).
- Opciones **sin texto nuevo**:
  - **(a)** Las dos cajitas muestran «—» (ya existe, es el de «pago imposible») mientras `tch` sea falso y la deuda sea tarjeta o préstamo; las compras a cuotas no cambian. Son dos líneas en `upd()`. Costo: la primera vista pierde los números que Wilmer vio al elegir yp-3 hasta que toque el campo. Ojo: abrir «Cambiar intereses o fecha» no activa `tch`; hay que enfocar el campo (o encender `tch` también al abrir el `<details>`).
  - **(b)** Dejarlo como está y escribírselo a Wilmer, igual que se le dijo de F4 («es lo mismo que hace la v7.57 hoy»).
  - **(c)** Abrir el `<details>` solo en tarjeta y préstamo: se ve el campo como en la v7.57, pero deshace lo que Wilmer eligió («intereses y fecha detrás de Cambiar»).
  - **(d)** Rellenar con un estimado (saldo × tasa ÷ 12): no, cambia el dato que se guarda y es la decisión D de 6e5 (intereses estimados) que sigue abierta.
- Mi lectura: (a) o (b); es decisión de Wilmer, pero NOTAS tiene que ponerla como pregunta. Con el mismo criterio con que la revisión de M frenó F1 «por defecto», (a) es lo coherente.

**A2. NOTAS §3 (guías) dice más de lo que las guías dicen.** Abrí las dos páginas de la HIG con `curl` (`developer.apple.com/tutorials/data/design/human-interface-guidelines/lists-and-tables.json`, 200; `…/disclosure-controls.json`, 200) y el README de Material en GitHub (200). `m3.material.io` da 403 del proxy, como dice NOTAS.
- **Bien:** las dos citas de Apple son literales («If you need to let people drill into a list or table row's subviews, use a disclosure indicator accessory control» y «Place a disclosure button near the content that it shows and hides»), y la de «Avoid adding an index…» también.
- **Mal 1:** esa frase es sobre un **índice alfabético** (A–Z, «displayed vertically at the trailing side of a list»), no sobre una pastilla. NOTAS la cita completa y después escribe «Es decir: Apple trata el extremo derecho como el lugar de **un** control; dos cosas tocables ahí pelean por el toque. Esto apoya a `fl-1`». Eso es una analogía del autor, no lo que dice Apple. Hay que escribirlo como analogía o quitarlo.
- **Mal 2:** «El indicador es un accesorio de la fila, al final de la línea (en iOS, a la derecha y centrado en la fila)»: «a la derecha y centrado» no está en la página leída. Es conocimiento del autor y va sin marcar.
- **Mal 3 (Material):** NOTAS dice «lo que va al final es un solo ícono o un texto». La anatomía del README lista «5. Trailing supporting text (optional)» y «8. Trailing icon (optional)» como partes separadas y opcionales; no dice que sea una o la otra. Lo de «los elementos decorativos no deben recibir foco ni lectura aparte» sí está (es la sección «Decorative elements inside List items») y solo vale para elementos sin acción propia.
- **Lo que sí se puede decir con honestidad:** ninguna de las dos guías habla de una fila con flechita y pastilla (NOTAS ya lo dice al final). Lo único apoyado es que Apple pide el indicador de disclosure para las filas que llevan a un nivel más hondo, lo que va en contra de `fl-2` (sin flechita) y a favor de `fl-1` y de M; y la HIG no dice dónde ni cuántos controles caben al final de la fila.

**A3. `caja-2` queda mal en «Cuánto del camino llevás» (`shWay`).**
- Prueba: `rev-N/caja2_N.py` revisó las 12 hojas con `.e1-duo` en `caja-2`: solo el camino sale «MAL: sin línea vertical entre columnas; columna izquierda con sangría 16px». Imágenes: `rev-N/cap/hoja-way-light.png` y `hoja-way-dark.png` (columna del medio): «Semanas con pagos» empieza 16 px a la derecha de «Pagado» y entre «Semanas con pagos» y «Pagos anotados» no hay línea.
- Causa: las reglas de `caja-2` suponen pares que empiezan en la cajita 1 (`:nth-child(odd)` y `(even)`). Con una cajita ancha primera, las posiciones se corren.
- NOTAS dice que el camino se probó con las tres opciones; el defecto se ve a simple vista. Arreglo: reglas relativas a `.wide` (por ejemplo, la columna de la derecha es la que sigue a otra `.card:not(.wide)`), o declararlo. Las demás hojas están bien (Sus datos, yp-3, historial, entradas y salidas, ¿Y si…? en sus 4 pestañas).
- Con `caja-1` y `caja-3` el camino se ve bien (misma imagen, columnas 1 y 3).

**A4. «Como lo aprobaste al elegir yp-3» (NOTAS, pregunta 3) es de más.** Lo que dijo Wilmer: «yp-3 es la que me gusta pero lo mismo con las cajitas celestes, opciones?». LENGUAJE lo deja en «Abierto»: «¿«Ya lo pagué» (gasto del año) y «Anotar el pago» … también en albaricoque?». La misma frase de NOTAS dice después «sigue abierta tu pregunta», o sea, se contradice. Escribir «lo viste así en M al elegir yp-3, no lo aprobaste aparte».

## Preguntas (lo que se metió y no se pidió, o lo que queda abierto)

1. **Se quitó la hoja de hoy de «Ya pagué»**, no solo yp-1 y yp-2 (el encargo dice «yp-3 por defecto» y «las otras variantes yp-1, yp-2 se pueden quitar»). Wilmer dijo «intentemoslo y si no lo dejamos como tal» (LENGUAJE 21). En la app real sigue la de la v7.57; en la maqueta ya no se puede comparar con ella. NOTAS lo dice en §2.2 pero no lo pregunta. ¿Se deja una variante «como hoy» en el panel?
2. **«Sus datos» de una deuda** (el cuadro celeste de la hoja de la deuda y del historial, `.result.dv`) no cambia con `caja-1/2/3`: queda celeste. Con cualquiera de las tres, el gasto del año pasa a cajitas claras y «Sus datos» de una deuda sigue celeste, con el mismo nombre. Se ve en `rev-N/cap/hoja-hist-light.png`. ¿Cambia también?
3. **fl-1:** el monto pasa a una tercera línea y esa zona ya no abre la deuda (en M, a 390, tocar el monto sí la abre: probé con `mouse.click` en `rev-N/toques_fl.py`). Es un cambio chico de toque que NOTAS no menciona; el nombre, el día y la flechita sí abren la deuda y la pastilla abre «Ya pagué».
4. **fl-2 (sin flechita)** deja la fila con la única pista de que se toca en el color del nombre; las demás filas que llevan a algo (historial, ejemplos, Ajustes) siguen con «›». Es consistente con la pregunta de Wilmer pero rompe el patrón de la app. NOTAS lo tiene a medias (§2.6).
5. **aj-2** va más allá de lo pedido en dos cosas que NOTAS ya declara: «El recorrido» pierde su título y las filas van en una sola lista sin títulos; y se pierde el estado del respaldo («Respaldado hoy…») sin entrar. Queda como pregunta 6 de NOTAS; no hace falta cambiar nada.
6. **Heredado de M, sin respuesta de Wilmer:** «Cuánto va a cada deuda este mes» sigue con una caja con borde dentro de la tarjeta nueva (sus 3 flechitas terminan en 332, no en 347); los chips de moneda de 35,5 px; la frase F4 falsa con comisión (A1 es la cajita, esto es la frase).

## Comprobé y está bien

**1. Parche.**
- `patch --dry-run` sobre `maq-v757/index.sinwebp.html` pasa; aplicado da `cmp` idéntico a `maq-N/index.sinwebp.html` (md5 `dce3ad26…`, igual al de NOTAS). Aplicado también sobre `maq-v757/app/index.html` (con WEBP): `cmp` idéntico a `maq-N/app/index.html`.
- La línea `const WEBP=` tiene el mismo md5 en v7.57 (`maq-v757`), en N y en `origin/proto/l-cambiar:app/index.html`: `843b34cf…` sin salto de línea, `196524d9…` con él. Hay una sola.
- 42 bloques (`grep -c '^@@'`), 212 600 bytes, como dice NOTAS. Cero `(?<` en el parche y en la copia.
- El parche es contra la v7.57, así que incluye los cambios de M; lo propio de N (M → N) son 54 líneas nuevas y 25 quitadas (`diff`), las que leí una por una.

**2. Cada punto del encargo.**
- *Barras a 18 px:* `.bar.thick` y `.ach .steps-count .bar` miden 18 en Tu plata (304 px de ancho), camino y álbum (M: 14); el carrusel de Deudas sigue en 4 (`rev-N/barras_N.py`).
- *yp-3 por defecto, sin clase:* sale la hoja nueva; las clases `pf-1…4` quedan para probar otra frase; sin clase sale F4. Sin `yp-1`/`yp-2`/hoy (ver pregunta 1).
- *Deudas en dos tarjetas:* `#planCard` 954 px y `#splitCard` 400 px a 390 (es); 954 y 489 (en); página de 2389 a 2435. «Tu plan» empieza en 865 como en M. **Mismo contenido:** comparé las palabras de la tarjeta de M contra las dos de N (ES y EN) y la diferencia es vacía en los dos sentidos; mismas acciones (`method`, `method-info`, `budget`, `whatif`, `wiz-open`, `dhist`×3) (`rev-N/deudas_N.py`). La ventana del recorrido de Deudas sigue iluminando `#planHead` (`cap/cue-N.png`).
- *Tres opciones de cajitas, solo tokens:* en el diff de N no hay `#hex`, `rgb(`, `hsl(` ni `color-mix`; usa `--accent`, `--apricot`, `--card`, `--hair`, `--ink`, `--ink-2`, `--line`, `--on-apricot`. `:root` (y `:root[data-theme=light]`) son idénticos al de M y al de v7.57 (comparé variable por variable) y N no define variables nuevas.
- *«Cambiar» ya no choca:* 240 casos (3 gastos del año × 4 cajitas × 5 anchos × 2 temas × es/en): alto 44, sin pisar texto, arte ni cajitas, hueco mínimo a las cajitas 6 px, arriba 14. **Control:** el mismo guion contra M da 24 de 24 casos «MAL» (hueco 1 px).
- *«Datos de ejemplo» como fila con pantalla:* abre la pantalla, «‹ Atrás», atrás del navegador y Escape vuelven a Ajustes a la misma altura (y = 1009 en aj-1, 615 en aj-2) y con el foco en la fila; tocar el tema del encabezado la deja donde estaba; cargar un ejemplo sale a Deudas y atrás vuelve a Hoy; recargar dentro de la pantalla manda a Hoy (igual que recargar en Ajustes). La pantalla de adentro sube un nivel en el historial (`navLevels` 2).
- *aj-1 y aj-2:* alturas (390, es, sin instalar: +59 px sobre lo de NOTAS por el aviso de instalar, la resta es la misma): M 2662 → aj-1 1960 (−702) → aj-2 1315 (−1347 contra M no instalada; NOTAS 1288 sobre 2603). En inglés 2638 / 1958 / 1338. Pantalla de ejemplos 1011 (990 en).
- *fl-1 y fl-2:* fl-1 pone la flechita en la línea del texto, a la derecha, centrada con el nombre y «toca pagar el…» (diferencia vertical 0 px; en M −16,3) y termina en la misma línea que la pastilla (347 a 390, 371 a 414). Las filas pasan de 89,5 a 112,5 px. fl-2 sin flechita y con el nombre tocable. Con nombres de 70 letras no hay desborde a 320, 390 y 414.

**3. Medidas mías (cada una con control que falla).**
- *Desbordes, letra ≥ 14, botones ≥ 44, a 320/360/384/390/414, día y noche* (`medidas_N.py`: 58 pantallas × 10 = 580 casos en español y 232 en inglés a 320 y 390; Deudas carrusel y lista, Tu plata, Progreso, Hoy, Ajustes aj-1 y aj-2 con sus pantallas de adentro, 8 hojas con cajitas × 4 colores, yp-3 cerrado y abierto, Pagos de este mes × 3). Resultado: 0 desbordes; lo único que marca ya está en v7.57 o en M: los chips de moneda de Ajustes (`$` `£` `€` 35,5 × 45,5; `₡` 38,3 × 45,5; vienen de M), la `¢` de 9,5 px (las monedas del tarrito, según los comentarios de v7.38; Hoy, Tu plata, Progreso) y los textos de stickers de código en Progreso (8,5 / 10 / 5,5 px, y «58» recortado). Comprobé a 320 que `v757`, M y N dan lo mismo en esas. **Control:** con CSS que fuerza el desborde, 58 de 58 pantallas marcan falla.
- *Contraste* (`contraste_N.py`, 2 089 792 píxeles, «Sus datos», yp-3 e historial, 390 y 320, día y noche): 0 bajo 4,5. Peor valor rótulo / número, día: celeste 5,49 / 5,77; `caja-1` 6,59 / 6,93; `caja-2` 6,59 / 6,93; `caja-3` 5,67 / 5,96. Noche: celeste 6,86 / 6,38; `caja-1` 9,00 / 8,36; `caja-2` 9,00 / 8,36; `caja-3` 10,13 / 9,41. Son los mismos números de NOTAS. **Control cruzado** con los tokens (sin pantalla): `--muted` contra `--card`, `--ink-2` y `--accent-soft` da 6,59 / 5,67 / 5,49 de día y 9,00 / 10,13 / 6,86 de noche: coincide con los rótulos. **Control que falla:** con el rótulo en `#B8B8B8`, 400 896 píxeles bajo 4,5.
- *Flechitas* (`flechas_N.py`; 320 a 414; día y noche a 390 y 414): todas terminan en ancho − 43 (277, 317, 341, **347**, **371**), menos las 3 de «Cuánto va a cada deuda este mes» (332 a 390; 356 a 414), que están dentro de una caja con borde (pregunta 6). En Ajustes aj-1, aj-2 y la pantalla de ejemplos también. **Control:** con 9 px de relleno de más en las puertas, marca 338.
- *Hoy con las barras del iPhone* (`hoy_N.py`, `:root{padding-top:47px!important} nav.tabs{padding-bottom:calc(6px + 34px)}`, 390 × 844; y 390 × 664 y 375 × 667): Hoy da lo mismo que M en los tres tamaños y en día y noche: «Ya pagué» 477–529 y «Ver los 3 pagos» 539–583 (enteros, tabs desde 730), 0 de 4 cajitas enteras. **Control:** M contra v7.57 sí da «DISTINTO» (Ya pagué 435–487 en v7.57).
- *Toques de Ajustes* (`ajustes_N.py`, comparado contra M: 24 comparaciones de la página y 17 del respaldo por variante): cada fila de datos abre la misma hojita (6), guardar el día de pago, idioma, tema, moneda, descargas de respaldo y CSV (nombre y tamaño), selector de restaurar, ejemplo (pregunta, cancelar, confirmar), recorrido y borrar todo (pregunta, cancelar, aceptar y almacenamiento vacío) dan **igual** en aj-1 y en aj-2. **Respaldo con `servidor/local.mjs`** (puerto 8791): los 12 pasos (botones apagados, «Tengo un código», activar, clave, clave mala, clave buena, estado, conectar otro teléfono, más opciones, ver la clave, apagar con cancelar y con confirmar, pantalla al día) dan igual en M, aj-1 y aj-2; terminar de activar deja en Hoy en las tres (heredado, pregunta 6 de NOTAS). **Control:** si a una variante se le cambia `S.hours`, 13 comparaciones marcan «DISTINTO».
- *Consola:* sin errores en todas las corridas. La única línea es el 404 de la primera consulta de una bóveda nueva (igual en M y en v7.57). En WebKit, solo «Origin null…» por abrir con `file://`.
- *WebKit de Playwright* (`webkit_N.py`, 390 y 320, día y noche; Ajustes aj-1 y aj-2 y sus pantallas, Deudas, Sus datos y yp-3 con 4 colores, Pagos de este mes × 3): sin desborde a 390; a 320 hay 11 px de documento (igual que v7.57 y M, por el encabezado); mismas flechitas. Miré las capturas de Pagos de este mes `fl-1` y de yp-3 `caja-2`: se arman como en Chromium. Los chips de moneda salen de 36,8 px (la letra es otra).

**4. Matemática de «Ya pagué».** `mate_N.py` anota el mismo pago en la v7.57 y en N y compara el estado completo (saldos, pagos con fecha, total, intereses y pólizas, horas, logros, hoja abierta): 13 casos, **13 iguales** (tarjeta con interés tecleado, con el por defecto sin abrir y abriendo «Cambiar», pagando más que el saldo, con fecha de hace 2 días, préstamo con pólizas tecleadas y con las de la hoja, pago imposible, compra a cuotas parcial y total, pago de 0, decimales, pago exacto del saldo). **Control:** con ₡1 más de interés en N el estado sale distinto (`17001` contra `17000`). La hoja nueva no tocó `payConfirm`: el diff de M → N no lo incluye.

**5. Reglas.**
- `esc()`: `<img src=x onerror=alert(1)>` y `"><img src=x onerror=alert(2)>` como nombre de las dos primeras deudas, del gasto del año y de la persona: 452 pantallas y hojas (pestañas, Deudas en lista, 16 hojas × 6 clases, yp-3 abierto, Ajustes aj-1 y aj-2 y sus pantallas de adentro) en día y noche: 0 elementos inyectados, 0 `alert`. **Control:** insertar la carga útil sin `esc()` marca 1 `img` y 1 atributo `on*`.
- Sin `(?<` (0 en parche y copia).
- Paridad: 985 claves en español y 985 en inglés, mismos `{marcadores}`, las únicas vacías son `px_dv_eb`, `px_dh_left` y `px_ob_name_hint` (a propósito, como en M); **ninguna clave nueva ni texto cambiado de M a N** en los dos idiomas. **Control:** la comparación v7.57 → M sí lista las 135 claves nuevas de M, y quitar una clave del inglés la marca.
- Sin nombres de modelos de IA en `index.sinwebp.html`, en el parche ni en NOTAS (buscados: los nombres de los modelos y de las empresas de IA [la lista se quitó después, por la regla de no escribir nombres de modelos en el repo]; el parche no agrega ninguno; la copia trae dos «ChatGPT» en comentarios del arte que ya están en la v7.57, de las versiones v7.41 y v7.38, y no son de N). Sin `.xlsx` ni datos privados (solo «Wilmer»).
- Lo que se le atribuye a Wilmer: «y la barra de 18px queda aprobada», «yp-3 es la que me gusta pero…», «¿no debería ser en la misma línea del texto pero a la derecha?» y «gasto del año me gusta pero…» están como en LENGUAJE. La excepción es A4.
- Spec, `app/`, `pruebas/` y `servidor/` sin cambios en el árbol de trabajo (`git status` limpio); `sw.js` de la maqueta sigue en `homecoming-v7.57`.

**6. Imágenes** (miradas una por una):
- `n-deudas.jpg`: M a la izquierda, N a la derecha; las alturas rotuladas (1326 / 954 / 400) son las medidas; el contenido es el mismo y los tres botones quedan al final de «Tu plan».
- `n-cajitas.jpg` y `n-cajitas-noche.jpg`: 3 columnas con `caja-1/2/3` en «Sus datos» y yp-3, más celeste y «antes (M)» abajo. Se ve «Cambiar» pegado a las cajitas en M y separado en N. Lo que muestran coincide con NOTAS (ver también A1: en yp-3 se lee «₡140,000» y «17 h» con «Intereses ₡0»).
- `n-ajustes.jpg`: M 2603, aj-1 1901, aj-2 1315 y debajo las pantallas de ejemplos, «Tu respaldo» y «Archivos»: coincide con NOTAS.
- `n-flechas.jpg`: M, fl-1 y fl-2 a 390 y a 320 con la línea roja en 347 y 277: coincide (fl-1 con la flechita entre el nombre y «toca pagar el 5»; fl-2 con el nombre azul).
- `n-barras.jpg`: camino, ahorro y álbum con 14 y 18 px, como dice.

## No pude comprobar

- **iPhone y Safari de iOS.** Ni la letra de San Francisco (cambia dónde parten los nombres en «Pagos de este mes»), ni el gesto de atrás desde la pantalla de ejemplos, ni el foco con VoiceOver, ni `subgrid` en iOS 15, ni la zona de toque con el dedo. WebKit de Playwright en Linux no es Safari.
- **El visor de claude.ai** y el enlace de la maqueta navegable: no los abrí. Tampoco revisé a fondo `N/pub/` (no está en el encargo): solo leí que los textos de `barra-N.html` están en español con voseo y sin nombres de modelos.
- **Skills (regla 11):** NOTAS dice que ninguno aplicaba; no tengo la lista de skills de esa sesión para verificarlo.
- **Que la línea `const WEBP=` no se imprimió** en la sesión del constructor: no tengo su terminal. Lo que sí vi es que el parche no la contiene.
- **El texto en inglés** de la pantalla de ejemplos y de aj-2: medí que cabe, no que se lea bien.
- **Pruebas del repo** (`pruebas/`): no las corrí (no se pidió). Si esto pasa a `app/`, tocan `shPay`, Ajustes y `v751`.
- **Material 3** (`m3.material.io`): 403 del proxy. Leí solo el README de GitHub.
- **La lista de skills y el agente `revisor-entrega` del autor:** esta revisión es la independiente; el autor dice que no pasó por él.

## Cómo llegué aquí

- **Supuse** que «igual que M» significa que el comportamiento de cada fila de Ajustes es igual al estado final de M; comparé estado, no apariencia.
- **Pesé más** lo que Wilmer podría decidir mal por un dato falso: la cajita (A1) y la cita de las guías (A2). Pesé menos los 11 px de WebKit a 320 y los chips de 35,5, que ya vienen de antes.
- **Dudas:** (a) A1: no sé si Wilmer prefiere ver números al abrir o una hoja que no afirma nada; por eso lo dejo como opciones. (b) El contraste de rótulo y número lo medí con el mismo método que la revisión de M (texto transparente y píxel por píxel); lo crucé con los tokens, pero ambos comparten la idea de «el texto es del color del token». (c) El defecto de `caja-2` en el camino lo vi en Chromium; no sé si Safari lo dibuja distinto (no debería).
- **Sesgos:** vi la revisión de M antes y reciclé sus guiones; pude buscar lo mismo que ella y dejar pasar algo distinto. Lo compensé con las pruebas que no estaban en el encargo (`caja2_N.py`, toques con `mouse.click`, el control de las guías contra la fuente).
