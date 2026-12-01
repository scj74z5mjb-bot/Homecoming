# Notas: ocho lecturas dudosas de «Tu plata» (v8)

14 nov 2026, tercera vuelta (después de la revisión independiente de seis agentes). BOCETO: nada de esto está en la app ni en la capa. Sin commits.

**Qué cambió con la revisión.** En las dos primeras vueltas usé el spec viejo (`/home/user/Homecoming/docs/`). El que vale es `$HC_SCRATCH/wv8/docs/HOMECOMING-v7-SPEC.md` (6,593 líneas); todas las citas «l.N» de este archivo son de ese. Con el spec bueno, varias de mis propuestas deshacían decisiones escritas de Wil. Quedó así:

| Lectura | Qué pasa | Imagen para la tarjeta |
|---|---|---|
| 1 · «Por día» junto a los días que faltan | Va a voto, con TEXTO NUEVO para la línea chica | `l-1-por-dia.png` (y `-390`, `-375`) |
| 2 · «lo de más» se lee «lo demás» | Va a voto, con TEXTO NUEVO para el término | `l-2-termino-A.png` y `l-2-termino-B.png` (y `-390`, `-375` de cada una) |
| 3 · «pagado el 6» | Va a voto, sin texto nuevo | `l-3-pagado-el.png` |
| 4 · «Tus pagos» y «Al mes, en total» | Va a voto, redibujada, sin texto nuevo | `l-4-tus-pagos.png` (y `-390`, `-375`, `-320`) |
| 5 · la nota del ✓ | Se queda como está | ninguna |
| 6 · «Tus deudas» dos veces | Va a voto; la recomendada es dejar las dos filas | `l-6-dos-filas.png`, `l-6-costo.png`; anexo `l-6-noche.png` |
| 7 · «Gastos del año» | Se queda como está | ninguna |
| 8 · «Ahorro al mes ₡0» | Se queda como está | ninguna |

**Cómo se hizo.** v8 servida desde `$HC_SCRATCH/wv8/app` en el puerto 8144, reloj fijo (11 nov 2026), de día salvo donde dice «de noche», @2x, capa «Barritas con porcentaje» (`data-reac="barritas"`, `data-reac-pct="1"`). Anchos capturados: 440 siempre; 390 y 375 en la 1, la 2 y la 4; 320 en la 4. Los textos nuevos se metieron en el diccionario de la página (`I18N.es`) antes de pintar, así que cada pantalla los acomoda con su propio diseño; no son letras pegadas encima. La 3, la 4 y la 6 son retoques de la pantalla ya pintada, solo para la captura. Montos del ejemplo base (te llega ₡1,450,000). «Popular» cambiado por «Préstamo personal».

**Capa usada.** sha256 (16 primeros): `reac.js` 17ee3a9fd776bc4c, `reac.css` 45cdfde9f9730725. Igual al empezar y al terminar la corrida de esta vuelta (72 capturas, 10:27Z a 10:39Z, todas con `errores 0` y `desborde 0`). La capa cambió dos veces durante las vueltas anteriores (09:11Z y 09:31:42Z); el segundo cambio no sé qué fue. Si vuelve a cambiar, hay que repetir.

**Archivos (todos en `/mnt/project-files/diseno/v8-piloto/tanda5/pagina-lecturas/`).** `ver-lecturas.js` (corre las capturas), `retoques.js` (casos, textos candidatos y retoques), `imagenes.sh` (recortes y rótulos), `ver-lecturas.log` (salida de las corridas; la de esta vuelta empieza en «SEGUNDA VUELTA»), `c-<caso>-<variante>.png` (capturas enteras; `_390`, `_375`, `_320` en el nombre es el ancho), `m-<caso>-<variante>.json`, `medir-contraste.py` y `medidas-tonos.txt` (barrita de dos tonos), `medir-verde.py` y `medidas-verde.txt` (el verde de «Pagado ✓»).

---

## 1. «Por día ₡1,300» junto a los días que faltan — VA A VOTO, con texto nuevo

**Dónde sale.** Tu plata, arriba (`#mnTop`). Dos cajitas juntas: `#mnDay` (`day_eb` «Por día», el monto, y la línea chica `day_sub` «del mes, parejo» / "of the month, evenly") y `#mnDays` (`eb_until` «Hasta tu día de pago», `days_n` «{n} días», `until_day` «hasta el {payday}»).

