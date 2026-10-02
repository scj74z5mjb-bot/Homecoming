# g6 · ¿Y si…?, Progreso y barrido — verificación final

Script propio: `ver/v.py` (nuevo, no reutiliza los del atacante ni del adversario). Chromium 1194, `is_mobile` + toque, reloj fijo 2026-09-30, datos de ejemplo `base`, service worker bloqueado, 390 y 320 px. Escribí con `fill`, `keyboard.type` y `keyboard.insert_text` (pegar). Resultados crudos: `ver/res.json`. Capturas: `ver/*.png`. Consola: solo «Service Worker registration blocked by Playwright»; **cero pageerror**. Servidor en puerto al azar, apagado. Repo sin tocar. Líneas contadas sin la línea `const WEBP=`.

## Qué reproduje hoy (390 y 320, igual en los dos)

| id | reproducido | resultado |
|---|---|---|
| A1 | sí | sFund «0,01» tecleado → «Te faltan ₡600,000 para el siguiente paso. Guardando ₡0 al mes, llegás en undefined NaN.», igual al recargar; `fund.monthly: 0.01`. «0,5» → «Guardando ₡1 al mes, llegás en septiembre 102026.» |
| A2 | sí, con fill, type y pegar | pago 520000 → 435500, lo básico 800000 → 0, aguinaldo 1450000 → 0, guardado tras recargar. Vista previa «En total: ₡435,500 al mes.» |
| A3 | sí | «¢5.000.000» pegado (num 0) → «Tu ahorro lo cubre completo. Te quedan ₡1,800,000 (2.2 meses de gastos básicos) y el plan no se mueve.» Con «5.000.000» → «unos 11 meses más al final». Extra «¢1.000.000» → «Te ahorrás ₡0 de intereses (0 horas)». localStorage idéntico antes y después. |
| A4 | sí | «50.000.000» → «Con tu pago de ahora el plan no termina. Primero hay que subir el pago.» Plan real: ok, 41 meses. `simulate` con el gasto: ok:false (a 30 M da 215 meses: «unos 174 meses más»). |
| A5 | sí | 30 nueves → «Un 1e+30% son ₡14,500,000,000,…»; «12.125» → «Un 12125%»; «-10» → «Un 10%»; «1e3» → «Un 13%»; «abc» → «Un 0% son ₡0 más al mes… terminás 0 meses antes.» |
| A6 | sí | 30 nueves → «Con ₡0 quedan pagadas todas tus deudas.»; 1e22 → «Con ₡14,680,064» (debería ser la suma real, ~₡16,1 M). |
| A7 | sí | bAmt 30 nueves → `.big` «₡1,000,000,000,…» hasta x=662, scrollWidth 662 a 390 y a 320. Aguinaldo 30 nueves → guarda 1e30, el campo muestra «1e+30», al cambiar el último dígito queda **131** (guardado). |

## Veredicto
- **Confirmados:** A2 (solo la parte nueva: aguinaldo), A3 (baja), A4 (baja, es texto), A5 (baja), A7 (solo la parte nueva: aguinaldo 1e+30 → 131).
- **Descartados por duplicado (reales, pero ya reportados con la misma línea y el mismo arreglo):** A1 = g4-tu-plata-A4; A6 = R8-10; el desborde de A7 = g4-tu-plata-A8/R8-10; bAmt y eEss de A2 = g4-tu-plata-A6.

## Arreglos mínimos
- **A2 aguinaldo** (l. 2080, listener `change`): `if(e.target.id==='agui'){const raw=$('agui').value.trim();if(raw&&!numOk('agui')){/*error bajo el campo*/return;}S.aguinaldo=num('agui');…}`. Vacío = 0 sigue permitido.
- **A3** (l. 1817, `run` de `shWhatIf`): si `$('wAmt').value.trim()` no pasa `numOk` o `v<=0`, `out` = una pista nueva («Escribí un monto, solo números») en vez de resultado.
- **A4** (l. 1837): en la rama `surprise`, cambiar `out=!R.ok?t('wi_no_plan')` por un texto propio (`wi_surprise_never`, ES/EN) que diga que con ese gasto el plan no termina; el plan de hoy sí. Texto nuevo: lo aprueba Wilmer.
- **A5** (l. 1836): `if(!(v>0&&v<=100))out=<pista 1–100 %>;` y `pct:v.toLocaleString(S.lang==='es'?'es-CR':'en-US',{maximumFractionDigits:1})`.
- **A7 aguinaldo** (l. 1413 y 2080): aplicar el tope de R8-10 antes de guardar, y pintar el valor sin notación científica: `value="${ag?esc(Math.round(ag).toLocaleString('en-US',{useGrouping:false})):''}"`.

## Cómo llegué aquí
- Escribí un script nuevo y repetí cada carga con los tres métodos donde importaba (A2). Todo se reprodujo; no refuté nada.
- Pesé más «¿ya está reportado con la misma línea y el mismo arreglo?» que la severidad. Por eso A1, A6 y partes de A2/A7 quedan fuera: si entran dos veces, Wilmer ve el mismo defecto contado doble. Duda: si g4 no pasa su propia verificación, A1 debería volver.
- Acepté la baja de A3 (nada se guarda, la hoja dice «Nada se guarda») y de A4 (el motor confirma que ese escenario no termina; el texto es ambiguo, no falso). Puede que lea el texto con más calma que una persona apurada.
- Chromium con `is_mobile`, no Safari real. Que en el iPhone las letras solo entren pegando lo tomo del adversario, no lo probé en un teléfono.
- No abrí ningún .xlsx ni imprimí la línea WEBP.
