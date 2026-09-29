# Síntesis: respaldo cifrado, pantallas, arte y matemática (HEAD 6eab4a1, v7.41)

## 0. Lo primero, Wilmer

- **Usted pidió revisar escenarios y matemática.** De los cinco revisores de esta corrida, ninguno tenía eso asignado. Revisaron cifrado, servidor, fusión entre teléfonos, pantallas del respaldo y arte. Por eso corrí yo las pruebas de matemática y de escenarios sobre el código de hoy, en una copia, sin tocar el repo:
  - `mathcheck.py`: 240 + 400 escenarios, 0 diferencias.
  - `presupuestocheck.py`: 512 escenarios y 40.924 comparaciones. Ninguna cuenta falla. Quedan pendientes 4 hallazgos que dependen de sus decisiones D2, D7 y D9, más una observación de D3.
  - `v725test`, `v727test` (escenarios de ejemplo), `v729test` y `v734test`: 89, 76, 88 y 41 verificaciones en true, sin errores.
- **Con un solo teléfono la matemática cuadra. Lo que la rompe es el respaldo compartido.** Hay 11 fallas confirmadas donde el saldo termina sin cuadrar con los pagos, o donde un pago se pierde en silencio: syn-01, syn-02, syn-03, syn-04, syn-05/ui-02, syn-06, syn-09, syn-14, cri-04, srv-1 y cri-07/ui-03.
- **Probé dos escenarios nuevos que nadie había revisado.** Los verifiqué una sola vez, yo mismo; no pasaron por los tres verificadores. Detalle en la sección 4:
  1. **Datos de ejemplo con el respaldo encendido:** cargar «Tarjeta cara» en un teléfono reemplaza los datos reales en **todos** los teléfonos y en la copia del servidor. El otro teléfono queda con el ejemplo como si fueran sus datos. La pregunta de confirmación no menciona los otros teléfonos. **Crítica.**
  2. **Restaurar un respaldo con el respaldo encendido:** el pago que anotó la pareja después de la fecha del archivo desaparece en los dos teléfonos, sin ningún aviso. **Alta.**
- **Recomendación:** mientras no estén arreglados los paquetes 1 a 3 de la sección 5, no ofrezcan «Conectar otro teléfono» a las personas de la beta. Y con el respaldo encendido, que no se puedan cargar datos de ejemplo. Las dos cosas cambian lo que se ve en pantalla, así que las decide usted.

Las líneas citadas son de HEAD. Los revisores citaron líneas de v7.40, que quedaron corridas unas 7 líneas.

## 1. Duplicados que junté

| Queda como | Venía de | Veredicto |
|---|---|---|
| **pid rápido del código** | cri-01 + srv-2 | 3/3 y 3/3 |
| **Códigos que nunca se borran** | cri-02 + srv-3 | 3/3 y 3/3 |
| **El borrado de la bóveda vieja falla en silencio** | cri-07 + syn-12 + ui-03 | 3/3, 3/3 y 3/3 |
| **Sin límite de peticiones** | cri-08 + srv-5 | 3/3 y 2/3 |
| **Armá tu plan pisa lo que llegó** | syn-05 + ui-02 | 3/3 y 3/3 |
| **Una sincronización borra lo que escribís** | syn-13 + ui-07 | 3/3 y 3/3 |
| Se juntan con cri-03 | cri-05 (clave sin validar) y cri-09 (clave en localStorage) | no confirmados: sin daño propio aparte de cri-03 |

## 2. Lista final (solo lo confirmado)

«Bug» quiere decir que el arreglo corrige algo que contradice el spec o una regla, y no cambia lo que se ve. «Spec + Wilmer» quiere decir que cambia comportamiento o textos visibles, o el formato de los datos.

### Crítica