**La duda es real.** Son dos cuentas distintas y eso está decidido: «Por día» es lo que te queda entre los días del período de pago a pago, bajado a la centena; nunca entre los días que faltan (C1, l.2751, [aprobado], Wilmer 10 oct «S1b · 1 por día»). Multiplicar el monto por los días que faltan no da lo que te queda.

**Lo que NO va (y por qué).**
- «Entre 31 días, de un pago al siguiente» (`day_days`) en la cajita: pone otro número de días al lado de los días que faltan, y deja dos montos por día a la vista (el redondeado de la cajita y el exacto de la hoja; C3, l.2756–2764: afuera va un solo número redondo).
- Quitar la cajita «Por día»: la hoja «Por día» tiene una sola puerta (`#mnDay`) y «Por día» con «del mes, parejo» está aprobado tal cual (14 A, l.1385).
- Dividir entre los días que faltan: cambia una cuenta decidida (C1).

**Lo que va a voto: solo la línea chica (`day_sub`).** TEXTO NUEVO, sin aprobar. Toca 14 A (l.1385; tabla de textos `day_*`, l.2843–2847), que aprobó «del mes, parejo». No toca la cuenta ni el rótulo «Por día».

| | Clave | ES | EN | Dibujada |
|---|---|---|---|---|
| Hoy | `day_sub` | del mes, parejo | of the month, evenly | sí («Como está») |
| Texto nuevo 1 | `day_sub` | repartido en todo el mes | spread over the whole month | sí |
| Texto nuevo 2 | `day_sub` | de un día de pago al otro | from one payday to the next | sí |
| Texto nuevo 3 | `day_sub` | para todo el mes, parejo | for the whole month, evenly | no (capturada: `c-n1-t.png`, `c-n1_390-t.png`, `c-n1_375-t.png`) |

- Las tres son ciertas con la cuenta: lo que te queda ÷ los días del período, bajado a la centena.
- Ninguna pone otro número de días.
- La 1 dice «mes», como el resto de la pantalla («Lo que te queda este mes.»). La 2 no dice «mes»: dice de dónde a dónde va el período, que es lo exacto. La 3 es la más parecida a la de hoy; su riesgo es que «₡1,300 para todo el mes» se puede leer como que eso es todo lo que hay para el mes. Por eso quedó tercera.
- Mi orden: 1, 2, 3. Con honestidad: ninguna cierra la duda del todo. Dicen que el monto es por cada día del mes entero, no de los días que faltan; no explican por qué los dos números no se multiplican. Eso lo explica la hoja «Por día».

**Ejemplo usado (no es 31 y 13).** Día de pago el 5: período del 5 nov al 5 dic, 30 días, faltan 24. ₡41,292 ÷ 30 = 1,376 → «₡1,300». La cajita de al lado dice «24 días · hasta el 5».

**Medido (capturado a 440, 390 y 375).** Las tres candidatas quedan en un renglón (18 px de alto, igual que hoy) en los tres anchos; desborde 0.

**Imagen.** `l-1-por-dia.png` (440), `l-1-por-dia-390.png`, `l-1-por-dia-375.png`. Tres paneles: «Como está: «Por día ₡1,300» junto a «24 días»», «Texto nuevo 1: «repartido en todo el mes»», «Texto nuevo 2: «de un día de pago al otro»». El recorte incluye «Tu plata» y «Lo que te queda este mes.»; una raya crema separa el rótulo del azul de la franja.

**No comprobado.** 360 y 320 px. En inglés en pantalla (solo escribí el texto EN). Quien cobra por quincena (si «mes» y «de un día de pago al otro» siguen siendo ciertos ahí): no probado. El consejo del recorrido que habla de «por día» (`ct_mn1n_b`) no lo revisé contra las candidatas. Con personas: nada.

---

## 2. «Lo de más» se lee «lo demás» — VA A VOTO, con texto nuevo

**Lo que NO va.** La puerta «Cambiar mi pago» (`change_budget`) en la hoja «Qué podés mover»: no resuelve la duda, que es del término en toda la app. `l-2-hoja-mover.png` deja de ser final.

**Todas las claves que dicen «lo de más» (v8).**

