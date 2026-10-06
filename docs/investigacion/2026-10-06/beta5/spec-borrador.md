### U. Para la beta: los cinco puntos de T7 (propuesto, espera decisión)

**Estado:** todo U está **propuesto y espera decisión de Wilmer** (preguntas 1–12 de `para-wilmer.md`). Nada se construye antes de su sí. Base: v7.56 (`proto/l-cambiar`) y lo que v7.57 cambie de 6l T. Las claves que se nombran abajo hay que revisarlas contra v7.57 antes de construir: T6 A quita `shUntil()` y sus claves (`r_*`).
**Informes y escépticos:** `docs/investigacion/2026-10-06/beta5/` (p1–p5, con cada `-esceptico.md`). Hoy están solo en el scratchpad: se copian a esa carpeta antes de pegar este borrador en el spec. Lo que refutaron los escépticos ya está corregido aquí.
**Reglas de siempre:** cada texto va en ES y EN, sin frases armadas con pedazos. Lo que escribe la persona pasa por `esc()`. Nada con lookbehind. Las pruebas las escribe otro agente leyendo este spec, y cada caso se ve fallar con v7.56 o v7.57 antes del arreglo. **No comprobado en iPhone, Safari ni el visor de claude.ai.**

---

#### U1 · La beta en una rama aparte de Netlify

- **Dónde:** rama `beta`, publicada como deploy de rama en `https://beta--nacatamal.netlify.app`. En Netlify, «Branch deploys» lleva `beta` y `beta-prueba`. La rama de producción sigue siendo `main` (v7.16), y ningún agente la toca (candado `no-main.sh`).
- **Qué código (pregunta 1, A):** el prototipo, o sea v7.57 y lo que sigue. La rama `beta` recibe una versión solo cuando esa versión pasó la suite, `revisor-iphone` y `revisor-entrega`.
- **Enlace de prueba aparte (regla 12):**
  - Antes de dar la URL a nadie, `beta` es solo para Wilmer.
  - Después, cada versión va primero a otra rama (`beta-prueba`, otro deploy de rama). Pasa a `beta` cuando Wilmer dice que sí.
- **La URL no cambia durante la beta.** Cada dirección guarda sus propios datos.
- **Bóveda por contexto (sin cambio visible):**
  - En `netlify/functions/sync.mjs`: `getStore({ name: process.env.HC_BOVEDA || 'boveda-prueba', consistency: 'strong' })`.
  - Valores de la variable: Production = `boveda`, Branch deploys = `boveda-beta`.
  - Sin la variable (vistas previas, desarrollo local), la función cae en `boveda-prueba`, nunca en la de producción.
  - **Supuesto no comprobado:** que Netlify deja un valor distinto por contexto y que llega a la función. Si no deja, la variable no se crea (todo cae en `boveda-prueba`) y se replantea antes de encender el respaldo en cualquier lado.
  - `beta` y `beta-prueba` comparten `boveda-beta`. Se acepta: en la beta el respaldo va escondido.
- **Vista previa del PR #1:** se apaga (Deploy Previews en None). Hoy está viva con v7.51 y escribe en `boveda`; se comprobó el 6 oct con un GET. Wilmer revisa en Blobs si `boveda` tiene paquetes. Si el deploy viejo sigue respondiendo en su URL después de apagar las vistas previas: no comprobado; se mira con un GET.
- **El respaldo automático en la beta (pregunta 2, A):**
  - Se esconde con un interruptor `SW_RESPALDO=false`: la fila «Tu respaldo ›» de Ajustes y «Ya uso Homecoming en otro teléfono» (`ob_join`) de la bienvenida.
  - Quedan «Descargar respaldo» y «Restaurar» (archivo).
  - No hay texto nuevo.
  - Sigue pendiente: la falla de los datos de ejemplo y de restaurar con el respaldo encendido (síntesis del respaldo §4.1–4.2), los paquetes 3–4 y la consulta al abogado (Ley 8968).
- **El presupuesto PRO (pregunta 3, A):** `app/presupuesto.html` no va en la rama `beta`.
- **Prueba de servidor sin personas:** en `beta--…` se corre el guion de la síntesis del respaldo (§4.5) contra `boveda-beta`: etag, 409 y límite de tiempo. Así no hay que esperar a que el respaldo vuelva.
- **Créditos** (todo no comprobado: la página de Netlify no se pudo abrir; cifras de extractos del buscador):
  - Tráfico de la beta: 8 personas × 7 versiones × 3,66 MB ≈ 0,2 GB ≈ 4 créditos, a 20 por GB.
  - Cada deploy de **producción** cuesta 15 créditos; el plan Free trae 300 al mes (20 deploys de producción sin tráfico). Los deploys de rama no cobran, según un extracto.
  - Si se acaban, Netlify pausa **todo el sitio**, también `nacatamal.netlify.app`. Se mira **Usage** antes de abrir la beta y antes de pasar algo a `main`.

