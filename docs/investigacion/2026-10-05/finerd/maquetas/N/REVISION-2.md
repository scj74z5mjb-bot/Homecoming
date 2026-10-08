# Segunda revisión independiente de la ronda N (regla 12)

Revisor: otro agente que no hizo el trabajo ni la primera revisión. Solo informó: no cambió `app/`, `pruebas/`, `servidor/` ni el spec; no hizo commit; no abrió ningún `.xlsx`; no imprimió la línea `const WEBP=` (todo se buscó en copias sin esa línea; el md5 se sacó con `grep … | md5sum`).

Guiones míos, en `scratchpad/rev-N2/` (carpeta nueva): `a1_mio.py`, `a1_dif.py`, `a3_mio.py`, `a3_pub.py`, `paridad.py`, `chk_en.py`, `cap_pub.py`, `comun2.py`. No usé los del que hizo el trabajo para concluir. Solo corrí su `g_a1.py` para ver si sus cifras se repiten (se repiten).

## Veredicto: se puede publicar diciendo X

Nada bloquea. El código de A1 y A3 hace lo que dice y nada más. X, tres cosas que Wilmer tiene que leer antes de abrirla:

1. **Las cajitas de «Ya pagué» ahora salen con «—»** hasta que toca el campo de intereses o pólizas. Eso lo decidió la coordinación, no él (NOTAS §9.1 lo dice). Lo que él eligió al ver yp-3 tenía números.
2. **N quita la hoja «como hoy» de «Ya pagué»** junto con yp-1 y yp-2. Si N reemplaza a M en su enlace, ya no puede comparar.
3. **No comprobado en iPhone, en Safari ni en el visor de claude.ai.** Solo Chromium y el WebKit de Playwright para Linux.

Mi recomendación: publicar N en un enlace nuevo (sin `url`), no encima del de M.

## Bloquea

Nada.

## Arreglar

**R1. El enlace de M no tiene candado.** `https://claude.ai/artifact/PhHGET3o7pqX7aPtCAaEBB` (ESTADO §4) no está en `.claude/enlaces-de-wilmer.txt`, así que ningún hook frena publicar N encima. `barra-N.html` dice en un comentario «mismas llaves que M: se sigue en el mismo enlace». Wilmer usó ese enlace para elegir yp-3. Si N lo reemplaza, pierde yp-1, yp-2, F1–F3 y las barras de 12 px. M se puede rearmar desde el repo (`maquetas/M/pub/armar_pub.py` más su parche); **no lo probé**. Falta decidir el enlace antes de publicar.

**R2. A1 evita la primera vista engañosa, no la afirmación.** Prueba: `rev-N2/cap/pub-yp3-390-light-1abrir.png` muestra «—» y «—»; `…-2foco.png` muestra «₡140,000» y «17 h» con solo tocar el campo (intereses sigue en 0, no se escribió nada). Es lo que NOTAS §9.1 dice («hasta que toques»). Pero NOTAS lo titula «ya no dicen algo falso por defecto»: quien toca y sale sin escribir ve el mismo número que la revisión anterior llamó falso. No hace falta cambiar nada; hace falta no venderlo como más de lo que es. También se queda en «—» si solo cambia el monto grande o la fecha (NOTAS lo dice).

**R3. Carpeta vacía `N/maq-N-pub/` dentro del repo** (sin archivos, git no la ve; creada el 8 oct a las 02:09). La dejó una corrida de `armar_pub.py` desde el repo, que falla porque ahí no están las maquetas. Si alguien la llena, saldría al visor. Borrarla (yo no cambio nada) y poner en `armar_pub.py` un aviso de que no corre desde el repo.

**R4. NOTAS §4 y §9.4 dan dos cifras para lo mismo.** §4: «1520 casos» de desbordes y «160 de 160» con falla al romper. §9.4: 1840 y 880 de 880 (ampliado). Salidas en `maq-N/salidas/` dan 1840/0 y 880/880. Poner en §4 una línea que remita a §9.4.

