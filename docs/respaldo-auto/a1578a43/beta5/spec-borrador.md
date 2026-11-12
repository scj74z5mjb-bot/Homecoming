### U. Para la beta: los cinco puntos de T7 (propuesto, espera decisión)

**Estado:** todo U está **propuesto y espera decisión de Wilmer**: preguntas 1–8 de `para-wilmer.md` y la lista «Lo que voy a hacer, salvo que digás que no» (H1–H5). Nada se construye antes de su sí. Base: v7.56 (`proto/l-cambiar`) y lo que v7.57 cambie de 6l T. Las claves que se nombran abajo hay que revisarlas contra v7.57 antes de construir: T6 A quita `shUntil()` y sus claves (`r_*`).
**Informes y escépticos:** `docs/investigacion/2026-10-06/beta5/` (p1–p5, con cada `-esceptico.md`, `critica.md`, `revisor.md`, `comprobado.md` y la prueba `p13/`). Hoy están solo en el scratchpad: se copian a esa carpeta antes de pegar este borrador en el spec. Lo que refutaron los escépticos ya está corregido aquí.
**Personas de la beta:** 5 a 8 (`PLAN-PRUEBAS-BETA.md`). Las cuentas de abajo usan 8 como máximo.
**Reglas de siempre:** cada texto va en ES y EN, sin frases armadas con pedazos. Lo que escribe la persona pasa por `esc()`. Nada con lookbehind. Las pruebas las escribe otro agente leyendo este spec, y cada caso se ve fallar con v7.56 o v7.57 antes del arreglo. **No comprobado en iPhone, Safari, Android, el visor de claude.ai ni una rama `beta` real en Netlify.**

**Lo que voy a hacer, salvo que Wilmer diga que no** (no son preguntas):
- **H1 · Código:** la beta sale del prototipo (v7.57 y lo que sigue). Es lo que tiene 6l, que Wilmer aprobó; v7.51 no lo tiene.
- **H2 · Presupuesto PRO:** `app/presupuesto.html` no va en la rama `beta`. No está aprobado (6k, 6l R).
- **H3 · Guía y encuesta:** solo en español, como hoy (`guia.html` es `lang="es-CR"`). La app sigue en ES y EN.
- **H4 · «Apartá unos ₡X por semana»:** no entra.
- **H5 · Bóveda por contexto, sin variable de Netlify** (U1).

---

#### U1 · La beta en una rama aparte de Netlify

- **Dónde:** rama `beta`, publicada como deploy de rama en `https://beta--nacatamal.netlify.app`. En Netlify, «Branch deploys» lleva `beta` y `beta-prueba`. La rama de producción sigue siendo `main` (v7.16), y ningún agente la toca (candado `no-main.sh`).
- **Qué código (H1):** v7.57 y lo que sigue. La rama `beta` recibe una versión solo cuando esa versión pasó la suite, `revisor-iphone` y `revisor-entrega`.
- **Enlace de prueba aparte (regla 12):**
  - `https://beta-prueba--nacatamal.netlify.app` (rama `beta-prueba`).
  - Cada versión va primero ahí. Pasa a `beta` cuando Wilmer dice que sí.
  - Antes de dar la URL a nadie, `beta` es solo para Wilmer. Se abre a personas solo después de su sí a lo que v7.57 trae para mirar en el iPhone (6l S: 6, 7, 10 y la tira de 4; 6l T: el candado T4c y la pantalla completa T4d).
- **La URL no cambia durante la beta.** Cada dirección guarda sus propios datos.
- **Bóveda por contexto (H5, sin cambio visible):**
  - `netlify/functions/sync.mjs` recibe `context` como segundo argumento y elige la bóveda con `context.deploy.context`:
    - `production` → `boveda`;
    - `branch-deploy` → `boveda-beta`;
    - cualquier otra cosa (vista previa, `dev`, texto vacío, algo nuevo) → `boveda-prueba`.
  - Cada respuesta lleva el encabezado `x-hc-boveda` con el nombre elegido (no revela datos), para comprobarlo con un GET.
  - **Comprobado** (`comprobado.md` §1): el tipo está en `@netlify/types` 3.2.0 (`interface Context`); el valor sale del encabezado `x-nf-deploy-context` (`@netlify/serverless-functions-api` 2.24.0) y, si falta, llega `""`. **No comprobado:** que en la nube diga exactamente `production` y `branch-deploy` (las docs de Netlify no abrieron). Por eso, antes de usar cualquier respaldo, un GET en **dos enlaces**: `curl -sI` a `beta--…/api/sync/x` y a `beta-prueba--…/api/sync/x` tiene que decir `x-hc-boveda: boveda-beta`. Si dice otra cosa o no trae el encabezado, no se usa. **Producción y la vista previa no se pueden comprobar así** hasta que tengan el `sync.mjs` nuevo: producción (`main`, v7.16) no tiene función (GET del 6 oct: 404 con la página HTML de Netlify, sin el encabezado), y la vista previa del PR #1 corre v7.51, sin el encabezado, y se apaga en el paso 0. Que producción diga `boveda` y una vista previa `boveda-prueba` lo cubre la prueba 1 (`nombreBoveda()` con `getStore` falso), no un GET.
  - Así no hace falta la variable `HC_BOVEDA` ni ningún paso de Wilmer.
  - `beta` y `beta-prueba` comparten `boveda-beta`. Se acepta: en la beta el respaldo va escondido. Separarlas pediría `context.deploy.branch`, que existe en el código pero no en los tipos públicos: no se usa sin probarlo.
  - Si un día producción llegara sin el encabezado, la gente no vería su respaldo, pero nada se mezcla con pruebas.
