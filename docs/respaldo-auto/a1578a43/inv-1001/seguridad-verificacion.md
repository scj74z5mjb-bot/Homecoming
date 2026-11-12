# Verificación escéptica: «Protección de datos al nivel de las grandes fintech» (informes A y B)

Fecha: 2026-09-28/29 · Escéptico · Informes revisados: `seguridad-A.md` (técnico) y `seguridad-B.md` (ley y confianza).

**Regla usada:** si dudé, queda refutada o «no pude verificar». Abrí de nuevo con `leer.py` las fuentes que deciden algo (precios, compatibilidad, OWASP, Apple, La Nación, Delfino, CFPB, Wikipedia de casos). Para algunas notas de Delfino y La Nación que el investigador ya había bajado (HTTP 200 en su caché) reabrí dos y las demás las leí en su caché; lo digo en cada caso. Medí yo mismo tamaños de bibliotecas (npm + esbuild) y revisé el código de la app.

**Límite:** el proxy bloquea el texto oficial de la Ley 8968 y su reglamento (SCIJ, MICITT, PRODHAB, OEA, WIPO, archive.org, bufetes internacionales: todos «ERROR»), bugs.webkit.org, support.apple.com, support.google.com, gdpr-info.eu y sec.gov. El buscador ya había gastado su cupo (200 de 200), así que no pude buscar evidencia nueva por buscador: solo abrir direcciones conocidas.

---

## Veredicto en 12 líneas

1. **Los datos técnicos duros aguantan.** Precios de Cloudflare y Supabase, cifras de OWASP, soporte de WebCrypto en Safari, la regla de 7 días de Safari y la anunciada PRF de passkeys: confirmados en la fuente.
2. **Dos cifras de tamaño están mal medidas.** `age-encryption` no pesa 93 KB: con sus dependencias, minificado, pesa **~146 KB** (54 KB con gzip). `libsodium-wrappers` no pesa 550 KB: el paquete útil minificado pesa **~424 KB** (151 KB con gzip). La conclusión («Argon2 suma cientos de KB») se sostiene; las cifras no.
3. **El costo «US$5 al mes» está incompleto.** Falta el servicio de correo para mandar códigos de entrada. Supabase dice que su correo incluido «no es para producción»; Cloudflare no trae cuentas. Es otro proveedor, otra cuenta que blindar y otro costo.
4. **La invitación de pareja por WhatsApp con el secreto después del `#` probablemente no funciona en iPhone con la app instalada.** El enlace se abre en Safari, y Safari tiene su propio almacenamiento, separado del de la app instalada. El secreto cae en la copia equivocada. El caso principal (iPhone) queda roto tal como está diseñado.
5. **X25519 exige iOS 17.** Los iPhone que se quedaron en iOS 16 no lo tienen. ECDH P-256 sí existe en Safari desde hace años y hace lo mismo.
6. **«Punta a punta protege más y cuesta menos» es falso en lo que cuesta.** Apple (Protección Avanzada), Actual Budget y WhatsApp (respaldos) lo ofrecen **como opción, apagado por defecto**. Las empresas grandes de consumo masivo no lo imponen, justamente porque la gente pierde la clave. Para gente sin educación financiera ni digital, una «clave de rescate impresa» choca con la simpleza.
7. **La CSP no es «agregar una cabecera».** `index.html` tiene un solo `<script>` en línea y no hay paso de construcción. Una CSP útil exige el hash del script, que cambia en cada versión (como el caché de `sw.js`), o `'unsafe-inline'`, que anula la protección que se buscaba.
8. **La unión «por registro» al sincronizar pide cambiar el modelo de datos.** Hoy los registros tienen `id` pero ninguno tiene fecha de cambio. Eso toca el spec §2 («Un solo modelo de datos»), así que pasa por la regla 1.
9. **Lo legal tico sigue sin fuente primaria.** Las multas (5 a 30 salarios base, ₡2.311.000 a ₡13.866.000) y la falta gravísima con datos sensibles sí están confirmadas en La Nación, en boca de la directora de la PRODHAB. Hay pista indirecta de que lo financiero es «sensible»: la directora llamó así a datos confidenciales de Hacienda. Pero ni «condición socioeconómica», ni los 5 días hábiles, ni la inscripción, ni el «proveedor tecnológico» los pude leer en la ley o el reglamento.
10. **El texto de promesa propuesto en B (H21) se contradice con A.** Dice «Lo que sí vemos: tu correo, cuándo abriste la cuenta y si pagaste PRO. **Nada más.**». A (tabla 3.4) dice que el servidor también ve IP, cuándo sincronizás, tamaño del paquete y cuántos hay en el hogar. Y «nosotros no los podemos leer» choca con A §2.4: en una app web, quien publica el código podría publicar uno que lea. Así no se puede usar.
11. **«Constituir una sociedad… lo piden Apple 5.1.1(ix)» no aplica a una PWA.** Las reglas de Apple solo cuentan si hay app en la App Store. La sociedad puede convenir por responsabilidad, pero eso lo decide un abogado, no Apple.
12. **Ojo con el proyecto 23.097.** La ficha de Delfino dice «Aprobado en primer debate» (14/10/2024) y retrotraído (17/10/2024). Pero se presentó el 9 de mayo de 2022, y los proyectos vencen a los 4 años si no les dan prórroga (plazo cuatrienal, mayo de 2026). No pude confirmar si sigue vivo.

