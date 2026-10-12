# Propuesta de spec: el tipo de cambio del día (X1)

12 oct 2026. Para Wilmer.

**Es una propuesta: no está en el spec** (regla 1). El texto listo para pegar está en la sección 5; las decisiones, en la 6.

---

## 1. Qué querés, con tus palabras, y para qué sirve

**X1** en el libro (`docs/DECISIONES.md`, l. 133) era «El cuadro 5508 del BCCR, fila «II semestre 2026», desde su teléfono (para el tope de la tasa)». Tu respuesta del 10 oct:

> «no sabía que tenía que hacerlo, quiero que metamos en el spec del lunes construir este feature, pensé que ya lo habías metido en lista, yo quería que pudiéramos estar haciendo daily calls del api del bccr para que estuviera para cuando vieran la parte de dólares o tipo de cambio»

**Lo leo así:** traer cada día el tipo de cambio del dólar desde el BCCR, para que esté listo cuando exista la parte de dólares.

**Para qué sirve:**
1. **La idea de deudas en colones y dólares** (`docs/propuestas/2026-10-02-colones-dolares.md`), todavía sin decidir. Necesita el tipo de **venta** para pasar a colones una deuda en dólares (totales, horas, ordenar) y para un pago en dólares hecho desde colones (propuesta, l. 176–177).
2. **Hoy la moneda no convierte nada.** En Ajustes solo cambia el símbolo: «Solo cambia el símbolo. No se convierte nada.» (`currency_hint`, `app/index.html:772` en `origin/proto/v760`).
3. **La tasa «No la sé» es otra cosa:** es un tope legal fijo, `RATE_CAP={'₡':36.48,'$':30.11}` con `RATE_CAP_HASTA='2026-12-31'` (`app/index.html:2210`), y se actualiza a mano en enero de 2027 (CLAUDE.md, «Pendientes»; T10 en el libro). El tipo de cambio no la toca.

**Lo que queda de la X1 original:** el tope de la tasa del II semestre de 2026 sigue sin verse en la fuente oficial. Desde el 1 de noviembre de 2025 los enlaces viejos a los cuadros del BCCR no funcionan (CP-BCCR-040-2025, sección 8): hay que buscarlo en el sitio nuevo (sección 2, lo que te pido que abrás).

**Lo que ya habías previsto el 2 oct.** Tu prompt dice, en la l. 120–122:

> «Decisión tomada: **caso A**. El cliente llama a Hacienda directo, sin servidor. No hay función de Netlify ni BCCR en esta tarea; dejá el adaptador del BCCR preparado, vacío, sin token.»

Y en la l. 183–185:

> «Sin servidor (caso A). Si Hacienda falla de forma persistente más adelante, el plan B es una función de Netlify en el mismo origen; no la escribas ahora. El token del BCCR nunca va en el cliente ni en el repo.»

O sea, ya habías previsto la función y el adaptador del BCCR. **Lo único que cambia es el orden.** El 2 oct ponías primero a Hacienda, desde el teléfono, y la función como plan B. El 10 oct pediste el BCCR al día. Su token solo puede vivir en un servidor, así que la función pasa a ir primero y Hacienda queda de respaldo, dentro de ella.

## 2. Qué ofrece el BCCR, y qué ofrece Hacienda

Las marcas dicen cómo lo supe:
- **[V]**: lo leí yo con `curl`;
- **[R]**: solo el resumen de un buscador, sin abrir la fuente;
- **[S]**: fuente secundaria (código de un tercero) leída con `curl`.

Las URL están en la sección 8.

### BCCR

