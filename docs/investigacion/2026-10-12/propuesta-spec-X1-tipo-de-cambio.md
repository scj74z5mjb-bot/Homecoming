# Propuesta de spec: el tipo de cambio del día (X1)

12 oct 2026. Para Wilmer.

**Es una propuesta: no está en el spec** (regla 1). El texto listo para pegar está en la sección 4; las decisiones, en la 5.

---

## 1. Qué querés, con tus palabras, y para qué sirve

**X1** en el libro (`docs/DECISIONES.md`, l. 133) era «El cuadro 5508 del BCCR, fila «II semestre 2026», desde su teléfono (para el tope de la tasa)». Tu respuesta del 10 oct:

> «no sabía que tenía que hacerlo, quiero que metamos en el spec del lunes construir este feature, pensé que ya lo habías metido en lista, yo quería que pudiéramos estar haciendo daily calls del api del bccr para que estuviera para cuando vieran la parte de dólares o tipo de cambio»

**Lo leo así:** traer cada día el tipo de cambio del dólar desde el BCCR, para que esté listo cuando exista la parte de dólares.

**Para qué sirve:**
1. **La idea de deudas en colones y dólares** (`docs/propuestas/2026-10-02-colones-dolares.md`), todavía sin decidir. Necesita el tipo de **venta** para pasar a colones una deuda en dólares (totales, horas, ordenar) y para un pago en dólares hecho desde colones (propuesta, «Tipo de cambio»).
2. **Hoy la moneda no convierte nada.** En Ajustes solo cambia el símbolo: «Solo cambia el símbolo. No se convierte nada.» (`currency_hint`, `app/index.html:772` en `origin/proto/v760`).
3. **La tasa «No la sé» es otra cosa:** es un tope legal fijo, `RATE_CAP={'₡':36.48,'$':30.11}` con `RATE_CAP_HASTA='2026-12-31'` (`app/index.html:2210`), y se actualiza a mano en enero de 2027 (CLAUDE.md, «Pendientes»; T10 en el libro). El tipo de cambio no la toca.

**Lo que queda de la X1 original:** el tope de la tasa del II semestre de 2026 sigue sin verse en la fuente oficial. Desde el 1 de noviembre de 2025 los enlaces viejos a los cuadros del BCCR no funcionan (CP-BCCR-040-2025): hay que buscarlo en el sitio nuevo (sección 2, bloque para vos).

**Un choque con lo que escribiste vos.** Tu prompt del 2 oct dice «Decisión tomada: **caso A**. El cliente llama a Hacienda directo, sin servidor» y «El token del BCCR nunca va en el cliente ni en el repo» (propuesta, l. 120–121 y 185). El 10 oct pediste el BCCR. El BCCR pide token, y el token no puede ir en el teléfono: **pedirle al BCCR implica un servidor.** El mismo archivo aclara que la idea entera sigue sin decidir (l. 3).

## 2. Qué ofrece el BCCR, y qué ofrece Hacienda

Las marcas dicen cómo lo supe: **[V]** = lo leí yo con `curl`; **[R]** = solo el resumen de un buscador, sin abrir la fuente; **[S]** = fuente secundaria (código de un tercero) leída con `curl`.

### BCCR

- **Sitio nuevo de Indicadores Económicos (SDDE)** desde el 16 de julio de 2025, con «Herramientas de integración de datos para el desarrollo de aplicaciones (ingeniería de datos)» [V, CP-BCCR-027-2025].
- **Desde el 1 de noviembre de 2025** los datos se consultan solo en el sitio nuevo: https://sdd.bccr.fi.cr/es/IndicadoresEconomicos/Inicio/ [V, CP-BCCR-040-2025].
- **La API del SDDE** [R, del documento oficial `Estandar_API_SDDE.pdf`, que no pude abrir]:
  - host `apim.bccr.fi.cr`, bajo `/SDDE/api`;
  - TLS 1.2 o más;
  - acceso con token: `GET` con `Authorization: Bearer <token>` y JSON;
  - un servicio `POST` para validar la suscripción.
