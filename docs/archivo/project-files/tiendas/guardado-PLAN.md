# Guardado de la app de tienda · plan (14 nov 2026)

Pedido de Wil (14 nov, 09:41Z): «quiero que se puedan guardar datos siempre de forma local y segura».
Esto es una propuesta. No toca `app/index.html`. El hilo de App lo pasa al spec, Wil lo aprueba y después se construye.

## 1. Cómo guarda la app hoy (v7.115)

- Todo el plan va en **una clave**, `homecoming.v7.proto`: un JSON de unos 1,4 KB con el ejemplo. Un usuario con 15 deudas y 10 años de pagos llegaría a unos 200 KB.
- Hay otras claves pequeñas: `.wiz`, `.wizPausa`, `.onb`, `.cal`, `.fb`, `.sync`.
- La app usa `localStorage` en 26 llamadas: 7 `getItem`, 7 `setItem` y 12 `removeItem`. Todas son síncronas.
- Si el teléfono no guarda, sale el aviso `save_fail`. Esto viene de la v7.114, spec 6bq.1.
- **Riesgo hallado (A1):** si el JSON guardado no se puede leer, `load()` carga el ejemplo con la bienvenida. El primer guardado pisa el dato dañado. Ese dato se pierde para siempre.
- **Riesgo de la tienda (A2):** dentro de la app empacada, el sistema puede borrar el `localStorage` del WebView. Lo dice la documentación de Capacitor.

## 2. Qué propongo

Una capa, `HCStore` (prototipo en `hcstore.js`), con las mismas tres funciones que `localStorage`. La app cambia `localStorage.` por `HCStore.` en las 26 llamadas y nada más. Cada dato queda en **dos copias**:

| Copia | Dónde vive | Para qué |
|---|---|---|
| WebView | `localStorage` | Se escribe al instante, sin esperar. |
| Nativa | Capacitor Preferences: UserDefaults en iPhone, SharedPreferences en Android | No la borra el sistema. Sobrevive si se borra la del WebView. |
| «Al abrir» | Nativa, clave `~abrir` | Los datos como estaban al abrir la app. Compite con las otras dos: sirve si el WebView perdió lo último y la nativa salió dañada. |

Reglas (versión 2, después de la primera ronda de pruebas adversarias; ver «Historia» abajo):
1. **Sobre con número y suma.** Cada copia se guarda como `hc1|n|suma|tipo|valor`. El número `n` crece con cada cambio y nunca es menor que la hora en milisegundos. Al abrir, gana la copia sana con el `n` más alto. La suma cubre la clave, `n`, el tipo y el valor. Así descubre una copia cortada, una cambiada (también si se cambió solo `n`) y una de otra clave. Un `n` de más de 16 cifras, mayor que 9×10^15 o más de 100 años adelante de la hora del teléfono cuenta como dañado: así un sobre falso con un `n` enorme no bloquea los guardados que vienen.
2. **Sin sobre no vale.** Un texto sin sobre, en cualquier copia, cuenta como dañado. La primera versión de tienda ya trae HCStore, y los datos de la PWA pasan con el archivo de respaldo.
3. **Lo dañado nunca se pisa.** Va a `~danado` en su propio sobre (escapado), una sola vez: un segundo daño no pisa el primero. El rescate es exacto hasta 1.000.000 de caracteres; ese sobre puede medir hasta 6 veces eso, porque escapar agranda. Esto arregla A1. La app también tiene que dejar de pisar: si `load()` no puede leer, no guarda el ejemplo encima.
4. **Borrar deja una lápida.** Es un sobre sin datos, así una copia vieja no vuelve a aparecer. «Borrar todo» quita también `~abrir` y `~danado`, y también las claves que salieron dañadas y no se cargaron. No queda ningún dato del usuario.
5. **Caracteres que rompen Android.** Algunos caracteres, como `\u0000`, otros de control, los sustitutos sueltos, U+FFFE y U+FFFF, no caben en el XML de SharedPreferences. Si uno entra, el archivo puede quedar ilegible y se pierden **todos** los datos. HCStore los escapa en toda copia que escribe, también en `~danado`.
6. **La cola nativa.** Los cambios van al teléfono uno detrás de otro y el último gana. El que ya va en camino no se cambia: el nuevo va detrás. Si falla, se reintenta con espera creciente, hasta 4 s entre intentos.
7. **Cuándo falla guardar.** Una escritura nativa es asíncrona: cuando `setItem` termina, todavía no se sabe si llegó. Entonces:
   - si no hay copia nativa, `setItem` lanza cuando el WebView no guarda, como hoy;
   - si hay copia nativa, `setItem` y `removeItem` no lanzan por el WebView lleno. Si la nativa falla 3 veces seguidas y hay un cambio (un dato o un borrado) que solo vive en la cola, HCStore llama `alFallar()` una vez y la app muestra `save_fail`.
