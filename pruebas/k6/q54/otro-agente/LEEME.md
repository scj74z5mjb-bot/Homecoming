# k123-otro.cjs · prueba de otro agente para K123 (spec 6v8.54, «El saldo baja dos veces»)

La escribí desde el texto del spec: 6v8.54 (puntos 1 a 9) y lo que cita (6v8.19, la fila 22 de las hojas con campos, 6l U2 regla 3, 6bu.18, 6bz «pagado el {N}», 6l S pago a medias, `okShared` y `okFile`). No vi el código del arreglo. Para leer la base usé, del commit 2d0bcecf: `app/index.html` (sin la línea del arte), `docs/HOMECOMING-v7-SPEC.md` y `pruebas/galeria-v8/datos/`; además `pruebas/k6/q54/` (la referencia `ref_q54.py`) y la tabla de medidas de Revisión, que no está en el repo.

**BASE** es la app sin K123: `app/index.html` del commit 2d0bcecf, md5 `7a8fb3ba`. Las dos salidas la usan, como APP y como BASE.

Esta es la versión 3.1 (`k123-otro.cjs` md5 `4cee51db`): la tercera, con los arreglos de la revisión 3. La primera versión tuvo 11 hallazgos de Revisión, la segunda 9 y la tercera 10, H1 a H10 (ninguna revisión está en el repo). Abajo dice qué cambió en cada vuelta.

## Qué cambió con la revisión 3 (versión 3.1)

La revisión 3 recontó todo y las cifras cuadraban con los archivos. Pidió arreglar H1 a H5 y H10 antes de guardar. La prueba nueva es `k123-otro.cjs` md5 `4cee51db`; la hoja de mentira no cambió (`fdc86e49`). **Solo volví a correr lo que tocan los arreglos:** los casos 9 y 12 y la prueba de JUNTAR, una cosa a la vez, porque la máquina tenía una galería entera corriendo. Las salidas enteras (`salida-base.txt`, `salida-falso.txt`), las dos formas y los 41 mutantes siguen siendo de la versión 3 (`951f2f3a`). En los casos 1 a 8, 10 y 11 el código no cambió, salvo la cabecera, las rutas y el registro de toques (H1, H3), pero no los volví a correr con la 3.1: **no comprobado con la 3.1**.

1. **H1. Lo que no se puede medir ya no da OK.** Cada toque anota ahora si cayó en lo que la prueba marcó como «Guardar» (`data-k123p-blanco`), el texto del botón que lo recibe, y si cayó en una casilla: la casilla misma, su `label`, o una fila con `data-action` o un botón con una sola casilla adentro y sin el título. En el caso 9, las dos comprobaciones de cada doble toque solo dicen algo si el 2.º toque cayó en «Guardar». En 12c, «el 2.º toque no marcó nada» solo dice algo si cayó en una casilla. Si no cayó ahí, lo que daría OK sale como `INFO  [N] no medible: …`, con lo leído, y no cuenta en ningún total; el resumen dice cuántas hubo (`no medibles (INFO, no cuentan): N`). **Lo que da mal sale FALLA igual**, caiga donde caiga el toque, y sin la hoja falla como siempre.
   - Caso 9 con la hoja de mentira: de 24 comprobaciones quedan 6 que cuentan, 6 de 6, y 18 no medibles. Cuentan «un toque» (con y sin reducir movimiento) y las dos de dblclick sin reducir movimiento. En las otras 9 maneras el 2.º toque cayó en «Anotar» de Deudas (las 5 con reducir movimiento y `toque2-100` sin reducir), en una fila, en `#sheet` o en `q54_lead`.
   - Mutante 17 (el 2.º toque guarda otra vez): 4 de 6. Fallan las 2 de dblclick sin reducir movimiento: 4 pagos antes en vez de 2, y el 2.º toque cayó en «Guardar». Las 18 que en la versión 3 daban OK ahora son no medibles.
   - 12c con la hoja de mentira: las 4 «el 2.º toque no marcó nada» son no medibles. El 2.º toque cayó en `q54_lead` (las 3 con reducir movimiento) y en `#shade` (sin reducir). **Esa comprobación nunca se midió como OK de verdad.**
   - Mutante 7 en el caso 12 (las casillas empiezan marcadas; corrida nueva): 16 de 22. Las 3 «el 2.º toque no marcó nada» con reducir movimiento salen FALLA, porque la fila está marcada, aunque el 2.º toque no cayó en una casilla. Sus 3 guardas «sin ningún pago» también fallan. Sin reducir movimiento, la sombra cerró la hoja sin pagos: no medible. Esto muestra que «no medible» solo reemplaza un OK, nunca una FALLA.
2. **H2. JUNTAR revisa cada parte.** Cada «=== caso k ===» tiene que tener su «(caso k: N s)». Al final de la parte tiene que estar su línea «X de Y» y su lista «Fallan:», iguales a las que salen de contar sus líneas OK, FALLA e INFO «no medible». La parte tiene que haber corrido los casos de su `SOLO`. Ninguna parte puede repetirse (mismo `SOLO`, mutante y forma) y ningún caso puede estar en dos partes. Dice qué casos faltan contra los 12 (el 2 son 2a y 2b). Las partes tienen que ser de la misma app, BASE, prueba, referencia, hoja de mentira, mutante, forma y sabotaje. Cualquiera de esas cosas es `FALLA JUNTAR: …` y sale con 1. Lo probé con `tmp/juntar-prueba.sh` (salida en `salidas/v3.1/juntar-prueba.txt`):
   - la base entera: 0 problemas;
   - la parte del caso 12 sin su última línea (la última de «Fallan:»): 1 problema, «la lista final no cuadra»;
   - `rol` sin su última línea, que es la «X de Y»: «no tiene su línea final»;
   - la parte `SOLO=1,3,4,5,6` cortada a la mitad: 4 problemas, entre ellos «el caso 4 empezó y no terminó»;
   - la parte del caso 12 dos veces: «parte repetida»;
   - sin la parte de los casos 10 y 11: «faltan los casos 10, 11»;
   - una parte de la hoja de mentira entre las de la base: «cambian init» y dos casos en dos partes;
   - **la versión 3 (`951f2f3a`) con la misma parte cortada: 0 quejas**, con las mismas cuentas que la entera. Así se veía el hueco.
3. **H3. Sin rutas de esta máquina.** La 1.ª y la 2.ª línea dicen el md5 y el nombre del archivo, o su ruta relativa al repo si está adentro (lo decide si existen `docs/HOMECOMING-v7-SPEC.md` y `pruebas/` cuatro carpetas arriba). Todo lo que la prueba imprime pasa por `limpia()`, que cambia cada carpeta conocida por un nombre corto (`<APP>`, `<BASE>`, `<prueba>`, `<REF>`, `<MESES>`, `<GALERIA>`, `<INIT>`, `<TMP>`, `<HOME>`). Los casos 4 y 7 ya no imprimen un pedazo de la dirección, sino el nombre del archivo. Las salidas viejas las copié sin la ruta con `tmp/limpiar.py`: cambia la ruta de la app, entera o cortada, por `index.html`, y nada más. Después volví a juntar `salida-base.txt` y `salida-falso.txt` con la 3.1: 0 problemas de JUNTAR y las mismas cuentas. Ningún archivo que va al repo tiene la ruta del scratchpad (lo busqué).
4. **H4. Las salidas que cita este LEEME van al repo, en `salidas/`.**
   - `salidas/mutantes/`: los 41 `mut3-N.txt` (versión 3) y `mut2v-41.txt`. **`mut2v-41.txt` corrió con la versión 2 de la prueba** (`k123-otro-v2.cjs`, md5 `0c0bac71`, con la hoja de mentira de la versión 3); su salida no lo dice.
   - `salidas/formas/`: `rol.txt` y `dialogo.txt` (versión 3).
   - `salidas/v3.1/`: las corridas de esta vuelta.
   - No van: `tmp/s3-b12.txt`, la recarga que falló. Corrió con un borrador de la versión 3 (md5 `17bf500c`) que no guardé, así que no se puede repetir igual; lo más cerca es correr `SOLO=12` con la base varias veces. Tampoco `tmp/s3-rol.txt`, `tmp/s3-dlg.txt` y `tmp/s3-f12.txt`, corridas de la versión 3 con una hoja de mentira anterior (`de73f27b`), ni las sondas `tmp/sonda-0.txt` y `tmp/sonda-1500.txt`. Las sondas se repiten desde `prueba/` con las variables de `tmp/corre.sh` y `N=18 ESPERA=0 node tmp/sonda-recarga.cjs` (o `ESPERA=1500`). La sonda es una copia de la prueba que solo hace el camino de 12a N veces, y tampoco va al repo.