- **La llamada concreta** [S, código de micambio-cr]:
  - Pedido: `GET https://apim.bccr.fi.cr/SDDE/api/Bccr.GE.SDDE.Publico.Indicadores.API/indicadoresEconomicos/{317|318}/series?fechaInicio=AAAA/MM/DD&fechaFin=AAAA/MM/DD&idioma=es`.
  - 317 es la compra y 318 la venta.
  - Respuesta: `{estado, mensaje, datos:[{codigoIndicador, series:[{fecha, valorDatoPorPeriodo}]}]}`.
  - Ese proyecto guarda el token en una variable de entorno y llama desde un trabajo programado en un servidor, no desde el navegador.
- **Cómo se pide el token:** con una suscripción con correo, en el «servicio web» de bccr.fi.cr. Hay páginas para recuperar y cancelar el token [R]; desde aquí esas páginas dan 404. **No encontré** el costo, los términos de uso ni el límite de consultas.
- **El servicio viejo** (SOAP, `wsindicadoreseconomicos.asmx`, `ObtenerIndicadoresEconomicos` con indicador, fechas dd/mm/aaaa, nombre, subniveles, correo y token) [R]. **No sé** si sigue vivo. Un PR de un tercero dice que la página vieja de ventanilla en `gee.bccr.fi.cr` da 404 [R].
- **CORS** (si un navegador lo puede llamar directo): no comprobado, porque el host está bloqueado desde aquí. Aunque lo tuviera, el token quedaría a la vista de cualquiera que abra la app.

### Hacienda

- **`GET https://api.hacienda.go.cr/indicadores/tc/dolar`**, sin token. Hoy, 12 oct a las 07:49 de Costa Rica [V]:
  - HTTP 200 y `access-control-allow-origin: *`;
  - `cache-control: private, no-cache, no-store, must-revalidate`, y manda una cookie;
  - `{"venta":{"fecha":"2026-10-12","valor":455.6},"compra":{"fecha":"2026-10-12","valor":449.86}}`.
- El `OPTIONS` responde 204 [V]. `/indicadores/tc` trae dólar y euro juntos [V]. `/indicadores/tc/dolar/historico` dio **503** hoy, igual que el 1 oct (propuesta, l. 87) [V].
- **Su documentación oficial** (`https://api.hacienda.go.cr/docs`) [V]:
  - es una «API pública», para «facilitar la integración de aplicaciones desarrolladas por terceros»;
  - límites por IP: 20 pedidos por segundo en 5 s (100 como máximo) y 10 por segundo en 120 s (1,200); si se pasa, la IP queda bloqueada 10 minutos;
  - advierte que en Costa Rica muchas personas comparten la misma IP (CGNAT) y que en la nube cientos de clientes salen por una sola IP;
  - recomienda guardar los datos en el teléfono o en el servidor;
  - soporte: facturati@hacienda.go.cr.
- **¿Es el mismo número que el 317 y 318 del BCCR?** No comprobado: el BCCR no abre desde aquí.
- **Cuánto se movió:** la venta pasó de ₡460.73 (1 oct, propuesta) a ₡455.60 (12 oct): −1.1 % en 11 días. Son dos datos, no una serie.

### Lo que te pido que abrás (todo junto)

Desde aquí no abren `sdd.bccr.fi.cr`, `apim.bccr.fi.cr`, `gee.bccr.fi.cr` ni `docs.netlify.com`: la política de red del entorno los rechaza. Las páginas del servicio web en `www.bccr.fi.cr` dan 404.

1. https://sdd.bccr.fi.cr/es/IndicadoresEconomicos/Inicio/ → el tipo de cambio de referencia del 12 oct. ¿Compra ₡449.86 y venta ₡455.60, como Hacienda?
2. En ese sitio, el «Centro de Ayuda» o el «servicio web»: cómo se pide el token, si es gratis, los términos de uso (¿se puede mostrar el dato en una app?) y el límite de consultas.
3. En el mismo sitio, la tasa máxima del II semestre de 2026 (el antiguo cuadro 5508): ¿36.48 % en colones y 30.11 % en dólares?
4. **O, si preferís que lo lea yo:** en la configuración del entorno (el menú del entorno en la barra de título de la sesión → Edit → Network access), agregá esos cuatro dominios en «Allowed domains», con la casilla de los gestores de paquetes marcada. Pasos: https://code.claude.com/docs/en/cloud-environments#network-access.

