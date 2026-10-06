# C1 · El blog de finerd contra C1 y A1

Leído el 6 oct 2026, 04:20–04:30 UTC según el reloj del contenedor (fecha: 6 oct UTC, reloj del contenedor; noche del 5 en Costa Rica); ver «Cómo llegué aquí». Revisa `C1-idiomas-apps.md` y `A1-finerd-hechos.md` contra blog.finerd.ai. No cambia esos informes: las correcciones van al final, con el texto exacto.

Marcas: [V] fuente primaria leída o imagen vista · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado. Ojo: el blog es de la empresa. Todo lo que dice es marketing; [V] quiere decir «lo publicaron así», no «es cierto».

## En corto

- **El blog abre**, pero es chico y casi no habla de la app. Está hecho en Wix. Tiene 39 entradas, todas del 15 al 17 set 2026, y ninguna después. Se ven 6: 4 en inglés y 2 en ucraniano. Las otras 33 están en 22 idiomas y dan 404, aunque 16 salen en el feed y la lista de entradas las marca «published». [V]
- **No toca lo que A1 y C1 dejaron en [NV].** No dice nada de cómo tradujeron la app, ni de Atajos, Apple Wallet, Apple Pay, notificaciones del banco, iOS 27, OpenAI, servidores, privacidad, precios ni Pro. Ninguna marca de automatizaciones, privacidad o precio cambia. [V] (lo busqué entrada por entrada; no está)
- **La página «What's New» existe, pero no carga.** Su contenido viene de servidores de Wix que dan 403. Ahí podría estar el historial de versiones. [NV]
- **Lo único sobre idiomas es indirecto, y es del blog, no de la app.** Una sola entrada (un «prompt» para calcular la jubilación) salió en 24 idiomas: 23 de las 24 lenguas oficiales de la UE (falta el maltés) más ucraniano. Hubo dos tandas. En la segunda salieron 20 versiones en 37 minutos, en grupos de 4 o 5 con 41–42 segundos entre una y otra. Una se llama `test-hr-structure`. Hay errores de letra: en letón, una «ľ» que es del eslovaco; en finés, «tiettää», que no existe; en rumano, ningún diacrítico. [V] Eso calza con traducción automática publicada con un script y sin revisión. [I] Para la app sigue [NV].
- **No solo tradujeron: adaptaron por país.** Cada versión cambia las fuentes oficiales de pensiones: seg-social.es, inps.it, svb.nl, pensionsmyndigheten.se, vsaa.gov.lv y otras. El español del blog es de España. [V]
- **MCP en uso, con escritura.** Según una entrada del 17 set, cada lunes un asistente externo programado lee movimientos, presupuestos, reportes y pagos recurrentes, y después escribe el presupuesto del mes siguiente. [V] (marketing) Eso confirma A1 §10. También es una salida de datos que A1 §6 no lista. [I]
- **El blog nació en ucraniano.** La primera entrada es ucraniana y salió 45 minutos antes que la inglesa; la descripción del feed y el pie de página también están en ucraniano. [V] Eso refuerza el «equipo ucraniano [I fuerte]» de A1, pero no lo prueba.
- **Casi nadie lo lee:** 50 vistas en total, según el contador público de Wix. [V]
- **Correcciones:** 9 a C1 y 8 a A1. Casi todas dicen lo mismo: «blog bloqueado» ya no es cierto, el blog no responde lo de la app, y lo que sí muestra es apoyo [I], no prueba.
- **Para Homecoming** [I]: confirma lo que C1 ya dice. Con un script se sacan 20 idiomas en una tarde, pero sin un hablante nativo los errores quedan a la vista.

## Qué leí

