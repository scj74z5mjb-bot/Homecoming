# Cierre de la beta · grupo «lista-encuesta-mensaje» (P010, P119, P112)

Fecha: 9 nov 2026. Solo lectura. Versión mirada: v7.112 (rama proto/v7112, extraída en el scratchpad).
Nada de esto es palabra de Wil salvo lo que va entre comillas con fecha.

## Hechos, con su fuente

1. **U4 está construido en v7.112.** `app/index.html` línea 939: `APP_V='7.112'`, `BETA=true`, `FB_PHONE`. Claves `fb_door`, `fb_h`, `fb_q`… en español (l. 1336) e inglés (l. 1756). Hoja `shFb()` en l. 4046; fila en Ajustes en l. 4004.
2. **La prueba de U4 pasa.** `SOLO=appv,numero,8,2,3 python3 pruebas/v7112/u4_contanos.py` sobre la v7.112: 61 `ok_*` en verdadero, 0 en falso, `"fallan": {}`. Corrida con el Chromium 1243 (el 1194 que nombra el encargo no existe en este contenedor).
3. **La encuesta ya está rehecha en v7.112** (`app/encuesta.html`, 15 640 bytes, commit 616002d5 del 7 nov). 24 preguntas, las 24 en `LABELS`. No tiene «alpha», «2.99», «mandan solas», «Presupuesto» ni «Explorar» (revisado a mano con un script).
4. **La guía ya está al día en v7.112** (`app/guia.html`, 2 935 bytes, commit 7ffda7be del 7 nov). 7 tarjetas, enlace a `encuesta.html`, pie «Ajustes → Contanos». Sin «nadie más los ve», «Son 4 pasos» ni «tres preguntas».
5. **El plan de pruebas NO está al día.** `docs/investigacion/PLAN-PRUEBAS-BETA.md` (1005 líneas; último commit c5713c49, 1 oct) dice «App: v7.50 publicada». Tiene «Total al mes» 6 veces y «mínimos y cuotas» 10 veces (0 en la app), «v7.34» 7 veces, «US$2.99» 2 veces, y su punto 3 describe la encuesta vieja. El spec de U4 (nota del 7 nov) lo dice: «Plan de pruebas (P1–P18, R1–R6): no lo toca esta versión».
6. **Falta un bloque del plan que vive en otra rama.** La rama remota `dreamy-faraday-wt46rh` (mismo archivo del plan) tiene 10 líneas de más: «Bloque 6b · Tres preguntas de pago (2 min) — nuevo, 2026-10-14». No están en proto/v7112.
7. **La encuesta vieja SÍ está publicada hoy.** `curl` del 9 nov: `beta-prueba--nacatamal.netlify.app/encuesta.html` da 200, 9 257 bytes, con «alpha 6.15», «US$2.99» y «mandan solas». La guía de ahí (200) enlaza a ella. `nacatamal.netlify.app/encuesta.html` (producción) da 200 con las mismas tres frases.
8. **No hay nada que la tape.** `netlify.toml`: `publish = "app"`, sin `[[headers]]` ni redirecciones. Ninguna de esas páginas trae `x-robots-tag`. `sw.js` de v7.112 precarga `./guia.html` y `./encuesta.html`.
9. **beta-prueba sigue en v7.111** (49e133fd; su `sw.js` dice `homecoming-v7.111`), sin `fb_door` ni `APP_V`. El sitio `beta--nacatamal.netlify.app` da 404: todavía no existe.
10. **La encuesta nueva no tiene las dos preguntas del nombre.** Wil las aprobó el 3 nov 22:28:00Z («Sí, ok, recomendado el 1, está bien…», fila P089). No hay texto escrito para ellas en ningún archivo que revisé.
11. **Las frases del mensaje de producto no están en ningún documento.** Están solo en el chat (fila P112, 6 nov 05:42 a 06:07Z). `/mnt/project-files/narrativa/2026-11-03-narrativa-beta.md` es del 5 nov y no las trae; su punto 11.1 dice «nos falta el documento base».
12. **La app ya muestra lo que el mensaje promete.** En v7.112: `ct_prog_int_t` «Tus intereses», `int_save` «Con tu plan te ahorrás en intereses», `pay_toast` «Pago anotado. {hours} horas a casa.». P111 y P113 están en «hecho».

## Decisión por fila

### P010 · U4: «Contanos», APP_V, guía, encuesta, plan de pruebas

**Hecho en v7.112:** «Contanos», `APP_V`, la guía y la encuesta. **No hecho:** el plan de pruebas al día.

**Decisión:** subir v7.112 a beta-prueba con su revisión de entrega, y poner el plan de pruebas al día antes de la primera sesión con una persona.

Lo que falta de verdad:
- Revisión de entrega de v7.112 y subirla. Eso también reemplaza la encuesta vieja que hoy se ve.
- Una prueba automática corta para las pruebas 9 y 10 del spec (cada campo en `LABELS`, frases prohibidas, textos de la guía). Hoy `u4_contanos.py` solo compara el número. Que la escriba otro, no el que construyó.
- Poner al día `PLAN-PRUEBAS-BETA.md` y `PLAN-PRUEBAS-RESUMEN.md`: aplicar P1–P18 y R1–R6 releídos contra la v7.112 y traer el Bloque 6b de la otra rama. Es un documento para Wil, no texto de pantalla. U4 ya lo ordena (Wil, 6 oct).
- Solo Wil: prueba 12 (WhatsApp desde la app instalada en su iPhone y en un Android prestado) y prueba 11 (5 minutos con una persona), en el «Ensayo».

