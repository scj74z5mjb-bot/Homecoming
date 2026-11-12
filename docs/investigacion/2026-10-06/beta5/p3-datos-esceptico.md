# Punto 3 · No perder datos — revisión escéptica

Revisé `p3-datos.md` contra las fuentes (abiertas hoy, 6 oct 2026) y contra el código v7.56 en `.claude/worktrees/l-cambiar/app/` (solo lectura, con grep).

## Veredicto corto

El informe aguanta en lo central. Las citas de WebKit y MDN dicen lo que el informe dice. Lo que afirma del código es cierto. **No encontré cifras inventadas.** Pero tiene huecos que cambian el diseño de la opción B:

1. **No vio `app/guia.html`.** La guía de la beta ya dice «1. Instalala» como primer paso, con pasos que ya pueden estar viejos para iOS 26/27.
2. **Los navegadores dentro de otras apps son el caso más probable, y la opción B no lo cubre.** La pantalla de la bienvenida sale solo en «iPhone en Safari». Si el enlace llega por WhatsApp o Instagram y abre dentro de la app, la persona anota todo en un lugar que **no se puede instalar** y que guarda aparte.
3. **El estado nuevo (`S.bkAt`, `S.nudge`, contar visitas) tiene trampas con el respaldo.** «Se respaldan con el resto» no alcanza: lo de instalar es de cada teléfono, no tiene que viajar al otro, y lo que llega de un archivo hoy no se valida si la clave es nueva.
4. **Los textos prometen más de lo que se puede cumplir** («Así tus datos no se borran», «cuida tus datos»).
5. **Subestima su propia fuente** sobre «Safari y la app instalada guardan aparte»: hay una cita de Apple (2024), reproducida por prensa. No la pude abrir, pero es más fuerte que «solo desarrolladores».

Mi recomendación: **B sigue siendo la mejor**, con los arreglos de abajo. La prueba 1 en el iPhone de Wilmer sigue siendo lo que decide.

---

## 1. Lo que comprobé y aguanta

### Fuentes (abiertas hoy)

| Afirmación del informe | Fuente | Resultado |
|---|---|---|
| Se borra todo lo que guarda el código tras 7 días **de uso de Safari** sin interacción; lista: IndexedDB, LocalStorage, Media keys, SessionStorage, service worker y caché | WebKit blog 10218, 24 mar 2020 | **Cierto, textual.** |
| Apps de inicio «no son parte de Safari» y tienen su propio contador | Mismo | **Cierto, textual.** |
| «El dominio propio de las apps de inicio está exento del tope de 7 días» | webkit.org/tracking-prevention | **Cierto, textual** («ITP always skips that domain»). |
| Cuotas 60 % / 80 %; app de inicio con la misma cuota; borrado LRU; persistente se salva; `persist()` por heurísticas «como si se abrió desde inicio» | WebKit blog 14403, 10 ago 2023, Sihui Liu | **Cierto.** |
| MDN: 7 días de uso del navegador; Safari y Chromium aprueban `persist()` solos; modificada 5 ene 2026 | MDN | **Cierto, textual.** |
| iOS 26: todo sitio en inicio abre como app web; interruptor «Open as Web App»; antes hacía falta manifiesto o `apple-mobile-web-app-capable` | WebKit blog 17333, 15 set 2025 | **Cierto.** No dice nada de si el almacenamiento se comparte. |
| Safari 27 beta: nada sobre almacenamiento ni instalar | WebKit blog 17967, 8 jun 2026 | **Cierto.** Ver hueco 1.6: ya salió la versión final. |
| `persist` Safari 15.2, `estimate` Safari 17, `beforeinstallprompt` no en Safari ni Firefox, `display-mode` iOS 12.2, `share` con archivos Safari 14 | browser-compat-data de MDN (bajado hoy de GitHub) | **Cierto los cinco.** |
| Requisitos de Chrome para instalar: nombre, íconos 192 y 512, `start_url`, `display`, HTTPS, un toque, 30 s | web.dev install-criteria, 19 set 2024 | **Cierto.** Falta uno: `prefer_related_applications` ausente o `false` (Homecoming no lo tiene: cumple). |
| PR de GitHub sobre iOS 27: la barra compacta no tiene «···» ni compartir; se entra dejando apretada la dirección; cita MacStories Weekly #517 | github.com/henemm/kotoba_line/pull/263 | **Lo dice.** Ojo: el PR describe un iPhone en **alemán** («Teilen», «Zum Home-Bildschirm»). Una sola fuente, un proyecto pequeño. Sigue **no comprobado**. |

