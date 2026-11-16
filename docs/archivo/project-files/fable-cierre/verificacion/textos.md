# Verificación del grupo «textos» (P038 con P037, K023 con K024)

Fecha: 2026-11-09. Versión: v7.112 (copia de solo lectura de proto/v7112). Solo leí y corrí una reproducción corta (`scratchpad/tmp-verif-textos/r1.py`, Chromium 1243, 320 × 568). No comprobado en iPhone.

## Hechos: lo que se sostiene
- Spec 4610: la nota de la v7.50 deja la lista b «espera decisión de Wilmer». Cierto.
- Ninguna de las 10 claves b2-1 a b2-10 existe en `app/index.html` (0 resultados cada una). Cierto.
- DECISIONES.md 104 (W35) y 107 (W38): «b — enseñame que no entiendo que tiene que ver lo del iban» y «b — que de esto?», 10 oct, ABIERTO. Cierto. Ninguna respuesta de Wil cierra P038 ni K023 en PENDIENTES ni DECISIONES.
- `fund-save` (4347) `if(v<=0)return;` y `payConfirm` (3246) `if(pr<0||tot<=0)return;` salen sin aviso. `extraConfirm` (3290) igual. Cierto.
- `ob_err` solo se usa en `onbNext` (2168). Día de pago con tope 1–31 (4022, 4032). `maxlength="40"` en 3626, 3875, 3976. Cierto.
- `yv_paid_grace` ES 1241 y EN 1661, usado en `shYearlyView` (3963). Textos exactos coinciden.
- Spec 3532: «DECIDIDO A, la app pregunta» (07:01:33Z, «y A para la otra»); la frase es la de B. Revisión de subida v7.70.2, línea 8, pide mostrársela. Cierto.
- Spec 3495: 6t.1 decidido «1. C / 2. A - Si» (05:58:01Z); la fila «Pagado ✓» lleva `ok` (2655, `row(...,true)`), `--green` claro #285F55. Cierto.
- out.json: la frase ocupa 102 px (4 renglones) en ES y 128 px (5) en EN. Marco del paso 3 de Deudas termina en 262; filas 15–114, 114–259, 259–378. Lo vi en la foto: «Carro» queda fuera, nada partido.

## Hechos que no se sostienen
1. «17 cifras… el aviso dice ₡100,000,000,001,800,000, distinto a lo escrito». El aviso es `fund_toast_add` «Ahorro actualizado: {fund}.»: muestra el saldo nuevo (había ₡1,800,000), no lo escrito. La diferencia es el saldo previo más el redondeo de la computadora.
2. «La lista b propone 10 textos nuevos». Son 11: b2-12 (b) trae «¿Seguro? Antes era {antes} y ahora {ahora}.». Y la lista b también tiene b1-1 a b1-4 y b2-11 a b2-17 (PLAN.md 142–201), que la decisión no trata.
3. «Con el tope de 12 cifras el IBAN y los montos gigantes ya no se guardan». Falso. Lo reproduje: en «Ya pagué» de la Tarjeta (saldo ₡620,000) escribí las 12 primeras cifras de un IBAN («050152020010»). Se guardó y la Tarjeta quedó en ₡0. Hoy, con 20 cifras, V750-5 lo frena. El tope truncaría el IBAN y lo dejaría pasar.
4. La nota del tiempo no está «cerca de 3444»: está en la línea 3459 (6s.2). Detalle.

## Ataque a P038
- **Rompe algo aprobado.** Wil aprobó dos veces que lo pegado no se recorta: 8 oct, cierre de la v7.60, punto 3 («un número de 20 dígitos sigue contando 20, V750-5», spec 1236), y 12 oct, p8 A (spec 1254). El tope de 12 cifras cambia eso. Además choca con 6bk.5 (v7.112), que acaba de reglar montos de 10^15 o más.
- **Empeora P037.** Ver hecho 3: un IBAN dejaría de frenarse y borraría una deuda.
- **El aviso sería falso.** Con un IBAN, «Poné un monto mayor que cero.» no es cierto: el número es mayor que cero. DECISIONES W35 ya dice «F9 pide texto nuevo: proponerlo».
- **Faltan lugares.** «Me cayó plata extra» (`extraConfirm`) también sale callado con el campo vacío. No está en la decisión.
- **Descarta sin mirar.** «Cerrar la lista b» deja caer b1-2 (menos de ₡1 no cuenta como pago: regla de cálculo), b2-12 (stickers), b2-13 (el mínimo que se muestra: un número visible), b2-14 a b2-16. Nadie comprobó si siguen pasando en la v7.112.
- **Wil pidió que se lo enseñen** («enseñame…»). La pregunta no lleva la foto del IBAN.
- **Prueba propuesta:** «17 cifras dejan 12» mide el tope, no el daño. Tiene que incluir el IBAN en «Ya pagué» y en el ahorro.

**Lo que yo decidiría:** una pregunta a Wil, con la foto `pago-iban.png`. Sin tope de cifras. Vacío o 0 en «Ya pagué», «Me cayó plata extra» y el ahorro: sale `ob_err`, que ya existe. 20 cifras o más: el ahorro y lo extra lo rechazan como «Ya pagué» (V750-5, ya aprobado), con una frase corta nueva: «No entendí ese monto.» / «I couldn't read that amount.». Las demás piezas de la lista b se le dicen en una línea como «no entran», y que él diga.

## Ataque a K023
- La pregunta por `yv_paid_grace` está bien puesta: es texto en pantalla sin su sí (spec 3532, «La B queda como historia»). La versión corta no es concatenación y la prueba puede fallar (hoy 4 y 5 renglones).
- El inglés corto lo escribe el constructor. Wil pidió el 6 nov (K005, 18:30:30Z) «revisa que nada se vea translated y mas coloquial mejor». Aplicarlo aquí.
- **No se puede cerrar «la aclaración del tiempo» sin decírselo.** K024 pide decírselo. Ese 0 corre la demo ~0,8 s desde el toque: toca la tabla que él aprobó en 6s («Así», 28 oct 02:23:52Z). Va en la misma línea informativa, sin preguntar.
- Marco a 320: lo mismo queda pendiente en 6az (spec 5037, «Wilmer lo decide con la foto») para el paso 1 del PRO y el 3 de Progreso. Una sola foto de los tres.
- Fila vecina: K004 (la pregunta de 6t.6 en la misma hoja del gasto del año) sigue abierta. Conviene llevarla en la misma tanda.

## Qué falta
- No encontré el informe del revisor de la v7.70.1 (A106 solo dice «la aclaración del tiempo y el marco cortado a 320»). Nadie lo leyó.
- b1-2, b2-12 a b2-16 sin comprobar en la v7.112.
- La posición de la tarjeta del recorrido no se midió (`card: null` en out.json); solo la foto.
- Nada en iPhone ni con pegado real del portapapeles.
