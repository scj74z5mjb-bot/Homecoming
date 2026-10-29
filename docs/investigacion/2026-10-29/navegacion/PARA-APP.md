# Para App: hojas y pantallas (camino B), aprobado por Wil el 29 oct

Lo que Wil aprobó, con sus palabras:
- 17:50:34Z: «todas deberían ser tal como recomendaste, excepto la 1, que sí la tiene que ser la B… no importa que pase la segunda semana de noviembre» → 1B 2A 3A 4A (DECISIONES, filas NAV-*).
- 18:21:59Z, sobre la lista de abajo: «Sí, estoy de acuerdo con la propuesta… hagámoslo y luego decidimos». Después puede mover alguna de hoja a pantalla o al revés.
- Antes, en el hilo de App: total encima del teclado (A); «Pegar lo del banco» se queda, sin la burbuja de iOS y con la hoja directo.

Páginas: https://claude.ai/artifact/AZDMhUpT1ApyaVVi49dktH (inventario, tour del PRO, caminos y costo) y https://claude.ai/artifact/8oi9Ci5jzYPRL8BXawJxXT (pequeña o grande, con el porqué de cada una). Fuentes en este directorio (rama `claude/investigacion-finerd`): `pagina/`, `chica-o-grande/`, `scripts/`.

## Qué construir (B)
1. Que cualquier hoja pueda abrirse como pantalla completa, con «‹ Atrás» y título fijos arriba, y el atrás del historial (sale de lo que ya hace Ajustes con setScr).
2. Las 20 versiones de la lista de abajo, como pantalla completa.
3. Toda hoja con campos: no se cierra al arrastrar si hay algo escrito; si con teclado no cabe, sube hasta arriba con «Guardar» y el total encima del teclado. Ojo con «Ya pagué»: con «Cambiar intereses o fecha» abierto mide 780 px y en un préstamo 635 px (Chromium, 440×956); no cabe con un teclado de 378 px.
4. «Lo que trae el PRO» (pantalla) y el tour de 4 pasos en Tu plata (textos ES/EN aprobados, 3A, en la página 1; maqueta en `scripts/maq_pro.py`). El motor del tour hoy solo hace latir el «Ya pagué» de Hoy (`tourTap`); para el paso 2 hay que generalizarlo.
5. En «Cuánto va a cada grupo»: el nombre del grupo se ve como texto y no como segunda caja (maqueta m-1-nuevo).
6. Las 16 hojas de la lista «rehacer en cajitas» (página 1). Los formularios quedan como campos (4A).
7. Spec primero; frases nuevas ES/EN en el diccionario; caché nuevo; pruebas.
8. Galería de estados (salvaguarda 4): `scripts/inventario.py` corre antes de cada subida a beta-prueba y falla si un lugar de `openSheet(` queda sin foto o abre otra hoja.

Nada está probado en un iPhone: el teclado de 378 px sale de una captura de Wil; el gesto de deslizar desde el borde con la app instalada no está comprobado.

## Pantalla completa
- **Listas que crecen:** `shMonth` Pagos de este mes (Hoy › Ver los pagos del mes); `shTotal` Lo que debés, deuda por deuda (Deudas › Ver deuda por deuda); `shCuotas` Tus cuotas (Deudas › Tus cuotas); `shPays` Historial de pagos (Progreso › Historial de pagos); `shFundLog` Entradas y salidas (Tu plata › Ahorro › Entradas y salidas); `shBgList` Comida (Tu plata (PRO) › Otros, o Ver los gastos); `shBgList` Otros (Tu plata (PRO) › Otros, o Ver los gastos); `shAlbum` Tu álbum (Progreso › Ver el álbum)
- **Configurar varias cosas:** `shBgSplit` Cuánto va a cada grupo (Tu plata (PRO) › Lo básico al mes); `shDebt` Deuda (Deudas › Cambiar o + Agregar); `shDebt` Nueva deuda (Deudas › Cambiar o + Agregar); `shIng(true)` Lo que te llega al mes, al tocar «Cambiar» (Tu plata o Ajustes); `shMore` Más (Ajustes › Más); `shSettings` Ajustes abierto durante Armá tu plan (afuera ya es pantalla)
- **Lugares con varias funciones:** `shHist` Tarjeta BAC (Deudas › una deuda); `shWhatIf` ¿Y si…? (Deudas › ¿Y si…?); `shWhatIf` ¿Y si…? (Deudas › ¿Y si…?); `shWhatIf` ¿Y si…? (Deudas › ¿Y si…?); `shWhatIf` ¿Y si…? (Deudas › ¿Y si…?); `shPro` se cambia por «Lo que trae el PRO» (Tu plata › fila del PRO)
## Hoja
- **Anotar un dato:** `shPay` Ya pagué (Hoy › Ya pagué); `shExtra` Anotar un pago extra (Hoy › Anotar un pago extra); `shYearly` Gasto del año (Gasto del año › Cambiar o + Agregar); `shYearly` Gasto del año (Gasto del año › Cambiar o + Agregar); `shBgGroup` Comida (Tu plata (PRO) › una cajita de grupo); `shHand` Anotar a mano (PRO › Anotar a mano); `shPaste` Pegar lo del banco (Tu plata (PRO) › Pegar lo del banco); `shBudget` Cuánto pago al mes (Deudas › Cambiar mi pago); `shEss` Lo básico (Tu plata › Lo básico); `shFund` Agregué a mi ahorro (Tu plata › Ahorro › Agregué o Usé); `shFund` Usé mi ahorro (Tu plata › Ahorro › Agregué o Usé); `shSetField` Cómo te llamo (Ajustes › un dato); `shSetField` Horas que trabajás a la semana (Ajustes › un dato); `shSetField` Lo básico al mes (Ajustes › un dato); `shSetField` Día de pago (Ajustes › un dato); `shSetField` Ahorro al mes (Ajustes › un dato)
- **Elegir algo:** `shSetField` Idioma (Ajustes › un dato); `shSetField` Tema (Ajustes › un dato); `shCurrency` Moneda (Ajustes › Moneda); `shBgColor` Color de Comida (PRO › el color de un grupo); `shPayAll` ¿Pagaste todo lo de Tarjeta BAC este mes? (Después de «Ya pagué» con menos del plan); `shYearlyWhich` Marchamo (Gasto del año › Ya lo pagué); `shYearlyAgain` Marchamo (Gasto del año pagado › Ya lo pagué); `shGasto` Súper (PRO › un gasto anotado)
- **Leer y seguir:** `shPerDay` Por día (Tu plata › Por día); `shQuin` Por quincena (Tu plata (PRO) › Por quincena); `shMove` Qué podés mover (Tu plata › con «No alcanza»); `shSavNext` Siguiente paso: tres meses (Tu plata › Ahorro › Siguiente paso); `shWay` Cuánto del camino llevás (Progreso › Cuánto del camino llevás); `shInst` Ponela en tu inicio (Hoy › tarjeta de instalar); `shWhy` ¿Cuál me conviene? (Deudas › ¿Qué es cada camino?); `shYearlyView` Marchamo (Tu plata › Gastos del año › uno); `shIng` Lo que te llega al mes (Tu plata o Ajustes › Lo que te llega); `shStk` Tu plan armado (Progreso › un sticker); `shStk` Un mes al día (Progreso › un sticker)