**1. syn-01: si el PUT se corta después del GET, lo del otro teléfono se cuenta dos veces.** (3/3)
- **Qué pasa:** `syncNow` (1917–1928) aplica la fusión (`applyShared` y `save`) antes del PUT, pero `SY.base` y `SY.ver` solo cambian cuando el PUT da 200. Pasa con red móvil mala o cuando iOS suspende la app en medio.
- **Caso:** d1 está en 620.000. A paga 40.000 y B paga 30.000. B sincroniza. A sincroniza y se le corta el PUT. A sincroniza otra vez. Los tres teléfonos quedan en **520.000**, cuando lo correcto es 550.000. El ahorro queda en 2.040.000 en vez de 1.970.000. Una deuda borrada vuelve a aparecer.
- **Arreglo:** en `syncNow`, justo después de `applyShared(M);save(true)` y antes del PUT, poner `SY.ver=rv;SY.base=SJ(R);syncSave();`. Dos verificadores lo probaron en una copia y quedó en 550.000 y 1.970.000.
- **Tipo:** bug.

### Alta

**2. cri-03: los datos que llegan de otro teléfono entran a la página como HTML sin `esc()`, y no hay CSP.** (3/3)
- **Qué pasa:** `money()` (1166) mete `S.cur` crudo. Lo mismo pasa con `data-id="${d.id}"` y otros ids, y con `<small>${p.date}</small>`. `applyShared` (1902) copia todo sin validar.
- **Caso:** un verificador lo probó. Quien tuvo la clave alguna vez (la pareja o una expareja) pone código en `S.cur`. El código corre, sobrevive a «Sacar a los otros teléfonos» y le manda la clave **nueva** a un servidor de afuera. Con esa clave, un teléfono limpio entró a la bóveda nueva.
- **Arreglo:**
  1. Validar con un esquema en `applyShared` y en `restoreFromFile` (1465): ids `^[a-z0-9]{1,16}$`, `cur` dentro de la lista de monedas, fechas `^\d{4}-\d{2}-\d{2}$`, montos que sean números finitos y `method` que sea snowball o avalanche. Si algo falla, no se aplica nada y se avisa.
  2. Usar `esc()` también en ids, fechas y `S.cur`.
  3. Validar también la `r` que llega en `syncJoin` (cri-05).
- **Ojo con la CSP:** con el script en línea y sin paso de construcción no se puede bloquear el código inyectado. Lo que sí sirve es `connect-src 'self'` más `img-src 'self' data: blob:`, que cortan la salida de datos. La defensa real es validar y escapar.
- **Tipo:** bug (regla 6 y seguridad). La CSP va en `netlify.toml` o en un meta, y conviene avisar antes de ponerla.

**3. cri-01/srv-2: el id del código (pid) es un SHA-256 rápido, así que quien tenga la base se salta PBKDF2.** (3/3 y 3/3)
- **Qué pasa:** en `pairKey` (1898), `pid = SHA-256('hc-pair:'+código)`.
- **Caso:** un verificador rompió un código con 25 bits desconocidos en 3,1 s y sacó la clave de rescate y el salario. El código completo tiene 50 bits: unas 14 horas con una GPU, según una cifra pública de hashcat que nadie midió acá. Esto contradice «Nosotros no la podemos abrir».
- **Arreglo:** sacar el pid y la llave de la misma PBKDF2, más HKDF con info 'pid' y 'key' (el código está en srv-2). Cuesta 134 ms contra 131 ms.
- **Tipo:** spec + Wilmer. Cambia el protocolo: hay que actualizar primero 6j («Cómo funciona»). Además, mientras se actualiza el caché, un teléfono con la versión vieja y uno con la nueva no se pueden conectar entre sí.