---

## Informe A: afirmación por afirmación

| # | Afirmación de A | Veredicto | Evidencia (qué abrí) |
|---|---|---|---|
| A1 | Cloudflare Workers Paid: mínimo US$5 al mes, 10 millones de peticiones, 30 millones de ms de CPU, US$0,30 por millón extra; sin cobro de salida | **Confirmada** | `cloudflare-docs/.../workers/platform/pricing.mdx` (GitHub, abierto hoy): «minimum charge of $5 USD per month», «10 million included… +$0.30», «30 million CPU milliseconds», «no additional charges for data transfer (egress)» |
| A2 | R2: 10 GB gratis, US$0,015 por GB-mes, escrituras US$4,50 y lecturas US$0,36 por millón, salida gratis | **Confirmada** | `r2/pricing.mdx` (abierto): tabla exacta. 15 GB ≈ US$0,08 extra: la cuenta cuadra |
| A3 | «Cloudflare US$5 es el costo del servidor» | **Refutada (incompleta)** | Cloudflare no trae cuentas (lo dice A). Para mandar un código por correo hace falta otro proveedor de correo, con su costo, su cuenta y su lugar en la lista de proveedores. No está en la cuenta |
| A4 | Supabase gratis: 2 proyectos, 500 MB, 1 GB de archivos, 5 GB de salida, 50.000 usuarios activos; se pausa tras 1 semana; Pro US$25 | **Confirmada** | `billing-on-supabase.mdx` y `packages/shared-data/plans.ts` (abiertos): `priceMonthly: 25`; «Free projects are paused after 1 week of inactivity» |
| A5 | Supabase «trae correo con código» | **Refutada como lista para usar** | `auth-smtp.mdx` (abierto): el servidor de correo incluido «is not meant for production use», solo manda a miembros del equipo y tiene límites por hora. Hace falta SMTP propio: otro proveedor |
| A6 | Supabase: passkeys «experimentales» | **No pude verificar** | La doc de MFA (abierta) solo nombra TOTP y teléfono. No encontré la página de passkeys |
| A7 | OWASP: Argon2id 19 MiB, t=2, p=1; si no, scrypt; con FIPS, PBKDF2-HMAC-SHA256 ≥ 600.000 | **Confirmada** | `Password_Storage_Cheat_Sheet.md` (abierto), líneas textuales |
| A8 | AES-GCM y `wrapKey` en Safari 7+ | **Confirmada con corrección** | MDN BCD (abierto): SubtleCrypto **sin prefijo desde Safari 11**; de la 7 a la 11.1 era `webkitSubtle`. En la práctica da igual (todo iPhone actual lo tiene) |
| A9 | PBKDF2 en Safari 11+ | **Confirmada** | MDN BCD: `deriveKey … pbkdf2` Safari 11 |
| A10 | X25519/Ed25519 en Safari 17+ | **Confirmada**, con consecuencia que A no dice | MDN BCD: X25519 Safari 17, Chrome 133. **Consecuencia:** quien se quedó en iOS 16 no puede. Que iOS 17 dejó afuera al iPhone 8 y al X es memoria mía, no lo abrí (**plausible**). ECDH P-256 sirve igual y es más viejo |
| A11 | Passkey PRF: WebKit la anunció en Safari 18; MDN la marca como no soportada en `get()` | **Confirmada (la contradicción es real)** | Blog de WebKit, Safari 18.0 (abierto): «adds support for the WebAuthn prf extension… for the encryption of user data». MDN BCD (abierto): `create…prf` Safari 18, `get…prf` `version_added: false` (bug 259934). No pude abrir el bug. Si funciona dentro de la app instalada: **no pude verificar** |
| A12 | Llaves no exportables: «no se pueden leer ni con código malicioso que corra después; solo se pueden usar» | **Confirmada con matiz importante** | Es cierto que no se pueden exportar. Pero un código malicioso sí puede **usarlas** para descifrar el plan y mandarlo afuera. Protegen la llave, no los datos. A lo reconoce en §2.4 y §4.4; en la tabla 2.1 suena más fuerte de lo que es |
| A13 | Safari borra lo guardado tras 7 días de uso de Safari sin abrir el sitio; las apps instaladas tienen su propio contador | **Confirmada** | Blog de WebKit 2020 (abierto), cita: «Web applications added to the home screen are not part of Safari and thus have their own counter… We do not expect… to have its website data deleted» |
| A14 | `persist()` se concede «según heurísticas como si está abierta como app de pantalla de inicio» | **Confirmada** | Blog de WebKit 2023 (abierto), textual. Revisé `app/index.html`: hoy **no** llama a `persist()` |
| A15 | `libsodium-wrappers` ~550 KB | **Refutada (cifra)**; se sostiene la conclusión | npm: 550.010 bytes es el paquete **desempacado** (casi todo tipos `.d.ts`) y **sin** la dependencia `libsodium`, que es la que trabaja. Lo empaqueté con esbuild: **~424 KB** minificado, **~151 KB** con gzip |
| A16 | `age-encryption` ~93 KB | **Refutada** | 93.266 bytes es el paquete desempacado **sin sus 5 dependencias** (`@noble/curves`, `hashes`, `ciphers`, `post-quantum`, `@scure/base`). Empaquetado: **~146 KB** minificado, **~54 KB** con gzip. Además `age` usa scrypt para claves, no PBKDF2: «usar age como modelo» y «PBKDF2 nativo, cero bytes» no son lo mismo |
| A17 | `index.html` no carga scripts externos ni hace `fetch` | **Confirmada** | `grep`: 0 `fetch(` en `index.html`, un solo `<script>` en línea, ningún `src` externo (el único URL es el espacio de nombres de SVG). `sw.js` sí usa `fetch` (es el caché, normal) |
| A18 | `netlify.toml` no define cabeceras | **Confirmada** | Solo `[build]` con `publish = "app"` |
| A19 | «Agregar una CSP» | **Plausible, pero cuesta más de lo que parece** | Con un solo `<script>` en línea y sin paso de construcción, la CSP necesita el hash SHA-256 de ese script, y cambia **en cada versión** (un paso más, como subir el caché de `sw.js`), o `'unsafe-inline'`, que deja pasar justo la inyección que se quería frenar. Además hay 45 `style=` en línea |
| A20 | «Juntar por registro (cada deuda, pago o gasto tiene su id y su fecha de cambio)» | **Refutada como descripción de lo que hay** | Los registros tienen `id:uid()`, pero ningún campo de fecha de cambio (`grep`: 0). Hay que cambiar el modelo de datos (spec §2) y probar la migración. Todo el estado vive en `localStorage` bajo una sola llave |
| A21 | El plan pesa 1.362 bytes con `sample()` | **No pude verificar** (no lo medí de nuevo) | No decide nada: da igual si son 1,4 KB o 50 KB |
| A22 | LastPass: computadora personal de un ingeniero por Plex sin actualizar; URLs sin cifrar; multa de la ICO £1.228.283 (nov. 2025); arreglo de US$24,5 millones | **Confirmada** | Wikipedia (abierta), cita la decisión de la ICO. «Pocas iteraciones de PBKDF2»: **no pude verificar** (no está en esa página) |
| A23 | Monzo 2019: ~480.000 PINs en registros | **Confirmada** | Wikipedia «Monzo» (abierta). Detalle útil: los PINs iban **en la dirección (query string)** y por eso quedaron en los registros. «Seis meses» y «~100 ingenieros»: no pude verificar |
| A24 | Revolut 2022: 50.150 clientes, empleado engañado | **Confirmada en lo grueso** | Wikipedia: «over 50,000 customers» (la cifra exacta, no). Dato nuevo: en las referencias aparece un titular de TechCrunch del 12/09/2026, «Revolut confirms customer data breach through fake government requests». Solo vi el título: **plausible** |
| A25 | Cash App: exempleado, 8,2 millones | **No pude verificar** | Wikipedia (abierta) solo da el arreglo de US$15 millones (2024); el exempleado y los 8,2 millones no aparecen. El 8-K de la SEC estaba bloqueado |
| A26 | Firebase 2024 (~900 sitios, 125 millones de registros); Lovable/Supabase 170 de 1.645 | **No pude verificar** | Fuentes bloqueadas (The Register, NVD, blog de Palmer) |
| A27 | Apple ADP: de 14 a 23 categorías; exige clave o contacto de recuperación | **Confirmado en parte** | Wikipedia (abierta): ADP existe desde dic. 2022, **es una opción**, excluye Correo, Contactos y Calendario, y no se activa desde un dispositivo recién agregado. «14 a 23» y lo de la recuperación obligatoria: **no pude verificar** (support.apple.com bloqueado). Dato que A no dice: en el Reino Unido Apple **retiró** ADP en 2025 por una orden del gobierno. El cifrado de punta a punta tampoco blinda contra la ley |
| A28 | Bitwarden: llave simétrica de la organización cerrada con la llave pública RSA de cada miembro | **Confirmada** | White paper en GitHub (abierto). Ojo: el mismo documento describe «Admin Password Reset», donde el administrador puede recuperar la cuenta de un miembro. Es el equivalente de «la pareja como contacto de rescate», con el mismo riesgo de control |
| A29 | Signal SVR2/3: PIN con pocos intentos en hardware; «si hay que elegir, perder el secreto antes que filtrarlo» | **Confirmada** | README de SecureValueRecovery2 (abierto), textual; SGX, Nitro, SEV-SNP |
| A30 | Actual Budget: segunda contraseña opcional; si se olvida, se pierde; los tokens del banco no van cifrados | **Confirmada** | Doc `sync.md` (abierta), textual. Clave: es **opcional** |
| A31 | «La familia 2 protege más que un banco y **cuesta menos**» | **Refutada en «cuesta menos»** | Cuesta menos en servidor, pero más en datos perdidos y en soporte. La evidencia que A mismo reúne: Apple ADP (opción, Wikipedia), Actual (opcional, su doc) y WhatsApp (opcional, plausible) no lo imponen a todo el mundo. Los que sí lo imponen (Signal, 1Password, Bitwarden) tienen un público que eligió seguridad. El de Homecoming no |
| A32 | «Sin segunda contraseña: llave en el teléfono + clave de rescate impresa + pareja» | **Plausible como diseño; choca con las restricciones** | Ver la sección de restricciones. No hay ningún dato de si esta gente guarda una clave de rescate (A lo admite) |
| A33 | Invitación: enlace con secreto después del `#`, por WhatsApp, más 4 palabras comparadas en voz alta | **Refutada para iPhone con la app instalada** | La verificación anterior (`docs/investigacion/2026-09-28/verificacion/1-captura.md`) ya encontró que los enlaces y Atajos abren **Safari, no la app instalada**, y que la app instalada tiene su propio almacenamiento. Fue solo con el resumen del buscador (bug WebKit 181849, que sigo sin poder abrir). Pista nueva que sí abrí: el blog de WebKit sobre iOS 16.4 dice que se puede instalar la misma web app **varias veces con identidades distintas** «para varias cuentas», lo que pide almacenamiento separado. **Plausible fuerte.** Si es así, el secreto llega a la copia de Safari, que además se borra a los 7 días. Salida probable: un código corto que se pega dentro de la app instalada. Probarlo en iPhone antes de diseñar |
| A34 | Avisos: solo sin montos, o que los arme el teléfono | **Confirmada**, más un requisito | Web Push en iPhone solo existe para apps **instaladas** en la pantalla de inicio, desde iOS 16.4 (blog de WebKit, abierto) |
| A35 | SOC 2: de US$25.000 a 60.000; Trail of Bits: de US$30.000 a 150.000 | **No pude verificar** (vendedores, bloqueados) | No cambia la recomendación: A y B coinciden en que no hace falta ahora |
| A36 | AWS KMS US$1 por llave; Firebase Spark y Blaze | **No pude verificar** (bloqueados) | No decide nada |
| A37 | `security.txt` con `Contact` y `Expires` | **No pude verificar** (rfc-editor bloqueado) | Coincide con lo que recuerdo del RFC 9116; bajo riesgo |
| A38 | Ley 8968: aviso en 5 días hábiles | **No pude verificar** | Ver B4 |

