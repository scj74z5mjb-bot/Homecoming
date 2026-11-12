# Punto 1 · La beta en una rama aparte de Netlify, «bien construida»

Propuesta (regla 1). No se implementó nada, no se tocó git ni el repo.
Fecha: 2026-10-06. Base: rama de trabajo, `proto/l-cambiar` @ 1ab6204 (v7.56, solo lectura) y `main` (solo lectura, `git show`).

---

## 0. En corto, Wilmer

1. **Corrección a lo que creíamos:** `main` **no tiene** la función del respaldo. En `main` solo están `netlify.toml` y `app/` (v7.16). `netlify/functions/sync.mjs`, `servidor/` y `package.json` existen desde v7.37 en la rama de trabajo y en los prototipos, nunca en `main`. O sea: **el servidor del respaldo nunca ha corrido en Netlify.** La primera vez va a ser en la rama `beta`.
2. **La rama `beta` se publica sola** una vez que vos la activás en Netlify. URL: `https://beta--<nombre-de-tu-sitio>.netlify.app`. Es gratis en créditos (los deploys de rama no cobran; el tráfico sí).
3. **El almacén del respaldo se comparte con producción.** El código usa `getStore('boveda')`, que es de todo el sitio, en todos los contextos. Hoy no choca (producción no tiene la función), pero el día que `main` la tenga, beta y producción escriben en el mismo lugar. Propongo un nombre de almacén por contexto (sección 2).
4. **Cada URL guarda sus propios datos.** Lo que una persona anote en la URL de beta no aparece en otra URL (otra dirección = otro localStorage, otro ícono instalado). Hay que elegir la URL de la beta **antes** de darla y no cambiarla durante la beta.
5. **Lo que bloquea la beta**, en una línea cada uno: el doble conteo (D1), «Ya pagué» con el interés del mes, no perder datos (instalar y recordar el respaldo), la encuesta y la guía que prometen cosas falsas (precio PRO incluido), el recorrido en un iPhone real, y decidir qué pasa con el respaldo automático en la beta. Detalle en la sección 3.
6. **El borrador del presupuesto se publicaría también.** `app/presupuesto.html` está dentro de `app/`, así que quedaría en `beta--…/presupuesto.html`. Decidí si va o no.

---

## 1. (a) Pasos en Netlify

**Ojo con la fuente:** el contenedor no deja abrir `docs.netlify.com` (lo bloquea la red). Lo de abajo sale de los extractos que da el buscador de esas mismas páginas oficiales, no de leer la página entera. Los nombres exactos de los menús pueden variar; si no los ves igual, mandame captura.

### Lo que hacés vos (unos clics, una vez)

1. Entrá a app.netlify.com y abrí el proyecto de Homecoming.
2. Andá a **Project configuration › Developer settings › Continuous deployment › Branches and deploy contexts** y tocá **Configure**. (En la versión vieja de la interfaz el grupo se llamaba «Build & deploy».)
3. **Production branch:** dejalo en `main`. No lo cambiés.
4. **Branch deploys:** elegí **Let me add individual branches**, escribí `beta` y tocá **Save**. Se puede escribir aunque la rama todavía no exista.
5. **Deploy Previews:** dejalo como está o ponelo en *None*. Ojo: el PR #1 (que nunca se mergea) podría generar una vista previa de la rama de trabajo. No daña, pero es otra URL pública con código viejo.
6. (Si aprobás la sección 2.3) **Project configuration › Environment variables › Add a variable**: nombre `HC_BOVEDA`, con valor distinto por contexto: *Branch deploys* = `boveda-beta`, *Production* = `boveda`. Si tu plan deja elegir alcances (*scopes*), que incluya **Functions**.
7. Cuando yo suba la rama `beta` a GitHub (con tu permiso, nunca `main`), Netlify la publica sola. La ves en la pestaña **Deploys**, marcada como *Branch deploy*.

### La URL

`https://beta--<nombre-de-tu-sitio>.netlify.app` (nombre de la rama, dos guiones, nombre del sitio). Si querés `beta.tudominio.com`, Netlify lo hace con **Branch subdomains**, pero **solo si el dominio usa Netlify DNS** (hay que cambiar los servidores de nombre en el registrador). Para la beta no hace falta.