| Clave | ES hoy | EN hoy | Dónde se pinta |
|---|---|---|---|
| `row_more` | Lo de más | On top | Deudas › Tu plan, recibo (`#planSum`); Armá tu plan, paso 5, fila del recibo |
| `f_budget` | Lo de más, a tus deudas | Extra, toward your debts | Hoja «Cuánto pago al mes», rótulo del campo. Aprobado: O6 «c», 9 oct (l.2495) |
| `mv_budget` | Bajar lo de más | Lower what you add on top | Hoja «Qué podés mover», puerta. 14 A (l.2644) |
| `plan_more_to` | Lo de más va a **{name}**. | What you add on top goes to **{name}**. | Deudas › Tu plan (`#planOrder`) |
| `r_short_b` | Podés bajar el ahorro o lo de más, o revisar lo básico. Si ni así alcanza, hablá con quien te prestó antes de atrasarte. | You can lower your savings or what you add on top, or review your essentials. If it still falls short, talk to whoever lent you the money before you fall behind. | Tu plata, franja, cuando no alcanza (`#mnShortTip`) |

Parecidas que NO son el término y no se tocan: `plan_budget`, `plan_budget_one_card`, `plan_budget_one_loan` («Eso de más va…»), `wz3_gap_tight` («sin poner nada de más»), `tip35`, `wi_job_t`.

**Tres candidatos, escritos en todas las claves.** TEXTO NUEVO, sin aprobar. Tocan O6 «c» (l.2495) y 14 A (l.2644).

| Clave | A · «lo que ponés de más» | B · «lo que agregás» | C · «lo adicional» |
|---|---|---|---|
| `row_more` | Lo que ponés de más | Lo que agregás | Lo adicional |
| `f_budget` | Lo que ponés de más, a tus deudas | Lo que agregás, a tus deudas | Lo adicional, a tus deudas |
| `mv_budget` | Bajar lo que ponés de más | Bajar lo que agregás a tus pagos | Bajar lo adicional |
| `plan_more_to` | Lo que ponés de más va a **{name}**. | Lo que agregás va a **{name}**. | Lo adicional va a **{name}**. |
| `r_short_b` | Podés bajar el ahorro o lo que ponés de más, o revisar lo básico. Si ni así alcanza, hablá con quien te prestó antes de atrasarte. | Podés bajar el ahorro o lo que agregás a tus pagos, o revisar lo básico. Si ni así alcanza, hablá con quien te prestó antes de atrasarte. | Podés bajar el ahorro o lo adicional, o revisar lo básico. Si ni así alcanza, hablá con quien te prestó antes de atrasarte. |

**Inglés: no cambia en ninguno de los tres.** En inglés no hay doble lectura. Aparte, sin proponerlo: hoy el inglés usa tres formas para lo mismo («On top», «what you add on top», «Extra»).

**Cómo los veo.**
- A: el verbo impide leer «lo demás», es voseo, y hace juego con frases que ya están («sin poner nada de más», «Eso de más va…»). Es el más largo.
- B: el más corto en el recibo y no lleva «de más». En la puerta y en la franja necesita «a tus pagos» para que se entienda qué se agrega. Las frases vecinas siguen diciendo «de más».
- C: corto, pero suena a banco. No lo dibujé.
- Mi orden: A, B, C. El costo de A a 375 px (abajo) es real y habría que resolverlo antes de construir.

**Medido (capturado a 440, 390 y 375).** En los tres lugares dibujados, cada frase ocupa los mismos renglones que hoy, con A, B y C: fila del recibo de Tu plan, un renglón (22 px); rótulo del campo, un renglón (20 px); puerta de «Qué podés mover», un renglón (22 px); párrafo «… va a Tarjeta. Terminás todo en unos 40 meses.», dos renglones (44 px), igual que hoy. Desborde 0.

**Lo que cuesta, medido a 375 px en los dos lugares que NO van en la imagen:**
- Franja cuando no alcanza (`r_short_b`): hoy 3 renglones (72 px). Con A, 4 (96 px), y el corte cae entre «de» y «más». Con B, 4 (96 px). Con C, 3. Capturas `c-n2f_375-*.png`.
- Armá tu plan, paso 5, fila del recibo con «Cambiar»: hoy 53 px, todo en un renglón. Con A la fila crece a 75 px: el monto baja a un segundo renglón (NO cabe en uno). Con B y C, 53 px. Capturas `c-n2w_375-*.png`.