- **Lo esencial ya estaba en tu prompt del 2 oct** (propuesta, l. 99–103): la API REST del SDDE (`https://apim.bccr.fi.cr/SDDE/api/Bccr.GE.SDDE.Publico.Indicadores.API`), con token Bearer, los indicadores 317 (compra) y 318 (venta), y el documento estándar. Lo que sigue lo confirma o le agrega detalle.
- **Sitio nuevo de Indicadores Económicos (SDDE)** desde el 16 de julio de 2025, con «Herramientas de integración de datos para el desarrollo de aplicaciones (ingeniería de datos)» [V, CP-BCCR-027-2025].
- **Desde el 1 de noviembre de 2025**, los datos se consultan solo en el sitio nuevo: https://sdd.bccr.fi.cr/es/IndicadoresEconomicos/Inicio/ [V, CP-BCCR-040-2025].
- **La API del SDDE** [R, del documento oficial `Estandar_API_SDDE.pdf`, que no pude abrir]:
  - el host es `apim.bccr.fi.cr`, bajo `/SDDE/api`;
  - pide TLS 1.2 o más;
  - el acceso es con token: un `GET` con `Authorization: Bearer <token>`, y responde JSON;
  - tiene un servicio `POST` para validar la suscripción.
- **La llamada concreta** [S, código de micambio-cr]:
  - el pedido: `GET …/Bccr.GE.SDDE.Publico.Indicadores.API/indicadoresEconomicos/{317|318}/series?fechaInicio=AAAA/MM/DD&fechaFin=AAAA/MM/DD&idioma=es`;
  - la respuesta: `{estado, mensaje, datos:[{codigoIndicador, series:[{fecha, valorDatoPorPeriodo}]}]}`;
  - ese proyecto guarda el token en una variable de entorno y llama desde un trabajo programado en un servidor, no desde el navegador.
- **Cómo se pide el token:** con una suscripción con correo en el «servicio web» de bccr.fi.cr; hay páginas para recuperar y cancelar el token [R]. Desde aquí esas páginas dan 404. **No encontré:** el costo, los términos de uso, el límite de consultas, ni qué devuelve en sábado, domingo o feriado (si repite el dato del último día hábil o no trae nada).
- **El servicio viejo** (SOAP, `wsindicadoreseconomicos.asmx`, `ObtenerIndicadoresEconomicos` con indicador, fechas dd/mm/aaaa, nombre, subniveles, correo y token) [R]. No sé si sigue vivo. Un PR de un tercero dice que la página vieja de ventanilla en `gee.bccr.fi.cr` da 404 [R].
- **CORS** (si un navegador lo puede llamar directo): no comprobado, porque el host está bloqueado desde aquí. Aunque lo tuviera, el token quedaría a la vista de cualquiera que abra la app.

### Hacienda

- **`GET https://api.hacienda.go.cr/indicadores/tc/dolar`**, sin token. Hoy, 12 oct a las 07:49 de Costa Rica [V]:
  - respondió HTTP 200 con `access-control-allow-origin: *`;
  - mandó `cache-control: private, no-cache, no-store, must-revalidate` y una cookie;
  - el cuerpo: `{"venta":{"fecha":"2026-10-12","valor":455.6},"compra":{"fecha":"2026-10-12","valor":449.86}}`.
- El `OPTIONS` responde 204 [V]. `/indicadores/tc` trae el dólar y el euro juntos [V]. `/indicadores/tc/dolar/historico` dio **503** hoy, igual que el 1 oct (propuesta, l. 87) [V].
- **Su documentación oficial** [V]:
  - es una «API pública», para «facilitar la integración de aplicaciones desarrolladas por terceros»;
  - los límites son por IP: 20 pedidos por segundo en 5 s (100 como máximo) y 10 por segundo en 120 s (1,200); si se pasa, la IP queda bloqueada 10 minutos;
  - advierte que en Costa Rica muchas personas comparten la misma IP (CGNAT) y que en la nube cientos de clientes salen por una sola IP;
  - recomienda guardar los datos y no pedirlos de más;
  - soporte: facturati@hacienda.go.cr.
- **¿Es el mismo número que el 317 y 318 del BCCR?** No comprobado: el BCCR no abre desde aquí.
- **En fin de semana:** no comprobado. Hoy es lunes y la fecha del dato es la de hoy.
- **Cuánto se movió:** la venta pasó de ₡460.73 (1 oct, propuesta, l. 79) a ₡455.60 (12 oct), −1.1 % en 11 días. Son dos datos, no una serie.

### Lo que te pido que abrás, en este orden

