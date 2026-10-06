# D2 · Apps de Costa Rica: bancos y pagos

Fecha: 2026-10-05. Autor: agente D2. Para Wilmer.

Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

## Lo corto

*Corregido el 6 oct con el veredicto del escéptico (`escepticos/D2-costa-rica.md`): el comprobante del Popular se comparte con el menú del teléfono; conviven coma y punto de miles; reseñas viejas fechadas; marcas [V]/[NV] afinadas; cuatro imágenes reducidas.*

1. **Las capturas de las tiendas no se pudieron ver.** Apple y Google sirven las imágenes desde `mzstatic.com` y `googleusercontent.com`, y el proxy las bloquea. Lo visual sale de otro lado: guías y páginas de los mismos bancos (Popular, BAC, BCR). De BN, Davivienda, Promerica, DAVIbank (antes Scotiabank) y Coopenae **no vi ni una pantalla**. Lo que digo de su diseño sale solo del texto de la ficha y de las reseñas.
2. **Ninguna de las 8 apps declara funciones de accesibilidad en App Store.** Las ocho dicen «El desarrollador aún no ha indicado cuáles funciones de accesibilidad admite esta app» [V, fichas de App Store CR]. Apple dice que estas etiquetas son voluntarias por ahora y solo se ven en iOS 26 o más nuevo [V, developer.apple.com]: no declararlas no prueba que la app no las tenga.
3. **Modo oscuro:** solo BCR lo anuncia («Modo nocturno», en sus fichas de App Store y Google Play) [V]. En 2023 un cliente se lo pidió a BAC y BAC solo agradeció la idea [V, reseña en App Store]. Si BAC lo tiene hoy: [NV].
4. **Calificaciones:** BAC gana lejos (4,5 en iOS con 4,5 mil; 4,7 en Play con 112 mil; la de Play puede no ser solo tica: la ficha con `gl=CR` muestra una reseña de Guatemala [V]). Davivienda está en el fondo (1,4 en iOS). BN tiene muchísimos usuarios y nota baja (2,9 iOS / 2,6 Play) [V].
5. **Lo que más critican las reseñas sobre la interfaz:** demasiados códigos y tokens para algo chiquito (BCR, Davivienda, BN), «hay que adivinar» y menús escondidos (Popular, Coopenae), no ver «lo que gasté hoy» (saldo en tránsito o flotante: Coopenae, Davivienda, Popular), letra grande que tapa pasos (BN), cambios de diseño que empeoran lo que ya funcionaba (BCR, Davivienda, Coopenae) [V].
6. **Lo que la gente tica ya conoce** (y entonces le parece intuitivo): el **comprobante tipo tiquete** con borde dentado y un botón «Reenviar» que abre el menú del teléfono para mandarlo (WhatsApp, correo u otro); el **✓ verde de «con éxito»**; montos con ₡: en las apps de BAC y Popular, coma de miles y punto decimal; en el BCCR y la web de BAC, punto de miles (₡100.000); el saludo «¡Hola, María!» o «Buenas tardes»; una **barra abajo con un botón grande al centro**; SINPE Móvil por número de teléfono. Detalle en la sección «Lo que la gente ya espera».
7. **SINPE Móvil no es una app.** Es un servicio del Banco Central que cada entidad ofrece dentro de su banca (app, web, SMS, cajeros) [V, BCCR]. Davivienda sí tiene una app aparte con ese nombre («Davivienda SINPE Móvil Línea»), pero es del banco, no del BCCR [V, listado de App Store].

## Qué pude ver y qué no

| App | Ficha App Store CR | Ficha Google Play CR | Pantallas vistas | De dónde salen las pantallas |
|---|---|---|---|---|
| BAC Banca Móvil | sí [V] | sí [V] | sí, 7 pasos de SINPE Móvil (marzo 2025) | baccredomatic.com/es-cr, página SINPE Móvil |
| BCR Móvil | sí [V] | sí [V] | sí, 3 pantallas de Android (inicio de sesión y registro; fecha desconocida, se ven viejas) | bancobcr.com, «Afiliación desde BCR Móvil» |
| BN Móvil | sí [V] | sí [V] | **no** | bncr.fi.cr no responde |
| Banca Móvil BPDC (Popular) | sí [V] | sí [V] | sí, 8 imágenes de tienda (oct. 2025), 4 guías PDF (dic. 2025), anuncio de comprobante (mar. 2026) | bancopopular.fi.cr |
| Davivienda Costa Rica | sí [V] | sí [V] | **no** | davivienda.cr bloqueado |
| Promerica Móvil | sí, app nueva [V] | sí [V] | **no** | promerica.fi.cr bloqueado |
| DAVIbank CR (antes Scotiabank) | sí [V] | sí [V] | **no** | davibank.cr y scotiabankcr.com bloqueados |
| Coopenae | sí [V] | sí [V] | **no** | coopenae.fi.cr bloqueado |