8. **La copia nativa no se pudo leer al abrir.** Cada lectura tiene 3 intentos y un tope de 2 s por intento (un puente que no contesta cuenta como falla). Si una lectura falla las 3 veces: Entonces la sesión queda en **solo lectura**: `getItem` da lo del WebView, `setItem` y `removeItem` lanzan, y nada se escribe en la nativa. Así no se pisan datos buenos que no se vieron, y no se sigue con datos viejos sin saberlo. `estado().natLeido` es `false` y la app tiene que mostrar un aviso, no la bienvenida. «Borrar todo» también se niega en esa sesión, con el mismo aviso. El texto es nuevo y lo aprueba Wil. Propuesta: «No pude abrir tus datos. Cerrá la app y abrila otra vez.»
9. **Tamaño.** El sobre puede tener hasta 1.000.000 de caracteres, menos de 3 MB. Si es más grande, `setItem` lanza. El plan de un usuario grande ronda los 200 KB.
10. **Al irse a segundo plano**, la app llama `HCStore.espera()` en `pause` o `visibilitychange`. Con la cola vacía no hace nada.

Cambios en la app (para el spec del hilo de App):
- Al arrancar: `HCStore.arranca()` (es asíncrona) y **después** `load()` y el resto del arranque. Esto es lo más delicado: hoy todo el arranque es síncrono.
- Si `estado().natLeido` es `false` y no hay datos: el aviso de la regla 8, no la bienvenida.
- `crea({nativo: Capacitor.Plugins.Preferences, alFallar: saveFail})`.
- `load()`: si el JSON no se lee, el texto dañado va a `KEY+'.danado'` y se avisa. No se pisa con el ejemplo.
- `sessionStorage` (la casa de la bienvenida ya vista) se queda como está: no es dato del usuario.
- Los que vienen de la PWA pasan con el archivo de respaldo, que ya existe. El WebView de la app es otro origen y no ve los datos de Safari.

## 3. Lo que esto protege, y lo que no

Protege contra:
- que el sistema borre el WebView;
- cerrar la app a medio guardar: se pierde como mucho el último toque, nunca el plan;
- una copia cortada o cambiada;
- el teléfono lleno, mientras una copia funcione;
- un carácter raro que tumbe el archivo de Android.

No protege contra:
- **desinstalar la app**: las dos copias se van. Solo lo salva el archivo de respaldo o la copia del sistema (iCloud o Google);
- perder el teléfono sin copia;
- alguien que abre la app en el teléfono desbloqueado. Para eso sería un candado con Face ID, que es otra función;
- un teléfono con jailbreak o root.

## 4. Seguridad: qué la da y qué no