## 3. El problema del servidor, con honestidad

**Hoy la app no le pide nada a nadie,** salvo el respaldo cifrado, que en la beta va escondido y apagado (otra rama, spec 6l U1).

**El único servidor** es una función de Netlify: `netlify/functions/sync.mjs`, con Netlify Blobs y la lógica en `servidor/boveda.mjs`. Guarda paquetes cerrados que no puede leer. El service worker ya deja pasar sin caché todo lo de `/api/` (`app/sw.js:10` en v7.60).

**Un dato que cambia el diseño** [R: el texto de contexto de la propia Netlify, citado por el buscador; no lo abrí]: las funciones programadas (cron) solo corren en el sitio publicado, no en vistas previas ni en deploys de rama. `beta--` y `beta-prueba--` son deploys de rama: **una función programada no correría en la beta.** Por eso propongo una función que se llama a pedido y guarda el dato del día.

| | (1) Función propia en Netlify, a pedido | (2) El teléfono le pide directo | (3) Valor fijo por versión | (4) Lo escribe la persona |
|---|---|---|---|---|
| **Cómo funciona** | La app llama a `/api/tc` (su mismo dominio). Si el dato guardado en Blobs es de hoy y tiene menos de 12 h, lo devuelve; si no, le pide al BCCR (317 y 318, token en una variable de entorno), y si el BCCR falla, a Hacienda. Valida, guarda y devuelve. Al BCCR le pide a lo sumo una vez por día, aunque la abran mil teléfonos | Al BCCR: **no**, el token quedaría a la vista. A Hacienda: sí se puede hoy (CORS abierto, sin token). Es tu caso A del 2 oct | El número va escrito en `index.html` con su fecha, como el tope de la tasa. Una prueba falla sola cuando vence | «Mi banco me cobra ₡___» (propuesta del 2 oct) |
| **Sin internet** | Usa el último que guardó el teléfono, con su fecha | Igual | Siempre funciona | Siempre funciona |
| **Costo** | Créditos de Netlify [R, tarifas del escéptico de S5 de finerd]: 2 créditos por cada 10,000 pedidos. Con 100 teléfonos que lo piden una vez al día, unos 3,000 al mes: **≈ 0.6 créditos**; con 1,000, ≈ 6. Más el cómputo, que no puedo calcular sin las tarifas oficiales. Para comparar: cada subida de versión cuesta 15 | 0 créditos | 0 | 0 |
| **Qué sale del teléfono** | Un pedido al mismo dominio que ya sirve la app: IP, hora y navegador, que Netlify ya ve al cargar la app. Ningún dato de la persona | Cada teléfono le dice a Hacienda (la autoridad tributaria) su IP, la hora y desde qué app (el encabezado `Origin`). Con `credentials:'omit'` no se guarda la cookie | Nada | Nada |
| **¿Rompe «todo vive en el teléfono»?** | No saca datos de la persona. Sí agrega algo que depende de la red | No saca datos de la persona. Suma un tercero que ve quién usa la app | No | No |
| **Riesgos** | Un token que cuidar (si vence o lo cancelan, sigue Hacienda). Si alguien llama la función sin parar, gasta créditos (un encabezado de caché lo baja, si Netlify cachea respuestas de funciones: no comprobado). Si Netlify cae, queda el último guardado | Depende de que Hacienda deje el CORS abierto. Con mucha gente detrás de la misma IP (CGNAT), los límites de Hacienda son por IP. Si algún día hay CSP, hay que abrir ese dominio | Envejece: −1.1 % en 11 días. Cuando la app sea nativa, las versiones salen más lento | Pide un dato a quien no tiene educación financiera, y se olvida de actualizarlo. Es lo que de verdad cobra su banco (ventanilla), no la referencia |

