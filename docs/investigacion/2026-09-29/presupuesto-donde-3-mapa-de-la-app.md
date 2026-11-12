# Mapa para las maquetas del presupuesto (rama claude/dreamy-faraday-wt46rh, v7.49)

No cambié nada del repo (`git status` limpio). No abrí ningún .xlsx y tampoco imprimí la línea `const WEBP=`. Los datos se cargaron con `S=sample();S.onboarded=true;S.toured=true;S.theme='light'`, con la fecha real del contenedor (martes 29/09/2026). Chromium 1194, sin errores de consola ni en la app ni en el borrador.

**Capturas** en `/tmp/claude-0/presu-proto/actual/`, a 390 px de ancho, 2×, página entera y tema claro. La barra de pestañas sale al pie:
- `1-hoy-claro-390.png` (1678 px de alto), `2-deudas-claro-390.png` (1977), `3-tu-plata-claro-390.png` (2478, la más larga), `4-progreso-claro-390.png` (2230).
- Hojas: `hoja-recibo-hasta-que-te-paguen-claro-390.png` y `hoja-lo-basico-claro-390.png`.
- Borrador del presupuesto:
  - `presupuesto-0-inicio-…`
  - `presupuesto-mis-numeros-{armar,el-mes,quincenas,6-meses}-…`, con los datos de la app
  - `presupuesto-ejemplo-pareja-{armar,el-mes,quincenas,6-meses}-…`

Scripts (fuera del repo): `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/mapa.py`, `shots.py` y `medir.py`. Todo lo que se extrajo del DOM está en `mapa.json`, en la misma carpeta.

---

## 1. Cada pestaña de arriba abajo (código: `vToday`, `vDebts`, `vSavings` + `moneyTop`, `vProgress`, en `app/index.html` ~l.1282–1428)

**Marco común:**
- Encabezado de 69 px: logo «homecoming» con la h-puerta, y a la derecha dos botones de 44×44, tema (sol/luna) y Ajustes (tuerca).
- Cada pestaña empieza con h1, `.lead` y el enlace «¿Cómo funciona esta pantalla?», que abre el recorrido de 2–4 consejos.
- Barra de 4 pestañas fija abajo.

### Hoy
1. h1 «Hola» (o «Hola, {nombre}»); debajo, «Hoy es martes 29 de septiembre.»
2. **Tarjeta de foco** (celeste con borde índigo, dibujo del amanecer):
   - eyebrow «Lo que sigue»; «Carro · ₡215,000»; «Vence el 20. Este mes ya pagaste ₡305,000 de ₡520,000.»
   - «Ya pagué» abre la hoja «Registrar el pago» (Monto total pagado, Intereses incluidos, Pólizas y cargos incluidos, Fecha).
   - «Me cayó plata extra» abre la hoja «Registrar un pago extra» (Monto, ¿A qué deuda fue?, Fecha).
   - Con todo pagado dice «Todo lo de este mes está pagado».
3. **«Tu deuda en horas de tu vida»**: «1,935 h», «₡16,220,000 · a ₡8,382 la hora», fila «Ya de vuelta en casa 58 h». No se toca y no tiene dibujo.
4. **«Tus próximos pasos»**:
   - Filas 01/02/03, como máximo 3. Si falta algo del arranque, sale además «X de 4 listos» con barra.
   - Posibles pasos: «Tu pago no cubre los intereses», «Armá tu plan», «Pagos de este mes», «Tus gastos básicos», «Empezá tu ahorro de emergencia», «Revisá una tasa», «Gastos que vienen una vez al año» (con «No tengo») y «Tu aguinaldo».
   - Con el ejemplo sale solo «Pagos de este mes · 1 por pagar, ₡215,000 en total.», que baja a la lista de pagos.