| Página | Qué es | Resultado |
|---|---|---|
| `https://blog.finerd.ai/` y `/blog` | índice (inglés) | 200; 4 entradas [V] |
| `/uk` y `/uk/blog` | índice en ucraniano | 200; 2 entradas [V] |
| `/post/every-monday-my-budget-reports-to-me` | entrada, 17 set 2026 | 200; leída entera [V] |
| `/post/how-i-plan-to-die-with-more-than-zero` | entrada, 17 set 2026 | 200; leída entera [V] |
| `/post/5-questions-to-ask-ai-about-your-money` | entrada, 16 set 2026 | 200; leída entera [V] |
| `/post/ready-to-use-retirement-prompt` | entrada, 15 set 2026 | 200; leída entera [V] |
| las 2 entradas de `/uk/post/…` | ucraniano, 15 y 16 set | 200; leídas y buscadas palabra por palabra (Apple, Wallet, finerd, MCP, modelos) [V] |
| `/whats-new` y `/uk/whats-new` | «What's New» | 200, pero vacía: solo título y pie. Con Chromium tampoco carga (ver «Hosts bloqueados») |
| `/blog-feed.xml` | feed RSS (últimas 20; armado el 5 oct 06:18 UTC) | 200 [V] |
| `/sitemap.xml`, `blog-posts-sitemap.xml`, `uk_uk-*.xml` | mapas del sitio | 200; solo listan las 6 visibles [V] |
| `/_api/communities-blog-node-api/_api/posts` | la lista de entradas que pide la misma página, con el pase de visitante de `/_api/v1/access-tokens` (mismo host, sin cuenta) | 200; 39 entradas con idioma, fechas, resumen corto y vistas [V]. No bajé el texto completo de las ocultas |
| las 33 URL de traducciones (16 del feed y 17 armadas con el «slug» de la lista) | entradas en otros idiomas | 404 las 33 [V] |

`/rss.xml` y `/atom.xml` dan 400, y `/feed`, `/rss` y `/feed.xml` dan 404: no existen. No son bloqueos.

## Tabla afirmación por afirmación

Fechas de entrada: primera publicación, en UTC. «Nada» quiere decir que lo busqué en las 6 entradas visibles y en los resúmenes de las 39, y no está.

