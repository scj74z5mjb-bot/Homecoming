# Pase para construir la v8 («Vidrio con crema»)

Escrito el 12 nov 2026, 20:25Z, por el hilo de diseño «Rediseñar Homecoming para la v8» (P127).
Para el hilo «Construir la v8 en rama nueva». Este archivo se actualiza cada vez que Wil aprueba algo más: releelo antes de cada tanda.

## 1. Qué es esto y qué no es

- Todo lo de la v8 hasta hoy son **maquetas**: CSS (y JS chico que solo mueve nodos que ya existen) inyectado con Playwright sobre la 7.114. Nada está en git. La app no se tocó.
- El CSS de las maquetas **no se pega** en la app. Usa `!important` y selectores hechos para tapar los estilos de la 7.114. Sirve como especificación medida: valores, estructura y pruebas. Hay que traducirlo a los tokens y al marcado de `app/index.html`.
- **Ninguna frase ni cifra cambia.** Las maquetas usan los textos y los números de la 7.114 tal cual. Si al construir hace falta una frase nueva o una cifra distinta, eso vuelve a Wil.

## 2. Límites que puso Wil (siguen vigentes)

- 11 nov 22:23Z: «El working tree y la rama de 7.114 son la fuente de verdad principal.» «No reviertas, sobrescribas ni descartes cambios de 7.114.» «No uses 7.113 para restaurar decisiones visuales anteriores.» «No hagas commits, push, reset ni operaciones destructivas sin solicitárselo expresamente.»
- Lista de lo que no quiere: degradados morados o azules de relleno, vidrio para todo, tarjetas flotantes para todo, píldoras y radios en exceso, docenas de cajas iguales, iconos o dibujos genéricos, emojis como iconos, texto de mercadeo dentro de los flujos, animación de adorno, cambiar funciones para calzar con una referencia.
- Criterio de fondo (11 nov 23:30Z): «es orden lo que siento que le falta a homecoming y demasiada competencia interna».
- 12 nov 20:08Z (plan aprobado con «ok»): la beta sale con el reskin solo si las pruebas pasan en verde; si no, sale con la v7 y el reskin entra después.
- El permiso para commits en la rama de la v8 lo da Wil a ese hilo; este pase no lo da.

## 3. Sobre qué versión se hicieron las maquetas

- 7.114, commit `ba19d6f7` (caché `homecoming-v7.114`).
- Comprobado el 12 nov 20:16Z: `origin/beta-prueba` es `b7c29897` (caché `homecoming-v7.114`) y trae `ba19d6f7` adentro. Entre los dos, `app/index.html` cambió 48 líneas de más y 23 de menos: las maquetas no vieron esos cambios. La rama `claude/v8` todavía no estaba en el remoto a esa hora.
- La base de la v8 tiene que ser esa 7.114 o una posterior. Nunca la 7.113 (regla de Wil de arriba).

## 4. Lo aprobado por Wil (construir esto)

