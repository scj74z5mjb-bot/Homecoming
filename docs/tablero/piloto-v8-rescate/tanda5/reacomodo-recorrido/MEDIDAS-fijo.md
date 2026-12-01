## Qué se quita y qué se mueve

| Qué | Antes (v8 de hoy) | Después | Cómo llega la persona |
|---|---|---|---|
| Paso «A cuál le toca primero» (Deudas) | ilumina `#planOrder`. Con el camino puesto eso es solo la frase «Terminás todo en unos N meses.» | ilumina el camino entero (`#view .rc-ruta`: las paradas en orden y la marca con esa frase). Misma frase | igual: «?» de Deudas, paso 2 |
| Paso «Atajo para «Ya pagué»» (Deudas) | «En la lista, deslizá una deuda…» | «Deslizá una deuda…»: ya no hay lista, hay camino. Ilumina lo mismo (`#dList`, las paradas) | igual: «?» de Deudas, paso 3 |
| Paso «Anotar» | no existe | en el recorrido de Hoy, 4.º de 5, antes de «Tu plan está en Deudas». Ilumina «Anotar» en la barra | sale solo con el de Hoy; «?» de Hoy |
| Recorrido del PRO | 4 pasos definidos, 3 salen en el ejemplo: la tarjeta de los grupos, la cajita de Comida, «Cambiar montos» | 1 paso: la fila «Lo básico» de «Tu mes», que abre la pantalla donde quedaron los grupos | los pasos 2 a 4 ya no salen (lista de permitidos de `medir.js`): quedan dentro de la pantalla «Lo básico», donde el recorrido no entra |
| Puntos de la tarjeta | 6 px entre punto y punto | 8 px («todo con su espacio»; ya venía así de la 7.114) | — |
| **Solo en «por paradas»** | | | |
| Recorridos que salen solos | 4: Hoy al terminar Armá tu plan, y Deudas, Tu plata y Progreso la primera vez que se entra a cada una | 1: el viaje, al terminar Armá tu plan. Los de pestaña no salen solos | los de pestaña quedan en el «?» de cada una (1 toque, como hoy) |
| En qué paso va | cuenta «2 de 4» y una fila de puntos | en el viaje, la línea de paradas (la cuenta se le dice al lector de pantalla como nombre del dibujo). En el «?», la tarjeta de hoy. La línea sola es un dibujo sin palabras: la variante por votar le pone al lado el nombre del lugar (ver «Variante por votar») | — |
| «Ver el recorrido otra vez» (Ajustes) | abre el de Hoy | abre el viaje | 2 toques, como hoy |
| Dónde queda la app al terminar | donde estaba (Hoy) | el viaje pasa por las cuatro pestañas y al tocar «Listo» o «Saltar» vuelve a Hoy | — |
| «Tu deuda, en horas de trabajo», «Hasta tu día de pago», «Tu plan», «Tu mes», «Tu lista», el ahorro, «Tu álbum», el atajo | salen solos la primera vez | no están en el viaje | «?» de su pestaña |

## Toques

Los de «verlo todo la primera vez» están en la tabla de arriba («Cuándo sale solo»). Lo demás no cambia y se comprobó con clics reales en `medir.js` y `armar.js`: el «?» de cada pestaña abre su recorrido con 1 toque (antes y después); «Ver el recorrido otra vez» son 2 toques (engranaje y fila), antes y después. La capa no cambia a qué hoja llega ningún botón de ninguna pantalla.

## Texto nuevo propuesto (3 frases, por votar; ninguna está aprobada)

| Clave (maqueta) | Español | Inglés | Dónde sale | Por qué |
|---|---|---|---|---|
| `rec_an_b` | Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. | When you pay or save, log it here. It is on all four screens. | paso «Anotar»: en Hoy («al día» y el «?») y parada 3 del viaje | no existe ninguna frase que explique «Anotar». El título es `an_door` («Anotar»), que ya existe |
| `rec_debts3_b` | Deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada. | Swipe a debt to the left and tap “I paid”. Swiping alone records nothing. | paso 3 de Deudas | es `ct_debts3_b` sin «En la lista,» / “In the list,”: con el camino ya no es cierta |
| `rec_pro_b` | Tus grupos están en «Lo básico». Tocá para verlos y anotar un gasto. | Your groups are in “Essentials”. Tap to see them and log a purchase. | paso único del PRO | `pro_t1_b` habla de «cada cajita con punto de color», que ya no está en Tu plata |

«Por paradas» no necesita ninguna frase más: el viaje usa `rec_an_b` y cinco frases que ya existen. No hay lista aparte «por votar»: son 3 en total.

