# Revisión independiente: propuesta del recorrido (tour) de cada pestaña y del PRO (4 nov 2026)

**Veredicto: NO todavía. Se puede mostrar a Wil después de arreglar los puntos 1 a 6.** El diagnóstico de Progreso es correcto en lo grueso y lo de Hoy y Deudas cuadra con las fotos. Pero hay dos frases propuestas que no dicen la verdad, una afirmación falsa sobre «¿Cómo funciona esta pantalla?», textos en inglés que ya existen y se presentan como inexistentes, y tres decisiones que la propuesta no le muestra a Wil.

Revisé: `PROPUESTA.md`, las 15 fotos, `app/index.html` de `proto/v799` (`const TIPS=` en la 2788; textos `ct_*` en 1211 y 1631), el spec (6l, 6s, 6u, 6w, 6z, 6ad), `diseno/navegacion-29oct/PARA-APP.md`, las maquetas `3-recorrido-1..4-light.jpg` y la página de decisión del 29 oct (artefacto AZDMhUpT…), y el hilo de App (tarjeta P102 de las 15:48:22Z).

## Hallazgos, del más grave al menos grave

**1. Progreso, paso 2: «Tus deudas en el orden en que se terminan» es falso con avalancha.** El spec 6w.2.2 dice que las filas van «en el orden del plan (el mismo de "Orden de ataque")», y 6w.3 avisa: «Con avalancha, el orden del plan no siempre es el de las fechas: una fila de abajo puede terminar antes que la de arriba». En `tlCardHTML` (2675) las filas salen de `tlData()`, el orden del plan. Además, «con cuánto falta para cada una» revive la frase que Wil quitó el 30 oct 04:22:45Z («Quita ese texto de cuanto falta para que se tache, es innecesario», 6w.1). **Arreglo:** «Tus deudas, en el orden del plan. La primera es la que sigue.» o parecido, sin «orden en que se terminan»; y decirle a Wil que el consejo vuelve a mencionar «cuánto falta», para que decida.

**2. «Ya lo explica "¿Cómo funciona esta pantalla?"» es falso.** Esa fila es el recorrido mismo: `door('tour',t('ct_help'),'how',' data-tt="progress"')` (2699) llama a `startTour('progress')`. Si «Si te equivocaste» sale del recorrido, «Deshacer el último pago» no lo explica nada. **Arreglo:** quitar esa frase; decir que «Deshacer» queda sin consejo, o dejar el paso y arreglar la tarjeta flotante (la propuesta ya lo ofrece como alternativa).

**3. Los 4 textos del PRO en inglés sí existen y están aprobados.** La propuesta dice «En inglés, los 4 textos del PRO todavía no existen. Van [nuevo]». La página de decisión del 29 oct trae la tabla «Texto nuevo (español) / Propuesta en inglés» con los 4 pasos (Your groups… / Log a purchase… / Change the amounts… / Paste from your bank…), y Wil aprobó 3A («Sí, con esos textos»: «App los escribe primero en el spec, en español y en inglés»). `PARA-APP.md` punto 4 lo confirma: «textos ES/EN aprobados, 3A». **Arreglo:** copiar los 4 textos en inglés de la página, marcarlos «aprobados 3A», y no pedir otra aprobación.

**4. El PRO: la propuesta cambia cuándo sale el recorrido sin decirlo.** Lo aprobado (spec 6u.4.7 y la página 3A): «sale al guardar los montos la primera vez». La propuesta dice «con el PRO activo, el recorrido de Tu plata es el de P045», o sea el recorrido de la pestaña. Son dos disparadores distintos, y con el de la propuesta hay un hueco: quien ya vio el recorrido de Tu plata tiene `S.tips.money=true` (3002, 3027 y `tipKey`, 3015) y el del PRO nunca le sale solo; solo con «¿Cómo funciona esta pantalla?». Además 6u.4.7 dice 3 pasos y lo aprobado el 29 oct son 4: el spec tiene que ponerse al día. **Arreglo:** decir con claridad cuándo sale (al guardar los montos la primera vez, como se aprobó, o al abrir Tu plata con el PRO), qué pasa con quien ya vio el de Tu plata, y que 6u.4.7 cambia de 3 a 4 pasos.