**Pruebas que tienen que poder fallar**
1. `sync.mjs` sin `HC_BOVEDA` abre `boveda-prueba`: se prueba con `getStore` falso. Falla hoy, porque abre `boveda`.
2. El build de la rama `beta` no publica `presupuesto.html`: la URL da 404. Si se elige la B de la pregunta 3, este control se invierte.
3. Con `SW_RESPALDO=false` no aparecen «Tu respaldo ›» ni `ob_join`, a 320/360/390 px, de día y de noche.
4. **Solo si alguien usa `main` con datos reales:** un archivo de respaldo de v7.16 entra con `okFile` en la versión de la beta. No comprobado.
5. `beta--nacatamal.netlify.app` responde con `x-robots-tag: noindex`, como la vista previa (no comprobado para un deploy de rama). Si no, se agrega en `netlify.toml` para las ramas.
6. **En el iPhone de Wilmer, con la URL de beta** (nunca en `nacatamal.netlify.app`, que puede tener sus datos):
   - instalar;
   - abrir sin internet;
   - que suba de versión sola;
   - atrás con el gesto;
   - medir la primera apertura en 4G.

---

#### U2 · «Ya pagué» con el interés del mes (cierra 6e5 D)

**Opción A (recomendada).** La hoja no cambia de forma. Lo único que cambia es que «Intereses incluidos» (`pInt`) arranca con el interés calculado en vez de 0.

**Regla de cálculo**
1. **Interés del mes** = redondear a colones (saldo al inicio del mes × tasa ÷ 1200). Es el mismo número que suma `simulate` en su mes 1.
   - «Saldo al inicio del mes» es el que reconstruye `monthStart()`: el saldo de hoy más el capital de los pagos regulares de este mes, sin contar los «extra».
2. **Lo que trae el campo** = interés del mes − intereses ya anotados en pagos regulares de **esa deuda y ese mes** (según la fecha del pago), sin bajar de 0.
   - Con dos pagos por quincena, el interés queda repartido, sin contarse dos veces y sin perderse.
3. **Si queda 0**, el campo arranca en 0 y sale `pay_int_done`.
4. **Tope:** el campo no pasa de total − póliza. Si el pago no cubre el interés:
   - el capital queda en 0 y sale `pay_int_over`;
   - el saldo no sube (igual que hoy);
   - **aquí la app y el motor se separan a propósito:** el motor sí haría crecer la deuda.
5. **Si la persona escribió en el campo**, la app no lo vuelve a tocar (`edited()`).
   - Cuando la app cambia el campo por el tope o por la fecha, actualiza también `defaultValue`, para que `edited()` no crea que lo escribió la persona.
6. **Cambiar la fecha** a otro mes recalcula el campo, si no fue editado. Hoy `pDate` no tiene escucha: es trabajo nuevo.
7. **Por tipo de deuda:**
   - Tarjeta: un campo.
   - Préstamo: interés calculado más la póliza guardada (`d.ins`), como hoy.
   - Compra a cuotas: sin campo, sin cambios.
8. **Tasa que no se sabe:**
   - «No la sé» (`aprUnknown`) se calcula con el tope que ya usa la app (36,48 % en colones, 30,11 % en dólares).
   - La deuda de la bienvenida, con su 20 % supuesto (`aprAssumed`), se calcula con 20 %.
   - En los dos casos sale `pay_int_est_guess`.
9. **Tasa 0 %:** el interés es 0.
10. **«Me cayó plata extra»** no cambia: interés 0.
11. **Pagos viejos** no se recalculan. Los saldos, las horas y los stickers ya ganados quedan igual.
12. **Deshacer** sigue devolviendo `principalOf(pago)`: queda exacto.
13. **Dos teléfonos con la misma deuda en el mismo mes**, antes de que llegue el pago del otro: el interés se cuenta dos veces. Se acepta en la beta, porque el respaldo va escondido (U1). Queda anotado como límite conocido.
14. **Cuando hay interés calculado, `pay_int_est` reemplaza a `pay_hint`.** No se suman las dos líneas.

