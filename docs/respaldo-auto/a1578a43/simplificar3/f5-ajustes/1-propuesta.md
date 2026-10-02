# Frente «Ajustes» · tres formas de que se entienda sin leer

2026-09-30 · medido sobre v7.50 · solo español · `presupuesto.html` fuera.
Nada de esto toca el repo: son medidas, maquetas y textos para que decidás. El spec va antes que el código.

Carpeta: `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/simplificar3/f5-ajustes/`
- `hoy/` · la hoja de hoy, medida y capturada (ejemplo «Dos caminos distintos», persona nueva, respaldo encendido) a 430×932 y 320×568, día y noche. `medidas.json`.
- `A/`, `B/`, `C/` · maquetas HTML (usan `base.css`, que es el CSS de `app/index.html` líneas 16–346 sin tocar) y capturas `*-430-light-abre.png` (lo que se ve al abrir), `*-entera.png` (la hoja completa), y lo mismo en `dark` y a `320`. `medidas-variantes.json`.
- `generar.py`, `capturar.py`, `medir_hoy.py` · para repetirlo.

---

## 1. Qué hay hoy en Ajustes (medido)

Con el ejemplo «Dos caminos distintos», que es el que vio la tester:

| | 430×932 (17 Pro Max) | 320×568 |
|---|---:|---:|
| Palabras en la hoja | **308** | 308 |
| Palabras que se ven al abrir | 66 | **22** |
| Alto en pantallas | 2,4 | **4,4** |
| Títulos (h3) | 5 | 5 |
| Rótulos de campo | 9 | 9 |
| Campos | 6 | 6 |
| Botones | **24** (27 con el respaldo encendido) | 24 |

(m1 midió 316 a 390 px; la diferencia son los avisos que cambian según el estado. Con la persona nueva: 306.)

Dónde están las palabras: **Datos de ejemplo 134 (43 %)**, Tus números 71, Respaldo 61, Tus datos 34, Idioma y tema 8.

### Cuántas veces en la vida se toca cada cosa

| Cosa | Cuándo se toca | Dónde está hoy | Palabras que carga |
|---|---|---|---|
| Salario, gastos básicos, ahorro al mes, día de pago | unas veces al año | Ajustes › Tus números (lo básico también tiene su hoja desde Hoy y Tu plata) | 71 (con el aviso del salario, 33) |
| Tema | cuando quiere | Ajustes **y** el botón del sol en la cabecera (está dos veces) | 4 |
| Nombre, horas | una vez | Ajustes › Tus números | — |
| Idioma | una vez | Ajustes (y la bienvenida, abajo, en gris) | 3 |
| Moneda | una vez, casi nadie | Ajustes | 15 |
| Activar respaldo · clave de rescate · confirmar | una vez | Ajustes › Respaldo | 47 el aviso + 2 botones |
| Conectar otro teléfono · código de 10 · «Tengo un código o una clave» | una vez, si tiene dos teléfonos o pareja | Ajustes › Respaldo; también en la bienvenida | — |
| Ver mi clave, sacar teléfonos, apagar, borrar la copia | casi nunca (emergencia) | Ajustes › Respaldo, 5 botones seguidos del mismo color | — |
| Descargar respaldo, exportar CSV, restaurar | casi nunca | Ajustes › Tus datos | 34 |
| Borrar todo | casi nunca | Ajustes, último botón, mismo color que los demás | 6 |
| Datos de ejemplo | para probar o mostrar (vos en las demos) | Ajustes, en medio de la hoja | **134** |
| Ver el recorrido otra vez | casi nunca; cada pestaña ya tiene «¿Cómo funciona esta pantalla?» | Ajustes › Tus datos | 5 |

**Lo que veo que la confunde** (mi lectura de las medidas, no un dato de ella):

1. **Todo pesa igual.** Cinco títulos del mismo tamaño y 24 botones del mismo celeste. «Guardar» está a tres botones de «Borrar todo y empezar de cero».
2. **Lo que casi nadie toca ocupa el 74 % de las palabras** (ejemplos, respaldo, archivos). Lo que sí se toca cada tanto (salario, día de pago) queda en medio.
3. **Palabras de sistema:** servidor, llave, clave, código, CSV, restaurar, sincronizar. m4 ya las marcó como no explicadas.
4. **Es la única puerta para cambiar salario, horas y día de pago, y esa puerta es un engranaje** que nada nombra ni señala.
5. **A 320 px se ven 22 palabras al abrir:** «Idioma» y «Tema». El resto hay que descubrirlo bajando 4 pantallas.
6. **Con el respaldo encendido,** «Sacar a los otros teléfonos» y «Borrar mi copia del servidor» están a un toque de «Conectar otro teléfono», iguales.

