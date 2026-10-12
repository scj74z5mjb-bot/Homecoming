# Orden y numeración de versiones, de la v7.60 a la beta (propuesta del chat de la app, 12 oct)

Paso 01 del mapa del tablero (`.scratch/rediseno-a-beta/issues/01-orden-de-versiones.md` en `claude/tablero`). Sale del alcance confirmado por Wilmer el 12 oct (`docs/tablero/alcance-beta.md` en `claude/tablero`), del spec de la app («Orden de construcción», después de v7.57) y del plan de Diseño §2 (`docs/investigacion/2026-10-12/plan-maquetas-a-app.md` en `claude/investigacion-finerd`). **Espera el sí de Wilmer.** Con su sí, se pega en el spec (regla 1) y el chat de Diseño corrige su plan.

## El choque de la v7.61, resuelto por fecha
- El spec («Orden de construcción», escrito el 6 oct) y el plan de Diseño ponen en la v7.61 U3 y U1.
- Lo más nuevo es PM14 «a» (Wilmer, 12 oct: «Sí, «a»: ahora»): Tu plan opción 1 va en la v7.61, en la tarjeta de hoy, y después se mueve a la tarjeta nueva de LENGUAJE 25. Va con la fecha quieta y el empate (cierre de v7.60, puntos 6 a 9, 8 oct), porque sin la fecha quieta la fecha de Deudas cambiaría al pagar.
- Propuesta: la v7.61 es Tu plan; U3 y U1 pasan a la v7.62.

## La tabla

| Versión | Qué entra | Espera | Por qué ahí |
|---|---|---|---|
| **v7.60 · Montos** (cerrando) | Coma de miles al escribir y lo decidido el 8 oct. El cierre arregla lo que no pide decisión (3 decimales leídos ×1000, céntimos, dos frases falsas, 4 px) | Nada | Ya construida |
| **v7.61 · Tu plan** | Tu plan opción 1 (PM14 «a»), la fecha quieta (`mathcheck.py` baja el saldo de lo pagado, con modelo independiente), el empate solo con el ahorro. En commits propios: W23 (raya del recorrido), «36%» en el paso 4 (N58-5), W22 (barra del ahorro) y lo que conteste Wilmer en la tanda 2 de «Tu turno» (frases con solo cuotas, marco del recorrido, pegar sobre «0») | Spec de W22 y W23 (pegar antes) | Matemática antes que lo nuevo (regla 10); PM14 «a» |
| **v7.62 · No perder datos** | U3 (tarjeta de instalar, copia cada 30 días) y U1 (respaldo escondido y apagado) | Los nombres de los botones de iOS (X4) | Le toca a todos; antes del rediseño para que la tarjeta nazca con la piel vieja y se pase con todo lo demás |
| **v7.63 · Piel** | Fase 1 del plan de Diseño (P7 a P17) | P1 y P2 (spec 6m) | Sin matemática ni texto nuevo |
| **v7.64 · Pantallas** | Fase 1b (P18 a P24). Tu plan opción 1 se mueve a la tarjeta nueva (C25) | PM2 a PM5, PM7, PM11 | Usa la piel |
| **v7.65 · Textos** | Fase 2 (P25 a P33). Entran W34 (lo que se ve de v7.51) y W36 («septiembre»), si Wilmer confirma que van en la beta | PM6, PM10, PM12, PM13 | Textos sobre pantallas ya hechas |
| **v7.66 · Tu mes** | «Por día» en vez de «Por semana» (S1b, P34) y la hoja «Lo que te llega al mes» (H1) | Spec de S1b (5c), H1 | Cambia una cuenta: versión propia |
| **v7.67 · Ingreso sin día fijo** | U5 y el salario escolar (P35, PM9): `dataSig()` cambia una sola vez | Respuestas del barbero (X3), PM9 | Antes de «¿Ya pagaste?», que pregunta el día de pago |
| **v7.68 · ¿Ya pagaste?** | La pregunta el día de pago (opción 1 del 6 oct) | ¿El día que te pagan o el día que vence cada deuda? | Depende del día de pago, que U5 cambia |
| **v7.69 · Horas** | U6 (la pregunta de las horas de trabajo) | — | Después de U5: la nota del barbero usa los días |
| **v7.70 · PRO** | PF1 a PF6 y la matemática del presupuesto (spec 6k), con modelo independiente. Si es grande, se parte en v7.70 y v7.71 | PF1 a PF6, sobre todo PF2 (cómo se anotan los gastos) | Usa Tu plata rediseñada (PF4), las cajitas (PF6) y el ingreso (U5, PF5) |
| **v7.72 · Bienvenida viva** | La casa con vecinos, cables, carrito y zaguate | El arte de Wilmer (T1b, W14 a W16) | Aislada: puede adelantarse a cualquier versión cuando llegue el arte |
| — **Stickers 09, 13, 15 y 16** | `herramientas/integrar_stickers.py`, en la versión que esté abierta cuando lleguen | Que Wilmer los genere en Astra | Son chicos |
| **v7.73 · Dólares (flexible)** | X1 y deudas en dólares con el tipo de cambio del día | Las 10 decisiones (7 de la idea de colones y dólares, X1-a, X1-b, X1-c) y los términos del BCCR | Cambia la matemática de todo; de última para que, si no está lista, salga después sin atrasar nada |
| **v7.74 · Lista para la beta** | U4: «Contanos», `APP_V`, la guía y la encuesta | Todo lo de arriba | Describe la app terminada |
| **Ensayo** | Wilmer en su iPhone, de día y de noche, como persona nueva; un Android prestado; el inglés revisado por una persona | Su tiempo, un Android, quién revisa el inglés | Pulido (alcance, punto 5) |
| **Beta** | 5 a 8 personas | Su sí | — |

Si los dólares no están listos cuando lo demás sí, la v7.73 se salta y la v7.74 sale igual; la guía no los nombra.

## Lo que cambia en el spec cuando Wilmer diga que sí
- «Orden de construcción» (después de v7.57): esta tabla reemplaza las filas v7.61 a v7.64.
- «Lo que no se pregunta más» y «Queda para después de la primera tanda»: el presupuesto PRO entra (Wilmer, 12 oct: «Entra»); la idea de colones y dólares deja de ser «sin decidir» (flexible).
- La letra del iPhone (W12 «b») queda para después de la beta (Wilmer, 12 oct).

## Lo que no sé
- **Cuánto tarda.** No hay plan contra el código para el rediseño, el PRO ni los dólares. De v7.57 a v7.60 salió más o menos una versión por día de trabajo, sin contar las esperas, y estas versiones son más grandes. La meta blanda del 31 oct solo se alcanza si no hay que esperar decisiones ni arte. Esto no es una estimación: es lo que se ve en la historia.
- **Si W34 y W36 van en la beta.** El alcance del tablero no los nombra; Wilmer los decidió el 10 oct («hagámoslo», «septiembre está bien»).
- **El tamaño del PRO.** Depende de PF2.
