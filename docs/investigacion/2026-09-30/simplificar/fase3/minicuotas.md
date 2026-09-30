# Minicuotas y tasa cero en Homecoming: qué son, qué pasa hoy y qué proponer

2026-09-30 · v7.50 medida en Chromium con reloj fijo · nada del repo se tocó.

Pregunta de la tester: «¿se pueden meter minicuotas y tasa cero?». Su hija tiene muchas (Credix, tiendas), hizo una bola de nieve por su cuenta y quiere quitárselas de encima.

## En diez líneas

1. **Sí se pueden meter hoy**, como tarjeta con tasa 0. El motor las calcula bien: una cuota de ₡15,000 con ₡45,000 de saldo termina en 3 meses exacto. La matemática no es el problema.
2. **El problema es que nadie lo adivina.** Hay que saber que «¿Cuánto debés hoy?» es cuota × cuotas que faltan (el estado de cuenta no lo dice así), que en «tasa» va un 0, y que **no** hay que marcar «No la sé».
3. **Trampa 1:** si marca «No la sé» en una compra a tasa cero, la app le pone 36,48 %. En «la más cara primero» esa compra pasa **delante de la tarjeta al 36 %**. Y sale el paso «Revisá una tasa».
4. **Trampa 2:** si anota la tarjeta con el pago mínimo del estado de cuenta (que ya trae las cuotas adentro) y además las cuotas aparte, cuenta doble. Con los números de la prueba los «mínimos» suben de ₡225,000 a ₡390,000 y la app dice que el pago no alcanza.
5. **Son 8 cajas por compra** (tipo, nombre, saldo, tasa, «No la sé», pago mínimo, día, dos botones). Seis compras = 48 cajas y una cuenta de cabeza por cada una. El botón para seguir queda a 1,412 px en una pantalla de 932.
6. **Hoy no dice lo único que a ella le importa:** «este mes se te cae una». Muestra 7 pagos iguales con 7 «Ya pagué», cuando las 6 cuotas se pagan en un solo pago de la tarjeta.
7. **En bola de nieve la app manda los ₡20,000 de más a «Zapatos» (tasa 0)** y deja la tarjeta al 36 % con el mínimo. Eso ahorra ₡0 de intereses, y en varios bancos (BCR, y según el MEIC en 2016 casi todos) el abono extra a una compra a cuotas **no se aplica**: queda como saldo a favor.
8. **Las cuotas se cuentan como «horas de tu vida»**: 280 de las 557 horas de la prueba son cuotas sin intereses. Es honesto («deuda es deuda», dice la OCF) pero no ayuda a decidir nada.
9. **Ojo con el nombre:** en BAC «Minicuotas» **cobra 3,01 % al mes** (unos 36 % al año). «Tasa Cero» es lo que no cobra intereses. La gente les dice «minicuotas» a las dos. La app tiene que preguntar por lo que se paga, no por el nombre.
10. **Propuesta recomendada (A):** un tercer tipo, «Compra a cuotas», con 3 cajas: cuánto pagás al mes, cuántas cuotas faltan, qué día. La app deriva saldo, tasa 0 y mínimo; el motor no cambia. Deudas las agrupa en «Tus cuotas» y Hoy avisa «este mes se te cae X». Maquetas en `capturas/maqueta-*.png`.

---

## 1. Qué son en Costa Rica (con la letra pequeña)

