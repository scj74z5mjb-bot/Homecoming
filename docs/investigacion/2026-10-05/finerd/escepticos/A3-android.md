# Escéptico · A3 Android

Fecha: 2026-10-05. Reviso `../A3-android.md` sin cambiarlo. Marcas: [V] fuente primaria leída por mí · [R] solo resumen (buscador o WebFetch) · [I] inferencia mía · [NV] no verificado.
Abrí de nuevo, con curl, cada fuente primaria que respondió y busqué las citas textuales. Nada se probó en Android: **no comprobado en Android**; lo de Safari, **no comprobado en iPhone**.

## Veredicto corto

El informe es sólido en lo técnico: casi todas las citas existen palabra por palabra y el hallazgo del service worker es cierto. Pero tiene **un dato falso que decide algo** (la verificación de desarrolladores fuera de Play), **una recomendación que se contradice sola** (Share Target por GET «con `#`»), y **un hueco grande** para Costa Rica: en los Samsung el navegador por defecto es Samsung Internet, y ahí «abrir URL» no cae en el almacenamiento de Chrome.

## Tabla

| Afirmación | Veredicto | Evidencia |
|---|---|---|
| `sw.js` v7.55 trata `/` como `./index.html` y pide la navegación a la red primero; la copia sale a los 3 s; POST pasa directo | **Confirmada** [V] | `copia/app/sw.js` líneas 10, 11, 13, 15–16. La consulta `?text=` viaja en `fetch(r)`. |
| Por eso el texto compartido por GET llega a Netlify | **Confirmada** como mecanismo [V código]; que quede guardado: no pude verificar [NV] | Mismo archivo. Ojo: sin service worker (primera visita) también viaja; no es culpa solo del `sw.js` [I]. |
| «Share Target por GET con el texto en `#`» (Lo esencial y recomendación) | **Refutada por el propio informe** | La línea 52 dice bien: «Share Target por GET no puede usar `#`: siempre arma `?`». El `#` solo sirve para Atajo y automatizadores. Para Share Target las opciones reales son GET + arreglo en `sw.js`, o POST atendido en el service worker (que nunca toca la red) [I]. |
| «Desde el 30 set 2026 Android exige desarrolladores verificados en Brasil, Indonesia, Singapur y Tailandia» para **APK suelto** | **Refutada** | FAQ de verificación [V], respuesta del 15 jul 2026: «The September 30, 2026 deadline only applies to the specific participating stores… if users sideload your app directly, these new verification requirements won't apply to your app yet.» Lo global es «in 2027». ADB nunca la pide. |
| Cuenta de distribución limitada gratis, hasta 20 dispositivos, sin identificación; la completa US$25 | **Confirmada** [V] | Página de distribución limitada (actualizada 2026-09-30): «Share apps with up to 20 devices», «you don't need to provide a government ID». FAQ (18 jun 2026): «$25 fee for the Full Distribution account». |
| Play cobra US$25 | **Confirmada solo de rebote** [V] | La única fuente es la FAQ de verificación («similar to Play's $25 registration fee»). La ayuda de Play está bloqueada. |
| Solo un `share_target` por manifiesto; `url` vacío en Android; hay que agregar a inicio | **Confirmada** [V] | Chrome, «Web Share Target», texto literal. Página fechada 2019-11-08 (vieja, el informe lo dice). |
| Share Target solo con WebAPK y ChromeOS | **Confirmada** [V] | web.dev «OS Integration», texto literal. El informe dice «Fecha no vista»: es **2022-04-15**. |
| Solo Chrome con GMS y Samsung Internet en Samsung hacen WebAPK; el resto pone acceso directo | **Confirmada** [V] | MDN «Making PWAs installable», texto literal (el informe la leyó «vía resumen», pero la cita es exacta). |
| «Firefox, Edge, Opera… no aparecen en Compartir» marcado **[V MDN, web.dev, Chromium]** en Lo esencial | **Mal marcada; Opera en duda** | MDN dice «acceso directo», no «no aparece en Compartir»: eso es [I] (el cuerpo del informe sí lo marca [I]). Firefox sí está [V] por BCD («parses, but has no effect»). **Opera**: el mismo BCD dice `opera_android: 63` (soporta). El informe cita ese 63 y no explica el choque con MDN. |
| BCD: Samsung «mirror», WebView no, Safari iOS no, experimental | **Confirmada** [V] | `share_target.json` crudo, leído entero. |
| Plantilla WebAPK: `SEND` + `text/plain`, filtro `VIEW` con `autoVerify` | **Confirmada** [V] | `shell_apk/AndroidManifest.xml` líneas 56–61 y 124–128. |
| web.dev WebAPK: filtros para todo el alcance, almacenamiento compartido con Chrome, borrar perfil borra el WebAPK, barra de direcciones abre Chrome | **Confirmada** [V] | Las cuatro citas están textuales. Página de 2017-05-21. |
| «Abrir una URL con el dato sirve en Android aunque abra en Chrome» | **Incompleta, riesgo real** [I] | Solo si el navegador por defecto es Chrome. En Samsung el predeterminado suele ser Samsung Internet [NV]: el enlace abriría ahí, con **otro** almacenamiento, y el dato no llegaría a la PWA instalada desde Chrome. El informe no lo considera. |
| Android 12: intento web genérico va al navegador si la app no está aprobada | **Confirmada** [V] | Cambios de comportamiento de Android 12, texto literal. Si el WebAPK queda aprobado: no pude verificar; la búsqueda no trajo nada primario [NV]. El [NV] del informe es honesto. |
| «La consulta no entra en esa comparación» [V Android `<data>`] | **Imprecisa** | Desde API 35 (Android 15) existen `android:query`, `queryPrefix`, `fragment`… [V página `<data>`]. El filtro del WebAPK no los usa, así que la conclusión vale, pero la frase general ya no es cierta. |
| Android 15 tapa OTP a apps no confiables que leen notificaciones | **Confirmada** [V] | Cambios de Android 15, «redacting OTPs from notifications accessible to untrusted apps». |
| Poca RAM y Android 10 o anterior: sin acceso a notificaciones | **Confirmada** [V] | `NotificationListenerService`: «cannot get notification access… on low-RAM devices running Android Q (and below)». |
| Play limita SMS salvo excepciones del Help Center | **Confirmada** [V] | «Permissions used only in default handlers», texto literal. La excepción «money management» sigue [R]. |
| TWA: definición, «no direct access… cookies and localStorage», datos por URL | **Confirmada** [V] | Chrome TWA (2020-02-04), textual. Falta: «available in Chrome on Android, version 72 and above». |
| «La TWA corre en Chrome y usa el mismo almacenamiento que la PWA» | **Parcial** [I] | La TWA abre en el navegador que la soporte (puede no ser Chrome); el almacenamiento es el de **ese** navegador. Mismo hueco que Samsung. |
| Bubblewrap trae `shareTarget`, `enableNotifications`, `fallbackType`, ubicación, cobros | **Confirmada**, cita imprecisa [V] | Está en `packages/cli/README.md`, no en el README raíz que cita el informe. |
| Tasker ₡2.200, 1 M+, 4,8★, 24 feb 2026 | **Confirmada** [V] | Ficha de Play CR: «Comprar por ₡2 200,00», «Última actualización 24 feb 2026». |
| MacroDroid gratis con anuncios, 5 macros, Pro «pequeña tarifa única», 10 M+, 4,5★, 8 set 2026 | **Confirmada** [V] | Ficha de Play CR, textual. |
| Samsung Internet bloqueado en Android 14+ (#123, 10 abr 2026, sin respuesta) | **Confirmada como reporte** [R] | github.com me dio 403 con curl; WebFetch lo resumió igual. La causa («targetSdk viejo») es hipótesis del usuario: Android 14 bloquea apps con `targetSdk` menor a 23, no «menor a 34» como dice el reporte [NV, de memoria]. |
| «12–20 toques» (Lo esencial, [R]) contra «14 a 18 toques» (cuerpo, [I]) | **Inconsistente** | Mismo dato con dos rangos y dos marcas. Ninguno medido. Es [I]. |
| Notificación del banco no se puede compartir | **No pude verificar** [I] | Sin fuente primaria. Contradice a 2026-09-28 (`1-captura-y-ocr.md` línea 148: «una notificación compartida desde la app del banco»), y el informe no lo dice en su fuente 20. |
| 30 oct 2025 declaración financiera; 12 personas × 14 días; política de notificaciones | **No pude verificar** [R] | support.google.com bloqueado también para mí. Bien marcado [R]. |

## Lo que faltó

- **El repositorio W3C de Web Share Target está archivado desde el 30 jun 2026** («archived by the owner on Jun 30, 2026», [R] vía WebFetch). El informe de 2026-09-28 ya lo decía; A3 no lo menciona. Junto con «experimental» en BCD y páginas de Chrome de 2019, pesa para invertir en esto.
- **Navegador por defecto en Samsung** y su efecto en «abrir URL» y en TWA (ver tabla). En Costa Rica Samsung es marca fuerte [NV]; hay que probarlo.
- **POST como camino privado:** con POST el service worker atrapa el envío y nada sale a la red. El informe lo descarta por «más código», pero es la única forma de Share Target sin depender de que el arreglo de GET no tenga huecos (primera apertura sin service worker, service worker caído) [I].
- Que la primera navegación **sin** service worker activo también manda la consulta a Netlify [I]; el arreglo en `sw.js` no la cubre.
- Corrección explícita a 2026-09-28: la tabla de ese informe dice Share Target «Privacidad: Total»; con el `sw.js` actual no es así cuando hay red.
- Fecha de web.dev «OS Integration» (2022-04-15).
- Paso de prueba: compartir con el navegador por defecto en Samsung Internet y Chrome instalado al lado.

## Correcciones concretas

1. Línea 15. Cambiar «**Share Target por GET con el texto en `#` o con el service worker arreglado** es lo único barato» por «**Share Target por GET con el service worker arreglado** (Share Target no puede usar `#`; el `#` sirve solo para Atajo y automatizadores), o por POST atendido en el service worker, es lo único barato».
2. Línea 146. Cambiar «desde el 30 set 2026 Android exige desarrolladores verificados en Brasil, Indonesia, Singapur y Tailandia; **en 2027, en todo el mundo**» por «desde el 30 set 2026 la verificación se exige solo para instalar desde ciertas tiendas en Brasil, Indonesia, Singapur y Tailandia; el APK suelto y ADB todavía no [V FAQ, 15 jul 2026]; **en 2027 se amplía a todo el mundo**».
3. Línea 8. Cambiar «[V MDN, web.dev, Chromium]» por «[V MDN y web.dev que solo WebAPK recibe; V BCD para Firefox; I para Edge, Opera y Huawei; BCD dice que Opera Android sí lo soporta desde la 63, sin probar]».
4. Línea 12. Agregar al final: «Ojo: eso vale si el navegador por defecto es Chrome. En un Samsung con Samsung Internet por defecto, el enlace abre ahí, con otro almacenamiento, y la PWA de Chrome no lo ve. [I] Probar.»
5. Línea 13. Cambiar «12–20 toques de configuración» por «unos 14–18 toques (estimado, sin medir)» y la marca «[R]» por «[R] para límites de MacroDroid ([V] Play); [I] los toques».
6. Línea 81. Cambiar «la consulta no entra en esa comparación» por «el filtro del WebAPK no compara la consulta (Android 15 agregó `android:query`, pero el WebAPK no lo usa)».
7. Línea 150. Cambiar «La TWA corre en Chrome y usa el mismo almacenamiento que la PWA» por «La TWA corre en el navegador que la soporte (normalmente Chrome) y usa el almacenamiento de ese navegador».
8. Línea 196. Cambiar «Fecha no vista» por «Actualizada 2022-04-15».
9. Línea 213 (fuente 20). Agregar: «Corregido también: la línea 148 decía que una notificación se puede compartir desde la app del banco; Android no trae Compartir en notificaciones [I]. Y la tabla decía privacidad total: con el `sw.js` de v7.55 no, cuando hay red.»
10. Lo que no sé: agregar «Si el archivo del repositorio W3C (30 jun 2026) anuncia que Chrome dejará la API.»

## Reglas del encargo

- Español con voseo, sin texto de finerd: cumple.
- Imágenes: el informe no usó ninguna (lo dice en «Cómo llegué aquí»). En `imagenes/` no hay archivos `a3-*`: nada que revisar.
- Marcas: buenas en general; dos fallas (línea 8 y línea 13, arriba).

## Fuentes evaluadas

1. `copia/app/sw.js` y `manifest.webmanifest` (v7.55). Código de Homecoming. Primaria. Abierto.
2. Chrome for Developers, «Web Share Target» (Google, 2019-11-08). Primaria, interesada en su API, vieja. Abierta con curl.
3. web.dev «WebAPKs on Android» (Google, 2017-05-21). Primaria, vieja. Abierta.
4. web.dev «OS Integration» (Google, 2022-04-15). Primaria. Abierta.
5. MDN «Making PWAs installable» (Mozilla y comunidad). Documentación curada, neutral. Abierta.
6. BCD `share_target.json` (Mozilla y comunidad). Datos crudos. Abierto.
7. Chromium `shell_apk/AndroidManifest.xml` y `webapk/README.md` (raw.githubusercontent.com). Código actual. Primaria. Abiertos.
8. Android Developers: cambios de Android 12 y 15, `NotificationListenerService`, `<data>`, «default handlers». Google. Primarias. Abiertas.
9. Android Developers: verificación, FAQ y distribución limitada (Google, 2026). Primarias; Google tiene interés en justificar el control. Abiertas.
10. Chrome «Trusted Web Activity» (Google, 2020-02-04). Primaria. Abierta.
11. Bubblewrap `README.md` y `packages/cli/README.md` (GoogleChromeLabs). Primaria. Abiertos.
12. Fichas de Play CR de Tasker y MacroDroid. Del desarrollador (vende). Primarias para precio. Abiertas.
13. GitHub SamsungInternet/support #123. Reporte de un usuario. No primaria de Samsung. Solo resumen de WebFetch (curl 403).
14. GitHub w3c/web-share-target. Registro del W3C. Solo resumen de WebFetch.
15. Búsquedas sobre WebAPK y Android 12 (Medium, blogs de enlaces). Secundarias, sin nada sobre WebAPK. Solo resumen; no las usé como evidencia.
16. Informe propio 2026-09-28 `1-captura-y-ocr.md`. Contexto. Abierto (líneas con Android y Share Target).

## Hosts bloqueados

- github.com con curl (403); WebFetch sí respondió → [R] para #123 y el repositorio W3C.
- support.google.com (no lo intenté: el encargo lo da por bloqueado) → [R] para política de Play.

## Lo que no sé

- Si un WebAPK queda aprobado para su dominio en Android 12+ (enlaces a la PWA o a Chrome).
- Qué navegador trae por defecto un Samsung vendido en Costa Rica hoy.
- Si Netlify guarda la consulta en algún registro.
- Si Opera Android de verdad aparece en Compartir (BCD dice sí, MDN dice acceso directo).
- La causa real del bloqueo de Samsung Internet.
- Todo: **no comprobado en Android**; lo de Safari, **no comprobado en iPhone**.

## Cómo llegué aquí

- **Supuestos:** que una cita textual encontrada en la página bajada hoy confirma el [V], aunque el autor la haya leído por resumen; que «participating stores» no incluye el APK suelto (la FAQ lo dice expreso).
- **Qué pesé más:** lo que decide plata o camino para Wilmer (verificación de desarrolladores, recomendación final) y las contradicciones internas, por encima de detalles de fechas.
- **Dudas:** lo de Samsung Internet como predeterminado es inferencia sin fuente; lo marqué [I]/[NV]. El límite de `targetSdk` de Android 14 lo digo de memoria.
- **Sesgos:** como escéptico busco fallas; pude ser duro con la línea 15, que quizás solo está mal redactada. El informe original es mejor que el promedio en marcar lo que no sabe.
