# Orden y numeración de versiones, de la v7.60 a la beta (propuesta del chat de la app, 12 oct)

**Aprobado por Wilmer el 12 oct («A»); pegado en el spec.**

Paso 01 del mapa del tablero (`.scratch/rediseno-a-beta/issues/01-orden-de-versiones.md` en `claude/tablero`). Sale del alcance confirmado por Wilmer el 12 oct (`docs/tablero/alcance-beta.md` en `claude/tablero`), del spec de la app («Orden de construcción», después de v7.57) y del plan de Diseño §2 y §4 (`docs/investigacion/2026-10-12/plan-maquetas-a-app.md` en `claude/investigacion-finerd`). **Espera el sí de Wilmer.** Con su sí, se pega en el spec (regla 1) y el chat de Diseño corrige su plan. Versión 3: corrige lo que encontró `revisor-entrega` en la versión 1 (2006fbb) y en la 2 (f1944c6).

## El choque de la v7.61, resuelto por fecha
- El spec («Orden de construcción», escrito el 6 oct) y el plan de Diseño ponen en la v7.61 U3 y U1.
- Lo más nuevo es PM14 «a» (Wilmer, 12 oct: «Sí, «a»: ahora»): Tu plan opción 1 va en la v7.61, en la tarjeta de hoy, y después se mueve a la tarjeta nueva de LENGUAJE 25. Va con la fecha quieta y el empate (cierre de v7.60, puntos 6 a 9, 8 oct), porque sin la fecha quieta la fecha de Deudas cambiaría al pagar.
- Propuesta: la v7.61 es Tu plan; U3 y U1 pasan a la v7.62.

## La tabla

«P» son los puntos del plan de Diseño (P1 a P43), no las filas «P» del libro.