Desde aquí no abren `sdd.bccr.fi.cr`, `apim.bccr.fi.cr`, `gee.bccr.fi.cr` ni `docs.netlify.com`: la política de red del entorno los rechaza. Las páginas del servicio web en `www.bccr.fi.cr` dan 404.

1. **Los términos, antes que nada:** en https://sdd.bccr.fi.cr/es/IndicadoresEconomicos/Inicio/, el «Centro de Ayuda» o el «servicio web». ¿Se puede mostrar el dato en una app? ¿Es gratis? ¿Hay límite de consultas? ¿Qué devuelve en fin de semana?
2. **El número de hoy:** el tipo de cambio de referencia del 12 oct en el mismo sitio. ¿Compra ₡449.86 y venta ₡455.60, como Hacienda?
3. **La tasa máxima** del II semestre de 2026 (el antiguo cuadro 5508): ¿36.48 % en colones y 30.11 % en dólares?
4. **O, si preferís que lo lea yo:** en la configuración del entorno (el menú del entorno en la barra de título de la sesión → Edit → Network access), agregá estos dominios en «Allowed domains», con la casilla de los gestores de paquetes marcada. Los pasos: https://code.claude.com/docs/en/cloud-environments#network-access.

```
sdd.bccr.fi.cr
apim.bccr.fi.cr
gee.bccr.fi.cr
docs.netlify.com
```

## 3. El problema del servidor, con honestidad

**Hoy la app no le pide nada a nadie,** salvo el respaldo cifrado, que en la beta va escondido y apagado (otra rama, spec 6l U1).

**El único servidor** es una función de Netlify: `netlify/functions/sync.mjs`, que usa Netlify Blobs, con la lógica en `servidor/boveda.mjs`. Guarda paquetes cerrados que no puede leer. El service worker ya deja pasar sin caché todo lo de `/api/` (`app/sw.js:10` en la v7.60).

**La función programada (con reloj)** la descarto solo por un resumen de buscador [R], sin abrir docs.netlify.com (bloqueado desde aquí). Según ese resumen, citado de un texto de la propia Netlify, las funciones programadas corren solo en el sitio publicado, no en vistas previas ni en deploys de rama, y tienen un tope de 30 s. `beta--` y `beta-prueba--` son deploys de rama: si eso es cierto, una función programada no correría en la beta. Por eso la dejo como columna aparte, (1b), y no como la recomendada.

**Cuándo se pide afuera y cuándo no.**
- Se guardan dos fechas por separado, como en tu prompt del 2 oct (l. 168–169): `fecha_fuente` (la fecha que trae el dato) y `obtenido_en` (la hora en que el servidor lo pidió).
- **La frescura sale de `obtenido_en`,** nunca de `fecha_fuente`. En fin de semana o feriado el dato puede no ser «de hoy» aunque se acabe de pedir, y con `fecha_fuente` el servidor lo volvería a pedir en cada llamada.
- **La regla:** el servidor pide afuera solo si `obtenido_en` es de un día anterior en Costa Rica (UTC−6). Así pide como mucho una vez por día de calendario, aunque mil teléfonos lo llamen.

**El tope de tiempo de una llamada.** En el peor caso son 8 s esperando al BCCR y después 8 s a Hacienda: **16 s dentro de una sola llamada**. No lo comparé con el tope de una función síncrona de Netlify (no abrí su documentación). Si ese tope fuera menor, se bajan a 4 s cada una. El teléfono espera 20 s; si no llega nada, usa lo último que guardó.

