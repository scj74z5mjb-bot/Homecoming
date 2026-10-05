# Escéptico · A1 «finerd.ai: qué es»

Fecha: 2026-10-05. Reviso `../A1-finerd-hechos.md` sin cambiarlo. Marcas: [V] fuente primaria leída por mí · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

Cómo revisé: abrí el HTML crudo de cada página de finerd ya bajada (scratchpad `finerd-src/*.html`, `as-cr.html`, `as-ca.html`, `as-ua.html`, `play-cr.html`, `chunks/*.js`), no los `.txt` sin etiquetas. Volví a bajar en vivo la App Store de EE. UU. y Google Play (200): siguen en 1.25.0, 1 calificación, USD 14,99 y 500+ descargas. Crucé con A2, A4 y `docs/investigacion/2026-09-28/`.

## Veredicto corto

El grueso de A1 aguanta: precios, versiones, bancos, privacidad, términos e idiomas salen tal cual de las fuentes. **La tabla de versiones está bien** (la revisé `<li>` por `<li>`). Pero hay cuatro fallas que importan:

1. **«Casi nada en iPhone» es falso.** La App Store de Ucrania tiene **71 calificaciones (3,6) y puesto 174 en Finanzas**. A1 solo miró EE. UU. y CR.
2. **Apple Pay en Costa Rica, mal fechado.** A1 mete a Popular y Davivienda en «nov 2021». A4 [V] y la ficha del Popular dicen otra cosa: Popular desde **jun 2025**, BN desde **nov 2023**.
3. **El «camino viejo» para una PWA no está libre.** A1 dice que a Homecoming le quedaría «atajo → correo o URL». La verificación del 28 de setiembre **refutó** el atajo con URL (abre Safari, con otro almacenamiento). Y el correo necesita un servidor que lea los montos, cosa que choca con 6j. A1 no lo dice.
4. **Fechas de lanzamiento corridas.** Hay reseñas desde el **28 may 2026** (App Store de Ucrania) y el **15 jun 2026** (Play). A1 dice «desde el 30 jun».

## Tabla