| # | Lo que decía el informe | Marca vieja | Lo que dice el blog (cita corta, URL, fecha) | Marca nueva |
|---|---|---|---|---|
| C1-1 | «Cómo lo hicieron: no hay rastro público. Su blog está bloqueado y el buscador no indexa nada» | [NV] | Nada sobre la app ni sobre traducirla. El blog abre (200). blog.finerd.ai, 15–17 set 2026 | Método: [NV]. «Blog bloqueado»: ya no [V] |
| C1-2 | Pista débil: los agentes de Xcode 27 | [I] | No menciona Xcode, Apple, String Catalogs ni iOS | [I], igual de débil |
| C1-3 | Herramienta, proveedor y revisión humana de la traducción | [NV] | No lo dice. Indirecto: sus propias traducciones salen en tandas con 41–42 s entre una y otra, y con errores de letra. `blog-feed.xml` y lista de entradas, 16 set 2026 | App: [NV]. Blog: lo que se ve, [V]; «máquina sin revisión», [I] |
| C1-4 | «9 idiomas antes y 20 de golpe… con un modelo, horas» | [I] | El blog hizo algo parecido: 33 versiones en 22 idiomas en ~20 h (15 set 20:36 → 16 set 16:45) | [I], con más apoyo; no prueba nada de la app |
| C1-5 | «El sitio solo tiene EN y UA» | [V] | La configuración de Wix del blog trae solo «English» y «Ukrainian». Las 33 en otros idiomas dan 404. HTML de `/whats-new`, 6 oct | [V]; vale también para el blog |
| C1-6 | Sin árabe ni hebreo: evitan derecha a izquierda | [V] lista · [I] motivo | El blog tampoco: 24 idiomas, todos de izquierda a derecha | [V] blog · [I] motivo, igual |
| C1-7 | Sin ruso aunque traen ucraniano; «lo del ruso no es por diseño» | [I] | El blog tampoco tiene ruso, pero sí ucraniano y búlgaro, que usan la misma letra | [I], con más apoyo |
| C1-8 | Un solo español («Spanish»), sin variante latinoamericana | [V] (app) | Las dos entradas en español son para España: citan «seg-social.es» y «agenciatributaria.es», y tutean. Feed y lista, 16 set 2026 | App: [V], igual. Blog: español de España, [V]. Que la app apunte a España: [NV] |
| C1-9 | La app sigue el idioma del iPhone | [I] | Nada | [I] |
| A1-1 | Equipo ucraniano | [I fuerte] | La primera entrada salió en ucraniano (15 set 19:43), 45 min antes que la inglesa. «5 запитань…» también salió antes que su versión en inglés (16 set 19:50 contra 19:54). Pie de página: «Аналітика та стратегія для вашого фінансового успіху»; la descripción del feed también está en ucraniano | [I fuerte], con más apoyo. El idioma no prueba la nacionalidad |
| A1-2 | Fundador: Radomir Novkovich | [R] | Todas firmadas «media04943», un usuario genérico de Wix | [R], igual |
| A1-3 | MCP de solo lectura o de lectura y escritura | [V] (página mcp) | «It updates next month's budget, applies the decisions I approved». `/post/every-monday-my-budget-reports-to-me`, 17 set 2026 | [V]; confirmado en uso (lo cuenta la empresa) |
| A1-4 | Detecta suscripciones («Catch unwanted subscriptions») | [V] (pricing) | «the recurring payments finerd has already detected»; ejemplo: un gimnasio que subió US$19 al mes. Misma entrada, 17 set | [V] (marketing) |
| A1-5 | Lo de preguntarle a asistentes externos es parte de Pro | [V] (pricing) | El blog usa MCP, pero no dice que sea Pro ni habla de precio | [V], igual (sale de pricing, no del blog) |
| A1-6 | Atajo: hasta iOS 26 el pago iba por correo; desde iOS 27, directo | [V] texto · [I] mecanismo | Nada sobre Atajos, Apple Wallet, Apple Pay ni iOS 27 | Igual |
| A1-7 | Mecanismo: disparador «Transacción» de Wallet más un correo a una dirección privada | [I] | Nada | [I] |
| A1-8 | El disparador de notificaciones del banco es nuevo de iOS 27 | [NV] | Nada | [NV] |
| A1-9 | En Android leen la notificación de Google Wallet | [I] · [NV] | Nada | Igual |
| A1-10 | El atajo lee bien a los bancos ticos | [NV] | Nada; el blog no nombra ningún banco | [NV] |
| A1-11 | Procesa en Azure; manda texto a OpenAI y Langfuse; sin cifrado de punta a punta | [V] (data-and-ai, security) | Nada sobre servidores, OpenAI ni privacidad. Sí muestra otra salida: un asistente externo lee los datos cada lunes por MCP. `/post/every-monday-…`, 17 set | [V], igual. La salida por MCP es nueva: [V] blog · [I] lo que implica |
| A1-12 | USD 14,99 al mes, 34 días gratis, solo mensual | [V] | Nada de precios | [V], igual |
| A1-13 | Contradicción: Play dice «Budgets don't work», pero pricing ofrece presupuestos | [V] | «A classic budget in an app or a spreadsheet is a gym membership», y la misma entrada termina con el asistente escribiendo el presupuesto. 17 set | [V]; la contradicción sigue: critican el presupuesto clásico y venden uno automático |
| A1-14 | La web apunta al mercado de EE. UU. | [I] | En inglés: 401(k), ssa.gov, r/Fire, «I have $2M». En las traducciones: pensiones de países de la UE. `/post/ready-to-use-retirement-prompt` (15 set), `/post/how-i-plan-…` (17 set) | Inglés para EE. UU.: [V]. Traducciones para la UE: [V]. «Solo EE. UU.» se queda corto |
| A1-15 | «Organic is the only marketing we plan to run» | [V] (careers) | El blog es ese marketing: 39 entradas en tres días, nada desde el 17 set, 50 vistas en total | [V] |
| A1-16 | «Cómo traducen 20 idiomas de un golpe: no lo dicen»; «probablemente IA» | [NV] · [I] | No lo dicen. Patrón del blog: ver C1-3 | [NV] · [I], con más apoyo |
| A1-17 | Fecha del primer lanzamiento: no exacta | [NV] | El blog empieza el 15 set 2026; no habla del lanzamiento | [NV] |
| A1-18 | Inversión de FRACTAL; desarrollo desde inicios de 2025 | [R] | Nada | [R] |
| A1-19 | `blog.finerd.ai` y `app.finerd.ai` bloqueados | — | El blog abre (200). `app.finerd.ai` sigue en 403 (6 oct) | Blog: abierto. App: bloqueada |

