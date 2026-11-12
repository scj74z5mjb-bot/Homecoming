# Idea: deudas en colones y dólares con tipo de cambio automático

**Estado: idea de Wilmer (2026-10-02). No hay ninguna decisión tomada y no se implementa todavía.** No se toca la app, ni la tasa (APR), ni el formato de montos. Cuando sea el momento, se empieza por el Paso 0 y por las preguntas del análisis del final.

Dos partes: (1) el prompt de Wilmer, sin los montos del ejemplo; (2) el análisis del Paso 0 que hizo Claude, solo como insumo.

---

# Tarea: deudas en colones y dólares con tipo de cambio automático

## Antes de empezar
Leé `CLAUDE.md` completo y después `docs/HOMECOMING-v7-SPEC.md`. Sus reglas
mandan sobre este prompt. Las que más pesan acá:
- El spec se actualiza antes que el código. Yo apruebo cada cambio visual o
  de comportamiento.
- Un commit por cambio, mensaje claro en español.
- Cada versión sube el caché en `app/sw.js` (hoy `homecoming-v7.16`).
- Ediciones exactas en `index.html`: el texto a reemplazar aparece una sola vez.
- Nada de regex con lookbehind `(?<`.
- Toda frase visible va en I18N, en español y en inglés, sin concatenar pedazos.
- El motor `simulate` tiene que coincidir con `pruebas/mathcheck.py`.
- Corré las 7 pruebas de `pruebas/` después de cada cambio. Todas pasan, sin
  errores de consola.

Otras reglas de esta tarea:
- Mantené el lenguaje visual actual de v7 (no v6). No cambies CSS, fuentes
  ni colores sin mostrarme una propuesta primero.
- Usá controles nativos (pickers, teclado numérico del sistema).
- Todo lo que la app hace con los números se puede explicar en pantalla.
- Tono sin culpa.

## Lo que ya sabemos del código (verificado el 2026-10-02 sobre v7.16)
No lo vuelvas a investigar desde cero. Confirmá que sigue igual y seguí.

Todo vive en `app/index.html` (~1.484 líneas; la línea 286 es el mapa de arte
en base64, 2,6 MB: no la imprimas, usá `grep -n` y `cut -c1-300`).

- **Estado:** objeto global `S`, guardado entero en localStorage con la llave
  `homecoming.v7.proto` (`load()`/`save()`). No hay versión de esquema ni
  migraciones; solo defaults sueltos (`S.cur||'₡'`, `d.type||…`).
- **Deuda:** `{id, name, type:'card'|'loan', balance, apr, min, due, ins,
  aprUnknown?, onb?}`. `apr` es tasa ANUAL en %; el interés mensual es
  `balance*apr/1200`. `ins` (póliza) solo en préstamos y `≤ min`. Los montos son
  `Number`; el motor redondea a céntimos con `cents()`.
- **Motor:** `simulate(debts,budget,method,opts)`. Cada mes: interés → bolsa
  (`budget`, + `opts.oneTime` en mes 1, 0 si `pauseMonth`) → pólizas →
  mínimos de capital → el resto a UNA deuda según `rank()` (bola de nieve =
  menor saldo; avalancha = mayor `apr`, empate por menor saldo). No existe
  «tsunami».
- **Horas de vida:** `hourly()=S.salary/S.hours` (173). En el onboarding el 173
  está fijo (`onbData.sal/173`).
- **Moneda hoy:** `S.cur` es solo un símbolo (`₡ $ € £ MX$`) en Ajustes; el
  texto `currency_hint` dice «Solo cambia el símbolo. No se convierte nada».
  `money()` usa `Math.round(n).toLocaleString('en-US')`: coma de miles, sin
  decimales (spec L58). `RATE_CAP={'₡':36.48,'$':30.11}` ya existe para «No la sé».
- **Pagos:** «Ya pagué» (`payConfirm`) guarda `{id,debt,date,total,interest,ins}`
  y resta capital. «Me cayó plata extra» (`extraConfirm`) guarda `extra:true`.
  Deshacer usa `principalOf()`.
- **Respaldo:** exporta `S` completo (`homecoming-respaldo-AAAA-MM-DD.json`).
  Restaurar (`restoreFromFile`) solo valida que `debts` y `payments` sean
  arreglos y hace `S=Object.assign(sample(),d)`. Sin versión.
- **CSV:** `homecoming-pagos.csv`, columnas Fecha, Deuda, Monto total pagado,
  Intereses incluidos, Pólizas y cargos incluidos, Capital, h.
- **Red:** la app no hace ningún `fetch`. `sw.js` deja pasar sin caché todo lo
  que no sea del mismo origen. No hay CSP.
