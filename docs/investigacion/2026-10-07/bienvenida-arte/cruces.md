# Cruces entre frentes (7 oct 2026)

Son hallazgos de un frente o de un escéptico que cambian lo que dice otro frente. Cada informe F1–F8 los aplica donde le tocan. Las marcas son las de siempre: [V] verificado en la fuente, [R] solo resumen del buscador, [I] inferido y [NV] no verificado.

## Decisiones y aclaraciones de Wilmer después de lanzar los frentes
1. **Homecoming va a ser app nativa.** «recuerda que esto se va a volver un app nativo entonces no pensemos solo en web app». Lo que un frente dice de los límites de la PWA (carga del archivo único, push sin servidor, service worker, atajos del manifiesto) se lee como «hoy, en la PWA». Hay que decir qué cambia en nativo, con F7 y F8 como referencia.
2. **El tarrito es personaje de marca, no el centro de la app.** «el tarrito mi idea es poder usarlo en redes sociales en su momento o como una pequeña animación… no que todo gire alrededor de él, pero sí que cuando piensen en el compañero financiero, pueden pensar en él como loguito, o worst case scenario en vez del tarrito podemos también pensar en los chanchitos multicolores ticos».
   - Pierde peso lo de «estados de ánimo dentro de la app».
   - Gana peso lo de marca: redes, animación corta, ícono y distintividad.
   - Wilmer mandó dos fotos de alcancías de barro **amarillas con rojo y verde**. No están en el repo y ningún agente las vio.

## Hechos corregidos que tocan a más de un frente
3. **Puerquito** (app de ahorro con un cerdo):
   - En las metas, el cerdo lleva un **monóculo**: un lente redondo con cordón. No son lentes de sol.
   - El ícono no lleva lentes; tiene cejas gruesas.
   - Tiene 29 calificaciones en Costa Rica (4,9), 2 927 en EE. UU. y 1 339 en México.
   - F5 y F6 tenían cada uno media razón. [V escéptico F6; escéptico F2]
4. **«No hay app de deudas con mascota» es falso.** Charlie (2021) tuvo un pingüino y hacía planes de deuda. Hay dos versiones del final y los resúmenes no las distinguen: «la compró Chime» y «el equipo pasó a Chime». [R: solo resúmenes de buscador de 5 medios bloqueados; escéptico F2] [corregido tras la revisión: la versión anterior traía una sola, en presente] [corregido tras la tercera revisión: TechCrunch (27 ene 2021) confirma que Charlie existe como app para salir de deudas [V], pero esa nota no menciona pingüino, mascota ni Chime; el pingüino y el final siguen en [R]]
   - Dave tiene un oso con anteojos, pero es de adelantos de salario.
5. **Tarro y ahorro en Costa Rica.** La Nación 2023 dice que los ticos guardaban la plata en «frascos» y que las primeras alcancías de banco eran «tarritos». Eso pesa contra «el tarrito no tiene identidad tica». [V escéptico F6]
6. **`herramientas/noche_nueva.py`** proyecta cada píxel entre **dos** colores de la paleta del arte y le suma el residuo. [V escépticos F5 y F6; los dos corrieron la función en una copia]
   - No se rompe con colores ajenos, pero los lava: el verde sale menta pálido, los grises casi papel y el rojo salmón.
   - Un chanchito con sus colores reales, o una tapa tricolor, necesita que Wilmer apruebe una excepción de paleta. La alternativa es una regla por pieza («esta pieza queda como de día»), que el escéptico de F6 simuló.
   - `cortes()` y `tarrito_niveles.py` encuentran la tapa por el color índigo: cambiar ese color rompe el corte.
   - Rojo, amarillo y verde juntos son la bandera de Bolivia, no un código tico.
7. **La casa aprobada mide 1,92:1** (ancho contra alto). [V escépticos F1 y F5]
   - A 390 px de ancho mide unos 203 px de alto, el 24 % de la pantalla, no 335 px.
   - La bienvenida vertical 4:5 (B1 de F5) empuja «Empezar» unos 170 px hacia abajo. Se sale de la primera pantalla en 375 × 667 y en 360 × 740, y la casa queda un 9 % más chica que hoy.
   - **Una casa más grande necesita arte nuevo con otra proporción.**