- **Vista previa del PR #1:** hoy está viva con v7.51 y su función responde (GET del 6 oct: `404 {"error":"ruta"}`, texto de `servidor/boveda.mjs`); con el `sync.mjs` de hoy escribe en `boveda`. Wilmer hace ahí sus 3 pruebas del iPhone (no usan el respaldo) y **después** se pone Deploy Previews en None. Wilmer revisa en Blobs si `boveda` tiene paquetes. Si el deploy viejo sigue respondiendo después de apagar las vistas previas: no comprobado; se mira con un GET.
- **El respaldo automático en la beta (pregunta 1, A):**
  - **Corrige 6j (l. 636):** el spec agregó a la decisión de Wilmer («sí a la opción B y construyamos inmediato», 29 set) que en la beta el respaldo queda abierto para todos. Eso es del spec, no palabras de Wilmer, y habla de no cobrar. Con la A, en la beta el respaldo automático no se ofrece. Motivo: la falla de los datos de ejemplo y de restaurar con el respaldo encendido (síntesis del respaldo §4.1–4.2) y los paquetes 3–4 que faltan (CLAUDE.md, Pendientes).
  - Se esconde con un interruptor `SW_RESPALDO=false`: la fila «Tu respaldo ›» de Ajustes y «Ya uso Homecoming en otro teléfono» (`ob_join`) de la bienvenida.
  - Con eso tampoco se ve `sy_install`, el único aviso de instalar que hay hoy (vive en `syncBlock()`). Lo reemplaza U3.
  - Quedan «Descargar respaldo» y «Restaurar» (archivo). No hay texto nuevo.
  - Sigue pendiente: la falla de los datos de ejemplo, los paquetes 3–4 y la consulta al abogado (Ley 8968).
- **El presupuesto PRO (H2):** `app/presupuesto.html` no va en la rama `beta`.
- **Prueba de servidor sin personas:** en `beta--…` se corre el guion de la síntesis del respaldo (§4.5) contra `boveda-beta`: etag, 409 y límite de tiempo.
- **Créditos** (todo no comprobado: la página de Netlify no se pudo abrir; cifras de extractos del buscador):
  - Tráfico de la beta: 8 personas × 7 versiones × 3,66 MB ≈ 0,2 GB ≈ 4 créditos, a 20 por GB.
  - Cada deploy de **producción** cuesta 15 créditos; el plan Free trae 300 al mes. Los deploys de rama no cobran, según un extracto.
  - Si se acaban, Netlify pausa **todo el sitio**, también `nacatamal.netlify.app`. Se mira **Usage** antes de abrir la beta y antes de pasar algo a `main`.

**Pruebas que tienen que poder fallar**
1. `nombreBoveda()` con `production` da `boveda`; con `branch-deploy`, `boveda-beta`; con `deploy-preview`, `dev`, `""`, `undefined` o sin `context`, `boveda-prueba`. Se prueba con `getStore` falso. Falla hoy, porque siempre abre `boveda`.
2. El build de la rama `beta` no publica `presupuesto.html`: la URL da 404.
3. Con `SW_RESPALDO=false` no aparecen «Tu respaldo ›», `ob_join` ni `sy_install`, a 320/360/390 px, de día y de noche.
4. **Respaldo de v7.16 en la versión de la beta.** Se hace siempre, no espera a nadie. **Hecho el 6 oct en Chromium con v7.56** (`beta5/p13/prueba.py`): dos archivos de `main` (datos de ejemplo y bienvenida) entran con «Restaurar», 0 campos distintos, mismos totales, horas y plan, sin errores. Se repite con cada versión que va a `beta`. No comprobado en iPhone ni con un respaldo de semanas de uso.
5. `beta--nacatamal.netlify.app` responde con `x-robots-tag: noindex`, como la vista previa (no comprobado para un deploy de rama). Si no, se agrega en `netlify.toml` para las ramas.
6. El GET de `x-hc-boveda` en `beta--…` y `beta-prueba--…` (arriba): los dos dicen `boveda-beta`. Producción y vista previa no se comprueban con GET hasta que tengan el código nuevo.
7. **En el iPhone de Wilmer, con `beta-prueba`** (nunca en `nacatamal.netlify.app`, que puede tener sus datos): instalar; abrir sin internet; que suba de versión sola; atrás con el gesto; medir la primera apertura en 4G; y lo de v7.57 (6, 7, 10, la tira de 4, T4c, T4d).

---

#### U2 · «Ya pagué» con el interés del mes (cierra 6e5 D)

**Opción A (recomendada).** La hoja no cambia de forma. Lo único que cambia es que «Intereses incluidos» (`pInt`) arranca con el interés calculado en vez de 0.

**Regla de cálculo**
1. **Interés del mes** = redondear a colones (saldo al inicio del mes × tasa ÷ 1200). Es el mismo número que suma `simulate` en su mes 1.
   - «Saldo al inicio del mes» es el que reconstruye `monthStart()`: el saldo de hoy más el capital de los pagos regulares de este mes, sin contar los «extra».
2. **Lo que trae el campo** = interés del mes − intereses ya anotados en pagos regulares de **esa deuda y ese mes** (según la fecha del pago), sin bajar de 0.
   - Con dos pagos por quincena, el interés queda repartido, sin contarse dos veces y sin perderse.
3. **Si queda 0**, el campo arranca en 0 y sale `pay_int_done`.
4. **Tope:** el campo no pasa de total − póliza.
   - **Pago igual al interés** (total − póliza = lo que trae el campo): el capital queda en 0 y sale `pay_int_eq`. Cierra el hueco de 6e5 D («Pago exactamente igual a intereses»).
   - **Pago menor que el interés:** el capital queda en 0 y sale `pay_int_over`. El saldo no sube (igual que hoy). **Aquí la app y el motor se separan a propósito:** el motor sí haría crecer la deuda, y el banco también; el texto lo dice.
5. **Si la persona escribió en el campo**, la app no lo vuelve a tocar (`edited()`).
   - Cuando la app cambia el campo por el tope o por la fecha, actualiza también `defaultValue`, para que `edited()` no crea que lo escribió la persona.
