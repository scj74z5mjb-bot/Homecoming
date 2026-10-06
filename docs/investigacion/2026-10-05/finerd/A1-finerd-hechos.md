# A1 · finerd.ai: qué es

Fecha: 2026-10-05. Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

## Lo esencial (para leer en 1 minuto)

*Corregido el 5 oct con el veredicto del escéptico (`escepticos/A1-finerd-hechos.md`): tamaño real en iPhone (Ucrania), fechas de Apple Pay por banco, el camino viejo no sirve para una PWA, y matices de [V] a [I].*

*Verificado el 7 oct con fuentes que Wilmer abrió (C1-blog-finerd-verificado.md): 8 cambios.*

- finerd es una app de finanzas para gente que ya sabe de finanzas y quiere control total. Es lo contrario del público de Homecoming. [V]
- La hace Finerd Inc. (dirección en Florida, ley de Delaware), un equipo ucraniano que viene de la app **Saldo**. La web lo dice en ucraniano: «¿Por qué Saldo no se actualiza? Porque estábamos construyendo finerd». [V]
- Cuesta **USD 14,99 al mes** en EE. UU. y en Costa Rica (34 días gratis). En Ucrania, USD 4,99. [V]
- **Sí está en la App Store de Costa Rica** («finerd: Control de Gastos»), pero **ningún banco de Costa Rica aparece entre los que conecta**: solo EE. UU., Canadá, Reino Unido, Noruega, UE y Ucrania. [V lista; I fuerte lo de CR] Una tarjeta tica en Apple Wallet sí entra por el atajo (1.22.0). [V]
- Lo que le interesa a Wilmer (pagos de Apple Pay que se anotan solos) es **Pro** y funciona con un **atajo de iOS**. Hasta iOS 26 el atajo mandaba el pago **por correo**; desde iOS 27 lo manda **directo a la app**. [V del texto; el mecanismo exacto es I]
- Ojo: **las versiones del encargo estaban corridas**. El atajo listo es de la **1.23.0** (17 set), no de la 1.23.1. Lo de «directo a finerd» es de la **1.24.0** (26 set), no de la 1.25.0. [V]
- Es chica: 500+ descargas en Play, 43 reseñas (3,0); en la App Store, 71 calificaciones (3,6) en Ucrania, 1 en EE. UU. y 0 en Costa Rica. [V]
- Todo se procesa en sus servidores (Azure) y manda texto de transacciones a OpenAI. Sin cifrado de punta a punta, y lo dicen. [V]

## Ficha de finerd

| Dato | Valor | Marca y fuente |
|---|---|---|
| Nombre en tiendas | «finerd.ai • money nerd mode» (EE. UU., Play); «finerd: Control de Gastos» (CR, MX); «finerd: finanzas modo friki» (España) | [V] App Store us/cr/es, Play |
| Lema web | «AI Finance Management for Control Freaks» · «The nerdiest way to track your money» | [V] finerd.ai |
| Para quién | «financially-savvy individuals who want full control of their complex finances» | [V] términos |
| Empresa | Finerd Inc., file number 10064820, 1111 Oakfield Dr, Brandon, FL 33511 | [V] términos, privacidad, Play |
| Ley aplicable | Delaware | [V] términos |
| Equipo | Ucraniano; viene de Saldo Apps; fundador Radomir Novkovich | [V] Saldo en web y Play; que el equipo sea ucraniano, [I fuerte] (su blog nació en ucraniano: primera entrada y descripción del feed [V]); [R] fundador |
| Inversión | USD 1 M de FRACTAL (octubre 2025) + ~1 M del fundador | [R] prensa |
| Inicio del desarrollo | inicios de 2025 | [R] prensa |
| Política de privacidad vigente desde | 13 jul 2025 (que sea la primera, [I]) | [V] privacidad |
| Versión iOS actual | 1.25.0 (3 oct 2026) | [V] App Store |
| Plataformas | iPhone (iOS 26+), Mac M1 (macOS 26+), visionOS 26+, Android, web | [V] App Store, Play, saldo-migration |
| Tamaño iOS | 1,2 GB | [V] App Store |
| Bancos | Plaid (EE. UU.), Flinks (Canadá), Salt Edge (UE y RU), Vezgo (cripto), Monobank y PrivatBank (Ucrania) | [V] monarch-vs-finerd, pricing |
| Costa Rica | Se descarga en la App Store de CR; ningún banco de CR aparece en sus páginas [I fuerte]; las tarjetas en Apple Wallet sí entran por el atajo (1.22.0) | [V]/[I] |
| Precio Pro | USD 14,99/mes (EE. UU. y CR), CAD 19,99 (Canadá), USD 4,99 (Ucrania) | [V] App Store us/cr/ca/ua |
| Business | USD 29,99/mes + USD 9,99 por miembro | [V] código de la web; la página monarch dice también «$50/mo» (contradicción) |
| Prueba | 34 días gratis en cada cuenta nueva; solo mensual, sin anual | [V] pricing |
| Idiomas app | 29 | [V] App Store |
| Idiomas web | inglés y ucraniano | [V] finerd.ai |
| Play | 500+ descargas, 43 reseñas, 3,05 | [V] Play |
| App Store | EE. UU.: 1 calificación (5,0); CR: 0 | [V] |
| Datos a terceros | OpenAI (API) y Langfuse (EE. UU.) | [V] data-and-ai |
| Hospedaje | 100 % Microsoft Azure | [V] security |
| Cifrado de punta a punta | No | [V] security |
| IA externa | Servidor MCP en `https://api.finerd.ai/mcp` (Claude, ChatGPT, Antigravity) | [V] mcp |

