# D4 · Interfaz de apps de Latinoamérica

Fecha: 2026-10-05. Para Wilmer.

**Ojo con el alcance.** No abrí ninguna de estas apps (no instalamos nada). Lo que hay sale de las fichas de App Store y Google Play (texto, calificaciones, reseñas, etiquetas de accesibilidad), de las páginas de Nequi y Mercado Pago, y de resúmenes del buscador. **No hay imágenes**: los servidores de capturas de las tiendas (`is1-ssl.mzstatic.com`, `play-lh.googleusercontent.com`) y los de imágenes de Mercado Pago y Nequi (`http2.mlstatic.com`, `cdn.prod.website-files.com`) están bloqueados. No rodeé el bloqueo. Por eso los puntajes de la tabla final miden lo que se puede leer, no lo que se ve. La confianza es baja en movimiento y en jerarquía.

Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

---

## Resumen en 8 líneas

*Corregido el 6 oct con el veredicto del escéptico (`escepticos/D4-sudamerica.md`): sí hay apps chicas con plan de deudas en la región (Desdeuda, QuitaAí); el teclado decimal sigue pendiente (6l M); el candado del ahorro ya estaba descartado; notas de Play por país; reseñas viejas fechadas; puntajes sin prueba pasan a «—».*

1. **Todas dicen «disponible» o «te queda»** para la plata que se puede usar. Nequi llama «Disponible» a la plata libre, aparte de «Bolsillos» [V]; que vaya arriba como número principal es [I]. Homecoming ya dice «Te quedan {amount}». Va bien.
2. **Las cajitas con nombre son el patrón de la región**: Nu «Cajitas», Nequi «Bolsillos» (hasta 10) + «Colchón» + «Metas», DaviPlata «bolsillos», Mercado Pago «Reservas» [V/R]. El tarrito de Homecoming encaja en lo que la gente ya conoce.
3. **El Colchón de Nequi es lo más interesante para Homecoming**: un ahorro con «protección extra para evitar tentaciones» (tiempo límite, permiso de alguien de confianza o preguntas de cultura general) [V].
4. **Tono**: tú en México, Colombia y Perú; vos en Argentina (Ualá y Mercado Pago, [V]); você en Brasil. **Nubank no tiene app de banca para personas en Argentina** (solo un centro técnico y Nu Global) [R]. No hay un Nubank con voseo que copiar.
5. **El habla local vende**: Nequi «pa' todo», «¡se le tiene!», «muuucho», «no dar papaya» [V]. DaviPlata «Pasar, Recibir o Sacar Plata» y «Mete Plata» [V]. Yape convirtió la marca en verbo, «yapear» [V].
6. **Accesibilidad declarada en App Store: solo Mercado Pago** (VoiceOver, Control por voz, «diferenciación no sólo con color») [V]. Las otras nueve fichas dicen «aún no ha indicado» [V]. Eso no prueba que no tengan accesibilidad [I].
7. **Modo oscuro**: Nubank Brasil lo tiene desde 2023 [R]. En Colombia lo pide una reseña de setiembre de 2026; en México, una de 2020 [V]. Brasil, México y Colombia usan la misma app (id814456780; com.nu.production), así que la diferencia de modo oscuro entre países es [I]. Mobills sí lo anuncia [V].
8. **Lo que no copiar**: todas venden crédito desde la pantalla principal («al toque», «preaprobado», «al instante»). Fintonic se presenta como app de finanzas y en realidad es un intermediario de préstamos [V].

---

## Las apps