6. **Cambiar la fecha** a otro mes recalcula el campo, si no fue editado. Hoy `pDate` no tiene escucha: es trabajo nuevo.
7. **Por tipo de deuda:**
   - Tarjeta: un campo; sale `pay_int_est_card`.
   - Préstamo: interés calculado más la póliza guardada (`d.ins`), como hoy; sale `pay_int_est_loan`.
   - Compra a cuotas: sin campo, sin cambios.
8. **Tasa que no se sabe:**
   - «No la sé» (`aprUnknown`) se calcula con el tope que ya usa la app (`RATE_CAP`: 36,48 % en colones, 30,11 % en dólares); sale `pay_int_est_guess`.
   - La deuda de la bienvenida (`aprAssumed`) se calcula con su 20 % supuesto; sale `pay_int_est_assumed`. Ahí nadie le preguntó la tasa: no se puede decir «porque no sabés tu tasa».
   - **La tasa del tope ahora pesa en un número que se ve.** Fuente: cuatro medios coinciden (36,48 % / 30,11 %, II semestre 2026); el cuadro 5508 del BCCR no abrió desde aquí: **no comprobado en la fuente oficial**. Wilmer lo mira desde su teléfono antes de pegar U2.
   - Se agrega `RATE_CAP_HASTA='2026-12-31'` junto a `RATE_CAP`. Con eso, la fecha que no se mueve (enero de 2027) tiene una prueba.
9. **Tasa 0 %:** el interés es 0.
10. **«Me cayó plata extra»** no cambia: interés 0.
11. **Pagos viejos** no se recalculan. Los saldos, las horas y los stickers ya ganados quedan igual.
12. **Deshacer** sigue devolviendo `principalOf(pago)`: queda exacto.
13. **Dos teléfonos con la misma deuda en el mismo mes**, antes de que llegue el pago del otro: el interés se cuenta dos veces. Se acepta en la beta, porque el respaldo va escondido (U1). Límite conocido.
14. **Cuando hay interés calculado, la línea `pay_int_est_*` reemplaza a `pay_hint`.** No se suman las dos líneas.

**Con 6l S (v7.59).** U2 va en la misma versión que el pago a medias (6l S, «Un pago a medias deja el resto para el mes que viene»), D1 y 8.
- **Dos pagos a medias el mismo mes:** el interés se reparte con la regla 2 (el segundo trae solo lo que falta), y lo pendiente del pago del mes se calcula con el capital de los dos, no con el total. Ningún interés se cuenta dos veces ni deja pendiente de más.
- **D1 (pago a la deuda de la bienvenida antes de armar el plan):** esa deuda tiene `aprAssumed`, así que el campo trae el interés al 20 % y sale `pay_int_est_assumed`. «Cuánto falta del pago del mes» (D1 e) se calcula con el total pagado, como dice D1; el interés no cambia esa cuenta.

**Lo que hay que decir con honestidad:** el cálculo no calza exacto con el estado de cuenta.
- BAC cuenta por días entre el corte y el pago. Según nuestro cálculo con el folleto de BAC (versión 9), el cálculo de la app da 6–9 % de más; no comprobado con un estado de cuenta real.
- Si se paga solo el mínimo, BAC cobra además un 1 % sobre el saldo financiado. Si ese 1 % se cobra sobre el mismo saldo que el interés, en el ejemplo son ₡6,200 más al mes y el cálculo se queda corto un cuarto. Sobre qué saldo lo cobra BAC: no comprobado.
- Con el ejemplo (Tarjeta BAC ₡620,000 al 36 % anual, 3 % al mes, mínimo de ₡55,500): después de 12 mínimos la app la deja en ₡0, y **todavía se deben** unos ₡96,000 (₡96,314, interés redondeado al colón); con el cargo del 1 % sobre el mismo saldo (mismo modelo: 4 % sobre el saldo del mes), unos ₡159,000 (₡158,709). Es nuestro cálculo con el folleto, no un estado de cuenta.
- Por eso los textos dicen «calculado» y mandan al estado de cuenta (tarjeta) o al comprobante (préstamo), nunca «exacto». El comprobante de una tarjeta no desglosa intereses (escéptico p2, R7).
- **Supuesto no comprobado:** que el saldo que la persona anotó es el de antes de cobrar el interés del mes que viene (así lo trata el motor). Si el saldo del estado de cuenta ya trae el interés del corte, restarlo otra vez cuenta menos avance del real (la app queda del lado prudente). Se pregunta en la beta.

**Ejemplo** (datos de ejemplo de la app):
- Tarjeta BAC: ₡620,000 al 36 % → interés ₡18,600. Con los ₡140,000 que trae Hoy (el plan del ejemplo), bajan ₡121,400.
- Carro: ₡9,200,000 al 11,5 % → ₡88,167, más la póliza de ₡18,000.

**Textos (A)**

| Clave | Español | English |
|---|---|---|
| `pay_int_est_card` | Calculado con tu tasa ({apr} %). Si tu estado de cuenta dice otro número, cambialo. | Worked out with your rate ({apr}%). If your statement shows a different number, change it. |
| `pay_int_est_loan` | Calculado con tu tasa ({apr} %). Si tu comprobante dice otro número, cambialo. | Worked out with your rate ({apr}%). If your receipt shows a different number, change it. |
| `pay_int_est_guess` | Calculado con {apr} % porque no sabés tu tasa. Buscala en tu estado de cuenta. | Worked out at {apr}% because you don't know your rate. Look for it on your statement. |
| `pay_int_est_assumed` | Calculado con {apr} %, una tasa que supusimos. Buscá la tuya en tu estado de cuenta. | Worked out at {apr}%, a rate we assumed. Look for yours on your statement. |
| `pay_int_done` | Los intereses de este mes ya están en tu pago del {date}. | This month's interest is already in your payment on {date}. |
| `pay_int_eq` | Este pago es igual a los intereses del mes: la deuda no baja. | This payment equals this month's interest: the debt doesn't go down. |
| `pay_int_over` | Este pago no alcanza para los intereses del mes (unos {interest}). Si no pagás más este mes, la deuda sube. | This payment doesn't cover this month's interest (about {interest}). If you don't pay more this month, the debt goes up. |

