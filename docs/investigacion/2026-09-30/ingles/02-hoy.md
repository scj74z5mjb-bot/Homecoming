# 02-hoy · Síntesis y verificación (app en inglés, v7.49)

Reproduje yo mismo con `sint/s1.py` (salida `sint/s1.json`, capturas `sint/shots/`). Chromium 1194, `locale=en-US`, zona America/Costa_Rica. Relojes fijos: **2026-09-30 10:00** (ejemplo, Today, recorrido, sin deudas, 320 px) y **2026-10-02 10:00 → 2026-11-02 10:00** (dólares con centavos). Entrada por la interfaz: bienvenida → «English» → «Explore with sample data». Sin errores de consola en ningún caso.

## Qué reproduje y qué salió
- **T1 (ejemplo en español):** `S.debts` = Tarjeta BAC, Préstamo Popular, Carro; `S.yearly` = Marchamo, Riteve, Regalos de diciembre, con `lang en`. Today dice `Carro · ₡215,000`. Es **R6-03**, ya reportado. Lo nuevo solo es que el nombre también sale en el anillo y en el paso de la tasa; el arreglo es el mismo. Queda baja, como en R6-03: el tester lo subió a media sin tener un dato nuevo.
- **T2 (aria-label):** los dos botones del encabezado se anuncian `Tema` y `Ajustes`. Es **R6-01**.
- **T7 (título repetido):** `This month's payments` sale 2 veces en Today. Pero el spec 6f (aprobado el 2026-09-26) nombra así el paso 3, y en español pasa igual. No es un defecto; si acaso, es una propuesta de texto.
- **C1 (centavos en dólares):** Visa $500, «I paid» con `499.70`. La vista previa dice `$500 comes off Visa. That is 36 hours home.` Queda un saldo de `0.3`. En «What you owe, debt by debt» sale `Visa · less than 1% of what you owe · … · 0 h of work · $0` y, al lado, `Car loan · 100% of what you owe`. `S.earned` no trae `debt1`. El 2026-11-02 la lista del mes es solo `[Car loan, 400]` y Visa sigue con 0.3. **Reproducido.**
- **C2 (sin deudas):** después de quitar las 3 deudas, Today dice `Everything for this month is paid / ₡305,000 in total. Nothing else to do until payday on the 24th.`, `0 h / ₡0 · at ₡8,382 an hour` y, más abajo, `01 Build your plan`. **Reproducido.** Otra cosa que vi y no investigué: «Until payday» sigue en `₡41,292`, igual que con deudas. Puede ser correcto (el pago del mes sigue apartado), pero no lo verifiqué.
- **C3 (recorrido):** en `2 of 4` toqué el engranaje. El recorrido se cerró y `toured` quedó en `true` en el estado y en localStorage. Al recargar, no volvió. **Reproducido.**
- **T6 (320 px):** `I paid` en x=43 y `Extra money came in` en x=51 (`margin-left 8px`) en otra línea. **Reproducido.** Pasa también en español, así que no es cosa del inglés.
- **T3, T5:** revisé los textos en el diccionario. EN `ct_today3n_b` = «Add your basic expenses…», mientras que `until_need_ess` y `until_add_ess` dicen «essentials». `tip_eb` = «A tip, since there is room» y `mn_tip_eb` = «A tip». `until_body` sale en pantalla como `Free after essentials, debts, savings and yearly costs, until the 24th.`
- **T4:** lo vi en pantalla el 2026-11-02: `Marchamo, Riteve, December gifts. Set aside month by month, they weigh less.` Las frases 12, 39 y 46 dicen «car tax».
- **C4 (salario 0):** no lo corrí. Solo sale inyectando el estado, y la interfaz no deja guardar 0 (R8-07). Queda PLAUSIBLE.

## Tabla final

| id | título | sev. | estado | lo corrí yo | Wilmer |
|---|---|---|---|---|---|
| 02-hoy-C1 | En dólares, pagar $499.70 de $500 deja una deuda fantasma de $0.30: sale como «$0», nunca da «primera deuda en cero» y no se puede cerrar | media | CONFIRMADO | sí | sí |
| 02-hoy-C2 | Sin deudas, Today dice «Nothing else to do» y a la vez pide «Build your plan»; horas en 0 h | baja | CONFIRMADO | sí | sí |
| 02-hoy-C3 | Tocar Ajustes o atrás en medio del recorrido lo da por visto para siempre | baja | CONFIRMADO | sí | sí |
| 02-hoy-T6 | A 320 px (y a 360 en español) «Extra money came in» baja con 8 px de sangría | baja | CONFIRMADO | sí | sí |
| 02-hoy-T4 | «Marchamo, Riteve» en un paso y «car tax» en las frases | baja | CONFIRMADO | sí | sí |
| 02-hoy-T5 | «A tip, since there is room», «Free after…», «Other 2 · …» suenan raros | baja | CONFIRMADO | sí (parcial) | sí |
| 02-hoy-T3 | El recorrido dice «basic expenses» y el resto de la app «essentials» | baja | CONFIRMADO | no (texto del diccionario leído) | sí |
| 02-hoy-C4 | Con salario 0, la deuda en horas dice 0 h | baja | PLAUSIBLE | no | sí |
| 02-hoy-T1 | Datos de ejemplo en español con la app en inglés | baja | DESCARTADO (duplicado de R6-03; lo reconfirmé) | sí | sí |
| 02-hoy-T2 | Botones «Tema» y «Ajustes» en inglés | baja | DESCARTADO (duplicado de R6-01; lo reconfirmé) | sí | no |
| 02-hoy-T7 | «This month's payments» como paso y como título | baja | DESCARTADO (diseño aprobado en el spec 6f) | sí | no |

## Resumen para Wilmer
Lo más serio de Today en inglés no es de idioma, es de plata: en dólares, si alguien paga $499.70 de una tarjeta de $500, quedan 30 centavos que la app muestra como «$0». Esa deuda nunca se cierra, nunca da el sticker de «primera deuda en cero» y el mes siguiente ni siquiera aparece para pagarla. Lo demás es menor: dos mensajes que se contradicen cuando ya no hay deudas, el recorrido que se da por visto si tocás Ajustes a medio camino, un botón corrido 8 px en pantallas chicas y cuatro textos en inglés que no calzan entre sí. Los nombres de ejemplo en español y los botones «Tema/Ajustes» ya estaban en las revisiones de código (R6-03 y R6-01). El título repetido de «This month's payments» es lo que aprobaste en 6f.

## Cómo llegué aquí
- **Qué supuse:** que un pago con centavos en dólares es un caso real. Los estados de cuenta traen centavos y la vista previa redondea a «$500».
- **Qué pesé más:** lo que corrí yo por la interfaz. C1 lo armé con el estado inyectado (moneda y deudas, lo mismo que se puede escribir en Armá tu plan), pero el pago lo hice por la hoja «I paid».
- **Dudas:** en C2, si «Until payday» sin deudas debe cambiar; no lo investigué. En C3, puede ser a propósito, porque queda «How does this screen work?». T3 no lo vi en pantalla: me basé en el diccionario y en lo que reprodujeron el tester y el adversario.
- **Sesgos:** le di la razón al adversario en los duplicados y en T7 porque lo comprobé en R6 y en el spec, no por ser el adversario. Puede que haya subestimado T5: soy más estricto con el sentido que con cómo suena el inglés.
