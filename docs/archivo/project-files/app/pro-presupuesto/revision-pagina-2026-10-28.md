# Revisión de la página «El presupuesto del PRO: 4 preguntas» · 28 oct 2026

Revisor de entregas (solo lectura). Página: `scratchpad/tandapro/tanda-presupuesto.html` con `fotos/p4-tele.jpg` y `fotos/tuplata-arriba.jpg`. Contra: el borrador `docs/investigacion/2026-10-28/pro-presupuesto/spec-borrador.md` @ 918acc1 (igual al de la rama, `git diff` vacío) y las revisiones 3 y 4 de la cuenta.

## Veredicto: **listo con arreglos** (los dos primeros antes de mandarla)

## Hallazgos, del más grave al menos grave

**1 · Las fotos no se pueden leer en el teléfono (medio).** Las dos fotos traen dos pantallas lado a lado (2820 px de ancho). A 440 px la imagen mide 356 px: cada pantalla queda en 178 px, los rótulos de la tarjeta a unos 5 px. Abierta en el diálogo mide 422 px (211 por lado): tampoco se lee. Wilmer pidió «una foto por cosa» (ESTADO 7, 3 oct). Arreglo: en P4 una foto para A y otra para B (cada una a 440 de ancho de origen, una debajo de la otra); en «Dónde va», día y noche aparte. Si pinchar la foto en el visor acerca o no, no lo pude comprobar (no comprobado en el visor de claude.ai ni en iPhone).

**2 · P4 B: el texto no dice lo que enseña la foto (medio).** La foto B dice «NO ALCANZA POR ₡50,000» y la cajita «Por día» desaparece; el texto solo dice «Lo que te queda baja». Wilmer va a ver un rótulo nuevo sin explicación. Arreglo, una frase en «Por qué B»: «Con B, «Lo que te queda» pasa de ₡250,000 a «No alcanza por ₡50,000» (le restás la tele de ₡300,000) y «Por día» no sale, como hoy cuando el plan no alcanza.» La cuenta cuadra: `G = 0 + 300,000`; `250,000 − 300,000 = −50,000`. Dos cosas que el borrador deja sin definir y la foto decide sola: (a) el borrador dice «sale con «−»» y la app de hoy (v7.70.2, `moneyCard`) y la foto dicen «No alcanza por {x}», no «−₡50,000»; (b) hoy con `free < 0` sale además el consejo `r_short_b` («Podés bajar el ahorro o lo de más…»), y la foto B no lo trae. Corregir el borrador para que diga «No alcanza por» y decidir si el consejo sale con `free − G < 0` (si sale, habla del plan, no de la tele).

**3 · No dice qué hacer con la respuesta (bajo).** La barra copia «1A 2B 3Sí 4B» pero nada dice dónde pegarla. Arreglo: en la intro, «Tocá tu opción en cada una, copiá la línea de abajo y pegala en el chat.» Y en P3 y P4 una línea visible «Regla de la cuenta: necesito tu sí escrito» (hoy está solo en el rótulo «· regla de la cuenta» y en la intro; el borrador la pone en cada pregunta).

**4 · P2: falta un costo de B que está en el borrador (bajo).** El borrador (línea 112) dice que con B «Tu mes» cuenta las deudas por mes y la tarjeta desde el día de pago; Revisión 4 lo nombra como «dos ventanas». La página lo omite. Arreglo: «y «Tu mes» cuenta las deudas por mes de calendario, así que la pantalla tiene dos ventanas».

**5 · La regla «con 2 A, 1 y 4 van con A» (bajo).** Está dicha en la opción A de P2 y el script la cumple (probado: 1B+4A → tocar 2A da «1A 2A 3Sí 4A», 1B y 4B quedan apagados y un clic forzado no los cambia; 2B los vuelve a prender). Dos detalles: el aviso de por qué están apagados va en `title`, que en iPhone no se ve; y al volver a 2B no vuelve lo que había elegido antes (queda 1A 4A). Arreglo: un texto corto bajo los botones de P1 y P4 cuando 2A está puesta («Con 2 A, va A»).