| | (1) Función propia, a pedido | (1b) Programada en producción + a pedido de respaldo | (2) El teléfono le pide directo | (3) Valor fijo por versión | (4) Lo escribe la persona |
|---|---|---|---|---|---|
| **Cómo funciona** | La app llama a `/api/tc` (su mismo dominio). Si `obtenido_en` es de hoy, devuelve lo guardado en Blobs; si no, le pide al BCCR (317 y 318, con el token en una variable de entorno) y, si falla, a Hacienda. Valida, guarda y devuelve | Una función con reloj pide el dato una vez al día en producción; `/api/tc` (a pedido, como (1)) cubre la beta y los días en que el reloj no corrió | Al BCCR, **no**: el token quedaría a la vista. A Hacienda, sí se puede hoy (CORS abierto, sin token). Es tu caso A del 2 oct | El número va escrito en `index.html` con su fecha, como el tope de la tasa. Una prueba falla sola cuando vence | «Mi banco me cobra ₡___» (propuesta, l. 178) |
| **Sin internet** | Usa el último que guardó el teléfono, con su fecha | Igual | Igual | Siempre funciona | Siempre funciona |
| **Costo** | Créditos de Netlify [R, tarifas citadas por el escéptico de S5 de finerd]: 2 por cada 10,000 pedidos. Con 100 teléfonos que lo piden una vez al día, unos 3,000 al mes, **≈ 0.6 créditos**; con 1,000 teléfonos, ≈ 6. A eso se suma el cómputo, que no sé calcular sin las tarifas oficiales. Para comparar: cada subida de versión cuesta 15 | Lo de (1) más 30 corridas del reloj al mes | 0 créditos | 0 | 0 |
| **Qué sale del teléfono** | Un pedido al mismo dominio que ya sirve la app: IP, hora y navegador, que Netlify ya ve al cargar la app. Ningún dato de la persona | Igual que (1) | Cada teléfono le dice a Hacienda (la autoridad tributaria) su IP, la hora y desde qué app (el encabezado `Origin`). Con `credentials:'omit'` no se guarda la cookie | Nada | Nada |
| **¿Rompe «todo vive en el teléfono»?** | No saca datos de la persona. Sí agrega algo que depende de la red | Igual que (1) | No saca datos de la persona. Suma un tercero que ve quién usa la app | No | No |
| **Riesgos** | Un token que cuidar (si vence o lo cancelan, sigue Hacienda). Si alguien llama la función sin parar, gasta créditos; un encabezado de caché lo bajaría si Netlify cachea respuestas de funciones (no comprobado). Si Netlify cae, queda el último guardado | Dos caminos que mantener. Hay reportes de corridas dobles y de funciones que dejan de correr [R, foros, en `docs/investigacion/2026-10-05/finerd/servidor/S4-avisos-push.md`, l. 87] | Depende de que Hacienda deje el CORS abierto. Los límites de Hacienda son por IP, y mucha gente comparte IP (CGNAT). Si algún día hay CSP, hay que abrir ese dominio | Envejece: −1.1 % en 11 días. Cuando la app sea nativa, las versiones salen más lento | Pide un dato a quien no tiene educación financiera, y se olvida de actualizarlo. Es lo que de verdad cobra su banco (ventanilla), no la referencia |

**Lo que no se hace nunca:** subir la app todos los días con el número adentro. Son 15 créditos × 30 = 450 al mes, más que los 300 gratis, y al acabarse Netlify pausa **todo** el sitio [R; otra rama, 6l U1]. Medido el 6 oct: 192.5 créditos gastados de 300 (otra rama, 6l U1).

**Mi recomendación: (1), a pedido, con el BCCR primero y Hacienda de respaldo. Y (4) como ajuste opcional cuando llegue lo de dólares.**
- Cumple lo que pediste: el BCCR, al día.
- Ningún tercero ve quién usa la app.
- Funciona en la beta, que va en un deploy de rama.
- Cuesta casi nada.
- Si el BCCR falla, sigue Hacienda.
- Contra (2) pierde en piezas: hay una función más y un token que cuidar.
- (1b) solo vale la pena si Netlify confirma que el reloj no corre en ramas y aun así querés el dato listo antes de que alguien lo pida.

**Te llevo la contraria en una cosa:** hoy, sin deudas en dólares, el número no cambia ninguna cuenta. Construirlo ya cuesta poco y deja la tubería probada en la beta, pero no le sirve a nadie hasta que decidás lo de colones y dólares. Por eso lo propongo chico, aislado, sin tocar la matemática, y después de «no perder datos» (v7.61).