## Lo que faltó (lo nuevo que el blog cuenta y los informes no tienen)

1. **Qué es el blog.** Está en Wix y empezó el 15 set 2026. Tiene 39 entradas: 4 en inglés, 2 en ucraniano y 33 en otros 22 idiomas. Las 33 salen en la lista de entradas como «published» (16 también en el feed), pero las 33 dan 404. El sitio solo tiene activados inglés y ucraniano. [V] Lo más probable es que Wix oculte las entradas en idiomas que el sitio no tiene activados. [I] La polaca no trae resumen, y la croata se llama `test-hr-structure`. [V] Parece una prueba que quedó publicada. [I]
2. **Cómo salieron las 33 traducciones.** Todas son la misma entrada: el prompt de jubilación. [V]
   - Primera tanda: 13 versiones entre el 15 set 20:36 y el 16 set 03:36 UTC, separadas por minutos u horas (alemán, neerlandés, francés, irlandés, lituano, otra vez francés y alemán, español, neerlandés, italiano, sueco, portugués, danés). [V]
   - Segunda tanda: 20 versiones el 16 set entre las 16:08 y las 16:45 UTC. Salieron en grupos con 41–42 s exactos entre una y otra: checo → eslovaco → húngaro → búlgaro; alemán → neerlandés → sueco → danés → finés; francés → español → italiano → portugués; esloveno → griego → letón → estonio. [V] Un ritmo tan parejo es de script, no de una persona. [I]
   - Hay idiomas repetidos: francés, alemán y neerlandés tres veces; español, italiano, portugués, sueco y danés dos veces. [V]
   - Errores [V]: en letón, «skaitľiem» lleva «ľ» (U+013E), una letra del eslovaco; el letón usa «ļ». En finés, «tiettää» no es una palabra (lo correcto sería «tiettyä»). El rumano sale sin un solo diacrítico. Son errores típicos de máquina sin revisión. [I] No hablo esos idiomas: lo de la letra «ľ» es objetivo; lo del finés, no lo comprobé con un hablante.
   - Para el español no hay error a la vista en los dos resúmenes. [V]
3. **Adaptan por país, no solo traducen.** Los resúmenes que alcanzan a mostrar las fuentes citan las del país: España (seg-social.es, agenciatributaria.es), Italia (inps.it), Países Bajos (svb.nl), Suecia (pensionsmyndigheten.se), Portugal (seg-social.pt), Letonia (vsaa.gov.lv, vid.gov.lv), Estonia (sotsiaalkindlustusamet.ee), Croacia (mirovinsko.hr), Dinamarca («Udbetaling Danmark») y Ucrania (pfu.gov.ua, tax.gov.ua, nszu.gov.ua). [V] Los títulos en lituano e irlandés dicen que el prompt está adaptado a Lituania y a Irlanda (traducción mía). [V] Es lo mismo que C1 cuenta de Nubank: localizar es más que traducir. [I]
4. **Los idiomas del blog no son los de la app.** [V]
   - En los dos: 18 (inglés, ucraniano, croata, checo, danés, neerlandés, finés, francés, alemán, griego, húngaro, italiano, polaco, portugués, rumano, eslovaco, español y sueco).
   - Solo en el blog: búlgaro, estonio, irlandés, letón, lituano y esloveno.
   - Solo en la app: catalán, indonesio, japonés, coreano, malayo, noruego, chino simplificado, chino tradicional, tailandés, turco y vietnamita.
   - El blog apunta a la UE; la app, además, a Asia y Turquía. [I] Las traducciones del blog salieron dos semanas y media antes que los 20 idiomas de la app (3 oct). Puede que hayan probado la traducción en masa primero en el blog, pero no hay nada que lo diga. [I] débil.
