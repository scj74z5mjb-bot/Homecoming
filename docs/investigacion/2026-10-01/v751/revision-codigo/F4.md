# F4 · dayCheck dibuja encima del campo del aguinaldo · CONFIRMADO

Base: `67d7f8b` (v7.51). Comparado con `9666926` (v7.50). Worktree `wf_9fce0d22-9d9-4`, sin commits.

## 1 · Qué dice el código
- `app/index.html:2144` (HEAD):
  `function dayCheck(){… if(onb()||wiz||sheetOpen()||askOpen()||tourI>=0){setTimeout(dayCheck,30000);return;}render(true);}`
  No mira si hay un campo enfocado.
- `swFresh` (línea 1529) sí lo mira: `…||(a&&/^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName)))return;`. Las dos guardas no coinciden: es cierto.
- `dayCheck` entró en `302f676` (R2-03, v7.51). En v7.50 no existen ni `dayCheck` ni `swFresh` (grep en `v750.html`: 0).
- El único campo dentro de `#view` (lo que `render(true)` rehace) es `#agui`, en Tu plata (línea 1432). Guarda en `change` (línea 2131). Los demás campos están en hojas, la bienvenida o Armá tu plan, que ya tienen guarda.
- El adversario 1 de R2-03 ya lo había visto en el caso de la medianoche (`R2-03/adversario-1.md`, observación 1) y lo dejó como «decisión del integrador». Al integrar no se tomó.

## 2 · Reproducción (`repro.py`, Chromium 1194, reloj fijo, zona America/Costa_Rica, `loadDemo('base')`, aguinaldo guardado 1450000)
Se escribe 5000 con el teclado en «Monto del aguinaldo», sin salir del campo.

| caso | v7.51 (HEAD) | v7.50 |
|---|---|---|
| A · se oculta, el reloj pasa a 0:05 del 1/10, vuelve | campo **1450000**, foco perdido, `S.aguinaldo` 5000 | campo 5000, foco en el campo, guarda al salir |
| B · app abierta de 23:59:50 a 0:00:05 | campo **1450000**, foco perdido, `S.aguinaldo` 5000 | campo 5000, foco en el campo |
| C · `swFresh` con el campo enfocado | espera (`swPend` sigue true) | no existe |

Sin errores de consola en ninguno. Salida completa en `repro.out`.

### Qué pasa por dentro (`traza.py`)
En Chromium, al cambiar `#view.innerHTML` con el campo enfocado y escrito, Blink dispara `change` **dentro del render** (pila: `render ← dayCheck`), con el campo aún conectado y valor 5000. El manejador guarda 5000 y hace un `render(true)` anidado; después el render de afuera termina de poner el HTML que ya había armado con 1450000. Resultado en Chromium: **lo guardado (5000) y lo que se ve (1450000) no coinciden**, el párrafo «Con ₡… te sugiero» queda con el monto viejo y se cierra el teclado. Al tocar fuera el campo sigue diciendo 1450000 (`prueba_HEAD.out`, «1 al salir el campo dice 5000» falla).

En iPhone (WebKit) es peor: leí el código fuente.
- `Document::adjustFocusedNodeOnNodeRemoval` quita el foco con `FocusRemovalEventsMode::DoNotDispatch`, y el `change` solo se manda con `Dispatch` (WebKit main y `safari-7618-branch`). Al rehacer `#view`, **el `change` no llega y lo escrito se pierde sin guardarse**. Blink lo manda solo porque `OmitBlurEventOnElementRemoval` está apagado.
- Cambiar de app: en WebKit, `dispatchEventsOnWindowAndFocusedElement` manda `change` al perder la ventana el foco **solo desde `safari-7625-branch`**. Revisé `FocusController.cpp` en las ramas 7615 a 7624 y ahí no está (grep de `wasChangedSinceLastFormControlChangeEvent`: 0); en 7625 y main sí. Con un iOS anterior a esa rama, el escenario del hallazgo pasa tal cual: se escribe, se cambia de app, se vuelve otro día, y el monto se pierde. Con un iOS que ya trae esa rama, el monto se guarda al salir y al volver solo se cierra el teclado. No pude correr WebKit aquí (falló la descarga de `playwright install webkit`).
- Chromium, con un cambio de pestaña real (`explora_tab.mjs`, Xvfb, CDP sin Playwright): al ocultarse no llega `change` ni `blur`; `activeElement` sigue en el campo con 5000. En Android, al cambiar de app, Blink sí manda `change` (`TextControlElement::SetFocused(false)`), así que ahí lo malo es solo el caso de la medianoche.

**Regresión de v7.51: sí.** En v7.50 nada vuelve a dibujar `#view` por cambio de día.

