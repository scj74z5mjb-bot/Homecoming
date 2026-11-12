# Crítica de completitud: beta5 (`para-wilmer.md`, `spec-borrador.md`, `orden.md`)

6 oct 2026. Leí los tres archivos, `revisor.md`, los cinco escépticos (y partes de los informes), el spec de la rama de trabajo (6e5 D, 6e9 B, 6j, 6l R, 6l S, 6l T), `docs/ESTADO.md`, `docs/BITACORA.md`, `docs/investigacion/2026-10-05/v756/CIERRE.md`, `docs/investigacion/PLAN-PRUEBAS-BETA.md` y el código de v7.56 (`l-cambiar`, solo lectura, con grep). No toqué el repo.

De más a menos grave. Cada punto: el problema y el arreglo.

---

## A. Decisiones de Wilmer que se contradicen o se vuelven a preguntar

1. **La pregunta 2 cambia una decisión de Wilmer sin decirlo.** El spec 6j (l. 637) y la bitácora (l. 375) dicen: «Es PRO, pero en la beta no se cobra: queda abierto para todos» (Wilmer, 29 set). La opción A lo esconde. `para-wilmer.md` lo presenta como una decisión nueva.
   **Arreglo:** en la pregunta 2, una línea: «El 29 de setiembre dijiste que el respaldo iba abierto en la beta. Esto lo cambia, por la falla de los datos de ejemplo y porque faltan los paquetes 3 y 4 (CLAUDE.md, Pendientes).» En U1, nombrar 6j l. 637 como lo que se corrige.

2. **El barbero «gana diario» ya está decidido, y U5 está armado sobre la semana.** 6l T (6 oct): «el barbero gana diario y es su propio jefe». La puerta pide «En una semana, ¿cuánto te queda?», y la pregunta 1 al barbero vuelve a preguntar si sabe por día o por semana. Lo único que sabemos es «diario».
   **Arreglo:** escribir en U5 las dos variantes completas (semana; o «un día normal» × «días que trabajás a la semana» × 52 ÷ 12), con sus claves ES/EN y sus pruebas, y que la respuesta del barbero solo elija una. Hoy la variante «por día» está en una frase sin textos ni pruebas (U5, l. 328). En `para-wilmer.md`, decir «Me dijiste que gana diario» antes de la pregunta 10.

3. **Preguntas que no necesitan a Wilmer (él pidió menos palabras, 3 oct).**
   - **3 (presupuesto PRO):** 6l R y 6k dicen que no está aprobado. Lo no aprobado no se publica. No es pregunta.
   - **1 (qué código):** pidió los 5 puntos de T7 «antes de la beta» y aprobó todo 6l. La B (v7.51) no tiene lo que aprobó.
   - **9 (guía y encuesta solo en español):** ya son solo español (`guia.html` es `lang="es-CR"`). Es lo que hay.
   - **12 («Apartá por semana»):** la A es no hacer nada.
   **Arreglo:** pasar 1, 3, 9 y 12 a una lista «Lo que voy a hacer, salvo que digás que no», de una línea cada una. Quedan 8 preguntas.

4. **La pregunta 11 choca con la pregunta 3 al barbero.** Si la A es «173 como todos, sin preguntar», ¿para qué preguntarle cuántas horas trabaja?
   **Arreglo:** o se quita la pregunta 3 al barbero, o se dice qué respuesta cambia la 11 (por ejemplo: «si trabaja más de 50 horas a la semana, recomiendo B»).

5. **W1–W11 se piden en una sola línea («las "a" en las once»), sin decir qué son.** Wilmer pidió «una foto por cosa, en orden, con su pregunta» (ESTADO §7). Además, W10 no es «nada que construir»: el CIERRE pide «verlo en el enlace de prueba».
   **Arreglo:** un renglón por W con la «a» en palabras simples (están en `CIERRE.md`, l. 125–176), con la captura que ya existe (W8: `build756/V/capturas/hoy-pagado-320-dark.png`). En `orden.md`, W10 va al paso 1 («mirarlo en tu iPhone»), no a «nada que construir».

## B. Contradicciones con el spec actual

6. **U5 (`NEW_KEYS`) rompe una regla de 6j sin nombrarla.** 6j v7.43 (syn-09): «lo borrado gana». La excepción de U5 (que falte `payEvery` no cuenta como borrado) es lo contrario para una clave.
   **Arreglo:** en U5, «Excepción a "lo borrado gana" (6j, syn-09), solo para las claves de `NEW_KEYS`». Una prueba de `syncfix.py` que siga pasando: lo borrado gana para las demás.