8. **El arte del camino vive hoy en un hueco de 96 × 72 px [V].** [V escépticos F1 y F5]
   - Un camino con hitos ahí no se lee: la casa mediría 27 px [I] y el marcador 13 × 19 [I]. [corregido tras la revisión: el 27 px sale de un parámetro de prompt que nadie corrió, así que es aritmética, no medida; el 96 × 72 sí es [V] (`.card-art` en `app/index.html`)]
   - Un hueco más grande es cambio de pantalla, y va primero al spec.
9. **Los prompts.** [V escépticos F1 y F5]
   - Los prompts aprobados de `arte/prompts/` están en inglés y piden PNG transparente y naturaleza muerta. Los nuevos están en español; hay un solo precedente en español, sin prueba.
   - Varios piden «versiones idénticas» o «mismo lienzo». El modelo de imagen solo controla proporciones, no tamaños exactos.
   - La prueba de apilar capas y restar sí falla con 1 px de corrimiento, pero no ve lo que queda escondido detrás de otra pieza. Hace falta además una prueba que mueva cada pieza.
10. **«Ya pagué» viene con el pago del plan, no con el mínimo.** En la demo, la tarjeta BAC tiene un mínimo de ₡55 500 y la hoja trae ₡140 000. Además, anotar son dos toques y hay Deshacer. [V escéptico F4]
11. **Hoy muestra 6 cifras a 390 × 844, no 9.** La v7.57 ya tenía 9. [V escéptico F4]
12. **Comisiones y cargos.** Los bancos ticos meten comisiones y cargos en el pago de la tarjeta, pero la hoja «Ya pagué» solo pregunta «Pólizas y cargos» en los préstamos. [V escéptico F3]
    - Cualquier frase del tipo «los intereses no bajan la deuda, lo demás sí» es falsa en una tarjeta con comisión.
    - El BCR dice «amortización» y «capital»; el Popular, «principal».
13. **El servidor ya existe:** el respaldo cifrado, `servidor/boveda.mjs` y `netlify/functions/sync.mjs`. «Push sin servidor» es falso; lo que falta es otra función, claves VAPID y el manejador en el service worker. En app nativa, los avisos locales no necesitan servidor. [V escéptico F3; F7]
14. **El escéptico de F2 se equivocó en un punto.** Hoy Wikipedia sí dice que usuarios de Duolingo «end their learning streaks in protest». [V escéptico F6]
15. **Las guías 3.2.1(viii) y 5.1.1(ix) de la App Store** aparecen en F7 y en F8. Escéptico de F7 [V*, lectura resumida]:
    - La 3.2.1(viii) está bien citada. Apple la aplica en rechazos de apps de préstamos, no de planificadores.
    - A la 5.1.1(ix) el informe le quitó «or that require sensitive user information». Apple usa esa parte para rechazar apps que no son financieras. Ese es el riesgo real.
    - En la App Store hay 5 planificadores de deudas publicados por personas, no por empresas. Uno está en la tienda de Costa Rica («Control de Deudas», actualizado hace 4 días). Son sobrevivientes, no prueba. [corregido tras la tercera revisión: eran unos 110 con vendedor de forma de persona natural, ver 28]
    - Google Play: varias vías dicen que el anuncio del 17 jul 2024 **exige** cuenta de organización para «productos y servicios financieros» («must register as an Organization»). No es una recomendación, como decía F7. ~~Es [R]: `support.google.com` estaba bloqueado para el escéptico.~~ [corregido tras la tercera revisión: ya no es [R]; sube a [V], ver 27]
    - Las dos cosas son para el abogado antes de publicar.
16. **Pruebas del repo:** no son «27 scripts Playwright», como decía F7. Son 24 `.py` en `pruebas/` (23 con Playwright) más 38 en `pruebas/v751/`: 61 con Playwright en total. [V escéptico F7]
    - `mathcheck.py` sirve de oráculo para un motor nuevo, pero solo cubre `simulate` y `monthSplit` y tolera 0,5 colones.
