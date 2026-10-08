### U. Para la beta: los cinco puntos de T7 y las horas (decidido por Wilmer, 6 oct)

**Decidido (Wilmer, 6 oct):** los cinco puntos de T7 se hacen **antes** de la beta («el beta lo quiero lanzar bien construido») y las horas pasan a ser la última pregunta de la bienvenida. Cada punto dice abajo lo que se decidió. Este bloque reemplaza el borrador con opciones (`docs/investigacion/2026-10-06/beta5/spec-borrador.md`) y lo de `docs/investigacion/2026-10-06/horas/opciones.md` que no es la opción B.
**Base:** v7.56, más lo que v7.57 cambie de 6l T. Las claves y funciones de abajo se leyeron en v7.56 (`proto/l-cambiar`). Cada punto se vuelve a leer **contra la versión anterior a la suya** antes de construir, no contra v7.57: U2 se construye en v7.59 y U5 en v7.62, y en medio cambian claves y textos (v7.58 reescribe textos con D3, v7.59 toca `focus_done_b` con W1, v7.60 cambia cómo se leen los montos con M). Ya se sabe de v7.57: T6 A quita `shUntil()` y sus claves `r_*`, y T4d cambia Ajustes.
**Informes:** `docs/investigacion/2026-10-06/beta5/` (p1–p5, cada uno con su escéptico, `critica.md`, `comprobado.md`, `revisor*.md`) y `docs/investigacion/2026-10-06/horas/opciones.md`. El guion que restaura el respaldo de v7.16 (`p13/prueba.py`) sigue en el scratchpad: se copia a `pruebas/` antes de usarlo.
**Personas de la beta:** 5 a 8 (`PLAN-PRUEBAS-BETA.md`), por lo menos 1 con Android.
**Reglas de siempre:** cada texto va en ES y EN, sin frases armadas con pedazos. Lo que escribe la persona pasa por `esc()`. Nada con lookbehind. **Toda medida de diseño (cabe, no se corta, columna, desborde) corre en los dos idiomas** (ESTADO §7b, 5 oct: un error se escapó porque `botonestest` mide solo en español); `margenestest` y `botonestest` hoy no tienen idioma, así que se corren también en inglés o se mide con una prueba propia. Las pruebas las escribe otro agente leyendo este spec y cada caso se ve fallar antes del arreglo (regla 12); la columna «Se rompe si…» es la mutación que se le hace al código para ver el rojo. **No comprobado en iPhone, Safari, Android, el visor de claude.ai ni una rama `beta` real en Netlify**, salvo lo que cada punto diga que sí.

---

#### U1 · La beta en una rama aparte, sin presupuesto y con el respaldo escondido

**Decidido (Wilmer, 6 oct):** la beta sale del prototipo (v7.57 en adelante), sin el presupuesto PRO; el respaldo automático va **escondido** (queda la copia en archivo, con recordatorio); la bóveda se elige por contexto (ya construida en `beta-prueba`, 087c583); y para subir `beta`: «para la beta, tenés mi bendición». Lo del respaldo cambia lo de 6j del 29 set; la nota ya está en 6j.

**Dónde**
- `beta-prueba`: `https://beta-prueba--nacatamal.netlify.app`. Ya está publicada (v7.56 más la bóveda por contexto, y todavía con `presupuesto.html`: ver abajo). Cada versión va primero ahí.
- `beta`: `https://beta--nacatamal.netlify.app`. Todavía no existe. Una versión pasa de `beta-prueba` a `beta` cuando Wilmer dice que sí (regla 12).
- Producción sigue siendo `main` (v7.16). Ningún agente la toca (candado `no-main.sh`).
- Antes de dar la URL a nadie, `beta` es solo de Wilmer. Se abre a personas solo después de su sí a lo que v7.57 trae para mirar en el iPhone: 6l S (6, 7, 10 y la tira de 4) y 6l T (el candado T4c y la pantalla completa T4d).
- La URL de `beta` no cambia durante la beta. Cada dirección guarda sus propios datos.
- Una versión llega a `beta` solo si pasó la suite leída valor por valor, `revisor-iphone` (si algo se ve distinto) y `revisor-entrega`, y si el respaldo de v7.16 se restauró en esa versión (prueba 5).
- **Sin `app/presupuesto.html`:** no está aprobado (6k, 6l R). Hoy `beta-prueba` sí lo publica (087c583; medido el 6 oct: `curl https://beta-prueba--nacatamal.netlify.app/presupuesto.html` da 200). Se quita **de `beta-prueba`**, en un commit propio de v7.57 antes de subirla. `beta` nace de esa misma versión, así que lo probado es lo publicado y no hay un paso aparte en `beta` que se pueda olvidar. **Lo mismo vale para el `noindex`** (prueba 6): va en el `netlify.toml` de `beta-prueba`, en otro commit propio de v7.57, y `beta` lo trae de ahí. Hoy `beta-prueba` no lo tiene: medido el 6 oct, su portada no devuelve `x-robots-tag` y su `netlify.toml` solo trae `[build]`. El archivo y su historia siguen en el prototipo. **Cuatro pruebas abren `app/presupuesto.html`, no dos** (`grep -rln presupuesto.html pruebas`, 6 oct): `presupuestocheck.py` y `presupuestotest.py` enteras, y dos casos dentro de `v751test.py`: `v751/v750-1.py` (caso 7, `SOLO=presupuesto`, l. 119) y `v751/v750-3.py` (caso `presupuesto`, l. 112). En `beta-prueba` y `beta` las dos primeras no se corren, porque el archivo no está. Las otras dos **sí se corren**, porque `v751test.py` corre cada prueba entera y no pasa `SOLO`: sin el archivo cada una cae en su caso del presupuesto con `net::ERR_FILE_NOT_FOUND` (reproducido el 6 oct en una copia fuera del repo, con `SOLO=presupuesto` en cada una). **Qué se hace:** en el mismo commit que quita el archivo, esos dos casos se saltan solo si `app/presupuesto.html` no existe y lo dicen en lo que imprimen («omitido: no está app/presupuesto.html»); no se relaja ningún `assert`, y con el archivo (el prototipo) corren igual que hoy. **Mecanismo de este spec, no decidido por Wilmer.**
- Netlify: las vistas previas no se usan (regla de ESTADO: Deploy Previews apagado; se confirma en el panel).

**Bóveda por contexto** (`netlify/functions/sync.mjs`, `nombreBoveda(context, url)`; sin cambio visible, sin variable de Netlify, sin paso de Wilmer)
- Contexto `production` → `boveda`.
- Si no, host que empieza con `beta--` → `boveda-beta`.
- Todo lo demás → `boveda-prueba`: `beta-prueba`, vistas previas, `netlify dev`, contexto vacío, desconocido o ausente, URL rota.
- Cada respuesta lleva `x-hc-boveda` con el nombre elegido (no revela datos), para comprobarlo con un GET.
- Si la beta cambia de nombre de enlace, cae en `boveda-prueba`. Nada se mezcla con producción.
- `servidor/boveda.mjs` no cambia.

**El respaldo en la beta**
- Un interruptor `SW_RESPALDO=false` esconde la fila «Tu respaldo ›» de Ajustes, «Ya uso Homecoming en otro teléfono» (`ob_join`) en la bienvenida y `sy_install` (vive en `syncBlock()`). Los reemplaza U3.
- **Y apaga el motor: esconder no alcanza.** En v7.56, al arrancar corre `if(SY)syncNow()` (también al volver a la app y al volver el internet) y `save()` llama `syncSoon()`; con la fila escondida pero `SY` leído, un teléfono que ya tenía el respaldo activo seguiría subiendo en silencio, sin que la persona pueda ver la clave ni apagarlo (el botón de apagar, `sync-stop`, vive en `syncBlock()`, que se esconde). Con `SW_RESPALDO=false`, `SY` se toma como ausente al arrancar, así `syncNow()` y `syncSoon()` salen sin hacer nada y **no sale ningún pedido a `/api/sync`**.
- **Un `SY` ya guardado** (un teléfono de prueba de Wilmer que activó el respaldo en `beta-prueba` con v7.56, donde la fila todavía se veía. **En `beta` el respaldo no se enciende hasta v7.61**, la versión que trae el interruptor: v7.57 a v7.60 todavía muestran la fila «Tu respaldo ›», y quien lo encendiera ahí tendría un `SY` guardado, el mismo caso. Es una regla de trabajo, no un candado: hasta la beta, `beta` es solo de Wilmer, y él no enciende el respaldo allí): no se lee y **el uso normal no lo borra**: las llamadas a `syncSave()` de `syncNow()` salen antes (con `SY` nulo no hace nada), y las de `syncConfirm`, `syncJoin`, `sync-stop` y `sync-del` solo se alcanzan desde las pantallas escondidas. **Una ruta sí llama a `syncSave()` con la bandera en false, y está bien: «Borrar todo»** (`case 'reset'`, `index.html:2762`): pone `SY=null` y llama a `syncSave()`, que con `SY` nulo hace `removeItem(SYNC_KEY)` (l. 2577), o sea **borra la clave guardada**. Es lo correcto: quien borra todo empieza de cero, y si la clave sobreviviera, el día que el respaldo vuelva ese teléfono se reconectaría a su bóveda vieja y subiría el estado vacío. **No se le pone un guard a `syncSave()` con la bandera**: «Borrar todo» dejaría de borrar la clave (prueba 4b). Ese teléfono deja de respaldarse hasta que el respaldo vuelva; lo que le queda es la copia en archivo. **Mecanismo escrito por este spec, no decidido por Wilmer** (él decidió «escondido»): se vetaría si prefiere que quien ya lo tenía siga respaldado. Cómo retoma la clave guardada cuando el respaldo vuelva: no comprobado.
- Quedan «Descargar respaldo» y «Restaurar» (archivo). No hay texto nuevo.
- **Ajustes en la beta termina con «Más ›» y, debajo, «Contanos ›» (U4), sin «Tu respaldo ›».** 6l A F5 («al final dos filas-puerta: «Tu respaldo ›» y «Más ›») se lee sin esa fila mientras `SW_RESPALDO=false`. La guía tampoco la nombra (G16, U4).
- **Al pegar 6l U al spec**, la frase de 6j «en la beta no se cobra: queda abierto para todos» (primer párrafo de 6j, hoy l. 636) se reescribe: el respaldo **no** queda abierto en la beta. La nota del final de 6j ya la contradice.
- `boveda-beta` no se usa durante la beta: desde v7.61 el interruptor impide que un teléfono suba, y antes de v7.61 el respaldo no se enciende en `beta` (regla de trabajo, no un candado; ver «Un `SY` ya guardado»). Queda lista para cuando el respaldo vuelva. Lo que se prueba es el lado del teléfono (prueba 4b: no sale ningún pedido); que la bóveda esté vacía no se puede mirar desde acá.
- Sigue pendiente, y no es de la beta: datos de ejemplo y restaurar con el respaldo encendido, los paquetes 3–4 de la síntesis de 6j y la consulta al abogado (Ley 8968).

**Pruebas que necesitan el respaldo encendido** (se arreglan en el mismo commit que pone el interruptor, v7.61)
- **Cómo se enciende.** El interruptor vale `false` en lo que se publica y no se edita a mano para probar. Las pruebas que necesitan el respaldo lo encienden con `window.HC_RESPALDO=true` en `add_init_script`, antes de cargar la página, igual que hoy ponen `window.HC_API='…'` para apuntar a `servidor/local.mjs` (`synctest.py:23`, `iniciotest.py:1036`). En la app, `const SW_RESPALDO=window.HC_RESPALDO===true;`. Así se prueba el mismo archivo que se publica. Las pruebas 4 y la primera parte de la 4b corren **sin** esa línea: es el valor que va a `beta`. **Mecanismo de este spec, no decidido por Wilmer; el interruptor no existe todavía: no comprobado.** Cuando el respaldo vuelva, el valor por defecto cambia y la línea de las pruebas sobra.
- **Cuáles son.** La búsqueda, desde la raíz del repo (a 6 oct, sobre v7.56: 20 archivos; se repite antes de construir):

  ```
  grep -rlE "sync-sheet|sync-join|sync-on|ob_join|Tu respaldo|syncBlock|sy_install|shSync|servidor/local" --include=*.py pruebas
  ```

  Son 19 pruebas y el corredor `v751test.py`, que solo nombra `servidor/local.mjs` en un comentario y no necesita cambio. **13 de las 19 levantan `servidor/local.mjs`:** `synctest`, `syncfix`, `seguridadtest`, `qtest`, `iniciotest`, `lista6l/l30` y siete de `v751/` (`r4-01`, `r4-02`, `r4-03`, `v750-2`, `v750-6`, `v750-7`, `v750-8`). Las otras 6 (`botonestest`, `campostest`, `margenestest`, `v751/en-01-t4`, `v751/r10-04`, `v751/r7-03`) no hablan con el servidor, pero abren la hoja del respaldo o `ob_join` para medirlos. Una búsqueda más ancha (`api/sync`, `SYNC_KEY`, `HC_API`, `sy_`, `syncNow`, «Your backup», `bóveda`) no trae ninguna más: `tourtest.py` sale solo por un `scrollY`.
- **Las pruebas nuevas de este spec que también la necesitan:** U3 n.º 8 (paquete de otro teléfono, en `synctest`), U5 n.º 9, 9b y 10 (dos teléfonos y «lo borrado gana», en `synctest` y `syncfix`) y el control de U1 n.º 4b.
- **Qué hacer.** Cada una agrega esa línea a su `add_init_script`, en el mismo commit que el interruptor. Cuáles caen sin la línea no se midió (el interruptor no existe): las que llegan a la hoja por la fila o por `ob_join` no la encuentran; las que llaman `shSync()` directo pueden seguir en verde, y entonces no prueban lo que dicen. Si alguna de las 19 sigue en verde sin la línea, hay que mirar por qué; si **todas** siguen en verde sin la línea, el interruptor no entró.

**Créditos de Netlify** (Wilmer delegó, 6 oct: «administra esto vos»)
- Hasta el 11 de octubre: a lo sumo una subida a `beta-prueba` por versión lista y una a `beta`; nunca `main`. Si los créditos bajan de 40, no se sube nada hasta la recarga.
- Si se acaban, Netlify pausa **todo** el sitio, también `nacatamal.netlify.app`. Se mira **Usage** antes de abrir la beta y antes de pasar algo a `main`.
- Medido el 6 oct: 192.5 créditos gastados. El desglose de `docs/ESTADO.md` es 150 de 10 «Production deploys» × 15, 22.3 de ancho de banda y 15.2 de IA, que suman 187.5: **los 5 restantes no tienen origen anotado.** Subir `beta-prueba` no los movió (quedaban 107.5). Supuestos: que el tope sea 300 y que se recarguen el 11.

**Pruebas que tienen que poder fallar**

| # | Qué comprueba | Se rompe si… |
|---|---|---|
| 1 | `pruebas/bovedatest.mjs` (ya existe en `beta-prueba`): 15 casos de `nombreBoveda` y el encabezado, con `getStore` falso. `production` da `boveda`; `branch-deploy` con host `beta--` da `boveda-beta`; `beta-prueba`, `deploy-preview`, `dev`, vacío, desconocido, sin `context` y URL rota dan `boveda-prueba`; `xbeta--` no cuenta como beta; `production` con host `beta--` da `boveda` | la función no existe o devuelve siempre `boveda`, como la de v7.56 (con ella fallaban 24 comprobaciones), o mira el host antes que el contexto |
| 2 | GET `curl -sI` a `beta--…/api/sync/x` dice `x-hc-boveda: boveda-beta`; a `beta-prueba--…`, `boveda-prueba` (este último medido el 6 oct). Con otra cosa o sin el encabezado, el respaldo no se usa en ese enlace | el encabezado falta o dice otro nombre |
| 3 | `presupuesto.html` da 404 en `beta-prueba--…` (hoy da 200) y en `beta--…`, y el commit que se sube no lo lista (`git ls-tree -r <commit> app/`). Los dos enlaces, porque `beta` sale de `beta-prueba` | el archivo queda en la rama (da 200), o se quita solo de `beta` y `beta-prueba` sigue publicándolo |
| 4 | Con `SW_RESPALDO=false` no aparecen «Tu respaldo ›», `ob_join` ni `sy_install`, a 320/360/390 px, de día y de noche, en ES y EN | el interruptor esconde la fila pero deja `ob_join`, o `sy_install` sigue visible |
| 4b | **El respaldo apagado no sube nada.** Con `SW_RESPALDO=false` y un `SY` válido ya guardado en `localStorage` (como un teléfono de `beta-prueba` con v7.56): cargar, anotar un pago, mandar `visibilitychange` y `online`, esperar 5 s. **Cero pedidos** a una URL con `/api/sync`, y la clave guardada queda igual que antes. **Segunda parte, «Borrar todo»:** con la misma clave guardada, Ajustes → «Borrar todo» y confirmar; después, `localStorage` **ya no tiene** la clave guardada del respaldo (`SYNC_KEY`) y sigue sin salir ningún pedido a `/api/sync` (esta parte pasa con v7.56, que no tiene guard: es un **control**, y solo se ve fallar con la mutación de la última columna). En la misma corrida, el control: con el respaldo encendido (`window.HC_RESPALDO=true`, ver «Pruebas que necesitan el respaldo encendido») y el mismo `SY`, el pedido de la primera parte sí sale (si no sale, la prueba no puede fallar). Falla con v7.56 más solo el interruptor de la fila | `syncNow()` o `syncSoon()` siguen leyendo `SY` con la bandera en false: la fila se esconde y el motor sigue subiendo; o se le pone un guard a `syncSave()` con la bandera y «Borrar todo» deja la clave vieja (el día que vuelva el respaldo, ese teléfono se reconectaría a su bóveda y subiría el estado vacío) |
| 5 | Respaldo de v7.16 en la versión que va a `beta`: dos archivos de `main` (datos de ejemplo y bienvenida) entran con «Restaurar», 0 campos distintos, mismos totales, horas y plan, y recargar da lo mismo. Hecho el 6 oct en Chromium con v7.56. Se repite con cada versión que va a `beta` | un archivo no entra, o un total, las horas o el plan difieren del archivo |
| 6 | `beta--…` **y `beta-prueba--…`** responden con `x-robots-tag: noindex`. El `netlify.toml` de `beta-prueba` lo lleva (commit propio de v7.57: `[[headers]]`, `for = "/*"` y, **debajo, `[headers.values]` con `X-Robots-Tag = "noindex"`**. Sin `[headers.values]` la regla se descarta **sin error**: se comprobó leyendo el código de `@netlify/headers-parser` 10.1.1 (`lib/normalize.js`: si falta `values`, el encabezado se tira); contra Netlify real: no comprobado) y `beta` lo trae de ahí, sin paso aparte. Hoy `beta-prueba--…` **no** lo devuelve (medido el 6 oct); esa es la falla que se ve antes de agregarlo. Ese cambio **no puede llegar a `main`** (ver «Antes de pasar cualquier cosa a `main`») | cualquiera de las dos páginas sale sin `noindex` (también si al `netlify.toml` le falta `[headers.values]`: la regla se descarta sin error), o el `noindex` está solo en el `netlify.toml` de `beta` (sería un paso aparte que `beta-prueba` no probó) |
| 7 | **En el iPhone de Wilmer, con `beta-prueba`** (nunca en `nacatamal.netlify.app`, que puede tener sus datos): instalar; abrir sin internet; que suba de versión sola; atrás con el gesto; medir la primera apertura en 4G; y lo de v7.57 (6, 7, 10, la tira de 4, T4c, T4d) | solo la hace una persona; no se simula |