## 1. Qué hace y para quién

- Su definición: «AI Finance Management for Control Freaks» y «The nerdiest way to track your money». [V finerd.ai]
- En App Store: «money nerd mode»; subtítulo «Personal. Business. Family.» [V]
- En Play: «the most obsessive finance tracking app out there. For those who need more than just this month's expenses.» y «We are not another expense tracker. For those who want to dive deep into their finances.» [V]
- Términos: «tailored for financially-savvy individuals who want full control of their complex finances». [V]
- Qué hace [V App Store y Play]:
  - junta cuentas, tarjetas, inversiones, cripto, propiedades y deudas, en varias monedas;
  - la IA clasifica los movimientos («a small charge at a gas station goes to coffee and a large one goes to fuel») y aprende de las correcciones;
  - lee pedidos del correo y recibos escaneados, y los parte producto por producto;
  - efectivo por voz («Paid cash? Say what you bought»);
  - «Every Apple Pay tap and every payment notification from your bank becomes a transaction in finerd»;
  - suscripciones, presupuestos, pronóstico a 10 o 20 años, finanzas en pareja con partes privadas, deudas entre amigos y CheckPie (dividir la cuenta del restaurante con un enlace);
  - IA externa por MCP.
- Contradicción [V]: Play dice «Budgets don't work. We choose to forecast instead.», pero pricing y App Store ofrecen presupuestos. El blog (17 set) le da otra vuelta: compara el presupuesto clásico con una membresía de gimnasio que se deja de usar, y enseña a que un asistente lo escriba solo cada lunes. [V]
- [I] Para Homecoming: es el público opuesto. finerd vende complejidad («obsessive», «nerd»); Homecoming vende simpleza.

## 2. Empresa, país, lanzamiento, plataformas, tamaño

- **Finerd Inc.**, file number 10064820, dirección 1111 Oakfield Dr NUM 115E PMB F1458, Brandon, FL 33511. [V términos y privacidad] Teléfono +1 813-588-0898, correo rad@finerd.ai. [V Play]
  - «PMB» es un buzón privado (dirección postal, no oficina). [I]
  - Términos regidos por la ley de **Delaware**. [V] El número de 8 cifras parece de Delaware. [I]
