# Reacomodo de «Revisar mi plan paso a paso» (Armá tu plan) · notas de trabajo · 14 nov 2026

Estado: EN CURSO. Nada de esto lo ha visto Wil. No hay tarjeta abierta (Wil tiene cuatro abiertas de otras áreas; el máximo es cuatro).

## Cómo es hoy (v8, medido con `hoy.js`, ejemplo «base», 440 de ancho)
Capturas en `capturas/v8-hoy-paso<n>-440-dia.png`; texto y botones de cada paso en `datos-hoy.json`.

| Pantalla | Qué trae | Alto |
|---|---|---|
| 0 «Vamos paso a paso» | dibujo, «4 pasos, unos 5 minutos», «Tené a mano tu estado de cuenta», «Empezar», «Ahora no» | 956 |
| 1 «Deuda 4» | cajita «Ya anotaste» con las 3 deudas y «Quitar»; debajo, el formulario VACÍO de una deuda nueva (7 campos) | 1372 |
| 2 «¿Cuánto más podés pagar cada mes?» | «Tus pagos ₡435,500», campo, «Nada por ahora», frase de cuánto antes terminás | 956 |
| 3 «¿Cuánto apartás al mes para tu ahorro de emergencia?» | campo, cajita «Te quedan ₡41,292» | 956 |
| 4 «Tu plan empieza por Tarjeta» | un botón «Por Tarjeta» y «¿Cuál me conviene?»; el resto vacío | 956 |
| 5 «Así arrancás» | dos cajitas, recibo con «Cambiar» en «Lo de más», lista «Este mes» (cada fila abre su deuda y vuelve), «Ahorro al mes», «Empezar mi plan» | 1068 |

## Lo que veo mal para quien REVISA (no para quien arma por primera vez)
1. Son 6 pantallas para ver algo que ya existe. La que resume todo es la última.
2. La pantalla 1 abre con el formulario vacío de «Deuda 4». Quien revisa no viene a agregar una deuda; sus deudas quedan en una cajita chica arriba.
3. La pantalla 0 le pide el estado de cuenta y 5 minutos a quien solo quiere ver su plan.
4. La pantalla 4 es un solo botón.

## Lo que la app YA sabe hacer (no hay que inventarlo)
- Desde el paso 5, tocar una deuda abre el paso 1 con esa deuda y vuelve al 5 (`wiz-edit5`, `wiz.ret=5`, `wizRet()`).
- «Cambiar» de «Lo de más» edita en el mismo lugar (`wiz-more5`, `wizMore5`).
- `wiz-to-pay` va al paso 2 y vuelve al 5.
- Falta en el paso 5: cambiar el ahorro (hoy dice «Podés cambiarlo en Deudas.»), cambiar el orden (paso 4) y agregar una deuda.

## Dos propuestas (por construir)
- **Ordenada · «Tus deudas primero»** (`data-reac="deudas-primero"`): los mismos pasos. En el paso 1, al revisar, las deudas van en filas grandes (tocar = editar) y el formulario vacío queda detrás de un botón para agregar otra. Buscar la frase en el diccionario antes de proponer una nueva.
- **Arriesgada · «El plan primero»** (`data-reac="plan-primero"`): «Revisar mi plan paso a paso» abre en el resumen (paso 5). Cada parte se cambia desde ahí y vuelve ahí. Los pasos 0 a 4 solo salen si se tocan. Hay que decir con claridad que cambia el recorrido (no solo el acomodo) y medir: atrás, recargar, plan que no termina, sin deudas, solo cuotas, elección de camino (paso 4), «¿A qué deuda fue?» (`wizAsk`).

## Reglas de siempre
Antes y después en UNA imagen, nombres completos, página con video si hay movimiento, prueba que pueda fallar, una pasada de `revisor-entrega`, decir qué no se revisó. Lección del 14 nov: nada se recomienda sin que alguien más lo lea sin explicación.

