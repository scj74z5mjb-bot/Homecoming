# Protección de datos al nivel de las grandes fintech — Ángulo A: cómo lo hacen las grandes y qué puede copiar Homecoming

Investigación del 2026-09-28 para Homecoming PRO (servidor para pareja, respaldo, varios teléfonos y leer comprobantes). Completa, no repite, `docs/investigacion/2026-09-28/` y `docs/PRO-IDEAS.md`.

**Límite importante:** la red del entorno bloqueó casi todos los sitios primarios (apple.com, stripe.com, plaid.com, monzo.com, signal.org, supabase.com, cloudflare.com, aws.amazon.com, nist.gov, owasp.org, w3.org). Abrí lo que estaba en GitHub (docs de Cloudflare, Supabase, Actual Budget, Signal, Bitwarden, OWASP, age, libsodium), MDN, WebKit y Wikipedia. Lo demás lo vi **solo en el resumen del buscador**, y así lo marco. Ningún precio de AWS, Firebase ni de auditorías lo pude abrir en la fuente oficial.

Marcas: **verificado** = abrí la fuente y lo dice; **plausible** = lo dice un resumen de buscador o una fuente secundaria, sin abrir la primaria; **no encontrado** = lo busqué y no lo hallé.

---

## Resumen en 10 líneas

1. Las grandes se dividen en dos familias. Bancos y fintech (Stripe, Plaid, Monzo, Revolut, Nubank) **sí leen tus datos**: cifran en el camino y en el disco, guardan las llaves en KMS/HSM, separan lo más delicado y pagan auditorías. Apple (con Protección Avanzada), 1Password, Bitwarden, Signal y WhatsApp (respaldos) **no pueden leerlos**: cifrado de punta a punta.
2. Homecoming no necesita leer los números de nadie en el servidor. Puede copiar a la segunda familia, que protege **más** que un banco y cuesta menos.
3. Los incidentes grandes de fintech casi nunca rompieron el cifrado. Fallaron por personas y accesos: PINs en registros (Monzo), exempleado (Cash App), empleado engañado (Revolut), computadora personal de un ingeniero (LastPass).
4. Lo difícil del punta a punta no es cifrar: es **recuperar**. Apple usa clave o contacto de recuperación; 1Password, una llave secreta impresa; Signal y WhatsApp, un PIN con pocos intentos en hardware; Actual Budget, nada («si la olvidás, se pierde»).
5. Para una pareja, el patrón probado es el de Bitwarden/1Password: una llave por plan, guardada cerrada con la llave de cada persona.
6. En el iPhone, Safari ya trae lo necesario sin bibliotecas: AES-GCM, PBKDF2 y X25519 (Safari 17+). Las passkeys pueden dar una llave de cifrado (PRF) desde Safari 18, pero hay datos contradictorios: probarlo en el iPhone antes de depender de eso.
7. Costo del servidor para miles de usuarios: unos US$5 al mes (Cloudflare Workers + R2) o US$25 (Supabase Pro). El plan de un usuario pesa ~1,4 KB con los datos de ejemplo.
8. SOC 2, ISO 27001 y PCI no tienen sentido todavía (de US$25.000 a 60.000 el primer año, según vendedores). Sí vale: un documento público del diseño, `security.txt`, doble factor en las cuentas de Wilmer y una revisión externa del cifrado cuando haya presupuesto.
9. Lo que se pierde con punta a punta: «olvidé mi contraseña» no recupera datos si se pierde todo; no hay búsqueda ni estadísticas en el servidor; los avisos no pueden llevar montos; y **leer comprobantes en el servidor choca de frente con la promesa**.
10. Recomendación: respaldo cifrado primero (una persona), pareja después, sin «segunda contraseña»: llave en el teléfono + clave de rescate impresa + la pareja como contacto de rescate.

---

## 1. Hallazgos: cómo lo hacen las grandes

### 1.1 Familia 1: el servidor lee tus datos y los protege (bancos y fintech)

| Quién | Qué hacen | Confianza |
|---|---|---|
| **Stripe** | Números de tarjeta cifrados en disco con AES-256; las llaves para descifrar están en máquinas separadas; la bóveda de tarjetas corre en un ambiente aparte que no comparte credenciales con la API ni el sitio; certificación PCI Proveedor de Servicios Nivel 1. | Plausible (resumen de buscador que cita docs.stripe.com/security; no pude abrirla) |
| **Plaid** | AES-256 en disco, TLS en el camino, ISO 27001, ISO 27701, informe SOC 2 Tipo II anual, pruebas de penetración, programa de recompensas por fallas (bug bounty), equipo 24/7. | Plausible (resumen de plaid.com/safety y su blog; no abierto) |
| **Monzo** | Cifrado en el camino y en disco; sistema propio para manejar secretos (llaves para firmar transacciones de Mastercard); recompensas públicas en Intigriti, antes un programa de divulgación (VDP). | Plausible (resúmenes de monzo.com e intigriti.com) |
| **Revolut** | Programa de divulgación responsable **sin** recompensa, en Intigriti. | Plausible (resumen) |
| **Nubank** | «Defensa en profundidad»; cifrado en reposo, en tránsito y «en uso» según haga falta; recompensas por fallas con Bugcrowd. No encontré confirmación de ISO 27001 ni PCI propios. | Plausible (resumen de su política y de building.nubank.com); certificaciones: **no encontrado** |
| **Google Cloud** (lo que usan muchas fintech) | Todo dato en reposo va cifrado por defecto con AES-256 sin costo; cifrado «de sobre»: cada trozo con su llave (DEK), y esa llave cerrada con otra (KEK) que no sale del servicio de llaves; opción de llaves propias (CMEK). | Plausible (resumen de la doc oficial; no abierta) |
| **Apple Pay** | El número de la tarjeta no se guarda ni en el teléfono ni en Apple; el banco crea un «número de cuenta del dispositivo» que vive en un chip aparte (Secure Element), no va a iCloud, y cada compra lleva un código de un solo uso. | Plausible (resumen de support.apple.com; no abierto) |