Ojo: las pantallas de BCR vienen de una página de ayuda sin fecha; por la barra de Android y el estilo se ven de hace varios años [I]. No son la app de hoy en parte: la versión 2.35.0 (5 sep. 2025) dice «Se agrega la opción "Regístrese" en la pantalla principal» y «Reorganización de los elementos en la navegación inferior» [V, historial de App Store].

## Imágenes (material público del propio banco; `cr-bac-3` reducida a 420 px de ancho el 6 oct a pedido del escéptico; `cr-bcr-1`, `cr-bcr-2` y `cr-bpdc-4` ya medían menos de 400 px de ancho y quedan igual)

| Archivo | Qué muestra | Fuente |
|---|---|---|
| `imagenes/cr-bpdc-1.jpg` | Popular: Inicio con «¡Hola MARIA!», lista de cuentas con el saldo a la derecha, barra abajo con botón BP+ al centro y SINPE Móvil como pestaña; menú lateral | Guía «Transferencias a Cuentas Propias», p. 2: https://www.bancopopular.fi.cr/wp-content/uploads/2025/12/Guia-Transferencias-Cuentas-Propias.pdf |
| `imagenes/cr-bpdc-2.jpg` | Popular: comprobante de transferencia tipo tiquete con borde dentado, «Reenviar» y «Finalizar» | misma guía, p. 5 |
| `imagenes/cr-bpdc-3.jpg` | Popular: anuncio del comprobante de SINPE Móvil (13/03/2026), con el menú de compartir encima | https://www.bancopopular.fi.cr/wp-content/uploads/2026/03/HTML-Fun-App-v5.jpg |
| `imagenes/cr-bpdc-4.jpg` | Popular: inicio de sesión («¡Bienvenido (a)!», usuario, interruptores) | https://www.bancopopular.fi.cr/wp-content/uploads/2025/10/Banca-Movil-576x1024.png |
| `imagenes/cr-bac-1.jpg` | BAC: elegir cuenta, monto grande con céntimos chiquitos (₡10,608.45) | https://www.baccredomatic.com/es-cr/personas/landing/sinpe-movil (paso 5) |
| `imagenes/cr-bac-2.jpg` | BAC: inicio con productos y barra abajo (Inicio · Mis finanzas · Transferir o pagar · Solicitudes · Más) | misma página, paso 2 |
| `imagenes/cr-bac-3.jpg` | BAC: «Validando… Por favor espere unos segundos» y ✓ verde «SINPE Móvil asociado con éxito» | misma página, paso 7 |
| `imagenes/cr-bcr-1.jpg` | BCR: inicio de sesión con foto de Río Celeste de fondo; abajo «Informativo · Ingreso · SINPE Móvil» | https://www.bancobcr.com/wps/portal/bcr/bancobcr/soporte/ayuda/afiliacion_desde_bcrmovil/ |
| `imagenes/cr-bcr-2.jpg` | BCR: formulario de registro (tipo de identificación, IBAN, reglamento) | misma página |

Los puntos rojos en las imágenes de BAC son marcas del tutorial (dónde tocar), no parte de la app.

## Calificaciones (leídas hoy, 2026-10-05)

| App | iOS CR: nota (cant.) · lugar en Finanzas | Play CR: nota (cant.) · descargas | Última versión |
|---|---|---|---|
| BAC | 4,5 (4,5 mil) · #2 | 4,7 (112 mil) · 10 M+ | 5.53.0, 23 sep. (Play: 21 sep. 2026) |
| BCR | 3,4 (2 mil) · #5 | 3,7 (26 mil) · 1 M+ | 2.43.0, 19 sep. |
| BN | 2,9 (4,3 mil) · #4 | 2,6 (45,9 mil) · 1 M+ | 98.3, hace 2 días |
| Popular (BPDC) | 2,9 (977) · #8 | 3,5 (8,26 mil) · 1 M+ | 7.18.80, 10 sep. |
| Davivienda | 1,4 (237) · #9 | 2,1 (223) · 50 mil+ | 2.0.1, hace 3 días |
| Promerica (app nueva) | 4,2 (465) · #11 | 2,0 (1,12 mil) · 100 mil+ | 3.24.3, hace 1 día |
| DAVIbank (ex Scotiabank) | 3,2 (799) · #19 | 4,1 (4,43 mil) · 1 M+ | 3.1.2, 27 jul. |
| Coopenae | 3,0 (70) · #98 | 3,3 (327) · 50 mil+ | 4.0.0.11, 11 sep. |

