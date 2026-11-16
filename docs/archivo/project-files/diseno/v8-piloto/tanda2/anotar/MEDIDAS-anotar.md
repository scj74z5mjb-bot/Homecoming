# «Anotar» en Hoy (W8) · medidas

Maqueta del 13 nov 2026 sobre la 7.114 con la base «Vidrio» aprobada (corredor + vidrio + `vidrio-accesos.css`, y los JS de la ronda 10/11; lista exacta en `comun.js`).
Dos versiones, mismo estado y mismos datos: **aprobado** («Como está aprobado») y **anotar** («Un solo «Anotar» en Hoy»).
Todas las cifras de este archivo salen de `inventario.js`, `toques.js` y `medir.js` (datos en `datos/`). No comprobado en iPhone ni en Safari.

## 1. Inventario: todo lo que hoy se puede anotar (7.114, ejemplo «base», 390 px)

Salida cruda: `datos/inventario-botones.json`. Toques = toques desde Hoy hasta que está abierta la hoja donde se anota (la que tiene el botón que guarda), medidos con clics reales en `toques.js`.

| # | Acción | Pestaña | Texto exacto del botón (ES · EN, clave) | `data-action` | Qué abre (título de la hoja) | Toques desde Hoy · aprobado | · anotar |
|---|---|---|---|---|---|---|---|
| 1 | Pago del mes | Hoy (tarjeta del próximo pago) | «Ya pagué» · «I paid» (`paid_btn`) | `pay` (con `data-id` de la deuda que sigue) | «Ya pagué» (`sh_pay_h`), de la deuda que sigue | 1 | 2 |
| 2 | Plata extra a una deuda | Hoy (acceso redondo) | «Anotar un pago extra» · «Log an extra payment» (`extra_door`) | `extra` | «Anotar un pago extra» (`sh_extra_h`) | 1 | 2 |
| 3 | Gasto del año pagado | Tu plata › «Ver los 3 gastos del año» › un gasto | «Ya lo pagué» · «I already paid it» (`yv_paid_btn`) | `yr-list` › `yearly-view` › `yearly-paid` | «Gastos del año» y encima la hoja del gasto («Riteve», el primero de la lista) | 3 | 3 |
| 4 | Un gasto a mano | Tu plata | «Anotar a mano» · «Log it by hand» (`pf_hand`) | `pf-hand` | «Anotar a mano» | 2 | 2 |
| 5 | Lo básico | Tu plata (fila «Lo básico −₡800,000») | «Lo básico» · «Essentials» (`st_ess_t`); sin lo básico: «Anotar lo básico» · «Add essentials» (`until_add_ess`) | `ess` | «Lo básico» (con el PRO listo lleva a su tarjeta: `bgGo`) | 2 | 2 |
| 6 | Entrada al ahorro | Progreso (bloque «Ahorro de emergencia») | «Agregué» · «I added» (`sav_add`) | `fund` `data-k=add` | «Agregué a mi ahorro» (`sh_fund_add`) | 2 | 2 |
| 7 | Salida del ahorro | Progreso (mismo bloque) | «Usé» · «I used» (`sav_use`) | `fund` `data-k=use` | «Usé mi ahorro» (`sh_fund_use`) | 2 | 2 |

Son **7 acciones: más de 6.** Dependen de un estado:
- 1 · solo si hay un pago pendiente este mes (sin él, la tarjeta de Hoy no trae «Ya pagué»).
- 2 · solo si hay una deuda con saldo (`S.debts.some(liveName)`).
- 3 · solo con gastos del año (`S.yearly.length`).
- 4 · solo con la tarjeta del presupuesto (`bgState().card`); sale en el ejemplo «base», con el PRO o sin él.
- 5 · siempre; cambia el rótulo si lo básico está en 0.
- 6 y 7 · siempre (el bloque del ahorro está siempre en Progreso).
- Sin deudas (vacío): en Hoy no hay accesos redondos en ninguna de las dos versiones (corredor.js arma la fila solo con los dos botones), así que **en «anotar» tampoco hay «Anotar»**: el ahorro y los gastos se anotan solo desde su pestaña. Comprobado leyendo `corredor.js` (línea 38); no capturado.

Otras formas de anotar que existen y NO van como fila (otro camino a la misma acción, o no es «anotar»):
- «Ya pagué» de otra deuda: «Ver los 3 pagos del mes» (Hoy) › la fila › «Ya pagué»; deslizar la fila en Deudas; la hoja de una deuda. Misma acción que la 1, otra deuda.
- «¿Ya pagaste?» (tarjeta de Hoy desde el día de pago, spec 6bo): «Sí» abre «Pagos hasta el {date}» con un «Ya pagué» por deuda. Sale solo por fecha; misma acción que la 1.
- «Pegar lo del banco» (`pf-paste`): apagado en la beta (`SW_PEGAR = window.HC_PEGAR===true`, decisión P102).
- «+ Agregar una deuda», «+ Agregar un gasto del año», «Cambiar mi pago», «¿Y si…?»: crean o cambian el plan, no anotan algo que pasó.