## 2. Lo que no se puede simplificar sin tu decisión (spec 6j)

Estas piezas están escritas en el spec 6j y una de ellas es de seguridad. Las tres variantes las dejan como están; solo cambian **dónde** se llega a ellas.

- **La clave de rescate y su confirmación** (mostrarla, «Copiar», «Ya la guardé», escribir los últimos 4). Es la única forma de recuperar los datos; no se acorta ni se salta.
- **El código de 10** (10 minutos, una vez) y su texto, que dice «(en Ajustes)» para «Tengo un código o una clave». Si ese botón se mueve una hoja más adentro (B y C, y A con el respaldo encendido), **ese texto cambia** → spec.
- **Los 5 botones con el respaldo encendido** están listados uno por uno en 6j. Esconder tres bajo «Más del respaldo» (variante A) es un cambio de pantalla → aprobación.
- **«Tengo un código o una clave» tiene que seguir alcanzable** desde Ajustes, además de la bienvenida.
- Los avisos «agregá Homecoming a la pantalla de inicio» (cuando no está instalada) y «necesita internet» siguen saliendo donde esté el respaldo. Mis capturas muestran el de internet (16 palabras) porque corren desde un archivo; en el teléfono instalado no sale ninguno de los dos.
- «Borrar todo» con respaldo encendido conserva su confirmación larga.
- **Ya pendiente en el spec:** no ofrecer «Conectar otro teléfono» a la beta hasta los paquetes 3–4; qué hacen los datos de ejemplo y restaurar con el respaldo encendido. Ninguna variante lo decide.

---

## 3. Variante A · «La misma hoja, ordenada, y lo raro bajo Más»

**Qué cambia en una línea:** la hoja sigue siendo una, pero con tres bloques en orden de uso (Tus números, Tu respaldo, Más) y lo que casi nadie toca se va a hojas hijas.

**Estructura y textos exactos** (arriba a abajo):

1. «Ajustes» · Idioma (Español | English) · Tema (Auto | Claro | Oscuro). Igual que hoy: la tester no encontró el idioma y aquí es lo primero.
2. **Tus números** · Cómo te llamo · Salario neto al mes | Horas que trabajás al mes · (aviso del salario, igual) · Gastos básicos al mes | Día en que te pagan · Ahorro al mes · **Guardar**.
3. **Tu respaldo** ← título nuevo (hoy «Respaldo y otros teléfonos»).
   - Apagado: el aviso de hoy (47 palabras, igual) · «Activar respaldo automático» · «Tengo un código o una clave».
   - Encendido: «Respaldado hace un momento.» · «Conectar otro teléfono» · fila **«Más del respaldo ›** — Ver mi clave, sacar teléfonos, apagar, borrar la copia» que abre una hoja con los 4 botones tal cual.
4. **Más** · filas con flecha:
   - «Moneda ›» (debajo, el símbolo actual: «₡»)
   - «Datos de ejemplo ›» — «Para probar la app con otros casos»
   - «Respaldo en un archivo ›» — «Descargar, exportar pagos, restaurar»
   - «Ver el recorrido otra vez ›»
   - «Borrar todo y empezar de cero ›» en rojo (`--red`, que ya existe)

Cada fila abre una hoja hija con lo mismo que hoy (la hoja vuelve a Ajustes al cerrar, como ya hacen las hojas desde v7.29).

**Mapa: dónde queda cada cosa**

| Cosa | Hoy | A |
|---|---|---|
| Idioma, tema | arriba | arriba (igual) |
| Nombre, salario, horas, básicos, día de pago, ahorro | «Tus números» | «Tus números» (igual, sube un poco) |
| Moneda | chips en medio | Más › Moneda |
| Datos de ejemplo | lista de 6 en medio | Más › Datos de ejemplo |
| Activar respaldo · Tengo un código | «Respaldo y otros teléfonos» | «Tu respaldo» |
| Conectar otro teléfono | id. | «Tu respaldo», primer botón |
| Ver clave, sacar, apagar, borrar copia | 4 botones seguidos | Tu respaldo › Más del respaldo |
| Descargar, exportar, restaurar | «Tus datos» | Más › Respaldo en un archivo |
| Ver el recorrido otra vez | «Tus datos» | Más |
| Borrar todo | último botón celeste | Más, última fila, en rojo |