Frases que siguen siendo ciertas pero conviene que Wil mire: `ct_today4_b` dice «Abajo están las 4 pantallas» (la barra ahora tiene 5 lugares: 4 pantallas y «Anotar»; la frase sigue siendo cierta); `ct_mn1_b` dice «y cuánto es por día» y el paso ilumina la franja, donde no está «Por día» (ya anotado por la rama de construcción en `recorrido.cjs`).

## Hoy y Progreso: qué pasos hay que rehacer cuando Wil vote

Trabajé sobre la v8 de hoy. Con las propuestas que se están armando (`../reacomodo-hoy/ENCARGO.md`, `../reacomodo-progreso/ENCARGO.md`; leídas, no cargadas):

| Paso | Qué ilumina hoy | Con la propuesta ordenada | Con la arriesgada |
|---|---|---|---|
| Hoy 1 «Tu deuda, en horas de trabajo» | `#hoursCard` | sigue (una de las tres filas parejas) | revisar: el bloque pasa a ser una línea de pagos; si la fila de horas sale, el paso se queda sin qué iluminar y la app lo bota en silencio |
| Hoy 2 «Cuando pagués, tocá aquí» | la franja con «Ya pagué» | sigue (la franja queda igual) | sigue |
| Hoy 3 «Hasta tu día de pago» | `#untilCard` | sigue | rehacer: pasa a ser la última parada de la línea del mes |
| Hoy 4 «Anotar» y 5 «Tu plan está en Deudas» | la barra | siguen | siguen |
| Progreso 1 «Tus horas» | `#jarHero` | sigue (la franja queda igual) | sigue |
| Progreso 2 «Tus intereses» | `#intCard` | sigue (cambia de lugar) | revisar dónde queda |
| Progreso 3 «Tu lista» | `#tuLista` | **sale**: el paso y sus dos frases (`ct_prog_tl_t`, `ct_prog_tl_b`) se quitan | revisar |
| Progreso 4 «Tu ahorro de emergencia» | `#fundTop` | **rehacer la frase**: dice «anotalo aquí» y «Agregué» y «Usé» pasan a «Anotar» | revisar |
| Progreso 5 «Tu álbum» | `#stkCard` | sigue | rehacer: los logros pasan a ser paradas |

El viaje de «por paradas» solo depende de dos cosas de esas pestañas, y las dos quedan igual en las cuatro propuestas: la franja de Hoy y la franja de Progreso. «Tus intereses» (segundo paso de la parada 5) es el único que habría que volver a apuntar.

## Defectos que quedan

1. **El recorrido del PRO pierde 3 pasos.** Con los grupos dentro de la pantalla «Lo básico», el recorrido de hoy solo puede señalar la fila que la abre (abrir una hoja cierra el recorrido: `openSheet` llama a `endTour`). Para enseñar «Anotá un gasto», «Cambiá los montos» y «Pegá lo del banco» hace falta que el recorrido pueda correr dentro de una pantalla: es trabajo de la rama de construcción, no de una capa.
2. **A 320 × 568 el camino no cabe en la ventana.** La app corta lo que no cabe sobre la tarjeta (spec 6l G): del camino de 3 deudas se ven 2 paradas (58 % de lo que se ve; la regla de la casa pide 60 %). «Tu mes» ya se corta igual en la v8 de hoy (51 %). Los dos están en la lista `CORTES` de `medir.js`, con su porqué.
3. **Cambiar de pestaña tarda más de 600 ms** (ver «Movimiento»: los tres cambios de pestaña quedan encendidos entre 0,8 y 1,4 s; lo que agrega la capa son unos 450 ms y el resto es el viaje entre pasos que la app ya tiene). **Deudas → Tu plata es el más lento**: al llegar, la app mueve la página 14 px y ese viaje dura 550 ms aunque sea corto. Intenté adelantar la página mientras entra la pestaña y no cambió el tiempo. Se arregla en la app (`tourViaje`), no en la capa.
4. **En el viaje, tocar lo iluminado fuera de Hoy lo deja a medias.** En Hoy, tocar «Ya pagué» abre su hoja y al cerrarla el viaje sigue (medido). En Deudas, Tu plata o Progreso, la app solo retoma si la pestaña es la del recorrido (`tourBack`), y el viaje cuenta como recorrido de Hoy: queda guardado y sigue la próxima vez que se abra la app. Leído en el código; no medido.
5. **Defecto de la capa del camino con el atajo del recorrido** (no es de esta capa): la fila del camino no tiene fondo y, durante la demostración de deslizar, «Ya pagué» se veía debajo del saldo antes de que la fila se corriera. Mi capa lo tapa solo durante la demostración (un recorte atado al reloj de la animación de la app). Con un dedo de verdad arrastrando una fila del camino puede verse lo mismo: no comprobado.
6. **«Al día» hace más largo el recorrido de Hoy**: 5 pasos en vez de 4 (palabras en la tabla). Va contra «poco texto».
7. **La parada 5 del viaje tiene dos pasos** («Tus horas» y «Tus intereses»): la línea no avanza entre uno y otro.
8. La puerta albaricoque de la marca al final de la línea no se midió contra el fondo de la tarjeta (es adorno, igual que la marca del camino); el tallo índigo sí.
9. **El recorrido del PRO, con un solo paso, dice «1 de 1»** y enseña un punto solo (`capturas/al-dia-pro-pro-1-440-dia.png`). Es la tarjeta de la app sin tocar; se ve raro. Quitar la cuenta cuando hay un solo paso es un cambio de la app.
10. **En el paso «Anotar» del viaje la pantalla de atrás es Deudas** y la tarjeta tapa parte del plan (`capturas/paradas-base-viaje-3-440-dia.png`). Lo iluminado (el botón de la barra) queda libre.