**Imágenes.** Una por candidato, con «Como está: «lo de más» en tres lugares» arriba y el candidato abajo; cada panel junta Deudas › Tu plan, la hoja «Cuánto pago al mes» y la hoja «Qué podés mover»:
- A: `l-2-termino-A.png` (440), `l-2-termino-A-390.png`, `l-2-termino-A-375.png`.
- B: `l-2-termino-B.png` (440), `l-2-termino-B-390.png`, `l-2-termino-B-375.png`.

**No comprobado.** La franja y el paso 5 a 440 y 390 (solo a 375). 360 y 320 px en todo. C no está dibujado (sí capturado: `c-n2p*-C.png`, `c-n2b*-C.png`, `c-n2m*-C.png`). Con nombres de deuda largos en `plan_more_to`. En inglés en pantalla. Con personas: nada (si «lo que ponés de más» se lee bien a la primera es mi opinión, no un dato).

---

## 3. «pagado el 6» no dice de qué mes — VA A VOTO, sin texto nuevo

**Dónde sale.** `paid_on` «pagado el {day}» / "paid on the {day}": hoja «Pagos de este mes» (desde Tu plata › «Tus deudas» y desde Hoy), Deudas › «Cuánto va a cada deuda este mes» y Armá tu plan, paso 5. No sale en la pestaña Tu plata misma.

**Qué decisión toca.** Q10 (l.2433): «Una fila pagada en «Pagos de este mes» dice «pagado el {day}» y «✓», que ya existen. «Pagado ✓» de la maqueta no entra.» Está en la lista «Decidido por quien construye (corregible por Wilmer)» (l.2422). O sea: la otra opción es justo la que quien construyó dejó fuera; Wil puede corregirla.

**La otra opción.** La fila pagada dice «Pagado ✓» (`yv_row_paid` / "Paid ✓", ya existe) donde las vecinas dicen «Por pagar», y se va la línea «pagado el 6». El día sigue en el historial de la deuda.

