# g1-bienvenida · Adversario (intenté refutar A1–A3)

No toqué el repo. Scripts propios: `adv1.py` (recorrido completo de bienvenida → 4 pestañas → recargar, con `keyboard.type`, `fill` y pegar con Ctrl+V; 390 y 320 px) y `adv2.py` (estado armado a mano, es-CR). Resultados en `adv1.json`; capturas `adv_*`. Servidor http.server en puerto al azar, apagado al terminar. Cero errores de consola y cero `pageerror` en todos los casos.

## Veredictos

### A1 · EXAGERADO (se reproduce, pero no es lo que dice ni tan grave)
- Reproducido: `0,01` / pago `10000` → se guarda `balance:0.01, min:10000`; Deudas: «Todas mis deudas · mín. ₡10,000 · 20% · día 15 · ₡0» y «Pagás ₡10,000 al mes, ₡9,999 más que los mínimos». `1,5` → `balance:1.5`, revelación «₡2 · a ₡2,890 la hora».
- Por qué exagerado:
  1. **En el iPhone no se puede escribir.** `#onbIn` tiene `inputmode="numeric"`: en iOS sale el teclado de 0–9 sin coma ni punto. «1,5» o «0,01» solo entran pegando o con teclado externo. El caso «pensaba en 1,5 millones» no pasa con el teclado real.
  2. **El spec lo pide así:** línea 101, «Monto mayor que cero en las tres». Aceptar ₡2 es lo especificado.
  3. **La contradicción no viene de los decimales ni del onboarding.** Con números enteros que sí se escriben en el iPhone (deuda `5000`, pago `60000`), sale lo mismo: Deudas «mín. ₡60,000» al lado de «₡5,000» y «Pagás ₡60,000 al mes, ₡54,916 más que los mínimos» (`adv2.py`). La fila muestra `d.min` crudo y el plan usa `dueMin` (topado al saldo + intereses). Pasa también con cualquier deuda real cerca de quedar en cero. El arreglo que propone (aviso en el paso 3) no toca la causa. Lo reporto aparte como X1.
- Severidad justa: baja.

### A2 · DUPLICADO de R8-10
- Reproducido: 308 nueves con salario `1` → revelación «∞ h», `balance:1e+308`, Deudas mide 6028 px de ancho a 390 y a 320; los tres en 308 nueves → Hoy «Todas mis deudas · ₡∞» y «Este mes ya pagaste ₡0 de ₡∞», Tu plata 3086 px. 30 nueves → 560–662 px. Sigue igual al recargar.
- Misma causa (`num` sin tope), mismo arreglo (el tope que decida Wilmer) y ya dice «amplía R8-10». El «∞» es detalle nuevo para el texto de R8-10, no un hallazgo aparte. En iPhone se puede teclear, pero nadie escribe 30 cifras.

### A3 · SE SOSTIENE (baja)
- Reproducido con `keyboard.type` y con pegar: `name:"‮Ana"` guardado; Hoy «Hola, ‮Ana» se ve al revés; sigue al recargar; 390 y 320. `A\u0000B` también se guarda.
- Camino real en iPhone: solo pegando (el teclado no tiene U+202E). Solo lo ve quien lo pegó: `name` no está en `SH_KEYS` (index.html:1885), así que no viaja al otro teléfono. No hay HTML ejecutado ni pérdida de datos. Baja está bien. No es duplicado de R5 (R5 habla de nombres de deudas que llegan por archivo o de otro teléfono).

## Nuevo
### g1-bienvenida-X1 · baja · CONFIRMADO — Tres mínimos distintos para la misma deuda cuando el mínimo es mayor que el saldo
- Deuda `5000`, pago `60000` (se escribe con el teclado numérico del iPhone; o cualquier deuda que está por terminar).
- Deudas: «mín. ₡60,000 · 20% · día 15» y «₡5,000». Tu plan: «Pagás ₡60,000 al mes, ₡54,916 más que los mínimos» (o sea mínimo ₡5,084). Hoy: «Todas mis deudas · ₡5,083» y «Este mes ya pagaste ₡0 de ₡5,083».
- Causa: la fila usa `d.min`; `plan_budget` usa `dueMin` (index.html:1168, redondea hacia arriba: 5,083.33 → 5,084); Hoy usa el mes 1 del motor redondeado (5,083).
- Arreglo: la fila de Deudas muestra `dueMin(d)` cuando es menor que `d.min`, y el mismo redondeo en las dos (o `plan_budget` calcula el extra con los montos de la lista del mes). Cambia un número visible: va al spec.

## Cómo llegué aquí
- Leí el informe del atacante, R8 y R3 (y R5 por los caracteres de control), el spec (líneas 101 y 109) y `num`, `onbNext`, `onbFinish`, `dueMin`, `plan_budget`, `SH_KEYS`.
- Reproduje los tres con mi propio script, no con el suyo. Todo lo que dice se vio igual.
- Pesé más si el caso llega con el teclado real del iPhone: por eso A1 baja. Supuse que `inputmode=numeric` en iOS da el teclado de 0–9 sin separador decimal; es lo que conozco de iOS, no lo probé en un iPhone.
- Duda: si Wilmer quiere que la fila de Deudas muestre el mínimo del contrato a propósito (entonces X1 queda solo en el ₡1 de diferencia entre 5,084 y 5,083).
- Sesgo: como adversario busqué motivos para bajar; en A3 no los encontré.
