# Presupuesto PRO (spec 6k): síntesis de la revisión del 2026-09-29

Qué se revisó: `app/presupuesto.html` (versión 1f57918), contra el spec 6k.
- 16 hogares: 8 típicos y 8 al límite, con la cuenta a mano.
- La prueba de matemática: 512 escenarios.
- Cuatro revisiones: bugs, desconfianza de textos, finanzas y pantalla.
- Tres verificadores independientes por cada grupo.

Hubo 133 hallazgos. **79 confirmados** (2 o 3 de 3 verificadores), 54 dudosos y ninguno refutado por mayoría. Deduplicados, los 79 confirmados son **28 problemas**.

La matemática del presupuesto cuadra. Los problemas están en las sugerencias («Te sugiero»), en cómo se leen los números que escribe la persona, en un toque que se pierde y en lo que se muestra en pareja y por quincena.

---

## 1. Lista final: solo lo confirmado, por daño a la persona

Cada punto trae: qué pasa, el caso, el arreglo y el tipo. **Bug** = se arregla sin decidir nada. **Decisión** = cambia el comportamiento o un texto, y va primero al spec para que Wilmer la apruebe (regla 1). Las decisiones están numeradas D1 a D15 en la sección 5.

### Alta

**A1. Los montos con decimales se multiplican por 100**
- **Qué pasa:** `num()` borra el punto y la coma. «45000,50» se guarda como ₡4,500,050, sin aviso.
- **Caso:**
  - En el ejemplo, Súper «45000,50»: «Te queda» pasa de ₡274,750 a −₡3,965,300.
  - Doña Chila copia la remesa del banco como «127,500.00» y queda en ₡12,750,000.
  - En «Otro», «33,5» pone el 100 %: «Ana pone el 101 % de lo que gana y Luis el 0 %».
  - «Día que llega» vacío o en 0 pasa a 1, y el salario del 30 se va a la otra quincena. «15 y 30» queda en 31.
- **Arreglo:**
  - `num()` igual al de la app (index.html:1530): coma o punto seguido de 1 o 2 dígitos son decimales; «60.000» son miles. Redondear a colones.
  - `pct1`: decimal entre 0 y 100, sin signo menos. Si queda vacío, no cambia.
  - `dia`: primer entero entre 1 y 31. Si queda vacío, no cambia.
- **Tipo:** bug. En iPhone, el teclado numérico no trae coma: pasa al pegar un monto o en Android.
- **Fuentes:** bug-1 (3/3), escl-5 (3/3), escl-14 (3/3), txt-14 (3/3), bug-12 (2/3), bug-19 (2/3).

**A2. Después de escribir, el primer toque se pierde y el foco se va al inicio**
- **Qué pasa:** el `change` llama `render()` y rehace la página entre el mousedown y el click. «Listo», «Quitar», otra fila, una pestaña o «Solo yo» necesitan dos toques. Tab y Enter dejan el foco en el body.
- **Caso:**
  - Ejemplo, fila «Luz»: escribir 31000 y tocar «Listo». El monto se guarda, pero la fila sigue abierta.
  - Pasó 16 de 16 veces: a 390 y a 320 px, con toque y con mouse.
- **Arreglo:** en el listener de `change`, los campos de texto (nombre, monto, día, nombres, aguinaldo, apartado, %) solo actualizan `D` y hacen `save()`, sin `render()`. Los `select` sí re-dibujan, porque cambian qué campos se ven.
  - Probado parcheado: un toque cierra y guarda, «Quitar» borra, la pestaña cambia y Tab va al monto.
  - `setTimeout(render,0)` no sirve: falla con un toque lento.
- **Tipo:** bug. No se probó en Safari: no hay WebKit en el contenedor.
- **Fuentes:** bug-2 (3/3), ui-1 (3/3), bug-3 (3/3), ui-2 (3/3).

**A3. Cuando falta plata, la sugerencia manda a recortar la pensión alimentaria, la guardería o el alquiler**
- **Qué pasa:** `c_short` elige la fila más grande de Comida, Familia o Transporte y la llama «lo que no es fijo». Si no hay de esos grupos, elige la fila más grande de todas. Puede ser una de ₡0, o puede quedar vacía («»).
- **Caso:**
  - Rodrigo (esc-l-1): «Este mes faltan ₡65,000. Te sugiero revisar primero lo que no es fijo, empezando por «Pensión alimentaria (2 hijos)».». No pagarla trae apremio corporal.
  - Otros hogares: «Guardería», «Medicinas de mamá», «Alquiler», «Préstamo del carro», «Salidas» (₡0) y «Lo básico».
  - fin-1 (c): hay ₡90,000 de Vacaciones y Salidas, faltan ₡20,000, y dice «Súper».
- **Arreglo:** en `coach()`, no nombrar una fila. Si hay filas voluntarias (Ahorro que no es de emergencia, «Lo de más a tu plan»), decir cuánto suman. Nunca nombrar filas de Casa, Familia y salud, Deudas ni la automática. Decir «Cada mes faltan», no «Este mes».
- **Tipo:** decisión (D2).
- **Fuentes:** escl-1 (3/3), escl-2 (3/3), txt-4 (3/3), fin-1 (3/3). Con la misma causa: mate-6 y bug-21 («»), dudosos por raros.

