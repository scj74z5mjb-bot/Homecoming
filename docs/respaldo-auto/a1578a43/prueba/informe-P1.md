# Informe P1: Marta (42, Cartago, cobra 15 y 30)

Capturas: `p1-A-00` a `p1-A-11`, `p1-D-00` a `p1-D-08` (en esta misma carpeta). Toques contados con los `.log.json` al final.

Ojo de entrada: el prototipo trae datos de ejemplo con «Salario, el 24», mensual. Marta cobra por quincena. Eso pesa en todo lo que sigue.

## Versión A (pestaña «Tu plata»)

**T1. ¿Cuánto te queda hasta que te paguen?** Sí. 0 toques.
- Buscó primero: la tarjeta grande de Hoy, «Hasta que te paguen ₡41,292».
- En voz alta: «Ah, ahí está, 41 mil. ¿Hasta el 24? Yo no cobro el 24, yo cobro el 15.»
- Tocó «Ver de dónde sale» para ver si era cierto (1 toque). Vio «Del 24 de setiembre al 23 de octubre» y «Salario, el 24, ₡1,450,000». «Eso es todo el mes junto. Yo recibo la mitad el 15.»
- Confusión: el número se entiende, pero no cree que sea *su* número. Lo del 24 la hace dudar.

**T2. Subir comida ₡20,000.** Sí. 3 toques y escribir (Ver de dónde sale → Comida → escribir 270000 → Listo).
- Ya estaba en la hoja, así que fue fácil. El número venía seleccionado y lo reemplazó sin borrar.
- «Listo. Lo cambiamos.» le gustó. Vio «Lo básico» pasar de 800,000 a 820,000 y «Te queda» bajar a ₡21,292. «Ah, me bajó lo que me queda. Tiene sentido.»

**T3. ¿Cuánto a deudas este mes y de dónde sale?** A medias. 0 toques para ver el número, 2 perdidos buscando más.
- Vio «Tus deudas ₡520,000, Sale de tu plan: mínimos ₡435,500 + ₡84,500 más».
- «520 mil. ¿84 mil más de qué? ¿Quién dijo que yo pago 84 más?»
- Tocó «Tus deudas» esperando detalle: no pasó nada (toque perdido). Bajando vio «Por quincena» y tocó: «Eso no está en esta prueba» (toque perdido).
- Supo el número. El «de dónde sale» lo entendió a medias: sabe que viene de «tu plan», no sabe qué plan.

**T4. ¿Cuánto llevás ahorrado para emergencias?** Sí. 2 toques y 1 scroll (Cerrar → Tu plata → bajar).
- Buscó primero en la hoja del mes: «Apartá para imprevistos ₡60,000, Apartado ✓». Casi contesta 60 mil. «¿Eso es lo que tengo? No, eso es lo del mes, creo.»
- En «Tu plata» arriba no aparecía el ahorro; tuvo que bajar. Encontró «Ahorro de emergencia ₡1,800,000, 2.2 meses». «Ah, 1 millón 800. Eso sí.»
- Riesgo real: una Marta apurada contesta ₡60,000.

**T5. Volver a Hoy: ¿qué toca para revisar cuánto gasta en cada cosa?** Sí. 2 toques (Hoy → «Ver de dónde sale»).
- «Aquí, donde dice de dónde sale. Ahí salen casa, comida, transporte.»
- Duda leve: son montos que ella puso, no lo que gastó de verdad. «¿Esto es lo que gasté o lo que dije que iba a gastar?» No lo resuelve.

## Versión D (pestaña «Tu mes»)

**T1.** Sí. 0 toques. Igual que A: «41 mil, hasta el 24… yo cobro el 15.» Misma hoja, misma duda.

**T2.** Sí. 3 toques y escribir, igual que A. Sin problema.

**T3.** Sí. 3 toques (Cerrar → Tu mes → Tus deudas).
- «Tu mes» le sonó a lo que buscaba. La fila «Tus deudas ₡520,000 ›» tiene flecha y abre.
- La hoja dice: «₡520,000 al mes. Sale de tu plan: mínimos ₡435,500 + ₡84,500 más. Para cambiarlo, andá a Deudas y tocá “Cambiar mi pago”.» «Ah, ok, eso lo puse yo en Deudas. Ya entiendo.»
- Problema visual: el botón «Cerrar» es un cuadrote que ocupa media pantalla, vacío. «¿Se trabó? ¿Esto está cargando?» Lo tocó igual.

**T4.** Sí. 0 toques extra: ya estaba en «Tu mes» y la fila dice «Ahorro de emergencia ₡60,000, Apartado ✓ · llevás ₡1,800,000».
- «¿60 mil o 1 millón 800?» Leyó dos veces. Lo grande a la derecha es ₡60,000; lo que lleva está en letra pequeña. Tocó la fila (1 toque) y ahí sí: «₡1,800,000, 2.2 meses de gastos básicos».
- En esa hoja: «1 mes / 2 meses / 3 meses» salen uno debajo del otro, no debajo de la barra; y otra vez el «Cerrar» gigante. Se ve roto.