7. **6e9 B (l. 513 y 529) dice tres cosas que U5 no corrige.**
   - «En la beta, en Tu plata: "Este número es para todo el mes; si te pagan por quincena…"». Esa frase ya no está en el código: la quitó `880eb10` («demasiado texto»).
   - «La encuesta pregunta cada cuánto le pagan» (hoy sí, la pregunta `pago` de `encuesta.html`, l. 44).
   - «Después de la beta… cambia `mathcheck.py`».
   U5 corrige solo lo último.
   **Arreglo:** en U5, «Corrige 6e9 B»: la frase de quincena salió en `880eb10` y no vuelve; la pregunta `pago` se queda en la encuesta recortada (U4, E-lista); `mathcheck.py` no cambia.

8. **`orden.md` manda v7.57 «tal cual» a la rama `beta`, pero v7.57 trae cosas que Wilmer todavía tiene que ver.** 6l S: v7.57 es «para probar en el iPhone: 6, 7, 10, 4 (la tira)». 6l T: T4c (el candado) «va primero a un enlace de prueba aparte» y T4d «confirmar al verla». El paso 1 no las nombra.
   **Arreglo:** en el paso 1, que las pruebas del iPhone incluyan 6, 7, 10, la tira de 4, T4c y T4d. La rama `beta` se abre a personas solo después de su sí a eso (regla 12).

9. **La pregunta 5 depende de la prueba 1, y la prueba 1 depende del paso 1.** `orden.md` pone «las preguntas 1–12» en el paso 0. La prueba 1 se hace en `beta--…`, que existe recién en el paso 1 (necesita Netlify y el permiso). Ahí se traba.
   **Arreglo:** las 3 pruebas se pueden hacer **hoy** en `deploy-preview-1--nacatamal.netlify.app`: es otro origen, no toca los datos de `nacatamal.netlify.app`, y las pruebas no usan el respaldo. Hacerlas antes de poner Deploy Previews en None. Si no, mover la pregunta 5 al paso 1.

10. **Nuestros propios documentos dan como hecho lo que ahora dice «no comprobado».** BITÁCORA l. 677 («las investigaciones del 28 y 29 **confirmaron**… Safari, que guarda los datos aparte») y PLAN-PRUEBAS-BETA l. 279 («la de Safari guarda los datos aparte»). `para-wilmer.md` dice «nadie lo ha comprobado». Wilmer va a ver las dos versiones.
    **Arreglo:** en `para-wilmer.md`, una línea: «Antes te lo di por seguro; era de fuentes de segunda mano. Lo decide tu prueba 1.» Agregar una nota a BITÁCORA (solo se agrega) y corregir la línea 279 del plan en U4.

## C. Cosas que le pedimos a Wilmer y que podemos hacer solos

11. **El paso 3 de Netlify (`HC_BOVEDA`) se puede evitar.** Una función de Netlify recibe un segundo argumento, `context`, con `context.deploy.context` (`string`) y `context.deploy.published` (`boolean`). Lo comprobé en los tipos que publica Netlify (`@netlify/types` 3.2.0, `dist/main.d.ts`, `interface Context`, l. 77–87). `sync.mjs` puede elegir `boveda` solo si el contexto es `production`, y `boveda-beta` en todo lo demás. Sin variable, sin menú, sin el «si no te deja, avisame».
    No comprobado: los valores exactos que llegan (`production`, `branch-deploy`, `deploy-preview`); los tipos solo dicen `string`.
    **Arreglo:** U1 con `context.deploy.context`, y lo que no sea `production` cae en una bóveda que no es la de producción. Se comprueba en `beta-prueba` con un GET antes de usarlo. Se quita el paso 3 de `para-wilmer.md`.

12. **El paso 6 de Netlify («¿algo en Publish directory?») ya está contestado.** `netlify.toml` dice `publish = "app"` y `command = ""`, y la vista previa del PR #1 publica bien con eso (escéptico p1, R3).
    **Arreglo:** quitarlo.

13. **La prueba 4 de U1 (archivo de v7.16 en la beta) no espera a nadie.** Se arma un respaldo con el código de `main` (`git show main:app/index.html`) y se restaura en v7.56 con Playwright.
    **Arreglo:** hacerla siempre, no «solo si alguien usa `main`». La pregunta 7 de Netlify queda solo para saber a quién avisarle.