**A4. La sugerencia del sobre del año pide lo imposible, o no alcanza**
- **Qué pasa:** `y = techo(−sobre ÷ k)` sale del **primer** mes en rojo, no del peor. No se compara con lo que queda. Con k = 1 dice «cada mes desde ahora» por un pago de una sola vez.
- **Caso:**
  - Pide más de lo que queda:
    - Carlos: «apartar ₡114,000 más cada mes», y le quedan ₡17,083.
    - Minor y Dayana: ₡210,000, y les quedan ₡34,667.
    - Kevin: ₡83,000, y le quedan ₡7,333.
  - Con k = 1: el Riteve de octubre deja un hueco de ₡55,000, y «cada mes desde ahora» suma ₡330,000 en 6 meses.
  - Solo mira el primer mes:
    - F6 pide ₡134,000, pero hacen falta ₡200,000: diciembre sigue en −₡198,000.
    - A Bryan le pide ₡13,000 y hacen falta ₡18,000: el paseo de marzo queda en −₡27,000 y ni lo nombra.
- **Arreglo en `coach()`:**
  - `y = techo(máx sobre los meses en rojo de (−sobre_k ÷ k) ÷ 1000) × 1000`.
  - Nombrar todos los gastos hasta el peor mes, con su mes.
  - Con k = 1, una frase de pago único.
  - Si `y` > lo que queda, una frase que diga que no alcanza, sin pedir.
  - Probado: con el máximo (₡23,000 en el caso de bug-9) ningún mes queda en rojo.
- **Tipo:** la fórmula es bug; las dos frases nuevas son decisión (D3).
- **Fuentes:** esct-2, esct-3, escl-6, mate-2, bug-9, bug-10, txt-3, txt-8, fin-2, fin-5 (todos 3/3); txt-9 (2/3).

**A5. Un gasto del año que vence este mes no aparece en ninguna pantalla**
- **Qué pasa:** `months()` empieza el mes que viene. El gasto de este mes solo cuenta como su doceavo.
- **Caso:**
  - Matrícula de ₡500,000 en setiembre: «Te quedan ₡488,333. Te sugiero ponerle una parte a una sola deuda…». Manda a abonar con la plata de la matrícula.
  - Pasa igual con la U de Yendry (₡120,000) y el INS de Sofía y Luis Diego (₡90,000).
- **Arreglo:** una regla nueva de `coach()`, «{name} vence este mes: ¿ya lo pagaste?», con ✓ como en la app (6e8). Si no está marcado, el sobre empieza restándolo.
- **Tipo:** decisión (D6).
- **Fuentes:** escl-4 (3/3).

**A6. El código no sigue el orden del spec: la quincena corta tapa para siempre el sobre en rojo**
- **Qué pasa:** el spec dice falta → sobre → quincena. El código va falta → quincena → sobre. La quincena corta es de todos los meses y en la página no hay cómo «guardar de la otra quincena». Mientras exista, el aviso del sobre, el del ahorro y el de las deudas no salen nunca.
- **Caso:**
  - Es la primera tarjeta del ejemplo: «Del 1 al 15 faltan ₡343,125…», con el sobre en −₡166,250 en diciembre y en rojo hasta marzo.
  - Priscilla y Randall: ₡5,833 de quincena tapan −₡145,000 de útiles en febrero.
  - Pasa en 4 de 8 hogares típicos y en 5 de 512 escenarios.
- **Arreglo:** poner la regla del sobre antes que la de la quincena. Conviene hacerlo junto con A4, A7 y D4; si no, sale primero un aviso del sobre que el aguinaldo ya cubre.
- **Tipo:** bug contra el spec. Si Wilmer prefiere la quincena primero, se cambia el spec (D1).
- **Fuentes:** esct-1 (3/3), mate-1 (3/3), txt-7 (3/3), fin-6 (3/3), bug-8 (2/3).

**A7. «Quincenas» pinta de rojo, y la sugerencia dice «faltan», por algo que es solo de cuándo llega la plata**
- **Qué pasa:** si el mes cuadra, lo que falta en una quincena lo cubre un pago de la otra.
  - Sin ingreso en esa quincena: la tabla la pinta en rojo, sin explicación, y el coach calla (por la regla del spec).
  - Con algo de ingreso en las dos: el coach dice «faltan», aunque el consejo es el mismo.
  - Un Uber de ₡5,000 por semana hace aparecer la alarma. Cobrar la misma plata repartida da más alarma, no menos.
- **Caso:**
  - Todo el que viene de Homecoming tiene el salario «al mes». Nidia (día 30) ve «Del 1 al 15 · Entra ₡0 · Queda −₡290,000» en rojo todos los meses.
  - Gabriela y Óscar ven −₡834,417 y, al lado, «Te quedan ₡10,167, ponelo a una deuda».
  - En el ejemplo, el salario de Luis del 30 cubre el 1 al 15, pero la sugerencia dice «faltan ₡343,125».
- **Arreglo:**
  - En `qView()`, si el mes cuadra, el «Queda» negativo va sin rojo, con una nota: «Lo del 1 al 15 se paga con lo que llega el {día}: guardá {x} de ese pago.»
  - `c_q` con esa misma frase (no «faltan») y la misma regla haya o no ingreso en esa quincena.
  - {x} redondeado hacia arriba a ₡1,000.
- **Tipo:** decisión (D1).
- **Fuentes:** txt-1 (3/3), bug-17 (3/3), txt-17 (3/3), fin-7 (3/3), esct-7 (2/3).

### Media

**M1. El sobre y la sugerencia no ven el aguinaldo que llega ese mismo mes**
- **Qué pasa:** el aguinaldo suma a «Entra» y a «Queda» en diciembre, pero no al sobre.
- **Caso:**
  - Carlos, en diciembre: entran ₡1,400,000, «Queda ₡717,083», «Sobre −₡341,250». Le piden ₡114,000 al mes, y el aguinaldo (₡700,000) cubre el hueco con ₡358,750 de sobra.
  - De enero a marzo el sobre sigue en rojo, como si el marchamo no se hubiera pagado.
