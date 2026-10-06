# Escéptico · D4, interfaz de apps de Latinoamérica

Fecha: 2026-10-06. Reviso `D4-sudamerica.md` tal como está hoy. No cambié el original.
Marcas: [V] fuente primaria que leí yo hoy · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.
Bajé de nuevo, yo mismo, las 15 fichas de App Store, 16 fichas de Play (cada app en su país y en Colombia), 3 páginas de Nequi y 4 de Mercado Pago. Copias en `scratchpad/escD4/`.
**Límite:** se me acabó el cupo de búsquedas web (200 de 200). No pude revisar ninguno de los datos [R] de D4; quedan como «no pude verificar».

## En corto (lo más grave primero)

1. **«Nadie en la región arma un plan para pagar la deuda» es falso.** En Google Play hay **Desdeuda: Salir de deudas**, en español: «tu plan para salir de deudas», bola de nieve, avalancha, «Tu orden», días de pago, sin cuenta, «Todo se guarda en tu teléfono», respaldo en archivo. Primera versión: **2 oct 2026**, «0+» descargas. Y **QuitaAí** (Brasil, 50+ descargas): deudas mes a mes, sin cuenta ni servidor, logros a los 3, 6 y 12 meses. [V fichas de Play]. Son chicas y nuevas, pero la frase «Homecoming no tiene competencia en la región» no aguanta. Lo de las horas sigue sin aparecer [I].
2. **Lo de Yape y el punto decimal: «el mismo problema que Homecoming arregló en v7.50» es falso.** Ninguno de los 14 arreglos de v7.50 (spec, nota v7.50) toca el teclado. El teclado decimal es el **spec 6l M**: decidido el 2 oct y sin construir. En la copia v7.55 todavía hay **9 campos con `inputmode="numeric"`** [V]. Según el spec, en iPhone eso no muestra ni coma ni punto. No comprobado en iPhone.
3. **La idea 1 de D4 (un «candado» para el ahorro, como el Colchón de Nequi) choca con el spec y con la investigación del 28 de setiembre.** El spec 6e9 B dice «Usar el ahorro no es fallar: para eso está», con base en Sussman y O'Brien 2016 [V spec, líneas 380 y 511]. `2026-09-28/6-apps-y-precios.md` (línea 221) ya descartó el Colchón: «Una traba para anotar una salida iría contra eso» [V]. D4 no lo menciona. Además, Homecoming no guarda plata: el candado solo trabaría una anotación [I].
4. **«La queja más fuerte en todas: no poder volver a entrar después de cambiar de teléfono (DaviPlata, Nu MX, Ualá, Yape, Nequi) [V]»: no sale de las fuentes.** No está en las reseñas que guardó D4 (`scratchpad/d4/`) ni en las que bajé yo. Solo Ualá tiene quejas de no poder entrar (una de 2019) y respuestas que mandan a «recuperarmicuenta» [V]. Nequi: se cierra al abrir. Yape: «no responde». Ninguna habla de cambiar de teléfono. Es [NV] y empuja una recomendación sobre el respaldo.
5. **Las notas de Play de D4 son las de Colombia** (`gl=CO`), también para apps de Argentina, Perú y Brasil, y la tabla no lo dice. En su país: **Mercado Pago 4,8 en AR y 4,9 en MX** (D4: 4,4), **Ualá 4,7 en AR** (D4: 4,5), **Yape 4,4 en PE** (D4: 4,5), **Mobills 4,2 en BR** (D4: 3,9), **Organizze 4,6 en BR** (D4: 4,2) [V]. El número de reseñas es el mismo en todos los países.
6. **Reseñas viejas usadas como de hoy, casi siempre sin fecha.** Ualá «Pocos pasos» es de **oct 2017** y sostiene dos notas de 4. Organizze «Ótima interface!», **set 2017**. DaviPlata «facilidad de uso», **nov 2019**. Mobills «tudo te induz a ter uma conta paga», **ago 2021**. Nu CO «demoradita», **abr 2021**, y sostiene el 2 de primer uso. Organizze y los decimales, **abr 2022** [V fechas en las fichas].
7. **Inferencias marcadas [V].** Que el «Disponible» de Nequi va «arriba como bolsillo principal» no lo dice la página (sí dice que Bolsillos, Colchón y Metas se buscan en «Servicios»). «Pasar, Meter, Sacar Plata» se presenta como cita y está armada con pedazos. La ficha de Mercado Pago en Argentina no es «español neutro»: es la de México (MSI, Meli+) [V].
8. **La tabla de puntajes pone números sin prueba arriba, o con prueba [R] o [NV].** Nubank BR saca 5 en modo oscuro con solo [R] y 4 en Caixinhas con [NV]. Le pone 2 de accesibilidad a quien no llenó la etiqueta, después de decir que eso «no prueba» nada. Y Nubank BR, Nu MX y Nu CO son **la misma app** (id814456780 en App Store, com.nu.production en Play) [V]: 5 contra 2 en modo oscuro es dudoso [I].
9. **Se le pasó lo del 28 de setiembre.** «Caixinhas» en Brasil ya está ahí como [P] (2-metodos H17, 6-apps H10). En México Mercado Pago las llama «Apartados» (6-apps H9, [P]). Y D4 contradice sin decirlo dos citas del informe viejo, que están escritas en voseo: «ponele nombre y definí…» (Nequi) y «Creá Cajitas» (Nu). Las originales van con tú: «Ponle nombre a tu Bolsillo y define…» y «Crea Cajitas…» [V]. **El que está mal es el informe viejo**, no D4.
10. **Lo que sí aguanta:** las 11 calificaciones de App Store; las etiquetas de accesibilidad (solo Mercado Pago declara); casi todas las citas textuales de las fichas, de Nequi y de Mercado Pago; las reseñas de Play, con sus votos de «útil» (±2); la página `/reservas` que no existe; Fintonic sin ficha en México. En la copia v7.55: «Te quedan…», sin «ocultar montos» y con `prefers-color-scheme` [V].