- **Despliegue:** Netlify publica `app/` (`netlify.toml`, sin build). El dominio
  no está en el repo. En el caso A no hace falta.
- **Secretos:** no hay ninguno en el repo.
- `pruebas/mathcheck.py` fija Chromium en `/opt/pw-browsers/chromium-1194/…`;
  si no existe, usá `CHROME=…`.

## Lo que ya sabemos de las fuentes
- **Hacienda: probado el 2026-10-01, 18:44 hora de Costa Rica. CASO A.**
  `GET https://api.hacienda.go.cr/indicadores/tc/dolar`, sin token.
  - HTTP/2 200, `content-type: application/json; charset=utf-8`.
  - `access-control-allow-origin: *`, con o sin header `Origin`.
  - Un `OPTIONS` de preflight responde 204 con `allow-methods: GET,HEAD,…`.
  - Cuerpo real:
    `{"venta":{"fecha":"2026-10-01","valor":460.73},"compra":{"fecha":"2026-10-01","valor":454.78}}`
  - `valor` hoy es NÚMERO; la fecha es `AAAA-MM-DD`, sin hora ni zona.
  - Confirmado en el navegador: `fetch` desde `http://localhost:8765` en
    Chromium headless devolvió 200 y el JSON completo, sin error de CORS.
  - También manda `set-cookie` y `cache-control: no-store`. Akamai está adelante.
  - Docs oficiales: `https://api.hacienda.go.cr/docs`. Límite publicado:
    «20 solicitudes/seg en 5 seg». También existen `/indicadores/tc` (dólar +
    euro) y `/indicadores/tc/dolar/historico?d=AAAA-MM-DD&h=AAAA-MM-DD`; el
    histórico respondió **503** las dos veces que lo probé. No dependas de él.
- **Cuidados del cliente que salen de esa prueba:**
  - `fetch(url, {credentials:'omit'})`, sin headers propios: así no hay
    preflight y no se manda cookie.
  - El validador acepta `valor` como número O como texto (un ejemplo de 2019
    lo mandaba como texto) y rechaza todo lo demás.
  - **No uses `new Date("2026-10-01")`:** lo interpreta como medianoche UTC y
    en Costa Rica muestra «30 set». Guardá la fecha como texto y formateala
    a mano.
  - Poné un timeout (por ejemplo, 8 s con `AbortController`).
  - `sw.js` no intercepta otros orígenes. Correcto: el respaldo offline es el
    valor guardado en localStorage, no el caché del service worker.
- **BCCR (respaldo):** la API vigente es la REST del SDDE,
  `https://apim.bccr.fi.cr/SDDE/api/Bccr.GE.SDDE.Publico.Indicadores.API`,
  con token Bearer (registro en bccr.fi.cr/indicadores-economicos/servicio-web).
  Indicadores 317 (compra) y 318 (venta). Estándar:
  `gee.bccr.fi.cr/indicadoreseconomicos/Documentos/DocumentosMetodologiasNotasTecnicas/Estandar_API_SDDE.pdf`.
  El servicio SOAP viejo (`wsindicadoreseconomicos.asmx`) puede seguir vivo;
  confirmá cuál está vigente antes de usarlo.
- **Formato:** `Intl.NumberFormat("es-CR")` NO da el formato pedido. Da
  `1 234 567,89` con espacio duro (U+00A0) para miles. Formateá a mano.

## Paso 0: verificación. No escribas código de la app todavía.

### 0.1 Confirmá el mapa de arriba
Confirmá en 10 líneas que lo de «Lo que ya sabemos del código» sigue igual, y
listá qué funciones y pantallas tocarías.

### 0.2 Hacienda: ya probado, caso A
Repetí solo el curl simple para confirmar que nada cambió (si el contenedor
bloquea el dominio, decímelo; no lo des por probado). Si cambió el formato o
desapareció el CORS, pará y avisame.

Decisión tomada: **caso A**. El cliente llama a Hacienda directo, sin
servidor. No hay función de Netlify ni BCCR en esta tarea; dejá el adaptador
del BCCR preparado, vacío, sin token.

### 0.3 Decisiones que necesito que me plantees (con tu recomendación)
1. **Formato de montos.** Hoy toda la app usa `₡1,234,568` (coma, sin decimales).
   Lo pedido es `₡1.234.567,89`. Cambiarlo es un cambio visual de TODA la app.
   ¿Toda la app, o solo donde hay dólares? ¿Con o sin decimales en colones?
2. **Tasa.** Hoy se guarda anual (`apr`). Propongo seguir guardando `apr`
   anual nominal (mensual × 12, exacto) para no romper el motor ni
   `mathcheck.py`, y aceptar la entrada mensual o anual en el formulario.
   Si recomendás guardar mensual, justificalo.