- **Arreglo:** si el aguinaldo de ese mes cubre el hueco, decirlo como opción. Dejar el sobre como está y agregar una nota en diciembre.
- **Tipo:** decisión (D4). Así lo define hoy el spec, así que no es un error de cuenta. Ojo: la app ya reparte el aguinaldo en `agui_plan` (index.html), sin mirar los gastos de diciembre. Si las dos sugieren a la vez, el aguinaldo queda comprometido dos veces.
- **Fuentes:** txt-2 (3/3), bug-10 (3/3), fin-2 (3/3), esct-4 (2/3), escl-7 (2/3). txt-16 (1/3) es el mismo tema en la tabla.

**M2. En pareja, a uno le queda en rojo con el reparto elegido y nadie lo dice; «le pasa» pide más de lo que gana**
- **Qué pasa:** `coach()` solo mira el total del hogar. La línea de cuentas sale en negrita aunque sea imposible.
- **Caso:**
  - Óscar queda en −₡42,408 y «le pasa ₡212,408 a Gabriela».
  - Con «Otro 70 %», Adrián queda en −₡58,825.
  - Con mitad y mitad, Mauricio pone el 133 % de lo que gana.
  - «Diego le pasa ₡370,000», y Diego gana ₡350,000. «Rosa le pasa ₡10,000», y Rosa gana ₡0.
  - Al lado: «Te quedan ₡…, ponele a una deuda».
- **Arreglo:**
  - Regla nueva, después de «falta plata»: «Con este reparto, a {b} le faltan {x} al mes. Te sugiero probar «Según lo que gana».»
  - Si a alguien le toca más de lo que gana, la línea de cuentas va en condicional.
- **Tipo:** decisión (D8). Hoy el spec no tiene esta regla; por eso un verificador la marcó dudosa.
- **Fuentes:** esct-6, escl-9, txt-5, fin-9 (2/3 cada uno). txt-6 (0/3) es el mismo.

**M3. Cuando uno no gana: «Rosa el —», una nota falsa y Rosa en rojo**
- **Qué pasa:** `splitLine()` pone «—» si alguien gana ₡0. La nota «así los dos ponen el mismo porcentaje» sale igual.
- **Caso:**
  - «Manuel pone el 74 % de lo que gana y Rosa el —: Manuel ₡340,000 y Rosa ₡0.»
  - Si ninguno gana: «Cada uno pone el — de lo que gana…».
  - La tarjeta de Rosa dice «Le queda −₡5,000» (su celular) en rojo.
  - Pasa en hogares comunes: hermanos que cuidan a la mamá, uno sin trabajo.
- **Arreglo:** una frase propia cuando uno gana 0 y otra cuando ninguno gana. Esconder `split_note` si alguien gana 0 o si el reparto no es «Según lo que gana».
- **Tipo:** decisión (D9).
- **Fuentes:** escl-8 (3/3), mate-4 (3/3), bug-13 (3/3), fin-10 (2/3). txt-13 (1/3) es el mismo.

**M4. Sin ingreso anotado, no dice que falta: sugiere empezar un ahorro**
- **Qué pasa:** `c_short` exige `C.inc > 0`, así que cae en las reglas de ahorro.
- **Caso:**
  - A Kevin lo despidieron: le faltan ₡473,000 y el coach le dice «Te sugiero empezar un ahorro de emergencia… ₡5,000 por quincena».
  - Con una fila de ahorro: «Antes de abonar a una deuda…», sin deudas.
  - Con un marchamo: «apartar ₡60,000 más».
  - Pasa en 92 de 512 escenarios.
- **Arreglo:** una primera regla para cuando no entra nada.
- **Tipo:** decisión (D7).
- **Fuentes:** escl-3 (3/3), mate-5 (3/3), bug-7 (2/3), txt-11 (2/3), fin-8 b (3/3).

**M5. «₡5,000 por quincena» está fijo en el texto**
- **Qué pasa:** `c_fund` no mira lo que queda, cada cuánto cobra la persona, su moneda ni lo que ya tiene ahorrado.
- **Caso:**
  - A Doña Chila le quedan ₡6,500 al mes y le piden ₡10,000. A Doña Hilda le quedan ₡2,000.
  - A quien cobra por semana le habla «por quincena».
  - Con la app en $, la pantalla sale en $ y la frase en ₡.
  - Con ₡1,500,000 ahorrados en Homecoming, dice «empezar un ahorro»: `fromApp()` no lee `fund.balance`.
- **Arreglo:** la frase con {x} y {cada}, montos con `money()`. No sale si lo que queda es ₡0 o menos. Leer `APP.fund.balance`.
- **Tipo:** decisión (D10).
- **Fuentes:** escl-11, esct-10, txt-12, fin-8 (3/3 cada uno).

**M6. «Según lo que gana» puede decir dos porcentajes distintos**
- **Qué pasa:** redondea cada porcentaje por separado, en doble precisión. 36,4999… queda en 36 y 36,5 en 37.
- **Caso:**
  - Ana ₡350,000 y Luis ₡650,000, con ₡365,000 de los dos: «Ana pone el 36 % de lo que gana y Luis el 37 %». Los dos ponen 36,5 %.
  - Salió en 317 combinaciones de montos redondos. Contradice justo lo que promete la opción.
- **Arreglo:** en `splitLine()`, con reparto «ingreso» y los dos con ingreso, un solo porcentaje: `Math.round(shared*100/(ing1+ing2))`, siempre con `split_same`.
- **Tipo:** bug. Es una de las dos fallas de `presupuestocheck.py`.
- **Fuentes:** esct-5 (3/3), mate-3 (3/3).