| # | Afirmación de A1 | Veredicto | Evidencia |
|---|---|---|---|
| 1 | Público: «financially-savvy individuals…» | confirmada | `terms.html` [V]. |
| 2 | Finerd Inc., file number 10064820, 1111 Oakfield Dr NUM 115E PMB F1458, Brandon FL; ley de Delaware; reclamos en 1 año; reembolso en 30 días | confirmada | `terms.html` y `privacy.html` [V]; teléfono y rad@finerd.ai en `play.html` [V]. |
| 3 | «Equipo ucraniano» [V] | confirmada a medias | Lo apoyan la web en ucraniano, Saldo, los términos y la tienda de Ucrania [V]. Pero ninguna fuente primaria dice de qué país es el equipo; careers dice solo «Fully remote». Es [I fuerte], no [V]. |
| 4 | Página saldo-migration («¿Por qué Saldo no se actualiza? Porque estábamos construyendo finerd») y `SALDO_EXPORT_URL` | confirmada | `saldo-migration.html`; `chunks/6053-*.js`: `SALDO_EXPORT_URL||"https://app.saldoapps.com/finerd-export"`; `site_saldo_migration` en `chunks/588-*.js` [V]. |
| 5 | Precio Pro USD 14,99 (EE. UU. y CR), CAD 19,99, USD 4,99 en Ucrania | confirmada | `appstore.html`, `as-cr.html`, `as-ca.html`, `as-ua.html`: «Full Nerd» [V]; EE. UU. también en vivo hoy [V]. Que sea **mensual** sale de pricing («monthly only»), no de la tienda. |
| 6 | Código de pricing: `price:14.99`, `trialDays:34`, `businessPrice:{planPrice:29.99,memberSeatPrice:9.99}` | confirmada | `chunks/6053-*.js` [V]. |
| 7 | Contradicción Business: USD 29,99 y «$50/mo» en monarch-vs-finerd | confirmada | Las dos frases están en `monarch.html` [V]. |
| 8 | 34 días gratis, solo mensual, después pasa a Free | confirmada | `pricing.html` [V]. |
| 9 | Pro incluye «Auto-get Apple Pay payments»; Siri es Pro | confirmada | `pricing.html`; notas de 1.21.0 y 1.25.0 [V]. |
| 10 | Tabla de versiones: 1.23.0 = atajo listo; 1.24.0 = «directo» en iOS 27; 1.25.0 = 29 idiomas y Siri; 1.22.1, 1.22.0, 1.21.0, 1.16.0 (Centro de control), 1.14.0 (Apple Pay), 1.8.0 (Compartir) | confirmada | En `appstore.html`, cada `<li>` trae primero la nota y después `<span>versión</span><time datetime>`. Lo revisé versión por versión: todo calza. **Ojo:** el archivo `appstore.html.txt` del scratchpad corre las notas un lugar (ahí «Apple Pay tracking» queda junto a 1.15.0). Quien lea el `.txt` va a sacar versiones mal. |
| 11 | «Hasta iOS 26 el atajo mandaba el pago por correo; desde iOS 27, directo» [V del texto] | confirmada con matiz | La nota de 1.24.0 dice solo que **en iOS 27** va directo «instead of going through email». Que en iOS 26 siga yendo por correo es [I]. Y finerd exige iOS 26.0 como mínimo, así que el «iOS 17–26» de §5 no aplica a finerd. |
| 12 | «Con iOS 27, el atajo también toma bank notifications» [V] | no pude verificar del todo | La nota de 1.23.0 pone los avisos del banco en otra frase, sin decir iOS 27. La de 1.24.0 los nombra «on iOS 27». Que el disparador «Notificación» sea solo de iOS 27 viene de A2 [R]: support.apple.com está bloqueado. |
| 13 | Android: «Google Wallet: transactions are now created automatically…» (actualizada el 2 oct 2026) | confirmada | `play.html` y `play-cr.html` [V]. Que lean la notificación con permiso de acceso: sigue [NV]. |
| 14 | No conecta ningún banco de Costa Rica [V] | confirmada a medias | Las regiones que lista finerd son esas [V]. «Ningún banco de CR» sale de que **no aparece**: es [I fuerte], no [V]. Además, 1.22.0 ofrece «track banks we don't support yet through Apple Wallet» [V]: una tarjeta tica en Wallet sí entra por el atajo. |
| 15 | Ficha CR «finerd: Control de Gastos», de tú, 0 calificaciones, iOS 26.0 | confirmada | `as-cr.html`: título, «puedes» (17 veces), «Di qué compraste», «no ha recibido suficientes calificaciones», «Requiere iOS 26.0» [V]. |
| 16 | «Es chica… 1 calificación en EE. UU., 0 en CR» y «casi nada en iPhone» [I] | **refutada** | `as-ua.html`: **«71 Ratings», «3.6», «Chart No. 174 Finance»** [V]. Canadá: 1 calificación [V]. La base está en Ucrania y **sí en iPhone**. |
| 17 | Play: 500+ descargas, 43 reseñas, 3,05 | confirmada | `play.html`: `ratingValue 3.0465…`, `ratingCount 43`, «500+» [V]; en vivo hoy, 500+ [V]. |
| 18 | Reseñas de Play citadas (★5 del 31 jul, ★1 y ★4 del 30 jun; ★1 «Usé Saldo 2 años»; ★3 «liberen el código») | confirmada | Las tres primeras están en el HTML visible; las otras dos, en el JSON de la página [V]. La traducción es fiel en sentido. |
| 19 | «Hay reseñas de usuarios de Saldo que migraron desde el 30 jun 2026» | **refutada** | Play: la más vieja es del **15 jun 2026** (marca de tiempo en el JSON). App Store de Ucrania: **28 may 2026** y **5 jun 2026**, de usuarios de Saldo [V]. finerd era pública en iPhone, como tarde, desde fines de mayo de 2026. |
| 20 | «Primera política de privacidad: 13 jul 2025» | confirmada a medias | La página dice «Effective date: July 13, 2025» [V]. Es la fecha de la versión vigente; que sea la **primera** es [I]. |
| 21 | Términos excluyen residentes de Rusia y Bielorrusia | confirmada, incompleta | También Cuba, Irán, Corea del Norte, regiones ocupadas de Ucrania y quien «support[s] aggression against Ukraine» [V]. |
| 22 | Cláusula «use or copy any information… that competes with our own»; «no scrape»; «look and feel» | confirmada | `terms.html` [V]. |
| 23 | data-and-ai: OpenAI + Langfuse, sin anonimizar, retención 30 días, una API compartida | confirmada | `data-and-ai.html` [V]. |
| 24 | «**Siempre**, en cada movimiento procesado» se manda descripción, monto, etc. | **refutada en parte** | La página dice «automatic, **on some transactions** (known merchants reuse your past categories without AI)» [V]. No es cada movimiento: es cada movimiento que va a la IA. |
| 25 | Security: Azure, sin cifrado de punta a punta, 2FA «Coming soon», respaldos hasta 3 años | confirmada | `security.html` [V]. |
| 26 | Contradicciones: 2FA (privacidad la lista; security dice que viene) y «Deleted data… cannot be restored» frente a respaldos de 3 años | confirmada | `privacy.html`, `security.html`, `agent.html` [V]. |
| 27 | Etiqueta de privacidad de la App Store y «Data safety» de Play | confirmada | `appstore.html`, `play.html` [V]. |
| 28 | 29 idiomas, sin ruso, un solo «Spanish»; antes eran 9 | confirmada | `appstore.html` y `as-cr.html` («Español y 28 más») [V]; 29 − 20 = 9 [I aritmética]. |
| 29 | MCP: `https://api.finerd.ai/mcp`, OAuth 2.1 + PKCE, RFC 7591 y 8414, tokens de 30 días, Antigravity «formerly Gemini CLI» | confirmada | `mcp.html` [V]. |
| 30 | Página agent: «Laid off tomorrow…», «Roast my spending…», «every figure computed by finerd» | confirmada | `agent.html` [V]. |
| 31 | Plataformas: Mac M1 con macOS 26 | confirmada con matiz | Es la app de iPhone corriendo en Mac: la tienda dice «Designed for iPhone. Not verified for macOS» [V]. No es una app de Mac. |
| 32 | Apple Pay en CR desde nov 2021 con BAC, BCR, **Popular**, Promerica, **Davivienda**, Scotiabank [R] | **refutada en el detalle** | A4 [V]: nov 2021 son BAC, BCR, Promerica y Scotiabank; BN nov 2023; Davivienda «antes de dic 2024»; Popular jun 2025. La ficha del Popular en la App Store, versión 7.13.74 (17 jun 2025): «podrá afiliar sus tarjetas en la Billetera de Apple» [V]. |
| 33 | [I] A una PWA le quedaría «el camino viejo (atajo → correo o URL)» | **refutada como opción** | `2026-09-28/verificacion/1-captura.md`, fila del Atajo: **refutada**. «Abrir URL» abre Safari, y Safari guarda los datos aparte de la app instalada. El correo exige un servidor que lea montos sin cifrar, contra 6j. A2 sugiere que iOS 26 podría haber cambiado lo de Safari: no comprobado en iPhone. |
| 34 | Inversión FRACTAL, fundador, inicio del desarrollo [R] | no pude verificar | Prensa bloqueada; A1 lo marca bien como [R]. |
| 35 | «La carpeta `imagenes/` quedó vacía» | desactualizada | Hoy tiene 36 archivos de otros agentes, todos ≤ 400 KB (el mayor, 391.349 bytes) [V `ls -l`]. A1 no guardó ninguna: eso sí es cierto. |

