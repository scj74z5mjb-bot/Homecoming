# Vanguardia 4 · Premios de diseño fuera de Apple y Google (2023 a 2026)

Fecha: 2026-10-06. Barrido 4 de «vanguardia de UI/UX». El 1 (Apple) y el 2 (Google) están al lado; no repito lo que ya dicen, ni D3 («Lo que estas apps tienen en común», «Lo que ninguna hace»), ni `capturas-wilmer/D-interfaz.md` §6.

*Corregido el 6 oct con el veredicto del escéptico (`escepticos/premios-diseno.md`): 23 cambios. Lo de fondo: ninguna lista de premiados se pudo comprobar contra la página oficial (ni el informe ni el escéptico: sitios bloqueados y buscador agotado); Guideline y el premio del público de Avantaj suben a [V] por sus fichas; las rachas de Liv X y la racha «amable» de MeowJot bajan a [R]/[NV]; MeowJot rastrea uso y «todo queda en tu teléfono» no es cierto con el respaldo 6j; «un premio no es gente contenta» se queda en «el premio no dice nada de las estrellas»; superapps, lujo y gasto en juego no son moda: duran y no sirven; las notas de Play cambian por país.*

Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado · **[W] Wikipedia leída entera** (la agrego porque no es primaria ni es resumen del buscador: es secundaria, pero la abrí).

**Aviso grande:** los sitios de **todos** los premios están bloqueados (Red Dot, iF, D&AD, Fast Company, UX Design Awards, Webby, Awwwards, Core77, Dezeen, Lovie). También las notas de prensa de las empresas y la prensa. Por eso **casi todo lo que digo de los premios es [R]**. Lo [V] sale de las fichas de Google Play y de la App Store (lo que cada empresa dice de su app) y lo [W] de Wikipedia. **No vi ni una captura de estas apps. Nada está comprobado en iPhone.**

---

## Lo esencial (1 minuto)

1. **Todos estos premios cobran.** Cobran por inscribir y casi todos cobran otra vez si ganás: Red Dot 2.100 € al ganar [R], iF 2.500 € en UX [R], UX Design Awards 2.250 € si te nominan [R], Webby 495 US$ por inscripción [W]. Solo puede ganar quien paga por entrar. Apple y Google no cobran (barridos 1 y 2).
2. **Casi no hay apps de finanzas personales.** Lo que aparece son bancos grandes, tarjetas y agencias que inscriben a sus clientes. De las 10 que describo abajo, solo 2 son para ordenar tus cuentas (MeowJot y Pocketnest), y una es un concepto de estudiantes (BankMate).
3. **Lo premiado que le sirve a Homecoming se resume en tres patrones:**
   - **pasos cortos que esperan, en pocos minutos al mes** (Pocketnest, Fast Company 2023 [R]; Guideline, Fast Company 2024, ganadora en empresas medianas: lo dice su ficha de Play, que agrega «Fee paid for application» [V]);
   - **un personaje con racha** (si la racha castiga o no, la ficha no lo dice [NV]) (MeowJot: un gato al que le das salmón si anotás seguido; nominada a UX Design Awards 2025) [V ficha · R nominación];
   - **cuánto y cuándo pagás, arriba** (MyJCB, iF 2025) [V ficha · R premio]. Homecoming ya lo hace en Hoy [I].
4. **Lo premiado que es moda o hace daño a este público:** convertir el gasto con tarjeta en juego (Avantaj, UX Design Awards 2026), el banco «de lujo» (Liv X, Red Dot 2025), la IA que te cambia el inicio de orden (SuperSOL; ojo: no es lo que premió iF en 2023, que fue el inicio que arma la persona [R]) y la superapp (my.t money, Red Dot 2023) [V fichas · I juicio].
5. **El premio no dice nada de las estrellas.** my.t money (Red Dot 2023 o 2024 [R]) tiene 3,7 en la App Store de Mauricio [V]; Avantaj y MeowJot, también premiadas, tienen 4,9 [V].
6. **Accesibilidad:** las ocho fichas de la App Store revisadas (my.t money, Avantaj, MeowJot, Liv X, Guideline, Pocketnest, Qapital y Cleo, esta última premiada solo por su web) dicen «The developer has not yet indicated which accessibility features this app supports» [V]. D3 vio lo mismo en 7 de 9. Sigue siendo un hueco.
7. **Mi recomendación:** Homecoming no necesita pagar un premio. Sirve más copiar ideas que duran (sección 6) y probarlas con 5 personas [I].

---

## 1. Cómo lo hice