**4. srv-1: el servidor le puede decir «guardado» al teléfono sin haber guardado nada.** (3/3)
- **Qué pasa:** `@netlify/blobs` 11.1.1 responde `modified:true` ante cualquier estado que no sea 412. Así, un 409, un 400, un 403 o un 5xx después de los reintentos le llegan al teléfono como un 200.
- **Caso:** «Respaldado hace un momento», y en la sincronización siguiente el pago desaparece. Con dos teléfonos se perdió el pago de B en los dos.
- **Frecuencia:** desconocida. No está verificado si Netlify real devuelve algo distinto de 412.
- **Arreglo:** en `netlify/functions/sync.mjs`, `set()`: confirmar la escritura con `getMetadata` y comparar el etag, o tratar `!w.etag` como fallo. **Antes, probarlo en Netlify real:** dos PUT con la misma base tienen que dar un 200 y un 409, y GET y HEAD tienen que traer etag (ver srv-7).
- **Tipo:** bug.

**5. syn-05/ui-02: Armá tu plan pisa lo que llegó mientras estaba abierto.** (3/3 y 3/3)
- **Qué pasa:** `wizFinish` (1610) hace `S.debts=wiz.debts` con la copia que se tomó en `wizOpen` (1593).
- **Caso:** J paga 50.000 y cambia el nombre de una deuda. A termina el plan. En los dos teléfonos d1 vuelve de 580.000 a 620.000, el pago sigue en el historial y una deuda que agregó el otro se borra. Tampoco hace falta que coincidan en el tiempo: pasa igual con un borrador guardado que se abre días después.
- **Arreglo:** guardar `wiz.base` en `wizOpen` y hacer `S.debts=mergeList(wiz.base,wiz.debts,S.debts)` en `wizFinish`. Aplicar el pago, el ahorro y el camino solo si se cambiaron dentro del asistente.
- **Tipo:** bug.

**6. syn-09: una deuda pagada y borrada vuelve con el saldo viejo, y un pago deshecho revive.** (3/3)
- **Qué pasa:** `mergeList` (1904), cuando un lado editó y el otro borró, se queda con la versión local completa. Además `debtRemove` (1801) le escribe `p.name` a los pagos, y eso cuenta como edición.
- **Caso:** B paga toda la d2 y la borra. A le cambia el nombre sin conexión. d2 vuelve con 6.400.000 en todos los teléfonos.
- **Arreglo:** lápidas en `mergeList`, y guardar el nombre de las deudas quitadas en un mapa aparte (`S.gone[id]`).
- **Tipo:** bug, pero cambia el formato compartido: hay que anotarlo en 6j.

**7. syn-03: dos pagos del mismo monto en dos teléfonos bajan el saldo una sola vez.** (3/3)
- **Qué pasa:** `merge3` (1910) toma el atajo `SJ(l)===SJ(r)` antes de sumar los cambios de saldo.
- **Caso:** A y B anotan cada uno 55.500. El saldo queda en 564.500 y no en 509.000, con los dos pagos en el historial. Con dos depósitos iguales al ahorro pasa lo mismo. Contradice el spec, línea 642: «los saldos suman lo que bajó».
- **Arreglo de fondo:** un saldo derivado, saldo de partida + ajustes − capital pagado. Es un cambio de modelo: primero va al spec.
- **Parche mientras tanto:** para 'balance', calcular l+r−b antes del atajo. Tiene un costo: empeora syn-14.
- **Tipo:** bug. El arreglo de fondo necesita spec + Wilmer.

**8. syn-02: si el PUT llega pero la respuesta se pierde, lo propio se cuenta dos veces y un «Deshacer» se revierte solo.** (3/3)
- **Caso:** d1 queda en 470.000 cuando debería estar en 540.000. Pasa también con **un solo teléfono**: deshacés un pago y el pago vuelve.
- **Arreglo:** que el PUT sea idempotente. El cliente manda un id al azar en cada PUT, `servidor/boveda.mjs` guarda las últimas parejas {ver, w}, y `syncNow` usa `SY.pend` para saber cuál es la base.
- **Tipo:** bug. Cambia el servidor y el cliente.