Necesita a Wil: solo para el iPhone y el Android. Bloquea la beta: sí. Tamaño: M.
Riesgo: `BETA=false` antes de pasar cualquier cosa a main; `whatsapp://` sin comprobar en iPhone.

### P119 · La encuesta vieja y las dos preguntas del nombre

**Decisión:** ni quitarla ni rehacerla ni enlazar afuera. Ya está rehecha en v7.112; al subirla, la vieja desaparece de beta-prueba. Lo único que falta son las dos preguntas del nombre, y su texto es nuevo: lo decide Wil.

Dónde van: en «Para el futuro», antes de la nota del 1 al 10. Las dos con su entrada en `LABELS`; si no, no llegan por WhatsApp.

**Pregunta para Wil:** ¿Con qué texto van las dos preguntas del nombre en la encuesta?

- **Una abierta y una de marcar** (recomendada). «¿Qué creés que quiere decir «Homecoming»?» (escriben) y «¿Te sale fácil decir «Homecoming»?» Sí / Más o menos / No. Mide si de verdad lo entienden. Unos 30 segundos más.
- **Las dos de marcar.** «¿Entendés el nombre «Homecoming»?» y «¿Te sale fácil decirlo?», las dos con Sí / Más o menos / No. Más rápido, pero la gente marca «Sí» sin entender.
- **Las dos abiertas.** «¿Qué creés que quiere decir «Homecoming»?» y «Si le contaras de la app a alguien, ¿cómo le dirías que se llama?». El mejor dato y el más lento.

Necesita a Wil: sí, texto nuevo. Bloquea la beta: no para subir (la encuesta se contesta al día 14), pero tiene que estar antes de mandarle el enlace a la primera persona. Tamaño: S.
Prueba que puede fallar: los dos campos nuevos están en `LABELS` y salen en el texto que se arma para WhatsApp; falla si falta uno.
Riesgo: la encuesta pasa a 26 preguntas y promete «cinco minutos»; eso no está medido.

Dos cosas chicas que vi:
- La casilla «¿Te alcanza?» sigue en la encuesta y esa frase ya no está en la app. El spec dice que E6 espera a Wil.
- El enlace de la guía no lleva `?v=`, así que el encabezado dice «beta». El spec lo permite (E1).

Aparte: la encuesta vieja en producción (`nacatamal.netlify.app`) no se arregla con esto. Sale de main cuando main reciba la versión nueva.

### P112 · El mensaje del producto

**Decisión:** el entregable que cierra la fila es una página, «Mensaje de Homecoming», guardada en la rama de narrativa y con copia en `/mnt/project-files/narrativa/`. No es texto de pantalla.

Qué lleva:
- Las frases de Wil del 6 nov, tal cual, con fecha y dónde están (fila P112).
- Las tres promesas (ahorrar, intereses, vivir mejor), cada una con la pantalla que hoy la muestra: el ahorro de emergencia, «Tus intereses» y «horas a casa».
- Qué es gratis y qué se cobraría, con sus palabras.
- La garantía como regla que se cumple, no como adorno («es algo que we have to abide», 6 nov 06:07:54Z; fila K063).
- Una nota: Wil escribió «pagar intereses»; se lee «pagar menos intereses». No se corrige sin él.

Necesita a Wil: no ahora. Durante la beta no se publica nada con estas frases. Cuando una frase pulida vaya a pantalla o a un anuncio, ahí sí. Bloquea la beta: no. Tamaño: S.
Prueba que puede fallar: cada frase del archivo calza letra por letra con la de la fila P112, y cada promesa nombra una clave que existe en `index.html`.
Riesgo: pulir las frases de Wil sin su sí.

## Lo que no pude comprobar

- **No comprobado en iPhone ni en Android:** que «Contanos» y la encuesta abran WhatsApp desde la app instalada (prueba 12 del spec). Solo lo puede ver Wil.
- **No comprobado con una persona:** que la encuesta se llene en 5 minutos (prueba 11).
- **No sé** si la revisión de entrega de v7.112 ya se hizo. La nota del 7 nov dice que faltaba.
- **No comprobado:** cómo se ven la guía y la encuesta con la letra del iPhone.
- **No revisé aquí** el `noindex` ni `presupuesto.html` publicado en beta-prueba: está en `analisis/v7112.md`.
- **No encontré** texto escrito para las dos preguntas del nombre. Las opciones de arriba son mías, no de Wil.
- **No corrí la suite completa**, solo los casos de U4 dichos arriba.

## Cómo llegué aquí

- Supuse que «al día» para el plan de pruebas es lo que pide U4 (P1–P18, R1–R6) y no una reescritura.
- Pesé más lo que se ve hoy en el enlace que lo que dicen las notas: por eso P010 bloquea.
- Duda: si las dos preguntas del nombre caben en los «cinco minutos».
- Sesgo posible: recomendar la pregunta abierta porque da mejor dato, aunque le cueste más a quien contesta.