[V] todas, de las fichas de App Store (`apps.apple.com/cr/app/id…`) y Google Play (`gl=CR`). Las descargas de BAC en Play son de toda la región, no solo Costa Rica [V, la ficha atiende a 6 países]. Promerica tiene 4,2 en iOS y 2,0 en Play: no sé por qué; puede ser que Play conserve las notas de la app vieja [I].

## App por app

Cada fila: criterio · qué vi · nota de 1 a 5. «s/d» = sin datos para poner nota.

### BAC Credomatic · Banca Móvil

| Criterio | Evidencia | Nota |
|---|---|---|
| Claridad | Cada pantalla pide una sola cosa: «Seleccione la cuenta en colones a asociar» y dos filas para tocar (`cr-bac-1.jpg`) [V]. La pantalla vacía tiene dibujo y frase: «No tiene ningún número asociado a una cuenta» [V]. | 4 |
| Texto | Poco por pantalla. Pero la ficha es una lista larga de [+] con unas 45 funciones (53 viñetas; 6 son direcciones y 2 requisitos) [V]. | 4 |
| Jerarquía | En la lista de cuentas el saldo va a la derecha, en negrita y con los céntimos chiquitos (₡10,608.45) [V]. La parte de arriba del Inicio no sale en ninguna imagen: si hay o no un número grande arriba es [NV]. La ficha dice «Revise el saldo… en una misma pantalla» [V]. | 3 |
| Movimiento | Se ve una pantalla «Validando… Por favor espere unos segundos» con un escudo [V]. Animaciones: [NV]. | s/d |
| Tono | Usted, formal: «Revise», «Consulte», «Mantenga un control» [V]. Respuestas a reseñas cercanas, con emoji [V]. | 3 |
| Accesibilidad | No declara funciones en App Store [V]. Una reseña de 2023 con 439 votos de «útil» se queja de «las letras blancas», incómodas para la vista [V]. Botones principales azules de borde a borde [V]. Tamaño real: [NV]. | 2 |
| Modo oscuro | Pedido en 2023 y no prometido [V]. Hoy: [NV]. | s/d |
| Primer uso | Usuario y Face ID, o «¿Quiere ser cliente o crear usuario?» en la misma pantalla [V]. Para SINPE Móvil hace falta la app «Código BAC» [V, página SINPE de BAC]. SINPE Móvil está en «Más → Configuración SINPE Móvil»: 7 pasos [V]. | 3 |
| Reseñas | La mejor nota del país. Piden «sobres» y modo oscuro; en noviembre 2020, un usuario de BCR puso a BAC de ejemplo: «Vean la app del BAC para que vean lo que es agilidad» [V]. | 5 |

### BCR Móvil (Banco de Costa Rica)

| Criterio | Evidencia | Nota |
|---|---|---|
| Claridad | Pantalla de ingreso con tres pestañas abajo: «Informativo», «Ingreso», «SINPE Móvil» (`cr-bcr-1.jpg`) [V, imagen vieja]. Una reseña de 2024: pagar un servicio favorito obliga a copiar y pegar el convenio [V]. | 2 |
| Texto | Ficha corta y en lista [V]. Formulario de registro con dos párrafos de ayuda en letra chica (`cr-bcr-2.jpg`) [V]. | 3 |
| Jerarquía | No vi pantallas con saldo. [NV] | s/d |
| Movimiento | [NV] | s/d |
| Tono | Usted en la tienda («El BCR le ofrece»); **voseo** en la guía de canales digitales de junio 2026 («Descargá», «Ingresá», «¿Olvidaste…?») [V]. Dos voces a la vez. | 3 |
| Accesibilidad | No declara funciones [V]. Versión 2.41.1 (4 jul.): «Mejoras de accesibilidad para VoiceOver» [V]. | 3 |
| Modo oscuro | La ficha anuncia «Modo nocturno» y «Fondo de inicio de sesión» [V]; cómo se ve: [NV]. | 4 |
| Primer uso | 6 pasos para registrarse, correo con clave temporal, código para registrar el teléfono, cambiar la contraseña; y aparte bajar **otra app**, «BCR Clave Virtual» [V, guía PDF]. | 1 |
| Reseñas | En 2020, quejas por pedir la tarjeta de clave dinámica para un SINPE en la feria («dejar las bolsas en el suelo») [V]; hoy BCR usa la app Clave Virtual [V, guía]; el historial «Anteriores» no empieza por lo más reciente [V]; una reseña buena: «se maneja super fácil» [V]. | 3 |