## 4. Lo que cambio de tu prompt del 2 oct, y por qué

| Tu prompt decía | Propongo | Por qué |
|---|---|---|
| «Al abrir, refrescá si tiene más de X horas» (l. 174–175) | Por ahora, el teléfono lo pide solo al abrir Ajustes. Cuando existan deudas en dólares, vuelve tu regla: al abrir la app, si lo guardado tiene más de 12 h | Sin deudas en dólares, pedirlo en cada apertura sale a la red sin que el número sirva para nada |
| X = 12 h; rango de ₡300 a ₡900 (l. 144) | Se mantienen | — |
| Rechazar un cambio de más del 5 % contra el último valor bueno (l. 144–145) | Se mantiene, con el ajuste de tu análisis del 2 oct (l. 238): solo contra un valor bueno de 7 días o menos; si el último es más viejo, no se compara | Si no, quien vuelve después de meses sin red, con un cambio real grande, queda bloqueado para siempre |
| `{compra, venta, fecha_fuente, obtenido_en, fuente, desactualizado}` (l. 168–169) | Se mantiene entero. La primera versión de esta propuesta había quitado `obtenido_en` y `desactualizado`, y era un error | La frescura sale de `obtenido_en` (sección 3) |
| «Si nunca hubo uno, pedí el tipo manual» (l. 174) | Mientras no haya deudas en dólares, no se pide nada: la línea de Ajustes no sale. Con deudas en dólares, vuelve tu regla | No se le pide un dato a la persona para algo que todavía no usa |
| Sin servidor, caso A (l. 120 y 183) | La función primero, con Hacienda de respaldo adentro | El token del BCCR, que pediste el 10 oct, no puede ir en el teléfono (sección 1) |
| No hablaba de interruptor | Un interruptor `SW_TC`, como `SW_RESPALDO` (otra rama, 6l U1): con `false`, no sale ningún pedido a `/api/tc` y la línea no se ve | Para apagarlo con una línea si el BCCR o Netlify fallan durante la beta |
| No hablaba de la llave | Se guarda en `KEY+'.tc'`. `KEY` es `'homecoming.v7.proto'` (`app/index.html:1342`), así que la llave queda `homecoming.v7.proto.tc` | Sigue la convención de la app: `KEY+'.sync'` (l. 2789) y `KEY+'.wiz'` (l. 1618). La versión anterior proponía `homecoming.v7.tc`, que no la seguía |
| `fetch(url, {credentials:'omit'})`, un tope de 8 s y nunca `new Date("AAAA-MM-DD")` (l. 89–96) | Se mantienen: 8 s en el servidor por cada fuente (16 s en el peor caso; sección 3) | — |

## 5. Texto de spec propuesto (para pegar cuando digás que sí)

Lugar: una sección nueva, «6n», después de la 6m que propone `plan-maquetas-a-app.md` y antes de «## 7. Proceso» (l. 1111 en esta rama; l. 1949 en la otra). Lo marcado **[sin aprobar]** es texto de pantalla nuevo.

