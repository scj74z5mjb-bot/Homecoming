# Qué le falta a Homecoming (5 oct)

Para Wilmer. Orden: primero lo que más le sirve a alguien como tu barbero; a igual impacto, lo de menos esfuerzo.
Esfuerzo chico, medio o grande: **es un tamaño a ojo, sin plan contra el código**. No pongo horas (lección del 3 oct).
Lo que hoy ya está en otro frente no se repite aquí: el texto de «¿Cuál me conviene?», «anotala acá», el tarrito, Ajustes, el recorrido y el recibo repetido.

## A. Para que la beta funcione con gente real (hoy rompe o confunde)

1. **Una dirección de beta de verdad.** Netlify publica la v7.16. El prototipo vive en claude.ai, donde no bajan el respaldo ni el calendario y la app no se instala con sus propios datos. Falta elegir la versión y publicarla en una rama aparte de Netlify, nunca en `main`. · impacto: sin esto el barbero no la puede usar · esfuerzo: chico, y vos activás la rama en Netlify (no comprobado en tu cuenta).
2. **Los datos se pueden perder.** En Safari, sin instalar, iOS borra todo después de 7 días de usar Safari sin abrir la app (WebKit). La app pide instalarla solo dentro de «Tu respaldo» y nunca recuerda bajar el respaldo (medido: ni la bienvenida ni las 4 pestañas lo dicen). · alto · chico (el texto para instalar ya existe; el del recordatorio falta).
3. **La deuda baja más rápido en la app que en el banco.** En «Ya pagué», los intereses arrancan en 0. Medido en Chromium: con «Tarjeta principal» (₡4,890,411 al 36 %), pagar el mínimo de ₡230,000 baja la deuda ₡230,000 y dice «33 horas a casa». Restando el interés del mes (unos ₡146,712), bajaría unos ₡83,000. Tampoco hay cómo poner el saldo del estado de cuenta cada mes. La propuesta de 6e5 D, interés estimado, espera desde el 27 set. · alto (números falsos) · chico.
4. **Cómo te avisan los testers.** La app no tiene botón de «Contanos». La guía describe la v7.34 (Armá tu plan en 4 pasos, «Me cayó plata extra»). La encuesta es de v6: pregunta si pagarían US$2.99 por un «registro automático de tus correos del banco» que una PWA no puede hacer. · medio-alto (sin esto la beta no enseña nada) · chico.
5. **Armá tu plan sigue difícil.** En la prueba del 2 oct, 1 de 10 personas lo terminó del todo, con unos 30 toques. Eran personas simuladas, no gente real. Las apps que lo hacen bien piden una cosa por pantalla y 3 datos por deuda (GOV.UK, Debt Payoff Planner; informe R2 del 30 set). · alto · grande.

## B. Ya decidido o investigado: falta construir

6. **En camino, no lo repito:** «Tu mes» (6l R) y la lista 6l S (v7.56–v7.60: pago contado dos veces, pago a medias, cuotas, coma de miles). · alto · en curso.
7. **Peso de la app: 5.4 MB.** La primera vez con datos móviles tarda. Hay una opción medida: el arte a 480×360 sin cambiar dibujos. Decidís vos. · medio · chico.
8. **Quincena (dos días de pago).** Por ley, a quien hace trabajo manual se le paga cada quincena como máximo (Código de Trabajo, art. 168). Cambia el motor, el recibo y `mathcheck`. · alto para asalariados · grande.
9. **Aguinaldo.** La beta va a caer en diciembre. El reparto y «Lo pago con el aguinaldo» (6e6) esperan decisión. Al barbero no le aplica: no recibe aguinaldo. · medio · medio.
10. **«Pegar» el mensaje del banco** (SINPE, compra) para anotar sin escribir. Es lo realista en vez de «leer correos». Antes hacen falta 15 mensajes reales de 5 bancos. · medio · medio.
11. **Respaldo y pareja (6j).** Ya está construido, pero no se ofrece. Faltan los paquetes 3–4: probar el servidor en Netlify real y una subida que no cuente dos veces. «Pareja» es tu idea PRO n.º 1. · medio · grande.

## C. Ideas nuevas con evidencia

12. **Ingreso que varía (el barbero).** Hoy la app pregunta «lo que te llega al mes» y dice «hasta que te paguen el 24». Una línea en esa pregunta, y la semana a la vista en Tu plata:
    - ES: «Si te entra distinto cada mes, poné lo de un mes flojo.»
    - EN: «If it changes every month, use a slow month.»

    En Costa Rica, el 38.2 % del empleo es informal y entre quienes trabajan por cuenta propia es el 85.4 % (INEC). · alto · chico-medio.