## Dudas

- En el viaje la primera parada es «Cuando pagués, tocá aquí» (como pide el encargo). «Tu deuda, en horas de trabajo», que es el gancho, queda en el «?» de Hoy; las horas se enseñan en la parada 5 («Tus horas»). Sin pago pendiente (sin deudas), la parada de Hoy sí es «Tu deuda, en horas de trabajo».
- La parada de Deudas usa la frase que ya existe («A cuál le toca primero»); no dice «camino». Con una sola deuda, ₡0 de más o sin deudas la parada es «Tu plan» (la app tampoco enseña «A cuál le toca primero» en esos casos).
- «Listo» y «Saltar» devuelven a Hoy. La otra opción es quedarse en Progreso.
- «Ver el recorrido otra vez» abre el viaje. El detalle de Hoy queda solo en el «?».
- En el «?» de «por paradas» la tarjeta es la de hoy (cuenta y puntos). Se podría usar la línea también ahí.
- La línea de paradas sin palabras no se probó con personas. Por eso no la recomiendo sola: recomiendo la variante con el nombre del lugar, o dejar la cuenta «2 de 6» a la vista.
- **«Por paradas» quedó a medio camino de un rediseño** (mensaje de Wil del 14 nov, 08:29Z). Lo que sí cambia: de 4 recorridos que salen solos a 1, de 14 pasos a 6, y la tarjeta ya no lleva cuenta ni puntos. Lo que no cambia: sigue siendo una tarjeta que flota con título, texto y dos botones, y la barra de abajo se sigue viendo además de la línea (dos dibujos del mismo orden). Más atrevido, sin construir: **el recorrido vive en la barra**. Los cinco lugares de la barra son las paradas, unidos por la línea del camino; la frase va en una franja delgada pegada encima de la barra, sin tarjeta, y se avanza tocando el lugar que sigue. Necesita que la franja no tape lo iluminado cuando lo iluminado está abajo, y probar con personas que se entiende tocar la barra para seguir.

## No comprobado en

- **iPhone ni Safari**: nada. Todo se midió en Chromium (Playwright).
- El camino real por las pantallas de Armá tu plan: se llamó a lo mismo que la app llama al terminar (`startTour()` con `S.toured` apagado).
- Una recarga de verdad con el recorrido a medias: la capa se inyecta después de cargar; se llamó a lo que la app hace al abrir.
- El lector de pantalla leyendo la línea (VoiceOver, TalkBack).
- Un dedo de verdad: deslizar una fila del camino, tocar fuera de la ventana, «atrás» con el gesto.
- Hoy y Progreso con sus propuestas nuevas (no tienen voto) y la hoja «¿Y si…?» con deslizador (ningún paso entra).
- La 7.114: solo capturas, sin medir.
- Los casos que no son «base» en anchos intermedios (se midieron a 320 y 440).
- El contraste de la tarjeta se midió en «base» a 320 y 440, de día y de noche, pasos 1 y 2.
- **Dos de las seis reglas de comportamiento no se vieron fallar** («atrás a la mitad guarda y retoma» y «el «?» abre el detalle»): el sabotaje de `sale-solo.js` le aplica las reglas a «al día», que también las cumple. Las otras cuatro sí fallaron.
- La variante con el nombre del lugar: solo la matriz corta de `nombre.js` (6 combinaciones); no pasó por `medir.js` ni por `cuadros.js`.
- La línea de paradas con personas: nadie la ha visto. No se sabe si se entiende sola.
