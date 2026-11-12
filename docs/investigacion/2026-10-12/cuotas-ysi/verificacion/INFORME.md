# Verificación independiente: ¿Y si…? y los pagos extra a compras a cuotas

Revisa `scratchpad/cuotas-ysi/INFORME.md` (otro agente). Solo informa: no cambié archivos del repo.
App leída y probada: `origin/proto/v760` en `de7990f` (el informe dice `12c5d36`; entre los dos solo cambian comentarios de `index.html` después de la línea 2157, así que las líneas de abajo valen para los dos).
Marco cada dato: **[app]** = lo vi en la app con mi propio guion; **[código]** = solo lo leí; **[spec]** = lo leí en el spec.
Chromium 1194, 390 px, reloj fijo sábado 3 oct 2026 10:00 (-06:00), ES y EN, cero errores de consola en todas las corridas.

## Veredicto: se sostiene con correcciones

Lo central es cierto y lo reproduje: ¿Y si… dice «El mes en que terminás todo no cambia» y, si la persona anota lo que la misma hoja le dice, el plan baja de 3 a 2 meses.
Tres correcciones al diagnóstico, una de ellas importante:

1. **No es un hueco del spec: es un choque dentro del spec.** El spec sí dice qué pasa con un pago de una vez (ver punto 1 abajo).
2. **Es una regresión de v7.59, comprobada.** En v7.58 el mismo caso daba 3 → 2 en ¿Y si… y 3 → 2 al anotar. El informe dijo que no podía confirmarlo con git; lo confirmé corriendo las dos versiones.
3. La opción 1 es coherente con el spec, pero deja tres cosas sin decidir (punto 4).

## Números que vi [app]

Caso del pedido: Ropa ₡60,000 / cuota ₡20,000, Tele ₡100,000 / cuota ₡50,000, pago al mes ₡70,000, sin intereses.

| Paso | Lo que vi |
|---|---|
| Plan de hoy, `plan()` | 3 meses (Tele 2, Ropa 3) |
| ¿Y si… con ₡65,000, frase en pantalla | «Con ₡40,000, Ropa queda pagada. Los otros ₡25,000 van a Tele. Pagás ₡0 menos de intereses. **El mes en que terminás todo no cambia.** … ₡40,000 a Ropa y ₡25,000 a Tele.» |
| ¿Y si… con ₡65,000, motor (`simulate` con `oneTime`) | **3 meses** |
| Anoto con los botones de Hoy («Anotar un pago extra»): ₡40,000 a Ropa y ₡25,000 a Tele | saldos Ropa ₡20,000 (falta 1), Tele ₡75,000 (faltan 2) |
| Plan después de anotar | **2 meses** (Ropa 1, Tele 2) |
| Hoy después de anotar | «Ropa: última cuota este mes. Desde noviembre te quedan ₡20,000 más al mes.» |
| Deudas | «La próxima termina en noviembre» pasa a «octubre» |
| ¿Y si… otra vez, mismo monto, después de anotar | «Con ₡25,000 quedan pagadas todas tus deudas. Los otros ₡40,000 son tuyos…» |

- Las partes que anoté las **leí de la pantalla** (no las inventé): mi guion extrae «₡X a Nombre» del texto de la hoja.
- Cuenta a mano, sin la app: antes ceil(60/20)=3 y ceil(100/50)=2, o sea 3 meses. Después ceil(20/20)=1 y ceil(75/50)=2, o sea 2 meses. Coincide.
- Los días de cobro no cambian nada: 1 y 2, 28 y 29, 20 y 5, 3 y 3 dan lo mismo (3 → 3 en ¿Y si…, 3 → 2 al anotar).
- En inglés: «The month you finish everything stays the same.» y 3 → 2. Igual.
- Con ₡40,000: «Con ₡40,000, Ropa queda pagada. Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.»; anotado: 3 → 2.
- Con ₡30,000: «Pagás ₡0 menos de intereses. El mes en que terminás todo no cambia.» (no dice adónde va). Si lo anoto en Ropa (la que Hoy sugiere): 3 → 2. O sea, esa frase también es falsa en la realidad aunque no se contradiga dentro de la hoja.

Otros casos (todos con mi guion, partes leídas de la hoja):