- **Equipo ucraniano y antecesora Saldo: confirmado.**
  - La web tiene la página `finerd.ai/saldo-migration`, en ucraniano: «Чому Saldo не оновлюється? Тому що ми будували finerd» = «¿Por qué Saldo no se actualiza? Porque estábamos construyendo finerd». También «Експортуйте дані з Saldo в finerd» (exportá tus datos de Saldo a finerd). [V]
  - El código de la web trae `SALDO_EXPORT_URL = https://app.saldoapps.com/finerd-export` y una fuente de tráfico `site_saldo_migration`. [V]
  - En Play, finerd le contesta a un usuario: «Finerd — окремий продукт, а не Saldo» (finerd es un producto aparte, no Saldo). [V]
  - Los términos excluyen a quien «support[s] aggression against Ukraine» y a residentes de Rusia y Bielorrusia. [V]
  - Prensa: fundador Radomir Novkovich; Saldo Apps fundada en 2020 (Novkovich y Michael Popchuk); FRACTAL invirtió USD 1 M (nota del 8 oct 2025); el desarrollo empezó a inicios de 2025; Saldo sigue gratis para Ucrania. [R vestbee, scroll.media, inventure, mezha; todos bloqueados]
- **Fecha de lanzamiento: no exacta.**
  - La política de privacidad rige desde el 13 jul 2025. [V]
  - La historia visible en la App Store empieza en la 1.7.1 (8 jun 2026), pero la lista está cortada. [V]
  - Hay reseñas de usuarios de Saldo desde el 28 may 2026 (App Store de Ucrania) y el 15 jun 2026 (Play). [V]
  - [I] Pública en iPhone a más tardar a fines de mayo de 2026; antes, no se sabe. [NV]
- **Plataformas:** iPhone con iOS 26 o más; Mac con M1 y macOS 26; visionOS 26 [V App Store]; Android [V Play]; «Повноцінна веб-версія» (versión web completa) [V saldo-migration].
- **Tamaño:** 1,2 GB en iPhone. [V] El tamaño del equipo no aparece. [NV]
  - En empleos hay una sola vacante, «Head of Organic Growth», «Fully remote», con esta frase: «Organic is the only marketing we plan to run». [V careers]

## 3. Países y bancos; Costa Rica

- App Store: «picks the best one for each bank and brokerage in the US, Canada, the UK, Norway and the EU». [V]
- Play: «Works with banks in the US, Europe, Canada and Ukraine». [V]
- Proveedores [V monarch-vs-finerd]: Plaid (EE. UU.), Flinks (Canadá), SaltEdge («covers banks across the EU and UK»), Vezgo (cripto).
- Pricing [V]: «Connect Monobank» en Free; «Connect PrivatBank», bancos de la UE, EE. UU. y Canadá, y cripto en Pro.
- Si el banco no conecta: importar estados de cuenta, o que la IA agregue movimientos por MCP. [V]
- **Costa Rica:**
  - **Sí está** en la App Store de Costa Rica como «finerd: Control de Gastos», con la ficha en español de tú («puedes», «Di qué compraste»), Full Nerd a USD 14.99 y 0 calificaciones. [V apps.apple.com/cr]
  - **Ningún banco de Costa Rica** aparece en sus páginas. «Costa Rica» solo sale en una lista genérica de países dentro del código de la web. [V]
  - Salt Edge dice tener 5 países en América, con México entre ellos. [R] Que alguno sea Costa Rica: [NV]. Igual finerd no ofrece Salt Edge fuera de UE y RU. [V]
  - [I] Un tico podría usar finerd solo a mano, con estados de cuenta, o con el atajo de Apple Pay, que no depende del banco.
  - Apple Pay en Costa Rica: BAC, BCR, Promerica y Scotiabank desde nov 2021; BN desde nov 2023; Davivienda antes de dic 2024; Popular desde jun 2025 (ver A4). [V A4]
  - Que el atajo de finerd lea bien las notificaciones de bancos ticos: no comprobado en iPhone. [NV]

## 4. Precio y qué va en cada plan

- **Precio** [V]:
  - App Store EE. UU.: compra «Full Nerd $14.99».
  - App Store CR: «Full Nerd USD 14.99».
  - App Store Canadá: «$19.99» (CAD).
  - App Store Ucrania: «4,99 USD». Calza con los «200 грн» al mes que citan las reseñas. [I]
  - La página de pricing carga el monto con JavaScript desde `api.finerd.ai` (bloqueado). El valor por defecto del código es `price:14.99`, `trialDays:34`, `businessPrice:{planPrice:29.99,memberSeatPrice:9.99}`. [V código]
  - Monarch-vs-finerd dice «$14.99/month for the personal plan… business space is a separate $29.99/month». Más arriba, en esa misma página, dice «Available as a separate business space at $50/mo». Hay contradicción. [V]
