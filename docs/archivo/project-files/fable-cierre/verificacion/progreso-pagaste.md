# Verificación · progreso-pagaste (P005, P006)

9 nov 2026. Solo lectura. Base: v7.112 (scratchpad/v7112) y las páginas de preguntas que Wil contestó.

## Veredicto
- **P005: en desacuerdo.** La pregunta 3 sí tiene la palabra de Wil. «No va» descartaría algo que él aprobó.
- **P006: en desacuerdo con la pregunta tal como está.** La recomendación (después de la beta, preguntándole a Wil) se sostiene. Pero la pregunta omite lo que Wil ya decidió el 21 oct y trae costos viejos.

## P005 · lo que el análisis no vio
1. La página «Progreso: 4 preguntas» sí existe: https://claude.ai/artifact/YUJpXNCg35MF1zFg36Yu6U. Su base de datos (`respuestas`) guarda:
   p1 A 01:08:11Z · p2 A 01:08:21Z · **p3 A 01:08:38Z** · p4 A 01:08:41Z (30 oct).
2. La pregunta 3 de esa página: «¿Ponemos «Este mes bajaste 21 h» debajo del tarrito?». La A dice: «Sí. Sale solo cuando ese mes bajó algo, así nunca dice «0 h».» La 4A: «Ahora, dentro del rediseño a pantallas completas. Va como v7.85, antes de la beta.»
3. El «solo ilustración, no entra» del spec (línea 3924) es una nota de App sobre una foto, no palabra de Wil. La página de Diseño lo explica: «"Este mes bajaste 22 h" en la foto es de ilustración: con los datos de ejemplo no hay pagos en octubre, y tu 3A no lo mostraría.» (https://claude.ai/artifact/5NHRMh9g6qfqKkiurt6MnR, sección 2). Se refiere al número de la foto, no a la frase.
4. «Todo antes de la beta» (C, 04:10:12Z) es la pregunta 4 de la página de Diseño, no la de la tanda. La de la tanda es 4A, 01:08:41Z. Las dos dicen antes de la beta.
5. 6w.12: el mes de «Tu lista» sale de la fecha quieta (`planEndQ`) cuando la hay; `debtEndDate` es el respaldo. Detalle, no cambia nada.

**Lo que queda de verdad:** la 3 está aprobada y no construida (0 resultados de «bajaste» en la v7.112). Con Y2 (6 nov) ya no hay tarrito fijo, y la cifra no tiene regla escrita. La 1, la 2 y la 4 sí se cierran.

**Decisión que tomaría:** se construye, porque Wil la aprobó. El lugar lo decide App (es diseño): debajo de «91 h», en `#jarHero`, la tarjeta que reemplazó al tarrito. Lo que necesita a Wil es la regla de cálculo (punto a) y el inglés.
**Pregunta para Wil:** «Aprobaste «Este mes bajaste {n} h» el 30 oct. Con Y2, va debajo de las horas. ¿{n} es la suma de las «Horas a casa» de los pagos anotados este mes?»
- A (recomendada): sí, esa suma. Es la misma cifra que da el historial (`dh_hours`), así que no hay cuenta nueva. EN: «This month you brought {n} h home» (por aprobar).
- B: horas de lo que bajó la deuda (sin intereses). Es cuenta nueva y necesita revisión de la matemática.
- C: quitarla. Cambia lo que aprobó (3A).
**Prueba que puede fallar:** con reloj fijo y pagos el 3 y el 20 del mes, {n} es igual a la suma de «Horas a casa» de esos pagos en el historial. Un pago del mes anterior no cuenta. Sin pagos este mes, la frase no sale. Tiene que fallar si se suma un pago de otro mes.

## P006 · lo que el análisis no vio
1. **Wil contestó la tanda «¿Ya pagaste?» el 21 oct 09:24:13Z: «1 B2 · 2 B·a · 3 D · 4 B · Choques A»** (avisos-tablero T084; página https://claude.ai/artifact/NGF4BTo5Szw9XnkGy8TXfN). La 2 B·a dice en su costo: «Cambia una regla que aprobaste el 14 oct («La base del mes»)». O sea, Wil ya aceptó ese cambio. El análisis lo presenta como un costo nuevo.
2. 4 B cambió «el mes que empieza» (20 oct) por «lo que vence hasta tu próximo día de pago». Así que la «versión chica» no solo cambia lo del 20 oct: deshace 2 B·a, 3 D y 4 B.
3. Textos: «Primero anotá {month}.» sobra (con 3 D no hay candado). «Todavía no» lo reemplazó «Recordame» (A102). El error del día de pago usa un texto que ya existe (Choques A). «Pagos de {month}» y «¿Te pagan el 30?» van con opciones que Wil eligió. Los textos nuevos de verdad son menos de 10: «Recordame», el aviso de los 3 días y el título de 4 B.
4. «¿Te pagan el 30?» (1 B2) pasó con Choques A a la v7.70, con el PRO, y tampoco está construido (0 resultados en la v7.112). El spec 70-Q23 lo deja «no arreglado, se avisa»: con el 30 equivocado, «Por semana» del PRO puede dar más del doble. Hay que verlo junto con P006.
5. P031: Wil dijo «si» (29 oct 20:50:36Z) a dejar para después de la beta una lista que la fila dice que incluye `payday:30`. Pero la pregunta de la directora (20:48:58Z) no nombraba `payday:30`. Es ambiguo: no sirve como palabra de Wil sobre el día de pago.
6. «App ya planteó a Wil el 8 nov»: no está comprobado. `preguntas-domingo/LEEME.md` es una lista preparada «para el domingo 8 nov 01:00Z». No hay prueba de que se haya enviado ni respuesta en PENDIENTES ni en DECISIONES.
7. «Sale de la beta si no da el tiempo» (A080) es la redacción de App sobre el toque «PRO primero». La directora no vio el toque. El análisis hizo bien en no usarlo.

**Lo que se sostiene:** no hay código («Recordame», `askPaid` y «bajaste» dan 0). La bienvenida guarda `payday:30` (línea 2171). El tamaño es L. Toca la base del mes, «Terminás», «Pagos de este mes», «Intereses incluidos» y «Por día». Wil lo quiso en la beta el 12, 14, 20, 21 y 27 oct. Posponerlo necesita su palabra.

**Pregunta corregida para Wil:** «¿Ya pagaste?» con «Recordame» a los 3 días: ya elegiste cómo funciona (21 y 27 oct), pero no hay nada construido. Es grande y cambia «La base del mes», como aceptaste en la 2 B·a. ¿Antes o después de la beta?»
- Después (recomendada): la beta sale esta semana sin la tarjeta. «¿Te pagan el 30?» se decide aparte.
- Antes, entera, como la elegiste: la beta se atrasa.
- Quitar la «versión chica»: va contra 2 B·a, 3 D y 4 B, y no viene de Wil.

## Falta
- Leer el borrador v6.4 contra la tanda del 21 oct: ¿su tanda de 6 preguntas es nueva o es la misma ya contestada?
- Comprobar que el toque de p3 en YUJpXNCg35MF1zFg36Yu6U es de Wil: la base no guarda autor. La página se hizo para él (P005, 22:52Z) y Diseño lo leyó como suyo.
- Las filas vecinas que se tocan: P031 (payday:30), 70-Q23, P117 (Progreso Y2).
- No comprobado en iPhone: nada de esto existe para verlo.