| Nombre | Quién | Qué es | Plazos | Cuesta al cliente | Si te atrasás | Adelantar |
|---|---|---|---|---|---|---|
| **Tasa Cero** | BAC (la marca original) | Una compra normal de la tarjeta partida en cuotas iguales, sin intereses. «TASA 0 no significa una tasa de interés cero sin restricciones» (reglamento, cl. 4). | 3 a 24 meses; lo fija el comercio | Nada. El **comercio** le paga a BAC 8,5 % (3 meses) hasta 30 % (24 meses) de la venta [F2] | «la cuenta entrará en mora y … su operación TASA 0 se dará por vencida totalmente … las cuotas que restaren … serán cargadas al saldo principal de su tarjeta» y siguen con la tasa de la tarjeta (cl. 4d) [F3] | «podés hacerlo sin penalización, reportando el pago en los canales digitales» [F1] |
| **Minicuotas** | BAC | **Con interés**: «un interés mensual del 3.01% en colones y un 2.50% en dólares» [F2]; TAE máxima 35,88 % colones [F4] | 12 a 60 meses | Ese interés | Igual que la tarjeta | Sin comisión [F4] |
| **«Pago Min 0»** | BAC | Trasladar el **pago mínimo** de la tarjeta a 60 cuotas al 33,56 % anual [F5]. Se acepta **no pagando** el mínimo | 60 meses | 33,56 % al año | +2 puntos de mora | Según reglamento de Minicuotas |
| **Plan BCR 0 %** | BCR | Cuotas sin intereses, con **comisión** una sola vez | 3 a 24 meses | 2 % a 7 % (hasta 10 % a 9 meses) | Mora +2 puntos sobre la tasa | **«no pueden recibir abonos extraordinarios ni cancelaciones anticipadas»** [F7] |
| **A Paguitos** | Davivienda | Compras ≥ ₡50,000 a cuotas sin intereses | 3, 6, 12, 24 meses | 3 % del total al trasladar desde banca en línea | «el saldo pendiente … se considerará de plazo vencido … a la tasa de interés corriente de la tarjeta» [F8] | no lo pude leer |
| **Cero interés Credix** | Credix World (tarjeta de tiendas: Gollo, EPA, Monge) | «desde 3 cuotas cero interés», hasta 36 en convenios | 3 a 36 | Sin interés si se paga a tiempo | Sus reglamentos estaban bloqueados; el patrón es el mismo del resto (El Financiero) [F6] | no lo pude leer |

Lo común a todas, y lo que la app tiene que respetar:

- **La cuota va dentro del pago mínimo de la tarjeta.** «La cuota mensual se cobra en el pago mínimo de tu tarjeta BAC» [F1]. Es **un solo pago** al banco, no seis.
- **El saldo que falta no aparece como «saldo actual».** Cada mes «se cargará … solamente la cuota … quedando el resto de las cuotas en forma neta sin cargos» [F3]. En 2016 el MEIC encontró que «la cuota del programa no se separa en el estado de cuenta» y que los emisores «no reconocen pagos adelantados» [F9]. La persona sabe «cuota 3 de 10 de ₡40,000»; no sabe «debo ₡280,000».
- **Un atraso de la tarjeta lo tumba todo:** las cuotas que faltan pasan al saldo con la tasa de la tarjeta (36 %). Por eso pagar todas las cuotas a tiempo **sí es prioridad**, aunque no cobren intereses. En la app eso ya está cubierto: las cuotas son parte de «los mínimos».
- **Adelantar cuotas a veces no se puede** (BCR) o el banco no lo aplica a la compra (MEIC 2016). BAC dice que sí, sin penalización. **Consecuencia:** un plan que manda «₡20,000 más a Zapatos» puede ser imposible de ejecutar. La app no debería sugerir extra a una compra a cuotas sin decirlo.
- **Nada de esto es «minicuotas» en sentido estricto.** En BAC, Minicuotas cobra 3,01 % al mes. Si la hija tiene minicuotas de verdad, son deuda al 36 % disfrazada de cuota fija: entra como tarjeta o préstamo con su tasa. La app tiene que preguntar «¿te cobran intereses?» o, mejor, «¿cuánto pagás al mes y cuántas faltan?» y dejar la tasa en 0 solo si es sin intereses.

Tamaño del asunto: 3,0 millones de tarjetas activas y ₡1,61 billones de saldo a junio 2025 (MEIC) [F10]; tasa mediana en colones 33,5 %. En el «Perfil del Consumidor 2026» (Unimer y El Financiero) **81 % se siente cómodo con la tasa cero y 63 % reconoce que es deuda**; el informe habla de «fatiga de obligaciones» (muchas cuotas pequeñas compitiendo por el mismo salario), «fragmentación» (no hay un cuadro único) y «pérdida de horizonte» (no se sabe cuándo se acaba) [F11]. Es la descripción exacta de la hija. La OCF (2020, 1,200 personas): 7 de cada 10 tienen deudas; en ingresos bajos pesan más las tiendas de electrodomésticos y los familiares que las tarjetas [F12].

