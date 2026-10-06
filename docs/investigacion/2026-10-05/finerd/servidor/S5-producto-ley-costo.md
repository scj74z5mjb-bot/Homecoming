# S5 · Qué más se abre con servidor, cuánto cuesta y qué preguntarle al abogado

*Corregido el 6 oct con el veredicto del escéptico (escepticos/S5-producto-ley-costo.md): 28 cambios.*

6 oct 2026, 17:01 UTC al empezar (`date -u`; 11:01 en Costa Rica, no «noche del 5»). Frente S5 de «el app va a tener que tener un servidor». Solo investigación: no se tocó `app/`, `servidor/`, `netlify/`, `pruebas/` ni el spec. Diseño para (b): el servidor ve el aviso un instante y lo guarda sellado con una llave del teléfono; «con (c)» es qué cambia si lo guarda en claro hasta que la app lo recoge. Marcas: [V] leído en la fuente o comprobado con algo que corrí (digo qué) · [R] resumen del buscador · [I] inferencia mía · [NV] no verificado · [P] plausible: resumen o fuente secundaria, sin abrir el original (como en `seguridad-B.md`) · [N] no encontrado. **Nada de esto es consejo legal.** No comprobado en Netlify real, en iPhone ni con el abogado.

## Resumen en 8 líneas

1. De las ocho ideas de B §3, **solo «Por confirmar» necesita servidor** (el buzón de S1–S3 la llena sola). «¿Ya pagaste?» gana un aviso push opcional. Las otras seis no cambian: no necesitan servidor y con servidor ganarían poco o romperían la privacidad.
2. **Banca abierta en Costa Rica: no existe hoy** para una app. El Reglamento del Sistema de Pagos vigente (La Gaceta, 12 dic 2025) no trae acceso de terceros a movimientos [V, leí el PDF de bccr.fi.cr]. Sí obliga al banco a avisar cada transferencia sobre tu cuenta, **gratis por correo** salvo otro canal acordado (art. 38 y 39); no habla de compras con tarjeta [V].
3. **Estado de cuenta leído en servidor:** US$0,012 por foto con el modelo mediano (alta resolución), o US$0,0075 si la app reduce la imagen a 1568 px; con 10.000 personas, US$122 al mes [V precios y fórmula de tokens de hoy; cuenta mía]. Barato, pero **choca con «Nunca: OCR en la nube»** (6e9 B). La API no retiene el contenido por defecto, pero por lotes sí se guarda 29 días [V doc de hoy]; la política comercial no se pudo abrir.
4. **Push en vez de .ics: no lo reemplaza.** Pide permiso, en iPhone solo con la app instalada, y choca con 6e9 C («PRO nunca toca los recordatorios»).
5. **Ley 8968:** con (b) probablemente aplican consentimiento informado, datos sensibles, proveedores en EE. UU., aviso de filtraciones, acceso y borrado, y finalidad. Todo [R]/[P]: **no pude abrir la ley**. Hay 14 preguntas nuevas para el abogado, aparte de las 9 de `seguridad-B.md`.
6. **Costo:** lo nuevo suma 22 / 184 / 1.802 créditos de Netlify al mes para 100 / 1.000 / 10.000 personas (techo mío). **Lo caro es el peso de la app (3,77 MB comprimidos [V medí]) y los deploys, que ya cuestan hoy, con o sin servidor.** Cada versión: ≈750 créditos (US$5–7,5) con 10.000 personas.
7. **Totales por mes, sin foto:** 100 personas US$1–6; 1.000, US$10–25; 10.000, US$41–91. El plan gratis de Netlify es un **tope duro: al llegar a 300 créditos se pausan los sitios** [R]; con 20 deploys al mes ya se llega, y las versiones reales van a 30 al mes. Si la cuenta es de antes del 4 set 2025, la tabla no aplica [R]; pasarse a créditos no tiene vuelta atrás.
8. **Privacidad:** en los cuatro caminos de aviso el servidor ve el texto del banco un instante, con (b) o (c); con (c) además lo guarda abierto hasta 14 días. En push, Apple o Google ven dirección, hora y tamaño, nunca el contenido si el aviso va vacío.

---

## 1. Re-evaluar con servidor lo de B §3 y «No traer»

