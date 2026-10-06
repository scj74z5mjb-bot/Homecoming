# A5 · El servidor sí se puede usar: qué camino mirar

6 oct 2026 (noche del 5 en Costa Rica). Sale de la pregunta de Wilmer después de la entrega: «el app ya puede usar un servidor». Corrige el peso que A, SINTESIS y para-wilmer le dieron al servidor. No se construyó nada; no toca el spec. Marcas: [V] leído en la fuente · [R] resumen · [I] inferencia · [NV] no verificado.

## 1. Lo que asumí y por qué cambia

El spec 6j dice que el servidor «guarda solo el paquete cerrado» y que «nosotros no la podemos abrir». Lo tomé como regla dura y por eso el buzón en el servidor quedó en `A-pagos-solos.md` §3 como «decisión de Wilmer» y en la síntesis como «rompe 6j», con «Pegar» (3 toques) como recomendación. Wilmer dice que el servidor se puede usar. Entonces el buzón pasa a ser el camino principal, y lo que hay que decidir es qué puede ver el servidor (§5).

## 2. Qué puede mandar el atajo y adónde

- **A la app instalada, directo: nada.** Una web app no tiene buzón propio; «Abrir direcciones URL» abre Safari, no la app instalada [V guía de Atajos]; el portapapeles cuesta 3 toques.
- **A nuestro servidor: sí.** La acción «Obtener contenido de URL» hace POST con cuerpo JSON [V guía, verificado el 6 oct]. Es lo mismo que hace finerd con el suyo. No hay nada que copiarles: el mecanismo es de Apple; el atajo lo armamos nosotros (disparador → POST a una ruta nuestra con un token del teléfono) y se reparte como enlace de iCloud.
- **Qué recoge la app:** al abrir, pide su buzón, muestra lo que llegó en «Por confirmar» y lo borra del servidor. Un aviso push de la app («Llegó un pago, tocá para confirmar») es posible después: Web Push funciona con la app instalada desde iOS 16.4, con permiso, pero pide más servidor y en iOS no siempre abre la dirección exacta [V WebKit 13878].

## 3. Los caminos, con el criterio de Wilmer (fruto seguro y una sola configuración)

| Camino | Qué captura | Configuración | Fruto seguro | Construir | Privacidad |
|---|---|---|---|---|---|
| **1. «¿Ya pagaste?» el día del vencimiento + «Por confirmar»** (B §3, ítems 1 y 2) | Todo pago de deuda: la app ya sabe monto y fecha; solo falta que confirmés | Ninguna | **Sí** | Bajo | Ninguna |
| **2. iPhone: disparador «Correo» → buzón** | Lo que el banco avise por correo: compras, transferencias, SINPE. En Costa Rica el correo es el canal gratis por ley (Reglamento del Sistema de Pagos, art. 38–39; SINPE, art. 100 e) [V]; BAC manda un correo por cada compra [V 41 correos reales]; BCR, BN y Promerica tienen formato conocido [V código de terceros]; Popular dice que avisa por correo [V] | Una vez: instalar el atajo y permitir que corra. Necesita la cuenta del banco en Mail de Apple [I] | **Medio-alto**: depende de que tu banco avise por correo cada pago | Medio: ruta nueva en Netlify, token por teléfono, «Por confirmar», lector por banco | El servidor ve el texto del correo |
| 3. iPhone: disparador «Mensaje» (SMS) → buzón | SINPE Móvil (la ley pide SMS) y lo que el banco mande por SMS: BAC 7070-1222 [R]; Popular, crédito [V] | Una vez | Medio: menos bancos y menos tipos de pago que el correo | Medio | El servidor ve el SMS |
| 4. iPhone: disparador de Wallet → buzón | Solo compras con Apple Pay. **No son pagos de deuda**: sirve para «Tu mes» (6l), no para «Ya pagué» | Una vez | Bajo para deudas | Medio | El servidor ve comercio y monto |
| 5. iPhone y Android: reenvío del correo del banco a una dirección de Homecoming → el servidor lo lee → buzón | Todo lo que el banco avise por correo, en los dos sistemas | Una vez: una regla de reenvío en Gmail o iCloud | **Alto** si el banco avisa por correo | **Alto**: recibir correo necesita otro servicio además de Netlify; lector por banco; más superficie de ataque | **La más alta**: el servidor ve el correo entero (últimos 4 dígitos, comercio, montos) |
| 6. Android: copiar el SMS o el correo y pegarlo | Todo | Ninguna | Sí | Bajo | Ninguna |

