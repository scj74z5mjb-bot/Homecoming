# MEDIDAS · reacomodo de «Ajustes» (tanda 5, 14 nov 2026)

Maqueta: `reac.css` + `reac.js`, inyectados encima de la v8 real (`wv8/app`, sin tocarla). `<html data-reac="…">` elige la propuesta; sin `data-reac`, la v8 de hoy queda intacta.
Todos los números de este archivo salen de un script (se dice cuál). Reloj fijo 2026-11-11 10:00 (Costa Rica). Hora de inicio: Sat Nov 14 07:33:13 UTC 2026. Hora de fin: Sat Nov 14 09:36:23 UTC 2026.

- **«Cada cosa una vez»** (`ajustes-una-vez`, la ordenada): los cuatro grupos de la fila 22, igual que hoy. Sale «Ver el recorrido otra vez»; «Datos de ejemplo» enseña qué ejemplo está cargado; todas las filas miden 52 px (53 con su raya).
- **«Tus números a la vista»** (`numeros-a-la-vista`, la arriesgada): arriba, un bloque con los seis datos ya puestos; lo que te llega manda, con el tamaño del dato que gana en cada pestaña (68/700, que encoge hasta caber: 58 px a 440 · 36 px a 320); debajo, tres filas («Preferencias», «Tus datos», «Ayuda») que abren cada una su pantalla. Cambia la fila 22: **es voto de Wil**.

## 1. Inventario de Ajustes en la v8 de hoy (`inventario.js` → `datos/inventario.md`, `datos/inventario.json`)

Clics reales a 440 × 956. Estados: ejemplo «base», PRO encendido, respaldo encendido y activado (con `servidor/boveda.mjs` en memoria, sin internet), inglés. La tabla completa de los cuatro estados está en `datos/inventario.md`; aquí va «base» y lo que cambia en los otros.

**Estado «base»** · al entrar: Tus números (abierto) · Preferencias (cerrado) · Tus datos (cerrado) · Ayuda (cerrado)

| # | Grupo | Fila | Dato que enseña | Alto | Qué abre (huella) | Toques desde una pestaña |
|---|---|---|---|---|---|---|
| 1 | Tus números | Lo que te llega al mes | ₡1,450,000 | 53 | hoja `set:sal` «Lo que te llega al mes» | 2 |
| 2 | Tus números | Día de pago | 24 | 53 | hoja `set:pay` «Día de pago» (campos: sPay) | 2 |
| 3 | Tus números | Horas que trabajás a la semana | 40 | 53 | hoja `set:hrs` «Horas que trabajás a la semana» (campos: sHrs) | 2 |
| 4 | Tus números | Lo básico al mes | ₡800,000 | 53 | hoja `set:ess` «Lo básico al mes» (campos: sEss) | 2 |
| 5 | Tus números | Ahorro al mes | ₡60,000 | 52 | hoja `set:fund` «Ahorro al mes» (campos: sFund) | 2 |
| 6 | Preferencias | Cómo te llamo | Wil | 53 | hoja `set:name` «Cómo te llamo» (campos: sName) | 3 |
| 7 | Preferencias | Idioma | Español | 53 | hoja `set:lang` «Idioma» | 3 |
| 8 | Preferencias | Tema | Claro | 53 | hoja `set:theme` «Tema» | 3 |
| 9 | Preferencias | Moneda | ₡ | 52 | hoja `cur` «Moneda» | 3 |
| 10 | Tus datos | Descargar respaldo | (ninguno) | 53 | baja `homecoming-respaldo-2026-11-11.json` | 3 |
| 11 | Tus datos | Exportar pagos (CSV) | (ninguno) | 53 | baja `homecoming-pagos.csv` | 3 |
| 12 | Tus datos | Restaurar un respaldo | (ninguno) | 52 | abre el selector de archivos | 3 |
| 13 | Tus datos | Borrar todo y empezar de cero | (ninguno) | 44 | pregunta: «¿Borrar todo? Tus datos se borran de este celular y volvés a la bienve» | 3 |
| 14 | Ayuda | Ver el recorrido otra vez | (ninguno) | 53 | recorrido today:0: «1 de 4 Tu deuda, en horas de trabajo Lo …» | 3 |
| 15 | Ayuda | Datos de ejemplo | (ninguno) | 53 | pantalla `more` «Datos de ejemplo» | 3 |
| 16 | Ayuda | Contanos · «¿Algo no se entiende? Escribinos.» | (ninguno) | 77 | hoja `fb` «Contanos» (campos: fbTxt) | 3 |

Frases dentro de los grupos: «Se guardan solo en este celular. Descargá un respaldo de vez en cuando.»

Lo mismo desde otra pantalla (clic real, contando desde Hoy):

| Dato o función | Camino | Toques | Qué abre | ¿La misma hoja que la fila de Ajustes? |
|---|---|---|---|---|
| sal | Tu plata → fila «Te llega al mes» | 2 | hoja `set:sal` «Lo que te llega al mes» | sí |
| pay | Tu plata → cajita «Hasta tu día de pago» | 2 | hoja `set:pay` «Día de pago» (campos: sPay) | sí |
| pay | Ajustes → «Lo que te llega al mes» → «Cambiar» (el campo del día está ahí) | 3 | pantalla `set:sal` «Lo que te llega al mes» (campos: sSal,sQ1,sPay,sAgui) | no |
| ess | Tu plata → fila «Lo básico» | 2 | hoja `` «Lo básico» (campos: eEss) | no |
| fund | Progreso → «¿Querés ahorrar? Acá te ayudo» | 2 | pantalla `ahorrar` «¿Querés ahorrar? Acá te ayudo» | no |
| tour | «?» de la barra de arriba (en Hoy) | 1 | recorrido today:0: «1 de 4 Tu deuda, en horas de trabajo Lo …» | sí |

Dónde más se lee el dato sin entrar a Ajustes (mismo texto en la pestaña): pay: today, savings · name: today · sal: savings · ess: savings · fund: savings

Errores de consola: 0

Lo que cambia en los otros estados (mismas filas y mismas huellas en todo lo demás):

- **PRO encendido:** Ajustes no cambia en nada (16 filas, los mismos datos). Lo que cambia es el otro camino a «Lo básico»: con el PRO, la fila «Lo básico» de Tu plata ya no abre una hoja (baja a la tarjeta de grupos), así que el único lugar donde se cambia el total de lo básico es Ajustes.
- **Respaldo encendido:** «Tus datos» gana una fila al inicio, «Tu respaldo» (hoja `sync`), y su frase pasa a «Además del respaldo automático, podés descargar un archivo de respaldo cuando querás.» (17 filas). La fila no enseña si el respaldo está activado.
- **Inglés:** las mismas 16 filas; ningún rótulo se sale ni se corta (medido en `medir.js`).
- **Datos propios** (fila 21): la frase `set_demo_hint_own` vive dentro de la pantalla «Datos de ejemplo», no en Ajustes; en Ajustes la fila es igual con datos de ejemplo o propios.

### Las tres sospechas del encargo, contra el inventario

1. **«Hay que tocar para ver el dato de Tus números»: no es cierto en la v8 de hoy.** Las cinco filas de «Tus números» enseñan su dato a la derecha (`setVal(k)`) y el grupo entra abierto: 1 toque (el engranaje) para verlos. Lo que sí es cierto: los cuatro datos de «Preferencias» (nombre, idioma, tema, moneda) piden 2 toques para verse y 3 para cambiarse, y tres filas guardan algo que no enseñan: «Datos de ejemplo» (cuál está cargado), «Tu respaldo» (activado o no) y «Lo que te llega al mes» (adentro van también el día de pago, la quincena y el aguinaldo).
2. **«Abierto, Ajustes es largo»: cierto.** Al entrar cabe en una pantalla a 440 × 956, pero con los cuatro grupos abiertos mide 1379 px a 440 y 1423 px a 320 (tabla 5).
3. **«Dos caminos para lo mismo»: cierto en 5 de las 16 filas** (tabla de arriba, «Lo mismo desde otra pantalla»):
   - «Ver el recorrido otra vez» = el «?» de la barra de arriba en Hoy: el mismo recorrido (`today:0`), a 1 toque en vez de 3. La fila además hace `S.swHint=false`, pero la pista de deslizar está apagada en el código (`SW_PISTA=false`): hoy no se ve ninguna diferencia.
   - «Lo que te llega al mes» = la fila «Te llega al mes» de Tu plata: la MISMA hoja (`set:sal`).
   - «Día de pago» = la cajita «Hasta tu día de pago» de Tu plata: la MISMA hoja (`set:pay`). Y hay un tercer lugar: el campo `sPay` dentro de «Lo que te llega al mes → Cambiar».
   - «Lo básico al mes» ≈ la fila «Lo básico» de Tu plata: el mismo dato (`S.essentials`) pero OTRA hoja (`shEss`, con su dibujo, su explicación y el campo `eEss`). Dos hojas distintas para un número; con el PRO, la de Tu plata ni se abre.
   - «Ahorro al mes»: en Progreso, «¿Querés ahorrar? Acá te ayudo» habla del mismo dato pero no lo cambia (sus acciones son «Agregué» y cerrar): no es un segundo camino.
   - No tienen otro camino: horas, nombre, idioma, tema, moneda, respaldo, los tres archivos, «Borrar todo», «Datos de ejemplo» y «Contanos».