**Palabras y botones, antes → después**

| | Hoy | A (apagado) | A (encendido) |
|---|---:|---:|---:|
| Palabras en la hoja de Ajustes | 308 | **149** | **124** |
| Botones en la hoja | 24 / 27 | **13** | 13 |
| Alto a 430 | 2,4 pantallas | 1,6 | 1,5 |
| Alto a 320 | 4,4 | 2,75 | 2,7 |
| Palabras al abrir 430 / 320 | 66 / 22 | 67 / 22 | 67 / 22 |
| Palabras sumando hojas hijas | 308 | 321 | 322 |

Ojo: **el total no baja, se reparte.** Lo que baja es lo que hay que leer para hacer lo de siempre. Al abrir a 320 se sigue viendo solo «Idioma» y «Tema».

**Maquetas:** `A/ajustes.html`, `A/ajustes-on.html`, `A/respaldo-mas.html`, `A/moneda.html`, `A/ejemplos.html`, `A/archivo.html`; capturas `A/*-430-light-abre.png`, `A/*-430-dark-entera.png`, `A/*-320-*.png`.

**Textos nuevos (van al diccionario ES/EN):** «Tu respaldo», «Más», «Más del respaldo», «Ver mi clave, sacar teléfonos, apagar, borrar la copia», «Para probar la app con otros casos», «Respaldo en un archivo», «Descargar, exportar pagos, restaurar».

**¿Mueve el diseño?** Ningún token nuevo. Dos cosas que pedirían tu ok: una fila en rojo para «Borrar todo» (hoy nada de la hoja es rojo salvo las confirmaciones) y filas con flecha dentro de Ajustes (el patrón existe en Tu plata y Deudas, no en Ajustes).

**Necesita spec y aprobación:** sí. Títulos nuevos; y con el respaldo encendido cambia la pantalla que 6j describe (tres botones pasan a una hoja hija).

**Con la palabra «intuitivo»:** lo de siempre queda arriba y con un solo botón azul («Guardar»); lo peligroso, último y rojo. Pero sigue siendo una hoja larga que hay que bajar, y a 320 al abrir no se entiende qué hay.

---

## 4. Variante B · «Ajustes solo con lo tuyo; el respaldo y los datos, aparte»

**Qué cambia en una línea:** Ajustes se queda con lo que es tuyo (nombre, plata, día de pago, idioma, tema) y cabe en una pantalla; el respaldo y los datos son dos hojas aparte a las que se entra por una fila.

**Estructura y textos exactos:**

Hoja **Ajustes**: Cómo te llamo · Salario neto al mes | Horas que trabajás al mes · (aviso del salario, igual) · Gastos básicos al mes | Día en que te pagan · Ahorro al mes · **Guardar** · Idioma · Tema · fila «**Tu respaldo ›** — Apagado» (o «Respaldado hace un momento») · fila «**Datos ›** — Moneda, ejemplos, archivos, borrar todo».

Hoja **Tu respaldo**: exactamente lo que dice 6j, sin tocar: apagado, el aviso y los dos botones; encendido, el estado y los cinco botones.

Hoja **Datos**: Moneda (chips y su aviso) · Datos de ejemplo (aviso y las 6 filas) · Tus datos (aviso, Descargar respaldo, Exportar pagos (CSV), Restaurar un respaldo) · Ver el recorrido otra vez · Borrar todo y empezar de cero.

**Mapa**

| Cosa | Hoy | B |
|---|---|---|
| Nombre, salario, horas, básicos, día de pago, ahorro | Ajustes, después de idioma y tema | Ajustes, **primero** |
| Idioma, tema | arriba | Ajustes, después de Guardar |
| Todo el respaldo (activar, código, conectar, clave, sacar, apagar, borrar copia) | sección de Ajustes | hoja «Tu respaldo» |
| Moneda, ejemplos, descargar, exportar, restaurar, recorrido, borrar todo | secciones de Ajustes | hoja «Datos» |

