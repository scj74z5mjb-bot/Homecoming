# Homecoming v7 — especificación (fuente de verdad)

Versión 0.2 · 2026-09-26 (0.1 era del 2026-09-24) · Este documento manda sobre el código. Si el código y el spec no coinciden, el bug está en el código.

## 1. Qué es v7

Consolidación de v6.15. Cero features nuevas. Tres preguntas, una pantalla por pregunta:

| Pantalla | Pregunta que contesta | Lo único que muestra |
|---|---|---|
| Hoy | ¿Qué hago este mes? | Una frase con tres datos: qué pagar, cuánto queda libre, horas en casa. Lista de pagos del mes. |
| Deudas | ¿Cómo salgo de esto? | Total en colones y horas. El plan en dos frases. Orden de ataque. Lista de deudas. `Cambiar mi pago` · `¿Y si…?` |
| Tu plata (antes Ahorro; v7.34, 6e9 B) | ¿Cuánto me queda y qué hago cuando me pagan? | Lo que te queda y por semana. El orden de lo que se hace cuando te pagan. Fondo de emergencia en meses. Gastos anuales con apartado mensual. Aguinaldo repartido. |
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

- **«pequeña» en vez de «chiquita»** en todos los textos («La más pequeña primero», «la más pequeña también es la más cara»…), también en `app/guia.html` (la guía para quienes prueban), que además deja de decir «a cuál le metés el extra».
- **Arte de noche, papel blanco:** en el calendario de «Pagos de este mes» y en el papelito de la mesa de «Hasta que te paguen», el papel queda blanco como de día (de noche se veía azul). Es conversión a noche, no se dibuja nada: dentro del papel vuelven los píxeles de día; el contorno exterior queda en crema. Script `herramientas/noche_papel.py`.
- **Tarrito lleno de noche:** dentro de las monedas (la masa albaricoque) la tinta queda como de día, oscura: las monedas, los lentes, la nariz y la boca se leen igual que de día. Fuera de las monedas, de noche, la tinta sigue crema. (Mismo criterio que el chanchito, 6e3.)
- **Tarrito que se llena:** al alcanzar un logro de horas, la próxima vez que se abre Progreso el tarrito se llena, la tapa salta y se cae, rebosan monedas, el tarrito lleno sale hacia la derecha y cae uno nuevo, vacío, que se llena hasta lo que ya llevás hacia el siguiente logro. Sale «¡Se llenó! Ganaste: {name}.». Se anima el mismo dibujo (la tapa y las monedas que ya existen); no se dibuja nada nuevo. Con «reducir movimiento» no hay animación: el tarrito queda en su nivel y sale el aviso.
- **Armá tu plan, elegir camino (paso 4):** tocar un cuadro lo selecciona: se ilumina su borde y se marca su círculo. «Recomendado» queda como etiqueta, no como borde. Arranca seleccionado el camino que ya tenías (en «Revisar mi plan paso a paso») o, si el plan no estaba armado, el recomendado. Un solo botón abajo: «Seguir con «La más pequeña primero»» (o la más cara). Seleccionar no mueve la pantalla.
- **Bola de nieve y avalancha:** los nombres de los métodos van subrayados con puntos y al lado dicen «¿Qué es?» (quien lee palabra por palabra no adivina que un subrayado se toca). Están en cada cuadro del paso 4 y en Tu plan, debajo del orden de ataque («¿Qué es cada camino? Bola de nieve · Avalancha»). Al tocarlos sube una hoja: el nombre del camino, qué hace, un ejemplo con números, a favor y en contra, una línea con las deudas de la persona («Con tus deudas, este camino empieza por {name}», solo si hay dos o más con saldo) y la regla de cómo recomendamos. Se cierra con «Entendido» o arrastrando. Los títulos siguen siendo «La más pequeña primero» y «La más cara primero»: «bola de nieve» es un nombre de EE. UU. (en Costa Rica no hay nieve), va segundo.
- **Por qué se recomienda:** la frase de recomendación dice la regla: la más cara primero si ahorra una semana de trabajo (40 horas) o más en intereses; si no, la más pequeña primero, porque ver una deuda en cero antes ayuda a seguir. Si la más pequeña primero también sale más barata, se dice. Ya no sale «Elegí el que te motive» junto a la etiqueta «Recomendado». La regla de 40 horas es una decisión de producto: ningún estudio da ese número (ver fuentes en el informe de v7.27).
- **Textos que se corrigen en el mismo cambio:** el título del paso 4 y su explicación ya no dicen «extra» ni usan «bola de nieve» para algo que hacen los dos caminos; «Primero {name}, la más cara» dice que es la que cobra más intereses por cada colón (antes decía «cada mes», falso cuando un préstamo grande con tasa menor cobra más colones al mes); «unas 1 hora» pasa a «1 hora». Tu plan compara los caminos con la misma vara que el paso 4 (menos de una hora de trabajo de diferencia es «casi lo mismo»; antes usaba 2 horas) y ya no dice «Elegí el que te motive». En el paso 4, «Los otros {amount}» dice de qué: «de tu pago del mes». La hoja de cada camino va en cuatro líneas (qué hace, ejemplo, a favor, en contra) con el mismo texto; antes era un solo bloque de unas 70 palabras.
- **Tu plan, «Cuánto va a cada deuda»:** cada fila se puede tocar y abre la misma hoja que en «Tus deudas».
- **Datos de ejemplo variados:** además del ejemplo de siempre hay escenarios con deudas de tamaños y tasas distintas, para ver cómo cambia el plan y por qué se recomienda cada camino. Se eligen en Ajustes solo cuando los datos son de ejemplo (así nadie borra sus datos por error). **[v7.32: se ven siempre, con aviso y confirmación; ver 6e8 G]** Escenarios: el de siempre; tarjeta cara (una tarjeta grande al 36 % y un préstamo familiar sin intereses: la más cara primero ahorra mucho); muchas deudas pequeñas (con un préstamo familiar sin intereses); hipoteca, carro y un microcrédito; pago apretado (apenas sobre los mínimos). Todas las tasas de ejemplo respetan el tope legal (36,48 % en colones; microcrédito hasta 51,51 %) y los escenarios nuevos no usan nombres de bancos reales. Los pagos de ejemplo siguen el plan y salen de la fecha de hoy (4 meses atrás y este mes las que ya vencieron, siempre con al menos dos pendientes). Resultados con el motor, a hoy (28 de setiembre) y con el historial de 6e7 E: tarjeta cara, la más cara primero ahorra ₡404,354 (58 horas, se recomienda); muchas pequeñas, ₡26,596 (6 horas; se recomienda la más pequeña; «Crédito en la tienda» ya quedó pagada); hipoteca, ₡166,502 (12 horas; el microcrédito ya quedó pagado); apretado, ₡8,128 (2 horas) y «Hasta que te paguen» en −₡43,000. Con el tope legal, la diferencia entre los dos caminos casi siempre es menor a 40 horas: la más cara primero solo gana por mucho cuando una deuda grande y cara queda detrás de deudas pequeñas y baratas (por ejemplo, un préstamo familiar sin intereses).
- **Pago al mes sin «extra» confuso:** varias personas creyeron que «extra» era plata extra que tenían. «Extra» queda solo para «Me cayó plata extra». Lo que se paga arriba de los mínimos se dice con el monto («₡84,500 más que los mínimos»). Si en el paso 3 no alcanza, se muestra de dónde sale el faltante y hasta cuánto se puede apartar, sin letras rojas que asusten.
- **Hasta que te paguen:** la tarjeta dice «Ver de dónde sale ›» y toda la tarjeta abre una hoja tipo recibo: el período («Es para todo el mes: del 24 de setiembre al 24 de octubre»), las líneas Te llega al mes − Lo básico (tu cálculo) − Pago a deudas − Ahorro − Gastos del año (una parte cada mes) = Te queda hasta el {día} (o No alcanza por), cada una con «Cambiar». Debajo: «Si lo repartís parejo, son unos ₡1,376 por día» (lo del mes ÷ los días entre un pago y el siguiente, hacia abajo; nunca ÷ los días que faltan), «Tus deudas se llevan 62 de tus 173 horas de trabajo del mes» y la frase honesta: no es lo que tenés en el banco, la app no ve lo que gastás. Si no alcanza, sin rojo y con qué se puede bajar.
- **Debés en total:** la tarjeta dice «Ver deuda por deuda ›» y toda la tarjeta abre «Lo que debés, deuda por deuda»: un anillo (dona, lo que pidió Wilmer; la investigación lo apoya para «qué parte del total») de 150 px con el total en el centro, las deudas de la más grande a la más pequeña desde arriba en sentido del reloj, separaciones de 2 px y el % afuera de los pedazos de 8 % o más; una frase en palabras («Carro es más de la mitad de lo que debés» o «La más grande: …, con el …»); y la tabla en el mismo orden, con el puntito de color, saldo, % del total, tasa (con «supuesta» si se marcó «No la sé») y horas, más la fila Total. El % y las horas se reparten por resto mayor para que sumen lo mismo que Hoy. Un pedazo muy pequeño se dibuja con un mínimo de 1,5 % y la fila dice «menos de 1%». Con más de 6 deudas, las más pequeñas se juntan en «Otras N» en el anillo (la tabla muestra todas). Con una sola deuda no hay anillo. Las deudas en cero no entran. Tocar una fila abre esa deuda. El texto va en color de texto, nunca en el color de la deuda.
- **Atrás deslizando (corregido con la investigación):** la app crea una entrada del historial del navegador por cada cosa abierta (hoja, confirmación, recorrido, paso de la bienvenida o de Armá tu plan, pestaña distinta de Hoy), solo cuando la persona toca algo. Así el gesto de borde del iPhone (en Safari y también instalada, desde iOS 12.2, cuando hay historial), el botón atrás de Safari y el de Android hacen lo mismo que el botón visible de cada pantalla: cancelan la confirmación, cierran la hoja, cierran el recorrido, vuelven al paso anterior (en el paso 0 de Armá tu plan sale sin cambiar nada) o, desde Deudas, Ahorro o Progreso, vuelven a Hoy (no a la pestaña anterior). En Hoy sin nada abierto la app no intercepta. No se programa un gesto propio: con historial, iOS ya da el gesto y un gesto propio iría dos pasos atrás. Si en el iPhone instalado no funcionara, se agrega uno como respaldo después de probarlo. Cerrar con la X, arrastrando o guardando también baja el historial, para que no queden «atrás» de más. Si el gesto del sistema ya animó, el cambio es instantáneo (sin animación doble). Al recargar con algo abierto, la app queda en la base; el primer «atrás» puede recargar la página una vez.

### B. Propuestas con opciones (Wilmer elige; no se construyen todavía)

#### B1. Recorrido

Diagnóstico del de ahora (3 pasos): mete 3 o 4 ideas por paso; la tarjeta tapa la barra de pestañas; no muestra Ahorro; sale justo después de la bienvenida, cuando hay una sola deuda, así que habla del orden de ataque y del «por qué», que con una deuda no están en pantalla; y no pide tocar nada. Con `'.focus-card,#hoursCard'` se ilumina solo la primera tarjeta aunque el texto hable de las dos. El recorrido por pestaña que Wilmer recuerda no está en el repositorio: desde la primera subida (26 de setiembre) ya estaba el de 3 pasos.

Wilmer pide dos cosas distintas: (a) que quien usa la app con sus datos entienda cada pantalla, y (b) poder mostrarle la app a alguien en una conversación. Un solo recorrido no hace bien las dos.

- **Opción 1. Arreglar el de ahora (5 pasos, al entrar).** Uno por pestaña más «Ya pagué», una idea por tarjeta, la tarjeta arriba (no tapa las pestañas), se ilumina exactamente lo que dice el texto. A favor: la más barata. En contra: sigue siendo un tour al entrar, que la gente salta y olvida; con una deuda, el paso de Deudas no tiene qué mostrar; no sirve para mostrar la app. Esfuerzo: pequeño (unos 10 textos).
- **Opción 2. Consejos la primera vez que abrís cada pestaña (recomendada primero).** La primera vez que se abre Hoy, Deudas, Ahorro o Progreso, una tarjetita señala 3 cosas de esa pantalla, una a la vez, y no vuelve a salir. Debajo de la línea de entrada de cada pestaña queda «¿Cómo funciona esta pantalla?» para verla otra vez. Dependen de los datos: con una sola deuda, Deudas explica «Separá tus deudas» en vez del orden. Hoy: Lo que sigue y «Ya pagué» · «Me cayó plata extra» · tu deuda en horas. Deudas: Tu plan · Orden de ataque · «¿Y si…?». Ahorro: el colchón con sus marcas · «Agregué» y «Usé» · Gastos del año. Progreso: el tarrito · el álbum · tus pagos y «Deshacer el último pago». Reemplaza el recorrido de 3 pasos. A favor: es ayuda en contexto, lo que más respalda la evidencia; nunca más de 3 tarjetas; se parece a lo que Wilmer recuerda. En contra: interrumpe un poco la primera vez; no sirve como vitrina. Esfuerzo: mediano (unos 26 textos, un estado por pestaña, cambiar las pruebas del recorrido).
- **Opción 3. Recorrido para mostrar, con datos de ejemplo (recomendada después; primero si Wilmer va a mostrar la app esta semana).** Lo abre la persona: «Ver con datos de ejemplo» en la bienvenida o «Mostrarle la app a alguien» en Ajustes. 7 tarjetas que piden tocar botones de verdad (Hoy en horas → «Tocá «Ya pagué»» y ruedan las horas → «Tocá «La más cara primero»» y cambian la fecha y los intereses → «¿Y si…?» → Ahorro → «Tocá «Ver cómo se llena»» → «Empezar con mis números» o «Volver a mis datos»). Arriba, la franja «Ejemplo · tus datos no se tocan» y «Salir del ejemplo». A favor: es la herramienta de Wilmer para conversaciones; enseña haciendo; usa los escenarios de 6e7 A. En contra: la más cara y la más riesgosa: el modo ejemplo vive solo en memoria (no guarda pagos, logros, stickers ni tema) y hay que probar que los datos reales quedan idénticos antes y después. Esfuerzo: grande (unos 18 textos más el modo ejemplo).
- **Opción 4. Tocar para entender, sin tour.** Cada número grande abre una hoja corta: qué es, de dónde sale, qué podés hacer. Ya empezó en 6e7 A (bola de nieve y avalancha, «Hasta que te paguen», «Debés en total»); se sumarían las horas en casa, el tarrito, las marcas del ahorro y el orden de ataque. A favor: no interrumpe y sirve siempre. En contra: si no se nota que se toca, nadie lo descubre; no da el panorama; no sirve para una demo. Esfuerzo: mediano, por partes.

Recomendación: 2 y después 3, con los mismos textos, y seguir con 4 dentro de lo que ya trae 6e7. Una revisión crítica de esta recomendación la corrige así, y la hacemos nuestra: **esta semana, sin código** (opción 0): para mostrar la app, abrir el enlace en Safari (no en el ícono instalado, que tiene sus propios datos), tocar «Ver con datos de ejemplo» y en Ajustes elegir «Tarjeta cara» (en el ejemplo de siempre la más pequeña también es la más cara, así que tocar «La más cara primero» no cambia nada); usar `app/guia.html` como guion. **Después**, la 2. **Luego**, un modo ejemplo seguro en Ajustes donde Wilmer cuenta y la app no guía (la parte segura de la 3, sin tarjetas). **El recorrido guiado de la 3**, solo si al probar con gente se ve que la necesitan ver solos. Ojo: el paso «Tocá «Ver cómo se llena»» de la 3 no se puede hacer hoy: el tarrito se anima solo al ganar un logro y ese botón no existe en pantalla. Reglas para cualquier opción: una idea por tarjeta y unas 20 palabras como máximo; la tarjeta nunca tapa las pestañas; se ilumina exactamente lo que dice el texto; no se habla de algo que no está en pantalla; nada de «extra» (salvo «Me cayó plata extra») ni «lo que sobra» (se dice «lo que queda de tu pago del mes»). Validar con 3 a 5 personas: después del recorrido, preguntar qué hace «Ya pagué» y qué quiere decir «la más cara primero».

Decisiones de Wilmer si elige 2 o 3: si los consejos salen solos la primera vez o solo con «¿Cómo funciona esta pantalla?»; si «Saltar» apaga los de todas las pestañas o solo los de esa; qué pasa al recargar en modo ejemplo (propuesta: sale del ejemplo); qué escenario usa el recorrido para mostrar (propuesta: el de siempre, con el orden en «la más pequeña» para que «Tocá «La más cara primero»» siempre cambie algo).

#### B2. Gastos del año: qué muestra cada gasto al tocarlo

Hoy cada gasto es solo un formulario (nombre, monto, mes): al tocarlo no dice cuánto llevás ni si ya lo pagaste. 6e6 ya propuso un «sobre» por gasto; al revisarlo con los números de hoy salieron dos errores que se corrigen aquí.

- **Opción A. Sobre con lo apartado + «Ya lo pagué» (6e6 corregido; recomendada).**
  - Fila: «Marchamo» / «diciembre · en 3 meses» a la izquierda; «₡52,500» / «este mes» a la derecha. Según el estado: «este mes ✓» (ya apartó lo del mes), «Ya tenés todo apartado» (sin ✓, para no confundirlo con pagado), «Se paga este mes», «Diciembre ya pasó. ¿Ya lo pagaste?» (en tinta), «Pagado ✓ · 12 dic».
  - Hoja al tocar: el arte 'envelope' (ya aprobado), «₡140,000 de ₡210,000» con barra, «Se paga en diciembre de 2026.», «Este mes apartá ₡17,500.», botón de un toque «Aparté ₡17,500» con aviso y «Deshacer», «Otro monto», «Usé», «Ya lo pagué», el historial «Lo que apartaste» con «Deshacer el último», Editar y Quitar. Mismo patrón que el ahorro de emergencia.
  - «Ya lo pagué» pregunta «¿Cuánto pagaste?» (viene lleno). Si pagó más: «¿El próximo año apartamos para {paid}?». Si pagó menos: lo que sobró se queda para el próximo año o pasa al ahorro. «Cada año»: ✓ hasta que termina el mes del cobro y el mes siguiente empieza de nuevo. «Una sola vez»: ✓ y pasa a «Ya pagados» (plegado); ya no suma.
  - Formulario: «¿Cada cuánto?» con dos opciones, «Cada año» / «Una sola vez» (opciones, no interruptor, porque hay «Guardar»), y «Ya tengo apartado (opcional)».
  - Correcciones a 6e6: (1) la fila dice «en 3 meses», no «faltan 3 cuotas» (con la fórmula de 6e6 hoy son 4 meses de ₡52,500; «3» solo cuadra como distancia a diciembre); (2) lo del mes se calcula con lo que faltaba al empezar el mes (si no, después de «Aparté ₡52,500» bajaría a ₡39,375); (3) el último mes toma exactamente lo que falta (con colones enteros la suma cierra); (4) «Hasta que te paguen» y el paso 3 restan lo planeado del mes, no lo pendiente (si no, apartar haría subir la plata libre); (5) no se dice «cuota»: en Costa Rica es palabra de préstamos.
  - Ojo con el número: con el sobre, el ejemplo de siempre a hoy (28 de setiembre) y sin nada apartado, «Hasta que te paguen» pasa de ₡41,292 a «No alcanza por ₡14,571» (lo del mes sube de ₡28,708 a ₡84,571). Es honesto, pero hace falta «Ya tengo apartado», la línea «Empezaste con poco tiempo: hasta diciembre toca apartar ₡52,500 al mes. Desde enero, son ₡17,500 al mes.» y datos de ejemplo con plata ya apartada.
  - A favor: contesta lo que pidió Wilmer (el estado real y el ✓); solo cuenta lo anotado (regla 10); copia un patrón que ya conocen. En contra: hay que anotar cada mes (según la SUGEF, encuesta 2019–2020, el 31 % registra ingresos y gastos; en la de OCF, SUGEF y CAF de 2023, el 61 % dice que hace un plan para sus ingresos y gastos); quien no anota ve subir lo del mes; el sobre es un registro, no plata separada. Esfuerzo: grande (spec §2 y 6e6, datos con migración, freeCash y paso 3, hoja, tres casos de «Ya lo pagué», formulario, ejemplos, respaldo y CSV, unas 30 claves ES/EN, pruebas nuevas de ciclos y redondeo).
  - Tres correcciones más de una revisión crítica (van antes de construir): (6) «el mes» del sobre es el período de pago, el mismo de «Hasta que te paguen» (del día de pago al siguiente); si fuera el mes del calendario, el 1 de octubre el número bajaría ₡27,846 sin que nada cambie; (7) si pasa el mes del cobro sin «Ya lo pagué», la fila pregunta y, mientras no conteste, se resta lo mismo que el último período, no todo lo que falta (si no, quien pagó y no tocó el botón ve «No alcanza»); (8) la lista va ordenada por lo que viene primero. Y más simple: deshacer dentro de la misma hoja («Listo: llevás ₡X · Deshacer»), no en el aviso (el aviso de hoy es solo texto y dura 2,6 s); el historial como enlace «Lo que apartaste ›», igual que «Entradas y salidas»; «Ya lo pagué» solo pregunta si pagaste más; sin el botón «Pasarlos a mi ahorro» (queda «Usé»); los datos de ejemplo con plata apartada a tiempo, para que el ejemplo siga en ₡41,292. Antes de construir, preguntar a 3–5 personas: «¿Tocarías «Aparté» cada mes?» y «¿Qué quiere decir «Ya tenés todo apartado»?». Si casi nadie lo tocaría, empezar por B (comparte el modelo de datos y se puede crecer después).
- **Opción B. Solo fecha y ✓ (barata).** La fila sigue como hoy (monto ÷ 12 al mes) con «diciembre · en 3 meses». La hoja muestra monto, mes, «Apartá ₡17,500 al mes», la línea «Si empezás hoy de cero, necesitás ₡52,500 al mes hasta diciembre» y «Ya lo pagué ✓». «Una sola vez» pasa a «Ya pagados». A favor: simple, no cambia la matemática, resuelve el ✓. En contra: no sabe cuánto llevás (no contesta «el estado de ese ahorro»), y monto ÷ 12 sigue quedándose corto para quien empieza tarde. Esfuerzo: pequeño (unas 10 claves).
- **Opción C. La app supone que apartás y vos confirmás.** No se recomienda: puede mostrar plata apartada que no existe, justo la falsa seguridad que termina en tarjeta en diciembre.

Qué se puede agregar después, en orden de valor: (a) «Lo pago con el aguinaldo» para lo de diciembre (el aguinaldo se paga del 1 al 20 de diciembre, justo con el marchamo y los regalos; depende de la decisión de aguinaldo de 6e5 D); (b) recordatorio de calendario el día de pago, sin el monto («Apartá para el marchamo. Abrí Homecoming para ver cuánto»: el evento no cambia y el monto sí), y uno un mes antes del cobro; (c) «Lo pagué a tasa cero», que ofrece anotarlo en Deudas al 0 %; (d) sugerencias al agregar (marchamo en diciembre, entrada a clases en febrero, Día de la Madre en agosto, revisión técnica según el último dígito de la placa, a verificar en dekra.co.cr); (e) una línea sobre dónde guardar la plata («si podés, en un ahorro programado de tu banco o cooperativa»); (f) un logro «Lo pagaste sin deuda» (necesita sticker de Astra). Decisión aparte: tener plata apartada mientras una tarjeta cobra 36–51 % puede costar más que pagar el marchamo a tasa cero y mandar lo apartado a la tarjeta; la tasa cero trae sus propios riesgos (usa cupo; con un atraso vuelve la tasa normal).

### C. Textos nuevos (propuestos; se pueden cambiar)

- Paso 4: «¿Cuál deuda querés terminar primero?»; «Seguir con «{name}»»; «Bola de nieve», «Avalancha», «¿Qué es?», «Ves una deuda en cero antes», «Pagás menos intereses».
- Recomendación: «Te recomendamos la más cara primero. Te ahorra {amount} en intereses: unas {hours} horas de tu trabajo. Eso es una semana de trabajo (40 horas) o más.»; «Con la más cara primero ahorrarías {amount}, unas {hours} horas de trabajo: menos de una semana (40 horas). Por eso te recomendamos la más pequeña primero: ves una deuda en cero antes, y eso ayuda a seguir con el plan.»; «La diferencia en intereses es mínima ({amount}): menos de una hora de trabajo. Te recomendamos la más pequeña primero: ves una deuda en cero antes.»; «Con tus deudas, la más pequeña primero también sale más barata: pagás {amount} menos de intereses (unas {hours} horas). Te la recomendamos.»
- Hojas: «Pagás el mínimo en todas. Lo que queda de tu pago del mes va a la más pequeña: la que tiene menos por pagar. Ejemplo: debés ₡90,000 en una tarjeta y ₡800,000 en un préstamo. Primero terminás la tarjeta. Cuando queda en cero, lo que le pagabas pasa al préstamo. A favor: ves una deuda en cero pronto. En contra: puede costar un poco más de intereses.»; «Pagás el mínimo en todas. Lo que queda de tu pago del mes va a la de tasa más alta: la que cobra más intereses por cada colón. No siempre es la más grande. Ejemplo: tarjeta al 36 % y préstamo al 18 %. Por cada ₡1,000 que debés, la tarjeta cobra el doble. Va primero. A favor: pagás menos intereses. En contra: la primera puede tardar más en caer.»; «Con tus deudas, este camino empieza por {name}.»; «Cómo recomendamos: si la más cara primero te ahorra una semana de trabajo (40 horas) o más en intereses, te la recomendamos. Si ahorra menos, te recomendamos la más pequeña primero: ver una deuda en cero pronto ayuda a seguir.»; «Entendido»; «¿Qué es cada camino?».
- Tu plan: «Primero {name}, la más cara ({apr}% al año): la que cobra más intereses por cada colón que debés.»; «Con tus deudas, los dos caminos cuestan casi lo mismo: menos de una hora de trabajo de diferencia.» (antes «Con este plan los dos órdenes cuestan casi lo mismo. Elegí el que te motive.»)
- Pago al mes (paso 2): «¿Cuánto podés pagar al mes, en total, a tus deudas?»; «Lo menos es {mins}: lo que suman los pagos mínimos de tus deudas. Si ponés más, la diferencia va a una sola deuda a la vez y terminás antes.»; filas «Pagos mínimos / Más que los mínimos / Total al mes»; «{extra} más que los mínimos. Eso es lo que acorta el camino.»; «Justo los mínimos. Está bien para empezar; si algún mes podés poner más, terminás antes.»; «Tiene que ser al menos {mins} para cubrir los pagos mínimos.» (rojo, bloquea); «Ojo: este mes los intereses (y las pólizas) son unos {interest}. Si pagás eso o menos, la deuda no baja.» (antes decía «crece», falso cuando es igual).
- Ahorro (paso 3): desglose en filas «Te llega al mes / Lo básico / Pago a deudas / Ahorro / Gastos del año / Te queda» o «No alcanza por», en tinta (no rojo); «Te quedan {free} al mes para todo lo demás.»; si no alcanza, según el caso: «Con estos números, la plata del mes no alcanza por {gap}. Para que alcance, podés apartar hasta {max} al mes.» con el botón «Apartar {max}»; «Aun sin ahorro, la plata del mes no alcanza por {gap}. Podés volver al paso 2 y pagar hasta {maxpay} a tus deudas. Cero de ahorro está bien por ahora.»; «Aun pagando solo los mínimos y sin ahorro, la plata del mes no alcanza por {gap}. Revisá tus gastos básicos, y hablá con el banco antes de atrasarte: casi siempre quedan más opciones.»
- Paso 4: «A todas les pagás el mínimo. Los otros {amount} de tu pago del mes van a una sola deuda. Cuando esa queda en cero, lo que le pagabas pasa a la siguiente. Los dos caminos funcionan así; lo que cambia es cuál va primero.» (y la versión sin monto cuando se paga justo el mínimo).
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

### E. Arreglos de la revisión adversarial de v7.27 (v7.28)

Cada hallazgo lo reprodujo un segundo revisor que intentaba refutarlo.