> ## 6n. Tipo de cambio del día (X1; Wilmer, 10 oct)
>
> **Qué es.** El tipo de cambio de referencia del dólar del día (compra y venta). Por ahora **solo se muestra**. No convierte nada ni cambia ninguna cuenta, ni el motor, ni la tasa «No la sé» (`RATE_CAP` sigue fijo hasta enero de 2027), ni el formato de los montos. Lo va a usar la idea de colones y dólares cuando se decida.
>
> **De dónde sale.**
> - De una función propia, `/api/tc`, en el mismo dominio de la app: `netlify/functions/tc.mjs`. La lógica va en `servidor/tc.mjs`, sin depender de Netlify, como `boveda.mjs`.
> - Guarda `{compra, venta, fecha_fuente, obtenido_en, fuente, desactualizado}` en Netlify Blobs, en un almacén propio (`tipo-cambio`), aparte de la bóveda. Elige el nombre por contexto, como `nombreBoveda()` (producción, beta y prueba), para que las pruebas no escriban en producción.
> - **Pide afuera solo si `obtenido_en` es de un día anterior en Costa Rica:** así pide una vez por día de calendario como mucho. La frescura nunca sale de `fecha_fuente`, porque en fin de semana o feriado el dato puede ser de otro día.
> - Primero le pide al BCCR los indicadores 317 (compra) y 318 (venta) del servicio web del SDDE, con 8 s de tope. Si falla, le pide a Hacienda (`api.hacienda.go.cr/indicadores/tc/dolar`), con otros 8 s.
> - El token del BCCR vive en una variable de entorno de Netlify. **Nunca** va en el repo ni en la app.
>
> **Qué valida** (en el servidor y otra vez en el teléfono):
> - que compra y venta sean números, o texto con un número;
> - que los dos estén entre ₡300 y ₡900;
> - que la venta sea mayor o igual que la compra;
> - que `fecha_fuente` sea `AAAA-MM-DD` y no pase de mañana en Costa Rica;
> - si el último valor bueno tiene 7 días o menos, que el nuevo no se aparte más del 5 % de él.
>
> Si no pasa, responde el último bueno con `desactualizado: true`. Si nunca hubo uno, responde 503. La fecha se guarda y se muestra como texto: nunca `new Date('AAAA-MM-DD')`, que en Costa Rica da el día anterior.
>
> **En el teléfono.**
> - Un interruptor, `SW_TC`, como `SW_RESPALDO`. Con `false` no sale ningún pedido a `/api/tc` y la línea no se ve.
> - Lo pide solo al abrir Ajustes (y, cuando existan deudas en dólares, al abrir la app), si lo guardado tiene más de 12 h y hay internet. Nunca en la bienvenida, ni en el recorrido, ni en segundo plano.
> - Espera 20 s; si no llega nada, usa lo último que guardó.
> - Se guarda en `KEY+'.tc'`, **fuera de `S`**. No va en el respaldo, ni en el archivo, ni en la sincronización, ni en `dataSig()`. «Borrar todo» lo borra; «Datos de ejemplo» no lo toca.
>
> **Dónde se ve.** Una línea en Ajustes, debajo de las monedas, solo con ₡ o $: «Dólar ({src}, {date}): compra {buy} · venta {sell}» / «Dollar ({src}, {date}): buy {buy} · sell {sell}» [sin aprobar].
> - {src} es «BCCR» o «Hacienda». {date} sale de `fecha_fuente`, con `date_dm` («12 de octubre»).
> - Los montos van al colón, con el formato de siempre y **siempre con ₡**, porque son colones por dólar: «₡450 · ₡456». No se usa `money()` tal cual: esa función pone el símbolo de la moneda elegida.
> - Si nunca hubo dato, la línea no sale. Sin internet sale la del último día que se obtuvo, con su fecha.
>
> **Pruebas** (las escribe otro agente desde este texto; cada una se ve fallar):
> - **Servidor,** con `fetch` simulado y el reloj fijo:
>   - el BCCR bien; el BCCR caído → Hacienda; los dos caídos → el último bueno con `desactualizado`; los dos caídos sin nada guardado → 503;
>   - se rechazan un número fuera de rango, una venta menor que la compra, una fecha futura y un salto de más del 5 % contra un valor de 7 días o menos (y no se rechaza contra uno más viejo);
>   - sin token → Hacienda;
>   - dos llamadas el mismo día → **un solo** pedido afuera, también un sábado con `fecha_fuente` del viernes.
> - **App,** con Playwright y `/api/tc` simulada:
>   - la línea sale con su fecha; sin internet, la del último día; si nunca hubo dato, no sale;
>   - con `SW_TC=false`, cero pedidos y sin línea;
>   - al abrir la app y en la bienvenida, **cero** pedidos a `/api/tc`;
>   - «Borrar todo» lo borra; el respaldo y el archivo no lo llevan;
>   - se mide a 320, 360 y 390 px, de día y de noche, en español y en inglés.
> - **Ningún token** en `app/` ni en la historia de git.
>
> **Costo.** Unos 0.6 créditos al mes con 100 teléfonos y unos 6 con 1,000 (las tarifas no están verificadas en la página de Netlify). La app nunca se vuelve a subir solo para cambiar el número.