## Avance (14 nov, hacia 06:20Z)
- Hechas las dos propuestas en `reac.js` y `reac.css`. Capturas con `ver.js` (PROP, W, TH); «antes» con `hoy.js`. Las capturas van sin marca («Préstamo personal»).
- Decisiones de la maqueta: las dos propuestas solo actúan al REVISAR (`S.planDone === true` y al menos una deuda anotada). La primera vez, Armá tu plan queda como hoy.
- «Tus deudas primero»: el título del paso 1 pasa de «Deuda 4» a «Tus deudas» (frase que ya existe); sale «Ya anotaste:»; «Ya anoté todas» pasa a ser el botón lleno; «+ Agregar una deuda» abre el formulario de hoy.
- «El plan primero»: no pasa por «Vamos paso a paso» (se pierden de vista «Tené a mano tu estado de cuenta» y «Si salís antes, no se cambia nada»); «‹ Atrás» del resumen sale sin guardar; «Cambiar» nuevo en «Empezás por» (solo si hay elección) y en «Ahorro al mes»; sale «Podés cambiarlo en Deudas.»; «+ Agregar una deuda» debajo de «Este mes». El botón sigue diciendo «Empezar mi plan» y el de Deudas «Revisar mi plan paso a paso»: cambiarlos sería texto nuevo.
- En la maqueta el atrás del teléfono (historial) NO está cambiado: solo el botón «‹ Atrás». Decirlo en la página.
- Prueba `probar.js` (compara con la v8 sin capa; FALLA=1..5). Corrida corta en verde. Corrida completa y sabotajes: `probar-salida.log`, `probar-falla1..5.log` (tanda en `$HC_SCRATCH/reac-rv/tanda.sh`).
- Página: `../pagina-revisar/` (`grabar.js` listo para el video de «El plan primero»; faltan `imagenes.sh`, `armar.sh`, `revisar.json`).
- Falta: leer la corrida completa, recapturar sin marca, video, imágenes, página, UNA pasada de `revisor-entrega`, publicar, y tarjeta cuando Wil conteste alguna de las cuatro abiertas.

## Cambios al mirar las imágenes (14 nov, hacia 06:40Z)
- «Tus deudas primero»: el título ya no es «Tus deudas» (repetía el renglón de arriba, «Paso 1 de 4 · Tus deudas»). Ahora es «3 deudas» (`wz5_k_debts` / `wz5_k_debt_one`, frases del resumen).
- «El plan primero»: «Cambiar» de «Empezás por» salía con un solo camino y abría una pantalla de un solo botón. Ahora sale solo si el paso 4 trae dos botones. La maqueta se lo pregunta a la app pintando el paso 4 y volviendo al 5 en el mismo instante (`dosCaminos`); al construirlo de verdad no hace falta.
- Estado nuevo en la prueba y en `ver.js`: `dos` = `loadDemo('split')` («Dos caminos distintos», ejemplo de la app, sin marcas). Capturas con `SUF=dos-`.
- `probar.js`: 23 reglas y sabotajes FALLA=1..7. Correrlo con ruta completa desde `/home/user` (con `cd` a la carpeta compartida, node falló con `uv_cwd` y todas las corridas salieron 1 sin probar nada).
- La imagen de seis pantallas no se leía a 440: quedó en dos de tres (`r-hoy-a.png`, `r-hoy-b.png`).
- Riesgo que va en la página: en «El plan primero», «‹ Atrás» sale sin guardar; un cambio hecho con «Cambiar» se pierde sin aviso si no se toca «Empezar mi plan».
- «El plan primero»: con un cambio sin guardar, «‹ Atrás» del resumen pregunta «¿Salir sin guardar?» (`ask(t('set_leave_q'), t('set_leave'), false, t('set_stay'))`, la pregunta de Ajustes; sin texto nuevo; es comportamiento nuevo y lo decide Wil). Compara `[wiz.debts, wiz.budget, wiz.fund, wiz.method]` con cómo estaba al abrir el resumen.
- (Cerrado a las 07:00Z) El hueco de «Lo de más» con el campo abierto: `salir` ya llama `wizMore5(true,false)` antes de comparar.
- Video de 22 s (termina con la pregunta y «Seguir aquí»).