**Qué tienen en común:** cifrado en el camino (TLS) y en disco (AES-256), llaves en KMS o HSM (hardware que no deja sacar la llave), separación de lo más delicado, accesos mínimos para empleados, auditorías y un canal para que investigadores reporten fallas. **El servidor sigue pudiendo leer**, porque lo necesitan: mover plata, cumplir con reguladores, detectar fraude.

### 1.2 Cómo fallaron de verdad (lo más útil para un equipo pequeño)

| Caso | Qué pasó | Lección para Homecoming | Confianza |
|---|---|---|---|
| **Monzo, 2019** | Durante unos seis meses, los PINs de unos 480.000 clientes quedaron en archivos de registro (logs) que veían ~100 ingenieros sin necesidad. | **Nunca registrar el contenido de las peticiones.** Un log es una copia de los datos que nadie cuida. | Plausible (varios medios: The Register, BleepingComputer, Al Jazeera; no abrí el blog de Monzo) |
| **Cash App (Block), dic. 2021** | Un exempleado bajó reportes con datos de ~8,2 millones de clientes después de irse. | Quitar accesos el mismo día; que nadie tenga acceso a datos en claro «por si acaso». Con punta a punta, un reporte robado no tiene números legibles. | Plausible (CNN, TechCrunch, 8-K de Block a la SEC; no abiertos) |
| **Revolut, sept. 2022** | Ingeniería social: robaron la credencial de un empleado; se expusieron datos de 50.150 clientes (nombres, direcciones, correos, tarjeta parcial). | El eslabón débil es la gente. Doble factor resistente a engaños (llave física o passkey) en todas las cuentas de administración. | Plausible (Help Net Security, SecurityWeek) |
| **LastPass, 2022** | Primero robaron código; después, la computadora personal de un ingeniero (por un Plex sin actualizar) dio acceso a llaves y a respaldos de bóvedas. Las bóvedas estaban cifradas, pero **las URLs no**, y muchas cuentas tenían pocas iteraciones de PBKDF2. Hubo robos de criptomonedas años después al romper bóvedas con contraseñas débiles. Multa del ICO británico: £1.228.283 (nov. 2025); arreglo de US$24,5 millones. | (1) Punta a punta **no alcanza** si la llave sale de una contraseña débil. (2) Cifrar **todo**, también lo que parece inocente. (3) Las cuentas de trabajo no se usan desde equipos personales descuidados. | **Verificado** (Wikipedia, que cita la decisión del ICO) |
| **Firebase mal configurado, 2024** | Investigadores hallaron ~900 sitios con reglas de Firebase abiertas: ~125 millones de registros, muchas contraseñas en texto plano. | La nube barata no protege sola: una regla mal puesta abre todo. | Plausible (SecurityWeek, The Register) |
| **Lovable + Supabase, 2025 (CVE-2025-48757)** | Apps generadas con IA sin reglas de seguridad por fila (RLS): 170 de 1.645 apps revisadas dejaban leer y borrar tablas enteras con la llave pública. | Si Homecoming usa Supabase, cada tabla con RLS activada y probada. Y con punta a punta, aunque una regla falle, lo que sale es ilegible. | Plausible (resúmenes de varias fuentes secundarias) |

**Conclusión de esta tabla:** ninguno de estos incidentes rompió AES. Todos fueron accesos, registros, configuración o contraseñas débiles. Es exactamente donde falla un equipo de una persona.

### 1.3 Familia 2: el servidor no puede leer (punta a punta, «conocimiento cero»)

