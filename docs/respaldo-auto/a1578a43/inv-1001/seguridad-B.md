# Protección de datos al nivel de las grandes fintech · Ángulo B: ley y confianza

Fecha: 2026-09-28 · Para: Wilmer · Complementa `docs/investigacion/2026-09-28/` y `docs/PRO-IDEAS.md` (no repite lo técnico del cifrado: eso es el ángulo A).

**Límite importante.** La red del entorno bloqueó casi todas las fuentes oficiales: el SCIJ (texto de la Ley 8968 y su reglamento), la PRODHAB, el MICITT, eur-lex, el Diario Oficial de México, la SIC de Colombia, la ANPD de Brasil y la ayuda de Google Play. Lo que dice la ley tica lo saqué de **resúmenes de búsqueda que citan el texto**, de varias fuentes que coinciden, y de dos notas de La Nación que citan a la directora y a un exdirector de la PRODHAB. Por eso casi todo lo legal tico está marcado **plausible**, no verificado. Sí abrí: las reglas de Apple (completas), la guía de Android, la ficha del proyecto de ley en Delfino, cinco notas de La Nación y Delfino de 2022 a 2026, la CFPB y páginas de Wikipedia de casos. **Nada de esto es asesoría legal.** Es la lista de lo que hay que llevarle a un abogado.

Marcas: **[V]** verificado (abrí la fuente y lo dice) · **[P]** plausible (resumen de búsqueda o fuente secundaria, sin abrir el original) · **[N]** no encontrado.

---

## Resumen en 10 líneas

1. En Costa Rica manda la Ley 8968 (2011). El proyecto que la reemplaza (exp. 23.097, estilo GDPR) está aprobado en primer debate desde octubre de 2024 y no es ley [V].
2. La ley define como **dato sensible** la «condición socioeconómica» [P]. Deudas y salario podrían caer ahí. Es la pregunta legal número uno para el abogado.
3. Con servidor, Homecoming pasa a tratar datos personales: necesita **consentimiento expreso e informado**, dar acceso, corrección y borrado en **5 días hábiles**, y avisar filtraciones a la persona y a la PRODHAB en **5 días hábiles** [P].
4. Multas: de 5 a 30 salarios base (unos ₡2,3 a ₡13,9 millones) y suspensión de la base de 1 a 6 meses [V en La Nación; P la cifra de 2026].
5. Inscribir la base en la PRODHAB solo es obligatorio si se «distribuye, difunde o comercializa» [P]. Si no se venden datos, probablemente no hay que inscribirla. Confirmarlo con abogado.
6. El contexto tico de hoy es de desconfianza: el 13 de setiembre de 2026 alguien publicó lo que dice ser la base de un buró de crédito (374,6 millones de registros de salarios, direcciones, fotos); el MICITT confirmó que parte de la muestra es real [V].
7. Apple exige política de privacidad, borrar la cuenta desde la app, permiso explícito antes de mandar datos a una IA de terceros, y **pide que las apps de servicios financieros las publique una empresa, no una persona** [V].
8. Si los números van cifrados de punta a punta, Google dice que no hay que declararlos como «recolectados» [P]; Apple define «recolectar» como mandarlos de forma que vos los podás leer [V], así que el cifrado de punta a punta cambia la etiqueta. El correo, la cuenta y los pagos sí se declaran.
9. La frase «no usamos tu información para mercadeo ni ventas» es ambigua («ventas» ¿de datos o de PRO?) y se rompe sola si mandamos un correo ofreciendo PRO o si leemos comprobantes en un servidor. Propongo una versión en tres frases, verificable, más abajo.
10. Los casos que más enseñan no son hackeos de película: promesas de seguridad exageradas (Dwolla), vender datos después de prometer privacidad (Avast), un empleado engañado por teléfono (Robinhood, Coinbase), un parche sin poner (Equifax) y bóvedas cifradas robadas con campos sin cifrar (LastPass).

---

## Hallazgos

### A. Costa Rica: Ley 8968 y su reglamento

**H1. La ley vigente es la 8968; la nueva no ha pasado.** El expediente 23.097 («Ley de Protección de Datos Personales») deroga la 8968 y la reemplaza. Fue presentado el 9 de mayo de 2022, aprobado en primer debate el 14 de octubre de 2024 y retrotraído a primer debate el 17 de octubre de 2024; la ficha dice «Aprobado en primer debate» [V, S6]. La Nación del 23 de setiembre de 2026 sigue hablando de la 8968 como «la ley actual» [V, S8]. Según resúmenes, el proyecto trae interés legítimo como base y aviso obligatorio de filtraciones, al estilo GDPR [P, S14]. **Consecuencia:** diseñar para la 8968 hoy y dejar margen para una ley tipo GDPR mañana.

**H2. Datos financieros: probablemente sensibles.** El art. 3 define datos sensibles como «información relativa al fuero íntimo de la persona, como por ejemplo los que revelen origen racial, opiniones políticas, convicciones religiosas o espirituales, **condición socioeconómica**, información biomédica o genética, vida y orientación sexual, entre otros» [P, S13: varias fuentes citan el texto igual; no abrí el oficial]. El art. 9.1 dice que nadie está obligado a darlos y prohíbe su tratamiento, con excepciones (interés vital, asociaciones con sus miembros, datos que la persona hizo públicos, diagnóstico médico) [P, S13]. **Lo que no pude aclarar:** si el consentimiento expreso basta para tratar datos sensibles. La directora de la PRODHAB en 2022 dijo que tratarlos **sin** consentimiento es falta gravísima [V, S7], lo que sugiere que **con** consentimiento se permite en la práctica. Además, el art. 9.4 manda los datos de «comportamiento crediticio» a las normas del sistema financiero [P, S13]. **Esto es lo primero que hay que preguntarle al abogado.**