**R5. Nombres de modelos en documentos.** `REVISION.md:90` (commit `9fd177e`) y `pub/probar_N.py:337` listan nombres de modelos y empresas de IA como términos de búsqueda. ESTADO §7 dice «nunca nombres de modelos en documentos». Dudoso: son búsquedas, no atribuciones. Mi informe no los repite. Decidir si se quitan.

**R6. Skills (regla 11).** NOTAS §6 dice que ninguno aplicaba porque no se publicó. Al publicar la página ya aplica `Artifact` o `artifact-design`: cargarlo y decir cuál se usó.

**R7. Un solo commit (`d35e7ea`)** mezcla el parche con A1 y A3, NOTAS, una imagen y once guiones. Regla 2 pide uno por cambio. Es de maqueta y el parche es un solo archivo; peso bajo.

**R8. Guiones de `pub/cierre/`:** sin datos de Wilmer (solo «Wilmer» de pila en `S.name`), sin nombres de modelos, sin lecturas de la línea WEBP. `n-camino-img.py:7` lleva la ruta absoluta del repo en el contenedor (no es privada). Importan `SP/rev-N/comun.py`, que es del revisor anterior y no está en el repo: no corren desde ahí. NOTAS §9.8 lo dice.

## Preguntas

1. **¿Enlace nuevo o el de M?** (R1). Con enlace nuevo, ¿llave propia `maqN`? Hoy N usa `homecoming.v7.maqM`, `maqM.variantes` y `maqM.copia`, las de M. Si el visor comparte `localStorage` entre artefactos del mismo usuario, M y N se pisarían los datos. **No se puede saber sin publicar** (la revisión de la maqueta M ya lo dejó abierto). Cambiarla es una línea en `armar_pub.py` y `barra-N.html`.
2. **A1: ¿(a) «—», (b) números como en la v7.57, o (c) abrir «Cambiar» de entrada?** Es de Wilmer. Mi lectura: (a) es coherente con lo que se hizo con F1 en M; el costo es que quien paga sin tocar intereses nunca ve las cajitas con número.
3. **«Pesa menos de 16 MB»** (`probar_N.py`): no encontré de dónde sale ese límite. N pesa 5,96 MiB, 11 KB más que M, que Wilmer sí pudo abrir. Riesgo bajo; el límite real del visor no se sabe.
4. Las de NOTAS §9.7 (hoja «como hoy», «Sus datos» de una deuda, `fl-1` y el toque del monto, `fl-2`, heredadas de M) siguen abiertas y están bien planteadas.

## Comprobé y está bien

**1. El código.** `diff` de `maq-Nold/app` contra `maq-N/app` sin WEBP: solo 4 líneas de CSS (A3), el comentario de `tch` y una línea nueva en `upd()` de `shPay` (A1). `payConfirm` no está en el diff. Sin `(?<` (0 en N, en la maqueta y en el parche). Sin claves nuevas de diccionario: 985 en español y 985 en inglés, mismos marcadores, y el JSON de los dos diccionarios mide 122 812 caracteres en Nold, N y la maqueta publicable (idéntico).

**2. A1, mi prueba** (`a1_mio.py`, 28 comprobaciones; entra por el botón «Ya pagué» de Hoy, toca con `tap`, usa teclado). Cada una puede fallar:
- **Nold: 15 pasan y 13 fallan** (390 es, 390 en inglés, 320 noche; en WebKit 14/14). Fallan: tarjeta y préstamo al abrir, abrir «Cambiar», reabrir la hoja, cambiar solo monto o fecha, saldo menor que el pago, `pf-1` a `pf-4`, teclado.
- **N: 28 de 28** en Chromium: es y en, 390 y 320, día y noche. En WebKit 27 de 28; la que falla es el error de consola «Origin null» por abrir con `file://`, igual que en Nold.
- Casos: tarjeta (₡140,000 → ₡123,000 con ₡17,000 de intereses), Carro con pólizas puestas (₡197,000 y ₡109,000 con ₡88,000), saldo ₡50,000 con pago ₡140,000 (baja ₡50,000), pago imposible (—, aviso, no se guarda), compra a cuotas (número al abrir), reabrir (vuelve a —), `pf-1…4`, Deshacer después de pagar (el estado vuelve igual), pagar sin tocar (interés 0, saldo −140,000).
- **Diferencial** (`a1_dif.py`): 7 ejemplos × todas sus deudas × 6 montos × 4 intereses = **592 casos, 0 discrepancias** (356 préstamos, 212 tarjetas, 24 cuotas). Lo que N muestra al tocar intereses es lo que Nold mostraba al abrir; al abrir N da «—» salvo en cuotas; los avisos de pago imposible son iguales.