5. **El tema del blog es la IA externa.** De las 4 entradas en inglés, 3 son sobre preguntarle a un asistente externo por la plata usando los datos de finerd. La cuarta es el prompt de jubilación. [V] La entrada del 17 set enseña a programar una tarea semanal que lee los datos vivos, pronostica el mes, publica un reporte en una dirección fija, manda un resumen de menos de 120 palabras y vuelve a escribir el presupuesto. Dice: «I don't open the app to do this anymore». [V] La plantilla está en una carpeta de Google Drive; drive.google.com da 403 y no la abrí. Para A1 §6 [I]: con MCP, los movimientos y presupuestos también llegan a los servidores del asistente que el usuario conecte, cada semana y sin abrir la app. data-and-ai no lo cuenta como salida.
6. **El público.** Hablan de FIRE (retirarse joven), de «I have $2M», de 401(k), de un viaje a Dublín y de golf. [V] Es el «control freak» con plata que A1 ya describe; el opuesto del público de Homecoming. [I]
7. **Sus propios cálculos los hace un asistente, no la app.** El prompt de jubilación dice que lo probaron en dos asistentes de IA de pago y que compararon el resultado con ProjectionLab. [V] Para jubilarse, la cuenta no sale de finerd: sale del asistente con los datos de finerd. [I]
8. **«What's New».** Existe en inglés y en ucraniano, pero no se pudo leer (ver «Hosts bloqueados»). [V] que existe · [NV] lo que dice. Si es el historial de versiones, ahí podría estar lo de Atajos, Wallet e idiomas. [I] Para leerla habría que abrir `static.parastorage.com`, `siteassets.parastorage.com` y `static.wixstatic.com`. Lo decide Wilmer; las notas de versión del App Store ya cubren casi todo eso.
9. **Nota para el cierre** (no es corrección a C1 ni a A1). `LEEME.md` dice que «A2, A3 y C1 se verificaron contra… el blog de finerd», y `SINTESIS.md` lo da «en curso». El blog no trae el tema de C1 (cómo tradujeron la app) ni las automatizaciones de A1. Lo justo es decir «se revisó el blog y no lo responde».

## Correcciones concretas

Revisé con un script que cada «Texto exacto» aparezca una sola vez en su archivo. No cambié los informes.

### C1-idiomas-apps.md

1. Texto exacto:
```text
- **Cómo lo hicieron: no hay rastro público.** Su blog está bloqueado y el buscador no indexa nada. [NV]
```
Texto nuevo:
```text
- **Cómo lo hicieron: no hay rastro público.** Su blog (blog.finerd.ai, leído el 6 oct) no habla de la app ni de cómo la tradujeron. [NV] Lo que sí muestra es cómo tratan su propio contenido: una entrada salió en 24 idiomas entre el 15 y el 16 set, 20 de ellas en 37 minutos, en tandas con 41–42 s entre una y otra, y con errores de letra. [V] Calza con traducción automática publicada con un script y sin revisar, pero es el blog, no la app. [I] Detalle en `C1-blog-finerd-verificado.md`.
```

2. Texto exacto:
```text
y el español es uno solo («Spanish», sin variante de Latinoamérica). [V]
```
Texto nuevo:
```text
y el español es uno solo («Spanish», sin variante de Latinoamérica). [V] (En su blog, el español es de España: cita seg-social.es y agenciatributaria.es [V]; que la app también, [NV].)
```

3. Texto exacto:
```text
| El sitio solo tiene EN y UA | [V] | finerd-home.html (botón «EN») |
```
Texto nuevo:
```text
| El sitio y el blog solo tienen EN y UA como idiomas visibles; el blog guarda además 33 entradas en 22 idiomas que dan 404 | [V] | finerd-home.html (botón «EN»); blog.finerd.ai (configuración de Wix y lista de entradas, 6 oct) |
```

4. Texto exacto:
```text
| Herramienta, proveedor, si hubo revisión humana | [NV] | nada público; blog.finerd.ai bloqueado |
```
Texto nuevo:
```text
| Herramienta, proveedor, si hubo revisión humana | [NV] | nada público; el blog (leído 6 oct) no lo dice. En el blog, 33 traducciones de una entrada en ~20 h y con errores [V]; que la app se tradujera igual, [I] |
```

5. Texto exacto:
```text
| Que usaron los agentes de Xcode 27 | [I] | solo coincidencia de fechas y requisitos |
```
Texto nuevo:
```text
| Que usaron los agentes de Xcode 27 | [I] | solo coincidencia de fechas y requisitos; el blog no menciona Xcode ni Apple |
```