**H3. Qué hay que decirle a la persona antes de pedirle datos (art. 5).** De forma «expresa, precisa e inequívoca»: que existe una base de datos, para qué, quién recibe la información y quién puede verla, qué preguntas son obligatorias y cuáles no, qué se hace con los datos, qué pasa si no los da, que puede ejercer sus derechos, y **quién es el responsable y su dirección**. El consentimiento tiene que ser expreso, constar por escrito (físico o electrónico) y se puede revocar igual [P, S13]. **Consecuencia práctica:** una casilla sin marcar al activar PRO, con un texto corto y un enlace a la política completa. Nada de «al usar la app aceptás».

**H4. Derechos de la persona.** Acceso, rectificación y supresión; el responsable responde **gratis y en 5 días hábiles** [P, S13, S14]. **Consecuencia:** «Borrar mi cuenta y mis datos» y «Descargar mis datos» dentro de la app. El respaldo en archivo que ya existe cubre casi todo el acceso.

**H5. Seguridad y aviso de filtraciones.** El reglamento (art. 38) obliga a avisar a la persona y a la PRODHAB en **5 días hábiles** desde que se conoce la vulneración, y a empezar una revisión del alcance [P, S14]. El exdirector de la PRODHAB dice que no hay sanción específica por no avisar; la sanción es por el tratamiento indebido [V, S8]. **Consecuencia:** un plan de incidentes de una página antes de lanzar el servidor, con el texto del aviso ya escrito.

**H6. Faltas y multas.** El art. 30 hace falta grave recolectar, almacenar o transmitir datos sin consentimiento informado y expreso, y gravísima si son sensibles. El art. 28 fija multas de 5 a 30 salarios base del auxiliar judicial I y hasta la suspensión de la base de 1 a 6 meses [V, S7: lo dijo la directora de la PRODHAB en 2022]. El salario base de 2026 sería ₡462.200 [P, S15], así que el rango va de unos ₡2.311.000 a ₡13.866.000 (cálculo mío). Aparte, el Código Penal (art. 196 bis) castiga con 1 a 3 años de cárcel apoderarse de datos o desviarlos de su fin sin autorización [V, S7, citando a un abogado].

**H7. Inscripción en la PRODHAB.** El art. 21 obliga a inscribir las bases «administradas con fines de distribución, difusión o comercialización» [P, S13]. El art. 2 excluye las bases «con fines exclusivamente internos, personales o domésticos, siempre y cuando no sean vendidas o de cualquier otra manera comercializadas» [P, S13]. La reforma del reglamento de 2016 (Decreto 40008-JP) aclaró lo de bases internas, transferencias y proveedores [P, S14]. Un resumen dice que el canon anual de inscripción es de US$300 [P, sin verificar]. **Mi lectura (a confirmar):** si Homecoming no vende ni comparte datos, su base de cuentas probablemente es «interna» y no se inscribe, **pero igual cumple** consentimiento, seguridad y derechos. El exdirector dice que pocas empresas se acercan a la PRODHAB por su cuenta [V, S8].

**H8. Nube y proveedores.** La ley llama «transferencia» a pasar datos a un tercero; **no** lo es pasarlos a un encargado o a un «proveedor de servicios tecnológicos o intermediario», y el reglamento define a este último como quien da infraestructura o software **sin tratar datos personales** [P, S14]. **Por qué importa:** con cifrado de punta a punta, el proveedor de la nube guarda solo paquetes ilegibles, y encaja mejor en esa figura. Con comprobantes leídos en un servidor o por una IA de terceros, no.

**H9. La PRODHAB es chica, pero actúa.** El exdirector dice que la agencia «carece de ciertos músculos esenciales», como una unidad de TI sólida [V, S8]. Aun así, en mayo de 2026 le ordenó al TSE pedir consentimiento informado para vender datos de verificación de identidad (resolución 029-2026) y lo amenazó con cancelar la inscripción de su base [V, S9]. En setiembre de 2026 abrió de oficio el expediente 425-09-2026 por la filtración de la dark web [V, S11].

**H10. El clima de confianza en Costa Rica hoy.**
- Abril a mayo de 2022: Conti entró a Hacienda con credenciales robadas y pidió US$10 millones; Hive apagó los sistemas de la CCSS; se declaró emergencia nacional [V, S16, S7].
- 13 de setiembre de 2026: «jarol1488» publicó que hackeó una agencia de información crediticia: 374,6 millones de registros de salarios, 21,8 millones de direcciones, 3,31 millones de fotos, entre otros. Son registros, no personas. El MICITT confirmó que parte de la muestra es real; el origen no está confirmado; el Banco Central negó que sea suyo [V, S10, S11, S12]. La Nación nombra a la empresa investigada [V, S8].
- **Lectura:** la gente tica tiene motivos concretos para desconfiar de quien guarda su salario y sus deudas. Esto juega a favor de un diseño donde **ni Homecoming puede leer** los números, y en contra de cualquier frase que suene a promesa de banco.