- **Prueba:** «Free for the first 34 days of every new account». Después pasa a Free y conserva los datos. «No — finerd is monthly only.» [V pricing]
- Reembolso si se pide dentro de 30 días del primer pago. [V términos]
- **Free** [V pricing]: «Set budgets & analyze spending», «Connect Monobank», «Know who owes what».
  - La 1.21.0 (8 set 2026) agregó: «accounts, transactions, budgets, reports and CheckPie are available without a subscription». [V]
- **Pro** [V pricing]:
  - bancos (PrivatBank, UE, EE. UU., Canadá) y cripto;
  - **«Auto-get Apple Pay payments»**;
  - «See what's inside online purchases», «Turn receipts into transactions», «Catch unwanted subscriptions»;
  - «See how much you'll have in 10 years», «Ask Claude and ChatGPT about your money»;
  - «Manage money together» («Partner access is free») y «Manage money with Telegram Bot».
  - La 1.21.0 lo confirma: «Pro adds Financial Plan, family finances, email bills, Apple Pay tracking, AI and more». [V]
  - Siri también es Pro: «Ask finerd with Siri… Available with Pro» (1.25.0). [V]
- **Business:** espacio aparte, con sus propias categorías y reportes, compañeros de trabajo y dinero separado del personal. [V]

## 5. Historia de versiones y automatizaciones

**Corrección al encargo.** En la página de la App Store, el texto de cada versión va antes de su número y su fecha. Lo leí en el HTML, bloque por bloque. [V]

| Versión | Fecha | Qué dice, en inglés textual |
|---|---|---|
| 1.25.0 | 3 oct 2026 | 29 idiomas, Sign in with Apple/Google, «Ask finerd with Siri. Say "Siri, ask finerd"… Available with Pro.» |
| 1.24.0 | 26 sep 2026 | «On iOS 27, payments tracked through Apple Pay and bank notifications are now sent directly to finerd instead of going through email. If you've already set this up, reinstall the shortcut from More → Apple Wallet.» También: «finerd in Spotlight and Visual Intelligence on iOS 27… Point your camera at a receipt to add the purchase». |
| 1.23.0 | 17 sep 2026 | «Automatic payment tracking is easier to set up on iOS 27. Install a ready-made shortcut instead of building one step by step. Payment tracking now works with bank notifications too, not just Apple Pay.» |
| 1.22.1 | 15 sep 2026 | «Updated for iOS 27» |
| 1.22.0 | 12 sep 2026 | «track banks we don't support yet through Apple Wallet» |
| 1.21.0 | 8 sep 2026 | Plan Free; «Pro adds… Apple Pay tracking» |
| 1.16.0 | 5 ago 2026 | «Create expense and Scan bill buttons for Control Center, your Lock Screen, or the Action button» |
| 1.14.0 | 28 jul 2026 | «Apple Pay tracking — pay with Apple Pay and log every payment in finerd automatically. Set it up in More.» |
| 1.8.0 | 9 jun 2026 | «finerd in your Share Sheet — share a receipt photo… we'll recognize the bill» |

- La 1.23.1 (19 set) y la 1.23.2 (23 set) solo traen arreglos genéricos. [V]
- Android, «What's new» en Play (actualizada el 2 oct 2026): «Google Wallet: transactions are now created automatically from Google Wallet payment notifications». [V]

**Qué dice esto del mecanismo:**

- [V] Hay un **atajo** («shortcut») que se instala desde «More → Apple Wallet».
  - Antes de iOS 27, los pagos «going through email»: pasaban por correo.
  - Desde iOS 27 van «directly to finerd».
  - Con iOS 27, el atajo también toma «bank notifications».