| Quién | Cómo funciona | Cómo se recupera si perdés todo | Confianza |
|---|---|---|---|
| **Apple, Protección Avanzada de Datos (ADP, desde dic. 2022)** | Pasa de 14 a 23 categorías cifradas de punta a punta (respaldo, fotos, notas…). Correo, contactos y calendario no, por compatibilidad. No se puede activar desde un dispositivo recién agregado. | Obliga a configurar **clave de recuperación o contacto de recuperación**. Si fallan, Apple no puede ayudar. | Verificado (Wikipedia, sección ADP) + plausible (resumen de support.apple.com) |
| **1Password** | La llave sale de **dos secretos**: tu contraseña y una «Secret Key» de 128 bits generada en tu equipo (PBKDF2-HMAC-SHA256). Con los datos del servidor no alcanza para adivinar la contraseña. Inicia sesión con SRP: la contraseña no viaja. | La Secret Key va en un «Emergency Kit» para imprimir. | Plausible (resumen del white paper; no pude abrirlo) |
| **Bitwarden** | Todo se cifra en el cliente. **Para compartir** (organizaciones): se crea una llave simétrica al azar para la organización y se guarda cerrada con la llave pública RSA de cada miembro. El servidor nunca ve la llave abierta. | Contraseña maestra; sin ella no hay datos (tiene «acceso de emergencia» con llaves públicas). | Verificado (white paper en su repo de GitHub; ojo: el repo dice 100.000 iteraciones de PBKDF2, puede estar viejo) |
| **Signal (SVR2/SVR3)** | Guarda un secreto del cliente protegido por un **PIN** corto. Como un PIN se adivina rápido, un enclave de hardware (SGX; SVR3 reparte entre SGX, Nitro y SEV-SNP) limita los intentos. Regla escrita: «si hay que elegir entre perder el secreto para siempre o arriesgar que se filtre, elegimos perderlo». | PIN; con pocos intentos. | Verificado (README de SecureValueRecovery2 en GitHub) |
| **WhatsApp, respaldos cifrados (2021)** | El respaldo se cifra con una llave al azar. La persona elige: una **llave de 64 dígitos** que guarda ella, o una **contraseña**; con contraseña, la llave queda en una «bóveda» de HSM que borra la llave tras pocos intentos fallidos. | Contraseña (con límite de intentos en HSM) o la llave de 64 dígitos. | Plausible (resumen del blog de ingeniería de Meta; no abierto) |
| **Google, passkeys** | Las passkeys se respaldan siempre cifradas de punta a punta; la llave depende del bloqueo de pantalla del teléfono y se custodia en hardware Titan de Google. | El PIN o patrón del teléfono anterior. | Plausible (resumen del blog de seguridad de Google, 2022) |
| **Actual Budget** (app de presupuesto de código abierto, equipo pequeño) | Opcional: una **segunda contraseña** genera una llave; el servidor solo pasa cambios cifrados. Los tokens de conexión al banco **no** van cifrados de punta a punta. Los datos en el equipo tampoco. | **Ninguna**: «no vas a poder recuperar tus datos si olvidás la contraseña de cifrado». Si todavía hay copia local, se puede crear una llave nueva. | **Verificado** (su doc en GitHub) |
| **Excalidraw** (pizarra, equipo pequeño) | Para compartir, genera una llave AES en el navegador y la pone **después del `#`** del enlace; el navegador no manda esa parte al servidor. | No aplica (el enlace es la llave). | Plausible (resumen de su blog) |

**Qué tienen en común:** la llave nace en el dispositivo; el servidor guarda paquetes cerrados; para compartir, se cierra una llave común con la llave de cada persona; y **todos** tuvieron que inventar una forma de recuperar que no le dé la llave a la empresa. El que no la inventó (Actual) lo dice en rojo: si la olvidás, se pierde.

### 1.4 Gestión de llaves, auditorías y reportes, en corto

- **KMS/HSM.** Las fintech guardan la llave maestra en hardware que no la deja salir y cifran «de sobre» (cada dato con su llave, y esa llave cerrada con la maestra). OWASP recomienda lo mismo: llaves en HSM o bóvedas tipo AWS KMS, la llave que cierra (KEK) al menos igual de fuerte que la que cifra (DEK). **Verificado** (OWASP Cryptographic Storage Cheat Sheet). Con punta a punta, la llave de los datos **no está** en el servidor, así que un KMS solo haría falta para los secretos propios del servidor (la llave del servicio de correo, por ejemplo).
- **Contraseñas y derivación de llaves.** OWASP (verificado): Argon2id con 19 MiB, 2 pasadas y paralelismo 1; si no, scrypt; si hace falta cumplir FIPS, **PBKDF2-HMAC-SHA256 con 600.000 iteraciones o más**. Para cifrar, modos autenticados: GCM primero.
- **Registros.** OWASP Logging (verificado): no guardar identificadores de sesión en claro, ni datos que no deben estar; sí registrar intentos de entrada fallidos. Es la lección de Monzo.
- **Auditorías.** SOC 2 Tipo II: entre US$25.000 y 60.000 el primer año para una empresa de 10 a 50 personas; plataforma (Vanta, Drata) de US$7.500 a 15.000+ al año; auditor Tipo II de US$15.000 a 35.000. **Plausible, y con sesgo**: las cifras vienen de Drata, Vanta y consultoras que venden eso. SOC 2 lo piden clientes empresariales, no personas. Supabase dice tener SOC 2 Tipo II anual y aclara que **no se transfiere** a tu app (verificado, su doc).
- **PCI DSS.** Solo aplica si Homecoming toca tarjetas. Si se cobra con una página de pago del procesador (redirigir a su dominio), se llena el cuestionario más corto (SAQ A). **Plausible**, y las fuentes secundarias se contradicen sobre si un iframe embebido califica. Mejor: no tocar tarjetas nunca.
- **Revisión criptográfica externa.** Trail of Bits: de US$30.000 a 150.000 según una página que triangula precios (plausible, no oficial). Cure53 no publica precios (**no encontrado**). Obsidian Sync (punta a punta) se hizo revisar por las dos (plausible).
- **Canal para reportar fallas.** `security.txt` (RFC 9116): archivo en `/.well-known/security.txt` con dos campos obligatorios, `Contact` y `Expires` (no más de un año). Plausible (resumen; rfc-editor bloqueado). Monzo publica el suyo (visto en resultados). OWASP tiene una guía de divulgación de vulnerabilidades (bajada, verificada en existencia).

---

## 2. Qué puede adoptar un equipo de una o dos personas, y cuánto cuesta

### 2.1 Lo que ya viene en el iPhone (sin bibliotecas, 0 KB extra)

