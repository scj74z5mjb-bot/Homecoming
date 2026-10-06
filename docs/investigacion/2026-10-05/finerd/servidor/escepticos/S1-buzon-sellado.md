# Escéptico de S1 · El buzón sellado

6 oct 2026 (UTC, `date -u` 17:08). Revisé `servidor/S1-buzon-sellado.md`, volví a correr su prototipo y escribí un ataque propio. No cambié el informe ni nada fuera de este archivo.

## Veredicto en tres líneas

1. **El sellado aguanta.** Volví a correr todo: 34 bien en Node, 27 en Chromium, 7 de 7 mutantes notados. Las versiones de MDN, del README de Blobs y de `hpke-js` coinciden con lo que dice.
2. **El servidor tiene tres huecos que las pruebas no tocan, y los tres los vi pasar.** Con el token de recoger se puede cambiar el código del atajo. «Cambiar código» puede responder 200 y dejar los dos códigos muertos. El tope de 100 no se cumple con depósitos a la vez (quedaron 119).
3. **Dos textos rompen la promesa sin decirlo.** «Apagar: el atajo deja de funcionar» calla que el iPhone sigue mandándonos los correos del banco. «Perdí la llave: la app borra ese buzón» no se puede hacer, porque el token para borrarlo se perdió con la llave. Hay que arreglar esos dos antes de proponérselos a Wilmer.

## Cómo lo comprobé

- `S1/correr.sh` con Node 22.22.0 y Chromium 141.0.7390.37: 34 bien en Node, 7 de 7 mutantes y 27 bien en Chromium [V, corrido hoy].
- Ataque propio: `scratchpad/servidor-proto/S1-esceptico/ataque.mjs`. Usa copias sin cambios de `sellado.mjs` y `buzon.mjs`. Salida [V, corrido hoy]:
  - **A.** Token de recoger filtrado → `PUT …/dep` 200. El atajo del dueño da 401 y el depósito del atacante da 202.
  - **B.** La escritura del registro falla por un etag viejo → el teléfono recibe **200**. El código viejo da 401 y el nuevo también da 401.
  - **B2.** Dos cambios de código a la vez → los dos responden 200, pero solo uno sirve. Quedan 2 índices `d/`.
  - **C.** Alguien que escribe en el almacén mete un sobre sellado con la pública guardada en `b/<id>`. El teléfono lo abre como bueno: «Pago aplicado ₡900.000».
  - **D.** Control de C: el mismo sobre con otro buzón en el AAD **no abre**. Así sé que mi prueba también puede fallar.
  - **E.** Con 100 en el buzón entran 20 depósitos a la vez y quedan **119**.

## Correcciones

