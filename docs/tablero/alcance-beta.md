# Qué entra en la beta y qué no (borrador para que Wilmer confirme)

12 oct 2026. Lo arma el chat «Homecoming · Tablero». Sale de las respuestas de Wilmer de hoy (`para-el-libro.md`) y de lo ya decidido. El detalle vive en el libro (`docs/DECISIONES.md` de Diseño), el spec de la app y el plan de Diseño (`docs/investigacion/2026-10-12/plan-maquetas-a-app.md`). **No está confirmado hasta que Wilmer diga que sí.**

**Destino** (Wilmer, 12 oct): «Rediseño y una vez listo, con todos los features que yo quiero, pasar al beta. Un beta tiene que estar debidamente pulido.» La beta abre con 5 a 8 personas.

**Fecha:** meta blanda el 31 oct («si hay que moverla, todo bien»). Hoy no hay una cuenta de cuánto tarda: el plan de Diseño dice «sin plan contra el código todavía». Y hoy el alcance creció con los dólares y la bienvenida viva.

**Fecha que no se mueve:** la tasa «No la sé» vence el 31 dic 2026 (`RATE_CAP_HASTA`). Desde el 1 ene 2027 una prueba falla sola. Si la beta sigue abierta en enero, hay que actualizar la tasa antes (T10).

## Entra

1. **Lo que ya está hecho** (v7.16 a v7.60): la deuda en horas; el plan (bola de nieve o avalancha); «Ya pagué» con el interés del mes; el ahorro de emergencia; Tu plata con «Tu mes»; Progreso con stickers; el recorrido; los montos con miles al escribir. Falta cerrar la v7.60 (chat App).
2. **Lo que la app ya tenía planeado:**
   - no perder datos: la tarjeta para ponerla en el inicio y la copia cada 30 días (U3); el respaldo escondido y apagado (U1);
   - Tu plan con dos frases (opción 1; PM14 «a» la pone en la v7.61);
   - la fecha de fin quieta y el empate solo con el ahorro (cierre de v7.60);
   - la barra del ahorro que se reinicia al tocar «Ya pagué» (W22) y la raya del recorrido (W23);
   - el ingreso sin día de pago fijo (U5; espera las respuestas del barbero, X3);
   - la pregunta de las horas de trabajo (U6);
   - «Contanos» por WhatsApp, la guía y la encuesta (U4, va de última).
3. **El rediseño** (PM1 «a», 12 oct): las maquetas N y O pasadas a la app, puntos P1 a P35 del plan de Diseño:
   - piel: cajitas, flechitas, «Ya pagué» en albaricoque, barras de 18 px, pantallas que se compactan;
   - pantallas: Hoy H2, Deudas con carrusel y dona, Progreso con la tira de stickers, Tu plata, las hojas con cajitas, «Pagos de este mes», Ajustes en una página;
   - textos: menos texto, los estados de «Tu mes», «Siguiente paso», lo que falta en Progreso, «Qué podés mover», «36%»;
   - el presupuesto gratis («Tu mes») con «Por día» en vez de «Por semana» (S1b);
   - la hoja «Lo que te llega al mes» (H1, espera que elijás A, B o C).
   - **Con decisión abierta:** el salario escolar (PM9: guardarlo, llevarlo al PRO o quitar la fila); el rediseño de «Ya pagué» (PM6); qué avisos vuelven a Hoy (W10); dónde va la frase del ahorro en ₡0 (W11); la dona (W41).
   - **Con arte tuyo:** la ventana con luna, la casa de noche y la balanza (P40).
4. **Lo que agregaste hoy (12 oct):**
   - **«¿Ya pagaste?» el día de pago** (la opción 1 del 6 oct). Abierto: ¿pregunta el día que te pagan o el día que vence cada deuda? Va al spec antes que al código.
   - **Deudas en dólares con el tipo de cambio del día.** Hay 10 decisiones abiertas antes de construir:
     - 7 de la idea de colones y dólares (`docs/propuestas/2026-10-02-colones-dolares.md` §0.3). Entre ellas, si toda la app pasa de «₡1,234,568» a «₡1.234.567,89», y si los montos pasan a céntimos, lo que toca el motor de la matemática, `mathcheck.py`, los pagos y el respaldo;
     - 3 del tipo de cambio (X1-a, X1-b y X1-c). Antes, leer los términos de uso del BCCR: si no dejan usarlo, se usa solo Hacienda, sin token.
     - Cambia la matemática (regla 10).
   - **La bienvenida viva:** la casa con vecinos, cables, el carrito y el zaguate (T1, T1b, W14 a W16). Espera tu arte.
   - **4 stickers nuevos de Astra:** 09 PRIMER AHORRO, 13 PLATA EXTRA, 15 8 HORAS y 16 1 SEMANA.
