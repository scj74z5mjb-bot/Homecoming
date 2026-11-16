# Grupo «textos»: P038 (junta P037) y K023 (junta K024)

Fecha: 2026-11-09. Versión mirada: v7.112 (rama proto/v7112, copia de solo lectura).
Solo se leyó y se reprodujo. No se construyó nada ni se tocó el repositorio.

## Hechos (con fuente)

### P038 · lista b de la v7.50
1. El spec dice que lo que cambia textos (rechazar montos que no se entienden con un mensaje, topes, largo de nombres, stickers por error de dedo) «espera decisión de Wilmer: lista b del plan». Fuente: `docs/HOMECOMING-v7-SPEC.md` línea 4610 (v7112).
2. La lista b propone 10 textos nuevos (b2-1 a b2-10). Ninguno existe en el diccionario de la v7.112: `num_bad`, `num_big`, `sal_range`, `hrs_range`, `ins_bad`, `rate_big`, `wz_budget_all`, `wi_amt_hint`, `wi_raise_hint`, `wi_surprise_never` dan 0 resultados en `app/index.html`. Fuente: `docs/investigacion/2026-09-30/campos/PLAN.md` líneas 140–203.
3. Wil no decidió. Sus palabras del 10 oct: «b — que de esto?» (W38) y «b — enseñame que no entiendo que tiene que ver lo del iban» (W35). Las dos siguen ABIERTAS. Fuente: `DECISIONES.md` líneas 104 y 107.
4. Desde la v7.60 el campo de monto se limpia solo mientras se escribe. Reproducido en v7.112 a 320 px: «abc» deja el campo vacío; «-5000» queda «5,000»; «1e9» queda «19». Fuente: reproducción propia (`tmp-textos/repro.py`).
5. Monto vacío o en 0, al tocar Guardar: la hoja de «Agregué» al ahorro queda abierta, no guarda y no dice nada (`#fErr` vacío). En «Ya pagué» pasa lo mismo. Fuente: `tmp-textos/repro2.py`; código `fund-save`, `index.html` línea 4347 (`if(v<=0)return;`).
6. IBAN en «Ya pagué» (P037): el campo muestra «05,015,202,001,026,284,066», la hoja dice «Bajó la deuda ₡620,000 · 74 h», y al tocar el botón no guarda ni avisa. El saldo no cambia (620,000 antes y después). Fuente: `tmp-textos/repro2.py`, foto `tmp-textos/pago-iban.png`.
7. No hay tope. En «Agregué» al ahorro, 17 cifras («99,999,999,999,999,999») SÍ se guardan, y el aviso dice «Ahorro actualizado: ₡100,000,000,001,800,000.»: un número distinto al escrito. El mismo IBAN en ese campo sumó 5,0 × 10^18 al ahorro. Fuente: `tmp-textos/repro.py` y `repro2.py`.
8. El día de pago en Ajustes ya se acomoda solo entre 1 y 31, sin texto. Fuente: `index.html` líneas 4022 y 4032.
9. El largo de nombres a 40 (b2-11) ya está: `maxlength="40"` en líneas 3626, 3875 y 3976.
10. Frases de error que ya existen y Wil ya vio: `ob_err` «Poné un monto mayor que cero.» / «Enter an amount above zero.» (líneas 1213 y 1634; hoy solo sale en la bienvenida, línea 2168); `wz_err_due` «El día que toca pagar va del 1 al 31.» / «The day the payment is due goes from 1 to 31.» (1115 y 1537).