**Lo que no se hace nunca:** subir la app todos los días con el número adentro. Son 15 créditos × 30 = 450 al mes, más que los 300 gratis, y al acabarse Netlify pausa **todo** el sitio [R; otra rama, 6l U1]. Medido el 6 oct: 192.5 créditos gastados de 300 (otra rama, 6l U1).

**Mi recomendación: (1), a pedido, con el BCCR primero y Hacienda de respaldo. Y (4) como ajuste opcional cuando llegue lo de dólares.**
- Cumple lo que pediste: el BCCR, al día.
- Ningún tercero ve quién usa la app.
- Funciona en la beta, que es un deploy de rama.
- Cuesta casi nada.
- Si el BCCR falla, sigue Hacienda.
- Contra (2) pierde en piezas: una función más y un token que cuidar.

**Te llevo la contraria en una cosa:** hoy, sin deudas en dólares, el número no cambia ninguna cuenta. Construirlo ya cuesta poco y deja la tubería probada en la beta, pero no le sirve a nadie hasta que decidás lo de colones y dólares. Por eso lo propongo chico, aislado, sin tocar la matemática, y después de «no perder datos» (v7.61).

## 4. Texto de spec propuesto (para pegar cuando digás que sí)

Lugar: sección nueva «6n», después de la 6m que propone `plan-maquetas-a-app.md` y antes de «## 7. Proceso» (l. 1111 en esta rama; l. 1949 en la otra). Lo marcado **[sin aprobar]** es texto de pantalla nuevo.

> ## 6n. Tipo de cambio del día (X1; Wilmer, 10 oct)
>
> **Qué es.** El tipo de cambio de referencia del dólar del día (compra y venta). Por ahora **solo se muestra**: no convierte nada y no cambia ninguna cuenta, ni el motor, ni la tasa «No la sé» (`RATE_CAP` sigue fijo hasta enero de 2027), ni el formato de los montos. Lo va a usar la idea de colones y dólares cuando se decida.
>
> **De dónde sale.**
> - De una función propia, `/api/tc`, en el mismo dominio de la app: `netlify/functions/tc.mjs`. La lógica va en `servidor/tc.mjs`, sin depender de Netlify, como `boveda.mjs`.
> - Cuando la llaman, devuelve lo guardado en Netlify Blobs si es del día de hoy en Costa Rica y tiene menos de 12 h.
> - Si no, le pide al BCCR los indicadores 317 (compra) y 318 (venta) del servicio web del SDDE, con 8 s de tope. Si el BCCR falla, le pide a Hacienda (`api.hacienda.go.cr/indicadores/tc/dolar`).
> - Valida, guarda y responde `{compra, venta, fecha, fuente}`.
> - El token del BCCR vive en una variable de entorno de Netlify, **nunca** en el repo ni en la app.
> - El almacén es propio (`tipo-cambio`), aparte de la bóveda, y elige su nombre por contexto como `nombreBoveda()` (producción, beta y prueba), para que las pruebas no escriban en producción.
>
> **Qué valida** (en el servidor y otra vez en el teléfono):
> - compra y venta son números, o texto con un número;
> - los dos están entre ₡300 y ₡900;
> - la venta es mayor o igual que la compra;
> - la fecha es `AAAA-MM-DD` y no pasa de mañana en Costa Rica.
>
> Si no pasa, se queda el último dato bueno. Si nunca hubo uno, el servidor responde 503. La fecha se guarda y se muestra como texto: nunca `new Date('AAAA-MM-DD')`, que en Costa Rica da el día anterior.
>
> **En el teléfono.**
> - Lo pide solo al abrir Ajustes (y, cuando exista, al ver una deuda en dólares), si lo guardado tiene más de 12 h y hay internet. Nunca al abrir la app, ni en la bienvenida, ni en el recorrido, ni en segundo plano.
> - Se guarda aparte, en `homecoming.v7.tc`: **fuera de `S`**. No va en el respaldo, ni en el archivo, ni en la sincronización, ni en `dataSig()`.
> - «Borrar todo» lo borra; «Datos de ejemplo» no lo toca.
>
> **Dónde se ve.** Una línea en Ajustes, debajo de las monedas, solo con ₡ o $: «Dólar ({src}, {date}): compra {buy} · venta {sell}» / «Dollar ({src}, {date}): buy {buy} · sell {sell}» [sin aprobar].
> - {src} es «BCCR» o «Hacienda».
> - {date} sale de `date_dm` («12 de octubre»).
> - Los montos van al colón, con el formato de siempre y **siempre con ₡**, porque son colones por dólar: «₡450 · ₡456». No se usa `money()` tal cual, porque esa función pone el símbolo de la moneda elegida.
> - Si nunca hubo dato, la línea no sale. Sin internet sale la del último día que se obtuvo, con su fecha.
>
> **Pruebas** (las escribe otro agente desde este texto; cada una se ve fallar):
> - Servidor, con `fetch` simulado: el BCCR bien; el BCCR caído → Hacienda; los dos caídos → el último bueno; los dos caídos sin nada guardado → 503; un número fuera de rango, una venta menor que la compra y una fecha futura se rechazan; sin token → Hacienda; dos llamadas el mismo día → **un solo** pedido afuera.
> - App, con Playwright y `/api/tc` simulada: la línea con su fecha; sin internet, la del último día; nunca obtenido, sin línea; al abrir la app y en la bienvenida, **cero** pedidos a `/api/tc`; «Borrar todo» lo borra; el respaldo y el archivo no lo llevan; a 320, 360 y 390 px, de día y de noche, en español y en inglés.
> - Ningún token en `app/` ni en la historia de git.
>
> **Costo.** Unos 0.6 créditos al mes con 100 teléfonos y unos 6 con 1,000 (tarifas sin verificar en la página de Netlify). La app nunca se vuelve a subir solo para cambiar el número.

