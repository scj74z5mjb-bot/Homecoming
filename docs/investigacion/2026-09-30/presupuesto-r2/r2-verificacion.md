# Verificación r2d del prototipo (prueba2.html, A y D) contra la app real

Fecha: 2026-09-30. Verificador independiente (ronda 4). Scripts en `verif4/`: `comparar.py` (volcado en `verif4/dump.json`), `muertas.py` (`verif4/muertas.json`), `extra2.py` (escalón, zoom, scroll). Playwright con Chromium 1194, 390×844. El informe de la ronda anterior quedó en `verif4/r2c-verificacion.anterior.md`.
App real: `app/index.html` v7.50, reloj fijo `2026-09-30T10:00-06:00`, zona America/Costa_Rica, `loadDemo('base')`, `S.toured=true`, `save()`, `render()`. Prototipo: `prueba2.html#A` y `#D` (reloj propio, 30 de septiembre de 2026). **Sin errores ni avisos de consola** en la app, en A ni en D, antes y después del cambio.

## Veredicto: APROBADO

Los cuatro puntos del rechazo de r2c están resueltos con la clave de la app. Números idénticos en las tres pantallas y en el recibo, antes y después de cambiar comida a 270,000. Ninguna fila tocable muerta (`button.row`, `.tapcard`, `.lnk`).

## 1. Los cuatro puntos de r2c, uno por uno

| # | Pedido | Lo que vi |
|---|---|---|
| 1 Escalón del ahorro | Sin «: », como `runway` | App: `<div class="runway"><span>Siguiente paso: tres meses</span><strong>₡2,400,000</strong></div>`. A (tarjeta) y D (hoja del ahorro): **el mismo HTML, carácter por carácter**. |
| 2 D, cierre de la lista | `mn_o_rest` y `mn_o_hint` | D muestra «Lo que te queda: unos ₡9,000 por semana.» y «El ✓ aparece solo cuando anotás el pago o lo que apartaste.» debajo de las cuatro filas; con comida 270,000 pasa a ₡4,000. «Te llega al mes ₡1,450,000» sin subtítulo. |
| 3 Hoja «Tu mes» | Sin subtítulos inventados | A y D (hoja idéntica): «Te llega al mes» sin subtítulo; «Tus deudas / Tu pago del mes, según el plan»; «Apartá para imprevistos / Apartado ✓»; «Gastos del año / Una parte cada mes». No aparece «Salario, el», «Sale de tu plan», «Marchamo, Riteve, regalos de diciembre» ni «Sale, en este orden». |
| 4 Hojas cortas | «Tus deudas» como la app; «Lo básico» con `shEss` | «Tus deudas» (D y leyenda de A) va a Hoy sin hoja, con `#payList` a 440 px del borde (a la vista). «Lo básico» tiene `st_ess_t`, `st_ess_b`, `ess_help` y la fila «Gastos básicos al mes ₡800,000», palabra por palabra con `I18N.es`. |

## 2. Números: todo cuadra (app real = A = D)

| Dónde | Antes | Después de comida 270,000 |
|---|---|---|
| Hoy, lo que sigue | Carro · ₡215,000 · «Vence el 20. Este mes ya pagaste ₡305,000 de ₡520,000.» | sin cambio |
| Hoy, horas | 1,935 h · ₡16,220,000 · a ₡8,382 la hora | sin cambio |
| Hoy, hasta que te paguen | ₡41,292 · «…hasta el 24.» | ₡21,292 |
| Pagos de este mes | BAC ₡140,000 pagado el 5 ✓ · Popular ₡165,000 pagado el 15 ✓ · Carro ₡215,000 vence el 20 | sin cambio |
| Deudas | ₡16,220,000 · 3 deudas · 1,935 horas · Tu plan ₡520,000, ₡84,500 más · «Primero Tarjeta BAC… 5 meses… ₡140,000… Préstamo Popular» · `wz_rec_equal` · 140,000 / 165,000 / 215,000 (mínimo · vence el 20) · «Suman ₡520,000…» · 620,000 74 h / 6,400,000 763 h / 9,200,000 1,098 h | sin cambio (texto idéntico antes y después en los tres) |
| Tu plata | ₡41,292 · semana ₡9,000 · 800,000 / 520,000 / 60,000 / 28,708 · `mn_o_rest` ₡9,000 · consejo frase 49 «¿Sabías que…?» · ahorro ₡1,800,000, 2.2 meses, siguiente paso tres meses ₡2,400,000, faltan ₡600,000, julio 2027 · anual ₡28,708 (1,208 / 17,500 / 10,000) · aguinaldo 600,000 / 595,000 / 255,000 | ₡21,292 · ₡4,000 · básico ₡820,000 · 2.1 meses · meta ₡2,460,000 · faltan ₡660,000, agosto 2027 · aguinaldo 660,000 / 553,000 / 237,000 |
| Recibo / hoja «Tu mes» | «Te quedan ₡41,292» · 24 de septiembre al 24 de octubre · 1,450,000 − 800,000 − 520,000 − 60,000 − 28,708 · «Te quedan hasta el 24» · ₡1,376 por día · 62 de 173 horas · `r_honest` | ₡21,292 · 820,000 · ₡709 por día · 62 de 173 · `r_honest` con ₡21,292 |