**Pruebas que tienen que poder fallar** (`pruebas/interestest.py`, con `assert` y reloj fijo; todas fallan con v7.56, donde el campo arranca en 0)
1. Tarjeta BAC: el campo trae 18600 y sale `pay_int_est_card`. La vista previa dice ₡121,400 con ₡140,000.
2. Carro: 88167 de interés, 18000 de póliza, y sale `pay_int_est_loan`.
3. Compra a cuotas: sin campo. Es un control, no tiene que fallar.
4. «No la sé»: en colones usa 36,48 y en dólares 30,11, con `pay_int_est_guess`. La deuda de la bienvenida usa 20, con `pay_int_est_assumed`. Cada caso pide su clave; falla si sale la otra.
5. Quincena:
   - primer pago de ₡15,000: el campo queda en 15000, con `pay_int_over`;
   - segundo pago del mismo mes: el campo trae 3600.
6. Segundo pago con el interés ya cubierto: el campo queda en 0, con `pay_int_done`. Si se cambia la fecha a un mes sin pagos, se recalcula.
7. Pago menor que el interés: el capital queda en 0, el saldo no cambia y el pago se puede guardar.
8. **Pago igual al interés:** deuda de ₡1,000,000 al 24 % (interés ₡20,000) y pago de ₡20,000: capital 0, sale `pay_int_eq` y no sale `pay_int_over`.
9. La persona escribe 17,530 y después cambia el monto: el campo no vuelve al calculado.
10. Cuando el tope cambia el campo, `edited()` sigue dando falso.
11. Deshacer después de un pago calculado: el saldo queda exacto, al céntimo.
12. Pagos viejos: al cargar el ejemplo, ningún pago guardado ni ningún saldo cambia.
13. «Me cayó plata extra» guarda el interés en 0.
14. **Dos pagos a medias el mismo mes** (con 6l S): el interés del segundo es lo que falta y lo pendiente del mes cuadra con el capital de los dos.
15. **D1 con interés:** un pago a «Todas mis deudas» antes de armar el plan trae el interés al 20 % y D1 e reparte igual que sin U2.
16. **Tope legal vencido:** la prueba falla si la fecha de hoy pasa `RATE_CAP_HASTA`. Se ve fallar con el reloj fijo en 2027-01-01.
17. Las líneas nuevas caben a 320/360/390 px, de día y de noche (`margenestest`, `botonestest`).
18. Paridad ES/EN.
19. **`mathcheck.py`:**
    - Se agrega `est_interest(balance, apr) = round(balance*apr/1200)`, escrito desde este spec.
    - Caso nuevo: anotar cada fila de «Pagos de este mes» sin tocar la hoja deja los saldos del mes 1 de la reimplementación, con ±₡1 de tolerancia.
    - Ese caso excluye los pagos iguales o menores que el interés (regla 4).
    - El motor no cambia: las 240 + 400 comparaciones siguen igual.

---

#### U3 · No perder datos

**Lo que se sabe:**
- Safari borra todo lo que guarda la app después de 7 días **de uso de Safari** sin tocarla (WebKit, 2020).
- La app instalada en inicio no está sujeta a esa regla, y **guarda sus datos aparte de Safari**: «the website data of home screen web applications is kept isolated from Safari» (webkit.org/tracking-prevention, sección «Home Screen Web Application Domain Exempt From ITP»; primaria, Apple, 2020; abierta el 6 oct). Es la base de la lección 14 de BITÁCORA y de `PLAN-PRUEBAS-BETA.md` l. 279: no se corrigen.
- `persist()` ayuda, pero nadie dice que saque de la regla de 7 días.

**Lo que no está comprobado:**
- Que eso siga igual en iOS 26/27: la fuente es de 2020. Decide la prueba 1 de Wilmer. Si dice otra cosa, se agrega una nota a BITÁCORA y se corrige la l. 279 del plan con U4.
- Qué navegador abre WhatsApp.
- Los nombres de los botones en iOS 26/27.

**Opción B (recomendada; si la prueba 1 dice que comparten datos, alcanza con la tarjeta de Hoy):**

1. **Pantalla en la bienvenida**, antes de la primera pregunta.
   - **Cuándo sale:** en iPhone, si la app no está instalada y no tiene datos. También en Chrome de iPhone y dentro de otras apps.
   - **iPad:** no se detecta (Safari de iPad se presenta como Mac por defecto). Se acepta para la beta.
   - **Tres versiones de la pantalla:**
     - **Dentro de Instagram o Facebook** (se reconocen por el agente; la detección no está comprobada): el mensaje principal es `inst_app_h` y `inst_app_b`, con el botón `inst_copy` (copia el enlace) e `inst_later`. No ofrece «Ya la agregué», porque desde ahí no se puede.
     - **Chrome de iPhone** (agente con `CriOS`): los pasos de Safari no sirven ahí; el texto principal es `inst_nosh`, con `inst_copy` e `inst_later`.
     - **En todos los demás casos** (Safari, o una vista de WhatsApp): la pantalla normal, con `inst_nosh` debajo de los pasos. **WhatsApp no se puede reconocer:** su vista se ve igual que Safari. Por eso a quien abra desde WhatsApp solo le queda «¿No ves Compartir?». Cuál vista usa WhatsApp hoy en iOS 26/27: lo dice la prueba 2 de Wilmer.
   - **Instalada** = `matchMedia('(display-mode: standalone)').matches || navigator.standalone === true`.
   - **Botones:** «Ya la agregué» muestra `inst_open`; «Seguir aquí por ahora» sigue a la bienvenida.
   - **Al recargar:** si se recarga en la pantalla, vuelve a la pantalla. Si la persona eligió seguir, no vuelve a salir.