### Lo que necesito de vos

| Dato | Para qué |
|---|---|
| El nombre del sitio (lo que va antes de `.netlify.app`) o una captura de la página del proyecto | Armar la URL y revisarla |
| Tu rol en el equipo (Owner o Developer) | Solo esos pueden activar deploys de rama |
| Tu plan: Free con créditos, Personal, Pro o uno viejo (Starter) | Créditos, alcances de variables y contraseña cambian por plan |
| Captura de **Usage** (créditos usados este mes) | Saber cuánto margen hay (sección 2.2) |
| Que el repo conectado es `scj74z5mjb-bot/Homecoming` y la rama de producción es `main` | Que la rama `beta` caiga en el sitio correcto |
| Si en la interfaz hay un *Publish directory* o *Base directory* escrito a mano | Puede pisar lo de `netlify.toml` (`app/`) |
| Si tenés dominio propio y quién maneja su DNS | Solo si querés `beta.tudominio.com` |
| Tu permiso explícito para que yo cree y suba la rama `beta`, y desde qué versión | Es una rama que se publica sola para gente real; la trato como tu enlace: no sale sin tu sí |
| Tu decisión sobre el respaldo en la beta (sección 3, B7) | Cambia lo que se ve |

---

## 2. (b) Netlify Blobs y la función en la rama `beta`

### 2.1 ¿Funcionan en un deploy de rama?

- **La función sí.** Según Netlify, las funciones se construyen y publican con cada deploy, y son inmutables: un cambio en producción no cambia la versión de un deploy de rama. La de `beta` responde en `beta--…/api/sync/*`.
- **La app llama a la función de su propia dirección:** `API=(window.HC_API||location.origin)+'/api/sync'` (línea 2571 de v7.56, sin contar la línea del arte). En la URL de beta llama a la función de beta. El service worker no guarda nada de `/api/` (`app/sw.js`, línea 10). Bien.
- **Blobs sí.** `getStore` funciona desde Functions sin configurar nada.
- **No comprobado:** que Netlify instale `@netlify/blobs` con `command = ""` en `netlify.toml`. Lo normal es que instale las dependencias de `package.json` antes de empaquetar la función, pero nunca se probó con este repo. Se ve en el primer deploy de `beta`: si falla, el registro del deploy lo dice.

### 2.2 ¿El almacén se comparte con producción?

**Sí.** La documentación dice que `getStore` abre un almacén de todo el sitio: los datos sobreviven a los deploys nuevos y están **disponibles en todos los contextos** (producción, vistas previas, ramas). El otro tipo, `getDeployStore`, es por deploy y se borra con el deploy: no sirve para un respaldo.

`netlify/functions/sync.mjs` usa `getStore({ name: 'boveda', consistency: 'strong' })`. Beta y producción escribirían en `boveda`.

### 2.3 Riesgos y qué propongo