| # | Qué | Cuándo y cómo lo dijo | Fuente para construir |
|---|---|---|---|
| 1 | Dirección «Vidrio completo», con crema | 12 nov 03:54Z en palabras; tarjeta «Vidrio con crema» 05:08:51Z | `corredor.css` (se arma con `armar-corredor-css.js`) + `corredor.js` + `vidrio.css`; `SISTEMA.md` |
| 2 | Tarjetas al nivel de «Corredor»; de noche sin división en la barra de arriba; le gusta el difuminado | 12 nov 03:54Z | `vidrio.css`; MEDIDAS «Ronda 3» |
| 3 | El sticker del perro sale de Hoy | 12 nov 00:43Z | `corredor.css` |
| 4 | Accesos redondos **solo en Hoy** («Ver los 3 pagos del mes» y «Anotar un pago extra») | tarjeta, 12 nov 05:49:53Z | `vidrio-accesos.css`; MEDIDAS «Ronda 4» |
| 5 | 32 px entre lo último de la franja y lo primero de la hoja, en las 4 pestañas | tarjeta «Sí, 32 px», 06:34:54Z | `vidrio-espacios.css` (solo la regla de `--cr-franja-pb` y el desvanecido); MEDIDAS «Ronda 5» |
| 6 | «¿Cómo funciona esta pantalla?» pasa a un «?» en la barra de arriba; la fila del final se quita | tarjeta «Solo el "?"», 06:47:02Z | `vidrio-ayuda.css` + `ayuda.js`; MEDIDAS «Ronda 6» |
| 7 | Fondo de las hojas oscuras: brillo suave, igual de día y de noche (albaricoque al 14 %) | tarjeta «Brillo suave, igual que de noche», 15:55:03Z | `vidrio-hoja-fondo.css`, `data-fondo="brillo-de-noche-tambien-de-dia"`; MEDIDAS «Ronda 8» |
| 8 | Título grande bajo la barra en **todas** las hojas de pantalla completa; la barra queda solo con «‹ Atrás» | tarjeta «Título grande bajo la barra», 16:10:58Z | `vidrio-hoja-fondo.css` (`data-encabezado`, `data-encabezado-en="todas"`); MEDIDAS «Ronda 8 (b)» y «(c)» |
| 9 | El título grande mide 22/600 **desde 390 px** de ancho y 17/600 más angosto | 19:58:22Z, «si apruebo todos los después» | `vidrio-encabezado-390.css` |
| 10 | Dentro de las hojas oscuras, los 12 colores de las deudas usan su tono de noche, también de día. No cambia cuáles son los colores | tarjeta «Colores claros, los de noche», 18:14:08Z | `vidrio-anillo.css`; MEDIDAS «Ronda 9» |
| 11 | Hoja «Lo que debés, deuda por deuda»: «Debés en total» arriba, el monto en la línea del medio del hueco, las horas abajo; fila resaltada al tocar un pedazo en blanco al 12 % | 19:58:22Z, «si apruebo todos los después» | `vidrio-hojas.css` + `hojas-detalle.js` (parte del total), `vidrio-anillo-centro.css` + `anillo-centro.js`, `vidrio-fila-resaltada.css`; MEDIDAS «Ronda 7» y «Ronda 10» |
| 12 | Hoja de un gasto del año («Marchamo») y sus estados (pagado, «Cambiar», «¿De cuál {mes}…?», una sola vez): el monto en 28/700 arriba del bloque con «Monto» debajo; «Cambiar» como texto; el dibujo del recibo se queda a la derecha del título (96 × 72); cajitas de «¿De cuál…?» y partes del formulario con los tonos de la hoja oscura | tarjeta «Sí, así», 21:54:41Z | `vidrio-hojas.css` + `hojas-detalle.js` (parte del gasto), `vidrio-gasto-estados.css`, `vidrio-titulo-hojas.css`; MEDIDAS «Ronda 11»; pruebas `armar11.js` y `revisar11.js`; página en `ronda11/pagina/` |
| 13 | Un solo estilo de título para toda hoja que sube desde abajo: 22/600 desde 390 px, 17/600 más angosto (la misma regla de la fila 9, que solo llegaba a las de pantalla completa) | va dentro de lo que Wil vio y aprobó en la fila 12 (título de «Marchamo» y de «Gasto del año») | `vidrio-titulo-hojas.css` (reemplaza a `vidrio-titulo-gasto.css`) |

Todos los archivos están en `/mnt/project-files/diseno/v8-piloto/`. Las páginas que vio Wil son privadas de él; las fuentes y capturas están en `ronda4/` … `ronda10/` (`capturas/`, `lado/`).

Orden de carga de la maqueta «final» (el mismo de `armar10.js`): `corredor.css`, `vidrio.css`, `vidrio-accesos.css` (solo Hoy), `vidrio-espacios.css`, `vidrio-ayuda.css`, `vidrio-hojas.css`, `vidrio-hoja-fondo.css`, `vidrio-encabezado-390.css`, `vidrio-anillo.css`, `vidrio-anillo-centro.css`, `vidrio-fila-resaltada.css`; JS `corredor.js`, `hojas-detalle.js`, `ayuda.js`, `anillo-centro.js`; en `<html>`: `data-fondo="brillo-de-noche-tambien-de-dia"`, `data-encabezado="titulo-grande-bajo-la-barra"`, `data-encabezado-en="todas"`, `data-anillo="colores-de-noche"`.
Para verla: `export HC_SCRATCH=<carpeta con w114/>; bash ./con-servidor.sh node armar10.js` (arnés en `lib.js`).

## 4b. Reacomodo: qué cambia de lugar en las maquetas (12 nov 20:20Z)

Wil decidió en tarjeta (20:14:01Z, según la directora) que el reacomodo de funciones va antes de la beta. Esto es todo lo que las maquetas mueven. Todo queda dentro de la misma pantalla; ninguna función cambia de pestaña ni de hoja, y no hay texto ni cifra nueva.