### B. Si la app crece a la región

| | Costa Rica (8968) | UE (GDPR) | México (LFPDPPP 2025) | Colombia (Ley 1581) | Brasil (LGPD) |
|---|---|---|---|---|---|
| ¿Datos financieros sensibles? | Probablemente («condición socioeconómica») [P] | No están en el art. 9 [P] | No son sensibles, pero **exigen consentimiento expreso** [P] | No están en la lista de sensibles [P] | No están en la lista de sensibles [P] |
| Aviso de filtración | 5 días hábiles, persona y PRODHAB [P] | 72 horas a la autoridad; a la persona si hay alto riesgo [V, S17] | Sí [P] | Sí, a la SIC [P] | 3 días hábiles, ANPD y persona (Res. 15/2024) [P, S19] |
| Autoridad | PRODHAB | Autoridad de cada país | Secretaría Anticorrupción y Buen Gobierno (el INAI desapareció en marzo de 2025) [P, S20] | SIC [P] | ANPD [V, S18] |
| Multa máxima | 30 salarios base (~₡13,9 millones) [V/P] | €20 millones o 4 % de la facturación mundial [V, S17] | Hasta 320.000 UMA, el doble con sensibles [P, S20] | [N] | 2 % de la facturación en Brasil, tope R$50 millones por infracción [V, S18] |
| Se aplica a una app tica si… | Siempre | Ofrece el servicio a gente en la UE (art. 3.2) [V, S17] | Trata datos de gente en México [P] | Trata datos en Colombia [P] | Ofrece el servicio a gente en Brasil [V, S18] |

**H11.** Todas piden lo mismo en el fondo: decir qué, para qué y con quién; consentimiento; acceso y borrado; seguridad; aviso de filtraciones. **Si Homecoming cumple bien la 8968 con cifrado de punta a punta y pocos datos, el salto a la región es de papeles, no de rediseño** [inferencia mía]. Lo que sí cambia: México exige consentimiento expreso para datos financieros; Colombia prohíbe transferir datos a países sin protección «adecuada» [P, S21], lo que obliga a revisar dónde está el servidor; la UE pide un representante en la UE si hay tratamiento a gran escala de datos sensibles [V, S17].

**H12. El cifrado cambia la discusión legal, pero no la resuelve.** En setiembre de 2025 el Tribunal de Justicia de la UE (caso C-413/23 P, SRB) dijo que datos seudonimizados pueden no ser personales **para quien no tiene la llave**, aunque sigan siéndolo para quien sí [P, S22]. Es la UE, no Costa Rica. Y a Homecoming no la salva del todo: el paquete cifrado está atado a una cuenta con correo, y eso **sí** es dato personal.

### C. Apple y Google

**H13. Reglas de Apple que tocan a Homecoming (versión del 8 de junio de 2026)** [V, S1]:
- **5.1.1(i)** Política de privacidad enlazada en la ficha y dentro de la app: qué datos, cómo, para qué; que los terceros protegen igual; cuánto se guardan, cómo se borran y cómo se retira el consentimiento.
- **5.1.1(ii)** Consentimiento para recolectar datos, incluso anónimos; lo pagado no puede depender de dar datos; una forma fácil de retirar el consentimiento.
- **5.1.1(v)** Si no hay funciones que de verdad necesiten cuenta, dejar usar la app sin cuenta. Si hay cuenta, **borrarla desde la app**. Homecoming ya cumple: lo gratis va sin cuenta.
- **5.1.1(ix)** Las apps de campos muy regulados, «como banca y servicios financieros», o que piden información sensible, «deberían» publicarlas **una persona jurídica** que dé el servicio, «no un desarrollador individual».
- **3.2.1(viii)** Las apps de «trading, inversión o manejo de dinero» las debe publicar la institución financiera que da el servicio, con licencia. [Lectura mía: «manejo de dinero» apunta a administrar plata ajena; una app de presupuesto no mueve plata. Spent, de una persona, está en la tienda (S37). Igual es un riesgo de revisión.]
- **5.1.2(i)** No usar ni compartir datos sin permiso; decir claramente si se comparten con terceros, **«incluida una IA de terceros»**, y pedir permiso explícito antes. Rastrear exige el permiso de App Tracking Transparency.
- **5.1.2(ii)** Datos recogidos para un fin no se usan para otro sin nuevo consentimiento.
- **3.1.1** Dentro de la app de la App Store, desbloquear funciones con un código propio no está permitido: hay que usar la compra de Apple. (Choca con «un código que desbloquea PRO» de PRO-IDEAS, pero solo si hay app nativa.)
- **4.8** Si se usa «Entrar con Google», hay que ofrecer también una opción que solo pida nombre y correo, permita esconder el correo y no rastree (en la práctica, «Entrar con Apple»).

**H14. Etiquetas de privacidad («nutrition labels»)** [V, S2]:
- «Recolectar» es mandar datos fuera del teléfono de forma que vos o tus socios **puedan leerlos** más tiempo del que toma atender la petición.
- «Other Financial Info» es literalmente «salario, ingresos, bienes, **deudas**».
- «Mercadeo del desarrollador» incluye **mandarles comunicaciones de mercadeo directamente a tus usuarios**. Un correo «Probá PRO» cuenta.
- Hay una excepción para servicios financieros regulados, que Homecoming no es.
- El desarrollador responde de que sean exactas; Apple no las verifica una por una.