**T5.** Sí. 2 toques (Hoy → Tu mes; luego «Lo básico ›», 1 más, para ver cada cosa).
- «Tu mes. Dice lo que entra y adónde va.» Fue directo a la pestaña, no a «Ver de dónde sale». Las dos sirven.
- En «Lo básico» ve Casa, Comida, Transporte, Familia y salud con «Tocá una parte para cambiarla». Clarito.

## Conteo de toques (de los logs)

| Tarea | A | D |
|---|---|---|
| T1 | 0 (1 para verificar) | 0 (1 para verificar) |
| T2 | 3 + escribir | 3 + escribir |
| T3 | 0 útiles, 2 perdidos | 3 útiles |
| T4 | 2 + 1 scroll | 0 (1 para confirmar) |
| T5 | 2 | 2 (+1 a Lo básico) |
| Perdidos | 2 («Tus deudas» sin respuesta, «Por quincena») | 0 |

## Quincena: lo que la hizo dudar
- «Hasta el 24», «Salario, el 24», «Del 24 de setiembre al 23 de octubre»: en las dos versiones. Marta piensa en quincenas; un mes entero de un solo golpe no es su realidad. Con sus datos reales diría «hasta el 15», pero el número seguiría siendo del mes o de la quincena? No queda claro.
- «Al mes» en deudas (₡520,000 al mes): se pregunta si lo paga todo de la primera quincena o partido.
- «Por quincena» existe, pero en A está escondido abajo en la hoja y en D en «También». Es justo lo que ella tocaría primero. En esta prueba no funciona.
- «Unos ₡4,000 por semana»: no lo relacionó con nada. Ella no piensa en semanas.

## ¿Cuál prefiere Marta? D.
«La de “Tu mes”. Todo está en una lista y cada cosa se abre. En la otra toqué cosas que no hacían nada y el ahorro estaba hasta abajo.»
- D le contestó T3 y T4 sin buscar. En A tuvo que adivinar y bajar.
- Pero D se ve «a medio hacer» por los botones «Cerrar» gigantes. Si eso sale así al iPhone, pierde confianza.

## 3 problemas más graves por versión

**A**
1. El ahorro total no está a la vista: arriba solo sale «Apartá para imprevistos ₡60,000 ✓». Una persona apurada contesta 60 mil.
2. «Tus deudas» en la hoja del mes no se puede tocar y no explica «₡84,500 más». Toque muerto.
3. «Tu plata» empieza repitiendo la hoja del mes; lo propio de la pestaña (ahorro, gastos del año, aguinaldo) queda debajo del pliegue.

**D**
1. Botón «Cerrar» de alto enorme en las hojas de Tus deudas, Ahorro y Lo básico. Parece error o carga.
2. Fila de ahorro: el número grande es ₡60,000 (del mes) y lo que lleva (₡1,800,000) va en letra chiquita. Confunde cuál es cuál.
3. Hoja del ahorro: «1 mes / 2 meses / 3 meses» apilados en vez de alineados con la barra.

**Las dos**
- Todo gira alrededor de un salario mensual «el 24». Para quien cobra 15 y 30, el «hasta que te paguen» no se siente propio.
- «Lo básico» y cada línea son lo planeado, no lo gastado. Marta no distingue.

## Nota aparte (fuera del personaje)
- Soy un modelo haciendo de Marta. Leo texto perfecto en capturas quietas; una persona real lee en un teléfono, con reflejo, con prisa y con el dedo tapando. Seguramente subestimo los errores de lectura.
- Hice A primero y después D. Aunque traté de «olvidar», ya conocía la hoja del mes y dónde estaba Comida. Eso favorece a D en rapidez. El orden debería alternarse entre probadores.
- Los datos de ejemplo no son de Marta (salario mensual el 24, carro). Mucho de la duda de quincena viene de ahí, no necesariamente del diseño.
- No hay animaciones ni tiempos reales: no sé si el toast «Listo. Lo cambiamos.» se ve lo suficiente, ni si el cuadro gigante de «Cerrar» es del prototipo o sería real.
- Observación técnica (Marta no la vería): después de subir Lo básico a ₡820,000, el ahorro sigue diciendo «Siguiente paso: tres meses, ₡2,400,000» (eso es 3 × 800,000; con 820,000 serían ₡2,460,000). Pasa en A y en D. Puede ser una limitación del prototipo o algo que no se recalcula; vale revisarlo en la app real. Además, «unos ₡4,000 por semana» con ₡21,292 hasta el 24 de octubre (unas 3,5 semanas) no me cuadra a simple vista; no lo verifiqué.
- En A, el toast «Eso no está en esta prueba» se quedó pegado varias capturas, así que no estoy 100 % seguro de cuál toque lo generó. El log confirma: «Por quincena» no está en la prueba y «Tus deudas» fue «toque sin nada».
- Un solo probador sintético no es evidencia. Sirve para encontrar tropiezos obvios, no para decidir entre A y D.