## 5. Decisiones para vos (la recomendada primero)

1. **X1-a · Por dónde llega.**
   - **(a) Una función propia en Netlify que le pide al BCCR, y a Hacienda si falla (recomendada).**
   - (b) El teléfono le pide directo a Hacienda: tu caso A del 2 oct. Sin servidor, pero Hacienda ve quién usa la app.
   - (c) Un valor fijo que cambia con cada versión.
   - (d) Lo escribe la persona.
2. **X1-b · Dónde se ve antes de lo de dólares.**
   - **(a) Una línea en Ajustes, debajo de las monedas (recomendada):** así la ves funcionar en la beta.
   - (b) En ningún lado: solo la función, sin cambio en la app.
3. **X1-c · Cuándo.**
   - **(a) Una versión propia y chica, después de la v7.61 y antes de abrir la beta, aparte del rediseño (recomendada).**
   - (b) Junto con colones y dólares, cuando lo decidás.

**Tarea tuya, no decisión.** Con (a):
- registrá el token del BCCR con tu correo;
- ponelo como variable de entorno del sitio en Netlify (no comprobé el nombre exacto del menú);
- no lo pegués en el chat;
- y abrí lo de la sección 2.

## 6. Lo que no se toca hasta que decidás

- **La tasa:** `RATE_CAP` y «No la sé» siguen como están; se actualizan en enero de 2027 (CLAUDE.md).
- **El formato de los montos:** ₡ con coma de miles y sin decimales, en toda la app. El tipo de cambio se muestra al colón, sin decimales, para no abrir esa discusión (propuesta, 0.3, punto 1).
- **La idea de colones y dólares:** sigue sin decidir. No se construye nada de ella con esto.

## 7. Fuentes, evaluadas

