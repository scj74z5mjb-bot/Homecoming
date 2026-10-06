# Escéptico · «Vanguardia 4 · Premios de diseño fuera de Apple y Google»

Fecha: 2026-10-06. Reviso `vanguardia/4-premios-diseno.md`. No lo cambié.
Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado · [W] Wikipedia leída (la marca que inventó el informe; la uso igual para comparar).

**Cómo lo revisé.**
- Probé otra vez las páginas de los premios con curl y con WebFetch: **todas bloqueadas** (lista al final). No pude abrir ni una lista oficial de premiados.
- **Mi buscador estaba agotado** (200 de 200 búsquedas usadas en esta sesión). O sea: tampoco pude repetir los resúmenes [R] del informe. Todo lo [R] queda «no pude verificar».
- Sí abrí: las 15 fichas de Google Play del informe (con y sin país) y unas 20 más para buscar premios, 9 fichas de la App Store (Mauricio, Rumania, Tailandia, Emiratos y EE. UU.), 10 fichas más de apps grandes de finanzas de EE. UU. para comparar, y 8 páginas de Wikipedia en texto crudo.
- El informe no guardó imágenes. Confirmé que los servidores de capturas de las tiendas están bloqueados. **Nada comprobado en iPhone.**

---

## En corto

1. **Los números de las tiendas están bien.** Descargas, estrellas, reseñas, puesto y textos de las fichas calzan casi todos [V]. Falta decir que **la nota de Play cambia por país**: KakaoBank sale 3,6 sin país, 3,2 en EE. UU. y 4,2 en Costa Rica [V]. D3 ya se corrigió por esto.
2. **Ninguna lista de premiados se pudo comprobar contra la página oficial.** Ni el informe ni yo. Lo único primario son dos fichas que se dicen premiadas:
   - **Guideline:** «2024 Fast Company Innovation by Design Award Winner… Mid-Size business category… Fee paid for application» (ficha de Play) [V]. Sube de [R] a [V], y además confirma que pagó por inscribirse.
   - **Avantaj:** «Winner of the Public Choice Award, UX Design Awards 2026» (notas de versión en la App Store de Rumania) [V]. El premio del público queda confirmado. El del jurado sigue [R].
3. **Tres [V] que no salen de la ficha:**
   - Liv X: «rachas de ahorro» y «dividir cuentas» no aparecen ni en Play ni en la App Store. Vienen de la agencia [R].
   - MeowJot: «racha **amable**» o «que no castiga». La ficha solo dice que ganás rachas por anotar seguido y alimentás al gato. Si castiga o no: [NV].
   - my.t money: el punto 5 de «Lo esencial» marca [V] una frase que trae el premio de 2023, y ese año lo duda el mismo informe («Lo que no sé» 5).
4. **Una mala clasificación:** pone la IA que reordena el inicio de SuperSOL como «lo premiado que es moda». iF 2023 premió otra cosa: «My Home Screen», el inicio que arma la persona [R]. La IA es de la app de hoy [V ficha].
5. **«Moda de este año» mete cosas viejas.** Superapps, banca de lujo y gasto con niveles y vuelto tienen más de 3 años. Con la regla del propio informe, eso **dura**, aunque no le sirva a este público. El informe confunde «moda» con «no sirve».
6. **«Vanguardia que dura» mete cosas nuevas o flojas:** un solo ejemplo de 2025 (MeowJot y los datos que lee), un concepto de estudiantes que no existe (BankMate) y Pocketnest (1K+ descargas y solo una mención).
7. **Un ejemplo de privacidad que no sirve:** el informe propone copiar a MeowJot en «decir qué datos lee». Su ficha de la App Store declara **«Data Used to Track You: Usage Data»** [V]. Además, la frase que sugiere («todo queda en tu teléfono») **no es cierta con el respaldo cifrado encendido** (6j, v7.37).
8. **El argumento «un premio no es gente contenta» se apoya en un solo caso.** Otras premiadas tienen 4,9 (Avantaj, MeowJot). Lo que se sostiene es más chico: el premio no dice nada de las estrellas.
9. **Accesibilidad: el dato es cierto y se queda corto.** Encontré 8 de 8 fichas sin declarar (el informe vio 3). Pero entre 10 apps grandes de finanzas de EE. UU. sin premio, solo 3 declaran (YNAB, Revolut, Chase) [V]. El hueco es de todas, no de las premiadas. Y la etiqueta es voluntaria (corrección de D3).
10. **Reglas:** el voseo se respeta, no hay citas largas, no guardó imágenes (bien, porque no había de dónde). Inventó la marca [W]; se entiende, pero no está en las reglas.

