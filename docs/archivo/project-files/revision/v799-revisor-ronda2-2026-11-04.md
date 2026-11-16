# v7.99 · ronda 2 del revisor (Fable) · 4 nov 2026

**Veredicto: OK con cambios.** Los arreglos de e2f8e539 y e737a4ec resuelven los hallazgos de los dos informes y no meten nada que rompa. Queda uno nuevo, chico, que viene del arreglo 5 del revisor 1 (el carro de noche puede pasar sin cuerpo la primera vez si la red es lenta) y dos notas de proceso. Nada de esto está comprobado en iPhone.

Rama proto/v799, 6ad50315 → 1aa13979. Todo corrido sobre una copia (`scratchpad/app799`) en Chromium 1243; la copia de ebe2e1a7 y la de e2f8e539 salieron con `git archive` (solo lectura). Guiones y salidas en `scratchpad/r2/` (`sonda_r2.py`, `sonda_d.py`, `*.log`).

## Hallazgos de los dos informes

| # | Hallazgo | Estado | Prueba |
|---|---|---|---|
| R1-1 | `screen` de la luz aislado por los `transform` | **arreglado** | e2f8e539: la luz en `.bz-espejo.bz-luz-e` (`index.html:389`, 2102). `ay` en HEAD: `luz_mezcla_con_la_calle` con 12,644 px distintos (mínimo 1,800); en ebe2e1a7, 739 → falla. |
| R1-2 | `ay` no podía fallar (leía solo el estilo) | **arreglado** | `ay.py` compara la foto con `screen` contra `normal` forzado. Lo vi fallar con ebe2e1a7: 7 comprobaciones en rojo, controles en verde (`r2/ay-ebe.log`). |
| R1-3 | No comprobado en el teléfono; `aw-b` sin `offsetTop` | **a medias (lo que se puede)** | `aw-b` ya mide con `offsetTop` 100 a 390 y 440 (`6aa1a57f`). Lo del teclado real, la barra ∧∨✓ y la app instalada siguen sin comprobar; el spec 6aw.5 lo dice. |
| R1-4 | Nombre medido con `canvas` | **arreglado** | `bgNameFit` mide con un `<span>` escondido que copia la letra del campo (`index.html:3119`); se vuelve a medir con `document.fonts` (3120). `aw-d` pasa en HEAD. Un solo span en `body` después de abrir la hoja 5 veces (sonda F). |
| R1-5 | La entrada esperaba las 8 piezas de noche | **arreglado, con efecto nuevo** | `bzArranca` filtra `.bz-noche .bz-espejo` (2136). Sonda D: de día, con el cuerpo de noche 12 s tarde, `bz-listo` a los 613 ms. Ver «Nuevo 1». |
| R1-6 | ESTADO/MEMORIA sin cambios; spec y código juntos; `cazatest`/`flechatest` rc=1 | **no arreglado** | `docs/ESTADO.md` y `MEMORIA-CORTA.md` no existen en proto/v799 (`git ls-files docs`): viven en otra rama. e2f8e539 y e737a4ec traen spec y código juntos otra vez. La tanda `todas799` volvió a arrancar a las 18:43 (4 registros al escribir esto): no puedo decir que `cazatest` y `flechatest` ya pasaron. |
| R2-1 | La calle no volvía a medir; el título se cortaba arriba | **arreglado** | `.bz-calle{justify-content:flex-start}` + `.bz-texto{margin-block:auto}` + `ResizeObserver` (423, 2125). `.bz-texto` es el único hijo de `.bz-calle`, así que sin crecer queda igual que antes. `ax-crece` pasa en HEAD y falla en e2f8e539 (`r2/r2tests-e2f.log`). Sonda A: el h1 queda 6 px bajo la calle antes y después de crecer, a 6 tamaños. |
| R2-2 | Campo tapado por «Anotar el pago» al escribir intereses | **arreglado** | Oyente `input` en `#sheet` (3115). `s9_tapado.py` en HEAD: a 440/390/360/320, el campo queda en 376–424 con la fila en 444 (antes bajaba a 432–480). `aw-b-escribe` pasa en HEAD, falla en e2f8e539. |
| R2-3 | La hoja saltaba con cada aviso del `visualViewport` | **arreglado** | `kbEl` y `nuevo` (3114). `s11_salta.py`: la persona sube a 0, tras `scroll` y `resize` sigue en 0. `aw-b-quieto` pasa en HEAD, falla en e2f8e539. |
| R2-4 | Nombre de 30 letras a 320 cortado sin aviso | **arreglado** | `text-overflow:ellipsis` en `.sheet input.bg-name` (866) y la medida nueva. `aw-d-largo` pasa en HEAD, falla en e2f8e539. |
| R2-5 | Con zoom, la hoja quedaba subida al cerrar el teclado | **arreglado** | `shKb` solo devuelve con zoom si el teclado sigue o la hoja no está en `kb` (3109). `s4_teclado.py`: «zoom, teclado se cierra»: `kb:false`, `bottom` = alto de pantalla, en los 12 contextos. Sin prueba propia en `pruebas/v799` (queda la de `aw-b` «zoom no mueve»). |
| R2-6 | WebKit puede no mezclar dentro de capas animadas | **sin cambio (nota)** | Sigue sin comprobar en iPhone; la luz ya no está dentro del carro animado, pero su espejo sí se transforma (`scaleX(-1)`). |
| R2-7 | 320×568: la frase medio fundida tras «Empezar» | **sin cambio (diseño 6av)** | No es de esta tanda. |

