# R2 · Cómo lo hacen las apps que lo hacen bien

Investigación del 2026-09-30. Esta ronda solo investiga y compara. No propone cómo reescribir Homecoming.

Todo se compara contra la única observación real: la beta tester de más de 60 años (`docs/investigacion/2026-09-30/simplificar/00-sesion-beta-tester.md`). Los números de Homecoming salen de las mediciones de hoy de M1 y M3 (`../m1-inventario/informe.md`, `../m3-primer-uso/informe.md`), no los volví a medir. Lo único nuevo que revisé en el código es la tabla del historial (abajo, punto 4 de la línea base).

## Aviso antes de leer: qué tan verificado está esto

- **El proxy de salida bloqueó casi todas las fuentes primarias.** No pude abrir GOV.UK, StepChange, PubMed Central, ODPHP (Health Literacy Online), la UCR, el blog de diseño de Nubank, cfpb.github.io, Appllama, Mobbin ni Dribbble. De esas fuentes solo tengo **el resumen que da el buscador**. Lo marco como «**resumen del buscador**»: el dato existe en la página según el buscador, pero no leí la página.
- **Leí completas:** 4 páginas de Nielsen Norman Group (tutoriales, onboarding, lectores con poca lectura, adultos mayores), el artículo de Medhi y otros (2011) en PDF (lo guardé como texto en `medhi.txt`), la línea de tiempo de pruebas del CFPB y dos fichas de la App Store (Debt Payoff Planner y Nequi).
- **No pude contar palabras en las pantallas de otras apps.** No tuve acceso a capturas públicas (Mobbin, Dribbble, Appllama bloqueados). Cada vez que digo qué muestra una app en su primera pantalla, viene de su documentación, de reseñas o del resumen del buscador, **no de una captura que yo haya visto**. No invento números de palabras de otras apps.
- **Casi toda la literatura es anglosajona** (EE. UU. y Reino Unido). Las excepciones: Medhi (India, Kenia, Filipinas, Sudáfrica), CGAP/Jumo (Kenia), el experimento del estado de cuenta en Brasil, García-Retamero (España), el estudio de bancos en Irán y las encuestas de Costa Rica. En cada patrón digo si eso importa.

## Línea base: Homecoming hoy (medido en M1 y M3, v7.50, 320×568 salvo que diga otra cosa)

1. **Primer uso:** 6 pantallas de bienvenida con 276 palabras; al entrar, Hoy con 177 palabras más **100 del recorrido** en 4 tarjetas: 553 palabras antes de hacer nada (M1, 390 px). Los consejos de las otras 3 pestañas suman 143 más.
2. **Hasta el primer pago con «Armá tu plan»:** 21–22 pantallas, 1252–1313 palabras, 19–22 decisiones, 18–19 términos de finanzas. En 10–11 de esas pantallas el botón para seguir no se ve sin desplazar (M3).
3. **Letra:** 399–408 palabras (31–32 %) de ese camino van en letra de menos de 14 px (M3).
4. **Tabla de pagos en Progreso:** «Historial de pagos» lista **todos** los pagos, sin límite ni «ver más» (lo confirmé en el código: `S.payments.slice().sort(...).map(...)`, sin corte). Con los ejemplos de Ajustes, la tabla sola mide 2,2–3,5 pantallas y Progreso entero 5,9–7,1 pantallas (M3).
5. **Elegir camino:** 160–186 palabras, 2 tarjetas de 38–46 palabras cada una. Cuando los dos caminos dan igual, la app dice «Con tus deudas, los dos caminos dan lo mismo: la más pequeña también es la más cara. Elegí cualquiera.» (M1, M3, diccionario).
6. **Idioma:** con el teléfono en inglés, «Español | English» queda al final de la bienvenida, en y = 776 px; no se ve sin desplazar en ningún tamaño medido (M3).
7. **Armá tu plan, paso 1:** 8–9 «cajas» (5–6 campos más selector, casilla y desplegable), 111–154 palabras, el botón para seguir en y = 1062–1269 (M3). La tester dijo «muchas cajas».
8. **Hoy:** a 320 px se ven 31–35 de 172–177 palabras sin desplazar (M1, M3). La tester no sabía que se podía desplazar.

## Las apps y fuentes, una por una

Columnas: qué muestra primero, cómo es el primer uso, cómo explica un concepto, si tiene recorrido, cómo muestra una tabla larga, de dónde lo saqué y qué tan verificable es.

### Finanzas y deuda

**Debt Payoff Planner & Tracker (EE. UU., inglés).** App de deudas más parecida a Homecoming.
- Primer uso: por cada deuda pide 3 datos: saldo, tasa (APR) y pago mínimo. Después, cuánto más podés pagar al mes, y después la estrategia: bola de nieve, avalancha, «snowflake» o un orden propio (4 opciones).
- Qué muestra: la fecha en que quedás libre de deudas y cuántos días faltan; un gráfico con dos escenarios (solo mínimos o con lo de más).
- Tabla: tiene un calendario de pagos mes a mes, detrás de la pantalla principal (según la ficha y reseñas; no vi cómo se abre).
- Críticas reales: una reseña se queja de que «there is not a easy way to add an additional payment» (no hay forma fácil de anotar un pago extra). Otra dice que le motiva ver bajar los meses en el tablero.
- Fuente: ficha de la App Store (leída; 4,7 de 5 con más de 7300 calificaciones) y reseñas de InCharge y Motley Fool (resumen del buscador). **Verificable: media.** No vi capturas.
- Frente a Homecoming: pide 3 datos por deuda; Homecoming pide 5–6 en el paso 1. Pero también obliga a elegir estrategia, con más opciones que Homecoming.

**EveryDollar y los «Baby Steps» de Ramsey (EE. UU., inglés).**
- No te deja elegir camino: el método es **solo bola de nieve**. Ramsey lo justifica así: «personal finance is 80% behavior and only 20% head knowledge» y la bola de nieve da «quick wins».
- En el primer uso pide datos por cada paso («podés estimar y ajustar después») y mete un anuncio de Ramsey+ antes de mostrar el resumen.
- Fuente: artículos de Ramsey Solutions (resumen del buscador; es marketing del propio Ramsey) y reseñas de terceros. **Verificable: media para lo que hacen, baja para si funciona.** La evidencia independiente de que las «victorias pequeñas» ayudan es Gal y McShane (2012, ver fuentes), con 6000 personas en un programa de liquidación de deudas en EE. UU.