### Código (grep en v7.56)

| Afirmación | Dónde | Resultado |
|---|---|---|
| `persist()` al abrir sin mirar la respuesta, desde v7.37 | línea 2814 (comentario «v7.37» en 2813) | **Cierto.** |
| Un solo aviso de instalar, `sy_install`, en el bloque del respaldo | `syncBlock()` línea 2648–2649, que solo usa `shSync()` (hoja «Tu respaldo», desde Ajustes) | **Cierto.** Sale aunque el respaldo esté apagado, pero solo si abrís esa hoja. |
| Texto de hoy: «Compartir › Agregar a inicio» | `sy_install` líneas 870 (ES) y 1269 (EN) | **Cierto.** |
| Detección `matchMedia('(display-mode: standalone)').matches \|\| navigator.standalone` | línea 2648 | **Cierto.** |
| «Descargar respaldo» con `<a download>`; el calendario tiene camino aparte en iPhone, el respaldo no | `downloadFile` 1785; `downloadReminders` 2345 con `/iP(hone\|ad\|od)/` | **Cierto.** |
| Restaurar valida con `okFile` | 1787, 2612 | **Cierto.** |
| Manifiesto con `standalone`, íconos 192 y 512 y `apple-mobile-web-app-capable` | `app/manifest.webmanifest`; `index.html` líneas 7–11 | **Cierto.** |
| La app no guarda cuándo se bajó la última copia | no hay `bkAt` ni nada parecido | **Cierto.** |
| Spec 6j: «en Safari los datos se borran tras 7 días sin abrirla» | spec línea 649 | **Cierto**, y la corrección del informe («7 días de uso de Safari») es correcta. |

---

## 2. Lo que está mal o débil

**2.1 «Android (Chrome): concede `persist()` solo si…»** — Sobra el «solo». web.dev (12 may 2020) lista **preguntas que pesa** (uso, instalada o en favoritos, notificaciones), no condiciones únicas. Y tiene seis años. Cambiar a «pesa si está instalada, en favoritos, con uso o con notificaciones (web.dev 2020, puede haber cambiado)».

**2.2 «Safari y la app guardan aparte: no comprobado en fuente primaria».** Está más respaldado de lo que dice. En febrero de 2024, al anunciar lo de la Unión Europea, Apple escribió que las apps de inicio se manejan «con el modelo de seguridad y privacidad de las apps nativas, **incluido el aislamiento del almacenamiento**» (según el resumen del buscador de MacRumors, 9to5Mac y TechCrunch; no pude abrir ninguna: el contenedor las bloquea; la página de Apple que la tenía, `developer.apple.com/support/dma-and-apps-in-the-eu/`, hoy ya no trae esa frase: la abrí). Sigue sin ser una frase de Apple que yo haya leído directo, y es de iOS 17. Por eso la prueba 1 en el iPhone sigue mandando. Pero la base de B es más firme que «Netguru y Hacker News».
- Un detalle que el informe no cuenta: según los mismos resúmenes de desarrolladores, en algunas versiones el **service worker y su caché sí se compartían** y el localStorage no. Para Homecoming da igual (los datos van en localStorage), pero conviene no escribir «no comparten nada».

**2.3 Fuente 10 (web.dev installation-prompt) «contradice en parte» a la 6.** No la abrí; no lo puedo confirmar ni refutar. Es secundario.

**2.4 Fuentes 14 y 15 (Netguru, Hacker News) leídas solo por el resumen del buscador.** El informe lo admite. Bien. Pero no deberían salir en la tabla como apoyo de lo que «más pesa» en la recomendación.

**2.5 Reglas de frecuencia que se contradicen.** Arriba de las opciones dice «como mucho uno por semana»; en B dice «nunca dos días seguidos». No son lo mismo: con «nunca dos días seguidos» puede salir un aviso día por medio. Hay que elegir una. Sugiero «como mucho uno por semana», que es la más simple de explicar y de probar.

---

## 3. Lo que falta

### 3.1 `app/guia.html` ya pide instalar primero

La guía de la beta (en el caché del service worker, `sw.js` línea 3) dice: «1. Instalala. iPhone: abrí el enlace en Safari → Compartir → Agregar a inicio. Android: menú ⋮ → Instalar app.» El informe no la menciona. Tres consecuencias:
- Para la beta, **la guía ya hace parte del trabajo de B**, sin código. Si Wilmer manda la guía junto con el enlace, B puede ser más liviana.
- Los pasos de la guía tienen el mismo problema que `sy_install`: pueden estar viejos para iOS 26 («···») y iOS 27. **La propuesta tiene que incluir actualizar la guía**, o va a haber dos textos distintos para lo mismo.
- «Abrí el enlace en Safari» ya está en la guía: es justo el texto que hace falta para el caso 3.2.

