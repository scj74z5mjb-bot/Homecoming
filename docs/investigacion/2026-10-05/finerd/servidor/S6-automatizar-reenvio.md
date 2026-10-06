# S6 · ¿Se puede automatizar el reenvío del correo del banco?

*Corregido el 6 oct con el veredicto del escéptico (escepticos/S6-automatizar-reenvio.md): 36 cambios.*

6 oct 2026. Responde a Wilmer: «Tal vez esa de reenviar se pueda automatizar? No sé». Solo investigación: no toca la app ni el spec. El reenvío manual lo estudia S3. Marcas: [V] leído en la fuente primaria (con la frase) · [V terceros] frase leída en código ajeno · [V foro] frase leída en un foro de usuarios, que no es política · [R] solo el buscador · [I] inferencia mía · [NV] no verificado. Fuentes F1–F14 al final.

**No comprobado en iPhone ni con cuentas reales de Gmail, Outlook o iCloud.** No creé cuentas ni instalé nada.

---

## Resumen en 8 líneas

1. **Gmail personal: agregar la dirección de reenvío no se automatiza.** La API lo deja solo a cuentas de servicio con «domain-wide authority»; la ayuda de Google escribe los pasos «On your computer» [V F1, F2].
2. **El correo de verificación llega a nuestra dirección, así que algo nuestro lo tiene que leer.** Tres niveles: la app muestra el código (probable [R]), la app muestra el enlace (1 toque) o el servidor sigue el enlace, que choca con el sellado de S1 y abre la puerta a correos ajenos. Se prefiere el 2; ninguno está probado.
3. **El filtro por API existe, pero no sirve.** `gmail.settings.basic` es «restricted» [V F4]: verificación («6 weeks») y auditoría anual, o tope de 100 personas con aviso de «no verificada» (posible excepción sin servidor [R]). Y la dirección tiene que estar agregada a mano [V terceros F5].
4. **Importar filtros desde XML existe** [V F3], pero es de computadora y no quita pasos. No hay enlace que llene el filtro (el de reenvío solo sale en el buscador [R]).
5. **Gmail, mejor caso: ~17–19 toques** (sin automatizar, ~24) [I], más escribir en la computadora la dirección al azar y el asunto. Contado toque por toque, no como el 12–15 del 29 set.
6. **Apps Script:** sin reenvío, pero pegar código, advertencia de «no verificada» [V F4] y permiso que lee todo el correo. Descartado para el barbero.
7. **Outlook/Hotmail: Graph crea la regla sin entrar a Outlook** (`MailboxSettings.ReadWrite`, válido en cuentas personales y sin administrador) [V F9]. No se sabe si dura: en 2026 hay cuentas personales con reglas de reenvío que se apagan solas, y Graph solo hace reglas, no el reenvío del buzón [V foro F11; I].
8. **iCloud:** no se automatiza, pero desde el iPhone hay pasos: Ajustes → tu nombre → iCloud → Mail → «iCloud Mail Rules» [V F12, iOS 26 y 27]. Son ~18–22 toques por regla [I] y cada regla trae una sola condición.

---

## 1. Gmail personal

### 1a. Agregar la dirección de reenvío

Documento de descubrimiento [V F1]. `forwardingAddresses.create` y `updateAutoForwarding` dicen lo mismo: «This method is only available to service account clients that have been delegated domain-wide authority.»

La «domain-wide delegation» la autoriza un super administrador de Workspace [R F13]; una cuenta @gmail.com no tiene administrador [I]. **No encontré otra vía.** La ayuda de Google solo describe la web: «On your computer, open Gmail» [V F2]. Reenviar un correo suelto no pide configuración: es lo manual de S3 [I].

### 1b. La verificación

Google [V F2]: «After you add a forwarding email address, we send a verification link to the address.» **Esa página no menciona ningún código** (busqué «code»: cero). El correo real trae también «Confirmation code» [R F13: copias en Google Groups, no abrieron]. Zapier dice copiar el código y pegarlo en los ajustes de reenvío de Gmail, y Docparser dice que confirma solo [R; no abrieron].

¿Puede el servidor seguir el enlace solo? **[NV].**

- A favor [I]: el enlace prueba que controlás el destino, que puede ser de cualquier proveedor; no debería exigir sesión de Gmail.
- En contra [R, débil]: un resumen dice que la página pide apretar «Confirm»; un GET no alcanzaría y habría que mandar el formulario (frágil).
- Aparte [R F13, 2023]: Google puede pedir «Verify it's you» (segundo factor) al agregar la dirección o importar filtros.