**Undebt.it (EE. UU., web).**
- Lo contrario del ejemplo anterior: una tabla mes a mes con dos líneas por deuda (lo programado en negro, lo pagado en azul), vista por semana o por mes, y exportación a Excel. Tiene un «Easy Mode» aparte para quien se abruma.
- Fuente: su propia ayuda y blog (resumen del buscador). **Verificable: media.**
- Sirve como ejemplo de que una app de deudas que muestra la tabla completa **tuvo que crear un modo fácil aparte**. No encontré estudios sobre ese modo.

**YNAB (EE. UU., inglés).**
- Tiene 4 reglas que enseña desde el inicio. Una bienvenida escrita en tono cercano explica los siguientes pasos. Si conectás el banco, lee 90 días de gastos para arrancar.
- Fuente: reseñas y un análisis de UX writing de Appcues (vende herramientas de onboarding). **Verificable: baja.** Es para gente con más educación financiera que la tester; lo incluyo como contraste, no como modelo.

**Nubank (Brasil, México, Colombia; portugués y español).**
- Lo que se dice: pantallas limpias, lenguaje simple, un paso a la vez, frases cortas y pantallas de celebración. El onboarding cambia según lo que la persona busca (crédito o ahorro) y se salta los pasos que no le tocan.
- Críticas de usuarios en su comunidad: se quejaron cuando quitaron el botón de ocultar el saldo y cuando cambiaron el menú de arriba por un engranaje; piden otra pantalla de inicio.
- Fuente: análisis de Craft Innovations (consultora que vende un ebook; marketing), foro NuCommunity (resumen del buscador). El blog de diseño de Nubank estaba bloqueado. **Verificable: baja.** No tengo capturas ni conteo de pantallas.

**Nequi (Colombia, español).**
- 4,8 de 5 con 56 000 calificaciones en la App Store de EE. UU. Las reseñas que leí dicen «fácil», pero las quejas son de caídas y lentitud, no de texto ni de diseño. No encontré ningún estudio de uso con personas de poca escolaridad.
- Fuente: ficha de reseñas de la App Store (leída). **Verificable: alta para las reseñas; nula para el diseño.**

**Cash App (EE. UU.).**
- La pantalla de inicio es un teclado de números: escribís un monto y tocás «Pay» o «Request». Una acción principal.
- Fuente: WalletHub y blogs de diseño (resumen del buscador). **Verificable: media** (es muy conocida, pero no la vi).

**Klarna y Affirm (pagos a plazos).**
- Klarna «Pay in 4» muestra 4 cuotas: la primera hoy y 3 cada dos semanas, con monto y fecha. Affirm muestra el saldo y el calendario detrás de «View installments».
- Fuente: páginas de ayuda de comercios y de Affirm (resumen del buscador). **Verificable: media.** Son plazos cortos (4 cuotas); no dicen nada de una tabla de 20 pagos.

**Serasa Limpa Nome (Brasil, portugués).** App para renegociar deudas atrasadas, dirigida a gente de ingresos bajos.
- Según Serasa, al entrar con el CPF ves la deuda y la propuesta de acuerdo en la pantalla de inicio y cerrás el acuerdo «en 3 minutos».
- Fuente: blog de Serasa (marketing). **Verificable: baja.** No encontré estudios independientes.

**Fintonic (España, español).**
- Las reseñas destacan que es «intuitiva», pero las quejas son por publicidad que no se puede apagar y presión para pedir préstamos.
- Fuente: blogs de opinión y agregadores de reseñas (resumen del buscador). **Verificable: baja.** No encontré nada útil sobre su primer uso.

**StepChange Debt Remedy (Reino Unido, beneficencia de deudas).**
- Herramienta en línea con preguntas sobre el hogar, lo que entra y lo que sale; después recomienda qué hacer. Se puede pausar y seguir otro día. La han usado más de 1,7 millones de personas.
- Reescribieron sus cartas con pruebas con clientes: bajaron el nivel de lectura **de unos 15 años a unos 12**. Y reconocen un problema: su «plan de acción personal» tiene **40 a 50 páginas** y a los grupos focales les resultó útil pero difícil de usar.
- Fuente: informe «Getting the message» de StepChange (resumen del buscador; el PDF estaba bloqueado). **Verificable: media.** Es un informe propio, pero admite fallas, y eso le da más peso.

### Gobierno y reguladores

**GOV.UK (Reino Unido): patrón «una cosa por página».**
- Cada pregunta va en su propia página y la pregunta es el título. Dicen que funciona mejor porque «low-confidence users find them easier to use» y porque se adapta mejor al teléfono. Una «cosa» puede tener varios campos si forman una sola decisión.
- Ejemplo de sus pruebas: separar «crear usuario» y «crear contraseña» en dos páginas parecía exagerado, pero a los usuarios no les molestó.
- Fuente: GOV.UK Design System y blogs de GDS (resumen del buscador; bloqueados). **Verificable: media-alta**, porque es un patrón muy documentado y copiado (Escocia, Parlamento británico, Ministerio de Justicia).

**CFPB (EE. UU.): «Know Before You Owe», formularios de hipoteca.**
- Hicieron 10 rondas de pruebas cualitativas (mayo 2011 a marzo 2012) en 9 ciudades, **pruebas en español** en 3 ciudades (Arlington, Phoenix, Miami; octubre–diciembre 2012) y una validación con 858 personas en 20 lugares. Una de las rondas probó «una tabla que muestra cómo cambian los pagos con el tiempo».
- Resultado de la regla: la tabla «Projected Payments» tiene **como máximo 4 columnas**. Si hay más cambios, la cuarta columna junta todos los demás en un rango de años.
- Fuente: línea de tiempo del CFPB (leída) y el texto de la regla 12 CFR 1026.37(c) (resumen del buscador). **Verificable: alta.**

**CFPB: tarjetas prepago, formulario corto y formulario largo.**
- Arriba, en letra más grande y en negrita, solo los cargos que las personas dijeron que más les importaban. Todos los demás van en un formulario largo aparte. Hubo 3 rondas de pruebas de uso con ICF.
- Fuente: páginas del CFPB (resumen del buscador; el informe completo es un PDF que no abrí). **Verificable: media-alta.**