17. **iOS 27 salió el 14 set 2026 y Android 17 en junio.** Ninguna cifra clave de widgets ni de avisos cambia. Android 17 limita la memoria de los widgets con target 37. [V* escéptico F7]
18. **La Ley 10.693 declara símbolo a la casa de adobe y bahareque,** no a la casa de barrio. La casa aprobada tiene cemento y techo de lámina; ~~solo calza el corredor~~. [V escéptico F1] [corregido tras la tercera revisión: ver 26; la ley no menciona ni el corredor]
19. **Navidad sin portal ni figuras religiosas.** Lo decidió el investigador de F5, no Wilmer: no aparece en ESTADO, BITACORA ni el spec. Va como pregunta. [corregido tras la segunda revisión: se quitó una atribución sin fuente]
20. **La 3.2.1(viii) usa «should» para quién presenta la app y «must» para tener licencias y permisos.** F7 y F8 la tradujeron como «deben». [corregido tras la revisión: la versión anterior decía solo «dice «should», no «must»», y eso deja afuera el «must».] El texto de Apple: las apps de «financial trading, investing, or money management» «**should** be submitted by the financial institution performing such services and **must** have necessary licensing and permissions in the locations where you make them available». Presentarla por la institución es una recomendación fuerte, no una prohibición; tener licencias y permisos sí es obligatorio. En un rechazo real por 5.1.1(ix), Apple escribió «must» [V*, foro 703944; la página pide verificación humana y nadie la leyó entera]. F7 no encontró rechazos de planificadores; F8 lo llamó «riesgo real». Queda: riesgo para el abogado, sin prueba de rechazos. [V escéptico F8; la fuente primaria la releyó el revisor el 7 oct]
21. **«Nada sale del teléfono» es falso con el respaldo cifrado encendido.** El respaldo sube los datos cerrados al servidor, y el spec 6j lo admite. La promesa de la beta tiene que decir eso. Falta decidir si la lista «Por confirmar» se sincroniza. [V escéptico F8]
22. **Dos de las cinco correcciones de F8 a informes anteriores eran falsas.** [V escéptico F8, en el HTML y el JSON de la ficha]
    - Effective Expenses importó Wallet en la 2026.4.0 (20 abr), no en la 2026.7.0.
    - La mejora de notificaciones del BN Móvil es de la 98.1 (18 ago), como decía A4.
    - La causa: en el texto aplanado de la ficha de la App Store, cada nota queda corrida un lugar respecto de su versión. La regla nueva es leer el JSON de la ficha, no el texto aplanado.

## Verificación del 7 oct (sitios que abrió Wilmer)

*Siete informes en `verificacion/` (VA a VG). Lo que sigue son los hallazgos que cruzan informes. Cada uno dice dónde se leyó. Nada de esto es consejo legal: lo legal es para el abogado.*