## Lo que faltó

- **La tienda de Ucrania** (`as-ua.html`, ya bajada): 71 calificaciones, 3,6, puesto 174 en Finanzas, y reseñas de iPhone que se quejan de las mismas pantallas de más. En una (5 jun), finerd contesta que Saldo «підтримується окремою командою» (lo lleva un equipo aparte). Eso matiza el «estábamos construyendo finerd».
- Ninguna mención de la refutación del atajo con URL (28 set). Esto decide algo para Wilmer.
- No dice que el camino por correo de finerd necesita un servidor que lea el aviso del banco **sin cifrar** (y lo manda a OpenAI). Para Homecoming, eso no se puede copiar sin romper 6j.
- No avisa que `appstore.html.txt` corre las notas de versión un lugar. A1 usó el HTML y acertó, pero otros agentes pueden leer el `.txt`.
- No cruzó con A4 las fechas de Apple Pay por banco.
- Precio en Free o Pro de «track banks we don't support yet through Apple Wallet» (1.22.0): no lo dice ninguna fuente [NV]. A1 no lo señala como duda.
- No pasó por `revisor-entrega` (A1 lo reconoce).

## Correcciones concretas

1. §Lo esencial, viñeta 7. Cambiar «Es chica: 500+ descargas en Play, 43 reseñas (3,0), 1 calificación en la App Store de EE. UU., 0 en la de Costa Rica. [V]» por: «Es chica: 500+ descargas en Play, 43 reseñas (3,0); en la App Store, 71 calificaciones (3,6) en Ucrania, 1 en EE. UU. y 0 en Costa Rica. [V]»
2. §9, último párrafo [I]. Cambiar «menos de mil instalaciones en Android y casi nada en iPhone. Su base parece ser usuarios de Saldo en Ucrania.» por: «menos de mil instalaciones en Android; en iPhone, casi todo en Ucrania (71 calificaciones, puesto 174 en Finanzas). Su base son usuarios de Saldo en Ucrania.»
3. §2, «Fecha de lanzamiento». Cambiar «Hay reseñas de usuarios de Saldo que migraron desde el 30 jun 2026. [V]» por: «Hay reseñas de usuarios de Saldo desde el 28 may 2026 (App Store de Ucrania) y el 15 jun 2026 (Play). [V]». Y cambiar «Salida pública probable entre fines de 2025 y la primera mitad de 2026» por: «Pública en iPhone a más tardar a fines de mayo de 2026; antes, no se sabe».
4. §3, viñeta de Apple Pay. Cambiar «Apple Pay funciona en Costa Rica desde nov 2021 con BAC, BCR, Popular, Promerica, Davivienda, Scotiabank y otros. [R…]» por: «Apple Pay en Costa Rica: BAC, BCR, Promerica y Scotiabank desde nov 2021; BN desde nov 2023; Davivienda antes de dic 2024; Popular desde jun 2025 (ver A4) [V A4].»
5. §5, última viñeta [I]. Cambiar «Le quedaría solo algo parecido al camino viejo (atajo → correo o URL).» por: «El camino viejo no le sirve tal cual: el atajo con URL abre Safari, que guarda los datos aparte de la app instalada (refutado el 28 set, `2026-09-28/verificacion/1-captura.md`); el correo exige un servidor que lea los montos, contra 6j. Si iOS 26 cambió lo de Safari: no comprobado en iPhone.»
6. §5, inferencia. Cambiar «iOS 17–26: una automatización de Atajos…» por: «iOS 26 (finerd no corre en versiones anteriores): una automatización de Atajos con el disparador «Transacción» de Wallet (existe desde iOS 17 [R])…»
7. §6. Cambiar «**Siempre**, en cada movimiento procesado:» por: «**Siempre que un movimiento pasa por la IA** (no todos: los comercios conocidos usan tus categorías anteriores sin IA):»
8. Ficha, fila «Equipo». Cambiar «[V] Saldo en web y Play» por «[V] Saldo en web y Play; que el equipo sea ucraniano, [I fuerte]».
9. Ficha, fila «Costa Rica» y Lo esencial, viñeta 4. Cambiar «no conecta ningún banco de Costa Rica» por «ningún banco de Costa Rica aparece en sus páginas [I fuerte]; las tarjetas en Apple Wallet sí entran por el atajo (1.22.0) [V]».
10. Ficha, fila «Primera política de privacidad». Cambiar por «Política de privacidad vigente desde | 13 jul 2025 | [V]; que sea la primera, [I]».
11. §Imágenes. Cambiar «La carpeta `imagenes/` quedó vacía.» por «No guardé imágenes para este informe.»
12. Agregar en §Fuentes evaluadas, punto 10: «App Store de Ucrania: 71 calificaciones, 3,6, puesto 174 en Finanzas, reseñas desde el 28 may 2026.»