| Nivel | La persona hace | Estado |
|---|---|---|
| 1. La app muestra el código | Lo escribe en Gmail (~5 toques) | Probable [R] (Zapier, Docparser) |
| 2. La app muestra el enlace | 1 toque; debe abrir sin sesión | [NV] |
| 3. El servidor sigue el enlace | Nada | [NV]; choca con S1 |

**Preferir el nivel 2.** El 3 choca con S1, que sella al llegar: el servidor tendría que leer en claro el correo de Google. Además confirmaría a cualquiera que conozca la dirección, y un tercero podría meter en el buzón sus propios correos del banco, firmados de verdad [I]. El 2 deja a la persona en medio y respeta el sellado. Si se probara el 3: solo con firma válida de Google, y decirle a la persona que el servidor aprende su Gmail [I].

**Prueba de 5 minutos, gratis; la corre quien programa, no Wilmer:** en un Gmail de prueba, agregar otra cuenta propia como reenvío; con `curl -L` y sin cookies pedir el enlace de su correo; mirar si Gmail la marca «verificada». Dice si alcanza con un GET. Si no alcanza (aparece «Confirm»), el nivel 2 sigue en pie y el 3 queda [NV].

### 1c. El filtro por API y el permiso

- ¿Se puede? Sí: `filters.create` pide solo `gmail.settings.basic` y no trae la frase de «service account» [V F1].
- ¿Restringido o sensible? **Restringido.** La página «Restricted Scopes» de Google Cloud lista `gmail.settings.basic` y `gmail.settings.sharing` bajo «The following scopes are categorized as "restricted"» [V F4]. 
- Qué pide [V F4]: «applications requesting access to restricted scopes must undergo an annual security assessment»; verificación: «6 weeks», no garantizado.
- Sin verificar [V F4]: apps personales de menos de 100 usuarios, que «will be allowed to click through "unverified app" warning screens»; el tope vale «over the entire lifetime of the project».
- **Lo que lo arruina:** el `forward` del filtro exige una dirección ya agregada. gmailctl: «The forwarding address must be already in your settings (Forwarding and POP/IMAP > Add a forwarding address)» [V terceros F5]; error 400 «Unrecognized forwarding address» [R]. Lo pesado (1a y 1b) sigue manual y encima se paga el permiso.
- Posible excepción sin servidor [R]: Google pide la evaluación a las apps que acceden «from or through a third-party server»; un filtro hecho desde el teléfono quizá no la necesite, pero las 6 semanas sí. La FAQ de F4 menciona un «free tier 2» que uno escanea solo, contra lo que decía `comprobantes-A.md`. No cambia la recomendación.

### 1d. Importar filtros desde XML

- Existe [V F3]: «Filters and Blocked Addresses» → «Import filters» → archivo → «Create filters». El formato tiene `forwardTo` [V terceros F6]; que el importador la aplique: [R]. Desde el teléfono: [NV]. **No ahorra toques**; sí asegura remitente y asunto bien puestos.

### 1e. Enlaces directos

- Reenvío: `https://mail.google.com/mail/u/0/#settings/fwdandpop` [R F13]; ahorra ~2 toques. En iPhone el `#` puede perderse: [NV].
- El filtro solo afecta correos nuevos [V F3]; el reenvío general «sends all your Gmail messages» [V F2]. La guía tiene que decir «no marqués “Forward a copy of incoming mail”»: si no, viajan hasta los códigos de seguridad.

### 1f. ¿Teléfono? Pasos que quedan

La app de Gmail (iPhone y Android) no trae los controles de reenvío [R F13]; con «sitio de escritorio» en el navegador del teléfono quizá [NV]. Mi cuenta de toques, sobre los pasos de F2 y F3 [I; no probé]:

| Tramo | Sin automatizar | Mejor caso |
|---|---|---|
| En Homecoming: elegir Gmail, copiar dirección (no llega a la computadora) | 2 | 2 |
| Escribir en la computadora: la dirección al azar (~25 caracteres) y el asunto | a mano | a mano |
| Agregar la dirección | 8 | 6 (enlace directo) |
| Verificar | 5 | 0–2 |
| Crear el filtro | 9 | 9 |
| **Total (toques)** | **~24** | **~17–19** |

