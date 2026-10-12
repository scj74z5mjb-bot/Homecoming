# Captura de gastos: cómo la muestran y la piden confirmar otras apps

12 oct 2026. Research chico (40 pedidos web: 13 búsquedas y 27 lecturas; 12 lecturas dieron «bloqueado»). Pregunta de Wilmer (PF2): ¿cómo manejan otras apps los gastos del día que llegan solos y qué hacen con lo que no se captura? Esto completa `docs/investigacion/2026-10-05/finerd/` (SINTESIS 1–6, A, A1, B §3): aquel midió los caminos contra el pago de deudas; este mide cómo se ve y se confirma lo gastado.

Marcas: [V] fuente primaria leída entera (ayuda oficial, ficha de la tienda en JSON) · [V*] leída con herramienta que resume con otro modelo · [R] resumen del buscador o terceros (no leí la página) · [I] inferencia mía · [NV] no verificado.

## 1. En corto

1. YNAB cuenta lo importado apenas llega, aunque no lo aprobés: «it still impacts your plan» [V, 28 set 2026]. Copilot y Monarch marcan lo nuevo como «To review» / «Needs review» [R]; si ya cuenta en los topes, no lo hallé [NV]. En YNAB revisar corrige el grupo; no decide si cuenta.
2. Revisar cuesta un toque por fila: YNAB en iPhone desliza a la derecha para aprobar [V]; Monarch igual [R]. El grupo se recuerda por comercio (YNAB: el último usado) [V]. El caro es el primer gasto de cada comercio: Copilot pide 30 revisados antes de predecir [R].
3. Ninguna captura es segura. PayShare, la única app de Apple Pay con ficha clara que hallé, avisa: las automatizaciones de Apple «do not always run», así que un pago puede tocar anotarlo a mano [V, 5 oct 2026]. El plan B común: a mano y cuadrar con el saldo (YNAB: «at least once a week») [V].
4. Efectivo y transferencias entre personas no se captan solos en ninguna. Entran a mano o por el cuadre. Venmo y Zelle se archivan como «transferencia» y la persona los etiqueta [R].
5. Datos públicos de cuánta gente sigue registrando gastos al mes: no los encontré. Solo hay retención de apps de finanzas en general: 12 % a 30 días (Adjust) y 17,6 % (Airship) [R, sin definir «activo»].
6. Costa Rica: no hallé app tica de terceros que capture gastos. El banco sí: BAC «Mis finanzas» categoriza lo de sus cuentas y tarjetas [V*]. Le llevo la contraria a Wilmer en un punto: «capturar todo de Apple y Google Pay» no puede ser la diferencia hoy. Lo que sí se puede entregar es la sección 4(a).

## 2. Las cinco apps

