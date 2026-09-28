# Homecoming v7 — especificación (fuente de verdad)

Versión 0.2 · 2026-09-26 (0.1 era del 2026-09-24) · Este documento manda sobre el código. Si el código y el spec no coinciden, el bug está en el código.

## 1. Qué es v7

Consolidación de v6.15. Cero features nuevas. Tres preguntas, una pantalla por pregunta:

| Pantalla | Pregunta que contesta | Lo único que muestra |
|---|---|---|
| Hoy | ¿Qué hago este mes? | Una frase con tres datos: qué pagar, cuánto queda libre, horas en casa. Lista de pagos del mes. |
| Deudas | ¿Cómo salgo de esto? | Total en colones y horas. El plan en dos frases. Orden de ataque. Lista de deudas. `Cambiar mi pago` · `¿Y si…?` |
| Ahorro | ¿Cómo ahorro sin descuidar la deuda? | Fondo de emergencia en meses. Gastos anuales con apartado mensual. Aguinaldo repartido. |
| Progreso | ¿Cuánto llevo? | Horas en casa (lámpara). Barra de capital pagado. Logros. Historial. |

Ajustes (tuerca): idioma, tema, tus números, respaldo. Nada más.

Fuera de v7 (parqueado, no borrado): tour de 9 pasos (se reemplaza por 3 pasos a pedido, una vez que las pantallas estén cerradas), calendario como tab, "Dinero" como tab, escenarios como tab, Cash Flow Index como opción visible, "saldo vinculado", "cómo pagaste", copos/snowflakes como concepto separado (un pago extra es un pago), reflexión semanal, notas, muestras de plan.

## 2. Un solo modelo de datos

```
S = {
  lang: 'es'|'en', theme: 'auto'|'light'|'dark',
  salary, hours, essentials, payday, budget, method: 'snowball'|'avalanche',
  debts: [{id, name, balance, apr, min, due, ins}],
  fund: {balance, monthly},
  yearly: [{id, name, amount, month}],
  aguinaldo,
  payments: [{id, debt, date, total, interest, ins}]
}
```

Reglas:
- Todo lo demás se deriva. Nunca se guarda un total, un pago mensual ni horas. Se calculan.
- No existe "modo saldo total" separado. Si el usuario no quiere detallar, se crea una sola deuda llamada "Todas mis deudas". Misma estructura, misma lista.
- El DOM nunca es fuente de verdad. Un input escribe en S y S vuelve a renderizar. (v6 leía `$('payS').value` y `$('bIncome').value` al guardar: por eso había dos pagos mensuales distintos.)
- Una deuda con saldo 0 y nombre por defecto no se crea. El formulario no guarda hasta que hay nombre y saldo. (v6: "Enfocate en New debt · ₡303,000" con la deuda en ₡0.)
- Capital pagado = total − intereses − pólizas. Solo el capital baja el saldo y trae horas.

## 3. Motor (reglas de cálculo)

- Interés mensual = saldo × tasa anual / 1200. Presupuesto total fijo. Primero mínimos (menos pólizas), el resto a UNA deuda según el orden. Cuando una queda en cero, su mínimo se suma al resto (rollover).
- Snowball = menor saldo primero. Avalancha = mayor tasa primero. Cash Flow Index se elimina de la interfaz.
- Si el presupuesto no cubre los mínimos: el plan no se simula; Deudas muestra la frase de faltante en rojo.
- "Pierdo el trabajo": ingreso = 0. Se responde meses de cobertura = fondo / (esenciales + mínimos). No se calcula fecha de fin ni "pago ajustado".
- "Gasto sorpresa": primero sale del fondo; lo que no cubre el fondo se resta del primer mes del plan.
- "Me sube el salario": la mitad del aumento va al plan; se reporta meses antes.
- Fecha de libertad: NO se muestra (decisión con la primera tester). Se muestra el horizonte cercano: "X queda en cero en unos N meses".
- Dinero libre del mes = salario − esenciales − presupuesto de deudas − ahorro mensual − apartado anual mensual.

## 4. Idioma

- Diccionario por clave (`t('hero_pay')`), NO por frase en inglés. v6 traducía el DOM ya renderizado buscando la frase inglesa exacta; cualquier frase compuesta en código (`(buf/needs).toFixed(1)+' months'`) quedaba en inglés. Por eso "1.4 months", "Cover minimums first…", "173 hours".
- Ninguna frase se compone concatenando. Se usan plantillas con `{variables}`.
- Al arrancar, `i18nCheck()` compara claves ES y EN. Si falta una, es error de consola y el ajuste muestra ✗. Antes de entregar: ✓ obligatorio.
- Español costarricense, voseo, sin jerga: "lo básico", "te pagan", "la más pequeña", "la más cara". Prohibido: "reserva", "día de pago", "índice", "saldo vinculado".
- Formato de dinero: ₡ + separador de miles con coma (₡520,000), igual que v6 y que los bancos ticos.

## 5. Invariantes que se prueban antes de cada entrega

1. Sumar los pagos del mes en Hoy = presupuesto (S.budget), siempre.
2. Cambiar el orden de ataque nunca cambia el presupuesto ni los mínimos.
3. Más presupuesto nunca termina más tarde. Un pago extra nunca aumenta intereses totales.
4. Quitar una deuda pagada nunca alarga el plan.
5. "Pierdo el trabajo" nunca muestra un pago mensual ni una fecha.
6. Con la app en español, ningún nodo de texto contiene "month", "hours", "less", "plan" en inglés (test automático sobre el DOM renderizado).
7. Cada pantalla se renderiza sin errores de consola en ES/EN × claro/oscuro (Playwright, 390×844).
8. Un pago con intereses + pólizas > total no se puede guardar.

## 6. Sistema visual

Regla: el lenguaje visual de v6.15 se conserva tal cual. v7 cambia el esqueleto, no la piel. (Decisión de Wilmer, 2026-09-25: el diseño v6 fue compartido, gustó, y atrae al público que se busca. No se rediseña.)

Se toman de v6.15 sin modificar: los tokens de color claro y oscuro (`--ink`, `--card`, `--hair`, `--cta` índigo, `--apricot`, `--green`), la tipografía (`Georgia, 'Iowan Old Style'` para titulares con tracking cerrado; sans del sistema para todo lo demás; los números grandes en sans a 700), las tarjetas con borde hairline y radio 20 sin sombra, los eyebrows en mayúsculas pequeñas, la tarjeta de foco en `--accent-soft` con borde índigo, los chips de 10 px, los botones de 13 px, las filas numeradas 01/02/03 de "Tus próximos pasos", la ilustración flotada arriba a la derecha de cada tarjeta (88×66) con versión día/noche, el héroe de logros con la lámpara.

Lo único nuevo en lo visual es el brillo de la lámpara proporcional al siguiente logro. Cualquier otro cambio visual se propone en este documento y se aprueba antes de tocar CSS.

## 6b. Interacciones aprobadas (2026-09-25)

- **Ya pagué**: al confirmar, la tarjeta azul "Lo que sigue" sale (escala 0.96 + fade, 280 ms) y todo lo de abajo sube a su lugar (View Transitions API, `document.startViewTransition`; sin la API o con "reducir movimiento", el cambio es instantáneo). Un consejo aparece al final de Hoy solo en esa sesión y solo después de un pago. Nunca en otro momento. Los consejos rotan por día, uno por vez, texto en ambos idiomas.
- **Tarrito** en Progreso: se llena con las horas hacia el siguiente logro (un tarrito por logro). Al llenarse: las monedas saltan (22 monedas, 950 ms, albaricoque e índigo), aviso "¡Se llenó!", y el tarrito vuelve a vacío para el siguiente. Con "reducir movimiento" no hay salto: el tarrito aparece lleno y luego vacío. La lámpara pasa a ilustrar la tarjeta "Cuánto del camino llevás".
- **Nativo primero**: teclados (`inputmode`), selector de fecha, select, scroll, safe areas y `prefers-color-scheme` son del sistema. Excepción única: confirmaciones destructivas usan la hoja propia (Cancelar / Quitar), porque `confirm()` no se traduce, no se puede estilizar y bloquea la app.
- Todo elemento tocable mide al menos 44×44 px (por encima del mínimo WCAG 2.2 de 24×24).

## 6c. Ilustración integrada (actualizado 2026-09-26, reemplaza la versión del 2026-09-25)

- **Arte de tarjetas: imagen generada, no código.** Las tarjetas vectoriales de la ronda 7 quedan retiradas: no llegaron al acabado de v6. Las ilustraciones las genera un modelo de imagen (ChatGPT) en el lenguaje de la ventana y la silla de v6; el código solo integra, convierte a noche y verifica.
- **Set aprobado (20 piezas), cerrado el 2026-09-26.** Nueve de v6 sin cambios: window, chair, clock, envelope, mug, plant, receipt, scale, cards. Once nuevas: door, calendar, sunrise, umbrella, wallet, wings (avión de billete saliendo de dos libros), piggy (chanchito sobre cómoda índigo), hourglass (reloj de arena en repisa con vela), key (portallaves con llave y bolsa índigo con el logo), lamp (lámpara colgante sobre puf índigo con sudadera), house (casa tica: techo de zinc, corredor con mosaico, rejas, ventana encendida, mecedora).
- **Fuente de los archivos:** `homecoming-aprobadas.zip` (día y noche, resolución completa). Es la única fuente válida. La carpeta `2-arte-listo-para-integrar/` del traspaso del 2026-09-26 es anterior a los redibujos: no se usa.
- **Arreglos hechos en código (aprobados):** techo, puerta y arbusto de la casa al índigo #304DB5 y mecedora a la paleta; cubierta del libro (wings) y cómoda (piggy) al índigo plano; borde derecho de la mesa de la billetera trazado; logo 01 real (SVG de la app) en la bolsa de key, crema con puerta albaricoque.
- **Noche:** conversión automática v2 (máscaras suaves) para door, calendar, umbrella, wallet, wings, piggy, hourglass. Hechas a mano: lamp (el foco sigue encendido), house (arte de día sin convertir; la conversión la ensuciaba), key (logo vuelve a ponerse encima), sunrise (sol, rayos y reflejo en crema: se lee como luna).
- **Tamaño real en pantalla:** 88×66 en tarjetas y grupos de logros (72×54 en teléfonos angostos); héroe hasta 240 px. Toda revisión de arte se hace a ese tamaño. Archivos de la app a 800×600 webp (suficiente para 240 px a 3×).
- **Regla de repetición:** ninguna escena nueva repite ventana con cortina, mesa redonda color durazno, maceta, sillón, libros, repisa, vela, puerta, taza, llave o bolsa de otra pieza. Cada tarjeta necesita una masa índigo.
- Compañero: el tarrito con anteojos (OG), sin cambios. Monedas v2 y stickers con letra a mano, sin cambios.
- Pendiente: decidir si el arte va dentro de `index.html` (como hoy en v7) o en una carpeta `img/` (como v6.24). Con 20 pares de imágenes el archivo único pasaría de ~530 KB a unos 2 MB; se decide al integrar, midiendo el tiempo de primera apertura.

## 6e. Bienvenida y onboarding (aprobado por Wilmer, 2026-09-26)