## Tabla: afirmación por afirmación

| # | Afirmación de D4 | Veredicto | Evidencia |
|---|---|---|---|
| 1 | Calificaciones App Store: Nu MX 4,7 (158 k), BR 4,8 (1,6 M); Mercado Pago AR 4,8 (1,4 M); Ualá AR 4,7 (83 k); Nequi 4,8 (1,4 M); Yape 4,7 (164 k); DaviPlata 4,8 (415 k); Rappi MX 4,6 (588 k); Mobills 4,7 (169 k); Organizze 4,6 (46 k); Fintonic ES 4,3 | confirmada | Bajé las fichas hoy; todas calzan [V]. |
| 2 | Play CO de Nu 4,6 (5,9 M); Nequi 4,8; DaviPlata 4,4 | confirmada | Play `gl=CO` [V]. |
| 3 | Play de Mercado Pago 4,4, Ualá 4,5, Yape 4,5, Mobills 3,9, Organizze 4,2 | **refutada como nota de la app** | Son las de Colombia. En su país: MP AR 4,8 · MX 4,9; Ualá AR 4,7; Yape PE 4,4; Mobills BR 4,2 (293 k); Organizze BR 4,6 (57,1 k) [V]. Solo la tabla de fuentes menciona `gl=CO`. |
| 4 | Fintonic MX da 404 → «no parece estar en México» [I] | confirmada | 404 en MX, CL y CO; fintonic.com no enlaza a México [V]. |
| 5 | Solo Mercado Pago declara accesibilidad (VoiceOver, Control por voz, «Diferenciación no sólo con color»); las otras nueve «aún no ha indicado» | confirmada | Texto exacto en las 10 fichas (Fintonic y las de Brasil con otra redacción) [V]. |
| 6 | Mercado Pago: WCAG 2.2, «que todavía cumplimos de modo parcial en algunas pantallas», VoiceOver y TalkBack | confirmada | mercadopago.com.ar/accesibilidad [V]. |
| 7 | Nu: «tú tienes el control…», «asteriscos, las letras pequeñas», «Estados de cuenta claros…», «notificaciones… en tiempo real», «libera tu línea de crédito», «difiere a meses», «Crea Cajitas…» | confirmada | Ficha de Nu (igual en MX, CO y AR) [V]. |
| 8 | Nu CO: «Úsala con frecuencia…», «Tu dinero crece… Cajitas», «Tu dinero disponible 24/7» | confirmada | Misma ficha, sección «PARA COLOMBIA» [V]. |
| 9 | Nu CO: lista de espera («inscríbete…», notas 8.0.x) y reseña «demoradita» → primer uso 2 | **floja / vieja** | La línea sale en las notas 8.0.3–8.0.9 (jul–ago 2026) y **ya no** en 8.0.10–8.0.13 (set–oct 2026). La reseña es del **29/04/2021**. La ficha vende la cuenta de ahorros y los CDT sin hablar de espera [V]. Si hay lista hoy: [NV]. |
| 10 | Nubank BR: «você tem uma experiência transparente, simples e justa» | confirmada | Ficha BR [V]. |
| 11 | Nubank no tiene app de banca para personas en Argentina; «volvió en 2026» con un centro técnico [R] | no pude verificar | Sin búsquedas. Ojo: la app de Nu **sí está** en la App Store argentina (603 calificaciones, puesto 121 en Finanzas, ficha «Disponible en México, Colombia, Brasil, Estados Unidos y muchos otros países») [V]. Qué ofrece allá: [NV]. |
| 12 | Mercado Pago AR con vos: «Comprá hoy y pagá en hasta 12 cuotas», «Volvé al inicio y seguí navegando» | confirmada | /cuenta y la página de error [V]. |
| 13 | Ficha de Mercado Pago «en español neutro»: «Descarga la app y transforma tu vida financiera» | cita confirmada, **etiqueta refutada** | La cita está. Pero la ficha que muestra la tienda argentina es la de México: «18 MSI», «Meli+», «sin anualidad» [V]. Ya lo decía 6-apps (fuente 10). |
| 14 | La ficha de Mercado Pago «pasa de 600 palabras» | **refutada (detalle)** | ≈583 palabras [V conteo]. |
| 15 | Ualá AR con vos: «comprá dólar oficial/MEP…», «escribinos…», «Recordá que nunca te vamos a pedir tus contraseñas» | confirmada | Ficha y respuesta en Play AR [V]. Matiz: la misma ficha mezcla («Si eres extranjer@, puedes…» en los requisitos de Argentina). |
| 16 | Ualá MX/CO: «llévate tu Mastercard», «tu plata no descansa»; Ualá MX «Reserva a plazo» | confirmada | Ficha [V]. |
| 17 | Ualá AR: «tasa plus» si cumplís «metas de consumo» [R] | sube a [V] con otra cita | La ficha dice «Cuenta remunerada: más usás la app, más rinden tus pesos» [V]. Lo de «tasa plus» sigue [R]. |
| 18 | Nequi: «pa' todo», «recargar el cel», «¡se le tiene!», «¡muuucho más!», «Bienvenid@» | confirmada | Ficha [V]. |
| 19 | Nequi: «¡Pilas con dar papaya!» | confirmada | Portada de nequi.com.co [V]. |
| 20 | Nequi «Billetera de Bancolombia» | matiz | La ficha dice «Nequi S.A. Compañía de Financiamiento - Empresa del Grupo Cibest» [V]. |
| 21 | Nequi: pasos numerados («Entra a la app, presiona el signo "$"…», «Elige si tu plata saldrá del "Disponible" o "Bolsillos"») | confirmada | nequi.com.co/personas/usa-tu-plata [V]. |
| 22 | Nequi: «Disponible» **arriba, como bolsillo principal** [V] | **refutada como [V]** | La página no dice «arriba» ni «principal». Sí dice que Bolsillos, Colchón y Metas se buscan en «Servicios» [V]. La posición es [I]. Afecta el punto 1 del resumen y el 4 de jerarquía de la tabla. |
| 23 | Nequi: Bolsillos hasta 10 («para el bus, para los almuerzos…»), Colchón («protección extra para evitar tentaciones», tiempo, alguien de confianza, cultura general), Metas (nombre, fecha, descuento automático) | confirmada | Misma página [V]. |
| 24 | Nequi Créditos: «Tasa de interés fija», «abonos a capital», «seguro de vida obligatorio», «Entre más pagues, recargues…», banner de preaprobado | confirmada | /personas/creditos: «desde un banner si tienes un preaprobado» [V]. |
| 25 | Yape: «yapeando», «18 millones de yaperos», «Pedir un crédito… al toque, sin trámites» | confirmada | Ficha PE [V]. |
| 26 | Yape: el saldo detrás de «Mostrar saldo» [R] | no pude verificar | No está en la ficha; sin búsquedas. |
| 27 | Yape: reseña de 2022, sin punto para céntimos | confirmada | 15/05/2022 [V]. |
| 28 | «Es el mismo problema que Homecoming arregló en v7.50» | **refutada** | La lista de v7.50 (a1–a14) no lo trae. El teclado es el spec 6l M («pasa a teclado decimal»), decidido y sin construir. La copia v7.55 tiene 9 `inputmode="numeric"` y 6 `decimal` [V]. Lo que Homecoming sí hace desde antes es leer «1500,5» con `num()` [V spec]. Qué tecla sale en el iPhone: no comprobado en iPhone. |
| 29 | DaviPlata: «Pasar, Recibir o Sacar Plata», «Mete Plata… por PSE», «pa' todo el mundo», PPT, apuestas en la Tienda Virtual, bolsillos | confirmada | Ficha CO [V]. |
| 30 | Resumen: DaviPlata «Pasar, Meter, Sacar Plata» [V] | **refutada como cita** | La frase no existe así; se armó con dos líneas [V]. |
| 31 | Rappi: «Rappi Bank & Rappi Card: Tarjeta de crédito sin costo anual…»; RappiCard no tiene app aparte | cita confirmada; lo segundo, a medias | Ficha MX [V]. Con el desarrollador Rappi solo está la app de Rappi en MX (en CO, también «Rappi Apuestas») [V]. Si otra empresa publica una app de RappiCard: [NV]. |
| 32 | Mobills: «modo escuro», «metas personalizadas», «dashboard personalizado», vendedor Toro Investimentos | confirmada | Ficha BR [V]. |
| 33 | Mobills: «errores ortográficos… pésima traducción» (Play, ene 2026); anuncios cada 5 registros | confirmada | 28 ene 2026 y otra reseña en Play CO [V]. |
| 34 | Mobills: «tudo te induz a ter uma conta paga» | confirmada, **vieja** | 03/08/2021 [V]; D4 no da la fecha. |
| 35 | Organizze: «lançamentos futuros… previsões de saldo»; soporte «comuníquese…» con usted y tú mezclados | confirmada | Ficha y respuesta del 13 abr 2022 («¡Nos alegra que lo estés disfrutando! Agradecemos sus sugerencias…») [V]. |
| 36 | Organizze: «Ótima interface!»; decimales que se corren | confirmadas, **viejas** | 20/09/2017 y 06/04/2022 [V]. |
| 37 | Fintonic: «gana dinero cobrando a las entidades…», «préstamos… pre-aprobados» | confirmada | Ficha ES [V]. |
| 38 | Reseñas de Play: Nequi «muchos pasos para retirar» (may 2025, 610); Mercado Pago «cambio de color es horrible» (616) y «se veía mejor el azul» (945); «te descuentan como 18» (974) | confirmadas | Hoy marcan 612, 616, 945 y 975 [V]. Las del color son de mayo y julio de 2025. Que la de «18» sea de México es [I]. |
| 39 | Nu CO: «carga muy rápido…» y «modo oscuro elegante…» (set 2026); «la app es intuitiva…» | confirmadas | 5 y 14 set 2026 [V]. |
| 40 | Modo oscuro: Nubank BR desde abr 2023 [R]; en Nu MX y CO «la gente lo sigue pidiendo» | lo primero no pude verificar; lo segundo, **exagerado** | Hay una reseña de Colombia de 2026 y una de México de **2020** [V]. Brasil, México y Colombia usan la misma app [V]. Que en MX y CO no esté: [I]. |
| 41 | Ualá «Pocos pasos, explicados…» (2017) → claridad 4 y primer uso 4 | cita confirmada, **evidencia vieja** | 02/10/2017 [V]. Nueve años no sirven para la interfaz de hoy [I]. |
| 42 | Nequi «No sirve para menores de edad»; «se registra con cédula» | cita confirmada; lo de la cédula es [I] | 08/02/2024; la reseña pide «la tarjeta de identidad» [V]. |
| 43 | «Las quejas más fuertes en todas son no poder volver a entrar después de cambiar de teléfono» (5 apps) [V] y el patrón 7 «Es la queja más dura en todas» | **refutada como [V]** | No sale en ninguna de las reseñas guardadas por D4 ni en las mías [V búsqueda en los textos]. Solo Ualá: una de 2019 («se me cerró la cuenta») y respuestas que mandan a recuperarmicuenta@ [V]. |
| 44 | Mercado Pago `/reservas` da «Esta página no existe» | confirmada | Hoy: «La página que buscás ya no existe» [V]. Es una dirección adivinada: que no exista no dice nada del nombre en la app [I]. |
| 45 | «Ninguna muestra la deuda en tiempo de trabajo ni arma un plan… Ahí Homecoming no tiene competencia en la región» y «Nadie en la región…» | **refutada en lo del plan** | Desdeuda (Play; ficha en español y en inglés; bola de nieve, avalancha, «Libera pagos», «Tu orden»; sin cuenta; datos en el teléfono; respaldo en archivo; Pro de un solo pago; 2 oct 2026; 0+ descargas). QuitaAí (Brasil; sin cuenta ni servidor; logros 3, 6 y 12 meses; 3 ago 2026; 50+). QueroQuitar (Brasil, negociar deudas, 4,8 con 4,22 k). Y los planificadores en inglés (p. ej. Debt Payoff Planner) salen al buscar «salir de deudas» en Play MX, CO, BR y AR [V]. Deuda en horas: no la vi en la región [I]. |
| 46 | Homecoming: «Te quedan {amount}», «Te quedan {free} al mes para todo lo demás», «Te quedan hasta el {payday}» | confirmada | Copia v7.55 [V]. |
| 47 | Homecoming no tiene «ocultar montos» [I] | confirmada | No hay nada así en la copia v7.55 [V]. |
| 48 | Homecoming tiene claro y oscuro «desde siempre» (`prefers-color-scheme`) | confirmada para v7.55 | 2 usos en la copia [V]. «Desde siempre»: el git local empieza el 2 oct 2026; no lo pude comprobar más atrás. |
| 49 | Hosts: `http2.mlstatic.com`, `cdn.prod.website-files.com` e `itunes.apple.com` «sin conexión» | **refutada (detalle)** | Las tres dan 403 del proxy («CONNECT tunnel failed, response 403») [V]. Las demás bloqueadas que probé, igual. |
| 50 | `www.mercadopago.com.ar` da 403 con curl y responde con agente de navegador; «es el sitio, no el proxy» | confirmada | curl normal: HTTP 403 después de conectar; con agente de Safari, 200 [V]. |
| 51 | Reglas: sin imágenes de D4, español con voseo, sin textos de finerd | confirmada | No hay archivos de D4 en `imagenes/` (`ls -l`). No vi tú del autor fuera de citas. finerd no aparece. Quedan «banner» y «cashback» sueltos [V]. |

