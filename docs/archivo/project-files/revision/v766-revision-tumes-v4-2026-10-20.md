# v7.66 «Tu mes»: punto propio sobre el borrador versión 4

**Hora:** 20 oct 2026, 00:20 UTC (19 oct, 6:20 p. m. en Costa Rica). Esfuerzo xhigh (el de esta sesión). Solo lectura, sin subagentes.
**Base:** borrador `5966ad9` (versión 4) de `claude/dreamy-faraday-wt46rh`, comparado con `7798d4a`. Código `proto/v764` @ `f4a47a6`. Informe anterior: `v766-revision-tumes-2026-10-20.md`.

## Lo que calza

- **C15 nueva** es lo que propuse (el orden «primero»). Con mi modelo, 300,000 casos (montos de ₡0,01 a ₡3,000,000, céntimos en todas las filas): **0 filas negativas y 0 que no suman**. «₡-0» no puede salir: las filas son enteros ≥ 0 y `money()` tiene `||0`. El caso de K2 (₡1,22, ₡0,50 al ahorro, meta ₡0,50) da 1 + 0 + 0; con la C15 de la versión 3 daba «Para vos» −1.
- **K1, los dos casos nuevos** atrapan M5 con los números que dice el borrador: ₡302,999.50 con lo básico ₡300,000 en 30 días da ₡100 (con M5, sin cajita); ₡344,999.50 da ₡1,500 (con M5, ₡1,400). En mis corridas fueron los únicos fijos que la atrapan.
- **C33** coincide con «Me cayó plata extra» en el estado de Visa y Banco (nombra Banco) y en los 61 estados de la revisión.
- N6b («0,4» no guarda; vacío, «0» y «abc» dan 173), la cota de K1, el ₡694 de N6d y la nota de la prueba 1 están como los dije.

## Tres detalles del texto (conviene arreglar; ninguno bloquea)

1. **C15: falta decir de qué aguinaldo es la mitad.** El texto dice «se redondean el aguinaldo y lo que va al ahorro», pero no dice si el tope del ahorro es `round(aguinaldo redondeado × 0,5)` (mi propuesta) o `round(aguinaldo × 0,5)` como hoy. Las dos lecturas nunca dan negativo y siempre suman, pero **dan filas distintas por ₡1** en 30,871 de 300,000 de mis casos (casos a propósito con céntimos y el ahorro lejos de la meta, así que la proporción está inflada). Ejemplo: aguinaldo ₡2,270,446.61, sin ahorro, meta con saldo ₡2,805,031.50: «A tu ahorro» ₡1,135,224 y «A {name}» ₡794,656 con el redondeado; ₡1,135,223 y ₡794,657 con el de hoy. Una prueba escrita con la otra lectura fallaría contra la app. Propongo escribir la fórmula entera: `ahorro = round(min(max(0, 3 × lo básico − ahorro de hoy), round(aguinaldo redondeado × 0,5)))`.
2. **C33: «= la deuda de «Me cayó plata extra»» no vale cuando la única deuda que queda tiene céntimos** (8e.7). Corrido en la v7.64: una deuda con ₡0,40 y su pago del mes. `extraTarget()||targetDebt()` (la fórmula de C33) da ninguna, y la sugerencia de hoy dice «₡0 a —». «Me cayó plata extra» sigue de largo hasta `live[0]` (`:2487`) y sugiere esa deuda de ₡0,40. Lo de C33 es lo mejor para el aguinaldo (no nombra una deuda pagada con céntimos). Propongo dejar la fórmula y decir la excepción, y que K2 no compare en ese caso. Con solo una compra a cuotas, las dos nombran la misma.
3. **C31: «nunca «0»» no se cumple con horas chicas.** La fila de Ajustes con `S.hours` entre 0 y 2,16 da `round(S.hours × 12 ÷ 52) = 0` (por ejemplo 2 al mes, que hoy Ajustes acepta). La regla del «—» solo cubre lo que no es mayor que 0. O se quita «0» de esa frase, o se dice qué muestra la fila con esos valores.

## Cómo llegué aquí

- Leí el diff `7798d4a..5966ad9` entero. Corrí la C15 nueva con `modelo766.py` y una segunda lectura escrita aparte. C33 lo corrí en la v7.64 con cuatro estados (`sonda_c33.py`). M5 y C31 salen de las corridas del informe anterior y de `horas_semana()`.
- **Duda:** en el detalle 1, cuál de las dos lecturas quiso App. Elegí la del redondeado porque así la escribí en el informe; la otra también cumple las dos garantías.
- Fuentes: solo el repositorio y corridas propias.