Se quitan unos 6 de 24; quedan dos pantallas nuevas de Gmail, un posible segundo factor y lo escrito a mano, donde se equivoca la gente. En la guía, para el filtro, usar «Filter messages like these» [V F3]: llena el remitente desde un correo del banco. **Aviso de una semana [V F2]:** Gmail muestra «You are forwarding your email…», y a quien ve ese aviso sin haberlo puesto le dice «Change your password immediately»: presenta el reenvío como señal de robo, y la guía tiene que avisarlo. Para el barbero no es «una configuración».

---

## 2. Apps Script en la cuenta de la persona

Un script busca el correo del banco cada pocos minutos y lo manda por HTTPS a nuestro buzón: sin reenvío ni dirección de entrada [I].

- **Instalación.** Presupuesto Familiar (tico, abierto) [V F7]: hoja nueva → Extensiones → Apps Script → pegar código y manifiesto → «Configurar» → permisos. Más pegar el token del teléfono: ~13 toques [I]. Script suelto: [NV].
- **Pantalla.** «an app or Apps Script that requests a sensitive or restricted OAuth scope, but hasn't gone through the Google verification process» [V F4]. La persona entra por «Advanced» → «Go to … (unsafe)» [R]: enseñar a aceptar lo que usan los estafadores.
- **Permiso.** `GmailApp.search` pide `https://mail.google.com/` («Read, compose, send, and permanently delete all your email from Gmail») [V F1 la frase; R el requisito]. Presupuesto Familiar declara solo `gmail.readonly` [V F1, F7]; que alcance: [NV]. Mandar a nuestro servidor pide `script.external_request` [V F8].
- **¿Verifica Google?** No «nuestra» app: cada persona es dueña de su copia [I]. Cuotas [R F13]: 90 min/día de activadores y 6 min por ejecución; cada 5 minutos cabe [I]. Choque con la política por distribución masiva y uso desde el teléfono: [NV]. Filtra remitente y asunto antes de mandar [I]; cerrar el paquete antes de salir no es nativo: [NV].

---

## 3. Outlook / Hotmail

**¿Graph crea la regla?** Sí. «Create rule», `POST /me/mailFolders/inbox/messageRules`: «Delegated (personal Microsoft account) | MailboxSettings.ReadWrite» [V F9]. Acciones `forwardTo`, `redirectTo` y `forwardAsAttachmentTo` [V F9]. **Elegir `redirectTo` o `forwardAsAttachmentTo`, no `forwardTo`:** reenviar manda un correo nuevo desde el Hotmail y se pierde la firma del banco [I]. Probar DKIM y DMARC con cada banco: el buzón rechaza lo que falla DMARC (A14, `comprobantes-verificacion.md`) y Outlook apaga la regla si el destino rechaza lo reenviado (abajo) [V foro F11]. El filtro de Gmail «effectively redirects… maintaining the original sender» [V F1].

- **Permiso.** «Read and write user mailbox settings»: «Does not include permission to send mail»; delegado sin administrador; «available for consent in personal Microsoft accounts» [V F9]. No lee el correo.
- **¿Verifica Microsoft?** No encontré auditoría obligatoria [I]. Verificar al publicador pide cuenta de socios, cuenta de trabajo, dominio propio y MFA: «Apps that are registered by using a Microsoft account can't be publisher verified» [V F10]. Sin eso, el consentimiento dice «Unverified» en vez del publicador [V F10]; en cuentas personales: [NV].
- **Riesgo.** Con ese permiso se crea una regla que desvía todo el correo [I]. Lo sano sería usar el token una vez, en el teléfono, sin que llegue al servidor [NV].
- **¿Outlook.com apaga el reenvío?** Sí, el de las reglas de cuentas personales [V foro F11]. Moderadora del foro (personal externo; el mismo mensaje dice «this is a user-to-user support forum»), 21 set 2026: «there is no user setting that can force it to remain enabled». Otro, 19 mar 2026: se apaga si piden otra verificación «or if the destination mailbox rejects forwarded messages». **Los hilos:** el del 21 set, cuenta personal, «Mail → Rules → forwarding rule», apagada «about a day later»; el del 20 abr, «personal Outlook.com account», la regla «Forward to Gmail» se apaga «every time I try to enable them», aunque la persona hizo «Sign in and verify». `messageRules` de Graph crea ese mismo objeto [I]. La moderadora recomienda el reenvío del buzón («Settings > Mail > Forwarding»), y Graph no llega ahí: `mailboxSettings` no tiene propiedad de reenvío [V F9]. No hallé bloqueo por defecto en cuentas personales; eso es de Exchange para organizaciones [R]. Que Outlook apague también una regla hecha por Graph: [NV].
- **Pasos:** «Conectar Outlook» → iniciar sesión → «¿Mantener la sesión?» → aceptar una pantalla que dice «Unverified» → elegir el banco: **~7–10 toques, más escribir el correo y la contraseña o un código** [I; no comprobado en iPhone]. La app instalada no comparte la sesión de Safari [I]. Manual (Configuración → Correo → Reglas [V foro F11]): ~12 [I].

