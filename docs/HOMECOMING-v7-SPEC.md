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

1. Sumar los pagos del mes en Hoy = presupuesto (S.budget), siempre. (Excepciones: con solo compras a cuotas, 6l S 8; y desde la v7.82.1, spec 6y.1, «Tu mes» resta la suma de «Pagos de este mes», que en el último mes puede ser distinta.)
2. Cambiar el orden de ataque nunca cambia el presupuesto ni los mínimos.
3. Más presupuesto nunca termina más tarde. Un pago extra nunca aumenta intereses totales, salvo con bola de nieve cuando la plata extra en una deuda barata cambia el orden (8e.8, H7; Wilmer aprobó el texto «más intereses» el 16 oct).
4. Quitar una deuda pagada nunca alarga el plan.
5. "Pierdo el trabajo" nunca muestra un pago mensual ni una fecha.
6. Con la app en español, ningún nodo de texto contiene "month", "hours", "less", "plan" en inglés (test automático sobre el DOM renderizado).
7. Cada pantalla se renderiza sin errores de consola en ES/EN × claro/oscuro (Playwright, 390×844).
8. Un pago con intereses + pólizas > total no se puede guardar.

## 6. Sistema visual

Regla (Wilmer, 10 oct, W21 «a»): se reemplaza la regla del 25 set «el lenguaje visual de v6.15 se conserva tal cual». Lo que cambia está en 6m (maquetas N y O, decisiones del 7 al 10 oct). W21 solo quitó la regla: lo demás de v6.15 que ninguna decisión toca se conserva, y los tokens de color no cambian de valor.

Se toman de v6.15 sin modificar: los tokens de color claro y oscuro (`--ink`, `--card`, `--hair`, `--cta` índigo, `--apricot`, `--green`), la tipografía (`Georgia, 'Iowan Old Style'` para titulares con tracking cerrado; sans del sistema para todo lo demás; los números grandes en sans a 700), las tarjetas con borde hairline y radio 20 sin sombra, los eyebrows en mayúsculas pequeñas, la tarjeta de foco en `--accent-soft` con borde índigo, los chips de 10 px, los botones de 13 px, las filas numeradas 01/02/03 de "Tus próximos pasos", la ilustración flotada arriba a la derecha de cada tarjeta (88×66) con versión día/noche, el héroe de logros con la lámpara.

Todo cambio visual nuevo se propone en este documento y Wilmer lo aprueba antes de tocar el CSS.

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
- **Armá tu plan:** cuenta los mínimos solo de las deudas con saldo. El resultado sale del mismo cálculo que Hoy y Tu plan, con los pagos ya hechos este mes. El encabezado «Este mes pagás» es la suma de las filas. «Primera en caer» es una deuda con saldo, y «su pago de {monto} se suma» usa el monto del plan (como «libera»); si la primera en caer no es la que recibe el extra, es lo que el plan le da este mes (lo que se le cobra). Si todas las deudas ya están en cero, lo dice en vez de armar un plan. **Aclaración (16 oct, ronda 6 de la revisión, §5). Decidido: Wilmer eligió «Aprobar» en la tarjeta del hilo de App «¿Apruebo que «pasan a» del paso 5 diga lo que esa deuda recibía?» (22:45:57Z = 4:45 p. m. CR):** «la que recibe el extra» es la que recibe lo de más en el plan de «Terminás» antes de caer o en el mes en que cae, no solo la deuda de este mes. Entonces «{min} pasan a {next}» del paso 5 es `planPay` (el pago del mes menos los mínimos de las otras deudas con saldo que no quedan en cero antes que ella) cuando la primera en caer recibe lo de más en ese plan antes de caer o el mes en que cae; si no lo recibe nunca, es su parte de este mes. Así dicen lo mismo esta línea, «libera» (arriba), {pay} de «Cuando una deuda queda en cero» y «salen del mismo plan que «Terminás»» (8e.1, regla B). Ejemplo de la revisión (caso 26 de `pasan_azar.py`): avalancha, ₡205,000 al mes; Visa Roja quedó en ₡0 este mes; Banco Azul ₡268,000 al 24 % (cuota ₡8,000) y Moto Verde ₡458,000 al 0 % (cuota ₡23,000). Hoy el paso 5 dice «Banco Azul queda en cero en diciembre de 2026 · ₡8,000 pasan a Moto Verde»; en el plan, Banco Azul recibe ₡182,000 en noviembre y desde enero Moto Verde recibe ₡205,000. Con la aclaración: «₡182,000 pasan a Moto Verde». La revisión halló el monto mal en 22 de 191 casos sin sesgo, siempre de menos; viene de antes de 8e.9. Sin texto nuevo.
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
- **Atrás deslizando (corregido con la investigación):** la app crea una entrada del historial del navegador por cada cosa abierta (hoja, confirmación, recorrido, paso de la bienvenida o de Armá tu plan, pestaña distinta de Hoy), solo cuando la persona toca algo. Así el gesto de borde del iPhone (en Safari y también instalada, desde iOS 12.2, cuando hay historial), el botón atrás de Safari y el de Android hacen lo mismo que el botón visible de cada pantalla: cancelan la confirmación, cierran la hoja, cierran el recorrido, vuelven al paso anterior (en el paso 0 de Armá tu plan sale sin cambiar nada) o, desde Deudas, Ahorro o Progreso, vuelven a Hoy (no a la pestaña anterior). En Hoy sin nada abierto la app no intercepta. No se programa un gesto propio: con historial, iOS ya da el gesto y un gesto propio iría dos pasos atrás. Si en el iPhone instalado no funcionara, se agrega uno como respaldo después de probarlo. Cerrar con la X, arrastrando o guardando también baja el historial, para que no queden «atrás» de más. Si el gesto del sistema ya animó, el cambio es instantáneo (sin animación doble). Al recargar con algo abierto, la app queda en la base; el primer «atrás» puede recargar la página una vez. Excepción desde la v7.92: una fila que cruza de una pestaña a otra, ninguna Hoy, regresa a la de antes (6aj.3).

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
1. **(Desde la v7.66, «Por semana» sale y entra «Por día»: 6o.1.)** **«Lo que te queda»** (el mismo número de Hoy y del recibo, `freeCash()`), con el período como ya lo dice el recibo: «Es para todo el mes: del {from} al {to}». Debajo, **«Por semana: unos {week}»**, con {week} = 7 × el «por día» del recibo, redondeado hacia abajo a miles (la gente anota su gasto del mes por debajo de lo real: Ülkümen, Thomas y Morwitz 2008; por eso se redondea hacia abajo). Y: «Es para lo que no está en lo básico: gustos, salidas, lo de vez en cuando. Es un cálculo: la app no ve lo que gastás.» Sin gastos básicos, no hay «por semana»: la misma frase de Hoy («Agregá tus gastos básicos para ver cuánto te queda»). Si no alcanza, la frase sin rojo que ya existe, sin «por semana».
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

**Quincena y otros días de pago.** El art. 168 del Código de Trabajo no deja pagar por mes a quien hace trabajo manual (lo máximo es una quincena); el sector público cobra por mes con adelanto quincenal (Ley 9635; sin verificar en la fuente); también existe el pago semanal; y el 38,2 % de las personas ocupadas tiene empleo informal (INEC, primer trimestre de 2026). No hay dato publicado de cuántos cobran por quincena. **En la beta** (sin cambiar la matemática): en la pregunta del salario, «Si te pagan por quincena, sumá las dos. Si lo que te entra cambia, poné lo de un mes flojo. Si tenés negocio, poné lo que sacás para la casa.»; en Tu plata, «Este número es para todo el mes; si te pagan por quincena, lo de cada pago tiene que durarte hasta el siguiente.»; la encuesta pregunta cada cuánto le pagan. **H1 «A» (Wilmer, 12 oct, 12:48 p. m., chat de Diseño, libro H1: «salen los dos»):** en la v7.66, con la hoja «Lo que te llega al mes», salen de la pregunta del salario «Si lo que te entra cambia, poné lo de un mes flojo.» y «Si tenés negocio, poné lo que sacás para la casa.»; queda la de quincena (en inglés «If you are paid twice a month, add both.», `ing_quin`, aprobada). Hasta entonces `sal_hint` sigue entero, con «twice a month» en inglés desde la v7.61 («Decidido el 12 oct (noche)», punto 13). «Por semana» no depende de cuántas veces te pagan. **Después de la beta**: «¿Cada cuánto te pagan?» (cada mes, cada quincena, cada semana, por mes con adelanto) y cuánto llega en cada pago (no «la mitad»); cambia `paydays()`, el recibo y `mathcheck.py`. **Decide Wilmer**: una frase para préstamos que se rebajan por planilla (asociación, cooperativa, Banco Popular), para no contarlos dos veces con el salario neto.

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
- **La app sugiere, no ordena** (Wilmer, por la SUGEF): el aguinaldo dice «Con {amount}, te sugiero: {fund} a tu ahorro, {debt} a {name} y {you} para vos. Diciembre también es para vivir.»; «Te recomendamos…» pasa a «Te sugiero…» y la etiqueta «Recomendado» a «Sugerido», en todas partes (ES y EN: «I suggest», «Suggested»). El límite legal exacto entre sugerencia y asesoría está en investigación. **H1 «A» (Wilmer, 12 oct, 12:48 p. m., chat de Diseño, libro H1: «salen los dos»):** en la v7.66, en la hoja «Lo que te llega al mes», sale «Diciembre también es para vivir.», y con A también «Llega a más tardar el 20 de diciembre. Poné el monto que ya sabés.» (`agui_sub`). Hoy las dos están en la tarjeta del aguinaldo (`agui_plan`, `agui_sub`); dónde queda esa tarjeta se mira en la maqueta O (`maquetas/O/index.html.patch`, NOTAS §11, rama de Diseño) al construir la v7.66, y si no está claro se le pregunta a Wilmer.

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
- **09 a 26 (15 oct 2026; generados por el chat de Diseño con el modelo de imagen de Weave, no con Astra).** Visto bueno de Wilmer: 09, 13, 15 y 16 a las 20:10:57Z («Si, a todos los stickers que te sean posibles»); 10 a 26 a las 22:29:19Z, en tarjeta: «Sí» (libro de Diseño, STK-VB y STK-VB2; avisos D028 a D030). Archivos de 2048×2048 con transparencia en `/mnt/project-files/diseno/weave-15oct/listos/`; se copian a `arte/stickers/` y entran con `integrar_stickers.py` igual que los de Astra (mismo tamaño en la app, misma copia de 960). Los prompts de cada uno están en `docs/investigacion/2026-10-15/weave/NOTAS.md` (rama de Diseño) y `arte/prompts/stickers-astra.md` está al día con lo que cambió:
  - **15 a 21, las horas:** un gallo cantando en un poste en vez del reloj de arena (Wilmer, tarjeta del hilo de Diseño, 18:28:11Z: «Gallo»). 15 «8 HORAS» con un sol que sale; 16 «1 SEMANA» con el sol arriba; 17 «1 MES» con una luna; 18 «2 MESES» con dos; 19 «3 MESES» con tres; 20 «MEDIO AÑO» con media luna (Wilmer, tarjeta, 21:48:26Z: «Media luna»); 21 «UN AÑO» con doce lunas pequeñas en arco (más dos aros huecos en las puntas del arco, como salió la imagen que Wilmer aprobó).
  - **24 «MADRUGADOR»:** un chorreador con su taza, ya no un gallo (el gallo quedó para las horas).
  - **26 «DICIEMBRE»:** el tamal con la hoja en índigo.
  - **09 a 12, el colchón:** la forma del 09 (insignia redonda con ocho ondas), no la píldora. Las demás formas, como el prompt.
  - **10, 11 y 12 desde la v7.66.2:** colchones de verdad en vez de cojines (6r.1; Wilmer, 21 oct, 13:56:25Z: «si»).
  - Lo demás de esta sección no cambia: la lógica de cada logro, la rotación, la caída, la sombra y el orden de `ACH`. No hay texto nuevo en la app.
  - **Peso (medido al integrar, 15 oct):** `index.html` pasa de 5,526,266 a 5,948,323 bytes (+422 KB; con gzip, de 3,833,118 a 4,152,471, +319 KB). Diseño había estimado unos 241 KB: no contaba que la imagen va en base64 dentro del archivo (un tercio más). Las 18 copias de 960 px suman unos 1,1 MB en `app/stk/`, fuera de `index.html`, y se bajan solo al tocar un sticker. Entra en la decisión de peso pendiente (6c). Al integrar se sube el caché (regla 3), salvo que entren en una versión que todavía no se ha publicado y ya tiene su caché propio.
  - **Para las pruebas con personas:** la media luna del 20 puede leerse como «medio mes» (nota de Diseño).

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
- **Decidido después (Wilmer, 2 oct):** la etiqueta va **a la derecha del número, en dos líneas** («Esto pagás / al mes»; inglés «Your monthly / payment», texto de Wilmer que reemplaza «This is what you pay each month»; **desde la v7.61, siempre D: W23, «Decidido el 12 oct (noche)», punto 14**), y **la balanza se quita de la tarjeta de Tu plan** («creo que la balanza la podríamos quitar? es realmente espacio muerto»). El paso 5 de Armá tu plan conserva su balanza. Así cabe desde 375 px en los dos idiomas, también con montos de siete cifras; **a 320 no cabe** (faltan 4–43 px) y la etiqueta baja con la flecha hacia arriba. Prueba: `pruebas/etiquetadtest.py`. **(Con una letra más ancha no cabe siempre: desde la v7.60 la app achica el número mientras está la etiqueta; «Decidido el 12 oct (noche): arreglos por la letra», punto 19.)**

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
  3. **El teclado:** algunos campos de monto usan `inputmode="numeric"` (el monto de la bienvenida, «Lo de más», el ahorro, el aguinaldo) y los de las hojas usan `inputmode="decimal"`. Por lo que sé, en iPhone `numeric` muestra solo dígitos, sin coma ni punto (no comprobado en iPhone). Para poder escribir decimales en todos, esos campos pasan a `decimal`. **Riesgo, no comprobado en iPhone:** con `inputmode="decimal"` la tecla de decimales del iPhone depende de la región del teléfono (coma en muchas regiones de habla hispana, punto en EE. UU.). Si la tecla es coma, choca con la coma de los miles. Regla propuesta: la coma de los miles la pone siempre la app. Cuando la persona toca la tecla de coma o punto, la app la toma como decimal y después de ella acepta dos números como máximo. Así «1,50» seguido de un 0 no se convierte en 1,500. **(Cambiado por P8 b, 6 oct: tres números después del punto o la coma son miles, en todas las monedas; «1,50» y un 0 queda 1,500. Ver «Decidido en el cierre de v7.60».)**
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
    - «Apartá tu ahorro de emergencia · {monto} al mes» → baja a la tarjeta del ahorro (R4 a; desde la v7.83, 6z.1: lleva a Progreso, a la tarjeta del ahorro). El monto va en dos renglones, «al mes» abajo; la fila no tiene más renglones que hoy, salvo en inglés a 320 con $50 o ₡500 (uno más).
    - «Gastos del año» → igual que hoy.
  - Al final, el total «Lo que te queda {monto}» / «No alcanza por {monto}». Es texto plano, con una raya más gruesa arriba, y no se toca. Reemplaza «Lo que te queda: unos {week} por semana.» (R8; cambia 6e9 B, punto 2).
  - El consejo del día va debajo del ahorro (R9).
  - Recorrido, paso 2: ilumina la lista entera, con «TU MES», y dice «Tu mes» / «Lo que te llega, menos lo que sale, es lo que te queda.».
- **La cuenta cuadra siempre (regla 10):**
  - «Te llega al mes» − filas = total = Hoy = recibo = paso 3 de Armá tu plan.
  - Una sola función da las cinco partes, cada una redondeada como `money()`. Con céntimos, el recibo de hoy dice ₡96,817 (la cuenta exacta, 96,816.98) y sus filas restan ₡96,816; con las partes redondeadas dice ₡96,816. Cambia ₡1 en Hoy, el recibo, «por día» y «por semana» (aprobado).
  - La parte de deudas: con deudas con saldo, el pago al mes (**desde la v7.82.1, spec 6y.1: la suma de «Pagos de este mes»**). Sin deudas con saldo (R6 a), lo que pagaste (pagos que no son «extra») desde el último día de pago; desde el siguiente día de pago, 0. En Hoy, el recibo y Tu plata.
  - La fila «Tus deudas» sale solo si la parte de deudas es mayor que 0. Sin deudas con saldo dice lo pagado con «Pagadas este mes ✓» (desde la v7.82.1, spec 6y.1, siempre; antes decía «Tus pagos de este mes», sin ✓, cuando lo pagado no llegaba al pago al mes; `mn_o_debts_s` ya no sale en esta fila), y abre «Historial de pagos» (no «Pagos de este mes» ni «Cuánto pago al mes», que cuentan por mes del calendario). Si la última se pagó después del día de pago y antes de fin de mes, la fila sigue diciendo «este mes» hasta el siguiente día de pago: el «mes» es el período, como en el recibo.
- **Datos de ejemplo:** aguinaldo 0 en los 7 (R7). Del 1 de noviembre al 20 de diciembre, Hoy pide el aguinaldo.
- **Textos (aprobados):**
  - Nuevo: «Tu mes» / «Your month».
  - Recorrido, paso 2: «Tu mes» / «Your month» y «Lo que te llega, menos lo que sale, es lo que te queda.» / «What comes in, minus what goes out, is what you have left.».
  - Inglés: «What comes in each month» en lugar de «Take-home pay» (la fila y el recibo de Hoy) y de «Take-home pay a month» (la hoja del ingreso). Es el mismo texto de D3 en la lista de 6l: queda aprobado también para D3.
  - Con R1 (a) y el texto nuevo del paso 2, los cambios de D3 a «Cuando te pagan, en este orden» y a «Cuando te pagan» del recorrido quedan sin efecto: esos textos salen de la app. Lo demás de D3 sigue.
  - `per_mo_amt` lleva espacio duro en «al mes» / «a month». No se ve.
- **Va incluido (aprobado con «todas las recomendaciones»):** «al mes» nunca se separa del monto; «emergencia» no se parte a 320 px; de noche y a 320 px no se sale nada.
- **Detalles fijados al escribir las pruebas (3 oct; esperan el visto bueno de Wilmer):** un pago hecho el mismo día de pago usa el mismo corte de período que el recibo de hoy; sin lo básico, la lista no lleva total (como la maqueta R8); el consejo va justo debajo del ahorro (como R9); en pantallas bajas (menos de unos 740 px de alto) el marco puede dejar afuera las últimas filas y el total (W3); la bajada de Tu plata («qué hacer cuando te pagan») se queda hasta D3.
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

**Decidido (Wilmer, 6 oct; contesta lo que esperaba de `lista-6l/para-wilmer.md`):** los textos T1–T8 «sí a todos» (T9 entra porque eligió la b de P2); P1 D1: a no pregunta salvo que no alcance, b sí, c no; P2: **b**, lo de más nunca va a una compra a cuotas; P3 D3: **A**, «tu día de pago» (las ~15 frases de la lista); P4 D2: lo cubre W8 (la píldora esquiva el título); P5: la hoja se llama «Anotar un pago extra»; P6 pago a medias: **a**, Hoy pide lo que falta; P7: sin «Guardado.»; P8: **b**, tres números después del punto o la coma son miles (en v7.60, con M); P9: sí a las dos (día 31 y arreglo 5). Ya no queda nada «(espera)» en 6l S.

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
- «520.000» por costumbre (P8 b, decidido 6 oct): tres números después del punto o la coma son miles, en todas las monedas (v7.60).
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
- **Detalles fijados al escribir las pruebas de v7.56 (3 oct; esperan el visto bueno de Wilmer):** en 11, con dos deudas, órdenes distintos y la tasa de arriba supuesta, Tu plan queda como hoy hasta que haya texto (v7.58); «Más abajo», al salir de una pantalla y volver, cuenta de nuevo como pantalla nueva; en D9, un préstamo al 0 % es deuda sin intereses: si las demás son compras a cuotas, las horas de Hoy cuentan todo (W7). Pruebas: `pruebas/lista6l/` (l01–l29) con `listatest.py`, escritas desde este spec por agentes que no construyen.
- **Detalles fijados al construir v7.56 (5 oct, `proto/l-cambiar` @ 4a6c47c; esperan el visto bueno de Wilmer):**
  - **D9 · el préstamo al 0 %.** Un préstamo al 0 % es deuda sin intereses: si las demás son compras a cuotas, las horas de Hoy cuentan todo (W7 «a», Wilmer, 6 oct; l16 c: 189 h y ₡820,000).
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
- E14: el aviso de logro espera a que cierre la hoja (o la confirmación) y sale al cerrar, sin tiempo fijo. **Construido** con lo recomendado (1e0d556a, 6 oct); esta línea decía «espera decisión» y quedó vieja (K019, 29 oct).
- E12 se descarta: el inglés confirma que las frases van en tercera persona.
- «5 Oct 2026» en los videos: parece el iPhone de Wilmer en inglés; no comprobado.

**Reglas que salieron al construir v7.59 (8 oct; aprobadas por Wilmer, incluida la 4, que cambia 6l F, y la 6):**

1. **P2 b: `rank` no cambió, cambió el reparto.** `rank` sigue ordenando para decir cuál va primera (Tu plan, paso 4, `firstToFall`). `simulate` hace `rank(...)` sin las compras a cuotas para repartir lo de más y para la meta del mes. `mathcheck.py` lo escribe aparte (`rank_x`). Con solo compras a cuotas no hay meta del mes (`target` = null) y Tu plan cae a `rank`.
2. **P2 b con «Faltan de anotar»:** si tus únicas deudas con saldo son compras a cuotas, «Faltan de anotar» sí recibe lo de más (las cuotas no la frenan). La invariante de Q («nunca antes de que termine la última deuda tuya») cuenta solo tus deudas que sí reciben lo de más.
3. **P6: el plan del mes se calcula con los saldos de inicio del mes** y pagar de más a una deuda **no** baja lo que piden las otras. La suma de las filas de la lista del mes ya no es el pago del mes cuando hay una fila a medias: `amount` es lo que falta y `part` lo ya pagado; `amount + part` sí suma el pago del mes (Deudas, paso 5). Hoy y Deudas muestran lo que falta.
4. **P6 y las fechas (cambia 6l F):** «Terminás en…» (pasos 2 y 5), la cuota de la hoja de la compra a cuotas y el `.ics` corren un mes solo con el pago del mes **completo** (`monthDone`), no con cualquier pago. Con la última cuota a medias, Hoy sigue avisando «última cuota este mes».
5. **D1, definiciones:** huérfano = pago `pre` regular de este mes cuya deuda ya no está en la lista. NC = pago del mes − lo que cobran las compras a cuotas; P = lo pagado; R = NC − P; A = deudas vivas que no son compras a cuotas y sin pago este mes. R ≤ 0 cubierto; R ≥ lo que cobra A, se reparte B − P; si no, se pregunta (con una sola deuda posible se asigna sola). La respuesta se guarda como `to` en todos los pagos huérfanos. Si «Faltan de anotar» se queda no hay huérfano ni pregunta (P1 b). Sin respuesta (por Deudas) se pide el pago completo de cada una.
6. **D1, la marca `pre`:** la pone `payConfirm` cuando `isOnbDebt(d) && needsPlan()`. Una deuda de la bienvenida que se quitó sola por «+ Agregar deuda» también deja un pago `pre` huérfano; al abrir Armá tu plan después puede salir «¿A qué deuda fue?» aunque la persona no vea «antes del plan» como algo especial. **Es lo que dice el spec; conviene que Wilmer lo mire.**
7. **D1, el paso 5:** «Este mes pagás {x}:» usa la suma de `amount + part` y, con el mes cubierto, nunca el texto «distintos a tu plan».
8. **D7:** la fila-puerta sale con 2 o más compras a cuotas contando las terminadas; si no hay cuota viva la fila dice «Tus cuotas» a secas y no «₡0 al mes». La hoja ordena por mes de fin (las terminadas al final) y al cerrar una deuda vuelve a «Tus cuotas».
9. **W1:** sin deudas con saldo la tarjeta de Hoy usa `monthParts().paid` (los pagos regulares desde el último día de pago). Con deudas, sigue la suma de las filas.
10. **U2:** `{date}` de `pay_int_done` sale de `dateWords` (`date_dm`, con el año en curso); `d.aprUnknown` se mira antes que `aprAssumed(d)`; «Cambiar la fecha» recalcula con `okDate`.
11. **(cierre) Una deuda en ₡0 con pagos regulares de este mes sale pagada** con lo que se pagó (pendiente = 0), aunque su parte del mes —calculada con el saldo de inicio— lleve un interés que nunca se anotó (pago de contado, o «Intereses incluidos» en 0). Es 6l F: «una deuda en ₡0 ya terminó».
12. **(cierre) «La próxima termina en {month}» lleva el año si el mes cae en otro año** (`date_my`: «noviembre de 2027» / «November 2027»); en el mismo año, solo el mes, como pide T6.
13. **(cierre) Invariante 1 de §5** («Sumar los pagos del mes en Hoy = presupuesto, siempre») necesita su excepción: si todas las deudas con saldo son compras a cuotas, lo de más queda libre (6l S 8, P2 b) y las filas suman solo las cuotas. La segunda mitad de 6l A «Minicuotas D1» («si solo quedan cuotas, lo de más va a la más chica») queda reemplazada por 6l S 8.
14. **(cierre) Los modelos independientes** (`modelosindependientes.py`) entran a la lista de pruebas de CLAUDE.md.

**Decidido en el cierre de v7.59 (Wilmer, 8 oct):** (A) con solo compras a cuotas y plata de más, se deja solo la parte cierta de la frase de Deudas, se esconde «Cuál va primero» y Armá tu plan no pregunta «¿Cuánto más podés pagar?»; (B) la regla 4 va así; (C) con un préstamo al 0 % y compras a cuotas, Tu plan dice «Primero {name}, la más pequeña. Ninguna cobra intereses.» / «First {name}, the smallest. None charge interest.»; (D) «cubre justo los intereses» se queda aunque se borre el campo, la pregunta «¿A qué deuda fue?» con la deuda de la bienvenida quitada se queda, y `.btn` lleva `text-align:center`. A, C y el `text-align` entran en v7.60. Informe: `docs/investigacion/2026-10-08/v759/CIERRE.md`.

**Decidido en el cierre de v7.60 (Wilmer, 8 oct, con fotos):**
1. **Solo compras a cuotas.** Se esconde la línea «Primero {name}…» en Deudas y «Tu plan empieza por {name}» en Armá tu plan. Con lo de más en 0, la frase queda en su primera mitad: «Pagás <strong>{budget}</strong> al mes: justo lo necesario.» / «You pay <strong>{budget}</strong> a month: just what is needed.» (clave nueva `plan_budget_min_cuo`). Regla de construcción: en ese caso se abre cada pantalla (Deudas, Tu plan, Armá tu plan 1–5, Cambiar mi pago, ¿Y si…?) y se lee cada frase; toda frase que nombre una deuda «primero» o diga que el pago de una compra a cuotas pasa a otra se esconde igual (sin texto nuevo) y se lista en el cierre.
2. **Préstamo al 0 % con compras a cuotas** (cambia C del cierre de v7.59): «Primero {name}. Ninguna cobra intereses.» / «First {name}. None charge interest.» «la más pequeña» era falso si el préstamo es mayor que las cuotas. Wilmer pidió además opciones de rediseño de esa parte de Tu plan (en estudio, `docs/investigacion/2026-10-08/tu-plan-rediseno/`).
3. **Cero a la izquierda.** Si el campo de monto dice exactamente «0» y se teclea un número, el 0 se va («5,000», no «05,000»). Lo pegado no cambia (un número de 20 dígitos sigue contando 20, V750-5).
4. **«¿Por qué este orden?»** sigue escondida con solo compras a cuotas.
5. **P8 b en todas las monedas** (aclaración, no decisión nueva): la respuesta P8 b no distingue moneda; el guion de v7.60 la había limitado a colones y con dólares «1,500» quedaba 1.50. La pregunta se explicó con colones: si Wilmer quiere otra cosa en dólares, se cambia.
6. **La fecha de fin se queda quieta al pagar lo planeado** (Wilmer, 8 oct: «Sí, quieta»; cambia la regla 4 de v7.59). «Terminás todo en…» (pasos 2 y 5 de Armá tu plan, y donde se diga) sale de cómo estaban las deudas el 1.º del mes, con el plan del mes completo; pagar lo de este mes, entero o a medias, no la mueve. Lo que baja es la cuenta de meses que faltan. Antes, con la tarjeta pagada y el préstamo no, el paso 5 decía octubre o diciembre de 2027 cuando lo cierto era noviembre (`docs/investigacion/2026-10-08/tu-plan-rediseno/maquetas/tuplan-fecha.png`). `pruebas/mathcheck.py` tiene que bajar el saldo de lo pagado (hoy marca «pagada» sin bajarlo y no ve el cobro doble), con un modelo independiente.
7. **Si Tu plan dice cuándo terminás, va sin el mes:** «Terminás todo en unos {n} meses.» (Wilmer, 8 oct: «Sin el mes»). Depende de qué rediseño elija (pregunta abierta, con fotos).
8. **Paso 4 con empate de tasas (o tasa poco clara) en «la más cara»: solo el ahorro**, sin el porqué (Wilmer, 8 oct: «solo el ahorro, creo que el por qué debería de estar en una zona más detallada»). Textos nuevos: «Te ahorra {amount} de intereses frente a empezar por la más pequeña.» / «It saves you {amount} in interest compared with starting with the smallest.»; «Da casi igual por cuál empecés.» / «It hardly matters which one you start with.»; «Empezar por la más pequeña te ahorraría {amount} de intereses.» / «Starting with the smallest would save you {amount} in interest.» Antes decía «Es la que cobra más intereses (36 % al año)» con dos tarjetas al 36 % (`maquetas/paso4-empate.png`), contra 6l S 11. Lo que dijo del porqué («en una zona más detallada») se tiene en cuenta en el rediseño de Tu plan.
9. **Rediseño de Tu plan: opción 1, «Lo que hace el plan»** (Wilmer, 8 oct: «B recomendada», con fotos; `docs/investigacion/2026-10-08/tu-plan-rediseno/OPCIONES.md`, sección 1 y «Reglas comunes»). La parte de abajo de la tarjeta deja de explicar por qué va primero una deuda y dice solo lo que calcula el motor:
   - **Aviso** como hoy (no alcanza `plan_budget_short*`, los intereses se comen el pago `plan_under`, justo lo necesario `plan_budget_min` / `plan_budget_min_cuo`).
   - **«Lo de más va a <strong>{name}</strong>.»** / «What you add on top goes to <strong>{name}</strong>.» (`plan_more_to`): la meta del motor de este mes con los saldos del inicio del mes (`monthSplit(monthStart())`, la misma de «Cuánto va a cada deuda»); si ya quedó en cero este mes, la que sigue en ese plan; si ese mes lo de más termina una y sobra, las dos («A y B», con `list_and`). No `targetDebt()` tal cual (con solo compras a cuotas devuelve una y el motor no le manda nada). Sale solo con lo de más mayor que 0 y más de una deuda; con solo compras a cuotas, no. No cambia al pagar (completo o a medias).
   - **«Terminás todo en unos {m}.»** / «Everything is paid in about {m}.» (`plan_end_about`), sin el mes (punto 7), con la fecha quieta (punto 6).
   - La nota de las compras a cuotas, si hay.
   - **«Cuál va primero», el ahorro y «¿Por qué este orden?» solo si los dos órdenes dan un plan distinto** (fechas o intereses). Con los dos iguales no salen (hoy salen en 8 de 10 casos y cambian algo en 3).
   - Se van las frases del porqué que solo usa esta tarjeta («Primero {name}, la más pequeña…», «la más cara…», «la única que cobra intereses», «libera {amount} al mes para…», «La primera en quedar en cero…», «Con tus deudas, los dos órdenes dan lo mismo…»). El porqué queda en «¿Por qué este orden?» (Wilmer: «el por qué debería de estar en una zona más detallada»).
   - Va junto con el punto 6 (la fecha quieta): sin él, la fecha de Deudas cambiaría al pagar. Las pruebas que leen estas frases o `#planOrder` (18 en v7.60) se ponen al día en el mismo commit; el paso del recorrido de Deudas que apunta a `#planOrder` se revisa.
   - Pendiente de Wilmer: el consejo del recorrido de Deudas dice «el mes en que terminás» (`ct_debts1_b`) y la tarjeta ya no dirá el mes.

**Decidido el 12 oct (noche): tanda 2 de «Tu turno» y en el chat.** Las tres respuestas de la página (https://claude.ai/artifact/Fdiw4S8Bb7A8jd4fkR4bqe, `respuestas`, 12 oct, 3:10–3:11 p. m., hora de Costa Rica) son «A», la recomendada:
10. **Paso 5 con dos compras a cuotas que terminan el mismo mes** (`p6-paso5-empate`, A): solo «Terminás todo en {m}», como en la v7.60. «{name} queda en cero en {m}» no vuelve en ese caso (hacía creer que esa va antes). Lo construyó la v7.60 sin decisión de Wilmer; ahora está decidido. No cambia código.
11. **Pegar sobre un campo que dice «0»** (`p8-pegar-cero`, A; cambia el punto 3 de arriba, «Lo pegado no cambia»): si el campo de monto dice exactamente «0», lo pegado lo reemplaza («5,000», no «05,000»), igual que al teclear. Un número pegado en un campo vacío o con otro valor sigue igual (los 20 dígitos de V750-5). Va en la v7.61.
12. **El marco del recorrido no corta renglones** (`p9-marco-recorrido`, A): el marco que ilumina deja aire debajo, en Deudas (paso que ilumina «Tu plan», y paso 2) y en Progreso paso 1. El revisor probó 20 px en el navegador: Deudas a 360 y 390 px sin renglones cortados. Antes de mostrarlo se mide a 320 px y en Progreso. Viene de antes (la v7.59 publicada también lo hace). Va en la v7.61.
13. **«Twice a month» en inglés** (Wilmer, 12 oct, en este chat: «twice a month en v7.61»; las frases las aprobó en el chat de Diseño, libro H1: 12:58 p. m. «1 sí» y 2:50 p. m. «sí, apruebo la frase en inglés»). «Every two weeks» es cada dos semanas (26 pagos al año), no la quincena (24). En la v7.61:
   - `ob_h3note` (en): «Paid twice a month: add both. If it changes, use a slow month.»
   - `sal_hint` (en): «If you are paid twice a month, add both. If what comes in changes, use a slow month. If you run a business, use what you take home.» **Supuesto mío:** Wilmer aprobó la frase corta para la bienvenida; aquí cambia solo la primera oración, con «twice a month». El resto de `sal_hint` sale con la hoja «Lo que te llega al mes» (H1 «A», v7.66).
   - El español no cambia.

**Para la v7.61, decidido el 10 oct en el chat de Diseño** (libro `docs/DECISIONES.md` de `claude/investigacion-finerd`, filas W22, W23 y N58-5; el mensaje con el parche y la prueba de W23: `docs/investigacion/2026-10-12/mensaje-chat-app.md` de esa rama):
14. **W23 · Tu plan solo lleva la forma D** (Wilmer, 10 oct: «w23 se arregla ya, es algo pequeño»; viendo la maqueta O: «la raya se va con la etiqueta»). En la app, el monto de «Tu plan» lleva siempre la etiqueta «Esto pagás / al mes» (6l J) y nunca la raya, el fondo ni el crecimiento. El valor guardado en `homecoming.proto.resalte` ya no se lee; A, B, C y E quedan como historia. Lo vio en el recorrido: un teléfono que guardó A en el prototipo seguía mostrando la raya. Prueba: `w23test.py` de la rama de Diseño (`docs/investigacion/2026-10-10/w23-raya-recorrido/`); `tourtest.py` y `etiquetadtest.py` dejan de esperar A, B, C o E en el mismo commit.
15. **W22 · La barra del ahorro de emergencia no se reinicia** (Wilmer, 10 oct: «a»; lo vio en la maqueta O: «cuando toco ya pagué, como que se reinicia la barra de ahorro de emergencia y vuelve donde estaba»). Tocar «Ya pagué», o cualquier cosa que no cambie el ahorro, no vuelve a animar la barra desde cero: la barra se mueve solo cuando cambia lo ahorrado, y desde donde estaba. **Causa sin verificar:** en Chromium no se reprodujo, y lo vio en la maqueta, no en la app. Primero se busca el caso en la app con una prueba que falle; si en la app no pasa, se dice así y no se toca código.
16. **N58-5 · «36%» sin espacio en español, solo en el paso 4 de Armá tu plan y en Tu plan** (Wilmer, 10 oct: «36% es lo que habíamos decidido, no sé por que el porcentaje tiene ese espacio»). Tu plan ya lo escribe así (`plan_aval_tie`: «({apr}% al año)»); el paso 4 no: seis frases con «({apr} % al año)», `wz4_why_aval`, `wz4_why_aval_tiny` y `wz4_why_aval_costs` (con un espacio que no se parte, U+00A0) y sus tres `_onb` (con espacio común). Los otros 13 textos con espacio antes de «%» esperan a Wilmer (O10 del libro; ESTADO decía 14) y no se tocan: los ejemplos (`demo_cards_b`, `demo_house_b`, `demo_cuotas_b`), `ob_reveal_hint`, `tip05`, `tip23`, `st_rate_b`, `apr_note`, `wz_rate_unknown_h` y los cuatro `pay_int_est_*` de «Ya pagué». Contado en la v7.60 (12 oct) por clave del diccionario en español, con espacio común y con U+00A0; una búsqueda solo con espacio común (`[0-9}] %`) no ve los tres de U+00A0. Las frases de empate del punto 8 reemplazan a algunas de estas: se cuenta otra vez después de construir el punto 8. En inglés no cambia. Prueba: lee el paso 4 en español en los casos de las seis claves y falla si encuentra un espacio (común o U+00A0) antes de «%».

17. **«pasan a {next}» y «libera … para {next}» salen del motor, con o sin compras a cuotas** (arreglo de una frase falsa, sin texto nuevo; lo halló la revisión del cierre de v7.60b, 12 oct). Sin compras a cuotas, el paso 5 y Deudas toman {next} de `rank` con los saldos de hoy, y el motor reordena por el saldo de cada mes: en 99 de 1,431 mezclas al azar (6,9 %) nombran una deuda distinta de la que recibe lo de más (ejemplo: préstamo de 685,000 al 30 %, préstamo de 680,000 al 40 % y tarjeta de 155,000, bola de nieve: la frase dice el de 680,000 y el motor paga el de 685,000). Ya pasa en la v7.59.1 publicada. El paso 5 usa `wizNext5` siempre (ya comparado con el modelo independiente de `mathcheck.py`: 0 diferencias en 2,499 mezclas). La frase de Deudas se va con el punto 9; si queda en otro lugar, sale igual del motor. `cuoNext` (Deudas, con cuotas) no nombra una deuda que queda en cero el mismo mes (9 de 1,870 mezclas). Va en la v7.61, antes de abrir la beta a otras personas.

17b. **¿Y si…? con compras a cuotas: dice lo que pasa al anotarlo** (p10 del kanban, Wilmer, 12 oct, 5:15–5:17 p. m.: «prefiero que diga lo que hace pero explicado sencillo en cajas»; leído como A, «que diga lo que pasa al anotarlo, como la v7.58», y Tablero lo lee igual, T015; informe `docs/investigacion/2026-10-12/cuotas-ysi/INFORME.md`, opción 1). Va en la v7.61; las cajitas celestes, en la v7.64.
   - P2 b (6l S 8) vale solo para lo de más de cada mes, que sigue libre con solo compras a cuotas.
   - Un pago de una sola vez («Pongo un pago extra» en ¿Y si…?) va primero a las deudas que reciben lo de más, en su orden. Lo que sobra de ese pago va a las compras a cuotas, en el orden de `rank` con los saldos de hoy (la de menor saldo primero), y les baja el saldo: quedan menos cuotas y la última llega antes, igual que al anotarlo con «Anotar un pago extra». Lo de más del mes no se suma a eso.
   - Las frases de ¿Y si…? recorren las deudas en ese mismo orden: con un préstamo al 0 % y compras a cuotas, primero el préstamo, después las cuotas.
   - «Gasto sorpresa» no cambia. No hay texto nuevo. `mathcheck.py` gana casos con un pago extra y compras a cuotas, que fallan con la v7.60.2.

17c. **¿Y si…? dice el mismo ahorro de intereses que anotarlo** (Wilmer, 14 oct, 21:24Z = 3:24 p. m. CR, tarjeta en el hilo de App: «A · Corregir ya»). Lo halló la prueba de 17b: con una tarjeta sola y ₡50,000 de una vez, ¿Y si…? decía «₡3,352 menos de intereses» y anotarlo daba ₡4,897 menos (₡7,042 → ₡2,145), porque cobraba el interés del mes antes de restar el pago. Venía de la v7.60.2 y de antes. En la v7.61, «Pongo un pago extra» calcula el plan como queda después de anotar cada parte con «Anotar un pago extra» (los saldos de hoy bajan por lo que dice la hoja; el pago al mes y el orden no cambian): los meses, la fecha y los intereses salen de ahí. No hay texto nuevo. Ya decía bien la fecha. **Aclaración (14 oct, noche, por la revisión de la v7.61; sin cambio de regla):** el recorrido sigue el orden de 17b: las deudas que no son compras a cuotas, en el orden en que reciben lo de más este mes (el de Tu plan, desde la base del mes, F1), y la que nombra «Esa plata va a {name}» es la primera de ese recorrido, la misma a la que se le resta. Antes el nombre salía de la base del mes y el pago se restaba a la primera con los saldos de hoy: con un pago de este mes que cambia el orden de la bola de nieve, decía «va a Tarjeta A» y daba el ahorro de ponerlo en el préstamo (₡1,644 en vez de ₡4,702). Una deuda que el plan ya deja en cero este mes no recibe nada de ¿Y si…? y se pasa a la siguiente (como desde la v7.29). **«Terminás N meses antes» es lo que baja «Terminás todo en unos {m}» de Tu plan al anotarlo** (la fecha quieta, F2, antes y después de anotar), no la diferencia del plan con los saldos de hoy: la prueba aparte halló 9 de 30 casos donde la hoja decía «3 antes» y Tu plan bajaba 2. **Aclaración (16 oct, ronda 6 de la revisión, N12; sin cambio de regla):** si «Esa plata va a» nombra la siguiente del mismo plan porque la deuda del mes ya quedó en ₡0 hoy (F6), el recorrido empieza por esa y sigue con las demás en el orden del mes. **H9 de la ronda 6 (16 oct; no es la «H9» de M; sin regla nueva):** «el orden del mes» es el del mes 1 del motor desde la base (con 8e.9 y después del interés y el mínimo del mes), el mismo que reparte las filas; antes la cola del recorrido salía de ordenar la base sin eso, y ¿Y si…? y «Me cayó plata extra» podían nombrar otra deuda que Tu plan (`/mnt/project-files/revision/v762-revision-ronda6-2026-10-16.md` §4). Wilmer eligió arreglarlo antes de subir la v7.62 («Antes de subir», tarjeta del hilo de Revisión, 21:52:47Z).

**v7.61 · Reglas exactas de la fecha quieta (14 oct; Wilmer dio el sí a la v7.61 el 14 oct, 17:34Z, en el chat del project; **aprobadas por Wilmer el 14 oct, 20:19Z = 2:19 p. m. CR, tarjeta en el hilo de App: «Aprobar todo» —«Empiezo la v7.61 con estas reglas y F5 como lo propuse»—, C1 a C7, F1 a F7 y F5 sin mover la fecha**).** Precisan el punto 6 para que el código y un modelo aparte (escrito solo con este párrafo, sin ver el código) den lo mismo. Lo que no está aquí sigue como en §3 (interés del mes = saldo × tasa anual ÷ 1200, mínimos primero, el resto a una deuda, rollover).
- **Convenciones del cálculo (C1 a C6; ya son así en el código de la v7.60.2, `simulate`, `dueMin` y `cents`; se escriben aquí para aprobarlas y para el modelo aparte, no cambian nada):**
  - **C1 · Tasa.** La tasa al año que se escribe es nominal. El interés del mes es saldo × tasa ÷ 1200 (entre 12 meses y entre 100). No se cuentan días ni se usa tasa efectiva. Cada mes del plan es un paso igual.
  - **C2 · Orden dentro del mes.** Primero el interés del mes se suma al saldo con que empezó el mes. Después sale el pago al mes: primero las pólizas, después el mínimo de cada deuda (el mínimo menos su póliza) y lo que sobra a una sola deuda, según el orden (bola de nieve o avalancha). Si esa queda en cero, lo que sobra pasa a la siguiente en el mismo mes.
  - **C3 · Redondeo.** Cada interés y cada pago se redondea a céntimos en cada paso. En pantalla los montos van en colones enteros.
  - **C4 · Mínimo.** El que escribe la persona, redondeado hacia arriba a colones enteros (₡96,859.45 cuenta como ₡96,860; en dólares, a dólares enteros: `dueMin`). Si la deuda debe menos que su mínimo, el mínimo es lo que debe ese mes (saldo + interés del mes + póliza), también redondeado hacia arriba (6e5 B). El pago al mes nunca es menor que la suma de los mínimos.
  - **C7 · Cómo se prueban los casos de los bancos.** El modelo aparte mete el monto, la tasa y la cuota con céntimos del banco, sin mínimo, y comprueba las dos cosas: que después del mes del plazo del banco quedan menos de ₡1 (o menos de $1) y que el último pago, más ese resto, está a menos de ₡1 (o $1) de la cuota del banco. Ese resto existe: con la cuota exacta al céntimo, ₡5,310,000 a 84 meses deja ₡0.65 y ₡531,000 a 24 meses deja ₡0.02 (cuenta aparte del revisor, 14 oct). La prueba sigue siendo de dos lados: con menos interés del debido el último pago sale mucho menor que la cuota; con más interés, el resto pasa de ₡1. Solo el plazo no alcanza: con menos interés del debido el plazo puede salir igual (lo halló la revisión del 14 oct).
  - **C5 · Compras a cuotas.** Pagan su cuota y nunca reciben lo de más (6l S 8).
  - **C6 · Cuándo no hay plan.** Si el pago no cubre los mínimos, no se simula (§3). Si el saldo total no baja en un mes completo, después del segundo, el plan no termina. Tope: 1200 meses.
  - **Casos de bancos (14 oct, `/mnt/project-files/app-calculadoras/guia.md`):** Banco Popular (7 casos) y Banco Nacional (2) calzan con C1 a menos de ₡1. El BCR cobra «días exactos / año comercial» (interés = saldo × tasa ÷ 360 × días del mes; lo dicen sus páginas de préstamos): con una tasa de contrato, la app cuenta cerca de 2 % menos de interés en todo el préstamo y la fecha de fin sale igual. Si se cambia la cuenta para esos préstamos lo decide Wilmer (tarjeta en el hilo de App, 14 oct; recomendado: no por ahora).
  - **Aclaraciones de C2, C4, C6 y F1 (14 oct, al construir la v7.61: así ya lo hace el código de la v7.60.2; no cambian ningún número, salieron al comparar el modelo aparte con la app):**
    - **C2 · Cuándo se decide el orden.** El orden para lo de más se decide dentro de cada mes, después de sumar el interés y pagar las pólizas y los mínimos, con el saldo que queda en ese momento. Bola de nieve: el saldo menor. Avalancha: la tasa mayor; con la misma tasa, el saldo menor. Con un empate va primero la que está antes en la lista. «Faltan de anotar» va de última (6l Q).
    - **C4 · El mínimo dentro de la cuenta.** Dentro de la cuenta de cada mes, a cada deuda le toca (además de su póliza) lo menor entre lo que debe (saldo + interés del mes) y su mínimo menos la póliza, con los céntimos que se escribieron. El redondeo hacia arriba de C4 sirve para ver si el pago al mes alcanza y para lo que se muestra; la diferencia (menos de ₡1 por deuda) queda en lo de más.
    - **C6 · Sin deudas.** Sin deudas con saldo, el plan tiene 0 meses. «El saldo total no baja» se mira desde el mes 3: al final del mes el total no es menor que al empezar ese mes.
    - **F1 · El capital de un pago** es su total menos el interés y la póliza, y nunca baja de 0.
    - **F2 · Dónde se queda el arreglo de antes.** Con un pago anotado antes de armar el plan a la deuda de la bienvenida, que cubre el mes o que se asignó a una deuda («¿A qué deuda fue?», 6l S D1), la base del mes no se sabe: ese pago no bajó el saldo de ninguna deuda en la app. Ahí la fecha sigue como en la v7.60.2 (corre un mes con las deudas de pago completo). También si el plan desde la base no termina y el de hoy sí. Solo pasa el mes en que se arma el primer plan. **Aprobado** (Wilmer, 15 oct, 08:18:49Z = 2:18 a. m. CR, en el hilo de la revisión de la matemática: «si a todo siempre y cuando para poder mostrar un producto pulido y correcto, revisa las otras no? si da tiempo para la beta. tenemos que entrenar y mostrar números correctos siempre. Solo que no agreguemos texto extra»; leído como sí a las recomendaciones 1 a 4 del informe `/mnt/project-files/revision/v761-revision-2026-10-15.md`, lectura que también hizo la directora). Lo escribí el 14 oct, 20:32Z, como supuesto mío. No cambia ningún número que ya se veía en la v7.60.2: en esos casos la fecha queda como hoy.
  - **Ojo:** los bancos pueden calcular distinto (intereses por día en tarjetas, tasa efectiva, seguros dentro de la cuota). Los casos de las calculadoras de los bancos (pedido de Wilmer, 14 oct) dicen cuánto se aleja la app; si se aleja mucho, se propone un cambio aparte.
- **F1 · La base del mes.** Para cada deuda: su saldo de hoy más el capital de los pagos normales («Ya pagué», no «Me cayó plata extra») con fecha en el mes del calendario de hoy (lo que hace hoy `monthStart()`). Una deuda agregada este mes entra con su saldo de hoy. Una deuda quitada no entra.
- **F2 · «Terminás».** El plan se simula desde la base del mes con el pago al mes y el orden de hoy. El mes 1 es este mes. «Terminás» es este mes más (meses del plan − 1), y «en N meses» es N = meses del plan. Vale para los pasos 2 y 5 de Armá tu plan (con las deudas del armado) y para «Terminás todo en unos {m}» de Tu plan. En el paso 5, «Empezás por», «{name} queda en cero en {mes}» y «{min} pasan a {next}» salen de ese mismo plan desde la base (aclaración del 14 oct, noche, por la revisión: antes la deuda y «pasan a» salían del plan con los saldos de hoy y la fecha del de la base, y con un pago de este mes podían nombrar otra deuda que Tu plan). Se va el arreglo de hoy que corre la fecha un mes (`planEnd`, `sh`).
- **F3 · Lo que no mueve la fecha:** anotar un pago normal de este mes, entero o a medias (la base no cambia). **Lo que sí la puede mover:** «Me cayó plata extra» (baja el saldo y no vuelve a la base, así que la fecha queda igual o antes); cambiar el pago al mes o el orden; agregar, quitar o cambiar el saldo de una deuda.
- **F4 · Al empezar otro mes** la base es la del mes nuevo. Si se pagó lo planeado, la fecha no cambia y N baja en 1. Si no se pagó, la fecha puede correrse más tarde: es lo honesto.
- **F5 · ~~Pagar de más en «Ya pagué» no adelanta la fecha~~** (reemplazada el 14 oct por la F5 A de abajo: lo pagado de más que la parte del mes sí adelanta la fecha): ese pago cuenta entero como normal, y quien quiera adelantar usa «Me cayó plata extra».
- **F5 · A, decidida (Wilmer, 14 oct, 21:17Z = 3:17 p. m. CR, tarjeta en el hilo de App: «A · Que adelante», y en el chat: «vamos con A»; reemplaza la F5 de arriba).** Al construirla salió que con la F5 aprobada, pagar toda una tarjeta con «Ya pagué» deja la fecha igual hasta el mes que viene (ejemplo: tarjeta de ₡300,000, se pagan ₡309,000 cuando el plan pedía ₡60,000: «Terminás» sigue en nov. 2027 y el 1.º de noviembre salta a ago. 2027; con solo los mínimos, el salto fue de 21 meses). La propuesta: si los pagos normales de este mes a una deuda pasan su parte del pago del mes (la del plan con la base del mes, como en «Cuánto va a cada deuda»), lo que pasa de esa parte cuenta como «Me cayó plata extra»: no vuelve a la base, y la fecha puede adelantarse ese mismo día. La base de esa deuda nunca queda por debajo de su saldo de hoy. Pagar la parte entera o menos no mueve la fecha.
- **F6 · «Lo de más va a {name}»** (punto 9) sale de la misma base del mes (`monthSplit(monthStart())`). **Desde F5 A (Wilmer eligió A en la tarjeta del hilo de App, 15 oct, 04:35Z = 10:35 p. m. CR del 14 oct, «A · Misma deuda»):** sale de la misma base que «Terminás», con lo pagado de más ya restado (F5 A). Lo mismo «Esa plata va a» de ¿Y si…? y «Empezás por» del paso 5. Si no, pagando de más con «Ya pagué», Tu plan decía «Lo de más va a X» y el paso 5 «Empezás por Y» (la prueba aparte lo halló en 5 de 30 casos). Ese cambio se construyó antes del sí (error mío, regla 1); Wilmer lo confirmó después con A. Cambia también la deuda que sugieren «Me cayó plata extra», el aguinaldo de Tu plata y «¿Por qué este orden?» (todos usan la meta del mes). Si la meta de la base ya quedó en cero hoy (pagada entera con «Ya pagué»), «Lo de más va a» de Tu plan, «Esa plata va a» de ¿Y si…?, «Empezás por» del paso 5 y la meta del mes (la que sugieren «Me cayó plata extra», el aguinaldo y «¿Por qué este orden?») nombran la siguiente del mismo plan (revisión 2 de la v7.61).
- **F7 · Cómo se prueba.** `pruebas/mathcheck.py` gana un modelo aparte que lee solo F1 a F6: con saldos, pagos normales y extra de este mes y del anterior (al azar), calcula la fecha y N, y los compara con la app. Además baja el saldo de lo pagado (hoy marca «pagada» sin bajarlo). Antes de usarla se la ve fallar con la v7.60.2 (se esperan diferencias con una deuda pagada a medias o una que quedó en cero este mes; no está comprobado: si no falla, se dice y se revisa el modelo).

**Decidido el 12 oct (noche): arreglos por la letra, antes de subir la v7.60** (Wilmer, chat de la app: 9:12 p. m. «B», no subir hasta arreglarlo; 11:26 p. m. «hagamos la A recomendada, dale»; informe `docs/investigacion/2026-10-13/tres-fallas-fuente/LEEME.md`). La app usa la letra del teléfono (`--ui`); con una letra más ancha que la de las pruebas viejas (Inter en el contenedor; SF Pro en el iPhone, parecida en ancho: supuesto, no comprobado en iPhone), cuatro cosas no cabían. Ninguna cambia un texto ni la letra:
18. **Stickers de Progreso a 340 px o menos:** el espacio entre las tres columnas de la tira baja de 12 a 8 px, para que «December» (y «Diciembre») quepa sin partirse.
19. **La etiqueta «Esto pagás / al mes» del recorrido (A):** en pantallas de más de 340 px, si al lado del número no cabe, la app achica el número grande de «Tu plan», solo mientras está la etiqueta y nunca por debajo de 28 px, hasta que quepa al lado; si ni así cabe, la etiqueta baja. A 340 px o menos baja siempre, como ya estaba aprobado a 320 (sin esta regla, a 320 con una letra angosta el número se achicaba y la etiqueta quedaba al lado). Se mide al abrir el paso: si se gira el teléfono con el paso abierto, el número queda como estaba hasta el paso siguiente (la etiqueta que bajaba ya era así). Corrige lo de 6l J («cabe desde 375 px… también con montos de siete cifras»): con una letra ancha y ₡1,250,000 en inglés faltaban 14.7 px a 375 y sobraban 0.3 px a 390.
20. **La fila del ahorro en Tu plata a 340 px o menos:** los espacios entre el nombre, el monto y la flecha bajan de 12 a 6 px, para que «Apartá tu ahorro de emergencia» quepa en 2 renglones. Va en todas las filas de «Cuando te pagan, en este orden» (`#payOrder`) y en la del total («Lo que te queda»), no solo en la del ahorro, para que los montos sigan en la misma columna.
    - **Corrección, decidida el 13 oct (Wilmer, kanban, `app-p16-menos-pegado`, 10:41 a. m. hora de Costa Rica: «A»).** Con los 6 px de arriba, el «−» de los montos (cuelga 10,2 px hacia la izquierda, `#payOrder .amt .nw{margin-left:-.6em}`) se monta sobre la última palabra del nombre a 340 px o menos (hasta −4,0 px con los datos de ejemplo; la v7.59.1 con esos datos nunca bajaba de +4,3, y con montos chicos como ₡95,000 o ₡5,000 baja a 1,9–2,1 px: el piso de diseño es 12 − 10,2 = 1,8 px, sin montaje). Los espacios vuelven a 12 px y lo que baja es la flecha ›: se acerca al monto con `margin-left:-8px` en `#payOrder .row-btn .chev` y `#payOrder .mn-tot .chev`, solo a 340 px o menos. El nombre y el monto quedan como en la v7.59.1 y la flecha a 4 px del monto. «Apartá tu ahorro de emergencia» sigue en 2 renglones y los montos siguen en la misma columna. El revisor midió el arreglo inyectando el CSS (mínimo +2,4 px entre el «−» y el texto, a 320, 330 y 340 px, español e inglés, las dos letras; informe en `docs/investigacion/2026-10-13/menos-pegado/`). `letratest.py` mide además que el «−» quede a 2 px o más del texto del nombre con los datos de ejemplo, y a 1,5 px o más con montos chicos (₡95,000 de lo básico, ₡5,000 al mes). Con el arreglo el mínimo medido es 1,8 px (letra del contenedor, 330 px, montos chicos): igual que el piso de la v7.59.1, no peor. Con ahorros de 6 cifras o «lo que puedas», «Apartá tu ahorro de emergencia» sigue en 3 renglones a 320 con la letra del contenedor, como en la v7.59.1: el punto 20 vale para montos de 5 cifras. Sigue sin probarse con SF Pro.
21. **Pruebas con dos letras:** las pruebas de medidas corren con la letra del contenedor y con Liberation Sans (`FONTCONFIG_FILE=$PWD/letra-angosta.conf` desde `pruebas/`), y las dos tienen que pasar. `letratest.py` mide que los montos de Tu plata queden en la misma columna. Sigue sin probarse con SF Pro: lo último lo mira Wilmer en su iPhone.
22. **Dos pruebas que medían otra cosa:** `tuitest` u14 apoya el dedo donde no haya nada tocable (con la letra ancha caía sobre un botón y abría una hoja; la app hacía lo correcto) y falla si lo que queda bajo el dedo es tocable; `v758test` p20 no se cambia: halló de verdad que la línea D9 de 6l S seguía diciendo «Reemplazar… por la frase que Wilmer elija (W7)», aunque W7 se decidió «a» el 6 oct; se arregló el spec (12 oct, noche).

**Reglas que salieron del cierre de v7.60b (12 oct, informe `docs/investigacion/2026-10-12/v760-cierre/CIERRE.md`; revisado: `REVISION-CIERRE.md`, «se puede unir»).** La 4, la 5 y la 6 arreglan una frase falsa o un hueco, sin texto nuevo, y se le muestran a Wilmer con foto (`docs/investigacion/2026-10-12/v760-cierre/fotos-cierre/`); la 2 y la 3 cumplen la regla 3 de M ya aprobada; la 1, la 7 y la 8 son internas.
(1) **H10, regla 8 de M:** un campo que la app llena con un dato guardado lleva el número y el texto que escribió; al guardar, si el texto sigue igual, vuelve el número tal cual (`numK`). `num()` y `numS()` no cambian. Vale también para la tasa de Armá tu plan. Todo campo nuevo que la app llene con un dato y relea al guardar se lee con `numK`. (Un dato con 3 decimales se leía ×1000 en «Ya pagué», Lo básico, el paso 3 y la hoja de la cuota también en la v7.59.1 publicada.)
(2) **H8, regla 3 de M:** con céntimos de un dato, un número que entra dentro de los céntimos y los haría pasar de dos no entra: el campo y el cursor quedan igual. En la parte entera sí entra.
(3) **H9, regla 3 de M:** «escribir todo de nuevo» incluye seleccionar todo el campo y escribir, pegar o componer encima; «.505» da «0,505», como en un campo vacío.
(4) **H6a:** con compras a cuotas, «pasan a {next}» del paso 5 sale del motor: la primera deuda que recibe lo de más desde el mes en que {name} queda en cero y que termina después de ella. Si ninguna la recibe, se dice solo «{name} queda en cero en {m}.» (punto 17 lo extiende a todos los planes).
(5) **H6b:** «Faltan de anotar» no se sugiere como primera mientras quede una deuda tuya que reciba lo de más; las compras a cuotas no cuentan (regla 2 de v7.59). Con «Faltan de anotar» y solo compras a cuotas, el paso 5 dice «Tu plan empieza por Faltan de anotar», como Deudas.
(6) **Pantalla:** el recibo del paso 5 va a 20 px del título aunque falte la frase de arriba.
(7) **Pruebas:** una prueba que recorre pasos comprueba a qué paso llegó (`wiz.step`) antes de medir.
(8) **Pruebas:** un control «queda como hoy» se escribe con lo que dice el motor, no con lo que hoy muestra la app.

**Reglas de M que salieron al construir v7.60 (informe en `docs/investigacion/2026-10-08/v760/CIERRE.md`). Aprobadas por Wilmer el 12 oct, «A: Sí, todas», en la página de preguntas (https://claude.ai/artifact/Fdiw4S8Bb7A8jd4fkR4bqe, `p2-reglas-montos`), con 8 ejemplos comprobados en v7.60 y 3 fotos: «520000» → 520,000; «520.000» → 520,000; «1500.50» → 1,500.50; «1500.505» → 1,500,505; saldo guardado 4,876.32 y un 5 al final → 4,876.32; campo en 0 y un 5 → 5; pegar 20 dígitos → 01,234,567,890,123,456,789; borrar el punto de 1,500.50 → 1,500. Las reglas internas (5, 9 a 13) se le describieron como internas, sin efecto visible.**
(1) La coma o el punto que se toca es el decimal, con dos números como máximo; nunca se agrega «.00». (2) P8 b vale en todas las monedas. (3) **Céntimos de un dato:** si el campo ya tiene céntimos cuando lo tocás (un saldo guardado, en una hoja o en Armá tu plan), un tercer número después del punto no entra; si borrás el punto o escribís todo de nuevo, P8 b vuelve. Así ni «4,876.32» con un 5 al final se vuelve 4,876,325, ni «1,500» escrito sobre un campo con céntimos queda 1.50. (Corrige la regla del constructor, que miraba solo el valor con que se dibujó el campo.) (4) En `1500.505`, P8 b da 1,500,505. (5) Lo pegado o dictado se lee como `num()`. (6) Borrar el punto borra los decimales; Borrar sobre una coma de miles se lleva el número de al lado; solo con un borrado de verdad (`inputType`), no al pegar «18000» sobre «18,000». (7) No se quitan ceros de la izquierda salvo el caso 3 de arriba. (8) El campo muestra el dato completo, sin redondear; abrir y guardar sin tocar no cambia nada. (9) Al salir de un campo reescrito la app dispara `change` (WebKit no lo hace). (10) M vale en los 23 campos marcados `data-amt`; fuera: tasa, día de pago, cuotas que faltan, horas, % de aumento. (11) Con un teclado que compone los dígitos, el campo no se toca hasta que termina la composición o se sale del campo. (12) Lo guardado no se reformatea (`num`, `numS`, `fmtIn`, `okFile`, `okShared`, `edited`, `money` iguales a v7.59). (13) `amtNorm` y `numS` normalizan igual.

**Reglas que salieron al construir v7.58 (7 oct):** (1) una frase que dice «la más cara» solo sale cuando la tasa de arriba es clara; con «No la sé» o empate se dice solo lo que se sabe; (2) los nombres de deudas se juntan con la clave `list_and` del diccionario, no con `Intl.ListFormat` (cambia con el navegador y no existe en Safari viejo); (3) al arreglar una rama de un texto se buscan las otras ramas que dicen lo mismo. Informe: `docs/investigacion/2026-10-07/v758/CIERRE.md`.

**Decidido en el cierre de v7.57 (Wilmer, 6 oct):** (1) paso 4: cuando «Faltan de anotar» se ve y es más pequeña o más cara, los textos dicen «de las que anotaste» (unos 14 textos ES/EN, en v7.58), p. ej. «Es la más pequeña de las que anotaste: la ves en cero en {m}.»; (2) `plan_first_only` aprobado tal cual: «Primero {name}. Queda en cero en unos {months} meses.» / «First {name}. It reaches zero in about {months} months.»; (3) error de dedo en dólares: vuelve con $10 o más; (4) en Ajustes, el atrás del navegador o el gesto del iPhone con un dato sin guardar también pregunta «¿Salir sin guardar?» (en v7.58). Informe: `docs/investigacion/2026-10-06/v757/CIERRE.md`.

**Decidido el 13 oct: «Faltan de anotar» explicado en el paso 5** (Wilmer, kanban, tarjeta `app-p17-faltan-de-anotar`, 3:26 p. m. hora de Costa Rica, 21:26 UTC: «A»; nota: «se puede rediseñar con cajitas, esto no lo hemos tocado y si es mejor hacerlo ya»; la tarjeta con las cuatro fotos está en `docs/investigacion/2026-10-13/p17/`). Responde a «no entiendo, explicame» (p13, 12 oct).
1. **Una línea nueva en el paso 5 de Armá tu plan.** Cuando la frase de arriba dice «Tu plan empieza por {name}» y {name} es la deuda de la bienvenida («Faltan de anotar»), debajo va, en el mismo estilo de pista que «Podés cambiar todo esto…»: «{name}: lo que debés y todavía no anotaste.» (inglés: «{name}: what you owe and haven't written down yet.», para que cuadre con «Still to write down»; el inglés lo escribió App y Wilmer no lo ha visto). Una clave nueva `wz5_onb_note` en ES y EN, con {name} (el mismo nombre que la frase de arriba, no un nombre escrito dos veces, regla 7). No sale si la primera es una deuda tuya, ni con solo compras a cuotas y sin «Faltan de anotar» (donde la frase de arriba no sale), ni cuando la deuda de la bienvenida lleva el nombre «Todas mis deudas» (lo que dijiste que debés, sin nada anotado: «lo que todavía no anotaste» no aplica). La guarda es por el nombre guardado (`Faltan de anotar`, `Still to write down` o el viejo `Lo que falta anotar`), no por si hay otras deudas: con datos viejos, una deuda en ₡0 deja llegar al paso 5 con «Todas mis deudas» (lo vio la revisión). Va como **v7.60.1**: caché `homecoming-v7.60.1` (regla 3) y las dos pruebas que fijaban `homecoming-v7.60` se ponen al día en el mismo commit. v7.61 se construye encima.
2. **Lo que no cambia:** el nombre de la fila, «Deudas», «¿Por qué este orden?», «Me cayó plata extra», ¿Y si…? y «Debés en total» siguen como hoy. La frase «Tu plan empieza por Faltan de anotar» se queda (H6b, 5 arriba); la línea nueva la explica, no la reemplaza. Con la A elegida no se vuelve al nombre «Lo que falta anotar» (3 oct).
3. **Texto exacto:** la tarjeta dejó abierta una versión más corta («Es lo que debés y todavía no anotaste.»). Se construye la primera, la que el spec y la tarjeta muestran en la foto; si Wilmer prefiere la corta, es cambiar una clave.
4. **Esta excepción ya estaba decidida:** que lo de más vaya a «Faltan de anotar» cuando solo quedan compras a cuotas es la regla 2 de v7.59 (8 oct, aprobada por Wilmer) contra el 5 oct («nunca»); la línea nueva no la toca.
5. **Su nota sobre rediseñar con cajitas, sin decidir.** El paso 5 y Armá tu plan siguen con el diseño de antes: no hay maqueta de Diseño que los cubra, que yo haya podido confirmar (no revisé las maquetas del plan de 43 puntos una por una; aviso A024 le pregunta a Diseño). El orden aprobado pone el rediseño después de v7.61 (v7.63 Piel, v7.64 Pantallas) y la línea de arriba es de una sola frase, así que se puede reemplazar sin deshacer nada. Recomendación a Wilmer: no rediseñar el paso 5 dentro de este cambio.

**Decidido el 13 oct (noche), tarjeta `app-p18-subir-v7601`: D** (Wilmer, kanban, 04:16:38 UTC del 14 oct = 10:16 p. m. hora de Costa Rica del 13): «quiero probar rediseño con cajitas y aparte quitemos la balanza, estoy seguro que te lo he mencionado antes».
1. **La balanza:** sí lo había dicho (2 oct, 6l J: «creo que la balanza la podríamos quitar? es realmente espacio muerto»), pero se aplicó solo a la tarjeta de Tu plan y este spec escribió «el paso 5 de Armá tu plan conserva su balanza». La única balanza que queda en la app es la del paso 5 (`art('scale')`). Se quita del paso 5; el hueco que deja se mide antes de construir. Va con el rediseño de abajo, no suelto.
2. **Rediseño con cajitas del paso 5:** Wilmer quiere probarlo. Sin decidir cómo se ve: se hacen opciones con fotos en una tarjeta del kanban antes de tocar el código. Las filas de «Tus pagos / Lo de más / Al mes, en total» son hoy líneas sueltas; las filas de «Este mes pagás» ya son una caja.
3. **La v7.60.1 ya está en `beta-prueba`** (1576971, 04:16:18 UTC): se subió leyendo mal su «dale» del chat; su D llegó 20 s después (registro 7b de ESTADO). La línea de «Faltan de anotar» no choca con el rediseño: es una frase que se puede mover a una cajita.

**Decidido el 13 oct (noche), tarjeta `app-p19-cajitas-paso5`: A, con nota** (Wilmer, kanban, 04:43:16 UTC del 14 oct = 10:43 p. m. hora de Costa Rica del 13): «La A pero quiero ver si se puede hacer mas modular con mas cajitas y menos texto, como hemos hecho con otras partes del app.»
1. **Se quita la balanza del paso 5** (ya decidido por la D de p18 y por su pedido del 2 oct). **Cajitas blancas**, no celestes (A).
2. **Sin decidir:** cuántas cajitas y qué texto se va. Wilmer quiere verlo; se prepara otra ronda con fotos en una tarjeta nueva. Cualquier frase nueva o más corta va al diccionario en español y en inglés y la aprueba él antes de construir (regla 7; «siempre me inclino a la menor cantidad de palabras»).
3. **Nada se construye ni se sube hasta su letra en esa tarjeta.** La v7.60.1 sigue en `beta-prueba` (1576971).
4. **Fechas (Wilmer, 14 oct, 04:43 UTC, para el coordinador):** «aunque sea nuestra meta blanda, uno entiende que hay atrasos, a seguir sin pensar tanto en esa fecha es una realidad». El 31 oct no se persigue; la cuenta de la fecha (`docs/investigacion/2026-10-14/la-fecha/`) queda como referencia.

**Decidido el 14 oct (madrugada), tarjeta `app-p20-paso5-modular`: A, con nota** (Wilmer, kanban, 05:09:58 UTC del 14 oct = 11:09 p. m. hora de Costa Rica del 13): «Pero revisa bien por que hay falta de simetría en las cajas de arriba por favor». La tarjeta tiene las fotos de la opción A (`docs/investigacion/2026-10-13/p20/fotos/`) y la lista de frases que cambian. Va como **v7.60.2**.
1. **Qué se construye (paso 5 de Armá tu plan):** sin balanza (se quita `art('scale')`); arriba dos cajitas iguales, «Al mes» (el pago) y «Terminás» (mes y año, y «en N meses» debajo); si el plan empieza por la deuda de la bienvenida, una cajita «Empezás por {name}» con «Lo que debés y todavía no anotaste»; la cajita de cuentas («Tus pagos», «Lo de más» con «Cambiar»), sin la fila «Al mes, en total» (sube a la cajita de arriba); el rótulo «Este mes» sobre la lista de deudas (con pagos distintos al plan sigue la frase larga de hoy); y una cajita final «{name} queda en cero en {mes y año}» con «{monto} pasan a {siguiente}» cuando el motor lo permite (las mismas condiciones de hoy: H6a, cuotas solas, empates; más una: con una sola deuda no sale, porque «Terminás» ya dice lo mismo; lo halló la revisión del 14 oct y se dice en la tarjeta p21). «Podés cambiarlo en Deudas.» al final.
2. **Simetría (la nota de Wilmer, regla nueva):** las dos cajitas de arriba tienen el mismo borde de arriba, la misma altura, el mismo relleno y el mismo tamaño de letra de rótulo y de valor; si un valor pasa a dos renglones (fecha larga a 320 px), las dos cajas siguen iguales. La prueba nueva lo mide a 320, 360 y 390, en los dos idiomas, de día y de noche (la foto de la tarjeta mostraba la de la izquierda 12 px más abajo y más baja: era un defecto de la maqueta hecha a mano, no un diseño).
3. **Frases (español / inglés; el inglés lo escribió App y Wilmer no lo ha visto):** «Al mes» / «Each month»; «Terminás» / «You finish»; «en {n} meses» / «in {n} months»; «Empezás por» / «You start with»; «Lo que debés y todavía no anotaste» / «What you owe and haven't written down yet» (cambia la línea que Wilmer aprobó en p17, que traía el nombre y un punto); «Este mes» / «This month»; «{name} queda en cero en {date}» / «{name} reaches zero in {date}»; «{min} pasan a {next}» / «{min} move to {next}»; «Podés cambiarlo en Deudas.» / «You can change it in Debts.». Salen del paso 5: «Este mes pagás {budget}:» (queda solo con pagos distintos al plan), «Terminás todo en {m}.», «Ahí los {min} que le pagabas pasan a {next}» y «Podés cambiar todo esto cuando querás en Deudas.». Cuenta de palabras del texto del paso 5 con el ejemplo de la tarjeta: 95 hoy, 74 con la A.
4. **No cambia:** las cuentas ni el motor; la lista de deudas tocables; «¿Por qué este orden?»; el botón; el caso de solo compras a cuotas (no sale «Empezás por»); lo decidido en p17 (la explicación de «Faltan de anotar» sigue, ahora debajo de «Empezás por»).
5. **Antes de subir:** tarjeta con las frases en español y en inglés (`app-p21-paso5-visto-bueno`) para su visto bueno del diseño y las frases; la subida a `beta-prueba` se pide en otra tarjeta o con un mensaje suyo que nombre la subida. Nota de la revisión (14 oct): el monto de «Al mes» va con la misma letra que la fecha (17 px, no grande como en la maqueta de p20), por la simetría; con solo compras a cuotas, «Al mes» (el pago completo) y «Este mes pagás…» (lo que sale este mes) pueden diferir: viene de antes, queda anotado.

**Decidido el 14 oct (mañana), tarjeta `app-p21-paso5-visto-bueno`: B** (Wilmer, kanban, 07:56:58 UTC del 14 oct = 1:56 a. m. hora de Costa Rica; sin nota). Contexto: la revisión de pantallas halló que las dos cajas de arriba del paso 5 medían igual por fuera pero no por dentro («Al mes» 2 renglones, «Terminás» 3: hueco a la izquierda, y con fecha larga a 320 px la fecha se partía en dos); mi tarjeta había dicho «simétricas» (error 7b). La B, con sus frases, es lo que aprobó:
1. **Las dos cajas de arriba siguen lado a lado y las dos tienen 3 renglones:** rótulo, valor y un renglón chico. «Al mes»: el pago, y debajo «{n} deudas» / «{n} debts» («1 deuda» / «1 debt»), con {n} = las deudas con saldo que entran al plan. «Terminás»: la fecha **corta** y debajo «en {n} meses» como hasta ahora.
2. **Fecha corta (solo en esta caja):** español `ene.`, `feb.`, `mar.`, `abr.`, `may.`, `jun.`, `jul.`, `ago.`, `sep.`, `oct.`, `nov.`, `dic.` más el año («sep. 2027») (desde la v7.63, setiembre es `sept.`, «sept. 2027»: 8e, 11 B); inglés `Jan`, `Feb`, `Mar`, `Apr`, `May`, `Jun`, `Jul`, `Aug`, `Sep`, `Oct`, `Nov`, `Dec` más el año («Sep 2027»). El resto de la app sigue con el mes largo («queda en cero en noviembre de 2026»). Va al diccionario ES y EN con una clave de meses cortos; no se arma ninguna frase con pedazos.
3. **Frases nuevas (aprobadas con la letra B):** «{n} deudas» / «{n} debts», «1 deuda» / «1 debt», los meses cortos de arriba. Las otras frases del paso 5 son las de «Decidido el 14 oct (madrugada)», punto 3.
4. **Lo que se ve distinto de p20:** el monto de «Al mes» tiene la misma letra que la fecha (17 px, 700); la línea de p17 («Lo que debés y todavía no anotaste») va en letra chica gris (13 px) en vez del tamaño normal. Sin cambio de texto.
5. **Arreglos sin decisión (los halló la misma revisión):** «Lo de más» ya no se parte en dos renglones a 320 px (el recibo dentro de su cajita es 30 px más angosto: la regla de menos de 359 px que antes solo servía a la hoja ahora vale también en el paso 5); el monto de 8 cifras no se corta a media cifra a 320 px.
6. **Prueba (regla):** `v7602test` pasa a medir también el espacio vacío por dentro: las dos cajas con 3 renglones, cada renglón en la misma altura que su par, sin hueco debajo del último, y la fecha en un solo renglón con los 12 meses a 320, 360 y 390, ES y EN, con las dos letras. Tiene que fallar con la v7.60.2 de la primera tarjeta (fecha larga, sin renglón en «Al mes»).
7. **Sigue pendiente:** nada se sube a `beta-prueba` con esta letra; la subida se pide en otra tarjeta.
8. **Lo que dejó la revisión final del 14 oct (se dice a Wilmer en la tarjeta de la subida):** (a) «N deudas» cuenta cada compra a cuotas como una deuda y la línea de «Faltan de anotar» como una sola (confirmar con Wilmer); (b) la fecha corta usa «sep.»: si Wilmer decide «setiembre» (6e5 D) pasa a «set.»; (c) «Lo de más» de 6 cifras ya cabe en un renglón a 320 (relleno de «Cambiar» de 9 a 6 px y 4 px entre piezas, solo a menos de 360 px); con 7 u 8 cifras sigue partiéndose a 320 y 360 (no hay espacio con letra de 17 px: o «Cambiar» debajo del monto, o la fila entera tocable, o letra más chica; decide Wilmer); (d) montos largos en las cajas de arriba a 320 con Inter (medido por el revisor de pantallas, 14 oct): con 7 cifras caben con aire; con 8 el monto entra en el relleno de su caja (queda a unos 8 px del borde en vez de 14, y las dos cajas siguen del mismo ancho); con 9 pasa unos 3 px el borde de adentro; con la letra angosta y desde 360 px aguanta más; arreglo posible (letra del monto más chica a menos de 359 px) espera decisión de Wilmer; (e) quedan sin uso las claves `wz_all`, `wz5_first`, `wz5_one` y el arte de la balanza dentro del archivo (peso; no se tocan sin decisión).
8c. **Pendientes de la revisión de la v7.61 (15 oct), sin cambio en el código hasta que Wilmer decida** (van en la tanda única, T061):
   - El paso del recorrido de Deudas «A cuál le toca primero» («Todas reciben sus pagos. Cuando una se termina, va a la siguiente.») sigue saliendo con lo de más en 0, y entonces ilumina solo «Terminás todo en unos {n} meses». Opciones: dejarlo, o que no salga sin lo de más (como con solo compras a cuotas).
   - El aire del marco del recorrido (punto 12): los 20 px debajo de «Tu plan» y del tarrito están siempre, no solo durante el recorrido. Se ve en la pantalla de todos los días; va con foto.
   - `ct_debts1_b` dice «el mes en que terminás» y la tarjeta de Tu plan ya no dice el mes (N60-9, foto).
   - F5 A con una deuda quitada que tiene un pago este mes: la parte de cada deuda sale de `monthSplit` sobre la base, y «Cuánto va a cada deuda» resta aparte los pagos de las deudas quitadas; pueden no dar lo mismo (inferido por la revisión, sin caso que lo muestre). **Decidido en 8d.**
   - «Me cayó plata extra» sugiere la meta del mes y ¿Y si…? «Pongo un pago extra» se salta la que el plan ya deja en cero este mes (17c): con bola de nieve, ₡50,000, una tarjeta pagada entera hoy, Tarjeta Media ₡300,000 y Préstamo Chico ₡20,000, la primera sugiere Préstamo Chico y la segunda dice «va a Tarjeta Media» (viene de antes; la revisión 3 de la v7.61 lo halló). Opción: que «Me cayó plata extra» sugiera la misma que ¿Y si…?. **Decidido en 8d.**
   - Deshacer sobre un monto en «0» se come un cero (viene de antes; está en la versión publicada; lo halló la revisión del arreglo de cazatest, 15 oct): en un campo de monto que la persona dejó en «0» después de escribir «500», deshacer devuelve «50». La regla D3 de `amtEdit` (escribir delante del «0») lee también el deshacer como si fuera escribir. Comprobado en Chromium; no comprobado en iPhone (agitar o deslizar con tres dedos). Arreglo propuesto, sin cambio visible: que D3 no se aplique al deshacer ni al rehacer. Es un arreglo de código; va después de la v7.61 si Wilmer dice que sí.
   - ¿Y si…? «Esa plata va a» y «Empezás por» del paso 5 con lo de más en ₡0 (pago igual a los mínimos): 17c («en el orden en que reciben lo de más este mes») no dice qué nombran, porque este mes nadie recibe lo de más. La app nombra la meta del orden de este mes (C2: la más chica con bola de nieve, la de tasa más alta con avalancha); Tu plan no muestra «Lo de más va a» (sale solo con lo de más mayor que 0). Aclaración propuesta: «con ₡0 de más, la meta del orden de este mes». Hallado por la revisión de v761rev (15 oct); comprobado a mano en 4 casos, sin modelo aparte. **Decidido en 8d.**

8f. **Decidido el 17 oct (tarde), tanda v7.64 y v7.65** (Wilmer, 17 oct, 22:16:36Z = 4:16 p. m. CR, hilo de App: «Tanda v7.64: 1A 2A 3B 4A 5A 6A 7A 8B 9C 10B 11B 12A 13A 14A»; página https://claude.ai/artifact/NMSqBKt4GFzNzhS6f5j9vY, fuente en `/mnt/project-files/app/tanda764/index.html`). Sus palabras sobre la 3, la 7 y la 9 van tal cual en cada punto. Lo que cambia texto o se aparta de lo aprobado lleva la marca **(aparte)**.
   - **1 · A (PM2, C13):** la fila de plata extra de Hoy sigue diciendo «Anotar un pago extra» (D10). Sin cambio.
   - **2 · A (PM3, C14):** la cajita dice «Hasta tu día de pago» (D3). Sin cambio.
   - **3 · B (PM4, W10):** con la Hoy nueva (H2), de las tres líneas de la tarjeta de horas vuelve solo la tasa supuesta (el 20 % de la bienvenida), en una línea debajo de las cajitas. No vuelven «a {hourly} la hora» ni la de las compras a cuotas (`hours_cuo`). Wilmer: «En la 3, escogí B, los numeros van a dar bien o no? Por que eso siempre es mi prioridad es la menor cantidad de texto». Las cuentas no cambian con A o B; lo que se pierde es la explicación: con una deuda con intereses, las horas de Hoy no cuentan las compras a cuotas y las de Deudas sí (6l D2), y ya no hay línea que lo diga (ejemplo en el hilo de App, 17 oct).
   - **4 · A (PM5, W11):** con ahorro en ₡0 la cajita dice ₡0; la frase de W11 «b» sale al abrirla («Entradas y salidas»).
   - **5 · A (C16, U3):** la tarjeta de instalar o de copia va debajo de la tarjeta del pago, como en la v7.62.
   - **6 · A (PM7, C20) (texto nuevo):** en «Pagos de este mes», una deuda pagada a medias dice «Faltan {amount}» / «{amount} to go» (el inglés de 13b).
   - **7 · A (PM11, C30) (aparte de la recomendada):** deslizar una fila de la lista de Deudas para «Ya pagué» se queda. Antes de la v7.64 se prueba en el iPhone de Wilmer que no choque con el gesto de atrás. Wilmer: «En 7 quiero probar queda deslizándose y quiero que incluyamos en el tutorial o en el tour para que las personas entiendan cómo funciona eso cuando se paga […] es un acceso rápido […] cuando se desliza y desaparece, pero que una vez que ya termina el tour, ¡pup!, aparece como tiene que ser. […] me gustaría que consultes con [otro asesor; nombre quitado, regla del repo] y me digas o me digan si es mejor un video tal vez o un step by step corto y que ya después quede limpia la aplicación […] busquemos cómo se hace usualmente en la mayoría de aplicaciones que tienen tour y cómo es que se muestran los features.» Cómo se enseña el gesto queda **por decidir**: primero la búsqueda que pidió (dos agentes aparte que después discuten), después una propuesta con fotos.
   - **8 · B (C31, 7c) (aparte de la recomendada):** la tarjeta «Tu aguinaldo» sale de Tu plata en la v7.64 y pasa a la hoja «Lo que te llega al mes» de hoy, con su diseño de hoy; en la v7.66 se rehace con la hoja nueva (H1 «A»).
   - **9 · C, cambiada por Wilmer (P24, C26) (aparte: se aparta de la aj-2 de N, 8 oct, LENGUAJE 29):** Ajustes queda como hoy, con la fila «Más ›». Wilmer: «en la 9 me gustaría que escojamos la que tiene, la que dice más, pero quiero que también saquemos moneda, lo pongamos arriba de más y abajo de más pongamos el contanos para que eso quede todo ahí y listo». Lectura de quien construye (Wilmer puede corregirla): «Moneda ₡ ›» pasa a ser una fila de Ajustes, encima de «Más», igual que Idioma y Tema; el subtítulo de «Más» pierde «Moneda» (`set_more_sub`: «Ejemplos, archivos y recorrido» / «Samples, files and tour», texto que cambia); «Contanos ›» va debajo de «Más» cuando entre, en la v7.74 (U4). Sin la hoja «Archivos» ni el texto nuevo de la aj-2 en Datos de ejemplo.
   - **10 · B (C19, PM6, v7.65) (aparte de la recomendada):** la frase de «Ya pagué» queda como está: «…por encima de los intereses…». Sin texto nuevo. Se sabe que no es exacta con póliza o comisión (en la foto: ₡126,833 dicho contra ₡108,833 real).
   - **11 · B (PM10, C29, v7.65) (aparte de 6l F):** en inglés el campo dice «Extra, toward your debts», como en la página de O. Es una excepción a 6l F («on top», nunca «extra») solo para este rótulo.
   - **12 · A (PM13, v7.65):** la barra de cada tarjeta del carrusel de Deudas sigue en 4 px.
   - **13 · A (PM13 O1a, v7.65):** «faltan {amount} · {mes}» en una línea con «·» cuando cabe; en dos renglones, sin «·», cuando no.
   - **14 · A (PM12, v7.65):** aprobados tal cual los 19 textos de la lista, con «Por día» y «del mes, parejo».

8e. **Decidido el 17 oct, tanda única** (Wilmer, 17 oct, 16:46:52Z = 10:46 a. m. CR, hilo de Diseño: «Tanda única: 1A 2A 3A 4A 5A 6B 7A 8B 9A 10A 11B 12A 13A 14A 15B 16A 17A»; página https://claude.ai/artifact/UqvvEP1BwgJs4xGHrtBvbp, rama Diseño 98b7360; las preguntas 11 a 17 son las de App, en `/mnt/project-files/app/tanda/preguntas.md` N1 a N7; 1 a 10 las lleva Diseño). Lo de la app:
   - **11 · B (p24):** el mes corto de setiembre es «sept.» (antes «sep.»), solo en español; el inglés sigue «Sep»; el nombre largo sigue «septiembre». Medido a 320 px en Chromium con las dos letras: cabe en un renglón con 16,5 px de aire (Inter). Va en la v7.63, en commit propio.
   - **12 · A (R10b, frases del PRO):** hasta el 15, «Pasá…» se calcula con lo que de verdad queda en la primera quincena (q1') y la segunda del plan (q2), y sale solo si q1' alcanza; desde el 16, con el plan. Va con el PRO (v7.70); cambia cuándo sale una frase según montos, así que pasa por Revisión como punto propio. Detalle en `docs/propuestas/2026-10-15-pro-reglas.md`, R10b.
   - **13 · A (R10b, lo que deja de cuadrar):** se deja así; la hoja de la quincena dice desde cuándo cuenta, con la fila «Lo gastado» y «desde el 1» o «desde el 16» (`pf_q_since_1`, `pf_q_since_16`; inglés «since the 1st», «since the 16th»). Sin cuenta nueva. Va con el PRO (v7.70).
   - **14 · A (8c, primera viñeta):** el paso «A cuál le toca primero» del recorrido de Deudas no sale con lo de más en ₡0, como ya pasa con solo compras a cuotas; el recorrido de Deudas queda en un paso. Va en la v7.63, en commit propio.
   - **15 · B (8c, segunda viñeta):** el aire de 20 px debajo de «Tu plan» y del tarrito se queda como está. No cambia nada.
   - **16 · A (8c, tercera viñeta):** `ct_debts1_b` dice «Cuánto pagás al mes, si seguís así.» / «How much you pay each month, if you keep going.». Va en la v7.63, en commit propio.
   - **17 · A (8c, sexta viñeta):** Deshacer y rehacer en un campo de monto no pasan por la regla D3 de `amtEdit` (escribir delante del «0»): deshacer después de «500» → «0» devuelve «500». Sin cambio visible. Va en la v7.63, en commit propio.
   - **10 · A (6m.2, de Diseño):** las cajitas dentro de una tarjeta (las dos de la quincena del PRO, en «Tu mes») van en color papel con borde `--hair`, como en la Q. Va con el PRO.

8d. **Decidido el 15 oct, por la revisión de la matemática de la v7.61** (Wilmer, 15 oct, 08:18:49Z = 2:18 a. m. CR, en el hilo de la revisión de la matemática: «si a todo siempre y cuando para poder mostrar un producto pulido y correcto, revisa las otras no? si da tiempo para la beta. tenemos que entrenar y mostrar números correctos siempre. Solo que no agreguemos texto extra»; leído como sí a las recomendaciones 1 a 4 del informe `/mnt/project-files/revision/v761-revision-2026-10-15.md`, lectura que también hizo la directora). Va en la v7.61, antes de subirla; sin texto nuevo:
   1. **Una deuda quitada con pagos de este mes (regla A).** Lo pagado este mes a una deuda que ya no está en la lista (los mismos que «Cuánto va a cada deuda» muestra como filas de deudas quitadas: pagos regulares de este mes, no los «extra», a una deuda que ya no está, sin los de la bienvenida asignados con «¿A qué deuda fue?», que ya cuenta F2; los de la bienvenida sin asignar sí entran, como en «Cuánto va»; cada deuda redondeada a colones) sale del pago del mes, **solo este mes**, y si se quitaron varias se suman: la parte de cada deuda (F5 A, `monthSplit` sobre la base) se reparte con el pago del mes menos eso, y en el plan de la fecha (F1, F2), «Lo de más va a» (F6) y «Esa plata va a» (17c), el mes 1 tiene ese pago menos eso; del mes 2 en adelante, el pago entero. **Piso** (segunda opinión, comprobada por la revisión): el pago del mes 1 nunca baja de las pólizas más los mínimos de las deudas que quedan (sin pasar del pago del mes), igual que «Cuánto va a cada deuda», que en ese caso muestra los mínimos; lo que falta no pasa al mes siguiente. Con ₡55,000 o ₡100,000 a la quitada en el caso de abajo (mínimos ₡60,000), la fecha también se corría (`pruebas/rev761/segunda_opinion.py`). Así, quitar una deuda pagada este mes da la misma fecha que dejarla en ₡0. El caso de la revisión: Tarjeta ₡200,000 al 36 % (mínimo ₡20,000), Préstamo ₡900,000 al 24 % (cuota ₡40,000), ₡100,000 al mes, bola de nieve, ₡40,000 el 3 oct a un Préstamo Chico que se terminó y se quitó: Tu plan decía octubre de 2027 y, pagando lo que pedía, el 3 nov pasaba a noviembre de 2027 (rompía F4); con la regla A dice noviembre de 2027 desde el principio, como con el Préstamo Chico en ₡0. Prueba: `pruebas/quitada.py` (de la revisión).
   2. **«Me cayó plata extra» sugiere la misma deuda que ¿Y si…? «Pongo un pago extra».** La deuda que viene marcada es la primera del recorrido de 17c a la que le falta algo después de lo que el plan ya le da este mes (la que nombra «Esa plata va a»). Antes sugería la meta del mes (`targetDebt`), aunque el plan de este mes ya la dejara en cero. Si ninguna necesita nada, sigue como antes. Corrección de 8c: «viene de antes» vale solo para la sugerencia; que las dos pantallas nombren deudas distintas es nuevo en la v7.61 (en la v7.60.2 las dos decían Préstamo Chico), por el cambio de 17c. Si la plata pasa el saldo de la sugerida, la hoja sigue sin dejar anotar más que el saldo (v7.30) y ¿Y si…? dice cuánto a cada deuda: se anota en dos veces, como hoy (decisión pendiente de v7.29).
   3. **Lo de más en ₡0:** se aprueba la aclaración de 8c: con ₡0 de más, ¿Y si…? y «Empezás por» nombran la meta del orden de este mes (C2).
   4. **F2 «Dónde se queda el arreglo de antes»:** aprobado (arriba).
   5. **Cuando ningún pago extra puede ir a una deuda, se esconde** (recomendado por la revisión y la segunda opinión; **Wilmer eligió «Esconder»** en la tarjeta del hilo de App, 15 oct, 08:33:46Z = 2:33 a. m. CR). **Corrección de quien construye (15 oct, por la suite, sin texto nuevo):** la tarjeta decía tres casos, y uno no era cierto. Con solo compras a cuotas, un pago extra sí va a una compra (17b, p10 A del 12 oct) y la termina antes: `ysicuotas` lo comprueba («Terminás 1 mes antes» con ₡30,000 a una compra). Por eso ese caso no se esconde. Y la frase de Tu plan solo se cambia cuando no queda ninguna deuda con saldo: con deudas que el plan termina este mes, «Eso de más va a una sola deuda a la vez» sigue siendo cierto este mes, y `v760test` a-01 (8 oct, A) pide esa frase y la de una tarjeta («Eso de más baja tu deuda más rápido.»). Queda así:
      - **¿Y si…? sin «Pongo un pago extra»** cuando no hay ninguna deuda con saldo hoy (compras a cuotas incluidas) a la que le falte algo después de lo que el plan ya le da este mes: todo en ₡0, o el plan termina todo este mes. Abre en «Me entra más» y quedan las otras tres. Así ya no sale «Esa plata va a —» (venía de la v7.60.2) ni «va a Préstamo. Pagás ₡0 menos».
      - **Tu plan, sin deudas con saldo:** «Pagás {budget} al mes: {extra} más que tus pagos.» (`plan_budget_cuo`, la frase que ya existe), sin «Eso de más va a una sola deuda a la vez.».
      - Con solo compras a cuotas y un pago extra chico (menos que una cuota), ¿Y si…? sigue diciendo «Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.»: es cierto (no cobran intereses) y con más plata dice cuántos meses antes.
   - **Sigue abierto: el medio céntimo.** C3 no dice si ₡0.005 sube. La revisión lo lee como «sube» con el sí de Wilmer («si da tiempo para la beta»). La app redondea bien, pero el interés se calcula con números de coma flotante: ₡71,242.385 queda como ₡71,242.38499… y baja. Da ₡0.01 menos en 20 años en un préstamo de ₡53.5 millones y no se ve en pantalla (los montos van en colones enteros). Arreglarlo es calcular en céntimos enteros (segunda opinión): toca todo el motor, `mathcheck.py` y los modelos aparte. Queda para después de los arreglos de 8d; App propone cuándo.

8e. **Decidido el 15 oct, por la ronda 2 de la revisión de la matemática de la v7.61 (sin texto nuevo; 8e.1 B, 8e.2, 8e.3 y 8e.4 con el sí de Wilmer; pasa por la ronda 3 de la revisión antes de la beta con personas).** Informe: `/mnt/project-files/revision/v761-revision-ronda2-2026-10-15.md`. Wilmer eligió «Esperar» en la tarjeta de la subida (15 oct, 14:28:29Z = 8:28 a. m. CR): `beta-prueba` sigue con la v7.60.2 hasta que estos arreglos pasen la revisión.
   1. **H1 · El interés del mes 1 en la fecha quieta.** Hoy el mes 1 del plan desde la base (F2, F5 A) cobra el interés sobre la base con la plata extra y lo pagado de más ya restados, pero el interés de este mes ya quedó anotado sobre el saldo de antes. El plan termina el mes más abajo que la realidad: «Terminás» sale un mes antes y el 1.º del mes siguiente se corre (rompe F4). Ejemplo de la revisión: tarjeta al 30 %, ₡317,000, pago ₡26,000, «Ya pagué» ₡26,000 el 5 y «Me cayó plata extra» ₡70,000 el 8: hoy dice ago. 2027 y el 1.º de noviembre set. 2027.
      - **Primera regla propuesta (A, la de la revisión):** en el mes 1, el interés de cada deuda es el mayor entre el ya anotado este mes en sus pagos normales y el de su base F1. Probada en la app el 15 oct: arregla el ejemplo y los 4 casos de otro agente, pero con deudas quitadas y una deuda pagada de más da la fecha un mes más tarde que el 1.º de noviembre (4 de 150 casos al azar de `quitadas_azar.py` que antes salían bien; en total 5 de 150 fallan F4, igual que antes). Por eso se cambió por B.
      - **Regla (B). Decidido: Wilmer eligió B en el hilo de App (15 oct, 18:39:18Z = 12:39 p. m. CR, «BBBBBBaby», después de preguntar «Cual es mejor? la mate si es algo delicado no?»).** si este mes hay algún pago (normal, «Me cayó plata extra» o a una deuda quitada), el mes 1 del plan **termina donde quedás si pagás lo que falta de «Cuánto va a cada deuda»**, y de ahí sigue el plan igual que siempre (meses 2 en adelante). Deuda por deuda, al final del mes:
        - con su pago del mes completo (o pagada de más): el saldo de hoy (la plata extra y lo pagado de más ya lo bajaron, y su interés ya se anotó);
        - con algo que falta (la fila de «Cuánto va», entera o lo que falta de un pago a medias): el saldo de hoy menos el capital de lo que falta, como lo anotaría la hoja de «Ya pagué»: lo que falta menos la póliza que falta este mes (la del mes menos la ya anotada en sus pagos normales, 8e.4) y menos el interés del mes que todavía no se anotó (el de su base F1, en céntimos, menos el ya anotado). Si lo que falta no cubre ese interés y esa póliza (N2), el saldo sube por lo que no cubre, igual que en el plan de siempre: así anotar cualquier pago no mueve la fecha (F3). (Corrección del 15 oct por la revisión del código: antes el interés se cortaba en lo que falta y, con una deuda N2, anotar cualquier pago adelantaba la fecha un mes.)
        - sin fila (el plan no le da nada este mes): el saldo de hoy más el interés del mes que falta anotar, como en el plan de siempre.
        - una fila que dice «con esto queda en cero»: ₡0 (aunque la fila redondeada a colones deje céntimos).
        - Los intereses del mes 1 son los ya anotados más los que faltan; las pólizas, igual. A quién le llega lo de más este mes («Lo de más va a», F6) sigue saliendo del mes 1 del plan desde la base, como antes; los meses siguientes, y «Ahí los {min} que le pagabas pasan a {next}» del paso 5, salen del mismo plan que «Terminás».
        - **Sin ningún pago este mes, no cambia nada:** el plan es el de siempre. Donde F2 usa el arreglo de antes (D1 «covered» o pagos de la bienvenida asignados), también sigue igual, y «Lo de más va a» también.
        - Así, si pagás lo que pide «Cuánto va» con lo que trae la hoja de «Ya pagué», el 1.º del mes siguiente el plan arranca de esos saldos (F4). Excepciones: N2 (la app no le suma al saldo el interés que el pago no cubre) y céntimos (la hoja redondea el interés al colón).
      - **Medido en la app (15 oct):** `quitadas_azar.py` del revisor (150 casos, semilla 2): F4 falla en 0 de 150 (antes 5); los 13 casos de `pruebas/rev761/ronda2/ronda2test.py` (otro agente, desde el spec) pasan.
      - **Dónde:** «Terminás» (F2), los meses que siguen en «Lo de más va a» (F6) y los meses e intereses de ¿Y si…?; «Cuánto va a cada deuda» no cambia.
   2. **H2 · ¿Y si…? sin ahorro negativo.** «Pagás {interest} menos de intereses» sale hoy de dos planes con los saldos de hoy, y «Esa plata va a» y los meses, de la base (F5 A). Si el orden de las deudas cambia entre los dos, la frase puede decir «₡-2,669 menos». **Regla:** los intereses salen de los mismos planes que los meses (los de «Terminás», con la regla de H1): los de la base sin el pago extra menos los de la base con él. Donde «Terminás» usa el arreglo de antes (F2), los intereses también salen del plan de antes, como hoy.
   3. **H3 · Una sola deuda para «la deuda del mes» cuando hay algo de más.** Cuando lo de las deudas quitadas (8d.1) deja el mes 1 en ₡0 de más, Tu plan nombra la primera que recibe lo de más (F6, el mes 2) y el paso 5, ¿Y si…? y «Me cayó plata extra», la primera del orden del mes 1; si el orden cambia entre esos meses, dicen dos deudas distintas. **Regla:** cuando el pago al mes es mayor que los mínimos y lo de las deudas quitadas deja el mes 1 en ₡0 de más (el pago del mes 1 de 8d.1 queda en los mínimos de la base), las cuatro nombran la de F6 («Lo de más va a»). En los demás casos no cambia nada; con el pago igual a los mínimos sigue 8d.3.

   4. **«Ya pagué» no repite la póliza en el segundo pago del mes (lo halló la revisión del código de 8e; viene de antes, sin texto nuevo). Decidido: Wilmer eligió «Arreglar» en la tarjeta del hilo de App (15 oct, 18:27:56Z = 12:27 p. m. CR).** Sin pagos normales en el mes, el campo arranca con la póliza tal cual (sin redondear). Hoy, en un préstamo con póliza, el campo «Pólizas y cargos incluidos» arranca siempre con la póliza entera, aunque este mes ya se anotó un pago normal con ella. Si la persona paga la cuota en dos partes (por ejemplo, una por quincena) y no toca el campo, la póliza se cobra dos veces y el saldo baja ₡{póliza} menos de lo real. **Regla:** el campo arranca con la póliza que falta este mes: la del préstamo menos la ya anotada en sus pagos normales del mes de la fecha del pago, sin bajar de 0. La persona lo puede cambiar como siempre.
   5. **H4 · «Con esto queda en cero» que no la deja en cero (ronda 3 de la revisión, sección 5; viene de antes, igual en la v7.60.2; sin texto nuevo). **Decidido: Wilmer eligió «Aprobar» en la tarjeta del hilo de App «¿Apruebo las dos reglas para arreglar H4 y H5 en la v7.61?» (16 oct, 00:23:11Z = 6:23 p. m. CR del 15 oct).** Wilmer eligió «Arreglar antes» en la tarjeta del hilo de Revisión (15 oct, 22:55:09Z = 4:55 p. m. CR); esa tarjeta no aprueba la regla. Informe: `/mnt/project-files/revision/v761-revision-ronda3-2026-10-15.md`.
      - **Qué pasa:** un pago normal a una deuda y después «Me cayó plata extra» a la misma deuda. La base del mes (F1) no cuenta la plata extra, así que el reparto del mes cobra el interés sobre una base baja, pero el pago normal ya anotó el interés sobre el saldo de antes. La fila sale corta por la diferencia. Ejemplo de la revisión: préstamo de ₡317,000 al 36 %, cuota ₡10,000, pago al mes ₡50,000; «Ya pagué» ₡25,000 (₡9,510 de interés) y después ₡290,000 de plata extra. Hoy la fila dice ₡2,810 «con esto queda en cero» (interés de la base: ₡810); al pagarla quedan ₡8,700 (₡9,510 − ₡810).
      - **Regla:** en el reparto del mes 1 desde la base (las filas de «Cuánto va a cada deuda», la parte de cada deuda en F5 A, la deuda del mes y a quién le llega lo de más en el mes 1, F6), el interés del mes de cada deuda es **el mayor entre el del saldo con que arranca ese reparto (en céntimos) y el que ya anotaron sus pagos normales de este mes**. El saldo con que arranca es la base F1 en las filas y en la parte de F5 A, y la base con F5 A en «Lo de más va a» (F6), la deuda del mes y «Empezás por» del paso 5. Una deuda que arranca ese reparto en ₡0 no lleva interés (ya quedó pagada). Lo que se cobra con esta regla también cuenta para el piso de 8d.1 (las pólizas y los mínimos de las que quedan). Así el mes 1 del plan de «Lo de más va a» reparte lo mismo que las filas de «Cuánto va» y no deja céntimos de «sobra» por redondeo que nombren una deuda. Vale también para lo que se cobra de esa deuda en el mes (el mínimo, o lo que debe si es menos), que entra cuando el pago no alcanza los mínimos o con el piso de 8d.1 (deudas quitadas). Es la regla A de 8e.1, pero solo para el reparto del mes 1. El final del mes sigue siendo el de 8e.1 B, que ya cobra «el interés de la base menos el ya anotado, sin bajar de 0»: las dos cuentas dan lo mismo.
      - Con el ejemplo: la fila dice ₡11,510 «con esto queda en cero»; al pagarla con lo que trae la hoja (interés ₡0, porque ya se anotó) la deuda queda en ₡0.
      - **Consecuencia vista al construirla (16 oct):** una deuda pagada de más este mes (F5 A) ya no deja en el mes 1 una «sobra» que no existe. Ejemplo (`v761rev`, caso cero-bola): Tarjeta Alta pagada entera con ₡51,500 y pago al mes de ₡50,000; antes «Lo de más va a» decía «Préstamo Chico y Tarjeta Media», y ahora «Préstamo Chico», como las filas de «Cuánto va» (Tarjeta Media solo recibe su mínimo este mes). ¿Y si…? sigue diciendo «Esa plata va a Tarjeta Media», porque Préstamo Chico ya queda en cero con su fila: son preguntas distintas y pueden nombrar deudas distintas.
      - **Cuándo cambia algo:** solo cuando una deuda con pagos normales este mes ya anotó más interés que el de su base (casi siempre, plata extra después del pago normal) y su parte depende del interés, o sea, cuando queda en cero este mes. La cuota o el mínimo de las demás no cambian; la deuda que recibe lo de más recibe menos si la que queda en cero ahora pide más.
   6. **H5 · ¿Y si…? no pide de más en una deuda con un pago a medias (ronda 3, sección 6; viene de antes; sin texto nuevo). **Decidido: Wilmer eligió «Aprobar» en la tarjeta del hilo de App «¿Apruebo las dos reglas para arreglar H4 y H5 en la v7.61?» (16 oct, 00:23:11Z = 6:23 p. m. CR del 15 oct).** Hoy, lo que ¿Y si…? dice que hay que anotar para dejar una deuda en cero es el saldo de hoy más el interés del mes entero (sobre el saldo de hoy) más la póliza entera, menos lo que falta de su fila. No resta el interés ni la póliza que ya anotó un pago a medias. Ejemplo de la revisión: Moto Verde, ₡187,000 al 36.48 %, cuota ₡6,000, este mes se pagaron ₡3,000, todo de interés; con ₡300,000 dice «anotá ₡189,685 a Moto Verde», y la hoja no lo deja anotar porque debe ₡187,000.
      - **Regla:** lo que hay que anotar = el saldo de hoy + el interés que falta + la póliza que falta − lo que falta de su fila (0 si no tiene), hacia arriba a colones y sin bajar de 0. El interés que falta es el que trae «Ya pagué» (el de su base F1, redondeado a colones, menos el ya anotado en sus pagos normales de este mes, sin bajar de 0); la póliza que falta es la de 8e.4. Con su pago del mes completo, el saldo de hoy, como hoy. Así es lo que la deuda queda debiendo al final del mes según 8e.1 B, con el interés redondeado como lo anota la hoja.
      - Con el ejemplo: ₡186,685.
      - Sin pagos normales este mes no cambia nada: la base es el saldo de hoy y la póliza va entera.
   7. **H6 · Una deuda pagada que quedó con céntimos no se nombra (ronda 4 de la revisión, sección 5; lo trajo 8e.5; sin texto nuevo). Decidido: Wilmer eligió «Los dos» en la tarjeta del hilo de Revisión (16 oct, 04:33:21Z = 10:33 p. m. CR del 15 oct): «App arregla H6 y escribe un texto nuevo para H7, que vos aprobás antes».** Informe: `/mnt/project-files/revision/v761-revision-ronda4-2026-10-16.md`.
      - **Qué pasa:** una deuda queda con céntimos después de pagarla este mes (por ejemplo ₡0.20, cuando la persona paga en colones lo que debe con céntimos). En pantalla se ve en ₡0, pero el paso 5 dice «Empezás por» esa deuda, ¿Y si…? dice «Con ₡1, Visa Roja queda pagada» y «Me cayó plata extra» la sugiere; Tu plan nombra otra. Ejemplo de la revisión (`nombres.py` semilla 1, caso 147): Visa Roja ₡0.20 (pagó ₡240,083 el 5), Banco Azul ₡47,530, Moto Verde ₡313,728; pago al mes ₡33,000, avalancha. Casos 147, 266, 777 y 809 de 1,000.
      - **Regla:** una deuda con **menos de ₡1 de saldo hoy y con un pago normal anotado este mes** se nombra como una deuda que ya quedó en ₡0: no es la deuda del mes (la de Tu plan y la de «Empezás por» del paso 5), ni la de «Lo de más va a», ni una parte de ¿Y si…? ni la que sugiere «Me cayó plata extra»; y no cuenta para decidir si queda alguna deuda a la que mandar plata extra (8d.5). En todos esos lugares se pasa a la siguiente, igual que cuando la deuda ya quedó en ₡0 hoy (revisión 2 de la v7.61). **Los números no cambian:** el motor la sigue llevando con sus céntimos, y su fila, su saldo, los meses y los intereses quedan iguales.
      - Con el ejemplo: el paso 5, ¿Y si…? y «Me cayó plata extra» nombran Moto Verde, como Tu plan.
      - Sin un pago normal este mes, una deuda con céntimos se nombra como hoy (por ejemplo, si la persona la anotó con ₡0.50 de saldo).
      - **Visto al construirla (16 oct):** con la regla, Tu plan también deja de nombrar esa deuda en «Lo de más va a» (en `nombres.py` semilla 1, 20 casos más, que el modelo del revisor de la ronda 4 todavía nombra porque no tiene 8e.7). Con solo compras a cuotas y una deuda pagada con céntimos, ¿Y si…? se lee como «solo compras a cuotas» (cierre de v7.60, D1): no dice «Esa plata va a» una compra a cuotas (caso 487).
      - **Esquinas cerradas por la ronda 5 (16 oct, sin texto nuevo; Wilmer eligió «Los dos» en la tarjeta del hilo de Revisión, 17:04Z):** con solo compras a cuotas más una deuda pagada con céntimos, el paso 5 no dice «Empezás por» ni «queda en cero» (como con solo compras a cuotas). Con todo pagado y alguna deuda con céntimos, Armá tu plan dice «Tus deudas ya están en cero» y Hoy no muestra «Me cayó plata extra», igual que con todo en ₡0. El paso 4 (elegir camino) sale solo si quedan dos deudas o más con interés que no estén pagadas con céntimos. `centimos_azar.py` (semilla 2, 146 estados): 52 con fallas antes, 0 después.
   8. **H7 · ¿Y si…? con más intereses (ronda 4, sección 6; viene de antes, igual en la v7.60.2). Decidido: Wilmer eligió «Aprobar» en la tarjeta del hilo de App «¿Apruebo este texto para cuando ¿Y si…? sube los intereses (H7)?» (16 oct, 07:03:44Z = 1:03 a. m. CR), con «pero».** Con bola de nieve, la plata extra en una deuda barata puede subir los intereses del plan (cambia el orden: la cara recibe lo de más más tarde). Hoy ¿Y si…? dice «pagás ₡-3,701 menos de intereses». El número es cierto; la frase no sirve. **Propuesta:** cuando la diferencia de intereses es negativa, la frase dice «más» con el número sin signo, en cada variante de ¿Y si…?: «Terminás 1 mes antes, pero pagás ₡3,701 más de intereses.» y, si el mes no cambia, «Pagás ₡3,701 más de intereses. El mes en que terminás todo no cambia.» En inglés: «You finish 1 month sooner, but you pay ₡3,701 more in interest.» y «You pay ₡3,701 more in interest. The month you finish everything stays the same.» Las variantes con «queda pagada» y «Los otros… van a…» llevan la misma frase al final. Son claves nuevas (una por cada variante de hoy, sin armar frases con pedazos, regla 7). Ejemplo: `nombres.py` semilla 1, caso 598.
   9. **H8 · La plata extra a otra deuda no cambia la deuda del mes (ronda 5 de la revisión, sección 6; viene de la v7.59, igual en la v7.60.2; sin texto nuevo). Decidido: Wilmer eligió «Aprobar» en la tarjeta del hilo de App «¿Apruebo la regla para que la plata extra no cambie la deuda del mes (H8)?» (16 oct, 17:40:02Z = 11:40 a. m. CR).** Wilmer eligió «Los dos» en la tarjeta del hilo de Revisión (16 oct, 17:04Z = 11:04 a. m. CR): «App propone la regla de H8 y cierra las esquinas de H6. Después hago una ronda 6 corta». Esa tarjeta no aprueba la regla. Informe: `/mnt/project-files/revision/v761-revision-ronda5-2026-10-16.md`.
      - **Qué pasa:** la persona paga el mes completo y después anota «Me cayó plata extra» a una deuda que no es la del mes. La base del mes (F1) no cuenta la plata extra, así que esa deuda queda más pequeña en la base. Con bola de nieve (o con tasas iguales en avalancha), pasa a ser la deuda del mes y el reparto le da lo de más otra vez. Hoy vuelve a pedir lo de más, las filas de «Cuánto va a cada deuda» suman más que el pago del mes, y ¿Y si…? puede decir «quedan pagadas todas tus deudas» cuando no es cierto.
      - **Ejemplo de la revisión** (`ysi_azar.py` con sesgo H7, semilla 41, caso 97): bola de nieve, pago al mes ₡152,001. Visa Roja ₡181,000 al 12 % y Banco Azul ₡268,000 al 30 % (cuota ₡27,000). El mes pide ₡125,001 a Visa Roja y ₡27,000 a Banco Azul. La persona paga las dos el 14 y después anota ₡100,000 de plata extra a Banco Azul. Hoy dice «Tu próximo pago ₡120,001 Banco Azul» y las filas suman ₡272,002. Con `extra_cambia.py` (semilla 1) pasa en 537 de 2,962 casos con `8230c36`.
      - **Regla propuesta:** el orden del reparto del mes 1 (cuál es la deuda del mes y a cuál pasa lo de más después) sale de los saldos con que empezó el mes: para cada deuda, su base F1 más el capital de su plata extra de este mes (el capital como en la aclaración F1 de la v7.61). Es lo que ya dice el invariante 1 de §5: «La deuda de «Primero…» es la que el motor ataca con los saldos del inicio del mes».
      - **Lo que no cambia:** el monto de cada fila sale de la base F1, así que una deuda nunca pide más de lo que debe. La plata extra sigue sin contar como pago del mes: no baja la fila de su deuda, salvo cuando la deja debiendo menos que la fila (como hoy). «Terminás» sigue saliendo de la base F1, así que la plata extra deja la fecha igual o antes (F3).
      - **Dónde vale:** en todos los repartos del mes 1 desde la base: las filas, la parte de cada deuda en F5 A, «Lo de más va a» (F6), la deuda del mes, «Empezás por» del paso 5 y el mes 1 del plan de «Terminás». Desde el mes 2, el orden sale de los saldos de ese mes, como hoy. El mes que viene (F4), la base nueva ya trae la plata extra y el orden se decide otra vez.
      - **Con el ejemplo:** Hoy dice que todo lo del mes está pagado, y las filas suman ₡152,001 (₡125,001 a Visa Roja y ₡27,000 a Banco Azul).
      - **Diferencia con la regla que sugirió el revisor:** el revisor proponía además que la plata extra baje lo que falta de su fila. App no lo propone: «Me cayó plata extra» es plata de más del pago del mes. Si bajara la fila, Hoy pediría menos este mes y la fecha de «Terminás», que cuenta el pago del mes entero, no se cumpliría.
      - **Cuándo cambia algo:** cuando la plata extra de este mes cambia el orden de la base: una deuda que no era la primera pasa a serlo con esa plata ya restada (bola de nieve: queda como la más pequeña; avalancha: con tasas iguales, queda con menos saldo). ~~Sin plata extra este mes, el orden es el mismo de hoy.~~ **Corrección al construirla (16 oct):** también cambia con lo pagado de más en «Ya pagué» (F5 A), que cuenta como plata extra: hasta hoy, «Lo de más va a» (F6) ordenaba con lo pagado de más ya restado, y ahora ordena con la base F1, como las filas. Es la misma regla («los saldos con que empezó el mes»); la frase tachada estaba mal. Lo halló el modelo aparte (`v761rev`, casos azar-19, 20, 27 y 30).
      - **Probado antes del sí, en una copia aparte (16 oct):** `extra_cambia.py` de la revisión (semilla 1): 705 de 3,952 casos con la v7.61 sin la regla y 0 con ella. Una prueba de App con pagos normales, a medias, compras a cuotas y pólizas (semilla 7): las filas pasan del pago del mes en 127 de 2,992 casos sin la regla y en 0 con ella; «Terminás» no se atrasa en ninguno. Para ordenar, a la deuda con plata extra este mes se le hace el mismo mes 1 del motor (interés y mínimo) desde su saldo con esa plata sumada; las demás se ordenan como siempre.
      - **Cómo se prueba:** `extra_cambia.py` de la revisión (filas que suman más que el pago del mes después de la plata extra: 0), y el invariante 1 después de cada tipo de pago (normal, a medias, plata extra a la deuda del mes y a otra).
   - **N12 (nota al construir 8e.9, 16 oct, sin arreglo; para la ronda 6):** caso `cero-y` de `v761rev` (revisión 2): bola de nieve, ₡21,000 al mes; Visa Roja pagada entera hoy, Banco Azul pagó de más y le quedan ₡500 (menos que su mínimo de ₡4,000), Moto Verde pagó su mínimo. Con 8e.9, Tu plan, el paso 5 y ¿Y si…? nombran Moto Verde (F6: «la siguiente del mismo plan»), y con ₡1,000 ¿Y si…? manda todo a Moto Verde. El modelo aparte, por 17c y 8e.6, manda primero ₡500 a Banco Azul y ₡500 a Moto Verde (el recorrido en el orden del plan). Antes de 8e.9 la app decía eso porque Tu plan nombraba Banco Azul. Las dos lecturas salen del spec; ningún número de Tu plan cambia. Lo mira la ronda 6 y, si hace falta, decide Wilmer. **Resuelto en la ronda 6 (16 oct, `/mnt/project-files/revision/v762-revision-ronda6-2026-10-16.md` §6):** la app está bien (sigue «la que nombra «Esa plata va a» es la primera de ese recorrido»); sin tarjeta. Se aclara en 17c y el modelo de `v761rev` (`ysi_modelo`) empieza por la nombrada. En la misma ronda: cazatest 4016, sí se suma la plata extra aunque después se corrija el saldo a mano (como F1 con los pagos normales); 5042, el error está en el modelo aparte (`fechaquieta_ref.py`: con el piso de 8d.1, las filas son los mínimos de C4).
   - **N4 (nota de la ronda 3, sin arreglo):** con una deuda N2 (la cuota no cubre interés más póliza), completar un pago a medias puede adelantar la fecha un mes (1 de 299 casos). La frase de 8e.1 «así anotar cualquier pago no mueve la fecha (F3)» no se cumple en N2: N2 es excepción de F3, igual que de F4. La causa es N2 (la app no suma al saldo el interés que el pago no cubre); no se arregla ahora.

8c-bis. **Arreglado en la v7.61 por la revisión (sin decisión nueva):** ¿Y si…? junta los nombres con `list_and` (regla de v7.58), no con `Intl.ListFormat`; en inglés deja de salir la coma antes de «and» («A, B and C»).
8b. **Decidido el 15 oct, tarjetas p23 a p26 del kanban** (Wilmer, 00:19–00:20Z del 15 oct = 6:19–6:20 p. m. CR del 14 oct; Tablero lo relayó en T061; tarjetas en `docs/investigacion/2026-10-14/p23-p26/`). Van en la v7.61, en commits propios, porque tocan el paso 5:
   - **p23 · A:** «N deudas» cuenta toda deuda con saldo, y «Faltan de anotar» como una, como hoy. No cambia nada.
   - **p24 · sin letra, con la nota «sept y septiembre»:** el nombre largo queda «septiembre» (no «setiembre»), como hoy. La abreviatura no está clara: la nota dice «sept» y hoy la app dice «sep.». **No se cambia hasta que Wilmer lo confirme con una foto de «sep. 2027» y «sept. 2027» a 320 px** (va en la tanda única, T061).
   - **p25 · A:** «Lo de más» en un renglón, y los dos montos de esa caja (los mínimos y lo de más) más chicos, iguales, solo cuando no caben: de 17 a 14 px con 7 cifras y hasta 12,5 px con 8. La caja queda igual de alta.
   - **p26 · A:** los dos números de arriba («Al mes» y «Terminás») más chicos, iguales en las dos cajas, solo cuando el monto no entra en su caja sin tocar el margen de adentro (con ₡100,000,000, de 17 a 14,5 px; con 8 cifras, a 16 o 16,5 px).

**Decidido el 14 oct (noche), nombre en la bienvenida (aviso T044 de Tablero; Wilmer en el project, 05:25Z y 05:27Z del 14 oct = 11:25 y 11:27 p. m. CR, con captura de «¿Cómo te gustaría que te llame?»):** «y cambiemos en la bienvenida, y volvamos a:» y «correcto, quiero probar en bienvenida». El nombre **se sigue preguntando en la bienvenida**, con el texto de hoy («¿Cómo te gustaría que te llame?», opcional, con «Saltar»); **no pasa a una tarjeta en Hoy**. Esto reemplaza lo de **F2/D2** (línea «El nombre sale de la bienvenida (D2)»). La app de hoy ya lo hace así: no se quita ni se cambia nada en el código por esto.

**Pedido de Wilmer el 14 oct (mediodía), la dona de «Debés en total» (en el chat de App, 17:15Z = 11:15 a. m. CR; todavía NO es una decisión de diseño, va primero a Diseño):** «quiero que donde está el gráfico de dona, si uno toca uno de los colores de la dona que sea interactivo y si ves ese sector hay doble total entonces le estamos diciendo a las personas dos veces lo que deben». Dos cosas:
1. **La dona se toca.** Hoy la dona de la hoja `shTotal` es un dibujo (`role="img"`); lo tocable son las filas de abajo. Wilmer quiere que tocar un color (sector) haga algo. Qué hace (resaltar ese sector y la fila, abrir la hoja de la deuda `dhist`, o cambiar el número del centro por el de esa deuda) lo propone Diseño en la maqueta; no se construye antes.
2. **El total sale dos veces en la misma hoja** (comprobado en el código, v7.60.2, `app/index.html`, `shTotal`): en el centro de la dona (`ring-tot`, «Debés en total» y el monto) y en la línea de abajo (`ring-total`, `tot_total`: «Total: {monto} · {horas} h de trabajo»). Con una sola deuda no hay dona y queda solo la de abajo. Además la tarjeta de Hoy que abre la hoja ya muestra el total. Para Diseño: si el centro pasa a mostrar la deuda tocada, ¿el total fijo queda en la línea de abajo, o solo en el centro? Ojo: la línea de abajo es la única que dice las **horas de trabajo** de todo; si se quita, esas horas tienen que quedar en otro lado.
Siguiente paso: aviso A035 «para: Diseño y Tablero». No se toca el código hasta que Diseño proponga y Wilmer elija.

**Decidido el 14 oct (mediodía), la dona: A, «Cambia el centro»** (Wilmer en tarjeta de Diseño, 17:19:04Z = 11:19 a. m. CR; aviso D026; propuesta entera en `docs/investigacion/2026-10-14/dona/PROPUESTA.md` de la rama de Diseño, puntos 1 a 7, que este párrafo adopta):
1. **Un solo total.** Sale la fila `tot_total` de la hoja cuando hay dona. El centro dice el monto total, «Debés en total» (`tot_center`) y una línea nueva con las horas de todo (`tot_center_h`). Con una sola deuda no hay dona y la fila `tot_total` se queda.
2. **Tocar un color** resalta ese pedazo (los otros a ~35 % de opacidad) y el centro muestra esa deuda: su monto, `tot_center_pct` y `tot_center_h`; la frase bajo la dona pasa a ser su nombre (con `esc()`) y su fila se ilumina. Tocar el mismo color, el centro o fuera vuelve al total; otro color cambia directo. «Otras N» muestra la suma de esas deudas.
3. Se puede tocar todo el ancho del anillo en ese ángulo (radio 40 a 90), no solo el trazo. Cada pedazo es un botón con nombre, con teclado, y el centro avisa al lector de pantalla (`aria-live="polite"`). Con «reducir movimiento», sin fundido.
4. Los números del centro salen de lo mismo que la fila (`pctTxt`, `debtHours`).
5. **Frases nuevas (ES / EN):** `tot_center_h` «{hours} h de trabajo» / «{hours} h of work»; `tot_center_pct` «{pct} de lo que debés» / «{pct} of what you owe».
6. **Abierto:** letra del centro con montos largos y tres líneas a 320 px (medir); en qué versión entra (la decide Wilmer; no está en el «Orden de construcción»). No comprobado en iPhone.

### U. Para la beta: los cinco puntos de T7 y las horas (decidido por Wilmer, 6 oct)

**Renumeración (Wilmer, 12 oct: «A», orden de `docs/investigacion/2026-10-12/orden-de-versiones.md`):** donde esta sección dice v7.61 (U3, U1 y el interruptor del respaldo) ahora es **v7.62**; v7.62 (U5) es **v7.67**; v7.63 (U6) es **v7.69**; v7.64 (U4) es **v7.74**. La tabla de «Orden de construcción» manda.

**Decidido (Wilmer, 6 oct):** los cinco puntos de T7 se hacen **antes** de la beta («el beta lo quiero lanzar bien construido») y las horas pasan a ser la última pregunta de la bienvenida. Cada punto dice abajo lo que se decidió. Este bloque reemplaza el borrador con opciones (`docs/investigacion/2026-10-06/beta5/spec-borrador.md`) y lo de `docs/investigacion/2026-10-06/horas/opciones.md` que no es la opción B.
**Base:** v7.56, más lo que v7.57 cambie de 6l T. Las claves y funciones de abajo se leyeron en v7.56 (`proto/l-cambiar`). Cada punto se vuelve a leer **contra la versión anterior a la suya** antes de construir, no contra v7.57: U2 se construye en v7.59 y U5 en v7.62, y en medio cambian claves y textos (v7.58 reescribe textos con D3, v7.59 toca `focus_done_b` con W1, v7.60 cambia cómo se leen los montos con M). Ya se sabe de v7.57: T6 A quita `shUntil()` y sus claves `r_*`, y T4d cambia Ajustes.
**Informes:** `docs/investigacion/2026-10-06/beta5/` (p1–p5, cada uno con su escéptico, `critica.md`, `comprobado.md`, `revisor*.md`) y `docs/investigacion/2026-10-06/horas/opciones.md`. El guion que restaura el respaldo de v7.16 (`p13/prueba.py`) sigue en el scratchpad: se copia a `pruebas/` antes de usarlo.
**Personas de la beta:** 5 a 8 (`PLAN-PRUEBAS-BETA.md`), por lo menos 1 con Android.
**Reglas de siempre:** cada texto va en ES y EN, sin frases armadas con pedazos. Lo que escribe la persona pasa por `esc()`. Nada con lookbehind. **Toda medida de diseño (cabe, no se corta, columna, desborde) corre en los dos idiomas** (ESTADO §7b, 5 oct: un error se escapó porque `botonestest` mide solo en español); `margenestest` y `botonestest` hoy no tienen idioma, así que se corren también en inglés o se mide con una prueba propia. Las pruebas las escribe otro agente leyendo este spec y cada caso se ve fallar antes del arreglo (regla 12); la columna «Se rompe si…» es la mutación que se le hace al código para ver el rojo. **No comprobado en iPhone, Safari, Android, el visor de claude.ai ni una rama `beta` real en Netlify**, salvo lo que cada punto diga que sí.

---

#### U1 · La beta en una rama aparte, sin presupuesto y con el respaldo escondido

**Decidido (Wilmer, 6 oct):** la beta sale del prototipo (v7.57 en adelante), sin el presupuesto PRO; el respaldo automático va **escondido** (queda la copia en archivo, con recordatorio); la bóveda se elige por contexto (ya construida en `beta-prueba`, 087c583); y para subir `beta`: «para la beta, tenés mi bendición». Lo del respaldo cambia lo de 6j del 29 set; la nota ya está en 6j.

**Dónde**
- `beta-prueba`: `https://beta-prueba--nacatamal.netlify.app`. Ya está publicada (v7.56 más la bóveda por contexto, y todavía con `presupuesto.html`: ver abajo). Cada versión va primero ahí.
- `beta`: `https://beta--nacatamal.netlify.app`. Todavía no existe. Una versión pasa de `beta-prueba` a `beta` cuando Wilmer dice que sí (regla 12).
- Producción sigue siendo `main` (v7.16). Ningún agente la toca (candado `no-main.sh`).
- Antes de dar la URL a nadie, `beta` es solo de Wilmer. Se abre a personas solo después de su sí a lo que v7.57 trae para mirar en el iPhone: 6l S (6, 7, 10 y la tira de 4) y 6l T (el candado T4c y la pantalla completa T4d).
- La URL de `beta` no cambia durante la beta. Cada dirección guarda sus propios datos.
- Una versión llega a `beta` solo si pasó la suite leída valor por valor, `revisor-iphone` (si algo se ve distinto) y `revisor-entrega`, y si el respaldo de v7.16 se restauró en esa versión (prueba 5).
- **Sin `app/presupuesto.html`:** no está aprobado (6k, 6l R). Hoy `beta-prueba` sí lo publica (087c583; medido el 6 oct: `curl https://beta-prueba--nacatamal.netlify.app/presupuesto.html` da 200). Se quita **de `beta-prueba`**, en un commit propio de v7.57 antes de subirla. `beta` nace de esa misma versión, así que lo probado es lo publicado y no hay un paso aparte en `beta` que se pueda olvidar. **Lo mismo vale para el `noindex`** (prueba 6): va en el `netlify.toml` de `beta-prueba`, en otro commit propio de v7.57, y `beta` lo trae de ahí. Hoy `beta-prueba` no lo tiene: medido el 6 oct, su portada no devuelve `x-robots-tag` y su `netlify.toml` solo trae `[build]`. El archivo y su historia siguen en el prototipo. **Cuatro pruebas abren `app/presupuesto.html`, no dos** (`grep -rln presupuesto.html pruebas`, 6 oct): `presupuestocheck.py` y `presupuestotest.py` enteras, y dos casos dentro de `v751test.py`: `v751/v750-1.py` (caso 7, `SOLO=presupuesto`, l. 119) y `v751/v750-3.py` (caso `presupuesto`, l. 112). En `beta-prueba` y `beta` las dos primeras no se corren, porque el archivo no está. Las otras dos **sí se corren**, porque `v751test.py` corre cada prueba entera y no pasa `SOLO`: sin el archivo cada una cae en su caso del presupuesto con `net::ERR_FILE_NOT_FOUND` (reproducido el 6 oct en una copia fuera del repo, con `SOLO=presupuesto` en cada una). **Qué se hace:** en el mismo commit que quita el archivo, esos dos casos se saltan solo si `app/presupuesto.html` no existe y lo dicen en lo que imprimen («omitido: no está app/presupuesto.html»); no se relaja ningún `assert`, y con el archivo (el prototipo) corren igual que hoy. **Mecanismo de este spec, no decidido por Wilmer.**
- Netlify: las vistas previas no se usan (regla de ESTADO: Deploy Previews apagado; se confirma en el panel).

**Bóveda por contexto** (`netlify/functions/sync.mjs`, `nombreBoveda(context, url)`; sin cambio visible, sin variable de Netlify, sin paso de Wilmer)
- Contexto `production` → `boveda`.
- Si no, host que empieza con `beta--` → `boveda-beta`.
- Todo lo demás → `boveda-prueba`: `beta-prueba`, vistas previas, `netlify dev`, contexto vacío, desconocido o ausente, URL rota.
- Cada respuesta lleva `x-hc-boveda` con el nombre elegido (no revela datos), para comprobarlo con un GET.
- Si la beta cambia de nombre de enlace, cae en `boveda-prueba`. Nada se mezcla con producción.
- `servidor/boveda.mjs` no cambia.

**El respaldo en la beta**
- Un interruptor `SW_RESPALDO=false` esconde la fila «Tu respaldo ›» de Ajustes, «Ya uso Homecoming en otro teléfono» (`ob_join`) en la bienvenida y `sy_install` (vive en `syncBlock()`). Los reemplaza U3.
- **Y apaga el motor: esconder no alcanza.** En v7.56, al arrancar corre `if(SY)syncNow()` (también al volver a la app y al volver el internet) y `save()` llama `syncSoon()`; con la fila escondida pero `SY` leído, un teléfono que ya tenía el respaldo activo seguiría subiendo en silencio, sin que la persona pueda ver la clave ni apagarlo (el botón de apagar, `sync-stop`, vive en `syncBlock()`, que se esconde). Con `SW_RESPALDO=false`, `SY` se toma como ausente al arrancar, así `syncNow()` y `syncSoon()` salen sin hacer nada y **no sale ningún pedido a `/api/sync`**.
- **Un `SY` ya guardado** (un teléfono de prueba de Wilmer que activó el respaldo en `beta-prueba` con v7.56, donde la fila todavía se veía. **En `beta` el respaldo no se enciende hasta v7.61**, la versión que trae el interruptor: v7.57 a v7.60 todavía muestran la fila «Tu respaldo ›», y quien lo encendiera ahí tendría un `SY` guardado, el mismo caso. Es una regla de trabajo, no un candado: hasta la beta, `beta` es solo de Wilmer, y él no enciende el respaldo allí): no se lee y **el uso normal no lo borra**: las llamadas a `syncSave()` de `syncNow()` salen antes (con `SY` nulo no hace nada), y las de `syncConfirm`, `syncJoin`, `sync-stop` y `sync-del` solo se alcanzan desde las pantallas escondidas. **Una ruta sí llama a `syncSave()` con la bandera en false, y está bien: «Borrar todo»** (`case 'reset'`, `index.html:2762`): pone `SY=null` y llama a `syncSave()`, que con `SY` nulo hace `removeItem(SYNC_KEY)` (l. 2577), o sea **borra la clave guardada**. Es lo correcto: quien borra todo empieza de cero, y si la clave sobreviviera, el día que el respaldo vuelva ese teléfono se reconectaría a su bóveda vieja y subiría el estado vacío. **No se le pone un guard a `syncSave()` con la bandera**: «Borrar todo» dejaría de borrar la clave (prueba 4b). Ese teléfono deja de respaldarse hasta que el respaldo vuelva; lo que le queda es la copia en archivo. **Mecanismo escrito por este spec, no decidido por Wilmer** (él decidió «escondido»): se vetaría si prefiere que quien ya lo tenía siga respaldado. Cómo retoma la clave guardada cuando el respaldo vuelva: no comprobado.
- Quedan «Descargar respaldo» y «Restaurar» (archivo). No hay texto nuevo.
- **Ajustes en la beta termina con «Más ›» y, debajo, «Contanos ›» (U4), sin «Tu respaldo ›».** 6l A F5 («al final dos filas-puerta: «Tu respaldo ›» y «Más ›») se lee sin esa fila mientras `SW_RESPALDO=false`. La guía tampoco la nombra (G16, U4).
- **Al pegar 6l U al spec**, la frase de 6j «en la beta no se cobra: queda abierto para todos» (primer párrafo de 6j, hoy l. 636) se reescribe: el respaldo **no** queda abierto en la beta. La nota del final de 6j ya la contradice.
- `boveda-beta` no se usa durante la beta: desde v7.61 el interruptor impide que un teléfono suba, y antes de v7.61 el respaldo no se enciende en `beta` (regla de trabajo, no un candado; ver «Un `SY` ya guardado»). Queda lista para cuando el respaldo vuelva. Lo que se prueba es el lado del teléfono (prueba 4b: no sale ningún pedido); que la bóveda esté vacía no se puede mirar desde acá.
- Sigue pendiente, y no es de la beta: datos de ejemplo y restaurar con el respaldo encendido, los paquetes 3–4 de la síntesis de 6j y la consulta al abogado (Ley 8968).

**Pruebas que necesitan el respaldo encendido** (se arreglan en el mismo commit que pone el interruptor, v7.61)
- **Cómo se enciende.** El interruptor vale `false` en lo que se publica y no se edita a mano para probar. Las pruebas que necesitan el respaldo lo encienden con `window.HC_RESPALDO=true` en `add_init_script`, antes de cargar la página, igual que hoy ponen `window.HC_API='…'` para apuntar a `servidor/local.mjs` (`synctest.py:23`, `iniciotest.py:1036`). En la app, `const SW_RESPALDO=window.HC_RESPALDO===true;`. Así se prueba el mismo archivo que se publica. Las pruebas 4 y la primera parte de la 4b corren **sin** esa línea: es el valor que va a `beta`. **Mecanismo de este spec, no decidido por Wilmer; el interruptor no existe todavía: no comprobado.** Cuando el respaldo vuelva, el valor por defecto cambia y la línea de las pruebas sobra.
- **Cuáles son.** La búsqueda, desde la raíz del repo (a 6 oct, sobre v7.56: 20 archivos; se repite antes de construir):

  ```
  grep -rlE "sync-sheet|sync-join|sync-on|ob_join|Tu respaldo|syncBlock|sy_install|shSync|servidor/local" --include=*.py pruebas
  ```

  Son 19 pruebas y el corredor `v751test.py`, que solo nombra `servidor/local.mjs` en un comentario y no necesita cambio. **13 de las 19 levantan `servidor/local.mjs`:** `synctest`, `syncfix`, `seguridadtest`, `qtest`, `iniciotest`, `lista6l/l30` y siete de `v751/` (`r4-01`, `r4-02`, `r4-03`, `v750-2`, `v750-6`, `v750-7`, `v750-8`). Las otras 6 (`botonestest`, `campostest`, `margenestest`, `v751/en-01-t4`, `v751/r10-04`, `v751/r7-03`) no hablan con el servidor, pero abren la hoja del respaldo o `ob_join` para medirlos. Una búsqueda más ancha (`api/sync`, `SYNC_KEY`, `HC_API`, `sy_`, `syncNow`, «Your backup», `bóveda`) no trae ninguna más: `tourtest.py` sale solo por un `scrollY`.
- **Leído contra v7.61 (16 oct, base de la v7.62: `proto/v761` @ 46ef836 más los stickers, rama `proto/v762`):** la búsqueda de arriba da **23 archivos**, no 20: entran `tuitest.py` y sus casos `tui/u01.py` (las diez filas de Ajustes, con `set_sync_door`) y `tui/u05.py` («Atrás» en «Más» y en «Tu respaldo»), que nacieron con 6l T. Esas tres también encienden el respaldo con la línea, o cambian su lista de filas si la prueba es de lo que se ve en la beta (sin «Tu respaldo ›»). Siguen igual que en v7.56: `syncNow`, `syncSoon`, `syncSave`, `syncBlock`, `sy_install`, `ob_join`, `case 'reset'`, `if(SY)syncNow()`, `okFile`, `SH_KEYS`, `name_later`, `sheet_ok`, `nameCard`, `planDone`. No existen todavía `SW_RESPALDO`, `bkAt`, `S.nudge`, `beforeinstallprompt` ni claves `inst_`. `nudge` ya aparece en el código, pero solo como clase y acción del recorrido (`tour-nudge`, `tourNudge`): no choca con `S.nudge`. Wilmer marcó X2 y X4 «done todo bien» (14 oct, T061) sin captura ni nombres de botones: `inst_s1`–`inst_s3` siguen provisionales.
- **Las pruebas nuevas de este spec que también la necesitan:** U3 n.º 8 (paquete de otro teléfono, en `synctest`), U5 n.º 9, 9b y 10 (dos teléfonos y «lo borrado gana», en `synctest` y `syncfix`) y el control de U1 n.º 4b.
- **Qué hacer.** Cada una agrega esa línea a su `add_init_script`, en el mismo commit que el interruptor. Cuáles caen sin la línea no se midió (el interruptor no existe): las que llegan a la hoja por la fila o por `ob_join` no la encuentran; las que llaman `shSync()` directo pueden seguir en verde, y entonces no prueban lo que dicen. Si alguna de las 19 sigue en verde sin la línea, hay que mirar por qué; si **todas** siguen en verde sin la línea, el interruptor no entró.

**Créditos de Netlify** (Wilmer delegó, 6 oct: «administra esto vos»)
- Hasta el 11 de octubre: a lo sumo una subida a `beta-prueba` por versión lista y una a `beta`; nunca `main`. Si los créditos bajan de 40, no se sube nada hasta la recarga.
- Si se acaban, Netlify pausa **todo** el sitio, también `nacatamal.netlify.app`. Se mira **Usage** antes de abrir la beta y antes de pasar algo a `main`.
- Medido el 6 oct: 192.5 créditos gastados. El desglose de `docs/ESTADO.md` es 150 de 10 «Production deploys» × 15, 22.3 de ancho de banda y 15.2 de IA, que suman 187.5: **los 5 restantes no tienen origen anotado.** Subir `beta-prueba` no los movió (quedaban 107.5). Supuestos: que el tope sea 300 y que se recarguen el 11.

**Pruebas que tienen que poder fallar**

| # | Qué comprueba | Se rompe si… |
|---|---|---|
| 1 | `pruebas/bovedatest.mjs` (ya existe en `beta-prueba`): 15 casos de `nombreBoveda` y el encabezado, con `getStore` falso. `production` da `boveda`; `branch-deploy` con host `beta--` da `boveda-beta`; `beta-prueba`, `deploy-preview`, `dev`, vacío, desconocido, sin `context` y URL rota dan `boveda-prueba`; `xbeta--` no cuenta como beta; `production` con host `beta--` da `boveda` | la función no existe o devuelve siempre `boveda`, como la de v7.56 (con ella fallaban 24 comprobaciones), o mira el host antes que el contexto |
| 2 | GET `curl -sI` a `beta--…/api/sync/x` dice `x-hc-boveda: boveda-beta`; a `beta-prueba--…`, `boveda-prueba` (este último medido el 6 oct). Con otra cosa o sin el encabezado, el respaldo no se usa en ese enlace | el encabezado falta o dice otro nombre |
| 3 | `presupuesto.html` da 404 en `beta-prueba--…` (hoy da 200) y en `beta--…`, y el commit que se sube no lo lista (`git ls-tree -r <commit> app/`). Los dos enlaces, porque `beta` sale de `beta-prueba` | el archivo queda en la rama (da 200), o se quita solo de `beta` y `beta-prueba` sigue publicándolo |
| 4 | Con `SW_RESPALDO=false` no aparecen «Tu respaldo ›», `ob_join` ni `sy_install`, a 320/360/390 px, de día y de noche, en ES y EN | el interruptor esconde la fila pero deja `ob_join`, o `sy_install` sigue visible |
| 4b | **El respaldo apagado no sube nada.** Con `SW_RESPALDO=false` y un `SY` válido ya guardado en `localStorage` (como un teléfono de `beta-prueba` con v7.56): cargar, anotar un pago, mandar `visibilitychange` y `online`, esperar 5 s. **Cero pedidos** a una URL con `/api/sync`, y la clave guardada queda igual que antes. **Segunda parte, «Borrar todo»:** con la misma clave guardada, Ajustes → «Borrar todo» y confirmar; después, `localStorage` **ya no tiene** la clave guardada del respaldo (`SYNC_KEY`) y sigue sin salir ningún pedido a `/api/sync` (esta parte pasa con v7.56, que no tiene guard: es un **control**, y solo se ve fallar con la mutación de la última columna). En la misma corrida, el control: con el respaldo encendido (`window.HC_RESPALDO=true`, ver «Pruebas que necesitan el respaldo encendido») y el mismo `SY`, el pedido de la primera parte sí sale (si no sale, la prueba no puede fallar). Falla con v7.56 más solo el interruptor de la fila | `syncNow()` o `syncSoon()` siguen leyendo `SY` con la bandera en false: la fila se esconde y el motor sigue subiendo; o se le pone un guard a `syncSave()` con la bandera y «Borrar todo» deja la clave vieja (el día que vuelva el respaldo, ese teléfono se reconectaría a su bóveda y subiría el estado vacío) |
| 5 | Respaldo de v7.16 en la versión que va a `beta`: dos archivos de `main` (datos de ejemplo y bienvenida) entran con «Restaurar», 0 campos distintos, mismos totales, horas y plan, y recargar da lo mismo. Hecho el 6 oct en Chromium con v7.56. Se repite con cada versión que va a `beta` | un archivo no entra, o un total, las horas o el plan difieren del archivo |
| 6 | `beta--…` **y `beta-prueba--…`** responden con `x-robots-tag: noindex`. El `netlify.toml` de `beta-prueba` lo lleva (commit propio de v7.57: `[[headers]]`, `for = "/*"` y, **debajo, `[headers.values]` con `X-Robots-Tag = "noindex"`**. Sin `[headers.values]` la regla se descarta **sin error**: se comprobó leyendo el código de `@netlify/headers-parser` 10.1.1 (`lib/normalize.js`: si falta `values`, el encabezado se tira); contra Netlify real: no comprobado) y `beta` lo trae de ahí, sin paso aparte. Hoy `beta-prueba--…` **no** lo devuelve (medido el 6 oct); esa es la falla que se ve antes de agregarlo. Ese cambio **no puede llegar a `main`** (ver «Antes de pasar cualquier cosa a `main`») | cualquiera de las dos páginas sale sin `noindex` (también si al `netlify.toml` le falta `[headers.values]`: la regla se descarta sin error), o el `noindex` está solo en el `netlify.toml` de `beta` (sería un paso aparte que `beta-prueba` no probó) |
| 7 | **En el iPhone de Wilmer, con `beta-prueba`** (nunca en `nacatamal.netlify.app`, que puede tener sus datos): instalar; abrir sin internet; que suba de versión sola; atrás con el gesto; medir la primera apertura en 4G; y lo de v7.57 (6, 7, 10, la tira de 4, T4c, T4d) | solo la hace una persona; no se simula |

**No comprobado**
- Que en la nube producción mande el contexto `production`. `main` (v7.16) no tiene la función: el GET del 6 oct dio 404 con la página de Netlify, sin el encabezado. Si no llegara, producción abriría `boveda-prueba`: nadie vería su respaldo y nada se mezclaría.
- `beta--…` no existe todavía: su GET y su `noindex` no se hicieron.
- Que `boveda-beta` esté vacía durante la beta (no se puede mirar desde acá): la 4b prueba solo que ningún teléfono sube, y solo desde v7.61 (el interruptor). Entre v7.57 y v7.60 lo único que lo impide es la regla de trabajo de «El respaldo en la beta».
- Qué hace un teléfono con un `SY` guardado cuando el respaldo vuelva (ver «El respaldo en la beta»).
- Que un deploy de rama gaste créditos. Los menús y las páginas de Netlify no abrieron desde acá.

---

#### U2 · «Ya pagué» con el interés del mes (cierra el punto «Ya pagué con intereses en 0» de 6e5 D)

**Decidido (Wilmer, 6 oct): opción A.** «Intereses incluidos» (`pInt`, `f_interest`) arranca con el interés calculado, no con 0. Una línea manda al estado de cuenta (tarjeta) o al comprobante (préstamo). El texto `pay_int_over` quedó corregido: «Este pago no alcanza para los intereses del mes (unos {interest}). Si no pagás más este mes, la deuda sube.» La hoja no cambia de forma. **U2 solo toca la hoja «Ya pagué».** No cambia el aviso de Deudas (`plan_under`, v7.9: «…son más que tu pago: así la deuda crece»): el otro punto de 6e5 D, «Pago exactamente igual a intereses», que es de ese aviso, sigue abierto.

**Regla de cálculo**
1. **Interés del mes** = saldo al inicio del mes × tasa ÷ 1200, redondeado a la unidad que la app muestra y guarda en el campo: **colones (₡), al colón entero (`Math.round`); toda otra moneda de la lista de Ajustes (`$`, `€`, `£`, `MX$`; `index.html:2560`), al céntimo (`cents()`)**. Es la cuenta que hace `simulate` en su mes 1, pero `simulate` redondea siempre al céntimo: en colones difieren hasta ₡0,5 por deuda y por mes; en las demás monedas coinciden. Ejemplo: ₡1,234,560 al 18,5 % da ₡19,033 (antes de redondear, 19,032.8); US$1,234.56 al 18,5 % da US$19.03, y con `€`, `£` o `MX$` el mismo número.
   **Saldo al inicio del mes.** El mes es el de la **fecha del pago tal como la guarda `payConfirm`**, o sea `okDate($('pDate').value)` (`index.html:2048` en v7.56), **no** el valor crudo del campo. El campo tiene `max` hoy, pero eso no alcanza: `okDate` existe justo porque el campo de fecha de iPhone se puede borrar (lo dice el comentario de `index.html:2045`) y porque una fecha futura se puede tipear, y en los dos casos devuelve **hoy**. **Con la fecha vacía o futura, el mes es el de hoy** y el saldo de inicio es el de `monthStart()`. Armarlo con el valor crudo falla en los dos casos: con la fecha vacía, `p.date >= ym + '-01'` queda `>= '-01'` y suma **todos** los pagos de la deuda (saldo de más), y el `startsWith('')` de la regla 2 resta **todo** el interés ya anotado (el campo queda en 0 con `pay_int_done` sin motivo); con una fecha futura de otro mes, no suma los pagos de este mes y el saldo de inicio sale de menos. Saldo = saldo de la deuda hoy + el capital (`principalOf`) de todos sus pagos regulares (no «extra») con fecha **desde el día 1 de ese mes hasta hoy**. Para el mes de hoy es lo mismo que `monthStart()`; para un mes pasado `monthStart()` no sirve (solo mira el mes de hoy), y se necesita la versión que recibe el mes.
   **Ojo, no es `monthRegular(d, mes)`.** `monthRegular(d, ym)` (`index.html:1492` en v7.56) ya recibe el mes, pero devuelve **solo los pagos de ese mes**. Para un mes pasado, los pagos de los meses que vinieron después también bajaron el saldo de hoy y hay que devolverlos: se suman los pagos regulares de esa deuda con `p.date >= ym + '-01'` (texto ISO), sin tope por arriba. Quien usara `monthRegular(d, mes)` dejaría afuera los de después y el saldo de inicio saldría de menos.
   Ejemplo 1 (hoy 3 oct, saldo de hoy ₡620,000, un pago regular del 20 de setiembre de ₡100,000, todo capital): un pago con fecha de setiembre usa ₡720,000 (620,000 + 100,000), o sea ₡21,600 de interés al 36 %; uno de octubre usa ₡620,000, o sea ₡18,600.
   Ejemplo 2 (lo que separa las dos cuentas; mismo día, mismo saldo y tasa, **dos** pagos regulares todo capital: el del 20 de setiembre de ₡100,000 y el del 2 de octubre de ₡20,000): un pago con fecha 25 de setiembre usa ₡740,000 (620,000 + 100,000 + 20,000), o sea **₡22,200**; con `monthRegular(d, '2026-09')` usaría ₡720,000 y daría ₡21,600, que es el error. Uno de octubre usa ₡640,000 (620,000 + 20,000), o sea ₡19,200.
2. **Pendiente de interés** = interés del mes (regla 1) menos la suma de `interest` de los pagos regulares de **esa deuda y ese mes** (el de la fecha elegida, pasada por `okDate`: regla 1), sin bajar de 0. Con dos pagos por quincena, el interés queda repartido: ni se cuenta dos veces ni se pierde.
   **Son dos pendientes distintos, con dos fórmulas** (no se mezclan): (a) el **pendiente de interés** de arriba, que llena el campo; (b) **lo que falta del pago del mes** (6l S, «Pago a medias» y D1) = lo que el plan le da a esa deuda este mes menos la suma de `total` de sus pagos regulares del mes, sin bajar de 0. En v7.56, `monthPayments()` (`index.html:1499-1507`) usa `p.total` (`paidR`) solo para quitar lo pagado del presupuesto que reparte entre las otras deudas; a una deuda con **cualquier** pago regular del mes la cierra con `amount:paidR[i]` (lo que se pagó) y **no calcula lo que le falta**. Calcular (b) lo trae «Pago a medias» de 6l S (P6) y D1, con esa misma resta de `total`; P6 está marcado «(espera)» en 6l S y D1 «por confirmar» en 6l O, y el Orden los pone en v7.59. **(b) no es trabajo de U2:** U2 no lo cambia ni lo construye, y lo que dependa de (b) (el párrafo «Con 6l S» y la prueba 14) depende de que P6 y D1 entren.
3. **Disponible** = total − póliza. Lo que trae el campo y la línea que sale:

   | Caso | Campo | Capital | Línea |
   |---|---|---|---|
   | disponible ≤ 0 (total vacío, 0 o menor que la póliza; **esta fila se mira primero**) | 0 | 0 | `pay_hint`, con `pay_bad` cuando el total no cubre la póliza (como hoy) |
   | pendiente = 0, con interés del mes mayor que 0 | 0 | todo el disponible | `pay_int_done` |
   | disponible > pendiente > 0 | pendiente | disponible − pendiente | `pay_int_est_*` |
   | disponible = pendiente > 0 | pendiente | 0 | `pay_int_eq` |
   | disponible < pendiente | disponible | 0 | `pay_int_over` |

   - **Disponible ≤ 0:** no hay nada que repartir. Sin esa fila, leída tal cual, la tabla da un campo negativo (que `num()` lee como positivo: pierde el signo) o capital negativo, y `pay_int_over` sobre una hoja que la persona acaba de vaciar. El campo se queda en 0 y la hoja queda como hoy; no cambia `pay_bad`. **Hueco que cierra este spec** (prueba 22); se veta si no gusta.
   - En `pay_int_over`, `{interest}` es el interés del mes (regla 1). El saldo no sube (igual que hoy). **Aquí la app y el motor se separan a propósito:** el motor sí haría crecer la deuda, y el banco también. El texto lo dice.
   - **La tabla compara con el pendiente (regla 2), no con el interés del mes.** Con un solo pago en el mes son lo mismo; con dos pagos (quincena) no. Por eso los dos textos de comparación se leen así:
     - `pay_int_eq` habla de **los intereses que faltan** este mes. Si dijera «los intereses del mes», un segundo pago de ₡3,600 (de ₡18,600, con ₡15,000 ya anotados) mostraría «Este pago es igual a los intereses del mes», que es falso. Este texto no lo decidió Wilmer; lo escribe este spec.
     - `pay_int_over` dice «los intereses del mes» (texto decidido por Wilmer, no se cambia). **Sigue siendo verdadero** también con pagos anteriores: disponible < pendiente ≤ interés del mes, así que el mes no queda cubierto, y «Si no pagás más este mes» cuenta lo ya pagado.
     - **Desajuste que se acepta:** en esos casos `{interest}` muestra el interés del mes entero (₡18,600) mientras el campo muestra lo que falta (por ejemplo ₡2,000 o ₡3,600). Se mira en la beta. Si Wilmer prefiere que `pay_int_over` también hable de lo que falta, es un cambio de texto suyo.
   - En `pay_int_done`, `{date}` es la fecha del último pago regular de esa deuda en ese mes, dada con `t('date_dm',{day,month})` (ya existe). **La app dice «28 de septiembre», no «28 de setiembre»:** `month_names` trae «septiembre» (`index.html:856`), y «setiembre o septiembre» sigue sin decidirse (ESTADO). En inglés, «September 28». Las pruebas arman la fecha esperada con `t('date_dm')`, no con una palabra escrita a mano. En este bloque «setiembre» solo aparece en las fechas de los escenarios, no en lo que la app muestra.
4. **Si la persona escribió en el campo**, la app no lo vuelve a tocar (`edited()`). Cuando la app lo cambia (por el tope, la fecha o el monto), actualiza también `defaultValue`, para que `edited()` no crea que lo escribió la persona.
5. **Cambiar la fecha** a otro mes recalcula el campo si no fue editado, con el saldo de inicio **de ese mes** (regla 1) y los intereses ya anotados **en ese mes** (regla 2). «Ese mes» sale de `okDate` (regla 1): si la persona borra la fecha o tipea una futura, el campo se recalcula con el mes de hoy. Hoy `pDate` no tiene escucha: es trabajo nuevo.
6. **Por tipo:** tarjeta, un campo (`pay_int_est_card`). Préstamo, interés calculado más la póliza guardada `d.ins` (`pay_int_est_loan`). Compra a cuotas: sin campo, sin cambios.
7. **Tasa que no se sabe:**
   - «No la sé» (`aprUnknown`) usa **la tasa que la deuda guardó al crearse (`d.apr`)**, que es la misma que usa el motor: al crearla se guarda `capRate()` de ese día (`unk?capRate():num('wApr')`, `index.html:2154`), o sea 36,48 % en colones y 30,11 % en dólares (`RATE_CAP`). Sale con `pay_int_est_guess`. **«Ya pagué» no llama `capRate()` en vivo:** si lo hiciera, al cambiar de moneda o al actualizar el tope en enero de 2027 el interés del campo dejaría de coincidir con el del motor (prueba 19), con la prueba 4 y con el «{apr}% (el máximo legal)» que muestra la hoja de la deuda (`dv_apr_guess`, también de `d.apr`).
   - La deuda de la bienvenida usa su 20 % supuesto (`pay_int_est_assumed`). Ahí nadie le preguntó la tasa: no se puede decir «porque no sabés tu tasa».
   - **Dos cosas se llaman `aprAssumed`, y no son lo mismo.** El **campo** `d.aprAssumed` (`true` solo en la deuda de la bienvenida, `index.html:1547`) y la **función** `aprAssumed(d)` (l. 2112), que además es verdadera para `d.aprUnknown` (devuelve `!!d.aprUnknown || …`). **El orden es: primero `d.aprUnknown` → `pay_int_est_guess`; después, ya descartado «No la sé», el campo `d.aprAssumed` → `pay_int_est_assumed`.** La función se puede usar en el segundo paso (cubre además los datos viejos sin el campo: `isOnbDebt(d)&&d.apr===20`), pero **nunca antes** de revisar `aprUnknown`: con la función primero, «No la sé» saldría con `pay_int_est_assumed` («una tasa que supusimos») en vez de `pay_int_est_guess` («porque no sabés tu tasa»), con la misma tasa guardada (la prueba 4 lo ve).
   - Se agrega `RATE_CAP_HASTA='2026-12-31'` junto a `RATE_CAP`. **Actualizar en enero de 2027.**
   - Tasa 0 %: el interés es 0, el campo arranca en 0 y la hoja queda como hoy (`pay_hint`).
8. **Una sola línea:** cuando hay interés calculado, `pay_int_est_*` reemplaza a `pay_hint`. No se suman.
9. «Me cayó plata extra» no cambia: interés 0. **Los pagos viejos no se recalculan:** saldos, horas y stickers ya ganados quedan igual. **Deshacer** sigue devolviendo `principalOf(pago)`, exacto.
10. **Dos teléfonos con la misma deuda en el mismo mes**, antes de que llegue el pago del otro: el interés se cuenta dos veces. Se acepta en la beta (el respaldo va escondido, U1). Límite conocido.
11. **Con 6l S (v7.59), si P6 y D1 entran** (lo que falta del pago del mes es de 6l S, no de U2: regla 2, (b)):
    - **Pago a medias:** con dos pagos a medias el mismo mes, el segundo trae solo el interés que falta (regla 2, (a)). **Lo que falta del pago del mes** se calcula con la regla 2, (b): con el `total` de los pagos, no con el capital ni con el interés. Ejemplo: plan de la tarjeta ₡140,000 (₡18,600 de interés más ₡121,400 de capital), pagados ₡140,000 de una vez: faltan ₡0 (si se restara solo el capital, quedarían ₡18,600 pendientes, que es el error).
    - **D1** (pago a la deuda de la bienvenida antes de armar el plan): el campo trae el interés al 20 % y sale `pay_int_est_assumed`; «cuánto falta del pago del mes» se calcula con el total pagado, como dice D1 («después de restar lo pagado»), igual que arriba.

**Lo que hay que decir con honestidad:** el cálculo no calza exacto con el estado de cuenta.
- BAC cuenta por días entre el corte y el pago. Con el folleto de BAC (versión 9), la app da un 6–9 % de más. No comprobado con un estado de cuenta real.
- Si se paga solo el mínimo, BAC cobra además un 1 % sobre el saldo financiado. Sobre qué saldo lo cobra: no comprobado.
- Ejemplo (Tarjeta BAC ₡620,000 al 36 % anual, 3 % al mes, mínimo ₡55,500; 12 meses pagando solo el mínimo): **v7.56 la deja en ₡0**, porque el campo de intereses arranca en 0 y cada ₡55,500 baja el saldo entero; **con U2 la app la deja en ₡96,314**, que es lo que todavía se debe (cada mes, saldo × 1,03 − ₡55,500, con el interés redondeado al colón); **con el cargo del 1 % que BAC suma si se paga solo el mínimo, la cuenta da ₡158,709** (saldo × 1,04 − ₡55,500 cada mes, también redondeado al colón). La app no calcula ese 1 %: U2 no lo suma. Es nuestro cálculo con el folleto, no un estado de cuenta.
- Por eso los textos dicen «calculado» y mandan al estado de cuenta o al comprobante, nunca «exacto». El comprobante de una tarjeta no desglosa intereses.
- **Supuesto:** el saldo anotado es el de antes de cobrar el interés del mes que viene (así lo trata el motor). Si ya trae el interés del corte, restarlo otra vez cuenta menos avance del real: la app queda del lado prudente. Se pregunta en la beta.

**Ejemplo** (datos de ejemplo): Tarjeta BAC ₡620,000 al 36 % → interés ₡18,600; con los ₡140,000 del plan bajan ₡121,400. Carro ₡9,200,000 al 11,5 % → ₡88,167, más la póliza de ₡18,000.

**Textos**

| Clave | Español | English |
|---|---|---|
| `pay_int_est_card` | Calculado con tu tasa ({apr} %). Si tu estado de cuenta dice otro número, cambialo. | Worked out with your rate ({apr}%). If your statement shows a different number, change it. |
| `pay_int_est_loan` | Calculado con tu tasa ({apr} %). Si tu comprobante dice otro número, cambialo. | Worked out with your rate ({apr}%). If your receipt shows a different number, change it. |
| `pay_int_est_guess` | Calculado con {apr} % porque no sabés tu tasa. Buscala en tu estado de cuenta o en tu comprobante. | Worked out at {apr}% because you don't know your rate. Look for it on your statement or receipt. |
| `pay_int_est_assumed` | Calculado con {apr} %, una tasa que supusimos. Buscá la tuya en tu estado de cuenta o en tu comprobante. | Worked out at {apr}%, a rate we assumed. Look for yours on your statement or receipt. |
| `pay_int_done` | Los intereses de este mes ya están en tu pago del {date}. | This month's interest is already in your payment on {date}. |
| `pay_int_eq` | Este pago cubre justo los intereses que faltan este mes: la deuda no baja. | This payment exactly covers the interest still due this month: the debt doesn't go down. |
| `pay_int_over` | Este pago no alcanza para los intereses del mes (unos {interest}). Si no pagás más este mes, la deuda sube. | This payment doesn't cover this month's interest (about {interest}). If you don't pay more this month, the debt goes up. |

**Cómo sale `{apr}`:** es `esc(d.apr)`, el número tal como lo guarda la deuda y como ya lo muestran `dv_apr_v` y `min_mo_card` (`index.html:1630`, `2065`): **con punto decimal en los dos idiomas** y sin ceros de más («36.48», «18.5», «20»), no «36,48» ni «18,5». Las pruebas 4 y 21 buscan esos números con punto. (Los «36,48 %» y «18,5 %» de la prosa de este bloque son solo cómo se escriben aquí.) No se agrega ningún formato nuevo de números: elegir la forma de los números es el «ajuste a futuro» de 6l M.

`pay_int_est_guess` y `pay_int_est_assumed` **no se separan por tipo** y dicen «estado de cuenta o comprobante» a propósito: «No la sé» puede ser una tarjeta (estado de cuenta) o un préstamo (comprobante), y la deuda de la bienvenida es de tipo préstamo (`type:'loan'`) aunque la persona la ve como «todas mis deudas». `pay_int_est_card` dice solo «estado de cuenta» y `pay_int_est_loan` solo «comprobante».

**Pruebas que tienen que poder fallar** (`pruebas/interestest.py`, con `assert` y reloj fijo). **No todas fallan con v7.56.** Las que fallan lo hacen porque el campo arranca en 0 o porque la clave de texto no existe. Las marcadas **(control)** pasan con v7.56, porque no hay nada que pisar o recalcular: solo se ven fallar con la mutación de la columna «Se rompe si…» (regla 12). Son la 3, la 9, la 12, la 13, la parte de `edited()` de la 10 (la 10 empieza comprobando que el campo traiga el tope, y eso sí falla con v7.56), la parte del Deshacer exacto de la 11 (la 11 empieza comprobando que el campo traiga el interés calculado, y eso sí falla con v7.56), la parte «D1 se reparte igual» de la 15 (la 15 empieza comprobando que el campo traiga el interés al 20 %, y eso sí falla) y la 22 (disponible ≤ 0).

**El valor del campo se lee con `num()`, no como texto.** Las pruebas que comparan lo que trae el campo (en esta tabla: 1, 2, 4, 5, 6, 8, 9, 10, 11, 14, 15, 19, 20 y 21; la 2 lee también `pIns`, y la 8 lee 20000) escriben «18600», «3600» o «19.03», pero con 6l M (v7.60, coma de miles al escribir) el mismo campo se ve «18,600». U2 se construye en v7.59, antes de M: la prueba escrita para v7.59 que compara el texto del campo se rompe sola en v7.60. Se lee con `await pg.evaluate("num('pInt')")` (`num()` quita las comas de miles y deja el decimal; el campo de intereses de los dólares trae «19.03»), y vale en las dos versiones.

| # | Qué comprueba | Se rompe si… |
|---|---|---|
| 1 | Tarjeta BAC: el campo trae 18600 y sale `pay_int_est_card`; la vista previa dice ₡121,400 con ₡140,000 | el campo arranca en 0, o el interés no se redondea |
| 2 | Carro: 88167 de interés, 18000 de póliza, sale `pay_int_est_loan` | la póliza no se suma, o se suma dos veces |
| 3 | Compra a cuotas: sin campo (control, no tiene que fallar) | aparece el campo |
| 4 | «No la sé»: con la tasa que la deuda guardó, «36.48» en colones y «30.11» en dólares (con punto, regla 7 y «Cómo sale `{apr}`»), con `pay_int_est_guess` (en tarjeta y en préstamo, el mismo texto); la deuda de la bienvenida usa «20» con `pay_int_est_assumed`. Cada caso pide su clave. **Tasa guardada, no en vivo:** una deuda «No la sé» creada en colones (`d.apr` 36.48) y después pasada a dólares en Ajustes sigue usando 36.48, y lo mismo si `RATE_CAP` cambia después de crearla; el interés del campo es el de la prueba 19 | «No la sé» usa 20, sale la clave del otro caso (por ejemplo, la función `aprAssumed(d)` se consulta antes que `d.aprUnknown` y «No la sé» sale con `pay_int_est_assumed`: regla 7), o «Ya pagué» llama `capRate()` en vivo (daría 30.11 tras el cambio de moneda) |
| 5 | Quincena (₡18,600 de interés): primer pago de ₡15,000 → campo 15000 con `pay_int_over`. Segundo pago del mismo mes, **tres casos**: de ₡30,000 → campo 3600 con `pay_int_est_card`; de ₡3,600 → campo 3600 con `pay_int_eq` (el pendiente, no el interés del mes: ni `pay_int_over` ni un texto que diga «los intereses del mes»); de ₡2,000 → campo 2000 con `pay_int_over` | el segundo pago no resta lo ya anotado (el interés se cuenta dos veces), o `pay_int_eq` se decide contra el interés del mes entero (con ₡3,600 saldría `pay_int_over`) |
| 6 | Segundo pago con el interés ya cubierto: campo 0 con `pay_int_done`. Cambiar la fecha a un mes sin pagos recalcula (el saldo de ese mes: prueba 20). **Fecha vacía y fecha futura tipeada** (regla 1; reloj en el 3 de octubre; la fecha se deja con `fill('#pDate', ...)`): **(a)** tarjeta de ₡620,000 al 36 % con un pago del 20 de setiembre que ya trae ₡21,600 de interés (total ₡121,600, capital ₡100,000) y ningún pago en octubre, en la hoja de un pago nuevo de ₡30,000: con la fecha vacía el campo trae **18600** con `pay_int_est_card`, no 0 con `pay_int_done`; **(b)** el primer pago de ₡15,000 del 2 de octubre de la prueba 5 (interés ₡15,000, capital 0) y, en la hoja de un pago de ₡30,000, la fecha futura `2026-11-15`: el campo trae **3600** (el mes de hoy), no 18600 (noviembre no tiene pagos). En los dos, el pago que se guarda queda con la fecha de hoy (`okDate`) | `pDate` queda sin escucha, o el mes se arma con el valor crudo del campo y no con `okDate` ((a) da 0 con `pay_int_done`; (b) da 18600) |
| 7 | Pago menor que el interés: capital 0, el saldo no cambia, el pago se puede guardar | el saldo sube, o no deja guardar |
| 8 | **Pago igual al interés:** deuda de ₡1,000,000 al 24 % (interés ₡20,000), pago de ₡20,000: capital 0, sale `pay_int_eq` y no `pay_int_over` | la comparación usa `<=` y sale `pay_int_over` |
| 9 | **(control)** La persona escribe 17,530 y después cambia el monto: el campo no vuelve al calculado | la app lo pisa siempre |
| 10 | **Primero, el tope en el campo:** deuda de ₡1,000,000 al 24 % (interés 20000); el pago pasa de ₡30,000 a ₡15,000 **sin que la persona toque el campo de intereses**, y el campo pasa de 20000 a 15000 (falla con v7.56, donde el campo no cambia nunca). Después, `edited('pInt')` sigue dando falso (**control** en esa parte: con v7.56 pasa solo porque el campo nunca cambia) | el tope escribe sin actualizar `defaultValue`, o no hay tope y el campo se queda en 20000 |
| 11 | Primero, el campo trae el interés calculado (falla con v7.56). Después, Deshacer de ese pago deja el saldo exacto, al céntimo **(control)** | Deshacer devuelve el total en vez de `principalOf` |
| 12 | **(control)** Al cargar el ejemplo, ningún pago guardado ni ningún saldo cambia | se recalculan pagos viejos |
| 13 | **(control)** «Me cayó plata extra» guarda el interés en 0 | el extra trae interés |
| 14 | **Dos fórmulas, cada una por separado** (regla 2 y 11). **La parte de «lo que falta del pago del mes» depende de P6 y D1 de 6l S, no de U2**; si no entran en v7.59, esa parte se omite diciéndolo en lo que imprime («omitido: P6 en espera») y no se relaja ningún `assert`; la parte del interés (campo 3600 y 0 de interés pendiente) es de U2 y corre siempre. Tarjeta ₡620,000 al 36 %, plan ₡140,000; primer pago ₡15,000 y segundo ₡30,000 el mismo mes: el segundo trae 3600 de interés; **lo que falta del pago del mes** es ₡95,000 (140,000 − 45,000, con el `total` de los dos); **lo que falta de interés** es 0 (18,600 − 15,000 − 3,600). Con ₡140,000 pagados de una vez (₡18,600 de interés y ₡121,400 de capital), faltan ₡0 | lo que falta del mes se calcula con el capital (daría ₡113,600 en el primer caso y ₡18,600 en el último), o el pendiente de interés se calcula con el `total` |
| 15 | D1 con interés (solo si D1 de 6l S entra en v7.59): un pago a «Todas mis deudas» antes de armar el plan trae el interés al 20 % y D1 se reparte igual que sin U2 (**control** en esa parte) | el interés cambia la cuenta de «cuánto falta» |
| 16 | **Tope legal vencido:** la prueba falla si la fecha de hoy pasa `RATE_CAP_HASTA`; se ve fallar con el reloj fijo en 2027-01-01 | se actualiza `RATE_CAP` y se olvida la fecha, o al revés |
| 17 | `pay_int_over` dice «Si no pagás más este mes»; no afirma que la deuda sube sin esa condición | el texto vuelve a decir «la deuda sube» a secas |
| 18 | Las líneas nuevas caben a 320/360/390 px, de día y de noche, **en español y en inglés** (ESTADO §7b, 5 oct: «las medidas de diseño corren en los dos idiomas»). `margenestest` y `botonestest` hoy miden solo en español (no tienen idioma): se corren también en inglés, o una prueba propia mide estas líneas en los dos. Paridad ES/EN con los mismos marcadores `{apr}`, `{date}`, `{interest}` | un renglón se sale (también solo en inglés), o falta un marcador en inglés |
| 19 | **`mathcheck.py`:** se agrega `est_interest(balance, apr, cur)`, escrito desde este spec, con `x = balance*apr/1200` (regla 1): **en colones `floor(x+0.5)`; en las demás monedas `cents(x)=floor(x*100+0.5)/100`, el que `mathcheck.py` ya trae (l. 7). No el `round()` de Python:** redondea las mitades al par (`round(12344.5)` da 12344 y `round(2.675, 2)` da 2.67) y la app da 12345 (`Math.round`) y 2.68 (`cents()`, `index.html:1420`). Caso nuevo: anotar cada fila de «Pagos de este mes» sin tocar la hoja deja los saldos del mes 1 de la reimplementación, con ±₡1 en colones y exactos al céntimo en dólares. Excluye los pagos iguales o menores que el interés (regla 3). **Empates:** un caso fijo, **sin** la tolerancia de ±₡1, con ₡123,450 al 12 % (x = 1234.5): el campo trae 1235 y `est_interest` da 1235 (con `round()` de Python daría 1234). En dólares, **los empates exactos de medio céntimo se descartan al generar los casos** (`abs(x*100 - floor(x*100) - 0.5) < 1e-6`), porque ni siquiera la app y `mathcheck.cents` redondean igual en ellos (US$100.50 al 12 %, x = 1.005: la app 1.01, `mathcheck.cents` 1.00; y la app misma da 2.17 con US$72.50 al 36 %, x = 2.175, aunque medio céntimo exacto subiría a 2.18; medidos en node el 6 oct, es el flotante). El motor no cambia: las 240 + 400 comparaciones siguen igual | la reimplementación usa `floor` sin el `+0.5`, o `round()` de Python (cae en el caso fijo del empate), o el interés sale del saldo final |
| 20 | **Saldo de un mes pasado** (regla 1). **Caso A:** hoy 3 oct, saldo de hoy ₡620,000 al 36 %, un pago regular del 20 de setiembre de ₡100,000 todo capital (interés anotado 0): un pago nuevo con fecha 25 de setiembre trae 21600 (saldo de inicio ₡720,000); cambiar la fecha a octubre trae 18600 (₡620,000); volver a setiembre, 21600. Variante: si el pago del 20 de setiembre ya trae ₡21,600 de interés (total ₡121,600), un pago nuevo de setiembre trae 0 con `pay_int_done`. **Caso B (el que separa `monthRegular(d, mes)` de la regla; el caso A lo pasa con las dos):** mismo día, saldo y tasa, con **dos** pagos regulares todo capital, ₡100,000 el 20 de setiembre y ₡20,000 el 2 de octubre: un pago nuevo con fecha 25 de setiembre trae **22200** (saldo de inicio ₡740,000), no 21600; uno de octubre trae 19200 (₡640,000). **Caso C, fecha vacía y fecha futura tipeada** (regla 1; los datos del caso B): con `pDate` vacío el campo trae **19200** (el mes de hoy, saldo de inicio ₡640,000), no 22200 (el valor crudo suma todos los pagos: ₡740,000); con una fecha futura de otro mes tipeada (`2026-11-15`) trae **19200**, no 18600 (que sería el saldo de hoy sin devolver el pago del 2 de octubre) | se usa el saldo de hoy para cualquier mes (daría 18600 en setiembre), el campo no se recalcula al cambiar la fecha, o el saldo de inicio se arma con `monthRegular(d, mes)` y deja afuera los pagos de después (el caso B daría 21600 en setiembre; en octubre `monthRegular` ya da lo correcto, 19200, así que la falla se ve solo en setiembre), o el mes sale del valor crudo de `pDate` y no de `okDate` (el caso C da 22200 con la fecha vacía y 18600 con la futura) |
| 21 | **Redondeo por moneda** (regla 1). Con colones, ₡1,234,560 al 18,5 % da 19033 y la línea dice «18.5»; con dólares, US$1,234.56 al 18,5 % da 19.03 (no 19). Lo mismo con `€`, `£` y `MX$`: 19.03 (toda moneda distinta de ₡ va al céntimo) | el interés en dólares (o en otra moneda que no sea ₡) se redondea al entero, o solo `$` va al céntimo |
| 22 | **(control) Disponible ≤ 0** (regla 3): préstamo con póliza de ₡18,000 y total de ₡10,000 (disponible −₡8,000), total vacío y total 0: el campo trae 0 (nunca negativo), no sale `pay_int_over` ni `pay_int_done`, y la línea es `pay_hint` (con `pay_bad` cuando el total no cubre la póliza). Pasa con v7.56 (el campo siempre es 0): solo se ve fallar con la mutación | falta la fila de «disponible ≤ 0» y el campo sale negativo, o sale `pay_int_over` con la hoja recién vaciada |

**Pruebas que se rompen y se actualizan a propósito (en el mismo commit, ESTADO §7b del 3 y 5 oct).** Con el campo trayendo el interés calculado, un pago que escribe `pTotal` y no toca `pInt` ya no baja el saldo por el total: baja por el capital, y cambian saldos, horas, Deshacer y stickers en muchas pruebas. La lista exacta sale de esta búsqueda desde la raíz del repo (a 6 oct, sobre v7.56: 24 archivos; el mismo patrón que usa U6); se repite antes de construir:

```
grep -rlE "pTotal|pInt|pay-confirm" --include=*.py pruebas
```

Cada una, en el mismo commit que el cambio: o escribe el interés que espera en `pInt` (`0` si lo que quiere es «todo a capital»), o espera el interés calculado. No se deja un número viejo sin explicar ni se relaja un `assert` para que pase. Entre ellas están `invariantes`, `hoytest`, `v725test`, `campostest` (pagos imposibles y Deshacer exacto), `achtest`, `stktest`, `syncfix`, `cuotastest` y las de `pruebas/v751/`; cuáles fallan de verdad no se midió: sale de correr la suite después de construir. Si las 24 siguen en verde sin tocar ninguna, hay que mirar por qué: puede que el campo nuevo no haya entrado.

**No comprobado**
- Contra un estado de cuenta real (ninguno se vio). El 6–9 % de BAC y el cargo del 1 % salen del folleto.
- La tasa tope en la fuente oficial: el cuadro 5508 del BCCR no abrió desde acá. Cuatro medios coinciden (36,48 % y 30,11 %, II semestre 2026). **Wilmer lo mira desde su teléfono antes de construir U2.**
- Que el saldo anotado sea el de antes del interés del corte.
- iPhone y personas.

---

#### U3 · No perder datos

**Decidido (Wilmer, 6 oct):** la bienvenida **no** pide instalar; una tarjeta en Hoy invita a ponerla en el inicio y otra recuerda guardar una copia cada 30 días. Lo cambió después de su prueba en el iPhone: al abrir el ícono de la app instalada, «salieron mis números» (abrió como app, en pantalla completa, sin la barra de Safari).

**Lo que se sabe**
- **Prueba de Wilmer (6 oct):** en su iPhone, los datos de Safari **sí pasan** a la app instalada. Es una sola prueba, en un solo teléfono y una versión de iOS que no se anotó.
- Eso contradice lo que daban por hecho BITÁCORA (lección 14: «Safari y la app instalada son dos mundos») y `PLAN-PRUEBAS-BETA.md` l. 279 («la de Safari guarda los datos aparte»), y una frase de WebKit de 2020 (webkit.org/tracking-prevention, «the website data of home screen web applications is kept isolated from Safari»). **Se corrigen:** a BITÁCORA se le agrega una nota (solo se agrega) y la l. 279 deja de decir «guarda aparte».
- **Safari borra** todo lo que guarda la app después de 7 días de uso de Safari sin tocarla (WebKit, 2020). La app instalada no cuenta para esa regla: tiene su propio contador de días de uso (WebKit, 2020; **no comprobado**, ver «No comprobado» abajo). Es la razón de la tarjeta: «más seguros».
- `navigator.storage.persist()` ayuda, pero nadie dice que saque de la regla de 7 días. La app ya lo llama.
- iPhone no tiene botón de instalar (`beforeinstallprompt` no existe): hay que explicar los pasos. Android sí lo tiene.

**Reglas**
1. **Detección.** Instalada = `matchMedia('(display-mode: standalone)').matches || navigator.standalone === true`. iPhone = el agente dice `iPhone`. Android = el agente dice `Android`. **iPad no se detecta** (Safari de iPad se presenta como Mac): se acepta en la beta.
2. **Tarjeta «Ponela en tu inicio» (iPhone, no instalada, con una deuda o más):**
   - Sale desde la siguiente apertura después de terminar la bienvenida, nunca en la misma: **en la sesión (la carga) en que la terminó no sale; en la primera carga posterior, sí.** Alcanza una bandera en memoria. Que la persona arme el plan en esa misma sesión no la demora (regla 5: el `bkAt` del primer plan no cuenta como tarjeta atendida).
   - Va arriba en Hoy. «Cómo» abre una hoja con los pasos. «Ahora no» la esconde 7 días. **Con la tarjeta puesta, «Ya pagué» tiene que seguir visible a 320 px, sin desplazar** (ESTADO §9: la tarjeta del nombre ya empuja «Ya pagué» fuera de la pantalla a 320 la primera vez; esta no puede repetirlo. La del nombre sola ya lo hace, así que la prueba 10 corre sin ella). Si no cabe, la tarjeta va debajo del bloque de «Ya pagué», no encima; el botón no se achica ni se esconde. Lo mismo para la tarjeta de copia (regla 4). Prueba 10.
   - **No sale** si el agente es de Instagram, Facebook o de un navegador de iPhone que no es Safari: Chrome (`CriOS`), Firefox (`FxiOS`), Edge (`EdgiOS`) u Opera (`OPiOS`). **El filtro queda por prudencia; la razón escrita antes («desde ahí no se puede agregar a inicio») no se comprobó y WebKit dice lo contrario:** desde iOS 16.4, los navegadores de terceros pueden ofrecer «Agregar a inicio» en el menú Compartir si la app lo habilita (webkit.org/blog/13878, «third-party browsers can now offer their users the ability to add websites and web apps to the Home Screen»; leído el 6 oct con `curl`). Si Chrome, Firefox, Edge u Opera lo habilitan en el iPhone de la persona: **no comprobado**. Lo que sí sostiene el filtro es que lo anotado vive en el almacenamiento de cada navegador, así que pasarse a Safari dejaría los datos atrás (supuesto, no comprobado en iPhone). Firefox, Edge y Opera se tratan igual que `CriOS` sin haber comprobado nada de lo anterior. Para esos casos no hay texto hasta saber qué abre WhatsApp (prueba 2 de Wilmer). Mientras, la guía (U4) dice «abrila en Safari» antes de empezar.
   - **WhatsApp no se puede reconocer:** su vista se ve igual que Safari.
   - Si el ícono abre Safari (apagaron «Abrir como app web»), se trata como Safari.
3. **Android:** sin tarjeta hasta que llegue `beforeinstallprompt`. Entonces, al terminar Armá tu plan (ya en Hoy, sin recorrido, hoja ni confirmación abiertos: regla 5), sale una tarjeta con «Instalar» (usa el evento guardado; `prompt()` sirve una vez). «Ahora no» la esconde 30 días. `appinstalled` o el modo instalado la quitan. **Mecanismo de este spec, no decidido por Wilmer:** el momento (al terminar Armá tu plan) y los 30 días vienen de la opción B del borrador (`p3-datos.md`, tabla «Cuándo y cada cuánto»); la A que eligió Wilmer solo dice «la misma tarjeta, con botón «Instalar», si llegó `beforeinstallprompt`» y no fija ni el momento ni los días. **El `bkAt` que pone el primer plan en ese mismo momento (regla 4) no la demora** (regla 5): sin esa salvedad, esta tarjeta no saldría nunca.
4. **Tarjeta de copia en archivo:** sale cuando pasaron 30 días desde la última fecha entre `S.bkAt` y `nudge.bk`, con al menos una deuda. El botón «Guardar copia» baja el mismo archivo que «Descargar respaldo». «Ahora no» pone `nudge.bk` en hoy: la esconde 30 días. Cualquier descarga del respaldo, desde la tarjeta o desde Ajustes, pone **`bkAt` y `nudge.bk`** en hoy. La exportación de pagos (CSV) no cuenta.
   - **De dónde sale la primera fecha.** En `S` solo existe `planDone` (sí o no), no hay fecha del primer plan. Por eso `bkAt` no es solo «la última copia»: es **la fecha desde la que cuenta el recordatorio**. Se pone en hoy (a) cuando Armá tu plan termina por primera vez (`planDone` pasa a `true` y no hay `bkAt`) y (b) para quien ya había terminado el plan antes de esta versión, en la primera apertura en que se evalúa la tarjeta, con una deuda o más y sin datos de ejemplo; ese día no sale la tarjeta de copia. Con datos de ejemplo (`S.demo`) nunca se pone. **Esta fecha pone solo `bkAt`, no `nudge.bk`**: no cuenta como tarjeta atendida (regla 5).
   - Quien nunca bajó una copia queda con la fecha de su primer plan. Ninguna pantalla dice «tu última copia fue…», así que el nombre no se lee como una mentira. No hace falta ningún otro campo.
   - **A propósito:** quien termina la bienvenida y nunca termina Armá tu plan no recibe la tarjeta de copia, aunque tenga una deuda: antes del primer plan lo que hay en el teléfono son las respuestas de la bienvenida. Decisión de este spec, no de Wilmer. Costo: si esa persona agrega deudas y pagos sin armar el plan, no recibe el recordatorio. Alternativa simple, si Wilmer la prefiere: poner `bkAt` en la primera evaluación con una deuda o más, sin pedir el plan (la regla (b) ya lo hace para quien traía el plan hecho).
5. **Para no molestar:**
   - Una tarjeta por vez. Instalar gana sobre la copia.
   - Después de atender una tarjeta, no sale otra en 7 días. **Atender** es tocar «Ahora no» (pone `nudge.inst` o `nudge.bk`) o bajar el archivo (pone `nudge.bk`). La puerta mira la última fecha entre `nudge.inst` y `nudge.bk` y **no mira `bkAt`**: el `bkAt` del primer plan es solo el ancla del recordatorio de 30 días. Si la puerta lo contara, la tarjeta de Android no saldría nunca al terminar Armá tu plan (el plan acaba de poner `bkAt` en hoy) y la de iPhone se retrasaría 7 días después del primer plan, contra «siguiente apertura» (regla 2).
   - **Límite conocido:** como instalar gana, quien toca «Ahora no» en la de instalar cada vez que vuelve a salir (cada 7 días en iPhone) puede no ver nunca la de copia. Se mide en la beta; si pasa, decide Wilmer.
   - Nunca encima de la bienvenida a medias, de Armá tu plan, del recorrido, de una hoja o de una confirmación.
   - Nunca con datos de ejemplo.
6. **Estado nuevo:** `S.bkAt` (fecha desde la que cuenta el recordatorio de copia: la de la última copia descargada o, si nunca hubo, la del primer plan; regla 4) y `S.nudge = {inst, bk}` (`inst`: la fecha del «Ahora no» de la tarjeta de instalar; `bk`: la fecha en que se atendió la de copia, con «Ahora no» o con una descarga; regla 5).
   - **No van en `SH_KEYS`:** son de cada teléfono. Sí van en el archivo de respaldo. **Corrección del 16 oct (tarde), 3A:** restaurar un archivo no las toma; se quedan las del teléfono que restaura (ver «Decidido el 16 oct (tarde)», abajo).
   - `okFile` las valida: si no son una fecha ISO válida, se descartan. Una fecha rota no puede dar «NaN».
   - «Borrar todo» las borra.
7. **Prefijo `inst_`.** `ins_` ya significa «seguro» en el código (`wz_ins_h`, `pIns`, `d.ins`).
8. `sy_install` y la guía usan los mismos pasos que `inst_s1`–`inst_s3`. `sy_install` no se ve mientras `SW_RESPALDO=false` (U1); cuando el respaldo vuelva no puede haber dos textos distintos para lo mismo.
9. **Bajar el archivo desde la app instalada en iPhone:** sin comprobar. Si `<a download>` falla, se usa `navigator.share({files})`.

**Textos.** `inst_s1`–`inst_s3` son **provisionales**: se escribieron con los nombres de iOS de las fuentes, sin captura del iPhone de Wilmer (su prueba 3 no las trajo). Se copian tal como salen en su teléfono, en español y en inglés, y se prueban con `beta-prueba` antes de abrir la beta.

| Clave | Español | English |
|---|---|---|
| `inst_card` | Ponela en tu inicio para que tus datos estén más seguros. | Add it to your Home Screen to keep your data safer. |
| `inst_how` | Cómo | How |
| `inst_h` | Ponela en tu inicio | Add it to your Home Screen |
| `inst_b` | Así tus datos están más seguros. | Your data is safer that way. |
| `inst_s1` | 1. Tocá Compartir (o «···» y después Compartir). | 1. Tap Share (or “···”, then Share). |
| `inst_s2` | 2. Tocá «Agregar a inicio». | 2. Tap “Add to Home Screen”. |
| `inst_s3` | 3. Dejá encendido «Abrir como app web» y tocá Agregar. | 3. Keep “Open as Web App” on and tap Add. |
| `inst_card_and` | Instalala: abre más rápido. | Install it: it opens faster. |
| `inst_android` | Instalar | Install |
| `bk_card` | Guardá una copia de tus datos. | Save a copy of your data. |
| `bk_btn` | Guardar | Save |

Ya existen y se reusan: `name_later` («Ahora no» / «Not now») en las tarjetas y `sheet_ok` («Entendido» / «Got it») en la hoja.

**Construido en la v7.62 (16 oct, `proto/v762`), con lo que el spec no decía:**
- **Dónde va cada tarjeta:** arriba en Hoy no cabe: a 320×568 la tarjeta mide 151–179 px y «Ya pagué» quedaba fuera de la pantalla (su borde de abajo pasaba de 461 a 632–657 px). Por la regla 2 va **debajo del bloque de «Ya pagué»** en todos los tamaños. Que suba arriba cuando cabe lo decide Wilmer.
- **«Guardar copia» ocupa dos renglones a 320, 360 y 390 px** (en inglés, «Save copy», solo a 320), porque la tarjeta usa el estilo de la del nombre (dos botones del mismo ancho). **Decidido: Wilmer eligió «A · Guardar» en la tarjeta del hilo de App «¿Cambio el botón «Guardar copia» de la tarjeta de copia por «Guardar»?» (16 oct, 17:04:33Z = 11:04 a. m. CR; fotos en `/mnt/project-files/app/v762-preguntas/`).** `bk_btn` pasa a «Guardar» / «Save» (tabla de arriba), en un renglón en todos los tamaños.
- **Las tarjetas no salen con el recorrido de Hoy por retomar** (`S.tourStep`). Con una hoja o una confirmación abiertas quedan debajo; no se esconden al dibujar Hoy, para que nada brinque.
- **Fechas:** una fecha ISO con hora se acepta y se guarda como día. **Una fecha futura** (un archivo de otro teléfono con el reloj adelantado) se descarta como una fecha rota: si no, escondería las tarjetas sin límite. Mecanismo de este spec, no decidido por Wilmer.
- **Regla 8** (`sy_install` con los pasos de `inst_s1`–`inst_s3`) queda para cuando vuelva el respaldo: `sy_install` está escondido. **Regla 9** (`navigator.share` si falla `<a download>`) no está hecha: no se puede comprobar sin un iPhone.
- **Correcciones a la tabla de pruebas** (las vio quien escribió `v762test.py`): la parte «descartar» de la 7 **falla** con la v7.61 (`restoreFromFile` copia `bkAt:"no es fecha"` a `S`), no pasa; y en la 4b, con la v7.61 la carga ya sube antes de «Borrar todo», así que la segunda parte se parte en «cero pedidos antes de borrar» (falla con la v7.61) y «borrar quita la clave» (pasa, es el control).

**Decidido el 16 oct (tarde): Wilmer, chat del project, 21:41:49Z (3:41 p. m. CR): «1 a / 2 a / 3 a».** Contesta las tres preguntas que le armó la directora con la tarjeta de la píldora del hilo de App y el informe T072 (`/mnt/project-files/app/respaldo-iphone-android-2026-10-16.md`, y `docs/investigacion/2026-10-16/respaldo-iphone-android/`). Ninguna trae texto nuevo ni toca la matemática.
- **1A · «Más abajo» no tapa la tarjeta de instalar ni la de copia.** El texto de la tarjeta (`.nudge-q`) entra en lo que la píldora esquiva, junto al título de la tarjeta de Hoy (W8) y los avisos de error. Corrige, solo para estas tarjetas, el «lo demás del texto de la tarjeta se puede tapar» de 6l S D2. La tarjeta del hilo de App «¿Dejo que la píldora «Más abajo» tape la tarjeta nueva de Hoy?» queda cerrada con «A · Que no la tape». Va en la v7.62.
- **2A · El selector de «Restaurar un respaldo» acepta también tipos genéricos:** `accept="application/json,.json,application/octet-stream,text/plain"` (antes `application/json,.json`).
  - Por qué: WhatsApp o el correo pueden guardar el archivo sin «.json» o con un tipo genérico, y el selector de Android podría no mostrarlo (T072, riesgo 1: hipótesis, no comprobado en Android).
  - La app sigue mirando solo lo que trae adentro: lo que no es un respaldo se rechaza con «Ese archivo no es un respaldo de Homecoming.» y no cambia nada.
  - En iPhone, probablemente deja elegir más tipos de archivo (de memoria, no comprobado en iPhone).
  - Se mira en un iPhone y en un Android reales (el de Marco, alrededor del 27 oct). Va en la próxima versión que suba, sin subida aparte.
- **3A · Las fechas de las tarjetas son de cada teléfono: restaurar no las cambia.** Al restaurar un archivo, `S.nudge` (`inst` y `bk`) se queda como estaba en el teléfono que restaura, o ausente si no había; el `nudge` del archivo no entra. `bkAt` sí entra del archivo, como antes: es de los datos (desde cuándo cuenta la copia).
  - **Por qué:** toda descarga pone `nudge.bk` en hoy y el archivo lo lleva (regla 4). En un teléfono nuevo, esa fecha cerraba la puerta de 7 días (regla 5) y «Ponela en tu inicio» no salía. Un «Ahora no» del otro teléfono la escondía también (7 días en iPhone, 30 en Android).
  - **Teléfono nuevo restaurado:** la tarjeta de instalar sale desde la siguiente apertura (regla 2: en la carga en que se terminó la bienvenida no sale). En Android, la de «Instalar», si llegó `beforeinstallprompt` (regla 3). La tarjeta de copia no cambia: el archivo trae `nudge.bk` igual a `bkAt`, porque los pone la misma descarga, así que los 30 días cuentan desde `bkAt` como antes.
  - **El mismo teléfono, restaurando encima de sus datos:** cuentan sus propios «Ahora no» y sus descargas; antes el archivo los pisaba. Esto toca también la tarjeta de copia y la puerta de 7 días, solo en este caso. La directora lo aceptó antes de construir (16 oct, 21:46Z): «que cuenten los «Ahora no» del teléfono que restaura es lo que una persona espera».
  - Las fechas siguen yendo en el archivo y `okFile` las sigue validando (regla 6, prueba 7). Restaurar solo no las usa.
  - La regla la eligió Wilmer («3 a»). El cómo es mecanismo de este spec.

**Pruebas que tienen que poder fallar.** **No todas fallan con v7.56.** Las que prueban que algo **sí sale** fallan con v7.56, que no tiene nada de esto. Las **negativas** (que algo **no** sale o no se guarda) pasan con v7.56 porque no existe la función: son la 2, la 8 y la 9, y la parte «descartar» de la 7. Esas solo se ven fallar con la mutación de «Se rompe si…», y cada una corre **junto a su caso positivo en la misma corrida** (la tarjeta sale con iPhone/Safari normal; `bkAt` existe antes de que «Borrar todo» lo borre), para que un «no sale» no pase solo porque la tarjeta nunca sale.

| # | Qué comprueba | Se rompe si… |
|---|---|---|
| 1 | Con agente de iPhone, sin `standalone` y con una deuda: **(a)** en la sesión en que se terminó la bienvenida no sale; en la primera carga posterior (recargar), sí. **(b)** Lo mismo si en esa misma sesión se terminó también Armá tu plan (`bkAt` puesto por el primer plan, regla 4): en esa sesión no sale, y en la primera carga posterior sí, sin esperar 7 días | sale en la misma sesión; o la puerta de 7 días cuenta el `bkAt` del primer plan (en (b) sale 7 días tarde) |
| 2 | **(negativa)** En la misma corrida, el caso positivo: agente de iPhone/Safari normal, sin `standalone`, con una deuda → la tarjeta sale. Y no sale con `standalone`, con agente de Android, con agente de Instagram, de Facebook, de Chrome (`CriOS`), de Firefox (`FxiOS`), de Edge (`EdgiOS`) ni de Opera (`OPiOS`) de iPhone, ni con un iPad que se presenta como Mac (control) | falta alguno de los filtros |
| 3 | «Ahora no» la esconde 7 días con reloj fijo: el día 6 no sale, el día 8 sí | esconde 30 días, o nada |
| 4 | Android con agente de Android en Chromium: sin `beforeinstallprompt` no hay tarjeta. Con el evento simulado: antes de terminar Armá tu plan no sale; **al terminar Armá tu plan por primera vez** (el paso que pone `bkAt`, regla 4) sale en esa misma vuelta a Hoy, sin esperar 7 días; «Instalar» llama `prompt()`; «Ahora no» la esconde 30 días (día 29 no, día 30 sí); `appinstalled` la quita | sale sin el evento, sale con el agente de iPhone, o la puerta de 7 días cuenta el `bkAt` del primer plan (la tarjeta no sale al terminar el plan) |
| 5 | La tarjeta de copia sale a los 30 días de `bkAt`, solo con una deuda o más (reloj fijo: el día 29 no sale y el 30 sí). **Primera fecha (regla 4):** (a) terminar Armá tu plan por primera vez, sin `bkAt`, lo deja en hoy y ese día no sale la tarjeta; (b) un `S` con el plan ya hecho y sin `bkAt` lo recibe en la primera evaluación y tampoco sale ese día; (c) con datos de ejemplo no se pone. Después de «Guardar copia», `bkAt` y `nudge.bk` son hoy y se baja el archivo; «Descargar respaldo» de Ajustes también los pone. «Ahora no» en la tarjeta de copia el día 30 pone `nudge.bk` y la esconde hasta el día 60 (día 59 no, día 60 sí). **El `bkAt` del primer plan no cuenta como tarjeta atendida** (regla 5): con solo ese `bkAt`, la tarjeta de instalar no espera 7 días (es la parte de las pruebas 1(b) y 4) | sale sin deudas, `bkAt` o `nudge.bk` no se actualizan, o nunca se pone la primera fecha (la tarjeta no sale jamás para quien no bajó una copia) |
| 6 | Nunca dos tarjetas a la vez, ni dos en la misma semana: con las dos pendientes sale la de instalar y la de copia espera 7 días contados desde el «Ahora no» de la de instalar (`nudge.inst`), no desde `bkAt`. Con datos de ejemplo no sale ninguna. Con la bienvenida a medias, Armá tu plan, el recorrido, una hoja o una confirmación abiertos, tampoco | salen dos, o aparece encima de una hoja |
| 7 | Un archivo con `bkAt:"no es fecha"` o `nudge` roto entra sin «NaN» y sin caerse; esos valores se descartan. En la misma corrida, un archivo con `bkAt` válido lo conserva | `okFile` no los valida |
| 8 | **(negativa)** Un paquete de otro teléfono no trae `bkAt` ni `nudge` (`synctest`, servidor local), con `bkAt` y `nudge` puestos en el teléfono que sube | se agregan a `SH_KEYS` |
| 9 | **(negativa)** Con `bkAt` y `nudge` puestos, «Borrar todo» los deja ausentes | `reset` no los borra |
| 10 | Todo cabe a 320/360/390 px, de día y de noche, **en español y en inglés** (ESTADO §7b, 5 oct; `margenestest` y `botonestest` hoy miden solo en español, así que se corren también en inglés o se mide con una prueba propia). **«Ya pagué» visible a 320 px (320×568), sin desplazar, con la tarjeta de instalar puesta y, por separado, con la de copia**, ambas **sin la tarjeta del nombre** (`S.nameAsked` en true: `nameCard` sale con `!S.name&&!S.nameAsked`, `index.html:1572`); la del nombre sola ya empuja «Ya pagué» fuera de la pantalla a 320 (error conocido, ESTADO §9), así que esa combinación ni se pide ni se prueba aquí; en la misma corrida, el control sin tarjeta, donde «Ya pagué» también está visible, para que no pase solo porque nunca estuvo a la vista. Paridad ES/EN. Ninguna clave nueva empieza con `ins_` | se usa `ins_`, un texto se sale solo en inglés, o la tarjeta empuja «Ya pagué» fuera de la pantalla a 320 |
| 11 | **En el iPhone de Wilmer, con `beta-prueba`:** los pasos de `inst_s1`–`inst_s3` con los nombres reales de los botones, en español y en inglés; `persisted()` en Safari y en la app instalada; mandarse el enlace por WhatsApp y tocarlo (¿abre Safari o se queda en WhatsApp?); bajar y restaurar el archivo desde la app instalada | solo la hace una persona |
| 12 | **En un Android prestado (ensayo):** abrir desde WhatsApp, instalar y «Contanos» | solo la hace una persona |
| 13 | **1A.** Con la tarjeta de instalar y, por separado, con la de copia, a 320×568, 375×667 y 390×844, en español y en inglés, de día y de noche, con las dos letras: mientras «Más abajo» está a la vista, no se cruza con el texto de la tarjeta (`.nudge-q`). En la misma corrida, el control: la píldora sale y la tarjeta está en la pantalla, para que no pase solo porque una de las dos no estaba | la píldora tapa el texto de la tarjeta |
| 14 | **2A.** `#restoreFile` tiene `accept="application/json,.json,application/octet-stream,text/plain"`, exacto. En la misma corrida: un respaldo bueno con nombre sin extensión y tipo `application/octet-stream`, y otro `.txt` con `text/plain`, se restauran; un `.txt` que no es respaldo se rechaza con el error de siempre y los datos no cambian. Chromium no filtra por `accept` al poner el archivo desde la prueba, así que solo la primera parte puede fallar: lo del selector se mira en teléfonos reales | el campo no acepta los tipos genéricos |
| 15 | **3A, dos casos en la misma corrida.** (a) **Teléfono nuevo:** agente de iPhone/Safari, sin `standalone`, bienvenida hecha y sin `nudge`, restaura un archivo bajado hoy en otro teléfono, con `nudge.inst` de ayer y `nudge.bk` y `bkAt` de hoy. En la carga siguiente sale «Ponela en tu inicio»; `bkAt` es el del archivo y `nudge` sigue ausente. (b) **El mismo teléfono:** con `nudge.inst` y `nudge.bk` propios, restaura un archivo con otras fechas de `nudge`: quedan las propias. Control, en la misma corrida: un teléfono sin restaurar y con las mismas fechas que trae el archivo no ve la tarjeta, como antes | el `nudge` del archivo entra al restaurar |

**No comprobado**
- **Que «más seguros» sea verdad.** La tarjeta lo promete y se apoya en que la app instalada tiene su propio contador de 7 días (WebKit, 2020). Esa es la misma frase de WebKit de 2020 que la prueba de Wilmer contradijo en parte (los datos de Safari sí pasaron a la instalada). No se comprobó que la instalada quede fuera de la regla de borrado de 7 días de Safari, ni en el iPhone de Wilmer ni en otro. Si no fuera así, la tarjeta promete algo que no cumple: se mira con `persisted()` y con el tiempo (prueba 11).
- **Por qué se filtra Chrome de iPhone (`CriOS`)** (regla 2). La razón de antes, «desde ahí no se puede agregar a inicio», no se comprobó y WebKit dice que desde iOS 16.4 los navegadores de terceros pueden ofrecerlo (leído el 6 oct). Si Chrome lo ofrece en el iPhone de la persona, y qué pasa con sus datos si se pasa a Safari: no comprobado. El filtro queda por prudencia.
- Qué pasa con Firefox, Edge y Opera de iPhone (`FxiOS`, `EdgiOS`, `OPiOS`): se tratan como Chrome sin haberlo comprobado (regla 2).
- Que «Ya pagué» quede visible a 320 px con la tarjeta puesta: se mide en Chromium (prueba 10), no en un iPhone.
- Que los datos pasen de Safari a la instalada en otro iPhone o en otro iOS (iOS 26/27), ni que sigan pasando con el tiempo. Se vio una vez.
- Qué navegador abre WhatsApp (prueba 2 de Wilmer, todavía no hecha).
- Los nombres de los botones en iOS 26/27 en español (la prueba 3 no trajo capturas).
- La detección de Instagram, Facebook y Chrome por agente.
- En Android, que la app instalada y Chrome compartan los datos (sin fuente primaria).
- Los 7 y 30 días de las tarjetas: criterio propio, sin estudio.

---

#### U4 · «Contanos», y la guía y la encuesta al día

**Decidido (Wilmer, 6 oct):** «Contanos» es una fila al final de Ajustes, **solo en la beta**, que abre WhatsApp con el mensaje escrito, al mismo número de la encuesta; la línea técnica con «·» (versión · pantalla · día/noche) se aprobó **como lista, no como frase** (excepción a la regla 7); la encuesta se recorta a 5 minutos; la guía y la encuesta quedan **solo en español** (la app sigue en ES y EN).

**Reglas**
- **La fila:** «Contanos ›» con la bajada «¿Algo no se entiende? Escribinos.», de última en Ajustes, debajo de «Más ›». Es una puerta como las demás (6l A F4). A 320 px cabe sin «Más abajo», con Ajustes a pantalla completa (T4d).
- **Solo en la beta:** la controla una constante `BETA=true`, no la dirección. **Antes de pasar cualquier cosa a `main`, `BETA=false`.**
- **La hoja trae:** la pregunta, un cuadro de texto, la línea técnica en gris con «Quitar esta línea», el botón «Abrir WhatsApp» y el botón «Copiar» (siempre visible).
- **Cómo se abre WhatsApp:** primero `whatsapp://send?phone=…&text=…`, con `wa.me` de respaldo. Cuál funciona desde la app instalada en iPhone y en Android: no comprobado. `fb_wa_note` no se publica hasta probarlo.
- **El número:** es el de `encuesta.html` (`PHONE`); no se copia en el spec. Vive en un solo lugar compartido, o una prueba compara los dos.
- **La línea técnica:** `Homecoming {versión} · {ancho} × {alto} · {día o noche}`. Nunca lleva montos, nombres, deudas, fechas de pagos ni el agente completo. Es una lista de datos con «·», no una frase armada. Datos que se proponen y esperan el sí de Wilmer: iPhone o Android, instalada o en el navegador, idioma y pestaña.
- **El mensaje:** el texto de la persona, una línea en blanco y la línea técnica (si no la quitó). Va a la URL con `encodeURIComponent`, y con `esc()` si alguna vez se muestra.
- **Tope de 1.000 caracteres** (criterio propio, sin fuente), con la sacudida. **La que ya existe no alcanza para este campo:** el cuadro del mensaje es un `<textarea maxlength="1000">`, y el manejador de `beforeinput` solo actúa con `tagName==='INPUT'` (`index.html:2686` en v7.56) y la animación es `input.shake` (l. 308, también en la regla de `prefers-reduced-motion`). Hay que extender las tres cosas a `TEXTAREA` (`textarea.shake` en el CSS y en el bloque de movimiento reducido); si no, el cuadro corta sin sacudir. Mientras se escribe, el borrador vive en una clave aparte de localStorage, fuera del respaldo y fuera de `S`. Se borra al tocar «Abrir WhatsApp» o «Copiar», y con «Borrar todo».
- **No es anónimo:** quien manda ve su WhatsApp abierto y Wilmer ve su nombre y su número. «No hace falta poner montos» lo dice; si la persona escribe uno, lo decidió ella.
- **`APP_V`:** constante nueva con la versión. Una prueba falla si no coincide con `CACHE` de `sw.js`.

**Textos**

| Clave | Español | English |
|---|---|---|
| `fb_door` | Contanos | Tell us |
| `fb_door_sub` | ¿Algo no se entiende? Escribinos. | Something unclear? Write to us. |
| `fb_h` | Contanos | Tell us |
| `fb_q` | ¿Qué no entendiste o qué te costó? ¿En qué pantalla fue? | What didn't make sense, or what was hard? On which screen? |
| `fb_hint` | Con tus palabras. No hace falta poner montos. | In your own words. No need to include amounts. |
| `fb_auto` | Con tu mensaje va esta línea: | This line goes with your message: |
| `fb_auto_off` | Quitar esta línea | Remove this line |
| `fb_wa` | Abrir WhatsApp | Open WhatsApp |
| `fb_copy` | Copiar | Copy |
| `fb_wa_note` | Lo revisás en WhatsApp y lo mandás vos. | You check it in WhatsApp and send it yourself. |
| `fb_copied` | Copiado. Pegalo donde querás. | Copied. Paste it wherever you like. |
| `fb_empty` | Escribí algo primero. | Write something first. |
| `fb_day` | día | day |
| `fb_night` | noche | night |

**Guía (`app/guia.html`).** Se aplica la lista G1–G18 de `docs/investigacion/2026-10-06/beta5/p4-contanos.md` §5, con estas correcciones:
- **G1:** «Tus números se quedan en tu teléfono. Solo sale lo que vos mandás.» Se quita «nadie más los ve».
- **G2:** «Respondé tres preguntas…» pasa a cuatro (U6).
- **G6:** «Si tenés una sola deuda con intereses, este paso no sale.»
- **G7:** «Son 4 pasos» pasa a 5.
- **G16:** sin la línea de «Tu respaldo»: esa fila no va en la beta (U1). Queda «Ajustes → Más» con «Descargar respaldo» y «Borrar todo y empezar de cero».
- **Instalar:** los mismos pasos que U3, y «abrila en Safari» antes de empezar (U3, regla 2).
- **Al pie:** «Si te trabaste, escribile a Wilmer igual.»
- **G18:** solo en español.

**Encuesta (`app/encuesta.html`).** Se aplica la lista E1–E18 de `p4-contanos.md` §6, con estas correcciones:
- **E1:** el enlace que manda Wilmer lleva `?v=`. Sin `?v=`, dice «beta». No sale «alpha 6.15».
- **E2:** se quita «se mandan solas».
- **E3:** se quita el PRO a US$2.99.
- **E9:** se quita la nota «un solo lugar»; «la más cara» sale en unas 24 claves.
- **E7:** cada pregunta nueva entra también a `LABELS`.
- **Recorte (5 minutos):** sin E16 ni la pregunta de facturas. La pregunta `pago` («Cómo me pagan») se queda (U5, «Corrige 6e9 B»). El largo final se mide: una persona que no la escribió la contesta con cronómetro y tarda 5 minutos o menos.
- **E18:** solo en español.

**Plan de pruebas:** se aplican P1–P18 y R1–R6 de `p4-contanos.md` §7 en `PLAN-PRUEBAS-BETA.md` y `PLAN-PRUEBAS-RESUMEN.md`. Además, la l. 279 se corrige como dice U3. Personas: 5 a 8, por lo menos 1 con Android.

**Pruebas que tienen que poder fallar**

| # | Qué comprueba | Se rompe si… |
|---|---|---|
| 1 | La URL armada no contiene montos, el nombre ni el nombre de una deuda, con datos de ejemplo que los tienen. **Verla fallar** con una línea técnica que meta un monto a propósito | la línea técnica lleva cualquier dato fuera de versión, tamaño y día/noche |
| 2 | Con `BETA=false`, la fila no existe. **Se corre sobre lo que va a `main`** | la fila se decide por la dirección y no por la constante |
| 3 | `APP_V` es igual a la versión de `CACHE` en `sw.js` | se sube una versión sin la otra |
| 4 | «Quitar esta línea» saca la línea de la URL | la línea sigue |
| 5 | El borrador sobrevive a recargar, se borra al tocar «Abrir WhatsApp» o «Copiar», y «Borrar todo» lo borra | el borrador queda en el teléfono |
| 6 | El tope de 1.000 caracteres corta y sacude **el `textarea`**: escribir y pegar 1.001 caracteres deja 1.000 y le pone la clase `shake` (con la animación activa; con reducir movimiento, sin animación pero igual corta). En la misma corrida, el control: un `input` con `maxlength` de la app (por ejemplo `hName`) sigue sacudiéndose | no hay tope, o el manejador y el CSS siguen siendo solo de `input` (el cuadro corta sin sacudir) |
| 7 | La fila y la hoja de «Contanos» caben a 320/360/390 px con Ajustes a pantalla completa (v7.57), de día y de noche, **en español y en inglés** (ESTADO §7b, 5 oct; `margenestest` y `botonestest` hoy miden solo en español) | la fila queda fuera de pantalla, o un texto se sale solo en inglés |
| 8 | Paridad ES/EN, incluidas `fb_day` y `fb_night` | falta una clave en inglés |
| 9 | Encuesta: ninguna pregunta nueva queda fuera de `LABELS`; no aparecen «alpha», «US$2.99» ni «se mandan solas»; `pago` sigue; el número es el mismo que el de la app | una pregunta no está en `LABELS`, o los dos números difieren |
| 10 | Guía: no aparecen «nadie más los ve» ni «Son 4 pasos» ni «tres preguntas» | quedan |
| 11 | Encuesta: una persona que no la escribió la contesta y tarda 5 minutos o menos | tarda más |
| 12 | **En el iPhone de Wilmer y en el Android del ensayo,** con la app instalada desde la URL de beta: ¿abre WhatsApp? ¿se vuelve a la app? | solo la hace una persona |

**No comprobado:** `whatsapp://` y `wa.me` desde la app instalada en iPhone y en Android; los 5 minutos de la encuesta; el tope de 1.000 caracteres; que la fila quepa a 320 px con Ajustes a pantalla completa (v7.57 todavía no existe).

---

#### U5 · Ingreso sin día de pago fijo

**Decidido (Wilmer, 6 oct):** «el barbero gana diario y es su propio jefe» (6l T7). Por eso se construye la variante **por día**. En la pregunta del ingreso aparece el enlace «¿Te entra por día o por semana?» y la misma opción está en Ajustes.

**Corrige 6e9 B (l. 513 y 529):**
- Hay **dos modos**: «un día fijo del mes» (como hoy) y «no tengo día fijo». La quincena y la semana con su propio día de pago quedan para después.
- La frase de quincena de Tu plata («Este número es para todo el mes; si te pagan por quincena…») salió en `880eb10` («demasiado texto») y no vuelve.
- La pregunta `pago` de la encuesta se queda (U4).
- `mathcheck.py` **no cambia**: el motor no usa salario ni frecuencia. El modelo independiente que cambia es `rtest.py`.

**Datos**
- **`S.salary` sigue siendo lo del mes** y es la única fuente del monto.
- **`S.payEvery`:** `'free'` = sin día fijo; `'fixed'` o ausente = día fijo, como hoy. Va en `SH_KEYS`, en `dataSig()` y se borra con «Borrar todo». `okShared` y `okFile` aceptan que falte o un texto `/^[a-z_]{1,20}$/`; un valor desconocido se lee como día fijo.
- **Volver a «Un día fijo» (`pay_fixed`) guarda `payEvery:'fixed'`; nunca borra la clave.** Si la borrara, el otro teléfono la leería como «falta» y la excepción de `NEW_KEYS` (abajo) lo dejaría en `'free'` para siempre. El valor `'fixed'` es el que viaja y gana.
- **`S.workDays`:** entero de 1 a 7, los días que trabaja a la semana. Va en `SH_KEYS`, `dataSig()` y «Borrar todo». `okShared` y `okFile` rechazan lo que no sea un entero de 1 a 7.
- **`S.payday` no se toca:** `normPlan` lo recorta a 1–31, no sirve para guardar el modo.
- **Excepción a «lo borrado gana» (6j, syn-09), solo para las claves de `NEW_KEYS`** (`payEvery` y `workDays`): que el valor remoto falte **no cuenta como borrado** y se queda el local. Sin esto, basta abrir la app vieja para borrar el modo. Para todas las demás claves, lo borrado sigue ganando. El teléfono viejo sigue mostrando «día fijo» hasta que se actualice. Costo conocido: mientras convivan las dos versiones hay subidas de más; no se pierde nada. Con el respaldo escondido (U1), casi no toca a nadie.
- **`dataSig()` cambia una vez.** Agregar `payEvery` y `workDays` a `dataSig()` cambia la firma que ya está guardada en los teléfonos. Por eso, una sola vez: un borrador pausado de Armá tu plan se pierde (`wizOpen` compara la firma guardada en `wizPausa` con la de ahora, `index.html:2144`) y «Datos de ejemplo» pregunta «¿ya cambiaste datos?» aunque no haya cambiado nada, a quien cargó el ejemplo con la versión anterior (compara `S.demoSig`, `index.html:2744`). Se acepta; no hay migración.

**Período en modo libre**
- `paydays()` devuelve el mes del calendario: `last` = día 1 de este mes, `next` = día 1 del siguiente, `days` = días del mes. Es lo mismo que hoy con `payday:1`.
- No cambia la fórmula de `weekAmount()`, `monthParts()` ni el ✓ del ahorro. «Por semana» de quien cobra por mes no cambia (6e9 B, 28 set).
- **Sin evento «Hoy te pagan»** en el calendario (.ics). Como la app no cancela eventos, en modo libre el .ics manda el mismo `UID` del evento de pago con `STATUS:CANCELLED`, para quien ya lo había agregado. Cómo lo toma el Calendario del iPhone: no comprobado.
- **Cambiar de modo** con pagos ya anotados: el período salta, y cada pago cuenta **una sola vez**, en el período que le toca por su fecha **según el modo vigente**. Lo que se espera, con día de pago 24 y hoy 3 de octubre: un pago del 28 de setiembre cuenta en el período de hoy (24 sep–23 oct); al pasar a modo libre el período es octubre y ese pago **sale de «Tu mes»** (el recibo y la tarjeta de Hoy cuando las deudas están en ₡0); al volver a «Un día fijo» **vuelve a contar**. Un pago del 1 al 3 de octubre cuenta en los dos modos. Los pagos no se tocan: siguen en el Historial de pagos, en Deudas y en las horas, con el mismo `total` y la misma fecha. «Tu mes», el recibo y la tarjeta de Hoy dan siempre el mismo número entre sí en cada modo (6l R, W1).
- **Fuera de U5, conocido:** la bienvenida guarda `payday:30` para **todos**. Quien cobra el 15 ve «hasta el 30» hasta que lo cambia en Ajustes. No se arregla aquí.

**Bienvenida**
- **El enlace:** debajo del campo de la pregunta 3 («¿Cuánto te llega al mes?») aparece `ob_h3_door`. Al tocarlo, la misma pantalla cambia a la variante por día, con `ob_h3_back` para volver.
- **La variante pide dos cosas:** `ob_q3d` (lo que le queda en un día) y `ob_q3days` (días a la semana, 1–7), con `ob_h3whint` y `ob_h3dnote`.
- **Cómo se lee lo escrito.** Los dos campos se leen con `num()`, que **no detecta el signo menos** (quita todo lo que no sea dígito o punto, `index.html:2028`; `num('-5')` da 5, corrido en node el 6 oct): «-5» se lee 5, como en todo campo de la app. `ob_q3d` pide mayor que 0, como los demás montos (`onbNext`, `ob_err`). `ob_q3days` se redondea con `Math.round` (las mitades suben, como las horas de U6) y vale de 1 a 7: «6» y «-5» (→ 5) entran, «2,5» entra como 3, «0», vacío y «8» no avanzan. No se agrega un chequeo del signo. **Mecanismo de este spec** (U5 solo decía «entero de 1 a 7»). **Falta el texto del error de los días fuera de 1–7:** `ob_err` habla de montos y `ob_h_err` de horas, y no se inventa uno aquí (ver «No comprobado»).
- **Con 6l M (v7.60, coma de miles al escribir).** M dice «Fuera: tasas, cuotas que faltan, días, horas…» y no dice cómo quedan fuera estos campos. Aquí: el de `ob_q3d` es un monto y **sí** entra a M (usa `onbIn`, como las otras preguntas de monto, para que Enter, el cambio de idioma y el foco ya funcionen). El de `ob_q3days` es otro campo, con id propio (`onbDays`, nombre propuesto: no puede repetir `onbIn` en la misma pantalla), `inputmode="numeric"`, entero de 1 a 7, **sin coma de miles ni teclado decimal**. Para que eso se cumpla, M reconoce sus campos de monto por una **marca explícita en el campo** (por ejemplo un atributo `data-`), no por el id `onbIn`: el campo de horas de U6 también usa `onbIn` y tampoco es un monto. Prueba 12b.
- **Se guarda** `S.salary = round(día × días × 52 ÷ 12)`, `S.workDays = días` y `payEvery:'free'`. `onbData.days` queda para la pregunta de horas (U6).
- **Estado de la variante (solo de la bienvenida, no va en `S`):** `onbData.free` (true si la persona tocó `ob_h3_door`), `onbData.day` (lo que le queda en un día: número finito ≥ 0; 0 = sin responder) y `onbData.days` (entero de 1 a 7; 0 = sin responder). **`days` solo cuenta mientras `free` es true:** `ob_h3_back` apaga `free`, y U6 y el guardado leen `days` solo con `free` (si no, quien volvió al mes vería «Dijiste 6 días» o guardaría `workDays` sin ser por día).
- **Al recargar,** `onbDraft` guarda `free`, `day` y `days` (v7.56 ya guarda `onbData` entero, pero el arranque solo lee `debt`, `pay`, `sal` y `name`: hay que leer también estos tres y validarlos). Al arrancar se aceptan solo: `free` booleano; `day` número finito ≥ 0; `days` entero de 1 a 7. Todo lo demás cuenta como 0 o falso, sin «NaN» ni caída. Con `free` verdadero, vuelve a la pregunta del ingreso **en la variante**, con lo que había escrito.
- **«Borrar todo» reinicia** `onbData.free`, `onbData.day` y `onbData.days` (a `false`, 0 y 0), junto a lo que ya reinicia (`debt`, `pay`, `sal`, `name`, y las horas de U6), y quita `S.payEvery` y `S.workDays` (`sample()` no los trae). Si no, quien borra todo y vuelve a empezar encuentra la variante abierta con sus números de antes, y recargar ahí la restaura: el mismo error del 5 oct (estado de sesión que sobrevive a «Borrar todo»).
- **Quien cobra por semana** (asalariado) pone su semana ÷ días. Es un costo conocido: se mide en la beta.
- **La revelación** (horas = deuda ÷ (salario ÷ horas del mes), U6) usa ese mes.
- **Lo flojo, a propósito.** Se pide lo de un día flojo, como el «mes flojo» que ya tiene la app (`ob_h3note`, `sal_hint`): la hora vale menos y la deuda pesa más horas. Las fuentes leídas (YNAB, CFPB) usan una base normal o apenas debajo del promedio, no la floja. «Flojo × 52 ÷ 12» da menos que un mes flojo real, porque un mes rara vez tiene solo días flojos.
- **La pista del local** es «si tenés negocio». Falta la respuesta del barbero a «¿Pagás la Caja por tu cuenta?» (y a «¿Pagás el local o el sillón?»): si dice que sí, `ob_h3whint` pasa a «Si tenés negocio, lo que te queda después del local, los materiales y la Caja.» / «If you run a business, what's left after your space, supplies and social security.» No agrega clave.
- **Al recargar** en esa pantalla, sigue en esa pantalla.

**Ajustes**
- **La fila «Día de pago»** muestra «No tengo día fijo» (`pay_none`) cuando el modo es libre.
- **La hoja del día de pago** usa el `.seg` que ya existe (idioma, tema), con `pay_fixed` y `pay_none`. El campo del día solo sale con `pay_fixed`.
- **Al elegir `pay_none` sin `S.workDays`**, se abre la hoja del ingreso con `f_salary_d` y `f_workdays` vacíos. Si se cierra sin llenarlos, el modo queda como estaba.
- **La hoja del ingreso en modo libre** pide `f_salary_d` y `f_workdays`, muestra `round(mes × 12 ÷ 52 ÷ días)` y, debajo, `sal_eqmonth`. Al guardar, el mes es `round(día × días × 52 ÷ 12)`.
- **Si se abre y se guarda sin tocar, `S.salary` no cambia**, aunque redondear ida y vuelta dé otro número.

**Textos.** Las claves `_nf` salen solo con `payEvery:'free'`; las de hoy quedan igual para los demás. No llevan `_nf` las claves sin uso (`hero_free`, `hero_all_done`, `mn_order_eb`, `until_body`) ni las que v7.57 quite (`r_*`). Antes de construir (v7.62) se revisa esta lista contra v7.61, no contra v7.57: v7.58 reescribe textos (D3) y v7.59 toca `focus_done_b` (W1).

| Clave | Español | English |
|---|---|---|
| `ob_h3_door` | ¿Te entra por día o por semana? | Paid by the day or the week? |
| `ob_h3_back` | Me llega igual cada mes | I get the same every month |
| `ob_q3d` | En un día de trabajo, ¿cuánto te queda para la casa? | On a work day, how much do you keep for home? |
| `ob_q3days` | ¿Cuántos días trabajás a la semana? | How many days a week do you work? |
| `ob_h3whint` | Si tenés negocio, lo que te queda después del local y los materiales. | If you run a business, what's left after your space and supplies. |
| `ob_h3dnote` | Si cambia, poné lo de un día flojo. | If it changes, use a slow day. |
| `f_salary_d` | Lo que te queda en un día | What you keep in a day |
| `f_workdays` | Días que trabajás a la semana | Days you work a week |
| `sal_eqmonth` | Son unos {amount} al mes. | That's about {amount} a month. |
| `pay_fixed` | Un día fijo | A fixed day |
| `pay_none` | No tengo día fijo | No fixed payday |
| `eb_until_nf` | Lo que te queda este mes | What you have left this month |
| `ct_today3_t_nf` | Lo que te queda este mes | What you have left this month |
| `until_left_nf` | Te quedan {amount} este mes | You have {amount} left this month |
| `ct_today3_b_nf` | Es un cálculo: lo que te queda este mes de lo que te entra. Tocá «Ver de dónde sale» para ver la cuenta. | It is an estimate: what you have left this month from what comes in. Tap “See how it adds up” to see the math. |
| `ct_today3n_b_nf` | Anotá lo básico y te decimos cuánto te queda este mes. | Add your essentials and we tell you what you have left this month. |
| `focus_done_b_nf` | {total} en total. Nada más que hacer este mes. | {total} in total. Nothing else to do this month. |
| `sav_lead_nf` | Lo que te queda, tu mes y tu ahorro de emergencia. | What you have left, your month and your emergency savings. |
| `sav_goal_nomo_nf` | Te faltan <strong>{missing}</strong> para el siguiente paso. Cuando te entre plata, apartá lo que puedas. | You need <strong>{missing}</strong> more for the next step. When money comes in, set aside what you can. |
| `tip37_nf` | Apartá el ahorro apenas te entra la plata, antes de gastar. Aunque sea poco. | Set your savings aside as soon as money comes in, before spending. Even a little. |
| `rem_hint_nf` | Agregá a tu calendario un recordatorio para cada deuda (2 días antes y el mismo día, todos los meses). Si cambiás tus deudas, tocalo otra vez. | Add a reminder for each debt to your calendar (2 days before and on the day, every month). If you change your debts, tap it again. |

Nota: `rem_hint` de hoy dice «Agrega…» / «Adds…» porque describe el botón. La clave nueva va en imperativo en los dos idiomas («Agregá» / «Add»), con voseo.

**Pregunta abierta para las personas, no para el código:** el día 2, «Te quedan ₡200,000 este mes» puede sonarle al barbero a plata en la mano, cuando todavía no le entró. Se mide en la beta.

**Pruebas que tienen que poder fallar** (con reloj fijo; amplían `rtest.py`, `v734test.py`, `synctest.py` y `syncfix.py`)

| # | Qué comprueba | Se rompe si… |
|---|---|---|
| 1 | Con `payEvery:'free'`, ninguna pantalla (Hoy, Tu plata, el recorrido) dice «hasta el», «te paguen», «te pagan» ni «día de pago», **ni «until» ni «payday» en inglés**. **«Día de pago» hace falta:** `ct_today3_b` y `ct_today3n_b` dicen «hasta tu día de pago» y ninguna de las otras frases las encuentra en español, así que dos claves `_nf` podrían quedar sin escribir y la prueba pasaría. **El texto se normaliza antes de buscar: `\u00a0` pasa a espacio.** `until_left` se dibuja «hasta\u00a0el\u00a024» con espacios de no corte, y `includes('hasta el')` da falso aunque la frase esté; sin normalizar, el control con `'fixed'` no encuentra «hasta el» donde sí está y quien escribe la prueba no sabe por qué. **Sin contar el consejo del día**: la búsqueda deja afuera `#tipCard` y `#moneyTip`. Los consejos rotan por día (`tipOfDay`, `index.html:1592`; se muestran en Hoy, l. 1582, y en Tu plata, l. 1705) y dos dicen esas palabras sin hablar del día de pago: `tip46` («hasta el 31 de diciembre» / «until December 31») y `tip30` (en inglés, «until the debt is at zero»). Con el reloj en uno de esos días, una búsqueda sobre todo el texto falla sin que haya ningún error, y lo que haría quien construye es reescribir consejos. **Los consejos se revisan aparte:** se corren los 56 días de la rotación; en modo libre, `tip37` sale como `tip37_nf`, y solo `tip30` y `tip46` pueden contener esas palabras (la prueba los nombra y dice por qué). **Control en la misma corrida:** con `payEvery:'fixed'`, esas mismas pantallas sí traen las frases (si no, «no aparece» pasaría solo porque una pantalla no se abrió). Falla con v7.56, donde la bienvenida pone `payday:30` | queda una clave sin versión `_nf`, en español o en inglés, o `tip37` sale sin `_nf`; o la prueba mira también el consejo del día y cae en `tip46` o `tip30` sin error real; o la búsqueda no incluye «día de pago» (una clave `_nf` sin escribir pasa), o no normaliza `\u00a0` (el control con `'fixed'` no encuentra «hasta el» donde sí está) |
| 2 | Con el modo libre y los mismos números, «Por semana», «Te quedan» y «Tu mes» son iguales a los de `payday:1` | `paydays()` no devuelve el mes del calendario |
| 3 | **Control:** «Por semana» de quien cobra por mes, con períodos de 28, 30 y 31 días, es igual a v7.56 | cambia la fórmula de `weekAmount()` |
| 4 | El ✓ del ahorro anotado el día 3 sigue el día 20 en modo libre | el ✓ se corta con el día de pago |
| 5 | Bienvenida con ₡25,000 por día y 6 días: `S.salary` 650000 y `S.workDays` 6; con «No sé» en las horas (173), una deuda de ₡1,000,000 son 266 horas; con 54 horas a la semana (234), 360 | el mes se calcula con 4 o 4,33 semanas |
| 5b | **Cómo se leen los días** (regla de «Cómo se lee lo escrito»), con ₡25,000 por día (`S.salary` y `S.workDays` se miran al terminar la bienvenida): «6» avanza (650000 y 6); «-5» **avanza como 5** (541667 y 5; `num()` ignora el signo); «2,5» avanza como 3 (325000 = 25000 × 3 × 52 ÷ 12, y 3); «0», vacío y «8» no avanzan. En el campo del día, «-25000» entra como 25000 | los días se leen con otra función y «-5» da error o se guarda -5, o se permite 0 u 8 |
| 6 | Ajustes: abrir el ingreso y guardar sin tocar no cambia `S.salary`, con montos que no redondean igual ida y vuelta | se guarda siempre al tocar «Guardar» |
| 7 | En modo libre, el .ics trae el `UID` del evento de pago con `STATUS:CANCELLED` y sin regla de repetición; con día fijo, el evento normal. Falla con v7.56 | el .ics sigue mandando «Hoy te pagan» |
| 8 | Cambiar de modo con pagos anotados (reloj fijo en el 3 de octubre, día de pago 24, las 3 deudas en ₡0, un pago de ₡50,000 el 28 de setiembre y otro de ₡20,000 el 2 de octubre). Con día fijo, «Tu mes», el recibo y la tarjeta de Hoy dicen ₡70,000. Pasar a modo libre: los tres dicen ₡20,000 (el de setiembre sale). Volver a día fijo: ₡70,000. En los tres estados el Historial de pagos lista los dos pagos con el mismo `total` y fecha, `S.payments` no cambia, y ningún pago cuenta dos veces (la suma nunca pasa de ₡70,000) | el pago de setiembre sigue contando en modo libre, un pago cuenta doble, o los pagos se tocan al cambiar de modo |
| 9 | Dos teléfonos (uno con v7.56 y otro con la versión nueva): el nuevo no pierde `payEvery` ni `workDays` después de que el viejo abre la app | falta la regla `NEW_KEYS` |
| 9b | **Volver a día fijo llega al otro teléfono.** Teléfono A (nuevo) en `'free'` sincroniza con B (nuevo); A vuelve a «Un día fijo»: A guarda `payEvery:'fixed'` (la clave no se borra) y B termina en `'fixed'`, no en `'free'`. Con un teléfono viejo en medio, que sube sin `payEvery`, B sigue como estaba | `pay_fixed` borra la clave en vez de guardar `'fixed'` (B se queda en `'free'` para siempre) |
| 10 | **(control)** **Lo borrado gana sigue:** el caso de `syncfix.py` de syn-09 pasa igual; una deuda borrada en un teléfono no vuelve | la excepción de `NEW_KEYS` alcanza a otras claves |
| 11 | `okShared` y `okFile` aceptan `payEvery` ausente, `'free'` y `'fixed'`, y rechazan `payEvery:"<b>x</b>"` y `payEvery:5`. Un valor futuro, como `'week'`, no desconecta y se lee como día fijo. Rechazan `workDays` 0, 8, 2.5 y `"x"` | un valor futuro desconecta, o un `workDays` roto entra |
| 12 | El enlace, la pantalla de la variante y el `.seg` de Ajustes caben a 320/360/390 px, de día y de noche, con el teclado abierto, **en español y en inglés** (ESTADO §7b, 5 oct: el recibo se salía solo en inglés y `botonestest` medía solo en español; `margenestest` y `botonestest` hoy no tienen idioma, así que se corren también en inglés o se mide con una prueba propia) | algo se sale de la pantalla, también si es solo en inglés |
| 12b | **Con M ya construida (v7.60):** escribir `1000` en `ob_q3d` pone la coma de miles («1,000»); escribir `1000` o `1234` en el campo de días no pone coma y su `inputmode` sigue en `numeric` (no pasa a decimal). En la misma corrida, el control: un campo de monto de la bienvenida (la pregunta 2) sí la pone | el formateador de M se engancha por el id `onbIn` o por «estar en la bienvenida» y toca también los campos de días u horas |
| 13 | Paridad ES/EN: las 21 claves de arriba (`ob_h3whint` cuenta una vez) | falta una en inglés |
| 14 | Recargar en la pantalla de la variante deja esa pantalla | recargar saca a la persona de la bienvenida |
| 15 | Elegir `pay_none` sin `S.workDays` abre el ingreso con los dos campos vacíos; cerrar sin llenar deja el modo como estaba | el modo cambia sin los días |
| 16 | **«Borrar todo» y volver a empezar** (igual que la 17 de U6): en la bienvenida tocar `ob_h3_door`, escribir ₡25,000 y 6 días, terminar, «Borrar todo» en Ajustes, llegar a la pregunta del ingreso: se ve la pregunta del mes (no la variante), con los campos vacíos; `S.payEvery` y `S.workDays` ausentes; `onbData.free`, `day` y `days` en `false`, 0 y 0; recargar ahí deja la pregunta del mes. Positivo en la misma corrida: antes de borrar, la variante sí estaba abierta y recargar la conservaba | `reset` no reinicia `free`, `day` ni `days`, o el borrador de la bienvenida los trae de vuelta |
| 17 | **El borrador de la variante se valida al recargar:** con `free:"sí"`, `day:"abc"`, `day:-5`, `day:NaN`, `days:0`, `days:8`, `days:2.5` y `days:{}` en `localStorage`, la app arranca sin caerse ni mostrar «NaN», y cada valor roto cuenta como 0 o falso. Con `free:true`, `day:25000` y `days:6`, vuelve a la variante con esos números | el arranque acepta cualquier valor (un texto como `free`, un `NaN` como `day`) |
| 18 | **`days` sin `free`:** con `free:false` y `days:6` en el borrador, U6 muestra la nota general (`ob_h_note`), no `ob_h_note_dn`, y el guardado no deja `S.workDays` | `days` cuenta aunque la persona volvió al mes (`ob_h3_back`) |

**No comprobado:** con el barbero real (faltan sus respuestas sobre el local y la Caja); cuántas personas cobran por día (el INEC no abrió); que «flojo × 52 ÷ 12» sea una buena base; el .ics cancelado en el Calendario del iPhone; las claves `_nf` contra v7.61 (la versión anterior a v7.62); iPhone. **Sin texto:** el error de los días fuera de 1–7 (ver «Cómo se lee lo escrito»); es un texto nuevo y lo aprueba Wilmer antes de construir.

---

#### U6 · Horas: la última pregunta de la bienvenida, para todos

**Decidido (Wilmer, 6 oct):** preguntar las horas a **todos**, como **última** pregunta de la bienvenida, «de una forma cute o bonita». Eligió la opción B («quedó bello, la opción recomendada definitivamente»): «¿Cómo es tu semana de trabajo?», cuatro tarjetas, «Otro número», «No sé» = 40 horas a la semana (173 al mes) y el reloj de arena arriba.

**Corrige:** 6e (tres preguntas; la revelación con «deuda ÷ (salario ÷ 173)»), 6e2 («No lleva "Paso X de 3"») y 6l A F2 («Se conservan las tres preguntas»). Reemplaza «Horas: 173 al mes, sin pregunta nueva» del borrador de U5.

**Pasos y datos**
- Pasos: 0 bienvenida · 1 nombre · 2–4 plata · **5 horas** · **6 revelación**.
- **Contador:** los pasos de plata dicen «Paso 1 de 4» a «Paso 3 de 4»; la pregunta de horas, «Paso 4 de 4» (`ob_step` con `total:4`; sale el 3 fijo del código). No hay clave nueva.
- `onbData` suma `hw` (horas a la semana; 0 = sin responder), `hwSup` (true si tocó «No sé») y `hwOther` (true si vino de «Otro número»), más la bandera `onbWarnedH`.
- **Sin claves nuevas en `S`:** `S.hours` ya viaja, se firma y se valida (`SH_KEYS`, `dataSig`, `okShared`, `okFile`).
- **«Borrar todo» reinicia `hw`, `hwSup`, `hwOther` y `onbWarnedH`**, junto a `debt`, `pay`, `sal` y `name`, y los tres de la variante por día de U5 (`onbData.free`, `onbData.day` y `onbData.days`). Si no, quien borra todo y vuelve a empezar encuentra la tarjeta de antes, y recargar en el paso 5 salta a la revelación con las horas viejas (el mismo error del 5 oct: estado de sesión que sobrevive a «Borrar todo»).
- **Recarga:** `onbDraft` guarda `hw`, `hwSup` y `hwOther`. Al arrancar solo se aceptan números finitos de 1 a 112 y booleanos. Con `sal>0`, el tope del paso es 5 si `hw` es 0 y 6 si `hw>0`.
- El campo de «Otro número» usa el mismo id `onbIn`: `Enter`, el cambio de idioma y el foco ya funcionan.
- **Con 6l M (v7.60, coma de miles al escribir):** este campo **no es un monto** y M lo deja fuera («Fuera: … días, horas»). Queda con `inputmode="numeric"` como hoy, sin coma de miles ni teclado decimal; sigue leyéndose con `num()` («40», «40 horas», «37,5»). Como usa el id `onbIn`, M no puede reconocer sus campos de monto por ese id: lo hace por una marca explícita en el campo (ver U5, «Con 6l M»). Prueba 10b.
- «Atrás» desde la revelación vuelve al paso 5 con lo contestado. Si venía de «No sé», vuelve sin nada marcado.
- No queda marca de «supuesto» después de la bienvenida: contestar 40 y tocar «No sé» guardan lo mismo (173). La diferencia solo vive en la revelación.

**Cálculo**
1. Lo escrito se lee con `num()` («40», «40 horas», «37,5»). **`num()` no detecta el signo menos:** quita todo lo que no sea dígito o punto (`index.html:2028`), así que «-5» se lee 5 (`num('-5')` da 5, corrido en node el 6 oct) y 5 está en 1–112: es válido. Es lo que hace hoy todo campo de la app (un monto «-5000» entra como 5000, `onbNext` solo pide `x>0`); aquí no se agrega un chequeo del signo. Lo mismo vale en Ajustes (`f_hours_w`).
2. `h = Math.round(x)`; las mitades suben.
3. Válido: `1 ≤ h ≤ 112` (7 días de 16 horas). Vacío o fuera de rango: error en `#onbErr`, foco al campo, no avanza (sin sacudida).
4. `S.hours = Math.round(h × 52 ÷ 12)`. Con `h` entero nunca cae en .5. 40 × 52 ÷ 12 = 173,33: guarda 173, como hoy.
5. «No sé»: `h = 40`, o sea 173.
6. La revelación y el aviso «por hora» usan `salario ÷ S.hours`. `onbFinish` deja de escribir 173 fijo.

| h por semana | Horas al mes | Con ₡650,000 de ingreso: la hora | Deuda de ₡1,000,000 en horas |
|---|---|---|---|
| 20 | 87 | ₡7,471 | 134 h |
| 40 | 173 | ₡3,757 | 266 h |
| 48 | 208 | ₡3,125 | 320 h |
| 54 | 234 | ₡2,778 | 360 h |
| 60 | 260 | ₡2,500 | 400 h |
| 112 | 485 | ₡1,340 | 746 h |

- Ida y vuelta con Ajustes exacta: `round(round(h × 52 ÷ 12) × 12 ÷ 52) = h` para todos los `h` de 1 a 112.
- **Quien trabaja más ve más horas de deuda** (60 h: 400 en vez de 266). Es lo correcto para la idea del producto y puede asustar. La bajada lo cuida y la revelación ya dice «Tu saldo es información».

**La pantalla**
- Atrás · reloj de arena (`art('hourglass')`, el que ya está en la app, 132 px de ancho y 88 px si la pantalla mide menos de 700 px de alto) · «Paso 4 de 4» · `ob_h_q` · `ob_h_lead` · cuadrícula · (campo, solo con «Otro número» abierto) · `#onbErr` · botón principal `ob_see` («Ver mis horas») · botón suave `ob_h_skip`.
- **Cuadrícula** de 2 columnas, separación de 8 px, dentro de un `role="group"` con nombre. Las cuatro tarjetas son botones `.chip` con `aria-pressed`: la cifra grande es `t('hrs',{n})` («20 h») y debajo, la frase chica (0,875 rem). Mínimo 44 px de alto.
- **«Otro número»** es un quinto cuadro que ocupa las dos columnas, del mismo estilo (`aria-pressed`, `aria-expanded`). Al tocarlo desmarca las tarjetas y abre `#onbIn` (`inputmode="numeric"`, vacío, sin pista gris) con `ob_h_label` y la nota. El foco va al campo.
- **Tocar selecciona; no avanza sola.** Un solo botón principal. Siempre hay una tarjeta marcada, o ninguna: nada viene marcado de antemano.
- **Botón principal sin elegir nada:** `ob_h_pick` en `#onbErr`, sin avanzar. Con «Otro número» abierto y el campo vacío o fuera de rango: `ob_h_err`. `Enter` en el campo avanza.
- **«No sé»** guarda 40 h → 173 y salta a la revelación con `ob_reveal_hint_h`. No hay omitir mudo.
- **Recarga:** vuelve con la tarjeta marcada (si `hw` es 20, 40, 48 o 60 y no vino de `hwOther`) o con el campo abierto y su número (si `hwOther`).
- **Quien gana por día (U5):** si `onbData.free` es true y `onbData.days` existe (1 a 7), la nota del campo es `ob_h_note_d1` (1 día) u `ob_h_note_dn` y **reemplaza** a `ob_h_note`: nunca salen dos. Sin días, o con `free` en false (quien volvió al mes con `ob_h3_back`), sale `ob_h_note`. No se pregunta «horas por día».
- **El dibujo:** reloj de arena de la app, de día y de noche, sin peso nuevo. Nada se dibuja con código (regla 8): un dibujo hecho para esta pregunta lo genera el modelo de imágenes.
- **Costo conocido de las tarjetas:** quien toca la más cercana en vez de «Otro número» se equivoca a lo más un 11 % entre 40 y 60 h (con 6 días de 9 horas, 54 h, la tarjeta de 48 muestra 320 h y no 360). Fuera de ese rango, más: 30 h dan 33 % y 80 h dan 25 %.

**Los dos avisos**
- **«Pagás más de lo que te llega»** compara dos respuestas de plata: se queda en el paso 4, donde se puede arreglar. El botón del paso 4 pasa a «Siguiente» (`ob_next`).
- **«Por hora»** necesita las horas: pasa al paso 5 y usa las horas reales, así que su número es el de la revelación. Vale para «Ver mis horas» y para «No sé» (es un guardia contra un cero de menos en el ingreso).
- `onbWarnedH` se apaga cuando cambia la respuesta de horas, el ingreso o el idioma.

**Ajustes:** `f_hours_w` reemplaza a `f_hours`. La fila y la hoja muestran `round(S.hours × 12 ÷ 52)` (173 → 40, 208 → 48, 260 → 60). Guardar: `S.hours = round(round(h) × 52 ÷ 12)`. Vacío o 0 sigue dando 173. Fuera de 1–112: no guarda y el campo se sacude (6l N). **Si se abre y se guarda sin tocar, `S.hours` no cambia** (lo cubre `edited('sHrs')`): 170 se muestra como 39 y se queda en 170.

**Lo que no cambia**
- El motor `simulate`, `mathcheck.py` y `SH_KEYS`.
- La regla de la avalancha («una semana de trabajo, 40 horas») y las metas de horas 8/40/173 siguen en 40 h y 173 h para todos. Se mira en la beta si alguien lo nota.
- No se guarda una marca de «horas supuestas».
- No se dice en pantalla qué cuenta como «horas de trabajo» (almuerzo, viaje). Se ve con el barbero.

**Arrastre**
- `tip11` cambia de texto (misma clave).
- `app/guia.html`, línea 6: «tres preguntas» pasa a cuatro (U4).
- Spec: 6e, 6e2 y 6l A F2 (arriba).
- Pruebas que se rompen y se actualizan a propósito (dicen «Paso 1 de 3», saltan a `onbStep=5` o esperan `onbStep===5` después de «Ver mis horas»). La lista exacta sale de esta búsqueda desde la raíz del repo (a 6 oct, sobre v7.56: 17 archivos, 16 con `onbStep=5` más `nametest`, que dice «Paso 1 de 3»); se repite antes de construir:

  ```
  grep -rlE "onbStep *= *5|onbStep *=== *5|Paso [0-9] de 3|Step [0-9] of 3" --include=*.py pruebas
  ```

  Faltan las que no nombran el paso pero mencionan la revelación, `ob_see` o el 173 (`cambiartest`, `iniciotest`, `tourtest`, `qtest`, `rtest`, `v727test`): se corre toda la suite. Si siguen en verde, la pregunta nueva no entró.

**Textos**

El espacio entre «No» y «sé» («I» «don't» «know» en inglés) es **sin corte** (`\u00a0`) en `ob_h_skip`, `ob_h_err` y `ob_h_pick`. Sin eso, el error se parte «No / sé» en dos renglones. Las tres cadenas llevan el nombre idéntico.

| Clave | Español | English |
|---|---|---|
| `ob_h_q` | ¿Cómo es tu semana de trabajo? | What is your work week like? |
| `ob_h_lead` | Tocá la que más se parezca a la tuya. Con eso medimos tu deuda en horas de tu vida. | Tap the one that looks most like yours. We use this to measure your debt in hours of your life. |
| `ob_h_c20` | 5 días de 4 horas | 5 days of 4 hours |
| `ob_h_c40` | 5 días de 8 horas | 5 days of 8 hours |
| `ob_h_c48` | 6 días de 8 horas | 6 days of 8 hours |
| `ob_h_c60` | 6 días de 10 horas | 6 days of 10 hours |
| `ob_h_other` | Otro número | Another number |
| `ob_h_note` | Un número aproximado sirve. Si trabajás por día, sumá todos tus días: 6 días de 9 horas son 54. | A rough number works. If you work by the day, add up all your days: 6 days of 9 hours make 54. |
| `ob_h_note_d1` | Dijiste 1 día. Sumá sus horas, también las de espera. | You said 1 day. Add up its hours, waiting hours too. |
| `ob_h_note_dn` | Dijiste {days} días. Sumá las horas de todos, también las de espera. | You said {days} days. Add up the hours of all of them, waiting hours too. |
| `ob_h_pick` | Tocá la que más se parezca, o «No sé». | Tap the one that fits best, or “I don't know”. |
| `ob_h_label` | Horas a la semana | Hours a week |
| `ob_h_skip` | No sé | I don't know |
| `ob_h_err` | Poné un número entre 1 y 112, o tocá «No sé». | Enter a number between 1 and 112, or tap “I don't know”. |
| `ob_reveal_hint_h` | Arrancamos con un solo total, una tasa de 20 % al año y 40 horas a la semana. En Deudas podés separar cada deuda con su tasa real, y en Ajustes, lo básico y tus horas. | We start with one total, a 20% yearly rate and 40 hours a week. In Debts you can split each debt with its real rate, and in Settings, your essentials and your hours. |
| `f_hours_w` | Horas que trabajás a la semana | Hours you work a week |
| `ob_warn_pay` (cambia) | Pagás más de lo que te llega. Si está bien, tocá «Siguiente» otra vez. | You pay more than what reaches you. If it is right, tap “Next” again. |
| `ob_warn_low` (cambia) | Con lo que te llega, salen {hourly} por hora de trabajo. Si está bien, tocá otra vez el mismo botón. | With what reaches you, that comes to {hourly} per hour of work. If it is right, tap the same button again. |
| `tip11` (cambia) | Un mes de trabajo de 40 horas por semana tiene unas 173 horas. La app usa las tuyas para medir tu deuda. | A month of 40-hour weeks has about 173 hours of work. The app uses yours to measure your debt. |

- `ob_reveal_hint_h` reemplaza a `ob_reveal_hint` **solo** si tocó «No sé». Es una frase completa, no una línea extra (6l A F1: donde la app usa algo que la persona no dio, lo dice).
- `ob_warn_low` dice «el mismo botón» porque el aviso sale con «Ver mis horas» y con «No sé», y quien tocó «No sé» tiene el campo vacío.
- La cifra de cada tarjeta es `t('hrs',{n:20})` y las demás, la clave que ya existe. Ninguna oración se arma con pedazos.
- Los valores 20/40/48/60 y las frases son lo que se prueba con el barbero y con las 5 a 8 personas. El 48 sale del art. 136 del Código de Trabajo (jornada ordinaria diurna: 8 horas al día y 48 por semana); leído en fuentes secundarias (vLex, SALTRA-UNA, CIJUL-UCR), no en el texto oficial.

**Pruebas que tienen que poder fallar** (todas con reloj fijo y a 320/360/390 px, de día y de noche, donde haya pantalla; las escribe quien no construyó el cambio)

| # | Qué comprueba | Se rompe si… |
|---|---|---|
| 1 | Para cada entero `h` de 1 a 112, `S.hours = round(h × 52 ÷ 12)`; 40 da 173, 48 da 208, 60 da 260. Ida y vuelta con Ajustes exacta para los 112 | se usa 4, 4,33 o `floor`, o 4,345 en vez de 52 ÷ 12 |
| 2 | Revelación con `h = 40` da exactamente el número de hoy (`round(deuda ÷ (sal ÷ 173))`) para varios pares deuda/ingreso; con `h = 60`, 400 h para ₡650,000 y ₡1,000,000 | la revelación sigue dividiendo entre 173 |
| 3 | «No sé» guarda 173 y muestra `ob_reveal_hint_h`; contestar 40 también guarda 173 pero muestra `ob_reveal_hint`. Volver y escribir 50 apaga `hwSup` | la bandera no se limpia, o las dos rutas muestran la misma frase |
| 4 | Rango: vacío, 0, 113, 1000 y «abc» dan error y no avanzan (`S` no se crea); 1, 112, «40 horas», «37,5» (→ 38) y «-5» (→ 5, porque `num()` ignora el signo: cálculo 1) pasan. El «-5» corre junto a los demás: es el control de que el campo se lee con `num()` y no con otra función | el rango queda en 1–100, se permite 0, o el campo se lee con otra función que no sea `num()` («-5» daría error en vez de 5) |
| 5 | Avisos: (a) ingreso menor que el pago avisa en el paso 4 con «Siguiente» y la segunda pulsación pasa; (b) ingreso de ₡120,000 con 40 h no avisa y con 60 h sí (₡462 la hora), y el número del aviso es el de la revelación; (c) volver, cambiar el ingreso y avisar otra vez; (d) el aviso «por hora» sale también con «No sé» y su segunda pulsación pasa con el mismo botón | el «por hora» sigue en el paso 4 con 173 |
| 6 | Recarga: en el paso 5 con 48 vuelve al 5 con 48; en el 6 vuelve a la revelación con 208; con `hw` 0, 113, «abc», `NaN` u objeto en `localStorage` no pasa del 5 | el tope de `onbStep` sigue en 5 (recargar salta a la revelación con 173) |
| 7 | Cambiar de idioma en el paso 5 conserva lo escrito o lo marcado y apaga las dos banderas de aviso | `onb-lang` solo apaga `onbWarned` |
| 8 | Paridad: cada clave nueva existe en ES y EN; los marcadores `{hourly}`, `{days}`, `{n}` son los mismos; `ob_warn_pay` contiene el texto de `ob_next`; `ob_warn_low` no nombra ningún botón; el nombre del botón entre comillas en `ob_h_err` y `ob_h_pick` es igual a `ob_h_skip` en cada idioma, con `\u00a0`; ninguna frase del paso se arma en el código | se cambia «No sé» en el botón y no en el error |
| 9 | Contador: «Paso 1 de 4», «2 de 4», «3 de 4» en los pasos de plata y «Paso 4 de 4» en horas; los archivos que hoy dicen «de 3» se actualizan a propósito | queda el 3 fijo del código |
| 10 | Diseño, **en español y en inglés** (ESTADO §7b, 5 oct: las medidas de diseño corren en los dos idiomas; `margenestest` y `botonestest` hoy miden solo en español, así que se corren también en inglés o se mide con una prueba propia): sin desborde horizontal; botones y tarjetas de al menos 44 px; ningún texto cortado (`scrollWidth ≤ clientWidth`); el botón principal alcanzable al desplazar; las cuatro tarjetas y el cuadro ancho calzan y la frase más larga no se corta | ancho fijo en las tarjetas, o una frase se corta solo en inglés |
| 10b | **Con M ya construida (v7.60):** en «Otro número», escribir `1000` no pone coma de miles y su `inputmode` sigue en `numeric`; «37,5» y «40 horas» siguen entrando (prueba 4). En la misma corrida, el control: el campo de monto de la pregunta 2 sí pone la coma | el formateador de M toca el campo de horas por compartir el id `onbIn` |
| 11 | Con `S.hours = 260`: las horas de Hoy, Deudas y Progreso coinciden con una cuenta aparte; `hoursAdd` y el tarrito usan 260, no 173. `mathcheck.py` sigue verde sin cambios | queda un 173 escrito en alguna pantalla |
| 12 | Ajustes: la fila muestra la semana; abrir y guardar sin tocar deja `S.hours = 170` intacto; escribir 48 guarda 208; vacío guarda 173; 113 no guarda y sacude el campo | se guarda siempre al tocar «Guardar» |
| 13 | Datos: tras `onbFinish`, `Object.keys(S)` es igual a hoy (sin claves nuevas); un archivo con `hours` de 4 a 485 se acepta; los datos de otro teléfono con `hours` 0 siguen rechazados | se agrega una clave sin pasar por `SH_KEYS` y `okShared` |
| 14 | Barbero: con `onbData.free` en true y `days` de 1, de 6 y ausente salen `ob_h_note_d1`, `ob_h_note_dn` y la nota general, y nunca dos a la vez (con la pantalla de U5 real). Con `free` en false y `days` 6, sale la nota general | salen las dos notas, «1 días», o `days` cuenta sin `free` |
| 15 | Ninguna tarjeta viene marcada; marcar una desmarca las demás; `aria-pressed` correcto; el botón sin elegir muestra `ob_h_pick` y no avanza; «Otro número» abre el campo y desmarca las tarjetas; recargar restaura la tarjeta o el campo | viene una marcada de antemano, o dos a la vez |
| 16 | Atrás y gesto de atrás: de la revelación vuelve al paso 5; con «No sé» vuelve sin nada marcado; el historial tiene una entrada por paso | el paso 5 no suma una entrada |
| 17 | **«Borrar todo» y volver a empezar:** contestar 48 (tocar la tarjeta), terminar, «Borrar todo» en Ajustes, llegar a la pregunta de horas: nada marcado, campo vacío, sin aviso; recargar ahí no salta a la revelación. Repetido por la variante por día de U5 (₡25,000 y 6 días, que dejan `onbData.free`, `day` y `days` puestos): después de borrar, la nota de horas es la general y los tres están en `false`, 0 y 0 (el caso propio de U5 es la prueba 16) | `reset` no reinicia `hw`, `hwSup`, `hwOther`, `onbWarnedH`, ni `free`, `day` y `days` |
| 18 | **Con el barbero:** contesta cara a cara «¿cuántas horas trabajás a la semana?» **antes** de ver la pantalla, y se compara con lo que marca; se mide cuánto tarda y si encuentra «Otro número» | solo la hace una persona real |

**No comprobado**
- iPhone, la letra del iPhone (más ancha: una frase de tarjeta podría bajar a dos renglones a 360 o 390 px) y personas. Lo medido es una maqueta en Chromium; el flujo se probó con 33 comprobaciones que fallan si el cálculo o el espacio de «No sé» se rompen. No se probó en la app real.
- A 320 × 568 el botón «Ver mis horas» queda bajo el borde (213 px) y «Más abajo» tapa un renglón. A 390 × 844 entra con 74 px de sobra. Safari con barras: no medido.
- Cómo choca con v7.57 (Ajustes a pantalla completa y la pregunta del ingreso). Se repite la lectura de líneas y la búsqueda de pruebas antes de construir.
- Si las tarjetas se sienten «cute» o de formulario, y si el barbero encuentra «Otro número»: se juzga con él y con la beta.

---

#### U7 · W1–W11: las once «a»

**Decidido (Wilmer, 6 oct):** todas las recomendadas, las «a» de `docs/investigacion/2026-10-05/v756/CIERRE.md` (l. 125–176) («voy a confiarte»). W11 no tiene «a»: se toma lo recomendado en cada uno de sus cinco puntos. Lo que dice cada una, en palabras de la app:

| W | Decidido | Qué se construye o se escribe | Versión |
|---|---|---|---|
| W1 | Con las deudas en ₡0, la tarjeta de Hoy cuenta el período como el recibo y Tu plata: «{total} en total» con lo pagado en el período. Mismo texto de `focus_done_b` (en modo libre, `focus_done_b_nf`). Un solo «mes» en toda la app (6l R6 a) | Código (v7.59: cambia un número) | v7.59 |
| W2 | «Cambiar» de «Pago a deudas», sin deudas con saldo, abre «Historial de pagos», igual que la fila de Tu plata (6l R6 a). Sin texto nuevo | Código | v7.59 |
| W3 | En pantallas bajas el marco del recorrido de Tu plata (paso 2) puede dejar afuera las últimas filas y el total. Queda así | En el spec: en 6l R, «a 360 y 320 px el marco del recorrido puede dejar el total afuera» pasa a «en pantallas bajas (menos de unos 740 px de alto) el marco puede dejar afuera las últimas filas y el total». Sin código | v7.58 (spec) |
| W4 | «Es la más pequeña.» (T7) aplica siempre que la tasa de arriba no es clara, con **2 o más** deudas (antes, 3 o más). Cambia la regla 11 de 6l S. Sin texto nuevo | Código | v7.58 |
| W5 | Empate en la tasa más alta con órdenes distintos: Tu plan dice `plan_aval_tie` (abajo). Hoy dice «la más cara» | Código y texto | v7.58 |
| W6 | Paso 4, cuando la bola de nieve elige por los pagos de este mes una deuda que a la vista es más grande: `wz4_why_small_month` (abajo) | Código y texto | v7.58 |
| W7 | Un préstamo al 0 % es deuda sin intereses: si las demás son compras a cuotas, las horas de Hoy cuentan todo (l16 c: 189 h y ₡820,000). El spec: en 6l S, D9 y «Detalles fijados al construir v7.56», «un préstamo al 0 % cuenta como hoy» pasa a esa frase | Solo el spec (el código ya lo hace) | v7.58 (spec) |
| W8 | «Más abajo» no tapa el título de la tarjeta de Hoy («Todo lo de este mes está pagado»), como ya no tapa los avisos de error. Lo demás del texto de la tarjeta se puede tapar (6l S, D2) | Código | v7.58 |
| W9 | Los montos de ocho cifras en una fila del recibo a 320 px se aceptan: pasa desde unos ₡13 millones por fila. Con ₡20,000,000 en una fila, en español se corre 2 px y en inglés 16 px, dentro de la pantalla | Nada. Queda como límite conocido | — |
| W10 | El recibo a menos de 360 px queda como está tras v7.56: «Cambiar» en columna, «Lo básico (tu cálculo)» en 3 renglones, inglés en columna | Nada | — |
| W11 | De gusto, después de la primera tanda de la beta: «Historial de pagos» sin la segunda raya (`#paysCard .door{border-top:0}`); el renglón chico de Deudas que corta solo en « · »; la fila del ahorro sin monto al mes se queda; `text-wrap:balance` en el título de Hoy; el espacio entre tarjetas se queda | Código chico, sin medir | después de la primera tanda |

**Textos nuevos (W5 y W6; nombres de clave propuestos)**

| Clave | Español | English |
|---|---|---|
| `plan_aval_tie` | Primero {name}, una de las más caras ({apr}% al año). | First {name}, one of the most expensive ({apr}% a year). |
| `wz4_why_small_month` | Con los pagos de este mes, es la más pequeña. | With this month's payments, it is the smallest. |

**Pruebas que tienen que poder fallar** (`pruebas/lista6l/`, corredor `listatest.py`; las escribe quien no construyó)

| # | Qué comprueba | Se rompe si… |
|---|---|---|
| 1 | **W1:** 3 deudas en ₡0, último pago de ₡50,000 el 28 de setiembre, día de pago 24, hoy 3 de octubre: la tarjeta de Hoy dice «₡50,000 en total», el recibo «Pago a deudas −₡50,000» y Tu plata «Tus pagos de este mes · ₡50,000» (los tres, el mismo número). Falla con v7.56, que dice ₡0 | la tarjeta cuenta otro período que el recibo |
| 2 | **W2:** sin deudas con saldo, «Cambiar» de «Pago a deudas» abre «Historial de pagos» y no «Cuánto pago al mes» | abre «Cuánto pago al mes» |
| 3 | **W4:** con 2 deudas, la tarjeta «No la sé» de ₡2,000,000 y el préstamo de ₡2,600,000 con cuota grande: el paso 4 dice «Es la más pequeña.» y no «y también la que cobra más intereses» | solo aplica con 3 o más |
| 4 | **W5:** dos deudas empatadas en 36 % con órdenes distintos: Tu plan dice `plan_aval_tie` y no «la más cara… la que cobra más intereses» | sigue diciendo «la más cara» |
| 5 | **W6:** préstamo de ₡2,400,000 contra tarjeta de ₡2,000,000: el paso 4 dice `wz4_why_small_month` y no «Es la más pequeña…» a secas | queda el texto de antes |
| 6 | **W8:** a 320 px, **en español y en inglés**, con «Todo lo de este mes está pagado» (y su título en inglés), la píldora «Más abajo» no se cruza con el título de la tarjeta durante sus 6,5 s | la píldora tapa el título, también si es solo en inglés |
| 7 | **W7 (control, no hay prueba nueva):** con solo compras a cuotas y un préstamo al 0 %, las horas de Hoy cuentan todo (189 h y ₡820,000). **Ya pasa con v7.56**, porque el código ya lo hace (W7 es solo spec): lo cubre `pruebas/lista6l/l16.py`, caso (c) (docstring l. 5 y la lista de casos); se ve fallar solo con la mutación de la columna siguiente (con ella falla solo el caso c; corrida el 6 oct sobre una copia fuera del repo) | **(control)** la mutación: en la tarjeta de Hoy, `hot=S.debts.some(d=>d.balance>.005&&d.apr>0)` pasa a `hot=S.debts.some(d=>d.balance>.005&&(d.apr>0||d.type==='loan'))` (`index.html:1565` en v7.56): el préstamo al 0 % cuenta como deuda con intereses y las horas dejan afuera las cuotas (23 h y ₡100,000 en vez de 189 h y ₡820,000) |
| 8 | Paridad ES/EN de `plan_aval_tie` y `wz4_why_small_month`, con los mismos marcadores `{name}` y `{apr}` | falta uno en inglés |

**No comprobado:** W3 y W10 **no se ven en el iPhone de Wilmer** (440 pt de ancho; W3 pasa en pantallas de menos de unos 740 px de alto y W10 en menos de 360 px). Se decidieron con capturas de Chromium (`docs/investigacion/2026-10-06/beta5/capturas/w3-recorrido-375x667.png`, `w8-hoy-pagado-320.png`, `w10-recibo-320.png`). W8 y W9 tampoco en iPhone ni en Safari. El español de `plan_aval_tie` y `wz4_why_small_month` sale de `CIERRE.md`; el inglés es propuesta de este spec.

---

#### Orden de construcción (después de v7.57)

Cada versión cierra igual: el spec antes que el código (6l U); un commit por cambio; pruebas escritas por otro agente y vistas fallar; caché arriba (regla 3); la suite completa leída valor por valor; `revisor-iphone` si algo se ve distinto; `revisor-entrega`; y el respaldo de v7.16 restaurado otra vez en esa versión (U1, prueba 5). **Todo pasa por `beta-prueba` antes de `beta`:** primero se sube a `beta-prueba`, Wilmer la ve, y con su sí pasa a `beta`. Las pruebas nuevas entran a la lista de `CLAUDE.md`. Si algo no pasa la revisión, la beta espera: no sale a medias («el beta lo quiero lanzar bien construido»).

| Paso | Qué entra | Necesita |
|---|---|---|
| **Wilmer, ahora** | (1) El cuadro 5508 del BCCR, fila «II semestre 2026», desde su teléfono (U2). (2) Prueba 2 de U3: mandarse el enlace por WhatsApp y tocarlo (¿abre Safari o se queda en WhatsApp?). (3) Las respuestas del barbero sobre el local y la Caja (U5). (4) Los nombres de los botones de iOS al agregar a inicio, con captura (U3) | Su tiempo |
| **Sin Wilmer, ahora** | Pegar 6l U en el spec. Copiar `p13/` al repo. Nota en BITÁCORA (solo se agrega) y corregir `PLAN-PRUEBAS-BETA.md` l. 279 (U3). Pasada en Chromium con agente de Android (U3, prueba 4) | Nada |
| **v7.57** | 6l T (en construcción), y, en dos commits propios, quitar `app/presupuesto.html` de `beta-prueba` (con los dos casos de `v751/v750-1` y `v751/v750-3` que lo abren, que se saltan sin el archivo: U1, cuatro pruebas) y poner el `noindex` en su `netlify.toml` (U1). Va a `beta-prueba`. En el iPhone de Wilmer: 6, 7, 10, la tira de 4, T4c, T4d, instalar, sin internet, subir de versión, atrás, 4G (U1, prueba 7). Con su sí pasa a `beta`, todavía solo para él y **con la fila del respaldo a la vista: en `beta` no se enciende hasta v7.61** (U1) | Su iPhone |
| **v7.58 · Textos** | Lo de 6l S planeado para esta versión (1 hoja, 9, D10, D3, D8, D7 frase, D6, 11/T7, D5). W4, W5, W6 y W8. En el spec: W3 y W7 | Nada |
| **v7.59 · Matemática** | Lo de 6l S (8, pago a medias, D1, D7 fila), W1 y W2, y **U2** con su párrafo «Con 6l S», el saldo de inicio de cualquier mes (no solo el de hoy), `RATE_CAP_HASTA` y el caso nuevo de `mathcheck.py`; las pruebas que usan `pTotal`, `pInt` o `pay-confirm` se ponen al día en el mismo commit (U2, «Pruebas que se rompen») | El cuadro 5508 |
| **v7.60 · M** | Montos con separador de miles mientras se escriben (6l M, ya decidido). Va antes de la beta para que nadie la vea cambiar a la mitad | — |
| **v7.61 · Tu plan** | Tu plan opción 1 (PM14 «a», 12 oct), la fecha quieta (`mathcheck.py` baja el saldo de lo pagado, con modelo independiente) y el empate solo con el ahorro (cierre de v7.60, puntos 6 a 9). El consejo «el mes en que terminás» se le muestra una vez con foto (N60-9). En commits propios: W23, «36%» en el paso 4 (N58-5: paso 4 y Tu plan; los otros esperan O10), W22, y lo de la tanda 2 y el inglés («Decidido el 12 oct (noche)», puntos 11 a 13: pegar sobre «0», el marco del recorrido y «twice a month») | Spec de W22 y W23; N60-9 |
| **v7.62 · No perder datos** | El respaldo no va en la beta (T056) y la copia en archivo sí (T060). **U3** (tarjeta de instalar, tarjeta de copia, `bkAt` y `nudge`, `okFile`) y, de U1, el respaldo escondido **y apagado** con `SW_RESPALDO` (se va también `sy_install`; el motor no sube nada: U1, prueba 4b). En el mismo commit, las 19 pruebas que usan el respaldo encienden `window.HC_RESPALDO=true` (U1, «Pruebas que necesitan el respaldo encendido») | Los pasos de iOS (X4) y la prueba de WhatsApp (X2) |
| **v7.63 · Piel** | Fase 1 del plan de Diseño (P7 a P17). El arte del rediseño (P40) entra en la versión abierta cuando llegue | P1 y P2 del plan de Diseño (spec 6m); el formato de montos (si pasa a «₡1.234.567,89», una de las decisiones de los dólares) |
| **v7.64 · Pantallas** | Fase 1b (P18 a P24); Tu plan opción 1 pasa a la tarjeta nueva (C25); la dona (P39) se mide en el iPhone antes de tocarla | PM2 a PM5, PM7, PM11, PM15, W10, W11, W41 |
| **v7.65 · Textos** | Fase 2 del plan (P25 a P31 y P33; P32 ya está), las cajitas de ¿Y si…? (6m.2 c, Q18), 8f 10 B, 11 B, 13 A y 14 A, lo que la v7.64 dejó (tarrito, stickers, Tu mes, `rem_hint`) y la tarjeta del nombre fuera de Hoy (NOMBRE, 14 oct). C18 contestada con PF6 (12 oct); C19 contestada con 8f 10 B (17 oct). | Spec 6n. Revisión de la matemática en xhigh: R1 a R6 (R7 si 65-P5 es B). |
| **v7.66 · Tu mes** | «Por día» (S1b, P34) y la hoja «Lo que te llega al mes» (H1, con PF5). **Juntas aquí** (Wilmer, 14 oct, 6:21 p. m. CR, «todo lo recomendado» en `docs/tablero/llegar-al-30-2026-10-14.md` de `claude/tablero`; T059): «¿Ya pagaste?» (la pregunta el día de pago, antes v7.68) y las horas (**U6**, antes v7.69) | Spec de S1b; H1; O10; issue 03 del tablero |
| ~~v7.67 · Ingreso sin día fijo~~ | **Sale de la beta** (Wilmer, 14 oct, 6:21 p. m. CR, «todo lo recomendado» en `docs/tablero/llegar-al-30-2026-10-14.md` de `claude/tablero`; T059): U5 y el salario escolar (P35, PM9), salvo que alguna de las 5 a 8 personas gane así; ninguna lo dijo (T062) | — |
| ~~v7.68 · ¿Ya pagaste?~~ | Pasa a la v7.66 (T059) y de ahí a la **v7.67** (Wilmer, 20 oct, 01:56:57Z, «3aB 3bA»: con el día de pago de la bienvenida; 6o.4). La pregunta el día de pago (opción 1 del 6 oct) | — |
| ~~v7.69 · Horas~~ | Pasa a la v7.66 (T059) | — |
| **v7.70 · PRO** | Se queda en la beta (T057). **Un intento en una sola versión**, con lo que la gente necesita ver (anotar un gasto y ver cuánto te queda), «siguiendo el diseño de cajitas», sin trabajo en paralelo (T058, T060). **Dentro de Tu plata, como la maqueta Q** (Wilmer, 15 oct, 06:53Z = 12:53 a. m. CR, tarjeta del hilo de App, «A · Tu plata (la Q)»): la página aparte (`app/presupuesto.html`, 6k) queda para después de la beta. Si no queda bien, una versión más; si tampoco, sale de la beta (T062, lectura de Tablero). PF1 a PF4 y las reglas de la cuenta (propuesta en `docs/propuestas/2026-10-15-pro-reglas.md`, R1–R17, R2b y R10b; Wilmer contestó PRO-1 a PRO-6 el 15 oct entre 06:53Z y 07:01Z: A, A, A, A con «Anotar a mano» abajo, A y B), con modelo independiente | La tarjeta de textos 4b; foto del lugar de «Anotar a mano»; las frases de R10b con gastos («Pasá…», «no alcanza»), con foto. La cuenta de la cajita de R10b ya está aprobada (Wilmer, 15 oct, 07:26Z = 1:26 a. m. CR, tarjeta del hilo de App: «Aprobar»). **Contestado el 20 oct** (tanda PRO 16:28:14Z, cajitas 18:57:34Z, color 21:38:24Z): el bloque es **6q** |
| **v7.72 · Bienvenida viva** | **Entra solo si el arte está aprobado antes del 23 oct; si no, sale de la beta** (Wilmer, 14 oct, 6:21 p. m. CR, «todo lo recomendado» en `docs/tablero/llegar-al-30-2026-10-14.md` de `claude/tablero`; T059). La casa con vecinos, cables, carrito y zaguate; después de U6 (v7.66), que también toca la bienvenida | El arte de Wilmer (T1b, W14 a W16) |
| ~~v7.73 · Dólares~~ | **Sale de la beta** (Wilmer, 14 oct, 6:21 p. m. CR, «todo lo recomendado» en `docs/tablero/llegar-al-30-2026-10-14.md` de `claude/tablero`; T059): X1 y deudas en dólares | — |
| **v7.74 · Lista para la beta** | **U4**: «Contanos», `APP_V`, la guía y la encuesta, el plan de pruebas al día | Todo lo de arriba |
| Cualquier versión | Stickers 09 a 26 (6i, «09 a 26»; `herramientas/integrar_stickers.py`) | Nada: los 26 tienen el visto bueno de Wilmer (15 oct, 22:29:19Z) |
| **Ensayo** | Wilmer, en su iPhone, con la URL final de `beta`, de día y de noche: el recorrido completo como persona nueva; el inglés revisado por una persona (12 oct); `whatsapp://` y `wa.me` desde la app instalada. **Un Android prestado:** abrir desde WhatsApp, instalar y «Contanos» | Su tiempo y un Android |
| **Beta** | 5 a 8 personas. Desde aquí, todo arreglo pasa por `beta-prueba` antes de `beta` | Su sí |

**Rojo de noche y peso (20 oct, tarjetas en el hilo de Diseño; paquete en `docs/investigacion/2026-10-20/rojo-y-peso.md` §3 de `claude/investigacion-finerd`, 5d59b2f):** Wilmer eligió **«A: rojo vivo»** (03:04:04Z; la recomendada era B) y el peso **«Después de beta»** (03:04:09Z). La tarjeta le decía de A: «Rojo vivo en todo: 4,5:1 justo, y 6 avisos rojos de noche pasan a no leerse». El cambio es una línea: en el token de noche, `--red:#F08A82` pasa a `--red:#E32C1E`; el rojo de día (`#B3261E`) no cambia. Queda, medido por Diseño en Chromium: el botón de las 4 confirmaciones 4,52:1 la letra y 3,01:1 contra el panel; de noche `.warn`, `.door.danger`, `.wz-rm` y «Quitar de mi plan» bajan de 5,61 a 3,01:1, `.onb-err` de 6,31 a 3,39:1 y el `.warn` de la vista previa de «Ya pagué» y «Me cayó plata extra» de 4,28 a 2,29:1. La prueba tiene que fallar con la v7.64 (el botón da 2,42:1) y pasar con el cambio: botón de noche ≥ 4,5:1 y nada cambia de día. Entra en la versión abierta que no frene la cadena (v7.65 si las letras ya cerraron, si no la v7.66). El peso no se toca antes de la beta: ni la copia liviana ni sus pruebas.

**Por qué este orden**
- La matemática va antes que lo nuevo (regla 10): el interés y W1/W2 cambian números que la guía y la encuesta van a nombrar.
- M va antes de la beta: cambia cómo se escribe cada monto.
- No perder datos va antes que el ingreso: le toca a todos.
- El ingreso va antes que las horas: la nota del barbero en la pregunta de horas necesita los días.
- «Contanos», la guía y la encuesta van de últimas: describen la app terminada.
- Tu plan y la fecha quieta (v7.61) van antes del rediseño: PM14 «a» (12 oct).
- **Excepción:** los dólares cambian la matemática y van casi de últimos porque son flexibles (alcance de la beta, 12 oct). Si entran, el rediseño se revisa con montos en dólares; el formato de montos se decide antes de la piel (v7.63).

**Antes de pasar cualquier cosa a `main`:** `BETA=false` (U4, prueba 2, sobre lo que va a `main`), mirar Usage en Netlify y revisar el diff de `netlify.toml`: el `noindex` de la beta está en el de `beta-prueba` y `beta` (U1, prueba 6), y no puede viajar a `main` (la página de producción saldría fuera de los buscadores).

**Queda para después de la primera tanda** (al día el 12 oct con el alcance que confirmó Wilmer en el chat Tablero): el respaldo con los paquetes 3–4 y el abogado; la prueba con 5 parejas; la quincena y la semana con su propio día de pago; `payday:30` para todos al salir de la bienvenida; los otros 14 stickers y los de inglés; dominó o bolinchas; la letra del iPhone (W12 «b»); la app nativa; el pen test; cobrar. Ya no están aquí: W11 (entra con el rediseño), «septiembre» (W36 «a»: la app ya lo dice), el presupuesto PRO (entra, PF1–PF6) y la idea de colones y dólares (flexible).

**Fecha que no se mueve:** la tasa «No la sé» se actualiza en enero de 2027. Desde v7.59, una prueba falla sola si pasa la fecha (`RATE_CAP_HASTA`). Si la beta sigue en enero, eso bloquea.

---

#### Lo que no se pregunta más

Decidido por Wilmer el 6 oct; no se vuelve a preguntar:
- **Código de la beta:** sale del prototipo (v7.57 en adelante), sin el presupuesto PRO. **Cambió el 12 oct:** el PRO entra en la beta, rediseñado (PF1–PF6; Wilmer: «Entra»).
- **Respaldo automático:** escondido en la beta; queda la copia en archivo con recordatorio.
- **Bóveda:** por contexto, ya construida en `beta-prueba`; sin variable de Netlify.
- **«Ya pagué» con el interés:** opción A, con `pay_int_over` corregido.
- **No perder datos:** la bienvenida no pide instalar; tarjeta en Hoy y recordatorio de copia cada 30 días.
- **«Contanos»:** fila al final de Ajustes, solo en la beta, abre WhatsApp con el mensaje escrito; el número es el de la encuesta; la línea técnica con «·» se aprobó como lista, no como frase.
- **Guía y encuesta:** solo en español; la encuesta, recortada a 5 minutos.
- **Ingreso sin día fijo:** enlace «¿Te entra por día o por semana?» en la pregunta del ingreso y también en Ajustes; el barbero gana por día.
- **Horas:** a todos, como última pregunta, opción B; «No sé» = 40 h = 173; reloj de arena; «Borrar todo» las reinicia.
- **W1–W11:** todas «a».
- **Sin «Apartá unos ₡X por semana».**

Revisión: tres rondas de revisor independiente; lo que quede se cierra al construir, con pruebas escritas por otro agente.

## 6m. Lenguaje de diseño: la Piel (v7.63)

Aprobado por Wilmer el 17 oct a las 22:05:37Z (4:05 p. m. CR), en la tarjeta de la Piel del hilo de App: «Pegar» («¿Pego en el spec las reglas de la Piel que ya elegiste, para construir la v7.63?»).

Base: `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` (rama Diseño, las palabras de Wilmer) y el plan `docs/investigacion/2026-10-12/plan-maquetas-a-app.md` (P7 a P17, 5b). Aquí va solo lo decidido que entra en la v7.63. Lo de las pantallas (orden de Hoy, Deudas, la dona, la hoja «Ya pagué», Tu plata y Progreso: 6m.1, 6m.4, 6m.5, 6m.14, L32) se pega con la v7.64 y la v7.65, con lo que esté por decidir marcado. Manda sobre 6l cuando choca.

- **6m.2 · La cajita (LENGUAJE 2, 18 y 29).** Una cajita es un botón entero, con «›» arriba a la derecha y sin texto de enlace. Rótulo arriba y número debajo, a 12 px. Van en 2 × 2; debajo de 360 px de ancho, en columna. Blancas en las pestañas, celestes (`--accent-soft`) en las hojas. Dentro de una tarjeta (las dos cajitas de la quincena del PRO, en «Tu mes»): color papel con borde `--hair`, como en la Q (Wilmer, 17 oct, tanda única, «10A»; entra con el PRO). La pieza entra con su primer uso, en la v7.64 (prueba: `pruebas/v763/p16.py`, que hasta entonces falla porque no hay cajitas).
- **6m.3 · Densidad (LENGUAJE 3).** Siempre normal. Con pantalla de menos de 700 px de alto o de 375 de ancho se compacta; se decide al abrir y al girar, no al bajar. Nunca se achica la letra: se quita relleno o las cajitas van en columna. La letra grande espera W12.
- **6m.6 · Arte en las hojas (LENGUAJE 16).** En las hojas, el arte va chico arriba a la derecha y nunca en franja. La franja de las pestañas entra con cada pantalla (v7.64).
- **6m.7 · Rótulos (LENGUAJE 8; L32 3a).** Los de las cajitas van con mayúscula solo en la primera letra (CSS; el diccionario no cambia). «TU PRÓXIMO PAGO» y los rótulos de las tarjetas siguen en mayúscula.
- **6m.8 · Íconos (LENGUAJE 10).** En las filas, solo el «?» de «¿Cómo funciona esta pantalla?». **v7.66.1: ese ícono se quitó (6p.5); las filas no llevan ícono.**
- **6m.9 · Flechitas (LENGUAJE 11 y 29; W8 «a»).** Todas terminan en la misma línea: ancho − 43 px (347 a 390, 277 a 320). La caja de «Cuánto va a cada deuda este mes» pierde borde y relleno. En «Pagos de este mes», la flechita va pegada al nombre de la deuda.
- **6m.10 · Botones (LENGUAJE 15; L32 5c).** «Ya pagué» va en albaricoque en toda la app, igual que «Ya lo pagué» (gasto del año) y «Anotar el pago», con letra `--on-apricot`. Los demás botones principales siguen azules. Los tokens no cambian.
- **6m.11 · «¿Cómo funciona esta pantalla?» (LENGUAJE 13; W9 «a»; L32 15a).** Al final de las cuatro pestañas, con el «?» (**v7.66.1: sin el «?», 6p.5**). Cuando entren la fila del PRO al final de Tu plata (PF1 C) y el consejo «¿Sabías que…?» al final de Hoy (pf4b B), la ayuda queda debajo de ellos. El texto ya existe (`ct_help`).
- **6m.13 · Ajustes, lo de la Piel (LENGUAJE 29; W7 «a»).** Las monedas miden 44 px de ancho. «‹ Atrás» va arriba, también en la pantalla del respaldo (detrás de `SW_RESPALDO`: en la beta no se ve).
- **6m.15 · Barras de avance (LENGUAJE 23).** 18 px de alto en el camino, el ahorro de Tu plata y el álbum. Las del carrusel de Deudas quedan como están hasta PM13. Al volver a dibujar, salen de donde estaban (W22, ya en la v7.61).

Sin texto nuevo. Sin matemática. Pruebas: `pruebas/v763test.py` (un caso por punto, de otro agente, vistas fallar con la v7.62).

## 6m, v7.64 · Las pantallas

Aprobado por Wilmer el 17 oct a las 23:37:13Z (5:37 p. m. CR), en la tarjeta del hilo de App: «Pegar» («¿Pego en el spec las reglas de las pantallas de la v7.64 para construirla?»). Borrador con sus choques, fuentes y «Cómo llegué aquí»: `docs/investigacion/2026-10-17/v764/spec-v764-borrador.md`. Los choques se resuelven como dice ese archivo; lo que cambie algo aprobado vuelve a Wilmer.

### 6m.1 · Hoy (v7.64; P18; 8f 1 a 5)

Reemplaza el «Orden en Hoy» de 6l F (l. 810). Manda sobre 6l A D2-A (l. 761) en dónde van las horas.

- **6m.1 a · Orden (LENGUAJE 1 y 7; 8f 5; PF4 B; Q1 A).** De arriba abajo: la tarjeta del nombre, cuando sale [Q3]; la tarjeta del pago; la tarjeta de instalar o de copia de U3, cuando sale; la fila de plata extra; el aviso de compras a cuotas, cuando sale [Q3]; las cuatro cajitas; la línea de la tasa supuesta, cuando sale; los próximos pasos; el consejo [Q4]; «¿Cómo funciona esta pantalla?».
- **6m.1 b · La tarjeta del pago (LENGUAJE 1).** Arriba, el arte de la ventana en franja, dentro de la tarjeta. Después «TU PRÓXIMO PAGO» (`eb_next`), el monto grande, el nombre y el día, «Ya pagué» (`paid_btn`, albaricoque, 6m.10) y «Ver los {n} pagos del mes» (`focus_list`). Con todo pagado, lo de hoy (`focus_done_t`, `focus_done_b`). Lo que dice y lo que abre no cambia.
- **6m.1 c · Sin bajar (LENGUAJE 7).** El pago y «Ya pagué» se ven enteros sin bajar a 320 × 568, con las áreas seguras del iPhone (47 px arriba, 34 abajo; LENGUAJE, «Cómo se mide»). **Con la tarjeta del nombre arriba (sale con los datos de ejemplo, ver Q3) no cabe: a 320 × 568 el pago entero queda abajo, y ahí se baja** (Wilmer, tarjeta del 19 oct, 16:11:52Z; confirmado con la foto: «Sí, bajar», 21:30:21Z = 10:11 a. m. CR: «Bajar un poco»). Medido el 19 oct: sin la tarjeta, «Ya pagué» termina 9 px antes del límite; con ella, 202 px después. Lo demás puede pedir bajar.
- **6m.1 d · La tarjeta de U3 (8f 5; C16).** Va debajo de la tarjeta del pago, como en la v7.62. Sigue saliendo una a la vez, con sus reglas de U3.
- **6m.1 e · La fila de plata extra (8f 1; D10; PM2).** Dice «Anotar un pago extra» (`extra_door`), como hoy. Va como fila, sin tarjeta y sin ícono (6m.8). Sale cuando hoy sale.
- **6m.1 f · Las cuatro cajitas (LENGUAJE 2; 6m.2).** En 2 × 2; debajo de 360 px, en columna. Blancas. Cada una es un botón entero, con «›» y sin texto de enlace. No hay números nuevos: cada cajita muestra lo que hoy muestra Hoy o la pestaña de donde viene.
  1. **Horas.** Rótulo `eb_hours` («Tu deuda, en horas de trabajo»). Número: las horas de la tarjeta de hoy, con el carrete. Abre «Lo que debés, deuda por deuda» (la hoja de `hours_open`). Sin deudas con saldo, no abre nada, como hoy.
  2. **Hasta tu día de pago (8f 2; D3; PM3).** El rótulo es siempre `eb_until` («Hasta tu día de pago»), no «Hasta que te paguen». Número: lo que te queda (`freeCash()`). Debajo, «hasta el {payday}» [Q2]. Cuando no alcanza, como hoy: el rótulo sigue y el texto es `r_h_short` («No alcanza por {amount}»). Sin lo básico: `until_need_ess`, y abre la hoja de lo básico. Si no, lleva a «Tu mes» en Tu plata, como hoy «Ver de dónde sale».
  3. **Ahorro de emergencia (8f 4; W11 «b»; PM5).** Rótulo `eb_fund`. Número: el ahorro. Con lo básico y ahorro, la línea `sav_months`. Con ₡0, la cajita dice solo ₡0. Abre «Entradas y salidas» (la hoja de `fl_h`) siempre, también con ₡0.
  4. **Cuánto del camino llevás.** Rótulo `eb_way`; número `way_pct`, el mismo de Progreso. Abre su hoja de hoy (la de «Cuánto del camino llevás»), sin cambios.
- **6m.1 g · Lo que sale de Hoy (LENGUAJE 1 y 2; 8f 3).** Se van la tarjeta de horas y la de «Hasta tu día de pago». Con ellas se van «{monto} · a {hourly} la hora de trabajo» (`hours_sub`), la línea de las compras a cuotas (`hours_cuo`), «Horas a casa» (sigue en Progreso) y «Ver de dónde sale» (`until_open`). Las cuentas no cambian (8f 3). Lo que se pierde es la explicación: con una deuda con intereses, las horas de Hoy no cuentan las compras a cuotas y las de Deudas sí (6l D2), y ya no hay línea que lo diga (8f 3).
- **6m.1 h · La tasa supuesta (8f 3; W10; PM4).** De las tres líneas de la tarjeta de horas vuelve solo la tasa supuesta: `apr_note` («Supuse un {rate} % de interés al año. Si sabés tu tasa, cambiala en Deudas.»), en una línea de letra gris debajo de las cajitas, sin tarjeta. Sale solo con el 20 % de la bienvenida, no con «No la sé» [Q5].
- **6m.1 i · Con ₡0 de ahorro (8f 4; W11 «b»).** Al abrir «Entradas y salidas» con ₡0, la hoja dice «Todavía no tenés ahorro de emergencia. Empezá con lo que puedas: cualquier monto cuenta.» (`sav_hero_zero`, ya en la app). En la foto de la tanda (p4-A, maqueta Q) va en lugar de «Todavía no anotaste entradas ni salidas.» (`fl_empty`): es lectura de la foto.
- **6m.1 j · El consejo (PF4 B y Q1 A, 13 oct; 8f 5) [Q4].** El consejo del día sale siempre al final de Hoy, arriba de «¿Cómo funciona esta pantalla?», y sale de Tu plata. Después de «Ya pagué» sale la tarjeta de la taza en su lugar, sin repetir el consejo (maqueta Q, duda 5). «¿Cómo funciona esta pantalla?» queda de último (6m.11).
- **6m.1 k · Recorrido (6e8 C; 6l G).** Siguen las 4 tarjetas de Hoy, una sola vez [Q7]. La 1 ilumina la cajita de horas y la 3 la de «Hasta tu día de pago». El texto de la 3 (`ct_today3_b`) nombra «Ver de dónde sale», que se va: su texto nuevo es [P1].
- **6m.1 l · De noche (LENGUAJE 6; regla 8) [Q17].** La franja usa la ventana de noche que ya existe (con el sol). La ventana con luna entra cuando exista el arte (P40).
- **6m.1 m · «Más abajo» se va de Hoy (Wilmer, 19 oct, 21:31:00Z = 3:31 p. m. CR, tarjeta del hilo de App: «Que se vaya»; la tarjeta decía «Hoy queda sin píldora; la segunda fila de cajitas cortada abajo ya muestra que hay más»).** En Hoy la píldora no sale nunca: con o sin la tarjeta de instalar o de copia, con todo pagado, a cualquier ancho y alto. En las otras pestañas, en la bienvenida, en Armá tu plan y en Ajustes sigue como está (6l S D2, W8, U3 1A). Cambia lo aprobado el 1 oct («"Más abajo" se queda como está») solo en Hoy. Las pruebas que esperaban la píldora en Hoy pasan a esperar que no salga, y su control de que la píldora sigue viva se hace en otra pestaña. Prueba: `v764/q28.py`.

### 6m.2 · La cajita: dónde se usa (añadido; LENGUAJE 2, 18 y 29; P22)

- **6m.2 a · Excepción escrita (C15).** La cajita entera es puerta y su rótulo dice qué es. Es una excepción a «Toda puerta… dice qué hay detrás. Se toca la fila, no la tarjeta entera» (6l A F4, l. 764).
- **6m.2 b · En las pestañas, blancas:** las cuatro de Hoy (6m.1 f) y la de los días en Tu plata. **Las dos del ahorro, dentro de su tarjeta, van en color papel con borde `--hair`** (6m.2, l. 2222; 8e 10 A). Resuelto por 6m.2.
- **6m.2 c · En las hojas, celestes (LENGUAJE 18):** el historial de una deuda, «Entradas y salidas» y ¿Y si…?. Solo con rótulos que ya existen; la que necesite un rótulo nuevo espera a la v7.65 [Q18]. La hoja «Cuánto del camino llevás» no entra en la v7.64: LENGUAJE 18 no la aprueba.
- **6m.2 d · Gasto del año (LENGUAJE 18 y 29).** «Sus datos» va en 2 × 2. «Cambiar» mide 44 px de alto y queda a 6 px de las cajitas.

### 6m.4 · Deudas (v7.64; P19; C25; 8f 7)

- **6m.4 a · Orden (LENGUAJE 4 y 25).** De arriba abajo: el aviso de Armá tu plan, cuando sale; «Debés en total»; «Tus deudas» (carrusel o lista, «Agregar una deuda»); «Tu plan»; «Cuánto va a cada deuda este mes»; «¿Cómo funciona esta pantalla?».
- **6m.4 b · «Debés en total» (LENGUAJE 17).** Lleva arriba el reloj de arena en franja, con un velo lleno donde empieza el texto: el contraste del texto sobre el arte da 4,5:1 o más, de día y de noche. Monto, `debts_hero` y «Ver deuda por deuda» (`tot_open`) como hoy.
- **6m.4 c · Carrusel (LENGUAJE 4).** «Tus deudas» arranca en carrusel: una tarjeta por deuda que no es compra a cuotas, que se desliza de lado sin mover la página. Cada tarjeta: el nombre, el saldo, el día («toca pagar el {day}», `due_day`; en ₡0, `dh_zero`), una barra de 4 px (8f 12) y «{pct}% pagado» (`e3_pct`) [Q1] [Revisión 1]. Tocar la tarjeta abre la hoja de la deuda. Las compras a cuotas, como hoy (6l S D7): con dos o más, la fila «Tus cuotas ›» debajo del carrusel, que abre su hoja; con una, su fila [Q9].
- **6m.4 d · Lista (LENGUAJE 4).** Debajo del carrusel va la fila «Ver todas en lista ›» (`f2_list`) [Q1]; en la lista, «Ver de a una ›» (`f2_one`) vuelve. Sale con dos deudas o más **[sin fuente: es lo que hace la maqueta O]**. Al abrir la pestaña otra vez, arranca en carrusel («que arranque en carrusel», LENGUAJE 4). Las filas, sin ícono (6m.8).
- **6m.4 e · Deslizar para «Ya pagué» (8f 7; C30; PM11) [aparte].** En la lista, deslizar a la izquierda la fila de una deuda con pago pendiente este mes muestra «Ya pagué» (`paid_btn`), en albaricoque (6m.10) [Q21]. Deslizar no anota nada: tocar «Ya pagué» abre la hoja de «Ya pagué» con el monto de ese pago, igual que desde Hoy. Es un atajo: «Ya pagué» sigue en Hoy y en «Pagos de este mes». Con «reducir movimiento», la fila se abre sin animación.
- **6m.4 f · Antes de construirlo en la v7.64 (8f 7).** Se prueba en el iPhone de Wilmer, con la app instalada, que deslizar una fila no dispara el gesto de atrás (6e7 A), sobre todo al cerrarla deslizando a la derecha desde el borde. Va primero a un enlace de Netlify aparte, no a claude.ai ni al enlace que Wilmer usa (regla 12). Cómo se enseña el gesto es [P2]; no se construye la enseñanza hasta su sí.
- **6m.4 g · «Tu plan» y «Cuánto va a cada deuda este mes» en dos tarjetas (LENGUAJE 25; C25; PM14 «a»).** «Tu plan» (`#planCard`) lleva lo que ya tiene en la v7.63, con la opción 1 (`plan_more_to`, `plan_end_about`; cierre de v7.60, punto 9). «Cuánto va a cada deuda este mes» (`plan_split_h`) pasa a su propia tarjeta, con sus filas y su frase. La caja de las filas no lleva borde ni relleno (6m.9; W8 «a»). Sale cuando hoy sale.
- **6m.4 h · Recorrido (6l G; 8e 14).** Los dos consejos de Deudas no cambian (iluminan «Tu plan» y «A cuál le toca primero», o ¿Y si…?).

### 6m.5 · La dona (v7.64, después de medir; P19; LENGUAJE 5, 9 y 22; W41)

- **6m.5 a · Primero se mide (W41; «Orden de construcción», v7.64).** Antes de tocar la dona se mide en el iPhone de Wilmer la animación («se detenía, cargaba lento o a medias») y los % de los pedazos chicos.
- **6m.5 b · El tamaño (LENGUAJE 5).** El aro ocupa cerca del 72 % del ancho, con el total en el centro. Los % van afuera, en tinta, con el color al lado del número, nunca debajo de la letra. Nunca adentro del aro (LENGUAJE 22).
- **6m.5 c · Sin rótulo repetido (LENGUAJE 9).** La hoja «Lo que debés, deuda por deuda» (`tot_title`) pierde «DEBÉS EN TOTAL» (`eb_total`) arriba del título.
- **6m.5 d · «Cambia el centro» (14 oct, D026, A; spec l. 1469–1478) [P3].** Un solo total: sin la fila `tot_total` cuando hay dona; el centro dice el monto, `tot_center` y las horas de todo (`tot_center_h`). Tocar un color resalta ese pedazo y el centro muestra esa deuda (`tot_center_pct`, `tot_center_h`); tocar otra vez, el centro o fuera vuelve al total. Detalle en esas líneas del spec. La versión la decide Wilmer: entra en la v7.64 solo si dice que sí.

### 6m.6 · Arte en franja (añadido; LENGUAJE 1, 16 y 17; L32 1b)

- **6m.6 a.** En la v7.64 llevan franja: la tarjeta del pago en Hoy (la ventana), «Debés en total» en Deudas (el reloj de arena) y «Lo que te queda» en Tu plata (la billetera). El tarrito de Progreso no se recorta. En las hojas, el arte sigue chico arriba a la derecha (6m.6). El código no dibuja: usa el arte que hay (regla 8).

### 6m.13 · Ajustes: la moneda (añadido; v7.64; P24; 8f 9) [aparte]

Se aparta de la aj-2 de N (8 oct, LENGUAJE 20, 26 y 29): Ajustes no pasa a una sola página.

- **6m.13 a · Como hoy (8f 9).** Ajustes queda con sus filas y «Más ›». Sin la hoja «Archivos» y sin el texto nuevo de la aj-2 en Datos de ejemplo.
- **6m.13 b · «Moneda» es una fila (8f 9).** «Moneda ₡ ›» (`set_currency`, con el símbolo elegido a la derecha) va justo encima de «Más», como dijo Wilmer («lo pongamos arriba de más»), con el mismo aspecto que Idioma y Tema [Q15]. Abre su hoja con las cinco monedas (44 px de ancho, 6m.13), `currency_hint` y «Atrás». Elegir una moneda se aplica al tocarla, como hoy en «Más».
- **6m.13 c · «Más» sin la moneda (8f 9).** La hoja «Más» pierde el bloque de la moneda. Su subtítulo `set_more_sub` cambia: «Ejemplos, archivos y recorrido» / «Samples, files and tour» **[texto que cambia · lectura de quien construye en 8f 9; Wilmer la puede corregir]**.
- **6m.13 d · «Contanos» (8f 9; 6l U1, l. 1516; U4).** Va debajo de «Más» cuando entre, en la v7.74. No entra en la v7.64.
- **6m.13 e · El respaldo [Q16].** W19 «a» (al terminar de activarlo, quedás en «Tu respaldo») no entra en la v7.64: el respaldo sigue escondido (U1).

### 6m L32 · Tu plata, «Pagos de este mes» y Progreso (v7.64: la forma)

**Tu plata (P21; L32 1b, 4b y 7c; 8f 8)**

- **L32 1b-a · «Lo que te queda» con franja (L32 1b).** La tarjeta lleva la billetera en franja. Debajo, una cajita blanca: rótulo `eb_until`, número «{n} días» o «1 día» y debajo «hasta el {payday}» [Q1] [Revisión 2]. Abre la hoja del día de pago (`f_payday`, la de Ajustes) [Q21].
- **L32 1b-b · «Por día» no entra en la v7.64 (S1b; «Orden de construcción», v7.66).** **(Reemplazado por 6o.1 en la v7.66: «Por semana» y `mn_week` salen.)** Hasta entonces queda la línea `mn_week` («Por semana: unos {week}…») y el recorrido sigue diciendo «por semana» (`ct_mn1_b`, `ct_mn1n_b`).
- **L32 4b-a · Ahorro (L32 4b; LENGUAJE 23) [Q12].** El monto grande, `sav_months`, la barra de 18 px con sus marcas, y «Agregué» y «Usé» (`sav_add`, `sav_use`) debajo de la barra. Debajo, dos cajitas en color papel con borde `--hair` (6m.2; 8e 10 A): «Siguiente paso ›» (`sav_next_eb`) [Q1] con el monto del siguiente escalón, que abre su hoja con la frase larga (`sav_goal`); y «Entradas y salidas ›» (`fl_open`) con cuántas hay [Revisión 3]. «faltan {amount} · mes» (O1a) es de la v7.65 (8f 13).
- **L32 7c-a · El aguinaldo sale de Tu plata (8f 8; C31) [aparte].** La tarjeta «Tu aguinaldo» se va de Tu plata en la v7.64. Pasa a la hoja «Lo que te llega al mes» de hoy (la de Ajustes, `f_salary`), con su diseño de hoy: debajo del campo y de `sal_hint`, una raya, «Tu aguinaldo» (`agui_t`), `agui_sub`, el campo (`agui_amount`) y la sugerencia (`agui_plan`) cuando hay monto (foto p8-B de la tanda). Sin el arte de las alas [Q14]. El aguinaldo se guarda solo al salir del campo, como hoy; «Guardar» y «Atrás» son del ingreso [Q13]. La cuenta de la sugerencia no cambia.
- **L32 7c-b · El paso «Tu aguinaldo» de Hoy (L32 7c).** Abre esa hoja, con el foco en el campo del aguinaldo (hoy lleva a Tu plata). Sale en las mismas fechas de hoy (noviembre al 20 de diciembre).
- **L32 7c-c · En la v7.66 (8f 8; H1 «A»).** La hoja se rehace con cajitas y «Cambiar». No es de esta versión.

**«Pagos de este mes» (P23; L32 5c; LENGUAJE 29; 8f 6)**

- **L32 5c-a · Una fila por deuda (L32 5c).** A la izquierda el nombre, con la flechita pegada (6m.9), y debajo «toca pagar el {day}» (`due_on`) o «pagado el {day}» (`paid_on`). A la derecha, el monto (lo que falta, si se pagó a medias) y el estado.
- **L32 5c-b · Elegir y pagar (L32 5c).** Tocar la fila la elige: borde `--accent` y fondo `--accent-soft`. Al abrir viene elegida la primera pendiente [Q21]. La flechita es un botón aparte de 44 × 44 y abre la hoja de la deuda. Un solo «Ya pagué», albaricoque (6m.10), anota la elegida con su monto [Revisión 3]. Las filas pagadas no se eligen.
- **L32 5c-c · Se quedan (L32 5c).** El dibujo del calendario, «Recordármelos en el calendario» (`rem_btn`) y su línea (`rem_hint`, la de hoy hasta la v7.65).
- **L32 5c-d · El estado (8f 6; C20; PM7) [Q1, Q10].** Pendiente: «Por pagar» (`mp_to_pay`). Pagada a medias: «Faltan {amount}» / «{amount} to go» **[nuevo · aprobado: 8f 6; entra en la v7.64]**. Pagada: «✓» (con «pagado el {day}» a la izquierda).
- **L32 5c-e · Lector de pantalla.** El botón que elige la fila y la flechita llevan su nombre para el lector [P1].

**Progreso (P20; L32 12b, 13b, 14b; O3c; O10; 6l S 4)**

- **L32 12b-a · La barra en la fila (L32 12b; LENGUAJE 23).** La barra de 18 px va dentro de la fila «Cuánto del camino llevás › {pct}%» (`eb_way`, `way_pct`), debajo del texto. Abre su hoja como hoy. La frase nueva del tarrito es de la v7.65 (P28).
- **L32 13b-a · La tira de stickers se desliza (O3c; 6l S 4, l. 1026–1028; C21).** Los 26, en el orden aprobado: primero los ganados, después los que siguen y al final las sorpresas sin ganar, que se ven como en el álbum (sin nombre ni avance). Al abrir se ve lo mismo que hoy (el último ganado y los dos que siguen), sin animación. El sticker que cae, cae en la cajita que se ve. La página no se mueve de lado.
- **L32 13b-b · El cuarto asoma 10 px (O10 «A», 13 oct; PM15; 6l S 4).** Los stickers quedan del tamaño de hoy (tres a la vista). El cuarto asoma 10 px: la tira usa el margen de la tarjeta (22 px menos los 12 px entre stickers). A 340 px o menos el espacio entre stickers ya era 8 px (12 oct, noche, punto 18), así que ahí asoma 14 px; `achtest` lo mide así. Si en el iPhone no se nota, se vuelve a preguntar (la B de esa tarjeta: 8 px entre stickers).
- **L32 13b-c · Debajo de cada sticker (C8).** En la v7.64 sigue lo de hoy («{have} de {need} h», `ach_prog_h`, `ach_prog_m`). Lo que falta, en minúscula, es de la v7.65 (P28).
- **L32 14b-a · Deshacer al final (L32 14b).** «Deshacer el último pago» (`undo_pay`) sale de arriba de la tarjeta de pagos y va al final, como fila, con la misma confirmación. Sin sticker en los pagos (Wilmer lo quitó de la 14b de la página).
- **L32 14b-b · Recorrido (6e8 C; L32 14b).** El paso 2 de Progreso sigue iluminando «Deshacer el último pago», ahora en su lugar nuevo.

### Pruebas de la v7.64

Cada prueba la escribe otro agente desde este texto y se la ve fallar con la v7.63 (regla 12). Se corren a 320, 360, 390 y 440 px, de día y de noche, en español y en inglés, y con la letra angosta (`FONTCONFIG_FILE=$PWD/letra-angosta.conf`). La suite se lee valor por valor. Caché `homecoming-v7.64` (regla 3).

- **Hoy:** el orden de 6m.1 a; las cuatro cajitas con los mismos números que la v7.63 (horas, lo que te queda, ahorro, % del camino) con los ejemplos de Ajustes; cada cajita abre lo que dice 6m.1 f; «Hasta tu día de pago» no cambia de rótulo cuando no alcanza; con ₡0 la cajita dice ₡0 y la hoja la frase; «Anotar un pago extra»; la tasa supuesta solo con el 20 %; el consejo arriba de «¿Cómo funciona…?» y no en Tu plata; «sin bajar» a 320 × 568 con áreas seguras, sin la tarjeta del nombre (con ella se baja, 6m.1 c); la tarjeta de U3 debajo del pago. `pruebas/v763/p16.py` tiene que pasar. Al día: `hoytest`, `journey`, `tourtest`, `botonestest`, `margenestest`, `v727test`, `v729test`, `listatest` (l01, l32), `v758test`, `v759test`, `v760test`, `v762test`.
- **Deudas:** el orden de 6m.4 a; carrusel por defecto, «Ver todas en lista» y vuelta; deslizar muestra «Ya pagué» solo con pago pendiente y anota lo mismo que desde Hoy; con «reducir movimiento», sin animación; contraste del texto sobre la franja ≥ 4,5:1; dos tarjetas. Al día: `anillotest`, `v758test`, `v759test`, `v760b`, `lista6l` (l06, l08, l09, l12, l24, l26), `etiquetadtest`, `flechatest`, `tourtest`, `zoomtest`, `cuotastest`.
- **«Pagos de este mes»:** elegir, la flechita aparte, un solo «Ya pagué» con el monto de la elegida, la pagada a medias con «Faltan {amount}» y lo que falta. Al día: `v759test` (P6), `listatest`, `ntest`, `qtest`, `v751/en-03-t1.py`.
- **Tu plata:** sin la tarjeta del aguinaldo ni el consejo; la hoja «Lo que te llega al mes» con el aguinaldo y la misma sugerencia que la v7.63 con los mismos datos; el paso «Tu aguinaldo» abre esa hoja con el foco en el campo; la cajita de los días abre la hoja del día de pago; las cajitas del ahorro en papel con `--hair`. Al día: `rtest`, `v734test`, `paso3test`, `qtest`, `hoytest`, `tourtest`, `v760test`, `v751` (r2-08: el aguinaldo cada año).
- **Progreso:** 26 stickers en el orden de 6l S 4, al abrir los tres de hoy a la vista, el cuarto asomando 10 px a 390, el sticker que cae a la vista, la página no se mueve de lado; «Deshacer» al final con su confirmación. Al día: `achtest`, `stktest`, `v725test`, `v727test`, `v729test`, `lista6l/l10.py`, `tourtest`, `wiztest`.
- **Ajustes:** la fila «Moneda» justo encima de «Más», su hoja, el cambio de símbolo, `set_more_sub` nuevo en los dos idiomas; «Más» sin la moneda. Al día: `tuitest` (u03, u04), `qtest`, `nametest`, `journey`, `margenestest`, `botonestest`, `v760test`, `seguridadtest`, `synctest`.
- **Siempre:** `esc()` en todo nombre de deuda nuevo en pantalla (carrusel, lista, filas); sin `(?<`; sin colores nuevos en `:root`; letra de 14 px o más y toques de 44 × 44 o más; paridad ES/EN (`invariantes.py`); `mathcheck.py` igual.
- **No comprobado en iPhone:** el deslizar contra el gesto de atrás, la franja con la letra de Apple, el carrusel con el dedo. Lo mira Wilmer en el enlace de Netlify aparte.

### Textos de la v7.64

**Ya existen (sin cambio):** `eb_next`, `paid_btn`, `focus_list`, `focus_list_paid`, `focus_list_paid1`, `focus_done_t`, `focus_done_b`, `extra_door`, `eb_hours`, `eb_until`, `r_h_short`, `until_need_ess`, `eb_fund`, `sav_months`, `sav_hero_zero`, `fl_h`, `fl_open`, `fl_now`, `eb_way`, `way_pct`, `apr_note`, `ct_help`, `tip_eb`, `tip_eb_s`, `tip_eb_v`, `eb_total`, `tot_center`, `debts_hero`, `tot_open`, `tot_title`, `your_debts`, `add_debt`, `due_day`, `cuo_row`, `cuo_done`, `cuo_group`, `cuo_next`, `cuo_eb`, `dh_zero`, `plan_h`, `plan_split_h`, `plan_more_to`, `plan_end_about`, `this_month`, `due_on`, `paid_on`, `rem_btn`, `rem_hint`, `mn_left_eb`, `mn_week`, `sav_add`, `sav_use`, `sav_goal`, `goal_w`, `goal_1`, `goal_2`, `goal_3`, `goal_done`, `f_salary`, `f_payday`, `sal_hint`, `agui_t`, `agui_sub`, `agui_amount`, `agui_plan`, `st_agui_t`, `st_agui_b`, `save`, `ob_back`, `milestones`, `album_door`, `ach_count`, `ach_prog_h`, `ach_prog_m`, `history`, `undo_pay`, `pays_all`, `set_currency`, `currency_hint`, `set_more`, `set_lang`, `set_theme`, `tour_done`, y los de U3.

**Cambia:**

| Clave | Español | Inglés | Fuente |
|---|---|---|---|
| `set_more_sub` | Ejemplos, archivos y recorrido | Samples, files and tour | 8f 9 (lectura de quien construye; Wilmer la puede corregir) |

**Nuevos y aprobados que entran en la v7.64:**

| Clave propuesta | Español | Inglés | Fuente · dónde |
|---|---|---|---|
| `mp_left` | Faltan {amount} | {amount} to go | 8f 6 (inglés de 13b) · «Pagos de este mes» |
| `f2_list` | Ver todas en lista | See all as a list | 8f 14, adelantado [Q1] · Deudas |
| `f2_one` | Ver de a una | See one at a time | 8f 14 [Q1] · Deudas |
| `e3_pct` | {pct}% pagado | {pct}% paid | 8f 14 [Q1] · carrusel |
| `days_n` / `days_one` | {n} días · 1 día | {n} days · 1 day | 8f 14 [Q1] · cajita de Tu plata |
| `until_day` | hasta el {payday} | until the {payday} | 8f 14 [Q1] · cajitas de Hoy y Tu plata |
| `mp_to_pay` | Por pagar | To pay | 8f 14 [Q1] · «Pagos de este mes» |
| `mn_paid_nm` | Pagadas {n} de {m} | Paid {n} of {m} | 8f 14 [Q1] · queda en el diccionario; lo usa la fila de deudas de «Tu mes» cuando entren sus estados (v7.65, P26) |
| `sav_next_eb` | Siguiente paso | Next step | 8f 14 [Q1] · cajita del ahorro |

**Nuevos aprobados que entran solo con [P3] (la dona del 14 oct, D026):**

| Clave | Español | Inglés |
|---|---|---|
| `tot_center_h` | {hours} h de trabajo | {hours} h of work |
| `tot_center_pct` | {pct} de lo que debés | {pct} of what you owe |

**Nuevos aprobados por Wilmer el 17 oct («Sí a los tres», 23:33:34Z); la frase del deslizar falta escribirla y se le muestra con foto:**

| Clave | Español | Inglés | Por qué hace falta |
|---|---|---|---|
| `ct_today3_b` (cambia) | Es un cálculo: lo que te queda hasta tu día de pago. | It is an estimate: what you have left until your payday. | «Ver de dónde sale» se va |
| `mp_pick_row` | Elegir {name} para anotar el pago | Choose {name} to record the payment | lector de pantalla |
| `mp_open_debt` | Abrir {name} | Open {name} | lector de pantalla |
| `sw_hint` | Deslizá una deuda para anotar su pago. | Swipe a debt to record its payment. | P2. **Decidido: Wilmer eligió «A» en la tarjeta (19 oct, 14:18:40Z = 8:18 a. m. CR)** |

`agui_h` («TU AGUINALDO») deja de usarse en la hoja (choque 21). Ningún texto entra con prefijo `px_` (plan §1, punto 4). El inglés lo revisa Marco una vez, al final (libro, ING).

### Para la revisión de la matemática

La v7.64 no cambia `simulate`, `freeCash()`, `paydays()` ni `monthPayments()`. Lo que muestra un número nuevo o en otro lugar:

- **Revisión 1 · «{pct}% pagado» de cada deuda (carrusel).** Número nuevo en pantalla: capital pagado de sus pagos anotados ÷ (eso + saldo). La maqueta lo calcula de dos formas: en el carrusel hacia abajo y con tope de 99 % mientras queda saldo; en la barrita de la lista, sin redondear. Tiene que haber una sola cuenta. Casos que pide revisar: pagos de la bienvenida asignados, deudas quitadas, saldo cambiado a mano en «Cambiar», plata extra, compra a cuotas.
- **Revisión 2 · Los días hasta tu día de pago (Tu plata).** Cuenta nueva de fechas: desde hoy hasta `paydays().next`, con mínimo 1. Revisar el mismo día de pago, fin de mes (31 en un mes de 30) y febrero.
- **Revisión 3 · Mismos números en otro lugar** (prueba de igualdad con la v7.63, no cuenta nueva):
  - las cuatro cajitas de Hoy;
  - la sugerencia del aguinaldo en su hoja nueva;
  - el «Ya pagué» que sale al deslizar;
  - el «Ya pagué» único de «Pagos de este mes»: el monto de la elegida es el de su fila (`monthPayments()`), y en una pagada a medias es lo que falta, igual que el botón de cada fila en la v7.63;
  - el monto de «Siguiente paso»: el escalón que sigue redondeado hacia arriba (`Math.ceil`, como la línea de la v7.63 y la maqueta);
  - el número de «Entradas y salidas ›»: cuántas entradas y salidas anotadas hay (`fundLog().length`); no cuenta «Lo que ya tenías» (`fl_start`). La cajita sale con alguna anotada o con ahorro mayor que 0, como hoy el botón.

---

**Decidido por quien construye (corregible por Wilmer):**

Wilmer puede cambiar cualquiera; si no dice nada, se construye así.

- **Q1 · Se adelantan a la v7.64 los textos aprobados en 8f 14** que estas pantallas necesitan: «Ver todas en lista», «Ver de a una», «{pct}% pagado», «{n} días» / «1 día», «hasta el {payday}», «Por pagar», «Pagadas {n} de {m}» y «Siguiente paso». Ya están aprobados tal cual; sin ellos, el carrusel, la lista y las cajitas de Tu plata no se pueden construir.
- **Q2 · La línea bajo el número de «Hasta tu día de pago» en Hoy** dice «hasta el {payday}», el mismo texto de Tu plata.
- **Q3 · La tarjeta del nombre y el aviso de compras a cuotas quedan donde están hoy:** el nombre arriba del pago; las cuotas debajo de la fila de plata extra, antes de las cajitas. Quitar la tarjeta del nombre de Hoy (NOMBRE, choque 25) no es de esta versión. Con los datos de ejemplo sale; con ella, a 320 × 568, el pago queda abajo y se baja (Wilmer, tarjeta del 19 oct, 16:11:52Z = 10:11 a. m. CR: «Bajar un poco»); ver 6m.1 c.
- **Q4 · El consejo pasa ya en la v7.64 a «siempre, al final de Hoy»** (PF4 B, Q1 A) y sale de Tu plata. Hoy se rehace igual, y el orden de 8f 5 ya lo pone ahí.
- **Q5 · La tasa supuesta sale solo con el 20 % de la bienvenida,** como dice 8f 3. Con «No la sé» ya está el paso «Revisá una tasa».
- **Q7 · El recorrido de Hoy sigue con 4 tarjetas** (v7.29). Que baje a 3, como proponen las investigaciones del tour, se anota para probarlo con las 5 personas de la beta.
- **Q9 · Las compras a cuotas, como hoy (6l S D7):** fuera del carrusel; con dos o más, la fila «Tus cuotas ›»; con una, su fila.
- **Q10 · Una fila pagada en «Pagos de este mes»** dice «pagado el {day}» y «✓», que ya existen. «Pagado ✓» de la maqueta no entra.
- **Q12 · El ahorro con dos cajitas (4b) entra en la v7.64,** con «Siguiente paso» y la frase larga en su hoja; O1a entra en la v7.65.
- **Q13 · El aguinaldo se guarda como hoy:** solo, al salir del campo. «Guardar» y «Atrás» son del ingreso.
- **Q14 · La parte del aguinaldo va sin el arte de las alas,** como la foto p8-B y 6m.6.
- **Q15 · «Moneda» va justo encima de «Más»,** literal, como lo dijo Wilmer, aunque vuelva «Tu respaldo».
- **Q16 · W19 «a» no entra en la v7.64;** va con el respaldo, después de la beta.
- **Q17 · De noche, la franja de Hoy usa la ventana de noche que ya existe** (con el sol) hasta que llegue la de la luna.
- **Q18 · Las hojas con cajitas (historial, «Entradas y salidas», ¿Y si…?) cambian de forma solo con rótulos que ya existen;** la hoja del camino no entra (LENGUAJE 18 no la aprueba).
- **Q19 · El paso 1 del recorrido de Tu plata ilumina «Lo que te queda» y su cajita juntas.**
- **Q20 · La franja grande al pagar (Q-PAGUE «B», 14 oct) no entra en la v7.64;** lleva su propio spec.
- **Q21 · Tres detalles de la maqueta:** al abrir «Pagos de este mes» viene elegida la primera pendiente; deslizar en la lista solo muestra «Ya pagué» en una deuda con pago pendiente este mes; la cajita de los días de Tu plata abre la hoja del día de pago (`f_payday`).

(Q6, Q8 y Q11 pasaron a preguntas: P1 y P2. Los números no se renumeran.)

---

**Decidido por Wilmer el 17 oct (tarde):**

- **P1 · APROBADO (Wilmer, 17 oct, 23:33:34Z = 5:33 p. m. CR, tarjeta del hilo de App: «Sí a los tres»). ¿Aprobás estos textos nuevos?** (1) La tarjeta 3 del recorrido de Hoy: «Es un cálculo: lo que te queda hasta tu día de pago.» / «It is an estimate: what you have left until your payday.» (la de hoy nombra «Ver de dónde sale», que se va). (2) Los dos del lector de pantalla: «Elegir {name} para anotar el pago» / «Choose {name} to record the payment» y «Abrir {name}» / «Open {name}». Recomiendo: **sí a los tres**.
- **P2 · DECIDIDO (Wilmer, 17 oct, 23:34:26Z = 5:34 p. m. CR, hilo de App: «deslizar, no lo metamos en el tour y sí dejémoslo en la aplicación, pero no lo metamos»; leído como la opción «En la lista», que él puede corregir). ¿Cómo se enseña el deslizar?** Recomiendo lo de `/mnt/project-files/app/tour-investigacion/recomendacion.md`: **una pista en el lugar**, no en el tour de Hoy ni con video. **Ojo: se aparta de lo que pediste** («que incluyamos en el tutorial o en el tour»). La primera vez que abrís la lista con una deuda pendiente, y no el mismo día de los consejos de Deudas: la fila de verdad se corre sola unos 44 px, muestra «Ya pagué» y vuelve (menos de 2 s), con una frase corta (texto nuevo, te la muestro con foto) y «Listo» (`tour_done`). Sale una vez; nunca más si ya deslizaste. «Ver el recorrido otra vez» la vuelve a mostrar. Con «reducir movimiento», la fila quieta y abierta; con lector de pantalla, sin demo. El botón no va rojo.
- **P3 · APROBADO (Wilmer, 17 oct, 23:33:49Z = 5:33 p. m. CR, tarjeta del hilo de App: «En la v7.64»). ¿La dona del 14 oct («Cambia el centro», D026) entra en la v7.64?** Un solo total, pedazos que se tocan, `tot_center_h` y `tot_center_pct`. Recomiendo: **sí**, junto con 6m.5, para no tocar la dona dos veces. Antes se mide en tu iPhone (6m.5 a) y la letra del centro a 320 px.

## 6n, v7.65 · Textos

**v7.65.1 (20 oct).** 6n.4 a–b, 6n.5 b–h y 6n.6 no entraron en la v7.65 (015aad1); entran en la v7.65.1. Los commits adf3b80 y 0f130d9 dicen que eso «espera» porque es [Revisión R2] o [Revisión R3]: no era así. Lo marcado [Revisión R…] se construye, sin cuentas nuevas (los números salen de las mismas funciones que en la v7.64), y después lo mira la revisión de la matemática en xhigh; lo que no se construye es lo marcado [aparte]. Wilmer aprobó esos textos (L32 2c, 12b y 13b; O4 «c»; W13 «a»; 8f 13 A y 14 A). Lo que la v7.65.1 tuvo que decidir sin fuente está en 65-Q19 a 65-Q22. Los commits viejos no se cambian.

**Decidido por Wilmer el 20 oct de 2026, 01:56:57Z (19 oct, 7:56 p. m. en Costa Rica), en el hilo de Diseño: «1A 2A 3A 4A 5A»** (tanda del 19 oct, https://claude.ai/artifact/RP1qV32fdU9GYcPEbghquG). Son las cinco recomendadas:

- **65-P1 · A.** En «Ya pagué», F3 («Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa.»; en compras a cuotas, `pay_hint_cuo`) va afuera, siempre, en su línea debajo de las cajitas (`pOver`). La línea de los intereses (U2) va adentro de «Cambiar intereses o fecha». Cuando el pago no alcanza para los intereses, en ese lugar sale «Este pago no alcanza…» y F3 no sale (6n.10 f, g y h, con la A).
- **65-P2 · A.** ¿Y si…? con la cajita nueva «Más intereses» (`wi_more_int`) cuando suben; «El mes en que terminás todo no cambia.» en vez de «0 meses»; sin cajita de intereses cuando dan ₡0 (tabla T5 del borrador).
- **65-P3 · A.** Entran los seis textos nuevos: `rem_hint`, `wi_extra_how`, `apr_note` (Hoy) y las tres frases unidas de ¿Y si…? (`wi_c_paid1_next`, `wi_c_paidn_next`, `wi_c_all_fund`) (6n.11 c y 6n.12).
- **65-P4 · A.** El paso 2 con la cajita «Tus pagos · {mins} · al mes, ya está contado» (`wz2_counted`) y la pregunta corta `wz2_h`; se borran `wz2_fact`, `wz2_fact_one_card` y `wz2_fact_one_loan` (6n.9 f). Ya no es [aparte] de 6e9 A: Wilmer lo eligió.
- **65-P5 · A.** «El máximo legal» no se toca en la v7.65. En diciembre, propuesta con el tope nuevo del BCCR y fotos, antes de que cambie (6n.14). La v7.65 solo quita el espacio del % (6n.2).

Lo marcado [aparte] sigue sin construirse. Lo que dice [Revisión R…] se construye sin cuentas nuevas (los números salen de lo mismo que en la v7.64) y lo mira la revisión de la matemática en xhigh, aparte, antes de mostrarle nada a Wilmer.

> Aprobado por Wilmer el ___ (hora CR), en ___: «___».
>
> Base: el plan de Diseño `docs/investigacion/2026-10-12/plan-maquetas-a-app.md` (Fase 2, P25 a P33), `LENGUAJE.md` (las palabras de Wilmer), `DECISIONES.md`, las maquetas O y Q y lo que la v7.64 dejó para la v7.65. Cambian textos, la hoja «Ya pagué» y las cajitas de ¿Y si…?. La matemática no cambia; lo que muestran «Ya pagué», ¿Y si…?, Tu mes, el ahorro y los stickers se revisa en xhigh aparte (R1 a R7).

### 6n.1 · Cómo entra un texto de las maquetas (plan §1.4; regla 7)

- **a.** Ninguna clave `px_` entra al diccionario. El texto aprobado reemplaza al de la clave de la app que ya existe.
- **b.** Si una clave vieja ya no se usa en ningún lado, se borra en el mismo commit (en los dos idiomas). Antes de borrar, una búsqueda en el código.
- **c.** Ninguna clave vacía. Si la maqueta deja un texto vacío (`px_dh_left`), la línea se quita del código [65-Q7].
- **d.** Español e inglés en el mismo commit, 1:1 (la prueba de paridad lo mira).
- **e.** Nada de frases armadas con pedazos. Donde la maqueta pega dos frases (`px_wi_paid1` + «␠» + `px_wi_spill`), la app usa una clave con la frase entera (6n.11 c).
- **f.** Los nombres de deudas que van dentro de un texto (`{name}`, `{names}`, `{next}`) pasan por `esc()` (regla 6).
- **g.** El inglés entra como lo dejó la maqueta (EN para ver). Marco lo revisa al final (T004).

### 6n.2 · «36%» sin espacio (P31; N58-5 «b»; O10 A)

- **a.** En español, el porcentaje va pegado al número: «36%», «20% al año», «36,48%». [aprobado: N58-5, Wilmer: «b — 36% es lo que habíamos decidido, no sé por que el porcentaje tiene ese espacio»; O10 A, 13 oct, tarjeta `dis-o10-36`: «sin espacio en todos».]
  - 4 nov 2026 (hilo de narrativa, Wilmer: «pegalo se ve feo»): se confirma también para la app. La v7.98 ya cumple (en el diccionario solo «Tasa anual %», que no lleva número, tiene espacio). Una prueba nueva, `pruebas/v798/pct.py` (de otro agente), mira el texto que se ve en las cuatro pestañas, las hojas, Armá tu plan, la guía y la encuesta, en español y en inglés, y falla si un número va seguido de un espacio (normal, U+00A0 o U+202F) y «%». No cambia ningún texto.
- **b.** Son **13 claves** en la v7.64 (el plan dice 19; medí 13, porque algunas cambiaron después): `apr_note`, `demo_cards_b`, `demo_cuotas_b`, `demo_house_b`, `ob_reveal_hint`, `pay_int_est_assumed`, `pay_int_est_card`, `pay_int_est_guess`, `pay_int_est_loan`, `st_rate_b`, `tip05`, `tip23`, `wz_rate_unknown_h`. En inglés ya no hay ninguna.
- **c.** Cuenta cualquier espacio antes del «%»: el normal, U+00A0 y U+202F.
- **d.** `f_apr` («Tasa anual %») es un rótulo sin número: se queda.
- **e.** `tip23` lleva «₡100 000» y «₡3 000» con espacios. Pasan a «₡100,000» y «₡3,000». [aprobado: T024, Wilmer 12 oct: «los números siempre con comas»; T024 pide además que App avise a Tablero si ve un lugar sin comas: aviso pendiente, lo manda el chat de App.]
- **f.** Cuatro de esas claves son de U2 (6 oct) y una es de 6l A F1: cambia solo el espacio, nada más de la frase.

### 6n.3 · «Lo de más, a tus deudas» (P30; O6 «c»; 8f 11 B)

- **a.** `f_budget`, en la hoja «Cuánto pago al mes» (`shBudget()`): «Lo de más, al mes» pasa a **«Lo de más, a tus deudas»**. [aprobado: O6 «c», 9 oct.]
- **b.** En inglés, **«Extra, toward your debts»**. [aprobado: 8f 11 B, 17 oct: excepción a 6l F solo para este rótulo.] En el resto de la app el inglés sigue diciendo «what you add on top» [65-Q12].

### 6n.4 · Tu mes: el estado de cada salida (P26; L32 2c; O4 «c»; maqueta O, l. 873–874)

En «Cuando te pagan, en este orden» (`moneyTop()`), cada fila tiene un nombre arriba, una línea chica abajo y el monto a la derecha. Como en la maqueta O, **el estado va en la línea chica**, en lugar de lo que dice hoy. El monto no cambia.

- **a. Fila de deudas.** La línea chica dice:
  - **«Pagadas este mes ✓»** (`mn_o_debts_done`) cuando `debtsDone` es verdadero, como hoy;
  - si no, con pagos del mes en la lista: **«Pagadas {n} de {m}»** (`mn_paid_nm`) cuando al menos una fila está pagada, y **«Por pagar»** (`mp_to_pay`) cuando ninguna;
  - sin pagos del mes en la lista, «Al mes, en total» (`wz5_row_total`), como hoy;
  - sin ninguna deuda con saldo (`!live`: en `monthParts()`, `live = S.debts.some(d => d.balance > .005)`; 6l R, R6 a), «Tus pagos de este mes» (`mn_o_debts_s`) o «Pagadas este mes ✓», como hoy. Ahí no hay «Por pagar» ni «Pagadas {n} de {m}».
- **b. Qué cuenta.** {m} son las filas de `monthPayments()`. {n} son las que tienen pago (`x.paid`): la parte del mes cubierta entera. Una fila con un pago a medias no cuenta. Las deudas quitadas que tuvieron un pago este mes entran en {n} y en {m}, como ya entran en la lista. Con solo pagos a medias, la línea dice «Por pagar». **[Revisión R2]**
- **c. `debtsDone` no cambia.** Hoy es: todas las filas pagadas **y** lo pagado suma al menos el pago al mes (`S.budget`). Cada fila ya lleva su parte del pago al mes entero, lo de más incluido, así que casi siempre «todas pagadas» trae el ✓. Puede salir «Pagadas 3 de 3» sin ✓ en dos casos raros: una deuda que quedó en ₡0 con menos de su parte (la fila queda pagada y pide 0), o cuando un pago de antes ya cubrió el mes y las demás piden solo lo que se cobra (`D1`, modo «covered»). La maqueta lo deja así. X29. **[Desde la v7.82.1 (6y.1, K003 A) esto deja de pasar: «Tus deudas» suma lo que piden las filas, y sin deudas con saldo el ✓ sale siempre.]**
- **d. Fila del ahorro.** El nombre (`mn_o_fund`) pasa de «Apartá tu ahorro de emergencia» a **«Ahorro de emergencia»**. [aprobado: L32 2c: «cambiemos el texto de aparta y mejor que sea solo Ahorro de emergencia»; EN para ver (LENGUAJE 32: «falta su inglés»).] La línea chica dice **«Apartado ✓»** (`mn_o_fund_done`, ya existe) cuando se apartó lo del mes desde el último pago, y **«Por apartar»** (clave nueva `mn_o_fund_to`) [aprobado: O4 «c»] mientras no. Con un apartado a medias, «Por apartar» [65-Q8]. Con ahorro al mes 0, como hoy: «Apartado ✓» con cualquier monto apartado; el monto dice «lo que puedas».
- **e. [aparte] de 6l R (R5, «sí», 3 oct).** «Al mes, en total» deja de verse en cuanto hay pagos del mes en la lista. La fila sigue abriendo «Pagos de este mes». Lo miden `rtest.py` r07 y r20. X30.
- **f. [aparte] de 6l R (R4).** «En otra cuenta o en un bolsillo de tu banco» (`mn_o_fund_s`) deja de verse en la fila del ahorro, y se borra si no queda otro uso. X30.

### 6n.5 · La cajita «Siguiente paso» del ahorro (P27; L32 4b; O1 «a»; W3 «a»; 8f 13 A; maqueta O, l. 913–922)

- **a.** El rótulo («Siguiente paso») y el **monto grande no cambian**: es el monto del paso, `money(Math.ceil(paso))`, como hoy (en la foto p13, «₡2,400,000»). [aprobado: 8f 13 A, 17 oct, sobre la foto p13.]
- **b.** Debajo del monto va lo que falta y el mes: **«faltan {amount} · {month}»** (`sav_miss_when`) [aprobado: 8f 13 A]. Cuando no cabe en una línea, va en dos renglones y sin «·»: arriba «faltan {amount}», abajo el mes (la misma clave, partida en el «␠·␠», como la maqueta). Se decide al pintar y al cambiar el ancho [65-Q13].
- **c.** Ojo con los anchos: debajo de 360 px las cajitas van en columna y son más anchas. Por eso **a 320 cabe en una línea y a 440 va en dos** (pie de la foto p13-A: «a 320 px (ahí cabe, así que va en una línea; a 440, dos renglones)»).
- **d.** Sin mes (ahorro al mes en 0, o más de 50 años: la rama `sav_goal_nomo`), la línea dice solo **«faltan {amount}»** (`sav_miss`) [aprobado: 8f 14 A].
- **e.** {amount} es `Math.ceil(paso − ahorro)` y {month} es el mes de `{when}` de `sav_goal`, en el formato corto de la app (6n.5 f). **[Revisión R3]**
- **f.** El mes corto es el de `months_abbr`: «ago. 2027», «sept. 2027» [65-Q15]. **[aparte] de O1a** (9 oct, para esta cajita: «sin punto», «ago 2027»). X13.
- **g.** La frase larga (`sav_goal`) se queda en la hoja que abre la cajita.
- **h.** Con el ahorro en el último paso, la cajita sigue como hoy, sin «faltan».
- **i.** La hoja «Agregué» (`shFund('add')`) lleva debajo del título **«Cualquier monto cuenta.»** (clave nueva `sh_fund_add_sub`) [aprobado: W3 «a», 10 oct; EN para ver]. La de «Usé» se acorta a «Para eso está.» (anexo A, `sh_fund_use_sub`).

### 6n.6 · Lo que falta, en Progreso (P28; L32 12b y 13b; W13 «a»; 8f 14 A; maqueta O, l. 1205–1221)

- **a. El tarrito** dice **«Faltan {n} h para {name}.»** y, con 1, **«Falta 1 h para {name}.»** (claves nuevas `jar_left` y `jar_left_one`) [aprobado: 8f 14 A; L32 12b: «una frase con lo que falta y la barra en la fila»]. Reemplazan a `jar_l` + `jar_sub` / `jar_sub_one`, que se borran. {n} es el `left` de `jarState()`.
- **b. La tira de stickers** de Progreso (`stkCardHTML()`, solo ahí) lleva debajo del nombre de cada sticker que sigue lo que falta, en minúscula [aprobado: L32 13b: «lo que falta, en minúscula»; 8f 14 A; meses: W13 «a»]. Una clave por caso:
  - al día (meses seguidos): «falta 1 mes» / «faltan {n} meses» (`ach_miss_mo_one`, `ach_miss_mo`);
  - ahorro (1, 2 y 3 meses de lo básico): «faltan {amount}» (`ach_miss_amt`);
  - horas: «falta 1 h» / «faltan {n} h» (`ach_miss_h_one`, `ach_miss_h`);
  - los demás con avance (pagos extra): «falta 1 pago» / «faltan {n} pagos» (`ach_miss_pay_one`, `ach_miss_pay`).
- **c. Cómo se cuenta.** Para meses, horas y pagos: lo que falta = meta − lo que llevás, de `prog()`, hacia arriba (`Math.ceil`); el singular sale solo con 1, y con 0 o menos no hay línea. **[Revisión R4]**
- **d. El ahorro es una cuenta nueva.** El sticker de ahorro cuenta meses (`fundMonths()`), pero su línea dice plata: `Math.ceil(N × lo básico − ahorro)`, con N = 1, 2 o 3, como la maqueta. Sin lo básico anotado, no hay línea. Cuando el siguiente paso de 6n.5 es el mismo mes, los dos montos tienen que dar lo mismo. **[Revisión R3]**
- **e. Sin línea:** los grupos sin avance (arranque, libre, sorpresa), los stickers secretos (la maqueta no les pone) y el sticker que es la misma meta del tarrito (ya lo dice el tarrito; plan P28).
- **f. No cambian:** el álbum, la hoja de cada sticker y Hoy siguen diciendo lo que llevás («{have} de {need} h», `ach_prog_h`) [65-Q10; plan C8]. La maqueta solo cambia la tira.

### 6n.7 · «Qué podés mover ›» (P29; L32 6b; 8f 14 A; maqueta O, l. 878 y 893)

- **a.** Cuando no alcanza («No alcanza por», `mn_short`), debajo de ese total, en Tu mes, va una fila-puerta **«Qué podés mover ›»** (`mv_h`) [aprobado: 8f 14 A].
- **b.** Abre una hoja con tres puertas [aprobado: L32 6b: «6b tres puertas»; textos: 8f 14 A]:
  - **«Bajar el ahorro al mes»** (`mv_fund`): abre **Ajustes en el campo del ahorro al mes** (`sFund`), como la maqueta;
  - **«Bajar lo de más»** (`mv_budget`): abre «Cuánto pago al mes»;
  - **«Revisar lo básico»** (`mv_ess`): abre lo básico.
  Siempre las tres, aunque el ahorro o lo de más estén en 0 [65-Q9]. X16.
- **c.** La hoja termina con **«Si ni así alcanza, hablá con quien te prestó antes de atrasarte.»** (`mv_talk`). Es la segunda frase de `r_short_b` (6l T6), entera; la tanda dice que ya está aprobada («que ya está en la app»).
- **d. [aparte] de 6l T6.** Se va el consejo corto de arriba: `r_short_b` deja de mostrarse en `#mnShortTip` y se borra. Lo quita la maqueta O (la 6b que eligió Wilmer), pero L32 6b solo dice «tres puertas».
- **e.** «No alcanza por» y el monto no cambian. Sin cuenta nueva.

### 6n.8 · «Esta deuda ya está en cero.» (P32; W2 «b»)

- **a.** Ya se cumple en la v7.64: un renglón en la lista y en el carrusel a 320, 360, 390 y 440 px, español e inglés, con las dos letras (medido en Chromium; no comprobado en iPhone). No se construye nada. X23.
- **b.** Queda una prueba de regresión, que no puede fallar con la v7.64 (se dice así).

### 6n.9 · Menos texto (P25; LENGUAJE 19)

- **a.** Las hojas, la bienvenida de hoy y Armá tu plan llevan los textos reducidos de las maquetas. [aprobado: LENGUAJE 19: «los textos reducidos todos queda super».] Son **59 claves** (anexo A) y **7 del paso 4** (6n.9 g).
- **b.** «¿Cuál me conviene?» se queda igual. [aprobado: LENGUAJE 19: «la de cual me conviene no necesita cambios».]
- **c.** La bienvenida es «la de hoy» (LENGUAJE 29). El nombre se sigue preguntando ahí con el texto de siempre, «¿Cómo te gustaría que te llame?» y `ob_name_hint` [aprobado: NOMBRE, Wilmer 13 oct, 11:27 p. m.: «correcto, quiero probar en bienvenida»]. `px_ob_name_q` y `px_ob_name_hint` no entran. La tarjeta del nombre sale de Hoy (6n.15).
- **d.** Se quitan dos líneas que la maqueta deja vacías [65-Q7]: en la hoja de la deuda, «Hoy todavía debés {balance}.» (`dh_left`; el saldo sigue en «Sus datos», `dv_balance`) y el rótulo de arriba, «Tu deuda» (`dv_eb`).
- **e.** `st_ess_b` la usan los próximos pasos y la hoja de lo básico. Solo la hoja cambia: clave nueva `ess_sheet_b` («Casa, comida, pasajes, recibos, salud, estudio y cuido. Con eso sabemos cuánto te queda.»). Los próximos pasos siguen con `st_ess_b` [65-Q6].
- **f. El paso 2 de Armá tu plan** [65-P4]. Hoy dice primero `wz2_fact` («Tus pagos suman **{mins}** al mes. Eso ya está contado.»; con una deuda, `wz2_fact_one_card` «Tu mínimo es…» o `wz2_fact_one_loan` «Tu cuota es…») y después `wz2_h` con el {mins} otra vez. La maqueta O cambia la frase por una cajita con los mínimos: rótulo «Tus pagos» (`wz5_row_mins`; con una sola deuda, «Tu mínimo» `row_mins_card` o «Tu cuota» `row_mins_loan`), el monto y, debajo, **«al mes, ya está contado»** (clave nueva `wz2_counted`; EN «a month, already counted», para ver). La pregunta pierde el «{mins}»: «¿Cuánto más podés pagar cada mes?». Es diseño nuevo (una cajita) y **[aparte] de 6e9 A** (28 sep), que aprobó «además de esos {mins}». Con la A de 65-P4 se borran `wz2_fact`, `wz2_fact_one_card` y `wz2_fact_one_loan` (solo se usan ahí, `index.html` l. 2808); la cajita usa los rótulos que ya existen: **`wz5_row_mins`** «Tus pagos», y con una sola deuda `row_mins_card` «Tu mínimo» o `row_mins_loan` «Tu cuota». No existe una clave `row_mins` sola: es el prefijo que `payKey()` completa. Va `wz5_row_mins` porque es la regla del recibo del paso 5 (`wSum`, `index.html` l. 2868) y de «Tu plan»: el paso 2 y el paso 5 llaman igual al mismo monto, y así lo hace la maqueta O. Con la C, se quedan las tres frases y solo `wz2_h` pierde el {mins}. Con la B, nada cambia.
- **g. El paso 4** (`wz4_why_*`). La maqueta acorta 8 de las 47 frases; una ya es igual a la de hoy (`wz4_why_equal`). Entran las otras 7 (tabla T1b). Las 40 que la maqueta no tocó (las de la v7.58, «de las que anotaste», W4–W6 y «solo el ahorro» de la v7.60) siguen como hoy: no hay texto reducido aprobado para ellas. **Ojo:** de esas 40, 21 son el mismo caso que una de las 7 en otra situación (`_onb`, con deudas «de las que anotaste»; `_cuo` y `_cuo_onb`, con compras a cuotas). Por ejemplo, `wz4_why_aval` se acorta y `wz4_why_aval_onb` («Es la que cobra más intereses de las que anotaste…») no. La misma pantalla dice el mismo caso corto o largo según los datos. Va como nota con foto en la tanda.
- **h.** `wz5_change` («Podés cambiarlo en Deudas.») se queda como hoy [65-Q11].
- **i.** Ningún texto de 6n.9 toca números, salvo `f_total` y `sh_pay_sub`, que son de la hoja «Ya pagué» (6n.10).

### 6n.10 · La hoja «Ya pagué» yp-3 (P33; LENGUAJE 21 y 24; W4 «c»; PF6; 8f 10 B; maqueta Q, l. 385–406)

[aprobado: LENGUAJE 24: «yp-3 es la que me gusta».] De arriba abajo:

- **a. Arriba:** el nombre de la deuda, el rótulo **«Total pagado»** (`f_total`) y el monto grande (`pTotal`).
- **b. Debajo del monto, los avisos:** `pay_bad` («Los intereses y las pólizas no pueden ser más que el pago.») y el aviso de «debe» (`overMsg`, «Zapatos debe ₡100,000.»). La maqueta Q tiene el lugar (`pWarn`) pero no el aviso de «debe»; aquí van los dos [65-Q4]. X6.
- **c. Dos cajitas:** **«Bajó la deuda»** (`dh_principal`) y **«Horas a casa»** (`dh_hours`). En columna debajo de 360 (foto p13-A, 6m.3). Reemplazan la línea `pay_preview` (`#pPrev`).
- **d. Los números de las cajitas:** lo que baja = el mínimo entre (total − intereses − pólizas) y el saldo; las horas = `hoursAdd()` de eso. Con pólizas, las del campo, que arranca con `insLeft()` (8e.4), no con `d.ins` como la maqueta [65-Q2]. **[Revisión R1]** X4.
- **e. Cuando intereses más pólizas pasan del pago** (lo que baja daría negativo): las dos cajitas dicen «—», sale `pay_bad` debajo del monto, y «Anotar el pago» no anota (como hoy, `invariantes.py` i8).
- **f. La línea de debajo de las cajitas.** «Este pago no alcanza…» (`pay_int_over`) va a la vista, en su propia línea debajo de las cajitas (`pOver`), solo cuando el pago no cubre los intereses del mes. [aprobado: PF6, T024: «aprobada, con la frase «Este pago no alcanza…» a la vista, no dentro de «Cambiar intereses o fecha»».] **Con la A de 65-P1 (la recomendada):** en ese mismo lugar va F3 (`pay_hint`; en compras a cuotas, `pay_hint_cuo`), siempre, en todas las deudas; cuando sale «Este pago no alcanza…», F3 no sale: va una de las dos, nunca las dos. **Con la B:** ahí solo puede ir «Este pago no alcanza…».
- **g. La frase F3** (`pay_hint`): **«Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa.»** [aprobado: W4 «c», 10 oct; 8f 10 B, 17 oct: «queda como está… Sin texto nuevo. Se sabe que no es exacta con póliza o comisión (₡126,833 dicho contra ₡108,833 real)»]. **Dónde va: [65-P1].** Ojo: hoy `#pHint` muestra F3 solo cuando `payInt()` no calcula interés (tasa 0, o un pago que no pasa de las pólizas; `index.html` l. 2457 y 2472): en una deuda con tasa, la línea es siempre la de U2. X2 y X3.
- **h. «Cambiar intereses o fecha»** (`yp_more`; en compras a cuotas, **«Cambiar la fecha»**, `yp_more_cuo`), cerrado al abrir la hoja. Cerrado, dice el resumen: **«Intereses {interes} · {date}»** (`yp_sum`), **«Intereses y pólizas {interes} · {date}»** (`yp_sum_ins`) o **«Fecha: {date}»** (`yp_sum_cuo`). {interes} es intereses + pólizas de los campos; {date}, la fecha larga. **[Revisión R1]** Adentro: los campos, la línea de U2 (`#pHint`) y la fecha. **Con la A de 65-P1,** `#pHint` lleva solo las líneas de U2 (`pay_int_est_*`, `pay_int_done`, `pay_int_eq`) y queda vacío cuando `payInt()` no calcula interés: hoy, con tasa 0 o un pago que no pasa de las pólizas, el código pone ahí `pay_hint` o `pay_hint_cuo` (`index.html` l. 2457), y con A F3 saldría dos veces, afuera y adentro. **Con la B,** `#pHint` sigue como hoy, F3 incluida.
- **i. Los campos se llenan solos** con el interés calculado de U2, y las cajitas tienen número desde que se abre la hoja. [aprobado: PF6, 12 oct: «Se llenan solas (Recommended)».] W5 «a» («—» en los campos) era para la maqueta y no entra [65-Q1 ya no es decisión: es PF6]. X5.
- **j. Compras a cuotas:** sin campos de intereses; la frase es `pay_hint_cuo` reducida (anexo A): «Sin intereses: todo lo que pagás baja la deuda.»; dónde va, igual que F3 [65-P1].
- **k. Abajo:** el botón **«Anotar el pago»** (`confirm_pay`) en albaricoque (6m.10) y **«Homecoming nunca mueve plata, solo anota.»** (`sh_pay_sub`, anexo A).
- **l. No cambian** los ids ni las acciones: `pTotal`, `pInt`, `pIns`, `pDate`, `pHint` y `data-action="pay-confirm"` [65-Q3]. `#pHint` sigue siendo la línea de U2 (la leen `mathcheck.py`, l. 288–289, y `modelo_ind_u2.py`, l. 80).
- **m. Lo que se guarda al anotar** es lo mismo que en la v7.64 (mismos campos y el mismo saldo después). Solo cambia lo que se ve. **[Revisión R1]**
- **n. No entran:** «Pagado ✓» (Q10), la franja grande de arriba (Q20, su propio spec) ni el panel W6.

### 6n.11 · ¿Y si…? con cajitas (6m.2 c; Q18; 17b; LENGUAJE 18)

- **a.** Ya está decidido que entra. [aprobado: Wilmer, 12 oct, 5:15–5:17 p. m. (spec 17b): «prefiero que diga lo que hace pero explicado sencillo en cajas»; LENGUAJE 18: «me encanta como se ve»; 6m.2 c y Q18: lo que necesite rótulo nuevo espera a la v7.65.]
- **b.** Qué cajita lleva cada caso y el rótulo nuevo «Más intereses» para cuando la plata extra sube los intereses (8e.8; la maqueta no tiene ese caso): tabla T5, decidida con la A de [65-P2] (Wilmer, 20 oct).
- **c.** Donde la maqueta pega dos frases, la app usa una clave entera (6n.1 e). Son tres: `wi_c_paid1_next`, `wi_c_paidn_next` y `wi_c_all_fund` (tabla T2).
- **d.** Los números salen de lo mismo que hoy: `dm`, `di`, `amt`, `half`, `f − v` y los meses de `shWhatIf()`, con 17c y 8e.8 (la maqueta usa la cuenta de la v7.57). Ninguna cuenta nueva. **[Revisión R5]**
- **e.** Sin cambios: el caso sin «Pongo un pago extra» (8d.5), «Primero hay que cubrir tus pagos…» (`wi_short`), «Con tu pago de ahora el plan no termina…» (`wi_no_plan`), «Sin ingreso y sin ahorro…» (`wi_job_zero`), la falta de lo básico (`until_need_ess`) y la instrucción de cómo anotarlo (`wi_extra_how`, 6n.12 b).
- **f.** Las frases largas que las cajitas reemplazan se borran (unas 24 claves: `wi_extra_paid1`, `wi_extra_paidn`, `wi_extra_gain*`, `wi_extra_all*`, `wi_extra_spill*`, `wi_extra_r*`, `wi_extra_none*`, `wi_raise_r`, `wi_surprise_cover`, `wi_surprise_part`, `wi_surprise_same`, `wi_job_r`), cada una solo si ya nadie la usa.
- **g.** Commit propio, después de todo lo demás.

### 6n.12 · Tres textos que cambiaron después de la maqueta (plan P25, «medido»)

- **a.** `rem_hint`, debajo del botón de recordatorios en la hoja «Pagos de este mes» (`shMonth()`, `index.html` l. 1863; no está en Ajustes). La maqueta dice «el día que te pagan»; la app dice «el día de pago» (D3). Hoy dice «Agrega a tu calendario…», que describe el botón en tercera persona (el inglés dice «Adds a reminder…»). Texto nuevo, la maqueta reducida con «el día de pago» [nuevo · sin aprobar]. X9.
- **b.** `wi_extra_how` (¿Y si…?). La maqueta reducida manda a «¿Te cayó plata extra?», que ya no existe (D10: «Anotar un pago extra»). El de hoy ya nombra bien el botón, pero es el largo. Texto nuevo: la maqueta reducida con el botón de hoy [nuevo · sin aprobar]. Si Wilmer dice que no, queda el de hoy. X8.
- **c.** `apr_note`. La maqueta dice «tocá «Cambiar»»; la nota sale en Hoy, donde no hay botón «Cambiar», y en la hoja de la deuda, donde sí. Dos claves: `apr_note` (Hoy; la reducida con «cambiala en Deudas», como dice la de hoy) [nuevo · sin aprobar] y `apr_note_sh` (hoja de la deuda; el texto de la maqueta con el «%» pegado) [aprobado: LENGUAJE 19]. X10.

### 6n.13 · Lo de 8f que ya está hecho

- **a.** 8f 12 A: la barra del carrusel de Deudas sigue en 4 px. Ya es así en la v7.64 (`.dcar-bar{height:4px}`). X24.
- **b.** 8f 14 A: de los 19 textos, los de Deudas y Pagos ya están (`f2_list`, `f2_one`, `e3_pct`, `mp_to_pay`, `mn_paid_nm`). Entran en la v7.65 los de 13b, el tarrito, «Siguiente paso ›» (el rótulo ya existe), «Qué podés mover ›» y sus tres puertas. Los de «Por día» quedan aprobados para la v7.66 y no entran.

### 6n.14 · La tasa de «No la sé» y el tope (T10) — [65-P5]

- **a.** Tres textos dicen «el máximo legal»: `st_rate_b` (próximos pasos de Hoy: «Tarjeta usa 36.48%, el máximo legal, porque no sabías la tasa…»; la tasa sale de `esc(unk.apr)`, `index.html` l. 2597, con punto), `dv_apr_guess` (hoja de la deuda: «36.48% (el máximo legal)») y `tot_row_guess` (tabla de «Debés en total»: «… · tasa 36.48% al año (el máximo legal)», l. 1976). Es cierto hasta el 31 dic de 2026 (`RATE_CAP_HASTA`). En enero el BCCR publica otro tope, y una deuda guardada con 36,48% ya no tendría «el máximo». La tasa guardada no cambia sola (U2 regla 7). Wilmer, T10: «pensemos en como se lo explicamos a la gente no? luego la mate no se ve bien. pensemos.». X21.
- **b.** También `tip05` («El tope legal de intereses, de julio a diciembre de 2026, es 36,48% en colones y 30,11% en dólares.») queda vieja en enero: es uno de los consejos que rotan.
- **c.** Con la A de [65-P5] (Wilmer, 20 oct): la v7.65 no toca estos textos; solo quita el espacio del % (6n.2). En diciembre, propuesta con el tope nuevo del BCCR y fotos.

### 6n.15 · La tarjeta del nombre sale de Hoy (NOMBRE; T044)

- **a.** Hoy deja de mostrar la tarjeta «¿Cómo te gustaría que te llame?» (`#nameCard`). En la v7.64 sale cuando no hay nombre y nunca se preguntó (`!S.name && !S.nameAsked`, `index.html` l. 1821), por ejemplo con los datos de ejemplo. [aprobado: Wilmer, 14 oct, 06:03Z (12:03 a. m. CR), fila NOMBRE del libro: «me estorba ver el como te gustaría que te llame en hoy, actualízalo con lo que te dije».]
- **b.** **[aparte] de Q3 de la v7.64** (l. 2404: «Quitar la tarjeta del nombre de Hoy (NOMBRE, choque 25) no es de esta versión»). Entra ahora porque es pedido de Wilmer; no hace falta pregunta.
- **c.** El nombre se sigue preguntando en la bienvenida, paso 1, con el texto de siempre: «¿Cómo te gustaría que te llame?» y `ob_name_hint` (T044; 6n.9 c).
- **d.** Quien no lo puso en la bienvenida lo pone en **Ajustes, fila «Cómo te llamo»** (`f_myname`, campo `sName`; ya existe en la v7.64: `SET_F.name`, `index.html` l. 3122 y 3139). Al guardar, Hoy saluda «Hola, {nombre}», como hoy.
- **e.** Se quitan las acciones `name-save` y `name-later` y la clave `name_ok` si ya no se usan (`name_later` se usa en otro lado: se queda). Sin texto nuevo.
- **f.** Con la tarjeta fuera, el pago y «Ya pagué» de Hoy suben con los datos de ejemplo; a 320 × 568 se mide de nuevo 6m.1 c (que hoy se baja por esa tarjeta).

### Textos de 6n (del borrador del 19 oct, con lo que Wilmer decidió el 20 oct)

Las tablas que 6n nombra (T1, T2, T3 y T5). El anexo A (las 59 claves) y T1b (las 7 del paso 4) quedan en el borrador (`docs/investigacion/2026-10-19/v765/spec-v765-borrador.md`, commit f2a147d de la rama de App `claude/dreamy-faraday-wt46rh`) y ya están en el código.

#### T1 · Aprobados, entran tal cual (el español; el inglés, para ver)

| Clave | ES | EN (para ver) | Fuente |
|---|---|---|---|
| `pay_hint` | Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa. | What you pay above the interest lowers your debt and brings hours home. | W4 «c» (10 oct); 8f 10 B (17 oct): «queda como está». Dónde: [65-P1]. |
| `f_budget` | Lo de más, a tus deudas | Extra, toward your debts | O6 «c» (9 oct); el inglés sí está aprobado: 8f 11 B (17 oct). |
| `mn_o_fund` | Ahorro de emergencia | Emergency savings | L32 2c. LENGUAJE 32: «falta su inglés». |
| `mn_o_fund_to` (nueva) | Por apartar | To set aside | O4 «c». |
| `mp_to_pay`, `mn_paid_nm` (ya existen) | Por pagar · Pagadas {n} de {m} | To pay · Paid {n} of {m} | 8f 14 A (17 oct): «19 textos aprobados tal cual». |
| `sav_miss` (nueva) | faltan {amount} | {amount} to go | 8f 14 A. |
| `sav_miss_when` (nueva) | faltan {amount} · {month} | {amount} to go · {month} | 8f 13 A. |
| `jar_left` / `jar_left_one` (nuevas) | Faltan {n} h para {name}. · Falta 1 h para {name}. | {n} h to go for {name}. · 1 h to go for {name}. | 8f 14 A; L32 12b. |
| `ach_miss_amt` (nueva) | faltan {amount} | {amount} to go | 8f 14 A; L32 13b. |
| `ach_miss_pay_one` / `ach_miss_pay` | falta 1 pago · faltan {n} pagos | 1 payment to go · {n} payments to go | 8f 14 A. |
| `ach_miss_h_one` / `ach_miss_h` | falta 1 h · faltan {n} h | 1 h to go · {n} h to go | 8f 14 A. |
| `ach_miss_mo_one` / `ach_miss_mo` | falta 1 mes · faltan {n} meses | 1 month to go · {n} months to go | W13 «a» (10 oct; la tanda: «los meses de 13b»). |
| `mv_h` (nueva) | Qué podés mover | What you can move | 8f 14 A («Qué podés mover ›»; el «›» es de la fila). |
| `mv_fund` / `mv_budget` / `mv_ess` | Bajar el ahorro al mes · Bajar lo de más · Revisar lo básico | Lower monthly savings · Lower what you add on top · Review your essentials | 8f 14 A. |
| `mv_talk` (nueva) | Si ni así alcanza, hablá con quien te prestó antes de atrasarte. | If it still falls short, talk to whoever lent you the money before you fall behind. | La segunda frase de `r_short_b` (6l T6); la tanda: «ya está en la app». |
| `sh_fund_add_sub` (nueva) | Cualquier monto cuenta. | Any amount counts. | W3 «a» (10 oct). |
| `yp_more` / `yp_more_cuo` (nuevas) | Cambiar intereses o fecha · Cambiar la fecha | Change interest or date · Change the date | Maqueta Q, yp-3; LENGUAJE 24; plan P33. |
| `yp_sum` / `yp_sum_ins` / `yp_sum_cuo` (nuevas) | Intereses {interes} · {date} · Intereses y pólizas {interes} · {date} · Fecha: {date} | Interest {interes} · {date} · Interest and insurance {interes} · {date} · Date: {date} | Maqueta Q; LENGUAJE 24. |
| `apr_note_sh` (nueva) | Supuse {rate}% al año. Si sabés tu tasa, tocá «Cambiar». | I assumed {rate}% a year. If you know your rate, tap “Change”. | Maqueta (LENGUAJE 19), con «%» pegado (N58-5). Solo en la hoja de la deuda. |
| `wz2_counted` (nueva; solo si 65-P4 es A) | al mes, ya está contado | a month, already counted | Maqueta O (LENGUAJE 19); va con la cajita del paso 2. |
| `tip23` | Con 36% de interés al año, cada ₡100,000 de deuda generan cerca de ₡3,000 de intereses al mes. | (igual que hoy) | N58-5; T024 («los números siempre con comas»). |
| 13 claves de 6n.2 | solo «␠%» → «%» | sin cambio | N58-5 «b»; O10 A. |
| 59 claves del anexo A | ver anexo | ver anexo | LENGUAJE 19. Una depende de 65-P4 (`wz2_h`). |
| Rótulos de ¿Y si…? (T5) | ver T5 | ver T5 | Maqueta O; LENGUAJE 18 y 19. |

#### T2 · Los textos nuevos de 65-P3 (aprobados con la A, 20 oct) y el rótulo de 65-P2

| Clave | ES | EN | Por qué |
|---|---|---|---|
| `rem_hint` | Un recordatorio por deuda (2 días antes y el mismo día) y otro el día de pago. Si cambiás tus deudas, tocalo otra vez. | One reminder per debt (2 days before and on the day) and one on payday. If you change your debts, tap it again. | Hoja «Pagos de este mes» (`shMonth()`), debajo del botón de recordatorios. La maqueta reducida, con «el día de pago» (D3) en vez de «el día que te pagan». |
| `wi_extra_how` | Anotalo en Hoy, en «Anotar un pago extra», una vez por deuda: {parts}. | Log it on Today, in “Log an extra payment”, once per debt: {parts}. | La maqueta reducida, con el botón de hoy (D10). |
| `apr_note` | Supuse {rate}% al año. Si sabés tu tasa, cambiala en Deudas. | I assumed {rate}% a year. If you know your rate, change it in Debts. | La maqueta reducida para Hoy, donde no hay botón «Cambiar». |
| `wi_more_int` | Más intereses | More interest | Rótulo para cuando la plata extra sube los intereses (8e.8). Se aprueba en [65-P2], no en 65-P3. |
| `wi_c_paid1_next` | {name} queda pagada. Los otros {rest} van a {next}. | {name} gets paid off. The other {rest} goes to {next}. | Dos frases de la maqueta en una clave (regla 7). |
| `wi_c_paidn_next` | Quedan pagadas {names}. Los otros {rest} van a {next}. | {names} get paid off. The other {rest} goes to {next}. | Ídem. |
| `wi_c_all_fund` | Quedan pagadas todas tus deudas. Los otros {rest} son tuyos: ponelos en tu ahorro. | All your debts get paid off. The other {rest} is yours: put it in your savings. | Ídem. |

Cada frase de las tres combinaciones ya la vio Wilmer en la maqueta; lo nuevo es pegarlas en una clave. {name}, {names} y {next} van con `esc()` y en `<strong>`, como la maqueta.

#### T3 · Rótulos de ¿Y si…? (de la maqueta O; LENGUAJE 18 y 19)

`wi_left` Te quedan / You have left · `wi_lasts` Alcanzan para / Enough for · `wi_of_ess` de lo básico / of essentials · `wi_cover` Tu ahorro cubre / Your savings cover · `wi_cover_t` Tu ahorro lo cubre entero. El plan no se mueve. / Your savings cover it all. The plan does not move. · `wi_rest` Sale de tus pagos / Comes out of your payments · `wi_later` Terminás después / You finish later · `wi_same` El mes en que terminás todo no cambia. / The month you finish everything stays the same. · `wi_more` Más al mes / More a month · `wi_plan` Va al plan / Goes to the plan · `wi_yours` Para vos / For you · `wi_sooner` Terminás antes / You finish sooner · `wi_int` Menos intereses / Less interest · `wi_goes` Va a {name}. / It goes to {name}. · `wi_paid1` {name} queda pagada. / {name} gets paid off. · `wi_paidn` Quedan pagadas {names}. / {names} get paid off. · `wi_all` Quedan pagadas todas tus deudas. / All your debts get paid off. · `wi_job_sub` lo básico y tus pagos / essentials and your payments · `wi_job_t` Pagás solo lo básico y tus pagos, sin nada de más. Hablá con el banco antes de fallar un pago: casi siempre quedan más opciones. / You pay only essentials and your payments, nothing extra. Talk to your bank before you miss a payment: there are almost always more options.

#### T5 · ¿Y si…?: qué lleva cada caso (65-P2 A, 20 oct)

Columna «Línea»: la frase de arriba. «Cajitas»: rótulo → número. «Abajo»: lo que va debajo de las cajitas. Lo que hoy sale como frase sola sigue igual (6n.11 e).

**Meses:** «1 mes» con 1 (`month_one`, ya existe) y «{n} meses» (`wi_months`) con 2 o más; nunca «1 meses». Hoy `wi_months` no tiene singular, y la frase de la v7.64 puede decir «1 meses». **Intereses en ₡0:** la cajita de intereses no sale cuando el número redondeado es ₡0 [sin fuente]; si no sale ninguna cajita, queda solo la línea «El mes en que terminás todo no cambia.».

| Caso (rama de `shWhatIf()`) | Línea | Cajitas | Abajo |
|---|---|---|---|
| Pago extra que no termina ninguna deuda | Va a {name}. | Terminás antes → {dm} meses (solo si {dm} > 0) · Menos intereses → {di} (solo si redondeado no es ₡0) | si {dm} = 0: «El mes en que terminás todo no cambia.» |
| Igual, pero los intereses suben (8e.8) | Va a {name}. | Terminás antes → {dm} meses (si > 0) · **Más intereses** → {di} sin signo | igual |
| Solo compras a cuotas (cierre de la v7.60, D1) | (ninguna) | Terminás antes → {dm} meses (solo si > 0). Sin cajita de intereses: con compras sin intereses da ₡0 [sin fuente] | si {dm} = 0: «El mes en que terminás todo no cambia.» |
| Termina una deuda, sin sobrante | {name} queda pagada. | como arriba | igual + la instrucción `wi_extra_how` |
| Termina varias, sin sobrante | Quedan pagadas {names}. | como arriba | igual + `wi_extra_how` |
| Termina una y sobra | {name} queda pagada. Los otros {rest} van a {next}. | como arriba | igual + `wi_extra_how` |
| Termina varias y sobra | Quedan pagadas {names}. Los otros {rest} van a {next}. | como arriba | igual + `wi_extra_how` |
| Termina todas, exacto | Quedan pagadas todas tus deudas. | (ninguna, como la maqueta) | `wi_extra_how` |
| Termina todas y sobra | Quedan pagadas todas tus deudas. Los otros {rest} son tuyos: ponelos en tu ahorro. | (ninguna) | `wi_extra_how` |
| Me entra más | (ninguna) | Más al mes → {amt} · Va al plan → {half} · Para vos → {half} · Terminás antes → {n} meses (solo si > 0) | si son 0 meses: «El mes en que terminás todo no cambia.» [sin fuente: la maqueta muestra «0 meses»] |
| Gasto sorpresa que el ahorro cubre entero | Tu ahorro lo cubre entero. El plan no se mueve. | Te quedan → {f − v} · Alcanzan para → {meses} «de lo básico» | — |
| Gasto sorpresa que el ahorro cubre a medias | (ninguna) | Tu ahorro cubre → {f} · Sale de tus pagos → {v − f} · Terminás después → {dm} meses (solo si > 0) | si {dm} = 0: «El mes en que terminás todo no cambia.» |
| Sin ingreso, con ahorro | (ninguna) | Tu ahorro cubre → {meses} «lo básico y tus pagos» | «Pagás solo lo básico y tus pagos, sin nada de más. Hablá con el banco…» (`wi_job_t`) |

(Nota del que construye, 20 oct: la tabla se había cortado al copiarla en 8f6b913; esta es la del borrador, sin cambios. Y una corrección al párrafo de «Meses»: la v7.64 no dice «1 meses»; `plural()` de `t()` lo cambia a «1 mes» desde la v7.50. Igual se usa `month_one` con 1, como dice arriba.)

### Decisiones del que construye [65-Q] (sin pregunta; Wilmer las puede cambiar)

- **65-Q1.** Ya no es decisión: los campos que se llenan solos son PF6 (6n.10 i).
- **65-Q2.** Con pólizas, `insLeft()` (8e.4), no `d.ins`.
- **65-Q3.** Los ids `pTotal`, `pInt`, `pIns`, `pDate`, `pHint` y `data-action="pay-confirm"` no cambian.
- **65-Q4.** `pay_bad` y el aviso de «debe» van debajo del monto grande, a la vista.
- **65-Q5.** «Pagado ✓» no entra (Q10).
- **65-Q6.** `ess_sheet_b` para la hoja de lo básico; `st_ess_b` sigue en los próximos pasos.
- **65-Q7.** Un texto que la maqueta deja vacío se quita del código; no se deja una clave vacía.
- **65-Q8.** «Por apartar» hasta que lo apartado llega a lo del mes.
- **65-Q9.** Siempre las tres puertas.
- **65-Q10.** El álbum, la hoja del sticker y Hoy siguen con «{have} de {need}».
- **65-Q11.** `wz5_change` se queda como hoy.
- **65-Q12.** «Extra, toward your debts» solo en `f_budget`.
- **65-Q13.** Una línea o dos (6n.5 b) se decide al pintar y al cambiar el ancho, midiendo, como la maqueta.
- **65-Q14.** El orden de los commits (abajo).
- **65-Q15.** **[aparte] de O1a.** El mes corto es el de la app desde 8e 11 B («ago.», «sept.»), no el de la maqueta («ago», sin punto). Va con foto en las notas de la tanda. Lo posterior y lo que se decidió sobre eso manda: 8e 11 B (17 oct) decidió justo el mes corto; O1a (9 oct) y la foto de 8f 13 A decidían cuántas líneas. Si Wilmer prefiere sin punto, cambia en toda la app, no solo aquí.

- **65-Q16 · El resumen cerrado de «Ya pagué» puede ir en dos renglones.** «Intereses y pólizas ₡106,167 · 17 de octubre de 2026» no cabe en uno a 440 ni a 320 (fotos p10). Se acepta en dos renglones, sin cortar con «…»; «Cambiar intereses o fecha» va en uno y el «›» queda arriba a la derecha (6m.9). Prueba: en `t65-p33`, a 320, 390 y 440, con las dos letras, el resumen ocupa uno o dos renglones, nunca tres, y no tiene texto escondido (`scrollWidth` ≤ `clientWidth`); falla con un mutante que lo corta en uno con `text-overflow: ellipsis`.
- **65-Q18 · ¿Y si…? con una sola cajita y sin la caja de color.** Como la maqueta (`pxDuo` con una: `one`; `pxPlain`): una cajita sola va a todo el ancho; cuando hay cajitas, el resultado no lleva la caja de color de `.result` (sin fondo, borde ni relleno); sin cajitas (todas pagadas, «Primero hay que cubrir…», «Sin ingreso y sin ahorro…»), la caja queda como hoy.
- **65-Q17 · Tres cajitas en ¿Y si…?** (salen con «Gasto sorpresa» a medias, y con «Me entra más» cuando no se mueve ningún mes: sin «Terminás antes» quedan «Más al mes», «Va al plan» y «Para vos»; el pago extra lleva dos como mucho). Como la maqueta (`pxDuo`, la grilla de dos columnas de 6m.2): dos arriba y la tercera abajo a la izquierda, del mismo ancho, sin estirarse; debajo de 360 px, las tres en columna. Con cuatro («Me entra más»), 2 × 2. Prueba: en `t65-wi`, a 320, 390 y 440, con las dos letras, las cajitas de una misma hoja miden lo mismo de ancho, ninguna se sale de la pantalla y los números no se cortan; falla con un mutante que estira la tercera a todo el ancho.
- **65-Q19 · 6n.4 a y e (y d y f) no se pueden separar (v7.65.1).** «Pagos del mes en la lista» son las filas de `monthPayments()`: la «lista» de 6n.4 b, la hoja «Pagos de este mes» y la maqueta O (`mp.length`). Con filas, la línea chica de «Tus deudas» dice «Por pagar» o «Pagadas {n} de {m}», así que «Al mes, en total» deja de verse: es lo que dice e. Y la fila del ahorro dice «Por apartar» o «Apartado ✓», así que `mn_o_fund_s` deja de verse: es lo que dice f. No hay forma de construir a y d sin que pase eso. Se construyen a, b y d como están, y de e y f no se hace nada más: la fila de deudas sigue abriendo «Pagos de este mes», y `mn_o_fund_s` se queda en el diccionario aunque ya no se use (borrarla es f, que es [aparte]; 6n.1 b pediría borrarla). Otra lectura cambiaría menos, que «pagos del mes» sean pagos anotados (sin pagos, «Al mes, en total» como hoy), pero contradice la maqueta que eligió Wilmer, el plan P26 («Por pagar», ninguna pagada) y 6n.4 e, que dice que r07 lo mide (r07 no tiene pagos). `rtest.py` r07 y r20 pasan a esperar «Por pagar» y «Pagadas 1 de 3» en el mismo commit. Va con foto en la tanda (X30). [para Wilmer]
- **65-Q20 · 6n.5 b, cómo se mide (v7.65.1).** La línea es `sav_miss_when` entera, partida en «␠·␠» en dos pedazos (como `pxMW` de la maqueta); el mes no se corta por dentro («sept. 2027» va junto). Si el mes queda en el mismo renglón que el final de «faltan {amount}», va en una línea con el «·»; si no, en dos renglones, el mes abajo y sin el «·». Se mide al dibujar (con las cajitas, `fitCajitas`) y cuando cambia el ancho de la ventana.
- **65-Q21 · 6n.6, las horas y el tarrito (v7.65.1).** {n} de horas se escribe como el resto de las horas de la app, con comas (`hrs()`: «faltan 2,069 h»). La frase del tarrito va sin negrita, como la maqueta. El sticker que es la meta del tarrito es `h` + `jarState().next`; con todas las horas ganadas no hay meta y ninguno se salta.
- **65-Q22 · 6n.6 c, hacia arriba (v7.65.1).** `Math.ceil(meta − lo que llevás)` tal cual; la maqueta resta 1e-9 antes, pero meses, horas y pagos son enteros y da lo mismo. Lo del ahorro (6n.6 d) es la misma resta de `savNext()` (`Math.ceil(N × lo básico − ahorro)`), así que con el mismo paso los dos montos son iguales.

### Orden de los commits [65-Q14]

Un commit por punto, cada uno con su prueba vista fallar con la v7.64:
6n.2 → 6n.3 → 6n.15 → 6n.4 → 6n.5 → 6n.6 → 6n.7 → 6n.8 (solo la prueba) → 6n.9 → 6n.12 → 6n.10 → 6n.11 → caché `homecoming-v7.65`.
Lo más riesgoso («Ya pagué» y ¿Y si…?) va al final, para que la revisión en xhigh lo mire sobre lo demás ya quieto.

---


## 6o, v7.66 · Tu mes

**Decidido por Wilmer el 20 oct de 2026, 01:56:57Z (19 oct, 7:56 p. m. en Costa Rica), en el hilo de Diseño: «v7.66: 1A 2A 3aB 3bA»** (la misma respuesta de 6n: «Tu respuesta: 1A 2A 3A 4A 5A · v7.66: 1A 2A 3aB 3bA»; preguntas y fotos en `docs/investigacion/2026-10-19/v765/tanda/index.html`, sección `id="v766"`, de la rama `claude/dreamy-faraday-wt46rh`).

- **1 · A (C6).** «Por día» es para todas las personas, cada una con el período de su día de pago. No hay forma de esconderla a quien gana por día (U5 salió de la beta, T059).
- **2 · A (C14).** La hoja «Lo que te llega al mes» lleva **tres** cajitas: «Cada mes» y «Día de pago» arriba, «Aguinaldo» ancha abajo. Sin «Salario escolar» (PM9 y P35 salieron de la beta) y sin «Horas a la semana» (las horas se cambian solo en Ajustes).
- **3a · B (C17, C18).** «¿Ya pagaste?» pregunta por los pagos del mes que **empieza**. Eso es cuenta nueva: **«¿Ya pagaste?» sale de la v7.66 y va en su propia versión, la v7.67**, con su revisión de la matemática. Con eso salen de la v7.66, enteros: N5, C16–C24, K3 y K4. La pregunta 4 (qué hace «Sí») se pregunta con la v7.67.
- **3b · A (C24).** El campo «Día de pago» de la bienvenida va **junto con «¿Ya pagaste?»**: con la 3a en B, en la v7.67. **No entra en la v7.66**: la bienvenida sigue guardando `payday:30`.

**Las de 24 horas.** Las convenciones marcadas [24 h] del borrador (C4, C5, C8, C10, C13, C15, C29, C30, C31, C32 y C33) se toman con la recomendada (A). Iban en «Para que sepás · sin pregunta» de la misma página; Wilmer contestó la tanda sin cambiar ninguna (20 oct, 01:56:57Z) y la coordinación lo dio por aceptado. C19, C21, C22 y C23 son de «¿Ya pagaste?» y van con la v7.67. **C28 queda fuera de la v7.66 y como hoy:** cambiar las horas en Ajustes recalcula las horas de todos los pagos viejos, como ya pasa con el salario (W43b sigue abierta).

> Base: el borrador de convenciones, versión 5 (`docs/investigacion/2026-10-19/v766/convenciones-v766-borrador.md`, commit `275765a` de `claude/dreamy-faraday-wt46rh`), con sus N1–N6, C1–C33, K1–K6 y conflictos. Las líneas `index.html:N` del borrador son de la v7.64 (`f4a47a6`); aquí no se repiten. Las maquetas: O (`maquetas/O/NOTAS.md`, S1b) y la hoja del ingreso A (`docs/investigacion/2026-10-12/hoja-ingreso/NOTAS.md` §1, §5 y §10), de `claude/investigacion-finerd`. U6 (arriba, en 6l U) es el spec de las horas; aquí solo va lo que cambia de U6.

**Lo que no cambia** (borrador §0): el motor (`simulate`, `plan`, `monthSplit`, `targetDebt`) y `pruebas/mathcheck.py`; la cuenta del mes (`monthParts`, `freeCash`: cada parte redondeada como `money()`, 6l R «La cuenta cuadra siempre»); el período (`paydays`: del último día de pago, incluido, al siguiente; un día que el mes no tiene pasa al último del mes; `days` de 28 a 31); la cajita de los días (`daysToPayday`, N3); `SH_KEYS` (no hay claves nuevas en `S`).

### 6o.1 · «Por día» (N1, N2; C1–C7, C10)

- **a. La cuenta (N1).** `dayAmount() = free > 0 ? floor(floor(free ÷ pd.days) ÷ st) × st : 0`, con `free = freeCash()`, `pd = paydays()`, `st = 100` en colones y `st = 1` en otra moneda. Reemplaza a `weekAmount()`, que se borra.
  - **C1 [aprobado]** (Wilmer, 10 oct, «S1b · 1 por día»; 13 oct, 10:48 a. m., `dis-o10-30-19` **A**): se divide entre los días del **período** (de un pago al siguiente), **nunca** entre los días que faltan.
  - **C2 [aprobado]** (13 oct, 10:45 a. m., `dis-o10-pordia-numero` **A**; la palabra «Redondeado», 10 oct): hacia abajo, a la centena en colones (₡1,376 → ₡1,300) y a la unidad en otra moneda ($27.07 → $27).
  - **C10 [24 h, A]:** la regla `dayAmount() × pd.days ≤ freeCash()` se garantiza hasta 9 × 10¹⁵; más arriba es un límite conocido (como W9), sin tope en los campos.
  - Invariantes: `dayAmount() × pd.days ≤ freeCash()`; en colones `dayAmount() % 100 = 0`; `freeCash() − dayAmount() × pd.days ≤ st × pd.days − 1`.
  - Ejemplos del borrador (los esperan las pruebas): ₡41,292 en 30 días → división ₡1,376, cajita «unos ₡1,300»; ₡45,000 en 28, 30 y 31 días → ₡1,600, ₡1,500 y ₡1,400; ₡2,999 en 30 días → 0 (sin cajita); ₡3,000 → ₡100; ₡3,099 en 31 días → 0; ₡3,100 → ₡100. Con salario de ,50 (M5 del borrador): ₡302,999.50 de salario y ₡300,000 de lo básico en 30 días da ₡3,000 que te quedan (el salario se redondea a ₡303,000) y ₡100 por día; ₡344,999.50 da ₡45,000 y ₡1,500.
- **b. La cajita (C3, C5, C6, C7).** En Tu plata, debajo de la tarjeta «Lo que te queda», en la fila de cajitas que hoy tiene sola «Hasta tu día de pago»: **«Por día»** a la izquierda y «Hasta tu día de pago» (sin cambio, N3) a la derecha. La cajita dice «Por día» · «unos {amount}» · «del mes, parejo», con «›»: abre su hoja. Debajo de 360 px van en columna (LENGUAJE 2, como todas las cajitas).
  - **C3 [aprobado]** (misma tarjeta, A): fuera de la hoja hay un solo número, el redondeado.
  - **C5 [24 h, A]:** sin lo básico, con lo que te queda en 0 o menos, o cuando la cuenta da 0 (menos de ₡100 por día), **no sale** la cajita «Por día» y la de los días queda sola y ancha, como hoy.
  - **C6 (pregunta 1, A):** para todas las personas.
  - **C7 [aprobado]** (9 oct L32 «1b»; 10 oct O2; 13 oct `dis-o10-ingles-dia` **A** y `dis-o10-menos-texto` **A**; 17 oct 8f 14 **A**): sale la línea «Por semana: unos {week}…» (`mn_week`, se borra con `weekAmount`); sale la frase de arriba de la hoja (`px_day_sheet` no entra); los dos consejos del recorrido de Tu plata dicen «por día» (`ct_mn1_b`, `ct_mn1n_b`, textos abajo). En ninguna pestaña ni en el recorrido queda «por semana».
- **c. La hoja (N2; C4).** El dibujo de la billetera, el título «Por día» y tres filas: «Lo que te queda» · `money(freeCash())`; «Entre {n} días, de un pago al siguiente» · «{amount} por día», con `{n} = paydays().days` y la división `floor(free ÷ days)`; «Redondeado» · «unos {amount}» (= la cajita). Debajo, el cierre «Es un reparto parejo, no lo que tenés hoy. Si un día gastás más, a los otros les toca menos.».
  - **C4 [24 h, A]:** la división de la hoja va hacia abajo, a la unidad (₡1,376.40 → ₡1,376).
  - Tiene que ser igual: la fila 1 = el total de «Tu mes» = el número grande de arriba = la cajita «Hasta tu día de pago» de Hoy; la fila 3 = la cajita.
  - No es igual, a propósito: `{n}` es el largo del período, no los días que faltan de la cajita de al lado; solo coinciden el día de pago (C1, O10 A).
  - Sin cajita no hay hoja.
  - **Alineación (N4 de la revisión de la matemática del 20 oct):** los tres montos de la hoja van en la misma columna, con su raya del mismo ancho; el dibujo de la esquina no acorta la primera fila. Es un arreglo de alineación: no cambia textos, colores ni números (prueba `t66-diacol`, 320 a 440 px, día y noche, es y en, con las dos letras).
- **d. Lo que se borra:** `weekAmount()`, `mn_week` (es y en). `ct_mn1_b` y `ct_mn1n_b` cambian de texto (misma clave).

### 6o.2 · La hoja «Lo que te llega al mes» (N4; C8, C9, C11–C15, C32, C33)

Se abre igual que hoy: la fila «Lo que te llega al mes» de Ajustes, la fila «Te llega al mes» de «Tu mes» y el paso «Tu aguinaldo» de Hoy. **C11 [aprobado]** (12 oct, 12:48 p. m., chat de Diseño: «Hoja del ingreso: A (cajitas y Cambiar) / Textos que salen: salen los dos»; PF5; 17 oct 8f 8 B).

- **a. Lo que se ve, cerrada.** Título «Lo que te llega al mes» con «Cambiar» a la derecha (como «Sus datos ›  Cambiar» del gasto del año, 6m.2 d); tres cajitas (C14, pregunta 2 A): **«Cada mes»** · `money(S.salary)`; **«Día de pago»** · el día escrito; **«Aguinaldo»** ancha abajo · el monto de este año o «—», y debajo «llega en diciembre». Debajo de las cajitas, la línea de la quincena «Si te pagan por quincena, sumá las dos.» (`ing_quin`; C9 [aprobado] solo la suma). Si hay aguinaldo de este año, la sugerencia en filas (c). Abajo, «Atrás».
  - **C12 [aprobado]** (6l R): «Cada mes» es el mismo número que «Te llega al mes» de «Tu mes» y que la fila de Ajustes (con céntimos, ₡452,317.48 dice ₡452,317 en los tres).
  - **C13 [24 h, A]:** «Día de pago» dice el día escrito, como Ajustes: con 31, en noviembre dice 31 (Tu plata sigue diciendo «hasta el 30»).
  - **C32 [24 h, A]:** el aguinaldo cuenta solo si es de este año (`S.aguiYear`); si es de otro año, la cajita dice «—» y no hay sugerencia. El dato no se borra.
  - **C8 [24 h, A]:** el aguinaldo no entra en «Te llega al mes», «Por día» ni las horas, tampoco en diciembre.
  - **Salen de la hoja** (C11, «salen los dos»): «Si lo que te entra cambia, poné lo de un mes flojo. Si tenés negocio, poné lo que sacás para la casa.» (la parte de `sal_hint` que no es la quincena), «Diciembre también es para vivir.» (en `agui_plan`) y, con A, «Llega a más tardar el 20 de diciembre. Poné el monto que ya sabés.» (`agui_sub`). Como ya no se usan en ningún lado, `sal_hint`, `agui_plan`, `agui_sub` y `agui_t` se borran (6n.1 b). En la bienvenida siguen `ob_h3note` y `ob_h3hint` (sin cambio).
- **b. «Cambiar».** Abre los campos en la misma hoja: «Lo que te llega al mes» (monto, con la coma de miles de 6l M), la línea de la quincena, y en una fila de dos «Día de pago» y «Monto del aguinaldo» (alineados abajo). «Guardar» guarda solo lo que cambiaste y **vuelve a las cajitas** con los datos nuevos (no cierra la hoja; NOTAS de H1, duda 6). «Atrás» vuelve a las cajitas; si cambiaste algo, antes pregunta «¿Salir sin guardar?» (6l T4b). Guardar usa las mismas reglas de hoy: el salario solo si es mayor que 0; el día redondeado y entre 1 y 31; el aguinaldo con el año de hoy (`S.aguiYear`). Guardar aquí y guardar en Ajustes dejan el mismo `S`.
- **c. La sugerencia del aguinaldo, en filas (N4d; C15, C33).** «Con tu aguinaldo, te sugiero» y tres filas: «A tu ahorro», «A {name}», «Para vos», cada una con su monto.
  - **C15 [24 h, A]:** las filas suman exacto el aguinaldo. Con `A = round(aguinaldo)`: `ahorro = round(min(max(0, 3 × lo básico − ahorro de hoy), round(A × 0,5)))`; `resto = A − ahorro`; `deuda = min(round(saldo de la deuda), round(resto × 0,7))`; «Para vos» = `resto − deuda`. La mitad es la del aguinaldo ya redondeado. Nunca da negativo. Frente a la frase de hoy cambia ₡1 en «A tu ahorro» o «A {name}» en algunos casos con céntimos. Ejemplos: aguinaldo ₡100,000, sin ahorro, lo básico ₡800,000, la meta con saldo ₡10,000.50 → 50,000 + 10,001 + 39,999 (hoy 40,000 y la suma daba 100,001); aguinaldo ₡2,270,446.61, sin ahorro, meta ₡2,805,031.50 → «A tu ahorro» ₡1,135,224 y «A {name}» ₡794,656. **El reparto en sí (hasta la mitad al ahorro, 70 % del resto a la deuda) queda como hoy**, pendiente de W43b (6e5 D, «Aguinaldo»).
  - **C33 [24 h, A]:** «A {name}» es la deuda que sugiere «Me cayó plata extra» (`extraTarget() || targetDebt()`), no `targetDebt()`: si el plan ya termina una deuda este mes, el aguinaldo va a la siguiente. **Excepción:** si las únicas deudas que quedan tienen solo céntimos y `extraTarget() || targetDebt()` no da ninguna, la sugerencia va sin fila «A …».
  - Sin deudas a las que ir (b): sin fila «A …» (hoy decía «₡0 a —»). Sin lo básico, nada al ahorro. Con el ahorro lleno, nada al ahorro. El nombre va con `esc()` (regla 6).
- **d. Lo que no cambia:** dónde se guarda cada dato (`S.salary`, `S.payday`, `S.aguinaldo`, `S.aguiYear`); el paso «Tu aguinaldo» de Hoy sale cuando sale hoy (falta el monto o es de otro año, octubre al 20 de diciembre) y tocarlo con un monto ya anotado lo cuenta como de este año (v7.51 R2-08).

### 6o.3 · Las horas (N6; U6 con C25–C27, C29–C31)

Se construye **U6** (6l U, «Horas: la última pregunta de la bienvenida, para todos»): **C25 [aprobado]** (Wilmer, 6 oct: «quedó bello, la opción recomendada definitivamente»), con la fórmula (**C26**) y la revelación y el aviso con `S.hours` (**C27**), que Wilmer vio en las opciones y no dijo con sus palabras [la vio, no la dijo]. Lo que cambia de U6:

- **a. C29 [24 h, A]: sale lo de U5.** U5 salió de la beta (T059) y su código no existe. No entran `ob_h_note_d1` ni `ob_h_note_dn`; la nota del campo es siempre `ob_h_note`. De las pruebas de U6 sale la 14 y la segunda mitad de la 17. «Borrar todo» reinicia `hw`, `hwSup`, `hwOther` y `onbWarnedH` (los de U5 no existen).
- **b. Contador (conflicto 5).** Con la 3b fuera de la v7.66, la bienvenida tiene los pasos de U6: 0 bienvenida · 1 nombre · 2–4 plata («Paso 1 de 4» a «Paso 3 de 4») · 5 horas («Paso 4 de 4») · 6 revelación.
- **c. C30 [24 h, A]: sin salario, «—».** Cuando `hourly()` es 0 (salario 0 por archivo, o `S.hours` que no es mayor que 0), la cajita de horas de Hoy dice «—» y no «0 h». El historial ya decía «—»; «Debés en total» ya no muestra horas.
- **d. C31 [24 h, A]: horas viejas fuera de rango.** La fila de Ajustes muestra `round(S.hours × 12 ÷ 52)` tal cual, aunque caiga fuera de 1–112 (1000 al mes → «231»; 2 al mes → «0»). Si `S.hours` no es un número mayor que 0, dice «—» (nunca «−1» ni «NaN»). No se cambia ningún dato al abrir la app; la regla 1–112 vale solo para lo que la persona escribe.
- **e. Ajustes (U6, «Ajustes»).** `f_hours_w` («Horas que trabajás a la semana») reemplaza a `f_hours`, que se borra. El campo arranca con `round(S.hours × 12 ÷ 52)`; «Guardar» sin tocar no cambia `S.hours`; lo que `num()` lee como 0 (vacío, «0», «abc») guarda 173; si `round(h)` cae fuera de 1–112 («0,4», «113») no guarda, el campo se sacude y la hoja no se cierra; si no, `S.hours = round(round(h) × 52 ÷ 12)`.
- **f. Los textos de U6** entran tal cual (tabla «Textos» de U6), sin `ob_h_note_d1` ni `ob_h_note_dn`, con el espacio duro en «No sé» / «I don't know». `ob_warn_pay`, `ob_warn_low` y `tip11` cambian de texto (misma clave).
- **g. Lo que no cambia** (U6): las metas 8/40/173 h, la regla de 40 horas de la avalancha, `SH_KEYS`, no hay marca de «horas supuestas», y la bienvenida sigue guardando `payday:30` (3b A, va con la v7.67).

### 6o.4 · Fuera de la v7.66

- **«¿Ya pagaste?» (N5; C16–C24; K3; K4) → v7.67** (3a B). Lo decidido antes (C16, la idea y el día, 6 y 13 oct) se queda decidido para la v7.67. Lo que falta decidir (C20, la pregunta 4) se pregunta con su versión. La v7.67 está congelada: nada de su código entra aquí.
- **El día de pago en la bienvenida (C24) → v7.67** (3b A).
- **C28** queda como hoy (W43b abierta).
- **El reparto del aguinaldo** (los porcentajes) queda como hoy (W43b; 6e5 D).

### 6o.5 · Conflictos del borrador y qué se hizo

1. **El recibo** (6e7 A, 6e9 B) ya no existe desde la v7.57: donde el borrador dice «el recibo», se compara con «Tu mes». Las frases viejas del recibo con «₡1,376 por día» no se tocan en el spec (son historia); no hay código que las use.
2. **«Por día» no estaba en el spec:** queda aquí (6o.1). «Por semana» de 6e9 B (fila 1 e invariante) y L32 1b-b quedan reemplazados por 6o.1; se marcan.
3. **La propuesta 5c** choca con O10 A y 8f 14 A: se sigue lo posterior (la división ₡1,376 dentro de la hoja; «del mes, parejo» en la cajita; «Redondeado» como fila de la hoja; los consejos aprobados el 13 oct).
4. **U6 dependía de U5:** C29 (6o.3 a).
5. **El contador:** «de 4» (6o.3 b).
6. **El día de pago de la bienvenida:** fuera (6o.4).
7. **Mes del calendario contra período:** solo frenaba «¿Ya pagaste?»; fuera.
8. **La sugerencia del aguinaldo no sumaba:** C15 (6o.2 c).
9. **El salario escolar:** fuera (pregunta 2 A).
10. **`ing_quin` en inglés:** «If you are paid twice a month, add both.» (aprobado el 12 oct).
11. **Dos «días de pago»:** C13 (6o.2 a).
12. **Horas viejas fuera de rango:** C31 (6o.3 d).
13. **«0 h» sin salario:** C30 (6o.3 c).
14. **Montos enormes:** C10 (6o.1 a).
15. **Pruebas que esperan «Por semana»** (`rtest.py` r13, `v734test.py`) y las de la bienvenida de 3 pasos (la búsqueda de U6): se ponen al día en el commit que cambia lo que miden.
16. **Horas del historial:** C28, como hoy.
17. **«Deshacer» de «Sí»:** con «¿Ya pagaste?», fuera.
18. **El aguinaldo de otro año:** C32 (6o.2 a). Se corrió con la v7.65: la hoja mostraba el monto de otro año.

### 6o.6 · Decisiones del que construye [66-Q] (sin pregunta; Wilmer las puede cambiar)

- **66-Q1.** La hoja de «Por día» lleva solo lo de 6o.1 c (dibujo, título, tres filas y el cierre). La maqueta O tenía además dos cajitas arriba con «Lo que te queda» y «Por día»: repetían las filas 1 y 3, y el borrador no las nombra. Menos texto.
- **66-Q2.** «Por día» va a la izquierda y «Hasta tu día de pago» a la derecha, como la maqueta O.
- **66-Q3.** Las claves nuevas siguen 6n.1 a (sin `px_`): `day_eb`, `day_sub`, `day_about`, `day_days`, `day_per`, `day_round`, `day_close`; los de la hoja del ingreso, `ing_month`, `ing_agui`, `ing_agui_when`, `ing_quin`, `ing_sug_h`, `ing_sug_fund`, `ing_sug_debt`, `ing_sug_you` (sin `ing_esc` ni `ing_esc_when`). «{n} días» y «hasta el {payday}» ya existen (`days_n`, `until_day`).
- **66-Q4.** El paso «Tu aguinaldo» de Hoy abre la hoja del ingreso **con los campos abiertos** y el foco en «Monto del aguinaldo» (hoy abre la hoja con el foco en el aguinaldo; con A, el campo está detrás de «Cambiar»). «Atrás» desde ahí vuelve a las cajitas.
- **66-Q5.** Con «Cambiar» abierto y el aguinaldo de otro año, el campo del aguinaldo sale vacío (C32): guardar sin tocarlo no cambia `S.aguinaldo` ni `S.aguiYear`.
- **66-Q6.** «Cambiar» de 44 px de alto, como el del gasto del año. Las cajitas de la hoja: las de la hoja de siempre (celestes, 6m.2), sin «›» (no abren nada).
- **66-Q8.** `ob_reveal_hint_h` dice «una tasa de 20% al año», sin el espacio que tiene la tabla de U6 (6 oct): 6n.2 (v7.65, «36%» sin espacio en todas las frases) es posterior y la prueba `t65-p31` lo mira.
- **66-Q9.** La excepción de C33 vale cuando `extraTarget() || targetDebt()` no da ninguna deuda, que es el caso del borrador (una deuda de ₡0,40 **con su pago del mes** anotado). Sin ese pago, la misma deuda sí es la de «Anotar un pago extra» y la sugerencia lleva la fila «A {name}» con ₡0 (C15: `min(round(0,40), …)` da 0). Se deja así, como dice C33; esconder una fila en ₡0 sería un texto que cambia y queda para Wilmer (punto abierto).
- **66-Q10 (punto abierto, sin decidir).** El borrador no dice qué pasa con el tamaño del número de la cajita «Por día» cuando «unos {amount}» no cabe al lado de la de los días. Queda lo que ya hace la app desde la v7.64 con todas las cajitas (lo que cambia menos): el número baja a 18 px y después a 16 px (`fitCajitas`, `.num.lg` y `.num.xl`). Medido en Chromium con el ejemplo base (₡1,300 por día): 22 px a 390 y 430, 18 px a 360 y 375; con ₡119,700 por día, 16 px a 360 y 375. Debajo de 360 van en columna y cabe a 22 px. Con siete cifras por día (₡1,286,300, más de ₡37 millones libres al mes) el número pasa unos px del ancho del texto, dentro del relleno de la cajita: límite conocido, como los montos de 7–8 cifras de «Lo de más». `v763/p15` ya no compara la letra de un número que `fitCajitas` achicó (es por el ancho, no por la densidad). Para Wilmer: dejarlo así, o «Por día» sin «unos» en el número.
- **66-Q7.** El aviso de horas de Ajustes no lleva texto nuevo: el campo se sacude (6l N) y la hoja no se cierra; con «Atrás» y un número cambiado pregunta «¿Salir sin guardar?» como los demás.

### 6o.7 · Textos de la v7.66

| Clave | Español | English | De dónde |
|---|---|---|---|
| `day_eb` | Por día | Per day | S1b; 8f 14 A |
| `day_sub` | del mes, parejo | of the month, evenly | 8f 14 A |
| `day_about` | unos {amount} | about {amount} | O10 A |
| `day_days` | Entre {n} días, de un pago al siguiente | Over {n} days, payday to payday | S1b; inglés `dis-o10-ingles-dia` A (13 oct) |
| `day_per` | {amount} por día | {amount} a day | S1b; ídem |
| `day_round` | Redondeado | Rounded | Wilmer 10 oct; ídem |
| `day_close` | Es un reparto parejo, no lo que tenés hoy. Si un día gastás más, a los otros les toca menos. | This is an even split, not what you have today. If you spend more one day, the others get less. | S1b sin «La app no ve lo que gastás»; ídem |
| `ct_mn1_b` (cambia) | Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por día. Tu ahorro de emergencia sigue aquí, más abajo. | It is what is left of the month for what is not in your essentials, and how much that is per day. Your emergency savings are still here, further down. | `dis-o10-ingles-dia` A |
| `ct_mn1n_b` (cambia) | Anotá lo básico y te decimos cuánto te queda del mes y por día. Tu ahorro de emergencia sigue aquí, más abajo. | Add your essentials and we will tell you what is left of the month and per day. Your emergency savings are still here, further down. | ídem |
| `ing_month` | Cada mes | Each month | H1 §5, 12 oct «1 sí» |
| `ing_agui` | Aguinaldo | Aguinaldo | ídem |
| `ing_agui_when` | llega en diciembre | arrives in December | ídem |
| `ing_quin` | Si te pagan por quincena, sumá las dos. | If you are paid twice a month, add both. | ídem, «twice a month» |
| `ing_sug_h` | Con tu aguinaldo, te sugiero | With your aguinaldo, I suggest | ídem |
| `ing_sug_fund` | A tu ahorro | To your savings | ídem |
| `ing_sug_debt` | A {name} | To {name} | ídem |
| `ing_sug_you` | Para vos | For you | ídem |
| U6 | la tabla «Textos» de U6, sin `ob_h_note_d1` ni `ob_h_note_dn` | | C25 |

**Se borran** (es y en, con búsqueda antes): `mn_week`, `mn_o_rest` («Lo que te queda: unos {week} por semana.», que ya nadie usaba desde 6l R), `sal_hint`, `agui_plan`, `agui_sub`, `agui_t`, `f_hours`.

### 6o.8 · Pruebas (`pruebas/v766test.py`, un archivo por punto en `pruebas/v766/`)

Escritas por quien construye (no había otro agente para escribirlas; se dice en `_v766.py`). Los números esperados salen de este spec y de las fórmulas del borrador, con modelos en Python escritos aparte (K1, K2, K5), nunca de la pantalla. Cada una se vio fallar con la v7.65 (`015aad1`) y con su mutante (K6, `pruebas/v766/mutantes.py`).

| Prueba | Qué mira | Mutantes que la tumban |
|---|---|---|
| `t66-dia` | K1: «Por día» con su modelo, los casos fijos del borrador y escenarios al azar (semilla 766); la hoja; = Tu mes, arriba y Hoy; invariantes | M1 días que faltan, M2 `round`, M3 `st = 1000`, M4 `st = 100` en dólares, M5 salario sin redondear, M6 días del mes del calendario, M7 la hoja con `round` |
| `t66-c5` | C5: sin cajita en los cuatro casos y la de los días sola y ancha | la cajita con «unos ₡0» |
| `t66-semana` | C7: sin «por semana» en Tu plata ni en el recorrido; los dos consejos; los textos de 6o.7 en es y en | `ct_mn1_b` viejo |
| `t66-ing` | K2: las tres cajitas, «Cada mes» = Tu mes = Ajustes en los 7 ejemplos, con céntimos y 8 cifras; C13 con 31 en noviembre y febrero; C32; textos que salen; «Cambiar», «Guardar» y «Atrás» | el aguinaldo sin `aguiYear`; el salario + 1 al guardar; el día sin redondear |
| `t66-sug` | K2: C15 y C33 con los casos del borrador | «Para vos» como hoy; C15 de la versión 3; `targetDebt()` |
| `t66-guardar` | guardar en la hoja = guardar en Ajustes (mismo `S`) con «1.234.567», «₡700,000», «15,5», «31» y 0 | el salario + 1 |
| `t66-u6` | K5: las pruebas 1–13, 15–17 de U6 (sin la 14 ni la mitad de U5 de la 17, C29), la revelación = Hoy = el centro de «Debés en total», `S.hours = 260` en ¿Y si…?, Armá tu plan, CSV e historial | 4,33 o 4 semanas, `floor`, revelación con 173, `onbFinish` con 173, aviso con 173, Ajustes que guarda siempre |
| `t66-u6aj` | C30 y C31 | «0 h»; Ajustes que recorta a 112 |

**Pruebas viejas que se rompen a propósito** (K6): `rtest.py` r13 y `v734test.py` esperan «Por semana»; las de la bienvenida de 3 pasos (búsqueda de U6, «Paso N de 3», `onbStep=5`); se ponen al día en el commit del cambio, y el mensaje dice por qué.

**Orden de los commits:** este spec → las pruebas (vistas fallar con `015aad1`) → 6o.1 → 6o.2 → 6o.3 → caché `homecoming-v7.66`.

**No comprobado:** iPhone (la letra de Apple, Safari) y WebKit, salvo donde una prueba diga lo contrario.

---

## 6p, v7.66.1 (21 oct) · Arriba: el encabezado, la barra de estado y «Cambiar»

**Qué dijo Wilmer (21 oct, iPhone 17 Pro Max, instalada, de noche, en la bienvenida):** «el app se ve muy arriba, está chocando con la parte de arriba y el logo, el idioma y la luna-sol se ven borrosos en la parte de arriba». Después mandó otra captura, instalada y de noche, con la hoja de «Tarjeta BAC» abierta sobre Deudas.

### 6p.1 · Más aire arriba (A2) — DECIDIDO (Wilmer, 21 oct, 08:39:04Z = 2:39 a. m. CR: «A2»)

**Por qué:** lo borroso es el desenfoque que iOS 26 dibuja arriba de la pantalla (el «scroll edge effect»), no algo de la página. Medido en la captura de Wilmer: el borde de los botones se va afinando hacia abajo y queda nítido desde y≈96 (px de la pantalla en CSS), unos 34 px debajo de donde termina la barra de estado (y≈62). Los botones empezaban 12 px debajo de la barra, así que su parte de arriba caía en el desenfoque. Ninguna regla de CSS ni meta lo apaga (código de WebKit: `LocalFrameView::fixedContainerEdges`, `WKWebView`).

**Qué cambia:**
- a. El encabezado deja **48 px** entre la barra de estado y lo de arriba (logo, luna o sol, idioma, ajustes), en vez de 12. Pasa cuando el teléfono da espacio de barra (inset) y siempre en la app instalada (`display-mode: standalone`), porque en el iPhone de Wilmer la instalada parece dar inset 0 con la barra opaca y el desenfoque igual entra unos 34 px en la página. Abajo del encabezado no cambia nada. En la compu, y en Safari sin inset, queda como hoy (12 px).
- b. En Android instalada también baja 48 px (la página de opciones se lo dijo a Wilmer).
- c. El recorrido, cuando corre la página, deja lo iluminado debajo de ese aire (barra + 48 px), no pegado a la barra.

Opciones que no se eligieron: A1 40 px, A3 56 px, B franja fija del color del fondo.

### 6p.2 · La página no se sube bajo la barra al abrir una hoja (sin cambio a la vista)

El candado que deja la página quieta (6l T4c) fija el `body` con `position:fixed`, y el espacio de la barra estaba en `:root`, que un `body` fijo no respeta. **Medido en Chromium con el inset simulado (62 px):** al abrir una hoja, una confirmación o el recorrido, el encabezado pasaba de y=62 a y=0, debajo de la isla. **En el iPhone de Wilmer, instalada, no pasa** (su captura con la hoja de «Tarjeta BAC» abierta, 21 oct: el encabezado está donde siempre). El arreglo (el espacio de la barra pasa al `body`) es por Safari u otros teléfonos que sí den el inset, y no cambia nada con inset 0 (prueba E de `v7661test.py`). El recorrido, igual: medía 14 px desde el borde de la pantalla sin contar la barra.

### 6p.3 · «Cambiar» a la derecha en «Sus datos» de la hoja de una deuda — confirmado (Wilmer, 21 oct, 08:39:26Z: «Las dos, correcto»)

En la hoja de una deuda, «Cambiar» quedaba a media fila y el dibujo del sobre se montaba en la esquina de la caja «Sus datos» (captura de Wilmer: «Cambiar» termina en x≈620 de 921 y los montos en x≈835). Causa, medida en Chromium a 440, 390 y 320 px con los datos de ejemplo: el dibujo flota a la derecha (`.card-art`) y la fila de «Sus datos» (`.dv-h`, flex) se encoge a su lado; «Cambiar» terminaba 93 px antes que los montos y el dibujo tapaba 22 px de la caja, en las tres deudas. Arreglo: la caja «Sus datos» empieza debajo del dibujo (`clear`); el dibujo no se mueve (6m.6: chico arriba a la derecha) y «Cambiar» queda a la derecha, como pide 6m.2 d. La caja baja unos 25 px. La hoja del gasto del año (`.yv-h`) y las demás hojas con dibujo y «Cambiar» ya estaban bien (medido).

### 6p.5 · Sin el ícono «?» en «¿Cómo funciona esta pantalla?» — DECIDIDO (Wilmer, 21 oct, 08:48:57Z: «Quitar el signo de pregunta de cómo funciona esta pantalla»; 08:49:53Z: «No no, perdón, el icono hay que quitar»)

Se quita el circulito con «?» que iba antes del texto en las cuatro pestañas (6m.8 y 6m.11, LENGUAJE 10; regla `.how::before`). El texto `ct_help` queda igual, con sus signos: «¿Cómo funciona esta pantalla?» y «How does this screen work?». La fila queda alineada como las otras filas fuera de tarjeta: el texto empieza en el margen (20 px); con el ícono empezaba en 58 px (medido a 440 y 390 en las cuatro pestañas).

### 6p.6 · «Tu ahorro de emergencia está abajo.» (desde la v7.83.1, 6z.3: «está en Progreso.») — DECIDIDO (Wilmer, 21 oct, 08:51:44Z: «Tu ahorro de emergencia sigue aquí más abajo - no / Tu ahorro de emergencia, está abajo - si»; 08:52:36Z, sobre la coma: «Sin coma da igual»)

El consejo del recorrido de Tu plata (`ct_mn1_b` y `ct_mn1n_b`, aprobados en 6o.7) cambia solo su última oración, en las dos claves:

| | Antes (6o.7) | Ahora |
|---|---|---|
| ES | Tu ahorro de emergencia sigue aquí, más abajo. | Tu ahorro de emergencia está abajo. |
| EN | Your emergency savings are still here, further down. | Your emergency savings are further down. |

Sin coma entre sujeto y verbo, como confirmó Wilmer. El inglés lo revisa Wilmer después (lista de 24 h). Corrección del inglés en la revisión (21 oct): primero quedó «Your emergency savings are below.», pero «savings are below» suelto se lee como «por debajo de la meta»; queda «further down». El español no cambia. `pp_ct_mn1_b` es del PRO y no está en esta rama. Al unir la v7.66.1 en el PRO (26 oct), `pp_ct_mn1_b` cambia su última oración igual, en español y en inglés: «Tu ahorro de emergencia está abajo.» / «Your emergency savings are further down.».

### 6p.7 · «Marzo» con mayúscula en la cajita «Mes» del gasto del año — DECIDIDO (Wilmer, 21 oct, 08:53:42Z: aceptó que los meses dentro de frases van en minúscula; 08:54:17Z, sobre la hoja «Gasto del año · Riteve», cajita «Mes · marzo»: «Aqui si quiero»)

Regla: cuando el valor entero de una cajita es solo un mes, va con mayúscula inicial («Marzo»), como «Cada año» en la cajita de al lado. Dentro de frases sigue en minúscula («Se paga en marzo: faltan 5 meses.», «hasta marzo.»). En la v7.66.1 el único caso es la cajita «Mes» de la hoja del gasto del año (`shYearlyView`); `monthName` y `month_names` no cambian (las frases los usan). En inglés ya iba con mayúscula.
Otros lugares donde un mes va solo, que no son cajitas y no cambian sin decisión: la línea chica debajo del nombre en la lista de gastos del año de Tu plata («marzo»), y las opciones de «Mes en que se paga» en la hoja para anotar o cambiar un gasto del año («enero» … «diciembre»).

### 6p.8 · «… al mes durante {n} meses, hasta {month}.» en la hoja del gasto del año — DECIDIDO (Wilmer, 21 oct, 08:57:06Z: «A», a la pregunta A «₡2,417 al mes durante 6 meses, hasta marzo» o B dejarlo como está)

La línea `yv_start` de la hoja del gasto del año dice cuántos meses dura el ahorro. La cuenta no cambia: `n` es el mismo divisor del monto al mes (`start = ⌈monto ÷ n⌉`, con `n` = meses que faltan + 1), sacado de la misma variable.

| Clave | ES | EN |
|---|---|---|
| `yv_start` (cambia) | Si empezás hoy de cero: {amount} al mes durante {n} meses, hasta {month}. | If you start from zero today: {amount} a month for {n} months, until {month}. |
| `yv_start_one` (nueva) | Si empezás hoy de cero: {amount} al mes durante 1 mes, hasta {month}. | If you start from zero today: {amount} a month for 1 month, until {month}. |

Antes: «Si empezás hoy de cero: {amount} al mes hasta {month}.» / «If you start from zero today: {amount} a month until {month}.». Hoy la línea solo sale cuando faltan meses (`n` ≥ 2); la forma de 1 está para que no quede una frase rota si cambia esa condición. Ejemplo (21 oct, Riteve ₡14,500 en marzo): «Si empezás hoy de cero: ₡2,417 al mes durante 6 meses, hasta marzo.». El inglés lo revisa Wilmer después (lista de 24 h).

### 6p.9 · Rayas: una sola entre filas, ninguna de fondo al final — DECIDIDO (Wilmer, 21 oct, 09:00:19Z, con captura de Progreso › «Historial de pagos»: «Mira que donde termina carro hay una línea, y luego sigue la otra línea de los pagos. No pase que donde termine el carro o en cualquier tarjeta. Se quita esa tarjeta, la línea de fondo, perdón. … quita la línea del fondo.»; 08:58:42Z, sobre la hoja de una deuda abierta desde un pago: «Que pasó con las líneas»; 09:13:12Z, sobre el pago marcado: «A»)

Regla: entre las filas de una lista va una raya. La última fila no lleva raya de fondo cuando después no sigue nada hasta el borde de su tarjeta, hoja o pantalla. Nunca dos rayas seguidas: una fila y la puerta que la sigue comparten una sola. Vale para toda la app, no solo Progreso.

a. **Doble raya.** Medido en Chromium, a 390 y 440 px, de día y de noche, en las 4 pestañas, 38 hojas y los 6 pasos de Armá tu plan, con los datos de ejemplo. Solo pasa en Progreso › «Historial de pagos»: la raya de la última fila (Carro) y la de arriba de «Ver los 5 pagos ›» quedan a 13 px, sin nada entre ellas. Causa: `.row-btn:last-of-type` no quita la raya de la última fila, porque las puertas de abajo también son `<button>`; y la puerta de una tarjeta (`.card .door`) trae su raya arriba. Arreglo: la puerta que sigue a una fila no lleva raya ni margen arriba; comparte la raya de la fila.
b. **Raya de fondo al final.** Pasa en tres lugares, los tres la última puerta de un bloque de puertas (`.doors`) que no tiene nada después:
   - en «Más» de Ajustes, debajo de «Borrar todo y empezar de cero», que es lo último de la hoja;
   - en el paso 4 de Armá tu plan, debajo de «¿Cuál me conviene? ›»;
   - en Ajustes, debajo de «Más ›», que es lo último de la pantalla (y de la hoja de Ajustes que se abre desde Armá tu plan). Este lo halló la revisión del 21 oct: la regla lo quita porque es la misma forma; la prueba L no lo mide, porque fuera de Armá tu plan Ajustes se dibuja en `#view` y no en `#sheet` (pendiente para el lunes; desde 0be479da, 29 oct, K011, la prueba L también mide Ajustes en `#view`, vista `pantalla:ajustes`).
   Arreglo: la última puerta del último bloque no lleva raya de fondo; la de arriba queda, como la puerta de una tarjeta.
c. **Pago marcado (A, 09:13:12Z).** En la hoja de una deuda abierta desde un pago de Progreso, el pago tocado:
   - lleva fondo celeste suave (`--accent-soft`);
   - no lleva caja redondeada ni relleno a los lados, así que su texto queda alineado con el de las otras filas;
   - lleva su raya debajo, como las demás filas; la última fila no lleva.
   Antes la caja redondeada tapaba las puntas de la raya y corría el texto 10 px. La fila de la deuda tocada en el anillo de «Lo que debés, deuda por deuda» es el mismo patrón (`#sheet .ring-rows .row-btn.dh-on`) y se arregla igual.
d. **No cambian, quedan para Wilmer.** En dos hojas la última fila de una lista lleva raya, pero debajo sigue un párrafo de la misma hoja, no el borde:
   - «Por día», debajo de «Redondeado»;
   - «Qué podés mover», debajo de «Revisar lo básico».
   La raya separa la lista del párrafo. Si la regla también las cubre, lo decide Wilmer. La prueba las lista como información.

Prueba: `v7661test.py`, grupo L (a 390×844 y 440×956, de día y de noche). No comprobado en iPhone: lo último lo mira Wilmer.

### 6p.4 · Pruebas y lo no comprobado

`pruebas/v7661test.py`, con el inset simulado por CDP (`Emulation.setSafeAreaInsetsOverride`, solo Chromium), de noche y de día: A el aire de 48 px a 440×956 en la bienvenida, Hoy y Armá tu plan; S lo mismo como instalada con inset 0; B sin salto con hoja, confirmación y recorrido; H el recorrido a 402×874 deja lo iluminado debajo del aire; J «Cambiar» a la derecha (±2 px de los montos) y K el dibujo sin tapar ninguna caja, en todas las hojas, a 440, 390 y 320; guardas C, D, E, F y G. Falla con `ab39654`.

**No comprobado en iPhone:** cuánto inset da iOS de verdad (la captura con la hoja abierta apunta a 0 en la instalada), que 48 px quede fuera del desenfoque en el teléfono (Chromium no lo dibuja), y la instalada en Android.

---

## 6q. v7.70 · PRO

**Fuente:** el borrador del bloque de spec, versión 6 (`docs/investigacion/2026-10-20/v770/spec-v770-borrador.md` de la rama `claude/dreamy-faraday-wt46rh`), con las reglas de la cuenta de `docs/propuestas/2026-10-15-pro-reglas.md` (R1–R17, R2b y R10b) de la misma rama. Las citas `index.html:N`, las marcas y la historia de cada decisión siguen en el borrador; aquí va lo que se construye. Se construye sobre la v7.66 publicada en `beta-prueba` (`ab39654`). **Las respuestas de Wilmer mandan sobre el resto del borrador** y van con sus palabras:

- **Tanda PRO, 20 oct, 16:28:14Z (10:28 a. m. CR), hilo de App** (página https://claude.ai/artifact/37DNpi1Ag952Uq7qq8w5xv): «P1 A · P2 A · P3: 1 A, 2 B · P4 A · P5 A · P6 A · P7 A · P8 A · T: A». Con la nota: «por ahora aprobado pero necesito que recordés que hay que diseñar todo lo que se haga con el diseño de cajitas y veo cosas que no tienen cajitas y mucho texto. Cuidado al detalle, no quiero sloppyness. Revisa y me avisas». Las reglas y las cuentas quedan aprobadas; la forma de cada pantalla la decidió la tanda de cajitas.
- **Tanda de cajitas, 20 oct, 18:57:34Z (12:57 p. m. CR), hilo de App** (página https://claude.ai/artifact/FK1nbUKd3h1wHQnxPyVxHZ, 25 preguntas; informe `/mnt/project-files/app/v770/cajitas-pro-revision-2026-10-20.md`): «Cajitas: todo lo recomendado, salvo 2 B · 6 B · 8 B». Nota: «20a hay que cambiar el color de esas cajitas». Queda: 1 A, 2 B, 3 A, 4 A, 5 A, 6 B, 7 A, 8 B, 9 A a 24 A, 25 B, y los dos arreglos sin letra (el botón de «Gastos del año» con aire; la «›» con aire). 2 B, 6 B y 8 B quieren decir «dejarlo como está hoy».
- **Color de la 20 A, 20 oct, 21:38:24Z (3:38 p. m. CR)** (página https://claude.ai/artifact/93ceT91qQ1KkAKYzhsD8mq): «Color de las cajas de la quincena: A». Las cajas de la hoja de la quincena van de papel (`--ink`) con borde fino (`--hair`), como las cajitas «Por quincena» de Tu plata. Sin color nuevo.

**Regla de diseño (nota de las 16:28Z):** toda pantalla nueva del PRO va con cajitas (6m.2, 6m P16, 6n.10, 6n.11) y poco texto. Las filas («Anotar a mano ›») y los botones («Pegar lo del banco») son puertas y acciones: siguen la regla de las filas.

### 6q.1 · Qué entra y qué no

**Entra** (E1–E24 del borrador; todas aprobadas o con su A):
- El PRO dentro de Tu plata, como la maqueta Q (PRO-1 A, 15 oct, 06:53Z). La página aparte `app/presupuesto.html` (6k) no entra.
- La entrada: una fila al final de Tu plata, arriba de «¿Cómo funciona esta pantalla?» (PF1 C). Con el PRO apagado: «[PRO] Anotá lo que gastás ›», con la etiqueta de 44 px. Con el PRO prendido, «Presupuesto PRO · Activo ›», sin etiqueta (Q8 A).
- La etiqueta «PRO» hecha en código: sin relleno, letra y aro de 2 px en `--accent`; 44 × 44 en la fila y 72 × 72 arriba de la hoja del PRO; sin dorado (Q5, Q9 «D contorno», Q4 A).
- «Activar el PRO» solo lo prende: no se cobra nada (CLAUDE.md: en la beta no se cobra).
- Pegar el aviso del banco con «Pegar lo del banco»: el gasto cuenta apenas se pega (PF2a A, PF2c A); guarda de dónde vino (`src`, pf2c-b A); la fecha es el día en que se pega (PRO-5 A).
- «Anotar a mano ›» como salida, **al final de Tu plata, justo arriba de «Presupuesto PRO · Activo»** (PRO-4 A «si pero que esté abajo mejor, arriba está muy atravesado»; **P2 A**).
- Los grupos Comida, Pasajes o gasolina, Recibos (salen de lo básico) y Gustitos y Sin grupo (salen de lo que te queda) (PF-TXT A, PRO-3 A). De lo básico solo cuenta lo que te pasés (PRO-3 A).
- «Lo que te queda», el total de «Tu mes» y Hoy no cambian al anotar (PRO-2 A).
- La cajita «Por semana» en lugar de «Por día» (S2 «S2a · 2 con lo gastado», PRO-2 A).
- Dentro de «Tu mes»: las barras, «Esta semana» y las dos cajitas de la quincena (PF4 B, PF2b A, Q2 A, Q1 A).
- La quincena: dos cajitas sin rojo que abren la misma hoja (PF3 A, Q2 A, L32 9b), en color papel con `--hair` (8e 10 A); la de hoy resta lo anotado desde el 1 o el 16 (PRO-6 B y la cuenta, «Aprobar», 15 oct, 07:26Z); «Pasá…» hasta el 15 con lo que de verdad queda (8e 12 A); la hoja dice desde cuándo cuenta (8e 13 A).
- La quincena se pide en la hoja del ingreso, al «Cambiar», solo con el PRO.
- La puerta de «Lo básico» (L32 11b) abre la hoja del PRO.
- **De la tanda PRO, fuera del PRO:** P6 A (6q.9 a), P7 A (ya está: «Tus deudas» con el estado en la línea chica, v7.65.1) y P8 A (6q.9 b, B1).
- **De la tanda de cajitas, fuera del PRO:** 1 A en «Por día», 3 A, 4 A, 5 A, 7 A, 13 A, 22 A, 23 A, 24 A y 25 B (6q.8).

**No entra:** la página aparte del presupuesto; el buzón con servidor y la app nativa (PF2c A); «Por confirmar», la barra de la semana y el «Cuadre de la semana» (PF2a A, PF2b A); la quincena con su propio día de pago y «Por semana» por quincena (8e 13 A, opción 3); leer avisos en dólares, euros o libras (T4 A); `S.pro` en el respaldo cifrado (no está en `SH_KEYS`; el respaldo está apagado en la beta, T056); cobrar; Deshacer al quitar un gasto (T23 A); cambiar el monto o la fecha de un gasto (T11 A); los gastos en el CSV (T19 A); un «Ejemplo del PRO» en los datos de ejemplo (T15 A). Los textos de las maquetas que no se usan (`pf_b_hint`, `pf_later`, `pf_pend_*`, `pf_wk_left`, `pf_wk_over`, `pf_k_*`, `pf_q_two`, `pf_q_left_amt`, `pp_door`, `pp_spent_eb`, `pp_spent_in`, `pp_from`, `pp_g_q`, `pp_none`, `pp_total`, `pp_off_see`, `pf_seal_alt`, `pp_rm`, `pp_short_amt`) no se cargan en el diccionario.

### 6q.2 · Las reglas de la cuenta (R1–R17, R2b y R10b; todas aprobadas: P1 A y «T: A», 16:28:14Z)

Notación: `inc`, `ess`, `debt`, `fund` y `yr` son las cinco partes de `monthParts()`, en colones enteros; `free = inc − ess − debt − fund − yr` (`freeCash()`). `L` y `N`: último y siguiente día de pago (`paydays()`). `d` = `daysToPayday()` (de la medianoche de hoy a `N`, redondeado, nunca menos de 1; el día de pago, el período entero). `st` = 1000 en colones y 1 en otra moneda. Las fechas se comparan como texto `AAAA-MM-DD`, en la hora del teléfono. Todo monto se muestra con `money()`; un negativo lleva «−» (U+2212) pegado (6l T6).

- **R1 · Qué es un gasto** (T5 A). `{id, d, a, k, g, m, src}` en `S.pro.g`: `d` fecha `AAAA-MM-DD` que existe; `a` entero, 1 ≤ a < 10¹²; `k` ∈ `com`, `pas`, `rec`, `gus` o `''` (Sin grupo); `g` = `b` para `com`, `pas` y `rec`, `q` para `gus` y `''`: se guarda y se escribe de nuevo al cambiar `k`; **manda `k`**: si el `g` guardado no calza, la cuenta usa el de R3; `m` el comercio, 0 a 60 caracteres; `src` ∈ `pegado`, `mano` (y `buzon`, `app`, `ejemplo`, que la v7.70 no escribe).
- **R2 · Cómo entra un gasto pegado** (T2 A, T3 A, P4 A).
  - Cuenta apenas se pega; el grupo viene marcado con el del último gasto del mismo comercio, o Sin grupo.
  - Marcas de colones: «₡», «¢», «CRC», «colones», «colon» y «colón», sin importar mayúsculas ni tilde; «colon» y «colón» en singular solo justo después de un número (Paseo Colón es un lugar).
  - El número, pegado a la marca o con espacios: (a) 1 a 3 cifras y uno o más grupos de exactamente 3 cifras separados con punto, coma, espacio o espacio duro, o (b) cifras seguidas; al final, opcional, punto o coma y 1 o 2 cifras. No empieza ni termina pegado a otra cifra o letra, ni pegado a «/», «:» o «-» (por ninguno de los dos lados: lo de N1 del borrador, sin fuente, no cambia T2). Un punto o una coma sin cifra después no es del número.
  - Qué número: las marcas en el orden del texto; para cada una, primero el número de después y si no, el de antes; vale la primera marca que tenga alguno.
  - Se quitan los espacios, se lee con `numS` y se redondea (`Math.round`). Vale si 1 ≤ a < 10¹². Sin lookbehind (regla 5).
  - Sin monto que valga: no se anota; se abre «Anotar a mano» con «No encontramos el monto en lo que pegaste.» (PRO-4 A).
  - El comercio: lo que sigue a « en », hasta « el » con un número, hasta un signo de puntuación con espacio o hasta el final; espacios juntados, en mayúsculas, hasta 60. Siempre con `esc()`.
- **R2b · La moneda** (T4 A). Pegar solo anota con la app en colones (`S.cur` vacío o «₡»). Con otra moneda no se lee nada: se abre «Anotar a mano» con «Con la app en otra moneda, por ahora no leemos avisos.».
- **R3 · De dónde sale cada grupo** (PRO-3 A). Comida, Pasajes o gasolina y Recibos, de lo básico (`g = b`); Gustitos y Sin grupo, de lo que te queda (`g = q`).
- **R4 · El período** (T1 A). Un gasto cuenta si `L ≤ d ≤ hoy`. Los de antes de `L` se quedan guardados y no cuentan; uno con fecha futura (de un archivo) no cuenta hasta su día. Vale para R5, R7 y R9; R8 cuenta desde el lunes y R10b desde el 1 o el 16.
- **R5 · Lo gastado** (PRO-3 A). `B = Σ a` del período con `g = b`; `Q = Σ a` con `g = q`; **`G = Q + máx(0, B − ess)`**. Todo entero.
- **R6 · «Lo que te queda» no cambia** (PRO-2 A): el número grande, el total de «Tu mes», Hoy y el paso 3 de Armá tu plan siguen siendo `free`.
- **R7 · «Por semana»** (S2, PRO-2 A, T6 A): ver N2 y N3.
- **R8 · «Esta semana»** (PF2b A, T21 A): ver N4.
- **R9 · Las barras** (L32 10b, PF4 B, T7 A, T22 A): ver N5.
- **R10 · La quincena del plan** (PF3 A, T9 A, T10 A): ver N6.
- **R10b · La quincena de hoy** (PRO-6 B, «Aprobar» 07:26Z, 12 A, 13 A, P3 «1 A, 2 B» y cajitas 11 A y 12 A): ver N7 a N10.
- **R11 · Quitar o cambiar** (T11 A, T23 A; con cajitas 16 A). «Quitar» pregunta antes («¿Quitar este gasto de {amount}?») y no tiene Deshacer. El grupo se cambia tocándolo; tocar el marcado lo deja Sin grupo; `g` se recalcula. El monto y la fecha no se cambian: se quita y se pega otra vez. Desde la hoja «Esta semana», cada gasto se toca entero y abre su hoja, que tiene «Quitar» y el grupo (16 A).
- **R12 · Cambio de día de pago** (T12 A). `L`, `N` y `d` salen del día nuevo; los gastos no cambian de fecha; cuenta lo que cae en el período nuevo.
- **R13 · Sin lo básico, sin salario o sin gastos** (T13 A). Sin lo básico (`ess = 0`) o sin salario (`inc = 0`), del PRO solo queda la fila (prendido: «Presupuesto PRO · Activo ›»): ni «Pegar», ni «Anotar a mano», ni cajita, ni barras, ni «Esta semana», ni quincena. Sin gastos, `G = 0`: la cajita da su cuenta, las barras de lo básico y del total van vacías y no hay «Esta semana».
- **R14 · PRO apagado, ejemplos, borrar todo y archivos** (T14 A, T15 A, T16 A; H1, H4, H8). `S.pro = {on, g, q}`; prendido es `S.pro.on === true`. Con el PRO apagado, Tu plata es la de la v7.70 sin el PRO (70-Q2) y los gastos se quedan guardados. «Borrar todo» borra los gastos y apaga el PRO. Cargar un ejemplo deja la lista vacía y la quincena sin anotar, deja `on` como estaba, y antes pregunta si hay gastos anotados (sin meter `S.pro` en `dataSig`). La copia en archivo lleva `S.pro`; al leerla, cada gasto roto (`__proto__`, fecha rota, monto que no vale, grupo desconocido, `src` raro) se descarta y lo demás entra; `S.pro.q.a` que no cumple 0 < a < `inc` no cuenta.
- **R15 · Redondeo y moneda** (T5 A). Cada gasto en unidades enteras; sumas enteras; R7 hacia abajo; R10 con la regla de mitades. En otra moneda, a mano: «3.75» guarda 4 y «0.40» no se anota.
- **R16 · Montos que no valen** (T5 A). 0, negativo, vacío, NaN, infinito o 10¹² o más no se anota; si llega de un archivo, no cuenta. Nunca «₡-0».
- **R17 · Hoy** (PRO-2 A). Hoy no cambia con el PRO.

### 6q.3 · Los números (N1–N11)

- **N1 · El monto de un gasto.** Pegado: R2. A mano: `Math.round(numS(campo))`, el mismo campo de monto de toda la app (`data-amt`, con la coma de miles de 6l M; T17 A). Vale si 1 ≤ a < 10¹². Es el mismo en la hoja del gasto, en su fila de «Esta semana» y en lo que suma en N3, N4, N5 y N7.
- **N2 · La cajita «Por semana»** (con el PRO, `ess > 0`, `inc > 0` y `free > 0`; si no, no hay cajita y la de los días va sola y ancha). `r = free − G`.
  - `r < 0`: rótulo «No alcanza por», número `−r`, sin rojo.
  - `d < 7`: rótulo «Hasta el {día de pago}», número `⌊r ÷ st⌋ × st`; ese día, la cajita de los días va sin su línea «hasta el {día}» (cajitas 3 A).
  - Si no: `por día = ⌊r ÷ d⌋` y `semana = ⌊7 × por día ÷ st⌋ × st`, con el rótulo «Por semana».
  - El número va **sin «unos»** (cajitas 1 A) y debajo «con lo anotado». Con un monto de ₡0 con `r ≥ 0`, dice «₡0» (T6 A). El rótulo «Hasta tu día de pago» de la cajita de al lado no cambia (cajitas 2 B).
  - Igual a: el último número de su hoja (N3); `−r` = el «No alcanza por» debajo del total de «Tu mes» (N5).
  - Ejemplos: `free` ₡650,000, `G` ₡35,000, hoy 20 oct, día de pago 30 → `d` 10, `r` ₡615,000, por día ₡61,500, semana ₡430,000; hoy 25 oct → «Hasta el 30 · ₡615,000». Con `d` = 20: `r` ₡2,859 da ₡0 y ₡2,860 da ₡1,000. Por día ₡999 da ₡6,000 y ₡1,000 da ₡7,000.
- **N3 · La hoja «Por semana»** (cajitas 15 A: 2 × 2 y una frase corta). Título «Por semana» y cuatro cajitas celestes: «Lo gastado» · `−G` (o ₡0) y «Te queda hoy» · `r`; «Por día» · `⌊r ÷ d⌋` · «entre {d} días» y «Redondeado» · semana. Con `d < 7`: «Lo gastado», «Te queda hoy» y una ancha «Hasta el {día} · ⌊r ÷ st⌋ × st · Redondeado» (70-Q4). Con `r < 0`: «Lo gastado» y «No alcanza por · −r» (70-Q3). Debajo, una frase: «De lo básico solo cuenta lo que te pasés.». `{d}` = el número de la cajita de los días. El último número = la cajita N2. «Lo que te queda» ya no va en la hoja (cajitas 13 y 6f).
- **N4 · «Esta semana»** (R8; cajitas 9 A). `lunes = hoy − ((día de la semana + 6) mód 7)`. `W = Σ a` de **todos** los gastos con `lunes ≤ d ≤ hoy` (los dos lados, sin cortar en el día de pago); `n` = cuántos tienen `k = ''`. Dentro de «Tu mes», dos cajitas de papel con borde fino: «Esta semana · {W} ›» y, si `n > 0`, «Sin grupo · {n} ›»; con `n = 0`, una sola cajita ancha. Las dos abren la hoja «Esta semana». Sin gastos esta semana, no hay cajitas (70-Q8). Salen `pf_week`, `pf_nog_1` y `pf_nog_n`.
- **N5 · Las barras de «Tu mes» y sus líneas** (barras de 12 px con los colores del carrusel de Deudas, `--ring-N`; solo con el PRO).
  - **Lo básico:** pinta `B ÷ ess` (0 a 100 %); la línea chica dice «Gastaste {B}» si `B > 0` (T8 A); con `B = 0`, sin línea chica (cajitas 23 A).
  - **Tus deudas:** con deudas con saldo, `Σ (paidTotal + part) ÷ debt` de las filas de `monthPayments()`; sin deudas con saldo, llena siempre que la fila sale (T7 A, T22 A). La línea chica, el estado (P7 A).
  - **Ahorro de emergencia:** lo agregado desde `L` ÷ el ahorro al mes, solo si es > 0 (la misma suma del ✓).
  - **Gastos del año:** sin barra.
  - **Total:** solo si `free > 0`: la barra pinta `G ÷ free` y debajo «Gastaste {G}» si `0 < G ≤ free` (se queda: cajitas 8 B) o «No alcanza por {G − free}» si `G > free` (`r_h_short`). Con `G = 0`, sin línea. Con `free ≤ 0`, sin barra ni línea.
  - El número va siempre en texto. Un pago de más llena la barra de deudas; no pasa de 100 %.
- **N6 · Las dos cajitas de la quincena, el plan** (con el PRO, «Por quincena» elegido, `0 < a < inc` guardado y `inc > 0`; T9 A, T10 A).
  - `a1 = mín(redondeo(a), inc)`; `a2 = inc − a1`. `e1 = ⌊ess ÷ 2⌋`, `e2 = ess − e1`; `y1 = ⌊yr ÷ 2⌋`, `y2 = yr − y1`.
  - `dA = mín(debt, redondeo(Σ peso de cada fila de `monthPayments()` que vence el 15 o antes, con `dueThisMonth`))`, haya o no deudas con saldo; `dB = debt − dA`. El peso de una fila: con deudas con saldo, la parte del plan del mes de esa deuda (campo nuevo `plan` de las filas, K5: en una fila sin pagar es `amount + part`; en una pagada, su parte de `monthSplit`), y en una deuda quitada o el pago de la bienvenida que no quedó en ninguna deuda, lo pagado (`paidTotal`), en el día de su fila. Sin deudas con saldo, cada fila pesa lo pagado (`paidTotal`).
  - El ahorro entero en la segunda. `q1 = a1 − (e1 + dA + y1)`; `q2 = a2 − (e2 + dB + y2 + fund)`. **Invariante: `q1 + q2 = free`.**
  - Pagar lo que pide el plan no mueve las cajitas si lo pagado desde el día de pago es igual al pago al mes (S1, S3). Si pagás tu última deuda con más de lo que pedía, lo de más pesa en la quincena en que vence (S4, S5).
  - Casos fijos (₡1,000,000 al mes, ₡300,000 del 1 al 15, lo básico ₡400,000, día de pago 30, pago al mes ₡50,000): S1 ₡50,000 / ₡500,000 antes y después; S3 ₡70,000 / ₡480,000 antes y después; S4 ₡50,000 / ₡500,000 → ₡20,000 / ₡500,000; S5 ₡70,000 / ₡480,000 → ₡60,000 / ₡480,000. Con la Tarjeta activa (₡1,000,000, mínimo ₡20,000, vence el 20) y una deuda quitada después de pagarle ₡300,000 el 5: ₡50,000 / ₡500,000 (sin el `mín`, −₡200,000 / ₡750,000); el pago de la bienvenida de ₡60,000 el 3: ₡50,000 / ₡500,000. Sin la Tarjeta: −₡200,000 / ₡500,000.
- **N7 · La cajita de la quincena de hoy** (R10b). `h = 1` si el día de hoy es 15 o menos; si no, 2. `I` = el 1 o el 16 del mes de hoy. `Bh`, `Qh` = Σ de los gastos con `I ≤ d ≤ hoy` y `g = b` o `q`. `eh = e1` o `e2`. `Gh = Qh + máx(0, Bh − eh)`. `qh' = qh − Gh`. La otra cajita dice su `qk` del plan. Cuenta desde `I` aunque `I < L`.
  - **Lo que se ve** (cajitas 11 A y 25 B): arriba de las dos, el rótulo «Por quincena»; las cajitas dicen **«Primera»** y **«Segunda»**, el número (la de hoy `qh'`, la otra `qk`, con signo, sin rojo) y debajo **«queda»** en las dos, siempre (sale «queda, con lo anotado»). Las dos abren la hoja de la quincena.
- **N8 · La hoja de la quincena** (13 A; cajitas 20 A y color A). Título «Por quincena». Dos cajas de papel (`--ink`) con borde fino (`--hair`), una por quincena, con su rótulo «Del 1 al 15» o «Del 16 al fin de mes» y sus filas adentro: Entra (`a1` / `a2`), Sale (`−s1` / `−s2`) y Queda; en la de hoy, entre Sale y Queda, «Lo gastado · desde el 1» (o «desde el 16») con `−Gh`, y Queda = `qh'`. Debajo de las dos, una sola vez, la misma frase que debajo de las cajitas (T20 A). Entra − Sale − Lo gastado = Queda = la cajita.
- **N9 y N10 · La frase debajo de las cajitas** (P3 1 A y 2 B, 12 A; cajitas 12 A). Una sola frase:
  1. **«Pasá {x} de la otra quincena.»** (desde el 16: ver 6ad.2) Con `Gh = 0` (nada que reste hoy), la del plan: si `q1 < 0` y `q2 ≥ −q1`, `x = −q1`; si `q2 < 0` y `q1 ≥ −q2`, `x = −q2`. Con `Gh > 0`: hasta el 15, con `q1'` y `q2` (si `q2 < 0` y `q1' ≥ −q2`, `x = −q2`; si `q1' < 0` y `q2 ≥ −q1'`, `x = −q1'`, P3 2 B); desde el 16, con `q1` y `q2` del plan.
  2. Si no sale «Pasá…»: **«Esta quincena no alcanza por {x}.»** (desde el 16: ver 6ad.2) cuando `qh ≥ 0` y `qh' < 0`, con `x = −qh'` (P3 1 A). Cuando sale «Pasá…», no sale «no alcanza» (cajitas 12 A). *(Cambia en 6an.6: del 1 al 15 tampoco sale si `q2'` < 0.)*
  - Casos: el plan de la pregunta N2 (₡1,000,000; ₡700,000 del 1 al 15; lo básico ₡400,000; ahorro ₡200,000; `q1` ₡500,000, `q2` −₡100,000): hoy el 20 sin gastos, «Pasá ₡100,000…»; hoy el 10 con ₡450,000 de Gustitos, cajita ₡50,000 y sin frase; con ₡520,000, cajita −₡20,000 y «Esta quincena no alcanza por ₡20,000.» *(cambia en 6an.6: como `q2'` = −₡100,000, desde la v7.97 la hoja no trae la frase y la cajita da −₡120,000 por 6an.5)*. Caso 1 de P3 (₡300,000 del 1 al 15, sin deudas, plan ₡100,000 / ₡300,000, ₡150,000 de Gustitos): «−₡50,000» y solo «Pasá ₡50,000 de la otra quincena.». Caso 2 con ₡2,500 de Gustitos: «−₡52,500» y «Pasá ₡52,500 de la otra quincena.».
- **N11 · «Anotado: {amount}» y «¿Quitar este gasto de {amount}?»:** el monto de N1 con `money()`.

### 6q.4 · Las pantallas (con las cajitas)

1. **Tu plata con el PRO prendido**, de arriba abajo:
   - El título y la frase de arriba «Lo que te queda y tu ahorro.» (cajitas 4 A, para todos).
   - La tarjeta «Lo que te queda» (igual).
   - La pareja de cajitas blancas: «Por semana» (N2) y «Hasta tu día de pago» (los días). Los dos rótulos ocupan lo mismo (2 renglones si uno los necesita: 25 B con 2 B, como C).
   - El botón ancho «Pegar lo del banco» (si hay lo básico y salario: R13).
   - «Tu mes» (N5): las filas con barras de 12 px; debajo del total, la frase del ✓ (cajitas 10 A, 70-Q1), «Qué podés mover ›» si toca (6n.7), las cajitas «Esta semana» y «Sin grupo» (N4) y la pareja de la quincena (N7) con su frase (N9).
   - El ahorro de emergencia y los gastos del año, como en 6q.8.
   - «Anotar a mano ›» (P2 A), «Presupuesto PRO · Activo ›» y «¿Cómo funciona esta pantalla?».
2. **Tu plata con el PRO apagado:** como sin el PRO, más la fila «[PRO] Anotá lo que gastás ›» con la etiqueta de 44, arriba de la ayuda.
3. **La hoja del PRO** (cajitas 14 A): etiqueta de 72, «Presupuesto PRO», **una frase** («Anotá lo que gastás y mirá cuánto te queda por semana.»), el precio en una línea gris chica sin caja («Precio en colones: por definir»), y «Activar el PRO» o «Apagar el PRO» y «Ahora no», del mismo tamaño y sin nada marcado. Salen `pp_off_2` y `pp_off_3`.
4. **La hoja de un gasto** (después de pegar, o al tocar un gasto en «Esta semana»): el comercio (con `esc()`) o el grupo como título, el monto grande, la fecha en palabras (`dateWords`), «Grupo» con los cuatro grupos en 2 × 2, del mismo ancho y alto, con más aire debajo (cajitas 17 A; tocar el marcado lo deja Sin grupo), la frase a 16 px de los botones: con grupo «Ya cuenta.» (P4 A), sin grupo «Ya cuenta, sin grupo.» (cajitas 18 A); «Quitar» y «Listo».
5. **La hoja «Esta semana»** (cajitas 16 A): el total de la semana en grande; si hay gastos sin grupo, una cajita celeste «Sin grupo · {n}»; cada gasto es una fila que se toca entera, con su «›», y abre la hoja del gasto; abajo, «Pegar lo del banco». Sin gastos: «Esta semana no anotaste nada.».
6. **La hoja «Anotar a mano»:** título «Anotar a mano», «¿Cuánto gastaste?», los grupos en 2 × 2 parejo (17 A) y «Anotar». La fecha es hoy; al tocar «Anotar» se cierra y sale «Anotado: {amount}» (T17 A). Cuando no se lee el aviso o la app no está en colones, se abre sola con el aviso arriba.
7. **La hoja «Pegar lo del banco»** (P5 A), cuando el teléfono no deja leer lo copiado: título «Pegar lo del banco», «Mantené apretado el cuadro y tocá «Pegar».», un cuadro y «Anotar» (lo pegado pasa por R2).
8. **La hoja «Por semana»** (N3). 9. **La hoja de la quincena** (N8).
10. **La hoja del ingreso con el PRO** (cajitas 19 A): con «Por quincena» anotado, una cuarta cajita «Del 1 al 15 · {a}», para que queden 2 × 2 («Cada mes» y «Día de pago» arriba, «Del 1 al 15» y «Aguinaldo» abajo), y la línea «Si te pagan por quincena, sumá las dos.» sale de la hoja cerrada. «Cambiar» suma «¿Cada cuánto te pagan?» con «Una vez al mes» y «Por quincena»; con «Por quincena», el campo «Lo que te llega del 1 al 15». Se guarda solo si 0 < monto < lo que te llega al mes.
11. **La hoja «Lo básico»:** la puerta «Anotá lo que gastás ›» (T18 A), que abre la hoja del PRO.
12. **El recorrido de Tu plata:** con el PRO y lo básico, el primer consejo usa `pp_ct_mn1_b` (cajitas 21 A: sin cambios).

Las cajitas de las hojas son celestes y sin «›» (no abren nada, 66-Q6); las de «Tu mes», de papel con `--hair`. Toda pareja de cajitas lado a lado tiene el mismo borde de arriba, el mismo alto y los números a la misma altura (regla de simetría de Wilmer, spec l. 1346; 25 B).

### 6q.5 · Los textos (P1 A: los 28; con los cambios de la tanda de cajitas)

| Clave | Español | English | De dónde |
|---|---|---|---|
| `pf_on` / `pf_off` | Activar el PRO / Apagar el PRO | Turn on PRO / Turn off PRO | PF-TXT A |
| `pf_active` | Activo | On | PF-TXT A |
| `pf_row` | Anotá lo que gastás | Log what you spend | PF-TXT A |
| `pf_tag` | PRO | PRO | PF-TXT A |
| `pf_paste` | Pegar lo del banco | Paste from your bank | PF-TXT A |
| `pf_grp` | Grupo | Group | PF-TXT A |
| `pf_g_com` · `pf_g_pas` · `pf_g_rec` · `pf_g_gus` | Comida · Pasajes o gasolina · Recibos · Gustitos | Food · Bus fares or gas · Bills · Little treats | PF-TXT A |
| `pf_nog` | Sin grupo | No group | PF-TXT A |
| `pf_a_hint` (cambia) | Ya cuenta, sin grupo. | It already counts, without a group. | cajitas 18 A |
| `pf_a_hint_g` | Ya cuenta. | It already counts. | P4 A |
| `pf_wk_h` | Esta semana | This week | PF-TXT A |
| `pf_none_wk` | Esta semana no anotaste nada. | You haven't logged anything this week. | PF-TXT A |
| `pf_q_left` | queda | left | PF-TXT A; 11 A |
| `pp_off_t` | Presupuesto PRO | PRO budget | PF-TXT A |
| `pp_off_1` | Anotá lo que gastás y mirá cuánto te queda por semana. | Log what you spend and see what's left per week. | PF-TXT A; 14 A |
| `pp_off_price` | Precio en colones: por definir | Price in colones: to be decided | PF-TXT A |
| `pp_off_no` | Ahora no | Not now | PF-TXT A |
| `pp_q_eb` | Por quincena | By paycheck | PF-TXT A |
| `pp_q1` / `pp_q2` | Del 1 al 15 / Del 16 al fin de mes | 1st to 15th / 16th to end of month | PF-TXT A (hoja de la quincena y hoja del ingreso) |
| `pp_q1s` / `pp_q2s` | Primera / Segunda | First / Second | cajitas 25 B |
| `pp_in` · `pp_out` · `pp_rest` | Entra · Sale · Queda | Comes in · Goes out · Left | PF-TXT A |
| `pp_move` | Pasá {amount} de la otra quincena. | Move {amount} from your other paycheck. | PF-TXT A |
| `pp_added` | Anotado: {amount} | Logged: {amount} | PF-TXT A |
| `pf_q_since_1` / `pf_q_since_16` | desde el 1 / desde el 16 | since the 1st / since the 16th | 8e 13 A |
| `px_wk_eb` | Por semana | Per week | P1 A |
| `pp_logged` | con lo anotado | with what you logged | P1 A |
| `pp_until` | Hasta el {payday} | Until the {payday} | P1 A |
| `pp_spent_k` | Lo gastado | Spent | P1 A |
| `pp_today` | Te queda hoy | You have left today | P1 A |
| `pp_over` | entre {n} días | over {n} days | P1 A |
| `pp_s2a_n` (cambia) | De lo básico solo cuenta lo que te pasés. | From your essentials, only what goes over counts. | cajitas 15 A |
| `pp_spent_amt` | Gastaste {amount} | You spent {amount} | P1 A; 8 B |
| `pp_rm_q` | ¿Quitar este gasto de {amount}? | Remove this {amount} expense? | P1 A |
| `pp_rm_aria` | Quitar el gasto de {amount} | Remove the {amount} expense | P1 A |
| `pp_q_ask` | ¿Cada cuánto te pagan? | How often are you paid? | P1 A; 19 A |
| `pp_q_m` | Una vez al mes | Once a month | P1 A |
| `pp_q_q` | Por quincena | Twice a month | P1 A |
| `pp_q_first` | Lo que te llega del 1 al 15 | What you get for the 1st to 15th | P1 A |
| `pp_ct_mn1_b` | Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por semana con lo que anotaste. Tu ahorro de emergencia está abajo. | It is what is left of the month for what is not in your essentials, and how much that is per week with what you logged. Your emergency savings are further down. | P1 A; 21 A; última oración como `ct_mn1_b` (6p.6, 26 oct) |
| `pp_add` | Anotar | Log it | P1 A |
| `pf_hand` | Anotar a mano | Log it by hand | P1 A |
| `pf_hand_q` | ¿Cuánto gastaste? | How much did you spend? | P1 A |
| `pf_noread` | No encontramos el monto en lo que pegaste. | We couldn't find the amount in what you pasted. | P1 A |
| `pf_onlycrc` | Con la app en otra moneda, por ahora no leemos avisos. | With the app in another currency, we can't read notices yet. | P1 A |
| `pf_q_short` | Esta quincena no alcanza por {amount}. | This paycheck is short by {amount}. | P3 1 A; 12 A |
| `pf_paste_hint` | Mantené apretado el cuadro y tocá «Pegar». | Press and hold the box, then tap Paste. | P5 A |

Ya en la app y se reusan: `mn_left_eb`, `mn_short`, `r_change`, `tour_done` («Listo»), `cancel`, `ct_help`, `eb_until`, `remove_short` / `wz_remove` («Quitar»), `r_h_short` («No alcanza por {amount}»), `day_eb` («Por día»), `day_round` («Redondeado»).

**Salen con la tanda de cajitas** (no entran al diccionario): `px_wk_about` (1 A), `pf_q_left_log` (11 A), `pf_week`, `pf_nog_1`, `pf_nog_n` (9 A), `pp_off_2`, `pp_off_3` (14 A), `pp_spent_sub`, `pp_x7`, `pp_s2a_b` (15 A).

### 6q.6 · Lo que se arregla sin letra (tanda de cajitas)

- El botón «+ Agregar un gasto del año» con aire a los lados: a 320 va en 2 renglones; a 390 y 440, en uno.
- La «›» con aire: ningún rótulo la toca (en inglés «16th to end of month» la rozaba).

### 6q.7 · Comprobaciones (C1–C11 del borrador)

Las comprobaciones C1 a C11 del borrador (sección 5) son la lista de la revisión de la matemática en xhigh, que hace otra sesión. Con P3 contestada, C7 suma los casos de P3 de N9 y N10. Las pruebas de quien construye van en `pruebas/v770test.py`, un archivo por regla en `pruebas/v770/`, con un modelo escrito desde este spec (`pruebas/v770/pro_ref.py`), nunca desde el JS de la app; cada una se ve fallar con la v7.66 (`ab39654`) o con un mutante.

### 6q.8 · La tanda de cajitas fuera del PRO (para todos)

- **1 A · Sin «unos».** La cajita «Por día» dice «₡1,300», sin «unos» (la hoja sigue con «Redondeado» · «unos {amount}»).
- **3 A.** Con menos de 7 días al pago y el PRO prendido, la cajita de los días va sin «hasta el {día}» (la de al lado ya lo dice).
- **4 A.** La frase de arriba de Tu plata: «Lo que te queda y tu ahorro.» / «What you have left and your savings.» (`sav_lead`).
- **5 A.** «Gastos del año» vacío: el rótulo, una línea de ejemplos «Marchamo, Riteve, clases, regalos de diciembre.» / «Car tax, inspection, school start, December gifts.» (`yearly_empty`) y el botón; sin el título «Los que llegan una vez al año» cuando está vacío.
- **7 A.** En inglés, la primera fila de «Tu mes» dice «Monthly income» (`brk_income`); el español no cambia.
- **13 A.** La fila del ahorro sin ahorro al mes: «Por apartar, lo que puedas» / «To set aside, what you can» en la línea chica (`mn_o_fund_any_s`), y la columna del monto vacía.
- **22 A.** «Ya pagué» de una compra a cuotas: debajo de «Cambiar la fecha», solo la fecha (`yp_sum_cuo` = «{date}»).
- **23 A.** «Tu mes»: las mismas filas con menos texto. Se quitan «Casa, comida, pasajes y recibos» (debajo de «Lo básico»), «Una parte cada mes» (debajo de «Gastos del año») y «al mes» debajo del monto del ahorro. La frase del ✓ sale de «Tu mes» y pasa al consejo «Tu mes» del recorrido: «Lo que te llega, menos lo que sale, es lo que te queda. El ✓ aparece solo cuando anotás el pago o lo que apartaste.» / «What comes in, minus what goes out, is what you have left. The ✓ appears only when you record the payment or what you set aside.» (`ct_mn2_b`).
- **24 A.** La sugerencia del aguinaldo no lleva la fila «A {name}» cuando da ₡0 (cierra 66-Q9).
- **25 B (con 2 B).** Las parejas de cajitas con un rótulo en 2 renglones y el de al lado en 1: la de la quincena lleva rótulos cortos («Primera», «Segunda»); las que no tienen rótulo corto (los días con «Hasta tu día de pago», «Siguiente paso» con «Entradas y salidas») van como C: los dos rótulos ocupan 2 renglones y los números quedan a la misma altura. Como C quiere decir que el rótulo corto también se parte en 2 renglones («Por / día», «Por / semana»): se corta lo más tarde posible y su número queda a la distancia de siempre del texto (6m.2), sin hueco. Una sola palabra no se parte: baja hasta el último renglón del otro rótulo, así su número queda a la distancia de siempre del texto (6m.2) y a la misma altura que el de al lado (70-Q24).
- **6 B.** La cajita del último paso del ahorro sigue con el monto. **2 B.** «Hasta tu día de pago» se queda. **8 B.** «Gastaste {G}» se queda debajo de «Lo que te queda» en «Tu mes».

### 6q.9 · P6 y P8 de la tanda PRO

- **a. P6 A (C1 de la revisión de la v7.65).** En «Ya pagué», con una compra a cuotas y un pago mayor que el saldo (`pr > saldo + 0,5`, cuando «Anotar el pago» no va a anotar), las dos cajitas dicen «—» y se quita «Sin intereses: todo lo que pagás baja la deuda.»; queda el aviso rojo.
- **b. P8 A (B1 de la revisión de la v7.65.1).** El sticker «Tres meses de ahorro» (y los de 1 y 2 meses), la tira de Progreso («faltan …») y «Siguiente paso» usan el mismo margen de medio céntimo: un escalón de N meses está cumplido si `S.fund.balance ≥ N × lo básico − 0,005`. Así, con ₡30,321.12 de ahorro y ₡10,107.04 de lo básico, el sticker se gana, la tira no dice «faltan ₡1» y la hoja de «Siguiente paso» dice su frase. **Cambia cuándo se gana un sticker: va a una ronda corta de Revisión aparte.**

### 6q.10 · Decisiones del que construye [70-Q] (sin pregunta; Wilmer las puede cambiar)

- **70-Q1.** La frase del ✓ (`mn_o_hint`): sin el PRO, 23 A la saca de «Tu mes» y la pasa al consejo «Tu mes» del recorrido (`ct_mn2_b`, que la trae con o sin el PRO). Con el PRO, 10 A: justo debajo de «Lo que te queda» y de su línea «Gastaste {G}» (8 B), antes de «Qué podés mover ›» y de «Esta semana», como en la foto «Con todo lo recomendado» de la tanda de cajitas. **Corregido el 21 oct:** la primera versión dejó la 10 A sin efecto, y Wilmer la aprobó («todo lo recomendado») con esa foto: 10 A es de «Tu mes» con el PRO y 23 A de «Tu mes» sin el PRO.
  - **DECIDIDO (Wilmer, 27 oct 09:03Z, tanda del lunes, https://claude.ai/artifact/TVH39uNUzwMhhWAgSSHDdm, pregunta 1: «1 Sí»).** La frase del ✓ sale una sola vez. Cuando «Tu mes» la trae (PRO prendido con lo básico y lo que te llega anotados, `pfReady()`), el consejo «Tu mes» del recorrido va sin ella: «Lo que te llega, menos lo que sale, es lo que te queda.» / «What comes in, minus what goes out, is what you have left.» (`ct_mn2p_b`, la maqueta de la tanda). Sin el PRO, o con el PRO sin lo básico o sin lo que te llega, no cambia nada: el consejo sigue con la frase (`ct_mn2_b`).
- **Barritas de «Tu mes» (R13) — DECIDIDO (Wilmer, 27 oct 09:03Z, misma tanda, pregunta 2: «2 B»).** Solo con el PRO, como están (`pfReady()`). Sin el PRO no hay barritas. No cambia código.
- **70-Q2.** Lo de la tanda de cajitas que no es del PRO (6q.8) y P6 y P8 valen con el PRO prendido o apagado. «PRO apagado = la v7.66 al píxel» (R14, T14) se lee como «PRO apagado = la v7.70 sin el PRO»: prender o apagar solo pone o quita las piezas del PRO.
- **70-Q3.** Hoja «Por semana» con `r < 0`: dos cajitas, «Lo gastado» y «No alcanza por · {−r}».
- **70-Q4.** Hoja «Por semana» con `d < 7`: «Lo gastado», «Te queda hoy» y una cajita ancha «Hasta el {día} · {monto} · Redondeado».
- **70-Q5.** La cuarta cajita de la hoja del ingreso sale solo con el PRO prendido y «Por quincena» anotado; con «Una vez al mes», la hoja de la v7.66.
- **70-Q6.** La puerta «Anotá lo que gastás ›» de «Lo básico» sale siempre y abre la hoja del PRO (prendido, con «Apagar el PRO»).
- **70-Q7.** La simetría de 25 vale para toda pareja de cajitas de la app: al dibujar, los rótulos de una fila de dos toman el alto del más alto. Solo cambia algo donde un rótulo va en 2 renglones y el otro en 1.
- **70-Q8.** Las cajitas «Esta semana» salen solo con algún gasto esta semana (R8); sin ninguno, a «Esta semana» se llega desde la hoja del gasto o no hace falta (se pega desde Tu plata).
- **70-Q9.** (En colones, reemplazado por 6u.8 a en la v7.80.2.) «Pegar lo del banco» lee lo copiado con `navigator.clipboard.readText`. Si el teléfono no deja, falla o no hay nada copiado, se abre la hoja de P5. Con otra moneda no se lee lo copiado: se abre «Anotar a mano» con su aviso. Lo pegado en el cuadro de P5 pasa por R2 igual. **No comprobado en iPhone** (si Safari instalada deja leer o pregunta).
- **70-Q10.** Después de pegar se abre la hoja del gasto (pantalla 4); «Listo» la cierra. No sale «Anotado» (eso es de «Anotar a mano», T17 A).
- **70-Q11.** «Lo que te llega del 1 al 15» que no cumple 0 < monto < lo que te llega al mes no se guarda: el campo se sacude y «Cambiar» sigue abierto (como las horas, 66-Q7). Elegir «Una vez al mes» y guardar apaga la quincena (el monto se queda guardado).
- **70-Q12.** «Esta semana»: los gastos del más nuevo al más viejo (el mismo día, el último anotado primero). Cada fila: el comercio o el grupo, y debajo el grupo y la fecha en palabras.
- **70-Q13.** El título de la hoja del gasto es el comercio; sin comercio (a mano), el grupo («Sin grupo» si no tiene).
- **70-Q14.** `S.pro` vive en `S`, pero no en `sample()`, `SH_KEYS` ni `dataSig`: se crea (`{on:false, g:[], q:{on:false, a:0}}`) la primera vez que se prende o se anota. Mientras no existe, o si llega roto, la app lo lee como apagado y sin gastos; los gastos rotos no cuentan (R14). Así un estado sin PRO queda igual que el de la v7.66 (y la copia de seguridad también). **Nota v7.87 (6ad; Revisión N1, 1 nov):** desde la v7.87 también se crea con solo abrir la hoja del salario (`pfQAsk` y `pfQDirty` llaman a `proS()`), porque la quincena ya es gratis. No cambia ningún número: ese `S.pro` se lee como apagado y sin gastos, y `dataSig` no lo incluye. Pendiente para después de la beta (Revisión N2): `S.pro.q` sigue fuera de `SH_KEYS`, así que el respaldo entre teléfonos no lleva la quincena; en la beta el respaldo está escondido.
- **70-Q16.** Si en un aviso caben varios números junto a la marca (por ejemplo «colones 3 200 0007» o «14:32 200.001,99CRC»), vale el más largo que empieza y termina bien (R2): «3 200» y «200.001,99». Se mira hasta 80 caracteres a cada lado de la marca (un número más largo ya pasa de 10¹²). Lo encontró la prueba t70-r02 al azar: la primera versión tomaba la primera forma y daba «3».
- **70-Q17.** El comercio corta en un signo de puntuación seguido de espacio o al final («Super Ñandú. Gracias» → «SUPER ÑANDÚ»), no en un punto dentro de una palabra o un número («6,450.00» sigue). Es la lectura de «hasta un signo de puntuación» de R2.
- **70-Q18.** En «Cambiar» del ingreso con el PRO prendido, «¿Cada cuánto te pagan?» va en el lugar de la línea «Si te pagan por quincena, sumá las dos.» (las dos juntas se contradicen). Sin el PRO, la línea sigue.
- **70-Q19.** «Pegar lo del banco» es el botón ancho celeste de la app (`btn soft wide`: fondo `--accent-soft`, letra `--cta`, como «Agregué» y «Usé»), debajo de la pareja de cajitas; en la hoja «Esta semana», el mismo. Así salía en las fotos que Wilmer aprobó (tanda de cajitas: «Con todo lo recomendado» y 16 A). **Corregido el 21 oct:** la primera versión lo hizo azul (`btn wide`) sin pregunta, y los botones no se cambian sin Wilmer (6m.10); quedó como lo aprobado.
- **70-Q20.** En la hoja «Esta semana», la línea chica de una fila con comercio dice «{grupo} · {fecha}» (dos datos con un punto en medio, no una frase); sin comercio, el grupo va de título y abajo solo la fecha.
- **70-Q21.** En la hoja de la quincena, la fila «Lo gastado» lleva «desde el 1» (o «desde el 16») en un renglón chico debajo, en vez de pegarlo con « · » (regla 7: sin frases armadas).
- **70-Q22.** No arreglado, se avisa: la hoja «Siguiente paso» muestra `Math.ceil` de la meta (con ₡30,321.12 de ahorro y lo básico ₡10,107.04, dice «Tres meses: listo · ₡30,322»). Es de antes (v7.64) y de la misma familia que B1; va con la ronda corta de Revisión de P8.
- **70-Q23.** No arreglado, se avisa (Y25 con el PRO; lo señaló la revisión de la matemática de la v7.67, 21 oct, punto 5). `onbFinish` guarda `payday: 30` y no queda marca de que la persona nunca lo escribió; solo «Día de pago» (Ajustes o la hoja del ingreso) lo cambia. El PRO usa ese día tal cual: `G` cuenta desde `L` de `paydays()` y la cajita «Por semana» divide entre `d = daysToPayday()` (N2). Medido en la app (estado de N2: `free` ₡650,000, `G` ₡35,000 el 18 oct, hoy 20 oct): con el 30 guardado, `d` 10, por día ₡61,500, «Por semana» **₡430,000**; con el 15 real, `d` 26, por día ₡23,653, «Por semana» **₡165,000** (2.6 veces menos). Del 16 al 23 la cajita da hasta unas 3.3 veces de más (el 23: `d` 7 contra 23); del 1 al 15 da de menos («Por semana» en vez de «Hasta el 15»). Además, un gasto entre el 1 y el 15 cuenta en `G` con el 30 y no con el 15. **El PRO lo empeora:** en la v7.66 «Por día» divide entre el período entero y casi no cambia (₡21,600 con el 30, ₡20,900 con el 15, medido en la v7.66 y en la v7.70 sin el PRO); con el PRO el error pasa de las fechas a la plata de la semana. No hay en el spec una defensa más que la de hoy: la cajita de los días al lado («Hasta tu día de pago», N días) abre «Día de pago», y R12 vuelve a contar con el día nuevo. Preguntar o confirmar el día al prender el PRO sería texto y comportamiento nuevos: decide Wilmer (no construido).
- **70-Q24.** 25 B (con 70-Q7) choca con la regla de la pieza de 6m.2 («el número a 12 px del rótulo, 14 como mucho»): en una pareja donde un rótulo va en 2 renglones, el de 1 renglón toma el alto del otro y su número queda unos 30 px debajo del texto (medido: «Por día» al lado de «Hasta tu día de pago», 31 px). Gana 25 B, que es la decisión más nueva de Wilmer. La prueba de la pieza (`v763/p16.py`, que corre q25) mide desde la caja del rótulo cuando `fitPairs` le puso alto; si no, desde el final del texto, como antes. **Corregido el 21 oct:** eso era la A de la pregunta 25 (mismo alto con un hueco por dentro), no la C que 25 B pide para las parejas sin rótulo corto. Ahora `fitPairs` parte también el rótulo corto en 2 renglones (el ancho más grande que lo deja en 2) y el número queda a 10 px del texto (medido a 390: «Por día» de 31 a 10 px; los números no se mueven: 442 y 442). Solo un rótulo de una palabra sigue con hueco. La prueba es `t70-c04` (25b). **Corregido otra vez el 21 oct:** el rótulo de una palabra tampoco deja hueco: baja hasta el último renglón del otro (un relleno arriba del rótulo, sin cambiar ningún texto), y su número queda a 10 px del texto y a la altura del de al lado. Medido en inglés a 375 y 390, en la hoja «Por semana»: «Spent» al lado de «You have left today», de 31 a 10 px. ¿Y si…? también pasa por `fitPairs` al dibujar el resultado (antes no: en inglés, «Less interest» al lado de «You finish sooner» tenía los números a 21 px de altura distinta). La prueba es `t70-c06`.
- **70-Q25.** Arreglo de la propia v7.70 (lo hallaron p08 y p13 de la v7.63 en la corrida completa): las filas del PRO en Tu plata van en `.doors.pf-doors`; ahí «¿Cómo funciona esta pantalla?» no lleva el −6 px de arriba (se montaba 6 px sobre la fila del PRO) y la «›» del PRO termina en ancho − 43, como la de «¿Cómo funciona…?» (6m.9).
- **70-Q15.** Las barras de «Tu mes» van debajo del nombre de cada fila, a lo ancho de la fila, en el color de su lugar en el carrusel (`--ring-1` lo básico, `--ring-2` deudas, `--ring-3` ahorro, `--ring-4` el total).

---

## 6r, v7.66.2 (26 oct) · Colchones, sin «Más abajo», la dona más gruesa y cajitas

Sale de la v7.66.1 (19f379c, la de `beta-prueba`). Caché `homecoming-v7.66.2`. Cuatro cambios (el cuarto, 6r.4, son las cajitas de varias hojas), cada uno con su prueba en `pruebas/v7662test.py` (un archivo por punto en `pruebas/v7662/`), vista fallar con la v7.66.1 y pasar después.

### 6r.1 · Stickers 10, 11 y 12 con colchón — DECIDIDO (Wilmer, 21 oct, 13:56:25Z, en el hilo de Diseño, mirando `comparacion-colchon.jpg`: «si»)

**Antes:** el 10 «1 MES», el 11 «2 MESES» y el 12 «3 MESES» (los del ahorro de emergencia, 6i «09 a 26») tenían cojines. Wilmer, 21 oct: «en los stickers de colchón de emergencias pusiste cojines en vez de colchones, corrije».

**Ahora:** los tres que hizo Diseño el 21 oct (rama `claude/investigacion-finerd`, commit 82e6ee7, `docs/investigacion/2026-10-21/colchon/NOTAS.md`): el mismo sticker, la misma forma, el mismo texto, solo cambia el objeto: un colchón (10), dos colchones (11) y tres colchones (12). Archivos de 2048×2048 con transparencia en `/mnt/project-files/diseno/colchon-21oct/listos/`; se copian a `arte/stickers/` y entran con `herramientas/integrar_stickers.py` (288 px en el mapa `WEBP` y la copia de 960 px en `app/stk/`), como los demás. El prompt (`arte/prompts/stickers-astra.md`) dice «bed mattress» en vez de «cushion».

**Revisado mirándolos:** se ven colchones (rectángulos largos y bajos, acolchados arriba, con costura en el canto), no cojines; el texto dice «1 MES», «2 MESES», «3 MESES», «homecoming» y «No. 10», «No. 11», «No. 12», sin faltas. El 12 conserva la esquina levantada.

**Lo demás no cambia:** la lógica de cada logro, la rotación, la caída, la sombra, el orden de `ACH`. No hay texto nuevo.

**Prueba (`pruebas/v7662/k1-colchon.py`):** los PNG de `arte/stickers/` son los aprobados (md5 de los archivos de `listos/`), y lo que la app dibuja (el `stk_fund1`, `stk_fund2` y `stk_fund3` del mapa `WEBP` y `app/stk/stk-10/11/12.webp`) se parece píxel a píxel a esos PNG (diferencia media de 3 o menos de 255); control: contra el PNG de otro número la diferencia es grande. Falla con la v7.66.1: los PNG y los datos son los de los cojines.

Medido (26 oct): con la v7.66.1 la prueba falla por el md5; con los PNG nuevos copiados pero sin integrar falla por los píxeles (diferencia de 10,6, 7,0 y 5,5); integrados, 1,2, 1,1 y 1,3 a 288 px y 0,7, 0,7 y 0,8 a 960 (control contra otro número: 11 a 14). Solo cambian `stk_fund1`, `stk_fund2` y `stk_fund3` del mapa `WEBP` (el resto de `index.html`, igual); `index.html` pasa de 5,882 a 5,890 KB. `stktest.py` y `achtest.py` pasan.

### 6r.2 · Sin la píldora «Más abajo» — DECIDIDO (Wilmer, 26 oct, 09:13:09Z: «quiero que quitemos la opción de mas abajo»; 09:37:05Z: «Léelo como el pill flotador que dice mas abajo o algo así, está de más»)

**Antes:** la píldora flotante «Más abajo» / «More below» (6l A F2; 6l S D2; 6l U7 W8; U3 1A) salía arriba de la pantalla cuando la página seguía con botones fuera de la vista, se iba al bajar o a los 6,5 s, y tocarla bajaba media pantalla. Desde la v7.64 ya no salía en Hoy (6m.1 m).

**Ahora:** no sale en ninguna pantalla (las cuatro pestañas, Ajustes, la bienvenida, Armá tu plan, con hojas, confirmaciones o el recorrido). Se quita entera: el botón `#moreCue`, su regla `.more-cue`, las funciones `cueSoon` y `cueCheck` (y `cueKey`, `cueAlerts`) con sus escuchas de scroll, resize, load y `ResizeObserver`, las siete llamadas a `cueSoon`, la acción `more-cue` y la clave `more_below` del diccionario, en español y en inglés a la vez (paridad).

**No se quita:** el consejo del recorrido de Tu plata «Tu ahorro de emergencia está abajo.» / «Your emergency savings are further down.» (`ct_mn1_b`, `ct_mn1n_b`, 6p.6). Es otra cosa. Desde la v7.83.1 (6z.3) la oración dice «está en Progreso.».

**Pruebas que esperaban la píldora y ahora piden «no sale nunca»** (cada una vista fallar con la v7.66.1 y pasar con la v7.66.2):
- `pruebas/v7662/k2-sin-masabajo.py` (nueva): ~7 s en Hoy, Deudas, Tu plata, Progreso, Ajustes, la bienvenida y el paso 1 de Armá tu plan, a 320×568 y 390×664 en español de día y a 320×568 en inglés de noche: nada a la vista dice «Más abajo» / «More below» ni es `#moreCue`; `more_below` no está en el diccionario; control: Deudas sigue con botones abajo; guarda: el consejo de Tu plata. Con la v7.66.1 falla en 16 claves (sale en Deudas, Tu plata, Progreso, la bienvenida y Armá tu plan).
- `pruebas/primerusotest.py`, parte «abajo»: antes pedía que saliera donde hacía falta, que no tapara nada, que se fuera al bajar, que tocarla bajara y que dijera «More below» en inglés. Ahora: `abajo_no_sale_nunca` en las mismas pantallas (bienvenida, tus horas, Hoy nuevo, las cuatro pestañas con dos ejemplos, con hoja y en el recorrido; 320, 360, 390 y 430; día y noche), `abajo_no_sale_en_ingles` y `abajo_sin_moreCue_ni_more_below`; control `abajo_control_hay_pantallas_con_botones_abajo`.
- `pruebas/v764/q28.py` (6m.1 m): el control «en Deudas sigue saliendo» pasa a `ok_deudas_390x664_tampoco_sale`, con el control nuevo `ok_control_deudas_390x664_sigue_con_botones_abajo`; busca también por el texto.
- `pruebas/v758test.py` p15 (W8): `ok_control_en_deudas_la_pildora_sigue_saliendo` pasa a `ok_en_deudas_la_pildora_tampoco_sale`, con `ok_control_deudas_sigue_con_botones_abajo`.
- `pruebas/qtest.py` q44: además de no tapar la frase del paso 2, la píldora no sale.
- `pruebas/lista6l/l21.py` (D2, «se va sola a los 6,5 s»), `l22.py` (control «bajar la esconde y subir la trae»), `l23.py` (no tapa los avisos; la guardia c06 pedía que saliera en la primera pantalla de la bienvenida) y `l29.py` (control «el reloj de una pantalla no acorta la de otra»): las cuatro piden ahora que no salga, con el vigía del reloj de la página donde lo usaban, y con su control de que la página sigue más abajo.
- Sin cambio: `pruebas/v762/abc762.py` fila 13 (desde la v7.64 ya pedía que no saliera en Hoy; sin `#moreCue` sigue igual) y `pruebas/v763/p13.py` (solo saltaba `#moreCue` al medir).

### 6r.3 · La dona más gruesa — DECIDIDO (Wilmer, 26 oct, 09:38:00Z: «El slider de las opciones de abajo y también quiero que el gráfico de dona sea mas grueso»)

Lo del «slider de las opciones de abajo» (la barra de pestañas con vidrio líquido de Apple) es para la app nativa y no entra aquí.

**Dónde está la dona:** una sola, en la hoja «Lo que debés, deuda por deuda» (6m.5), que se abre desde «Debés en total › Ver deuda por deuda» en Deudas (y desde Hoy). En la pestaña Deudas no hay dona: la tarjeta «Debés en total» lleva el reloj de arena.

**Antes:** trazo de 24 px en todos los anchos (`SW=24` en `shTotal`). El borde de afuera mide D = round(min(W·0,72, W − 96)), con W = max(240, min(ancho, 560) − 46): 178 px a 320, 198 a 340, 248 a 390 y 284 a 440.

**Ahora: 36 px (1,5 veces), creciendo hacia adentro.** El borde de afuera, los % de los lados y el tamaño del dibujo no cambian; lo que se achica es el hueco del centro. Regla: grosor = máx(24, mín(36, piso(D/2 − 72))): el hueco del centro guarda por lo menos 72 px de radio, y nunca queda más delgado que hoy. Queda **36 a 360 px de ancho o más** (iPhone 13/14, Pro Max, 440), **27 a 340** y **24 a 320** (igual que antes).

**Por qué así:** medido con los datos de ejemplo, lo más ancho del centro es un pedazo tocado («₡6,400,000 / 39% de lo / que debés / 763 h de trabajo»): la esquina de la caja de su último renglón queda a 64,5 px del centro. A 320 el hueco de adentro ya mide 65 px con 24 (0,5 px de aire), así que ahí no cabe más grosor sin tapar el número; para crecer hacia afuera habría que quitarle lugar a los % de los lados, que a 320 ya van justos (48 px por lado). El radio de adentro es D/2 − grosor: a 390 pasa de 100 a 88 px (aire 23,5) y a 440 de 118 a 106 (aire 41,5); a 340, de 75 a 72 (aire 7,5). Se nota bien más grueso y el centro sigue holgado. La zona que se toca de cada pedazo sigue siendo el trazo más 26 px.

**Fotos (440×956, datos de ejemplo «base», de día y de noche, Deudas y la hoja):** `docs/investigacion/2026-10-26/dona/` (`antes-*` con la v7.66.1, `despues-*` con la v7.66.2; el guion es `fotos_dona.py`) y en `/mnt/project-files/app/v7662-dona/`. Las de la pestaña Deudas salen iguales antes y después (no tiene dona).

**Prueba (`pruebas/v7662/k3-dona.py`):** con «base» y «cards», a 320×568, 340×640, 390×844 y 440×956 de día, 440 de noche y 320 y 390 en inglés: el trazo es el de la regla (36, 27 o 24) y en pantalla mide eso (escala 1); el borde de afuera es el de antes; el aro entra en la pantalla; con el total y con cada pedazo tocado, ningún renglón del centro pasa el radio de adentro (a 360 o más, con 4 px de aire); los % no caen sobre el aro (±2 px, como antes); control: con solo 30 px de hueco la medida choca. Falla con la v7.66.1 a 340, 390 y 440 (grosor 24); pasa con la v7.66.2. Aire medido (el peor de cada tamaño): 0,5 a 320 (2,8 en inglés; igual que en la v7.66.1), 7,5 a 340, 23,5 a 390 (25,8 en inglés) y 41,5 a 440, de día y de noche (caja de la letra, más grande que la letra dibujada).

**No comprobado en iPhone:** cómo se ve el trazo nuevo con la letra de Apple (SF Pro) en el centro; las medidas son con la letra del contenedor.

### 6r.4 · Cajitas donde había frases con datos — PEDIDO (Wilmer, 20 oct, 16:28Z: «hay que diseñar todo lo que se haga con el diseño de cajitas y veo cosas que no tienen cajitas y mucho texto. Cuidado al detalle, no quiero sloppyness»; 21 oct, ~08:54Z, sobre la hoja «Siguiente paso»: «Este por que no tiene cajitas») [lectura de quien construye: qué cajita lleva cada lugar; Wilmer la puede corregir]

**De dónde sale:** la lista del barrido del 21 oct (`docs/investigacion/2026-10-21/cajitas-barrido/LISTA.md`, 15 lugares de la v7.66.1 y 2 del PRO), más la hoja «Anotar un pago extra» (fila 16, agregada el 26 oct). Los del PRO (P1–P4) no son de esta versión. El prototipo de «Siguiente paso» (rama `proto/v7662-cajitas`, 429cd91 y 89bfc51) se trajo a mano.

**La forma (6m.2; no hay forma nueva):** rótulo arriba, número debajo, lo que sigue en la línea chica (`.sub`). En las hojas, celestes y sin «›» (solo muestran, 6m.2 c). Dentro de una tarjeta de una pestaña, color papel con borde `--hair`, como las dos del ahorro (6m.2 b). En Armá tu plan, blancas, como la del paso 2 (6n.9 f). En 2 × 2; debajo de 360 px, en columna; una sola va a todo el ancho (`.uno`). Dos cajitas de la misma fila llevan el rótulo del mismo alto y el número a la misma altura: `fitPairs` de la v7.70 (spec 6q.8 25 B, 70-Q7 y 70-Q24, en la rama `proto/v770`), copiado tal cual y usado solo en las cajitas nuevas de 6r.4 (las que llevan la clase `par`).

**Los textos (regla de esta tanda):** no se cambian. Una frase con datos se parte en rótulo, número y lo que sigue, con las mismas palabras; o la cajita usa un rótulo que ya existe y dice lo mismo. Las claves nuevas son pedazos de frases que ya están (tabla de 6r.4 m), en español y en inglés a la vez (regla 7). El inglés de los pedazos es «para ver». Lo que pediría otra frase no se hace: va en 6r.4 n, para Wilmer.

- **6r.4 a · «Siguiente paso» (la hoja que abre la cajita del ahorro en Tu plata; fila 1).** Antes: el monto grande y la frase `sav_goal` («Te faltan ₡600,000 para el siguiente paso. Guardando ₡60,000 al mes, llegás en agosto 2027.»). Ahora, debajo del monto grande, 2 × 2: «Tenés hoy» (`fl_now`) · el ahorro / «Te faltan» (`sn_miss`) · lo que falta / «Ahorro al mes» (`f_fundm`) · lo que apartás al mes / «Llegás» (`sn_when`) · el mes en corto con mayúscula («Ago. 2027», 6p.7; EN «Aug 2027»). Los números son los de la frase de antes (`savNext`: el mismo `miss` y el mismo mes de `{when}`). Sin ahorro al mes (la rama de `sav_goal_nomo`): «Tenés hoy» · «Te faltan» y debajo la segunda frase de `sav_goal_nomo`, sola (`sn_nomo_tip`, «El día de pago, apartá lo que puedas.»). Con los 3 meses (`sav_goal_done`): «Tenés hoy» · el ahorro, con «{meses} de lo básico» (`sav_months`) debajo / «Siguiente meta» (`sn_next_goal`) · «6 meses» (`n_months`). «La siguiente meta son 6» sigue en las decisiones de 6e5 D: la cajita dice lo mismo. Las frases `sav_goal`, `sav_goal_nomo` y `sav_goal_done` se quedan en el diccionario (6n.5 g decía que la frase larga se queda en la hoja: **esto la cambia**, por el pedido del 21 oct). Prueba: `v7662/k4-sigpaso.py`.
- **6r.4 b · «Anotar un pago extra» (fila 16).** Antes, debajo de la fecha, una caja de color con `pay_preview` («Bajan ₡50,000 de Tarjeta BAC: 6 h a casa.»). Ahora, las dos cajitas de «Ya pagué» (6n.10), con sus rótulos: «Bajó la deuda» (`dh_principal`) · lo que baja / «Horas a casa» (`dh_hours`) · las horas, con «—» mientras no hay monto, como «Ya pagué». Las cuentas son las de `pay_preview` (lo que baja = mín(monto, saldo) y `hoursAdd()` de eso). El aviso de pagar de más (`overMsg`) sigue igual, como texto, en el mismo lugar, y las cajitas dicen «—». La deuda ya está en el campo de arriba. Prueba: `v7662/k5-extra.py`.
- **6r.4 c · La hoja de una deuda, «Sus datos» (fila 2).** Antes, filas dentro de una caja celeste. Ahora, como «Sus datos» del gasto del año (6m.2 d): «Sus datos» y «Cambiar» (44 px de alto, a la derecha, 6p.3) en una línea, y debajo cajitas celestes 2 × 2; debajo de 360 px, en columna, como pide 6m.2 (corregido el 26 oct: decía «2 × 2 también a 320, como el gasto del año»; la prueba de 6m.2, `v763/p16.py`, que corre como q25 de la v7.64, lo encontró; ver 6r.4 n 13): Saldo · Tasa al año / Pago mínimo (o Cuota del mes, o Pago al mes) · Día que toca pagar. Préstamo: la quinta, «Póliza al mes», va a todo el ancho abajo. Compra a cuotas: Saldo · Cuota al mes / Cuotas que faltan · Día que toca pagar. Con «No la sé», la tasa dice «36.48% (el máximo legal)» en dos renglones si no cabe (`dv_apr_guess`). La línea de la tasa supuesta (`apr_note_sh`) queda debajo, como frase. Mismos rótulos y números que las filas. Prueba: `v7662/k6-deuda.py`.
- **6r.4 d · «Cuánto pago al mes» («Cambiar mi pago» en Deudas; fila 9).** Antes: «Tus pagos suman ₡435,500 al mes. ¿Cuánto más podés pagar?» arriba del campo y «En total: ₡520,000 al mes.» debajo. Ahora: arriba, una cajita a todo el ancho, como la del paso 2: «Tus pagos» (`wz5_row_mins`; con una sola deuda «Tu mínimo» o «Tu cuota», con la misma regla que la frase de antes) · los pagos · «al mes» (`per_mo_short`); debajo, la pregunta sola (`sh_budget_q`, «¿Cuánto más podés pagar?»); el campo; y debajo del campo otra cajita a todo el ancho, «Al mes, en total» (`wz5_row_total`, el rótulo de Tu plan) · el total, que cambia al escribir como antes. Prueba: `v7662/k7-pago.py`.
- **6r.4 e · «Tus cuotas» (la hoja; fila 8).** Antes, debajo del título «Tus cuotas», la línea «Tus cuotas · ₡115,000 al mes». Ahora una cajita a todo el ancho: «Al mes» (`wz5_k_month`) · ₡115,000. El rótulo no repite el título (LENGUAJE 9). Las filas de cada compra no cambian (son filas aprobadas; cuántos datos llevan va en 6r.4 n). Prueba: `v7662/k8-cuotas.py`.
- **6r.4 f · El gasto del año (la hoja; fila 6).** Sin cajitas nuevas: «Si empezás hoy de cero: …» (`yv_start`, decidido el 21 oct, 6p.8) iba pegado a las cajitas (0 px de aire, medido el 26 oct); ahora va a 12 px, como las frases debajo de las cajitas en las otras hojas. Lo demás, en 6r.4 n. Prueba: `v7662/k9-anual.py`.
- **6r.4 g · Deudas › «Tu plan» (fila 3): no se hace (6r.4 n 10).** «Lo de más va a Tarjeta BAC. Terminás todo en unos 41 meses.» es la opción 1 que Wilmer eligió el 8 oct (cierre de v7.60, punto 9; 6m.4 g), escrita como frase.
- **6r.4 h · Hoy › la tarjeta «Tus cuotas» (fila 7): no se hace (6r.4 n 11).** «Zapatos: última cuota este mes. Desde noviembre te quedan ₡15,000 más al mes.» es la frase de Hoy que se decidió con las compras a cuotas (6l, «la frase de Hoy»; T6).
- **6r.4 i · Progreso › el tarrito (fila 4): no se hace (6r.4 n 12).** «Faltan 115 h para Un mes de trabajo.» la aprobó Wilmer como frase (6n.6 a: 8f 14 A; L32 12b: «una frase con lo que falta y la barra en la fila»).
- **6r.4 j · Tu plata › «Gastos del año» (la tarjeta; fila 13).** Antes: «Apartá ₡28,708 al mes y ninguno te agarra desprevenido.» Ahora una cajita color papel a todo el ancho: «Apartá al mes» (`yv_monthly`, el rótulo de la hoja del gasto del año) · ₡28,708 · «y ninguno te agarra desprevenido» (`yearly_sub_tail`). Sin gastos del año, la frase de hoy (`yearly_empty`). Prueba: `v7662/k10-anuales.py`.
- **6r.4 k · Armá tu plan, paso 3 (fila 11).** Antes, en la caja de color: «Te quedan ₡41,292 al mes para todo lo demás.» Ahora una cajita blanca a todo el ancho, sin la caja de color: «Te quedan» (`wz3_free_eb`) · ₡41,292 · «al mes para todo lo demás» (`wz3_free_sub`); cambia al escribir, como antes. Cuando no alcanza (`wz3_gap`, `wz3_gap_pay`, `wz3_gap_tight`) o sin lo básico, como hoy. Prueba: `v7662/k11-paso3.py`.
- **6r.4 l · Armá tu plan, paso 5 (fila 12, en parte).** «Y apartás ₡60,000 al mes para tu ahorro de emergencia.» (`wz5_fund`) pasa a una caja del paso 5, de la misma forma que «Empezás por» (`wz-card`): «Ahorro al mes» (`f_fundm`) · ₡60,000. Las cajas del paso 5 (Al mes, Terminás, Empezás por, el recibo, «queda en cero») no cambian: ya son cajas, de la v7.60.2, y pasarlas a `.cajita` cambia su letra y su medida (6r.4 n). Prueba: `v7662/k12-paso5.py`.
- **6r.4 m · Claves nuevas (pedazos de frases que ya están; inglés para ver).** `sn_miss` «Te faltan» / «Still to go»; `sn_when` «Llegás» / «You get there»; `sn_next_goal` «Siguiente meta» / «Next goal»; `sn_nomo_tip` «El día de pago, apartá lo que puedas.» / «On payday, set aside what you can.»; `sh_budget_q` «¿Cuánto más podés pagar?» / «How much more can you pay?»; `yearly_sub_tail` «y ninguno te agarra desprevenido» / «and none of them catches you off guard»; `wz3_free_eb` «Te quedan» / «You have»; `wz3_free_sub` «al mes para todo lo demás» / «left each month for everything else». Las frases enteras de antes (`sav_goal*`, `pay_preview`, `sh_budget_sub*`, `sh_budget_total`, `yearly_sub`, `wz3_free`, `wz5_fund`; `cuo_group` se sigue usando en Deudas) se quedan en el diccionario hasta que Wilmer vea esto: si dice que sí, se borran las que ya nadie usa.
- **6r.4 n · Para Wilmer (no se hizo: cambiaría un texto o algo decidido).**
  1. **«Cuánto del camino llevás»** (la hoja; fila 5): «₡492,000 pagados de ₡16,712,000 · 3% pagado» y las filas «Semanas con pagos» y «Pagos anotados» podrían ir en 2 × 2 (Bajó la deuda · ₡492,000 / Debías al empezar · ₡16,712,000 / Semanas con pagos · 5 / Pagos anotados · 5). No se hizo: 6m.2 c dice que esta hoja no lleva cajitas porque LENGUAJE 18 no la aprobó, y «Debías al empezar» es un rótulo nuevo.
  2. **¿Y si…? «Pongo un pago extra» cuando paga una deuda** (fila 10): la frase de arriba («Tarjeta BAC queda pagada. Los otros ₡201,400 van a Préstamo Popular.») y la de abajo (`wi_extra_how`, con los dos montos) podrían ser dos cajitas «A Tarjeta BAC · ₡498,600 · queda pagada» / «A Préstamo Popular · ₡201,400» y una instrucción sin montos. No se hizo: es la tabla T5 que Wilmer decidió el 20 oct (6n.11) y `wi_extra_how` cambiaría.
  3. **Deudas › «Tu plan»**: «Pagás ₡520,000 al mes: ₡84,500 más que tus pagos. Eso de más va a una sola deuda a la vez.» repite los dos montos de las filas de arriba. Se podría dejar solo «Eso de más va a una sola deuda a la vez.» (o nada). Cambia `plan_budget` y sus variantes.
  4. **Deudas › «Cuánto va a cada deuda este mes»**: «Suman ₡520,000, tu pago del mes. Es la misma lista que abrís en Hoy con «Ver los 3 pagos del mes».» repite el total de «Tu plan». Se podría quitar (`plan_split_sum`).
  5. **El gasto del año**: arriba, «Se paga en diciembre: faltan 2 meses.» repite el mes de la cajita «Mes»; podría ser solo «Faltan 2 meses» o una cajita «Faltan · 2 meses». Abajo, «Si empezás hoy de cero: ₡70,000 al mes durante 3 meses, hasta diciembre.» (6p.8, decidido el 21 oct) podría ser una cajita ancha «Si empezás hoy de cero · ₡70,000 · al mes durante 3 meses, hasta diciembre». Pagado: «Pagado ✓ el 10 de octubre de 2026. Volvés a apartar desde enero.» podría ser Pagado · 10 oct. 2026 / Volvés a apartar · Enero.
  6. **«Tus cuotas» (la hoja)**: cada fila dice «₡25,000 al mes · faltan 4 · toca pagar el 20» (tres datos en la línea chica). Se podrían dejar dos.
  7. **Armá tu plan, paso 5**: pasar Al mes, Terminás y Empezás por a `.cajita` (rótulo de 13 px en negrita gris y número de 22 px, como Hoy) y «Tarjeta BAC queda en cero en febrero de 2027 / ₡140,000 pasan a Préstamo Popular» a «Queda en cero · Feb. 2027 / Pasan a Préstamo Popular · ₡140,000». Cambia la medida del paso 5 (y unas 20 pruebas que la leen) y el texto de `wz5_zero` y `wz5_moves`.
  8. **Las listas con datos en la línea chica** (fila 15: «57% de lo que debés · tasa 11.5% al año», «Bajó ₡123,000 · intereses ₡17,000», «Intereses ₡0 · 21 de octubre de 2026», «Por día», la sugerencia del aguinaldo): son filas aprobadas; quedan como están.
  9. **«Cuánto pago al mes»**: el paso 2 de Armá tu plan dice «al mes, ya está contado» debajo de los pagos (`wz2_counted`) y esta hoja dice «al mes» (lo que decía su frase). Si se quiere igual en las dos, es el texto del paso 2.
  10. **Deudas › «Tu plan»** (fila 3): «Lo de más va a Tarjeta BAC. Terminás todo en unos 41 meses.» podría ser dos cajitas color papel dentro de la tarjeta: «Lo de más va a · Tarjeta BAC» / «Terminás todo · en unos 41 meses» (con las mismas palabras). No se hizo: es la opción 1 del 8 oct, escrita como frase, y unas diez pruebas leen esa frase letra por letra (`v760b`, `v760test`, `v727test`, `cuotastest`, `lista6l/l24`, `ttxttest`, `mesesref`, `v760d`, `v725test`).
  11. **Hoy › «Tus cuotas»** (fila 7): «Zapatos: última cuota este mes. Desde noviembre te quedan ₡15,000 más al mes.» podría ser «Última cuota este mes · Zapatos» / «Desde noviembre te quedan · ₡15,000 · más al mes». No se hizo: es la frase de Hoy de las compras a cuotas (decidida con 6l), y `cuotastest` y `v758test` la leen entera.
  12. **Progreso › el tarrito** (fila 4): «Faltan 115 h para Un mes de trabajo.» podría ser una cajita «Faltan · 115 h · para Un mes de trabajo». No se hizo: Wilmer aprobó «una frase con lo que falta» (6n.6 a, 8f 14 A).
  13. **«Sus datos» del gasto del año debajo de 360 px.** La hoja del gasto del año deja sus cajitas en 2 × 2 también a 320 (`#yvCajitas`, desde 6m.2 d), y 6m.2 pide columna debajo de 360. La prueba de 6m.2 (p16) no lo ve porque su estado de ejemplo no abre esa hoja. «Sus datos» de una deuda (6r.4 c) sigue la regla de 6m.2, en columna. Decidir si el gasto del año pasa a columna como las demás, o si «Sus datos» de las dos hojas va en 2 × 2 a cualquier ancho.
- **6r.4 o · Pruebas.** Una por lugar en `pruebas/v7662/` (k4 a k12), en `pruebas/v7662test.py`. Cada una: el estado escrito a mano (o los datos de ejemplo), los rótulos copiados de este spec (no del diccionario de la app) y los números de un modelo con el estado crudo; la frase de antes ya no está; las cajitas son `.cajita` (celestes en las hojas, papel en las tarjetas, blancas en Armá tu plan), entran en la pantalla sin cortarse a 320, 390 y 440, y las de una misma fila tienen el número a la misma altura; un control que demuestra que la prueba mide algo. Cada una se vio fallar con la v7.66.1 (19f379c) y pasar con la v7.66.2. Las pruebas que leían las frases de antes se ponen al día (6r.4 p).
- **6r.4 p · Pruebas que leían lo de antes.** `pruebas/v751/r2-10.py`, `pruebas/v765/t65-p27.py`, `pruebas/v764/q17.py` y `pruebas/v758test.py` leían la frase de «Siguiente paso» (`sav_goal`): ahora leen las cajitas (el mismo mes y los mismos montos). Las demás que lean «Sus datos», «Cuánto pago al mes», la hoja de pago extra, «Tus cuotas», la tarjeta de los gastos del año o el paso 3 y el 5 se anotan en la nota de la entrega con lo que cambió.
- **6r.4 q · Fotos.** Antes (v7.66.1, 19f379c) y después (v7.66.2), de día, con los datos de ejemplo, a 440×956 y a 320×568 en las de más texto: `docs/investigacion/2026-10-26/cajitas/` (con un LEEME que dice qué hoja es cada par) y `/mnt/project-files/app/v7662-cajitas/`.
- **No comprobado en iPhone:** cómo se ven las cajitas nuevas con la letra de Apple (SF Pro); las medidas son con la letra del contenedor y con la angosta.

---


### 6r.5 · Intereses de los datos de ejemplo — DECIDIDO (Wilmer, 26 oct, 15:59:31Z: «2. si»; Revisión xhigh confirmó los cinco valores y que la prueba falla)
Los 5 pagos de `sample()` traían intereses escritos a mano que no cuadran con la regla de «Ya pagué» (U2: interés = redondeo de tasa ÷ 1200 × saldo de ese mes, donde el saldo de ese mes es el de hoy más el capital de los pagos desde el día 1 de ese mes). Solo cambia `interest`; quedan iguales los ids, las fechas, los totales, las pólizas y los saldos de hoy:
- p1 Préstamo Popular, 15 ago: 96,000 → 98,024
- p2 Carro, 20 ago: 88,000 → 89,200
- p3 Tarjeta BAC, 5 ago: 19,000 → 25,569
- p4 Préstamo Popular, 15 set: 95,000 → 97,020
- p6 Tarjeta BAC, 5 set: 17,000 → 22,136
La copia del ejemplo en `pruebas/rtest.py` cambia igual. Lo que se ve cambiar: BAC «Bajó» 244,000 → 232,295; Popular 139,000 → 134,956; Carro 109,000 → 107,800; las horas de vuelta a casa del ejemplo, 58 → 56. Prueba: `pruebas/ejemplotest.py` (la de docs/investigacion/2026-10-21/intereses-ejemplo/, movida a la suite): el interés guardado de cada pago tiene que ser igual a la regla de la app, a lo que pondría «Ya pagué» anotándolos en orden y a la cuenta aparte en Python; los saldos tienen que cerrar en los de hoy. Falla con 2ff4a95 en los 5 pagos.

### 6r.6 · «set.» y «setiembre» — DECIDIDO (Wilmer, 26 oct, 9:53 a. m. CR = 15:53:41Z, tarjeta del kanban app-p24: «A»)
En español, setiembre se escribe «setiembre» y su forma corta es «set.», en todas las fechas que salen del diccionario (`month_names` y `months_abbr`). Reemplaza «sept.» y «septiembre» del 15 oct (spec 8e 11 B, v7.63). El inglés no cambia («September», «Sep»). La fecha del respaldo en Ajustes (`toLocaleDateString` con es-CR) no sale del diccionario y se cambia aparte. Prueba: `pruebas/v763/t11.py` pasa a esperar «set. 2027» y «setiembre de 2027»; falla con 97df6a7. Las otras pruebas que copian la lista de meses se ponen al día.

### 6r.7 · Arte de las tarjetas grandes — DECIDIDO (Wilmer, 26 oct; `docs/DECISIONES.md` de la rama de Diseño: ARTE-TARJETAS, TUPLATA-REPISA y VENTANA-NOCHE-A; notas de Diseño en `docs/investigacion/2026-10-26/franjas/NOTAS.md` de esa rama)
Quitar el reloj de arena y la billetera que se corta (pedido del 21 oct, 20:18:18Z), con arte tan lindo como el de Hoy. Lo decidido:
- **ANULADO por 6r.9 (Wilmer, 27 oct, 00:34:54Z: «Esa carreta nunca la aprobé por aquello»): la carreta sale; «Debés en total» vuelve al reloj de arena de la v7.66.1.** Lo de abajo queda como estaba escrito.
- **Deudas, «Debés en total» (clave `hourglass`, día y noche): la carreta.** ARTE-TARJETAS, 26 oct, 16:07:53Z: «sigamos con tus recomendaciones…» (Deudas 2, carreta). Arte de Diseño ya recortado (1680 × 1254, opaco): calza con el `.fr-reloj` de hoy, sin cambiar su CSS. El techo de la casa queda cortado arriba (Wilmer lo vio así).
- **Tu plata, «Lo que te queda» (clave `wallet`, día y noche): la repisa, sin monedas y con el chanchito.** TUPLATA-REPISA: 16:15:20Z «probemos el chorreador, si no me gustara, buscamos algo… que llene el espacio de esa tarjeta»; 16:35:38Z «no tiene sentido tener monedas en una repisa»; 16:42:25Z «ah si esta repisa está bella»; 16:43:08Z «solo quita la maceta vacía y añade el chanchito tico con el que se ahorra ahí». Reemplaza al chorreador. Arte de 2400 × 1792, opaco, sin recorte: la franja cae en la 2.ª repisa, con el chanchito.
- **Hoy, la tarjeta del pago, de noche (clave `sunrise`, solo noche): la ventana A** (postigos con paneles y solo tinta oscura). VENTANA-NOCHE-A, tarjeta del 26 oct, 17:13:26Z: «A». El día no cambia. Queda para Wilmer (de Diseño): la cresta del cerro a la derecha del sol es tinta oscura (en la de antes era blanca).
- **Cómo entra (regla 8: el código no dibuja).** `herramientas/tarjetas_v7662.py` lleva cada PNG aprobado (copia en `arte/aprobadas/tarjetas-v7662/`) a 1200 px de ancho (1200 × 896) y lo guarda como WEBP calidad 92 en el mapa `WEBP`, con las mismas claves y horas que ya usa la app. No toca nada más del mapa.
- **«Lo que te queda» llena la tarjeta (16:15:20Z: «que llene el espacio de esa tarjeta»).** Con la billetera, `.fr-mesa` ponía el dibujo en `left:2%;width:96%` (y `10%/80%` debajo de 360 px): con un dibujo opaco quedan tiras del color de la tarjeta a los lados (8 px a 440 y 28 px a 320, medidas con la v7.66.1; muy visibles de noche). Ahora el dibujo va de borde a borde (`left:0;width:100%`) a cualquier ancho, con el mismo `margin-top:-17%` (debajo de 360 px también, en vez de `-12%`). El velo queda lleno donde empieza el texto, como pide 6m.4 b para «Debés en total»: empieza a aclararse en el mismo lugar (38 %; 35 % debajo de 360 px) y llega lleno al 52 % (antes 57 %) y al 47 % debajo de 360 px (antes 53 %); el texto y su lugar no cambian.
- **Los otros lugares que usan estas claves no se tocan** (se anotan para Wilmer, con fotos): `hourglass` en la bienvenida (paso 4 de 4, «¿Cómo es tu semana de trabajo?», `art('hourglass')`); `wallet` chico arriba a la derecha (6m.6) en las hojas «Por día», «Qué podés mover» y la de lo básico; `hourglass`, `wallet` y `sunrise` como dibujo de respaldo de los stickers de código (`STK_ART`), que hoy no sale porque los 26 stickers tienen imagen.
- **Prueba:** `pruebas/v7662/k13-arte.py`: las cinco imágenes del mapa son las aprobadas (1200 × 896, píxel a píxel contra los PNG) y `sunrise` de día es el de antes; en Tu plata y en Deudas el dibujo va de borde a borde, sin tiras a 320, 360, 390 y 440, de día y de noche; el velo está lleno donde empieza el texto; el texto de «Lo que te queda» a 4,5:1 o más. Falla con la v7.66.1 (9f98a74); con el arte nuevo y el CSS de antes falla por las tiras; con el velo de antes, por el velo.
- **Lo que leía la billetera de antes, al día.** `pruebas/v727test.py` medía el papelito blanco de noche de la billetera (`night_paper_wallet`, 6e7): la repisa no tiene papelito, así que esa medida sale y queda la del calendario. `herramientas/noche_papel.py` reescribía `wallet` de noche con la billetera vieja cada vez que se corría (le devolvía el papel blanco): sale `wallet` de su lista, para que correrlo otra vez no deshaga la repisa.
- **Fotos:** antes (9f98a74) y después, con los datos de ejemplo, a 440 × 956 y 320 × 568, de día y de noche, en Hoy, Deudas y Tu plata, y los otros usos a 390 × 844: `docs/investigacion/2026-10-26/arte/` y `/mnt/project-files/app/v7662-arte/`.
- **Peso:** las cinco imágenes pasan de unos 344 KB a unos 942 KB (la repisa, la más pesada: 316 KB de día y 281 KB de noche); `index.html`, de 6,03 MB a 6,85 MB. El peso sigue en las decisiones de Wilmer (Pendientes, «Peso»).
- **No comprobado en iPhone:** la franja con el arte nuevo en Safari y con la letra de Apple.

### 6r.8 · El reloj de arena y la billetera vuelven a los lugares chicos (v7.66.3) — DECIDIDO: Wilmer eligió «Volver al de antes» en la tarjeta (27 oct, 00:34:42Z; era la recomendada)
**Qué pasó.** 6r.7 cambió las imágenes de las claves `hourglass` y `wallet` del mapa `WEBP`. Esas mismas claves se usan en lugares chicos, que 6r.7 dejó «sin tocar» pero que sí cambiaron de dibujo, y ahí se ve mal (fotos de `/mnt/project-files/app/v7662-arte/`):
- la bienvenida, paso 4 de 4, «¿Cómo es tu semana de trabajo?» (`.onb-hg`, 132 px de ancho; 88 px con la pantalla baja): la carreta sale como un cuadro con fondo, donde estaba el reloj de arena sin fondo;
- arriba a la derecha (`.card-art`, 96 × 72, 6m.6) en las hojas de Tu plata «Por día» (`shPerDay`), «Qué podés mover» (`shMove`) y la de lo básico (`shEss`): la repisa entera en chiquito, donde estaba la billetera.

**La recomendada («Volver al de antes»):** en esos lugares vuelven el reloj de arena y la billetera de la v7.66.1, idénticos; las tarjetas grandes de Deudas («Debés en total», `#totalCard`) y de Tu plata («Lo que te queda», `#moneyCard`) quedan con el arte nuevo de 6r.7.
- **Cómo entra (regla 8: no se dibuja nada).** Dos claves nuevas en el mapa `WEBP`, `hourglass_mini` y `wallet_mini`, con los datos `data:…` exactos (día y noche) de `hourglass` y `wallet` en la v7.66.1 (`6156226`, la de `beta-prueba` antes de la v7.66.2): mismo texto, mismo md5. `hourglass` y `wallet` no cambian (siguen siendo la carreta y la repisa de 6r.7).
- **Quién usa cuál.** `art('hourglass_mini')` en el paso 4 de la bienvenida; `art('wallet_mini')` en las tres hojas. `art('hourglass')` y `art('wallet')` quedan solo en las dos tarjetas grandes.
- **El CSS no cambia:** `.onb-hg` y `.card-art` son los mismos de la v7.66.1 (6r.7 no los tocó); con la imagen de antes se ven como antes.
- **Los stickers de código (`STK_ART`).** El dibujo de respaldo de los stickers de código (hoy no sale: los 26 tienen imagen) vuelve a lo que había: `ess` usa `wallet_mini`; `h8` a `h2076` y el de reserva (un sticker sin dibujo propio) usan `hourglass_mini`. `pay1` sigue con `sunrise` (no es de esta pregunta).
- **Peso:** las cuatro imágenes pesan unos 270 KB (`hourglass` 63 KB de día y 70 de noche, `wallet` 66 y 71, en `6156226`); en `index.html`, como base64, unos 360 KB más.
- **Caché** `homecoming-v7.66.3`.
- **Prueba:** `pruebas/v7662/k14-arte-chico.py` (en `v7662test.py`): en la bienvenida, paso 4, y en las hojas «Por día», «Qué podés mover» y lo básico, a 390 × 844, de día y de noche, el `src` de la imagen es el de la v7.66.1 (md5 del `data:…` contra `hourglass` y `wallet` de `6156226`, del día o de la noche según el tema); las tarjetas grandes de Deudas y Tu plata siguen con el arte de 6r.7 (md5 contra la v7.66.2, `298cb8a`); sin pantalla, `hourglass_mini` y `wallet_mini` del mapa son los de `6156226`. Falla con la v7.66.2 (`298cb8a`).
- **Si Wilmer elige otra cosa,** esta rama (`proto/v7663-arte`) no se publica. No se publica nada hasta su sí.
- **No comprobado en iPhone:** los cuatro lugares con el dibujo de antes en Safari.
- **Corregido por 6r.9:** la clave `hourglass_mini` se quitó (con `hourglass` de vuelta al reloj de arena sería la misma imagen dos veces); la bienvenida y `STK_ART` vuelven a `hourglass`. `wallet_mini` se queda.

### 6r.9 · Sin la carreta (v7.66.3) — DECIDIDO (Wilmer, 27 oct, 00:34:54Z: «Esa carreta nunca la aprobé por aquello»; 00:35:59Z: «El horrible es por la carreta y por intentar poner la foto de repisas en otro lugar mas allá de la tarjeta»)
**Qué pasó.** 6r.7 anotó la carreta como decidida leyendo «sigamos con tus recomendaciones…» (ARTE-TARJETAS) como un sí a la carreta. Wilmer no la aprobó. Se saca de la app.
- **Deudas, «Debés en total» (`#totalCard`) vuelve exactamente al dibujo de la v7.66.1:** la clave `hourglass` del mapa `WEBP`, día y noche, vuelve a los `data:…` de `6156226`, byte a byte (md5 del texto: día `daaaa8166f026a0e205c73c21c053c0e`, noche `3cf5a8b9cb556a733cc7435f13990bf0`). El CSS de `.fr-reloj` es el mismo de `6156226` (comparado: 6r.7 no lo tocó), así que no cambia nada más.
- **`hourglass_mini` sobra y se quita** (sería la misma imagen dos veces, unos 180 KB de más). La bienvenida, paso 4 (`.onb-hg`), vuelve a `art('hourglass')`; en `STK_ART`, `h8` a `h2076` y el de reserva vuelven a `hourglass`.
- **La repisa (`wallet`) va solo en la tarjeta grande de Tu plata (`#moneyCard`).** `wallet_mini` (la billetera de la v7.66.1) se queda en las hojas «Por día», «Qué podés mover», lo básico y en `STK_ART` (`ess`). Revisado en el código: `art('wallet')` sale una sola vez, en `moneyTop()` (`#moneyCard`).
- **Se quedan como están:** Tu plata (la repisa, `wallet`, y su CSS de 6r.7) y la ventana de noche (`sunrise.night`).
- **El PNG de la carreta no está aprobado:** `deudas-carreta-dia.png` y `deudas-carreta-noche.png` pasan de `arte/aprobadas/tarjetas-v7662/` a `arte/descartadas/tarjetas-v7662/`. `herramientas/tarjetas_v7662.py` deja de tocar `hourglass` (solo `wallet` y `sunrise` de noche), para que correrlo otra vez no ponga la carreta.
- **En el PRO (v7.70, al unir la v7.66.3 el 27 oct):** la hoja «Por semana» (`shPxWeek`, `px_wk_eb`) también llevaba `art('wallet')`; por la misma frase de Wilmer («la foto de repisas… mas allá de la tarjeta») pasa a `art('wallet_mini')`. En el PRO, `art('wallet')` queda solo en `moneyTop()` (`#moneyCard`).
- **Caché** sigue `homecoming-v7.66.3` (la v7.66.3 no se publicó).
- **Pruebas** (en `v7662test.py`): `k13-arte` pide `hourglass` = la de `6156226` (md5 escrito a mano), que la carreta no esté en ninguna clave del mapa y el CSS de `.fr-reloj` de `6156226`; en Deudas, el `src` del reloj de arena del tema; Tu plata como antes (repisa de borde a borde, velo, contraste). `k14-arte-chico`: la bienvenida pide `hourglass` (ya no `hourglass_mini`, que no debe existir). **`k15-repisa-y-carreta` (nueva):** recorre la bienvenida (pasos 0 a 6), las 4 pestañas, las hojas de `botonestest.py` más las de Tu plata que no están ahí («Por día», «Qué podés mover», «Siguiente paso», «Tus cuotas»), Armá tu plan (pasos 0 a 5), el álbum y la hoja de un sticker (`shStk`), de día y de noche; junta cada imagen visible (`src` de `<img>`, `background-image` calculado, `<image>` de SVG) y compara su md5 con el de la repisa y el de la carreta (constantes escritas a mano). Falla si la repisa sale fuera de `#moneyCard` o si la carreta sale en cualquier lado; dice cuántas pantallas e imágenes revisó. Vistas fallar: k13 y k14 con `b6c6342`; k15 con `298cb8a` y con un mutante (la repisa puesta a mano en otra hoja).
- **Fotos:** Deudas a 440 × 956 y 320 × 568, de día y de noche, y la bienvenida paso 4, en `docs/investigacion/2026-10-27/sin-carreta/` y `/mnt/project-files/app/v7663-sin-carreta/`, comparadas píxel a píxel con las de antes (`/mnt/project-files/app/v7662-arte/antes/`).
- **No comprobado en iPhone.**

### 6r.10 · Las matas en Deudas (v7.66.4) — DECIDIDO (Wilmer, 27 oct, tarjeta de Diseño 01:15:21Z: «3 Matas»; el frasco con monedas del piso se queda, tarjeta de Diseño 01:43Z; DECISIONES DEUDAS-MATAS)

- **Qué cambia.** La tarjeta grande de Deudas, «Debés en total» (`#totalCard`), lleva las matas de interior en vez del reloj de arena. Es la única pantalla que cambia.
- **Clave nueva `deudas`** (día y noche) en el mapa `WEBP`, solo para `#totalCard`. Regla de Wilmer (27 oct, 00:35:59Z: «El horrible es por la carreta y por intentar poner la foto de repisas en otro lugar mas allá de la tarjeta»): el arte nuevo va solo en la tarjeta grande. Por eso **`hourglass` no se toca**: la bienvenida (paso 4 de 4) y `STK_ART` siguen con el reloj de arena de la v7.66.1. No se pisa una clave que usan otras pantallas (lección de 6r.7, ESTADO 7b).
- **Archivos:** `arte/aprobadas/tarjetas-v7664/deudas-matas-dia.png` y `deudas-matas-noche.png` (2400 × 1792, de `/mnt/project-files/diseno/franjas-26oct/final/`; md5 3ab9aced… y bfcd0ddc…). `herramientas/tarjetas_v7664.py` los lleva a 1200 × 896, WEBP calidad 92 (como 6r.7): día 388 KB, noche 338 KB. No dibuja.
- **CSS:** `.fr-reloj` tal cual (Diseño lo comprobó a 440 y 320 con las capturas `c-matas-dia.png` y `c-matas-noche.png`). De noche la pared del arte (#2B375D) es un poco más azul que la tarjeta (#272E3D); el fundido lo tapa (nota de Diseño).
- **Peso:** `index.html` sube unos 970 KB (el base64 agranda). La decisión de peso sigue pendiente de Wilmer.
- **Caché** `homecoming-v7.66.4`.
- **Pruebas:** `k13-arte` y `k14-arte-chico` piden en `#totalCard` las matas (md5 del `data:…` escrito a mano) y `hourglass` igual al de la v7.66.1; `k15` falla si las matas salen fuera de `#totalCard`, si no se ven en `#totalCard`, si la repisa sale fuera de `#moneyCard` o si vuelve la carreta.
- **No comprobado en iPhone.**

### 6r.11 · La franja de dibujo igual a la de Hoy (v7.66.5) — DECIDIDO (Wilmer, 27 oct 05:44:40Z, tarjeta en el hilo de App: «Igualar a Hoy»)

- **Por qué.** Wilmer, 27 oct 03:38:53Z: «por qué cada tarjeta tiene tamaño diferente a hoy?». Medido en la v7.66.4 (Chromium, letra del contenedor): el texto de la tarjeta grande empieza a 103 px en Hoy, 135 px en Deudas y 96 px en Tu plata (440 × 956); a 320 × 568, 44, 95 y 56 px. Ninguna diferencia está aprobada: Deudas heredó la medida del reloj de arena (6m.4 b) y Tu plata la de la repisa (6r.7).
- **Qué cambia.** En «Debés en total» (`#totalCard`, `.fr-reloj`) y «Lo que te queda» (`#moneyCard`, `.fr-mesa`) el texto empieza a la misma altura que en «Tu próximo pago» de Hoy, con la misma densidad: `padding-top` 26 % (normal) y 16 % (compacta, 6m.3). El dibujo sube: `margin-top` −15 % (normal) y −25 % (`.fr-reloj`) o −21 % (`.fr-mesa`) en compacta, para que el velo llegue lleno unos px antes del rótulo (6m.4 b; con −13 % quedaba a menos de 1 px y `k13` fallaba, hallazgo del revisor). Se pierde un poco más de la parte de arriba del dibujo. El velo de `.fr-mesa` para pantallas angostas pasa de `max-width:359px` a `body.compacta` (la compacta incluye todo lo de menos de 375 de ancho) y empieza más tarde (40 % → 47 %, antes 35 % → 47 %), para que a 320 × 568 quede a la vista una franja de la repisa entre la esquina redonda y el velo (`k13`, «banda con alto»).
- **No cambia:** los dibujos, los textos, los números, Hoy, la bienvenida y las hojas. El alto total de cada tarjeta sigue cambiando con su contenido (Hoy tiene «Ya pagué» y un enlace).
- **Caché** `homecoming-v7.66.5`.
- **Prueba:** `pruebas/v7662/k16-franja-igual.py`: el texto empieza a la misma altura (±1 px) en Hoy, Deudas y Tu plata a 440 × 956, 390 × 844, 360 × 640 y 320 × 568, de día y de noche; falla con la v7.66.4. `k13` sigue pidiendo el velo lleno en los 3 px sobre el rótulo y el contraste; su pin del CSS de `.fr-reloj` pasa de la v7.66.1 a 6r.11.
- **Fotos:** `/mnt/project-files/app/franjas-tamano/`.
- **No comprobado en iPhone.**

### 6r.12 · Arreglos de la lista del 27 oct (v7.66.6) — PEDIDO DIRECTO (a, b; d aplica 6p.9); c DECIDIDO (tarjeta, 27 oct 07:35:51Z) (Wilmer, 27 oct 06:30:39Z, audio transcrito con 15 capturas de la compu; 06:33:09Z: «en el iphone pasa igual»)

Lo que Wilmer pidió con sus palabras y no cambia nada aprobado:
- **a · El % más lejos de la dona.** «el 40% creo que hay que alejarlo unos cuantos píxeles de la dona. Está muy pegado». En «Lo que debés, deuda por deuda», cada etiqueta (punto de color y número) se aleja del borde de afuera del aro hasta 17 px, sin pasar el margen de 16 px de la hoja: a 440 (el iPhone de Wilmer) queda entre 15 y 17 px; a 390, 360 y 320 no cabe más sin achicar el aro (que 6m.5 b fija cerca del 72 % del ancho) y queda a unos 9 px, ahora también a la izquierda. Esos 9 px son un piso: con una letra más ancha que la del contenedor (SF Pro), el número de la izquierda puede entrar 1 o 2 px en el margen. No comprobado con SF Pro. Antes eran 9 px estimados, y a la izquierda unos 2 px reales (los de arriba y abajo pasan de 14 a 22). A la derecha lo que queda más cerca del aro es el punto; a la izquierda, el número, así que su lugar se calcula con el ancho real del número (`ringTW`, medido con la letra de la app) y no con un ancho estimado, que con la letra real lo dejaba a 10 px. El aro y su grosor no cambian. **No comprobado en iPhone** (la letra de Apple no está en el contenedor).
- **b · La raya bajo «Pagos anotados».** «no hay una línea debajo de pagos anotados» y, en la hoja de Carro, «no pusiste las líneas en la parte de abajo». En la hoja de una deuda, «Pagos anotados · N» es la fila de arriba de la lista de pagos: lleva su raya, como dice 6p.9 («entre las filas de una lista va una raya»). Las rayas entre pagos ya estaban (comprobado en su captura de Carro). Se entendió «las líneas en la parte de abajo» del Carro como esta misma raya, la de «Pagos anotados»; si era otra, Wilmer lo dice. **No comprobado en iPhone.**
- **c · El número de los títulos en la línea — DECIDIDO (Wilmer, 27 oct 07:35:51Z, tarjeta «¿Cambiamos la letra de los números de los títulos para que el 4 quede en la línea?»: «Cambiarla»).** «el número 4 de deuda 4. Mira que está muy abajo. Me gustaría que esté en líneas directo». La letra de los títulos (Georgia) dibuja los números «a la antigua»: el 3, 4, 5, 7 y 9 bajan de la línea. El arreglo propuesto cambia la letra de los números de los títulos a Palatino (`@font-face` «HC cifras» con `unicode-range` de 0 a 9 y `local()` a la Palatino del teléfono; las letras siguen en Georgia). La letra «HC cifras» va en `--serif`, así que cambia todos los números que usan esa letra: los títulos y también la marca «homecoming No. NN» de las cajitas del álbum (`.slot-wm`). Como cambiaba la letra que el spec fija para los títulos, esperó su respuesta; entra en la v7.66.6 con su prueba (k17 c). **No comprobado en iPhone ni en la Mac:** el contenedor no tiene Georgia ni Palatino.
- **d · Rayas entre las filas de «Pagos de este mes».** En su captura de la compu la lista no tiene rayas; 6p.9 dice «entre las filas de una lista va una raya… Vale para toda la app». Va una raya de 1 px (--hair) en el hueco de 4 px entre dos filas, alineada con el texto (12 px de cada lado). Ninguna arriba de la primera ni debajo de la última. La fila elegida ya lleva su borde redondeado, así que no lleva raya arriba ni abajo (nunca dos rayas seguidas). Lo vio Diseño en la captura (no es pedido textual de Wilmer; aplica 6p.9). Lo de la fila elegida sin raya es una lectura de «nunca dos rayas seguidas» y se le dice a Wilmer. **No comprobado en iPhone.**

Caché `homecoming-v7.66.6`. Prueba: `pruebas/v7662/k17-lista-27oct.py` (falla con 02cf5d9).

**PENDIENTE (Wilmer, 27 oct 07:37:19Z):** «para historial, la línea con color me gusta pero quiero que las personas puedan escoger los colores de sus deudas, recuerdo que habíamos hablado esto para el carrusel y recuerda ponerle la línea a pagos anotados». La raya de «Pagos anotados» es b (hecho). Escoger el color de cada deuda es comportamiento nuevo: espera su sí en la tarjeta «¿Le damos a cada deuda un color que la persona escoge?». No se encontró una conversación anterior sobre esto para el carrusel. Mientras tanto, la marca de color del historial de pagos **no cambia** (sigue el color que la app le da a cada deuda).

### 6r.13 · «Cuánto del camino llevás» con dos cajitas (v7.66.7) — DECIDIDO (Wilmer, 27 oct 07:34:40Z, tarjeta «¿Cómo ordenamos "Cuánto del camino llevás"?»: «Dos cajitas»)

Lo que pidió en el audio de las 06:30:39Z: «en cuanto del camino llevas, veo que eso no tiene cajitas, no tiene líneas. Todo está flotando». En la hoja «Cuánto del camino llevás» (`shWay`), «Semanas con pagos» (`active_weeks`) y «Pagos anotados» (`pay_count`) dejan de ser dos filas sueltas y pasan a dos cajitas en una fila (`cajitas par`, como «Sus datos»; en columna debajo de 360 px, como todas). La barra, la línea «₡X pagados de ₡Y · N % pagado» y la nota de abajo (`prog_sub`) no cambian. No hay texto nuevo. Foto de la maqueta: `/mnt/project-files/app/lista-27oct/q2-A-*.png`. **No comprobado en iPhone.**

Caché `homecoming-v7.66.7`. Prueba: `pruebas/v7662/k18-camino-cajitas.py`.

### 6r.14 · El «−» de «Ahorro de emergencia» a 340 px (v7.66.7) — ARREGLO de una regla ya aprobada (13 oct, app-p16 «A»: el «−» a 2 px o más del nombre)

Con la letra angosta, a 340 px, en Tu plata › «Tu mes», el «−» de «−₡60,000» quedaba a 1,9 px de «Ahorro de emergencia» (se veía pegado; también con la v7.66.5). Desde 340 px para abajo el «−» cuelga 0,5 em en vez de 0,6 em; con la letra angosta el nombre pasa a dos renglones, como «Lo básico». Con la letra de siempre no cambia nada. Foto antes y después: `/mnt/project-files/app/lista-27oct/tuplata-340-angosta-antes-despues.png`. Prueba: `letratest.py` con las dos letras (fallaba con 02cf5d9 y con 108e6cf con la angosta). **No comprobado en iPhone** (a 440 no aplica).

### 6r.15 · Atrás cierra los consejos y no vuelven solos (v7.66.7) — ARREGLO de una regla ya aprobada (spec 6l A, F2: atrás cierra los consejos sin darlos por vistos; vuelven al abrir la app otra vez)

Al abrir los consejos de una pestaña, la app volvía a pedir los consejos de esa pestaña por dentro (un aviso que espera 0,7 s y que la pantalla se quede quieta). Si la persona tocaba atrás en ese rato, los consejos se cerraban y a los pocos milisegundos se abrían otra vez, en el primer paso, con la página trabada. Se veía poco: hacía falta que la pantalla se moviera al abrirse (en las pruebas, al cambiar la letra de los números, 6r.12 c). Arreglo: al abrirse un recorrido o unos consejos, cualquier aviso pendiente se cancela; y el aviso, antes de abrir, mira también si la persona los cerró con atrás. No cambia nada que se vea cuando no hay atrás. Prueba: `v7662/k19-atras-consejos.py` (falla con 76b2d4e). **No comprobado en iPhone.**

### 6r.16 · En Ajustes, el fondo no se va (v7.66.8) — DECIDIDO (Wilmer, 27 oct 09:03:12Z, página «Tanda del lunes», pregunta 3: «3 A»; pedido del 21 oct con su video: «No quiero que… se desaparezca lo del fondo… O usamos un pop up nativo o que esa tarjeta salga y de ahí que el fondo si se oscurezca»)

**Antes:** en 8 de las 10 filas de Ajustes («Cómo te llamo», «Lo que te llega al mes», «Horas que trabajás a la semana», «Lo básico al mes», «Día de pago», «Ahorro al mes», «Idioma», «Tema»; las hojas `set:*`), al abrir la hoja las filas de Ajustes de atrás se escondían (`body.set-dato .set-scr .set-rows{visibility:hidden}`, de 6l T4d; el motivo, «el rótulo no sale dos veces», está en el commit 17a92ac, no en el spec). «Moneda» y «Más» ya dejaban las filas. De noche el fondo oscuro de la hoja (`.shade`, rgba(32,37,50,.55)) es del mismo color que el fondo de la app (`--ink` #202532): casi no oscurece.

**Ahora (opción A):** la hoja sale abajo, como en toda la app, y Ajustes se queda atrás, oscurecido. Se quita la regla que escondía las filas; esto reemplaza esa parte de 6l T4d. El nombre del dato sale dos veces, en la fila y en la hoja (dicho en la pregunta). De noche el fondo de la hoja oscurece más: rgba(10,12,18,.55), el de la maqueta. Es el mismo fondo para todas las hojas y las confirmaciones de la app, de noche; de día no cambia (rgba(32,37,50,.55)). [lectura de quien construye: la maqueta de día usaba también el oscuro nuevo; la pregunta solo hablaba de la noche, así que el día queda como estaba. Wilmer lo puede corregir.]

**Prueba (`pruebas/v7662/k20-ajustes-fondo.py`):** en cada una de las 10 filas, con la hoja abierta, las filas de Ajustes de atrás se ven (`visibility` visible y el texto de la fila tocada en pantalla, debajo del fondo); el fondo de la hoja de noche es rgba(10,12,18,.55) y de día rgba(32,37,50,.55); de noche, un punto de Ajustes de atrás queda más oscuro con la hoja abierta que sin ella. A 440 × 956 y 320 × 568, de día y de noche. Falla con la v7.66.7.

**Fotos (440 × 956, de día y de noche):** `/mnt/project-files/app/v7668-ajustes/`. **No comprobado en iPhone.**

### 6r.17 · El arte chico nuevo, sin sombra (v7.66.8) — DECIDIDO (Wilmer, 27 oct, hilo de Diseño; `docs/DECISIONES.md` de la rama de Diseño, fila ARTE-CHICO)

Palabras de Wilmer: 07:50:35Z «1 A / 2 A / 3 A …»; 07:51:36Z «la del papelito me gustó»; 07:51:38Z «la b»; 08:37:22Z «done y usemos las tennis que se vean un poco gastadas me gusta»; 15:23:04Z «tenemos más bien que usar la D la que tiene tarjetas y libreta»; 15:37:54Z «quedemonos con la D y ya» y «si quiero que trabajes la transparencia con weave por que de noche se ve sloppy que tengan la sombra albaricoque».

Seis dibujos del estilo de línea nuevo (el de las matas y la repisa), hechos con el modelo de imagen de Weave por Diseño, sin la sombra albaricoque, de día y de noche (la noche la hizo Diseño con su `noche_chica.py`; aquí no se convierte nada). Reemplazan la imagen de seis claves del mapa `WEBP` y salen en todos los lugares que ya usan esa clave:

| Clave | Dibujo nuevo | Dónde sale |
|---|---|---|
| `mug` | taza de peltre (A) | tarjeta del consejo en Hoy, después de «Ya pagué» |
| `tendedero` | libreta de cuentas (A) | hoja «Debés en total» (la dona) |
| `envelope` | sobre con el estado de cuenta (A) | hoja de cada deuda |
| `receipt` | recibos con clip (B) | tarjeta y hoja de los gastos del año |
| `cards` | tarjetas con libreta (D) | hoja de las cuotas, la tarjeta «Armá tu plan» de Deudas y el paso 0 de Armá tu plan (este último, en la hoja de Diseño que vio Wilmer) |
| `lamp` | tenis gastadas (B) | hoja «Cuánto del camino llevás» (el sticker de respaldo `s_double` ya tiene su imagen propia: la lámpara no se ve ahí) |

**Cómo:** `herramientas/arte_chico_v7668.py` lleva cada PNG aprobado (1200 × 900, RGBA) a 1200 × 900 con LANCZOS y lo guarda como WEBP calidad 80, method 6, como `webp()` de `noche_nueva.py`. Solo cambian esas 6 claves (día y noche); el script comprueba que las otras 60 quedan iguales. Los PNG aprobados quedan en `arte/aprobadas/arte-chico-v7668/` (copiados de `/mnt/project-files/diseno/audio-27oct/seis-sin-sombra/`). Ancho del dibujo (píxeles visibles, de día) contra el de antes, medido por la revisión: recibos −13 %, taza +17 %, tarjetas +26 %, tenis el doble (+104 %). Diseño había dicho «el papelito, cerca de un 11 % más ancho»; no se sabe contra qué midió.

**Prueba (`pruebas/v7662/k21-arte-chico-nuevo.py`):** en el mapa, cada una de las 6 claves (día y noche) es 1200 × 900 RGBA y su imagen es la del PNG aprobado (diferencia media por canal ≤ 1,5 sobre 255 con el color multiplicado por la transparencia, y menor que contra el PNG del otro tema); en pantalla, a 440 × 956 de día y de noche, cada lugar muestra el `src` de su clave y del tema; y ninguna otra clave cambió desde la v7.66.7 (md5). Falla con la v7.66.7.

**Fotos (440 × 956, de día y de noche, cada lugar):** `/mnt/project-files/app/v7668-arte-chico/`. **No comprobado en iPhone.**

### 6r.18 · La ventana de «Pagos de este mes», de noche (v7.66.8) — DECIDIDO (Wilmer, 27 oct, hilo de Diseño, tarjeta 21:24:55Z: «Sí, la nueva»; antes, «Aprobar» 20:31:02Z para generarla; `docs/DECISIONES.md` de la rama de Diseño, fila CALENDAR-NOCHE)

Solo cambia la imagen de noche de la clave `calendar` (`WEBP.calendar.night`): la ventanita con el calendario de la hoja «Pagos de este mes» (`shMonth`). El día queda igual, y todas las demás claves también. Diseño la hizo con el modelo de imagen de Weave a partir de la de antes; las nubes cambiaron un poco con la edición (se le dijo a Wilmer). Después de su revisión, Diseño quitó un halo de 1 px y unos puntitos junto al clavo; ese arreglo entra en la revisión de esta versión.

**Cómo:** `herramientas/calendar_noche_v7668.py` lleva el PNG aprobado (`arte/aprobadas/calendar-noche-v7668/calendar-noche-nueva.png`, 1200 × 900 RGBA, md5 8c244fe2825ea6750ca56d5bb5eec3ed, copiado de `/mnt/project-files/diseno/calendar-noche/`) a WEBP calidad 80, method 6, exact (guarda el color bajo lo transparente; la revisión midió que no cambia nada visible: el PNG de Diseño ya viene sin halo). No pasa por la conversión a noche: ya es la de noche. Los stickers de «A tiempo» (`ontime*`) usan `calendar` solo de respaldo y ya tienen imagen propia.

**Prueba (`pruebas/v7662/k22-calendario-noche.py`):** en el mapa, `calendar.night` es el PNG aprobado (misma comparación que k21) y `calendar.day` es el de la v7.66.7 (md5); en pantalla, a 440 × 956 de noche, la hoja «Pagos de este mes» muestra la nueva y de día la de siempre. k21 deja de contar `calendar` entre las claves que no cambian. Falla con la v7.66.7.

**Fotos (440 × 956, de noche, antes y ahora):** `/mnt/project-files/app/v7668-arte-chico/`. **No comprobado en iPhone.**

## 6s, v7.70.1 (28 oct) · El atajo de «Ya pagué» en los consejos de Deudas

**DECIDIDO** (Wilmer, 28 oct 02:23:52Z, tarjeta en el hilo de App: «Así»). Pedido del 21 oct 08:41:30Z, dictado: «agreguemos en el tour… la explicación del ya pagué, porque no se entiende… que deslice y le dé ya pagué y se vea cuando colapsa. Y ya después de eso vuelve a su estado original». Cambia lo del 17 oct (P2: «no lo metamos en el tour»); manda lo último. Borrador, fotos y la revisión: `docs/investigacion/2026-10-21/tour-yapague/` (spec-borrador.md, INFORME-28oct.md) de la rama de App; fotos en `/mnt/project-files/app/tour-yapague/v770/`. Se construye sobre la v7.70 (PRO) y va primero a `beta-prueba`.

### 6s.1 · Dónde y cuándo
- **Un consejo más en Deudas, al final:** después de «Tu plan» y «A cuál le toca primero» (o «Probá sin miedo»), queda «3 de 3». Con ₡0 de más (8e 14 A: un solo consejo) queda «2 de 2». El recorrido de Hoy no cambia.
- Sale cuando salen los consejos de Deudas: la primera vez que abrís Deudas, con «¿Cómo funciona esta pantalla?» y con «Ver el recorrido otra vez».
- **Solo si hay dónde mostrarlo:** dos deudas o más y una fila de la lista con pago pendiente este mes (las mismas filas que llevan «Ya pagué» escondido). Si no, el paso no sale: todo lo del mes pagado, una sola deuda, o lo único pendiente son compras a cuotas agrupadas en «Tus cuotas ›» (también una compra a cuotas sola, si su fila no está en la lista que ilumina el marco). No hay demo con una fila inventada.
- Si los consejos ya salieron en un mes sin pendientes, el paso sale después con «¿Cómo funciona esta pantalla?» o «Ver el recorrido otra vez», si hay algo pendiente.

### 6s.2 · Qué se ve
Durante el paso, «Tus deudas» se muestra en lista (el deslizar solo existe en la lista); al terminar el recorrido («Listo» o «Saltar») vuelve el carrusel si el recorrido lo cambió. El marco ilumina la lista. La demo corre en la **primera fila con pago pendiente**, la fila de verdad:

| Momento | Qué pasa |
|---|---|
| 0 – 0,5 s | La fila quieta. El 0 es cuando la tarjeta del paso **terminó de aparecer** (al tocar «Siguiente», la tarjeta tarda ~0,75–0,95 s en llegar); mientras aparece, la fila no se mueve. |
| 0,5 – 0,8 s | Aparece el círculo gris sobre la fila (el dedo; el mismo círculo del paso 2 de Hoy, 6l T5). |
| 0,8 – 1,7 s | La fila se corre a la izquierda lo que mide «Ya pagué» (112 px); sale «Ya pagué» en albaricoque. |
| 1,7 – 2,3 s | El círculo va a «Ya pagué» y lo toca de mentira: se achica y el botón se oscurece un instante. No abre la hoja. |
| 2,5 – 3,2 s | La fila vuelve deslizándose y se cierra sobre el botón. |
| 3,7 s | Todo queda como estaba. |

Una vez cada vez que se abre el paso; no se repite sola. Un dedo de verdad sobre la fila corta la demo y el deslizar funciona. El círculo tapa lo que tapa un dedo (el monto, parte de «pagué»).

### 6s.3 · El texto (ES y EN, regla 7)
| Clave | Español | Inglés |
|---|---|---|
| `ct_debts3_t` | Atajo para «Ya pagué» | Shortcut for “I paid” |
| `ct_debts3_b` | En la lista, deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada. | In the list, swipe a debt to the left and tap “I paid”. Swiping alone records nothing. |

El inglés lo revisa una persona antes de la beta, como los demás.

### 6s.4 · Es de mentira
No hace clic, no abre la hoja «Ya pagué» y no escribe en los datos. Solo se guarda lo que el recorrido ya guardaba (`S.tips`, `S.tourStep` y lo que la v7.70 ya escribe al abrir Deudas, como `swDay`); ningún dato de deudas, pagos ni plata. Al terminar, la fila queda como estaba: sin la clase de la demo, sin el círculo y cerrada. El «Ya pagué» de verdad sigue funcionando durante el paso: abre la hoja de siempre y el pago se anota solo si la persona lo guarda.

### 6s.5 · Reducir movimiento y lector de pantalla
- Con «reducir movimiento»: la fila sale abierta y quieta, con «Ya pagué» a la vista y el círculo quieto encima. Al terminar el recorrido queda cerrada.
- Lector de pantalla: se lee la tarjeta (ya es `aria-live`); la fila y el círculo de la demo van con `aria-hidden`. El gesto es un atajo; «Ya pagué» sigue en Hoy y en «Pagos de este mes». No comprobado con VoiceOver.

### 6s.6 · La pista vieja (P2, v7.64) se quita
`swHintDue`, `.sw-hint` y `sw_hint` dejan de salir (`SW_PISTA=false`; el código queda por si se vuelve). No se enseña lo mismo dos veces.

### 6s.7 · Pruebas
- **Prueba nueva, escrita por otro que no construye** (regla 12), desde este texto: paso al final de Deudas con su número; lista durante el paso; la fila se corre ≥ 100 px con «Ya pagué» visible; el círculo pasa sobre «Ya pagué»; la fila vuelve deslizándose (no de golpe); ninguna hoja abierta y los datos iguales antes y después; con «Listo» y con «Saltar» vuelve el carrusel; la pista vieja no sale; 320×568 en inglés sin que la tarjeta tape la fila; «reducir movimiento»; no sale con todo pagado, con una deuda ni con solo cuotas agrupadas (incluido el caso de una compra a cuotas sola como único pendiente: el marco y la fila de la demo tienen que coincidir o el paso no sale); de noche «Ya pagué» con contraste ≥ 4,5:1. Falla con la v7.70.
- **tourtest:** recorre también este paso; la demo (animación finita y acotada a 3,7 s) no cuenta en la regla «quieto» de la tarjeta, que sí tiene que quedar quieta. No se acorta la demo para que pase.
- **v760b d1-06:** con ₡0 de más y dos deudas con pago pendiente, Deudas tiene 2 consejos («Tu plan» y el atajo).

**No comprobado:** iPhone y Safari (Web Animations con `fill`), VoiceOver, que el círculo se lea como un dedo de noche (contraste bajo sobre la fila oscura).

## 6t, v7.70.2 (28 oct) · Los números de «Tu mes» se mueven con lo que ya apartaste o pagaste

**DECIDIDO** (Wilmer, hilo de App, 28 oct 05:58:01Z: «1. C / 2. A - Si»). Pedido del 28 oct 05:40:47Z: «el ahorro de emergencia no funciona de forma dinámica, agregué 20mil en el escenario de test y los -60mil no se redujeron a -40mil, quiero que los números siempre funcionen de forma dinámica»; 05:42:27Z: «lo mismo pasa con los gastos del año… los 28708 no se movieron ni en su propia sección ni en tu mes». Reproducido en la v7.70 (scripts y notas: `docs/investigacion/2026-10-28/numeros-quietos/` de la rama de App). Se construye sobre la v7.70.1 y va primero a `beta-prueba`. **La parte 6t.2 cambia la cuenta: pasa por Revisión (matemática) antes del código.**

**Revisión 1** (28 oct, `/mnt/project-files/revision/v770-revision-6t-2026-10-28.md`, sobre 2ff39a4): F1 y F2 bloqueaban; F3 y F6 se arreglan. **Respuestas de Wilmer** (chat del proyecto, 06:47:31Z): «1. B pero como funciona, mejor un mes no? / 2. Mes pero si hay que preguntarle a la gente si pagaron todo y de ahí poder hacer lo que deseen no o acomodar? la mate tiene que ser impecable siempre, es parte de nuestra confianza al usuario / 3. 0». Entraron: F2 «Mes» (6t.1), F3 (6t.1), F6 «₡0» (6t.2). F1 (6t.2 b) espera el número de meses de gracia. La pregunta «¿Pagaste todo?» va en 6t.4 y espera su elección.

### 6t.1 · «Tu mes» en dos filas cuando va a medias (tarjeta 1, «Dos filas»)
Vale para **Ahorro de emergencia** y **Tus deudas**. «Lo que te queda» no cambia con esto: lo apartado o pagado ya salió del bolsillo, y la suma de las filas sigue siendo la misma que hoy.

**Ahorro de emergencia.** `fm` = el ahorro al mes (`monthParts().fund`). `A` = lo apartado en este ciclo: la suma de las entradas positivas de `fundLog()` con fecha ≥ el último día de pago (`localISO(paydays().last)`), la misma que hoy usa `fundDone`. Con `a = min(A, fm)`:
| Caso | Qué muestra |
|---|---|
| `fm` = 0 | Como hoy, sin monto: «Por apartar, lo que puedas» si `A` = 0 y «Apartado ✓» si `A` > 0. |
| `A` = 0, o round(`a`) = 0 (menos de medio colón o dólar, F3) | Como hoy: una fila «Ahorro de emergencia · Por apartar» con −`fm`. |
| 0 < `A` < `fm` − 0,5 (el margen de hoy) y round(`a`) ≥ 1 | **Dos filas**, las dos con el título «Ahorro de emergencia»: la primera con «Apartado ✓» y −`a`, marcada como hecha (la clase `ok` de hoy); la segunda con «Por apartar» y −(`fm` − round(`a`)). La primera se redondea y la segunda es lo que falta, para que las dos sumen exacto. |
| `A` ≥ `fm` − 0,5 | Como hoy: una fila «Apartado ✓» con −`fm`. Si apartaste de más, la fila no lo dice (igual que hoy). |

**Tus deudas** (solo con deudas con saldo, `live`; sin deudas con saldo queda como hoy). `D` = el pago al mes (`monthParts().plan`). `P` = lo pagado **en el mes de calendario**: la suma, redondeada a la unidad, del `total` de los pagos sin «extra» con fecha entre el día 1 de este mes y hoy, también los de deudas quitadas. Es la misma ventana de «Pagos de este mes», `debtsDone` y la barra del PRO (F2, Wilmer «Mes»; antes decía `monthParts().paid`, que cuenta desde el último día de pago y solo coincide con día de pago 1). `monthParts().paid` no cambia: sigue sirviendo para el caso sin deudas con saldo. Con `p = min(P, D)`:
| Caso | Qué muestra |
|---|---|
| `P` = 0, o round(`p`) = 0 (F3) | Como hoy. |
| 0 < `P` < `D` y no están todas pagadas (`debtsDone` falso) | **Dos filas** con el título «Tus deudas»: la primera con «Pagado ✓» y −`p`, marcada como hecha; la segunda con «Por pagar» y −(`D` − round(`p`)). La segunda abre lo mismo que abre hoy la fila. |
| `debtsDone` o `P` ≥ `D` | Una fila, como hoy («Pagadas este mes ✓» si `debtsDone`; si no, con su línea de hoy) y −`D`. |

- Las dos filas abren lo mismo que abre hoy la fila única. Los montos usan el «−» pegado de siempre (6l T6). La suma de las dos es exacta: −`a` − (`fm` − `a`) = −`fm`, y lo mismo con `D`.
- Sin texto nuevo: «Apartado ✓», «Por apartar», «Pagado ✓» (`yv_row_paid`) y «Por pagar» (`mp_to_pay`) ya están en el diccionario, en ES y EN.
- Con el PRO, la barra de la fila va una sola vez, debajo de la segunda fila (o de la única).
- «Gastos del año» sigue en una fila: la app no lleva cuánto apartaste para cada gasto. Se mueve con 6t.2.
- Solo cambia «Tu mes». Hoy y el número de arriba de Tu plata no cambian de forma; sus números son los mismos. (El recibo de «Hasta que te paguen» ya no existe desde la v7.57, 6o.)

### 6t.2 · Un gasto del año pagado deja de restar hasta que toca apartar otra vez (tarjeta 2, «Sí») · CAMBIA LA CUENTA
- Hoy: `yearlyMonthly()` solo descuenta los de «una sola vez» pagados (v7.29, 6e8 B). Uno de cada año pagado sigue restando `round(amount/12)` aunque la hoja diga «Volvés a apartar desde {mes}».
- **Nuevo:** `yearlyMonthly() = Σ (resta0(y) ? 0 : round(amount/12))`, con «resta 0» de 6t.5 punto 5 (en el código `yrCounts0`; nota del revisor, 28 oct: con la gracia de 6t.2 b, `yrDone` también es verdadero en la gracia mientras la cuenta sigue apartando, así que la cuenta no usa `yrDone`; `yrDone` solo decide «Pagado ✓» y el botón). Antes decía `yrDone(y)`. `yrDone` ya es la regla de «pagado en este ciclo» (v7.25/v7.29): uno de una sola vez pagado, siempre; uno de cada año, desde que se paga hasta que termina su mes de cobro. Ejemplo: Regalos de diciembre, ₡120,000, pagado el 28 oct 2026: resta ₡0 hasta el 31 dic 2026 y ₡10,000 desde el 1 ene 2027, que es el mes que dice la hoja.
- Se mueve todo lo que sale de `yearlyMonthly()`, sin tocar nada más: «Gastos del año» en su tarjeta y en «Tu mes», «Lo que te queda» (Tu plata y Hoy), la quincena del PRO (`y1`, `y2`) y sus barras. Con los datos de ejemplo: ₡28,708 → ₡18,708 y «Lo que te queda» sube ₡10,000.
- **La hoja del gasto** (`shYearlyView`): la cajita «Apartá al mes» dice ₡0 cuando resta 0 (6t.5 punto 5; antes decía `yrDone(y)`), igual que hoy uno de una sola vez pagado (F6, Wilmer «0»). Así la hoja, la lista y la cuenta dicen lo mismo.
- Si todos los gastos del año están pagados, `yearlyMonthly()` da 0 y la fila «Gastos del año» de «Tu mes» no sale (como hoy con los de una sola vez).
- La lista de «Gastos del año» dice lo mismo que la cuenta: un gasto de cada año pagado en este ciclo lleva «Pagado ✓» (como hoy) y **sin** la línea «{monto} al mes» debajo del monto. Los de una sola vez siguen con «Una sola vez».
- «Todavía no lo pagué» lo devuelve a restar en el acto.
- **6t.2 b · Un gasto marcado pagado después de su mes de cobro (F1): 2 meses de gracia.** Wilmer (chat del proyecto, 06:51:04Z): «Ok 2 meses pero quiero que a la gente le quede claro y el app le pregunte o haya un mecanismo de explicación, algo». Regla (la B de Revisión, con `G` = 2): `k` = los meses entre el mes de cobro y el mes de la fecha del pago, de 0 a 11 (`(mes del pago − y.month + 12) % 12`). Si 1 ≤ `k` ≤ 2, el pago **cuenta para el cobro que ya pasó**: la cuenta sigue apartando `round(amount/12)` para el próximo. Si no (`k` = 0, o 3 a 11), cuenta para el próximo cobro, como `yrDone` hoy, y resta 0 hasta que termina ese mes. La lista y la hoja dicen «Pagado ✓» si el pago cuenta para el cobro que viene, o si cuenta para el cobro que acaba de pasar y hoy estamos en los 2 meses después de ese cobro (aclaración de quien construye, 28 oct: así lo dice la fórmula de 6t.5 punto 5; no importa cuándo se anotó el pago, solo para qué cobro cuenta; no cambia ningún monto). Así, en los 2 meses después del cobro, quien pagó a tiempo y quien pagó tarde ven lo mismo: «Pagado ✓». Ejemplos: Regalos de diciembre pagado el 28 oct 2026 (cuenta para diciembre 2026) dice «Pagado ✓» el 1 ene 2027 y deja de decirlo el 1 mar 2027; Riteve de setiembre marcado el 28 oct 2026 con «El próximo» (cuenta para setiembre 2027) dice «Pagado ✓» hasta el 30 nov 2027 y desde el 1 dic 2027 vuelve a «Ya lo pagué». Ejemplo: Riteve de setiembre, ₡14,500, marcado el 28 oct 2026 (`k` = 1): cuenta para setiembre 2026, sigue ₡1,208 al mes para setiembre 2027, y dice «Pagado ✓» hasta el 30 nov 2026. **En la gracia, la fila de la lista conserva «{monto} al mes»** (₡1,208), porque la cuenta lo sigue restando: así la lista suma lo mismo que «Gastos del año» (revisor, 06:59Z). Regalos de diciembre marcado el 1 ene 2027: cuenta para diciembre 2026 y la app sigue apartando para diciembre 2027.
- **Cómo se le explica: DECIDIDO A, la app pregunta** (Wilmer, 07:01:33Z: «y A para la otra»). La B queda como historia. El texto de A es el de la maqueta que vio Wilmer: «¿De cuál {mes} es este pago?», «✓ El que pasó · Set. {año} · Seguís apartando», «El próximo · Set. {año + 1} · Dejás de apartar», «Guardar». La línea de después de la gracia («Ya anotaste el de…», abajo) no la vio: espera su sí, y sin ella se construye igual. Solo cuando el pago cae en la gracia (1 ≤ `k` ≤ 2). Maquetas a 440: `/mnt/project-files/app/pagaste-todo/tira-gracia-440.png` (A día, B día, A noche, B noche).
  - **A · La app pregunta.** Al tocar «Ya lo pagué», la hoja pregunta «¿De cuál {mes} es este pago?» con dos cajitas: «✓ El que pasó · Set. {año} · Seguís apartando» (marcada) y «El próximo · Set. {año + 1} · Dejás de apartar», y «Guardar». Si elegís «El próximo», cuenta para el próximo cobro (resta 0). Se guarda la elección en el gasto.
  - **B · La app explica (recomendada).** No pregunta: cuenta para el que pasó, y la hoja dice «Pagado ✓ el {fecha}. Contó para el de {mes} que pasó: seguís apartando para {mes} de {año}.».
  - **Bordes que quedan (revisor):** con B no se puede anotar el del próximo año durante la gracia (con A sí). Cuando termina la gracia (el 1 dic en el ejemplo), el gasto vuelve a «Se paga en setiembre: faltan 9 meses» con «Ya lo pagué»; si la persona lo toca otra vez por error, cuenta como el del próximo (`k` = 3) y la app deja de apartar 10 meses. Para eso, hasta el próximo mes de cobro la hoja dice una línea más: «Ya anotaste el de {mes corto} {año} el {fecha}.» (texto nuevo).
  - Texto nuevo en ES y EN (regla 7) de la opción que elija Wilmer; el inglés se escribe después de elegir. Mes corto: «set.» (6r.6, Wilmer 26 oct). Fuera de la gracia, la hoja dice lo de hoy (`yv_paid_year`).
- **Notas de Revisión que quedan como están:** F4, el gasto vuelve el día 1 aunque el período de pago empiece otro día (es lo que dice la hoja); F5, el paso 3 de Armá tu plan usa la parte rebajada (consecuencia directa de 6t.2).

### 6t.3 · Pruebas
- **Los 6 casos que pidió Revisión** se agregan a la prueba independiente: el redondeo para abajo (m3), el pago el último día del mes de cobro (m4), F1 (pago tarde, con la gracia que elija Wilmer), F2 (día de pago 15 y 30, pagos antes y después del día de pago), la quincena del PRO y lo apartado de menos de 0,5. También t05a: con `a` = 8,000.50 de 20,000, las filas son 8,001 y 11,999.
- Revisión mira el spec y la prueba otra vez antes de construir.
- **Prueba nueva, escrita por otro que no construye** (regla 12), desde este texto; falla con la v7.70.1: ahorro con 0, a medias, justo y de más; deudas sin pagar, a medias (una pagada de varias y un pago parcial), todas pagadas y la última deuda pagada; las filas de «Tu mes» suman exacto lo que te queda; un gasto de cada año pagado deja de restar en «Gastos del año», «Tu mes», Hoy y el número de arriba de Tu plata, y vuelve el 1 del mes siguiente a su mes de cobro (reloj fijo, en el último día y el primero); «Todavía no lo pagué» lo devuelve; 320/390/440, ES y EN, día y noche.
- Las pruebas viejas que modelan la regla vieja de `yearlyMonthly` (v725test, v734test u otras) se ponen al día con este texto y se dice cuáles.
- Puestas al día en la construcción (proto/v7702-codigo, un commit cada una; las de 6t.1 fallan con la v7.70.1): por 6t.1 (dos filas), `v759test` p6-01, `rtest` r20, r05 y rc3, `v765/t65-p26` (X29); por 6t.4 B (si sale «¿Pagaste todo?», tocan «No, me falta pagar», lo de antes), `v725test`, `v751/v750-7` y `cazatest`. v734test no cambió.

**No comprobado:** iPhone. **Fuera de esto:** la cuota de cada mes cuando se vuelve a apartar sigue siendo `amount/12`, aunque la hoja sugiere `ceil(amount/meses que faltan)` (6p.8); no se toca aquí.

### 6t.4 · «¿Pagaste todo?» al anotar un pago a medias · DECIDIDO B (Wilmer, hilo de App, 07:01:33Z: «B pero quiero que reescribamos el texto a algo mas directo y entendible»)
**Texto de la hoja (APROBADO, Wilmer 07:02:30Z «perfecto»; la línea de abajo la cambió él a las 07:02:08Z: «y si alguien no se acuerda?… una señora de 60 no se va acordar, mi barbero tampoco»):** título «¿Pagaste todo lo de {nombre} este mes?»; cajitas «Según tu plan · {parte}» y «Pagaste · {lo pagado este mes}»; botones «Sí, era todo» y «No, me falta pagar»; debajo, «Si era todo, tenés {resto} más para gastar este mes.». El inglés se escribe al construir y lo revisa una persona antes de la beta. Sin la línea «Faltan…» (repetía las cajitas). Reemplaza el texto de la tabla de abajo, que queda como historia de la propuesta.
Idea de Wilmer (06:47:31Z): «preguntarle a la gente si pagaron todo y de ahí poder hacer lo que deseen no o acomodar… la mate tiene que ser impecable siempre». Maquetas a 440, de día y de noche: `/mnt/project-files/app/pagaste-todo/tira-pregunta-440.png` (de izquierda a derecha: A día, B día, A noche, B noche; datos de ejemplo, Tarjeta BAC: le tocan ₡140,000, anotaste ₡84,000).

**Cuándo sale.** Al tocar «Anotar el pago» en «Ya pagué», si con ese pago la deuda sigue pendiente este mes por ₡1 o más (en `monthPayments()`, lo pagado este mes < su parte), le queda saldo y el pago no es «extra». No sale con el pago que salda la deuda, en la bienvenida (pagos `pre`) ni en «Anotar un pago extra». **Con B, «Sí, era todo» solo sale si lo pagado este mes llega al mínimo que se cobra (`dueMin(d)`)**: con menos del mínimo, dar la deuda por pagada escondería un atraso y su cargo, así que no hay pregunta y queda pendiente, como hoy (nota de la directora, 06:50Z). En un préstamo la parte suele ser la cuota, así que la pregunta casi nunca sale. Ejemplo de las fotos: Tarjeta BAC, mínimo ₡55,500, anotaste ₡84,000: sí sale. La hoja cambia a la pregunta; el pago todavía no se guardó.

**Qué se ve** (historia: estos textos son los de la propuesta; lo que se construye es el texto APROBADO de arriba, `pa_q`, `pa_plan`, `pa_paid`, `pa_yes`, `pa_no`, `pa_line`). Título «¿Pagaste todo lo de {nombre} este mes?»; dos cajitas «Tu plan le toca · {parte} · este mes» y «Anotaste · {lo pagado este mes con este pago}»; la línea «Faltan {resto} para lo de este mes.»; dos botones y una línea chica.

**Después de «Sí» o «No»** (aclaración de quien construye, 28 oct; corregida a las 08:50Z): pasa lo mismo que hoy al guardar un pago (v7.70.1, el `closeSheet()` del final de `payConfirm`; en la v7.70.2 está en `payCommit`): la hoja de la pregunta se cierra, la pantalla se pone al día y sale el aviso de las horas. Si «Ya pagué» se abrió desde otra hoja (por ejemplo «Pagos de este mes»), se vuelve a esa hoja, ya al día, como dice la regla de 6e8 («una hoja abierta desde otra vuelve a ella»); si se abrió desde una tarjeta, no queda ninguna hoja abierta. La primera versión de esta nota decía «No vuelve a «Pagos de este mes»»: estaba mal, no era lo que la app hace hoy.

| | A · «Me equivoqué al anotar» | B · «El banco me cobró menos» (recomendada) |
|---|---|---|
| Botón de arriba | «Sí, fueron {parte}»: el pago se guarda por lo que completa la parte (como si lo hubieras escrito así; el interés se calcula igual que hoy con ese monto). | «Sí, era todo»: el pago se guarda como lo escribiste y la deuda queda **pagada este mes** con eso. |
| Botón de abajo | «No, fueron {monto}»: se guarda como lo escribiste y queda pendiente lo que falta. | «No, me falta pagar»: se guarda como lo escribiste y queda pendiente lo que falta (como hoy). |
| Línea chica | «Con «Sí», el pago se anota por {parte}.» | «Si era todo, los {resto} vuelven a «Lo que te queda» este mes. El mes que viene, el plan sigue igual.» |
| Riesgo | Si de verdad pagaste lo que escribiste y tocás «Sí», la app anota plata que no pagaste y el saldo baja de más. | Ninguno con la plata: nunca anota lo que no pagaste. Cambia la cuenta del mes (abajo). |

**Lo que hay que saber de B (revisor, 06:59Z).** En el ejemplo, Tarjeta BAC es la deuda a la que el plan manda «lo de más» (₡84,500 de los ₡140,000): con «Sí, era todo» por ₡84,000, ese mes casi no va nada de más. El mínimo (`dueMin`) como tope es una propuesta de la directora, no de Wilmer. Hay una opción C: los dos botones de B más «Me equivoqué: fueron {parte}» (tres botones). B es el cambio grande (dato nuevo, `monthPayments`, `monthParts`, 6t.1, el PRO, pruebas); A solo cambia el monto (con A, falta decir si el interés escrito a mano se recalcula). Con «Mes» de Wilmer (6t.1) esta pregunta va junta: «Mes pero si hay que preguntarle a la gente si pagaron todo».

**La cuenta de B (para Revisión, no construido).** Se guarda en el pago una marca `all:1`. Para esa deuda y ese mes, `monthPayments()` la da por pagada con lo pagado (`pend` = 0). El pago al mes que resta «Tu mes» este mes es `D' = D − Σ (parte − pagado)` de las deudas con la marca; «Lo que te queda» sube en esa diferencia. Lo que no pagaste no se pasa a otra deuda. El mes siguiente vuelve `D`. «Deshacer» del pago quita la marca. Lo revisa Revisión antes de construir, con estos puntos del revisor: `max(0, parte − pagado)` (un segundo pago el mismo mes); una deuda marcada y después quitada (`goneRows` no tiene parte); 6t.1 y `debtsDone` reescritos con `D'`; si las compras a cuotas entran o no; `mathcheck.py` y las pruebas de `monthParts` al día; que la marca `all:1` sobreviva la fusión del respaldo (`okShared` la deja pasar; la fusión de tres vías no se comprobó). `simulate` no se mueve con la marca; «Terminás» sí (6t.5, punto 7).

**Texto nuevo** (ES y EN, regla 7): el título, las dos cajitas, «Faltan…», los botones y la línea chica de la opción que elija Wilmer. El inglés lo revisa una persona antes de la beta.

### 6t.5 · Revisión 2 (28 oct, 07:03Z, `/mnt/project-files/revision/v770-revision-6t-r2-2026-10-28.md`): lo que entra antes de construir
1. **Con una deuda marcada «Sí, era todo», 6t.1 usa `D'` en vez de `D`** (bloqueaba): «Pagado ✓» −`p` con `p = min(P, D')`; «Por pagar» −(`D'` − round(`p`)); la condición `P ≥ D'`; y `debtsDone` = hay filas, todas pagadas (una marcada cuenta como pagada) y Σ `paidTotal` ≥ `D'` − 0,5. La barra de deudas del PRO y la quincena usan `monthParts().debt` = `D'`. `monthParts({budget})` de Armá tu plan sigue con `D` (es el plan de los meses que vienen).
2. **`D'` exacto:** para cada deuda **viva** con un pago `all:1` con fecha en este mes, `resto = max(0, round(parte − pagado))` (`parte` la del plan del mes en `monthPayments`; `pagado` la suma de sus pagos sin «extra» del mes); `D' = D − Σ resto`. Las deudas quitadas no restan (no tienen parte). El `{resto}` de la hoja es exactamente lo que sube lo que te queda.
3. **El mínimo de 6t.4 se mide con el saldo de inicio de mes** (bloqueaba): `dueMin` sobre el `start` de `monthPayments` (saldo de hoy + el capital de lo pagado este mes), no sobre el saldo de después del pago. Si no, con una deuda por terminar la pregunta salía con menos de lo que cobra el banco y escondía un atraso.
4. **La fecha del pago:** la pregunta y la marca solo valen si la fecha del pago es de este mes. Con fecha de otro mes, no hay pregunta.
5. **El dato de 6t.2 b:** `y.next = 1` se guarda solo si, dentro de la gracia, se elige «El próximo». «El que pasó» no guarda nada. «Ya lo pagué» fuera de la gracia y «Todavía no lo pagué» borran `next`. Con mes de cobro `M` y la fecha del pago `f`: `k = (mes(f) − M + 12) % 12`; `ciclo(f) = año(f) + (mes(f) > M ? 1 : 0)`; `cubre(y) = ciclo(f) − (1 ≤ k ≤ 2 && !y.next ? 1 : 0)`; `Y = yrNextYear(y)`. Resta 0: una sola vez pagado, o uno de cada año con `cubre(y) === Y`. «Pagado ✓» (lista y hoja): eso, o `cubre(y) === Y − 1` con hoy en la gracia (`kHoy` entre 1 y 2). El `{año}` de las cajitas de A sale de `cubre` (Regalos marcado el 1 ene 2027: «El que pasó · Dic. 2026», «El próximo · Dic. 2027»).
6. **Validadores** en `okShared`/`okFile`: `(y.next===undefined||y.next===1)` y `(p.all===undefined||p.all===1)`.
7. **«Terminás en…» con la marca · DECIDIDO «Sí, se corre»** (Wilmer, project chat, 28 oct 13:16:24Z: «Si», a la pregunta de la coordinadora de las 07:11:54Z: «Si alguien toca «Sí, era todo» en una deuda pagada a medias, ¿puede correrse la fecha de «Terminás de pagar en…»? Sí (recomendada): si pagó menos, la fecha nueva es la honesta.»; Revisión recomendaba lo mismo). `MARCA_MUEVE_PLAN` queda en `true`. `simulate` y `mathcheck.py` no se mueven (`simulate` solo lee saldos y el pago al mes). `monthEnd` y `f5Base` sí leen `monthPayments`; con la marca, «Terminás», «Lo de más va a», «Esa plata va a» y el paso 5 dejan de suponer que pagás el `{resto}` este mes. Se construyó con «Sí» detrás de un solo interruptor (`MARCA_MUEVE_PLAN`); con `false`, `monthEnd`/`f5Base` leerían `monthPayments` sin la marca. Sube a `beta-prueba` con la pasada completa en verde y el revisor.
8. **Pruebas con la marca:** una sola; dos en el mes; marca y después pagar el resto; marca y después quitar la deuda; marca con «Deshacer»; el mes siguiente vuelve `D`; «Terminás» antes y después de «Sí, era todo»; deuda por terminar (saldo ₡20,000, mínimo ₡20,000, pago ₡15,000: no hay pregunta); fecha del mes pasado (no hay pregunta).

### 6t.6 · «Ya lo pagué» otra vez: la app pregunta (v7.70.3) · DECIDIDO C
Wilmer, hilo de App, 28 oct 15:03:51Z: «las recomendadas me parecen» = «1A 2A 3C 4A» de la página `https://claude.ai/artifact/D6HDUH6rvLXAP8Ld7wfEPF` (la 3 tenía A una línea en la hoja, B nada, C la app pregunta; recomendada C). Reemplaza la línea «Ya anotaste el de {mes corto} {año} el {fecha}.» de 6t.2 b (bordes), que no se construye.
- **Cuándo:** al tocar «Ya lo pagué» en la hoja de un gasto de cada año (no de una sola vez) que **no** está «Pagado ✓» (`!yrDone(y)`), fuera de la gracia, y que ya tiene un pago que contó para el cobro anterior: `yrCubre(y) === yrNextYear(y) − 1`. Ejemplo: Riteve de setiembre marcado el 28 oct 2026 con «El que pasó» (cubre 2026): del 1 dic 2026 al 30 set 2027 la pregunta sale; desde el 1 oct 2027 (la gracia del de 2027) sale «¿De cuál setiembre es este pago?» como siempre.
- **Qué sale:** una hoja como «¿Pagaste todo?» (`shPayAll`): el dibujo del recibo, «Gasto del año», el nombre, la línea `yv_again_q` «Ya anotaste el de {mes corto} {año} el {fecha}. ¿Es otro pago?» ({mes corto} de `months_abbr`, «set.»; {año} = `yrCubre(y)`; {fecha} = `fmtLong(y.paid)`), y dos botones: «Sí, es otro» (`yv_again_yes`, albaricoque) y «No, es el mismo» (`yv_again_no`, suave).
- **«Sí, es otro»:** lo mismo que «Ya lo pagué» hoy fuera de la gracia: `y.paid` = hoy, se borra `next`, el aviso de siempre (`yv_paid_toast`), se guarda y vuelve a la hoja del gasto, que dice «Pagado ✓».
- **«No, es el mismo»:** no guarda nada; vuelve a la hoja del gasto como estaba (la pila de hojas de 6e8: `closeSheet()`).
- **Lo que cuesta (dicho a Wilmer al entregar):** quien paga a tiempo su gasto del año siguiente (Riteve en setiembre de 2027) también ve la pregunta una vez y toca «Sí, es otro». Con una regla más angosta (por ejemplo, solo en los meses justo después de la gracia) eso no pasaría; no se hace sin su sí.
- **Inglés (regla 7), espera que lo lea alguien que hable inglés:** `yv_again_q` «You already logged the {month} {year} one on {date}. Is this another payment?», `yv_again_yes` «Yes, it's another one», `yv_again_no` «No, it's the same one».
- **Pruebas:** sale con el caso del ejemplo; no sale en la gracia, ni con «Pagado ✓», ni la primera vez (sin `paid`), ni en uno de una sola vez, ni con `yrCubre(y) ≤ yrNextYear(y) − 2`; «Sí» y «No» hacen lo de arriba; a 320, de noche y en inglés, sin cortes.

### 6t.7 · Una deuda que termina este mes con menos de su parte cuenta como pagada (v7.70.3) · DECIDIDO A · REGLA DE LA CUENTA, va a Revisión antes de construir
Wilmer, hilo de App, 28 oct 15:03:51Z (la misma respuesta, «4A»). La página decía: «Cuenta como pagada: la app no te pide esos ₡33 y vuelven a «Lo que te queda». Cómo se ve en «Tu mes» lo revisa Revisión antes de construir.»
- **Hoy:** el plan le pone a Visa su saldo más un interés estimado (₡1,033); el banco cobra el saldo (₡1,000). `monthPayments` ya deja la fila pagada (v7.59: una deuda en ₡0 con pagos de este mes no pide nada), pero `monthParts().debt` sigue siendo `D` (o `D'` solo con marcas `all:1`): «Tu mes» dice «Por pagar −₡33» (X29 de `t65-p26`).
- **Propuesta (para Revisión):** una deuda con saldo ≤ 0,005 y pagos regulares de este mes (la rama `pend = 0` de v7.59) cuenta como marcada «Sí, era todo»: `resto = max(0, round(parte − pagado))` entra en `D' = D − Σ resto` (6t.5 punto 2), sin guardar ninguna marca. Así lo que no se pagó de su parte vuelve a «Lo que te queda», `debtsDone` y la fila «Pagadas este mes ✓» salen cuando todas están pagadas, y la quincena y la barra del PRO usan `D'`, igual que con la marca. «¿Pagaste todo?» ya no sale cuando el pago deja el saldo en 0 (`payAsk`), así que no cambia.
- **Preguntas para Revisión:** (a) ¿basta con esa rama o hay deudas en ₡0 que no pasan por ella (pagada solo con «Me cayó plata extra», quitada, saldo con céntimos)? (b) ¿`MARCA_MUEVE_PLAN` también aplica (monthEnd, f5Base, «Terminás»)? (c) ¿qué pasa con «Deshacer» del pago que la terminó? (d) ¿el mes siguiente vuelve `D` sin la deuda?
- **Pruebas:** X29 pasa a «Pagadas este mes ✓ −₡99,967» con lo que te queda +₡33; con otra deuda todavía por pagar, dos filas con `D'`; con «Deshacer», vuelve lo de antes; el mes siguiente, nada que restar.
- **Revisión 3 (28 oct, 15:27Z, xhigh, `/mnt/project-files/revision/v770-revision-6t7-2026-10-28.md`): nada bloquea; (a) basta la rama; (b) `MARCA_MUEVE_PLAN` no aplica: «Terminás», `monthEnd` y «Lo de más va a» no cambian (la fila ya estaba pagada); (c) «Deshacer» vuelve exacto; (d) el mes siguiente vuelve `D` sin la deuda.** Cómo se construye (sus puntos 2 a 4):
  1. **En la fila, como la marca:** la fila pagada de la rama `pend = 0` lleva `all:true` y `rest = round(parte − pagado)` **solo si ese resto es ₡1 o más**. Con la parte completa o de más, la fila queda como hoy (pesa su parte en la quincena). Así la quincena del PRO resta lo pagado en la mitad de esa deuda (ejemplo de Revisión: Visa el 10 con ₡1,000 de ₡1,033 y el Préstamo el 20 con ₡40,000: primera mitad ₡59,967, segunda ₡40,000).
  2. **`monthParts` calcula `rest`** también cuando hay una deuda en ₡0 con pagos regulares de este mes (no solo con un pago `all:1`).
  3. **La rama no va detrás de `opt.sinMarca`:** un solo camino, que no depende del interruptor.
  4. **«Sí, era todo» y después un pago hasta ₡0:** la rama `pend = 0` va antes que la de la marca; con 6t.7 la fila sigue con su resto (Revisión: «Por pagar −₡29,100», lo mismo que «Pagos de este mes»).
  5. **Quitar la deuda que terminó, el mismo mes: se acepta en la beta** (recomendación de Revisión; igual que con la marca, prueba t12 e): sus pagos siguen como pagados con su nombre, ya no tiene parte, y el resto (unos ₡33) pasa a las otras deudas. Se fija con una prueba.
  6. **Céntimos · DECIDIDO «Sí, menos de ₡1»** (Wilmer, tarjeta del hilo, 28 oct 17:18:31Z, a «¿Damos por terminada una deuda cuando le queda menos de ₡1?»). Antes: hoy una deuda cuenta como terminada con saldo ≤ ₡0,005; `liveName` (8e.7) ya la da por pagada con menos de ₡1. Con ₡0,40 de saldo, la app pregunta «¿Pagaste todo?» y pide ₡1,000 que nadie cobra. Revisión recomienda «menos de ₡1» en la rama de `monthPayments` y en la condición de `payAsk` («el pago deja la deuda en 0»). Se construye con una sola constante, `DEUDA_EN_CERO = 1`: una deuda con saldo menor que ₡1 y pagos de este mes está terminada.
- **Pruebas que se agregan:** la quincena de arriba; quitar la deuda terminada (el resto pasa a las otras); «Sí, era todo» y después ₡0; céntimos (₡30,000.40 pagando ₡30,000) según lo que diga Wilmer.
- **Pruebas viejas que se ponen al día (v7.70.3, 28 oct):** esperaban la cuenta de antes con una deuda que terminó con menos que su parte. `rtest` r20: la Tarjeta (36 %, saldo de inicio ₡50,000, parte ₡51,500) pagó ₡50,000; ahora «Por pagar» ₡468,500 y lo que te queda ₡42,792 (antes ₡470,000 y ₡41,292). `v7702` t02 g: la Tarjeta (parte ₡15,450) pagó ₡15,000; «Por pagar» ₡84,550 (antes ₡85,000). Las cachés: `v760b` t3-01, `v760test` s-01 y `v764` q24 esperan `homecoming-v7.70.3`. Cada una falla con la v7.70.2.
- **Aparte, para después (no es 6t.7):** el último mes del plan, cuando las partes suman menos que el pago al mes, «Tus deudas» no llega al ✓ (R6 a). Revisión sugiere «la parte de deudas es la suma de "Pagos de este mes"». Se lleva a Wilmer en otra tanda.

### 6t.8 · Cerrar «¿Pagaste todo?» sin elegir guarda «No, me falta pagar» (v7.70.4) · DECIDIDO A
Wilmer, project chat, 28 oct 20:19:01Z: «ok toma la recomendada entonces», a la pregunta de la coordinadora de las 20:18:46Z: «Si alguien abre «¿Pagaste todo?» y la cierra tocando afuera, sin elegir nada, ¿qué hace la app? A (recomendada): guarda el pago como «No, me falta pagar». Lo que anotó no se pierde. B: no guarda nada, como hoy». Lo halló el revisor de la subida de la v7.70.2 (punto 7).

1. **Hoy (v7.70.2 y v7.70.3):** si la persona cierra la hoja de la pregunta (6t.4) sin tocar «Sí, era todo» ni «No, me falta pagar», el pago que escribió en «Ya pagué» no se guarda, no sale ningún aviso y lo que escribió se pierde. Si «Ya pagué» se abrió desde Hoy, no queda ninguna hoja; si se abrió desde «Pagos de este mes», se vuelve a esa hoja (corregido el 28 oct con lo que midió la prueba independiente: antes decía «vuelve a la hoja de «Ya pagué» con lo que había escrito», y no es así).
2. **Con A:** cerrar la pregunta de cualquier forma que use la persona (tocar afuera, arrastrar la hoja hacia abajo, el gesto o el botón de atrás, la tecla Esc) es lo mismo que tocar «No, me falta pagar»: el pago se guarda como lo escribió, sin la marca `all`, queda pendiente lo que falta, y pasa todo lo de «Después de «Sí» o «No»» (6t.4): las hojas se cierran igual, la pantalla se pone al día, sale el mismo aviso de las horas, y «Deshacer el último pago» de Progreso lo quita igual (el aviso no trae botón de Deshacer).
3. **Una sola vez:** el pago se guarda una vez aunque la persona haga dos cosas seguidas (por ejemplo tocar afuera y después atrás, o tocar «No» mientras la hoja baja).
4. **Sin cambio:** tocar «Sí» o «No» hace lo mismo que en la v7.70.3. Si la deuda ya no está (la quitaron en otro teléfono mientras la pregunta estaba abierta), no se guarda nada, como hoy con «Sí» o «No».
5. **Lo que no cubre:** si la app se cierra o la página se recarga con la pregunta abierta, el pago no se guarda (la pregunta no se guarda en el teléfono). Es igual que hoy al recargar con «Ya pagué» abierto.
6. **Sin texto nuevo.** No cambia la matemática: es la misma rama que «No» (6t.4). No va a Revisión.
7. **Pruebas:** una prueba independiente (escrita desde este texto por quien no construye) que falla con la v7.70.3: tocar afuera, arrastrar, atrás y Esc guardan un pago (el mismo que con «No»: monto, sin `all`, aviso, Deshacer lo quita); dos cierres seguidos guardan uno; «Sí» y «No» como antes; deuda quitada no guarda.

## 6u, v7.80 (29 oct) · El presupuesto del PRO por cajitas

Reemplaza la forma del PRO de la v7.70 (6q) en Tu plata. Lo de 6q que no se nombra aquí sigue igual. Base: el borrador `docs/investigacion/2026-10-28/pro-presupuesto/spec-borrador.md` (rama App @ 2c379188). La cuenta la revisó Revisión dos veces, en xhigh: `/mnt/project-files/revision/v780-revision-presupuesto-pro-2026-10-28.md` y `…-r4-2026-10-28.md`.

### 6u.1 · Decidido (con la hora)
- **28 oct, hilo de App:** 05:56:20Z, tarjeta: «La beta espera» (memoria del project `pro-rediseno-beta-espera`; no está en PARA-APP).
- **28 oct, con Diseño** (`/mnt/project-files/diseno/pro-presupuesto/PARA-APP.md`):
  - 06:15:18Z: **B · cajitas por grupo**.
  - 06:16:05Z: el color va en «Las dos», deudas y grupos. La barra grande de arriba queda azul.
  - 06:25:43Z: «arranca limpio».
  - 06:42:29Z: la paleta C.
  - 06:51:27Z: los 5 grupos.
  - 06:55:08Z: «Otros» es una fila sin monto.
- **29 oct 00:27:32Z según el servidor, hilo de App** (cmsg_0133ZathTTJuAGqCPyYETvPG4oQRTaK1nFyBnCtCFm5dac): «Estoy de acuerdo con todas las opciones que son las recomendadas» = **1A 2B 3Sí 4B**. Es su sí escrito a las dos reglas de la cuenta (3 y 4).
- **Dónde va la tarjeta: B · abajo de «Lo que te queda»** (Wilmer, tarjeta del hilo de App, 29 oct 00:44:02Z; la opción decía «La parte de arriba de Tu plata queda como hoy y el presupuesto aparece debajo de «Por día»»). Antes había dicho: «no recuerdo haber aprobado que esa tarjeta estuviera arriba encima de la que tiene la imagen». Consulta: `/mnt/project-files/app/consulta-29oct/consulta.md`. En el código queda la constante `BG_ARRIBA = false`, para probar los dos lugares.
- **Textos y detalles (Wilmer, 29 oct 03:38:12Z, en el chat del project, sobre la página https://claude.ai/artifact/CCccaKrwNvsynsAjckeKsn):** «Estoy de acuerdo a las recomendaciones» = **1A 2B 3B 4Sí**. 1A: el título queda «Lo básico hasta tu día de pago» (`bg_title`). 2B: la barrita de «te pasaste» va rayada (D5). 3B: la fila de «Tu mes» se nombra según lo que trae (B7). 4Sí: los textos de 6u.5 y los que cambian en 6u.3 quedan aprobados.
- **Lo que dejó el revisor final (Wilmer, 29 oct 08:14:42Z, en el chat del project, sobre las 4 preguntas del hilo de App):** «**1A 2B 3A 4A**». 1A: «Ver los {n} gastos ›» sale solo con más de 2 gastos (6u.4 2); `bg_all_one` sale del diccionario. 2B: `bg_log` en inglés queda «Log in {group}». 3A: el nombre de cada grupo en «Cuánto va a cada grupo» se ve como los otros campos, con borde y fondo (80-Q9). 4A: el total de «Tu mes» con `free − G < 0` dice «No alcanza por {G − free}» también cuando `free ≥ 0` (80-Q1). Estos tres cambios salen como **v7.80.1**, con el caché `homecoming-v7.80.1` (regla 3), porque la v7.80 ya está en beta-prueba.

### 6u.2 · Lo que vale siempre
- **D1 · Los grupos:** Casa, Comida, Pasajes o gasolina, Familia y salud, Gustitos. Cada uno tiene un monto al mes, un color y un nombre que se puede cambiar.
- **D2 · «Otros»** no tiene monto ni cajita. Lo anotado ahí sale en una fila debajo de las cajitas, solo si hay algo.
- **D3 · Arranca limpio:** cada período empieza con el monto de cada grupo. Lo que sobró o faltó no pasa al siguiente.
- **D4 · Colores (paleta C), día / noche:**
  - Casa, dorado: #A77612 / #B17F21.
  - Comida, verde: #297A4F / #37875A.
  - Pasajes, celeste: #3D93BF / #2794C6.
  - Familia y salud, rosado: #C0688E / #D06C98.
  - Gustitos, violeta: #8867DA / #7B5FC3.
  - Son tokens nuevos en `:root`: `--g-dorado` … `--g-violeta`.
  - El azul (`--cta`) se usa solo en la barra grande y no se ofrece para los grupos.
- **D5 · Te pasaste:** la cajita dice «−{x}» y «te pasaste» en negrita. La barrita queda llena en el color del grupo, sin rojo. **Desde 2B (29 oct):** cuando el grupo se pasó (`r_i < 0`), la barrita llena va rayada en el color del grupo (rayas a 135°, 6 px de color y 4 px de fondo) con un borde fino de 1,5 px en el mismo color. Una barrita llena sin pasarse (`r_i = 0`) queda lisa. Con `a_i = 0` y gastos también va rayada.
- **B0 · Cuándo hay grupos.** Valen si están guardados, `Σ a > 0` y `Σ a = ess`.
  - Si no, la tarjeta trae solo su título y la puerta «Repartí lo básico en grupos ›» (80-Q6): sin número, sin barra y sin cajitas. Abre «Cuánto va a cada grupo» con los montos guardados ya escritos, y arriba la frase «Hoy tenés {ess} de lo básico.».
  - La cuenta sigue con `ess` y no hay cajitas.
  - Así nunca hay dos números de lo básico, venga el cambio de donde venga. Se cubren estos casos: subir a la v7.80 con el PRO prendido, Ajustes o la hoja «Lo básico» con el PRO apagado, cerrar la hoja sin guardar, un archivo, o el respaldo entre teléfonos (`essentials` viaja en `SH_KEYS` y `S.pro` no).
- **B1 · Un grupo** es `S.pro.grp = [{id, n, a, c}]`:
  - `id` ∈ `casa`, `comida`, `pasajes`, `familia`, `gustos`.
  - `n` es el nombre: de 1 a 30 caracteres, siempre con `esc()`. Vacío = el nombre de fábrica en el idioma de la app.
  - `a` es un entero, 0 ≤ a < 10¹².
  - `c` ∈ `dorado`, `verde`, `celeste`, `rosado`, `violeta`. Dos grupos pueden tener el mismo color.
  - Un `S.pro.grp` de un archivo se descarta entero si le falta algo de esto: los 5 `id` una vez cada uno, `a` y `c` que valen, y `Σ a > 0`. `__proto__` y los nombres con HTML no entran (regla 6, `okFile`).
- **B1b · Sin salario o sin lo básico** (R13): con `inc = 0` o `ess = 0` no hay tarjeta. Queda solo la fila «Presupuesto PRO · Activo ›».
- **B1c · Cargar un ejemplo** deja los nombres y los colores, y pone los montos en 0 (B0).
- **B1d · Sin cajitas no se resta nada:** en B0 y en B1b, `G = 0`.
- **B3 · Un gasto** es el de R1, con `k` ∈ los 5 `id` u `otros`.
  - Los gastos de la v7.70 se pasan al abrir la app y al leer un archivo viejo: `com` → `comida`, `pas` → `pasajes`, `rec` → `casa`, `gus` → `gustos`, `''` → `otros`.
  - Cualquier otro `k` se descarta. `g` deja de usarse.
  - Lo que cambia para quien ya tiene el PRO prendido (Wilmer en beta-prueba): el día que sube a la v7.80, B0 le pide repartir lo básico, y después lo que anotó en Gustitos y en Sin grupo cuenta en sus grupos nuevos (Gustitos y «Otros»). Su tarjeta del período cambia ese día.
- **B4 · El período (2B, como R4):** un gasto cuenta si `L ≤ d ≤ hoy`. «Arranca limpio» pasa en `L`.
- **B5 · Lo gastado:**
  - Por grupo, `s_i = Σ a` del período.
  - `O` es lo de «Otros».
  - `Sg = Σ s_i`.
- **B6 · La tarjeta (4B):**
  - `M = Σ a_i` (= `ess`, por 3 Sí).
  - Número grande: `X = M − Sg`. Invariante: `X = Σ r_i`. Con `X < 0`, dice «−{−X}» y debajo «te pasaste de {M}».
  - Barra grande, azul: `Sg ÷ M`, de 0 a 100 %.
  - Cada cajita: `r_i = a_i − s_i`, «de {a_i}» y una barrita con `s_i ÷ a_i`.
    - Con `r_i < 0`: «−{−r_i}» y «te pasaste», en lugar de «de {a_i}» (como la maqueta de Diseño `opcion-B-colores.jpg`; 80-Q8).
    - Con `a_i = 0`: «sin monto». Si tiene gastos, «−{s_i}» y la barrita llena.
  - Fila «Otros, hasta tu día de pago · {O}» debajo de las cajitas, solo con `O > 0` (`bg_other_row` es el rótulo; el monto va a la derecha, como en toda fila). La fila se toca y abre la lista de «Otros» (6u.4, pantalla 2b).
- **B7 · Lo que gastás de más baja «Lo que te queda» (4B).**
  - `G = máx(0, Sg − M) + O`.
  - «Lo que te queda» es `free − G`, en Tu plata y en Hoy.
  - «Por día» es `dayAmount()` con `free − G` en lugar de `free`, entre los días del período (6o.1 C1 y C2). No sale con 0 o menos (C5). La fila «Lo que te queda» de su hoja también es `free − G`.
  - «Tu mes» suma una fila `−{G}` cuando `G > 0`, justo encima del total. Su nombre (3B, 29 oct) sale de lo que trae: con `O > 0` y `máx(0, Sg − M) = 0`, «Otros» (`bg_other`); con `O = 0` y `máx(0, Sg − M) > 0`, «Lo que te pasaste» (`bg_over_row`); con los dos mayores que 0, «Otros y lo que te pasaste» (`bg_more_row`). Así la cuenta cuadra a la vista. (Tu plata no tiene recibo de «Lo que te queda» desde la v7.57; la hoja de «Por día» ya está nombrada arriba.)
  - Con `free − G < 0`, la tarjeta dice «No alcanza por {G − free}» (`moneyCard`) y «Por día» no sale.
  - Lo que sigue mirando el plan (`free < 0`): el consejo `r_short_b`, «Qué podés mover ›» y el rótulo del total de «Tu mes».
  - Armá tu plan y el plan de pagos no cambian.
  - Caso: una tele de ₡300,000 en «Otros» sobre la maqueta. La tarjeta dice «₡279,100 · te quedan de ₡800,000» y «Lo que te queda» baja ₡300,000 (₡250,000 → «No alcanza por ₡50,000»).
- **B8 · Guardar los montos (3 Sí)** escribe `S.essentials = M = Σ a`. Cambia lo mismo que hoy cuando se cambia lo básico en Ajustes:
  - «Lo que te queda», Hoy, «Por día» y «Siguiente paso».
  - La meta del ahorro y sus stickers de 1, 2 y 3 meses (`fundStep`).
  - `aguiParts` y Armá tu plan.
  - En otra moneda, lo básico queda entero ($850.50 → $851). «Guardar» no guarda si la suma da 0.
- **B9 · La quincena de hoy (N7):** `Gh = máx(0, Sgh − eh) + Oh`, con todo lo anotado desde el 1 o el 16. Las cajitas de la quincena salen de `q1` y `q2` del plan, así que no restan dos veces.

### 6u.3 · Lo que sale y lo que cambia de 6q (1A y 4B)
- **Salen:**
  - la cajita «Por semana» (N2 y N3); vuelve «Por día» (6o.1);
  - las barras de «Tu mes» y sus líneas (N5, R9);
  - las cajitas «Esta semana» (N4, R8) y «Sin grupo»;
  - el grupo Recibos.
- **Cambian:**
  - R3 y R5: los reemplazan B5 a B7. R7 («Por semana») sale con N2 y N3.
  - 6t con el PRO: lo que 6t.1, 6t.2, 6t.5 y 6t.7 dicen de la barra del PRO en «Tu mes» (y de las barras de la quincena) ya no se dibuja, porque con 1A las barras salen. Las filas y sus montos de 6t no cambian.
  - 70-Q1 (6q.10): la frase del ✓ (`mn_o_hint`) va justo debajo del total de «Tu mes», antes de «Qué podés mover ›». La línea «Gastaste {G}» sale.
  - La hoja de un gasto y «Anotar a mano»: los grupos van en 2 × 3, los 5 y «Otros» al final. Tocar el grupo marcado lo deja en «Otros» (antes, Sin grupo).
  - R6 y R17: «Lo que te queda» y Hoy ya no son siempre `free`. Lo cambia 4B.
- **Se quedan:**
  - «Pegar lo del banco», debajo de la tarjeta.
  - «Anotar a mano», con los 5 grupos y «Otros» en 2 × 3.
  - La hoja de un gasto.
  - La quincena, con B9.
  - La fila «Presupuesto PRO · Activo ›».
- **Textos que salen** (se borran en ES y EN): `pp_s2a_n`, `pf_g_rec`, «Sin grupo», y los de «Por semana» y «Esta semana».
- **Textos que cambian** (regla 7; Wilmer los aprueba con las fotos, como los de 6u.5):

| Clave | Hoy | Nuevo ES | Nuevo EN |
|---|---|---|---|
| `pp_off_1` | Anotá lo que gastás y mirá cuánto te queda por semana. | Anotá lo que gastás y mirá cuánto te queda en cada grupo. | Log what you spend and see what's left in each group. |
| `pp_ct_mn1_b` | Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por semana con lo que anotaste. Tu ahorro de emergencia está abajo. | Es lo que te queda del mes para lo que no está en lo básico, menos lo que anotaste en «Otros» y lo que te pasaste. Tu ahorro de emergencia está abajo. | It is what is left of the month for what is not in your essentials, minus what you logged in Other and what you went over. Your emergency savings are further down. |
| `pf_a_hint` | Ya cuenta, sin grupo. | Si no elegís grupo, va a «Otros». | If you don't pick a group, it goes to Other. |

### 6u.4 · Las pantallas (con cajitas)
1. **Tarjeta de lo básico en Tu plata.** Con `BG_ARRIBA = false`, va debajo de «Lo que te queda» y de sus dos cajitas, y arriba de «Tu mes». Con `true`, va arriba de todo. Lo que trae:
   - el título «Lo básico hasta tu día de pago»;
   - `X`, «te quedan de {M}» y la barra azul;
   - la frase «Lo que te queda en cada grupo. Tocá uno para anotar ahí.»;
   - 5 cajitas de papel en 2 × 3 (punto de color, nombre, «›», `r_i`, «de {a_i}» y una barrita de 8 px), y una sexta cajita «Lo básico al mes · {M} · Cambiar montos y colores»;
   - debajo, la fila de «Otros».
   - A 320 se mide si caben 2 columnas.
2. **Hoja de un grupo:** punto y nombre, «Te quedan {r} de {a}», barrita, «¿Cuánto gastaste?», «Anotar en {grupo}», «Lo último» (los 2 más recientes del período) y, solo con más de 2 gastos, «Ver los {n} gastos ›» (1A, 29 oct 08:14:42Z: con 1 o 2 ya están todos en «Lo último»). Anotar lleva 2 toques y el monto.
2b. **Lista de gastos** («Ver los {n} gastos ›» de un grupo, o la fila de «Otros»): título con el nombre del grupo (o «Otros») y el total del período; debajo, los gastos del período de ese grupo, del más nuevo al más viejo (como 70-Q12). Cada fila: el comercio o el grupo, y debajo la fecha en palabras; el monto a la derecha y «›». Tocar una fila abre la hoja del gasto, donde se cambia el grupo o se quita (R11). Sin «Pegar lo del banco». Con 2 gastos o menos no se llega a esta hoja desde un grupo (la hoja del grupo no muestra «Ver los {n} gastos»); con 0 gastos de «Otros», su fila no sale.
3. **«Cuánto va a cada grupo»:**
   - el título y «Al mes. Tocá el color para cambiarlo.»;
   - por grupo: el nombre (se toca para cambiarlo), un botón de color de 48 px y el campo;
   - abajo, «Lo básico al mes {M}», que se suma mientras escribís;
   - «Guardar».
4. **«Color de {grupo}»:** 5 círculos con su nombre debajo, el elegido con un borde de 3 px en `--text`, una cajita de muestra y «Listo».
5. **Al activar el PRO** se abre «Cuánto va a cada grupo» (B0).
6. **Las puertas:** tocar «Lo básico» en Hoy, o la fila «Anotá lo que gastás» de su hoja, lleva a la tarjeta. Con el PRO apagado, todo queda como hoy.
7. **El recorrido del PRO** sale al guardar los montos la primera vez, en 4 pasos: la tarjeta, una cajita, «Cambiar montos» y «Pegar lo del banco» (cambiado por 6az.4, v7.100; eran 3). Los textos son los aprobados el 29 oct (3A).

### 6u.5 · Los textos nuevos (regla 7; Wilmer los aprueba con las fotos de lo construido)
| Clave | Español | Inglés |
|---|---|---|
| `bg_title` | Lo básico hasta tu día de pago | Basics until payday |
| `bg_of` | te quedan de {amount} | left out of {amount} |
| `bg_over_of` | te pasaste de {amount} | over your {amount} |
| `bg_hint` | Lo que te queda en cada grupo. Tocá uno para anotar ahí. | What you have left in each group. Tap one to log there. |
| `bg_over` | te pasaste | over |
| `bg_edit` | Cambiar montos y colores | Change amounts and colors |
| `bg_log` | Anotar en {group} | Log in {group} |
| `bg_left_of` | Te quedan {left} de {amount} | {left} left out of {amount} |
| `bg_last` | Lo último | Latest |
| `bg_all` | Ver los {n} gastos | See all {n} expenses |
| `bg_split_t` | Cuánto va a cada grupo | How much goes to each group |
| `bg_split_b` | Al mes. Tocá el color para cambiarlo. | Per month. Tap the color to change it. |
| `bg_color_t` | Color de {group} | {group} color |
| `bg_color_b` | Se ve en su cajita y en su barrita. | It shows on its box and its bar. |
| `bg_none` | sin monto | no amount |
| `bg_other` | Otros | Other |
| `bg_other_row` | Otros, hasta tu día de pago | Other until payday |
| `bg_now` | Hoy tenés {amount} de lo básico. | Right now your basics are {amount}. |
| `bg_start` | Repartí lo básico en grupos | Split your basics into groups |
| `bg_more_row` | Otros y lo que te pasaste | Other and what you went over |
| `bg_over_row` (3B, 29 oct) | Lo que te pasaste | What you went over |
| `bg_de` | de {amount} | of {amount} |
| ~~`bg_all_one`~~ (sale el 29 oct, 1A de 08:14:42Z) | ~~Ver el gasto~~ | ~~See the expense~~ |
| `g_casa`, `g_familia` | Casa · Familia y salud | Home · Family and health |
| `c_dorado` … `c_violeta` | Dorado · Verde · Celeste · Rosado · Violeta | Gold · Green · Sky blue · Pink · Violet |

Ya existen y se usan igual: «Listo», «Guardar», `f_ess`, `pf_g_com`, `pf_g_pas` y `pf_g_gus`.

La consulta del 29 oct propone otro título para que no choque con «Lo que te queda», por ejemplo «En qué se te va lo básico». Se le muestra a Wilmer con las fotos. Hasta su sí, queda `bg_title`. **Decidido 29 oct 03:38:12Z: 1A, queda `bg_title`.**

### 6u.5b · Decisiones de quien construye [80-Q] (sin pregunta; Wilmer las puede cambiar)
- **80-Q1.** El total de «Tu mes»: el rótulo mira el plan (`free`, B7) y el monto es `free − G`. Con `free − G ≥ 0` dice «Lo que te queda {free − G}». Con `free − G < 0` dice «No alcanza por {G − free}», también cuando `free ≥ 0` (4A, Wilmer 29 oct 08:14:42Z: antes decía «Lo que te queda −₡50,000», y arriba la tarjeta decía «No alcanza por ₡50,000», dos frases para el mismo número). La fila de lo que resta (B7) queda justo arriba y explica el número.
- **80-Q2.** La hoja de un grupo con `r < 0` no usa «Te quedan −₡8,900 de…»: dice «−₡8,900 te pasaste de ₡50,000» (`bg_over_of`), como la tarjeta.
- **80-Q3.** Un nombre de grupo con `<` o `>` (de un archivo o escrito) queda vacío, o sea el de fábrica. No descarta los grupos enteros. Al escribir, esos dos signos no entran.
- **80-Q4.** Lo guardado en el teléfono con todos los montos en 0 (por ejemplo, después de cargar un ejemplo, B1c) conserva nombres y colores. De un archivo, `Σ a = 0` se descarta (B1).
- **80-Q5.** Con el PRO prendido y lo básico anotado, toda puerta «Lo básico» (`ess`) lleva a la tarjeta, también la fila de «Tu mes». Lo básico se cambia en «Cambiar montos y colores» o en Ajustes (eso deja la tarjeta en B0).
- **80-Q6.** Sin grupos (B0), la tarjeta trae su título y la puerta «Repartí lo básico en grupos ›», y debajo va «Pegar lo del banco». Lo pegado se guarda y no resta nada hasta que haya grupos (B1d).
- **80-Q7.** El recorrido del PRO (6u.4, pantalla 7) no se construye en esta versión: sus textos van en una tanda aparte.
- **80-Q8 (29 oct).** La cajita de un grupo que se pasó dice «−{x}» y «te pasaste», sin «de {a_i}», como la maqueta de Diseño. La hoja del grupo sí dice «te pasaste de {a_i}» (80-Q2).
- **80-Q9 (29 oct).** En «Cuánto va a cada grupo», el nombre de cada grupo es un campo de texto que siempre se ve, con el borde y el fondo de los otros campos para que se note que se toca (3A, Wilmer 29 oct 08:14:42Z). Si la persona escribió un nombre, el campo lo trae como valor. Si no, el campo queda vacío y el de fábrica se ve como texto de ayuda (`placeholder`); guardar así deja el de fábrica. Tocarlo deja escribir. Los montos son campos de monto (`data-amt`) y la hoja abre con el foco en el primero. Lo que la prueba lee: los campos sin `data-amt` son los nombres.
- **80-Q10 (29 oct).** En «Color de {grupo}», cada color es un botón con el círculo de 48 px y el nombre debajo, adentro del mismo botón, para que el toque sea más grande. El elegido lleva el borde de 3 px en `--text` en el círculo, por dentro de los 48 px (los otros llevan el mismo borde transparente, para que ninguno cambie de tamaño). En «Cuánto va a cada grupo», el botón de color es un círculo de 48 px.
- **80-Q11 (29 oct).** «Quitar» en la hoja de un gasto, después de confirmar, vuelve a la hoja de donde se abrió (la lista del grupo o la de «Otros»), ya sin ese gasto, como toda hoja abierta desde otra (6e8). Si se abrió sola, se cierra.
- **80-Q12 (29 oct, v7.80.1).** Con 4A, el total de «Tu mes» puede decir «No alcanza por» con `free ≥ 0` (lo gastado pasó lo que quedaba). En ese caso no salen «Qué podés mover ›» ni el consejo corto de 6n.7 a: siguen mirando `free < 0`, porque mueven el plan y no lo gastado. 6n.7 a vale solo cuando el plan no alcanza. El nombre del grupo (3A) queda en negrita de 16 px y el monto en la letra de lectura, para que se distingan.

### 6u.6 · Cómo se prueba (la prueba la escribe otro, desde este texto y sin ver el código)
- **Un modelo en Python** escrito desde 6u.2. Recorre día por día de un pago al siguiente, con pago el 15, el 24 y el 30. Compara `X`, `r_i`, `G`, las barras, «Lo que te queda» y «Por día» en 500 estados al azar y en estos casos fijos:
  - la maqueta: ₡800,000, ₡279,100 y Gustitos −₡8,900;
  - arranca limpio;
  - «Otros» de ₡300,000;
  - el alquiler entero en cada mitad;
  - `X < 0` y `a_i = 0`.
- **Invariantes:**
  - `X = Σ r_i`;
  - `ess = M` cuando hay grupos;
  - «Lo que te queda» baja exactamente lo que sube `G`;
  - al empezar el período, todo vuelve al monto;
  - el día de pago no trae nada del período anterior.
- **Dos números de lo básico:** Ajustes con el PRO apagado, cerrar sin guardar, un archivo con `Σ a = 0` y otro con `Σ a ≠ essentials`. En todos, la tarjeta queda en B0.
- **Datos que llegan:**
  - el paso de los gastos de la v7.70 (B3);
  - archivos con grupos rotos o con `__proto__`;
  - colores que no existen;
  - nombres con HTML (`esc()`);
  - cargar un ejemplo.
- **Pantalla:** a 440, 390, 360 y 320, de día y de noche, con las dos letras. Ninguna cajita cortada y las parejas del mismo alto. Con `BG_ARRIBA` en los dos valores.
- La prueba tiene que fallar con la v7.70.4.
- **Contrato para la prueba** (lo que el código expone; la prueba no lee el código):
  - `bgState()` devuelve `{ok, M, X, Sg, O, G, grp}`. `ok` es falso en B0 y B1b. `grp` trae los 5 en el orden de D1, cada uno `{id, n, a, c, s, r}`. Con `ok` falso, `G = 0`.
  - `S.pro.grp` es el arreglo de B1. Los gastos siguen en `S.pro.g`, con `k` de B3.
  - `bgSave(montos)` hace lo mismo que «Guardar» de «Cuánto va a cada grupo», con `montos` = `{casa, comida, pasajes, familia, gustos}`.
  - En pantalla: la tarjeta es `#bgCard`; cada cajita, `#bgCard [data-g="<id>"]`; la fila de «Otros», `#bgOther`; el número grande de la tarjeta, `#bgCard .big`; el de «Lo que te queda», `#moneyCard .big`; la fila de `G` en «Tu mes», `#bgMore`.
  - `BG_ARRIBA` es una constante global que la prueba puede cambiar antes de `render()`.
  - (29 oct) Las barritas: cada cajita lleva `.bg-b` y su relleno es `.bg-b > i` (el ancho del relleno ÷ el de `.bg-b` es `s_i ÷ a_i`). La barra grande es `#bgCard .bg-big`, con el mismo relleno.
  - (29 oct) En «Color de {grupo}», los botones son `[data-action="bg-c"]` y el círculo de cada uno es `.bg-ci`. En «Cuánto va a cada grupo», los botones de color son `.bg-cbtn`.

### 6u.7 · Abierto y aparte
- Los textos del recorrido del PRO (los de 6u.5 quedaron aprobados el 29 oct, 4Sí).
- La quincena cuando un gasto grande cae entero en una mitad: hoy da un «no alcanza» falso (Revisión 3, caso `alquiler_el_30`). Va en una pregunta después, porque cambia N7.
- El color de cada deuda en sus barritas: lleva su propio borrador.
- No comprobado en iPhone. La hoja de colores no marca los que ya usa otro grupo. El dorado de noche y el rojo de «faltante» se parecen para daltónicos.

### 6u.8 · v7.80.2 · «Pegar lo del banco» abre la hoja directo (Wilmer, 29 oct, 15:49:39Z)
Decidido en el hilo de App, después de su video de las 15:35Z: «voy a quitar la burbujita del inicio que mejor aparece cuando se abre … el bottom sheet». La causa del video era que no tenía nada copiado. Con algo copiado, mantener apretado el cuadro sí mostró «Pegar» (15:49Z).
- **a. Reemplaza 70-Q9 en colones.** Tocar «Pegar lo del banco» abre siempre la hoja de la pantalla 7 (P5 A). La app ya no llama `navigator.clipboard.readText`, así que iOS no debería mostrar su burbuja «Pegar» al lado del botón (se deduce de quitar la lectura; ver e). Con otra moneda queda como hoy: «Anotar a mano» con su aviso (R2b).
- **b. Cuadro vacío.** Si el cuadro está vacío o solo tiene espacios, «Anotar» no anota y no abre otra hoja. El cuadro tiembla de verdad, con la misma animación de los otros campos vacíos (`hcShake`; hasta la v7.80.1 la regla era solo para `input`, y un `textarea` con `shake` no se movía; lo encontró el revisor), y recibe el foco. Con «reducir movimiento» no se mueve, como los demás. No hay texto nuevo. Con texto sin monto queda como hoy: «Anotar a mano» con `pf_noread`.
- **c. Lo demás no cambia.** Lo pegado pasa por R2. Después de anotar se abre la hoja del gasto (70-Q10).
- **c2. 80-Q13, decisión de quien construye (sin pregunta; Wilmer la puede cambiar).** La hoja del gasto reemplaza a la de pegar: al cerrarla (con «Listo», «Quitar», afuera o atrás) no se vuelve al cuadro. Antes era el camino raro, porque la app leía lo copiado sin el cuadro. Ahora es el de siempre. Con texto sin monto, «Anotar a mano» se abre encima, y al cerrarla se vuelve al cuadro para probar otra vez.
- **d. Cómo se prueba** (la prueba la escribe otro, desde este texto):
  - tocar el botón no llama `readText` y deja a la vista el cuadro `#pfTxt`;
  - con el cuadro vacío o con «   », «Anotar» deja la hoja abierta, no crea un gasto y el cuadro tiembla (sin «reducir movimiento», la animación de `#pfTxt` es `hcShake`);
  - un texto con monto crea el gasto y abre su hoja; al cerrar esa hoja no queda ninguna hoja abierta (c2);
  - un texto sin monto abre «Anotar a mano» con `pf_noread`;
  - con otra moneda, «Anotar a mano» con su aviso.
  
  Caché `homecoming-v7.80.2`.
- **e. No comprobado en iPhone:** que la burbuja de iOS ya no salga al tocar el botón; que el cuadro tiemble en Safari; que tome el foco con el teclado; y que el menú «Pegar» salga en el cuadro de la hoja (Wilmer lo vio salir con algo copiado, 15:49Z). Todo lo demás se midió solo en Chromium.

## 6v, v7.81 (29 oct) · Pantallas completas: la base y las 20 (camino B)

### 6v.1 · Decidido (con la hora)
- **Camino B** (Wilmer, 29 oct, 17:50:34Z: «todas deberían ser tal como recomendaste, excepto la 1, que sí la tiene que ser la B»), es decir, 1B 2A 3A 4A. La lista «pequeña o grande» con 20 pantallas y 35 hojas (18:21:59Z: «Sí, estoy de acuerdo con la propuesta… hagámoslo y luego decidimos»). Wilmer puede mover una después.
- Paquete de Diseño: `docs/investigacion/2026-10-29/navegacion/PARA-APP.md` (rama `claude/investigacion-finerd`, f525153d). Páginas: https://claude.ai/artifact/AZDMhUpT1ApyaVVi49dktH y https://claude.ai/artifact/8oi9Ci5jzYPRL8BXawJxXT.
- Orden que App le dijo a Wilmer (~18:30Z): 1) v7.80.2; 2) esta base y las 20 pantallas (v7.81); 3) las hojas con campos que no se cierran al arrastrar si hay algo escrito, el total encima del teclado (6u.8 no lo trae; Wilmer eligió A a las 15:48:00Z) y el nombre del grupo como texto; 4) «Lo que trae el PRO» y su tour; 5) Progreso; 6) las 16 hojas en cajitas.

### 6v.2 · Cómo se ve una pantalla completa
- **a. Ocupa todo el teléfono:** de arriba a abajo, sin la barra de pestañas, sin esquinas redondeadas y sin fondo oscuro detrás. Respeta el área segura de arriba y de abajo.
- **b. Arriba, fijo:** una franja con «‹ Atrás» a la izquierda (la clave `ob_back`, el mismo botón `onb-back` que ya usa la pantalla de Ajustes) y el título de la hoja (su primer `h3`) en el centro. La franja no se mueve al bajar. El `h3` de adentro no se repite: el título está solo arriba.
- **c. Entra deslizándose desde la derecha y sale hacia la derecha.** Con «reducir movimiento», sin animación.
- **d. Se cierra** con «‹ Atrás», con el atrás del navegador o del teléfono (el gesto de borde del iPhone, que ya usa el historial, spec 6e7 A) y con la tecla Esc. **No se cierra al arrastrar hacia abajo** ni tocando afuera, porque no hay afuera.
- **e. Lo que se abre desde una pantalla** se abre encima: una hoja sube desde abajo sobre la pantalla, y otra pantalla entra desde la derecha. Al cerrar, se vuelve a la de abajo, como hoy.
- **f. El contenido no cambia.** Es el mismo que hoy tiene la hoja, con el mismo orden, los mismos botones y los mismos textos.

### 6v.3 · La lista (una sola)
Cuáles son pantalla está en **una sola lista en el código** (`PANT`). Cambiar una de hoja a pantalla, o al revés, es agregar o quitar su nombre de esa lista. Todo lo que no está en la lista sigue siendo hoja.

| Nombre en `PANT` | Qué es | Desde |
|---|---|---|
| `month` | Pagos de este mes | Hoy › Ver los pagos del mes |
| `total` | Lo que debés, deuda por deuda | Deudas › Ver deuda por deuda |
| `cuotas` | Tus cuotas | Deudas › Tus cuotas |
| `pays` | Historial de pagos | Progreso › Ver los pagos |
| `fundlog` | Entradas y salidas | Tu plata › Ahorro |
| `bgl` | La lista de un grupo y la de «Otros» | Tu plata (PRO) |
| `album` | Tu álbum | Progreso |
| `bgsplit` | Cuánto va a cada grupo | Tu plata (PRO) › Lo básico al mes |
| `debt` | Una deuda, para cambiarla o agregarla | Deudas › Cambiar, + Agregar |
| `ing` | Lo que te llega al mes, al tocar «Cambiar» | Tu plata o Ajustes |
| `more` | Más | Ajustes › Más |
| `settings` | Ajustes, cuando se abre durante Armá tu plan (afuera ya es pantalla) | Armá tu plan |
| `hist` | Una deuda: sus datos y su historial | Deudas › una deuda |
| `whatif` | ¿Y si…? (sus cuatro estados) | Deudas › ¿Y si…? |
| `pro` | El PRO (en la v7.83 cambia a «Lo que trae el PRO») | Tu plata › la fila del PRO |

Son 15 nombres para las 20 filas de Diseño. `bgl` cuenta 2 (grupo y «Otros»), `debt` 2 (cambiar y nueva) y `whatif` 4.

### 6v.4 · Decisiones de quien construye [81-Q] (sin pregunta; Wilmer las puede cambiar)
- **81-Q1. La pantalla es la misma hoja, vestida de pantalla.** No se hace una navegación nueva. La hoja de hoy (`#sheet`) recibe la clase `full` cuando su nombre está en `PANT`. Así no cambia el historial, el atrás, la pila de hojas ni el foco, que ya están probados (v7.51), y cada hoja sigue siendo una sola función. Diseño sugería partir de Ajustes (`setScr`). No lo hago así porque eso obliga a rehacer las 15 como vistas, con más riesgo.
- **81-Q2. El nombre.** Si la hoja tiene `k`, el nombre es lo que va antes de «:» (`bgl:comida` → `bgl`, `hist:d1` → `hist`, `set:sal` → `ing`). Las tres hojas que hoy no tienen `k` (`shFundLog`, `shDebt`, `shWhatIf`) reciben solo su nombre para `PANT`, y su pila sigue igual que hoy.
- **81-Q3. «Lo que te llega al mes»** es pantalla solo al tocar «Cambiar» (con los campos), como dice la lista. Para leer, sigue siendo hoja.
- **81-Q4. Ajustes durante Armá tu plan** es pantalla con la misma franja.
- **81-Q6. Título largo (hallazgo del revisor, 30 oct).** La franja muestra el título en 2 renglones como máximo. Si no cabe (por ejemplo, el nombre largo de una deuda o de un grupo, que escribe la persona), la franja lo corta con «…» y el título de la hoja se queda visible arriba del contenido, entero. Así el nombre siempre se lee completo. Si cabe, el título de la hoja se esconde como dice 6v.2. No hay texto nuevo.
- **81-Q5. Limpieza (K022, aviso A104):** sale del mapa de imágenes la entrada `window`, que ningún lugar usa desde la ventana nueva de 6r.18. La app pesa ~134 KiB menos. No cambia nada que se vea.

### 6v.5 · Cómo se prueba (la prueba la escribe otro, desde este texto y sin ver el código)
- Cada una de las 15 abre como pantalla:
  - `#sheet` con la clase `full`;
  - ocupa de 0 a 956 a 440 × 956;
  - la franja de arriba muestra «‹ Atrás» y el título;
  - el título no se repite adentro;
  - las pestañas no se ven.
- Cuatro hojas que no están en la lista siguen siendo hoja, sin `full`: «Ya pagué», «Anotar un pago extra», «Lo básico» y una de Ajustes.
- «‹ Atrás» y el atrás del navegador cierran una pantalla. Si se abrió desde otra, vuelve a la de abajo.
- Arrastrar hacia abajo una pantalla no la cierra. Arrastrar una hoja sí la cierra, como hoy.
- Una hoja abierta desde una pantalla (por ejemplo, «Ya pagué» desde «Pagos de este mes») sube desde abajo, y al cerrarla queda la pantalla. Una pantalla abierta desde otra (por ejemplo, «Cambiar» en la de una deuda abre la de cambiarla) entra desde la derecha, y «‹ Atrás» vuelve a la primera.
- Cambiar `PANT` en la prueba (sacar `month`) hace que «Pagos de este mes» vuelva a ser hoja. Eso comprueba que la lista es la única llave.
- Se mide a 320, 390 y 440, de día y de noche, y en español y en inglés. Ninguna franja corta el título en más de 2 renglones a 320.
- Al día: `botonestest`, `margenestest`, `v710`, `journey`, `tourtest` y las que abran estas hojas y midan su posición. Caché `homecoming-v7.81`.
- **Galería (salvaguarda 4):** antes de subir, fotos a 440 de día y de noche de las 15 y de las hojas que siguen.
- **No comprobado en iPhone:** el gesto de borde con la app instalada y el área segura de arriba.

### 6v.7 · Ícono de la pantalla de inicio (P050)
- **Decidido:** Wilmer tocó «A · H de la app, fondo papel» en la tarjeta de Diseño (29 oct, 21:49:22Z). Fila ICONO-A en `docs/DECISIONES.md` (rama de Diseño). Antes (20:57:29Z): «el que tenemos me gusta, que es esta H abstracta».
- **Qué es:** la marca del encabezado de la app (`.brand i`: barra índigo #304DB5 y puerta albaricoque #F1B38C) sobre papel #F6F1E7. Reemplaza al logo 01 (la «h» serif con puerta) **solo como ícono**; el encabezado no cambia.
- **Archivos:** `app/icons/icon-180-v2.png` (apple-touch-icon), `icon-192-v2.png` (`rel=icon` y manifest), `icon-512-v2.png` y `icon-maskable-512-v2.png` (manifest). RGB, sin transparencia. Nombres nuevos para que el service worker no siga sirviendo los viejos desde el caché. Los PNG viejos quedan en `app/icons/` hasta la beta.
- **Prueba:** el HTML, el manifest y `CORE` de `sw.js` no nombran ningún `icon-*.png` sin `-v2`, y cada archivo nombrado existe.
- **En el iPhone:** iOS guarda el ícono al agregar la app al inicio. Para verlo hay que quitarla del inicio y agregarla otra vez; eso puede borrar los datos de esa app instalada (en beta-prueba son de prueba). No comprobado en iPhone.

### 6v.6 · Textos
No hay frases nuevas. «‹ Atrás» usa la clave `ob_back`, que ya existe en español («Atrás») y en inglés («Back»).

## 6w, v7.82 (30 oct) · Progreso: «Tu lista», el ahorro y los logros (P005, P053, P054)

### 6w.1 · Decidido (con la hora)
- Wilmer eligió la forma en la página de Diseño: «A3b con cuenta regresiva» (30 oct 04:10:27Z, «A3b con cuenta regresiva y ya respondí el resto revisa bien»). Sin sello (03:34:07Z, «el sello no me gustó»). Entra antes de la beta (pregunta 4 = C, guardada 04:10:12Z). Maqueta: rama de Diseño, `docs/investigacion/2026-10-30/progreso-explorar/maqv4.py` (A3bc) e INFORME §9; fotos en `/mnt/project-files/diseno/progreso-30oct/fotos/elegida/`.
- **Textos de 6w.4 y 6w.9 APROBADOS:** Wilmer, tarjeta «Sí, así», 30 oct 04:30:04Z.
- **Sin la frase de abajo:** Wilmer, 04:22:45Z: «Quita ese texto de cuanto falta para que se tache, es innecesario». App lo lee como la frase «Cuánto falta para que se tache cada una, si seguís así.»; la cuenta regresiva de cada fila se queda (la eligió a las 04:10:27Z). Si quiso decir otra cosa, lo corrige.
- **Equilibrio «Todo» (P053):** Wilmer, tarjeta, 04:22:21Z. Ver 6w.7.
- **Stickers (P054):** Wilmer, tarjeta, 04:22:28Z: la tira de stickers de Progreso se cambia por una fila «Tus logros». El tarrito se queda. Ver 6w.8.
- Maqueta del equilibrio y de la fila: rama de Diseño, `docs/investigacion/2026-10-30/progreso-explorar/equi.py` e INFORME §2; fotos `eq-*` en `/mnt/project-files/diseno/progreso-30oct/fotos/` (ahí «En qué orden se van» es la versión vieja: manda 6w.2, y «Este mes bajaste 22 h» es solo ilustración, no entra).

### 6w.2 · Qué se ve
En la pestaña Progreso, una tarjeta nueva entre el tarrito y «Logros».
1. Arriba, a la izquierda, el rótulo «Tu lista». A la derecha, el contador «Ya se fueron {n} de {total}» (con 1: «Ya se fue 1 de {total}»). El contador sale solo desde la primera deuda pagada.
2. Las deudas pendientes, una fila por deuda, en el orden del plan (el mismo de «Orden de ataque»). Cada fila lleva un círculo con su número, del color de la deuda, el nombre y debajo «{cuánto falta} · {mes corto} {año}» (por ejemplo «en 1 año y 11 meses · feb. 2029»). Lo que falta va en negrita; el mes y el año, en gris y sin partirse en dos renglones.
3. La primera pendiente es «la próxima»: va resaltada con un fondo suave del color de su deuda, con «La próxima» arriba del nombre, y el nombre en la letra serif grande.
4. El número de cada fila es su lugar en la lista completa: las pagadas cuentan primero. Con la Tarjeta BAC pagada, el Préstamo Popular es el 2 y el Carro el 3.
5. Debajo, si hay al menos una pagada: una raya, el rótulo «Tachadas» y una pastilla por deuda pagada, con ✓ y el nombre tachado, en el orden en que se pagaron.
6. Sin frase al final (Wilmer, 04:22:45Z).
7. Si no hay deudas, la tarjeta no sale. Si todas están pagadas, no hay filas pendientes: solo el contador y las tachadas.

### 6w.3 · De dónde salen los datos (no hay cuenta nueva)
- **El mes de cada deuda** es el de `debtEndDate`, la misma cuenta que «Terminás» en Deudas y la fecha de cada hoja de deuda. Si el plan no termina para esa deuda (sin mes), la fila lleva solo el nombre, sin la línea de abajo.
- **Cuánto falta** es la resta de meses de calendario entre el mes de hoy y ese mes. Con 0, «este mes». Con 12 o más, años y meses («en 2 años y 11 meses»; «en 1 año»; «en 3 meses»). No redondea: es la misma fecha, dicha de otra forma.
- **Pagada** es una deuda que no está quitada y cuyo saldo llegó a 0 con los pagos anotados. Una deuda quitada a mano no cuenta ni arriba ni abajo, ni en el total del contador.
- Con avalancha, el orden del plan no siempre es el de las fechas: una fila de abajo puede terminar antes que la de arriba. Se muestra así, con su propia fecha (lo dijo el revisor de Diseño, 30 oct ~04:13Z).

### 6w.4 · Textos nuevos (aprobados 04:30:04Z; ES / EN, paridad 1:1)
- «Tu lista» / «Your list»
- «La próxima» / «Next up»
- «Tachadas» / «Crossed off»
- «Ya se fue 1 de {total}» / «1 of {total} gone»; «Ya se fueron {n} de {total}» / «{n} of {total} gone»
- «en {tiempo}» / «in {tiempo}»; «este mes» / «this month»; «{n} año» y «{n} años» / «{n} year» y «{n} years»; «{n} mes» y «{n} meses» / «{n} month» y «{n} months»; «{años} y {meses}» / «{años} and {meses}»
El mes corto y el año usan el formato que ya existe («feb. 2029», «sept.» en español; «Feb 2029» en inglés).

### 6w.5 · Medidas
- A 320, 375, 390 y 440 px, de día y de noche, en español y en inglés: nada se sale; el mes y el año no se parten; un nombre largo baja de renglón sin tapar el número.
- La pastilla tachada tiene contraste de 4,5:1 o más de día y de noche (en la maqueta daba 4,46:1 de día).
- Con «reducir movimiento» no hay animación nueva. La tarjeta no se mueve sola.

### 6w.7 · Equilibrio entre pestañas (P053, «Todo»)
- **[Reemplazado por 6z, v7.83: el ahorro entero va a Progreso; Wilmer, 30 oct 20:05:45Z.]** **Tu plata:** el ahorro de emergencia se queda con su saldo, «2,2 meses de lo básico», «Agregué» y «Usé». Debajo, una fila nueva «Cómo va tu ahorro ›» que lleva a Progreso, a la tarjeta del ahorro. Salen de Tu plata la barra de 1, 2 y 3 meses, «Siguiente paso» y «Entradas y salidas».
- **Tu plata, gastos del año:** «Apartá al mes» se queda. Las filas de cada gasto se esconden detrás de una fila «Ver los {n} gastos del año ›» (con 1: «Ver el gasto del año ›») que abre la lista que hoy se ve en la tarjeta. «+ Agregar un gasto del año» se queda.
- **Progreso:** una tarjeta nueva «Ahorro de emergencia» (rótulo que ya existe) entre «Tu lista» y la fila de logros, con el saldo, «{n} de lo básico», la barra de 1, 2 y 3 meses, «Siguiente paso» y «Entradas y salidas», tal como hoy están en Tu plata (mismo código, mismas cuentas, mismas hojas). Desde la v7.83 (6z.1) esta es la única tarjeta del ahorro: lleva además el chanchito, «Agregué» y «Usé».
- **Hoy:** la cajita del 3 % («Cuánto del camino llevás») pasa a ser «Se va primero», con el mes corto y el año de la próxima deuda en grande y su nombre debajo (la misma deuda y la misma fecha que «La próxima» de «Tu lista»). Al tocarla, va a Progreso. Si no hay deuda pendiente con fecha, la cajita queda como hoy (el 3 %). El 3 % sigue en el tarrito de Progreso.
- Riesgo que dijo Diseño: «Se va primero» queda debajo de «Tu próximo pago», que puede nombrar otra deuda. Se mira en la prueba con personas.
- Las cuentas no cambian: todo lo que se mueve usa las funciones de hoy.

### 6w.8 · La fila «Tus logros» (P054)
- En Progreso, la tarjeta «Logros» con la tira de stickers se cambia por una fila «Tus logros · {have} de {need} ›» que abre el álbum (la misma pantalla que hoy abre «Tu álbum»). El tarrito no cambia.
- Los logros, los stickers, el álbum y sus cuentas no cambian. Los avisos de logro nuevo siguen igual.

### 6w.9 · Textos nuevos de 6w.7 y 6w.8 (aprobados 04:30:04Z; ES / EN)
- «Cómo va tu ahorro» / «How your savings are going»
- «Ver los {n} gastos del año» / «See the {n} yearly expenses»; «Ver el gasto del año» / «See the yearly expense»
- «Se va primero» / «Goes first»
- «Tus logros» / «Your achievements»
Lo demás ya existe («Ahorro de emergencia», «Siguiente paso», «Entradas y salidas», «{have} de {need}»).

### 6w.10 · Cómo lo construyó App (30 oct; sin texto nuevo)
- **El color de cada deuda:** el código no guarda un color por deuda; el único lugar donde una deuda tiene color es el anillo de «Debés en total». «Tu lista» usa ese mismo color (`ringColor`, la cuenta de `shTotal`: por saldo de mayor a menor, `--ring-1` a `--ring-5`, y con más de 6 deudas las más pequeñas en `--line`, como «Otras N»). Así una deuda se ve igual en los dos lugares. Ojo: si los saldos cambian de orden, el color cambia en los dos. Un color fijo por deuda es una decisión aparte de Wilmer (P007). Así lo leyó también la prueba independiente.
- **«Pagada»** usa `liveName` (la misma regla que nombra a una deuda en ₡0, 8e.7), y «pendiente» es lo contrario; así una deuda nunca sale en las dos partes.
- **El mes** es el de `debtEndDate` (plan(), `payoff` y `monthDone`), dicho con `monthShort`. Hoy esa fecha solo se ve en el paso 5 de Armá tu plan; Deudas no tiene una fecha por deuda.
- **El «·»** entre lo que falta y el mes se dibuja con CSS y se esconde si el mes baja de renglón (a 320 px), para que ninguna línea empiece con «·».
- **«Ver los {n} gastos del año»** abre una pantalla completa (6v: las hojas largas son pantallas), con «Gastos del año» de título. Tocar un gasto abre su hoja encima y «Atrás» vuelve a la lista.
- **«Tus logros»** queda como fila suelta (como «¿Cómo funciona esta pantalla?»), con el mismo `id` de la tarjeta vieja: el paso 2 del recorrido de Progreso la ilumina. Ese paso dice «Tocá una cajita para ver cómo se gana», que ahora se cumple recién dentro del álbum. Cambiar esa frase necesita el sí de Wilmer; queda en la lista de preguntas.
- **Sin ahorro de lo básico** (`essentials` en 0), la tarjeta de Progreso muestra la frase y el botón de siempre; Tu plata también los sigue mostrando.

### 6w.11 · Arreglo sin cambio de diseño (30 oct)
- **Una pantalla que se vuelve a dibujar se queda donde estaba** (como ya pedía 6l Q). Venía de la v7.81: con «Más» bajada hasta el fondo, si se volvía a dibujar (por ejemplo, al llegar algo del respaldo), la vista subía unos 36 px. La causa: el título de la pantalla se veía un momento antes de pasar a la franja de arriba. Ahora la vista vuelve al mismo punto. La prueba es `achtest` (`hoja_redibujada_ok`), que fallaba con la v7.81 y la v7.81.1.
- **Un logro que se gana en Progreso avisa con «Logro nuevo»**, como en las otras pestañas (6w.8: los avisos siguen igual). Antes el aviso en Progreso era el sticker que caía en la tira; sin la tira se ganaba en silencio (lo halló la segunda revisión). El sticker sigue cayendo al abrir el álbum. Prueba: `pruebas/v782/aviso_logro.py`, que falla con 0b16d3dc.

### 6w.12 · Tres decisiones de Wilmer después de la segunda revisión (30 oct, tarjetas, 15:15Z)
Las tres con la opción recomendada (A). Reemplazan lo que dicen 6w.3 y 6w.10 donde choquen.
1. **La fecha de cada deuda en «Tu lista» y en «Se va primero» es la fecha quieta** («Fecha quieta, como Terminás»). Es la misma cuenta del paso 5 de Armá tu plan y de «Terminás»: cuando `planEndQ` da la fecha quieta (q), el mes de cada deuda sale del plan quieto (`R.payoff` de `planEndQ`, sin corrimiento); si no hay fecha quieta, sale como antes (`debtEndDate`: el plan de hoy, un mes más si el pago del mes de esa deuda ya está completo). Así la fecha no salta al anotar un pago y la última deuda dice el mismo mes que «Terminás». No hay cuenta nueva: solo se elige la fecha que ya existe. Nota: la tarjeta decía también «la hoja de cada deuda», pero hoy la hoja de una deuda no muestra fecha (6w.10), así que no cambia nada ahí. Pasa por Revisión.
2. **«Se va primero» es la deuda que termina antes** («La que termina antes»). «Tu lista» se ordena por fecha, de la más cercana a la más lejana (una cuenta regresiva); con la misma fecha, en el orden del plan; las que no tienen fecha van al final, en el orden del plan. La primera fila («La próxima») y la cajita «Se va primero» de Hoy son la misma deuda, y es la que de verdad termina primero, como dice el paso 5 (`firstToFall`). Esto reemplaza la última línea de 6w.3 (con avalancha se mostraba el orden del plan). Los colores no cambian (siguen siendo los del anillo). Con la misma fecha, el «orden del plan» es el del plan quieto (el que usa el paso 5), así el empate da la misma deuda que «queda en cero» en Armá tu plan (Revisión, C1). Y en el paso 5, cuando no hay fecha quieta, la deuda que «queda en cero» primero se elige con el mes que se muestra (con el corrimiento del pago del mes), no con el plan sin corrimiento (Revisión, C2); solo cambia algo con un empate de mes. Informe: `/mnt/project-files/revision/v782-fecha-quieta-revision-2026-10-30.md`. Los números de las filas (6w.2) siguen este orden nuevo: el 1 es la que termina antes. El mes corto de setiembre es «set.» (6r.6), no «sept.» como decía 6w.4.
3. **Texto del paso 2 del recorrido de Progreso** («Sí, texto nuevo»), clave `ct_prog2b_b`: dice solo la oración aprobada, tal como la leyó Wilmer en la tarjeta: «Tocá para abrir tu álbum y ver cómo se gana cada sticker.» / «Tap to open your album and see how each sticker is earned.» Sale «Cada logro trae un sticker.», que además ya cierra el paso 1 (`ct_prog1_b`); así no se repite (lo notó el revisor).
Cómo se prueba (otro agente, desde este texto): con el reloj fijo y ejemplos donde el plan de hoy y el quieto difieren (anotar «Ya pagué» a mitad de mes), el mes de cada fila no cambia al anotar el pago y la última fila dice el mismo mes que «Terminás»; con avalancha y con una compra a cuotas que termina antes, la primera fila y «Se va primero» son la que termina antes; el texto nuevo del recorrido en los dos idiomas; tiene que fallar con fca724d8.

### 6w.6 · Cómo se prueba (la prueba la escribe otro, desde este texto y sin ver el código)
Con los datos de ejemplo y reloj fijo: la tarjeta está entre el tarrito y «Logros»; filas en el orden del plan (desde 6w.12: por fecha, y con la fecha quieta); la primera dice «La próxima»; cada mes es igual al de «Terminás»/hoja de la deuda; cuánto falta cuadra con la resta de meses (incluido «este mes» y el singular); al pagar la primera deuda, sale «Ya se fue 1 de 3», su pastilla tachada y los números 2 y 3; con dos pagadas, «Ya se fueron 2 de 3»; una deuda quitada no cuenta; sin deudas no hay tarjeta; contraste de la pastilla ≥ 4,5:1; nada fuera de pantalla a 320; paridad ES/EN. Equilibrio: en Tu plata no está la barra de meses ni «Entradas y salidas» y sí la fila «Cómo va tu ahorro», que lleva a la tarjeta del ahorro en Progreso; los montos del ahorro son los mismos de antes; los gastos del año se ven al tocar «Ver los {n}…» y el número {n} es el de gastos; en Hoy, «Se va primero» lleva el mes y el nombre de «La próxima»; en Progreso no hay tira de stickers y la fila «Tus logros» dice lo mismo que hoy dice el álbum y lo abre. Tiene que fallar con la v7.81.
## 6x, v7.81.1 (30 oct) · Rojo de noche en las palabras y «en {grupo}» en la hoja de colores (K007)

### 6x.1 · Rojo más claro en las palabras de noche
- Decidido: Wilmer, tarjeta «A · Rojo más claro en palabras» (29 oct 20:54:14Z). Nota de Diseño: `/mnt/project-files/diseno/abierto-29oct/PARA-APP-rojo.md`.
- Token nuevo de la interfaz: `--red-text`. De noche es #F47C7C; de día es `var(--red)` (#B3261E, no cambia).
- Lo usan las palabras rojas: `.warn` («Faltan…», «así la deuda crece»), `.door.danger` y su flecha, `.onb-err`, `.wz-rm` y los dos «Quitar» de la hoja de la deuda y del gasto del año.
- No cambia: el botón rojo `.btn.danger` (fondo `--red` #E32C1E con letra blanca de noche, ROJO-N del 20 oct), nada de día, los colores de los grupos.
- Medido por Diseño: #F47C7C sobre la tarjeta de noche #272E3D da 5,19:1 (antes 3,01:1); sobre el fondo #202532, 5,85:1.
- Prueba: de noche, el color calculado de `.warn` es #F47C7C y su contraste contra el fondo que tiene detrás es ≥ 4,5:1; el `.btn.danger` sigue con fondo #E32C1E; de día, `.warn` sigue #B3261E. Falla con la v7.81.

### 6x.2 · «en {grupo}» en la hoja de colores
- Decidido: Wilmer, «ok démosle a la A» (29 oct 20:54:37Z). Nota de Diseño: `/mnt/project-files/diseno/abierto-29oct/PARA-APP-colores.md`.
- En la hoja «Color de {grupo}» (`shBgColor`), debajo de cada color que ya usa otro grupo, el nombre de ese grupo: «en {grupo}» / «in {group}». Texto aprobado con la A.
- Si lo usan dos grupos o más, van separados por coma. Si no caben, se corta con «…» en 2 renglones como máximo, sin partir palabras.
- Se pueden seguir repitiendo colores (la regla B1 de 6u.2 no cambia). No hay intercambio. «Otros» no tiene color y no entra. El grupo que se está editando no se nombra a sí mismo.
- Estilo: centrado, `font-size:.75rem`, color `--muted` sin opacidad.
- **Cómo se corta (30 oct, hallado por t70-c05 en la pasada de la v7.81.1):** el corte de CSS (`-webkit-line-clamp`) partía palabras en Chromium a 320 y 375 («Pasaje…», «fares o..») y dejaba letras recortadas de lado. Se cambia por un corte en código (`fitCu`): si la marca no cabe en 2 renglones, se quitan palabras del final y se pone «…» (sin coma antes), hasta que quepa; se mide al abrir la hoja y al cambiar el ancho. El texto entero sigue para el lector de pantalla. Sin texto nuevo.
- Prueba: con los colores de fábrica, la hoja de Casa muestra 4 marcas y ninguna en Dorado; con dos grupos en verde, la marca nombra a los dos; nada se sale a 320. Falla con la v7.81.

### 6x.3 · El aviso de débito del BN (A: monto y comercio; entra en la v7.81.1)
- **Decidido:** Wilmer eligió «A · Monto y comercio» (tarjeta, 05:00:18Z) y después «Ahora, en la v7.81.1» (tarjeta, 05:03:55Z). Eso reemplaza lo que dijo a las 04:40:18Z («después del beta»). Lo grande (avisos reales de 5 bancos, «Credito») sigue para después de la beta.
- Origen: Wilmer pegó un aviso de débito del BN en «Pegar lo del banco» de la v7.81 y la app no lo leyó (30 oct 04:36:59Z). Su aviso no va a git ni a las pruebas: trae parte de su cuenta. Formato, con datos inventados: «BN informa SODA LA ESQUINA Debito a su cuenta XX111-1 por 8,500.00 col el 02/10/2026 a las 13:05».
- Por qué falló: «col» no es una marca de R2, y el aviso no trae « en », así que tampoco hay comercio.
- A (la elegida):
  - **Marca nueva «col»**, sin importar mayúsculas, como «colon»: solo con el número justo antes (con espacios o sin ellos). «col 500» no es marca; «colmado», «Colima» y «escolar» tampoco (la marca no va pegada a letras). El número sigue las reglas de R2 (miles con coma y decimales con punto, o al revés).
  - **Comercio del BN:** si el texto empieza con «BN informa» (sin importar mayúsculas ni espacios de más), el comercio es lo que va entre «BN informa» y la palabra «Debito» o «Débito»; espacios juntados, en mayúsculas, hasta 60, con `esc()`. Esta regla va antes que la de « en ». Si no hay «Debito»/«Débito» después de «BN informa», se usa la regla de « en » como siempre.
  - Lo demás de R2 no cambia: la fecha del gasto es el día en que se pega, no la del aviso; otros avisos se leen igual que antes.
- **Ajustes de las dos revisiones (30 oct ~05:45Z), dentro de lo elegido:**
  - «col» va al final: primero se buscan las otras marcas (₡, ¢, CRC, colones, colon/colón) en todo el texto, y solo si ninguna da monto se mira «col». Así «Retiro 3 col ₡5,000» sigue dando ₡5,000 (antes de esta regla daba 5,000; sin el ajuste daba 3).
  - «COL$» (pesos colombianos) no es marca: «col» seguido de «$» no cuenta.
  - El comercio del BN también se toma con «BN informa:» (dos puntos) y sin la coma o el punto que quede pegado al final («SODA LA ESQUINA,» → «SODA LA ESQUINA»); el texto se normaliza (NFC) antes, para que «Débito» escrito con la tilde aparte también cuente.
- B: solo la marca «col»; sin comercio. C: esperar 3 o 4 avisos reales de Wilmer y hacerlos juntos.
- Fuera de esto, para cuando lleguen los avisos reales: «Credito a su cuenta» del BN es plata que entra y hoy se anotaría como gasto; la Fase 3 del presupuesto pedía 15 mensajes reales de 5 bancos y las pruebas de R2 usan textos escritos a mano.
- Prueba (`pruebas/v7811/bn.py`, la escribe otro desde este texto): el aviso inventado da ₡8,500 y «SODA LA ESQUINA»; también con «Débito», en minúsculas, con «8.500,00 col», con «col.» al final y con espacios de más; «col 500», «colmado 500» y «Colima 500» dan 0; un nombre de comercio que tiene « en » adentro sale entero; los avisos de t70-r02 dan lo mismo que antes. Falla con la v7.81.1 sin el arreglo (d4e188b6).

## 6y, v7.82.1 (30 oct) · «Tus deudas» resta lo que pide el mes (K003) y una deuda con menos de ₡1 queda en ₡0 (K002) · REGLAS DE LA CUENTA

**Decidido:** Wilmer, 30 oct 08:45:40Z, «Recomendaciones do it» (project chat, cmsg_0133ZathTTJuAGqCPyYETvPGFEA1iQGR1d1G5MTpNhssDy), y 08:46:30Z, «P1A P2A si» (cmsg_0133ZathTTJuAGqCPyYETvPG1BGb4jZjttsPrEdEmDhNY6), a las dos preguntas de la Revisión del 30 oct: **K003 A** y **K002 A**. Revisión, esfuerzo xhigh: `/mnt/project-files/revision/k002-k003-revision-2026-10-30.md` (sondas en `revision/k002-k003-pruebas/`). Sin texto nuevo. Antes de subir, Revisión revisa lo construido.

### 6y.1 · K003 · «Tus deudas» en «Tu mes» es la suma de «Pagos de este mes»
- **Antes (R6 a, 6l R):** con deudas con saldo, la parte de deudas era el pago al mes. Chocaba con P2 b (solo compras a cuotas: lo de más queda libre) y con 6t.7: en el último mes del plan y en todos los meses con solo cuotas, «Tus deudas» restaba más de lo que pide «Pagos de este mes» y no llegaba al ✓.
- **Ahora, con deudas con saldo:** la parte de deudas es la suma de las partes de las filas de «Pagos de este mes» (`monthPayments()`, campo `plan`), menos lo que no se pagó de las filas que cuentan como pagadas con menos de su parte (marca «Sí, era todo» o deuda terminada, 6t.5 y 6t.7: campo `rest` de las filas con `all`). Una fila pagada de más cuenta su parte, como antes.
- **Sin deudas con saldo:** no cambia (R6 a: lo pagado, sin «extra», desde el último día de pago; desde el siguiente día de pago, 0). El ✓ sale siempre que la fila se vea.
- **Armá tu plan (paso 3)** sigue con el pago al mes.
- Lo que cambia con eso: «Lo que te queda», Hoy, el recibo, «Por día», la quincena y la barra del PRO (todos leen `monthParts`). No cambian `simulate`, «Terminás», la meta, «Lo de más va a» ni la lista «Pagos de este mes».
- **Reemplaza:** la línea «La parte de deudas: con deudas con saldo, el pago al mes» de 6l R. La «Invariante 1 de §5» sigue con su excepción (en el último mes y con solo cuotas, las filas no suman el pago al mes); lo nuevo es que «Tu mes» y Hoy suman siempre lo mismo que las filas. El «caso raro» de 6n.4 c («Pagadas 3 de 3» sin ✓) deja de pasar.
- **Los tres casos raros** (pago de antes del plan que cubre el mes en modo «cubierto», deuda quitada con pagos de este mes, pago al mes menor que los mínimos): «Tus deudas» resta lo que pide la lista aunque sea más que el pago al mes; «Lo que te queda» baja a eso. Decidido con A.
- **Lo que se ve distinto por esto (hallado en la pasada de la v7.82.1, sin regla nueva):** sin deudas con saldo, la línea chica de «Tus deudas» es siempre «Pagadas este mes ✓» (antes «Tus pagos de este mes» cuando lo pagado no llegaba al pago al mes; `mn_o_debts_s` deja de salir ahí). Con deudas con saldo y ninguna fila en «Pagos de este mes» (por ejemplo, una deuda de ₡0,01 sin pagos), la parte de deudas es 0 y «Tus deudas» no sale (R6 a), en vez de «Al mes, en total». Las cajitas de la quincena del PRO (6q.2 R10) también restan las filas: con una deuda quitada con pagos de este mes, o con el pago de la bienvenida que cubre el mes, pueden bajar más que con el pago al mes.
- **R6 b** («adónde va la plata al terminar las deudas») sigue abierta, para otra tanda.
- **Costo:** `monthParts` llama a `monthPayments` una vez por llamada. Revisión midió ~0,06 ms por llamada en Chromium de escritorio; en iPhone no está medido.
- **Prueba (la escribe otro, desde este texto):** los casos de la tabla «Medido» de la Revisión (último mes con Tarjeta A ₡10,000 al 36 % y Préstamo B ₡20,000 al 20 %, pago al mes ₡100,000: nada pagado «Por pagar −₡30,633»; A pagada «Pagado ✓ −₡10,300» y «Por pagar −₡20,333»; B a medias «Por pagar −₡10,333»; B con la marca «Pagadas este mes ✓ −₡25,300»; las dos pagadas «Pagadas este mes ✓ −₡30,633»; solo cuotas «Por pagar −₡20,000»; la cuota pagada «Pagadas este mes ✓ −₡20,000»), y la regla en estados al azar: con deudas con saldo, `monthParts().debt` = Σ `plan` − Σ `rest` de las filas con `all`. Falla con la v7.82.

### 6y.2 · K002 · Un pago que deja menos de ₡1 deja la deuda en ₡0
- **Antes:** «Sí, menos de ₡1» (6t.7 punto 6, `DEUDA_EN_CERO = 1`) se construyó solo en la fila del mes y en `payAsk`. Con ₡0,40 de saldo no salían los stickers de deuda pagada, «Terminás» se corría un mes, la deuda seguía en el calendario y el mes siguiente volvía con «₡1».
- **Ahora:** un pago de «Ya pagué» o de «Me cayó plata extra» que deja la deuda con saldo mayor que 0 y menor que `DEUDA_EN_CERO` la deja en 0. Los céntimos que se quitaron se guardan en el pago, en un campo nuevo `cero` (número, 0 < cero < `DEUDA_EN_CERO`). El capital del pago y sus horas no cambian.
- **En dólares, igual:** menos de $1.
- **«Deshacer»** devuelve el saldo con el capital más `cero`: vuelve exacto.
- **Lo que llega de otro teléfono o de un archivo:** un pago con `cero` que no es un número mayor que 0 y menor que `DEUDA_EN_CERO` se rechaza, con el error que ya existe (como `all`).
- **Los datos ya guardados:** al abrir la app, una deuda con saldo mayor que 0 y menor que ₡1 (o $1) y con algún pago (normal o «extra») queda en 0, y su último pago guarda `cero` (si ya tiene uno, no se toca). Si los céntimos redondean a 0 (por ejemplo ₡0,004), no se guarda `cero`. Se hace en cada apertura, pero solo cambia algo la primera vez. (F1 de la Revisión del 30 oct, `revision/v7821-k002-k003-revision-2026-10-30.md`: antes escribía `cero: 0`, que el respaldo rechaza, y dejaba sin arreglar una deuda con solo pagos «extra».) Así queda bien un teléfono que ya tenga una deuda así. Si choca con el respaldo de dos teléfonos, se dice antes de subir.
- `liveName` (8e.7) y la rama de la fila del mes pueden quedar como están: con el saldo en 0 no estorban.
- **Prueba (la escribe otro, desde este texto):** ₡10,000.40 pagando ₡10,300 con ₡300 de interés (queda en ₡0, salen los stickers «la primera deuda pagada» y «todas pagadas», «Terminás» igual que con la deuda en ₡0, no va al calendario, el mes siguiente no hay fila de ₡1); ₡10,000.60 pagando ₡10,300; lo mismo con otra deuda viva; en dólares ($1,000.60 pagando $1,030); «Deshacer» vuelve exacto y quita los stickers; «Me cayó plata extra» que deja menos de ₡1; un respaldo con un `cero` malo no se restaura; un estado guardado con ₡0,40 queda en 0 al abrir. Falla con la v7.82.

### 6y.3 · K014 · El medio céntimo
- Queda para después de la beta, como nota (₡0,01 en 20 años). No es parte de K002.

## 6z, v7.83 (30 oct) · El ahorro de emergencia vive solo en Progreso (P060)

**Decidido:** Wilmer, tarjeta del 30 oct 20:05:45Z, «A: todo a Progreso» (pregunta: «¿Cómo dejamos el ahorro para que no salga repetido?»), después de decir a las 19:57:11Z: «el problema que veo es que tenemos dos cajas de ahorro de emergencia iguales tanto en plata como en progreso». 20:05:59Z: «no olvides pasar el chanchito y su cuadro». Subtítulo, tarjeta 20:06:03Z: «Lo que te queda este mes.». Revisión de diseño en limpio (otro modelo, solo lectura): `/mnt/project-files/app/v783-ahorro/` (el informe de diseño), con fotos a 440 px en la misma carpeta. Cambia 6w.7 en lo del ahorro; lo de los gastos del año y «Se va primero» de 6w.7 no cambia.

### 6z.1 · Lo que cambia
- **Antes (v7.82, 6w.7):** el ahorro salía en dos cajas con los mismos tres renglones (rótulo «Ahorro de emergencia», el saldo grande y «{n} de lo básico»): en Tu plata, con «Agregué», «Usé» y la fila «Cómo va tu ahorro ›»; en Progreso, con la barra de 1, 2 y 3 meses, «Siguiente paso» y «Entradas y salidas».
- **Ahora, Progreso:** una sola tarjeta «Ahorro de emergencia» (`fundProg`), en el mismo lugar (entre «Tu lista» y «Tus logros»), con todo lo que tenía la de Tu plata en la v7.81 y en el mismo orden: el chanchito con su cuadro arriba a la derecha (`art('piggy')`, como en la tarjeta de Tu plata), el rótulo, el saldo, «{n} de lo básico» (o la frase de saldo en 0), la barra de 1, 2 y 3 meses con sus marcas, «Agregué» y «Usé», y las cajitas «Siguiente paso» y «Entradas y salidas». Sin lo básico anotado (`essentials` en 0), en lugar de la barra, la frase y el botón de siempre (`sav_need_ess`, `until_add_ess`), como en la v7.81.
- **Ahora, Tu plata:** sale la tarjeta del ahorro entera (y con ella la fila «Cómo va tu ahorro ›»). Queda la fila «Ahorro de emergencia» de «Tu mes» (`mn_o_fund`, con «Apartado ✓» / «Por apartar» y el monto del mes), que desde ahora lleva a Progreso, a la tarjeta del ahorro (`data-tab="progress" data-scroll="fundProg"`), en sus dos formas (una fila o las dos filas de 6t.1).
- **Subtítulo de Tu plata (`sav_lead`):** «Lo que te queda y tu ahorro.» → **«Lo que te queda este mes.»**; en inglés «What you have left and your savings.» → **«What you have left this month.»** [aprobado: tarjeta 20:06:03Z].
- **Texto que sale:** `sav_how` («Cómo va tu ahorro» / «How your savings are going») ya no se usa; se quita del diccionario en los dos idiomas (paridad 1:1).
- **No cambia:** las cuentas (saldo, meses, escalones, entradas y salidas, «Lo que te queda», la fila de «Tu mes»), las hojas de «Agregué», «Usé», «Siguiente paso» y «Entradas y salidas», los próximos pasos que abren «Agregué», los logros del ahorro, el recorrido (ningún paso apunta a la tarjeta del ahorro; desde la v7.100 el paso 3 de Progreso sí, 6az.3) y los gastos del año de Tu plata.

### 6z.2 · Prueba (la escribe otro, desde este texto)
Con los datos de ejemplo y reloj fijo, a 320, 390 y 440 px, de día y de noche, ES y EN: en Tu plata no hay tarjeta del ahorro, ni saldo del ahorro, ni «Agregué»/«Usé», ni «Cómo va tu ahorro»; el subtítulo dice el texto nuevo; la fila «Ahorro de emergencia» de «Tu mes» lleva a Progreso con la tarjeta del ahorro a la vista (también con la forma de dos filas). En Progreso hay una sola tarjeta del ahorro, con el chanchito, el saldo, la línea de meses, la barra, «Agregué», «Usé», «Siguiente paso» y «Entradas y salidas», en ese orden; «Agregué» y «Usé» abren sus hojas, guardar cambia el saldo en la tarjeta y al cerrar la hoja se vuelve a Progreso; sin lo básico, la frase y el botón. El saldo grande del ahorro sale una sola vez en toda la app fuera de las hojas. Nada fuera de pantalla a 320. Paridad ES/EN sin `sav_how`. Falla con la v7.82.1.

### 6z.3 · v7.83.1 · El consejo de Tu plata dice dónde quedó el ahorro
**Decidido:** Wilmer, tarjeta del 31 oct 01:49:09Z, «A: 'está en Progreso'» (pregunta: «¿Qué dice el consejo de Tu plata sobre el ahorro, ahora que se fue a Progreso?»). Lo encontraron los dos revisores de la v7.83: 6z.1 decía que el recorrido no cambia, y eso valía para lo que ilumina, no para el texto.
- En los tres consejos del primer paso de Tu plata (`ct_mn1_b`, `ct_mn1n_b`, `pp_ct_mn1_b`), la última oración «Tu ahorro de emergencia está abajo.» pasa a **«Tu ahorro de emergencia está en Progreso.»**; en inglés «Your emergency savings are further down.» pasa a **«Your emergency savings are in Progress.»** («Progress» es el nombre de la pestaña, `tab_progress`). El resto de cada consejo no cambia. Cambia lo decidido en 6p.6 (21 oct) y la nota de 6r.2 («No se quita»).
- **Prueba (la escribe otro, desde este texto):** el primer consejo de Tu plata, con lo básico anotado, sin lo básico y con el PRO listo, en ES y EN, termina con la oración nueva y no contiene «está abajo» ni «further down»; paridad ES/EN; falla con la v7.83.
- **Sin cambio visible:** se quitan dos comentarios viejos del CSS (index.html, el de «las dos cajitas del ahorro» de la v7.64 y la mención de «Cómo va tu ahorro» en el de la v7.82). Caché `homecoming-v7.83.1`.

### 6z.4 · v7.83.1 · «Tus logros» sin la raya de abajo
**Pedido de Wilmer** (31 oct 01:52:25Z, al probar la v7.83): «en tu progreso de los stickers está con dos líneas. Me gustaría que la línea abajo se quite. Obviamente tal vez dejarlo sin líneas, creo que a ese punto da igual». Se hace lo primero que pidió: la fila «Tus logros · {n} de 26 ›» de Progreso (`#stkCard.logros-row`, 6w.8) se queda con la raya de arriba (la de `.doors`) y pierde la de abajo (el `border-bottom` de su `.door`). Las otras filas `.doors` de la app no cambian.
- **Prueba (la escribe otro):** en Progreso, a 320, 390 y 440 px, de día y de noche, la fila «Tus logros» tiene raya arriba y no abajo; otra fila `.doors` de la app (por ejemplo las de Ajustes) sigue con su raya de abajo; falla con la v7.83.

### 6z.5 · v7.83.1 · Sin destello en «Tu próximo pago» al cambiar de deuda (error)
**Lo vio Wilmer** (31 oct 01:52:25Z, al pagar una deuda entera: «da un destellito y todo en el cuadro en el que se pagó la deuda»). **Causa (medida en Chromium):** al cambiar la tarjeta de Hoy, la nueva entraba con el fundido que pone el navegador en la transición de vistas, que suma la tarjeta vieja y la nueva (`plus-lighter`); la tarjeta se aclaraba unos 0,3 s (en noche el azul de la tarjeta pasaba de 116 a 177 de 255). **Arreglo:** la tarjeta nueva ya está quieta debajo y la vieja se va encima como antes (`vtOut`); no se suman. Efecto de más (revisor, 31 oct): si la tarjeta apareciera donde antes no había ninguna, ya no entraría con fundido; hoy ningún cambio de Hoy hace eso.
- **Prueba (la escribe otro):** al pagar una deuda entera con «Anotar un pago extra», de día y de noche, el color de fondo de «Tu próximo pago» no se aclara más de lo que se ve antes y después del cambio, en ningún cuadro de la transición; falla con la v7.83.

### 6z.6 · v7.83.1 · Al volver con el gesto desde una pantalla completa, sin pantalla en blanco (error; no comprobado en iPhone)
**Lo vio Wilmer** (31 oct 01:52:25Z, video): en Progreso, abajo, tocó «Tus logros», recorrió el álbum y volvió con el gesto del borde. Mientras arrastraba, a la izquierda del álbum no se veía Progreso sino el fondo vacío; al soltar, la app quedó en blanco unos 3 s y después apareció Progreso.
**Causa probable (leída en el código de WebKit, no medida en un iPhone):** al deslizar hacia atrás, Safari muestra una foto de la pantalla a la que se vuelve, tomada cuando se salió de ella. Con `history.scrollRestoration='manual'` (6e8 E), Safari **no usa la foto si el scroll de la página cambió** desde que la tomó (`ViewGestureControllerIOS.mm`, `beginSwipeGesture`: «`!shouldRestoreScrollPosition && currentScrollPosition != snapshot->viewScrollPosition()`»). Eso pasa siempre: el candado de 6l T4c fija el `body` con `position:fixed` mientras hay algo abierto, y el scroll de la página pasa de la altura de «Tus logros» a 0. Sin foto, Safari pone el color de fondo y lo deja hasta que la página avisa que ya pintó, con un tope de 3 s (`swipeSnapshotRemovalWatchdogDuration`). Por qué tarda el tope entero no lo sé: el código dice que el aviso debería llegar antes.
**Arreglo:** con una **pantalla completa** abierta (las de `PANT`, que tapan todo), el candado ya no fija el `body`: deja la página donde estaba y le quita el scroll (`overflow:hidden` solo en `html`, clase `lk-oculto`; en el `body`, que mide el 100 % del alto, lo devolvía arriba). El scroll no cambia, así que Safari puede usar la foto de Progreso al deslizar. Las hojas que suben desde abajo, las confirmaciones y el recorrido siguen con el candado de T4c como hasta hoy (lo aprobado y visto en el iPhone de Wilmer). El candado elige el modo al cerrarse y no lo cambia hasta soltarse.
- **Lo que no arregla:** volver con el gesto desde una hoja que sube desde abajo, abierta con la página bajada, puede seguir mostrando el fondo vacío (misma causa). Wilmer no lo reportó; se mira en su iPhone.
- **No comprobado en iPhone.** En Chromium no existe el gesto ni la foto. Lo que sí se mide: con una pantalla completa abierta el scroll de la página no cambia y no se puede mover; al cerrarla, la página queda donde estaba; las hojas de abajo siguen con el `body` fijo.
- **Prueba (la escribe otro):** abrir el álbum desde «Tus logros» con Progreso bajado, a 320, 390 y 440 px, de día y de noche: `scrollY` igual antes, durante y después; con la rueda o el dedo la página de atrás no se mueve; al volver con `history.back()` Progreso queda a la misma altura (±1 px) y el `body` no queda fijo. Una hoja de abajo (por ejemplo «Ya pagué») sigue fijando el `body`. Falla con la v7.83.

### 6z.7 · v7.83.1 · La cajita del ahorro en Hoy lleva a Progreso
**Decisión de Wilmer** (tarjeta, 31 oct 02:05:31Z: «B: igual, pero lleva a Progreso»). La cajita «Ahorro de emergencia» de Hoy (`fundMini`) se queda como está (rótulo, saldo y meses de lo básico). Antes abría la pantalla «Entradas y salidas»; ahora, al tocarla, se pasa a Progreso y la página baja a la tarjeta del ahorro (`fundProg`), igual que la fila del ahorro en «Tu mes» de Tu plata (6z.1). Sin texto nuevo.
- **Prueba (la escribe otro):** en Hoy, tocar la cajita del ahorro deja la pestaña Progreso activa, ninguna hoja abierta, y la tarjeta del ahorro a la vista (su borde de arriba dentro de la pantalla) a 320, 390 y 440 px, de día y de noche; sin ahorro anotado, igual. Falla con la v7.83.
- **Hallado por la prueba (otro agente):** a 320×568 la tarjeta del ahorro mide unos 585 px, más que la pantalla; la app la centraba y su borde de arriba quedaba cortado (−15 px). Pasaba igual desde la fila del ahorro de «Tu mes» (6z.1). **Arreglo:** cuando lo que se busca no cabe en la pantalla (sin contar las pestañas), la página lo deja con el borde de arriba 8 px debajo del borde de la pantalla (medido con la posición de la tarjeta en la página, no con la de pantalla, que todavía trae el corrimiento de 6 px de la entrada), en vez de centrarlo. Vale para todos los accesos que bajan a una tarjeta.

### 6z.8 · v7.83.1 · Al pagar lo último del mes, Hoy no brinca ni el consejo tapa las pestañas (error)
**Lo vio Wilmer** (31 oct 01:52:25Z y video de 02:25:53Z: «la pantalla brinca», «en la parte de abajo va a intentar salir como una pantallita»). **Medido en Chromium** (datos de ejemplo, 440 px, noche, «Ya pagué» de Popular, BAC y Carro): con el último pago, «Tu próximo pago» pasa a «Todo lo de este mes está pagado» y la tarjeta baja de 376 a 246 px. En la transición de vistas (a) la tarjeta vieja se salía de su caja y su «Ya pagué» quedaba encima de lo de abajo mientras lo de abajo subía 131 px, y (b) la tarjeta «Un consejo, ya que hay espacio», que quedaba detrás de las pestañas, se dibujaba encima de ellas (las capas de la transición van sobre todo lo que no tiene nombre). **Arreglo:** (a) la caja de la tarjeta recorta lo que se sale (`::view-transition-group(vt-focus){overflow:clip}`): la tarjeta se encoge y lo de abajo sube con ella, parejo, en 0,25 s; (b) las pestañas tienen su propio nombre en la transición (`vt-tabs`) y quedan encima. Sin texto nuevo; lo de abajo sigue subiendo porque la tarjeta es más baja (no se cambia el tamaño de la tarjeta sin decisión de Wilmer).
- **Prueba (la escribe otro):** pagar los tres pagos del mes con «Ya pagué», a 390 y 440 px, de día y de noche, grabando cada cuadro: durante el último cambio, ningún cuadro muestra el consejo encima de la franja de las pestañas, y el botón «Ya pagué» viejo no aparece fuera del rectángulo de «Tu próximo pago». Falla con la v7.83.
- **No comprobado en iPhone.**

### 6z.9 · v7.83.1 · El aviso del pago no lo tapa el del logro (error)
**Medido en Chromium:** al anotar un pago que gana un logro, «Pago anotado. 15 horas a casa.» duraba un cuadro (~30 ms) y lo tapaba «Logro nuevo: …». El logro sale al dibujar la pantalla, que pasa justo después del aviso del pago. **Arreglo:** si hay un aviso a la vista, el del logro espera a que se vaya, como ya hacía al cerrar una hoja (E14). Sin texto nuevo.
- **Prueba (la escribe otro):** anotar un pago extra que gana «Primer pago extra»: el aviso del pago se ve al menos 2 s, y después sale el del logro. Falla con la v7.83.

### 6z.10 · v7.83.1 · La guía de quienes prueban, corta y con letra grande
**Decisión de Wilmer:** ponerla al día entera (tarjeta A, 31 oct 02:05:35Z); después (02:51:42Z) «instrucciones con texto grande y bastante directas… la gente usa TikTok», pensado con Fable; aprobó la versión corta tal cual (tarjeta A, 03:28:32Z). `app/guia.html` pasa a 7 tarjetas y unas 230 palabras, letra de 21 px: instalarla, empezar (o «Ver con datos de ejemplo»), «Armá tu plan», «Ya pagué» y «Anotar un pago extra», qué anotar, «Si ves PRO» («En la beta no se cobra nada, aunque la app diga "Precio en colones: por definir".») y tus datos. Arriba, la frase de U4 G1: «Tus números se quedan en tu teléfono. Solo sale lo que vos mandás.» Los nombres de botones salen literales de la app (revisor, 31 oct). **No comprobado en teléfono:** «abrila sin internet» y el texto del menú ⋮ de Chrome. Esto deja vieja la parte de U4 que hablaba de la guía larga (G2–G7).

## 6aa, v7.84 (31 oct) · El pago extra que se pasa de la deuda pasa lo que sobra a otra
**Decisión de Wilmer:** «Me gustaría que ofrezca pasar lo que sobra y si no, que lo reparta sola» (31 oct 01:54:25Z); «Quiero que sugiera a cual deuda pagarle» (04:30:44Z). Hoy, en «Anotar un pago extra», un monto mayor que el saldo de la deuda no se anota: sale `extra_over` («Anotá {balance} aquí y los otros {rest} en otra deuda») y hay que anotarlo dos veces. Textos de esta sección: mandados a Wilmer el 31 oct 04:32Z (y `extra_pass_n` ~05:40Z); **aprobados** el 31 oct 17:41:26Z («Sipi», respuesta a «¿El sí incluye también los del pago extra?»).

### 6aa.1 · Lo que cambia en la hoja (solo «Anotar un pago extra»; «Ya pagué» no cambia)
1. **Se pasa de la deuda** = el monto es mayor que el saldo de la deuda elegida más ₡0,50 (la misma tolerancia de hoy). Hasta ahí, todo como hoy.
2. Si se pasa y hay otra deuda a la que le puede llegar: el aviso `extra_over` se cambia por `extra_pass` «{name} debe {balance}. Te sugiero pasar los otros {rest} a {next}.», donde {next} es la deuda que tiene el campo (al abrir, la sugerida del punto 3); si lo que sobra alcanza para más de una, `extra_pass_n` «{name} debe {balance}. Te sugiero repartir los otros {rest} así: {parts}.», con cada parte como «{amount} a {name}» (`wi_part`) unidas con `list_and` (revisión de la matemática, 31 oct, C1). En letra normal, sin el rojo de los errores (el rojo queda para lo que no se anota). Aparece el campo `f_extra_rest` «¿A dónde va lo que sobra?» con las otras deudas, la sugerida ya elegida; se puede cambiar. Si la persona cambia «¿A qué deuda fue?», el campo vuelve a la sugerida de la deuda nueva, salvo que la persona ya haya elegido una en el campo y esa siga en la lista (revisión, B1). El botón dice `confirm_extra_pass` «Anotar y pasar lo que sobra». Si deja de pasarse, el campo se esconde y el botón vuelve a `confirm_extra`.
3. **La sugerida** = la primera, en el orden de `wiOrder()` (el de ¿Y si…? y de la sugerencia de arriba, 8d.2), que no sea la elegida y tenga saldo (`liveName`). Las opciones del campo van en ese mismo orden.
4. **Las cajitas** «Bajó la deuda» y «Horas a casa» muestran la suma de todas las partes.
5. **Si se pasa de todo lo que se puede pagar** (el monto es mayor que la suma de los saldos de la elegida y de las que ofrece el campo, más ₡0,50): no se anota. Con una sola deuda con saldo, el aviso de hoy `extra_over_one` «{name} debe {balance}.»; con más de una, `extra_over_all` «Tus deudas suman {total}. Anotá hasta esa cantidad.»

### 6aa.2 · Cómo se reparte (regla de cálculo: necesita el sí de Wilmer y la revisión de la matemática)
- Parte 1: a la elegida, su saldo entero.
- Parte 2: a la del campo, lo que sobra hasta su saldo.
- Si todavía sobra: a las demás, en el orden de `wiOrder()`, cada una hasta su saldo, hasta que no quede nada.
- Todas en céntimos (`cents`). Cada parte es un pago extra como los de hoy (`extra:true`, intereses 0, póliza 0, la misma fecha); si una parte deja menos de ₡1, la regla de 6y.2 (`cero`).
- Si después de pagar todas sobran ₡0,50 o menos, esos céntimos no se anotan (la misma tolerancia de una sola deuda). Una parte puede ser de céntimos (menos de ₡1) si eso es lo que sobra.
- Las partes llevan el mismo `grp` (un id nuevo). Las horas del aviso son las de todas las partes juntas.

### 6aa.3 · Lo que pasa después
- Aviso al guardar: con una parte, `pay_toast` como hoy; con dos o más, `pay_toast_n` «Pago anotado en {n} deudas. {hours} horas a casa.».
- «Deshacer el último pago» deshace todas las partes del mismo `grp` juntas; la pregunta dice el monto total. Cada saldo vuelve exacto (con su `cero`).
- Un pago repartido cuenta como **un** pago extra para los logros (`extraCount`) y no gana «Dos pagos el mismo día» (`s_double`) por sí solo.
- El historial de cada deuda muestra su parte como un pago extra, igual que hoy.
- El respaldo y los archivos aceptan `grp` (un id, como `debt`).
- Si cambia algo desde otro teléfono con la hoja abierta (revisor del código de v7.84, H2–H4; sin texto nuevo): si la deuda elegida ya quedó en ₡0, la hoja se cierra sin guardar, como cuando la quitaron (F6); una deuda en ₡0 nunca recibe una parte de ₡0; si quitaron la deuda de «¿A dónde va lo que sobra?», el botón no anota y la hoja se rehace con la sugerencia nueva; si ya no alcanza ni con todas, el aviso, el botón, el campo y las cajitas se rehacen juntos.
- Pendiente, decide Wilmer (revisor de pruebas de v7.84, hallazgo 2): con céntimos, una parte de ₡0,60 se muestra «₡1» y las partes mostradas pueden no sumar el {rest} mostrado. Lo que se guarda es exacto.
- Inglés: `extra_pass` «{name} owes {balance}. I suggest moving the other {rest} to {next}.»; `extra_pass_n` «{name} owes {balance}. I suggest splitting the other {rest} like this: {parts}.»; `f_extra_rest` «Where does the rest go?»; `confirm_extra_pass` «Save and move the rest»; `extra_over_all` «Your debts add up to {total}. Log up to that amount.»; `pay_toast_n` «Payment saved on {n} debts. {hours} hours home.».

### 6aa.4 · Prueba (la escribe otro, desde este texto)
Con tres deudas: cambiar la deuda en la hoja y ver que el campo trae la sugerida de la nueva; el monto justo al saldo (una parte, como hoy); ₡1,400 de más (dos partes, la sugerida elegida); de más que la sugerida (tres partes, en el orden del plan); otra deuda elegida en el campo; más que todo (no se anota, `extra_over_all`); una sola deuda (`extra_over_one`); «Deshacer» deja todos los saldos como estaban; el aviso con {n}; a 320 px el campo y el botón caben. Falla con la v7.83.1.

## 6ab, v7.84 (31 oct) · Lo que Wilmer vio en la v7.83.1
### 6ab.1 · Una sola raya sobre «Qué podés mover» (error)
**Lo vio Wilmer** (31 oct 07:53:26Z, captura: «Veo doble linea encima de qué podés mover»). En «Tu mes» de Tu plata, cuando no alcanza, la fila «Qué podés mover ›» tenía dos rayas seguidas: la de arriba de la caja de puertas (`.doors`) y la de arriba de la fila (`.card .door`), con 12 px de hueco entre las dos. Medido en Chromium: pasaba a 320, 390 y 440 px, de día y de noche, con y sin PRO. **Arreglo:** dentro de esa caja la fila no lleva raya ni margen arriba, como en la tarjeta de lo básico (`#bgCard`). Queda la raya de la caja. Sin texto nuevo.
- **Prueba (la escribe otro):** con «No alcanza», entre el final de la frase del ✓ (o del total) y el texto «Qué podés mover» hay una sola raya, a 320, 390 y 440 px, de día y de noche, con y sin PRO. Falla con la v7.83.1.

### 6ab.2 · «Recordármelos en el calendario» en la app instalada (error; en estudio)
**Lo vio Wilmer** (31 oct 07:53:26Z, video: «Los recordatorios no sirven»). En la app instalada, al tocar el botón se abre una ventana de Safari en blanco unos 6 s; el Calendario no se abre. Causa probable (no comprobada en iPhone): en iPhone el botón abre el archivo .ics como enlace `blob:` en una ventana nueva, y esa ventana no puede leer un archivo que solo existe dentro de la app. Antes de cambiar la app, Wilmer prueba en su iPhone una página aparte con varias formas sin servidor (`prueba-cal/calendario.html` en beta-prueba). Si ninguna sirve, la que queda pasa el archivo por el servidor: sus datos saldrían del teléfono, y eso lo decide Wilmer.
- **Primera vuelta (Wilmer, 31 oct 09:13Z, dos videos, en la app instalada):** ninguna forma abrió el Calendario. El enlace en ventana nueva queda en blanco, aun con un .ics de verdad del sitio servido como `text/calendar`: la ventana de Safari que se abre encima de la app instalada no se lo pasa al Calendario. Compartir el archivo no ofrece Calendario (sí «Guardar en Archivos»). Descargar, y abrir en la misma ventana (blob o el archivo del sitio), no hacen nada visible.
- **Segunda vuelta (publicada 31 oct ~09:40Z):** abrir la página en la app Safari con `x-safari-https://` (no es de Apple; según foros va y viene por versión de iOS) y el archivo dentro del `#` de la dirección, que no viaja al servidor; en Safari, tres formas (blob en la misma pestaña, `data:`, y el archivo del sitio como control). Si el esquema no funciona, un botón copia el enlace para pegarlo en Safari. `webcal://` solo como diagnóstico (suscribe, no importa).
- **Wilmer, 31 oct 16:14:35Z:** «Opcion 9 me encantó» (el 9 = suscribirse por `webcal://` a un .ics del sitio). Sin video del 9. Consecuencia: la lista de pagos tendría que vivir en el servidor, sin cifrar, en un enlace secreto (el Calendario la tiene que leer; con iCloud, Apple también). Es un cambio a «todo vive en el teléfono»: tarjeta a Wilmer 31 oct ~16:20Z (recomendada: nombre y fecha, sin montos; otras: solo fechas, con montos, nada en el servidor). Por comprobar en su iPhone: si «Quitar alertas» viene encendido al suscribirse (si sí, no suena nada). No se construye sin su respuesta.
- **Decisión de Wilmer (tarjeta, 31 oct 17:26:25Z): A, «Nombre y fecha, sin montos».** Diseño (v7.85; los textos esperan su sí; la prueba la escribe otro desde este texto):
  1. **Dónde:** solo en iPhone y iPad (instalada o en Safari). Android y computadora siguen bajando el archivo como hoy.
  2. **Primera vez:** el botón «Recordármelos en el calendario» abre una hoja corta: título `cal_ask_h`, texto `cal_ask`, botón `cal_ask_ok` y «Cancelar». Con «Agregar», la app crea un id al azar (32 hex) y una llave de escritura (64 hex), sube el calendario y abre `webcal://<sitio>/api/cal/<id>.ics`. El iPhone pregunta si te suscribís. Sin internet: aviso `cal_fail` y no se guarda nada. Como el iPhone puede negar abrir el Calendario después de esperar la red (revisor de v7.85, no comprobado), al terminar de subir el botón pasa a ser un enlace directo al mismo `webcal://`, con el mismo texto: si no se abrió solo, el segundo toque lo abre. Si la app se va al Calendario, al volver la hoja ya está cerrada. Si toca «Cancelar» mientras sube, se borra lo subido y no se abre nada.
  3. **Qué sube:** el mismo calendario de hoy (un evento por deuda con su regla mensual, cuotas que faltan, avisos 2 días antes y el mismo día, y el día de pago), con tres cambios: la descripción de cada deuda es `cal_desc` (sin monto); el calendario se llama «Homecoming» (`X-WR-CALNAME`); y lleva `REFRESH-INTERVAL` y `X-PUBLISHED-TTL` de 12 h (el iPhone puede no hacerles caso: no comprobado). Nunca un monto, un saldo, una tasa ni el salario.
  4. **Después:** cada vez que se guarda algo, si ya hay suscripción, la app arma el calendario otra vez y lo sube solo si cambió (se compara sin `DTSTAMP`), 3 s después del último cambio. Sin internet, lo intenta al volver a abrir la app. Debajo del botón, `cal_on_hint` en vez de `rem_hint`. Tocar el botón otra vez abre el mismo enlace en el toque y después lo pone al día (no crea otro; si el servidor ya no lo tiene, lo crea otra vez con el mismo enlace, dentro de la misma subida y solo si nadie lo borró en el camino; sin internet avisa `cal_fail`).
  5. **Lo que no se guarda en el respaldo ni en el archivo:** el id y la llave viven solo en ese teléfono (clave aparte de localStorage). Otro teléfono que toque el botón crea su propio calendario.
  6. **Quitarlo:** «Borrar todo» borra también el calendario del servidor (si no hay internet, lo intenta al volver). En Ajustes, mientras haya suscripción, una fila `cal_off` que lo borra del servidor con confirmación y avisa `cal_off_done`; sin internet avisa `cal_fail`, queda pendiente y se borra al volver (revisor de v7.85 H3). «Borrar todo» y quitarlo esperan la subida que esté en camino; un cambio durante una subida se sube al terminar (H2 y H4).
  7. **Servidor** (`servidor/calendario.mjs`, función `netlify/functions/cal.mjs` en `/api/cal/*`, misma tienda de Netlify Blobs que el respaldo, otra caja): `GET /api/cal/<id>.ics` devuelve el texto con `text/calendar; charset=utf-8`, `X-Robots-Tag: noindex`, `nosniff`; `PUT /api/cal/<id>` con `Authorization: Bearer <llave>` guarda (solo crea uno nuevo con `?nuevo=1`, que manda el primer «Agregar»; sin eso, a un id que no existe responde 404, para que una subida rezagada después de borrar no lo reviva; la primera vez queda la huella SHA-256 de la llave; después tiene que coincidir); `DELETE` igual. Solo acepta hasta 64 KB (en bytes), que empiece en `BEGIN:VCALENDAR`, termine en `END:VCALENDAR` y traiga al menos un `VEVENT`, sin CR ni LF sueltos dentro de una línea, sin más parámetro que `REFRESH-INTERVAL;VALUE=DURATION`, con `ACTION:DISPLAY` como única acción, y solo las propiedades que la app escribe (BEGIN, END, VERSION, PRODID, CALSCALE, METHOD, X-WR-CALNAME, REFRESH-INTERVAL, X-PUBLISHED-TTL, UID, DTSTAMP, DTSTART, DURATION, RRULE, SUMMARY, DESCRIPTION, ACTION, TRIGGER). Cualquier otra cosa: 400 y no guarda.
  8. **Lo que sabe Wilmer y queda dicho en `cal_ask`:** el nombre de cada deuda y su día quedan en nuestro servidor sin cifrar (también el día de pago y, en una compra a cuotas, hasta qué mes avisa: son fechas, no montos; revisor de v7.85 H5); quien tenga el enlace los ve; si su calendario está en iCloud, Apple también.
  9. **Por comprobar en iPhone:** si «Quitar alertas» viene encendido al suscribirse (si sí, va `cal_alerts` en la hoja del punto 2); cada cuánto el iPhone vuelve a leer el calendario; qué pasa al tocar el enlace otra vez con la suscripción ya hecha.
  - **Wilmer, 31 oct 17:40:42Z** «Y no puede vivir en netlify?» (sí: es Netlify Blobs, como el respaldo) y **17:41:06Z «Todo bien, no es PII y apruebo textos»: textos APROBADOS.** En inglés, «Borrar todo» va como “Erase everything” (el nombre del botón en EN).
  - **Wilmer, 31 oct 23:55:17Z: «Calendario, done»** (probado en su iPhone con la v7.85 en beta-prueba).
  - Textos nuevos (ES / EN): `cal_ask_h` «Tus pagos en el calendario» / «Your payments in your calendar»; `cal_ask` «Para que tu calendario se actualice solo, guardamos en nuestro servidor el nombre de cada deuda y el día que vence. Los montos no salen de tu teléfono. Quien tenga el enlace puede verlos. «Borrar todo» los borra.» / «So your calendar updates by itself, we keep the name of each debt and its due day on our server. Amounts never leave your phone. Anyone with the link can see them. “Erase everything” removes them.»; `cal_ask_ok` «Agregar a mi calendario» / «Add to my calendar»; `cal_desc` «Anotalo en Homecoming cuando lo hagás.» / «Record it in Homecoming when you do.»; `cal_on_hint` «Ya están en tu calendario. Si cambiás tus deudas, se actualizan solos.» / «They're in your calendar. If you change your debts, they update by themselves.»; `cal_fail` «No se pudo conectar. Probá otra vez con internet.» / «Couldn't connect. Try again with internet.»; `cal_off` «Quitar los recordatorios del servidor» / «Remove the reminders from the server»; `cal_off_done` «Listo. Quitá también el calendario «Homecoming» en Ajustes del iPhone.» / «Done. Also remove the “Homecoming” calendar in your iPhone Settings.»; y, si hace falta (punto 9), `cal_alerts` «Si te pregunta, dejá apagado «Quitar alertas». Si no, no te avisa.» / «If it asks, leave "Remove Alerts" off. Otherwise it won't remind you.».

## 6ad, v7.87 (borrador, 31 oct) · Anotar gastos y ver cuánto te queda pasan a gratis

**Decisión de Wilmer** (tarjeta del hilo de Tricount, 31 oct, 22:23:34Z, opción A, `cmsg_0133ZathTTJuAGqCPyYETvPGJPHyovBDJSpH6t3cbLT5Az`): «Sí, gratis; PRO lo demás». Lo que decía la opción: «Anotar gastos queda gratis. El PRO es el presupuesto por grupo, el respaldo automático, varios teléfonos y la pareja. US$4,99 y US$29,99.». Informe: `docs/investigacion/2026-10-31/tricount/INFORME.md` de `claude/investigacion-finerd` (4a7e667f), sección 5. Después, a las 22:23:45Z: «Y pensemos luego en como fortalecer el pro» (fila aparte en la lista de pendientes, no va en esta versión).

**Estado (1 nov):** 6ad.4 contestado y la cuenta revisada en xhigh (00:04Z) con la quincena decidida (00:17:46Z). Se construye en `proto/v787`. Los textos de 6ad.5 los aprueba Wilmer con las fotos de lo construido, antes de subir. No sube a beta-prueba hasta que Wilmer pruebe la v7.86 o diga «seguí» (salvaguarda 5). El emoji de los grupos (6ac) es otro borrador, en `/mnt/project-files/app/emoji-grupos/propuesta.md`; todavía no está en este spec.

### 6ad.1 · Qué es gratis y qué es PRO
- **Gratis, para todos:** anotar un gasto a mano, «Pegar lo del banco» (antes era idea del PRO, `docs/PRO-IDEAS.md`; la tarjeta no lo nombra en el PRO, así que pasa a gratis), la hoja de un gasto, quitarlo, la lista de lo anotado y la tarjeta «Lo básico hasta tu día de pago» con un solo número y una sola barra. Lo anotado en «Otros» y lo que te pasás de lo básico bajan «Lo que te queda», «Por día», Hoy y «Tu mes» (6ad.2).
- **PRO:** repartir lo básico en 5 grupos con su monto, su color (y su emoji, 6ac), sus cajitas y sus barritas; el respaldo automático; varios teléfonos; la pareja. El respaldo, los teléfonos y la pareja siguen escondidos en la beta (`HC_RESPALDO`); no cambian aquí.
- **Precio** (de la opción que eligió Wilmer): US$4,99 al mes y US$29,99 al año. En la beta no se cobra (CLAUDE.md). «Activar el PRO» sigue siendo un botón que lo prende y lo apaga. El texto del precio va en 6ad.5.
- **La quincena es gratis** (6ad.4, pregunta 1): las cajitas «Primera» y «Segunda», su hoja y la pregunta «¿Cada cuánto te pagan?» de la hoja del salario, para todos.

### 6ad.2 · La cuenta sin grupos (cambia B0, B1d y B9 de 6u.2)
Es la cuenta de B5 a B7 con **un solo grupo del tamaño de lo básico**. No hay fórmula nueva; cambia cuándo se aplica.
- **Hay tarjeta** cuando `inc > 0` y `ess > 0`, con el PRO prendido o apagado. Sin salario o sin lo básico, como B1b: no hay tarjeta y nada resta (`G = 0`).
- **Con el PRO prendido y grupos válidos (B0):** todo igual a 6u (B6 y B7 con los 5 grupos).
- **En cualquier otro caso con tarjeta** (PRO apagado, o PRO prendido sin grupos válidos):
  - `M = ess`.
  - `Sg = Σ a` de los gastos del período con `k` en uno de los 5 grupos. `O = Σ a` de los de «Otros».
  - Número grande: `X = M − Sg`. Con `X < 0`, «−{−X}» y «te pasaste de {M}».
  - Barra grande, azul: `Sg ÷ M`, de 0 a 100 %.
  - `G = máx(0, Sg − M) + O`. «Lo que te queda» es `free − G`, en Tu plata, en Hoy y en «Por día», como en B7.
  - «Tu mes» suma la fila `−{G}` con el nombre de B7 («Otros», «Lo que te pasaste» u «Otros y lo que te pasaste»).
- **La quincena de hoy (B9)** usa la misma regla: `Gh = máx(0, Sgh − eh) + Oh` siempre que haya tarjeta y quincena, con grupos o sin ellos. **Ojo (Revisión xhigh, 1 nov 00:04Z, C1):** con esta regla las dos cajitas de la quincena **no siempre suman «Lo que te queda»**. La quincena cuenta desde el 1 o el 16 y compara con la mitad de lo básico (`eh`, N7); «Lo que te queda» cuenta desde el día de pago (`L`, B4) y compara con todo lo básico. No cuadran cuando hay gastos entre `L` y el 1 o el 16, o cuando una mitad se pasa de `eh` sin que el período se pase de `M` (13 de 72 casos en la sonda de Revisión). Ya pasaba en la v7.80 con el PRO; con 6ad llega a todos. **DECIDIDO (Wilmer, tarjeta 1 nov 00:17:46Z: «Sí, que sumen siempre igual»):** la cajita de la quincena de hoy resta el mismo `G` que «Lo que te queda»: `qh' = qh − G` (no `Gh`). Así `q1 + q2 − G = free − G` siempre. Esto reemplaza la resta de `Gh` de B9 y la regla de N7 (contar desde el 1 o el 16 y comparar con `eh`); la otra cajita no cambia. Se pierde el aviso «te pasaste de la mitad de lo básico en esta mitad». La frase de la quincena («Esta quincena no alcanza por …») sale con el número nuevo. Es regla de cálculo: la construcción pasa otra vez por Revisión xhigh.
- **La frase de la quincena desde el 16 (cambia N9 y N10 de 6q.3 solo para la segunda quincena; decisión de Wilmer, tarjeta 1 nov 10:11:41Z: «A: usar la cajita»).** Revisor 1 (1 nov 07:50Z) vio que desde el 16, con `G > 0`, «Pasá ₡X de la otra quincena» usaba `q1` y `q2` del plan mientras la cajita dice `q2' = q2 − G`; si la persona pasaba lo que decía la frase, la segunda seguía en negativo (foto `/mnt/project-files/app/v787-fotos/1-desde-el-16-frase-y-cajita.png`: «Segunda −₡650,000» y «Pasá ₡350,000»). Regla nueva, del 16 al fin de mes:
  - «Pasá…» se calcula con los números de las cajitas, `q1` y `q2'`, con la misma regla de N9 (**desde la nota E, con `q1'` y `q2'` repartidos por fecha: ver el punto siguiente**): si `q2' < 0` y `q1 ≥ −q2'`, «Pasá {−q2'}»; si `q1 < 0` y `q2' ≥ −q1`, «Pasá {−q1}»; si no, no hay «Pasá».
  - «Esta quincena no alcanza…» (N10) no sale del 16 al fin de mes. Si no hay «Pasá», es porque `q1 + q2' < 0`, y arriba ya dice «No alcanza por».
  - Del 1 al 15 no cambia nada: la frase sigue con `q1'` y `q2` (y «Esta quincena no alcanza…» como hoy). *(Cambia en 6an.5 y 6an.6.)*
  - Ejemplo (el de la foto): plan con `a1` ₡1,000,000; `q1` ₡600,000, `q2` −₡350,000, ₡300,000 en «Otros» → `G` ₡300,000, `q2'` −₡650,000. `q1 < 650,000` → sin frase; arriba, «No alcanza por ₡50,000». Con la tele en ₡100,000 anotada el 20 o después (con la nota E, si es antes del 16 resta de la primera: ver el ejemplo del punto siguiente): `q2'` −₡450,000, `q1 ≥ 450,000` → «Pasá ₡450,000 de la otra quincena» y las dos cajitas quedan en ₡150,000 y ₡0 si la persona lo hace.
  - Sin texto nuevo. Pasa por Revisión xhigh (regla de cálculo) y la prueba la escribe otro agente: falla con la v7.87 de 6bb544dd.
- **Desde el 16, `G` se reparte por la fecha de cada gasto (nota E de Revisión, 1 nov; decisión de Wilmer: tarjeta 11:14:09Z «Arreglarlo ahora», 11:14:36Z «Démosle después si es así» y 11:16:56Z «Arreglalo ok»).** Con la regla de arriba, desde el 16 todo `G` salía de la segunda cajita, también lo gastado antes del 16; entonces «Pasá» pedía mover plata de la primera a la segunda aunque la que gastó de más fue la primera (informe `revision/v787-frase-quincena-16-revision-2026-11-01.md` §6 E). Regla:
  - `G1` = `G` de B7 contado solo con los gastos del período (B4) con fecha hasta el 15 de este mes: `G1 = máx(0, Sg1 − M) + O1`, con `Sg1` y `O1` sumados de `L` a `mín(hoy, día 15 de este mes)`. Si el último día de pago `L` es después del 15 de este mes, `G1 = 0`. Con el día de pago a mitad de mes, `G1` también trae los gastos del mes pasado que están en el período (ej.: pago el 24, hoy 20 oct, ₡350,000 de «Otros» el 26 de setiembre → salen en «Del 1 al 15»; nota N1 de Revisión). `G2 = G − G1` (nunca es negativo: lo que se pasa de `M` solo crece con más gastos).
  - Las cajitas: `q1' = q1 − G1` y `q2' = q2 − G2`. Del 1 al 15, `G1 = G` y `G2 = 0`: es lo de hoy, no cambia nada. Desde el 16, la cajita «Primera» muestra `q1'` (antes `q1`) y «Segunda» `q2'`. Siguen sumando igual: `q1' + q2' = q1 + q2 − G` (decisión de las 00:17:46Z).
  - La frase desde el 16: «Pasá…» con `q1'` y `q2'` y la regla de N9: si `q2' < 0` y `q1' ≥ −q2'`, «Pasá {−q2'}»; si `q1' < 0` y `q2' ≥ −q1'`, «Pasá {−q1'}»; si no, nada. «Esta quincena no alcanza…» sigue sin salir desde el 16.
  - La hoja de la quincena: cada quincena trae su fila de `G` («Otros», «Lo que te pasaste» u «Otros y lo que te pasaste», con el nombre de B7 calculado con su parte) solo si es más de 0, y «Te queda» con `q1'` o `q2'`. Del 1 al 15, como hoy (solo la primera).
  - Ejemplo (el de la nota E): 16 oct, día de pago el 30; `q1` ₡250,000, `q2` ₡218,150; ₡372,000 en «Otros», todos antes del 16. `G1` ₡372,000, `G2` ₡0 → «Primera» −₡122,000, «Segunda» ₡218,150 y «Pasá ₡122,000 de la otra quincena» (antes: «Segunda» −₡153,850 y «Pasá ₡153,850»). Si la persona lo hace: ₡0 y ₡96,150, que es lo que de verdad le queda.
  - Ejemplo con gastos de las dos quincenas: el de la foto (`q1` ₡600,000, `q2` −₡350,000), ₡100,000 en «Otros» el 10 y nada después: `G1` ₡100,000 → «Primera» ₡500,000, «Segunda» −₡350,000, «Pasá ₡350,000». Si además hay ₡200,000 en «Otros» el 20: `G2` ₡200,000 → «Segunda» −₡550,000 y sin frase (₡500,000 no alcanza); arriba, «No alcanza por ₡50,000».
  - Sin texto nuevo. Regla de cálculo: Revisión xhigh y prueba de otro agente; falla con la v7.87 de 2883cd89 (la regla de arriba).
- **Invariante:** con los 5 grupos válidos, `Σ a_i = ess` (B0) y `G` usa el `Sg` total (un grupo pasado no cuenta aparte). Por eso prender o apagar el PRO no cambia «Lo que te queda» ni la quincena; solo cambia si la tarjeta se ve por grupos.
- **El período** es el de B4: cuenta un gasto si `L ≤ d ≤ hoy`.
- **Lo que devuelve `bgState()`** (para la prueba): `on` = el PRO prendido; `ok` = el PRO prendido y grupos válidos (B0), igual que hoy; `card` (nuevo) = `inc > 0` y `ess > 0`; `M` = `Σ a_i` con `ok`, si no `ess`; `Sg`, `O` y `X = M − Sg` siempre; `G = máx(0, Sg − M) + O` con `card`, si no 0.
- **Caso:** lo básico ₡800,000; `free` ₡250,000; en el período, ₡520,900 en los 5 grupos y ₡0 en «Otros» → tarjeta «₡279,100 · te quedan de ₡800,000», `G` = 0 y «Lo que te queda» ₡250,000. Con una tele de ₡300,000 en «Otros»: `G` = ₡300,000 y «No alcanza por ₡50,000», igual que el caso de B7. Con Casa en ₡600,000 de ₡500,000 y Comida en ₡100,000 de ₡300,000: `Sg` ₡700,000, `G` = 0, con grupos o sin ellos.

### 6ad.3 · Lo que cambia en pantalla
- **Tu plata, sin grupos** (PRO apagado, o prendido sin grupos): la tarjeta «Lo básico hasta tu día de pago» con el número y la barra azul de 6ad.2. Debajo de la barra, la fila **«Lo que anotaste · {Sg + O} ›»**, solo si hay algo anotado en el período. Abre la lista de todo lo anotado en el período, del más nuevo al más viejo (como 6u.4 2); cada fila abre la hoja del gasto, donde se cambia el grupo o se quita. Debajo de la tarjeta, «Pegar lo del banco».
- **PRO prendido sin grupos:** además, la puerta «Repartí lo básico en grupos ›». La tarjeta ya no sale vacía (cambia 80-Q6).
- **PRO prendido con grupos:** igual a 6u.
- **Al final de Tu plata:** «Anotar a mano ›» sale siempre que haya tarjeta (hoy, solo con el PRO). Debajo, la fila del PRO: apagado, «[PRO] Presupuesto por grupo ›» (6ad.5); prendido, «Presupuesto PRO · Activo ›».
- **La hoja del PRO** dice lo que trae el PRO y el precio (6ad.5).
- **La frase del ✓ debajo del total de «Tu mes»** (`mn_o_hint`, 70-Q1) y los consejos de Tu plata (`pp_ct_mn1_b` y `ct_mn2p_b`) dependen de que haya tarjeta, no del PRO. Cambian juntos.
- **No cambia:** la puerta de «Lo básico» (en «Tu mes», en «Qué podés mover», en los próximos pasos y con lo básico en 0). Con el PRO prendido lleva a la tarjeta; sin el PRO abre la hoja corta de lo básico (`shEss`: el título «Lo básico», el campo y «Guardar»; corrección 1 nov: esa hoja no trae «Cambiar», el «Cambiar» está en la hoja del salario). En esa hoja, la puerta de abajo dice el texto nuevo de `pf_row` y abre la hoja del PRO (sin el PRO) o la tarjeta (con el PRO).
- **«Cuánto va a cada grupo»** (`shBgSplit`) y prender o apagar el PRO (`pfToggle`) no cambian.
- **La hoja de la quincena** (`shQuin`): en la cajita de la mitad de hoy, la fila de lo gastado muestra `G` (el mismo de «Lo que te queda») con el nombre de B7 («Otros», «Lo que te pasaste» u «Otros y lo que te pasaste»), sin la línea chica «desde el 1» / «desde el 16», y solo si `G > 0` (como la fila de «Tu mes»). Sin texto nuevo.
- **La quincena:** si es gratis (6ad.4, 1 A), la hoja del salario pregunta «¿Cada cuánto te pagan?» a todos (hoy, solo con el PRO); sin el PRO hoy dice «Si te pagan por quincena, sumá las dos.». Si sigue en el PRO (1 B), no cambia.

### 6ad.4 · Preguntas para Wilmer (en tarjeta)
1. **DECIDIDO: A, gratis** (Wilmer, tarjeta, 31 oct 23:48:58Z: «Gratis»). **La quincena** (las cajitas «Primera» y «Segunda», su hoja y la pregunta de la hoja del salario). **A, gratis (recomendada):** es «ver cuánto te queda» para quien cobra por quincena, y la opción que eligió no la nombra en el PRO. **B, se queda en el PRO.**
2. **DECIDIDO: A** (Wilmer, tarjeta, 31 oct 23:48:53Z: «Va a 'Otros', como hoy»). **Un gasto sin grupo** (hoy va a «Otros»; con el PRO apagado, «Otros» baja «Lo que te queda» de una vez). **A, como hoy (recomendada):** la hoja ya lo dice («Si no elegís grupo, va a "Otros"»), y equivocarse hacia «te queda menos» es más seguro en una app de deudas. **B, sin el PRO, hay que elegir grupo para guardar:** un toque más, pero ningún gasto cae en «Otros» sin querer.

**Versión:** la v7.86 salió con 6af (los emojis esperan la forma que elija Wilmer); la v7.87 trae esto.

### 6ad.5 · Textos que cambian (regla 7; Wilmer los aprueba con las fotos de lo construido)
| Clave | Hoy | Propuesto ES | Propuesto EN |
|---|---|---|---|
| `pf_row` (fila del PRO apagado y puerta de `shEss`) | Anotá lo que gastás | Presupuesto por grupo | Budget by group |
| `pp_off_1` | Anotá lo que gastás y mirá cuánto te queda en cada grupo. | Repartí lo básico en grupos y mirá cuánto te queda en cada uno. | Split your basics into groups and see what's left in each. |
| `pp_off_price` | Precio en colones: por definir | US$4,99 al mes o US$29,99 al año. En la beta es gratis. | US$4.99 a month or US$29.99 a year. Free during the beta. |
| `bg_all_row` (nueva) | — | Lo que anotaste | What you logged |
| `pp_off_t` | Presupuesto PRO | (igual) | (igual) |

**Aprobados por Wilmer con las fotos de lo construido** (tarjeta 1 nov 10:11:42Z: «Textos sí»; fotos 4, 5 y 8 en `/mnt/project-files/app/v787-fotos/`).

El resto (la tarjeta, «Pegar lo del banco», «Anotar a mano», la hoja de un gasto) no cambia. Si al construir sale otra frase que habla del PRO como «anotar», se agrega aquí antes de construirla.

### 6ad.6 · Decisiones de quien construye (Wilmer las puede cambiar)
- Sin el PRO, la hoja de un gasto sigue pidiendo el grupo (los 5 y «Otros»). Si la persona prende el PRO después, lo anotado ya cae en su grupo.
- Apagar el PRO no borra los grupos ni los gastos: la tarjeta pasa a un solo número y vuelve a las cajitas al prenderlo.
- Cargar un ejemplo deja los nombres y colores de los grupos con montos en 0 (B1c), con el PRO prendido o apagado (hoy, sin el PRO, los borra).
- Los gastos siguen en `S.pro.g` y siguen fuera del respaldo cifrado y del CSV (6q.1).
- **Para quien construya (Revisión N1):** hay 10 puertas que cambian juntas (tabla N1 del informe `revision/v787-pro-gratis-invariante-revision-2026-11-01.md`): `bgState`, `proQuin` (dos), «Tu mes», `proQA`, la hoja del salario, `pfQDirty` y `pfQSave`, la tarjeta, los consejos y `pfDoors`. Sin `S.pro` (quien nunca abrió el PRO), `proQuin`, `pfQDirty` y `pfQSave` no pueden leer `P.q`: usan `proS()` o una guarda; si no, Tu plata y Hoy se caen. La prueba incluye un estado sin `S.pro`.

### 6ad.7 · Qué cambia para quien ya usa la app (beta-prueba)
- **PRO prendido con grupos** (Wilmer): la cuenta no cambia. Cambian el texto y el precio de la hoja del PRO.
- **PRO prendido sin grupos:** la tarjeta ya no sale vacía, aparece «Lo que anotaste ›», y lo que pegaste en «Otros» o lo que te pasaste empieza a restar: ese día «Lo que te queda» y la quincena pueden bajar.
- **PRO apagado con la quincena prendida de antes:** `pfToggle` solo apaga `on`, así que `S.pro.q.on` sigue en `true` y las cajitas de la quincena vuelven a salir el día de la actualización (Revisión, N2).
- **PRO apagado:** aparecen la tarjeta, «Lo que anotaste ›», «Pegar lo del banco» y «Anotar a mano»; la fila del PRO dice «Presupuesto por grupo»; la frase del ✓ sale debajo del total de «Tu mes»; con gastos en «Otros» o pasados, sale la fila `−{G}` en «Tu mes». Si alguien anotó gastos con el PRO y después lo apagó, vuelven a contar en el período.

### 6ad.8 · Cómo se prueba (la prueba la escribe otro agente desde este texto, sin ver el código)
- Con el PRO apagado: anotar a mano y pegar suben «Lo que anotaste» (el número grande es `X = M − Sg`, así que solo baja con un gasto de un grupo; lo pegado va a «Otros» y no lo mueve; corrección 1 nov, prueba de otro agente); con «Otros» o pasándose, bajan «Lo que te queda», «Por día», Hoy, «Tu mes» y la quincena, con los números de 6ad.2. «Lo que anotaste ›» lleva a cada gasto y se puede quitar.
- El invariante de 6ad.2, con entradas al azar: con los mismos gastos, «Lo que te queda» y la quincena son iguales con el PRO prendido (con grupos válidos) y apagado. Se compara **antes** de tocar «Guardar» en «Cuánto va a cada grupo» (guardar cambia lo básico, B8; Revisión N3).
- Con quincena y tarjeta, las dos cajitas suman siempre «Lo que te queda» (±₡0,50), con el PRO prendido o apagado, también con gastos entre el día de pago y el 1 o el 16 y con una mitad pasada de la mitad de lo básico (los casos de C1 de Revisión: 31 oct con pago el 31, 16 oct con pago el 30, 15 oct con pago el 24). La cajita de hoy es `qh − G` (6ad.2, decidido 1 nov 00:17:46Z).
- `bgState()` devuelve lo de 6ad.2 en los cuatro casos (PRO sí o no, grupos sí o no) y con `inc = 0` o `ess = 0`.
- PRO prendido sin grupos: la tarjeta de 6ad.2 con «Repartí…».
- La puerta de «Lo básico» sin el PRO sigue abriendo la hoja corta de lo básico (título, campo y «Guardar»).
- Los casos de 6ad.7.
- Galería de estados a 440, de día y de noche (salvaguarda 4): PRO prendido y apagado, con y sin grupos, «No alcanza», sin datos.
- La prueba tiene que fallar con la v7.86.
- **Pruebas viejas que dicen lo contrario y cambian a propósito** (se ponen al día en el mismo commit, citando 6ad): `pruebas/v780/c01-contrato.py` (línea ~39), `pruebas/v780/c06-dos-numeros.py` (~40, 176, 228), `pruebas/v770/t70-r05.py` (~90), `pruebas/v770/pro_ref.py` (~265–305) `pruebas/v770/t70-r10b.py` (~59, «B1d aplicado a B9»); además (Revisión de lo construido, 1 nov, §2) `pruebas/v780/` c02-modelo-500, c07-llegan, c08-pantalla, c10-quincena, c11-hojas (el clic va a la puerta `[data-action="bg-split"]`, porque el centro de la tarjeta B0 ahora es el número), c12-textos y c13-sin-tarjeta, y `pruebas/v770/` t70-r10, t70-r14, t70-c01, t70-c04 y t70-q1. 6u.6 («con `ok` falso, `G = 0`») queda reemplazado por 6ad.2.

## 6ae, v7.86 (1 nov) · Al volver con el gesto del iPhone, la pantalla no brinca (error; no comprobado en iPhone)
**SACADO DE LA v7.86 (1 nov ~01:15Z): la causa de abajo es falsa para iOS 18 o más.** El revisor 1 (Fable, high, 01:10Z) encontró que Safari 18 sí manda `hasUAVisualTransition` al volver con el gesto: MDN browser-compat-data (`api/PopStateEvent.json`: Safari 18, Safari iOS igual; comprobado por App) y el blog de WebKit de Safari 18.0. Con un iPhone al día, la v7.85 ya cerraba sin animar con el gesto, así que el arreglo no cambiaba lo que vio Wilmer y solo le quitaba la animación al botón atrás de Safari. El código (7dcca9ff) y su prueba (06c2fc4b) se sacaron. La causa del brinco sigue sin saberse; hace falta medirla en el iPhone de Wilmer. El texto de abajo queda como registro del error (diagnosticar por hipótesis).

**Lo vio Wilmer** (31 oct 23:53:16Z, video: «Por qué brinca?»). Volvió con el gesto del borde desde una pantalla completa del PRO («Repartí lo básico en grupos»). iOS hizo su animación de volver y, al soltar, la pantalla que se iba apareció otra vez un momento y se fue de nuevo; después la página de atrás terminó de aparecer.

**Causa probable (leída en el código y medida en Chromium con la marca de un iPhone; no medida en un iPhone):** el atrás del navegador llega a la app como `popstate`. La app cierra la pantalla con su propia animación (6v.2: la pantalla sale hacia la derecha en unos 0,34 s), salvo cuando el navegador avisa que ya animó (`hasUAVisualTransition`, 6v.2). Safari no da ese aviso. Entonces, después del gesto, la app volvía a dibujar la pantalla que ya se había ido y la sacaba otra vez hacia la derecha. Medido en Chromium: con la v7.85, al hacer `history.back()` desde «Cuánto va a cada grupo», la hoja pasa de 0 a 440 px en unos 20 cuadros.

**Arreglo:** en el iPhone (la misma regla que usa el calendario: «iPhone», «iPad» o «iPod» en la marca del navegador, o un Mac con pantalla táctil), todo atrás del navegador cierra sin animar, igual que cuando el navegador avisa con `hasUAVisualTransition`. Vale para el gesto del borde y para el botón atrás de Safari. El botón «‹ Atrás» de la app no pasa por el atrás del navegador y sigue animando igual. En Android y en la compu no cambia nada. Sin texto nuevo. La página de atrás queda a la misma altura, como hoy.
- **Lo que no cambia:** con el botón atrás de Safari (sin el gesto) la pantalla ya no se desliza: se va de una vez. No hay manera de distinguir el botón del gesto desde la página.
- **No comprobado en iPhone.** Aquí no hay motor de Safari (WebKit). Wilmer lo mira en su iPhone con el mismo recorrido del video.
- **Prueba (la escribe otro):** con la marca de un iPhone (user agent de Safari en iOS), abrir una pantalla completa (por ejemplo «Cuánto va a cada grupo» con el PRO prendido, o «Pagos de este mes») con la página bajada, y volver con `history.back()`: desde el primer cuadro después del atrás, la pantalla ya está fuera de la vista (no hay ningún cuadro con la pantalla a medio salir ni una foto `.scr-copy` animando), y la página de atrás queda a la misma altura (±1 px). Lo mismo con una pantalla sobre otra pantalla (vuelve a la de abajo sin animar). Con la marca de Chrome en Android, la pantalla sigue saliendo con su animación (hay cuadros a medio salir). Con la marca del iPhone, el botón «‹ Atrás» de la app sigue animando. A 320, 390 y 440 px, de día y de noche. Falla con la v7.85.

## 6af, v7.86 (1 nov) · Las pantallas completas, sin el dibujo de arriba
**Decisión de Wilmer** (31 oct 23:54:14Z, captura: «Se ve raro ese espacio arriba quitamos la imagen o que hacemos?»; tarjeta 1 nov 00:17:34Z: «A: quitar el dibujo»). Desde la v7.81 (6v.2) el título de una pantalla completa va en la barra de arriba, y el dibujo pequeño (`.card-art`) quedaba solo a la derecha, con un hueco a su izquierda.
- **Cambia:** en toda pantalla completa (`#sheet.full`, las de `PANT`), el dibujo de arriba no se muestra. Lo primero de la pantalla sube al lugar del dibujo. Es lo que se vio en la foto A (`/mnt/project-files/app/hueco-arriba/`).
- **Pantallas con dibujo arriba que cambian:** «Pagos de este mes» (calendario), «Tus cuotas» (tarjetas), «Debés en total» (tendedero), «Entradas y salidas» del ahorro (chanchito), ¿Y si…? (sombrilla), Ajustes cuando se abre como pantalla completa (llave; desde Armá tu plan), y cualquier otra de `PANT` que abra con `.card-art`. «Debés en total» es la fila; la pantalla se titula «Lo que debés, deuda por deuda».
- **La página Ajustes de siempre** (la de `#view`, `.set-scr`, 6l T4d) no es una pantalla completa: su título va en la página, al lado del dibujo, sin hueco (medido: a 24 px o menos del «‹ Atrás»). Se queda con su dibujo (hallado por la prueba de otro agente, 1 nov).
- **No cambia:** las hojas que suben desde abajo (sin `.full`) y las tarjetas de las pestañas (Hoy, Tu plata, Progreso) siguen con su dibujo. El título largo que no cabe en la barra (81-Q6) se sigue viendo debajo de la barra. Sin texto nuevo; ningún dibujo se borra del código.
- **Pruebas viejas que cambian a propósito:** `pruebas/v7662/k21-arte-chico-nuevo.py`, `k22-calendario-noche.py` y `pruebas/v763/p14.py` (P14: su control pedía dibujo en 6 hojas; ahora las pantallas completas cuentan aparte, sin dibujo, y el control pide 3 hojas de abajo con dibujo; hoy hay 4) pedían que el dibujo de «Lo que debés, deuda por deuda», la hoja de una deuda, «Tus cuotas» y «Pagos de este mes» se viera; ahora piden que no se vea en pantalla completa y siguen revisando que el archivo sea el aprobado.
- **Prueba (la escribe otro):** a 320, 390 y 440 px, de día y de noche: en cada pantalla completa que abre con dibujo, el dibujo no ocupa lugar (alto 0 o `display:none`) y lo primero visible de la pantalla empieza a 24 px o menos debajo de la barra; en dos hojas de abajo con dibujo (por ejemplo «Anotar un pago extra» y la hoja de lo básico) el dibujo sigue visible. Falla con la v7.85.

## 6ag, v7.88 (1 nov) · La hoja del PRO dice qué trae, con un ejemplo
**Pedido de Wilmer** (1 nov 10:12:24Z: «en lo del pro, no hay como que ponerle a la gente como qué es lo que van a obtener, en vez de solo decirle como quiere activarlo o no»; 10:12:58Z «Dale» a ver opciones con fotos). **Decisión** (tarjeta 1 nov 11:13:56Z: «P2: un ejemplo»; fotos en `/mnt/project-files/app/pro-hoja/` y página https://claude.ai/artifact/88qM3PE2pM6PoDVqjG7cFw).
- **Cambia:** la hoja del PRO (`shPro`, la pantalla «Presupuesto PRO», 6q.4 3) lleva, entre la frase `pp_off_1` y el precio:
  1. la etiqueta chica **«Un ejemplo»** (`pp_ex_t`, como las otras `.eyebrow`);
  2. dos cajitas de ejemplo, lado a lado, iguales a las de la tarjeta «Lo básico hasta tu día de pago» (6u, `bgCaj`): **Casa** (color de Casa, dorado) con `money(100000)`, debajo «de {money(300000)}» (`bg_de`) y la barrita llena al 66,7 % (₡200,000 gastados de ₡300,000); **Gustitos** (color de Gustitos, violeta) con «−{money(8900)}», debajo **«te pasaste»** (`bg_over`, en negrita) y la barrita llena con rayas (la de pasarse);
  3. la frase **«Son 5 grupos: Casa, Comida, Pasajes o gasolina, Familia y salud, y Gustitos.»** (`pp_ex_n`).
- **Forma:** como toda pareja de cajitas (6m.2), lado a lado desde 360 px y una debajo de la otra por debajo de 360 (a 320 van en columna, del mismo ancho y alto). En la hoja tienen el fondo celeste de las cajitas en hojas (6m.2 c, `--accent-soft`), como en la foto P2; lo demás (punto, nombre, monto, «de …», barrita) es igual a la tarjeta.
- **Las cajitas de ejemplo no se tocan:** no son botones, no llevan la flechita «›», no abren nada y no se enfocan con el teclado. El lector de pantalla las lee como texto, después de «Un ejemplo».
- **Los nombres y colores del ejemplo son los de fábrica** (`g_casa`, `pf_g_gus`, dorado y violeta), aunque la persona haya cambiado el nombre o el color de sus grupos: es un ejemplo, no sus datos. La hoja no lee los gastos ni los grupos de la persona.
- **La moneda:** con ₡ (o sin moneda guardada, que la app muestra como ₡), los montos de arriba. Con otra moneda (`$`, `€`, `£`, `MX$`), los mismos divididos entre 500: `money(200)`, «de {money(600)}» y «−{money(18)}» (₡100,000 en dólares sería un número absurdo). Decisión de quien construye; Wilmer la puede cambiar.
- **Igual con el PRO prendido y apagado:** la hoja es la misma; solo cambia el botón («Activar el PRO» o «Apagar el PRO»), como hoy.
- **No cambia:** el sello de 72, el título, `pp_off_1`, el precio, los botones, que es pantalla completa (`k:'pro'`), y el resto de la app. Nada de la cuenta cambia.

### 6ag.1 · Textos nuevos (regla 7; Wilmer los vio en la foto de P2 y eligió P2)
| Clave | ES | EN |
|---|---|---|
| `pp_ex_t` | Un ejemplo | An example |
| `pp_ex_n` | Son 5 grupos: Casa, Comida, Pasajes o gasolina, Familia y salud, y Gustitos. | There are 5 groups: Home, Food, Bus fares or gas, Family and health, and Little treats. |

Los nombres de los grupos en `pp_ex_n` son los mismos de `g_casa`, `pf_g_com`, `pf_g_pas`, `g_familia` y `pf_g_gus` en cada idioma; la prueba lo comprueba. El inglés lo escribe quien construye y lo ve Wilmer con la foto.

### 6ag.2 · Cómo se prueba (la escribe otro agente desde este texto, sin ver el código)
- Con el PRO apagado y prendido, ES y EN, de día y de noche, a 320, 390 y 440 px: la hoja trae «Un ejemplo», las dos cajitas (nombre, monto, «de …» o «te pasaste», barrita) y la frase, en ese orden, entre `pp_off_1` y el precio; nada se sale de la pantalla ni se corta; las dos cajitas tienen el mismo alto.
- Las cajitas no son botones: sin `button`, sin `data-action`, sin «›», sin `tabindex`; tocarlas no cambia nada (la hoja sigue abierta y el estado guardado es el mismo).
- Con grupos con nombre y color cambiados y con gastos, el ejemplo dice lo mismo (Casa, Gustitos, ₡100,000, de ₡300,000, −₡8,900).
- Con `$`: $200, de $600, −$18. Con ₡: los de arriba. El «−» es U+2212.
- Los nombres de `pp_ex_n` coinciden con los del diccionario en ES y en EN.
- Tiene que fallar con la v7.87 (la hoja no trae el ejemplo).
- Sin errores de consola. Las pruebas viejas que miran la hoja del PRO (`v770`, `v780`, `v787/gratis.py` g09 y g10) se corren; si alguna cambia a propósito, se lista aquí.

## 6ac, v7.89 (1 nov) · Cada grupo del PRO puede llevar un emoji, con un selector que se desliza
**Pedido de Wilmer** (31 oct 20:36:31Z: «en vez de solo colores, la gente pueda poner un emoji y escoger el color de su barrita»; 20:38:39Z «Sip»: son los 5 grupos del PRO). **Decisiones:** 1 nov 21:34Z, chat del project: mezcla de C2·1 y C2·2 («de arriba salen todos los mismos emojis dentro del color… si alguien no ha escogido, hay que poner un signo de pregunta dentro del circulito… que se pueda scrollear y que los emojis inclusive pasen de lado a lado el colorcito y que uno lo detenga»); 22:06:11Z «Justo así» a la maqueta https://claude.ai/artifact/SEjurypeTCSeCvGbWLLu35 (fuente `/mnt/project-files/app/emoji-grupos/selector/`); 22:29:52Z «Sip con la recomendación» a la tarjeta de cómo empiezan los grupos: **sin emoji, con «?»** (lectura del hilo App; Wilmer la puede corregir). Borrador viejo con otras opciones: `/mnt/project-files/app/emoji-grupos/propuesta.md` (queda reemplazado por esta sección).

- **Qué es:** cada uno de los 5 grupos (Casa, Comida, Pasajes o gasolina, Familia y salud, Gustitos) puede llevar un emoji. El color sigue igual y sigue pintando la barrita. Nada de la cuenta cambia.
- **Cómo empieza:** ningún grupo trae emoji. Quien ya usa el PRO no ve nada nuevo fuera de las hojas de «Cuánto va a cada grupo» hasta que escoja uno.
- **Dónde se ve el emoji, si el grupo tiene uno:** en lugar del puntito de color en la cajita del grupo en Tu plata (`bgCaj`), en el título de la hoja del grupo (`shBgGroup`) y en la muestra de la hoja de color (`#bgCSample`). Sin emoji, ahí sigue el puntito de color, como hoy. El ejemplo de la hoja del PRO (6ag, `proEx`) no cambia: lleva los puntitos de fábrica.
- **«Cuánto va a cada grupo» (`shBgSplit`):** el círculo de color de cada grupo (`.bg-cbtn`) muestra su emoji adentro, o «?» si no tiene. Sigue abriendo la hoja de color.
- **La hoja de color (`shBgColor`), de arriba abajo:**
  1. Título «Color y emoji de {grupo}» y la frase «El emoji va junto al nombre. El color, en la barrita.»
  2. Los 5 círculos de color, como hoy (nombre del color y «en {grupo}» debajo). Dentro de cada círculo va el emoji del grupo que usa ese color, o «?» si ese grupo no tiene. El círculo del grupo que se está editando muestra lo que se está escogiendo en ese momento. Un color que nadie usa queda sin nada adentro. Si dos grupos usan el mismo color, el círculo muestra el del grupo que se edita si es el suyo; si no, el del primero en el orden de D1 (decisión de quien construye).
  3. Una fila chica: a la izquierda «Emoji · deslizá»; a la derecha el botón de texto «Otro emoji».
  4. **El selector:** una fila de emojis que se desliza de lado, de borde a borde de la hoja. En el centro hay un círculo fijo del color del grupo (el que está escogido arriba), detrás de los emojis. Los emojis pasan por encima del círculo. Al soltar, la fila se detiene con un emoji justo dentro del círculo (imán, `scroll-snap`); ese es el escogido. Mientras se desliza, el emoji que está en el centro se ve un poco más grande y el círculo de arriba y la muestra cambian en vivo. Tocar un emoji lo lleva al centro y lo escoge. Los bordes de la fila se desvanecen.
  5. El primer lugar de la fila es «?» = sin emoji. Después, en este orden: 🏠 🍚 🛒 🚌 ⛽ ❤️ 💊 👶 🎓 🐶 🍦 🎉 ☕ 📱 💡 🚗 👕 🎁 ✈️ ⚽ (los de la maqueta; sin símbolos religiosos, políticos ni banderas). Al abrir la hoja, la fila empieza con el emoji del grupo en el centro, o con «?».
  6. «Otro emoji» abre, entre la fila chica y el selector, un campo para un emoji con la frase «Abrí el teclado de emojis del teléfono y escogé uno.». Lo que se escribe se queda solo si es un emoji (un solo grafema con dibujo de emoji). Letras, números, dos emojis, `<` o `>` no se aceptan: el campo se sacude como los otros campos de la app y el emoji no cambia. Un emoji de afuera de la lista entra a la fila justo después del «?» y queda en el centro, escogido. Se ve en la fila mientras sea el del grupo; si se escoge otro y se cierra la hoja, al volver a abrirla ya no está.
  7. La muestra (`#bgCSample`) y «Listo», como hoy. El emoji se guarda igual que el color: con «Listo» queda en el borrador de «Cuánto va a cada grupo», y con «Guardar» de esa hoja queda guardado. Si se sale sin guardar, no queda.
- **El «?»:** es el signo de pregunta escrito (texto, no el emoji ❔ ni ❓), en blanco y en negrita sobre el color. En la fila, el «?» que no está en el centro va en el color gris de la app (`--muted`).
- **Se guarda** en `S.pro.grp[i].e`: un texto con un emoji, o vacío. `bgGrp`, `bgGrpClean`, `bgSave`, `bgSplitSave`, el borrador `bgDraft` y el archivo de respaldo lo llevan. Un archivo con un `e` que no es un solo emoji (letras, HTML, dos emojis, otro tipo) deja el grupo sin emoji, sin rechazar el archivo. «Datos de ejemplo» arma los grupos sin emoji. «Borrar todo» los borra con todo lo demás. `S.pro` no viaja por el respaldo cifrado (no está en `SH_KEYS`), así que el emoji tampoco.
- **Regla 6:** el emoji se pinta con `esc()` o con `textContent`, aunque ya se haya revisado.
- **Lector de pantalla:** cada emoji de la fila es un botón con su emoji como nombre; el «?» se llama «Sin emoji»; el escogido lleva `aria-pressed="true"`. Con el teclado, Tab entra a la fila y las flechas izquierda y derecha mueven el escogido.
- **Reducir movimiento:** sin deslizamiento suave al tocar un emoji (salta directo) y sin el cambio de tamaño del centro.
- **No vibra:** en la app web el iPhone no vibra al pasar cada emoji (Safari no lo permite). En la app nativa se podría.
- **No cambia:** los colores, la barrita, la matemática, los nombres de los grupos, los montos, el resto de la app.

### 6ac.1 · Textos nuevos o que cambian (regla 7; Wilmer los aprueba con las fotos de lo construido)
| Clave | Hoy | ES | EN |
|---|---|---|---|
| `bg_color_t` | Color de {group} | Color y emoji de {group} | {group} color and emoji |
| `bg_color_b` | Se ve en su cajita y en su barrita. | El emoji va junto al nombre. El color, en la barrita. | The emoji goes next to the name. The color, on the bar. |
| `bg_split_b` | Al mes. Tocá el color para cambiarlo. | Al mes. Tocá el círculo para cambiarlo. | Per month. Tap the circle to change it. |
| `bg_edit` | Cambiar montos y colores | Cambiar montos, colores y emojis | Change amounts, colors and emojis |
| `bg_emo_l` (nueva) | — | Emoji · deslizá | Emoji · swipe |
| `bg_emo_otro` (nueva) | — | Otro emoji | Other emoji |
| `bg_emo_f` (nueva) | — | Abrí el teclado de emojis del teléfono y escogé uno. | Open your phone's emoji keyboard and pick one. |
| `bg_emo_no` (nueva, solo para el lector de pantalla) | — | Sin emoji | No emoji |

### 6ac.2 · Decisiones de quien construye (Wilmer las puede cambiar)
- El «?» va en «Cuánto va a cada grupo» y en la hoja de color (los «circulitos» que se tocan para escoger). En Tu plata y en la hoja del grupo, sin emoji queda el puntito, para que la app de quien no escoge se vea como hoy.
- Dos grupos pueden tener el mismo emoji. La app no lo impide ni lo avisa.
- El ejemplo de la hoja del PRO sigue con puntitos.
- Con un emoji válido en «Otro emoji», la hoja se vuelve a pintar con él en la fila: el campo se cierra y el teclado se va.
- «Datos de ejemplo» conserva nombres y colores de los grupos, pero no el emoji.
- «Con dibujo de emoji» quiere decir: uno de presentación de emoji, o un pictograma seguido de U+FE0F o de un tono de piel; también secuencias con ZWJ, banderas y teclas como 1️⃣. © o ™ solos no cuentan (revisor, 1 nov 22:46Z). Un navegador que no entienda esa regla solo acepta los 20 de la fila. Después de la 2.ª revisión (2 nov 00:55Z, H2 y H3): el tono de piel solo va sobre un emoji que lo admite (🍚🏽 no); una letra de bandera sola (🇦) o un tono de piel solo no cuentan; como mucho 3 ZWJ (una familia de 4 sí; 🍚‍🍚‍🍚‍🍚‍🍚 no); las banderas de Escocia, Inglaterra y Gales sí; hasta 32 unidades de largo. El círculo recorta lo que se salga, para que nada tape a los vecinos.

### 6ac.3 · Cómo se prueba (la escribe otro agente desde este texto, sin ver el código)
- Sin emoji: Tu plata y la hoja del grupo se ven como en la v7.88 (puntito); «Cuánto va a cada grupo» y la hoja de color muestran «?» en los 5 círculos.
- Deslizar la fila hasta 🍦 con Gustitos: el círculo violeta de arriba y la muestra cambian a 🍦 antes de soltar «Listo»; los otros cuatro siguen con «?». Tocar 🏠 lo lleva al centro y lo escoge. Deslizar hasta «?» lo quita.
- «Listo» y después «Guardar»: el emoji queda en los 3 lugares y en el círculo; sobrevive a recargar. Salir sin «Guardar» no lo guarda.
- «Otro emoji»: acepta 🦜; rechaza «a», «12», «🦜🦜», `<b>` y vacío, sin cambiar el emoji.
- Un archivo de respaldo con `e` = `<img>`, «ab», «🦜🦜», un número o un objeto se restaura con el grupo sin emoji y sin HTML en pantalla; con `e` = 🦜 se restaura con 🦜. La v7.88 abre un archivo con `e` sin errores.
- «Datos de ejemplo» y «Borrar todo» dejan los grupos sin emoji.
- Lector de pantalla: nombres de los botones, «Sin emoji», `aria-pressed`; flechas del teclado.
- Paridad de idioma; a 320, 390 y 440 px, de día y de noche: la fila no hace que la página se deslice de lado, nada se sale ni se corta; con la letra angosta también.
- Tiene que fallar con la v7.88.
- Sin errores de consola. Las pruebas viejas que miran estas hojas (`v780`, `v770`, `v787/gratis.py`, `botonestest`, `margenestest`) se corren; si alguna cambia a propósito, se lista aquí.
  - `v780/c11-hojas.py` (`ok_color_80Q10_cinco_botones_con_el_circulo_y_el_nombre_abajo_adentro`): el nombre de cada botón de color se lee sin el texto del círculo, que ahora lleva el emoji o «?» (punto 2). Sigue pasando con la v7.88.
  - `v780/c12-textos.py` (`ok_nuevos_{es,en}_dicen_lo_del_spec`): `_textos780.py` lleva `bg_edit`, `bg_split_b`, `bg_color_t` y `bg_color_b` con el texto de 6ac.1. Con la v7.88 falla en esas cuatro claves.
  - `v770/t70-c01.py` (`ok_*_tarjeta_sexta` y `ok_*_rojo_tarjeta_sexta`): la sexta cajita tiene que decir `bg_edit` de 6ac.1. Con la v7.88 fallan esas 8 llaves.
  - `v770/t70-c05.py` (`ok_*_c_color`): los emojis de la fila que se desliza no cuentan como «fuera» ni «cortado»; se mide la fila (dentro de la pantalla, sin cortarse de alto) y que la página no se deslice de lado. Sigue pasando con la v7.88.

### 6ac.4 · Lo que no está comprobado
- **No comprobado en iPhone:** el deslizamiento con imán, el dibujo de los emojis de Apple, VoiceOver y que el teclado de emojis se abra fácil desde «Otro emoji».

## 6av, v7.98 (4 nov) · La bienvenida viva entra en la app (el ensayo v7.72; en el código y las pruebas se llama «6p»)
Wilmer eligió «A · v7.98, después de la v7.97» en la tarjeta «¿En qué versión metemos la bienvenida viva?» del hilo de App (4 nov 01:06:53Z). Antes, 4 nov 00:39:25Z, hilo de Diseño: «la idea era que ya la casita se iba y nos quedábamos con la bienvenida viva». Va antes de la ronda adversarial (orden de Wilmer, 4 nov 00:38:01Z).
- Qué entra: lo de abajo, tal cual el ensayo `proto/v772-sobre-766` (5ab5e3c6, sobre la v7.66.7), puesto con `herramientas/v772/portar.py` encima de la v7.97. Las 9 ediciones calzaron sin cambiar ningún anclaje (probado el 4 nov sobre la v7.96).
- Lo que no estaba en el ensayo: **2 B** («a 320 px, mientras «Empezar» va pegado abajo, el renglón de arriba se funde hacia «Empezar»») no se había construido; se construye en esta versión, con su prueba de otro agente.
- Las pruebas viejas que miraban la casa se ponen al día otra vez (los parches del ensayo no calzan después de 30 versiones), con las mismas reglas del texto de abajo («Pruebas»).
- Las preguntas de VIVA-17 que quedaron para el teléfono («Abierto», abajo) se le hacen a Wilmer cuando esta versión esté en beta-prueba (P011).
- El nombre «6p» se repite con «6p, v7.66.1 · Arriba». El texto de abajo se deja igual para no romper las referencias del código y de las pruebas.
- Notas de App después de la revisión (4 nov, `revision/v798-revisor-2026-11-04.md`):
  - El port se probó sobre la v7.96 y se puso sobre la v7.97 (8807aa86); el revisor lo reprodujo byte a byte sobre la v7.97.
  - El texto de abajo es copia del ensayo. Donde dice «Falta construir 2 B» y «`--calle` … lo confirma Wilmer», ya no es así: 2 B se construye en esta versión y 1 A (`--calle`) está aprobado (20 oct 21:39:29Z).
  - 2 B solo se ve cuando el texto no cabe y «Empezar» queda pegado abajo. Depende de la letra: en Chromium con la letra del contenedor pasa a 320 × 568; con la letra angosta solo a 320 × 480; a 360 × 640 hoy no pasa. Las medidas de octubre de abajo son de otra letra. En iPhone (SF Pro) no está comprobado. La clase se prende y se apaga sin transición.
  - Prueba de 2 B: `pruebas/v798/pega2b.py` (de otro agente; falla sin 2 B).
  - **Precarga del arte (lo decide App, punto «Sin internet» de abajo):** el service worker guarda los 49 archivos `stk/barrio-*` al instalarse, junto con la app. Así «Borrar todo» sin internet muestra la calle con su arte. Cuesta unos 1,46 MB más al instalar la v7.98, también a quien ya pasó la bienvenida (y otra vez en una versión nueva si el teléfono borró su copia). Si el servidor contesta 304, no se vuelven a mandar. No medido en Netlify ni en iPhone. **El arte no frena la instalación** (segunda revisión, `revision/v798-revisor2-2026-11-04.md`, hallazgo 1): se guarda archivo por archivo y, si uno falla, la versión nueva se instala igual y ese archivo se pide la próxima vez que se use. Antes, con todo junto, un solo archivo que faltara dejaba la versión anterior y la app volvía a bajar los 11,9 MB de `index.html` en cada vuelta. La app y los archivos de `CORE` siguen como hoy: si uno falla, no se instala. No es texto nuevo ni cambia lo que se ve con internet.

### 6p. La bienvenida viva (v7.72) · el texto del ensayo

- **Decidido por Wilmer (20 oct, 21:39:29Z = 3:39 p. m. CR, hilo de App, página https://claude.ai/artifact/GFVgF1oEjFkqQoXcJAj7Cg):** «Bienvenida: 1 A · 2 B». 1 A: el fondo del texto sigue en `--calle` (#C7DFF7 / #323D5B); con esto el color queda aprobado y la excepción de `v764/q24.py` se queda. 2 B: a 320 px, mientras «Empezar» va pegado abajo, el renglón de arriba se funde hacia «Empezar» (unos 28 px sobre el halo, del color del fondo a transparente, sin colores nuevos) en vez del corte seco; con «Empezar» en su sitio no hay fundido. Falta construir 2 B, con su prueba.

Escrito el 20 oct (02:05Z) por el hilo que porta la bienvenida en paralelo con App (rama `proto/v772-bienvenida-n9s7vl`, sale de `proto/v764`). La une App después de la v7.66. Reemplaza a 6e9 H (la casa que se mueve) en el paso 0 de la bienvenida. La fuente es el paquete de Diseño: `docs/investigacion/2026-10-17/bienvenida-app/PARA-APP.md` de `claude/investigacion-finerd` (9e6e57a), con la Q con cielo `da45823b` (`ARRIBA=techo`, «qc10»).

### Lo que decidió Wilmer (libro de Diseño, filas TANDA-17, CIELO-TEL y VIVA-17)
- **Tanda única (17 oct, 16:46:52Z, hilo de Diseño):** 1A la beta abre con la calle; 2A de noche las luces del dibujo se encienden al entrar, solo en ventanas y puerta, y el código no pinta nada; 3A porche con dos columnas, sin mecedora; 4A verde solo en las plantas; 5A el zaguate echado en las gradas, que respira; 6B nubes y pájaros; 7A cámara acercada 10 %. 8B (el título con desenfoque) va aparte y no está aquí.
- **«Cielo si cabe» (17 oct, 18:44:54Z):** en pantallas altas la calle entera con cielo, cables, nubes y yigüirros en el cable; en pantallas bajas de los techos para abajo, con el yigüirro en el techo, la acera y volando cerca; los botones no bajan.
- **VIVA-17 (17 oct 22:19Z al 20 oct 00:34Z, hilo de Diseño):** las casas quietas y se mueve el cielo; el pájaro vuela más fluido y pasa una vez por minuto; el carro (genérico tipo Tercel) baja de derecha a izquierda con la calle y cae en el hueco de antes, una vez por minuto; en el hueco se refleja la luna de noche; el carro «un poco más grande» (820 px de 2400); la colita de la perrita se levanta de vez en cuando. Sus palabras están en PARA-APP §5b, §5c y §5d.

### Qué se ve
- **Paso 0 de la bienvenida:** arriba la escena (la calle de Weave, de borde a borde, debajo de la cabecera); debajo, sobre el color de la calle (`--calle`: #C7DFF7 de día, #323D5B de noche, el único color nuevo), el texto y los botones de siempre: `ob_eyebrow`, `ob_h1`, `ob_lead`, `ob_promise`, «Empezar», «Ver con datos de ejemplo» (subrayado, para que se lea como botón sobre la calle), `ob_join` si está el respaldo, `ob_privacy`. **No hay textos nuevos ni cambia ninguno.** La casa de 6e9 H ya no sale (`houseArt()` sigue en el código; regla 2).
- **Alto de la escena:** lo que sobra de la pantalla después de la cabecera y del texto, entre 180 y 480 px. Si ni con 180 cabe el texto, la calle hace scroll por dentro y «Empezar» queda pegado abajo, a la vista, hasta que llega a su sitio (medido en Chromium: a 320 × 568, a 360 × 640 y a 375 × 548, más o menos un SE en Safari con las barras; a 375 × 667 cabe justo, por 11 px). Ahí «Más abajo» no sale, porque la página no baja; con la v7.64 sí salía en la bienvenida a 320 × 568, 360 × 640 y 375 × 667. A 320 × 568 el halo de «Empezar» corta a media altura el renglón de arriba («Un plan puede cambiar. Tu valor no.») hasta que se baja la calle, y con la letra angosta «Ver con datos de ejemplo» se ve a medias abajo; un fundido en vez del corte seco es gusto y lo decide Wilmer.
- **Acercar con dos dedos:** la escena no se rearma; se queda con el alto de antes del zoom (como la densidad de la v7.63, P15). PARA-APP §4 avisa que con `bz-arriba` la escena puede saltar unos 28 px cuando la barra de Safari aparece o se va (el alto visible cambia); no medido en el iPhone.
- **Grupos de «Cielo si cabe»** (PARA-APP §4): f es la parte de arriba de la escena que no se ve. Con cielo si f ≤ 0,0829 (nubes, yigüirros en el cable, el que vuela alto); techo si f ≤ 0,3607 (el del techo, el de la acera, el que vuela bajo); antepecho con más recorte. Con el acercamiento de 7A, `bz-arriba` (versión «techo», `BZU.a=2`) recorta abajo cuando así sale un grupo mejor. Cada yigüirro sin cielo sale solo si cabe entero.
- **Medido en Chromium (calculado, no en el iPhone):** 440 × 956 con cielo; 440 × 860 (17 Pro Max instalado, aprox.) con cielo gracias a `bz-arriba`; 390 × 844 con cielo; 390 × 763 (13 instalado) techo; 375 × 667 techo; 320 × 568 techo.
- **De noche:** la capa de luces de Weave se enciende una sola vez por sesión (0,9 s de espera y 1,2 s de fundido, cuando la escena ya está); estrellas del arte que titilan; no vuela ninguno y no pasa el carro.
- **Movimiento** (solo transform y opacity): cámara quieta y al centro; nubes que van y vienen ±90 px del mundo de 1600 en 76 a 130 s; el que vuela cruza en 4,5 s una vez por minuto, 13 cuadros de 20 ms por aletazo más el de alas cerradas; el carro pasa una vez por minuto en 6,9 s, solo de día, con salpicada; donde la calle le tapa las llantas, al carro se le recorta ese pedazo (`clip-path` en `.bz-espejo`) y se ve el fondo mismo (Diseño, 20 oct, PARA-APP §5e; antes era un labio PNG encima); la perrita respira y levanta la cola cada 11 s.
- **Entrada:** la primera vez en la sesión la escena entra con un fundido cuando sus capas están listas (tope 4 s); el texto no la espera y los botones se tocan desde el principio. Tocar el tema o el idioma no rearma la escena (las capas de día y noche se funden en 0,8 s; si cambia el idioma, cambia solo el texto). Recargar no repite la entrada; «Borrar todo» sí.
- **Reducir movimiento:** todo quieto desde el principio, luces prendidas, el que vuela alto quieto a mitad de pasada, sin el que vuela bajo ni el carro.

### Cómo está hecho (para la unión)
- `herramientas/v772/portar.py` pone todo con ediciones exactas sobre cualquier `app/index.html` que tenga los mismos anclajes, y sale con error si un texto no aparece las veces que espera. Toca: un bloque de CSS propio, en `renderOnb` la clase `onb-barrio` y la rama del paso 0, un bloque de funciones `bz*` y `bzEscena`, las dos líneas de `render()` y la de `renderWiz` que quitan las clases de la bienvenida, y `bzOlvida()` en «Borrar todo». No toca el ingreso, `onbFinish`, el diccionario ni `sw.js`.
- Un arreglo propio de la app: `body.compacta.onb-barrio main{padding:0}`. Sin eso, la regla de la v7.63 (`body.compacta main{padding-top:14px}`) dejaba una franja entre la cabecera y la escena a 375 y a 320.
- Dos arreglos propios más, de la revisión visual del 20 oct: la escena se mide sin contar la entrada de la sección (`softIn`, 8 px hacia abajo), así mide lo mismo la primera vez y al volver con «‹ Atrás» (antes salía 8 px más corta la primera vez); y con la calle apretada, lo que va después de «Empezar» queda encima de su halo, que tapaba la orilla de arriba de «Ver con datos de ejemplo». Uno de la revisión de la entrega (20 oct): con zoom de dos dedos (`visualViewport.scale` ≠ 1) la escena usa el último alto medido sin zoom (`bzAlto`).
- El arte va en archivos aparte, `app/stk/barrio-*` (49 archivos, 1 448 118 bytes; desde el 20 oct sin `barrio-carro-labio.png`), igual byte por byte al de Diseño (`pruebas/v772/arte-md5.txt`). Se baja solo cuando se abre la bienvenida y el service worker lo guarda como los stickers. `index.html` crece 95 158 bytes (medido el 20 oct con el recorte del carro) (CSS, keyframes del carro y del vuelo, escena).
- No se portan de la Q: `.bz-brillo`, `.bz-ventanas`, `bzCalor` (eran luces y estrellas pintadas por el código; 2A), ni `bzDeriva` y `bzKB` (la cámara ya no se mueve).

### Pruebas
- `pruebas/v772test.py`: lo de la app (la calle, sin franja, textos de siempre en ES y EN, tema e idioma sin rearmar, recargar, salir y volver, «Borrar todo», 320 apretado, reducir movimiento) a 440 × 956, 375 × 667 y 320 × 568, de día y de noche; y las cuatro pruebas de Diseño (`pruebas/v772/medir.py`, `chk_carro.py`, `chk_cielo.py`, `chk_cola.py`) sobre `app/index.html`, más el arte contra `arte-md5.txt`. Falla con la v7.64 (57 fallas) y con seis copias rotas a propósito.
- Puestas al día porque miraban la casa: `onbtest.py` (welcome_shown), `primerusotest.py` (nombre_atras_bienvenida; el inglés de «Más abajo» se pide en «Tus horas») y `v740test.py` (pide que la bienvenida no tenga la casa y mide `houseArt()` puesta a mano). Después, en commits aparte, las que halló la comparación con la v7.64 y la revisión: `cambiartest.py` c38 (busca la calle), `stktest.py` (el arte `barrio-*` no cuenta como sticker y su copia lo lleva), `v751/r9-01.py` (copia `stk/barrio-*`) y `v764/q24.py` (lista `--calle` aparte, ver «Abierto»).

### Abierto (decide Wilmer; PARA-APP §8)
- Que el iPhone 13 instalado quede sin cielo; `bz-arriba` (choca con «Corta un poco más los techos» de 7A en el SE); medir `innerHeight` en su iPhone, en Safari y con la app instalada; el tamaño de los yigüirros; ¿carro también de noche?; si nubes y yigüirros resaltan demasiado (su frase del 17 oct, 18:45:27Z); a 320 × 568, «Ver con datos de ejemplo» queda abajo dentro de la calle, sin «Más abajo».
- `--calle` (#C7DFF7 / #323D5B) es un color nuevo de la interfaz. Viene con la Q que Wilmer eligió en 1A, pero no hay un sí suyo al token mismo; lo confirma Wilmer. Si dice que no, se quita la excepción de `v764/q24.py`.
- Sin internet: el arte ya no va dentro de `index.html` (1,46 MB aparte). El service worker lo guarda la primera vez que se pide con la página bajo su control; la primera bienvenida se abre antes. Riesgo no probado: «Borrar todo» sin internet justo después de instalar podría mostrar la calle sin arte. Precargarlo en `sw.js` lo decide App al unir.
- La costura del labio del carro (resuelta el 20 oct): con el labio PNG, a ciertos altos de la escena (282 px en Chromium) se notaba el pedazo de calle sobre el fondo mientras pasaba el carro. Diseño lo cambió por el recorte de `.bz-espejo` (PARA-APP §5e, bb51916) y el `chk_carro.py` nuevo mide toda la pasada (tope 1 y 5). Queda de Diseño: en la Q, en WebKit a 360 × 780, unos píxeles del carro hasta 1,7 px bajo el borde del recorte (en la app no salió). No comprobado en el iPhone, ni cuánto cuesta el `clip-path` en Safari.
- La tabla de 6l «Orden de construcción» dice que la v7.72 entra solo si el arte está aprobado antes del 23 oct (T059).
- **No comprobado en el iPhone, en Safari de iOS ni en WebKit** (este contenedor no tiene WebKit; Diseño corrió WebKit de Linux sobre la Q). Que se vea fluido no lo mide ninguna prueba.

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

**v7.34 (2026-09-28):** 6e9 B (fase 1 de «Tu plata», simplificada por pedido de Wilmer) y 6e9 D (24 hallazgos de la revisión adversarial confirmados, 23 arreglados; el ✓ por período queda para Wilmer; lo contestó el 28 oct en 6t.1, F2 «Mes»: el ✓ y lo pagado de «Tus deudas» van por mes del calendario, como «Pagos de este mes», y el ✓ del ahorro sigue por período de pago, desde el último día de pago; K026). Pruebas: las 14 pasan tres veces seguidas con la máquina cargada (`journey.py` ya no choca con los consejos); idioma 734 = 734; motor sin diferencias; `v734test` nueva.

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

## 6ah, v7.90 (2 nov, borrador) · Arreglos de la ronda adversarial P059 (sin texto nuevo)
Origen: la ronda chica P059 (Wilmer, «Ok listo acepto», 30 oct 15:39:42Z), agentes B (hojas) y D (datos que entran), sobre la v7.89 (`proto/v789` @ 5b14a8b9). Informes: `/mnt/project-files/revision/p059/b-hojas-2026-11-02.md` y `d-datos-2026-11-02.md`. Cada punto hace cumplir una línea que el spec ya tiene; ninguno agrega ni cambia textos. Lo que lea montos (D1, D2, D3) pasa por Revisión en xhigh antes de subir. No comprobado en iPhone.

### 6ah.1 · Hojas (agente B)
- **B1 · Deslizar adentro no cierra.** Si el dedo empieza dentro de algo que se desliza por dentro (por ejemplo el cuadro de «Pegar lo del banco» con un aviso largo) y ese algo todavía puede subir, deslizar hacia abajo lo desliza a él; la hoja no se mueve ni se cierra, y lo escrito se queda. La hoja se cierra arrastrándola desde fuera de eso, o cuando eso ya está arriba del todo («Gestos»: «las hojas se cierran arrastrándolas hacia abajo»).
- **B2 · Dos dedos no cierran.** Con dos dedos o más en la pantalla, la hoja no se arrastra ni se cierra («el zoom con dos dedos sigue funcionando»).
- **B3 · Al volver, lo escrito se queda.** Cuando una hoja vuelve a la que la abrió («Volver a donde estabas», 6e8), los campos de la de abajo tienen lo que la persona había escrito y no había guardado todavía (por ejemplo «¿Cuánto gastaste?» en la hoja de Casa). Si lo que se guardó en la de arriba cambia un número de la de abajo, ese número se pone al día; lo que la persona escribió en un campo que no se tocó arriba se queda.
- **B4 · Al volver, la pantalla no salta.** Al volver a «Cuánto va a cada grupo» desde el color de un grupo, la hoja queda en el mismo lugar en que estaba, y el foco vuelve al botón que la abrió (el círculo de ese grupo), sin mover la pantalla. Solo al abrir una hoja por primera vez el foco va al primer campo.
- **B5 · El tema del teléfono no borra lo escrito.** Con el tema «Automático», si el teléfono pasa de claro a oscuro (o al revés) mientras se escribe en Armá tu plan o en una hoja, lo escrito se queda, igual que con el botón de tema («lo que el usuario escribió se conserva»).

### 6ah.2 · Lo que entra (agente D)
- **D1 · Un punto al final no cambia el monto.** (Esto reemplaza, para `numS`, la línea de H10 «`num()` y `numS()` no cambian». Lo que entra tecleado, aunque lleguen varias teclas juntas, conserva el punto del final: «1250.» y después «5» es «1,250.5» (Revisión, C1). Un punto o una coma justo antes del número, al principio o después de un espacio o de ₡, sigue siendo decimal: «.5» es 0.5 (revisor, H1).) Un punto o una coma al final de lo pegado o escrito (por ejemplo «₡350.000.» copiado del final de una frase) no cuenta: «₡350.000.» es ₡350,000 (P8 b). Vale en todos los campos de monto y en «Anotar a mano».
- **D2 · Letras al lado del número.** Al pegar en un campo de monto, «CRC», «₡», «colones», «Total:» y espacios alrededor del número no cambian cómo se lee: «CRC 12.500,00», «12.500,00 colones» y «Total: 12.500,00» son ₡12,500; «CRC 12 500,00» también. Si lo pegado trae dos números, el campo no adivina: queda como hoy.
- **D3 · Espacio fino.** En «Pegar lo del banco», el espacio fino (U+2009) entre los miles cuenta como espacio, igual que el espacio y el espacio duro (R2): «₡12 500» es ₡12,500.
- **D4 · Ids repetidos en un archivo.** Al restaurar un archivo, si dos gastos traen el mismo id, el segundo recibe uno nuevo. Así tocar uno abre ese y «Quitar» quita solo ese (R11).
- **D5 · Nombre de puros invisibles.** Un nombre de grupo hecho solo de caracteres que no se ven (por ejemplo U+2060, U+3164, U+200B) queda vacío y se usa el de fábrica (B1, nota a7 de la v7.50). Lo mismo con nombres de deudas si hoy les pasa.

- **D6 · Un respaldo que no cabe no se da por restaurado** (Revisión, ronda adversarial de la v7.87, 2 nov, R1: `/mnt/project-files/revision/ronda-adversarial-v787-2026-11-02.md`). Si al restaurar un archivo el teléfono no lo puede guardar (por ejemplo, trae un campo desconocido enorme), la app no cambia nada y muestra el mismo aviso que con un archivo que no sirve (sin texto nuevo). Antes decía «Respaldo restaurado.», mostraba lo del archivo y no guardaba nada, ni lo anotado después.

### 6ah.3 · Cómo se prueba
Otro agente escribe una prueba por punto desde este texto, sin ver el código; cada una falla con la v7.89 y pasa con la v7.90. Después: pruebas viejas que miran hojas, Atrás y montos (v727test, v729test, journey, v751test, campostest, v780test, v770test, gratis, emoji), botones y márgenes con las dos letras, invariantes y mathcheck. Revisor independiente y, para D1–D3, Revisión en xhigh.

## 6ai, v7.91 (2 nov, borrador) · La pila de pagos de Hoy, con un dibujo por tipo de deuda (P068)
Origen: propuesta de Diseño (`docs/investigacion/2026-11-01/pila-e-icono/SPEC-PROPUESTA-pila.md`, rama `claude/investigacion-finerd` @ 904d35f9, revisada por un revisor independiente). Lo que aprobó Wilmer: la forma «A · Pila con bordes» (tarjeta, 2 nov 01:58:54Z); los 16 dibujos de día y de noche, «listo aprobado todo» (2 nov 09:18:33Z; `docs/DECISIONES.md`, PILA-ELEGIDOS); la rotación «Cada mes» (tarjeta, 2 nov 09:28:19Z). Página que vio: https://claude.ai/artifact/9eZEuYrJZjJMxxGF5w5Be7 (v10). No hay texto nuevo: «Pagado ✓» ya existe (`yv_row_paid`, ES y EN). El código no dibuja (regla 8): solo integra los archivos aprobados.

### 6ai.1 · La forma
1. La tarjeta grande de «Tu próximo pago» es la de arriba de la pila. Lo que dice y lo que abre no cambia. Los pagos que faltan son los de `monthPayments()` sin pagar, como hoy.
2. Debajo asoman bordes finos, uno por cada pago que falta después del de arriba, **como máximo 2** (pregunta abierta 1, recomendada). El primero va 12 px más adentro que la tarjeta a cada lado y asoma 9 px; el segundo, 24 px adentro y asoma 18 px. Usan el fondo y el borde de la tarjeta, más oscuros: de día al 97 % y 94 % de brillo; de noche al 88 % y 78 %. Con un solo pago pendiente no hay bordes. La tarjeta de «Todo lo de este mes está pagado» va sin bordes y sigue como hoy (la ventana del amanecer en su franja).
3. Los bordes son decorativos (`aria-hidden="true"`). «Ver los N pagos del mes ›» queda igual.
4. Al hacer scroll la pila pasa **por debajo** de las pestañas de abajo, como las demás tarjetas, y las pestañas se pueden tocar siempre (hallado por la prueba q24 a 320×568: la tarjeta quedaba encima de las pestañas y tapaba «Hoy» y «Deudas»).

### 6ai.2 · Al anotar un pago desde la tarjeta
1. «Ya pagué» abre la hoja del pago como hoy. La pila se mueve **cuando el pago queda anotado y la hoja se cierra**, no al tocar el botón (también si en medio salió «¿Pagaste todo?»).
2. La tarjeta pagada muestra «Pagado ✓» y sale hacia la derecha, corrida y girada +5° (sentido del reloj), con sombra, en menos de un segundo. Al mismo tiempo la siguiente sube a su lugar con su propio dibujo y queda un borde menos. La tarjeta que se va es una copia quieta (sin ids, inerte, `aria-hidden`); la pila nueva ya está dibujada debajo. Ese redibujo no lleva el fundido de `transition()`, así no se ven las dos animaciones a la vez.
3. Solo se mueve si el pago se anotó desde la tarjeta de Hoy y al cerrar la hoja se sigue en Hoy. Desde la lista del mes, Deudas u otro lado, la pila se redibuja como hoy.
4. Con «reducir movimiento» no hay movimiento: la siguiente aparece sin animación.
5. **Deshacer** devuelve la tarjeta arriba sin animación y reaparece su borde (pregunta abierta 4, recomendada).
6. El lector de pantalla anuncia lo mismo que hoy; la animación no agrega anuncios.
7. **Solo se va si quedó pagada** (revisor de la v7.91, H1). Si lo anotado no paga la fila del mes (un pago menor, «No, me falta pagar» en «¿Pagaste todo?», o cerrar esa pregunta sin contestar), la tarjeta se queda arriba con lo que falta, sin «Pagado ✓» y sin movimiento, y los bordes no cambian.
8. En teléfonos con Safari sin `overflow: clip` (iOS 15 o anterior), mientras sale la copia la pila recorta lo que se pasa de los lados, para que la página no se ensanche.

### 6ai.3 · El dibujo de cada tarjeta
1. La tarjeta de arriba lleva, en vez de la ventana, una banda con el dibujo del tipo de su deuda: tarjeta (`card`), préstamo (`loan`) o cuotas (`cuotas`).
2. Tarjeta (6, en este orden): t3 cuaderno, t5 estado de cuenta, t6 billetera, t7 datáfono, t8 cuenta en la soda, t9b celular. Préstamo (6): p2 moto, p3 carro, p4 sala, j frente enrejado, k2 dos pisos con portón, l2 muro bajo con verja. Cuotas (4): cuotas (cocina con licuadora), c2 tele, c3 refri, c4 compu.
3. De día, el dibujo de día; en modo oscuro, el de noche (el mismo mecanismo de la ventana).
4. La banda es la de la maqueta que vio Wilmer: 118 px de alto, de borde a borde de la tarjeta, con la parte de abajo fundida al fondo de la tarjeta. Qué parte del dibujo se ve lo dice 6ai.5.

### 6ai.4 · La rotación: cada mes
1. El dibujo de cada tipo sale del mes de `today()` (hora del teléfono): índice = mes % n, con el mes de 0 (enero) a 11 y n la cantidad de dibujos del tipo. Todo el mes sale el mismo; el día 1 cambia. Enero da el primero de la lista.
2. Dos deudas del mismo tipo llevan el mismo dibujo del mes (pregunta abierta 3, recomendada).
3. **Cuotas por nombre.** Si el nombre de una deuda a cuotas dice tele, refri o compu, sale ese dibujo, en vez del del mes. El nombre se pasa a minúsculas, sin tildes, y se parte en palabras de letras y números; se mira de izquierda a derecha y gana la primera que calce. Tele (c2): «tele», «tv» o una palabra que empieza con «televis». Refri (c3): «refri» o una que empieza con «refrigerad». Compu (c4): «compu», «laptop» o una que empieza con «computador». Nunca un pedazo de adentro: «teléfono», «telecable», «refrigerio» y «cómputo» no calzan. «Televisora» da la tele (aceptado). El nombre solo se lee para elegir: no se muestra en ningún lado nuevo.
4. Tarjeta y préstamo no miran el nombre.

### 6ai.5 · Qué parte del dibujo se ve (recorte por tema)
1. Cada dibujo tiene un recorte vertical, como `object-position` de la banda de 118 px con el dibujo a lo ancho de la tarjeta (los números de la maqueta, `final/recortes.json`). De noche cambian 3, para que se vea la lámpara: t3 56 % (día 78 %), t5 45 % (62 %), t8 30 % (66 %). Los otros 13 usan el mismo de día y de noche: t6 60, t7 64, t9b 80, p2 70, p3 75, p4 72, j 50, k2 50, l2 52, cuotas 60, c2 62, c3 52, c4 75.
2. **Peso (pregunta abierta 2, la decide App).** La app ya pesa 8,4 MB. Cada dibujo entra solo con las filas que la banda puede mostrar entre 320 y 440 px de ancho con su recorte de ese tema (más un margen), a 1200 px de ancho (3 píxeles por punto en la tarjeta más ancha) y en WebP. La banda pone el pedazo en el mismo lugar que el dibujo entero: lo que se ve es igual. Medido (2 nov): 1,48 MB en WebP (1,97 MB dentro de `index.html`), contra 2,6 MB de los 32 enteros; diferencia media con el original en lo que se ve, menos de 3/255 por canal. La app pasa de 8,4 a 10,4 MB.
3. **Con la densidad compacta** (`body.compacta`, 6m.3) la banda mide 92 px en vez de 118, con el mismo recorte, y sigue de borde a borde de la tarjeta (sin el relleno de 16 px que la compacta le pone a la tarjeta de Hoy; revisor, H2): a 320 × 568 «Ya pagué» queda entero arriba de las pestañas (6m.1 c; medido en Chromium con las dos letras: 38,5 px de sobra con 3 pagos y «Tarjeta Uno», 13 px con «Tarjeta Banco Nacional de Costa Rica»). Herramienta: `herramientas/pila_v791.py` (se puede correr otra vez).

### 6ai.6 · Cómo se prueba
Otro agente escribe las pruebas desde este texto, y cada una falla con la v7.90: bordes con 1, 2, 3 y 5 pendientes y con todo pagado (0, 1, 2, 2, 0); anotar desde la tarjeta deja arriba la siguiente con su dibujo y un borde menos, y deshacer la devuelve; con «reducir movimiento» no hay transform ni transición; rotación con reloj fijo (enero el 0, febrero el 1, julio el 2 de cuotas y el 0 de tarjeta y préstamo; falla si el mes va de 1 a 12); cuotas por nombre con los casos de 6ai.4 y un nombre con HTML que no se ejecuta; de noche t3, t5 y t8 con su recorte; los bordes con `aria-hidden`; fotos de día y de noche a 320, 390 y 440, también con la densidad compacta. Después: botones y márgenes con las dos letras, hoytest, v780test, invariantes. Revisor independiente.

## 6aj, v7.92 (2 nov, borrador) · Tres respuestas de Wilmer: pago igual a los intereses, la plata libre al terminar las deudas, y Atrás que regresa

Wilmer contestó la tanda del 2 nov con tarjetas: K016 «A» (18:41:54Z), R6 b «A» (18:42:06Z) y P064 «A» (18:42:17Z). Los textos nuevos se le muestran con fotos antes de subir (regla 7: no hay texto por silencio). Diagnóstico de las tres: `/mnt/project-files/app/tablero-2026-11-01/filas.md` (K016, K013 c y P064).

### 6aj.1 · Pago igual a los intereses dice «así la deuda no baja» (K016 A)
1. Hoy el aviso sale cuando hay deudas con saldo y el pago al mes es menor o igual que los intereses (y las pólizas) del mes: `S.budget <= monthCost()`. Dice «son más que tu pago: así la deuda crece», también cuando son iguales, y en ese caso la deuda se queda igual.
2. **Igual** quiere decir que los dos montos dan lo mismo redondeados como se ven en pantalla (`money()`, al colón): `Math.round(S.budget) === Math.round(monthCost())`. Ejemplo: intereses ₡20,000.40 y pago ₡20,000 cuentan como iguales.
3. Si son iguales, el aviso usa textos propios. Si el pago es menor, sigue «así la deuda crece» como hoy. Si el pago es mayor, no hay aviso, como hoy. La cuenta (`simulate`) no cambia.
4. Textos nuevos (ES / EN):
   - `plan_eq` (Deudas › Tu plan): «Con <strong>{pay}</strong> al mes, los intereses (unos <strong>{interest}</strong>) se comen todo tu pago: <span class=warn>así la deuda no baja.</span> Subir el pago o hablar con el banco cambia eso.» / «With <strong>{pay}</strong> a month, the interest (about <strong>{interest}</strong>) takes all of your payment: <span class=warn>this way the debt does not go down.</span> Paying more or talking to the bank changes that.»
   - `plan_eq_ins` (lo mismo con pólizas): «Con <strong>{pay}</strong> al mes, los intereses y las pólizas (unos <strong>{interest}</strong>) se comen todo tu pago: <span class=warn>así la deuda no baja.</span> Subir el pago o hablar con el banco cambia eso.» / «With <strong>{pay}</strong> a month, the interest and insurance (about <strong>{interest}</strong>) take all of your payment: <span class=warn>this way the debt does not go down.</span> Paying more or talking to the bank changes that.»
   - `st_eq_t` (el paso de Hoy, título): «Tu pago solo cubre los intereses» / «Your payment only covers the interest».
   - `st_eq_b` (el paso de Hoy, texto): «Así la deuda no baja. Mirá tu plan.» / «This way the debt does not go down. See your plan.»
5. El paso de Hoy (`stepsList`, clave `under`) es el mismo paso y abre lo mismo; solo cambian el título y el texto en el caso igual.

### 6aj.2 · Al terminar todas las deudas, una línea en «Tu mes» (R6 b A)
1. Cuándo sale: hay deudas anotadas, ninguna tiene saldo (todas en ₡0 o menos de medio céntimo), y el pago al mes (`S.budget`) redondeado es ₡1 o más. Sin deudas anotadas nunca sale.
2. Dónde: en la tarjeta «Tu mes» de Tu plata, en el lugar donde iba la fila «Tus deudas» (que ya no sale porque no hay nada que pagar), como una línea de texto que no se toca, con el mismo aire y la misma raya de abajo que las filas.
3. Texto nuevo (ES / EN), `mn_free_b`: «Ya no tenés deudas: te quedan {amount} más cada mes. Te sugiero apartar una parte.» / «You have no debts left: you have {amount} more each month. I suggest setting part of it aside.» `{amount}` es `money(S.budget)`, lo que les pagabas al mes.
4. No cambia ninguna cuenta: «Lo que te queda» sube como ya subía (ejemplo con los datos de muestra: de ₡41,292 a ₡561,292).
5. **Desde cuándo** (revisor de la v7.92, hallazgo 1): el mes en que pagás la última deuda, «Tu mes» sigue con la fila «Tus deudas · Pagadas este mes ✓», porque ese pago cuenta en el mes. La línea sale desde el siguiente día de pago, cuando ya no queda nada de deudas en el mes. Es lo mismo que hace la cuenta: la plata queda libre desde ese día.

### 6aj.3 · Atrás regresa a la pestaña de donde venías (P064 A)
1. Excepción a la regla de «Atrás deslizando» (arriba, «desde Deudas, Ahorro o Progreso, vuelven a Hoy»): cuando una fila o un botón **dentro de una pestaña que no es Hoy** te lleva a **otra pestaña que no es Hoy** (por ejemplo la fila del ahorro de «Tu mes», de Tu plata a Progreso), la app recuerda la pestaña y la altura de donde venías, y eso cuenta como un paso más del historial.
2. Atrás (el gesto del iPhone o el botón del navegador) te regresa a esa pestaña, a esa altura. Otro Atrás sigue la regla de siempre (vuelve a Hoy).
3. Tocar una pestaña de abajo o el logo, o cualquier otro camino que cambie de pestaña (también «Borrar todo», restaurar o terminar Armá tu plan), borra lo recordado: las pestañas de abajo siguen como hoy. En el código, cada dibujo de la pantalla con otra pestaña lo borra (revisor de la v7.92, hallazgo 3). Restaurar se queda en Progreso, así que lo borra aparte (2.º revisor de la v7.92, hallazgo 1).
4. Recordar es un solo paso: si desde ahí otra fila salta a una tercera pestaña, Atrás regresa a la segunda.
5. Al recargar no se recuerda nada: la app vuelve a Hoy, como ahora.
6. Va primero a un enlace de prueba aparte. No comprobado con el gesto del iPhone hasta que Wilmer lo pruebe.

### 6aj.4 · Cómo se prueba
Otro agente escribe las pruebas desde este texto, y cada una falla con la v7.91: (1) pago igual (₡1,000,000 al 24 %, pago ₡20,000) dice los textos de 6aj.1 en Deudas y en Hoy, ES y EN; pago ₡19,999 sigue «crece»; ₡20,001 sin aviso; préstamo con póliza igual usa `plan_eq_ins`; (2) todas las deudas en ₡0 con pago ₡520,000: la línea de 6aj.2 en «Tu mes», sin fila «Tus deudas», y «Lo que te queda» igual que en la v7.91; sin deudas anotadas no sale; (3) Tu plata → fila del ahorro → Progreso → Atrás: Tu plata a la misma altura; otro Atrás: Hoy; con la pestaña de abajo en vez de la fila, Atrás: Hoy; recargar en Progreso después de la fila: Hoy. A 320, 390 y 440 px, día y noche, con las dos letras para las medidas.

## 6ak, v7.93 (2 nov, borrador) · Tres respuestas de Wilmer: pagar de más baja «Lo que te queda», un aviso el día 1 y el mes en «Toca pagar»

Wilmer eligió en las tarjetas del hilo de App (2 nov, con la página de fotos https://claude.ai/artifact/VYLHpUpHucmSyR9SMNrycT): A en «¿Pagar de más a una deuda baja "Lo que te queda"?» (21:48:04Z), A en «¿Qué hace la app el día 1 con lo del mes pasado sin anotar?» (21:48:20Z) y A en «¿"Toca pagar el 5" lleva el mes?» (21:48:32Z). Filas del tablero: K039 (A-R1 de la ronda P059), K036 y K037. K038 (el total de «Pagos de este mes») espera: con 6ak.1 el total de las filas y «Tu mes» pasan a dar el mismo número, y se pregunta después.

### 6ak.1 · Lo pagado de más a una deuda sale de «Lo que te queda» (K039 A) · REGLA DE LA CUENTA
**Necesita Revisión xhigh antes de construir.**
- **Antes (6y.1):** con deudas con saldo, la parte de deudas de «Tu mes» es la suma de las partes del plan de las filas de «Pagos de este mes» (`plan`), menos `rest`. «Una fila pagada de más cuenta su parte.» «Tus deudas» en dos filas (6t.1) usa `p = mín(P, D)`: lo pagado de más a una deuda se come lo que falta de otra.
- **Ahora:** con deudas con saldo, la parte de deudas es **D = Σ por fila de «Pagos de este mes» de máx(`plan`, lo pagado a esa deuda este mes) − `rest`**. Lo pagado a esa deuda este mes es lo de hoy: la suma, redondeada, del total de sus pagos sin «extra» del mes de calendario (`paidR`). Las filas de deudas quitadas ya cuentan lo pagado (`plan` = lo pagado). Las filas con «Sí, era todo» o terminadas con menos de su parte siguen como en 6t.5 y 6t.7 (su `plan` − `rest` es lo pagado).
- «Tus deudas» en dos filas (6t.1) no cambia de fórmula: «Pagado ✓» −round(p) y «Por pagar» −(D − round(p)), con `p = mín(P, D)`. Con la D nueva, «Por pagar» es lo que falta de verdad en «Pagos de este mes».
- **Ejemplo** (el de la página): te llegan ₡1,000,000, lo básico ₡400,000, gastos del año ₡28,708, pago al mes ₡30,000 (Tarjeta A ₡10,000 el 5, Tarjeta B ₡20,000 el 20), sin ahorro al mes. Anotás ₡25,000 a la Tarjeta A: D = 25,000 + 20,000 = 45,000. «Tu mes»: «Pagado ✓ −₡25,000», «Por pagar −₡20,000», «Lo que te queda» ₡526,292 (antes ₡541,292 con «Por pagar −₡5,000»). Con ₡40,000: D = 60,000, dos filas (−₡40,000 y −₡20,000; antes una sola, «Pagadas 1 de 2 −₡30,000»), ₡511,292.
- **Lo que cambia con eso** (todos leen `monthParts().debt`): «Lo que te queda», Hoy (la cajita «Hasta tu día de pago» y la tarjeta de todo pagado), el recibo, «Por día», la quincena y la barra del PRO. Es nuevo que anotar un pago baje «Lo que te queda»; un pago muy grande puede dar «No alcanza por…» (ya existe ese texto).
- **No cambia:** `simulate`, «Terminás», la meta, «Lo de más va a», la lista «Pagos de este mes» (sus filas ya muestran lo pagado), Armá tu plan (paso 3 sigue con el pago al mes), y el caso sin deudas con saldo (R6 a, ya resta lo pagado).
- **Reemplaza** en 6y.1: «Una fila pagada de más cuenta su parte, como antes.» por esta regla.
- **Revisión xhigh (2 nov 22:00Z, `revision/k039-6ak1-revision-2026-11-02.md`):** la regla está bien y el ejemplo cuadra (₡526,292 y ₡511,292). La pregunta abierta: las deudas en `cov` (modo «cubierto») nunca tienen pagos este mes; el primer pago las saca de `cov` y les da su fila, y ahí vale máx(`plan`, lo pagado) como en cualquier fila (152 estados).
- **La quincena del PRO (C1 de Revisión):** la caja «Del 1 al 15» suma, de las filas vivas con día 1–15, máx(`plan`, lo pagado) en las filas sin marca; las filas con marca («Sí, era todo» o terminadas) siguen con lo pagado (`paidTotal`). Sin esto, lo pagado de más del 1 al 15 caía en la segunda caja (ejemplo: ₡25,000 a la Tarjeta A, día 5: «Del 1 al 15» −₡25,000 y «Del 16» −₡20,000, no −₡10,000 y −₡35,000).

### 6ak.2 · Un aviso el día 1 con lo del mes pasado sin anotar (K036 A)
- **Cuándo sale:** en Hoy, desde el día 1 de un mes y hasta que lo cerrás, si hay al menos una deuda que cumple las tres: (a) tiene saldo hoy (₡1 o más, `DEUDA_EN_CERO`); (b) no tiene ningún pago sin «extra» con fecha en el mes de calendario anterior; (c) tiene algún pago anotado con fecha antes de ese mes (ya la venías anotando; así una deuda que agregaste este mes, o una que nunca anotás, no da un aviso falso). Una vez por mes: al tocar cualquiera de sus dos botones se guarda la fecha y no vuelve hasta el mes siguiente.
- **Dónde:** arriba de la tarjeta del pago, como en la maqueta que vio Wilmer, con el aspecto de las tarjetas de instalar y de copia (`.card.nudge`), que van debajo. Ese mes, en un teléfono chico (320×568), «Ya pagué» puede quedar más abajo de la primera pantalla hasta que lo cerrás. Mientras sale, esas otras no salen. No espera los 7 días entre tarjetas (`nudgeGate`); al cerrarlo, las de instalar y de copia sí esperan 7 días desde ese día, como entre ellas. No sale en la bienvenida, en Armá tu plan, con «Datos de ejemplo» (`S.demo`), con el recorrido abierto (el que sale solo y el de «¿Cómo funciona esta pantalla?») ni mientras el recorrido de Hoy quedó a medias para retomarlo (la misma regla de las tarjetas de instalar y de copia). Si un recorrido empieza con el aviso en pantalla, el aviso se va; vuelve la próxima vez que se dibuja Hoy (al cambiar de pestaña o abrir la app), no al terminar el recorrido, para que la página no salte (6l G; 2.º revisor de la v7.93, hallazgos 1 y 2). Cerrarlo así no cuenta como «Entendido».
- **Textos (nuevos, ES aprobados por Wilmer con la maqueta; EN de quien construye):**
  | Clave | ES | EN |
  |---|---|---|
  | `k36_1` | No anotaste lo de {month} de {debt}. Revisá su saldo con tu estado de cuenta. | You didn't log {month} for {debt}. Check its balance against your statement. |
  | `k36_n` | No anotaste lo de {month} de {debts}. Revisá sus saldos con tu estado de cuenta. | You didn't log {month} for {debts}. Check their balances against your statements. |
  | `k36_see1` | Ver la deuda | See the debt |
  | `k36_seen` | Ver las deudas | See the debts |
  - «Entendido» es `sheet_ok`, que ya existe. {month} es el mes anterior con `monthName` (en minúscula en español, «octubre»). {debts} se arma con `andList` («Tarjeta BAC, Préstamo Popular y Carro»). Cada nombre pasa por `esc()` (regla 6).
- **Botones:** «Ver la deuda» abre la hoja de esa deuda (la de «Cambiar» y el historial); «Ver las deudas» lleva a la pestaña Deudas. Los dos y «Entendido» cierran el aviso por este mes.
- **Dónde se guarda:** `S.nudge.k36` = la fecha de hoy (`localISO()`) al cerrarlo. Como las otras fechas de `S.nudge`, es de este teléfono: no viaja por el respaldo ni entra al restaurar un archivo (v7.62, U3 3A).
- **No cambia ninguna cuenta.** No anota pagos ni mueve saldos.

### 6ak.3 · «Toca pagar el {día}» con el mes (K037 A)
- La tarjeta del pago de Hoy dice el día con el mes del calendario de hoy (el de «Pagos de este mes»): «Toca pagar el 5 de noviembre.» El 21 de octubre, con el del 5 sin anotar: «Toca pagar el 5 de octubre.»
- `focus_body`: ES «Toca pagar el {date}.», EN «Due on {date}.»; {date} con `date_dm` (ES «{day} de {month}», EN «{month} {day}») y el día de `ordDay(dueThisMonth(d))` (EN «November 5th»). Solo cambia la tarjeta de Hoy.

### 6ak.4 · Cómo se prueba (la escribe otro agente desde este texto, sin ver el código)
- 6ak.1: el ejemplo de arriba con ₡25,000 y con ₡40,000 (los números exactos); la quincena del PRO con el mismo ejemplo (−₡25,000 y −₡20,000); un caso «cubierto» con un pago a una deuda que estaba en `cov`; «Por pagar» igual a lo que falta en «Pagos de este mes» en estados al azar con pagos de más; sin pagos de más, todo igual que la v7.92. Tiene que fallar con la v7.92.
- 6ak.2: 1 nov con lo de octubre sin anotar (datos de ejemplo cargados como datos propios, sin `S.demo`): sale el aviso con las tres deudas; «Entendido» lo cierra y no vuelve al recargar ni el 15 nov; vuelve el 1 dic si sigue faltando lo de noviembre. Una deuda agregada en noviembre no sale. Con lo de octubre anotado no sale. Nombres con HTML se escapan. A 320 y 440, día y noche, sin desborde. Tiene que fallar con la v7.92.
- 6ak.3: «Toca pagar el 5 de noviembre.» el 2 nov, «Toca pagar el 5 de octubre.» el 21 oct, EN «Due on November 5th.». Tiene que fallar con la v7.92.

## 6al, v7.94 (3 nov, borrador) · Menos «hecho por AI»: rótulos en minúscula, montos centrados, ritmo y horas con propósito

Wilmer aprobó en el hilo de Diseño (2 nov 21:47Z y 3 nov 01:47:36Z), con la página https://claude.ai/artifact/ByLE7ShUPjwjfqAj2uvaLA. Fuente de las medidas: rama de Diseño `claude/investigacion-finerd` @ d359f38c, `docs/investigacion/2026-11-02/ai-design-check/` (LEEME y `herramientas/shots3.py`, que tiene el CSS exacto de las maquetas). Quedan igual: «Hola» en negrita, los títulos, las esquinas, los enlaces y las cajas dentro de tarjetas (esto último espera que Wilmer lo confirme con Diseño).

### 6al.1 · Rótulos de tarjeta en minúscula (reabre 6m.7)
- **Antes (6m.7):** «TU PRÓXIMO PAGO» y los rótulos de las tarjetas van en mayúscula; solo los de las cajitas van con mayúscula en la primera letra.
- **Ahora:** todos los rótulos van como están en el diccionario (mayúscula solo en la primera letra), incluido «Tu próximo pago»: `.eyebrow`, `.ach-g` (grupos de logros), `.stk-meta` (debajo del sticker) y `.tl-n small` (la lista «Cuando te pagan»). Sin espaciado extra entre letras. Tamaño `--t-rotulo` (14 px) y peso 650, como las cajitas (`.tl-n small` sigue en 700).
- CSS de la maqueta: `text-transform:none; letter-spacing:normal`. El diccionario no cambia: sus textos ya van con minúscula.
- Si a Wilmer le parece chico en beta-prueba, se pasa a 15 px (la otra maqueta, `ROT15`).

### 6al.2 · Montos centrados en su tarjeta
- Hoy el monto grande tiene 23 px de aire arriba y 10 abajo (medido por tinta a 440 px). Ahora queda con 16 y 16. Las cajitas crecen unos 7 px.
- CSS de la maqueta (`CEN`): `.card .big{margin:7px 0 10px}`, `.focus-card .eyebrow{margin-bottom:3px}`, `.focus-card .big{margin:3px 0 5px}`, `.cajita .num+.sub{margin-top:7px}`, `.dcar-amt{margin:3px 0 5px}`.
- **Corrección (revisor de la v7.94, 3 nov 04:38Z):** la maqueta se midió con los rótulos todavía en mayúscula. En minúscula, las letras con rabo («p», «g», «q») bajan la tinta del rótulo y el aire de arriba quedaba en 13,5 (y 9,5 en «Tu próximo pago»). Por eso: `.card .big{margin:9px 0 10px}` y `.focus-card .eyebrow{margin-bottom:5px}`. Medido por tinta con `montos.py` a 440, día: «Tu plan», «Lo que te queda», «Lo básico…», «Ahorro de emergencia» 15,5/15,5–16; «Debés en total» 18/16 (sin rabo); «Tu próximo pago» 11,5/11,5 (la maqueta de Diseño daba 12/12,5: ahí no es 16, es parejo). El criterio de 6al.5 no se afloja (2.º revisor, 3 nov 06:53Z): tarjetas dentro de 2 px de 16, con el borde adentro («Debés en total» da 18, justo en el borde; la maqueta daba 16/16). **«Tu próximo pago» no llega a 16:** queda parejo, 11,5 arriba y 11,5 abajo, como la maqueta de Diseño (12/12,5). Eso se le dice a Wilmer con la foto al entregar; si lo quiere en 16, es otro cambio. **La tinta depende de la letra:** se mide con la letra del contenedor (Inter, la más parecida a la del iPhone). Con la letra angosta (Liberation Sans) el aire de abajo da 19 en cualquier versión, así que esa medida no se corre con ella; las demás pruebas de medidas (que nada se salga ni se corte) sí corren con las dos letras.
- Ningún botón sale de pantalla ni se corta a 320, 360, 390 y 440 (botonestest y margenestest, con las dos letras).

### 6al.3 · Ritmo
- Dos huecos de 22 px pasan a 18: debajo del tarrito (`#jarHero`, margen abajo) y arriba de las puertas de Tu plata (`.doors.pf-doors`, margen arriba; la página de Diseño decía Progreso, pero esas puertas están en Tu plata).

### 6al.4 · Las horas con propósito (Hoy, cajita «Tu deuda, en horas de trabajo»)
- Debajo del número de horas sale una línea: **«{n} h menos desde que empezaste»** (sin punto, como las otras líneas de las cajitas) {n} = `hoursFloor()`, el mismo número del tarrito (capital pagado ÷ tu hora de trabajo, hacia abajo), con el formato de las horas (`hrs`).
- Sale cuando {n} es 1 o más. Sin salario («—») no sale.
- **Con {n} = 0 (ningún pago, o menos de una hora pagada):** «unos {m} meses de trabajo», con {m} = las horas de la cajita ÷ 173, redondeado (Wilmer, tarjeta «Meses de trabajo», 3 nov 03:54:43Z). Solo sale con {m} de 2 o más: con 0 o 1 la frase no calza («unos 1 meses») y no sale nada; un texto para un mes sería texto nuevo y espera a Wilmer. Sin salario o sin deudas con saldo no sale.
- Textos nuevos:
  | Clave | ES | EN |
  |---|---|---|
  | `h_down` | {n} h menos desde que empezaste | {n} h down since you started |
  | `h_months` | unos {m} meses de trabajo | about {m} months of work |
- El EN es de quien construye. No cambia ninguna cuenta.

### 6al.5 · Cómo se prueba (la escribe otro agente desde este texto, sin ver el código)
- 6al.1: el texto que se ve en pantalla de cada rótulo es igual al del diccionario (sin mayúsculas puestas por CSS) en las 4 pestañas, a 440, día y noche. Falla con la v7.93.
- 6al.2: aire arriba y abajo del monto (por tinta, con la letra del contenedor) dentro de 2 px de 16, borde adentro, en «Tu plan», «Debés en total», «Lo que te queda», «Lo básico hasta tu día de pago» y «Ahorro de emergencia»; «Tu próximo pago» parejo dentro de 1 px (`montos.py`). Falla con la v7.93 y con 7 px (13,5).
- 6al.3: los dos huecos miden 18 px. Falla con la v7.93.
- 6al.4: con los datos de ejemplo, la línea dice el mismo {n} que el tarrito; sin pagos dice «unos {m} meses de trabajo» con {m} = round(horas ÷ 173) (1,935 h dan 11), y no sale con {m} menor que 2; sin salario no sale; en EN también; a 320 no desborda. Falla con la v7.93.

## 6am, v7.94 (3 nov, borrador) · Pila: dos deudas del mismo tipo llevan dibujos distintos (reemplaza 6ai.4.2)

Wilmer probó la pila y vio el mismo dibujo dos veces seguidas (3 nov 03:45:17Z). La causa era 6ai.4.2: con los datos de ejemplo, «Préstamo Popular» y «Carro» son préstamos y en noviembre los dos daban k2. Eligió A, «Distintos», en la tarjeta del hilo de App (3 nov 03:49:57Z: «A y quiero que generes más imágenes entonces, por que la verdad no quiero imágenes repetidas»). Los dibujos nuevos los hace Diseño (regla 8); esta regla funciona con los que haya en cada lista.

### 6am.1 · La regla
1. Cada deuda tiene un **puesto** dentro de su tipo: 0, 1, 2… en el orden de `S.debts` (el orden en que se anotaron), contando todas las deudas de ese tipo, con o sin saldo. El puesto no depende de qué está pagado este mes: al anotar un pago, la tarjeta que sube conserva su dibujo.
2. El dibujo es el de índice (mes + puesto) % n, con el mes de `today()` de 0 a 11 y n la cantidad de dibujos de la lista del tipo. Con una sola deuda del tipo, sale lo mismo que en 6ai.4.1.
3. **Cuotas.** Las que el nombre manda (tele, refri, compu; 6ai.4.3) siguen con ese dibujo. Las demás cuotas sacan su puesto contando solo las cuotas sin nombre que mande, y rotan sobre la lista de cuotas sin los dibujos que ya tienen las cuotas con nombre que mande (si así la lista queda vacía, usan la lista entera).
4. Se repite solo si hay más deudas de un tipo que dibujos en su lista (hoy 6 de tarjeta, 6 de préstamo, 4 de cuotas), o con dos cuotas que el nombre manda al mismo dibujo (dos «tele»). Eso se acepta hasta que Diseño entregue más dibujos.
5. **Orden (revisor de la v7.94):** el puesto sale del orden de `S.debts`. Una deuda que entra al principio de la lista («Faltan de anotar» la pone primero) o una fusión del respaldo pueden mover el puesto de las otras y cambiarles el dibujo ese mes. Se acepta: no cambia ninguna cuenta y vuelve a ser estable con el orden nuevo. Los tipos que no tienen lista propia cuentan como préstamo, puesto incluido.
6. Todo lo demás de 6ai queda igual: rotación cada mes, recorte por tema, la banda.
- **Reemplaza** 6ai.4.2 («Dos deudas del mismo tipo llevan el mismo dibujo del mes»).

### 6am.2 · Cómo se prueba (la escribe otro agente desde este texto, sin ver el código)
- Con los datos de ejemplo en noviembre, «Préstamo Popular» y «Carro» dan dibujos distintos; anotar el pago de la de arriba deja la otra con su mismo dibujo de antes.
- 6 tarjetas: los 6 dibujos, sin repetir, en cada mes del año; la 7.ª repite la del puesto 0.
- Cuotas: «Tele Samsung», «Cocina» y «Lavadora»: la tele da c2 y las otras dos dan dibujos distintos entre sí y distintos de c2.
- Falla con la v7.93. La prueba vieja de la pila que pedía el mismo dibujo para dos deudas del mismo tipo se cambia a esta regla.

## 6an, v7.95 (3 nov) · La quincena en Tu plata: una cajita con un número, y el detalle al tocarla

Wilmer eligió «B con detalle» en la tarjeta «¿Cómo mostramos la quincena en Tu plata?» del hilo de App (3 nov 03:56:53Z; la tarjeta se mandó el 2 nov 20:28Z y se repuso el 3 nov 03:55Z). Texto de la opción: «Una cajita con un solo número. Al tocarla abre la hoja en cajitas de A. No se pierde nada.» Maqueta que vio (B): `/mnt/project-files/app/quincena-simple/B-dia.png` y `B-noche.png`.

### 6an.1 · Lo que cambia
1. **Antes (6ad, v7.87):** debajo de «Tu mes», el rótulo «Por quincena», dos cajitas («Primera» y «Segunda», cada una con «queda») y, debajo, la frase «Pasá {amount} de la otra quincena.» o «Esta quincena no alcanza por {amount}.».
2. **Ahora:** una sola cajita, la de la quincena de hoy (del 1 al 15, o del 16 al fin de mes, por la fecha de hoy, `Q.h`), sin el rótulo «Por quincena» encima y sin la frase debajo.
   - Rótulo: «Esta quincena · del 1 al 15» o «Esta quincena · del 16 al fin de mes».
   - Número: el de la cajita de hoy de 6ad (`q1'` o `q2'`, con `pfSigned`, como en la maqueta: «−₡100,000»). Del 16 en adelante cambia en 6an.4; del 1 al 15, en 6an.5.
   - Línea chica: «te falta» si el número es menor que 0; si no, «te queda».
   - Se toca y abre la hoja de la quincena de hoy (`shQuin`) sin cambios: las dos quincenas en sus cajas, con Entra, Sale, «Otros» o lo que te pasaste, Te queda, y la frase «Pasá…» o «Esta quincena no alcanza…». Así no se pierde nada.
3. **No cambia ninguna cuenta.** Los números son los mismos de 6ad y 6ak.1; solo se muestra uno afuera. (Cambia en 6an.4: del 16 en adelante la cajita resta lo que faltó en la primera. Cambia en 6an.5: del 1 al 15 resta lo que va a faltar en la segunda.)
4. Sale en los mismos casos que hoy (`proQuin()` distinto de `null`: quincena encendida, salario y lo básico).

### 6an.2 · Textos nuevos (ES de la maqueta que vio Wilmer; EN de quien construye)
| Clave | ES | EN |
|---|---|---|
| `pf_qn1` | Esta quincena · del 1 al 15 | This half · 1st to 15th (cambia en 6an.4: This paycheck) |
| `pf_qn2` | Esta quincena · del 16 al fin de mes | This half · 16th to end of month (cambia en 6an.4: This paycheck) |
| `pf_q_falta` | te falta | short |
| `pf_q_queda` | te queda | left |
- Dejan de usarse afuera (siguen en el diccionario si otra parte los usa): `pp_q_eb` sobre las cajitas, `pp_q1s`, `pp_q2s`, `pf_q_left` y la frase debajo (`pfQPh`).

### 6an.3 · Cómo se prueba (la escribe otro agente desde este texto, sin ver el código)
- El 10 de un mes: una sola cajita, rótulo «Esta quincena · del 1 al 15», número igual a la caja «Del 1 al 15» de la hoja (su «Te queda»; cambia en 6an.5 si la segunda va a quedar corta); el 20: «del 16 al fin de mes» y la caja de la segunda (cambia en 6an.4 si la primera quedó corta). Con número menor que 0, «te falta»; con 0 o más, «te queda». En EN también.
- Tocarla abre la hoja con las dos cajas y la frase, si la hay. Fuera de la hoja no hay frase «Pasá…» ni «Esta quincena no alcanza…».
- Sin quincena encendida, no hay cajita. A 320 y 440, día y noche, sin desborde y sin errores de consola. Falla con la v7.94.
- Las pruebas viejas que buscan `#pfQ1`, `#pfQ2` o `#pfQPh` en Tu plata se ponen al día en el mismo commit, citando 6an.

### 6an.4 · Cambios después de las revisiones (Wilmer, 3 nov 14:29:15Z y 14:29:17Z, dos tarjetas del hilo de App)
1. **La segunda quincena arrastra lo que faltó en la primera** (tarjeta «¿Qué dice la cajita de la quincena si la primera quedó corta?», opción «A · Arrastra lo que faltó»). Lo halló el revisor 2 de la v7.95: con ₡600,000 en «Otros» el día 10, arriba decía «No alcanza por ₡30,000» y la cajita del 16 en adelante decía «₡280,000 te queda».
   - Del 1 al 15 (`Q.h` = 1): el número es `q1'`, como en 6an.1 (cambia en 6an.5: `q1' + mín(0, q2')`).
   - Del 16 al fin de mes (`Q.h` = 2): el número es `q2' + mín(0, q1')`. Solo se arrastra lo que faltó; lo que sobró en la primera no se suma. Ejemplo de la tarjeta: `q1'` = −₡310,000 y `q2'` = ₡280,000 dan −₡30,000, «te falta».
   - «te falta» si el número es menor que 0; si no, «te queda» (igual que 6an.1).
   - La hoja (`shQuin`) no cambia: cada caja sigue con su propio «Te queda» y la frase de 6ad. Por eso, del 16 en adelante y con la primera corta, la cajita y la caja «Del 16 al fin de mes» de la hoja dan números distintos; la diferencia es la caja de la primera, que se ve al lado.
   - Es regla de cálculo: pasa por Revisión (xhigh) después de construir.
2. **Inglés** (tarjeta «¿Cambio «This half» por «This paycheck» en inglés?», «Sí»): `pf_qn1` = «This paycheck · 1st to 15th» y `pf_qn2` = «This paycheck · 16th to end of month», como el resto de la quincena en inglés («By paycheck», «This paycheck is short»). El español no cambia.
3. **Cómo se prueba** (otro agente, desde este texto): el 20 con `q1'` < 0 la cajita da `q2' + q1'` con «te falta» o «te queda» según el signo; con `q1'` ≥ 0 da `q2'`; el 10 da `q1'` aunque la segunda esté corta (cambia en 6an.5); el 15 y el 16 en el borde; la hoja sigue con sus dos «Te queda» sin cambio; los dos textos EN. Falla con la v7.95 de antes de este cambio.

### 6an.5 · v7.97 · Del 1 al 15 la cajita también toma en cuenta la segunda quincena (Wilmer, 4 nov 00:46:23Z)
Tarjeta del hilo de App «¿Del 1 al 15 la cajita también toma en cuenta la segunda quincena?», opción «A · Sí, igual que del 16». Lo halló la Revisión de 6an.4 (`revision/v795-6an4-revision-2026-11-03.md`, hallazgo 1): del 1 al 15, con la segunda quincena corta, arriba decía «No alcanza por ₡150,000» y la cajita «₡150,000 te queda».
1. Del 1 al 15 (`Q.h` = 1): el número es `q1' + mín(0, q2')`. Es lo mismo que el menor entre esta quincena y el mes: la cajita nunca dice más de lo que queda en el mes. Ejemplo de la tarjeta: `q1'` = ₡150,000 y `q2'` = −₡300,000 dan −₡150,000, «te falta». Con `q2'` ≥ 0 el número sigue siendo `q1'`, como antes.
2. Del 16 al fin de mes no cambia (6an.4: `q2' + mín(0, q1')`). Lo que sobra en una quincena no se suma a la otra en ninguna de las dos mitades.
3. «te falta» si el número es menor que 0; si no, «te queda». No hay texto nuevo. La hoja (`shQuin`) no cambia: cada caja sigue con su «Te queda». Del 1 al 15, con la segunda corta, la cajita y la caja «Del 1 al 15» de la hoja dan números distintos; la diferencia es la caja de la segunda, que se ve al lado. *(La frase «Esta quincena no alcanza…» de la hoja, en ese caso, la quita 6an.6.)*
4. Es regla de cálculo: pasa por Revisión (xhigh) después de construir.
5. Cómo se prueba (otro agente, desde este texto): el 10 con `q2'` < 0 la cajita da `q1' + q2'` con «te falta» o «te queda» según el signo; con `q2'` ≥ 0 da `q1'`; el 15 y el 16 en el borde; del 16 en adelante igual que 6an.4; la hoja sin cambio *(la frase la cambia 6an.6)*; ES y EN. Falla con la v7.96.

### 6an.6 · v7.97 · Del 1 al 15, con la segunda corta, la hoja no dice «Esta quincena no alcanza…» (Wilmer, 4 nov 02:28:02Z)
Tarjeta del hilo de App «¿Qué hacemos con la frase de la hoja cuando las dos quincenas quedan cortas?», opción «A · Quitar la frase en ese caso» (página https://claude.ai/artifact/MMmnZn9goQeHwvWBEywmps). Lo halló la Revisión de 6an.5 (`revision/v797-6an5-revision-2026-11-04.md`, hallazgo 1): el 10 de octubre, con ₡1,150,000 al mes (₡700,000 en la primera), lo básico ₡800,000, ahorro ₡100,000 y ₡400,000 en «Otros» el 8, la cajita decía «−₡150,000 te falta» y la frase de la hoja «Esta quincena no alcanza por ₡100,000.».
1. Del 1 al 15, la frase N10 (`pf_q_short`, 6ad.2) sale solo si `q2'` ≥ 0. Si `q2'` < 0 no sale: arriba ya dice «No alcanza por», con el mismo número que la cajita. Es el único caso en que la frase chocaba con la cajita.
2. No cambia: «Pasá…» (`move`), las dos cajas de la hoja, la cajita, el número de arriba, del 16 en adelante (la frase no sale nunca, 6ad.2). No hay texto nuevo.
3. Cómo se prueba (otro agente, desde este texto): el 10 con `q1'` < 0 y `q2'` < 0 la hoja no tiene la frase; con `q1'` < 0 y `q2'` ≥ 0 sin «Pasá» la frase sigue y dice `−q1'`; con «Pasá» no cambia; del 16 nunca sale; ES y EN. Falla con la v7.97 de antes de este cambio (8807aa86). La frase, como antes (6q.3 N10), también necesita `q1` ≥ 0 en el plan: con `q1` < 0 no sale (nota de la Revisión, `revision/v797-6an6-revision-2026-11-04.md`, hallazgo 4).
4. Pasa por Revisión (xhigh).

## 6ao, v7.95 (3 nov) · Arreglo: el nombre de la meta va en minúscula a media frase
- Hallado en la v7.93 (beta-prueba, datos de ejemplo, Progreso; revisor de las maquetas de narrativa, 3 nov): «Faltan 117 h para Un mes de trabajo.». En inglés pasaba lo mismo: «117 h to go for A month of work.».
- Ahora, en `jar_left` y `jar_left_one` (la frase debajo del tarrito), el nombre de la meta (`ms_*`) entra con la primera letra en minúscula: «Faltan 117 h para un mes de trabajo.», «117 h to go for a month of work.». El diccionario no cambia: los nombres siguen con mayúscula donde van solos (la cajita «Siguiente logro», los logros).
- Se buscó el mismo error en las otras frases que meten un nombre de meta o de logro: «Logro nuevo: {name}» y «¡Se llenó! Ganaste: {name}.» van después de dos puntos, como título, y se quedan con mayúscula; `next_ms` no se usa. Los nombres de deudas los escribe la persona y no se tocan.
- Prueba: con los datos de ejemplo, en Progreso, la frase dice «para un mes de trabajo» en ES y «for a month of work» en EN; falla con la v7.94.

## 6ap, v7.95 (3 nov) · El ejemplo gris del nombre de la deuda, sin marca (K056)
- Wilmer eligió «Sí, sin marca» (tarjeta del hilo de App, 3 nov 06:46:17Z). `name_ph`: ES «Tarjeta, préstamo, carro…» (antes «Tarjeta BAC, préstamo, carro…»), EN «Card, loan, car…» (antes «BAC card, loan, car…»).
- No cambia la deuda «Tarjeta BAC» de los datos de ejemplo (la hoja que Wilmer aprobó). Esa, si se cambia, va con su propia propuesta y foto.
- Prueba: el campo de nombre de una deuda nueva muestra el ejemplo nuevo en ES y EN; falla con la v7.94.

## 6aq, v7.95 (3 nov) · Pila: 11 dibujos nuevos, 9 por tipo (P088)
- Wilmer pidió más dibujos para que no se repitan (3 nov 03:49:57Z) y eligió el paquete de Diseño: «11» (04:43:44Z), la pulpería A (04:40:44Z) y la mesita de la entrada sin tarjeta (04:24:19Z). Origen: rama `claude/investigacion-finerd` @ 59e1f731, `docs/investigacion/2026-11-03/pila-mas/final/` (día y noche a 1200×896, `recortes.json`). El código no dibuja (regla 8): solo integra con `herramientas/pila_v791.py`, con los 16 de antes y los 11 nuevos juntos.
- Listas (reemplazan las de 6ai.3):
  - tarjeta: t3, t5, t6, t7, t8, t9b, **t10** (farmacia), **t11** (pizarra de corcho), **t12** (mesita de la entrada).
  - préstamo: p2, p3, p4, j, k2, l2, **p7** (segundo piso), **p8** (pulpería), **p9** (techo nuevo).
  - cuotas: cuotas, c2 (tele), c3 (refri), c4 (compu), **c5** (caja abierta), **c6** (plan de pagos), **c7** (bolsas en la silla), **c8** (paquete envuelto), **c9** (caja entrando por la puerta).
- Recortes: los de `recortes.json` de cada paquete (los 11 nuevos usan el mismo de día y de noche).
- **Cuotas sin nombre que mande (cambia 6am.1.3):** rotan solo entre los dibujos sin aparato (cuotas, c5, c6, c7, c8, c9). Así una «Lavadora» ya no sale con la tele, que es para lo que se hicieron los nuevos. Las cuotas con nombre (tele, refri, compu) siguen con su dibujo.
- Con 9 por tipo, la regla de 6am (mes + puesto) no repite en la pila hasta la 10.ª deuda de un tipo (la 7.ª en cuotas sin nombre), y de un mes a otro un dibujo vuelve cada 9 meses (6 en cuotas sin nombre).
- Peso: los 11 nuevos suman unos 1,3 MB en la app; se mide al integrar.
- Prueba: cada dibujo nuevo sale en la banda en su mes y puesto, de día y de noche, con su recorte; «Lavadora», «Cocina» y otras cuotas sin nombre nunca dan c2, c3 ni c4; las pruebas de la pila (`pila.py`, `am.py`) se ponen al día con las listas nuevas. Falla con la v7.94.

## 6ar, v7.95 (3 nov) · Los pasos para instalar en iPhone, como en las grabaciones de Wilmer (P014)
- Wilmer grabó los pasos en Chrome (3 nov 03:56:20Z) y en Safari (04:43:39Z), con el iPhone en inglés. En Safari el menú es ≡ dentro de la barra de la dirección (no «···»); en los dos, «Add to Home Screen» sale hasta después de «View More».
- Eligió «Sí, así» (tarjeta, 07:46:02Z). Textos:
  | Clave | ES | EN |
  |---|---|---|
  | `inst_s1` | 1. Tocá Compartir. Si no lo ves, tocá ≡ o «···» y después Compartir. | 1. Tap Share. If you don't see it, tap ≡ or “···”, then Share. |
  | `inst_s2` | 2. Si no ves «Agregar a inicio», tocá «Ver más». Después tocá «Agregar a inicio». | 2. If you don't see “Add to Home Screen”, tap “View More”. Then tap “Add to Home Screen”. |
  - El paso 2 es el de la primera tarjeta (la que se quitó para juntar los dos pasos); la segunda lo acortó por espacio. `inst_s3` no cambia.
- Los nombres en español («Compartir», «Ver más», «Agregar a inicio») no se vieron en pantalla: las grabaciones son en inglés. No comprobado en iPhone en español.
- Prueba: la hoja de «Cómo» de la tarjeta de instalar dice los pasos nuevos en ES y EN, a 320 sin desborde; falla con la v7.94.

## 6as, v7.96 (3 nov) · La tarjeta de los datos de ejemplo, sin marca (K056)
Wilmer eligió «B · «Tarjeta», sin marca» en la tarjeta «¿La tarjeta de los datos de ejemplo se llama «Tarjeta BAC» o «Tarjeta»?» del hilo de App (3 nov 16:54:42Z), con las fotos de https://claude.ai/artifact/EK5c5hRxVMgAAqpvJ587fx. Antes, quien construye había dejado el nombre sin preguntar (6ap); el tablero lo vio (K056).
- **Qué cambia:** la deuda `d1` de los datos de ejemplo (`sample()`) se llama «Tarjeta» en vez de «Tarjeta BAC». Es un dato, no una frase del diccionario: sale igual en español y en inglés.
- **Qué no cambia:** los montos, la tasa, el mínimo, el día de pago y el id `d1`; los otros dos ejemplos («Préstamo Popular» y «Carro»); los escenarios de ejemplo de Ajustes. Quien ya cargó los datos de ejemplo guarda su copia con el nombre viejo hasta que los cargue otra vez.
- Los ejemplos de este spec que dicen «Tarjeta BAC» son de antes y no se reescriben.
- **Pruebas:** las que buscan «Tarjeta BAC» en pantalla con los datos de ejemplo se ponen al día en el mismo cambio (otro agente). Una prueba nueva: con `loadDemo('base')`, en Hoy, Deudas, Tu plan, Tu plata y Progreso no aparece «BAC» y sí «Tarjeta», en ES y EN; falla con la v7.95.

## 6at, v7.96 (3 nov) · Dos arreglos que devuelven lo que el spec ya decía
Salieron al clasificar las pruebas viejas en rojo (`/mnt/project-files/revision/pruebas-rojas-triage-2026-11-03.md`). No hay texto ni regla nueva: la app vuelve a cumplir lo aprobado.
1. **«Logro nuevo» después del último «Ya pagué» (6z.9, 6l T8 E14).** Desde la v7.91, al anotar desde la tarjeta de Hoy un pago que gana un logro (por ejemplo el último del mes, «Un mes al día»), el aviso del logro sale 2 ms antes que «Pago anotado…» y este lo tapa: el logro queda ganado pero el aviso nunca se ve. Arreglo: si un aviso que no es de logro llega mientras uno de logro está a la vista, el de logro vuelve a la fila y sale cuando el otro se va (lo mismo que 6z.9 ya pedía en el otro orden). Prueba: `pruebas/v7831/aviso_pago.py` (de otro agente, falla con la v7.95). Vuelve a la fila **una sola vez**: si otro aviso lo tapa de nuevo cuando sale por segunda vez, ya no vuelve (sin este tope, cada aviso nuevo lo traía otra vez y el mismo logro salía tres veces; lo halló `pruebas/v751/r10-03.py` c4). Un logro que se gana de nuevo después de deshacer cuenta como nuevo. Antes de salir, el aviso mira que el logro siga ganado: si en la espera se deshizo el pago que lo ganó, o se borró todo, no sale (lo halló el segundo revisor de la v7.96: «Logro nuevo: Un mes al día» salía después de deshacer el último pago; con «Primer pago extra» pasaba ya en la v7.95). Un mismo logro no espera dos veces en la fila: si se deshace el pago y se vuelve a anotar mientras el aviso espera, sale una sola vez (lo halló el tercer revisor: salía dos veces seguidas). Si el recorrido empieza mientras un aviso de logro está a la vista o en la fila, ese aviso espera al final del recorrido (6e8 B) y sale como aviso de logro. Si el recorrido lo cortó a la vista, esa espera cuenta como su vuelta: si después lo tapan, ya no vuelve (así sale dos veces como máximo, tres si ya lo habían tapado antes del recorrido). Si llegó a la fila sin haberse visto, conserva su vuelta (lo halló el revisor de la v7.96: el recorrido lo convertía en un aviso común y el logro quedaba marcado como ya vuelto).
2. **La etiqueta D del recorrido, a la mitad del número (6l N, opción C).** Desde la v7.94 (márgenes de `.card .big`, 6al.2) la etiqueta «Esto pagás / al mes» quedó 5,2 px más abajo que el centro del número a 375, 390 y 430 (el tope es 1,5). Arreglo: su margen de arriba pasa de 8 px a −3 px; da −0,34 px, lo mismo que la v7.93. A 320 no cambia (la etiqueta va debajo). Prueba: `pruebas/etiquetadtest.py` (falla con la v7.95).

## 6au, v7.96 (3 nov) · «Ya pagué» a 320 de ancho: se queda el dibujo
Wilmer eligió «B · Como está» en la tarjeta «¿Quitamos el dibujo de la pila en los teléfonos de 320 de ancho?» del hilo de App (3 nov 20:23:26Z), con las fotos de https://claude.ai/artifact/BMrgDBurmwt6ps9PLgBLGH.
- A 320 de ancho (en la práctica, el iPhone SE de primera generación) la pila de Hoy sigue con su dibujo, y «Ya pagué» puede quedar en parte bajo las pestañas: hay que bajar un poco para tocarlo. Medido en Chromium con la app instalada (20 px arriba, 0 abajo): 9 px tapados con los datos de ejemplo; con la medida de 6m.1 c (47 arriba y 34 abajo), 70. Viene del dibujo (v7.91) y de «Toca pagar el {día} de {mes}» en dos renglones (v7.93).
- Esto reemplaza, solo a 320 de ancho y solo para «Ya pagué» en la pila de Hoy, lo que pedían 6m.1 c («cabe entero arriba de las pestañas») y 6ai.1.3 («a 320 × 568 «Ya pagué» queda entero»). De 360 de ancho en adelante sigue valiendo: tiene que caber entero.
- Pruebas: `v764/q08` y `v765/t65-nombre` dejan de exigirlo a 320 y lo siguen exigiendo de 360 en adelante (otro agente; se cita 6au).

## 6aw, v7.99 (4 nov) · Hojas con campos y el teclado; el nombre del grupo como texto (navegación, pasos 3 y 5)

### 6aw.1 · Decidido (con la hora)
- Wilmer aprobó el paquete de navegación (29 oct, 17:50:34Z y 18:21:59Z: «Sí, estoy de acuerdo con la propuesta… hagámoslo y luego decidimos»). Sus pasos 3 y 5 (`PARA-APP.md`, rama de Diseño): «Toda hoja con campos: no se cierra al arrastrar si hay algo escrito; si con teclado no cabe, sube hasta arriba con «Guardar» y el total encima del teclado» y «En «Cuánto va a cada grupo»: el nombre del grupo se ve como texto y no como segunda caja (maqueta m-1-nuevo)».
- El total encima del teclado: Wilmer eligió A (29 oct, 15:48:00Z; fotos en `/mnt/project-files/app/teclado-29oct/`).
- Orden después de la v7.98 (relevado por la directora, 4 nov 15:38Z): navegación, después Progreso, después la ronda adversarial.

### 6aw.2 · Qué cambia
- **a. Una hoja con algo escrito no se cierra al arrastrar.** Vale para toda hoja que no es pantalla (6v) y tiene campos (`input`, `textarea` o `select`). «Algo escrito» quiere decir que el valor de algún campo es distinto del que tenía cuando la hoja se abrió o se volvió a dibujar. Al arrastrar, la hoja sigue al dedo y al soltar vuelve a su lugar, aunque se haya arrastrado más de 90 px. Sin nada escrito, se cierra como hoy. La X, «‹ Atrás», Esc y tocar afuera cierran como hoy.
- **b. Con el teclado abierto, la hoja termina encima del teclado.** El teclado está abierto cuando un campo de la hoja tiene el foco y lo visible (`visualViewport`) es al menos 120 px más bajo que la pantalla. Entonces:
  - el borde de abajo de la hoja queda en el borde de arriba del teclado;
  - si la hoja no cabe, sube hasta arriba de lo visible (con 8 px de aire) y se desliza por dentro;
  - la fila del botón principal (la primera fila de botones que se ve y tiene un botón lleno, no uno suave; por ejemplo «Guardar», no «Quitar») queda pegada abajo, encima del teclado, mientras se escribe;
  - el campo con el foco queda a la vista, entre el título y esa fila: al abrir el teclado, al pasar a otro campo y al escribir (si algo de arriba lo empujó, como el aviso de intereses en «Ya pagué»). Un aviso de `visualViewport` sin cambio de campo no mueve la hoja, para que la persona pueda subirla y ver otra cosa (revisor 2, 4 nov).
  Al cerrar el teclado, la hoja vuelve a como estaba. Con acercamiento de dos dedos (`visualViewport.scale` distinto de 1) no se mueve nada, como en 6m (P15).
- **c. Las pantallas (6v) también terminan encima del teclado.** En «Cuánto va a cada grupo» la fila «Lo básico al mes» con el total queda pegada encima del teclado, como en la foto A. «Guardar» se queda en su lugar, al final, como en la foto A.
- **d. El nombre del grupo, como texto.** En «Cuánto va a cada grupo» el nombre se ve como texto gris (`--muted`, como en la maqueta), con una raya de puntos debajo, del ancho del nombre, y sin caja (sin borde y sin fondo). Se puede tocar en 44 px de alto aunque el texto mida menos. Si el nombre no cabe (30 letras a 320), termina en «…» hasta que se toca. El ancho se vuelve a medir cuando llega la letra. Es el mismo campo de hoy: se toca, se escribe y se guarda igual (máximo 30 letras; vacío, muestra el nombre de siempre en gris). Con el foco, se ve como los otros campos, con borde y anillo, para que se note que se está escribiendo. Esto reemplaza, solo para el nombre, la 3A de la v7.80.1 (Wilmer, 29 oct, 08:14:42Z: el borde y el fondo de los otros campos).

### 6aw.3 · Decisiones de quien construye [99-Q] (sin pregunta; Wilmer las puede cambiar)
- **99-Q1. Tocar afuera sigue cerrando** una hoja con algo escrito. Lo aprobado habla solo de arrastrar. Si Wilmer quiere que tampoco cierre tocar afuera, es otra pregunta.
- **99-Q2. En «Cuánto va a cada grupo», solo el total va encima del teclado**, como en la foto A que eligió Wilmer. Con el teclado abierto quedan unos 578 px a 440 × 956; con el total y «Guardar» juntos pegados abajo se perderían unos 80 px más de grupos.
- **99-Q3. La línea «Hoy tenés … de lo básico»** se queda (6v.2 f: el contenido no cambia). La maqueta no la muestra porque en sus datos los grupos ya suman lo básico, y entonces la app tampoco la muestra.

### 6aw.4 · Textos
No hay frases nuevas.

### 6aw.5 · Cómo se prueba (la prueba la escribe otro, desde este texto y sin ver el código)
- **a.** En «Ya pagué», «Anotar un pago extra», «Gasto del año» y la de un grupo del PRO: con un monto escrito, arrastrar 200 px hacia abajo deja la hoja abierta y en su lugar; sin escribir nada, la cierra. Escribir y volver al valor de antes cuenta como nada escrito. Un `select` cuenta solo si la persona lo cambió: el valor de antes se toma cuando lo toca (recibe el foco), porque algunas hojas eligen la opción desde el código al abrirse (en «Anotar un pago extra» la deuda ya viene elegida y eso no es «algo escrito»). Una pantalla no se cierra al arrastrar, como en 6v.
- **b.** Con un teclado simulado de 378 px a 440 × 956 (un `visualViewport` falso con `height` 578 y su evento `resize`) y el foco en un campo: el borde de abajo de la hoja está a 378 px ± 1 del borde de abajo de la pantalla; su borde de arriba no queda arriba de 0; el botón principal se ve entero entre 0 y 578; en «Ya pagué» con «Cambiar intereses o fecha» abierto, también. Al quitar el teclado simulado, la hoja vuelve a terminar abajo.
- **c.** En «Cuánto va a cada grupo» con el teclado simulado y el foco en el primer monto: la fila de `#bgSum` se ve entera justo encima del teclado; al escribir un monto, el total cambia ahí.
- **d.** El nombre del grupo sin foco: sin borde visible y fondo transparente, raya de puntos debajo, y su ancho no pasa del ancho del texto más 16 px. Con el foco, el borde se ve. Escribir otro nombre y «Guardar» lo guarda, como hoy.
- **e.** Cada prueba falla con la v7.98. Se mide a 320, 390 y 440, de día y de noche, en español y en inglés. Al día: `botonestest`, `margenestest`, `v710` y las que midan estas hojas. Caché `homecoming-v7.99`.
- **No comprobado en iPhone:** el teclado de verdad (alto, la barra de arriba con ∧ ∨ ✓, y cómo Safari corre lo visible al tocar un campo), ni en Android.

## 6ax, v7.99 (4 nov) · La bienvenida sin «Tu compañero financiero»
- **Decidido:** Wilmer, 4 nov, 15:43:49Z, probando la v7.98: «en la bienvenida vida el texto de tu compañero financiero está cortado, creo que es mejor quitarlo y ya».
- **Qué cambia:** el paso 0 de la bienvenida ya no muestra la línea de arriba del título (`ob_eyebrow`, «Tu compañero financiero» / «Your financial companion»). El título «Tu ritmo. Tu plan.» queda primero en la calle. Las claves `ob_eyebrow` salen del diccionario en español y en inglés, porque ningún otro lugar las usa, y sale su regla de animación. La escena toma el alto que queda (6p Q, `bzMide`), sin otro cambio.
- **Arreglo que va con esto (revisor 2, 4 nov):** la calle medía el texto una sola vez y lo centraba sin holgura. Si el texto crecía después (por ejemplo, cuando la letra del teléfono llega tarde), se cortaba la primera línea por arriba. Esa pudo ser la causa del corte que vio Wilmer; no está comprobado en el iPhone. Ahora el texto se centra con margen automático, así que si crece se corta abajo y no arriba, y un `ResizeObserver` vuelve a medir la escena cuando el texto cambia de alto. Con la letra del contenedor no cambia nada (medido a 320, 390 y 440).
- **No hay frases nuevas.**
- **Cómo se prueba (la escribe otro):** en el paso 0, a 320, 390 y 440, de día y de noche, en español y en inglés, no hay `.eyebrow` en `.bz-texto` ni el texto de la clave vieja en pantalla; el diccionario no tiene `ob_eyebrow`; «Empezar» se ve entero; falla con la v7.98. Al día: `v772test` (su lista de claves de la bienvenida).
- **No comprobado en iPhone:** en Chromium la línea no salía cortada (foto a 440 y 320 del 4 nov); Wilmer la vio cortada en su iPhone.

## 6ay, v7.99 (4 nov) · El carro pasa también de noche, con los focos (P101)
- **Decidido:** Wilmer, 4 nov, 15:50:42Z: «alguien que nunca lo use en modo día, no va a ver el carro». Eligió «Carro de noche con focos» en la tarjeta de App (15:58:31Z). Cambia 6p («de noche… no pasa el carro»).
- **Arte:** Diseño, con Weave (regla 8), rama `claude/investigacion-finerd` b95eba4a, `docs/investigacion/2026-11-04/carro-noche/`. Ocho piezas nuevas en `app/stk/`: `barrio-carro-{cuerpo,rueda-tras,rueda-del,salpica-1..4}-noche.png`, cada una del mismo tamaño y recorte que la de día, y `barrio-carro-luz-noche.png` (el haz de los focos, el charco de luz en la calle y el brillo del stop). El pozo de los guardabarros es el mismo de día. Las piezas van igual byte por byte a las de Diseño.
- **Qué se ve:** de noche, el carro pasa igual que de día: una vez por minuto, en 6,9 s, de derecha a izquierda, cae en el hueco y salpica. La luz va delante del carro, hacia donde va. Con «reducir movimiento» no pasa, de día ni de noche.
- **Cómo está hecho:** al final de la capa de noche (`.bz-capa.bz-noche`) va una copia del bloque del carro de día (`.bz-espejo` con `.bz-carro` y las salpicadas), con las piezas `-noche`. La luz va en su propia copia del espejo y del carro (`.bz-espejo.bz-luz-e`, con el mismo movimiento y el mismo recorte), justo antes del carro de noche, en un `.bz-carro-c` (`left:-4.1%;top:36.774%;width:165.593%`), así que salta con el carro en el hueco. Ese espejo lleva `mix-blend-mode:screen`, para que la poza se siga viendo debajo (recomendación de Diseño). Dentro del carro la mezcla no funcionaba: los `transform` la aislaban y la luz tapaba la poza (lo encontró el revisor el 4 nov; medido en Chromium, de noche a 440 × 956 con la animación congelada a los 5,3 s: con la luz aparte, «screen» y «normal» difieren en unos 12 600 píxeles de la foto; dentro del carro, en unos 740, solo en una franja al pie del carro). La entrada de la bienvenida no espera al carro de noche, que pasa a los 4 s.
- **Decidido también:** el charco de luz salta con el carro en el hueco y la luz va con `screen`, como recomendó Diseño (Wilmer, chat del project, 4 nov 18:05:11Z: «Ok aprobado todo esto», después de ver el carro de noche; lo relevó la directora).
- **El service worker** guarda también las 8 piezas nuevas, cada una por separado, como las demás de la calle (6av).
- **Peso:** 586 KB más de PNG, que se bajan solo con la bienvenida.
- **Cómo se prueba (la escribe otro):** de noche, a 440, 390 y 320, con las animaciones congeladas durante la pasada (por ejemplo a los 6 y 7 s de abrir): el carro de noche se ve, con las piezas `-noche` y la luz con `screen`; el de día no se ve. De día, al revés. Con «reducir movimiento», ninguno. Las 8 piezas son iguales byte por byte a las del paquete de Diseño, y están en la lista del service worker. Falla con la v7.98.
- **No comprobado en iPhone.**

## 6az, v7.100 (4 nov) · El recorrido de Progreso y el del PRO (P103 y P045 paso 4)

### 6az.1 · Decidido (con la hora)
- Propuesta: `/mnt/project-files/app/tour-propuesta-v799/PROPUESTA.md` (revisada por Fable en dos rondas: `/mnt/project-files/revision/tour-propuesta-revisor-2026-11-04.md`). Wilmer, chat del project: «Ok aprobado todo esto» (4 nov 18:05:11Z) y, al preguntarle si incluía el tour, «Sip incluso» (19:15:11Z), con lo recomendado. «Prefiero ver el tour vivo que leerlo» (19:15:23Z): se sube a beta-prueba para que lo vea, y lo que cambie va en la versión siguiente.
- Los textos del PRO son los aprobados el 29 oct (3A), en español y en inglés (página de Diseño https://claude.ai/artifact/AZDMhUpT1ApyaVVi49dktH y `PARA-APP.md`, punto 4).
- **Volver a mostrar los recorridos nuevos a quien ya vio los viejos:** Wilmer eligió «No» (4 nov 21:09:07Z, tarjeta en el hilo de App). Ver 6az.5.
- **«Pegar lo del banco» en la beta (tarjeta P102):** Wilmer eligió «Esconderlo hasta después» (4 nov 21:19:02Z, hilo de App). Se esconde en Tu plata, con el PRO y sin él (6az.8). Con el botón escondido el recorrido del PRO tiene 3 pasos (el 4 no sale) y ningún recorrido habla de pegar.

### 6az.2 · Hoy, Deudas y Tu plata
No cambian.

### 6az.3 · Progreso: 4 pasos
| Paso | Ilumina | Texto |
|---|---|---|
| 1 | La tarjeta del tarrito entera (`#jarHero`: dibujo, horas, «Faltan…» y la barra) | El de hoy: `ct_prog1_t` / `ct_prog1_b` |
| 2 | «Tu lista» (`#tuLista`). Si no hay (sin deudas), el paso no sale | **Nuevo** `ct_prog_tl_t`: «Tu lista» / «Your list»; `ct_prog_tl_b`: «Tus deudas en el orden de tu plan, y cuándo terminás cada una.» / «Your debts in your plan's order, and when you finish each one.» |
| 3 | La tarjeta «Ahorro de emergencia» entera, desde el rótulo hasta «Agregué» y «Usé» | **Nuevo** `ct_prog_fd_t`: «Tu ahorro de emergencia» / «Your emergency savings»; con lo básico anotado, `ct_prog_fd_b`: «Cuando metás o saqués plata del ahorro, anotalo aquí. Las marcas son 1, 2 y 3 meses de lo básico.» / «When you add or take money from your savings, record it here. The marks are 1, 2 and 3 months of your essentials.»; sin lo básico, `ct_prog_fdn_b`: «Cuando metás o saqués plata del ahorro, anotalo aquí.» / «When you add or take money from your savings, record it here.» |
| 4 | Con pagos anotados, «Deshacer el último pago»; sin pagos, la fila «Tus logros» (`#stkCard`) | Los de hoy: `ct_prog2_t` / `ct_prog2_b`, o `ct_prog2b_t` / `ct_prog2b_b` |

- **El paso que ilumina algo del final de la página no deja la tarjeta flotando.** Entre la tarjeta del paso y el marco hay 24 px o menos, y la tarjeta no tapa el marco. Vale para todos los pasos de las cuatro pestañas, a 320, 390 y 440, de día y de noche.
- **Nota de construcción (v7.100, sin cambio de texto).** Cómo se cumple la regla de arriba:
  - **Al final de la página:** si para subir lo iluminado al tope hiciera falta agregar espacio vacío debajo de la página, la página baja hasta el final y la tarjeta va justo encima del marco (o debajo, si ahí cabe), a 10 px. No se agrega espacio gris.
  - **Más alto que la pantalla** (lo iluminado y la tarjeta no caben entre el encabezado y las pestañas, por ejemplo a 320 × 568): el marco se sigue cortando entre dos filas, como en 6l G, y la tarjeta va 10 px debajo del corte, en vez de quedar pegada a las pestañas. Lo que sigue de lo iluminado debajo de la tarjeta queda oscuro, como antes. A 320 × 568 pasa en el paso 1 del PRO (el marco se corta antes de la primera fila de cajitas) y en el paso 3 de Progreso («Agregué» y «Usé» quedan debajo de la tarjeta). En el paso 2 de Hoy, con los datos de ejemplo, «Ya pagué» sí queda dentro del marco (revisión 1 de la v7.100). Wilmer lo decide con la foto. A 440 × 956 el paso 3 de Progreso va entero; el paso 1 del PRO también se corta, pero con dos filas de cajitas a la vista (la tercera, Gustos y «Cambiar montos», queda oscura) (ronda 2 de la revisión 1).
  - **El paso 3** ilumina desde el rótulo «Ahorro de emergencia» hasta «Agregué» y «Usé»; las cajitas de abajo («Siguiente paso», «Entradas y salidas») quedan fuera del marco. Para eso esa parte de la tarjeta va dentro de una caja sin estilo (no cambia cómo se ve).
  - **«Con lo básico anotado»** es lo básico mayor que 0, la misma condición de la tarjeta del ahorro (las marcas de 1, 2 y 3 meses solo salen así).

### 6az.4 · El recorrido del PRO: 4 pasos (cambia 6u.4, pantalla 7: eran 3)
- **Cuándo sale:** una vez, después de guardar los montos de los grupos la primera vez («Guardar» en «Cuánto va a cada grupo»), en Tu plata, al volver de la pantalla. Se puede ver otra vez con «Ver el recorrido otra vez»: allí sale después del de Tu plata si el PRO está activo con grupos.
- **Pasos:**
  | Paso | Ilumina | Texto (aprobado 3A) |
  |---|---|---|
  | 1 | La tarjeta de los grupos (`#bgCard`) | `pro_t1_t` «Tus grupos» / «Your groups»; `pro_t1_b` «Cada cajita con punto de color es un grupo. El número es lo que te queda hasta tu día de pago.» / «Each box with a colored dot is a group. The number is what you have left until payday.» |
  | 2 | La cajita de Comida (o la primera cajita, si Comida no tiene monto), con el puntito que late, como «Ya pagué» en Hoy | `pro_t2_t` «Anotá un gasto» / «Log a purchase»; `pro_t2_b` «Tocá el grupo y escribí cuánto gastaste. Se resta solo.» / «Tap the group and type what you spent. It's subtracted for you.» |
  | 3 | Lo que abre «Cuánto va a cada grupo» desde Tu plata | `pro_t3_t` «Cambiá los montos» / «Change the amounts»; `pro_t3_b` «Acá decidís cuánto va a cada grupo y de qué color.» / «Here you choose how much goes to each group and its color.» |
  | 4 | «Pegar lo del banco». Si el botón no está, el paso no sale | `pro_t4_t` «Pegá lo del banco» / «Paste from your bank»; `pro_t4_b` «Cuando pagás con tarjeta, el banco te manda un mensaje o un correo. Copialo, tocá acá y pegalo en el cuadro. La app saca el monto y el comercio.» / «When you pay by card, your bank sends you a text or an email. Copy it, tap here and paste it in the box. The app picks out the amount and the store.» |
- El motor del recorrido hoy solo hace latir «Ya pagué». Se generaliza: cada paso puede decir qué elemento late. Nada más cambia en el motor.

### 6az.5 · A quien ya los vio: no se vuelven a mostrar (Wilmer, «No», 4 nov 21:09:07Z)
- No se vuelve a mostrar. Quien ya vio el recorrido de Progreso de antes no ve el nuevo solo; quien ya tenía los montos de los grupos guardados no ve el del PRO solo. Los dos se ven solo con «Ver el recorrido otra vez» o «¿Cómo funciona esta pantalla?».
- **Cómo se construye (v7.100):** la marca de Progreso es la misma de antes (`S.tips.progress`): quien la tiene, ya lo vio. El del PRO sale solo una vez, al volver de «Guardar» la primera vez que se guardan los montos (antes no había grupos guardados); queda pendiente en este teléfono (`S.proTour`, que no viaja al otro teléfono) hasta que se ve o se salta. Y sale después del de Tu plata cuando ese se ve hasta el último paso con el PRO activo y grupos guardados: así lo trae «Ver el recorrido otra vez» (6az.4) y también «¿Cómo funciona esta pantalla?» en Tu plata. «Borrar todo» quita lo pendiente.

### 6az.8 · «Pegar lo del banco» escondido en la beta (Wilmer, P102, 4 nov 21:19:02Z)
- Como el respaldo (U1, `window.HC_RESPALDO`): el botón «Pegar lo del banco» de Tu plata y todo lo que abre la hoja de pegar salen solo con `window.HC_PEGAR===true`. En lo que se publica no está, con el PRO y sin él. El código se queda entero para que vuelva después de la beta.
- Sin el botón, el paso 4 del recorrido del PRO no sale (6az.4: «si el botón no está, el paso no sale»): son 3 pasos. Las frases `pf_paste`, `pf_paste_hint`, `pf_noread`, `pro_t4_t` y `pro_t4_b` se quedan en el diccionario, sin usarse en la beta.
- No cambia ningún texto: «Presupuesto PRO» (la hoja del PRO) no habla de pegar.

### 6az.6 · Textos
Frases nuevas, ES y EN: `ct_prog_tl_t`, `ct_prog_tl_b`, `ct_prog_fd_t`, `ct_prog_fd_b`, `ct_prog_fdn_b` (aprobadas con la propuesta) y `pro_t1_t` a `pro_t4_b` (3A, 29 oct). `ct_prog1_*` y `ct_prog2*` se quedan.

### 6az.7 · Cómo se prueba (la escribe otro, desde este texto)
- Progreso, con datos de ejemplo y sin deudas, con y sin pagos, con y sin lo básico: el número de pasos, lo que ilumina cada uno y su texto, ES y EN.
- El PRO: sale una vez al guardar los montos la primera vez; no sale la segunda; sus 4 pasos (3 si no está «Pegar lo del banco»); el paso 2 late.
- Ningún paso de ninguna pestaña deja la tarjeta a más de 24 px del marco, ni lo tapa, a 320, 390 y 440, de día y de noche.
- Cada prueba falla con la v7.99. Caché `homecoming-v7.100`.
- **No comprobado en iPhone.**

## 6ba, v7.101 (5 nov) · Las hojas en cajitas (navegación, paso 6)

### 6ba.1 · Decidido (con la hora)
- Paquete de navegación de Diseño, paso 6 (`PARA-APP.md`, rama `claude/investigacion-finerd`): «Las 16 hojas de la lista rehacer en cajitas. Los formularios quedan como campos (4A).» Wilmer, 29 oct, 17:50:34Z (1B 2A 3A **4A**) y 18:21:59Z: «Sí, estoy de acuerdo con la propuesta… hagámoslo y luego decidimos». Lo pidió antes así: «hay que diseñar todo lo que se haga con el diseño de cajitas… Cuidado al detalle, no quiero sloppyness» (20 oct, 6r.4) y «Siguen apareciendo bottom sheets sin cajitas… sigo viendo sorpresas».
- La lista de las 16 sale del inventario de Diseño de la v7.80.1 (`pagina/inv.json`, filas con `cj: rehacer`). Se revisó cada una en la v7.100 con fotos a 440 × 956 y 320 × 568, de día y de noche (`/mnt/project-files/app/cajitas-v7101/antes/`).

### 6ba.2 · La regla de esta tanda
- **La forma es la de 6m.2 y 6r.4, sin forma nueva:** rótulo arriba, número debajo, lo que sigue en la línea chica; en las hojas y pantallas, celestes y sin «›» (solo muestran). Dos en una fila; debajo de 360 px, en columna; una sola, a todo el ancho (`.uno`). Las filas aprobadas (`.row-btn`, `.door`, las de «Pagos de este mes») se quedan como están (6r.4 n 8).
- **Los textos no cambian.** Cada rótulo es una clave que ya existe y dice lo mismo en ese lugar. No hay claves nuevas. Lo que pediría una frase nueva o un pedazo nuevo no se hace: va en 6ba.4.
- **Los números son los de la misma pantalla:** una cajita que suma filas suma lo que las filas muestran (cada fila redondeada como `money()`), o es el mismo número de otra pantalla, calculado con la misma función.
- **Los formularios quedan como campos (4A).** No se pasa ningún campo a cajita.
- Fuera de estas hojas no cambia nada. Las pantallas completas siguen como en 6v.2 (salvo lo que dice 6ba.3, 6v.2 f).

### 6ba.3 · Hoja por hoja
| # | Hoja (función) | Qué cambia | Qué se queda | Por qué |
|---|---|---|---|---|
| 1 | Pagos de este mes (`shMonth`, pantalla) | **Lo reemplaza 6ba.7 (Wilmer, 5 nov 07:02:39Z).** Antes: Arriba de las filas, dos cajitas: «Pagaste» (`pa_paid`) · lo pagado este mes en esas filas (el total de las pagadas más lo ya pagado de las que van a medias) / «Por pagar» (`mp_to_pay`) · la suma de lo que falta en las filas pendientes. Las dos suman el pago del mes (la suma de las filas, como dice `monthPayments`). | Las filas, el «Ya pagué», «Recordármelos en el calendario» y su línea. | Es la lista con más plata de la app y no decía cuánto falta en total. |
| 2 | Lo que debés, deuda por deuda (`shTotal`, pantalla) | **Lo reemplaza 6ba.8 (Wilmer, 5 nov 07:16:17Z).** Antes: Con una sola deuda (sin dona), la línea «Total: {amount}» pasa a una cajita a todo el ancho, arriba de la fila (donde con más deudas va la dona, que también lleva el total): «Debés en total» (`eb_total`) · el total. | Con dos o más deudas, igual: la dona ya muestra el total y las horas en el centro, y repetirlos en cajitas iría contra LENGUAJE 9. Las filas, la frase de la más grande y «Tocá una deuda…». | La frase «{name} es más de la mitad…» pediría pedazos nuevos (6ba.4). |
| 3 | Por día (`shPerDay`, hoja) | **Lo reemplaza 6ba.8 (Wilmer, 5 nov 07:16:17Z).** Antes: Las tres filas pasan a tres cajitas, una debajo de otra, a todo el ancho y en el mismo orden: «Lo que te queda» (`mn_left_eb`) · lo que te queda / «Entre {n} días, de un pago al siguiente» (`day_days`) · «{amount} por día» (`day_per`) / «Redondeado» (`day_round`) · «unos {amount}» (`day_about`). | La frase de abajo (`day_close`). | En columna y no 2 + 1: el número de la segunda («₡1,332 por día») no cabe a 22 px en media cajita y quedaría más chico que el de al lado. Leídas de arriba abajo son la cuenta. |
| 4 | Un grupo del PRO, como «Comida» (`shBgGroup`, hoja con campo) | **Lo reemplaza 6ba.8 (Wilmer, 5 nov 07:16:17Z).** Antes: «Te quedan {left} de {amount}» y la barra pasan a una cajita a todo el ancho, la misma de ese grupo en Tu plata (mismo número, misma línea chica y la barra del color del grupo): rótulo «Hasta tu día de pago» (`eb_until`), porque el nombre ya es el título (LENGUAJE 9) y el número es lo que te queda hasta tu día de pago (6az.4, `pro_t1_b`). Te pasaste: el número con «−» y «te pasaste» (`bg_over`) debajo, como en Tu plata; sin monto: «sin monto» (`bg_none`). | El campo «¿Cuánto gastaste?», «Anotar en {group}», «Lo último», sus filas y «Ver los {n} gastos». | 4A: el campo queda como campo. |
| 5 | Otros, y la lista de un grupo (`shBgList`, pantalla; dos filas del inventario) | **Lo reemplaza 6ba.8 (Wilmer, 5 nov 07:16:17Z).** Antes: El monto grande sin rótulo pasa a una cajita a todo el ancho: «Lo gastado» (`pp_spent_k`) · la suma de las filas. | Las filas. | El número grande no decía qué era. |
| 6 | Cuánto va a cada grupo (`shBgSplit`, pantalla con campos) | Nada. | Todo. | 4A. La fila «Lo básico al mes» con el total queda encima del teclado (6aw.2 c); pasarla a cajita la saca de ahí. |
| 7 | Un gasto anotado, como «Súper» (`shGasto`, hoja) | El monto grande y la fecha suelta pasan a una cajita a todo el ancho: «Monto» (`f_amount`) · el monto · la fecha en la línea chica (`dateWords`, la misma de hoy). | El título, «Grupo» y sus botones, «Ya cuenta.» / «Si no elegís grupo…», «Quitar» y «Listo». | Los botones de grupo son para elegir (4A), no datos. |
| 8 | Qué podés mover (`shMove`, hoja) | **Lo reemplaza 6ba.7 (Wilmer, 5 nov 07:02:39Z).** Antes: Arriba de las puertas, una cajita a todo el ancho con lo mismo que dice la fila de Tu plata que la abre: «No alcanza por» (`mn_short`) · el faltante (`−leftNow()`, el número de esa fila). Si al volver a dibujarse ya alcanza, la cajita no sale. | Las tres puertas y «Si ni así alcanza…». | Las puertas son puertas (6m.2 c: en las hojas, las cajitas no abren nada). |
| 9 | Historial de pagos (`shPays`, pantalla) | **Lo reemplaza 6ba.7 (Wilmer, 5 nov 07:02:39Z).** Antes: Arriba de las filas, las mismas cuatro cajitas y la línea «Pagos anotados» del historial de una deuda (`shHist`, 6m.2 c), con todos los pagos: «Pagaste en total», «Bajó la deuda», «Intereses» (o «Intereses y pólizas»), «Horas a casa». Mismas cuentas que `shHist`. | Las filas. | Es la misma lista que el historial de una deuda, con todas las deudas. |
| 10 | Ponela en tu inicio (`shInst`, hoja) | Nada. | Todo. | Son pasos para seguir, sin datos; 6ar los dejó como en las grabaciones de Wilmer. |
| 11 | ¿Cuál me conviene? (`shWhy`, hoja) | **Lo reemplaza 6ba.7 (Wilmer, 5 nov 07:02:39Z).** Antes: «Tu plan empieza por {name}.» pasa a una cajita a todo el ancho: «Empezás por» (`wz5_k_start`) · el nombre, como hizo la v7.60.2 en el paso 5 de Armá tu plan. Un nombre largo va en dos renglones. | Las dos líneas de los caminos y «Entendido». | — |
| 12 | Tu álbum (`shAlbum`, pantalla) | **Lo reemplaza 6ba.8 (Wilmer, 5 nov 07:16:17Z).** Antes: «{done} de {total}» con la barra pasa a una cajita a todo el ancho: «Tus logros» (`ach_row`) · «{done} de {total}» (`ach_count`) · la barra (la de las cajitas de los grupos, color `--cta`). | «Cada logro te pega un sticker…», los grupos y los stickers (sus cajitas «homecoming No. NN» son las del álbum, 6i). | — |
| 13 | Gasto del año ya pagado (`shYearlyAgain`, hoja) | Nada. | Todo. | Es una pregunta; la fecha va dentro de la pregunta (`yv_again_q`). Partirla pide texto nuevo (6ba.4). |
| 14 | Lo básico (`shEss`, hoja con campo) | Nada. | Todo. | 4A: un campo y su ayuda; no hay datos que mostrar aparte del campo. |
| 15 | Más, en Ajustes (`shMore`, pantalla) | Nada. | Todo. | Son filas para elegir un ejemplo y botones; no hay datos. Lo que sobra es texto, y acortarlo es texto nuevo (6ba.4). |

### 6ba.7 · Cuatro hojas sin cajitas — DECIDIDO (Wilmer, 5 nov 07:02:39Z, hilo de Diseño)
- **De dónde sale:** Wilmer pausó la tanda (5 nov ~06:19Z) para ver si «todo en cajitas» se ve hecho por AI, y pidió a Diseño (06:47:34Z) dos versiones sin cajitas de cuatro hojas. Maqueta: rama `claude/investigacion-finerd`, a020185c, `docs/investigacion/2026-11-05/cajitas-sin/` (`mock.js`, `LEEME.md` y las fotos `month-3-versiones.jpg`, `move-3-versiones.jpg`, `pays-3-versiones.jpg`, `why-v1-con-rayas.jpg`). Eligió: Pagos de este mes, **versión 1**; Qué podés mover, **versión 1**; Historial, **versión 2**; ¿Cuál me conviene?, **versión 1 con las rayas de la versión 2** (en `mock.js`, `MV=3`).
- **Pagos de este mes (`shMonth`), versión 1:** en lugar de las dos cajitas, un titular: el rótulo «Por pagar» (`mp_to_pay`) en gris, debajo el número grande (lo que falta, la misma suma de 6ba.3 1), debajo la línea chica «Pagaste {monto}» (el rótulo `pa_paid` y el monto, la misma suma) y una barra de lo pagado sobre el pago del mes (pagado ÷ (pagado + por pagar)), color `--cta`. Las filas, el botón y lo demás no cambian.
- **Qué podés mover (`shMove`), versión 1:** en lugar de la cajita, el titular: «No alcanza por» (`mn_short`) en gris y debajo el número grande (el mismo de 6ba.3 8). Sin barra. Las puertas, a 40 px como antes de la v7.101.
- **Historial de pagos (`shPays`), versión 2:** en lugar de las cuatro cajitas, el titular «Pagaste en total» (`dh_paid`) con el número grande; debajo una barra partida: lo que bajó la deuda (`--accent`, índigo) y los intereses y pólizas (`--apricot`, albaricoque), con la leyenda debajo: dos líneas con su puntito de color, «Bajó la deuda» (`dh_principal`) · monto e «Intereses» o «Intereses y pólizas» (`dh_cost` / `dh_cost_ins`) · monto; después dos filas con raya: «Horas a casa» (`dh_hours`) · horas y «Pagos anotados» (`pay_count`) · cuántos (sale la línea «Pagos anotados» de 6ba.3 9, que pasa a estas filas). Mismas cuentas que 6ba.3 9. La lista de pagos, a 14 px.
- **¿Cuál me conviene? (`shWhy`), versión 1 con rayas:** en lugar de la cajita, el rótulo «Empezás por» (`wz5_k_start`) en gris y el nombre de la deuda grande (700, de 30 a 42 px según el ancho; un nombre largo se parte donde haga falta), escapado con `esc()`. Las dos explicaciones van separadas por una raya fina arriba de cada una. Como en la maqueta, con una sola deuda viva (sin «Empezás por») la hoja queda como antes, sin las rayas.
- **Textos:** ninguno nuevo; las claves de arriba ya existen en español y en inglés.
- **Lo que sigue sin decidir** (se queda como en 2e4776a5): la dona (`shTotal` con una deuda), Por día, Otros y la lista de un grupo, el gasto anotado, el grupo del PRO, el álbum y el historial de una deuda (`shHist`, que tiene las mismas cuatro cajitas 2 × 2).
- **Prueba:** fotos a 440 × 956 y 320 × 568, de día y de noche, en español y una en inglés, con los datos de ejemplo, con un nombre largo en ¿Cuál me conviene?, con «No alcanza» a 320 y sin pagos en el historial: `/mnt/project-files/app/cajitas-v7101/elegidas/`. **No comprobado en iPhone.**

### 6ba.8 · Ronda 2 — DECIDIDO (Wilmer, 5 nov 07:16:17Z: «vamos cambiando las que me dijiste del 1 al 4 y revisá si hay que cambiar algo más»)
- **De dónde sale:** la maqueta de Diseño de la ronda 2 (rama `claude/investigacion-finerd`, 260a08fa, `docs/investigacion/2026-11-05/cajitas-sin/`: `mock.js` y `LEEME.md`, fotos en `ronda2/`). Lo de «revisá si hay que cambiar algo más» lo leyó Diseño con un revisor sin contexto (Fable): la dona con una deuda vuelve a la de antes y «Otros» lleva «Lo gastado» arriba del número, sin caja.
- **1 · El historial de una deuda (`shHist`), como el Historial de 6ba.7:** en la parte «Historial de pagos», en lugar de las cuatro cajitas, el titular «Pagaste en total» (`dh_paid`) con el número grande (4 px arriba); la barra partida en lo que bajó la deuda (`--accent`) y los intereses o intereses y pólizas (`--apricot`) con su leyenda; y las filas «Horas a casa» y «Pagos anotados» (sale la línea suelta «Pagos anotados»). Las mismas cuentas de antes. La lista de pagos, a 14 px. «Sus datos» de la deuda no cambia (espera el sí de Wilmer).
- **2 · El grupo del PRO (`shBgGroup`):** vuelve a como estaba en la v7.100 («Te quedan {left} de {amount}» y la barra). Sale 6ba.3 4.
- **3 · Tu álbum (`shAlbum`):** vuelve a como estaba en la v7.100 («{done} de {total}» con la barra gruesa). Sale 6ba.3 12.
- **4 · Por día (`shPerDay`):** el titular «Redondeado» (`day_round`) con el número grande «{amount} por día» (`day_per`, con lo redondeado de la cajita de Tu plata; sin «unos», como la cajita, 6q.8 1 A), de 30 a 40 px según el ancho; debajo dos filas con raya: «Lo que te queda» (`mn_left_eb`) · lo que te queda y «Entre {n} días, de un pago al siguiente» (`day_days`) · «{amount} por día» (la división sin redondear). La frase de abajo (`day_close`) se queda. Sale 6ba.3 3.
- **5 · Lo que debés, deuda por deuda, con una sola deuda (`shTotal`):** vuelve a como estaba en la v7.100 (la fila «Total: {amount}» debajo de la deuda). Sale 6ba.3 2.
- **6 · Otros y la lista de un grupo (`shBgList`):** el rótulo «Lo gastado» (`pp_spent_k`) arriba del número grande, sin caja (el titular de 6ba.7). Sale 6ba.3 5.
- **No cambian (esperan el sí de Wilmer):** Siguiente paso, Cuánto del camino llevás, el gasto anotado (`shGasto`, se queda con su cajita de 6ba.3 7), Lo que te llega, «Sus datos» de una deuda (el dibujo de Qué podés mover lo cambia el punto 7). **Siguiente paso, Cuánto del camino llevás, Lo que te llega y «Sus datos» de una deuda los cambia 6ba.9** (y «Sus datos» de un gasto del año, que no estaba en esta lista).
- **7 · El dibujo de Qué podés mover (`shMove`) — DECIDIDO (Wilmer, 5 nov 07:29:40Z, tarjeta del hilo de Diseño: «Monedas»):** la billetera (`wallet_mini`) pasa a las monedas que van de la pila alta a la baja. El dibujo es de Weave y la noche la hizo Diseño con `convertir()` de `herramientas/noche_nueva.py` (rama `claude/investigacion-finerd`, 6dd8af9b, `docs/investigacion/2026-11-05/cajitas-sin/dibujo-mover/`, 1200 × 900 con fondo transparente); el código no dibuja nada (regla 8). Entra como una clave nueva del mapa `WEBP`, `coins_move` (día y noche), en WEBP calidad 80, como el arte chico de las hojas (`herramientas/mover_v7101.py`, copia de los PNG en `arte/aprobadas/mover-v7101/`). `art('coins_move')` sale solo en `shMove`; `wallet_mini` se queda en Por día, lo básico y el sticker de lo básico (`STK_ART`, `ess`). El peso de `index.html` sube lo que pesan las dos imágenes y nada más.
- **Textos:** ninguno nuevo.
- **Prueba:** fotos antes y después de cada hoja a 320 × 568 y 440 × 956, de día y de noche, en español y en inglés: `/mnt/project-files/app/cajitas-v7101/ronda2/`. **No comprobado en iPhone.**

### 6ba.9 · Ronda 3 — DECIDIDO (Wilmer, 5 nov 07:41:27Z: «bueno hagamos las líneas… en préstamo si opción 3»)
- **De dónde sale:** la maqueta de Diseño de la ronda 3 (rama `claude/investigacion-finerd`, 167de32c, `docs/investigacion/2026-11-05/cajitas-sin/`: la parte «Decidido» del `LEEME.md`, `mock.js` con `window.FILAS` y `window.HV`, `mide.py`, `tallado.py` y la foto `ronda3/siguiente-paso-3-espacios.jpg`). Un revisor sin contexto (Fable), a ciegas en pares, eligió filas en las cinco hojas.
- **1 · Cinco hojas pasan de cajitas a filas** (`window.FILAS`): las cajitas celestes que solo se leen pasan a filas como las de Por día (6ba.8 4): el rótulo a la izquierda, el número a la derecha y una raya fina arriba y abajo de cada fila. Si la cajita tenía línea chica, va debajo del rótulo, en gris y más chica. Mismos rótulos, mismos números y el mismo orden; ninguna cuenta cambia. Lo que se toca no cambia (botones, «Cambiar»). Si las filas son lo último de la hoja (Siguiente paso con ahorro al mes o con los tres meses), la última va sin raya abajo, como las puertas de 6p.9 b (ninguna raya colgando al final; la maqueta sí la dibuja y `v7661test` L la marca). Reemplaza, para estas hojas, 6r.4 a, c y f, 6r.13, 6m.2 d y 6q.4 10.
  - **a · Siguiente paso (`shSavNext`):** «Tenés hoy», «Te faltan», «Ahorro al mes», «Llegás»; con los tres meses, «Tenés hoy» con «{months} de lo básico» debajo y «Siguiente meta». Sin ahorro al mes, la frase de abajo (`sn_nomo_tip`) se queda.
  - **b · Cuánto del camino llevás (`shWay`):** «Semanas con pagos» y «Pagos anotados». La barra, la frase y la línea de abajo se quedan.
  - **c · Sus datos de un gasto del año (`shYearlyView`):** «Monto», «Mes», «¿Cada cuánto?», «Apartá al mes». El encargo decía `shGasto`, pero `shGasto` es un gasto anotado del PRO; sigue con su cajita de 6ba.3 7 (la maqueta tampoco la cambia).
  - **d · Lo que te llega (`shIng`):** «Cada mes», «Día de pago», «Del 1 al 15» (si cobrás por quincena) y «Aguinaldo» con «llega en diciembre» debajo.
  - **e · Sus datos de una deuda (`shHist`):** los cuatro datos (cinco en un préstamo: la póliza es una fila más, ya no una cajita ancha). Con «No la sé», la tasa («{apr}% (el máximo legal)», `dv_apr_guess`) puede ir en dos renglones, alineada a la derecha y a 12 px del rótulo, como iba en su cajita (6r.4 c): en la maqueta va en un renglón y a 320 se sale de la hoja y se pega al rótulo («Yearly36.48%…»).
- **2 · Préstamo: el encabezado del historial, opción 3** (`window.HV=3`): solo en la hoja de un préstamo (`type: 'loan'`), «Historial de pagos» pasa de rótulo gris en mayúsculas a título en negrita (16 px, 22 px arriba), y «Pagaste en total» va debajo del número grande, en lugar de arriba, con el color de texto de las demás líneas `.hint` (regla de la v7.x: `.hint{color:var(--text)}`), igual que en la maqueta que vio Wilmer. (Corregido el 5 nov: antes decía «en gris», pero la maqueta y la app lo muestran con el color del texto.) Las filas de `.mx-runs` dejan al menos 12 px entre el rótulo y el número, como `#dayRows .runway` en la v7.100: con la letra angosta, a 320, «Entre 30 días…» y «₡9,666 por día» quedaban a 4,7 px (lo halló v7101test). Lo demás, como 6ba.8 1. Las tarjetas, las cuotas y una deuda quitada quedan como 6ba.8 1: Wilmer dijo «en préstamo». Las variantes solo se le mostraron en la hoja de un préstamo y la maqueta pone la 3 en toda deuda, así que se le pregunta (tarjeta del 5 nov, recomendado: en toda deuda). Hasta que conteste va lo que dijo (regla 7b de ESTADO: lo que espera a Wilmer se construye con lo de hoy); si dice «en toda deuda», la condición pasa de `d&&d.type==='loan'` a `d`.
- **3 · Regla de espacio:** un número grande (`.big`) que va justo después del título (`h3`) de una hoja lleva 14 px arriba y 16 px abajo. Sale el `margin-top:4px` en línea de Siguiente paso (dejaba 6 px entre el título y el número). Se comprueba con `getBoundingClientRect` a 320 y 440.
- **No se hace todavía:** Otros con la opción 4 (`window.OV=4`; su texto nuevo espera el sí de Wilmer). El chanchito de Siguiente paso no se baja (lo sugirió Fable, Wilmer no lo pidió).
- **Textos:** ninguno nuevo; las claves de arriba ya existen en español y en inglés.
- **Prueba:** fotos antes y después a 320 × 568 y 440 × 956, de día y de noche, en español y en inglés: `/mnt/project-files/app/cajitas-v7101/ronda3/`. Medidas de la regla de espacio con `getBoundingClientRect`. **No comprobado en iPhone.**

### 6ba.10 · Aire del número grande — DECIDIDO (Wilmer, 5 nov 16:24:38Z: «La 2 me gusta y si revisa todo lo que se vea tallado»)
- Siguiente paso, versión 2: es la regla de 6ba.9 3 (`#sheet h3+.big`, 14 px arriba y 16 px abajo). Ya estaba.
- Número grande sin cajita con rótulo arriba (`.mx-hero .mx-lab+.big`): 12 px de tinta entre el rótulo y el número y entre el número y lo que sigue (margen 5 px arriba y 6 px abajo, antes 2 y 4). Lo midió Diseño con la tinta de la captura (claude/investigacion-finerd 766b43c6, `tallado/`). Aplica a Pagos de este mes, Qué podés mover, Historial de pagos, el historial de tarjeta y cuotas y Otros.
- Por día (`#dayHero`) y el encabezado 3 del préstamo (sin rótulo arriba) quedan igual: ya medían unos 12 px.

### 6ba.4 · Para Wilmer: necesita texto nuevo (no se hizo)
1. **Lo que debés, deuda por deuda:** «Carro es más de la mitad de lo que debés.» / «La más grande: {name}, con el {pct}…» podría ser una cajita «La más grande · Carro · 57% de lo que debés». Pide el rótulo «La más grande» solo, y la frase cambia al tocar la dona.
2. **Gasto del año ya pagado:** «Ya anotaste el de dic. 2026 el 10 de octubre de 2026. ¿Es otro pago?» podría ser una cajita «Pagado ✓ · 10 oct. 2026» y la pregunta sola «¿Es otro pago?». Pide la pregunta sola.
3. **Más (Ajustes):** las frases de «Datos de ejemplo» y «Tus datos» son largas (`set_demo_hint`, `set_demo_hint_own`, `data_hint`). Acortarlas es texto nuevo.
4. **Ponela en tu inicio:** los tres pasos podrían ir numerados en cajitas, pero no hay rótulos para eso y los pasos son de 6ar.

### 6ba.5 · Textos
No hay frases nuevas. Las claves de las cajitas ya existen en español y en inglés: `pa_paid`, `mp_to_pay`, `eb_total`, `mn_left_eb`, `day_days`, `day_per`, `day_round`, `day_about`, `eb_until`, `bg_de`, `bg_over`, `bg_none`, `pp_spent_k`, `f_amount`, `mn_short`, `dh_paid`, `dh_principal`, `dh_cost`, `dh_cost_ins`, `dh_hours`, `pay_count`, `wz5_k_start`, `ach_row`, `ach_count`. Las frases que salen de una hoja (`bg_left_of`, `tot_total`, `why_mine`) se quedan en el diccionario hasta que Wilmer vea esto.

### 6ba.6 · Cómo se prueba
- Fotos antes y después con los mismos nombres, a 440 × 956 y 320 × 568, de día y de noche, con los datos de ejemplo (y el PRO con cinco grupos y cinco gastos): `/mnt/project-files/app/cajitas-v7101/antes/` y `despues/`. Ningún texto cortado, nada fuera de la pantalla, las cajitas de una fila del mismo tamaño y con el número a la misma altura.
- Al día: `invariantes`, `botonestest` y `margenestest` (con las dos letras), `v710`, `hoytest`, `v734test`, `v729test`, `v725test`, `achtest` y las que leen estas hojas. Las que leían lo de antes (la frase `why_mine` en la hoja, `.steps-count` del álbum, `.bg-left`, `.ring-total`) se anotan en la nota de la entrega con lo que cambió; no se editan en esta tanda.
- Caché `homecoming-v7.101`.
- **No comprobado en iPhone** (letra SF Pro).

## 6bb, v7.102 (5 nov) · Otros, opción 4

### 6bb.1 · Decidido (con la hora)
- Opción 4 de Otros (maqueta de Diseño, `window.OV=4`, foto `diseno/cajitas-revision-5nov/ronda3/otros-4-versiones.jpg`): Wilmer eligió la 4 el 5 nov 07:41:27Z («usamos la 4? … me inclino por esa»), aprobó el texto en español a las 17:52:09Z («si dale») y el inglés en la tarjeta de Diseño a las 18:41:24Z («Sí, así»). Paquete: claude/investigacion-finerd eedc7b84, LEEME «Otros: texto aprobado».

### 6bb.2 · La hoja de un grupo (`shBgList(k)`, «Otros» y los demás grupos)
- Igual que 6ba.8 6: «Lo gastado» arriba y el número grande (lo gastado en ese grupo).
- Debajo del número, dos líneas `.hint` (con el color del texto, como en 6ba.9 2): «de {amount} que gastaste en total» (clave nueva `bg_de_total`; {amount} es lo gastado en todos los grupos, la misma suma que «Lo que anotaste») y «Hasta tu día de pago» (`eb_until`, ya existe).
- Debajo, la barra: lo del grupo entre lo de todos, de 6 px, en `--muted` (como la maqueta: `var(--g-otros, var(--muted))`, y `--g-otros` no existe).
- En la hoja de todo lo anotado (`k='all'`, «Lo que anotaste») no van las dos líneas ni la barra: el número sería el mismo y la barra estaría llena. Queda como 6ba.8 6. (La maqueta no hacía esa excepción; la hace App y se le dice a Wilmer.)
- Textos nuevos: `bg_de_total` ES «de {amount} que gastaste en total», EN «of {amount} you spent in total». `bg_de` sigue igual donde ya se usa.

### 6bb.3 · El encabezado del historial, igual en todas partes (Wilmer, 5 nov 18:46:17Z: «quiero que sea como B y así donde sea que esté ese view, tiene que ser igual a B»; tarjeta 18:46:47Z, «B, igual que el préstamo»)
- Cambia 6ba.9 2: el encabezado 3 ya no es solo del préstamo. En la hoja de toda deuda (tarjeta, préstamo, cuotas y una deuda quitada), «Historial de pagos» va de título (negrita, 16 px, 22 px arriba) y «Pagaste en total» va debajo del número grande, con el color de `.hint`.
- En el Historial de pagos de Progreso (`shPays`), «Historial de pagos» ya es el título de la hoja; «Pagaste en total» pasa también debajo del número.
- Foto que vio Wilmer: `app/cajitas-v7101/encabezado-A-B.jpg` (B).

### 6bb.4 · Cómo se prueba
- Prueba de otro agente que falle con la v7.101: el encabezado B en tarjeta, cuotas, deuda quitada y `shPays`; en Otros, las dos líneas, el monto total igual a la suma de todos los grupos, la barra con el ancho del grupo entre el total, nada de eso en «Lo que anotaste», paridad ES/EN, sin desbordes a 320 en día y noche.
- Caché `homecoming-v7.102`.

## 6bc, v7.103 (6 nov) · Lo que decidió Wilmer viendo la v7.102

### 6bc.1 · Decidido (con la hora)
- Wilmer, 6 nov 01:24:29Z, sobre las tres cosas de `v7102-proba-esto.md`: «La barra de cada grupo queda gris… la línea gris es la única que no me mató. Me gustó más la de colores». A las 01:26:26Z mandó dos capturas («Lo que estoy adjuntando es lo que me gustó. Con esto ya respondí todo»): la hoja de Comida con la barra verde y Tu plata con la fila «Lo que anotaste ₡127,000 ›» debajo de «Otros, hasta tu día de pago». Maqueta: `app/v7102-decidir/3-cambiado.png`.
- Punto 1 (la hoja «Lo que anotaste» sin las dos líneas ni la barra): queda como 6bb.2.

### 6bc.2 · La barra de un grupo, con su color
- En la hoja de un grupo (`shBgList(k)`, k uno de los cinco grupos con color: casa, comida, pasajes, familia, gustos), la barra de 6bb.2 va con el color del grupo (`var(--g-{color})`, el mismo de su puntito y de su barrita en la cajita). Otros no tiene color: su barra sigue en `--muted`.

### 6bc.3 · «Lo que anotaste» también con los grupos armados
- En Tu plata, con los grupos armados (`B.ok`), debajo de «Otros, hasta tu día de pago» va la fila «Lo que anotaste {total} ›», la misma de 6ad.3 sin grupos (`bg_all_row`, `#bgAll`, abre la hoja de todo lo anotado). {total} = todo lo anotado del período (`B.Sg+B.O`), el mismo número de «de {amount} que gastaste en total». Sale solo si hay algo anotado. Sin texto nuevo.
- Sin nada en Otros, la fila va 12 px debajo de las cajitas, el mismo aire que lleva Otros (hallazgo 2 de la revisión de Fable de la v7.103).

### 6bc.4 · Cómo se prueba
- Prueba de otro agente que falle con la v7.102: el color de la barra por grupo y gris en Otros; la fila con grupos, su monto igual al total de las hojas, que abre la hoja de todo; sin desbordes a 320 en día y noche, ES y EN.
- Caché `homecoming-v7.103`. No comprobado en el iPhone.