- **Historial de los ejemplos:** los pagos de los 4 meses anteriores se arman hacia adelante, mes a mes, con los saldos de ese mes (antes se repetía el mismo pago 5 veces sin bajar el saldo, y una deuda de ₡95,000 salía pagada cinco veces). Los saldos del escenario son los de hace 4 meses; una deuda pequeña puede quedar pagada en el ejemplo. Un pago nunca baja más de lo que se debía.
- **Horas de cada deuda, una sola cuenta:** las horas de cada deuda se reparten por resto mayor sobre el total, y esa misma cifra sale en «Tus deudas», en el historial de la deuda y en «Debés en total». Antes, la misma deuda podía decir 764 h en una y 763 h en otra, y las filas no sumaban el total de arriba.
- **Paso 4, selección que no queda vieja:** mientras la persona no toque un cuadro, la selección sigue a la recomendación (si vuelve al paso 2 y cambia el pago, la selección cambia con la etiqueta). Después de tocar, se respeta lo que tocó.
- **Día de pago real:** «hasta el {día}» (Hoy, el recibo y la tarjeta de «Ya pagaste todo») usa el día en que termina el período: con día de pago 31, en setiembre dice «hasta el 30»; con 30, en febrero dice «hasta el 28».
- **Día de vencimiento real (v7.51, R2-04):** «vence el {día}» (Hoy: «Lo que sigue» y la lista del mes; Deudas: «Cuánto va a cada deuda») se acota igual que el día de pago: con día 31, en setiembre dice «vence el 30» y en febrero «vence el 28» (el 29 en año bisiesto). El dato guardado no cambia: en Deudas, en la hoja de la deuda y en «Cambiar» sigue diciendo 31, y el calendario ya ponía el recordatorio el último día real del mes.
- **«Otras N» en el anillo:** su % es la suma de los % de sus filas (antes se redondeaba aparte y podía no cuadrar).
- **Ejemplos sin borrar datos por error (grave):** la lista de escenarios seguía en Ajustes después de que la persona convertía el ejemplo en sus datos (quitaba las deudas de ejemplo y anotaba las suyas), y un toque lo reemplazaba todo sin preguntar. Ahora, al cargar un ejemplo la app guarda una huella de los datos; si desde entonces cambió algo (deudas, pagos, pago al mes, salario, ahorro, gastos), antes de cargar otro pregunta: «Esto reemplaza todo lo que tenés ahora (deudas, pagos, ahorro y gastos del año) por el ejemplo «{name}». No se puede deshacer.» con «Cargar el ejemplo» y «Cancelar». Si no cambió nada, carga directo. El nombre, el idioma y el tema se conservan al cargar un ejemplo.
- **«Otras N» con nombre:** con más de 6 deudas, debajo del anillo sale una línea con el puntito gris: «Otras {count} · {pct} de lo que debés». Si juntas suman menos de 1 %, dice «menos de 1%»; nunca «0%» para plata que se debe (si el reparto les dejó 0 pero juntas pasan de 1 %, dice «1%»).
- **La hoja de cada camino no contradice a Tu plan:** fuera de Armá tu plan, «Con tus deudas, este camino empieza por {name}» usa, para el camino actual, la misma meta del mes que Tu plan; para el otro camino, el cálculo con los saldos del inicio del mes.
- **Teclado:** los cuadros del paso 4 se eligen con Espacio o Enter (antes de v7.27 eran botones); las tarjetas «Hasta que te paguen» y «Debés en total» se alcanzan con el teclado y se anuncian como botones.
- **`herramientas/noche_papel.py` se puede correr dos veces:** si el papel ya está blanco, no lo vuelve a mezclar (antes, cada corrida aclaraba otra vez el borde); revisa el mapa de la app antes de escribir cualquier archivo.
- **Filas del anillo sin dos % que se confundan** (de la revisión crítica del gráfico): «{pct} de lo que debés · tasa {apr}% al año · {hours} h de trabajo»; si no se sabía la tasa, «tasa {apr}% al año (el máximo legal)», como ya dice la app en otra pantalla, en vez de «supuesta»; y la frase de arriba, «La más grande: {name}, con el {pct} de lo que debés.».

## 6e8. Pedidos del 2026-09-28, segunda ronda (v7.29)

Wilmer probó v7.28 en su iPhone y mandó 26 puntos. Regla que los une: **cohesión**. Lo mismo se ve y se comporta igual en toda la app, y después de cambiar algo uno vuelve a donde estaba.

### A. Se construye ahora (tanda 1)

- **Volver a donde estabas (puntos 2, 3, 11, 13):** una hoja que se abre desde otra hoja, al guardar, al cerrar con la X, al arrastrarla hacia abajo o con «atrás», vuelve a la hoja de donde vino, con los números al día. Cambiar de pestaña, borrar todo, restaurar un respaldo, cargar un ejemplo o abrir el recorrido cierran todas las hojas. El gesto de atrás cuenta cada hoja de la pila (6e7 A).
- **«Cambiar» lleva al campo exacto (puntos 1 y 4):** en el recibo de «Hasta que te paguen», «Te llega al mes» abre Ajustes con el cursor en el salario; «Ahorro», con el cursor en lo que apartás al mes. Antes abría Ajustes arriba, en tu nombre. «Lo básico» y «Pago a deudas» abren sus hojas. Al guardar, en todos los casos, se vuelve al recibo.
- **Una sola hoja para cada deuda (puntos 9, 11, 13):** tocar una deuda en cualquier parte (Tus deudas, Tu plan, Pagos de este mes, Debés en total, historial de Progreso) abre la misma hoja: arriba «Tu deuda», el nombre y «Hoy todavía debés…»; un cuadro «Sus datos» (saldo, tasa al año, pago mínimo, día de pago y, en préstamos, póliza) con el botón «Cambiar», que abre el formulario de la deuda y, al guardar, vuelve a esta hoja; debajo, «Historial de pagos» con los totales y cada pago, como antes. Desde «Debés en total», al cerrar la hoja de la deuda se vuelve al anillo y la tabla. «Agregar deuda» sigue abriendo el formulario vacío.
- **Recibo más claro (puntos 5 y 6):** «Te quedan hasta el {día}» (antes «Te queda»). La nota honesta nombra el número y dice qué hacer: «Este número sale de lo que anotaste, no de tu banco. Si lo básico te sale más caro, te va a quedar menos de {amount}. Tocá «Cambiar» en «Lo básico» para corregirlo.» (si no alcanza: «…te va a faltar más de {amount}.»)
- **«Debés en total» (punto 8):** la frase debajo del anillo va alineada a la izquierda, como la tabla.
- **Recorrido en pantallas anchas (punto 20):** el dibujo de la tarjeta del recorrido tenía tamaño solo si era SVG; desde que el arte es imagen, salía gigante en la esquina. Queda del tamaño de siempre. (El recorrido nuevo, punto 21, va en B.)
- **Tarrito lleno de noche (punto 15):** la boca se pierde entre las monedas. La cara (lentes, nariz y boca) lleva un borde del color de las monedas para separarla de las rayas de abajo. No se dibuja nada nuevo: es el mismo trazo con un borde.
- **«Pagar» en la recomendación (punto 23):** «Te recomendamos pagar primero la más cara.» / «…pagar primero la más pequeña…» en todas las frases de recomendación del paso 4 y en la hoja de cada camino.
- **A qué deuda se suma el pago (punto 25):** «Ahí su pago de {min} se suma al de **{next}**.», con el nombre de la deuda que sigue según el camino elegido.

### B. Tanda 2 (se construye ahora)

- **Cohesión, reglas (punto 19):** (1) una cosa, una hoja: cada deuda, cada gasto del año y cada sticker, ganado o no, abre siempre su misma hoja; (2) «Cambiar» va al campo exacto; (3) guardar, cerrar o atrás vuelven a la hoja anterior, con un máximo de tres hojas en cadena y sin ciclos; (4) si se ve igual, se porta igual: toda fila que se toca lleva «›»; (5) el texto promete lo que pasa. Arreglos que salen de aplicarlas: se quita «Ver sus pagos» del formulario de una deuda (hacía un ciclo; la hoja de la deuda ya trae el historial); el próximo paso «Revisá una tasa» abre el formulario con el cursor en la tasa; el nombre en «Pagos de este mes» lleva «›»; en el recibo, «Gastos del año» lleva a Ahorro con esa tarjeta a la vista.
- **Stickers que faltan (punto 18):** la cajita vacía también se toca y abre la hoja de cerca: la cajita grande «homecoming No. NN», el nombre, la pista y cuánto falta (en las sorpresas, «Sorpresa / Se revela cuando pasa.»). Lector de pantalla: «Ver cómo se gana «{name}»».
- **Gastos del año, una hoja como la de las deudas (punto 17; opción B de 6e7 B2, que no cambia la matemática salvo lo pagado de una sola vez):** tocar un gasto abre «Gasto del año»: el nombre, cuándo se paga («Se paga en diciembre: faltan 3 meses.» o «Se paga este mes.»), un cuadro «Sus datos» (monto, mes, cada cuánto, apartá al mes) con «Cambiar», la línea honesta «Si empezás hoy de cero, necesitás {amount} al mes hasta {month}.» y el botón «Ya lo pagué». En el formulario se elige «Cada año» o «Una sola vez» (dos opciones, no interruptor). Un gasto de una sola vez pagado queda con «Pagado ✓ el {date}. Ya no hace falta apartar para este gasto.», deja de sumar en «Apartá al mes» y en «Hasta que te paguen», y en la lista dice «Pagado ✓». Uno de cada año pagado dice «Pagado ✓ el {date}. Desde {month} se empieza a apartar para el próximo.» hasta que pasa su mes. «Todavía no lo pagué» deshace. El sobre con lo apartado (opción A) sigue pendiente.
- **«¿Y si…?» con plata de una sola vez (punto 12):** el motor ya pasaba lo que sobra a la siguiente deuda; lo que no cambiaba era la frase. Ahora, si la plata alcanza para dejar en cero la primera: «Con **{need}**, {name} queda pagada. Los otros **{rest}** van a **{next}**. Terminás **{months}** antes y te ahorrás **{interest}** de intereses ({hours} horas).» y debajo qué hacer: «Si te cae esa plata, anotala con «Me cayó plata extra» en dos veces: **{need}** a {name} y **{rest}** a {next}.» Si alcanza para todas: «Con **{need}** quedan pagadas todas tus deudas. Los otros **{rest}** son tuyos: ponelos en tu ahorro.» {need} sale del mismo motor (lo que esa deuda necesita además de su pago del mes). Si el final no cambia, se dice igual cuánto se ahorra en intereses. El botón pasa a «Si me cae plata extra» y el campo a «¿Cuánto? (una sola vez)».
- **Puerta de noche (punto 12):** la puerta de «¿Y si…?» es blanca de noche, como de día (mismo método que el papel, 6e7 A).
- **Ahorro de emergencia sin frustrar (punto 14):** la meta va por escalones: una semana de lo básico (lo básico × 12 ÷ 52, que cuadra con las 173 horas; decisión de producto), un mes, dos meses, tres meses. Se muestra siempre el siguiente escalón, no los tres meses: «Tu siguiente paso: **{step}** ({goal}).». Paso 3 de Armá tu plan: «Un ahorro de emergencia evita que un imprevisto se vuelva deuda nueva. Empezá con poco. Primer paso: una semana de gastos básicos. Después, un mes. Cero también vale por ahora.». Debajo de la barra: «Te faltan **{missing}** para el siguiente paso. Guardando **{monthly}** al mes, llegás en {when}.» (sin aporte al mes: «…Cuando te paguen, apartá lo que puedas.»); al llegar a una semana, el aviso «¡Ya tenés una semana de lo básico guardada! Siguiente paso: un mes.». Sin ahorro: «Todavía no tenés ahorro de emergencia. Empezá con lo que puedas: cualquier monto cuenta.».
- **Monedas que rebosan (punto 22):** son las mismas monedas del tarrito (su mismo trazo), con el relleno de moneda y el signo ¢ en el centro para que no parezcan huevos (decisión de Wilmer, v7.31: ¢ solo en estas monedas del tarrito; los montos de la app siguen con ₡). El ¢ es un carácter de texto, no un dibujo nuevo.
- **Primera en caer distinta (punto 24):** un sexto ejemplo, «Dos caminos distintos»: con la más pequeña primero cae primero el préstamo del celular; con la más cara, la tarjeta. Y en Tu plan, debajo de la comparación: «La primera en quedar en cero: si pagás primero la más pequeña, **{a}** en {m1}. Si pagás primero la más cara, **{b}** en {m2}.» o, si es la misma, «Con los dos caminos, la primera en quedar en cero es **{name}**: en {m1} si pagás primero la más pequeña, en {m2} si pagás primero la más cara.»
- **Nombres de la siguiente deuda (punto 25, más):** Tu plan: «…y libera **{min}** al mes para **{next}**.». Si en el paso 5 no queda otra deuda después, sale la frase de una sola deuda.
- **«Pagar» también en «Cómo recomendamos» (punto 23).**
- **Frases que rotan (punto 26):** la tarjeta «Un consejo, ya que hay espacio» pasa a rotar entre al menos 50 frases de tres tipos, cada uno con su título: consejo, «¿Sabías que…?» (solo datos verificados, con su fuente en el spec) y «Para vos» (ánimo sin prometer resultados ni culpar). Cambia una vez por día. Lista en 6e8 D.
- **Recorrido nuevo (punto 21):** «como la niña Pochita» (la maestra paciente): 4 tarjetas en Hoy, una sola vez al entrar (tu deuda en horas; «Ya pagué»; «Hasta que te paguen»; tu plan está en Deudas) y 2 consejos la primera vez que se abre cada otra pestaña. La tarjeta nunca tapa las pestañas ni lo iluminado, no lleva dibujo, el fondo se oscurece un poco y solo queda iluminado lo que dice el texto. Debajo de la entrada de cada pestaña, «¿Cómo funciona esta pantalla?». En Ajustes, «Ver el recorrido otra vez». «Saltar» cierra los consejos de esa pantalla. Nunca se pide tocar algo que cambie datos reales. Textos en 6e8 C.
- **Arte nuevo (puntos 7, 10, 16):** prompts listos en `arte/prompts/arte-v729.md` (tendedero para «deuda por deuda», dominó para bola de nieve, goteras para avalancha, chanchito con un perezoso). No se integran hasta que Wilmer los genere y apruebe. Falta además una herramienta que haga la noche de una pieza nueva desde cero.


### E. Arreglos de la revisión adversarial de v7.29

Cuatro revisores (matemática, atrás y hojas, interfaz, apego al spec), cada hallazgo reproducido por un segundo revisor: 10 confirmados (8 distintos), 1 rechazado (a quien ya usaba la app no le salen solos los consejos por pestaña: así lo decide 6e7; se ven con «Ver el recorrido otra vez»).
- **«Borrar todo» desde una hoja abierta encima de otra** volvía a abrir la de abajo sobre la bienvenida. Ahora cierra todas.
- **«¿Y si…?», cuánto necesita cada deuda:** si ya se pagó este mes, solo su saldo; si no, su saldo más los intereses del mes menos lo que el plan le da este mes. Así, anotar lo que dice con «Me cayó plata extra» la deja en cero. Si alcanza para todas las que todavía tienen algo por pagar, sale «quedan pagadas todas tus deudas».
- **El recorrido nunca tapa lo iluminado ni deja tocar debajo:** la tarjeta va arriba y la página baja para dejar lo iluminado justo debajo; si no se puede bajar más, la tarjeta va abajo, sobre las pestañas; la ventana nunca queda debajo de la tarjeta; en lo muy alto se ilumina una parte (el monto del plan, la barra del ahorro, el tarrito). Abrir una hoja o una confirmación termina el recorrido. Medido a 320, 360 y 390 px.
- **El historial no mueve la página:** al cerrar algo, el navegador ya no vuelve a una posición vieja de la página.
- **Hoja anterior que ya no existe** (por ejemplo, «Debés en total» cuando ya no quedan deudas): se sigue hacia atrás y, si no queda ninguna, se cierra todo.
- Textos de este spec alineados con los de la app (paso 3, nota del recibo, «en dos veces», «si pagás primero…») y la semana del ahorro con × 12 ÷ 52.

### F. Segunda verificación de lo sensible (v7.30)

Dos revisores independientes volvieron a probar lo de plata y datos. Datos (borrar todo, ejemplos, quitar deuda, gastos del año, respaldo): sin hallazgos. «¿Y si…?»: 120 casos por variante siguiendo la instrucción con «Me cayó plata extra» y los pagos del mes; donde hay una deuda que queda pagada y resto para la siguiente, todo cuadra. Tres casos no:
- **Monto exacto para una o más deudas (sin resto):** salía «Esa plata va a…» sin decir que queda pagada, y anotarlo todo en una deuda perdía la diferencia. Ahora: «Con **{need}**, **{name}** queda pagada.» o «Con **{need}** quedan pagadas **{names}**.», más lo que se gana.
- **Dos o más deudas pagadas o todas:** no decía cuánto a cada una. Ahora la instrucción las enumera: «Si te cae esa plata, anotala con «Me cayó plata extra» así: ₡A a X, ₡B a Y y ₡C a Z.» (cada parte en la hoja, una vez por deuda).
- **Monto exacto para todas:** decía «Los otros ₡0 son tuyos». Ahora: «Con **{need}** quedan pagadas todas tus deudas.»
- **«Me cayó plata extra» ya no pierde plata en silencio:** si el monto es mayor que lo que debe esa deuda, no se guarda y dice «{name} debe {balance}. Anotá {balance} aquí y los otros {rest} en otra deuda.»
Sin cambiar: el cálculo supone que los intereses del mes se cuentan sobre el saldo antes de la plata de más (como el estado de cuenta ya cerrado); si el banco los cobra sobre el saldo nuevo, puede sobrar un poco de saldo. Decisión de Wilmer si importa.

### G. Arte nuevo y ejemplos siempre a mano (v7.32, aprobado por Wilmer, 2026-09-28)

