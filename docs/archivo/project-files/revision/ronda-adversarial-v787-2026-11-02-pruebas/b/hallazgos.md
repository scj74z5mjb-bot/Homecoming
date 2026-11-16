# Hallazgos · v7.87 (beta-prueba @ 1d030a22) · respaldo, bienvenida, recorrido «Ya pagué», caché

Probado en Chromium 1194 (Playwright), sin pantalla, 2 nov 2026. Todo vive en esta carpeta (`W` = `<trabajo>/k30/b`). No toqué el repo. La red externa quedó bloqueada (`h.py` corta todo lo http/https en las pruebas con `file://`; las del service worker solo hablan con `localhost`, y ningún pedido salió de ahí: `externos: []` en `pwa.log`).

Cuentas: **1 REAL, 4 DUDOSOS, 5 DESCARTADOS**, y una nota sobre cómo se prueba.

---

## REAL

### R1 · Un respaldo que no cabe en el teléfono dice «Respaldo restaurado.» y no guarda nada; lo que hagás después tampoco se guarda
- **Pasos:** con la bienvenida hecha, restaurar un archivo válido que además trae una clave que la app no conoce con 6 millones de letras (`clave_desconocida_enorme.json`, lo arma `bk2.py`). Después anotar un pago. Después recargar.
- **Esperado:** si el archivo no se puede guardar, que la app avise y no cambie nada (como pasa con los demás archivos raros: «Ese archivo no es un respaldo de Homecoming.»).
- **Observado:** sale «Respaldo restaurado.» y en pantalla se ven las 4 deudas del archivo. Pero en `localStorage` siguen los datos de antes (1 deuda): `save()` choca con el tope de espacio y se traga el error (`try{localStorage.setItem(...)}catch(e){}`). Mientras esa clave enorme siga en memoria, **nada de lo que se anote se guarda**: el pago anotado después tampoco quedó (`later_payment_saved: false`). Al recargar vuelven los datos viejos y se pierde todo lo de la sesión.
- **Por qué pasa:** `okShared` acepta claves desconocidas a propósito («lo desconocido se acepta», comentario sobre la línea 3725), y ni `restoreFromFile` ni `save()` revisan si se pudo escribir. Los textos conocidos sí se cortan (`capTexts`: nombres de deuda, de pago y de gasto del año a 40), así que con esas claves no pasa (`pago_nombre_enorme.json` y `gasto_anual_enorme.json` sí guardan).
- **Qué tan probable es:** baja. Para llegar ahí hace falta un archivo editado a mano, o uno de una versión futura con un campo nuevo muy grande. Pero cuando pasa es pérdida de datos callada, y el mensaje dice lo contrario de lo que pasó.
- **Script / log:** `bk2.py` → `bk2.log` (caso `clave_desconocida_enorme.json`).
- **Spec:** U3 «No perder datos»; 6j (lo que llega de un archivo se revisa antes de usarlo; «si no cumple, no se aplica nada»).

---

## DUDOSOS

### D1 · Restaurar un archivo viejo (sin `pro`) con el PRO prendido apaga el PRO y borra los gastos anotados
- **Pasos:** PRO prendido con un gasto anotado («Pali», ₡7.000). Restaurar un respaldo hecho con la v7.30 (`f/old_8a406a45_cards.json`, sin la clave `pro`).
- **Observado:** `pro_after: null`. El gasto y el PRO se van. El nombre también (el archivo no lo traía).
- **Por qué es dudoso:** la confirmación dice «Reemplaza los datos que tenés ahora», y R14 dice que el archivo lleva `S.pro`, así que es coherente. Pero «Cargar un ejemplo» sí deja `on` como estaba (R14), y el respaldo no. Decide Wilmer si restaurar debe dejar el PRO y sus gastos cuando el archivo no los trae.
- **Script / log:** `bk.py` → `bk.log` (`pro_prendido_archivo_viejo`; con un archivo que sí trae `pro`, `pro_prendido_archivo_con_pro` vuelve completo).
- **Spec:** 6q.2 R14; 70-Q14.

### D2 · En «Armá tu plan», recargar deja el paso pero borra lo que estabas escribiendo; en la bienvenida no se borra
- **Pasos:** paso 1 (Tus deudas): escribir nombre, saldo, tasa, pago y día sin tocar «Agregar». Recargar. Lo mismo con el monto del paso 2 (`wBudget`) y el del paso 3 (`wFund`) sin tocar «Siguiente».
- **Observado:** el paso se mantiene (la regla se cumple), pero los campos vuelven vacíos (`recarga_campos: false` en los pasos 1, 2 y 3, a 320, 360, 390 y 440). Con el tema no se pierde nada. En la bienvenida, en cambio, lo escrito sin tocar «Siguiente» sí vuelve al recargar (nombre, deuda, pago, ingreso y «Otro número» de horas).
- **Por qué es dudoso:** el spec pide no sacar a la persona, no guardar lo escrito a medias. Pero es inconsistente y en el iPhone una recarga sola (cambiar de app, poca memoria) borra una deuda escrita a medias.
- **Script / log:** `wiz.py` → `wiz.log`; comparación con `onb.py` → `onb.log`.
- **Spec:** «Tocar el tema o recargar nunca saca al usuario de la bienvenida ni del armado del plan» (CLAUDE.md, Diseño); 6e9 D (v7.34).

