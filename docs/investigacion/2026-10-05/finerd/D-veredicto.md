# D · ¿Está Homecoming al nivel? Veredicto

Fecha: 2026-10-06. Escrito por el modelo que dirige la investigación, a partir de D1–D4, `capturas-wilmer/D-interfaz.md`, los barridos de `vanguardia/` y los escépticos de cada uno. Para Wilmer.

Marcas: [V] fuente primaria leída o medido en la copia · [R] solo resumen del buscador · [I] inferencia · [NV] no verificado.

**Antes de leer, dos límites.** Primero: de casi todas las apps comparadas **no vi ni una pantalla**. Las imágenes de la App Store y de Google Play viven en `is1-ssl.mzstatic.com` y `play-lh.googleusercontent.com`, y el proxy las bloquea; no rodeé el bloqueo. Lo visual sale de texto (fichas, reseñas, guías de los bancos) salvo en dos casos: finerd (4 capturas de la App Store que mandaste y 2 imágenes de finerd.ai) y Popular, BAC y BCR (páginas de ayuda de los propios bancos). Segundo: lo de Homecoming sale de la copia v7.55 en Chromium; **no comprobado en iPhone ni en Safari**.

---

## Lo esencial (cinco líneas)

1. **Homecoming está por encima en lo que ninguna otra hace:** la deuda en horas de trabajo, el plan para salir de la deuda como pantalla principal, arte propio con historia tica, voseo, y nada de cuenta ni de banco [V fichas de 27 apps en D2–D4 y vanguardia 3]. Eso es lo que Apple y Google premian año tras año en otras categorías (vanguardia 1 y 2), no lo que hacen las apps de plata.
2. **Está a la par con las buenas** en jerarquía (una cifra que manda a 33,6 px; finerd no tiene cifra grande), contraste (6,6:1 de día, 9,0:1 de noche; finerd ≈5,3:1), claro y oscuro, estado con palabra y ✓ (no solo color), y primer uso sin cuenta [V medido].
3. **Está por debajo en tres cosas medibles:** **palabras por pantalla** (42, 41 y 58 contra 10–14 en los teléfonos de finerd [V conteo]; «menos texto» no se sostiene), **avance por deuda** (ninguna fila dice cuánto llevás pagado; finerd y las de presupuesto lo hacen con la fila como barra) y **pulido** (tres estilos de encabezado, las horas a 17 px, «Más abajo» que tapa texto) [V].
4. **No sé** cómo está en movimiento (no vi el de nadie: imágenes fijas) ni en texto al 200 % (no lo medí; YNAB admite que no llega). Los dos quedan en [NV].
5. **La competencia más parecida no es finerd: es Tabs**, una app tica de agosto de 2026 (voseo, colones, sin cuenta, local, Pro ₡3 100 de pago único, «¿y si…?»), #61 de Finanzas en la App Store de Costa Rica [V ficha de Play; sin capturas]. Vale la pena que la veás vos en tu teléfono: es el único espejo real.

---

## Cómo comparé

Los criterios del encargo (§5 D): claridad, cantidad de texto, jerarquía, movimiento, tono, accesibilidad (contraste y tamaño), modo oscuro, primer uso. Para cada uno, la evidencia de cada región está en su informe:

| Región | Informe | Apps | Qué se vio de verdad |
|---|---|---|---|
| Costa Rica | `D2-costa-rica.md` | BAC, BCR, BN, Popular, Davivienda, Promerica, DAVIbank, Coopenae | Guías públicas de Popular, BAC y BCR (9 recortes en `imagenes/cr-*.jpg`); fichas y reseñas de todas |
| Europa e internacional | `D3-europa-internacional.md` | Revolut, Monzo, N26, Emma, Fintonic, YNAB, Copilot, Monarch, finerd | Solo finerd y un gráfico de Fintonic; el resto, texto |
| Sudamérica | `D4-sudamerica.md` | Nu (MX, CO, BR), Mercado Pago, Ualá, Nequi, Yape, DaviPlata, Mobills, Organizze, Fintonic | Nada visual; fichas, reseñas y páginas de Nequi y Mercado Pago |
| finerd con capturas reales | `capturas-wilmer/D-interfaz.md` | finerd × Homecoming | Tus 4 capturas, medidas (palabras, cifras, contraste, rellenos de barras) |
| Homecoming | `D1-capturas-prototipo.md` | v7.55 | 22 capturas a 390, día y noche, 0 errores de consola (`imagenes/homecoming-*`) |
| Premios y top de tiendas | `vanguardia/1` a `4` (5–7 en camino) | Apple Design Awards 2023–26, App Store Awards, Google Play 2023–25, Material 3 Expressive, top de Finanzas en 9 países, Red Dot, iF, D&AD, Fast Company, UX Design Awards, Webby | Listas y fichas; ninguna captura |

Puntajes de 1 a 5 por app y criterio: tablas finales de D2, D3 y D4. Son puntajes **de lo que se pudo leer**, y cada uno lleva su prueba; los que no tienen prueba están en «s/d» o «?».

---

## Criterio por criterio

«Por encima» significa que Homecoming hace algo mejor que la mayoría de las comparadas **con una prueba concreta**; «a la par», que hace lo mismo; «por debajo», que la mayoría lo hace y Homecoming no, o lo hace peor. Cuando no hay prueba, lo digo.