5. **«Hasta que te paguen»** (dibujo de la billetera):
   - «₡41,292», «Libres después de lo básico, deudas, ahorro y gastos del año, hasta el 24.» y «Ver de dónde sale ›».
   - Abre el **recibo** «Te quedan ₡41,292»:
     - Filas con «Cambiar»: «Te llega al mes» (lleva a Ajustes), «Lo básico (tu cálculo)» (hoja «Tus gastos básicos»), «Pago a deudas» (hoja «Cuánto pago al mes»), «Ahorro» (Ajustes) y «Gastos del año (una parte cada mes)» (tarjeta en Tu plata).
     - Cierra con «Te quedan hasta el 24», el «por día», las horas y la frase honesta.
   - Sin gastos básicos dice «Agregá tus gastos básicos para ver cuánto te queda.» con el botón «Agregar gastos básicos».
6. **«Pagos de este mes»** (dibujo del calendario):
   - Una fila por deuda: nombre › (abre la hoja de la deuda, eyebrow «Tu deuda»), «pagado el 5» o «vence el 20», monto, y ✓ o «Ya pagué».
   - Botón «Recordármelos en el calendario» (descarga el .ics) con su ayuda.
7. **Consejo** (borde punteado, dibujo de la taza): solo justo después de anotar un pago.

### Deudas
1. h1 «Deudas»; lead «Todo lo que estás pagando, en un solo lugar.»
2. Aviso «Armá tu plan» (solo si hace falta armarlo): «Hoy tu plan usa un solo total…»
3. **«Debés en total»** (reloj de arena): «₡16,220,000», «En 3 deudas. Son 1,935 horas de tu trabajo.», «Ver deuda por deuda ›». Abre la hoja «Lo que debés, deuda por deuda», con anillo y tabla.
4. **«Tu plan»** (balanza):
   - «₡520,000», «al mes, a tus deudas».
   - «Pagás ₡520,000 al mes, ₡84,500 más que los mínimos…» y «Primero Tarjeta BAC, la más pequeña. Queda en cero en unos 5 meses…».
   - Eyebrow «Orden de ataque» con dos chips: «La más pequeña primero» y «La más cara primero».
   - «¿Qué es cada camino? Bola de nieve · Avalancha»: cada término abre su hoja («La más pequeña primero» o «La más cara primero»).
   - Comparación de los dos caminos, y eyebrow «Cuánto va a cada deuda este mes» con filas que abren la hoja de la deuda, más «Suman ₡520,000…».
   - Botones: «Cambiar mi pago» (hoja «Cuánto pago al mes», campo «Además de los mínimos»), «¿Y si…?» (hoja «¿Y si…?») y «Revisar mi plan paso a paso» (Armá tu plan, pantalla completa).
5. **«Tus deudas»** (tarjetas):
   - Filas «Tarjeta BAC · mín. ₡55,500 · 36% · día 5 · ₡620,000 · 74 h ›», que abren la hoja de la deuda.
   - «+ Agregar una deuda» abre la hoja «Nueva deuda»: Nombre, Tipo, Saldo actual, Tasa anual %, Pago mínimo al mes, Día de pago (1–31), Pólizas al mes (opcional).

### Tu plata (id interno `savings`)
1. h1 «Tu plata»; lead «Lo que te queda, qué hacer cuando te pagan, y tus ahorros.»
2. **«Lo que te queda»** (billetera, el mismo dibujo de Hoy):
   - «₡41,292», «Por semana: unos ₡9,000, para lo que no está en lo básico.», «Ver de dónde sale ›».
   - Abre **el mismo recibo** que Hoy.
   - Si no alcanza, el eyebrow pasa a «No alcanza por».
3. **«Cuando te pagan, en este orden»**, con el subtítulo «Un orden sencillo para que la plata alcance.». Filas:
   - «Lo básico · Casa, comida, pasajes, recibos · ₡800,000»: abre la hoja «Tus gastos básicos».
   - «Tus deudas · Tu pago del mes, según el plan · ₡520,000»: lleva a Hoy, a «Pagos de este mes».
   - «Apartá para imprevistos · Apartado ✓ · ₡60,000» (en verde): abre la hoja «Agregué a mi ahorro».
   - «Gastos del año · Una parte cada mes · ₡28,708»: baja a su tarjeta en esta misma pestaña.
   - Al final, «Lo que te queda: unos ₡9,000 por semana.» y «El ✓ aparece solo cuando anotás el pago o lo que apartaste.»