| Qué se mueve | De dónde a dónde | Estado | Quién lo mueve en la maqueta |
|---|---|---|---|
| «Ver los 3 pagos del mes» y «Anotar un pago extra» | de botones de Hoy a dos accesos redondos en Hoy (ver MEDIDAS «Ronda 4» para el lugar exacto) | aprobado (fila 4) | `vidrio-accesos.css` |
| «¿Cómo funciona esta pantalla?» | de la fila del final de cada pestaña a un «?» en la barra de arriba | aprobado (fila 6) | `ayuda.js` |
| Sticker del perro | sale de Hoy | aprobado (fila 3) | `corredor.css` |
| El dato de 68 px de cada pestaña | de su cajita a la franja de arriba | aprobado (fila 1) | `corredor.js` |
| Título de las hojas de pantalla completa | de la barra a debajo de la barra | aprobado (fila 8) | `vidrio-hoja-fondo.css` |
| «Debés en total», su monto y sus horas | de arriba del anillo al hueco del anillo | aprobado (fila 11) | `hojas-detalle.js`, `anillo-centro.js` |
| Monto de un gasto del año | de una fila a arriba del bloque; el dibujo del recibo al lado del título | SIN aprobar (ronda 11) | `hojas-detalle.js` |

Un nodo que la maqueta AGREGA (no existe en la 7.114): en «Ya pagué», `corredor.js` pone una ficha de 40 × 40 con el color de la deuda (`.cr-ficha`, `background:var(--ring-N)`, `aria-hidden`) antes del nombre de la deuda. Wil la vio al elegir la dirección (comparación de «Ya pagué») y otra vez en la tanda 1. No lleva texto. La prueba de pérdidas no la cuenta porque no es texto, campo, botón ni dibujo.

Lo que las maquetas NO traen:
- Nada de P045 (20 pantallas completas, 35 hojas, tour del PRO, total encima del teclado, Progreso, las 16 hojas en cajitas) ni de P104 (cajitas). Las maquetas no cambian qué es hoja y qué es pantalla, ni el orden de las pestañas, ni Atrás, ni el PRO.
- K082 (M1 a M5: deudas en lista, Hoy con 2 cajitas, sin el sol arriba, consejo sin caja, sin dibujos en las pestañas) ya está en el spec 6bq.5b de la 7.114, que es la base de las maquetas. La v8 no lo vuelve a decidir.
- Si una maqueta futura mueve una función fuera de su lugar de la 7.114, se anota en esta tabla antes de entregarla.

Una capa de CSS no alcanza para mover funciones. Los cuatro `.js` de la maqueta mueven nodos después de que la app pinta; en la app eso es cambiar las funciones que pintan cada pantalla. Mover algo toca además el recorrido (los pasos apuntan a cosas por selector), Atrás, y las pruebas viejas que buscan cada cosa en su lugar. El spec va primero.

## 5. El sistema (resumen; el detalle está en `SISTEMA.md`)

- Franja índigo `#304DB5` (noche `#343F60`) con **un** dato de 68 px por pestaña; resplandor que se funde a crema `#F6F1E7` (noche `#1A1E29`).
- 7 tamaños de letra (68, 28, 20, 17, 15, 13, 12), 3 radios (píldora, 24, 12), 4 pesos (400, 500, 600, 700). En las hojas de pantalla completa se suma el 22 del título.
- Espacios: 4 · 8 · 12 · 16 · 20 · 24 · 32. Margen de pantalla 20 (16 bajo 360 px).
- Un solo botón albaricoque por pantalla. Un dato manda por pantalla.
- Bloques de vidrio solo sobre el resplandor; máximo 3 capas con desenfoque a la vez. Con `prefers-reduced-transparency` o sin `backdrop-filter`, todo opaco.
- Hojas oscuras también de día.

## 6. Notas para construir (cosas que la maqueta no resuelve)