---

## 4. iCloud Mail

- **Sin automatización.** El perfil de Mail «configure[s] POP or IMAP mail accounts»; sin ajustes de reglas ni reenvío, y con inscripción por administración de dispositivos [V ausencia F12]. Enlace o esquema que cree la regla: no hallé [NV].
- **Manual, con novedad.** Reenviar todo: icloud.com/mail → Ajustes → «Mail Forwarding» → «Forward my email to» [V F12]; la página no describe verificar la dirección [V ausencia; producto: NV]. **Desde el iPhone:** «Settings app… tap your name, then tap iCloud. Below Saved to iCloud, tap Mail, tap iCloud Mail Rules, then tap Add Rule»; «up to 15 minutes» [V F12, guías de iOS 26 y 27].
- Cada regla trae una sola condición: «the pop-up menu next to Message and the text field» [V F12]. No se filtra por remitente **y** asunto, la defensa de `comprobantes-A.md` (riesgo 1) contra el reenvío de códigos [I]: con «es de BAC» también se van los códigos de seguridad, y el servidor los tiene que botar. Cuenta: Ajustes, nombre, iCloud, Mail, Rules, Add Rule, nombre, menú «Message» y opción, campo y pegar, menú «Action» y opción, campo y pegar, ✓: **~18–22 toques por regla**, más ir y volver a Homecoming (un solo portapapeles) [I]. Sin pantalla de permiso ni verificación de Apple.

---

## 5. Tabla final

| Proveedor · camino | Pasos | ¿Teléfono? | Permiso y aviso | ¿Verifica Google o Microsoft? | Qué ve el servidor | Fruto seguro |
|---|---|---|---|---|---|---|
| Gmail · reenvío manual guiado | ~24, más escribir a mano | Casi seguro computadora [V F2; R] | Ninguno | No | Correo del banco en claro al llegar, más el de verificación | No |
| Gmail · reenvío con verificación asistida | ~17–19, más escribir a mano | Igual; la app muestra el enlace (nivel 2) [NV] | Ninguno; quizá «Verify it's you» [R] | No | Igual | No: casi 20 toques |
| Gmail · filtro por API | ~16 | La dirección se agrega en Gmail web | `gmail.settings.basic`; «unverified app» [V F4] | **Sí**: ~6 semanas y auditoría anual, o tope de 100 | Un token que puede desviar todo el correo | No |
| Gmail · Apps Script | ~13 | [NV] | «No verificada» + permiso amplio [V F4] | No nuestra; la advertencia la ve cada persona | Solo lo que el script manda | No |
| Outlook · reenvío manual guiado | ~12 | [NV] | Ninguno; Microsoft lo apaga solo [V foro F11] | No | Correo en claro al llegar | Bajo: los hilos de F11 son de reglas hechas a mano |
| Outlook · Graph | ~7–10, más correo y contraseña o código [I] | Probable [I; NV] | Leer y escribir ajustes del buzón; «Unverified» [V F9, F10] | No encontré obligatoria [I]; publicador: cuenta de trabajo y dominio [V F10] | Lo reenviado; del token, nada si queda en el teléfono [NV] | **Bajo hasta probarlo una semana**: hay cuentas personales donde la regla se apaga sola [V foro F11] |
| iCloud · reglas del iPhone | ~18–22 por regla [I]; una sola condición | **Sí**, iOS 26+ [V F12] | Ninguno | No aplica | Correo en claro al llegar, con los códigos de seguridad | Bajo |

### Recomendación en tres líneas (fruto seguro y una sola configuración)