**H15. Cifrado de punta a punta y etiquetas.** Google dice que los datos que salen del teléfono pero que ni el desarrollador ni ningún intermediario puede leer, por cifrado de punta a punta, **no hay que declararlos** [P, S5: resumen de la ayuda oficial, que no pude abrir]. Apple no lo dice con esas palabras, pero su definición de «recolectar» apunta a lo mismo [inferencia a partir de S2]. **Consecuencia:** con cifrado real, la etiqueta de Homecoming podría decir: correo (cuenta), compras (PRO), quizá diagnósticos; **no** datos financieros. Si algún día se leen comprobantes en un servidor, la etiqueta cambia.

**H16. App Tracking Transparency.** Rastrear es cruzar datos de tu app con los de otras empresas para publicidad o medición de publicidad, o compartirlos con un corredor de datos [V, S3]. No se puede condicionar nada a aceptar, ni usar correos en hash para rastrear sin permiso, ni sacar huellas del dispositivo [V, S3]. Cuando salió, en mayo de 2021, un analista midió que el 96 % en EE. UU. dijo que no [P, S33: dato temprano de una firma de analítica]. **Para Homecoming:** una PWA en Safari no pasa por ATT (es de apps nativas) [inferencia]. Igual, la regla sana es **no poner ningún SDK de terceros** (analítica, anuncios, «login» social). Hoy la app no carga nada de afuera: solo SVG en línea y un enlace a WhatsApp en la encuesta [V, S36].

**H17. Las etiquetas a menudo mienten, y eso es una oportunidad.** La Washington Post revisó en 2021 apps con «No se recolectan datos» y más de la mitad eran engañosas o falsas; la ficha dice «Apple no verificó esta información» [P, S34]. Un estudio grande encontró que el 97 % de las apps con esa etiqueta tenía una política que decía otra cosa [P, S35]. Android advierte que si la conducta de la app no coincide con lo declarado puede haber sanción [V, S4]. **Lectura:** una promesa que cualquiera pueda comprobar (sin scripts de terceros, lista pública de proveedores) vale más que la etiqueta.

### D. Filtraciones y promesas rotas en fintech: qué falló

| Caso | Qué pasó | Qué falló | Lección para Homecoming | Fuente |
|---|---|---|---|---|
| **Dwolla** (pagos, EE. UU., 2016) | Primera sanción de la CFPB por seguridad: US$100.000 | Decía que su seguridad «superaba» los estándares y que todo iba «cifrado»; no era cierto | **No prometer más de lo que se hace.** Nada de «nivel bancario» ni «seguridad militar» | [V, S23] |
| **Avast** (antivirus, 2020–2024) | La FTC la multó con US$16,5 millones | Prometía bloquear el rastreo y vendía la navegación por una subsidiaria | La promesa se juzga por lo que hace **toda** la empresa, subsidiarias incluidas | [V, S24] |
| **GoodRx** (salud, 2023) | Multa de US$1,5 millones de la FTC | Mandaba datos a Facebook y Google por píxeles de publicidad sin consentimiento | Un script de terceros «para medir» rompe la promesa | [V, S25] |
| **Plaid** (conexión bancaria, 2021) | Acuerdo de US$58 millones | Demandas por usar credenciales para sacar y pasar datos sin consentimiento claro | Explicar en simple qué se hace con lo que la persona entrega | [V, S26] |
| **Equifax** (buró, 2017) | 147,9 millones de personas en EE. UU. | No puso un parche publicado dos meses antes; red sin segmentar | Actualizar dependencias; lo aburrido es lo que protege | [V, S27] |
| **Robinhood** (2021) | 5 millones de correos y 2 millones de nombres | Llamada de engaño a un empleado de soporte | Soporte que no puede ver los números (cifrado) no puede filtrarlos | [V, S28] |
| **Coinbase** (2025) | Costo estimado de hasta US$400 millones | Sobornaron a agentes de soporte en el extranjero para sacar datos | Igual: minimizar lo que ve el soporte | [V, S29] |
| **Cash App / Block** (2021, 2023) | Acuerdo de US$15 millones en 2024 | Accesos indebidos, uno por un exempleado [este detalle es P] | Quitar accesos al salir alguien del equipo | [V, S30] |
| **Evolve Bank** (2024) | LockBit robó datos; salieron afectados clientes de Affirm, Mercury y Wise | Proveedor de un proveedor | Listar y vigilar a cada proveedor; la cadena es tan fuerte como el eslabón más débil | [V, S31] |
| **LastPass** (2022) | Robaron copias de bóvedas cifradas; acuerdo de US$24,5 millones y multa de la ICO en 2025 | Algunos campos (direcciones web) iban **sin cifrar**; las bóvedas se pueden atacar fuera de línea; dijo «no hay evidencia» antes de saber | Cifrar **todo** lo financiero, incluso nombres de deudas; claves fuertes; no decir «no pasó nada» antes de tiempo | [V, S32] |
| **Buró tico** (setiembre 2026) | Salarios, direcciones y fotos en la dark web; investigación abierta | Base enorme de datos que la gente nunca le dio directamente | No juntar lo que no se necesita | [V, S8, S11] |