**M7. La sugerencia del sobre no se puede cumplir dentro de la página**
- **Qué pasa:** el sobre solo suma «Ya tengo apartado» y la fila automática (÷ 12), que no se puede editar. Si la persona agrega una fila de Ahorro «para el marchamo», el aviso no cambia y lo que queda baja.
- **Caso:** Karla. Antes: «apartar ₡15,000 más», con ₡67,000 que quedan. Agrega la fila de ₡15,000: el mismo aviso, palabra por palabra, y ahora quedan ₡52,000.
- **Arreglo:** un campo «Aparto de más cada mes para los gastos del año», que suma al sobre y a la fila automática.
- **Tipo:** decisión (D5).
- **Fuentes:** txt-10 (3/3), fin-4 (3/3).

**M8. «Empezar con mis números» saca los gastos de cada año que ya se pagaron este año**
- **Qué pasa:** `fromApp()` filtra con `!y.paid`, mientras la app solo saca los de «una sola vez» ya pagados.
- **Caso:**
  - El marchamo de enero, pagado, desaparece.
  - El apartado baja de ₡17,083 (lo que da la app) a ₡2,083.
  - «Te queda» sale ₡15,000 de más al mes, y enero de 2027 no trae el marchamo.
- **Arreglo:** `.filter(y=>!(y.once&&y.paid))`, y `Math.round` por gasto ÷ 12, como `yearlyMonthly()`. Probado: da ₡17,083.
- **Tipo:** bug.
- **Fuentes:** bug-5 (3/3).

**M9. El apartado de los gastos del año lo «paga» siempre la persona 1, y cambia quién le pasa a quién**
- **Qué pasa:** la fila automática es fija, `{de:0, paga:1}`: siempre de los dos y la paga la persona 1. No se ve ni se puede cambiar.
- **Caso:**
  - Con mitad y mitad y nada más elegido: «Randall le pasa ₡12,500 a Priscilla», solo por esa fila.
  - Dayana pone el 31 % de la pensión de aguinaldo de la hija de Minor. «Minor le pasa ₡53,621»; con cada gasto con su dueño serían unos ₡43,000.
- **Arreglo:** «Es de» en cada gasto del año, y un selector «El sobre lo guarda» en la fila automática, que se vea en su subtítulo.
- **Tipo:** decisión (D12).
- **Fuentes:** esct-12 (3/3), escl-10 (2/3).

**M10. A quien cobra por semana le falta plata en los meses de 4 pagos, y la app dice que le sobra**
- **Qué pasa:** semana × 52 ÷ 12 es un promedio. `months()` muestra lo mismo los 6 meses.
- **Caso:** Josué, ₡95,000 por semana. Ve +₡11,667 los seis meses. Noviembre, diciembre, febrero y marzo traen 4 viernes: le faltan ₡20,000 cada uno. Octubre y enero traen 5: le sobran ₡75,000.
- **Arreglo:** contar los pagos reales de cada mes (suponer viernes), o al menos basar la sugerencia en 4 pagos y poner una nota.
- **Tipo:** decisión (D14). El spec 6k define el ×52÷12.
- **Fuentes:** fin-11 (2/3).

**M11. De noche no se ve cuál pestaña u opción está elegida**
- **Qué pasa:** `.seg button.on` usa `--card`, que de noche es más oscuro que la barra.
- **Caso:** fondo 1.05:1 y letra 1.34:1. «El mes» y «Según lo que gana» apenas se distinguen. El lector de pantalla tampoco dice cuál está elegida.
- **Arreglo:** copiar la regla de index.html (`color:var(--cta)`, borde `var(--hair)`) y agregar `aria-pressed` o `aria-selected`.
- **Tipo:** bug. Usa tokens y un patrón ya aprobados en la app, sin tocar la paleta.
- **Fuentes:** esct-13, escl-13, ui-6 (3/3 cada uno).

**M12. A 320 px, un monto de 7 cifras pierde el último dígito y las opciones se cortan**
- **Qué pasa:** la fila abierta tiene dos columnas fijas.
- **Caso:**
  - «1,850,000» se ve «1,850,00», y se puede leer como ₡185,000.
  - Se ve «Mitad y mit» y «Por quince».
  - Con nombres de 20 letras se cortan a todos los anchos.
- **Arreglo:** por debajo de 360 px, `.row .top` y `.row .opts` en una columna.
- **Tipo:** bug. Choca con la regla de diseño «nada fuera de pantalla a 320». Medido con Liberation Sans; en el iPhone (SF) no se midió.
- **Fuentes:** ui-3 (2/3), ui-4 (2/3).

**M13. «Quitar» borra la fila sin preguntar y sin deshacer, y es un botón chico**
- **Qué pasa:** «Quitar» mide 38 × 36 px y queda a 4 px de «Listo». Las pestañas miden 40 px.
- **Caso:** un toque de más en «Quitar» borra la fila (nombre, monto y a quién le toca) y no hay cómo recuperarla.
- **Arreglo:** 44 px y más espacio entre los dos botones. Un «Deshacer» corto, como en la app.
- **Tipo:** decisión (D15), por el deshacer.
- **Fuentes:** ui-7 (3/3).

**M14. «Solo yo» sigue contando el salario de la pareja, pero no su aguinaldo**
- **Qué pasa:** `calc()` suma todos los ingresos, pero `months()` suma el aguinaldo 2 solo en pareja.
- **Caso:** el ejemplo pasado a «Solo yo» sigue entrando ₡1,470,000, pero el aguinaldo de diciembre baja a ₡850,000. El CSV dice «Casa;Celular de Luis;12000;Ana».
- **Arreglo:** una sola regla (D13).
- **Tipo:** decisión pequeña.
- **Fuentes:** bug-11 (2/3).