- [V] finerd tiene una dirección de correo privada para reenviarle recibos («forward individual receipts to a private finerd email address»). [monarch-vs-finerd]
- [V] La página data-and-ai lista «Raw bank email / SMS — the message, exactly as received — Message recognition — Whole message parsed». El texto crudo del aviso va al servidor y a OpenAI.
- [I] Lo más probable:
  - iOS 26 (finerd no corre en versiones anteriores): una automatización de Atajos con el disparador «Transacción» de Wallet (existe desde iOS 17 [R]) arma un correo con comercio y monto, y lo manda a esa dirección privada.
  - iOS 27: la app expone una acción propia para Atajos (App Intent) que recibe el dato sin correo. Por eso hay que reinstalar el atajo.
  - Siri, Spotlight, Visual Intelligence y los botones del Centro de control también apuntan a App Intents.
  - Que el disparador de notificaciones del banco sea algo nuevo de iOS 27: [NV]. Aquí no pude abrir la documentación de Atajos de Apple (support.apple.com bloqueado).
- [I] En Android es más simple: leen la notificación de Google Wallet (permiso de acceso a notificaciones). [NV]
- [I] Para una PWA como Homecoming: no puede ofrecer una acción de App Intents. El camino viejo no le sirve tal cual: el atajo con URL abre Safari, que guarda los datos aparte de la app instalada (refutado el 28 set, `2026-09-28/verificacion/1-captura.md`); el correo exige un servidor que lea los montos, contra 6j. Lo que sí queda está en A2. No comprobado en iPhone.

## 6. Privacidad: qué sale del teléfono

- data-and-ai lo dice de frente: «some data leaves your device». [V]
  - **A quién:** «Sent over OpenAI's public API. We also mirror requests to Langfuse (US)».
  - **Anonimización:** «We run no anonymization step, but we never send direct identifiers like your name or email».
  - **Entrenamiento:** «OpenAI doesn't train on API data». **Retención:** OpenAI hasta 30 días.
  - «One shared API for everyone… requests carry no user ID».
- **Siempre que un movimiento pasa por la IA** (no todos: los comercios conocidos usan tus categorías anteriores sin IA): descripción (puede llevar nombres de personas o del patrono), nota privada, monto, fecha, etiquetas, MCC, moneda, algunos movimientos parecidos del historial, y la lista de categorías y cuentas (con nombres de personas que deben). [V]
- **Si se usa la función:** el correo entero con adjuntos («The ENTIRE message is handed to the AI… This is the widest data we send»), la foto o PDF del recibo, el texto crudo del correo o SMS del banco, el audio de voz en vivo, y las primeras 120 y últimas 20 filas de un CSV. [V]
- **Security** [V]:
  - credenciales del banco solo en las pantallas de Plaid o Salt Edge; acceso de solo lectura;
  - HTTPS en tránsito y cifrado de Azure en reposo;
  - «Why no end-to-end encryption? End-to-end encryption would block key features like automatic syncing, background updates, and insights»;
  - 2FA «Coming soon»; respaldos guardados «up to 3 years»;
  - «Do we sell your data? No.»
- **Contradicciones** [V]:
  - La política de privacidad lista «Two-factor authentication» como medida técnica; security dice que viene.
  - La página del agente dice «Deleted data is not stored anywhere and cannot be restored»; security dice respaldos hasta 3 años.
- Privacidad [V]: «We track your activity on the other websites and applications… To understand how you found FINERD» (con consentimiento). También pide la lista de contactos.
- Etiqueta de privacidad de la App Store, ligado a vos [V]: datos financieros, contacto, contactos, «Emails or Text Messages», fotos, identificadores, uso y diagnóstico.
- Play [V]: «This app may share these data types with third parties: Messages, Photos and videos and 3 others».
- Otra salida, fuera de la lista de data-and-ai: si el usuario conecta un asistente por MCP, sus datos van también a los servidores de ese asistente. El blog (17 set) promueve hacerlo cada semana, sin abrir la app. [V] blog · [I] lo que implica.
- [I] Contraste con Homecoming: allá todo vive en el teléfono y el respaldo va cifrado de punta a punta (spec 6j). finerd eligió lo opuesto, y lo justifica.

## 7. Términos: ¿prohíben copiar ideas?

- «What we own» [V] protege, como «Content»: software, textos, documentación, «design of and 'look and feel,' layout», fotos, gráficos, «design and functions», marcas, logos, «slogans and taglines».
  - Invoca «copyright, trademark, trade-dress».
- La licencia al **usuario** prohíbe [V]:
  - «copy, decompile, disassemble, translate, or reverse engineer»;
  - «"scrape" or "crawl" any web pages»;
  - **«use or copy any information, Content, or data obtained from the FINERD to provide any service that competes with our own»**.