- Primera apertura (nada guardado en el teléfono): bienvenida con la casa tica como imagen principal. Textos aprobados de v6: «Tu compañero financiero», «Tu ritmo. Tu plan.», «Entendé tu deuda…», «Un plan puede cambiar. Tu valor no.», «No necesitás cuenta. Tus datos financieros se quedan con vos.» Botones: Empezar · Ver con datos de ejemplo. Selector de idioma. Sin barra de pestañas ni Ajustes mientras dura.
- Tres preguntas, una por pantalla, teclado numérico, Enter avanza, Atrás conserva lo escrito: 1) ¿Cuánto debés en total? 2) ¿Cuánto pagás al mes, en total, a tus deudas? 3) ¿Cuánto te llega al mes? (salario neto). Monto mayor que cero en las tres.
- Revelación: la puerta abierta, las horas en grande (deuda ÷ (salario ÷ 173)), «Tu saldo es información…», y una nota honesta de lo que se asumió. Botón Entrar → Hoy.
- Se crea una sola deuda «Todas mis deudas» (regla de la sección 2) con saldo = lo que debés, mínimo = lo que pagás, presupuesto = lo que pagás, tasa 20 % anual (el mismo valor por defecto de v6), vence el 15, te pagan el 30, gastos básicos 0. Todo se afina después en Deudas y Ajustes; la nota de la revelación lo dice.
- «Ver con datos de ejemplo» carga el ejemplo de siempre. «Borrar todo» en Ajustes vuelve a la bienvenida (antes cargaba el ejemplo).
- Plural: «1 meses», «1 horas», «1 months», «1 hours» se corrigen en `t()` para cualquier plantilla.

## 6e2. Tu nombre (v7.20, aprobado por Wilmer, 2026-09-27; textos cambiados en v7.21)

- Después de la bienvenida y antes de las tres preguntas de plata, una pantalla: «¿Cómo te gustaría que te llame?», con la línea «Tu nombre o un apodo, para saludarte. Es opcional.» y el campo «Nombre o apodo» (v7.22, decisión de Wilmer: la pregunta invita a usar un apodo y habla en singular, más cercana; reemplaza «¿Cómo querés que te llamemos?» de v7.21). En inglés: «What would you like me to call you?» Un solo campo de texto (teclado normal, sugerencia de nombre del sistema, máximo 30 caracteres). Enter avanza. Botones «Siguiente» y «Saltar». No lleva «Paso X de 3»: las tres preguntas de plata siguen contándose 1, 2 y 3. Atrás conserva lo escrito; cambiar el tema también.
- Es opcional de verdad: vacío o «Saltar» sigue igual y la app no saluda con nombre.
- Se guarda en `S.name` (sin espacios de más). Vive solo en el teléfono y sale en el respaldo, como todo lo demás.
- Se usa en dos lugares y nada más: arriba de Hoy «Hola, {name}. Hoy es {date}.» (sin nombre: «Hola. Hoy es {date}.») y en la revelación de horas «{name}, tu saldo es información…» (sin nombre, el texto de siempre).
- Se cambia en Ajustes, en «Tus números», campo «Cómo te llamo» (en inglés «What I call you»).
- Los datos de ejemplo no traen nombre. «Borrar todo» lo borra.
- El nombre es texto libre: se escapa antes de ponerlo en pantalla.
- **Todo texto que escribe el usuario se escapa antes de ponerlo en pantalla como HTML (v7.21):** nombres de deudas y de gastos anuales, en listas, frases del plan, avisos, «¿Y si…?», Armá tu plan y campos de formulario. No se escapa donde el texto va como texto plano (avisos cortos, confirmación de «Quitar»), ni en el CSV ni en el archivo de calendario, porque ahí se vería «&amp;».
- Pasos del onboarding en el código: 0 bienvenida, 1 nombre, 2–4 preguntas de plata, 5 revelación.

## 6e3. Ajustes de Hoy y arreglos (v7.23, pedido por Wilmer, 2026-09-27)

