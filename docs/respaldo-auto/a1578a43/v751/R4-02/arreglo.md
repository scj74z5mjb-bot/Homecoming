# R4-02 · «Sacar a los otros teléfonos» borraba lo que el otro teléfono ya había respaldado

**Estado: listo.** Sin cambio visible. Base: `claude/dreamy-faraday-wt46rh` en `6ed1d74`.

## Qué pasaba
`syncConfirm` (app/index.html, ~1977) guardaba la clave nueva, hacía DELETE de la bóveda vieja y `syncNow` creaba la nueva con lo que este teléfono tenía. Nunca hacía GET de la bóveda vieja. Si B había pagado y respaldado, y A no había sincronizado desde entonces, ese pago se perdía para siempre en la clave nueva. Reproducido con Playwright y `servidor/local.mjs`: A quedaba en 620.000 con 5 pagos; un teléfono nuevo con la clave nueva veía lo mismo.

## Qué cambia (solo `syncConfirm`, 2 líneas → 8)
- Se guarda el `SY` viejo en `o` antes de cambiar a la clave nueva (la clave nueva se sigue guardando al tocar, como en v7.43).
- En la rama `if(p.old)`, antes del DELETE y solo si `o.r===p.old`: espera a que termine la vuelta en camino (`syncIdle`), hace GET de la bóveda vieja con las llaves viejas y, si `ver` cambió desde la última versión común, `unseal` → `okShared` → `merge3(base, local, servidor)` → `applyShared` → `save(true)` → `render(true)` (si no está Armá tu plan). Es la misma fusión de `syncNow`.
- Guardas: si `SY` cambió mientras esperaba (Apagar, Borrar todo, otra clave) no se aplica nada; si la red o el descifrado fallan, sigue como antes (DELETE y crear la nueva). El DELETE y `syncNow` quedan iguales.
- Comentario `/* v7.51 · R4-02 · … */` en el código. Sin texto nuevo, sin lookbehind, nada de usuario a HTML.

## Prueba nueva: `pruebas/v751/r4-02.py`
Levanta `servidor/local.mjs` en un puerto al azar (20000–59999), reloj fijo, tres teléfonos por caso, el camino real de rotar (Ajustes → «Sacar…» → confirmar → «Ya la guardé» → últimos 4 → «Confirmar»), `SOLO=r1` corre uno. Usa assert e imprime JSON.
- **r1** (el hallazgo): B paga 30.000 a d1 y respalda; A rota sin sincronizar. Espera 590.000 y 6 pagos en A y en un teléfono nuevo C con la clave nueva; la pantalla de Deudas al día; B queda fuera; la bóveda vieja da 404 y la nueva 200.
- **r2**: A tiene un pago propio sin subir (d2) y B respaldó otro (d1): quedan los dos (fusión con la versión común, no «gana el servidor»).
- **r3** (control de la regla): B pagó pero nunca subió: A rota y no lo trae (620.000, 5 pagos); B lo conserva.
- **r4** (control): sin cambios, el plan queda idéntico.

Sin el parche: r1 falla (`A_saldo_d1: 620000, A_pagos: 5, C_saldo_d1: 620000`), r3 y r4 pasan. Con el parche: los cuatro pasan, `errores_consola: []`.

## Pruebas existentes corridas con el parche (valores leídos)
- `synctest.py`: todo `true`, `errors: []` (incluye `rotated`, `others_removed`, `old_copy_gone`).
- `syncfix.py`: 16 casos, todos `true`, `errores: []` (incluye `syn10_rotar_solo_get`, `syn10_rotar_con_put` y `v743_rotar_carreras`: guardar, apagar y otra clave con un respaldo en camino).
- `seguridadtest.py`: los `false` son rechazos esperados, `errores` vacío.
- `mathcheck.py`: 240 + 400 escenarios, 0 diferencias.
- `invariantes.py`: 8 invariantes `true`, I18N es/en 779 = 779, `errors: []`.
Las tres que levantan servidor se corrieron desde copias temporales con otro puerto (para no chocar con los otros arregladores en paralelo); las copias se borraron y no van en el parche.

## Lo que queda para el orquestador / Wilmer
- **Spec 6j** (regla 1 de CLAUDE.md): agregar una línea en «Sacar a los otros teléfonos», por ejemplo: «Antes de crear la clave nueva, se trae lo último que los otros teléfonos ya respaldaron y se junta; lo que no llegaron a subir se queda en esos teléfonos.» No la escribí en el parche para no chocar con los otros parches de v7.51.
- **Decisión de Wilmer** (R4 lo marca): en una separación podría preferir NO traer lo último de la otra persona. Yo lo hice como bug porque 6j dice «Nada se pierde en silencio» y porque es lo que ya estaba en el servidor. Si prefiere lo contrario, el cambio se revierte con `git revert` de esta parte y r1/r2 se invierten.
- Subir el caché en `app/sw.js` a `homecoming-v7.51` (una sola vez para toda la versión) y agregar `python v751/r4-02.py` a la lista de CLAUDE.md.
- cri-07 sigue abierto: el DELETE de la bóveda vieja sigue en `try{}catch(e){}` sin revisar el estado. No lo toqué.

## Cómo llegué aquí
- **Supuse** que la regla correcta es la del hallazgo (traer primero, después rotar) y que «lo que ya tienen se queda en esos teléfonos» habla de lo no subido, no de lo respaldado. Wilmer puede verlo distinto.
- **Pesé más** no romper v7.43: la clave nueva se sigue guardando al tocar «Confirmar» y las guardas `SY!==sy` siguen; por eso el GET usa las llaves viejas a mano en vez de correr `syncNow` con la clave vieja. Puse `syncIdle()` antes del GET para que una vuelta vieja en camino termine primero y el GET vea la versión final.
- **Dudas:** `render(true)` no estaba en el «arreglo mínimo» de R4; lo agregué porque sin él la pantalla detrás de la hoja mostraba 620.000 con los datos ya en 590.000 (la prueba lo verifica en `pantalla_al_dia`). Si se prefiere estrictamente mínimo, se quita y se quita esa línea de la prueba. Todo corrió en Chromium con el servidor local, no en iPhone ni en Netlify real.
- **Sesgos:** seguí el patrón de `syncNow` para la fusión sin cuestionarlo; si `o.base` faltara (caso que no debería darse con una bóveda existente), gana el servidor igual que en `syncNow`.
