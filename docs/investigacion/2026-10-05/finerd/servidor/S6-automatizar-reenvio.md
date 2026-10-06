# S6 · ¿Se puede automatizar el reenvío del correo del banco?

6 oct 2026 (UTC; noche del 5 en Costa Rica). Responde a Wilmer: «Tal vez esa de reenviar se pueda automatizar? No sé». Solo investigación: no toca la app ni el spec. El reenvío manual lo estudia S3. Marcas: [V] leído en la fuente primaria (con la frase) · [R] solo el buscador · [I] inferencia mía · [NV] no verificado. Fuentes F1–F14 al final.

**No comprobado en iPhone ni con cuentas reales de Gmail, Outlook o iCloud.** No creé cuentas ni instalé nada.

---

## Resumen en 8 líneas

1. **Gmail personal: agregar la dirección de reenvío no se automatiza.** La API lo deja solo a cuentas de servicio con «domain-wide authority»; la ayuda de Google escribe los pasos «On your computer» [V F1, F2].
2. **El correo de verificación llega a nuestra dirección, así que algo nuestro lo tiene que leer.** Tres niveles: la app muestra el código, la app muestra el enlace (1 toque), o el servidor sigue el enlace. Si el tercero funciona: [NV]; se prueba en 5 minutos con tu Gmail.
3. **El filtro por API existe, pero no sirve.** `gmail.settings.basic` es «restricted» [V F4]: verificación («6 weeks») y auditoría anual, o tope de 100 personas con aviso de «no verificada». Y la dirección tiene que estar agregada a mano [V F5].
4. **Importar filtros desde XML existe** [V F3], pero es de computadora y no quita pasos. No hay enlace que llene el filtro; el de la página de reenvío solo sale en el buscador [R].
5. **Gmail, mejor caso: ~17–19 toques** (sin automatizar, ~24) [I]. El informe del 29 set decía 12–15; acá cuento cada toque del filtro.
6. **Apps Script:** sin reenvío, pero pegar código, advertencia de «no verificada» [V F4] y permiso que lee todo el correo. Descartado para el barbero.
7. **Outlook/Hotmail sí se automatiza:** Graph crea la regla `forwardTo` con `MailboxSettings.ReadWrite`, válido en cuentas personales y sin administrador [V F9]. Pero Microsoft apaga reenvíos por seguridad [V F11].
8. **iCloud:** no se automatiza, pero desde el iPhone hay pasos: Ajustes → tu nombre → iCloud → Mail → «iCloud Mail Rules» [V F12, iOS 26 y 27]. Antes se decía que solo en iCloud.com.

---

## 1. Gmail personal

### 1a. Agregar la dirección de reenvío

Documento de descubrimiento (revisión 20260928, leído hoy) [V F1]. `forwardingAddresses.create` y `updateAutoForwarding` dicen lo mismo: «This method is only available to service account clients that have been delegated domain-wide authority.» Permiso `gmail.settings.sharing`: «Manage your sensitive mail settings, including who can manage your mail».

La «domain-wide delegation» la autoriza un super administrador de Workspace [R F13]; una cuenta @gmail.com no tiene administrador [I]. **No encontré otra vía.** La ayuda de Google solo describe la web: «On your computer, open Gmail» [V F2]. Reenviar un correo suelto no pide configuración: es lo manual de S3 [I].

### 1b. La verificación

Google [V F2]: «After you add a forwarding email address, we send a verification link to the address.» Y: «In the other email account, click the verification link in the message.» **Esa página no menciona ningún código** (busqué «code»: cero). El correo real trae también «Confirmation code» [R F13: copias en Google Groups, no abrieron].

¿Puede el servidor seguir el enlace solo? **[NV].**

- A favor [I]: el enlace prueba que controlás el destino, que puede ser de cualquier proveedor; no debería exigir sesión de Gmail.
- En contra [R, débil]: un resumen dice que la página pide apretar «Confirm»; un GET no alcanzaría y habría que mandar el formulario (frágil).
- Aparte [R F13, 2023]: Google puede pedir «Verify it's you» (segundo factor) al agregar la dirección o importar filtros.