**Lo que hay que decir con honestidad:** el cálculo no calza exacto con el estado de cuenta.
- BAC cuenta por días entre el corte y el pago. Con su método, el cálculo da 6–9 % de más; es una lectura del folleto, no comprobada con un estado de cuenta real.
- Si se paga solo el mínimo, BAC cobra además un 1 % sobre el saldo financiado. Con eso, el cálculo se queda corto (≈20 % en el ejemplo).
- Por eso los textos dicen «calculado» y mandan al estado de cuenta, nunca «exacto».
- **Supuesto no comprobado:** que el saldo que la persona anotó es el de antes de cobrar el interés del mes que viene (así lo trata el motor, que suma el interés después). Si el saldo del estado de cuenta ya trae el interés del corte, restarlo otra vez cuenta menos avance del real (la app queda del lado prudente). Ningún informe lo comparó con un estado de cuenta real; se pregunta en la beta.

**Ejemplo** (datos de ejemplo de la app):
- Tarjeta BAC: ₡620,000 al 36 % → interés ₡18,600. Con los ₡140,000 que trae Hoy (el plan del ejemplo), bajan ₡121,400.
- Carro: ₡9,200,000 al 11,5 % → ₡88,167, más la póliza de ₡18,000.

**Textos (A)**

| Clave | Español | English |
|---|---|---|
| `pay_int_est` | Calculado con tu tasa ({apr} %). Si tu estado de cuenta o tu comprobante dice otro número, cambialo. | Worked out with your rate ({apr}%). If your statement or receipt shows a different number, change it. |
| `pay_int_est_guess` | Calculado con {apr} % porque no sabés tu tasa. Buscala en tu estado de cuenta. | Worked out at {apr}% because you don't know your rate. Look for it on your statement. |
| `pay_int_done` | Los intereses de este mes ya están en tu pago del {date}. | This month's interest is already in your payment on {date}. |
| `pay_int_over` | Este pago no alcanza para los intereses del mes (unos {interest}): la deuda no baja. | This payment doesn't cover this month's interest (about {interest}): the debt doesn't go down. |

**Pruebas que tienen que poder fallar** (`pruebas/interestest.py`, con `assert` y reloj fijo; todas fallan con v7.56, donde el campo arranca en 0)
1. Tarjeta BAC: el campo trae 18600. La vista previa dice ₡121,400 con ₡140,000.
2. Carro: 88167 de interés y 18000 de póliza.
3. Compra a cuotas: sin campo. Es un control, no tiene que fallar.
4. «No la sé»: en colones usa 36,48 y en dólares 30,11. La deuda de la bienvenida usa 20. Las tres muestran `pay_int_est_guess`.
5. Quincena:
   - primer pago de ₡15,000: el campo queda en 15000, con `pay_int_over`;
   - segundo pago del mismo mes: el campo trae 3600.
6. Segundo pago con el interés ya cubierto: el campo queda en 0, con `pay_int_done`. Si se cambia la fecha a un mes sin pagos, se recalcula.
7. Pago menor que el interés: el capital queda en 0, el saldo no cambia y el pago se puede guardar.
8. La persona escribe 17,530 y después cambia el monto: el campo no vuelve al calculado.
9. Cuando el tope cambia el campo, `edited()` sigue dando falso.
10. Deshacer después de un pago calculado: el saldo queda exacto, al céntimo.
11. Pagos viejos: al cargar el ejemplo, ningún pago guardado ni ningún saldo cambia.
12. «Me cayó plata extra» guarda el interés en 0.
13. Las líneas nuevas caben a 320/360/390 px, de día y de noche (`margenestest`, `botonestest`).
14. Paridad ES/EN.
15. **`mathcheck.py`:**
   - Se agrega `est_interest(balance, apr) = round(balance*apr/1200)`, escrito desde este spec.
   - Caso nuevo: anotar cada fila de «Pagos de este mes» sin tocar la hoja deja los saldos del mes 1 de la reimplementación, con ±₡1 de tolerancia.
   - Ese caso excluye los pagos menores que el interés (regla 4).
   - El motor no cambia: las 240 + 400 comparaciones siguen igual.

---

#### U3 · No perder datos

**Lo que se sabe:**
- Safari borra todo lo que guarda la app después de 7 días **de uso de Safari** sin tocarla (WebKit, 2020).
- La app instalada en inicio no está sujeta a esa regla (WebKit, página de Tracking Prevention).
- `persist()` ayuda, pero nadie dice que saque de la regla de 7 días.

**Lo que no está comprobado:**
- Que Safari y la app instalada guarden aparte. Decide la prueba 1 de Wilmer.
- Qué navegador abre WhatsApp.
- Los nombres de los botones en iOS 26/27.

**Opción B (recomendada; si la prueba 1 dice que comparten datos, alcanza con la tarjeta de Hoy):**