## Después de la pasada de `revisor-entrega` (14 nov, 06:55Z a 07:20Z)
Seis cambios pedidos y hechos:
1. La página dice qué hace el gesto de atrás del teléfono (sigue como hoy: desde el plan va a la pregunta del ahorro; no sale). No está cambiado ni probado.
2. La marca `_rvP` ya no queda en el borrador (`dosCaminos` la borra antes del segundo `render()`).
3. «¿Salir sin guardar?» se prueba con cuatro cambios: ahorro con «Volver a tu plan», ahorro con «‹ Atrás», «Lo de más» con el campo abierto, y una deuda editada.
4. En la pregunta del ahorro el botón dice «Volver a tu plan» (`wz_back_plan`), no «Siguiente».
5. «‹ Atrás» en la pregunta del ahorro guarda lo escrito, como hace hoy `wizBack`.
6. El botón de abajo dice lo que hace: «Listo» (`tour_done`) sin cambios y «Guardar cambios» (`wz_save_edit`) con cambios. Sin ahorro, la fila «Ahorro al mes» sale en ₡0 con su «Cambiar».

Prueba `probar.js`: 32 reglas, seis casos (base, sin-ahorro, largo, negativo, una, dos), anchos 440, 390 y 320, solo de día. Sabotajes FALLA=1..8: los ocho fallan en su regla (`probar-falla1..8.log`, 07:06Z a 07:17Z). Corrida completa: `probar-salida.log`.

Hallazgo en la v8 de hoy (no es de la maqueta): con ahorro en 0, el resumen dice «Podés cambiarlo en Deudas.» sin la fila a la que se refiere.

Encargos nuevos (07:20Z): `../reacomodo-hoy/ENCARGO.md` y `../reacomodo-progreso/ENCARGO.md`, un agente cada uno (Wil 07:16Z: «Usa todo el esfuerzo necesario», «Lanza agentes»).

## Publicado (14 nov 07:35Z)
- Corrida completa: 32 reglas en verde, 0 errores de consola (`probar-salida.log`, 07:29Z).
- Página: https://claude.ai/artifact/CcJKF5G17xk3UNo2vaKSzR (`../pagina-revisar/`; copia para publicar en `$HC_SCRATCH/reac/pub-rev/`). No está vigilada (tope de 10).
- Tarjeta abierta: cmsg_0133ZathTTJuAGqCPyYETvPG1u36QoVH2bmGzP9g6GfSq8 («El plan primero» recomendada, «Tus deudas primero», «Dejar como está»).
- Segunda revisión corriendo (workflow `wf_3ed1e452-f34`: reglas, lector sin contexto y prueba adversarial del recorrido, cada una con su verificador). Lo que salga se arregla y se le dice a Wil.
- Nota de la directora (07:31Z): «Podés cambiarlo en Deudas.» habla de todo el plan, no del ahorro (spec 65-Q11); no es un error de la v8. El constructor propone volver a «Podés cambiar todo esto en Deudas.» (texto nuevo): va como pregunta a Wil, con imagen, en la tanda de Ajustes y el recorrido.
- Wil, 14 nov 07:31Z y 07:32Z (chat del proyecto): «quita cualquier limite de agents», «ni limite de preguntas».

## Corrección tras la segunda revisión (14 nov, 08:00Z a 09:52Z)
Encargo: `ENCARGO-CORRECCION.md`, más un mensaje del hilo con siete hallazgos confirmados (workflow `wf_3ed1e452-f34`, los seis «verificar» leídos). Nada publicado, nada escrito a Wil, sin commits. Respaldo de lo anterior: `$HC_SCRATCH/resp-revisar-0800/`.