## 2. Qué se quita y qué se mueve

### «Cada cosa una vez»

| Qué | De dónde | A dónde | Cómo llega la persona ahora |
|---|---|---|---|
| Fila «Ver el recorrido otra vez» | Ajustes → Ayuda | sale de la vista (el botón sigue en la página, escondido) | «?» de la barra de arriba, en Hoy: 1 toque (antes 3); abre el mismo recorrido (`toques.js`) |
| «¿Algo no se entiende? Escribinos.» (segunda línea de «Contanos») | Ajustes → Ayuda → fila «Contanos» | sale de la vista (queda como nombre accesible del botón) | la hoja «Contanos» abre con su pregunta («¿Qué no entendiste o qué te costó? ¿En qué pantalla fue?») |
| Dato de «Datos de ejemplo» (nuevo en la fila) | la hoja «Datos de ejemplo» (el ejemplo con ✓) | a la derecha de la fila | se ve al abrir «Ayuda»; sale de `t('demo_'+S.demo)`; con datos propios no hay dato |
| «Borrar todo y empezar de cero» | igual | igual | pasa de 44 px y peso 600 a 52 px y peso 500, como las demás filas |

Lo demás no se mueve: los cuatro grupos, su orden, sus rótulos y la manera de abrir y cerrar son los de la fila 22 (medido: regla `fila-22-entrada`).

**Filas repetidas que NO saqué, y por qué** (el encargo pide la lista exacta; esto es voto de Wil): «Lo que te llega al mes», «Día de pago» y «Lo básico al mes» también están a un toque en Tu plata. Sacarlas deja «Tus números» con dos filas (horas y ahorro) y obliga a ir a Tu plata para ver lo que te llega: Ajustes dejaría de ser el lugar de tus números, que es justo lo que la fila 22 quiso ordenar. Además «Lo básico» de Tu plata abre otra hoja y con el PRO no abre ninguna. La variante está armada para que se pueda ver (`data-reac-estricta`, captura `capturas/una-vez-variante-estricta-abiertos-base-440-dia.png`), sin medir en los nueve anchos. Toques si salieran (contando desde Hoy; desde Tu plata es 1 menos): lo que te llega 2 → 2, día de pago 2 → 2, lo básico 2 → 2 (y con el PRO, sin camino para cambiar el total).

### «Tus números a la vista»

| Qué | De dónde | A dónde | Cómo llega la persona ahora |
|---|---|---|---|
| Los cinco datos de «Tus números» | filas del grupo «Tus números» (rótulo a la izquierda, dato a la derecha) | casillas de un bloque: rótulo arriba (13), dato abajo (20/500); lo que te llega, arriba y a todo el ancho, en 68/700 que encoge hasta caber | igual: 1 toque para verlos, tocar la casilla abre la misma hoja |
| «Cómo te llamo» | grupo «Preferencias» | última casilla del bloque | VER 2 → 1 toque; CAMBIAR 3 → 2 |
| Orden de los datos | lo que te llega, día de pago, horas, lo básico, ahorro | lo que te llega; lo básico y ahorro; horas; día de pago y nombre | la plata junta, después el tiempo, después vos |
| Rótulo «Tus números» | botón que abre y cierra el grupo | rótulo del bloque (12/600 mayúsculas); ya no se toca | el bloque está siempre abierto |
| «Preferencias», «Tus datos», «Ayuda» | grupos que se abren en su lugar | tres filas con «›»; cada una abre una pantalla con sus mismas filas | los mismos 3 toques hasta cada función (tabla 3) |
| «Idioma», «Tema», «Moneda» | grupo «Preferencias» | pantalla «Preferencias» | 3 toques, igual |
| Frase de «Tus datos», «Tu respaldo», los tres archivos, «Borrar todo» | grupo «Tus datos» | pantalla «Tus datos» | 3 toques, igual |
| «Ver el recorrido otra vez», «Datos de ejemplo», «Contanos» (con su segunda línea) | grupo «Ayuda» | pantalla «Ayuda» | 3 toques, igual |
| «Atrás» (botón de abajo) | no existía | al final de cada una de las tres pantallas | el mismo botón `sheet-back` de «Moneda» y «Datos de ejemplo»; arriba queda «‹ Atrás» |

No sale nada: las 16 filas (17 con el respaldo) siguen, cada una una sola vez.

**Cómo está hecha la pantalla de cada grupo:** la capa no reescribe ninguna función de la app. Abre la hoja con `openSheet()` de la app y el nombre de pantalla `settings`, que ya está en la lista `PANT` (pantalla completa con «‹ Atrás», el mismo movimiento de 320 ms). El contenido es una copia de los nodos que `12-ajustes-grupos.js` ya pintó en Ajustes (que quedan escondidos); cada botón conserva su `data-action` y lo atiende el manejador de siempre. Al construirlo de verdad, cada grupo sería una función propia (`shAjGrupo(k)`) con su nombre en `PANT`.

## 3. Toques (`toques.js` → `datos/toques.md`, `datos/toques.json`)

Clics reales desde Hoy, a 440 × 956 y 320 × 568, ejemplo «base» (y «Tu respaldo» con el respaldo activado). La huella compara tipo (hoja, pantalla, pregunta, descarga, recorrido), llave de la hoja, título y campos.

| Función | Qué abre | v8 de hoy | «Cada cosa una vez» | «Tus números a la vista» | ¿Abre lo mismo? (una vez · a la vista) |
|---|---|---|---|---|---|
| Lo que te llega al mes | hoja `set:sal` | 2 | 2 | 2 | sí · sí (a 320: sí · sí) |
| Día de pago | hoja `set:pay` | 2 | 2 | 2 | sí · sí (a 320: sí · sí) |
| Horas que trabajás a la semana | hoja `set:hrs` | 2 | 2 | 2 | sí · sí (a 320: sí · sí) |
| Lo básico al mes | hoja `set:ess` | 2 | 2 | 2 | sí · sí (a 320: sí · sí) |
| Ahorro al mes | hoja `set:fund` | 2 | 2 | 2 | sí · sí (a 320: sí · sí) |
| Cómo te llamo | hoja `set:name` | 3 | 3 | 2 | sí · sí (a 320: sí · sí) |
| Idioma | hoja `set:lang` | 3 | 3 | 3 | sí · sí (a 320: sí · sí) |
| Tema | hoja `set:theme` | 3 | 3 | 3 | sí · sí (a 320: sí · sí) |
| Moneda | hoja `cur` | 3 | 3 | 3 | sí · sí (a 320: sí · sí) |
| Descargar respaldo | baja `homecoming-respaldo-2026-11-11.json` | 3 | 3 | 3 | sí · sí (a 320: sí · sí) |
| Exportar pagos (CSV) | baja `homecoming-pagos.csv` | 3 | 3 | 3 | sí · sí (a 320: sí · sí) |
| Restaurar un respaldo | selector de archivos | 3 | 3 | 3 | sí · sí (a 320: sí · sí) |
| Borrar todo y empezar de cero | pregunta «¿Borrar todo? Tus datos se b…» | 3 | 3 | 3 | sí · sí (a 320: sí · sí) |
| Ver el recorrido otra vez | recorrido today:0 | 3 | 1 | 3 | sí · sí (a 320: sí · sí) |
| Datos de ejemplo | pantalla `more` | 3 | 3 | 3 | sí · sí (a 320: sí · sí) |
| Contanos | hoja `fb` | 3 | 3 | 3 | sí · sí (a 320: sí · sí) |
| Tu respaldo (solo con el respaldo encendido) | hoja `sync` | 3 | 3 | 3 | sí · sí |

