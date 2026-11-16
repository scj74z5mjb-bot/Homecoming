# Progreso y «¿Ya pagaste?» (P005, P006)

Análisis del 9 nov 2026. Solo lectura: no se construyó nada. Base del código y del spec: v7.112 (rama proto/v7112).

## Resumen

- **P005:** de las 4 preguntas de la tanda de Progreso, tres están contestadas y construidas. Queda una sin la palabra de Wil: «Este mes bajaste {n} h». Recomiendo que no vaya.
- **P006:** «¿Ya pagaste?» no tiene código. Es trabajo grande y toca la matemática. Recomiendo después de la beta. Eso cambia algo que Wil aprobó: se le pregunta.
- Ninguna de las dos bloquea la beta. Las dos necesitan una respuesta corta de Wil.

## P005 · Tanda de Progreso (4 preguntas)

### Hechos

1. La tanda tiene 4 preguntas: orden en que se van las deudas; fecha o pagos que faltan; «Este mes bajaste {n} h» debajo del tarrito; cuándo se construye.
   Fuente: `git show 33836d62:docs/investigacion/2026-10-29/progreso/tanda.md` (rama claude/dreamy-faraday-wt46rh).
2. Wil, 30 oct 04:10:27Z: «A3b con cuenta regresiva y ya respondí el resto revisa bien». La pregunta de cuándo quedó en «Todo antes de la beta» (04:10:12Z).
   Fuente: PENDIENTES.md, fila P052 (línea 61).
3. La 1 y la 2 están construidas desde la v7.82: «Tu lista», con el mes de `debtEndDate`, la misma cuenta de «Terminás». «No hay cuenta nueva.» Textos aprobados el 30 oct 04:30:04Z.
   Fuente: spec v7.112, sección 6w (líneas 3916–3994).
4. La 3 tiene dos notas que chocan, y ninguna cita a Wil:
   - Diseño: «ya aprobado (3A)», según la base de datos de la página «Progreso: 4 preguntas», 01:08Z. Fuente: `origin/claude/investigacion-finerd:docs/investigacion/2026-10-30/progreso-explorar/INFORME.md`, línea 5 y §3.3.
   - Spec: «"Este mes bajaste 22 h" es solo ilustración, no entra». Fuente: spec v7.112, línea 3924.
5. En el código de la v7.112 no existe «bajaste»: 0 resultados.
   Fuente: `grep -i -c 'bajaste\|recordame\|yapag\|askPaid' v7112/app/index.html` da 0.
6. El lugar de la frase ya no existe. Wil eligió Progreso «Y2» el 6 nov 17:36:26Z: «El tarrito: ya no está fijo.»
   Fuente: spec v7.112, sección 6cb (líneas 5614–5660; línea 5628).

### Decisión

Cerrar las preguntas 1, 2 y 4 como hechas. Llevarle a Wil una sola pregunta, la 3.

Razón: es una cifra nueva y un texto nuevo, y su lugar desapareció con Y2, que Wil eligió después.

### Pregunta para Wil

**¿Va «Este mes bajaste {n} h» en Progreso?**

- **No va: Progreso queda como Y2** (recomendada). No se toca nada. La fila se cierra.
- **Va antes de la beta**, debajo de las horas. Regla de cálculo nueva, texto en español e inglés, prueba de la cifra y revisión de la matemática. Tamaño M.
- **Va después de la beta.** Queda anotada con la regla por definir.

Por qué recomiendo «no va»: poco texto, simpleza, y cada cifra nueva exige una prueba de la garantía en la semana del cierre.

### Si Wil dice que va

- Falta definir la regla: horas que bajaron en el mes calendario, con cuál salario, y qué pasa si se agregó una deuda.
- Falta el texto en inglés y el lugar exacto (ya no hay tarrito fijo).
- Prueba que puede fallar: con reloj fijo, la cifra tiene que ser igual a la resta de las horas de Progreso entre el día 1 y hoy; y con un mes sin pagos la frase no sale (nunca «0 h»).

### Si dice que no va

- Trabajo: nada. Prueba que puede fallar: el diccionario no tiene ninguna frase con «bajaste» ni «went down» en Progreso.

### No comprobado

- No comprobado: la base de datos de la página «Progreso: 4 preguntas». No la encontré ni la leí. El «3A» sale de una nota de Diseño, no de palabras de Wil.
- No comprobado: si Wil vio la frase en una foto y la dio por buena de palabra en otro hilo.

## P006 · «¿Ya pagaste?» con recordatorio a los 3 días

### Hechos

1. No hay código. En la v7.112 no existe la tarjeta, ni «Recordame», ni el aviso de los 3 días. Lo único parecido es otra cosa: `hero_pay_done` («Este mes ya pagaste…») y `rem_btn` (calendario).
   Fuente: el mismo grep del hecho 5 de P005; `v7112/app/index.html` líneas 1252 y 1472.