| Caso | ¿Y si… dice / motor | Plan al anotar |
|---|---|---|
| Tres cuotas (Celular ₡360,000 / ₡40,000), pago ₡110,000, ₡300,000 | «…no cambia», motor 9 | 9 → **4** |
| Tarjeta ₡100,000 al 36 % + Ropa + Tele, pago ₡100,000, ₡100,000 | «…₡3,546 menos… no cambia», motor 3 | 3 → **2** |
| **Control, sin cuotas:** Tarjeta 36 % + Préstamo 20 %, pago ₡60,000, ₡50,000 a la tarjeta | «Terminás 1 mes antes», motor 7 | 8 → **7** (coincide) |

El control importa: el guion **puede fallar** y no falla cuando no hay cuotas. Con v7.58 tampoco falla (abajo).

### Cuándo apareció [app]

Mismo guion contra `origin/proto/v758` (`15b76bc`) y `origin/proto/v759` (`46f5f1d`):

| Versión | Caso A, ₡65,000: frase | Motor | Al anotar |
|---|---|---|---|
| v7.58 | «…Terminás 1 mes antes y pagás ₡0 menos de intereses.» | 2 | 3 → 2 |
| v7.59 | «…El mes en que terminás todo no cambia.» | 3 | 3 → 2 |
| v7.60 | igual que v7.59 | 3 | 3 → 2 |

En v7.58 también cuadran las tres cuotas (motor 2, plan 5 → 2) y la tarjeta con cuotas (motor 2, plan 3 → 2).
La única diferencia de motor entre v7.58 y v7.60 en esa línea es `const order=rank(ds,method)` contra `const order=rank(ds,method).filter(i=>ds[i].type!=='cuotas')` [código, `diff` de las dos líneas].
**Esa línea es P2 b.** El filtro se aplicó también al pago de una vez, y ¿Y si… dejó de cuadrar con anotarlo.

## 1. Qué dice el spec [spec: `docs/HOMECOMING-v7-SPEC.md`]

- **P2 b** (l. 1004 y l. 1026, punto 8): «lo de más nunca va a una compra a cuotas; si solo quedan compras a cuotas, lo de más queda libre». La pregunta que se le hizo a Wilmer (`docs/investigacion/2026-10-03/lista-6l/para-wilmer.md`, pregunta 2) habla del reparto de cada mes y de que «Todo dice 9 y cuadra». No menciona pagos de una vez.
- **Regla 1 de v7.59** (l. 1207): «`simulate` hace `rank(...)` sin las compras a cuotas para repartir lo de más y para la meta del mes». Tampoco distingue el pago de una vez.
- **Pero el spec sí cubre el pago de una vez, por otro lado:**
  - l. 333 (6e8, punto 12, ¿Y si… con plata de una sola vez): «el motor ya pasaba lo que sobra a la siguiente deuda» y la frase con «Terminás {months} antes».
  - l. 349: «Así, anotar lo que dice con «Me cayó plata extra» la deja en cero.»
  - l. 2014: «Todo el monto baja el saldo.» Sin excepción para cuotas.
  - l. 1030 (6l S, punto 9): en una compra a cuotas, pasarse del saldo manda al aviso de «Me cayó plata extra». O sea, el spec da por hecho que se anota un pago extra a una cuota.
  - Regla 10 de CLAUDE.md: la matemática cuadra en todas las pantallas.
- **Conclusión:** no falta una regla; hay dos que chocan. P2 b (leída como «toda plata después de los mínimos») contra 6e8 y l. 2014. Nadie decidió cuál gana para el pago de una vez. El informe dice «hueco»; es más exacto decir «P2 b se extendió al pago de una vez sin que lo decidiera nadie».
- Una pista de que el constructor lo vio: `pruebas/v760b.py`, `hojas_sin_primero`, dice que «Esa plata va a Ropa» «NO se mira: el spec no dice si se queda; es una decisión del constructor».

## 2. Afirmaciones del informe contra el código

Los números del informe mezclan dos conteos. Las l. 1487–1492, 1510 y 2201 son del archivo real. Las l. 2712, 2716, 2718 y 2720 son del conteo sin la línea `const WEBP=` (línea 505). En el archivo real son 2713, 2717, 2719 y 2721. Todas caen a ±1. Dejo las del archivo real (entre paréntesis, las de `grep -v`).

