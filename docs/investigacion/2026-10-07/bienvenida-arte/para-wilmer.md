# Para Wilmer: bienvenida, arte tico, personaje, pantallas y app nativa (7 oct 2026)

Lo corto. El detalle está en `SINTESIS.md`, con 12 recomendaciones y las 55 decisiones. Cada frente tiene su informe (F1 a F8), con las correcciones de su escéptico ya aplicadas. **Nada se comprobó en un iPhone, en un Android, con personas ni en ChatGPT.**

Marcas: [V] verificado en la fuente · [V\*] leído con una herramienta que resume · [R] solo resumen del buscador · [I] inferido · [NV] no verificado.

## Lo esencial

1. **La casa aprobada no da más arte por sí sola.** Mide 1,92 de ancho por 1 de alto. A todo el ancho de 390 px pasa de 172 a 203 px de alto: 31 px más, del 17 % al 24 % del área de la pantalla [V medido]. Una escena vertical saca «Empezar» de la pantalla en teléfonos chicos [V medido]. **Más arte pide un dibujo nuevo con otra proporción**, probado antes en una maqueta.
2. **Una corriente de diseñadores ticos prefiere objetos de barrio a la fauna:** reja, corredor, zinc, pulpería, el bus y las direcciones por referencias [V prensa, notas de 2014–2015 sobre diseño para viajeros, de San José]. Que eso sea lo que hoy le suena tico a la gente no está probado [I]. La fauna no es un cliché: evitarla es un gusto de marca [I]. **Ojo:** las fuentes son casi todas de San José. Limón, Puntarenas y Guanacaste son el 27 % del país y casi no aparecen.
3. **Tarrito o chanchito: no hay ganador probado.** Los dos tienen raíz tica.
   - La Nación 2023 cuenta que los ticos guardaban la plata en «vasijas, cajitas de metal, frascos…» y que las primeras alcancías de banco eran «cajitas fuertes, tarritos o cajas de seguridad» [V]. La misma nota llama al chanchito de barro «el tradicional»: su raíz es más clara que la del tarrito.
   - El chanchito multicolor es auténtico: un taller pinta «el rojo, verde o azul con pistola» sobre el amarillo [V, La Teja, dic 2024; verificado 7 oct]. Pero de noche el script lava sus colores [V, probado en una copia]. El mismo taller dice que desde el SINPE bajaron las ventas de chanchitos [V].
   - **El Banco Central ya tiene un chanchito personaje, «Papudo»** [V, La Teja 2022; no sé si lo sigue usando]. Antes de elegir el chanchito como marca, eso va al abogado.
   - Hace falta una prueba a ciegas con 5 ticos, y un abogado antes del arte final.
4. **El camino no se lee donde vive hoy:** un hueco de 96 × 72 px [V código], donde la casa saldría de unos 27 px [I, aritmética]. Primero se decide en el spec un espacio más grande.
5. **«Ya pagué» tiene un problema de matemática, no de redacción.** En una tarjeta tica, el pago incluye intereses, **comisiones y cargos** [V, folletos del Popular y del BCR], pero la hoja solo pregunta «Pólizas y cargos» en los préstamos. Las 4 frases de la maqueta M, y también la de hoy, son falsas si hubo comisión. Además, en los contratos de BAC y del BCR el principal es lo último que se paga: BAC cubre primero cargos y comisiones, después intereses; el BCR, «gastos, intereses, comisiones y amortización» [V, verificado 7 oct]. Y en el ejemplo del folleto de BAC, el «abono al principal» suma la amortización más la «gestión de cobro» [V, cuenta sobre el ejemplo: cuadra al centavo].
6. **«Tus datos se quedan en tu teléfono» deja de ser cierto con el respaldo encendido.** Ajustes ya lo maneja bien: con el respaldo encendido cambia a «Además del respaldo automático, podés descargar un archivo…» [V código]. Lo que queda sin condición es la guía de prueba (`app/guia.html`: «Tus números se quedan en tu celular; nadie más los ve»), una opción nueva de bienvenida de la maqueta M y, después, las etiquetas de privacidad de las tiendas. Hoy no se invita a la beta a encender el respaldo [I], pero el botón ya está en Ajustes [V código]: quien lo encienda deja de tener cierta la frase de la guía.
7. **App nativa.** Lo primero son el aviso local del día de pago con botones (sin servidor) y un widget con el próximo pago. Live Activity, no.
   - **Quién puede publicar** es para el abogado. La guía 3.2.1(viii) de Apple dice que una app de «money management» «should» (debería) venir de la institución financiera y «must» (debe) tener las licencias y permisos necesarios donde se ofrece [V, texto de Apple de hoy]. En un rechazo real por la 5.1.1(ix), Apple escribió «must» [V\*]. En la tienda de Costa Rica hay unos 110 planificadores de deudas cuyo vendedor parece ser una persona [I, por el nombre; verificado 7 oct], pero son los que pasaron: los rechazados no se ven.
   - **Google Play exige cuenta de organización** («must register as an Organization») a quien ofrece «financial products and services», en una política vigente desde el 30 sep 2026 [V, verificado 7 oct]. Si un planificador de deudas entra ahí no lo dice: es para el abogado.
