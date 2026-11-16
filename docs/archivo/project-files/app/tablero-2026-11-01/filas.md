# Filas del tablero · 1 nov 2026 · K011, K013, K016, K026, K019+K020, K022, P063, P064

Rama: `proto/v789-tablero` (sale de `origin/proto/v789` @ c9f895c0, app v7.89, caché `homecoming-v7.89` sin tocar). Tres commits, ninguno toca `app/index.html`.
Todo medido en Chromium 1243 a 390 px, reloj fijo. **No comprobado en iPhone.** Scripts de los casos: `/mnt/project-files/app/tablero-2026-11-01/scripts/` (k013.py, k016.py, p064.py; se corren con `CHROME=… python k016.py <ruta a app/index.html>`).

| Fila | Veredicto | Commit |
|---|---|---|
| K011 | Cerrada, ya estaba (y el spec al día) | 0be479da (29 oct); spec 8dabebd5 |
| K013 | Pregunta para Wilmer (2 preguntas) | — |
| K016 | Pregunta para Wilmer | — |
| K026 | Cerrada, ya estaba: la contestó Wilmer en 6t.1 F2 (spec al día) | spec 948bc4bb |
| K019 + K020 | Cerradas, ya estaban | 33d72574 (29 oct) |
| K022 | Cerrada, ya estaba | 377abc43 (v7.81) |
| P063 | Arreglada: los comentarios ya estaban; las etiquetas del caché habían vuelto a quedar viejas y fallaban | 88d3f94e |
| P064 | Diagnóstico (decide Wilmer) | — |

---

## K011 · ¿La prueba L mide Ajustes dentro de `#view`?
**Veredicto: cerrada, ya estaba.**
- La prueba L es el grupo L de `pruebas/v7661test.py` (spec 6p.9). Desde **0be479da** (29 oct) tiene la vista `('pantalla:ajustes', "closeSheet(true);wiz=null;setScr={y:0};render()", '#view')` (línea 289): mide las rayas de Ajustes dentro de `#view`.
- Corrí `SOLO=L python v7661test.py`: 16 de 16 `ok: true` (rayas, pago marcado, anillo y sin errores, a 390 y 440, de día y de noche; 49 vistas cada una), `FALLAS []`.
- **Puede fallar:** con una copia de la app que vuelve a poner la raya de fondo bajo «Más ›» (`.set-scr .doors:last-child>.door:last-child{border-bottom:1px solid var(--hair)!important}`), fallan las 4 `L-*-rayas`, y en las 4 la única vista mala es `pantalla:ajustes`.
- Lo que quedaba viejo: el spec 6p.9 b seguía diciendo «la prueba L no lo mide … (pendiente para el lunes)». Lo puse al día en **8dabebd5** (solo el spec).

## K013 · «Toca pagar el 20» sin mes, y adónde va la plata al terminar las deudas (R6 b)
**Veredicto: no está. Las dos cosas cambian textos o lo que se ve: preguntas para Wilmer.**
- Spec 6l R (línea 996): «Va en otra tanda: «Toca pagar el 20» sin mes, con el total en «Pagos de este mes». Adónde va la plata al terminar las deudas (R6 b).» Spec 6y.1 (línea 4024): «R6 b … sigue abierta, para otra tanda». No encontré la otra tanda.
- Hoy, en la app (v7.89), la tarjeta de Hoy usa `focus_body: "Toca pagar el {day}."` (sin mes), con el día de `dueThisMonth`. La hoja «Pagos de este mes» (`this_month`) no tiene total abajo.
- Medido con los datos de ejemplo:
  - **21 oct, Tarjeta BAC (vence el 5) sin pagar:** «TU PRÓXIMO PAGO · ₡140,000 · Tarjeta BAC · Toca pagar el 5.». El 5 ya pasó hace 16 días, y la frase parece hablar de un día que viene.
  - **2 nov, con los pagos de octubre sin anotar:** dice lo mismo, «Toca pagar el 5.», pero ahora es el 5 de noviembre. Los pagos de octubre que no se anotaron ya no salen (la lista es del mes del calendario, `monthPayments`).
  - **Sin deudas (todas en ₡0), 21 oct:** «Tu mes» ya no trae «Tus deudas», y «Lo que te queda» pasa de ₡41,292 a ₡561,292. Los ₡520,000 quedan libres y la app no dice nada de ellos. Hoy: «Todo lo de este mes está pagado · ₡0 en total. Nada más que hacer hasta tu día de pago, el 24.»