## Informe B: afirmación por afirmación

| # | Afirmación de B | Veredicto | Evidencia |
|---|---|---|---|
| B1 | Exp. 23.097: presentado el 9/5/2022, aprobado en primer debate el 14/10/2024, retrotraído el 17/10/2024; no es ley | **Confirmada la ficha; no pude verificar que siga vivo** | Delfino (abierto hoy): fechas exactas. **Duda nueva:** a los 4 años de presentado (mayo de 2026) un proyecto vence si no le aprueban el plazo cuatrienal (regla del Reglamento legislativo, de memoria: **plausible**). La ficha no dice si le dieron prórroga. La Nación del 23/9/2026 habla de la 8968 como «ley actual» (confirmado) |
| B2 | La 8968 (art. 3) define como sensible la «condición socioeconómica» | **No pude verificar** (texto oficial bloqueado en 7 direcciones) | Pista a favor: en La Nación 2022 (abierta) la directora de la PRODHAB llama «datos sensibles» a la información confidencial de Hacienda. Sigue siendo la pregunta número uno para el abogado |
| B3 | Tratar datos sin consentimiento es falta grave (art. 30), gravísima si son sensibles; multas de 5 a 30 salarios base (art. 28) y suspensión de 1 a 6 meses | **Confirmada** | La Nación, 20/4/2022 (abierta), cita a la directora de la PRODHAB, textual |
| B4 | Acceso, corrección y borrado en 5 días hábiles; aviso de filtraciones en 5 días hábiles (reglamento art. 38) | **No pude verificar** | Reglamento bloqueado. La Nación 2026 (abierta) confirma el **deber** de avisar a las personas y a la PRODHAB, pero no el plazo. Recuerdo que el art. 38 cuenta los 5 días desde que **ocurrió** la vulneración, no desde que se conoce; tampoco lo pude abrir. Si es así, es más estricto de lo que dice B. Al abogado |
| B5 | «No hay sanción específica por no avisar; la sanción es por el tratamiento» | **Confirmada** con matiz de atribución | La Nación 2026 (abierta) lo dice, pero en texto de la periodista, no en una cita entre comillas del exdirector |
| B6 | Salario base 2026 ₡462.200 (igual que en 2022) | **Plausible** | No abrí la circular. El enlace que encontró B (BDO) se titula «Poder Judicial fija en ₡462.200 el salario base… para el año 2026». Que se repita cuadra con el congelamiento de salarios públicos (de memoria) |
| B7 | Inscripción solo si se «distribuye, difunde o comercializa»; canon de US$300 | **No pude verificar** | Texto bloqueado. La Nación 2026 (abierta): los burós deben inscribirse y pagan canon según lo que comercializan (coherente). **La cifra de US$300 no la usen**: nadie la confirmó |
| B8 | Pasar datos a un «proveedor de servicios tecnológicos» no es transferencia | **No pude verificar** | Reglamento bloqueado |
| B9 | PRODHAB: le ordenó al TSE (resolución 029-2026); expediente de oficio 425-09-2026; teléfono 2234-0189 | **Confirmada** | Reabrí la nota de Delfino (425-09-2026, 2234-0189). TSE: la leí en la caché del investigador (La Nación, HTTP 200) |
| B10 | Filtración del 13/9/2026: «jarol1488», 374,6 millones de registros salariales; el MICITT confirmó que parte de la muestra es real | **Confirmada** (las cifras son del atacante, como dice B) | Delfino (reabierto) y La Nación 2026 (abierta) |
| B11 | Apple 5.1.1(ix): financieras «deberían» publicarlas una persona jurídica; 3.2.1(viii); 5.1.2(i) «IA de terceros»; 5.1.1(v) borrar la cuenta; 3.1.1; 4.8; versión del 8/6/2026 | **Confirmada** | Guías de Apple (abiertas hoy), textual; «Last Updated: June 8, 2026». Ojo: 3.2.1(viii) dice «**should** be submitted» (debería), no «debe» |
| B12 | «Constituir una sociedad… Lo piden Apple 5.1.1(ix) y la política» | **Refutada como obligación hoy** | Las reglas de Apple solo aplican a una app en la App Store. Homecoming es una PWA. La ley pide identificar al responsable con nombre y dirección, cosa que una persona física también puede hacer. La sociedad puede ser buena idea por responsabilidad: eso es pregunta para el abogado, sin cifra de costo |
| B13 | Apple: «recolectar» = guardarlo de forma legible; «Other Financial Info» incluye deudas; mandar correos de mercadeo es mercadeo | **Confirmada** | App Privacy Details (abierta): «storing it in a readable form», «salary, income, assets, debts», «sending marketing communications directly to your users» |
| B14 | Google: lo cifrado de punta a punta no se declara | **No pude verificar** (ayuda de Google bloqueada) | Además **no aplica** mientras no haya app en Google Play |
| B15 | ATT: el 96 % dijo que no (Flurry, 2021) | **Confirmada que Wikipedia lo dice** | Dato temprano de una firma de publicidad; no lo usen para nada. Una PWA no pasa por ATT |
| B16 | Etiquetas engañosas: Washington Post, «97 %» | **No pude verificar** | Solo resúmenes |
| B17 | Casos: Dwolla US$100.000 (primera sanción de la CFPB por seguridad); Avast US$16,5 M; GoodRx US$1,5 M; Plaid US$58 M; Equifax 147,9 M y parche sin poner; Robinhood 5 M correos y 2 M nombres por engaño telefónico; Coinbase hasta US$400 M por soporte sobornado; Cash App US$15 M; Evolve por LockBit | **Confirmada** (todas) | CFPB (abierto, textual). Wikipedia de cada caso (abiertas hoy). Cash App: el detalle del exempleado **no** aparece (B ya lo marcaba plausible) |
| B18 | GDPR: 72 horas, €20 M o 4 %; LGPD 2 % con tope de R$50 M | **Confirmada** | Wikipedia (caché del investigador, HTTP 200) |
| B19 | GDPR: «pide un representante en la UE si hay tratamiento a gran escala de datos sensibles» | **Refutada (al revés)** | Wikipedia: los de afuera sujetos al GDPR «are obliged» a tener representante. La excepción es para tratamientos **ocasionales** y sin gran escala de datos especiales. Un servicio PRO continuo no es ocasional. No pude abrir el art. 27 (gdpr-info.eu bloqueado) |
| B20 | TJUE C-413/23 P (seudonimizados); México sin INAI; Colombia; ANPD 15/2024 | **No pude verificar** (bloqueados) | No decide nada hoy |
| B21 | La frase «no usamos tu información para mercadeo ni ventas» es ambigua y se rompe con un correo de PRO | **Confirmada** | Apple define mercadeo como mandar comunicaciones de mercadeo a tus usuarios (abierta). El razonamiento se sostiene |
| B22 | Texto propuesto (H21): «nosotros no los podemos leer… Lo que sí vemos: tu correo, cuándo abriste la cuenta y si pagaste PRO. Nada más.» | **Refutada tal como está** | (1) Contradice la tabla 3.4 de A: el servidor también ve IP, cuándo sincronizás, tamaño del paquete y cuántos hay en el hogar. «Nada más» es falso. (2) «No los podemos leer» es un absoluto que A §2.4 contradice: en una web app, quien publica el código podría publicar uno que lea. Es el error de Dwolla (prometer más de lo que es). Más honesto: «Guardamos tus números cerrados; nosotros no tenemos la llave». Y nombrar lo que sí se ve |
| B23 | La app hoy dice «No necesitás cuenta. Tus datos financieros se quedan con vos» y «Se guardan solo en este celular»; la encuesta abre WhatsApp | **Confirmada** | `grep` en `index.html` y `encuesta.html` |
| B24 | Netlify guarda registros de visitas con IP | **No pude verificar** | B ya lo marcaba plausible |