## 2. Cómo lo hacen otras apps

| App | Cómo entra una compra a cuotas / 0 % | Sirve para lo tico |
|---|---|---|
| Debt Payoff Planner (EE. UU.) | Como deuda con «Promotional APR» y **«promo end date»** (cuándo vuelve a la tasa normal). Si la promo es solo por una parte del saldo: «create two debt entries» [F13] | A medias. Modela una **promo que vence**, no una compra que **termina sola**. |
| Undebt.it (EE. UU.) | «Promotional Interest Rate» + «expiration month». Consejo con interés diferido: «plan to clear it before the promo expires, or the back-interest lands all at once» [F14] | Igual: piensa en EE. UU. (interés diferido retroactivo). Aquí lo que tumba el 0 % es el atraso, no la fecha. |
| EveryDollar / Ramsey | Solo bola de nieve; las de 0 % entran por saldo como cualquier otra [r2] | Simple, pero manda extra a deudas que no cobran nada. |
| Nubank (Brasil) | En la factura, cada compra a cuotas dice «parcela 3 de 10»; al tocarla, cuánto falta y en qué facturas caen las siguientes [F15] | **Sí.** Es lo que la persona reconoce: «cuota X de N». |
| Klarna / Affirm | Calendario de las 4 cuotas con fecha y monto (r2) | Sí para la vista; plazos cortos. |
| Mobills (Brasil) | Registro de gasto «parcelado» con número de cuotas; muestra qué pesa cada mes [F16] | Sí. Es control de gasto, no plan de deuda. |

Conclusión: las apps de deuda de EE. UU. no tienen el concepto «compra a cuotas sin intereses que termina sola»; las apps latinoamericanas de banco sí, y lo muestran como **«cuota 3 de 10, termina en julio»**. Eso es lo intuitivo para la hija. Ninguna que yo haya visto contesta «¿qué hago con la plata cuando se me cae una cuota?». Ahí Homecoming puede ser mejor.

## 3. Qué pasa hoy en Homecoming (medido)

Escenario («la hija»): salario ₡750,000 (₡4,335 la hora), lo básico ₡430,000, pago del mes ₡245,000. Una tarjeta Credix ₡1,200,000 al 36 % (mín. ₡60,000, día 15) y seis compras a cuotas anotadas como tarjeta al 0 %: Celular ₡40,000 × 10, Refri ₡35,000 × 8, Zapatos ₡15,000 × 3, Ropa ₡20,000 × 6, Lentes ₡25,000 × 4, Colchón ₡30,000 × 9. Mínimos ₡225,000; ₡20,000 de más. Scripts: `prueba_minicuotas.py`, `prueba2.py`; datos crudos en `resultados.json` y `resultados2.json`; 56 capturas en `capturas/`. Sin errores de consola en ninguna pantalla.

### El modelo y el motor
- Una deuda es `{name, balance, apr, min, due, ins, type}`. No hay «cuotas que faltan» ni fecha de fin. La tasa 0 **se acepta** en Armá tu plan (probado: sin error, `apr:0`). Tasa vacía sin «No la sé» da «Falta la tasa».
- Con `apr:0` el motor no cobra intereses y el mínimo se recorta al saldo cuando falta menos que una cuota (`dueMin`). Zapatos: 3 cuotas exactas. **Regla 10 intacta:** nada de esto toca `simulate`.

### Lo que da cada camino
| | La más pequeña primero | La más cara primero |
|---|---|---|
| Orden | Zapatos, Lentes, Ropa, Colchón, Refri, Celular, **Credix de última** | **Credix primero**, luego las cuotas por saldo |
| Los ₡20,000 de más van a | Zapatos (0 %) | Tarjeta Credix (36 %) |
| Termina todo | 12 meses | 11 meses |
| Intereses | ₡309,459 (71 h) | ₡276,246 (64 h) |
| Diferencia | ₡33,213, 8 horas → la app **sugiere la más pequeña** (regla de 40 h) | |
| Primera en caer | Zapatos en 2 meses | Zapatos en 3 meses (sola, sin extra) |

