# V3 — Veredicto escéptico sobre R3 (enganche honesto y retención)

Fecha: 2026-09-28. Revisé primero lo que la sección 6e9 del spec usa o cita, y después los hallazgos «verificado» que deciden algo. Fuentes abiertas con leer.py salvo donde digo «solo resumen».

## 1. Lo que 6e9 usa directamente

### 1.1 Puntito en el ícono (Badging API) — la técnica: CONFIRMADA; la mecánica tal como se propone: REFUTADA
- Abrí WebKit «Badging for Home Screen Web Apps» (Cáceres y Eidson, 25 abr 2023) y «Web Push for Web Apps on iOS and iPadOS» (Eidson y Simmons, 16 feb 2023). Confirman: solo instalada, iOS 16.4+; el número aparece solo con permiso de notificaciones pedido desde un toque; `setAppBadge(0)` = borrar; el usuario puede apagar el badge y la app no se entera.
- Lo que R3 no dice: WebKit escribe que `setAppBadge` cambia el número «mientras el usuario tiene la web app abierta en primer plano o mientras atiende eventos push en segundo plano». Sin servidor no hay push, así que el número solo cambia con la app abierta. Consecuencia lógica:
  - Si la persona anotó todo este mes, el badge queda en 0. El mes siguiente, con la app cerrada, sigue en 0: **no avisa justo cuando hace falta**.
  - Para que el mes siguiente «ya diga 1» (lo que R3 promete en H14), habría que dejarlo en 1 aunque este mes no falte nada. Eso hace falsa la frase del spec «dice cuántos pagos de este mes faltan por anotar» y deja un número permanente (ruido; el propio R3 lo llama «patrón oscuro accidental»).
  - «Al cerrar la app» no existe como evento fiable en iOS; `pagehide`/`visibilitychange` no están probados para badge en WebKit (no encontré nada).
- Además: para ver el badge, iOS muestra el diálogo del sistema «… quiere enviarte notificaciones». La frase del spec «No mandamos avisos» contradice lo que el teléfono le pregunta. Para el público objetivo eso confunde; va contra la regla de la frase (§9) y la simpleza.
- Veredicto: el badge no cumple lo que promete sin servidor. Bajarlo de «entra» a «probar solo si Wilmer acepta un número que se actualiza al abrir la app», o sacarlo.

### 1.2 «Notificaciones push: en iPhone exigen servidor» — CONFIRMADA
- WebKit 2023: push usa APNs; hace falta un servidor que mande a `*.push.apple.com`; no hace falta cuenta de desarrollador. WebKit «Meet Declarative Web Push» (27 mar 2025): iOS 18.4, sin service worker pero con suscripción remota; `userVisibleOnly` obligatorio, sin push silencioso. Confirmado.

### 1.3 Recordatorio de calendario «mensual, con el nombre de lo que toca» — la evidencia: CONFIRMADA; que sea algo nuevo: REFUTADO
- Karlan, McConnell, Mullainathan y Zinman, NBER WP 16205 (2010), texto del PDF: recordatorio mensual +6 % (p 0,079 / 0,065), +3 pp llegar a la meta; en Perú, recordatorio que menciona el gasto +16 %, el que no lo menciona sin efecto; sin diferencia pérdida/ganancia, tardío/regular, cliente/banco; 47 % en inconsistentes (p 0,07). Todo confirmado. Matiz que R3 omite: el 16 % **no** tuvo efecto significativo en llegar a la meta; y es ahorro, no pago de deudas.
- El código actual (`app/index.html`) ya genera un .ics con `RRULE:FREQ=MONTHLY`, un evento por deuda en su día de cobro (`d.due`) a las 9:00, con el nombre de la deuda en el título y alertas 2 días antes y a la hora. R3 (H15 y «mejora sin costo») lo presenta como mejora pendiente y dice que hay que reexportar «cada vez que cambia el día de pago»: falso para el evento que ya existe (es recurrente). Lo único nuevo sería un evento en el **día de pago** (no el de cobro). 6e9 lo lista como mecánica que «entra» sin decir que ya existe.