### BN Móvil (Banco Nacional)

| Criterio | Evidencia | Nota |
|---|---|---|
| Claridad | No vi pantallas. «Nuevo look» en la versión 98 (4 ago.) [V]. | s/d |
| Texto | Ficha en lista corta [V]. | s/d |
| Jerarquía | [NV] | s/d |
| Movimiento | [NV] | s/d |
| Tono | **Voseo** claro: «Llevá el Banco Nacional con vos», «administrá», «Descargá BN Móvil y transformá tus sueños en una realidad» [V]. | 5 |
| Accesibilidad | No declara funciones [V]. Reseña del 13 sep. 2026: con letra grande «hay procesos que quedan ocultos en la pantalla» [V]. | 1 |
| Modo oscuro | [NV] | s/d |
| Primer uso | Desde 2026 hay que crear un usuario nuevo (ya no la cédula); el token viene dentro de la app [V, notas de versión]. Una reseña de feb. 2024, antes de los cambios de 2026: para agregar cuentas había que ir a la web en la computadora [V]. | 2 |
| Reseñas | «se pega, se sale, para todo ese montón de códigos» [V]; «demasiadas actualizaciones» (misma reseña, 2024) [V]. Una reseña de sep. 2026 dice que lo usa por obligación: «la mayoría de entidades trabajan con él» [V]. | 1 |

### Banca Móvil BPDC (Banco Popular)

| Criterio | Evidencia | Nota |
|---|---|---|
| Claridad | Inicio en acordeones («Cuentas», «Inversiones», «Tarjetas», «Préstamos») y cada cuenta con tres puntitos para ver más (`cr-bpdc-1.jpg`) [V]. Para pagar un préstamo: «seleccione los tres puntos laterales a la derecha» [V, guía]. Lo importante queda escondido. | 2 |
| Texto | Cada fila lleva nombre largo, número enmascarado, «Saldo disponible» y monto [V]. El comprobante tiene 10 a 12 líneas de datos [V]. | 2 |
| Jerarquía | El saldo va a la derecha, en letra chica gris, del mismo tamaño que la etiqueta (₡3,584,711.37) [V]. Lo más grande de la pantalla es el logo [V]. | 2 |
| Movimiento | [NV] | s/d |
| Tono | Usted en la app y en casi toda la tienda («Seleccione», «Corrobore»); algunas notas de 2026 van de tú («comparte tus comprobantes»); voseo en los anuncios de 2026 («Compartí tus comprobantes», «podés») [V]. | 3 |
| Accesibilidad | No declara funciones [V]. Versión 7.18.80: «optimizamos algunas funcionalidades en cuanto a accesibilidad» [V]. Texto gris claro y chico en las filas [I, de la captura]. | 2 |
| Modo oscuro | [NV]. No aparece en la ficha. | s/d |
| Primer uso | Usuario, «Recordar usuario», «Ingreso Firma Digital», «¿No tiene usuario?» (`cr-bpdc-4.jpg`) [V]. Para SINPE Móvil: menú BP+ → Transferencias → Administración SINPE Móvil → Configuración → aceptar → formulario → confirmar con Face ID o PIN [V, guía]. | 2 |
| Reseñas | Julio 2026: «nada amigable ni intuitiva, hay que adivinar las cosas… tener que abrir pestañas para todo es un fastidio» y no muestra «movimientos flotantes» [V]. Piden Apple Pay (ya está desde jun. 2025) [V]. | 2 |

### Davivienda Costa Rica

| Criterio | Evidencia | Nota |
|---|---|---|
| Claridad | No vi pantallas. Una reseña: «de nada sirve que una aplicación se vea "bonita" por dentro si no sirve» [V]. | s/d |
| Texto | Ficha en lista larga [V]. | s/d |
| Jerarquía | [NV] | s/d |
| Movimiento | [NV] | s/d |
| Tono | Usted: «usted podrá», «Realice» [V]. Lema en la tienda: «Aquí lo tiene todo» [V]. | 3 |
| Accesibilidad | No declara funciones [V]. Clasificada 16+ [V]. | s/d |
| Modo oscuro | [NV] | s/d |
| Primer uso | Además de esta app hay «Davivienda Token Virtual» y «Davivienda SINPE Móvil Línea» [V, listado del desarrollador]. Una reseña: el código de seguridad que la misma app muestra y que hay que copiar en ella misma [V]. | 1 |
| Reseñas | 1,4 en iOS. «Estaba mejor la anterior… se podían ver los movimientos en tránsito» [V]; pierde Face ID y bloquea el usuario [V]. | 1 |