**Palabras y botones, antes → después**

| | Hoy | B · Ajustes | B · Tu respaldo | B · Datos |
|---|---:|---:|---:|---:|
| Palabras | 308 | **74** (77 encendido) | 47 apagado / 28 encendido | 181 |
| Botones | 24 / 27 | **8** | 2 / 5 | 16 |
| Alto a 430 | 2,4 | **1,0** | 0,3 / 0,5 | 1,3 |
| Alto a 320 | 4,4 | 1,8 | 0,6 / 0,8 | 2,4 |
| Palabras al abrir 430 / 320 | 66 / 22 | **67 / 55** | todas | 149 / 118 |
| Suma de las tres hojas | 308 | 302 (286 encendido) | | |

A 430 la hoja de Ajustes cabe casi entera de un vistazo (1,02 pantallas). A 320 se ve el nombre, el salario y las horas al abrir.

**Maquetas:** `B/ajustes.html`, `B/ajustes-on.html`, `B/respaldo.html`, `B/respaldo-on.html`, `B/datos.html` y sus capturas.

**Textos nuevos:** «Tu respaldo», «Apagado», «Datos», «Moneda, ejemplos, archivos, borrar todo». Y el texto del código cambia a «…o «Tengo un código o una clave» (en Ajustes › Tu respaldo)».

**¿Mueve el diseño?** No hay token nuevo. Filas con flecha dentro de Ajustes (igual que A). Idioma pasa debajo de Guardar: si la tester lo busca, lo ve igual porque la hoja es corta, pero a 320 queda bajo el pliegue.

**Necesita spec y aprobación:** sí, pero menos que A en el respaldo: la hoja «Tu respaldo» es la sección de 6j tal cual, solo que sola. Lo que cambia es dónde viven las secciones y cuatro textos.

**Con la palabra «intuitivo»:** abrís y ves tus números y un botón. Dos filas dicen a dónde va lo demás. Cuesta un toque más llegar al respaldo y a borrar todo, y eso es lo que se quiere.

---

## 5. Variante C · «Sin Ajustes: cada dato se cambia donde se ve»

**Qué cambia en una línea:** salario, horas, día de pago, lo básico, ahorro y nombre se cambian tocando el lugar de Hoy donde ya se ven; el engranaje queda con idioma, tema, respaldo, «Más» y borrar todo.

**Estructura y textos exactos:**

Hoja **Ajustes** (engranaje): Idioma · Tema · fila «**Tu respaldo ›** — Apagado» · fila «**Más ›** — Moneda, datos de ejemplo, archivos» · botón «Borrar todo y empezar de cero». 25 palabras, cabe entera a 320.

Hoja **Tu respaldo**: la misma de B (6j tal cual). Hoja **Más**: Moneda · Datos de ejemplo · Respaldo en un archivo (Descargar, Exportar pagos (CSV), Restaurar).

Cuatro hojas nuevas, de un dato cada una:
- **«Cómo te llamo»** · campo · Guardar. Se abre tocando «Hola, Ana» en Hoy.
- **«Lo que vale tu hora»** · «Con esto contamos tu deuda en horas.» · Salario neto al mes | Horas que trabajás al mes · (aviso del salario, igual) · Guardar. Se abre tocando «a ₡5,202 la hora» en la tarjeta de horas de Hoy, y desde «Te llega al mes › Cambiar» del recibo.
- **«Día en que te pagan»** · «Día del mes» · Guardar. Se abre desde el recibo «Hasta que te paguen»: la fila «Te quedan hasta el 30» gana un «Cambiar» (hoy no lo tiene).
- **«Ahorro al mes»** · «Lo que apartás cada mes» · Guardar. Se abre desde «Ahorro › Cambiar» del recibo y desde el chanchito de Tu plata. Hoy ese «Cambiar» abre **toda** la hoja de Ajustes con el cursor en el campo.
- Lo básico ya tiene su hoja («Tus gastos básicos», desde el recibo y desde Tu plata). No cambia.
- «Ver el recorrido otra vez» se quita: cada pestaña ya tiene «¿Cómo funciona esta pantalla?».

**Mapa**