**Pregunta 1 (K013 a): ¿La tarjeta de Hoy dice el mes del pago?**
- **A (recomendada): con mes, y en pasado si el día ya pasó.** El 21 de octubre: «Tocaba pagar el 5 de octubre.» Para uno que viene: «Toca pagar el 20 de octubre.» Así nadie cree que todavía tiene tiempo. Son textos nuevos (ES y EN).
- B: solo se agrega el mes: «Toca pagar el 5 de octubre.» Un texto cambia.
- C: se queda como está: «Toca pagar el 5.»

**Pregunta 2 (K013 b): ¿«Pagos de este mes» trae el total abajo?**
- **A (recomendada): sí, una línea al final:** «En total: ₡520,000.» Es la suma de las filas, el mismo número de «Tus deudas» en «Tu mes». Texto nuevo.
- B: no, se queda sin total.

**Pregunta 3 (K013 c, la R6 b): cuando terminás de pagar todas tus deudas, ¿qué pasa con lo que les pagabas?**
- **A (recomendada): la app pregunta una vez, cuando pagás la última.** Por ejemplo: «¡Terminaste tus deudas! Les pagabas ₡520,000 al mes. ¿Los pasamos a tu ahorro de emergencia?», con dos botones: «Sí, al ahorro» (el ahorro al mes pasa de ₡60,000 a ₡580,000 y «Lo que te queda» se queda en ₡41,292) y «No, me los quedo» (como hoy: «Lo que te queda» sube a ₡561,292). Textos nuevos y un cambio en el ahorro al mes, solo si la persona dice que sí.
- B: no pregunta. «Tu mes» lleva una línea: «Ya no tenés deudas: te quedan ₡520,000 más cada mes. Te sugiero apartar una parte.» Texto nuevo, sin cambio en la cuenta.
- C: se queda como está (los ₡520,000 suben «Lo que te queda» sin decir nada).

Nota: que el pago de octubre sin anotar desaparezca el 1 de noviembre es una regla de la cuenta (`monthPayments` cuenta por mes del calendario). No la pongo como pregunta aquí; si Wilmer elige A en la pregunta 1, conviene verla en la misma tanda.

## K016 · El aviso `plan_under` cuando el pago es igual a los intereses
**Veredicto: no está. Cambia un texto: pregunta para Wilmer. No toqué `simulate`.**
- Spec U2 (línea 1564): «No cambia el aviso de Deudas (`plan_under`) … "Pago exactamente igual a intereses" … sigue abierto». Spec 6e5 D (línea 200) proponía «…son iguales a tu pago: así la deuda no baja».
- En el código, Deudas › Tu plan: `under = hay deudas con saldo && S.budget <= monthCost()`. Con `<=`, el caso igual cae en el mismo aviso que el caso menor.
- Medido en la app (21 oct, en Deudas y en Hoy; script `k016.py`):

| Caso | `monthCost()` | Pago | `simulate` | Deudas dice | Hoy dice |
|---|---|---|---|---|---|
| Tarjeta ₡1,000,000 al 24 %, mínimo ₡20,000 | ₡20,000 | ₡20,000 | ok false, meses ∞ | «Con ₡20,000 al mes, los intereses (unos ₡20,000) son más que tu pago: así la deuda crece. …» | «Tu pago no cubre los intereses · Así la deuda crece. Mirá tu plan.» |
| La misma, pago ₡19,999 | ₡20,000 | ₡19,999 | ok false, ∞ | el mismo aviso (cierto) | el mismo (cierto) |
| La misma, pago ₡20,001 | ₡20,000 | ₡20,001 | ok true, 501 meses | sin aviso | sin aviso |
| Préstamo ₡1,000,000 al 24 % con póliza ₡5,000, pago ₡25,000 | ₡25,000 | ₡25,000 | ok false, ∞ | «…los intereses y las pólizas (unos ₡25,000) son más que tu pago: así la deuda crece. …» | igual que arriba |