8. **Ley de datos (8968).** La ley cuenta la «condición socioeconómica» como dato sensible (art. 3 e). El art. 31 a) pone como falta gravísima «recolectar, almacenar, transmitir o de cualquier otra forma emplear, por parte de personas físicas o jurídicas privadas, datos sensibles», con multa de 15 a 30 salarios base; el art. 9 trae excepciones [V, en una copia de la ley de un tercero; SINALEVI no abre]. Si deudas y salario cuentan como «condición socioeconómica» lo decide un abogado. **Por eso recomiendo ver al abogado antes de ofrecer el respaldo fuera de la beta cercana** [I; no es consejo legal: la ley no distingue por tamaño, y si la beta cercana también lo necesita lo dice él].
9. **Captura automática:** posible en Android, a medias en iPhone (un atajo que arma la persona) y **sin una sola prueba tica.** En el repo no hay ni un SMS ni un aviso real de un banco de Costa Rica.

## Imágenes

![Las cuatro frases de la maqueta M con los mismos números](../../2026-10-05/finerd/imagenes/m-yapague-frases.jpg)
*Las frases de M y la de hoy dividen el pago en «intereses» y «lo demás». Con una comisión en la tarjeta, eso es falso; con las pólizas de un préstamo, F2, F3 y F4 también.*

![Moodboard tico de F5](imagenes/f5-moodboard-tico.jpg)
*Arriba, lo aprobado; abajo, referencias de prensa (© de cada medio, solo como referencia). La foto de la romería está como referencia del «caminar a casa», no como imagen para la app: es religiosa y no la pediste.*

![Tus dos fotos de chanchitos](imagenes/wilmer-chanchitos-1.jpg)
*Tu foto. Amarillo casi limpio, cara y orejas en rojo anaranjado, y pocas líneas sueltas a mano en verde, rojo y a veces azul oscuro. Las pruebas de la imagen de tamaño del escéptico (bandas diagonales, «rastas») estaban mal: eran recolores por código, hechos sin ver estas fotos. Los prompts nuevos están en `prompts-chanchito.md`.*

![Chancho de barro del Museo Banco Central](imagenes/f6-nacion-chancho-pintado-castro.jpg)
*El chanchito «quizá más conocido», según La Nación. Tus dos fotos no están en el repo y nadie las vio.*

## Las 10 decisiones que más pesan (de 55)

Cada una lleva mi recomendación. El número es el de `SINTESIS.md` §3.

1. **Comisiones en tarjeta (22 y 25).** Recomiendo no elegir ninguna frase de «Ya pagué» todavía, y probar con 5 personas **un solo campo «Intereses, comisiones y cargos»**. La otra opción, preguntar «¿Cuánto fue a capital?», quedó más débil con la verificación: en el estado de cuenta de BAC el «abono al principal» incluye la gestión de cobro, así que la persona copiaría un número que no es solo capital.

   Toca la matemática (regla 10).
2. **¿Qué te «no cierra» de «Ya pagué»? (23)** Puede ser que, con intereses en 0, la hoja dé a entender que todo el pago baja la deuda. Si es otra cosa, decime cuál. De los tres rediseños recomiendo la **disposición** de `yp-1`, con el monto grande arriba, **sin su frase F1** (24).
3. **Bienvenida (1).** Recomiendo no pedir la escena vertical. Primero, una maqueta con arte de otra proporción a 390, 360 y 320 px, que vos mirás en tu iPhone.
4. **Personaje (8 y 11).** Recomiendo hacer la prueba a ciegas con 5 ticos antes de dibujar, y que subás tus dos fotos de los chanchitos. Mientras tanto, el tarrito sigue por defecto porque ya está hecho. No es un veredicto.
5. **Colores fuera de la paleta (9).** Recomiendo no aprobar nada todavía. Si la prueba pide el chanchito multicolor, que la regla sea «esta pieza queda como de día», no ampliar la paleta, que cambiaría la noche de las 20 ilustraciones.
6. **El camino (15 y 16).** Recomiendo decidir en el spec un espacio grande en Progreso o en Hoy, y pedir una sola imagen de prueba con piezas sueltas.
7. **La libreta de fiado (21).** Recomiendo la pulpería, sí; la libreta, solo después de probarla con 5 personas. Puede leerse como confianza o como «la solución más desesperada».
8. **La promesa de privacidad (49).** Recomiendo que antes de ofrecer el respaldo en la beta se cambien la guía de prueba y la opción nueva de bienvenida por una frase para cada caso (sin respaldo, con respaldo), y que la frase del respaldo pase por el abogado. Ajustes ya está bien.
9. **Abogado (50 a 55).** Recomiendo verlo antes de abrir cuentas de desarrollador y antes de ofrecer el respaldo fuera de la beta cercana [I; no es consejo legal]. Los temas:
   - quién publica (Apple; Google ya exige cuenta de organización para productos financieros);
   - la Ley 8968: si deudas y salario son «condición socioeconómica» (dato sensible);
   - las marcas del tarrito y del chanchito, incluido «Papudo» del Banco Central;
   - de quién es un dibujo hecho con un modelo de imagen.