**Apple, guía de diseño para iOS (HIG), sección Onboarding.**
- Dice que el onboarding sea breve y no pida memorizar: si enseñás demasiado, la gente se abruma y recuerda menos. Que se pueda saltar, que no vuelva a salir y que se pueda encontrar después. Que se aprenda haciendo, en contexto. Que la persona pueda usar la app de inmediato.
- Fuente: developer.apple.com (resumen del buscador). **Verificable: alta** (texto público de Apple). Es una guía, no un estudio.

**Health Literacy Online (ODPHP, gobierno de EE. UU., salud).**
- Guía para sitios y herramientas de salud dirigidos a personas con poca lectura. La primera edición (2010) salió de pruebas con más de 700 usuarios; la segunda (2016), de más de 70 usuarios con poca lectura. Observaron que les costaba menos usar healthfinder.gov en el teléfono que en la computadora.
- Fuente: odphp.health.gov (resumen del buscador; bloqueado). **Verificable: media.** Las reglas concretas (tamaño de letra, etc.) no las pude leer, así que no las cito.

**Aplicaciones del gobierno de Brasil y personas mayores (UFLA).**
- Investigadores de la Universidad Federal de Lavras hicieron recomendaciones de patrones de diseño para apps de gobierno pensando en personas mayores.
- Fuente: nota de prensa de la UFLA (resumen del buscador). **Verificable: baja.** No sé qué recomiendan en concreto.

### Estudios con personas de poca lectura, mayores o sin educación financiera

**Medhi y otros (2011), ACM TOCHI (Microsoft Research India).** Leído en PDF.
- Estudio etnográfico con **90 personas de poca lectura** en India, Kenia, Filipinas y Sudáfrica, más dos estudios con más de 70 personas en India.
- **Desplazarse: 48 de 90 no entendían al principio que había cosas «debajo» de lo que se veía.** Hubo que enseñarles con una demostración.
- Menús en niveles: 56 de 90 no podían navegarlos al principio.
- Palabras de banco («ver último movimiento», «consultar saldo») eran «conceptos ajenos» sin explicación, aun en su idioma. Los manuales, cargados de texto y jerga, casi nadie los leía. **«Human mediation was critical for most successful transactions»**: casi siempre hizo falta una persona que ayudara.
- Banca móvil: con la interfaz de texto **0 de 20** completaron la tarea; con voz, 72 % (13/18); con gráficos, 100 % (20/20), aunque con gráficos tardaron más del doble.
- Sus recomendaciones: pistas gráficas, apoyo de voz, idioma local, menos niveles, no pedir texto (solo números), **evitar menús que obliguen a desplazarse**, e incluir personas que acompañen.
- **Verificable: alta.** Revista revisada por pares. Ojo: la población es de mucha menos lectura que la tester (ella lee) y con teléfonos de botones de 2008–2010. Aplica por dirección, no por magnitud.

**Nielsen Norman Group: escribir para personas con poca lectura (Nielsen, 2005).** Leído.
- 50 usuarios, con y sin buena lectura, en un sitio farmacéutico antes y después de reescribirlo.
- Personas con poca lectura: éxito de **46 % a 82 %**, tiempo de 22,3 a 9,5 minutos. Personas con buena lectura: de 68 % a 93 %, de 14,3 a 5,1 minutos. **Simplificar ayudó a los dos grupos.**
- La gente con poca lectura «plow» el texto (lo lee palabra por palabra, no lo recorre con la vista). Desplazarse le hace perder el lugar donde iba. Guías: lo importante arriba, lo importante sin desplazar, una sola columna, nada de texto que se mueve, nivel de 6.º grado en las páginas de entrada.
- **Verificable: alta** para lo que dice NN/g. Es una consultora (vende cursos) y el estudio es de 2005, en inglés, con 50 personas.

**NN/g: tutoriales en el teléfono (estudio con 70 usuarios de iOS).** Leído.
- 35 vieron el tutorial tipo mazo de tarjetas y 35 lo saltaron, en 4 apps sencillas. Éxito: **91 % con tutorial y 94 % sin tutorial** (sin diferencia). Tiempo: 93 s y 85 s (sin diferencia). **Los que vieron el tutorial sintieron la tarea más difícil** (4,92 contra 5,49 de 7; p = 0,047).
- Conclusión de ellos: ese esfuerzo rinde más si se gasta en hacer la interfaz fácil.
- **Verificable: alta.** Límite: apps sencillas, usuarios de iOS, en inglés, sin personas mayores ni de poca lectura a propósito.

**NN/g: tutorial contra ayuda en contexto y los tres tipos de onboarding.** Leído.
- Los tutoriales interrumpen fuera de contexto, se saltan y se olvidan. La ayuda en contexto sale cuando la persona la necesita, se cierra y se vuelve a abrir fácil, y está al lado del paso.
- «Instructional onboarding should not be used to supplement poor design.» Si hay mazo de tarjetas: «Saltar» muy visible y las menos tarjetas posibles.
- **Verificable: alta** (artículos de guía; la evidencia de fondo es el estudio anterior).

**NN/g: personas de 65 años o más (123 participantes en 18 años, 5 países).** Leído.
- Letra pequeña y botones pequeños fueron la barrera constante en las tres rondas. Tardan 43 % más que las personas de 21 a 55 años. Les frustra que un campo acepte el dato en un solo formato.
- **Verificable: alta** para lo que reporta. No incluye Latinoamérica.

**Revisión sistemática de diseño para mayores (Aging Clinical and Experimental Research, 2025).**
- 132 estudios (2014–2025) de apps para personas de 60 o más. Se repiten: navegación simple, letra y botones más grandes, voz, interfaces que perdonan errores, y diseñar junto con las personas mayores.
- Fuente: resumen del buscador (PMC bloqueado). **Verificable: media.** Solo estudios en inglés.

**Bancos móviles en Irán y personas mayores (Health Promotion Perspectives, 2026).**
- 6 apps de bancos, 5 expertos y 1200 personas de 60 años o más. Encontraron 135 problemas; lo más grave fue prevenir errores y que la app diga en qué estado está. La nota SUS fue de 27,5 a 59 (todas bajas). A los de 72–75 años les fue peor que a los de 60–63. Se repiten la sobrecarga mental y lo que no calza con su cultura.
- Fuente: resumen del buscador. **Verificable: media.** Otro idioma y otra cultura, pero no anglosajón.

