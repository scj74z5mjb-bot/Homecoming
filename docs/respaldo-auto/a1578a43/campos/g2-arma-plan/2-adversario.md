# g2-arma-plan · Adversario

v7.49, commit 3e01769, sin tocar el repo. Chromium 1194, http local con el service worker bloqueado, reloj fijo 2026-09-28, 390 y 320 px.
Scripts propios en `adv/r1.py` y `adv/r2.py`. Resultados en `adv/r1.json`. Capturas en `adv/*.png`.
Esta vez el pegado es un pegado real: `navigator.clipboard.writeText` y después Ctrl+V. También usé `keyboard.type` y `fill`.
No hubo errores de consola ni `pageerror` en ningún caso. Guardé `localStorage[homecoming.v7.proto]` antes y después de recargar.

## Veredictos

| id | veredicto | resumen |
|---|---|---|
| A1 | **se sostiene** (alta) | Lo reproduje con teclado, con pegado real y editando. Encontré además un camino con el teclado decimal del iPhone: «,» o «.» solos también dan 0 %. |
| A2 | **se sostiene** (alta) | Reproducido. Pasa también si la deuda se crea desde Deudas → Nueva deuda. |
| A3 | **se sostiene** (media), con una corrección al arreglo | Lo reproduje con un caso real y pequeño. El spec (línea 463) dice que el aviso «¿Escribiste el total?» **no bloquea**, así que «no avanzar» va contra el spec. Lo que sí está mal es la frase falsa y los dos totales distintos. |
| A4 | **duplicado** de R8-10 / R8-06 | Es la misma causa (`num` sin tope) y el mismo arreglo que R8-10 deja a Wilmer. Solo suma campos a la lista. Con el teclado decimal no se puede escribir «-», y hay que escribir 30 nueves o más. |
| A5 | **exagerado** | El recorte existe, pero la evidencia comparativa es falsa: «Nueva deuda» en Deudas **también** recorta en silencio (`debtSave`: `ins=Math.min(min,num('dIns'))`). Guardé `ins:85000`, la hoja se cerró y no hubo ningún alert. El texto «Los intereses y las pólizas no pueden ser más que el pago» es `pay_bad`, de «Ya pagué» (index:1539), no de Nueva deuda. |
| A6 | **se sostiene** (baja) | `wBal`='1e+25' → balance 125, min 122. Solo pasa con 22 cifras o más; con el tope de R8-10 desaparece. |
| A7 | **se sostiene** (baja) | Pasa a 390 y a 320: el saldo sale vacío y aparece «Falta cuánto debés.». |
| A8 | **se sostiene** (baja), y es peor de lo que dice | El RLO no se queda en el nombre: da vuelta la frase entera que lo contiene y los montos que tiene al lado (ver X1). |

### A1, detalle
- Tasa «abc» escrita con teclado o pegada, y «diecinueve» pegada: se guarda `apr:0` sin error. El paso 5 dice «Tarjeta cara queda en cero en 20 meses (abril de 2028).» Deudas muestra «mín. ₡31,000 · 0% · día 10». Pasa igual a 390 y 320, y sigue igual después de recargar.
- **Camino real en iPhone** (nuevo): el teclado `inputmode=decimal` de iOS en español trae dígitos y «,». Si la persona escribe «,», «,,» o «.» y nada más, se guarda 0 %. Letras solo entran pegando, con un teclado externo o arrastrando texto. Ese teclado no tiene micrófono, así que tampoco por dictado.
- Editando (pegado real): el préstamo pasa de 42 meses y ₡898,430 de intereses a 29 meses y ₡0, con `apr:0, ins:0`.
- No lo cubre R8. R8-02 es la hoja «Cambiar» y R8-03 es «Nueva deuda». R8, en «no encontró nada», dice que «Armá tu plan valida… tasa», y eso es cierto solo con el campo vacío.

### A2, detalle
Probé dos caminos: la deuda nombrada en el paso 1 del asistente, o creada desde Deudas → `shDebt('')` con el nombre «Todas mis deudas». En los dos, «Revisar mi plan paso a paso» muestra solo «Ya anotaste: Tarjeta BAC · ₡300,000» (captura `adv/a2_deudas_390_paso1.png`). Después de «Empezar mi plan» queda `[["Tarjeta BAC",300000]]`, también al recargar. El spec (línea 599) dice que «la deuda única del onboarding se reemplaza», pero habla de la deuda del onboarding, no de una deuda que la persona nombró así.

### A3, detalle (caso realista)
Una sola tarjeta de ₡100,000 con mínimo ₡10,000, y en «lo de más» 150.000. Vista previa: «¿Escribiste el total? Aquí va solo lo que ponés además de ₡10,000.» El paso 5 dice «Total al mes ₡160,000» y «Este mes pagás ₡103,333, porque ya anotaste pagos distintos a tu plan:». No hay ningún pago anotado. Deudas dice «Pagás ₡160,000 al mes, ₡150,000 más que los mínimos.» y Hoy «Este mes ya pagaste ₡0 de ₡103,333.»

## Hallazgo nuevo

### g2-arma-plan-X1 · baja · CONFIRMADO — Un nombre con RLO da vuelta frases y montos de la app, no solo el nombre
- Nombre `‮AMOC 000,01₡` en el paso 1, que además es la primera deuda que se paga.
- **Paso 5** (`adv/a8b_390_paso5.png`): la frase `wz5_first` sale al revés: «sesem 21 ne orec ne adeuq ₡10,000 COMA sabagap le euq 000,5₡ sol íhA…».
- **Hoy** a 320 (`adv/a8b_320_today.png`): en «LO QUE SIGUE» sale «COMA · ₡10,000 000,5₡». El monto real, ₡5,000, se lee «000,5₡».
- **Causa:** `esc()` no aísla la dirección del texto. El U+202E sigue vigente hasta el final del párrafo.
- **Arreglo:** el mismo de A8, que es quitar U+202A–202E y U+2066–2069 al guardar (sin lookbehind). Hay otra opción sin cambio visible para textos normales: envolver los nombres en `<bdi>`. Solo se nota con este carácter, y su riesgo real es el plan en pareja o un archivo importado.

## Cómo llegué aquí
- Supuse que el iPhone real usa el teclado decimal, y por eso busqué qué basura entra **sin** pegar. Así encontré «,» y «.» solos (A1). Letras, «-» y emoji solo entran pegando o con teclado externo.
- Para refutar, leí el código de `debtSave`, `wizRead`, `wizFill`, `isOnbDebt` y el paso 5, y el spec en las líneas 463, 539–541 y 599. Así cayeron dos cosas: la comparación de A5 y la parte de A3 que pide bloquear.
- Marqué A4 como duplicado aunque trae datos nuevos. El remedio y la decisión son los de R8-10, y las cargas no se pueden escribir con el teclado del iPhone salvo los 30 nueves. Puede ser un juicio duro; si Wilmer prefiere, que se sume como anexo de R8-10.
- En el caso A5+A8 forcé `wizFinish()` porque el paso 5 no tiene botón cuando el plan no termina. Eso no cambia los veredictos.
- Todo en Chromium. En Safari el bidi del RLO debería comportarse igual (es Unicode estándar), pero no lo vi.