| Dónde | Qué dice | Por qué está mal | Gravedad | Corrección exacta |
|---|---|---|---|---|
| §4, fila «Token de recoger filtrado» | «No abre. Puede bajar y borrar sobres» | `PUT …/dep` y `DELETE` se autorizan con ese token. Quien lo tiene cambia el código del atajo: el dueño queda en 401 y el atacante deposita con 202 [V ataque A]. También borra el buzón | arreglar | «Puede bajar y borrar sobres, **borrar el buzón y cambiar el código del atajo**: el atajo del dueño deja de servir sin aviso y el atacante puede meter avisos con su propio código. Como ese token vive junto a la privada, quien lo tiene casi seguro tiene también la privada.» |
| §1.4 y §1.5, «el viejo da 401, el nuevo 202 [V]» | Cambiar el código funciona | `buzon.mjs` no revisa lo que devuelve `tienda.set(claveB, …, {onlyIfMatch})`. Si falla, igual responde 200 y borra el índice viejo: los dos códigos dan 401 [V ataque B]. Con dos cambios a la vez, los dos responden 200 y solo uno sirve [V ataque B2]. La persona pega en el atajo un código muerto y los avisos se pierden sin que nadie se entere. Es la misma familia que srv-1 | arreglar | En la ruta: si la escritura del registro no se hace, borrar `d/<nuevo>` y responder 409. En §1.7, srv-1 también cubre esta ruta. Sumar a las pruebas los casos B y B2 |
| §1.5, «10 000 avisos… quedan 100 [V con 103]» y «peor caso ≈ 8,7 MB» | El tope se cumple | Solo se probó en fila. Con 20 depósitos a la vez quedaron 119 [V ataque E], porque purgar, listar y borrar no son atómicos. En Netlify, con funciones en paralelo y `list` que puede ser eventual, puede pasar más. El peor caso no tiene techo demostrado | arreglar | «Quedan 100 **si los avisos llegan de uno en uno** [V]. A la vez se pasa (119 con 20 simultáneos) [V]. El tope real lo pone el barrido o un contador condicional, no probado [NV].» |
| §6, texto de «Apagar» | «Se borra tu buzón… El atajo deja de funcionar.» | El atajo sigue corriendo en el iPhone. Con cada correo del banco manda el texto a nuestro servidor, que lo recibe dentro de TLS y responde 401. Para el barbero, «deja de funcionar» suena a «ya no mandamos nada». Rompe la promesa de §6 de decir qué ve el servidor | **bloquea** (el texto) | «Se borra tu buzón y los avisos que esperaban. **Borrá también la automatización en Atajos: si no, tu iPhone sigue mandando los correos del banco a nuestro servidor, que ya no los guarda.**» |
| §3, «Si el teléfono pierde la llave… La app lo nota, borra ese buzón y ofrece uno nuevo» | Se limpia solo | Si se borran los datos del sitio, se pierden también el id y el token de recoger, que están en el mismo `localStorage`. Sin ellos, `DELETE` da 401 (ver `manejar`). El buzón viejo sigue vivo, el atajo sigue depositando con el código viejo y el servidor sigue viendo cada correo. Con la purga, quedan hasta 100 sobres que nadie abre, para siempre | arreglar | «Si se perdieron los datos del sitio, la app **no puede** borrar el buzón viejo: no tiene su token. Queda recibiendo hasta que se barra por falta de uso (§1.5, 90 días, [NV]) o hasta que la persona borre la automatización. La app tiene que decir: "Borrá el atajo viejo y pegá el código nuevo".» |
| Resumen 1 y §1.4, «cualquier camino (atajo, correo reenviado) hace un POST con un solo secreto» en el encabezado | Un diseño sirve para los dos caminos | Un correo reenviado no lleva encabezado `Authorization`. En S3 el secreto es **la dirección de correo**, más un secreto compartido Worker→función (S3 líneas 84 y 119). En ese camino también ven el correo Gmail y Cloudflare, no solo «nuestro servidor» | arreglar | «El atajo deposita con el token en el encabezado. El correo reenviado entra por el Worker de S3, que deposita con su propio secreto y el destinatario; ahí el secreto es la dirección. En ese camino, el texto de la pantalla tiene que nombrar también al servicio de correo.» |
| §1.4, «en el encabezado y no en la URL (para que no caiga en registros de rutas)» y «Lo que no se sabe» | Encabezado [I] | Todo el diseño del token depende de esto. S2 eligió el token **en la URL** justo porque la guía de Apple no cita el encabezado (S2 línea 41, [NV guía]). Tampoco está comprobado que una pregunta de importación pueda llenar un encabezado: la fila 17 de `A2-apple-verificado.md` verifica que esas preguntas existen, no que sirvan para ese campo | arreglar | «Encabezado: [NV]. Si no se puede, el token va en la URL, como en S2, y entonces **sí** cae en el registro de rutas de Netlify (§1.6). Sumarlo al texto de lo que ve Netlify.» |
| Cómo llegué aquí, «un secreto, un par de toques»; §1.4, «la configuración única es pegar un código» | Configuración corta | No cuenta los toques. S2 contó unos 24–27 (iOS 27 / 26), y su escéptico unos 26–29, en 3 apps y con 2 escrituras. Pegar el código es 1 de esos pasos | arreglar | «Un secreto que pegar, dentro de una configuración de unos 26–29 toques (S2 y su escéptico).» |
| §1.1, «recomiendo JWK en `localStorage`… cargada sin permiso de exportar… ya no se deja exportar [V]» | La llave queda protegida | El JWK con `d` queda en texto en `localStorage`, así que «no exportable» no protege nada: cualquier script lo lee. Además, la recomendación solo se probó en Node. En Chromium se probó la otra opción, IndexedDB no exportable (`prueba-chromium.py` líneas 27–47) | arreglar | «JWK en `localStorage`: probado en Node, no en un navegador. "No exportable" no protege, porque el texto queda guardado. IndexedDB no exportable sí protege contra un script que lea `localStorage` [V Chromium; Safari NV].» |
| §4, falta la fila «quien puede escribir en el almacén» | AAD: «un sobre movido no abre» | Sellar solo necesita la pública, que está en `b/<id>`. Quien escribe en Blobs, sin token ni privada, crea un sobre que el teléfono abre como bueno [V ataque C; control D]. El AAD impide **mover** sobres; no prueba **de dónde vienen**. Lo frena el toque de confirmar, pero un «Pago aplicado» falso puede convencer | nota | Sumar la fila: «Quien escribe en el almacén: no lee, pero **mete avisos que abren bien**. Lo frena solo el toque de la persona.» |
| §1.4, «Token de recoger… nunca salen del teléfono» | El token no sale | Viaja en cada GET, POST y DELETE (`Authorization: Bearer`). El servidor guarda solo la huella. Pasa lo mismo con la contraseña de 6j | nota | «…que el servidor recibe en cada recogida y no guarda (solo su huella).» |
| §3, «"Borrar todo" y "Apagar" tienen que hacer `DELETE`… 6j hoy no tiene ese paso» | Mezcla dos «Apagar» | En 6j, «Apagar en este teléfono» es del respaldo, y «Borrar todo» deja la copia en el servidor a propósito (spec 6j, líneas 27 y 30 de la sección). El buzón tiene su propio «Apagar» en §6 | nota | «"Borrar todo" y el "Apagar" del buzón hacen `DELETE` del buzón. El "Apagar" del respaldo no lo toca.» |
| §1 y §3, «lo baja, lo abre, lo guarda» | No dice qué guarda el teléfono | Si guarda el texto entero: 100 × 64 KiB ≈ 6,4 MB, por encima de la cuota usual de `localStorage` [I]. `save()` traga el error (`app/index.html` línea 1172, `catch(e){}`) [V repo]. El plan dejaría de guardarse sin aviso | arreglar | «El teléfono guarda solo lo leído (monto, fecha, comercio, referencia) o un tope en bytes. Nunca el correo entero dentro del plan.» |
| §7 y §1.5, costo | «Servidor (bajo)», «planes por créditos [R]» | No hay ninguna cuenta. Contando en el código: depositar = 2 `get` + 1 `list` + 1 `set` (+ los `del`). Recoger = 1 `list` + hasta 20 `get`. Borrar = hasta 20 `del`. Son unas 3 invocaciones y ~7 operaciones de Blobs por aviso, más una por cada vez que se abre la app [I, conteo sobre `buzon.mjs`]. Los precios no se pudieron leer (docs.netlify.com bloqueado) | arreglar | Agregar ese conteo y «precio por operación: [NV]» |
| Contra S2 y S3 | 100 avisos y 14 días; una llave por teléfono, fuera del respaldo | S3: 50 y 7 días, privada **dentro** del paquete de 6j. S2: par derivado de la clave de rescate. Los tres frentes eligen distinto y S1 no lo menciona | nota | Una línea en §3: «S2 y S3 eligieron distinto; la síntesis tiene que escoger uno.» |
| §1.1, «`deriveBits` y HKDF Safari 11 [V]» | HKDF sale de MDN | En `SubtleCrypto.json` no hay entrada de HKDF para Safari. «11» es `deriveBits` en general. HKDF solo aparece en notas de Edge viejo [V, leído hoy] | nota | «`deriveBits` Safari 11 [V]; HKDF en Safari, por ese dato [I].» |
| §2, «abrir 0,16–0,30 ms en Chromium» | Rango medido | En mi corrida dio 0,11–0,13 ms. No cambia nada, pero el rango no es estable | nota | «0,11–0,30 ms (3 corridas)» |
| Largo | — | 4 110 palabras; el tope pedido era unas 3 500 | nota | Recortar §1.7 y §7, que repiten el resumen |