14. **La tasa de «No la sé» ahora pesa en un número que ve la persona** (U2, regla 8), y la fuente es Delfino (secundaria). `para-wilmer.md` dice «mejor la del BCCR», pero nadie la buscó.
    **Arreglo:** buscar la publicación del BCCR antes de pegar U2. Si no abre, decir «no comprobado». Agregar a U2 una prueba que falle con el reloj en 2027-01-01 si `RATE_CAP` no se actualizó (la fecha que no se mueve de `orden.md`).

## D. Afirmaciones sin verificar o mal dichas

15. **«El banco todavía cobra al menos ₡96,000» (pregunta 4) confunde.** Rehíce la cuenta: ₡96,314 es lo que **todavía se debe** después de 12 mínimos de ₡55,500 al 3 % al mes, no lo que «cobra».
    **Arreglo:** «la app dice ₡0 y todavía le debés al banco al menos ₡96,000 (con el cargo del 1 % por pagar el mínimo, unos ₡125,000)».

16. **`pay_int_est` sigue diciendo «comprobante».** El escéptico p2 (R7) mostró que el comprobante de una tarjeta no desglosa intereses; lo hace el estado de cuenta. El resumen de `para-wilmer.md` dice «los textos dicen "estado de cuenta"».
    **Arreglo:** tarjeta: «Si tu estado de cuenta dice otro número, cambialo.» Préstamo: «Si tu comprobante dice otro número…». Dos claves (`pay_int_est_card`, `pay_int_est_loan`), ES y EN.

17. **`pay_int_est_guess` miente con la deuda de la bienvenida.** Dice «porque no sabés tu tasa», pero en la bienvenida nadie le preguntó la tasa: la app supuso 20 % (`aprAssumed`).
    **Arreglo:** una clave para `aprAssumed`: «Calculado con {apr} %, una tasa que supusimos. Buscá la tuya en tu estado de cuenta.» / «Worked out at {apr}%, a rate we assumed. Look for yours on your statement.» La prueba 4 de U2 pide la clave que corresponde a cada caso.

18. **Pago igual al interés.** U2 regla 4 cubre «el pago no cubre el interés». Si el pago es igual, el capital es 0 y no sale ninguna línea, o sale `pay_int_over` («no alcanza»), que es falso. Es el mismo hueco que ya está en 6e5 D («Pago exactamente igual a intereses»).
    **Arreglo:** escribir el caso igual: sale una frase propia («Este pago es igual a los intereses del mes: la deuda no baja.» / «This payment equals this month's interest: the debt doesn't go down.»), y una prueba con montos redondos.

19. **U2 y el resto de v7.59 no se cruzan en ningún lado.** `orden.md` junta U2 con «pago a medias», D1 y 8 (6l S). El pago a medias deja pendiente lo que falta del pago del mes, y U2 reparte el interés entre los pagos de la quincena. Nadie dice qué pasa con dos pagos a medias en el mismo mes, ni con un pago a la deuda de la bienvenida (D1) que ahora trae interés.
    **Arreglo:** en U2, un párrafo «Con 6l S (v7.59)»: dos pagos a medias el mismo mes (interés repartido, pendiente bien), y D1 con interés calculado. Una prueba por cada uno.

20. **La línea técnica de «Contanos» es una excepción a la regla 7 y no se le pregunta a Wilmer.** El escéptico p4 la dejó «como duda para Wilmer». El spec la resuelve solo («es una lista de datos»).
    **Arreglo:** decirlo en la pregunta 6, en una línea: «La línea técnica junta palabras con "·". Es una lista de datos, no una frase. ¿Te parece bien?»

21. **Cuentas de personas que no calzan.** Créditos: «8 personas». `para-wilmer.md`: «5 a 12». `orden.md`: «5 personas». Plan de pruebas: «5 a 8».
    **Arreglo:** usar «5 a 8» (el plan) en los tres, y rehacer los créditos con 8 como máximo.

## E. Modalidades que nadie investigó

22. **Android no tiene ninguna prueba en un teléfono de verdad.** El plan pide «por lo menos 1 con Android» (l. 100). Wilmer tiene iPhone. U3 deja Android con `beforeinstallprompt` y «no comprobado».
    **Arreglo:** en el ensayo de `orden.md`, un Android prestado: abrir el enlace desde WhatsApp, instalar, «Contanos» con `whatsapp://` y `wa.me`. Antes, una pasada en Chromium con agente de Android (eso sí lo podemos hacer solos).