**5. «Pegar lo del banco» es gratis desde la v7.87 (6ad.1) y solo aparece en el recorrido del PRO.** Sin el PRO, el botón está en Tu plata (foto `pagina-savings.png`) y los 2 pasos propuestos no lo nombran. Si merece un paso, lo merece para todos; si se esconde en la beta (tarjeta P102, pendiente), sale de los dos. La propuesta menciona P102 pero no este desbalance. **Arreglo:** presentarle a Wil las dos opciones: con P102 «dejarlo», un paso de «Pegá lo del banco» también sin el PRO (3 pasos); con «esconderlo», ningún recorrido lo nombra.

**6. Progreso, paso 3: la frase de las marcas es falsa sin lo básico anotado.** `fundProgHTML` (2680): con `essentials` en 0 no hay barra ni marcas; sale «Anotá lo básico…» y un botón. El consejo «Las marcas son 1, 2 y 3 meses de lo básico» quedaría apuntando a algo que no está. Lo mismo pasa hoy con Hoy (`ct_today3n_b`) y Tu plata (`ct_mn1n_b`): tienen variante. **Arreglo:** una variante sin lo básico («Anotá lo básico y te decimos cuántos meses te cubre tu ahorro»), ES y EN.

**7. La «siguiente meta» del tarrito: el diagnóstico exagera y el texto nuevo pierde precisión.** En el código la meta es la siguiente de 7 marcas de horas fijas, `MS=[8,40,173,346,519,1038,2076]` (2068), y cada marca es un logro con sticker (`ACH`, 3659: `id:'h'+m`, grupo `hours`). O sea, el texto viejo «hacia tu siguiente logro. Cada logro trae un sticker» sigue siendo cierto en la cuenta; lo que cambió es que los stickers ya no se ven en esa tarjeta y que el tarrito ahora dice «Faltan 117 h para un mes de trabajo». El texto nuevo «hacia tu siguiente meta» no usa ninguna palabra de la pantalla («logro» sí está, en «Tus logros»). Detalle: pasada la última marca (2076 h) no hay «siguiente» (`next` indefinido, `fill:1`) y la frase sería falsa; caso raro. **Arreglo:** «Cada pago de saldo te devuelve horas. El tarrito se llena hasta tu siguiente logro.» (y decir en la propuesta qué son las marcas). «Cada pago te devuelve horas» tampoco es exacto: un pago solo de intereses devuelve 0 h (`hoursFloor` cuenta saldo; `prog_sub`).

**8. Lo que ilumina el paso 3 de Progreso no está definido.** «`#fundProg` y `#fundBtns`» no es una forma del motor: cada paso lleva un `sel` y un `alt` de respaldo (2788). Si es la tarjeta entera (`#fundProg`, unos 450 px a 440 con las cajitas), el motor la corta entre filas (6l G) en pantallas bajas; si son solo los botones, el texto de las marcas apunta fuera del marco. **Arreglo:** decidir uno y decirlo.

**9. El paso 2 del PRO («puntito que late») necesita cambio de motor y la propuesta no lo cuenta.** El latido existe solo para «Ya pagué» (`tap:SW_PUNTITO`, 2789). La página del 29 oct y `PARA-APP.md` punto 4 lo dicen: «hay que generalizarlo». **Arreglo:** nombrarlo como trabajo del paso, con su prueba.

**10. Nadie que ya vio el recorrido de Progreso vería el nuevo.** `S.tips.progress=true` queda guardado (3002) y `tipsMaybe` no lo vuelve a abrir (3027). Wil y los de la beta lo verían solo con «¿Cómo funciona esta pantalla?» o «Ver el recorrido otra vez». **Para decidir (Wil):** borrar la marca de Progreso una vez al actualizar, o no.