## Lo que sí está bien

- **El prototipo hace lo que dice en criptografía.** Se repite en las dos direcciones, el lector de `node:crypto` es de verdad independiente de WebCrypto, y el control del detector de texto está bien pensado.
- **MDN coincide.** X25519 está en Safari 17, Chrome 133, Firefox 130 y Node 16.17.0; `importKey` en Safari 7; `deriveBits` en Safari 11 [V, `SubtleCrypto.json` leído hoy].
- **Las versiones de los paquetes son las que dice.** `@netlify/blobs`: la última es 11.1.3, el README no dice «ttl» ni «expir», y `list` pagina de a 1 000. La raíz del repo usa la 11.1.1. `hpke-js`: la última es 1.8.0 [V registro de npm].
- **Las citas del repo están bien.** `app/sw.js` línea 10 deja `/api/` fuera de la caché; srv-1 y srv-6 dicen lo que S1 les atribuye; `seguridad-SINTESIS.md` línea 50 dice «X25519, que exige iOS 17»; las tres frases de 6j están textuales; A5 §3 dice «un correo por cada compra».
- **Es honesto donde más cuesta.** Dice que (b) **no** evita que el servidor vea el aviso, que con (c) la diferencia de código es chica y la de daño grande, y que la construcción no es HPKE y pide revisión de criptografía.