2. **Tarjeta en Hoy** (iPhone sin instalar): sale desde la siguiente apertura después de terminar la bienvenida, nunca en la misma. Alcanza una bandera en memoria. «Ahora no» la esconde 7 días.
3. **Android:** sin pantalla en la bienvenida, porque los datos se comparten (no comprobado con fuente primaria).
   - Si llegó `beforeinstallprompt`, sale una tarjeta con «Instalar» al terminar Armá tu plan. «Ahora no» la esconde 30 días.
   - Antes de la beta: una pasada en Chromium con agente de Android (la hacemos solos) y, en el ensayo, un Android prestado de verdad: abrir el enlace desde WhatsApp, instalar y «Contanos» con `whatsapp://` y `wa.me`. El plan pide por lo menos 1 persona con Android.
4. **Copia en archivo:** una tarjeta cada 30 días desde la última copia (o desde el primer plan), si hay al menos una deuda. «Ahora no» la esconde 30 días.
5. **Pasar los datos de Safari a la app instalada:** en la bienvenida de la app instalada aparece «Tengo una copia guardada», que abre el «Restaurar» de hoy. Con el respaldo escondido (U1), ocupa el lugar de `ob_join`.
6. **Reglas para no molestar:**
   - Una tarjeta por vez, y como mucho **una por semana**.
   - Instalar gana sobre la copia.
   - Nunca encima de la bienvenida a medias, de Armá tu plan, del recorrido, de una hoja o de una confirmación.
   - Nunca con datos de ejemplo.
7. **Estado nuevo:**
   - `S.bkAt` es la fecha de la última copia descargada. `S.nudge` guarda `{inst, bk}` con las fechas de «Ahora no».
   - **No van en `SH_KEYS`**: son de cada teléfono. Sí van en el archivo de respaldo.
   - `okFile` las valida: si no son una fecha ISO válida, se descartan. Una fecha rota no puede dar «NaN».
   - «Borrar todo» las borra.
8. **Prefijo `inst_`:** `ins_` ya significa «seguro» en el código (`wz_ins_h`, `pIns`, `d.ins`).
9. **`sy_install` y la guía** usan los mismos pasos que `inst_s1`–`inst_s3`. `sy_install` no se ve mientras `SW_RESPALDO=false` (U1); cuando el respaldo vuelva, no puede haber dos textos distintos para lo mismo.
10. **Bajar el archivo desde la app instalada en iPhone:** sin comprobar. Si `<a download>` falla, se usa `navigator.share({files})`.

**Textos.** `inst_s1`–`inst_s3` son **provisionales**: se copian tal como salen en el iPhone de Wilmer (prueba 3), en español y en inglés.

| Clave | Español | English |
|---|---|---|
| `inst_h` | Primero, ponela en tu inicio | First, add it to your Home Screen |
| `inst_b` | Así tus datos están más seguros. | Your data is safer that way. |
| `inst_s1` | 1. Tocá Compartir (o «···» y después Compartir). | 1. Tap Share (or “···”, then Share). |
| `inst_s2` | 2. Tocá «Agregar a inicio». | 2. Tap “Add to Home Screen”. |
| `inst_s3` | 3. Dejá encendido «Abrir como app web» y tocá Agregar. | 3. Keep “Open as Web App” on and tap Add. |
| `inst_nosh` | ¿No ves Compartir? Abrí este enlace en Safari. | Can't find Share? Open this link in Safari. |
| `inst_app_h` | Primero, abrila en Safari | First, open it in Safari |
| `inst_app_b` | Desde aquí no se puede poner en tu inicio y tus datos se pueden perder. Copiá el enlace y pegalo en Safari. | From here it can't go on your Home Screen, and your data could be lost. Copy the link and paste it in Safari. |
| `inst_copy` | Copiar enlace | Copy link |
| `inst_done` | Ya la agregué | I added it |
| `inst_later` | Seguir aquí por ahora | Continue here for now |
| `inst_open` | Ahora abrila desde el ícono. | Now open it from the icon. |
| `inst_card` | Ponela en tu inicio para que tus datos estén más seguros. | Add it to your Home Screen to keep your data safer. |
| `inst_how` | Cómo | How |
| `inst_card_and` | Instalala: abre más rápido. | Install it: it opens faster. |
| `inst_android` | Instalar | Install |
| `ob_file` | Tengo una copia guardada | I have a saved copy |
| `bk_card` | Guardá una copia de tus datos. | Save a copy of your data. |
| `bk_btn` | Guardar copia | Save copy |
| `nudge_no` | Ahora no | Not now |

**Pruebas que tienen que poder fallar** (todas fallan con v7.56, que no tiene nada de esto)
1. Con un agente de iPhone, sin `standalone` y sin datos, la bienvenida empieza con `inst_h`. Con `standalone`, no sale. Con un agente de Android, no sale. Con un agente de Instagram en iPhone, sale `inst_app_h` sin «Ya la agregué», e `inst_copy` copia la URL de la app. Con un agente de Chrome de iPhone (`CriOS`), el texto principal es `inst_nosh`. Con un agente de iPad que se presenta como Mac, no sale (control).
2. Recargar en la pantalla deja la pantalla. Después de «Seguir aquí por ahora», recargar no la vuelve a mostrar.
3. La tarjeta de Hoy no sale en la primera apertura, sí en la siguiente. «Ahora no» la esconde 7 días con el reloj fijo.
4. Nunca salen dos tarjetas a la vez, ni dos en la misma semana. Con datos de ejemplo no sale ninguna.
5. La tarjeta de copia sale a los 30 días de `bkAt`. Después de «Guardar copia», `bkAt` es hoy.
6. Un archivo con `bkAt:"no es fecha"` entra sin «NaN» y sin caerse.
7. Un paquete de otro teléfono no trae `bkAt` ni `nudge`.
8. «Borrar todo» deja sin `bkAt` y sin `nudge`.
9. Todo cabe a 320/360/390 px, de día y de noche. Paridad ES/EN. Ninguna clave nueva empieza con `ins_`.
10. Pasada con agente de Android en Chromium: sin pantalla de la bienvenida; con `beforeinstallprompt` simulado, la tarjeta «Instalar».
11. **En el iPhone de Wilmer:** Safari → instalar → ¿abre vacía?; `persisted()` en Safari y en la app instalada; el enlace desde WhatsApp; descargar y restaurar el archivo desde la app instalada; los nombres de los botones en español y en inglés.
12. **En un Android prestado (ensayo):** abrir desde WhatsApp, instalar, «Contanos».