**11. Fotos de la v7.98, código de la v7.99.** `sw.js` dice `homecoming-v7.99`; la propuesta dice que las fotos son de la v7.98. Las 6aw y 6ax no tocan las 4 pestañas, así que las fotos valen, pero hay que decirlo. También: el spec va antes que el código (regla 1). La propuesta no dice en qué sección entra ni que 6z.1 («el recorrido: ningún paso apunta a la tarjeta del ahorro») y 6u.4.7 cambian. «La prueba la escribe otro agente desde el spec» no se puede cumplir hasta que el spec exista.

**12. Menores, sin bloquear.**
- Tu plata, paso 1 con tarjeta (`pp_ct_mn1_b`): el marco incluye «Por día» y «Hasta tu día de pago» (foto `savings-1.png`) y el texto no las nombra (la variante sin tarjeta sí dice «por día»). Se queda, pero decirlo.
- Hoy, paso 2 «La app no ve tu banco» sigue siendo cierto, pero ahora convive con «Pegar lo del banco» en Tu plata. Vale la pena una línea para Wil.
- El paso «Tu álbum» (`ct_prog2b`) apunta a `#stkCard`, que ahora es la fila «Tus logros 8 de 26» (2697): sí existe, no está roto; sacarlo es decisión de forma, no arreglo.
- «Historial de pagos» tampoco entra en el recorrido nuevo; la propuesta no lo nombra.

## Lo que sí cuadra (comprobado)
- Hoy, 4 pasos: cada foto ilumina lo que el texto dice (`today-1..4.png`); «Abajo están las 4 pantallas» sigue siendo cierto; Deudas muestra «Lo de más va a Tarjeta» y «Terminás todo en unos 41 meses».
- Deudas, 3 pasos: `debts-1..3.png` cuadran con `ct_debts1_b`, `ct_debts2_b` y la demostración 6s.
- Tu plata sin el PRO: `savings-1/2.png` cuadran con `pp_ct_mn1_b` y `ct_mn2p_b` (código 2791: dependen de `bgState().card`, no del PRO; 6ad.3).
- Progreso: el paso 1 viejo ilumina solo el dibujo (`#jarHero .jar-r`) y el 2 deja la tarjeta sobre gris vacío (`progress-2.png`). «Tu lista» y el ahorro no tienen paso: cierto (2792).
- Los 4 textos ES del PRO son idénticos a las maquetas 3A.

## Lo que no pude revisar
- Nada en iPhone ni en Safari; las fotos son de Chromium a 440.
- No medí si el marco de `#jarHero` o `#fundProg` cabe con la tarjeta a 320/390: no hay código todavía.
- La tarjeta P102 sigue sin respuesta a la hora de esta revisión.

## Segunda ronda (4 nov)

**Veredicto: OK con cambios.** Los 6 que bloqueaban están arreglados. Quedan una contradicción de texto (A), dos líneas que faltan (B, C) y dos menores del 12 sin tocar. Ninguno cambia la propuesta de fondo.