- **El logo lleva a Hoy:** tocar el logo o la palabra «homecoming» del encabezado abre Hoy desde cualquier pestaña y cierra el recorrido si está abierto. Con una hoja abierta, el fondo oscuro tapa el encabezado: el primer toque cierra la hoja, como cualquier toque fuera de ella. No hace nada durante la bienvenida ni en Armá tu plan, para no sacar a nadie de ahí por accidente. Zona tocable de al menos 44 px de alto.
- **Título de Hoy:** el título grande deja de decir «Hoy» y dice «Hola, {name}» (sin nombre: «Hola»). Debajo: «Hoy es {date}.» La pestaña de abajo sigue diciendo «Hoy». Reemplaza el saludo de v7.20 («Hola, {name}. Hoy es {date}.» en una sola línea).
- **Orden de Hoy:** Lo que sigue · Tu deuda en horas de tu vida · **Tus próximos pasos** · Hasta que te paguen · Pagos de este mes. («Tus próximos pasos» sube por encima de «Hasta que te paguen».)
- **«Ya de vuelta en casa»:** el número que rueda quedaba más abajo que la «h» porque el carrete se alineaba al fondo de la línea y esa fila tiene más interlineado que el número grande. El carrete se alinea al texto, igual en el número grande y en la fila.
- **Chanchito de noche:** la conversión automática a noche aclaraba todas las líneas de tinta a crema; sobre el cuerpo durazno los ojos, la nariz y los detalles desaparecían. Nueva versión de noche: dentro del cuerpo del chanchito las líneas quedan en tinta (#252B3A), como de día; el contorno exterior sigue en crema para leerse sobre el fondo oscuro. Hecho por código a partir del arte de día aprobado (se convierte a noche, no se dibuja), con `herramientas/noche_chanchito.py`.
- **Recorrido (pendiente de Wilmer):** en Chromium el recorrido de 3 pasos desde Ajustes funciona de punta a punta; se ven dos defectos: el aviso «Logro nuevo» tapa el texto del recorrido, y en los pasos 2 y 3 la tarjeta resaltada queda cortada debajo del encabezado. Falta saber qué falla en el iPhone y si «volver a poner el tour» significa mostrarlo solo al terminar el onboarding.

## 6e4. Gastos básicos, horas alineadas, editar deudas en Armá tu plan y recorrido al entrar (v7.24, pedido por Wilmer, 2026-09-27)

- **Gastos básicos:** el paso «Tus gastos básicos» y el botón «Agregar gastos básicos» de «Hasta que te paguen» abrían Ajustes completo (decisión de v7.9); el usuario se perdía entre idioma, tema y respaldo. Ahora abren una hoja propia y corta: título «Tus gastos básicos», la explicación «Alquiler, comida, recibos y transporte. Con eso sabemos cuánto te queda.», un solo campo «Gastos básicos al mes» y «Guardar». El mismo campo sigue en Ajustes.
- **Horas alineadas:** en «Ya de vuelta en casa» la etiqueta y el número quedaban a distinta altura en el iPhone. Dos causas: la fila alineaba por arriba y no por la línea del texto, y los carretes dependen de cómo cada navegador mide la letra. Arreglo: la fila se alinea por la línea del texto, y cuando el carrete termina de rodar el número vuelve a ser texto normal (igual en todos los números que ruedan). Mientras rueda, el número completo va en `aria-label`, así un lector de pantalla lee «59» y no «0123456789…» (esto cierra el pendiente de VoiceOver).
- **Editar deudas en Armá tu plan:** en el paso de deudas, tocar una deuda de «Ya anotaste» la abre en el formulario para editarla (título «Editá esta deuda», la deuda marcada en la lista). Mientras se edita, los botones son «Guardar cambios» y «Cancelar»; al guardar o cancelar vuelven «Guardar y agregar otra» y «Ya anoté todas». Debajo de la lista, la línea «Tocá una deuda para editarla.» «Quitar» sigue igual. «Atrás» cancela la edición.
- **Recorrido al entrar:** el recorrido de 3 pasos se muestra solo una vez, justo al entrar por primera vez a la app (al tocar «Entrar» en la revelación o «Ver con datos de ejemplo»). Se guarda que ya se vio (`S.toured`); «Saltar» también cuenta. Sigue disponible en Ajustes. A quien ya estaba usando la app no se le muestra solo.
- **Arreglos del recorrido:** mientras está abierto, los avisos (por ejemplo «Logro nuevo») salen arriba y no tapan el texto; la tarjeta resaltada queda completa, con margen bajo el encabezado.
- Por qué estaba «a pedido»: la sección 1 dejó el tour de 9 pasos de v6 fuera de v7 y lo reemplazó por 3 pasos a pedido. En el repositorio no hay una investigación que respalde quitar la explicación automática; fue parte de la consolidación de v7.

## 6e5. Revisión de la matemática y pedidos del 2026-09-27 (v7.25)

Wilmer pidió revisar que toda la matemática funcione y cuadre. Una auditoría con cálculos independientes encontró 46 problemas (30 distintos); cada uno lo confirmó un segundo revisor. Esta sección dice qué se arregla ya, qué textos son nuevos y qué queda para decisión de Wilmer.

### A. Pedidos de Wilmer que se construyen ahora

- **1. Tarrito de noche:** de noche los anteojos se aclaraban a crema y parecían monedas. Ahora los lentes quedan oscuros (tinta), como de día, con un borde crema fino para que se lean sobre el fondo oscuro. Es conversión a noche, no se dibuja nada. De día no cambia.
- **2. Historial de pagos de cada deuda:** tocar un pago en «Historial de pagos» (Progreso), una deuda en «Pagos de este mes» (Hoy) o «Ver sus pagos» en la hoja de la deuda abre una hoja con todos los pagos de esa deuda: fecha, total, cuánto bajó la deuda, intereses (y pólizas), horas y si fue pago extra; arriba los totales, que son la suma exacta de las filas. El pago tocado queda marcado. Solo para ver; «Deshacer el último pago» sigue en Progreso. Los pagos de una deuda que se quitó conservan su nombre.
- **4. Ahorro de emergencia:** la barra lleva marcas en 1 y 2 meses y el final dice «3 meses»; cada marca alcanzada se pone verde. «Agregué» y «Usé» quedan anotados con la fecha de hoy en «Entradas y salidas» (una hoja que se abre desde la tarjeta). Lo que ya había antes de este cambio aparece como «Lo que ya tenías». El saldo sigue siendo el mismo número guardado. «Usé» no deja usar más de lo que hay. «Deshacer el último» (en la hoja) quita la última entrada y devuelve el saldo, con la misma hoja de confirmación que «Deshacer el último pago» (construido en v7.25; falta que Wilmer lo apruebe).
- **5. Deudas:** cambiar el orden de ataque (y cualquier cambio que no cambia de pantalla: guardar una hoja, deshacer, tema, idioma) ya no sube la página. En «Tu plan», debajo del orden de ataque, «Cuánto va a cada deuda» dice cuánto pagar a cada deuda este mes; suma exacto el pago del mes y es la misma lista de «Pagos de este mes» en Hoy.
- **6. Álbum de stickers:** cada cajita vacía muestra «homecoming» y «No. 01…26», como un álbum; las sorpresas también llevan su número (el nombre sigue oculto). Tocar un sticker ganado lo abre de cerca con su nombre, grupo y número. Los de Astra se ven en alta resolución: una copia de 960 px por sticker en `app/stk/stk-NN.webp`, que se descarga solo al tocarlo (la primera apertura no pesa más). El script de integración escribe las dos versiones.

### B. Arreglos de matemática (el código no cumplía el spec)

- **Pagos del mes = pago mensual (invariante 1):** la lista de Hoy, la de «Tu plan» y el resultado de Armá tu plan salen del mismo cálculo que el plan (el mes 1 del motor). Lo que ya se pagó este mes queda como se pagó; lo que falta del pago mensual se reparte con el motor entre las deudas que todavía no se pagaron. Cuando una deuda queda en cero, lo que se le pagaba pasa a la siguiente en el mismo mes. Montos en colones enteros; la suma es exacta. Una deuda en cero que no tuvo pago este mes no aparece. «Mínimo + extra» sale en toda deuda que recibe más que su mínimo. La deuda de «Primero…» es la que el motor ataca con los saldos del inicio del mes. Debajo de la lista, la frase dice la verdad sobre la suma: «Suman {total}, tu pago del mes» solo si suma exacto; «terminás de pagar todo» solo si todas las deudas quedan en cero este mes; si ya pagaste todas este mes con menos de lo planeado, dice cuánto queda del pago del mes y que se puede anotar con «Me cayó plata extra»; si suman más que el pago del mes, dice que es lo que ya pagaste este mes más los mínimos que faltan, que se pagan igual (pasa si pagaste de más en una deuda o si bajaste el pago a mitad de mes). Los pagos de este mes de una deuda que se quitó siguen contando: aparecen como pagados, con su nombre. Lo pagado se redondea a colones antes de repartir el resto, así la suma es exacta también con céntimos. Etiquetas de cada fila, iguales en Tu plan y en Armá tu plan: «con esto queda en cero» en la deuda que llega a cero este mes; «mínimo + extra» en las otras que reciben más que su mínimo; «mínimo» en el resto.
- **Mínimos y extra:** solo cuentan las deudas con saldo. El mínimo que cuenta es lo que el banco puede cobrar este mes: si una deuda debe menos que su mínimo, cuenta lo que debe (saldo + intereses del mes + póliza), redondeado hacia arriba a colones enteros (el número que se muestra es el que se acepta). Vale para el plan, «Los mínimos suman», el faltante y Armá tu plan. La deuda que recibe el extra (la de «Primero…», la de Hoy y la que sugiere «Me cayó plata extra») es la que el motor ataca este mes; si esa ya quedó en cero este mes, es la siguiente del orden con los saldos de hoy. Sin deudas con saldo no hay «Primero…».
- **Pago menor que los mínimos:** el plan no se simula (§3). Deudas muestra solo la frase del faltante (también con pago en 0); no hay orden, comparación ni lista por deuda; «¿Y si…?» dice que primero hay que cubrir los mínimos. Hoy lista los mínimos (lo que cobra cada banco); es la única excepción al invariante 1.
- **Pago que no cubre intereses:** el aviso compara el pago con intereses **más pólizas** del mes, porque la póliza también sale del pago (un préstamo con póliza podía crecer sin aviso).
- **Gasto sorpresa mayor que un mes de pago:** lo que el ahorro no cubre se descuenta del pago del primer mes y, si no alcanza, de los meses siguientes, hasta cubrirlo. Antes se perdía (con póliza) o caía en otra deuda (sin póliza).
- **«¿Y si…?» sin plan posible o sin gastos básicos:** ya no escribe «Infinity» ni «NaN». Si el plan no termina, lo dice. Si faltan los gastos básicos, pide agregarlos. Si el gasto sorpresa no mueve el mes final, lo dice en vez de «1 mes más».
- **Textos del plan:** «libera {monto}» y «su pago de {monto} se suma» usan el pago completo de esa deuda (mínimo + extra), que es lo que pasa a la siguiente. Es lo que el plan le da cada mes, no lo que se pagó este mes (si este mes se pagó distinto, el número del plan no cambia): el pago del mes menos los mínimos de las otras deudas con saldo que no quedan en cero antes que ella. Con una sola deuda con saldo no hay «siguiente»: la frase solo dice cuándo queda en cero. Si los intereses de un préstamo con póliza ganan, el aviso dice «los intereses y las pólizas», porque el monto incluye las dos. «Primera en caer» es la deuda que llega a cero primero. «Los dos caminos dan lo mismo: la más pequeña también es la más cara» solo sale cuando es cierto; si la más pequeña sale más barata, se dice. La regla de recomendar la avalancha (40 horas) usa las mismas horas redondeadas que se muestran.
- **Fechas en hora de Costa Rica:** la fecha de un pago y «este mes» usan la fecha del teléfono, no la hora UTC (antes, después de las 6 p. m. el pago quedaba con la fecha de mañana).
- **Pago mayor que el saldo:** lo que baja la deuda no puede ser más que el saldo; el resto se cuenta como intereses. Así las horas no se inflan y «Deshacer» deja el saldo exacto como estaba.
- **Horas que cuadran:** las horas en casa se muestran sin redondear hacia arriba (nunca se muestra un logro antes de ganarlo, §9). Las horas de cada pago en los historiales se reparten en orden de fecha para que sumen exacto el total que muestran Hoy, Progreso y el tarrito.
- **Stickers ganados se quedan:** un logro ganado (en `S.earned`) no se pierde aunque cambie el salario (§6h).
- **Tarrito que celebra:** al alcanzar un logro de horas, la próxima vez que se abre Progreso el tarrito se llena, saltan las monedas y sale «¡Se llenó!» (§6b; se había perdido en v7.7).
- **Deshacer el último pago:** deshace el último que se anotó, no el de fecha más reciente. Solo quita los stickers que ese pago dio: cada pago anota al guardarse qué stickers nuevos trajo (los que se ganaron por otra cosa, o se guardaron al cambiar el salario, se quedan).
- **Me cayó plata extra con todo en cero:** si ninguna deuda tiene saldo, el botón no aparece (no hay a dónde mandar la plata).
- **Fecha de un pago:** «Ya pagué» y «Me cayó plata extra» no guardan una fecha vacía ni futura; en ese caso usan la de hoy. El aviso «X horas a casa» al guardar es lo que suben las horas en casa, igual que la vista previa (con un pago de fecha vieja, las filas del historial reparten las horas por fecha y pueden diferir en una hora de ese pago).
- **Armá tu plan:** cuenta los mínimos solo de las deudas con saldo. El resultado sale del mismo cálculo que Hoy y Tu plan, con los pagos ya hechos este mes. El encabezado «Este mes pagás» es la suma de las filas. «Primera en caer» es una deuda con saldo, y «su pago de {monto} se suma» usa el monto del plan (como «libera»); si la primera en caer no es la que recibe el extra, es lo que el plan le da este mes (lo que se le cobra). Si todas las deudas ya están en cero, lo dice en vez de armar un plan.
- **Montos con punto:** «60.000» o «1.450.000» se leen como miles (₡60,000 y ₡1,450,000); un punto seguido de 1 o 2 cifras sigue siendo decimal (tasas como 36.48). También «60.000,50» y «1.450.000,00» (punto de miles y coma decimal).
- **Salario en 0 en Ajustes:** no se acepta; queda el anterior.
- **Ahorro:** meses de ahorro con un decimal hacia abajo en toda la app (2.25 → 2.2), igual que la barra y los logros; el mes de la meta es correcto también los días 29 a 31; con gastos básicos en 0, la tarjeta pide agregarlos en vez de mostrar una meta de ₡0.
- **Gastos del año:** el total «Apartá ₡X al mes» es la suma exacta de las filas.
- **Números grandes:** en teléfonos angostos (320 px) «₡1,800,000» y «₡16,220,000» se partían en dos líneas («₡1,800,0 / 00»); ahora un número no se parte: si no cabe al lado del dibujo, baja entero.
- **Próximos pasos:** «Armá tu plan» aparece si no hay deudas; «Tu pago no cubre los intereses» también con pago en 0.

### C. Textos nuevos (propuestos; se pueden cambiar)

- «Con tu pago de ahora el plan no termina. Primero hay que subir el pago.» (¿Y si…? sin plan)
- «Primero hay que cubrir los mínimos: faltan {gap}.» (¿Y si…? con pago bajo los mínimos)
- «Tu ahorro cubre {cover}. Los otros {rest} salen del pago a deudas, pero no cambia el mes en que terminás.» (sorpresa sin cambio)
- «Con «la más pequeña primero» pagarías {diff} menos de intereses en total ({hours} horas).»
- «No podés usar más de lo que tenés ahorrado ({fund}).»
- «Suman {total}. Tus deudas ya tienen su pago de este mes; los otros {rest} de tu pago del mes podés anotarlos con «Me cayó plata extra».» (ya pagaste todas con menos de lo planeado)
- «Suman {total}: más que tu pago del mes ({budget}). Es lo que ya pagaste este mes más los mínimos que faltan, que se pagan igual.» (pagaste de más en una deuda, o bajaste el pago a mitad de mes)
- «{name} queda en cero en unos {months} meses.» (Tu plan con una sola deuda con saldo; antes decía «libera… para la siguiente»)
- «Con {pay} al mes, los intereses y las pólizas (unos {interest}) son más que tu pago: así la deuda crece. Subir el pago o hablar con el banco cambia eso.» y «Ojo: los intereses y las pólizas de este mes son unos {interest}. Si pagás eso o menos, la deuda crece.» (solo cuando hay pólizas)
- «Tus deudas ya están en cero: no hay plan que armar.» (Armá tu plan sin deudas con saldo)
- «¡Se llenó! Ganaste: {name}.» (antes «{name} es tuyo», que fallaba con los logros en femenino como «Una jornada completa»)
- Hojas nuevas: historial de pagos, entradas y salidas, «Cuánto va a cada deuda», álbum y sticker de cerca (textos en el diccionario, ES y EN).

### D. Para decisión de Wilmer (no se toca todavía)

- **Gastos del año (pedido 3):** propuesta en la sección 6e6.
- **«Ya pagué» con intereses en 0:** hoy el campo de intereses arranca en 0; si la persona no lo cambia, todo el pago cuenta como capital (en el Carro, casi el doble). Propuesta: arrancar con el interés estimado del mes (saldo × tasa ÷ 1200) y decir «estimado, corregilo con tu comprobante».
- **Fecha de fin:** §3 dice que no se muestra la fecha de libertad; Armá tu plan (§6g) muestra «Terminás todo en 41 meses (enero de 2030)». Además, después de «Ya pagué» esas fechas pueden salir un mes antes. Hay que decidir si se muestra la fecha.
- **Horas y salario:** las horas se calculan con el salario de hoy (§2); si sube el salario, las horas ya ganadas bajan y el tarrito retrocede (los stickers ya no se pierden, ver B). ¿Se guarda el valor de la hora de cada pago?
- **Aguinaldo:** el reparto (la mitad al ahorro, 70 % del resto a la deuda) no está en el spec y no aparta primero lo de diciembre (marchamo, regalos).
- **«La siguiente meta son 6»:** el texto la anuncia pero nada la sigue.
- **Comparación de órdenes:** compara solo intereses; las pólizas de un préstamo que se paga antes también ahorran plata.
- **«setiembre» o «septiembre»:** en Costa Rica se usa más «setiembre».
- **Meta pagada este mes con menos de lo planeado** (encontrado en la revisión): si a la Tarjeta BAC le tocaban ₡140,000 y pagaste solo el mínimo (₡55,500), hoy «Primero Tarjeta BAC» y «Me cayó plata extra» siguen nombrando a BAC, pero la lista del mes le da el resto (₡84,500) al Carro. Opciones: (a) lo que faltó de BAC queda pendiente para BAC como pago extra; (b) «Primero…» y la sugerencia siguen a la deuda que recibe el extra este mes. Hasta decidir, la lista suma bien pero las frases no coinciden.
- **Pago exactamente igual a intereses (y pólizas):** el aviso dice «son más que tu pago: así la deuda crece», pero en ese caso la deuda no baja ni crece (el plan igual no termina). Es el texto de v7.9 con la condición «pago ≤ intereses» de §6f; con montos redondos puede pasar. Propuesta: una frase para el caso igual («…son iguales a tu pago: así la deuda no baja»).
- **«la más pequeña» cuando no lo es:** el motor ataca la deuda que queda con el saldo más chico después de los mínimos. Un préstamo casi terminado (₡250,000 con mínimo de ₡215,000) pasa antes que una tarjeta de ₡200,000 con mínimo de ₡10,000, y la frase dice «Primero Carro, la más pequeña». Propuesta: en ese caso, «Primero {name}: con los mínimos es la que queda en cero primero».


## 6e6. Propuesta: gastos del año con sobre y cuotas (pedido 3, pendiente de aprobación)

Recomendada: un «sobre» por gasto.
- Cada gasto guarda lo que se va apartando (fecha y monto). No se guardan totales.
- La cuota del mes = lo que falta ÷ los meses que quedan hasta el mes del cobro (contando este). Si se atrasa, la cuota sube; si se adelanta, baja. Pasado el mes del cobro, empieza de nuevo.
- La fila dice «diciembre · faltan 3 cuotas» y «₡52,500 al mes»; al tocarla, una hoja con lo apartado, lo que falta y el historial, y un botón «Aparté».
- El total de la tarjeta pasa a ser lo que toca apartar este mes, y «Hasta que te paguen» usa ese mismo número.
- Riesgo: para quien empieza tarde (por ejemplo, el marchamo en setiembre sin nada apartado) la cuota es alta y «Hasta que te paguen» baja. Es lo honesto, pero hay que decirlo con cuidado.
Alternativas: (B) dejar monto ÷ 12 y solo decir «faltan N meses»; (C) suponer que se aparta sin anotarlo.

## 6e7. Pedidos del 2026-09-28 (v7.27)

Wilmer probó v7.26 en su iPhone y con varias personas. Esta sección dice qué se construye ya (pedido directo de Wilmer) y qué queda como propuesta con opciones.

### A. Se construye ahora

- **«pequeña» en vez de «chiquita»** en todos los textos («La más pequeña primero», «la más pequeña también es la más cara»…).
- **Arte de noche, papel blanco:** en el calendario de «Pagos de este mes» y en el papelito de la mesa de «Hasta que te paguen», el papel queda blanco como de día (de noche se veía azul). Es conversión a noche, no se dibuja nada: dentro del papel vuelven los píxeles de día; el contorno exterior queda en crema. Script `herramientas/noche_papel.py`.
- **Tarrito lleno de noche:** dentro de las monedas (la masa albaricoque) la tinta queda como de día, oscura: las monedas, los lentes, la nariz y la boca se leen igual que de día. Fuera de las monedas, de noche, la tinta sigue crema. (Mismo criterio que el chanchito, 6e3.)
- **Tarrito que se llena:** al alcanzar un logro de horas, la próxima vez que se abre Progreso el tarrito se llena, la tapa salta y se cae, rebosan monedas, el tarrito lleno sale hacia la derecha y cae uno nuevo, vacío, que se llena hasta lo que ya llevás hacia el siguiente logro. Sale «¡Se llenó! Ganaste: {name}.». Se anima el mismo dibujo (la tapa y las monedas que ya existen); no se dibuja nada nuevo. Con «reducir movimiento» no hay animación: el tarrito queda en su nivel y sale el aviso.
- **Armá tu plan, elegir camino (paso 4):** tocar un cuadro lo selecciona: se ilumina su borde y se marca su círculo. «Recomendado» queda como etiqueta, no como borde. Arranca seleccionado el camino que ya tenías (en «Revisar mi plan paso a paso») o, si el plan no estaba armado, el recomendado. Un solo botón abajo: «Seguir con «La más pequeña primero»» (o la más cara). Seleccionar no mueve la pantalla.
- **Bola de nieve y avalancha:** los nombres de los métodos van subrayados con puntos y al lado dicen «¿Qué es?» (quien lee palabra por palabra no adivina que un subrayado se toca). Están en cada cuadro del paso 4 y en Tu plan, debajo del orden de ataque («¿Qué es cada camino? Bola de nieve · Avalancha»). Al tocarlos sube una hoja: el nombre del camino, qué hace, un ejemplo con números, a favor y en contra, una línea con las deudas de la persona («Con tus deudas, este camino empieza por {name}», solo si hay dos o más con saldo) y la regla de cómo recomendamos. Se cierra con «Entendido» o arrastrando. Los títulos siguen siendo «La más pequeña primero» y «La más cara primero»: «bola de nieve» es un nombre de EE. UU. (en Costa Rica no hay nieve), va segundo.
- **Por qué se recomienda:** la frase de recomendación dice la regla: la más cara primero si ahorra una semana de trabajo (40 horas) o más en intereses; si no, la más pequeña primero, porque ver una deuda en cero antes ayuda a seguir. Si la más pequeña primero también sale más barata, se dice. Ya no sale «Elegí el que te motive» junto a la etiqueta «Recomendado». La regla de 40 horas es una decisión de producto: ningún estudio da ese número (ver fuentes en el informe de v7.27).
- **Textos que se corrigen en el mismo cambio:** el título del paso 4 y su explicación ya no dicen «extra» ni usan «bola de nieve» para algo que hacen los dos caminos; «Primero {name}, la más cara» dice que es la que cobra más intereses por cada colón (antes decía «cada mes», falso cuando un préstamo grande con tasa menor cobra más colones al mes); «unas 1 hora» pasa a «1 hora».
- **Tu plan, «Cuánto va a cada deuda»:** cada fila se puede tocar y abre la misma hoja que en «Tus deudas».
- **Datos de ejemplo variados:** además del ejemplo de siempre hay escenarios con deudas de tamaños y tasas distintas, para ver cómo cambia el plan y por qué se recomienda cada camino. Se eligen en Ajustes solo cuando los datos son de ejemplo (así nadie borra sus datos por error). Escenarios: el de siempre; tarjetas caras (la más cara primero ahorra mucho); muchas deudas pequeñas (con un préstamo familiar sin intereses); hipoteca, carro y un microcrédito; pago apretado (apenas sobre los mínimos). Los pagos de ejemplo siguen el plan y salen de la fecha de hoy (4 meses atrás y este mes las que ya vencieron, siempre con al menos dos pendientes). Resultados con el motor: tarjetas caras, la más cara primero ahorra ₡635,485 (92 horas, se recomienda); muchas pequeñas, 9 horas (la más pequeña); hipoteca, 13 horas; apretado, 5 horas y «Hasta que te paguen» en negativo.
- **Pago al mes sin «extra» confuso:** varias personas creyeron que «extra» era plata extra que tenían. «Extra» queda solo para «Me cayó plata extra». Lo que se paga arriba de los mínimos se dice con el monto («₡84,500 más que los mínimos»). Si en el paso 3 no alcanza, se muestra de dónde sale el faltante y hasta cuánto se puede apartar, sin letras rojas que asusten.
- **Hasta que te paguen:** la tarjeta dice «Ver de dónde sale ›» y toda la tarjeta abre una hoja tipo recibo: el período («Es para todo el mes: del 24 de setiembre al 24 de octubre»), las líneas Te llega al mes − Lo básico (tu cálculo) − Pago a deudas − Ahorro − Gastos del año (una parte cada mes) = Te queda hasta el {día} (o No alcanza por), cada una con «Cambiar». Debajo: «Si lo repartís parejo, son unos ₡1,376 por día» (lo del mes ÷ los días entre un pago y el siguiente, hacia abajo; nunca ÷ los días que faltan), «Tus deudas se llevan 62 de tus 173 horas de trabajo del mes» y la frase honesta: no es lo que tenés en el banco, la app no ve lo que gastás. Si no alcanza, sin rojo y con qué se puede bajar.
- **Debés en total:** la tarjeta dice «Ver deuda por deuda ›» y toda la tarjeta abre «Lo que debés, deuda por deuda»: un anillo (dona, lo que pidió Wilmer; la investigación lo apoya para «qué parte del total») de 150 px con el total en el centro, las deudas de la más grande a la más pequeña desde arriba en sentido del reloj, separaciones de 2 px y el % afuera de los pedazos de 8 % o más; una frase en palabras («Carro es más de la mitad de lo que debés» o «La más grande: …, con el …»); y la tabla en el mismo orden, con el puntito de color, saldo, % del total, tasa (con «supuesta» si se marcó «No la sé») y horas, más la fila Total. El % y las horas se reparten por resto mayor para que sumen lo mismo que Hoy. Un pedazo muy pequeño se dibuja con un mínimo de 1,5 % y la fila dice «menos de 1%». Con más de 6 deudas, las más pequeñas se juntan en «Otras N» en el anillo (la tabla muestra todas). Con una sola deuda no hay anillo. Las deudas en cero no entran. Tocar una fila abre esa deuda. El texto va en color de texto, nunca en el color de la deuda.
- **Atrás deslizando (corregido con la investigación):** la app crea una entrada del historial del navegador por cada cosa abierta (hoja, confirmación, recorrido, paso de la bienvenida o de Armá tu plan, pestaña distinta de Hoy), solo cuando la persona toca algo. Así el gesto de borde del iPhone (en Safari y también instalada, desde iOS 12.2, cuando hay historial), el botón atrás de Safari y el de Android hacen lo mismo que el botón visible de cada pantalla: cancelan la confirmación, cierran la hoja, cierran el recorrido, vuelven al paso anterior (en el paso 0 de Armá tu plan sale sin cambiar nada) o, desde Deudas, Ahorro o Progreso, vuelven a Hoy (no a la pestaña anterior). En Hoy sin nada abierto la app no intercepta. No se programa un gesto propio: con historial, iOS ya da el gesto y un gesto propio iría dos pasos atrás. Si en el iPhone instalado no funcionara, se agrega uno como respaldo después de probarlo. Cerrar con la X, arrastrando o guardando también baja el historial, para que no queden «atrás» de más. Si el gesto del sistema ya animó, el cambio es instantáneo (sin animación doble). Al recargar con algo abierto, la app queda en la base; el primer «atrás» puede recargar la página una vez.

### B. Propuestas con opciones (Wilmer elige; no se construyen todavía)

- **Recorrido:** opciones en el informe de v7.27.
- **Gastos del año:** qué muestra cada gasto al tocarlo y cómo se marca pagado (amplía 6e6).

### C. Textos nuevos (propuestos; se pueden cambiar)

- Paso 4: «¿Cuál deuda querés terminar primero?»; «Seguir con «{name}»»; «Bola de nieve», «Avalancha», «¿Qué es?», «Ves una deuda en cero antes», «Pagás menos intereses».
- Recomendación: «Te recomendamos la más cara primero. Te ahorra {amount} en intereses: unas {hours} horas de tu trabajo. Eso es una semana de trabajo (40 horas) o más.»; «Con la más cara primero ahorrarías {amount}, unas {hours} horas de trabajo: menos de una semana (40 horas). Por eso te recomendamos la más pequeña primero: ves una deuda en cero antes, y eso ayuda a seguir con el plan.»; «La diferencia en intereses es mínima ({amount}): menos de una hora de trabajo. Te recomendamos la más pequeña primero: ves una deuda en cero antes.»; «Con tus deudas, la más pequeña primero también sale más barata: pagás {amount} menos de intereses (unas {hours} horas). Te la recomendamos.»
- Hojas: «Pagás el mínimo en todas. Lo que queda de tu pago del mes va a la más pequeña: la que tiene menos por pagar. Ejemplo: debés ₡90,000 en una tarjeta y ₡800,000 en un préstamo. Primero terminás la tarjeta. Cuando queda en cero, lo que le pagabas pasa al préstamo. A favor: ves una deuda en cero pronto. En contra: puede costar un poco más de intereses.»; «Pagás el mínimo en todas. Lo que queda de tu pago del mes va a la de tasa más alta: la que cobra más intereses por cada colón. No siempre es la más grande. Ejemplo: tarjeta al 36 % y préstamo al 18 %. Por cada ₡1,000 que debés, la tarjeta cobra el doble. Va primero. A favor: pagás menos intereses. En contra: la primera puede tardar más en caer.»; «Con tus deudas, este camino empieza por {name}.»; «Cómo recomendamos: si la más cara primero te ahorra una semana de trabajo (40 horas) o más en intereses, te la recomendamos. Si ahorra menos, te recomendamos la más pequeña primero: ver una deuda en cero pronto ayuda a seguir.»; «Entendido»; «¿Qué es cada camino?».
- Tu plan: «Primero {name}, la más cara ({apr}% al año): la que cobra más intereses por cada colón que debés.»
- Pago al mes (paso 2): «¿Cuánto podés pagar al mes, en total, a tus deudas?»; «Lo menos es {mins}: lo que suman los pagos mínimos de tus deudas. Si ponés más, la diferencia va a una sola deuda a la vez y terminás antes.»; filas «Pagos mínimos / Más que los mínimos / Total al mes»; «{extra} más que los mínimos. Eso es lo que acorta el camino.»; «Justo los mínimos. Está bien para empezar; si algún mes podés poner más, terminás antes.»; «Tiene que ser al menos {mins} para cubrir los pagos mínimos.» (rojo, bloquea); «Ojo: este mes los intereses (y las pólizas) son unos {interest}. Si pagás eso o menos, la deuda no baja.» (antes decía «crece», falso cuando es igual).
- Ahorro (paso 3): desglose en filas «Te llega al mes / Lo básico / Pago a deudas / Ahorro / Gastos del año / Te queda» o «No alcanza por», en tinta (no rojo); «Te quedan {free} al mes para todo lo demás.»; si no alcanza, según el caso: «Con estos números, la plata del mes no alcanza por {gap}. Para que alcance, podés apartar hasta {max} al mes.» con el botón «Apartar {max}»; «Aun sin ahorro, la plata del mes no alcanza por {gap}. Podés volver al paso 2 y pagar hasta {maxpay} a tus deudas. Cero de ahorro está bien por ahora.»; «Aun pagando solo los mínimos y sin ahorro, la plata del mes no alcanza por {gap}. Revisá tus gastos básicos, y hablá con el banco antes de atrasarte: casi siempre quedan más opciones.»
- Paso 4: «A todas les pagás el mínimo. Los otros {amount} van a una sola deuda. Cuando esa queda en cero, lo que le pagabas pasa a la siguiente. Los dos caminos funcionan así; lo que cambia es cuál va primero.» (y la versión sin monto cuando se paga justo el mínimo).
- Tu plan: «Pagás {budget} al mes, {extra} más que los mínimos. Esa diferencia va a una sola deuda a la vez.»; «Pagás {budget} al mes: justo los mínimos. Si algún mes podés pagar más, terminás antes.»; al faltante se le suma «Tocá «Cambiar mi pago», o hablá con el banco antes de atrasarte.»; hoja «Cuánto pago al mes»: «Lo menos es {mins}, lo que suman los mínimos. Si ponés más, la diferencia va a una sola deuda a la vez.»; la fila que recibe más que su mínimo dice «mínimo {min} + {more}» en vez de «mínimo + extra».
- Hoy, «Hasta que te paguen»: «Libres después de lo básico, deudas, ahorro y gastos del año, hasta el {payday}.» (antes no nombraba los gastos del año, aunque se restan); si no alcanza, el número va sin «−» y en tinta con «No alcanza por» arriba, y «Es lo que falta este mes para cubrir todo. Tocá para ver de dónde sale.»
- ¿Y si…? pierdo el trabajo: «…Mientras tanto pagás solo los mínimos, y nada de lo que trajiste a casa se pierde…» (antes «los pagos extra se pausan»).
- Rojo solo para lo que bloquea o hace crecer la deuda: pago menor que los mínimos y pago que no cubre los intereses.
- Hojas de detalle: «Ver de dónde sale ›»; «Ver deuda por deuda ›»; «Te quedan {amount}»; «No alcanza por {amount}»; «Así sale, con lo que anotaste. Es para todo el mes: del {from} al {to}.»; «Lo básico (tu cálculo)»; «Gastos del año (una parte cada mes)»; «Te queda hasta el {payday}»; «Cambiar»; «Si lo repartís parejo, son unos {amount} por día.»; «Tus deudas se llevan {debt} de tus {total} horas de trabajo del mes.»; «No es lo que tenés en el banco: la app no ve lo que gastás. Si lo básico te sale más, este número baja.»; «Para que alcance, podés bajar el ahorro o el pago a deudas (sin bajar de los mínimos), o revisar lo básico. Si ni así alcanza, hablá con el banco antes de atrasarte.»; «Lo que debés, deuda por deuda»; «La más grande: {name}, con el {pct} del total.»; «{name} es más de la mitad de lo que debés.»; «{pct} del total · {apr}% al año · {hours} h de trabajo» (y «…, supuesta»); «menos de 1%»; «Total: {amount} · {hours} h de trabajo»; «Otras {count}»; «Debés en total»; «Tocá una deuda para ver todo de ella.»; «Anillo con lo que debés: {list}.» (para lectores de pantalla).
- Datos de ejemplo: «Datos de ejemplo», «Estás viendo datos de ejemplo. Elegí otro caso para ver cómo cambia el plan y por qué se recomienda cada camino. Lo que hayás cambiado en el ejemplo se reemplaza.», «Cargamos el ejemplo «{name}».» y el nombre y la línea de cada escenario (ES y EN).

### D. Para decisión de Wilmer (v7.27)

- **Seis colores nuevos, solo para el anillo de «Debés en total»** (no cambian los tokens de la interfaz; se asignan por puesto, de la más grande a la más pequeña, y no se usan en otra pantalla). Claro: #304DB5, #DC6E36, #0E9A7C, #9B4F96, #B98510, #C2578F. Oscuro: #4F72E8, #D66A33, #16997B, #B25CA8, #BA870F, #C95C94. Sin rojo (en la app el rojo es faltante). Validados con el script de daltonismo, incluido el cierre del anillo: en claro pasan todo con 2 a 6 deudas; en oscuro, con 4 a 6 deudas, un par queda en la banda mínima (ΔE 6,9), válido solo con las separaciones, el % y la tabla, que la hoja trae.
- **La barra del salario** en «Hasta que te paguen» (dónde se va el salario, en un vistazo): la investigación sugiere probarla con 5 personas antes; no se construye.
- «Tus deudas ya tienen su pago de este mes; los otros {rest} … anotalos con «Me cayó plata extra»»: usa el botón de plata de sorpresa para algo que no es sorpresa. ¿Se deja así o se agrega un botón propio?
- «Pagos mínimos» para préstamos: quien solo tiene préstamos piensa en «cuota». ¿«Mínimos y cuotas»? Hay que probarlo con personas.
- Probar el paso 2 y el 3 con 5 personas preguntando «¿Qué quiere decir este número?». Si alguna todavía cree que «₡84,500 más que los mínimos» es plata que le sobra, probar otra forma.
- «La más cara»: puede entenderse como «la más grande». Probar con una deuda grande de tasa baja y una pequeña de tasa alta.

## 6f. Próximos pasos dinámicos (aprobado por Wilmer, 2026-09-26)

- «Tus próximos pasos» es una lista de cosas por hacer, no un resumen. Cada paso tiene una condición para aparecer y otra para irse, medidas con datos que la app ya guarda. Se muestran máximo 3, en este orden: 1) Tu pago no cubre los intereses (pago ≤ intereses del mes); 2) Armá tu plan (no hay deudas, o solo existe la deuda única del onboarding, o el plan no se armó); 3) Pagos de este mes (hay pendientes; vuelve cada mes); 4) Tus gastos básicos (en 0); 5) Empezá tu ahorro de emergencia (saldo y aporte en 0); 6) Revisá una tasa (alguna deuda usa la tasa máxima porque el usuario marcó «No la sé»); 7) Gastos que vienen una vez al año (ninguno anotado; se puede cerrar con «No tengo»); 8) Tu aguinaldo (del 1 de noviembre al 20 de diciembre, sin monto).
- Arriba, «X de 4 listos» con una barra, contando los cuatro pasos de arranque (plan, gastos básicos, ahorro, gastos del año). Desaparece cuando están los cuatro.
- Cuando un paso se cumple, desaparece y el siguiente sube. Si no queda ninguno, la tarjeta completa desaparece.
- «Tu plan» y «Siguiente logro» salen de esta tarjeta: viven en Deudas y en Progreso.