**9. ui-01: sin internet, con la clave correcta, la app dice que la clave está mala.** (3/3)
- **Qué pasa:** en `syncJoin` (1947–1953) el `catch` elige el mensaje por el largo de lo escrito: `v.length===32?'sy_err_key':'sy_err_net'`. Además, con un 500 del servidor dice «Sin conexión».
- **Arreglo:** si falla el fetch, `sy_err_net`. Solo si falla `unseal` con una respuesta 200, `sy_err_key`. Para un 5xx, `sy_err_net` o un texto nuevo; el texto nuevo necesitaría su aprobación.
- **Tipo:** bug. Justo es el camino de quien perdió el teléfono.

### Media

**10. cri-04: el servidor puede devolver una versión vieja, y el teléfono la acepta.** (3/3)
- **Qué pasa:** la AAD es solo el vid y no se revisa `rv>=SY.ver`.
- **Caso:** el operador repone la versión 1 con el número 3. Un pago de 200.000 se pierde en los dos teléfonos, sin aviso, y sigue perdido después de recargar.
- **Arreglo:** que la AAD sea `vid+':'+ver` y rechazar `rv<SY.ver`. Hace falta una migración: las bóvedas de v7.37 están cerradas con AAD = vid.
- **Tipo:** bug. El formato cambia, así que hay que anotarlo en 6j.

**11. cri-07/syn-12/ui-03: si falla el borrado de la bóveda vieja al «Sacar a los otros teléfonos», no se avisa y nunca se reintenta.** (3/3 ×3)
- **Qué pasa:** `syncConfirm` (1941–1944) hace `try{DELETE}catch(e){}` y no revisa el código de respuesta.
- **Caso:** el teléfono sacado sigue sincronizando contra la copia vieja, cree que comparte y nunca recibe `sy_gone`.
- **Arreglo:** exigir 204 o 404, guardar `SY.oldR` y reintentar en cada `syncNow`. Mientras tanto, mostrar en el estado que falta sacar a los otros teléfonos. Es un texto nuevo.
- **Tipo:** bug con texto nuevo: spec + Wilmer.

**12. cri-02/srv-3: los códigos que nadie usa se quedan para siempre en el servidor.** (3/3 y 3/3)
- **Qué pasa:** el vencimiento solo se revisa en el GET (`boveda.mjs:46-52`). DELETE devuelve 405.
- **Arreglo:** una función programada `netlify/functions/limpiar.mjs` (@hourly; el código está en srv-3), más `DELETE /p/<pid>` cuando el primer teléfono cierra la hoja.
- **Tipo:** bug. Si se arregla la 3, esto baja a limpieza.

**13. syn-06: una hoja de deuda abierta guarda el saldo viejo, y Ajustes hace lo mismo con salario y lo básico.** (3/3)
- **Qué pasa:** `debtSave` (1798) y `'settings-save'` (2016) escriben todos los campos del formulario, aunque solo cambies uno.
- **Caso:** A cambia solo el nombre de la deuda. El pago de B desaparece del saldo.
- **Arreglo:** guardar una copia al abrir la hoja y escribir solo lo que cambió.
- **Tipo:** bug.

**14. syn-13/ui-07: una sincronización borra lo que estás escribiendo en Armá tu plan.** (3/3 y 3/3)
- **Qué pasa:** `render(true)` en `syncNow` vuelve a dibujar el asistente con `renderWiz`.
- **Arreglo:** con el asistente abierto, o con un campo con foco, dejar el render para después. Otra opción: guardar y reponer los valores, como ya hace `case 'theme'`.
- **Tipo:** bug.

**15. syn-10: rotar la clave con un respaldo en camino apaga el respaldo.** (3/3, necesita red lenta)
- **Caso:** la bóveda vieja ya se borró, la nueva no existe y `SY` queda en null. La persona se queda con una clave anotada que no abre nada.
- **Arreglo:** en `syncConfirm`, esperar a que termine `syncBusy`. En `syncNow`, guardar `const sy=SY` al empezar y no escribir si `SY` cambió.
- **Tipo:** bug.