**3. A3, mi prueba** (`a3_mio.py`; oráculo por geometría y por píxeles, no por los selectores del CSS): mide dónde cae cada cajita (sangría, línea derecha, texto alineado con el contenedor) y busca la línea vertical en la captura.
- **Nold: 240 problemas** en 520 hojas medidas; 0 de 24 caminos con línea.
- **N: 0 problemas** en 520 hojas (base y house, es y en, claro y oscuro, 320/359/360/390/414) y en **616** hojas con los 7 ejemplos; **28 de 28** caminos con línea de 1 px. Hojas: camino, historial, pagos, entradas y salidas, total, mes, álbum, ¿Y si…? en 4 pestañas, ahorro, presupuesto, gasto del año, «Ya pagué», «Sus datos».
- WebKit (360 y 390): Nold 40 problemas de 52, N 0 de 52.
- A 359 px y menos queda en columna sin línea; a 360 hay columnas. Coincide con el CSS.

**4. La maqueta publicable.**
- Rearmé `armar_pub.py` en una carpeta mía (con el `barra-N.html` del repo) y comparé con `SP/maq-N-pub/index.html`: **`cmp` idéntico**. Trae los marcadores de A1 y A3.
- Sin manifest (0 apariciones), service worker apagado (`if(false&&'serviceWorker'…`), título «Homecoming maqueta N», llave `homecoming.v7.maqM` (como en `armar_pub.py`), sin doctype ni head ni body (los pone el visor).
- Carpeta: solo `index.html`, `stk/` (8 archivos) e `icons/` (4). **Sin `capturas/`**. `stk` e `icons` idénticos a los de la app. Las capturas del autor están fuera (`maq-N-pub-capturas`).
- **Envuelta como el visor** (esqueleto de `comun.py`, con y sin `body{margin:0}` y `[hidden]{display:none!important}`): A1 28 de 28 (Chromium y WebKit; a 320 noche en inglés también). A3 por el panel «Variantes → 2 · solo líneas» y el camino de Progreso: 12 de 12 (390, 360, 320; claro y oscuro; es y en), línea en 342–343 a 390 y en 312–313 a 360.
- La barra de N difiere de la de M solo en los grupos de opciones y sus textos (español con voseo); la lógica es la misma.

**5. Parche.** `patch --dry-run` pasa; aplicado a `maq-v757/index.sinwebp.html` da `cmp` idéntico a `maq-N/index.sinwebp.html` (md5 `cc8afebd…`); aplicado a la v7.57 con WEBP da `cmp` idéntico a `maq-N/app/index.html`. 42 bloques, 213 580 bytes. Cero apariciones de «WEBP» en el parche. **Línea `const WEBP=`:** mismo md5 en v7.57, Nold, N, la maqueta publicable y `origin/proto/l-cambiar`: `843b34cf…` sin salto y `196524d9…` con él; una sola línea en cada una.