**M15. Las deudas que trae de la app usan el mínimo del contrato y no lo que el banco cobra**
- **Qué pasa:** `fromApp()` usa `x.min` y no `dueMin()`.
- **Caso:** una tarjeta casi pagada (saldo ₡10,000, mínimo ₡55,500). Deudas da ₡220,500 contra ₡175,300 en la app. El error va hacia el lado prudente, pero el número no cuadra con Homecoming.
- **Arreglo:** usar la regla de `dueMin` (index.html:1169) y calcular «Lo de más a tu plan» contra esa suma. Probado: da [10,300 y 165,000].
- **Tipo:** bug.
- **Fuentes:** bug-6 (3/3).

### Baja

**B1. «Te quedan ₡1… ponele a una sola deuda, la primera de tu plan»**
- **Qué pasa:** `c_extra` sale con cualquier sobrante mayor que ₡0.50. Habla de un plan que no existe si los datos no vienen de Homecoming. No dice cuál deuda ni, en pareja, de quién es.
- **Caso:** «Te quedan ₡1»; «Te quedan ₡300»; la Dra. Adriana no sabe si es la hipoteca o el carro.
- **Arreglo:** un monto mínimo y nombrar la deuda (D11).
- **Tipo:** decisión.
- **Fuentes:** escl-12, esct-11, fin-9 (2/3 cada uno). txt-23 (0/3) es el mismo.

**B2. Las pantallas no suman entre sí por ₡1**
- **Qué pasa:** cada total se redondea por separado.
- **Caso:** ₡433,333 − ₡400,000 − ₡25,417 da ₡7,916, y «Te queda» dice ₡7,917. Lo mismo pasa en Quincenas y en el CSV.
- **Arreglo:** pasar a colones enteros antes de sumar: ingreso al mes por fila, fila automática y mitades de quincena.
- **Tipo:** bug. Es la otra falla de `presupuestocheck.py` (`csv.suma_ingresos`).
- **Fuentes:** bug-15 (2/3). mate-7 (0/3) es el mismo.

**B3. En pareja sin nombres: «Yo pone» y «Pareja le pasa ₡133,333 a Yo»**
- **Qué pasa:** `who()` usa «Yo» y «Pareja» dentro de frases en tercera persona.
- **Caso:** si lo lee la persona 2, «Yo» se puede entender como ella misma, y la dirección del pago al revés.
- **Arreglo:** en pareja, «Persona 1» y «Persona 2» por defecto.
- **Tipo:** decisión de texto (D11).
- **Fuentes:** bug-14 (2/3). txt-19 (0/3) es el mismo.

**B4. Los campos no tienen nombre accesible**
- **Qué pasa:** `<label>` sin `for`. Solo `sobreIni` y `pct1` tienen nombre. Hay seis «+ Agregar» iguales.
- **Caso:** VoiceOver dice «campo de texto» sin decir cuál. Tocar «Al mes» no enfoca el campo.
- **Arreglo:** `id` + `label for`, o el input dentro del label. `aria-label` en «+ Agregar» con el nombre del grupo.
- **Tipo:** bug.
- **Fuentes:** bug-28 (3/3), ui-5 (3/3).

**B5. Una fila que se abre al pie de la pantalla deja el campo y «Listo» fuera de vista**
- **Qué pasa:** el foco usa `preventScroll:true`.
- **Caso:** a 320 px, «Listo» termina en 789 px y la pantalla mide 568.
- **Arreglo:** `row.scrollIntoView({block:'nearest'})` después de abrir.
- **Tipo:** bug.
- **Fuentes:** ui-9 (2/3).

**B6. La fila automática parece tocable, y su letra chica queda en 3.6:1 de día**
- **Qué pasa:** tiene la misma forma que las filas que se tocan y `opacity .85`.
- **Caso:** está justo debajo de «Tocá una fila para cambiarla», y tocarla no hace nada.
- **Arreglo:** quitar la opacidad y marcarla distinto. El texto «Se calcula sola» va al spec.
- **Tipo:** bug, más un texto a aprobar.
- **Fuentes:** ui-12 (2/3).

---

## 2. Duplicados unidos

| Problema | Ids |
|---|---|
| A1 montos ×100 | bug-1, escl-5, bug-12, escl-14, txt-14, bug-19 |
| A2 toque perdido y foco | bug-2, ui-1, bug-3, ui-2 |
| A3 recortar lo que no se puede | escl-1, escl-2, txt-4, fin-1 (+ mate-6, bug-21) |
| A4 sobre imposible o corto | esct-2, esct-3, escl-6, mate-2, bug-9, bug-10, txt-3, txt-8, txt-9, fin-2, fin-5 |
| A6 orden | esct-1, mate-1, bug-8, txt-7, fin-6 |
| A7 quincena en rojo | txt-1, bug-17, txt-17, fin-7, esct-7 |
| M1 aguinaldo | txt-2, bug-10, fin-2, esct-4, escl-7 (+ txt-16) |
| M2 pareja en rojo | esct-6, escl-9, txt-5, fin-9 a (+ txt-6) |
| M3 «el —» | escl-8, mate-4, bug-13, fin-10 (+ txt-13) |
| M4 sin ingreso | escl-3, mate-5, bug-7, txt-11, fin-8 b |
| M5 ₡5,000 fijo | escl-11, esct-10, txt-12, fin-8 (+ bug-26) |
| M6 dos porcentajes | esct-5, mate-3 |
| M7 no se puede cumplir | txt-10, fin-4 |
| M9 fila automática | esct-12, escl-10 (+ fin-15) |
| M11 noche | esct-13, escl-13, ui-6 |
| B1 c_extra | escl-12, esct-11, fin-9 b y c (+ txt-23) |
| B2 ₡1 | bug-15 (+ mate-7) |
| B3 «Yo pone» | bug-14 (+ txt-19) |
| B4 etiquetas | bug-28, ui-5 |

---

## 3. Dudosos que vale la pena decidir, y lo refutado

### Dudosos (ciertos, pero sin daño probado o fuera del spec). Una línea cada uno.

