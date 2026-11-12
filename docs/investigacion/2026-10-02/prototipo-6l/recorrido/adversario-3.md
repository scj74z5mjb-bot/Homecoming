# Adversario del recorrido, ronda 3 (proto/tour @ e535087)

Veredicto: **NO pasa**, por tres bloqueantes chicos. Lo de fondo aguanta todo lo que le tiré:
- el recorrido quieto con el dedo;
- el marco pegado;
- «Tu plan» con la cajita entera;
- el final sin salto.

Lo que falla está en los bordes:
- girar el teléfono;
- la forma E a 320;
- los primeros 170 ms del consejo «Tu plan» a 320.

Material en `adv-r3/`. Todo corre como el artefacto: visor > página con la barra «Prototipo» > iframe aislado `app.html`, armado desde HEAD sin service worker ni manifiesto.
- **Scripts:**
  - `probe.py` y `matrix.sh`: la matriz.
  - `plan3.py`: «Tu plan», formas A–E, en es y en.
  - `formE.py`: el borde del marco cuadro por cuadro.
  - `rot.py` y `rot2.py`: girar el teléfono y el teclado.
  - `land.py`: acostado con alturas reales.
  - `open.py`: la apertura.
  - `rer.py`: volver a dibujar y el aviso.
  - `jarS.py` y `jarW.py`: el tarrito.
- **Capturas** en `adv-r3/shots/`.