Lo que esto significa: en bola de nieve la app le pide **adelantar una compra que se acaba sola en 3 meses**, ahorra ₡0 de intereses, y el banco puede no aplicar el abono. La única deuda que cobra intereses queda con el mínimo 11 meses. La regla de 40 horas está pensada para deudas con tasa; con seis cuotas al 0 % la comparación pierde sentido: «ves una deuda en cero antes» pasa igual con los dos caminos (Zapatos cae en noviembre de todos modos).

### Pantalla por pantalla
- **Hoy** (`capturas/hoy-snowball-430-light.png`): «Lo que sigue: Celular (Gollo) · ₡40,000. Vence el 5». Lista de 7 pagos con 7 «Ya pagué». «Tu deuda en horas de tu vida: 557 h», de las cuales 280 son cuotas sin intereses. Nada dice que Zapatos se acaba este mes ni cuánto queda libre después. Próximos pasos: «7 por pagar».
- **Deudas** (`deudas-snowball-430-light-completa.png`, 2,535 px de alto): «Primero Zapatos, la más pequeña. Queda en cero en unos 2 meses y libera ₡35,000 al mes para Lentes». Cada cuota aparece como «mín. ₡15,000 · 0 % · día 12» con sus horas. Las 7 filas iguales; nada agrupa las seis compras.
- **Hoja de una cuota** (`hoja-zapatos-430-light.png`): «Saldo ₡45,000 · Tasa al año 0 % · Pago mínimo ₡15,000». Palabras de tarjeta para algo que no es tarjeta. No dice «te faltan 3».
- **¿Y si…?** con ₡300,000 extra: «quedan pagadas Zapatos, Lentes y Ropa … anotala una vez por deuda: ₡10,000 a Zapatos, ₡75,000 a Lentes…». Cuatro anotaciones para algo que quizá el banco no acepte.
- **Armá tu plan, paso 1** (`paso1-minicuota-430-light-completa.png`): 6 cajas de texto + el selector Tarjeta/Préstamo + 2 botones = **8 por compra**; 129 palabras; «Ya anoté todas» a 1,412 px (pantalla de 932) y a 1,455 px a 320. Con 7 deudas la lista «Ya anotaste» empuja el formulario más abajo todavía. La ayuda de saldo dice «aparece como saldo actual»: para una cuota es falso.
- **Paso 4, elegir camino** (`paso4-camino-320-light-completa.png`): 1,181 px a 430 y 1,427 px a 320, con los dos cuadros, «Primera en caer: Zapatos» en ambos y una diferencia de 8 horas. Es la pantalla que la tester llamó abrumadora, y con cuotas al 0 % compara dos cosas casi iguales.
- **Paso 5**: «Zapatos queda en cero en 2 meses. Ahí los ₡35,000 que le pagabas pasan a Lentes». Correcto para el motor; raro para la persona (Lentes también se acaba sola).

### Las dos trampas, probadas
- **«No la sé» en una tasa cero:** Zapatos pasa a 36,48 %. En «la más cara primero» el orden queda **Zapatos, Tarjeta Credix, Lentes…**; sale el paso «Revisá una tasa: Zapatos usa 36.48 %». Para alguien que no sabe si «tasa cero» es una tasa, marcar «No la sé» es lo natural.
- **Doble conteo:** tarjeta con el mínimo del estado de cuenta (₡60,000 + ₡165,000 de cuotas) y las seis cuotas aparte → mínimos ₡390,000 > pago ₡245,000 → «el plan no se simula», Deudas muestra el faltante en rojo. La persona hizo todo «bien» y la app le dice que no le alcanza.

## 4. Qué haría falta y qué NO cambia