Criterio de Wilmer: fruto seguro y **una sola configuración**. Principio: la app prepara, vos confirmás. «Qué ve el servidor» es con (b) salvo que diga otra cosa.

### 1.1 Las ocho ideas

| # | Idea | ¿Servidor la hace posible o mejor? | Qué ve | ¿Fruto seguro y una configuración? | Veredicto |
|---|---|---|---|---|---|
| 1 | **Por confirmar** | **Sí, es lo único que lo necesita.** Sin servidor se llena con «Pegar» (3 toques); con el buzón, sola | El aviso un instante; sellado ≤14 días. (c): en claro ≤14 días | **Medio:** ningún disparador de iPhone es fruto seguro (S2) y depende de que tu banco avise cada pago. Una vez, unos 26–31 toques (unos 15 si el atajo viene armado, [NV]) [I, S2] | Construir la bandeja ya; el buzón tras las pruebas de 2 minutos de A5 §6 |
| 2 | **«¿Ya pagaste?» el día que vence** | **Solo el aviso:** la pregunta todavía no existe: el prototipo v7.55 (sin aprobar) tiene «Ya pagué», no la pregunta (6l F4) | Dirección del push y día u hora. **Ningún monto** (S4, forma ii) | **Bajo-medio** (permiso [R]); un permiso | .ics de base; push opcional (§1.3) |
| 3 | **Cuadrar con el estado de cuenta** | **No:** la persona escribe un número al mes. Con servidor solo se agrega la foto | Con foto: **la foto en claro** | Número: sí. Foto: depende de la lectura (sin datos con recibos ticos [N, 29 set]) | Sin servidor. La foto, aparte (§1.2) |
| 4–5 | **Ocultar montos; IBAN con «Copiar»** | No (el IBAN viaja en el respaldo cerrado de 6j) | Nada nuevo | Sí | Sin cambio |
| 6 | **Recordar nombres** | No, pero **mejora:** con el buzón llega el comercio y la regla corre en el teléfono tras abrir el sobre | Nada nuevo | Sí, tras el #1 | Sin cambio |
| 7 | **Pegar tu lista de deudas** | Con IA en servidor sería más tolerante, pero mandaría tus deudas a un tercero. Una regla local alcanza [I] | Con IA: la lista en claro | Sin servidor sí | Sin servidor |
| 8 | **Atajos del ícono (Android)** | No: es el manifiesto, solo Android [V web.dev app-shortcuts, vía B] | Nada | Sí | Sin cambio |

### 1.2 «No traer» y la foto del estado de cuenta

| Idea | ¿El servidor la hace posible? | Veredicto |
|---|---|---|
| Conectar bancos y cripto | **No:** no hay con qué conectarse (§2) | Sigue |
| Correo conectado (OAuth) | Sí, pero para leer el correo Google lo marcaría probablemente «restringido» [NV]; S6 verificó eso solo para el permiso de crear filtros (verificación de ~6 semanas y auditoría anual, o tope de 100 personas) [V, ayuda de Google Cloud, vía S6] | Sigue; **el reenvío de S3 lo reemplaza** y ve solo lo que la persona reenvía |
| Foto de recibo, voz y categorías con IA | Sí, mandando imagen, audio o texto en claro a un tercero | Sigue. Dictado del teclado y reglas locales hacen lo mismo [I] |
| Siri, widgets | **No:** código nativo [I fuerte, B]. Solo la insignia con la cantidad de «Por confirmar», con push en iPhone [V webkit.org 13878, vía S4] | Sigue |
| Varias monedas | **Tampoco hace falta:** la API de Hacienda responde sin token y con `access-control-allow-origin: *` [V `curl` hoy: dólar venta 460,35]. Es el caso A del 1 oct | Sin servidor. Un proxy solo escondería la IP y daría respaldo [I] |