### 3.2 Navegadores dentro de otras apps: el caso que más importa queda afuera

La beta se reparte por WhatsApp. B solo muestra la pantalla a «iPhone en Safari». Faltan tres cosas:
- **Si el enlace abre dentro de WhatsApp, Instagram o Facebook,** la persona puede anotar todo ahí. Ese lugar no se puede instalar, guarda aparte (WebKit 14403: las apps que usan WebView tienen otra cuota, 15 %) y se puede perder al cerrarlo. **La pantalla de la bienvenida tiene que salir también ahí**, con «Abrí este enlace en Safari» como mensaje principal, no como nota.
- **No todos se pueden detectar.** Instagram y Facebook ponen su nombre en el agente (lo esperable; no comprobado hoy). Una vista tipo «Safari dentro de la app» (`SFSafariViewController`) muestra el mismo agente que Safari y **no se puede distinguir**. No comprobado cuál usa WhatsApp hoy en iOS 26/27. Si no se puede detectar, la pantalla tiene que servir para los dos casos: «¿Ves el botón Compartir? Si no, abrí este enlace en Safari».
- **Chrome en iPhone:** el informe dice «Abrila en Safari», bien. Pero no dice qué pasa con los datos ahí: Chrome en iPhone usa WebKit; si la regla de 7 días le aplica igual, **no comprobado**. Tratarlo como Safari (pantalla en la bienvenida) es lo prudente.

### 3.3 Estado nuevo: tres trampas con el respaldo y los archivos

El informe propone `S.bkAt` y `S.nudge` y dice «se respaldan con el resto». Eso hay que separarlo:
- **El respaldo entre teléfonos (6j)** solo pasa las claves de `SH_KEYS` (línea 2573). `bkAt` y `nudge` **no deben entrar ahí**: si estás instalada en tu teléfono y tu pareja no, un «Ahora no» tuyo no tiene que esconderle el aviso a ella. El informe tiene que decirlo explícito.
- **El archivo de respaldo** guarda todo `S` (línea 2723). Restaurarlo en la app instalada trae el `nudge` y el `bkAt` de Safari. `bkAt` sirve (la copia es esa); `nudge` no hace daño (en la app instalada no sale el aviso de instalar). Pero:
- **`okFile` no valida claves nuevas** (línea 2612: revisa nombre, tema, idioma, `onboarded` y lo compartido; lo demás pasa tal cual). Una fecha rota en `bkAt` desde un archivo editado volvería el problema de v7.45/v7.50 (fechas que tumban o «NaN»). La propuesta tiene que pedir que `okFile` acote estas dos claves igual que las demás fechas.
- **«Desde la segunda visita»** necesita contar visitas. La app hoy no guarda eso (no hay `visits` ni similar). Es estado nuevo que el informe no lista. Opción más simple: usar «ya terminó la bienvenida en otra apertura» en lugar de contar.
- **Recargar en la pantalla nueva** tiene que dejarla donde estaba (CLAUDE.md: «recargar nunca saca al usuario de la bienvenida»). Y si eligió «Seguir aquí por ahora», no puede volver a salir al recargar. Falta decirlo.

### 3.4 Textos que prometen de más (honestidad)

- `ins_b` «Así tus datos no se borran» / «So your data doesn't get erased». Instalada se salva de los 7 días, pero **igual se puede borrar** si falta espacio y `persist()` no se concedió, o si borran el ícono. Propuesta: «Así es mucho más difícil que se borren tus datos.» / «That makes it much harder for your data to get erased.» Es más largo; si Wilmer prefiere corto: «Así tus datos se quedan.» tampoco es exacto. Lo dejo para él, pero el texto actual es una promesa que la app no controla.
- `ins_card_and` «cuida tus datos» / «keeps your data safe» en **Android**: Chrome en Android **no** tiene la regla de 7 días (según las mismas fuentes). Instalar ayuda a que se conceda `persist()`, nada más. «keeps your data safe» es más fuerte que eso. Sugiero quitar esa mitad: «Instalala: abre más rápido.» / «Install it: it opens faster.»
- `ins_open` «Esta pestaña ya no hace falta» se muestra cuando la persona **dice** que la agregó; la app no lo puede comprobar. Si no la agregó y cierra la pestaña, no pierde nada (no tenía datos). Aguanta, pero conviene no decir «cerrá».