4. **Consejo del día**: el eyebrow rota entre «Un consejo», «¿Sabías que…?» y «Esto es para vos». No tiene dibujo.
5. **«Ahorro de emergencia»** (chanchito):
   - «₡1,800,000», «2.2 meses de gastos básicos», barra con marcas «1 mes / 2 meses / 3 meses», «Siguiente paso: tres meses ₡2,400,000», «Te faltan ₡600,000… llegás en julio 2027.»
   - Botones: «Agregué» (hoja «Agregué a mi ahorro»), «Usé» (hoja «Usé mi ahorro») y «Entradas y salidas» (hoja del mismo nombre).
6. **«Una vez al año» / h2 «Gastos que vienen una vez al año»** (recibo):
   - «Apartá ₡28,708 al mes y ninguno te agarra desprevenido.»
   - Filas «Riteve · marzo · ₡14,500 · ₡1,208 al mes ›», que abren la hoja «Gasto del año» con «Ya lo pagué».
   - «+ Agregar un gasto anual» abre la hoja «Gasto anual»: Nombre, Monto, Mes en que se paga, ¿Cada cuánto?.
7. **«Tu aguinaldo» / h2 «Tu aguinaldo»** (avioncito; el título sale repetido):
   - «Llega a más tardar el 20 de diciembre…» y el campo «Monto del aguinaldo» dentro de la tarjeta, sin hoja.
   - Debajo: «Con ₡1,450,000, te sugiero: ₡600,000 a tu ahorro, ₡595,000 a Tarjeta BAC, y ₡255,000 para vos. Diciembre también es para vivir.»

**Lo que se repite en Tu plata:**
- «Lo que te queda» es el mismo número y la misma hoja que «Hasta que te paguen» de Hoy.
- La fila «Tus deudas» manda a Hoy.
- La fila «Gastos del año» apunta a una tarjeta de la misma pestaña.
- «Apartá para imprevistos» hace lo mismo que «Agregué».
- Son 6 tarjetas y cerca de 3 pantallas de largo.

### Progreso
1. h1 «Progreso»; lead «Cada pago que registrás trae horas de vuelta.»
2. **Tarrito** (tarjeta héroe sin eyebrow): «58 h», «horas en casa», «Tu tarrito hacia Un mes de tu vida», «18 de 133 horas…».
3. **«Cuánto del camino llevás»** (lámpara): barra, «₡492,000 pagados de ₡16,712,000 · 3% del camino», «Semanas con pagos 5», «Pagos registrados 5». No se toca.
4. **«Logros»**:
   - «9 de 26» con barra.
   - Siete grupos: «Para arrancar», «Al día», «Tu colchón», «Plata extra», «Horas a casa», «Deudas saldadas», «Sorpresas».
   - La lista tiene su propio scroll (máximo 460 px). Cada sticker abre su hoja.
5. **«Historial de pagos»**: «Deshacer el último pago» (confirmación) y filas «Préstamo Popular · 2026-09-15 · ₡165,000 · 8 h ›», que abren la hoja de la deuda.

---

## 2. Qué hace hoy `app/presupuesto.html`

Es una página aparte, «Borrador PRO», solo en español y sin barra de pestañas de la app.
- Guarda en `homecoming.v7.presupuesto-borrador` y **solo lee** `homecoming.v7.proto`, la llave de la app. Nunca escribe de vuelta.
- No entra en el respaldo ni se sincroniza.
- «Empezar de nuevo» usa `confirm()` del navegador, cuando la regla de la app es usar hoja propia.

