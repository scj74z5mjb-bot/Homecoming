# Garantía (K063) · verificación independiente

**Fecha:** 9 nov 2026 · **Base:** copia de `proto/v7112` @ 0152db65 (comparé el hash de 7 archivos con la rama: iguales) · Solo leí y corrí copias en `scratchpad/tmp-verif-garantia/`. Chromium 1243 (el 1194 no existe aquí), letra del contenedor (Inter).

## En una línea

El análisis aguanta en lo grande. Los 12 hechos coinciden con sus fuentes. Hay tres huecos: no se comprobó que las pruebas que estaban rojas ya pasen, la pregunta del camino exagera «Hoy», y la prueba que propone para el camino no mata el mutante que dice.

## 1. Hechos: lo que comprobé

- Líneas citadas: `ics_monto.py` 92–93, `por_que_paso4.py` 144–146 (y l. 30: `then_snow_cheaper` no se prueba), `achtest.py` 246–279, `pago_extra.py` 384–393 y 502–504, `al.py` 352 y 409–413, `t66-dia.py` 115–170, `t11` l. 33 y 158–165, `v782test.py` 1330 y 1370. Todo coincide.
- `al.py`: lo esperado de «{n} h menos» sale de `hrs(hoursFloor())` de la app y del texto de `#jarHero`. Cierto: compara la app con la app.
- App: `wayPct` l. 2261 y `toFixed(0)` en l. 2735, 2747 y 2753; `debtPaidPct` l. 2338 (hacia abajo, tope 99); `activeWeeks` l. 2096. Coincide.
- `beta-prueba` solo trae `pruebas/k063test.py`; el CLAUDE.md de `proto/v7112` no nombra `k063`, `hueco10` ni `v7112/`. Coincide.
- Ni PENDIENTES ni DECISIONES traen una respuesta de Wil sobre el camino. Ojo: la fila K063 la llama «pregunta 3 del domingo»; el LEEME de `preguntas-domingo` la numera 2. No leí el chat entero después del 8 nov.

**Lo corrí yo (no lo saqué de los commits):**

- `achtest.py` sin cambio: rc=0, `jar_horas_propias_ok` y `album_horas_propias_ok` en true, sin errores.
- Mutante `hoursFloor()+1`: rojo. Tarjeta «138 h» contra 137 esperado y «Faltan 35 h» contra 36; el álbum también cae. El tarrito sí tiene prueba que puede fallar.
- Ese mutante mueve también «{n} h menos», porque `jarState` usa `hoursFloor`. `al.py` no lo vería (compara la app con la app; lo deduzco del código, no lo corrí). `achtest` sí lo ve. La cadena funciona, pero solo si se corren las dos.

## 2. Mi cuenta (`tmp-verif-garantia/cuenta_camino.py`, con fracciones y desde el spec)

| Caso | Redondeo (app hoy) | Hacia abajo, tope 99 | Tarjeta | App (Progreso / hoja) |
|---|---|---|---|---|
| Pagó ₡300,000, debe ₡1,000 | 100 | 99 | 99 | «100%» / «… · 100% pagado» |
| Pagó ₡1,500 de ₡300,000 (0,5 %) | 1 | 0 | 0 | «1%» / «1% pagado» |
| Ejemplo del spec, ₡492,000 de ₡16,712,000 | 3 | 2 | — | — |
| **Borde:** debe ₡80,000 de ₡16,712,000 | 100 | 99 | 99 | «100%» / «₡16,632,000 pagados de ₡16,712,000 · 100% pagado» |
| **Borde:** debe ₡0,004 | 100 | 99 (sin umbral) | 100 | — |