| Afirmación | Veredicto | Prueba |
|---|---|---|
| `simulate` mete el pago de una vez en la bolsa del mes, l. 1487 | **bien** | l. 1487 (1486): `let pot=cents(budget+(month===1?(opts.oneTime\|\|0):0)+carry)` |
| Solo un saldo negativo pasa al mes siguiente, l. 1488; lo que sobra se pierde | **bien** | l. 1487 termina en `carry=0`; l. 1488 (1487): `if(pot<0){carry=pot;pot=0;}`. No hay otra asignación de `carry`. Motor medido: 65,000 de más en solo cuotas, 3 → 3 |
| P2 b saca las cuotas del reparto, l. 1491 | **bien** | l. 1491 (1490): `.filter(i=>ds[i].type!=='cuotas')`; l. 1492 recorre solo `order` |
| `extraConfirm` baja el saldo, l. 2201–2202 | **bien** | l. 2201: `S.payments.push({…extra:true})` y `d.balance=cents(Math.max(0,d.balance-pr))`. Saldos medidos: Ropa 60,000 → 20,000, Tele 100,000 → 75,000 |
| Las cuotas que faltan salen del saldo, `cuoLeft`, l. 1510 | **bien** | l. 1510: `Math.ceil(d.balance/d.min-1e-9)`; hoja «Tus cuotas»: «faltan 3» → «falta 1» |
| ¿Y si… arma «queda pagada / van a» recorriendo `rank`, l. ~2716 | **bien** | l. 2717 (2716): `for(const i of rank(S.debts,S.method))`; `rank` incluye las cuotas |
| «No cambia» sale de `simulate`, l. ~2712 | **bien** | l. 2713 (2712): `simulate(S.debts,S.budget,S.method,{oneTime:v})`, `dm=P.months-R.months` |
| `mathcheck.py` no tiene ningún pago extra positivo | **bien** | `one_time` solo es negativo (`sorpresa`, l. 87) o 0 (l. 90, 97, 104); los casos de cuotas se corren sin él. Corrí `mathcheck.py`: salida 0 y `mismatches: 0` (240), `cuotas_mismatches: 0` (168). Su propio `sim`, que corrí aparte con mi caso: `oneTime=65000` da 3 meses y los saldos anotados dan 2. Comparte el supuesto con el motor, por eso no lo ve |
| `v760b.py` prueba ¿Y si… con ₡30,000 y ₡300,000 y se salta la rama «van a» | **bien** | `hojas_sin_primero` usa `('extra','30000')` y `('extra',None)`, que es ₡300,000 por defecto. «Van a» sale entre ₡40,001 y ₡89,999 en ese caso |
| Caso del pedido: ¿Y si… 3 → 3; anotado 3 → 2 | **bien** | tabla de arriba |
| `extra_tip` dice «Tu plan sugiere Ropa: con esa terminás antes.» con la meta del motor en `null` | **bien** | [app] hoja de Hoy: hint «Tu plan sugiere Ropa…», Ropa seleccionada; `targetDebt()` = Ropa, meta del motor = `null` (cae a `rank`) |

No reproduje la tabla de frases de la sección 4 salvo `extra_tip`: `tip04`, `tip42`, `ct_today4_b`, `agui_plan` y `cmp_cuo_none` quedan como [leídas en el informe].

## 3. Diagnóstico

El informe dice: «texto falso + hueco del spec; `simulate` cumple el spec».

- **Texto falso: se sostiene.** [app] ¿Y si… dice «Ropa queda pagada» y «no cambia» en la misma hoja, y la hoja da la instrucción que lo desmiente.
- **Hueco del spec: se sostiene a medias.** No falta una regla, chocan dos (punto 1). Y no es viejo: lo causó el commit de P2 b en v7.59 (comprobado con v7.58). Por eso ninguna prueba de v7.59 lo vio: `mathcheck.py` nunca corre un pago extra positivo y `v760b.py` usó montos que se saltan la rama «van a». Nadie comparó lo que dice ¿Y si… con lo que pasa al anotarlo.
- **`simulate` cumple el spec: se sostiene solo a la letra de P2 b.** Con 6e8 (l. 349) y la regla 10, `simulate` no cumple: ¿Y si… no cuadra con anotarlo.
- **Por qué mathcheck lo deja pasar:** su `sim` copia la misma regla (`order=rank_x(ds,method)`, l. 52). No hay ningún caso que compare «lo que dice ¿Y si…» con «lo que pasa al anotarlo».

## 4. La opción 1 (un pago de una vez sí va a las cuotas; P2 b solo para lo de más de cada mes)

**Coherente con:** 6e8 (l. 333, 349), l. 2014, 6l S 9 (l. 1030) y la regla 10. «Faltan N» sigue cuadrando, porque sale del saldo (`cuoLeft`). No toca el plan mensual: `plan()` no se mueve. Es la que haría que ¿Y si… vuelva a decir lo que decía v7.58.
- Solo hay dos llamadas a `oneTime` en la app (l. 2713, positivo, y l. 2731, el gasto sorpresa, negativo). Cambiar el caso positivo solo afecta a ¿Y si… «Pongo un pago extra». No afecta a nada más.