23. **iPad y Chrome de iPhone, detección sin comprobar.** El iPad con Safari se presenta como Mac por defecto. Con eso, la regla «en iPhone o iPad» por agente no lo ve. En Chrome de iPhone, «Compartir» está en otro lugar que en Safari.
    **Arreglo:** en U3, decir «iPad: no detectado (se presenta como Mac); se acepta para la beta». Para Chrome de iPhone, que salga `ins_nosh` como texto principal, no la de Safari.

24. **Independientes y la CCSS.** `ob_h3whint` resta «el local y los materiales», no la cuota de la Caja. Para el barbero la cifra puede salir inflada. Nadie lo pesó (lo nombró el escéptico p5-ingreso, §6).
    **Arreglo:** agregar una cuarta pregunta al barbero: «¿Pagás la Caja por tu cuenta?». Si dice que sí, la pista dice «después del local, los materiales y la Caja». Si no, nada.

## F. Detalles

25. **El prefijo `ins_` ya significa «seguro» en el código** (`wz_ins_h`, `pIns`, `d.ins`). Las claves nuevas de instalar lo reusan.
    **Arreglo:** renombrarlas a `inst_*`.

26. **Al esconder el respaldo se esconde también el único aviso de instalar que hay hoy.** `sy_install` vive en `syncBlock()` (hoja «Tu respaldo»). Con `SW_RESPALDO=false` desaparece. U3 lo reemplaza, pero el spec no lo dice.
    **Arreglo:** en U1, «con `SW_RESPALDO=false`, `sy_install` no se ve; lo reemplaza U3». La prueba 3 de U1 lo verifica.

27. **«Semana floja» va contra las dos únicas fuentes que se leyeron.** YNAB y CFPB usan una base normal o apenas debajo del promedio (escéptico p5-ingreso, §5). U5 dice «prudente a propósito», pero `para-wilmer.md` no se lo dice a Wilmer.
    **Arreglo:** una línea en la pregunta 10: «Las fuentes usan una semana normal. Yo uso la floja, como el "mes flojo" que ya tiene la app. La hora vale menos y la deuda pesa más horas.»

28. **Faltan las URLs de `beta-prueba` y lo que pasa con `BETA` al llegar a `main`.**
    **Arreglo:** en U1, la URL `https://beta-prueba--nacatamal.netlify.app`. En U4, una línea: «Antes de pasar a `main`, `BETA=false`». La prueba 2 de U4 corre sobre lo que va a `main`.

---

## Fuentes que usé

- **`@netlify/types` 3.2.0** (`https://unpkg.com/@netlify/types/dist/main.d.ts`, y `@netlify/functions` 6.0.2, que lo importa). La publica Netlify, es primaria y es la versión de hoy. Solo trae tipos: confirma que `context.deploy.context` existe, pero no los valores que llegan. Esos no están comprobados.
- **Repo** (spec, ESTADO, BITÁCORA, CIERRE de v7.56, plan de pruebas, código de v7.56 en `l-cambiar`, `netlify.toml`, `sync.mjs`). Primarias, leídas hoy con grep y sed.
- **La cuenta de ₡96,314**, rehecha con Python (12 meses, interés redondeado al colón, mínimo de ₡55,500).
- No abrí docs.netlify.com, ni el BCCR, ni nada de Apple o WhatsApp.

## Cómo llegué aquí

- **Qué supuse:** que la sección T del spec de la rama de trabajo manda (el spec de `l-cambiar` no la tiene), y que la ESTADO del 5 oct está al día en lo que nombra.
- **Qué pesé más:** las decisiones de Wilmer que se pisan (1, 2 y 6) y lo que traba el orden (8 y 9). Después, lo que podemos hacer solos (11–14).
- **Dónde tengo dudas:** en el punto 11, que `context.deploy.context` llegue con esos valores en una función con `path`; solo lo vi en los tipos. En el punto 23, el agente del iPad lo sé por experiencia general, sin fuente abierta hoy. En el punto 9, que Deploy Previews siga vivo cuando Wilmer haga la prueba.
- **Qué sesgos pudieron influir:** como crítico busqué faltantes, y eso empuja a sumar casos y pantallas, que choca con la simpleza. Por eso varios arreglos quitan preguntas en vez de sumarlas (3, 4, 11, 12).
- **No comprobado en:** iPhone, Safari, Android, el visor de claude.ai ni una rama `beta` real en Netlify.