## 6. Decisiones para vos (la recomendada primero)

1. **X1-a · Por dónde llega.**
   - **(a) Una función propia en Netlify, a pedido, que le pide al BCCR y a Hacienda si falla (recomendada).**
   - (b) Lo mismo más una función con reloj en producción (1b).
   - (c) El teléfono le pide directo a Hacienda: tu caso A del 2 oct. No hay servidor, pero Hacienda ve quién usa la app.
   - (d) Un valor fijo que cambia con cada versión.
   - (e) Lo escribe la persona.
2. **X1-b · Dónde se ve antes de lo de dólares.**
   - **(a) Una línea en Ajustes, debajo de las monedas (recomendada):** así la ves funcionar en la beta.
   - (b) En ningún lado: solo la función, sin cambio en la app.
3. **X1-c · Cuándo.**
   - **(a) En una versión propia y chica, después de la v7.61 y antes de abrir la beta, aparte del rediseño (recomendada).** En el plan de maquetas sería la v7.68, antes de U4.
   - (b) Junto con colones y dólares, cuando lo decidás.

**Tarea tuya, no decisión, en este orden** (con X1-a «a» o «b»):
1. Leé los términos del servicio web del BCCR (sección 2, punto 1). Si no dejan mostrar el dato en una app, la función usa solo Hacienda.
2. Si dejan, registrá el token con tu correo.
3. Ponelo como variable de entorno del sitio en Netlify. No comprobé el nombre exacto del menú. No lo pegués en el chat.

## 7. Lo que no se toca hasta que decidás

- **La tasa:** `RATE_CAP` y «No la sé» siguen como están; se actualizan en enero de 2027 (CLAUDE.md).
- **El formato de los montos:** ₡ con coma de miles y sin decimales, en toda la app. El tipo de cambio se muestra al colón, sin decimales, para no abrir esa discusión (propuesta, l. 125–127).
- **La idea de colones y dólares:** sigue sin decidir. Nada de ella se construye con esto.

## 8. Fuentes, evaluadas