| App | País | Qué es | Calificación (tienda leída) |
|---|---|---|---|
| Nu / Nubank | MX, CO, BR | Banco digital (tarjeta, cuenta, Cajitas) | iOS MX 4,7 (158 k); iOS BR 4,8 (1,6 M); Play CO 4,6 (5,9 M) [V] |
| Mercado Pago | AR, MX, BR, CL, UY | Billetera, cuenta que rinde, crédito | iOS AR 4,8 (1,4 M); Play AR 4,8 · MX 4,9 · CO 4,4 (14,6 M) [V] |
| Ualá | AR, MX, CO | Cuenta, tarjeta, inversiones, préstamos | iOS AR 4,7 (83 k); Play AR 4,7 (794 k) [V] |
| Nequi | CO | Billetera; compañía de financiamiento del Grupo Cibest (Bancolombia) | iOS CO 4,8 (1,4 M); Play 4,8 (4,09 M) [V] |
| Yape | PE | Billetera del BCP (pagos por celular y QR) | iOS PE 4,7 (164 k); Play PE 4,4 (777 k) [V] |
| DaviPlata | CO | Billetera de Davivienda | iOS CO 4,8 (415 k); Play 4,4 (1,13 M) [V] |
| RappiCard | MX, CO | Tarjeta **dentro** de la app de comida Rappi; no tiene app aparte | Rappi iOS MX 4,6 (588 k) [V] |
| Mobills | BR (también en español) | Presupuesto y gastos | iOS BR 4,7 (169 k); Play BR 4,2 (293 k) [V] |
| Organizze | BR (también en español) | Presupuesto y gastos | iOS BR 4,6 (46 k); Play BR 4,6 (57,1 k) [V] |
| Fintonic | ES (¿MX?) | Agrega cuentas y vende préstamos | iOS ES 4,3 (26 k) [V]. La ficha mexicana `apps.apple.com/mx/app/fintonic/id672220319` dio 404 [V] → no parece estar en la App Store de México [I] |

La nota de Play cambia según el país; el número de reseñas no.

RappiCard queda casi fuera: es una línea dentro de una app de comida («Rappi Bank & Rappi Card: Tarjeta de crédito sin costo anual, con cashback y atención 24/7») [V]. No tiene interfaz propia que comparar.

---

## Criterio por criterio (con ejemplo concreto)

### 1. Claridad
- **Nequi** explica cada función en 3 o 4 pasos numerados con el nombre exacto del botón: «Entra a la app, presiona el signo "$" y la opción "Envía"… Elige si tu plata saldrá del "Disponible" o "Bolsillos"» [V, nequi.com.co/personas/usa-tu-plata].
- **Nubank BR** pone colores fijos por estado de la tarjeta: «Limite disponível» en verde, «Fatura atual» en azul, «Fatura fechada» en rojo, «Próximas faturas» en naranja [R, Tecnoblog vía buscador]. El color dice qué es cada número sin leer.
- **DaviPlata** usa verbos de la calle como nombres de menú: «Pasar, Recibir o Sacar Plata», «Mete Plata desde cuentas… por PSE» [V, App Store CO].
- **Nu** promete en su ficha «Estados de cuenta claros y fáciles de entender» y habla contra «los asteriscos, las letras pequeñas» [V]. Es promesa de marca, no una medición.

### 2. Cantidad de texto
- Las fichas de tienda son largas en todas. La de Mercado Pago tiene unas 580 palabras [V]. No dicen cuánto texto tiene la app por dentro.
- **Yape** quitó cosas de la pantalla de inicio: el saldo está tras «Mostrar saldo» y los movimientos tras «Mostrar movimientos» [R, Infobae y El Popular, 2024–2025].
- Reseña de Nequi (Play, mayo 2025, 610 «útil»): «ahora hay muchos pasos para retirar, solo debería preguntar por qué medio y darte el código» [V]. Quejarse de pasos de más es lo que más se repite [I].

### 3. Jerarquía
- **Nequi**: Bolsillos, Colchón y Metas se buscan en «Servicios» [V]; que el «Disponible» vaya arriba es [I], la página no lo dice. Lo de todos los días va arriba y el resto se busca.
- **Nubank**: en la pestaña de la tarjeta, «Meus limites» justo debajo de la factura actual [R, TechTudo vía buscador].
- **Mercado Pago** cambió el color de la marca en 2025. Reseñas de Play: «El cambio de color es horrible, que sea igual o similar a la app de Mercado Libre… confunde y hace que uno no sepa a simple vista en qué app está parado» (616 «útil») y «se veía mejor el azul» (945 «útil») [V]. **Lección**: el color es parte de cómo la gente se ubica. Cambiarlo cuesta.
- Mobills deja que cada persona arme su pantalla de inicio («dashboard personalizado») [V]. Es lo contrario de la simpleza de Homecoming.

### 4. Movimiento
- No pude ver animaciones (sin capturas ni videos). **[NV] para todas.**
- La única pista es una reseña de Nu Colombia: «carga muy rápido y navegar entre los menús es fluido» (Play, septiembre 2026) [V]. **No comprobado en iPhone.**