- **Cuatro piezas nuevas (generadas en ChatGPT, aprobadas por Wilmer):** `tendedero` (tendedero con cuatro prendas de menor a mayor) en la hoja «Lo que debés, deuda por deuda»; `calc` (calculadora índigo con monedas, sin números) en la hoja de «Avalancha / La más cara primero»; `domino` (cuatro fichas crecientes, la pequeña cae) en la hoja de «Bola de nieve / La más pequeña primero»; `piggy` se reemplaza por la versión con un cuadro personalizado de Wilmer (foto del perezoso con el chanchito). `hourglass` sigue en la tarjeta «Debés en total» y `scale` en Tu plan y en el paso 5. El dominó queda mientras se prueban alternativas (bolinchas o piedras en la quebrada, prompts en el chat del 2026-09-28).
- **Archivos:** resolución completa en `arte/aprobadas/4-nuevas-v732/` (día y noche). En la app, mapa `WEBP`, 1200×900 webp como las demás; se borran los restos invisibles del recorte (opacidad < 13 de 255).
- **Noche de una pieza nueva:** `herramientas/noche_nueva.py`. No dibuja: cada píxel se lee como mezcla de dos colores de la paleta y cada color pasa a su valor de noche, medido en las noches aprobadas (tinta → crema #F6F1E7, índigo → #2D52B6, albaricoque y durazno casi iguales, papel igual, celeste → pizarra #31405E). Por pieza: el celeste de la ropa del tendedero queda celeste (es ropa); las teclas de la calculadora pasan a pizarra. En el chanchito, el cuerpo conserva la tinta de día (método de `noche_chanchito.py`) y el cuadro con la foto queda como de día (es un objeto físico, como el papel).
- **Ejemplos para probar (pedido de Wilmer):** «Datos de ejemplo» en Ajustes se ve siempre, no solo con datos de ejemplo (reemplaza la regla de 6e7). Con datos propios, la nota dice: «Para probar la app con otros casos. Cargar un ejemplo reemplaza tus datos: antes tocá «Descargar respaldo», más abajo, y con «Restaurar un respaldo» volvés a lo tuyo.» Cargar un ejemplo sobre datos propios siempre pregunta antes (como ya pasaba con un ejemplo cambiado).

### C. Textos del recorrido nuevo (v7.29)

Hoy (una sola vez al entrar; se ilumina lo que dice cada tarjeta):
1. Tu deuda en horas (#hoursCard): «Tu deuda, en horas» — «Es lo que debés, contado en horas de tu trabajo. Cada pago trae horas de vuelta a casa.»
2. El botón «Ya pagué» (o «Pagos de este mes» si no hay nada pendiente): «Cuando pagués, tocá aquí» — «¿Hiciste el pago en el banco? Tocá «Ya pagué». Así baja tu deuda aquí.»
3. «Hasta que te paguen»: «Es un cálculo: lo que te queda de tu salario hasta el día de pago. Tocalo para ver de dónde sale.» (sin gastos básicos: «Anotá tus gastos básicos y te decimos cuánto te queda hasta el día de pago.»)
4. La pestaña Deudas: «Tu plan está en Deudas» — «Abajo están las 4 pantallas. En «Deudas» ves a cuál le toca primero y cuándo terminás.»

Deudas: «Tu plan» — «Cuánto pagás al mes y el mes en que terminás, si seguís así.»; con 2 o más deudas, la línea del orden: «A cuál le toca primero» — «Todas reciben su mínimo. Lo demás de tu pago a deudas va a esta. Cuando termina, a la siguiente.»; con una: «¿Y si…?»: «Probá sin miedo» — «Mirá qué pasa si te sube el salario o tenés un gasto sorpresa. No se guarda nada.»
Ahorro: «Tu colchón para imprevistos» — «Juntá lo básico de una semana, después de un mes, de dos y de tres. Poco a poco.»; «Agregué» y «Usé»: «Cuando ahorrés o lo usés» — «Tocá «Agregué» o «Usé» y anotalo. Usar el ahorro no es fallar: para eso está.»
Progreso: «Tu tarrito» — «Se llena con las horas que traés de vuelta, hacia tu siguiente logro. Cada logro trae un sticker.»; «Deshacer el último pago» (si hay pagos): «Si te equivocaste» — «Tocá «Deshacer el último pago». El saldo vuelve a como estaba.»; si no hay pagos, el álbum: «Tu álbum» — «Cada logro trae un sticker. Tocá una cajita para ver cómo se gana.»
Contador «{n} de {total}», «Saltar», «Siguiente», «Listo»; enlace «¿Cómo funciona esta pantalla?»; en Ajustes «Ver el recorrido otra vez». Durante el recorrido los avisos esperan a que termine. Terminar o saltar el de Hoy deja pendientes los consejos de las otras pestañas (también al verlo otra vez desde Ajustes).

### D. Las 56 frases (v7.29)

Una por día, con la fecha de aquí. Títulos: consejo «Un consejo, ya que hay espacio»; «¿Sabías que…?»; para vos «Esto es para vos». Revisar `tip05` (topes) y `tip46` (marchamo) cada año. Fuentes: F1 MTSS, folleto «El Aguinaldo en la Empresa Privada» (leído; solo empresa privada); F2 SUGEF, «Preguntas frecuentes sobre el CIC», 2023 (leído); F4 Delfino.cr, topes de usura del segundo semestre 2026, cita al BCCR (leído); F5 Delfino.cr, estudio de tarjetas del MEIC, 2025 (leído); F6 La República, encuesta de la OCF, 2026 (leído; revisar el enlace); F7 La República, marchamo 2026, cita al INS (leído); F0 cálculo propio.

- `tip01` (consejo): Los intereses y las pólizas no bajan tu deuda. Revisá el comprobante y anotá solo lo que fue al capital.
- `tip02` (¿Sabías que…?): En empresa privada, el aguinaldo es lo que ganaste de diciembre a noviembre, dividido entre 12. — fuente F1
- `tip03` (para vos): Si nadie te lo ha dicho hoy: qué bueno que estás aquí.
- `tip04` (consejo): Si este mes te sobra plata, ponela en la deuda que va primero en tu plan. Así se termina antes.
- `tip05` (¿Sabías que…?): El tope legal de intereses, de julio a diciembre de 2026, es 36,48 % en colones y 30,11 % en dólares. — fuente F4
- `tip06` (para vos): Tu valor como persona no depende de lo que debés.
- `tip07` (consejo): Un mes de gastos básicos ahorrado evita que un imprevisto se vuelva deuda nueva.
- `tip08` (¿Sabías que…?): El CIC de la SUGEF muestra tu historial de pagos de los últimos cuatro años. — fuente F2
- `tip09` (consejo): Hablar con el banco antes de atrasarte casi siempre deja más opciones que después.
- `tip10` (para vos): Sos importante en este mundo. Con deuda o sin deuda.
- `tip11` (¿Sabías que…?): Un mes de trabajo de 40 horas por semana tiene unas 173 horas. Así calcula esta app tus horas de vida. — fuente F0
- `tip12` (consejo): Dividí el marchamo entre los meses que faltan: apartado mes a mes pesa menos.
- `tip13` (¿Sabías que…?): En empresa privada, el aguinaldo se paga en los primeros 20 días de diciembre. — fuente F1
- `tip14` (para vos): Acabás de hacer un pago. Eso es cuidarte, aunque no se sienta así.
- `tip15` (consejo): Anotá el pago el mismo día que lo hacés. Son dos minutos y no se te olvida.
- `tip16` (¿Sabías que…?): El tope legal de intereses también aplica a las tarjetas de crédito. — fuente F4
- `tip17` (consejo): Cuando pagués más que la cuota, pedí que vaya al capital. Si no, a veces se usa para cuotas futuras.
- `tip18` (para vos): No tenés que hacerlo perfecto. Solo seguir, un pago a la vez.
- `tip19` (consejo): Antes de adelantar pagos a un préstamo, preguntá si cobran comisión por pagar antes.
- `tip20` (¿Sabías que…?): La SUGEF no decide quién recibe un préstamo. Cada banco o cooperativa decide con sus propias reglas. — fuente F2
- `tip21` (para vos): Si este mes fue difícil, está bien. El plan se puede ajustar.
- `tip22` (consejo): Si te ofrecen juntar tus deudas en un préstamo, compará cuánto vas a pagar en total, no solo la cuota.
- `tip23` (¿Sabías que…?): Con 36 % de interés al año, cada ₡100 000 de deuda generan cerca de ₡3 000 de intereses al mes. — fuente F0
- `tip24` (consejo): Si alguien te llama y te pide la clave o el código del banco, colgá. Después llamá vos al banco.
- `tip25` (para vos): Pedir ayuda no es fracasar. Es parte del camino.
- `tip26` (¿Sabías que…?): En empresa privada, al aguinaldo no se le rebajan cargas sociales. Solo se le puede rebajar la pensión alimentaria. — fuente F1
- `tip27` (consejo): Antes de firmar como fiador, pensalo bien: si la otra persona no paga, te pueden cobrar a vos.
- `tip28` (¿Sabías que…?): En una encuesta de 2026, solo la mitad de las personas dijo que ahorra todos los meses. No sos la única. — fuente F6
- `tip29` (para vos): Mirar tus deudas de frente es valiente.
- `tip30` (consejo): Guardá los comprobantes de pago hasta que la deuda esté en cero. Una foto sirve.
- `tip31` (¿Sabías que…?): Podés pedir tu reporte del CIC en cualquier banco o cooperativa supervisada por la SUGEF. — fuente F2
- `tip32` (consejo): Revisá el estado de cuenta de la tarjeta cada mes. Si ves un cobro que no reconocés, reclamalo pronto.
- `tip33` (para vos): Tener deudas es una situación. No dice quién sos.
- `tip34` (¿Sabías que…?): El MEIC publica cada seis meses una comparación de tasas y comisiones de tarjetas. Sirve para comparar la tuya. — fuente F5
- `tip35` (consejo): Si pagás solo el mínimo de la tarjeta, la deuda baja muy despacio. Cualquier monto de más ayuda.
- `tip36` (para vos): Hoy avanzaste. Ahora podés descansar un rato de pensar en plata.
- `tip37` (consejo): Apartá el ahorro el mismo día que te pagan, antes de gastar. Aunque sea poco.
- `tip38` (¿Sabías que…?): Si dejás una empresa privada antes de diciembre, igual te toca el aguinaldo de los meses trabajados. — fuente F1
- `tip39` (consejo): Anotá los gastos que llegan una vez al año, como el marchamo o los útiles. Así no te sorprenden.
- `tip40` (para vos): Tu esfuerzo cuenta, aunque el número baje despacio.
- `tip41` (¿Sabías que…?): El Banco Central actualiza los topes de intereses dos veces al año: en enero y en julio. — fuente F4
- `tip42` (consejo): Cuando terminés una deuda, pasá lo que pagabas a la siguiente. Así el plan avanza más rápido.
- `tip43` (¿Sabías que…?): Si tu reporte del CIC tiene un error, se pide la corrección primero a la entidad que lo reportó. — fuente F2
- `tip44` (para vos): Nadie nace sabiendo de plata. Estás aprendiendo, y eso ya es mucho.
- `tip45` (consejo): Antes de una compra grande, esperá un día. Si mañana todavía la necesitás, ahí decidís.
- `tip46` (¿Sabías que…?): El marchamo se paga sin recargo hasta el 31 de diciembre. Después se suman multas. — fuente F7
- `tip47` (consejo): Pedí tu reporte del CIC una vez al año y revisá que cada deuda sea tuya. — fuente F2
- `tip48` (para vos): Celebrá este pago. No hace falta gastar: con respirar hondo alcanza.
- `tip49` (¿Sabías que…?): Si al salir de una empresa privada no te pagaron el aguinaldo, tenés un año para reclamarlo. — fuente F1
- `tip50` (consejo): Antes de que llegue el aguinaldo, decidí qué parte va a deudas, qué parte al ahorro y qué parte a disfrutar.
- `tip51` (para vos): Si hoy te pesa, es normal. Estás cargando mucho y aun así seguís.
- `tip52` (¿Sabías que…?): Con firma digital, podés ver tu reporte del CIC en la página de la SUGEF, sin ir al banco. — fuente F2
- `tip53` (consejo): Tené el ahorro en una cuenta aparte. Así no se gasta sin querer.
- `tip54` (¿Sabías que…?): Si una empresa privada no te paga el aguinaldo a tiempo, podés denunciarlo en la Inspección de Trabajo. — fuente F1
- `tip55` (consejo): Si una deuda te tiene sin dormir, escribí cuánto es y a quién. Verla en papel a veces pesa menos.
- `tip56` (para vos): Merecés tranquilidad con tu plata. Cada pago que hacés es un paso hacia eso.

## 6e9. Propuestas del 2026-09-28, tercera ronda (versión 2, corregida por la revisión adversarial; pendientes de aprobación de Wilmer, no se construye nada todavía)

Origen: feedback de personas reales sobre el paso 2 de Armá tu plan, y el pedido de Wilmer de una pestaña para presupuestar («regionalización, enfoque de la niña Pochita y ahorros, decirle a la gente qué hacer; sencillo, directo y eficiente; que se enganchen»). Investigación en `docs/investigacion/2026-09-28/`: seis informes (captura y OCR, métodos de presupuesto, enganche, contexto tico, paso 2, apps y precios), un escéptico por informe que intentó refutarlo, y dos críticos sobre la versión 1 de esta sección. Esta versión 2 corrige todo lo que ellos refutaron. Las «personas simuladas» de los agentes no son datos: solo sirven para saber qué preguntar a personas reales.

### A. Pago al mes: la app pregunta cuánto más, y la cuenta sale una sola vez (paso 2) — aprobado por Wilmer el 2026-09-28, construido en v7.33

**Diagnóstico.** Hoy el paso pregunta el total («¿Cuánto podés pagar al mes, en total…?») y muestra tres filas que cambian con cada tecla. La persona tiene que sumar en la cabeza los mínimos más lo que quiere agregar, y leer una resta que se mueve. Lo que pidió la gente: que la app pregunte solo lo que la persona decide (cuánto más) y que la cuenta completa aparezca una vez, al final.

**Paso 2 nuevo** (una pregunta; sin cuentas mientras se escribe):
- Eyebrow: «Paso 2 de 4 · Tu pago al mes».
- El dato, arriba y en grande: «Entre todas tus deudas, cada mes te toca pagar **{mins}**. Eso ya va en tu plan.» (versión 1 decía «piden… ya está contado»; «de contado» es un término de tarjeta en Costa Rica, y se cambió por prudencia).
- Pregunta: «¿Cuánto **más** podés pagar cada mes, además de esos {mins}?»
- Ayuda: «Lo que pongás de más va a una sola deuda a la vez, y así terminás antes. Si ahora no podés, poné 0: está bien para empezar.»
- Campo de monto y un botón pequeño «Nada por ahora» (escribe 0). En la prueba con 5 personas se mide cuántas lo tocan sin leer.
- Una sola línea debajo, que cambia al escribir (no es una cuenta), sacada del mismo motor (`simulate`), comparando contra pagar solo los mínimos (con lo liberado pasando a la siguiente deuda):
  - si termina antes: «Con eso terminás unos {n} antes que pagando solo {mins} al mes.» ({n} con `monthsLabel`);
  - si termina en la misma fecha: «Con eso pagás menos intereses, aunque terminás casi en la misma fecha.»;
  - con 0: «Pagando {mins} al mes, terminás en {m}.»;
  - **si el plan no termina nunca** (el motor dice que no, aunque el pago cubra justo los intereses de este mes): «Ojo: con eso la deuda no termina de bajar. Escribí por lo menos {need} aquí.» (v7.33: «aquí» en vez de «más al mes», para que no se lea como algo que se suma a lo escrito) {need} = lo mínimo con lo que el plan sí termina (se busca con el motor). El botón «Siguiente» sigue activo.
  - si lo escrito es igual o mayor que {mins}: «¿Escribiste el total? Aquí va solo lo que ponés además de {mins}.» (aviso suave, no bloquea).
- Se quita el error «Tiene que ser al menos {mins}…»: con esta pregunta el total nunca queda debajo de los mínimos.
- La palabra «extra» no aparece (queda solo en «Me cayó plata extra»).

**Dentro de la app.** El motor no cambia: `S.budget` sigue siendo el total (mínimos + lo de más), y la suma de los pagos del mes sigue siendo `S.budget` (§2). En Armá tu plan se guarda `wiz.more` y el total se calcula en cada paso: si la persona vuelve al paso 1 y agrega una deuda, lo de más se mantiene y el total sube. En Deudas, al agregar una deuda fuera del asistente, hoy el total se mantiene y lo de más baja sin aviso; **decide Wilmer** si se mantiene el total (y se avisa: «Tu pago al mes sigue en {budget}; ahora {more} son además de los mínimos.») o se mantiene lo de más. **Mientras decide (v7.33): se mantiene el total, como hoy, sin aviso.**

**La cuenta, una sola vez, en «Así arrancás» (paso 5):** tres filas antes de la lista por deuda: «Mínimos y cuotas {mins}» · «Lo que pusiste además {more}» · «Total al mes {budget}», con «Cambiar» en la fila del medio (vuelve al paso 2). En la lista por deuda, los préstamos dicen «cuota» y las tarjetas «mínimo».

**Paso 3 (ahorro) más corto:** mientras se escribe, una línea: «Te quedan {free} al mes para todo lo demás.» Si no alcanza, la frase de hoy, corregida para hablar igual que el paso 2: «…podés poner hasta {maxmore} además de los mínimos» ({maxmore} = lo que cabe menos los mínimos; antes decía un total, y en el campo nuevo se habría sumado dos veces). El recibo completo se ve en «Hasta que te paguen».

**Cuando una deuda queda en cero** (v7.33: por ahora se dice en «Cambiar mi pago» y en el paso 5; un aviso propio en Deudas queda para «Tu plata»): «{name} ya está en cero. Los {pay} que le pagabas ahora van a {next}. Seguís pagando lo mismo: {budget} al mes.» ({pay} = lo que recibía según el plan, `planPay`, no solo su mínimo; en el ejemplo, ₡140,000).

**«Cambiar mi pago» (Deudas) habla igual:** «Entre todas tus deudas te toca pagar {mins}. ¿Cuánto más podés pagar cada mes, además?», el campo trae lo de hoy (`S.budget − mínimos`, nunca negativo), y abajo «En total: {budget} al mes.» Si hay deudas en cero: «Incluye los {freed} que le pagabas a {name}, que ya está en cero. Si lo bajás, terminás más tarde.»

**La bienvenida no cambia:** ahí se pregunta cuánto pagás hoy, en total (es otra pregunta: lo que ya pasa). Armá tu plan pregunta lo que viene.

Con el ejemplo de siempre: «cada mes te toca pagar ₡435,500»; la persona escribe 84,500; en el paso 5: ₡435,500 + ₡84,500 = ₡520,000. Cuando la Tarjeta BAC queda en cero: «Los ₡140,000 que le pagabas ahora van a Préstamo Popular. Seguís pagando lo mismo: ₡520,000 al mes.»

Textos en inglés (misma estructura): «Across all your debts, you have to pay **{mins}** each month. That is already in your plan.» · «How much **more** can you pay each month, on top of that {mins}?» · «Whatever you add goes to one debt at a time, so you finish sooner. If you can't right now, enter 0: that is fine to start.» · «Nothing for now» · «With that you finish about {n} sooner than paying only {mins} a month.» · «Did you enter the total? Here goes only what you add on top of {mins}.» · «Minimums and installments» · «What you added on top» · «Total each month».

**Pruebas que cambian:** `wiztest.py`, `v725test.py`, `v727test.py` y `journey.py` escriben totales en el campo del paso 2; hay que reescribirlas con «además» (si no, siguen pasando pero prueban otra cosa). Pruebas nuevas: campo prellenado con `max(0, budget − mínimos)`, «Nada por ahora», el caso que no termina nunca con su {need}, agregar una deuda en el paso 1, y la frase de deuda en cero.

**Probar con 5 personas:** «¿Qué tenés que escribir aquí?» y, en el paso 5, «¿Qué quiere decir este número?». Si alguien escribe el total, se cambia la pregunta antes de construir lo demás.

Costo: 7–9 horas con las pruebas reescritas.

### B. «Tu plata» reemplaza a Ahorro (decidido por Wilmer, 2026-09-28)

**Construido en v7.34 (fase 1), con los valores por defecto que Wilmer aceptó (2026-09-28):** lo básico en un solo campo con ejemplos; al agregar una deuda en Deudas se mantiene el total; los logros de meses al día quedan como están; sin frase de préstamos por planilla; «por semana» = 7 × el «por día» del recibo, hacia abajo a miles. Detalles de esta versión: la fila «Apartá para imprevistos» dice «lo que puedas» si el aporte al mes está en 0; «Gastos del año» no aparece si no hay; el consejo es uno solo (el de la tarjeta si hay una tarjeta con saldo; si no, el del ahorro); el evento del día de pago va en el mismo archivo de recordatorios que ya existe; los consejos del recorrido de la pestaña usan la clave nueva `money`. **Simplificado por pedido de Wilmer (v7.34, captura del 2026-09-28: «demasiado texto, los fonts compiten»):** la tarjeta «Lo que te queda» lleva solo el número, una línea («Por semana: unos {week}, para lo que no está en lo básico.») y «Ver de dónde sale ›», con un solo tamaño de letra para la línea. El período, el «por día», la frase honesta y la de quincena quedan en el recibo que abre la tarjeta (la de quincena también en la pregunta del salario). Quedan para después: la comparación con vos (Progreso), la fase 2 y la fase 3, y la quincena completa. Plan de pruebas con personas para decidir la fase 2 y juntar lo de la fase 3: `docs/investigacion/PLAN-PRUEBAS-BETA.md`.

**Qué contesta:** «¿Cuánto me queda para lo que no está en lo básico, y qué hago cuando me pagan?». Actualiza el §1: la fila «Ahorro» pasa a «Tu plata». Retoma, en parte, dos cosas que el §1 dejó parqueadas («Dinero» como pestaña; la reflexión semanal vuelve solo en la fase 2).

**Nombre y lugar.** Cuatro pestañas; «Tu plata» («Money» en inglés) en el lugar de Ahorro, con el mismo ícono del chanchito para que quien buscaba Ahorro lo encuentre. Por dentro el id sigue siendo `savings`. El recorrido dice una vez: «Tu ahorro ahora está en Tu plata.» Los consejos de la pestaña se reescriben con otra clave (`S.tips.money`) para que los vea también quien ya vio los viejos. (Medido: «Presupuesto» no cabe en la barra a 320 px.)

**En qué se apoya, dicho con honestidad.** Ninguno de los métodos populares (50/30/20, base cero, kakeibo) tiene ensayos aleatorios en hogares. Con reglas de porcentaje, algunas personas que no llegan se rinden del todo (CFPB 2016, grupos focales); las reglas con cálculos no le sirven a mucha gente (FCA 2017). Las reglas simples dichas en el momento sí funcionaron mejor que enseñar contabilidad (Drexler, Fischer y Schoar 2014; Fernandes, Lynch y Netemeyer 2014). Apartar el ahorro funciona cuando es automático o bloqueado (Thaler y Benartzi 2004; Ashraf, Karlan y Yin 2006); la app no puede mover plata, así que lo más cerca es un recordatorio que llega el día que te pagan y nombra la meta (Karlan y otros 2016: +6 % de ahorro, +16 % cuando el recordatorio nombra la meta). El mes se vive desparejo (se gasta más cuando llega el salario: Stephens 2003; Shapiro 2005), pero **ningún estudio compara una cifra semanal con una mensual**: «por semana» es una apuesta que se prueba con 5 personas, preguntando también si el número semanal les hace gastar más (partir la plata en montos más frecuentes puede subir el gasto: De La Rosa y Tully 2022).

**Lo que muestra, de arriba abajo:**
1. **«Lo que te queda»** (el mismo número de Hoy y del recibo, `freeCash()`), con el período como ya lo dice el recibo: «Es para todo el mes: del {from} al {to}». Debajo, **«Por semana: unos {week}»**, con {week} = 7 × el «por día» del recibo, redondeado hacia abajo a miles (la gente anota su gasto del mes por debajo de lo real: Ülkümen, Thomas y Morwitz 2008; por eso se redondea hacia abajo). Y: «Es para lo que no está en lo básico: gustos, salidas, lo de vez en cuando. Es un cálculo: la app no ve lo que gastás.» Sin gastos básicos, no hay «por semana»: la misma frase de Hoy («Agregá tus gastos básicos para ver cuánto te queda»). Si no alcanza, la frase sin rojo que ya existe, sin «por semana».
2. **«Cuando te pagan, en este orden»** — «Un orden sencillo para que la plata alcance.» Filas, cada una con «›» a donde se hace:
   - «Lo básico: {essentials}» (guía; no se marca).
   - «Tus deudas: {budget}» → «Pagos de este mes». Su ✓ sale de lo ya anotado en ese mes (el mismo mes de «Pagos de este mes»), nunca se marca a mano.
   - «Apartá para imprevistos: {fund}» → «Agregué». Su ✓ sale de las entradas al ahorro del período. Debajo: «Apartalo en otra cuenta o en un bolsillo de tu banco. Si tu banco tiene ahorro automático, usalo.» (en el estudio de los sobres la plata estaba separada de verdad: Soman y Cheema 2011; en la app son números).
   - «Gastos del año: {yearly}» → sus tarjetas.
   - «Lo que te queda: unos {week} por semana.»
   Marcar o no marcar nunca cambia un número. No hay racha.
3. **Lo básico**: un solo campo, como hoy, con las partes como ejemplos en la ayuda: «Comida de la casa (súper, pulpería, feria) · Casa (alquiler) · Pasajes y gasolina · Recibos (luz, agua, internet, celular) · Salud, estudio y cuido.» Y: «Si la casa o algún préstamo ya están en Deudas, no los sumés aquí.» Y: «¿Y lo de vez en cuando? Si querés, sumalo a lo básico, o anotá los regalos de diciembre en los gastos del año.» (La gente se olvida de lo excepcional: Sussman y Alter 2012.) **Decide Wilmer** si además se ofrecen las partes una por una (una pregunta por pantalla; «Cambiar» abre las partes; si alguien cambia el total suelto, las partes se borran y se dice).
4. **Lo que hoy tiene Ahorro, igual y completo, debajo**: el ahorro de emergencia (chanchito, escalones, «Agregué», «Usé», historial), los gastos del año y el aguinaldo. Los enlaces que hoy van a la pestaña Ahorro (paso «Empezá tu ahorro», «Gastos del año» del recibo) van a Tu plata, a la tarjeta que corresponde.
5. **Un consejo por vez, en su momento**: «Lo pequeño, con SINPE, débito o efectivo. La tarjeta de crédito no es para el día a día.» (solo si hay una tarjeta con saldo; es una adaptación sin probar de una regla de efectivo que bajó 2 % el saldo de quienes arrastraban deuda: Urban Institute 2020). «Este ahorro es para usarlo cuando algo se rompe o alguien se enferma. Usarlo no es fallar; es para eso.» (la gente se endeuda caro antes que tocar un ahorro con destino: Sussman y O'Brien 2016; por eso **no** se le pone nombre al ahorro de imprevistos).

**Quincena y otros días de pago.** El art. 168 del Código de Trabajo no deja pagar por mes a quien hace trabajo manual (lo máximo es una quincena); el sector público cobra por mes con adelanto quincenal (Ley 9635; sin verificar en la fuente); también existe el pago semanal; y el 38,2 % de las personas ocupadas tiene empleo informal (INEC, primer trimestre de 2026). No hay dato publicado de cuántos cobran por quincena. **En la beta** (sin cambiar la matemática): en la pregunta del salario, «Si te pagan por quincena, sumá las dos. Si lo que te entra cambia, poné lo de un mes flojo. Si tenés negocio, poné lo que sacás para la casa.»; en Tu plata, «Este número es para todo el mes; si te pagan por quincena, lo de cada pago tiene que durarte hasta el siguiente.»; la encuesta pregunta cada cuánto le pagan. «Por semana» no depende de cuántas veces te pagan. **Después de la beta**: «¿Cada cuánto te pagan?» (cada mes, cada quincena, cada semana, por mes con adelanto) y cuánto llega en cada pago (no «la mitad»); cambia `paydays()`, el recibo y `mathcheck.py`. **Decide Wilmer**: una frase para préstamos que se rebajan por planilla (asociación, cooperativa, Banco Popular), para no contarlos dos veces con el salario neto.

**Calendario tico (reglas, no fechas fijas, para que no envejezcan):** aguinaldo en diciembre, a más tardar el 20 (a los pensionados de la CCSS les llega con la pensión de fines de noviembre); salario escolar en enero (sector público); marchamo del 2 de noviembre al 31 de diciembre; revisión técnica (Riteve) según el último número de la placa; entrada a clases en febrero. SINPE Móvil hace unos 2 millones de transacciones al día (BCCR, 2025, vía prensa).

**Cómo entra un gasto (por fases):**
- **Fase 1 (con la pestaña):** no se anota gasto por gasto.
- **Fase 2 (solo si 3 de 5 personas dicen que lo usarían):** una vez por semana, «¿Te alcanzó esta semana?» Sí · Justo · Me pasé; con «Me pasé», un monto opcional que baja las semanas que quedan. «Esto es para que sepás cómo vas. No hay racha ni castigo.»
- **Fase 3 (cuando haya 15 mensajes de muestra de 5 bancos):** «Anotar un gasto» (meta estimada: menos de 10 segundos, medida con 5 personas) y «Pegar» el mensaje del banco. La lectura del monto se escribe y se prueba con esos 15 mensajes; si hay más de un número posible, la app pregunta cuál es; nunca guarda sin confirmar. «Solo leemos lo que vos pegás. Nada sale del teléfono.»
- **Nunca:** OCR dentro de la app (Tesseract.js suma de 3 a 5 MB y, por defecto, baja partes de internet; en 2023 falló en iPhone; no hay datos confiables de acierto en recibos ticos) ni OCR en la nube (la foto sale del teléfono y hace falta servidor). Tampoco un Atajo de iOS que abra la app con el texto: abre Safari, que en iPhone guarda los datos aparte de la app instalada. El OCR que ya trae el teléfono (Live Text, Lens) sirve para copiar y pegar.

**Enganche.** Entra: (1) la lista «Cuando te pagan» (toma la idea del check-in del día de pago; la evidencia es de recordatorios que llegan de afuera, y lo de afuera es el calendario); (2) un evento de calendario mensual el día de pago, sin montos ni nombres, para que no quede viejo: «Hoy te pagan. Abrí Homecoming y seguí la lista.» (los recordatorios por deuda ya existen: un evento mensual por deuda, 9:00, con aviso 2 días antes); (3) en Progreso, compararte solo con vos: «Cuando empezaste debías {X} horas. Hoy debés {Y}.», con X e Y medidas con el salario de hoy y el punto de partida guardado al terminar Armá tu plan. **No entra:** el puntito en el ícono (sin servidor solo cambia con la app abierta, no avisa el mes siguiente, y iPhone lo pide como permiso de notificaciones mientras la app dice que no manda avisos), notificaciones push, ponerle nombre al ahorro, puntos o ligas, urgencia falsa, check-in diario, rachas que se rompen. **Decide Wilmer:** hoy los logros «Dos/Tres/Seis meses al día» (`onTimeStreak`) se cortan si falta un mes; es una racha que se rompe, contra el §9.

**Modelo de datos (sin romper respaldos viejos):** `start` ({fecha, deuda, salario}, al terminar Armá tu plan; en respaldos viejos, la deuda de hoy + el capital pagado) y `tips.money`. Los campos nuevos no van en `sample()` (restaurar hace `Object.assign(sample(), respaldo)` y un respaldo viejo heredaría los del ejemplo); se leen siempre con un valor por defecto y entran en `dataSig()`. Si Wilmer pide las partes de lo básico: `essParts`, y una sola función escribe lo básico. Con la fase 2: `weeks`.

**Invariantes nuevas:** el «lo que te queda» de Tu plata = el de Hoy = el del recibo; {week} × días del período ÷ 7 ≤ lo del período; los ✓ salen de lo anotado y nunca cambian un número; con partes, su suma = lo básico.

**Qué entra en la beta:** A completo; de B, los puntos 1 a 5, las frases de quincena y el evento de calendario. Costo: 10–14 horas con pruebas y textos ES/EN. La fase 2, la fase 3, la quincena completa y la comparación con vos, después.

**Preguntas para Wilmer:** (1) ¿lo básico en un campo con ejemplos (recomendado) o también por partes? (2) Al agregar una deuda en Deudas, ¿se mantiene el total o lo de más? (3) ¿Los logros de meses al día siguen cortándose o pasan a solo sumar? (4) ¿Frase para préstamos rebajados por planilla? (5) ¿La semana empieza el día de pago (recomendado) o el lunes?

### D. Arreglos de la revisión adversarial de v7.33 y v7.34 (2026-09-28)

Cuatro revisores (matemática, textos, navegación, pantallas) y un escéptico por hallazgo que lo reprodujo en Chromium: 24 confirmados, 11 descartados. Se arreglan en v7.34:
- **Grave:** después de la bienvenida, Armá tu plan tomaba el pago total de la bienvenida como «lo de más» y el pago al mes se duplicaba. Ahora, si existe la deuda de la bienvenida, el campo del paso 2 empieza vacío.
- **Grave:** recargar (o que iOS recargue la app) dentro de Armá tu plan sacaba a Hoy y perdía las deudas escritas (regla de CLAUDE.md). Ahora el borrador se guarda aparte y se recupera al abrir; no toca los datos hasta «Empezar mi plan».
- «Atrás» (y el gesto) en los pasos 2 y 3 ya no pierde lo escrito.
- El {need} del paso 2 pide que terminen los dos caminos cuando hay más de una deuda (el paso 4 los necesita a los dos); si no, la persona quedaba en círculo. Y ya no pide ₡1,000 de más.
- Si la persona escribe el total, sale solo el aviso «¿Escribiste el total?», no una frase de meses con un número que no es.
- «Cambiar mi pago»: la frase dice «el mínimo de {freed} de {name}» (antes decía «lo que le pagabas», que era otra cifra) y solo sale si el pago de verdad incluye esa plata.
- Paso 5: si ya hay pagos del mes distintos al plan, la línea dice «Este mes pagás {amount}, porque ya anotaste pagos distintos a tu plan:» en vez de contradecir el total.
- «Tu plata»: «Pagadas este mes ✓» solo si lo pagado cubre el pago del mes; «Apartado ✓» solo si lo apartado en el período cubre el aporte al mes. La fila de deudas dice «Tu pago del mes, según el plan».
- «Por semana» redondea a miles solo en colones (con $, €, £ o MX$ no salía nunca).
- Recorrido de Tu plata: ilumina el número y la primera fila (a 320 px se veía solo el título); sin gastos básicos, el primer consejo lo dice; los enlaces a una tarjeta (por ejemplo «Gastos del año») ya no los interrumpe el consejo.
- «Nada por ahora» con aire arriba; la guía del tester habla de «Tu plata» y del paso 2 nuevo; se quitan las claves viejas del recorrido de Ahorro.
**Decide Wilmer:** el ✓ de deudas usa el mes del calendario (el mismo de «Pagos de este mes») y el del ahorro, el período de pago; el día que te pagan, las deudas del mes pueden salir con ✓ aunque las del mes que viene no estén. ¿Se deja o se pasa todo al período de pago?

### E. Pedidos de Wilmer del 2026-09-28, noche (v7.35)

- **«Cambiar» antes del número:** en el paso 5 y en el recibo de «Hasta que te paguen», el botón va a la izquierda del monto, para que todos los números queden en la misma columna.
- **«Un consejo» en Tu plata rota:** sale la frase del día (las mismas 56 frases de 6e8 D, una por día, con su título: consejo, «¿Sabías que…?» o «Esto es para vos»). Antes eran siempre dos textos fijos.
- **Papel blanco de noche** también en el papelito de «Gastos que vienen una vez al año» y en el avioncito de papel del aguinaldo (`herramientas/noche_papel.py`, mismo método de 6e7).
- **La app sugiere, no ordena** (Wilmer, por la SUGEF): el aguinaldo dice «Con {amount}, te sugiero: {fund} a tu ahorro, {debt} a {name} y {you} para vos. Diciembre también es para vivir.»; «Te recomendamos…» pasa a «Te sugiero…» y la etiqueta «Recomendado» a «Sugerido», en todas partes (ES y EN: «I suggest», «Suggested»). El límite legal exacto entre sugerencia y asesoría está en investigación.

### C. Qué falta para cerrar la beta y qué va después; PRO

Listas completas en `docs/investigacion/2026-09-28/LEEME.md`. El spec no tenía una lista «PRO»; lo que había era «después de la beta» (§7 y CLAUDE.md). Regla propuesta antes de cualquier cobro: **«Lo gratis alcanza para salir de la deuda. PRO nunca toca la matemática, el plan, los recordatorios, el respaldo ni los logros, y nada de lo que se paga da stickers ni logros. Si algo de PRO hace falta para salir de la deuda, pasa a lo gratis.»**

**Regla reescrita (Wilmer, 2026-09-29: «Hay que hacerlo, reescribamos»):** «Lo gratis alcanza para salir de la deuda. PRO nunca toca la matemática, el plan, los recordatorios ni los logros, y nada de lo que se paga da stickers ni logros. El respaldo a mano (el archivo) sigue gratis y la app recuerda hacerlo. El respaldo automático, varios teléfonos y la pareja son PRO, porque necesitan un servidor que cuesta. Si algo de PRO hace falta para salir de la deuda, pasa a lo gratis.» Tensión dicha: perder el teléfono es el riesgo más grande de la app; por eso el respaldo a mano gratis tiene que mejorar (recordatorio, `navigator.storage.persist()`), no quedarse igual.

### F. Decisiones de Wilmer del 2026-09-29 (sobre `docs/investigacion/2026-09-29/`)

1. **Cifrado de punta a punta, con recuperación** (Wilmer: «siempre y cuando podamos recuperar los datos del usuario»). Propuesta, pendiente de aprobación:
   - La llave vive en el teléfono; el servidor guarda paquetes que no puede abrir. El día a día no pide ninguna clave.
   - Tres formas de recuperar, sin que Homecoming tenga la llave: (a) otro teléfono tuyo o el de tu pareja, que ya tiene la llave y la pasa al teléfono nuevo; (b) una clave de rescate que se muestra una sola vez, para anotar o imprimir; (c) Face ID (passkey), solo si funciona en el iPhone con la app instalada.
   - Los datos se pierden solo si la persona pierde todo a la vez: su teléfono, la clave de rescate y el teléfono de la pareja. Esto se dice claro y antes, al activar el respaldo. Soporte tiene la respuesta escrita.
   - Descartado por ahora: que Homecoming guarde una copia de la llave (custodia). Recupera siempre, pero Homecoming podría leer los datos, un robo al servidor o una orden judicial los expondría, y la promesa de privacidad cambia. Se puede volver a discutir con abogado.
2. **Respaldo automático en PRO:** regla reescrita arriba (C).
3. **Leer fotos y comprobantes en la nube:** no se construye ni se anuncia por ahora; se define después. Límite legal: si algún día una foto sale del teléfono, la persona lo acepta antes, en una línea clara (Ley 8968, consentimiento informado). No decir mucho no puede ser no decirlo.
4. **Prueba con 5 parejas:** sí, pero con todo bien configurado, nada a medias. La prueba empieza solo cuando están construidos y probados: respaldo cifrado, invitación de la pareja, los dos teléfonos anotando, clave de rescate, recuperar en un teléfono nuevo y quitar a alguien del plan (separación). Antes, en la encuesta de la beta, una pregunta: «¿Llevan la plata en pareja?».
5. **Abogado y SUGEF o CONASSIF:** Wilmer no consulta todavía (2026-09-29). Se construye igual; **no se cobra nada antes de consultar**.

### H. La casa de la bienvenida se mueve (pedido de Wilmer, punto 9; v7.40)

- **Qué se mueve:** la mecedora se mece despacio (±3°, desde los balancines, 3,2 s por vuelta); el arbusto y el agave se mecen como con viento suave (±1° y ±2°, desde el suelo, 4,6 s y 3,8 s, sin ir al mismo ritmo). La planta de maceta queda quieta: está detrás de la columna y al moverse se vería el corte. Solo en la bienvenida. Con «reducir movimiento» del teléfono no se mueve nada.
- **De dónde sale cada píxel (regla 8):** Wilmer generó en ChatGPT la casa sin mecedora ni plantas (se usa), y la mecedora y las plantas solas (no se usan: venían más grandes, corridas y la mecedora cortada). Las piezas se recortan de la casa aprobada (día y noche calzan píxel por píxel), usando la diferencia con la casa sin piezas como molde. La casa de fondo es la aprobada, y solo detrás de las piezas se rellena con la casa sin piezas de ChatGPT. De noche, ese relleno pasa a noche con una tabla de colores aprendida de la pareja día/noche aprobada. `herramientas/casa_v740.py`, se puede correr otra vez.
- La mecedora se recorta en la línea de la baranda: al mecerse nunca pinta sobre la pared de abajo.

### G. Tarrito nuevo (arte de ChatGPT, v7.36)

- Wilmer generó el tarrito en ChatGPT: vacío y lleno, con lentes oscuros, nariz y sonrisa. Se usa la segunda versión del vacío, que calza con el lleno (1–2 px). Originales en `arte/aprobadas/tarrito-v736/`.
- **Se llena por niveles (v7.41; reemplaza el «moneda por moneda» de v7.36, que Wilmer vio «como tapado con Paint»):** vacío, 7 niveles intermedios generados en ChatGPT (al 24, 34, 46, 52, 63, 70 y 74 % de la altura del vidrio) y lleno. Cada nivel se alinea con el vacío aprobado moviendo y escalando la imagen entera (`herramientas/tarrito_niveles.py`). La app muestra el nivel más cercano a lo que llevás, pero nunca el lleno antes de llenarse. Faltan un nivel bajo (≈12 %) y uno alto (≈87 %), pedidos a Wilmer.
- **Ronda de cierre del tarrito (2026-09-29):** los niveles solo suben y el lleno sale solo al 100 % (10.001 valores). Tres arreglos de código sin decisión (v7.43), porque devuelven lo que ya estaba aprobado: (1) la tapa se corta siguiendo su propio borde, columna por columna, y no en una fila recta; antes quedaba una rayita de la tapa sobre el vidrio (se veía al saltar); (2) de noche, lo que está sobre una moneda queda como de día aunque sea la nariz (en el 70 % la nariz quedaba mitad crema encima de una moneda); (3) de noche, el trazo de las monedas (5–6 px) queda entero como de día, sin halo crema. Antes y después: `arte/pendientes/tarrito/antes-despues-v743.png`. **Lo que sigue siendo imagen:** los 7 niveles traen la línea unas 3 veces más gruesa que el vacío y el lleno (16–24 px contra 6–7), y faltan el 12 % y el 87 %: Wilmer los pide otra vez (prompts en el informe del cierre, `docs/investigacion/2026-09-29/presupuesto-cierre.md`, sección 3). La franja celeste del lleno de noche y el salto final de la animación los decide Wilmer.
- La tapa va aparte y sigue saltando al llenarse; el tarrito sale a la derecha y cae otro, como en 6e7.
- **Noche**, mismo criterio de 6e7: el contorno, la nariz y la boca del vacío pasan a crema; los lentes quedan oscuros con un borde crema fino; dentro de las monedas todo queda como de día.
- Las monedas que rebosan son la moneda sola de ChatGPT (v7.38, `arte/aprobadas/tarrito-v736/coin-day.png`), igual de día y de noche, como las monedas dentro del tarrito; el ¢ va encima como texto, centrado en la cara (decisión de v7.31).

## 6f. Próximos pasos dinámicos (aprobado por Wilmer, 2026-09-26)

- «Tus próximos pasos» es una lista de cosas por hacer, no un resumen. Cada paso tiene una condición para aparecer y otra para irse, medidas con datos que la app ya guarda. Se muestran máximo 3, en este orden: 1) Tu pago no cubre los intereses (pago ≤ intereses del mes); 2) Armá tu plan (no hay deudas, o solo existe la deuda única del onboarding, o el plan no se armó); 3) Pagos de este mes (hay pendientes; vuelve cada mes); 4) Tus gastos básicos (en 0); 5) Empezá tu ahorro de emergencia (saldo y aporte en 0); 6) Revisá una tasa (alguna deuda usa la tasa máxima porque el usuario marcó «No la sé»); 7) Gastos que vienen una vez al año (ninguno anotado; se puede cerrar con «No tengo»); 8) Tu aguinaldo (del 1 de noviembre al 20 de diciembre, sin monto).
- Arriba, «X de 4 listos» con una barra, contando los cuatro pasos de arranque (plan, gastos básicos, ahorro, gastos del año). Desaparece cuando están los cuatro.
- Cuando un paso se cumple, desaparece y el siguiente sube. Si no queda ninguno, la tarjeta completa desaparece.
- «Tu plan» y «Siguiente logro» salen de esta tarjeta: viven en Deudas y en Progreso.
- **Tu aguinaldo vuelve cada año (v7.51, R2-08; falta que Wilmer lo apruebe):** el paso 8 sale del 1 de noviembre al 20 de diciembre si no hay monto **o si el monto es de otro año**. Antes, el monto del año pasado lo dejaba fuera para siempre. Se va al anotar el monto o al tocar el paso cuando ya hay uno (tocarlo lleva al aguinaldo en Tu plata y cuenta como revisado este año). El año viaja con el monto al otro teléfono. Si Wilmer prefiere que se confirme a propósito, hace falta un texto nuevo y lo decide él.