| Pieza | Para qué | Soporte | Confianza |
|---|---|---|---|
| **WebCrypto AES-GCM** | Cifrar el plan (autenticado: detecta si alguien lo alteró) | Safari 7+ (con `wrapKey`/`unwrapKey`) | Verificado (datos de compatibilidad de MDN) |
| **PBKDF2** | Sacar una llave de una clave | Safari 11+ | Verificado (MDN) |
| **X25519 / Ed25519** | Llaves públicas para compartir con la pareja; firmas | Safari 17+, Chrome 133+/137+, Firefox 129–130+ | Verificado (MDN). Ojo: en Safari las firmas Ed25519 son aleatorias, no deterministas (nota de MDN); no afecta el uso |
| **Llaves no exportables** | La llave del teléfono no se puede leer ni con código malicioso que corra después; solo se puede usar | WebCrypto estándar | Verificado (MDN SubtleCrypto) |
| **Passkeys (WebAuthn)** | Entrar sin contraseña | Safari 16+ | Plausible |
| **Passkey PRF** | Sacar una **llave de cifrado** de la passkey (Face ID) | WebKit dice: Safari 18.0 «agrega soporte para la extensión prf… para cifrar datos del usuario». **Pero** los datos de MDN marcan PRF en `get()` como **no soportado** en Safari (bug WebKit 259934), y en foros de Apple hay reportes de fallas y de un error de iOS 18 temprano que podía perder datos. | Verificado que WebKit lo anunció; **contradictorio** en la práctica. Probar en iPhone, instalada en la pantalla de inicio, antes de usarlo |
| **`navigator.storage.persist()`** | Pedir que iOS no borre los datos | WebKit lo concede «según heurísticas como si el sitio está abierto como app de pantalla de inicio» | Verificado (blog de WebKit, 2023) |

**Dato que importa hoy, sin PRO:** Safari borra todo lo que guarda un sitio después de **7 días de uso de Safari sin abrirlo**; las apps instaladas en la pantalla de inicio tienen su propio contador y WebKit «no espera» que se borren. **Verificado** (blog de WebKit, 2020). Quien usa Homecoming desde Safari sin instalarla puede perder su plan. Es un argumento honesto a favor del respaldo, y conviene llamar a `persist()` ya.

**Argon2id** no viene en WebCrypto. Hace falta WebAssembly: `libsodium-wrappers` pesa ~550 KB sin comprimir (verificado, registro de npm); `hash-wasm` trae varios algoritmos y pesa más en total, aunque se puede tomar solo Argon2 (tamaño exacto **no medido**). Como `index.html` ya pesa ~3,6 MB y el peso es un pendiente, la opción de cero bytes es **PBKDF2-SHA256 con 600.000 iteraciones** (lo que OWASP acepta), y solo para la clave de rescate, que no es la de todos los días.

### 2.2 Servidor: opciones y precios

El plan de una persona, con los datos de ejemplo, ocupa **1.362 bytes** en JSON (medido hoy en Chromium con `sample()`). Con historial de un año, estimo decenas de KB (no medido). Guardando 30 versiones de 50 KB por usuario, 10.000 usuarios son ~15 GB.

| Opción | Precio | Lo bueno | Lo malo | Confianza |
|---|---|---|---|---|
| **Cloudflare Workers + R2 (+ D1)** | Workers Paid: mínimo **US$5 al mes** por cuenta, incluye 10 millones de peticiones y 30 millones de ms de CPU; extra, US$0,30 por millón. R2: 10 GB al mes gratis, luego **US$0,015 por GB-mes**; escrituras US$4,50 por millón, lecturas US$0,36 por millón; **salida de datos gratis**. D1 cobra por filas leídas y escritas, sin cobrar horas. | Barato, sin servidor que mantener; 15 GB costarían unos US$0,08 extra al mes en R2. | No trae cuentas de usuario hechas: hay que programar entrada (correo con código o passkey). | **Verificado** (doc de Cloudflare en GitHub) |
| **Supabase** | Gratis: 2 proyectos, 500 MB de base, 1 GB de archivos, 5 GB de salida, 50.000 usuarios activos; **se pausa tras 1 semana sin actividad**. Pro: desde **US$25 al mes**, 8 GB de base, 100 GB de archivos, 100.000 usuarios activos, sin pausas. | Trae cuentas, correo con código, doble factor TOTP; passkeys en estado **experimental**. SOC 2 Tipo II propio. | El plan gratis no sirve para producción (pausa). Cada tabla necesita RLS bien puesta (caso Lovable). | Cuotas y pausa **verificadas** (doc en GitHub); US$25 y pausa de 7 días **plausibles** (varios resúmenes); passkeys experimentales, plausible |
| **Firebase (Google)** | Spark gratis: 1 GiB, 50.000 lecturas y 20.000 escrituras al día; no cobra nunca, deja de responder al pasar la cuota. Blaze: por uso (US$0,06 por 100.000 lecturas, US$0,18 por 100.000 escrituras). | Cuentas hechas; gratis de verdad para empezar. | Reglas de seguridad fáciles de dejar abiertas (caso de los 125 millones). Te ata a Google. | Plausible (resúmenes; firebase.google.com bloqueado) |
| **AWS KMS** (solo si hiciera falta) | US$1 por llave al mes + US$0,03 por 10.000 peticiones (20.000 gratis al mes). | Llave en HSM. | Con punta a punta no hace falta para los datos del usuario. | Plausible (resumen de aws.amazon.com) |