### 5. Tono (tú, vos, usted)

| App | Trato | Ejemplo textual | Marca |
|---|---|---|---|
| Nu MX/CO | tú | «Con nuestros productos tú tienes el control de tu tiempo y tu dinero» | [V] App Store |
| Nubank BR | você | «você tem uma experiência transparente, simples e justa» | [V] |
| Nubank AR | — | No tiene app de banca para personas en Argentina. Volvió en 2026 con un centro técnico en Buenos Aires y anuncia Nu Global (dólares) | [R] iProUP, The Digital Banker |
| Mercado Pago AR | **vos** | «Comprá hoy y pagá en hasta 12 cuotas», «Volvé al inicio y seguí navegando» | [V] mercadopago.com.ar |
| Mercado Pago (ficha general) | tú | «Descarga la app y transforma tu vida financiera» | [V] App Store AR (la ficha es la de México: MSI, Meli+) |
| Ualá AR | **vos** | «comprá dólar oficial/MEP o podés invertir tu plata»; respuesta de soporte: «escribinos… Recordá que nunca te vamos a pedir tus contraseñas» | [V] App Store y Play |
| Ualá MX/CO | tú | «llévate tu Mastercard», «tu plata no descansa» | [V] |
| Nequi | tú + jerga colombiana | «pa' todo», «recargar el cel», «¡se le tiene!», «¡muuucho más!», «Bienvenid@», «¡Pilas con dar papaya!» | [V] |
| DaviPlata | tú + «Plata» con mayúscula | «¡DaviPlata es pa' todo el mundo!» | [V] |
| Yape | tú + marca hecha verbo | «¡Haz más fácil tu vida yapeando!», «18 millones de yaperos», «Pedir un crédito… al toque» | [V] |
| Organizze (en español) | usted y tú mezclados | soporte: «comuníquese con nuestro servicio»; reseñas en español piden decimales mejor | [V] Play |
| Mobills (en español) | — | Reseña: «Hay errores ortográficos debido a la pésima traducción que hicieron con el español» | [V] Play, enero 2026 |

**Lo que sale de acá** [I]: las apps grandes escriben en el habla de cada país, no en español neutro. Mercado Pago y Ualá cambian a vos solo en Argentina. Las de presupuesto brasileñas traducidas al español se ganan quejas por la traducción. Para Homecoming, el voseo tico es una ventaja y no hay que neutralizarlo.

### 6. Accesibilidad
- **Mercado Pago** es la única de las 10 fichas que declara funciones en App Store: «VoiceOver», «Control por voz» y «Diferenciación no sólo con color: usa figuras o texto, como complemento o sustituto del color» [V]. Su página de accesibilidad dice que trabaja con WCAG 2.2, «que todavía cumplimos de modo parcial en algunas pantallas», y que prueba con VoiceOver para iPhone y TalkBack [V, mercadopago.com.ar/accesibilidad]. Admitir lo que falta da confianza [I].
- Nu, Ualá, Yape, DaviPlata, Rappi, Mobills, Organizze y Fintonic: «El desarrollador aún no ha indicado cuáles funciones de accesibilidad admite esta app» [V]. Nequi tampoco aparece con etiquetas [V].
- Nubank dice que su sistema de diseño (NuDS) trae la accesibilidad «como requisito obligatorio» y en 2026 lanzó una letra propia, Nu Sans, pensada para leerse mejor [R, Figma y blogs]. Hay un análisis independiente con TalkBack que encontró fallas en la sección «Descubra mais» [R, Medium].
- Yape (reseña de 2022): en el teclado de montos no aparecía el punto para los céntimos, solo la coma [V]. En Homecoming sigue pendiente: el spec 6l M pasa los campos de monto a teclado decimal (decidido el 2 oct, sin construir en v7.55: quedan 9 campos `numeric`). No comprobado en iPhone.

