# La casa con calle: un loop chico que llega a casa

> **Nota del informe.** Fecha: 8 oct 2026. Encargo: `docs/investigacion/2026-10-08/bienvenida-viva/encargo.md`. Notas: `docs/investigacion/2026-10-05/finerd/research_notes/Bienvenida viva en loop/notas.md`. Un solo agente, 39 pasos de ~100. Construye sobre F1, F5, F7 y la SINTESIS del 7 oct; no los repite. **Cambio de alcance:** la pregunta 4 (WCAG 2.2.2, pausa y mareo) quedó fuera por decisión de Wilmer (8 oct); queda solo «reducir movimiento». **No comprobado en iPhone, Android ni Safari de iOS;** nada se midió en teléfono. No se generó arte. No se tocó `app/`, `pruebas/`, `servidor/`, `arte/` ni el spec. **Skill:** `deep-research`, a medias: un solo agente hizo de investigador y de redactor, sin subagentes. No aplicaban: los de documentos (Word, PDF, PowerPoint), el de gráficos (no hay datos que graficar) ni los de páginas (no es una página) [corregido tras la segunda revisión]. **Pasos:** el agente contó 39; la herramienta contó 44 llamadas.
>
> **Revisión independiente** (`docs/investigacion/2026-10-08/bienvenida-viva/revision.md`): encontró tres cosas que bloqueaban (el 47 % de la OCF, el cierre D incompleto y el prompt 1, que decidía antes que Wilmer) y 16 arreglos. Están aplicados y marcados «[corregido tras la revisión]»; lo falso queda tachado.
>
> **Marcas.** [V] fuente primaria leída · [V\*] leída con herramienta que resume · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado · [V repo] leído en el repositorio.

## Lo esencial en 10 líneas

1. La bienvenida **se ve una vez** por instalación [V repo]. Un loop infinito se justifica solo si la escena se reusa (ficha de tienda, redes, Hoy, el camino) o si los primeros 15 s ya se ven vivos. Diseñar para los primeros 15 s; el resto, barato.
2. Ninguna idea sola cumple «loop + renovar + carrito». La combinación que sí: **A + B dinámica + C-lite, cerrar con D, y el carro diseñado para E**. Ojo con «renovar»: es la B más una calle y el carro, en la misma caja. Si querés algo más grande, la alternativa es C completa: pesa parecido (escena nueva de ~150–200 KB por variante), pero pide 10–20 capas que ChatGPT no entrega registradas y casa a la mitad o formato vertical que saca «Empezar» de pantalla [V, F5]. Pide una maqueta aparte. [corregido tras la revisión]
3. El lienzo no cambia: 4:3 en el hueco de 340×255 px. Hoy el 25 % de arriba del lienzo está vacío [V imagen] y el formato vertical saca «Empezar» de pantalla [V, F5]. La vida cabe en el cielo (poste, cables, nube, pájaro) y en una franja de calle abajo.
4. Para la calle, la casa baja al 92–95 % de su tamaño [I]. Es la única decisión visual grande: **la decide Wilmer**.
5. El loop no tiene ciclo fijo: base continua (mecedora, plantas, nube) + eventos cortos al azar con mínimo y máximo, sin repetir el anterior. Así lo hacen los juegos [R] y Rive lo trae de fábrica («Randomize Exit») [V].
6. El carrito: no hallé **ninguna fuente tica** sobre el Tercel [NV]. Sí: la flota tica promediaba 16 años en 2019 [V] y ~~el 47 % de las personas tiene crédito de vehículo (OCF 2025) [V\*]~~ el 47 % de las personas encuestadas dijo tener crédito de vehículo, según la prensa (OCF 2025). Parece ser entre quienes tienen deudas, pero la base no está clara [V\* prensa, I base] [corregido tras las dos revisiones]. Un carro de los 90 lee «viejo pero pagado»; uno nuevo lee «cuota».
7. Riesgo que no estaba en el encargo: un carro parqueado frente a *esta* casa dice «familia con carro». Muchos ticos no tienen [R]. Probar con 5 personas, una sin carro.
8. Regla 8: todo lo dibuja ChatGPT; el código traslada, rota ruedas, cambia opacidad. Lo que funcionó en la v7.40 (imagen con y sin piezas, diferencia por código) se repite para la escena; el carro, el pájaro, la bici y el perro van aislados porque nunca tienen que calzar con la casa [I].
9. Peso [I, por analogía con las piezas de hoy, de 11–17 KB por modo]: unos 530–570 KB base64 en bruto. Si la escena nueva reemplaza la casa de hoy (2 × 137 KB) y sus piezas, el aumento neto ronda los +200 KB. En la PWA, en la primera apertura: +0,16 s neto (0,4 s bruto) a 10 Mbps, y +1 s neto (2,7 s bruto) a 1,6 Mbps. En nativo va en el paquete. [corregido tras la revisión]
10. Con «reducir movimiento»: un cuadro quieto con el carro ya parqueado. Apple pide quitar el movimiento y cambiar traslaciones por fundidos [V]; la casa de hoy solo se queda quieta [V repo]. ~~La puerta por fundido~~: con el código de hoy no se puede, porque la regla global apaga también las transiciones (`*{transition:none!important;animation:none!important}`) [V repo]. La puerta cambia sin animación, o se cambia esa regla después (decisión de código). [corregido tras la revisión]

## Recomendación

**Una sola escena 4:3, misma caja de hoy: la casa aprobada un poco más chica, con una calle delante y el cielo arriba. Loop de cosas chicas que ya existen o cuestan una pieza (mecedora, plantas, nube, yigüirro, cortina y luz de ventana, bici del panadero, zaguate). La primera vez que se instala la app, el carrito llega por la calle y se parquea frente a la casa; después queda ahí (la marca va en los datos de la app y se guarda al empezar la llegada; ver el guion) [corregido tras la segunda revisión]. Al tocar «Empezar», la puerta se abre y queda el logo.** El carrito se dibuja de perfil 3/4, pensado para servir después en el camino (E), pero E no se construye ahora.

Por qué esta y no otra:
- **B sola** es lo que Wilmer ~~ya vio~~ leyó en la propuesta escrita y «no le mata» (no vio ninguna imagen) [corregido tras la revisión]. **C completa** (barrio, ciudad) pide encoger la casa a la mitad o un formato vertical que no cabe [V, F5 §2], y 10–20 capas que ChatGPT no entrega registradas [V, F5 §7]. **A sola** dura 4 s y se acaba. **E** es la que más significa, pero son tres escenas y el camino no tiene lugar decidido (SINTESIS R6).
- La combinación mantiene la casa aprobada (Wilmer: «me gustó es ver la casa más grande») [corregido tras la segunda revisión], cabe en 320/360/390 sin mover «Empezar», y es la única que «renueva» con cosas que pasan.
- Es compatible con la regla 8 pieza por pieza (sección 5).

## Preguntas para Wilmer (cada una con mi recomendación)