**CGAP, Busara y Jumo (Kenia), crédito digital.**
- En un experimento de laboratorio, **mostrar los costos del préstamo por separado bajó la mora de 29,1 % a 20 %**. Hacer que la persona tuviera que decir «no» para saltarse el resumen de condiciones (en vez de un «ver más») subió cuántos lo leían de 9,5 % a 23,8 %, y los que lo leyeron cayeron 7 % menos en mora.
- Fuente: CGAP y CEGA (resumen del buscador). **Verificable: media-alta.** Es en laboratorio, con plata de juego ganada ahí mismo. Población de ingresos bajos, no anglosajona.

**Estado de cuenta de tarjeta simplificado y opción por defecto (Brasil, Journal of Behavioral and Experimental Economics, 2024).**
- Experimento en línea con una **muestra representativa de brasileños**, no estudiantes. Un estado de cuenta simplificado ayudó a encontrar la información, y el monto que viene marcado por defecto cambió cuánto decidían pagar. Brasil es un país con poca educación financiera.
- Fuente: resumen del buscador (ScienceDirect y RePEc). **Verificable: media.** No leí el artículo: no tengo sus porcentajes exactos. Un resumen del buscador da «+14,56 %» de pago con el total por defecto, pero no lo pude confirmar en el artículo, así que **no lo tomen como verificado**.

**Opciones por defecto y poca educación financiera (AFM, Países Bajos, pensiones).**
- En una encuesta experimental, las personas con menos educación financiera se quedaron más con la opción que ya venía marcada.
- Fuente: resumen del buscador. **Verificable: media.**

**Gal y McShane (2012), Journal of Marketing Research.**
- Datos de 6000 personas en un programa de liquidación de deudas en EE. UU. Cerrar cuentas (pagar una deuda completa) predice terminar con todas, sea cual sea el monto de esa deuda. Es la base académica de «ves una deuda en cero antes».
- **Verificable: alta** (revisado por pares). Es observacional: no prueba causa.

**García-Retamero y Galesic (Universidad de Granada y Max Planck).**
- Las ayudas visuales (íconos, barras) ayudan a entender números a quien tiene poca habilidad con números, **pero solo si sabe leer gráficos**. No todos lo saben.
- **Verificable: alta** (Medical Decision Making). Hay muestras de España. Es de riesgos de salud, no de plata.

### Costa Rica

- **Encuesta de Capacidades Financieras 2023 (CAF, SUGEF y OCF):** 1170 personas, en persona, del 7 de junio al 11 de julio de 2023, margen de error de 2,9 %. 55 % no ahorró; 41 % diría que le sería muy difícil conseguir ₡400 000 en una emergencia. La gente se califica bien, pero **falla cuando la pregunta trae tasa de interés o inflación**. Resumen del buscador; PDF bloqueado. **Verificable: media-alta.**
- **Encuesta de SUGEF (2019–2020), según El Financiero:** 2 de cada 10 recibieron algún curso de presupuesto o ahorro; 31 % hace presupuesto (40 % de ellos, de memoria); **muchos se prestan con familiares o prestamistas informales** (como la tester). Resumen del buscador. **Verificable: media.**
- **PROSIC-UCR (2017):** en hogares donde todos tienen más de 65 años, 70,4 % tenía celular y 27,4 % internet. **Verificable: media** (datos viejos).
- **UCR 2026, plataformas digitales:** el uso baja mucho después de los 55 años y sube con más estudio. **Verificable: baja** (solo el resumen de una nota de prensa).

No encontré ningún estudio de uso de una app financiera hecho con personas en Costa Rica.

## Qué hacen las que lo hacen bien, en las 6 preguntas que me pidieron

| Pregunta | Lo que encontré | Solidez |
|---|---|---|
| Primera pantalla | Una acción principal (Cash App: el monto; Serasa: tu deuda y la oferta; Debt Payoff Planner: la fecha en que terminás). Lo importante arriba y sin desplazar (NN/g). | Media (marketing y guías); alta para «arriba y sin desplazar» (NN/g, Medhi) |
| Cuántas palabras | **No pude contar las palabras de ninguna app.** Lo único medido: bajar el nivel de lectura mejora a todos (NN/g: 46→82 %; StepChange: de 15 a 12 años). | Alta para «menos y más simple»; nula para un número de palabras |
| Primer concepto | Aparece donde se usa y no en un recorrido antes (NN/g, Apple). La palabra técnica se explica en contexto; los manuales no los lee nadie (Medhi). Lo que la persona no necesita decidir, no se le pregunta (EveryDollar: solo bola de nieve). | Media-alta |
| Después del concepto | Ayuda que se cierra y se puede volver a abrir (NN/g, Apple). No encontré evidencia de apps que repitan la misma explicación en varias pantallas. | Media |
| Primer uso | 3 datos por deuda (Debt Payoff Planner). Una pregunta o decisión por página (GOV.UK). Dejar usar antes de pedir cosas (Duolingo pide cuenta después de la primera lección; Apple). | Media-alta |
| Recorrido | Evidencia en contra de los mazos de tarjetas (NN/g: no mejora el éxito y la tarea se siente más difícil). Si hay uno: «Saltar» muy visible, pocas tarjetas, que no vuelva a salir y que se pueda encontrar después. | Alta (un estudio, 70 personas) |
| Tabla larga de pagos | Pocas filas y el resto a pedido: máximo 4 columnas con rangos (CFPB), formulario corto arriba y largo aparte (CFPB prepago), 4 cuotas (Klarna), calendario detrás de un toque (Affirm, Debt Payoff Planner). La tabla completa con todo tuvo que crear un «Easy Mode» (Undebt.it). Un plan de 40–50 páginas abruma (StepChange). | Alta para la regla del CFPB; media para las apps |

## 8 patrones que Homecoming no usa hoy

Solo describo el patrón, dónde lo vi, qué tan fuerte es la evidencia, qué hay hoy en Homecoming y si calza con lo que le pasó a la tester. No digo cómo aplicarlo.

