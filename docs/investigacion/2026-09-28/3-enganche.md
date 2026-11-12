# R3 — Enganche honesto y retención en Homecoming

Fecha: 2026-09-28. Frente 3 del equipo de investigación. Alcance: cómo lograr que la gente vuelva a la app y siga con su plan, respetando el §9 del spec (toda mecánica se explica en pantalla con una frase; nada escondido) y las restricciones duras: todo en el teléfono, sin servidor ni cuentas, un solo `index.html`, iOS Safari instalada como PWA, público sin educación financiera, voseo tico, simpleza.

Convención de confianza en este informe:
- **Verificado**: abrí la fuente primaria (o una secundaria seria) y leí el dato.
- **Plausible**: el dato aparece en varios resúmenes de buscador o en una fuente secundaria, pero no pude abrir la primaria.
- **No encontrado**: lo busqué y no apareció, o apareció solo en blogs sin fuente.

---

## 1. Resumen en 10 líneas

1. La evidencia más sólida para un producto como Homecoming es la de **recordatorios** y **seguimiento del progreso**, no la de gamificación: recordatorios mensuales subieron el ahorro un 6 % y, cuando mencionaban la meta concreta, un 16 % (Karlan, McConnell, Mullainathan y Zinman; verificado en el paper).
2. Los efectos son **modestos y de corto plazo**: el compromiso SEED subió saldos 82 % al año, pero a los 2,5 años la diferencia ya no era significativa (plausible). Nada de esto "instala" un hábito para siempre; hay que sostener la cita.
3. Un hábito tarda una **mediana de 66 días** (rango 18–254) y **fallar un día no lo arruina** (Lally 2010; verificado vía fuente secundaria). Eso desmiente la lógica de las rachas que se rompen.
4. El **día de pago** es el disparador natural: más de la mitad de la gente gasta 25 % más ese día (Olafsson y Pagel; plausible). Homecoming ya tiene la cita fija con el día de pago; hay que convertirla en un check-in de 30 segundos.
5. Los benchmarks de retención de apps de finanzas son **malos y contradictorios** entre proveedores (D30 entre 2 % y 25 % según quién mida). Para Homecoming la métrica honesta no es D1/D7/D30 sino **"volvió el día de pago"**.
6. En iOS **no hay forma de mandar una notificación programada sin servidor**: Web Push (iOS 16.4+) exige app instalada y un servidor que empuje; la Notification Triggers API murió. Lo que sí existe sin servidor: el archivo `.ics` (ya está), el **puntito en el ícono** (Badging API, iOS 16.4+, instalada y con permiso de notificaciones) y, como truco frágil, una automatización de Atajos del propio usuario.
7. Las rachas que se rompen tienen evidencia de daño (dependencia y abandono al fallar; Renfree et al. 2016, plausible) y el spec ya las prohíbe. La racha que solo suma, que ya existe, es la versión honesta.
8. **Ponerle nombre** al ahorro y separarlo en partes sube el ahorro (Soman y Cheema 2011: 72 % más con dos sobres; plausible). Nequi lo explota con "bolsillos" con nombre y foto.
9. Los reguladores (FTC, CFPB, UE) castigan **cancelaciones difíciles, propinas por vergüenza, urgencia falsa y cobros escondidos**. Homecoming no cobra ni tiene cuentas, así que el riesgo legal es casi nulo; el riesgo real es de **confianza**: una app que se siente manipuladora se borra.
10. Recomendación: cinco mecánicas, todas pequeñas y explicables en una frase, en este orden: check-in del día de pago, puntito en el ícono, ahorro y próxima deuda con nombre y hito temprano, comparación con uno mismo, y "arranque nuevo" en el primer día del mes y el aguinaldo.

---

## 2. Hallazgos, con fuente y nivel de confianza

### (a) Hábitos y recordatorios en finanzas

**H1. Recordatorios para ahorrar (Karlan, McConnell, Mullainathan y Zinman, NBER WP 16205, 2010; Management Science 2016). Verificado (leí el PDF del NBER).**
- Tres experimentos de campo en Bolivia, Perú y Filipinas, con clientes nuevos de cuentas de ahorro con meta. Un grupo al azar recibió un recordatorio **mensual** por SMS o carta.
- Resultado: los que recibieron recordatorios ahorraron **6 % más** (p entre 0,065 y 0,079) y fueron **3 puntos porcentuales más propensos a llegar a su meta**.
- Los recordatorios que **mencionaban el gasto concreto** para el que ahorraban (en Perú, donde el cliente etiquetaba la cuenta) subieron el ahorro **16 %**; los que no lo mencionaban **no tuvieron efecto**. La diferencia es significativa.
- **No** encontraron diferencia entre mensajes enmarcados como pérdida o como ganancia, entre recordatorios tardíos o regulares, ni entre mensajes escritos por el cliente o por el banco.
- Entre personas con inconsistencia temporal (impacientes), el efecto en saldos fue de 47 % (p = 0,07).
- Duración medida: el período de compromiso de la cuenta (6 a 12 meses). No hay seguimiento de largo plazo. Los autores notan que enviar por SMS tiene costo marginal casi cero y un banco siguió usándolos.
- Lectura para Homecoming: el recordatorio que funciona **nombra la cosa concreta** («el pago de Tarjeta Promerica», «tu ahorro para el marchamo»), no dice «revisá tus finanzas». Y la cadencia probada es **mensual**, la misma que el día de pago.

**H2. Compromiso SEED (Ashraf, Karlan y Yin, QJE 2006). Verificado en la página de J-PAL; el seguimiento largo es plausible.**
- 1 777 clientes del Green Bank de Caraga, Filipinas. Se ofreció una cuenta que **bloquea el retiro hasta llegar a una meta** (fecha o monto), sin mejor interés (4 % anual igual que una cuenta normal).
- Aceptó el **28 %** de los ofrecidos. A los 12 meses, la mitad había depositado más allá de la apertura y un tercio depositaba con regularidad; J-PAL estima que SEED ayudó a **cerca del 10 % del grupo tratado** a ahorrar más.
- Saldos promedio del grupo tratado: **+42 % a 6 meses, +82 % a 12 meses**, sin desplazar ahorro fuera del banco. También más poder de decisión de las mujeres en el hogar (0,14–0,25 desviaciones estándar).
- A los 2,5 años, el efecto en saldos bancarios bajó a 33 % y **dejó de ser significativo** (resumen del buscador del working paper de HBS 09-100; no pude abrirlo).
- Lectura para Homecoming: el compromiso funciona para una minoría que lo elige; no es para todos y se desvanece. La app no puede bloquear plata (no toca dinero), pero sí puede ofrecer el compromiso blando de **declarar una meta con nombre y fecha** y volver a mostrarla.