### Promerica Móvil (app nueva, 2025)

| Criterio | Evidencia | Nota |
|---|---|---|
| Claridad | El banco promete «De cero a transferencia completa en 1 minuto… en solo 3 simples pasos» [V, ficha; dicho por el banco]. Reseñas de junio 2025: «Diseño actualizado e intuitivo» [V]. No vi pantallas. | s/d |
| Texto | Ficha en párrafos con signos de admiración [V]. | s/d |
| Jerarquía | Tiene «una herramienta gráfica para visualizar tus ingresos y deudas» y puede **ocultar o mostrar los saldos** [V]. Cómo se ve: [NV]. | s/d |
| Movimiento | [NV] | s/d |
| Tono | **Voseo** y cercano: «podés», «Vos decidís», «hacé», «Ocultá o mostrá» [V]. Contesta reseñas con «Esperamos que sigás usando la app MÁS PRO 🚀» [V]. Las notas de versión cambian a tú: «Ahora puedes gestionar» [V]. | 4 |
| Accesibilidad | No declara funciones [V]. Español e inglés [V]. | s/d |
| Modo oscuro | [NV] | s/d |
| Primer uso | Touch ID, Face ID o firma digital; recuerda el usuario [V]. Una reseña de Play: la verificación facial falla al cambiar de teléfono [V]. | 3 |
| Reseñas | Muy buenas en iOS, malas en Play (2,0) [V]. Más del 80 % de lo que se hace en la app son transferencias, y también la usan mayores de 65 años [NV: La República, jun. 2025, secundaria, cifras del banco sin verificar]. | 3 |

### DAVIbank Costa Rica (antes Scotiabank CR)

| Criterio | Evidencia | Nota |
|---|---|---|
| Claridad | No vi pantallas. Reseñas de dic. 2025: «muy intuitiva y fácil de utilizar» [V]; «El alias de las cuentas solo se visualiza en algunas opciones» [V]. | s/d |
| Texto | La ficha empieza con un párrafo legal sobre la licencia de la marca Scotiabank [V]. | s/d |
| Jerarquía | [NV] | s/d |
| Movimiento | [NV] | s/d |
| Tono | Usted: «¡Le damos la bienvenida a su aplicación DAVIbank!» [V]. | 3 |
| Accesibilidad | No declara funciones [V]. | s/d |
| Modo oscuro | [NV] | s/d |
| Primer uso | Para transferir a terceros hace falta otra app, «DAVIbank Token Personas CR» [V, listado y ficha]. | 2 |
| Reseñas | Errores que mandan a la App Store sin actualización (2020–2024) [V]; en 2024 una actualización invirtió la cuenta de origen y la de destino en SINPE [V]. Dato útil: en 2025 agregó «etiquetas que le ayudarán a recordar su fecha de pago de préstamos y tarjetas» [V]. | 3 |

### Coopenae

| Criterio | Evidencia | Nota |
|---|---|---|
| Claridad | No vi pantallas. Reseña: «Los submenús son confusos» (2019) [V]. | s/d |
| Texto | Ficha mínima: «Canal móvil para consultar y realizar sus transacciones financieras» [V]. | s/d |
| Jerarquía | [NV] | s/d |
| Movimiento | [NV] | s/d |
| Tono | Mezcla usted y tú en el mismo texto: «usted podrá… Ahora puedes… Tu puedes» [V]. | 2 |
| Accesibilidad | No declara funciones [V]. | s/d |
| Modo oscuro | [NV] | s/d |
| Primer uso | [NV]. Notas de versión: arreglos en el cambio de contraseña «al primer ingreso» [V]. | s/d |
| Reseñas | «cumple con su función pero deberían de darle un ligero cambio estético» (dic. 2025) [V]; «Quitaron la opción de ver los saldos en tránsito» [V]; «la aplicación de entidad financiera más lenta que he utilizado» (ago. 2026) [V]. | 2 |

### SINPE Móvil (como lo muestran las apps)