6. Texto exacto:
```text
Con traducción humana eso son semanas y miles de dólares; con un modelo, horas. [I]
```
Texto nuevo:
```text
Con traducción humana eso son semanas y miles de dólares; con un modelo, horas. [I] Su blog hizo algo parecido con su propio contenido: 33 versiones en 22 idiomas en unas 20 horas (15–16 set). [V]
```

7. Texto exacto:
```text
16. **«Alemán +30 %, finés +50 %»**: blogs de SimpleLocalize, LocaleProof y otros. Secundarios [R]; los contrasté con mi medición de Cashew.
```
Texto nuevo:
```text
16. **«Alemán +30 %, finés +50 %»**: blogs de SimpleLocalize, LocaleProof y otros. Secundarios [R]; los contrasté con mi medición de Cashew.
17. **blog.finerd.ai** (índice, 6 entradas visibles, feed RSS, mapas del sitio y la lista de entradas que pide la misma página). Blog de la empresa: marketing en primera persona, sin autor con nombre. Primaria para lo que publican y cuándo; no dice nada de cómo tradujeron la app. Abierto el 6 oct. Ver `C1-blog-finerd-verificado.md`.
```

8. Texto exacto:
```text
- blog.finerd.ai (sin indexar en el buscador)
```
Texto nuevo:
```text
- blog.finerd.ai: abrió el 6 oct (Wilmer lo agregó). Su página «What's New» no carga: el contenido viene de static.parastorage.com y siteassets.parastorage.com (403).
```

9. Texto exacto:
```text
- Cómo tradujo finerd sus 20 idiomas nuevos, y si alguien los revisó.
```
Texto nuevo:
```text
- Cómo tradujo finerd sus 20 idiomas nuevos, y si alguien los revisó. El blog tampoco lo dice.
```

### A1-finerd-hechos.md

1. Texto exacto:
```text
| Equipo | Ucraniano; viene de Saldo Apps; fundador Radomir Novkovich | [V] Saldo en web y Play; que el equipo sea ucraniano, [I fuerte]; [R] fundador |
```
Texto nuevo:
```text
| Equipo | Ucraniano; viene de Saldo Apps; fundador Radomir Novkovich | [V] Saldo en web y Play; que el equipo sea ucraniano, [I fuerte] (su blog nació en ucraniano: primera entrada y descripción del feed [V]); [R] fundador |
```

2. Texto exacto:
```text
- Contradicción [V]: Play dice «Budgets don't work. We choose to forecast instead.», pero pricing y App Store ofrecen presupuestos.
```
Texto nuevo:
```text
- Contradicción [V]: Play dice «Budgets don't work. We choose to forecast instead.», pero pricing y App Store ofrecen presupuestos. El blog (17 set) le da otra vuelta: compara el presupuesto clásico con una membresía de gimnasio que se deja de usar, y enseña a que un asistente lo escriba solo cada lunes. [V]
```

3. Texto exacto:
```text
- [I] Contraste con Homecoming: allá todo vive en el teléfono y el respaldo va cifrado de punta a punta (spec 6j). finerd eligió lo opuesto, y lo justifica.
```
Texto nuevo:
```text
- Otra salida, fuera de la lista de data-and-ai: si el usuario conecta un asistente por MCP, sus datos van también a los servidores de ese asistente. El blog (17 set) promueve hacerlo cada semana, sin abrir la app. [V] blog · [I] lo que implica.
- [I] Contraste con Homecoming: allá todo vive en el teléfono y el respaldo va cifrado de punta a punta (spec 6j). finerd eligió lo opuesto, y lo justifica.
```

4. Texto exacto:
```text
- Cómo traducen 20 idiomas de un golpe: no lo dicen. [NV] [I] Probablemente con traducción automática o IA.
```
Texto nuevo:
```text
- Cómo traducen 20 idiomas de un golpe: no lo dicen, tampoco en su blog (leído el 6 oct). [NV] [I] Probablemente con traducción automática o IA. Apoyo indirecto: en el blog, una entrada salió en 24 idiomas en dos días, en tandas con 41–42 s entre una y otra y con errores de letra [V]; eso es el blog, no la app [I].
```

