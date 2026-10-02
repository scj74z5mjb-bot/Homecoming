# g4-tu-plata · Adversario (v7.49, HEAD 3e01769)

Reproduje todo con mi propio script (`adv/rep.py`), Chromium 1194, reloj fijo 2026-09-28, datos de ejemplo `base`, service worker bloqueado, a 390 y 320 px. Escribí de tres formas: `keyboard.type` (teclas), `keyboard.insert_text` (equivale a pegar) y `fill`. Resultados: `adv/rep_390.json`, `adv/rep_320.json`; capturas `adv/A2_*.png`, `adv/A4_*.png`, `adv/A9_*.png`. Errores de consola y pageerror: **0** en los dos anchos. No toqué el repo. Apagué el servidor.

## Lo que cambia el cuadro: qué se puede escribir en un iPhone
Todos los campos del grupo son `inputmode="decimal"` (salvo el aguinaldo, `numeric`). En iOS eso abre el teclado de números: **dígitos, la coma decimal y borrar**. No trae letras, espacio, «+», «¢» ni «-». Para meter letras en un iPhone hace falta **pegar** (tocar y mantener → Pegar), un teclado externo o autocompletar. Por eso separé:
- **Se puede con el teclado del iPhone:** dejar el campo vacío, «0», «0,01», 30 nueves, un cero de más, un cero de menos.
- **Solo pegando:** «650 mil», «325000+325000», «ochocientos mil», «¢…», «‮…».

Lo importante: **A1, A2 y A3 salen igual con solo números**, que se escriben con el teclado del iPhone. Eso las hace más creíbles, pero también muestra que el arreglo propuesto (`numOk`, rechazar texto que no se entiende) **no las arregla**: «650» o «800» se entienden bien.

## Veredictos

| id | veredicto | por qué |
|---|---|---|
| A1 | exagerado (media, no alta) | Se reproduce, también con «650» tecleado y horas «1730»/«1,000,000». Pero lo único que queda mal es el álbum: al corregir el salario, la matemática vuelve (hh 58). Que lo ganado se quede es regla del spec (línea 161). El arreglo `numOk` no cubre «650». |
| A2 | exagerado (media) | Igual: «800» tecleado en «Lo básico» da `fund3`, y queda al corregir y recargar. Los números vuelven; solo queda el sticker. |
| A3 | se sostiene | Además: **pasa sin ningún error de entrada**. Agregar ₡2,400,000 real y deshacer deja `fund0–fund3` (A3b). Es un defecto de `fund-undo`, que no hace lo que `undo-pay` hace con `gave`. |
| A4 | se sostiene | «0,01» y «0,1» se escriben con el teclado del iPhone. Sale «Guardando ₡0 al mes, llegás en undefined NaN.», también al recargar, a 390 y 320. |
| A5 | exagerado (baja en iPhone) | Se reproduce (salario 325000325000, «No alcanza por ₡199,999,308,708»), pero el teclado del iPhone no tiene «+» ni espacio: solo pegando. En la computadora sí se escribe. |
| A6 | se sostiene (con matiz) | Gasto del año que ya existe → borrar el monto (se puede en iPhone) → «Marchamo: 0» sin aviso. Eso es real. Pero lo básico vacío = 0 es comportamiento del spec (línea 169: con 0 la tarjeta pide agregarlos), y «Cambiar mi pago» vacío = no pagar de más es razonable. Lo de las palabras solo pasa pegando. |
| A7 | se sostiene (baja) | «0» y vacío (tecleables) → día 1 sin aviso; «32» → 31. Solapa con R8-05 (15,5) y con R8-03 (el mismo silencio en deudas), pero el campo es otro. |
| A8 | duplicado de R8-10 | Mismo origen (sin tope) y mismo arreglo. Lo nuevo («1.25e+24 meses», «2250 meses») son síntomas del mismo número absurdo. |
| A9 | se sostiene (baja) | `yName` sin `maxlength`; «‮» se guarda. En iPhone solo pegando. No es R5-03 (ese es tu nombre desde un archivo). |
| A10 | duplicado | No es un defecto aparte: el respaldo copia el estado, como debe. Lo arregla arreglar A1–A6/X1. No probado con dos teléfonos (el atacante tampoco). |

## Nuevo

### g4-tu-plata-X1 · media · CONFIRMADO: un error de dedo **con solo números** regala stickers para siempre, y `numOk` no lo arregla
- **Cargas tecleables en iPhone:** salario «650» (faltan tres ceros) → `h173, h346, h519, h1038, h2076`; horas «1730» (un cero de más) → `h173, h346, h519`; lo básico «800» → `fund3`; «Agregué» «18000000» (un cero de más) → `fund0–fund3`.
- **Después de corregir y recargar:** los números vuelven (hh 58, lo básico 800000), los stickers quedan (`rep_390.json` y `rep_320.json`: `A1_sal_650_type`, `A1_hrs_1730`, `A2_800_type`, `A3_18000000`).
- **Por qué es aparte:** A1/A2 proponen rechazar texto que no se entiende. «650» sí se entiende. Hace falta otra cosa, y es decisión de Wilmer porque choca con la regla del spec «Stickers ganados se quedan (aunque cambie el salario)»: por ejemplo, no dar logros de horas ni de ahorro en el mismo guardado de Ajustes / «Lo básico» (se ganan en el siguiente pago o movimiento), o pedir confirmación si el salario baja más de 10 veces.
- **Dónde:** index.html:2039 (`settings-save`), 1995 (`ess-save`), 1776 (`checkAchievements`, corre en cada `render`).

## Cómo llegué aquí
- **Qué supuse:** que el teclado `inputmode=decimal` de iOS en español de Costa Rica solo trae dígitos y coma. No lo probé en un iPhone; es lo que documenta Apple para ese teclado. En Android (Gboard) el teclado de números trae más signos, así que A5 puede ser más fácil ahí.
- **Qué pesé más:** si el camino es real en el teléfono de Wilmer. Por eso bajé A5 y subí X1: el error de dedo con números es mucho más probable que pegar «325000+325000».
- **Dudas:** la severidad de A1/A2 depende de cuánto valga el álbum para Wilmer. Si los stickers son el enganche principal, «alta» se defiende. Yo lo bajé porque ningún número queda mal.
- **Sesgos:** me fijé en lo que refuta; puede que haya sido duro con A5. No abrí .xlsx ni imprimí la línea WEBP (trabajé con `adv_idx.txt`, copia sin esa línea).
