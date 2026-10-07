# Encargo I: Hoy, Deudas, Tu plata y Progreso con el lenguaje nuevo, sobre v7.57 (7 oct)

## Lo que dijo Wilmer
- «vamos viendo el resto de pantallas para ir adaptando todo al lenguaje nuevo, me debes esto».
- Las reglas están en `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md`, con sus palabras. **Leelo entero primero.** Los puntos 8 a 13 son de hoy.
- «recuerda de ser mindful con los agentes y usage»: un solo agente, sin subagentes, sin capturas de más.

## Regla de esta ronda (aprendida en la ronda F)
Construí **solo** lo que dice este encargo y `LENGUAJE.md`, con las piezas como Wilmer las vio. Nada de horas en grande, ni arte nuevo, ni colores nuevos, ni textos nuevos, ni pantallas que no estén acá. Si algo no se puede sin decidir otra cosa, no lo decidas: anotalo en NOTAS como pregunta.

## Base: v7.57, no v7.55
- **Copia de trabajo:** `scratchpad/maq-I/`. Salía de `scratchpad/maq-v757/` (es `git archive` de `proto/l-cambiar` @ 10ded26: `app/` completo). Hacé `cp -r maq-v757 maq-I` y trabajá solo en `maq-I/app/index.html`.
- **Para leer y buscar:** usá `scratchpad/maq-v757/index.sinwebp.html` (la v7.57 sin la línea `const WEBP=`). Para tu copia, hacé tu propio `grep -v '^const WEBP=' maq-I/app/index.html > maq-I/index.sinwebp.html` cada vez que necesites buscar, y **buscá solo ahí**. **Nunca** corras `grep`, `sed -n`, `cat` ni `head` sobre `maq-I/app/index.html`: esa línea pesa megas y ya se imprimió tres veces por error.
- **Para editar:** usá Python, que lee el archivo, reemplaza textos exactos (cada uno tiene que aparecer una sola vez; si no, pará) y escribe. Nunca imprimas el archivo.
- **Lo que ya está hecho, para copiar el cómo** (no el qué de v7.55):
  - `scratchpad/maq-H2/app/index.html`: Hoy H2 con 4 cajitas, Deudas en carrusel, dona grande y densidad dinámica.
  - `maquetas/H2/NOTAS.md`, `maquetas/H2/dinamico.patch` y `maquetas/G2/NOTAS.md`: el arte bajo de Hoy y de Tu plata.
  - Las capturas de G2 y H2 están en `scratchpad/maq-G2/capturas/` y `scratchpad/maq-H2/capturas/`.

**Lo que la v7.57 tiene distinto y hay que respetar:**
- «Hasta que te paguen» lleva a Tu plata, a «Cuando te pagan, en este orden» (`data-tab="savings" data-scroll="payOrder"`). El recibo ya no existe. La cajita hace eso mismo.
- Si no hay gastos básicos anotados, esa tarjeta muestra otro texto (`until_need_ess`) y otra puerta. La cajita tiene que manejar ese caso.
- Tu plata trae «Tu mes».
- Ajustes es una pantalla.
- Hoy tiene la píldora «Más abajo»: se queda.
- El recorrido de Hoy apunta a `#hoursCard`, `#untilCard` y la tarjeta del pago. Tiene que seguir funcionando: probalo.

## Qué construir

### Hoy (como H2, más lo decidido hoy)
- La tarjeta del próximo pago con el arte de la ventana arriba, en franja: el mismo recorte, velo y alturas de H2. Adentro van:
  - el monto grande;
  - «Ya pagué» en **albaricoque** (es el único botón albaricoque de la app);
  - «Ver los 3 pagos del mes».
- «¿Te cayó plata extra?» como fila, **sin ícono**.
- Las 4 cajitas en 2 × 2, como en H2: horas, hasta que te paguen, ahorro de emergencia y cuánto del camino llevás.
  - Son botones enteros con «›».
  - Los rótulos van en minúscula, con solo la primera letra en mayúscula, que es como ya están escritos en el diccionario. Sin `text-transform`.
  - Densidad dinámica como en `H2/dinamico.patch`.
  - Debajo de 360 px, en columna.
- Para el lector de pantalla, que cada cajita lea lo que se ve (rótulo y número), no solo el enlace. En H2 estaba mal por un error del encargo; acá se arregla. Si para eso hace falta un `aria-label`, que no arme frases nuevas: mejor sin `aria-label` y que lea el contenido del botón.
- «TU PRÓXIMO PAGO» sigue en mayúscula.
- «¿Cómo funciona esta pantalla?» va al **final**, con el ícono «?» de G1 (en `maq-G1` es la `.lico` de la fila `data-action=tour`).

### Deudas
- Arranca en carrusel, con el cambio a lista, como H2.
- La dona de «Debés en total», grande como en H2 (aro de unos 278 px a 390), con los **% afuera**. Quitá la variante «adentro».
- La hoja de la dona **sin el rótulo «Debés en total»** arriba del título «Lo que debés, deuda por deuda». El texto del centro del aro («Debés en total», debajo del monto) se queda.