### 1. Sin recorrido al entrar; la ayuda pegada a la cosa, cuando se usa por primera vez
- **Dónde:** NN/g (estudio de 70 personas; artículos de onboarding y de ayuda en contexto), Apple HIG, Figma y Photoshop como ejemplos de NN/g.
- **Evidencia:** con tutorial, 91 % de éxito; sin tutorial, 94 %. Y el tutorial hizo sentir la tarea más difícil.
- **Hoy en Homecoming:** 4 tarjetas en Hoy (100 palabras) apenas entrás, más 2 por pestaña (143 palabras) como capa oscura con ventana iluminada. Al tocar «Listo», la página queda desplazada 830 px (M3).
- **Tester:** leyó la primera tarjeta, después leyó lo de abajo, no vio «Saltar» ni «Siguiente», y no entendió los consejos de las pestañas. **Calza con la evidencia.**
- **¿Importa que sea anglosajón?** Poco. El efecto (se saltan y se olvidan) no depende del idioma. Pero el estudio de NN/g no tuvo personas mayores ni de poca lectura: con ellas el costo del recorrido puede ser **más** alto, no menos.

### 2. Una decisión por pantalla al llenar datos
- **Dónde:** GOV.UK («una cosa por página»; Escocia y el Parlamento británico lo copian). Debt Payoff Planner pide 3 datos por deuda.
- **Evidencia:** GOV.UK dice que funciona mejor para personas con poca confianza y en el teléfono. Medhi: los niveles y la pantalla que se desplaza traban a la gente de poca lectura.
- **Hoy en Homecoming:** las 3 preguntas de la bienvenida **ya van una por pantalla**. Pero «Armá tu plan», paso 1, junta 8–9 cajas y 111–154 palabras, con el botón para seguir en y = 1062–1269 a 320×568 (M3).
- **Tester:** «muchas cajas». **Calza.**
- **¿Importa?** Poco. Es un patrón de formularios del gobierno británico, pensado justo para gente con poca confianza digital.

### 3. La app decide el camino por defecto y deja cambiarlo después
- **Dónde:** EveryDollar y los Baby Steps (solo bola de nieve). Estudios de opciones por defecto: Brasil (estado de cuenta, muestra representativa) y AFM (quienes tienen menos educación financiera se quedan más con lo marcado). Gal y McShane apoyan «pagar primero la más pequeña» con datos reales.
- **Evidencia:** media. Lo que hace Ramsey es marketing con una idea de fondo. Lo de las opciones por defecto está bien documentado, pero en pensiones y pagos de tarjeta, no en elegir entre bola de nieve y avalancha.
- **Hoy en Homecoming:** el paso 4 pide elegir entre 2 tarjetas de 38–46 palabras, con la sugerencia marcada («Sugerido», en 11,1 px). Si los dos caminos dan igual, igual pregunta: «Elegí cualquiera.» Una persona con una sola deuda no ve este paso (M1).
- **Tester:** Wilmer marcó «elegir camino» como **lo que más quiere eliminar**. Ojo: con una sola deuda, la tester no pudo haber llegado a ese paso con sus datos; lo vio con los datos de ejemplo.
- **¿Importa?** Algo. Los estudios de opciones por defecto son en su mayoría del norte, pero hay uno de Brasil que apunta igual.

### 4. Lo próximo arriba; la tabla completa a pedido y corta
- **Dónde:** CFPB (tabla de máximo 4 columnas con rangos de años; formulario corto de prepago con lo importante arriba y el largo aparte), Klarna (4 cuotas), Affirm y Debt Payoff Planner (el calendario detrás de un toque). En contra: Undebt.it muestra todo y tuvo que crear un «Easy Mode»; el plan de 40–50 páginas de StepChange abruma a sus clientes.
- **Evidencia:** alta para el CFPB (años de pruebas, 858 personas, pruebas en español). Media para las apps.
- **Hoy en Homecoming:** «Historial de pagos» muestra todos los pagos, sin corte (código). Con los ejemplos de Ajustes, la tabla mide 2,2–3,5 pantallas y Progreso 5,9–7,1 (M3); cada fila trae la fecha en formato `2026-09-15`.
- **Tester:** no le encontró sentido a una tabla tan grande y tuvo que desplazarse «muchísimo». **Calza.**
- **¿Importa?** Poco. El CFPB probó en español con hispanohablantes de EE. UU. (no son costarricenses, pero es lo más cercano que hay).

### 5. Lo importante en la primera vista y una señal de que hay más abajo
- **Dónde:** NN/g con personas de poca lectura (lo importante sin desplazar; desplazarse les hace perder el lugar). Medhi: 48 de 90 no sabían que había algo «debajo».
- **Evidencia:** alta y de dos poblaciones distintas (EE. UU. y cuatro países del sur).
- **Hoy en Homecoming:** en Hoy, a 320×568, se ven 31–35 de 172–177 palabras sin desplazar; en 10–11 de 20–21 pantallas del primer uso, el botón para seguir no está en la primera vista (M3). No encontré en el código ninguna señal de «hay más abajo».
- **Tester:** no sabía que se podía desplazar hasta que vio «próximos pasos» cortado. **Calza, casi al pie de la letra con Medhi.**
- **¿Importa?** No. Justo esta evidencia no es anglosajona.

### 6. El idioma a la vista en la primera pantalla
- **Dónde:** guías de proveedores de traducción (Smartling, SimpleLocalize, Localizely): detectar el idioma del teléfono pero dejar cambiarlo a la vista. Medhi: idioma local en texto y voz.
- **Evidencia:** **baja**. Son blogs de empresas que venden traducción; no encontré un estudio sobre dónde poner el cambio de idioma.
- **Hoy en Homecoming:** con el teléfono en inglés, «Español | English» queda en y = 776, en letra gris de 15 px; no se ve sin desplazar en 320, 375 ni 390 px, y «Español» es la única palabra en español de esa pantalla (M3).
- **Tester:** la bienvenida le salió en inglés y no supo dónde cambiarla. **Calza, pero es un caso:** muchas personas mayores en Costa Rica tienen el teléfono en español; ella lo tenía en inglés.
- **¿Importa?** Sí, en otro sentido: en EE. UU. el problema casi no se estudia porque el inglés es el idioma por defecto.