- Con la regla de hoy, «100%» sale con deuda siempre que quede 0,5 % o menos del inicio. En un camino de ₡16,712,000, eso es hasta **₡83,560** por pagar. Es más grave que el caso de ₡1,000 del análisis.
- En los dos primeros casos no hay diferencia con el investigador. En Hoy la cajita no sale: dice «Se va primero». El «100%» de Hoy con un plan que no termina no lo reproduje.
- **Hueco en su prueba.** Con «hacia abajo», el tope de 99 sobra: `floor` de algo menor que 100 nunca da 100. El mutante «quitar el tope» vive con el caso de ₡1,000, así que lo que dice su prueba («falla si se quita el tope») es falso. Lo que sí importa es el umbral: con ₡0,004 la tarjeta dice 100, porque toma la deuda como pagada desde ≤ ₡0,005. Si el camino va hacia abajo sin ese umbral, dice 99 y aparece otra diferencia.
- **Semanas:** miércoles 28 y jueves 29 oct 2026 dan 2 semanas con la regla de hoy y 1 de lunes a domingo. Lunes 26 oct y domingo 1 nov: 2 contra 1. Jueves 31 dic 2026 y viernes 1 ene 2027: 2 contra 1. Pero jueves 1 y miércoles 7 ene 2026 dan 1 hoy y **2** de lunes a domingo: el cambio también puede subir la cuenta.

## 3. Veredictos

**K063 · en desacuerdo (le falta).** No se cierra hoy: de acuerdo. Pero no pide lo central de la Revisión: que las seis pruebas que estaban rojas (`achtest`, `pago_extra`, `v794/al`, `v782 c22`, `v7702 t11`, `t66-dia`) pasen en la punta. Yo solo comprobé `achtest`. Tampoco lista dos cosas de la sección 3 de la Revisión: el punto 8 («te faltan ₡X» de los logros) y el 11 (la tarjeta PRO de lo básico, `presupuesto.html`). Del punto 7 deja fuera «los textos de los logros». `reparto_dos.py` (M17) existe, pero nadie lo corrió. La cifra de semanas tiene que quedar fijada en una prueba antes de cerrar. Lo hacen App y la Revisión.

**K063-camino · en desacuerdo con la forma, no con el fondo.**

- Va a Wil porque es una regla de cálculo, y recomiendo lo mismo que el análisis: hacia abajo como la tarjeta.
- Hay que corregir tres cosas:
  1. Wil ya tiene la tarjeta X/Y del domingo. Esta la reemplaza; no puede quedar una segunda.
  2. La pregunta dice «Hoy y Progreso dicen 100%». En el caso normal son Progreso y su hoja.
  3. La regla tiene que decir «mientras alguna deuda tenga más de ₡0,005», y la prueba necesita cuatro casos: ₡1,000, 0,5 %, ₡0,004 y ₡0,006.
- El «spec l. 160» habla de horas. Usarlo para el % es una analogía, no una regla escrita.

**K063-semana · en desacuerdo con «no bloquea».**

- Va a Wil: de acuerdo.
- Falta un precedente: el spec ya cuenta «Esta semana» de lunes a domingo (N4, l. 3042: `lunes = hoy − ((día de la semana + 6) mód 7)`). Hay que decírselo.
- Si K063 bloquea la beta, una cifra sin prueba también la bloquea. Mientras Wil contesta, App fija la regla de hoy en `hueco10` con un caso que decida dónde empieza la semana. Eso mata n1 y no cambia nada en pantalla.

## 4. Lo que no comprobé

- `pago_extra`, `al.py`, `t66-dia`, `t11`, `v782 c22` ni las pruebas de `v7112/` de la lista 1b, en la punta.
- El «100%» de Hoy con un plan que no termina. Varias deudas, con deudas quitadas.
- iPhone y WebKit: no comprobado. La letra angosta: no comprobado.
- Si Wil contestó X o Y en el chat después del 8 nov.
- Los arreglos de `hueco10` posteriores a su revisión (caso de ₡0,50 al mes y reloj el 31), que nadie volvió a revisar.

## Cómo llegué aquí

Supuse que la copia es la punta, y lo comprobé con hashes. Pesé más lo que corrí (`achtest`, el mutante y el navegador) que lo que leí. La duda mayor: no corrí las otras cinco pruebas que estaban rojas, así que no sé si ya pasan. Sesgo posible: tiendo a coincidir con un análisis que ya leí. Por eso busqué casos que no tenía: el umbral de ₡0,005, el borde del 99,5 % y la semana que sube.