Mi lectura: para un equipo de una persona, **Supabase Pro (US$25)** ahorra programar las cuentas; **Cloudflare (US$5)** es más barato y más simple de razonar si el servidor solo guarda paquetes cerrados. Las dos sirven. La decisión depende más de qué sabe mantener Wilmer (o quien programe) que del precio.

### 2.3 Lo que sí se puede copiar de las grandes, con costo

| Práctica de las grandes | Versión para Homecoming | Costo aproximado |
|---|---|---|
| Cifrado en el camino (TLS) | Ya lo da Netlify/Cloudflare/Supabase | US$0 (plausible; no abrí la doc de Netlify) |
| Cifrado en disco | Lo da el proveedor por defecto; **además** punta a punta | US$0 |
| Cifrado de punta a punta (Apple ADP, 1Password) | WebCrypto: AES-GCM + X25519, llaves no exportables | US$0 en servicios; semanas de trabajo |
| KMS/HSM | No hace falta para los datos (no hay llave en el servidor). Secretos del servidor en las variables secretas de la plataforma | US$0 |
| Passkeys y MFA | Doble factor **en las cuentas de Wilmer**: GitHub, Netlify, proveedor del servidor, correo, registrador del dominio. Idealmente passkey o llave física | US$0–50 (una llave física) |
| Separación de datos (Stripe) | Guardar el correo (identidad) en una tabla y los paquetes cifrados en otra, con identificadores al azar | US$0 |
| Mínimo de datos | Ni nombre, ni teléfono, ni cédula. Correo solo si hace falta para entrar. Sin IP en registros más de unos días | US$0 |
| Registros sin datos (lección Monzo) | El servidor nunca registra el cuerpo de las peticiones | US$0 |
| Auditoría (SOC 2, ISO) | **No ahora.** En su lugar: documento público del diseño + lista OWASP ASVS nivel 1 hecha por uno mismo | US$0 |
| Revisión externa | Revisión del módulo de cifrado cuando haya ingresos; pedir cotización a firmas medianas o pedir revisión voluntaria a la comunidad si el módulo se publica | US$0 a 30.000+ |
| Recompensas por fallas | `security.txt` + una página de «cómo reportar» (VDP, sin premio al principio, como Revolut) | US$0 |
| Respuesta a incidentes | Una página: quién decide, cómo se revocan accesos, cómo se avisa. En Costa Rica, la regla de 5 días hábiles para avisar a la PRODHAB y a la persona (ver 4, riesgo legal) | US$0 |
| Integridad del código (WhatsApp Code Verify) | Ver 2.4 | US$0 |

### 2.4 El punto débil propio de una app web con punta a punta

En una app web, el servidor que entrega el código podría entregar un código que robe la llave. WhatsApp lo reconoce: por eso Meta hizo **Code Verify**, una extensión que compara el código de WhatsApp Web con un resumen (hash) que guarda Cloudflare (plausible, resumen del blog de Meta). Homecoming no puede pedirle a la gente que instale una extensión. Lo que sí puede hacer:

- **Seguir sin scripts de terceros.** Hoy `app/index.html` no carga ningún script externo ni hace `fetch` (verificado hoy con `grep`). Es una ventaja grande: mantenerla.
- **Cabeceras de seguridad.** Hoy `netlify.toml` no define ninguna (verificado). Agregar una Política de Seguridad de Contenido (CSP) que solo permita conectar con el servidor propio (`connect-src`) y ningún script de afuera. Esto es un cambio de comportamiento: pasa por el spec y por Wilmer.
- **Cuentas blindadas.** Quien controla GitHub o Netlify controla el código que llega a los teléfonos. Doble factor fuerte ahí es tan importante como el cifrado (lección LastPass).
- **Publicar el resumen (hash) de cada versión** en el repositorio, para que cualquiera pueda comparar.
- **Escapar todo** (la regla 6 de `esc()` ya lo hace): una inyección de HTML es la forma más directa de robar una llave en una app web.

---

## 3. Recomendación: arquitectura para Homecoming PRO

### 3.1 Principio

El servidor es una **caja fuerte tonta**: guarda paquetes cerrados y sabe de quién son, nada más. Todo lo que hoy calcula la app (motor, plan, «Tu plata») sigue en el teléfono. Así se cumple más que «no usamos tu información para mercadeo ni ventas»: **no la podemos leer**.

### 3.2 Las llaves, en palabras simples

1. **Llave del plan (una por hogar).** 256 bits al azar, creada en el teléfono. Cifra el plan con AES-256-GCM. Cada vez que se guarda, un número de uso único (nonce) nuevo de 96 bits al azar; nunca repetirlo con la misma llave.
2. **Llave de cada teléfono.** Un par X25519 creado en el teléfono; la parte privada, no exportable, en IndexedDB. Sirve para recibir la llave del plan.
3. **Llave de la persona.** 256 bits al azar. Abre la parte privada de sus teléfonos y la llave del plan. Se guarda cerrada de tres formas (vale cualquiera):
   - con la **clave de rescate**: 24 palabras o 26 caracteres generados por la app (como la Secret Key de 1Password o la clave de recuperación de Apple), para imprimir o anotar. Se estira con PBKDF2-SHA256 de 600.000 iteraciones; como es al azar y larga, no se puede adivinar aunque roben el servidor (el problema de LastPass era la contraseña elegida por la persona);
   - con la **pareja** como contacto de rescate (como Apple ADP): el teléfono de la pareja ya tiene la llave del plan y puede volver a compartirla al teléfono nuevo;
   - con la **passkey** (PRF), solo si las pruebas en iPhone salen bien. Ventaja: la passkey viaja en el Llavero de iCloud, así que un teléfono nuevo la recupera solo.