**No rompe ninguna regla de CLAUDE.md** si va en este orden: spec primero (regla 1), motor y `mathcheck.py` en el mismo commit (regla 10), sin texto nuevo (regla 7). Pero hay cuatro cosas que el informe no cierra y Wilmer debe ver:

1. **Revierte la premisa de la decisión del 8 oct (cierre de v7.60, punto 1).** Esa regla manda esconder, con solo cuotas, toda frase que diga que la plata «pasa a otra» compra a cuotas, porque «el motor no le manda nada a ninguna». Con la opción 1 el motor sí le manda el pago de una vez, y «Los otros ₡25,000 van a Tele» vuelve a ser cierto. Es un cambio de lo decidido, aunque sea para el pago de una vez.
2. **El orden.** El informe dice «después de las deudas que reciben lo de más». La regla Q (comentario sobre `rank`, l. 1460–1461) pone «Faltan de anotar» de última, después de las cuotas. `rank` (que usa ¿Y si…) también. Si se lee la opción 1 al pie de la letra, el pago de una vez llegaría a «Faltan de anotar» antes que a una cuota. Hay que decir el orden en el spec: deudas por el método, cuotas, «Faltan de anotar».
3. **Qué plata va primero a las deudas con interés: lo de más del mes o el pago de una vez.** Si compiten, el resultado cambia. ¿Y si… ya usa «lo del mes primero» (`nd` = lo que falta menos lo que el plan le da este mes). El motor tendría que hacer lo mismo y el spec decirlo. Probé la lógica a mano, no la implementé.
4. **Lo que no se puede saber desde aquí: cómo aplica una tienda tica un pago adelantado.** La app, al anotar, supone que baja el saldo y salen menos cuotas (o una última más chica). El informe lo admite en «Cómo llegué aquí». Con la opción 1 ¿Y si… hereda ese supuesto en vez de decir «la plata no hace nada». Wilmer debería oírlo así: es un supuesto sin comprobar.

Sobre el «detalle para quien construya» (préstamo al 0 % con cuotas): lo probé [app] con Préstamo 0 % ₡300,000 / ₡20,000 + Ropa, pago ₡40,000, ₡100,000. ¿Y si… dice «Ropa queda pagada, los otros ₡60,000 van a Préstamo», aunque el motor manda todo al préstamo. Los meses coinciden (9 → 7 en los dos), así que **no es un fallo visible en ese caso**: el riesgo existe pero no lo reproduje como error. Con «Faltan de anotar» + cuota pasa algo parecido: la hoja reparte ₡40,000 y ₡40,000; el motor manda ₡80,000 a «Faltan de anotar». Meses iguales (4 → 3) e intereses casi iguales (₡2,819 contra ₡2,785).

**Opción 3 (esconder lo que no cuadra), una observación:** en el caso ₡30,000 la parte que falla es `nx`, no `clr` (`clr` queda vacío). Si se arregla mirando solo `clr`, ese caso se escapa. Cualquier arreglo por texto tiene que mirar los dos.

## 5. Hallazgos «fuera del alcance»

### a) Intereses de ¿Y si… contra los de anotarlo: **confirmado, con matices**

| Caso | ¿Y si… dice | Al anotar |
|---|---|---|
| Tarjeta ₡100,000 al 36 % + Ropa + Tele, pago ₡100,000, ₡100,000 | «₡3,546 menos» | plan ₡6,545.70 → ₡810: **₡5,736 menos** |
| Control **sin cuotas**: Tarjeta 36 % + Préstamo 20 %, ₡50,000 a la tarjeta | «₡6,462 menos» | **₡8,140 menos** |
| Tarjeta sola ₡100,000 al 36 %, pago ₡30,000, ₡73,000 | la hoja **no imprime** el ahorro («Con ₡73,000 quedan pagadas todas tus deudas.») | motor `oneTime`: ₡3,000; plan anotado: ₡810 |