- Con el pago igual, la deuda se queda en ₡1,000,000: no crece ni baja. Lo que dice la app («son más que tu pago», «así la deuda crece») no es cierto en ese caso. Sale en Deudas (`plan_under`, `plan_under_ins`) y en Hoy (`st_under_t`, `st_under_b`). Sin errores de consola.
- Lo vi de paso, fuera de K016: con ₡20,001 el plan termina en 501 meses (unos 42 años) y no sale ningún aviso.

**Pregunta (K016): con tu pago justo igual a los intereses, ¿qué dice la app?**
- **A (recomendada): una frase propia para ese caso.** Deudas: «Con ₡20,000 al mes, los intereses (unos ₡20,000) se comen todo tu pago: así la deuda no baja. Subir el pago o hablar con el banco cambia eso.» Hoy: «Tu pago solo cubre los intereses · Así la deuda no baja. Mirá tu plan.» Son textos nuevos (ES y EN). Cuando el pago es menor, se queda «así la deuda crece».
- B: una sola frase para los dos casos (igual y menor): «…se comen todo tu pago: así la deuda no baja.» Es cierta en los dos, pero el que paga menos ya no lee que la deuda crece.
- C: se queda como está.

Para construir A hay que decidir qué es «igual». Mi propuesta: los dos montos redondeados al colón (o al céntimo en otras monedas) dan lo mismo. Ejemplo: con intereses de ₡20,000.40 y pago ₡20,000, la deuda sube ₡0.40 al mes y la frase «no baja» sigue siendo cierta.

## K026 · ¿«Tu mes» (6t) ya resolvió «el ✓ por período» (spec 8, v7.34)?
**Veredicto: cerrada, ya estaba. Wilmer la contestó el 28 oct (6t.1, F2 «Mes»).**
- La pregunta de la v7.34 (c3cabc07, 6e9 D): «el ✓ de deudas usa el mes del calendario … y el del ahorro, el período de pago … ¿Se deja o se pasa todo al período de pago?».
- En la revisión 1 de 6t (`/mnt/project-files/revision/v770-revision-6t-2026-10-28.md`, F2) la pregunta fue «Tus deudas a medias: Mes (recomendada) o como está (desde el último día de pago)». Wilmer: «2. Mes …» (chat del proyecto, 28 oct 06:47:31Z). Spec 6t.1: `P` = lo pagado en el mes del calendario, la misma ventana de «Pagos de este mes» y `debtsDone`. Desde 6y.1, «Tus deudas» es la suma de «Pagos de este mes».
- En el código (v7.89): `debtsDone` sale de `monthPayments()` (mes del calendario) y `fundDone` cuenta lo apartado desde `paydays().last` (período de pago). Es lo que se decidió.
- Lo que no se le preguntó a Wilmer en 6t es si el ahorro también pasa al mes del calendario. Como en F2 eligió «Mes» para las deudas, ya no se pasa todo al período de pago, y la pregunta de la v7.34 queda contestada. Si quiere el ahorro también por mes, eso sería una pregunta nueva, no esta.
- Lo único viejo era la línea del spec 8. La puse al día en **948bc4bb**.

## K019 + K020 · Spec de N-T8 y `CLAUDE.md` con los 26 stickers
**Veredicto: cerradas, ya estaban (33d72574, 29 oct).**
- Spec T8, línea 1210: «E14 … **Construido** con lo recomendado (1e0d556a, 6 oct); esta línea decía «espera decisión» y quedó vieja (K019, 29 oct).» No queda «Espera decisión» en T8.
- `CLAUDE.md` (en esta rama), «Pendientes»: «Stickers: los 26 ya están en la app (spec 6i): 01–08 de Astra; 09–26 … Weave …». Conté 26 en `app/stk/` (stk-01 a stk-26.webp), 26 en `arte/stickers/` (más su LEEME) y 26 claves `stk_*` en el mapa `WEBP` de `app/index.html` (contadas con Python, sin imprimir la línea).
- Ojo: el `CLAUDE.md` del checkout principal (`/home/user/Homecoming`, otra rama) todavía trae el texto viejo («Wilmer los genera con Astra»). Se arregla cuando esa rama traiga 33d72574. Además, la sección «Estado (2026-10-01, v7.51)» de `CLAUDE.md` todavía dice «8 de Astra integrados … el resto de código hasta que lleguen». Es una foto con fecha y no la toqué.