4. **Pareja.** La llave del plan se guarda cerrada con la llave pública de cada miembro (patrón Bitwarden y 1Password). Para invitar: un enlace con un secreto de un solo uso **después del `#`** (patrón Excalidraw: el navegador no manda esa parte al servidor), por WhatsApp, más un código corto de 4 palabras que las dos personas comparan en voz alta, para que nadie se meta en medio.
5. **Entrar a la cuenta** es aparte del cifrado: correo con código de un solo uso, o passkey. Si alguien roba la cuenta, solo ve paquetes cerrados; con la cuenta sola no abre nada.

**Sin «segunda contraseña».** Actual Budget pide una contraseña de cifrado aparte y avisa que si se olvida se pierde todo. Para el público de Homecoming (sin educación financiera, sin gestor de contraseñas) eso es una trampa. Mejor: el día a día sin claves (la llave vive en el teléfono) y una sola cosa para guardar, la clave de rescate, más la pareja.

### 3.3 Sincronizar sin pelear

El plan pesa pocos KB, así que no hace falta nada sofisticado:
- Cada cambio sube el plan completo, cifrado, con un número de versión. El servidor acepta solo si la versión es la siguiente.
- Si dos personas cambiaron a la vez, el segundo teléfono baja la versión nueva, **junta por registro** (cada deuda, pago o gasto tiene su id y su fecha de cambio) y vuelve a subir. Actual Budget hace algo parecido con mensajes de cambios cifrados.
- Se guardan las últimas 30 versiones como respaldo. Borrar la cuenta borra todo, de verdad.

### 3.4 Qué ve el servidor y qué no

| Ve | No ve |
|---|---|
| Correo (si se usa para entrar), id al azar, cuándo sincronizás, tamaño del paquete, cuántos miembros tiene el hogar, IP (solo en registros cortos) | Deudas, montos, salario, nombres, tu nombre, lo básico, pagos, historial, stickers |

La frase honesta para la app tiene que nombrar lo de la izquierda. Propuesta (a validar con Wilmer y con el ángulo legal): «Tus números viajan cerrados con una llave que solo tienen tus teléfonos. Nosotros no los podemos leer. Guardamos tu correo y cuándo sincronizás, para que funcione.»

### 3.5 Qué se pierde con punta a punta (dicho sin adornos)

1. **Recuperar la contraseña no recupera los datos.** Si alguien pierde el teléfono, la clave de rescate **y** no tiene pareja (o la pareja también perdió todo), los datos se pierden. Apple, Actual y Signal aceptan lo mismo. Soporte va a recibir ese mensaje; hay que tener la respuesta escrita.
2. **Nada de búsqueda, reportes ni estadísticas en el servidor.** Si Wilmer quiere saber cuánta gente terminó su plan, tiene que ser un contador que el teléfono manda con permiso, sin montos.
3. **Avisos sin montos.** Un servidor que no lee no puede escribir «Hoy pagás ₡40.000 a la tarjeta». Puede mandar «Hoy te pagan. Abrí Homecoming.», o el teléfono arma el aviso (como los recordatorios .ics de hoy).
4. **Leer comprobantes en el servidor rompe la promesa.** Para leer una foto, el servidor tiene que verla. Opciones: (a) leer en el teléfono (Live Text o «Pegar», lo que ya recomendó la investigación de captura); (b) decirlo claro por foto: «esta foto sale de tu teléfono, se lee y se borra». La (b) deja de ser «no podemos leer». Recomiendo la (a).
5. **Soporte a ciegas.** Wilmer no puede abrir el plan de alguien para ver qué pasa; la persona tiene que mandar una exportación, a propósito.
6. **Menos defensas del lado del servidor.** No puede validar que los datos tengan sentido; solo límites de tamaño y de frecuencia.
7. **Lo que se gana también es real:** si roban el servidor, o llega una orden legal, o un empleado futuro se va enojado (Cash App), lo que sale es ilegible.

### 3.6 En qué orden

| Fase | Qué | Necesita servidor | Costo |
|---|---|---|---|
| 0 (ya, gratis) | `navigator.storage.persist()`; opción de **cifrar el archivo de respaldo** con la clave de rescate (el formato `age` es un buen modelo: estándar abierto con implementación en JS de ~93 KB, verificado en npm); CSP; doble factor en todas las cuentas; `security.txt` | No | US$0 |
| 1 | Respaldo cifrado automático para una persona, con clave de rescate | Sí | US$5–25 al mes |
| 2 | Varios teléfonos y pareja (llaves públicas, invitación con `#`, contacto de rescate) | Sí | Igual |
| 3 | Documento público del diseño; revisión externa del módulo de cifrado; programa de divulgación | — | US$0 a lo que cueste la revisión |

Cada fase pasa primero por el spec y la aprobación de Wilmer (regla 1 de CLAUDE.md).

---

## 4. Riesgos