**Dato de diseño:** como el destino es nuestra dirección, la persona no tiene dónde abrir ese correo; algún proceso nuestro lo lee sí o sí.

| Nivel | La persona hace | Estado |
|---|---|---|
| 1. La app muestra el código | Lo escribe en Gmail (~5 toques) | Seguro [R] |
| 2. La app muestra el enlace | 1 toque; debe abrir sin sesión | [NV] |
| 3. El servidor sigue el enlace | Nada | [NV] |

En el 3, el servidor solo debe actuar sobre correos de Google con firma válida y enlace al dominio de Google [I]. Además aprende el Gmail de la persona (viene en el correo): decirlo en la política [I].

**Prueba de 5 minutos, gratis:** en tu Gmail agregá otra cuenta tuya como reenvío; con `curl -L` y sin cookies pedí el enlace de su correo; mirá si Gmail la marca «verificada». Resuelve los niveles 2 y 3.

### 1c. El filtro por API y el permiso

- ¿Se puede? Sí: `filters.create` pide solo `gmail.settings.basic` («See, edit, create, or change your email settings and filters in Gmail») y no trae la frase de «service account» [V F1].
- ¿Restringido o sensible? **Restringido.** La página «Restricted Scopes» de Google Cloud lista `gmail.settings.basic` y `gmail.settings.sharing` bajo «The following scopes are categorized as "restricted"» [V F4]. (Un resumen del buscador dijo «sensitive» para otro permiso de Gmail; manda la página de Google.)
- Qué pide [V F4]: «applications requesting access to restricted scopes must undergo an annual security assessment» (evaluador CASA; Google no cobra, el precio lo pactás con el evaluador); verificación: «6 weeks», no garantizado.
- Sin verificar [V F4]: apps personales de menos de 100 usuarios, que «will be allowed to click through "unverified app" warning screens»; el tope «applies over the entire lifetime of the project, and it cannot be reset or changed».
- **Lo que lo arruina:** el `forward` del filtro exige una dirección ya agregada. gmailctl: «The forwarding address must be already in your settings (Forwarding and POP/IMAP > Add a forwarding address)» [V F5]; error 400 «Unrecognized forwarding address» [R]. Lo pesado (1a y 1b) sigue manual y encima se paga el permiso.
- Excepción para apps que leen solo en el teléfono: no la hallé en esas páginas; [NV].

### 1d. Importar filtros desde XML

- Existe: «Filters and Blocked Addresses» → «Import filters» → archivo → «Create filters»; «Export» da un «.xml file» [V F3].
- ¿Reenvía? El formato tiene la propiedad `forwardTo` [V F6, código de terceros]; que el importador la aplique: [R].
- ¿Desde el teléfono? [NV]. Si el archivo está en el teléfono y Gmail en la computadora, hay que pasarlo. **No ahorra toques**; sí asegura remitente y asunto bien puestos.

### 1e. Enlaces directos

- Reenvío: `https://mail.google.com/mail/u/0/#settings/fwdandpop` [R F13]; ahorra ~2 toques. En iPhone el `#` puede perderse: [NV].
- «Crear filtro» ya lleno y con reenvío: **no hallé** enlace documentado.
- El filtro solo afecta correos nuevos [V F3]; el reenvío general «sends all your Gmail messages» [V F2]. La guía tiene que decir «no marqués “Forward a copy of incoming mail”»: si no, viajan hasta los códigos de seguridad.

### 1f. ¿Teléfono? Pasos que quedan

La app de Gmail (iPhone y Android) no trae los controles de reenvío [R F13]; con «sitio de escritorio» en el navegador del teléfono quizá [NV]. Mi cuenta de toques, sobre los pasos de F2 y F3 [I; no probé]:

| Tramo | Sin automatizar | Mejor caso |
|---|---|---|
| En Homecoming: elegir Gmail, copiar dirección | 2 | 2 |
| Agregar la dirección | 8 | 6 (enlace directo) |
| Verificar | 5 | 0–2 |
| Crear el filtro | 9 | 9 |
| **Total** | **~24** | **~17–19** |

