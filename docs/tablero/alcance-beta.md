# Qué entra en la beta y qué no

12 oct 2026. Lo arma el chat «Homecoming · Tablero». Sale de las respuestas de Wilmer de hoy (`para-el-libro.md`) y de lo ya decidido. El detalle vive en el libro (`docs/DECISIONES.md` de Diseño), el spec de la app y el plan de Diseño (`docs/investigacion/2026-10-12/plan-maquetas-a-app.md`). **Confirmado por Wilmer el 12 oct** («confirmo»).

**Destino** (Wilmer, 12 oct): «Rediseño y una vez listo, con todos los features que yo quiero, pasar al beta. Un beta tiene que estar debidamente pulido.» La beta abre con 5 a 8 personas.

**Fecha:** el 30 oct o antes (Wilmer, 14 oct, 5:44 p. m.: «ok por costos, si quiero y vamos a promptear bien fuerte para terminar antes o el 30»; antes era meta blanda el 31 oct). Hoy no hay una cuenta de cuánto tarda: App lo dice en su orden de versiones, ya aprobado («Esto no es una estimación»; 13 versiones hasta la beta, 14 si el PRO se parte). La cuenta la hace App contra el código (mapa: «La fecha», paso 02).

**Flexible** (12 oct): entra si está listo cuando lo obligatorio esté listo; si no, sale después, sin atrasar la beta. Confirmado aquí: los dólares. Dicho en el chat de Diseño (libro PF2): la captura total de Apple Pay y Google Pay pasa a meta flexible si el research confirma que hoy no se puede. *Al día (12 oct, tarde; lectura de Tablero, no decisión tuya):* el research está verificado y dice que sin servidor ni app nativa no se puede; pegar el aviso del banco sí se puede. Con servidor se tendría Apple Pay en iPhone (no Google Pay ni SINPE Móvil), pero cambia la promesa del respaldo (6j): eso lo decidís vos en la página de opciones del PRO (pregunta 2c).

**Fecha que no se mueve:** la tasa «No la sé» vence el 31 dic 2026 (`RATE_CAP_HASTA`). Desde el 1 ene 2027 una prueba falla sola. Si la beta sigue abierta en enero, hay que actualizar la tasa antes (T10).

## Entra

1. **Lo que ya está hecho** (v7.16 a v7.60): la deuda en horas; el plan (bola de nieve o avalancha); «Ya pagué» con el interés del mes; el ahorro de emergencia; Tu plata con «Tu mes»; Progreso con stickers; el recorrido; los montos con miles al escribir. Falta cerrar la v7.60 (chat App).
2. **Lo que la app ya tenía planeado:**
   - no perder datos: la tarjeta para ponerla en el inicio y la copia cada 30 días (U3); el respaldo escondido y apagado (U1);
   - Tu plan con dos frases (opción 1; PM14 «a» la pone en la v7.61);
   - la fecha de fin quieta y el empate solo con el ahorro (cierre de v7.60);
   - la barra del ahorro que se reinicia al tocar «Ya pagué» (W22) y la raya del recorrido (W23);
   - ~~el ingreso sin día de pago fijo (U5; espera las respuestas del barbero, X3)~~ **sale de la beta** (T059, 14 oct, 6:21 p. m.: «todo lo recomendado»), salvo que alguna de las 5 a 8 personas gane así;
   - la pregunta de las horas de trabajo (U6), junto con la v7.66 (T059);
   - «Contanos» por WhatsApp, la guía y la encuesta (U4, va de última).
3. **El rediseño** (PM1 «a», 12 oct): las maquetas N y O pasadas a la app, puntos P1 a P35 del plan de Diseño:
   - piel: cajitas, flechitas, «Ya pagué» en albaricoque, barras de 18 px, pantallas que se compactan;
   - pantallas: Hoy H2, Deudas con carrusel y dona, Progreso con la tira de stickers, Tu plata, las hojas con cajitas, «Pagos de este mes», Ajustes en una página;
   - textos: menos texto, los estados de «Tu mes», «Siguiente paso», lo que falta en Progreso, «Qué podés mover», «36%»;
   - el presupuesto gratis («Tu mes») con «Por día» en vez de «Por semana» (S1b);
   - la hoja «Lo que te llega al mes» (H1: elegiste la A el 12 oct).
   - **Con decisión abierta:** el salario escolar (PM9: guardarlo, llevarlo al PRO o quitar la fila); el rediseño de «Ya pagué» (PM6); qué avisos vuelven a Hoy (W10); dónde va la frase del ahorro en ₡0 (W11); la dona (W41).
   - **Con arte tuyo:** la ventana con luna, la casa de noche y la balanza (P40).