- **Qué es:** un servicio del BCCR para pagar montos chicos a una cuenta ligada a un número de celular, «desde cualquier canal de banca electrónica (Banca SMS, Banca Web Móvil, Banca App, Banca en Línea o Red de Cajeros Automáticos)» [V, página del BCCR]. **No es una app propia.** Para afiliarse hay que ir a la entidad donde está la cuenta [V].
- **Límite sin costo:** ₡100.000 acumulados por día al enviar; recibir, gratis hasta ₡2.000.000 al mes; arriba de eso la entidad puede cobrar comisión [V, BCCR «Servicios dirigidos a personas»]. BAC: «Te permite transferir hasta 100.000 colones de manera gratuita» [V, página SINPE de BAC].
- **Dónde vive en cada app:** pestaña propia en la barra de abajo en Popular y en la pantalla de ingreso de BCR (se usa sin entrar) [V]; en BAC, dentro de «Transferir o pagar» y su configuración en «Más» [V].
- **Por SMS:** se manda «PASE monto número» a un número corto del banco (BN 2627, BCR 2276, BAC 1222, Promerica 6223-2450…) [NV: La República, ene. 2022, secundaria; hoy la página de BAC usa el 7070 1222].
- **El comprobante:** en Popular es un tiquete blanco con borde dentado arriba y abajo, título «SINPE Móvil · Comprobante», filas Transacción / Fecha / Cuenta origen / Teléfono / Monto debitado / Servicio destino / Descripción, aviso de que se mandó al correo, y botón «Reenviar». El anuncio pone encima una tarjeta «Nuevo · Enviar por WhatsApp · Email · Otro» y explica: «seleccioná reenviar y elegí desde tu teléfono cómo querés enviarlo» (`cr-bpdc-3.jpg`) [V]. Se comparte con el menú del teléfono, no con un botón fijo [I]. BAC: «Comparta el comprobante por Apps terceras de mensajería (Ej: WhatsApp)» [V, ficha]. Una reseña de BCR (sep. 2025) dice que era mejor la captura de pantalla porque la descarga del comprobante «no funciona, no los descarga siempre» [V, reseña de Play].

## Tabla final · App × criterio (1 a 5)

| App | Claridad | Texto | Jerarquía | Movimiento | Tono | Accesib. | Oscuro | Primer uso | Reseñas | Evidencia en una línea |
|---|---|---|---|---|---|---|---|---|---|---|
| BAC | 4 | 4 | 3 | s/d | 3 | 2 | s/d | 3 | 5 | Pantallas de una sola pregunta; saldo a la derecha con céntimos chicos; 4,5/4,7 |
| BCR | 2 | 3 | s/d | s/d | 3 | 3 | 4 | 1 | 3 | Único con modo nocturno; registro de 6 pasos más otra app de clave |
| BN | s/d | s/d | s/d | s/d | 5 | 1 | s/d | 2 | 1 | Voseo de punta a punta; letra grande tapa pasos; 2,6 en Play con 46 mil |
| Popular | 2 | 2 | 2 | s/d | 3 | 2 | s/d | 2 | 2 | Acordeones y tres puntitos; saldo chico y gris; «hay que adivinar» |
| Davivienda | s/d | s/d | s/d | s/d | 3 | s/d | s/d | s/d | 1 | Apps aparte de token y de SINPE Móvil (si hacen falta: [I]); 1,4 en iOS |
| Promerica | s/d | s/d | s/d | s/d | 4 | s/d | s/d | 3 | 3 | Voseo, ocultar saldos, gráfico de deudas; 4,2 iOS y 2,0 Play |
| DAVIbank | s/d | s/d | s/d | s/d | 3 | s/d | s/d | 2 | 3 | Token aparte; etiquetas con la fecha de pago |
| Coopenae | s/d | s/d | s/d | s/d | 2 | s/d | s/d | s/d | 2 | Usted y tú mezclados; quitó el saldo en tránsito |

«s/d» en Movimiento para todas: con imágenes fijas no se puede juzgar una animación. Todo lo visual: **no comprobado en iPhone**.

## Lo que la gente tica ya conoce y espera

Esto define qué le va a parecer «normal» a nuestro público. Para cada cosa digo cómo está Homecoming hoy (copia v7.55).