| Riesgo | Hoy | Propuesta |
|---|---|---|
| Beta y producción comparten la bóveda: un error en la función de beta, o una prueba, podría tocar respaldos de gente de producción | No pasa todavía (producción no tiene la función) | **Un nombre por contexto:** `name: process.env.HC_BOVEDA \|\| 'boveda'` y la variable del paso 6. Un cambio de una línea en `sync.mjs`, sin nada visible. Antes de que alguien active el respaldo en beta |
| Los deploys viejos de `beta` siguen vivos en su propia URL fija y su función escribe en el mismo almacén | Cierto para cualquier deploy | Aceptarlo; la función casi no cambia. No compartir URLs de deploys viejos |
| Si se acaban los créditos del plan Free, Netlify **pausa todos tus proyectos** (también la beta) hasta el mes siguiente | Depende de tu plan | Mirar **Usage** antes de abrir. Tarifas publicadas (abril 2026): 20 créditos por GB de tráfico, 2 por cada 10,000 pedidos, 10 por GB-hora de funciones; el Free trae 300 al mes. La app pesa ~3,6 MiB con compresión: 1 GB alcanza para unas 270 primeras aperturas (cuenta mía, no medida en Netlify). Con 5–8 personas sobra, **si** tu plan es ese |
| La URL de beta es pública: quien la tenga entra | Igual que hoy en `main` | Los datos no viajan al servidor salvo con el respaldo, y van cifrados. La contraseña de Netlify existe solo en planes pagos, y proteger solo las ramas parece ser de Enterprise (no comprobado para tu plan). Propuesta: no la publiques en redes; mandala por WhatsApp a cada persona |
| Cada URL tiene sus propios datos (localStorage, ícono instalado) | Cierto | Fijar la URL de beta y no moverla. Al pasar a producción, la gente usa «Guardar respaldo» y «Restaurar». Escribirlo en la guía |
| Nada se ha probado contra Blobs de verdad (etag, 409 cuando dos teléfonos escriben a la vez, límite de tiempo, `rateLimit`, qué guarda Netlify en sus registros) | Síntesis del respaldo, sección 4.5 | La rama `beta` con su propia bóveda **es** el deploy de prueba que pedía el paquete 3. Correr ahí el guion de la síntesis antes de dar la URL a nadie |
| La función no limita pedidos (no hay `rateLimit` en `servidor/boveda.mjs`) | Cierto en v7.56 | Paquete 3. No bloquea si en la beta nadie activa el respaldo |

---

## 3. (c) Qué falta para una beta «bien construida»

Fuentes: `docs/ESTADO.md`, CLAUDE.md «Pendientes», spec 6l S y 6l T (T7), `docs/investigacion/PLAN-PRUEBAS-BETA.md`, `docs/investigacion/2026-10-05/v756/CIERRE.md` (W1–W11) y `docs/investigacion/2026-09-29/respaldo-revision-SINTESIS.md`.

**Criterio:** bloquea lo que muestra un número falso, hace perder datos, promete algo falso o rompe la primera entrada en un iPhone. Lo demás es «conviene» o «puede esperar».

### 3.1 Bloquea la beta

| # | Qué | De dónde | ¿Necesita a Wilmer? |
|---|---|---|---|
| B1 | **Qué código va a la beta.** Hoy lo más nuevo es el prototipo (`proto/l-cambiar`, v7.56), no la rama de trabajo (v7.51). Hay que decidir que el prototipo pasa a ser la versión | ESTADO §5 paso 6 | Sí |
| B2 | **El doble conteo al terminar Armá tu plan** (D1 e). Lo vieron las 10 personas simuladas. Está en v7.51 y v7.56 | Spec 6l S D1, v7.59; ESTADO §9 | Respuestas P1a–P1c |
| B3 | **«Ya pagué» con el interés del mes.** Hoy los intereses arrancan en 0: el saldo baja más de lo real. Con dos semanas de números reales, la persona ve un saldo que no es | T7 punto 2; spec 6e5 D; plan beta §2.6 | Sí (6e5 D) |
| B4 | **No perder datos:** pedir que instalen la app y recordar el respaldo a mano. `navigator.storage.persist()` ya se pide (línea 2813), pero no alcanza: perder el teléfono es el riesgo más grande de la app (spec 6e9 C) | T7 punto 3 | Textos nuevos |
| B5 | **Encuesta y guía al día.** La encuesta dice «alpha 6.15», pregunta «¿Pagarías US$2.99 al mes?» por un PRO que no existe, y dice que las respuestas «se mandan solas» (no es así). La guía habla de «Ahorro» y promete «nadie más los ve». Y «Contanos» | T7 punto 4; plan beta §2.3 y §12 | Textos |
| B6 | **Lo legal:** en la beta no se cobra y no se muestra precio (sale de la encuesta, B5). No se cobra nada antes del abogado. Consentimiento del plan beta §4 | Spec 6e9 F5; plan beta §4 | Ya decidido; solo cumplirlo |
| B7 | **Qué pasa con el respaldo automático en la beta.** Hay una falla crítica: con el respaldo encendido, cargar datos de ejemplo reemplaza los datos reales en todos los teléfonos y en el servidor, **también con un solo teléfono**. Restaurar un archivo borra en silencio lo que anotó el otro teléfono. Y nadie ha preguntado al abogado sobre guardar datos cifrados en un servidor de terceros (Ley 8968). Opciones abajo | Síntesis del respaldo §0 y §4.1, 4.2, 4.8 | Sí |
| B8 | **Bóveda separada de producción** (sección 2.3), si la función va en la rama | Este informe | Sí (variable en Netlify) |
| B9 | **El recorrido en un iPhone real.** Sale a toda persona nueva. Hay 2 bloqueantes de la ronda 4 (el dedo apoyado al abrir y el brinco al cerrar: arreglos 6 y 7, v7.57) y el candado de T4c, que no está probado en iPhone | Spec 6l S 6–7; T4c; ESTADO §9 | Probarlo vos (2 min) |
| B10 | **Probar la URL de beta en tu iPhone** antes de darla: instalar, abrir sin internet, que suba de versión sola, atrás con el gesto | CLAUDE.md «Probar en iPhone» | Vos |