**Medido.**
- El nombre «Tarjeta» queda a la misma altura que antes (254 px) y a la altura del monto (255 px). La fila mide lo mismo: 77.5 px antes y después.
- Contraste del verde de «Pagado ✓» (13 px, peso 400, #A8D4C8) contra su fondo (#252C3F): 8.55:1. El ✓ de hoy (17 px, 700): 8.44:1. El «Por pagar» vecino: 7.13:1. Salida en `medidas-verde.txt`.

**Imagen.** `l-3-pagado-el.png`: «Como está: «pagado el 6», sin mes» y «Otra opción: «Pagado ✓», sin día». Recorte desde la barrita hacia abajo.

**No comprobado.** De noche (la captura es con el tema de día; en la v8 la hoja sale oscura también de día). Deudas y el paso 5, donde también sale `paid_on`: no dibujados. Dos pagos a la misma deuda en el mes. Lector de pantalla.

---

## 4. «Tus pagos ₡435,500» y «Al mes, en total ₡520,000» — VA A VOTO, redibujada, sin texto nuevo

**Dónde sale.** Hoja «Cuánto pago al mes» (se abre con «Cambiar mi pago» y con «Bajar lo de más»). Hoy: cajita «Tus pagos ₡435,500 · al mes», la pregunta, el campo, y cajita «Al mes, en total ₡520,000». Dos «al mes» con dos montos, en dos cajas iguales.

**Qué decisión toca.** Deshace las cajitas de 6r.4 d (l.3269), que salieron del pedido de Wil del 20 oct («hay que diseñar todo lo que se haga con el diseño de cajitas…», l.3258). Ojo: qué cajita va dónde fue lectura de quien construyó (l.3258 lo marca así), no palabra de Wil.

**La otra opción.** Solo las dos cajitas pasan a renglones:
- arriba, «Tus pagos» (con «al mes» debajo) y ₡435,500 a la derecha;
- en medio, igual que hoy: la pregunta «¿Cuánto más podés pagar?», el rótulo `f_budget` «Lo de más, a tus deudas» y el campo;
- una raya, y «Al mes, en total ₡520,000».

El campo cumple la regla de hojas con campos (6v8.1 fila 22, l.5391; `tanda1/hojas-con-campos/MEDIDAS-hojas-con-campos.md` l.13–17): 52 px de alto, de borde a borde, rótulo de 15 px y peso 600 arriba. No lo toqué: es el nodo de hoy. Sin texto nuevo, sin cifra nueva (435,500 + 84,500 = 520,000).

**Medido (capturado a 440, 390, 375 y 320).** Desborde 0 en los cuatro. El total sigue vivo: con 100,000 en el campo pasa a ₡535,500 y al volver a 84,500 regresa a ₡520,000 (probado en los cuatro anchos). La hoja queda 105 px más baja a 440.

**Imagen.** `l-4-tus-pagos.png` (440), `-390`, `-375`, `-320`: «Como está: dos cajitas y el campo en medio» y «Otra opción: renglones, raya y total».

**Ojo.** El rótulo del campo dice «Lo de más»: si en la lectura 2 se elige un término nuevo, cambia aquí también.

**No comprobado.** Armá tu plan, paso 5 (misma idea): no dibujado. Teclado abierto. De noche. Montos de siete cifras. 360 px. Lector de pantalla.

---

## 5. La nota del ✓ sale aunque no haya ningún ✓ — SE QUEDA COMO ESTÁ

**Se queda como está; motivo:** quitarla choca con 10 A y con el «1 Sí» de Wil del 27 oct. La nota `mn_o_hint` («El ✓ aparece solo cuando anotás el pago o lo que apartaste.») va bajo el total a propósito (70-Q1, l.3175), y Wil decidió que esa frase aparezca una sola vez: cuando «Tu mes» la tiene, el consejo del recorrido es el que no la repite (`ct_mn2p_b`) (DECIDIDO, Wilmer, 27 oct 09:03Z, «1 Sí», l.3176). Si se quita de la pantalla, quien tiene lo básico anotado no la lee en ningún lado.

`l-5-nota-check.png` ya no es final. No va a voto.

---

## 6. «Tus deudas» dos veces; 36 % pasa a 14 % + 21 % — VA A VOTO; recomendada: DEJAR LAS DOS FILAS

**Dónde sale.** Tu plata › Tu mes, cuando ya pagaste una parte: dos filas `mn_o_debts` «Tus deudas», una «Pagado ✓» (−₡210,000, 14 %) y otra «Por pagar» (−₡310,000, 21 %). Entera sería 36 %.

**Qué decisión toca.** Las dos filas son decisión de Wil: 6t.1 «Tu mes» en dos filas, tarjeta «Dos filas» (l.3497–3505; Wilmer, 28 oct: «…los -60mil no se redujeron a -40mil, quiero que los números siempre funcionen de forma dinámica»). Por eso la recomendada es dejarlas: con dos filas, el monto grande baja cuando pagás.

**La otra opción: una fila, barrita de dos tonos.** «Tus deudas −₡520,000», una barrita con dos tramos, un solo «36 %» y debajo «Pagado ✓ ₡210,000» y «Por pagar ₡310,000». Sin texto nuevo ni cifra nueva. Gana: una sola deuda en la lista y un porcentaje que no hay que sumar.

**Lo que cuesta la otra opción (por esto no la recomiendo).**
- El monto grande se queda quieto en −₡520,000 aunque pagués: justo lo que Wil pidió que no pasara (l.3497).
- El tono cambia de sentido con el primer pago: sin nada pagado, la barrita entera va en tono lleno y es «por pagar»; al anotar el primer pago, lo por pagar pasa a tono claro y el lleno pasa a ser «pagado».
- El tono claro no llega a 3:1 contra el riel: 2.30 de día, 2.94 de noche. Contra el fondo de la fila llega por muy poco de día (3.02) y bien de noche (4.01). No hay tono intermedio que llegue a 3:1 contra el riel y contra el lleno a la vez (`medidas-tonos.txt`).
- A 375 px la leyenda va en dos renglones (capturado: `c-l6_375-tonos.png`). A 390 cabe en uno con los montos del ejemplo, con 5.7 px de sobra (capturado: `c-l6_390-tonos.png`). A 320 no cabe en uno ni con seis cifras (capturado en la vuelta anterior: `c-l6w-tonos.png`, `c-l6w-siete.png`).
- En el ahorro (₡30,000 apartados y ₡30,000 por apartar de ₡1,450,000) los tramos miden 6.4 y 4.3 px: la barrita no se ve partida. Pasa igual con cualquier fila de menos de 3 % o 4 % de lo que te llega.
- Se va la fila con ✓ como fila aparte, y con ella la marca que K023b (l.3504, Wil 11 nov 22:13:28Z) usa para el color de las filas con ✓.
- Los montos de la leyenda van sin «−» y la fila grande con «−»; y «36 %» al lado de una barrita partida se puede leer como avance.

**Imágenes.**
- `l-6-dos-filas.png` (la del voto): «Como está: dos filas, cada una con su porcentaje» y «Otra opción: una fila, barrita de dos tonos». El recorte incluye el renglón «Tu mes · % de lo que te llega».
- `l-6-costo.png`: «Lo que cuesta: a 375 px la leyenda va en dos renglones» y «Lo que cuesta: en el ahorro la barrita no se ve partida».
- `l-6-noche.png` (anexo): «Como está, de noche» y «Otra opción, de noche».

Ya no son finales: `l-6-tus-deudas.png`, `l-6-dos-tonos.png`, `l-6-ahorro.png`.

**No comprobado.** 360 px (ni capturado ni calculado de nuevo). Leyenda con siete cifras a 440: calculado en la vuelta anterior, no capturado. Leyenda en inglés. Lector de pantalla. Estados PRO. La barrita de dos tonos no existe en la capa: es un retoque para la captura.

---

## 7. «Gastos del año −₡28,708» no dice si es del año o del mes — SE QUEDA COMO ESTÁ

**Se queda como está; motivo:** mi propuesta devolvía la línea «Una parte cada mes» (`mn_o_year_s`) que Wil quitó en 23 A (l.3163), tanda aprobada el 20 oct («todo lo recomendado, salvo 2 B · 6 B · 8 B», l.2976). 23 A quita esa línea de la fila y pasa la frase del ✓ al consejo del recorrido.

Corrección: en la vuelta anterior escribí «no encontré el motivo» de 23 A. Estaba en el spec bueno; yo leía el viejo.

`l-7-gastos-ano.png` ya no es final. No va a voto.

---

## 8. «Ahorro al mes ₡0» tiene dos lecturas — SE QUEDA COMO ESTÁ

**Se queda como está; motivo:** «Nada por ahora» (`wz2_none`) es el botón del paso 2 de Armá tu plan; ponerlo como valor de la fila «Ahorro al mes» en Ajustes le da un segundo sentido a esa frase, y la hoja que se abre al tocar la fila seguiría mostrando 0. Además, en Tu plata ese estado ya tiene su frase aprobada: 13 A (l.3161), «Por apartar, lo que puedas» (`mn_o_fund_any_s`) con la columna del monto vacía, de la misma tanda aprobada (l.2976).

`l-8-ahorro-cero.png` ya no es final. No va a voto.

---

## Textos nuevos (todos «TEXTO NUEVO, sin aprobar»)

| Lectura | Clave | ES | EN |
|---|---|---|---|
| 1 · candidata 1 | `day_sub` | repartido en todo el mes | spread over the whole month |
| 1 · candidata 2 | `day_sub` | de un día de pago al otro | from one payday to the next |
| 1 · candidata 3 (no dibujada) | `day_sub` | para todo el mes, parejo | for the whole month, evenly |
| 2 · A | `row_more` | Lo que ponés de más | On top (no cambia) |
| 2 · A | `f_budget` | Lo que ponés de más, a tus deudas | Extra, toward your debts (no cambia) |
| 2 · A | `mv_budget` | Bajar lo que ponés de más | Lower what you add on top (no cambia) |
| 2 · A | `plan_more_to` | Lo que ponés de más va a **{name}**. | What you add on top goes to **{name}**. (no cambia) |
| 2 · A | `r_short_b` | Podés bajar el ahorro o lo que ponés de más, o revisar lo básico. Si ni así alcanza, hablá con quien te prestó antes de atrasarte. | (no cambia) |
| 2 · B | `row_more` | Lo que agregás | (no cambia) |
| 2 · B | `f_budget` | Lo que agregás, a tus deudas | (no cambia) |
| 2 · B | `mv_budget` | Bajar lo que agregás a tus pagos | (no cambia) |
| 2 · B | `plan_more_to` | Lo que agregás va a **{name}**. | (no cambia) |
| 2 · B | `r_short_b` | Podés bajar el ahorro o lo que agregás a tus pagos, o revisar lo básico. Si ni así alcanza, hablá con quien te prestó antes de atrasarte. | (no cambia) |
| 2 · C (no dibujado) | `row_more` | Lo adicional | (no cambia) |
| 2 · C (no dibujado) | `f_budget` | Lo adicional, a tus deudas | (no cambia) |
| 2 · C (no dibujado) | `mv_budget` | Bajar lo adicional | (no cambia) |
| 2 · C (no dibujado) | `plan_more_to` | Lo adicional va a **{name}**. | (no cambia) |
| 2 · C (no dibujado) | `r_short_b` | Podés bajar el ahorro o lo adicional, o revisar lo básico. Si ni así alcanza, hablá con quien te prestó antes de atrasarte. | (no cambia) |

La 3, la 4 y la 6 no llevan texto nuevo: usan `yv_row_paid` «Pagado ✓» / "Paid ✓", `mp_to_pay` «Por pagar» / "To pay", y los rótulos que la hoja ya tiene.

## Imágenes

**Finales (17 archivos).** `l-1-por-dia.png`, `l-1-por-dia-390.png`, `l-1-por-dia-375.png`, `l-2-termino-A.png`, `l-2-termino-A-390.png`, `l-2-termino-A-375.png`, `l-2-termino-B.png`, `l-2-termino-B-390.png`, `l-2-termino-B-375.png`, `l-3-pagado-el.png`, `l-4-tus-pagos.png`, `l-4-tus-pagos-390.png`, `l-4-tus-pagos-375.png`, `l-4-tus-pagos-320.png`, `l-6-dos-filas.png`, `l-6-costo.png`, `l-6-noche.png`. Las miré una por una en su forma final.

**Ya no son finales (no se borraron).** `l-2-hoja-mover.png`, `l-5-nota-check.png`, `l-6-tus-deudas.png`, `l-6-dos-tonos.png`, `l-6-ahorro.png`, `l-7-gastos-ano.png`, `l-8-ahorro-cero.png`.

## Lo no comprobado

- iPhone y Safari: no probado. Todo es Chromium.
- Anchos: 440 en todo; 390 y 375 solo en la 1, la 2 y la 4 (y la leyenda de la 6); 320 solo en la 4 y la leyenda de la 6. 360 px: nada. La 3 solo a 440.
- De noche: solo la 6. Todo lo demás es con el tema de día (en la v8 las hojas salen oscuras también de día; por eso las imágenes de la 2, la 3 y la 4 se ven oscuras).
- Inglés en pantalla: no probado. Los textos EN de las candidatas de la 1 están escritos, no pintados.
- Lector de pantalla y teclado: no probado.
- Estados PRO, «largo», «cero», quincena: no probado.
- 1: si las candidatas siguen siendo ciertas con pago por quincena; `ct_mn1n_b` contra las candidatas.
- 2: franja y paso 5 solo a 375; C sin dibujar; nombres largos.
- 3: Deudas y paso 5 sin dibujar.
- 4: paso 5 sin dibujar; teclado abierto; siete cifras.
- 6: el tono claro no llega a 3:1 contra el riel (2.30 y 2.94); siete cifras a 440, calculado.
- Los retoques y los textos metidos en el diccionario son para la captura: nada está en la capa ni en la app, y no hay prueba (`probar-*.js`) para ellos.
- No comparé mis capturas con las del revisor (`$HC_SCRATCH/rev-lect/refutador-critica/`).
- No encontré el informe original del lector: en la 2, 3, 4 y 8, cuál pantalla vio es mi inferencia.
- Con personas: nada probado. El orden de las candidatas es mi criterio.
- No sé qué cambió en `reac.js` a las 09:31:42Z.
- Revisión independiente de esta vuelta: no hecha (desde aquí no puedo llamar a `revisor-entrega`).

## Skills

Usado: `design:ux-copy` (candidatos en tabla, mismo término en todas las claves, revisar el inglés, decir el costo de cada uno). No aplicaban: los de páginas y artefactos (no se armó página). `dataviz` no lo cargué: la barrita es de la capa; el tramo nuevo se midió con la regla de 3:1 que pidió el hilo de diseño.

## Cómo llegué aquí

Mi error grande fue leer el spec viejo: por eso tres propuestas (5, 7, 8) deshacían decisiones de Wil y una (6) iba contra «Dos filas». En la 1 y la 2 mi orden de candidatos es criterio, no dato: nadie los ha leído todavía. Mi duda más grande es la 2 · A: es la que mejor se lee, pero a 375 px rompe la fila del paso 5 y alarga la franja; si eso pesa más, B es la segura.