## Lo que faltó

- **Buscar fuera de las 10 apps grandes antes de decir «nadie».** Una búsqueda en Play («salir de deudas», «sair das dívidas», «bola de nieve») encuentra Desdeuda y QuitaAí. Desdeuda se parece mucho a la idea de Homecoming (plan por día de pago, bola de nieve y avalancha, sin cuenta, respaldo en archivo) y salió hace 4 días. Wilmer lo tiene que saber.
- **Revisar el spec y el 28 de setiembre antes de proponer.** El candado ya estaba descartado (6e9 B, 6-apps línea 221). Caixinhas y «Apartados» ya estaban como [P].
- **Decir que las citas en voseo de `2026-09-28/6-apps-y-precios.md` (H8 Nequi, H10 Nu) no son textuales.** Las originales van con tú. Hay que corregir el informe viejo.
- **Fecha en cada reseña** y no usar reseñas de 2017–2021 para notas de interfaz de 2026.
- **País de la nota de Play** (`gl=`), igual que se le pidió a D3.
- **Que el patrón «cambiar de teléfono» tenga su cita**, o bajarlo a [NV].
- **Medir el texto de la ficha** antes de dar un número.
- La tabla final necesita una regla: sin prueba arriba, va «—». Y con prueba [R] o [NV], la nota lleva esa marca.