**«Subí tu estado de cuenta» con lectura en servidor** (`costos.py`, `foto()`):
- Los modelos de 4.7 en adelante usan alta resolución (2576 px, hasta 4.784 tokens): una captura de 1170×2532 son **3.822 tokens**. Con 300 de instrucciones y 400 de salida [I]: **US$0,012** con el modelo mediano ($2 / $10 por millón) [V tabla de precios; cuenta mía]. Si la app reduce la imagen a 1568 px (1.456 tokens, ⌈ancho/28⌉ × ⌈alto/28⌉ [V doc de visión]): **US$0,0075** con el mediano y **US$0,0038** con el chico ($1 / $5). El chico a alta resolución: [NV]. Por lotes, la mitad, pero el proveedor guarda la foto 29 días [V tabla de retención] (va a N13).
- Una al mes por persona (imagen reducida, modelo chico): US$0,38 / 3,76 / 37,56 para 100 / 1.000 / 10.000; mediano sin reducir: US$1,2 / 12 / 122.
- **Retención:** la página de la API dice que el contenido no se retiene por defecto y remite a una política comercial que **no pude abrir**; lo marcado por seguridad, hasta 2 años [V página de la API de hoy]. Solo EE. UU. cuesta 1,1× [V].
- **Choque:** 6e9 B «Nunca: … OCR en la nube» y 6e9 C («PRO nunca toca el plan»: leer saldo y tasa cambia el plan). Siguen abiertas las decisiones del 29 set. **Con (b) no hay sellado posible:** el proveedor tiene que leer la imagen. Aquí (b) y (c) son lo mismo.

### 1.3 Recordatorios: push o .ics

| | .ics (ya en la app) | Push (S4) |
|---|---|---|
| Permiso | Ninguno | «Avisarme» + permiso del sistema; en iPhone, app instalada e iOS 16.4+ [V WebKit 13878] |
| Servidor | No | Suscripciones, función por hora, llave VAPID |
| Cambia con el plan | No | Sí: la pregunta sale con lo de hoy |
| Fruto | Seguro | Medio; Chrome de Android retira el permiso si no entrás [V ayuda de Chrome, vía S4] |
| Qué ve el servidor | — | Dirección y hora; ningún monto |

**Veredicto:** .ics de base, push como complemento. Contra 6e9 C: si es PRO, rompe la regla; si es gratis, lo paga Wilmer. **Con (c)** el servidor armaría el texto con monto y deuda, y sabría tus deudas.

### 1.4 Lo que el servidor abre y B no tenía
- **Parámetros que cambian** (tope de tasas del BCCR, enero 2027): no hacen falta funciones, **hace falta un archivo estático** [I]. Hoy cada cambio es una versión, y cada versión son 3,77 MB × cada teléfono (§4).
- **Lector por banco que se arregla sin versión:** solo con (c2) (el servidor lee el correo, S1 §5): razón técnica a favor de (c), de privacidad en contra.

---

## 2. Banca abierta en Costa Rica

**No existe un marco que deje a una app leer movimientos con permiso de la persona.**

1. **Reglamento del Sistema de Pagos (RSP):** modificado en La Gaceta 234 del 12 de diciembre de 2025 [V, PDF de bccr.fi.cr bajado hoy]. Busqué «banca abierta», «open banking», «agregador», «iniciador», «API» y «consentimiento»: **nada de acceso de terceros a datos de cuentas** (solo consentimiento para débitos, art. 118, y para la base fotográfica, art. 464). Vale para ese documento, no para todo el marco.
2. **Lo que sí hay:** art. 38, toda transacción intra o interbancaria sobre una cuenta se notifica electrónicamente (fecha, tipo, cuenta enmascarada, referencia, monto); art. 39, «gratuitamente» al correo, salvo otro canal acordado, que se puede cobrar [V]. No habla de compras con tarjeta. Art. 40: **Central Directo**, portal del BCCR para la persona, no una API delegable [V; lo segundo I].
3. **Dos páginas del BCCR** sin mención de terceros [V; ausencia].
4. **Prensa:** El Financiero, 17 ene 2020: el BCCR «ya ha estudiado» Europa; faltaba definir el consentimiento [V]. **Seis años de edad;** después no encontré proyecto [R/NV].
5. **Trackers:** Fiskil «en planificación»; OpenBankingTracker, 4 de 49 bancos [R, fragmentos]. El «API Center» de BAC es para empresas [R].
6. **Quién mueve plata:** PGR-C-196-2024: los PSP pueden conectarse a SINPE [V, El Financiero]; el RSP los exige inscritos en la SUGEF (art. 7 [V]). Homecoming no sería PSP, **pero tampoco tendría derecho de acceso** [I].