1. **Pantalla en la bienvenida**, antes de la primera pregunta.
   - **Cuándo sale:** en iPhone o iPad, si la app no está instalada y no tiene datos. También en Chrome de iPhone y dentro de otras apps.
   - **Dos versiones de la pantalla:**
     - **Dentro de otra app que se reconoce** por el agente (Instagram, Facebook; la detección no está comprobada): el mensaje principal es `ins_app_h` y `ins_app_b`, con el botón `ins_copy` (copia el enlace) y `ins_later`. No ofrece «Ya la agregué», porque desde ahí no se puede.
     - **En todos los demás casos** (Safari, Chrome, o una vista de WhatsApp que se ve igual que Safari y no se distingue): la pantalla normal, con `ins_nosh` debajo de los pasos para quien no ve Compartir.
     - Cuál usa WhatsApp hoy en iOS 26/27: no comprobado; lo dice la prueba 2 de Wilmer.
   - **Instalada** = `matchMedia('(display-mode: standalone)').matches || navigator.standalone === true`.
   - **Botones:**
     - «Ya la agregué» muestra `ins_open`.
     - «Seguir aquí por ahora» sigue a la bienvenida.
   - **Al recargar:** si se recarga en la pantalla, vuelve a la pantalla. Si la persona eligió seguir, no vuelve a salir.
2. **Tarjeta en Hoy** (iPhone sin instalar): sale desde la siguiente apertura después de terminar la bienvenida, nunca en la misma. Para eso alcanza una bandera en memoria; no hace falta contar visitas. «Ahora no» la esconde 7 días.
3. **Android:** sin pantalla en la bienvenida, porque los datos se comparten (no comprobado con fuente primaria).
   - Si llegó `beforeinstallprompt`, sale una tarjeta con «Instalar» al terminar Armá tu plan.
   - «Ahora no» la esconde 30 días.
4. **Copia en archivo:** una tarjeta cada 30 días desde la última copia (o desde el primer plan), si hay al menos una deuda. «Ahora no» la esconde 30 días.
5. **Pasar los datos de Safari a la app instalada:** en la bienvenida de la app instalada aparece «Tengo una copia guardada», que abre el «Restaurar» de hoy. Con el respaldo escondido (U1), esto ocupa el lugar de `ob_join`.
6. **Reglas para no molestar:**
   - Una tarjeta por vez, y como mucho **una por semana**.
   - Instalar gana sobre la copia.
   - Nunca encima de la bienvenida a medias, de Armá tu plan, del recorrido, de una hoja o de una confirmación.
   - Nunca con datos de ejemplo.
7. **Estado nuevo:**
   - `S.bkAt` es la fecha de la última copia descargada. `S.nudge` guarda `{ins, bk}` con las fechas de «Ahora no».
   - **No van en `SH_KEYS`**: son de cada teléfono.
   - Sí van en el archivo de respaldo.
   - `okFile` las valida: si no son una fecha ISO válida, se descartan. Una fecha rota no puede dar «NaN».
   - «Borrar todo» las borra.
8. **`sy_install` y la guía** usan los mismos pasos que `ins_s1`–`ins_s3`. No puede haber dos textos distintos para lo mismo.
9. **Bajar el archivo desde la app instalada en iPhone:** sin comprobar. Si `<a download>` falla, se usa `navigator.share({files})`.

**Textos.** `ins_s1`–`ins_s3` son **provisionales**: se copian tal como salen en el iPhone de Wilmer, en español y en inglés.

| Clave | Español | English |
|---|---|---|
| `ins_h` | Primero, ponela en tu inicio | First, add it to your Home Screen |
| `ins_b` | Así tus datos están más seguros. | Your data is safer that way. |
| `ins_s1` | 1. Tocá Compartir (o «···» y después Compartir). | 1. Tap Share (or “···”, then Share). |
| `ins_s2` | 2. Tocá «Agregar a inicio». | 2. Tap “Add to Home Screen”. |
| `ins_s3` | 3. Dejá encendido «Abrir como app web» y tocá Agregar. | 3. Keep “Open as Web App” on and tap Add. |
| `ins_nosh` | ¿No ves Compartir? Abrí este enlace en Safari. | Can't find Share? Open this link in Safari. |
| `ins_app_h` | Primero, abrila en Safari | First, open it in Safari |
| `ins_app_b` | Desde aquí no se puede poner en tu inicio y tus datos se pueden perder. Copiá el enlace y pegalo en Safari. | From here it can't go on your Home Screen, and your data could be lost. Copy the link and paste it in Safari. |
| `ins_copy` | Copiar enlace | Copy link |
| `ins_done` | Ya la agregué | I added it |
| `ins_later` | Seguir aquí por ahora | Continue here for now |
| `ins_open` | Ahora abrila desde el ícono. | Now open it from the icon. |
| `ins_card` | Ponela en tu inicio para que tus datos estén más seguros. | Add it to your Home Screen to keep your data safer. |
| `ins_how` | Cómo | How |
| `ins_card_and` | Instalala: abre más rápido. | Install it: it opens faster. |
| `ins_android` | Instalar | Install |
| `ob_file` | Tengo una copia guardada | I have a saved copy |
| `bk_card` | Guardá una copia de tus datos. | Save a copy of your data. |
| `bk_btn` | Guardar copia | Save copy |
| `nudge_no` | Ahora no | Not now |