---

#### U4 · «Contanos», y la guía y la encuesta al día

**Opción A (recomendada): WhatsApp.**
- **La fila:** «Contanos ›», de última en Ajustes, debajo de «Más ›».
- **Solo en la beta:** la controla una constante `BETA=true`, no la dirección. **Antes de pasar cualquier cosa a `main`, `BETA=false`.**
- **La hoja trae:**
  - la pregunta, un cuadro de texto y la línea técnica en gris, con «Quitar esta línea»;
  - el botón «Abrir WhatsApp» y el botón «Copiar», siempre visible.
- **Cómo se abre WhatsApp:** primero se prueba `whatsapp://send?phone=…&text=…`, con `wa.me` de respaldo. Cuál funciona desde la app instalada en iPhone y en Android: no comprobado. `fb_wa_note` no se publica hasta probarlo.
- **La línea técnica:**
  - Lleva versión · ancho × alto · iPhone/Android/otro · instalada o en el navegador · idioma · día/noche · pestaña.
  - Nunca lleva montos, nombres, deudas, fechas de pagos ni el agente completo.
  - Junta palabras del diccionario con «·». **Es una excepción a la regla 7** (no es una frase, es una lista de datos); se le pregunta a Wilmer en la pregunta 4.
- **El texto:**
  - Va con `encodeURIComponent`, y con `esc()` si alguna vez se muestra.
  - Tiene un tope de 1.000 caracteres (criterio propio, sin fuente), con la sacudida que ya existe.
  - Mientras se escribe, se guarda un borrador en una clave aparte de localStorage, fuera del respaldo y fuera de `S`. El borrador se borra al tocar «Abrir WhatsApp» o «Copiar».
- **`APP_V`:** una constante nueva con la versión. Una prueba falla si no coincide con `CACHE` de `sw.js`.
- **El número** (pregunta 5) vive en un solo lugar, compartido con `encuesta.html`, o una prueba compara los dos.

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
- Solo en español (H3).

**Encuesta (`app/encuesta.html`).** Se aplica la lista E1–E18 del informe p4, con estas correcciones:
- **E1:** el enlace que manda Wilmer lleva `?v=`. Sin `?v=`, dice «beta». No sale «alpha 6.15».
- **E2:** se quita «se mandan solas».
- **E3:** se quita el PRO a US$2.99.
- **E9:** se quita la nota «un solo lugar»; «la más cara» sale en unas 24 claves.
- **Recorte (pregunta 6, A):** sin E16 ni la pregunta de facturas. La pregunta `pago` («Cómo me pagan») se queda (ver U5, «Corrige 6e9 B»).
- **E7:** cada pregunta nueva entra también a `LABELS`.

**Plan de pruebas:** se aplican P1–P18 y R1–R6 del informe p4 en `PLAN-PRUEBAS-BETA.md` y `PLAN-PRUEBAS-RESUMEN.md`. Además:
- l. 279 («la de Safari guarda los datos aparte»): se queda; la respalda WebKit (U3). Cambia solo si la prueba 1 de Wilmer dice otra cosa.
- Personas: 5 a 8, por lo menos 1 con Android.

**Pruebas que tienen que poder fallar**
1. La URL armada no contiene montos, el nombre ni el nombre de una deuda, con datos de ejemplo que los tienen. **Verla fallar** con una línea técnica que meta un monto a propósito.
2. Con `BETA=false`, la fila no existe. **Se corre sobre lo que va a `main`.**
3. `APP_V` es igual a la versión de `CACHE`. Falla si se sube una sin la otra.
4. «Quitar esta línea» saca la línea de la URL.
5. El borrador sobrevive a recargar y se borra al mandar.
6. La fila cabe a 320/360/390 px con Ajustes a pantalla completa (v7.57).
7. Paridad ES/EN, incluidas `fb_inst`, `fb_web`, `fb_day` y `fb_night`.
8. La encuesta: ninguna pregunta nueva queda fuera de `LABELS`; no aparecen «alpha», «US$2.99» ni «se mandan solas»; `pago` sigue.
9. La guía: no aparecen «nadie más los ve» ni «Son 4 pasos».
10. En el iPhone de Wilmer y en el Android del ensayo, con la app instalada desde la URL de beta: ¿abre WhatsApp? ¿se vuelve a la app?

---

#### U5 · Ingreso sin día de pago fijo (el barbero)

**Lo que se sabe:** «el barbero gana diario y es su propio jefe» (Wilmer, 6 oct; 6l T7). Por eso la variante **D (por día) es la base**. La variante S (por semana) queda escrita por si el barbero dice que piensa por semana. **Se construye una sola**, la que elija su respuesta.

**Antes de construir, el barbero contesta cuatro preguntas:**
1. Un día normal de trabajo, ¿sabés cuánto te queda? ¿O pensás por semana? (elige D o S)
2. ¿Pagás el local o el sillón? (decide si la pista nombra el local)
3. ¿Cuántas horas trabajás a la semana? (si son más de 50, se recomienda la B de la pregunta 8)
4. ¿Pagás la Caja por tu cuenta? (si sí, la pista dice «después del local, los materiales y la Caja»)

Idealmente, las contestan también las otras personas de la beta.