**No comprobado**
- Que en la nube producción mande el contexto `production`. `main` (v7.16) no tiene la función: el GET del 6 oct dio 404 con la página de Netlify, sin el encabezado. Si no llegara, producción abriría `boveda-prueba`: nadie vería su respaldo y nada se mezclaría.
- `beta--…` no existe todavía: su GET y su `noindex` no se hicieron.
- Que `boveda-beta` esté vacía durante la beta (no se puede mirar desde acá): la 4b prueba solo que ningún teléfono sube, y solo desde v7.61 (el interruptor). Entre v7.57 y v7.60 lo único que lo impide es la regla de trabajo de «El respaldo en la beta».
- Qué hace un teléfono con un `SY` guardado cuando el respaldo vuelva (ver «El respaldo en la beta»).
- Que un deploy de rama gaste créditos. Los menús y las páginas de Netlify no abrieron desde acá.

---

#### U2 · «Ya pagué» con el interés del mes (cierra el punto «Ya pagué con intereses en 0» de 6e5 D)

**Decidido (Wilmer, 6 oct): opción A.** «Intereses incluidos» (`pInt`, `f_interest`) arranca con el interés calculado, no con 0. Una línea manda al estado de cuenta (tarjeta) o al comprobante (préstamo). El texto `pay_int_over` quedó corregido: «Este pago no alcanza para los intereses del mes (unos {interest}). Si no pagás más este mes, la deuda sube.» La hoja no cambia de forma. **U2 solo toca la hoja «Ya pagué».** No cambia el aviso de Deudas (`plan_under`, v7.9: «…son más que tu pago: así la deuda crece»): el otro punto de 6e5 D, «Pago exactamente igual a intereses», que es de ese aviso, sigue abierto.

**Regla de cálculo**
1. **Interés del mes** = saldo al inicio del mes × tasa ÷ 1200, redondeado a la unidad que la app muestra y guarda en el campo: **colones (₡), al colón entero (`Math.round`); toda otra moneda de la lista de Ajustes (`$`, `€`, `£`, `MX$`; `index.html:2560`), al céntimo (`cents()`)**. Es la cuenta que hace `simulate` en su mes 1, pero `simulate` redondea siempre al céntimo: en colones difieren hasta ₡0,5 por deuda y por mes; en las demás monedas coinciden. Ejemplo: ₡1,234,560 al 18,5 % da ₡19,033 (antes de redondear, 19,032.8); US$1,234.56 al 18,5 % da US$19.03, y con `€`, `£` o `MX$` el mismo número.
   **Saldo al inicio del mes.** El mes es el de la **fecha del pago tal como la guarda `payConfirm`**, o sea `okDate($('pDate').value)` (`index.html:2048` en v7.56), **no** el valor crudo del campo. El campo tiene `max` hoy, pero eso no alcanza: `okDate` existe justo porque el campo de fecha de iPhone se puede borrar (lo dice el comentario de `index.html:2045`) y porque una fecha futura se puede tipear, y en los dos casos devuelve **hoy**. **Con la fecha vacía o futura, el mes es el de hoy** y el saldo de inicio es el de `monthStart()`. Armarlo con el valor crudo falla en los dos casos: con la fecha vacía, `p.date >= ym + '-01'` queda `>= '-01'` y suma **todos** los pagos de la deuda (saldo de más), y el `startsWith('')` de la regla 2 resta **todo** el interés ya anotado (el campo queda en 0 con `pay_int_done` sin motivo); con una fecha futura de otro mes, no suma los pagos de este mes y el saldo de inicio sale de menos. Saldo = saldo de la deuda hoy + el capital (`principalOf`) de todos sus pagos regulares (no «extra») con fecha **desde el día 1 de ese mes hasta hoy**. Para el mes de hoy es lo mismo que `monthStart()`; para un mes pasado `monthStart()` no sirve (solo mira el mes de hoy), y se necesita la versión que recibe el mes.
   **Ojo, no es `monthRegular(d, mes)`.** `monthRegular(d, ym)` (`index.html:1492` en v7.56) ya recibe el mes, pero devuelve **solo los pagos de ese mes**. Para un mes pasado, los pagos de los meses que vinieron después también bajaron el saldo de hoy y hay que devolverlos: se suman los pagos regulares de esa deuda con `p.date >= ym + '-01'` (texto ISO), sin tope por arriba. Quien usara `monthRegular(d, mes)` dejaría afuera los de después y el saldo de inicio saldría de menos.
   Ejemplo 1 (hoy 3 oct, saldo de hoy ₡620,000, un pago regular del 20 de setiembre de ₡100,000, todo capital): un pago con fecha de setiembre usa ₡720,000 (620,000 + 100,000), o sea ₡21,600 de interés al 36 %; uno de octubre usa ₡620,000, o sea ₡18,600.
   Ejemplo 2 (lo que separa las dos cuentas; mismo día, mismo saldo y tasa, **dos** pagos regulares todo capital: el del 20 de setiembre de ₡100,000 y el del 2 de octubre de ₡20,000): un pago con fecha 25 de setiembre usa ₡740,000 (620,000 + 100,000 + 20,000), o sea **₡22,200**; con `monthRegular(d, '2026-09')` usaría ₡720,000 y daría ₡21,600, que es el error. Uno de octubre usa ₡640,000 (620,000 + 20,000), o sea ₡19,200.
2. **Pendiente de interés** = interés del mes (regla 1) menos la suma de `interest` de los pagos regulares de **esa deuda y ese mes** (el de la fecha elegida, pasada por `okDate`: regla 1), sin bajar de 0. Con dos pagos por quincena, el interés queda repartido: ni se cuenta dos veces ni se pierde.
   **Son dos pendientes distintos, con dos fórmulas** (no se mezclan): (a) el **pendiente de interés** de arriba, que llena el campo; (b) **lo que falta del pago del mes** (6l S, «Pago a medias» y D1) = lo que el plan le da a esa deuda este mes menos la suma de `total` de sus pagos regulares del mes, sin bajar de 0. En v7.56, `monthPayments()` (`index.html:1499-1507`) usa `p.total` (`paidR`) solo para quitar lo pagado del presupuesto que reparte entre las otras deudas; a una deuda con **cualquier** pago regular del mes la cierra con `amount:paidR[i]` (lo que se pagó) y **no calcula lo que le falta**. Calcular (b) lo trae «Pago a medias» de 6l S (P6) y D1, con esa misma resta de `total`; P6 está marcado «(espera)» en 6l S y D1 «por confirmar» en 6l O, y el Orden los pone en v7.59. **(b) no es trabajo de U2:** U2 no lo cambia ni lo construye, y lo que dependa de (b) (el párrafo «Con 6l S» y la prueba 14) depende de que P6 y D1 entren.
3. **Disponible** = total − póliza. Lo que trae el campo y la línea que sale:

   | Caso | Campo | Capital | Línea |
   |---|---|---|---|
   | disponible ≤ 0 (total vacío, 0 o menor que la póliza; **esta fila se mira primero**) | 0 | 0 | `pay_hint`, con `pay_bad` cuando el total no cubre la póliza (como hoy) |
   | pendiente = 0, con interés del mes mayor que 0 | 0 | todo el disponible | `pay_int_done` |
   | disponible > pendiente > 0 | pendiente | disponible − pendiente | `pay_int_est_*` |
   | disponible = pendiente > 0 | pendiente | 0 | `pay_int_eq` |
   | disponible < pendiente | disponible | 0 | `pay_int_over` |

   - **Disponible ≤ 0:** no hay nada que repartir. Sin esa fila, leída tal cual, la tabla da un campo negativo (que `num()` lee como positivo: pierde el signo) o capital negativo, y `pay_int_over` sobre una hoja que la persona acaba de vaciar. El campo se queda en 0 y la hoja queda como hoy; no cambia `pay_bad`. **Hueco que cierra este spec** (prueba 22); se veta si no gusta.
   - En `pay_int_over`, `{interest}` es el interés del mes (regla 1). El saldo no sube (igual que hoy). **Aquí la app y el motor se separan a propósito:** el motor sí haría crecer la deuda, y el banco también. El texto lo dice.
   - **La tabla compara con el pendiente (regla 2), no con el interés del mes.** Con un solo pago en el mes son lo mismo; con dos pagos (quincena) no. Por eso los dos textos de comparación se leen así:
     - `pay_int_eq` habla de **los intereses que faltan** este mes. Si dijera «los intereses del mes», un segundo pago de ₡3,600 (de ₡18,600, con ₡15,000 ya anotados) mostraría «Este pago es igual a los intereses del mes», que es falso. Este texto no lo decidió Wilmer; lo escribe este spec.
     - `pay_int_over` dice «los intereses del mes» (texto decidido por Wilmer, no se cambia). **Sigue siendo verdadero** también con pagos anteriores: disponible < pendiente ≤ interés del mes, así que el mes no queda cubierto, y «Si no pagás más este mes» cuenta lo ya pagado.
     - **Desajuste que se acepta:** en esos casos `{interest}` muestra el interés del mes entero (₡18,600) mientras el campo muestra lo que falta (por ejemplo ₡2,000 o ₡3,600). Se mira en la beta. Si Wilmer prefiere que `pay_int_over` también hable de lo que falta, es un cambio de texto suyo.
   - En `pay_int_done`, `{date}` es la fecha del último pago regular de esa deuda en ese mes, dada con `t('date_dm',{day,month})` (ya existe). **La app dice «28 de septiembre», no «28 de setiembre»:** `month_names` trae «septiembre» (`index.html:856`), y «setiembre o septiembre» sigue sin decidirse (ESTADO). En inglés, «September 28». Las pruebas arman la fecha esperada con `t('date_dm')`, no con una palabra escrita a mano. En este bloque «setiembre» solo aparece en las fechas de los escenarios, no en lo que la app muestra.
4. **Si la persona escribió en el campo**, la app no lo vuelve a tocar (`edited()`). Cuando la app lo cambia (por el tope, la fecha o el monto), actualiza también `defaultValue`, para que `edited()` no crea que lo escribió la persona.
5. **Cambiar la fecha** a otro mes recalcula el campo si no fue editado, con el saldo de inicio **de ese mes** (regla 1) y los intereses ya anotados **en ese mes** (regla 2). «Ese mes» sale de `okDate` (regla 1): si la persona borra la fecha o tipea una futura, el campo se recalcula con el mes de hoy. Hoy `pDate` no tiene escucha: es trabajo nuevo.
6. **Por tipo:** tarjeta, un campo (`pay_int_est_card`). Préstamo, interés calculado más la póliza guardada `d.ins` (`pay_int_est_loan`). Compra a cuotas: sin campo, sin cambios.
7. **Tasa que no se sabe:**
   - «No la sé» (`aprUnknown`) usa **la tasa que la deuda guardó al crearse (`d.apr`)**, que es la misma que usa el motor: al crearla se guarda `capRate()` de ese día (`unk?capRate():num('wApr')`, `index.html:2154`), o sea 36,48 % en colones y 30,11 % en dólares (`RATE_CAP`). Sale con `pay_int_est_guess`. **«Ya pagué» no llama `capRate()` en vivo:** si lo hiciera, al cambiar de moneda o al actualizar el tope en enero de 2027 el interés del campo dejaría de coincidir con el del motor (prueba 19), con la prueba 4 y con el «{apr}% (el máximo legal)» que muestra la hoja de la deuda (`dv_apr_guess`, también de `d.apr`).
   - La deuda de la bienvenida usa su 20 % supuesto (`pay_int_est_assumed`). Ahí nadie le preguntó la tasa: no se puede decir «porque no sabés tu tasa».
   - **Dos cosas se llaman `aprAssumed`, y no son lo mismo.** El **campo** `d.aprAssumed` (`true` solo en la deuda de la bienvenida, `index.html:1547`) y la **función** `aprAssumed(d)` (l. 2112), que además es verdadera para `d.aprUnknown` (devuelve `!!d.aprUnknown || …`). **El orden es: primero `d.aprUnknown` → `pay_int_est_guess`; después, ya descartado «No la sé», el campo `d.aprAssumed` → `pay_int_est_assumed`.** La función se puede usar en el segundo paso (cubre además los datos viejos sin el campo: `isOnbDebt(d)&&d.apr===20`), pero **nunca antes** de revisar `aprUnknown`: con la función primero, «No la sé» saldría con `pay_int_est_assumed` («una tasa que supusimos») en vez de `pay_int_est_guess` («porque no sabés tu tasa»), con la misma tasa guardada (la prueba 4 lo ve).
   - Se agrega `RATE_CAP_HASTA='2026-12-31'` junto a `RATE_CAP`. **Actualizar en enero de 2027.**
   - Tasa 0 %: el interés es 0, el campo arranca en 0 y la hoja queda como hoy (`pay_hint`).
8. **Una sola línea:** cuando hay interés calculado, `pay_int_est_*` reemplaza a `pay_hint`. No se suman.
9. «Me cayó plata extra» no cambia: interés 0. **Los pagos viejos no se recalculan:** saldos, horas y stickers ya ganados quedan igual. **Deshacer** sigue devolviendo `principalOf(pago)`, exacto.
10. **Dos teléfonos con la misma deuda en el mismo mes**, antes de que llegue el pago del otro: el interés se cuenta dos veces. Se acepta en la beta (el respaldo va escondido, U1). Límite conocido.
11. **Con 6l S (v7.59), si P6 y D1 entran** (lo que falta del pago del mes es de 6l S, no de U2: regla 2, (b)):
    - **Pago a medias:** con dos pagos a medias el mismo mes, el segundo trae solo el interés que falta (regla 2, (a)). **Lo que falta del pago del mes** se calcula con la regla 2, (b): con el `total` de los pagos, no con el capital ni con el interés. Ejemplo: plan de la tarjeta ₡140,000 (₡18,600 de interés más ₡121,400 de capital), pagados ₡140,000 de una vez: faltan ₡0 (si se restara solo el capital, quedarían ₡18,600 pendientes, que es el error).
    - **D1** (pago a la deuda de la bienvenida antes de armar el plan): el campo trae el interés al 20 % y sale `pay_int_est_assumed`; «cuánto falta del pago del mes» se calcula con el total pagado, como dice D1 («después de restar lo pagado»), igual que arriba.

**Lo que hay que decir con honestidad:** el cálculo no calza exacto con el estado de cuenta.
- BAC cuenta por días entre el corte y el pago. Con el folleto de BAC (versión 9), la app da un 6–9 % de más. No comprobado con un estado de cuenta real.
- Si se paga solo el mínimo, BAC cobra además un 1 % sobre el saldo financiado. Sobre qué saldo lo cobra: no comprobado.
- Ejemplo (Tarjeta BAC ₡620,000 al 36 % anual, 3 % al mes, mínimo ₡55,500; 12 meses pagando solo el mínimo): **v7.56 la deja en ₡0**, porque el campo de intereses arranca en 0 y cada ₡55,500 baja el saldo entero; **con U2 la app la deja en ₡96,314**, que es lo que todavía se debe (cada mes, saldo × 1,03 − ₡55,500, con el interés redondeado al colón); **con el cargo del 1 % que BAC suma si se paga solo el mínimo, la cuenta da ₡158,709** (saldo × 1,04 − ₡55,500 cada mes, también redondeado al colón). La app no calcula ese 1 %: U2 no lo suma. Es nuestro cálculo con el folleto, no un estado de cuenta.
- Por eso los textos dicen «calculado» y mandan al estado de cuenta o al comprobante, nunca «exacto». El comprobante de una tarjeta no desglosa intereses.
- **Supuesto:** el saldo anotado es el de antes de cobrar el interés del mes que viene (así lo trata el motor). Si ya trae el interés del corte, restarlo otra vez cuenta menos avance del real: la app queda del lado prudente. Se pregunta en la beta.