3. **Enteros en unidad menor.** Hoy los montos son `Number`. Pasar todo a
   céntimos enteros toca el motor, `mathcheck.py`, pagos y respaldo. Decime
   si lo hacemos ahora o como cambio aparte, y qué riesgo tiene cada opción.
4. **`S.cur` y el salario.** ¿Qué pasa con el selector de símbolo actual?
   El salario, el presupuesto y el fondo de emergencia, ¿en qué moneda están?
   ¿Qué pasa con un usuario que hoy tiene `S.cur='$'`?
5. **Bolsa del plan.** El presupuesto mensual es una sola bolsa en colones.
   Para pagar un saldo en dólares hay que convertir la bolsa al tipo de venta.
   Explicá cómo lo hace el motor sin dejar de calcular intereses en USD.
6. **Bola de nieve entre monedas.** «Menor saldo» compara montos en monedas
   distintas: hay que convertir a colones solo para ordenar. Confirmalo.
7. **X horas** para refrescar el tipo, y **rango plausible** para validar.
   Mi punto de partida: X = 12 h; rango ₡300–₡900; rechazar un cambio de más
   de 5 % contra el último valor bueno. Corregime si no tiene sentido.

### 0.4 Plan
Con 0.1 a 0.3, proponé un plan de 10 a 20 líneas, el
cambio al spec que necesitás y la lista de commits. Esperá mi aprobación.

## Modelo de datos (sujeto a lo que decidamos en 0.3)
- Cada saldo tiene `moneda: "CRC" | "USD"`.
- Nunca conviertas al guardar. Cada saldo queda en su moneda.
- Tarjeta con dos monedas: una deuda con `saldos: [{ moneda, saldo, tasa,
  minimo }]`. Una deuda normal tiene un solo saldo. El motor simula cada saldo
  como unidad propia; la pantalla los agrupa por deuda.
- Pólizas: siguen solo en préstamos.
- Migración: agregá `S.version` (esquema 2). Al cargar y al restaurar, toda
  deuda sin `saldos` pasa a un saldo CRC con sus mismos valores. Los respaldos
  viejos se restauran sin errores y con los mismos totales. La migración corre
  una sola vez y es idempotente.
- Pagos: agregá `moneda`; si es USD pagado desde colones, también
  `crc_debitado` y `tc_usado`. Deshacer tiene que seguir funcionando.
- CSV: agregá columnas Moneda y, para dólares, Colones debitados y Tipo de
  cambio. Los encabezados nuevos van en I18N.

## Tipo de cambio
- `obtenerTipoCambio()` con un adaptador por fuente. Formato interno:
  `{ compra, venta, fecha_fuente, obtenido_en, fuente, desactualizado }`.
- Validación: rechazá si no es número (ojo: Hacienda manda texto), si
  `venta < compra`, o si sale del rango acordado. Si se rechaza, conservá el
  último bueno, marcalo `desactualizado` y registrá el error.
- Cliente: guardá el último válido con fecha y fuente. Sin red, usá el
  guardado y mostrá su fecha. Si nunca hubo uno, pedí el tipo manual. Al abrir,
  refrescá si tiene más de X horas.
- Conversión de deuda USD a colones: tipo de VENTA (pagar en dólares desde
  colones es comprar dólares).
- Ajuste manual: «Mi banco me cobra ₡___». Manda sobre la referencia hasta que
  el usuario lo quite. En pantalla siempre se ve el tipo usado y su origen:
  «₡470,00 · tu banco · 1 oct 2026» / «₡451,08 · referencia BCCR · 1 oct 2026».
- Prohibido: APIs comerciales o de terceros desconocidos. Scraping de bancos.

Sin servidor (caso A). Si Hacienda falla de forma persistente más adelante,
el plan B es una función de Netlify en el mismo origen; no la escribas ahora.
El token del BCCR nunca va en el cliente ni en el repo.

## Cálculos
- El motor simula cada saldo en su moneda: intereses y abonos en USD para
  saldos USD.
- Convertí a colones solo para totales, horas de vida, ordenar y comparar.
- Avalancha: compará tasas directamente entre monedas.
- No proyectes el tipo de cambio. Usá el actual para todo el plan y decilo en
  pantalla.
- Cuando cambia el tipo, las horas de una deuda en dólares cambian. Mostralo
  con una frase corta, sin culpa.
- `mathcheck.py`: extendé la reimplementación para saldos USD y corré
  también los 240 escenarios viejos. Tienen que dar idéntico.