- [I] Esa última cláusula ata a quien acepta los términos, o sea a quien se registra y usa la app. Es otra razón para no crear cuenta ni instalarla para investigar. Bajar páginas públicas con un script choca con el «no scrape» si se toma como usuario. Lo usé solo para leer, sin cuenta.
- [I] Copiar la **idea** («los pagos de Apple Pay se anotan solos») no es copiar código ni marca. En EE. UU., el derecho de autor no protege ideas ni métodos (17 U.S.C. §102(b)). Esto es conocimiento general, no consejo legal. Cualquier duda va al abogado que ya está en los pendientes.
- **Lo que no se toca:**
  - marcas «finerd», «CheckPie», «money nerd mode» y «Full Nerd»;
  - sus textos (la ficha, los mensajes de versión);
  - sus íconos e imágenes;
  - su código;
  - y no imitar su «look and feel».
- Jurisdicción: Delaware; reclamos en 1 año. [V]

## 8. Idiomas

- App Store: «English and 28 more» = 29 idiomas. [V] Lista textual: English, Catalan, Croatian, Czech, Danish, Dutch, Finnish, French, German, Greek, Hungarian, Indonesian, Italian, Japanese, Korean, Malay, Norwegian Bokmål, Polish, Portuguese, Romanian, Simplified Chinese, Slovak, Spanish, Swedish, Thai, Traditional Chinese, Turkish, Ukrainian, Vietnamese.
- En la nota de la 1.25.0: «finerd is now available in 20 additional languages, including Dutch, Swedish, Turkish, Japanese, Korean, and Chinese — 29 languages in total.» [V] O sea, hasta el 3 oct 2026 eran 9.
- No hay ruso. [V] Calza con la postura de sus términos. [I]
- Solo un español («Spanish»), sin variante latina. La ficha de CR usa tú. [V]
- La web solo viene en EN y UA. [V]
- Cómo traducen 20 idiomas de un golpe: no lo dicen, tampoco en su blog (leído el 6 oct). [NV] [I] Probablemente con traducción automática o IA. Apoyo indirecto: en el blog, una entrada salió en 24 idiomas en dos días, en tandas con 41–42 s entre una y otra y con errores de letra [V]; eso es el blog, no la app [I].

## 9. Reseñas y tamaño real

- **Play:** 500+ descargas, 43 reseñas, promedio 3,05. [V] Las que se ven, en ucraniano (traducción mía):
  - ★5 (31 jul 2026): «En general no está mal; algunas cosas quedaron menos cómodas (elegir categoría de la lista completa, "comercio desconocido" en vez de categoría)». Elogia: categorías automáticas «mucho mejores que antes», más integraciones, escanear recibos, calculadora integrada. «Los 200 grn al mes me parecen justificados». Pide más gráficos, mejor pronóstico y widgets de presupuesto.
  - ★1 (30 jun 2026): «Vuelvan a darle soporte a Saldo… o pongan una compra única. Las ventajas abstractas de finerd no valen 200 grn, y la versión gratis no se puede usar». «**UX horrible para crear una transacción**, no quiero pasar por un montón de pantallas». No quiere ver una lista de «comercios desconocidos».
    - finerd responde: «Finerd es un producto aparte, no Saldo».
  - ★4 (30 jun 2026): agradece Saldo («en 3 años se volvió parte de mis finanzas»). Pide un «**paywall menos agresivo**»: una parte gratis básica y una de pago avanzada.
    - finerd responde: «Finerd integra IA a fondo, por eso no podemos hacerlo totalmente gratis».
  - ★1: «Usé Saldo 2 años. finerd me atrajo, pero ¿200 grn al mes por esto? Avísenme cuando cierren Saldo».
  - ★3: «La app nueva no tiene nada que ver con Saldo, que era muy cómodo… Si se puede, liberen el código de Saldo antes de que desaparezca».