**Para Homecoming:** el camino que existe es el aviso gratis por correo (y el SMS de SINPE Móvil, A4). Revisar otra vez en abril 2027 [I]. (b) o (c) no cambian nada.

---

## 3. Ley 8968 y PRODHAB: qué podría aplicar y qué preguntar

**No es consejo.** No abrí la ley ni el reglamento (decreto 37554-JP): todo es [R] o [P]. H1–H9 y las 9 preguntas de `seguridad-B.md` siguen vigentes.

### 3.1 Qué podría aplicar con (b)

| Tema | Qué dicen los resúmenes | Con el buzón |
|---|---|---|
| **Consentimiento** (art. 5) | «Libre, específico, informado, inequívoco e individualizado» [R, La República, 2017] | Casilla sin marcar. **«No lo leemos» no se puede decir** (S1 §6) |
| **Datos sensibles** | «Condición socioeconómica» [P] | Montos y comercios son hábitos de gasto; un SINPE recibido trae el nombre de un tercero (art. 38 RSP [V]) |
| **Transferencia** (art. 14) | Exige autorización; la excepción para encargados y proveedores tecnológicos sale del reglamento 37554, no de la ley [R]. El proveedor tecnológico da infraestructura **sin tratar datos** [P] | Netlify, Cloudflare, Apple o Google encajarían, pero **nuestro código lee y sella el texto** |
| **Al exterior** | El texto de «adecuación» que salió es del proyecto 23.097, no ley [V 29 set]. Lo vigente: [NV] | Netlify y Cloudflare siempre |
| **Inscripción** (art. 21) | Solo bases para «distribución, difusión o comercialización» [P] | Probablemente no; con (c) hay base real en claro |
| **Filtración, acceso, supresión** | 5 días hábiles [P] | Plan de incidentes; sin cuentas el servidor no sabe quién es quién |

**Con (c):** el servidor guarda abierto ≤14 días: más claramente una base con datos sensibles, y el argumento de «solo infraestructura» se debilita. Con (b) sigue discutible, no ganado.

### 3.2 Preguntas nuevas para el abogado (N1–N14)

- **N1.** Si el servidor recibe el aviso en claro y lo sella al instante (solo en memoria), ¿es tratamiento de datos?
- **N2.** ¿Netlify y Cloudflare son «proveedores tecnológicos» o «encargados» (contrato)? ¿Y quien ve el dato un instante?
- **N3.** ¿Qué exige la ley vigente para datos en servidores fuera del país?
- **N4.** ¿El consentimiento nombra a Netlify, Cloudflare y Apple o Google, o basta «proveedores en EE. UU.»?
- **N5.** Los avisos traen datos de terceros (quien manda un SINPE). ¿Hay deber con esa persona?
- **N6.** ¿Reenviar correos del banco choca con el secreto bancario o el contrato? (Solo avisos, nunca la clave.)
- **N7.** ¿Qué papel tiene la SUGEF si Homecoming solo lee avisos?
- **N8.** (c): aviso abierto hasta 14 días. ¿Se inscribe como base? ¿Cuántos días son razonables?
- **N9.** Sin cuentas, ¿cómo se cumple acceso y supresión? ¿Basta «Apagar»?
- **N10.** El código de depósito vive en un atajo que Apple puede sincronizar [I]. Si se filtra, ¿es incidente?
- **N11.** Netlify guarda IP y hora unas 24 horas [R]. ¿La IP es dato personal aquí?
- **N12.** La dirección de suscripción de push, ¿es dato personal? ¿Va en la casilla «Avisarme»?
- **N13.** Foto del estado de cuenta a un proveedor de visión: ¿qué contrato y consentimiento? (Por lotes, 29 días; por defecto, política comercial sin abrir; marcada, 2 años [V].)
- **N14.** ¿«Nadie lo guarda abierto» es publicidad para la Ley 7472? ¿Y si pasamos a (c)?

---

## 4. Costo por mes: 100, 1.000 y 10.000 personas