---

## Lo que choca con las restricciones del producto

1. **Simpleza.** La arquitectura de A le pide a la persona: guardar una clave de rescate de 24 palabras o 26 caracteres, entender que perderla junto con el teléfono borra todo, comparar 4 palabras en voz alta al invitar y, quizá, una passkey. Para gente sin educación financiera ni digital son tres conceptos nuevos. Las empresas grandes de consumo lo ofrecen como **opción**. Propuesta del escéptico: si se hace punta a punta, que el respaldo simple sea el camino por defecto y la clave de rescate aparezca una sola vez, probada antes con 5 personas. O medir primero si la promesa que Wilmer decidió («no usamos tu información para mercadeo ni ventas») pide de verdad punta a punta. Esa promesa **no lo exige**: A la sube a «no la podemos leer», que es otra promesa, más cara.
2. **iPhone como caso principal.** (a) El enlace de invitación por WhatsApp cae en Safari, no en la app instalada (A33). (b) X25519 deja afuera iOS 16 (A10). (c) PRF de passkeys, dudosa (A11). (d) Los avisos solo existen con la app instalada (A34). (e) En Safari sin instalar, la llave del teléfono se borra a los 7 días sin uso (A13), así que PRO en la práctica **exige instalar la app**, y eso hay que decirlo y probarlo.
3. **Peso.** `index.html` ya pesa 3,78 MB (medido hoy; el informe decía 3,6). Cualquier biblioteca suma de 146 KB (`age`) a 424 KB (`libsodium`) sin gzip. PBKDF2 y AES-GCM nativos siguen siendo la opción de cero bytes. En eso A tiene razón.
4. **Reglas del repo.** CSP con hash (A19) y fecha de cambio por registro (A20) cambian el proceso y el modelo de datos: pasan primero por el spec y por Wilmer (regla 1).
5. **Pareja y control económico.** Tanto «la pareja como contacto de rescate» (A) como el «Admin Password Reset» de Bitwarden le dan a una persona poder sobre los datos de la otra. B lo nombra sin fuente. Sigue sin fuente abierta, pero el riesgo es real por diseño: al separarse, la otra persona conserva la llave de todas las versiones viejas.