Antes de probar miré los cuadros de Wilmer:
- hoja a-01: el marco se queda atrás al bajar y termina en «Ver los 3 pagos del mes»;
- hoja b-02: «₡520,000» iluminado y la tarjeta tapando el resto. Además, el aviso «Logro nuevo: Tu plan armado» encima de la tarjeta del recorrido (b#31).

## Lo que aguanta (medido con requestAnimationFrame)
- **Matriz de 16 casos:** 320×568, 390×664 y 440×720, día y noche, «El de siempre», «Tarjeta cara» y persona nueva. Dos casos no arrancaron por mi servidor (el iframe no cargó); no es la app.
  - En cada paso: 4 arrastres táctiles con inercia, `synthesizeScrollGesture` táctil y de ratón, rueda, y «Siguiente» con un arrastre a los 90 ms.
  - Resultado: la página se movió **0 px**, el desfase en reposo fue **≤ 0,5 px**, la tarjeta no tapó nada y no hubo scroll horizontal.
  - La única excepción es el tarrito por un camino que no existe en la app (ver menores).
- **«Tu plan»** (`plan3.json`, 74 corridas: 5 tamaños × día y noche × A–E × es/en, más «Tarjeta cara»):
  - A 390, 430 y 440, la cajita (#planHead, de «TU PLAN» a «Pagás…») queda **entera dentro del marco** y la tarjeta va aparte, en A, B, C, D y D en inglés.
  - A 320 y a 375×600 con D, el marco cierra encima de la tarjeta, sin ninguna línea cortada a media altura y sin rayas sobre las pestañas.
  - Lo miré en las capturas: `plan320-hoja.png` (A de noche; B, C y D de día; D en inglés).
  - A 320 se ve hasta «Pagás ₡520,000 al mes: ₡84,500 más que tus pagos.» (A, B y C). Con D se ve hasta «Al mes, en total», y en inglés hasta «On top».
- **Formas A–D en las dos claridades:** se ven.
  - B de día es una franja albaricoque tenue pero visible.
  - C, al terminar de crecer, no deja ninguna marca (así es la forma).
  - D a 320 no tapa nada del marco. En inglés va en dos líneas y empuja «Each month, in total» fuera del marco: queda oscuro y medio tapado por la tarjeta, no iluminado.
- **Terminar** (`fin.py`): en Deudas, Tu plata y Progreso, la página no se mueve ni un píxel.
  - Hoy vuelve arriba en 18 cuadros, como mucho 110 px por cuadro (tourtest final).
- **Volver a dibujar con el recorrido abierto** (`rer.py`): con render(true), con una deuda nueva que cambia el tamaño y con un aviso nuevo, el desfase es 0,5 px y la tarjeta no tapa. El aviso espera a que termine el recorrido.
- **Pruebas:**
  - Corrí `tourtest` en las partes tuplan, final, chica y formas: las cuatro salen con exit 0 y `"malos": []`.
  - Revisé el diff de pruebas `d9bdc00..HEAD`: primerusotest y v729test quedan **más duras**. Ahora la tarjeta no puede tapar el marco nunca, ni en «alto».
  - En tourtest, lo que se quitó se reemplazó por chequeos más estrictos: la cajita entera, ninguna fila cortada, ninguna raya sobre las pestañas.
  - No veo ninguna prueba debilitada.
- **Consola:** 0 errores de la app. El único 404 es el favicon de mi servidor.
- **«Más abajo»:** escondido durante el recorrido.

## BLOQUEANTES

### 1. Girar el teléfono: el marco persigue y, acostado con la altura real, se rompe
- **Lo que pasa al girar** (`rot2.py`, 440×720 ↔ 932×430, Hoy y Deudas):
  - Durante unos 250 ms (16 cuadros) el marco queda **306 px corrido** del lugar de lo iluminado y se desliza hasta alcanzarlo.
  - Al volver a vertical en Hoy, al final quedan además unos cuadros con **16 px** de desfase.
  - Es el «marco que persigue» de la ronda 2 y no se tocó.
  - Viene de `tourGo()` sin `mode`: `sl` anima el marco «en vuelo» desde la caja vieja cuando la página tiene que moverse.
- **Acostado con la altura real** (`land.py`): en el visor de Claude acostado quedan unos 300 px para la app (932×330, 844×300, 667×280).
  - En «Tu deuda en horas», «Hasta que te paguen», «Lo que te queda» y el tarrito, el marco queda en **15–38 px de alto**, o en **−5 px**. Se ve como una píldora vacía o como dos rayas sueltas.
  - La tarjeta va encima del contenido iluminado: `shots/land-hoja.png`.
  - En la pestaña iluminada, la tarjeta se sale por arriba (top −6, −36, −56 px).
  - A 320×300 (teclado o acostado chico), la tarjeta tapa entera «Hasta que te paguen» y el marco queda sin borde de abajo: `shots/rot-dark-t2-kbd.png`.
  - La app instalada está fija en vertical (manifiesto `orientation: portrait`). Safari y el visor de Claude sí giran.
- **Cómo arreglarlo:**
  - (a) En `resize`, colocar el marco **de una vez** en su lugar nuevo. Si hay que mover la página, hacerlo con `scrollTo` instantáneo y `tourLay()` en la misma tarea, sin animar desde la caja vieja: girar ya es un salto del sistema.
  - (b) Cuando ni la tarjeta compacta (`.cmp1`) deja al menos 120 px de marco (acostado o con la pantalla muy baja), no dibujar un marco de 15 px. Dos salidas: poner la tarjeta al costado de lo iluminado si el ancho da (acostado sobra), o pausar el recorrido con un aviso corto («Girá el teléfono para seguir»). Ese aviso es texto nuevo y tiene que aprobarlo Wilmer.
  - (c) Agregar a `tourtest` una parte «girar»: 440×720 → 932×300 → 440×720, desfase ≤ 2 px en cada cuadro fuera de la animación del sistema, el marco con ≥ 120 px o ninguno, y la tarjeta entera en la pantalla.

### 2. Forma E a 320: el borde del marco salta 28 px dos veces
- **Medido** (`formE.py`, 320×568, de noche): a los 4,69 s, el borde de abajo del marco pasa de **310 a 282 en un cuadro**. A los 6,58 s **vuelve a 310**, también en un cuadro.
  - Mientras está en 282 deja afuera «₡84,500 más que tus pagos.» (`shots/formE-E-320-05.png`).
  - A 390, 430 y 440 el borde se mueve 1 px.
  - Con A y C el marco no salta (`formE.py … A|C`).
- **La causa:** `tourRows` mide los dígitos escondidos de los carretes de `slotRoll` como si fueran filas (140 filas en vez de 18). `tourCut` corta según esas filas falsas, y cuando el carrete termina, el ResizeObserver vuelve a colocar el marco sin animar.
- **Cómo arreglarlo:**
  - En `tourRows`, quedarse solo con los rectángulos que se ven: descartar los que caen fuera de un ancestro con `overflow` recortado, o leer las filas de `.tour-mark` con su caja y no con sus dígitos.
  - O decidir el corte una vez por paso y no volver a calcularlo cuando cambia el contenido.
  - E no la pidió Wilmer, pero está en el selector del prototipo y él puede elegirla.

### 3. Al abrir «Tu plan» (y «Lo que te queda») a 320, la tarjeta cruza por encima del marco
- **Medido** (`open.py`, 320×568): durante **10 cuadros (unos 170 ms)** en Deudas y 5 en Tu plata, la tarjeta del recorrido (opacidad 0,08 → 0,55) tapa el marco hasta **152 px**.
  - Pasa porque la tarjeta ya está fija abajo y aparece a los 40 ms, mientras el marco todavía sube con la página desde y = 837.
  - Se ve en `shots/formE-E-320-02.png`: la tarjeta semitransparente encima de «Pagás…».
  - A 390 y 440, 0 cuadros.
- Es el mismo caso que Wilmer filmó, «la tarjeta tapa la tarjeta del plan», aunque sea por un instante.
- **Cómo arreglarlo:** en el caso `tall`, que la tarjeta aparezca cuando la página llega (al final de `tourScroll`, o con `delay` de `TMS`), no a los 40 ms. O que suba desde abajo de la pantalla. Agregarlo a `tourtest`: la tarjeta con opacidad > 0,05 no puede cruzar el marco en ningún cuadro, ni durante la apertura.

## Menores / decisiones
- **Tarrito (`jarDemo`) durante el recorrido:** la matriz da 165–282 px de desfase en Progreso, paso 1, porque `startTour('progress')` se llama desde Hoy con `jarPending` puesto. El tarrito se llena, se va a la derecha y deja el marco vacío unos 0,6 s.
  - Por los caminos reales (tocar la pestaña, o «¿Cómo funciona esta pantalla?» a los 0,9, 1,8, 2,8 y 3,6 s) da **0 cuadros malos** (`jarS.py how`), porque el render de `startTour` corta la animación.
  - Puede pasar si llega un respaldo del otro teléfono con un pago que llena el tarrito mientras el recorrido de Progreso está abierto. Arreglo barato: con el recorrido abierto, no correr `jarDemo` (dejar `jarPending` para después).
- **Aviso «Logro nuevo» al abrir:** `startTour` lo esconde, pero se ve desvanecerse arriba, sobre el marco, en el primer cuadro de la apertura (`formE-E-320-02.png`). Es breve.
- **Hoy vuelve arriba rápido:** 110 px por cuadro. Wilmer decide entre esto y quedarse donde está.
- **Los menores de la ronda 2 siguen igual:** el foco con Tab, el zoom con un dedo y la sacudida en cada intento de bajar. Esto último lo decide Wilmer: pidió «que las cajas no se muevan tanto».
- **A 430 y 440,** la línea que sigue a la cajita («Primero Tarjeta BAC…») asoma oscura entre el marco y la tarjeta. Está afuera, no tapada.
- **Del iPhone, sin poder cerrarlo aquí:** el `touchmove` cancelado dentro del iframe anidado del visor, y el teclado de iOS, que no cambia `innerHeight` (aquí solo lo simulé achicando la pantalla).
- El constructor dejó commits en `proto/tour`. Yo no hice ninguno ni toqué el árbol.

## Cómo llegué aquí
- **Qué supuse:**
  - que el visor de Claude acostado deja unos 300 px de alto a la app (no lo medí en un iPhone);
  - que la forma E cuenta aunque sea extra, porque está en el selector.
- **Qué pesé más:** la regla de la tarea («cualquier desfase visible > 2 px o salto, una tarjeta que tapa lo iluminado») por encima de si el caso es común. Por eso los tres bloqueantes son chicos y concretos.
- **Dónde tengo dudas:**
  - si el visor de Claude en el iPhone gira de verdad. Si no gira, el bloqueante 1 baja a menor, salvo la parte (a), que también vale para Safari;
  - todo es Chromium, no Safari.
- **Sesgo:** como adversario busqué romperlo. Por eso dejé escrito lo mucho que aguanta.
- **Skills:** no cargué ninguno. Era revisión y medición en el navegador, sin página, gráfico ni documento. `code-review` no aplicaba a romper el recorrido en el navegador.