- **Nada sale del teléfono.** En la versión de tienda el respaldo está apagado y los recordatorios no usan `/api/cal/`. La prueba `red.py` lo comprueba: recorre la app y falla si sale una sola petición a otro sitio.
- **Quién protege los datos guardados:** el sistema. Cada app vive en su caja y otra app no la puede leer. En iPhone, los datos de una app están cifrados con la clase «Protected Until First User Authentication» si la app no pide otra (guía de seguridad de Apple). En Android, desde la 10 los teléfonos nuevos no pueden usar el cifrado de disco entero, así que usan cifrado por archivo (source.android.com; no lo dice como «obligatorio» con esas palabras).
- **La suma no es seguridad.** Quien pueda escribir en la caja de la app puede rehacer la suma. Sirve para no cargar basura, nada más.
- **Lo que llega de afuera** (archivo, respaldo) ya pasa por `okFile` y `okShared`, y se escapa con `esc()`. Las pruebas `seguridadtest.py` y `v745` lo cubren. HCStore no lo cambia.

## 5. Decisiones para Wil

- **D1. ¿Cifrado propio, además del del teléfono?** **DECIDIDO: no, solo el del teléfono** (Wil, tarjeta, 14 nov 2026 14:37:03Z). Recomendé **no**. El teléfono ya cifra la caja de la app. Una llave propia en el llavero (Keychain o Keystore) abre una forma nueva de perder todo: al pasar a un teléfono nuevo desde una copia sin cifrar, la llave no viaja y los datos quedan ilegibles. Contra root o jailbreak tampoco sirve mucho, porque la llave se saca igual.
- **D2. ¿Copias del sistema (iCloud, Google)?** Recomiendo **dejarlas encendidas**. Así cambiar de teléfono no borra el plan. En Android la copia viene encendida, incluye las Preferences, tiene un tope de 25 MB y va cifrada de punta a punta con el PIN del teléfono, en Android 9 o más y si hay bloqueo de pantalla (developer.android.com, Auto Backup). Falta confirmar cómo se declara en la ficha de datos de Google (punto 7).
- **D3. ¿Candado con Face ID al abrir?** Es una idea para después de la tienda. Es una función nueva y necesita su spec.

## 6. Pruebas

En `tiendas/guardado/pruebas/`:
Las dos primeras las escribió un agente que no construyó HCStore, desde este plan.

| Prueba | Qué hace | Resultado (14 nov, versión 3) |
|---|---|---|
| `estres.js` | Miles de tandas al azar con un teléfono simulado: demoras, fallas, cierres a medio guardar, el WebView borrado por el sistema, copias dañadas, lecturas que fallan y la hora que salta ±3 días. Después de cada cierre, al abrir sale el último dato o uno que de verdad era el más nuevo guardado; nunca basura, nunca otra clave. | 3000 de 3000 (dos semillas); 10000 de 10000 con las semillas 1 a 4 y con daños de un carácter |
| `seguridad.js` | 74 casos: caracteres raros, tamaños en el tope, sobres falsos, rescate de lo dañado, «Borrar todo» sin restos, claves de otros, la cola, lecturas que fallan o no contestan, solo lectura. | 74 de 74 |
| `red.py` | La app real (v7.115) en Chromium: datos de ejemplo con nombres que solo existen en ese teléfono y 200 toques al azar. Falla si sale algo a otro sitio o un nombre en una petición. Trae un control que manda algo a propósito, para ver que la prueba sí lo detecta. | 4 de 4, con 3 semillas |

Mutantes: siete copias rotas a propósito de HCStore (sin la suma, sin escapar, sin el seguro de solo lectura, sin `alFallar`, y otras). Las pruebas las detectan todas.

Uso: `node tiendas/guardado/pruebas/estres.js` (N, SEMILLA, CORRUPCION, FALLA_LECTURA), `node tiendas/guardado/pruebas/seguridad.js` (SOLO=c05), `python tiendas/guardado/pruebas/red.py` (PASOS, SEMILLA, MODO=tienda).

Lo que **no** se puede probar aquí: un iPhone o Android real, UserDefaults y SharedPreferences de verdad, y la app matada por el sistema. Eso se prueba en un teléfono cuando exista el proyecto de Capacitor. La lista va en el punto 8.

## 7. Lo que no pude confirmar