## Pruebas de aceptación
Los números exactos del ejemplo (una tarjeta con un saldo en colones y otro en dólares, tasas mensuales, mínimos y un tipo manual) no se guardan en el repo: pueden ser datos reales. Wilmer los tiene en su prompt original. Claude los recalculó con aritmética decimal el 2026-10-02 y cuadran.

1. Total de la tarjeta en colones (saldo CRC + saldo USD × tipo manual).
2. Interés del primer mes en cada moneda.
3. Un pago en dólares desde colones debita pago × tipo.
4. Respaldo JSON viejo sin moneda: todo queda en CRC y los totales no cambian. El respaldo lo produce el código real de una versión vieja, no uno inventado.
5. Sin red y con tipo guardado: la app funciona y muestra la fecha del tipo.
6. La fuente devuelve error, timeout, JSON roto, `valor` no numérico, `venta < compra` o un valor fuera de rango: se conserva el último bueno, marcado desactualizado.
7. Ningún token ni llave en `app/` ni en el historial de git.
8. La suite completa pasa, sin errores de consola, a 390, 360 y 320 px, en claro y oscuro.

## Entrega
- Confirmación del Paso 0.2 (o qué cambió).
- Archivos cambiados y commits.
- Resultado de cada prueba de aceptación.
- Lo que quedó pendiente o no pudiste verificar.
- Al final, «Cómo llegué aquí».

---

## Análisis del Paso 0 (Claude, 2026-10-02, sobre v7.51). Insumo, no decisiones.

**Hacienda (0.2):** el 2026-10-01 a las 18:58 hora de Costa Rica respondió igual: HTTP/2 200, JSON, `access-control-allow-origin: *`, `valor` como número.

**El mapa del prompt se escribió sobre v7.16. Lo que cambió desde entonces y pesa:**
1. La app ya hace `fetch`: el respaldo cifrado (`syncReq`, v7.37). Hacienda sería la segunda llamada. Si se agrega la CSP (pendiente), tiene que permitir `api.hacienda.go.cr`.
2. Restaurar y lo que llega de otro teléfono pasan por `okFile` y `okShared` (v7.45). Todo campo nuevo tiene que entrar ahí.
3. **Riesgo mayor:** con dos teléfonos, la fusión es campo por campo (`merge3`). Un teléfono viejo que reciba una deuda en dólares la sumaría como colones, sin ningún error. Hace falta que un teléfono viejo rechace los datos nuevos.
4. `index.html` tiene 2.162 líneas, el arte está en la línea 377 y hay 24 pruebas.
5. El prototipo 6l cambia pantallas que esto toca (horas solo en Hoy y Progreso, «cuota/mínimo» dinámico). Conviene construirlo después del prototipo.

**Preguntas abiertas, con la idea de Claude (nada decidido):**
1. Formato de montos: no cambiar toda la app en la misma tarea; colones como hoy y dólares con céntimos. El formato de toda la app, aparte y probado con personas.
2. Tasa: seguir guardando `apr` anual y aceptar «% al mes» o «% al año» en el formulario (mensual × 12). Wilmer: la tasa no se toca por ahora.
3. Céntimos enteros: no en esta tarea; `cents()` ya redondea en cada paso.
4. `S.cur` pasa a ser «la moneda de tu casa» (salario, presupuesto, ahorro). Las deudas en dólares, solo si la casa es ₡. Quien usa `$`, `€` o `£` no cambia.
5. Bolsa en colones: interés en la moneda de cada saldo; mínimos en dólares a colones al tipo de venta; lo que sobra se convierte para la deuda en dólares sin pasarse del saldo. Con tipo fijo es equivalente a simular saldo × tipo en colones, salvo redondeo: lo delicado es dónde se redondea, y `mathcheck` tiene que hacer lo mismo.
6. Bola de nieve: convertir a colones solo para ordenar. Avalancha: tasas directas; no ve el riesgo cambiario.
7. 12 h y rango ₡300–₡900 tienen sentido. La regla del 5 % bloquea para siempre a quien vuelve después de meses sin red y con un cambio real grande: comparar solo contra un valor bueno de 7 días o menos.
8. Modelo: cada saldo como una deuda propia con `cur` y un `grupo` que las une en pantalla, en vez de `saldos: [...]` anidado. Historial, Deshacer, stickers, validación y fusión ya funcionan por deuda; un arreglo anidado se fusiona entero y pierde cambios hechos a la vez en dos teléfonos.
9. Etiqueta de la fuente: «referencia Hacienda» hasta confirmar que el valor es idéntico al de referencia del BCCR (eso pide token).
10. Respaldo viejo para la prueba 4: sacar el commit viejo, abrir esa app con Playwright y exportar.