## Fuentes evaluadas

1. **App Store de EE. UU., CR, Canadá y Ucrania** (copias del scratchpad, y EE. UU. otra vez en vivo hoy). Apple, con textos del desarrollador. Primaria para precio, versiones, idiomas, calificaciones y reseñas. Abiertas en HTML crudo. Sesgo: el desarrollador escribe la ficha y las notas.
2. **Google Play** (`play.html`, `play-cr.html`, y en vivo hoy). Google, con textos del desarrollador y reseñas. Primaria. Abierta, incluido el JSON. Sesgo: reseñas de usuarios de Saldo molestos.
3. **finerd.ai: pricing, security, data-and-ai, mcp, agent, monarch-vs-finerd, terms, privacy, saldo-migration, careers, inicio y `chunks/*.js`**. Fabricante. Primarias sobre lo que finerd dice de sí. Marketing; monarch-vs-finerd, sesgo fuerte a favor propio. Abiertas (copias de hoy).
4. **App Store, ficha de Banca Móvil BPDC** (`a4/as_1127658009.html`). Apple, con texto del Banco Popular. Primaria para su versión 7.13.74 (17 jun 2025). Abierta.
5. **A2-iphone.md y A4-bancos-ticos.md** (otros agentes, mismo día). No primarias; los usé para cruzar. A4 cita El Financiero, Delfino y La Nación [V según A4; no las reabrí].
6. **docs/investigacion/2026-09-28/verificacion/1-captura.md**. Verificación interna anterior. No primaria; su refutación del atajo descansa en [R] (bug WebKit 181849, sitios bloqueados).