### No cambia (regla 10)
- `simulate`: intereses = saldo × tasa ÷ 1200, mínimos primero, el resto a una deuda, rollover cuando una cae, `dueMin` recortado al saldo. Una compra a cuotas **ya es** una deuda con `apr:0`, `min:cuota`, `balance:cuota × faltan`. `mathcheck.py` sigue igual.
- Invariantes 1 a 8. Horas = capital ÷ (salario ÷ 173).
- Lo único que tocaría la matemática es **si se decide que las cuotas no reciban el extra** (D1 abajo): eso es un cambio en `rank`, no en el reparto, y hay que reflejarlo en `mathcheck.py` **en el mismo commit**.

### Modelo de datos (spec §2), lo mínimo
```
debts: [{id, name, balance, apr, min, due, ins, type:'card'|'loan'|'cuotas', left?}]
```
- `type:'cuotas'` (nombre a decidir). `left` = cuotas que faltan **al anotar**; no se guarda «total de cuotas» ni fecha de fin: se derivan (`balance = min × left` al crear; después el saldo baja con los pagos y «faltan» = ⌈saldo ÷ cuota⌉). Nunca se guarda un total (§2).
- `apr` = 0 fijo para este tipo; `ins` = 0. Si la persona dice que sí le cobran intereses, no es este tipo: es tarjeta o préstamo.
- Compatibilidad: lo que ya existe sigue siendo `card`/`loan`. El respaldo (6j) y `okShared/okFile` (v7.45) tienen que aceptar el tipo nuevo; v7.46 ya rechaza «tipo de deuda futuro», así que la validación se amplía en la misma versión.

### Opciones de producto

**A. «Compra a cuotas» como tercer tipo, con 3 cajas (recomendada).**
Paso 1: ¿Qué es? Tarjeta · Préstamo · **Compra a cuotas**. Cajas: «¿Cuánto pagás al mes?», «¿Cuántas cuotas faltan?», «¿Qué día te la cobran?» (más el nombre). Debajo, una línea calculada: «Te faltan ₡400,000. Termina en julio de 2027». Sin tasa, sin «No la sé», sin «saldo actual».
Deudas: una caja **«Tus cuotas · ₡165,000 al mes»** con cada compra como «Zapatos · última cuota · día 12 · ₡15,000 · falta 1 de 3» y una barrita. La tarjeta y los préstamos van aparte, como hoy.
Hoy: cuando una compra hace su última cuota este mes, una caja: **«Este mes se te cae una: Zapatos. La pagás el 12 y se acaba. Desde noviembre te quedan ₡15,000 más al mes.»** Y una caja resumen: «Tus cuotas: ₡165,000 al mes en 6 compras. Se van cayendo una por una; la última termina en julio.»
Gana: 3 cajas en vez de 8 por compra; ninguna cuenta de cabeza; ninguna trampa de tasa; la persona ve lo que ya sabe («cuota 3 de 10»); el motor no cambia. Es la única opción que pasa la prueba de «sabe qué hacer sin leer».
Pierde: un tipo más que explicar en una línea; hay que decidir D1 (extra sí o no) y D2 (horas sí o no); textos nuevos en ES y EN; `okShared` y el respaldo tienen que conocer el tipo.
Maquetas con los tokens de la app tal cual: `capturas/maqueta-paso1-*.png`, `maqueta-hoy-*.png`, `maqueta-deudas-*.png` (430 y 320, día y noche; ningún desborde). La franja «MAQUETA» es solo de la maqueta.

**B. Sin tocar el modelo: guiar dentro de lo que hay.**
En paso 1, si la persona toca «Tarjeta», una casilla «Es una compra a cuotas sin intereses (tasa cero)» que pone tasa 0, esconde «No la sé» y cambia la ayuda del saldo a «cuota × cuotas que faltan». En Hoy, cuando `payoff` de una deuda al 0 % es este mes, la frase «este mes se te cae X».
Gana: barato; nada nuevo en el modelo ni en el respaldo.
Pierde: sigue pidiendo el saldo calculado y 7 cajas; no agrupa; no arregla el doble conteo ni la sugerencia de extra a una cuota; la casilla es una cosa más que leer. No es intuitivo: es un parche.