**16. syn-11: cualquier 404 desconecta el teléfono y borra la clave guardada.** (3/3)
- **Qué pasa:** `syncNow` (1920) no revisa que el 404 venga de la bóveda.
- **Riesgo:** un deploy sin la función, por ejemplo arrastrar `app/` a Netlify, desconecta todos los teléfonos a la vez.
- **Arreglo:** desconectar solo si `g.d&&g.d.error==='no'`, confirmado con un segundo GET. Al desconectar, conservar `SY.r`.
- **Tipo:** bug.

**17. syn-07: al unirse, el teléfono se queda con sus logros y consejos propios y los sube al plan de todos.** (3/3)
- **Arreglo:** en `applyShared` (1902), `else delete S[k]`.
- **Tipo:** bug.
- **Aparte:** `dismissed` está en `SH_KEYS` (1880), pero 6j no lo nombra en ninguna de las dos listas (lo que se comparte y lo que no). Hay que aclararlo en el spec.

**18. syn-04: si entre los dos teléfonos se paga más que el saldo, el saldo se topa en 0 sin aviso, y después «Deshacer» inventa saldo.** (3/3; un verificador la pone baja)
- **Arreglo:** con el saldo derivado (la 7) esto se ve solo. Mientras tanto, mostrar un aviso del tipo «¿Anotaron el mismo pago en los dos teléfonos?».
- **Tipo:** spec + Wilmer (texto nuevo).

**19. ui-05: el teléfono que se conecta nunca ve el recorrido ni los consejos.** (3/3)
- **Arreglo:** en `syncJoin`, `if(!S.tips)S.tips={}` y `if(!S.toured)startTour()`.
- **Tipo:** bug según 6j («cada teléfono tiene los suyos»). Usted decide si también sale cuando alguien recupera sus propios datos con la clave.

**20. ui-04: volver atrás o cerrar en el paso de la clave genera una clave distinta, y desde «Confirmá tu clave» no se puede volver a verla.** (3/3; los verificadores la ven entre baja y media)
- **Arreglo:** en `case 'sync-on'` (2020), reusar `syncPend` si ya existe. En `shSyncConf`, agregar «Ver la clave otra vez». Es un texto nuevo.
- **Tipo:** spec + Wilmer.

**21. art-04: el service worker guarda una respuesta de error encima de la app.** (3/3)
- **Caso:** un 503 en `/` y sin internet después: sale «Error», no la app.
- **Otro caso:** con un 5xx estando en línea, tampoco usa la copia buena que tiene guardada.
- **Arreglo:** en `app/sw.js`, guardar solo si `res.ok`. Al navegar, si `!res.ok`, devolver lo que está en caché. Poner el `put` dentro de `e.waitUntil` y subir el caché (regla 3).
- **Tipo:** bug.

**22. art-05: cada versión descarga `index.html` dos veces.** (3/3)
- **Caso:** hoy el archivo pesa 5.283.950 B, 3,57 MiB con gzip. Son unos 3,6 MiB de datos de más por versión y 10,6 MB guardados en el teléfono. Netlify da 200 en `/index.html`, sin redirigir.
- **Arreglo:** en `install`, hacer un solo fetch de `./` y guardarlo también como `./index.html`. Subir el caché.
- **Tipo:** bug de eficiencia.

### Baja

**23. cri-08/srv-5: sin límite de peticiones.** Cualquiera puede crear bóvedas anónimas de 1 MB y códigos sin tope. El arreglo es `rateLimit` en la config de `sync.mjs`. Ojo con el CGNAT de las redes móviles de Costa Rica. Usted decide antes de salir de la beta. (3/3 y 2/3)