## 3 · Arreglo (`parche.diff`, una edición en `app/index.html:2144`)
```js
const a=document.activeElement;if(onb()||wiz||sheetOpen()||askOpen()||tourI>=0||(a&&/^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName)&&$('view').contains(a))){setTimeout(dayCheck,30000);return;}render(true);
```
Con un campo enfocado dentro de `#view`, espera y vuelve a probar en 30 s, igual que con una hoja abierta. Al salir del campo, el `change` guarda y su `render(true)` ya pone el día. Si se tocó el campo sin escribir, el reintento de 30 s lo pone.

**Un primer intento falló, y está corregido.** Copiar tal cual la guarda de `swFresh` (cualquier INPUT enfocado) rompió `pruebas/v751/r2-03.py`, caso 2. Al cerrar una hoja, el foco se queda en su campo (`#pTotal`, oculto) porque `closeSheet` no lo mueve cuando la hoja se abrió desde `body`. Con eso Hoy nunca se ponía al día. Por eso la guarda cuenta solo un campo dentro de `#view`, que es lo único que `render(true)` rehace. `swFresh` recarga toda la página, así que ahí sí tiene sentido mirar cualquier campo. No es una inconsistencia que haya que igualar.

Reglas: grep `(?<` = 0. El texto reemplazado aparecía una vez. No hay texto visible nuevo, así que no toca I18N (invariantes: es=en=784). No toca la matemática. No suben el caché ni `sw.js`: eso lo hace quien integre.

### ¿Cambia algo visible?
No hay texto ni diseño nuevo. La conducta queda como la describe la nota v7.51 del spec (línea 976): «con algo abierto espera para no perder lo escrito». Lo único distinto: si a la medianoche el teclado está en el campo del aguinaldo, la fecha de Hoy cambia al salir del campo y no al instante. Hoy no se ve mientras se está en Tu plata.

## 4 · Prueba (`prueba.py`, usa assert, reloj fijo)
1. Escribir 5000, ocultar, volver a las 0:05 del día siguiente: el campo sigue en 5000 con el foco. Al salir se guarda 5000 (también en `localStorage`) y `lastDay` pasa al 1/10.
2. Escribir a las 23:59:50 y pasar la medianoche, más 65 s de reintentos: no se borra. Al salir se guarda y el día cambia.
3. Tocar el campo sin escribir: al salir, el reintento de 30 s pone el día.
4. R2-03 sigue igual: en Hoy, sin campo, volver al otro día cambia la fecha al instante.
5. El foco que queda en el campo de una hoja ya cerrada no frena el día: en 40 s, «Hoy es jueves 1 de octubre.».

- HEAD: exit 1. Seis fallas: casos 1 y 2, campo y foco perdidos; caso 1, el campo dice 1450000 después de salir.
- Con el parche: exit 0, `fallas: []`, sin errores de consola en los 5 casos.

## 5 · Suite con el parche (valores leídos con `leer_logs.py`)
| prueba | resultado |
|---|---|
| invariantes.py | exit 0; i1–i8 true; i6_leaks []; I18N es=en=784 ok; undo ok; errors [] |
| v751/r2-03.py | exit 0; `2_cerrada` «Hoy es jueves 1 de octubre.»; errores_consola [] |
| v751/r2-08.py | exit 0 (corrido con el primer intento; con el final corre dentro de v751test). Los `false` son los esperados por su assert (`8_bienvenida` onb y guardado) |
| hoytest.py, journey.py, v734test.py, v725test.py, v729test.py | exit 0; ningún `false`; listas de errores vacías |
| campostest.py | exit 0; los `false` son los rechazos que esperan sus asserts (okShared de datos malos, `malo` en a5, `dice_ya_anotaste` en a11) |
| v751test.py (38) | exit 0; corridas 38, pasaron 38, fallaron []; ninguna lista de errores de consola con algo (933 s) |

## Veredicto
**Confirmado**, regresión de v7.51 (R2-03), gravedad **baja**: solo pasa con el teclado en el campo del aguinaldo justo cuando cambia el día (a la medianoche con la app abierta, o al salir a medio escribir y volver otro día). No toca la matemática ni lo guardado de antes. En iPhone se pierde lo escrito. En Chromium lo guardado y lo que se ve no coinciden hasta el siguiente dibujo.

## Cómo llegué aquí
- Supuse que «perder lo escrito» importa aunque la ventana sea chica, porque el commit de R2-03 promete justo eso.
- Pesé más el código fuente de WebKit que mi recuerdo de cómo se porta Safari. Ahí cambió mi lectura: el adversario 1 decía que «al cambiar de app el change ya lo guardó», y eso solo es cierto con WebKit 7625 en adelante.
- Dudas: no probé en un iPhone. Tampoco sé con certeza a qué versión de iOS corresponde `safari-7625-branch`, ni si iOS manda «perder el foco» a la PWA al ir al fondo; supongo que sí, por `activityState`. Para cambiar de app en Chromium usé `visibilitychange` simulado y un cambio de pestaña real; un cambio de app real en Android no lo probé.
- Sesgo posible: el primer arreglo copiaba la guarda de `swFresh` porque el hallazgo pedía que coincidieran. La prueba r2-03 me mostró que era demasiado amplio.