5. **H5. Si el arnés pierde el `localStorage` al recargar, es caso cortado.** En 12a y 12b, si al abrir la página recargada no estaba la marca `k123p.marca`, se perdió el `localStorage` entero antes de que corriera la app de esa página. Eso cuenta como `[12 · error] … caso cortado`. La guarda y las K123 de ese camino salen como `INFO … no medido` y no cuentan: ni FALLA de la guarda ni «el camino se cortó». Para verlo fallar agregué `SAB=recarga`, que borra el `localStorage` justo antes de recargar. Con la base (`salidas/v3.1/sab-recarga-12.txt`) da 10 de 20 · casos cortados 2, y 12c queda igual. Sin `SAB`, la base da 12 de 23 como en la versión 3. **Ojo:** una app que borrara el `localStorage` al salir de la página también caería aquí. La línea INFO de recargar dice qué había antes y al abrir.
6. **H10.** «Cómo se corre» dice dónde guarda Chromium su perfil y qué `TMPDIR` usé. La 2.ª línea de cada corrida trae ahora el md5 de `ref_q54.py` (`514a593c`) y el de `mesesref.py` (`2f432c01`). JUNTAR exige que todas las partes tengan el mismo de `ref_q54.py`. Las partes de la versión 3 no lo traen, y ahí la comparación es entre vacíos.
7. **H8, sin arreglo.** En 1a y 1c la referencia recibe la deuda como la guardó la app (`S.debts` después de Guardar), no como se escribió en el paso 1. Lo dejé así. En 1a, un control mide que el paso 1 guardó saldo, mínimo, día y tasa como se escribieron, pero mide el borrador de Armá tu plan, no lo guardado después. Si el arreglo cambiara el mínimo, la tasa o el día al guardar, la referencia lo seguiría y 1a no lo vería. El saldo sí se mide aparte. En 1c no hay ese control.
8. **H9, sin arreglo: los reintentos.** Están en «Cómo se corre».

En las corridas de la 3.1 las 8 recargas de verdad volvieron a su paso, sin contar las 2 del sabotaje. En una de las del sabotaje, el contador de documentos volvió a decir `doc: 1` (ver revisión 2, punto 2).

## Qué cambió con la revisión 2

1. **12c ya puede fallar.** `__k123pVigilar` ya no mira `document.body.textContent`, que en esta app trae el diccionario I18N (es un `<script>` dentro de `<body>`). Ahora busca un elemento cuyo texto es justo el título, fuera de `<script>`, `<style>`, `<template>` y `<noscript>` (como BUSCAR), y anota dos cosas: si llegó a la página (`enPagina`) y si se vio (`vio`: `checkVisibility` con opacidad y visibilidad, y una caja de más de 0 px dentro de la pantalla). Mira en cada cambio de la página y en cada vuelta de `requestAnimationFrame`, por 15 s. La 2.ª comprobación ya no pasa con la hoja cerrada sin más: con la hoja abierta pide su fila sin marcar; cerrada, 0 pagos; y en los dos casos, que la hoja haya salido. La hoja de mentira ahora mete `q54_t` y `q54_lead` en I18N con un `<script>` dentro de `<body>` y los dibuja con `t()`, como un arreglo de verdad. La prueba de que la trampa existía y ya no engaña: con el mutante 41 (la hoja no sale nunca; el título queda solo en el diccionario), la versión 2 de la prueba da las 8 K123 de 12c como OK (`salidas/mutantes/mut2v-41.txt`); la versión 3 las da las 8 como FALLA (`salidas/mutantes/mut3-41.txt`). Sin reducir movimiento cambié lo que se exige (ver «Hueco del spec para Wil»).
2. **Sin reintento en 12a y 12b.** El primer intento es el que cuenta: si recargar no deja Armá tu plan en su paso, es FALLA (tipo guarda: la base lo hace; desde la 3.1, si al abrir faltaba la marca, es caso cortado: H5) y el camino se corta ahí mismo, sin esperar 30 s a un botón que no está. Las K123 de ese caso salen «no salió la hoja · el camino se cortó: …». La pista de Revisión la seguí así:
   - El estado ahora llega con un id (`?k123p=…&k123pId=…`) y el guion de inicio siembra una sola vez por id (la guarda va en `sessionStorage`). Aunque la dirección quedara con `?k123p=`, recargar ya no puede volver a sembrar.
   - `recargar()` deja la clave `k123p.marca` en `localStorage` antes de recargar. Al abrir, el guion de inicio anota, antes de sembrar nada: qué documento es (un contador en `sessionStorage`), cómo llegó (`pageshow`), cuántas claves había, si estaban el estado, la marca y el borrador (`KEY + '.wiz'`), qué dirección traía y si sembró. Todo sale en una línea `INFO  recargar en el paso N: …` en cada recarga.
   - Lo que vi: con un borrador de la versión 3 (md5 `17bf500c`, todavía sin el contador de documentos), en la primera corrida del caso 12 en la base (`tmp/s3-b12.txt`, no va al repo) 12a falló. La dirección al abrir no traía `?k123p=` y el guion no sembró, así que no fue la siembra. Pero el documento nuevo abrió **sin la marca y sin el borrador**, antes de que corriera nada de la app. La app no borra `k123p.marca` (no tiene `localStorage.clear()`; lo busqué). Con una sonda que hace solo ese camino (`tmp/sonda-recarga.cjs`, no va al repo) no lo pude repetir: 0 de 18 recargando enseguida y 0 de 18 esperando 1,5 s. No sé la causa. Lo más probable, sin probar: Chromium sin pantalla, con páginas `file://` y la máquina cargada, le da al documento recargado una vista vieja de `localStorage`. Si es eso, es del arnés y no de la app; pero no lo puedo afirmar. Por eso en la versión 3 contaba como FALLA; desde la 3.1 cuenta como caso cortado del arnés (H5). La línea INFO trae todo para decidir. **En las corridas finales no falló ninguna recarga: 16 de 16 volvieron a su paso** (las partes de `salida-base.txt` y `salida-falso.txt`, `salidas/formas/` y `salidas/mutantes/`: 2 en la base y 14 con la hoja de mentira). Con las 4 de `tmp/s3-rol.txt` y `tmp/s3-dlg.txt` y las 36 de la sonda (no van al repo), son 56 recargas con el contador de documentos y 0 fallas. Lo único raro: en 4 de esas 56 (la parte `SOLO=10,11,12` de `salida-falso.txt`, `salidas/mutantes/mut3-40.txt` y las dos sondas), antes de recargar el contador dice `doc: 1` y no `2`. O sea, el documento que abrió con el estado no vio el `sessionStorage` que dejó el primero. En esas 4 la recarga sí volvió y no se sembró otra vez. Eso cuadra con la idea del navegador, pero no la prueba.
3. **La primera línea de las salidas juntadas.** Antes la escribía `tmp/juntar.sh`. Ahora la escribe la prueba en el modo `JUNTAR`: la arma con las primeras líneas de las partes y falla si las partes no son de la misma app, la misma BASE, la misma prueba, la misma hoja de mentira, el mismo mutante y la misma forma. La 2.ª línea de cada corrida dice además el md5 de `k123-otro.cjs` y el de `INIT`. `tmp/juntar.sh` ya solo pega las partes debajo. En la versión 3 las rutas del scratchpad seguían en las salidas; desde la 3.1 ya no (H3).
4. **Otras formas de la hoja de mentira.** `FORMA=rol` (filas `div role="checkbox"` con `aria-checked`, en `#sheet`) y `FORMA=dialogo` (un `<dialog>` propio con `showModal()`, fuera de `#sheet`, con `input` casillas; tocar afuera, Escape y atrás valen «ninguna»). Corrí las dos con los casos 1, 4, 10 y 12. La primera corrida con `dialogo` falló 14 del caso 10 (`tmp/s3-dlg.txt`, no va al repo): fuera de `#sheet` la app le da 51.8 px a «Guardar», no 56. Eso es la fila 22 bien medida, y la hoja de mentira estaba mal; le puse 56 px y pasó. Resultados en «Resultados».
5. **Las 8 del caso 7 nunca se vieron pasar.** 7a (las 4 de `N[1]` a `N[4]`: «Logro nuevo», `S.earned`, `achievements()` y recargar), 7b «con Tarjeta A marcada», y 7c (sin logros al abrir, sin «Logro nuevo» y Deshacer). Fallan en la base, que es lo esperado, y fallan con la hoja de mentira, que no hace esa parte del punto 5 a propósito. Ningún OK de esas 8 se vio nunca. **Si fallan con un arreglo, puede ser la prueba**: hay que leer lo leído antes de culpar al arreglo.
6. **Todo con la versión final.** La base, la hoja de mentira, las dos formas y los 41 mutantes corrieron otra vez con la misma prueba (`k123-otro.cjs` md5 `951f2f3a`) y la misma hoja de mentira (md5 `fdc86e49`). La tabla de mutantes lo dice en su columna. Las corridas viejas quedan en `tmp/` (`mut-N.txt`, `fin-*.txt`), no van al repo y no cuentan. En la 3.1 volví a correr solo los casos 9 y 12 (arriba).
7. **El doble toque sin reducir movimiento** es un hueco del spec y tiene su sección, para Wil.
8. **Rutas.** El LEEME, `k123-otro.cjs` y `ref_puente.py` ya no nombran carpetas que no están en el repo (`base/…`, `ref/`, `medidas/`, `REVISION-1.md`): dicen la ruta del repo o «no está en el repo». BASE está dicho arriba.
9. **`ref_puente.py`** ya no dice «No calcula nada propio». Dice lo que calcula: en `mes1` suma lo pagado este mes y decide `pagada` (la regla es mía). **Caso 5, «No la sé»:** un control nuevo pide que el paso 1 haya guardado `d.apr = 36.48` y `aprUnknown: true`, no solo el rótulo.

**Además, por la unión (6v8.81).** Desde 6v8.81 (capa `v8/js/99e-paso1-fila.js`), un toque real en «No la sé» abre una hoja con «Entendido» (`data-action=close`) que tapa «Agregar» del paso 1. Con eso el caso 5 se cortaba en la unión. Ahora `anotarDeuda`, después de marcar `#wUnk`, espera hasta 1 s; si sale `#sheet.open`, toca `#sheet.open [data-action=close]` y espera a que se cierre. En la base esa hoja no existe y no se toca nada. El arreglo viene de 6v8.81; no cambié nada más por eso. «¿Dónde la encuentro?» también abre una hoja ahora, pero ningún caso la toca.