**Pruebas que tienen que poder fallar** (todas fallan con v7.56, que no tiene nada de esto)
1. Con un agente de iPhone, sin `standalone` y sin datos, la bienvenida empieza con `ins_h`. Con `standalone`, no sale. Con un agente de Android, no sale. Con un agente de Instagram en iPhone, sale `ins_app_h` sin «Ya la agregué», e `ins_copy` copia la URL de la app.
2. Recargar en la pantalla deja la pantalla. Después de «Seguir aquí por ahora», recargar no la vuelve a mostrar.
3. La tarjeta de Hoy no sale en la primera apertura, sí en la siguiente. «Ahora no» la esconde 7 días con el reloj fijo.
4. Nunca salen dos tarjetas a la vez, ni dos en la misma semana. Con datos de ejemplo no sale ninguna.
5. La tarjeta de copia sale a los 30 días de `bkAt`. Después de «Guardar copia», `bkAt` es hoy.
6. Un archivo con `bkAt:"no es fecha"` entra sin «NaN» y sin caerse.
7. Un paquete de otro teléfono no trae `bkAt` ni `nudge`.
8. «Borrar todo» deja sin `bkAt` y sin `nudge`.
9. Todo cabe a 320/360/390 px, de día y de noche. Paridad ES/EN.
10. **En el iPhone de Wilmer:**
    - Safari → instalar → ¿abre vacía?;
    - `persisted()` en Safari y en la app instalada;
    - el enlace desde WhatsApp;
    - descargar y restaurar el archivo desde la app instalada;
    - los nombres de los botones en español y en inglés.

---

#### U4 · «Contanos», y la guía y la encuesta al día

**Opción A (recomendada): WhatsApp.**
- **La fila:** «Contanos ›», de última en Ajustes, debajo de «Más ›».
- **Solo en la beta:** la controla una constante `BETA=true`, no la dirección.
- **La hoja trae:**
  - la pregunta, un cuadro de texto y la línea técnica en gris, con «Quitar esta línea»;
  - el botón «Abrir WhatsApp» y el botón «Copiar», siempre visible.
- **Cómo se abre WhatsApp:** primero se prueba `whatsapp://send?phone=…&text=…`, con `wa.me` de respaldo. Cuál funciona desde la app instalada en iPhone: no comprobado. `fb_wa_note` no se publica hasta probarlo.
- **La línea técnica:**
  - Lleva versión · ancho × alto · iPhone/Android/otro · instalada o en el navegador · idioma · día/noche · pestaña.
  - Nunca lleva montos, nombres, deudas, fechas de pagos ni el agente completo.
  - Es una lista de datos separados por «·». Cada pieza sale del diccionario.
- **El texto:**
  - Va con `encodeURIComponent`, y con `esc()` si alguna vez se muestra.
  - Tiene un tope de 1.000 caracteres (criterio propio, sin fuente), con la sacudida que ya existe.
  - Mientras se escribe, se guarda un borrador en una clave aparte de localStorage, fuera del respaldo y fuera de `S`. El borrador se borra al tocar «Abrir WhatsApp» o «Copiar».
- **`APP_V`:** una constante nueva con la versión. Una prueba falla si no coincide con `CACHE` de `sw.js`.
- **El número** vive en un solo lugar, compartido con `encuesta.html`, o una prueba compara los dos. Pregunta 7.

| Clave | Español | English |
|---|---|---|
| `fb_door` | Contanos | Tell us |
| `fb_door_sub` | ¿Algo no se entiende? Escribinos. | Something unclear? Write to us. |
| `fb_h` | Contanos | Tell us |
| `fb_q` | ¿Qué no entendiste o qué te costó? ¿En qué pantalla fue? | What didn't make sense, or what was hard? On which screen? |
| `fb_hint` | Con tus palabras. No hace falta poner montos. | In your own words. No need to include amounts. |
| `fb_auto` | Con tu mensaje va esta línea: | This line goes with your message: |
| `fb_auto_off` | Quitar esta línea | Remove this line |
| `fb_wa` | Abrir WhatsApp | Open WhatsApp |
| `fb_copy` | Copiar | Copy |
| `fb_wa_note` | Lo revisás en WhatsApp y lo mandás vos. | You check it in WhatsApp and send it yourself. |
| `fb_copied` | Copiado. Pegalo donde querás. | Copied. Paste it wherever you like. |
| `fb_empty` | Escribí algo primero. | Write something first. |
| `fb_msg_h` | Contanos (Homecoming {v}) | Tell us (Homecoming {v}) |
| `fb_inst` | instalada | installed |
| `fb_web` | en el navegador | in the browser |
| `fb_day` | día | day |
| `fb_night` | noche | night |