Estado de los 12 hallazgos:
1. **Arreglado.** El paso 2 dice «Tus deudas en el orden de tu plan, y cuándo terminás cada una.» (línea 57): ya no dice «orden en que se terminan» ni «cuánto falta». La fecha por fila sí está en pantalla (6w.2.2; `tlCardHTML`, 2671). Detalle raro: una deuda cuyo plan no termina no lleva mes (6w.3), y ahí «cuándo terminás» no aplica.
2. **Arreglado.** Línea 61: «¿Cómo funciona esta pantalla?» abre este mismo recorrido; coincide con `door('tour'…startTour('progress'))` (2699). El paso 4 se queda.
3. **Arreglado.** Los 4 textos EN son letra por letra los de la tabla «Tour 1–4» de la página del 29 oct (AZDMhUpT), marcados «aprobado 3A», sin pedir otra aprobación.
4. **Arreglado.** Línea 33: sale «cuando se guardan los montos de los grupos por primera vez (spec 6u.4.7). No reemplaza al recorrido de la pestaña»; y dice que 6u.4.7 pasa de 3 a 4 pasos (42).
5. **Arreglado.** Las dos opciones (esconder → 3 pasos y nadie lo nombra; dejar → paso 3 en Tu plata sin el PRO) en 43–45 y en «Para decidir» 3.
6. **Arreglado a medias.** La variante sin lo básico existe en español (58). El inglés no está: «va con ellos cuando los apruebes» (64). Ver A.
7. **Arreglado.** Se queda el texto del tarrito; el diagnóstico nombra las 7 marcas (8…2076 h = `MS`, 2068) y que cada una trae sticker (`ACH`, 3659).
8. **Arreglado.** El paso 3 ilumina «la tarjeta entera, con «Agregué» y «Usé»» (`#fundProg`) y se prueba a 320, 390 y 440 (67). No dice qué se ve si a 320 el motor la corta entre filas (6l G); lo dirá la prueba.
9. **Arreglado.** Línea 41: el motor tiene que aprender a hacer latir otra cosa; sin texto nuevo.
10. **Arreglado.** «Para decidir» 2.
11. **Arreglado.** Notas: fotos v7.98; v7.99 no toca las pestañas (6aw y 6ax lo confirman); sección nueva del spec antes del código; cambian 6u.4.7 y 6z.1.
12. **Arreglado a medias.** Sí: Tu plata paso 1 nombra «Por día» y «Hasta tu día de pago» (29); «Tu álbum» sin pagos se queda (62). No: la línea para Wil sobre «La app no ve tu banco» (Hoy 2) junto a «Pegar lo del banco», y que «Historial de pagos» queda sin paso. Menores.

Nuevo en el texto (comprobado contra el código y la página del 29 oct):
- **A. Contradicción.** La línea 7 dice que los textos nuevos «esperan tu visto bueno, en español y en inglés»; la 64 dice que el inglés va después. Y «Para decidir» 1 dice «2 textos nuevos» cuando son 3 frases (paso 2; paso 3 con lo básico y sin lo básico). Arreglo: poner el inglés propuesto en la tabla, como hizo la página 3A, y decir «3 frases».
- **B.** El paso 3 de Tu plata sin el PRO (opción «dejarlo») solo existe con salario y lo básico anotados: «Pegar lo del banco» va dentro de `bgCard` (2482) y la tarjeta pide `inc>0&&ess>0` (2461); sin tarjeta el motor salta el paso (2831). Una línea.
- **C.** Quien ya guardó los montos de los grupos antes de que exista el recorrido del PRO (Wil, la beta) nunca lo vería solo; es el mismo caso del 10, pero para el PRO. Falta en «Para decidir».
- **D.** Deudas con ₡0 de más tiene 2 pasos, sin «A cuál le toca primero» (2791; spec 8e 14 A). La propuesta dice «3 pasos» y solo nombra el caso de una deuda. Menor.
- **Lo demás cuadra:** los textos de Hoy (`ct_today1–4`), Deudas (`ct_debts1–3`, `ct_debts2one`), Tu plata (`pp_ct_mn1_b` depende de `bgState().card`, no del PRO: 6ad.3) y Progreso (`ct_prog1_b`, `ct_prog2_b`, `ct_prog2b_b`) son los del código; los 4 ES del PRO son los de la página; «Sin deudas: el paso 2 no sale» (`tlData` da null, 2664; el motor filtra lo que no existe, 2831); «Sin pagos: Tu álbum» (`undo-pay` solo con pagos, 2708).
- **No revisado:** nada en iPhone; las fotos no cambiaron.