**Ejemplo** (datos de ejemplo): Tarjeta BAC ₡620,000 al 36 % → interés ₡18,600; con los ₡140,000 del plan bajan ₡121,400. Carro ₡9,200,000 al 11,5 % → ₡88,167, más la póliza de ₡18,000.

**Textos**

| Clave | Español | English |
|---|---|---|
| `pay_int_est_card` | Calculado con tu tasa ({apr} %). Si tu estado de cuenta dice otro número, cambialo. | Worked out with your rate ({apr}%). If your statement shows a different number, change it. |
| `pay_int_est_loan` | Calculado con tu tasa ({apr} %). Si tu comprobante dice otro número, cambialo. | Worked out with your rate ({apr}%). If your receipt shows a different number, change it. |
| `pay_int_est_guess` | Calculado con {apr} % porque no sabés tu tasa. Buscala en tu estado de cuenta o en tu comprobante. | Worked out at {apr}% because you don't know your rate. Look for it on your statement or receipt. |
| `pay_int_est_assumed` | Calculado con {apr} %, una tasa que supusimos. Buscá la tuya en tu estado de cuenta o en tu comprobante. | Worked out at {apr}%, a rate we assumed. Look for yours on your statement or receipt. |
| `pay_int_done` | Los intereses de este mes ya están en tu pago del {date}. | This month's interest is already in your payment on {date}. |
| `pay_int_eq` | Este pago cubre justo los intereses que faltan este mes: la deuda no baja. | This payment exactly covers the interest still due this month: the debt doesn't go down. |
| `pay_int_over` | Este pago no alcanza para los intereses del mes (unos {interest}). Si no pagás más este mes, la deuda sube. | This payment doesn't cover this month's interest (about {interest}). If you don't pay more this month, the debt goes up. |

**Cómo sale `{apr}`:** es `esc(d.apr)`, el número tal como lo guarda la deuda y como ya lo muestran `dv_apr_v` y `min_mo_card` (`index.html:1630`, `2065`): **con punto decimal en los dos idiomas** y sin ceros de más («36.48», «18.5», «20»), no «36,48» ni «18,5». Las pruebas 4 y 21 buscan esos números con punto. (Los «36,48 %» y «18,5 %» de la prosa de este bloque son solo cómo se escriben aquí.) No se agrega ningún formato nuevo de números: elegir la forma de los números es el «ajuste a futuro» de 6l M.

`pay_int_est_guess` y `pay_int_est_assumed` **no se separan por tipo** y dicen «estado de cuenta o comprobante» a propósito: «No la sé» puede ser una tarjeta (estado de cuenta) o un préstamo (comprobante), y la deuda de la bienvenida es de tipo préstamo (`type:'loan'`) aunque la persona la ve como «todas mis deudas». `pay_int_est_card` dice solo «estado de cuenta» y `pay_int_est_loan` solo «comprobante».

**Pruebas que tienen que poder fallar** (`pruebas/interestest.py`, con `assert` y reloj fijo). **No todas fallan con v7.56.** Las que fallan lo hacen porque el campo arranca en 0 o porque la clave de texto no existe. Las marcadas **(control)** pasan con v7.56, porque no hay nada que pisar o recalcular: solo se ven fallar con la mutación de la columna «Se rompe si…» (regla 12). Son la 3, la 9, la 12, la 13, la parte de `edited()` de la 10 (la 10 empieza comprobando que el campo traiga el tope, y eso sí falla con v7.56), la parte del Deshacer exacto de la 11 (la 11 empieza comprobando que el campo traiga el interés calculado, y eso sí falla con v7.56), la parte «D1 se reparte igual» de la 15 (la 15 empieza comprobando que el campo traiga el interés al 20 %, y eso sí falla) y la 22 (disponible ≤ 0).

**El valor del campo se lee con `num()`, no como texto.** Las pruebas que comparan lo que trae el campo (en esta tabla: 1, 2, 4, 5, 6, 8, 9, 10, 11, 14, 15, 19, 20 y 21; la 2 lee también `pIns`, y la 8 lee 20000) escriben «18600», «3600» o «19.03», pero con 6l M (v7.60, coma de miles al escribir) el mismo campo se ve «18,600». U2 se construye en v7.59, antes de M: la prueba escrita para v7.59 que compara el texto del campo se rompe sola en v7.60. Se lee con `await pg.evaluate("num('pInt')")` (`num()` quita las comas de miles y deja el decimal; el campo de intereses de los dólares trae «19.03»), y vale en las dos versiones.

| # | Qué comprueba | Se rompe si… |
|---|---|---|
| 1 | Tarjeta BAC: el campo trae 18600 y sale `pay_int_est_card`; la vista previa dice ₡121,400 con ₡140,000 | el campo arranca en 0, o el interés no se redondea |
| 2 | Carro: 88167 de interés, 18000 de póliza, sale `pay_int_est_loan` | la póliza no se suma, o se suma dos veces |
| 3 | Compra a cuotas: sin campo (control, no tiene que fallar) | aparece el campo |
| 4 | «No la sé»: con la tasa que la deuda guardó, «36.48» en colones y «30.11» en dólares (con punto, regla 7 y «Cómo sale `{apr}`»), con `pay_int_est_guess` (en tarjeta y en préstamo, el mismo texto); la deuda de la bienvenida usa «20» con `pay_int_est_assumed`. Cada caso pide su clave. **Tasa guardada, no en vivo:** una deuda «No la sé» creada en colones (`d.apr` 36.48) y después pasada a dólares en Ajustes sigue usando 36.48, y lo mismo si `RATE_CAP` cambia después de crearla; el interés del campo es el de la prueba 19 | «No la sé» usa 20, sale la clave del otro caso (por ejemplo, la función `aprAssumed(d)` se consulta antes que `d.aprUnknown` y «No la sé» sale con `pay_int_est_assumed`: regla 7), o «Ya pagué» llama `capRate()` en vivo (daría 30.11 tras el cambio de moneda) |
| 5 | Quincena (₡18,600 de interés): primer pago de ₡15,000 → campo 15000 con `pay_int_over`. Segundo pago del mismo mes, **tres casos**: de ₡30,000 → campo 3600 con `pay_int_est_card`; de ₡3,600 → campo 3600 con `pay_int_eq` (el pendiente, no el interés del mes: ni `pay_int_over` ni un texto que diga «los intereses del mes»); de ₡2,000 → campo 2000 con `pay_int_over` | el segundo pago no resta lo ya anotado (el interés se cuenta dos veces), o `pay_int_eq` se decide contra el interés del mes entero (con ₡3,600 saldría `pay_int_over`) |
| 6 | Segundo pago con el interés ya cubierto: campo 0 con `pay_int_done`. Cambiar la fecha a un mes sin pagos recalcula (el saldo de ese mes: prueba 20). **Fecha vacía y fecha futura tipeada** (regla 1; reloj en el 3 de octubre; la fecha se deja con `fill('#pDate', ...)`): **(a)** tarjeta de ₡620,000 al 36 % con un pago del 20 de setiembre que ya trae ₡21,600 de interés (total ₡121,600, capital ₡100,000) y ningún pago en octubre, en la hoja de un pago nuevo de ₡30,000: con la fecha vacía el campo trae **18600** con `pay_int_est_card`, no 0 con `pay_int_done`; **(b)** el primer pago de ₡15,000 del 2 de octubre de la prueba 5 (interés ₡15,000, capital 0) y, en la hoja de un pago de ₡30,000, la fecha futura `2026-11-15`: el campo trae **3600** (el mes de hoy), no 18600 (noviembre no tiene pagos). En los dos, el pago que se guarda queda con la fecha de hoy (`okDate`) | `pDate` queda sin escucha, o el mes se arma con el valor crudo del campo y no con `okDate` ((a) da 0 con `pay_int_done`; (b) da 18600) |
| 7 | Pago menor que el interés: capital 0, el saldo no cambia, el pago se puede guardar | el saldo sube, o no deja guardar |
| 8 | **Pago igual al interés:** deuda de ₡1,000,000 al 24 % (interés ₡20,000), pago de ₡20,000: capital 0, sale `pay_int_eq` y no `pay_int_over` | la comparación usa `<=` y sale `pay_int_over` |
| 9 | **(control)** La persona escribe 17,530 y después cambia el monto: el campo no vuelve al calculado | la app lo pisa siempre |
| 10 | **Primero, el tope en el campo:** deuda de ₡1,000,000 al 24 % (interés 20000); el pago pasa de ₡30,000 a ₡15,000 **sin que la persona toque el campo de intereses**, y el campo pasa de 20000 a 15000 (falla con v7.56, donde el campo no cambia nunca). Después, `edited('pInt')` sigue dando falso (**control** en esa parte: con v7.56 pasa solo porque el campo nunca cambia) | el tope escribe sin actualizar `defaultValue`, o no hay tope y el campo se queda en 20000 |
| 11 | Primero, el campo trae el interés calculado (falla con v7.56). Después, Deshacer de ese pago deja el saldo exacto, al céntimo **(control)** | Deshacer devuelve el total en vez de `principalOf` |
| 12 | **(control)** Al cargar el ejemplo, ningún pago guardado ni ningún saldo cambia | se recalculan pagos viejos |
| 13 | **(control)** «Me cayó plata extra» guarda el interés en 0 | el extra trae interés |
| 14 | **Dos fórmulas, cada una por separado** (regla 2 y 11). **La parte de «lo que falta del pago del mes» depende de P6 y D1 de 6l S, no de U2**; si no entran en v7.59, esa parte se omite diciéndolo en lo que imprime («omitido: P6 en espera») y no se relaja ningún `assert`; la parte del interés (campo 3600 y 0 de interés pendiente) es de U2 y corre siempre. Tarjeta ₡620,000 al 36 %, plan ₡140,000; primer pago ₡15,000 y segundo ₡30,000 el mismo mes: el segundo trae 3600 de interés; **lo que falta del pago del mes** es ₡95,000 (140,000 − 45,000, con el `total` de los dos); **lo que falta de interés** es 0 (18,600 − 15,000 − 3,600). Con ₡140,000 pagados de una vez (₡18,600 de interés y ₡121,400 de capital), faltan ₡0 | lo que falta del mes se calcula con el capital (daría ₡113,600 en el primer caso y ₡18,600 en el último), o el pendiente de interés se calcula con el `total` |
| 15 | D1 con interés (solo si D1 de 6l S entra en v7.59): un pago a «Todas mis deudas» antes de armar el plan trae el interés al 20 % y D1 se reparte igual que sin U2 (**control** en esa parte) | el interés cambia la cuenta de «cuánto falta» |
| 16 | **Tope legal vencido:** la prueba falla si la fecha de hoy pasa `RATE_CAP_HASTA`; se ve fallar con el reloj fijo en 2027-01-01 | se actualiza `RATE_CAP` y se olvida la fecha, o al revés |
| 17 | `pay_int_over` dice «Si no pagás más este mes»; no afirma que la deuda sube sin esa condición | el texto vuelve a decir «la deuda sube» a secas |
| 18 | Las líneas nuevas caben a 320/360/390 px, de día y de noche, **en español y en inglés** (ESTADO §7b, 5 oct: «las medidas de diseño corren en los dos idiomas»). `margenestest` y `botonestest` hoy miden solo en español (no tienen idioma): se corren también en inglés, o una prueba propia mide estas líneas en los dos. Paridad ES/EN con los mismos marcadores `{apr}`, `{date}`, `{interest}` | un renglón se sale (también solo en inglés), o falta un marcador en inglés |
| 19 | **`mathcheck.py`:** se agrega `est_interest(balance, apr, cur)`, escrito desde este spec, con `x = balance*apr/1200` (regla 1): **en colones `floor(x+0.5)`; en las demás monedas `cents(x)=floor(x*100+0.5)/100`, el que `mathcheck.py` ya trae (l. 7). No el `round()` de Python:** redondea las mitades al par (`round(12344.5)` da 12344 y `round(2.675, 2)` da 2.67) y la app da 12345 (`Math.round`) y 2.68 (`cents()`, `index.html:1420`). Caso nuevo: anotar cada fila de «Pagos de este mes» sin tocar la hoja deja los saldos del mes 1 de la reimplementación, con ±₡1 en colones y exactos al céntimo en dólares. Excluye los pagos iguales o menores que el interés (regla 3). **Empates:** un caso fijo, **sin** la tolerancia de ±₡1, con ₡123,450 al 12 % (x = 1234.5): el campo trae 1235 y `est_interest` da 1235 (con `round()` de Python daría 1234). En dólares, **los empates exactos de medio céntimo se descartan al generar los casos** (`abs(x*100 - floor(x*100) - 0.5) < 1e-6`), porque ni siquiera la app y `mathcheck.cents` redondean igual en ellos (US$100.50 al 12 %, x = 1.005: la app 1.01, `mathcheck.cents` 1.00; y la app misma da 2.17 con US$72.50 al 36 %, x = 2.175, aunque medio céntimo exacto subiría a 2.18; medidos en node el 6 oct, es el flotante). El motor no cambia: las 240 + 400 comparaciones siguen igual | la reimplementación usa `floor` sin el `+0.5`, o `round()` de Python (cae en el caso fijo del empate), o el interés sale del saldo final |
| 20 | **Saldo de un mes pasado** (regla 1). **Caso A:** hoy 3 oct, saldo de hoy ₡620,000 al 36 %, un pago regular del 20 de setiembre de ₡100,000 todo capital (interés anotado 0): un pago nuevo con fecha 25 de setiembre trae 21600 (saldo de inicio ₡720,000); cambiar la fecha a octubre trae 18600 (₡620,000); volver a setiembre, 21600. Variante: si el pago del 20 de setiembre ya trae ₡21,600 de interés (total ₡121,600), un pago nuevo de setiembre trae 0 con `pay_int_done`. **Caso B (el que separa `monthRegular(d, mes)` de la regla; el caso A lo pasa con las dos):** mismo día, saldo y tasa, con **dos** pagos regulares todo capital, ₡100,000 el 20 de setiembre y ₡20,000 el 2 de octubre: un pago nuevo con fecha 25 de setiembre trae **22200** (saldo de inicio ₡740,000), no 21600; uno de octubre trae 19200 (₡640,000). **Caso C, fecha vacía y fecha futura tipeada** (regla 1; los datos del caso B): con `pDate` vacío el campo trae **19200** (el mes de hoy, saldo de inicio ₡640,000), no 22200 (el valor crudo suma todos los pagos: ₡740,000); con una fecha futura de otro mes tipeada (`2026-11-15`) trae **19200**, no 18600 (que sería el saldo de hoy sin devolver el pago del 2 de octubre) | se usa el saldo de hoy para cualquier mes (daría 18600 en setiembre), el campo no se recalcula al cambiar la fecha, o el saldo de inicio se arma con `monthRegular(d, mes)` y deja afuera los pagos de después (el caso B daría 21600 en setiembre; en octubre `monthRegular` ya da lo correcto, 19200, así que la falla se ve solo en setiembre), o el mes sale del valor crudo de `pDate` y no de `okDate` (el caso C da 22200 con la fecha vacía y 18600 con la futura) |
| 21 | **Redondeo por moneda** (regla 1). Con colones, ₡1,234,560 al 18,5 % da 19033 y la línea dice «18.5»; con dólares, US$1,234.56 al 18,5 % da 19.03 (no 19). Lo mismo con `€`, `£` y `MX$`: 19.03 (toda moneda distinta de ₡ va al céntimo) | el interés en dólares (o en otra moneda que no sea ₡) se redondea al entero, o solo `$` va al céntimo |
| 22 | **(control) Disponible ≤ 0** (regla 3): préstamo con póliza de ₡18,000 y total de ₡10,000 (disponible −₡8,000), total vacío y total 0: el campo trae 0 (nunca negativo), no sale `pay_int_over` ni `pay_int_done`, y la línea es `pay_hint` (con `pay_bad` cuando el total no cubre la póliza). Pasa con v7.56 (el campo siempre es 0): solo se ve fallar con la mutación | falta la fila de «disponible ≤ 0» y el campo sale negativo, o sale `pay_int_over` con la hoja recién vaciada |

**Pruebas que se rompen y se actualizan a propósito (en el mismo commit, ESTADO §7b del 3 y 5 oct).** Con el campo trayendo el interés calculado, un pago que escribe `pTotal` y no toca `pInt` ya no baja el saldo por el total: baja por el capital, y cambian saldos, horas, Deshacer y stickers en muchas pruebas. La lista exacta sale de esta búsqueda desde la raíz del repo (a 6 oct, sobre v7.56: 24 archivos; el mismo patrón que usa U6); se repite antes de construir:

```
grep -rlE "pTotal|pInt|pay-confirm" --include=*.py pruebas
```

Cada una, en el mismo commit que el cambio: o escribe el interés que espera en `pInt` (`0` si lo que quiere es «todo a capital»), o espera el interés calculado. No se deja un número viejo sin explicar ni se relaja un `assert` para que pase. Entre ellas están `invariantes`, `hoytest`, `v725test`, `campostest` (pagos imposibles y Deshacer exacto), `achtest`, `stktest`, `syncfix`, `cuotastest` y las de `pruebas/v751/`; cuáles fallan de verdad no se midió: sale de correr la suite después de construir. Si las 24 siguen en verde sin tocar ninguna, hay que mirar por qué: puede que el campo nuevo no haya entrado.

**No comprobado**
- Contra un estado de cuenta real (ninguno se vio). El 6–9 % de BAC y el cargo del 1 % salen del folleto.
- La tasa tope en la fuente oficial: el cuadro 5508 del BCCR no abrió desde acá. Cuatro medios coinciden (36,48 % y 30,11 %, II semestre 2026). **Wilmer lo mira desde su teléfono antes de construir U2.**
- Que el saldo anotado sea el de antes del interés del corte.
- iPhone y personas.