**Guía (`app/guia.html`).** Se aplica la lista G1–G18 del informe p4, con estas correcciones:
- **G1:** «Tus números se quedan en tu teléfono. Solo sale lo que vos mandás.» Se quita «nadie más los ve».
- **G6:** «Si tenés una sola deuda con intereses, este paso no sale.»
- **G7:** «Son 4 pasos» pasa a 5.
- **Instalar:** los mismos pasos que U3.
- **Al pie:** «Si te trabaste, escribile a Wilmer igual.»
- Solo en español (pregunta 9).

**Encuesta (`app/encuesta.html`).** Se aplica la lista E1–E18 del informe p4, con estas correcciones:
- **E1:** el enlace que manda Wilmer lleva `?v=`. Sin `?v=`, dice «beta». No sale «alpha 6.15».
- **E2:** se quita «se mandan solas».
- **E3:** se quita el PRO a US$2.99.
- **E9:** se quita la nota «un solo lugar»; «la más cara» sale en unas 24 claves.
- **Recorte (pregunta 8):** sin E16 ni la pregunta de facturas.
- **E7:** cada pregunta nueva entra también a `LABELS`.

**Plan de pruebas:** se aplican P1–P18 y R1–R6 del informe p4 en `PLAN-PRUEBAS-BETA.md` y `PLAN-PRUEBAS-RESUMEN.md`.

**Pruebas que tienen que poder fallar**
1. La URL armada no contiene montos, el nombre ni el nombre de una deuda, con datos de ejemplo que los tienen. **Verla fallar** con una línea técnica que meta un monto a propósito.
2. Con `BETA=false`, la fila no existe.
3. `APP_V` es igual a la versión de `CACHE`. Falla si se sube una sin la otra.
4. «Quitar esta línea» saca la línea de la URL.
5. El borrador sobrevive a recargar y se borra al mandar.
6. La fila cabe a 320/360/390 px con Ajustes a pantalla completa (v7.57).
7. Paridad ES/EN, incluidas `fb_inst`, `fb_web`, `fb_day` y `fb_night`.
8. La encuesta: ninguna pregunta nueva queda fuera de `LABELS`; no aparecen «alpha», «US$2.99» ni «se mandan solas».
9. La guía: no aparecen «nadie más los ve» ni «Son 4 pasos».
10. En el iPhone de Wilmer, con la app instalada desde la URL de beta: ¿abre WhatsApp? ¿se vuelve a la app?

---

#### U5 · Ingreso sin día de pago fijo (el barbero)

**Antes de escribirlo como aprobado:** el barbero contesta tres preguntas.
1. ¿Sabés cuánto te queda en una semana, o solo en un día?
2. ¿Pagás el local o el sillón?
3. ¿Cuántas horas trabajás a la semana?

Idealmente, las contestan también las otras personas de la beta.

**Corrige 6e9 B (l. 513):**
- Para la beta hay **dos modos**: «un día fijo del mes» (como hoy) y «no tengo día fijo» (por día, por semana o variable). Si Wilmer elige la C de la pregunta 10, se suma «cada quincena» como tercer modo (dos `BYMONTHDAY`, el período sigue siendo el mes); eso agrega pruebas y no está escrito aquí.
- La quincena y la semana con su propio día de pago quedan para después.
- `mathcheck.py` **no cambia**, porque el motor no usa salario ni frecuencia. El modelo independiente que cambia es `rtest.py`.

**Datos**
- **`S.salary` sigue siendo lo del mes**, y es la única fuente del monto.
- **Clave nueva `S.payEvery`:**
  - `'free'` = sin día fijo. Si falta, es día fijo, como hoy.
  - Va en `SH_KEYS`: el plan compartido tiene un solo modo, igual que hoy tiene un solo `payday`.
  - `okShared` acepta que falte o un texto `/^[a-z_]{1,20}$/`. Un valor desconocido se lee como día fijo.
  - Entra en `dataSig()` y se borra con «Borrar todo».