## 6g. Armá tu plan (aprobado por Wilmer, 2026-09-26)

- Pantalla completa, sin pestañas, con el mismo estilo del onboarding. Se abre desde el paso «Armá tu plan», desde el aviso en Deudas (cuando solo existe la deuda única) y desde «Revisar mi plan paso a paso» en la tarjeta del plan.
- Inicio: qué se va a hacer, qué tener a mano (app o estados de cuenta), «Si salís antes de terminar, no se cambia nada». Nada se guarda hasta el final.
- Paso 1, tus deudas una por una: tipo (tarjeta o préstamo, explicado en una línea), nombre, cuánto debés hoy (dónde verlo), tasa al año (con «¿Dónde la encuentro?» y «No la sé»), pago del mes, día de pago, y pólizas solo en préstamos. «Guardar y agregar otra» / «Ya anoté todas». Las deudas reales que ya existían aparecen en la lista y se pueden quitar; la deuda única del onboarding se reemplaza.
- «No la sé» usa la tasa máxima legal vigente en Costa Rica para créditos que no son microcréditos: 36,48 % en colones y 30,11 % en dólares (BCCR, segundo semestre 2026). Es el peor caso, así el plan no queda corto. La deuda queda marcada y aparece el paso «Revisá una tasa». Hay que actualizar este número cada enero y julio.
- Paso 2, cuánto podés pagar al mes: mínimo la suma de los mínimos; muestra el extra; avisa si el pago no cubre los intereses.
- Paso 3, cuánto apartás al mes para imprevistos (cero vale): muestra lo que queda libre o lo que falta, si hay gastos básicos.
- Paso 4, el método, con los números del usuario (se salta si hay una sola deuda): la más pequeña primero (bola de nieve) y la más cara primero (avalancha), cada una con primera deuda en caer, cuándo termina todo e intereses en colones y en horas. Se recomienda la avalancha solo si ahorra al menos una semana de trabajo (40 horas) en intereses; si no, la bola de nieve.
- Resultado: qué se paga este mes a cada deuda (la suma es el pago mensual), cuál cae primero y cuándo su pago pasa a la siguiente, cuándo termina todo, el ahorro. «Empezar mi plan» guarda deudas, pago, ahorro y método.
- Todos los números salen del mismo motor (`simulate`) que usa la app. Pagos viejos de una deuda que se quita conservan su nombre en el historial.