### 7. Modo oscuro
- **Nubank BR**: desde abril de 2023, en Perfil → Configurar → Aparência. Sigue al teléfono o se fija en claro u oscuro [R, sala de prensa de Nu vía buscador].
- **Nu MX/CO**: hay un hilo en Comunidad Nu México que lo pide [R]. Una reseña de Play Colombia de septiembre de 2026 pide «un modo oscuro elegante… no solo cambiar blanco por negro» [V]. En 2020 una reseña mexicana pedía «que esté 100 % en español y dark mode» [V]. Con eso pienso que en México y Colombia no lo hay o no se encuentra [I, NV].
- **Mobills**: «Experimente também o modo escuro» [V].
- Mercado Pago, Ualá, Nequi, Yape, DaviPlata: [NV]. Solo encontré videos de TikTok (bloqueado).
- Homecoming tiene claro y oscuro desde siempre (`prefers-color-scheme` en la copia v7.55) [V]. Eso está por encima de varias de estas apps.

### 8. Primer uso
- **Nu**: lista de espera en Colombia («inscríbete a la lista de espera», notas de versión 8.0.x) [V]. Reseña de abril de 2021: «Hace tiempo me inscribí y nada. Está demoradita» [V]. La línea de la lista de espera sale en las notas 8.0.3 a 8.0.9 (julio y agosto de 2026) y ya no en 8.0.10 a 8.0.13 [V]. Si hoy hay lista: [NV].
- **Ualá** (reseña de 2017): «Pocos pasos, explicados con el más mínimo detalle» [V].
- **Nequi**: se registra con cédula. Reseña: «No sirve para menores de edad» [V].
- **DaviPlata**: «¡DaviPlata es pa' todo el mundo!»; acepta cédula de extranjería y PPT [V].
- En Ualá hay quejas de no poder volver a entrar (una reseña de 2019 y respuestas de soporte que mandan a recuperar la cuenta) [V]. Que sea la queja más fuerte en todas, y que venga de cambiar de teléfono: [NV]. Para Homecoming, que no tiene cuentas, esto es a favor. Pero el respaldo y «Ya uso Homecoming en otro teléfono» tienen que ser a prueba de esto [I].

### 9. Cómo hablan de la deuda y del crédito
- **Nubank BR**: «fatura» (factura del mes), «fatura fechada», «próximas faturas», «Meus limites», «limite disponível» [R]. Habla de la tarjeta como límite que se usa, no como deuda.
- **Nu MX**: «Adelanta pagos de mensualidades sin penalizaciones y libera tu línea de crédito», «Paga a tu ritmo y difiere a meses con una tasa de interés fija» [V]. «Libera tu línea» presenta pagar como volver a tener crédito, no como quedar libre de deuda [I].
- **Nu CO**: «Úsala con frecuencia y paga puntualmente para crear un buen historial crediticio» [V]. Empuja a usar la tarjeta.
- **Nequi Créditos**: dice claro «Tasa de interés fija», «abonos a capital», «reducción del plazo o del valor de las cuotas» y que exige «seguro de vida obligatorio» [V]. Pero también: «Entre más pagues, recargues y uses menos efectivo… más chance tienes de acceder a tu crédito» [V].
- **Yape**: «Pedir un crédito para lo que necesites al toque, sin trámites» [V].
- **Fintonic**: «Fintonic gana dinero cobrando a las entidades… cuando eliges contratar un préstamo»; «descubre en minutos qué préstamos tienes ya pre-aprobados» [V].
- **Reseña de Mercado Pago MX** (Play, 974 «útil»): «utilizas por ejemplo 10 mil y te descuentan como 18 de tu línea de crédito» [V]. La gente no entiende el número que baja del límite.
- **Ninguna de estas diez** muestra la deuda en tiempo de trabajo ni arma un plan para salir de ella [I, por lo que leí]. Fuera de ellas sí hay planes: Desdeuda (Google Play, en español, bola de nieve y avalancha, sin cuenta; primera versión 2 oct 2026, 0+ descargas) y QuitaAí (Brasil, 50+ descargas) [V fichas de Play]. Deuda en horas no vi ninguna [I].

### 10. «Cuánto te queda» o «disponible»
- Nequi: «Disponible» es el nombre del saldo libre, frente a Bolsillos y Metas [V].
- Nubank: «Limite disponível» en verde [R].
- Nu CO: «Tu dinero disponible 24/7, sin condiciones» [V].
- Mercado Pago: «Tu dinero está siempre disponible para usar cuando quieras» [V].
- Organizze: «visualizar lançamentos futuros e acompanhar previsões de saldo» [V]. Es lo más parecido a «Te quedan hasta el {payday}» de Homecoming.
- **Ninguna de las billeteras resta lo básico** para decir cuánto queda de verdad [I]. Muestran saldo, no lo que queda después de lo que ya está comprometido. El «Te quedan {free} al mes para todo lo demás» de Homecoming hace otra cosa.