### 3.5 Pasar los datos de Safari a la app instalada: ¿funciona el archivo?

B depende de «Guardá una copia aquí» → abrir la app instalada → «Tengo un archivo». Eso pide tres cosas sin comprobar en iPhone:
1. Que «Descargar respaldo» desde Safari deje el archivo en Archivos (lo esperable, no comprobado en iOS 26/27).
2. Que el `<input type="file">` de la app instalada abra Archivos y lea el `.json` (no comprobado).
3. Que una persona sin educación financiera haga eso sin ayuda. Es mucho. El informe lo dice para A, pero B lo usa igual en el paso 2.

Falta una alternativa: con el respaldo de 6j, Safari y la app instalada son **como dos teléfonos**; «Conectar otro teléfono» con el código de 10 caracteres movería los datos sin archivo. No está listo para la beta (paquetes 3–4), pero vale anotarlo como el camino de después.

Y falta la prueba de **«Restaurar» desde la bienvenida**: hoy la bienvenida tiene «Ya uso Homecoming en otro teléfono» (`ob_join`), que va al código o la clave, **no** al archivo. El informe dice «el Restaurar que ya existe, llevado a la bienvenida»: eso es una pantalla nueva o un botón nuevo en la bienvenida, con su texto ES/EN. No está en la tabla de textos.

### 3.6 Safari 27 final ya salió

Hoy es 6 de octubre de 2026. WebKit publicó «WebKit Features for Safari 27.0» el **17 de setiembre de 2026** (webkit.org/blog/18325). La leí entera: **no dice nada** de almacenamiento (fuera de `maxAge` en cookies), ITP, apps de inicio, instalar ni la barra. Confirma lo de la beta, pero el informe tenía que citar la final, no solo la beta. Tampoco dice nada del botón de compartir: lo de iOS 27 sigue apoyado solo en el PR y en MacStories (no abierto).

### 3.7 Lo que el informe no pesó del público

- **Cuántos usan iPhone en la beta:** el informe lo admite. Agrego: en Costa Rica la mayoría de teléfonos son Android (es lo que se suele decir; **no comprobado, no busqué cifra**). Si es así, el riesgo grande (iPhone en Safari) toca a una minoría, y el caso de navegadores dentro de WhatsApp toca a todos. Eso refuerza 3.2.
- **Los textos de los pasos cambian por idioma del teléfono.** El informe lo dice. Agrego que muchos iPhone en Costa Rica pueden estar en inglés o en «español (España)» vs «español (Latinoamérica)»; los nombres cambian («Añadir a pantalla de inicio» es lo esperable en España; no comprobado). Un texto que diga «buscá el cuadrito con la flecha» o el ícono del + es más robusto que el nombre exacto. Pero ojo con la regla 8: un dibujito del ícono de compartir sería «el código dibuja», no se puede; tendría que ser una captura o arte aprobado.

---

## 4. Reglas de CLAUDE.md

| Regla | ¿La rompe? |
|---|---|
| Simpleza | B suma una pantalla a la bienvenida. Está justificado si la prueba 1 confirma la separación; si no, sobra (el informe lo dice). Las cinco tarjetas posibles en Hoy (instalar iPhone, instalar Android, copia, respaldo viejo y, si se suma, navegador interno) son muchas: con «una por vez» y «una por semana» aguanta. |
| ES/EN 1:1 | La tabla tiene las 18 claves en los dos idiomas. Faltan: el botón o pantalla de «Tengo un archivo» en la bienvenida (3.5) y el texto para navegadores internos como pantalla, no como nota (3.2). |
| Sin frases armadas | `ins_s1`–`ins_s3` son frases enteras. Bien. `bk_sync_old` usa `{date}`: bien. |
| `esc()` | Ninguno de los textos lleva lo que escribe el usuario. No aplica. |
| Sin lookbehind | Las regex propuestas (`/iP(hone\|ad\|od)/`) no lo usan. Bien. |
| El código no dibuja arte | No se propone arte. Si alguien quiere el ícono de compartir en la pantalla, es arte (ver 3.7). |
| Matemática con mathcheck | No toca el motor. No aplica. |
| Regla 3 (subir caché) | Cualquier cambio de esto sube `homecoming-v7.N`; también si cambia `guia.html`, que está en `CORE` del service worker. |

---

## 5. Pruebas que agrego a la lista del informe