## 6h. Logros de colección y números que ruedan (v7.14, 2026-09-26, pedido por Wilmer)

- **Logros en siete grupos (26):** Para arrancar (plan armado, gastos básicos, primer pago) · Al día (1, 2, 3, 6 y 12 meses seguidos con todas las deudas pagadas dentro del mes) · Tu colchón (primer ahorro; 1, 2 y 3 meses de gastos básicos cubiertos) · Plata extra (1 y 5 pagos extra) · Horas a casa (8, 40, 173, 346, 519, 1038, 2076) · Deudas saldadas (una en cero; todas en cero) · Sorpresas (ocultas hasta que pasan: pagar antes del día 5, dos pagos el mismo día, un pago en diciembre).
- **Presentación:** en la misma tarjeta de Progreso, lista con scroll interno (460 px), contador «X de 26» con barra, grupos con título. Cada fila: a la izquierda la cajita del sticker (punteada si falta; el sticker pegado y ligeramente torcido si ya está), a la derecha nombre, explicación y «cuánto falta» (meses, horas o cantidad). Al ganarse un logro, el sticker cae y se asienta (700 ms) la próxima vez que se abre Progreso; si el usuario está en otra pantalla, sale un aviso «Logro nuevo: …». Los ganados se guardan en `S.earned`.
- **«Al día»** cuenta meses consecutivos hacia atrás (incluido el actual si ya está completo) en los que cada deuda con saldo tuvo un pago del mes registrado; los pagos extra no cuentan como pago del mes.
- **Stickers (v7.16, dirección de Wilmer):** la forma de Chiquita no se usa (es marca registrada). Se usan las seis formas dibujadas a mano de nuestro propio set Frutopia (estrella de puntas, óvalo, píldora, mancha, etiqueta y estrella grande), por grupo: etiqueta para arrancar, óvalo para al día, píldora para el colchón, mancha para plata extra y sorpresas, estrella para horas, estrella grande para «un año» y «en casa». Adentro se mantiene el diseño: texto del logro arriba, ventana redonda con la ilustración, wordmark «homecoming» y «No.» de serie, todo dentro del área segura de cada forma. Realismo, todo en SVG: contorno crema de troquel, brillo de luz (degradado blanco arriba a la izquierda) y reflejo diagonal; uno de cada tres stickers lleva arrugas (dos pliegues y una deformación leve de ruido) y otro de cada tres tiene la esquina levantada (pliegue con su sombra), salvo las estrellas. Colores por grupo: albaricoque, índigo, celeste (colchón) y tinta (sorpresas). Los 175 KB de los stickers viejos salieron del archivo. El panel sigue usando el arte por grupo hasta que lleguen las 26 ilustraciones únicas (`stk_<id>`).
- **Números que ruedan (recuperado de v6):** cada dígito es un carrete que da una vuelta completa y se detiene; los carretes paran escalonados entre 0,9 y 1,8 s (el último tarda más). Ruedan la revelación de horas del onboarding, «Tu deuda en horas de tu vida» y «Ya de vuelta en casa» en Hoy, y las horas del tarrito en Progreso: la primera vez que se abre cada pantalla en la sesión y después de cada pago. Con «reducir movimiento» el número aparece fijo. El carrete aterriza en el mismo número redondeado que muestra el texto.
- El tarrito sigue midiendo solo las horas hacia el siguiente logro de horas.