**H18. Patrón.** En ninguno de estos casos el problema fue la matemática del cifrado. Fueron: **promesas más grandes que la realidad**, **terceros** (scripts, proveedores, subsidiarias), **personas** (soporte, empleados) y **mantenimiento** (parches). Una app de un solo archivo sin scripts externos ya evita la mitad.

### E. La promesa nueva: cómo decirla honesta y comprobable

**H19. Qué falla en «No usamos tu información para mercadeo ni ventas».**
1. **«Ventas» se lee de dos formas:** «no vendemos tus datos» o «no usamos tus datos para vendernos cosas». La segunda se rompe apenas la app te muestra PRO según lo que anotaste.
2. **«Mercadeo»:** para Apple, mandarte un correo de PRO **es** mercadeo [V, S2]. Si algún día se manda ese correo, la frase queda falsa.
3. **Cooperativas y empresas** (PRO-IDEAS): si se les enseñan cifras del tipo «nuestros usuarios bajaron X % su deuda», eso usa información de la gente para vender. Hay que decidirlo antes y decirlo.
4. **No dice nada** de quién puede ver los números, de los proveedores, de la ley, de la venta de la empresa ni de qué pasa si la promesa cambia.
5. **No es comprobable.** Nadie puede verificar «no usamos»; sí puede verificar «la app no carga nada de otras empresas» (se ve en el código).

**H20. Cómo se vuelve verificable.** Reglas que salen de los casos (Dwolla, Avast, LastPass) y de Apple 5.1.1 y 5.1.2:
- Prometer **conductas** que se ven («no hay anuncios ni rastreadores; la app no carga nada de otras empresas»), no adjetivos («segura», «de nivel bancario»).
- Decir **quién puede leer** cada cosa: vos, la persona que invitás, nadie más. Y **qué sí vemos**: correo, fecha de la cuenta, si pagaste PRO.
- **Lista pública de proveedores** (hosting, base de datos, pagos, correo) con el país de cada uno.
- **Registro de cambios** de la política con fecha, y el compromiso de avisar **antes** de cambiar algo importante y dejar salir con los datos.
- Para lo que no se puede cifrar (leer comprobantes), decirlo en la pantalla misma, en el momento.

**H21. Texto propuesto (borrador para Wilmer; faltan su aprobación y la del abogado).**

*Versión corta, para la bienvenida y la pantalla de PRO (tres frases):*
> **Tus números son tuyos.** No vendemos ni alquilamos tus datos, y no hay anuncios ni rastreadores en la app.
> **Sin PRO, todo se queda en este teléfono.** Con PRO, tus números viajan cifrados con una clave que solo tienen tus teléfonos: nosotros no los podemos leer.
> **Lo que sí vemos:** tu correo, cuándo abriste la cuenta y si pagaste PRO. Nada más.

*Si hay plan de pareja:* «Lo que compartís lo ve la persona que invitaste. Cualquiera de los dos puede salirse y llevarse lo suyo.»

*Si hay lectura de comprobantes en un servidor (cambia la promesa):* «Para leer el comprobante, la foto sí sale de tu teléfono. La leemos, te devolvemos el monto y la borramos. [Si la lee otra empresa: nombre y país.] Si preferís, escribí el monto a mano.»

*Correo:* «Te escribimos solo para cosas de tu cuenta: pagos, seguridad y cambios en esta promesa. Nada de ofertas, salvo que vos lo pidás.» (Si Wilmer quiere mandar ofertas de PRO, entonces la frase dice «Te podemos escribir sobre PRO; lo apagás con un toque».)

**H22. Qué NO prometer.**
- «Nunca vamos a tener una filtración», «100 % seguro», «seguridad de nivel bancario o militar» (Dwolla).
- «Nadie más que vos lo puede leer» si hay plan de pareja (lo lee la pareja) o si se leen comprobantes en un servidor.
- «Si olvidás tu clave, te ayudamos a recuperar tus datos» si el cifrado es de punta a punta (no se puede, y esa es la gracia). Hay que decir lo contrario, claro y antes.
- «No le damos nada a nadie», sin la salvedad de una orden judicial: se entregaría lo que hay (correo y un paquete ilegible).
- «Tus datos no salen de Costa Rica» si el servidor está en EE. UU. o Europa.
- Cualquier cosa sobre la empresa futura sin decir qué pasa si se vende: «Si Homecoming cambia de dueño, esta promesa sigue o te avisamos antes para que te llevés o borrés tus datos».

**H23. Qué hay que corregir ya, aunque no haya servidor.** Hoy la bienvenida dice «No necesitás cuenta. Tus datos financieros se quedan con vos» y Ajustes dice «Se guardan solo en este celular» [V, S36]. Es cierto. Dos matices: la encuesta abre WhatsApp (lo que la persona escribe ahí lo maneja Meta) y Netlify guarda registros técnicos de las visitas, como la IP [P: práctica habitual de un hosting; no revisé la política de Netlify]. No hace falta cambiar nada ahora; sí mencionarlo en la política cuando se escriba.

### F. Política de privacidad mínima (lo que la ley tica y Apple piden juntas)