- **App Store** [V]: EE. UU. 1 calificación (5,0), sin reseñas escritas visibles; CR 0.
- **Lo que critican:** precio y paywall, crear un movimiento a mano (muchas pantallas), «comercio desconocido» en vez de categoría, pérdida de la simpleza de Saldo.
- **Lo que elogian:** categorías automáticas, integraciones, escaneo de recibos.
- [I] El producto real es chico: menos de mil instalaciones en Android; en iPhone, casi todo en Ucrania (71 calificaciones, puesto 174 en Finanzas). Su base son usuarios de Saldo en Ucrania. Saldo tuvo 75k+ descargas en Play. [R] La web, en cambio, apunta al mercado de EE. UU. (se compara con Monarch). Su blog también es chico: 39 entradas, la última del 17 set, y 50 vistas en total al 6 oct según el contador de Wix. [V] Las entradas en inglés hablan de EE. UU. (401(k), ssa.gov); las traducciones citan las pensiones de países de la UE (España, Italia, Países Bajos, Suecia y otros). [V]
- [I] Lección para Homecoming: los usuarios castigaron que crear un movimiento tome muchas pantallas y que la app se haya vuelto más compleja. Eso confirma la regla de la simpleza.

## 10. MCP e IA: «finerd in Claude/ChatGPT»

- «Finerd works as a remote MCP server — connect it once, then ask your AI assistant about spending, edit transactions, generate reports». [V mcp]
- Clientes: Claude (Claude.ai, Desktop, Code), ChatGPT (conector propio en modo desarrollador) y Antigravity CLI («formerly Gemini CLI»). [V]
- URL `https://api.finerd.ai/mcp`, con OAuth 2.1 + PKCE, RFC 7591 y RFC 8414. Acceso de solo lectura o de lectura y escritura, a elección; tokens de 30 días. [V]
- Página «agent»: «Your AI is smart, but it doesn't know your money… finerd plugs your finances into it», «with every figure computed by finerd». [V]
  - Ejemplos: «When can I stop working?», «Laid off tomorrow. How long?», «Roast my spending. Be brutal.» [V]