### 1.4 «Un ahorro con nombre se respeta más» — REFUTADA como está dicha
- Soman y Cheema, JMR 48 (2011) S14–S22: solo resumen (Rotman, SSRN bloqueados; resumen de SAGE/besci vía buscador): 414 vs 241 rupias con dos sobres (72 %) y efecto de un recordatorio visual (foto de hijos). Plausible. Pero el efecto es de **sobres físicos con efectivo** para jornaleros en India, no de un campo de texto en una app.
- Karlan et al. (PDF abierto), Perú: darle al cliente una **foto de su meta** al abrir la cuenta **no cambió el ahorro**; lo que funcionó fue el recordatorio que nombra la meta justo antes de depositar. La etiqueta sola no alcanza.
- Sussman y O'Brien, JMR 2016, «Knowing When to Spend» (solo resumen de SAGE): etiquetar el ahorro hace que la gente **prefiera endeudarse a interés alto** antes que usar el ahorro, creyendo que es lo responsable. R3 atribuye este paper a «los mismos autores» (Soman y Cheema): **error de autoría**. Para un público con tarjetas caras, «se respeta más» puede empujar a pasar el imprevisto a la tarjeta.
- Veredicto: nombre opcional, sí; frase «se respeta más», no. Y el nombre sirve si va en el recordatorio (.ics), no solo en la pestaña.

### 1.5 «Es el check-in del día de pago que recomienda la investigación» — REFUTADA
- R3 recomendó una sola pregunta arriba en Hoy (±3 días del pago). 6e9 lo convierte en una lista de 5 pasos dentro de una pestaña. La evidencia citada (Karlan 2016; Cadena y Schoar 2011) es de recordatorios que **llegan de afuera** (SMS, carta). Una lista dentro de la app solo la ve quien ya abrió la app. No hay estudio que respalde la lista como mecanismo de enganche; es plausible como guía de qué hacer, no como «lo que recomienda la investigación».
- R3 se contradice: en 4.1 dice que tras «Todavía no» «te lo volvemos a preguntar cuando abrás»; en Riesgos, «si respondió no, callar hasta el mes siguiente».

### 1.6 «Compararte solo con vos: Cuando empezaste debías {X} horas» — PLAUSIBLE, con dos huecos
- Harkin et al. 2016 (monitorear progreso) no lo pude abrir (R3 tampoco): queda plausible.
- Hueco 1: el modelo de datos de 6e9 no guarda el punto de partida. Hoy la app puede reconstruir «debías» como deuda actual + capital pagado (`principalPaid`), pero eso falla con deudas agregadas después, saldos editados o intereses que suben el saldo. R3 dice «hoy se puede reconstruir del historial»: solo en el caso simple.
- Hueco 2: horas = deuda ÷ (salario ÷ 173). Si el salario cambió, X e Y se miden con varas distintas (decisión pendiente de Wilmer, 6e5 D «horas con el salario de cada pago»). La frase puede decir que la deuda bajó cuando solo subió el salario.

### 1.7 Rechazos (push, rachas que se rompen, puntos o ligas, urgencia falsa, check-in diario) — CONFIRMADOS en lo técnico; evidencia de daño de rachas: NO PUDE VERIFICAR
- Renfree et al. CHI 2016 y Duolingo: bloqueados de nuevo (crossref y blog de Duolingo dieron ERROR). Siguen plausibles.
- Ojo, el código: `onTimeStreak()` cuenta meses **seguidos** con todo pagado y se corta con un mes faltante (logros «Dos/Tres meses al día»). R3 dice que la única racha es «Semanas con pagos», que solo suma. Hay una racha que se rompe por debajo; los logros ganados parecen quedarse, pero conviene revisarlo contra el §9.

## 2. Hallazgos «verificado» de R3 que deciden algo

| Afirmación de R3 | Veredicto | Evidencia |
|---|---|---|
| Karlan: +6 %, +3 pp, +16 % con meta nombrada | Confirmada | PDF NBER abierto (ver 1.3) |
| SEED: 28 % acepta, +42 % a 6 m, +82 % a 12 m, ~10 % ayudados, 1 777 clientes | Confirmada | Ficha J-PAL abierta |
| SEED a 2,5 años: 33 % y no significativo | No pude verificar | HBS 09-100 dio ERROR |
| Lally: «mediana 66 días», 18–254 | Confirmada en cifra; la fuente es Wikipedia, que dice «average» (promedio) | Wikipedia «Habit» abierta. «Verificado vía Wikipedia» no es primaria |
| Olafsson y Pagel: «más de la mitad sube su gasto más de 25 % el día de pago» | Refutada (no encontrada) | Abstract en IDEAS/RePEc abierto: dice que hay respuesta al día de pago, homogénea, sin esa cifra. Un resumen del buscador da otra cifra (70 % más en el cuartil bajo, 40 % en el alto), tampoco verificada. No usar el «25 %» |
| WebKit: badge solo instalada, con permiso, 0 = borrar | Confirmada | Blog WebKit abierto |
| WebKit: push necesita servidor; 18.4 declarativo | Confirmada | Blogs WebKit abiertos |
| Storage: desalojo LRU, `persist()` según heurísticas como «abierta desde pantalla de inicio» | Confirmada | «Updates to Storage Policy» abierto. Lo de «contador propio de 7 días» no está en esa página: plausible |
| Notification Triggers abandonada | No volví a abrir; coherente | — |
| Soman y Cheema 72 % | Plausible (solo resumen) | ver 1.4 |
| «Knowing When to Spend» de Soman y Cheema | Refutada | Es de Sussman y O'Brien (JMR 2016) |
| Benchmarks D30 (Adjust, Mixpanel) | No pude verificar | No los usa 6e9; no insistí |
| StatCounter Costa Rica | No encontrado (de nuevo ERROR) | — |