**Inicio:**
- «Tu presupuesto»; lead «Lo que entra, lo que sale y quién pone qué. Como tu hoja de Excel, pero sin fórmulas.»
- Tarjeta celeste: «Borrador para ver…» y «Empezamos con lo que anotaste en Homecoming en este teléfono.»
- Botones «Empezar con mis números» (solo si hay datos de la app) y «Ver un ejemplo de pareja».

**Cuatro pestañas internas**, un control segmentado que queda pegado arriba: «Armar · El mes · Quincenas · 6 meses». Al pie, el enlace «Empezar de nuevo».

**Armar:**
- **«¿Quiénes?»**: «Solo yo | En pareja», con «Tu nombre» y «Tu pareja».
- **«Lo que entra»**:
  - Filas con Qué es, Monto, De quién, Cada cuánto («Al mes / Por quincena / Por semana») y «Día que llega» (solo si es al mes). Botón «+ Agregar un ingreso».
  - Sub-bloque «Aguinaldo (llega en diciembre)», con un campo por persona.
- **«Lo que sale»**, con la ayuda «Tocá una fila para cambiarla.»:
  - Seis grupos con su total: Casa, Comida, Transporte, Familia y salud, Deudas, Ahorro.
  - Cada fila es compacta (nombre, «De los dos · lo paga Ana · Del 1 al 15», monto).
  - Al abrirla muestra Qué es, Al mes, Es de, Lo paga, Sale («Del 1 al 15 / Del 16 al fin / Mitad y mitad»), «Listo» y «Quitar». Cada grupo tiene «+ Agregar».
  - En Ahorro hay una fila automática punteada: «Gastos del año (apartado) · {lista}: {total} al año ÷ 12».
- **«Gastos que vienen una vez al año»**: filas de nombre, mes y monto; «+ Agregar un gasto del año»; y el campo «Ya tengo apartado para esos gastos».

**El mes:**
- Tarjeta héroe «Te queda» o «Te falta», con el número grande en verde.
- Barra apilada con leyenda: Gastos (albaricoque), Deudas (índigo) y Ahorro (verde), cada uno en % de lo que entra.
- Tabla Entra / Gastos / Deudas / Ahorro / Te queda.
- Tarjeta **«Te sugiero»** con borde izquierdo albaricoque.
- En pareja, además:
  - **«Quién pone qué»**: «Según lo que gana | Mitad y mitad | Otro», y la línea «Cada uno pone el 58 % de lo que gana para lo de los dos: Ana ₡496,267 y Luis ₡361,983.»
  - Una tarjeta por persona: Gana, Lo suyo, Su parte (58 %), Le queda.
  - **«Lo que pagó cada uno contra lo que le tocaba»**: «{B} le pasa {x} a {A} cada mes» o «Están a mano».
- «Descargar para Excel»: CSV con punto y coma y marca UTF-8.

**Quincenas:** «Del 1 al 15» y «Del 16 al fin de mes», cada una con Entra / Sale / Queda, más una nota y «Te sugiero».

**6 meses:** tabla Mes / Entra / Queda / Sobre del año. Diciembre suma el aguinaldo. Nota: «Sale lo mismo todos los meses… Todavía no sabe cuándo termina cada deuda.» Y «Te sugiero».

**Cómo calcula:**
- Al mes: quincena × 2, semana × 52 ÷ 12, y todo se redondea a colones.
- Lo que queda = entra − gastos − deudas − ahorro.
- La parte de cada uno en pareja se redondea una sola vez.
- Las quincenas se asignan por el día que llega el ingreso; «mitad y mitad» se parte con piso y resto.
- El sobre = lo que ya estaba apartado + (apartado mensual − lo que se paga ese mes).
- «Te sugiero» usa la primera regla que aplique: falta plata → sobre en rojo (el peor mes) → quincena corta (solo si entra plata en las dos) → no hay ahorro → sobra y hay deudas.