| Versión | Qué entra | Espera | Por qué ahí |
|---|---|---|---|
| **v7.60 · Montos** (cerrando) | Coma de miles al escribir y lo decidido el 8 oct. El cierre arregla lo que no pide decisión (3 decimales leídos ×1000, céntimos, dos frases falsas) y devuelve a 20 px el espacio del paso 5 que D1 dejó en 4 (vuelve a como estaba; se le muestra a Wilmer con foto) | Nada para publicarla. Lo que espera a Wilmer (dos decisiones propias del constructor, pegar sobre «0» y las frases con solo cuotas fuera de las pantallas que nombró) va a la tanda 2 de «Tu turno» y entra en la v7.61 | Ya construida |
| **v7.61 · Tu plan** | Tu plan opción 1 (PM14 «a»), la fecha quieta (`mathcheck.py` baja el saldo de lo pagado, con modelo independiente), el empate solo con el ahorro. El consejo «el mes en que terminás» se le muestra una vez con foto (N60-9). En commits propios: W23 (raya del recorrido), «36%» en el paso 4 (N58-5: solo paso 4 y Tu plan; los otros textos esperan O10), W22 (barra del ahorro) y lo que conteste en la tanda 2 (entre eso, el marco del recorrido que corta un renglón, p9) | Spec de W22 y W23 (5f del plan de Diseño), N60-9, tanda 2 | Matemática antes que lo nuevo (regla 10); PM14 «a» |
| **v7.62 · No perder datos** | U3 (tarjeta de instalar, copia cada 30 días) y U1 (respaldo escondido y apagado) | Los nombres de los botones de iOS (X4) y la prueba de WhatsApp (X2) | Le toca a todos. El plan de Diseño ya lo prevé antes del rediseño: las maquetas H2 y aj-2 se rehacen antes de la versión de Pantallas (su v7.63, aquí v7.64) con las tarjetas de U3, el respaldo escondido, «Contanos» (U4) y el día de pago de U5 (choques C16 y C26). U4 y U5 llegan después: Ajustes nace con su lugar y se llena cuando lleguen |
| **v7.63 · Piel** | P7 a P17 (fase 1). El arte del rediseño (ventana con luna, casa de noche, balanza: P40) entra en la versión abierta cuando llegue; mientras, queda el sol | P1 y P2 del plan de Diseño (spec 6m); el arte de Wilmer (T2, T3, W20) | Sin matemática ni texto nuevo |
| **v7.64 · Pantallas** | P18 a P24 (fase 1b). Tu plan opción 1 se mueve a la tarjeta nueva (C25). La dona (P39, W41) se mide en el iPhone antes de tocarla | PM2 a PM5, PM7, PM11, PM15 (el cuarto sticker en Progreso), W41, W10 (qué avisos vuelven a Hoy, P36) y W11 (la frase del ahorro en ₡0, P37) | Usa la piel |
| **v7.65 · Textos** | P25 a P33 (fase 2), con la hoja «Ya pagué» (P33; PF6 contesta solo C18, las cajitas; C19, la frase F3 «por encima de los intereses», sigue abierta en Diseño: aviso T006) | PM6, PM10, PM12, PM13; O10 (los otros 14 «36 %»); T10 (cómo se le explica a la gente la tasa «No la sé») | Textos sobre pantallas ya hechas |
| **v7.66 · Tu mes** | «Por día» en vez de «Por semana» (S1b, P34) y la hoja «Lo que te llega al mes» (H1, con PF5) | Spec de S1b (5c), H1, O10 («por día» contra el recibo) | Cambia una cuenta: versión propia |
| **v7.67 · Ingreso sin día fijo** | U5 y el salario escolar (P35, PM9): `dataSig()` cambia una sola vez | Respuestas del barbero (X3), PM9 | Le cambia a «¿Ya pagaste?» el día de pago, si pregunta ese día |
| **v7.68 · ¿Ya pagaste?** | La pregunta el día de pago (opción 1 del 6 oct) | Issue 03 del tablero: ¿el día que te pagan o el día que vence cada deuda? Si es el día que vence cada deuda, no depende de U5 y puede adelantarse. Si es el día que te pagan, hay que ver `payday:30` (hoy queda para después de la beta, spec l. ~1634) | Va después de U5 solo si pregunta el día de pago |
| **v7.69 · Horas** | U6 (la pregunta de las horas de trabajo) | — | Después de U5: la nota del barbero usa los días (spec l. ~1912) |
| **v7.70 · PRO** | PF1 a PF4 y la matemática del presupuesto (spec 6k), con modelo independiente. Si es grande, se parte en v7.70 y v7.71. Hay que decidir si se parte de `app/presupuesto.html` (hoy fuera de `beta-prueba`, spec l. ~1271) o se escribe dentro de la app | PF1 a PF4, sobre todo PF2 (cómo se anotan los gastos); el spec del PRO rediseñado | Usa Tu plata rediseñada (PF4) y la hoja del ingreso (v7.66) |
| **v7.72 · Bienvenida viva** | La casa con vecinos, cables, carrito y zaguate | El arte de Wilmer (T1b, W14 a W16) | Toca la bienvenida, igual que U5 y U6: va después de ellas para no rehacerla |
| — **Stickers 09, 13, 15 y 16** | `herramientas/integrar_stickers.py`, en la versión abierta cuando lleguen | Que Wilmer los genere en Astra | Son chicos |
| **v7.73 · Dólares (flexible)** | X1 y deudas en dólares con el tipo de cambio del día | Las 10 decisiones (7 de la idea de colones y dólares, X1-a, X1-b, X1-c) y los términos del BCCR | Ver «El choque de los dólares» |
| **v7.74 · Lista para la beta** | U4: «Contanos», `APP_V`, la guía y la encuesta | Todo lo de arriba | Describe la app terminada |
| **Ensayo** | Wilmer en su iPhone, de día y de noche, como persona nueva; un Android prestado; el inglés revisado por una persona | Su tiempo, un Android, quién revisa el inglés | Pulido (alcance, punto 5) |
| **Beta** | 5 a 8 personas | Su sí | — |

**No necesitan versión, pero sí algo de Wilmer:** W34 (lo que se ve de la v7.51) ya está en el código de la v7.60 (el revisor lo encontró: R7-06, R2-08, R2-09 y la recarga sola), pero no está claro que lo haya aprobado: el 10 oct eligió «b» («mostrámela») y escribió «hagámoslo, a ver que tal», y el aguinaldo cada año dice «falta que Wilmer lo apruebe» (spec l. ~595). Se le muestra con fotos en una tanda de «Tu turno». W36 («septiembre»): la app ya dice «septiembre»; se corrige el spec (6l F4 dice «setiembre») y, cuando llegue el PRO, `app/presupuesto.html` (dice «setiembre»).