### 7. Letra de cuerpo grande, sin textos chiquitos que compitan
- **Dónde:** NN/g con mayores (la letra y los botones pequeños fueron la barrera constante en 18 años de estudios); revisión de 132 estudios (letra y botones más grandes); estudio de bancos en Irán (sobrecarga).
- **Evidencia:** alta en la dirección. No encontré un número de px que pueda defender con una fuente que haya leído (la guía de ODPHP estaba bloqueada).
- **Hoy en Homecoming:** 31–32 % de las palabras del primer uso van en menos de 14 px (M3); en Progreso de una persona nueva, 324 de 467 palabras (M1). Texto gris (#53596A) para párrafos secundarios.
- **Tester:** con anteojos, textos muy pequeños que «competían unos con otros»; Wilmer, con vista 20/20, también lo vio confuso. **Calza.**
- **¿Importa?** Poco. La vista envejece igual en todas partes.

### 8. Voz o lectura en voz alta
- **Dónde:** Medhi (banca móvil: texto 0 %, voz 72 %, gráficos 100 %); revisión de 132 estudios con mayores (la voz aparece entre lo que más se repite).
- **Evidencia:** alta para gente que casi no lee; **no probada** para alguien como la tester, que sí lee pero con dificultad visual y mucho texto.
- **Hoy en Homecoming:** nada de voz (no hay `speechSynthesis` en el código).
- **Tester:** no pidió voz. Su problema fue la cantidad de texto y la letra. **Calza a medias.**
- **¿Importa?** Sí: la evidencia fuerte de voz viene de personas con mucha menos lectura que el público de Homecoming. No lo pesaría igual que los otros 7.

### Otros que vi y no entraron en los 8
- **Alguien que acompaña** (Medhi: «human mediation was critical»; StepChange: asesores detrás de la herramienta). La sesión con la tester funcionó así: Wilmer al lado. No es un patrón de pantalla, pero la evidencia es fuerte.
- **Separar los costos en piezas** (Jumo: la mora bajó de 29 % a 20 %).
- **Dejar usar antes de preguntar** (Duolingo, Apple). Homecoming ya tiene «Ver con datos de ejemplo», así que no es algo que falte.
- **«¿Qué es?» junto al término.** Homecoming ya lo tiene en elegir camino.

## Fuentes, cada una evaluada

«Leída» = abrí la página. «Buscador» = solo el resumen del buscador (página bloqueada o no abierta).

| # | Fuente | Quién publica y qué gana | Población y método | Sesgo probable | ¿Aplica a CR y al español? | Acceso |
|---|---|---|---|---|---|---|
| 1 | Medhi, Patnaik, Brunskill, Gautama, Thies, Toyama (2011). *Designing mobile interfaces for novice and low-literacy users*. ACM TOCHI 18(1). [PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ToCHI2711_Medhi.pdf) · [ACM](https://dl.acm.org/doi/10.1145/1959022.1959024) | Microsoft Research India; prestigio académico | 90 personas en 4 países (etnografía) + más de 70 en India (comparación de interfaces) | Teléfonos de botones; personas con mucha menos lectura que la tester | Parcial: por dirección sí, por magnitud no | Leída |
| 2 | NN/g, *Mobile Tutorials: Wasted Effort or Efficiency Boost?* [link](https://www.nngroup.com/articles/mobile-tutorials/) | Consultora; vende cursos y le sirve decir «diseñá mejor» | 70 usuarios de iOS, remoto, 4 apps sencillas | Apps sencillas; sin mayores; en inglés | Media | Leída |
| 3 | NN/g, *Onboarding Tutorials vs. Contextual Help* [link](https://www.nngroup.com/articles/onboarding-tutorials/) | Igual | Guía basada en sus estudios | Igual | Media | Leída |
| 4 | NN/g, *Mobile-App Onboarding: An Analysis of Components and Techniques* [link](https://www.nngroup.com/articles/mobile-app-onboarding/) | Igual | Análisis de apps (incluye Chase) | Igual | Media | Leída |
| 5 | NN/g, *Lower-Literacy Users: Writing for a Broad Consumer Audience* [link](https://www.nngroup.com/articles/writing-for-lower-literacy-users/) | Igual | 50 usuarios, antes y después de reescribir un sitio | 2005; web de escritorio; inglés | Media-alta (la idea de simplificar sí aplica) | Leída |
| 6 | NN/g, *Usability for Older Adults* [link](https://www.nngroup.com/articles/usability-for-senior-citizens/) | Igual; vende un informe de 87 guías | 123 personas de 65+ en 5 países, 2001–2019 | Sin Latinoamérica | Media-alta | Leída |
| 7 | NN/g, *Progressive Disclosure* [link](https://www.nngroup.com/articles/progressive-disclosure/) | Igual | Definición y guía (1995–hoy) | Opinión experta | Media | Buscador |
| 8 | CFPB, *Know Before You Owe: timeline* [link](https://www.consumerfinance.gov/know-before-you-owe/timeline/) | Regulador de EE. UU.; tiene que justificar la regla | 10 rondas cualitativas, pruebas en español, 858 personas en 20 lugares | A favor de su propio formulario | Media: hispanohablantes de EE. UU. | Leída |
| 9 | 12 CFR 1026.37(c), tabla «Projected Payments» [eCFR](https://www.ecfr.gov/current/title-12/chapter-X/part-1026/subpart-E/section-1026.37) · [CFPB](https://www.consumerfinance.gov/rules-policy/regulations/1026/interp-37/) | Regla federal | — | — | Como ejemplo de diseño | Buscador |
| 10 | CFPB, pruebas de los cargos de tarjetas prepago [link](https://www.consumerfinance.gov/data-research/research-reports/summary-findings-design-and-testing-prepaid-card-fee-disclosures/) · [cfpb.github.io](https://cfpb.github.io/articles/designing-prepaid-card-disclosures/) | Regulador | 3 rondas con ICF | Igual | Media | Página de entrada leída; detalles del buscador |
| 11 | GOV.UK Design System, *Question pages* [link](https://design-system.service.gov.uk/patterns/question-pages/) y GDS, *One thing per page* [link](https://designnotes.blog.gov.uk/2015/07/03/one-thing-per-page/) · [Smashing](https://www.smashingmagazine.com/2017/05/better-form-design-one-thing-per-page/) | Gobierno británico; promueve su sistema | Pruebas de uso de GDS (no publican números en lo que vi) | Evidencia cualitativa | Media-alta | Buscador |
| 12 | Apple, *Human Interface Guidelines: Onboarding* [link](https://developer.apple.com/design/human-interface-guidelines/onboarding) | Apple; quiere apps que no espanten | Guía, no estudio | Opinión de plataforma | Alta: la tester usa iPhone | Buscador |
| 13 | ODPHP, *Health Literacy Online* [link](https://odphp.health.gov/healthliteracyonline) | Gobierno de EE. UU. (salud) | Más de 700 usuarios (2010) y más de 70 con poca lectura (2016) | Salud; inglés | Media | Buscador |
| 14 | StepChange, *Getting the message* [PDF](https://www.stepchange.org/Portals/0/23/partners/Getting-the-Message-Report_StepChange.pdf) | Beneficencia de deudas; quiere mostrar mejoras e influir en reguladores | Reescritura con pruebas con clientes y asesores; grupos focales | Informe propio (pero admite fallas) | Media | Buscador |
| 15 | StepChange, herramientas y Debt Remedy [link](https://www.stepchange.org/how-we-help/debt-calculator-tools.aspx) | Igual | Cifra de uso (1,7 millones) | Marketing | Baja-media | Buscador |
| 16 | CGAP, *Consumer Protection in Digital Credit* (2017) [link](https://www.cgap.org/research/publication/consumer-protection-in-digital-credit) · CEGA [link](https://cega.berkeley.edu/article/digital-credit-what-do-we-know-about-the-impact-on-clients/) | Red de donantes (Banco Mundial); promueve la inclusión con protección | Experimento de laboratorio con Busara y Jumo en Kenia | Laboratorio; plata de juego | Media: ingresos bajos, crédito informal-digital | Buscador |
| 17 | *Information simplification and default choices improve financial decisions: A credit card statement experiment* (2024), J. of Behavioral and Experimental Economics, doi 10.1016/j.socec.2024.102193 [link](https://www.sciencedirect.com/science/article/abs/pii/S2214804324000338) | Académicos; revisión por pares | Experimento en línea, muestra representativa de Brasil | Decisiones hipotéticas | Media-alta: Latinoamérica | Buscador (el artículo no lo leí) |
| 18 | AFM, *Default as advice?* (2021) [PDF](https://www.afm.nl/~/profmedia/files/rapporten/2021/afm-occasional-paper-default-as-advice-survey-experiment-pension-choices.pdf) | Regulador neerlandés | Encuesta experimental de pensiones | Pensiones, no deudas | Baja-media | Buscador |
| 19 | Gal y McShane (2012), *Can Small Victories Help Win the War?* JMR 49(4) [PDF](https://www.blakemcshane.com/Papers/jmr_debt.pdf) | Académicos | 6000 personas de un programa de liquidación de deudas en EE. UU. (observacional) | No prueba causa | Media | Buscador |
| 20 | Ramsey Solutions, *Debt snowball vs. avalanche* [link](https://www.ramseysolutions.com/debt/debt-snowball-vs-debt-avalanche) y ayuda de EveryDollar [link](https://everydollar.help.ramseysolutions.com/hc/en-us/articles/20255999474701-Baby-Steps-Tracker-Mobile-App) | Empresa que vende el método y la app | Ninguno; afirma «millones» sin datos | Alto (marketing) | Baja | Buscador |
| 21 | Debt Payoff Planner, ficha App Store [link](https://apps.apple.com/us/app/debt-payoff-planner-tracker/id1009323715) · InCharge [link](https://www.incharge.org/tools-resources/best-debt-payoff-apps/) · Motley Fool [link](https://www.fool.com/money/personal-finance/debt-payoff-planner-review) | El desarrollador; InCharge (asesoría de deudas) y Motley Fool (medios con enlaces pagados) | Reseñas escogidas por la tienda | Reseñas no representativas | Baja-media | Ficha leída; reseñas del buscador |
| 22 | Undebt.it, ayuda y blog [link](https://undebt.it/faq.php) · [Easy Mode](https://undebt.it/blog/how-to-use-the-easy-mode-interface/) | El desarrollador | Documentación | Promueve su versión de pago | Baja | Buscador |
| 23 | YNAB: Appcues GoodUX [link](https://goodux.appcues.com/blog/you-need-a-budget-ynab-s-friendly-ux-copywriting) y reseñas | Appcues vende herramientas de onboarding | Análisis de capturas | A favor de hacer onboarding | Baja | Buscador |
| 24 | Nubank: Craft Innovations [link](https://craftinnovations.global/nubank-onboarding-process-analysis/) · NuCommunity [link](https://comunidade.nubank.com.br/roda-de-conversa/post/cade-a-funcao-ocultar-saldo-aJEyTRtfeCOKv4n) · blog Building Nubank [link](https://building.nubank.com/how-we-designed-our-bank-account-nubanks-account-part-ii/) | Consultora que vende un ebook; foro de clientes; el propio banco | Análisis de pantallas; quejas sueltas | Marketing / quejas escogidas | Media en idioma y región | Buscador (el blog estaba bloqueado) |
| 25 | Nequi, reseñas de la App Store [link](https://apps.apple.com/us/app/nequi-colombia/id1075378688?see-all=reviews&platform=iphone) | Apple / usuarios | Reseñas | La tienda de EE. UU., pocas | Español sí; diseño nada | Leída |
| 26 | Cash App: WalletHub [link](https://wallethub.com/answers/ca/cash-app-home-screen-2140763239/) | Sitio de comparación con afiliados | Descripción | Bajo interés en el diseño | Baja | Buscador |
| 27 | Klarna Pay in 4 [link](https://www.klarna.com/us/pay-in-4/) · Affirm, ayuda [link](https://helpcenter.affirm.ca/ca/s/article/see-my-balance-ca?language=en_US) | Las empresas | Documentación | Marketing | Baja | Buscador |
| 28 | Serasa Limpa Nome, blog [link](https://www.serasa.com.br/limpa-nome-online/blog/aplicativo-feirao-limpa-nome/) | La empresa (buró de crédito) | Ninguno | Marketing | Media en región; baja en evidencia | Buscador |
| 29 | Fintonic: App Store España [link](https://apps.apple.com/es/app/fintonic-ahorra-y-fin%C3%A1nciate/id672220319?see-all=reviews) · blogs de opinión | Usuarios; blogs con afiliados | Reseñas | Alto | Español de España | Buscador |
| 30 | Duolingo, gradual engagement: Appcues GoodUX [link](https://goodux.appcues.com/blog/duolingo-user-onboarding) | Appcues | Análisis; el «30 %» que citan no viene de una fuente primaria que haya visto | Alto | Baja | Buscador |
| 31 | *What Makes Mobile Banking Difficult for Older Adults?* Health Promotion Perspectives 16(1), 2026 [PubMed](https://pubmed.ncbi.nlm.nih.gov/42516830/) | Académicos de Irán; revisión por pares | 6 apps, 5 expertos, 1200 personas de 60+ | Cultura y bancos muy distintos | Baja-media | Buscador |
| 32 | *Optimizing mobile app design for older adults: systematic review* (2025), Aging Clin Exp Res [link](https://link.springer.com/article/10.1007/s40520-025-03157-7) | Académicos; revisión por pares | 132 estudios, 2014–2025 | Solo en inglés | Media | Buscador |
| 33 | García-Retamero y Galesic, *Graph Literacy* (2011) [link](https://journals.sagepub.com/doi/abs/10.1177/0272989x10373805) y trabajos afines | Académicos (Granada, Max Planck) | Encuestas con muestras de EE. UU., Alemania y España | Riesgos de salud | Media-alta: incluye España | Buscador |
| 34 | CAF, SUGEF y OCF, *Encuesta de Capacidades Financieras 2023* [OCF](https://www.ocf.fi.cr/investigacion/encuesta-de-capacidades-financieras-de-costa-rica---2023) · [presentación](https://d1qqtien6gys07.cloudfront.net/wp-content/uploads/2024/05/Presentacion-del-estudio-21-mayo-%C2%B424.pdf) | Banco de desarrollo y reguladores de Costa Rica | 1170 personas en persona, 2023, método OCDE/INFE | Poco; es oficial | **Alta: Costa Rica** | Buscador |
| 35 | El Financiero CR sobre la encuesta de SUGEF [link](https://www.elfinancierocr.com/finanzas/poblacion-tiene-una-pobre-educacion-financiera-y/5B6NA54ZWJHXTLI5MJPKEEL2FE/story/) | Periódico | Resumen de la encuesta | De periódico | Alta: Costa Rica | Buscador |
| 36 | PROSIC-UCR, informe 2017 [PDF](https://prosic.ucr.ac.cr/sites/default/files/2025-02/Informe%20Prosic%202017.pdf) · revisión UNA [link](https://www.revistas.una.ac.cr/index.php/derechoshumanos/article/view/16400) | Universidad pública | Datos de hogares | Datos viejos | Alta: Costa Rica | Buscador |
| 37 | UCR, nota «Un estudio desmonta mitos…» (2026) [link](https://www.ucr.ac.cr/noticias/2026/5/27/un-estudio-desmonta-mitos-sobre-el-uso-de-las-plataformas-digitales-en-costa-rica.html) | Universidad pública | Encuesta (no vi detalles) | Nota de prensa | Alta: Costa Rica | Buscador |
| 38 | UFLA, apps de gobierno y personas mayores [link](https://ciencia.ufla.br/todas-reportagens/815-pesquisa-sugere-mudancas-em-aplicativos-moveis-do-governo-para-diminuir-obstaculos-encontrados-pelos-idosos) | Universidad pública de Brasil | No lo sé | Nota de prensa | Media en región | Buscador |
| 39 | Guías de selector de idioma: Smartling [link](https://www.smartling.com/blog/language-selector-best-practices), SimpleLocalize [link](https://simplelocalize.io/blog/posts/language-selector-best-practices/), Localizely [link](https://localizely.com/blog/designing-an-effective-language-selector/) | Empresas que venden traducción | Ninguno | Alto | Baja | Buscador |

## Cómo llegué aquí

- **Qué supuse.** Que «las apps que lo hacen bien» se reconocen por dos cosas: estudios independientes con personas reales, o reglas de reguladores que salieron de pruebas. No usé las calificaciones de la tienda como prueba de que una app sea simple: Nequi tiene 4,8 y las quejas son de caídas, no de texto.
- **Qué pesé más.** Los estudios que leí completos y que tienen personas parecidas a la tester: Medhi (desplazarse y jerga), NN/g con poca lectura y con mayores, NN/g sobre tutoriales, y el CFPB (tablas, con pruebas en español). Los blogs de consultoras y de las propias apps (Nubank, Ramsey, Serasa, Appcues) los usé solo para describir qué hace cada app, no para decir que funciona.
- **Dónde tengo dudas.**
  - Casi todo lo de apps concretas está sin ver: no conté palabras ni pantallas de ninguna, porque las capturas públicas estaban bloqueadas. La pregunta «cuántas palabras tienen en la primera pantalla» **queda sin responder**.
  - Varias de las fuentes más fuertes (GOV.UK, StepChange, ODPHP, las revisiones en PMC, CFPB prepago, la encuesta CAF-SUGEF, UCR) solo las tengo por el resumen del buscador. Los datos pueden estar bien, pero no los leí en la página.
  - El «+14,56 %» del estudio de Brasil y el «30 %» de Duolingo no los pude confirmar; no los usé para ningún patrón.
  - El patrón 6 (idioma) tiene evidencia débil: lo sostiene el caso de la tester más que la literatura.
  - El patrón 8 (voz) viene de gente que casi no lee; puede no aplicar al público de Homecoming.
- **Sesgos que pudieron influir.**
  - La literatura es casi toda anglosajona y de otros tiempos (NN/g 2005, Medhi con teléfonos de botones). Busqué a propósito Latinoamérica, España y Costa Rica, y encontré poco: ningún estudio de uso de una app financiera hecho en Costa Rica.
  - Leí todo sabiendo lo que le pasó a la tester. Puede que haya visto más «calza» de lo que hay. Por eso en cada patrón dejé separado qué dice la fuente, qué mide Homecoming y qué le pasó a ella.
  - NN/g gana si la gente «diseña mejor en vez de agregar tutoriales»; Ramsey gana si nadie elige avalancha. Los dos empujan hacia conclusiones que parecen simples. Lo tuve en cuenta y los contrasté con estudios revisados por pares cuando los hubo.
  - La tester es una sola persona con un caso distinto (sin salario, deuda informal, más de 60 años, teléfono en inglés). Lo del idioma y lo de elegir camino puede ser más de su caso que del usuario típico; lo del desplazamiento, la letra, la tabla larga y el recorrido coincide con estudios de otras poblaciones.