**H3. Formación de hábitos (Lally, van Jaarsveld, Potts y Wardle, European Journal of Social Psychology 2010). Verificado vía Wikipedia («Habit», cita el paper); detalles de la muestra son plausibles (resúmenes).**
- 96 voluntarios eligieron una conducta diaria en un contexto fijo («después del desayuno») durante 12 semanas.
- Tiempo para llegar al 95 % de la automaticidad máxima: **mediana 66 días, rango 18 a 254**. Conductas simples (agua con el desayuno) en 20–30 días; complejas (50 abdominales) en 60–150.
- **Perder una oportunidad no afectó materialmente** el proceso. Solo el 48 % llegó a la asíntota en las 12 semanas.
- Lectura para Homecoming: la conducta objetivo (anotar el pago el día de pago) es mensual, así que en la escala de Lally hablamos de **años**, no de semanas. Diseñar para "instalar un hábito" en 30 días es una fantasía; diseñar para que la cita del día de pago sea trivial y agradable durante 12 meses es realista. Y fallar un mes no debe castigarse.

**H4. Efecto "arranque nuevo" (fresh start; Dai, Milkman y Riis, Management Science 2014; Beshears, Dai, Milkman y Benartzi, OBHDP 2021). Plausible (no pude abrir los PDF; leí resúmenes y la ficha de RePEc del segundo).**
- 2014: en tres estudios de archivo, búsquedas de «diet» en Google, visitas al gimnasio y compromisos en una web de metas **suben después de hitos temporales**: inicio de semana, mes, año, semestre, cumpleaños, feriados.
- 2021: a más de 6 000 empleados universitarios les mandaron por correo una oferta para subir su aporte de retiro; cuando la fecha de inicio se enmarcó como un arranque nuevo (cumpleaños, primer día de la primavera), **subieron más las contribuciones** que con una fecha ordinaria. Efecto real pero **modesto**.
- Lectura para Homecoming: el primer día del mes, el 1 de enero y la llegada del aguinaldo (1 nov–20 dic) son momentos para **proponer** una revisión del pago, no para presionar.

**H5. Monitorear el progreso (Harkin et al., Psychological Bulletin 2016, meta-análisis). Plausible (PDF bloqueado; resúmenes concordantes).**
- 138 estudios, N = 19 951. Las intervenciones que aumentan la frecuencia con que la persona **mira su progreso** mejoran el logro de metas. El efecto es mayor cuando el progreso **se registra** (no solo se piensa) y cuando es público.
- La afirmación de blogs de que «diario supera a semanal» **no la pude verificar** en el meta-análisis.
- Lectura para Homecoming: la pestaña Progreso y el tarrito ya son esto. Lo que falta es que la persona **lo vea en el momento del pago** (el cierre del check-in debe mostrar el antes/después).

**H6. Día de pago (Olafsson y Pagel, Review of Financial Studies 2018, «The Liquid Hand-to-Mouth»). Plausible (abstract y resúmenes; datos de Islandia vía la app Meniga, 2011–2015).**
- **Más de la mitad de la población sube su gasto más de 25 % el día de pago**, incluso con colchón de liquidez y salario alto; el patrón es homogéneo en toda la distribución de ingreso.
- Lectura: el día de pago es cuando hay plata y cuando se decide. La cita fija de Homecoming está bien puesta; el riesgo es que la app llegue tarde (después de que la plata se fue). El recordatorio del `.ics` debería caer **la mañana del día de pago**, no la noche.

**H7. Gradiente de meta y progreso dotado (Kivetz, Urminsky y Zheng, JMR 2006; Nunes y Drèze, JCR 2006). Plausible (PDF bloqueado; resúmenes coincidentes).**
- Tarjeta de café de 12 sellos con 2 regalados se completa más rápido que una de 10 vacía, aunque el esfuerzo sea el mismo; las compras se aceleran al acercarse al premio. Nunes y Drèze en un autolavado: ~34 % de tarjetas completadas con 2 sellos previos contra ~19 % con tarjeta vacía.
- El spec ya lo aplica con honestidad: el tarrito **arranca con lo ya pagado** (progreso real, no regalado) y «te faltan N horas».

**H8. Ponerle nombre y separar (Soman y Cheema, Journal of Marketing Research 2011, «Earmarking and Partitioning»). Plausible (PDF bloqueado por la red; resúmenes de varias fuentes).**
- Trabajadores de bajos ingresos en India: el ahorro apartado en **dos sobres** en vez de uno subió de 241 a 414 rupias (**72 % más**); un **recordatorio visual** de la meta (foto de los hijos) también subió la tasa de ahorro.
- Un trabajo posterior de los mismos autores advierte del reverso: cuando la plata está etiquetada, la gente a veces **no la usa cuando debería** («Knowing When to Spend»).
- Lectura: el fondo de emergencia debería poder llevar **nombre** («para si se daña el carro») y los escalones de semana / 1 / 2 / 3 meses ya funcionan como particiones.