## 6g. Armá tu plan (aprobado por Wilmer, 2026-09-26)

- Pantalla completa, sin pestañas, con el mismo estilo del onboarding. Se abre desde el paso «Armá tu plan», desde el aviso en Deudas (cuando solo existe la deuda única) y desde «Revisar mi plan paso a paso» en la tarjeta del plan.
- Inicio: qué se va a hacer, qué tener a mano (app o estados de cuenta), «Si salís antes de terminar, no se cambia nada». Nada se guarda hasta el final.
- Paso 1, tus deudas una por una: tipo (tarjeta o préstamo, explicado en una línea), nombre, cuánto debés hoy (dónde verlo), tasa al año (con «¿Dónde la encuentro?» y «No la sé»), pago del mes, día de pago, y pólizas solo en préstamos. «Guardar y agregar otra» / «Ya anoté todas». Las deudas reales que ya existían aparecen en la lista y se pueden quitar; la deuda única del onboarding se reemplaza.
- «No la sé» usa la tasa máxima legal vigente en Costa Rica para créditos que no son microcréditos: 36,48 % en colones y 30,11 % en dólares (BCCR, segundo semestre 2026). Es el peor caso, así el plan no queda corto. La deuda queda marcada y aparece el paso «Revisá una tasa». Hay que actualizar este número cada enero y julio.
- Paso 2, cuánto podés pagar al mes: mínimo la suma de los mínimos; muestra en filas los pagos mínimos, lo que pagás más que los mínimos y el total (6e7); avisa si el pago no cubre los intereses.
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

## 6j. Respaldo automático y otros teléfonos, cifrado de punta a punta (opción B, aprobada por Wilmer el 2026-09-29; v7.37)

Wilmer: «sí a la opción B y construyamos inmediato». Es PRO (6e9 C), pero en la beta no se cobra: queda abierto para todos. No se cobra nada antes de consultar al abogado (6e9 F).

**Qué es.** Tus números se guardan en nuestro servidor, cerrados con una llave que solo tienen tus teléfonos. Nosotros no la podemos abrir. Sirve para tres cosas: no perder nada si perdés el teléfono, usar dos teléfonos y llevar el mismo plan en pareja.

**Cómo funciona (técnico).**
- La llave es la **clave de rescate**: 20 bytes al azar, que se muestran como 32 letras y números en 8 grupos de 4. De ella salen, con HKDF-SHA256 del teléfono (WebCrypto, sin bibliotecas), tres cosas: el número de la bóveda, la contraseña para el servidor y la llave AES-GCM de 256 bits que cierra los datos.
- El servidor guarda solo: el paquete cerrado, un número de versión y la huella (SHA-256) de la contraseña. No guarda correo, nombre ni nada legible. No hay cuentas.
- **Otro teléfono (tuyo o de tu pareja):** el primero muestra un código de 10 letras y números que vence en 10 minutos y sirve una sola vez. El código cierra la clave de rescate (PBKDF2-SHA256, 600.000 vueltas); el servidor guarda ese paquete cerrado hasta que el otro teléfono lo pide, y lo borra. No se usa un enlace de WhatsApp: en iPhone abre Safari y no la app instalada.
- **Qué se comparte:** el plan (salario, horas, lo básico, día de pago, pago al mes, camino, deudas, pagos, ahorro, gastos del año, aguinaldo, moneda, logros). **Qué no:** idioma, tema, tu nombre (cada teléfono saluda a su persona), consejos vistos y el recorrido.
- **Si dos teléfonos cambian a la vez:** se juntan los cambios de los dos con la última versión común. Deudas, pagos, gastos del año y movimientos del ahorro se juntan uno por uno; los saldos suman lo que bajó en cada teléfono; en lo demás gana el último que guardó. Nada se pierde en silencio. **Si un teléfono borra algo (una deuda, un pago deshecho, un gasto del año) y el otro lo cambió a la vez, gana el borrado** (v7.43; antes volvía con el saldo viejo, syn-09). Los pagos de una deuda borrada se quedan en el historial.
- Se sincroniza al guardar (2 s después), al abrir la app y al volver internet. Sin internet la app funciona igual y se respalda cuando vuelva.
- El servidor es una función de Netlify con Netlify Blobs, en la misma cuenta y el mismo sitio de hoy (no hay otra cuenta ni otro pago en la beta). Cambio frente a la investigación, que comparó Cloudflare y Supabase: Netlify no se evaluó ahí, se eligió porque ya está conectado. El servidor no cachea `/api` en el teléfono.
- La app le pide al navegador que no borre sus datos (`navigator.storage.persist()`), también sin respaldo.
- En iPhone hay que tener la app **instalada** en la pantalla de inicio: en Safari los datos se borran tras 7 días sin abrirla. La hoja lo dice cuando no está instalada.

**Pantallas.** En Ajustes, una sección nueva «Respaldo y otros teléfonos», antes de «Tus datos». En la bienvenida, debajo de «Empezar», un enlace «Ya uso Homecoming en otro teléfono».
- **Apagado:** «Tus números se guardan cerrados en nuestro servidor, con una llave que solo tienen tus teléfonos. Nosotros no la podemos abrir. Sirve si perdés el teléfono, si usás dos o si llevan el plan en pareja.» Botones: «Activar respaldo automático» y «Tengo un código o una clave».
- **Activar, paso 1 (tu clave de rescate):** la clave grande, «Copiar», y «Anotala en papel o guardala fuera de este teléfono. Es la única forma de recuperar tus datos si perdés todos tus teléfonos. Nosotros no la tenemos y no la podemos recuperar.» Botón «Ya la guardé».
- **Activar, paso 2 (confirmar):** «Para confirmar que la guardaste, escribí los últimos 4 caracteres.» Si no coinciden: «No coinciden. Revisá tu clave.» Al coincidir: se sube la primera copia y sale «Listo: tu respaldo está activado.»
- **Encendido:** una línea de estado («Respaldado hace un momento», «Respaldado hoy a las {time}», «Sin conexión: se respalda cuando vuelva.», «No se pudo respaldar. Se intenta de nuevo solo.»). Botones: «Conectar otro teléfono», «Ver mi clave de rescate», «Sacar a los otros teléfonos», «Apagar en este teléfono», «Borrar mi copia del servidor».
- **Conectar otro teléfono:** «En el otro teléfono, abrí Homecoming y tocá «Ya uso Homecoming en otro teléfono» (en la bienvenida) o «Tengo un código o una clave» (en Ajustes). Escribí este código:» + el código + «Vence en 10 minutos y sirve una sola vez. El otro teléfono va a ver y cambiar el mismo plan.»
- **Tengo un código o una clave:** un campo «Código o clave de rescate» y «Seguir». Si el teléfono ya tiene datos propios: «Los datos de este teléfono se cambian por los del plan guardado. ¿Seguir?» Errores: «Ese código no existe o ya venció. Pedí uno nuevo en el otro teléfono.»; «No encontramos datos con esa clave. Revisala letra por letra.»; «Eso no parece un código ni una clave. El código tiene 10 caracteres y la clave 32.»; «Sin conexión. Probá de nuevo cuando tengas internet.» Al terminar: «Listo: tus datos llegaron.»
- **Ver mi clave de rescate:** la misma clave. Cambio frente a 6e9 F («se muestra una sola vez»): se puede volver a ver, porque quien tiene este teléfono abierto ya ve todos los datos; verla de nuevo baja el riesgo de perderla.
- **Sacar a los otros teléfonos** (separación, teléfono perdido): «Se crea una clave nueva y los otros teléfonos dejan de recibir cambios. Lo que ya tienen se queda en esos teléfonos: eso no se puede borrar desde aquí.» Después se muestra la clave nueva y se confirma igual que al activar; la copia vieja se borra del servidor.
- **Apagar en este teléfono:** «Este teléfono deja de respaldar. La copia del servidor y los otros teléfonos siguen igual.»
- **Borrar mi copia del servidor:** «Se borra la copia cerrada del servidor y se apaga el respaldo. Los otros teléfonos dejan de sincronizar. Tus datos siguen en este teléfono.»
- **«Tus datos»** con respaldo encendido dice: «Además del respaldo automático, podés descargar un archivo de respaldo cuando querás.» (hoy dice «Se guardan solo en este celular», que deja de ser cierto).
- **Borrar todo** (ya existe), con respaldo encendido: «¿Borrar todo? Tus datos se borran de este celular y volvés a la bienvenida. La copia cerrada sigue en el servidor: con tu clave de rescate la recuperás.»

**Límites dichos.**
- Si alguien pierde todos sus teléfonos y la clave, sus datos se pierden. Nadie puede recuperarlos.
- «Pareja» en esta versión es **el mismo plan en dos teléfonos**: un salario (pueden poner el de los dos juntos), las mismas deudas. El hogar con dos salarios, lo de cada uno y lo compartido es otra cosa y va con el presupuesto (6e9, sin decidir).
- El servidor ve: cuándo sincronizás, desde qué conexión (registros de Netlify) y el tamaño del paquete. No ve números ni nombres.
- Sin límite de intentos en el servidor en esta versión: adivinar un código (50 bits, 10 minutos, una vez) o una clave (160 bits) no es práctico.

**Revisión con agentes (2026-09-29, ultracode).** Cinco revisores (cifrado, servidor, fusión entre teléfonos, pantallas del respaldo, arte) y tres verificadores por hallazgo. Con un solo teléfono la matemática cuadra; lo que la rompe es el respaldo compartido: 37 hallazgos confirmados, 11 donde el saldo deja de cuadrar con los pagos o un pago se pierde en silencio. Todo en `docs/investigacion/2026-09-29/respaldo-revision-SINTESIS.md`. **Recomendación:** no ofrecer «Conectar otro teléfono» a la beta hasta cerrar los paquetes 2 y 3 de esa síntesis.
- **Arreglos sin decisión (v7.42, no cambian lo que se ve):**
  - La última versión común se guarda apenas se aplica lo que llegó del servidor, antes de subir lo propio. Antes, si la subida se cortaba (red móvil mala, iOS que suspende la app), lo del otro teléfono se contaba dos veces: d1 quedaba en 520.000 en vez de 550.000 (syn-01).
  - El teléfono se desconecta solo si la bóveda responde que no existe (`{error:'no'}`), y eso se confirma con una segunda consulta. Un 404 de otra página (por ejemplo, un deploy sin la función) ya no apaga el respaldo ni borra la clave guardada (syn-11).
  - Al conectarse o al juntar cambios, lo que el plan compartido no trae tampoco se queda en este teléfono: los logros y los próximos pasos cerrados propios ya no se suben al plan de todos (syn-07).
  - Logros: unión de tres vías. Un logro que se quitó con «Deshacer» no vuelve porque el otro teléfono ganó otro (syn-08).
  - «Sacar a los otros teléfonos» espera a que termine el respaldo que va en camino; antes, con red lenta, podía dejar el respaldo apagado y la clave nueva sin bóveda (syn-10).
  - Service worker: la app se baja una sola vez por versión (antes dos, unos 3,6 MiB de más), y una respuesta de error nunca se guarda encima de la app; con un error del servidor se abre la copia buena (art-04 y art-05).
  - Prueba nueva `pruebas/syncfix.py`: cada caso falla con v7.41 y pasa con v7.42.
- **Arreglos sin decisión, tanda 2 (v7.43, no cambian lo que se ve):**
  - Armá tu plan guarda lo que había al abrir y, al terminar, junta lo tuyo con lo que llegó del otro teléfono mientras estaba abierto: pagos, deudas nuevas, cambios. El pago al mes, el ahorro y el camino se aplican solo si los cambiaste en Armá tu plan (syn-05).
  - Las hojas de deuda, de gasto del año y Ajustes guardan solo los campos que cambiaste. Antes, cambiar el nombre de una deuda con la hoja abierta pisaba el pago que llegó del otro teléfono (syn-06).
  - Con Armá tu plan abierto, lo que llega de otro teléfono no vuelve a dibujar la pantalla: se borraba lo que estabas escribiendo (syn-13).
  - Lo borrado gana (arriba, «Si dos teléfonos cambian a la vez»; syn-09). Es un cambio de regla: **Wilmer puede pedir lo contrario**.
  - `syncfix.py` suma 5 casos (fallan con v7.42).
- **Verificación adversarial de v7.42 (2026-09-29, ultracode: 3 verificadores, 720 guiones de red deterministas por versión, 132 corridas de fuzz):** la fusión de v7.42 nunca quedó peor que v7.41 con la misma secuencia de red. Salieron dos regresiones, arregladas en v7.43:
  - «Sacar a los otros teléfonos» con un respaldo en camino: v7.42 esperaba antes de guardar la clave nueva. Si la app se cerraba, la clave se perdía; si en ese rato tocabas «Apagar», «Borrar mi copia» o «Borrar todo», el respaldo se volvía a encender solo; si pedías otra clave, quedaba activa una que nunca confirmaste. Ahora la clave nueva se guarda al tocar «Confirmar» (como en v7.41) y, después de esperar, lo que hiciste después gana.
  - Service worker: una redirección se trataba como error y se mostraba la copia guardada. Si el sitio algún día redirige (dominio nuevo, «Pretty URLs» de Netlify), la app quedaba congelada y la guía no abría. Hoy el sitio no redirige (revisado con curl). Ahora el navegador sigue la redirección.
- **Regla 6 ante lo que llega de otro teléfono o de un archivo (v7.44, cri-03, no cambia lo que se ve):** quien tiene la clave (o manda un código) puede subir cualquier dato. En v7.43 seis campos llegaban a la pantalla como HTML sin `esc()` y ejecutaban código en el otro teléfono: la moneda, los ids, las fechas, el camino, el aguinaldo y la clave dentro de un código. Ahora todo dato compartido que va a HTML pasa por `esc()` (34 lugares) y una clave de rescate que no tiene la forma de una clave se rechaza al conectar. Con datos válidos el HTML es idéntico, byte a byte, en las 4 pestañas, 13 hojas y los 6 ejemplos. Prueba: `pruebas/seguridadtest.py`. **Falta decidir (Wilmer):** validar lo que llega y rechazarlo con un aviso (necesita un texto nuevo), y una CSP `connect-src 'self'` en `netlify.toml` que corta la salida de datos si algún día se escapa algo.
- **Validar lo que llega (v7.45, cri-03 parte 2; usa textos que ya existen):** un análisis con agentes sacó el esquema de cada campo compartido desde las 60 versiones de git y lo probó contra 3.994 estados reales (demos, pruebas, fuzz de sincronización, versiones viejas, respaldos bajados): 0 rechazos legítimos, 68 casos malos rechazados. Lo que encontró además de la inyección:
  - Un plan con la clave `__proto__` le cambiaba el prototipo al plan fusionado (`merge3`); el valor del atacante entraba a la moneda aunque ya no ejecutara código. Ahora esa clave se ignora al fusionar.
  - Un pago sin fecha válida que llega del otro teléfono tumbaba la app en los dos teléfonos, y quedaba tumbada al recargar.
  - Restaurar un archivo con un idioma que no existe (`lang: 'xx'`) tumbaba la app y quedaba tumbada al recargar.
  - Un monto de 309 dígitos o más se guardaba como infinito; ahora cuenta como 0, como cualquier monto que no se puede leer.
  - **Qué hace ahora:** lo que llega del otro teléfono se revisa (ids, fechas, montos, moneda, camino, listas). Si no cumple, no se aplica nada: el estado dice «No se pudo respaldar. Se intenta de nuevo solo.», al conectar sale el error del código o de la clave, y al restaurar «Ese archivo no es un respaldo de Homecoming.». Campos que no conoce y campos opcionales que faltan se aceptan, para no romper versiones viejas ni futuras. Un monto vacío (`null`) se acepta.
  - **Verificación adversarial de v7.45 (21 agentes, 9 hallazgos, ninguno refutado; `docs/investigacion/2026-09-29/v745-verificacion.md`):** no rechaza nada real (5.189 estados de 68 versiones, 693 respaldos, fuzz de red igual a v7.44). Arreglos sin decisión de v7.46: (T2) el tipo de deuda también se revisa y se escapa: todavía podía ejecutar código en la hoja de la deuda; (T1) un id con nombre interno de JavaScript (`constructor`, `toString`) dejaba Hoy, Deudas y Tu plata en blanco: se rechaza y el reparto del mes ya no se confunde; (B1) el teléfono ya no revisa su propia copia común, solo lo que llega nuevo (antes un dato viejo propio trababa el respaldo para siempre); (R2) fechas viejas escritas a mano («29/09/2026», de v7.16–v7.25 en navegadores sin selector de fecha) se aceptan; (R1) una moneda o un camino nuevos de una versión futura se aceptan si son texto corto y seguro.
  - **Quedan para decidir:** rangos de números (mes 1–12, día 1–31) y un tope de tamaño del plan; y el texto propio.
  - **Propuesta para Wilmer:** un texto propio para ese caso, por ejemplo «Lo que llegó del otro teléfono está dañado. No lo usamos.», y la CSP `connect-src 'self'`.
  - Dos fallas que ya estaban en v7.41, sin arreglar todavía: si se pierde la respuesta del PUT que crea la bóveda y después anotás un pago, el pago se pierde (familia de syn-02); y si el mismo pago se deshace en los dos teléfonos antes de sincronizar, la cuenta no cuadra. Van con el paquete 3 (subida que se puede repetir).
- **Aclaración pendiente:** los próximos pasos cerrados (`dismissed`) hoy se comparten entre teléfonos; «Qué se comparte» no los nombra. Decide Wilmer si se comparten o si son de cada teléfono, como los consejos vistos.
- **Siguen pendientes** (síntesis, sección 5): el servidor honesto (confirmar la escritura en Netlify real, subida que se puede repetir sin contar dos veces, versión en el cierre), y lo que pide spec y decisión (saldo que sale de los pagos, código de conexión más fuerte, validar lo que llega y los textos nuevos). Datos de ejemplo y restaurar un archivo con el respaldo encendido cambian los datos de todos los teléfonos: decide Wilmer qué hacen.

- **Beta y bóveda (Wilmer, 6 oct):** en la beta el respaldo automático va **escondido** (queda la copia en archivo); esto cambia lo del 29 set («abierto en la beta») por la falla de los datos de ejemplo con el respaldo encendido y porque faltan los paquetes 3 y 4. La función de Netlify elige la bóveda según dónde corre: producción → `boveda`; la rama `beta` → `boveda-beta`; todo lo demás (`beta-prueba`, vistas previas, `netlify dev`, contexto vacío) → `boveda-prueba`. La respuesta lleva `x-hc-boveda` con el nombre, para comprobarlo con un GET. Prueba: `pruebas/bovedatest.mjs`. Detalle: `docs/investigacion/2026-10-06/beta5/comprobado.md`.

## 6k. Presupuesto PRO: borrador para ver (2026-09-29, **no aprobado**, no está en la app)

Wilmer: «Quiero verlo. Aunque sea un draft. Tiene potencial para el PRO». Es una página aparte, `app/presupuesto.html`, que no toca la app: guarda en su propia llave (`homecoming.v7.presupuesto-borrador`) y solo **lee** los datos de Homecoming del mismo navegador para empezar. Solo en español mientras sea borrador. La forma sale de la estructura del Excel de Wilmer (sin sus montos).