**C. Las cuotas viven dentro de la tarjeta.**
Cada tarjeta puede tener compras a cuotas «adentro»; el mínimo de la tarjeta = mínimo revolutivo + cuotas; un solo «Ya pagué» por tarjeta; el 36 % amenaza solo si hay atraso. Es como funciona el estado de cuenta de verdad y elimina el doble conteo de raíz.
Gana: el modelo más fiel; un solo pago al mes por banco, como en la vida.
Pierde: más concepto (deuda con hijas), más cajas en la tarjeta, cambios en hojas, historial, ¿Y si…?, respaldo y fusión. No es para la beta. Queda para después, con investigación, o para PRO.

Recomendación: **A ahora, C después.** B solo si A no cabe antes de la beta.

### Decisiones para Wilmer
- **D1. ¿Las compras a cuotas reciben el extra?** Recomiendo que **no** por defecto: no ahorran intereses y a veces el banco no lo aplica. Entonces el extra va siempre a tarjetas y préstamos; las cuotas solo aportan su rollover cuando caen (eso el motor ya lo hace). Esto cambia `rank` y `mathcheck.py` a la vez. Si se decide que **sí**, no cambia nada del motor, pero la app tiene que avisar «preguntá si tu banco acepta adelantar cuotas».
- **D2. ¿Las cuotas cuentan en «horas de tu vida»?** Hoy sí (280 de 557 h). Opciones: contarlas (deuda es deuda) o mostrarlas aparte («más ₡1,215,000 en cuotas sin intereses»). Recomiendo contarlas en el total pero **no** en la frase grande de Hoy: la frase grande es para lo que cobra intereses.
- **D3. Elegir camino con cuotas.** Si D1 = no, el paso 4 compara solo tarjetas y préstamos; con una sola deuda con tasa se salta (ya está en 6g). En el escenario de la hija, **no habría paso 4**: la pantalla abrumadora desaparece para ella.
- **D4. Nombre del tipo:** «Compra a cuotas», «Cuotas» o «Tasa cero». Recomiendo «Compra a cuotas» con la ayuda «Tasa cero, minicuotas, Credix, tienda». Para probar con 5 personas junto con «mínimo».
- **D5. Minicuotas con interés (BAC 3,01 % al mes).** ¿Se ofrece un cuarto camino («cuotas con interés» = préstamo con cuota y tasa) o se manda a «Préstamo»? Recomiendo «Préstamo» con la ayuda «si te cobran intereses, es un préstamo».

### Qué le diría la app a la hija (textos propuestos, ES; EN va en paridad)
- Hoy, caja nueva: «Este mes se te cae una: **Zapatos**. La pagás el 12 y se acaba. Desde noviembre te quedan **₡15,000** más al mes.» Si son varias: «Este mes se te caen dos: Zapatos y Lentes. Desde noviembre te quedan ₡40,000 más al mes.»
- Hoy, si el plan manda ese rollover a la tarjeta (ya lo hace): «Esos ₡15,000 siguen yendo a tus deudas: desde noviembre van a Tarjeta Credix.»
- Deudas, encabezado del grupo: «Tus cuotas · ₡165,000 al mes». Pie: «Mientras pagués a tiempo no cobran intereses. Si te atrasás con la tarjeta, pasan al 36 %.»
- Paso 1, línea calculada: «Te faltan ₡400,000. Termina en julio de 2027.»
- Hoja de la compra: «Faltan 3 cuotas de ₡15,000. La última, el 12 de noviembre.» En vez de «Saldo · Tasa · Pago mínimo».

## 5. Qué confirmar con la hija (10 minutos)
1. Una foto del estado de cuenta (tapando datos): ¿las cuotas salen dentro del pago mínimo? ¿Aparece «cuota 3 de 10»? ¿Aparece el saldo que falta de cada compra?
2. ¿Son Tasa Cero / cero interés, o Minicuotas con interés? ¿Cuántas y de qué tiendas?
3. ¿Alguna vez intentó adelantar una cuota? ¿El banco la aplicó?
4. ¿Cuál fue la bola de nieve que hizo? ¿Adelantó cuotas o pagó la tarjeta?
5. Mostrarle la maqueta de Hoy: ¿entiende «se te cae una» sin explicación?

## 6. Fuentes, evaluadas

