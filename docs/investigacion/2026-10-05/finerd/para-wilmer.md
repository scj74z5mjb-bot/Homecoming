# Para Wilmer · finerd y Homecoming, en corto

6 oct 2026. Lo largo está en `SINTESIS.md` y en los informes; `LEEME.md` dice qué hay. Nada se construyó: `app/` no se tocó. **No comprobado en iPhone ni en Android** (no hay teléfonos acá: todo es documentación y Chromium). Skills: ninguno aplica (documentos). Toques: siempre contando el de confirmar.

## 1. ¿Se puede copiar lo de anotar pagos solo?

- **finerd no lee el banco.** Un atajo de iPhone manda cada pago con Apple Pay (o, desde iOS 27, el aviso del banco) a su servidor y a OpenAI. Pro, USD 14,99 al mes. Con Wallet solo ve Apple Pay; con el aviso del banco podría ver más: no probado.
- **iPhone: cero toques, no.** Una web app instalada no recibe nada de otra app. Lo único sin servidor: un atajo que copia el dato y abre Homecoming; vos tocás «Pegar», el globito y confirmás (3 toques; 4 si hay que elegir la deuda). Depende de que «Abrir app» de Atajos liste a Homecoming: la guía de Atajos no lo dice (la leí entera el 7 oct) y nadie lo probó. Lo que sí dice la guía: «Abrir direcciones URL» abre Safari; el disparador de Wallet existe desde iOS 17 y corre sin preguntar; el de «Notificación» (iOS 27) existe, pero puede pedir un toque por aviso; el de «Mensaje» (SMS) corre sin preguntar.
- **Android: sí, sin app nativa, pero con 4 o 5 toques y una duda nueva.** Lo seguro es copiar el SMS y pegarlo en Homecoming (copiar, abrir, pegar, confirmar). «Compartir a Homecoming» desde Mensajes de Google no está confirmado: la ayuda de Google solo habla de «Reenviar» a contactos y de «Copiar» (verificado el 7 oct). Solo Chrome o Samsung Internet; antes, arreglar el `sw.js`.
- **Hoy «Ya pagué» ya son 2 toques** (abrir la hoja llena, «Anotar el pago»). Nada de esto ahorra toques: trae el monto real, la fecha y los pagos que no son la cuota.
- **Cero toques** solo con app nativa (US$99 al año en Apple; en Google US$25, 12 probadores por 14 días, un Android físico para verificar la cuenta, y quizá cuenta de empresa por ser «producto financiero»: verificado el 7 oct, lo de empresa sin saber si aplica) o con un servidor que vea tus montos, que rompe 6j; en Android también con un automatizador (MacroDroid, Tasker) que lee todas tus notificaciones, 14–18 toques de configuración: no es para el barbero.
- **Cuánto:** «Pegar lo del banco» + «Por confirmar» son días con pruebas (orden de magnitud mío, sin plan contra el código; horas exactas solo con ese plan). Para la gente: **«la app prepara lo aburrido; vos lo confirmás con un toque»**.

![finerd en la App Store: «Track every Apple Pay tap»](imagenes/finerd-tienda-4-applepay.jpg)
*Tu captura 4. Pregunta: ¿me mandás capturas de tu automatización de finerd (disparador y acciones) y la versión de iOS?*

![Camino del portapapeles (esquema; «automático» = si el banco manda el dato; cuenta 2 toques sin el de confirmar)](imagenes/a2-camino-portapapeles.png)
*Pregunta: ¿hacés en tu iPhone las pruebas 1, 2 y 4 de A §6 (3 minutos, con captura)? La 2 decide: Atajos → «Abrir app» → ¿aparece Homecoming y abre la app o Safari? Ojo: en iOS 27 la automatización se arma dentro de un atajo (Editar → Automatización), no en «Automatización → +». Las otras tres (pagar con Apple Pay, una página de prueba que hay que construir, mirar finerd) van después.*

## 2. Qué más traer (sin servidor, sin cuenta)

Numerados como en `B-funciones.md` §3.

1. «Por confirmar»: lo pegado queda listo; un toque guarda, otro descarta.
2. Ya está: «Ya pagué» lleno en Hoy; si querés, «¿Ya pagaste? Sí / Otro monto» el día que vence.
3. Cuadrar con el estado de cuenta una vez al mes, sin culpa (toca el motor: spec y `mathcheck` antes).
4. Ocultar montos con un toque.
5. «Cómo se paga» en cada deuda: IBAN con «Copiar».
6. Recordar nombres («Automercado → comida»), local.
7. Pegar tu lista de deudas desde Excel, Notas o WhatsApp para arrancar.
8. Atajos del ícono en Android («Ya pagué», «Pegar aviso»).

No traer: conectar bancos, IA, Siri y widgets (imposible en PWA), suscripciones, inversiones, crédito, varias monedas (propuesta aparte).

## 3. Idiomas, en tres líneas

finerd pasó a 29 idiomas el 3 de octubre y no se sabe cómo. Homecoming puede ir a más en el mismo archivo (+16 KB por idioma), pero antes hay que limpiar unos 20 lugares que asumen solo español e inglés y los plurales con regex: tercer idioma ≈ 1–2 semanas, los siguientes 3–5 días cada uno (estimación de C2, sin plan contra el código). No se construye nada ahora; solo convenciones para el código nuevo (C2 §3) y una decisión: que un respaldo con otro idioma no se rechace entero.

## 4. ¿Está al nivel? (cinco líneas)