- Monarch-vs-finerd justifica no tener un chat propio: con MCP, el usuario recibe el modelo nuevo apenas su cliente lo adopta. [V]
- El blog de la empresa (17 set 2026) lo muestra en uso, con escritura: un asistente externo programado lee cada lunes movimientos, presupuestos, reportes y pagos recurrentes, y escribe el presupuesto del mes siguiente («I don't open the app to do this anymore»). [V] blog, marketing.
- Es parte de Pro («Ask Claude and ChatGPT about your money»). [V]
- [I] Para Homecoming no aplica: no hay servidor con datos del usuario. Sería contrario al modelo local y cifrado.

## Imágenes

No guardé imágenes para este informe. Para estos hechos bastaban el texto y las fuentes; así no se arriesga copiar el material de finerd.

## Fuentes evaluadas

1. **finerd.ai (inicio)**, `finerd-home.html`. Web del fabricante. Sesgo: marketing. Primaria para lo que dicen de sí. Abierta (copia local).
2. **finerd.ai/pricing**. Fabricante. Primaria. Abierta. Los montos se cargan con JS; usé el valor por defecto del código (`chunks/6053-*.js`, bajado de finerd.ai). Puede no ser el precio vivo de cada región.
3. **finerd.ai/security**. Fabricante, sesgo a tranquilizar. Primaria. Abierta.
4. **finerd.ai/data-and-ai**. Fabricante. Primaria y muy franca, rara en el sector. Abierta.
5. **finerd.ai/agent** y **/mcp**. Fabricante, marketing de IA. Primarias. Abiertas.
6. **finerd.ai/monarch-vs-finerd**. Fabricante comparándose con su rival. Sesgo fuerte a favor propio. Primaria sobre finerd; no confiable sobre Monarch. Abierta. Tiene una contradicción interna en el precio Business.
7. **finerd.ai/privacy-policy** y **/terms-of-use**. Documentos legales del fabricante (13 jul 2025). Primarias. Abiertas.
8. **finerd.ai/saldo-migration** y **/careers**. Fabricante. Primarias. Las bajé hoy con curl.
9. **App Store EE. UU.** (id6743011710). Apple, con textos del desarrollador. Primaria para precio, versiones, tamaño, idiomas y calificaciones. Abierta (copia local).
10. **App Store CR, Canadá y Ucrania**. Misma fuente, otras tiendas. Primarias. Bajadas hoy con curl. Ucrania: 71 calificaciones, 3,6, puesto 174 en Finanzas, reseñas desde el 28 may 2026.
11. **Google Play** (com.finerd.app). Google, con textos del desarrollador y reseñas de usuarios. Primaria. Abierta (copia local). Las reseñas son pocas y de usuarios de Saldo enojados por la migración (sesgo de selección).
12. **Prensa: vestbee, scroll.media, inventure, mezha.ua.** Medios de startups ucranianos y europeos, en general notas de prensa de FRACTAL (sesgo promocional). No primarias para mí. Solo leí el resumen del buscador (los hosts dieron 403).
13. **LinkedIn y Crunchbase** (Novkovich). Perfiles que llena el interesado. Solo vi el título en el buscador.
14. **Salt Edge, coverage**. Proveedor. Solo vi el resumen del buscador.
15. **Apple Pay en Costa Rica** (apple.com/la, support.apple.com, delfino.cr, crhoy). Apple es primaria, pero está bloqueada. Solo vi el resumen.
16. **blog.finerd.ai** (6 entradas visibles, feed RSS, mapas del sitio y la lista de las 39 entradas que pide la misma página). Blog de la empresa: marketing en primera persona, sin autor con nombre. Primaria para lo que publican; no toca automatizaciones, privacidad ni precios. Abierto el 6 oct. Ver `C1-blog-finerd-verificado.md`.

## Hosts bloqueados

- `api.finerd.ai` (precio vivo por región), con curl: 403 del proxy.
- `www.apple.com` (bancos de Apple Pay en CR) y `support.apple.com` (Atajos, países de Apple Pay).
- `www.vestbee.com`, `scroll.media`, `inventure.com.ua`, `mezha.ua` (prensa sobre la empresa).
- `app.finerd.ai` (403 el 6 oct). `blog.finerd.ai` abrió el 6 oct: ver `C1-blog-finerd-verificado.md`. Su página «What's New» no carga porque el contenido viene de `static.parastorage.com` y `siteassets.parastorage.com` (403).
- No intenté rodear ninguno.

## Lo que no sé

- Fecha exacta del primer lanzamiento público de finerd y tamaño del equipo.
- Precio vivo por región en la web (la API está bloqueada). El de la App Store sí lo vi.
- Cómo arma por dentro el atajo de iOS el correo o la llamada directa. Si en iOS 27 el disparador de notificaciones del banco es de Apple o de finerd. Si funciona con bancos de Costa Rica. No comprobado en iPhone.
- Si Salt Edge cubre algún banco de Costa Rica (finerd no lo ofrece de todas formas).
- Cómo traducen 29 idiomas, y si los revisan personas.
- Cuántas cuentas activas o pagas tiene. Solo hay descargas y reseñas.
- Si el precio Business real es 29,99 o 50 al mes.

## Cómo llegué aquí

- **Supuestos:** que las páginas guardadas en el scratchpad son las vigentes (son de hoy); que el valor por defecto del JS de pricing refleja el precio de EE. UU. (calza con la App Store de EE. UU.: 14,99).
- **Qué pesé más:** lo que el fabricante publica (web, tiendas, legales) sobre la prensa. Las tiendas, sobre la web, para el precio. El HTML crudo, sobre el texto sin etiquetas, para ubicar cada nota en su versión. Así encontré que el encargo tenía las versiones corridas (1.23.0 y 1.24.0, no 1.23.1 y 1.25.0).
- **Dudas:** el mecanismo del atajo es inferencia. El «going through email» y la dirección privada de reenvío lo hacen probable, pero no lo vi. La traducción del ucraniano es mía: el sentido está bien, la letra puede variar.
- **Sesgos posibles:** buscar diferencias con Homecoming (simpleza, local) puede hacerme exagerar lo «complejo» de finerd. Las reseñas de Play vienen casi todas de usuarios de Saldo molestos, así que no representan a un usuario nuevo de EE. UU. Sobre lo legal no soy abogado.
- **Skills:** no cargué ninguno. Era un informe en Markdown escrito en una ruta fija, sin artefacto ni gráfico; ningún skill de la lista aplicaba.
- **Revisión independiente:** este informe no pasó por `revisor-entrega`. Le toca a quien cierre el workflow.