## 6i. Stickers generados con Astra (v7.17, 2026-09-27, decisión de Wilmer)

- **Decidido (después de v7.16):** los stickers dibujados en código se rechazan («no se ve nada como un sticker real»). Los 26 se generan completos en Astra (forma, brillo, desgaste, texto e ilustración) con el prompt de `arte/prompts/stickers-astra.md` y reemplazan a los de código. El código se queda con la lógica de cuándo se gana cada logro, la rotación, la caída y la sombra.
- **Archivos:** `stk-01.png` … `stk-26.png`, 1024×1024, fondo transparente, en `arte/stickers/`. Llegan en lotes; no hace falta tenerlos todos.
- **Orden (fijo, igual al prompt y a la lista `ACH`):** 01 plan · 02 ess · 03 pay1 · 04 ontime1 · 05 ontime2 · 06 ontime3 · 07 ontime6 · 08 ontime12 · 09 fund0 · 10 fund1 · 11 fund2 · 12 fund3 · 13 extra1 · 14 extra5 · 15 h8 · 16 h40 · 17 h173 · 18 h346 · 19 h519 · 20 h1038 · 21 h2076 · 22 debt1 · 23 debtall · 24 s_early · 25 s_double · 26 s_dec. Una prueba verifica que este orden siga igual a `ACH`.
- **Revisión automática** (`herramientas/integrar_stickers.py`), antes de integrar: PNG cuadrado de al menos 1024×1024 (Astra entregó 1254×1254; ajustado el 2026-09-27); con canal de transparencia; las cuatro esquinas transparentes (se toleran restos invisibles de opacidad ≤ 8 de 255, que deja el recorte del fondo); al menos 10 % de la imagen transparente (descarta fondos blancos); nada del sticker a menos de 16 px de un borde (descarta recortes); el sticker ocupa al menos 30 % del ancho y del alto. Si un archivo falla, no se integra ninguno y el script dice cuál y por qué.
- **Tamaño en la app:** la cajita del logro mide 96×68 y el sticker se dibuja en un recuadro de 108×84, así que un sticker cuadrado se ve a 84×84. Se guarda a 288×288 en webp (3× para pantallas de iPhone), una sola versión para claro y oscuro (el sticker es un objeto físico: no cambia de noche).
- **Integración:** cada sticker entra al mapa `WEBP` de `app/index.html` con la clave `stk_<id>` y solo la versión `day`. Correr el script otra vez reemplaza, no duplica. Lo que ya estaba en el mapa no cambia ni un byte (el script lo verifica).
- **Uso:** `stickerFR` usa la imagen `stk_<id>` si existe y el sticker de código si no. La imagen va dentro del mismo contenedor de siempre, así que conserva la rotación (`--r`), la caída de 700 ms y la sombra. La imagen es decorativa (`alt=""`): el nombre del logro ya está escrito al lado.
- **Sin cambio visible en v7.17:** mientras `arte/stickers/` esté vacía, la app se ve igual que v7.16.
- **Cada lote integrado es una versión nueva:** sube el caché en `app/sw.js`.
- **Formas (decisión de Wilmer, 2026-09-27):** cada sticker puede tener una forma distinta (círculo, óvalo, cuadrado redondeado, estrella, hexágono…). Se lo pidió así a Astra; reemplaza la regla del prompt de una forma recortada a mano por grupo. Se mantienen el borde crema grueso, el brillo, la letra y el pie «homecoming / No. XX».
- **Idioma (decisión de Wilmer, 2026-09-27):** primero los 26 en español. Después se hace un segundo set en inglés. Mientras no exista el set en inglés, la app en inglés muestra los stickers en español. Cómo se nombran e integran los de inglés se define en este spec antes de generarlos.
- **Peso:** cada sticker suma a `index.html`. Se mide con el primer lote y entra en la decisión de peso pendiente (sección 6c).
- **De cerca (v7.25, sección 6e5 A6):** el script escribe además una copia de 960×960 por sticker en `app/stk/stk-NN.webp`, fuera de `index.html`. La app la pide solo cuando se toca el sticker; mientras carga (o sin red) se ve la de 288. Una prueba verifica que cada `stk_<id>` del mapa tenga su archivo de 960 y que no sobre ninguno.

## 7. Proceso

- Este spec se actualiza ANTES de tocar código. Cada decisión de Wilmer entra aquí con fecha.
- Un solo autor del código por versión. Si otro LLM revisa, revisa contra este spec y contra las capturas, no edita.
- Cada entrega trae: capturas ES/EN × claro/oscuro de las 4 pantallas y las hojas, la lista de invariantes con ✓/✗, y el diff de claves del diccionario.
- Antes de cualquier edición grande: respaldo con fecha. Después: auditoría de funciones definidas vs llamadas.
- Features nuevas (coach, importación de correo, mascota, chequeo mensual, gastos hormiga) entran solo cuando la beta con amigos cierre sin bugs de idioma ni de datos.

## 8. Estado del port (2026-09-25)

Hecho y verificado en Chromium (ES/EN × claro/oscuro): motor portado de v6.15 (idéntico en 6 corridas de prueba, hasta el céntimo); hoja propia Cancelar/Quitar (no queda ningún `confirm()` nativo); deshacer el último pago; respaldo JSON, restaurar, exportar CSV; símbolo de moneda; recorrido de 3 pasos a pedido desde Ajustes; semanas con pagos y pagos registrados; manifest, service worker, íconos, guía del tester, encuesta de v6; invariantes 1–8 automatizados en `test.py`.
Pendiente: integrar el set de arte aprobado del 2026-09-26 (sección 6c); logo definitivo resuelto: 01 de v6; revisar los 6 consejos con ojo tico; probar en Safari real.


**Integración del arte (2026-09-26):** base = `homecoming-v7-pwa.zip` del traspaso (caché v7.5), respaldada sin tocar. Las 11 piezas nuevas se agregaron al mapa `WEBP` (día y noche, 480×360 webp); ninguna línea de código fuera de ese mapa cambió (verificado por comparación). Caché → v7.6. Pruebas antes y después idénticas: invariantes 1–8 ✓, deshacer ✓, hoja de confirmación ✓, recorrido ✓, idioma 207 = 207 ✓, cero errores de consola. `index.html` pasa de 791 KB a 1,413 KB.
Uso actual en v7: sunrise (Lo que sigue, recorrido), calendar (pagos del mes), wallet (hasta que te paguen), hourglass (debés en total), piggy (ahorro de emergencia), lamp (cuánto del camino llevás, recorrido). Sin usar todavía: door, umbrella, wings, key, house (propuesta de ubicación pendiente de aprobación).


**v7.7 (2026-09-26), aprobado por Wilmer:** sombrilla en la hoja «¿Y si…?», llave (con logo) en Ajustes, avión de billete en la tarjeta del aguinaldo (reemplaza el tarrito chico que había ahí; el tarrito queda solo en Progreso). Botón de tema con íconos SVG de sol y luna en vez de emoji. Botón «Ver cómo se llena» quitado (la función queda, sin uso). Las 11 piezas nuevas pasan a resolución completa (1200×900), igual que las 9 de v6, como prueba: `index.html` 2,955 KB. Primera apertura medida en Chromium con red simulada: 4G 1.2 s (v7.5) · 2.2 s (arte a 480) · 4.8 s (resolución completa); 3G rápido 4.3 s · 7.5 s · 15.5 s. Después de la primera vez la app abre desde el caché, sin red. Decisión de peso pendiente con estos datos.
Pruebas v7.7: invariantes 1–8 ✓, deshacer ✓, hoja de confirmación ✓, recorrido ✓, idioma 207 = 207 ✓, cero errores de consola, auditoría sin funciones duplicadas ni ids repetidos.
**Bloqueante de beta encontrado:** v7 no tiene bienvenida ni onboarding. En la primera apertura `load()` carga `sample()`: un tester nuevo ve deudas de ejemplo (Tarjeta BAC, Carro) como si fueran suyas. v6 sí tenía onboarding guiado. Propuesta: bienvenida + 3 preguntas (lo que debés, lo que pagás al mes, tu salario) con la casa tica como imagen principal y la puerta al entrar. Requiere aprobación antes de tocar código.
**Error de idioma encontrado:** «Terminás 1 meses antes» en «¿Y si…?». Falta singular/plural en esa plantilla (y probablemente en otras con {n} meses). Se corrige con claves _one/_other en el diccionario.


**v7.8 (2026-09-26):** bienvenida y onboarding de la sección 6e construidos. Pruebas: invariantes 1–8 ✓, deshacer ✓, confirmación ✓, recorrido ✓, idioma 232 = 232 ✓, cero errores de consola; onboarding de punta a punta ✓ (monto vacío rechazado, Enter avanza, Atrás conserva, horas = deuda ÷ (salario ÷ 173), recargar mantiene la app, «Borrar todo» vuelve a la bienvenida, «Ver con datos de ejemplo» carga el ejemplo, inglés en oscuro); plural «1 mes / 1 hora» ✓.
**Encontrado, pendiente de decisión:** cuando el pago mensual es menor que los intereses (ej. ₡10,000,000 al 20 % con ₡50,000 al mes), Deudas dice «Alcanza justo para los mínimos» y no avisa que la deuda crece. Hay que agregar una frase clara (propuesta: «Con {pay} al mes, los intereses —unos {interest}— son más que tu pago: así la deuda crece. Subir el pago o hablar con el banco cambia eso.»). También: con gastos básicos en 0, «Hasta que te paguen» muestra de más hasta que el usuario los agrega en Ajustes.