## Qué cambió con la revisión 1

1. **Mutantes.** La hoja de mentira (`falso-k123.js`) trae errores metidos a propósito, uno por número (`MUTANTE=N`; ahora son 41). Cada uno hace fallar la comprobación que busca (tabla en «Los mutantes»).
2. **Punto 4.** El caso 11 compara, después de marcar, el saldo de inicio del mes, «Terminás» (contra `mesesref.py`), lo que pide cada deuda en «El camino a casa» y las filas de «Cuánto va a cada deuda este mes» con la referencia y con lo que dibuja BASE con los mismos datos.
3. **Caminos del punto 1.** El caso 12: recargar en el paso 1 de un plan nuevo, recargar en el paso 5 de «Revisar mi plan», y el doble toque en «Empezar mi plan». El caso 1 exige que Armá tu plan siga abierto cuando sale la hoja.
4. **Caso 10.** Mide la fila 22: «Guardar» de 56 px (± 1), con el albaricoque de «Anotar el pago» de «Ya pagué», un solo botón albaricoque y sin dibujo.
5. **Caso 8.** El veredicto tiene tres valores: «acepta», «rechaza» (la función da falso o el pago `pa` ya no está) y «otro» (el pago se queda sin la marca o con otra: falla). V9 a V13 son nuevos.
6. **Robustez.** Esperas por condición (`quieto`) en vez de esperas fijas; la ventana de «no hay hoja» es de 3500 ms. Cada reintento imprime `INFO (otra vez)`.
7. **Rutas.** Todo sale de variables; `BASE=` es obligatorio; la referencia se corre con `python3 -I -B`.
8. **Cuentas.** Cuatro tipos (abajo); lo que no toca la app (ref) se cuenta aparte.
9. **Contradicciones.** Quedan los huecos y ambigüedades de su sección.
10. **Lo que no se comprobó** está en su lista.
11. **Detalles.** `RAPIDO` corre 20 de las 56; las salidas no usan la raya larga; el comentario de restaurar dice `setInputFiles`; 7b abre `shPay` por código.

## Cómo se corre

Desde la carpeta de la prueba (en el repo, `pruebas/k6/q54/otro-agente/`):

```
NODE_PATH=$(npm root -g) CHROME=/ruta/al/chrome BASE=/ruta/a/la/app/sin/K123 node k123-otro.cjs
```

- `APP=`: la app que se prueba, su `index.html` o su carpeta. Por defecto, `../../../../app/index.html` (la app del repo).
- `BASE=`: **obligatorio.** La app sin K123, para comparar «como hoy». Sin ella la prueba sale con 2 y lo dice.
- `GALERIA=`: la carpeta `galeria-v8` (con `datos/` adentro). Por defecto, `../../../galeria-v8`.
- `REF=`: la carpeta de `ref_q54.py`. Por defecto, `..`.
- `MESES=`: la carpeta de `mesesref.py` y `fechaquieta_ref.py`. Por defecto, `../../..` (`pruebas/`).
- `SOLO=1,4`: corre esos casos (1 a 12). `2a` y `2b` corren cada mitad de la rejilla del caso 2.
- `RAPIDO=1`: la rejilla del caso 2 con 20 de las 56 combinaciones.
- `INIT=falso-k123.js`: mete ese script en cada página de APP, nunca en BASE. Es la hoja de mentira, para probar la prueba.
- `MUTANTE=N`: solo con `INIT`. Pone `window.__falsoMut = N` antes del script.
- `FORMA=rol` o `FORMA=dialogo`: solo con `INIT`. La forma de la hoja de mentira (revisión 2, punto 4).
- `SAB=recarga`: un sabotaje del arnés, para ver que la prueba lo nota. Borra el `localStorage` justo antes de recargar en 12a y 12b (revisión 3, H5). No es una corrida de verdad, y la 2.ª línea lo dice.
- `JUNTAR=a.txt,b.txt`: no abre el navegador. Junta las cuentas de varias salidas (una corrida por partes). Sale con 1 si algo falla o si las partes no sirven: una parte cortada, una repetida, un caso en dos partes, un caso que falta o partes de corridas distintas (revisión 3, H2).
- `TMPDIR=`: Playwright le da a Chromium una carpeta de perfil nueva dentro de `os.tmpdir()`, que es `TMPDIR`, y la borra al cerrar. Chromium deja además carpetas `org.chromium.Chromium.*` ahí. Yo usé `TMPDIR=/tmp/claude-0/k123x`, fuera del scratchpad y del repo. Las salidas no dicen esa carpeta (sale como `<TMP>` si aparece).

Sale con 0 si todo pasa, con 1 si algo falla y con 2 si falta `BASE` o un archivo.

**La primera línea la escribe siempre la prueba.** En una corrida, al empezar: el md5 de la app (8 cifras), su nombre (o su ruta relativa al repo), «la corrió otro agente» y la hora de Costa Rica. La 2.ª línea: el md5 de BASE y su nombre, el de `k123-otro.cjs`, el de `ref_q54.py` y el de `mesesref.py`, y si los hay, `SAB`, `SOLO`, `INIT` con su md5, `MUTANTE` y `FORMA`. Ninguna línea lleva rutas de esta máquina (revisión 3, H3). Con `JUNTAR`, la prueba arma esas dos líneas con las de las partes (la hora es la de juntar; la de cada parte está en su propia primera línea, más abajo). Cada comprobación imprime `OK` o `FALLA`, `[caso · tipo]`, lo esperado y lo leído. Lo que no se pudo medir sale como `INFO  [N] no medible: …` y no cuenta. Al final dice «X de Y», cada tipo por separado, cuántas no medibles hubo y la lista de lo que falla.

Entera tarda unos 20 a 25 minutos. La versión 3 la corrí por partes, dos a la vez, con `tmp/cola.sh` (que llama a `tmp/corre.sh`), y junté las partes con `tmp/juntar.sh` (que llama a `JUNTAR`). La máquina tenía además otras corridas de Chromium. Para la 3.1 corrí una cosa a la vez con `tmp/seguidas31.sh`, el 25 nov de 4:38 a 4:49 a. m., hora de Costa Rica.

**Reintentos (revisión 3, H9).** La prueba reintenta en tres lugares, y cada vez imprime `(otra vez)`:
1. `cargar`: si la app arranca con otro estado que el sembrado, carga otra vez, hasta 3 intentos.
2. `hastaLaHoja`: si el camino hasta «Empezar mi plan» se traba, lo hace una vez más desde cero. En 12a y 12b no reintenta.
3. 12c: cargar y armar el plan, una vez más.

Además, `tocarCasilla` toca con el ratón el centro de la fila si el clic de Playwright no llega en 2,5 s. Ninguno repite una comprobación: repiten el camino para llegar a ella. En las salidas que van al repo hay un solo `(otra vez)`, en `salidas/mutantes/mut2v-41.txt` (versión 2).

Lo que esperan los casos sale de dos modelos escritos aparte, desde el spec, por Revisión: `ref_q54.py` (el pago, las filas de la hoja, P1 y el mes 1) y `mesesref.py` (los meses de «Terminás»). `ref_puente.py` los llama y pasa los montos a número; lo único propio es la suma de lo pagado y la regla de `pagada` en `mes1`. La prueba también trae su propia cuenta (`pagoEsperado`), pero esa la escribí yo, igual que la hoja de mentira. Por eso no cuenta como independiente: se compara con la referencia aparte, como [ref].

## Tipos de comprobación

- **K123:** lo que 6v8.54 pide y la base no hace. En la base tiene que fallar, por la razón correcta.
- **guarda:** lo que 6v8.54 pide y la base ya hace, o lo que tiene que dar igual con y sin K123. En la base pasa. Está para que el arreglo no lo rompa. Recargar a mitad de Armá tu plan (12a y 12b) es guarda: la base lo hace.
- **control:** mide la prueba misma: que los datos entraron como se escribieron (también la tasa de «No la sé»), que la prueba ve el aviso que busca, la consola sin errores. Si un control falla, el error es de la prueba o del entorno.
- **ref:** no toca la app. Compara la cuenta de esta prueba con la referencia. Se cuenta aparte.
- **error:** el caso se cortó. Sale como «casos cortados». Desde la 3.1, también cuando el arnés pierde el `localStorage` al recargar en 12a o 12b (H5).
- **no medible (INFO, no es un tipo):** una comprobación que en esta corrida no pudo medir lo que busca, porque el 2.º toque no cayó donde podía hacer el daño (caso 9 y 12c, H1). No cuenta en ningún total. Solo reemplaza un OK: lo que da mal sale FALLA igual.

## Lo que la prueba le pide a la app para encontrar la hoja