1. **Con tu criterio («fruto seguro y una sola configuración»), ningún reenvío de correo es fruto seguro hoy.** Gmail personal no tiene vía automática (~24 toques, o ~17–19 más escribir a mano); Outlook se crea con Graph, pero no se sabe si la regla dura; iCloud pide ~18–22 toques por regla con una sola condición. Apps Script, no.
2. **Lo único que se crea solo es la regla de Outlook, y no se sabe si dura.** Antes de construir, hacer una con el Explorador de Graph en un Hotmail real y mirarla una semana, con `redirectTo` o `forwardAsAttachmentTo`. Para verificar Gmail, el nivel 2 (la app muestra el enlace); el 3 choca con S1.
3. **Lo seguro es «¿Ya pagaste?» con aviso y «Por confirmar»** (A5, camino 1): no piden configuración. El reenvío queda como opción para quien tenga computadora, y se decide con la encuesta (qué correo usan, si tienen computadora).

---

## Lo que no se sabe

- Si un GET al enlace de verificación de Gmail la confirma sin sesión ni «Confirm»; prueba en §1b [NV].
- Si Gmail web se configura desde Safari del iPhone en «sitio de escritorio» y si `#settings/fwdandpop` sobrevive [NV].
- Si una regla de Graph en una cuenta personal reenvía a una dirección externa, sigue viva una semana y pasa DKIM y DMARC con cada banco; cómo se ve el consentimiento «Unverified» en iPhone [NV].
- Si `GmailApp` funciona con solo `gmail.readonly`; Apps Script desde el teléfono [NV].
- Cuántos usan Gmail, Hotmail o iCloud y cuántos tienen computadora: sin dato (preguntas de la encuesta).

## Fuentes evaluadas

- **F1.** Documento de descubrimiento de la API de Gmail (rev. 20260928). Primaria; no dice la categoría de verificación.
- **F2.** Ayuda de Gmail, reenvío (support.google.com/mail/answer/10957). Primaria.
- **F3.** Ayuda de Gmail, filtros (answer/6579). Primaria.
- **F4.** Ayuda de Google Cloud: permisos restringidos, apps sin verificar, evaluación de seguridad y preguntas frecuentes. Primaria; sin detalle de Apps Script.
- **F5, F6.** README de gmailctl y código de gmail-britta con un `mailFilters.xml` de ejemplo [V terceros]: prueba que el formato existe, no que el importador de hoy lo acepte.
- **F7.** Presupuesto Familiar, README y manifiesto. Proyecto tico abierto; no sé si está en uso.
- **F8.** Tipos de Apps Script (npm). Copian la documentación; secundaria.
- **F9.** Microsoft Learn y su fuente en GitHub: «Create rule», acciones, condiciones y permisos. Primaria.
- **F10.** Microsoft Learn: verificación de publicador, registro de apps, consentimiento. Primaria.
- **F11.** Microsoft Q&A, hilos de 2026 (19 mar, 20 abr, 21 set). [V foro]: foro de usuarios, no política; la moderadora es personal externo.
- **F12.** Apple Support: guía de iCloud, guía del iPhone (iOS 26 y 27) y carga útil de Mail. Primaria.
- **F13.** Buscador. Resúmenes automáticos que pueden equivocarse; lo que solo salió de ahí lleva [R].
- **F14.** Informes previos del repositorio (`comprobantes-A.md`, `comprobantes-SINTESIS.md`, `A5`, `A4`). Lo de iCloud quedó viejo.

## Hosts bloqueados

No rodeé ninguno. Respondieron con `curl` Google (ayuda y API), Apple, Microsoft Learn, GitHub raw y npm. Bloqueados, entre otros: `developers.google.com`, `support.microsoft.com`, `mail.google.com`, `script.google.com`, `groups.google.com`, `github.com`. Abrirlos permitiría leer las cuotas de Apps Script y el correo real de verificación.

## Cómo llegué aquí

- **Supuse** que el barbero tiene teléfono y quizá no computadora, y que «una sola configuración» pesa más que «cero toques por correo».
- **Pesé más** las frases de Google, Microsoft y Apple que el buscador. Me corrigió la página de permisos: `gmail.settings.basic` es «restricted», no «sensible».
- **Dudo** de tres cosas: si un GET confirma el enlace, si Gmail se configura desde el navegador del teléfono y si Microsoft deja viva una regla hecha por Graph (una semana, no 5 minutos). El escéptico me corrigió: puse a Outlook como lo único que se automatiza.
- **Sesgos:** vengo de informes que ya inclinaban hacia «Pegar» y «¿Ya pagaste?», y eso me empuja a subestimar el reenvío.