## 2. Qué hace cada fila de «¿Qué querés anotar?»

La fila cierra la hoja del todo (`closeSheet(true)`) y, 260 ms después, toca el botón de verdad. Nunca queda una hoja encima de otra: `toques.js` comprueba que «¿Qué querés anotar?» no queda en la pila (`SH`) y que debajo quedan las mismas hojas que en «aprobado».

| Fila (texto exacto) | Línea chica (texto que ya existe) | Qué hace |
|---|---|---|
| «Ya pagué» | el nombre de la deuda que sigue | toca el «Ya pagué» de la tarjeta de Hoy (la deuda que sigue). Para otra deuda no hay fila: se va por «Ver los 3 pagos del mes», como hoy |
| «Anotar un pago extra» | — | toca el acceso de verdad, que sigue en la página escondido (`display:none`) |
| «Ya lo pagué» | «Gastos del año» (`eb_yearly`) | no se llega desde Hoy sin pasar por la pestaña: cambia a Tu plata y toca «Ver los N gastos del año»; ahí se elige el gasto |
| «Anotar a mano» | — | cambia a Tu plata y toca «Anotar a mano» |
| «Lo básico» / «Anotar lo básico» | — | cambia a Tu plata y toca la fila «Lo básico» |
| «Agregué» | «Ahorro de emergencia» (`eb_fund`) | cambia a Progreso y toca «Agregué» |
| «Usé» | «Ahorro de emergencia» (`eb_fund`) | cambia a Progreso y toca «Usé» |

- Una fila sale solo si su botón existe en ese estado (§1). Estado «sin-gastos» (sin gastos del año): la fila «Ya lo pagué» no sale; en «aprobado» tampoco hay «Ver los gastos del año» (`toques.js`, ST=sin-gastos).
- La línea chica es una decisión mía: «Agregué», «Usé» y «Ya lo pagué» solos, fuera de su bloque, no dicen de qué son, y «Ya lo pagué» queda al lado de «Ya pagué». Usa textos que ya existen (rótulos de bloque y el nombre de la deuda). Si el hilo de diseño no la quiere, se quita sin tocar nada más.
- Atrás: con «¿Qué querés anotar?» abierta, Atrás la cierra y queda Hoy. Después de una fila, Atrás deja lo mismo que en «aprobado» (la pestaña de esa acción, o «Gastos del año» si se abrió un gasto). Medido con `page.goBack()` en Chromium (`toques.js`).
- Al cambiar de pestaña, si los consejos de esa pestaña no se han visto, salen igual que en «aprobado»; las pruebas los dan por vistos en las dos versiones.

## 3. Textos

- NUEVOS (solo estos dos; los vota Wil): «Anotar» (el acceso) y «¿Qué querés anotar?» (título de la hoja). En inglés, propuestos: «Log» y «What do you want to log?» (no pintados).
- SALE de Hoy, solo en «anotar»: el rótulo «Anotar un pago extra» del acceso (la acción sigue como fila).
- Las filas: `t()` de la app, el texto exacto de cada botón. `medir.js` comprueba en cada caso que cada texto de la hoja es un valor del diccionario en español, el nombre de una deuda, «›» o uno de los dos nuevos.
- Lista permitida de «no se pierde nada» (Hoy anotar contra Hoy aprobado, `permitido.json`; la diferencia real tiene que ser exactamente esta, con cuentas):

| Renglón | Cuenta | Porqué |
|---|---|---|
| `txt: Anotar un pago extra` | −1 | el rótulo del acceso sale de Hoy |
| `toca: extra \| anotar un pago extra` | −1 | el botón del acceso sale de la vista (sigue en la página, escondido; la fila lo toca) |
| `txt: Anotar` | +1 | texto nuevo del acceso |
| `toca: button \| anotar` | +1 | el acceso nuevo, copia del aprobado (mismas clases y mismo dibujo, sin `data-action`) |

## 4. Toques (`toques.js`, clics reales, 390 de día)

Datos: `datos/toques-normal.json`, `toques-largo.json`, `toques-sin-gastos.json`.