## K022 · La clave `window` del mapa de imágenes
**Veredicto: cerrada, ya estaba (377abc43, v7.81, spec 6v 81-Q5).**
- El mapa `WEBP` (línea 792 de `app/index.html`) tiene 65 claves de primer nivel (las leí con Python, sin base64), y `window` no es una de ellas: `"window"` sale 0 veces en esa línea.
- Fuera de esa línea no hay `window:`, `'window'`, `"window"` ni `['window']`. Nada pide `art('window')`.
- k20 y k21 se pusieron al día sin la imagen en ded361a2.

## P063 · Restos viejos: comentarios de index.html y etiquetas de caché en v760b, v760test y q24
**Veredicto: arreglada (88d3f94e). La parte de index.html ya estaba.**
- Comentarios de `app/index.html:537–538`: salieron en 02c65b7a (v7.83.1). En la v7.89 no aparecen «las dos cajitas del ahorro» ni «Cómo va tu ahorro».
- Etiquetas de caché: 88ddfb73 las había puesto al día en la v7.83.1, y después llegaron a `homecoming-v7.85`. Pero la app ya va en `homecoming-v7.89`, así que **las tres fallaban**:
  - `MOTORES=chromium SOLO=t3-01 python v760b.py`: FALLA, «obtuve ['homecoming-v7.89'], esperaba ['homecoming-v7.85']»;
  - `SOLO=s-01 python v760test.py`: FALLA, lo mismo;
  - `python v764/q24.py`: `ok_cache_de_esta_version: false`, `_resultado: FALLA`.
- Las puse en `homecoming-v7.89`, con la historia en la descripción (v7.89 spec 6ac; v7.88 6ag; v7.87 6ad; v7.86 6af). Después del cambio pasan las tres (`PASA`, `PASA`, `ok_cache_de_esta_version: true`).
- Esto va a volver a pasar con cada versión: son pruebas que comparan con un número escrito a mano.

## P064 · Atrás después de la fila del ahorro de «Tu mes» lleva a Hoy, no a Tu plata
**Veredicto: diagnóstico. No lo arreglé: cambia cómo funciona Atrás, así que decide Wilmer.**

**Reproducido** (script `p064.py`, 390 px, datos de ejemplo):

| Camino | Después de tocar | Después de atrás |
|---|---|---|
| Hoy → pestaña Tu plata → fila «Ahorro de emergencia · Apartado ✓ · −₡60,000 ›» de «Tu mes» | Progreso, bajado a la tarjeta del ahorro (y = 829); `history.state.h` = 1, `history.length` = 3 | **Hoy** (y = 0), h = 0 |
| Control: Hoy → Tu plata → pestaña Progreso | Progreso, h = 1 | Hoy |
| Control: Hoy → cajita del ahorro de Hoy | Progreso, h = 1 | Hoy (está bien: venías de Hoy) |

Sin errores de consola.

**La causa:**
1. `navLevels()` (`app/index.html:2865`): `let n=tab!=='today'?1:0;`. Cualquier pestaña que no sea Hoy cuenta como un solo nivel. Pasar de Tu plata a Progreso deja el nivel en 1, así que `navSync()` (línea 2886–2888) no agrega una entrada al historial: ya hay una con h = 1.
2. El `case 'tab'` del clic (línea 3903) hace `tab=b.dataset.tab;render();` y baja a `data-scroll`. No guarda de dónde venías.
3. Al ir atrás, el `popstate` (línea 2893) llega con h = 0 y llama a `navBackOne()` (línea 2889–2892), que termina en `if(tab!=='today'){tab='today';render();}`. Vuelve a Hoy, arriba.

No es un error del código. Es la regla del spec (línea 233, «Atrás deslizando»): «desde Deudas, Ahorro o Progreso, vuelven a Hoy (no a la pestaña anterior)». Desde la v7.83 (6z.1) la fila del ahorro de «Tu mes» cruza de pestaña, y por eso la regla ahora se nota.