**6 · Pequeños del texto (bajo).**
- P1 A: la página agrega «Lo gastado se ve en las cajitas de los grupos» (no está en el borrador; es cierto) y omite que también salen las cajitas «Sin grupo» (borrador P1 A).
- P2, ejemplo: «(con la plata de setiembre)» va después de los dos primeros gastos; se puede leer como si los tres fueran de setiembre. Mejor: «el alquiler de ₡380,000 el 3 y ₡200,000 de comida el 10, los dos con la plata de setiembre, y ₡30,000 el 16».
- P4 B: «con una fila «Otros y lo que te pasaste»» sin decir dónde (en «Tu mes» y en el recibo).
- «Textos nuevos»: faltan los dos títulos que salen en las fotos: «Lo básico hasta tu día de pago» / «Lo básico este mes» y «Otros, hasta tu día de pago» / «Otros este mes» (dependen de P2; se pueden listar así).
- Intro: «en xhigh» es jerga; «con el máximo esfuerzo» o quitarlo.

**7 · Lo que publica el que entrega (aviso).** `tandapro/fotos/` trae 60 PNG viejos y scripts (`ed_pro.py`, `fotos.py`…). Al publicar con `files`, mapear solo las dos JPG, no la carpeta.

## Lo que está bien (con la prueba)
- Preguntas, opciones y recomendadas iguales al borrador (P1 A, P2 B, P3 Sí, P4 B); «No hay otra opción que cuadre» en P3; «Cambia lo que aprobaste el 15 de octubre» en P4; «Después, aparte» con la quincena y el color de las deudas; «No es pregunta» en «Dónde va».
- Números: P2, A = 800,000 − (380,000 + 200,000 + 30,000) = 190,000; B = 800,000 − 30,000 = 770,000. Maqueta: gastado 312,500 + 96,300 + 41,200 + 12,000 + 58,900 = 520,900; B: 800,000 − 520,900 = 279,100, barra 65 %; A: 279,100 − 300,000 = −20,900, barra (520,900 + 300,000) ÷ 800,000 → llena. Gustitos 50,000 − 58,900 = −8,900. «27 días hasta el 24» (28 oct → 24 nov) y «Por día ₡8,000» (250,000 ÷ 31 = 8,064 → centena hacia abajo, 6o.1 C2) cuadran. Las fotos muestran exactamente eso, lado A/B y día/noche con rótulo.
- Avisos: «Fotos de maqueta», «Chromium a 440 px, no comprobado en iPhone» en la intro.
- Español con voseo, frases cortas; sin apellidos, sin el Excel, sin nombres de modelo; paleta y tipografía propias de la tanda (no toca la app).
- Mecánica (Playwright, Chromium 1194, 320/390/440, claro y oscuro): sin scroll horizontal (`scrollWidth = clientWidth`), ningún elemento fuera del ancho, barra fija de borde a borde, `#ans` arranca en «1A 2B 3Sí 4B», botón «Copiar» presente y pasa a «Copiado», 3No da «… 3No …», diálogo abre y cierra con Esc, imágenes cargan (lazy, al bajar), 0 errores ni avisos de consola, fondo del body puesto en los dos temas, tokens en `:root` con las dos guardas de oscuro.

## Lo que no pude revisar
- El visor de claude.ai: el archivo no trae `<!doctype>`, `<html>` ni `<meta viewport>` (en `file://` corre en quirks, `BackCompat`); depende del esqueleto que pone el Artifact. No comprobado ahí ni en iPhone (pinchar para acercar, barra fija con la barra de Safari, fuentes de Google).
- Si el revisor del borrador ya pidió algo de esto: no leí `revision-borrador-2026-10-28.md` entero, solo su mención en el borrador.

## Cómo llegué aquí
Supuse que el borrador @ 918acc1 es la fuente y comparé cada opción palabra por palabra; recalculé los números desde las reglas B5–B6 y la maqueta, no desde las fotos. Pesé más lo que Wilmer ve en el teléfono (fotos ilegibles, rótulo «No alcanza por» sin explicar) que la mecánica, que pasó limpia. Dudas: cuánto acerca el visor al tocar la foto; si el consejo `r_short_b` debe salir con `free − G < 0`. Sesgo posible: pedir más texto en una tanda que Wilmer quiere corta; por eso cada arreglo es una frase.