### Tu plata
- La tarjeta «Lo que te queda» lleva el arte arriba, en franja, como G2 hizo con Tu plata y como la tarjeta del pago en Hoy. Su contenido de v7.57 queda igual.
- «¿Cómo funciona esta pantalla?» va al final, con el «?».
- Las flechitas, alineadas (abajo).
- **Nada más.** No agregues cajitas: eso es pregunta para Wilmer. Los rótulos de las tarjetas se quedan como están, en mayúscula. Los botones siguen azules.

### Progreso
- «¿Cómo funciona esta pantalla?» va al final, con el «?».
- Las flechitas, alineadas.
- El tarrito queda igual, sin recortar. Nada más.

### Flechitas, en las cuatro pestañas (regla 11 de LENGUAJE)
- A 390 de ancho, en la columna derecha, todas las «›» terminan en **347 px**, el borde de adentro de las tarjetas.
- Las filas sueltas («¿Te cayó plata extra?», «¿Cómo funciona…?») se meten hasta esa línea.
- Las cajitas llevan la «›» a la misma distancia de su borde derecho. Así, la cajita de la izquierda queda pareja con la de la derecha.
- A 320 y 360 vale la misma regla: el borde de adentro de las tarjetas.
- Medilo con un guion: la lista de los `right` de cada `.chev` por pestaña.
- En H2 terminaban en 348, 370 y 362. En la v7.57, casi todas en 347; solo «¿Cómo funciona…?» en 370 y «Cuánto del camino llevás» en 351.

## Reglas que no se rompen
- **Archivos prohibidos:**
  - No abras ningún `.xlsx`.
  - Nunca imprimas la línea `const WEBP=` (ver arriba).
- **Lo que no se cambia:**
  - `:root`: sin colores nuevos.
  - El logo y la barra de 4 pestañas.
  - El arte: ni nuevo ni dibujado con código.
  - El diccionario: ni textos nuevos ni frases armadas con pedazos.
  - Expresiones regulares: sin `(?<`.
  - La matemática no se toca.
- **Lo que tiene que cumplirse:**
  - `esc()` en todo texto del usuario.
  - Sin desborde a 320, 360 ni 390, de día ni de noche.
  - Sin errores de consola.
- **Repo:**
  - No toques `app/`, `pruebas/`, `servidor/` ni el spec del repo.
  - No hagas commit ni push.
  - Sin nombres de modelos en archivos.
- **Navegadores:**
  - Chromium: `export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`.
  - WebKit de Playwright: una captura de control de Hoy y de Tu plata.

## Medidas (cada una tiene que poder fallar: mostralo una vez)
1. **Desbordes, letra mínima de 14 px y botones de al menos 44 px:** en Hoy, Deudas, la hoja de la dona, Tu plata y Progreso; a 320, 360 y 390; de día y de noche.
2. **Flechitas:** los `right` de cada `.chev` por pestaña, a 390 y a 320.
3. **Sin bajar, en Hoy, con áreas seguras de iPhone:** inyectá `html{padding-top:47px} nav.tabs{padding-bottom:calc(6px + 34px)}` a 390 × 844. Además medí 390 × 664 y 375 × 667 sin inyectar. Contá cuántas de las 4 cajitas quedan enteras y si el pago y «Ya pagué» se ven enteros.
4. **El recorrido de Hoy:** que cada paso encuentre lo que señala.
5. **Errores de consola.**

## Qué entregar
1. **Capturas** (PNG con `device_scale_factor=2`, reloj fijo `2026-10-05T15:00:00`, `loadDemo('base')`, `S.name='Wilmer'`, recorrido y consejos vistos, `.toast{display:none}`):
   - Hoy, Deudas, Tu plata y Progreso a 390 × 844, de día y de noche. Tu plata y Progreso en página entera.
   - Hoy a 375 × 667, de día.
   - La hoja de la dona a 390 × 844, de día.
   - Todo en `maq-I/capturas/`. Miralas una por una.
2. **Imágenes comparativas** en `docs/investigacion/2026-10-05/finerd/imagenes/`, JPG, «v7.57 como está» al lado de «con el lenguaje nuevo»:
   - `i-hoy-390-dia.jpg`;
   - `i-deudas-390-dia.jpg` (con la hoja de la dona);
   - `i-plata-390-dia.jpg` (página entera, se puede recortar en dos);
   - `i-progreso-390-dia.jpg`;
   - `i-noche-390.jpg` (las cuatro de noche);
   - `i-flechas.jpg` (un recorte de la columna derecha de Hoy, antes y después).
3. **`docs/investigacion/2026-10-05/finerd/maquetas/I/NOTAS.md`**, con este orden:
   1. qué es;
   2. archivo y líneas tocadas;
   3. medidas con números;
   4. lo que no cabe o no se pudo;
   5. preguntas para Wilmer;
   6. «No comprobado en iPhone ni en Safari real».
   
   Al lado va `index.html.patch` contra la v7.57 sin la línea `const WEBP=`: el `maq-v757/index.sinwebp.html` contra el tuyo sin esa línea. Comprobá con `patch --dry-run` que da la copia exacta.
4. **Resumen final corto** (máximo 25 líneas): qué hiciste, las medidas en tablas cortas, lo que no cupo y las preguntas.