**B7, opciones (la recomendada primero):**
- **a (recomendada): la beta sale sin respaldo automático a la vista.** Solo el respaldo a mano (el archivo), con recordatorio (B4). Mientras tanto, en la bóveda de beta se corre la prueba de servidor real (paquete 3) sin personas. Cambia lo que se ve, así que pasa por el spec. Es lo más simple para gente sin educación financiera: una cosa menos que entender.
- b: respaldo de **un** teléfono sí, «Conectar otro teléfono» no. Antes: arreglar datos de ejemplo y restaurar con el respaldo encendido (las dos decisiones de la síntesis §4.1 y §4.2), probar en Netlify real y preguntar al abogado.
- c: todo, con los paquetes 3 y 4 terminados. Es lo que pide la prueba de 5 parejas (6e9 F4: «con todo bien configurado, nada a medias»). Es lo más largo.

### 3.2 Conviene antes

| # | Qué | De dónde |
|---|---|---|
| C1 | **W1 y W2:** Hoy se contradice cuando terminás las deudas (₡0 en la tarjeta y −₡50,000 en el recibo); «Cambiar» de «Pago a deudas» abre un total viejo. Pasa solo al terminar las deudas: raro en dos semanas, pero es un número que no cuadra | CIERRE W1, W2 (recomendadas: a y a) |
| C2 | **W4, W5, W6:** frases del paso 4 y de Tu plan que dicen «la más pequeña» o «la que cobra más intereses» cuando no es cierto o no es claro | CIERRE; textos de v7.58 |
| C3 | **W3:** el recorrido de Tu plata deja filas afuera en pantallas bajas (iPhone SE) | CIERRE (recomendada a, confirmar en iPhone) |
| C4 | **W8:** «Más abajo» tapa «Todo lo de este mes está pagado» a 320 px durante 6,5 s | CIERRE (recomendada a) |
| C5 | **Lo de v7.57 y v7.58 del spec 6l S:** la lista 1–31 del día (10), la tira de Progreso (4), textos (1, 9, D10, D3, D8, D7, D6, 11, D5) | Spec 6l S |
| C6 | **Los comentarios del 5 oct (6l T):** T1 opción A, T4 Ajustes (pantalla completa, «Atrás», candado), T5 círculo A, T6 opción A, T2, T3, T8 | Spec 6l T |
| C7 | **T7 punto 5, ingreso sin día de pago fijo** (el barbero gana diario: decidido que entra a la lista). Es una función nueva: spec primero. Sin esto, alguien como el barbero choca desde la bienvenida | Spec 6l T, T7 |
| C8 | **D3 / `SW_NEUTRO`:** palabras que sirven sin salario. Va de la mano de C7 | Spec 6l S D3 (P3) |
| C9 | **Peso:** ~5,3 MB (3,57 MiB con compresión). La primera apertura en 4G no se ha medido desde v7.41. Medirla en la URL de beta con tu teléfono | CLAUDE.md «Peso» |
| C10 | **Contraste del botón rojo de noche** (2,4:1) | CLAUDE.md «Contraste» |
| C11 | **La tarjeta del nombre empuja «Ya pagué» fuera de la pantalla** a 320 px la primera vez | ESTADO §9 |
| C12 | **`botonestest` en inglés** (el recibo en inglés se salía sin que ninguna prueba lo viera) | ESTADO §7b |
| C13 | **`app/presupuesto.html`:** sacarlo de la beta o dejarlo. Es un borrador con decisiones pendientes (D2, D7, D9 del presupuesto) y quedaría público en `beta--…/presupuesto.html` | Este informe |
| C14 | **M · coma de miles al escribir** (v7.60). Cambia cómo se escribe cada monto: si entra, que entre antes de la beta, no a la mitad | Spec 6l S M |