- **Quiénes:** solo yo o en pareja, con nombres.
- **Lo que entra:** cada ingreso con su persona, monto y cada cuánto (al mes, por quincena, por semana; al mes = quincena × 2 = semana × 52 ÷ 12). Si es al mes, el día que llega.
- **Lo que sale, en 6 grupos** como el Excel: Casa, Comida, Transporte, Familia y salud, Deudas, Ahorro. Cada fila: nombre, monto al mes, de quién es (de uno, del otro o de los dos), quién lo paga de su cuenta (si es de los dos) y en qué quincena sale (1–15, 16–fin o mitad y mitad). Deudas y ahorro empiezan con lo de Homecoming (el mínimo de cada deuda, lo de más al plan, el ahorro de emergencia). Los gastos del año se apartan por mes (suma ÷ 12), en una fila automática.
- **Resultado del mes:** entra, gastos, deudas, ahorro y lo que queda (o falta), con el porcentaje de cada uno, como el Excel.
- **Quién pone qué (pareja):** lo de los dos se reparte según lo que gana cada uno (sugerido, sin estudio que lo respalde) o mitad y mitad. A cada uno: lo suyo, su parte de lo compartido y lo que le queda. Y la cuenta del Excel «lo que pagó contra lo que le tocaba»: «{B} le pasa {x} a {A} cada mes» o «Están a mano».
- **Quincenas:** lo que entra y sale del 1 al 15 y del 16 al fin de mes. Si una quincena queda corta aunque el mes cuadre, lo dice.
- **Próximos 6 meses:** lo que entra (con el aguinaldo en diciembre), lo que sale, lo que queda y el sobre de los gastos del año (lo apartado menos lo que se paga ese mes). Si el sobre queda en rojo, lo dice.
- **Te sugiero (coach de reglas, 6e9 y la síntesis del presupuesto):** una sola sugerencia a la vez, la primera que aplique: falta plata este mes; el sobre del año no alcanza en un mes; una quincena queda corta; no hay ahorro; sobra plata y hay deudas (a una sola deuda, la primera del plan, y preguntar si cobran comisión antes de abonar). Nunca felicita.
- La regla de la quincena corta solo aplica si entra plata en las dos quincenas: a quien le pagan una vez al mes, la otra quincena se paga con ese pago y no es un faltante.
- **Reparto por porcentajes** (Wilmer, 2026-09-29: «siempre va a haber disparidad económica y eso es lo único que lo equipara»): lo de los dos se reparte por porcentaje de lo que gana cada uno, y la app lo dice así: «Cada uno pone el {pct} de lo que gana para lo de los dos: {a} {x} y {b} {y}.» Tres opciones: según lo que gana cada uno (por defecto), mitad y mitad, y «Otro porcentaje» (la pareja escribe cuánto pone {a}; {b} pone el resto). Con «Otro» o «Mitad y mitad», la app dice qué porcentaje de lo que gana pone cada uno, para que se vea la diferencia. Research: lo recomiendan casi todas las guías, pero no hay estudio que lo compare con 50/50; la aritmética sí (con ₡900,000 y ₡600,000 y ₡800,000 de la casa, 50/50 le deja el 55,6 % a uno y el 33,3 % al otro; por porcentaje, el 46,7 % a cada uno).
- **Filas compactas** (2026-09-29): cada fila se ve en una línea (nombre, de quién, quincena y monto); al tocarla se abre para cambiarla y «Listo» la cierra. Lo nuevo entra abierto, con el cursor en el nombre.
- **Exportar a Excel:** CSV con punto y coma y marca UTF-8 (para Excel en español): cada fila con grupo, de quién, quién paga y quincena, y el resumen.
- **Revisión con agentes (2026-09-29, ultracode):** 16 hogares, 512 escenarios de matemática, 4 revisiones (bugs, textos, finanzas, pantalla) y 3 verificadores por lote. La matemática cuadra (40.869 comparaciones, diferencia ₡0). 79 hallazgos confirmados, 28 problemas. Todo en `docs/investigacion/2026-09-29/presupuesto-revision-SINTESIS.md`.
- **Arreglos sin decisión (entran ya):** los montos se leen como en la app (coma o punto con 1 o 2 dígitos al final son decimales; «60.000» son miles; se redondea a colones); el porcentaje de «Otro» acepta decimales entre 0 y 100 y el día que llega es un entero de 1 a 31 (vacío no cambia nada); escribir en un campo no re-dibuja la página (el primer toque siempre funciona; solo los menús re-dibujan); con «Según lo que gana» se dice un solo porcentaje (lo compartido ÷ lo que ganan los dos); **colones enteros antes de sumar**: el ingreso al mes de cada fila, la fila automática de los gastos del año (cada gasto ÷ 12, redondeado, como la app) y las mitades de quincena (la primera se redondea hacia abajo y la segunda es el resto), así todas las pantallas y el CSV suman igual; «Empezar con mis números» trae los gastos del año como la app (solo se quitan los «una sola vez» ya pagados) y el mínimo de cada deuda como lo cobra el banco (`dueMin`); el orden de «Te sugiero» vuelve al del spec (falta plata → sobre del año → quincena); la sugerencia del sobre sale del peor mes en rojo, no del primero (el monto deja los seis meses en ₡0 o más); la opción elegida se ve de noche (patrón de la app) y se anuncia al lector de pantalla; a menos de 360 px los campos de una fila van en una columna; cada campo tiene su etiqueta; abrir una fila la trae a la vista; `touch-action: manipulation`; en el CSV, un nombre que empieza con = + - @ va con apóstrofo (no se ejecuta como fórmula); un borrador guardado viejo se completa con lo que le falte.
- **Ronda de cierre (2026-09-29, ultracode: 3 verificadores, un cazador de regresiones y una síntesis):** de 15 arreglos, 12 cierran; «el primer toque» queda dudoso (en Safari nadie lo probó) y trajo 4 regresiones con una sola causa; «colones enteros» y «etiquetas» no cerraban del todo. Informe: `docs/investigacion/2026-09-29/presupuesto-cierre.md`.
- **Arreglos sin decisión, tanda 2 (no cambian el diseño):**
  - Al salir de un campo, la página pone al día todo lo que depende de él sin volver a dibujar los campos: el campo muestra lo que se guardó («45000,50» → 45,001), el porcentaje del otro en «Otro», la fila automática de los gastos del año y los nombres en etiquetas, subtítulos y menús.
  - **En pareja, la parte de cada uno de lo de los dos se redondea una sola vez:** la de {a} al colón más cercano y la de {b} es el resto. Ese número se usa en todas las pantallas y en el CSV. Antes cada pantalla redondeaba por su lado y en pareja se podía ir ₡1 (regla 10).
  - El porcentaje de «Otro» se muestra con 2 decimales como máximo, y los dos porcentajes de las tarjetas suman 100.
  - En «Otro», borrar el campo no cambia nada, ni mientras borrás.
  - Una fila que se abre o se agrega queda entera a la vista, debajo de las pestañas, con «Listo» visible.
  - El total de cada grupo suma sus filas ya redondeadas.
  - El campo gris del porcentaje del otro tiene su etiqueta.
- **Dos cambios de pantalla que entraron en la tanda 1 sin anotarse (se anotan ahora):** la fila automática de los gastos del año con borde punteado (para que no parezca una fila que se toca) y «Quitar» con 44 px de alto (cumple la regla general de lo que se toca). **Wilmer decide si el punteado queda.**
- **Decisiones pendientes de Wilmer (D1–D15), con recomendación en la síntesis, sección 5:** D1 quincena corta como acomodo y no faltante (sin rojo); D2 cuando falta plata no nombrar un gasto (hoy puede decir «la pensión alimentaria»); D3 frases del sobre (pago del mes que viene, «no alcanza», meses hasta el gasto); D4 el aguinaldo cubre los gastos de diciembre (junto con la tarjeta del aguinaldo de la app); D5 campo «Aparto de más cada mes para los gastos del año»; D6 gasto del año de este mes («¿ya lo pagaste?»); D7 no entra plata; D8 en pareja a uno no le alcanza; D9 uno de los dos no gana (hoy «Rosa el —»); D10 ahorro de emergencia con monto y unidad propios (hoy «₡5,000 por quincena» fijo); D11 sobra plata (monto mínimo, cuál deuda, «Persona 1» y «Persona 2»); D12 gastos del año en pareja; D13 «Solo yo» con datos de pareja; D14 pago por semana y meses de 4 pagos; D15 deshacer al quitar una fila.
- **Qué no hace todavía:** no baja las deudas mes a mes (la proyección no sabe cuándo termina una deuda), no guarda meses pasados, no se sincroniza entre los dos teléfonos (eso sería con 6j), no está en inglés.
- **Preguntas para Wilmer después de verlo:** ¿esto va dentro de «Tu plata» o como pestaña propia? ¿Cuáles grupos sobran o faltan? ¿Se entiende «quién lo paga de su cuenta»?

## 6l. Simplificar: decisiones de Wilmer sobre el abanico (2026-10-01; prototipo v7.52–v7.59)

Base: `docs/investigacion/2026-09-30/simplificar/fase3/ABANICO.md` (seis frentes, 24 síntesis, 44 capturas) y la sesión con la beta tester (`simplificar/00-sesion-beta-tester.md`). La palabra que dirige todo es **intuitivo**: que la persona sepa qué hacer sin leer. Wilmer leyó el abanico entero con las capturas y decidió frente por frente. Lo de abajo se construye **como prototipo en la rama**, en versiones chicas (un commit por cambio, caché arriba en cada versión), se publica aparte para probarlo en el teléfono de Wilmer y pasa por agentes (la tester real y su hija simuladas, más ocho personas de la prueba del presupuesto) **antes de ir a `main`**. Nada de esto está en la app publicada.

### A. Decidido: se construye

**F1 · Letra B, «tres tamaños».** Escala nueva: 14 px rótulos, 17 px lectura, 22 px títulos de tarjeta; nada bajo 14; gris (`--muted`) solo en rótulos; de 9–10 tamaños a 5–7. Los cuatro arreglos de la síntesis: «¿Qué es?» azul (se ve como puerta); «Cambiar mi pago» y «¿Y si…?» en columna, medidos en español e inglés a 320/360/390/430; la clave de rescate fuera de la regla (se queda legible y con su espaciado); la cifra bajo el número grande sigue gris (no compite con el número). Nada bajo 14 px en ninguna pantalla; `botonestest` y `margenestest` se vuelven a correr con la escala nueva. Es la piel de v6.15 (§6) que cambia: aprobado por Wilmer.

**F1 · La nota del interés supuesto se queda.** Donde la app usa una tasa que la persona no dio (la deuda de la bienvenida arranca con 20 % al año; «No la sé» usa el tope legal), la app lo dice en letra normal, no escondido: «Supuse un 20 % de interés al año. Si sabés tu tasa, cambiala en Deudas.» Wilmer: «hay personas, como contadores o de TI, más exigentes con sus números; no puedo pretender que todos entiendan igual». La cuenta no cambia; se dice.

**F2 · Primer uso: la casa, las tres preguntas y el nombre después.** Se conserva la casa de la bienvenida y su animación (6e9 H). Se conservan las tres preguntas. Lo que entra es lo compartido de A: español por defecto con «English» a un toque en una píldora arriba, siempre visible; la señal «Más abajo» cuando la pantalla sigue (que no tape el último botón a 320); el recorrido no se cierra al tocar una pestaña y vuelve si se cerró a medias; la pregunta 3 deja de decir «salario neto» («lo que te llega al mes: salario, pensión, alquileres o lo que sacás de tu negocio»). **El nombre sale de la bienvenida (D2):** «¿Cómo te gustaría que te llame?» se pregunta al llegar a Hoy por primera vez, en una tarjeta chica, opcional, con «Ahora no»; mientras no haya nombre, Hoy se titula «Hola». Lo demás de 6e2 (saludo, Ajustes, borrar todo) no cambia.

**F3 · G0 completo** (los dos «día de pago» separados: «toca pagar el 15» para la deuda y «cuando te pagan» para la persona; la hoja de pagar se llama «Ya pagué»; el verbo es «anotar»; «plan» solo cuando existe; un nombre para lo básico, el ahorro de emergencia con su para qué, y los gastos del año; las 8 claves que la propuesta no listó también), con las palabras que Wilmer cambió:
- **D1, dinámico, no una sola palabra:** la app dice **«cuota»** cuando la deuda es préstamo o compra a cuotas y **«mínimo»** cuando es tarjeta, en cada fila, hoja y paso. Es lo que 6e9 A ya decía («préstamos cuota, tarjetas mínimo»): la D1-A del abanico contradecía 6e9 A porque llamaba «cuota» a la tarjeta; lo decidido lo respeta. Donde se habla de varias deudas juntas, la palabra es **«pagos»**: «Tus pagos suman {mins} al mes» (antes «los mínimos suman»); «Todas reciben sus pagos. Cuando una se termina, va a la siguiente.» (antes «Todas reciben su mínimo. Lo demás de tu pago a deudas va a esta.»); «Pagás {budget} al mes: justo lo necesario. Si algún mes podés pagar más, vas a terminar antes.» (antes «justo los mínimos»). La pregunta del paso 2 sigue: «¿Cuánto más podés pagar cada mes, además de esos {mins}?».
- **«Tu pago a deudas» desaparece.** En Tu plan las tres filas son: **«Tus pagos»** · **lo que ponés de más** · **«Tus pagos al mes, con lo de más»**. La palabra para la segunda fila la elige Wilmer (sección B, opción 1); mientras, el prototipo usa «Lo de más».
- **«Día de pago» se queda** donde habla de la persona («tu día de pago»); para la deuda, «toca pagar el {día}».
- **D2-A, «horas de trabajo»,** y las horas en **dos lugares, no en todos**: el número grande de Hoy (la cara del producto) y Progreso (el tarrito, «horas a casa»). Se quitan de la tarjeta y de las filas de Deudas, de la tabla de «Lo que debés, deuda por deuda», de Tu plata y de las líneas de la cuenta en Armá tu plan. Wilmer: «decimos las horas por todo lado; en Progreso está súper». La revelación de la bienvenida se queda. La regla de 40 horas sigue siendo la del motor; el texto de Camino C la dice en colones.
- **D3-A, sin apodos.** «Bola de nieve», «avalancha», «camino» y «Orden de ataque» desaparecen de la pantalla. El paso 4 es Camino C (abajo). La hoja «¿Cuál me conviene?» es **una sola**, corta, con dos tamaños de letra como máximo: por cada orden, una línea de qué hace y **un ejemplo con números redondos y reales** («Debés ₡90,000 en una tarjeta al 36 % y ₡800,000 en un préstamo al 12 %. Por cada ₡1,000 que debés, la tarjeta te cobra ₡360 al año; el préstamo, ₡120.»), más la línea «Te sugiero…» con la regla dicha en plata. Wilmer sobre la hoja actual: «cinco párrafos con tamaños distintos; la gente quiere ejemplos simples y reales; me perdiste en la explicación». Máximo 70 palabras en total. En Deudas, los botones que abrían las dos hojas se vuelven una fila-puerta «¿Por qué este orden? ›» que abre la misma hoja.

**F4 · Puerta única.** Toda puerta a más información se ve igual: 16 px (17 con la escala B) azul, flecha, 44 px de alto, y dice qué hay detrás. Se toca la fila, no la tarjeta entera.

**F4 · Hoy A, «primero el pago».** Lo grande es el pago que sigue, con un solo botón «Ya pagué». Rótulo **«Tu próximo pago»** (no «Lo que sigue»), «toca pagar el 22» (G0). Horas y «Te quedan ₡X hasta el 15» en dos tarjetas chicas con puerta; la de «Te quedan» con sus dos estados escritos («No alcanza por ₡X» y «Agregá tus gastos básicos»). La lista del mes a un toque («Ver los 4 pagos del mes ›»). Con una deuda, sin puerta a la lista. «Me cayó plata extra»: Wilmer no quiere que se pierda; opciones en la sección B (2); el prototipo construye la recomendada.

**F4 · Progreso B, «corto a la vista».** Tarrito; tres stickers (el último ganado y **los dos que siguen**); los tres últimos pagos con la fecha en palabras («12 de setiembre») y «Ver los 18 pagos ›». La regla de «los dos que siguen», que la propuesta no escribió y por eso el crítico dijo que no se podía construir, queda así: los 26 logros van en 7 grupos que avanzan en paralelo (no hay un orden único), así que «los que siguen» son **los dos logros no ganados más cerca de ganarse**, medidos por su avance (`prog`: lo que llevás entre lo que pide), **sin contar las sorpresas** (son secretas); si dos empatan (por ejemplo, 0 de 1 en dos grupos), manda el orden de los grupos (`ACH_GROUPS`) y, dentro del grupo, el más chico. Con 0 pagos no hay «último ganado»: la tarjeta muestra los dos que siguen y la frase «Tu primer sticker llega con tu primer pago». Con todo ganado, los tres últimos. El sticker que cae (6h) sigue pasando aquí, a la vista. «Cuánto del camino llevás» se queda como fila-puerta («Cuánto del camino llevás › 16 %»), porque Progreso C se descartó y §1 pide el capital pagado.

**F4 · Camino C, «Te sugiero… ¿dale?».** El paso 4 propone una: «Te sugiero empezar por {name}» con una línea de porqué **en plata y comparada** («Te ahorra ₡404,354 de intereses frente a empezar por la más pequeña»), un botón «Dale, por esa» y una fila-puerta «Mejor empezar por {otra} ›». Dos estados que la maqueta no tenía: cuando las dos dan casi lo mismo («Da casi igual por cuál empecés. Te sugiero {name}, la más pequeña: la ves en cero antes.») y cuando la más pequeña también es la más barata (se dice, sin inventar un ahorro). **Respeta 6e7 A:** al revisar un plan ya armado («Revisar mi plan paso a paso»), lo que arranca seleccionado es el camino que ya tenías, no el sugerido; el botón dice «Seguir con {el tuyo}» y la sugerencia pasa a la fila-puerta. Si no, revisar el plan le cambiaría el orden a la persona sin que lo pida y con eso toda la plata de Deudas. Con una deuda no sale (6g). Tres rediseños para que Wilmer elija en la sección B (3); el prototipo construye el C base.

**F5 · Ajustes B, «solo lo tuyo; respaldo y datos aparte».** Al abrir: nombre y tus números con un solo «Guardar»; **idioma y tema arriba** (a 320 quedaban escondidos); al final dos filas-puerta: «Tu respaldo ›» **sin estado** (no dice «Apagado»: el spec no ofrece «Conectar otro teléfono» a la beta) y «Más ›» (no «Datos»; el subtítulo no dice «borrar todo»), que abre moneda, ejemplos, archivos, recorrido y, de último y en rojo (`--red` como texto; 5,6:1 de noche), «Borrar todo». Tres rediseños para elegir en la sección B (4); el prototipo construye B.

**F6 · Bolsa de plata, con el símbolo de tu moneda.** El ícono de Tu plata es una bolsa amarrada arriba (trazo SVG en `renderNav()`, interfaz, no ilustración) con el símbolo de la moneda en la panza, **dinámico**: con colones «¢»; con otra moneda, el símbolo de esa moneda (`$`, `€`, `£`, `¥`; con «MX$», «$»). Wilmer: «los pequeños detalles realmente importan». Esto amplía v7.31 (el ¢ ya no está solo en el tarrito): decisión de Wilmer, 2026-10-01. La pestaña sigue siendo «Tu plata». El símbolo va como texto en el SVG (regla 8: el código no dibuja ilustraciones; un glifo no es ilustración).

**Minicuotas · Opción A, «Compra a cuotas».** Tercer tipo de deuda, con **tres cajas**: cuánto pagás al mes, cuántas cuotas faltan, qué día toca pagar. La app deriva saldo (cuota × cuotas que faltan), tasa 0 y «cuota»; el motor no cambia. Ayuda del tipo: «tasa cero, minicuotas, Credix, crédito de tienda». Si la compra cobra interés, es «Préstamo» (D5), y la app lo dice en la ayuda. **D1 = no:** lo de más no va a una compra a cuotas mientras haya otra deuda con interés (`rank` y `pruebas/mathcheck.py` cambian en el mismo commit, regla 10); si solo quedan compras a cuotas, lo de más sí va a la más chica. **D2:** las cuotas cuentan en el total de horas y en el tarrito; no en la frase grande de Hoy. Deudas las agrupa: «Tus cuotas · ₡165,000 al mes» con una fila por compra. Hoy avisa cuando una termina este mes; la frase no es «se te cae una» (Wilmer: «pésimo wording»): opciones en la sección B (5). `okShared`/`okFile`, el respaldo y la fusión aceptan el tipo (`type:'cuotas'`); un plan viejo sin el tipo sigue válido. **Pendiente que no frena el prototipo:** la foto del estado de cuenta de la hija (si las cuotas van dentro del pago mínimo de la tarjeta, anotarlas aparte cuenta doble); mientras, el paso 1 lo dice en una línea: «Si esta cuota ya viene dentro del pago mínimo de tu tarjeta, no la anotés aparte».

### B. Lo que Wilmer todavía elige (el prototipo construye la primera opción; las otras van en maquetas)

1. **La palabra para lo que pagás arriba de los mínimos** (fila 2 de Tu plan; «extra» queda reservado para «Me cayó plata extra» desde 6e7 A, así que repetirla aquí vuelve a mezclar las dos cosas): (a) **«Lo de más»** (calza con la pregunta «¿Cuánto más podés pagar?»; tica; la usa el prototipo), (b) «El empujón» (imagen clara, cálida; no es palabra de banco), (c) «El extra» (la de Wilmer; corta; choca con la plata que cae). Filas: «Tus pagos · ₡175,500» / «Lo de más · ₡84,500» / «Al mes, en total · ₡260,000».
2. **Dónde vive «Me cayó plata extra» en Hoy A:** (a) **fila-puerta chica debajo de la tarjeta del pago, siempre visible: «¿Te cayó plata extra? ›»** (no se pierde, no compite con «Ya pagué»; la usa el prototipo), (b) solo después de tocar «Ya pagué», en la confirmación («¿Te cayó plata extra este mes?») y en la hoja de la lista del mes (se pierde para quien nunca paga desde Hoy), (c) en Tu plata, como fila de «Cuando te pagan», y en la hoja de la lista (fuera de Hoy; la persona no la busca ahí).
3. **Camino C, tres rediseños** (maquetas HTML con captura, en la página de resultados): (a) **tarjeta y un sí:** la propuesta en una tarjeta azul con «Dale, por esa» y la otra como fila-puerta abajo (la C del abanico, mejorada); (b) **una frase y dos botones:** «Empezamos por Tarjeta BAC: te ahorra ₡404,354. ¿Dale?» con «Dale» grande y «Mejor la otra» como botón suave al lado (híbrido B/C; la otra queda a un toque sin leer); (c) **dos filas con un número cada una:** «Por la más cara · te ahorra ₡404,354 ✓ sugerida» / «Por la más pequeña · la ves en cero en 4 meses», tocás una y «Seguir»; la comparación a la vista sin hoja. Las tres respetan 6e7 A y los dos estados de arriba.
4. **Ajustes B, tres rediseños:** (a) **B tal cual** (tus números arriba, dos filas abajo); (b) **B con una fila por dato:** cada número es una fila-puerta («Día de pago › 15») que abre una hojita de un solo dato con «Guardar» (lo que pidió la hija; sin campos a la vista); (c) **B en dos pantallas:** la primera solo con idioma, tema y «Tus números ›»; la segunda con los campos; respaldo y «Más» al final de la primera. Todas con el rojo de «Borrar todo» de último.
5. **«Compra a cuotas», tres rediseños y la frase de Hoy:** (a) **A tal cual** (tres cajas, grupo en Deudas, aviso en Hoy); (b) **A con «¿Otra?»:** después de guardar una compra, «¿Otra compra a cuotas?» antes de salir (la hija tiene muchas); (c) **A con la lista corta en Deudas:** el grupo cerrado muestra solo «Tus cuotas · ₡165,000 al mes · 6 compras · la próxima termina en octubre» y se abre al tocar. Para la frase de Hoy cuando una termina este mes: (i) **«Este mes terminás una: Zapatos. Desde noviembre te quedan ₡15,000 más al mes.»** (la usa el prototipo), (ii) «Zapatos: última cuota este mes.», (iii) «Una menos este mes: Zapatos.», (iv) «Este mes cerrás Zapatos.».

### C. Cómo se prueba antes de decidir nada más

- **Prototipo funcional** en la rama (`claude/dreamy-faraday-wt46rh`), publicado aparte como artefacto para abrirlo en el teléfono de Wilmer sin tocar `main`. Datos de ejemplo a mano para probar sin anotar nada.
- **Agentes:** la tester real (T1) y su hija (T2), construidas desde `00-sesion-beta-tester.md`, más ocho personas elegidas de la prueba del presupuesto (una por grupo, con las que menos coincidieron entre sí). Tareas cerradas con acierto medible, en el prototipo, con Playwright: cambiar el idioma, anotar un pago, decir cuánto toca pagar este mes, elegir por cuál empezar, encontrar el día de pago en Ajustes, decir qué es el ícono de Tu plata, anotar una compra a cuotas. Un adversario por frente intenta hacer que la opción falle (320 px de noche, seis deudas, sin salario, una sola deuda).
- **Página de resultados** (artefacto) con lo que dijo cada persona, el acierto por tarea, las maquetas de la sección B con sus capturas, y lo que se rompió.
- Los agentes son el mismo modelo que escribió las opciones: sirven para ordenar y para encontrar dónde se rompe, no para decidir empates. La prueba de 10 minutos con cinco personas reales (ABANICO.md, sección 7) sigue pendiente y es la que decide.

### D. Lo que no cambia con esto

6e7 A (al revisar, arranca tu camino); 6g (una deuda salta el paso 4); 6e9 A (préstamo cuota, tarjeta mínimo); regla 7 (todo texto nuevo con su inglés antes del commit; «cuota» de tarjeta en inglés es «minimum payment»); regla 8 (los íconos son interfaz, trazo SVG); regla 10 (`rank` y `mathcheck.py` juntos); 6j (no se ofrece «Conectar otro teléfono» a la beta). Progreso A y C, Camino A y B, Hoy B y C, Ajustes A y C, los íconos A, B y D, y las variantes B y C del primer uso quedan descartadas por Wilmer el 2026-10-01; sus maquetas siguen en `docs/investigacion/2026-09-30/simplificar/fase3/`.

### E. Orden de construcción del prototipo

Dos carriles en paralelo (cada paso con su adversario y sus pruebas), y una sola unión al final: carril 1: F1 letra B → F3 (G0, D1 dinámico, D2 en dos lugares) → Hoy A → Progreso B; carril 2: puerta única + Ajustes B + bolsa → Camino C + D3-A → Compra a cuotas → F2 (lo compartido de A y el nombre al llegar a Hoy). Después: unión, suite completa de CLAUDE.md leída valor por valor, `/code-review`, versión y caché, publicación del prototipo, agentes, página de resultados. Las versiones (v7.52 en adelante) se numeran al unir, un commit por cambio.

### F. Reglas que salieron al construir el prototipo (2026-10-01; esperan el visto bueno de Wilmer con el resto de 6l)

El spec 6l no las decía y los agentes tuvieron que decidirlas. Están construidas en la rama del prototipo (`proto/union`); se anotan aquí por la regla 1.

- **Una deuda en ₡0 ya terminó.** «Terminás todo» y la línea del paso 2 no cuentan una deuda que ya quedó en cero este mes (antes corrían la fecha un mes).
- **Un pago a medias deja el resto para el mes que viene.** Con la última cuota pagada a medias, Hoy no dice «Este mes terminás una»; la hoja, el calendario y el paso 5 dicen el mes siguiente, y todas las pantallas dicen el mismo mes.
- **La cuota del mes queda pendiente hasta que se anota**, y el paso 2 y el paso 5 corren un mes también para tarjetas y préstamos pagados este mes (el constructor lo marcó como SUPUESTO 33; es un cambio fuera del tipo nuevo).
- **Con la única deuda en ₡0**, «Todo lo de este mes está pagado» no lleva «Recordármelo en el calendario».
- **Una sola puerta** (`door()`): Hoy A y Progreso B usan la misma fila-puerta del paso «puerta única»; dentro de una tarjeta lleva una raya arriba.
- **Orden en Hoy:** el nombre (si falta), el pago, «¿Te cayó plata extra?», el aviso de compras a cuotas, las horas, «Hasta que te paguen».
- **Una compra a cuotas terminada** dice «ya la terminaste», sin «toca pagar el X»; una deuda en ₡0 dice «Esta deuda ya está en cero.».
- **Ajustes:** el campo del ingreso se llama «Lo que te llega al mes» (era «Salario neto al mes»).
- **«Los dos órdenes cuestan casi lo mismo en intereses»** cuando la diferencia es menor a una hora de trabajo (sin horas ni «caminos»).
- **«Esas van solas, con su cuota, mientras te quede una deuda con intereses»**: la frase solo dice lo que hace el motor (6l D1).
- **En inglés**, el día de la deuda lleva ordinal en todas partes («due on the 5th»), y lo de más es «what you add on top», no «extra».

### G. El recorrido no se mueve ni se rompe al bajar la pantalla (pedido de Wilmer, 2026-10-01, con dos grabaciones del prototipo en su iPhone)

Lo que se ve en los videos (cuadro por cuadro, 6 por segundo): con el recorrido abierto la página se puede bajar; el marco que ilumina y la tarjeta del recorrido se quedan atrás y después saltan, el marco termina alrededor de otra cosa («Ver los 3 pagos del mes», «Todo lo que estás pagando»), la tarjeta tapa lo que explica, y al soltar todo vuelve de golpe. En Deudas, el consejo «Tu plan» ilumina solo «₡520,000» y la tarjeta del recorrido tapa el resto de la tarjeta del plan.

Se construye en el prototipo:
- **Nada se queda atrás ni salta.** El marco y la tarjeta del recorrido van pegados a lo que iluminan mientras la pantalla se mueve (o la pantalla no se mueve mientras el paso está abierto: lo decide la investigación, con lo que funcione mejor en Safari del iPhone). Sin saltos al soltar.
- **Animaciones suaves:** al pasar de un paso a otro, el marco se desliza y cambia de tamaño (transformaciones, 250–350 ms); la tarjeta se desvanece y aparece donde va. Con «reducir movimiento», sin animación.
- **La tarjeta del recorrido nunca tapa lo que ilumina:** va arriba o abajo según dónde haya lugar; si lo iluminado es muy alto, la tarjeta va abajo, fija, y lo iluminado arriba.
- **«Tu plan» muestra la tarjeta entera**, no solo el monto. El monto se destaca de otra forma, y hay cuatro formas para que Wilmer elija probándolas en el teléfono (el prototipo trae un selector solo para esto): (A) la tarjeta entera iluminada y el monto con un subrayado de color que se dibuja una vez; (B) la tarjeta entera y el monto con un fondo de resaltador detrás, como marcador; (C) la tarjeta entera y el monto que crece un poco y vuelve, una vez; (D) la tarjeta entera y una etiqueta corta con flecha que señala el monto («Esto pagás al mes»).
- Lo mismo vale para todos los pasos y consejos de las cuatro pestañas.
- **«Más abajo» se queda como está** (Wilmer, 2026-10-01: le gusta, aunque tape una línea al abrir).

### H. El anillo de «Debés en total» se dibuja al aparecer (pedido de Wilmer, 2026-10-01; v7.53 en el prototipo)
- Al abrir la hoja, el anillo se dibuja en un solo barrido en el sentido del reloj, desde arriba, de ~1 s, que frena al final. Cada pedazo empieza donde terminó el anterior.
- Cada porcentaje aparece (fundido de 300 ms) cuando llega su pedazo. El total del centro aparece al empezar.
- Con «reducir movimiento» sale quieto y completo. Al final queda exactamente igual que sin animación (la prueba lo mide).
- Se repite cada vez que la hoja se abre, también al volver a ella desde el historial de una deuda.
- Prueba: `pruebas/anillotest.py`.