---

#### U3 · No perder datos

**Decidido (Wilmer, 6 oct):** la bienvenida **no** pide instalar; una tarjeta en Hoy invita a ponerla en el inicio y otra recuerda guardar una copia cada 30 días. Lo cambió después de su prueba en el iPhone: al abrir el ícono de la app instalada, «salieron mis números» (abrió como app, en pantalla completa, sin la barra de Safari).

**Lo que se sabe**
- **Prueba de Wilmer (6 oct):** en su iPhone, los datos de Safari **sí pasan** a la app instalada. Es una sola prueba, en un solo teléfono y una versión de iOS que no se anotó.
- Eso contradice lo que daban por hecho BITÁCORA (lección 14: «Safari y la app instalada son dos mundos») y `PLAN-PRUEBAS-BETA.md` l. 279 («la de Safari guarda los datos aparte»), y una frase de WebKit de 2020 (webkit.org/tracking-prevention, «the website data of home screen web applications is kept isolated from Safari»). **Se corrigen:** a BITÁCORA se le agrega una nota (solo se agrega) y la l. 279 deja de decir «guarda aparte».
- **Safari borra** todo lo que guarda la app después de 7 días de uso de Safari sin tocarla (WebKit, 2020). La app instalada no cuenta para esa regla: tiene su propio contador de días de uso (WebKit, 2020; **no comprobado**, ver «No comprobado» abajo). Es la razón de la tarjeta: «más seguros».
- `navigator.storage.persist()` ayuda, pero nadie dice que saque de la regla de 7 días. La app ya lo llama.
- iPhone no tiene botón de instalar (`beforeinstallprompt` no existe): hay que explicar los pasos. Android sí lo tiene.

**Reglas**
1. **Detección.** Instalada = `matchMedia('(display-mode: standalone)').matches || navigator.standalone === true`. iPhone = el agente dice `iPhone`. Android = el agente dice `Android`. **iPad no se detecta** (Safari de iPad se presenta como Mac): se acepta en la beta.
2. **Tarjeta «Ponela en tu inicio» (iPhone, no instalada, con una deuda o más):**
   - Sale desde la siguiente apertura después de terminar la bienvenida, nunca en la misma: **en la sesión (la carga) en que la terminó no sale; en la primera carga posterior, sí.** Alcanza una bandera en memoria. Que la persona arme el plan en esa misma sesión no la demora (regla 5: el `bkAt` del primer plan no cuenta como tarjeta atendida).
   - Va arriba en Hoy. «Cómo» abre una hoja con los pasos. «Ahora no» la esconde 7 días. **Con la tarjeta puesta, «Ya pagué» tiene que seguir visible a 320 px, sin desplazar** (ESTADO §9: la tarjeta del nombre ya empuja «Ya pagué» fuera de la pantalla a 320 la primera vez; esta no puede repetirlo. La del nombre sola ya lo hace, así que la prueba 10 corre sin ella). Si no cabe, la tarjeta va debajo del bloque de «Ya pagué», no encima; el botón no se achica ni se esconde. Lo mismo para la tarjeta de copia (regla 4). Prueba 10.
   - **No sale** si el agente es de Instagram, Facebook o de un navegador de iPhone que no es Safari: Chrome (`CriOS`), Firefox (`FxiOS`), Edge (`EdgiOS`) u Opera (`OPiOS`). **El filtro queda por prudencia; la razón escrita antes («desde ahí no se puede agregar a inicio») no se comprobó y WebKit dice lo contrario:** desde iOS 16.4, los navegadores de terceros pueden ofrecer «Agregar a inicio» en el menú Compartir si la app lo habilita (webkit.org/blog/13878, «third-party browsers can now offer their users the ability to add websites and web apps to the Home Screen»; leído el 6 oct con `curl`). Si Chrome, Firefox, Edge u Opera lo habilitan en el iPhone de la persona: **no comprobado**. Lo que sí sostiene el filtro es que lo anotado vive en el almacenamiento de cada navegador, así que pasarse a Safari dejaría los datos atrás (supuesto, no comprobado en iPhone). Firefox, Edge y Opera se tratan igual que `CriOS` sin haber comprobado nada de lo anterior. Para esos casos no hay texto hasta saber qué abre WhatsApp (prueba 2 de Wilmer). Mientras, la guía (U4) dice «abrila en Safari» antes de empezar.
   - **WhatsApp no se puede reconocer:** su vista se ve igual que Safari.
   - Si el ícono abre Safari (apagaron «Abrir como app web»), se trata como Safari.
3. **Android:** sin tarjeta hasta que llegue `beforeinstallprompt`. Entonces, al terminar Armá tu plan (ya en Hoy, sin recorrido, hoja ni confirmación abiertos: regla 5), sale una tarjeta con «Instalar» (usa el evento guardado; `prompt()` sirve una vez). «Ahora no» la esconde 30 días. `appinstalled` o el modo instalado la quitan. **Mecanismo de este spec, no decidido por Wilmer:** el momento (al terminar Armá tu plan) y los 30 días vienen de la opción B del borrador (`p3-datos.md`, tabla «Cuándo y cada cuánto»); la A que eligió Wilmer solo dice «la misma tarjeta, con botón «Instalar», si llegó `beforeinstallprompt`» y no fija ni el momento ni los días. **El `bkAt` que pone el primer plan en ese mismo momento (regla 4) no la demora** (regla 5): sin esa salvedad, esta tarjeta no saldría nunca.
4. **Tarjeta de copia en archivo:** sale cuando pasaron 30 días desde la última fecha entre `S.bkAt` y `nudge.bk`, con al menos una deuda. El botón «Guardar copia» baja el mismo archivo que «Descargar respaldo». «Ahora no» pone `nudge.bk` en hoy: la esconde 30 días. Cualquier descarga del respaldo, desde la tarjeta o desde Ajustes, pone **`bkAt` y `nudge.bk`** en hoy. La exportación de pagos (CSV) no cuenta.
   - **De dónde sale la primera fecha.** En `S` solo existe `planDone` (sí o no), no hay fecha del primer plan. Por eso `bkAt` no es solo «la última copia»: es **la fecha desde la que cuenta el recordatorio**. Se pone en hoy (a) cuando Armá tu plan termina por primera vez (`planDone` pasa a `true` y no hay `bkAt`) y (b) para quien ya había terminado el plan antes de esta versión, en la primera apertura en que se evalúa la tarjeta, con una deuda o más y sin datos de ejemplo; ese día no sale la tarjeta de copia. Con datos de ejemplo (`S.demo`) nunca se pone. **Esta fecha pone solo `bkAt`, no `nudge.bk`**: no cuenta como tarjeta atendida (regla 5).
   - Quien nunca bajó una copia queda con la fecha de su primer plan. Ninguna pantalla dice «tu última copia fue…», así que el nombre no se lee como una mentira. No hace falta ningún otro campo.
   - **A propósito:** quien termina la bienvenida y nunca termina Armá tu plan no recibe la tarjeta de copia, aunque tenga una deuda: antes del primer plan lo que hay en el teléfono son las respuestas de la bienvenida. Decisión de este spec, no de Wilmer. Costo: si esa persona agrega deudas y pagos sin armar el plan, no recibe el recordatorio. Alternativa simple, si Wilmer la prefiere: poner `bkAt` en la primera evaluación con una deuda o más, sin pedir el plan (la regla (b) ya lo hace para quien traía el plan hecho).
5. **Para no molestar:**
   - Una tarjeta por vez. Instalar gana sobre la copia.
   - Después de atender una tarjeta, no sale otra en 7 días. **Atender** es tocar «Ahora no» (pone `nudge.inst` o `nudge.bk`) o bajar el archivo (pone `nudge.bk`). La puerta mira la última fecha entre `nudge.inst` y `nudge.bk` y **no mira `bkAt`**: el `bkAt` del primer plan es solo el ancla del recordatorio de 30 días. Si la puerta lo contara, la tarjeta de Android no saldría nunca al terminar Armá tu plan (el plan acaba de poner `bkAt` en hoy) y la de iPhone se retrasaría 7 días después del primer plan, contra «siguiente apertura» (regla 2).
   - **Límite conocido:** como instalar gana, quien toca «Ahora no» en la de instalar cada vez que vuelve a salir (cada 7 días en iPhone) puede no ver nunca la de copia. Se mide en la beta; si pasa, decide Wilmer.
   - Nunca encima de la bienvenida a medias, de Armá tu plan, del recorrido, de una hoja o de una confirmación.
   - Nunca con datos de ejemplo.
6. **Estado nuevo:** `S.bkAt` (fecha desde la que cuenta el recordatorio de copia: la de la última copia descargada o, si nunca hubo, la del primer plan; regla 4) y `S.nudge = {inst, bk}` (`inst`: la fecha del «Ahora no» de la tarjeta de instalar; `bk`: la fecha en que se atendió la de copia, con «Ahora no» o con una descarga; regla 5).
   - **No van en `SH_KEYS`:** son de cada teléfono. Sí van en el archivo de respaldo.
   - `okFile` las valida: si no son una fecha ISO válida, se descartan. Una fecha rota no puede dar «NaN».
   - «Borrar todo» las borra.
7. **Prefijo `inst_`.** `ins_` ya significa «seguro» en el código (`wz_ins_h`, `pIns`, `d.ins`).
8. `sy_install` y la guía usan los mismos pasos que `inst_s1`–`inst_s3`. `sy_install` no se ve mientras `SW_RESPALDO=false` (U1); cuando el respaldo vuelva no puede haber dos textos distintos para lo mismo.
9. **Bajar el archivo desde la app instalada en iPhone:** sin comprobar. Si `<a download>` falla, se usa `navigator.share({files})`.

**Textos.** `inst_s1`–`inst_s3` son **provisionales**: se escribieron con los nombres de iOS de las fuentes, sin captura del iPhone de Wilmer (su prueba 3 no las trajo). Se copian tal como salen en su teléfono, en español y en inglés, y se prueban con `beta-prueba` antes de abrir la beta.

| Clave | Español | English |
|---|---|---|
| `inst_card` | Ponela en tu inicio para que tus datos estén más seguros. | Add it to your Home Screen to keep your data safer. |
| `inst_how` | Cómo | How |
| `inst_h` | Ponela en tu inicio | Add it to your Home Screen |
| `inst_b` | Así tus datos están más seguros. | Your data is safer that way. |
| `inst_s1` | 1. Tocá Compartir (o «···» y después Compartir). | 1. Tap Share (or “···”, then Share). |
| `inst_s2` | 2. Tocá «Agregar a inicio». | 2. Tap “Add to Home Screen”. |
| `inst_s3` | 3. Dejá encendido «Abrir como app web» y tocá Agregar. | 3. Keep “Open as Web App” on and tap Add. |
| `inst_card_and` | Instalala: abre más rápido. | Install it: it opens faster. |
| `inst_android` | Instalar | Install |
| `bk_card` | Guardá una copia de tus datos. | Save a copy of your data. |
| `bk_btn` | Guardar copia | Save copy |

Ya existen y se reusan: `name_later` («Ahora no» / «Not now») en las tarjetas y `sheet_ok` («Entendido» / «Got it») en la hoja.

**Pruebas que tienen que poder fallar.** **No todas fallan con v7.56.** Las que prueban que algo **sí sale** fallan con v7.56, que no tiene nada de esto. Las **negativas** (que algo **no** sale o no se guarda) pasan con v7.56 porque no existe la función: son la 2, la 8 y la 9, y la parte «descartar» de la 7. Esas solo se ven fallar con la mutación de «Se rompe si…», y cada una corre **junto a su caso positivo en la misma corrida** (la tarjeta sale con iPhone/Safari normal; `bkAt` existe antes de que «Borrar todo» lo borre), para que un «no sale» no pase solo porque la tarjeta nunca sale.

| # | Qué comprueba | Se rompe si… |
|---|---|---|
| 1 | Con agente de iPhone, sin `standalone` y con una deuda: **(a)** en la sesión en que se terminó la bienvenida no sale; en la primera carga posterior (recargar), sí. **(b)** Lo mismo si en esa misma sesión se terminó también Armá tu plan (`bkAt` puesto por el primer plan, regla 4): en esa sesión no sale, y en la primera carga posterior sí, sin esperar 7 días | sale en la misma sesión; o la puerta de 7 días cuenta el `bkAt` del primer plan (en (b) sale 7 días tarde) |
| 2 | **(negativa)** En la misma corrida, el caso positivo: agente de iPhone/Safari normal, sin `standalone`, con una deuda → la tarjeta sale. Y no sale con `standalone`, con agente de Android, con agente de Instagram, de Facebook, de Chrome (`CriOS`), de Firefox (`FxiOS`), de Edge (`EdgiOS`) ni de Opera (`OPiOS`) de iPhone, ni con un iPad que se presenta como Mac (control) | falta alguno de los filtros |
| 3 | «Ahora no» la esconde 7 días con reloj fijo: el día 6 no sale, el día 8 sí | esconde 30 días, o nada |
| 4 | Android con agente de Android en Chromium: sin `beforeinstallprompt` no hay tarjeta. Con el evento simulado: antes de terminar Armá tu plan no sale; **al terminar Armá tu plan por primera vez** (el paso que pone `bkAt`, regla 4) sale en esa misma vuelta a Hoy, sin esperar 7 días; «Instalar» llama `prompt()`; «Ahora no» la esconde 30 días (día 29 no, día 30 sí); `appinstalled` la quita | sale sin el evento, sale con el agente de iPhone, o la puerta de 7 días cuenta el `bkAt` del primer plan (la tarjeta no sale al terminar el plan) |
| 5 | La tarjeta de copia sale a los 30 días de `bkAt`, solo con una deuda o más (reloj fijo: el día 29 no sale y el 30 sí). **Primera fecha (regla 4):** (a) terminar Armá tu plan por primera vez, sin `bkAt`, lo deja en hoy y ese día no sale la tarjeta; (b) un `S` con el plan ya hecho y sin `bkAt` lo recibe en la primera evaluación y tampoco sale ese día; (c) con datos de ejemplo no se pone. Después de «Guardar copia», `bkAt` y `nudge.bk` son hoy y se baja el archivo; «Descargar respaldo» de Ajustes también los pone. «Ahora no» en la tarjeta de copia el día 30 pone `nudge.bk` y la esconde hasta el día 60 (día 59 no, día 60 sí). **El `bkAt` del primer plan no cuenta como tarjeta atendida** (regla 5): con solo ese `bkAt`, la tarjeta de instalar no espera 7 días (es la parte de las pruebas 1(b) y 4) | sale sin deudas, `bkAt` o `nudge.bk` no se actualizan, o nunca se pone la primera fecha (la tarjeta no sale jamás para quien no bajó una copia) |
| 6 | Nunca dos tarjetas a la vez, ni dos en la misma semana: con las dos pendientes sale la de instalar y la de copia espera 7 días contados desde el «Ahora no» de la de instalar (`nudge.inst`), no desde `bkAt`. Con datos de ejemplo no sale ninguna. Con la bienvenida a medias, Armá tu plan, el recorrido, una hoja o una confirmación abiertos, tampoco | salen dos, o aparece encima de una hoja |
| 7 | Un archivo con `bkAt:"no es fecha"` o `nudge` roto entra sin «NaN» y sin caerse; esos valores se descartan. En la misma corrida, un archivo con `bkAt` válido lo conserva | `okFile` no los valida |
| 8 | **(negativa)** Un paquete de otro teléfono no trae `bkAt` ni `nudge` (`synctest`, servidor local), con `bkAt` y `nudge` puestos en el teléfono que sube | se agregan a `SH_KEYS` |
| 9 | **(negativa)** Con `bkAt` y `nudge` puestos, «Borrar todo» los deja ausentes | `reset` no los borra |
| 10 | Todo cabe a 320/360/390 px, de día y de noche, **en español y en inglés** (ESTADO §7b, 5 oct; `margenestest` y `botonestest` hoy miden solo en español, así que se corren también en inglés o se mide con una prueba propia). **«Ya pagué» visible a 320 px (320×568), sin desplazar, con la tarjeta de instalar puesta y, por separado, con la de copia**, ambas **sin la tarjeta del nombre** (`S.nameAsked` en true: `nameCard` sale con `!S.name&&!S.nameAsked`, `index.html:1572`); la del nombre sola ya empuja «Ya pagué» fuera de la pantalla a 320 (error conocido, ESTADO §9), así que esa combinación ni se pide ni se prueba aquí; en la misma corrida, el control sin tarjeta, donde «Ya pagué» también está visible, para que no pase solo porque nunca estuvo a la vista. Paridad ES/EN. Ninguna clave nueva empieza con `ins_` | se usa `ins_`, un texto se sale solo en inglés, o la tarjeta empuja «Ya pagué» fuera de la pantalla a 320 |
| 11 | **En el iPhone de Wilmer, con `beta-prueba`:** los pasos de `inst_s1`–`inst_s3` con los nombres reales de los botones, en español y en inglés; `persisted()` en Safari y en la app instalada; mandarse el enlace por WhatsApp y tocarlo (¿abre Safari o se queda en WhatsApp?); bajar y restaurar el archivo desde la app instalada | solo la hace una persona |
| 12 | **En un Android prestado (ensayo):** abrir desde WhatsApp, instalar y «Contanos» | solo la hace una persona |