### 3.3 Puede esperar (después de la primera tanda de personas)

- **Respaldo paquetes 3 y 4** (servidor honesto probado, subida que se repite, saldo que sale de los pagos, validar con aviso y la CSP) **si** la beta sale con B7 a. Igual: no se ofrece «Conectar otro teléfono» hasta que estén.
- **Prueba con 5 parejas:** necesita el respaldo completo (6e9 F4).
- **W7, W9, W10, W11** (redacción del spec, montos de ocho cifras a 320, gustos).
- Stickers de Astra que faltan (los de código ya funcionan).
- Arte: balanza de Tu plan, dominó o bolinchas.
- «setiembre» o «septiembre».
- Tasa «No la sé»: **actualizar en enero 2027.** Si la beta sigue en enero, pasa a «bloquea».
- Colones y dólares (idea guardada), check-in mensual, correos del banco, presupuesto PRO.

---

## 4. (d) Orden de versiones hasta la beta

Sin horas: no planeé contra el código y la regla del 3 oct prohíbe dar un rango sin base.

| Paso | Qué | Necesita |
|---|---|---|
| 0 | **Vos:** los datos de Netlify (sección 1), B1 (qué código), B7 (respaldo a, b o c), 6e5 D (interés en «Ya pagué»), W1–W11 | Tus respuestas |
| 1 | **Rama `beta` con v7.56, solo para vos.** Sirve de enlace de prueba aparte (regla 12): comprobar en tu iPhone instalar, service worker, peso en 4G (C9) y que la función y la bóveda separada (B8) andan. Correr ahí el guion de servidor real (paquete 3) sin personas | Paso 0, cambio de una línea en `sync.mjs` |
| 2 | **v7.57** (lo de iPhone de 6l S: 6, 7, 10, 4 tira) con T4c y T5 de 6l T. Probar el recorrido en tu iPhone (B9) | Lo que construye el otro workflow |
| 3 | **v7.58** (textos de 6l S y 6l T, W4–W6) | Tus respuestas T y P |
| 4 | **v7.59** (matemática: 8, pago a medias, D1, D7 fila) más «Ya pagué» con interés (B3) y W1/W2 | Tus respuestas P1, P6, 6e5 D |
| 5 | **v7.60** (M), si decidís que entra antes | Tu decisión (C14) |
| 6 | **v7.61, «lista para la beta»:** no perder datos (B4), encuesta, guía y «Contanos» (B5), respaldo según B7, presupuesto dentro o fuera (C13). Ingreso sin día de pago (C7) entra aquí si ya tiene spec aprobado; si no, va después y la persona de ese perfil espera | Textos nuevos en ES y EN |
| 7 | Cada versión: caché arriba, suite completa leída valor por valor, `revisor-iphone`, `revisor-entrega`, primero en la rama `beta` solo para vos | Reglas 3 y 12 |
| 8 | **Ensayo con vos** en tu iPhone con la URL final y después **5 personas** (plan beta) | Tu sí |

Sobre tu pregunta «¿podemos hacer el 5?»: sí entra (Wilmer, T7: el barbero gana diario), pero es una función nueva y va al spec antes que al código. Mi recomendación es no frenar la beta por eso: si no está lista en el paso 6, la primera tanda se hace con personas que tienen día de pago, y el barbero entra en la segunda.

---

## 5. Fuentes y cómo las evalué

Todas las oficiales son de Netlify, el proveedor: primarias para cómo funciona su producto, con interés comercial en lo de precios. **No pude abrir ninguna página** (`docs.netlify.com` y `www.netlify.com` están bloqueados por la red del contenedor). Lo que cito sale de los extractos del buscador de esas páginas. Los menús y montos pueden haber cambiado; confirmalos en tu pantalla.