5. Texto exacto:
```text
Saldo tuvo 75k+ descargas en Play. [R] La web, en cambio, apunta al mercado de EE. UU. (se compara con Monarch).
```
Texto nuevo:
```text
Saldo tuvo 75k+ descargas en Play. [R] La web, en cambio, apunta al mercado de EE. UU. (se compara con Monarch). Su blog también es chico: 39 entradas, la última del 17 set, y 50 vistas en total al 6 oct según el contador de Wix. [V] Las entradas en inglés hablan de EE. UU. (401(k), ssa.gov); las traducciones citan las pensiones de países de la UE (España, Italia, Países Bajos, Suecia y otros). [V]
```

6. Texto exacto:
```text
- Monarch-vs-finerd justifica no tener un chat propio: con MCP, el usuario recibe el modelo nuevo apenas su cliente lo adopta. [V]
```
Texto nuevo:
```text
- Monarch-vs-finerd justifica no tener un chat propio: con MCP, el usuario recibe el modelo nuevo apenas su cliente lo adopta. [V]
- El blog de la empresa (17 set 2026) lo muestra en uso, con escritura: un asistente externo programado lee cada lunes movimientos, presupuestos, reportes y pagos recurrentes, y escribe el presupuesto del mes siguiente («I don't open the app to do this anymore»). [V] blog, marketing.
```

7. Texto exacto:
```text
15. **Apple Pay en Costa Rica** (apple.com/la, support.apple.com, delfino.cr, crhoy). Apple es primaria, pero está bloqueada. Solo vi el resumen.
```
Texto nuevo:
```text
15. **Apple Pay en Costa Rica** (apple.com/la, support.apple.com, delfino.cr, crhoy). Apple es primaria, pero está bloqueada. Solo vi el resumen.
16. **blog.finerd.ai** (6 entradas visibles, feed RSS, mapas del sitio y la lista de las 39 entradas que pide la misma página). Blog de la empresa: marketing en primera persona, sin autor con nombre. Primaria para lo que publican; no toca automatizaciones, privacidad ni precios. Abierto el 6 oct. Ver `C1-blog-finerd-verificado.md`.
```

8. Texto exacto:
```text
- `blog.finerd.ai` y `app.finerd.ai` (ya se sabían bloqueados; no los intenté).
```
Texto nuevo:
```text
- `app.finerd.ai` (403 el 6 oct). `blog.finerd.ai` abrió el 6 oct: ver `C1-blog-finerd-verificado.md`. Su página «What's New» no carga porque el contenido viene de `static.parastorage.com` y `siteassets.parastorage.com` (403).
```

## Fuentes evaluadas

