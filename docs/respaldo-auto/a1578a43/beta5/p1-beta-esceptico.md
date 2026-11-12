# Punto 1 · Revisión escéptica de `p1-beta.md`

Fecha: 2026-10-06. Solo lectura: no toqué git, ramas, worktrees ni archivos del repo. Para Netlify hice pedidos GET de solo lectura a las URLs públicas (nada se escribió en la bóveda).

## En corto, Wilmer

1. **La afirmación más fuerte del informe es falsa.** Dice «el servidor del respaldo nunca ha corrido en Netlify». **Sí corre.** El PR #1 tiene vistas previas (Deploy Previews) activadas: `https://deploy-preview-1--nacatamal.netlify.app` publica la rama de trabajo (v7.51), con `netlify/functions/sync.mjs`. Lo probé: `/api/sync/x` responde `{"error":"ruta"}` (es la respuesta de nuestra función, no la de Netlify) y una lectura de una bóveda al azar responde `404 {"error":"no"}`, o sea que **Netlify Blobs ya funciona ahí**. El bot de Netlify comentó en el PR desde el 27 set; la última actualización es de hoy.
2. **Por eso el riesgo de la bóveda compartida ya existe hoy**, no «el día que `main` la tenga». La vista previa escribe en el almacén `boveda` de todo el sitio, el mismo nombre que usaría producción. Si alguien (vos, una persona de prueba, yo en una prueba) activó el respaldo en esa URL, ese paquete ya está en `boveda`. No lo puedo saber desde aquí.
3. **La propuesta de la variable deja un hueco.** `process.env.HC_BOVEDA || 'boveda'` con valor solo para *Branch deploys* y *Production* hace que las **vistas previas** y el desarrollo local caigan en `boveda`, que es la de producción. Lo seguro es lo contrario: que sin variable caiga en una bóveda de prueba, o dar valor también a *Deploy Previews*.
4. **Ya sabemos el nombre del sitio: `nacatamal`.** La URL de la beta sería `https://beta--nacatamal.netlify.app`. Producción (`https://nacatamal.netlify.app`) hoy sirve v7.16 y no tiene la función (`/api/sync/...` da el 404 de Netlify). No hace falta pedirte el nombre.
5. **Un «no comprobado» del informe ya está comprobado:** Netlify sí empaqueta `@netlify/blobs` con `command = ""` (la función de la vista previa lee Blobs). Comprobado para la vista previa de v7.51, no para una rama `beta` que todavía no existe.
6. **B5 tiene una parte falsa:** «la guía habla de "Ahorro"». En v7.56 (`proto/l-cambiar`) la guía ya dice «Tu plata». Lo de «Ahorro» está en la guía de `main` (v7.16). Lo demás de B5 es cierto (ver abajo).
7. El resto del informe aguanta: el almacén de todo el sitio está confirmado en fuente primaria, la cuenta del tráfico da parecido y el Free cubre de sobra a 5–8 personas **si** ese es tu plan.

---

## 1. Afirmaciones refutadas

| # | El informe dice | Lo que encontré | Cómo lo comprobé |
|---|---|---|---|
| R1 | «El servidor del respaldo nunca ha corrido en Netlify. La primera vez va a ser en la rama `beta`» (§0.1) | Falso. Corre en la vista previa del PR #1 desde que la rama de trabajo tiene la función (v7.37) | `gh api repos/scj74z5mjb-bot/Homecoming/issues/1/comments`: comentario de `netlify[bot]` «Deploy Preview for *nacatamal* ready!», commit `aab5d79` (que sí trae `netlify/functions/sync.mjs` y `package.json`). Estado `netlify/nacatamal/deploy-preview success`. `curl …deploy-preview-1--nacatamal.netlify.app/api/sync/x` → `404 {"error":"ruta"}` |
| R2 | «Hoy no choca (producción no tiene la función)» (§0.3, §2.3) | La bóveda ya se usa fuera de producción: la vista previa abre `getStore('boveda')`, de todo el sitio | Lectura GET con id y clave al azar en la vista previa → `404 {"error":"no"}`: pasó por `tienda.get`, o sea Blobs responde. Fuente primaria del almacén por sitio abajo (F1) |
| R3 | **No comprobado:** «que Netlify instale `@netlify/blobs` con `command = ""`» (§2.1) | Comprobado para la vista previa: la función importa `@netlify/blobs` y responde sin error 500 | Mismo GET de R2 |
| R4 | Deploy Previews: «No daña, pero es otra URL pública con código viejo» (§1 paso 5) | Sí daña, o puede: es otra URL pública **con la función del respaldo escribiendo en `boveda`**, y con su propio localStorage. Además, con la variable propuesta (paso 6) seguiría cayendo en `boveda` | R1, R2 y el código de §2.3 |
| R5 | «La guía habla de "Ahorro"» (B5) | Falso para v7.56: `app/guia.html` dice «Tu plata: lo que te queda del mes…». Cierto solo en `main` (v7.16) | `grep -io ahorro` en la guía de `l-cambiar`: solo «tu ahorro de emergencia»; `git show main:app/guia.html` sí dice «**Ahorro:**» |
| R6 | Línea 2571, `API=(window.HC_API\|\|location.origin)+'/api/sync'`; `persist()` en la línea 2813 | Las líneas reales son **2572** y **2814** (la nota «sin contar la línea del arte» no tiene sentido: la línea 489 cuenta). La cita está recortada: el código real es `window.HC_API\|\|(/^https?:$/.test(location.protocol)?location.origin:'')` | `grep -n` en `l-cambiar/app/index.html` |
| R7 | «Lo que necesito de vos: el nombre del sitio» | Ya se sabe: `nacatamal` (comentario del bot y estado del commit) | R1 |