| App | 1. Cómo llega el gasto | 2. Lista de revisar (cómo se ve, toques, memoria, si nunca confirmás) | 3. Transferencias y efectivo | 4. Uso público |
|---|---|---|---|---|
| **finerd** (iOS, Android; 1.25.2, 9 oct 2026 [V ficha]) | Apple Pay por Atajos («Transacción» de Wallet) y, en iOS 27, aviso del banco; Android lee Google Wallet [V, research del 5 oct]. Antes iba por correo; desde la 1.24.0, directo [V] | Bandeja «Needs-review»: «categorize what you can and mark it reviewed» [V* finerd.ai/mcp]. Cada tarjeta se liga a una cuenta de finerd [R]. «Fix a category once and finerd applies the fix to similar transactions» [V, B]. Toques y qué pasa si no confirmás: [NV] (su ayuda está bloqueada) | Efectivo por voz con IA [V, B]. SINPE: el disparador de Wallet no lo ve [I fuerte, A]. Detecta traspasos entre tus cuentas [V, B] | No lo encontré. Play: 500+ descargas, 43 reseñas [V, A1]. App Store EE. UU.: 0 calificaciones el 12 oct [V ficha] |
| **YNAB** (26.38, 7 oct 2026 [V ficha]) | Conexión bancaria («automatically import») o a mano; sin Apple Pay [V ficha]. Fuera de CR [I] | Cartel «[#] New transactions» en Hoy. iPhone, modo Tarjetas: deslizar a la derecha aprueba, a la izquierda salta; hay Deshacer [V, 28 set]. Con el grupo recordado: 1 toque. Cambiarlo: tocar otro grupo en la tarjeta y deslizar, 2 [V]. Recuerda el último grupo por comercio; lo cambia cuando 2 de las 3 últimas difieren; el móvil sugiere 5 más [V, 11 oct]. Si nunca aprobás: cuenta igual, el cartel sigue. Sin grupo: «your plan will continue to prompt you» [V]. Rechazado no vuelve a entrar [V] | Traspaso aprobado en una cuenta queda aprobado en la otra [V]. Efectivo a mano; «Reconcile» crea un ajuste con el saldo real, semanal [V, 14 set] | No lo encontré. Un blog vendedor dice «75 % a 12 meses» sin fuente: no sirve [R]. 61 854 calificaciones [V ficha] |
| **Copilot Money** (8.5.0, 8 oct 2026 [V ficha]) | Bancos conectados, «10,000+, US only»; Venmo, Apple Card y Coinbase directos [V ficha] | Sección «To Review» en el tablero; las nuevas llevan un punto celeste; se marcan revisadas de a varias; en web, R = revisada [R]. Cada usuario tiene un modelo propio (nombre, monto, día, tarjeta); empieza tras 30 revisadas; si no está seguro no aplica y pone las 2 mejores adivinanzas primero; piden dejar «To Review» en 0 [R]. Reglas por nombre exacto o parcial [R]. Si nunca revisás: el modelo no aprende [R]; si cuenta en los topes: [NV] | Venmo directo [V ficha]. Traspasos y efectivo: [NV] | No lo encontré. 30 609 calificaciones [V ficha] |
| **Monarch** (2.0.121, 12 oct 2026 [V ficha]) | Agregadores; «Apple account syncing» en las notas de versión [V ficha]. Solo EE. UU. y Canadá [I] | Estado «Needs review» / «Reviewed»; lo pone una regla (p. ej. monto grande) o vos; opción de marcar todo lo nuevo o avisar solo de lo sin grupo; se puede asignar la revisión a alguien de la casa. Móvil: derecha = revisada, izquierda = después [R]. Si nunca revisás: queda la marca [R]; efecto en el presupuesto: [NV] | Grupo «Transfers»; el orden automático solo sirve con los grupos de fábrica [R, anécdota de Reddit]. Efectivo: [NV] | No lo encontré. 113 648 calificaciones [V ficha] |
| **Organizze** (Brasil; 7.4.40, 6 oct 2026 [V ficha]; Mobills usa el mismo proveedor, Belvo [R]) | A mano («Plano Manual») o «Conexão Bancária via Open Finance» [V ficha]. Se actualiza cada 24 h; los bancos tardan hasta 48 h [R] | Un aviso en la tarjeta del banco dice que hay lanzamientos listos; la persona toca «Importar lançamentos» y recién entran [R]. Después se edita descripción, grupo, etiquetas, notas y fecha (±5 días); el resto queda bloqueado [R]. Si nunca tocás: no entran [I] | **Pix**: llega como un movimiento más del banco; trato propio: [NV]. Efectivo a mano; «conciliar» une lo anotado con lo importado [R] | No lo encontré. 46 035 calificaciones (Mobills: 169 288) [V ficha] |

Aparte (no cuenta como una de las cinco): **PayShare** (iOS/Mac, iCloud, sin cuenta; 1 calificación, 5 oct 2026) es la que hace lo que Wilmer describe. Cuando Wallet avisa un pago, «PayShare asks for a category and saves the expense. Skip the question and it is saved as Uncategorized» [V ficha]. Muestra que un app nativo lo hace sin servidor propio. No prueba que la gente lo siga usando.
Aparte, Costa Rica: BAC «Mis finanzas» muestra los movimientos de cuentas y tarjetas BAC ya categorizados, deja «trasladarlos» a otro grupo y partir un gasto; no dice nada de efectivo ni de otros bancos, ni de presupuesto [V*, página sin fecha, versión de la app 5.53.0 del 23 set 2026 [V ficha]]. BCR trae «Sobres» (cargar, descargar, movimientos) dentro del banco [V ficha, 2.43.0].

## 3. Patrones que se repiten

1. **Cuenta primero, revisá después.** YNAB mete lo nuevo en el total y deja una marca [V]; Copilot lo categoriza solo y lo deja por revisar [R, I que cuenta]; Monarch lo marca [R]. Solo Organizze (hay que tocar «Importar») y PayShare (pregunta el grupo en el momento) lo ponen detrás de un toque. Choca con el «Por confirmar» del 6 oct, donde nada cuenta hasta el toque.
2. **Un toque por fila y memoria por comercio.** Deslizar a la derecha, o elegir entre 2 a 5 grupos sugeridos. La memoria es una regla simple (el último usado en YNAB) o un modelo que tarda 30 filas (Copilot). El primer gasto de cada comercio siempre cuesta más.
3. **Un plan B para lo que no llegó.** Efectivo y pagos que fallan entran a mano; y se cuadra con el saldo real (YNAB crea un ajuste; Organizze concilia). Nadie le pide a la persona que anote cada gasto: le piden un número cada tanto.
4. **Lo sin grupo se tolera.** PayShare lo guarda como «Uncategorized»; YNAB avisa pero lo cuenta; Monarch deja elegir si avisar solo de lo sin grupo [R]. Ninguna bloquea.
5. **Entre personas, una etiqueta, no un gasto.** Venmo y Zelle se archivan como «transfer» y la persona decide si fue gasto o reembolso [R]. Con SINPE Móvil pasaría igual [I].

## 4. Qué le sirve a Homecoming

«Meta flexible» = lo que se intenta si sale, sin que la beta dependa de eso (PF2).

**(a) Hoy: app web en el iPhone, sin servidor.**
- Sirve: «Pegar lo del banco» donde **pegar ya cuenta**. El toque de pegar es el de confirmar (6j); lo que queda abierto es el grupo, no si cuenta. Es el patrón de YNAB [V] y no rompe «nada se guarda sin un toque» [I].
- Sirve: 3 a 5 grupos y memoria por comercio, local y sin IA (B §3 ítem 6). El último grupo usado alcanza; así lo hace YNAB [V].
- Sirve: un cuadre a la semana. «¿Cuánto tenés en la cuenta?» da el resto como «otros gastos» sin pedirte cada compra ni cada efectivo (YNAB, Organizze) [I]. Toca el motor: spec y `mathcheck.py` antes.
- Riesgo: lo pegado se lee con reglas, no llega como dato del banco como en YNAB, y no hay SMS reales de bancos ticos [NV, A4]. Si no entiende el texto, pide el monto y no cuenta nada.
- Meta flexible: que el atajo de iPhone copie el aviso y abra Homecoming (3 toques). Depende de la prueba 2 de Wilmer: si «Abrir app» no lista la web app [NV], queda pegar a mano. Cero toques no es meta de esta parte.

**(b) Con servidor.**
- Sirve: un buzón al que el Atajo manda el pago; la app lo baja a «Sin revisar» y cuenta de una, con el deslizar de YNAB. Es lo más parecido a finerd [V, A]. En Android no sirve sin app nativa [V, A3].
- Costo: el servidor ve comercio y monto y rompe la frase de 6j «no la podemos abrir» [V, A]. Cifrar con una llave del teléfono dentro del Atajo: [NV].
- Meta flexible: el buzón guarda solo monto y comercio, borra al bajarlos, y Wilmer reescribe 6j. Es decisión suya, no del research.

**(c) Con la app nativa.**
- Sirve: cero toques en iPhone (Atajos + App Intents) y, en Android, leer el aviso de Google Wallet como hace finerd desde el 2 oct [V, A]. PayShare prueba que se hace sin servidor propio, con iCloud [V ficha].
- Costo: US$99 al año más Mac, y Play US$25 con 12 probadores durante 14 días [V, A].
- Ojo: aun nativa, «Apple's automations do not always run» [V ficha PayShare]. El cuadre semanal de (a) sigue haciendo falta.
- Meta flexible: captura de Apple y Google Pay sin tocar, para después de la beta, con un mes de uso real para medirla.

**Mi desacuerdo.** El pitch «capturamos todo de Apple y Google Pay» promete lo que (a) no da, finerd mismo lo logra solo con Atajos, iOS 27 y USD 14,99 al mes [V, A1], y Wallet no ve SINPE Móvil [I fuerte, A]. Además BAC ya categoriza lo de BAC. Lo que sí se puede decir hoy: «Tu plata te dice cuánto te queda sin que anotés nada; si querés, pegás un aviso y lo ves». Eso ya existe en el spec («la app no ve lo que gastás»).

## 5. Cómo se vería «lo gastado» en Tu plata

Para la página de opciones. Ninguna pide un gasto de hoy a mano (PF2). En las tres, si no anotaste nada, no aparece.

- **Opción 1, «Una línea».** Debajo de «Por semana: unos ₡60 000» sale una línea gris: «Esta semana anotaste ₡18 000». Tocarla abre una hoja con la lista (comercio, monto, día) y «Cambiar» / «Quitar» en cada fila. Si hay pegados sin grupo, la línea suma «2 sin grupo». Casi no ocupa espacio (PF4: Tu plata ya es larga). No dice si vas bien o mal.
- **Opción 2, «Barra de la semana».** La misma cifra como barra delgada contra «por semana», con «de lo que anotaste» al lado. Dice «Te quedan unos ₡42 000» y, si te pasás, la frase sin rojo que ya existe. Se entiende de un vistazo, pero engaña: solo cuenta lo anotado y la gente anota de menos (Ülkümen y otros 2008, ya en el spec). Ocupa más.
- **Opción 3, «Cuadre de la semana».** Sin lista. Una vez a la semana sale una tarjeta: «¿Cuánto tenés hoy en la cuenta?» y un campo. La app contesta «Gastaste unos ₡X esta semana» y, si hay pegados, «de eso, ₡Z con detalle». Cubre efectivo y SINPE sin captura. Pide un número por semana, solo sirve con una cuenta principal, y toca el motor.

Las opciones 1 y 3 se pueden juntar: el cuadre da el total y la línea muestra lo que tiene detalle.

## 6. Fuentes evaluadas

1. support.ynab.com, «Approving and Matching Transactions», act. 28 set 2026, leída entera con curl [V]. Oficial. Dice qué hace, no cuánta gente lo usa. Describe cuentas conectadas de EE. UU. y otros países, no CR.
2. support.ynab.com, «Categorizing Transactions», act. 11 oct 2026 [V]; «Reconciling Accounts», act. 14 set 2026 [V]. Mismo límite.
3. Fichas de App Store en JSON (iTunes), 12 oct 2026: finerd, Copilot, Monarch, YNAB, Organizze, Mobills, BCR, BAC, PayShare [V]. Texto de venta; las calificaciones no miden uso. PayShare tiene 1 calificación: su ficha prueba el diseño, no la aceptación.
4. finerd.ai/mcp [V*], una sola frase útil. BAC «Mis finanzas» [V*], sin fecha; no abrí la app, así que no sé si trae Apple Pay.
5. Resúmenes del buscador [R]: ayuda y novedades de Copilot y Monarch (sus hosts están bloqueados), ayuda de Organizze, caso de Mobills con Belvo (marketing del proveedor), ayuda de finerd. No leí esas páginas y casi ninguna trae fecha.
6. Retención: eMarketer/Airship (gráfico de pago, solo el resumen), Adjust vía Trysonar, Panto y un blog que vende un paquete financiero [R]. Miden abrir la app, no registrar gastos; el último tiene interés comercial.
7. Research previo: `SINTESIS.md`, `A-pagos-solos.md`, `A1-finerd-hechos.md`, `B-funciones.md` (5–6 oct) [V según sus marcas]. Los toques y la prueba 2 siguen sin probar en iPhone.
8. **Sesgo que pesa.** Casi todo es de EE. UU., donde Plaid conecta bancos y no hay SINPE. Brasil tiene Open Finance regulado; un equivalente en Costa Rica no lo hallé [NV]; por eso la fila de Organizze es la que menos se parece a lo que Homecoming puede hacer. Todo sale de ayudas (lo que dicen que hacen), no de uso medido.
9. **Bloqueados, no rodeados:** help.finerd.ai, help.copilot.money, intercom.help, www.copilot.money, changelog.copilot.money, www.monarch.com, monarchmoney.com, help.monarch.com, ajuda.organizze.com.br, getfinny.app. Sin contenido útil: blog.finerd.ai (carga con JavaScript).

## Cómo llegué aquí

- **Supuse** que «lo gastado» es una cifra de apoyo y no el centro de Tu plata, y que la promesa de 6j sigue en pie salvo que Wilmer diga otra cosa.
- **Dudo** de los toques de Copilot y Monarch (resúmenes, no la página) y de cuánto de esto aplica con 3 a 5 grupos y gente sin educación financiera: ninguna fuente prueba ese público.
- **Sesgo:** busqué lo que ayuda a decidir «pegar cuenta de una»; la fuente más fuerte (YNAB) es una sola app. Skills: ninguno aplica (informe en Markdown). Sin pasar por `revisor-entrega`; le toca a quien cierre.