- **«Monto» del ingreso sin decir «lo que te llega»** (esct-8, fin-12; 0/3). Con el bruto o con un préstamo rebajado por planilla, se cuenta mal. Vale cambiar la etiqueta y poner una pista (D-extra 1).
- **Salario escolar** (esct-9, fin-14; 0/3). No hay dónde anotarlo, y los útiles de febrero salen en rojo al sector público. Es una función nueva (D-extra 2).
- **Ingreso que varía** (esct-15, fin-13; 0/3). Horas extra, comisiones o Uber cuentan como plata segura. Para después de la beta.
- **«Este mes faltan» para un faltante de todos los meses, sin acumulado en «6 meses»** (fin-3; 0/3). Entra con A3 («Cada mes») y con una línea de total.
- **Pago mensual con adelanto quincenal** (esct-14; 0/3). Una pista bajo «Cada cuánto» para el sector público.
- **CSV sin gastos del año, aguinaldo, apartado ni traspaso** (esct-17, bug-23; 0/3). El spec no lo pide, pero sirve para rehacerlo en Excel.
- **CSV con fórmulas de Excel en los nombres** (bug-22; 0/3). Los nombres los escribe la misma persona; poner un apóstrofo cuesta poco.
- **Falta `touch-action: manipulation`** (bug-27; 1/3). Chromium no lo puede ver, pero la app ya lo arregló en v7.12 y A2 obliga a tocar dos veces. Vale copiarlo ya.
- **Borrador guardado incompleto: la página queda en blanco** (bug-4; 0/3). Hoy no le llega a nadie. `Object.assign(blank(),D)` cuesta poco y cubre un cambio de forma futuro.
- **«Mitad y mitad» quiere decir dos cosas** (txt-18; 0/3). La quincena y el reparto. Propuesta: «En las dos quincenas».
- **En «Otro», «Daniela pone 60» y «el 40 % de lo que gana»**, y `split_note` sale siempre (txt-15; 0/3). Mostrar la nota solo cuando aplica.
- **«Te queda» sin porcentaje** (txt-27; 0/3). El spec pide «el porcentaje de cada uno».
- **Tono** (fin-17, txt-26; 0/3). «Preguntá en el banco» deja fuera la cooperativa y la asociación. «Te sugiero» sale dos veces seguidas.
- **`c_default` a quien no tiene deudas** (bug-18, txt-22; ≤1/3). No aplica y no daña. Sale solo si hay deudas.
- **Tarjeta de crédito contada dos veces** (fin-18; 0/3). Una línea de ayuda en Deudas.
- **Un gasto del año nuevo arranca en diciembre** (fin-19; 0/3). El selector está a la vista. «Revisión técnica (Riteve)» en el ejemplo.
- **«Gastos del año» cuenta como ahorro en la barra** (fin-15; 0/3). Es una convención defendible.
- **Signos y ceros** (bug-24, escl-16, txt-21, bug-16; ≤1/3). «Te falta −₡65,000», «−₡0», «Te falta ₡0» en rojo. Es cosmético y cuesta poco.
- **Montos sin redondear en las sugerencias** (escl-18, fin-16; 0/3). «guardar ₡343,125». Queda resuelto con la frase nueva de A7.
- **Nombres con llaves** (bug-20, escl-15; 0/3). «{b}» se reemplaza dentro de las frases. Se arregla con un reemplazo en una sola pasada, sin lookbehind.
- **Montos absurdos** (bug-25; 0/3). ∞, NaN y «5000 %» sin coma.
- **Textos partidos en dos líneas** (esct-18, escl-17, ui-13; 0/3). «6 / meses» a 320 px y «(100 / %)».
- **Pantalla, detalles** (ui-8, ui-10, ui-11, ui-14, ui-15, ui-16; ≤1/3):
  - ui-8: Shift+Tab deja elementos tapados por las pestañas.
  - ui-10: bordes de campos y filas por debajo de 3:1.
  - ui-11: `theme-color` fijo de noche e ignora el tema de Homecoming.
  - ui-14: la tabla de 6 meses queda apretada a 320 px.
  - ui-15: el segmento «Gastos» de la barra casi no se ve de día.
  - ui-16: `confirm()` nativo al empezar de nuevo; cambiarlo cuando entre a la app.
- **«(50 %)» en las dos tarjetas con montos distintos** (esct-16; 0/3). Es redondeo correcto.

### Refutado (para no volver a revisarlo)

- **txt-20:** «ninguno de los dos porcentajes dice de qué es». Falso: uno dice «de lo que gana» y el otro «de lo de los dos». Un voto refutado y dos dudosos.
- **«El sobre ignora el aguinaldo» como error de cuenta:** no lo es. Así lo define el spec. Queda como decisión (M1, D4).
- **fin-3, «la tabla tapa el faltante con el aguinaldo»:** exagerado. Cinco de seis meses salen en rojo.
- **txt-16, «la misma plata se cuenta dos veces en diciembre»:** no. El sobre es un saldo que se arrastra. Lo que falta es la nota del aguinaldo.
- **fin-17, «todas las sugerencias empiezan con Te sugiero»:** falso. Solo algunas lo llevan.
- **fin-12 y fin-13, las cifras de CR** (10,83 % de la CCSS, 38,2 % de informalidad): nadie las verificó, y la informalidad no mide ingreso que varía. No sostienen ningún hallazgo.
- **Pistas de la ronda anterior:**
  - Seis se confirman: el sobre ignora el aguinaldo (M1); pide más de lo que queda (A4); la quincena sin ingreso sale en rojo (A7); «Rosa el —» (M3); «recortar el súper», que en realidad es peor porque puede ser la pensión (A3); «₡5,000 por quincena» a quien cobra por semana (M5).
  - La séptima, «montos sin redondear», queda dudosa por cosmética.

