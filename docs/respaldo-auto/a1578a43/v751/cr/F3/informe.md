# F3 · dayCheck abre una cadena de setTimeout(30 s) nueva por cada visibilitychange/pageshow

Commit revisado: 67d7f8bba6e05e41e0e3d372132d7a991f5ab5bd (v7.51), `app/index.html` línea 2144.
Introducido en 302f676 («Arreglo: si cambia el día con la app abierta, Hoy se pone al día», R2-03). En v7.50 (9666926) no existe `dayCheck` ni `lastDay`.

## Veredicto: CONFIRMADO · regresión de v7.51 · gravedad BAJA · sin cambio visible

## El código

```js
// línea 1270
let tab='today',...,lastDay='';
// render(): solo la rama de Hoy/Deudas/Tu plata/Progreso, después de los return de onb() y wiz
lastTab=tab;lastDay=localISO();
// línea 2144
function dayCheck(){if(document.visibilityState!=='visible'||localISO()===lastDay)return;
  if(onb()||wiz||sheetOpen()||askOpen()||tourI>=0){setTimeout(dayCheck,30000);return;}render(true);}
document.addEventListener('visibilitychange',dayCheck);addEventListener('pageshow',dayCheck);
```

- `lastDay` se pone solo cuando se dibuja la vista principal. En la bienvenida (`onb()`) o al arrancar dentro de Armá tu plan (borrador `.wiz`) se queda en `''`, así que `localISO()===lastDay` nunca es cierto.
- Cada llamada (pageshow al cargar, cada visibilitychange a visible, el timer de medianoche) programa su propio `setTimeout(dayCheck,30000)`, y cada uno se vuelve a programar. No hay ningún identificador que evite duplicados.
- La cadena muere solo si (a) se dibuja Hoy (`lastDay` = hoy), o (b) un timer dispara con la app oculta. En iOS, con la app en segundo plano, el JS no corre, así que (b) casi no pasa y las cadenas sobreviven.
- Lo mismo pasa (acotado) con Hoy ya dibujado si cambia el día con una hoja abierta: cada vuelta a la app suma una cadena hasta que se cierra la hoja.

## Reproducción (repro.py)

Reloj fijo de Playwright (`clock.install`), un envoltorio de `setTimeout` que cuenta cada `setTimeout(dayCheck,30000)` y cada disparo, y `visibilityState` simulado. 10 minutos, 5 cambios de app (uno cada 100 s).

| Escenario | v7.51 (HEAD) | v7.50 |
|---|---|---|
| Bienvenida, modelo iOS (reloj quieto mientras está oculta) | 6 cadenas a la vez, 68 disparos en 10 min, 74 programados | 0 (no existe) |
| Bienvenida, Chromium/Android con 10 s oculta | 3 cadenas a la vez, 48 disparos | 0 |
| Recarga dentro de Armá tu plan, modelo iOS | 6 cadenas, 68 disparos | 0 |
| Después de terminar la bienvenida / salir de Armá tu plan (+31 s) | 0 pendientes: todas se apagan | — |

Salidas: `salida_head.txt`, `salida_v750.txt`. Sin errores de consola.

Precisión sobre el hallazgo: «about 120 wakeups» está inflado. Las cadenas empiezan en momentos distintos; medido da 68 (iOS) o 48 (Chromium). El mecanismo y las 6 cadenas sí son exactos.

## Impacto real

Cada disparo es una función de tres comparaciones que vuelve a programarse. No dibuja nada, no toca datos, no se ve. Se apaga sola al terminar la bienvenida o Armá tu plan. Costo: algunas decenas de despertares de un timer de 30 s mientras la persona está en la bienvenida; en batería es insignificante. Por eso es gravedad baja: es una fuga pequeña de timers, no un error que la persona note.

## Arreglo (parche.diff, una línea)

```js
let dayWait=0;function dayCheck(){if(document.visibilityState!=='visible'||!lastDay||localISO()===lastDay)return;
  if(onb()||wiz||sheetOpen()||askOpen()||tourI>=0){if(!dayWait)dayWait=setTimeout(()=>{dayWait=0;dayCheck();},30000);return;}render(true);}
```

1. `!lastDay` → si Hoy no se ha dibujado nunca, no hay nada viejo que poner al día; al salir de la bienvenida o de Armá tu plan, `render()` dibuja Hoy con la fecha de ese momento. Todas las salidas (`onbFinish`, `wiz-exit`, `wizBack` en el paso 0, guardar el plan, conectar otro teléfono) llaman `render()`.
2. `dayWait` → una sola espera de 30 s a la vez, no una cadena por evento.

Por qué no cambia nada visible: con `lastDay` vacío la cadena vieja nunca dibujaba nada (esperaba a que se cerrara la bienvenida o Armá tu plan, y para entonces `render()` ya había puesto `lastDay`). Con una hoja abierta, Hoy se pone al día hasta 30 s después de cerrarla, que es lo que dice el comentario de R2-03 («espera y prueba en 30 s»); con varias cadenas desfasadas podía pasar antes, por casualidad. Sin textos nuevos, sin `(?<`, sin texto del usuario. La edición reemplazó un texto que aparecía una sola vez. Falta subir el caché de `app/sw.js` cuando se integre a una versión (regla 3); el parche no lo toca.

## Prueba (prueba.py)

Tres casos con assert: bienvenida 10 min y 5 cambios de app; recarga dentro de Armá tu plan; Hoy dibujado, cambia el día con la hoja de pago abierta y lo escrito, 5 cambios de app, cerrar la hoja y Hoy dice «1 de octubre».

- HEAD (`headapp/index.html`, copia de HEAD con los mismos archivos al lado): **falla** (exit 1). Bienvenida 6 cadenas y 68 disparos; Armá tu plan 6 y 68; hoja 6 cadenas. Sin errores de consola. (`prueba_head.txt`)
- Con parche: **pasa** (exit 0). Bienvenida 0 programados; Armá tu plan 0; hoja 1 espera como máximo, lo escrito sigue («12345»), al cerrar Hoy dice «Hoy es jueves 1 de octubre.». Sin errores de consola. (`prueba_parche.txt`)

## Pruebas del repo con el parche

- `pruebas/v751/r2-03.py` (la prueba del arreglo original): exit 0; visibilitychange y pageshow ponen Hoy al día, 0 dibujos sin cambio de día, la hoja y lo escrito siguen, medianoche ok, Armá tu plan no se toca, sin errores.
- `invariantes.py`: i1–i8 true, i18n 784/784 ok, undo ok, confirm ok, tour ok, errors [].
- `journey.py`: todos los valores true, toggle_failures [], errors [].
- `onbtest.py`: todo true, errores [] en es y en.
- `wiztest.py`: exit 0, errors_390/360/320 [] (los `false` del JSON son datos de las deudas y `banner:false` esperado).
- `v751test.py` (las 38 pruebas de `pruebas/v751/`): corridas 38, pasaron 38, fallaron []; R2-03, R7-01 (Armá tu plan al recargar), R7-04 (bienvenida al recargar) y R9-01 (visibilitychange del service worker) incluidas. (`suite_v751test.txt`)

## Archivos

- `repro.py`, `salida_head.txt`, `salida_v750.txt`: reproducción contra v7.51 y v7.50.
- `prueba.py`, `prueba_head.txt` (falla), `prueba_parche.txt` (pasa).
- `parche.diff`: una línea en `app/index.html` (worktree `wf_9fce0d22-9d9-3`, sin commit).
- `suite_*.txt`: salidas de las pruebas del repo con el parche.
