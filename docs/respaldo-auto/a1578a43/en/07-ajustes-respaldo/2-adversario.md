# 07-ajustes-respaldo · Adversario (v7.49, 2026-09-30)

Scripts y capturas: `adv/a1.py`, `adv/a1.json`, `adv/data-{en,es}-{360,390}.png`. Chromium 1194, `file://` con `window.HC_API` apuntando a `servidor/local.mjs` en un puerto al azar (20000–29999), apagado al terminar. No fijé el reloj: ningún veredicto depende de fechas. No toqué el repo.

## Veredictos

| id | veredicto | resumen |
|---|---|---|
| T1 | exagerado | Pasa, pero es el texto aprobado del spec 6j (línea 650) y pasa igual en español. No es un defecto del inglés; «media» es mucho. |
| T2 | refutado | Es lo que pide el spec 6j (línea 657): «se muestra la clave nueva y se confirma igual que al activar». La confirmación ya dice «A new key is created». Igual en español. |
| T3 | se_sostiene (baja) | Lo reproduje con un 500 de verdad, no solo con el servidor caído. Pasa igual en español. |
| T4 | refutado | Restaurar aplica el archivo completo (spec, línea 524: `Object.assign(sample(), respaldo)`). Si el respaldo es tuyo, trae tus preferencias. |
| T5 | se_sostiene (baja) | Medido. Las 3 líneas a 360 px son solo del inglés. El texto pegado a la izquierda pasa también en español. |
| T6 | refutado | El spec 6j (línea 647) dice «La hoja lo dice cuando no está instalada», sin condición de respaldo. Y la frase misma empieza con «To work well on iPhone». |

### T1 · exagerado
- **Lo reproduje** (`a1.json`, `en_hints` y `es_hints`). Con el respaldo apagado salen «Your numbers are stored locked on our server…» y luego «Stored only on this phone…». En español sale lo mismo: «Tus números se guardan cerrados en nuestro servidor…» y luego «Se guardan solo en este celular…».
- **Spec:** `sy_off_hint` es palabra por palabra el texto de 6j (HOMECOMING-v7-SPEC.md:650), que describe el bloque «Apagado». Es un texto aprobado, no un error de código ni de traducción.
- **Por qué no es «media»:**
  - No cambia datos ni lleva a una decisión que no se deshace.
  - El párrafo describe lo que hace el botón que está justo debajo («Turn on automatic backup»).
- **Lo que sí vale:** llevarle a Wilmer la propuesta de condicional en los dos idiomas. Como mejora de texto, baja.

### T2 · refutado
- **Spec 6j, línea 657:** «Después se muestra la clave nueva y se confirma igual que al activar; la copia vieja se borra del servidor.» Que se vea la misma hoja, con el mismo texto, es lo pedido.
- **La confirmación** (`sy_rot_confirm`, texto del spec) empieza con «A new key is created».
- **La confirmación de los 4 últimos caracteres** obliga a mirar la clave nueva. Lo admite el mismo tester.
- **No es del inglés:** en español es idéntico.
- **Queda como sugerencia de texto para Wilmer, no como defecto:** decir que el papel viejo ya no sirve y que el aviso final nombre la salida de los otros teléfonos.
- **Relacionado, sin repetirlo:** R4-02 (rotar borra la bóveda vieja sin traer lo último del otro teléfono) es otro problema.

### T3 · se_sostiene (baja)
- **La prueba del tester era débil.** Con el servidor apagado, `fetch` falla igual que sin red. Desde el navegador, eso es indistinguible de estar sin conexión, y `navigator.onLine` no es confiable: da `true` con wifi sin internet.
- **Por eso lo probé con un 500 real** (`page.route` sobre `/api/sync/**`, `navigator.onLine=true`):
  - «Connect another phone» da «Offline. Try again when you have internet.».
  - «Delete my copy from the server» → «Delete the copy» da lo mismo.
  - La línea de estado, en cambio, dice «Could not back up. It will try again on its own.».
  - En español es igual: «Sin conexión. Probá de nuevo cuando tengas internet.». No es del inglés.