### 11. Cajitas de ahorro

| App | Nombre | Cómo funciona | Marca |
|---|---|---|---|
| Nu MX | Cajitas, Cajita Turbo | «Crea Cajitas para separar tu dinero y cumplir tus metas». La Turbo rinde más, con tope de $25 000 y si usás la tarjeta una vez al mes | [V] ficha; [R] Turbo |
| Nu CO | Cajitas de ahorro | «Tu dinero crece todos los días en las Cajitas de ahorro»; CDT dentro de Cajitas | [V] |
| Nequi | **Bolsillos** | «Organiza tu plata, separa tus gastos». Hasta 10, con el nombre que quieras: «para el bus, para los almuerzos, para comprar un libro» | [V] |
| Nequi | **Colchón** | «Guarda esa plata que quieres ahorrar e incluso ponle protección extra para evitar tentaciones»: tiempo límite, «pedirle a alguien de confianza que te dé permiso», o preguntas de cultura general | [V] |
| Nequi | **Metas** | Nombre + fecha + si querés que se descuente solo del Disponible | [V] |
| DaviPlata | bolsillos | «Ahorra en bolsillos con la frecuencia y cantidad que tú decidas» | [V] |
| Mercado Pago | **Reservas** | Nombre, monto y objetivo. Programadas, o «Reservas en gastos» (aparta un monto cada vez que pagás con QR o te llega plata). Más de 15 millones creadas; 6 de cada 10 las usan para gastos del día a día | [R] La Nación, iProUP |
| Ualá AR | — | No encontré «metas» de ahorro. Sí hay cuenta remunerada y «tasa plus» si cumplís «metas de consumo» | [R]; [V] ficha: «Cuenta remunerada: más usás la app, más rinden tus pesos» |
| Ualá MX | Reserva a plazo | «aparta tu dinero desde $10… y recibe ganancias fijas en la fecha que tú elijas» | [V] |
| Mobills | metas | «você cria metas personalizadas» | [V] |

**Lectura** [I]: la gente de la región ya entiende «apartar plata con un nombre». Los nombres que funcionan son cosas de la casa: bolsillo, colchón, cajita, tarrito. **Ojo**: en la ficha de Mercado Pago, «Reservas» no sale; en la web argentina la página `/reservas` da «Esta página no existe» [V]. No puedo confirmar el nombre actual en la app [NV].

### 12. Qué dicen las reseñas de la interfaz
- A favor: «la app es intuitiva, el servicio transparente» (Nu CO, 2026) [V]; «Pocos pasos, explicados» (Ualá, 2017) [V]; «Excelente por su facilidad de uso» (DaviPlata, 2019) [V]; «Ótima interface!» (Organizze, 2017) [V].
- En contra:
  - pasos de más para retirar (Nequi) [V];
  - cambio de color que desorienta (Mercado Pago) [V];
  - notificaciones atrasadas o repetidas (Nequi) [V];
  - anuncios cada 5 registros y funciones gratis que se vuelven de pago (Mobills, 2021: «tudo te induz a ter uma conta paga») [V];
  - traducción mala (Mobills) [V];
  - no avisa el límite diario (Yape: «no da aviso a sus usuarios del monto límite a yapear») [V];
  - decimales que se corren al escribir montos (Organizze, 2022) [V].

---

## Tabla final: app × criterio (1 a 5)

Puntajes **de lo que se puede leer**, no de haber usado la app. «—» = sin datos. Cada número lleva su prueba arriba.