**No comprobado**
- **Que «más seguros» sea verdad.** La tarjeta lo promete y se apoya en que la app instalada tiene su propio contador de 7 días (WebKit, 2020). Esa es la misma frase de WebKit de 2020 que la prueba de Wilmer contradijo en parte (los datos de Safari sí pasaron a la instalada). No se comprobó que la instalada quede fuera de la regla de borrado de 7 días de Safari, ni en el iPhone de Wilmer ni en otro. Si no fuera así, la tarjeta promete algo que no cumple: se mira con `persisted()` y con el tiempo (prueba 11).
- **Por qué se filtra Chrome de iPhone (`CriOS`)** (regla 2). La razón de antes, «desde ahí no se puede agregar a inicio», no se comprobó y WebKit dice que desde iOS 16.4 los navegadores de terceros pueden ofrecerlo (leído el 6 oct). Si Chrome lo ofrece en el iPhone de la persona, y qué pasa con sus datos si se pasa a Safari: no comprobado. El filtro queda por prudencia.
- Qué pasa con Firefox, Edge y Opera de iPhone (`FxiOS`, `EdgiOS`, `OPiOS`): se tratan como Chrome sin haberlo comprobado (regla 2).
- Que «Ya pagué» quede visible a 320 px con la tarjeta puesta: se mide en Chromium (prueba 10), no en un iPhone.
- Que los datos pasen de Safari a la instalada en otro iPhone o en otro iOS (iOS 26/27), ni que sigan pasando con el tiempo. Se vio una vez.
- Qué navegador abre WhatsApp (prueba 2 de Wilmer, todavía no hecha).
- Los nombres de los botones en iOS 26/27 en español (la prueba 3 no trajo capturas).
- La detección de Instagram, Facebook y Chrome por agente.
- En Android, que la app instalada y Chrome compartan los datos (sin fuente primaria).
- Los 7 y 30 días de las tarjetas: criterio propio, sin estudio.

---

#### U4 · «Contanos», y la guía y la encuesta al día

**Decidido (Wilmer, 6 oct):** «Contanos» es una fila al final de Ajustes, **solo en la beta**, que abre WhatsApp con el mensaje escrito, al mismo número de la encuesta; la línea técnica con «·» (versión · pantalla · día/noche) se aprobó **como lista, no como frase** (excepción a la regla 7); la encuesta se recorta a 5 minutos; la guía y la encuesta quedan **solo en español** (la app sigue en ES y EN).

**Reglas**
- **La fila:** «Contanos ›» con la bajada «¿Algo no se entiende? Escribinos.», de última en Ajustes, debajo de «Más ›». Es una puerta como las demás (6l A F4). A 320 px cabe sin «Más abajo», con Ajustes a pantalla completa (T4d).
- **Solo en la beta:** la controla una constante `BETA=true`, no la dirección. **Antes de pasar cualquier cosa a `main`, `BETA=false`.**
- **La hoja trae:** la pregunta, un cuadro de texto, la línea técnica en gris con «Quitar esta línea», el botón «Abrir WhatsApp» y el botón «Copiar» (siempre visible).
- **Cómo se abre WhatsApp:** primero `whatsapp://send?phone=…&text=…`, con `wa.me` de respaldo. Cuál funciona desde la app instalada en iPhone y en Android: no comprobado. `fb_wa_note` no se publica hasta probarlo.
- **El número:** es el de `encuesta.html` (`PHONE`); no se copia en el spec. Vive en un solo lugar compartido, o una prueba compara los dos.
- **La línea técnica:** `Homecoming {versión} · {ancho} × {alto} · {día o noche}`. Nunca lleva montos, nombres, deudas, fechas de pagos ni el agente completo. Es una lista de datos con «·», no una frase armada. Datos que se proponen y esperan el sí de Wilmer: iPhone o Android, instalada o en el navegador, idioma y pestaña.
- **El mensaje:** el texto de la persona, una línea en blanco y la línea técnica (si no la quitó). Va a la URL con `encodeURIComponent`, y con `esc()` si alguna vez se muestra.
- **Tope de 1.000 caracteres** (criterio propio, sin fuente), con la sacudida. **La que ya existe no alcanza para este campo:** el cuadro del mensaje es un `<textarea maxlength="1000">`, y el manejador de `beforeinput` solo actúa con `tagName==='INPUT'` (`index.html:2686` en v7.56) y la animación es `input.shake` (l. 308, también en la regla de `prefers-reduced-motion`). Hay que extender las tres cosas a `TEXTAREA` (`textarea.shake` en el CSS y en el bloque de movimiento reducido); si no, el cuadro corta sin sacudir. Mientras se escribe, el borrador vive en una clave aparte de localStorage, fuera del respaldo y fuera de `S`. Se borra al tocar «Abrir WhatsApp» o «Copiar», y con «Borrar todo».
- **No es anónimo:** quien manda ve su WhatsApp abierto y Wilmer ve su nombre y su número. «No hace falta poner montos» lo dice; si la persona escribe uno, lo decidió ella.
- **`APP_V`:** constante nueva con la versión. Una prueba falla si no coincide con `CACHE` de `sw.js`.

**Textos**

| Clave | Español | English |
|---|---|---|
| `fb_door` | Contanos | Tell us |
| `fb_door_sub` | ¿Algo no se entiende? Escribinos. | Something unclear? Write to us. |
| `fb_h` | Contanos | Tell us |
| `fb_q` | ¿Qué no entendiste o qué te costó? ¿En qué pantalla fue? | What didn't make sense, or what was hard? On which screen? |
| `fb_hint` | Con tus palabras. No hace falta poner montos. | In your own words. No need to include amounts. |
| `fb_auto` | Con tu mensaje va esta línea: | This line goes with your message: |
| `fb_auto_off` | Quitar esta línea | Remove this line |
| `fb_wa` | Abrir WhatsApp | Open WhatsApp |
| `fb_copy` | Copiar | Copy |
| `fb_wa_note` | Lo revisás en WhatsApp y lo mandás vos. | You check it in WhatsApp and send it yourself. |
| `fb_copied` | Copiado. Pegalo donde querás. | Copied. Paste it wherever you like. |
| `fb_empty` | Escribí algo primero. | Write something first. |
| `fb_day` | día | day |
| `fb_night` | noche | night |

**Guía (`app/guia.html`).** Se aplica la lista G1–G18 de `docs/investigacion/2026-10-06/beta5/p4-contanos.md` §5, con estas correcciones:
- **G1:** «Tus números se quedan en tu teléfono. Solo sale lo que vos mandás.» Se quita «nadie más los ve».
- **G2:** «Respondé tres preguntas…» pasa a cuatro (U6).
- **G6:** «Si tenés una sola deuda con intereses, este paso no sale.»
- **G7:** «Son 4 pasos» pasa a 5.
- **G16:** sin la línea de «Tu respaldo»: esa fila no va en la beta (U1). Queda «Ajustes → Más» con «Descargar respaldo» y «Borrar todo y empezar de cero».
- **Instalar:** los mismos pasos que U3, y «abrila en Safari» antes de empezar (U3, regla 2).
- **Al pie:** «Si te trabaste, escribile a Wilmer igual.»
- **G18:** solo en español.

**Encuesta (`app/encuesta.html`).** Se aplica la lista E1–E18 de `p4-contanos.md` §6, con estas correcciones:
- **E1:** el enlace que manda Wilmer lleva `?v=`. Sin `?v=`, dice «beta». No sale «alpha 6.15».
- **E2:** se quita «se mandan solas».
- **E3:** se quita el PRO a US$2.99.
- **E9:** se quita la nota «un solo lugar»; «la más cara» sale en unas 24 claves.
- **E7:** cada pregunta nueva entra también a `LABELS`.
- **Recorte (5 minutos):** sin E16 ni la pregunta de facturas. La pregunta `pago` («Cómo me pagan») se queda (U5, «Corrige 6e9 B»). El largo final se mide: una persona que no la escribió la contesta con cronómetro y tarda 5 minutos o menos.
- **E18:** solo en español.

**Plan de pruebas:** se aplican P1–P18 y R1–R6 de `p4-contanos.md` §7 en `PLAN-PRUEBAS-BETA.md` y `PLAN-PRUEBAS-RESUMEN.md`. Además, la l. 279 se corrige como dice U3. Personas: 5 a 8, por lo menos 1 con Android.

**Pruebas que tienen que poder fallar**

| # | Qué comprueba | Se rompe si… |
|---|---|---|
| 1 | La URL armada no contiene montos, el nombre ni el nombre de una deuda, con datos de ejemplo que los tienen. **Verla fallar** con una línea técnica que meta un monto a propósito | la línea técnica lleva cualquier dato fuera de versión, tamaño y día/noche |
| 2 | Con `BETA=false`, la fila no existe. **Se corre sobre lo que va a `main`** | la fila se decide por la dirección y no por la constante |
| 3 | `APP_V` es igual a la versión de `CACHE` en `sw.js` | se sube una versión sin la otra |
| 4 | «Quitar esta línea» saca la línea de la URL | la línea sigue |
| 5 | El borrador sobrevive a recargar, se borra al tocar «Abrir WhatsApp» o «Copiar», y «Borrar todo» lo borra | el borrador queda en el teléfono |
| 6 | El tope de 1.000 caracteres corta y sacude **el `textarea`**: escribir y pegar 1.001 caracteres deja 1.000 y le pone la clase `shake` (con la animación activa; con reducir movimiento, sin animación pero igual corta). En la misma corrida, el control: un `input` con `maxlength` de la app (por ejemplo `hName`) sigue sacudiéndose | no hay tope, o el manejador y el CSS siguen siendo solo de `input` (el cuadro corta sin sacudir) |
| 7 | La fila y la hoja de «Contanos» caben a 320/360/390 px con Ajustes a pantalla completa (v7.57), de día y de noche, **en español y en inglés** (ESTADO §7b, 5 oct; `margenestest` y `botonestest` hoy miden solo en español) | la fila queda fuera de pantalla, o un texto se sale solo en inglés |
| 8 | Paridad ES/EN, incluidas `fb_day` y `fb_night` | falta una clave en inglés |
| 9 | Encuesta: ninguna pregunta nueva queda fuera de `LABELS`; no aparecen «alpha», «US$2.99» ni «se mandan solas»; `pago` sigue; el número es el mismo que el de la app | una pregunta no está en `LABELS`, o los dos números difieren |
| 10 | Guía: no aparecen «nadie más los ve» ni «Son 4 pasos» ni «tres preguntas» | quedan |
| 11 | Encuesta: una persona que no la escribió la contesta y tarda 5 minutos o menos | tarda más |
| 12 | **En el iPhone de Wilmer y en el Android del ensayo,** con la app instalada desde la URL de beta: ¿abre WhatsApp? ¿se vuelve a la app? | solo la hace una persona |

**No comprobado:** `whatsapp://` y `wa.me` desde la app instalada en iPhone y en Android; los 5 minutos de la encuesta; el tope de 1.000 caracteres; que la fila quepa a 320 px con Ajustes a pantalla completa (v7.57 todavía no existe).

---

#### U5 · Ingreso sin día de pago fijo

**Decidido (Wilmer, 6 oct):** «el barbero gana diario y es su propio jefe» (6l T7). Por eso se construye la variante **por día**. En la pregunta del ingreso aparece el enlace «¿Te entra por día o por semana?» y la misma opción está en Ajustes.

**Corrige 6e9 B (l. 513 y 529):**
- Hay **dos modos**: «un día fijo del mes» (como hoy) y «no tengo día fijo». La quincena y la semana con su propio día de pago quedan para después.
- La frase de quincena de Tu plata («Este número es para todo el mes; si te pagan por quincena…») salió en `880eb10` («demasiado texto») y no vuelve.
- La pregunta `pago` de la encuesta se queda (U4).
- `mathcheck.py` **no cambia**: el motor no usa salario ni frecuencia. El modelo independiente que cambia es `rtest.py`.

**Datos**
- **`S.salary` sigue siendo lo del mes** y es la única fuente del monto.
- **`S.payEvery`:** `'free'` = sin día fijo; `'fixed'` o ausente = día fijo, como hoy. Va en `SH_KEYS`, en `dataSig()` y se borra con «Borrar todo». `okShared` y `okFile` aceptan que falte o un texto `/^[a-z_]{1,20}$/`; un valor desconocido se lee como día fijo.
- **Volver a «Un día fijo» (`pay_fixed`) guarda `payEvery:'fixed'`; nunca borra la clave.** Si la borrara, el otro teléfono la leería como «falta» y la excepción de `NEW_KEYS` (abajo) lo dejaría en `'free'` para siempre. El valor `'fixed'` es el que viaja y gana.
- **`S.workDays`:** entero de 1 a 7, los días que trabaja a la semana. Va en `SH_KEYS`, `dataSig()` y «Borrar todo». `okShared` y `okFile` rechazan lo que no sea un entero de 1 a 7.
- **`S.payday` no se toca:** `normPlan` lo recorta a 1–31, no sirve para guardar el modo.
- **Excepción a «lo borrado gana» (6j, syn-09), solo para las claves de `NEW_KEYS`** (`payEvery` y `workDays`): que el valor remoto falte **no cuenta como borrado** y se queda el local. Sin esto, basta abrir la app vieja para borrar el modo. Para todas las demás claves, lo borrado sigue ganando. El teléfono viejo sigue mostrando «día fijo» hasta que se actualice. Costo conocido: mientras convivan las dos versiones hay subidas de más; no se pierde nada. Con el respaldo escondido (U1), casi no toca a nadie.
- **`dataSig()` cambia una vez.** Agregar `payEvery` y `workDays` a `dataSig()` cambia la firma que ya está guardada en los teléfonos. Por eso, una sola vez: un borrador pausado de Armá tu plan se pierde (`wizOpen` compara la firma guardada en `wizPausa` con la de ahora, `index.html:2144`) y «Datos de ejemplo» pregunta «¿ya cambiaste datos?» aunque no haya cambiado nada, a quien cargó el ejemplo con la versión anterior (compara `S.demoSig`, `index.html:2744`). Se acepta; no hay migración.

**Período en modo libre**
- `paydays()` devuelve el mes del calendario: `last` = día 1 de este mes, `next` = día 1 del siguiente, `days` = días del mes. Es lo mismo que hoy con `payday:1`.
- No cambia la fórmula de `weekAmount()`, `monthParts()` ni el ✓ del ahorro. «Por semana» de quien cobra por mes no cambia (6e9 B, 28 set).
- **Sin evento «Hoy te pagan»** en el calendario (.ics). Como la app no cancela eventos, en modo libre el .ics manda el mismo `UID` del evento de pago con `STATUS:CANCELLED`, para quien ya lo había agregado. Cómo lo toma el Calendario del iPhone: no comprobado.
- **Cambiar de modo** con pagos ya anotados: el período salta, y cada pago cuenta **una sola vez**, en el período que le toca por su fecha **según el modo vigente**. Lo que se espera, con día de pago 24 y hoy 3 de octubre: un pago del 28 de setiembre cuenta en el período de hoy (24 sep–23 oct); al pasar a modo libre el período es octubre y ese pago **sale de «Tu mes»** (el recibo y la tarjeta de Hoy cuando las deudas están en ₡0); al volver a «Un día fijo» **vuelve a contar**. Un pago del 1 al 3 de octubre cuenta en los dos modos. Los pagos no se tocan: siguen en el Historial de pagos, en Deudas y en las horas, con el mismo `total` y la misma fecha. «Tu mes», el recibo y la tarjeta de Hoy dan siempre el mismo número entre sí en cada modo (6l R, W1).
- **Fuera de U5, conocido:** la bienvenida guarda `payday:30` para **todos**. Quien cobra el 15 ve «hasta el 30» hasta que lo cambia en Ajustes. No se arregla aquí.