**Hallazgos al abrirlo con los datos de la app:**
- «El mes» da **₡41,292**, lo mismo que Hoy y Tu plata. El presupuesto sin editar es la misma cuenta que `freeCash()`. Si se edita, las dos cifras se separan: son dos fuentes de verdad.
- «Lo básico» entra como una sola fila de ₡800,000 dentro de Casa, y Comida, Transporte y Familia quedan en ₡0.
- En Quincenas, a quien cobra una vez al mes (día 24) le sale «Del 1 al 15 … Queda −₡677,104» en rojo, aunque el coach no lo dice. Eso es lo que discute D1.
- En 6 meses, el sobre queda en «−₡243,876» en diciembre, porque la app no guarda cuánto ya está apartado.

---

## 3. Campos: qué ya existe en la app y qué sería nuevo

| Campo | En la app hoy (`S`) y dónde se escribe | En el presupuesto | Nuevo |
|---|---|---|---|
| Salario | `S.salary`, un monto al mes. Se pide en la bienvenida («¿Cuánto te llega al mes?») y en Ajustes («Salario neto al mes», ayuda «Si te pagan por quincena, sumá las dos…»). El recibo lo muestra como «Te llega al mes». | `ing[]` | Varios ingresos, cada cuánto, de quién y el día de cada uno |
| Horas | `S.hours` (Ajustes) | — | — |
| Lo básico | `S.essentials`, un solo número. Hoja «Tus gastos básicos» (campo «Gastos básicos al mes», con ejemplos) y Ajustes | Casa, Comida, Transporte, Familia y salud en filas | **La división en filas y grupos.** El spec 6e9 B lo dejó como decisión aparte («las partes una por una», `essParts`). Cada fila además trae de quién es, quién la paga y la quincena |
| Pago a deudas | `S.budget` (total), y `min` y `due` de cada deuda. Se escribe en la bienvenida, en Armá tu plan (paso 2) y en «Cambiar mi pago» | Grupo Deudas: una fila por deuda con lo que cobra el banco, más «Lo de más a tu plan» | Solo la quincena de cada fila, que sale del día de pago de la deuda. El motor tiene que seguir siendo la fuente |
| Ahorro | `S.fund.monthly` (Armá tu plan paso 3; Ajustes «Ahorro al mes»), `fund.balance` y `fund.log` («Agregué» / «Usé») | Grupo Ahorro: «Ahorro de emergencia» y otros | **Ahorros con nombre** («Vacaciones»). El spec decidió no ponerle nombre al de emergencia; «cajitas propias» es la idea PRO n.º 5 |
| Gastos del año | `S.yearly[{name, amount, month, once, paid}]`, con «Ya lo pagué». El apartado al mes es la suma de cada monto ÷ 12 | `anuales[]` y la fila automática | **«Ya tengo apartado»**, el saldo del sobre, y la proyección. Se relaciona con 6e6 (sobre, pendiente) y con D3–D6 |
| Aguinaldo | `S.aguinaldo`, un monto con su reparto sugerido | `agui[2]` | El de la segunda persona, y que entre en diciembre de la proyección. D4 avisa que se puede comprometer la misma plata dos veces |
| Día de pago | `S.payday` (Ajustes «Día en que te pagan»; 30 al salir de la bienvenida). Lo usan `paydays()`, el «hasta el 24» y el .ics | `dia` de cada ingreso al mes | Un día por ingreso |
| Quincena | **No existe**: solo la frase de ayuda. El período es mensual | Cada cuánto, la quincena de cada fila y la pestaña Quincenas | **Todo es nuevo.** El spec lo deja para después de la beta y cambia `paydays()`, el recibo y `mathcheck.py` |
| Pareja, reparto, coach, 6 meses, CSV del presupuesto | — (la app tiene el CSV de pagos y el respaldo JSON) | Sí | Todo es nuevo. La pareja en dos teléfonos necesita el servidor de 6j |

---

## 4. Decisiones pendientes que cambian dónde va el presupuesto