## Lo que queda en pie (para que Wilmer no tire todo)

- Todo lo que falló en las fintech fue gente, accesos, registros, proveedores y promesas exageradas; nunca el cifrado. Las fuentes que abrí (LastPass, Monzo, Robinhood, Coinbase, Equifax, Evolve, Dwolla, Avast, GoodRx) lo sostienen. Doble factor fuerte en GitHub, Netlify, el correo y el proveedor del servidor vale tanto como cifrar. Cuesta US$0.
- No registrar el contenido de las peticiones, ni poner datos en la dirección (lección exacta de Monzo).
- `navigator.storage.persist()`: hoy no se llama. Es gratis y ayuda ya.
- Leer comprobantes en un servidor rompe cualquier versión de la promesa. Leerlos en el teléfono no.
- No usar scripts de terceros (hoy no hay ninguno: confirmado).
- Antes de escribir código de servidor, consulta con un abogado tico. Lo legal no se pudo abrir en fuente primaria.

---

## Fuentes que abrí o medí yo

| Fuente | Quién la publica | Sesgo | Cómo la vi |
|---|---|---|---|
| Precios de Workers y R2 (`cloudflare/cloudflare-docs`, GitHub) | Cloudflare | Vendedor; cambian | Abierta hoy |
| `billing-on-supabase.mdx`, `plans.ts`, `auth-smtp.mdx`, `auth-mfa.mdx` (GitHub) | Supabase | Vendedor | Abiertas hoy |
| OWASP Password Storage Cheat Sheet (GitHub) | OWASP, sin fines de lucro | Conservadora | Abierta hoy |
| MDN browser-compat-data: SubtleCrypto, CredentialsContainer (GitHub) | Mozilla y comunidad | Neutral; puede atrasarse | Abierta hoy (JSON) |
| WebKit: Safari 18.0; «Full Third-Party Cookie Blocking» (2020); «Updates to Storage Policy» (2023); «Web Push for Web Apps on iOS» (2023) | Equipo de WebKit (Apple) | Propia | Abiertas hoy |
| Registro de npm y esbuild (medición propia de `age-encryption`, `libsodium-wrappers`) | npm; medición mía | Neutral | Bajado y empaquetado hoy |
| README de SecureValueRecovery2 | Signal | Propia | Abierta hoy |
| `sync.md` de Actual Budget | Actual | Propia, honesta | Abierta hoy |
| White paper de Bitwarden (GitHub) | Bitwarden | Propia; puede estar viejo | Caché del investigador (HTTP 200) |
| Wikipedia: LastPass 2022, iCloud, Monzo, Revolut, Avast, GoodRx, Plaid, Equifax 2017, Robinhood, Coinbase, Cash App, Evolve, Block, GDPR | Enciclopedia | Secundaria, con referencias | Abiertas hoy (GDPR y LGPD en caché) |
| App Review Guidelines (8/6/2026) y App Privacy Details | Apple | Juez y parte | Abiertas hoy |
| CFPB, Dwolla (2016) | Regulador de EE. UU. | Cuenta su caso | Abierta hoy |
| Delfino, ficha del exp. 23.097 | Medio tico | Independiente; la ficha puede atrasarse | Abierta hoy |
| Delfino, PRODHAB 425-09-2026 y MICITT (setiembre 2026) | Medio tico | Las cifras son del atacante | Abiertas hoy |
| La Nación, 20/4/2022 y 23/9/2026 | Diario tico | Citas de la autoridad | Abiertas hoy |
| La Nación, TSE y 029-2026 (22/5/2026) | Diario tico | Cita a las dos partes | Caché del investigador |
| `app/index.html`, `app/encuesta.html`, `netlify.toml`, spec §1 y §2, verificación 1-captura | Homecoming | Propia | `grep` y lectura hoy |