| Acción | aprobado | anotar | Cambio | Misma hoja en las dos |
|---|---|---|---|---|
| Ya pagué | 1 | 2 | **sube 1** | sí («Ya pagué») |
| Anotar un pago extra | 1 | 2 | **sube 1** | sí («Anotar un pago extra») |
| Ya lo pagué (gasto del año) | 3 | 3 | igual | sí («Riteve», con «Gastos del año» debajo en las dos) |
| Anotar a mano | 2 | 2 | igual | sí |
| Lo básico | 2 | 2 | igual | sí |
| Agregué | 2 | 2 | igual | sí («Agregué a mi ahorro») |
| Usé | 2 | 2 | igual | sí («Usé mi ahorro») |

- **Ninguna acción baja.** Dos suben (las dos que hoy están a un toque en Hoy); cinco quedan igual (el toque de la pestaña se cambia por el de «Anotar»).
- Resultados: normal 7 de 7; largo 7 de 7; sin-gastos 6 de 6 más 1 que no aplica en las dos (no está «Ver los gastos del año» en aprobado ni la fila en anotar).
- «Misma hoja» = mismo título, mismo texto entero (huella) y misma pestaña detrás. La hoja «¿Qué querés anotar?» nunca queda debajo.
- Visto fallar: `ROMPER=1` hace que la fila «Agregué» abra lo de «Usé»; `toques.js` sale con 1 e imprime «Agregué (al ahorro): la hoja de «anotar» no es la misma (Agregué a mi ahorro 57-1e071lw progress | Usé mi ahorro 42-12vbkq8 progress)» (`datos/toques-romper.txt`).

## 5. Pruebas (`medir.js`)

9 anchos × día y noche × 3 estados (normal, largo, sin-gastos) = 54 casos; en cada uno, «aprobado» y «anotar». Salida: `datos/medir.txt`, `datos/medir.json`.

| Prueba | Resultado |
|---|---|
| No se pierde nada (Hoy anotar contra Hoy aprobado = exactamente `permitido.json`) | 54 de 54 |
| Textos de la hoja ya existentes (diccionario, nombre de deuda, «›» o los dos nuevos) | 54 de 54 |
| Nada fuera, cortado ni encimado (Hoy y hoja) | 54 de 54 (y «aprobado»: 0 en sus 54) |
| Zonas de toque ≥ 44 × 44 (Hoy y hoja) | 54 de 54 |
| Errores de consola | 0 en los 108 |
| Contraste del peor píxel, capturas de «anotar» (Hoy y hoja; normal y largo, día y noche, 9 anchos) | 72 de 72 |