7. Abrir el enlace desde **WhatsApp** en el iPhone de Wilmer: ¿abre Safari, una vista dentro de WhatsApp, o pregunta? Anotar el agente que ve la app (una línea de diagnóstico en el enlace de prueba).
8. Lo mismo desde **Instagram** y **Facebook**, si la beta se va a compartir por ahí.
9. En Safari: «Descargar respaldo» → en la app instalada: elegir ese archivo. ¿Se ve en Archivos? ¿Lo lee?
10. Con el iPhone en inglés: ¿cómo se llaman los botones? (Para el texto EN.)
11. Prueba que pueda fallar (regla 12): con un archivo de respaldo que traiga `bkAt: "no es fecha"`, la app no muestra «NaN» ni se cae. Hoy pasaría tal cual, porque la clave no existe; tiene que fallar antes del arreglo de `okFile`.

---

## Fuentes que abrí para esta revisión

| Fuente | Quién | Fecha | Primaria | Evaluación |
|---|---|---|---|---|
| https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/ | WebKit (Apple) | 24 mar 2020 | Sí | Citas del informe correctas. |
| https://webkit.org/tracking-prevention/ | WebKit | sin fecha | Sí | Cita de la exención correcta. |
| https://webkit.org/blog/14403/updates-to-storage-policy/ | WebKit, Sihui Liu | 10 ago 2023 | Sí | Correcta. Da también el 15 % de las apps con WebView (útil para 3.2). |
| https://webkit.org/blog/17333/webkit-features-in-safari-26-0/ | WebKit | 15 set 2025 | Sí | Correcta; no habla de almacenamiento. |
| https://webkit.org/blog/17967/news-from-wwdc26-webkit-in-safari-27-beta/ | WebKit | 8 jun 2026 | Sí | Correcta. |
| https://webkit.org/blog/18325/webkit-features-for-safari-27-0/ | WebKit | 17 set 2026 | Sí | **No citada por el informe.** Leída entera: nada sobre el tema. |
| https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria | MDN | mod. 5 ene 2026 | Secundaria seria | Correcta. |
| https://github.com/mdn/browser-compat-data (Navigator, StorageManager, Window, css/at-rules/media) | MDN, voluntarios | bajada 6 oct 2026 | Datos | Las cinco versiones del informe coinciden. |
| https://web.dev/articles/install-criteria | Google | 19 set 2024 | Primaria para Chrome | Correcta; falta `prefer_related_applications`. |
| https://web.dev/articles/persistent-storage | Google | 12 may 2020 | Primaria para Chrome, vieja | Son heurísticas, no un «solo si». |
| https://github.com/henemm/kotoba_line/pull/263 | Proyecto pequeño en GitHub | 20 set 2026 | No | Dice lo que el informe dice; iPhone en alemán; una sola fuente. |
| https://developer.apple.com/support/dma-and-apps-in-the-eu/ | Apple | vigente | Sí | Hoy **no** trae la frase del aislamiento (la página cambió). |
| MacRumors, 9to5Mac, TechCrunch (15 feb 2024) sobre la frase de Apple «isolation of storage» | Prensa de tecnología | feb 2024 | No (citan a Apple) | **No abiertas** (bloqueadas en el contenedor); solo el resumen del buscador. |
| infrequently.org, blog.tomayac.com, bugs.webkit.org 181849 | Desarrolladores (uno de Google), registro de errores de WebKit | 2018–2024 | El de WebKit sí | **No abiertas** (bloqueadas). |

No comprobado: todo lo del iPhone real, el agente de WhatsApp, Chrome en iPhone y la regla de 7 días, los nombres de los botones en español e inglés, y qué tan común es Android en Costa Rica.

---

## Cómo llegué aquí

- **Supuse** que lo más útil era abrir cada fuente que sostiene la recomendación y hacer grep de cada línea de código citada. Todo lo verificable aguantó; por eso el peso de esta revisión está en lo que falta, no en lo que está mal.
- **Pesé más** el caso de WhatsApp porque la beta se reparte por ahí y la opción B lo deja como nota. Es mi juicio; no tengo datos de cuántos abren el enlace dentro de la app.
- **Dudas:** la frase de Apple sobre el aislamiento la vi solo en resúmenes del buscador; no sé si `SFSafariViewController` es lo que usa WhatsApp hoy; no sé cuántos testers usan iPhone.
- **Sesgos posibles:** como escéptico tiendo a sumar casos; eso empuja a más pantallas y choca con la simpleza. Por eso propongo que la guía de la beta (sin código) cargue parte del trabajo y que la pantalla de la bienvenida sea una sola para Safari y navegadores internos.
- **Skills:** no usé ninguno; es un archivo de trabajo en Markdown para otro paso del flujo, y los de artefactos o documentos no aplicaban.