**24. cri-06: si otra persona usa el código primero, nadie se entera.** El mensaje `sy_err_code` podría sugerir «Sacar a los otros teléfonos». Es un texto nuevo: spec + Wilmer. (3/3)

**25. syn-08: un logro quitado por «Deshacer» vuelve si el otro teléfono ganó otro.** Se arregla con una unión de tres vías en `merge3`. Bug. (3/3)

**26. syn-14: dos correcciones del saldo se suman como si fueran pagos.** Se resuelve con el saldo derivado. Es un límite de diseño: va al spec. (3/3)

**27. syn-15: gana el último que sincroniza, no «el último que guardó» como dice 6j.** Usted decide si se corrige el código o el texto. (3/3)

**28. syn-16: «Deshacer» puede quitar el pago del otro teléfono.** En `'undo-pay'` (1990), deshacer el último pago anotado en este teléfono. Es un bug, pero cambia qué pago se deshace: hay que avisarle. (3/3)

**29. ui-06: sale «Respaldado hoy a las 1:19 a. m..», con doble punto.** Hay que tocar `sy_st_at` y `syncStatus` (1929–1930). Además, el spec no pone el punto final en todas las frases por igual. Usted decide si van con punto y se dejan iguales el spec y el código. (3/3)

**30. ui-11: «Crear clave nueva» y cerrar sin confirmar no avisa que los otros teléfonos siguen conectados.** La hoja se titula igual que siempre. Propuesta: el título «Tu clave nueva» y un aviso al cerrar. Texto nuevo en ES y EN: spec + Wilmer. (3/3)

**31. ui-15: «Entendido» en «Conectar otro teléfono» y en «Ver mi clave» no vuelve a Ajustes.** Contradice la regla de 6e8. Se arregla abriendo `shSettings` (1856) con `re`. Bug. (3/3)

**32. ui-12: de noche, `.btn.danger` tiene contraste 2,42:1.** Ya estaba en Pendientes. Ahora también afecta «Crear clave nueva» y «Borrar la copia». El token lo decide usted. (3/3)

**33. ui-08: dos toques en «Seguir» pueden mostrar «Ese código no existe» un momento.** Se arregla con una bandera de ocupado, `disabled` y `aria-busy`. (2/3)

**34. ui-09: al activar sin internet, el aviso y el estado dicen cosas distintas.** El aviso debería usar `sy_st_off` cuando `syncMsg==='off'`. (2/3)

**35. ui-10: pegar la clave completa en «Confirmá tu clave» da «No coinciden».** Es una decisión de producto. (2/3)

**36. art-03: el tarrito lleno de noche (`jarF.night`) trae una franja celeste de día.** Los niveles 1–7 están bien. Se ve después de la última meta y unos 2 s en cada celebración. Arreglo: rehacer la versión de noche de jarF con la conversión de v7.41. Es un cambio visual, así que se lo muestro antes. (2/3)

**37. art-06: la mecedora salta 6° al cambiar el tema en la bienvenida.** Se arregla con `animation-delay` negativo según la fase, o cambiando solo los `src`. Se lo aviso antes. (3/3)

## 3. Lo dudoso que vale decidir, y lo refutado