**H9. Rachas y dependencia (Renfree, Harrison, Marshall, Stawarz y Cox, CHI 2016 EA, «Don't Kick the Habit»). Plausible (todas las copias bloqueadas; resúmenes concordantes de ACM, UCL y Semantic Scholar).**
- Estudio cualitativo de la app Lift: recordatorios y rachas **sí ayudan a repetir** la conducta, pero crean **dependencia** de la app; esa dependencia es **frágil**: cuando la gente abandona la app, abandona también la conducta.
- El dato «un estudio de CHI 2020 encontró que quien usa rachas rígidas tiene 63 % más probabilidad de abandonar tras fallar un día» circula en blogs de apps de hábitos **sin cita**; **no encontré** ese estudio. No lo usen.
- Duolingo (su propio blog, no pude abrirlo): «Streak Freeze» redujo 21 % la fuga de usuarios en riesgo; «Streak Wager» subió 14 % la retención a día 7. Fuente comercial e interesada; plausible en dirección, no en magnitud.
- Lectura: la racha de Duolingo funciona **porque castiga**; y por eso el spec la prohíbe. «Semanas con pagos» que solo suma es la variante honesta; el precio es que engancha menos, y está bien.

### (b) Retención en apps de finanzas personales

**H10. Benchmarks. Plausible en el mejor de los casos; las cifras se contradicen entre sí.** Adjust y Mixpanel bloquearon el acceso directo; lo que sigue viene de agregadores que los citan y de resúmenes del buscador.

| Fuente (según la citan) | D1 | D7 | D30 | Nota |
|---|---|---|---|---|
| Adjust, Mobile App Trends 2026, vertical finanzas | — | — | **2 %** (era 3 %) | «la caída más fuerte de todas las categorías»; citado por blogs (getpanto, uxcam). |
| Adjust, todas las verticales, 2026 | 25–26 % | 11–13 % | 5–7 % | Top cuartil: D1 > 30 %, D7 > 15 %, D30 > 8 %. |
| Adjust (año anterior), fintech | 22 % | — | — | D7 y D30 «sin cambio». |
| Mixpanel Benchmarks 2024 | semana 1 promedio bajó de 50 % a 28 %; fintech ~27 % en semana 1, ~15 % al año | | | Definición distinta (semanas, no días). |
| Otro agregador (enable3/apsteq) | — | — | 15–25 % «finanzas» | Probablemente banca con depósito directo; no comparable. |

- Sesgo: todas son empresas que venden atribución, analítica o push. Les conviene que la retención parezca un problema que su producto resuelve. Y mezclan bancos (uso obligado) con apps de presupuesto (uso voluntario).
- Conclusión útil: en apps de presupuesto, **menos de 1 de cada 10 personas sigue a los 30 días** es lo normal. Y Homecoming **no es una app de uso diario**: su conducta central ocurre una o dos veces al mes. Medir D1/D7 es medir lo que no importa. La métrica propia debería ser: **¿volvió en la ventana del día de pago (±3 días)? ¿anotó el pago?** Se puede calcular en el teléfono, sin servidor, y mostrarla a Wilmer en las pruebas con 5 personas.

**H11. Patrones de las apps que retienen. Plausible (páginas comerciales y reseñas; YNAB abierta).**
- **YNAB**: método con cuatro reglas y **rutina explícita** diaria/semanal/mensual (leí «The Five-Minute YNAB Routine»: «Paso cero: abrí YNAB. Pegalo a algo que ya hacés todos los días»). La rutina del día 1 del mes (asignar la plata) es el ritual central. Un blog afirma «75 % de retención a 12 meses» para YNAB; **no encontré** la fuente y YNAB cobra suscripción anual, lo que infla ese número.
- **Monarch**: «Month in Review» (resumen del mes: categorías, flujo, patrimonio). **Copilot**: widgets nativos, Apple Watch, atajos de Siri, «cola de revisión» de transacciones; los tres son apps nativas con servidor y suscripción, nada de eso aplica a una PWA sin servidor.
- **Nequi** (Colombia, 25 millones de usuarios en 2025 según El Colombiano): «Bolsillos» con **nombre y color** (hasta 200), «Metas» con **nombre y foto** y aporte programado, «Colchón» como fondo de emergencia. Nombres más comunes de bolsillos: «ahorro», «mercado», «arriendo», «rifa», «Mami» (Blu Radio; no pude abrir la nota). Es Soman y Cheema hecho producto.
- **Mercado Pago «cajitas»**: **no encontrado**. Lo que aparece con ese nombre son las «Cajitas» de **Nu México** (metas con nombre). Mercado Pago ofrece «apartar plata para metas» y rendimientos; el nombre «cajitas» no es suyo.
- **Monefy**: anotar un gasto en un toque desde el widget; su retención se atribuye a que registrar toma dos segundos. **Fintonic** (España, 600–700 mil usuarios activos según sus propias notas): alertas de comisiones y cobros duplicados; su enganche es la alerta útil, no el juego.
- Patrón común: **un ritual con nombre y fecha** (día 1, día de pago), **una acción de 2 segundos**, **cosas con nombre propio**, y **una alerta que ahorra plata**. Nadie de los serios usa rachas punitivas.

### (c) Lo técnico en una PWA en iOS sin servidor

**H12. Web Push. Verificado (blog de WebKit, 16 feb 2023, y «Meet Declarative Web Push», 27 mar 2025).**
- Desde **iOS/iPadOS 16.4**, las web apps **agregadas a la pantalla de inicio** pueden pedir permiso de notificaciones, solo **en respuesta a un toque del usuario**. Usa el mismo servicio APNs que las apps nativas; no hace falta cuenta de desarrollador de Apple, pero **sí un servidor** que mande el mensaje a `*.push.apple.com`. En Safari (no instalada) no hay push.
- Desde **iOS 18.4**, «Declarative Web Push» permite notificaciones sin service worker y más confiables, pero **sigue necesitando un servidor que empuje**. WebKit exige `userVisibleOnly`: no hay push silencioso.
- **Conclusión: sin servidor no hay notificación push. Punto.** Cualquier «alternativa» que use un servicio de push de terceros (OneSignal, etc.) es un servidor, viola la restricción 1 y además mete un tercero que ve cuándo abre la app cada persona.

**H13. Notificaciones locales programadas. Verificado (página de Chrome for Developers, solo cabecera; resúmenes concordantes).**
- La **Notification Triggers API** (programar una notificación local sin red) fue un origin trial de Chrome y **se abandonó**; nunca llegó a estable ni a Safari. En iOS **no existe** forma web de programar una notificación local para más tarde.

**H14. Badging API (puntito con número en el ícono). Verificado (blog de WebKit, 25 abr 2023).**
- Disponible **solo en web apps de la pantalla de inicio**, iOS 16.4+. `navigator.setAppBadge(n)` y `clearAppBadge()` se pueden llamar cuando la app está abierta; el badge **solo se muestra si el usuario dio permiso de notificaciones** (`Notification.requestPermission()` desde un toque). Si dio permiso, el número aparece de inmediato y **queda en el ícono al cerrar la app**. El usuario puede dejar el permiso y apagar el badge en Ajustes; la app nunca sabe cuál eligió.
- Detalle: en Safari, pasar 0 o nada **quita** el badge en vez de mostrar un punto sin número (issue de MDN browser-compat-data). Usar siempre un número ≥ 1.
- **Es la única señal «afuera de la app» que se puede poner sin servidor.** Se fija al cerrar (p. ej., 1 = «hay un pago de este mes por anotar») y se limpia al anotarlo. No puede cambiar sola mientras la app está cerrada: si la persona no abre la app, el número que dejó es el que queda. Para Homecoming eso alcanza: el mes que viene, cuando el `.ics` la traiga, el puntito ya dice «1».

**H15. Archivo de calendario (.ics). Ya existe en la app. Verificado en el código y el spec.**
- Es el único recordatorio **programado** posible sin servidor. Cae en el calendario del teléfono, con la alerta que el usuario elija; funciona sin la app abierta. Limitación: hay que exportarlo cada vez que cambia el día de pago y confiar en que el usuario lo agregue. Mejora barata: que el evento sea **recurrente mensual** con alerta a las 8 a. m. del día de pago y con el nombre de la deuda más grande en el título.

**H16. «Agregar a pantalla de inicio». Verificado (WebKit 16.4; Apple Support; resúmenes de iOS 26).**
- No hay `beforeinstallprompt` en iOS; la app solo puede **explicar** el gesto (Compartir → Agregar a pantalla de inicio). Desde iOS 16.4 los navegadores de terceros también pueden agregarla. En iOS 26, según varias notas, todo sitio agregado abre como web app por defecto. Instalada obtiene: push (con servidor), badge, ícono, ventana propia, **contador propio de días de uso** para la limpieza de almacenamiento.

**H17. Almacenamiento. Verificado (blog de WebKit «Updates to Storage Policy», 10 ago 2023, y declaraciones de WebKit de 2020).**
- El tope de 7 días de ITP borra `localStorage` de sitios en Safari sin interacción; las web apps de la pantalla de inicio **tienen su propio contador** y su uso reinicia el reloj. Aun así, WebKit puede **desalojar** datos bajo presión de disco por orden de uso menos reciente; `navigator.storage.persist()` pide modo persistente. Homecoming debería pedirlo tras el onboarding y **seguir insistiendo en el respaldo**: una app que se usa una vez al mes es candidata al desalojo si el teléfono se llena. Esto es un riesgo de retención real: si la persona vuelve y no está su plan, no vuelve más.

**H18. Atajos de Siri y widgets. Plausible (foros de Glide y PairDrop; web.dev).**
- **Widgets: no existen** para web apps en iOS. **App Intents / Siri: no** para web apps. Los «app shortcuts» del manifest (menú al mantener presionado el ícono) **no funcionan en iOS**.
- Truco: el usuario puede crear en **Atajos** una automatización personal «a las 8:00 del día 24 → Abrir URL `webapp://homecoming...`»; con el prefijo `webapp://` abre la app instalada en vez de Safari (reportado en foros para iOS 17–26; no lo pude verificar y puede cambiar). Es frágil, requiere que el usuario arme la automatización a mano y no es explicable en una frase. No lo recomiendo como mecánica; a lo sumo, una nota en Ajustes «para expertos» más adelante.

**H19. Participación de iPhone en Costa Rica. No encontrado.** StatCounter bloqueado. Queda como pregunta abierta; importa porque en Android sí existen `beforeinstallprompt`, badges sin permiso previo en Chrome y app shortcuts.

### (d) Mecánicas concretas evaluadas

Criterios: evidencia (de arriba), riesgo de manipulación, costo de construir (pequeño = menos de un día en `index.html` con pruebas; medio = 2–3 días; grande = más), y si pasa la regla de la frase.

| Mecánica | Evidencia | Riesgo de manipulación | Costo | ¿Pasa la frase? |
|---|---|---|---|---|
| Check-in de 30 s el día de pago («¿Ya pagaste?») | H1 (recordatorio mensual que nombra la cosa), H5 (registrar el progreso), H6 (día de pago) | Bajo si es una pregunta y un botón, sin culpa por «no» | Medio: pantalla corta, estado «este mes ya respondí», reutiliza «Ya pagué» | Sí |
| Puntito en el ícono cuando hay pago por anotar | H14 (técnica); H1 por analogía (recordatorio) | Bajo: número real (1 = un pago por anotar), se va al anotar; se explica al pedir permiso | Pequeño: ~40 líneas + pedido de permiso desde un botón | Sí |
| Racha que no se rompe («N meses con pago») | Ya existe; H3 (fallar un día no arruina), H9 (rachas punitivas dañan) | Bajo. Ojo: no mostrar «se te fue el mes» | Cero (hecho) | Sí |
| Cierre de quincena / mes («Así te fue este mes») | H5 (mirar progreso), H4 (arranque nuevo) | Bajo si compara con uno mismo; alto si mete metas que la app inventa | Medio | Sí |
| Meta con nombre (ahorro «para…», próxima deuda en caer) | H1 (16 % cuando se nombra la meta), H8 (72 % con nombre y partición), Nequi | Bajo. No prometer cifras: «la gente que lo nombra ahorra más» es cierto pero se siente vendedor | Pequeño: un campo `fund.name` en S y en el diccionario | Sí |
| Hito temprano (8 h con el primer pago) | H7 (gradiente de meta), ya en el spec | Bajo mientras sea capital real | Pequeño | Sí |
| Comparar con uno mismo («cuando empezaste debías X horas; hoy Y») | H5; consistente con «no comparar con otros» | Bajo; ojo cuando el saldo subió (intereses): decir la verdad sin drama | Pequeño: `payments` ya guarda todo | Sí |
| Celebración breve al cumplir + consejo después | Ya existe; H7 | Bajo | Cero | Sí |
| Arranque nuevo (1.º de mes, enero, aguinaldo): «buen momento para revisar tu pago» | H4 (modesto) | Bajo si es una invitación que se cierra | Pequeño: paso dinámico con ventana de fechas (ya hay uno para aguinaldo) | Sí |
| Racha que se rompe / «streak freeze» | H9 (dependencia, abandono); Duolingo (funciona porque castiga) | Alto | Pequeño | **No** (la explicación honesta la mata: «te hacemos sentir que perdés para que vuelvas») |
| Push diario o «a la hora de la ansiedad» | H12: imposible sin servidor; el spec lo prohíbe | Alto | Requiere servidor | **No** |
| Puntos, monedas, «XP», ligas, comparación con otros | Sin evidencia en finanzas; requiere servidor para ligas; H5 dice «público» ayuda pero aquí no hay red | Alto: convierte deuda en juego | Grande | **No** |
| Casi-gano, recompensas aleatorias, contadores y escasez falsos | Prohibidos en §9; FTC 2022 los lista como engañosos | Muy alto | — | **No** |
| Check-in diario | Frecuencia ajena a la conducta (mensual); Monefy lo hace porque registra gastos, Homecoming no | Medio (culpa) | Medio | Débil: «¿para qué me preguntan todos los días si pago una vez al mes?» |

### (e) Qué no hacer: patrones oscuros documentados y regulación

**H20. FTC, «Bringing Dark Patterns to Light» (septiembre 2022). Plausible (PDF y comunicado bloqueados; resúmenes de bufetes y del CRS).**
- Informe de personal tras el taller de abril de 2021. Cataloga: **urgencia falsa** (contadores que mienten), **cargos escondidos**, **roach motel** (fácil entrar, difícil salir), **confirmshaming** (avergonzar para que aceptes), **consentimiento confuso**, productos metidos al carrito sin permiso. Posición: son prácticas «injustas o engañosas» bajo la Sección 5 de la FTC Act.

**H21. Casos en fintech. Plausible (comunicados de la FTC bloqueados; resúmenes de prensa jurídica; Wikipedia verificada para Amazon, Adobe y Uber).**
- **FTC v. Dave (nov. 2024, referido al DOJ dic. 2024)**: anuncia «hasta $500» que casi nunca da; «tarifa exprés» no revelada; **propinas** cobradas sin consentimiento claro (más de $149 millones en propinas 2022–mitad de 2024); al bajar la propina, la app **le quita comida a un niño de caricatura** hasta dejar el plato vacío. Eso es confirmshaming aplicado a plata.
- **FTC v. Brigit (nov. 2023, $18 millones en reembolsos)**: prometía adelantos «instantáneos» de hasta $250; membresía de $9,99 al mes casi imposible de cancelar (varias páginas en la app, luego ir a la web, obligar a dar una razón, llamados repetidos a quedarse).
- **CFPB v. SoLo Funds (mayo 2024)**: patrones oscuros para inducir «propinas» y «donaciones» en préstamos entre personas. (Comunicado no abierto; resumen de Consumer Finance Monitor.)
- **Amazon Prime**: la FTC demandó en junio de 2023 por el flujo de cancelación «Iliad»; **acuerdo de $2 500 millones el 25 de septiembre de 2025** ($1 000 M de multa, $1 500 M de reembolsos a ~35 millones de personas). En la UE ya había aceptado en 2022 cancelar en dos clics. **Adobe**: acuerdo de $150 M en marzo de 2026 por el plan «anual pagado mensual» preseleccionado. **Uber One** (abril 2025): cancelar podía requerir 23 pantallas y 32 acciones (Uber lo niega). (Wikipedia «Dark pattern», verificado.)
- **CFPB, circular de enero de 2023 (verificada en el archivo del CFPB)**: las «opciones negativas» (suscripciones que se renuevan solas) violan la CFPA si no revelan los términos de forma clara, no obtienen consentimiento informado o **hacen difícil cancelar**. En abril de 2023 el CFPB dijo además que los patrones oscuros pueden ser conducta **abusiva** si hacen los términos «materialmente menos accesibles o salientes».

**H22. Unión Europea. Plausible (textos legales bloqueados; resúmenes de bufetes y del Parlamento Europeo).**
- **DSA, artículo 25** (Reglamento 2022/2065): prohíbe a las plataformas diseñar interfaces que **engañen o manipulen** o que «distorsionen o perjudiquen materialmente» la capacidad de decidir libre e informadamente. Aplica a plataformas en línea, no a una PWA local.
- **Digital Fairness Act**: la Comisión planea presentar la propuesta a **finales de 2026**; apunta a patrones oscuros, **diseño adictivo** (funciones hechas para maximizar tiempo y plata explotando sesgos), marketing con influencers y perfilado de vulnerabilidades. Es la primera norma que nombra explícitamente el diseño adictivo (rachas, recompensas variables, scroll infinito) como problema.

**H23. Qué significa para Homecoming.**
- Legalmente, casi nada aplica: no hay cobros, suscripciones, cuentas ni recolección de datos. En Costa Rica no encontré regulación específica de patrones oscuros; la Ley 7472 de defensa del consumidor cubre publicidad engañosa en general (no lo investigué a fondo; fuera de alcance).
- Lo que sí aplica es la **lección de confianza**: cada caso arriba es una empresa que ganó plata a corto plazo y perdió la confianza (y la plata) después. Para un público que ya desconfía de los bancos, la app que **no** hace estas cosas y **lo dice** («nada aquí te apura ni te avergüenza; solo te recuerda») es la ventaja.
- Regla práctica que sale de todo esto y que ya está en el §9: **si la frase que explica la mecánica te da vergüenza mostrarla, la mecánica es un patrón oscuro.**

---

## 3. Comparaciones y tablas

### 3.1 Tamaño y duración de los efectos en la literatura

| Intervención | Efecto | Duración medida | Confianza | Aplicable sin servidor |
|---|---|---|---|---|
| Recordatorio mensual genérico (Karlan et al.) | +6 % saldo; +3 pp meta | 6–12 meses | Verificado | Solo por `.ics` |
| Recordatorio que nombra la meta (Karlan et al., Perú) | +16 % saldo | 6–12 meses | Verificado | `.ics` con nombre de la deuda / meta |
| Cuenta de compromiso SEED | +82 % saldo a 12 m; 28 % la acepta; ~10 % la usa | Se desvanece a 2,5 años | Verificado / plausible | Solo compromiso blando (declarar meta) |
| Dos sobres con nombre (Soman y Cheema) | +72 % ahorro | Semanas | Plausible | Sí (nombre y escalones del fondo) |
| Progreso dotado (Nunes y Drèze) | 34 % vs 19 % de completación | Programa de lealtad | Plausible | Ya (tarrito arranca con lo pagado) |
| Arranque nuevo (Beshears et al. 2021) | «Modesto», aumento de aportes | Una campaña | Plausible | Sí (pasos dinámicos por fecha) |
| Monitorear progreso (Harkin 2016) | Positivo, mayor si se registra | Variada | Plausible | Ya (Progreso) |
| Hábito diario (Lally 2010) | 66 días mediana | 12 semanas | Verificado (secundaria) | N/A: la conducta aquí es mensual |
| Streak freeze (Duolingo) | −21 % fuga | Corto | Plausible, fuente interesada | Prohibido por §9 |

### 3.2 Qué puede hacer una PWA en iOS para «llamar» al usuario, hoy

| Canal | ¿Existe en iOS? | Versión mínima | ¿Necesita instalada? | ¿Necesita servidor? | ¿Explicable en una frase? |
|---|---|---|---|---|---|
| Web Push | Sí | 16.4 (18.4 declarativo) | Sí | **Sí** | Sí, pero no se puede |
| Notificación local programada | **No** | — | — | — | — |
| Badge en el ícono | Sí | 16.4 | Sí | No | Sí: «El número dice cuántos pagos de este mes faltan por anotar.» |
| Evento de calendario (.ics) | Sí | Cualquiera | No | No | Sí: «Te lo pone en tu calendario; la alerta la elegís vos.» |
| Widget | **No** | — | — | — | — |
| Siri / App Intents | **No** | — | — | — | — |
| App shortcuts del manifest | **No** en iOS | — | — | — | — |
| Automatización de Atajos (`webapp://`) | Truco de usuario | ~17 | Sí | No | No (requiere armarla a mano) |
| Correo / SMS | Requiere servidor | — | — | Sí | — |

### 3.3 Homecoming hoy contra los patrones de las apps que retienen

| Patrón | YNAB | Nequi | Monefy | Homecoming hoy | Falta |
|---|---|---|---|---|---|
| Ritual con fecha | Día 1 del mes | Aporte programado | — | Cita con el día de pago | Convertirla en check-in de 30 s |
| Acción de 2 segundos | Aprobar transacción | — | Un toque en el widget | «Ya pagué» | Que sea lo primero que ve el día de pago |
| Cosas con nombre propio | Categorías | Bolsillos con nombre y foto | Categorías | Deudas con nombre | Nombre para el ahorro de emergencia |
| Señal fuera de la app | Push | Push | Widget | `.ics` | Badge |
| Mirar el progreso | Age of Money | Metas | Gráfico | Tarrito, horas, logros | Mostrarlo justo después de anotar el pago |
| Rachas punitivas | No | No | No | No (solo suma) | Mantenerlo así |

---

## 4. Recomendación

### 4.1 Cinco mecánicas recomendadas, en orden

**1. Check-in del día de pago (30 segundos).** El día de pago (±3 días, según `payday`), Hoy abre con una sola pregunta arriba: «¿Ya hiciste el pago de {deuda más grande del mes}?» con «Ya pagué» (abre lo que ya existe) y «Todavía no». «Todavía no» no regaña: guarda que ya se respondió este mes y dice «Te lo volvemos a preguntar cuando abrás». Después de anotar el pago, una pantalla de dos líneas: horas que volvieron a casa este mes y cuánto falta para que caiga la primera deuda. Nada más.
- **Frase en pantalla:** «Cada día de pago te preguntamos una sola cosa: si ya hiciste el pago. Anotarlo toma medio minuto.»
- Evidencia: H1, H5, H6. Costo: medio. Riesgo: bajo si el «no» no castiga.
- Complejidad que agrega: un estado nuevo (`checkin: {month, answered}`) y una tarjeta condicional. Es la mecánica que más justifica su costo.

**2. Puntito en el ícono (Badging API).** Al cerrar la app o al cambiar de mes, si hay pagos del mes sin anotar, `setAppBadge(n)` con n = pagos pendientes; al anotarlos, `clearAppBadge()`. El permiso se pide **solo** desde un botón en Ajustes o al final del recorrido, con la explicación antes del diálogo del sistema. Si no da permiso o no está instalada, no pasa nada.
- **Frase en pantalla:** «El número en el ícono dice cuántos pagos de este mes faltan por anotar. Se va cuando los anotás. No mandamos avisos.»
- Evidencia: H14 (técnica), H1 (recordatorio que nombra lo concreto). Costo: pequeño. Riesgo: bajo; la única trampa sería dejar un número que no corresponde a nada real.
- Ojo: solo iOS 16.4+ instalada; en Safari sin instalar no existe. Y usar n ≥ 1, nunca 0 para «mostrar punto».

**3. Ahorro con nombre, próxima deuda con nombre y hito temprano.** Un campo opcional «¿Para qué es tu ahorro?» (S.fund.name), que aparece en Ahorro y en el recibo («Ahorro para si se daña el carro»). En Deudas, la frase «{name} queda en cero en unos N meses» ya nombra la meta; agregar el hito de 8 horas del primer pago (ya en el spec, por construir). El `.ics` debe llevar en el título el nombre de la deuda y del ahorro.
- **Frase en pantalla:** «Un ahorro con nombre se respeta más. Ponele el tuyo; podés cambiarlo cuando querás.»
- Evidencia: H1 (16 % al nombrar la meta), H8 (72 % con nombre y partición), H7, Nequi. Costo: pequeño. Riesgo: bajo; no prometer porcentajes en pantalla.

**4. Compararte solo con vos.** En Progreso, una línea fija: «Cuando empezaste ({mes}) debías {X} horas. Hoy debés {Y}.» Y en el cierre del check-in: «Este mes volvieron {h} horas a casa.» Si el saldo subió (intereses, deuda nueva), decirlo igual, sin rojo: «Este mes subió {h} horas. Pasa cuando el pago no cubre los intereses; revisá tu pago.»
- **Frase en pantalla:** «Solo te comparamos con vos: lo que debías cuando empezaste y lo que debés hoy.»
- Evidencia: H5; coherente con «no comparar con otros» del spec. Costo: pequeño (todo sale de `payments` y `debts`). Riesgo: bajo. Requiere guardar el primer estado (saldo inicial en horas) al empezar el plan; hoy se puede reconstruir del historial.

**5. Arranque nuevo, tres veces al año.** Paso dinámico que aparece el 1.º de enero (una semana), la primera semana de cada mes solo si hubo un cambio de salario o de pago pendiente, y con el aguinaldo (ya existe el paso). Texto de invitación, no de presión, y se puede cerrar.
- **Frase en pantalla:** «Empieza un mes nuevo. Es buen momento para revisar cuánto pagás; cambiarlo toma un minuto y no se guarda nada hasta que lo confirmés.»
- Evidencia: H4 (modesto pero replicado con plata real). Costo: pequeño. Riesgo: bajo; el riesgo es el ruido, por eso pocas veces al año.

Mejora sin costo casi: el evento `.ics` **recurrente mensual**, alerta a las 8 a. m. del día de pago, título con el nombre de la deuda más grande del mes (H1, H6, H15). Y pedir `navigator.storage.persist()` después del onboarding (H17), porque la peor pérdida de retención es volver y no encontrar el plan.

### 4.2 Cinco mecánicas que se rechazan y por qué

1. **Racha que se rompe (con o sin «congelador»).** Funciona porque castiga (Duolingo lo sabe); crea dependencia y abandono al fallar (H9); Lally muestra que fallar un día no arruina el hábito, así que el castigo ni siquiera se justifica. La frase honesta sería «te hacemos sentir que perdés para que volvás»: no pasa el §9.
2. **Notificaciones push (propias o por un servicio de terceros).** Técnicamente exigen servidor (H12); un servicio externo es un servidor de alguien más que sabe cuándo abrís la app. Rompe la restricción 1 y la promesa «todo vive en tu teléfono». Y el spec prohíbe avisos «a la hora de la ansiedad».
3. **Puntos, monedas, niveles, ligas o comparación con otras personas.** Sin evidencia en finanzas de gente endeudada; convierte la deuda en juego; las ligas necesitan servidor; el spec pide comparar solo con uno mismo. El tarrito y los stickers ya dan la recompensa por conducta real; agregar una moneda ficticia mezcla plata de verdad con plata de mentira.
4. **Urgencia, escasez o «casi-gano» artificiales** («¡te faltó poquito!», contadores, «solo hoy»). Es exactamente lo que la FTC cataloga como engañoso (H20) y lo que el §9 prohíbe. En una app de deuda, además, la urgencia es real todos los días; fabricar más es cruel.
5. **Check-in diario o preguntas de humor/reflexión.** La conducta que importa es mensual; preguntar a diario genera culpa y ruido (patrón de Renfree: dependencia), agrega una pantalla y un estado más, y el «reflexión semanal» ya fue parqueado en v7 por complejidad. Si en las pruebas con 5 personas alguien pide «anotar gastos del día», eso es otro producto.

También se descartan por costo/beneficio, no por ética: automatización de Atajos con `webapp://` (frágil, no explicable), y cualquier rediseño de «gamificación» grande. Y se mantiene sin cambio lo que ya está y funciona: progreso dotado real, racha que solo suma, celebración breve, consejo después de pagar.

---

## 5. Riesgos

- **Sobrestimar el efecto.** Lo mejor de la literatura da 6–16 % más ahorro por recordatorios y efectos que se desvanecen en 2–3 años. Ninguna mecánica va a convertir a Homecoming en una app diaria, y no debería. El riesgo es que Wilmer o el equipo esperen D30 de apps sociales.
- **Permiso de notificaciones para el badge.** Pedirlo mal (al abrir, sin explicar) hace que la gente diga que no y no se puede volver a pedir desde la web; queda en Ajustes de iOS. Hay que pedirlo desde un botón, después de explicar, y aceptar el «no».
- **Badge falso.** Si un bug deja el «1» cuando no hay nada pendiente, es un patrón oscuro accidental y la persona pierde la confianza. La prueba debe cubrirlo (fijar, anotar, limpiar; cambio de mes; deuda quitada).
- **Desalojo de almacenamiento.** Una app que se abre una vez al mes es la primera en salir cuando el teléfono se llena. `persist()` no garantiza nada; el respaldo sigue siendo la única red.
- **Check-in que regaña.** Un «Todavía no» que vuelve a aparecer cada vez que se abre la app se vuelve nag. Máximo una pregunta por mes; si respondió «no», callar hasta el mes siguiente o hasta que toque «Ya pagué».
- **Comparación con uno mismo cuando las cosas van mal.** Si la deuda subió, la frase honesta duele. Tiene que ir acompañada del paso siguiente («revisá tu pago»), no sola.
- **Nombre del ahorro y efecto «no lo gasto aunque deba».** Soman y Cheema advierten que etiquetar puede hacer que la gente no use el fondo en una emergencia real. La hoja de «Gasto sorpresa» debe decir claramente «para esto es el ahorro».
- **Sesgo de este informe.** La mayoría de las fuentes primarias de retención (Adjust, Mixpanel, Duolingo, YNAB) están bloqueadas o son interesadas; los números de benchmarks son los que menos confío. Y yo tiendo a favorecer lo que ya está en el spec; traté de compensarlo listando lo que no encontré.

---

## 6. Preguntas abiertas

1. ¿Qué proporción de las personas objetivo tiene iPhone con iOS 16.4 o más? (StatCounter bloqueado.) Si la mayoría usa Android, el badge y la instalación son más fáciles y vale la pena probarlo ahí también.
2. ¿Cuántos de los testers instalan la app en la pantalla de inicio? Sin instalar no hay badge y el `.ics` es todo lo que hay.
3. ¿El evento `.ics` recurrente se importa bien en el Calendario de iPhone y en Google Calendar (Android)? Probar con el archivo real.
4. ¿La pregunta del check-in debe ser por la deuda más grande, por «todos los pagos del mes» o una por deuda? Probar con 5 personas.
5. ¿Cómo medir «volvió el día de pago» sin servidor? Propuesta: la app guarda en S una lista de meses con check-in respondido, y Wilmer la lee en las pruebas presenciales o en el respaldo exportado.
6. ¿Funciona `webapp://` en iOS 26 para abrir la app instalada desde Atajos? Solo para saber si vale una nota «para expertos».
7. ¿Existe regulación costarricense sobre diseño manipulador en apps (MEIC, Ley 7472)? No lo investigué.
8. ¿La racha «semanas con pagos» debería pasar a «meses con pagos»? La conducta es mensual; semanas infla el número sin sentido.

---

## 7. Fuentes evaluadas, una por una

Formato: qué es · quién publica · sesgo posible · cómo la vi.

1. **Karlan, McConnell, Mullainathan y Zinman, «Getting to the Top of Mind: How Reminders Increase Saving», NBER WP 16205 (2010).** Paper académico con tres experimentos aleatorizados. NBER (working paper, no revisado por pares en esa versión; la final salió en Management Science 2016). Sesgo bajo; financiado por Gates, CGAP, Ford, NSF. **Abierta y leída (PDF).**
2. **J-PAL, «Commitment Savings Products in the Philippines» (ficha de la evaluación de Ashraf, Karlan y Yin).** Resumen institucional de un RCT. J-PAL (MIT), promotor de los RCT; sesgo hacia presentar resultados positivos, pero cita cifras del paper. **Abierta y leída.**
3. **Ashraf, Karlan y Yin, «Tying Odysseus to the Mast», QJE 2006, y HBS WP 09-100 (seguimiento).** Papers académicos. **No pude abrir** ni el PDF de navaashraf.com ni el de HBS; el dato de 2,5 años viene del resumen del buscador. Plausible.
4. **Lally et al., «How are habits formed», EJSP 2010.** Paper académico, 96 participantes. Wiley bloqueado (403). Verificado vía **Wikipedia «Habit»** (abierta), que cita el paper con las cifras 66 y 18–254; detalles adicionales de resúmenes de blogs (thebehavioralscientist, keelify, bloqueados).
5. **Dai, Milkman y Riis, «The Fresh Start Effect», Management Science 2014.** Paper académico con datos de archivo. Wharton, UCLA, SSRN y katymilkman.com **bloqueados**. Plausible por resúmenes concordantes.
6. **Beshears, Dai, Milkman y Benartzi, «Using fresh starts to nudge increased retirement savings», OBHDP 2021.** Paper con experimento de campo (>6 000 empleados). Ficha de **IDEAS/RePEc abierta** (sin abstract útil); resultados de resúmenes. Plausible.
7. **Harkin et al., «Does monitoring goal progress promote goal attainment?», Psychological Bulletin 2016.** Meta-análisis, 138 estudios. APA y White Rose **bloqueados**. Plausible por resúmenes.
8. **Olafsson y Pagel, «The Liquid Hand-to-Mouth», RFS 2018.** Paper con datos de una app islandesa. Solo resúmenes (OUP no intentado). Plausible.
9. **Kivetz, Urminsky y Zheng, JMR 2006; Nunes y Drèze, JCR 2006.** Papers de marketing sobre gradiente de meta. PDF de Chicago **bloqueado**. Plausible.
10. **Soman y Cheema, «Earmarking and Partitioning», JMR 2011.** Paper con experimento de campo en India. Rotman **bloqueado** («host not in allowlist»). Plausible por varios resúmenes (besci.org, Medium, ResearchGate).
11. **Renfree, Harrison, Marshall, Stawarz y Cox, «Don't Kick the Habit», CHI 2016 EA.** Estudio cualitativo de la app Lift. ACM, UCL Discovery, Northumbria y SciSpace **bloqueados**. Plausible; los resúmenes son idénticos entre sí (probablemente citan el abstract).
12. **Blogs de apps de hábitos (habitdoom, ehm-tech, tracebyme, etc.) sobre «streak anxiety» y el «estudio CHI 2020, 63 %».** Contenido de marketing de apps que venden rachas «que perdonan». Sesgo alto. **No encontré el estudio**; no lo usé como evidencia.
13. **Duolingo, blog «How Streaks keep learners committed».** Fuente corporativa, interesada. **Bloqueado**; cifras (−21 % fuga, +14 % D7) vienen de resúmenes y de StriveCloud/medium. Plausible en dirección.
14. **Adjust, «What makes a good retention rate» y «Mobile App Trends 2026».** Empresa de atribución; vende medir retención. **Bloqueado.** Cifras vía uxcam, getpanto, apsteq (blogs de proveedores de analítica; sesgo comercial). Plausible pero contradictorio con otros.
15. **Mixpanel, Benchmarks Report 2024 y página fintech 2025.** Empresa de analítica de producto. **Bloqueados** (PDF no devolvió texto útil). Cifras de resúmenes (Seven Peaks, hemodata). Plausible.
16. **AppsFlyer.** No apareció una página primaria; solo agregadores que la citan. No verificado.
17. **YNAB, «The Five-Minute YNAB Routine» (2023).** Blog corporativo; sesgo hacia su método. **Abierta y leída.** El «75 % de retención a 12 meses» viene de un blog tercero (envelopebudgeting/fintechreads), no de YNAB; no verificado.
18. **Monarch, Copilot (páginas de comparación: monarch.com, NerdWallet, WalletGrower, TechRadar).** Marketing y reseñas. Sesgo comercial y de afiliados. Solo resúmenes.
19. **Nequi: Centro de ayuda («Cómo crear un Bolsillo», «Cómo crear una meta»), blog, Blu Radio («nombres más populares»), El Colombiano (25 millones de usuarios).** Fuentes corporativas y de prensa colombiana. Ayuda de Nequi y Blu Radio **bloqueadas**; resúmenes. Plausible.
20. **Mercado Pago (blog México), Nu México («Cajitas»), El Financiero, Expansión.** Corporativas y prensa. Solo resúmenes. Confirman que «Cajitas» es de Nu; «cajitas de Mercado Pago» **no encontrado**.
21. **Monefy (App Store, monefy.com) y Fintonic (fintonic.com, adslzone).** Corporativas. Solo resúmenes. Cifras de usuarios de Fintonic son autodeclaradas.
22. **WebKit blog, «Web Push for Web Apps on iOS and iPadOS» (Eidson y Simmons, 16 feb 2023).** Fuente primaria de Apple. **Abierta y leída.**
23. **WebKit blog, «Badging for Home Screen Web Apps» (Cáceres y Eidson, 25 abr 2023).** Primaria. **Abierta y leída.**
24. **WebKit blog, «Meet Declarative Web Push» (Eidson, 27 mar 2025).** Primaria. **Abierta y leída.**
25. **WebKit blog, «Updates to Storage Policy» (Liu, 10 ago 2023).** Primaria. **Abierta y leída.**
26. **Chrome for Developers, «Notification Triggers API».** Primaria de Google. **Abierta** pero el texto útil no salió (solo menú); el estado «abandonada, nunca llegó a estable» viene de resúmenes y del hilo de blink-dev. Verificado en lo esencial.
27. **MDN browser-compat-data, issues #19248 y #19300 (setAppBadge en Safari).** Rastreador público de bugs. Solo resúmenes. Plausible (el comportamiento con 0 lo confirma indirectamente el blog de WebKit al hablar de clearAppBadge).
28. **web.dev, «Enhancements» (app shortcuts).** Documentación de Google. **Abierta y leída**: los app shortcuts son para Android y escritorio; en iOS no.
29. **Foros: Glide Community (iOS 26 beta, `webapp://`), PairDrop issue #391, Apple Developer Forums 732594.** Reportes de usuarios/desarrolladores. Bloqueados o con verificación humana. Plausible, sin verificar.
30. **Apple Support, «Turn a website into an app in Safari on iPhone»; MobiLoud, MagicBell (guías de PWA en iOS).** Apple es primaria; MobiLoud y MagicBell venden envoltorios nativos y push (sesgo: exagerar limitaciones de PWA). Solo resúmenes.
31. **iTnews, WebKit (2020) sobre el tope de 7 días de ITP y las web apps de pantalla de inicio.** Prensa técnica citando a John Wilander (WebKit). Resúmenes. Plausible; coherente con el blog de WebKit de 2023.
32. **FTC, «Bringing Dark Patterns to Light» (sept. 2022) y comunicado.** Primaria gubernamental. **Bloqueados.** Contenido vía Arnold & Porter, Davis+Gilbert, CRS (Congress.gov). Plausible.
33. **FTC v. Dave (nov. y dic. 2024), FTC v. Brigit (nov. 2023).** Primarias gubernamentales **bloqueadas**; detalles vía Consumer Finance Monitor (Ballard Spahr, bufete que defiende a fintechs: sesgo hacia minimizar, pero los hechos citados son de la demanda), Greenberg Traurig, PYMNTS, ABA Banking Journal. Plausible.
34. **CFPB, circular sobre opciones negativas y patrones oscuros (enero 2023).** Primaria gubernamental (archivo). **Abierta y leída.**
35. **CFPB v. SoLo Funds (mayo 2024).** Comunicado del CFPB devolvió 404 (posiblemente movido). Vía Consumer Finance Monitor (resumen). Plausible.
36. **Wikipedia, «Dark pattern».** Enciclopedia colaborativa; **abierta y leída**. Verifica Amazon ($2 500 M, 25 sept. 2025), Adobe ($150 M, marzo 2026), Uber One, Intuit, y las definiciones de confirmshaming y roach motel. Confianza media-alta; las cifras citan prensa.
37. **DSA, artículo 25 (EUR-Lex).** Primaria. **Bloqueada.** Texto vía Cambridge (EJRR), CHI 2026, digitalfairnessact.com. Plausible.
38. **Digital Fairness Act: EPRS briefing (Parlamento Europeo, 2025), Goodwin, Osborne Clarke, Lexology.** EPRS es primaria institucional (bloqueada); los bufetes tienen sesgo hacia alarmar a clientes. Solo resúmenes. Plausible.
39. **OCF (Oficina del Consumidor Financiero, Costa Rica), encuesta de endeudamiento (2020/2021) y encuesta 2025 vía CRHoy.** OCF es una ONG del sector financiero (financiada por entidades; sesgo posible hacia el crédito regulado). Página de OCF **abierta y leída**: 7 de cada 10 ticos con deudas; los de menores ingresos deben a familiares y tiendas de electrodomésticos, no a tarjetas. CRHoy (34 % del ingreso a deudas, 2025) **bloqueado**; resumen. Contexto, no evidencia de enganche.
40. **StatCounter, cuota de sistemas operativos móviles en Costa Rica.** Primaria de medición. **Bloqueada.** No encontrado.

---

## Cómo llegué aquí

- Supuse que la conducta que hay que sostener es **anotar el pago el día de pago** (una o dos veces al mes), no «abrir la app». Todo el ranking sale de ahí; si Wilmer quiere uso más frecuente, cambia el análisis.
- Pesé más los experimentos de campo con plata real (Karlan, Ashraf, Soman, Beshears) que los benchmarks de proveedores de analítica, que además no pude abrir y se contradicen.
- Mis dudas grandes: los números de retención (H10), la magnitud de lo de Duolingo (fuente interesada), y si `webapp://` sirve en iOS 26. Y no pude abrir Lally, Dai/Milkman, Harkin ni Renfree en primaria; los marqué como plausibles aunque los resúmenes coinciden.
- Sesgos posibles: tiendo a validar lo que el spec ya decidió (racha que solo suma, cita con el día de pago); lo compensé buscando evidencia en contra de las rachas y encontrando que la evidencia en contra de las punitivas es más débil de lo que los blogs dicen (el «63 %» no existe). También tiendo a preferir soluciones pequeñas de código; el check-in de 30 s es la más cara y aun así la puse primera porque es la que la literatura respalda.