## Correcciones concretas

Cada línea dice el texto de D4 entre comillas y por qué cambiarlo.

1. Sección 9, último punto. Donde dice «- **Ninguna muestra la deuda en tiempo de trabajo** ni arma un plan para salir de ella [I, por lo que leí]. Ahí Homecoming no tiene competencia en la región.» → «- **Ninguna de estas diez** muestra la deuda en tiempo de trabajo ni arma un plan para salir de ella [I, por lo que leí]. Fuera de ellas sí hay planes: Desdeuda (Google Play, en español, bola de nieve y avalancha, sin cuenta; primera versión 2 oct 2026, 0+ descargas) y QuitaAí (Brasil, 50+ descargas) [V fichas de Play]. Deuda en horas no vi ninguna [I].»
2. «Qué significa para Homecoming». Donde dice «**Nadie en la región muestra la deuda en horas ni arma un plan para pagarla** [I].» → «**No vi a nadie en la región que muestre la deuda en horas** [I]. Planes para pagar deudas sí hay, chicos y nuevos (Desdeuda, QuitaAí) [V].»
3. Sección 6. Donde dice «Es el mismo problema que Homecoming arregló en v7.50.» → «En Homecoming sigue pendiente: el spec 6l M pasa los campos de monto a teclado decimal (decidido el 2 oct, sin construir en v7.55: quedan 9 campos `numeric`). No comprobado en iPhone.»
4. Sección 8. Donde dice «- Las quejas más fuertes en todas son **no poder volver a entrar** después de cambiar de teléfono (DaviPlata, Nu MX, Ualá, Yape, Nequi) [V].» → «- En Ualá hay quejas de no poder volver a entrar (una reseña de 2019 y respuestas de soporte que mandan a recuperar la cuenta) [V]. Que sea la queja más fuerte en todas, y que venga de cambiar de teléfono: [NV].» Y en «Lo que la gente latina ya espera», donde dice «7. **Que no se pierda la cuenta al cambiar de teléfono.** Es la queja más dura en todas.» → «7. **Que no se pierda la cuenta.** Solo lo vi en Ualá [V]; como patrón de la región, [NV].»
5. «Ideas para proponer», punto 1. Donde dice «1. Un «candado» opcional para el ahorro de emergencia, al estilo del Colchón de Nequi: «¿Seguro? Esto era para emergencias» o esperar un día antes de sacar.» → «1. (Descartada antes) Un candado para el ahorro choca con el spec 6e9 B («Usar el ahorro no es fallar: para eso está», Sussman y O'Brien 2016) y con `2026-09-28/6-apps-y-precios.md`, que ya lo descartó. Homecoming no guarda la plata: un candado solo trabaría la anotación.»
6. Tabla «Las apps», poner el país a cada nota de Play:
   - Mercado Pago: «Play 4,4 (14,6 M)» → «Play AR 4,8 · MX 4,9 · CO 4,4 (14,6 M)».
   - Ualá: «Play 4,5 (794 k)» → «Play AR 4,7 (794 k)».
   - Yape: «Play 4,5 (775 k)» → «Play PE 4,4 (777 k)».
   - Mobills: «Play 3,9 (288 k)» → «Play BR 4,2 (293 k)».
   - Organizze: «Play 4,2 (56,5 k)» → «Play BR 4,6 (57,1 k)».
   - Debajo de la tabla, agregar: «La nota de Play cambia según el país; el número de reseñas no.»
7. Resumen, punto 1. Donde dice «Nequi la llama «Disponible» y la pone como bolsillo principal, separado de «Bolsillos» [V].» → «Nequi llama «Disponible» a la plata libre, aparte de «Bolsillos» [V]; que vaya arriba como número principal es [I].» Sección 3, donde dice «- **Nequi**: «Disponible» arriba como bolsillo principal; Bolsillos, Colchón y Metas se buscan en «Servicios» [V].» → «- **Nequi**: Bolsillos, Colchón y Metas se buscan en «Servicios» [V]; que el «Disponible» vaya arriba es [I], la página no lo dice.»
8. Resumen, punto 5. Donde dice «DaviPlata «Pasar, Meter, Sacar Plata» [V].» → «DaviPlata «Pasar, Recibir o Sacar Plata» y «Mete Plata» [V].»
9. Tabla de tono, fila «Mercado Pago (ficha general)». Donde dice «[V] App Store AR (ficha en español neutro)» → «[V] App Store AR (la ficha es la de México: MSI, Meli+)».
10. Sección 2. Donde dice «La de Mercado Pago pasa de 600 palabras [V].» → «La de Mercado Pago tiene unas 580 palabras [V].»
11. Ponerle fecha a las reseñas viejas:
    - Sección 12: ««Pocos pasos, explicados» (Ualá)» → «(Ualá, 2017)».
    - Sección 12: ««Excelente por su facilidad de uso» (DaviPlata)» → «(DaviPlata, 2019)».
    - Sección 12: ««Ótima interface!» (Organizze)» → «(Organizze, 2017)».
    - Sección 12: «(Mobills: «tudo te induz a ter uma conta paga»)» → «(Mobills, 2021: …)».
    - Sección 12: «decimales que se corren al escribir montos (Organizze)» → «(Organizze, 2022)».
    - Sección 8: «Reseña: «Hace tiempo me inscribí y nada. Está demoradita» [V].» → «Reseña de abril de 2021: … [V]. La línea de la lista de espera sale en las notas 8.0.3 a 8.0.9 (julio y agosto de 2026) y ya no en 8.0.10 a 8.0.13 [V]. Si hoy hay lista: [NV].»
12. Sección 7. Donde dice «En Nu México y Colombia la gente lo sigue pidiendo (reseña de septiembre 2026) [V].» (resumen, punto 7) → «En Colombia lo pide una reseña de setiembre de 2026; en México, una de 2020 [V]. Brasil, México y Colombia usan la misma app (id814456780; com.nu.production), así que la diferencia de modo oscuro entre países es [I].»
13. Tabla final:
    - Nubank BR, columna «Oscuro»: «5» → «5 [R]».
    - Nubank BR, columna «Cajitas»: «4 Caixinhas [NV]» → «— (Caixinhas [P] en 2026-09-28)».
    - Las 9 apps sin etiqueta, columna «Accesib.»: «2» → «—».
    - Nu MX/CO, columna «Primer uso»: «2 (lista de espera)» → «— (lista de espera vieja; [NV] hoy)».
    - Ualá, columna «Claridad»: «4 («pocos pasos»)» → «4 («pocos pasos», 2017)». Y su «Primer uso»: «4» → «— (solo una reseña de 2017)».
    - Fintonic, columnas «Tono local» y «Reseñas UI»: «3» → «—». No hay prueba arriba.
14. Sección 11, fila de Ualá AR. Donde dice «Sí hay cuenta remunerada y «tasa plus» si cumplís «metas de consumo» | [R]» → agregar «[V] ficha: «Cuenta remunerada: más usás la app, más rinden tus pesos»». En «Lo que no copiar», punto 4, Ualá pasa de [R] a [V] con esa cita.
15. Tabla «Las apps», Nequi. Donde dice «Billetera de Bancolombia» → «Billetera; compañía de financiamiento del Grupo Cibest (Bancolombia)».
16. Tono, fila «Nubank AR». Al final, agregar: «La app de Nu sí aparece en la App Store argentina (603 calificaciones, puesto 121 en Finanzas) [V]; qué ofrece allá, [NV].»
17. «Hosts bloqueados». Donde dice «→ sin conexión.» (las líneas de mlstatic y website-files, y la de itunes) → «→ 403 del proxy.»
18. «Lo que no sé»:
    - Donde dice «Si «Caixinhas» es el nombre actual en Nubank Brasil (no lo busqué).» → «Caixinhas (Nubank Brasil) sale en `2026-09-28/2-metodos-de-presupuesto.md` H17 y `6-apps-y-precios.md` H10 [P]; no verificado hoy.»
    - Agregar: «En México, Mercado Pago llama «Apartados» a lo que en Argentina eran Reservas (6-apps H9, [P]).»

## Fuentes evaluadas

| # | Fuente | Quién la publica | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|---|
| 1 | Fichas de App Store de Nu (MX, CO, BR, AR), Nequi, Yape, Ualá, Mercado Pago (AR y MX), DaviPlata, Mobills, Organizze, Fintonic (ES; MX, CL y CO dan 404), Rappi MX y la página de desarrollador de Rappi (MX, CO) | Apple, con texto de cada empresa | Venta; las reseñas visibles las elige Apple y muchas son viejas; la etiqueta de accesibilidad es voluntaria | Sí | Sí, con curl, hoy |
| 2 | Fichas de Google Play de Nu, Nequi, Yape, Ualá, Mercado Pago, DaviPlata, Mobills, Organizze con `gl` de cada país y de CO | Google, con texto de cada empresa | La nota cambia por país; Google elige las reseñas «útiles» que muestra | Sí | Sí, hoy |
| 3 | Búsquedas de Play («salir de deudas», «pagar deudas bola de nieve», «sair das dívidas», en MX, CO, BR y AR) y fichas de Desdeuda, QuitaAí, QueroQuitar y Saldar | Google y los desarrolladores | El orden lo pone Google. Desdeuda tiene 0+ descargas y QuitaAí 50+: existen, pero casi nadie las usa | Sí | Sí, hoy |
| 4 | nequi.com.co (portada, /personas/usa-tu-plata, /personas/creditos) | Nequi | Propia; vende crédito | Sí | Sí, hoy |
| 5 | mercadopago.com.ar (portada, /cuenta, /accesibilidad, /reservas) | MercadoLibre | Propia; la de accesibilidad es imagen de marca | Sí | Sí, con agente de Safari (curl normal: 403) |
| 6 | Copia de la app v7.55 (`scratchpad/copia/app/index.html`, sin la línea WEBP) | Homecoming | Ninguno | Sí | Sí |
| 7 | `docs/HOMECOMING-v7-SPEC.md` (nota v7.50; 6e9 B, líneas 380 y 511; 6l M) y `docs/ESTADO.md` | Homecoming | Ninguno; es la fuente de verdad | Sí | Sí (solo lectura) |
| 8 | `docs/investigacion/2026-09-28/6-apps-y-precios.md`, `2-metodos-de-presupuesto.md`, `3-enganche.md` | Equipo anterior (agentes) | Mismo equipo; citas en voseo que no son textuales | No (secundaria propia) | Sí |
| 9 | Archivos que bajó D4 (`scratchpad/d4/`) | El agente de D4 | Los usé para buscar de dónde salía cada dato, no como prueba | — | Sí |
| 10 | `escepticos/D3-europa-intl.md` | Otro escéptico | Me dio la pista de la nota de Play por país; la comprobé aparte | No | Sí |
| 11 | Todo lo [R] de D4 (Tecnoblog, TechTudo, prensa de Nu, Comunidad Nu, La Nación, iProUP, Infobae, Figma, Medium) | Medios y empresas | — | No | **No**: sin cupo de búsqueda y hosts bloqueados |

## Hosts bloqueados

Probé cada uno hoy. Todos dan «CONNECT tunnel failed, response 403» (proxy):
- `is1-ssl.mzstatic.com`, `play-lh.googleusercontent.com`, `http2.mlstatic.com`, `cdn.prod.website-files.com`, `itunes.apple.com`.
- `nu.com.mx`, `nu.com.co`, `nubank.com.br`, `blog.nubank.com.br`.
- `www.yape.com.pe`, `www.daviplata.com`, `www.mobills.com.br`, `www.organizze.com.br`, `www.rappicard.mx`, `www.uala.com.ar`.
- `www.iproup.com`, `www.lanacion.com.ar`, `tecnoblog.net`, `www.infobae.com`, `www.mercadopago.com.mx`.

Además:
- `www.mercadopago.com.ar` responde, pero con curl normal da HTTP 403: es el sitio, no el proxy.
- La búsqueda web no está bloqueada, pero se me acabó el cupo (200 de 200).

## Lo que no sé

- Nada de lo [R] de D4: los colores de Nubank, el modo oscuro desde 2023, Nu Sans, NuDS, la Cajita Turbo, las Reservas (15 millones, 6 de cada 10), el saldo oculto de Yape, Nubank en Argentina.
- Si Nu México y Colombia tienen modo oscuro hoy. Es la misma app que en Brasil, pero puede estar apagado por país.
- Si Nu Colombia tiene lista de espera hoy.
- Si RappiCard tiene una app publicada por otra empresa.
- Si Desdeuda y QuitaAí funcionan como dicen. Solo leí sus fichas; no las instalé.
- La tecla decimal que muestra el iPhone en los campos de Homecoming: no comprobado en iPhone.
- Cómo se ven y se mueven estas apps por dentro: no comprobado en iPhone.

## Cómo llegué aquí

- **Supuestos:** que una ficha bajada hoy dice lo mismo que ayer (solo cambiaron votos y conteos, ±2 o ±5 k); que la nota de Play con `gl` del país de la app es la que importa; que Wilmer decide con lo que dice «nadie», «todas» y «ya está arreglado», y por eso revisé eso primero.
- **Qué pesé más:** lo que se puede romper con una fuente primaria. Las citas casi todas aguantaron. Lo que cayó son las frases que generalizan («nadie», «la más fuerte en todas», «el mismo problema que arreglamos») y las notas armadas con reseñas viejas.
- **Dudas:**
  - Desdeuda tiene 0+ descargas: refuta la frase, pero no es competencia real todavía.
  - Puede que D4 haya visto en algún resumen del buscador lo de «cambiar de teléfono». Yo no lo pude ver.
  - No pude revisar ningún [R] por el cupo de búsqueda.
- **Sesgos:**
  - Como escéptico, busco lo que falla. Puedo haber pesado de más detalles chicos, como las 583 palabras o los hosts «sin conexión»; los puse al final.
  - Conozco el spec. Eso me hizo ver el choque del candado, pero también puede hacerme defender lo que ya está decidido.
- **Skills:** ninguno aplicaba (informe en Markdown pedido por el flujo, sin gráficos ni página). Este escéptico tampoco pasó por `revisor-entrega`: le toca al cierre (tarea 6).