1. **Inventar criptografía.** El riesgo más alto. Usar solo primitivas de WebCrypto (o `age`), nada casero; nunca repetir un nonce con AES-GCM; pruebas automáticas que cifren y descifren, y que confirmen que un paquete alterado se rechaza.
2. **Pérdida de datos por pérdida de llaves.** Más probable que un robo. Hay que probar con 5 personas si entienden «clave de rescate» y si la guardan.
3. **Robo de las cuentas de Wilmer** (GitHub, Netlify, servidor, dominio). Con eso se puede publicar un código que robe llaves. Es el LastPass de Homecoming.
4. **Inyección de HTML** en nombres de deudas u otros textos: en una app con llaves, deja de ser un error de pantalla y se vuelve robo de llaves. La regla de `esc()` pasa a ser de seguridad.
5. **Metadatos.** Correo, horas de uso e IP dicen algo (quién usa una app de deudas). Minimizar y borrar pronto.
6. **Passkey PRF en iPhone**: datos contradictorios y reportes de fallas. No depender de eso sin probarlo instalada.
7. **Reglas mal puestas** (Firebase, Supabase). Con punta a punta el daño baja, pero alguien podría borrar paquetes ajenos. Probar las reglas con una cuenta distinta.
8. **Legal.** Ley 8968: según resúmenes, el responsable debe avisar a la persona y a la PRODHAB dentro de **5 días hábiles** después de descubrir una vulneración (plausible, no pude abrir el reglamento). Puede haber obligación de inscribir la base de datos si es comercial (**no verificado**). Revisarlo con alguien que sepa, como ya dice `PRO-IDEAS.md`.
9. **Peso de la app.** Argon2 en WebAssembly sumaría cientos de KB a un archivo que ya pesa 3,6 MB. Por eso PBKDF2 nativo.
10. **Sesgo de las fuentes de precios de auditoría**: vienen de quienes las venden.

---

## 5. Preguntas abiertas (para Wilmer)

1. ¿La cuenta se identifica por correo, o sin correo (solo passkey y clave de rescate)? Sin correo es más privado pero más difícil de recuperar y de cobrar.
2. ¿La clave de rescate se entiende? Probar con 5 personas: «¿Qué harías con esto?».
3. ¿La pareja como contacto de rescate les parece bien, o incomoda (separaciones)? Hay que definir qué pasa cuando una pareja se separa: quitar a alguien exige crear una llave del plan nueva.
4. «Leer comprobantes»: ¿se queda en el teléfono (recomendado) o se acepta que ese caso salga del teléfono, dicho claro?
5. ¿Supabase (cuentas hechas, US$25) o Cloudflare (US$5, más código propio)? Depende de quién va a mantenerlo.
6. ¿Se publica el módulo de cifrado como código abierto? Ayuda a que otros lo revisen gratis.
7. ¿Cómo se cobra? Si hay tarjeta, que la maneje un procesador en su propia página; confirmar qué procesadores operan con cuentas en Costa Rica (**no investigado aquí**).
8. Pendiente para el ángulo legal: Ley 8968, inscripción ante la PRODHAB, transferencia de datos a servidores fuera del país.

---

## 6. Fuentes evaluadas, una por una