**Corrige 6e9 B (l. 513 y 529):**
- Para la beta hay **dos modos**: «un día fijo del mes» (como hoy) y «no tengo día fijo». Si Wilmer elige la C de la pregunta 7, se suma «cada quincena» como tercer modo (dos `BYMONTHDAY`, el período sigue siendo el mes); eso agrega pruebas y no está escrito aquí.
- La quincena y la semana con su propio día de pago quedan para después.
- **La frase de quincena en Tu plata** («Este número es para todo el mes; si te pagan por quincena…») salió en `880eb10` («demasiado texto») y no vuelve.
- **La pregunta `pago` de la encuesta** se queda en la encuesta recortada (U4).
- `mathcheck.py` **no cambia**, porque el motor no usa salario ni frecuencia. El modelo independiente que cambia es `rtest.py`.

**Datos**
- **`S.salary` sigue siendo lo del mes**, y es la única fuente del monto.
- **Clave nueva `S.payEvery`:**
  - `'free'` = sin día fijo. Si falta, es día fijo, como hoy.
  - Va en `SH_KEYS`: el plan compartido tiene un solo modo, igual que hoy tiene un solo `payday`.
  - `okShared` y `okFile` aceptan que falte o un texto `/^[a-z_]{1,20}$/`. Un valor desconocido se lee como día fijo.
  - Entra en `dataSig()` y se borra con «Borrar todo».
- **Solo con la variante D, clave nueva `S.workDays`:** entero de 1 a 7, los días que trabaja a la semana. En `SH_KEYS`, `dataSig()` y «Borrar todo». `okShared` y `okFile` rechazan lo que no sea un entero de 1 a 7.
- **`S.payday` no se toca.** `normPlan` lo recorta a 1–31, así que no sirve para guardar el modo.
- **Fusión con un teléfono viejo: excepción a «lo borrado gana» (6j, syn-09), solo para las claves de `NEW_KEYS`** (hoy `payEvery`, y `workDays` con la variante D):
  - Para esas claves, que el valor remoto falte **no cuenta como borrado**: se queda el local.
  - Sin esto, basta con abrir la app vieja para borrar el modo (`syncNow` sube el plan sin la clave).
  - Para todas las demás claves, lo borrado sigue ganando.
  - El teléfono viejo sigue mostrando «día fijo» hasta que se actualice.
  - Costo conocido: mientras convivan las dos versiones, cada apertura del viejo sube el plan sin la clave y cada apertura del nuevo la vuelve a subir. No se pierde nada; son subidas de más. Con el respaldo escondido en la beta (U1), casi no toca a nadie.

**Período con «sin día fijo»**
- **`paydays()`** devuelve el mes del calendario: `last` = día 1 de este mes, `next` = día 1 del siguiente, `days` = días del mes. Es lo mismo que hoy con `payday:1`.
- **Lo que no cambia de fórmula:** `weekAmount()`, `monthParts()` y el ✓ del ahorro. **«Por semana» de quien cobra por mes no cambia** (spec 6e9 B, aceptado el 28 set).
- **Sin evento «Hoy te pagan»** en el calendario (.ics). Como la app no cancela eventos, quien ya agregó los recordatorios con día fijo tendría el evento viejo cada mes: en modo libre el .ics manda ese mismo `UID` con `STATUS:CANCELLED`. Cómo lo toma el Calendario del iPhone: no comprobado.
- **Fuera de U5, pero conocido:** la bienvenida guarda `payday:30` para **todos**. Quien cobra el 15 ve «hasta el 30» hasta que lo cambia en Ajustes. No se arregla aquí.
- **Cambiar de modo** con pagos ya anotados: el período salta. Se prueba que ningún pago cuente dos veces ni se pierda en «Tu mes».

**Bienvenida (pregunta 7, A)**
- **El enlace:** debajo del campo de la pregunta 3 aparece `ob_h3_door`. Al tocarlo, la misma pantalla cambia según la variante, con `ob_h3_back` para volver.
- **Variante D (por día, la base):**
  - Pide `ob_q3d` (un día) y `ob_q3days` (días a la semana, 1–7), con `ob_h3whint` y `ob_h3dnote`.
  - Se guarda `S.salary = round(día × días × 52 ÷ 12)`, `S.workDays = días` y `payEvery:'free'`.
  - Quien cobra por semana (asalariado) pone su semana ÷ días. Es un costo: se mide en la beta.
- **Variante S (por semana):**
  - Pide `ob_q3w`, con `ob_h3whint` y `ob_h3wnote`.
  - Se guarda `S.salary = round(semana × 52 ÷ 12)` y `payEvery:'free'`.
- **La revelación** (horas = deuda ÷ (salario ÷ 173)) usa ese mes.
- **Lo flojo, a propósito:** las fuentes leídas (YNAB, CFPB) usan una base normal o apenas debajo del promedio, no la floja (escéptico p5-ingreso §5). Aquí se pide lo flojo, como el «mes flojo» que ya tiene la app (`ob_h3note`, `sal_hint`): la hora vale menos y la deuda pesa más horas. «Flojo × 52 ÷ 12» da menos que un mes flojo real, porque un mes rara vez tiene solo días o semanas flojas. Wilmer lo ve en la pregunta 7.
- **La pista del local** es solo «si tenés negocio». Con la respuesta 4 del barbero, se elige uno de los dos textos de `ob_h3whint` (abajo).
- **Al recargar** en esa pantalla, sigue en esa pantalla.

**Ajustes**
- **La fila «Día de pago»:** muestra «No tengo día fijo» cuando el modo es libre.
- **La hoja del día de pago:** usa el `.seg` que ya existe (idioma, tema), con `pay_fixed` y `pay_none`, y el campo del día solo con `pay_fixed`.
- **La hoja del ingreso con el modo libre:**
  - D: los campos `f_salary_d` y `f_workdays`; muestra round(mes × 12 ÷ 52 ÷ días) y `sal_eqmonth`. Al guardar, el mes es round(día × días × 52 ÷ 12).
  - S: el campo `f_salary_w`; muestra round(mes × 12 ÷ 52) y `sal_eqmonth`. Al guardar, el mes es round(semana × 52 ÷ 12).
  - **Si se abre y se guarda sin tocar, `S.salary` no cambia**, aunque redondear ida y vuelta dé otro número.