### Capa (`reac.js`, solo `plan-primero`; `reac.css` no cambió)
1. Historial. Antes: la app contaba `1 + wiz.step`; el resumen quedaba 6 niveles adentro y el gesto de atrás pasaba por los pasos 4, 3, 2, 1, 0 sin preguntar. Ahora (`window.navLevels` y `window.navBackOne` envueltos): el resumen es UN nivel; lo que se abre desde él, uno más; el gesto en el resumen llama `salir` (sale; con un cambio pregunta y devuelve `false` para cortar el ciclo de `popstate`); en el ahorro y en elegir camino llama `alResumen`; la consulta `dosCaminos` no deja entradas. La primera vez (sin `_rv0`) cuenta como hoy. Al final del archivo, `navSync()` si la capa entra con el resumen ya abierto (recarga).
2. `foto()`. Antes: comparaba los objetos enteros y `onb:false`, `aprUnknown:false` contaban como cambio. Ahora: un campo ausente vale lo mismo que `false`, `null`, `undefined` o `''` (`limpio`), con las llaves ordenadas. Cuenta también `wiz.preTo` («¿A qué deuda fue?»).
3. Formulario de una deuda abierto desde el resumen al revisar: el botón dice «Volver a tu plan» (`wz_back_plan`), no «Guardar cambios». «Cancelar» igual. La primera vez no se toca.
4. «Seguir aquí» vuelve a dibujar el resumen (antes, con «Lo de más» abierto, quedaba trabado sin «Guardar cambios»).
5. «¿A qué deuda fue?»: la respuesta cuenta como cambio y «+ Agregar una deuda» no se cuelga en esa pantalla.
6. Plan que no termina o todas las deudas en cero: la capa pregunta a la app si el resumen va a traer «Empezar mi plan» (o «¿A qué deuda fue?»); si no, no actúa (`_rvX`) y queda el recorrido de hoy.
7. Lo que se abre desde el resumen no muestra «Paso N de 4 · …» (clase `rv-fuera`). Sin texto en su lugar. Es cambio visible: lo tiene que ver Wil.
8. `salir` empieza con `if (!wiz) return;` (dos `click()` seguidos ya no dan TypeError).
9. Elegir camino abre con el camino del borrador (`wiz.pick = wiz.method`), no con el guardado.
10. Si agregar una deuda hace aparecer la elección de camino (ejemplo `una`), «‹ Atrás» y el gesto vuelven al resumen. Antes iban al paso anterior de hoy. Comportamiento nuevo: decirlo al hilo.

### Prueba (`probar.js`, `tanda.sh`, `h.js`)
- `h.js` propio: puertos 8191 (v8) y 8192 (a114). Los de `../reacomodo-tu-plata/h.js` (8141, 8142) son de otra carpeta.
- 61 reglas con nombre; corren 60 («sin plan hecho, la capa no cambia nada» no corre porque los seis ejemplos tienen plan). 27 reglas nuevas. `G0` y `GV8` ahora se usan (regla «sin cambios, «Listo» deja guardado lo mismo que «Empezar mi plan» de la v8»).
- Casos: seis ejemplos por tres anchos, más «la primera vez» y «raros» (no termina, en cero, «¿A qué deuda fue?») por ancho: 24. Bloques: `deudas`, `plan`, `corr`, `primera`, `raros`. `CARGAS` limita cuántas páginas cargan a la vez (la app pesa 5 MB; con 28 a la vez daba Timeout).
- Corrida completa: `probar-salida.log`, 09:42:59Z a 09:48:55Z: 60 de 60 reglas en verde, 0 errores de consola. (Una corrida anterior, 08:33Z a 08:39Z, dio las mismas 60 líneas.)
- Sabotajes: 36 (`FALLA=1..36`), cada uno con todos los ejemplos de su bloque a 440 y 320: `probar-falla1.log` a `probar-falla36.log`, 08:39Z a 09:42Z. Los 36 hicieron fallar su regla. El 2 se corrió de nuevo a las 09:41Z: su ancla había quedado vieja y la primera vez no corrió. En el 10 y el 21 además se cae «la prueba corre entera» (efecto del mismo sabotaje). En el 34 salen 24 errores de consola: son el TypeError que busca.
- `tanda.sh` corre todo (`SOLO_SAB=1` salta la corrida completa; `DESDE=n` empieza en el sabotaje n). Tarda unos 70 minutos con la máquina cargada.
- Lección: estos archivos traen líneas largas; un `//` metido a media línea se come el resto. Usar `/* */`.