### I. La balanza de «Tu plan» desentona con el arte nuevo (2026-10-01)
Prompts para ChatGPT en `arte/prompts/plan-v753.md`: (1) cambiarla por un chorreador de café, recomendado; (2) redibujar la balanza con la línea y los colores de las piezas nuevas. Wilmer genera, mira a 96×72 y elige; después noche con `herramientas/noche_nueva.py`.

### J. Destacar el monto de «Tu plan»: forma D (Wilmer, 2026-10-02)
- **Decidido:** la forma D, la etiqueta «Esto pagás al mes» («This is what you pay each month»). Wilmer: «estamos con el prototipo y la etiqueta opción D, eso sí, prefiero que la pongas a la derecha del número, así no tiene un texto compitiendo abajo».
- **Medido antes de construir (Chromium, ejemplo «base»):** a la derecha del número no cabe mientras la balanza esté al lado: el número mide 131 px, la etiqueta 147 px en español y 244 en inglés, y al lado de la balanza quedan 147 px a 320, 202 a 375, 217 a 390 y 257 a 430. Sin la balanza, en español cabe desde 375; en inglés no cabe en ningún teléfono.
- **Visto en su iPhone (Wilmer, 2 oct, enlace de prueba):** «Me gusta pero centrala». Pendiente: confirmar qué se centra (ver opciones con capturas) antes de pasarla a su enlace.
- **Decidido después (Wilmer, 2 oct):** la etiqueta va **a la derecha del número, en dos líneas** («Esto pagás / al mes»; inglés «Your monthly / payment», texto de Wilmer que reemplaza «This is what you pay each month»), y **la balanza se quita de la tarjeta de Tu plan** («creo que la balanza la podríamos quitar? es realmente espacio muerto»). El paso 5 de Armá tu plan conserva su balanza. Así cabe desde 375 px en los dos idiomas, también con montos de siete cifras; **a 320 no cabe** (faltan 4–43 px) y la etiqueta baja con la flecha hacia arriba. Prueba: `pruebas/etiquetadtest.py`.

### K. La deuda del inicio se cuenta dos veces (Wilmer, 2026-10-02) — DECIDIDO: opción recomendada
- **Decisión (Wilmer, 2 oct):** la recomendada (se quita al guardar la primera deuda propia y al abrir la app). «No quiero que se haga una mala mate, solo que revisemos bien el escenario que te dije, porque ayer me pasó probando el prototipo: la deuda del inicio se sumó y apareció cuando ya terminé de hacer el paso a paso de mi plan.» **Ojo:** eso es por Armá tu plan, no por Deudas; la reproducción de abajo no lo encontró por ese camino. Antes de construir se busca y se reproduce el camino de Wilmer.
- **Lo que vio Wilmer:** «si yo puse 100 mil y tengo 50 y 50 de deudas de forma específica, me dice que son 200 mil en total».
- **Reproducido (Chromium, `proto/union` 5a8901a):** bienvenida con 100 000; después «+ Agregar deuda» en Deudas dos veces con 50 000. Quedan tres deudas: «Todas mis deudas» 100 000, la tarjeta y el préstamo; el total da 200 000. Por Armá tu plan no pasa: al terminar quita la deuda de la bienvenida y el total da 100 000.
- **Por qué:** la hoja de deuda nueva de Deudas (`debtSave`) no quita la deuda de la bienvenida; solo Armá tu plan (`wizOpen` y `wizFinish`) la quita.
- **Propuesta (recomendada):** al guardar la primera deuda propia desde Deudas, la deuda de la bienvenida se quita, igual que en Armá tu plan. Los pagos que se anotaron a «Todas mis deudas» quedan en el historial con ese nombre, como ya pasa al terminar Armá tu plan. Si lo anotado suma menos que lo de la bienvenida, el total baja a lo anotado: la app cuenta lo que está escrito.
- **También los datos que ya están mal guardados (hallazgo del revisor):** quien ya cayó en esto (tu teléfono, la beta) tiene guardadas las dos cosas, y lo mismo puede llegar al restaurar un archivo o desde otro teléfono, donde la hoja de deuda nueva no corre. Propuesta: al abrir la app, si está la deuda de la bienvenida **y además** alguna deuda propia, la de la bienvenida se quita. Otra forma de arreglarlo hoy, sin código: pasar una vez por Armá tu plan.
- **Lo que no cambia:** el plan sigue sin armar (la tarjeta «Armá tu plan» sigue en Hoy y en Deudas hasta que lo terminés); el pago al mes que pusiste en la bienvenida se queda, y si queda por debajo de los mínimos sube a los mínimos, como hoy; el camino (bola de nieve) no cambia. Si la deuda nueva no se puede guardar, no se quita nada.
- **Otra opción:** dejar la de la bienvenida con lo que falta (100 000 − lo anotado), con el nombre «Lo que falta anotar». Necesita texto nuevo y es una deuda que no existe; no la recomiendo.
- **Sin texto nuevo** en la recomendada.
- **Qué se encontró (workflow del 2 oct, 9 agentes, todo en Chromium):** tres caminos reproducidos y verificados por un segundo agente. (1) Por «+ Agregar deuda» en Deudas: el total doble dura hasta terminar Armá tu plan. (2) Dos copias abiertas a la vez (dos pestañas) con la bienvenida hecha otra vez en una mientras la otra está en Armá tu plan, y una recarga: al terminar queda «Todas mis deudas» y el total da 200 000; la app no escucha los cambios de otra copia y restaura un borrador viejo. (3) «Ya pagué» a «Todas mis deudas» antes de Armá tu plan (el recorrido invita a tocarlo): al terminar, «Todas mis deudas · pagado el 2» aparece en la lista del mes y en el paso 5, y «Este mes pagás» suma lo pagado más los mínimos. El total queda bien; lo que se suma es el pago. Es **D1**, y es el que más calza con lo que contó Wilmer (falta que confirme).
- **Construido en `proto/l-cambiar`:** se quita al guardar una deuda nueva en Deudas, al terminar Armá tu plan (cubre el camino 2), al abrir la app y al restaurar un archivo. Lo que llega del respaldo de otro teléfono se arregla al abrir la app la próxima vez (tocar la fusión del respaldo es más riesgoso). **Regla agregada al construir:** si a «Todas mis deudas» le cambiás el nombre o el saldo en su hoja, pasa a ser tuya y ya no se quita sola. El camino 3 (D1) no se arregla con esto.
- **Arreglos de la revisión adversarial (2 oct, antes de que llegara a Wilmer):** la de la bienvenida solo se quita si hay una deuda propia **con saldo** (con «Guardar» vacío o una tarjeta ya pagada se quitaba y el total quedaba en ₡0 con logros regalados); una «Todas mis deudas» que ya tiene otro nombre (datos de la versión anterior) es propia y no se borra al abrir ni al restaurar; pasarla a compra a cuotas también la hace propia; en el respaldo, si un teléfono la quitó y el otro la hizo suya, no gana el borrado (único cambio en la fusión, solo para esa deuda). La tarjeta «Armá tu plan» deja de decir «Hoy tu plan usa un solo total» cuando ya no está esa deuda y usa la frase de Próximos pasos («Anotá tus deudas una por una y elegí cómo pagarlas»).

### L. «Cambiar» en el último paso de Armá tu plan te devuelve al último paso (Wilmer, 2026-10-02) — DECIDIDO: puntos 1 a 5
- **Decisión (Wilmer, 2 oct):** puntos 1 y 2 («ok probemos a ver si se alinea a mi visión»). Tocó el «Cambiar» de «Lo de más» (confirmado). Texto: «Volver a tu plan» («ponlo a ver qué tal, pero podría ser dinámico, ¿no?»): se construye fijo y se proponen variantes dinámicas aparte.
- **Lo que vio Wilmer:** «cuando le doy cambiar a una deuda, cuando la cambio en el step final, tengo que volver a pasar todos los pasos en vez que solo me lleve al step final que es donde estaba».
- **Cómo está:** el paso 5 («Así arrancás») tiene un solo «Cambiar», el de «Lo de más», que lleva al paso 2; de ahí hay que tocar «Siguiente» en los pasos 2 y 3 y volver a elegir camino en el 4. Las deudas del paso 5 no se pueden tocar: para cambiar una hay que tocar «Atrás» hasta el paso 1 (cuatro veces, o tres si no hay camino que elegir) y volver a pasar por todos.
- **Supuesto, sin confirmar con Wilmer:** «cambiar a una deuda en el step final» puede ser ese «Cambiar» de «Lo de más» o que quiso cambiar una deuda y no había cómo. La propuesta cubre las dos.
- **Propuesta:**
  1. Lo que se abre desde el paso 5 vuelve al paso 5 al guardar. El botón de ese paso dice «Volver a tu plan» en vez de «Siguiente» (texto nuevo: «Volver a tu plan» / «Back to your plan»; «Listo» se confundía con «Empezar mi plan»).
  2. Cada deuda de la lista «Este mes pagás…» del paso 5 se puede tocar: abre esa deuda en el paso 1 para cambiarla, y al guardarla vuelve al paso 5. Usa el mismo estilo de fila tocable que ya tiene Tu plan.
  3. **Excepción:** si el cambio hace que aparezca o desaparezca la elección de camino (bola de nieve o avalancha, paso 4), se pasa por el paso 4 antes de volver al 5. Si no, el plan podría quedar con un camino que la persona no eligió.
  4. Si la persona entra por «Atrás», todo sigue como hoy.
  5. Si desde ahí quita todas las deudas, sale el error que ya existe («anotá al menos una deuda») y no vuelve al paso 5.
- **Texto nuevo:** «Volver a tu plan» / «Back to your plan» (paridad ES/EN, regla 7).
- **Construido en `proto/l-cambiar` (2 oct):** puntos 1, 2, 3 y 5. **Agregado al construir (no estaba en la propuesta; Wilmer lo ve en el enlace de prueba):** estando en un paso abierto desde el paso 5, «‹ Atrás», «Cancelar» y el atrás del teléfono también vuelven al paso 5 (cuenta como un nivel más hondo que el paso 5; si no, el atrás del teléfono saltaba varios pasos). El punto 4 se cumple: si llegás al paso 1 o 2 con «‹ Atrás» desde el paso 5, «Siguiente» sigue el orden de siempre. La fila de una deuda quitada con pago de este mes (D1) no se toca y no lleva «›».
- **Arreglo de la revisión adversarial:** quitar todas las deudas desde el paso 5 dejaba a la persona sin salida (Atrás y recargar volvían al paso 1); ahora, sin deudas, Atrás sigue el orden de siempre (paso 0, «Ahora no»).
- **«Dinámico» (Wilmer: «podría ser dinámico, ¿no?»):** hoy el botón ya cambia según de dónde venís («Volver a tu plan» solo si viniste del paso 5; si no, «Siguiente»). Variantes por proponer: que diga el monto mientras escribís («Ver mi plan con ₡20,000 al mes»), o que diga si cambió algo («Volver a tu plan» sin cambios, «Ver mi plan nuevo» con cambios). Esperan su elección.

### M. Montos con separador de miles y decimales en los campos (Wilmer, 2026-10-02) — DECIDIDO: recomendada, después de K y L
- **Decisión (Wilmer, 2 oct):** se hace después de K y L, por separado y primero en el enlace de prueba. La forma es la de hoy, «₡520,000», también en los campos. Las pantallas siguen sin decimales.
- **Lo que pidió Wilmer:** «agreguemos comas y decimales cualquier lugar donde vayan montos, porque así el usuario no tiene que estar contando cuántos ceros pone». Sobre el inglés: «sería aplicar la inversa, puntos y decimales con comas».
- **Corrección a lo del inglés:** es al revés. En inglés de EE. UU. se escribe 1,234,567.89 (coma para miles, punto para decimales), y eso es lo que la app ya muestra **en español** (`money()` usa `en-US`: «₡520,000»). La forma «1.234.567,89» es la de España (`es-ES`). Para Costa Rica, el estándar de formatos CLDR que usan los teléfonos y navegadores da «1 234 567,89» (espacio para miles, coma para decimales); qué forma usan los bancos y la gente en Costa Rica no lo verifiqué. Hoy la app usa la misma forma en los dos idiomas, así que con esto no hace falta invertir nada.
- **Cómo está:** los campos de monto se escriben sin separador («520000»). Al leerlos (`num()`), la app ya acepta «520,000», «520.000», «1.234,56» y «1500,5».
- **Propuesta (recomendada):**
  1. Mientras la persona escribe, el campo pone la coma de los miles: «520000» se ve «520,000». Es la misma forma que el resto de la app.
  2. **Decimales:** hoy la app muestra todos los montos sin decimales, también en dólares (`money()` redondea). Recomendado: el campo no agrega «.00»; si la persona escribe decimales («1,500.50»), se aceptan como hoy y se ven en el campo, pero las pantallas siguen redondeando. Los campos de tasa (%) ya aceptan decimales y no cambian.
  3. **El teclado:** algunos campos de monto usan `inputmode="numeric"` (el monto de la bienvenida, «Lo de más», el ahorro, el aguinaldo) y los de las hojas usan `inputmode="decimal"`. Por lo que sé, en iPhone `numeric` muestra solo dígitos, sin coma ni punto (no comprobado en iPhone). Para poder escribir decimales en todos, esos campos pasan a `decimal`. **Riesgo, no comprobado en iPhone:** con `inputmode="decimal"` la tecla de decimales del iPhone depende de la región del teléfono (coma en muchas regiones de habla hispana, punto en EE. UU.). Si la tecla es coma, choca con la coma de los miles. Regla propuesta: la coma de los miles la pone siempre la app. Cuando la persona toca la tecla de coma o punto, la app la toma como decimal y después de ella acepta dos números como máximo. Así «1,50» seguido de un 0 no se convierte en 1,500.
  4. **Riesgos de construirlo (revisor):** el cursor puede saltar al final cuando la app reescribe el campo (conocido en iPhone, no comprobable aquí); el valor que trae el campo al abrir una hoja tiene que escribirse con la misma forma, si no la app cree que lo cambiaste (`edited()`, regla de v7.43 de guardar solo lo cambiado). Va con una prueba que escriba número por número, a 320 px y de noche, y primero al enlace de prueba.
  5. **Cuándo:** recomiendo hacer K y L primero, que son arreglos, y M después por separado, porque toca todos los campos de monto de la app.
- **Otra opción:** mostrar decimales en todas las pantallas («₡520,000.00»). Más largo en cada número, y en colones casi nadie usa céntimos.
- **Otra opción:** la forma de Costa Rica según CLDR («520 000» y «1 234,56»). Cambia cómo se ven todos los montos de la app, no solo los campos. Decide Wilmer.
- **Sin texto nuevo.**
- **Ajuste a futuro (anotado, no se construye):** elegir la forma de los números en Ajustes.

### N. Decisiones de Wilmer del 3 oct sobre K, L, D1 y la etiqueta D
- **Lo que le pasó el 1 oct (nota, sin acción):** «al parecer no me ha pasado en este momento, dejemos una notita por aquello y sigamos adelante». Quedan anotados los dos caminos que lo reproducen (6l K): «Ya pagué» antes de Armá tu plan (D1) y el prototipo abierto dos veces. Si vuelve a pasar, mirar primero esos dos.
- **K, total cuando anotás menos de lo que dijiste en la bienvenida:** Wilmer no quiere que el total baje a lo anotado sin más (eligió «explicame otra opción»). Opciones en estudio, sin construir: (b) la de la bienvenida se queda con la diferencia como «Lo que falta anotar» y se va sola cuando lo anotado la alcanza; (c) al anotar la primera deuda propia, preguntar si ya están todas. Las dos piden texto nuevo; (b) además decide qué pasa con el pago al mes de esa deuda.
- **K, regla «si le cambiás el nombre o el saldo, ya es tuya»:** aprobada, **con aviso a la persona** (texto por aprobar).
- **L, «Cambiar» de «Lo de más» en el paso 5:** Wilmer prefiere cambiarlo **ahí mismo**: el monto se vuelve un campo vacío, la persona escribe, toca Intro (o «Listo» del teclado del iPhone), se cierra el teclado y sigue en el paso 5 con todo recalculado. «Volver a tu plan» queda solo si no se puede. Las deudas del paso 5 siguen abriendo su formulario (tienen varios campos).
- **D1:** queda esperando, ligado a la nota del 1 oct.
- **Logo (pedido de Wilmer, 3 oct):** «que no importa dónde se esté, cuando un usuario toque el logo o nombre del app, vuelva a Hoy». Hoy el logo ya lleva a Hoy desde las pestañas, pero no desde Armá tu plan (la revisión vio que ahí no hace nada). Falta definir qué pasa con lo que está a medias (Armá tu plan guarda borrador; una hoja abierta se cierra) y si aplica en la bienvenida. Por construir.
- **Respuestas del 3 oct (segunda tanda):** aviso de K-5 aprobado («Listo: ahora "{nombre}" cuenta como una deuda tuya.» / «Done: "{name}" now counts as one of your debts.»); «Lo de más» en el mismo paso se guarda con «Listo», Intro o al tocar fuera; el logo vuelve a Hoy también desde Armá tu plan (lo que llevabas queda como borrador) y en la bienvenida no hace nada. K-1 se le explicó con una imagen (falta su elección); K-2 depende de K-1.
- **Pantalla del nombre en la bienvenida (Wilmer, 3 oct):** «quiero que también volvamos a poner la pantalla del nombre en la bienvenida, me gustaba, aparte que es cute que se puedan poner emojis». Vuelve como estaba en v7.51 (opcional, con «Saltar»). Deshace la parte de 6l F2 que la sacó.
- **Límites del texto libre (Wilmer, 3 oct, por decidir):** hoy el nombre tiene tope de 30 caracteres; los nombres de deudas y de gastos del año no tienen tope. El HTML o el código escrito ahí no corre (regla 6, `esc()`, `seguridadtest.py`). Propuesta: nombre 30, deudas y gastos 40, los mismos topes para lo que llega de un archivo o del respaldo, y los emojis permitidos.
- **Decidido (Wilmer, 3 oct, tercera tanda):**
  - **K-1 a:** «Todas mis deudas» se queda con la diferencia como «Lo que falta anotar» / «Still to write down» (texto nuevo aprobado) y se va sola cuando lo anotado la alcanza o la pasa. El total no baja mientras anotás.
  - **K-2 a:** su pago al mes baja en la misma proporción que su saldo (si falta la mitad de la deuda, la mitad del pago). Es regla de matemática nueva: `mathcheck.py` tiene que cubrirla.
  - **Topes de texto (a):** nombre 30, deudas y gastos del año 40; los mismos topes para lo que llega de un archivo o del respaldo; emojis permitidos.
  - **Al pasar el tope (a, con una sacudida):** se corta en el tope sin texto nuevo, y la cajita se sacude un momento para avisar. Con «reducir movimiento», sin sacudida.
- **Decidido (Wilmer, 3 oct, cuarta tanda):** (1 b) si quitás una deuda propia con «Quitar», «Lo que falta anotar» vuelve a crecer como si no se hubiera anotado (mientras exista; si ya se fue o terminaste Armá tu plan, no vuelve). (2 a) con dos teléfonos, si uno la quita y el otro le cambió el nombre, se queda la del que la hizo suya. Meta de Wilmer: cerrar esto para el domingo 4 de octubre.
- **Etiqueta D:** opción **C** (la etiqueta alineada a la mitad del número; hoy queda ~4 px alta). A 320 no cambia (la etiqueta va debajo).

### O. Respuestas de Wilmer del 3 oct a la lista 1–23 (11 arreglos y D1–D11)
- **Arreglos aprobados:** 1 «Tu cuota»; 2 día 31 («si, solo usa el día que es»: en un mes de 30, todo dice 30); 3 «Seguir con»; 4 primer sticker, **y además** «que se puedan deslizar de forma lateral los stickers» (pedido nuevo, por definir dónde: la tira de Progreso o el álbum); 5 «Nada más que hacer»; 8 cuotas que faltan («necesito que matcheen»: «faltan N», el calendario y «Terminás en» cuentan igual); 9 pago de más como «Intereses»; 11 «la que cobra más intereses» (arreglo propuesto: con tasas iguales o «No la sé», usar la frase que ya existe «Da casi igual por cuál empezar…», sin texto nuevo).
- **6 y 7 (recorrido):** Wilmer no los entendió; se le explican otra vez.
- **10, el día que viene con «1»:** «que no puedan usar más de 31 días, o ¿qué tal si al tocarlo usamos el scroller nativo?»; **10.1:** «para donde se usan fechas, usamos el scroller nativo». Propuesta: el día de pago como lista 1–31 (en iPhone abre la rueda nativa); las fechas ya usan el selector nativo de fecha.
- **D1 (12):** «sería un b+c»: sí, la opción e (b cuando lo pagado alcanza para el mes; si no, preguntar como en c). Por confirmar.
- **12.1:** en el paso 2 sale «Ojo: con eso la deuda no termina de bajar…» y Wilmer dice que «Siguiente» no lo deja pasar. En Chromium «Siguiente» sí avanza, pero el paso 5 termina en «Con este pago la deuda no termina de bajar… Volvé al paso 2» sin botón para empezar. Falta su captura para saber cuál de las dos cosas le pasa.
- **D2 (13):** «Más abajo» se va solo a los 6–7 s (no a los 3).
- **D3 (14):** palabras neutras; Wilmer pregunta si conviene preguntar «asalariado o independiente». Por responder.
- **D5 (15):** sí. **D6 (16):** «una fila por dato no me mata, ¿opciones?». Por responder. **D7 (17):** sí, «pensando en cuotas y con mate que matchee». **D8, D9, D10, D11 (18–21):** sí a las recomendadas.
- **22 (Armá tu plan y lo que falta):** «faltan de anotar me suena más»; se entiende como la opción b (se queda lo que falta también al terminar Armá tu plan). Por confirmar si además pide el nombre «Faltan de anotar».
- **23 (error de dedo):** no la entendió; se explica otra vez.

### P. Segunda tanda de respuestas (Wilmer, 3 oct)
- **6 dedo apoyado, 7 brinco, 23 error de dedo, 14 sin salario:** «intentemos pero dejémoslo fácil de quitar si no me gusta». Se construyen con la recomendada (6: la página no se mueve mientras sale el consejo; 7: al cerrar la hoja te quedás donde estabas; 23: «Faltan de anotar» vuelve al corregir un error de dedo; 14: sin pregunta nueva, palabras que sirven para todos), cada una en su commit y detrás de un interruptor en el código para quitarla sola.
- **11:** sí («Da casi igual por cuál empezar», frase que ya existe).
- **22:** sí, y el nombre pasa a **«Faltan de anotar»**. **Regla de Wilmer para todo el proyecto:** «siempre me inclino a la menor cantidad de palabras y deberías pensar así para este proyecto».
- **4 (stickers):** se deslizan de lado en la tira de Progreso, «que se deslice correcto».
- **12.1:** pregunta por qué no deja pasar cuando los intereses le ganan al pago (se le explica y se proponen opciones).
- **16 (Ajustes):** pide ver cómo se verían a y b antes de elegir. **23:** pide un antes y después.

### Q. Tercera tanda (Wilmer, 3 oct)
- **16 Ajustes: opción a, «definitivamente».** Una fila por dato (dato a la izquierda, valor a la derecha, «›»); tocar abre una hoja chica con un solo campo y «Guardar». Quedan «Tu respaldo» y «Más» como hoy. Montos con coma de miles en la fila. Nombre vacío: «—».
- **23 error de dedo: «dale».** Si al corregir el saldo de una deuda tuya vuelve a faltar plata contra lo de la bienvenida, «Faltan de anotar» vuelve con lo que falta (o0 − pagado − Σ saldos al anotar), detrás de un interruptor. El rojo y el verde de la imagen eran solo del ejemplo: la app no pinta «Debés». Propuesta para avisar que volvió: el mismo tipo de aviso que «ahora cuenta como una deuda tuya». Texto por aprobar.
- **12.1 «algo que se sacuda y sea más friendly»** (Wilmer teme que suene a rechazo y la gente deje la app). Propuesta por aprobar:
  - Paso 2: al tocar «Siguiente» con muy poco, el campo se sacude (la misma sacudida de los topes, sin ella con «reducir movimiento») y debajo sale una frase corta con un botón que pone el monto.
  - Pasos 4 y 5: en vez del aviso sin salida, la misma frase con el mismo botón; al tocarlo se ve el plan.
  - El monto es lo de más mínimo que hace bajar la deuda con el mismo criterio del paso 4 (una función, no copiada).
- **Aprobado (Wilmer, 3 oct, «lesssssgo»):** aviso del 23 «Volvió «Faltan de anotar»: {amt}.» / «“Still to write down” is back: {amt}.» («a ver qué tal»). 12.1 con la opción a en los pasos 2, 4 y 5: «Con {need} al mes ya empieza a bajar.» y botón «Usar {need}» / «With {need} a month it starts going down.» y «Use {need}».
- **Reglas que salieron al construir 6l Q (prototipo v7.55, `proto/l-cambiar` @ 475c08b; esperan el visto bueno de Wilmer):**
  - `{need}` se redondea hacia arriba a mil en colones y a diez en otras monedas (a mil, en dólares diría «Usar $1,000» cuando faltan unos $50).
  - El botón «Usar {need}» va lleno (el suave no se distinguía dentro de la caja); la frase no va en rojo.
  - Al terminar Armá tu plan, lo que pagás al mes es el total que viste en el paso 5, y el pago de «Faltan de anotar» sale de ahí. **Corregido en la revisión de v7.55:** el paso 5 cuenta «Faltan de anotar» y se guarda lo que dice; solo puede subir si llega algo de otro teléfono con Armá tu plan abierto.
  - El error de dedo (23) salta solo al corregir el saldo en la hoja de la deuda; corregirlo dentro de Armá tu plan actualiza lo anotado pero no trae de vuelta «Faltan de anotar». Quitar a mano «Faltan de anotar» la borra para siempre. Lo necesario para que vuelva viaja en el respaldo (`onbGone`); un teléfono con una versión vieja lo borra al sincronizar hasta que se actualice.
  - En Ajustes (16a), un nombre largo baja de renglón en la fila a 320 px. Desde el recibo de Tu plata, «Lo que te llega» y «Ahorro» abren directo su hoja chica. Se quita «Tus números» (`set_numbers`).
- **Arreglos de la revisión de v7.55 (3 oct; 4 revisores con verificador, revisor-entrega y revisor-iphone; resultados en el scratchpad `revq/resultado.json`, se copian a `docs/investigacion/2026-10-03/revision-v755/`):**
  - **Armá tu plan cuenta «Faltan de anotar»** (cierra el «Abierto» de arriba; regla 10). Los pasos 2, 4 y 5 calculan con ella (la misma función que la quita o la deja, sin copiarla); en el paso 5 sale como fila fija con su pago, sin texto nuevo; lo que se guarda es lo que dice el paso 5 (total, pago de cada deuda y fecha). «Usar {need}» también la cuenta, así que un plan aprobado siempre termina.
  - **«Revisar mi plan» con «Faltan de anotar»:** el paso 2 trae lo de más guardado; pasar sin tocar nada no cambia el plan.
  - **Lo pagado nunca vuelve como deuda.** Al corregir el saldo de una deuda tuya, lo anotado (`b0`) se corrige por la diferencia (saldo nuevo − saldo anterior), no se reemplaza por el saldo actual; así el error de dedo (23) no trae de vuelta lo que ya pagaste. Al quitar una deuda tuya a la que le pagaste, «Faltan de anotar» crece solo con lo que todavía debía, no con lo pagado.
  - **Dos teléfonos con versiones distintas:** el nombre nuevo no puede hacer que una versión vieja tome «Faltan de anotar» como deuda propia.
  - **Paso 2 cuando 0 no alcanza:** no se ofrece «Nada por ahora» ni la frase «Si ahora no podés, poné 0», porque el mismo paso no deja pasar con 0. Con lector de pantalla, la frase se anuncia.
  - **Ajustes (16a):** Idioma y Tema son filas con su valor («Español ›», «Claro ›»), como en la maqueta que Wilmer eligió; abren una hoja chica con el control de siempre, sin «Guardar» (el cambio se aplica al tocar). La primera fila no queda corrida por el dibujo.