Dos capas: la corta de H21 en la app, y esta completa en una página. Cada punto dice de dónde sale.

1. **Quién es el responsable:** nombre legal, cédula jurídica, dirección y correo (8968 art. 5 [P]; Apple 5.1.1(ix) [V]).
2. **Qué datos y para qué, uno por uno:** sin PRO, ninguno sale del teléfono. Con PRO: correo (cuenta y avisos), paquete cifrado (respaldo y sincronización; no lo podemos leer), registro de pagos (cobrar PRO), registros técnicos (seguridad; cuántos días se guardan).
3. **Qué es obligatorio y qué no, y qué pasa si no lo das:** sin correo no hay PRO; todo lo demás funciona igual (8968 art. 5 [P]).
4. **Quién lo recibe:** lista de proveedores con país y para qué (8968 art. 5 [P]; Apple 5.1.1(i) [V]). Que no vendemos, alquilamos ni compartimos para publicidad.
5. **Cuánto se guarda y cómo se borra:** al borrar la cuenta, en cuántos días desaparece, incluidas las copias (Apple 5.1.1(i) [V]).
6. **Tus derechos y cómo pedirlos:** acceso, corrección, borrado y retirar el consentimiento; respuesta gratis en 5 días hábiles; botón en la app y correo (8968 [P]).
7. **Seguridad, en palabras simples:** qué va cifrado y qué no. Sin adjetivos.
8. **Si hay una filtración:** te avisamos a vos y a la PRODHAB en 5 días hábiles, con qué pasó y qué hacer (reglamento art. 38 [P]).
9. **Cambios:** fecha de la versión, registro de cambios, aviso antes de cambios importantes y nuevo consentimiento si el fin cambia (Apple 5.1.2(ii) [V]).
10. **Dónde quejarse:** la PRODHAB, teléfono 2234-0189 [V, S11].
11. **Menores:** la app no es para menores de edad [a decidir].

---

## Recomendación

1. **No cambiar la promesa en la app hasta que exista el servidor.** La frase actual es cierta.
2. **Antes de escribir código de servidor: una consulta con un abogado de protección de datos** (unas 2 horas) con las preguntas de abajo. Llevar este informe y el diseño del ángulo A.
3. **Constituir una sociedad** antes de cobrar o de publicar en tiendas. Lo piden Apple 5.1.1(ix) y la política (el responsable necesita nombre y dirección), y separa el patrimonio de Wilmer de una posible multa o demanda.
4. **Diseñar para que la promesa sea verdad por construcción:**
   - cifrado de punta a punta de **todo** lo financiero, incluidos los nombres de deudas y gastos (lección de LastPass);
   - en el servidor, solo correo, fechas y estado de pago;
   - ningún SDK ni script de terceros;
   - soporte que no puede ver los números (Robinhood, Coinbase);
   - lista de proveedores con país.
5. **Decidir antes de prometer:** (a) ¿se van a mandar correos de PRO?; (b) ¿se leerán comprobantes en un servidor o con una IA de terceros? Si sí, se dice en la pantalla y se pide permiso cada vez, o se hace en el teléfono; (c) ¿se les darán a cooperativas cifras agregadas?
6. **Documentos para el día del lanzamiento:** política corta y completa, casilla de consentimiento sin marcar, botón «Borrar mi cuenta», botón «Descargar mis datos», plan de incidentes de una página con el aviso ya escrito, registro interno de qué datos hay y dónde.
7. **Región:** antes de abrir en México, pedir consentimiento expreso para datos financieros (ya estaría hecho); antes de Colombia, revisar el país del servidor; con usuarios en la UE, revisar el GDPR con un abogado de allá.
8. **Usar la confianza como ventaja, sin exagerar:** en un país que acaba de ver salarios de un buró en la dark web, «nosotros no podemos leer tus números» es un argumento fuerte **si es cierto y se puede comprobar**.

## Riesgos

- **Clasificación legal:** si deudas y salario son «datos sensibles» y el consentimiento no alcanza, guardarlos en un servidor, aunque sea cifrado, podría ser falta gravísima. Hay que confirmarlo antes de construir. [Probabilidad desconocida; impacto alto.]
- **La promesa se rompe sola con una función nueva:** leer comprobantes, analítica «para mejorar», correo de PRO, cifras para cooperativas. Cada una necesita nueva frase y nuevo consentimiento (Apple 5.1.2(ii)).
- **Publicar como persona física:** posible rechazo de Apple y responsabilidad personal de Wilmer.
- **Clave perdida = datos perdidos:** con cifrado real, quien pierde la clave y el teléfono pierde el plan. Para gente sin educación financiera ni digital, es un riesgo de soporte y de frustración. Se diseña en el ángulo A; aquí importa que la promesa lo diga claro.
- **Pareja y control económico:** compartir deudas y salario en pareja puede servirle a una persona para controlar a la otra. Salirse tiene que ser fácil y no avisarle a la otra parte con detalles de más [preocupación mía, sin fuente abierta en este informe].
- **Proveedores fuera del país:** transferencia internacional, dudas con Colombia y lo que exija la ley nueva si se aprueba.
- **La ley puede cambiar:** si pasa la 23.097, llegan interés legítimo, más derechos y quizá plazos distintos.
- **Reputación:** una filtración chica en el contexto de setiembre de 2026 pega más fuerte. Un aviso honesto y rápido (5 días hábiles) pesa más que una frase bonita.