1. **Montos con ₡, coma de miles y punto decimal** (₡3,584,711.37 en Popular; ₡10,608.45 en BAC) [V]. Homecoming escribe `₡` + `toLocaleString('en-US')` y redondea a colones enteros [V, `money` en la copia de `index.html`]. **Coincide.** Los bancos muestran céntimos; nosotros no, y para horas de vida está bien [I].
2. **El comprobante tipo tiquete** con borde dentado, y mandarlo por WhatsApp [V]. Es el «papelito» que la gente reconoce como prueba de pago [I]. Homecoming ya tiene un «recibo» y un papelito; ese lenguaje visual va con lo que la gente conoce [I].
3. **El ✓ verde con «con éxito»** al terminar algo (BAC) [V]. Es la señal de «listo» que la gente espera [I].
4. **El saludo con el nombre:** «¡Hola MARIA!» (Popular) [V]; BAC saluda «Buenas tardes», sin nombre [V]. Homecoming: «Hola, {nombre}». **Coincide.**
5. **Una barra abajo con un botón grande al centro** para la acción principal: «Transferir o pagar» (BAC) y «BP+» (Popular) [V]. Homecoming tiene 4 pestañas iguales [V, código de la copia v7.55]. No digo que haya que cambiarlo; digo que la gente está acostumbrada a ese botón central [I].
6. **El saldo a la derecha de cada fila, no un número gigante arriba.** Popular arranca con la lista de cuentas [V, guía]; BAC, [NV] (la imagen solo muestra el final de la lista). El número grande de Homecoming (la deuda en horas) es **distinto** de lo que ven en su banco. Eso puede ser bueno (se nota) o confundir («¿esto es mi saldo?»). Hay que probarlo con personas [I].
7. **Ver lo que gasté hoy.** Tres apps reciben quejas por quitar el saldo «en tránsito» o «flotante» [V]. La gente quiere ver al instante cuánto le queda. Calza con «lo que te queda» de Tu plata [I].
8. **Lo que la gente odia:** códigos y tokens para pagar algo chiquito, otra app aparte para la clave, menús de tres puntitos, cambios de diseño que mueven lo que ya sabían usar [V, reseñas]. Homecoming no pide claves para usarse. Eso es una ventaja real frente a los bancos; cuidarla [I].
9. **Voseo:** BN, Promerica, la web de BAC y los anuncios de Popular y BCR ya hablan de vos [V]. El voseo de Homecoming no va a sonar raro. Hasta los bancos de «usted» lo usan en sus anuncios [V].
10. **Recordar la fecha de pago:** DAVIbank ya pone etiquetas con la fecha de pago de préstamos y tarjetas [V]. Los recordatorios de Homecoming van por el mismo lado.
11. **«Compra aprobada»:** no pude ver el texto real de los avisos de compra (SMS, correo o notificación) de ningún banco. La página de ayuda de BAC está bloqueada. **[NV]**. No lo usés como dato hasta verlo en un teléfono. A4 sí tiene texto real de correos de compra de BAC.

## Fuentes evaluadas

| # | Fuente | Quién la publica | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|---|
| 1 | Fichas de App Store CR de las 8 apps (`apps.apple.com/cr/app/id465508552`, `id583646267`, `id1083667456`, `id1127658009`, `id6470382698`, `id6502792406`, `id1083127773`, `id1474154216`) | Apple; textos de cada banco | La descripción la escribe el banco (vende). Notas y reseñas son de usuarios; App Store muestra pocas reseñas. | Sí, para notas, versiones y lo que el banco declara | Sí, HTML completo |
| 2 | Fichas de Google Play CR (`net.bac.sbe.android`, `bcr.movil`, `cr.fi.bncr.bnmovil.bncr`, `com.aceptus.banco.popular`, `com.davivienda.superapp.cr`, `com.cloudbanco.bdp.promerica.android.fi.cr`, `com.mobtion.scotiabank.mobilebanking`, `com.coopenae.virtual`) | Google; textos del banco | Igual. Play elige qué reseñas mostrar («útiles»), y eso tira a las quejas largas. | Sí | Sí, HTML completo |
| 3 | Guías PDF de Banca Móvil BPDC (dic. 2025) y página Banca Móvil BPDC | Banco Popular | Material del banco: muestra el camino feliz con datos de ejemplo | Sí | Sí, las 4 guías y 10 imágenes |
| 4 | Anuncio «Compartí tus comprobantes» (mar. 2026) | Banco Popular | Publicidad | Sí, para cómo se ve la pantalla | Sí |
| 5 | Página SINPE Móvil de BAC CR (7 pasos, 2025) | BAC Credomatic | Tutorial del banco | Sí | Sí |
| 6 | Página «Afiliación desde BCR Móvil» y guía de canales digitales (jun. 2026) | Banco de Costa Rica | Del banco; capturas sin fecha y viejas | Sí | Sí |
| 7 | «Servicios dirigidos a personas», bccr.fi.cr | Banco Central de Costa Rica | Regulador; neutral | Sí | Sí |
| 8 | Resumen del buscador sobre la página SINPE Móvil del BCCR (límite de ₡100.000) | buscador | Puede resumir mal | No | No (la URL dio 404 al abrirla) |
| 9 | La República: «Aprenda a enviar dinero por mensaje con el uso de Sinpe» (ene. 2022) | periódico | Nota de servicio; números de 2022 | No (secundaria) | Sí |
| 10 | La República: «Nueva app de Banco Promerica acelera…» (jun. 2025) | periódico, con datos del banco | Repite cifras del banco sin verificarlas | No | Sí |
| 11 | Resúmenes del buscador sobre Davivienda y BN | buscador | Mezcla versiones y países | No | No, solo el resumen [R]; no usé nada de ahí que no estuviera en las fichas |
| 12 | Copia v7.55 de `app/index.html` (función `money`) | Homecoming | — | Sí | Sí, solo las líneas de formato |