«Fruto seguro» mide si captura pagos de deuda de verdad; el disparador de Wallet captura compras, que es otra cosa. Automatizadores (MacroDroid, Tasker) y app nativa quedan fuera por el criterio: 14–18 toques de configuración o plata y tiempo (A3, A2).

## 4. Recomendación

- **Mirá el 1 ya:** es fruto seguro con cero configuración, en los dos sistemas, y es donde cae lo que capture cualquier otro camino.
- **Mirá el 2 para después de la beta:** una configuración única en iPhone y captura lo que importa (pagos y transferencias), porque el correo es el canal que la ley hace gratis. Antes, una prueba de dos minutos (§6).
- **El 5 solo si querés Android igual y aceptás el costo** (otro servicio que reciba correo y el servidor viendo el correo entero).
- **No mirés el 4** para deudas, ni automatizadores, ni app nativa.

## 5. Lo que tenés que decidir: qué puede ver el servidor

- (a) Nada, como hoy: queda «Pegar» con 3 toques y el camino 1.
- (b) El aviso en tránsito, borrado al entregarlo o guardado cerrado con una clave del teléfono: buzón con «la app prepara, vos confirmás». Atajos no cifra (tiene Base64 y hash, que no son cifrado) [V guía], así que el servidor lo ve al llegar.
- (c) El aviso en claro mientras lo recoge la app: lo mismo, más simple de construir.

Con (b) o (c), 6j y el texto «Nosotros no la podemos abrir» hay que reescribirlos: siguen valiendo para el respaldo, no para el buzón. Eso va al spec antes que al código (regla 1).

## 6. Pruebas de dos minutos

1. **Tu correo:** buscá «Notificación de transacción» (BAC) o el nombre de tu banco. ¿Hay un correo por cada pago o transferencia, y llega en menos de un minuto? Una captura, tapando montos. Decide si el camino 2 tiene fruto para vos.
2. **Tu versión de iOS** (Ajustes → General → Información).
3. Opcional, sin servidor: un atajo con disparador «Correo» (remitente: tu banco) y la acción «Mostrar notificación» con el contenido. Muestra qué pasa el disparador y si corre sin preguntar. [NV: nadie lo ha probado]

## 7. Lo que no se sabe

- Qué entrega el disparador «Correo» al atajo: asunto y contenido [R]; la guía solo lista los filtros (remitente, asunto, cuenta, destinatario) [V].
- Si el POST corre sin preguntar en iOS 27: la guía dice que las automatizaciones de correo pueden correr solas, y avisa que algunas acciones hay que activarlas una por una [V guía].
- Si hace falta Mail de Apple con la cuenta del banco, o si sirve Gmail como app [I: el disparador es de Mail].
- Qué bancos avisan por correo cada pago de deuda (no solo cada compra). La ley lo pide (art. 38); muestras reales solo de compras de BAC.

## Fuentes evaluadas
1. Guía de uso de Atajos de Apple (support.apple.com/guide/shortcuts; primaria; leída el 6 oct): «Obtener contenido de URL» con POST, disparadores «Correo», «Mensaje» y «Transacción», Base64 y hash. Explica cómo usar, no qué pasa en un teléfono real.
2. Reglamento del Sistema de Pagos y Reglamento del Sistema de Tarjetas de Pago del BCCR (primarias; ver `A4-bancos-ticos.md`): canal gratis de aviso, SMS para SINPE, contenido del aviso de compra.
3. Correos reales de BAC (41, noviembre 2025, en un repositorio público) y formatos de BCR, BN y Promerica en código de terceros (`A4-bancos-ticos.md`): primarias para el formato; de compras, no de pagos de deuda.
4. Blog de WebKit 13878 (Web Push en iOS 16.4; primaria, 2023).
5. `A-pagos-solos.md`, `A2-iphone.md`, `A3-android.md`, `A4-bancos-ticos.md` de esta misma investigación.

## Cómo llegué aquí
- **Supuse** que para Wilmer 6j pesaba más que los cero toques; era al revés. Ahora supongo que su criterio es el que dijo: fruto seguro y una sola configuración.
- **Pesé más** la ley tica (el correo es el canal gratis) y lo verificado en la guía de Apple (el POST existe) que las muestras de SMS, que no hay.
- **Dudo** de tres cosas: qué entrega el disparador «Correo», si corre sin preguntar con el POST, y qué bancos avisan por correo cada pago de deuda y no solo cada compra.
- **Sesgos:** cautela con la privacidad, que me llevó a cerrar una puerta que era de Wilmer; y preferencia por lo que se puede verificar en documentos, que favorece el correo (hay muestras) sobre el SMS (no las hay), aunque el SMS pueda ser más común entre la gente a la que va la app.