| Fuente | Para qué la usé | Evaluación |
|---|---|---|
| [Branch deploys](https://docs.netlify.com/deploy/deploy-types/branch-deploys/) | Pasos, «Let me add individual branches», URL `rama--sitio` | Primaria. Extracto, no la página |
| [Netlify Blobs](https://docs.netlify.com/build/data-and-storage/netlify-blobs/) | `getStore` de todo el sitio y en todos los contextos; `getDeployStore`; consistencia; límites | Primaria. Extracto. La frase «available on all deploy contexts» salió dos veces, en dos búsquedas distintas |
| [Functions overview](https://docs.netlify.com/build/functions/overview/) | Las funciones se publican con cada deploy y son inmutables | Primaria. Extracto |
| [Environment variables overview](https://docs.netlify.com/build/environment-variables/overview/) y [Environment variables and serverless functions](https://docs.netlify.com/build/functions/environment-variables/) | Valores por contexto; alcance Functions; alcances solo en Pro | Primaria. Extracto. **No comprobado:** que la variable de solo lectura `CONTEXT` llegue a la función mientras corre (el buscador lo afirmó como deducción). Por eso propongo una variable propia |
| [How credits work](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/how-credits-work/) | Deploys de rama gratis; 15 créditos por deploy de producción; 300 en Free; pausa de todos los proyectos al acabarse | Primaria, comercial. Extracto. Depende de tu plan (no sé cuál tenés) |
| [Pricing updates April 2026](https://www.netlify.com/changelog/2026-04-14-pricing-updates-april-2026/) | Tarifas: 20 créditos por GB, 10 por GB-hora, 2 por 10,000 pedidos | Primaria, comercial, abril 2026. Extracto. Si tu plan es de los viejos, no aplica |
| [Password Protection](https://docs.netlify.com/manage/security/secure-access-to-sites/password-protection/) | Contraseña solo en planes pagos; proteger solo ramas en Enterprise | Primaria. El extracto mezcla planes viejos y de créditos: **no comprobado** para el tuyo |
| [Manage domains for branch deploys](https://docs.netlify.com/manage/domains/manage-domains/manage-domains-for-branch-deploys/) | `beta.tudominio.com` necesita Netlify DNS | Primaria. Extracto |
| Repo (`git show main:…`, `proto/l-cambiar`, docs) | Que `main` no tiene la función; el código de `sync.mjs`, la app y el service worker | Primaria; leída directo, solo lectura |

---

## Cómo llegué aquí

- **Supuse** que la beta sale del prototipo (`proto/l-cambiar`), porque ahí está todo lo de 6l. Eso es B1 y lo decidís vos. También supuse que tu cuenta de Netlify es de las nuevas con créditos. No lo sé.
- **Lo que pesé más:** que la matemática no muestre números falsos (D1, interés en «Ya pagué») y no perder datos. Por eso están en «bloquea». También pesé la simpleza: por eso recomiendo B7 a (beta sin respaldo automático a la vista) aunque ya esté construido.
- **Lo que encontré al revés de lo que decía el encargo:** que `main` tuviera la función del respaldo. No la tiene. Lo comprobé con `git ls-tree main`.
- **Dudas:**
  - Los menús de Netlify y las tarifas: no pude abrir las páginas, solo los extractos del buscador.
  - Que Netlify instale `@netlify/blobs` con `command = ""`.
  - Que la variable por contexto llegue a la función en tu plan.
  - Si W1/W2 deberían bloquear: los puse en «conviene» porque pasan solo al terminar las deudas.
  - Si C7 (barbero) debería bloquear: depende de a quién invités primero.
- **Sesgos posibles:**
  - Me inclino por menos cosas en la beta (B7 a), porque es la línea del proyecto. Puede que vos prefirás probar el respaldo con gente desde el principio.
  - Leí casi todo desde los documentos del proyecto, que escribimos nosotros mismos.
  - No medí nada en Netlify ni en un iPhone.
- **No comprobado en:** iPhone, Safari, el visor de claude.ai y Netlify real.