## Hosts bloqueados

- `itunes.apple.com` (búsqueda de Apple): 403.
- `is1-ssl.mzstatic.com`, `is2-ssl.mzstatic.com`, `is5-ssl.mzstatic.com` (**capturas de App Store**): 403, también por WebFetch.
- `play-lh.googleusercontent.com`, `lh3.googleusercontent.com` (**capturas de Google Play**): 403.
- `ayuda.baccredomatic.com`: 403.
- `www.bncr.fi.cr`: corta la conexión (HTTP/2) o se queda sin responder; WebFetch dio 503.
- `bcrportal.bancobcr.com` (página de la app BCR Móvil): 403.
- `www.coopenae.fi.cr`, `www.davibank.cr`, `www.davivienda.cr`, `www.promerica.fi.cr`, `www.scotiabankcr.com`, `sinpemovil.cr`, `www.elobservador.cr`, `www.ameliarueda.com`, `www.mucap.fi.cr`: 403.
- `www.sugef.fi.cr`: conexión cortada.
- Dos fichas de App Store dieron 429 (demasiadas consultas): Davivienda vieja (`id827808847`) y Davivienda SINPE Móvil Línea (`id1610408090`). Dos dieron 404 en la tienda de CR: «BAC» nueva (`id6748622970`, existe en Honduras) y Promerica vieja (`id879210521`).
- Ojo, distinto de lo que decía la tarea: **`www.baccredomatic.com` y `www.bancobcr.com` sí respondieron** hoy y los usé.

## Lo que no sé

- Cómo se ven hoy BN, Davivienda, Promerica, DAVIbank y Coopenae. No vi ni una pantalla.
- Si las pantallas de BCR que vi son de la app actual (parecen viejas).
- Si las pantallas de Popular de las guías (dic. 2025) son del diseño nuevo de enero 2026. El anuncio de marzo 2026 sí es nuevo y se parece.
- Animaciones de cualquiera de las apps.
- Tamaño real de los botones (44 px) y contraste medido: solo estimé a ojo en imágenes reducidas.
- Si BAC tiene modo oscuro hoy.
- El texto real de «Compra aprobada» y de los avisos de SINPE recibido.
- Si los números cortos de SMS de 2022 siguen igual.
- Por qué Promerica tiene 4,2 en iOS y 2,0 en Play.
- Todo lo visual: **no comprobado en iPhone**.

## Cómo llegué aquí

- **Supuestos:** que la ficha de la tienda de Costa Rica (`/cr/`, `gl=CR`) muestra las notas de usuarios ticos. Para BAC, Play suma toda la región. Que las imágenes publicadas por cada banco muestran su app real, aunque sean del camino feliz y con datos de ejemplo.
- **Qué pesé más:** lo que vi con mis ojos en imágenes del propio banco (Popular, BAC) y lo que el banco declara en la tienda. Las reseñas las usé para saber qué molesta, no para medir: Play elige las reseñas largas y enojadas.
- **Dudas:** puse notas solo donde vi algo. Muchas casillas quedaron «s/d» y la tabla se ve vacía. Preferí eso a inventar. La nota de «Tono» mide qué tan cerca está del voseo de Homecoming, no si el banco lo hace bien para su público.
- **Sesgos posibles:** Popular quedó como el más revisado solo porque su sitio responde; eso puede hacer que se vea peor que otros que no pude ver. BAC sale bien porque tiene buena nota y buen tutorial: el tutorial es marketing. Y tiendo a premiar el voseo porque es lo que Homecoming usa.
- **Skills:** no cargué ninguno. Es un informe Markdown dentro de `docs/` para la síntesis del flujo de trabajo, no una página ni un documento para compartir; `artifact-design`, `docx` y `dataviz` no aplicaban (no hay gráfico).
- **Revisión independiente:** no corrió sobre este informe; queda para el cierre del flujo de trabajo (regla 12).