**6. NOTAS.**
- **Guías:** bajé las páginas con `curl` (200 las tres). Citas de Apple literales: «If you need to let people drill into…», «Avoid adding an index… Because both the index and elements like disclosure indicators…», «Place a disclosure button near the content that it shows and hides». La de índice es sobre un índice alfabético y NOTAS lo dice, y marca como analogía propia lo que no es de Apple. Material (README de GitHub): «5. Trailing supporting text (optional)» y «8. Trailing icon (optional)» son partes separadas; «Decorative elements inside List items» existe. `m3.material.io` da 403 del proxy, como dice NOTAS.
- **Cifras que repetí:** `g_a1.py` desde el repo: Nold 20 pasan y 6 fallan, N 26 y 0. `igual.txt`: 33 distintas en la primera pasada = 18 esperadas (8 + 8 + 2) + 15 de ruido de animación (dona y álbum); NOTAS dice 18 y lo explica. Salidas: desbordes 1840 casos y 0 fallas, al romper 880 de 880, `probar_N` 267 de 267, toques 85 de 85.
- **Wilmer:** las citas atribuidas coinciden con `LENGUAJE.md` 23 a 28. «Decisión de la coordinación (no de Wilmer)» está dicho. «Lo viste así en M, no lo aprobaste aparte» coincide con «Abierto». Nada atribuido de más.
- Sin nombres de modelos en NOTAS ni en el parche ni en la maqueta publicable (solo el nombre de la herramienta de imágenes en dos comentarios de arte que ya estaban en la v7.57).

**7. Imágenes** (miradas con Read):
- `n-camino.jpg`: antes a 390 con «Semanas con pagos» corrido 16 px y sin línea; después a 390 con columnas parejas y línea; a 320 en columna sin línea; día y noche. Coincide con NOTAS §9.3.
- `n-cajitas.jpg` y `n-cajitas-noche.jpg`: «Sus datos» y yp-3 con `caja-1`, `caja-2` y `caja-3`, y abajo el celeste de M y «antes (M)». yp-3 muestra «—» y «—» en las dos. Coincide con NOTAS §1.

**8. Lugar.** `git status` limpio (salvo esta revisión). `app/`, `pruebas/`, `servidor/` y el spec sin cambios entre `9fd177e` y `d35e7ea`. `sw.js` de la maqueta sigue en `homecoming-v7.57`. Sin claves de examen ni material privado.

## No pude comprobar

- **iPhone, Safari de iOS, el visor de claude.ai.** Ni el gesto de dedo sobre el campo de intereses, ni el teclado del iPhone, ni `subgrid`, ni si el visor deja correr 5,96 MiB, ni si comparte `localStorage` entre artefactos.
- **`m3.material.io`:** 403 del proxy. Leí solo el README de GitHub.
- **Que Wilmer vea en N lo que vio en M:** M y N se armaron igual, pero nadie abrió N en el visor.
- **Rearmar M** desde el repo (R1): no lo hice.
- **`pruebas/` del repo:** no las corrí; N no toca `app/`.
- **Que la línea `const WEBP=` no se imprimió en la sesión del autor:** no tengo su terminal. Sí vi que el parche y los guiones del cierre no la leen.
- Mis pruebas filtran el 404 de la bóveda y el favicon de la consola; lo demás en consola fue cero errores.

## Cómo llegué aquí

- **Supuse** que `maq-Nold` es de verdad N antes del arreglo (el `diff` lo confirma: solo A1, A3 y un comentario) y que `maq-v757` es la base (su WEBP coincide con la de `origin/proto/l-cambiar`). No volví a decidir A1: revisé que haga lo decidido.
- **Pesé más** lo que Wilmer puede ver o perder: el enlace de M (R1), el «—» (R2) y la maqueta tal como la sirve el visor. Pesé menos los guiones y las cifras repetidas.
- **Dudas:** (a) R5 es interpretación de una regla; (b) mis pruebas y las del autor comparten Chromium, WebKit de Linux y los datos de `loadDemo`; el oráculo de A3 es geometría y píxeles, el de A1 es contra Nold, por eso pueden fallar y fallaron; (c) mis horas esperadas en A1 salen de monto ÷ (salario ÷ 173) y coinciden con `hoursAdd` por el historial de ese ejemplo, así que la prueba fuerte es el diferencial contra Nold.
- **Sesgos:** leí primero la revisión anterior y las notas del autor; pude buscar lo mismo. Lo compensé con el diferencial de 592 casos, la geometría de 616 hojas, la maqueta envuelta y la lectura directa de las guías.