---

## 4. Estado de la matemática

**Sí cuadra.** El motor coincide con el spec en todos los escenarios.

- **Prueba independiente** (`pruebas/presupuestocheck.py`, commit d619bdd): la volví a correr hoy y dio lo mismo que las 3 corridas del agente.
  - 512 escenarios: 500 al azar (semilla 60929) y 12 fijos con la cuenta a mano.
  - 40,869 comparaciones contra un modelo con fracciones exactas: diferencia **₡0.0** en `calc()`, `quincenas()`, `months()`, el reparto (gana, lo suyo, paga, le toca, le pasa), las invariantes y el ejemplo del spec (55,6 %, 33,3 % y 46,7 %).
  - Los 12 fijos coinciden con la cuenta a mano, a menos de ₡0.004.
  - En 20 escenarios con pantalla y CSV: ningún NaN, Infinity ni undefined, y la coma de miles en todos los montos.
  - Cero errores de consola.
- **Los 16 hogares, a mano:** los 8 típicos y los 8 al límite cuadran al colón con `calc()`, `quincenas()`, `months()` y la pantalla.
- **La prueba sale con error (exit 1) por 2 fallas.** El commit decía 3; hoy son 2:
  - `split.porcentaje` (F7): dice «51 % y 50 %» cuando los dos ponen el 50,5 %. Es M6.
  - `csv.suma_ingresos` (F11): ₡1 entre las filas de ingreso y «Entra». Es B2.
- **Desajustes con Homecoming** (no son del motor, son de cómo trae los datos):
  - Los gastos de cada año ya pagados salen del apartado (M8): ₡15,000 al mes de diferencia.
  - Las deudas casi pagadas usan el mínimo del contrato (M15): hasta ₡45,200 de más.
- **Lo que la prueba cuenta como «hallazgo» (no es falla de cuenta):**
  - Orden del coach cambiado: 5 escenarios.
  - Sin ingreso no dice que falta: 92.
  - La sugerencia del sobre no alcanza: 4.
  - «el —»: 225.
  - «empezando por «»»: 2.
- **Corrección a la ronda de mate:** el agente escribió que «la sugerencia pide más de lo que queda» no salió en ningún escenario donde el mes cuadra. En los 500 al azar no salió, pero en casos armados sí, confirmado 3 de 3: Carlos, ₡114,000 con ₡17,083. **Propuesta:** agregar a la prueba fijos para `y ≤ lo que queda`, el orden del coach, el pago mensual que cubre la otra quincena y un gasto del año de este mes.

---

## 5. Texto propuesto para el spec 6k: decisiones de Wilmer

