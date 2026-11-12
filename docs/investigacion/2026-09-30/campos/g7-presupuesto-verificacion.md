# g7-presupuesto: verificación final (app/presupuesto.html)

Script propio: `ver/ver.py`. Resultados en `ver/ver.json` y capturas en `ver/shots/`. Lo corrí a 390 px (fill, type y pegar con Ctrl+V desde el portapapeles) y a 320 px (fill y pegar). Reloj fijo. No hubo errores de consola ni pageerror en ninguno de los dos anchos.

Los 7 hallazgos se reproducen hoy. No descarto ninguno.

| id | sev. | estado | se reproduce |
|---|---|---|---|
| A1 | baja (el adversario la bajó de media y estoy de acuerdo) | CONFIRMADO | Con 400 nueves el campo queda en «∞». El Resultado dice «Te falta ₡∞», «Gastos Infinity %» y «Ana pone el Infinity % de lo que g…». En el CSV salen `Infinity`, `-Infinity` y `Pareja;Luis: le toca;NaN`. Se guarda `monto:null` y al recargar aparece «Te queda ₡624,750», así que el alquiler se perdió sin aviso. Pasa igual a 390 y 320, con los tres métodos. |
| A2 | media | CONFIRMADO | En `#pct1`: «abc», «½» y «１２３» dan 0 y el texto dice «Ana pone el 0 % de lo que gana y Luis el 138 %»; sigue así al recargar. «33.333», «33,333», «0,125» y «150» dan 100: «Ana pone el 101 % …». «-40» da 40. Si se escribe «33,333» tecla por tecla se ve 33.33 y con el último 3 salta a 100. «33.3333» sí queda en 33.3333. |
| A3 | baja | CONFIRMADO | scrollWidth de El mes a 320 px: 12 dígitos → 320, 13 → 329, 18 → 428. A 390 px: 13 → 390, 18 → 428. Con 30 dígitos: 707 en El mes y 397 en Quincenas, y el CSV trae `Casa;Alquiler;1e+30` y `Resumen;Falta;-1e+30`. |
| A4 | media | CONFIRMADO | Salario de Luis: «abc», «NaN», «Infinity» y «１２３» → 0 con el campo vacío. «¢150.000» → 150, «1'000.000» → 1,000, «1e9» → 19, «1e400» → 1,400, «-5000» y «−5000» → 5,000, «=1+1» → 11, «0x1F» → 1, «12abc» → 12. Con «abc» se lee «Te falta ₡345,250» y el CSV trae `Resumen;Falta;-345250`. «₡150.000» sí da 150000. |
| A5 | baja | CONFIRMADO | Campo `#f-i2-d`: «-5000», «¢150.000», «33.333» y «32» → 31. «1.000.000», «1e9», «0» y «-1» → 1. «15.5» → 15. «a» y «½» se quedan en 30 sin decir nada. |
| A6 | baja | CONFIRMADO | «a» y 40 «💸» se guardan con 40 unidades y la última es `d83d` (media emoji suelta). En la pantalla y en el CSV sale «�». |
| A7 | baja | CONFIRMADO en el archivo, PLAUSIBLE en Excel | El CSV trae `'Casa;\x00=1+1;350000;…'` sin el apóstrofo. También `‮Alquiler 000.05` sale tal cual. No abrí Excel. |

## Arreglos mínimos (presupuesto.html; no toqué el repo)
- **A1 y A3, línea 144 `numD`:** calcular `const x=Number(...)` y devolver `isFinite(x)&&x<=999999999999?Math.max(0,x):null`. Si da null, el handler `change` (líneas 305 y 310) deja el valor anterior y vuelve a pintar el campo. El tope de A3 se ve en pantalla, así que necesita spec.
- **A4, línea 144:** usar la misma regla que se decida para R8-01/02 en index.html. Si el texto no trae un número entendible (letras, signo, exponente, `'`, `=`), conservar el monto anterior en vez de guardar 0 o un número pegado de los dígitos sueltos. El comportamiento cambia y se ve.
- **A2, líneas 306 y 331:** usar un parser propio para porcentajes, sin la regla de miles: la coma cuenta como decimal. Si no calza con `^\s*\d{1,3}([.,]\d+)?\s*%?\s*$` o da más de 100, volver a `pct0`. En el evento `input` (331), no actualizar `D.pct1` mientras no calce. Cambia lo que se ve.
- **A5, línea 311:** aceptar solo `/^\s*(\d{1,2})\s*$/` con un valor de 1 a 31; si no calza, `el.value=o.dia`. Solo cambia cuando el texto está mal.
- **A6, línea 309:** `Array.from(v.trim()).slice(0,40).join('')`.
- **A7, líneas 309 y 279:** al guardar un nombre (y n1 y n2 en la 305), quitar `/[\u0000-\u001F\u007F‎‏‪-‮⁦-⁩]/g`, sin lookbehind. En `c()`, poner el apóstrofo si el primer carácter visible es `= + - @`. Junto con R5-02.

## Cómo llegué aquí
- Supuse que base.json (pareja Ana y Luis, reparto «Otro») representa el uso real; es el mismo que usó el atacante. Escribí un script nuevo y no reutilicé foco.py.
- Para «pegar» usé el portapapeles real con Ctrl+V, no insertText. Da lo mismo que fill porque todos los campos son texto (no hay type=number).
- Lo que más pesé: el dato que se pierde sin aviso (A1 y A4) y el porcentaje que cambia al escribir con la coma del teclado del iPhone (A2). A2 es el único que se alcanza escribiendo normal, sin pegar.
- Dudas: no probé Safari real ni Excel (A7 queda plausible en Excel). El umbral de A3 depende de la fuente.
- Sesgo: los informes anteriores me daban la respuesta esperada. Lo compensé midiendo con otros valores (12 dígitos, «33,333», «0,125», «150», «Infinity», «1e400»).