### K023 · lo que los revisores pidieron decirle a Wil
11. `yv_paid_grace`, exacto. ES (línea 1241): «Pagado ✓ el {date}. Contó para el de {month} que pasó: seguís apartando para {month} de {year}.» EN (línea 1661): «Paid ✓ on {date}. It counted for the {month} that just passed: you keep setting aside for {month} {year}.»
12. Dónde sale: en la hoja del gasto del año, arriba, cuando se pagó dentro de los 2 meses de gracia y se eligió «El que pasó» (`shYearlyView`, línea 3963).
13. Es la frase de la opción B de 6t.2 b. Wil eligió la A, que la app pregunte: «y A para la otra» (28 oct, 07:01:33Z). El spec dice «La B queda como historia». Fuente: spec 6t.2 b; `/mnt/project-files/app/v7702/revision-subida-v7702-2026-10-28.md` línea 8.
14. A 320 px no se corta ni se sale. Ocupa 4 renglones en español y 5 en inglés. Fuente: `tmp-textos/repro.py`, fotos `tmp-textos/gracia-es-320.png` y `gracia-en-320.png`.
15. «Pagado ✓ −₡20,000»: la fila lleva la clase `ok` y el monto sale en verde (#285F55) con «−». Es lo que dice el spec 6t.1, que Wil decidió («1. C / 2. A - Si», 28 oct, 05:58:01Z). Fuente: `index.html` línea 116 y fila de «Tu mes» (línea 2655); color medido en la reproducción.
16. El marco a 320 × 568 sigue igual en v7.112: en el paso 3 del recorrido de Deudas el marco termina en y=262; toma «Tarjeta» y «Préstamo Popular» (hasta y=259) y deja «Carro» afuera, debajo de la tarjeta del paso. Ninguna fila queda partida. Es la regla 6l G. Fuente: `tmp-textos/repro.py`, fotos `tmp-textos/tour-es-3.png` y `tour-en-3.png`.
17. «La aclaración del tiempo» es una nota del constructor en la tabla de 6s.2: el 0 de los tiempos es cuando la tarjeta del paso terminó de aparecer. No es texto en pantalla ni matemática.
18. No hay constancia de que a Wil se le haya dicho nada de los puntos 11 a 17. Fuente: `PENDIENTES.md` líneas 131 y 143.

Las reproducciones y fotos están en
`/tmp/claude-0/-home-user-Homecoming/a02603ff-a987-5b56-95c5-06ea1567f101/scratchpad/tmp-textos/`.

## Decisión por fila

### P038 (con P037)
**Decisión:** una sola pregunta a Wil. Recomendado: cerrar la lista b sin frases nuevas.
- Donde hoy Guardar no hace nada (monto vacío, en 0 o IBAN en «Ya pagué», y vacío en el ahorro) sale la frase que ya existe: «Poné un monto mayor que cero.» / «Enter an amount above zero.»
- El campo de monto no acepta más de 12 cifras enteras. Sin texto. Con eso el IBAN y los montos gigantes ya no se guardan.
- Los 10 textos de la lista b no entran en la beta.

**Por qué necesita a Wil:** dejar afuera los 10 textos es descartar parte de la fila, y la frase vieja sale en un lugar nuevo.

**Qué se cierra sin preguntar (ya está hecho en v7.112):** montos con letras o signos (hecho 4), día de pago (8), largo de nombres (9).

**Opciones para Wil:**
- «Sin frases nuevas» (recomendada): lo de arriba.
- «Una frase nueva»: igual, pero el aviso dice «No entendí ese monto. Escribilo solo con números.» / «I couldn't read that amount. Use numbers only.»
- «Dejarlo como está»: Guardar sigue sin avisar y no hay tope; la lista b se cierra sin cambios.

**Prueba que puede fallar:** a 320 px, ES y EN: Guardar con el campo vacío en el ahorro y en «Ya pagué» deja la hoja abierta y muestra la frase exacta; 17 cifras tecleadas dejan 12 en el campo y el ahorro sube justo eso. Hoy falla (hechos 5 y 7).
**Trabajo:** S. **Bloquea la beta:** no. **Riesgo:** bajo; el tope toca la máscara de montos aprobada (6l M), hay que correr `campostest` y `mathcheck`.

### K023 (con K024)
**Decisión:** una pregunta a Wil, solo por la frase `yv_paid_grace` (texto en pantalla que él no aprobó). Recomendado: acortarla.
- Corta: «Pagado ✓ el {date}. Seguís apartando para {month} de {year}.» / «Paid ✓ on {date}. You keep setting aside for {month} {year}.»
- La pregunta de la app ya explicó el porqué («El que pasó · Seguís apartando»). La hoja solo confirma.

**Opciones para Wil:**
- «Más corta» (recomendada): la de arriba.
- «Dejarla como está»: 4 renglones a 320 px; es cierta; cero trabajo.

**Sin preguntar:**
- «Pagado ✓ −₡20,000» en verde con «−»: se queda. Es lo que él decidió en 6t.1 y es igual al resto de «Tu mes». Se le cuenta en una línea con la foto, sin pedirle nada.
- Marco a 320 × 568: se queda. Es la regla 6l G y ninguna fila queda partida.
- La aclaración del tiempo: no es decisión. Se cierra.

**Prueba que puede fallar:** gasto del año de octubre, pagado el 5 nov con reloj en 9 nov: la hoja dice la frase nueva exacta en ES y EN y ocupa 3 renglones o menos a 320 px. Hoy falla (4 y 5 renglones).
**Trabajo:** S si acorta; nada si la deja. **Bloquea la beta:** no. **Riesgo:** bajo.

## Lo que no pude comprobar
- No comprobado en iPhone: nada de esto. Todo se midió en Chromium a 320 × 568 con la letra del contenedor.
- No comprobado con un pegado real del portapapeles: el IBAN se probó tecleado y con el valor puesto en el campo. El evento de pegar simulado dejó el campo vacío; puede ser cosa de la prueba.
- No comprobado en v7.112: qué pasa hoy con salario de ₡1, horas fuera de rango, tasa de más de 100 %, póliza mayor que la cuota y «¿Y si…?» con el campo vacío o un aumento de 500 % (b2-3 a b2-10). Tampoco b2-12 a b2-17 (stickers por error de dedo, mínimo, fechas viejas, presupuesto).
- No comprobado: si con el tope de 12 cifras «Ya pagué» maneja bien un pago mayor que el saldo.
- No comprobado: «Pagado ✓ −₡…» en la app corriendo con un pago a medias; el color se midió con una fila armada con las mismas clases.
- El inglés de `yv_paid_grace`, `yv_which_*` y `pa_*` lo escribió el constructor; el revisor pidió que lo lea una persona antes de la beta. No hay constancia de que pasó.
- La ruta de Chromium de la tarea (`chromium-1194`) no existe en este contenedor. Se usó `/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`.