23. **En los dos contratos el principal se paga al final.** BAC (contrato v03, p. 16): «cargos y comisiones, gastos de cobranza, intereses moratorios, intereses corrientes… y por último principal». BCR (contrato V7, cláusula 18): «gastos, intereses, comisiones y amortización». El orden de adelante no es el mismo; lo común es que el principal va último. [corregido tras la tercera revisión] En el ejemplo del estado de cuenta de BAC, la columna «Abono al principal» (₡64 697,23) parece incluir la «Gestión de cobro» (63 021,78 + 1 675,45) [V, cuenta sobre el ejemplo del folleto v9: cuadra al centavo]. Esa suma la hizo el verificador; el folleto llama «ilustrativo» al ejemplo. Pesa sobre F3 y la decisión 22: «¿Cuánto fue a capital?» descansa en una cifra que puede traer cargos adentro. Con ese orden, «Ya pagué» no puede tratar todo lo que no es interés como capital. [V, verificado 7 oct, VA]
24. **La regla del 3,5 % es de BAC Nicaragua, no de BAC Costa Rica.** F3 la usaba para el pago mínimo de Costa Rica; el documento que la trae es de otro país. Quedó tachada en F3. [V, verificado 7 oct, VA]
25. **Ley 8968: «condición socioeconómica» es dato sensible (art. 3 e), y tratar datos sensibles es falta gravísima (art. 31 a)** cuando lo hacen personas físicas o jurídicas privadas. También el art. 31 f (transferir a bases de terceros países sin consentimiento). Ningún informe lo había visto. Si salario y deudas cuentan como «condición socioeconómica», lo decide un abogado. La ley no ha tenido reformas; el reglamento es el Decreto 37554-JP. Toca la decisión 51 (respaldo cifrado). [V, verificado 7 oct, VB y VF; choque menor: VB vio rechazado `www.prodhab.go.cr` y VF lo abrió con 200; se dice así en `hosts-bloqueados.md`]
26. **La Ley 10.693 solo declara (art. 1): «Se declara la casa de adobes y bahareque costarricense como símbolo nacional».** No menciona paredes, techo de teja ni corredor; esas palabras son de Teletica. El ítem 18 queda más fuerte: ni el corredor tiene base en la ley. [V, verificado 7 oct, VB]
27. **Google Play: «must register as an Organization»** para quien ofrezca «financial products and services». Política vigente desde el 30 sep 2026 (Play Console Requirements). La página de ayuda del tipo de cuenta dice «should». Sigue abierto si un planificador de deudas que no presta ni mueve plata cae en esa frase; eso es del abogado. El ítem 15 deja de ser [R]. [V, verificado 7 oct, VE]
28. **«5 planificadores de personas» era corto.** En la tienda de Costa Rica hay unos 110 planificadores con vendedor de forma de persona natural (inferido por el nombre del vendedor), y 88 salieron en 2026. Son lo normal, no la excepción. [I, verificado 7 oct, VE]
29. **Papudo y los chanchitos de colores.** La Teja (24 ago 2022): el Banco Central tiene un chanchito personaje, «Papudo». Una sola nota, de hace cuatro años; no se sabe si sigue en uso ni si está registrado. Va a la lista de anterioridades para el abogado. La misma prensa (La Teja) dice que los chanchitos se pintan con amarillo de base y después rojo, verde o azul; el ítem de F5 que decía «ninguna nota menciona rojo ni verde» era falso. El taller La Estrella del Sur dice que el SINPE Móvil bajó las ventas. Las tres cosas tocan la decisión tarrito o chanchito. [V, verificado 7 oct, VC]
30. **Rive.** Los runtimes son MIT. Para exportar sin la pantalla de presentación de Rive hace falta cuenta y plan de pago (Cadet, 108 USD por puesto al año según una de sus páginas). Sus páginas de precios no coinciden entre sí en Voyager ni en si el plan gratis exporta. Rive publica una línea de comandos donde un agente de código arma la escena en texto y la guarda en git: eso cambia la premisa de F5, F6 y F7 de que solo vale si alguien arma el personaje a mano. Las entradas de la máquina de estados están en desuso; lo nuevo es el enlace de datos. [V, verificado 7 oct, VD y VG]
31. **Redes en Costa Rica: el número depende de la edición.** Edición 2024 del informe «Nuestras apps de cada día» (CICOM-UCR): WhatsApp 98 %, Facebook 85 %. Edición 2025: WhatsApp 96 %, Facebook 80 %, TikTok 58 %, Instagram 47 % (adultos con celular). No hay choque, son dos años. Decir siempre el año. Instagram es la red de menor alcance de las tres. [V, verificado 7 oct, VC]
32. **Pantallas.** StatCounter (móvil, CR, de septiembre 2025 a septiembre 2026, 12 meses): los anchos más comunes son 414 (14,6 %) y 384–385 (14,1 %); solo en setiembre 2026 son 17,51 % y 13,33 %. [corregido tras la tercera revisión] Las pruebas del repo usan 320, 360 y 390; ninguna usa 414 ni 384. El 320 pesa 1 %. Decide Wilmer si suma 414 y 384 a `margenestest.py` y `botonestest.py`. [V, verificado 7 oct, VE]
33. **Quién pide qué para entrar.** Mobbin pide cuenta para ver las pantallas, así que el hueco de F1 §1 sigue abierto. UNESCO (`ich.unesco.org`) y PMC (artículos de `pmc.ncbi.nlm.nih.gov`) devuelven 200 pero ponen una prueba de «soy humano»; no se resolvió. Quedan sin verificar el año de inscripción de la carreta y los 8 estudios de PMC. [V, verificado 7 oct, VG y VF]

**Sigue sin poder verificarse:** SINALEVI (403), Registro Nacional (sin respuesta), la búsqueda de marcas (queda para una persona), Undebt.it, Promerica, DAVIbank y el BN. Ver `hosts-bloqueados.md`.