| App | Claridad | Poco texto | Jerarquía | Movimiento | Tono local | Accesib. | Oscuro | Primer uso | Habla de deuda | «Disponible» | Cajitas | Reseñas UI |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nu MX/CO | 4 (estados claros, prometido) | 3 | 4 | — | 3 (tú neutro) | — (sin declarar; NuDS [R]) | 2 (lo piden) | — (lista de espera vieja; [NV] hoy) | 2 («libera tu línea») | 4 | 4 Cajitas | 4 |
| Nubank BR | 4 (colores por estado [R]) | 3 | 4 | — | 4 (você cercano) | 3 [R] | 5 [R] | — | 3 (fatura/limite) | 5 | — (Caixinhas [P] en 2026-09-28) | 4 |
| Mercado Pago | 3 | 2 (todo junto) | 2 (color criticado) | — | 5 (vos en AR) | **5** (declarada + WCAG parcial admitido) | — | 3 | 2 (cuotas, préstamo en portada) | 4 | 4 Reservas [R] | 3 |
| Ualá | 4 («pocos pasos», 2017) | 3 | 3 | — | 5 (vos en AR) | — | — | — (solo una reseña de 2017) | 2 (préstamo «al instante») | 3 | 2 | 3 |
| Nequi | **5** (pasos numerados con botón) | 3 | 4 (Disponible arriba [I]) | — | **5** (jerga colombiana) | — | — | 3 | 3 (tasa fija y abonos claros, pero empuja) | **5** | **5** (Bolsillos + Colchón + Metas) | 3 |
| Yape | 4 | 4 (saldo oculto) | 4 | — | 5 («yapear») | — | — | 3 | 1 («crédito al toque») | 3 | — | 3 |
| DaviPlata | 4 (verbos simples) | 3 | 3 | — | 4 | — | — | 4 (acepta PPT) | 3 | 3 | 3 bolsillos | 3 |
| Mobills | 3 | 2 | 2 (pantalla a gusto) | — | 1 en español (traducción) | — | 4 | — | — | 3 | 3 metas | 2 (anuncios) |
| Organizze | 4 | 3 | 3 | — | 2 en español | — | — | — | — | 4 (previsión de saldo) | — | 4 |
| Fintonic | 2 | 2 | — | — | — | — | — | — | **1** (vende préstamos) | — | — | — |

---

## Lo que la gente latina ya espera

Patrones que se repiten en 3 o más apps [I, con la prueba arriba]:

1. **Un número grande de «disponible»** arriba, y el resto aparte (Nequi, Nubank, Nu, Mercado Pago).
2. **Plata apartada con nombre propio** y cara de cosa de la casa: bolsillo, colchón, cajita. Homecoming tiene tarrito y chanchito; eso encaja.
3. **Que la app hable como en su país.** Mercado Pago y Ualá cambian a vos solo en Argentina; Nequi y DaviPlata usan «pa'» y «plata». El voseo tico de Homecoming entra en esto.
4. **Ocultar el saldo con un toque** (Yape «Mostrar saldo» [R]). Lo pide la seguridad de la calle. Homecoming no lo tiene [I]; vale la pena preguntarle a la gente de la beta.
5. **Pasos numerados con el nombre del botón** para explicar (Nequi).
6. **Notificación al toque** cuando entra o sale plata (Nu: «notificaciones de movimientos… en tiempo real» [V]; quejas de Nequi cuando llegan tarde). Homecoming no lee el banco; los recordatorios .ics son otra cosa [I].
7. **Que no se pierda la cuenta.** Solo lo vi en Ualá [V]; como patrón de la región, [NV].

## Lo que no copiar

1. **Crédito en la pantalla principal y con prisa**: «Pedir un crédito… al toque, sin trámites» (Yape), «recibí la plata al instante» (Ualá), «préstamos pre-aprobados» (Fintonic), banner de «preaprobado» en Créditos (Nequi) [V]. Va contra lo que es Homecoming.
2. **«Usá más la tarjeta para tener más crédito»**: «Úsala con frecuencia… para crear un buen historial» (Nu CO), «Entre más pagues, recargues… más chance tienes de acceder a tu crédito» (Nequi) [V].
3. **Pagar presentado como «liberar la línea»** (Nu MX). Homecoming dice lo contrario: pagar es salir de la deuda.
4. **Premios por gastar**: «tasa plus» si cumplís «metas de consumo» (Ualá), Cajita Turbo solo si usás la tarjeta (Nu MX), cashback por suscripción (Mercado Pago) [V Ualá ficha; R el resto].
5. **Apuestas en la tienda**: DaviPlata ofrece «recarga cuentas de casas de apuestas desde nuestra Tienda Virtual» [V].
6. **Lo gratis que después se cobra, y anuncios entre registros** (Mobills) [V].
7. **Una «app de finanzas» que en realidad vive de vender préstamos** (Fintonic lo dice en su ficha) [V]. Si Homecoming algún día cobra, que nunca sea comisión por deuda [I].
8. **Cambiar el color de la marca de golpe** (Mercado Pago) [V].