| Criterio | Veredicto | Evidencia (Homecoming) | Evidencia (las otras) |
|---|---|---|---|
| **Claridad** (¿se entiende sin leer?) | **A la par, con una duda** | Una pregunta por pantalla; la acción del día es un botón («Ya pagué») [V]. Pero el número grande de Homecoming es la deuda o el pago; en el banco el número grande es el saldo. Puede confundir: «¿esto es mi saldo?» [I, D2 §6] | BAC: pantallas de una sola pregunta (4/5) [V]; Popular «hay que adivinar» (2/5) [V reseñas]; Nequi: pasos numerados con el nombre del botón (5/5) [V]; Revolut: «half an hour to make a payment» [V reseña 2020]; N26 «überladen» [V reseña 2024] |
| **Cantidad de texto** | **Por debajo** | 42, 41 y 58 palabras en la primera pantalla de Hoy, Deudas y Tu plata [V conteo]. Los subtítulos de pestaña y «¿Cómo funciona esta pantalla?» suman 13 y 18 palabras antes de la primera tarjeta [V] | finerd: 10–14 palabras y 5–15 cifras en los teléfonos de la tienda (media pantalla en una de ellas) [V]; las de presupuesto que suben prometen «pocas cifras» (Parker: tres) [V fichas, vanguardia 3]; Monzo: ficha corta [V] |
| **Jerarquía** | **Por encima en la cifra; por debajo en consistencia** | Cifra que manda en 5 tarjetas (33,6 px contra 17 de texto) [V]. Pero tres estilos de encabezado («TU PLAN», «Tus deudas» en Georgia, «TU AGUINALDO / Tu aguinaldo»), y lo propio (las horas) a 17 px en Hoy [V] | finerd: rótulo y cifra del mismo tamaño, lado a lado; ordenan el color y las barras [V capturas]; Monzo: el total quedó «barely visible» tras un rediseño [V reseña]; Emma: «only 1 [button] is for your budget» [V reseña] |
| **Densidad útil** (no es un criterio del encargo; salió al medir) | **Por debajo, a propósito** | Dos tarjetas por pantalla; hay que bajar para ver cada deuda [V] | finerd: cinco categorías con su avance en una pantalla [V]. Ojo: más densidad choca con «la simpleza es el secreto del producto». Es un dato, no una meta [I] |
| **Avance por deuda** | **Por debajo** | Ninguna fila de «Tus deudas» ni de «Cuánto va a cada deuda» dice cuánto llevás pagado; la única barra de las tres pestañas es la del ahorro [V] | finerd: la fila misma es la barra (rellenos medidos: 81 %, 98 %, 60 % calzan con la cifra) [V]; MyJCB (iF 2025): «cuánto y cuándo pagás, arriba» [R premio · V ficha]; Nequi: abonos claros [V] |
| **Movimiento** | **No sé** | Carretes de 0,9–1,8 s, hojas que se cierran arrastrando, pasos que se deslizan, la casa que se mueve, tarrito por niveles; con «reducir movimiento», nada [V código]. Las capturas van sin movimiento | No vi el de ninguna: imágenes fijas o bloqueadas. Lo que sí se sabe: YNAB «Card Mode» (deslizar con Deshacer de un toque) [V]; Apple y Google dicen lo mismo, resorte solo en momentos grandes, quieto en lo de todos los días [V]; Homecoming ya lo hace con el tarrito [I] |
| **Tono** | **Por encima** | Voseo tico, «plata», «Toca pagar», «Te sugiero» (sugiere, no ordena); faltante sin rojo [V] | BN, Promerica y los anuncios de BAC, Popular y BCR ya vosean [V]: no va a sonar raro. Monzo y YNAB tienen guía de tono escrita [V/R]; Nequi «pa' todo», «no dar papaya» [V]; finerd «money leaks», «boring stuff», «nerd», en inglés [V]; Coopenae mezcla usted y tú [V]. MacroFactor (Google 2024): «never… red numbers, or shaming» [V] = lo que Homecoming ya decidió |
| **Accesibilidad: contraste** | **A la par o por encima** | Gris 6,59:1 de día y 9,00:1 de noche; todo lo medido pasa AA; punto débil: índigo sobre celeste, 5,78:1; botón rojo de noche 2,4:1 (ya anotado en CLAUDE.md, pendiente de vos) [V CSS] | finerd ≈5,2–5,5:1 en la tienda, ~2,4:1 en su web [V]; Fintonic: «letra gris delgada y pálida» [V reseña]; «se pasó» solo en rojo en finerd, sin palabra ni ícono [V] |
| **Accesibilidad: tamaño y lector** | **No sé** | Campos de 48 px, botones de 44, teclado y lector de pantalla arreglados en v7.51 [V ESTADO]. **Texto al 200 % no medido** [NV] | YNAB admite que no llega al 200 % (135 % iOS) [V]; etiqueta de accesibilidad declarada: 0 de 8 en CR, 2 de 9 en Europa/intl (Revolut, YNAB), 1 de 10 en Sudamérica (Mercado Pago), 0 de 26 en el top de tiendas [V]. La etiqueta es voluntaria: no declararla no prueba nada [V Apple] |
| **Modo oscuro** | **Por encima** | Claro y oscuro, con papel de noche en el arte, puerta blanca, tarrito de noche [V] | CR: solo BCR lo anuncia [V]; finerd: solo se ve oscuro, no encontré «light mode» [V/NV]; Europa: casi todas [R]; Nubank: Brasil sí, Colombia lo pide en 2026 [V reseña] |
| **Primer uso** | **Por encima** | Sin cuenta, sin banco, 3 preguntas, nombre opcional, recorrido que sale una vez [V]. Lo que la gente tica odia (tokens, otra app de clave, verificación) no existe [V reseñas D2] | BCR: 6 pasos más otra app de clave (1/5) [V]; Revolut y Monzo: verificación rechazada sin explicación [V reseñas]; Emma: cobra el año al terminar la prueba [V]; Tabs, Parker, Cashtra, Spent: «no se recopilan datos» [V fichas] |
| **Arte** | **Por encima, y es raro** | 20 ilustraciones propias con historia tica, día y noche [V] | Fotos de modelos (Fintonic), logos y gráficos (finerd, Copilot), íconos (bancos) [V]. Katha Room (finalista Apple 2026) arma toda la interfaz con arte local: es el hueco [V vanguardia 1] |