- Peor texto: en la hoja, la «›» 7,71:1 (#D3D6DF sobre #3B3A44, 430 de día, largo); en Hoy, «Tu próximo pago» 5,74:1, igual que en «aprobado» (no es de esta maqueta).
- Contraste no medido en «sin-gastos» (solo quita una fila de la hoja) ni en «aprobado» largo (referencia: «aprobado» normal).
- Lo que no es texto: lo nuevo no trae iconos ni cajas. El círculo del acceso es el aprobado sin cambios; su punto débil de noche (1,15:1) ya está en PASE §6.7. La línea fina entre filas es adorno y no se midió.
- Visto fallar (`FALLA=1`, 390 de día, normal; `datos/medir-falla.txt`): sale con 1 y 5 fallas: el acceso escondido vuelve («txt: Anotar un pago extra» se esperaba −1 y dio 0); filas de 30 px (7 toques de 342 × 30); la línea chica corrida (`an-s 424→748`, fuera); rótulos en #3A4356 (1,23–1,29:1); el rótulo inventado «Pagué» («texto en la hoja que no existe en la app»).

## 6. Qué habría que cambiar en la app de verdad (hallado, no arreglado)

- **Spec.** D10 (spec línea 1077, «El botón de Hoy dice lo que hace: «Anotar un pago extra»») y la tanda v7.64 (8f, punto 1 · A, Wilmer 17 oct: «la fila de plata extra de Hoy sigue diciendo «Anotar un pago extra» (D10). Sin cambio»). «anotar» deshace esa decisión: un rótulo genérico donde Wil pidió uno que dice lo que hace. También 6m.1 e (la fila de plata extra) y 6v/6be (qué es hoja y qué no: la hoja nueva no es pantalla completa). Va una sección nueva de la v8 antes del código.
- **Dos textos que mandan al acceso por su nombre** y quedarían apuntando a algo que ya no se ve en Hoy: `wi_extra_how` («Anotalo en Hoy, en «Anotar un pago extra», una vez por deuda: {parts}.», en ¿Y si…?) y `plan_split_left` («…podés anotarlos en Hoy, con «Anotar un pago extra».», en «Cuánto va a cada deuda»). Cambiarlos es texto: va a Wil. No los toqué.
- **Recorrido.** Los 4 pasos de Hoy apuntan a `#hoursCard`, la tarjeta del pago, `#untilCard` y la pestaña Deudas: ninguno al acceso. No cambia.
- **Atrás.** La hoja nueva es una hoja más (`navLevels` cuenta `sheetOpen()`); en la maqueta Atrás la cierra sin código nuevo. Si en la app la fila abre la otra hoja sin cerrar la primera (lo normal de `openSheet` con una hoja abierta es apilar), Atrás volvería a «¿Qué querés anotar?»: hay que cerrar antes, como la maqueta.
- **Pruebas que buscan el acceso o su texto en Hoy:** 44 archivos de `pruebas/` nombran «Anotar un pago extra», `extra_door`, `#extraCard` o `data-action=extra` (16 en la raíz: cazatest, cuotastest, hoytest, nametest, v710, v7104centimos, v7105test, v725test, v729test, v758test, v759test, v760test, v761rev, v764test, v7662test, ysicuotas). Ejemplos: `hoytest.py` línea 61 (orden pila < `extraCard` < cajitas), `v710.py` líneas 34–42 (toca `#extraCard [data-action=extra]`). Con «anotar», las que tocan el botón seguirían andando solo si el botón sigue en la página; las que leen su texto en Hoy fallarían.
- **Logros.** «Primer pago extra» y el de 5 cuentan pagos extra, no toques: no cambian.

## 7. No comprobado

- No comprobado en iPhone ni en Safari (`:has()` de la base, el cierre y la subida de dos hojas seguidas, el gesto de Atrás).
- El paso de una hoja a la otra: se ve bajar «¿Qué querés anotar?» y subir la siguiente (o cambiar de pestaña y subir). No lo grabé ni medí cómo se siente.
- Estado sin deudas: no capturado (no hay acceso en ninguna de las dos).
- Estado «todo el mes pagado» (sin «Ya pagué» en Hoy): no armado; por código la fila 1 no sale.
- Con el PRO encendido: no medido (la fila «Lo básico» toca el mismo botón, que con el PRO listo lleva a su tarjeta).
- En inglés: no pintado (la maqueta va en español).

## 7b. Lo que se ve en las capturas (mirado a mano, 320 y 390 de día)

- A 320 × 568 la hoja con 7 filas ocupa casi toda la pantalla y la última fila («Usé») queda en el borde de abajo: se llega deslizando la hoja. A 390 × 844 entran todas con el título.
- En Hoy, «Anotar» queda en una línea y «Ver los 3 pagos del mes» en dos; arriba los dos alineados. A 320 × 568 las dos etiquetas quedan bajo la barra de pestañas, igual en «aprobado» (viene de la base).

## 8. Dudas

- «Agregué» y «Usé» como rótulo de fila sin su bloque: aun con la línea chica, son verbos sin objeto. Los títulos de sus hojas («Agregué a mi ahorro», «Usé mi ahorro») ya existen y se leen solos; usarlos sería cambiar qué texto va en la fila: lo decide Wil.
- «Ya lo pagué» junto a «Ya pagué» en la misma lista.
- «Lo básico» no es un hecho que pasó (es un monto al mes que se ajusta); lo dejé porque el encargo lo nombra.

## 9. Archivos

`anotar.css`, `anotar.js` (la maqueta) · `comun.js` (base y estados) · `inventario.js` (§1) · `toques.js` (§4) · `medir.js`, `permitido.json`, `falla.css` (§5) · `armar.js` → `capturas/` (162: `aprobado-hoy-…`, `anotar-hoy-…`, `anotar-hoja-…`, 9 anchos, día y noche, normal · largo · sin-gastos; 0 errores de consola) · `datos/` (salidas). Las capturas para contraste quedan fuera de la carpeta de red (`$HC_SCRATCH/anotar-tmp-contraste/`).

## 10. Opinión (del agente que la armó)

Sirve más **«como está aprobado»**. Con los números: «Anotar» no baja ningún camino; sube los dos más usados («Ya pagué» y el pago extra, de 1 a 2 toques) y deja los otros cinco igual. Lo que gana es un solo lugar donde ver todo lo que se puede anotar, pero esa lista mezcla cosas de distinto peso (un pago, un gasto del año, un monto al mes) con rótulos que fuera de su bloque dicen poco («Agregué», «Usé», «Ya lo pagué» al lado de «Ya pagué»). Además deshace D10 (el botón de Hoy dice lo que hace), que Wil confirmó el 17 oct, y deja dos frases de la app apuntando a un rótulo que ya no está en Hoy. Si a Wil le gusta la idea de un solo lugar, una salida intermedia sería dejar «Anotar un pago extra» como está y probar la hoja con personas antes de cambiar el acceso; eso es otra maqueta y no la armé.