**Sin versión todavía:** T4 (la foto del estado de cuenta, para las minicuotas): cuando llegue se ve si cambia algo y en qué versión.

## El choque de los dólares
- El spec dice que la matemática va antes que lo nuevo (l. ~1918). Los dólares cambian la matemática y van casi de últimos.
- Van ahí porque son flexibles: si no están listos, la v7.73 se salta y la v7.74 sale igual, sin atrasar la beta.
- El costo: si entran, las pantallas y los textos del rediseño se revisan otra vez con montos en dólares.
- Una de sus 10 decisiones no puede esperar: si toda la app pasa de «₡1,234,568» a «₡1.234.567,89». Eso cambia cada pantalla y cada texto con montos, y la piel mide anchos de montos. Tiene que decidirse antes de la v7.63 (Piel), aunque los dólares se construyan al final. Ojo: la v7.60 ya fija la coma de miles al escribir (reglas de M, aprobadas el 12 oct).

## Lo que cambia en el spec cuando Wilmer diga que sí
- «Orden de construcción» (después de v7.57): esta tabla reemplaza las filas v7.61 a v7.64, y «Por qué este orden» (l. ~1918) suma la excepción de los dólares (flexibles, al final).
- Las otras líneas del spec que nombran versiones de 6l U se renumeran (el revisor encontró l. ~1253, 1285, 1289, 1292, 1325, 1658, 1714 y 1906; por ejemplo, l. ~1285 dice que el respaldo escondido llega en la v7.61 y ahora llega en la v7.62).
- U5 y U6 están escritos sobre las pantallas de antes del rediseño: se vuelven a leer contra la versión anterior a la suya antes de construir (regla que ya está en 6l U).
- CLAUDE.md («Pendientes», la idea de colones y dólares: «No se implementa todavía») se pone al día.
- «Lo que no se pregunta más» (6 oct): el presupuesto PRO entra (Wilmer, 12 oct: «Entra»).
- «Queda para después de la primera tanda» (l. ~1926): salen de esa lista el presupuesto PRO, los stickers 09, 13, 15 y 16 y «septiembre» (decidido); W11 pasa al rediseño (alcance 3, «con decisión abierta»). Se agregan la letra del iPhone (W12 «b»: después de la beta) y, si no llegan a tiempo, los dólares.
- La idea de colones y dólares deja de ser «sin decidir»: es flexible.

## Lo que no sé
- **Cuánto tarda.** No hay plan contra el código para el rediseño, el PRO ni los dólares. Lo que muestra git: v7.57 el 6 oct, v7.58 el 7, v7.59 el 8; la v7.60 se construyó el 8 y el 12 todavía se cierra (hubo 4 días parados por el límite de uso). Son 13 versiones más hasta la beta (14 si el PRO se parte), cada una con su revisión y su cierre, y varias esperan decisiones o arte. Con eso, la meta blanda del 31 oct es difícil. Esto no es una estimación.
- **Los créditos de Netlify.** Según la página de créditos de Netlify citada en `docs/investigacion/2026-10-06/beta5/p1-beta.md`, los deploys de rama (`beta-prueba`, `beta`) no cobran; cobra el tráfico, y 15 créditos cada deploy de producción (`main`, que no se toca). El 6 oct, después de subir `beta-prueba`, el saldo seguía en 107.5 de 300. Lo que puede gastar créditos es el tráfico de la beta con 5 a 8 personas y la app de ~5 MB. No comprobado en Netlify (el proxy da 403). Con menos de 40 no se sube nada (regla de ESTADO).
- **El tamaño del PRO.** Depende de PF2.
- **Si la bienvenida viva choca con U5 y U6.** Las tres tocan la bienvenida; no lo comprobé en el código.

No comprobado en: el código de las versiones futuras (este orden sale de los documentos), iPhone, Safari. Skills: ninguno aplicaba (documento de planificación en el repo).