**Dudoso (no confirmado, pero conviene decidirlo):**
- **srv-7:** si Blobs no manda etag, la escritura deja de ser condicional. Pasa en el emulador de «netlify dev». Hay que decidirlo **junto con la 4**: el arreglo de la 4 depende del etag. Antes de publicar, verificar en Netlify real.
- **srv-8:** falta un try/catch. Un TRACE tumba `servidor/local.mjs`, y además escucha en todas las interfaces. Es limpieza barata: `listen(P,'127.0.0.1')`.
- **srv-9:** el servidor contesta 401 o 404 según exista la bóveda. Contestar 404 en los dos casos no evita nada, pero sí vale sumar una frase a «Límites dichos» de 6j: el servidor puede ver que dos conexiones usan la misma bóveda.
- **srv-4:** el código de un solo uso se puede leer dos veces si llegan dos pedidos en los mismos milisegundos. Daño casi nulo.
- **srv-6:** el tope cuenta caracteres, no bytes. Es solo limpieza.
- **cri-05 y cri-09:** entran en el arreglo de la 2.
- **ui-13:** los 404 que el navegador escribe en la consola son esperados. Hay que dejar escrito en CLAUDE.md que se aceptan; `synctest` ya los filtra.
- **ui-14:** a 390 px la clave de 39 caracteres no cabe en `#syIn`. Faltan `enterkeyhint` y `autocorrect=off`. Probarlo en el iPhone.
- **ui-16:** en 320×568, y también en 375×667 (iPhone SE, común en Costa Rica), el enlace «Ya uso Homecoming…» queda debajo del pliegue. En 320×568 hasta «Empezar» se corta. Es de diseño: lo decide usted.
- **art-07 y art-08:** no llegó el veredicto porque el resultado vino cortado. El revisor los describió como «detalles de 1 px en la casa» y «unos 263 KiB sin uso aparente». Hay que verificarlos otra vez.
- **Observación nueva, sin verificar** (la hizo el verificador de art-01): en los niveles 1–7 el contorno del vidrio es unas 3 veces más grueso que en el vacío y el lleno. Se nota al cambiar de nivel.

**Refutado:** art-01 y art-02 (el borde en escalones y la cara parchada del tarrito) ya no aplican. v7.41 (4ff8bf5) cambió el llenado moneda por moneda por niveles enteros de ChatGPT.

## 4. Crítico de completitud: lo que nadie revisó

1. **Escenarios de ejemplo con el respaldo encendido. Crítica, comprobado una vez por mí** (`app-ultra/sintesis/demo_sync.py`):
   - A y B están conectados. A carga «Tarjeta cara» desde Ajustes y acepta la pregunta.
   - La pregunta dice «reemplaza todo lo que tenés ahora…». No dice nada de los otros teléfonos ni de la copia del servidor.
   - B termina con las deudas y el salario del ejemplo, con `S.demo` en null (lo borra `applyShared`), o sea como si fueran datos reales. La copia del servidor queda en la versión 2, con el ejemplo.
   - Quien tenía un solo teléfono también pierde su respaldo en la nube.
   - **Arreglo mínimo, que decide usted:** con `SY` activo, no cargar ejemplos, o avisar «Apagá el respaldo primero». Además, `syncNow` no debe subir nada mientras `S.demo` esté puesto.
2. **Restaurar un archivo con el respaldo encendido. Alta, comprobado una vez por mí** (`app-ultra/sintesis/restore_sync.py`):
   - B paga 30.000 y los dos sincronizan. A restaura un archivo de antes.
   - El pago de B desaparece en los dos teléfonos y d1 vuelve a 620.000, sin aviso.
   - Usted decide: restaurar vuelve atrás para todos (y la pregunta lo dice), o restaurar apaga el respaldo en este teléfono.
   - Falta revisar también que `Object.assign(sample(),d)` rellena con datos de ejemplo las claves que no traiga un archivo viejo, y eso después se sube a todos.
3. **No hay una prueba que confirme que el saldo cuadra con los pagos después de sincronizar.** Ni `mathcheck` ni `synctest` la tienen. Propuesta: pasar a `pruebas/` los casos de la fusión (`synccasos.py` y `syncfuzz.py`, en el scratchpad) y hacer que cada uno falle con el código de hoy, como en `v725test`. Eso necesita su visto bueno.
4. **Teléfonos con versiones distintas.** Nadie probó un teléfono con el caché viejo contra uno nuevo. Si `SH_KEYS` crece, o cambia el formato (pid nuevo, AAD con versión, lápidas), `merge3` puede tomar lo que falta como borrado. Falta un número de formato dentro del paquete y una regla para cuando el otro teléfono es más nuevo.
5. **Netlify real.** Nada se probó contra Blobs de verdad. Falta ver:
   - el etag en GET y HEAD;
   - el 409 cuando dos teléfonos escriben a la vez;
   - el límite de tiempo (una fuente dice 10 s y otra 60 s);
   - `rateLimit`;
   - el 404 cuando falta la función;
   - qué guarda Netlify en sus registros de las rutas con el vid.

   Se hace con un deploy de prueba y un script.