- Si la copia de Android (Auto Backup) cuenta como «recoger datos» en la ficha de Google. La ayuda de Google dice que «recoger» es mandar datos fuera del teléfono, y que lo que solo se procesa en el teléfono no se declara. No habla de la copia del sistema.
- Si UserDefaults va en la copia de iCloud y de la computadora. Lo creo, pero no lo leí en una fuente de Apple.
- Si iOS guarda el `localStorage` del WebView en la copia de iCloud. Para el plan no importa, porque la copia nativa sí va.

## 8. Para probar en el teléfono (cuando exista el proyecto)

1. Anotar una deuda, cerrar la app a la fuerza enseguida y abrir. La deuda está o falta solo el último toque.
2. Borrar los datos del WebView (Android: Ajustes › Apps › almacenamiento web, o una prueba con `WebStorage.deleteAllData()`). El plan sigue ahí.
3. Llenar el almacenamiento del teléfono y anotar un pago. Se guarda, o sale «save_fail».
4. «Borrar todo» y revisar las Preferences (Xcode o `adb`). No queda ningún dato.
5. Cambiar de teléfono con la copia del sistema. El plan llega.

## Fuentes (leídas el 14 nov 2026)

- Capacitor, Preferences: https://capacitorjs.com/docs/apis/preferences. Dice que el sistema puede borrar `localStorage`, que hay que usar Preferences, que se borra al desinstalar y que no es una base de datos. Es la documentación oficial de quien hace la herramienta: puede querer vender su suite de seguridad paga, que menciona en la guía de almacenamiento.
- Capacitor, guía de almacenamiento: https://capacitorjs.com/docs/guides/storage. Dice que el sistema recupera el espacio de los WebView si el teléfono se llena.
- Código de `@capacitor/preferences` 8.0.1, leído del paquete de npm: Android usa `SharedPreferences` con `apply()`, y iOS usa `UserDefaults.standard` con el prefijo `CapacitorStorage.`. Es fuente primaria.
- Android, `SharedPreferences.Editor`: https://developer.android.com/reference/android/content/SharedPreferences.Editor. `apply()` guarda en memoria al instante y escribe al disco después, sin avisar si falla. Es la base de la regla 7.
- Android, Auto Backup: https://developer.android.com/identity/data/autobackup.
- Android, cifrado: https://source.android.com/docs/security/features/encryption.
- Apple, clases de Data Protection: https://support.apple.com/guide/security/data-protection-classes-secb010e978a/web.
- Google Play, ficha de datos: https://support.google.com/googleplay/android-developer/answer/10787469. Solo se leyó la mitad de la página palabra por palabra; el resto llegó resumido.

Sin probar en esas fuentes: que un `\u0000` deje ilegible el XML de SharedPreferences. Lo sé por reportes de desarrolladores y por cómo funciona XML 1.0, no por una página de Google. Igual se escapa, porque escapar no cuesta nada.

## Historia

- **14 nov, versión 1.** Un agente que no construyó HCStore escribió `estres.js` y `seguridad.js` desde este plan. Resultado: 1579 de 3000 y 46 de 64. Halló 9 errores reales. Dos eran graves: después de una pausa sin cambios, nada llegaba más a la copia nativa; y un error al leer la nativa al abrir hacía pisar datos buenos. También: la suma no cubría `n` ni la clave, se aceptaba basura como valor viejo, `~danado` se escribía sin escapar, «Borrar todo» dejaba claves dañadas y el tope de tamaño se medía antes de escapar.
- **14 nov, versión 2.** Se arreglaron los 9. Las reglas 1, 2, 3, 7, 8 y 9 cambiaron. El mismo agente ajustó sus pruebas a la versión 2 y volvió a atacar: 3000 de 3000 y 69 de 74. Quedaban 5 fallas: un puente que no contesta dejaba la app sin abrir; un borrado que solo vivía en la cola no avisaba; lo dañado podía no caber o salir cortado; un `n` enorme y falso bloqueaba todo. También vio que leer todo junto dejaba demasiadas sesiones en solo lectura, y que «~abrir» perdía contra una copia más vieja.
- **14 nov, versión 3.** Arreglados los 5 y los dos últimos puntos. Resultados en el punto 6.