## Lo nuevo que busqué (y lo que encontré)

**Nuevo 1 (baja; decide Wilmer o quien construye).** De noche, con red lenta, el carro puede pasar incompleto la primera vez. Como la entrada ya no espera al carro de noche, la pasada arranca a los ~6 s de abrir. Sonda D (390 × 844, noche, `barrio-carro-cuerpo-noche.png` con 12 s de retraso): `bz-fin` a 1.9 s; de 6.7 s a 10.2 s el carro cruza la calle con pozo, ruedas y luz cargados y **sin cuerpo**. Con la luz retrasada, pasa el carro sin luz. Antes (6ad50315) la entrada esperaba hasta 4 s más, así que el riesgo era menor. El cuerpo pesa 225 KB de los 586 KB. Arreglo chico: esconder el espejo de noche hasta que sus 8 piezas estén decodificadas (`Promise.all(decode)` → clase en el espejo), o esperar esas piezas solo cuando el tema es de noche. No medido en 4G.

Lo demás, bien:
- **ResizeObserver** (sonda A, 12 contextos: móvil y escritorio con barra clásica, 390 × 844/700/640/600 y 320 × 568/480): `bzMide` no corre en reposo (0 llamadas en 5 s), 1 al cambiar el idioma, 1 al crecer el texto, 1 al volver; `bz-apretado` no parpadea; sin «ResizeObserver loop» ni otro error en consola. Tocar el tema no la llama.
- **Oyente `input` sin teclado** (sonda B): `closeSheet` con el teclado abierto deja `kbSh=false` y `kbEl=null` (el `focusout` al vaciar la hoja corre `shKb`); en la hoja siguiente, escribir no mueve nada (`scrollTop` 0). Doble guarda: `kbSh` y la clase `kb`.
- **Rama del zoom**: con zoom y el teclado abierto no toca nada; con zoom y el teclado cerrado baja la hoja; al volver a 1, `kb` entra normal (`s4_teclado.py`, 12 contextos, sin errores).
- **Span de medir**: uno solo, `aria-hidden`, `visibility:hidden`, fuera de `#view`; `scrollWidth` 390 a 390 (no hay desborde). El texto va por `textContent` (regla 6).
- **Luz y reducir movimiento**: `.bz-carro{display:none}` (404) tapa también el `.bz-carro` del espejo de la luz; `ay` «quieto» pasa.
- **Reglas**: sin `(?<` ni cambios de I18N en el diff; caché `homecoming-v7.99` sin cambio y está bien porque `beta-prueba` sigue en v7.98 (6ad50315 no se publicó).

## Pruebas
- `v799test.py` sobre HEAD (copia, letra del contenedor): los 10 casos pasan, 1,840 comprobaciones, 0 en rojo, sin errores de consola, rc=0 (`r2/v799test-head.log`). `ay`: 12,644 px distintos con `screen` contra `normal`.
- Los cuatro del revisor 2 sobre e2f8e539: los cuatro fallan solo en lo que buscan (`al_escribir_a_la_vista` 8, `no_salta` 12, `termina_en_puntos` 4, `h1_no_se_corta_arriba` y `la_escena_se_volvio_a_medir` 12), con los controles en verde (`r2/r2tests-e2f.log`).
- `ay` sobre ebe2e1a7: falla (7 en rojo, controles en verde).

## Lo que no pude revisar
iPhone, Android, WebKit (teclado real, barra del teclado, app instalada, `screen` dentro de un espejo con `scaleX(-1)`). La tanda `todas799` completa (la corre otro; no la toqué). La letra angosta (`FONTCONFIG_FILE`) no la corrí en esta ronda. Skills: ninguno aplica a revisar código y pruebas.