| Cosa | Hoy | C |
|---|---|---|
| Nombre | Ajustes | Hoy › tocar «Hola, Ana» |
| Salario, horas | Ajustes (y recibo › Cambiar, que abre Ajustes) | Hoy › «a ₡5,202 la hora», o recibo › Cambiar → hoja «Lo que vale tu hora» |
| Lo básico | recibo y Tu plata › hoja propia | igual |
| Día de pago | Ajustes | recibo › fila «Te quedan hasta el 30» › Cambiar |
| Ahorro al mes | Ajustes (recibo › Cambiar abre Ajustes) | recibo o Tu plata › Cambiar → hoja «Ahorro al mes» |
| Idioma, tema | Ajustes | engranaje |
| Todo el respaldo | Ajustes | engranaje › Tu respaldo |
| Moneda, ejemplos, descargar, exportar, restaurar | Ajustes | engranaje › Más |
| Ver el recorrido otra vez | Ajustes | se quita (queda «¿Cómo funciona esta pantalla?») |
| Borrar todo | Ajustes | engranaje, último |

**Palabras y botones, antes → después**

| | Hoy | C · engranaje | C · Más | Hojas de un dato |
|---|---:|---:|---:|---:|
| Palabras | 308 | **25** | 172 | nombre 7 · hora 52 · día 9 · ahorro 9 |
| Botones | 24 / 27 | **8** (5 son Idioma y Tema) | 14 | 1 cada una |
| Campos | 6 | 0 | 0 | 1–2 |
| Alto a 430 / 320 | 2,4 / 4,4 | **0,5 / 0,9** (cabe entera) | 1,15 / 2,2 | caben |
| Suma con Más y las cuatro hojas | 308 | 274 | | |

**Maquetas:** `C/engranaje.html`, `C/mas.html`, `C/nombre.html`, `C/hora.html`, `C/diapago.html`, `C/ahorro.html`, `C/recibo.html` (el recibo con el «Cambiar» nuevo; maqueta reducida, sin gastos del año) y `C/hoy-anotado-430.png` (la captura real de Hoy con los cuatro puntos que se tocarían marcados; las marcas son solo para explicar).

**Textos nuevos:** «Más», «Moneda, datos de ejemplo, archivos», «Tu respaldo», «Apagado», «Lo que vale tu hora», «Con esto contamos tu deuda en horas.», «Día del mes», «Lo que apartás cada mes», «Respaldo en un archivo». Se quita `tour_btn` del engranaje (la clave sigue existiendo para «¿Cómo funciona esta pantalla?»).

**¿Mueve el diseño?** Sí, más que A y B: tres lugares de Hoy pasan a ser tocables («Hola, Ana», la línea de la hora, la fila del día de pago). Hay que señalarlo de alguna forma que ya exista (el subrayado punteado de «¿Cómo funciona esta pantalla?» o la pastilla «Cambiar» del recibo); eso lo decidís vos. Sin tokens nuevos.

**Necesita spec y aprobación:** sí, la que más. Cuatro hojas nuevas, tres toques nuevos en Hoy, quitar un botón, y el respaldo se mueve una hoja adentro (texto del código).

**Riesgo propio de C:** quien piensa «quiero cambiar mi salario» y va al engranaje **no lo encuentra**. Si vas por C, propongo una fila en el engranaje que lo diga: «**Tu salario, tus horas y tu día de pago ›** — Están en Hoy: tocá «Ver de dónde sale»» (13 palabras más; no está en la maqueta, la agrego si la querés).

**Con la palabra «intuitivo»:** es la que más se acerca a «tocás lo que querés cambiar». El engranaje queda tan chico que ya no asusta. El precio es que alguien tiene que descubrir que la cifra se toca; sin señal visible, es peor que hoy.

---

## 6. Las tres, lado a lado

| Criterio | Hoy | A | B | C |
|---|---|---|---|---|
| Palabras al abrir el engranaje (430 / 320) | 66 / 22 | 67 / 22 | 67 / 55 | **25 / 25** (todo) |
| Botones en la primera hoja | 24 | 13 | 8 | 8 |
| Cabe sin bajar a 430 | no (2,4) | no (1,6) | casi (1,02) | **sí** (0,5) |
| Toques para cambiar el salario | engranaje, bajar, campo, Guardar | igual | engranaje, campo, Guardar | Hoy › la cifra, campo, Guardar |
| Toques para activar el respaldo | engranaje, bajar, Activar | engranaje, bajar, Activar | engranaje, Tu respaldo, Activar | igual que B |
| Toques para borrar todo | engranaje, bajar 4 pantallas | engranaje, bajar, fila roja | engranaje, Datos, bajar | engranaje, botón |
| Palabras en total (todas las hojas) | 308 | 321 | 302 | 274 |
| Pantallas de 6j que cambian | — | 1 (encendido) | 0 (solo se mueve) | 0 (solo se mueve) |
| Textos nuevos | — | 7 | 4 + 1 cambio | 9 + 1 cambio + 1 que se quita |
| Código nuevo (mi estimación) | — | 1 día | 1 día | 3–4 días y pruebas nuevas |
| Riesgo principal | — | sigue larga | idioma bajo el pliegue a 320 | hay que descubrir qué se toca |