## 3. Contra las restricciones duras
- Badge: exige instalar la app **y** aceptar un diálogo de «notificaciones» cuando la app dice que no manda avisos. Choca con (4) una pregunta, palabras de la calle, (5) frase honesta y (7) simpleza. Además, sin servidor no cumple su promesa (ver 1.1).
- Automatización de Atajos con `webapp://`: viola (4) y (5); R3 ya la descarta.
- Métrica «volvió el día de pago» guardada en S: cabe en (1) si solo se lee en persona o del respaldo que la persona entrega; no agregar envío automático.
- Todo lo demás (check-in, nombre, comparación, arranque nuevo, `persist()`) cabe en las restricciones.

## 4. Lo que faltó
- **Evidencia sobre pago de deudas, no ahorro:** Cadena y Schoar, NBER WP 17020 (2011), abstract abierto: SMS mensual antes del vencimiento sube 7–9 % la probabilidad de pagar a tiempo y baja 2 días el atraso, igual que bajar 25 % la tasa. Karlan, Morten y Zinman, NBER WP 17952 (2012), abstract abierto: los SMS de cobro **solo** mejoran el pago de forma robusta si llevan el nombre del oficial de crédito, y solo con clientes que ya lo conocían. Evidencia mixta: el recordatorio impersonal de una app no está garantizado.
- **Efecto secundario de los recordatorios de pago:** Medina, RFS 2021 (Brasil, solo resumen): recordar el pago de la tarjeta bajó 14 % los cargos por atraso pero subió 9 % los sobregiros; quienes ya usaban sobregiro pagaron 5 % más en total. Para Homecoming: el recordatorio debe caer cuando hay plata (día de pago), no solo en el día de cobro, que es lo que hace el .ics actual.
- Chile (OECD-OPSI, recordatorios de pago de tarjeta): no se abrió (ERROR).
- **Costa Rica:** cuota de iPhone sigue sin dato (StatCounter bloqueado). Si la mayoría usa Android, el caso principal (restricción 3) cambia de peso. SINPE Móvil: ~2 millones de operaciones diarias (745,5 millones en 2025 según prensa que cita al BCCR; solo resúmenes) respalda la cifra de 6e9.
- Regulación tica de patrones oscuros (Ley 7472, MEIC): R3 la dejó fuera; sigue sin revisar.

## 5. Correcciones al texto de 6e9
Ver el objeto devuelto (correcciones_al_spec_6e9).

## Fuentes abiertas en esta revisión
- WebKit, Badging (2023), Web Push (2023), Declarative Web Push (2025), Storage Policy (2023): primarias de Apple; sesgo hacia presentar bien su plataforma. Abiertas.
- Karlan et al. NBER 16205 (PDF ya descargado, releído). Primaria académica.
- J-PAL SEED: institucional, abierta.
- NBER 17020 (Cadena y Schoar) y 17952 (Karlan, Morten y Zinman): abstracts abiertos.
- IDEAS/RePEc, Olafsson y Pagel: abstract abierto.
- Wikipedia «Habit»: secundaria, abierta.
- Solo resumen del buscador: Soman y Cheema (SAGE), Sussman y O'Brien (SAGE), Medina (OUP), SINPE Móvil (Diario Extra, nopasanada).
- ERROR: HBS 09-100, Rotman, SSRN, crossref, Duolingo, StatCounter, sciencedaily, ResearchGate, OECD-OPSI, CBS.