- **Reglas que salieron al arreglar la revisión de v7.55 (`proto/l-cambiar`, 980269d y cierre e6f8b37; esperan el visto bueno de Wilmer):**
  - Lo que le pagaste a una deuda tuya que después quitaste sigue contando como anotado. Lo de la bienvenida no cambia, así que el pago de «Faltan de anotar» en proporción tampoco.
  - Si quitás «Faltan de anotar» a mano, queda una marca que viaja en el respaldo: no vuelve en ningún teléfono.
  - Lo que sale del teléfono (lo guardado, el respaldo y el archivo) lleva el nombre de antes, «Lo que falta anotar», para que una versión anterior no la tome como deuda tuya. Al abrir pasa a «Faltan de anotar», también lo guardado de la que se fue.
  - Paso 2 cuando 0 no alcanza: la pista queda en su primera frase, sin «Si ahora no podés, poné 0». No hay texto nuevo.
  - Pasos 4 y 5: si lo que pagás al mes quedó por debajo de los pagos (llegó algo de otro teléfono con Armá tu plan abierto), sube a los pagos más lo de más.
  - Con «Faltan de anotar» y una deuda tuya hay paso 4. Lo de más puede ir a «Faltan de anotar»; queda abierto.
  - «Deshacer» el pago que dejó «Faltan de anotar» en cero la trae de vuelta con lo que falta y su pago (6e5). Si la quitaste a mano, no.
  - Una deuda guardada sin lo anotado por una versión anterior cuenta con su saldo más lo que ya le pagaste. Una deuda en 0 sigue sin contar (K1, K4).
  - En dólares, lo de más guarda sus céntimos: «Revisar mi plan» y «Cambiar mi pago» sin tocar nada no cambian el plan.
  - Ajustes: sin día de pago dice el que usa la app (1); sin horas, «—»; el valor de cualquier fila baja de renglón si no cabe.
- **Decidido (Wilmer, 5 oct, «dale a todo»):** (1) lo de más **nunca** va a «Faltan de anotar»: va a tus deudas, y «Faltan de anotar» solo recibe su pago proporcional (cambia `rank`/`simulate` y `mathcheck.py` en el mismo commit; va con la tanda de matemática). El paso 4 no la ofrece ni la sugiere como primera. (2) El error de dedo (23) trae de vuelta «Faltan de anotar» solo si falta **₡5,000 o más** (en dólares, el equivalente que se fije al construir y se anote aquí); con menos, no vuelve y no sale aviso.

### R. Presupuesto en la app: A con tres cosas de D (Wilmer, 3 oct: «la a entonces, a ver qué tal nos va»)
- Base: la recomendación 3 de `docs/investigacion/2026-09-30/presupuesto-r2/SINTESIS-R2.md`. Tu plata sigue siendo la pestaña (A), con estas tres cosas de D: la lista empieza con «Te llega al mes»; una sola pantalla se llama «Tu mes» (el recibo de Hoy conserva «Te quedan…»); la fila «Lo que te queda» deja de tener cuadrito (texto plano). El ahorro se queda a la vista, como tarjeta.
- Se construye en el prototipo (`proto/l-cambiar`) después de la tanda de 6l Q. Antes: diseño elemento por elemento, textos nuevos en ES y EN (los menos posibles) y maquetas para que Wilmer apruebe. El diseño y las decisiones que salgan se anotan aquí antes del código.
- No es el presupuesto PRO aparte (6k): ese sigue sin aprobar.
- **Cómo se lee «una sola pantalla se llama «Tu mes»» (3 oct; aprobado por Wilmer con R1 a):** «Tu mes» nombra un solo lugar, la lista de Tu plata, y no una pantalla aparte (ni pestaña, ni hoja, ni enlace «Ver tu mes ›»). En la prueba con agentes simulados (no gente real), una pantalla aparte llamada «Tu mes» fue un segundo «Tu mes» y confundió a 35 de 36.
- **Diseño (3 oct; aprobado. Preguntas R1–R9 en `docs/investigacion/2026-10-03/presupuesto-a/para-wilmer.md`, con R para no confundirlas con las 1–9 de la lista de 6l):**
  - Siguen dos tarjetas. Arriba, «Lo que te queda»: el número y «Por semana: unos {week}…». Sin «Ver de dónde sale ›» (R2); la pestaña Hoy lo conserva.
  - La lista se llama **«Tu mes»** / «Your month» (R1 a), sin bajada. Reemplaza «Cuando te pagan, en este orden».
  - Filas, de arriba abajo:
    - «Te llega al mes» → la hoja del ingreso (R3).
    - «Lo básico» → igual que hoy.
    - «Tus deudas · Al mes, en total» → «Pagos de este mes» encima de Tu plata, sin ir a Hoy (R5). Sin deudas con saldo (R6 a), «Historial de pagos».
    - «Apartá tu ahorro de emergencia · {monto} al mes» → baja a la tarjeta del ahorro (R4 a). El monto va en dos renglones, «al mes» abajo; la fila no tiene más renglones que hoy, salvo en inglés a 320 con $50 o ₡500 (uno más).
    - «Gastos del año» → igual que hoy.
  - Al final, el total «Lo que te queda {monto}» / «No alcanza por {monto}». Es texto plano, con una raya más gruesa arriba, y no se toca. Reemplaza «Lo que te queda: unos {week} por semana.» (R8; cambia 6e9 B, punto 2).
  - El consejo del día va debajo del ahorro (R9).
  - Recorrido, paso 2: ilumina la lista entera, con «TU MES», y dice «Tu mes» / «Lo que te llega, menos lo que sale, es lo que te queda.».
- **La cuenta cuadra siempre (regla 10):**
  - «Te llega al mes» − filas = total = Hoy = recibo = paso 3 de Armá tu plan.
  - Una sola función da las cinco partes, cada una redondeada como `money()`. Con céntimos, el recibo de hoy dice ₡96,817 (la cuenta exacta, 96,816.98) y sus filas restan ₡96,816; con las partes redondeadas dice ₡96,816. Cambia ₡1 en Hoy, el recibo, «por día» y «por semana» (aprobado).
  - La parte de deudas: con deudas con saldo, el pago al mes. Sin deudas con saldo (R6 a), lo que pagaste (pagos que no son «extra») desde el último día de pago; desde el siguiente día de pago, 0. En Hoy, el recibo y Tu plata.
  - La fila «Tus deudas» sale solo si la parte de deudas es mayor que 0. Sin deudas con saldo dice «Tus pagos de este mes» con lo pagado, lleva «Pagadas este mes ✓» solo si lo pagado llega al pago al mes, y abre «Historial de pagos» (no «Pagos de este mes» ni «Cuánto pago al mes», que cuentan por mes del calendario). Si la última se pagó después del día de pago y antes de fin de mes, la fila sigue diciendo «este mes» hasta el siguiente día de pago: el «mes» es el período, como en el recibo.
- **Datos de ejemplo:** aguinaldo 0 en los 7 (R7). Del 1 de noviembre al 20 de diciembre, Hoy pide el aguinaldo.
- **Textos (aprobados):**
  - Nuevo: «Tu mes» / «Your month».
  - Recorrido, paso 2: «Tu mes» / «Your month» y «Lo que te llega, menos lo que sale, es lo que te queda.» / «What comes in, minus what goes out, is what you have left.».
  - Inglés: «What comes in each month» en lugar de «Take-home pay» (la fila y el recibo de Hoy) y de «Take-home pay a month» (la hoja del ingreso). Es el mismo texto de D3 en la lista de 6l: queda aprobado también para D3.
  - Con R1 (a) y el texto nuevo del paso 2, los cambios de D3 a «Cuando te pagan, en este orden» y a «Cuando te pagan» del recorrido quedan sin efecto: esos textos salen de la app. Lo demás de D3 sigue.
  - `per_mo_amt` lleva espacio duro en «al mes» / «a month». No se ve.
- **Va incluido (aprobado con «todas las recomendaciones»):** «al mes» nunca se separa del monto; «emergencia» no se parte a 320 px; de noche y a 320 px no se sale nada.
- **Detalles fijados al escribir las pruebas (3 oct; esperan el visto bueno de Wilmer):** un pago hecho el mismo día de pago usa el mismo corte de período que el recibo de hoy; sin lo básico, la lista no lleva total (como la maqueta R8); el consejo va justo debajo del ahorro (como R9); a 360 y 320 px el marco del recorrido puede dejar el total afuera; la bajada de Tu plata («qué hacer cuando te pagan») se queda hasta D3.
- **No entra:** una sola tarjeta (salvo R1 b), barra y puntos de color, hoja «Tu mes», partes de lo básico, signos «−», nombres nuevos en el recibo, línea que explique «Al mes, en total».
- **Va en otra tanda:** «Toca pagar el 20» sin mes, con el total en «Pagos de este mes». Adónde va la plata al terminar las deudas (R6 b).
- **Pruebas:** `pruebas/rtest.py`, r01–r21 y controles rc1–rc9. La escribe un agente que no construye, y cada caso falla contra la punta. Antes de construir, la suite tiene que pasar en la punta. En `475c08b`: `primerusotest` se cae (espera la primera pregunta y sale la pantalla del nombre, 6l N); `v729test` y `v734test` pasan. El resto de la suite, sin correr. `v734test` cambia a propósito cuatro clics (líneas 29, 53, 56 y 62).
- **Respuestas de Wilmer (3 oct):** «Vi todas las fotos y estoy de acuerdo con todas las recomendaciones»: R1 a, R2 sí, R3 sí, R4 a, R5 sí, R6 a, R7 sí, R8 sí, R9 sí, los textos y los céntimos. Se construye en `proto/l-cambiar` después de los arreglos de v7.55.
- **Detalles fijados al construir (5 oct, `proto/l-cambiar` @ 4a6c47c; esperan el visto bueno de Wilmer):**
  - **El recibo sin pago a deudas.** Cuando la parte de deudas es 0 (sin deudas con saldo y sin pagos en el período, o sin deudas nunca), el recibo de Hoy no muestra «Pago a deudas», como ya pasaba con «Ahorro» en 0. Antes decía «−₡0».
  - **Corte del período.** Sin deudas con saldo, lo pagado cuenta los pagos que no son «extra» con fecha desde el último día de pago (incluido) hasta hoy (incluido). Un pago con fecha futura cuenta desde su día. Un pago hecho el mismo día de pago entra en el período nuevo.
  - **Paso 3 de Armá tu plan.** Resta el ahorro escrito, redondeado como lo va a restar Tu plata. Se guarda lo escrito.
  - **El ✓ de «Tus deudas» sin deudas con saldo.** Sale si lo pagado llega al pago al mes menos ₡0.5 (la tolerancia del ✓ de Hoy). Con pago al mes 0 y algo pagado, sale ✓.
  - **El total de «Tu mes».** Negrita 700 y 17 px; las filas, 650. El monto del total va en la misma columna que los de las filas.
  - **Pagar desde «Pagos de este mes» abierta en Tu plata** vuelve a esa hoja, encima de Tu plata.
  - **Gastos del año.** Cada uno se redondea como su tarjeta (monto ÷ 12) y después se suman. Uno de una sola vez ya pagado no suma.
  - **«Apartado ✓» con el ahorro al mes en 0.** Sale solo si apartaste algo en el período.

### S. Cómo se construye la lista aprobada (O, P y Q; plan del 3 oct)

Base: las respuestas de Wilmer del 3 oct (O, P, Q) a los 11 arreglos y a D1–D11, más M. Plan detallado, con cada hallazgo de las dos críticas: `docs/investigacion/2026-10-03/lista-6l/plan-final.md`. Lo marcado **(espera)** no entra al código hasta que Wilmer conteste: textos T1–T9 y preguntas P1–P9 de `para-wilmer.md` en la misma carpeta. Excepción (3 oct, por el plazo del domingo 4): en v7.56, lo que espera solo una confirmación (2, 5 y D2) se construye en el prototipo con lo recomendado, va primero al enlace de prueba y se cambia si Wilmer dice otra cosa.

**Arreglos**
- **1 · La deuda de la bienvenida no dice «cuota» ni «mínimo».**
  - Con «Todas mis deudas» o «Faltan de anotar», las filas dicen «₡150,000 al mes · 20% · toca pagar el 15». El 20 % supuesto se queda (A F1).
  - Tu plan y «Cambiar mi pago» usan el plural («Tus pagos»).
  - Con lo de más, la fila dice «₡20,000 + ₡5,000», sin palabra.
  - Su hoja y su formulario dicen «Pago al mes» (T1, espera).
  - El tipo «Préstamo» y la póliza de su hoja no cambian.
  - Si se vuelve tuya (K-5), es un préstamo y dice «Tu cuota».
- **2 · El día que toca pagar es el del mes.** En un mes de 30, una deuda del 31 dice 30 en toda la app. Donde se escribe el día (el campo y la fila «Día de pago» de Ajustes) se ve el dato, 31 (P9, espera).
- **3 · Va dentro de D5:** el paso 4 dice «Tu plan empieza por…» solo con el plan armado y ese mismo camino.
- **4 · Progreso.**
  - Se quita «Tu primer sticker llega con tu primer pago»: contradice las dos cajitas que muestra, que se ganan sin pagar. Esto corrige A F4.
  - La tira se desliza de lado con los 26 stickers: primero los ganados, después los que siguen y al final las sorpresas sin ganar, que se ven como en el álbum (sin nombre ni avance).
  - Al abrir, se ve lo mismo que hoy, sin animación. Cada cajita encaja y la cuarta asoma un poco.
  - El sticker que cae, cae en la cajita que se ve. La página no se mueve de lado.
- **5 · Con todo pagado**, si alguna deuda vence el mes que viene antes del día de pago, la tarjeta dice solo «Todo lo de este mes está pagado». No sale «Nada más que hacer…» ni el total (P9, espera).
- **6 · El consejo del recorrido no abre con un dedo en la pantalla** (`SW_APOYADO`).
  - Abre al soltar el dedo, o a los 6 s aunque el teléfono no avise que lo soltaste.
  - Si al soltar lo iluminado quedó fuera, se trae.
- **7 · Al cerrar una hoja abierta desde el recorrido, la página se queda donde estaba** (`SW_BRINCO`).
- **8 · «Faltan N», el calendario y «Terminás en» cuentan igual (P2, espera).** Recomendado:
  - Lo de más nunca va a una compra a cuotas. Si solo quedan compras a cuotas, lo de más queda libre.
  - Todo cuenta las cuotas de la tienda.
  - Cambian `rank`, `simulate` y `mathcheck.py` en el mismo commit (regla 10), y una frase (T9). Corrige la segunda mitad de A «Minicuotas D1».
- **9 · En una compra a cuotas, «Ya pagué» no deja anotar más que el saldo.**
  - Sale el aviso de «Me cayó plata extra». Con una sola deuda, el aviso es «{name} debe {balance}.» (T2, espera).
  - Los préstamos al 0 % no cambian.
- **10 · Los tres campos del día del mes son una lista 1–31:** la deuda en Deudas, el paso 1 y el día de pago de Ajustes. En iPhone abre la rueda nativa.
  - Una deuda nueva arranca sin día. Guardarla sin día muestra «El día que toca pagar va del 1 al 31.» Hoy Deudas la guardaba en el 1 sin avisar.
- **11 · Cuando lo de arriba no es claro, no se dice «la que cobra más intereses».** Pasa cuando otra deuda tiene la misma tasa máxima o cuando esa tasa es supuesta («No la sé» o el 20 % de la bienvenida).
  - Si los dos órdenes coinciden: «Da casi igual por cuál empecés…» en el paso 4, «Con tus deudas, los dos órdenes cuestan casi lo mismo…» en Deudas, y la línea de la más pequeña en Tu plan.
  - Con 3 o más deudas, el paso 4 dice «Es la más pequeña.» (T7, espera).

**D1–D11**
- **D1 (e) · Un pago a la deuda de la bienvenida anotado antes de armar el plan** se guarda marcado. Lo que pasa depende de cuánto falta del pago del mes, después de restar lo pagado:
  - **Nada:** el mes queda cubierto. Hoy dice «Todo lo de este mes está pagado».
  - **Alcanza para los pagos de las otras deudas:** el plan reparte lo que falta (P1a, espera).
  - **No alcanza:** Armá tu plan pregunta «¿A qué deuda fue?» antes del último paso. Con una sola deuda posible, no pregunta.
  - En los tres casos:
    - Las fechas del paso 2, del paso 5, de Deudas y del calendario corren un mes para las deudas cubiertas.
    - El paso 5 dice «Este mes pagás {lo pagado}:».
    - La racha cuenta el mes.
  - Si «Faltan de anotar» se queda, el paso 5 la muestra con su pago, y se guarda lo que ese paso dice (P1b, espera; cierra el «Abierto» de Q).
  - Las compras a cuotas no quedan cubiertas (P1c, espera).
  - `monthPayments`, las fechas y `mathcheck.py` cambian juntos. El motor no cambia.
- **Pago a medias (P6, espera; cambia F):** lo anotado a una deuda que no llega a su pago del mes deja pendiente lo que falta este mes.
- **D2 · «Más abajo» se va sola a los 6,5 s** y no vuelve en esa pantalla. Antes de eso, bajar la esconde y subir la trae, como hoy.
  - No tapa los avisos de error.
  - El texto de la tarjeta del pago se puede tapar, como dice G (P4, espera).
- **D3 / 14 · Palabras que sirven sin salario** (`SW_NEUTRO`): «tu día de pago» o «te llega la plata» (P3, espera). Las horas de trabajo y «Día de pago» en Ajustes se quedan.
- **D5 · Paso 4: el título y su porqué, y dos botones del mismo tamaño** que nombran cada camino (T8, espera).
  - Un toque elige y pasa al paso 5, que abre con «Tu plan empieza por {name}».
  - Al revisar, el botón lleno es el tuyo.
  - Reemplaza «tocar selecciona, un botón» de 6e7 A y la fila «Mejor empezar por…» de A F4.
- **D6 · Ajustes queda como la opción a (Q).** Sin aviso al guardar (P7, espera). Si lleva aviso, sale solo si el dato cambió.
- **D7 · Compras a cuotas.**
  - Hoy: «Zapatos: última cuota este mes.» (T6, espera). Los nombres van con «y».
  - Después de guardar una compra a cuotas, la siguiente ya viene como compra a cuotas. Después de otro tipo, no cambia.
  - Con 2 o más, Deudas las junta en una fila «Tus cuotas · {amount} al mes» con «La próxima termina en {month}». Abre una hoja con las compras ordenadas por cuál termina primero. El mes sale de la misma cuenta que 8.
- **D8 · Al agregar una deuda desde Deudas, lo de más se queda.** El pago al mes es el mayor entre el de antes y los pagos nuevos más lo de más, así que nunca baja (cumple K).
  - Antes de guardar, la hoja dice «Tu pago al mes pasa a {amount}.» si cambia (inglés T4, espera).
- **D9 · Sin deudas con intereses, las horas de Hoy cuentan las compras a cuotas.**
- **D10 · El botón de Hoy dice lo que hace:** «Anotar un pago extra» (T3, espera). La hoja, igual (P5, espera).
- **D11 · Sin cambio.** Corrige A F2: «English» es visible en toda la bienvenida; adentro, el idioma está en Ajustes.

**M · Coma de miles al escribir.**
- El campo de monto pone la coma de miles mientras escribís («520,000», sin símbolo) y pasa a teclado decimal.
- La coma o el punto que tocás es el decimal, con dos números como máximo.
- «520.000» por costumbre (P8, espera): recomendado que tres números después del separador sean miles.
- Lo pegado, dictado o sugerido se lee entero, como hoy (`num()`).
- Borrar el punto borra los decimales. El cursor no salta.
- El valor que trae el campo al abrir tiene la misma forma, así que abrir y guardar sin tocar no cuenta como cambio (v7.43).
- Fuera: tasas, cuotas que faltan, días, horas y el presupuesto aparte.

**Cómo se construye**
- **Cinco tandas, una versión cada una**, primero en el enlace de prueba:

  | Versión | Qué entra |
  |---|---|
  | v7.56 | Sin texto nuevo: 2, 5, 11 (sin T7), 4 (la frase), 1 (filas), D9, D7 (la siguiente compra), D2 |
  | v7.57 | Para probar en el iPhone: 6, 7, 10, 4 (la tira) |
  | v7.58 | Textos: 1 (hoja), 9, D10, D3, D8, D7 (frase), D6, 11 (T7), D5 con 3 |
  | v7.59 | Matemática: 8, pago a medias, D1, D7 (fila) |
  | v7.60 | M |

- **Un commit por cambio.** La prueba la escribe otro agente leyendo este spec, se ve fallar con v7.55 y va en `pruebas/lista6l/` (corredor `listatest.py`, `SOLO=` para una). La regla de matemática en Python para `mathcheck.py` también la escribe otro agente.
- **Interruptores** junto a `SW_DEDO` (23): `SW_APOYADO` (6), `SW_BRINCO` (7), `SW_NEUTRO` (14). Con `false`, la app vuelve a v7.55 en eso, y la prueba lo comprueba.
- **Cada tanda cierra igual:**
  - caché arriba;
  - la suite completa leída valor por valor;
  - `revisor-iphone` si algo se ve distinto;
  - `revisor-entrega`.
- **No comprobado en iPhone:** 6, 7, 10, 4 (la tira) y M.
- **Detalles fijados al escribir las pruebas de v7.56 (3 oct; esperan el visto bueno de Wilmer):** en 11, con dos deudas, órdenes distintos y la tasa de arriba supuesta, Tu plan queda como hoy hasta que haya texto (v7.58); «Más abajo», al salir de una pantalla y volver, cuenta de nuevo como pantalla nueva; en D9, un préstamo al 0 % cuenta como hoy. Pruebas: `pruebas/lista6l/` (l01–l29) con `listatest.py`, escritas desde este spec por agentes que no construyen.
- **Detalles fijados al construir v7.56 (5 oct, `proto/l-cambiar` @ 4a6c47c; esperan el visto bueno de Wilmer):**
  - **D9 · el préstamo al 0 %.** Reemplazar «un préstamo al 0 % cuenta como hoy» por la frase que Wilmer elija (W7). Lo construido: un préstamo al 0 % es deuda sin intereses; si las demás son compras a cuotas, las horas de Hoy cuentan todo (l16 c: 189 h y ₡820,000).
  - **11 · «esa tasa».** Es la tasa más alta entre las deudas con saldo que no son compras a cuotas (empate con ±0,005). Una tasa supuesta que no es la más alta no cambia nada.
  - **11 · paso 4.** «Da casi igual…» sale solo cuando los dos órdenes empiezan igual y la deuda es la más pequeña y la más cara a la vista. Si queda de primera solo por los pagos de este mes, dice lo de antes («Con los pagos de este mes, queda de primera…»). Las frases que siguen con «Con los meses otra queda más pequeña…» o «Después de…» esperan T7. **Ojo:** esas frases también salen con 2 deudas, no solo con 3 o más (W4).
  - **11 · con compras a cuotas.** Dos deudas con intereses y una compra a cuotas que empiezan igual: el paso 4 dice «Da casi igual… sin contar las compras a cuotas». «Con 3 o más deudas» (T7) se leyó como las ramas que siguen con «Después de…» o «Con los meses…», no como un conteo que incluye las compras a cuotas.
  - **11 · Tu plan con órdenes distintos.** Con la tasa de arriba supuesta, queda como antes hasta que haya texto (v7.58). Con empate en la tasa de arriba, también (W5).
  - **1 · sin texto nuevo.** La fila de la deuda de la bienvenida junta claves que ya existen con « · » (`per_mo_amt` · `dv_apr_v` · `due_day`). «₡20,000 + ₡5,000» sale de `pay_more_all: "{min} + {more}"`, sin palabras, en ES y EN.
  - **1 · paso 5.** La fila de «Faltan de anotar» sin lo de más no lleva línea chica; con lo de más, «₡15,000 + ₡30,000». Con la de la bienvenida como única deuda viva, los pasos 2 y 5 usan el plural.
  - **1 · su hoja y su formulario** siguen con «Cuota del mes» / «Cuota al mes», el tipo «Préstamo» y la póliza hasta T1. En v7.56 la fila no dice «cuota» y su hoja sí.
  - **5 · «vence».** Es una deuda con saldo cuyo día del mes que viene (acotado al largo de ese mes) cae antes del próximo día de pago. Si cae el mismo día de pago, no quita la frase.
  - **D7 · Armá tu plan.** La memoria vive en el borrador (`wiz.nextType`) y la pone solo «Guardar y agregar otra» con una compra a cuotas nueva. «Ya anoté todas» no la pone.
  - **D7 · Deudas.** La memoria es de esta sesión y de estos datos: no se guarda ni viaja en el respaldo; recargar, «Borrar todo», «Datos de ejemplo», restaurar un archivo y conectarse al plan de otro teléfono la apagan. Lo que llega del otro teléfono al juntarse no la apaga.
  - **D2 · el reloj.** Cuenta desde la primera vez que «Más abajo» sale en esa pantalla; bajar y subir no lo reinicia. Si se cumple con una hoja abierta, al cerrarla ya no sale. Si un render deja la misma pestaña (tema, idioma, otro teléfono), sigue el mismo reloj.
  - **Recibo a menos de 360 px (v7.47).** El «Cambiar» del recibo «Hasta que te paguen» lleva 2 px de aire a la izquierda y 4 a la derecha (antes 8 y 10), para que siga en columna en inglés. El del paso 5 no cambia. Con montos de ocho cifras en una fila, a 320 la columna no alcanza (W9).

### T. Comentarios de Wilmer del 5 oct

**Decidido (Wilmer, 6 oct):** T1 **opción A** (la corta). T4d **pantalla completa** («hoja completa»; se entiende como la opción 2, pantalla dentro de la página como Armá tu plan; confirmar al verla en el enlace de prueba). T4a además: «revisá otros textos como Atrás, que esté en blanco también»: en Ajustes y sus pantallas, los textos que no son rótulo (valores, «Atrás» y botones secundarios) van en `--text` (blanco de noche, tinta de día); los rótulos siguen en azul. T5 círculo **A, siempre**. T6 **opción A** («me gusta ese cambio»). T7: el barbero **gana diario y es su propio jefe**: el punto 5 (ingreso sin día de pago fijo) entra a la lista. Lo marcado «sin prisa» va con lo recomendado (T2, T3, T4a–c, T5 0,5 s, T8).

Base para construir: v7.56. Las maquetas se hicieron sobre e6f8b37, la versión que Wilmer probó. Antes de construir hay que revisar `TIPS.savings` y `cueCheck`, que cambiaron en la v7.56. Nada de esto está comprobado en iPhone, Safari ni el visor de claude.ai. Maquetas en `final/01–15` (más `01b`).

**T1 · «¿Cuál me conviene?»** Reemplaza D3-A de 6l A: se quita el ejemplo con números. Dos opciones (Wilmer pidió menos palabras; la de 48 la revisión la juzgó todavía larga).
- **Opción A (recomendada, 29 palabras con título y botón, como las 75 y 48 de antes):** `why_mine`, `why_aval_a`, `why_snow_a`. Sin `why_rule`/`why_rule_nosal`: la hoja ya no explica la regla de la semana de trabajo (el motor la sigue aplicando; `why_mine` dice el resultado).
  - `why_aval_a`: «**Primero la que cobra más intereses:** casi siempre pagás menos.» / «**Highest interest first:** you usually pay less.»
  - `why_snow_a`: «**Primero la más pequeña:** la ves en cero antes.» / «**Smallest first:** you see it at zero sooner.»
  - Sin `why_mine` (una sola deuda viva) la hoja queda con las dos líneas.
- **Opción B (48 palabras):** `why_mine`, `why_aval`, `why_snow`, `why_rule` (o `why_rule_nosal`).
- En las dos se quita `why_ex`. Los textos están en la tabla de `para-wilmer.md`.
- La negrita va dentro del diccionario. `shWhy()` ya no envuelve en `<strong>`.
- Tope: 30 palabras (A) o 50 (B), contando título y botón. 6l A ponía 70, y la hoja actual ya se pasaba (76).
- Regla 10: dice «casi siempre». Hay casos en que la más pequeña primero cobra menos intereses (préstamo con póliza; 5 de 1,266 escenarios).
- `why_rule_nosal` (solo B) sigue a D3/`SW_NEUTRO` («Sin ingreso»).
- `plan_aval` se coordina con 11b (`topUnclear`): no dice «la que cobra más intereses» cuando hay empate arriba.
- Borde conocido: el motor redondea, y sugiere la más cara desde 39,5 h.
- Probar con 5 personas si «la que cobra más intereses» se entiende sin la regla.

**T2 · Compra a cuotas.** Cambia la línea que 6l A cita palabra por palabra.
- `wz_cuo_note`: «**Anotala acá solo si no viene en el pago de tu tarjeta.**».
- `wz_type_cuo_h`: 14 palabras, sin «tasa cero, minicuotas, Credix». No hay fuente de que estas vengan siempre dentro de la tarjeta; lo decide la foto del estado de cuenta.