10. **Para comparar costos de la app nativa (38).** ¿Tenés una Mac? ¿Usaste Xcode o Android Studio? ¿Podés conseguir un Android con versión 15 o más? Pesa más que el lenguaje que se elija.

**También, aunque no están entre las 10:**
- **Regla 8 (14):** ¿recortar y ordenar capas que generó el modelo cuenta como «integrar»? Las decisiones 3 y 6 de esta lista (bienvenida y camino) dependen de esto. Recomiendo que sí, mientras el código no dibuje.
- **La carga de hoy (R12):** en Chromium, los botones de la bienvenida responden a los 3,4 s con 10 Mbps y a los 19 s con 1,6 Mbps; sin el arte en el script, a los 0,2 s y 0,9 s. Toca a la beta mientras siga siendo PWA.
- **Pruebas en los anchos reales:** en Costa Rica los anchos más comunes son 414 y 384–385 px [V, StatCounter, verificado 7 oct]. Las pruebas del repo miden 390, 360 y 320 (que pesa 1 %). Conviene sumar 414 y 384.
- **Consejos (R9), barato:** 3 frases suponen un pago reciente y salen sin pago (14, 36 y 48), y la frase 5 vence en enero de 2027.

**Sobre «probar con 5 personas»:** aparece en casi todo; son al menos nueve pruebas distintas. Con 5 personas se descarta lo que confunde o incomoda. No alcanza para decir quién gana entre dos opciones parecidas.

## Verificación con los sitios que abriste

Abriste 52 sitios. Casi todos responden; unos pocos no contestan o rechazan desde el propio sitio (la lista está en `hosts-bloqueados.md`). Siete agentes revisaron 242 afirmaciones que estaban sin fuente primaria: 127 subieron a verificadas y 18 resultaron falsas. Lo que cambia decisiones está arriba: Google Play, la Ley 8968, Papudo, el orden del pago de BAC y los anchos de pantalla.

**Sigue sin verificarse:** el texto oficial de las leyes (SINALEVI da 403), la búsqueda de marcas (el Registro Nacional rechaza a los programas o no contesta, y WIPO pide resolver un reto: la tiene que hacer una persona en un navegador), la ficha de la carreta en la UNESCO y los estudios de PMC (piden un reto), las bienvenidas reales de Mobbin (pide cuenta), los folletos de Promerica, Davivienda y DAVIbank, y la página de Undebt.it.

El detalle está en `verificacion/` (siete archivos) y en cada informe, marcado «[verificado 7 oct]».

## Cómo llegué aquí

- **Verificación:** después de que abriste los sitios, siete agentes revisaron lo que estaba sin fuente primaria y otro aplicó los cambios. Los agentes leyeron con `curl` cuando su herramienta rechazaba un sitio que la red ya dejaba pasar.
- **De dónde sale:** 8 frentes, cada uno con su investigador y un escéptico que intentó refutarlo. Después, un informe final por frente con las correcciones aplicadas, un archivo de cruces (lo que un frente corrige de otro) y una síntesis. A la síntesis le hice tres correcciones, y el revisor independiente encontró que una era falsa:
  - los sitios de ayuda que no estaban bloqueados (cierta);
  - una regla que ya había anotado (cierta);
  - que la frase falsa de privacidad ya estaba en Ajustes (**falsa**: busqué que el texto existiera y no cuándo se muestra; con el respaldo encendido, Ajustes muestra otro). Te lo dije en el chat y fue un error mío; quedó en el registro de errores.
- **Qué pesé más:** lo que puede dar una cuenta falsa o una promesa falsa (las comisiones, la privacidad) por encima del arte. Y lo medido en el repo por encima de lo leído en prensa.
- **Supuestos:**
  - que «chanchitos multicolores» quiere decir conservar sus colores reales;
  - que el orden por riesgo te sirve más que el orden de tu pregunta, que empezaba por la bienvenida.
- **Dudas:**
  - 55 decisiones son muchas. El criterio para juntar las repetidas y elegir estas 10 es mío.
  - Nada se probó con personas, y casi todo lo que falta solo se cierra así.
- **Sesgos:**
  - Las fuentes de «lo tico» son de San José y de 2014–2015.
  - Las guías son de Apple y Google, en inglés y pensadas para EE. UU.
  - El investigador de F6, F5 y la maqueta M tienden a defender lo ya aprobado (el tarrito), y yo también. Los escépticos, al revés: ven agujeros donde el informe solo fue prudente.
  - Mi entrenamiento tiene poco sobre Limón y la zona sur, así que puedo subestimar esa ausencia.
  - El moodboard trae una romería: la marqué porque es religiosa y no la pediste.
