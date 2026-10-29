# Progreso: borrador de posibilidades (29 oct 2026)

Lo escribe App. Pedido de Wil del 29 oct a las 01:07:00Z: primero el borrador, después la crítica de Fable sin contexto y al final una tanda de decisiones para Wil. **Nada de esto se construye sin su sí.**

Base: [progreso-lo-conversado.md](../consulta-29oct/progreso-lo-conversado.md). La idea base es «En qué orden se van». Wil pidió buscar todas las posibilidades, no solo las de esa tabla.

## 1. Qué hay hoy en Progreso (v7.80.1, datos de ejemplo)
Foto: `fotos/hoy-progreso-440-dia.png`. De arriba a abajo:
1. **Tarrito** con «56 h · horas a casa», «Faltan 117 h para Un mes de trabajo.» y la fila «Cuánto del camino llevás › 3 %» con su barra.
2. **Logros:** una tira de 26 stickers que se desliza de lado. Se ven tres y asoma el cuarto.
3. **Historial de pagos:** los 3 últimos, «Ver los 5 pagos ›» y «Deshacer el último pago».
4. «¿Cómo funciona esta pantalla?».

Lo que Progreso **no** contesta hoy:
- Cuál deuda se va primero.
- Cuándo se va cada una.
- Cuándo terminás todo. Eso vive en Deudas («Terminás todo en unos 41 meses»).

## 2. Las tres preguntas (Wil, 00:59:48Z)
- **P1.** ¿Cuál deuda se va primero?
- **P2.** ¿Cuándo desaparece cada cosa?
- **P3.** ¿Cómo aumenta mi progreso?

Una pieza entra en Progreso solo si contesta una de estas tres. La simpleza es el secreto del producto: cada pieza nueva le quita espacio a otra.

## 3. Las piezas posibles
Datos de ejemplo: Tarjeta BAC ₡620,000; Préstamo Popular ₡6,400,000; Carro ₡9,200,000. Bola de nieve. Hoy es 29 oct 2026.

En la columna «Cuesta», los niveles son:
- **código:** solo código y textos nuevos.
- **cuenta:** un número nuevo. Lleva spec, una prueba contra un modelo independiente y Revisión en xhigh.
- **arte:** dibujo nuevo con Weave.

| # | Pieza | Qué diría (ejemplo) | Contesta | De dónde sale | Cuesta |
|---|---|---|---|---|---|
| 1 | **En qué orden se van** | Una fila por deuda en el orden del plan. Cada fila lleva su color, una barra de lo pagado y la fecha: «Tarjeta BAC · se va en febrero 2027». La primera dice «la próxima». Al final, «Todas pagadas: febrero 2030». | P1, P2, P3 | `simulate` ya guarda el mes de cada deuda (`payoff`), y `debtEndDate` lo pasa a fecha. | código. Las fechas ya existen, pero hay que probar que cuadran con «Terminás» de Deudas. |
| 2 | **La próxima en irse** (una sola tarjeta) | «La próxima: Tarjeta BAC. Faltan 5 pagos, se va en febrero de 2027.» | P1, P2 | Igual que la 1, más contar los pagos que faltan. | código. Contar pagos es casi una cuenta nueva. |
| 3 | **Tu fecha de libertad** | Grande: «Sin deudas en febrero 2030». | P2 | `planEnd` (la misma de Deudas). | código |
| 4 | **Cuánto se movió tu fecha** | «Con tus pagos extra, se adelantó 2 meses.» | P3 | Hay que guardar la fecha del plan cuando se arma y compararla con la de hoy. | cuenta + un dato nuevo guardado |
| 5 | **Compararte con vos** | «Cuando empezaste debías 1,991 h. Hoy debés 1,935 h.» | P3 | `startingDebt()` y la deuda de hoy, con el salario de hoy. Ya estaba en el spec 6e9 B como «entra», y quedó para después. | código. La regla de las horas ya existe. |
| 6 | **Este mes bajaste** | «Este mes bajaste 21 h.» | P3 | Suma del capital de los pagos del mes, entre la hora de trabajo. | cuenta pequeña |
| 7 | **Meta cercana más grande que el %** | «Faltan 117 h para un mes de trabajo» en grande, y el 3 % en chico. | P3 | `jarState()`, ya existe | código (cambia el orden de lo que ya está) |
| 8 | **Stickers en una fila** | «Tu último logro» con su sticker y «Ver el álbum ›». | P3 | Lo de hoy | código |
| 9 | **Deudas que ya se fueron** | «Ya se fueron: Tarjeta BAC, pagada el 5 feb 2027.» Sale solo cuando hay al menos una. | P3 | Los pagos guardados | código. Sin arte. |
| 10 | **Cuadro de deudas con sello «Pagada»** | Una cajita por deuda que recibe un sello al pagarse. | P3 | Igual que la 9 | arte |
| 11 | **Meses al día** | Una cuadrícula con ✓ en cada mes que pagaste todo. Los meses sin ✓ quedan vacíos, sin rojo ni X. | P3 | Los pagos guardados (`onTimeStreak`) | código. Ojo con §9: nada de rachas que se rompen. |
| 12 | **Intereses que te ahorraste** | «Por pagar más que los mínimos te ahorrás ₡1,2 millones en intereses.» | P3 | Comparar dos planes en el motor: el tuyo contra pagar solo los mínimos. | cuenta grande |
| 13 | **Línea de la deuda bajando** (gráfico con ejes) | Una curva de ₡16 millones a ₡0. | P2, P3 | Por mes, de `simulate`. | código + revisar la cuenta |
| 14 | **La dona de fondo** (idea de Wil) | — | Ninguna de las tres (dice cuánto pesa cada deuda) | — | — |
| 15 | **Iconitos de cada deuda** (idea de Wil) | — | Ninguna de las tres sola (decora la 1, la 9 o la 10) | — | arte |

