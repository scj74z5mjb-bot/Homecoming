# Revisión v7.33–v7.34 · lente: flujo y navegación

Reloj fijo 2026-09-28 10:00 (-06:00), Chromium 1194, file:///home/user/Homecoming/app/index.html. Scripts en este directorio (f1–f8.py) y capturas (tour_320x568_*.png, deudas_row_320.png, wz5_*.png).

## Lo que funciona
- Enter en el paso 2 (wBudget) y en el paso 3 (wFund) avanza; con una sola deuda el paso 3 salta al 5 y Atrás vuelve al 3.
- «Cambiar» del paso 5 (wiz-to-pay) va al paso 2 con lo de más escrito; el historial baja 3 entradas (h 7 -> 4) sin desorden; adelante se ignora.
- Tema en el paso 2 conserva lo escrito y rehace la línea de abajo; tema con el recorrido o con el recibo abierto no saca de nada.
- Tu plata: «Lo básico» abre la hoja de gastos básicos (Enter guarda y la página queda donde estaba); «Apartá para imprevistos» abre «Agregué»; «Gastos del año» baja a yearlyCard; la tarjeta abre el recibo y atrás vuelve a Tu plata; hoja desde el recibo (Lo básico) y atrás vuelve al recibo, otra vez atrás a Tu plata.
- «Tus deudas» cambia a Hoy y deja «Pagos de este mes» a la vista (390 y 320).
- «Tu ahorro sigue aquí, más abajo» es cierto: fundCard está debajo de moneyCard, payOrder y moneyTip.
- Paso de aguinaldo (noviembre) baja a #agui en Tu plata. Recibo «Gastos del año» lleva a yearlyCard. No quedan textos que nombren la pestaña «Ahorro».
- Sin desbordes a 320 px en Tu plata (6 ejemplos, ES y EN) ni en los pasos 2 y 5. Cero errores de consola.

## Hallazgos
1. (media) Recorrido de Tu plata a 320x568: la ventana ilumina solo el 12-13 % de cada tarjeta (se ve «LO QUE TE QUEDA» y nada del número; en el paso 2 solo el título). A 360x640, 39 % y 32 % (en el paso 2 no se ve ni una fila). Antes se iluminaba '#fundCard .fundbar' (pequeño). Línea 1422.
2. (media) Quien ya vio los consejos viejos de Ahorro (S.tips.savings) y entra a Tu plata por un enlace (recibo «Gastos del año», paso del aguinaldo) llega a la tarjeta y a los 700 ms el recorrido nuevo sube la página arriba; al saltarlo queda arriba, yearlyCard a 1706 px. Líneas 1446-1447 y 1841.
3. (media) Armá tu plan: lo escrito en el paso 2 (y en el 3) se pierde con «Atrás» o el gesto atrás. Tras «Cambiar» del paso 5, escribir 150000 y deslizar atrás lleva al paso 1 y wiz.more sigue en 100000. Viene de antes (wizBack no lee el campo), pero «Cambiar» lo vuelve más probable. Líneas 1560 y 1866.
4. (alta, viene de antes) Recargar dentro de Armá tu plan saca a Hoy y borra todo lo escrito (deudas del paso 1 incluidas). CLAUDE.md dice que recargar nunca saca del armado del plan. En iPhone pasa al ir a la app del banco a buscar un saldo. Línea 1543 (let wiz=null, sin guardar).
5. (baja) «Tus deudas» de Tu plata lleva a Hoy y deja el historial en la base (h=0): el siguiente atrás sale de la app en vez de volver a Tu plata. Líneas 1349 y 1459.
6. (baja) Sin gastos básicos, el consejo 1 del recorrido dice «Es lo que te queda... y cuánto es por semana» sobre una tarjeta que solo pide agregar lo básico (Hoy tiene la variante ct_today3n_b). Líneas 1422 y 616.