---

## Afirmación por afirmación

| # | Afirmación del informe | Veredicto | Evidencia |
|---|---|---|---|
| 1 | «Los sitios de todos los premios están bloqueados» | Confirmada | curl y WebFetch: `red-dot.org`, `ifdesign.com`, `dandad.org`, `fastcompany.com`, `ux-design-awards.com`, `webbyawards.com`, `winners.webbyawards.com`, `awwwards.com`, `core77.com`, `dezeen.com`, `lovieawards.com`, `idz.de` → 403 o «EGRESS_BLOCKED» [V]. |
| 2 | «Las únicas páginas que responden son Wikipedia y las tiendas» (§1) | Refutada a medias | `developer.apple.com` responde (200) [V]. El mismo informe, en «Hosts bloqueados», suma `ynab.com` y `nngroup.com`. Se contradice. |
| 3 | Las capturas de las tiendas están en hosts bloqueados | Confirmada | `play-lh.googleusercontent.com` e `is1-ssl.mzstatic.com` no conectan [V]. |
| 4 | Red Dot cobra al ganar; Wikipedia: 1.950 a 7.500 € | Confirmada | Wikipedia «Red Dot Design Award» [W]. Los 2.100 € y 3.200 € de BCD 2025 quedan [R]. |
| 5 | Posener: «about every fifth product submitted» gana; Die Welt lo llamó «máquina de imprimir plata» | Confirmada, pero mal contada | Es **un solo artículo**: lo escribió Posener en Die Welt (9 ago 2020), con ese título [W]. El informe lo cuenta como dos voces. Es de 2020 y habla de Red Dot en general, no de apps. Faltó lo que la misma página dice a favor: Red Dot rifa 50 inscripciones gratis por año entre diseñadores jóvenes [W]. |
| 6 | Webby: 495 US$ por inscripción (2024); hay que pagar para ir; IADAS elige uno y el público otro | Confirmada | Wikipedia «Webby Awards» (395 US$ en 2017, 495 US$ en 2024; críticas por cobrar para entrar y para ir) [W]. |
| 7 | Lovie: «misma familia que Webby [I]» | Confirmada; sube a [W] | Wikipedia «International Academy of Digital Arts and Sciences»: la academia elige Webby y Lovie; Webby lanzó Lovie en 2010 [W]. |
| 8 | Awwwards premia sitios web, no apps | Confirmada | Wikipedia: «Website promoting innovative web design», «Site of the Day» [W]. |
| 9 | Dezeen Awards: arquitectura, interiores y diseño | Confirmada | Wikipedia «Dezeen» [W]. «No tiene categoría de apps»: no pude verificar. |
| 10 | Wikipedia es «neutral» (Fuentes evaluadas, filas 1–3) | Refutada a medias | La página de iF tiene avisos de Wikipedia «Advert» y «Primary sources» (sept. 2025); la de Core77, «more citations needed»; la de Webby, «Update» [W]. No es neutral ni está al día. Ejemplo: Wikipedia dice que iF recibe «more than 5,500 entries», el informe dice 10.651 [R]. |
| 11 | iF: disciplina «User Experience (UX)»; 10.651 inscripciones de 66 países en 2025 | No pude verificar | Wikipedia (vieja y con avisos) dice «Service Design / UX» [W]. iF bloqueado. |
| 12 | Listas de Red Dot, iF, D&AD, Fast Company, UX Design Awards, Webby, Core77, Lovie (tabla §2) | No pude verificar | Todas [R], páginas oficiales bloqueadas, buscador agotado. |
| 13 | Fast Company «tuvo categoría Finance hasta 2024; en 2025 se ordenó por tamaño de empresa» | Refutada a medias | La ficha de Guideline dice «Mid-Size business category in June 2024» [V]. Las categorías por tamaño **ya existían en 2024**. |
| 14 | Fast Company 2026: «Nubank (sin decir qué proyecto)» | No pude verificar; sospecha de confusión | La ficha de Nu dice «Fast Company's Most Innovative Companies» [V]. Esa es **otra lista**, de empresas y negocios, no de diseño. Sin proyecto nombrado, puede ser esa. |
| 15 | Guideline: Fast Company IBD 2024, ganadora en «midsize business» [R] | Confirmada; sube a [V] | Ficha de Play, nota 1: ganadora 2024 en «Mid-Size business», «Fee paid for application» [V]. La «mención en Finance» sigue [R]. |
| 16 | Guideline: «unos 10 minutos al mes», «designed purposefully not to be overused» [R] | No pude verificar | Ojo: «10 minutes a month» es justo la primera frase de la ficha de **Pocketnest** [V]. Que las dos apps digan lo mismo puede ser real o una mezcla del buscador. La ficha de Guideline no habla de minutos [V]. |
| 17 | Guideline: 10K+, 4,7 con 311 reseñas; parte de Gusto | Confirmada | Ficha de Play («Guideline has joined Gusto», desarrollador Gusto, Inc.) [V]. App Store EE. UU.: 4,9 con 1,9K [V]. |
| 18 | Pocketnest: «10 minutes a month», lista de To-Dos que esperan, sin jerga; 1K+, 30 reseñas, 4,6; llega por bancos | Confirmada | Ficha de Play [V]. App Store EE. UU.: 4,8 con 184 [V]. Detalle: la ficha dice «10 themes of financial **planning**»; la nota de prensa citada dice «wellness». |
| 19 | MeowJot: resume comprobantes, Salmon Streaks con gato, 300 íconos, mes desde el día de pago (pago), dice qué fotos lee; 500K+, 4,9 con 7,33K | Confirmada, con dos detalles | Ficha de Play [V]. Los 300 íconos y los temas también son **del plan pago**; el informe solo lo dice del mes. Desarrollador: «KX Ventures» en Play y «Kasikorn X» en la App Store, no KBTG (KBTG solo aparece en el nombre del paquete) [V]. |
| 20 | MeowJot: «racha amable» / «racha que no castiga» | No pude verificar | La ficha no dice qué pasa si cortás la racha [V]. |
| 21 | MeowJot como modelo de «decir qué datos lee» | Refutada como modelo | App Store de Tailandia: «Data Used to Track You: Usage Data» [V]. Dice que solo lee comprobantes, pero sí rastrea uso entre apps. Tampoco declara accesibilidad [V]. App Store: 4,9 con 11K, puesto 53 en Finanzas [V]. |
| 22 | MeowJot: nominada UX Design Awards otoño 2025; DEmark 2025 | No pude verificar | [R]. |
| 23 | MyJCB: «en la pantalla de arriba, el monto del **próximo** pago, la fecha y los puntos» | Confirmada a medias | La ficha en japonés dice 「直近のお支払い金額とお支払い日、保有ポイントはトップページに表示」 [V]. «トップページ» es la **página de inicio**, no «arriba». «直近» es «el más cercano»; «próximo» es una lectura posible [I]. Faltó lo que más le toca a Homecoming: la ficha trae **avisos para no gastar de más** [V]. 1M+, 4,2 con 14,6K [V]. |
| 24 | MyJCB: iF 2025, «Communication UX» | No pude verificar | [R]. |
| 25 | Avantaj (Nexent Bank): monedas, niveles Starter→Ambassador, retos, logros, 24 cuotas, tarjeta virtual; 100K+, 4,9 con 9,8K en Play; 4,9 con 6,6K y puesto 23 en Rumania; sin accesibilidad | Confirmada | Fichas de Play y App Store [V]. Detalle: en Play, con país EE. UU., sale 4,4 [V]. |
| 26 | Avantaj: UX Design Awards primavera 2026, «ganadora y premio del público» | Confirmada a medias | App Store, notas de la 3.3.0 (11 may): «Winner of the Public Choice Award, UX Design Awards 2026» [V]. Ganadora del jurado: solo Zitec [R]. |
| 27 | Liv X: «rachas de ahorro, dividir cuentas, Goal Account, 2000+ comercios, Liv Lite» [V ficha Play · R agencia] | Refutada en parte | Goal Account, 2000+ comercios y Liv Lite: sí [V]. **Rachas y dividir cuentas no están** en Play ni en la App Store de Emiratos [V]. Son de la agencia [R]. La ficha sí trae «Millionaire Account», oro, IPO y «biggest draws» (sorteos) [V]: eso apoya lo de «lujo». |
| 28 | Liv X: 500K+, 4,5 con 30,7K | Confirmada | Play sin país o Emiratos [V]. Con país EE. UU.: 4,3 [V]. App Store Emiratos: 4,6 con 36K, puesto 39 [V]. |
| 29 | Liv X: Red Dot **2025** (el buscador «puso 2023 cuando es 2025») | No pude verificar | El 2025 también sale de un resumen [R]; el informe lo da por cierto sin fuente primaria. Pista: el número de la app en la App Store (id6473088676) es de fines de 2023 o después [I]. Un premio de 2023 a «Liv X» es poco probable, pero no lo pude confirmar. |
| 30 | my.t money: funciones; 100K+, 3,8 con 2,45K en Play; 3,7 con 498 y n.º 2 en Finanzas en la App Store de Mauricio; sin accesibilidad | Confirmada | Fichas [V]. Play con país EE. UU.: 3,0 [V]. |
| 31 | «Un premio no es gente contenta» (my.t money como prueba) | Refutada como generalización | Un caso solo. Avantaj (premio pagado del público) tiene 4,9; MeowJot, 4,9; Guideline, 4,7–4,9 [V]. Lo que sí se puede decir: el premio no predice las estrellas [I]. |
| 32 | SuperSOL: avisos del día arriba, IA que reordena tarjetas; 10M+, 4,7 con 133K | Confirmada | Ficha de Play; el inglés es la traducción automática de Google del coreano («AI가 이용 패턴을 분석해 홈화면 카드의 순서를 바꾸거나…») [V]. Con país EE. UU.: 4,1 [V]. |
| 33 | «Lo premiado que es moda: la IA que reordena (SuperSOL)» | Refutada | Lo premiado en 2023 fue «My Home Screen» (el inicio que arma la persona) y la visualización [R]. La IA es posterior [V ficha]. No es «lo premiado». |
| 34 | KakaoBank: reto de 26 semanas desde 1.000 wones con Kakao Friends; 10M+, 3,6 | Confirmada | Ficha de Play en coreano («천원부터 시작하는 26주간의 도전») e inglés [V]. Con país Costa Rica, 4,2; EE. UU., 3,2 [V]. |
| 35 | Cleo: Debt Reset junta deudas y dice cuál pagar; voz; Money IQ hasta 4.000 US$ por semana; adelantos; «Used to Track You» (contacto y uso); 5M+, 4,6; App Store 4,7 con 265K | Confirmada, con omisión | Fichas [V]. Faltó: **Debt Reset requiere suscripción paga** (nota 5 de la ficha) [V]. App Store EE. UU.: puesto 33 en Finanzas [V]. «Cleo 3.0, 2025» no sale en la ficha [NV]. |
| 36 | N26 10M+ 4,2; Capital One 50M+ 4,5 con 1,71M; Nu 100M+ 4,8 con 5,92M; Qapital 1M+ 4,2 y Dream Team («You decide what's shared»); Bilt 500K+ 4,5, puntos por alquiler; N26 cuentas conjuntas | Confirmada | Fichas de Play [V]. |
| 37 | Accesibilidad: «las tres fichas premiadas que abrí (my.t money, Avantaj, Cleo)» no declaran | Confirmada, pero mal contada | Cleo no es app premiada (premiaron su web). Yo encontré 8 de 8 sin declarar: además MeowJot, Liv X, Guideline, Pocketnest y Qapital [V]. Comparación: de 10 apps grandes de finanzas de EE. UU. sin premio, 3 declaran (YNAB, Revolut, Chase) y 7 no (Copilot, Monarch, Cash App, Capital One, Nu, Rocket Money, Venmo) [V]. |
| 38 | «Apple Pay está en Costa Rica desde 2021» [R] | Confirmada contra el informe interno | `A2-iphone.md` dice nov 2021, también [R]. Ninguno de los dos es primario. |
| 39 | «Gana quien paga por entrar» | Refutada como frase | Lo cierto es «solo puede ganar quien paga por entrar» [W]. «Gana quien paga» suena a que el que paga gana. Eso solo lo dice Posener de Red Dot (1 de cada 5), no de D&AD, que el mismo informe llama «lo más limpio». |
| 40 | Superapps, banca de lujo y gasto con niveles son «moda de este año» | Refutada con la regla del informe | La regla del pedido es «3 años o más = dura». Superapps (WeChat, Grab, Kakao) y programas de puntos por nivel llevan más de 10 años [I, conocimiento general, NV hoy]. Duran; lo que pasa es que **no le sirven** a este público. |
| 41 | «Vanguardia que dura» n.º 7: «decir qué datos lee la app» (solo MeowJot, 2025) | Refutada como «dura» | Un ejemplo, un año, y ese ejemplo rastrea uso [V]. Si se quiere un patrón viejo, son las etiquetas de privacidad de la App Store (desde fines de 2020 [I, NV hoy]). |
| 42 | «Vanguardia que dura» n.º 6 con BankMate como prueba | Refutada a medias | BankMate es concepto de estudiantes y no existe [R]. Qapital y N26 sí existen [V], pero no los premiaron por eso. |
| 43 | Imágenes: «ninguna» | Confirmada | No hay `van-premios-*.jpg` en `imagenes/`. Correcto: no había de dónde sacarlas. |
| 44 | Voseo, frases cortas, citas cortas | Confirmada | «ganás», «anotás», «pagás», «usés», «decidís vos». Ninguna cita pasa de una línea. |

---

## Lo que faltó

1. **Premios que ni se nombran:** Cannes Lions (Digital Craft), The One Show, Clio (el informe probó sus hosts pero no los puso en la tabla), German Design Award, Good Design Award de Japón (G Mark) y A' Design Award (el más criticado por cobrar) [I, de memoria; no pude abrir ninguno]. G Mark le toca directo a MyJCB y a los bancos asiáticos que el informe sí cita.
2. **Huecos de años, sin decirlo:** el título promete 2023–2026, pero la tabla no tiene iF 2024, Red Dot 2024, UX Design Awards 2023, D&AD 2025 y 2026, ni Core77 2023 y 2026. «No encontré» no es «no hay».
3. **Latinoamérica:** cero premios de la región (por ejemplo Bienal Iberoamericana de Diseño, El Ojo de Iberoamérica) [I, NV]. El informe lo admite como sesgo, pero no lo intentó.
4. **El país de la nota de Play.** Ver «En corto» 1.
5. **Lo pago de lo «premiado que sirve»:** Debt Reset de Cleo es de pago; los íconos y temas de MeowJot, también. Para una app gratis como Homecoming eso importa.
6. **MyJCB avisa para no gastar de más** [V]. Es lo único de esa ficha que no tiene Homecoming, y el informe dice «No trae nada nuevo».
7. **Cómo se ve y qué pasa al tocar.** El pedido lo exige para cada app. El informe no lo tiene para ninguna (no hay capturas). Lo dice al inicio, pero los títulos «Interfaz» prometen más de lo que dan.
8. **Que el respaldo cifrado (6j) choca con la frase «todo queda en tu teléfono»** (idea 4 de §8).

---

## Correcciones concretas (texto exacto a cambiar)

1. «Lo esencial» 1. Cambiar `Gana quien paga por entrar.` por `Solo puede ganar quien paga por entrar.`
2. «Lo esencial» 3, primer punto. Cambiar `(Pocketnest, Fast Company 2023; Guideline, Fast Company 2024) [R premio · V ficha];` por `(Pocketnest, Fast Company 2023 [R]; Guideline, Fast Company 2024, ganadora en empresas medianas: lo dice su ficha de Play, que agrega «Fee paid for application» [V]);`
3. «Lo esencial» 3, segundo punto. Cambiar `**un personaje con racha amable**` por `**un personaje con racha** (si la racha castiga o no, la ficha no lo dice [NV])`.
4. «Lo esencial» 4. Cambiar `la IA que te cambia el inicio de orden (Shinhan SuperSOL)` por `la IA que te cambia el inicio de orden (SuperSOL; ojo: no es lo que premió iF en 2023, que fue el inicio que arma la persona [R])`.
5. «Lo esencial» 5. Cambiar `5. **Un premio no es gente contenta.** my.t money ganó dos Red Dot en 2023 y tiene **3,7 estrellas** en la App Store de Mauricio y 3,8 en Play [V].` por `5. **El premio no dice nada de las estrellas.** my.t money (Red Dot 2023 o 2024 [R]) tiene 3,7 en la App Store de Mauricio [V]; Avantaj y MeowJot, también premiadas, tienen 4,9 [V].`
6. «Lo esencial» 6. Cambiar `las tres fichas premiadas que abrí en la App Store (my.t money, Avantaj, Cleo) dicen` por `las ocho fichas de la App Store revisadas (my.t money, Avantaj, MeowJot, Liv X, Guideline, Pocketnest, Qapital y Cleo, esta última premiada solo por su web) dicen`, y agregar: `Ojo: la etiqueta es voluntaria. De 10 apps grandes de finanzas de EE. UU. sin premio, solo 3 la llenaron (YNAB, Revolut, Chase) [V]. El hueco es de todas.`
7. §1, último punto. Cambiar `Las únicas páginas que responden son Wikipedia y las tiendas;` por `Las páginas que responden son Wikipedia, las tiendas, developer.apple.com, ynab.com y nngroup.com;`. Y agregar al tercer punto: `Las notas de Play son las que salen sin país; cambian por país (KakaoBank: 3,6 sin país, 3,2 en EE. UU., 4,2 en Costa Rica) [V].`
8. Tabla §2, Fast Company. Cambiar `tuvo categoría «Finance» hasta 2024; en 2025 se ordenó por tamaño de empresa` por `tuvo categoría «Finance» hasta 2024 [R]; en 2024 ya había categorías por tamaño de empresa (ficha de Guideline) [V]`. Y cambiar `2026: Nubank (sin decir qué proyecto)` por `2026: Nubank [R, sin proyecto; su ficha solo nombra «Most Innovative Companies», otra lista de Fast Company, de negocios: puede ser una confusión]`.
9. Tabla §2, Lovie. Cambiar `Misma familia que Webby [I]` por `Misma academia que Webby (IADAS); Webby la lanzó en 2010 [W]`.
10. Tabla §3, Fast Company. Cambiar `Sí: 295 US$ por categoría con descuento en 2022; hoy no lo sé` por `Sí: 295 US$ por categoría con descuento en 2022 [R]; en 2024 Guideline dice que pagó por inscribirse [V]; monto de hoy [NV]`.
11. §3, segundo punto. Cambiar `Wikipedia resume así a un crítico (Alan Posener): en Red Dot gana «about every fifth product submitted» [W]. Die Welt lo llamó «una máquina de imprimir plata» (título citado en Wikipedia) [W].` por `Alan Posener, en un artículo de Die Welt de 2020 titulado «Un punto rojo como máquina de imprimir plata», dice que en Red Dot gana «about every fifth product submitted» [W]. Es una sola fuente, de 2020, sobre Red Dot en general. A favor: Red Dot rifa 50 inscripciones gratis al año entre diseñadores jóvenes [W].`
12. §4.2, título. Cambiar `ganadora en «midsize business» y mención en «Finance»` por `ganadora en «Mid-Size business» [V ficha] y mención en «Finance» [R]`. En «Qué premiaron», agregar: `Ojo: «10 minutos al mes» es también la frase de la ficha de Pocketnest; para Guideline no lo pude confirmar.`
13. §4.3, título. Cambiar `(Tailandia, KBTG de Kasikorn)` por `(Tailandia, Kasikorn X, del grupo Kasikorn)`. En la lista: cambiar `más de 300 íconos «cute», temas de temporada;` por `más de 300 íconos «cute» y temas de temporada (plan pago);`. En «¿Le sirve?» 3, agregar: `Ojo: su ficha de la App Store declara «Data Used to Track You: Usage Data» [V]. Dice qué fotos lee, pero rastrea uso.`
14. §4.4, Interfaz. Cambiar `en la pantalla de arriba, **el monto del próximo pago, la fecha de pago y los puntos**` por `en la página de inicio, **el monto del pago más cercano, la fecha de pago y los puntos**; también avisos para no gastar de más`. Cambiar `No trae nada nuevo.` por `Lo nuevo: avisos para no gastar de más [V].`
15. §4.5, «Qué premiaron». Agregar: `La ficha de la App Store (notas de la 3.3.0, 11 may) dice «Winner of the Public Choice Award, UX Design Awards 2026» [V]. El del público está confirmado; el del jurado, solo por la agencia [R].`
16. §4.6, Interfaz. Cambiar `rachas de ahorro, dividir cuentas, «Goal Account» para metas, ofertas de más de 2000 comercios, cuenta para hijos (Liv Lite) que manejás desde Liv X [V ficha Play · R agencia].` por `«Goal Account» para metas, ofertas de más de 2000 comercios, cuenta para hijos (Liv Lite), «Millionaire Account» y sorteos [V ficha Play]; rachas de ahorro y dividir cuentas [R, solo la agencia; no salen en las fichas].` Y cambiar `La racha de ahorro sí se repite (ver MeowJot).` por `La racha de ahorro solo la dice la agencia [R].`
17. §5, Cleo. Después de `y arma un plan [V ficha].` agregar `Solo con suscripción paga [V ficha].`
18. §6, «Vanguardia que dura» 1. Cambiar `«Debt Reset» de Cleo (2025–2026).` por `«Debt Reset» de Cleo (no premiado, de pago; año [NV]).`
19. §6, «Vanguardia que dura» 4. Cambiar `Un personaje que acompaña y una racha que no castiga.` por `Un personaje que acompaña y una racha (que no castigue: Gentler Streak lo dice [barrido 1]; MeowJot no lo dice [NV]).`
20. §6, «Vanguardia que dura» 7. Sacarlo de esta lista y pasarlo a §8 como idea: `Decir qué datos guarda la app. Un solo ejemplo (MeowJot, 2025), y ese ejemplo rastrea uso [V].`
21. §6, «Moda de este año». Cambiar el título y los puntos 2, 3 y 4 por: `**Reciente (2024–2026):** IA que reordena el inicio y chat con voz; plata con adivinación (local); concursos con premio en efectivo. **Dura, pero no le sirve a este público (o le hace daño):** superapps, banca de lujo, gasto convertido en juego con niveles y vuelto.`
22. §8, idea 4. Cambiar `(«todo queda en tu teléfono»), como hace MeowJot.` por `. Ojo: «todo queda en tu teléfono» no es cierto con el respaldo encendido (6j): el paquete sale cerrado a un servidor. La frase tiene que decir las dos cosas, y el texto lo decidís vos. MeowJot no sirve de ejemplo (rastrea uso [V]).`
23. «Fuentes evaluadas», fila 3. Cambiar `Neutral; poco detalle` por `La de iF tiene avisos de Wikipedia «Advert» y «Primary sources» (sept. 2025); la de Core77, «more citations needed». Ni neutral ni al día.`

---

## Fuentes evaluadas (las mías)

| # | Fuente | Quién la publica | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|---|
| 1 | Fichas de Google Play: las 15 del informe (con y sin país) y unas 20 más solo para buscar menciones de premios de diseño (Toss, KakaoPay, Monzo, Revolut, bunq, Mercado Pago, Starling, YNAB, entre otras; ninguna nombra un premio de diseño, solo premios de banca) | Cada empresa; Google pone descargas y estrellas | Publicidad; la nota cambia por país; las descripciones en coreano y japonés salen con traducción automática | Sí, para lo que dice la empresa y los números de la tienda | Sí [V] |
| 2 | Fichas de la App Store: my.t money (MU), Avantaj (RO), MeowJot (TH), Liv X (AE), Cleo, Guideline, Pocketnest, Qapital (EE. UU.) | Cada empresa y Apple | Publicidad; etiquetas de privacidad y accesibilidad las llena el desarrollador («has not been verified by Apple») | Sí | Sí [V] |
| 3 | Fichas de la App Store de 10 apps grandes de finanzas de EE. UU. (Copilot, YNAB, Monarch, Revolut, Cash App, Capital One, Nu, Rocket Money, Chase, Venmo), solo la etiqueta de accesibilidad | Cada empresa y Apple | Autodeclarada | Sí | Sí [V] |
| 4 | Wikipedia en texto crudo: Red Dot Design Award, Webby Awards, IF Product Design Award, Awwwards, Dezeen, Design and Art Direction, Core77, International Academy of Digital Arts and Sciences | Comunidad de Wikipedia | La de iF marcada como publicitaria; varias viejas | No (secundaria) | Sí [W] |
| 5 | Wikipedia cita a Posener (Die Welt, 2020) y a Digital Music News (2017) | Prensa | Crítica; vieja | No | Solo la cita en Wikipedia |
| 6 | `developer.apple.com/design/awards/` 2023–2026 | Apple | Premio propio, sin cobro | Sí | Sí [V], solo para confirmar Gentler Streak (barrido 1) |
| 7 | `A2-iphone.md`, `D3-europa-internacional.md` y su escéptico | Este proyecto | Mismo tipo de agente | — | Sí |
| 8 | Páginas oficiales de los premios | Los organizadores | Cobran | Sí | **No: bloqueadas** |
| 9 | Buscador | — | — | — | **No: agotado** (200 de 200) |

---

## Hosts bloqueados

Probados por mí (curl con «000» o WebFetch con «EGRESS_BLOCKED»): `www.red-dot.org`, `ifdesign.com`, `www.dandad.org`, `www.fastcompany.com`, `ux-design-awards.com`, `www.ux-design-awards.com`, `www.uxdesignawards.com`, `www.webbyawards.com`, `winners.webbyawards.com`, `www.awwwards.com`, `www.core77.com`, `www.dezeen.com`, `www.lovieawards.com`, `www.idz.de`, `web.archive.org`, `play-lh.googleusercontent.com`, `is1-ssl.mzstatic.com`, `itunes.apple.com`, `www.google.com`, `android.clients.google.com`, `www.bing.com`, `html.duckduckgo.com`, `search.brave.com`.
Responden: `play.google.com`, `apps.apple.com`, `developer.apple.com`, `en.wikipedia.org`.
No intenté rodear ningún bloqueo.

---

## Lo que no sé

1. Si alguna lista de premiados del informe está bien o mal. No pude abrir ninguna página oficial ni repetir las búsquedas.
2. Si Liv X es Red Dot 2023 o 2025; si my.t money es 2023 o 2024.
3. Si Nubank está en Innovation by Design 2026 o solo en «Most Innovative Companies».
4. Si Avantaj ganó también con el jurado.
5. Si la racha de MeowJot castiga.
6. Desde cuándo existe el reto de 26 semanas de KakaoBank.
7. Qué premiados de finanzas faltan en los años vacíos (iF 2024, Red Dot 2024, etc.).
8. Cómo se ve cualquiera de estas apps. **Nada comprobado en iPhone.**

---

## Cómo llegué aquí

- **Supuestos:** que la ficha de la tienda es lo más cerca de primario que se puede abrir; que una ficha que dice «ganamos X» es buena prueba de que lo ganó (la empresa se expone si miente); que la nota de Play sin país es la que vio el informe (calza en las 15).
- **Qué pesé más:** lo que pude abrir y comparar palabra por palabra (fichas y Wikipedia), y la coherencia del informe con sus propias reglas (3 años = dura; [V] solo si se leyó).
- **Dónde dudo:** en «lo que faltó» por premios: lo saqué de memoria, sin poder abrir nada [I, NV]. En la traducción de «直近» (más cercano o último). En la pista del número de la App Store de Liv X, que es una inferencia.
- **Sesgos:** mi tarea era refutar, así que busqué fallas; el informe es, en lo grueso, honesto con sus límites y sus números de tienda están bien. Soy el mismo tipo de agente que lo escribió. Y con el buscador agotado, no pude darle a ninguna afirmación [R] la oportunidad de quedar confirmada: eso no la hace falsa.