**Directas:**
- **6k, preguntas para Wilmer:** «¿esto va dentro de «Tu plata» o como pestaña propia? ¿Cuáles grupos sobran o faltan? ¿Se entiende «quién lo paga de su cuenta»?»
- **6e9 B:** «Medido: «Presupuesto» no cabe en la barra a 320 px.» Lo confirmé con fuente de reemplazo, no SF:
  - «Presupuesto» mide unos 79 px; cada pestaña mide 73 px a 320, 83 a 360 y 90,5 a 390.
  - Con 5 pestañas quedarían 57,6 px a 320, y «Progreso» ya mide 57.
  - «Tu plata» mide 49 y «Tu mes» 45.
- La crítica de 6e9 eligió reemplazar Ahorro en vez de sumar una quinta pestaña, y el §1 deja parqueado «"Dinero" como tab».
- **6e9 B, pregunta 1:** lo básico en un campo (lo que se construyó por defecto en v7.34) o también por partes. Es la misma decisión que los grupos del presupuesto.
- **Reglas del PRO (6e9 C/F):** «Lo gratis alcanza para salir de la deuda. PRO nunca toca la matemática, el plan…». La pareja, varios teléfonos y el respaldo automático son PRO. No se cobra antes del abogado.
  - Lo que sigue es mi lectura, no está decidido: si el presupuesto escribe lo básico o cambia «lo que te queda», está tocando la matemática y tendría que ser gratis. Solo la pareja y la sincronización quedarían en PRO.
- **Síntesis del presupuesto (2026-09-29):** «No armar un flujo largo… lo que la evidencia sostiene ya está en Tu plata: una cifra a la vista». El riesgo 1 dice que el «Hogar» es otra app.
  - El informe A recomienda un «Armá tu mes» dentro de Tu plata, con la pregunta abierta: ¿vive en Tu plata o como paso 6 de Armá tu plan?
  - Otras decisiones de esa síntesis: ¿5 parejas en papel antes del servidor?, ¿«lo mío» privado por defecto?, ¿el reparto sugerido?
- **Invariante de 6e9 B:** «lo que te queda» de Tu plata = el de Hoy = el del recibo. Si el presupuesto entra a la app, su «Te queda» tiene que salir de `S`, no de una copia.

**6e9, lo que sigue abierto:**
- Las preguntas 2 a 4 de B quedaron con valores por defecto aceptados en v7.34: se mantiene el total, los logros de meses al día siguen igual, no hay frase de préstamos por planilla. La 5 (¿la semana empieza el día de pago o el lunes?) sigue sin decidir.
- La fase 2 («¿Te alcanzó esta semana?») y la fase 3 («Anotar un gasto» / «Pegar») vivirían en Tu plata.
- La quincena completa va después de la beta.
- 6e9 D: el ✓ de deudas usa el mes del calendario o el período de pago.

**D1–D15 (6k):**
- D1: la quincena corta se dice como acomodo, sin rojo.
- D2: cuando falta plata, no nombrar un gasto. Hoy puede decir «la pensión alimentaria».
- D3: frases del sobre.
- D4: el aguinaldo cubre diciembre (a decidir junto con la tarjeta del aguinaldo de la app).
- D5: campo «Aparto de más cada mes para los gastos del año».
- D6: gasto del año de este mes, «¿ya lo pagaste?».
- D7: no entra plata.
- D8: en pareja, a uno no le alcanza.
- D9: uno de los dos no gana.
- D10: ahorro de emergencia con monto y unidad propios; hoy dice «₡5,000 por quincena» fijo. Si la app ya tiene ahorro, decirlo.
- D11: sobra plata (monto mínimo, cuál deuda, nombres).
- D12: gastos del año en pareja.
- D13: «Solo yo» con datos de pareja guardados.
- D14: pago por semana.
- D15: deshacer al quitar una fila.
- Menores: «Monto» → «Lo que te llega» con la pista de planilla, campo de salario escolar, «Mitad y mitad» → «En las dos quincenas», el % de «Te queda», lo que lleva el CSV, y si queda el borde punteado.

