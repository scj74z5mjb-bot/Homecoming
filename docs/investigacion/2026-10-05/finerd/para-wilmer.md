# Para Wilmer · finerd y Homecoming, en corto

6 oct 2026. Lo largo está en `SINTESIS.md`; `LEEME.md` dice qué hay. Nada se construyó: `app/` no se tocó. **No comprobado en iPhone ni en Android.** Skills: ninguno aplica (documentos). Toques: siempre contando el de confirmar.

**Actualización 2 (6 oct):** con servidor, qué construir y en qué orden está en `servidor/SINTESIS-servidor.md` (once escenarios, fases y 13 decisiones; revisada por otro modelo). Manda sobre lo de abajo.

**Actualización (6 oct, noche):** dijiste que el servidor sí se puede usar. Entonces el camino principal cambia: ver `A5-camino-por-correo.md` (una página). Lo que más rinde con una sola configuración es el aviso del banco **por correo** → buzón en nuestro servidor → «Por confirmar». Lo de abajo sigue valiendo para todo lo demás.

## 1. ¿Se puede copiar lo de anotar pagos solo?

- **finerd no lee el banco.** Un atajo manda cada pago con Apple Pay (o, desde iOS 27, el aviso del banco) a su servidor y a OpenAI. Pro: USD 14,99 al mes.
- **iPhone: cero toques, no.** Lo único sin servidor es un atajo que copia el dato y abre Homecoming: 3 toques, 4 si hay que elegir la deuda. Depende de que «Abrir app» de Atajos liste a Homecoming; la guía no lo dice [NV]. El disparador de Wallet (desde iOS 17) y el de «Mensaje» pueden correr sin preguntar si se activa (y quizá también cada acción); el de «Notificación» (iOS 27) puede pedir un toque por aviso.
- **Android: sí, sin app nativa.** Copiar el SMS y pegarlo: 4 toques (5 con deuda). «Compartir a Homecoming» desde Mensajes de Google no está confirmado: la ayuda de Google solo habla de Reenviar y Copiar. Solo Chrome o Samsung Internet; antes, arreglar `sw.js`.
- **Hoy «Ya pagué» ya son 2 toques.** Nada de esto ahorra toques: trae el monto real, la fecha y los pagos que no son la cuota.
- **Cero toques** solo con app nativa (Apple US$99 al año; Google US$25 una vez, 12 probadores por 14 días, un Android físico, quizá cuenta de empresa [NV]) o con un servidor que vea tus montos, que rompe 6j. Un automatizador en Android no es para el barbero.
- **Cuánto cuesta «Pegar» + «Por confirmar»:** días con pruebas; orden de magnitud mío, sin plan contra el código.
- Para la gente: **«la app prepara lo aburrido; vos lo confirmás con un toque»**.

![finerd en la App Store: «Track every Apple Pay tap»](imagenes/finerd-tienda-4-applepay.jpg)
*Pregunta: ¿me mandás capturas de tu automatización de finerd y la versión de iOS?*

![Camino del portapapeles (esquema; «automático» = si el banco manda el dato; cuenta 2 toques sin el de confirmar)](imagenes/a2-camino-portapapeles.png)
*Pregunta: ¿hacés las pruebas 1, 2 y 4 de A §6 (3 minutos, con captura)? La 2 decide: Atajos → «Abrir app» → ¿aparece Homecoming? En iOS 27 la automatización se arma dentro del atajo.*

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

finerd pasó a 29 idiomas el 3 de octubre y no se sabe cómo. Homecoming puede ir a más en el mismo archivo (+16 KB por idioma), pero antes hay que limpiar unos 20 lugares que asumen solo español e inglés.
Semanas el tercero, días los siguientes: orden de magnitud de C2, sin plan contra el código.
No se construye nada ahora; solo convenciones para el código nuevo y una decisión: que un respaldo con otro idioma no se rechace entero.