5. **Pulido** (12 oct):
   - cada pantalla vista por vos en tu iPhone, de día y de noche;
   - ningún texto en español sin tu visto bueno;
   - pruebas en verde y revisores sin nada que bloquee;
   - el ensayo completo como persona nueva, y un Android prestado;
   - el inglés revisado por una persona.

## Fuera (después de la primera tanda)

- **La letra del iPhone** (W12 «b»; 12 oct: después).
- **Conectar otro teléfono** y el respaldo encendido (6j, paquetes 3 y 4), con el abogado (W45: «no urge»).
- **La app nativa** y la captura automática de compras (Apple Pay, SINPE, el buzón sellado).
- **Los otros 14 stickers** (quedan de código), y **el set de stickers en inglés** (spec 6i: «primero los 26 en español»). En la app en inglés, los stickers se ven en español.
- **La prueba de seguridad a fondo** (pen test): está anotada para antes de abrir a más gente.
- **Lo que el spec ya deja para después:** la prueba con 5 parejas; la quincena y la semana con su propio día de pago; `payday:30` para todos; los 5 puntos de gusto del revisor de iPhone de v7.56 (V56-W11).
- **Cobrar:** nada antes del abogado.

## Por decidir hoy: el PRO
- **Qué es:** anotar lo que gastás y ver cuánto te queda por día o por semana con eso (LENGUAJE 32: 8c, 9b, 10b, 11b; S2a). La maqueta P está publicada; P1 sigue abierta (versión corta o como la elegiste).
- **Hoy:** el spec dice que la beta sale «sin el presupuesto PRO» («Lo que no se pregunta más», 6 oct). La v7.57 sacó `presupuesto.html` de `beta-prueba`.
- **Wilmer (12 oct):** «el pro y el presupuesto creo que es algo bueno de medir, quisiera aunque sea meter el presupuesto que quede listo para testers, ya el modo pro creo que puede pasar a flexibles, opiniones?».
- **Ojo:** el presupuesto gratis («Tu mes») ya entra con el rediseño (punto 3). «Flexibles» no está definido en ningún documento.

## Lo que esto necesita de Wilmer (no es construir)
- **Contestar las preguntas abiertas del libro.** Hoy son 25; 24 son de la beta (la otra son tus instrucciones personales, I1). Las que frenan el rediseño:
  - las decisiones del plan de Diseño PM2 a PM7, PM9 a PM13 y PM15 (textos, la fila de plata extra, el rótulo de la cajita, los avisos, «Ya pagué», los textos sin aprobar, los stickers que asoman);
  - la hoja del ingreso (H1);
  - las dudas del cierre de la maqueta O (O10): «por día», los «36 %» que quedan, el inglés;
  - la maqueta del PRO (P1).
- **El arte:**
  - los 4 stickers en Astra (T7; prompt en el chat);
  - la bienvenida viva: 6 preguntas de la casa (T1b) y los prompts;
  - la ventana con luna (T2), la balanza (T3) y la casa de noche (W20).
- **Tareas cortas:**
  - mandarte el enlace por WhatsApp y ver si abre Safari (X2);
  - las respuestas del barbero sobre el local y la Caja (X3);
  - los nombres de los botones de iOS al agregar a inicio, con captura (X4);
  - la foto del estado de cuenta, para las minicuotas (T4);
  - cómo se le explica a la gente la tasa «No la sé» (T10).
- **Para los dólares:** leer los términos del BCCR (X1). Si los aceptás, pedir el token.
- **Quién revisa el inglés.**

## Lo que hacen los otros chats (12 oct, 12:18 p. m.)
- **App:** cierra la v7.60 (espera su último revisor). Hoy Wilmer aprobó las reglas de los montos de v7.60 («A: Sí, todas»).
- **Diseño:** la maqueta P está publicada. Espera P1: A (versión corta) o B (rehacerla como la elegiste). Si el PRO queda fuera de la beta, P1 deja de frenar la beta.
- No encontré nada que choque con esta lista.

## No comprobado
- Que lo «hecho» de la v7.60 funcione así en el código. Lo tomé del spec y de la memoria de la app.
- Si otro chat ya está trabajando algo de esta lista.