## Hosts bloqueados

- No intenté hosts nuevos. Los que A1 lista (`support.apple.com`, `www.apple.com`, `api.finerd.ai`, prensa ucraniana, `blog.finerd.ai`, `app.finerd.ai`) siguen sin abrir para mí; no los rodeé.
- `apps.apple.com/cr/app/id6743011710` contestó 301 (redirección); usé la copia `as-cr.html` del scratchpad.

## Lo que no sé

- Si en iOS 26 el atajo de finerd sigue yendo por correo después de la 1.24.0.
- Si el disparador por avisos del banco es solo de iOS 27 (support.apple.com bloqueado).
- Si «track banks… through Apple Wallet» es Free o Pro.
- Cuándo salió finerd por primera vez (hay reseñas desde el 28 may 2026; antes, nada).
- Si el atajo lee bien los avisos de bancos ticos: no comprobado en iPhone.

## Cómo llegué aquí

- **Supuestos:** que las copias del scratchpad son de hoy y fieles (lo confirmé en vivo con EE. UU. y Play); que el `<li>` del HTML de Apple agrupa nota y versión (lo vi en el código).
- **Qué pesé más:** el HTML crudo sobre los `.txt`; lo que decide algo para Wilmer (tamaño real, camino para una PWA, bancos con Apple Pay) sobre detalles de redacción.
- **Dudas:** la tabla de versiones de A1 me pareció mal al principio porque leí el `.txt`; el HTML le dio la razón a A1. Esa duda me hizo revisar más, no menos. La refutación del atajo con URL viene de una verificación con fuentes [R]; A2 abre la puerta a que iOS 26 la cambie.
- **Sesgos:** como escéptico, tiendo a contar como «refutada» lo que solo está incompleto; por eso separé «refutada», «a medias» e «incompleta». No soy abogado: no evalué lo legal.
- **Skills:** no cargué ninguno; es un informe en Markdown en una ruta fija, sin artefacto ni gráfico.