| # | Fuente | Qué es | Qué tan confiable | Cómo la leí |
|---|---|---|---|---|
| F1 | BAC, [Tasa Cero](https://www.baccredomatic.com/es-cr/personas/tasa-cero) | Página comercial del banco | Alta para las reglas del cliente; es marketing | Completa |
| F2 | BAC, [Contrato Tasa Cero y Minicuotas V14](https://www.baccredomatic.com/sites/default/files/2025-09/cr_contrato_tasa_cero_minicuotas_v14.pdf) (set. 2025) | Contrato con el comercio | **Alta**: documento legal vigente; da las comisiones del comercio y el 3,01 % mensual de Minicuotas | PDF completo, extraído con pypdf (copia en la carpeta) |
| F3 | BAC, [Reglamento Programa Tasa Cero Rev 8.16](https://www.baccredomatic.com/sites/default/files/2023-02/cr_reglamento_tasa_cero_0816.pdf) | Reglamento para el cliente | **Alta**; es viejo (Credomatic) pero sigue publicado | PDF completo (copia en la carpeta) |
| F4 | BAC, [Minicuotas](https://www.baccredomatic.com/es-cr/personas/landing/minicuotas) | Página comercial | Alta para plazos y TAE | Completa |
| F5 | BAC, [Reglamento «Pago Min 0»](https://www.baccredomatic.com/sites/default/files/2023-02/reglamento_del_beneficio_traslado_de_pago_minimo_a_mini_cuotas_wbc_23-04-21_v10.pdf) (2021) | Reglamento | Alta; muestra cómo el pago mínimo se convierte en deuda a 60 meses | PDF completo |
| F6 | El Financiero, [Tasa cero: los secretos…](https://www.elfinancierocr.com/finanzas/tasa-cero-en-costa-rica-los-secretos-para-usarla-a/EIBNY57O3VCUJBHHDHAIBBMBT4/story/) (6 mar. 2026) | Prensa con voceros de Davivienda y BAC | Media-alta; voceros de banco | Completa |
| F7 | BCR, [Plan BCR 0 %](https://www.bancobcr.com/wps/portal/bcr/bancobcr/personas/tarjetas/plan_cero) y resumen del buscador del reglamento | Página del banco | Alta para plazos y comisión; lo de «no abonos extraordinarios» viene del **resumen del buscador**, no lo leí en la página | Página completa; reglamento no |
| F8 | Davivienda, reglamento «A Paguitos» | Reglamento | Solo **resumen del buscador** (dominio bloqueado). Media | No leída |
| F9 | La Nación, [Clientes reciben poca información sobre tasa cero](https://www.nacion.com/economia/finanzas/clientes-reciben-poca-informacion-sobre-financiamiento-tasa-cero-de-tarjetas-de-credito/VAIXHRS6Y5BT3OO465A7ERV26A/story/) (21 dic. 2016) | Prensa sobre estudio del MEIC a 12 emisores | Alta para lo que dijo el MEIC; **tiene 10 años** | Completa |
| F10 | MEIC, estudio de tarjetas a junio 2025, vía [Delfino](https://delfino.cr/2025/10/meic-detecta-aumento-en-el-uso-de-tarjetas-y-caida-en-los-saldos-de-credito-y-debito) | Prensa sobre estudio oficial | Alta para cifras; el MEIC estaba bloqueado | Completa |
| F11 | El Financiero, [La deuda que no parece deuda](https://www.elfinancierocr.com/finanzas/la-deuda-que-no-parece-deuda-asi-se-ha-integrado/DTONFVGHTBCMRHZD5BUXSYNYN4/story/) (16 jun. 2026), sobre Perfil del Consumidor 2026 de Unimer | Prensa sobre encuesta privada | Media-alta; no vi la ficha técnica de la encuesta | Completa |
| F12 | OCF, [Encuesta 2020](https://www.ocf.fi.cr/investigacion/encuesta-de-la-ocf-derriba-algunos-mitos-sobre-el-endeudamiento-de-los-costarricenses) | Encuesta, 1,200 personas | Alta; tiene 5 años | Completa |
| F13 | Debt Payoff Planner, ayuda 2.0 | Documentación del desarrollador | Media; **resumen del buscador** (bloqueado) | No leída |
| F14 | Undebt.it, blog sobre interés diferido | Blog del desarrollador | Media; **resumen del buscador** (bloqueado) | No leída |
| F15 | Nubank, blog y comunidad sobre compras parceladas | Documentación del banco | Media; resumen del buscador | No leída |
| F16 | Mobills, blog | Marketing | Baja; resumen del buscador | No leída |
| — | Credix: [Cero interés](https://www.credix.com/calcule-su-cuota/cero-interes/) y reglamentos | Empresa | Dominio bloqueado; solo títulos y fragmentos del buscador. **Es el hueco más grande**: la hija usa Credix | No leída |
| r2 | `docs/investigacion/2026-09-30/simplificar/r2-apps-informe.md` | Informe interno | Ya evaluado ahí | Completa |

No encontré ningún estudio sobre qué hace la gente con la plata cuando termina una compra a cuotas. Lo de «victorias pequeñas» (Gal y McShane 2012, en r2) es sobre deudas con tasa; no sé si una cuota que se acaba sola cuenta como victoria para la persona. Es una pregunta para las 5 personas.

## 7. Archivos
- `informe.md` (este).
- `prueba_minicuotas.py`, `prueba2.py`: Playwright, servidor `http.server` en puerto al azar, reloj 2026-09-30, apagado al final.
- `resultados.json`, `resultados2.json`: textos de cada pantalla y números del motor.
- `capturas/`: 58 de la app (Hoy, Deudas, hoja, ¿Y si…?, paso 1, 2, 4 y 5; 430×932 y 320×568; día y noche) y 12 de la maqueta. Algunas de la app salieron con el carrete a medio rodar y el aviso «Logro nuevo: Tu plan armado» encima: es por cómo inyecté el estado, no un problema de la app.
- `maqueta-cuotas.html` (`?v=paso1|hoy|deudas&theme=light|dark`), `shots_maqueta.py`.
- `bac-contrato-tasacero-minicuotas-v14.pdf`, `bac-reglamento-tasa-cero-0816.pdf`, `bac-reglamento-traslado-pago-minimo-minicuotas.pdf`.

## Cómo llegué aquí
- **Supuse** que la hija tiene compras sin intereses (Credix «cero interés», tasa cero de tiendas) y no Minicuotas de BAC con interés. La tester dijo «tasa cero, Credix». Si son con interés, la opción A no le sirve tal cual y entra D5.
- **Supuse** que el estado de cuenta muestra «cuota X de N» y no el saldo que falta. Lo apoyan el reglamento de BAC (cl. 4a) y el MEIC de 2016, pero **no vi un estado de cuenta de 2026**. Es lo primero que hay que confirmar.
- **Pesé más** los documentos legales de BAC (contrato y reglamento, leídos completos) que las páginas comerciales y que los resúmenes del buscador. Todo lo de Credix, Davivienda, Debt Payoff Planner y Undebt.it es de segunda mano porque el proxy los bloqueó; lo marqué.
- **Pesé más** lo medido en la app (motor, textos, cajas, alturas) que mi opinión. Los números del escenario son míos y redondos; con otros montos la diferencia entre caminos cambia, pero la lógica (las cuotas al 0 % nunca ahorran intereses; en bola de nieve reciben el extra) no.
- **Dudas:** si excluir las cuotas del extra (D1) es lo que la gente quiere; a alguien puede motivarle terminar una compra antes aunque no ahorre nada. Y si «se te cae una» es la frase tica correcta o hay una mejor. Las dos van a las pruebas con personas.
- **Sesgos:** me gusta la opción A porque es limpia de construir sin tocar el motor, y eso puede hacerme subestimar B (más barata) y C (más fiel). También tiendo a pensar como ingeniero («el saldo se deriva») y la hija piensa «me faltan 3 cuotas»; traté de que la propuesta hable como ella.
- **Lo que no hice:** no probé con Safari ni en iPhone; no medí palabras de las maquetas contra las pantallas actuales; no toqué el spec ni el código.