**T3 · Tarrito de noche.** Cambia la línea Noche de 6e9 G.
- El vidrio entre las monedas pasa a noche, igual que el de arriba.
- El contorno del vidrio queda crema en todo el frasco.
- Vale también para el lleno: cierra el pendiente «franja celeste».
- Es solo conversión de color (`noche2`), sin imágenes nuevas.
- Prueba: el vidrio claro de noche mide ≤ 1,3 × el del vacío. Con lo actual falla en 8 de 8.

**T4 · Ajustes.**
- a) `.door .val` va en `--text`: blanco de noche, tinta de día. También en Progreso. Cambia cómo se ve la puerta de 6l A F4.
- b) «Atrás» (`ob_back`) debajo de «Guardar» en la hoja de cada dato, en Idioma y en Tema.
  - En «Más» y «Tu respaldo», «Atrás» va antes de «Borrar todo», que sigue de último (6l A F5, B.4).
  - Si el campo cambió, pregunta «¿Salir sin guardar?» con «Salir» y «Seguir aquí». Son textos nuevos en ES y EN. No se reusa `sy_go`, porque en inglés dice «Continue».
  - En la hoja de un dato, el rótulo que repite el título se esconde a la vista. El lector de pantalla lo sigue leyendo.
  - q12 de qtest cambia: ya no hay «un solo botón».
- c) **Un solo candado** para hojas, confirmaciones y recorrido.
  - Fija el `body` (`position:fixed; top:-Y`). Al soltar vuelve con `scrollTo(Y)`.
  - Lleva un contador, porque el paso 2 abre «Ya pagué» con el recorrido abierto.
  - Tiene un seguro en `visibilitychange`/`pageshow` y un `try/catch`.
  - No se apoya en `touchmove`+`preventDefault`, que no frenó la página en el iPhone de Wilmer (E03).
  - **No comprobado en iPhone** (medido solo en Chromium y WebKit de escritorio, sin dedo). Riesgo conocido en Safari: fijar el `body` puede mover la barra del navegador o hacer saltar la página al soltar. Va primero a un enlace de prueba aparte.
- d) Hoja (opción 1) o pantalla dentro de la página, como Armá tu plan, con el encabezado y el logo (opción 2).
  - La opción 2 cambia 6l A F5 y 6l Q 16a, y hay que reescribir journey, nametest, márgenes y 11 casos de qtest.
  - Primero va c), y las dos opciones van a un enlace de prueba aparte.

**T5 · Recorrido.** Cambia 6l G.
- La página queda fija con el candado de T4c.
- «Siguiente»: se apagan el marco y la tarjeta, la página viaja sola (450–700 ms; antes 250–350 ms) y después se enciende el paso, con un fundido de 0,2 s. El marco no viaja encendido.
- «Saltar»: fundido de 220 ms y se suelta.
- Paso 2: se ilumina `.focus-card` entera. Un círculo gris translúcido, encima de la palabra «Ya pagué», hace como que toca. Deja de latir al primer toque.
  - Es control de interfaz, no ilustración.
  - Con «reducir movimiento», queda quieto.
  - Opciones A (repite), B (3 veces) y C (sin círculo).
- `ct_today2_b`: «La app no ve tu banco. Así baja tu deuda aquí.» / «The app can't see your bank. This is how your debt goes down here.»
- Incluye 6l S 7 (SW_BRINCO). Va después de 6 (SW_APOYADO).
- Interruptores: `SW_QUIETA`, `SW_VIAJE`, `SW_ACLARA` y `SW_PUNTITO`.
- `tourtest` «animacion» cambia en el mismo commit.

**T6 · Recibo repetido.** Opción A cambia 6l R2, R1 a y D.
- Hoy queda con el número, sin la billetera. «Ver de dónde sale ›» lleva a Tu plata y baja a «Tu mes» (`#payOrder`), con el título a la vista.
- Se quitan `shUntil()` y sus claves.
- «Tu mes» lleva «−» en las salidas.
- Cuando no alcanza, el consejo corto (`r_short_b`) va arriba en Tu plata. En EN dice «what you add on top», no «extra» (6l F).
- Pendiente:
  - Atrás vuelve a Hoy arriba; ¿a la tarjeta?
  - Probar el paso 3 del recorrido, que cambia de pestaña en medio.
  - Los atajos de ahorro y de pago quedan en Ajustes y Deudas.

**T7 · Qué falta (orden propuesto).**
1. Enlace de beta en una rama aparte de Netlify.
2. «Ya pagué» con el interés del mes (6e5 D).
3. No perder datos: pedir que instalen y recordar el respaldo.
4. «Contanos», y la guía y la encuesta al día.
5. Ingreso sin día de pago, si el barbero lo confirma.

«Mes flojo» ya existe (`ob_h3note`, `sal_hint`).

**T8 · Errores de los videos.**
- E01: `transition()` no anima con una hoja, una confirmación o el recorrido abiertos. Sin cambio visible.
- E05/E08 (salta arriba al cerrar):
  - En WebKit de escritorio no se reproduce.
  - Si sigue después de T4c, va una versión de diagnóstico solo en el enlace de prueba.
- E14: el aviso de logro espera a que cierre la hoja. Espera decisión.
- E12 se descarta: el inglés confirma que las frases van en tercera persona.
- «5 Oct 2026» en los videos: parece el iPhone de Wilmer en inglés; no comprobado.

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

**v7.27 (2026-09-28):** sección 6e7 A construida; 6e7 B (recorrido y gastos del año) y D quedan para Wilmer. Lo que salió de la investigación y de sus revisiones críticas: la regla de 40 horas es decisión de producto (ningún estudio da ese número); el anillo con tabla está respaldado para «qué parte del total»; con historial, iOS da el gesto de atrás también instalada (hay que probarlo en el iPhone); la guía `app/guia.html` todavía decía «chiquita» y «el extra»; los escenarios de ejemplo nuevos tenían tasas arriba del tope legal y nombres de bancos reales (corregido); Tu plan comparaba los caminos con otra vara que el paso 4 (corregido). Casi ninguna fuente se pudo leer completa: el proxy bloqueó la descarga de páginas y todo salió de resúmenes del buscador. Claves nuevas: idioma 562 = 562.
Pruebas v7.27: las 12 ✓ (idioma 562 = 562; motor 240 + 400 escenarios sin diferencias; `v727test` nueva, 58 verificaciones con assert y reloj fijo: atrás con el historial, textos, papel de noche que falla con el arte viejo, tarrito, escenarios, elegir camino, pago sin «extra», recibo y anillo que cuadran con Hoy, sin desbordes a 320 px); cero errores de consola.

**v7.28 (2026-09-28):** sección 6e7 E. Revisión adversarial del código de v7.27 en cuatro frentes (matemática, atrás con el historial, interfaz y apego al spec), cada hallazgo intentado refutar por un segundo revisor: 14 hallazgos, 12 confirmados (8 distintos); atrás con el historial, 0. Dos más fueron rechazados como defectos, pero se hicieron igual porque eran baratos y ayudan: las horas de cada deuda iguales en todas partes y las tarjetas de Hoy y Deudas con teclado. Lo más grave: la lista de ejemplos seguía en Ajustes después de convertir el ejemplo en datos propios, y un toque lo reemplazaba todo sin preguntar. También: el historial de ejemplo repetía el mismo pago 5 meses sin bajar el saldo; la selección del paso 4 quedaba vieja al cambiar el pago; «hasta el 31» con un período que termina el 30; «Otras N» sin nombre y con % que no cuadraba; los cuadros del paso 4 sin teclado; la hoja del camino podía nombrar otra primera deuda que Tu plan; el script de papel de noche no se podía correr dos veces. Una segunda revisión, solo sobre los arreglos: 6 hallazgos, 1 confirmado («Otras N · 0%»), arreglado. Rechazados con razón, para Wilmer: el botón rojo de confirmación de noche tiene contraste 2,4:1 (token `--red` oscuro, viene de antes; cambiarlo requiere aprobación); el ejemplo de siempre sigue siendo `sample()` con su historial fijo. Idioma 565 = 565.
Pruebas v7.28: las 12 ✓ (idioma 565 = 565; motor 240 + 400 escenarios sin diferencias; `v727test` 73 verificaciones con assert; cada verificación nueva falla con el código de v7.27); cero errores de consola.

**v7.29 (2026-09-28):** sección 6e8 (26 puntos de Wilmer). Tanda 1: volver a donde estabas, «Cambiar» al campo exacto, una sola hoja por deuda, recibo más claro, frase del anillo, dibujo del recorrido, boca del tarrito, «pagar», deuda que sigue. Tanda 2: cohesión, cajitas vacías, gastos del año en hoja, ¿Y si…? con plata grande, puerta de noche, ahorro por escalones, monedas con ₡, ejemplo «Dos caminos distintos», 56 frases, recorrido nuevo; prompts de arte en `arte/prompts/arte-v729.md`. Investigación con fuentes (cohesión, recorrido, frases, textos, prompts), cada informe revisado por un crítico. Revisión adversarial: 10 hallazgos confirmados (8 distintos), arreglados (6e8 E); los sensibles (matemática de ¿Y si…? y datos) se vuelven a verificar con revisores independientes. Idioma 687 = 687.
Pruebas v7.29: las 13 ✓ (idioma 687 = 687; motor 240 + 400 escenarios sin diferencias; `v729test` nueva, 52 verificaciones con assert: cada arreglo falla con el código anterior; el recorrido no tapa lo iluminado ni las pestañas a 320, 360 y 390 px); cero errores de consola.

**v7.30 (2026-09-28):** sección 6e8 F. Segunda verificación independiente de lo sensible: datos sin hallazgos; «¿Y si…?» con tres casos que no cuadraban (monto exacto, varias deudas, todas), arreglados, y «Me cayó plata extra» ya no pierde en silencio lo que pasa del saldo.
Pruebas v7.30: las 13 ✓ (idioma 694 = 694; motor 240 + 400 escenarios sin diferencias; `v729test` 57 verificaciones, incluida seguir la instrucción deuda por deuda); cero errores de consola.

**v7.31 (2026-09-28):** monedas del tarrito con ¢ (6e8 B). **v7.32 (2026-09-28):** sección 6e8 G. Cuatro piezas de arte integradas (día y noche, 1200×900 webp); herramienta `noche_nueva.py` (idempotente, las otras 27 claves del mapa sin cambios); «Datos de ejemplo» siempre en Ajustes. Pruebas: las 13 pasan; v729test suma 20 comprobaciones del arte (hoja y pieza correctas en claro y oscuro, tamaños, tinta clara de noche) y v727test 4 de los ejemplos con datos propios (se ven, nota del respaldo, pregunta antes, cancelar no cambia nada). `journey.py` falló una vez corriendo las 13 en paralelo (el recorrido tapó un clic por la carga) y pasó sola.

**v7.33 (2026-09-28):** sección 6e9 A construida. Pruebas: las 13 pasan; idioma 705 = 705; motor 240 + 400 escenarios sin diferencias; `v729test` suma 11 comprobaciones del paso 2 (prellenado con lo de más, «Nada por ahora», aviso del total, total = mínimos + lo de más, paso 3 en una línea, cuenta del paso 5, «Cambiar» vuelve al paso 2, aviso cuando el plan no termina, «Cambiar mi pago»); `wiztest`, `v725test` y `v727test` pasan a escribir lo de más.

**v7.34 (2026-09-28):** 6e9 B (fase 1 de «Tu plata», simplificada por pedido de Wilmer) y 6e9 D (24 hallazgos de la revisión adversarial confirmados, 23 arreglados; el ✓ por período queda para Wilmer). Pruebas: las 14 pasan tres veces seguidas con la máquina cargada (`journey.py` ya no choca con los consejos); idioma 734 = 734; motor sin diferencias; `v734test` nueva.

**v7.35 (2026-09-28):** 6e9 E. Pruebas: las 14 pasan; idioma 732 = 732; motor sin diferencias.

**v7.36 (2026-09-29):** 6e9 G, tarrito nuevo. Pruebas: las 14 pasan; idioma 732 = 732.

**v7.37 (2026-09-29):** 6j, respaldo cifrado y otros teléfonos. Pruebas: las 15 pasan (nueva `synctest.py`, 40 comprobaciones con el servidor local); idioma 779 = 779; motor sin diferencias. Falta probar en iPhone real y en el servidor de Netlify.

**v7.38 (2026-09-29):** borrador del presupuesto (6k) en `app/presupuesto.html`, aparte de la app. Arreglo del service worker: abrir otra página (guía, encuesta, presupuesto) ya no se guardaba encima de la app en la caché; sin internet la app podía abrir otra página.

**v7.39 (2026-09-29):** la moneda sola de ChatGPT en las monedas que rebosan del tarrito (6e9 G).

**v7.40 (2026-09-29):** 6e9 H, la casa de la bienvenida se mueve. Pruebas: las 16 pasan (nueva `v740test.py`: fondo más piezas reproduce la casa aprobada con el mismo error de compresión que antes, 5,7 contra 5,41); idioma 779 = 779.

**v7.41 (2026-09-29):** 6e9 G, el tarrito se llena por niveles (7 imágenes de ChatGPT alineadas: 24–74 %). Pruebas: las 16 de la app pasan (nuevas: niveles que solo suben, lleno solo al 100 %); `presupuestocheck.py` sigue fallando en 2 puntos del borrador del presupuesto, pendientes; idioma 779 = 779.

**v7.42 (2026-09-29):** 6j, arreglos sin decisión de la revisión del respaldo (syn-01, syn-11, syn-07, syn-08, syn-10) y del service worker (art-04, art-05). Pruebas: nueva `syncfix.py` (9 casos que fallan con v7.41).

**v7.43 (2026-09-29):** 6j, tanda 2 de arreglos del respaldo: Armá tu plan junta lo que llegó (syn-05), las hojas guardan solo lo que cambiaste (syn-06), sincronizar no borra lo que escribís en Armá tu plan (syn-13), lo borrado gana (syn-09); dos regresiones de v7.42 halladas por la verificación (rotar la clave con un respaldo en camino, redirecciones en el service worker). Presupuesto 6k, tanda 2 (la parte de cada uno se redondea una vez; campos al día al salir). Tarrito: 3 arreglos de código de la ronda de cierre.

**v7.44 (2026-09-29):** 6j, regla 6 ante datos de otro teléfono o de un archivo: `esc()` en 34 lugares y la clave de un código se revisa (cri-03). Prueba nueva `seguridadtest.py`.

**v7.45 (2026-09-29):** 6j, validar lo que llega de otro teléfono o de un archivo (esquema de 60 versiones), `__proto__` ignorado al fusionar, restaurar un idioma raro ya no tumba la app, montos infinitos cuentan como 0.

**v7.46 (2026-09-29):** 6j, arreglos de la verificación de v7.45: tipo de deuda revisado y escapado, ids con nombres internos, el teléfono no revisa su propia copia común, fechas viejas a mano, moneda o camino futuros.

**v7.47 (2026-09-29):** Wilmer (captura de iPhone): en «Hasta que te paguen» los botones «Cambiar» no quedaban en columna, porque cada uno iba pegado a su monto y los montos miden distinto. Ahora los montos tienen el mismo ancho, alineados a la derecha, y los botones quedan uno debajo del otro. Revisión de todos los botones de la app en 320, 360 y 390 px, de día y de noche.

**v7.48 (2026-09-29):** Wilmer aprobó («si dale»): en Deudas, los dos botones de «Orden de ataque» llenan el ancho; si no caben lado a lado (320 px), quedan uno debajo del otro del mismo ancho, con el texto centrado.

**v7.49 (2026-09-29):** Wilmer pidió revisar formularios y hojas en tamaños de iPhone (SE, 13/14, Pro Max y 320 px). Las 16 hojas y los 6 pasos de Armá tu plan tienen el mismo margen (22 px por lado en las hojas); campos, botones anchos y filas de dos campos calzan con ese margen. Único desfase: el campo de fecha medía 50 px y los demás 48 (en «Ya pagué» y «Me cayó plata extra»); ahora mide 48, como todos. Nuevo: un agente revisor (`.claude/agents/revisor-iphone.md`) y la prueba `margenestest.py`.

**v7.50 (2026-09-30):** arreglos sin cambio visible de la revisión «campos con letras y números raros» (25 agentes; plan en `docs/investigacion/2026-09-30/campos/PLAN.md`, lista a). Quien escribe bien no nota nada; no hay texto nuevo.
- a1: una deuda que la persona llamó «Todas mis deudas» ya no se borra al revisar el plan (la marca `onb` manda; las viejas sin marca, por el nombre, solo si el plan no está terminado: v7.49 guardaba sin marca las deudas de Armá tu plan y una «Todas mis deudas» propia se borraba al terminarlo otra vez; corrección v7.51, V750-9).
- a2: un pago de 20 dígitos o más (o un IBAN pegado) no se guarda, igual que hoy uno en 0; «Deshacer» devuelve el saldo exacto; un saldo de 300 dígitos en «Cambiar» no se guarda.
- a3: lo que llega de un archivo o del otro teléfono se revisa por rango: montos negativos, horas en 0, pagos con intereses o póliza en null y monedas con dígitos no entran. Una moneda que esta versión no conoce sí entra (decisión de v7.46). El salario en 0 también entra, como decía el plan (`salary>=0`): lo dejaban v7.17–v7.24 al vaciar el salario en Ajustes y v7.49 lo restauraba y conectaba (corrección v7.51, V750-2).
- a4: «¢150.000» se lee como ₡150.000 (antes, 150).
- a5: el ahorro ya no dice «undefined NaN» ni un año de 5 cifras; con menos de ₡1 al mes o más de 50 años sale la frase sin monto al mes.
- a6: nunca «₡-0».
- a7: los nombres (tu nombre, deudas, gastos del año) se guardan sin caracteres de control ni invisibles (U+202E da vuelta el texto); el .ics y el CSV los quitan también de los datos viejos.
- a8: un nombre con {llaves} o «1 horas» ya no cambia la frase (`t()` en una sola pasada; mismo resultado en 3500 combinaciones de claves).
- a9: editar una deuda en Armá tu plan no la corrompe (los números ya no se escriben «1e+25») y una deuda pagada se puede editar.
- a10: la clave y el código se pueden pegar con rayas, puntos, comillas, espacios invisibles o dígitos anchos; en «Confirmá tu clave» sirve pegar la clave entera.
- a11: el paso 5 de Armá tu plan dice «ya anotaste pagos» solo si los hay.
- a12: «Deshacer» en el ahorro quita los stickers que dio ese movimiento (como en los pagos, 6e5 B).
- a13: el borrador del presupuesto no muestra ∞, no parte emojis y el CSV no saca caracteres de control.
- a14: el día de pago con decimales se redondea igual en Hoy y en el calendario.
- Corrección de a3 en v7.51 (V750-8, verificación de v7.50): un dato que la app misma guardó se rechazaba y trababa el respaldo, la clave de rescate y el archivo. Un pago con el monto, los intereses o la póliza en null (lo dejaba un monto de más de 300 dígitos hasta v7.49) se pasa a 0 al abrir la app y antes de revisar lo que llega (archivo, otro teléfono, clave de rescate, rotar la clave); en pantalla ya se veía ₡0, y el CSV dice 0 en vez de «null». El salario en 0 ya entra desde V750-2. Montos negativos, horas en 0, monedas con dígitos y un pago sin intereses o sin póliza (V750-7) se siguen rechazando. Espera el visto bueno de Wilmer: deshace esa parte de a3, que decía rechazar.
Prueba nueva `pruebas/campostest.py` (cada caso falla con v7.49). Lo que cambia textos o comportamiento visible (rechazar montos que no se entienden con un mensaje, topes, largo de nombres, stickers por error de dedo) espera decisión de Wilmer: lista b del plan.

**v7.51 (2026-10-01):** arreglos de la revisión del código de v7.49 (R1–R10, lista 2b de `docs/investigacion/2026-09-30/SINTESIS-presupuesto-y-revision.md`), de la revisión en inglés (`docs/investigacion/2026-09-30/ingles/`) y de la verificación de v7.50 (V750). Un commit por arreglo; los 38 de código traen su prueba en `pruebas/v751/`, que falla con v7.50, y `pruebas/v751test.py` las corre todas. No hay texto nuevo en pantalla. Lo que sí cambia algo que se ve está marcado **Se ve** y espera el visto bueno de Wilmer.
- R4-03 (y R8-04): guardar o quitar en una hoja de algo que el otro teléfono ya borró cierra la hoja, sin error, sin preguntar y sin devolverlo a los otros teléfonos.
- R4-01: «Deshacer» del ahorro quita solo el movimiento elegido, aunque mientras tanto llegue un depósito del otro teléfono.
- R4-02: «Sacar a los otros teléfonos» trae lo último de la bóveda vieja y lo junta (fusión de tres vías) antes de borrarla.
- R1-02 (y R3-04, R5-03): un archivo o lo que llega sin salario, lo básico, el pago del mes o el ahorro se rechaza con el texto que ya existe (en null sigue entrando como 0); el archivo revisa también nombre, tema y onboarded.
- R7-04 (y R3-06): recargar en la bienvenida retoma el paso, las respuestas y el idioma.
- R7-01 (y R3-05): recargar mientras se edita una deuda en Armá tu plan vuelve a llenar el formulario; si la deuda ya no está, sale de la edición.
- R7-03: atrás en la bienvenida cierra «Ya uso Homecoming en otro teléfono» y su confirmación (6e7 A).
- R7-06: con una confirmación abierta, la hoja de abajo no se escribe, no se toca y no se arrastra; tocar el fondo responde «no». **Se ve:** la hoja queda oscurecida mientras se pregunta, como ya pasaba sin hoja.
- R2-04: «vence el {día}» se acota al último día del mes de hoy (línea nueva en 6e7 E). **Se ve:** con día 31, en setiembre dice «vence el 30». El dato guardado y el .ics no cambian.
- R2-03: si cambia el día con la app abierta, Hoy se pone al día al volver a la app o pasada la medianoche; con algo abierto espera para no perder lo escrito.
- R2-08: el paso «Tu aguinaldo» vuelve cada año (línea nueva en 6f). **Se ve; falta que Wilmer lo apruebe.**
- R2-09: el historial de Progreso dice «15 de septiembre de 2026», como la hoja de la deuda, en vez de «2026-09-15». **Se ve.**
- R2-10 (y R6-06): la fecha de Hoy, el mes de la meta del ahorro y «₡17,500 al mes» salen de tres claves nuevas del diccionario con el mismo texto (regla 7).
- R6-01 (y R10-05): los botones Tema y Ajustes se nombran para el lector de pantalla en el idioma de la app, y el del tema dice cuál está puesto (dos claves nuevas que solo se oyen: «Tema: {state}», «Ajustes»).
- R10-03: el aviso de abajo se anuncia al lector y, al irse, sale del árbol de accesibilidad.
- R10-04: las hojas, la confirmación y el recorrido tienen nombre para el lector (su título o su pregunta).
- R10-06: el lector dice qué pestaña y qué opción quedaron elegidas (aria-current, aria-pressed).
- R10-08: con «reducir movimiento», los accesos que bajan a una tarjeta saltan sin deslizarse.
- R7-08: con teclado, la hoja guarda el foco, Escape hace lo mismo que atrás y al cerrar el foco vuelve a quien la abrió.
- R6-09: las horas del CSV salen enteras de `payHours()`, suman igual que la app y sin salario la celda va vacía.
- R6-08: el manifiesto describe la app en español, con la frase del README. **Se ve** al instalar en Android.
- R9-01: al volver a la app se busca la versión nueva; si llegó, la app se recarga sola solo cuando no hay bienvenida, Armá tu plan, hoja, confirmación, recorrido ni campo con el cursor, y después de que se va el aviso de abajo (F8: «Ya pagué» con una versión nueva esperando recargaba antes de «Pago registrado…» y del carrete). **Se nota:** la app puede recargarse sola al volver.
- R9-02: con señal que conecta pero no baja, la app abre desde la copia a los 3 s y la red sigue por detrás.
- R9-05: si la app no cambió (mismo ETag, o misma fecha y tamaño), el service worker ya no la vuelve a escribir en la caché en cada apertura.
- EN-03-T1: después de «Ya pagué», «Lo que sigue» y «Me cayó plata extra» vuelven al cambiar de pestaña, sin recargar.
- EN-10-T1: una hoja abre arriba, no con el scroll de la anterior.
- EN-01-T4: tocar el tema ya no borra el aviso que está en pantalla (bienvenida, Armá tu plan, respaldo).
- EN-05-T3: la etiqueta de los stickers de código ya no se sale de la forma. **Se ve:** en las formas angostas la letra queda más chica y la forma 5 se encoge 6 %.
- EN-06-T6: el día de cobro abre el teclado de números, no el decimal.
- V750-1: los emojis compuestos (U+200D) ya no se parten en nombres, .ics y CSV, en la app y en el presupuesto.
- V750-2: un teléfono con salario 0 se puede restaurar y conectar otra vez (corrección de a3).
- V750-3: un invisible pegado junto a un monto (WhatsApp, Android) ya no lo divide entre mil, en la app y en el presupuesto.
- V750-4: los campos que se llenan solos ya no escriben «1e+21».
- V750-5: un pago con algún campo de 20 dígitos o más, o un IBAN pegado, no se guarda, como ya decía a2.
- V750-6: el mes de un gasto del año, el día de pago y el día de cada deuda que llegan rotos se redondean y se acotan (1–12, 1–31) al abrir, restaurar, conectar y juntar.
- V750-7: un pago, una deuda o un gasto del año al que le falta un campo no entra, con los avisos de siempre; un monto en null sigue entrando como 0.
- V750-8: un pago viejo con null se pasa a 0 y ya no traba el respaldo, la clave ni el archivo (corrección de a3; espera el visto bueno de Wilmer).
- V750-9: «Todas mis deudas» guardada por v7.49 ya no se borra al terminar Armá tu plan (corrección de a1).
- A5b: plan de pruebas con personas (`docs/investigacion/PLAN-PRUEBAS-BETA.md`): primer uso en 8 momentos, grabar la pantalla, bloques 0b y 4b, sección 15. Solo documento; espera las 6 decisiones del encabezado.
Sin integrar: A4 (espera calculada antes de cada descarga del CSV en `presupuestocheck.py`). Ya estaba resuelto por el commit 792bd49 con una espera fija de 250 ms en la misma línea, y la prueba pasa (512 escenarios). Cambiarla sería sobreescribir algo que funciona (regla 2) para ganar unos 5 s por corrida. Si Wilmer lo quiere, es una función en `pruebas/presupuestocheck.py`.
Pruebas v7.51: las 24 de CLAUDE.md pasan (idioma 784 = 784; motor 240 + 400 escenarios sin diferencias; presupuesto 512 escenarios sin fallas; `v751test` nueva, 38 pruebas con assert, cada una falla con v7.50); cero errores de consola. `stktest` fallaba del 1 al 4 de cada mes con cualquier versión (el primer pago ganaba también «Madrugador»); ahora corre con reloj fijo.

## 9. Mecánicas de enganche: qué entra y qué no (2026-09-25)

Regla: toda mecánica se explica en pantalla con una frase. Si la explicación honesta la mata, no entra. Nada "escondido".

Entra (ya construido): progreso dotado (el tarrito arranca con lo ya pagado); gradiente de meta (tarrito y "te faltan N horas"); recompensa por conducta, no por azar (el tarrito se llena solo con capital pagado); cita fija con el día de pago; racha sin pérdida ("semanas con pagos" solo suma; nunca se rompe); anticipación visible (tarrito casi lleno antes de pagar); celebración breve al cumplir; consejo solo después de pagar (recompensa variable en contenido, no en resultado).
Entra (por construir): hito pequeño temprano (8 h) para el primer pago; mensajes de logro con variedad (varias frases por hito, elegidas por fecha); "efecto IKEA" al poner tus propias deudas con nombre.
No entra: casi-gano (near miss) artificial; pérdidas disfrazadas de ganancias; rachas que se rompen; notificaciones a la hora de la ansiedad; escasez o contadores falsos; scroll infinito; recompensas aleatorias sobre dinero; cualquier cosa que no se pueda explicar en pantalla.

## 8b. Qué se conserva de v6.15 al portar

El motor de amortización verificado (se porta sin cambiar la fórmula y se compara contra el del prototipo en 3 casos), el registro de pagos con intereses/pólizas, los logros y su copy, la lámpara, el chanchito y el resto del arte día/noche, exportación JSON/CSV, la guía del tester (se reescribe para 4 pantallas), el manifest y el service worker.