- **`S.payday` no se toca.** `normPlan` lo recorta a 1–31, así que no sirve para guardar el modo.
- **Fusión con un teléfono viejo:**
  - En la versión nueva, para las claves que las versiones viejas no conocen (lista `NEW_KEYS`, hoy solo `payEvery`), que el valor remoto falte **no cuenta como borrado**: se queda el local.
  - Sin esto, basta con abrir la app vieja para borrar el modo (`syncNow` sube el plan sin la clave).
  - El teléfono viejo sigue mostrando «día fijo» hasta que se actualice.
  - Costo conocido: mientras convivan las dos versiones, cada apertura del viejo sube el plan sin la clave y cada apertura del nuevo la vuelve a subir. No se pierde nada; son subidas de más. Con el respaldo escondido en la beta (U1), casi no toca a nadie.

**Período con «sin día fijo»**
- **`paydays()`** devuelve el mes del calendario: `last` = día 1 de este mes, `next` = día 1 del siguiente, `days` = días del mes. Es lo mismo que hoy con `payday:1`.
- **Lo que no cambia de fórmula:** `weekAmount()`, `monthParts()` y el ✓ del ahorro. **«Por semana» de quien cobra por mes no cambia** (spec 6e9 B, aceptado el 28 set).
- **Sin evento «Hoy te pagan»** en el calendario (.ics). Como la app no cancela eventos, quien ya agregó los recordatorios con día fijo tendría el evento viejo cada mes: en modo libre el .ics manda ese mismo `UID` con `STATUS:CANCELLED`. Cómo lo toma el Calendario del iPhone: no comprobado.
- **Fuera de U5, pero conocido:** la bienvenida guarda `payday:30` para **todos**. Quien cobra el 15 ve «hasta el 30» hasta que lo cambia en Ajustes. No se arregla aquí; queda anotado.
- **Cambiar de modo** con pagos ya anotados: el período salta. Se prueba que ningún pago cuente dos veces ni se pierda en «Tu mes».

**Bienvenida (pregunta 10, A)**
- **El enlace:** debajo del campo de la pregunta 3 aparece `ob_h3_door`. Al tocarlo, la misma pantalla pide la semana: `ob_q3w`, `ob_h3whint`, `ob_h3wnote` y `ob_h3_back` para volver.
- **Lo que se guarda:** `S.salary = round(semana × 52 ÷ 12)` y `payEvery:'free'`.
- **La revelación** (horas = deuda ÷ (salario ÷ 173)) usa ese mes.
- **Cuidado con los números:** «semana floja × 52 ÷ 12» da menos que «mes flojo», porque un mes rara vez tiene solo semanas flojas. Es prudente a propósito: la hora vale menos y la deuda pesa más horas.
- **Quien gana por día** pone lo de una semana (lo que juntó en los días que trabajó). Supuesto: que lo sabe. Si el barbero contesta que solo sabe por día, la puerta pide «un día normal» y los días que trabaja a la semana (mes = día × días × 52 ÷ 12), con sus textos nuevos; eso se decide antes de construir.
- **Los asalariados que cobran por semana** usan la misma puerta. La pregunta no dice «floja»; solo la nota la usa («si cambia»). La pista del local es solo «si tenés negocio».
- **Al recargar** en esa pantalla, sigue pidiendo la semana.

**Ajustes**
- **La fila «Día de pago»:** muestra «No tengo día fijo» cuando el modo es libre.
- **La hoja del día de pago:** usa el `.seg` que ya existe (idioma, tema), con `pay_fixed` y `pay_none`, y el campo del día solo con `pay_fixed`.
- **La hoja del ingreso con el modo libre:**
  - El campo pide la semana (`f_salary_w`) y muestra `sal_eqmonth`.
  - Muestra round(mes × 12 ÷ 52). Al guardar, el mes es round(semana × 52 ÷ 12).
  - **Si se abre y se guarda sin tocar, `S.salary` no cambia**, aunque redondear ida y vuelta dé otro número.

**Horas (pregunta 11, A):**
- 173 al mes, como todos. Sin pregunta nueva.
- Ojo: 40 × 52 ÷ 12 = 173,33, no 173. Si algún día se pide «horas a la semana», 40 tiene que guardar 173.

**«Apartá por semana» (pregunta 12, A):** fuera.
- Si Wilmer elige B, se redondea **para arriba** a mil, para que lo apartado × 52 ÷ 12 nunca quede debajo de lo del mes.
- La frase tiene que nombrar lo que suma (deudas, ahorro y gastos del año).

**Textos.** Las claves `_nf` salen solo con `payEvery:'free'`; las de hoy quedan igual para los demás. No llevan versión `_nf` las claves sin uso (`hero_free`, `hero_all_done`, `mn_order_eb`, `until_body`) ni las que v7.57 quite (`r_*`). Antes de construir, revisar la lista contra v7.57.