## Preguntas abiertas

**Para el abogado:**
1. ¿Deudas, salario y gastos son «condición socioeconómica», o sea, datos sensibles del art. 3? ¿Basta el consentimiento expreso para tratarlos?
2. Si el servidor guarda solo un paquete cifrado que Homecoming no puede abrir, ¿eso es «tratamiento» de datos sensibles o solo del correo?
3. ¿La base de cuentas de Homecoming es «interna» (art. 2) y no se inscribe? ¿Cambia algo si se cobra PRO?
4. ¿Un proveedor de nube en EE. UU. es «proveedor de servicios tecnológicos» (sin transferencia) o hay transferencia internacional? ¿Qué contrato hay que firmar?
5. Leer comprobantes con un servicio de IA de terceros, ¿es transferencia? ¿Qué consentimiento pide?
6. Plan de pareja: ¿quién es el titular de una deuda compartida? ¿Hace falta el consentimiento de los dos?
7. ¿Qué pasa con los datos si la sociedad se vende o cierra?
8. ¿La promesa de privacidad cuenta como publicidad para la ley de protección al consumidor (Ley 7472), de modo que incumplirla sea publicidad engañosa? [N: no lo investigué.]
9. ¿Se puede ofrecer PRO a cooperativas y asociaciones solidaristas sin que ellas vean datos de sus afiliados? ¿Qué contrato?

**Para Wilmer:**
10. ¿Vas a mandar correos de ofertas de PRO? (Decide la frase del correo.)
11. ¿Comprobantes en el teléfono (más lento, más privado) o en un servidor (mejor lectura, cambia la promesa)?
12. ¿Querés dar cifras agregadas a cooperativas o empresas?
13. ¿Nombre de la sociedad y quién es el responsable ante la PRODHAB?
14. ¿La app es para mayores de 18?

---

## Fuentes evaluadas, una por una