- El ₡3,000 contra ₡810 del informe es cierto en los números del motor, pero **no se ve en pantalla** con una tarjeta sola. Lo que se ve es el segundo y el tercer caso.
- **Pasa sin cuotas** (control) y **viene de antes**: v7.58 muestra el mismo «₡3,546» en el caso de la tarjeta con cuotas [app].
- Causa [código + cuenta a mano]: el motor cobra el interés del mes sobre el saldo entero y después aplica el pago de una vez (l. 1486 antes de la 1487); al anotar, el saldo baja antes de que corra el mes. La diferencia, ₡2,190 en el primer caso, es un mes de interés sobre lo adelantado (₡73,000 × 3 %).
- Si es error depende del modelo: el spec define «lo que necesita cada deuda» con los intereses del mes (l. 349), o sea, la plata llega con el pago. Pero la hoja dice «anotala en Hoy». Las dos cosas son consistentes por separado y no entre sí. Subestima el ahorro, no lo promete de más. Lo decide Wilmer (regla 10). **No va en este arreglo.**

### b) `Intl.ListFormat` en vez de `list_and`: **confirmado**

- [código] l. 2719 y 2721 (2718 y 2720) usan `new Intl.ListFormat(...)`. Son los dos únicos usos de la app. Las demás frases ya usan `andList`/`list_and` (l. 1518; el commit `15b76bc` lo arregló en Hoy).
- [spec] «Reglas que salieron al construir v7.58», regla 2 (l. 1260): «los nombres de deudas se juntan con la clave `list_and` del diccionario, no con `Intl.ListFormat` (cambia con el navegador y no existe en Safari viejo)».
- [app] EN, tres deudas: «₡40,000 to Ropa, ₡50,000 to Tele, **and** ₡210,000 to Celular» (coma antes de «and»). `list_and` da «A, B and C».
- [app] ES, con una deuda llamada «Internet»: «quedan pagadas Ropa **e** Internet». `list_and` da «Ropa y Internet».
- [app, simulado quitando `Intl.ListFormat` con un script de inicio] sale «quedan pagadas Ropa, Tele» y «₡40,000 a Ropa, ₡50,000 a Tele, ₡210,000 a Celular», sin «y» ni «and» (el `catch` hace `join(', ')`). Es una simulación en Chromium, **no es Safari real**.
- Es un arreglo sin decisión: la regla ya está en el spec.

## Lo que no pude revisar

- iPhone y Safari reales, y el visor de claude.ai. Solo Chromium 1194 con reloj de Playwright. Ni siquiera WebKit de escritorio.
- Cómo aplica una tienda tica un pago adelantado. No hay forma de saberlo aquí; la app lo supone al anotar.
- La tabla de frases de la sección 4 del informe, salvo `extra_tip` (tip04, tip42, ct_today4_b, agui_plan, cmp_cuo_none: solo leídos).
- H1–H7 del adversario y los informes p3, p4, p5 y p7 de la tanda 2 (el informe tampoco los encontró).
- Los guiones y salidas del informe: no los corrí; usé guiones míos.
- Una implementación de la opción 1: solo la leí y la razoné.
- Qué pasa en el spec de la rama de trabajo si cambió después de `bd5d4c7` (leí `HEAD` de `claude/dreamy-faraday-wt46rh`, que seguía moviéndose por otros chats).

## Archivos

En `scratchpad/ver-cuotas/` (la copia del repo ya está borrada):
- `guiones/v1.py` y `v2.py` (el caso del pedido con capturas), `v3.py` (caso general; `anotar` fuerza las partes), `v4.py` (con `NOINTL=1` quita `Intl.ListFormat`), `v5.py` (marca una deuda como «Faltan de anotar»), `extra_tip.py`.
- `salidas/*.json`, `salidas/mathcheck_v760.txt`, `capturas/`.
- Para repetir: `git worktree add --detach <ruta> origin/proto/v760`, `CHROME=… python3 guiones/v3.py <ruta>/app <salidas> '<json del caso>'`.

## Cómo llegué aquí

- **Supuse** que la forma de anotar de la app es el «modelo real»; es lo que el spec da por hecho (l. 1030, 2014), no algo que comprobé con una tienda.
- **Pesé más** la comparación entre versiones. Es lo que cambia el diagnóstico: de «hueco viejo» a «regresión de v7.59 que nadie decidió».
- **Dudas:** si Wilmer, al decidir P2 b, quería también esto (nadie se lo preguntó con este caso). El informe y yo recomendamos lo mismo en la práctica (lo que cuadre con anotarlo), pero la decisión es suya.
- **Sesgos:** los casos principales vienen del pedido y del informe; los controles (sin cuotas, v7.58, préstamo al 0 %, «Faltan de anotar») son míos pero también los armé yo. Mi guion no usa nada del informe; se puede equivocar en cómo lee la frase (regex sobre el texto).

**No comprobado en: iPhone, Safari (ni WebKit de escritorio), visor de claude.ai**