## Qué significa para Homecoming (corto)

- Lo que ya tiene y la región valora: voseo local, «Te quedan…», tarrito y chanchito, claro y oscuro, sin crédito para vender. **No vi a nadie en la región que muestre la deuda en horas** [I]. Planes para pagar deudas sí hay, chicos y nuevos (Desdeuda, QuitaAí) [V].
- Ideas para proponer (no tocan código; pasan por el spec y por Wilmer):
  1. (Descartada antes) Un candado para el ahorro choca con el spec 6e9 B («Usar el ahorro no es fallar: para eso está», Sussman y O'Brien 2016) y con `2026-09-28/6-apps-y-precios.md`, que ya lo descartó. Homecoming no guarda la plata: un candado solo trabaría la anotación.
  2. «Ocultar montos» con un toque, para abrir la app en el bus.
  3. Colores fijos por estado, como Nubank: lo que debés, lo que te queda, lo pagado. Hay que revisarlo contra los tokens; **no se cambian sin aprobación**.
  4. Declarar la accesibilidad con honestidad, como Mercado Pago («cumplimos de modo parcial») cuando Homecoming tenga ficha o página.

---

## Fuentes evaluadas

| # | Fuente | Quién la publica | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|---|
| 1 | apps.apple.com/mx/app/nu/id814456780 (y /co, /br) | Apple, con texto de Nu | Ficha de venta de Nu. Las reseñas que se ven las elige Apple | Sí (texto de la app y etiquetas) | Sí, con curl |
| 2 | apps.apple.com/co/app/nequi-colombia/id1075378688 | Apple / Nequi | Venta | Sí | Sí |
| 3 | apps.apple.com/pe/app/yape/id1147249919 | Apple / BCP | Venta | Sí | Sí |
| 4 | apps.apple.com/ar/app/ualá/id1279808159 | Apple / Ualá | Venta | Sí | Sí |
| 5 | apps.apple.com/ar/app/mercado-pago-cuenta-digital/id925436649 | Apple / MercadoLibre | Venta; la etiqueta de accesibilidad la declara la empresa | Sí | Sí |
| 6 | apps.apple.com/co/app/daviplata/id1100731780 | Apple / Davivienda | Venta | Sí | Sí |
| 7 | apps.apple.com/br/app/mobills…/id921838244 | Apple / Toro Investimentos | Venta | Sí | Sí |
| 8 | apps.apple.com/br/app/organizze…/id677699286 | Apple / Organizze | Venta | Sí | Sí |
| 9 | apps.apple.com/es/app/fintonic…/id672220319 (la de MX dio 404) | Apple / Fintonic | Venta; dice cómo gana plata | Sí | Sí |
| 10 | apps.apple.com/mx/app/rappi/id984044296 | Apple / Rappi | Venta | Sí | Sí |
| 11 | play.google.com (fichas de Nu, Nequi, Yape, Ualá, Mercado Pago, DaviPlata, Mobills, Organizze; hl=es_419, gl=CO) | Google | Reseñas «más útiles» según Google; la muestra es chica | Sí (reseñas textuales) | Sí |
| 12 | nequi.com.co/personas/usa-tu-plata | Nequi | Propia; describe sus funciones | Sí | Sí |
| 13 | nequi.com.co/personas/creditos | Nequi | Venta de crédito | Sí | Sí |
| 14 | mercadopago.com.ar (portada y /cuenta) | MercadoLibre | Venta | Sí | Sí (con navegador de iPhone como agente; sin eso da 403) |
| 15 | mercadopago.com.ar/accesibilidad | MercadoLibre | Imagen de marca; admite lo que falta | Sí | Sí |
| 16 | Tecnoblog y TechTudo (Nubank: colores, «Meus limites») | Medios técnicos de Brasil | Independientes; notas de 2023 o antes | No | No, solo resumen [R] |
| 17 | Sala de prensa de Nu (modo oscuro 2023) | Nu | Propia | Sí, pero no la abrí | No [R] |
| 18 | Comunidad Nu México («Modo oscuro en la App») | Foro de Nu | Usuarios | Casi primaria | No [R] |
| 19 | La Nación, iProUP, El Cronista (Reservas de Mercado Pago) | Medios argentinos | A veces repiten comunicados de MP | No | No [R] |
| 20 | Infobae, El Popular, La República (Yape: saldo oculto) | Medios peruanos | Independientes | No | No [R] |
| 21 | Vanguardia, Expansión (Cajita Turbo) | Medios mexicanos | Independientes | No | No [R] |
| 22 | iProUP, The Digital Banker, iupana (Nubank en Argentina) | Medios de fintech | Independientes | No | No [R] |
| 23 | Figma (caso NuDS), Medium (análisis con TalkBack), blog sobre Nu Sans | Figma, un autor, un blog | Figma vende su producto; el análisis es de una persona | No | No [R] |

## Hosts bloqueados

- `is1-ssl.mzstatic.com` (capturas de App Store) → 403 del proxy. Por eso no hay imágenes.
- `play-lh.googleusercontent.com` (capturas de Google Play) → 403.
- `http2.mlstatic.com` (imágenes de Mercado Pago), `cdn.prod.website-files.com` (imágenes de Nequi) → 403 del proxy.
- `itunes.apple.com` (búsqueda de apps) → 403 del proxy.
- `nu.com.mx`, `nu.com.co`, `nubank.com.br`, `blog.nu.com.mx`, `building.nu.com`, `international.nubank.com.br`.
- `uala.com.ar`, `yape.com.pe`, `daviplata.com`, `mobills.com.br`, `organizze.com.br`, `rappicard.mx`, `fintonic.mx`.
- `figma.com`, `tecnoblog.net`, `techtudo.com.br`, `lanacion.com.ar`, `iproup.com`.
- `www.mercadopago.com.ar` responde, pero solo con un agente de navegador; con curl normal da 403. No es el proxy, es el sitio.

## Lo que no sé

- Cómo se ven y se mueven las pantallas por dentro: sin capturas, sin videos, sin instalar. **No comprobado en iPhone.**
- Si Mercado Pago, Ualá, Nequi, Yape y DaviPlata tienen modo oscuro.
- Si Nu México y Colombia ya tienen modo oscuro en octubre de 2026 (las reseñas dicen que no; no lo vi).
- El nombre actual de «Reservas» en Mercado Pago (la página web ya no existe).
- Si Ualá Argentina tiene metas de ahorro con nombre.
- Si Fintonic sigue en México (la ficha mexicana da 404; un blog de 2025 lo nombra como app conocida allá).
- Caixinhas (Nubank Brasil) sale en `2026-09-28/2-metodos-de-presupuesto.md` H17 y `6-apps-y-precios.md` H10 [P]; no verificado hoy.
- En México, Mercado Pago llama «Apartados» a lo que en Argentina eran Reservas (6-apps H9, [P]).
- La accesibilidad real de cada app: la etiqueta de App Store es voluntaria y que falte no prueba nada.

## Cómo llegué aquí

- **Supuestos**: que el texto de las fichas y los sitios refleja lo que dice la app por dentro. Es razonable para el tono y para los nombres de funciones, pero débil para la jerarquía y el movimiento. Que las reseñas «más útiles» muestran quejas comunes, aunque las elige el algoritmo de cada tienda.
- **Qué pesé más**: las fuentes primarias que pude leer completas (fichas de las tiendas, Nequi, Mercado Pago) por encima de los resúmenes del buscador. Por eso Nequi y Mercado Pago salen con más detalle y puntajes más firmes. Eso puede ser sesgo de disponibilidad, no mérito.
- **Dudas**: la tabla de puntajes es la parte más débil. Mezcla lo que la app dice de sí misma con lo que dicen las reseñas, y deja en «—» lo que no vi. No la usaría para decidir nada sin capturas.
- **Sesgos**: conozco Homecoming y busqué lo que le sirve (cajitas, «te queda», crédito agresivo para contrastar). Puede que haya dejado de lado cosas buenas de estas apps que Homecoming no quiere hacer. También tiendo a ver con malos ojos la venta de crédito; las citas están textuales para que Wilmer juzgue.
- **No hubo revisión independiente** de este informe dentro de esta tarea. El cierre del flujo (tarea 6) tiene que pasarlo por `revisor-entrega`.
- **Skills**: ninguno aplicaba. Es un informe en Markdown pedido por el flujo, sin gráficos ni página publicada.