1. Lo único que no vimos en ninguna de 26 apps es el arte tico; horas, plan de salida, voseo y «sin cuenta» existen por separado (HourSpend, Tabs, Desdeuda); las cinco juntas no las vimos en ninguna (Tabs y Desdeuda, solo por la ficha).
2. A la par en jerarquía, contraste, claro y oscuro y primer uso; por encima en la acción a la vista, el ✓ con palabra, el arte y, en Costa Rica, el tono (con los hosts que abriste vimos las capturas de los 8 bancos: ninguno vosea dentro de la app).
3. Por debajo en lo medido: más palabras por pantalla que finerd (2 a 6 veces) y que la mayoría de las 26 en sus capturas de venta (cerca de Monzo y Yape, lejos de N26), pulido (encabezados, esquinas, horas chiquitas en Hoy, «Más abajo» tapa texto) y, probablemente, el texto grande del iPhone (letra fija en 16 px; se mide en un minuto).
4. El avance por deuda lo muestra Tabs en sus capturas (barra por deuda y fecha de fin); ninguna otra de las 26: patrón para traer. Movimiento: no sé.
5. La competencia cercana: **Tabs**, app tica de agosto según su ficha de Play (voseo, colones, sin cuenta, ₡3 100 una vez), y **Desdeuda** (en español, bola de nieve y avalancha, sin cuenta; 2 de octubre). Con los hosts que abriste ya vimos tres capturas de Tabs: oscura con amarillo, tutea, una fila por deuda con barra y fecha de fin. Ya no hace falta que mandés las de la ficha; si la instalás, lo que sirve es ver qué pasa al tocar una deuda y el «¿y si…?».

![Tabs, lista de deudas (captura de venta de la App Store)](imagenes/van-tabs-1.jpg)

## 5. Tres direcciones de interfaz (maquetas en copia)

![Hoy de día: v7.55 y E1](imagenes/e-par-hoy-390-dia-1.jpg)
![Hoy de día: E2 y E3](imagenes/e-par-hoy-390-dia-2.jpg)
*Pregunta: de las cuatro Hoy, ¿cuál abrirías todos los días? (Las cuatro juntas, más chicas: `e-comparar-hoy-390-dia.jpg`; el texto se lee en las imágenes sueltas.)*

![E1 · Un número](imagenes/e1-hoy-390-dia.png)
*E1, 9–13 h estimadas: el cambio más chico y se queda el arte; pero en la primera pantalla hay más palabras que hoy, la tarifa por hora se va de la app y se pierde la línea de cuotas de Hoy. Pregunta: ¿te sirve que Hoy muestre solo el pago y un botón, y que las horas y lo que te queda bajen a dos tarjetas chicas?*

![E2 · Lista](imagenes/e2-hoy-390-dia.png)
*E2, 22–32 h estimadas: Hoy cabe en una pantalla y el scroll baja a la mitad; rompe más pruebas y también pierde la tarifa por hora y la línea de cuotas de Hoy. Pregunta: ¿preferís todo en lista como WhatsApp, aunque Hoy, Deudas y Tu plata se queden sin dibujos?*

![E3 · Arte adelante, de noche](imagenes/e3-hoy-390-noche.png)
*E3, 13–18 h estimadas más arte nuevo: la primera pantalla con menos palabras; pero el carrusel esconde deudas, «Ya pagué» queda bajo las pestañas en un iPhone SE de 2016 y se pierde la línea de cuotas de Deudas. Pregunta: ¿querés el arte al frente, o solo cuando todo el mes está pagado?*

![E3 · Deudas en carrusel](imagenes/e3-deudas-390-dia.png)
*Pregunta: ¿deudas en tarjetas que se pasan de lado, una por vez, o en lista?*

![E2 · Deudas con barra](imagenes/e2-deudas-390-dia.png)
*Pregunta: ¿una barra de avance por deuda en la pestaña, aunque el préstamo grande muestre «2 %» (mide desde que lo anotaste), o primero en la hoja de cada deuda, como propone B?*

Mi recomendación, criterio y no dato: E1 como base, devolviéndole a Hoy lo que quita; E3 solo cuando todo el mes está pagado; E2 como referencia. Una cosa que ninguna de las tres hace y vos ya decidiste (6l D2-A): las horas como la cifra grande de Hoy. Antes de elegir, probar con 5 personas qué pregunta trae la gente al abrir: «¿cuánto pago?» o «¿cuánto me falta?». Las horas son estimaciones de los agentes. Nada va a tu enlace: spec primero, después un enlace de prueba aparte.

Si querés ayudar con cinco capturas o grabaciones de 10 segundos de apps que ya tenés (WhatsApp al borrar un mensaje, tu banco, Tabs si la instalás, una hoja que sube, y Homecoming con el texto del iPhone al máximo), la lista está en `vanguardia/SINTESIS-vanguardia.md` §6.

## Cómo llegué aquí

Supuse que lo que más te importa es A y que querés una recomendación con sus dudas. Pesé más lo medido y la fuente primaria que el buscador, y más a los escépticos y al revisor que a los informes que corrigieron: el de D me quitó «ninguna otra app hace esto», el de E «lo que menos rompe», el revisor «Android con dos toques». Dudo sobre todo del camino de iPhone (una sola fuente, sin prueba) y de las horas de las maquetas. Hasta el 6 oct no vi ni una pantalla de 22 de las 26 apps ni de Tabs (el proxy bloqueaba las imágenes y no lo rodeé); el 7 oct, con los hosts que abriste, se vieron capturas de venta de todas, con un escéptico por región: cambian detalles (texto, tono de los bancos, ocultar saldo), no el veredicto. Sesgos: fuentes en inglés y de EE. UU./Europa, gusto por «menos es más» que empuja a E1, y ganas de quedar bien con el producto, que compensé poniendo el «por debajo» con cifras.