Se quitan unos 6 de 24; quedan dos pantallas nuevas de Gmail y un posible segundo factor. Para el barbero no es «una configuración».

---

## 2. Apps Script en la cuenta de la persona

Un script busca el correo del banco cada pocos minutos y lo manda por HTTPS a nuestro buzón: sin reenvío ni dirección de entrada [I].

- **Instalación.** Presupuesto Familiar (tico, abierto) [V F7]: hoja nueva → Extensiones → Apps Script → pegar código y manifiesto → «Configurar» → permisos; queda «cada hora». Con una hoja plantilla compartida con `/copy` no se pega código [R F13]; script suelto: [NV]. Más pegar el token del teléfono. ~13 toques [I].
- **Pantalla.** «An unverified app is an app or Apps Script that requests a sensitive or restricted OAuth scope, but hasn't gone through the Google verification process» [V F4]. La persona ve «no verificada» y entra por «Advanced» → «Go to … (unsafe)» [R]: enseñar a aceptar lo que usan los estafadores.
- **Permiso.** Según el buscador, `GmailApp.search` pide `https://mail.google.com/`, «Read, compose, send, and permanently delete all your email from Gmail» [V F1 la frase; R el requisito]. Presupuesto Familiar declara solo `gmail.readonly` («View your email messages and settings») [V F1, F7]; que alcance: [NV]. Mandar a nuestro servidor pide `script.external_request` [V F8].
- **Cuotas** (consumo): 90 min/día de activadores, 20 activadores, 6 min por ejecución [R F13; página oficial bloqueada]. Cada 5 minutos cabe [I].
- **¿Verifica Google?** No «nuestra» app: cada persona es dueña de su copia y no hay token nuestro [I]. Choque con la política por distribución masiva: [NV]. Teléfono: [NV].
- **A favor [I]:** filtra remitente y asunto antes de mandar; cerrar el paquete antes de salir no es nativo: [NV].

---

## 3. Outlook / Hotmail

**¿Graph crea la regla?** Sí. «Create rule», `POST /me/mailFolders/inbox/messageRules`: «Delegated (personal Microsoft account) | MailboxSettings.ReadWrite» [V F9]. Acciones `forwardTo` y `redirectTo`; condiciones `fromAddresses`, `senderContains`, `subjectContains` [V F9].

- **Permiso.** «Read and write user mailbox settings»: «create, read, update, and delete user's mailbox settings. Does not include permission to send mail»; delegado sin administrador; «available for consent in personal Microsoft accounts» [V F9]. No lee el correo.
- **¿Verifica Microsoft?** No hay auditoría obligatoria. Verificar al publicador es gratis, pero pide cuenta de socios, cuenta de trabajo, dominio propio y MFA: «Apps that are registered by using a Microsoft account can't be publisher verified» [V F10]. Sin eso, el consentimiento dice «Unverified» en vez del publicador [V F10]; en cuentas personales: [NV].
- **Riesgo.** Con ese permiso se crea una regla que desvía todo el correo [I]. Lo sano: usar el token una vez, en el teléfono, sin que llegue al servidor [I]. Inicio de sesión por redirección en la app instalada: [NV].
- **¿Outlook.com bloquea el reenvío externo?** No del todo, pero lo apaga por seguridad. Moderador de Microsoft, 21 set 2026: «Outlook.com officially supports automatic forwarding from this page and may require identity verification or two-step verification»; y «If support confirms that security protection is repeatedly disabling external forwarding, there is no user setting that can force it to remain enabled» [V F11]. Otro, 19 mar 2026: puede apagarse «if Microsoft asks for an extra sign-in verification step or if the destination mailbox rejects forwarded messages» [V F11]. Si una regla de Graph recibe el mismo trato: [NV].
- **Pasos:** «Conectar Outlook» → iniciar sesión → aceptar: **3–6 toques** [I; no comprobado en iPhone]. Manual (Configuración → Correo → Reglas [V F11]): ~12 [I].

---

## 4. iCloud Mail

