# Para Wilmer: bienvenida, arte tico, personaje, pantallas y app nativa (7 oct 2026)

Lo corto. El detalle está en `SINTESIS.md`, con 12 recomendaciones y las 55 decisiones. Cada frente tiene su informe (F1 a F8), con las correcciones de su escéptico ya aplicadas. **Nada se comprobó en un iPhone, en un Android, con personas ni en ChatGPT.**

Marcas: [V] verificado en la fuente · [V\*] leído con una herramienta que resume · [R] solo resumen del buscador · [I] inferido · [NV] no verificado.

## Lo esencial

1. **La casa aprobada no da más arte por sí sola.** Mide 1,92 de ancho por 1 de alto. A todo el ancho de 390 px queda de 203 px de alto: pasa del 17 % al 24 % de la pantalla, no al 40 % [V medido]. Una escena vertical saca «Empezar» de la pantalla en teléfonos chicos [V medido]. **Más arte pide un dibujo nuevo con otra proporción**, probado antes en una maqueta.
2. **Lo tico que se sostiene son objetos de barrio:** reja, corredor, zinc, pulpería, el bus y las direcciones por referencias. La fauna no es un cliché; evitarla es un gusto de marca [V prensa]. **Ojo:** las fuentes son casi todas de San José. Limón, Puntarenas y Guanacaste son el 27 % del país y casi no aparecen.
3. **Tarrito o chanchito: no hay ganador probado.** Los dos tienen raíz tica.
   - Los ticos guardaban la plata en frascos, y las primeras alcancías de banco eran «tarritos» [V, La Nación 2023].
   - El chanchito multicolor es auténtico, pero de noche el script lava sus colores [V, probado en una copia].
   - Hace falta una prueba a ciegas con 5 ticos, y un abogado antes del arte final.
4. **El camino no se lee donde vive hoy** (96 × 72 px: la casa saldría de 27 px). Primero se decide en el spec un espacio más grande.
5. **«Ya pagué» tiene un problema de matemática, no de redacción.** En una tarjeta tica, el pago incluye intereses, **comisiones y cargos** [V, folletos del Popular y del BCR], pero la hoja solo pregunta «Pólizas y cargos» en los préstamos. Las 4 frases de la maqueta M, y también la de hoy, son falsas si hubo comisión.
6. **«Tus datos se quedan en tu teléfono» es falso con el respaldo encendido.** Lo dice hoy la app, en Ajustes: «Se guardan solo en este celular» (en inglés, «Stored only on this phone») [V código v7.51 de `app/` y v7.57 del prototipo], y lo repite una opción nueva de bienvenida.
7. **App nativa.** Lo primero son el aviso local del día de pago con botones (sin servidor) y un widget con el próximo pago. Live Activity, no.
   - **Quién puede publicar** es para el abogado. Apple dice «should», no «must», y hay 5 planificadores de deudas publicados por personas, uno en la tienda de Costa Rica [V\*].
   - Google Play parece **exigir** cuenta de empresa para servicios financieros [R].
8. **Captura automática:** posible en Android, a medias en iPhone (un atajo que arma la persona) y **sin una sola prueba tica.** En el repo no hay ni un SMS ni un aviso real de un banco de Costa Rica.

## Imágenes

![Las cuatro frases de la maqueta M con los mismos números](../../2026-10-05/finerd/imagenes/m-yapague-frases.jpg)
*Las 4 frases de M y la de hoy. Las 5 dividen el pago en «intereses» y «lo demás». Con una comisión en la tarjeta, eso es falso.*

![Moodboard tico de F5](imagenes/f5-moodboard-tico.jpg)
*Arriba, lo aprobado; abajo, referencias de prensa (© de cada medio, solo como referencia). La foto de la romería está como referencia del «caminar a casa», no como imagen para la app: es religiosa y no la pediste.*

![Prueba de tamaño del escéptico de F6](imagenes/f6-esceptico-tamano.jpg)
*El tarrito y el chanchito a 60, 40 y 29 px, en color, en grises y en silueta. Las filas «mock» son recolores para la prueba, no propuestas. Los lentes se siguen viendo a 29 px; un chanchito pintado también. La juzgó una sola persona.*

![Chancho de barro del Museo Banco Central](imagenes/f6-nacion-chancho-pintado-castro.jpg)
*El chanchito «quizá más conocido», según La Nación. Tus dos fotos no están en el repo y nadie las vio.*

## Las 10 decisiones que más pesan (de 55)

Cada una lleva mi recomendación. El número es el de `SINTESIS.md` §3.