| # | Fuente | Qué es / quién publica | Sesgo | ¿La abrí? |
|---|---|---|---|---|
| 1 | Actual Budget, «Syncing Across Devices» (`actualbudget/actual`, `packages/docs/docs/getting-started/sync.md`, GitHub) | Documentación oficial del proyecto de código abierto | Propia, pero honesta sobre los contras | **Sí** |
| 2 | Signal, README de `SecureValueRecovery2` (GitHub) | Documentación técnica oficial de Signal | Propia | **Sí** |
| 3 | Bitwarden Security Whitepaper (`bitwarden/help`, GitHub) | White paper oficial | Propio; el repo puede estar desactualizado (100.000 iteraciones) | **Sí** |
| 4 | Wikipedia, «2022 LastPass data breach» | Enciclopedia; cita la decisión del ICO | Secundaria, bien citada | **Sí** |
| 5 | Wikipedia, «iCloud» (sección Advanced Data Protection) | Enciclopedia | Secundaria | **Sí** |
| 6 | Cloudflare docs: precios de Workers, R2 y D1 (`cloudflare/cloudflare-docs`, GitHub) | Doc oficial | Vendedor; precios pueden cambiar | **Sí** |
| 7 | Supabase docs: «About billing» y «SOC 2 Compliance» (`supabase/supabase`, GitHub) | Doc oficial | Vendedor | **Sí** |
| 8 | MDN Browser Compat Data (`mdn/browser-compat-data`: SubtleCrypto, CredentialsContainer) | Datos de compatibilidad de Mozilla y comunidad | Neutral; puede atrasarse (PRF) | **Sí** |
| 9 | MDN, «SubtleCrypto» y «WebAuthn extensions» | Referencia técnica | Neutral | **Sí** |
| 10 | WebKit blog, «WebKit Features in Safari 18.0» | Anuncio oficial del equipo de WebKit | Propio | **Sí** |
| 11 | WebKit blog, «Updates to Storage Policy» (2023) | Oficial | Propio | **Sí** |
| 12 | WebKit blog, «Full Third-Party Cookie Blocking and More» (2020) | Oficial (regla de 7 días) | Propio | **Sí** |
| 13 | OWASP Cheat Sheets: Password Storage, Cryptographic Storage, Key Management, Logging, Vulnerability Disclosure (GitHub) | Comunidad de seguridad sin fines de lucro | Neutral, conservadora | **Sí** |
| 14 | C2SP, especificación de `age` (GitHub) | Especificación abierta | Neutral | **Sí** (bajada; usada solo como referencia de formato) |
| 15 | libsodium-doc: password hashing y secretstream (GitHub) | Doc oficial de la biblioteca | Propia | **Sí** (bajada; no la cito para cifras) |
| 16 | Registro de npm: `libsodium-wrappers`, `hash-wasm`, `age-encryption` | Metadatos oficiales de paquetes | Neutral | **Sí** (tamaños sin comprimir) |
| 17 | `app/index.html` y `netlify.toml` de Homecoming; `sample()` medido en Chromium | Código propio | — | **Sí** |
| 18 | Apple Support, «Advanced Data Protection for iCloud» e «iCloud data security overview» | Oficial | Propio | **No** (bloqueado; solo resumen) |
| 19 | Apple Support, «Apple Pay component security» | Oficial | Propio | **No** (resumen) |
| 20 | 1Password Security Design White Paper | Oficial | Propio | **No** (bloqueado; resumen) |
| 21 | Stripe, docs.stripe.com/security | Oficial | Propio | **No** (resumen) |
| 22 | Plaid, plaid.com/safety y blog | Oficial | Propio, marketing | **No** (resumen) |
| 23 | Monzo PINs 2019: The Register, BleepingComputer, Al Jazeera, TechRadar | Prensa | Secundaria | **No** (resumen) |
| 24 | Revolut 2022: Help Net Security, SecurityWeek, Infosecurity Magazine | Prensa especializada | Secundaria | **No** (resumen) |
| 25 | Cash App 2022: CNN, TechCrunch, 8-K de Block (SEC) | Prensa y documento regulatorio | El 8-K es primario | **No** (resumen) |
| 26 | Nubank: política de seguridad y building.nubank.com; Bugcrowd | Oficial | Propio | **No** (resumen) |
| 27 | Monzo e Intigriti (programa público de recompensas); Revolut VDP | Oficial y plataforma | Intigriti vende el servicio | **No** (resumen) |
| 28 | Google Cloud, «Default encryption at rest» | Oficial | Propio | **No** (bloqueado; resumen) |
| 29 | Google Security Blog, «Security of Passkeys in the Google Password Manager» (2022) | Oficial | Propio | **No** (resumen) |
| 30 | Meta Engineering, respaldos cifrados de WhatsApp (2021) y Code Verify (2022) | Oficial | Propio | **No** (resumen) |
| 31 | Excalidraw blog, «End-to-End Encryption in the Browser» | Oficial | Propio | **No** (resumen) |
| 32 | Firebase mal configurado 2024: SecurityWeek, The Register | Prensa | Secundaria | **No** (resumen) |
| 33 | CVE-2025-48757 (Lovable/Supabase): Matt Palmer y otros | Investigador y blogs | Varios venden escáneres | **No** (resumen) |
| 34 | Precios de Supabase, Firebase, AWS KMS en sitios de terceros (makerkit, uibakery, cloudburn, etc.) | Blogs de terceros | Pueden estar viejos | **No** (resumen; lo de Supabase lo crucé con la doc oficial) |
| 35 | Costos de SOC 2: Drata, Vanta, consultoras | Vendedores | **Alto**: venden la solución | **No** (resumen) |
| 36 | Precio de Trail of Bits: pentestingcost.com | Sitio que estima precios | No oficial | **No** (resumen) |
| 37 | PCI SAQ A con Stripe Checkout: Hyperproof, cside, VikingCloud | Consultoras | Se contradicen | **No** (resumen) |
| 38 | RFC 9116 (`security.txt`): resúmenes de rfc-editor y guías | Estándar IETF | Neutral | **No** (bloqueado; resumen) |
| 39 | Ley 8968 y reglamento (5 días hábiles): resúmenes de dataprotection.cr, clym, ECIJA | Bufetes y consultoras | Secundaria | **No** (PDFs del reglamento bloqueados) |
| 40 | Foros de Apple Developer sobre PRF | Desarrolladores | Anecdótico | **No** (solo títulos en el buscador) |

---

## Cómo llegué aquí

- **Qué supuse:** que la parte PRO de Homecoming no necesita que el servidor calcule nada con los números de la persona (hoy todo el motor corre en el teléfono y así seguiría). Si Wilmer quiere funciones que calculen en el servidor (leer comprobantes, avisos con montos), la recomendación cambia.
- **Qué pesé más:** los incidentes reales antes que las listas de certificaciones. Las certificaciones las pagan empresas grandes para venderle a otras empresas; los incidentes muestran dónde falla un equipo pequeño. Por eso la recomendación pone el doble factor de las cuentas de Wilmer al mismo nivel que el cifrado.
- **Dónde tengo dudas:** (1) la PRF de passkeys en iPhone instalado: WebKit la anunció y MDN la marca como no soportada en `get()`; (2) todos los precios que no vienen de Cloudflare o Supabase; (3) la parte legal, que no pude abrir en fuente primaria; (4) si la gente de Homecoming va a guardar una clave de rescate: no hay datos, solo la experiencia de Apple y Actual, que la exigen.
- **Sesgos que pudieron influir:** prefiero el cifrado de punta a punta porque es técnicamente elegante y encaja con la promesa original de la app; eso puede hacerme subestimar lo que cuesta en soporte y en datos perdidos. Mitigué con la sección 3.5. Muchas fuentes primarias estaban bloqueadas, así que me apoyé en lo que estaba en GitHub (proyectos de código abierto), lo que puede inclinar la balanza hacia ejemplos como Actual, Bitwarden y Signal frente a bancos que no publican su código.