## 2. Lo que comprobé y sí es cierto

- `main` no tiene `netlify/`, `servidor/` ni `package.json`; solo `netlify.toml` y `app/` con caché `homecoming-v7.16` (`git ls-tree`, `git show main:app/sw.js`). La URL de producción sirve v7.16 y `/api/sync/...` da 404 de Netlify.
- `sync.mjs` usa `getStore({ name: 'boveda', consistency: 'strong' })` y `path: '/api/sync/*'`.
- `app/sw.js` línea 10 no toca nada que empiece con `/api/`.
- `servidor/boveda.mjs` no tiene ningún límite de pedidos (ni la palabra «rate»).
- `navigator.storage.persist()` se pide (línea 2814).
- `loadDemo()` reemplaza `S` entero y no mira si el respaldo está encendido: coherente con la falla de la síntesis §0 (no la reproduje contra un servidor).
- Encuesta: dice «alpha 6.15» (línea 93), pregunta «¿Pagarías US$2.99 al mes?» (línea 76) y arriba dice «las respuestas se mandan solas» (línea 37). Ojo: la línea 85 de la misma página dice lo contrario («vos las revisás y las mandás»). La página se contradice; el informe tiene razón, pero el texto exacto a cambiar es solo la línea 37.
- Guía: «nadie más los ve» (línea 4). Es falso con el respaldo de pareja encendido (la pareja ve el plan).
- `app/presupuesto.html` está en `app/` y se publicaría (41 KB).
- «Las 10 personas vieron el pago contado dos veces»: lo dice `docs/ESTADO.md` línea 15. Son personas simuladas por el mismo modelo que construyó (ESTADO línea 212); el informe no lo aclara.
- PR #1 «nunca se fusiona»: `docs/BITACORA.md` línea 741.
- 6e9 F4 «con todo bien configurado, nada a medias»: spec línea 571. Síntesis §4.8 (abogado y datos en un tercero): línea 245.
- La clave de localStorage es la misma en `main` y en v7.56 (`homecoming.v7.proto`). No probé que un archivo de respaldo de v7.16 pase la validación de v7.56 (`okFile`): **no comprobado**, y es justo lo que el informe propone para mudar a alguien de producción a beta.

## 3. Cuentas rehechas

- **Peso real transferido.** Medí la vista previa (v7.51) con `curl`: Netlify comprime con brotli; `index.html` baja **3.658.849 bytes** (3,49 MiB). Con gzip, 3.769.308 bytes. El v7.56 local con `gzip -6` da 3.813.523 bytes (3,64 MiB); el «3,57 MiB» de C9 es la medida vieja de v7.41.
- **1 GB → «unas 270 primeras aperturas».** 1.000.000.000 ÷ 3.658.849 ≈ **273**. Cuadra.
- **Lo que el informe no cuenta:** cada versión nueva la baja otra vez cada teléfono instalado (el service worker baja la app una vez por versión). Con 8 personas y unas 7 versiones (v7.56 a v7.61 más arreglos): 8 × 7 × 3,66 MB ≈ **0,21 GB ≈ 4 créditos** a 20 por GB. Más el álbum (`app/stk/`, 674 KB) si lo abren. La conclusión del informe («sobra») se mantiene, **si** el plan es Free con créditos.
- **Lo que falta en créditos:** cada deploy de producción cuesta 15 créditos (fuente F3, secundaria): 300 ÷ 15 = **20 deploys de producción al mes** con tráfico cero. La beta no gasta por deploy, pero cuando la beta pase a `main` cada versión sí. Y si se acaban los créditos se pausa **todo**, también `nacatamal.netlify.app`.

## 4. Lo que falta en el informe