## 4. ¿Está al nivel? (cinco líneas)

1. Ninguna de las 26 tiene arte tico; las cinco juntas (horas, plan de salida, voseo, sin cuenta, arte), en ninguna (Tabs y Desdeuda: solo capturas de venta, no por dentro).
2. A la par en jerarquía, contraste, claro/oscuro y primer uso; por encima en acción visible, ✓ con palabra, arte y tono tico.
3. Por debajo en lo medido: más palabras por pantalla que finerd (2 a 6 veces), pulido, y probablemente el texto grande del iPhone.
4. El avance por deuda lo muestran Tabs y Desdeuda (apps de deudas, fuera de las 26); ninguna de las 26: patrón para traer.
5. Competencia cercana: Tabs (tica; vosea en su ficha de Play y tutea dentro; colones; sin cuenta) y Desdeuda (bola de nieve y avalancha, sin cuenta).

![Tabs, lista de deudas (captura de venta de la App Store)](imagenes/van-tabs-1.jpg)
*Pregunta: ¿una barra y una fecha de fin por deuda, como Tabs y Desdeuda?*

## 5. Tres direcciones de interfaz (maquetas en copia)

![Hoy de día: v7.55 y E1](imagenes/e-par-hoy-390-dia-1.jpg)
*Pregunta: ¿v7.55 o E1?*

![Hoy de día: E2 y E3](imagenes/e-par-hoy-390-dia-2.jpg)
*Pregunta: de las cuatro Hoy, ¿cuál abrirías todos los días?*

![E1 · Un número](imagenes/e1-hoy-390-dia.png)
*E1 (9–13 h, estimadas por agentes): el cambio más chico; pierde la tarifa por hora y la línea de cuotas. Pregunta: ¿te sirve que Hoy muestre solo el pago y un botón?*

![E2 · Lista](imagenes/e2-hoy-390-dia.png)
*E2 (22–32 h, estimadas por agentes): cabe en una pantalla; rompe más pruebas y pierde la tarifa por hora y la línea de cuotas. Pregunta: ¿preferís todo en lista, sin dibujos?*

![E3 · Arte adelante, de noche](imagenes/e3-hoy-390-noche.png)
*E3 (13–18 h, estimadas por agentes): menos palabras; el carrusel esconde deudas y pierde la línea de cuotas. Pregunta: ¿arte al frente, o solo con todo el mes pagado?*

![E3 · Deudas en carrusel](imagenes/e3-deudas-390-dia.png)
*Pregunta: ¿deudas en tarjetas que se pasan de lado, una por vez, o en lista?*

![E2 · Deudas con barra](imagenes/e2-deudas-390-dia.png)
*Pregunta: ¿una barra de avance por deuda en la pestaña, o primero en la hoja de cada deuda?*

Recomendación (criterio, no dato): E1 como base, devolviéndole a Hoy lo que quita; E3 solo con todo el mes pagado; E2 como referencia. Las horas como la cifra grande de Hoy ya lo decidiste (6l D2-A). Probar con 5 personas. Nada va a tu enlace.

Cinco capturas o grabaciones de 10 s de apps que ya tenés ayudarían: lista en `vanguardia/SINTESIS-vanguardia.md` §6.

## Cómo llegué aquí

Supuse que te importa más A y que querés una recomendación con dudas. Pesé más lo medido y la fuente primaria que el buscador, y más a escépticos y revisor. Dudo del camino de iPhone (una sola fuente, sin prueba) y de las horas de las maquetas. Hasta que abriste los hosts (6 oct, ~03:00 UTC) no vi ni una pantalla de 22 de las 26 apps ni de Tabs; después, capturas de venta de todas, con un escéptico por región: cambian detalles, no el veredicto. Sesgos: fuentes en inglés y de EE. UU./Europa, gusto por «menos es más» que empuja a E1, ganas de quedar bien con el producto, compensadas poniendo el «por debajo» con cifras.