---

## Por región, en una línea cada una

- **Costa Rica:** Homecoming no compite con los bancos; **les gana en lo que la gente odia de ellos** (claves, tokens, menús escondidos, rediseños que mueven todo) [V reseñas] y habla igual que ellos (₡, coma de miles, voseo, saludo con nombre) [V]. Lo que la gente ya espera y Homecoming no tiene: el botón grande al centro de la barra, ocultar el saldo con un toque (Promerica), y el saldo a la derecha de cada fila en vez de un número gigante [V D2 §6].
- **Internacional (YNAB, Copilot, Monarch, finerd):** a la par en jerarquía y tono; por debajo en densidad, avance y en que ellas **conectan el banco** (lo que no queremos). Ninguna muestra la deuda en horas ni el plan de salida como pantalla principal [V fichas]. Copilot es la única app de finanzas finalista de Apple en cuatro años [V].
- **Europa (Revolut, Monzo, N26, Emma, Fintonic):** son bancos o venden préstamos; las reseñas castigan justo lo que Homecoming no tiene (demasiadas funciones, ventas en la barra, letra gris pálida) [V]. Solo Revolut y YNAB declaran accesibilidad; Homecoming podría decirlo en palabras simples cuando tenga página [I].
- **Sudamérica (Nu, Mercado Pago, Nequi, Yape, Ualá):** a la par en «lo que te queda» y en cajitas con nombre (tarrito y chanchito encajan) [V]; por encima en no vender crédito desde la portada [V]; lo que vale mirar: el Colchón de Nequi (ahorro con freno), ocultar montos (Yape), colores fijos por estado (Nubank) [V/R]. Planes chicos para salir de deudas sí hay (Desdeuda, QuitaAí), pero ninguno en horas [V].

---

## Tabs: el espejo tico (hallazgo de vanguardia 3)

- Qué es: app para salir de deudas, de RIP Wallet (los de Spent), salida en agosto de 2026; habla de vos, cobra en colones, guarda todo en el teléfono, no pide cuenta, trae calculadora «¿y si…?», Pro de ₡3 100 de pago único [V ficha de Google Play]. #61 de Finanzas en la App Store de Costa Rica y en ningún otro de los 9 países revisados [V listas].
- Qué no sé: cómo se ve (sin capturas), si muestra horas, si tiene plan por orden, si tiene arte [NV]. Que sean de San José sale del buscador [R].
- Por qué importa: es la primera app de toda la investigación (28 set, 29 set y esta) que ataca el mismo problema, en el mismo país, con las mismas reglas (sin cuenta, local, pago único). Si Homecoming cobra algún día, ₡3 100 una sola vez ya es el precio de referencia en Costa Rica [I].
- Qué te pido: capturas de su ficha en tu App Store (no instalarla, no pagarla; solo la ficha). Con eso sale una comparación real.

---

## Lo que dicen los premios y el top de las tiendas (vanguardia 1–4; 5–7 se agregan cuando lleguen)

Lo que se repite en lo premiado por Apple 2023–2026 y Google 2023–2025, y en las fichas de presupuesto que suben en 9 países [V listas · I el patrón]:

| Patrón premiado o que sube | Homecoming hoy | Marca |
|---|---|---|
| Números con lectura humana («Statistics are just numbers», Gentler Streak, ADA 2024) | Horas de vida: lo hace, pero a 17 px en Hoy | [V] |
| Un personaje cuyo ánimo resume cómo vas (Focus Friend, premiada por Apple y Google en 2025; MeowJot) | Tarrito y chanchito, sin «ánimo» | [V/I] |
| Tono sin culpa, sin rojo (MacroFactor) | Sí: faltante sin rojo, rachas que no se rompen | [V] |
| Una pantalla «Hoy» o una sola ruta | Sí: Hoy con el pago del día | [V] |
| Accesibilidad dicha y probada | Hecha en parte; no dicha | [V/NV] |
| Arte propio, a veces local (grug, Katha Room) | Sí, y nadie más en finanzas | [V] |
| Datos que se quedan en el teléfono («no login. no cloud», grug) | Sí | [V] |
| «Sin hoja de cálculo» en la primera línea (6 de 26 fichas) | No lo dice en ningún lado | [V] |
| Anotar en segundos (atajo, voz, foto) | «Ya pagué» de un toque; nada automático (frente A) | [V] |
| Pago único, sin suscripción (las de pago que suben) | No se cobra en la beta; después decide el abogado | [V ESTADO] |
| Lo que se castiga: rediseños que quitan cosas, cobros sorpresa, ventas dentro | No aplica todavía; regla 2 lo protege | [I] |

Lo que es moda y no prioridad: Liquid Glass, IA dentro del teléfono, resortes de Material 3 Expressive (no está listo para PWA), estética oscura «premium», gamificar el gasto [V vanguardia 1, 2, 4 · I juicio]. Los premios de diseño externos (Red Dot, iF, Webby) cobran por inscribir y por ganar; un premio no es gente contenta (my.t money, dos Red Dot, 3,7 estrellas). **No pagar premios** [V vanguardia 4].

---

## Veredicto honesto

**¿Está al nivel?** Sí, en lo que importa a este público: se entiende, habla como la gente, tiene una acción clara por día, se ve bien de día y de noche, y no pide nada que la gente odie. Y tiene cuatro cosas que **ninguna** de las 27 apps revisadas tiene juntas: horas, plan de salida al frente, arte propio tico y cero cuenta.

**¿Está a la vanguardia?** Todavía no, en tres cosas que se miden: dice tres o cuatro veces más palabras que finerd por pantalla, no muestra el avance de cada deuda, y le falta pulido (encabezados, horas chicas, «Más abajo»). Ninguna de las tres pide cambiar la paleta, el logo ni la matemática; las direcciones de E (`E-direcciones.md`) atacan justo esas tres.

**¿Y lo que no se puede decir?** Movimiento y texto al 200 %: sin prueba, ni a favor ni en contra. Y el veredicto sobre Revolut, Monzo, N26, Nu, Nequi y el resto vale lo que vale el texto: sin capturas, la confianza es media en claridad y tono, y baja en jerarquía y movimiento.

---

## Ideas para el spec (no son cambios; regla 1: spec primero y vos decidís)

1. **Una barra por deuda** (cuánto llevás pagado), en la fila o en la hoja de la deuda (B, ítem 9; E1 y E3 la maquetan). Ojo: mide capital pagado desde que se anotó en la app, no desde que empezó el préstamo; el Popular sale «2 %» después de dos cuotas. Probar con personas antes de ponerla en la pestaña.
2. **Las horas más grandes en Hoy**, como ya dice el spec 6l D2-A; la copia v7.55 las muestra a 17 px.
3. **Menos palabras antes de la primera tarjeta**: probar con 5 personas sin el subtítulo de pestaña o con «¿Cómo funciona esta pantalla?» al final (E1 lo baja).
4. **Un solo estilo de encabezado** de tarjeta y que «Más abajo» no tape texto.
5. **Decir la accesibilidad en palabras simples** cuando haya página (texto grande, contraste, reducir movimiento, lector de pantalla), y **medir el texto al 200 %**.
6. **«Sin Excel» en la primera línea** de la ficha o la bienvenida, si algún día hay ficha: es lo que dicen las que suben, y es justo donde vive este público.
7. **Ocultar montos con un toque** (abrir la app en el bus): preguntarlo en la beta.

---

## Lo que no sé