13. **«No me alcanza este mes».** Qué pagar primero y cómo pedir un arreglo de pago. Hoy la app dice «hablá con el banco» aunque te haya prestado un familiar. Entre quienes ganan menos de ₡500 mil, del 57 al 63 % pide prestado a familia, amigos o compañeros (OCF). Es consejo: pasa por vos y quizá por el abogado. · alto en el apuro · medio.
14. **Mandale tu avance a alguien de confianza** por WhatsApp: una imagen con lo que bajó este mes. Vos elegís a quién y qué se manda. En un experimento, compartir el avance con una persona del pueblo subió el ahorro un 36 % (Breza y Chandrasekhar). · medio · chico.
15. **«Me ofrecen una compra de saldos» en ¿Y si…?** Compara seguir igual contra la oferta y muestra el total de intereses, no solo la cuota: a 60 meses (oferta del BCR), la cuota baja pero el total puede subir. Le sirve más a quien tiene tarjeta que al barbero (OCF: entre quienes menos ganan, solo el 13 % nombra la tarjeta). · bajo-medio · chico.

**No entraron:**
- Voz o «Escuchar»: la evidencia fuerte es con gente que casi no lee (R2).
- Colones y dólares: es una idea guardada, sin decisión.
- «Cuando empezaste debías X horas»: falta guardar el punto de partida (V3).
- El puntito en el ícono: no avisa sin servidor (V3).
- Leer fotos de recibos con la cámara: nunca, mientras la app no tenga servidor.
- Notificaciones: necesitan servidor.

## Fuentes, evaluadas

| Fuente | Quién y sesgo | ¿Primaria? | ¿La abrí? |
|---|---|---|---|
| WebKit, «Full Third-Party Cookie Blocking and More» (24 mar 2020) | El equipo de Safari habla de su propia regla; pudo cambiar (la actualización de 2023 la leyó R3) | Sí | Sí |
| INEC, Encuesta Continua de Empleo, I trimestre 2026 | Oficial de Costa Rica | Sí | **No**: la red la bloqueó; las cifras salen del resumen del buscador |
| OCF, encuesta de endeudamiento (nov 2020, 1,200 personas, ±2.8 %) | Observatorio tico; es de 2020, en pandemia | Sí (la nota) | Sí, la nota; el informe completo no |
| Breza y Chandrasekhar, *Econometrica* 2019 | Experimento al azar, revista de primer nivel; es de ahorro en aldeas de India, no de deudas | Sí | Solo el resumen (RePEc); el 36 % sale del buscador |
| Medhi y otros, 2011 (personas que leen poco; India, Kenia, Filipinas, Sudáfrica) | Académica | Sí | La leyó completa R2 (30 set) |
| YNAB, blog sobre ingreso variable | Vende su app; no es un estudio | No | Sí |
| CFPB, «Your Money, Your Goals» | Regulador de EE. UU.; público de EE. UU. | Sí | **No**: la red la bloqueó; solo el resumen |
| BCR, promoción de compra de saldos a 60 meses | Banco: anuncio propio | Sí, de su oferta | No, solo el buscador |
| MDN y caniuse, compartir archivos desde Safari en iOS 15 o después | Referencia técnica | Sí | MDN sí; caniuse por el buscador |
| Repo: código v7.55 (medido en Chromium), `prototipo-6l/SINTESIS.md`, `r6-completitud`, `2026-09-28/LEEME.md` y verificaciones | Nuestro; las personas de la prueba son simuladas, no gente real | — | Sí |

**No comprobado en iPhone:** nada de esta lista. Lo del punto 3 lo medí en Chromium.

## Cómo llegué aquí
- **Supuse** que tu barbero es independiente: cobra por día, a menudo por SINPE o en efectivo, sin salario fijo ni aguinaldo. No lo confirmaste.
- **Pesé más** lo que hace que la beta no funcione o dé números falsos (1–3) que las funciones nuevas. Una app que pierde datos o miente sobre la deuda no se recupera con funciones nuevas.
- **Dudas:**
  - El tamaño del esfuerzo es a ojo.
  - En 14 y 15 la evidencia es de otros países y de ahorro, no de deudas en Costa Rica.
  - El 36 % y las cifras del INEC no las leí en la fuente.
- **Sesgo:** soy el mismo modelo que escribió la mayoría de las investigaciones que cito.
- **Skills:** ninguno aplicaba. Es un archivo de entrada para el workflow, no una página ni un documento compartido.
- **Revisión:** no pasó por `revisor-entrega`; la hace el workflow.