**Intenté abrir y no pude (ERROR):** texto de la Ley 8968 y su reglamento (SCIJ, SINALEVI, MICITT, PRODHAB, OEA, WIPO, Wikisource, archive.org), DLA Piper, IAPP, DataGuidance, CMS, Baker McKenzie, bugs.webkit.org (181849 y 259934), support.apple.com (ADP), support.google.com (Data safety), gdpr-info.eu, The Register, NVD, el blog de Matt Palmer, sec.gov (8-K de Block), firt.dev.

---

## Cómo llegué aquí

- **Qué supuse:** que lo que decide algo son los costos, la compatibilidad con iPhone, el peso, la ley y el texto de la promesa. Los casos de fintech los revisé rápido porque solo ilustran.
- **Qué pesé más:** lo que pude abrir en la fuente y lo que medí yo (tamaños con esbuild, `grep` del código). Bajé a «no pude verificar» todo lo que dependía del texto de la ley tica, aunque varias fuentes secundarias coincidan, porque ninguna era primaria.
- **Dónde tengo dudas:** (1) la separación del almacenamiento entre Safari y la app instalada en iPhone. La evidencia es fuerte pero indirecta, y es lo que más cambia el diseño de pareja: hay que probarlo en el iPhone de Wilmer. (2) Lo del plazo cuatrienal del 23.097 y el «desde que ocurrió» del art. 38 los digo de memoria y los marqué así. (3) No tengo ni un dato de cuánta gente pierde una clave de rescate: mi crítica de «cuesta menos» se apoya en que las grandes lo ofrecen como opción, no en una cifra de pérdidas.
- **Sesgos posibles:** como escéptico, me incliné a refutar. Pude haber sido duro con A en la invitación por WhatsApp, que tiene arreglo (un código para pegar). Desconfío del cifrado de punta a punta para este público por la simpleza, y eso puede hacerme subestimar lo que vale ante la desconfianza que dejó la filtración de setiembre en Costa Rica, que B documenta bien.