- Cómo se ven Revolut, Monzo, N26, Emma, Nu, Nequi, Yape, Ualá, BN, Davivienda, Promerica, Tabs y 15 más: sin capturas [NV]. Si agregás `is1-ssl.mzstatic.com` y `play-lh.googleusercontent.com` al acceso a red del entorno, se repiten solo D2–D4 con imágenes.
- Si finerd tiene modo claro [NV].
- Cómo se mueve cualquiera de ellas, y cómo se siente el movimiento de Homecoming en un iPhone real [NV].
- Texto al 200 % en Homecoming [NV].
- Si el número grande de Homecoming (deuda o pago, no saldo) confunde a alguien acostumbrado al banco: solo se sabe probando con 5 personas [NV].

---

## Fuentes evaluadas

Este informe no consulta fuentes nuevas: junta y pesa las de los informes de abajo. Cada uno trae su lista evaluada al final.

| Informe | Autor | Escéptico | Confianza | Por qué |
|---|---|---|---|---|
| `D1-capturas-prototipo.md` | agente D1 | no (son capturas) | alta en Chromium; ninguna en iPhone | 22 capturas, 0 errores; reloj fijo |
| `D2-costa-rica.md` | agente D2 | `escepticos/D2-costa-rica.md`, correcciones aplicadas | media | 3 bancos con imágenes propias; 5 solo por texto; reseñas con fecha |
| `D3-europa-internacional.md` | agente D3 | `escepticos/D3-europa-intl.md`, aplicadas | media-baja en lo visual | sin capturas salvo finerd; etiquetas de accesibilidad voluntarias |
| `D4-sudamerica.md` | agente D4 | `escepticos/D4-sudamerica.md`, aplicadas; el escéptico agotó sus búsquedas y no verificó los [R] | media-baja | sin imágenes; notas de Play cambian por país |
| `capturas-wilmer/D-interfaz.md` | agente (lente D) | `capturas-wilmer/esceptico.md`, 18 aplicadas | alta en lo medido | mediciones sobre tus 4 capturas y la copia v7.55; marketing con datos de ejemplo |
| `vanguardia/1-apple-premios.md` … `4-premios-diseno.md` | 4 agentes | en camino (`vanguardia/escepticos/`) | media | listas oficiales leídas; interfaces solo por texto; sesgo: Apple y Google premian a quien usa sus tecnologías |

Sesgos de las fuentes que pesan en el veredicto: las reseñas de tiendas sobre-representan a la gente enojada; las fichas son marketing; los premios cobran o premian tecnología propia; las capturas de finerd son de venta, con datos de ejemplo.

---

## Cómo llegué aquí

- **Supuse** que «al nivel» significa «al nivel de las mejores apps que usa o conoce la gente de Costa Rica», no «al nivel de un banco grande»: Homecoming no es banco y la comparación de funciones (conectar banco, pagar) no aplica. Si querías la otra lectura, el veredicto cambia: contra un banco, Homecoming no compite en nada que no sea tono y claridad.
- **Pesé más** lo medido (palabras, píxeles, contraste, rellenos de barras, etiquetas de accesibilidad leídas) que lo leído en reseñas, y lo leído en reseñas más que los resúmenes del buscador. Por eso el «por debajo» está en cosas con número y el «por encima» en cosas que están o no están en una ficha.
- **Dudo** del veredicto sobre toda app de la que no vi pantalla: la mitad de la tabla. Y dudo de mí mismo al juzgar «pulido»: es gusto, aunque lo apoye en que hay tres estilos de encabezado.
- **Sesgos que pudieron operar:** las fuentes son casi todas en inglés y de EE. UU. y Europa (Apple, Google, blogs de diseño); lo tico y lo latino entró por fichas y reseñas, no por premios ni prensa de diseño, porque eso casi no existe para la región. Mi formación empuja a valorar «menos texto» y «número grande» (estética de Silicon Valley); lo compensé poniendo la densidad como dato y no como meta, y recordando que a tu público le sirve más una frase clara que una cifra sola. Y hay presión a ser agradable con el producto del que trabajo: por eso el «por debajo» va con cifras y el «no sé» va dicho.