**Arreglos posibles:**
1. **Solo los saltos de una fila a otra pestaña (recomendado).** Cuando una fila con `data-tab` lleva de una pestaña que no es Hoy a otra pestaña (la del ahorro en «Tu mes»; también sirve para otros saltos iguales), la app guarda `{tab, y}` de donde venías y cuenta un nivel más en `navLevels()`. `navBackOne()` vuelve a esa pestaña y a esa altura antes de la regla de Hoy. Tocar una pestaña de abajo borra ese recuerdo, así que las pestañas siguen como hoy.
   - Costo: unas 10 líneas en `navLevels`, `navBackOne`, el `case 'tab'` y donde se cierran las cosas («Borrar todo», restaurar). Una excepción en el spec (línea 233). Una prueba nueva, que falla con la v7.89. Correr otra vez v727test, v729test, journey y v751 (atrás e historial).
   - Riesgo: bajo. Toca el historial, así que va a un enlace de prueba aparte. No comprobado con el gesto del iPhone.
2. **Todas las pestañas como pasos del historial** (atrás vuelve a la pestaña anterior, siempre). `navLevels` tendría que llevar una pila de pestañas en vez de «1 si no es Hoy».
   - Costo: cambia la regla para toda la app. El historial crece con cada toque de pestaña, y atrás desde Hoy puede llevar a otra pestaña en vez de salir. Más pruebas que poner al día.
   - Riesgo: medio. Iría con el paquete de navegación (P045).

(Y la opción de no hacer nada: queda la regla de hoy, con la fila de «Tu mes» como única excepción visible.)

---

## Pruebas que corrí (leídas una por una)
- `SOLO=L python v7661test.py`: 16/16 ok, `FALLAS []`. Con el mutante de la raya bajo «Más ›»: fallan las 4 `L-*-rayas`, solo por `pantalla:ajustes`.
- `MOTORES=chromium SOLO=t3-01 python v760b.py`: FALLA antes (v7.85 contra v7.89) y PASA después.
- `MOTORES=chromium SOLO=s-01 python v760test.py`: FALLA antes y PASA después.
- `python v764/q24.py`: `ok_cache_de_esta_version` false antes y true después; `_resultado: PASA`.
- `python pruebas/v789/emoji.py`: 11 casos, todas las llaves `ok_` en true, rc 0.
- `python invariantes.py`: i1–i8 true, i18n 1093 = 1093, deshacer, confirmación y recorrido bien, `errors: []`, rc 0.
- No toqué `index.html`. Estas dos las corrí para ver que la rama sigue como estaba, no por un cambio mío.
- Mis scripts de casos (k013, k016, p064): sin errores de consola en ningún caso.

## Cómo llegué aquí
- **Supuse** que la «prueba L» es el grupo L de v7661test. Me apoyan el spec 6p.9 («Prueba: v7661test.py, grupo L») y el commit 0be479da, que nombra K011.
- **Pesé más** lo que pude medir en la app de verdad (los textos de K013 y K016, el atrás de P064) que lo que dicen los commits. Vi fallar la prueba L con un mutante, y las tres de caché con la v7.89 antes del arreglo.
- **K026** es un juicio mío: leo F2 «Mes» como respuesta a la pregunta de la v7.34. Si Wilmer quería pasar también el ahorro al mes del calendario, eso sería una pregunta nueva.
- **Dudas:** en K013 y K016 los ejemplos de texto son míos. El inglés se escribe después de que él elija. En la pregunta 3 de K013, la opción A cambia el ahorro al mes; si la elige, esa parte pasa por Revisión (es una regla de la cuenta).
- **No comprobé:** nada en iPhone (ni el gesto atrás de P064, ni la letra SF Pro). No corrí la suite completa ni con la letra angosta. No pasé este informe por `revisor-entrega`, porque la tarea pedía no lanzar subagentes, así que no tiene la revisión independiente de la regla 12.
- **Skills:** revisé la lista; ninguno aplica a verificar filas de este repo, así que no cargué ninguno.