Ninguna resuelve sola lo del idioma en la bienvenida: eso es del frente de primer uso.

## 7. Textos que se podrían acortar en cualquiera de las tres (decidís vos; las maquetas usan los de hoy)

| Clave | Hoy | Propuesta | Palabras |
|---|---|---|---:|
| `sy_off_hint` | «Tus números se guardan cerrados en nuestro servidor, con una llave que solo tienen tus teléfonos. Nosotros no la podemos abrir. Sirve si perdés el teléfono, si usás dos o si llevan el plan en pareja.» | «Guardamos una copia cerrada de tus números. Solo tus teléfonos la abren; nosotros no. Sirve si perdés el teléfono, si usás dos o si llevan el plan en pareja.» | 47 → 30 |
| `set_demo_hint_own` | «Para probar la app con otros casos. Cargar un ejemplo reemplaza tus datos: antes tocá «Descargar respaldo», más abajo, y con «Restaurar un respaldo» volvés a lo tuyo.» | «Para probar la app con otros casos. Reemplaza tus datos: antes descargá un respaldo.» | 30 → 14 |
| `csv` | «Exportar pagos (CSV)» | «Bajar mis pagos en una tabla» | jerga fuera |
| `sal_hint` | 33 palabras | dejarlo: es el único lugar que le habla a quien no tiene salario fijo (la tester). Si se acorta, que no pierda «lo de un mes flojo». | — |
| Tema | está en Ajustes y en la cabecera | quitarlo de uno de los dos | −4 |

## 8. Qué necesita spec y tu aprobación, resumido

- **Las tres:** títulos y filas nuevas (arriba, por variante); filas con flecha dentro de Ajustes; el texto del código cuando «Tengo un código o una clave» queda una hoja adentro (B, C, y A encendido).
- **A:** la pantalla «encendido» de 6j pierde tres botones a favor de «Más del respaldo»; fila roja para «Borrar todo».
- **B:** casi nada más.
- **C:** cuatro hojas nuevas, tres toques nuevos en Hoy con su señal visual, quitar «Ver el recorrido otra vez» del engranaje.
- **Siempre tuyo (ya en el spec):** ofrecer o no «Conectar otro teléfono» en la beta; datos de ejemplo y restaurar con respaldo encendido.

## Cómo llegué aquí

- **Supuse** que «confundida con todo lo que hay» es sobre todo cantidad y mezcla, no una palabra concreta: lo apoyan las medidas (24 botones iguales, 74 % de palabras en cosas de una vez) más que el relato, que no da detalle.
- **Pesé más** lo que se ve al abrir y los toques para lo que se hace cada tanto, que el total de palabras. Por eso digo claro que A y B casi no bajan el total: lo reparten.
- **Medí en Chromium** con otra letra que la del iPhone y desde un archivo; por eso sale el aviso «necesita internet» (16 palabras) que en el teléfono instalado no sale. Las alturas son aproximadas.
- **Las maquetas usan el CSS real** (copiado, no reescrito), así que los tamaños y colores son los de la app; lo que no es real es el contenido detrás de la hoja.
- **Dudas:** no sé si en C la gente descubre que «Hola, Ana» o la cifra de la hora se tocan; no lo probé con nadie. Tampoco sé cuánto usás vos los datos de ejemplo en demos: si es mucho, en A y B quedan a dos toques y en C a dos también.
- **Sesgos:** yo escribí buena parte de estos textos y tiendo a defenderlos; por eso separé «acortar textos» (sección 7) de «ordenar» (las variantes). Y me gusta C porque es la más limpia, así que le puse el riesgo por escrito para no venderla.