**Bienvenida**
- **El enlace:** debajo del campo de la pregunta 3 («¿Cuánto te llega al mes?») aparece `ob_h3_door`. Al tocarlo, la misma pantalla cambia a la variante por día, con `ob_h3_back` para volver.
- **La variante pide dos cosas:** `ob_q3d` (lo que le queda en un día) y `ob_q3days` (días a la semana, 1–7), con `ob_h3whint` y `ob_h3dnote`.
- **Cómo se lee lo escrito.** Los dos campos se leen con `num()`, que **no detecta el signo menos** (quita todo lo que no sea dígito o punto, `index.html:2028`; `num('-5')` da 5, corrido en node el 6 oct): «-5» se lee 5, como en todo campo de la app. `ob_q3d` pide mayor que 0, como los demás montos (`onbNext`, `ob_err`). `ob_q3days` se redondea con `Math.round` (las mitades suben, como las horas de U6) y vale de 1 a 7: «6» y «-5» (→ 5) entran, «2,5» entra como 3, «0», vacío y «8» no avanzan. No se agrega un chequeo del signo. **Mecanismo de este spec** (U5 solo decía «entero de 1 a 7»). **Falta el texto del error de los días fuera de 1–7:** `ob_err` habla de montos y `ob_h_err` de horas, y no se inventa uno aquí (ver «No comprobado»).
- **Con 6l M (v7.60, coma de miles al escribir).** M dice «Fuera: tasas, cuotas que faltan, días, horas…» y no dice cómo quedan fuera estos campos. Aquí: el de `ob_q3d` es un monto y **sí** entra a M (usa `onbIn`, como las otras preguntas de monto, para que Enter, el cambio de idioma y el foco ya funcionen). El de `ob_q3days` es otro campo, con id propio (`onbDays`, nombre propuesto: no puede repetir `onbIn` en la misma pantalla), `inputmode="numeric"`, entero de 1 a 7, **sin coma de miles ni teclado decimal**. Para que eso se cumpla, M reconoce sus campos de monto por una **marca explícita en el campo** (por ejemplo un atributo `data-`), no por el id `onbIn`: el campo de horas de U6 también usa `onbIn` y tampoco es un monto. Prueba 12b.
- **Se guarda** `S.salary = round(día × días × 52 ÷ 12)`, `S.workDays = días` y `payEvery:'free'`. `onbData.days` queda para la pregunta de horas (U6).
- **Estado de la variante (solo de la bienvenida, no va en `S`):** `onbData.free` (true si la persona tocó `ob_h3_door`), `onbData.day` (lo que le queda en un día: número finito ≥ 0; 0 = sin responder) y `onbData.days` (entero de 1 a 7; 0 = sin responder). **`days` solo cuenta mientras `free` es true:** `ob_h3_back` apaga `free`, y U6 y el guardado leen `days` solo con `free` (si no, quien volvió al mes vería «Dijiste 6 días» o guardaría `workDays` sin ser por día).
- **Al recargar,** `onbDraft` guarda `free`, `day` y `days` (v7.56 ya guarda `onbData` entero, pero el arranque solo lee `debt`, `pay`, `sal` y `name`: hay que leer también estos tres y validarlos). Al arrancar se aceptan solo: `free` booleano; `day` número finito ≥ 0; `days` entero de 1 a 7. Todo lo demás cuenta como 0 o falso, sin «NaN» ni caída. Con `free` verdadero, vuelve a la pregunta del ingreso **en la variante**, con lo que había escrito.
- **«Borrar todo» reinicia** `onbData.free`, `onbData.day` y `onbData.days` (a `false`, 0 y 0), junto a lo que ya reinicia (`debt`, `pay`, `sal`, `name`, y las horas de U6), y quita `S.payEvery` y `S.workDays` (`sample()` no los trae). Si no, quien borra todo y vuelve a empezar encuentra la variante abierta con sus números de antes, y recargar ahí la restaura: el mismo error del 5 oct (estado de sesión que sobrevive a «Borrar todo»).
- **Quien cobra por semana** (asalariado) pone su semana ÷ días. Es un costo conocido: se mide en la beta.
- **La revelación** (horas = deuda ÷ (salario ÷ horas del mes), U6) usa ese mes.
- **Lo flojo, a propósito.** Se pide lo de un día flojo, como el «mes flojo» que ya tiene la app (`ob_h3note`, `sal_hint`): la hora vale menos y la deuda pesa más horas. Las fuentes leídas (YNAB, CFPB) usan una base normal o apenas debajo del promedio, no la floja. «Flojo × 52 ÷ 12» da menos que un mes flojo real, porque un mes rara vez tiene solo días flojos.
- **La pista del local** es «si tenés negocio». Falta la respuesta del barbero a «¿Pagás la Caja por tu cuenta?» (y a «¿Pagás el local o el sillón?»): si dice que sí, `ob_h3whint` pasa a «Si tenés negocio, lo que te queda después del local, los materiales y la Caja.» / «If you run a business, what's left after your space, supplies and social security.» No agrega clave.
- **Al recargar** en esa pantalla, sigue en esa pantalla.

**Ajustes**
- **La fila «Día de pago»** muestra «No tengo día fijo» (`pay_none`) cuando el modo es libre.
- **La hoja del día de pago** usa el `.seg` que ya existe (idioma, tema), con `pay_fixed` y `pay_none`. El campo del día solo sale con `pay_fixed`.
- **Al elegir `pay_none` sin `S.workDays`**, se abre la hoja del ingreso con `f_salary_d` y `f_workdays` vacíos. Si se cierra sin llenarlos, el modo queda como estaba.
- **La hoja del ingreso en modo libre** pide `f_salary_d` y `f_workdays`, muestra `round(mes × 12 ÷ 52 ÷ días)` y, debajo, `sal_eqmonth`. Al guardar, el mes es `round(día × días × 52 ÷ 12)`.
- **Si se abre y se guarda sin tocar, `S.salary` no cambia**, aunque redondear ida y vuelta dé otro número.

**Textos.** Las claves `_nf` salen solo con `payEvery:'free'`; las de hoy quedan igual para los demás. No llevan `_nf` las claves sin uso (`hero_free`, `hero_all_done`, `mn_order_eb`, `until_body`) ni las que v7.57 quite (`r_*`). Antes de construir (v7.62) se revisa esta lista contra v7.61, no contra v7.57: v7.58 reescribe textos (D3) y v7.59 toca `focus_done_b` (W1).

| Clave | Español | English |
|---|---|---|
| `ob_h3_door` | ¿Te entra por día o por semana? | Paid by the day or the week? |
| `ob_h3_back` | Me llega igual cada mes | I get the same every month |
| `ob_q3d` | En un día de trabajo, ¿cuánto te queda para la casa? | On a work day, how much do you keep for home? |
| `ob_q3days` | ¿Cuántos días trabajás a la semana? | How many days a week do you work? |
| `ob_h3whint` | Si tenés negocio, lo que te queda después del local y los materiales. | If you run a business, what's left after your space and supplies. |
| `ob_h3dnote` | Si cambia, poné lo de un día flojo. | If it changes, use a slow day. |
| `f_salary_d` | Lo que te queda en un día | What you keep in a day |
| `f_workdays` | Días que trabajás a la semana | Days you work a week |
| `sal_eqmonth` | Son unos {amount} al mes. | That's about {amount} a month. |
| `pay_fixed` | Un día fijo | A fixed day |
| `pay_none` | No tengo día fijo | No fixed payday |
| `eb_until_nf` | Lo que te queda este mes | What you have left this month |
| `ct_today3_t_nf` | Lo que te queda este mes | What you have left this month |
| `until_left_nf` | Te quedan {amount} este mes | You have {amount} left this month |
| `ct_today3_b_nf` | Es un cálculo: lo que te queda este mes de lo que te entra. Tocá «Ver de dónde sale» para ver la cuenta. | It is an estimate: what you have left this month from what comes in. Tap “See how it adds up” to see the math. |
| `ct_today3n_b_nf` | Anotá lo básico y te decimos cuánto te queda este mes. | Add your essentials and we tell you what you have left this month. |
| `focus_done_b_nf` | {total} en total. Nada más que hacer este mes. | {total} in total. Nothing else to do this month. |
| `sav_lead_nf` | Lo que te queda, tu mes y tu ahorro de emergencia. | What you have left, your month and your emergency savings. |
| `sav_goal_nomo_nf` | Te faltan <strong>{missing}</strong> para el siguiente paso. Cuando te entre plata, apartá lo que puedas. | You need <strong>{missing}</strong> more for the next step. When money comes in, set aside what you can. |
| `tip37_nf` | Apartá el ahorro apenas te entra la plata, antes de gastar. Aunque sea poco. | Set your savings aside as soon as money comes in, before spending. Even a little. |
| `rem_hint_nf` | Agregá a tu calendario un recordatorio para cada deuda (2 días antes y el mismo día, todos los meses). Si cambiás tus deudas, tocalo otra vez. | Add a reminder for each debt to your calendar (2 days before and on the day, every month). If you change your debts, tap it again. |

Nota: `rem_hint` de hoy dice «Agrega…» / «Adds…» porque describe el botón. La clave nueva va en imperativo en los dos idiomas («Agregá» / «Add»), con voseo.

**Pregunta abierta para las personas, no para el código:** el día 2, «Te quedan ₡200,000 este mes» puede sonarle al barbero a plata en la mano, cuando todavía no le entró. Se mide en la beta.

**Pruebas que tienen que poder fallar** (con reloj fijo; amplían `rtest.py`, `v734test.py`, `synctest.py` y `syncfix.py`)

| # | Qué comprueba | Se rompe si… |
|---|---|---|
| 1 | Con `payEvery:'free'`, ninguna pantalla (Hoy, Tu plata, el recorrido) dice «hasta el», «te paguen», «te pagan» ni «día de pago», **ni «until» ni «payday» en inglés**. **«Día de pago» hace falta:** `ct_today3_b` y `ct_today3n_b` dicen «hasta tu día de pago» y ninguna de las otras frases las encuentra en español, así que dos claves `_nf` podrían quedar sin escribir y la prueba pasaría. **El texto se normaliza antes de buscar: `\u00a0` pasa a espacio.** `until_left` se dibuja «hasta\u00a0el\u00a024» con espacios de no corte, y `includes('hasta el')` da falso aunque la frase esté; sin normalizar, el control con `'fixed'` no encuentra «hasta el» donde sí está y quien escribe la prueba no sabe por qué. **Sin contar el consejo del día**: la búsqueda deja afuera `#tipCard` y `#moneyTip`. Los consejos rotan por día (`tipOfDay`, `index.html:1592`; se muestran en Hoy, l. 1582, y en Tu plata, l. 1705) y dos dicen esas palabras sin hablar del día de pago: `tip46` («hasta el 31 de diciembre» / «until December 31») y `tip30` (en inglés, «until the debt is at zero»). Con el reloj en uno de esos días, una búsqueda sobre todo el texto falla sin que haya ningún error, y lo que haría quien construye es reescribir consejos. **Los consejos se revisan aparte:** se corren los 56 días de la rotación; en modo libre, `tip37` sale como `tip37_nf`, y solo `tip30` y `tip46` pueden contener esas palabras (la prueba los nombra y dice por qué). **Control en la misma corrida:** con `payEvery:'fixed'`, esas mismas pantallas sí traen las frases (si no, «no aparece» pasaría solo porque una pantalla no se abrió). Falla con v7.56, donde la bienvenida pone `payday:30` | queda una clave sin versión `_nf`, en español o en inglés, o `tip37` sale sin `_nf`; o la prueba mira también el consejo del día y cae en `tip46` o `tip30` sin error real; o la búsqueda no incluye «día de pago» (una clave `_nf` sin escribir pasa), o no normaliza `\u00a0` (el control con `'fixed'` no encuentra «hasta el» donde sí está) |
| 2 | Con el modo libre y los mismos números, «Por semana», «Te quedan» y «Tu mes» son iguales a los de `payday:1` | `paydays()` no devuelve el mes del calendario |
| 3 | **Control:** «Por semana» de quien cobra por mes, con períodos de 28, 30 y 31 días, es igual a v7.56 | cambia la fórmula de `weekAmount()` |
| 4 | El ✓ del ahorro anotado el día 3 sigue el día 20 en modo libre | el ✓ se corta con el día de pago |
| 5 | Bienvenida con ₡25,000 por día y 6 días: `S.salary` 650000 y `S.workDays` 6; con «No sé» en las horas (173), una deuda de ₡1,000,000 son 266 horas; con 54 horas a la semana (234), 360 | el mes se calcula con 4 o 4,33 semanas |
| 5b | **Cómo se leen los días** (regla de «Cómo se lee lo escrito»), con ₡25,000 por día (`S.salary` y `S.workDays` se miran al terminar la bienvenida): «6» avanza (650000 y 6); «-5» **avanza como 5** (541667 y 5; `num()` ignora el signo); «2,5» avanza como 3 (325000 = 25000 × 3 × 52 ÷ 12, y 3); «0», vacío y «8» no avanzan. En el campo del día, «-25000» entra como 25000 | los días se leen con otra función y «-5» da error o se guarda -5, o se permite 0 u 8 |
| 6 | Ajustes: abrir el ingreso y guardar sin tocar no cambia `S.salary`, con montos que no redondean igual ida y vuelta | se guarda siempre al tocar «Guardar» |
| 7 | En modo libre, el .ics trae el `UID` del evento de pago con `STATUS:CANCELLED` y sin regla de repetición; con día fijo, el evento normal. Falla con v7.56 | el .ics sigue mandando «Hoy te pagan» |
| 8 | Cambiar de modo con pagos anotados (reloj fijo en el 3 de octubre, día de pago 24, las 3 deudas en ₡0, un pago de ₡50,000 el 28 de setiembre y otro de ₡20,000 el 2 de octubre). Con día fijo, «Tu mes», el recibo y la tarjeta de Hoy dicen ₡70,000. Pasar a modo libre: los tres dicen ₡20,000 (el de setiembre sale). Volver a día fijo: ₡70,000. En los tres estados el Historial de pagos lista los dos pagos con el mismo `total` y fecha, `S.payments` no cambia, y ningún pago cuenta dos veces (la suma nunca pasa de ₡70,000) | el pago de setiembre sigue contando en modo libre, un pago cuenta doble, o los pagos se tocan al cambiar de modo |
| 9 | Dos teléfonos (uno con v7.56 y otro con la versión nueva): el nuevo no pierde `payEvery` ni `workDays` después de que el viejo abre la app | falta la regla `NEW_KEYS` |
| 9b | **Volver a día fijo llega al otro teléfono.** Teléfono A (nuevo) en `'free'` sincroniza con B (nuevo); A vuelve a «Un día fijo»: A guarda `payEvery:'fixed'` (la clave no se borra) y B termina en `'fixed'`, no en `'free'`. Con un teléfono viejo en medio, que sube sin `payEvery`, B sigue como estaba | `pay_fixed` borra la clave en vez de guardar `'fixed'` (B se queda en `'free'` para siempre) |
| 10 | **(control)** **Lo borrado gana sigue:** el caso de `syncfix.py` de syn-09 pasa igual; una deuda borrada en un teléfono no vuelve | la excepción de `NEW_KEYS` alcanza a otras claves |
| 11 | `okShared` y `okFile` aceptan `payEvery` ausente, `'free'` y `'fixed'`, y rechazan `payEvery:"<b>x</b>"` y `payEvery:5`. Un valor futuro, como `'week'`, no desconecta y se lee como día fijo. Rechazan `workDays` 0, 8, 2.5 y `"x"` | un valor futuro desconecta, o un `workDays` roto entra |
| 12 | El enlace, la pantalla de la variante y el `.seg` de Ajustes caben a 320/360/390 px, de día y de noche, con el teclado abierto, **en español y en inglés** (ESTADO §7b, 5 oct: el recibo se salía solo en inglés y `botonestest` medía solo en español; `margenestest` y `botonestest` hoy no tienen idioma, así que se corren también en inglés o se mide con una prueba propia) | algo se sale de la pantalla, también si es solo en inglés |
| 12b | **Con M ya construida (v7.60):** escribir `1000` en `ob_q3d` pone la coma de miles («1,000»); escribir `1000` o `1234` en el campo de días no pone coma y su `inputmode` sigue en `numeric` (no pasa a decimal). En la misma corrida, el control: un campo de monto de la bienvenida (la pregunta 2) sí la pone | el formateador de M se engancha por el id `onbIn` o por «estar en la bienvenida» y toca también los campos de días u horas |
| 13 | Paridad ES/EN: las 21 claves de arriba (`ob_h3whint` cuenta una vez) | falta una en inglés |
| 14 | Recargar en la pantalla de la variante deja esa pantalla | recargar saca a la persona de la bienvenida |
| 15 | Elegir `pay_none` sin `S.workDays` abre el ingreso con los dos campos vacíos; cerrar sin llenar deja el modo como estaba | el modo cambia sin los días |
| 16 | **«Borrar todo» y volver a empezar** (igual que la 17 de U6): en la bienvenida tocar `ob_h3_door`, escribir ₡25,000 y 6 días, terminar, «Borrar todo» en Ajustes, llegar a la pregunta del ingreso: se ve la pregunta del mes (no la variante), con los campos vacíos; `S.payEvery` y `S.workDays` ausentes; `onbData.free`, `day` y `days` en `false`, 0 y 0; recargar ahí deja la pregunta del mes. Positivo en la misma corrida: antes de borrar, la variante sí estaba abierta y recargar la conservaba | `reset` no reinicia `free`, `day` ni `days`, o el borrador de la bienvenida los trae de vuelta |
| 17 | **El borrador de la variante se valida al recargar:** con `free:"sí"`, `day:"abc"`, `day:-5`, `day:NaN`, `days:0`, `days:8`, `days:2.5` y `days:{}` en `localStorage`, la app arranca sin caerse ni mostrar «NaN», y cada valor roto cuenta como 0 o falso. Con `free:true`, `day:25000` y `days:6`, vuelve a la variante con esos números | el arranque acepta cualquier valor (un texto como `free`, un `NaN` como `day`) |
| 18 | **`days` sin `free`:** con `free:false` y `days:6` en el borrador, U6 muestra la nota general (`ob_h_note`), no `ob_h_note_dn`, y el guardado no deja `S.workDays` | `days` cuenta aunque la persona volvió al mes (`ob_h3_back`) |

**No comprobado:** con el barbero real (faltan sus respuestas sobre el local y la Caja); cuántas personas cobran por día (el INEC no abrió); que «flojo × 52 ÷ 12» sea una buena base; el .ics cancelado en el Calendario del iPhone; las claves `_nf` contra v7.61 (la versión anterior a v7.62); iPhone. **Sin texto:** el error de los días fuera de 1–7 (ver «Cómo se lee lo escrito»); es un texto nuevo y lo aprueba Wilmer antes de construir.

---

#### U6 · Horas: la última pregunta de la bienvenida, para todos

**Decidido (Wilmer, 6 oct):** preguntar las horas a **todos**, como **última** pregunta de la bienvenida, «de una forma cute o bonita». Eligió la opción B («quedó bello, la opción recomendada definitivamente»): «¿Cómo es tu semana de trabajo?», cuatro tarjetas, «Otro número», «No sé» = 40 horas a la semana (173 al mes) y el reloj de arena arriba.

**Corrige:** 6e (tres preguntas; la revelación con «deuda ÷ (salario ÷ 173)»), 6e2 («No lleva "Paso X de 3"») y 6l A F2 («Se conservan las tres preguntas»). Reemplaza «Horas: 173 al mes, sin pregunta nueva» del borrador de U5.