**Pesan más en la ubicación:** D4, D5, D6 y D12, porque tocan tarjetas que ya están en Tu plata (sobre, aguinaldo, «Ya lo pagué»). También D10 y D11, que leen datos de Homecoming, y D13, que depende de la pareja y el servidor.

**Si entra a la app** también hace falta: el inglés (regla 7), entrar en el respaldo y en 6j, y que no quede una segunda llave.

---

## 5. Lenguaje visual (CSS de `app/index.html`)

No hay token `--bg`: el fondo de la página es `--ink`. El tema oscuro es el `:root` por defecto, y el claro se aplica con la clase `.light` (`applyTheme()`).

| Token | Claro | Oscuro |
|---|---|---|
| --ink (fondo) | #F6F1E7 | #202532 |
| --ink-2 | #ECE7DD | #2A3141 |
| --card | #FBF8F1 | #272E3D |
| --text | #252B3A | #F6F1E7 |
| --muted | #53596A | #CFD2DC |
| --faint | #5D6372 | #BDC5D6 |
| --accent / --cta | #304DB5 | #B5C6FF |
| --on-cta | #F6F1E7 | #202B52 |
| --accent-soft | #DBE5F1 | #343F60 |
| --line | #9D9FAD | #657084 |
| --hair | #D3CEC4 | #424C60 |
| --green | #285F55 | #A8D4C8 |
| --on-green | #F6F1E7 | #203B35 |
| --green-soft | #E1EBE6 | #2B413E |
| --hero | #DBE5F1 | #2C354C |
| --hero-line | #ABBBD2 | #596882 |
| --nav | #F6F1E7 | #202532 |
| --apricot | #F1B38C | #F1B38C |
| --on-apricot | #252B3A | #252B3A |
| --paper | #F6F1E7 | #F6F1E7 |
| --red | #B3261E | #F08A82 |
| --ring-1…6 | #304DB5 #DC6E36 #0E9A7C #9B4F96 #B98510 #C2578F | #4F72E8 #D66A33 #16997B #B25CA8 #BA870F #C95C94 |