**Modelo:** `costos.py` (scratchpad, fuera del repo). **Tarifas de Netlify [R]:** ancho de banda 20 créditos por GB; peticiones web 2 por 10.000; funciones 10 por GB-hora; deploy 15; Free US$0 / 300 créditos (**tope duro: se pausan los sitios**; cuentas de antes del 4 set 2025 siguen en planes viejos, 100 GB gratis y sin créditos [R]), Personal US$9 / 1.000, Pro US$20 / 3.000; paquetes: Personal 500 por US$5, Pro 1.500 por US$10. Salen de resúmenes de páginas de `docs.netlify.com` que **no pude abrir**. Blobs: incluido y cobrado con créditos; el precio por operación **no lo encontré** (un foro, extraoficial: 100 GB gratis y US$0,09 por GB) [R/NV].

**La prueba, para que pueda fallar:** el mismo código calcula Cloudflare Workers con la fórmula de su doc y reproduce sus ejemplos oficiales, US$8,00 y US$45,40 [V `pricing.mdx` de cloudflare-docs, hoy]; una fórmula sin restar lo incluido **no** los da y el script falla. **La cuenta de Netlify no tiene esa prueba:** no hay ejemplos oficiales que abrir.

**Supuestos por persona y mes [I]:** 60 aperturas, 60 llamadas de respaldo, 60 avisos depositados (A4 vio 41 correos de BAC; 38 son compras), 60 recogidas, 20 borrados, 20 pushes, función por hora, 1 GB de memoria, 600 operaciones de Blobs **cobradas como peticiones web (techo)**; todas las personas bajan cada versión. **Ojo:** `sw.js` va primero a la red en cada navegación, así que cada apertura puede ser una bajada completa, no una 304. Prototipo en Chromium: con revalidación, 1 bajada completa de 5; con `no-store`, 5 de 5 (26,7 MB) [V prototipo]. En iPhone: [NV]. Peor caso: 452 créditos al mes con 100 personas. **Peso medido hoy:** `app/index.html` 5,33 MB; **3,77 MB con gzip −9**; 3,10 MB con brotli. Cómo comprime Netlify: [NV].

### 4.1 Netlify (avisos, respaldo y push juntos)

| Personas | Versiones/mes | Peso de la app | Peticiones, cómputo, Blobs (techo) | Deploys | Créditos | Plan más barato | US$ |
|---|---|---|---|---|---|---|---|
| 100 | 4 | 30 | 25 | 60 | **115** | Free | **0** |
| 100 | 12 | 90 | 25 | 180 | **296** | Free (límite 300) | 0 |
| 100 | 30 | 226 | 22 | 450 | **~700** | Personal | **9** |
| 1.000 | 4 | 302 | 214 | 60 | **576** | Personal | **9** |
| 1.000 | 12 | 905 | 214 | 180 | **1.299** | Personal + 1 paquete | **14** |
| 10.000 | 4 | 3.016 | 2.108 | 60 | **5.184** | Pro + 2 paquetes | **40** |
| 10.000 | 12 | 9.047 | 2.108 | 180 | **11.336** | Pro + 6 paquetes | **80** |

- **Una versión nueva** con 10.000 personas: 37,7 GB × 20 = **754 créditos** (US$5–7,5). 
- **Lo nuevo (funciones, Blobs, push):** 22 / 184 / 1.802 créditos; sin cobrar Blobs como peticiones, menos. El peso de la app y los deploys ya se pagan hoy porque Netlify publica `app/`. En dinero, de US$0,15 a US$18.
- **Versiones reales:** del 26 set al 2 oct se pasó de v7.16 a v7.51. Con 30 al mes (fila de 100 personas) salen ~700 créditos: Personal. **El tope lo mueven los deploys, no las personas:** con 20 deploys (300 créditos) el plan gratis se pausa solo.
- **Riesgos que la cuenta no muestra:** (1) **el tope duro:** se pausa el sitio, la app incluida; con 12 versiones y 100 personas quedan 4 créditos; (2) **inundación:** el depósito es público y pide token, pero cada petición cuenta; un millón de peticiones basura son ≈230 créditos [I], el plan gratis entero, y el límite de peticiones **no está probado** (S1 §1.5); (3) **no sé en qué plan está la cuenta de Wilmer** [NV]; (4) las llamadas a funciones podrían no contar como peticiones web [NV]; (5) las aperturas pueden ser bajadas completas (arriba).