No usa ids del arreglo.
- **El título** tiene que ser un elemento visible cuyo texto es exactamente `q54_t` en ES o en EN (con ’ o '). La hoja es el `#sheet`, `#confirm`, `[role=dialog]`, `[role=alertdialog]` o `<dialog>` que lo contiene; si ese no tiene casillas, el antepasado más cercano que sí las tiene. Si el título cambia, la prueba no encuentra la hoja y todo sale «no salió la hoja». La hoja de mentira probó `#sheet` y `<dialog>`; `#confirm` y `role=dialog` no.
- **Las casillas** tienen que ser `input[type=checkbox]` o tener `role=checkbox` (`getByRole('checkbox')`). Las dos se probaron. El texto de cada fila sale del antepasado más grande que tiene solo esa casilla.
- **«Guardar» / «Save»** tiene que ser un botón con ese nombre exacto dentro de la hoja.

Todo se toca como una persona (`click`, `tap`, `mouse`). Armá tu plan se maneja por los toques, con reloj fijo (20 nov 2026, 10:00, hora de Costa Rica). El estado de cada corrida llega en la dirección (`?k123p=…&k123pId=…`); un guion de inicio lo pone en `localStorage` una sola vez por id y limpia la dirección.

Estos selectores están atados a la base, no a K123. Si el arreglo los cambia, la prueba se corta y hay que ajustarla:
- Armá tu plan: `#view [data-action=wiz-next]`, `wiz-add`, `wiz-choose`, `wiz-use-need`, `wiz-finish`, `#wType [data-v=…]`, `#wBudget`, `#wUnk`, y `wiz.step` para saber el paso. Desde 6v8.81, la hoja de «No la sé» se cierra con `#sheet.open [data-action=close]`.
- Pestañas: `nav [data-action=tab][data-tab=…]`.
- Hoy: `#view .focus-card` y su `[data-action=pay]`.
- «Ya pagué»: `#sheet.open [data-action=pay-confirm]`, `pay-all` y `undo-pay`, y `#confirm.open #confirmYes`.
- Restaurar: `#restoreFile`.
- Caso 11: el bloque escondido de «Cuánto va a cada deuda este mes» se encuentra subiendo desde ese título hasta el que dice «Suman »; el saldo de inicio sale de `monthStart()`.
- Funciones de la base que se llaman por código: `okShared(cleanPays(cleanPro(o)))`, `okFile`, `achievements`, `csv`, `shPay` (en 7b y en el caso 10) y `monthStart`.

## Los casos

| Caso | Qué mide | Spec |
|---|---|---|
| **1** | El de Revisión: el 20 nov, una tarjeta del 5, ₡440,000, mínimo ₡46,000, 36 %. **1a:** sale la hoja, con Armá tu plan abierto debajo y una fila. Se marca y se guarda. El saldo sigue en ₡440,000. Hay un pago `antes: 1` de ₡46,000, fecha 2026-11-05, interest ₡14,155 (S0 ₡471,844.66), ins 0, igual al de la referencia. Hoy no dice «Tocaba pagar el 5 de noviembre.». Deudas dice «pagado el 5». El plan queda en `localStorage` y todo sigue igual al recargar. **1b:** sale la hoja y se guarda sin marcar: 0 pagos (guarda) y Hoy sigue pidiendo el pago (control). **1c:** lo de 1a sin reducir movimiento. | «El error», puntos 1 a 4 |
| **2** | Las 56 combinaciones de la tabla de medidas de Revisión (no está en el repo): el día de armar el plan (1, 4, 8, 12, 16, 20, 24 y 28) por el día de la deuda (1, 5, 10, 15, 20, 25 y 28), en noviembre. **2a** son los días 1 a 12 y **2b** los días 16 a 28. La hoja sale justo cuando el día de la deuda ya pasó (6 en 2a y 19 en 2b: 25 de 56), y la referencia dice lo mismo. Con todo marcado, Hoy no pide «Tocaba pagar» en ninguna. Sin marcar, lo pide en las 25 (control). | Punto 1 |
| **3** | El punto 1, una condición por vez. **3a:** saldo ₡0 (guarda). **3b:** un pago regular de este mes saca la deuda (guarda); uno «extra» no la saca (K123). **3c:** «Revisar mi plan» sin deudas nuevas no pregunta (guarda); con una nueva del 3, pregunta solo por ella (K123). **3d:** con «Faltan de anotar» del 15 y una nueva del 25 no pregunta (guarda); con una nueva del 5, pregunta solo por ella (K123). **3e:** el día de hoy, un día futuro y el 31 con el reloj en el 30 nov no preguntan (guarda). **3f:** la referencia da 0, 0, 1, 0, 0, 0 y 0 filas (ref). **3g:** una del 5 y una del 25: pregunta solo por la del 5 (K123). | Punto 1 |
| **4** | La hoja, en ES y en EN, con tres deudas (días 12, 3 y 8). El título exacto; `q54_lead` exacta y debajo del título; las filas en el orden 3, 8, 12; el nombre tal cual y `focus_body_late` con la fecha de este mes, debajo del nombre y en letra más chica; `esc()` (un nombre `<img src=x onerror=…>Banco` sale como texto); las casillas sin marcar; el botón «Guardar» / «Save», abajo de la última fila; ningún campo para escribir. **Cerrar tocando afuera** con una casilla marcada vale «ninguna»: 0 pagos, los saldos como se escribieron, el plan guardado, y al recargar no vuelve la hoja ni Armá tu plan. **Atrás del navegador** con una casilla marcada: la hoja se va, la página sigue, 0 pagos y el plan guardado. | Puntos 2, 3 y 7 |
| **5** | Lo que guarda cada tipo, contra la referencia. En **₡**: cuotas ₡33,333.33 × 12 (total = la cuota, interest 0); préstamo con póliza (total = d.min con la póliza adentro, ins = póliza); P2 (interest = total − ins); P17 (póliza ₡10,517.33); P3 (B ₡10,000 < mínimo: total ₡46,000, S0 ₡54,369); P15 y P16 (mínimo ₡46,000.40: ₡46,001 con B mayor y menor); «No la sé» (un control pide `d.apr = 36.48` y `aprUnknown: true`). En **$**: tarjeta con mínimo $73.52 (total $74), préstamo con póliza $12.35, cuotas $45.50. Los saldos no cambian y hay un pago por casilla. La cuenta de la prueba contra la referencia va como ref. | Puntos 3 y 9 |
| **6** | Lo de más. **6a:** una tarjeta con ₡30,000 de más: el pago antes es ₡46,000, no ₡76,000; Hoy pide solo ₡30,000; Deudas sigue «toca pagar el 5»; el saldo no cambia. **6b:** dos tarjetas con bola de nieve: la que no recibe lo de más queda «pagado el 5»; la que lo recibe queda a medias y Hoy pide ₡20,000; dos pagos antes, de ₡46,000 y ₡10,000. | Punto 4; 6l S |
| **7** | Punto 5. **7a** (20 dic, tarjeta del 3 y préstamo de ₡9.2 M): marcar todo contra el mismo plan sin marcar. Ningún «Pago anotado…», ningún «Logro nuevo» de más, `S.earned` igual, `achievements()` igual, y lo mismo al recargar. **7b:** después, un «Ya pagué» normal da los mismos logros que BASE sin marcar (ontime aparte); sin marcar da lo mismo que BASE (guarda); la prueba ve el aviso y pay1 (control). **7c:** con el pago antes ya guardado, al abrir no gana logros ni sale «Logro nuevo»; «Deshacer el último pago» por los toques deja el saldo en ₡440,000; las horas, el historial y el CSV dan lo mismo que BASE (guarda). **8 de sus K123 nunca se vieron pasar** (arriba, punto 5). | Punto 5; P12 |
| **8** | El respaldo y el archivo, con `okShared(cleanPays(cleanPro(o)))` y `okFile(o)`, y la referencia. Se aceptan (guarda): V1 (5 nov, startAt 20 nov), V2 (startAt 2 nov), V3 (octubre con startAt 15 oct), V4 (el 9 con la deuda del 5, P10), V5 (sin startAt, con un pago regular de setiembre). Se rechazan (K123): V6 (octubre con startAt 20 nov), V7 (hoy), V8 (futuro), V9 `antes: true`, V10 `antes: "1"`, V11 `antes: 2`, V12 `antes: 1` con `extra`. V13 (interest ₡50,000 > total − ins) da el mismo veredicto que BASE con el mismo pago sin `antes` (guarda). C1 a C3, pagos regulares, dan el mismo veredicto que BASE (guarda). Restaurar por `#restoreFile`: V1 entra y el saldo no cambia (guarda); V6 no entra, ni como antes ni como pago normal (K123). | Punto 5; P1, P2, P10; 6bu.18 |
| **9** | 6v8.19 en «Guardar», con dos deudas marcadas: un toque; dblclick; dos clics a 50 y a 100 ms; dos toques de dedo a 50 y a 100 ms; con y sin reducir movimiento. Con un toque, 2 pagos antes. Con cada una de las otras, exactamente 2, `S` entero igual al de un toque (ids cambiados por nombres) y Armá tu plan cerrado. Qué había bajo el 2.º toque sale como INFO. Desde la 3.1 (H1), esas dos solo cuentan si el 2.º toque cayó en «Guardar»; si no, lo que daría OK es «no medible». | 6v8.19 |
| **10** | A 320×568, 390×844 y 440×956, de día y de noche en ES, y 320 de noche en EN, con tres deudas (una de 40 letras): la hoja dentro de la pantalla, nada cortado, cada casilla se toca en 44 px o más, «Guardar» a la vista y de 56 px (± 1), del mismo albaricoque que «Anotar el pago» de «Ya pagué» medido en la misma página, un solo botón albaricoque, sin dibujo. | Punto 2; filas 15 y 22 |
| **11** | Punto 4, la proyección. **11a:** la tarjeta del caso 1, sin lo de más: el saldo de inicio del mes es B + el capital del pago (₡471,845) y «Terminás» dice los meses de `mesesref.py` (12). **11b:** una tarjeta de ₡50,000 que recibe ₡30,000 de más y otra del 25: además, «El camino a casa» pide ₡30,000 y ₡15,000 («Este mes ₡…»), y «Cuánto va a cada deuda este mes» trae esos montos. En los dos, la frase de «Terminás», las paradas y las filas son las que dibuja BASE con los mismos datos. | Punto 4 |
| **12** | Caminos del punto 1. **12a:** plan nuevo, recargar en el paso 1 con la tarjeta ya anotada (guarda, primer intento, sin reintento): sale la hoja con Armá tu plan abierto, y se guarda bien. **12b:** «Revisar mi plan» con «Vieja» (día 5) guardada y «Nueva» (día 3) anotada, recargar en el paso 5 (guarda, primer intento): la hoja trae solo «Nueva». **12c:** doble toque en «Empezar mi plan» (dblclick, dos clics a 100 ms y dos toques de dedo a 100 ms, con reducir movimiento): la hoja sale y se ve; el 2.º toque no marcó nada (abierta: su fila sin marcar; cerrada: 0 pagos). Con dblclick sin reducir movimiento: la hoja se abre (su título llega a la página), y si se vio sale como INFO. En los cuatro, al cerrarla el plan quedó guardado una vez y sin pagos (guarda). Desde la 3.1, «el 2.º toque no marcó nada» solo cuenta si el 2.º toque cayó en una casilla (H1), y si al recargar en 12a o 12b el arnés perdió el `localStorage`, ese camino es caso cortado (H5). | Puntos 1 y 2; 6v8.19 |

Cada caso tiene además «sin errores de consola» (control).

## Resultados

Las dos salidas enteras son de la versión 3 (`951f2f3a`). Les quité la ruta del scratchpad con `tmp/limpiar.py` y las volví a juntar con la 3.1 (`4cee51db`), que revisa las partes (H2): 0 problemas, las mismas cuentas. En la 3.1 volví a correr los casos 9 y 12: están más abajo, en «Corridas de la versión 3.1».

**`salida-base.txt`** (APP = BASE = la base, md5 `7a8fb3ba`; la prueba md5 `951f2f3a`; 6 partes): **57 de 235 · K123 0 de 178 · guarda 29 de 29 · controles 28 de 28 · aparte, la referencia: 15 de 15.** Sale con 1. Ningún caso cortado y ninguna recarga fallida (ya no hay reintentos).
- Todas las de K123 fallan. Casi todas dicen «no salió la hoja».
- Las demás fallan por su razón: en el caso 2, la hoja sale en 0 de 25 y Hoy pide «Tocaba pagar» en las 25; en el caso 3, «sin hoja» donde el punto 1 pide hoja; en 7c, la base da `pay1` y `ontime1`, saca «Logro nuevo: Primer pago anotado» y Deshacer sube el saldo a ₡471,845; en el caso 8, la base acepta V6, V7, V8 y V12, deja V9 a V11 como «otro» (acepta el pago con la marca rara) y restaura V6; en 12c, el título nunca llega a la página fuera del diccionario.
- INFO del caso 1: sin la hoja, «Ya pagué» deja la tarjeta en ₡407,200, lo mismo que midió Revisión.
- Contra la versión 2 (56 de 234 · guarda 27 · controles 29): hay un control nuevo (caso 5, «No la sé» con `d.apr = 36.48` y `aprUnknown`), y las dos de 12a y 12b «recargar sigue en el paso» pasaron de control a guarda. Por eso guarda sube a 29, controles queda en 28 (29 − 2 + 1) y el total en 235.

**`salida-falso.txt`** (la base con `INIT=falso-k123.js`, md5 `fdc86e49`, sin mutante y con la forma de siempre; la prueba md5 `951f2f3a`; 6 partes): **236 de 244 · K123 170 de 178 · guarda 29 de 29 · controles 37 de 37 · aparte, la referencia: 15 de 15.**
- Las 8 que fallan son del caso 7: logros, «Logro nuevo» y Deshacer. La hoja de mentira no hace esa parte del punto 5, a propósito (ver «Qué cambió», punto 5).
- Hay más controles que en la base (37 contra 28), porque «sin errores de consola» de los casos 5, 10 y 11 solo se cuenta cuando sale la hoja.
- Ningún caso cortado y ninguna recarga fallida.

**Las otras dos formas** (`SOLO=1,4,10,12`, la misma prueba y la misma hoja de mentira; no están en las salidas juntadas):
- `FORMA=rol` (`salidas/formas/rol.txt`): **128 de 128 · K123 101 de 101 · guarda 8 de 8 · controles 19 de 19 · la referencia: 1 de 1.**
- `FORMA=dialogo` (`salidas/formas/dialogo.txt`): **128 de 128**, con las mismas cuentas.
- En 12c sin reducir movimiento, con la forma de siempre y con `rol` la hoja «no se vio» (el 2.º toque cayó en `#shade`). Con `dialogo`, que no usa la sombra de la app, «se vio» y siguió abierta. En las tres formas es INFO.

### Corridas de la versión 3.1 (casos 9 y 12, una a la vez)

Todas con `k123-otro.cjs` md5 `4cee51db`, la base md5 `7a8fb3ba` y, cuando hay hoja de mentira, `falso-k123.js` md5 `fdc86e49`. Están en `salidas/v3.1/`.

| Corrida | Archivo | Resultado | Versión 3 | Qué dice |
|---|---|---|---|---|
| Base, caso 12 | `base-12.txt` | 12 de 23 · K123 0 de 11 · guarda 6 de 6 · controles 6 de 6 | 12 de 23 | Igual. Las 2 recargas volvieron. |
| Base, caso 12, `SAB=recarga` | `sab-recarga-12.txt` | 10 de 20 · K123 0 de 8 · guarda 4 de 4 · controles 6 de 6 · casos cortados 2 | (no existía) | 12a y 12b: «el arnés perdió el localStorage». Sus 2 guardas y sus 3 K123 salen como «no medido» y no cuentan (H5). |
| Hoja de mentira, caso 12 | `falso-12.txt` | 19 de 19 · K123 7 de 7 · guarda 6 de 6 · controles 6 de 6 · no medibles 4 | 23 de 23 | Las 4 «el 2.º toque no marcó nada» de 12c son no medibles (H1). |
| Mutante 41, caso 12 | `mut41-12.txt` | 12 de 23 · K123 0 de 11 · guarda 6 de 6 · controles 6 de 6 | 12 de 23 | Igual. Sin la hoja, las 11 K123 fallan. |
| Mutante 7, caso 12 | `mut7-12.txt` | 16 de 22 · K123 7 de 10 · guarda 3 de 6 · controles 6 de 6 · no medibles 1 | (no se corrió) | Con la fila marcada, «el 2.º toque no marcó nada» falla aunque el toque no cayó en una casilla. |
| Base, caso 9 | `base-9.txt` | 2 de 24 · K123 0 de 22 · controles 2 de 2 | 2 de 24 | Igual. Sin la hoja, todo falla. |
| Hoja de mentira, caso 9 | `falso-9.txt` | 6 de 6 · K123 4 de 4 · controles 2 de 2 · no medibles 18 | 24 de 24 | Solo cuentan «un toque» y dblclick sin reducir movimiento (H1). |
| Mutante 17, caso 9 | `mut17-9.txt` | 4 de 6 · K123 2 de 4 · controles 2 de 2 · no medibles 18 | 22 de 24 | Fallan las 2 de dblclick sin reducir movimiento, como antes. Las otras 18 ya no son OK. |
| JUNTAR | `juntar-prueba.txt` | ver revisión 3, H2 | | La parte cortada falla con la 3.1 y no con la 3. |

**Con la 3.1 cambian las cuentas.** El total de K123 depende de cuántas se pudieron medir. Por eso la hoja de mentira da 7 de 7 en el caso 12 y no 11 de 11. Con un arreglo de verdad, el número de no medibles puede ser otro: depende de dónde caiga el 2.º toque.

## Los mutantes

Cada uno es un error metido en `falso-k123.js` con `MUTANTE=N`. Corrí cada uno con los casos que lo pueden ver (`SOLO`). Sin mutante, esos mismos casos pasan todos, salvo el 7 (8 fallan siempre: lo que la hoja de mentira no hace). «X de Y» es el total de esa corrida. **Todos corrieron con la versión final:** `k123-otro.cjs` md5 `951f2f3a` y `falso-k123.js` md5 `fdc86e49` (columna «Versión»; las salidas en `salidas/mutantes/mut3-N.txt`). Con la 3.1 volví a correr el 17 y el 41, y uno nuevo para el 7 en el caso 12 (tabla de arriba). Los otros que tocan los casos 9 o 12 (9, 15 y 40) no los volví a correr. El 9 y el 15 hacen fallar 12b, que H1 no toca. El 40, con la 3.1, debería dar una no medible más sin reducir movimiento (la hoja se cierra sola sin pagos): **no comprobado**.

| N | El error | SOLO | X de Y | Lo que falla | Versión (prueba / hoja de mentira) |
|---|---|---|---|---|---|
| 1 | El saldo baja dos veces: B − capital al guardar | 1,5,6 | 36 de 43 | 1a saldo, pago y recargar; 1c; 5 «los saldos no cambian» (₡ y $); 6a saldo | 951f2f3a / fdc86e49 |
| 2 | El interés sale de B, no de S0 | 1,5 | 26 de 35 | 1a y 1c pago; 5 préstamo con póliza, P3, P15, P16, «No la sé», tarjeta y préstamo en $ | 951f2f3a / fdc86e49 |
| 3 | Sin el tope de P2 | 5 | 16 de 18 | 5 P2 y P17 | 951f2f3a / fdc86e49 |
| 4 | P3: el monto es `dueMin(d)`, recortado a B | 5 | 16 de 18 | 5 P3 y P16 | 951f2f3a / fdc86e49 |
| 5 | P15: el monto es `d.min` sin `ceil` | 5 | 15 de 18 | 5 P15, P16 y tarjeta en $ | 951f2f3a / fdc86e49 |
| 6 | El nombre sin `esc()` | 4 | 22 de 32 | 4 `esc`, orden, nombre y fecha, «debajo, en chico» y consola (ES y EN) | 951f2f3a / fdc86e49 |
| 7 | Las casillas empiezan marcadas | 4 | 30 de 32 | 4 «empiezan sin marcar» (ES y EN) | 951f2f3a / fdc86e49 |
| 8 | Las filas al revés | 4 | 28 de 32 | 4 orden, y nombre y fecha (ES y EN) | 951f2f3a / fdc86e49 |
| 9 | La deuda que ya estaba al abrir entra | 3,12 | 32 de 35 | 3c (las dos); 12b | 951f2f3a / fdc86e49 |
| 10 | «Faltan de anotar» entra | 3 | 10 de 12 | 3d (las dos) | 951f2f3a / fdc86e49 |
| 11 | Sale «Pago anotado…» al guardar | 7 | 8 de 17 | 7a «no sale el aviso de las horas» (más las 8 de siempre) | 951f2f3a / fdc86e49 |
| 12 | El inicio del mes no suma el capital (`principalOf` = 0) | 11 | 5 de 10 | 11a y 11b inicio del mes; 11b paradas, filas e igual a BASE | 951f2f3a / fdc86e49 |
| 13 | La proyección resta el capital otra vez (`monthEnd`) | 11 | 8 de 10 | 11a «Terminás» contra `mesesref.py` y contra BASE | 951f2f3a / fdc86e49 |
| 14 | La hoja sale con Armá tu plan ya cerrado | 1 | 16 de 17 | 1a «Armá tu plan abierto debajo» | 951f2f3a / fdc86e49 |
| 15 | «Las deudas al abrir» en una variable que se pierde al recargar | 12 | 22 de 23 | 12b | 951f2f3a / fdc86e49 |
| 16 | «Guardar» de 52 px, sin albaricoque | 10 | 35 de 56 | 10: 56 px, albaricoque y un solo albaricoque, en las 7 pantallas | 951f2f3a / fdc86e49 |
| 17 | Un 2.º toque en «Guardar» guarda otra vez | 9 | 22 de 24 | 9 dblclick sin reducir movimiento: 2 pagos y `S` igual | 951f2f3a / fdc86e49 |
| 18 | P1: un antes malo pierde la marca y entra | 8 | 11 de 19 | 8 V6 a V12 y restaurar V6 | 951f2f3a / fdc86e49 |
| 19 | P1: acepta cualquier `antes` verdadero | 8 | 16 de 19 | 8 V9, V10 y V11 | 951f2f3a / fdc86e49 |
| 20 | Pregunta también por la que vence hoy (`<=`) | 3 | 10 de 12 | 3e hoy y 3e día 31 con el reloj en el 30 | 951f2f3a / fdc86e49 |
| 21 | Un pago regular de este mes no saca la deuda | 3 | 11 de 12 | 3b pago regular | 951f2f3a / fdc86e49 |
| 22 | Cerrar la hoja guarda las marcadas | 4 | 28 de 32 | 4 «cerrar = ninguna» y «atrás = ninguna» (ES y EN) | 951f2f3a / fdc86e49 |
| 23 | La fecha del pago es hoy | 1,5 | 21 de 35 | 1a pago y «pagado el 5»; 1c; las 11 de 5 | 951f2f3a / fdc86e49 |
| 24 | `q54_lead` arriba del título | 4 | 30 de 32 | 4 «debajo, la frase q54_lead» (ES y EN) | 951f2f3a / fdc86e49 |
| 25 | Casillas y filas de menos de 44 px | 10 | 49 de 56 | 10: 44 px, en las 7 | 951f2f3a / fdc86e49 |
| 26 | Un pago «extra» saca la deuda | 3 | 11 de 12 | 3b extra | 951f2f3a / fdc86e49 |
| 27 | Una deuda nueva en ₡0 entra | 3 | 11 de 12 | 3a | 951f2f3a / fdc86e49 |
| 28 | El pago antes suma lo de más (₡76,000) | 6 | 3 de 8 | 6a pago, Hoy ₡30,000 y fila a medias; 6b la de lo de más y los dos pagos | 951f2f3a / fdc86e49 |
| 29 | Un dibujo (`img`) en la hoja | 10 | 49 de 56 | 10 «sin dibujo», en las 7 | 951f2f3a / fdc86e49 |
| 30 | La hoja más ancha que la pantalla | 10 | 49 de 56 | 10 «dentro de la pantalla», en las 7 | 951f2f3a / fdc86e49 |
| 31 | Los nombres cortados con «…» | 10 | 49 de 56 | 10 «nada cortado», en las 7 | 951f2f3a / fdc86e49 |
| 32 | «Guardar» con algo marcado no termina Armá tu plan | 1 | 12 de 17 | 1a saldo, pago, plan guardado y recargar; 1c | 951f2f3a / fdc86e49 |
| 33 | Pregunta por todas las nuevas, sin mirar el día | 3 | 5 de 12 | 3b (las dos), 3d guarda, 3e (las tres), 3g | 951f2f3a / fdc86e49 |
| 34 | «Guardar» arriba de las filas | 4 | 30 de 32 | 4 «Guardar va abajo» (ES y EN) | 951f2f3a / fdc86e49 |
| 35 | Un campo de monto en cada fila | 4 | 30 de 32 | 4 «no tiene campos» (ES y EN) | 951f2f3a / fdc86e49 |
| 36 | P1 rechaza todo pago antes, también los buenos | 8 | 12 de 19 | 8 V1 a V5, V13 y restaurar V1 (guardas) | 951f2f3a / fdc86e49 |
| 37 | El CSV no trae los pagos antes | 7 | 8 de 17 | 7c CSV (guarda), más las 8 de siempre | 951f2f3a / fdc86e49 |
| 38 | Tocar afuera no cierra la hoja | 4 | 26 de 32 | 4 cerrar tocando afuera, cerrar = ninguna y recargar (ES y EN) | 951f2f3a / fdc86e49 |
| 39 | Dos pagos por casilla | 5 | 16 de 18 | 5 «un pago por casilla» (₡ y $) | 951f2f3a / fdc86e49 |
| 40 | La hoja se abre escondida (`visibility: hidden`) y se cierra sola a los 400 ms | 12 | 14 de 23 | 12a (las dos) y 12b; 12c «sale y se ve» y «el 2.º toque» con dblclick, dos clics y dos toques a 100 ms (las 6 con reducir movimiento). Sin reducir movimiento pasa: ahí solo se pide que el título llegue a la página (ver «Hueco del spec para Wil») | 951f2f3a / fdc86e49 |
| 41 | Nunca pregunta: la hoja no sale y su título queda solo en el diccionario I18N | 12 | 12 de 23 | las 11 K123 del caso 12: 12a (las dos), 12b y las 8 de 12c | 951f2f3a / fdc86e49 |

El 17 era `falso-doble.js` de la primera versión. El mutante 25 primero no hizo fallar nada: la app les pone 52 px de alto a los campos, también a las casillas, y mi casilla de 14 px quedaba de 52. Lo cambié con `!important` y ahí falló. La comprobación no era floja; el mutante no hacía lo que decía.

**El mutante 41 con la versión 2 de la prueba** (`tmp/k123-otro-v2.cjs`, md5 `0c0bac71`, salida `salidas/mutantes/mut2v-41.txt`, que no dice la versión): las 8 K123 de 12c salen OK aunque la hoja no sale nunca. Es la trampa de la revisión 2, punto 1: el título está en el diccionario, y el diccionario está en `body.textContent`. Con la versión 3 salen las 8 como FALLA.

**Lo que ningún mutante hizo fallar**, y por qué:
- **Las que fallan en la base justo por su error:** 1a y 1b «sale la hoja» y las dos K123 del caso 2 (en la base no sale la hoja y Hoy pide «Tocaba pagar»). 12c «sale» ahora sí lo hacen fallar los mutantes 40 y 41.
- **El título exacto y el nombre del botón (caso 4):** si cambian, la prueba no encuentra la hoja o el botón y falla todo. No hice un mutante aparte.
- **«Atrás cierra la hoja» (caso 4):** no hice un mutante que rompa el atrás.
- **1a «una sola fila» y «Hoy no dice Tocaba pagar»:** el mutante 23 (fecha de hoy) deja igual un pago en este mes, y Hoy no lo pide.
- **6b «la que no recibe lo de más queda pagada».**
- **Caso 9, salvo dblclick sin reducir movimiento:** con la hoja de mentira, el 2.º toque no cae en «Guardar» porque la hoja se fue o se movió. En la versión 3 daban OK sin medir nada (H1). Desde la 3.1 son no medibles: 18 de 24.
- **12c «el 2.º toque no marcó nada»:** con la hoja de mentira el 2.º toque nunca cae en una casilla. Nunca se vio un OK de verdad. Lo único que se vio es que falla cuando la fila ya está marcada (mutante 7, en la 3.1).
- **11b «Terminás»:** el mutante 13 no cambia los 4 meses de 11b (la tarjeta de ₡50,000 llega a 0 igual).
- **12a y 12b «recargar sigue en el paso» (guardas):** ningún mutante rompe el borrador de la app. El 15 rompe lo que la hoja recuerda, no el paso.
- **12c sin reducir movimiento:** el mutante 40 (la hoja escondida) pasa ahí, porque sin reducir movimiento solo se pide que la hoja se abra (hueco del spec). Con reducir movimiento sí falla.
- **Guardas que comparan con BASE:** 1b, 7b sin marcar, 7c horas e historial, y 8 C1 a C3. Solo fallarían si el arreglo cambia lo que ya funciona.

## Hueco del spec para Wil: el doble toque en «Empezar mi plan»

**Qué pasa.** Sin reducir movimiento, la hoja nueva sube con su animación. Si la persona toca dos veces seguidas «Empezar mi plan» (un dblclick), el 1.er toque abre la hoja y el 2.º cae en la sombra de arriba, porque la hoja todavía no llegó. La sombra cierra la hoja. Con la hoja de mentira (que usa `openSheet` de la app) pasa así: la hoja sale y se cierra antes de que se vea (`no se vio · su título estuvo en la página`, en 12c). Cerrar vale «ninguna» (punto 2): el plan se guarda sin pagos y Hoy sigue pidiendo «Tocaba pagar».

**Qué no dice el spec.** 6v8.19 regla 2 dice que la misma acción no se acepta otra vez antes de 700 ms, y nombra Armá tu plan. Pero el 2.º toque no repite «Empezar mi plan»: toca otra cosa (la sombra), y el spec no dice si eso vale. Tampoco dice si la hoja tiene que verse al menos una vez.

**Lo que hace la prueba mientras tanto.** Con reducir movimiento exige que la hoja se vea. Sin reducir movimiento exige solo que se abra (su título llega a la página, fuera del diccionario) y dice como INFO si se vio. Así un arreglo no falla por algo que el spec no pide. Si Wil decide, por ejemplo, que la sombra no cierre la hoja en sus primeros 700 ms, esa línea INFO pasa a ser K123.

## Lecturas (donde el spec no era del todo claro, tomé la más literal)

1. **Lo de más y «Tocaba pagar».** El punto 4 dice que Hoy no dice «Tocaba pagar» por la deuda, y que la que recibe lo de más «queda a medias y pide solo lo que falta». Para la que queda pagada entera, exijo que la frase se vaya. Para la que recibe lo de más, exijo que Hoy pida justo lo que falta y que Deudas siga «toca pagar el 5». No exijo que la frase se vaya: el spec no dice qué frase acompaña lo que falta. Ver «Huecos y ambigüedades».
2. **«Este mes»** es el mes del reloj. «Ya pasado» es `dueThisMonth(d) < día de hoy`; el día de hoy no cuenta.
3. **«En el orden de su día»** es de menor a mayor `dueThisMonth`. No probé empates.
4. **«Debajo, la frase q54_lead»:** el borde de arriba de la frase queda en el de abajo del título o más abajo, dentro de la hoja.
5. **La fecha de `focus_body_late`** es `date_dm` con el día de este mes: «5 de noviembre» en ES y «November 5th» en EN.
6. **Cerrar = ninguna.** «Cerrar la hoja» es tocar afuera, arriba de la hoja; si la hoja llega arriba, Escape. «Tocar atrás» es el atrás del navegador (`page.goBack()`). Exijo que la página siga, que la hoja se vaya, 0 pagos, el plan guardado y que al recargar no vuelva la hoja ni Armá tu plan. Lo pruebo con una casilla marcada.
7. **Saldo ₡0 en una deuda nueva.** El paso 1 no deja guardarlo, así que lo pongo en `wiz.debts` por código antes de «Empezar mi plan».
8. **Una deuda nueva con un pago regular de este mes** solo pasa si el pago llega de otro teléfono con Armá tu plan abierto. Lo meto en `S.payments` por código.
9. **«No da logros».** Comparo con el mismo plan sin marcar: `S.earned`, `achievements()`, ningún «Logro nuevo» de más y ningún «Pago anotado…». En 7a cuento todos los logros. En el «Ya pagué» normal de 7b no cuento ontime (ver «Huecos»). Las horas sí cuentan el capital del pago antes (P12), y los logros de horas tienen que salir de las horas sin los antes. El spec lo dice en dos lugares; no es una contradicción, pero es fácil equivocarse.
10. **«Al borrarlo del historial».** Por los toques, la base solo tiene «Deshacer el último pago» (Progreso › Historial de pagos). Probé ese.
11. **«Se rechaza» en `okShared` y `okFile`** es que la función dé falso, o que dé verdadero y el pago `pa` ya no esté. Si el pago queda sin la marca o con otra marca, es «otro» y falla. La referencia rechaza el paquete entero; acepto las dos formas. Solo vale el número 1: el punto 3 dice «la marca `antes: 1`» y su último párrafo, «El respaldo y un archivo lo aceptan con `antes: 1` y con la fecha del punto 3. Todo lo demás se rechaza como hoy». Por eso `true`, `"1"` y `2` se rechazan (V9 a V11). La referencia también los rechaza.
12. **P1 sin `startAt`.** V5 tiene un pago regular de setiembre, más viejo que el antes de octubre. El caso en que el antes es el pago más viejo no lo probé.
13. **Hoy o futuro (V7, V8).** P1 dice que un antes se acepta si su fecha es «anterior a hoy». El punto 6 deja fuera de la hoja las deudas de hoy o después. Leí el punto 6 como regla de la hoja y P1 como regla del respaldo; no se contradicen.
14. **6v8.19 (caso 9).** Exijo que no se guarde dos veces: `S` entero igual al de un toque y Armá tu plan cerrado. Con reducir movimiento la hoja se va enseguida y el 2.º toque cae en lo de abajo; con la hoja de mentira abrió «¿Qué querés anotar?» en Deudas. En la base, «Anotar el pago» hace lo mismo. Por eso eso sale como INFO y no se exige. Desde la 3.1, si el 2.º toque no cayó en «Guardar», lo que daría OK es «no medible» (H1).
15. **Medidas (caso 10).** Están en la fila 22 del spec (`docs/HOMECOMING-v7-SPEC.md` de 2d0bcecf, línea 5392): «campos y menús de 52 px», «un solo botón albaricoque de 56 px», «sin dibujo» y lo demás. Mido lo que aplica a una hoja sin campos: «Guardar» de 56 px (± 1) y a la vista, el mismo albaricoque que «Anotar el pago» de «Ya pagué», un solo botón albaricoque, sin dibujo (también fila 15), dentro de la pantalla, nada cortado y casillas de 44 px o más. Los 52 px de los campos, el monto 28/700, la ayuda 13/18 y el error en rojo no aplican: la hoja no tiene campos, y el caso 4 exige que no los tenga. No medí márgenes contra otras hojas ni contraste.
16. **Dólares, P15.** `ceil(d.min − 0.005)` en unidades enteras de la moneda da $74 con un mínimo de $73.52. El interés va al céntimo.
17. **«No la sé».** Uso la tasa que la app guarda (`d.apr`, 36.48 en colones hasta el 31 dic 2026), como dice `estInterest(S0, d.apr, S.cur)`. Un control del caso 5 comprueba que sea 36.48.
18. **«Antes de cerrar Armá tu plan».** 1a y 12a exigen que Armá tu plan siga abierto cuando sale la hoja, y que después de Guardar o de cerrar quede cerrado con el plan guardado. El mutante 14 lo hace fallar.
19. **El plan del mes contra el mínimo (6a).** El pago antes es `dueMin(d)` (₡46,000), aunque el plan pida ₡76,000 ese mes (punto 3: «lo que cobra el banco ese mes»).
20. **P12 en 7c.** «Cuenta como un pago más» en el historial, el CSV y las horas lo comparo con lo que dibuja BASE con los mismos datos.
21. **Doble toque en «Empezar mi plan» (12c).** El spec no lo dice. Ver «Hueco del spec para Wil».
22. **Caso 11 con una sola deuda.** Con una deuda la base no dibuja «El camino a casa» ni «Cuánto va a cada deuda este mes»; solo la fila, que ya mide el caso 1. Por eso 11a mide el inicio del mes y «Terminás», y las paradas y las filas se miden en 11b.
23. **Caso 11, lo que pide cada deuda.** Para la que queda pagada, lo pagado; para la otra, `faltan_fila` de la referencia. La parada dice «Este mes ₡…» y la fila del bloque trae el monto y «toca pagar el N» o «pagado el N».
24. **Caso 11, el saldo de inicio.** Leo `monthStart()` de la app y lo comparo con `saldo_inicio_mes`. Es un nombre interno de la base; si el arreglo lo cambia, la comprobación dice «la app no tiene monthStart».
25. **V13.** P2 termina: «`okShared` y `okFile` tratan el `interest` de un pago `antes` igual que el de cualquier pago regular». Lo mido como «el mismo veredicto que BASE da al mismo pago sin `antes`».
26. **V12 (`antes: 1` con `extra`).** El punto 3 dice «un pago regular» y el punto 1 separa los «extra». Un pago antes con `extra` no es el del punto 3, así que se rechaza. La referencia dice lo mismo.
27. **«Se ve» (12c).** Un elemento cuyo texto es justo el título, fuera de `<script>`, `<style>`, `<template>` y `<noscript>`, con `checkVisibility` (opacidad y visibilidad) y una caja de más de 0 px dentro de la pantalla, en algún cambio de la página o vuelta de `requestAnimationFrame`. Con el reloj fijo de Playwright, `requestAnimationFrame` es un temporizador de unos 16 ms, no un cuadro pintado: «se vio» es «estuvo visible al mirarlo», no «se pintó».
28. **«Cayó en «Guardar»» y «cayó en una casilla» (H1).** «Guardar» es el botón que la prueba marca justo antes de tocar, o cualquier botón cuyo texto sea «Guardar». Una casilla es la casilla misma, su `label`, o una fila con `data-action` o un botón con una sola casilla adentro y sin el título. Una fila que marca con un `onclick` sin `data-action` no cuenta como casilla: ahí la comprobación saldría «no medible» aunque el toque pudiera marcar. Esto lo escribí yo.
29. **La deuda que recibe la referencia en 1a y 1c (H8).** Es la que guardó la app, no la escrita (revisión 3, punto 7).

## Huecos y ambigüedades del spec

- **Hueco: el doble toque en «Empezar mi plan».** Tiene su sección, arriba.
- **Hueco: la racha de meses al día (ontime).** El spec no dice si el mes que tiene un pago antes cuenta para la racha. En 7b lo dejo afuera y sale como INFO (lectura 9).
- **Ambigüedad: lo de más (punto 4).** «Hoy no dice Tocaba pagar por ella» choca con la deuda que recibe lo de más, que queda a medias. El mismo punto lo resuelve en parte («pide solo lo que falta»), pero no dice si Hoy sigue con la frase «Tocaba pagar el {date}.» al lado de lo que falta (lectura 1).

## Lo que no se comprobó

- **La 3.1 con los casos 1 a 8, 10 y 11, con las dos formas y con los mutantes que no son el 7, el 17 y el 41:** no la corrí. Esas salidas son de la versión 3 (revisión 3, arriba).
- **«El 2.º toque no marcó nada» (12c) como OK medido:** nunca. Con la hoja de mentira el 2.º toque no cae en una casilla.
- **Un arnés que pierde el `localStorage` de verdad** con la 3.1: no volvió a pasar. Solo lo vi con el sabotaje.
- **iPhone y Safari:** no comprobado en iPhone ni en WebKit. Solo Chromium de escritorio, con dedo simulado en los casos 9 y 12.
- **La unión (app `baed9726`, con 6v8.81):** no la corrí. El cambio de `anotarDeuda` por la hoja de «No la sé» está escrito por lo que contó Revisión; con la base no se ejerce (esa hoja no existe ahí).
- **Teclado real, lector de pantalla y VoiceOver:** no comprobado. Solo uso `getByRole('checkbox')` y `getByRole('button')`. En `FORMA=rol` las casillas se marcan con Espacio o Intro, pero la prueba no usa el teclado.
- **Las formas `rol` y `dialogo`** solo corrieron con los casos 1, 4, 10 y 12. Una hoja en `#confirm` o con `role=dialog` (no `<dialog>`) no se probó.
- **Contraste de día y de noche, y márgenes contra las otras hojas:** no medidos.
- **«Tocar atrás» como un botón dentro de la hoja:** no lo probé. Solo el atrás del navegador.
- **Cerrar la hoja arrastrándola hacia abajo:** no probado.
- **Recargar o cambiar el tema con la hoja abierta:** no probado.
- **Pausar Armá tu plan** (tocar el logo, `KEY + '.wizPausa'`) y volver antes de «Empezar mi plan»: no probado. «Las deudas al abrir» podrían salir de la segunda apertura.
- **El piso de 12 meses de 6bu.18** (sin `startAt`, el inicio nunca es anterior al mes de hace 12 meses): no probado con un pago antes.
- **El texto de Deshacer** dice «El saldo vuelve a como estaba» (`undo_confirm`). Con un pago antes el saldo no se mueve. No es falso, pero puede confundir. No es texto de 6v8.54 y no lo medí.
- **7b abre `shPay` por código** para el «Ya pagué» de «Tarjeta B»: es la hoja de siempre, no la parte nueva, y sin marcar Hoy muestra primero la de «Tarjeta A».
- **Una hoja con muchas filas** (más de 3, con desplazamiento): no probada.
- **Dos teléfonos (la fusión del respaldo)** con un pago antes que llega mientras el otro tiene Armá tu plan abierto: no probado. Solo `okShared`, `okFile` y restaurar un archivo.
- **«+ Agregar» en Deudas:** fuera, según el punto 6.
- **`mathcheck.py`, `v7116/bu_fechas.py` y `v7702test.py`:** el punto 8 los pide, pero no son de esta prueba.

## Algo de la base que vi (fuera de K123)

- **Recargar a mitad de Armá tu plan.** En las corridas finales la base volvió a su paso en las 2 recargas (12a y 12b, la parte `SOLO=12` de `salida-base.txt`), en las 2 de `salidas/v3.1/base-12.txt`, y la sonda, en 36 de 36. Una sola vez no volvió: la primera corrida del caso 12 con un borrador de la versión 3 (`tmp/s3-b12.txt`, prueba md5 `17bf500c`, no va al repo). El documento abrió sin la marca y sin el borrador, y sin siembra. No sé si es de la app o del arnés (ver «Qué cambió», punto 2). Si le pasara a una persona, perdería lo que llevaba en Armá tu plan.
- **Doble toque en «Empezar mi plan» en la base:** el 2.º toque cae en «Cambiar mi pago» de Deudas. No medí si abre algo.
- **La app les pone 52 px de alto a los campos, también a las casillas.** Con eso, una casilla cualquiera ya mide 52 de alto (ver mutante 25).
- **Fuera de `#sheet`, un `.btn` mide 51.8 px de alto**, no 56. Una hoja propia (como `FORMA=dialogo`) tiene que poner los 56 px de la fila 22 ella misma.

## Archivos

Van al repo, en `pruebas/k6/q54/otro-agente/`:
- `k123-otro.cjs`: la prueba.
- `ref_puente.py`: el puente a `ref_q54.py` (`REF`) y a `mesesref.py` (`MESES`). Lo único que calcula es la suma de lo pagado y la regla de `pagada` en `mes1`.
- `falso-k123.js`: la hoja de mentira con sus 41 mutantes y sus tres formas. **No es el arreglo** y no se entrega como app. La escribí yo, igual que la prueba: su cuenta (`uno`) es la misma idea que `pagoEsperado`. Lo independiente son la referencia y `mesesref.py`.
- `LEEME.md`: esto.
- `salida-base.txt` y `salida-falso.txt`: las dos corridas de la versión 3, por partes y juntadas con la 3.1, sin rutas.
- `salidas/`: `mutantes/` (los 41 de la versión 3 y `mut2v-41.txt`, de la versión 2), `formas/` (`rol.txt` y `dialogo.txt`, versión 3) y `v3.1/` (los casos 9 y 12 con la 3.1, el sabotaje y la prueba de JUNTAR). Todo sin rutas de esta máquina.

No van al repo: todo lo de `tmp/`, que dejo como está. Ahí quedan la versión 1 (`k123-otro-v1.cjs`, `LEEME-v1.md`, `salida-base-v1.txt`, `salida-falso.txt`), la versión 2 (`k123-otro-v2.cjs`, `falso-k123-v2.js`, `LEEME-v2.md`, y una copia de `ref_puente.py` para que la versión 2 corra desde `tmp/`), una copia vieja de la hoja de mentira (`tmp/falso-k123.js`) y `falso-doble.js`, las exploraciones (`explora*.cjs`, `q*.cjs`, `lite.txt`, `codigo-*.txt`), la sonda de recargar (`sonda-recarga.cjs`, `sonda-0.txt`, `sonda-1500.txt`), las partes de cada corrida (versión 3: `fin3-*.txt`, `s3-*.txt`; antes: `fin-*.txt`, `f-*.txt`, `b-*.txt`, `rr*.txt`, `r12.txt`), las salidas de cada mutante (versión 3: `mut3-N.txt` y `mut2v-41.txt`; antes: `mut-N.txt`, `mN.log`) y los guiones de ayuda (`cola.sh` corre una lista de partes dos a la vez, `corre.sh` corre una parte, `mut.sh` es el viejo de los mutantes, `juntar.sh` arma las dos salidas, `parche3.py` y `caso12.js` son los cambios de esta vuelta, `cola-*.txt` y `cola-todo3.log` son las listas y el registro de la cola, `tabla3.py` arma la tabla de mutantes desde `mut3-N.txt`, y `llenar3.py` llenó los huecos de este LEEME; la copia de antes es `LEEME-v3-borrador.md`). De la 3.1: `k123-otro-v3.cjs` y `k123-otro-v3-copia.cjs` (dos copias de la versión 3, `951f2f3a`), `k123-nuevo.cjs` (un paso intermedio), `parche4.py` (los cambios de H1, H2, H3, H5 y H10), `limpiar.py` (quita la ruta de las salidas viejas), `limpio/` (las partes de la versión 3 sin la ruta), `jp/` y `juntar-prueba.sh` (la prueba de JUNTAR), `seguidas31.sh` y `seguidas31.log` (las corridas de la 3.1), `salida-base-v3-con-rutas.txt` y `salida-falso-v3-con-rutas.txt` (las salidas antes de limpiar), `LEEME-v3.md` (este LEEME antes de la 3.1) y `leeme31.py` (lo que le cambió).