1. **¿Aceptás la casa al 92–95 % de su tamaño para que quepa la calle?** Recomiendo que sí, con maqueta a 390/360/320 antes de pedir el arte. Alternativa: calle sin acera a cambio de no encoger nada (pierde profundidad). [I] Otra, que propuso la revisión: achicar por código la casa aprobada (es integrar, no dibujar) y pedirle a ChatGPT solo la calle y el poste, en vez de que redibuje la casa (en la v7.40 eso costó dos descartes). [corregido tras la revisión]
2. **¿El carrito se parquea en la casa (es «tu carro») o pasa de largo (es del barrio)?** Y llega solo la primera vez que se instala la app, no cada vez que se abre la bienvenida (recomendado) [corregido tras la segunda revisión]. Recomiendo que se parquee la primera vez, porque es el significado de «Homecoming», y probar con 5 personas, una sin carro. Si la prueba lo lee como «esta app es para gente con carro», pasa a «pasa de largo». [I]
3. **¿Hacemos solo la bienvenida ahora y dejamos E (el carro en el camino) para después?** Recomiendo que sí: el carro se dibuja ya en una pose que sirva en las dos. [I]
4. **¿Qué pasa de noche: el carro llega con faros encendidos y la ventana se enciende al parquear?** Recomiendo que sí; son dos piezas de opacidad y es lo que más «llegar a casa» dice. [I]
5. **¿El cierre D se acerca a la puerta, como dice el encargo, o solo abre la puerta?** El encargo dice: «la escena se acerca a la puerta y queda el logo 01». Mi recomendación: abrir la puerta (0,4 s) y que aparezca el logo, **sin** acercamiento, porque es menos movimiento y menos riesgo de mareo [I, F1 §7]. El acercamiento se puede hacer moviendo la imagen aprobada (es integrar), y con «reducir movimiento» se apaga siempre (lo pide Apple [V]). Decidís vos. [corregido tras la revisión: antes el informe quitaba el acercamiento por su cuenta y el logo no estaba en el guion]
6. **¿El cielo va transparente, pintado por ChatGPT o de un color plano por CSS?** Pregunta vieja de F1 §3 (¿un color de CSS cuenta como «dibujar»?). Recomiendo que el cielo lo pinte ChatGPT dentro de la escena base, para no abrir la duda. Ojo: la convención de los prompts pide fondo transparente («No paper rectangle», `plan-v753.md`), y hoy la casa es transparente fuera del dibujo; pintarlo sería una excepción. [corregido tras la revisión]
7. **¿La escena se reusa en la ficha de la tienda y en redes?** Recomiendo que sí; si no, el loop se achica a 3 eventos.
8. **Elementos del loop:** recomiendo yigüirro, nube, bici del panadero, zaguate, cortina y luz. Fuera: camión del gas con música (no hallé fuente tica), tucán, perezoso, carreta, «Pura Vida».

---

## 1. Las ideas A–E, medidas

| Idea | Simpleza y primera impresión | Significado («volver a casa») | Tico sin estereotipo | Peso y batería | Reducir movimiento | Regla 8 | Nativo | Veredicto |
|---|---|---|---|---|---|---|---|---|
| **A** carrito llega y se parquea | Alta: una cosa pasa, se entiende sin texto | Directo | Sí, si es el carro viejo de barrio; riesgo de clase (sección 3) | Bajo: 3–4 piezas, ~40–60 KB base64 [I] | Cuadro con el carro parqueado | Sí: ChatGPT dibuja, el código traslada | Trivial (`withAnimation`, `Animatable`) | Entra, como «primera vez» |
| **B** casa viva (dinámica) | Alta | Débil sola | Sí: ya es la casa aprobada | Bajo: piezas de 11–17 KB por modo [V repo, medido por la revisión] | Como hoy: nada se mueve | Sí: es la v7.40 con más piezas | `InfiniteTransition`, `repeatForever` | Entra, como «base» |
| **C** barrio o ciudad | Baja: muchas cosas a 340 px | Medio | Riesgo regional (cerros, Valle Central) [V, F5 §10] | Alto: escena nueva ~150–200 KB por variante [V, F5 §2]; 10–20 capas sin medir | Cuadro quieto | Difícil: recortes registrados que ChatGPT no da [V, F5 §7] | Igual que B | Solo C-lite: cielo, poste, calle |
| **D** puerta del logo | Alta | Alto: cierra la marca | Neutro | ~10 KB [V, F1 §7] | Fundido | Sí: puerta abierta la dibuja ChatGPT | Transición de SwiftUI/Compose | Entra, al tocar «Empezar» |
| **E** carrito como hilo | Alta por pantalla; media en conjunto | El más alto: llega → camino → pagado | Igual que A | Tres escenas | Igual | Igual | Igual | Diseñar el carro para E; construir después |