6. **iPhone real.** Falta medir:
   - cuánto tarda PBKDF2;
   - WebCrypto con la app instalada;
   - la sincronización al volver de la app del banco (`visibilitychange`);
   - el teclado en los campos de la clave;
   - el service worker en WebKit (la 21 y la 22);
   - el rendimiento de la casa animada (clip-path).
7. **Peso:** `index.html` pesa hoy 5.283.950 B (3,57 MiB con gzip -9); CLAUDE.md todavía dice ~3,1 MB. Nadie midió la primera apertura en 4G con v7.41. La opción de bajar el arte a 480×360 sigue esperando su decisión.
8. **Legal:** los datos cifrados quedan en un servidor de un tercero (Netlify). Nadie lo revisó frente a la ley de protección de datos de Costa Rica. Es una pregunta para el abogado antes de abrir la beta. No afirmo qué pide la ley.
9. **Presupuesto** (`app/presupuesto.html`): no estaba en esta revisión. Hoy da OK en 512 escenarios. Quedan pendientes:
   - D2: 2 casos donde sale «empezando por «»», con el nombre vacío;
   - D7: 92 casos;
   - D9: 225 casos, por ejemplo «pone el 185 % de lo que gana»;
   - D3: 2 casos donde el sobre pide más de lo que queda.
10. **CLAUDE.md desactualizado:** dice v7.39; hoy va por v7.41 más el presupuesto. Hay que actualizarlo después de las decisiones.

## 5. Orden de trabajo sugerido

1. **Ya, sin decisión** (bugs con parche probado en copia): 1 (syn-01), 16 (syn-11), 17 (syn-07), 25 (syn-08), 15 (syn-10), 21 y 22 (service worker, subir el caché). Cada arreglo en su commit, con su prueba.
2. **Lo que pisa datos:** 5, 13, 14 y 6.
3. **El servidor honesto:** 4 (verificado en Netlify), 8 y 10.
4. **Spec primero:** el saldo derivado (7, 18, 26), el pid nuevo (3), la validación y la CSP (2), y los textos de 9, 11, 20, 24, 29 y 30. Además, las decisiones sobre los ejemplos y sobre restaurar con el respaldo encendido (sección 4, puntos 1 y 2).

## Cómo llegué aquí

- **Lo que supuse:** que su pedido real era la matemática y los escenarios, y que esta corrida revisó otra cosa. Por eso corrí las pruebas de matemática y probé dos escenarios nuevos, siempre en una copia y sin tocar el repo.
- **Cómo junté y ordené:**
  - Tomé como confirmado lo que tuvo 2 o 3 votos de 3, como pedía la tarea.
  - Cuando los revisores no coincidían en la gravedad, pesé más lo que pierde datos en silencio o deja un saldo que no cuadra.
  - Subí ui-01 a alta porque es el camino de quien perdió el teléfono.
  - Dejé syn-01 como la única crítica confirmada porque puede pasar sin mala intención, con red móvil mala.
- **Dudas:**
  - No sé qué tan seguido devuelve Netlify real algo distinto de 412 (la 4).
  - Mis dos hallazgos nuevos tienen una sola corrida mía, sin los tres verificadores.
  - Chromium no es un iPhone.
- **Sesgos posibles:**
  - Busqué fallas a propósito, así que la lista pesa más que lo que funciona.
  - Parte del resultado de arte me llegó cortado (art-06 a art-08).