> **Revisión del borrador (2026-09-29).** 16 hogares, 512 escenarios de matemática, 4 revisiones y 3 verificadores. La matemática cuadra. Lo que falla es el «Te sugiero», la quincena y la pareja. Antes de tocar código hacen falta estas decisiones. Todo es borrador y solo en español.
>
> **Arreglos sin decisión** (entran con la próxima versión del borrador):
> - leer montos con coma o punto decimal como la app;
> - no re-dibujar la página al escribir, para que el primer toque funcione;
> - «Empezar con mis números» igual que la app: gastos de cada año y lo que el banco cobra;
> - un solo porcentaje con «Según lo que gana»;
> - colones enteros antes de sumar;
> - pestaña elegida visible de noche, con el patrón de la app;
> - a 320 px, los campos en una columna;
> - etiquetas accesibles;
> - abrir una fila la trae a la vista;
> - `touch-action` como en la app.
>
> **D1. Quincenas.** Si el mes cuadra, lo que falta en una quincena lo cubre un pago de la otra. ¿Se dice como faltante o como acomodo?
> Recomiendo: como acomodo, sin rojo, y con la misma regla haya o no ingreso en esa quincena. Frase: «Lo del {1 al 15} se paga con lo que llega el {día}. Te sugiero guardar {x} de ese pago.» ({x} redondeado hacia arriba a ₡1,000). Va después del sobre, como ya dice el spec.
>
> **D2. Cuando falta plata.** ¿Se nombra un gasto a recortar?
> Recomiendo: no nombrar ninguno. Frase: «Cada mes faltan {x}.» Si hay filas voluntarias (ahorro que no es de emergencia, «Lo de más a tu plan»), agregar: «Lo que apartás para {lista} suma {y}: es lo primero que se puede mover.» Si no hay: «Si una cuota no cabe, conviene hablar con quien te prestó antes de atrasarte.» Nunca nombrar comida, casa, familia y salud, ni una deuda.
>
> **D3. Cuánto apartar para el sobre.** Recomiendo: el monto que deja todos los meses en ₡0 o más (el mayor de lo que falta ÷ meses), nombrando cada gasto con su mes.
> - Un pago que viene el mes que viene: «En {mes} faltan {x} para {name}.»
> - Si no cabe en lo que queda: «Con lo que te queda ({left}) no alcanza para {name} en {mes}: faltan {x}. Te sugiero preguntar si se puede pagar en partes.»
> - Si no: «Te sugiero apartar {y} más cada mes de aquí a {mes}.»
>
> **D4. Aguinaldo y sobre.** ¿El aguinaldo cubre los gastos del año de diciembre?
> Recomiendo: sí, como opción. «En diciembre te llega el aguinaldo ({a}). Si usás {x} de ahí para {name}, el sobre cuadra.» En «6 meses», una nota en diciembre; el sobre se queda como está.
> Hay que decidir junto con la tarjeta del aguinaldo de la app, para no comprometer la misma plata dos veces.
>
> **D5. Dónde se hace lo sugerido.** Recomiendo: un campo «Aparto de más cada mes para los gastos del año» que sume al sobre. La sugerencia dice dónde anotarlo.
>
> **D6. Un gasto del año de este mes.** Recomiendo: preguntar «{name} ({x}) vence este mes. ¿Ya lo pagaste?», con ✓ como en la app (6e8). Si no está marcado, el sobre empieza restándolo.
>
> **D7. No entra plata.** Recomiendo que sea la primera regla: «Anotá lo que entra para ver si alcanza.» Si hay ingresos anotados en ₡0: «Este mes no entra plata y salen {x}.»
> Más adelante, un campo «Lo que ya tengo ahorrado» para decir cuántos meses alcanza.
>
> **D8. En pareja, a uno no le alcanza.** Recomiendo una regla después de «falta plata»: «Con este reparto, a {b} le faltan {x} al mes. Te sugiero probar «Según lo que gana».»
> Si a alguien le toca más de lo que gana: «Para quedar a mano, {a} le pasaría {x} a {b}, pero con este reparto no le alcanza.»
>
> **D9. Uno de los dos no gana.** Recomiendo: «{b} no tiene ingreso anotado: {a} pone lo de los dos ({x}, el {pa} de lo que gana).» Si ninguno gana, no hay frase de porcentaje. La nota «así los dos ponen el mismo porcentaje» sale solo con «Según lo que gana» y los dos con ingreso.
>
> **D10. Ahorro de emergencia.** Recomiendo: «Te sugiero empezar un ahorro de emergencia, aunque sea pequeño. {x} {por semana | por quincena | al mes} ya cuenta.»
> - {x} = lo menor entre el 2 % de lo que entra y la mitad de lo que queda, redondeado a ₡1,000.
> - La unidad sale del ingreso principal; el monto, en la moneda de la persona.
> - No sale si queda menos de ₡1,000.
> - Si Homecoming ya tiene ahorro, decir cuánto tiene y no «empezar».
>
> **D11. Sobra plata.** Recomiendo:
> - Solo con ₡5,000 o más.
> - Con datos de Homecoming, «a una sola deuda, la primera de tu plan ({name})»; sin ellos, «a una sola deuda».
> - En pareja, decir de quién es.
> - «Antes de abonar, conviene preguntar donde tenés la deuda si cobran comisión.»
> - Sin deudas, no hay tarjeta.
> - En pareja sin nombres: «Persona 1» y «Persona 2».
>
> **D12. Gastos del año en pareja.** Recomiendo: «Es de» en cada gasto del año (uno, otro o los dos) y «El sobre lo guarda {a}» en la fila automática. Por defecto, la persona 1, pero a la vista.
>
> **D13. «Solo yo» con datos de pareja guardados.** Recomiendo: contar solo lo de la persona 1 y lo de los dos, y guardar lo de la persona 2 sin borrarlo por si vuelven a «En pareja».
>
> **D14. Pago por semana.** Recomiendo: en «6 meses», contar los viernes de cada mes (suponer viernes). La sugerencia usa el mes de 4 pagos. Nota: «Hay meses con 4 pagos: en esos te entran {x}.»
>
> **D15. Quitar una fila.** Recomiendo: «Deshacer» por unos segundos, como en la app. Botones de 44 px.
>
> **Orden de «Te sugiero», si se aprueba todo:** no entra plata → falta plata → gasto del año de este mes → en pareja a uno no le alcanza → el sobre no alcanza (con el aguinaldo) → acomodo entre quincenas → ahorro de emergencia → sobra plata y hay deudas. Una sola a la vez. Nunca felicita.
>
> **También para decidir (menores):**
> - La etiqueta del ingreso «Monto» → «Lo que te llega», con la pista «Si algo te lo rebajan por planilla, no lo anotés también abajo».
> - Un campo «Salario escolar (llega en enero)».
> - «Mitad y mitad» de la quincena → «En las dos quincenas».
> - El porcentaje de «Te queda».
> - El CSV con los gastos del año, el aguinaldo, lo apartado y quién le pasa a quién.

---

## Cómo llegué aquí

- **Supuse:**
  - El texto que me pasaron venía cortado a mitad de txt-8. Saqué los resultados completos (las 4 revisiones y las 15 verificaciones) del registro del workflow. Por eso están txt-9 a txt-27, fin y ui.
  - Conté como confirmado todo lo que tuvo 2 o 3 votos de «confirmado». Si un grupo de duplicados tiene al menos uno confirmado, lo di por confirmado.
- **Lo que más pesé:** que la persona pierda plata o tome una mala decisión por lo que dice la página. Por eso van arriba los montos ×100, la pensión alimentaria como «no fija», el sobre imposible y el gasto de este mes que no aparece. El toque perdido va en alta porque pasa en cada edición, aunque no mueve plata.
- **Dónde tengo dudas:**
  - A6 y A7. Mi lectura: la quincena corta no es un faltante sino un recordatorio de guardar, y como es permanente tapa todo lo demás. Eso lo concluí yo de los datos. Los verificadores confirmaron los síntomas por separado.
  - A2, M12 y lo de `touch-action` no se probaron en Safari real. Falta el iPhone de Wilmer.
  - Las cifras de CR que trajo la revisión de finanzas (CCSS, informalidad, BCCR) nadie las verificó en esta ronda. No las usé para decidir severidades.
- **Sesgos posibles:** las cuatro revisiones y los verificadores son modelos parecidos entre sí, así que pueden compartir puntos ciegos. Los hogares son inventados con montos «típicos»; ninguno salió de personas reales. Tiendo a proponer más reglas en el coach, y eso va contra la simpleza del producto: D7, D8 y D14 se pueden dejar para después de la beta.

Archivos: resultados completos en `presupuesto-ultra/sintesis/todo.json`, votos por hallazgo en `sintesis/fv.json`, mi corrida de la prueba en `sintesis/mate-corrida.txt`.