**Horas (pregunta 8, A):**
- 173 al mes, como todos. Sin pregunta nueva en la app.
- Si el barbero contesta más de 50 horas a la semana, se recomienda la B (preguntar las horas).
- Ojo: 40 × 52 ÷ 12 = 173,33, no 173. Si algún día se pide «horas a la semana», 40 tiene que guardar 173.

**«Apartá por semana» (H4):** fuera. Si algún día entra, se redondea **para arriba** a mil y la frase nombra lo que suma (deudas, ahorro y gastos del año).

**Textos.** Las claves `_nf` salen solo con `payEvery:'free'`; las de hoy quedan igual para los demás. No llevan versión `_nf` las claves sin uso (`hero_free`, `hero_all_done`, `mn_order_eb`, `until_body`) ni las que v7.57 quite (`r_*`). Antes de construir, revisar la lista contra v7.57.

Comunes a las dos variantes:

| Clave | Español | English |
|---|---|---|
| `ob_h3_door` | ¿Te entra por día o por semana? | Paid by the day or the week? |
| `ob_h3whint` | Si tenés negocio, lo que te queda después del local y los materiales. | If you run a business, what's left after your space and supplies. |
| `ob_h3whint` (si el barbero paga la Caja) | Si tenés negocio, lo que te queda después del local, los materiales y la Caja. | If you run a business, what's left after your space, supplies and social security. |
| `ob_h3_back` | Me llega igual cada mes | I get the same every month |
| `pay_fixed` | Un día fijo | A fixed day |
| `pay_none` | No tengo día fijo | No fixed payday |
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
| `rem_hint_nf` | Agregá a tu calendario un recordatorio para cada deuda (2 días antes y el mismo día, todos los meses). Si cambiás tus deudas, tocalo otra vez. | Add a reminder for each debt to your calendar (2 days before and on the day, every month). If you change your debts, tap it again. |

Variante D (por día):

| Clave | Español | English |
|---|---|---|
| `ob_q3d` | En un día de trabajo, ¿cuánto te queda para la casa? | On a work day, how much do you keep for home? |
| `ob_q3days` | ¿Cuántos días trabajás a la semana? | How many days a week do you work? |
| `ob_h3dnote` | Si cambia, poné lo de un día flojo. | If it changes, use a slow day. |
| `f_salary_d` | Lo que te queda en un día | What you keep in a day |
| `f_workdays` | Días que trabajás a la semana | Days you work a week |

Variante S (por semana):

| Clave | Español | English |
|---|---|---|
| `ob_q3w` | En una semana, ¿cuánto te queda para la casa? | In a week, how much do you keep for home? |
| `ob_h3wnote` | Si cambia, poné lo de una semana floja. | If it changes, use a slow week. |
| `f_salary_w` | Lo que te queda en una semana | What you keep in a week |

Nota: `rem_hint` de hoy dice «Agrega…» / «Adds…» (describe el botón). La clave nueva va en imperativo en los dos idiomas («Agregá» / «Add»), con voseo.

**Pregunta abierta para las personas, no para el código:** el día 2, «Te quedan ₡200,000 este mes» puede sonarle al barbero a plata en la mano, cuando todavía no le entró. Se mide en la beta.

**Pruebas que tienen que poder fallar** (con reloj fijo; amplían `rtest.py`, `v734test.py`, `synctest.py` y `syncfix.py`). Se escriben para la variante que se construya; las marcadas D o S solo para esa.
1. Con `payEvery:'free'`, ninguna pantalla (Hoy, Tu plata, el recorrido) dice «hasta el» ni «te paguen». Falla con v7.56, donde la bienvenida pone `payday:30`.
2. Con el modo libre y los mismos números, «Por semana», «Te quedan» y «Tu mes» son iguales a los de `payday:1`.
3. **Control:** «Por semana» de quien cobra por mes, con períodos de 28, 30 y 31 días, es igual a v7.56.
4. El ✓ del ahorro anotado el día 3 sigue el día 20 en modo libre.
5. **D:** bienvenida con ₡25,000 por día y 6 días → `S.salary` 650000, `S.workDays` 6. Una deuda de ₡1,000,000 son 266 horas. **S:** ₡150,000 por semana → `S.salary` 650000; la misma deuda, 266 horas.
6. Ajustes: abrir el ingreso y guardar sin tocar no cambia `S.salary`, con montos que no redondean igual ida y vuelta.
7. En modo libre, el .ics trae el `UID` del evento de pago con `STATUS:CANCELLED` y sin regla de repetición; con día fijo, el evento normal. Falla con v7.56.
8. Cambiar de modo con pagos anotados: «Tu mes» no cuenta ningún pago dos veces.
9. Dos teléfonos (uno con v7.56 y otro con la versión nueva): el nuevo no pierde `payEvery` (ni `workDays` en D) después de que el viejo abre la app. Falla sin la regla `NEW_KEYS`.
10. **Lo borrado gana sigue:** el caso de `syncfix.py` de syn-09 pasa igual; una deuda borrada en un teléfono no vuelve.
11. `okShared` y `okFile` rechazan `payEvery:"<b>x</b>"` y `payEvery:5`. Un valor futuro, como `'week'`, no desconecta y se lee como día fijo. **D:** rechazan `workDays` 0, 8, 2.5 y `"x"`.
12. El enlace, la pantalla de la variante y el `.seg` de Ajustes caben a 320/360/390 px, de día y de noche, con el teclado abierto.
13. Paridad ES/EN: las 16 claves comunes (`ob_h3whint` cuenta una vez) y las 5 de D o las 3 de S, según la que se construya.
14. Recargar en la pantalla de la variante deja esa pantalla.