1. **Regla 1 del repo: el spec antes que el código.** Como mínimo: 6m.11 (la ayuda pasa al «?»), 6m.5 b y d (centro del anillo), y una sección nueva para la v8.
2. **Monto del centro del anillo:** el tamaño sale del ajuste real de la tinta al hueco, con 8 px libres o más, eligiendo entre 28, 20 y 17; no de una cuenta por ancho de pantalla. La parte tocada no pasa del tamaño del total. No adelgazar el aro (36 px, spec 6r.3) ni quitar los % de afuera (6m.5 b). Resultado esperado con el ejemplo: 17 a 320, 20 a 360 y 375, 28 desde 390. Prueba: `medir10.js`.
3. **Tonos claros en la copia de la hoja:** al pasar de una hoja a otra, la app copia la hoja de abajo en un shadow root (`scrCopy('under')`). Ahí los tokens de la hoja no llegan y el color salta al tono oscuro. Hay que poner los tokens también en la copia.
4. **`:has()`**: lo usan `vidrio-ayuda.css` y `vidrio-hojas.css`. No comprobado en Safari. Al construir no hace falta: se resuelve en el marcado.
5. **El «?»**: 44 × 44 px de toque, 8 px del engranaje; el texto «¿Cómo funciona esta pantalla?» queda como nombre accesible; no sale en hojas, Ajustes, bienvenida ni Armá tu plan; mismo recorrido y mismos pasos.
6. **Defecto conocido de la ronda 4:** etiqueta de dos líneas de un acceso redondo con más interlineado (el `span` del «+»). Corregir.
7. **Puntos débiles medidos:** rótulo gris del primer bloque de vidrio de día, 4,64–4,69:1 (mínimo 4,5); a 390 px el monto de 28 queda a 8,9 px del aro; de noche el círculo de los accesos casi no se distingue del fondo (1,15:1; se leen icono y etiqueta); fila resaltada contra el bloque 1,41–1,45:1 (sin norma; el texto da 4,81:1 o más).
8. **Medir siempre** en 320, 360, 375, 390, 393, 402, 414, 430 y 440 px, de día y de noche, y con los estados tocados. La ronda 7 midió solo 440 y 320 y se le escapó un monto encima del aro.
9. Las pruebas de las maquetas (`prueba9.js`, `medir10.js`, `resalte10.js`, `contraste8.py`, `revisar5.js`) sirven de modelo para las pruebas de la app; cada una se vio fallar.
10. Lo de siempre de CLAUDE.md: frases en el diccionario I18N en los dos idiomas, `esc()`, subir el caché, todas las pruebas con «X de Y», revisión independiente antes de mostrar, nunca `main`.

## 7. Lo que NO está aprobado (no construir todavía)

- De la hoja de un gasto del año (aprobada, fila 12) queda sin decidir un tema de texto: conviven «Apartá al mes ₡17,500» y «₡105,000 al mes durante 2 meses». Ya pasa en la 7.114. Decide Wil; no tocar.
- Tanda 1 (12 nov, sin voto todavía): bienvenida y preguntas (`tanda1/bienvenida/`), Armá tu plan (`tanda1/arma-tu-plan/`), hojas con campos y dónde va el dibujo (`tanda1/hojas-con-campos/`). Tanda 2: hojas sobre hojas (`tanda2/hojas-sobre-hojas/`).
- «Ya pagué» y la hoja de una deuda: Wil las vio en «Vidrio» al elegir la dirección, pero no se han pasado por las reglas 7 a 10 de la tabla ni se midieron en los 9 anchos. El hilo de diseño las entrega después.
- Bienvenida, las 3 preguntas y Armá tu plan (Wil, 20:09Z: la bienvenida «ya no hace match con el app»). Van después del gasto del año.
- Las demás hojas (unas 50 en la 7.114), Ajustes, respaldo, logros, álbum, recorrido, confirmaciones y avisos.
- Dos arreglos de Tu plata a 320 px que están dentro de `vidrio-espacios.css` (frase de ayuda en blanco bajo el rótulo; «Anotar lo básico» debajo): Wil no los ha visto.
- Dónde vuelve el arte dentro de las hojas (la base de la v8 lo esconde).
- Textos repetidos («lo que debés» sale 5 veces en la hoja del total; cada % sale dos veces): es texto y contenido; decide Wil.
- Fondo que se mueve: aprobado solo para la app nativa (Wil, 06:26:34Z: «podemos dejarlo para cuando sea el momento del build»). No va en la PWA. Fuente: `fondo-vivo/`.
- Descartado: «Puerta», «Corredor» como dirección final, «Vidrio sin crema», accesos redondos en Deudas, Tu plata y Progreso, «Hoja lisa», «Luz detrás del dato».

## 8. No comprobado

- Nada de esto se comprobó en iPhone ni en Safari. Las medidas (cajas, tinta, cortes de línea, contraste) son de Chromium.
- Rendimiento del desenfoque en teléfonos reales.
- Las páginas que vio Wil las revisó el hilo de diseño; solo la de los colores del anillo tuvo revisor con otro modelo.

## 9. Cómo se sigue

- El hilo de diseño entrega cada pieza nueva aprobada agregándola a la tabla de la sección 4, con su hora y sus archivos.
- Dudas sobre una medida o una decisión: preguntarle al hilo de diseño por medio de la directora, no a Wil, salvo que cambie texto, cifras o algo aprobado.