1. **Apagar o aislar la vista previa del PR #1 antes que nada.** Hoy es una URL pública (`deploy-preview-1--nacatamal.netlify.app`) con v7.51, el respaldo a la vista y la bóveda de producción. Opciones: Deploy Previews en *None*, o la variable con valor para *Deploy Previews*. Que vos mirés en Netlify (Blobs del proyecto) si ya hay paquetes en `boveda`.
2. **El valor por defecto de la variable tiene que ser el seguro.** Ejemplo: `process.env.HC_BOVEDA || 'boveda-prueba'`, y `boveda` escrito solo en *Production*. Sin cambio visible.
3. **«Aceptar» que los deploys viejos de `beta` escriban en la misma bóveda** es razonable para la beta, pero el informe no dice que la vista previa ya hace lo mismo con la de producción.
4. **Mudar gente de `main` a `beta`:** el informe dice «Guardar respaldo» y «Restaurar». No comprobó que un archivo de v7.16 entre en v7.56 sin que la validación de v7.45–v7.46 lo rechace. Hay que probarlo antes de escribirlo en la guía. Si nadie usa `main` hoy, decilo y esto sobra.
5. **Que la URL de beta no salga en buscadores.** La vista previa manda `x-robots-tag: noindex`. Que un deploy de rama haga lo mismo: **no comprobado**.
6. **B7 a no es «una cosa menos» sin costo.** Esconder el respaldo automático es código y textos nuevos (también «Ya uso Homecoming en otro teléfono» en la bienvenida). Cada texto que se esconda o cambie va en el spec y en ES y EN. El informe lo dice a medias («pasa por el spec»), pero no cuenta los lugares.
7. **Presupuesto (C13) y caché:** `presupuesto.html` no está en `CORE` de `sw.js`. Si queda en la beta, sin internet solo abre si ya se abrió antes. Es otra razón para sacarlo.
8. **Las «10 personas»** de B2 son simuladas. No cambia la prioridad (el doble conteo es un número falso, bloquea igual), pero hay que decirlo con esas palabras.
9. **Reglas de CLAUDE.md:** ninguna opción propone lookbehind, arte dibujado ni cambios al motor. La única que toca la matemática visible es B3 («Ya pagué» con interés): tiene que pasar por `mathcheck.py` y el informe no lo dice.

## 5. Fuentes y cómo las evalué

| Fuente | Qué comprobé | Evaluación |
|---|---|---|
| F1 · README de `@netlify/blobs` 11.1.1, `https://unpkg.com/@netlify/blobs@11.1.1/README.md` | «By default, stores exist at the site level, which means that data can be read and written across different deploys and deploy contexts»; `getDeployStore` es por deploy | Primaria (lo publica Netlify con el paquete que usamos, la misma versión). Leída entera. Confirma §2.2 del informe |
| F2 · `docs.netlify.com` (todas las páginas que cita el informe) | Nada: la red del contenedor la bloquea, igual que al autor | No pude abrirla. Lo de menús, alcances de variables y contraseñas sigue **no comprobado** |
| F3 · Búsqueda web sobre créditos: extractos de [How credits work](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/how-credits-work/), [netli.fyi](https://netli.fyi/blog/netlify-free-plan-limits-2026), [toolchase.com](https://toolchase.com/blog/netlify-pricing-guide/) | 15 créditos por deploy de producción; 300 en Free; ramas gratis; pausa al acabarse; «300 créditos ≈ 15 GB» (cuadra con 20 por GB) | Extractos de buscador. Netlify es primaria pero comercial; los blogs son secundarios, sin autor claro, 2026. No los abrí enteros |
| F4 · GitHub, PR #1 (`gh api`, solo lectura) | Bot de Netlify, sitio `nacatamal`, vistas previas activas, commit `aab5d79` | Primaria, hoy |
| F5 · `curl` a `deploy-preview-1--nacatamal.netlify.app` y `nacatamal.netlify.app` (solo GET) | Función viva, Blobs lee, brotli, noindex, producción v7.16 sin función | Primaria, medida hoy. No escribí nada. No es la rama `beta` |
| F6 · Repo (`l-cambiar` y `main`, solo lectura) | Líneas, textos de guía y encuesta, `sync.mjs`, `boveda.mjs`, `sw.js` | Primaria |

## Cómo llegué aquí

- **Supuse** que el autor no miró GitHub ni las URLs públicas, porque todo su §2 se apoya en `main` y en la documentación. Ahí estaba lo que lo refuta.
- **Pesé más** lo que puede tocar respaldos de gente real (la bóveda compartida y la vista previa viva) que los números de línea.
- **Dudas:** no sé si alguien activó el respaldo en la vista previa; no sé tu plan de Netlify; no probé un archivo de v7.16 en v7.56; no pude abrir `docs.netlify.com`.
- **Sesgo posible:** como escéptico busqué errores; lo que el informe hace bien (criterio de qué bloquea, orden de versiones) casi no lo comento.
- **No comprobado en:** iPhone, Safari, el visor de claude.ai, ni una rama `beta` real en Netlify.