**Pasos y datos**
- Pasos: 0 bienvenida · 1 nombre · 2–4 plata · **5 horas** · **6 revelación**.
- **Contador:** los pasos de plata dicen «Paso 1 de 4» a «Paso 3 de 4»; la pregunta de horas, «Paso 4 de 4» (`ob_step` con `total:4`; sale el 3 fijo del código). No hay clave nueva.
- `onbData` suma `hw` (horas a la semana; 0 = sin responder), `hwSup` (true si tocó «No sé») y `hwOther` (true si vino de «Otro número»), más la bandera `onbWarnedH`.
- **Sin claves nuevas en `S`:** `S.hours` ya viaja, se firma y se valida (`SH_KEYS`, `dataSig`, `okShared`, `okFile`).
- **«Borrar todo» reinicia `hw`, `hwSup`, `hwOther` y `onbWarnedH`**, junto a `debt`, `pay`, `sal` y `name`, y los tres de la variante por día de U5 (`onbData.free`, `onbData.day` y `onbData.days`). Si no, quien borra todo y vuelve a empezar encuentra la tarjeta de antes, y recargar en el paso 5 salta a la revelación con las horas viejas (el mismo error del 5 oct: estado de sesión que sobrevive a «Borrar todo»).
- **Recarga:** `onbDraft` guarda `hw`, `hwSup` y `hwOther`. Al arrancar solo se aceptan números finitos de 1 a 112 y booleanos. Con `sal>0`, el tope del paso es 5 si `hw` es 0 y 6 si `hw>0`.
- El campo de «Otro número» usa el mismo id `onbIn`: `Enter`, el cambio de idioma y el foco ya funcionan.
- **Con 6l M (v7.60, coma de miles al escribir):** este campo **no es un monto** y M lo deja fuera («Fuera: … días, horas»). Queda con `inputmode="numeric"` como hoy, sin coma de miles ni teclado decimal; sigue leyéndose con `num()` («40», «40 horas», «37,5»). Como usa el id `onbIn`, M no puede reconocer sus campos de monto por ese id: lo hace por una marca explícita en el campo (ver U5, «Con 6l M»). Prueba 10b.
- «Atrás» desde la revelación vuelve al paso 5 con lo contestado. Si venía de «No sé», vuelve sin nada marcado.
- No queda marca de «supuesto» después de la bienvenida: contestar 40 y tocar «No sé» guardan lo mismo (173). La diferencia solo vive en la revelación.

**Cálculo**
1. Lo escrito se lee con `num()` («40», «40 horas», «37,5»). **`num()` no detecta el signo menos:** quita todo lo que no sea dígito o punto (`index.html:2028`), así que «-5» se lee 5 (`num('-5')` da 5, corrido en node el 6 oct) y 5 está en 1–112: es válido. Es lo que hace hoy todo campo de la app (un monto «-5000» entra como 5000, `onbNext` solo pide `x>0`); aquí no se agrega un chequeo del signo. Lo mismo vale en Ajustes (`f_hours_w`).
2. `h = Math.round(x)`; las mitades suben.
3. Válido: `1 ≤ h ≤ 112` (7 días de 16 horas). Vacío o fuera de rango: error en `#onbErr`, foco al campo, no avanza (sin sacudida).
4. `S.hours = Math.round(h × 52 ÷ 12)`. Con `h` entero nunca cae en .5. 40 × 52 ÷ 12 = 173,33: guarda 173, como hoy.
5. «No sé»: `h = 40`, o sea 173.
6. La revelación y el aviso «por hora» usan `salario ÷ S.hours`. `onbFinish` deja de escribir 173 fijo.

| h por semana | Horas al mes | Con ₡650,000 de ingreso: la hora | Deuda de ₡1,000,000 en horas |
|---|---|---|---|
| 20 | 87 | ₡7,471 | 134 h |
| 40 | 173 | ₡3,757 | 266 h |
| 48 | 208 | ₡3,125 | 320 h |
| 54 | 234 | ₡2,778 | 360 h |
| 60 | 260 | ₡2,500 | 400 h |
| 112 | 485 | ₡1,340 | 746 h |

- Ida y vuelta con Ajustes exacta: `round(round(h × 52 ÷ 12) × 12 ÷ 52) = h` para todos los `h` de 1 a 112.
- **Quien trabaja más ve más horas de deuda** (60 h: 400 en vez de 266). Es lo correcto para la idea del producto y puede asustar. La bajada lo cuida y la revelación ya dice «Tu saldo es información».

**La pantalla**
- Atrás · reloj de arena (`art('hourglass')`, el que ya está en la app, 132 px de ancho y 88 px si la pantalla mide menos de 700 px de alto) · «Paso 4 de 4» · `ob_h_q` · `ob_h_lead` · cuadrícula · (campo, solo con «Otro número» abierto) · `#onbErr` · botón principal `ob_see` («Ver mis horas») · botón suave `ob_h_skip`.
- **Cuadrícula** de 2 columnas, separación de 8 px, dentro de un `role="group"` con nombre. Las cuatro tarjetas son botones `.chip` con `aria-pressed`: la cifra grande es `t('hrs',{n})` («20 h») y debajo, la frase chica (0,875 rem). Mínimo 44 px de alto.
- **«Otro número»** es un quinto cuadro que ocupa las dos columnas, del mismo estilo (`aria-pressed`, `aria-expanded`). Al tocarlo desmarca las tarjetas y abre `#onbIn` (`inputmode="numeric"`, vacío, sin pista gris) con `ob_h_label` y la nota. El foco va al campo.
- **Tocar selecciona; no avanza sola.** Un solo botón principal. Siempre hay una tarjeta marcada, o ninguna: nada viene marcado de antemano.
- **Botón principal sin elegir nada:** `ob_h_pick` en `#onbErr`, sin avanzar. Con «Otro número» abierto y el campo vacío o fuera de rango: `ob_h_err`. `Enter` en el campo avanza.
- **«No sé»** guarda 40 h → 173 y salta a la revelación con `ob_reveal_hint_h`. No hay omitir mudo.
- **Recarga:** vuelve con la tarjeta marcada (si `hw` es 20, 40, 48 o 60 y no vino de `hwOther`) o con el campo abierto y su número (si `hwOther`).
- **Quien gana por día (U5):** si `onbData.free` es true y `onbData.days` existe (1 a 7), la nota del campo es `ob_h_note_d1` (1 día) u `ob_h_note_dn` y **reemplaza** a `ob_h_note`: nunca salen dos. Sin días, o con `free` en false (quien volvió al mes con `ob_h3_back`), sale `ob_h_note`. No se pregunta «horas por día».
- **El dibujo:** reloj de arena de la app, de día y de noche, sin peso nuevo. Nada se dibuja con código (regla 8): un dibujo hecho para esta pregunta lo genera el modelo de imágenes.
- **Costo conocido de las tarjetas:** quien toca la más cercana en vez de «Otro número» se equivoca a lo más un 11 % entre 40 y 60 h (con 6 días de 9 horas, 54 h, la tarjeta de 48 muestra 320 h y no 360). Fuera de ese rango, más: 30 h dan 33 % y 80 h dan 25 %.

**Los dos avisos**
- **«Pagás más de lo que te llega»** compara dos respuestas de plata: se queda en el paso 4, donde se puede arreglar. El botón del paso 4 pasa a «Siguiente» (`ob_next`).
- **«Por hora»** necesita las horas: pasa al paso 5 y usa las horas reales, así que su número es el de la revelación. Vale para «Ver mis horas» y para «No sé» (es un guardia contra un cero de menos en el ingreso).
- `onbWarnedH` se apaga cuando cambia la respuesta de horas, el ingreso o el idioma.

**Ajustes:** `f_hours_w` reemplaza a `f_hours`. La fila y la hoja muestran `round(S.hours × 12 ÷ 52)` (173 → 40, 208 → 48, 260 → 60). Guardar: `S.hours = round(round(h) × 52 ÷ 12)`. Vacío o 0 sigue dando 173. Fuera de 1–112: no guarda y el campo se sacude (6l N). **Si se abre y se guarda sin tocar, `S.hours` no cambia** (lo cubre `edited('sHrs')`): 170 se muestra como 39 y se queda en 170.

**Lo que no cambia**
- El motor `simulate`, `mathcheck.py` y `SH_KEYS`.
- La regla de la avalancha («una semana de trabajo, 40 horas») y las metas de horas 8/40/173 siguen en 40 h y 173 h para todos. Se mira en la beta si alguien lo nota.
- No se guarda una marca de «horas supuestas».
- No se dice en pantalla qué cuenta como «horas de trabajo» (almuerzo, viaje). Se ve con el barbero.

**Arrastre**
- `tip11` cambia de texto (misma clave).
- `app/guia.html`, línea 6: «tres preguntas» pasa a cuatro (U4).
- Spec: 6e, 6e2 y 6l A F2 (arriba).
- Pruebas que se rompen y se actualizan a propósito (dicen «Paso 1 de 3», saltan a `onbStep=5` o esperan `onbStep===5` después de «Ver mis horas»). La lista exacta sale de esta búsqueda desde la raíz del repo (a 6 oct, sobre v7.56: 17 archivos, 16 con `onbStep=5` más `nametest`, que dice «Paso 1 de 3»); se repite antes de construir:

  ```
  grep -rlE "onbStep *= *5|onbStep *=== *5|Paso [0-9] de 3|Step [0-9] of 3" --include=*.py pruebas
  ```

  Faltan las que no nombran el paso pero mencionan la revelación, `ob_see` o el 173 (`cambiartest`, `iniciotest`, `tourtest`, `qtest`, `rtest`, `v727test`): se corre toda la suite. Si siguen en verde, la pregunta nueva no entró.

**Textos**

