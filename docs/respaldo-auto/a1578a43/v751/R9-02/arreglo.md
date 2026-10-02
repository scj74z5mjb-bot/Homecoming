# R9-02 · Con señal mala la app abre desde la copia a los 3 s (v7.51)

**Estado:** listo. Sin cambio visible, sin texto nuevo, sin tocar `index.html` ni el motor. Solo `app/sw.js` (4 líneas) y una prueba nueva.

## Qué pasaba
La navegación del service worker era «red primero» sin límite: `fetch(r)` y la copia guardada solo si la red fallaba o daba error. Con lie-fi (la red conecta pero no baja los 5,3 MB) la pantalla esperaba lo que tardara el servidor. Reproducido en Playwright antes de tocar nada: app ya en caché, servidor que tarda 12 s en contestar `/` → la app aparece a los **12,35 s** (`sin_parche.out`). Sin internet del todo sí abría al instante (el `catch`).

## Qué cambié (`app/sw.js`, dentro de `if(r.mode==='navigate')`)
La cadena de red de antes queda igual, ahora en `const red=…`. Después:

```
/* v7.51 · R9-02 · … */
e.waitUntil(red);let tm;const copia=new Promise(ok=>{tm=setTimeout(()=>caches.match(k).then(h=>ok(h||red)),3000);});
e.respondWith(Promise.race([red,copia]).then(res=>{clearTimeout(tm);return res;}));
```

- `Promise.race` entre la red y un temporizador de 3 s. A los 3 s se busca la copia (`caches.match(k)`): si existe, esa sale; si no, se sigue esperando a la red (`h||red`), igual que antes.
- `e.waitUntil(red)` va antes de responder: así el service worker sigue vivo y la red que llega después sí guarda la copia nueva (`c.put` dentro de `red`). Sin ese `waitUntil` el `e.waitUntil` de adentro tiraría `InvalidStateError` cuando la respuesta ya salió por la copia.
- Con red buena no cambia nada: la red gana la carrera y sigue siendo red primero (se limpia el temporizador). Sin internet gana el `catch` al instante, como en v7.42. Los caminos de 503 (art-04), redirección (v7.43) y `/api/` no se tocan.
- Costo aceptado en el hallazgo: esa vez se ve la versión anterior; la nueva queda guardada para la próxima apertura (se combina con R9-01, que es otro parche).

## Prueba nueva: `pruebas/v751/r9-02.py` (usa `assert`, reloj fijo, `APP`/`CHROME` del entorno, imprime JSON, `SOLO=c1` corre uno)
Levanta un servidor estático de la carpeta de `APP` en un puerto al azar (20000–59999) por caso, que puede tardar, cambiar el título de la app o apagarse; lo apaga al terminar.
- c1 · copia buena y red que tarda 12 s con una «V2»: la app abre en **3,19 s** con el título guardado; después la copia en caché pasa a «Homecoming V2» con un solo pedido de `/` (la red siguió por detrás); con red buena vuelve a ser red primero (0,31 s, título de la red).
- c2 · sin copia guardada (caché borrada, SW vivo) y red que tarda 4 s: se espera a la red (4,3 s) y la app sale bien, con el SW controlando.
- c3 · control: servidor apagado → la copia abre en 0,33 s.
- 0 errores de consola.

Sin parche (`APP=` a una copia de `HEAD:app/`): c1 falla con `AssertionError: {'segundos': 12.35, 'app': True, 'titulo': 'Homecoming V2'}`; c2 y c3 pasan (son controles). Con parche pasan los 3. Salidas en `sin_parche.out`, `sin_parche_c2.out`, `sin_parche_c3.out` y `con_parche.out`.

Nota de Playwright, como dice el hallazgo: `context.set_offline()` no corta la red del service worker; por eso la prueba apaga el servidor y usa `time.sleep` en el servidor para la señal mala.

## Pruebas existentes corridas con el parche (valores leídos)
- `syncfix.py` casos `sw_art04_art05` y `sw_redireccion` (copia temporal con puerto al azar, ya borrada): `instala_baja_la_app_una_vez`, `cache_con_la_version`, `guarda_index_una_vez`, `con_service_worker`, `error_503_muestra_la_app`, `error_503_no_se_guarda`, `sin_internet_abre_la_app`, `guia_con_internet`, `guia_sin_internet`: todos `true`, `errores: []` (`syncfix_sw.out`).
- `syncfix.py` completo (16 casos, `syncfix.out`): ningún `false`, `errores: []`, salida 0.
- No corrí las de `file://` (invariantes, mathcheck…): el parche no toca `index.html` ni el motor; el service worker ni se registra con `file://`.

## Para quien integre
- `app/sw.js` sigue en `homecoming-v7.50`: lo sube a v7.51 quien junte los parches, una sola vez (regla 3). Este parche toca `sw.js` en la línea de navegación; si otro hermano (R9-01, R9-03, R9-05) toca la misma línea, hay que juntarlos a mano.
- Spec: el hallazgo pide 3 s; no agregué texto al spec (regla 1 la aplica quien integre, como en los hermanos). Sugerencia de una línea para 6j/PWA: «Con señal mala, la copia guardada sale a los 3 s; la red sigue y guarda lo nuevo para la próxima vez».