1. **Comisiones en tarjeta (22 y 25).** Recomiendo no elegir ninguna frase de «Ya pagué» todavía. Hay dos opciones para probar con 5 personas:
   - un solo campo «Intereses, comisiones y cargos»;
   - preguntar «¿Cuánto fue a capital?».

   Toca la matemática (regla 10).
2. **¿Qué te «no cierra» de «Ya pagué»? (23)** Ninguna versión de M arregla esto: con intereses en 0, dice que todo el pago baja la deuda. Si es otra cosa, decime cuál. Mientras tanto, recomiendo `yp-1` (24).
3. **Bienvenida (1).** Recomiendo no pedir la escena vertical. Primero, una maqueta con arte de otra proporción a 390, 360 y 320 px, que vos mirás en tu iPhone.
4. **Personaje (8 y 11).** Recomiendo hacer la prueba a ciegas con 5 ticos antes de dibujar, y que subás tus dos fotos de los chanchitos. Mientras tanto, el tarrito sigue por defecto porque ya está hecho. No es un veredicto.
5. **Colores fuera de la paleta (9).** Recomiendo no aprobar nada todavía. Si la prueba pide el chanchito multicolor, que la regla sea «esta pieza queda como de día», no ampliar la paleta, que cambiaría la noche de las 20 ilustraciones.
6. **El camino (15 y 16).** Recomiendo decidir en el spec un espacio grande en Progreso o en Hoy, y pedir una sola imagen de prueba con piezas sueltas.
7. **La libreta de fiado (21).** Recomiendo la pulpería, sí; la libreta, solo después de probarla con 5 personas. Puede leerse como confianza o como «la solución más desesperada».
8. **La promesa de privacidad (49).** Recomiendo cambiar «se guarda solo en este celular» por una frase para cada caso (sin respaldo, con respaldo), antes de la beta. La frase del respaldo va al abogado.
9. **Abogado (50 a 55).** Recomiendo verlo antes de abrir cuentas de desarrollador. Los temas:
   - quién publica (Apple y Google);
   - la Ley 8968 con el respaldo;
   - las marcas del tarrito y del chanchito;
   - de quién es un dibujo hecho con un modelo de imagen.
10. **Para comparar costos de la app nativa (38).** ¿Tenés una Mac? ¿Usaste Xcode o Android Studio? ¿Podés conseguir un Android con versión 15 o más? Pesa más que el lenguaje que se elija.

## Sitios bloqueados

Probé los 360 sitios que nombran los informes, uno por uno. La red cierra 341. Los demás los rechaza la herramienta de lectura de los agentes o el propio sitio.

**Corrección mía:** `support.google.com` y `support.apple.com` no están bloqueados. Los abriste el 6 de octubre. Lo que los rechazaba era la herramienta de lectura de los agentes, no la red, así que se pueden leer con `curl`.

**Los 15 que más cambian la investigación**, por si querés abrirlos. Están listos para copiar en Acceso a red → Dominios permitidos; los pasos están en `hosts-bloqueados.md`:

```
play.google
sinalevi.go.cr
www.prodhab.go.cr
itunes.apple.com
ich.unesco.org
crhoy.com
mobbin.com
rive.app
lottiefiles.com
gs.statcounter.com
www.registronacional.go.cr
techcrunch.com
pmc.ncbi.nlm.nih.gov
www.mcj.go.cr
teletica-static.ray.media
```

Los primeros cinco cubren quién puede publicar (Google Play), las leyes (8968, 7978 y 6683), la lista de apps por país y la ficha de la carreta en la UNESCO. Cuando los abrás, se repasa lo que quedó en [R] o [NV]; la lista de qué se repasa está en `hosts-bloqueados.md` §5. No comprobé que abrir un sitio alcance para que lo lea la herramienta de los agentes. Si no alcanza, queda `curl`.

## Cómo llegué aquí

- **De dónde sale:** 8 frentes, cada uno con su investigador y un escéptico que intentó refutarlo. Después, un informe final por frente con las correcciones aplicadas, un archivo de cruces (lo que un frente corrige de otro) y una síntesis. A la síntesis le hice tres correcciones:
  - los sitios de ayuda que no estaban bloqueados;
  - que la frase falsa de privacidad ya estaba en la app;
  - una regla que ya había anotado.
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
  - Los escépticos tienden a defender lo ya aprobado (el tarrito, el 14 px), y yo también.
  - Mi entrenamiento tiene poco sobre Limón y la zona sur, así que puedo subestimar esa ausencia.
  - El moodboard trae una romería: la marqué porque es religiosa y no la pediste.