| Fuente | Tipo | Fecha | Cómo la leí | Para qué la usé | Confianza |
|---|---|---|---|---|---|
| CP-BCCR-027-2025, «Banco Central renueva sitio de Indicadores Económicos…» (bccr.fi.cr, noticias) | Primaria, oficial | 16 jul 2025 | `curl` [V] | El sitio nuevo y sus herramientas para aplicaciones | Alta |
| CP-BCCR-040-2025 (PDF, bccr.fi.cr) | Primaria, oficial | 21 oct 2025 | `curl` y extracción de texto [V] | Los enlaces viejos dejaron de funcionar el 31 oct 2025; el sitio nuevo `sdd.bccr.fi.cr` | Alta |
| `Estandar_API_SDDE.pdf` (gee.bccr.fi.cr) | Primaria, oficial | 2025 (según el resumen) | **No abierto** (host bloqueado); resumen del buscador [R] | Host, Bearer, TLS, JSON | Media: hay que leerlo |
| micambio-cr: `README.md` y `scripts/lib/bccr-sdde.js` (raw.githubusercontent.com) | Secundaria: código de un tercero | Sin fecha vista | `curl` [S] | La ruta exacta, el 317/318, la forma de la respuesta y el patrón «token en el servidor» | Media: muestra cómo se usa, no lo garantiza el BCCR |
| Aurum, PR #37 (GitHub) | Secundaria | Sin fecha vista | Resumen del buscador [R] | Que la página vieja de `gee` da 404 | Baja |
| Hacienda: `api.hacienda.go.cr/docs` | Primaria, oficial | Sin fecha visible; leída el 12 oct 2026 | `curl` [V] | Que es pública, para terceros, sus límites y CGNAT | Alta |
| Hacienda: `/indicadores/tc/dolar`, `/tc` y `/historico` | Primaria (la respuesta misma) | 12 oct 2026, 07:49 CR | `curl` [V] | CORS, el formato, los valores de hoy, el 503 del histórico | Alta para hoy; puede cambiar |
| Netlify: funciones programadas (docs.netlify.com) | Oficial | — | **No abierto** (bloqueado); resumen del buscador [R] | Cron en UTC, 30 s de tope, solo en el sitio publicado | Media: es central, hay que leerlo |
| Tarifas de Netlify (escéptico de S5, `docs/investigacion/2026-10-05/finerd/servidor/escepticos/S5-producto-ley-costo.md`) | Interna, sobre resúmenes | 6 oct 2026 | Leída en el repo [R] | 2 créditos por 10,000 pedidos, 15 por deploy, 300 gratis | Media |
| `docs/propuestas/2026-10-02-colones-dolares.md` | Interna (tu prompt y el análisis) | 2 oct 2026 | Leída | El caso A, la venta para convertir, el rango ₡300–₡900, la fecha como texto | — |

## Cómo llegué aquí

- **Lo central** del BCCR (el token, los términos, si el número es igual al de Hacienda) no lo pude ver: está bloqueado desde aquí. Por eso la recomendación no depende del BCCR: si el token no se consigue o los términos no dejan, la misma función usa Hacienda.
- **Pesé más la privacidad** que la simplicidad: (2) es más simple, pero pone a Hacienda en medio.
- **Lo que más me sorprendió:** que una función programada no correría en la beta. Eso cambió la propuesta de «una llamada diaria con reloj» a «una llamada diaria a pedido».
- **Duda:** si «daily calls» quería decir guardar la historia de cada día. No la propuse: la idea de dólares dice no proyectar el tipo de cambio.

## No comprobado:

- Todo lo del BCCR que dice [R] o [S]: la ruta exacta, el formato, cómo se pide el token, el costo, los términos, los límites, el CORS y que 317/318 sean la compra y la venta de referencia.
- Que el número de Hacienda sea el mismo de referencia del BCCR.
- Lo de Netlify: que las funciones programadas no corran en los deploys de rama, el tope de 30 s, las tarifas por pedido y por cómputo, y si cachea en su CDN las respuestas de una función.
- Cuántos créditos quedan hoy (se recargan el 11, según un supuesto de la otra rama).
- El nombre del menú de Netlify para las variables de entorno.
- Nada de esto se probó en iPhone, Safari ni el visor de claude.ai. No hay código: es spec.
- Este documento no pasó por `revisor-entrega` (regla 12): desde aquí no puedo lanzar agentes. Queda para la coordinación.