### Lo que pienso de cada una
- **1 es la mejor.** Contesta las tres preguntas en un solo lugar. Usa el color de cada deuda, que Wil ya pidió para las barritas.
  - Riesgo 1: con 6 o más deudas la lista se hace larga. Se pueden mostrar 3 y poner «Ver las {n} ›».
  - Riesgo 2: la fecha de una deuda se corre cuando la persona paga de menos o de más. Ya pasa con «Terminás» (6t); tiene que correrse igual en los dos lugares.
- **2** es la 1 recortada. Sirve si la 1 resulta muy larga. «Faltan 4 pagos» es más concreto que una fecha, pero contar pagos con pagos a medias se complica. **La dejo como plan B de la 1.**
- **3 va dentro de la 1** como la última fila. Sola repite «Terminás» de Deudas.
- **4 es fuerte para P3**, porque premia el pago extra con algo que se siente: «se adelantó». Hay que guardar la fecha original. Si la persona cambia el plan, ¿contra qué se compara? Eso necesita una regla. **Después de la beta.**
- **5 ya estaba aprobada como idea** (6e9 B) y es solo código. Es honesta: se compara con vos, no con otros. Riesgo: con el sueldo nuevo cambian las horas de antes. Por eso las dos cifras se miden con el sueldo de hoy, como dice el spec.
- **6** es lo dinámico que pidió Wil, con un dato nuevo. Un mes sin pagos dice «0 h», y eso desanima. Solo se muestra si bajó algo.
- **7 es un arreglo chico** y ya lo propuso Fable. Junto con los dos errores de texto ya vistos («56 h / horas a casa» y «Un mes» con mayúscula).
- **8 libera espacio** sin quitar los 26 stickers aprobados. Con la 1 arriba, Progreso queda largo si los stickers siguen como tira.
- **9** es la 10 sin arte y sale gratis con la 1: una fila pagada queda con ✓ y su fecha. **Va dentro de la 1, no aparte.**
- **10** necesita Weave y queda vacía meses. **Después de la beta.**
- **11** le da forma a «al día», pero los stickers de «al día» ya lo dicen. **No.**
- **12** es la que más motiva en papel. Pero es una cifra contrafactual («lo que habrías pagado») y una persona sin educación financiera puede leerla como plata que tiene. La cuenta es grande. **Después de la beta, y solo con Revisión.**
- **13, 14 y 15: no** (las razones están en lo conversado del 29 oct).

## 4. Tres formas de armar la pantalla
**A · «Tarrito y orden» (recomendada).** De arriba a abajo:
1. El tarrito, con la meta cercana más grande (7).
2. «En qué orden se van» (1), con ✓ y su fecha en las pagadas (9) y «Todas pagadas: {mes}» al final (3).
3. «Tu último logro» y «Ver el álbum ›» (8).
4. Historial de pagos, como hoy.

Cambia lo mínimo y contesta las tres preguntas.

**B · «Lo que hiciste y lo que viene».** Dos bloques con su título:
- «Lo que ya hiciste»: el tarrito, la 5 y el último logro.
- «Lo que viene»: la 1 y la 3.

Se lee más claro, pero son más títulos y más texto nuevo.

**C · «La fecha primero».** Arriba en grande, «Sin deudas en febrero 2030» (3). Después la 1, el tarrito chico y el historial. Pone la meta lejana en primer lugar. Con un plan de 41 meses, eso puede desanimar. Es lo mismo que pasa con el 3 % (Fable).

## 5. Las preguntas candidatas para Wil (máx. 4, después de Fable)
1. ¿Entra «En qué orden se van» en Progreso? Opciones: A, lista completa (recomendada); B, solo «la próxima» (2); C, no.
2. ¿Cómo se arma la pantalla? Opciones: A (recomendada), B o C de la sección 4.
3. Los stickers: A, una fila «Tu último logro» con el álbum (recomendada); B, la tira como hoy.
4. ¿Antes o después de la beta? A, después (recomendada; la beta ya esperó al PRO); B, antes.

La 4 no la decido yo, porque cambia la fecha de la beta.

## 6. Lo que no sé
- No sé qué viene a ver la gente cuando abre Progreso. Lo dice la prueba con 5 personas. Pregunta: «Cuando abrís Progreso, ¿qué venís a ver?».
- No medí la 1 con 6 o más deudas ni a 320 px.
- No comprobé si la hoja de cada deuda ya dice su fecha de fin. Si la dice, la 1 la repite. Eso no es malo, pero hay que saberlo.
- Lo que sé de motivación con metas y deudas viene de estudios de Estados Unidos y Europa (Kivetz y otros 2006; Gal y McShane 2012). Nadie los verificó en este proyecto y no son de Costa Rica.

## 7. Después de la crítica de Fable (15:30Z)
Ver [critica-fable.md](critica-fable.md). Cambios:
- La 1 se arma con «la próxima» grande y las otras deudas en filas chicas, sin barra (fotos `fotos/q1-A-*.png`).
- Las fechas llevan «si seguís así».
- La 5 sale: repite «56 h a casa» con otra cara.
- Los stickers quedan como están: la tira ya abre con el último logro y los dos que siguen.
- Las preguntas para Wil bajan a 3: cómo entra, fecha o pagos, y cuándo.
- Wil pidió un rediseño grande hacia pantallas completas (15:27Z y 15:30Z). Progreso ya es una pestaña completa. Lo que cambia es dónde queda «En qué orden se van» respecto al tarrito, y eso lo acomoda la auditoría de Diseño.