| Dato | VER: v8 de hoy | VER: una vez | VER: a la vista | CAMBIAR: v8 de hoy | CAMBIAR: una vez | CAMBIAR: a la vista | A 320 × 568, ¿se ve sin deslizar? (v8 · una vez · a la vista) |
|---|---|---|---|---|---|---|---|
| Lo que te llega al mes (₡1,450,000) | 1 | 1 | 1 | 3 | 3 | 3 | sí · sí · sí |
| Día de pago (24) | 1 | 1 | 1 | 2 | 2 | 2 | sí · sí · sí |
| Horas que trabajás a la semana (40) | 1 | 1 | 1 | 2 | 2 | 2 | sí · sí · sí |
| Lo básico al mes (₡800,000) | 1 | 1 | 1 | 2 | 2 | 2 | sí · sí · sí |
| Ahorro al mes (₡60,000) | 1 | 1 | 1 | 2 | 2 | 2 | sí · sí · sí |
| Cómo te llamo (Wil) | 2 | 2 | 1 | 3 | 3 | 2 | no · no · sí |
| Idioma (Español) | 2 | 2 | 2 | 3 | 3 | 3 | no · no · sí |
| Tema (Claro) | 2 | 2 | 2 | 3 | 3 | 3 | no · no · sí |
| Moneda (₡) | 2 | 2 | 2 | 3 | 3 | 3 | no · no · sí |

Funciones que abren lo mismo que en la v8 de hoy (440 y 320, más «Tu respaldo» a 440): «Cada cosa una vez» 33 de 33 · «Tus números a la vista» 33 de 33. Fallas: 0.

Sabotaje (`FALLA=1 node toques.js`: la fila «Moneda» deja de recibir toques en las dos propuestas): Funciones que abren lo mismo que en la v8 de hoy (440 y 320, más «Tu respaldo» a 440): «Cada cosa una vez» 31 de 33 · «Tus números a la vista» 31 de 33. Fallas: 8. Primera: «440 cur una-vez: abre otra cosa {"tipo":"NO SE PUDO TOCAR","k":"#view .aj-grupo[data-g=\"app\"] [data-action=cur-sheet]"} ≠ {"tipo":"hoja","k":"cur","titulo":"Moneda","campos":""}»

**Cambiar y volver** (`guardar.js` → `datos/guardar.json`): en la v8 de hoy y en las dos propuestas, a 440 y a 320, se cambia el día de pago, el nombre, la moneda, el tema y el idioma con clics reales, se guarda, y se comprueba que Ajustes enseña el dato nuevo y que el «atrás» del navegador vuelve a Ajustes. Resultado: 60 de 60. Sabotaje (`FALLA=1 node guardar.js`: se esconde el dato del día de pago): 56 de 60, salió con 1. Primera: «ajustes-una-vez·440 día de pago: después de Guardar, Ajustes dice «null»». El primer sabotaje que escribí (vaciar `__v8runs`) no hizo fallar nada, porque la capa también corre con su observador; lo cambié por este.

## 4. Cifras repetidas (`largo.js` → `datos/largo.md`)

Cifras repetidas (cuántas veces sale cada monto en la pantalla de Ajustes; estados base y largo, 440):

| Estado | Versión | Vista | Montos y veces |
|---|---|---|---|
| base | 7.114 | Ajustes | ₡1,450,000 × 1 · ₡800,000 × 1 · ₡60,000 × 1 |
| largo | 7.114 | Ajustes | ₡11,162,200 × 1 · ₡1,116,220,000 × 1 · ₡1,116,220 × 1 |
| base | v8 de hoy | al entrar | ₡1,450,000 × 1 · ₡800,000 × 1 · ₡60,000 × 1 |
| base | v8 de hoy | los cuatro abiertos | ₡1,450,000 × 1 · ₡800,000 × 1 · ₡60,000 × 1 |
| largo | v8 de hoy | al entrar | ₡11,162,200 × 1 · ₡1,116,220,000 × 1 · ₡1,116,220 × 1 |
| largo | v8 de hoy | los cuatro abiertos | ₡11,162,200 × 1 · ₡1,116,220,000 × 1 · ₡1,116,220 × 1 |
| base | «Cada cosa una vez» | al entrar | ₡1,450,000 × 1 · ₡800,000 × 1 · ₡60,000 × 1 |
| base | «Cada cosa una vez» | los cuatro abiertos | ₡1,450,000 × 1 · ₡800,000 × 1 · ₡60,000 × 1 |
| largo | «Cada cosa una vez» | al entrar | ₡11,162,200 × 1 · ₡1,116,220,000 × 1 · ₡1,116,220 × 1 |
| largo | «Cada cosa una vez» | los cuatro abiertos | ₡11,162,200 × 1 · ₡1,116,220,000 × 1 · ₡1,116,220 × 1 |
| base | «Tus números a la vista» | al entrar | ₡1,450,000 × 1 · ₡800,000 × 1 · ₡60,000 × 1 |
| largo | «Tus números a la vista» | al entrar | ₡11,162,200 × 1 · ₡1,116,220,000 × 1 · ₡1,116,220 × 1 |

Tamaño de «lo que te llega al mes» en «Tus números a la vista» (px; 68 que encoge de 2 en 2 hasta caber): base 440: 58 · nueva 440: 58 · pro 440: 58 · propios 440: 58 · en 440: 58 · largo 440: 60 · respaldo 440: 58 · base 320: 36 · nueva 320: 36 · pro 320: 36 · propios 320: 36 · en 320: 36 · largo 320: 36 · respaldo 320: 36

Vistas con algún monto repetido (todos los estados, 440 y 320): 0 de 140.

## 5. Largo (`largo.js` → `datos/largo.md`, `datos/largo.json`)

«Alto» es el alto de la página (o de la pantalla abierta); «se desliza» es lo que queda debajo del borde. Filas = botones a la vista. La 7.114 pone parte de Ajustes en la hoja «Más». Aquí van tres estados (base, largo y respaldo); los siete están en `datos/largo.md` (nueva, pro, propios e inglés miden como base, con diferencias de 24 px o menos).

| Estado | Versión | Vista | 440 × 956: alto · se desliza · filas | 320 × 568: alto · se desliza · filas |
|---|---|---|---|---|
| base | 7.114 | Ajustes | 956 · 0 · 11 | 876 · 308 · 11 |
| base | 7.114 | hoja «Más» | 1299 · 343 · 13 | 1476 · 908 · 13 |
| largo | 7.114 | Ajustes | 956 · 0 · 11 | 922 · 354 · 11 |
| largo | 7.114 | hoja «Más» | 1299 · 343 · 13 | 1476 · 908 · 13 |
| base | v8 de hoy | al entrar | 956 · 0 · 9 | 728 · 160 · 9 |
| base | v8 de hoy | los cuatro abiertos | 1379 · 423 · 20 | 1423 · 855 · 20 |
| largo | v8 de hoy | al entrar | 956 · 0 · 9 | 752 · 184 · 9 |
| largo | v8 de hoy | los cuatro abiertos | 1403 · 447 · 20 | 1471 · 903 · 20 |
| base | «Cada cosa una vez» | al entrar | 956 · 0 · 9 | 728 · 160 · 9 |
| base | «Cada cosa una vez» | los cuatro abiertos | 1310 · 354 · 19 | 1378 · 810 · 19 |
| largo | «Cada cosa una vez» | al entrar | 956 · 0 · 9 | 752 · 184 · 9 |
| largo | «Cada cosa una vez» | los cuatro abiertos | 1334 · 378 · 19 | 1426 · 858 · 19 |
| base | «Tus números a la vista» | al entrar | 956 · 0 · 9 | 761 · 193 · 9 |
| base | «Tus números a la vista» | pantalla app | 956 · 0 · 4 | 568 · 0 · 4 |
| base | «Tus números a la vista» | pantalla datos | 956 · 0 · 5 | 568 · 0 · 5 |
| base | «Tus números a la vista» | pantalla ayuda | 956 · 0 · 4 | 568 · 0 · 4 |
| largo | «Tus números a la vista» | al entrar | 956 · 0 · 9 | 831 · 263 · 9 |
| largo | «Tus números a la vista» | pantalla app | 956 · 0 · 4 | 568 · 0 · 4 |
| largo | «Tus números a la vista» | pantalla datos | 956 · 0 · 5 | 568 · 0 · 5 |
| largo | «Tus números a la vista» | pantalla ayuda | 956 · 0 · 4 | 568 · 0 · 4 |
| respaldo | 7.114 | Ajustes | 956 · 0 · 12 | 920 · 352 · 12 |
| respaldo | 7.114 | hoja «Más» | 1324 · 368 · 13 | 1502 · 934 · 13 |
| respaldo | v8 de hoy | al entrar | 956 · 0 · 9 | 728 · 160 · 9 |
| respaldo | v8 de hoy | los cuatro abiertos | 1432 · 476 · 21 | 1496 · 928 · 21 |
| respaldo | «Cada cosa una vez» | al entrar | 956 · 0 · 9 | 728 · 160 · 9 |
| respaldo | «Cada cosa una vez» | los cuatro abiertos | 1363 · 407 · 20 | 1427 · 859 · 20 |
| respaldo | «Tus números a la vista» | al entrar | 956 · 0 · 9 | 761 · 193 · 9 |
| respaldo | «Tus números a la vista» | pantalla app | 956 · 0 · 4 | 568 · 0 · 4 |
| respaldo | «Tus números a la vista» | pantalla datos | 956 · 0 · 6 | 568 · 0 · 6 |
| respaldo | «Tus números a la vista» | pantalla ayuda | 956 · 0 · 4 | 568 · 0 · 4 |