El espacio entre «No» y «sé» («I» «don't» «know» en inglés) es **sin corte** (`\u00a0`) en `ob_h_skip`, `ob_h_err` y `ob_h_pick`. Sin eso, el error se parte «No / sé» en dos renglones. Las tres cadenas llevan el nombre idéntico.

| Clave | Español | English |
|---|---|---|
| `ob_h_q` | ¿Cómo es tu semana de trabajo? | What is your work week like? |
| `ob_h_lead` | Tocá la que más se parezca a la tuya. Con eso medimos tu deuda en horas de tu vida. | Tap the one that looks most like yours. We use this to measure your debt in hours of your life. |
| `ob_h_c20` | 5 días de 4 horas | 5 days of 4 hours |
| `ob_h_c40` | 5 días de 8 horas | 5 days of 8 hours |
| `ob_h_c48` | 6 días de 8 horas | 6 days of 8 hours |
| `ob_h_c60` | 6 días de 10 horas | 6 days of 10 hours |
| `ob_h_other` | Otro número | Another number |
| `ob_h_note` | Un número aproximado sirve. Si trabajás por día, sumá todos tus días: 6 días de 9 horas son 54. | A rough number works. If you work by the day, add up all your days: 6 days of 9 hours make 54. |
| `ob_h_note_d1` | Dijiste 1 día. Sumá sus horas, también las de espera. | You said 1 day. Add up its hours, waiting hours too. |
| `ob_h_note_dn` | Dijiste {days} días. Sumá las horas de todos, también las de espera. | You said {days} days. Add up the hours of all of them, waiting hours too. |
| `ob_h_pick` | Tocá la que más se parezca, o «No sé». | Tap the one that fits best, or “I don't know”. |
| `ob_h_label` | Horas a la semana | Hours a week |
| `ob_h_skip` | No sé | I don't know |
| `ob_h_err` | Poné un número entre 1 y 112, o tocá «No sé». | Enter a number between 1 and 112, or tap “I don't know”. |
| `ob_reveal_hint_h` | Arrancamos con un solo total, una tasa de 20 % al año y 40 horas a la semana. En Deudas podés separar cada deuda con su tasa real, y en Ajustes, lo básico y tus horas. | We start with one total, a 20% yearly rate and 40 hours a week. In Debts you can split each debt with its real rate, and in Settings, your essentials and your hours. |
| `f_hours_w` | Horas que trabajás a la semana | Hours you work a week |
| `ob_warn_pay` (cambia) | Pagás más de lo que te llega. Si está bien, tocá «Siguiente» otra vez. | You pay more than what reaches you. If it is right, tap “Next” again. |
| `ob_warn_low` (cambia) | Con lo que te llega, salen {hourly} por hora de trabajo. Si está bien, tocá otra vez el mismo botón. | With what reaches you, that comes to {hourly} per hour of work. If it is right, tap the same button again. |
| `tip11` (cambia) | Un mes de trabajo de 40 horas por semana tiene unas 173 horas. La app usa las tuyas para medir tu deuda. | A month of 40-hour weeks has about 173 hours of work. The app uses yours to measure your debt. |

- `ob_reveal_hint_h` reemplaza a `ob_reveal_hint` **solo** si tocó «No sé». Es una frase completa, no una línea extra (6l A F1: donde la app usa algo que la persona no dio, lo dice).
- `ob_warn_low` dice «el mismo botón» porque el aviso sale con «Ver mis horas» y con «No sé», y quien tocó «No sé» tiene el campo vacío.
- La cifra de cada tarjeta es `t('hrs',{n:20})` y las demás, la clave que ya existe. Ninguna oración se arma con pedazos.
- Los valores 20/40/48/60 y las frases son lo que se prueba con el barbero y con las 5 a 8 personas. El 48 sale del art. 136 del Código de Trabajo (jornada ordinaria diurna: 8 horas al día y 48 por semana); leído en fuentes secundarias (vLex, SALTRA-UNA, CIJUL-UCR), no en el texto oficial.

**Pruebas que tienen que poder fallar** (todas con reloj fijo y a 320/360/390 px, de día y de noche, donde haya pantalla; las escribe quien no construyó el cambio)

| # | Qué comprueba | Se rompe si… |
|---|---|---|
| 1 | Para cada entero `h` de 1 a 112, `S.hours = round(h × 52 ÷ 12)`; 40 da 173, 48 da 208, 60 da 260. Ida y vuelta con Ajustes exacta para los 112 | se usa 4, 4,33 o `floor`, o 4,345 en vez de 52 ÷ 12 |
| 2 | Revelación con `h = 40` da exactamente el número de hoy (`round(deuda ÷ (sal ÷ 173))`) para varios pares deuda/ingreso; con `h = 60`, 400 h para ₡650,000 y ₡1,000,000 | la revelación sigue dividiendo entre 173 |
| 3 | «No sé» guarda 173 y muestra `ob_reveal_hint_h`; contestar 40 también guarda 173 pero muestra `ob_reveal_hint`. Volver y escribir 50 apaga `hwSup` | la bandera no se limpia, o las dos rutas muestran la misma frase |
| 4 | Rango: vacío, 0, 113, 1000 y «abc» dan error y no avanzan (`S` no se crea); 1, 112, «40 horas», «37,5» (→ 38) y «-5» (→ 5, porque `num()` ignora el signo: cálculo 1) pasan. El «-5» corre junto a los demás: es el control de que el campo se lee con `num()` y no con otra función | el rango queda en 1–100, se permite 0, o el campo se lee con otra función que no sea `num()` («-5» daría error en vez de 5) |
| 5 | Avisos: (a) ingreso menor que el pago avisa en el paso 4 con «Siguiente» y la segunda pulsación pasa; (b) ingreso de ₡120,000 con 40 h no avisa y con 60 h sí (₡462 la hora), y el número del aviso es el de la revelación; (c) volver, cambiar el ingreso y avisar otra vez; (d) el aviso «por hora» sale también con «No sé» y su segunda pulsación pasa con el mismo botón | el «por hora» sigue en el paso 4 con 173 |
| 6 | Recarga: en el paso 5 con 48 vuelve al 5 con 48; en el 6 vuelve a la revelación con 208; con `hw` 0, 113, «abc», `NaN` u objeto en `localStorage` no pasa del 5 | el tope de `onbStep` sigue en 5 (recargar salta a la revelación con 173) |
| 7 | Cambiar de idioma en el paso 5 conserva lo escrito o lo marcado y apaga las dos banderas de aviso | `onb-lang` solo apaga `onbWarned` |
| 8 | Paridad: cada clave nueva existe en ES y EN; los marcadores `{hourly}`, `{days}`, `{n}` son los mismos; `ob_warn_pay` contiene el texto de `ob_next`; `ob_warn_low` no nombra ningún botón; el nombre del botón entre comillas en `ob_h_err` y `ob_h_pick` es igual a `ob_h_skip` en cada idioma, con `\u00a0`; ninguna frase del paso se arma en el código | se cambia «No sé» en el botón y no en el error |
| 9 | Contador: «Paso 1 de 4», «2 de 4», «3 de 4» en los pasos de plata y «Paso 4 de 4» en horas; los archivos que hoy dicen «de 3» se actualizan a propósito | queda el 3 fijo del código |
| 10 | Diseño, **en español y en inglés** (ESTADO §7b, 5 oct: las medidas de diseño corren en los dos idiomas; `margenestest` y `botonestest` hoy miden solo en español, así que se corren también en inglés o se mide con una prueba propia): sin desborde horizontal; botones y tarjetas de al menos 44 px; ningún texto cortado (`scrollWidth ≤ clientWidth`); el botón principal alcanzable al desplazar; las cuatro tarjetas y el cuadro ancho calzan y la frase más larga no se corta | ancho fijo en las tarjetas, o una frase se corta solo en inglés |
| 10b | **Con M ya construida (v7.60):** en «Otro número», escribir `1000` no pone coma de miles y su `inputmode` sigue en `numeric`; «37,5» y «40 horas» siguen entrando (prueba 4). En la misma corrida, el control: el campo de monto de la pregunta 2 sí pone la coma | el formateador de M toca el campo de horas por compartir el id `onbIn` |
| 11 | Con `S.hours = 260`: las horas de Hoy, Deudas y Progreso coinciden con una cuenta aparte; `hoursAdd` y el tarrito usan 260, no 173. `mathcheck.py` sigue verde sin cambios | queda un 173 escrito en alguna pantalla |
| 12 | Ajustes: la fila muestra la semana; abrir y guardar sin tocar deja `S.hours = 170` intacto; escribir 48 guarda 208; vacío guarda 173; 113 no guarda y sacude el campo | se guarda siempre al tocar «Guardar» |
| 13 | Datos: tras `onbFinish`, `Object.keys(S)` es igual a hoy (sin claves nuevas); un archivo con `hours` de 4 a 485 se acepta; los datos de otro teléfono con `hours` 0 siguen rechazados | se agrega una clave sin pasar por `SH_KEYS` y `okShared` |
| 14 | Barbero: con `onbData.free` en true y `days` de 1, de 6 y ausente salen `ob_h_note_d1`, `ob_h_note_dn` y la nota general, y nunca dos a la vez (con la pantalla de U5 real). Con `free` en false y `days` 6, sale la nota general | salen las dos notas, «1 días», o `days` cuenta sin `free` |
| 15 | Ninguna tarjeta viene marcada; marcar una desmarca las demás; `aria-pressed` correcto; el botón sin elegir muestra `ob_h_pick` y no avanza; «Otro número» abre el campo y desmarca las tarjetas; recargar restaura la tarjeta o el campo | viene una marcada de antemano, o dos a la vez |
| 16 | Atrás y gesto de atrás: de la revelación vuelve al paso 5; con «No sé» vuelve sin nada marcado; el historial tiene una entrada por paso | el paso 5 no suma una entrada |
| 17 | **«Borrar todo» y volver a empezar:** contestar 48 (tocar la tarjeta), terminar, «Borrar todo» en Ajustes, llegar a la pregunta de horas: nada marcado, campo vacío, sin aviso; recargar ahí no salta a la revelación. Repetido por la variante por día de U5 (₡25,000 y 6 días, que dejan `onbData.free`, `day` y `days` puestos): después de borrar, la nota de horas es la general y los tres están en `false`, 0 y 0 (el caso propio de U5 es la prueba 16) | `reset` no reinicia `hw`, `hwSup`, `hwOther`, `onbWarnedH`, ni `free`, `day` y `days` |
| 18 | **Con el barbero:** contesta cara a cara «¿cuántas horas trabajás a la semana?» **antes** de ver la pantalla, y se compara con lo que marca; se mide cuánto tarda y si encuentra «Otro número» | solo la hace una persona real |

**No comprobado**
- iPhone, la letra del iPhone (más ancha: una frase de tarjeta podría bajar a dos renglones a 360 o 390 px) y personas. Lo medido es una maqueta en Chromium; el flujo se probó con 33 comprobaciones que fallan si el cálculo o el espacio de «No sé» se rompen. No se probó en la app real.
- A 320 × 568 el botón «Ver mis horas» queda bajo el borde (213 px) y «Más abajo» tapa un renglón. A 390 × 844 entra con 74 px de sobra. Safari con barras: no medido.
- Cómo choca con v7.57 (Ajustes a pantalla completa y la pregunta del ingreso). Se repite la lectura de líneas y la búsqueda de pruebas antes de construir.
- Si las tarjetas se sienten «cute» o de formulario, y si el barbero encuentra «Otro número»: se juzga con él y con la beta.

---

#### U7 · W1–W11: las once «a»

**Decidido (Wilmer, 6 oct):** todas las recomendadas, las «a» de `docs/investigacion/2026-10-05/v756/CIERRE.md` (l. 125–176) («voy a confiarte»). W11 no tiene «a»: se toma lo recomendado en cada uno de sus cinco puntos. Lo que dice cada una, en palabras de la app:

| W | Decidido | Qué se construye o se escribe | Versión |
|---|---|---|---|
| W1 | Con las deudas en ₡0, la tarjeta de Hoy cuenta el período como el recibo y Tu plata: «{total} en total» con lo pagado en el período. Mismo texto de `focus_done_b` (en modo libre, `focus_done_b_nf`). Un solo «mes» en toda la app (6l R6 a) | Código (v7.59: cambia un número) | v7.59 |
| W2 | «Cambiar» de «Pago a deudas», sin deudas con saldo, abre «Historial de pagos», igual que la fila de Tu plata (6l R6 a). Sin texto nuevo | Código | v7.59 |
| W3 | En pantallas bajas el marco del recorrido de Tu plata (paso 2) puede dejar afuera las últimas filas y el total. Queda así | En el spec: en 6l R, «a 360 y 320 px el marco del recorrido puede dejar el total afuera» pasa a «en pantallas bajas (menos de unos 740 px de alto) el marco puede dejar afuera las últimas filas y el total». Sin código | v7.58 (spec) |
| W4 | «Es la más pequeña.» (T7) aplica siempre que la tasa de arriba no es clara, con **2 o más** deudas (antes, 3 o más). Cambia la regla 11 de 6l S. Sin texto nuevo | Código | v7.58 |
| W5 | Empate en la tasa más alta con órdenes distintos: Tu plan dice `plan_aval_tie` (abajo). Hoy dice «la más cara» | Código y texto | v7.58 |
| W6 | Paso 4, cuando la bola de nieve elige por los pagos de este mes una deuda que a la vista es más grande: `wz4_why_small_month` (abajo) | Código y texto | v7.58 |
| W7 | Un préstamo al 0 % es deuda sin intereses: si las demás son compras a cuotas, las horas de Hoy cuentan todo (l16 c: 189 h y ₡820,000). El spec: en 6l S, D9 y «Detalles fijados al construir v7.56», «un préstamo al 0 % cuenta como hoy» pasa a esa frase | Solo el spec (el código ya lo hace) | v7.58 (spec) |
| W8 | «Más abajo» no tapa el título de la tarjeta de Hoy («Todo lo de este mes está pagado»), como ya no tapa los avisos de error. Lo demás del texto de la tarjeta se puede tapar (6l S, D2) | Código | v7.58 |
| W9 | Los montos de ocho cifras en una fila del recibo a 320 px se aceptan: pasa desde unos ₡13 millones por fila. Con ₡20,000,000 en una fila, en español se corre 2 px y en inglés 16 px, dentro de la pantalla | Nada. Queda como límite conocido | — |
| W10 | El recibo a menos de 360 px queda como está tras v7.56: «Cambiar» en columna, «Lo básico (tu cálculo)» en 3 renglones, inglés en columna | Nada | — |
| W11 | De gusto, después de la primera tanda de la beta: «Historial de pagos» sin la segunda raya (`#paysCard .door{border-top:0}`); el renglón chico de Deudas que corta solo en « · »; la fila del ahorro sin monto al mes se queda; `text-wrap:balance` en el título de Hoy; el espacio entre tarjetas se queda | Código chico, sin medir | después de la primera tanda |

**Textos nuevos (W5 y W6; nombres de clave propuestos)**

| Clave | Español | English |
|---|---|---|
| `plan_aval_tie` | Primero {name}, una de las más caras ({apr}% al año). | First {name}, one of the most expensive ({apr}% a year). |
| `wz4_why_small_month` | Con los pagos de este mes, es la más pequeña. | With this month's payments, it is the smallest. |

**Pruebas que tienen que poder fallar** (`pruebas/lista6l/`, corredor `listatest.py`; las escribe quien no construyó)

| # | Qué comprueba | Se rompe si… |
|---|---|---|
| 1 | **W1:** 3 deudas en ₡0, último pago de ₡50,000 el 28 de setiembre, día de pago 24, hoy 3 de octubre: la tarjeta de Hoy dice «₡50,000 en total», el recibo «Pago a deudas −₡50,000» y Tu plata «Tus pagos de este mes · ₡50,000» (los tres, el mismo número). Falla con v7.56, que dice ₡0 | la tarjeta cuenta otro período que el recibo |
| 2 | **W2:** sin deudas con saldo, «Cambiar» de «Pago a deudas» abre «Historial de pagos» y no «Cuánto pago al mes» | abre «Cuánto pago al mes» |
| 3 | **W4:** con 2 deudas, la tarjeta «No la sé» de ₡2,000,000 y el préstamo de ₡2,600,000 con cuota grande: el paso 4 dice «Es la más pequeña.» y no «y también la que cobra más intereses» | solo aplica con 3 o más |
| 4 | **W5:** dos deudas empatadas en 36 % con órdenes distintos: Tu plan dice `plan_aval_tie` y no «la más cara… la que cobra más intereses» | sigue diciendo «la más cara» |
| 5 | **W6:** préstamo de ₡2,400,000 contra tarjeta de ₡2,000,000: el paso 4 dice `wz4_why_small_month` y no «Es la más pequeña…» a secas | queda el texto de antes |
| 6 | **W8:** a 320 px, **en español y en inglés**, con «Todo lo de este mes está pagado» (y su título en inglés), la píldora «Más abajo» no se cruza con el título de la tarjeta durante sus 6,5 s | la píldora tapa el título, también si es solo en inglés |
| 7 | **W7 (control, no hay prueba nueva):** con solo compras a cuotas y un préstamo al 0 %, las horas de Hoy cuentan todo (189 h y ₡820,000). **Ya pasa con v7.56**, porque el código ya lo hace (W7 es solo spec): lo cubre `pruebas/lista6l/l16.py`, caso (c) (docstring l. 5 y la lista de casos); se ve fallar solo con la mutación de la columna siguiente (con ella falla solo el caso c; corrida el 6 oct sobre una copia fuera del repo) | **(control)** la mutación: en la tarjeta de Hoy, `hot=S.debts.some(d=>d.balance>.005&&d.apr>0)` pasa a `hot=S.debts.some(d=>d.balance>.005&&(d.apr>0||d.type==='loan'))` (`index.html:1565` en v7.56): el préstamo al 0 % cuenta como deuda con intereses y las horas dejan afuera las cuotas (23 h y ₡100,000 en vez de 189 h y ₡820,000) |
| 8 | Paridad ES/EN de `plan_aval_tie` y `wz4_why_small_month`, con los mismos marcadores `{name}` y `{apr}` | falta uno en inglés |

**No comprobado:** W3 y W10 **no se ven en el iPhone de Wilmer** (440 pt de ancho; W3 pasa en pantallas de menos de unos 740 px de alto y W10 en menos de 360 px). Se decidieron con capturas de Chromium (`docs/investigacion/2026-10-06/beta5/capturas/w3-recorrido-375x667.png`, `w8-hoy-pagado-320.png`, `w10-recibo-320.png`). W8 y W9 tampoco en iPhone ni en Safari. El español de `plan_aval_tie` y `wz4_why_small_month` sale de `CIERRE.md`; el inglés es propuesta de este spec.

---

#### Orden de construcción (después de v7.57)

Cada versión cierra igual: el spec antes que el código (6l U); un commit por cambio; pruebas escritas por otro agente y vistas fallar; caché arriba (regla 3); la suite completa leída valor por valor; `revisor-iphone` si algo se ve distinto; `revisor-entrega`; y el respaldo de v7.16 restaurado otra vez en esa versión (U1, prueba 5). **Todo pasa por `beta-prueba` antes de `beta`:** primero se sube a `beta-prueba`, Wilmer la ve, y con su sí pasa a `beta`. Las pruebas nuevas entran a la lista de `CLAUDE.md`. Si algo no pasa la revisión, la beta espera: no sale a medias («el beta lo quiero lanzar bien construido»).

| Paso | Qué entra | Necesita |
|---|---|---|
| **Wilmer, ahora** | (1) El cuadro 5508 del BCCR, fila «II semestre 2026», desde su teléfono (U2). (2) Prueba 2 de U3: mandarse el enlace por WhatsApp y tocarlo (¿abre Safari o se queda en WhatsApp?). (3) Las respuestas del barbero sobre el local y la Caja (U5). (4) Los nombres de los botones de iOS al agregar a inicio, con captura (U3) | Su tiempo |
| **Sin Wilmer, ahora** | Pegar 6l U en el spec. Copiar `p13/` al repo. Nota en BITÁCORA (solo se agrega) y corregir `PLAN-PRUEBAS-BETA.md` l. 279 (U3). Pasada en Chromium con agente de Android (U3, prueba 4) | Nada |
| **v7.57** | 6l T (en construcción), y, en dos commits propios, quitar `app/presupuesto.html` de `beta-prueba` (con los dos casos de `v751/v750-1` y `v751/v750-3` que lo abren, que se saltan sin el archivo: U1, cuatro pruebas) y poner el `noindex` en su `netlify.toml` (U1). Va a `beta-prueba`. En el iPhone de Wilmer: 6, 7, 10, la tira de 4, T4c, T4d, instalar, sin internet, subir de versión, atrás, 4G (U1, prueba 7). Con su sí pasa a `beta`, todavía solo para él y **con la fila del respaldo a la vista: en `beta` no se enciende hasta v7.61** (U1) | Su iPhone |
| **v7.58 · Textos** | Lo de 6l S planeado para esta versión (1 hoja, 9, D10, D3, D8, D7 frase, D6, 11/T7, D5). W4, W5, W6 y W8. En el spec: W3 y W7 | Nada |
| **v7.59 · Matemática** | Lo de 6l S (8, pago a medias, D1, D7 fila), W1 y W2, y **U2** con su párrafo «Con 6l S», el saldo de inicio de cualquier mes (no solo el de hoy), `RATE_CAP_HASTA` y el caso nuevo de `mathcheck.py`; las pruebas que usan `pTotal`, `pInt` o `pay-confirm` se ponen al día en el mismo commit (U2, «Pruebas que se rompen») | El cuadro 5508 |
| **v7.60 · M** | Montos con separador de miles mientras se escriben (6l M, ya decidido). Va antes de la beta para que nadie la vea cambiar a la mitad | — |
| **v7.61 · No perder datos** | **U3** (tarjeta de instalar, tarjeta de copia, `bkAt` y `nudge`, `okFile`) y, de U1, el respaldo escondido **y apagado** con `SW_RESPALDO` (se va también `sy_install`; el motor no sube nada: U1, prueba 4b). En el mismo commit, las 19 pruebas que usan el respaldo encienden `window.HC_RESPALDO=true` (U1, «Pruebas que necesitan el respaldo encendido») | Los pasos de iOS (U3) |
| **v7.62 · Ingreso sin día fijo** | **U5**: modo `free`, el enlace en la bienvenida, Ajustes, textos `_nf`, regla `NEW_KEYS`, .ics que cancela | Respuestas del barbero |
| **v7.63 · Horas** | **U6**: la pregunta, el contador «de 4», los dos avisos, Ajustes en semana, `tip11`. Va después de U5 porque las notas del barbero usan `onbData.days` | — |
| **v7.64 · Lista para la beta** | **U4**: «Contanos», `APP_V`, la guía y la encuesta al día, el plan de pruebas al día. Va de última porque la guía y la encuesta describen la app terminada | — |
| **Ensayo** | Wilmer, en su iPhone, con la URL final de `beta`: el recorrido completo como persona nueva; `whatsapp://` y `wa.me` desde la app instalada. **Un Android prestado:** abrir desde WhatsApp, instalar y «Contanos» | Su tiempo y un Android |
| **Beta** | 5 a 8 personas. Desde aquí, todo arreglo pasa por `beta-prueba` antes de `beta` | Su sí |

**Por qué este orden**
- La matemática va antes que lo nuevo (regla 10): el interés y W1/W2 cambian números que la guía y la encuesta van a nombrar.
- M va antes de la beta: cambia cómo se escribe cada monto.
- No perder datos va antes que el ingreso: le toca a todos.
- El ingreso va antes que las horas: la nota del barbero en la pregunta de horas necesita los días.
- «Contanos», la guía y la encuesta van de últimas: describen la app terminada.

**Antes de pasar cualquier cosa a `main`:** `BETA=false` (U4, prueba 2, sobre lo que va a `main`), mirar Usage en Netlify y revisar el diff de `netlify.toml`: el `noindex` de la beta está en el de `beta-prueba` y `beta` (U1, prueba 6), y no puede viajar a `main` (la página de producción saldría fuera de los buscadores).

**Queda para después de la primera tanda:** el respaldo con los paquetes 3–4 y el abogado; la prueba con 5 parejas; la quincena y la semana con su propio día de pago; `payday:30` para todos al salir de la bienvenida; W11; los stickers que faltan; dominó o bolinchas; «setiembre» o «septiembre»; el presupuesto PRO.

**Fecha que no se mueve:** la tasa «No la sé» se actualiza en enero de 2027. Desde v7.59, una prueba falla sola si pasa la fecha (`RATE_CAP_HASTA`). Si la beta sigue en enero, eso bloquea.

---

#### Lo que no se pregunta más

Decidido por Wilmer el 6 oct; no se vuelve a preguntar:
- **Código de la beta:** sale del prototipo (v7.57 en adelante), sin el presupuesto PRO.
- **Respaldo automático:** escondido en la beta; queda la copia en archivo con recordatorio.
- **Bóveda:** por contexto, ya construida en `beta-prueba`; sin variable de Netlify.
- **«Ya pagué» con el interés:** opción A, con `pay_int_over` corregido.
- **No perder datos:** la bienvenida no pide instalar; tarjeta en Hoy y recordatorio de copia cada 30 días.
- **«Contanos»:** fila al final de Ajustes, solo en la beta, abre WhatsApp con el mensaje escrito; el número es el de la encuesta; la línea técnica con «·» se aprobó como lista, no como frase.
- **Guía y encuesta:** solo en español; la encuesta, recortada a 5 minutos.
- **Ingreso sin día fijo:** enlace «¿Te entra por día o por semana?» en la pregunta del ingreso y también en Ajustes; el barbero gana por día.
- **Horas:** a todos, como última pregunta, opción B; «No sé» = 40 h = 173; reloj de arena; «Borrar todo» las reinicia.
- **W1–W11:** todas «a».
- **Sin «Apartá unos ₡X por semana».**

Revisión: tres rondas de revisor independiente; lo que quede se cierra al construir, con pruebas escritas por otro agente.