- Probé con curl y con WebFetch las páginas de los diez premios pedidos y de Lovie y CSS Design Awards. **Todas dieron 403 del proxy** (lista al final).
- Usé el buscador con consultas en inglés, español, portugués y coreano (Corea inscribe mucho en Red Dot e iF). Todo eso es [R].
- Leí en Wikipedia las páginas de Red Dot, Webby, iF, D&AD, Awwwards, Core77 y Dezeen [W]: sirven para cobros y críticas.
- Bajé las fichas de Google Play de 15 apps premiadas o nombradas (descargas, estrellas, descripción) [V] y las fichas de la App Store de 3 (estrellas, puesto, accesibilidad, privacidad) [V].
- **Imágenes: ninguna.** Las páginas que responden son Wikipedia, las tiendas, developer.apple.com, ynab.com y nngroup.com; las capturas de las tiendas están en hosts bloqueados (`is1-ssl.mzstatic.com`, `play-lh.googleusercontent.com`). Describo con palabras lo que dice cada ficha, no lo que se ve.

---

## 2. Los premios, uno por uno

| Premio | Quién y cómo | Finanzas que encontré (2023–2026) | Marca |
|---|---|---|---|
| **Red Dot: Brands & Communication Design** (Alemania) | Jurado de diseñadores; categorías «Apps», «Interface & User Experience Design»; en 2026, 18 categorías y 52 países | my.t money (2023, dos premios); Liv X (2025); Nordnet (2025, «Mobile Apps», subcategoría «Finance»); CashFlowApp (DeFi, año sin confirmar) | [R] · [W] cobro |
| **iF Design Award** (Alemania) | Jurado; disciplina «User Experience (UX)»; 10.651 inscripciones de 66 países en 2025 | Shinhan SOL (2023, UX); MyJCB (2025, «Communication UX»); Gulf Bank de Kuwait (2025, UX); KakaoBank (2026, pero por una campaña y una tarjeta, no por la app) | [R] |
| **D&AD** (Reino Unido) | «Lápices»; «Digital Design» incluye apps («Digital Experiences»); 668 lápices en 2025 | **Ninguna app de finanzas profesional** en lo que encontré. Estudiantes: BankMate para Barclays (New Blood 2023, Yellow Pencil). En 2024 el Black Pencil de Digital Design fue para visionOS de Apple | [R] |
| **Fast Company Innovation by Design** (EE. UU.) | Editores más paneles; tuvo categoría «Finance» hasta 2024 [R]; en 2024 ya había categorías por tamaño de empresa (ficha de Guideline) [V]; 2026 tiene 31 categorías | 2023: Capital One Cardless ATM (gana), Future, Selfbook (finalistas), Pocketnest y Bilt (menciones). 2024: «Where to Settle» de McCann (gana); Bundul, Guideline, Navan Connect, QuickBooks Money (menciones). 2025: AngelAi y Gifted Savings (menciones). 2026: Nubank [R, sin proyecto; su ficha solo nombra «Most Innovative Companies», otra lista de Fast Company, de negocios: puede ser una confusión] | [R] |
| **UX Design Awards** (IDZ, Berlín) | Dos temporadas al año; jurado nomina y elige | N26 «IBAN Switch» (2024, gana); Avantaj de Nexent Bank (2026, gana y premio del público); MeowJot (otoño 2025, nominada); Pebble, SAVEing, Akbank (nominadas) | [R] |
| **Webby** (EE. UU.) | Academia (IADAS) elige uno y el público vota otro («People's Voice») en cada categoría [W] | Apple Cash (2025, «Services & Utilities, General Apps»); Apple Pay (2026, «Shopping & Retail, Consumer Apps», también voto del público); TaxDome (2026, «Honoree» en la categoría renombrada «Fintech, Financial Services & Banking»). En 2024 la categoría de apps de finanzas tuvo de nominadas a TurboTax, Cash App, Claire, Westpac y Qapital; **no pude saber quién ganó** | [R] · [W] |
| **Awwwards** (España) | Premia **sitios web**, no apps [W] | La web de Cleo fue «Site of the Day» | [R] |
| **Core77** (EE. UU.) | Categoría «Interaction» | 2024: ninguna de finanzas. 2025: PiggyPay (estudiantes, alcancía física con sonido y movimiento) | [R] |
| **Dezeen Awards** (Reino Unido) | Arquitectura, interiores y diseño [W] | **No encontré categoría de apps** | [R] · [W] |
| **Mobile UX Awards** | — | No parece existir hoy. Lo último que encontré es «MUX Awards 2019» | [R] |
| Lovie (Europa, extra) | Misma academia que Webby (IADAS); Webby la lanzó en 2010 [W] | 2025, apps de «Financial Services & Banking»: oro «Breastmilk Money» (Herconomy), bronce «Well App» | [R] |

---

## 3. ¿Quién cobra? (el sesgo)

| Premio | Inscribir | Al ganar o al ser nominado | Voto del público | Marca |
|---|---|---|---|---|
| Red Dot | Sí (monto según fecha; no lo pude leer) | Sí: 2.100 € «Red Dot», 3.200 € «Best of the Best» (paquete básico, BCD 2025). Wikipedia: 1.950 a 7.500 € según categoría | No | [R] · [W] |
| iF | Sí: 250, 350 o 450 € según fecha (2025) | Sí: 300 € si pasa a jurado final; 2.500 € si gana en UX | No | [R] |
| D&AD | Sí: cientos de libras por pieza (ej. Digital Marketing 352–550 £) | No encontré cobro al ganar | No | [R] |
| Fast Company IBD | Sí: 295 US$ por categoría con descuento en 2022 [R]; en 2024 Guideline dice que pagó por inscribirse [V]; monto de hoy [NV] | No encontré | No | [R] · [NV] hoy |
| UX Design Awards | Sí: 320 € profesional, 70 € «New Talent» | Sí: 2.250 € si te nominan | Sí («Public Choice») | [R] |
| Webby | Sí: 495 US$ (2024) | Hay que pagar para ir a la ceremonia [W] | Sí («People's Voice») | [W] |
| Awwwards | Sí: unos 50–65 US$ por sitio | No | Comunidad más jurado | [R] |
| Core77 | Sí: 235–435 US$ (ciclo 2026) | No encontré | No | [R] |
| Dezeen | Sí [I] (monto [NV]) | [NV] | [NV] | [I] |
| **Apple Design Awards / Google Play** | **No** | **No** | No | barridos 1 y 2 |

Qué significa [I, con apoyo W]:
- **Gana quien paga y quien tiene a alguien que inscriba.** Bancos grandes y agencias, no apps chicas. Casi toda la información de Red Dot sobre finanzas que encontré viene del blog de **una sola agencia** (UXDA, de Letonia), que diseñó Liv X y my.t money y se promociona con eso.
- **Se premia mucho.** Alan Posener, en un artículo de Die Welt de 2020 titulado «Un punto rojo como máquina de imprimir plata», dice que en Red Dot gana «about every fifth product submitted» [W]. Es una sola fuente, de 2020, sobre Red Dot en general. A favor: Red Dot rifa 50 inscripciones gratis al año entre diseñadores jóvenes [W].
- **Webby recibe críticas por cobrar para entrar y para ir** [W]. El voto del público premia a quien mueve a su gente, no necesariamente al mejor diseño [I].
- **Lo más limpio:** D&AD (jurado muy duro, poco premio en finanzas) y los premios sin cobro de Apple y Google [I].

---

## 4. Diez apps premiadas, a fondo

En cada una: qué premiaron, qué hay en la interfaz (según la ficha, porque no vi capturas), cuánta gente la usa, si le sirve a Homecoming y si es algo que dura o moda.

### 4.1 Pocketnest (EE. UU.) · Fast Company IBD 2023, mención en «Finance»

- **Qué premiaron:** la categoría honra productos con «human-centered design to help people manage their money» [R]. Pocketnest dice que guía por «10 themes of financial wellness» en «three minutes a week» [R, nota de la empresa]. **Cita del jurado: no la pude leer** [NV].
- **Interfaz:** te hace preguntas, conecta tus cuentas, te pasa por calculadoras y te deja **una lista de «To-Dos»** que «live on your To-Do List until you're ready to tackle 'em», con recordatorios. Promete «No note-taking, mumbo-jumbo jargon, finance degree» [V ficha Play]. La ficha abre con «Do you have 10 minutes a month to get your finances in order?» [V]. Ojo: la ficha dice 10 minutos al mes y la nota de prensa 3 minutos por semana. No cuadran.
- **Gente:** muy poca. 1K+ descargas en Play, 30 reseñas, 4,6 [V]. Llega por bancos y cooperativas que la contratan («partners with your Financial Institution») [V].
- **¿Le sirve a Homecoming?** El patrón sí: pasos que esperan sin apuro, sin jerga, poco tiempo. Homecoming ya tiene «próximos pasos dinámicos» (CLAUDE.md) [I]. Lo nuevo sería **decir cuánto tiempo pide** [I].
- **Dura** [I]: la lista guiada de pendientes es vieja y sigue.

### 4.2 Guideline (EE. UU.) · Fast Company IBD 2024, ganadora en «Mid-Size business» [V ficha] y mención en «Finance» [R]

- **Qué premiaron:** una app de jubilación pensada para que la usés **unos 10 minutos al mes**: «designed purposefully not to be overused» [R]. El 40 % de su gente ya se inscribía desde el teléfono [R]. Ojo: «10 minutos al mes» es también la frase de la ficha de Pocketnest; para Guideline no lo pude confirmar.
- **Interfaz:** configurar en minutos desde el teléfono; cambiar aportes «with just a few taps»; un cuestionario para elegir portafolio; ver avance y total ahorrado [V ficha Play]. Cuando hay noticias del mercado, la explicación aparece al frente [R].
- **Gente:** 10K+ descargas, 4,7 con 311 reseñas [V]. Ahora es parte de Gusto [V].
- **¿Le sirve?** El principio sí: **una app que te quiere poco tiempo adentro**, al revés de las que buscan engancharte [I]. El producto no (el 401(k) no existe en Costa Rica).
- **Dura** [I].

### 4.3 MeowJot (Tailandia, Kasikorn X, del grupo Kasikorn) · UX Design Awards otoño 2025, nominada (no ganó); DEmark 2025 «Best Design»

- **Qué premiaron:** «Thailand's first automated cross-bank expense tracking app». El reto de diseño fue explicar «how and when MeowJot records data», buscando el punto entre lo automático y lo transparente [R].
- **Interfaz** [V ficha Play]:
  - abrís la app y **resume sola los comprobantes de transferencia** de los bancos tailandeses;
  - resumen de entradas y gastos por categoría, filtro por banco, anotar a mano;
  - **«Salmon Streaks»**: rachas por anotar seguido, con las que alimentás a un gato;
  - más de 300 íconos «cute» y temas de temporada (plan pago);
  - **el mes empieza el día que te pagan** («Custom month start date — match your payday cycle», en el plan pago);
  - dice qué lee y qué no: «only reads transfer-slip images from bank apps. It does not read other photos».
- **Gente:** 500K+ descargas, **4,9 con 7,33K reseñas** [V]. La prensa tailandesa dice 600K [R].
- **¿Le sirve?** Mucho, en tres cosas [I]:
  1. un personaje cálido con racha (Homecoming tiene chanchito y tarrito, pero no un personaje que «vive» con vos);
  2. el mes atado al día de pago (Homecoming ya tiene «Cuando te pagan» y día de pago; confirma el rumbo);
  3. decir en una línea qué datos lee y cuáles no. Ojo: su ficha de la App Store declara «Data Used to Track You: Usage Data» [V]. Dice qué fotos lee, pero rastrea uso.
  Leer comprobantes es el tema de `A-pagos-solos.md`; en Costa Rica serían comprobantes de SINPE [I]. **No comprobado en iPhone.**
- **Dura y moda mezcladas:** personaje y racha duran; «MeowDoo», su función de plata con adivinación, es moda local [R].

### 4.4 MyJCB (Japón) · iF Design Award 2025, «Communication UX»

- **Qué premiaron:** JCB dice que el diseño salió de encuestas a miles de personas y más de 50 entrevistas [R]. Los criterios de iF son «differentiation, form, function, idea and sustainability» [R]. **Cita del jurado: no la encontré** [NV].
- **Interfaz:** en la página de inicio, **el monto del pago más cercano, la fecha de pago y los puntos**; también avisos para no gastar de más; ordenar y filtrar el estado de cuenta; cambiar de tarjeta; aviso cada vez que usás la tarjeta; recomendaciones de seguridad [V ficha Play · R prensa].
- **Gente:** 1M+ descargas, 4,2 con 14,6K reseñas [V].
- **¿Le sirve?** Confirma lo que Homecoming ya hace en Hoy («Hasta que te paguen», «Ya pagué») [I]. Lo nuevo: avisos para no gastar de más [V].
- **Dura** [I].

### 4.5 Avantaj (Rumania, Nexent Bank) · UX Design Awards primavera 2026, ganadora y premio del público

- **Qué premiaron:** según la agencia que la hizo (Zitec), fue una de 19 ganadoras entre 431 inscritas de 46 países, y también ganó el voto del público [R]. La agencia reporta 99,91 % sin cierres y 8 % más de uso [R, dato de la agencia]. La ficha de la App Store (notas de la 3.3.0, 11 may) dice «Winner of the Public Choice Award, UX Design Awards 2026» [V]. El del público está confirmado; el del jurado, solo por la agencia [R].
- **Interfaz:** tarjeta de crédito con «Avantaj Coins» (hasta 3 % de vuelto), **niveles de «Starter» a «Ambassador»**, «fun challenges», logros, **cuotas hasta 24 meses**, tarjeta virtual al instante [V ficha Play].
- **Gente:** 100K+ descargas, 4,9 con 9,8K reseñas en Play; **4,9 con 6,6K en la App Store de Rumania, puesto 23 en Finanzas** [V]. Accesibilidad: no declarada [V].
- **¿Le sirve?** Los logros sí (Homecoming ya los tiene). **Lo demás va en contra:** premia gastar con tarjeta y en cuotas. Para alguien que quiere salir de deudas, es la trampa [I].
- **Moda que hace daño** [I].

### 4.6 Liv X (Emiratos Árabes, Emirates NBD) · Red Dot 2025, «Interface & User Experience Design»

- **Qué premiaron:** según la agencia UXDA, el jurado elogió su «exceptional clarity, brand authenticity and visual design» [R, cita cortada y pasada por la agencia]. La app se inspira en «high fashion, modern art and luxury design», con temas a elección [R].
- **Interfaz:** «Goal Account» para metas, ofertas de más de 2000 comercios, cuenta para hijos (Liv Lite), «Millionaire Account» y sorteos [V ficha Play]; rachas de ahorro y dividir cuentas [R, solo la agencia; no salen en las fichas].
- **Gente:** 500K+ descargas, 4,5 con 30,7K reseñas [V].
- **¿Le sirve?** Poco. El lujo y el «lifestyle» son lo contrario de lo que quiere alguien que lleva sus cuentas «en la mente, en un Excel» [I]. La racha de ahorro solo la dice la agencia [R].
- **Moda** [I].

### 4.7 my.t money (Mauricio, Mauritius Telecom) · Red Dot 2023, dos premios

- **Qué premiaron:** una superapp, «all-in-one platform», para pagar y para la vida diaria [R, página de Red Dot vía buscador].
- **Interfaz:** pagar servicios, enviar plata, recargas, QR, dividir cuentas, cuentas para hijos, premios [V ficha Play].
- **Gente:** 100K+ descargas y **3,8** en Play (2,45K reseñas); **3,7 con 498 calificaciones en la App Store de Mauricio, aunque es la número 2 en Finanzas**. Accesibilidad no declarada [V].
- **¿Le sirve?** No. **La lección:** el premio pagado no dice si la gente la quiere [I].
- **Moda** (superapp) [I].

### 4.8 Apple Pay y Apple Cash · Webby 2026 y 2025

- **Qué premiaron:** Apple Pay ganó en «Shopping & Retail, Consumer Apps» y también el voto del público (2026); Apple Cash ganó en «Services & Utilities, General Apps» (2025) [R]. **No leí el texto del jurado** [NV]. AppleInsider dice que es raro ver a Apple ganar por pagos [R].
- **Interfaz:** pagás o mandás plata **sin abrir otra app**, desde Wallet o desde Mensajes [I, conocimiento general, no lo revisé hoy].
- **Gente:** viene en el iPhone. Apple Pay está en Costa Rica desde 2021 [R, ver `A2-iphone.md`]; Apple Cash, que yo sepa, solo en EE. UU. [I/NV].
- **¿Le sirve?** El principio, **estar donde la persona ya está**, sí: Homecoming ya usa el calendario (.ics) y la pantalla de inicio [I]. La tecnología no se puede copiar: Homecoming es PWA [I].
- **Dura** (Apple Pay existe desde 2014) [I]. Sesgo: Webby cobra, y Apple inscribió sus propios productos [I].

### 4.9 Shinhan SOL, hoy SuperSOL (Corea) · iF 2023, UX

- **Qué premiaron:** «My Home Screen», que te deja armar el inicio; la prensa dice que la reconocieron por la «effective visualization of financial data» [R].
- **Interfaz hoy:** los avisos del día arriba; activos y gastos en el inicio; tarjetas a tu medida; y «AI analyzes your usage patterns to rearrange the order of home screen cards» [V ficha Play].
- **Gente:** 10M+ descargas, 4,7 con 133K reseñas [V].
- **¿Le sirve?** El inicio que se arma ya lo vio D3. **La IA que reordena choca con la queja de cambiar las cosas de lugar** (D3: Monzo y YNAB) [I]. No.
- **Inicio que se arma: dura. IA que reordena: moda** [I].

### 4.10 BankMate para Barclays (concepto de estudiantes) · D&AD New Blood 2023, Yellow Pencil

- **Qué premiaron:** una plataforma para que personas neurodivergentes inviten a alguien de confianza a ayudarles con el presupuesto del día [R].
- **Interfaz (concepto, no existe como app):** invitás a tu círculo; ellos dejan comentarios de apoyo; ven tu avance y mandan «friendly reactions»; en el cajero te sugiere aportar a metas compartidas [R].
- **Gente:** ninguna; es de estudiantes [I].
- **¿Le sirve?** Una idea para «pareja (el mismo plan)» del respaldo (6j): reacciones amables, no vigilancia [I]. Choca con la simpleza y con la privacidad; habría que probarla primero.
- **Dura** [I]: compartir con alguien de confianza ya existe en Qapital «Dream Team» (decidís qué se comparte y qué no) y en las cuentas conjuntas de N26 [V fichas].

---

## 5. Otras menciones (corto)

| App | Premio | Qué es | ¿Sirve? | Marca |
|---|---|---|---|---|
| **Cleo** (EE. UU./Reino Unido) | Awwwards «Site of the Day» por **su web**, no por la app [R]. Un resumen sugirió un Webby; no lo pude confirmar [NV] | Chat con personalidad y voz. Tiene **«Debt Reset»**: junta tus deudas en un tablero, «tells you which payments to prioritize» y arma un plan [V ficha]. Solo con suscripción paga [V ficha]. 5M+ descargas, 4,6 en Play; 4,7 con 265K en la App Store de EE. UU. [V] | El tono sí. Pero vende adelantos de efectivo y la ficha declara datos «Used to Track You» (contacto y uso) [V]. Lo contrario de Homecoming | [V]/[R] |
| **KakaoBank** (Corea) | iF 2026 por la campaña «Save Race» y la tarjeta metálica; Red Dot 2023 por una tarjeta y una oficina. **No por la app** [R] | La app tiene un **reto de 26 semanas que empieza con 1.000 wones**, con los personajes Kakao Friends [V ficha]. 10M+ descargas, 3,6 [V] | Idea para «ahorro por escalones»: subir un poquito cada semana [I] | [V]/[R] |
| N26 (Alemania) | UX Design Awards 2024, «IBAN Switch» [R] | Cambiar el IBAN del país desde la app, contra la «discriminación por IBAN» [R]. 10M+, 4,2 [V] | No directo. Muestra que se premia arreglar un dolor puntual [I] | [R] |
| Capital One (EE. UU.) | Fast Company 2023, gana «Finance» [R] | Cajero sin tarjeta: preparás el retiro en la app y escaneás un QR [R]. App: 50M+, 4,5 con 1,71M reseñas [V] | No | [R] |
| Nubank (Brasil) | Fast Company 2026, reconocida sin decir qué proyecto [R] | 100M+ descargas, 4,8 con 5,92M reseñas [V]. Ver D4 | Ya cubierta en D4 | [R] |
| Nordnet (Suecia) | Red Dot 2025, «Mobile Apps», subcategoría «Finance» [R] | Inversiones | No | [R] |
| Qapital (EE. UU.) | Webby 2024, nominada [R] | Metas con reglas; «Dream Team» en pareja [V]. 1M+, 4,2 [V] | Pareja: ver 4.10 | [R] |
| Bilt (EE. UU.) | Fast Company 2023, mención [R] | Puntos por pagar el alquiler [V]. 500K+, 4,5 [V] | No | [R] |
| PiggyPay (Suecia, estudiantes) | Core77 2025, gana «Interaction» estudiantes; UX Design Awards 2026, nominada [R] | Alcancía física con sonido, movimiento y tacto [R] | No (es un objeto) | [R] |
| Pebble (concepto) | UX Design Awards otoño 2025, nominada [R] | Muestra la relación entre gasto y emoción [R] | Idea de tono, nada más | [R] |
| Herconomy «Breastmilk Money» | Lovie 2025, oro [R] | No sé si es app o campaña [NV] | — | [R] |

---

## 6. Vanguardia que dura y moda de este año

**Vanguardia que dura** (patrones de 3 años o más que siguen ganando o siguen en apps con mucha gente) [I, armado con lo de arriba y los barridos 1 y 2]:

1. **Pasos cortos que esperan, sin jerga.** Pocketnest (2023), Guideline (2024), «Debt Reset» de Cleo (no premiado, de pago; año [NV]).
2. **Diseñar para que la usés poco.** Guideline: 10 minutos al mes. Pocketnest: 10 minutos al mes o 3 por semana. Es justo lo que pide quien lleva las cuentas «en la mente».
3. **Cuánto y cuándo pagás, arriba.** MyJCB (2025) y casi todos los bancos.
4. **Un personaje que acompaña y una racha (que no castigue: Gentler Streak lo dice [barrido 1]; MeowJot no lo dice [NV]).** MeowJot (2025), Kakao Friends; en Apple y Google, Gentler Streak y Focus Friend (barridos 1 y 2).
5. **Ahorrar por semanas desde poquito.** El reto de 26 semanas de KakaoBank (desde cuándo existe: [NV]).
6. **Compartir con alguien de confianza, decidiendo qué se ve.** BankMate (2023), Qapital, N26.
7. **Pagar donde ya estás.** Apple Pay (desde 2014, Webby 2026).

**Reciente (2024–2026)** [I]: IA que reordena el inicio (SuperSOL) y chat con voz (Cleo 3.0, 2025); plata con adivinación (MeowDoo, local); concursos con premio en efectivo (Money IQ de Cleo, hasta 4.000 US$ por semana [V ficha]).

**Dura, pero no le sirve a este público (o le hace daño)** [I]: superapps (my.t money, SuperSOL), banca de lujo o «lifestyle» (Liv X), gasto convertido en juego con niveles, monedas y vuelto (Avantaj). Tienen más de 3 años: con la regla de arriba, duran; «moda» no es lo mismo que «no sirve».

Para el público de Homecoming, gente que quiere algo intuitivo como WhatsApp, Instagram o Facebook [I]: lo que dura se parece a esas apps (una cosa a la vez, el mismo lugar siempre, alguien que te acompaña). La moda no: cambia las cosas de lugar, pide aprender un sistema nuevo o te empuja a gastar.

---

## 7. Qué cruza con los barridos 1 y 2

- **Personaje cálido y racha amable:** sale en Apple (Gentler Streak, Focus Friend), en Google (Focus Friend, MacroFactor «no shaming») y aquí (MeowJot). Es la señal más repetida de los cuatro barridos [I].
- **Poco tiempo en la app:** aquí aparece por primera vez como razón de premio (Guideline). En Apple, grug va por el mismo lado: una frase por día (barrido 1) [I].
- **Accesibilidad:** Apple la premia; las apps de finanzas premiadas aquí no la declaran [V fichas]. Si Homecoming la prueba y la dice en palabras simples, se diferencia (D3, oportunidad 6) [I].

---

## 8. Ideas para el spec (no son cambios; regla 1: spec primero y vos decidís)

1. **Decir el tiempo que pide Homecoming** en una frase de bienvenida o de Hoy, por ejemplo «unos minutos cada vez que te pagan». Probarlo con 5 personas antes [I].
2. **Una racha que no castiga, con un personaje que ya existe** (chanchito o tarrito). El arte lo hace ChatGPT/Astra, no el código (regla 8). Ojo: `2026-09-28/3-enganche.md` dice que lo que más sirve es recordar y ver el progreso; la racha va después [I].
3. **En «ahorro por escalones», un reto que sube poquito cada semana**, como las 26 semanas de KakaoBank. Decidís vos si va o no [I].
4. **Una línea visible que diga qué guarda Homecoming y dónde** . Ojo: «todo queda en tu teléfono» no es cierto con el respaldo encendido (6j): el paquete sale cerrado a un servidor. La frase tiene que decir las dos cosas, y el texto lo decidís vos. MeowJot no sirve de ejemplo (rastrea uso [V]). No revisé si ya está dicho así en pantalla [NV].
5. **No hacer:** convertir el gasto en juego, IA que reordena, superapp, concursos con plata [I].
6. **No pagar premios ahora.** Cuestan miles de euros y no cambian lo que la gente siente al usar la app [I].
7. **Decir qué datos lee la app y cuáles no** (antes estaba en «lo que dura»; un solo ejemplo, MeowJot 2025, y ese ejemplo rastrea uso [V]). Es idea, no patrón probado [I].

---

## Fuentes evaluadas

| # | Fuente | Quién la publica | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|---|
| 1 | Wikipedia «Red Dot Design Award» | Comunidad de Wikipedia | Neutral; cita a Die Welt y a críticos | No (secundaria) | Sí [W] |
| 2 | Wikipedia «Webby Awards» | Comunidad de Wikipedia | Neutral; trae cobros y críticas | No | Sí [W] |
| 3 | Wikipedia «IF Product Design Award», «Awwwards», «Dezeen», «Design and Art Direction», «Core77» | Comunidad de Wikipedia | La de iF tiene avisos de Wikipedia «Advert» y «Primary sources» (sept. 2025); la de Core77, «more citations needed». Ni neutral ni al día. | No | Sí [W] |
| 4 | Fichas de Google Play de 15 apps (MeowJot, Liv X, myt money, MyJCB, Guideline, Pocketnest, N26, Avantaj, Cleo, Qapital, Bilt, SuperSOL, Nu, Capital One, KakaoBank) | Cada empresa | Es su publicidad; descargas y estrellas las pone Google | Sí, para lo que la empresa dice y para los números de la tienda | Sí [V] |
| 5 | Fichas de la App Store de myt money (Mauricio), Avantaj (Rumania) y Cleo (EE. UU.) | Cada empresa y Apple | Publicidad; la privacidad «has not been verified by Apple» (lo dice la ficha) | Sí | Sí [V] |
| 6 | El buscador (WebSearch) | Resumen de un modelo sobre páginas que no pude abrir | Mezcla años: puso a Liv X en 2023 cuando es 2025 | No | Solo resumen [R] |
| 7 | Blog y Medium de UXDA | Agencia que diseñó Liv X y my.t money | Fuerte: se promociona con los premios | No (dice el premio de segunda mano) | No, bloqueado [R] |
| 8 | Páginas de Fast Company IBD | La revista que organiza y cobra | Vende inscripciones | Sí para el premio | No, bloqueado [R] |
| 9 | Nota de prensa de Pocketnest | La empresa | Se promociona | No | No [R] |
| 10 | Nota de prensa de JCB | La empresa | Se promociona | Sí para lo que dice JCB | No [R] |
| 11 | Blog de Zitec | Agencia de Avantaj | Se promociona; da métricas propias | No | No [R] |
| 12 | Sala de prensa de Nubank (nu.com) | La empresa | Se promociona | Sí para lo que dice Nubank | No [R] |
| 13 | Blog de Qapital | La empresa | Se promociona | Sí para la nominación | No [R] |
| 14 | Nota de TaxDome (PR Newswire) | La empresa | Se promociona | No | No [R] |
| 15 | AppleInsider y 9to5Mac | Prensa de Apple | Interés en Apple | No | No [R] |
| 16 | Businesskorea (Shinhan) y prensa coreana (KakaoBank) | Prensa | Basada en comunicados | No | No [R] |
| 17 | Páginas de UX Design Awards | El organizador (IDZ) | Cobra inscripción y nominación | Sí para el premio | No, bloqueado [R] |
| 18 | D&AD, Creative Review, LBB, Shots | Organizador y prensa publicitaria | Industria publicitaria | Mixta | No [R] |
| 19 | Core77 | Revista y organizador | Cobra inscripción | Sí para el premio | No [R] |
| 20 | Lovie Awards | Organizador | Cobra inscripción | Sí | No [R] |
| 21 | Money & Banking Magazine (Tailandia) sobre MeowJot | Prensa | Basada en comunicado de KBTG | No | No [R] |
| 22 | Awwwards (Cleo) | Organizador | Cobra por sitio | Sí | No [R] |
| 23 | Informes internos: barridos 1 y 2, D3, `A2-iphone.md`, `D-interfaz.md` | Este proyecto | Los hizo el mismo tipo de agente | — | Sí |

---

## Hosts bloqueados

Probados con curl (403 al conectar por el proxy) y varios también con WebFetch («EGRESS_BLOCKED»):

- **Premios:** `www.red-dot.org`, `ifdesign.com`, `ifworlddesignguide.com`, `www.dandad.org`, `media.dandad.org`, `www.fastcompany.com`, `fastcompany.zendesk.com`, `ux-design-awards.com`, `www.idz.de`, `www.webbyawards.com`, `winners.webbyawards.com`, `www.awwwards.com`, `www.core77.com`, `designawards.core77.com`, `www.dezeen.com`, `www.mobileuxawards.com`, `muxawards.com`, `www.lovieawards.com`, `winners.lovieawards.com`, `www.cssdesignawards.com`, `www.thefwa.com`, `www.oneclub.org`, `www.clios.com`, `www.mynewsdesk.com` (notas de Red Dot).
- **Empresas y agencias:** `theuxda.com`, `theuxda.medium.com`, `medium.com`, `nu.com`, `international.nubank.com.br`, `web.meetcleo.com`, `www.qapital.com`, `www.pocketnest.com`, `www.guideline.com`, `www.biltrewards.com`, `taxdome.com`, `www.global.jcb`, `pr.global.jcb`, `www.4digit.com`, `www.liv.me`, `www.emiratesnbd.com`, `www.kakaocorp.com`, `toss.im`, `nordnetab.com`, `macpaw.com`, `readdle.com`.
- **Prensa y notas:** `www.prnewswire.com`, `www.businesswire.com`, `www.prweb.com`, `news.cision.com`, `finance.yahoo.com`, `lbbonline.com`, `shots.net`, `www.creativereview.co.uk`, `www.designweek.co.uk`, `appleinsider.com`, `variety.com`, `deadline.com`, `www.hollywoodreporter.com`, `www.etoday.co.kr`, `www.newspim.com`, `labsoflatvia.com`, `www.businesskorea.co.kr` (403 por http).
- **Archivos y redes:** `assets.ctfassets.net` (PDF de iF), `d2oto3d7z6t29c.cloudfront.net` (PDF de D&AD), `www.linkedin.com`, `www.instagram.com`, `x.com`, `www.youtube.com`, `www.reddit.com`, `ko.wikipedia.org`.
- **Tiendas (partes):** `itunes.apple.com`, `is1-ssl.mzstatic.com`, `play-lh.googleusercontent.com` (imágenes).

**Responden:** `en.wikipedia.org`, `apps.apple.com`, `play.google.com`, `developer.apple.com`, `www.ynab.com`, `www.nngroup.com`. No intenté rodear ningún bloqueo (nada de archivos web ni copias).

---

## Lo que no sé

1. **Quién ganó el Webby de apps de finanzas** en 2023, 2024, 2025 y 2026. Solo sé nominadas de 2024 y un «Honoree» de 2026 [NV].
2. **Las citas del jurado.** Casi ninguna; la de Liv X viene cortada y por boca de la agencia [R].
3. **Si Cleo ganó un Webby.** Un resumen lo insinuó; ninguna fuente lo confirmó [NV].
4. **La lista completa de finanzas en Red Dot e iF.** Hay cientos de ganadores por año y solo vi lo que el buscador sacó. El buscador favorece lo que está en inglés y en notas de prensa.
5. **El año de my.t money:** la página de Red Dot (vía buscador) dice 2023; otro resumen dijo 2024.
6. **Pocketnest:** 10 minutos al mes (ficha) o 3 minutos por semana (prensa).
7. **Cuánto cobran hoy Fast Company y Dezeen.**
8. **Cómo se ven estas apps.** No vi capturas; todo sale de textos.
9. **Nada probado en iPhone.**

---

## Cómo llegué aquí

- **Supuestos:** que lo que dice el buscador sobre un premio es cierto en lo grueso (quién ganó y en qué año), aunque falle en detalles; que la ficha de la tienda describe bien la interfaz (es publicidad, puede exagerar); que descargas y estrellas indican si la gente la usa y la quiere.
- **Qué pesé más:** lo [V] de las fichas (números que pone la tienda, no la empresa) y los patrones que se repiten en varios premios y en los barridos 1 y 2. Pesé menos lo que viene de agencias que se promocionan (UXDA, Zitec).
- **Dónde dudo:** en todo lo [R]. Vi al buscador equivocarse de año una vez (Liv X), así que puede haber más errores. También dudo de que «premiado» signifique «vanguardia»: en estos premios gana quien paga y quien tiene equipo para inscribir.
- **Sesgos que pudieron influir:** busqué más en inglés y coreano que en español; puede haber apps latinoamericanas premiadas que no vi. Partí con la idea de que Homecoming «gana» en simpleza, y eso pudo hacerme más duro con lo vistoso (Liv X, Avantaj). Y el mismo tipo de agente hizo los barridos 1 y 2; si ahí hay un error de criterio, aquí lo puedo repetir.