**v7.9 (2026-09-26), frases aprobadas por Wilmer:** 1) Deudas avisa cuando el pago mensual no cubre los intereses del mes (suma de saldo × tasa ÷ 1200 de cada deuda): «Con {pay} al mes, los intereses (unos {interest}) son más que tu pago: así la deuda crece. Subir el pago o hablar con el banco cambia eso.» Reemplaza la línea de presupuesto en ese caso y no se muestra el orden de ataque. 2) Con gastos básicos en 0, «Hasta que te paguen» no muestra un monto: dice «Agregá tus gastos básicos para ver cuánto te queda» y el botón abre Ajustes.

Pruebas v7.9: invariantes 1–8 ✓, idioma 235 = 235 ✓, onboarding completo ✓, aviso de intereses sí aparece con pago < intereses y no aparece con el ejemplo ✓ (ES y EN, claro y oscuro), tarjeta de gastos básicos en 0 ✓ y su botón abre Ajustes ✓, cero errores de consola.
**Encontrado, pendiente:** con pago < intereses, «Tus próximos pasos · 02 Tu plan» dice «Agregá una deuda para armar tu plan», que es falso (la deuda existe; el plan no se puede simular). Propuesta: «Tu pago no cubre los intereses. Mirá tu plan.»


**v7.10 (2026-09-26), pedido por Wilmer al probar v7.9 en su iPhone:**
- **Formularios:** revisadas todas las hojas. En cada fila de dos campos los cuadros quedan alineados abajo aunque una etiqueta ocupe dos líneas; ningún campo se sale de la hoja (la fecha en iPhone se salía por la derecha).
- **Tipo de deuda:** cada deuda es Tarjeta o Préstamo. Las tarjetas no tienen pólizas: el campo «Pólizas» solo aparece en préstamos, al editar la deuda y al registrar el pago. Deudas guardadas sin tipo: préstamo si tienen pólizas o el nombre dice préstamo/carro/hipoteca; tarjeta si dice tarjeta; si no, préstamo (muestra el campo, que es opcional). Tarjeta guardada → pólizas 0.
- **Me cayó plata extra (diferenciador):** botón en «Lo que sigue», al lado de «Ya pagué», y botón principal cuando el mes ya está completo. Abre «Registrar un pago extra» (texto de v6): monto, a qué deuda fue (por defecto la que sugiere el plan), fecha. Todo el monto baja el saldo y trae horas. Se guarda como pago con `extra:true`; un pago extra no cuenta como el pago del mes de esa deuda. Deshacer funciona igual.
- **Próximos pasos:** con pago < intereses dice «Tu pago no cubre los intereses. Mirá tu plan.» en vez de «Agregá una deuda…».

Pruebas v7.10: invariantes 1–8 ✓, idioma 245 = 245 ✓, onboarding completo ✓; 11 hojas revisadas a 390, 360 y 320 px sin desbordes ni cuadros desalineados (Chromium); pólizas solo en préstamos ✓; cambiar tipo muestra/oculta pólizas ✓; tarjeta guardada con pólizas 0 ✓; pago extra baja el saldo, queda marcado `extra` y no cuenta como el pago del mes ✓; mes completo muestra «Me cayó plata extra» ✓; próximos pasos honesto ✓; deudas viejas sin tipo se clasifican (Tarjeta BAC → tarjeta, Préstamo Popular y Carro → préstamo) ✓; cero errores de consola. Pendiente: confirmar en iPhone real la fecha (el arreglo es de WebKit y no se puede reproducir en Chromium).


**v7.11 (2026-09-26):** construidas las secciones 6f (próximos pasos dinámicos) y 6g (Armá tu plan). Guía del tester (`guia.html`) reescrita para esta versión.
Pruebas v7.11: invariantes 1–8 ✓; idioma 337 = 337 ✓; onboarding ✓; 11 hojas sin desbordes ni desalineados a 390/360/320 ✓; Armá tu plan de punta a punta a 390/360/320 sin desbordes ✓ (lista vacía rechazada, tasa faltante rechazada, préstamo muestra pólizas y «Cuota del mes», «No la sé» usa 36,48 % y marca la deuda, pago bajo los mínimos avisado, números del paso 4 iguales al motor, filas del resultado suman el pago mensual, al terminar la suma de pagos del mes = pago mensual); próximos pasos desaparecen uno por uno y la tarjeta se va cuando no queda nada ✓; asistente en inglés ✓; cero errores de consola. **Matemática:** el motor `simulate` coincide con una reimplementación independiente de las reglas en 240 escenarios aleatorios (1 a 5 deudas, tarjetas y préstamos con pólizas, tasas de 0 a 40 %, ambos métodos): 0 diferencias en meses, en mes de pago de cada deuda y en intereses (diferencia máxima ₡0).
Límite conocido: préstamos pequeños que califican como microcrédito pueden tener tasa real mayor que 36,48 % (tope de microcrédito 51,51 %); con «No la sé» el plan de esos casos podría quedar corto.


**v7.12 (2026-09-26), arreglos a partir de la grabación de Wilmer en su iPhone:**
- **El botón de tema sacaba de la bienvenida:** guardar el tema creaba datos en el teléfono y la app daba el onboarding por terminado, mostrando los datos de ejemplo. Ahora el estado vive en los datos (`S.onboarded === false` mientras dura la bienvenida): cambiar tema o idioma, recargar o tocar dos veces nunca saca de la bienvenida ni del armado del plan, y lo que el usuario escribió se conserva al cambiar el tema.
- **Doble toque hacía zoom en iPhone** (se veía la pantalla «rota»): `touch-action: manipulation` en toda la app; el zoom con dos dedos sigue funcionando.
- **Recordatorios de pago:** v7 los había perdido al portar desde v6. Vuelven como «Recordármelos en el calendario» en «Pagos de este mes»: un archivo de calendario con un recordatorio mensual por deuda (a las 9:00 del día de pago, con aviso 2 días antes y el mismo día; los días 29–31 caen en el último día de los meses cortos). Si cambian las deudas, se toca otra vez.
- **Ajustes:** fuera la línea técnica «Textos revisados…»; «Volver a los datos de prueba» pasa a «Borrar todo y empezar de cero», con una confirmación que dice lo que realmente pasa.
- **Onboarding:** si lo que se paga a deudas es mayor que el salario, avisa una vez para revisar los números.
Pruebas v7.12: la secuencia exacta de la grabación (tema en la bienvenida, doble toque, idioma, recargar) ✓; tema dos veces en cada pantalla (bienvenida, cada paso del onboarding, las 4 pestañas, cada paso de Armá tu plan) sin cambiar de pantalla ni perder datos ✓; archivo de recordatorios con eventos y avisos balanceados, reglas mensuales correctas y líneas ≤ 75 bytes ✓; invariantes 1–8 ✓; idioma 344 = 344 ✓; onboarding ✓; hojas y Armá tu plan sin desbordes a 390/360/320 ✓; motor = reimplementación independiente en 240 escenarios ✓; cero errores de consola.


**v7.13 (2026-09-26), a partir de la segunda grabación de Wilmer:**
- **Transiciones:** la bienvenida entra con un fundido; cada pregunta del onboarding y cada paso de Armá tu plan se desliza (adelante desde la derecha, atrás desde la izquierda); cambiar de pestaña hace un fundido suave. Se respeta «reducir movimiento» del sistema.
- **Revelación de horas:** todo centrado (puerta, título, horas, montos, textos y nota) con separaciones parejas; el botón abajo, a la misma distancia.
- **La «cajita» al pie de la bienvenida** era la hoja inferior cerrada asomándose 2–4 px en Safari: ahora las hojas cerradas quedan invisibles. Además, la clase `onb` del cuerpo chocaba con la de las pantallas y metía 32 px de relleno a toda la app: renombrada a `onb-mode`.
- **Gestos:** las hojas (Ajustes, pagos, deudas…) se cierran arrastrándolas hacia abajo; un arrastre corto las devuelve. Se bloquea el «tirar para recargar» de Safari debajo de las hojas.
- **Recordatorios en iPhone:** el archivo se abre (Calendario ofrece agregarlo) en vez de descargarse a Archivos; en otros sistemas se descarga.
- **Métodos iguales:** cuando la deuda más chiquita es también la más cara, el paso 4 lo dice en vez de mostrar «diferencia ₡0».
- **Salario improbable:** si una hora saldría en menos de ₡500 (o $1), el onboarding avisa una vez para revisar el número.
Pruebas v7.13: recorrido completo con tema en cada pantalla ✓; hojas y confirmación invisibles cuando están cerradas ✓; arrastre largo cierra la hoja y corto no ✓; revelación centrada con separaciones 10/4/8/16/14/26 px ✓; invariantes 1–8 ✓; idioma 346 = 346 ✓; onboarding ✓; formularios y Armá tu plan sin desbordes ✓; motor = reimplementación independiente (240 escenarios, 0 diferencias) ✓; cero errores de consola.

**v7.14 (2026-09-26):** sección 6h construida. Pruebas: invariantes 1–8 ✓; idioma 439 = 439 ✓; recorrido con tema en cada pantalla ✓; onboarding ✓; con el ejemplo se ganan 9 de 26 (plan, gastos, primer pago, 1 mes al día, primer ahorro, 1 y 2 meses de colchón, 8 y 40 horas) ✓; usuario nuevo arranca en 0 y con el primer pago gana 3 con aviso y caída del sticker ✓; sorpresas ocultas (3) ✓; carretes presentes en Hoy, Progreso y la revelación y aterrizan en el número mostrado ✓; con reducir movimiento el número aparece fijo ✓; lista sin desbordes a 390/360/320 ✓; cero errores de consola.

**v7.15 (2026-09-26), registrado el 2026-09-27 con las salidas copiadas del chat de claude.ai.** Pedido de Wilmer: «Están bien pero podrían estar como mi visión, mezclados al estilo Homecoming…». Stickers con marco generado en código (SVG 120×204): pestaña albaricoque con el texto del logro, óvalo índigo con anillo crema, la «h» con puerta y el wordmark «homecoming», «No.» de serie, panel crema con la ilustración del grupo. Reemplazado en v7.16.
Pruebas v7.15 (caché `homecoming-v7.15`): sintaxis ✓; funciones sin referencia 0 ✓; desbordes 0 y errores de consola 0 ✓; «9 de 26» ✓; caída del sticker 3 ✓; lista sin desbordes ✓; invariantes 7/7 ✓. Paridad de idioma: no quedó registrada.

**v7.16 (2026-09-26), registrado el 2026-09-27 con las salidas copiadas del chat de claude.ai.** Pedido de Wilmer: «Usemos las formas que tenemos de frutopia… no podemos copiar la forma de chiquita… me gusta que el sticker parezca de verdad…». Construida la viñeta «Stickers (v7.16)» de la sección 6h. El color del grupo «colchón» pasa de durazno #F8DCC8 a celeste #DBE5F1.
Pruebas v7.16 (caché `homecoming-v7.16`): `index.html` 2,856 KB; sintaxis ✓; funciones sin referencia 0 ✓; desbordes 0 y errores de consola 0 ✓; caída del sticker 3 ✓; lista sin desbordes ✓; invariantes 7/7 ✓; recorrido con tema sin fallas ✓. Paridad de idioma: no quedó registrada en esa corrida (el 2026-09-27, en el repo: 439 = 439 ✓).

