# Cómo llegar a la beta el 30 de octubre

Wilmer, 14 oct 2026, 5:44 p. m. CR (23:44Z), en el chat del project: «ok por costos, si quiero y vamos a promptear bien fuerte para terminar antes o el 30».

Lo arma Tablero, dueño del mapa (`.scratch/rediseno-a-beta/map.md`) y del alcance (`docs/tablero/alcance-beta.md`). Sale de la cuenta de App (`/mnt/project-files/app-la-fecha/cuenta-de-la-fecha.md`), de la tabla «Orden de construcción (después de v7.57)» del spec y del libro de Diseño (`docs/DECISIONES.md`), leídos el 14 oct a las 5:45 p. m. CR. **Es una propuesta: nada se recorta sin tu sí.**

## El problema en números

- Hoy faltan **12 versiones**: v7.61 (en construcción), 62, 63, 64, 65, 66, 67, 68, 69, 70, 72 y 74. Más 3 días de ensayo.
- El mejor ritmo medido es **1,16 días por versión** (App, sin contar la parada por el límite de uso). Con eso, 12 versiones y el ensayo terminan el **1 de noviembre**. Con una parada como la del 8 oct, el **9 de noviembre**.
- Para llegar al 30 con 12 versiones haría falta **1,08 días por versión, sin ninguna versión de arreglo ni parada**. En las últimas cuatro versiones hubo dos de arreglo (v7.59.1 y v7.60.1).
- **«Promptear fuerte» no alcanza solo.** Cada versión ya corre con agentes; lo que la alarga es el cierre: pruebas, revisores, subir a `beta-prueba` y tu mirada en el iPhone. Y trabajar más rápido gasta el uso semanal más rápido: la parada del 8 al 12 oct costó casi 4 días.

Conclusión: **hay que sacar versiones, no solo apurarlas.**

## Mi recomendación (A)

Sacar 4 versiones de la cuenta:

| Qué | Versión | Qué pasa |
|---|---|---|
| **El PRO construido** | v7.70 (y v7.71 si se parte) | Pasa a después de la beta. A las personas de la beta se les muestra la maqueta del PRO de Diseño (la Q, que ya existe) antes de las preguntas de pago. Así las preguntas siguen teniendo algo que mirar. |
| **Ingreso sin día fijo y salario escolar** | v7.67 | Pasa a después de la beta. Espera las respuestas del barbero (X3) y la decisión PM9, que no han llegado. |
| **Dólares** | v7.73 | Ya era flexible: queda fuera. Con eso, el formato de montos no cambia y deja de frenar la v7.63. |
| **¿Ya pagaste? y Horas** | v7.68 y v7.69 | No salen: entran juntas en la v7.66 (Tu mes), porque son chicas. |

Quedan **8 versiones**: 61, 62, 63, 64, 65, 66 (con 68 y 69), 72 y 74.
- 8 × 1,16 = 9,3 días: la última versión cierra alrededor del **24 de octubre**, y con el ensayo, el **27**.
- Quedan **unos 3 días de margen** para versiones de arreglo o un atraso.

Por qué el PRO: es la versión más grande que falta (puede ser dos), lleva matemática nueva con revisión aparte en xhigh, y la beta no cobra. Su único papel en la beta es que la gente opine sobre pagar, y eso se logra con la maqueta.

**Lo que se pierde:** las personas de la beta no usan el PRO de verdad; ven una maqueta. Y quien cobre por día (como el barbero) va a ver la app pensada para un pago fijo.

## Las otras opciones

- **B. Solo sacar dólares e ingreso sin día fijo, y juntar ¿Ya pagaste? y Horas; el PRO entra.** Quedan las 8 versiones de la A más el PRO (1 o 2): 9 o 10 versiones, que terminan entre el **28 y el 30 de octubre**, sin margen. Una sola versión de arreglo o una parada lo pasa a noviembre.
- **C. No sacar nada.** Termina el **1 de noviembre** en el mejor caso. El 30 no se alcanza.

## Lo que va en paralelo (no es código)

Esto puede avanzar mientras App construye, y si no avanza, frena:

1. **Tus respuestas, en tandas grandes.** Lo que más frena no es el código: son decisiones abiertas. Propongo que App y Diseño junten **todas** las preguntas de cada versión en una sola tanda de tarjetas, y una regla: **si una tarjeta pasa 24 horas sin respuesta, va la recomendada** (y se te avisa). Sin esa regla, cada día de espera es un día menos.
2. **El arte de la bienvenida viva** (v7.72): Diseño sigue con Weave y vos aprobás cada corrida. Tiene que estar listo antes del 23 oct.
3. **Los 4 stickers** (09, 13, 15 y 16): entran en cualquier versión. Si no llegan, quedan los de código.
4. **El inglés:** Marco lo revisa una vez, al final. Hay que avisarle ya para alrededor del 25 oct.
5. **Un Android prestado** para el ensayo, alrededor del 27 oct.
6. **Las 5 a 8 personas:** ir eligiéndolas e invitándolas desde ya.

## Decisiones tuyas que frenan el camino

Según la tabla del spec y el libro de Diseño (abiertas al 14 oct):

| Versión | Lo que espera |
|---|---|
| v7.62 · No perder datos | X2 (mandarte el enlace por WhatsApp y ver si abre Safari) y X4 (los nombres de los botones de iOS, con captura). Son 2 minutos tuyos. |
| v7.63 · Piel | El formato de montos: con la opción A queda como está. |
| v7.64 · Pantallas | La fila PM del plan de Diseño (PM2 a PM5, PM7, PM11, PM15) y W10. |
| v7.65 · Textos | PM6 (la frase F3, C19), PM10, PM12, PM13 y T10. |
| v7.72 · Bienvenida viva | El arte. |

Con la opción A, X3 (el barbero) y PM9 dejan de frenar.

## Riesgos que la fecha no controla

- **El uso semanal:** una parada de 4 días se come todo el margen. Ayuda que lo mecánico lo construya el modelo rápido (regla de Wilmer, 14 oct).
- **Los créditos de Netlify:** no se sabe si alcanzan. Lo resuelve una captura de «Usage» de `nacatamal`.
- **Las versiones de arreglo:** salieron dos de cada cuatro. El margen de la A cubre unas dos.

## Cómo llegué aquí

- Usé el ritmo de App (1,16 días por versión) para versiones de cualquier tamaño, y no es cierto: la Piel y las Pantallas tocan muchas pantallas, y el PRO es grande. Juntar versiones chicas ahorra el cierre de cada una (revisores, subida, tu mirada); cuánto ahorra no está medido.
- Supuse que los 3 días de ensayo de App alcanzan; también son un supuesto suyo.
- Sesgo: me inclino a recortar antes que a apurar, porque las dos veces que se apuró hubo versiones de arreglo. Puede que con tandas grandes de respuestas el ritmo baje de 1,16, y la B alcance.