### 4.2 Lo demás

| Pieza | 100 | 1.000 | 10.000 | Cuenta |
|---|---|---|---|---|
| **Recibir correo (Cloudflare)** | 0 | 0 | 0–5 | Email Routing gratis [V S3]. Workers Free: 100.000 al día y 10 ms de CPU [V]. Si el CPU del Worker pasa de 10 ms (no lo medí), Paid: **US$5** [V] |
| **Dominio** | 1–6 | 1–6 | 1–6 | Cloudflare pide DNS propio [V S3]. `.cr`: US$70 + IVA al año [R] ≈ US$6 al mes; `.com` ≈ US$10–15 al año [NV] ≈ US$1 |
| **Push** | 0 | 0 | 0 | Apple no pide cuenta de desarrollador [V support.apple.com, vía S4]; costo directo 0 [I] |
| **Estado de cuenta** | 0,4 | 3,8 | 37,6 | §1.2, modelo chico; el mediano sin reducir, el triple |

### 4.3 Total

| Personas | Sin foto | Con estado de cuenta (modelo chico) |
|---|---|---|
| 100 | **US$1–6** | US$1–7 |
| 1.000 | **US$10–25** (Netlify 9–14, Cloudflare 0–5, dominio 1–6) | US$14–29 |
| 10.000 | **US$41–91** (Netlify 40–80, Cloudflare 0–5, dominio 1–6) | US$79–129 |

**Con (c)** casi no cambia. **Lo que más mueve el costo:** versiones por mes y el peso de la app (CLAUDE.md ya midió el arte a 480×360). Para comparar: Zaldo cobra US$4,99 al mes [V 29 set]; aquí son 0,4–0,9 centavos de dólar por persona con 10.000.

---

## 5. Matriz de privacidad

«Instante» = el texto está en la memoria de la función mientras se sella. Con (c), cada camino de aviso guarda además el texto **abierto hasta 14 días**.

| Camino | Qué ve el servidor nuestro (b) | Qué ve un tercero | Cuánto tiempo |
|---|---|---|---|
| **Atajo de correo o SMS (iPhone)** | Lo que entregue el disparador [NV, S2] **en el instante**; guarda un sobre cerrado. Hora y tamaño | **Netlify:** TLS, hora, ruta, probablemente IP. **Apple:** el atajo con el código, si sincroniza [I]. Banco, correo y operadora ya lo tenían | Instante; sobre ≤14 días; registros ≈24 h [R] |
| **Wallet** | Comercio, monto y tarjeta de compras. **No son pagos de deuda** (A5) | Netlify; Apple | Igual |
| **Correo reenviado** | El correo **entero** mientras se verifica y se sella | **Cloudflare:** su red y su Worker; registro hasta 30 días; cuerpo guardado: [NV, S3]. **Tu proveedor** de correo. **Netlify** | Instante; sobre ≤14 días; registro ≤30 días |
| **Push vacío o con texto armado en el teléfono** | Dirección de push, hora. **Nada del pago** | **Apple o Google:** dirección, hora, tamaño, IP. Sin contenido | Hasta apagar el permiso; Apple guarda avisos sin entregar hasta 30 días [V developer.apple.com, vía S4] |
| **Push cifrado por el teléfono** | El sobre cerrado; **no es más privado** [V prototipo de S4] | Apple o Google ven el sobre | Igual |
| **Estado de cuenta en servidor** | **La imagen entera, en claro** | **Proveedor de visión** (por defecto sin retención; por lotes, 29 días; marcada, 2 años [V]). **Netlify** | Instante de nuestro lado |
| *«Pegar» o «Compartir»* | **Nada** | Nada | — |

**Lectura:** en los cuatro caminos de aviso el servidor ve el texto con (b) o con (c); (b) protege lo guardado y (c) no, y ninguna permite decir «el servidor no ve el aviso». Quien más ve: el **correo reenviado** (todo, por otro proveedor) y la **foto** (todo, a un tercero que lee). Sin tercero con contenido: «Pegar» y el **push vacío**. No medí si Apple muestra el contenido de un web push en la pantalla bloqueada [NV].

