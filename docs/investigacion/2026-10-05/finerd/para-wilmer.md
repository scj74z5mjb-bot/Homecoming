# Para Wilmer · finerd y Homecoming, en corto

6 oct 2026. Todo lo largo está en `SINTESIS.md` y en los informes. Nada de esto se construyó: `app/` no se tocó. **No comprobado en iPhone:** ninguna automatización ni maqueta se probó en un teléfono.

## 1. ¿Se puede copiar lo de anotar pagos solo?

**Cómo lo hace finerd.** No lee el banco. En iPhone te instala un atajo y una automatización de Atajos: cuando pagás con Apple Pay (o, desde iOS 27, cuando llega el aviso del banco), el atajo manda el dato a su servidor y de ahí a OpenAI. Es Pro (USD 14,99 al mes). Solo ve Apple Pay: no SINPE Móvil ni tarjeta física.

![Carrusel de finerd: «Track every Apple Pay tap»](imagenes/finerd-tienda-4-applepay.jpg)
*Tu captura 4. Pregunta: ¿me mandás capturas de tu automatización de finerd (disparador, acciones) y la versión de iOS?*

**iPhone: cero toques, no. Dos o tres, tal vez.** Una web app instalada no recibe nada de otra app: un enlace abre Safari, no la app. El único camino sin servidor es un atajo que **copia** el dato y **abre Homecoming**, y vos tocás «Pegar». Depende de una cosa que nadie ha probado: que «Abrir app» de Atajos liste a Homecoming.

![Camino del portapapeles](imagenes/a2-camino-portapapeles.png)
*Pregunta: ¿hacés las 6 pruebas de A §6 en tu iPhone (10 minutos, con captura)? La 2 decide todo: Atajos → «Abrir app» → ¿aparece Homecoming y abre la app o Safari?*

**Android: sí, con dos toques.** El SMS o el aviso del banco se comparte a Homecoming (Compartir → Homecoming), sin app nativa; solo en Chrome o Samsung Internet, y antes hay que arreglar el `sw.js`. Automático de verdad solo con Tasker/MacroDroid (no es para el barbero) o app nativa.

**Cero toques en los dos solo con app nativa** (iPhone: US$99 al año, Mac y revisión de Apple; Android: US$25 y 12 probadores por 14 días) **o con un servidor que vea tus montos**, que rompe la promesa de 6j.

**Cuánto cuesta lo que sí sirve ya:** «Pegar lo del banco» + lista «Por confirmar» (nada se guarda sin un toque) son días con pruebas; el atajo y el compartir de Android son poco código y mucha prueba en teléfonos reales. Horas exactas, solo con un plan contra el código (regla del 3 oct).

Lo honesto para decirle a la gente: **«La app prepara lo aburrido; vos lo confirmás con un toque.»**

## 2. Qué más traer (sin servidor, sin cuenta)

1. «Por confirmar»: lo pegado queda listo; un toque guarda, otro descarta.
2. Cuadrar con el estado de cuenta una vez al mes, sin culpa (toca el motor: spec y `mathcheck` antes).
3. Ocultar montos con un toque.
4. «Cómo se paga» en cada deuda: IBAN con «Copiar».
5. Recordar nombres («Automercado → comida»), local.
6. Pegar tu lista de deudas desde Excel, Notas o WhatsApp para arrancar.
7. Atajos del ícono en Android («Ya pagué», «Pegar aviso»).
8. Ya está: «Ya pagué» lleno en Hoy; si querés, «¿Ya pagaste? Sí / Otro monto» el día que vence.

No traer: conectar bancos, IA, Siri y widgets (imposible en PWA), suscripciones, inversiones, crédito, varias monedas (propuesta aparte).

## 3. Idiomas, en tres líneas

finerd pasó a 29 idiomas el 3 de octubre y no se sabe cómo. Homecoming puede ir a más en el mismo archivo (+16 KB por idioma), pero antes hay que limpiar unos 20 lugares que asumen solo español e inglés y los plurales con regex: tercer idioma ≈ 1–2 semanas, los siguientes 3–5 días cada uno. No se construye nada ahora; solo convenciones para el código nuevo (C2 §3) y una decisión: que un respaldo con otro idioma no se rechace entero.

## 4. ¿Está al nivel? (cinco líneas)