### Página (`../pagina-revisar/`)
- `revisar.json`: dos secciones nuevas arriba («Qué cambió desde que la viste», con `r-volver.png`; «Otros arreglos de la segunda revisión», con `r-paso.png`); el punto del gesto dice lo que hace ahora y que la versión que Wil vio estaba mal; a dónde llevan «Listo» y «Guardar cambios»; 8 frases en 10 lugares (antes decía 5); la pregunta es la de Ajustes y el botón lleno es «Salir»; la única señal de que falta guardar es el botón; recargar «probado en Chromium, no comprobado en iPhone»; líneas de la prueba y de la revisión.
- `imagenes.sh`: dos imágenes nuevas (`r-volver.png`, `r-paso.png`). Todas las `r-*.png` rehechas con capturas nuevas (`ver.js` con `hasTouch` y `tap()`: la pregunta ya no trae el borde negro en «Seguir aquí»).
- `grabar.js`: baja en el formulario de la deuda hasta «Volver a tu plan» y «Cancelar». Video nuevo: `video/plan-primero.mp4`, 23,2 s, 1 305 449 bytes; cuadros `video/cuadro-1.00.jpg` a `cuadro-23.00.jpg` mirados.
- `armar.sh`: solo cambió el texto que describe el video.
- Página armada y mirada a 440: `reacomodo-de-revisar-mi-plan.html` (09:49Z). Copia lista para publicar: `$HC_SCRATCH/rev-corr/pub/` (el html y `video/plan-primero.mp4`). `$HC_SCRATCH/reac/pub-rev/` sigue con la versión vieja.

### No se hizo, a propósito
- Borrador en pausa hecho antes de la capa: «El plan primero» no actúa y sale el recorrido de hoy. Solo pasa en pruebas. Al construirlo, que revisar no dependa de una marca en el borrador.
- Pago guardado por debajo de los pagos: el resumen muestra «Al mes» con el monto subido y el botón dice «Listo»; «Listo» no guarda ese monto. El arreglo propuesto (tomar la foto antes de saltar al resumen) no se aplicó: es pregunta para Wil.
- «+ Agregar una deuda» queda entre la lista y los dos renglones «… queda en cero …» y «… pasan a …». «Cambiar» de «Empezás por» y el del ahorro no quedan alineados. Sin tocar.
- De noche: solo mirado. iPhone, Safari y lector de pantalla: no comprobados.

### Preguntas para Wil (ninguna contestada)
1. ¿Se quita el renglón «Paso N de 4 · …» en lo que se abre desde el plan?
2. En «¿Salir sin guardar?», ¿cuál botón va lleno? Hoy es «Salir», como en Ajustes.
3. ¿Hace falta otra señal de que falta guardar, además del botón? Sería texto o dibujo nuevo.
4. Con «Lo de más» abierto, ¿«Listo» guarda de una vez, como hoy «Empezar mi plan», o pregunta?
5. Con el pago guardado por debajo de los pagos, ¿el plan abre con «Guardar cambios»?
6. Cuando agregar una deuda hace aparecer la elección de camino, ¿«‹ Atrás» vuelve al plan?
7. Texto de la app de hoy que un lector leyó de dos maneras: «Lo de más», «pagado el 6», «Tus pagos» junto a «Al mes», «Ahorro al mes ₡0».