### D3 · Con señal lenta (el index tarda 9 s), la versión nueva del service worker se queda esperando varias aperturas y conviven dos cachés de ~8 MB
- **Pasos:** servidor local que imita Netlify (`srv.py`: `max-age=0, must-revalidate`, ETag, 304). Abrir con la v7.86, cambiar la carpeta a la v7.87 y hacer que `index.html` tarde 9 s. Recargar a los 18 s, después otra vez a los ~14 s.
- **Observado:** el SW nuevo queda en `waiting: installed` durante más de 40 s y tres aperturas. El viejo sigue activo. Quedan `homecoming-v7.86` y `homecoming-v7.87` a la vez, y el viejo guarda la página nueva dentro de su propia caché (su `e.waitUntil(red)` sigue vivo 9 s en cada apertura, y Chromium no activa el nuevo mientras el viejo tenga pedidos abiertos, aunque haya `skipWaiting`). `caches.match` global devuelve la copia de la caché vieja, que es la primera en la lista (`pwa_huerfana_18.log`, `match_global`). Cuando la app queda quieta, el SW nuevo se activa y borra la caché vieja (`pwa_huerfana_12.log`: se activa a los 51 s y queda solo `homecoming-v7.87`). Con 5 s de espera se actualiza sola en la primera apertura (`pwa_lento.log`). Los datos de `localStorage` se mantienen en todos los casos.
- **Por qué es dudoso:** al final se arregla solo, y la página que se ve es la nueva (la red manda). Pero con el index de 8,4 MB, 9 s en 4G es realista (CLAUDE.md medía 4,8 s con 2,9 MB). Mientras tanto hay HTML nuevo con SW viejo, y el teléfono guarda el doble. No lo pude probar en Safari, que maneja la activación distinto.
- **Script / log:** `pwa_lento.py` → `pwa_lento.log`; `pwa_huerfana.py` → `pwa_huerfana.log`, `pwa_huerfana_18.log`, `pwa_huerfana_12.log`.
- **Spec:** regla 3 (cada versión sube el caché); v7.51 R9-02 (la copia guardada sale a los 3 s).

### D4 · En un teléfono nuevo no se puede restaurar sin pasar antes la bienvenida
- **Pasos:** «Borrar todo» y buscar «Restaurar».
- **Observado:** en la bienvenida no hay engranaje ni botón de restaurar (`restore_button_reachable_in_welcome: false`). Hay que contestar las cuatro preguntas (con números inventados) para llegar a Ajustes. Después, restaurar sí deja exactamente lo del archivo y quita la deuda de la bienvenida (`borrar_todo.diff_vs_file: {}`).
- **Por qué es dudoso:** el caso 3A del spec ya supone «bienvenida hecha», así que parece decidido. Pero a quien cambió de teléfono le pedimos cuentas de mentira antes de recuperar las de verdad.
- **Script / log:** `bk.py` → `bk.log` (`borrar_todo`).
- **Spec:** U3, prueba 15 (3A); 6e.

---

## DESCARTADOS (parecían fallas y no lo son)
1. **Los gastos del PRO se perdían en el ida y vuelta.** Fue un error de mi prueba: armé el gasto con `src:''`, que `proOk` rechaza a propósito (R14: «`src` raro» se descarta). Con gastos hechos por `proAdd` el ida y vuelta da 0 diferencias.
2. **«Borrar todo» y restaurar daba pagos distintos.** También fue mi prueba: los cuatro ejemplos se bajaban con el mismo nombre de archivo y el último pisaba al primero. Corregido: 0 diferencias.
3. **El tema a mitad de la demo del atajo la corta y la pastilla del paso «Ya pagué» de Hoy desaparece.** Pasa si el tema se cambia por código, pero con el recorrido abierto la capa tapa el botón del tema (`tourB0 ... intercepts pointer events`): la persona no puede tocarlo. Además la fila queda limpia y los datos iguales.
4. **Recargar a mitad de los consejos de Deudas no los retomaba.** Pasaba solo porque mi preparación cargaba un ejemplo, que deja `S.tips` vacío. En el flujo real (recorrido de Hoy terminado y después Deudas) se retoman en el mismo paso, también en el del atajo (`tour2.log`).
5. **Un respaldo de v7.16, v7.30 o v7.60 tomado antes de terminar la bienvenida vuelve a la bienvenida.** El archivo trae `onboarded:false`, y la app respeta eso. Un respaldo real se baja desde Ajustes, que solo existe con la bienvenida hecha.

## Nota sobre cómo se prueba (no es falla de la app)
`context.set_offline(True)` de Playwright **no corta lo que pide el service worker**: con eso puesto, los pedidos siguen llegando al servidor (`srv_requests.log`, primera corrida de `pwa.py`). Una prueba «sin red» hecha así no prueba nada. `pwa_off.py` apaga el servidor de verdad. Si alguna prueba de `pruebas/` usa `set_offline` para el modo sin red, conviene revisarla.