---

## Decisiones para Wilmer
1. ¿«Por confirmar» ya, sin servidor? Es lo único que necesita servidor; el push es opcional.
2. Estado de cuenta: ¿se reabre «Nunca: OCR en la nube» o solo se pide el número? Sin abogado, no hay decisión.
3. Push: ¿entra a 6e9 C o queda fuera?
4. (b) o (c): el costo es parecido; pesa más el abogado.
5. Abogado antes de que alguien externo active el buzón: las 14 preguntas, y quién es el responsable ante la PRODHAB.
6. ¿En qué plan de Netlify está la cuenta y desde cuándo? El gratis pausa **la app entera** a los 300 créditos, y los deploys solos (20) llegan; si es de antes del 4 set 2025, la tabla no aplica [R].
7. Cada versión nueva ya cuesta hoy (peso y deploy), con o sin servidor; reducir el arte baja ese costo.

## Lo que no se sabe
- El texto de la Ley 8968 y del reglamento: todo lo legal es de segunda mano.
- Las tarifas de Netlify en la fuente, el precio de Blobs, si las funciones cuentan como peticiones web y cómo comprime Netlify.
- Cuántas aperturas bajan la app completa en iPhone.
- Si existe un expediente de banca abierta.
- Qué entrega el disparador «Correo» (S2, A5 §7).
- Cuánta gente acepta push; el CPU real del Worker; el IVA.

## Fuentes evaluadas
1. **Reglamento del Sistema de Pagos, BCCR** (PDF, dic 2025). Primaria; leí art. 7, 38–40, 118 y 464.
2. **Dos páginas del BCCR.** Primarias; la ausencia no prueba nada.
3. **El Financiero** (17 ene 2020; 6 set 2024). Prensa; no abrí el dictamen de la PGR.
4. **Fiskil y OpenBankingTracker.** Fragmentos [R]; datos comerciales.
5. **Resúmenes de la Ley 8968, La República 2017.** Secundarias [R]; un bufete que vende servicios.
6. **`seguridad-B.md`.** Interna; sus hallazgos legales son [P].
7. **Precios de Netlify.** Resúmenes de blogs [R]; comparan o venden hosting.
8. **Cloudflare `pricing.mdx`** (GitHub). Primaria del vendedor; reproduje sus ejemplos.
9. **API de Claude: precios, visión, retención.** Primarias del proveedor que evalúo; no abrí su política comercial; sesgo comercial, y soy un modelo de ese proveedor.
10. **API de Hacienda** (`curl` hoy). Primaria; solo dice que responde con CORS abierto.
11. **`costos.py`** (mío). Sin revisión; validado contra Cloudflare, no contra Netlify.
12. **S1–S4, S6, A4, A5, B.** Internas; lo que citan de terceros no lo releí.
13. **Precio de `.cr`.** Fragmento [R].

## Hosts bloqueados
- Del encargo, sin intentar: `docs.netlify.com`, `netlify.com`, `pgrweb.go.cr`, `prodhab.go.cr`.
- Intentados sin respuesta: `micitt.go.cr`, `proyectos.conare.ac.cr`, `www.fiskil.com`, `www.openbankingtracker.com`, `www.lexology.com`, `developers.baccredomatic.com`, `nic.cr`, `privacy.claude.com`, `web.archive.org`, otros bufetes y siete blogs de Netlify.
- `bccr.fi.cr` respondió, pero el Informe de Estabilidad Financiera 2025 dio 404.

## Cómo llegué aquí
- **Supuse** que «una sola configuración» se mide en toques, que el costo es de uso y que las ocho ideas de B siguen siendo la lista correcta.
- **Pesé más** lo que leí entero (reglamento del BCCR, precios de Cloudflare y de la API) y menos lo legal y Netlify, que son resúmenes.
- **Dudo** del tope de Netlify y del plan de la cuenta, de que «sin banca abierta» valga más allá del reglamento, y de la parte legal, la que más pesa y la que menos vi.
- **Sesgos:** cautela con la privacidad; me atrae lo medible, que le da más espacio a los costos que al derecho; y soy un modelo del proveedor cuya API evalúo.