| Clave | Español | English |
|---|---|---|
| `ob_h3_door` | ¿Te entra por día o por semana? | Paid by the day or the week? |
| `ob_q3w` | En una semana, ¿cuánto te queda para la casa? | In a week, how much do you keep for home? |
| `ob_h3whint` | Si tenés negocio, lo que te queda después del local y los materiales. | If you run a business, what's left after your space and supplies. |
| `ob_h3wnote` | Si cambia, poné lo de una semana floja. | If it changes, use a slow week. |
| `ob_h3_back` | Me llega igual cada mes | I get the same every month |
| `pay_fixed` | Un día fijo | A fixed day |
| `pay_none` | No tengo día fijo | No fixed payday |
| `f_salary_w` | Lo que te queda en una semana | What you keep in a week |
| `sal_eqmonth` | Son unos {amount} al mes. | That's about {amount} a month. |
| `eb_until_nf` | Lo que te queda este mes | What you have left this month |
| `ct_today3_t_nf` | Lo que te queda este mes | What you have left this month |
| `until_left_nf` | Te quedan {amount} este mes | You have {amount} left this month |
| `ct_today3_b_nf` | Es un cálculo: lo que te queda este mes de lo que te entra. Tocá «Ver de dónde sale» para ver la cuenta. | It is an estimate: what you have left this month from what comes in. Tap “See how it adds up” to see the math. |
| `ct_today3n_b_nf` | Anotá lo básico y te decimos cuánto te queda este mes. | Add your essentials and we tell you what you have left this month. |
| `focus_done_b_nf` | {total} en total. Nada más que hacer este mes. | {total} in total. Nothing else to do this month. |
| `sav_lead_nf` | Lo que te queda, tu mes y tu ahorro de emergencia. | What you have left, your month and your emergency savings. |
| `sav_goal_nomo_nf` | Te faltan <strong>{missing}</strong> para el siguiente paso. Cuando te entre plata, apartá lo que puedas. | You need <strong>{missing}</strong> more for the next step. When money comes in, set aside what you can. |
| `tip37_nf` | Apartá el ahorro apenas te entra la plata, antes de gastar. Aunque sea poco. | Set your savings aside as soon as money comes in, before spending. Even a little. |
| `rem_hint_nf` | Agrega a tu calendario un recordatorio para cada deuda (2 días antes y el mismo día, todos los meses). Si cambiás tus deudas, tocalo otra vez. | Adds a reminder for each debt to your calendar (2 days before and on the day, every month). If you change your debts, tap it again. |

**Pregunta abierta para las personas, no para el código:** el día 2, «Te quedan ₡200,000 este mes» puede sonarle al barbero a plata en la mano, cuando todavía no le entró. Se mide en la beta.

**Pruebas que tienen que poder fallar** (con reloj fijo; amplían `rtest.py`, `v734test.py` y `synctest.py`)
1. Con `payEvery:'free'`, ninguna pantalla (Hoy, Tu plata, el recorrido) dice «hasta el» ni «te paguen». Falla con v7.56, donde la bienvenida pone `payday:30`.
2. Con el modo libre y los mismos números, «Por semana», «Te quedan» y «Tu mes» son iguales a los de `payday:1`.
3. **Control:** «Por semana» de quien cobra por mes, con períodos de 28, 30 y 31 días, es igual a v7.56. Vigila que nadie cambie la fórmula para todos.
4. El ✓ del ahorro anotado el día 3 sigue el día 20 en modo libre.
5. Bienvenida: ₡150,000 por semana → `S.salary` 650000. Una deuda de ₡1,000,000 son 266 horas.
6. Ajustes: abrir el ingreso semanal y guardar sin tocar no cambia `S.salary`, con montos que no redondean igual ida y vuelta.
7. En modo libre, el .ics trae el `UID` del evento de pago con `STATUS:CANCELLED` y sin regla de repetición; con día fijo, el evento normal. Falla con v7.56, que siempre lo manda activo.
8. Cambiar de modo con pagos anotados: «Tu mes» no cuenta ningún pago dos veces.
9. Dos teléfonos (uno con v7.56 y otro con la versión nueva): el nuevo no pierde `payEvery` después de que el viejo abre la app. Falla sin la regla `NEW_KEYS`.
10. `okShared` y `okFile` rechazan `payEvery:"<b>x</b>"` y `payEvery:5`. Un valor futuro, como `'week'`, no desconecta y se lee como día fijo.
11. El enlace, la pantalla de la semana y el `.seg` de Ajustes caben a 320/360/390 px, de día y de noche, con el teclado abierto.
12. Paridad ES/EN de las 19 claves.
13. Recargar en la pregunta de la semana deja la pregunta de la semana.