Lo que pesa detrás de la tabla. Apple pide movimiento «con propósito» y advierte que el excesivo «puede distraer a la gente y hacerla sentir desconectada o físicamente incómoda» (original: «can distract people and may make them feel disconnected or physically uncomfortable»; [HIG, Motion](https://developer.apple.com/design/human-interface-guidelines/motion) [V]). En una bienvenida para personas sin educación financiera, el propósito es uno: que la escena diga «esto es volver a casa» antes de leer el titular. Por eso el carro llega **antes** de cualquier otro evento y el resto del loop es fondo, no protagonista [I]. Tide Guide ganó un ADA 2026 con una paleta que sigue el cielo ([ADA 2026](https://developer.apple.com/design/awards/) [V\*, F1]): el cielo vivo suma sin competir con el texto.

**Un dato que cambia la cuenta:** la bienvenida se ve una sola vez por instalación: sale mientras `S.onboarded` es falso, y solo «borrar todo» la vuelve a poner [V repo]. ~~Más al cargar ejemplos ([CLAUDE.md], flujo `onbStep===0`)~~: «Datos de ejemplo» no vuelve a la bienvenida, porque `loadDemo` pone `S.onboarded=true`; y el «sale solo una vez» de CLAUDE.md habla del recorrido, no de la bienvenida [corregido tras la revisión]. Un loop de 10 eventos distintos se ve 15 s y se va. Vale si la escena se reusa (pregunta 7) o se graba para la tienda y redes. Si no, bastan 3 eventos y el carro.

## 2. El loop

### Qué pasa, una cosa tras otra

Tres capas, de abajo hacia arriba:

- **Base continua (siempre):** mecedora (3,2 s), arbusto (4,6 s) y agave (3,8 s) como hoy [V repo]; una nube que cruza el cielo de lado a lado en 80–120 s y vuelve a entrar por el otro lado (translate, sin escala).
- **Eventos chicos (cada 8–16 s, 1–4 s de duración):** el yigüirro aterriza en la baranda o en el cable, salta dos veces, se va (dos piezas: alas arriba y abajo, alternadas 3 veces por segundo al volar); la cortina de la ventana se mueve (skewX ±1°); de noche, la luz de la ventana sube o baja de intensidad una vez (opacity).
- **Eventos grandes (cada 30–60 s, 4–6 s):** la bici del panadero cruza de izquierda a derecha (solo de día; ruedas rotan); el zaguate cruza de derecha a izquierda y se detiene 1 s a oler (translate, pausa); el carrito llega **solo la primera vez que se instala la app** y se queda [corregido tras la segunda revisión].

Lo que queda fuera y por qué: lluvia (muchas piezas, y el aguacero de tarde es del Valle Central [V, F5 §10]); bus al fondo (no hay fondo donde pase sin encoger la casa); personas con cara (regla del repo en los prompts [V repo]); camión del gas con música (no hallé fuente tica; solo México [R]).

### Duración y cómo no se ve repetido

No hay «ciclo»: hay un reloj que, al terminar un evento, espera un tiempo al azar entre un mínimo y un máximo y elige el siguiente entre los que no acaban de pasar. Es la práctica de los juegos: un loop principal interrumpido por comportamientos intermitentes, con retardo aleatorio recalculado tras cada disparo, rangos como «parpadeos cada 2–8 s, gestos cada 5–15 s», intervalos más largos para lo más notorio, y elegir al azar **cada vez** (si se elige una sola vez, se repite siempre lo mismo) ([Godot forum](https://forum.godotengine.org/t/idle-animations-in-no-particular-order/130450) [R]; Hutong Games, host cerrado [R]). Reglas que propongo [I]: nunca dos eventos grandes seguidos; nunca el mismo evento dos veces seguidas; 6 s mínimos de calma entre eventos; como mucho 2 piezas en evento más las 3 de base, 5 en movimiento a la vez.

Rive lo trae de fábrica. En español: un estado puede elegir al azar por cuál de sus salidas sigue, y a cada salida se le da un peso; con pesos 3 y 1, la primera sale el 75 % de las veces. Original: «Randomize Exit lets a state choose from its outgoing transition paths at random… assign a weight to each path… if Timeline 1 has a weight of 3 and Timeline 2 has a weight of 1, the State Machine has a 75% chance of transitioning to Timeline 1» ([Rive, Transitions](https://rive.app/docs/editor/state-machine/transitions) [V]). Y cuando nada hace loop, el runtime «will preemptively "pause" itself until a transition to another state» para que el consumo de CPU sea «negligible» (en español: el runtime se pausa solo hasta la próxima transición, y el consumo es despreciable; [Rive, Best Practices](https://rive.app/docs/getting-started/best-practices) [V]).

### Cómo lo hacen otros

- **Juegos:** las «idle animations» existen desde Android Nim (1978), con androides que parpadean y miran alrededor; Ocarina of Time hace que Link mire alrededor, bostece y golpee el pie; Mario 64 se duerme ([Wikipedia, Idle animation](https://en.wikipedia.org/wiki/Idle_animation) [R]). Lección: pocas acciones chicas, de personalidad, no espectáculo.
- **Animal Crossing: New Horizons:** el reloj del juego va con la hora real; cambian hora del día y estaciones ([reseña, OutNow](https://outnow.ch/en/Games/2020/AnimalCrossing-NewHorizons/Review/) [R]; `nintendo.com` cerrado). En Homecoming, día y noche siguen el tema que elige la persona, no la hora (F1 §7): no copiar el reloj real.
- **Apps:** ninguna bienvenida real de finanzas con escena viva quedó verificada por dentro; el hueco es el mismo de F1 (Mobbin y los teardowns están cerrados).

### Elementos de Costa Rica que sirven

| Elemento | Fuente | Marca | Lectura |
|---|---|---|---|
| Panadero que pasa cada día; vendedor de repostería en bicicleta | Revista Herencia, UCR, 2017, recuerdos del barrio desde la pulpería (host cerrado) | [R] | Auténtico, nacional, de todas las clases. **Entra** (bici con canasta). |
| Pulpería de esquina «en casi todo barrio obrero» | Tico Times 2023 (medio en inglés para extranjeros: mirada de afuera) | [R] | Auténtica; la exposición nacional pasó por Limón y Puntarenas [V, F1 §4]. No cabe en esta escena sin encoger la casa. |
| Yigüirro | Ave nacional, Ley 6031, 1977 [V, F1] | [V] | Discreto, no souvenir. **Entra.** |
| Zaguate | Uso común; sin fuente abierta | [I] | De barrio, de todo el país. **Entra**, probar con personas. |
| Mejenga en la calle | Tico Times | [R] | Pide personas con cara: fuera. |
| Casa con rejas, zinc, corredor, mecedora | Aprobada | [V repo] | Ya está. |
| Aguacero de la tarde | Valle Central; el Caribe no tiene estación seca definida [V, F5 §10] | [V] | **Regional:** fuera. |
| Cerros | «Cerros del Valle Central» es regional [V, F5 §10] | [V] | Si se dibujan, sin nombre. En esta escena no hacen falta. |
| Camión del gas con música | Solo fuentes de México | [R] | **Sin fuente tica:** fuera hasta que Wilmer lo confirme. |
| Tucán, perezoso, rana, volcán, playa, carreta-mandala, «Pura Vida» | F1 §4 | [V] | **Cliché de souvenir:** fuera. |
| Carro propio frente a la casa | «Many Costa Ricans do not have cars» («muchos costarricenses no tienen carro»; Tico Times) | [R] | **Señal de clase.** Ver sección 3 y pregunta 2. |

## 3. El carrito

**Qué tan común fue el Tercel en Costa Rica: no lo sé.** Con tres búsquedas distintas, incluidas las acotadas a nacion.com, crhoy, teletica, El Financiero y Delfino, no apareció ninguna nota tica sobre el Tercel como carro común o querido; solo clasificados con unidades de 1991 a 1999 todavía en venta, a ¢1,0–1,9 millones una de 1991 ([puraautos](https://puraautos.com/model-year/1991.Toyota.Tercel) [R], sitio de clasificados, no mide popularidad). Lo que sí se sabe: la cuarta generación (L40) se fabricó de septiembre de 1990 a 1994, en hatchback de 3 puertas y sedán de 2 o 4, de 3,93 a 4,11 m y 914 kg ([Wikipedia](https://en.wikipedia.org/wiki/Toyota_Tercel) [V, secundaria]); Toyota encabezaba las ventas del país en 2023 [corregido tras la revisión: decía «hoy»] ([La Nación, 2023](https://www.nacion.com/economia/indicadores/cuales-son-las-marcas-de-vehiculos-mas-vendidas-en/YW6UPJXWRVH5DPUGTH7WCCBPQM/story/) [V]); y **la flota que pasó revisión en 2019 promediaba 16 años** ([El Observador, 2020](https://observador.cr/vehiculos-revisados-en-costa-rica-tienen-antiguedad-de-16-anos-en-promedio/) [V]). Un carro de 1990 en 2026 tiene 36 años: es más viejo que el promedio, pero el promedio dice que el carro viejo es normal en el país [I]. Términos para que Wilmer busque donde yo no pude (grupos cerrados o con captcha): en Facebook «Clásicos japoneses Costa Rica» y «Toyota Tercel Costa Rica»; en el archivo de nacion.com «Tercel 1990 precio».

**¿Recuerda el préstamo del carro?** Puede. La III Encuesta Nacional de Endeudamiento de la OCF (1.200 personas de 18 a 70, julio de 2025, ±2,8 %) dice que **el porcentaje de personas con crédito para vehículo pasó del 18 % en 2023 al 47 %**. [corregido tras la revisión:] las dos notas lo ponen bajo «tipo de crédito más frecuente», y la misma nota dice que «solo el 18 % de la población» se financia con tarjeta y que los prestamistas informales bajaron del 47 % al 25 %. Parecen proporciones entre quienes tienen deudas, no entre todos los adultos [I, de la revisión]; la base exacta no está clara porque nadie leyó el informe de la OCF [NV]. La encuesta también dice que el 87 % tiene alguna deuda y que tarjetas y crédito de vehículo son lo más frecuente entre quienes destinan más de un tercio del ingreso a pagar ([El Observador](https://observador.cr/aumenta-del-18-al-47-la-poblacion-que-tiene-creditos-para-vehiculo-dice-encuesta-de-endeudamiento/) [V\* titular; cuerpo por [Delfino](https://delfino.cr/2025/10/aunque-los-costarricenses-comprometen-en-promedio-menos-dinero-para-el-pago-de-deudas-el-nivel-de-endeudamiento-es-alto-para-buena-parte-de-la-poblacion) [R]; la metodología la confirmó la revisión en Delfino con curl [V]). Dos cautelas: la OCF es una entidad privada creada por la Asociación Bancaria [R], y la base de 2023 no cuadra entre coberturas (13,7 % contra 18 %) [R]. El INEC agrega que las deudas por vehículo son «las más frecuentes en los hogares de mayores ingresos» ([El Financiero, Enfiho](https://www.elfinancierocr.com/economia-y-politica/la-mitad-de-los-hogares-de-costa-rica-tiene-deudas/RYNK2RUVZ5CTTP2V626WGTU5J4/story/) [V]). Lectura [I]: un carro **nuevo** en la bienvenida evoca cuota; uno **de los 90** evoca «ya está pagado» o «heredado», que es justo el mensaje. La otra lectura, que no estaba en el encargo: la app abre con una casa *y* un carro propio, para un público del que «many… do not have cars» («muchos… no tienen carro»; [Tico Times](https://ticotimes.net/2023/06/19/costa-rica-expat-living-the-pulperia) [R]). Se resuelve con la prueba de 5 personas, una sin carro, y con la opción de que el carro pase de largo.

**Rasgos de «carrito tico de los 90» sin copiar un modelo** [I, de la ficha de la L40 y de la memoria visual de los compactos japoneses de esa década]: carrocería chata y cuadrada, de tres volúmenes o hatchback de tres puertas; capó plano y corto; faros rectangulares pequeños; parrilla fina **sin emblema**; parachoques de plástico gris; moldura de hule a lo largo del costado; ruedas chicas con tapacubos lisos; vidrios grandes y pilares delgados; antena de varilla; espejos pequeños. Toques de barrio: un parachoques de otro tono (carro viejo y cuidado), una cortinita de sol atrás, un portaequipaje vacío. Nada de placa con letras, marchamo, logo, nombre ni número.

## 4. Accesibilidad: reducir movimiento

WCAG 2.2.2 quedó fuera por decisión de Wilmer (8 oct). Lo que queda: la casa ya respeta `prefers-reduced-motion` y además la app apaga toda animación **y toda transición** con una regla global, `@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}` ([`app/index.html`](/home/user/Homecoming/app/index.html), líneas 186 y 205 de la copia sin arte [V repo]). WebKit implementó esa consulta en 2017 para «servir animaciones alternas que eviten lo que provoca mareo» (original: «serve alternate animations that avoid motion sickness triggers»), sobre el ajuste «Reduce Motion» que iOS trae desde iOS 7, con API pública desde 2014 ([WebKit](https://webkit.org/blog/7551/responsive-design-for-motion/) [V]). Apple pide que con ese ajuste la app reduzca «las animaciones automáticas y repetitivas, incluidos acercamientos, cambios de escala y movimiento periférico» (original: «automatic and repetitive animations, including zooming, scaling, and peripheral motion») y cambie traslaciones por fundidos ([HIG, Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) [V]). En SwiftUI el valor es `accessibilityReduceMotion`: «la interfaz debe evitar animaciones grandes, sobre todo las que simulan la tercera dimensión» (original: «UI should avoid large animations, especially those that simulate the third dimension»; [Apple](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducemotion) [V]). En Android el ajuste se llama «Remove animations» (Ajustes → Accesibilidad → Color y movimiento) ([ayuda de Android](https://support.google.com/accessibility/android/answer/11183305) [V]) y el sistema lo expone como `Settings.Global.ANIMATOR_DURATION_SCALE`: «en 0,0 las animaciones terminan de inmediato» (original: «Setting to 0.0f will cause animations to end immediately»; [referencia de Android](https://developer.android.com/reference/android/provider/Settings.Global) [V]); que Compose lo respete solo desde 1.2 viene de un blog ([Inclusive Android Apps](https://buttondown.com/inclusive-android-apps/archive/inclusive-android-apps-8-the-problem-of-animations/) [R]).

Lo que hace la escena con el ajuste encendido: **un solo cuadro quieto, con el carro ya parqueado**, sin eventos, sin nube; de noche la ventana ya está encendida. Al tocar «Empezar», la puerta y el logo cambian ~~por fundido de 0,3 s~~ sin animación: la regla global de hoy apaga también las transiciones; un fundido pediría cambiar esa regla o hacerlo por JS, y es decisión de código para después. Con el ajuste, nada de escala ni acercamiento (lo pide Apple). ~~Nada de escala ni zoom en ningún caso~~: sin el ajuste, el acercamiento a la puerta de D es pregunta para Wilmer (pregunta 5). [corregido tras la revisión]

## 5. Cómo se construye, con la regla 8

**Lo que enseñó la v7.40 [V repo, spec 6e9 H l. 577]:** las piezas sueltas de ChatGPT salieron más grandes, corridas y una cortada (`mecedora-descartada.png`, `plantas-descartada.png`, esta última ni del mismo lienzo); sirvió pedir la casa **sin piezas** y recortar por diferencia. De ahí la regla de este plan: **lo que tiene que calzar con la casa sale por diferencia; lo que nunca toca la casa (carro, pájaro, bici, perro, nube) va aislado**, porque solo necesita tamaño y perspectiva, no registro al píxel [I]. Para el carro, las ruedas salen por diferencia entre «carro con ruedas» y «carro sin ruedas», y el código las rota desde su centro.

**Qué dibuja ChatGPT** (todo de día; la noche por `noche_nueva.py` salvo donde dice):

| Pieza | Renders | Lienzo | Separado | Peso estimado base64, día+noche [I] |
|---|---|---|---|---|
| Escena base: casa al 92–95 % + calle + poste con cables | 2 (con y sin mecedora, arbusto, agave, cortina) | 1448×1086, 4:3, alfa | mecedora, arbusto, agave, cortina por diferencia | ~2×150 KB + 4 piezas × 2 modos × 11–17 KB (90–130 KB) [corregido tras la revisión: decía 4×12 KB] |
| Casa con puerta abierta (D) | 1 (edición de la base) | igual | solo la zona de la puerta, por diferencia | ~10 KB |
| Carrito, perfil 3/4 mirando a la derecha | 2 (con y sin ruedas) + 1 de noche con faros y freno encendidos | ~1/5 del ancho de la escena, aislado | ruedas (2), luces (noche, opacity) | ~60 KB. Riesgo: en vista 3/4 las ruedas son elipses y rotarlas desde el centro las deforma; con tapacubos lisos el giro casi no se nota. Probar en maqueta; si falla, ruedas sin rotar [I, de la revisión] |
| Yigüirro | 2 (alas abajo, alas arriba) | aislado, chico | — | ~15 KB |
| Nube | 1 | aislado | — | ~8 KB |
| Bici del panadero con canasta | 2 (con y sin ruedas) | aislado | ruedas | ~30 KB |
| Zaguate de perfil | 1 | aislado | — | ~12 KB |
| Luz de ventana | por diferencia entre la escena base y un render con la ventana apagada (prompt 11, agregado tras la revisión: antes no había prompt y el código habría tenido que pintar el brillo, contra la regla 8) | igual que la base | — | ~6 KB |

Total nuevo: ~~unos 450–500 KB~~ unos 530–570 KB base64 en bruto con la escena base. Si reemplaza la casa de hoy (`houseBase`, 136,9 KB por modo) y sus tres piezas, el aumento neto ronda los +200 KB [I, cuenta de la revisión]. ~~Unos 150 KB brutos si la escena base se arma sobre `house-fondo` actual sin calle~~ Unos 150–200 KB brutos [I] si no se hace escena nueva: la casa de hoy, achicada por código, con la calle y el poste como piezas aparte (la otra opción de la pregunta 1) [corregido tras la segunda revisión]. [corregido tras la revisión] En la PWA, cada 100 KB suman ~0,08 s a 10 Mbps y ~0,5 s a 1,6 Mbps en la primera apertura ([F1 §3](/home/user/Homecoming/docs/investigacion/2026-10-07/bienvenida-arte/F1-bienvenida.md) [V escéptico]); en nativo el arte va en el paquete (F7).

**Qué mueve el código y cómo:** solo `transform` (translate, rotate, skewX) y `opacity`, que corren en el compositor ([web.dev](https://web.dev/articles/animations-guide) [V, F1]). ~~Nada de escala ni zoom~~ Escala solo si Wilmer elige el acercamiento de D (pregunta 5), y nunca con «reducir movimiento» [corregido tras la revisión]. En web no hace falta pausar a mano: la mayoría de los navegadores dejan de pedir cuadros de animación en las pestañas de fondo y frenan los temporizadores como `setTimeout` (original: «Most browsers stop sending requestAnimationFrame() callbacks to background tabs… Timers such as setTimeout() are throttled in background/inactive tabs»; [MDN](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API) [V]); las animaciones CSS se pausan en pestañas de fondo (MDN y web.dev por buscador [R]). El programador de eventos sí debe leer `document.visibilityState` para no acumular eventos al volver [I]. Capas: cada pieza en movimiento es una capa; a 340×255 pt y 3×, una capa del tamaño de la escena ronda 3 MB de GPU, y las piezas son mucho más chicas [I, aritmética; sin medir en teléfono, NV]. Tope: 5 capas en movimiento a la vez.

**Pruebas que pueden fallar** (de F5 §7, aplican tal cual): apilar las piezas por diferencia sobre la base sin piezas y restar contra la base con piezas, umbral numérico (más del 0,3 % de píxeles con diferencia > 24/255 = falla); mover cada pieza y comprobar que no aparece papel ni borde; comprobar que cada pieza nueva está a menos de 12 de los seis colores antes de la noche. Para el carro, una prueba nueva: colocado en su lugar de parqueo, su base tiene que quedar sobre la franja de calle y su alto entre el 28 y el 34 % del alto de la casa [I]; verla fallar con un carro al 50 %.

**En nativo:** SwiftUI, `TimelineView` «vuelve a dibujar su contenido en momentos programados» (original: «redraws the content it contains at scheduled points in time») con schedules `periodic`, `everyMinute` o `explicit`, y una cadencia que el sistema puede bajar cuando la vista importa menos ([Apple](https://developer.apple.com/documentation/swiftui/timelineview) [V]); el reloj de eventos vive ahí y cada pieza se mueve con `withAnimation`; con iOS 17, `PhaseAnimator` para el pájaro (F7 [V\*]). Compose: `InfiniteTransition` para la base ([Android](https://developer.android.com/develop/ui/compose/animation/introduction) [V]) y un `LaunchedEffect` con `delay` aleatorio para los eventos. Rive solo si alguien va a armar la escena en su editor: su Randomize Exit [V] y su pausa automática [V] hacen lo del programador, pero cuesta 1,67 MB de runtime en iPhone y plan pago para publicar sin marca (F5 §7 [V]). Lottie no sirve para azar: su línea de tiempo es fija, y con arte raster habría que usar dotLottie (F5 §7 [V]); se podría elegir entre varios archivos por código, pero es rehacer el programador afuera [I]. Pausar: `scenePhase` en SwiftUI y el ciclo de vida en Android. Reducir movimiento: sección 4.

### Prompts para ChatGPT (en inglés, convenciones de `arte/prompts/`)

> Antes de usarlos: el bloque común es el de `plan-v753.md` [V repo] con dos cambios para escenas (fondo y sombra), como pidió el escéptico de F5 (bloque común, punto 3). **Adjuntos, una sola lista** [corregido tras la revisión: no calzaba con el bloque común]: siempre `arte/aprobadas/casa-v740/house-fondo-day.png`, `arte/aprobadas/casa-v740/house-sin-piezas-day.png`, `arte/aprobadas/1-nuevas-11-dia/hourglass-day.png` y `arte/aprobadas/4-nuevas-v732/tendedero-day.png` (las dos últimas, solo para el estilo). Una pieza por mensaje. En los prompts que dicen «Image 1», adjuntá **primero** esa imagen y después las referencias [corregido tras la segunda revisión]. **Lo que va entre corchetes `[ ]` se llena con lo que decida Wilmer** (preguntas 1 y 6) antes de usar el prompt. No están probados en ChatGPT [NV].

**Bloque común (pegar primero, siempre):**

```
STYLE — match the attached references (house-fondo-day.png, hourglass-day.png, tendedero-day.png) exactly:
- Clean hand-drawn line illustration. One uniform ink outline #252B3A, the same thick weight as the references, rounded ends. No sketchy or wobbly lines, no double lines, no hatching, no texture, no grain.
- Flat fills only, no gradients, no inner shading. Only these colours: indigo #304DB5, light blue #DBE5F1, apricot #F2A97E, peach #F8DCC8, off-white paper #F6F1E7, plus the ink #252B3A for lines. No brown, green, grey or black fills. Trees and plants are flat indigo masses, like the bush of the house.
- Same camera as the house: 3/4 view from slightly above.
- Day version only. The night version is made by code.

AVOID
- Any text, letters, numbers, currency symbols (₡ $), licence plates with characters, logos, badges, brand marks, model names.
- Price tags, labels or sticker shapes; any oval blue-and-yellow label like a banana brand sticker.
- Toucans, sloths, frogs, butterflies, volcanoes, palm trees, people with faces.
- Objects that belong to other illustrations: window with curtain (except the house's own), round table, plant pot (except the house's own), armchair, books, shelf, candle, coffee mug, key, bag, hourglass, wallet, credit cards, piggy bank, calculator, clothesline, laundry basket, domino tiles, glass jar, umbrella, lamp, calendar, envelope, receipt, clock, balance scale.
```

**1. Escena base, con piezas (render A):**

```
[COMMON BLOCK]

FORMAT: landscape 4:3, 1448×1086 px, PNG with [real transparent alpha outside the drawing, no paper rectangle — or a painted sky if Wilmer chooses it, question 6]. Nothing cropped.

SUBJECT: the attached house (house-fondo-day.png) redrawn EXACTLY as it is — same shapes, same colours, same rocking chair, bush, agave, plant pot and window curtain — scaled to [93% — or the size Wilmer decides, question 1] of its current size and placed so that:
- Below the sidewalk there is a street: a flat light-blue #DBE5F1 asphalt strip across the full width, with an off-white #F6F1E7 curb line, about 11% of the canvas height. Empty: no cars, no people.
- Above the roof, the sky stays [TRANSPARENT, no paper rectangle — or the sky colour Wilmer decides, question 6], with ONE utility pole at the left edge, indigo #304DB5, with two thin ink cables running to the right edge and leaving the canvas. No sun, no clouds, no birds, no mountains.
- The house keeps its flat apricot #F2A97E ground shadow.
Keep the house identical to the reference; only add the street and the pole.
```

**2. Escena base, sin piezas (render B), para recortar por diferencia:**

```
[COMMON BLOCK]

Image 1 is the scene you just made. Redraw it EXACTLY identical — same canvas 1448×1086, same position, same lines — with only these removed, and the wall, floor and railing continued behind them as if they were never there: the rocking chair, the bush at the left, the agave, and the window curtain (the window keeps its bars and light-blue glass). Nothing else changes. No other object added.
```

**3. Carrito (render C, con ruedas):**

```
[COMMON BLOCK]

FORMAT: landscape 3:2 (for example 1200×800 px), PNG, TRANSPARENT background with real alpha. The car alone, centred, about 85% of the width. No ground, no street, only a flat apricot #F2A97E shadow shape under the car.

SUBJECT: a small, boxy, plain hatchback from the early 1990s, generic, no real make or model. Seen in 3/4 view from slightly above, front pointing to the RIGHT, the same camera angle as the attached house (house-fondo-day.png).
- Three-door hatchback, flat short hood, squared body, big windows with thin pillars, small rectangular headlights, a thin grille with NO emblem, grey-looking plastic bumpers drawn in light blue #DBE5F1, a rubber side strip in ink, a thin rod antenna, small mirrors.
- Body in indigo #304DB5 (the large indigo mass); windows in light blue #DBE5F1 with no reflections; headlights off, in off-white #F6F1E7; rear light in apricot #F2A97E, off.
- Two visible wheels: small, with plain flat hubcaps in off-white, tyres in ink #252B3A.
- Blank licence plate area: a plain light-blue rectangle, no characters.
- A worn, well-kept neighbourhood car: one small dent on the rear bumper is fine. No roof rack, no stickers, no text.
```

**4. Carrito sin ruedas (render D), para recortar las ruedas por diferencia:**

```
[COMMON BLOCK]

Image 1 is the car you just made. Redraw it EXACTLY identical — same canvas, same position, same lines — with the two wheels removed and the wheel arches left empty, showing the transparent background through them. Nothing else changes.
```

**5. Carrito de noche con luces (render E; solo las luces se usan, por opacidad):**

```
[COMMON BLOCK, ignore "day version only"]

Image 1 is the car. Redraw it EXACTLY identical, only with the headlights ON (flat apricot #F2A97E lens with a short soft beam shape of peach #F8DCC8 ahead of the car) and the rear brake light ON (flat apricot). Nothing else changes.
```

**6. Yigüirro (dos renders):**

```
[COMMON BLOCK]

FORMAT: square 1:1 (for example 800×800 px), PNG, TRANSPARENT background. The bird alone, centred, about 70% of the width. No branch, no ground, no shadow.

SUBJECT: a small plain thrush (the clay-coloured thrush of Costa Rica), standing, in profile facing LEFT, drawn with few big shapes: body in peach #F8DCC8, head and back in apricot #F2A97E, eye and beak in ink #252B3A, legs in ink. Wings folded.
[second message] Same bird, same size and position, with the wings spread upward in flight, body unchanged.
```

**7. Bici del panadero (dos renders) y 8. Zaguate (uno):**

```
[COMMON BLOCK]
FORMAT: landscape 3:2, PNG, TRANSPARENT background, subject alone, centred, about 85% of the width, flat apricot shadow under it.

7. SUBJECT: an old sturdy bicycle, in 3/4 view from slightly above, pointing RIGHT, with a big front basket and a covered bread box on the back rack, no rider. Frame in indigo #304DB5 (large indigo mass), basket in apricot #F2A97E, box in off-white #F6F1E7 with a light-blue lid, wheels in ink with off-white rims. No text on the box.
[second message] Same bicycle, EXACTLY identical, with the two wheels removed and the forks left empty.

8. SUBJECT: a medium-sized mixed-breed street dog, friendly, standing in profile walking LEFT, in 3/4 view from slightly above. Body in peach #F8DCC8 with one big apricot #F2A97E patch, collar in indigo #304DB5, eye and nose in ink. No leash, no text.
```

**9. Nube y 10. Puerta abierta:**

```
9. [COMMON BLOCK] FORMAT: landscape 2:1, PNG, TRANSPARENT background, no shadow. SUBJECT: one simple flat cloud, off-white #F6F1E7 fill with the ink outline, three soft bumps on top, flat base. Nothing else.

10. [COMMON BLOCK] Image 1 is the scene with pieces (render A). Redraw it EXACTLY identical, only with the front door OPEN inward about 70 degrees, showing a plain flat peach #F8DCC8 interior and a warm apricot #F2A97E light shape on the floor of the corridor. Nothing else changes.
```

**11. Ventana apagada (para recortar la luz de la ventana por diferencia)** [agregado tras la revisión; no probado: depende de cómo venga la ventana en el render A]. Ojo: en `house-fondo-day.png` la ventana grande tiene un tinte durazno que puede ser la cortina; si es así, el 11 puede salir igual que el 2 [I] [corregido tras la segunda revisión]:

```
11. [COMMON BLOCK] Image 1 is the scene with pieces (render A). Redraw it EXACTLY identical, only with the window light OFF: window glass flat light blue #DBE5F1, no warm apricot glow inside. Nothing else changes.
```

## 6. Guion cuadro por cuadro

**Escena:** la casa con calle y cielo, 340×255 px a 390, tema de día o de noche según la app. Tiempos en segundos desde que la bienvenida se pinta. Duraciones con `ease-in-out` salvo donde dice.

**Primera vez (instalación nueva, `onbStep===0`, sin la marca de llegada en los datos de la app):** [corregido tras la segunda revisión]

| t | Qué pasa | Cómo |
|---|---|---|
| 0,0 | La escena aparece con el carro **fuera** del lienzo por la izquierda. Mecedora, arbusto y agave ya se mueven. De noche, la ventana está apagada. | translate del carro a −25 % del ancho |
| 0,4 | El carro entra por la izquierda y recorre la calle hacia la derecha. Las ruedas giran (una vuelta cada 0,6 s). | translateX de −25 % a +12 % del ancho en 2,6 s, `ease-out`; rotate en cada rueda |
| 3,0 | Se detiene frente a la casa, a la derecha de la puerta, sin salir del lienzo. De noche, la luz de freno se enciende 0,4 s y los faros se apagan en 0,5 s. | opacity de las luces |
| 3,3 | De noche, la ventana se enciende (fundido de 0,8 s). De día, la cortina se mueve una vez. | opacity de la luz; skewX de la cortina |
| 4,0–∞ | Arranca el programador de eventos: espera 6–10 s y elige al azar entre pájaro, cortina o luz (chicos) y bici o zaguate (grandes), con las reglas de la sección 2. Nube en movimiento continuo desde t = 0. | reloj con `setTimeout`/`TimelineView`; sin repetir el anterior; máximo 5 capas |
| al tocar «Empezar» | La puerta se abre (0,4 s). Aparece el logo 01, la «h» con la puerta (0,3 s). Si Wilmer elige el acercamiento (pregunta 5), la escena se acerca a la puerta mientras tanto (≤ 0,6 s). Después, la vista se desliza al paso siguiente como hoy. [corregido tras la revisión: faltaba el logo] | se cambia la zona de la puerta por la pieza «puerta abierta» con fundido corto; el logo es el SVG que ya usa la app, por opacidad; el acercamiento, `transform` sobre la imagen aprobada; el deslizamiento ya existe |

**Las siguientes veces** (recargar durante la bienvenida, volver atrás) [corregido tras la revisión: ~~«Datos de ejemplo», «borrar todo»~~ salen de esta lista; «Datos de ejemplo» no vuelve a la bienvenida y «borrar todo» la empieza de cero]: el carro ya está parqueado desde t = 0; el loop arranca a los 2 s. ~~La marca `house.arrived` se guarda en `sessionStorage` al terminar la llegada~~ La marca se guarda en los datos de la app **al empezar** la llegada, así no se repite ni al recargar, ni al cerrar y abrir, ni al tocar el tema a mitad [corregido tras la segunda revisión]. La regla de CLAUDE.md dice: «Tocar el tema o recargar nunca saca al usuario de la bienvenida» [V repo] (~~«ni la reinicia»~~ no está en CLAUDE.md).

**Por qué la marca va así (lo encontró la revisión):**
- `sessionStorage` se borra al cerrar la app: el carro volvería a llegar en cada apertura en frío mientras la persona siga en la bienvenida. Por eso la marca va en los datos de la app, y hay que revisarla contra `reset`, `loadDemo`, `restoreFromFile` y `syncJoin` (ESTADO 7b, 5 oct).
- Si se toca el tema a mitad de la llegada, la bienvenida se dibuja de nuevo y el carro arrancaría otra vez desde la izquierda. Por eso se guarda al empezar la llegada, no al terminarla.

**Con «reducir movimiento»:** un solo cuadro, el carro parqueado, nube quieta, de noche la ventana encendida; sin programador; «Empezar» cambia la puerta y el logo ~~por fundido de 0,3 s~~ sin animación. Igual que hoy: la regla global `*{transition:none!important;animation:none!important}` ya apaga todo, también las transiciones [V repo] [corregido tras la revisión]; el programador tiene que leer `matchMedia('(prefers-reduced-motion: reduce)')` y no arrancar.

**Pausas:** si la pestaña o la app pasan a segundo plano, el navegador o el sistema pausan la base; el programador cancela el evento pendiente y vuelve a esperar 6–10 s al regresar. Si hay una hoja abierta encima (no pasa en la bienvenida hoy), igual.

**A 320 y 360 px:** la escena escala entera (es una sola caja 4:3); el carro mide ~1/5 del ancho de la caja. A 320 la caja es más angosta que la pantalla por los márgenes: unos 55 px de carro [I, sin medir; las notas decían 1/6] [corregido tras la revisión: decía «64 px a 320», con el ancho de la pantalla]. Se lee, pero hay que medirlo. Comprobar en maqueta antes de pedir el arte (regla del repo: nada fuera de pantalla a 390, 360 y 320).

## Lo que no se sabe

- **WCAG 2.2.2 quedó fuera por decisión de Wilmer (8 oct).**
- La popularidad real del Tercel en Costa Rica [NV]; no hay fuente tica.
- CPU y batería en un iPhone viejo o un Android barato con 5 capas en movimiento [NV]; nada se midió en teléfono.
- Si ChatGPT entrega el render «sin piezas» idéntico al «con piezas» en una escena nueva (en la v7.40 costó dos descartes) [NV]; y si el carro sale en la perspectiva de la casa [NV].
- Si la escena viva cambia algo de lo que la gente hace (tocar «Empezar», completar la primera pregunta): ningún estudio [NV, igual que F1].
- Cómo recibe un tico sin carro una bienvenida con carro propio [NV]: prueba con 5 personas.
- Cuántos hogares ticos tienen carro: no se buscó el dato del INEC (la ENAHO lo pregunta [I]); la señal de clase se apoya en Tico Times [R] [corregido tras la segunda revisión].
- El sonido del barrio (panadero, gas) solo tiene una fuente tica cerrada (Revista Herencia, UCR) [R]; la escena no lleva sonido, así que no bloquea.

## Fuentes, evaluadas

| Fuente | Quién, qué vende, edad | Uso | Marca |
|---|---|---|---|
| [Apple HIG, Motion](https://developer.apple.com/design/human-interface-guidelines/motion) y [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) | Apple; documentación de plataforma; vigente | Movimiento con propósito; qué hacer con Reduce Motion | [V] (JSON de la API de documentación) |
| [Apple, TimelineView](https://developer.apple.com/documentation/swiftui/timelineview); [accessibilityReduceMotion](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducemotion) | Apple; referencia | Nativo iOS | [V] |
| [MDN, Page Visibility API](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API) | Mozilla; documentación neutral | Pausa en segundo plano | [V] |
| [WebKit, Responsive Design for Motion](https://webkit.org/blog/7551/responsive-design-for-motion/) | Apple/WebKit, James Craig, 2017; técnico, viejo pero vigente | Historia y propósito de `prefers-reduced-motion` | [V] |
| [Android, Settings.Global](https://developer.android.com/reference/android/provider/Settings.Global); [ayuda «Remove animations»](https://support.google.com/accessibility/android/answer/11183305) | Google; referencia y ayuda oficial | Reducir movimiento en Android | [V] |
| [Android, Compose animation](https://developer.android.com/develop/ui/compose/animation/introduction) | Google | `InfiniteTransition` | [V] |
| [Rive, Transitions](https://rive.app/docs/editor/state-machine/transitions); [Best Practices](https://rive.app/docs/getting-started/best-practices) | Rive, **vende el editor**; su runtime es MIT; documentación técnica, no marketing | Randomize Exit; pausa del runtime | [V] (leídas con curl; la parte de «negligible» es afirmación del vendedor) |
| [El Observador, flota de 16 años](https://observador.cr/vehiculos-revisados-en-costa-rica-tienen-antiguedad-de-16-anos-en-promedio/) | Diario tico, 2020, datos de Riteve 2019 | Edad de la flota | [V] |
| [El Observador, OCF 18 %→47 %](https://observador.cr/aumenta-del-18-al-47-la-poblacion-que-tiene-creditos-para-vehiculo-dice-encuesta-de-endeudamiento/); [Delfino, OCF 2025](https://delfino.cr/2025/10/aunque-los-costarricenses-comprometen-en-promedio-menos-dinero-para-el-pago-de-deudas-el-nivel-de-endeudamiento-es-alto-para-buena-parte-de-la-poblacion) | Diarios ticos, oct 2025; la OCF es privada, de la Asociación Bancaria | Crédito de vehículo | [V\*] titular, [R] cuerpo |
| [El Financiero, Enfiho del INEC](https://www.elfinancierocr.com/economia-y-politica/la-mitad-de-los-hogares-de-costa-rica-tiene-deudas/RYNK2RUVZ5CTTP2V626WGTU5J4/story/) | Diario tico de negocios; datos del INEC | Deudas por vehículo e ingresos | [V] |
| [La Nación, marcas más vendidas 2023](https://www.nacion.com/economia/indicadores/cuales-son-las-marcas-de-vehiculos-mas-vendidas-en/YW6UPJXWRVH5DPUGTH7WCCBPQM/story/) | Diario tico | Toyota lidera | [V] |
| [Wikipedia, Toyota Tercel](https://en.wikipedia.org/wiki/Toyota_Tercel) | Secundaria, colaborativa | Rasgos de la L40 | [V] de la página, secundaria |
| [puraautos](https://puraautos.com/model-year/1991.Toyota.Tercel) | Clasificados; vende anuncios | Que aún se venden Tercel | [R], no mide popularidad |
| [Tico Times, pulpería](https://ticotimes.net/2023/06/19/costa-rica-expat-living-the-pulperia) | Medio en inglés **para extranjeros**: mirada de afuera | Pulpería; muchos sin carro | [R] |
| Revista Herencia, UCR, 2017 (host cerrado) | Académica tica | Panadero y bici | [R] |
| [Godot forum](https://forum.godotengine.org/t/idle-animations-in-no-particular-order/130450) y otros foros de juegos | Desarrolladores; no venden | Cómo variar un loop | [R] |
| [Wikipedia, Idle animation](https://en.wikipedia.org/wiki/Idle_animation) | Secundaria | Historia | [R] |
| [OutNow, reseña de Animal Crossing](https://outnow.ch/en/Games/2020/AnimalCrossing-NewHorizons/Review/) | Reseña | Reloj real | [R] |
| [Inclusive Android Apps](https://buttondown.com/inclusive-android-apps/archive/inclusive-android-apps-8-the-problem-of-animations/) | Blog personal de accesibilidad | Compose 1.2 | [R] |
| F1, F5, F7, SINTESIS (7 oct) y `casa_v740.py`, spec 6e9 H | Repo | Todo lo de la v7.40, pesos, prompts | [V repo] |

**Hosts bloqueados (CONNECT 403; no se rodeó ninguno):** `www.w3.org`, `alistapart.com`, `dev.to`, `docs.hutonggames.com`, `archivo.revistas.ucr.ac.cr`, `www.nintendo.com`, `altosodyssey.com`, `ticotimes.net` y `forum.godotengine.org` (estos dos los halló la revisión; el informe los citó por el resumen del buscador, [R]). Sin captchas. No se guardaron imágenes de terceros.

## Cómo llegué aquí

- **Qué supuse.** Que la bienvenida sigue siendo una sola caja 4:3 de 340 px y que «Empezar» no puede bajar (de F5, medido por su escéptico, no por mí). Que ChatGPT puede repetir el truco «con y sin piezas» en una escena nueva: en la v7.40 costó dos descartes, y no lo probé. Que un carro aislado no necesita registro al píxel: es inferencia, no prueba. Que la escena se verá sobre todo una vez: lo dice el flujo del repo, pero Wilmer puede querer reusarla.
- **Qué pesé más.** Lo que Wilmer dijo con sus palabras: loop que siempre corre, renovar, carrito genérico. Después, las reglas del repo (regla 8, 320/360/390, día y noche). Después, la evidencia: Apple sobre movimiento con propósito, los números ticos de carros y deudas, la práctica de los juegos para variar un loop.
- **Dónde dudo.** En el 92–95 % de la casa: puede que Wilmer prefiera no encoger nada. En la señal de clase del carro: es una lectura mía apoyada en un medio para extranjeros. En los pesos: son por analogía con piezas existentes, no medidos. En los tiempos del guion: no hay estudio; son los rangos que usan los juegos.
- **Sesgos.** Los ejemplos de escenas vivas que pude citar son de EE. UU., Japón y Europa (Apple, Nintendo, foros en inglés); no hallé ninguno latinoamericano. «Lo tico» lo leí en parte desde afuera (Tico Times) y desde el Valle Central (F5 ya lo advirtió); por eso dejé fuera el aguacero y los cerros, y mantuve lo que vale en todo el país. Tengo sesgo por lo barato y lo que ya existe (la v7.40): si Wilmer quiere algo más grande que «la casa con calle», esta recomendación se queda corta y C completa merece una maqueta aparte. La búsqueda del Tercel pudo fallar por términos: los recuerdos viven en grupos de Facebook que no abro.