| Fuente | Tipo | Fecha | Cómo la leí | Para qué la usé | Confianza |
|---|---|---|---|---|---|
| Tu prompt del 2 oct y su análisis: `docs/propuestas/2026-10-02-colones-dolares.md` | Interna | 2 oct 2026 | Leída | El endpoint del SDDE, el 317 y 318 y el estándar (l. 99–103); el caso A y el plan B (l. 120–122 y 183–185); el formato interno, la frescura, el rango y el 5 % (l. 144–145, 168–175 y 238) | — |
| CP-BCCR-027-2025, «Banco Central renueva sitio de Indicadores Económicos…»: https://www.bccr.fi.cr/cr/es/noticias/listado-de-noticias/2025/banco-central-renueva-sitio-de-indicadores-economicos-con-mas-funcionalidades-y-mayor-interaccion-pa.html | Primaria, oficial | 16 jul 2025 | `curl` (HTTP 200) [V] | El sitio nuevo y sus herramientas para aplicaciones | Alta |
| CP-BCCR-040-2025 (PDF): https://www.bccr.fi.cr/content/dam/bccr/comunicacion-y-prensa/comunicados-de-prensa/cp-bccr-040-2025-sitio-indicadores-economicos-solo-nueva-version-noviembre.pdf | Primaria, oficial | 21 oct 2025 | `curl` (HTTP 200, PDF de 4,026,907 bytes, bajado dos veces hoy) y extracción de texto [V]. No lo encontré navegando bccr.fi.cr: lo dio el buscador | Los enlaces viejos dejaron de funcionar el 31 oct 2025; el sitio nuevo es `sdd.bccr.fi.cr` | Alta |
| `Estandar_API_SDDE.pdf`: https://gee.bccr.fi.cr/indicadoreseconomicos/Documentos/DocumentosMetodologiasNotasTecnicas/Estandar_API_SDDE.pdf | Primaria, oficial | 2025 (según el resumen) | **No abierto** (host bloqueado); resumen del buscador [R] | Host, Bearer, TLS y JSON | Media: hay que leerlo |
| micambio-cr: https://raw.githubusercontent.com/CQuiros2/micambio-cr/main/README.md, https://raw.githubusercontent.com/CQuiros2/micambio-cr/main/scripts/lib/bccr-sdde.js y https://raw.githubusercontent.com/CQuiros2/micambio-cr/main/scripts/scrape-tc-diario.js | Secundaria: código de un tercero | Sin fecha vista | `curl` [S] | La ruta exacta, el 317 y 318, la forma de la respuesta y el patrón «token en el servidor» | Media: muestra cómo se usa, no lo garantiza el BCCR |
| Aurum, PR #37: https://github.com/Leiner117/Aurum/pull/37 | Secundaria | Sin fecha vista | Resumen del buscador [R]; con `curl` dio 403 | Que la página vieja de `gee` da 404 | Baja |
| Hacienda, documentación: https://api.hacienda.go.cr/docs | Primaria, oficial | Sin fecha visible; leída el 12 oct 2026 | `curl` [V] | Que es pública y para terceros, sus límites y lo de CGNAT | Alta |
| Hacienda: `https://api.hacienda.go.cr/indicadores/tc/dolar`, `/indicadores/tc` y `/indicadores/tc/dolar/historico` | Primaria (la respuesta misma) | 12 oct 2026, 07:49 en Costa Rica | `curl` [V] | El CORS, el formato, los valores de hoy y el 503 del histórico | Alta para hoy; puede cambiar |
| Netlify, funciones programadas: https://docs.netlify.com/build/functions/scheduled-functions/ | Oficial | — | **No abierto** (bloqueado); resumen del buscador [R] | Cron en UTC, tope de 30 s, solo en el sitio publicado | Media: es central y hay que leerlo |
| Tarifas de Netlify: `docs/investigacion/2026-10-05/finerd/servidor/escepticos/S5-producto-ley-costo.md` | Interna, sobre resúmenes | 6 oct 2026 | Leída en el repo [R] | 2 créditos por 10,000 pedidos, 15 por subida, 300 gratis | Media |

## Cómo llegué aquí

- **Lo central del BCCR no lo pude ver:** el token, los términos, si el número es igual al de Hacienda y qué pasa en fin de semana. Está bloqueado desde aquí. Por eso la recomendación no depende del BCCR: si el token no se consigue o los términos no lo dejan, la misma función usa Hacienda.
- **Pesé más la privacidad que la simplicidad:** (2) es más simple, pero pone a Hacienda en medio.
- **Corregí la primera versión** después de una revisión independiente: citaba a medias tu caso A, medía la frescura con la fecha del dato y no declaraba lo que cambiaba de tu prompt del 2 oct.
- **Duda:** si «daily calls» quería decir guardar la historia de cada día. No la propuse: tu prompt dice no proyectar el tipo de cambio (l. 192).

Skills (regla 11): ninguno aplicaba, son dos .md.

## No comprobado:

- **Todo lo del BCCR marcado [R] o [S]:** la ruta exacta, el formato, cómo se pide el token, el costo, los términos, los límites, el CORS, que 317 y 318 sean la compra y la venta de referencia, y qué devuelve en fin de semana o feriado.
- **Lo de Hacienda:** que su número sea el mismo de referencia del BCCR, y qué devuelve en fin de semana.
- **Lo de Netlify:** que las funciones programadas no corran en los deploys de rama; el tope de 30 s; el tope de tiempo de una función síncrona (frente a los 16 s del peor caso); las tarifas por pedido y por cómputo; y si su CDN cachea las respuestas de una función.
- **Los créditos que quedan hoy:** se recargan el 11, según un supuesto de la otra rama.
- **El nombre del menú de Netlify** para las variables de entorno.
- **Dónde:** nada de esto se probó en iPhone, Safari ni el visor de claude.ai. No hay código: es spec.
- **Revisión:** esta versión corregida no volvió a pasar por la revisión independiente.