1. **blog.finerd.ai: índice y 6 entradas visibles** (HTML que arma el servidor, bajado con curl y un User-Agent de Safari). Es de la empresa: marketing escrito en primera persona («I'm 34», «I hired a coach»), sin autor con nombre (todo firmado «media04943»). Primaria para lo que publican y cuándo. No sirve para saber si lo que cuentan es cierto. Abierta y leída entera.
2. **Feed RSS** (`/blog-feed.xml`, las últimas 20 entradas, armado el 5 oct). Primaria para títulos, resúmenes y fechas. Abierto.
3. **Mapas del sitio** (`/sitemap.xml` y los cinco que enlaza). Primarios. Solo listan las 6 visibles: lo que no está en el mapa no quiere decir que no exista. Abiertos.
4. **Lista de entradas que pide la misma página** (`/_api/communities-blog-node-api/_api/posts`, con el pase de visitante de `/_api/v1/access-tokens`; mismo host, sin cuenta ni contraseña). Primaria: trae las 39 entradas con idioma, fecha, estado, resumen de ~500 letras y contador de vistas. El contador de vistas es de Wix y no sé cómo cuenta (si filtra robots, por ejemplo). Abierta: tres consultas (una con otra ruta dio 400).
5. **Configuración de Wix dentro del HTML** (`wix-viewer-model`). Primaria para saber qué idiomas tiene activados el sitio: inglés y ucraniano. Abierta.
6. **URL de las 33 traducciones** (16 del feed y 17 armadas con el «slug» de la lista). Las 33 dan 404 («We Couldn't Find This Page»). Primaria de que no están a la vista.
7. **«What's New»** (inglés y ucraniano). Primaria de que existe; el contenido no se pudo leer.
8. **C1 y A1** (este mismo workflow). Son lo que se verifica; no los tomé como fuente de nada nuevo.

No usé buscador ni resúmenes de terceros: todo lo de arriba es [V] o [I].

## Hosts bloqueados

- `static.parastorage.com`, `siteassets.parastorage.com`, `static.wixstatic.com`, `blog-finerd-ai.filesusr.com` y `frog.wix.com`: 403 con curl («CONNECT tunnel failed, response 403»). Por eso no cargan «What's New» ni las imágenes de las entradas.
- `panorama.wixapps.net` y `browser.sentry-cdn.com`: 403 con curl. Con Chromium, todos los anteriores dieron `ERR_TUNNEL_CONNECTION_FAILED`.
- `app.finerd.ai` y `api.finerd.ai`: 403 (6 oct).
- `drive.google.com`: 403. Ahí está la plantilla de la entrada del 17 set; igual no la habría bajado.
- No rodeé ninguno. Para la lista de entradas usé el mismo `blog.finerd.ai`, que sí está abierto.

## Imágenes

No guardé ninguna. El encargo no me dio nombre de archivo para este informe, las imágenes del blog están en `static.wixstatic.com` (bloqueado), y para verificar texto no hacía falta. La captura de prueba de «What's New» (una página vacía) quedó en el scratchpad, fuera del repositorio.

## Cómo llegué aquí

- **Supuestos.**
  - Que la lista de entradas trae todas las entradas publicadas. Pedí 100 y llegaron 39. Una entrada en borrador no aparecería ahí.
  - Que las fechas son de publicación y están en UTC: terminan en «Z».
  - Que el 404 de las traducciones lo causa que el sitio solo tenga inglés y ucraniano. Es inferencia: no vi la configuración por dentro.
  - Que el contador de vistas mide algo real. Es el de Wix y no sé cómo filtra.
  - Fecha: el reloj del contenedor marcaba 6 oct 2026, 04:20–04:30 UTC. Es 6 oct UTC (noche del 5 en Costa Rica). Puse la fecha del reloj porque es la que pude ver.
- **Qué pesé más.** Lo que el blog muestra sin querer (fechas, idiomas, intervalos, errores, configuración) por encima de lo que dice, que es marketing. Por eso la tabla casi no cambia marcas: el blog no habla de lo que A1 y C1 dejaron abierto, y la ausencia de una cosa no la refuta.
- **Dónde tengo dudas.**
  - Que los 41–42 s vengan de un script es inferencia; también podría ser una persona pegando textos ya listos con un ritmo muy parejo, aunque lo dudo.
  - Los errores de finés y rumano los juzgo sin ser hablante; solo la «ľ» del letón es un hecho objetivo.
  - Que las traducciones del blog digan algo de cómo tradujeron la app es una inferencia débil: son equipos y procesos que pueden ser distintos.
  - Usar la lista de entradas que pide la propia página es una lectura más honda que abrir la página. Lo hice en el mismo host abierto, sin cuenta, con tres consultas, y no bajé el texto completo de las entradas ocultas. Si Wilmer prefiere que no se haga, se quita y quedan solo las 20 del feed.
- **Sesgos posibles.** Iba buscando señales de traducción por máquina porque C1 ya la sospechaba, y eso pudo hacerme leer de más el patrón. También soy un sistema de IA, y eso me puede inclinar a ver bien la traducción automática. Por eso dejé dicho que es el blog y no la app, y puse los errores.
- **Skills.** Revisé la lista y no cargué ninguno. Era un informe en Markdown en una ruta fija, sin página, gráfico ni documento para compartir. Los de artefacto, gráficos y documentos no aplicaban.
- **Revisión independiente.** Este informe no pasó por `revisor-entrega`: le toca a quien cierre el workflow. No toqué `app/`, `pruebas/`, `servidor/`, el spec ni los informes C1 y A1. No hice commit.