- **Sin automatización.** El perfil de Mail «configure[s] POP or IMAP mail accounts»; sin ajustes de reglas ni reenvío, y con inscripción por administración de dispositivos [V ausencia F12]. Enlace o esquema que cree la regla: no hallé [NV].
- **Manual, con novedad.** Reenviar todo: icloud.com/mail → Ajustes → «Mail Forwarding» → «Forward my email to» [V F12]; la página no describe verificar la dirección [V ausencia; producto: NV]. **Desde el iPhone:** «Settings app… tap your name, then tap iCloud. Below Saved to iCloud, tap Mail, tap iCloud Mail Rules, then tap Add Rule»; reglas para «move, delete, forward, or mark»; «up to 15 minutes» [V F12, guías de iOS 26 y 27; la de iOS 18 no devolvió la página].
- Cada regla trae una condición de «Message» [V F12]: probablemente una regla por remitente, ~12 toques cada una [I]. Sin pantalla de permiso ni verificación de Apple.

---

## 5. Tabla final

| Proveedor · camino | Pasos | ¿Teléfono? | Permiso y aviso | ¿Verifica Google o Microsoft? | Qué ve el servidor | Fruto seguro |
|---|---|---|---|---|---|---|
| Gmail · reenvío manual guiado | ~24 | Casi seguro computadora [V F2; R] | Ninguno | No | Correo del banco en claro al llegar, más el de verificación | No |
| Gmail · reenvío con verificación automática | ~17–19 | Igual; enlace automático [NV] | Ninguno; quizá «Verify it's you» [R] | No | Igual | No: casi 20 toques |
| Gmail · filtro por API | ~16 | La dirección se agrega en Gmail web | `gmail.settings.basic`; «unverified app» [V F4] | **Sí**: ~6 semanas y auditoría anual, o tope de 100 | Un token que puede desviar todo el correo | No |
| Gmail · Apps Script | ~13 | [NV] | «No verificada» + permiso amplio [V F4] | No nuestra; la advertencia la ve cada persona | Solo lo que el script manda | No |
| Outlook · reenvío manual guiado | ~12 | [NV] | Ninguno; Microsoft puede apagarlo [V F11] | No | Correo en claro al llegar | Medio-bajo |
| Outlook · Graph | 3–6 | Probable [I; NV] | «Read and write user mailbox settings»; «Unverified» [V F9, F10] | No obligatoria; publicador gratis pero con cuenta de trabajo y dominio [V F10] | Lo reenviado; del token, nada si queda en el teléfono [I] | **Medio**: si hay muchos Hotmail y no apagan la regla [NV] |
| iCloud · reglas del iPhone | ~12 por regla | **Sí**, iOS 26+ [V F12] | Ninguno | No aplica | Correo en claro al llegar | Medio-bajo |
| iCloud · automático | No existe [V ausencia F12] | — | — | — | — | — |

### Recomendación en tres líneas (fruto seguro y una sola configuración)

1. **No construyas «automatizar el reenvío» para Gmail personal:** lo difícil no tiene vía automática y el filtro por API cuesta un permiso restringido. Solo vale que el servidor lea la verificación y la app la muestre (o la siga, si la prueba de 5 minutos lo permite): de ~24 a ~17–19 toques, aún mucho para el barbero.
2. **Lo único que se automatiza de verdad es Outlook/Hotmail con Graph** (3–6 toques, sin auditoría, token fuera del servidor), solo si la encuesta de la beta dice que muchos lo usan; iCloud queda guiado desde Ajustes; Apps Script, no.
3. **Con tu criterio, el correo no es el fruto seguro:** «¿Ya pagaste?» y «Por confirmar» (A5, camino 1) no piden configuración; dejá el reenvío como opción para quien tenga computadora, y decidilo con la encuesta (qué correo usan, si tienen computadora).

---

## Lo que no se sabe

- Si un GET al enlace de verificación de Gmail la confirma sin sesión ni «Confirm» [NV]; prueba en §1b.
- Si Gmail web se puede configurar desde Safari del iPhone en «sitio de escritorio» y si `#settings/fwdandpop` sobrevive [NV].
- Si el importador de filtros aplica `forwardTo` [R].
- Si una regla de Graph en una cuenta personal reenvía de verdad a una dirección externa y si Microsoft la apaga como a las manuales [NV]; prueba en tu Hotmail con el Explorador de Graph, si abre.
- Si el consentimiento de Microsoft en cuentas personales dice «Unverified»; cómo se ve en iPhone [NV].
- Si `GmailApp` funciona con solo `gmail.readonly`; Apps Script desde el teléfono [NV].
- Cuántos usan Gmail, Hotmail o iCloud y cuántos tienen computadora: sin dato (preguntas de la encuesta).