4. **Lo que agregaste hoy (12 oct):**
   - **«¿Ya pagaste?» el día de pago** (la opción 1 del 6 oct), junto con la v7.66 (T059). Abierto: ¿pregunta el día que te pagan o el día que vence cada deuda? Va al spec antes que al código.
   - **Deudas en dólares: salen de la beta** (T059, 14 oct, 6:21 p. m.). Lo de abajo queda para después. *Antes:* **Deudas en dólares con el tipo de cambio del día. Flexible** (Wilmer: «Solo los dólares»). Hay 10 decisiones abiertas antes de construir:
     - 7 de la idea de colones y dólares (`docs/propuestas/2026-10-02-colones-dolares.md` §0.3). Entre ellas, si toda la app pasa de «₡1,234,568» a «₡1.234.567,89», y si los montos pasan a céntimos, lo que toca el motor de la matemática, `mathcheck.py`, los pagos y el respaldo;
     - 3 del tipo de cambio (X1-a, X1-b y X1-c). Antes, leer los términos de uso del BCCR: si no dejan usarlo, se usa solo Hacienda, sin token. *(12 oct, tarde: se había cambiado «Antes» por «Después» y se volvió a «Antes»: la propuesta X1 dice «Los términos, antes que nada» en §2 y los pone como tarea con X1-a en §6; el orden lo decide Diseño, mapa, paso 23.)*
     - Cambia la matemática (regla 10).
   - **La bienvenida viva:** la casa con vecinos, cables, el carrito y el zaguate (T1, T1b, W14 a W16). ~~Obligatoria.~~ Entra solo si el arte está aprobado antes del 23 oct; si no, sale (T059). Espera tu arte.
   - **El PRO** (Wilmer: «Entra»; libro BETA-PRO): anotar lo que gastás y ver cuánto te queda con eso. Se rediseña: libro P1 y PF1 a PF6 (PF5 y PF6 ya contestadas). La pregunta más grande es cómo se anotan los gastos (PF2). Cambia la matemática del PRO (spec 6k) y lo decidido el 6 oct («sin el presupuesto PRO»).
   - **4 stickers nuevos de Astra:** 09 PRIMER AHORRO, 13 PLATA EXTRA, 15 8 HORAS y 16 1 SEMANA.
   - **El sello «PRO» dorado** (libro PF1, pf1b **A**, 13 oct): arte de ChatGPT o Astra, solo en la fila de Tu plata y arriba de la hoja del PRO (mapa, paso 29). Hasta que llegue, la maqueta Q lleva una caja punteada.
5. **Pulido** (12 oct):
   - cada pantalla vista por vos en tu iPhone, de día y de noche;
   - ningún texto en español sin tu visto bueno;
   - pruebas en verde y revisores sin nada que bloquee;
   - el ensayo completo como persona nueva, y un Android prestado;
   - el inglés revisado por una persona.

## Fuera (después de la primera tanda)

- **La letra del iPhone** (W12 «b»; 12 oct: después).
- **Conectar otro teléfono** y el respaldo encendido (6j, paquetes 3 y 4), con el abogado (W45: «no urge»).
- **La app nativa.**
  - *Corrección (12 oct, tarde):* aquí decía también «la captura automática de compras (Apple Pay, SINPE, el buzón sellado)». Eso lo agregó Tablero y no estaba en la lista que confirmaste. La captura se decide en PF2 (ver «Flexible», arriba).
- **Los otros 14 stickers** (quedan de código), y **el set de stickers en inglés** (spec 6i: «primero los 26 en español»). En la app en inglés, los stickers se ven en español.
- **La prueba de seguridad a fondo** (pen test): está anotada para antes de abrir a más gente.
- **Lo que el spec ya deja para después:** la prueba con 5 parejas; la quincena y la semana con su propio día de pago; `payday:30` para todos; los 5 puntos de gusto del revisor de iPhone de v7.56 (V56-W11).
- **Cobrar:** nada antes del abogado.

## Lo que esto necesita de Wilmer (no es construir)
Lo lleva el mapa: `.scratch/rediseno-a-beta/map.md` y sus 29 pasos en `issues/`. Cada paso dice qué chat te lo pregunta y qué versión frena. Ahí está cada fila abierta del libro, lo contestado que todavía te pide algo (según la lectura de Tablero de la columna «Qué sigue»), el arte y las tareas cortas. La prueba `cobertura.py` comprueba que cada código aparezca en algún paso; no comprueba que esté en el paso correcto. Aquí no se repite.

## Lo que hacen los otros chats (12 oct, 3 p. m.)
- **App:** cierra la v7.60. Tu orden de versiones está aprobado («A») y pegado en el spec. App se pasó a un chat nuevo a las 2:50 p. m.
- **Diseño:** H1 cerrada (A, las 10 frases y «twice a month»). Subió la hoja A sobre la O (sin revisión independiente todavía) y arma la página de opciones del PRO. El research de la captura está verificado.
- No encontré nada que choque con esta lista.

## No comprobado
- Que lo «hecho» de la v7.60 funcione así en el código. Lo tomé del spec y de la memoria de la app.