- **Matiz:** la síntesis (`respaldo-revision-SINTESIS.md:92`) acepta `sy_err_net` para un 5xx en `syncJoin` («sy_err_net o un texto nuevo»). Entonces es una incoherencia con la línea de estado, no un error grave. No está reportado para `syncPair` ni para `sync-del` en R4, así que no es duplicado.
- Baja está bien.

### T4 · refutado
- **Lo reproduje:** app en inglés y tema oscuro, restaurar un archivo con `lang:'es'` y `theme:'light'`. La confirmación sale en inglés. Después el estado queda en `["es","light"]` y el aviso dice «Respaldo restaurado.».
- **Por qué no es defecto:**
  - El respaldo JSON es una copia completa de tus datos, y el spec lo describe así (línea 524: `Object.assign(sample(), respaldo)`).
  - `loadDemo` guarda el idioma y el tema porque el ejemplo no es tuyo. Tu respaldo sí lo es.
  - El caso de pareja que pone el tester se hace con el respaldo cifrado (6j), que no comparte `lang` ni `theme`. No se hace pasando un archivo.
- **Duplicado parcial:** R5-03 ya señala que restaurar aplica `theme`, `name` y `tips` sin revisarlos.
- **Nada es propio del inglés:** pasa igual en la otra dirección.
- Si Wilmer quiere otra cosa, es una decisión nueva, no un bug.

### T5 · se_sostiene (baja)
- **Medido** (`a1.json`, `adv/data-en-360.png`):

  | ancho | idioma | «Download backup» | «Export payments (CSV)» | alto de la fila |
  |---|---|---|---|---|
  | 360 px | inglés | 2 líneas | 3 líneas | 97 px |
  | 360 px | español | 2 líneas | 2 líneas | 75 px |
  | 390 px | inglés | 2 líneas | 2 líneas | 75 px |

  - A 360 px en inglés, «Download backup» tiene 19 px de margen a la izquierda y 57 a la derecha.
  - A 390 px, el texto partido queda a la izquierda en los dos idiomas: 19 px contra 72 en inglés y 19 contra 70 en español.
  - A 320 px los botones van en columna, una línea cada uno, y se ven bien.
- **Causa:** `text-align:left` heredado dentro de un `.btn` flex con `justify-content:center`.
- La alineación no es del inglés. Las 3 líneas sí.
- No está en R*.md. El tester 10-diseno-320-noche lo cita como causa común (`button{text-align:left}`), no como hallazgo aparte.

### T6 · refutado
- **Spec 6j, línea 647:** «En iPhone hay que tener la app instalada… La hoja lo dice cuando no está instalada.» El código hace exactamente eso.
- El riesgo de Safari (se borran los datos a los 7 días) no depende de que el respaldo esté encendido. Mostrarlo también encendido es coherente.
- **Para Android** (la beta incluye al menos 1, PLAN-PRUEBAS-BETA.md:79): la frase empieza con «To work well on iPhone», así que no le dice nada falso.
- El caso de Chromium de escritorio no es público de la app.
- Igual en español.
- Como mucho, es una sugerencia cosmética.

## Cómo llegué aquí
- **Qué supuse:** que el spec (HOMECOMING-v7-SPEC.md, 6j) es la fuente de verdad. Donde el texto o el comportamiento está escrito ahí, no es bug, aunque se pueda mejorar.
- **Qué pesé más:**
  - Si pasa igual en español: pasa en los seis casos, solo las 3 líneas de T5 son propias del inglés.
  - Si la prueba del tester medía lo que decía: en T3 no del todo, así que lo rehice con un 500.
- **Dudas:**
  - T4 lo podría ver otro como «exagerado» en vez de «refutado»: el spec no dice explícitamente «restaurar cambia el idioma».
  - T1: la contradicción en pantalla es real; la bajé por ser texto aprobado, no porque no confunda.
- **Sesgos:** como adversario busqué razones para tumbar. Por eso dejé en pie los dos que medí con números propios (T3 y T5).