Meta del encargo: «Tus números a la vista» entra en 440 × 956 sin deslizar en los siete estados (regla `una-pantalla-440x956` de `medir.js`: 14 de 14). A 320 × 568 se deslizan 193 px (ejemplo «base»): el bloque con los seis datos termina dentro de la primera pantalla y las tres filas quedan debajo del borde; la v8 de hoy, al entrar, desliza 160 px.

## 6. Pruebas (`medir.js`; `bash medir.sh` corre todo)

9 anchos (320, 360, 375, 390, 393, 402, 414, 430, 440) × día y noche × 7 estados (base, nueva, pro, propios, en, largo, respaldo) × 2 propuestas. Vistas: «Cada cosa una vez», al entrar y con los cuatro abiertos; «Tus números a la vista», la raíz y sus tres pantallas.

```
== resultado
fila-22-entrada            126 de 126
fuera-cortado              756 de 756
espacio-8px                756 de 756
toques-44                  756 de 756
filas-mismo-alto           252 de 252
no-se-pierde               378 de 378
consola                    756 de 756
seis-datos-y-tres-filas    126 de 126
abre-su-pantalla           378 de 378
atras-vuelve-a-ajustes     378 de 378
una-pantalla-440x956       14 de 14
contraste-texto            756 de 756
TOTAL                      5432 de 5432
contraste, el peor texto: {"t":"Borrar todo y empezar de cero","ratio":4.8,"minimo":4.5,"texto":"#F47C7C","fondo":"#2C3347","fs":17,"caso":"ajustes-una-vez-base-light-414-abiertos"}
```

Qué mide cada regla: `fuera-cortado` (nada fuera del ancho, cortado ni salido de su fila) · `espacio-8px` (`espacio-lib.js`: 8 px entre cosas, 4 dentro de un control) · `toques-44` · `contraste-texto` (peor píxel, `contraste-aj.py`, copia de `contraste8.py`; 4,5:1, o 3:1 en letra grande) · `no-se-pierde` (todo el texto de Ajustes en la v8 de hoy contra la propuesta, con lista EXACTA) · `consola` · `fila-22-entrada` (al entrar, solo «Tus números» abierto) · `filas-mismo-alto` (toda fila de un renglón mide 52 o 53 px y todas tienen la misma letra y el mismo relleno) · `seis-datos-y-tres-filas` · `una-pantalla-440x956` · `abre-su-pantalla` (pantalla completa, llave `settings:<grupo>`, el título una sola vez, «‹ Atrás») · `atras-vuelve-a-ajustes`.

Lista de permitidos de «no se pierde nada» (exacta; `SALEN` y `ENTRAN` en `medir.js`):

| Propuesta | Sale o entra | Texto | Veces | Porqué |
|---|---|---|---|---|
| Cada cosa una vez | sale | «Ver el recorrido otra vez» / “See the tour again” | 1 | el «?» de la barra abre el mismo recorrido a 1 toque |
| Cada cosa una vez | sale | «¿Algo no se entiende? Escribinos.» / “Something unclear? Write to us.” | 1 | para que «Contanos» mida como las demás filas |
| Cada cosa una vez | entra | el nombre del ejemplo cargado (`demo_*`) | 1, solo con datos de ejemplo | el dato de la fila «Datos de ejemplo» |
| Tus números a la vista | entra | «Atrás» / “Back” | 3 | el botón de abajo de cada una de las tres pantallas |

### Cada regla, vista fallar (`bash falla.sh` → `datos/falla-<regla>.log`; a 440, de día, ejemplo «base»)

| Sabotaje | Qué rompe | Regla que tiene que fallar | Qué imprimió |
|---|---|---|---|
| `fuera` | el dato de cada fila se corre 90 px a la derecha | `fuera-cortado` | `fuera-cortado` 2 de 6; primera falla: «fuera-cortado · ajustes-una-vez·base·light·440·entrada fuera val 396→491 / se sale de su fila «₡1,450,000» / fuera dl 20→458»; también cayeron: contraste-texto 1 de 6 |
| `espacio` | el rótulo «Tus números» se pega al bloque (margen de 2 px; la tinta queda a 5) | `espacio-8px` | `espacio-8px` 5 de 6; primera falla: «espacio-8px · numeros-a-la-vista·base·light·440·raiz pegado div.aj-filas «Lo que te llega al mes₡1» / «Tus números» 5px» |
| `toque` | las filas bajan a 30 px de alto | `toques-44` | `toques-44` 4 de 6; primera falla: «toques-44 · ajustes-una-vez·base·light·440·entrada door wrapv[sal] 400.0×31.0 / door wrapv[pay] 400.0×31.0 / door wrapv[hrs] 400.0×31.0 / door wrapv[ess] 400.0×31.0»; también cayeron: filas-mismo-alto 0 de 2 |
| `contraste` | los rótulos de las filas pasan a #5B6477 | `contraste-texto` | `contraste-texto` 3 de 6; primera falla: «contraste-texto · ajustes-una-vez-base-light-440-abiertos «Lo que te llega al mes» 2.22 (#5B6477 sobre #2A3040); «Día de pago» 2.22 (#5B6477 sobre #2A3040); «Horas que tr» |
| `perdido` | se esconde «Exportar pagos (CSV)» | `no-se-pierde` | `no-se-pierde` 1 de 3; primera falla: «no-se-pierde · ajustes-una-vez·base·light·440 sale sin permiso: ["Exportar pagos (CSV)"] · la lista dice que sale y no salió: [] · entra sin permiso: [] · la lista dice q» |
| `alto` | la fila «Idioma» crece 16 px | `filas-mismo-alto` | `filas-mismo-alto` 1 de 2; primera falla: «filas-mismo-alto · ajustes-una-vez·base·light·440·abiertos IdiomaEspañol›=69 formas:2» |
| `pantalla` | cada casilla del bloque mide 150 px | `una-pantalla-440x956` | `una-pantalla-440x956` 0 de 1; primera falla: «una-pantalla-440x956 · numeros-a-la-vista·base·light·440·raiz alto 1002 > 956» |
| `error` | un error en la consola cada vez que se pinta Ajustes | `consola` | `consola` 4 de 6; primera falla: «consola · ajustes-una-vez·base·light·440·entrada sabotaje» |
| `fila22` | Ajustes entra con «Preferencias» también abierto | `fila-22-entrada` | `fila-22-entrada` 0 de 1; primera falla: «fila-22-entrada · ajustes-una-vez·base·light·440·entrada num:true app:true datos:false ayuda:false»; también cayeron: no-se-pierde 2 de 3 |
| `abre` | la pantalla del grupo se cierra apenas se abre | `abre-su-pantalla` | `abre-su-pantalla` 0 de 3; primera falla: «abre-su-pantalla · numeros-a-la-vista·base·light·440·app {"abierta":false,"k":"","full":true,"titulos":[],"atras":true}»; también cayeron: no-se-pierde 2 de 3 |
| `signo` | el «›» de las filas pasa a #3A4256 (el signo se mide a 3:1 contra el fondo que más se repite en su caja) | `contraste-texto` | `contraste-texto` 1 de 6; primera falla: «contraste-texto · ajustes-una-vez-base-light-440-abiertos «›» 1.2 (#373E51 sobre #2D3241); «›» 1.22 (#363E50 sobre #2A3040); «›» 1.22 (#363E50 sobre #2A3040)» |

Tres cosas que hay que decir de estas pruebas:

- **`medir.js` cambió después de la corrida completa**, solo en el camino de los sabotajes: el sabotaje `abre` tumbaba el script (`espacio-lib: no existe #sheet.open`) en vez de dejar hablar a la regla; ahora, si la pantalla no quedó abierta, anota la falla de `abre-su-pantalla` y sigue. También se agregó el sabotaje `signo` y se cambió el de `espacio`. Las reglas y sus mínimos son los mismos de la corrida completa (5432 casos); no la repetí después de ese cambio.
- **El primer sabotaje de `espacio-8px` no hizo fallar la regla** (salió con 0: `espacio-8px 6 de 6`). Había puesto 3 px de relleno en el bloque y la frase de «Tus datos» a 2 px de su raya. `espacio-lib.js` no mide eso: mide «cosas» (con fondo o cuatro bordes) contra textos u otras cosas que no estén una dentro de otra; no mide el relleno de una caja ni las rayas de un solo borde. Lo cambié por uno que sí puede ver (el rótulo pegado al bloque) y falló. **Consecuencia: en «Cada cosa una vez» no hay ninguna cosa con fondo, así que ahí la regla no tiene qué medir** (sus 252 casos pasan vacíos); el espacio entre textos y rayas en esa propuesta es el de la v8 de hoy y no lo mide ninguna prueba.
- **El «›» y el contraste.** En la primera corrida completa `contraste-texto` dio 108 de 756: los 648 casos que fallaban eran solo el signo «›» (1,3 a 1,5), en las dos propuestas. No es el color: es la medida. El signo es un trazo de 2 px y `contraste8.py` toma su propio borde suavizado como fondo (la prueba de «Tu plata» directamente se lo salta). Lo dejé medido, como signo: 3:1 contra el color que más se repite en su caja. Con eso da 756 de 756, y el sabotaje `signo` lo hace fallar. El «›» de las tres filas de grupo en «Tus números a la vista» se pinta con CSS (`::after`) y no pasa por esta medida; lleva el mismo color (#B5C6FF).

## 7. Movimiento (`cuadros.js` → `cuadros/`, `datos/cuadros.json`)

La capa no agrega ningún movimiento. El único es el de la v8 al abrir y cerrar una pantalla: abrir dura 320 ms (transform en sheet) y volver 320 ms. Con «reducir movimiento»: 0 animaciones al abrir y 0 al volver. Cuadros cada 100 ms a 440 de día: `cuadros/a-la-vista-abrir-tus-datos-000ms.png` … `600ms.png` y `cuadros/a-la-vista-volver-tus-datos-…`.

## 8. Texto nuevo propuesto

Ninguno, en ninguna de las dos propuestas. Frases del diccionario que la capa usa: `aj_num`, `aj_app`, `set_data`, `aj_help` (los rótulos de la fila 22, ahora también como título de pantalla), `ob_back` («Atrás») y `demo_<ejemplo>` (el nombre del ejemplo, como dato de la fila).

Lo que haría falta si Wil quiere que «Tu respaldo» enseñe su estado (no está en la maqueta, el respaldo va apagado en la beta): dos palabras nuevas, «Activado» / «Apagado» (“On” / “Off”), a la derecha de la fila «Tu respaldo».

## 9. Decisiones para Wil (máximo 3)

1. **¿Cuál Ajustes?** (a) el de hoy (fila 22 tal cual), (b) «Cada cosa una vez», (c) «Tus números a la vista». **Recomiendo (c).** Cambia la fila 22: los grupos dejan de abrirse en su lugar y pasan a ser pantallas. A cambio, Ajustes entra en una pantalla a 440 × 956, el nombre queda a 1 toque de verse y 2 de cambiarse (antes 2 y 3) y ninguna función queda más lejos (33 de 33 llegan igual). Costo: para comparar dos grupos hay que entrar y salir; y a 320 × 568 se desliza 193 px contra 160 de hoy.
2. **¿Sale «Ver el recorrido otra vez» de Ajustes?** El «?» de arriba abre el mismo recorrido en 1 toque (hoy la fila queda a 3). **Recomiendo que salga**, en cualquiera de las dos propuestas (en la maqueta solo sale en «Cada cosa una vez»; en «Tus números a la vista» sigue en la pantalla «Ayuda» para que el voto 1 no dependa de este). Ojo: otro agente está armando el recorrido; si el «?» cambia, esto se revisa.
3. **¿Sale la segunda línea de «Contanos» («¿Algo no se entiende? Escribinos.»)?** Es lo único que impide que todas las filas midan igual. **Recomiendo que salga** en «Cada cosa una vez»; en «Tus números a la vista» se queda, porque la pantalla «Ayuda» tiene tres filas y espacio de sobra.

No lo pongo a voto, pero lo dejo dicho: no recomiendo sacar de Ajustes «Lo que te llega al mes», «Día de pago» ni «Lo básico al mes», aunque Tu plata los traiga (sección 2).

## 10. Mi opinión, sin adornos (skill `design:design-critique`: primera impresión, uso, jerarquía, consistencia, accesibilidad)

**«Cada cosa una vez».** Es limpieza, no diseño: al lado de la v8 de hoy casi no se nota (una fila menos, una línea menos, «Borrar todo» del mismo alto). Hace bien lo que promete y no arriesga nada, pero no contesta la queja de fondo: abierto sigue midiendo 1310 px a 440 (1379 hoy). Lo que se ve mal: «Datos de ejemplo — Tarjeta, préstamo y carro» se lee raro como «dato» y a 320 baja de renglón; «Tus datos» mezcla cuatro acciones sin «›» con una roja. Yo la tomaría solo como lista de arreglos para sumarle a la otra.

**«Tus números a la vista».** Es la mejor de las dos. Primera impresión: el ojo va a «₡1,450,000», el número del que sale todo en Homecoming (la hora de vida es eso entre las horas), con el mismo tamaño del dato grande de cada pestaña. Se entiende de un vistazo que Ajustes es «tus números» y «lo demás». Después del mensaje de Wil de las 08:29Z («simplificar, innovar, tomar riesgos») subí ese dato de 28 a 68 (encoge hasta caber): antes era un bloque de seis casillas parejas, ahora hay una idea clara. Lo que se ve mal o me deja dudas:
- Seis «›» dentro de un bloque es mucho signo; sin ellos las casillas no parecen tocables. No encontré una señal mejor sin texto nuevo.
- «Cómo te llamo» dentro de «Tus números» no es un número. El encargo lo pide ahí y gana un toque, pero el rótulo queda flojo.
- Tocar «Lo que te llega al mes» abre una hoja que repite el dato y pide otro toque en «Cambiar» (3 toques contra 2 de los demás). Viene de la app; se nota más ahora que ese dato es el que manda.
- Las pantallas «Ayuda» y «Preferencias» tienen tres filas: pantallas casi vacías. Es el precio de «hondo, no largo».
- Bajo 360 px el bloque cambia de forma (filas de un renglón): otro dibujo para los teléfonos chicos. Lo hice para que a 320 × 568 los seis datos entren sin deslizar.
- Dos «Atrás» (arriba y abajo) en pantallas tan cortas: sobra uno. Lo dejé porque así son las hermanas («Moneda», «Datos de ejemplo»).

**¿Quedó tímida?** En estructura no (cambia la fila 22 y deja Ajustes en una pantalla). En dibujo, todavía es un bloque con casillas: ordenado, no memorable. Lo más atrevido que haría, en dos líneas: **Ajustes sin «Tus números».** Cada número se cambia donde ya se ve (lo que te llega, lo básico y el día de pago en Tu plata; el ahorro en Progreso; las horas junto a «en horas de trabajo»; el nombre tocando «Hola, Wil»), como «Anotar» juntó las acciones en un botón; y Ajustes queda en una sola pantalla corta: idioma, tema y moneda como selectores a la vista, más dos puertas («Tus datos» y «Ayuda»). No cabe en una capa: toca otras áreas y pide escribir funciones nuevas.

## 11. Defectos que quedan y dudas

Defectos que quedan en la maqueta:

1. **«Tus números a la vista», bajo 360 px con montos o nombres largos:** unas filas llevan el dato a la derecha y otras lo bajan de renglón (formas mezcladas dentro del bloque). Captura: `capturas/a-la-vista-largo-320-dia.png`. Con datos normales las cinco filas son iguales.
2. **«Tus números a la vista», de 360 px en adelante con montos largos:** las parejas se apilan y el bloque pasa de cuatro renglones a seis (`capturas/a-la-vista-largo-440-dia.png`). Sigue entrando en 440 × 956 (medido), pero ya no en 390 × 844 sin deslizar.
3. **«Cada cosa una vez» a 320 px:** el dato de «Datos de ejemplo» («Tarjeta, préstamo y carro») no cabe al lado del rótulo y baja de renglón; esa fila mide más que las otras (la regla `filas-mismo-alto` solo exige 52 a las filas de un renglón).
4. **La pantalla de cada grupo es una copia:** mientras está abierta, las mismas filas siguen en Ajustes, escondidas (dos botones con el mismo `data-action` en la página). Es de la maqueta; al construirlo, cada grupo se pinta una vez.
5. **El «Atrás» de abajo** de las tres pantallas es texto que se repite tres veces más (`ob_back`); se puede quitar si Wil prefiere un solo «‹ Atrás».

Encontrado en la v8 de hoy (no es de la maqueta; para el hilo que construye):

6. **«Borrar todo y empezar de cero» mide 44 px y pesa 600**, y las demás filas 52 y 500 (`inventario.js`, columna «Alto»). La regla de `29-ajustes-grupos.css` que le da 52 px apunta a `.aj-grupo>.aj-borrar`, pero al plegar, el botón queda dentro de `.aj-cuerpo` y ya no le llega. «Cada cosa una vez» lo corrige en su CSS.
7. **«Contanos» mide 77 px** por su segunda línea (las demás, 52).
8. **«Lo básico» tiene dos hojas distintas** para el mismo número (la de Ajustes, `set:ess`, y la de Tu plata, `shEss`), y con el PRO la de Tu plata no abre.

Dudas:

- **20/26 con peso 500** para los cinco datos del bloque: en la tabla de `SISTEMA.md` el tamaño 20 va con 700. Con 700 los cinco competían con el que manda (lo probé: 20/700, 20/500 y 17/600; quedó 20/500). Si no se acepta, la salida que cumple la tabla es 17/24 600.
- **El dato de 68 en Ajustes:** `SISTEMA.md` lo reserva para «el dato que gana en cada pestaña». Ajustes no es una pestaña. Lo usé porque la regla «un dato manda por pantalla» también vale aquí; es parte del voto 1.
- **¿«Lo que te llega al mes» es el dato que manda en Ajustes?** Lo elegí porque es el primero de la lista de hoy y de él sale la hora de vida. Si Wil piensa que no manda ninguno, el bloque vuelve a seis casillas parejas.
- **Orden del bloque** (plata, tiempo, vos): cambia el orden de la fila 22 (lo que te llega, día de pago, horas, lo básico, ahorro). Va dentro del voto 1.
- **Sin revisión independiente:** el encargo no me deja lanzar otros agentes, así que esto no pasó por `revisor-entrega`; lo revisa el hilo de diseño.

## 12. No comprobado en

- **iPhone ni Safari:** nada de esto se abrió en un iPhone ni en Safari. Todo es Chromium (Playwright) con el ancho y el alto del teléfono.
- **Gesto de atrás del iPhone** en las pantallas de grupo: en Chromium, «‹ Atrás» y el «Atrás» de abajo vuelven a Ajustes (regla `atras-vuelve-a-ajustes`); el gesto de borde no se probó.
- **Lector de pantalla:** no comprobado con VoiceOver. Las filas de grupo son botones con su nombre; el rótulo «Tus números» es un `h2`.
- **Teclado en pantalla y foco con teclado físico** en el bloque: no medido (hay anillo de foco de 2 px #B5C6FF en las casillas, sin prueba).
- **La variante «estricta»** de «Cada cosa una vez»: una captura por ancho, sin pasar por `medir.js`.
- **Respaldo contra el servidor real (Netlify):** el respaldo se activó contra `servidor/boveda.mjs` en memoria, dentro del proceso de la prueba.
- **Recargar la página o cambiar de idioma con una pantalla de grupo abierta:** no medido.

## Archivos

`reac.css`, `reac.js` (la maqueta) · `h.js` (arnés: puertos 8171 y 8172) · `inventario.js`, `toques.js`, `largo.js`, `medir.js` + `medir.sh`, `falla.sh`, `armar.js`, `cuadros.js`, `ver.js` (exploración), `contraste-aj.py` · `datos/` (tablas y registros) · `capturas/` (399 capturas) · `cuadros/` (14 cuadros).

Nombres de las capturas: `antes-7114-<estado>-<ancho>-<dia|noche>.png` (y `antes-7114-mas-…`, la hoja «Más») · `v8-hoy-…` y `v8-hoy-abiertos-…` · `una-vez-…` y `una-vez-abiertos-…` · `a-la-vista-…` (la raíz) · `a-la-vista-pantalla-<preferencias|tus-datos|ayuda>-…` · `a-la-vista-dato-dia-de-pago-…` y `a-la-vista-pantalla-preferencias-tema-…` (una hoja abierta encima). Estados: base, nueva, pro, propios, en, largo, respaldo.

**Datos de ejemplo sin marcas:** el ejemplo «base» trae la deuda «Préstamo Popular»; `h.js` la renombra a «Préstamo personal» antes de cada captura. En Ajustes no sale ninguna deuda, así que no llegó a verse en ninguna.

## 13. Variante «preferencias a la vista» (`data-reac="numeros-a-la-vista" data-reac-pref="vista"`)

Pedida por el hilo de diseño (14 nov 09:38Z) sobre «Tus números a la vista». Las dos propuestas de arriba no cambian: todo lo de la variante va detrás de `[data-reac-pref="vista"]` en `reac.css` y de `PV()` en `reac.js`. Inicio: Sat Nov 14 09:39:22 UTC 2026. Fin: Sat Nov 14 10:17:58 UTC 2026. Guía: 40 minutos.

### 13.1 Qué se quita y qué se mueve (contra «Tus números a la vista»)

| Qué | Antes («Tus números a la vista») | En la variante | Cómo llega la persona |
|---|---|---|---|
| Filas «Idioma», «Tema» y «Moneda», con su dato | en la pantalla «Preferencias» | en Ajustes, debajo del bloque, con la forma que tienen hoy en la v8 (rótulo #B5C6FF 500 17/24, dato a la derecha, «›», 52 de alto) | engranaje y la fila: 2 toques (antes 3). Abre la misma hoja de hoy (`set:lang`, `set:theme`, la de moneda) |
| La pantalla «Preferencias» | una pantalla de tres filas | no existe | — |
| El rótulo «Preferencias» | fila que abría la pantalla | sale de la vista (1 vez; sigue en la página, escondido) | no hace falta: las tres filas se explican solas. Es lo único que sale; va en la lista de permitidos |
| «Tus datos» y «Ayuda» | dos filas de grupo (tinta, 600, 56 de alto) | las mismas dos puertas, con la forma de las otras filas (#B5C6FF, 500, 52 de alto): una sola lista de cinco filas | igual que antes: 2 toques a la pantalla, 3 a cada función |
| «Atrás» de abajo en las pantallas | 3 veces (una por pantalla) | 0: cada pantalla lleva un solo «‹ Atrás», el de arriba (el de la app) | «‹ Atrás», el gesto o el atrás del navegador |
| Bajo 360 px, las cinco casillas chicas del bloque | filas de un renglón con el dato a la derecha; la que no cabía lo bajaba | las cinco con el dato debajo del rótulo, siempre (12 de relleno, 4 entre rótulo y dato) | — |
| Espacios | 24 entre el bloque y las filas; 20 de relleno en el dato grande | 16 y 16 (desde 360 px), para que con el ejemplo «base» entre en 390 × 844 | — |

Texto nuevo: ninguno. Cifras nuevas: ninguna. Colores: los mismos. Movimiento: el de la v8 al abrir una pantalla (el mismo de la sección 7; no se volvió a tomar cuadros).

Elegí «el dato debajo» para menos de 360 px porque es la única forma que cabe con montos y nombres largos: a 320, «₡1,116,220,000» al lado de «Lo básico al mes» no entra en un renglón, y el nombre de 30 letras tampoco. El costo está en 13.4.

### 13.2 Pruebas (`bash medir-vista.sh` → `datos/tandas-vista/`, `datos/medir-vista.json`)

Los mismos 9 anchos × día y noche × 7 estados. Vistas: la raíz y las pantallas «Tus datos» y «Ayuda». Se compara contra la v8 de hoy.

```
== resultado
fuera-cortado              378 de 378
espacio-8px                378 de 378
toques-44                  378 de 378
preferencias-a-la-vista    126 de 126
misma-forma-bajo-360       14 de 14
consola                    378 de 378
abre-su-pantalla           252 de 252
un-solo-atras              252 de 252
atras-vuelve-a-ajustes     252 de 252
no-se-pierde               126 de 126
una-pantalla-390x844       12 de 14
una-pantalla-440x956       12 de 14
contraste-texto            378 de 378
TOTAL                      2936 de 2940
contraste, el peor texto: {"t":"Borrar todo y empezar de cero","ratio":4.86,"minimo":4.5,"texto":"#F47C7C","fondo":"#2A3249","fs":17,"caso":"numeros-a-la-vista@vista-respaldo-light-320-datos"}

-- una-pantalla-390x844: 2 fallas; las primeras:
  una-pantalla-390x844 · numeros-a-la-vista@vista·largo·light·390·raiz alto 1004 > 844
  una-pantalla-390x844 · numeros-a-la-vista@vista·largo·dark·390·raiz alto 1004 > 844

-- una-pantalla-440x956: 2 fallas; las primeras:
  una-pantalla-440x956 · numeros-a-la-vista@vista·largo·light·440·raiz alto 1015 > 956
  una-pantalla-440x956 · numeros-a-la-vista@vista·largo·dark·440·raiz alto 1015 > 956
```

- **`una-pantalla-440x956`: 12 de 14.** Lo que falla es el estado «largo», de día y de noche: mide 1015 px y se desliza 59. Con montos de diez cifras y un nombre de 30 letras las dos parejas del bloque se apilan (seis renglones en vez de cuatro) y, con las tres filas nuevas debajo, ya no cabe. Los otros seis estados entran sin deslizar. No bajé la regla: por eso `medir-vista.sh` sale con 1.
- **`una-pantalla-390x844` (regla nueva, solo de la variante): 12 de 14.** Falla el mismo estado «largo».
- Reglas nuevas de la variante: `preferencias-a-la-vista` (126 de 126: los seis datos, las tres filas con su dato y de 52 o 53 px, dos puertas del mismo alto, y ningún rótulo «Preferencias» a la vista) · `un-solo-atras` (252 de 252: en cada pantalla, ningún «Atrás» abajo y uno arriba) · `misma-forma-bajo-360` (14 de 14; a 320, las cinco casillas con el mismo ancho, la misma rejilla y el dato debajo del rótulo).
- `no-se-pierde`: 126 de 126. Lista de permitidos EXACTA de la variante (`SALEN` y `ENTRAN` en `medir.js`): sale «Preferencias» / “Preferences”, 1 vez (el rótulo del grupo). No entra nada.
- `espacio-8px` en la raíz mide el bloque contra lo que lo rodea; la lista de cinco filas no tiene ninguna cosa con fondo, así que ahí la regla no tiene qué medir (lo mismo que se dijo en la sección 6).

### 13.3 Sabotajes (`bash falla-vista.sh` → `datos/falla-atras.log`, `datos/falla-vista-<sabotaje>.log`; de día, ejemplo «base»)

`atras-vuelve-a-ajustes` era la única regla que no se había visto fallar. Su sabotaje va primero, en la propuesta sin variante y en la variante.

| Sabotaje | Qué rompe | Regla que tiene que fallar | Qué imprimió |
|---|---|---|---|
| `atras` (sin variante, 440) | «‹ Atrás» de una pantalla de grupo te saca de Ajustes | `atras-vuelve-a-ajustes` | `atras-vuelve-a-ajustes` 0 de 3; primera falla: «atras-vuelve-a-ajustes · numeros-a-la-vista·base·light·440·app {"hoja":false,"aj":false,"datos":0}» |
| `atras` (variante, 440) | lo mismo, en la variante | `atras-vuelve-a-ajustes` | `atras-vuelve-a-ajustes` 0 de 2; primera falla: «atras-vuelve-a-ajustes · numeros-a-la-vista@vista·base·light·440·datos {"hoja":false,"aj":false,"datos":0}» |
| `pref` (variante, 440) | la fila «Tema» deja de enseñar su dato | `preferencias-a-la-vista` | `preferencias-a-la-vista` 1 de 1; también cayeron: no-se-pierde 0 de 1 |
| `prefalto` (variante, 440) | la fila «Tema» crece 18 px | `preferencias-a-la-vista` | `preferencias-a-la-vista` 0 de 1; primera falla: «preferencias-a-la-vista · numeros-a-la-vista@vista·base·light·440·raiz {"pref":[{"k":"lang","val":"Español","a":53,"ve":true,"lineas":2},{"k":"theme","val":"Claro","a":71,"ve":true,"lineas":» |
| `dosatras` (variante, 440) | vuelve el «Atrás» de abajo de las pantallas | `un-solo-atras` | `un-solo-atras` 0 de 2; primera falla: «un-solo-atras · numeros-a-la-vista@vista·base·light·440·datos {"abajo":2,"arriba":1}»; también cayeron: no-se-pierde 0 de 1 |
| `perdido` (variante, 440) | se esconde «Exportar pagos (CSV)» | `no-se-pierde` | `no-se-pierde` 0 de 1; primera falla: «no-se-pierde · numeros-a-la-vista@vista·base·light·440 sale sin permiso: ["Exportar pagos (CSV)"] · la lista dice que sale y no salió: [] · entra sin permiso: [] · la lista dice que entra y » |
| `forma` (variante, 320) | la casilla de las horas vuelve a llevar el dato a la derecha | `misma-forma-bajo-360` | `misma-forma-bajo-360` 0 de 1; primera falla: «misma-forma-bajo-360 · numeros-a-la-vista@vista·base·light·320·raiz [["ess",true,true,256,"\"dl chev\" \"val chev\""],["fund",true,true,256,"\"dl chev\" \"val chev\""],["hrs",false,false,256» |
| `pantalla` (variante, 390) | cada casilla del bloque mide 150 px | `una-pantalla-390x844` | `una-pantalla-390x844` 0 de 1; primera falla: «una-pantalla-390x844 · numeros-a-la-vista@vista·base·light·390·raiz alto 1088 > 844» |

**El sabotaje `pref` no hizo fallar su regla.** Escondí el dato de «Tema» y `preferencias-a-la-vista` pasó (1 de 1): la regla lee el texto del dato aunque no se vea. Lo atrapó `no-se-pierde` («sale sin permiso: Claro»), así que un dato escondido no pasa la prueba completa, pero esa parte de la regla nueva no mide nada por sí sola. No cambié la regla después de la corrida completa (habría que repetir los 2940 casos); le hice otro sabotaje que sí puede ver (`prefalto`, el alto de la fila). Queda anotado como hueco de la regla.

`toques-vista.js` con `FALLA=1` (la fila «Moneda» deja de recibir toques): Funciones que abren lo mismo que en la v8 de hoy (440 y 320, más «Tu respaldo» a 440): variante 31 de 33. Fallas: 4. Primera: «440 cur variante: abre otra cosa {"tipo":"NO SE PUDO TOCAR","k":"#view .aj-grupo[data-g=\"app\"] [data-action=cur-sheet]"} ≠ {"tipo":"hoja","k":"cur","titulo":"Moneda","campos":""}».

### 13.4 Largo (`VERS=numeros-a-la-vista@vista SUF=-vista node largo.js` → `datos/largo-vista.md`, `datos/largo-vista.json`; las otras columnas son de `datos/largo.json`)

Alto de la página · lo que se desliza.

| Estado | 440 × 956: v8 de hoy (al entrar) | 440: «Tus números a la vista» | 440: variante | 320 × 568: v8 de hoy (al entrar) | 320: «Tus números a la vista» | 320: variante |
|---|---|---|---|---|---|---|
| base | 956 · 0 | 956 · 0 | **956 · 0** | 728 · 160 | 761 · 193 | **937 · 369** |
| nueva | 956 · 0 | 956 · 0 | **956 · 0** | 728 · 160 | 761 · 193 | **937 · 369** |
| pro | 956 · 0 | 956 · 0 | **956 · 0** | 728 · 160 | 761 · 193 | **937 · 369** |
| propios | 956 · 0 | 956 · 0 | **956 · 0** | 728 · 160 | 761 · 193 | **937 · 369** |
| en | 956 · 0 | 956 · 0 | **956 · 0** | 704 · 136 | 761 · 193 | **937 · 369** |
| largo | 956 · 0 | 956 · 0 | **1015 · 59** | 752 · 184 | 831 · 263 | **963 · 395** |
| respaldo | 956 · 0 | 956 · 0 | **956 · 0** | 728 · 160 | 761 · 193 | **937 · 369** |

- **A 440 × 956:** con el ejemplo «base» mide 956 y no se desliza. Con datos largos se desliza 59 px.
- **A 320 × 568:** con el ejemplo «base» mide 937 y se desliza 369 px («Tus números a la vista» deslizaba 193, y la v8 de hoy, al entrar, 160). Con datos largos, 395 px. Es el costo de dos cosas que se pidieron: tres filas más en la pantalla y las cinco casillas con el dato debajo. A 320 el bloque ya no termina dentro de la primera pantalla.
- Pantallas: «Tus datos» 956 a 440 (desliza 0) y 568 a 320 (desliza 0) · «Ayuda» 956 a 440 (desliza 0) y 568 a 320 (desliza 0).
- Tamaño del dato grande (px): base 440: 58 · largo 440: 60 · base 320: 36 · largo 320: 36.

### 13.5 Toques (`toques-vista.js` → `datos/toques-vista.md`, `datos/toques-vista.json`)

Clics reales desde Hoy, a 440 × 956 y 320 × 568, misma huella que la v8 de hoy. La columna «Tus números a la vista» sale de `datos/toques.json`.

| Función | Qué abre | v8 de hoy | «Tus números a la vista» | Variante | ¿La variante abre lo mismo que la v8? (440 · 320) |
|---|---|---|---|---|---|
| Lo que te llega al mes | hoja `set:sal` | 2 | 2 | 2 | sí · sí |
| Día de pago | hoja `set:pay` | 2 | 2 | 2 | sí · sí |
| Horas que trabajás a la semana | hoja `set:hrs` | 2 | 2 | 2 | sí · sí |
| Lo básico al mes | hoja `set:ess` | 2 | 2 | 2 | sí · sí |
| Ahorro al mes | hoja `set:fund` | 2 | 2 | 2 | sí · sí |
| Cómo te llamo | hoja `set:name` | 3 | 2 | 2 | sí · sí |
| Idioma | hoja `set:lang` | 3 | 3 | 2 | sí · sí |
| Tema | hoja `set:theme` | 3 | 3 | 2 | sí · sí |
| Moneda | hoja `cur` | 3 | 3 | 2 | sí · sí |
| Descargar respaldo | baja `homecoming-respaldo-2026-11-11.json` | 3 | 3 | 3 | sí · sí |
| Exportar pagos (CSV) | baja `homecoming-pagos.csv` | 3 | 3 | 3 | sí · sí |
| Restaurar un respaldo | selector de archivos | 3 | 3 | 3 | sí · sí |
| Borrar todo y empezar de cero | pregunta «¿Borrar todo? Tus datos se b…» | 3 | 3 | 3 | sí · sí |
| Ver el recorrido otra vez | recorrido today:0 | 3 | 3 | 3 | sí · sí |
| Datos de ejemplo | pantalla `more` | 3 | 3 | 3 | sí · sí |
| Contanos | hoja `fb` | 3 | 3 | 3 | sí · sí |
| Tu respaldo (solo con el respaldo encendido) | hoja `sync` | 3 | 3 | 3 | sí |

| Dato | VER: v8 de hoy | VER: a la vista | VER: variante | CAMBIAR: v8 de hoy | CAMBIAR: a la vista | CAMBIAR: variante | A 320 × 568, ¿se ve sin deslizar? (v8 · variante) |
|---|---|---|---|---|---|---|---|
| Lo que te llega al mes (₡1,450,000) | 1 | 1 | 1 | 3 | 3 | 3 | sí · sí |
| Día de pago (24) | 1 | 1 | 1 | 2 | 2 | 2 | sí · sí |
| Horas que trabajás a la semana (40) | 1 | 1 | 1 | 2 | 2 | 2 | sí · sí |
| Lo básico al mes (₡800,000) | 1 | 1 | 1 | 2 | 2 | 2 | sí · sí |
| Ahorro al mes (₡60,000) | 1 | 1 | 1 | 2 | 2 | 2 | sí · sí |
| Cómo te llamo (Wil) | 2 | 1 | 1 | 3 | 2 | 2 | no · no |
| Idioma (Español) | 2 | 2 | 1 | 3 | 3 | 2 | no · no |
| Tema (Claro) | 2 | 2 | 1 | 3 | 3 | 2 | no · no |
| Moneda (₡) | 2 | 2 | 1 | 3 | 3 | 2 | no · no |

Funciones que abren lo mismo que en la v8 de hoy (440 y 320, más «Tu respaldo» a 440): variante 33 de 33. Fallas: 0.

**Cambiar y volver** con la variante (`VERS=numeros-a-la-vista@vista SUF=-vista node guardar.js`; día de pago, nombre, moneda, tema, idioma y el atrás del navegador, a 440 y 320): 22 de 22.

### 13.6 Capturas (`armar-vista.js` → `capturas/vista-pref-…`, `datos/capturas-vista.json`; errores de consola: 0)

- `capturas/vista-pref-base-440-dia.png` (alto 956, pantalla 956)
- `capturas/vista-pref-pantalla-tus-datos-base-440-dia.png` (alto 956, pantalla 956)
- `capturas/vista-pref-pantalla-ayuda-base-440-dia.png` (alto 956, pantalla 956)
- `capturas/vista-pref-largo-440-dia.png` (alto 1015, pantalla 956)
- `capturas/vista-pref-base-440-noche.png` (alto 956, pantalla 956)
- `capturas/vista-pref-pantalla-tus-datos-base-440-noche.png` (alto 956, pantalla 956)
- `capturas/vista-pref-pantalla-ayuda-base-440-noche.png` (alto 956, pantalla 956)
- `capturas/vista-pref-largo-440-noche.png` (alto 1015, pantalla 956)
- `capturas/vista-pref-base-390-dia.png` (alto 844, pantalla 844)
- `capturas/vista-pref-pantalla-tus-datos-base-390-dia.png` (alto 844, pantalla 844)
- `capturas/vista-pref-pantalla-ayuda-base-390-dia.png` (alto 844, pantalla 844)
- `capturas/vista-pref-largo-390-dia.png` (alto 1004, pantalla 844)
- `capturas/vista-pref-base-320-dia.png` (alto 937, pantalla 568)
- `capturas/vista-pref-pantalla-tus-datos-base-320-dia.png` (alto 568, pantalla 568)
- `capturas/vista-pref-pantalla-ayuda-base-320-dia.png` (alto 568, pantalla 568)
- `capturas/vista-pref-largo-320-dia.png` (alto 963, pantalla 568)

### 13.7 Las dos propuestas ya medidas, otra vez

`reac.css`, `reac.js`, `h.js` y `medir.js` cambiaron para la variante (solo se agregó). Para comprobar que las dos propuestas siguen igual, se repitieron sus tandas de 440 y de 320 y el resumen: a 440: 0 fallas · a 320: 0 fallas; resumen de las 9 tandas otra vez: 5432 de 5432. Las otras siete tandas del resumen son las de la corrida de las 08:35Z (no se repitieron).

### 13.8 Opinión, defectos y lo no probado

- **Se ve mejor que «Tus números a la vista».** Una pantalla casi vacía menos, tres datos más a la vista y un toque menos para idioma, tema y moneda. La pantalla queda en dos cosas: el bloque y una lista.
- **Defecto: a 320 se desliza el doble.** Ver 13.4. Si pesa, hay una salida sin texto nuevo: que bajo 360 px las cinco casillas vayan todas en un renglón cuando todas caben y todas con el dato debajo cuando alguna no cabe (misma forma dentro de cada pantalla, pero la forma cambia según los datos). No está hecha ni medida.
- **Defecto: con datos largos no entra en 440 × 956** (13.2). Con el ejemplo «base» y los otros cinco estados, sí.
- **Duda: las dos puertas se parecen a las tres filas.** «Tus datos» y «Ayuda» llevan ahora la misma letra y el mismo color que «Idioma», «Tema» y «Moneda»; lo único que las distingue es que no traen dato. Así la lista es pareja (lo que pide «orden»), pero «Tus datos» ya no se lee como título de grupo. Si Wil prefiere que se distingan, vuelven a tinta y 600 con una línea de CSS.
- **Duda: sale el rótulo «Preferencias».** Si Wil lo quiere, cabe como rótulo chico encima de las tres filas (como «Tus números»); no está hecho ni medido.
- **No probado:** iPhone, Safari, VoiceOver, el gesto de atrás del iPhone, el foco con teclado, la variante con el respaldo contra un servidor real, y recargar con una pantalla abierta. Los cuadros del movimiento no se volvieron a tomar con la variante. Sin revisión independiente.

Archivos nuevos: `armar-vista.js`, `toques-vista.js`, `medir-vista.sh`, `falla-vista.sh`. Cambiados (solo se agregó): `reac.css`, `reac.js`, `h.js` (`numeros-a-la-vista@vista`), `medir.js` (`PROPS=numeros-a-la-vista@vista`, reglas y sabotajes nuevos), `largo.js` (`VERS`, `SUF`), `guardar.js` (`VERS`, `SUF`), `falla.sh`.