## Fuentes evaluadas

- **F1.** Documento de descubrimiento de la API de Gmail (www.googleapis.com, rev. 20260928). Primaria; dice qué métodos y permisos hay, no su categoría de verificación.
- **F2.** Ayuda de Gmail, reenvío (support.google.com/mail/answer/10957). Primaria.
- **F3.** Ayuda de Gmail, filtros (answer/6579). Primaria.
- **F4.** Ayuda de Google Cloud: permisos restringidos, cuándo no hace falta verificación, apps sin verificar, evaluación de seguridad y preguntas frecuentes (support.google.com/cloud). Primaria; sin detalle de Apps Script.
- **F5, F6.** README de gmailctl y código de gmail-britta con un `mailFilters.xml` de ejemplo (raw.githubusercontent.com). Código abierto ajeno: prueba que el formato existe, no que el importador de hoy lo acepte.
- **F7.** Presupuesto Familiar, README y manifiesto. Proyecto tico abierto; no sé si está en uso.
- **F8.** Tipos de Apps Script (npm). Copian la documentación; secundaria.
- **F9.** Microsoft Learn y su fuente en GitHub: «Create rule», acciones, condiciones y permisos. Primaria.
- **F10.** Microsoft Learn: verificación de publicador, registro de apps, consentimiento. Primaria.
- **F11.** Microsoft Q&A, hilos de 2026; cito solo a moderadores. Semioficial: foro, no política.
- **F12.** Apple Support: guía de iCloud, guía del iPhone (iOS 26 y 27) y carga útil de Mail. Primaria.
- **F13.** Buscador. Resúmenes automáticos que pueden equivocarse (uno contradijo la lista de Google); lo que solo salió de ahí lleva [R].
- **F14.** Informes previos del repositorio (`comprobantes-A.md`, `comprobantes-SINTESIS.md`, `A5-camino-por-correo.md`, `A4-bancos-ticos.md`). Lo de iCloud quedó viejo.

## Hosts bloqueados

No rodeé ninguno. Con `curl` respondieron `support.google.com` (el lector web de la herramienta lo bloquea), `support.apple.com`, `learn.microsoft.com`, `www.googleapis.com`, `raw.githubusercontent.com` y `registry.npmjs.org`. Bloqueados: `developers.google.com`, `developers.cloudflare.com`, `support.microsoft.com`, `mail.google.com`, `script.google.com`, `docs.google.com`, `knowledge.workspace.google.com`, `www.google.com` (destino de la redirección de `support.google.com/a/answer/162106`), `groups.google.com`, `workspaceupdates.googleblog.com`, `lkml.rescloud.iu.edu`, `www.askdavetaylor.com`. `github.com` no sirvió y la herramienta de GitHub solo llega a este repositorio. Abrirlos permitiría leer las cuotas de Apps Script y el correo real de verificación.

## Cómo llegué aquí

- **Supuse** que el barbero tiene teléfono y quizá no computadora, y que «una sola configuración» pesa más que «cero toques por correo». Por eso cuento toques.
- **Pesé más** las frases de Google, Microsoft y Apple que el buscador. Me corrigió la página de permisos: yo recordaba `gmail.settings.basic` como «sensible», y es «restricted».
- **Dudo** de tres cosas: si un GET confirma el enlace, si Gmail se configura desde el navegador del teléfono y si Microsoft deja viva una regla hecha por Graph. Cada una, con una prueba de 5 minutos en cuentas tuyas.
- **Sesgos:** vengo de informes que ya inclinaban hacia «Pegar» y «¿Ya pagaste?», y eso me empuja a subestimar el reenvío. Mi cuenta de toques sale de pasos escritos, sin persona delante; por eso difiere del 12–15 anterior.