Cambio en la app: `shEss`, campo `eEss` = 820000, Guardar. Prototipo A: Tu plata → «Ver tu mes ›» → Comida → 270000 → Listo. D: «Lo básico» → Comida → Listo. Log: «guardar comida=270000» en los dos. `__estado()` de A y D: comida 270000, básico 820000, queda 21292, semana 4000, meta 2460000, faltan 660000, aguinaldo [660000, 553000, 237000]; deuda, horas, mínimos y pagos del mes sin cambio. La app: `freeCash()` 21292, `weekAmount()` 4000, `S.essentials` 820000.

## 3. Mismatches

Ninguno que el diseño no exija. Una sola diferencia de texto, que acepto y dejo dicha:

- **`ess_help2` no está en la hoja «Lo básico» del prototipo.** La app la muestra en `shEss` («¿Y lo de vez en cuando? Si querés, sumalo a lo básico, o anotá los regalos de diciembre en los gastos del año.»). El reparador lo declaró (hoja larga a 390 px). La hoja del prototipo es otro diseño (cuatro partes en vez de un campo), y el rechazo anterior pidió `st_ess_b`/`ess_help`, no `ess_help2`. No la cuento como rechazo; si Wilmer la quiere, es una línea.

## 4. Diferencias que el diseño exige (aceptadas, igual que en r2c)

- **A:** ceja «TU MES» (app: «LO QUE TE QUEDA»), «Ver tu mes ›» (app: «Ver de dónde sale ›»), fila «Lo que te queda ₡41,292» al final de la leyenda.
- **D:** título «Tu mes» y lead «Lo que entra, adónde va y lo que te queda.», ceja «ADÓNDE VA, EN ESTE ORDEN», fila «Te llega al mes ₡1,450,000», bloque «TAMBIÉN» con «Tu aguinaldo» (subtítulo `agui_sub`, monto ₡1,450,000); ahorro, gastos del año y aguinaldo en hojas.
- **Hoja «Tu mes» (A y D):** lo básico partido en Casa/Comida/Transporte/Familia y salud; etiquetas «Lo básico / Tus deudas / Apartá para imprevistos / Gastos del año» en vez de las del recibo (`r_ess`, `brk_debts`, `brk_fund`, `r_yearly`); sin los botones «Cambiar» del recibo. Los subtítulos ahora son los de la app.
- **Fuera del alcance declarado:** «¿Cómo funciona esta pantalla?», «Ya de vuelta en casa 58 h», «Tus próximos pasos», «Recordármelos en el calendario», «Ya pagué» en la fila de Carro, «Ver deuda por deuda ›», «Revisar mi plan paso a paso», «+ Agregar una deuda», «Entradas y salidas», «+ Agregar un gasto anual». Solo maquetación: «₡620,000 74 h» y «₡14,500 ₡1,208 al mes» en una línea (app: dos).

## 5. Filas muertas (dead_rows): ninguna

`muertas.py` tocó cada `button.row`, `.tapcard`, `.lnk`, `.leg li[data-open]`, `[data-method]`, `[data-minfo]`, `.btn` y `.btn2` de las cuatro pestañas y de cada hoja que abre una fila (un nivel): **A 73 vivos, D 58**. Todo `button.row`, `.tapcard` y `.lnk` abre una hoja, cambia de pestaña («Tus deudas» → Hoy) o cambia el camino.

Lo que no abre nada y no cuenta:
- «La más pequeña primero» ya está elegido (igual que la app).
- Seis botones de acción con `data-no` (Ya pagué, Me cayó plata extra, Agregué, Usé en la pestaña y en la hoja del ahorro; en Deudas, Cambiar mi pago y ¿Y si…? responden igual): toast «Eso no está en esta prueba.». Son `.btn`/`.btn2`, no `.row`, y están declarados fuera del alcance desde r2b.

## 6. Lo que pidió Wilmer: scroll y zoom propios

- Botones − y + en la barra de estado (`data-zm`). 130 % → un toque en + → 145 % (`document.documentElement.style.zoom` = 1.45, `#zmv` «145%», `localStorage.proto-zoom` = 1.45) → recargar conserva 145 % → un toque en − vuelve a 130 %. Sin errores. En A y en D.
- `scrollbar-width: thin` en `.scr` (pantalla) y en `.sh-in` (hojas); la pantalla tiene scroll (`scrollHeight > clientHeight`).

## Cómo llegué aquí
- Supuse que «igual que la app» es la misma clave de `I18N.es` y, donde la app pinta piezas de HTML, la misma estructura: por eso comparé el `outerHTML` del `runway`, no solo el texto.
- Pesé más los números: corrí la app real con reloj fijo en la misma tanda que A y D, leí las cuatro pestañas y el recibo antes y después del cambio, y comparé con expresiones regulares además de leerlos a ojo. Los textos de Hoy y Deudas los comparé completos; en Tu plata y en las hojas, línea por línea contra el volcado.
- Reutilicé los scripts del verificador anterior (`verif3/`) con dos cambios: «Tus deudas» en D ya no abre hoja (se mide que vaya a Hoy con `#payList` a la vista) y se lee «Lo básico» desde dentro de «Tu mes» en A.
- Dudas: (1) `ess_help2`: la dejo como aceptada porque la hoja es otro diseño y el rechazo anterior no la pidió; si el criterio es «todo `shEss`», sería el único punto. (2) No comparé Progreso ni las hojas de deuda contra la app (la tarea no lo pide). (3) La prueba de filas muertas espera 120 ms por toque; todas abrieron dentro de eso.
- Sesgo posible: después de tres rondas hay tentación de aprobar para cerrar; lo compensé volviendo a correr la app real en vez de fiarme del volcado anterior y leyendo cada hoja nueva completa.