Lo único que no vimos en ninguna de 26 apps es el arte tico; horas, plan de salida, voseo y «sin cuenta» existen por separado (HourSpend, Tabs, Desdeuda), y las cinco juntas no están en ninguna. A la par en jerarquía, contraste, tono, claro y oscuro y primer uso; por encima en la acción a la vista, el ✓ con palabra y el arte. Por debajo en lo medido: más palabras por pantalla que las imágenes de finerd (de 2 a 6 veces, según qué se cuente), pulido (encabezados, esquinas, horas chiquitas en Hoy, «Más abajo» tapa texto) y, probablemente, el texto grande del iPhone (letra fija en 16 px; se mide en un minuto). El avance por deuda no lo mostró nadie: es un patrón para traer. Movimiento: no sé. La competencia cercana: **Tabs**, app tica de agosto (voseo, colones, sin cuenta, ₡3 100 una vez) y **Desdeuda** (en español, bola de nieve y avalancha, sin cuenta; salió el 2 de octubre).

![Homecoming y finerd, Hoy](imagenes/homecoming-hoy-dia.png)
*Pregunta: ¿me mandás capturas de la ficha de Tabs en tu App Store (solo la ficha, sin instalar)?*

## 5. Tres direcciones de interfaz (maquetas en copia)

![v7.55, E1, E2, E3: Hoy de día](imagenes/e-comparar-hoy-390-dia.jpg)
*Pregunta: de las cuatro, ¿cuál abrirías todos los días?*

![E1 · Un número](imagenes/e1-hoy-390-dia.png)
*E1, 9–13 h estimadas; el cambio más chico y se queda el arte, pero la tarifa por hora se va de la app y en la primera pantalla hay más palabras que hoy. Pregunta: ¿te sirve que Hoy muestre solo el pago y un botón, y que las horas y lo que te queda bajen a dos tarjetas chicas?*

![E2 · Lista](imagenes/e2-hoy-390-dia.png)
*E2, 22–32 h estimadas; Hoy cabe en una pantalla y el scroll baja a la mitad, pero rompe más pruebas. Pregunta: ¿preferís todo en lista como WhatsApp, aunque Hoy, Deudas y Tu plata se queden sin dibujos?*

![E3 · Arte adelante, de noche](imagenes/e3-hoy-390-noche.png)
*E3, 13–18 h estimadas más arte nuevo; la primera pantalla con menos palabras de las cuatro. Pregunta: ¿querés el arte al frente, aunque haya que pedir dibujos nuevos y la tarjeta crezca? Una salida intermedia: el arte grande solo cuando todo el mes está pagado; con un pago pendiente, el número y el botón primero.*

![E3 · Deudas en carrusel](imagenes/e3-deudas-390-dia.png)
*Pregunta: ¿deudas en tarjetas que se pasan de lado, una por vez, o en lista?*

![E2 · Deudas con barra](imagenes/e2-deudas-390-dia.png)
*Pregunta: ¿una barra de avance por deuda en la pestaña, aunque el préstamo grande muestre «2 %» (mide desde que lo anotaste en la app), o primero en la hoja de cada deuda, como propone B?*

Mi recomendación, que es criterio y no dato: E1 como base, devolviéndole a Hoy lo que quita; E3 solo cuando todo el mes está pagado; E2 como referencia. Las horas son estimaciones de los agentes. Nada va a tu enlace: spec primero, después un enlace de prueba aparte.

## Cómo llegué aquí

Supuse que lo que más te importa es A, y que querés una recomendación con sus dudas, no un catálogo. Pesé más lo medido y lo leído en fuente primaria que lo que dice el buscador, y más a los escépticos que a los informes que refutaron. Dudo sobre todo del camino de 2–3 toques en iPhone (una sola fuente, sin prueba) y de las horas de las maquetas (estimaciones). No vi ni una pantalla de 23 de las 26 apps ni de Tabs: el proxy bloquea las imágenes de las tiendas y no lo rodeé. El escéptico de D me corrigió lo más importante: la primera versión decía que Homecoming hace lo que «ninguna otra» hace, y no era cierto pieza por pieza. Sesgos: fuentes en inglés y de EE. UU./Europa, gusto por «menos es más» que empuja a E1, y la presión a quedar bien con el producto, que compensé poniendo el «por debajo» con cifras.