2. Tablero revisó 119 ramas el 7 nov 07:55Z: sin código; solo existe un borrador.
   Fuente: PENDIENTES.md, fila P006 (línea 41).
3. Wil dijo que entra en la beta: «Sí, entra (Recomendado)», 12 oct. El 13 oct eligió la tarjeta que pregunta el día que te pagan.
   Fuente: DECISIONES.md, líneas 48 y 51.
4. Wil, 27 oct 09:03Z: «4 A y que le vuelva a recordar en 3 días por última vez».
   Fuente: `origin/claude/dreamy-faraday-wt46rh:docs/avisos.md`, línea 110 (A102); PENDIENTES.md fila P006.
5. El borrador dice «No se ha construido nada». Base: v7.66, 46 versiones atrás. Sus partes 6.3 y 6.4 no están revisadas. Lista 19 choques con el código y el spec.
   Fuente: `git show fdb286f0:docs/investigacion/2026-10-20/v767/spec-v767-borrador.md` (937 líneas).
6. Trae matemática nueva: el plan del mes siguiente antes del día 1, y a cuál mes cuenta un pago adelantado. Esto cambia «La base del mes», regla aprobada el 14 oct.
   Fuente: el mismo borrador, §6, choque 3.
7. Pide un campo nuevo en la bienvenida, «Día de pago». Hoy la app guarda el 30 para todos.
   Fuente: `v7112/app/index.html` línea 2171 (`payday:30` en `onbFinish`); spec v7.112 línea 3196.
8. Textos nuevos sin aprobar, en español e inglés: la tarjeta, «Recordame», «Te pregunto de nuevo en 3 días.», «Todavía no», «Pagos de {mes}», «Primero anotá {month}.», el campo y el error del día de pago, «¿Te pagan el 30?».
   Fuente: el mismo borrador, versión 6.4 y tanda de textos.
9. El spec vigente no tiene sección de «Recordame». La v7.67 figura como congelada.
   Fuente: spec v7.112, líneas 2190–2192 y 2798–2799.
10. App ya le planteó la pregunta a Wil el 8 nov. No encontré respuesta.
    Fuente: `/mnt/project-files/app/preguntas-domingo/p006-ya-pagaste.md`; sin fila en PENDIENTES.md ni DECISIONES.md.

### Tamaño real: L

- Cuenta nueva del mes siguiente, con modelo independiente en la prueba.
- Cambio a una regla aprobada («La base del mes»).
- Hoja nueva «Pagos de {mes}» y candado «Primero anotá {month}.».
- Campo nuevo en la bienvenida.
- Unos 10 textos nuevos en dos idiomas.
- Spec al día sobre la v7.112 antes del código, revisión de la matemática, pruebas y iPhone.

### Cifras que toca (garantía)

Las filas por deuda del mes siguiente, «Terminás», «Intereses incluidos» de «Ya pagué», «Pagos de este mes», la base del mes, «Tus pagos de este mes», y «Por día» hasta el día de pago.

### Decisión

Recomiendo dejarlo para después de la beta. Es pregunta para Wil: él dijo que entraba.
Razón: es L, cambia una regla aprobada y siete cifras en la semana del cierre; la beta funciona sin la tarjeta.

### Pregunta para Wil

**«¿Ya pagaste?» con el recordatorio a los 3 días: ¿antes o después de la beta?**

- **Después de la beta** (recomendada). La beta sale esta semana sin la tarjeta. El día de pago ya sale en Hoy y los recordatorios van al calendario.
- **Antes de la beta, entera.** Trabajo grande: spec nuevo, tanda de textos, cambio a «La base del mes», pruebas y iPhone. La beta se atrasa.
- **Versión chica antes de la beta.** Solo la tarjeta el día de pago, sobre los pagos de este mes, con «Sí» y «Recordame». Sin cuenta nueva. Tamaño M. Cambia lo que elegiste el 20 oct («el mes que empieza»).

### Prueba que puede fallar (si se construye)

Con reloj fijo: «Recordame» el 30 oct; no sale el 31 oct ni el 1 nov; sale el 2 nov. Ahí «Todavía no»: no vuelve hasta el próximo día de pago. Con todo anotado, no sale. Y las filas de la tarjeta tienen que ser iguales a «Pagos de este mes» del día 1, contra un modelo aparte.

### No comprobado

- No comprobado: que Wil no haya contestado la pregunta del 8 nov en un hilo que no está en PENDIENTES.md ni DECISIONES.md.
- No comprobado: el tamaño de la versión chica. Es una estimación; no hay diseño ni spec de esa versión. Nada de esto existe para verlo en iPhone.
- El paréntesis «sale de la beta si no da el tiempo» (avisos.md línea 88) es nota de un hilo, no palabra de Wil.