**Traspaso al repositorio (2026-09-27):** las pruebas del repo traían la URL de la app rota (resto de un `sed` al armar el primer zip) y no corrían; se reemplazaron por las versiones corregidas (ruta relativa, `CHROME` opcional). Corridas en el repo sobre v7.16: invariantes 1–6 y 8 ✓, idioma 439 = 439 ✓, motor = reimplementación (240 escenarios, 0 diferencias) ✓, onboarding, recorrido, Armá tu plan, formularios y logros ✓, cero errores de consola.
Pendiente: la sección 2 (modelo de datos) no incluye campos que el código ya usa (`onboarded`, `earned`, tipo de deuda, marca de «No la sé», `extra` en pagos). Los carretes de números no tienen texto para lectores de pantalla (VoiceOver lee «0123456789…»); se arregla sin cambio visible, con aprobación.

**v7.17 (2026-09-27):** sección 6i construida, sin cambio visible. Carpeta `arte/stickers/`, script `herramientas/integrar_stickers.py`, `stickerFR` usa `stk_<id>` si existe, caché `homecoming-v7.17`. `index.html` +336 bytes (2,857 KB).
Pruebas v7.17 (en el repo, Chromium): invariantes 1–6 y 8 ✓; idioma 439 = 439 ✓; deshacer, confirmación y recorrido ✓; motor = reimplementación (240 escenarios, 0 diferencias) ✓; onboarding, recorrido con tema, Armá tu plan, formularios a 390/360/320 y logros (9 de 26, caída 3) ✓; `stktest.py` nueva: 6 archivos malos rechazados sin escribir nada, integrar dos veces no duplica, el arte existente y el resto del archivo quedan idénticos, orden del script = `ACH`, sin stickers todo sigue en código, con 4 stickers de prueba la imagen sale a 288 px con rotación, sombra y caída en claro y oscuro ✓; cero errores de consola. Pendiente: ver en iPhone real (vista previa de Netlify).

**v7.18 (2026-09-27):** primeros 4 stickers de Astra integrados, aprobados por Wilmer («Listas»): 01 MI PLAN, 02 LO BÁSICO, 03 PRIMER PAGO, 04 1 MES AL DÍA. Originales de 1254×1254 en `arte/stickers/`; en la app a 288 px, unos 25 KB cada uno dentro de `index.html` (2,857 KB → 2,958 KB; los 26 sumarían unos 660 KB). Texto con tildes correcto en los cuatro.
Formas distintas por sticker: pedido de Wilmer a Astra (ver 6i), no un error. El 03 salió sin la esquina levantada; se reemplaza en v7.19.
Pruebas v7.18: las 8 ✓ (invariantes 1–6 y 8, idioma 439 = 439, motor 240 escenarios sin diferencias, onboarding, recorrido, Armá tu plan, formularios, logros 9 de 26 con caída 3, stktest con los 4 reales en claro y oscuro); cero errores de consola.

**v7.19 (2026-09-27):** stickers 05 (2 MESES, óvalo, arruga), 06 (3 MESES, cuadrado, esquina levantada), 07 (6 MESES, círculo), 08 (52 SEMANAS, hexágono) y un 03 nuevo (estrella con esquina levantada) que reemplaza al de v7.18 (el anterior queda en el historial de git). 8 de 26 integrados. `index.html` 2,958 KB → 3,072 KB (unos 25 KB por sticker).
Pruebas v7.19: las 8 ✓ (invariantes 1–6 y 8, idioma 439 = 439, motor 240 escenarios sin diferencias, onboarding, recorrido, Armá tu plan, formularios, logros, stktest con los 8 reales); cero errores de consola.

**v7.20 (2026-09-27):** sección 6e2 construida (tu nombre). 6 claves nuevas por idioma. Encontrado y corregido antes de subir: la clave `f_name` ya existía («Nombre», del formulario de deudas); la del campo de Ajustes se llama `f_myname`.
Pruebas v7.20: las 9 ✓ (invariantes 1–6 y 8, idioma 446 = 446, motor 240 escenarios sin diferencias, onboarding con nombre, recorrido con tema en la pantalla del nombre, Armá tu plan, formularios, logros, stickers; `nametest.py` nueva: Enter, Atrás, tema, Saltar, revelación, saludo ES/EN, Ajustes, recargar, borrar todo, caracteres HTML sin inyectarse, sin desbordes a 390/360/320); cero errores de consola.
Encontrado: los nombres de deudas se ponían en pantalla sin escapar. Resuelto en v7.21.

**v7.21 (2026-09-27):** pregunta «¿Cómo querés que te llamemos?» (pedido de Wilmer) y todo texto del usuario escapado antes de ir a pantalla (el pendiente de v7.20). Probado con una deuda y un gasto anual llamados `<u>BAC</u> & "Q"`: con el código de v7.20 la etiqueta se inyectaba y el campo de edición mostraba el nombre cortado; con v7.21 se ve el texto tal cual en las cuatro pestañas, el formulario y las hojas.
Pruebas v7.21: las 9 ✓ (invariantes 1–6 y 8, idioma 446 = 446, motor 240 escenarios sin diferencias, onboarding, recorrido, Armá tu plan, formularios, logros, stickers, nombre y escape); cero errores de consola.

**v7.22 (2026-09-27):** la pregunta pasa a «¿Cómo te gustaría que te llame?» y el campo de Ajustes a «Cómo te llamo» (decisión de Wilmer). Pruebas v7.22: las 9 ✓ (idioma 446 = 446, motor 240 escenarios sin diferencias); cero errores de consola.

**v7.23 (2026-09-27):** sección 6e3 construida salvo el recorrido (esperando a Wilmer). Medido: el número que rueda en «Ya de vuelta en casa» bajaba 3.5 px respecto de la «h» (el número grande 2.1 px); ahora 0 y 0.2 px. Chanchito de noche: píxeles de tinta dentro del cuerpo 182 → 2,422; peso en la app 68 KB → 66 KB. Claves de idioma: salen `greet` y `greet_name`, entran `hello`, `hello_name`, `today_is`.
Pruebas v7.23: las 10 ✓ (invariantes 1–6 y 8, idioma 447 = 447, motor 240 escenarios sin diferencias, onboarding, recorrido, Armá tu plan, formularios, logros, stickers, nombre; `hoytest.py` nueva: logo en bienvenida, pestañas, hoja abierta, recorrido y Armá tu plan, título con y sin nombre en ES/EN, orden de Hoy, carrete alineado en claro y oscuro, chanchito de noche); cero errores de consola.

**v7.24 (2026-09-27):** sección 6e4 construida. Claves nuevas: `wz_list_edit_h`, `wz1_edit_h`, `wz_save_edit` (idioma 450 = 450). Alineación: en Chromium la fila ya medía 0 px en v7.23, así que la falla que Wilmer ve en el iPhone no se reproduce aquí; el arreglo quita la dependencia de las métricas de cada navegador (texto normal al terminar y alineación por la línea del texto). Hay que confirmarlo en Safari. Queda cerrado el pendiente de VoiceOver en los carretes.
Pruebas v7.24: las 10 ✓ (invariantes 1–6 y 8, idioma 450 = 450, motor 240 escenarios sin diferencias; los recorridos que pasan por el onboarding tocan «Saltar» en el recorrido; `hoytest` suma hoja de gastos básicos, edición en Armá tu plan, recorrido al entrar una sola vez, aviso arriba, tarjeta completa y Armá tu plan que cierra el recorrido); cero errores de consola.

**v7.25 (2026-09-27):** sección 6e5 construida (A y B; C son los textos nuevos; D y la propuesta 6e6 esperan a Wilmer). Auditoría de la matemática: 46 hallazgos confirmados por un segundo revisor (30 distintos); el motor viejo falla 164 de los 320 escenarios nuevos de `mathcheck` (gasto sorpresa, pago bajo los mínimos, deudas en cero). Al escribir `v725test` aparecieron tres más y quedaron arreglados: la frase debajo de «Cuánto va a cada deuda» decía «terminás de pagar todo» con saldos pendientes (ya pagaste todas con menos de lo planeado) y «Suman X, tu pago del mes» con X mayor que el pago (pagaste de más); «libera» usaba lo pagado este mes y no lo del plan; «Deshacer» dejaba restos de coma flotante en el saldo. Tarrito de noche: los lentes quedan en tinta con borde crema (de día, igual). Álbum: cajitas «homecoming No. NN»; sticker de cerca con copias de 960 px en `app/stk/` (8 archivos, 658 KB, fuera de `index.html`; se piden solo al tocar). `index.html`: 3,149 KB → 3,170 KB. Claves de idioma 450 → 490.
Pruebas v7.25: las 11 ✓ (idioma 490 = 490; motor 240 + 320 escenarios sin diferencias y la lista del mes suma exacto en todos; `v725test` nueva, con assert y reloj fijo en hora de Costa Rica; `stktest` verifica las copias de 960); cero errores de consola.

**v7.26 (2026-09-27):** arreglos de dos revisiones adversariales del código de v7.25 (cada hallazgo lo reprodujo un segundo revisor que intentaba refutarlo). Primera: 45 hallazgos, 42 confirmados, unos 25 distintos. Segunda, solo sobre los arreglos: 12 hallazgos, 11 confirmados. Lo más importante: una deuda que debe menos que su mínimo se contaba por el mínimo completo (pagar justo lo que pedía Hoy descuadraba la lista y «Ya pagué» guardaba intereses inventados); el motor anterior falla 48 de 80 casos nuevos de `mathcheck`. También: meta del mes ya en cero, pagos de deudas quitadas, céntimos, «libera» y «su pago» con el monto del plan, una sola deuda, pago en 0, pólizas en el aviso, Armá tu plan con los pagos del mes y sin cuelgue con todo en cero, fecha vacía o futura, aviso de horas con fecha vieja, guardar un pago sin subir la página, «Deshacer» que solo quita los stickers de ese pago, montos «60.000,50», nombres largos y números de 9 cifras a 320 px, comillas en inglés, «en 1 mes». Textos nuevos propuestos en 6e5 C; tres decisiones nuevas en 6e5 D. `index.html`: 3,170 KB → 3,175 KB. Claves de idioma 490 → 494.
Pruebas v7.26: las 11 ✓ (idioma 494 = 494; motor 240 + 400 escenarios sin diferencias; `v725test` 89 verificaciones con assert); cero errores de consola.

## 9. Mecánicas de enganche: qué entra y qué no (2026-09-25)

Regla: toda mecánica se explica en pantalla con una frase. Si la explicación honesta la mata, no entra. Nada "escondido".

Entra (ya construido): progreso dotado (el tarrito arranca con lo ya pagado); gradiente de meta (tarrito y "te faltan N horas"); recompensa por conducta, no por azar (el tarrito se llena solo con capital pagado); cita fija con el día de pago; racha sin pérdida ("semanas con pagos" solo suma; nunca se rompe); anticipación visible (tarrito casi lleno antes de pagar); celebración breve al cumplir; consejo solo después de pagar (recompensa variable en contenido, no en resultado).
Entra (por construir): hito pequeño temprano (8 h) para el primer pago; mensajes de logro con variedad (varias frases por hito, elegidas por fecha); "efecto IKEA" al poner tus propias deudas con nombre.
No entra: casi-gano (near miss) artificial; pérdidas disfrazadas de ganancias; rachas que se rompen; notificaciones a la hora de la ansiedad; escasez o contadores falsos; scroll infinito; recompensas aleatorias sobre dinero; cualquier cosa que no se pueda explicar en pantalla.

## 8b. Qué se conserva de v6.15 al portar

El motor de amortización verificado (se porta sin cambiar la fórmula y se compara contra el del prototipo en 3 casos), el registro de pagos con intereses/pólizas, los logros y su copy, la lámpara, el chanchito y el resto del arte día/noche, exportación JSON/CSV, la guía del tester (se reescribe para 4 pantallas), el manifest y el service worker.