| # | Fuente | Quién la publica | Qué es | Sesgo | ¿Abierta? |
|---|---|---|---|---|---|
| S1 | App Review Guidelines (developer.apple.com/app-store/review/guidelines), actualizada el 8 de junio de 2026 | Apple | La regla para entrar a la App Store | Apple es juez y parte (protege su comisión y su imagen de privacidad) | **Sí**, completa |
| S2 | App Privacy Details (developer.apple.com/app-store/app-privacy-details) | Apple | Definiciones de las etiquetas | Igual que S1 | **Sí** |
| S3 | User Privacy and Data Use (developer.apple.com/app-store/user-privacy-and-data-use) | Apple | ATT y preguntas frecuentes | Igual que S1 | **Sí** |
| S4 | Declare your app's data use (developer.android.com/privacy-and-security/declare-data-use) | Google | Guía de la sección Data safety | Google es parte | **Sí** |
| S5 | Play Console Help, Data safety (support.google.com/googleplay/android-developer/answer/10787469) | Google | La regla de Google Play | Google es parte | **No** (bloqueada); solo el resumen de búsqueda |
| S6 | Ficha del expediente 23.097 (delfino.cr/asamblea/proyecto/23097) | Delfino.cr, medio tico | Estado y fechas del proyecto de ley | Medio independiente; ficha resumida | **Sí** |
| S7 | «Quienes compartan datos personales publicados por ciberdelincuentes se exponen a sanciones», La Nación, 20 de abril de 2022 | La Nación | Nota con citas de la directora de la PRODHAB | Periodístico; las citas son de la autoridad | **Sí** |
| S8 | «Filtración de datos personales en Costa Rica: ¿qué puede hacer…?», La Nación, 23 de setiembre de 2026 | La Nación | Entrevista a un exdirector de la PRODHAB y a un experto | El exdirector opina sobre su antigua agencia | **Sí** |
| S9 | «TSE se pronuncia tras fallo de la Prodhab…», La Nación, 22 de mayo de 2026 | La Nación | Resolución 029-2026 | Periodístico; cita a las dos partes | **Sí** |
| S10 | «Banco Central descarta ataque…», La Nación, 14 de setiembre de 2026 | La Nación | Filtración de setiembre | Periodístico | **Sí** |
| S11 | «Prodhab abre investigación…», Delfino.cr, setiembre de 2026 | Delfino.cr | Expediente 425-09-2026, recomendaciones, teléfono | Periodístico; cita a la PRODHAB | **Sí** |
| S12 | «Micitt investiga presunta filtración masiva…», Delfino.cr, setiembre de 2026 | Delfino.cr | Cifras que dice tener el atacante | Las cifras son del atacante, no verificadas | **Sí** |
| S13 | Ley 8968, texto oficial (SCIJ, PDF del MICITT, PDF del INAMU) | Asamblea Legislativa | La ley | Primaria | **No** (bloqueados). Uso resúmenes de búsqueda que citan el texto: bufetedecostarica.com, coopeande.fi.cr, tec.ac.cr, golegalcr.com. Coinciden entre sí |
| S14 | Reglamento, Decreto 37554-JP, y reforma 40008-JP | Poder Ejecutivo | Reglamento | Primaria | **No**. Resúmenes: informatica-juridica.com, IAPP, inavirtual.ed.cr, TFTA |
| S15 | Salario base 2026, circular 246-2025 | Poder Judicial | Monto para multas | Primaria | **No**. Resumen de búsqueda (pj.poder-judicial.go.cr, BDO). Raro: el mismo monto que en 2022 (S7); verificarlo |
| S16 | «2022 Costa Rican ransomware attack» | Wikipedia (inglés) | Resumen con referencias | Secundaria; bien referenciada | **Sí** |
| S17 | «General Data Protection Regulation» | Wikipedia (inglés) | Resumen del GDPR | Secundaria | **Sí** |
| S18 | «General Personal Data Protection Law» | Wikipedia (inglés) | Resumen de la LGPD | Secundaria; algo desactualizada | **Sí** |
| S19 | Resolución CD/ANPD 15/2024 | ANPD, Brasil | Plazo de aviso de incidentes | Primaria | **No**. Resumen (Mayer Brown, Machado Meyer) |
| S20 | Nueva LFPDPPP, 20 de marzo de 2025 | Congreso de México | Ley mexicana | Primaria | **No**. Resúmenes (Garrigues, IDC, Lexology, sitios de cumplimiento) |
| S21 | Ley 1581 de 2012 | Congreso de Colombia | Ley colombiana | Primaria | **No**. Resúmenes (Función Pública, Senado) |
| S22 | TJUE, C-413/23 P, EDPS contra SRB, 4 de setiembre de 2025 | Tribunal de Justicia de la UE | Sentencia | Primaria | **No**. Resúmenes de bufetes y del FPF |
| S23 | «CFPB Takes Action Against Dwolla…», 2016 | CFPB (regulador de EE. UU.) | Comunicado de sanción | Regulador; cuenta su caso | **Sí** |
| S24 | «Avast» | Wikipedia | Caso de la FTC de 2024 | Secundaria | **Sí** |
| S25 | «GoodRx» | Wikipedia | Caso de la FTC de 2023 | Secundaria | **Sí** |
| S26 | «Plaid Inc.» | Wikipedia | Acuerdo de 2021 | Secundaria | **Sí** |
| S27 | «2017 Equifax data breach» | Wikipedia | Caso | Secundaria; bien referenciada | **Sí** |
| S28 | «Robinhood Markets» | Wikipedia | Caso de 2021 | Secundaria | **Sí** |
| S29 | «Coinbase» | Wikipedia | Caso de 2025 | Secundaria | **Sí** |
| S30 | «Cash App» | Wikipedia | Acuerdo de 2024 | Secundaria; el detalle del exempleado no aparece en lo que leí | **Sí** |
| S31 | «Evolve Bank & Trust» | Wikipedia | Caso de 2024 | Secundaria | **Sí** |
| S32 | «2022 LastPass data breach» | Wikipedia | Caso; cita el informe de la ICO | Secundaria; buena | **Sí** |
| S33 | «App Tracking Transparency» | Wikipedia | Cifras de 2021 | Secundaria; el 96 % es de una firma de analítica, temprano | **Sí** |
| S34 | Geoffrey Fowler, Washington Post, 29 de enero de 2021 | Washington Post | Revisión de etiquetas | Prueba pequeña; periodística | **No**. Resúmenes (9to5Mac, MacRumors) |
| S35 | Estudios de etiquetas (arXiv 2306.17063; Li y otros, CHI 2022) | Universidades | Análisis a gran escala | Académicos; no vi los métodos | **No**. Resumen de búsqueda |
| S36 | `app/index.html` (textos `ob_privacy`, `data_hint`) y `app/encuesta.html` | Homecoming | Lo que la app dice y carga hoy | Propia | **Sí** (grep) |
| S37 | `docs/PRO-IDEAS.md`, `docs/investigacion/2026-09-28/LEEME.md` | Homecoming | Ideas de PRO y contexto | Propia | **Sí** |

---

## Cómo llegué aquí

- **Qué supuse:** que PRO usará cifrado de punta a punta para los números (lo que propone PRO-IDEAS y el ángulo A), que el servidor guardará correo y estado de pago, y que Homecoming no venderá datos. Si algo de eso cambia, cambian la promesa y la parte legal.
- **Qué pesé más:** lo que dice la autoridad tica en boca propia (la directora y un exdirector de la PRODHAB en La Nación) y el texto de Apple, que sí pude abrir completo. Para la ley pesé la coincidencia entre varias fuentes secundarias que citan el mismo texto literal.
- **Dónde tengo dudas:** (1) si «condición socioeconómica» abarca deudas y salario de una app de presupuesto, y si el consentimiento basta: no abrí el texto oficial y nadie de la PRODHAB lo dice para este caso; (2) el salario base de 2026 igual al de 2022 me parece raro; (3) si Apple rechazaría una app de presupuesto publicada por una persona (3.2.1(viii) y 5.1.1(ix) son ambiguas); (4) la excepción de Google para cifrado de punta a punta la vi solo en el resumen.
- **Sesgos posibles:** me inclino por el cifrado de punta a punta porque simplifica la promesa; puedo estar subestimando cuánto le cuesta a la gente perder su clave. Los casos que elegí son de EE. UU. porque sus reguladores publican más; América Latina tiene menos casos documentados y abiertos, y eso no quiere decir que pasen menos. El contexto de setiembre de 2026 es muy reciente y puede cambiar cuando se sepa el origen de la filtración.