## Fuentes evaluadas

- Prototipo S1 (`servidor-proto/S1/`), vuelto a correr: vale para Node 22.22 y Chromium 141, no para Safari ni para Netlify real.
- Mi ataque (`servidor-proto/S1-esceptico/ataque.mjs`): usa la tienda en memoria del autor. Con Blobs real, B y E podrían comportarse distinto [NV].
- `mdn/browser-compat-data` `api/SubtleCrypto.json` (raw.githubusercontent.com): primaria del motor; no dice nada del iPhone.
- Registro de npm (`@netlify/blobs`, `hpke-js`): primaria del paquete; no dice límites ni precios de la plataforma.
- Repo: `buzon.mjs`, `sellado.mjs`, `app/sw.js`, `app/index.html` (línea 1172), spec 6j, `respaldo-revision-SINTESIS.md`, `seguridad-SINTESIS.md`, `comprobantes-SINTESIS.md`, `A5`, `A2-apple-verificado.md`, `S2`, `S3`, `S4` y el escéptico de S2. Son internas y con el mismo sesgo de la casa.

## Hosts bloqueados

No intenté abrir ninguno. Para costos y registros de Netlify haría falta docs.netlify.com, que está bloqueado.

## Cómo llegué aquí

- **Supuse** que lo que más vale es lo que se ve con una prueba que falla. Por eso escribí ataques contra las rutas, no contra el cifrado, que ya estaba bien probado.
- **Pesé más** lo que rompe la promesa ante el barbero: el iPhone que sigue mandando correos, y el código del atajo que muere en silencio. Lo pesé más que los detalles de criptografía.
- **Dudas:** B, B2 y E los provoqué con la tienda en memoria. Con Blobs real el orden de las operaciones es otro y puede ser peor o mejor. La cuota de `localStorage` en iPhone no la medí.
- **Sesgos:** como escéptico busco fallas, y eso puede inflar notas chicas. Leí S2 y S3 para comparar, y eso me empuja a ver contradicciones que quizá le tocan a la síntesis y no a S1.