Tokens del arte: `--ill-ink` (#252B3A en claro / #F6F1E7 en oscuro), `--ill-a` (#F1B38C), `--ill-b` (#304DB5 / #B5C6FF), `--ill-paper` (#FBF8F1 / #31405E), `--ill-soft` (#DBE5F1 / #343F60).

**Tipografía** (sin fuentes web):
- `--serif`: Georgia, 'Iowan Old Style', 'Palatino Linotype'.
- `--ui`: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif (en el iPhone es SF).

| Pieza | Estilo |
|---|---|
| Logo | serif 700, 1.65rem (26,4 px), −.045em |
| h1 | serif 700, 2.15rem (34,4 px), lh 1.16, −.035em |
| h2 | serif 700, 1.35rem (21,6 px), −.025em |
| h3 de hoja | serif 700, 1.5rem |
| Título de foco | serif 700, 1.3rem |
| Número grande (`.big`) | **sans** 700, clamp(2.1rem, 5vw, 3rem) = 33,6 px en teléfono, −.055em, tabular, sin partirse |
| `.money` | 1rem 600, muted |
| `.body` y `.lead` | 15 px, lh 1.55, muted |
| Eyebrow | 12 px 650, mayúsculas, +.07em, muted (índigo en la tarjeta de foco, albaricoque en el consejo) |
| `.hint` | 13 px, muted |
| label | 14 px 550, color de texto |
| Filas (`.row-btn`) | 15 px, subtítulo 13 px; montos 650 tabulares; «›» muted |
| Pasos | número 12 px índigo 650; título 17 px 600 |

**Formas:**
- **Tarjeta:** --card, borde de 1 px --hair, **radio 20**, padding 22, sin sombra, 18 px entre tarjetas.
- **Tarjeta de foco:** --accent-soft con borde de 1 px --cta, radio 20, padding 20/22.
- **Consejo:** borde punteado --line.
- **Tarrito:** --ink-2, radio 22.
- **Dibujo de tarjeta:** flotado arriba a la derecha, **96×72** en CSS (el spec dice 88×66).
- **Botones:**
  - Normal: radio 13, 50 px de alto, 16 px 600, índigo.
  - `.soft`: fondo --accent-soft con letra índigo.
  - `.small`: 44 px de alto, 15 px.
  - `.add`: borde de 1 px --line, radio 13, 46 px, letra índigo.
- **Chips:** borde --line, radio 10, 44 px; el elegido va en --accent-soft con borde índigo.
- **Otros controles:**
  - Campos: radio 11, 48 px, borde --line.
  - Control segmentado: fondo --ink-2, radio 12.
  - Barra de avance: 8 px, --hair con relleno --green.
  - «Cambiar» del recibo: pastilla --accent-soft, 12 px 650.
- **Hojas:** radio 24 24 0 0, tirador de 38×5.
- **Página:** ancho máximo 560; `main` con padding 22 / 20 / 112.

**Barra de pestañas:**
- Fija abajo, fondo --nav, borde superior de 1 px --hair. Mide **78,5 px** más la zona segura.
- Rejilla de 4 columnas con 4 px entre ellas y 8 px a los lados.
- Cada pestaña mide 63,5 px de alto: ícono de línea de 26×26 (trazo 1.6, redondeado, sin relleno) y debajo el texto a 13 px en --muted.
- La elegida lleva letra --cta, fondo --accent-soft, radio 14 y peso 600.
- Íconos (SVG 24×24):
  - Hoy: casa, `M3 11l9-8 9 8v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z`.
  - Deudas: tarjeta, `rect 3,6 18×13 rx2` + `M3 10h18M7 15h4`.
  - Tu plata: chanchito o tarrito, `M5 12a7 7 0 0 1 14 0v3a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3z` + `M12 5V3M9 19v2M15 19v2`.
  - Progreso: barras, `M4 20V10M10 20V4M16 20v-7M22 20H2`.

**Donde el borrador del presupuesto se aparta de la app** (para que la maqueta no copie lo que no es de la app):
- El número grande va en serif verde; en la app es sans.
- Tarjetas con padding 16; en la app es 22.
- Campos con fondo --ink y borde --hair.
- Labels de 13 px en muted.
- Filas `.line` en --ink-2, radio 14, 52 px de alto.
- Coach con borde izquierdo de 4 px albaricoque.
- Barra apilada de 12 px.
- Pastilla «Borrador PRO» en albaricoque.
- Sin dibujos y sin barra de pestañas.

---

## Cómo llegué aquí
- **Supuse** que las maquetas van a 390 px y en claro. Por eso tomé los datos de ejemplo con los valores de hoy. Otros estados (sin gastos básicos, con 3 próximos pasos, el consejo después de pagar) los saqué del código, no de capturas.
- **Pesé más** el código y el DOM renderizado que el spec. Donde no coinciden lo digo: el dibujo mide 96×72 contra 88×66 del spec, y la versión es v7.49, no la v7.48 de CLAUDE.md.
- **Dudas:**
  - Los anchos de texto de la barra se midieron con la fuente de reemplazo de Linux, no con SF del iPhone; pueden variar unos píxeles.
  - La primera tanda de capturas pintó la barra fija a media página. La rehice agrandando la ventana al alto de la página; la desventaja es que así las unidades `vh` cambian, aunque solo afectan a las hojas.
  - Lo del PRO y la matemática (sección 4) es mi lectura de la regla, no una decisión de Wilmer.
- **Sesgos:** me incliné a señalar lo que se repite en Tu plata y lo que el presupuesto duplica. Eso puede empujar hacia «meterlo en Tu plata» antes de que Wilmer decida.