---

## Lo que revisé y pasó
**Respaldo e importación** (`bk.py`, `bk2.py`, `gen_old.py`):
- Bajar y restaurar en otro teléfono con 4 ejemplos (cards, house, cuotas, split), nombre, PRO y 2 gastos: estado idéntico clave por clave (sin contar `nudge` y `bkAt`, como manda 3A), mismo texto en las cuatro pestañas, igual después de recargar, sin errores de consola.
- JSON mal hecho, cortado a la mitad, vacío, `null`, `[]`, `42`, `debts` como objeto, saldo y salario como texto, `lang:'xx'`, nombre de más de 30, moneda `<`: todos dan «Ese archivo no es un respaldo de Homecoming.» y no cambian nada. Un archivo con BOM entra bien. Uno sin `fund` entra con el de `sample()` (es como está diseñado).
- HTML y script en nombres de deudas, pagos, gastos del año, gastos y grupos del PRO: nunca corren (`window.__xss` sin tocar, ningún `<img>` ni `<svg>` metido) y se ven como texto. Nombres de 3 millones de letras se cortan a 40.
- Respaldos hechos con la v7.16, la v7.30 y la v7.60 (generados con esas versiones sacadas de git): entran con las mismas deudas y pagos, sin NaN, undefined ni Infinity, y siguen igual al recargar.
- Restaurar dos veces el mismo archivo: igual, sin pagos repetidos. Cancelar la confirmación: nada cambia. 3.000 deudas: entra en 1,3 s y se guarda. Ids de deuda repetidos: no se cae.

**Bienvenida y Armá tu plan** (`onb.py`, `wiz.py`):
- En los 7 pasos de la bienvenida, a 320, 360, 390 y 440, de día y de noche: tocar el tema dos veces y recargar dejan el mismo paso, con lo escrito, sin desborde horizontal y sin errores. Ir hacia atrás tres pasos y recargar: mismo paso y respuestas. «Saltar» las horas y «Otro número» aguantan tema y recarga.
- «Ver con datos de ejemplo» desde la bienvenida: aguanta tema y recarga.
- Borrar `.onb` a medias vuelve al paso 0 sin errores. Borrar la clave principal deja el paso con lo ya contestado.
- Armá tu plan, del paso 0 al 5 en los cuatro anchos: tema y recarga dejan el mismo paso con las mismas deudas, sin desborde (salvo lo escrito sin agregar, D2). Salir con el logo a la mitad y volver: retoma el paso 2 con 2 deudas, también después de recargar.

**Recorrido «Ya pagué»** (`tour.py`, `tour2.py`):
- El atajo de Deudas (paso 3 de 3), a 390 de día y a 320 de noche: la fila se corre 112 px con `aria-hidden`. Al recargar, «Saltar» o «Listo» queda limpia (sin círculo, sin animación, sin `transform`) y vuelve el carrusel. Correrlo tres veces seguidas no cambia los datos en memoria ni en `localStorage`.
- Con una deuda o sin deudas, el paso no sale y no hay errores.
- Paso «Ya pagué» de Hoy: recargar lo retoma en el mismo paso. Tocar el «Ya pagué» de verdad abre la hoja, y cerrarla sin guardar sigue al paso 3 sin anotar ningún pago.

**Caché y actualización** (`pwa.py`, `pwa_off.py`, `pwa_lento.py`):
- `sw.js` dice `homecoming-v7.87`. La primera visita guarda `index.html`, `guia.html`, `encuesta.html`, el manifiesto y los 4 íconos que pide el manifiesto. Una sola caché.
- Sin red (servidor apagado de verdad): `/`, `/index.html`, `/?utm=x` y una ruta que no existe abren la app v7.87 con los datos. La guía y la encuesta abren. Las cuatro pestañas funcionan. El sticker grande (`stk/`) no está guardado, pero eso es como está diseñado (6i: sin red se ve el de 288).
- De la v7.86 a la v7.87 con red normal: la primera recarga ya muestra la v7.87, con el SW nuevo, una sola caché (la vieja se borra) y `localStorage` igual. Al volver a la app sin recargar (`update()`), la app se recarga sola a la v7.87. Sin red justo después, sale la v7.87.

## Cómo llegué aquí
- **Supuse** que «PRO» en la beta es un interruptor y no una compra, y que los archivos editados a mano cuentan como entrada posible (por eso R1 es REAL pero de probabilidad baja).
- **Pesé más** la pérdida de datos callada (R1) que lo raro del caso para llegar a ella. D3 lo dejé como dudoso porque se arregla solo y la página que se ve es la correcta.
- **Dudas:** D3 sale de Chromium. Safari maneja la activación del SW a su manera y no lo probé. Los tiempos de 9 s los puse yo, no los medí en 4G. No probé VoiceOver ni el iPhone.
- **Sesgos:** buscaba fallas, así que pude haber inflado D2 y D4, que son más de producto que de código. Dos «fallas» al principio eran errores de mi prueba (descartados 1 y 2): las revisé contra el código antes de anotarlas.
