# v7.113, última vuelta · Revisión xhigh, 10 nov 2026

**Pedido.** App, por la coordinación (08:54Z): la última vuelta de la v7.113 en proto/v7113 @ bd2f476f. Cuatro cosas: F2b y el caso att_A de meses.py; igual7112 con M3 y M5 al día; pctDown y el límite del spec 6bl.2; y las pruebas viejas puestas al día por 6bl.3. Lo que más le importa a App: que ninguna prueba vieja copie la fórmula de la app en vez de leer la fecha que muestra la pantalla. Solo leí y corrí copias.

Corrí sobre bd2f476f. La app es la misma de 5dd17763 (md5 717b2cff…): los 22 commits desde ahí solo tocan pruebas y el spec.

## Respuesta corta

- **Hay una roja nueva: v770test, caso t70-c01.** La prueba espera la regla vieja de la cajita del 16 (6an.4: q2' + mín(0, q1'), ₡432,000). La app nueva hace lo que dice 6bl.1: ₡732,000, igual a «Lo que te queda» (free ₡740,000 − G ₡8,000). Con la v7.112 pasa. **La app está bien; hay que poner al día la prueba.**
- **F2b quedó arreglado.** meses.py pasa con la app nueva (27 de 27 casos). Con 9a2cc5a7 falla solo en att_A, en español y en inglés. El mutante de F2b la hace fallar ahí mismo, y el de F1 en p4_pagada_grande.
- **igual7112 quedó al día.** Con la app nueva: 384 estados, 0 diferencias fuera de lo permitido. Falla con el mutante de F2b (1 estado: azar227), con el de F1 (8) y con el de «meses del plan» (353).
- **pctDown y el spec cuadran** con mi informe y con lo que eligió Wil (N).
- **Pruebas viejas:** 2 de las 18 tienen una parte que copia la cuenta de la app (v727 b7_mama y k003). Ninguna deja un hueco. Las 19 pruebas que miran meses fallan con el mutante «meses del plan».
- **tourtest, acostado:** falla igual con la v7.112. No lo trajo la v7.113.
- **Lista completa: 104 de 106 pasan.** Las 2 rojas son v770test (arriba) y tourtest.

## 1. F2b y meses.py

- `meses.py` (97734160) agrega att_A en español e inglés. Lo que espera sale de su propio motor: Chica sola con su mínimo, 29 meses, menos 1 = 28. Además comprueba que la fecha de ese mes da 28.
- Con la app de 9a2cc5a7 (antes de F2b) fallan solo `f2b_att_A_es` y `f2b_att_A_en`, en «Solo el mínimo = 28» y en «2 años y 4 meses». Lo demás pasa.
- Con la app nueva: «meses: todo bien», 27 de 27 casos. En att_A la pantalla dice 8 meses para el plan y 28 para «Solo el mínimo».
- Con el mutante de F2b (un solo corrimiento para todas las deudas): fallan los mismos dos casos, en los mismos dos puntos.
- Con el mutante de F1 (paso 4 desde los saldos de hoy): falla p4_pagada_grande, en ES y EN.

## 2. igual7112

- M3 (paso 4) y M5 (`mB`) ahora siguen el spec: el paso 4 desde la misma cuenta que el paso 5, y `mB` con el corrimiento de cada deuda. La fórmula es la misma de la app, escrita aparte. Es una prueba de regresión: compara con la v7.112 parcheada.
- Con la app nueva: pasa. 384 estados, 0 diferencias fuera de lo permitido, controles bien, diccionario bien, sin errores de consola.
- Con el mutante de F2b: falla en 1 estado (azar227). Con el de F1: falla en 8 (el primero, ejemplo_split_es). Con el de «meses del plan»: falla en 353.

## 3. pctDown y el spec

- El código no cambió desde mi informe de pctDown (`v7113-pctdown-revision-2026-11-10.md`).
- El spec (075bb94b) dice lo que medí: exacto bajo ₡10^12; desde ahí, 1 de menos (y desde ₡10^13 también 1 de más) cuando el porcentaje exacto es entero; nunca NaN ni Infinity. Cita mi informe.
- pctdown.py pasa con la app nueva.
- **Wil eligió N** a las 08:00:45Z: leí su mensaje («N»). Que N es «aceptar y anotar el límite» lo leí en la nota de la coordinación a App; la pregunta de las 07:32Z no la leí.

## 4. Las pruebas viejas: ¿de dónde sale el N que esperan?

Leí el diff de las 18 pruebas de la lista y de las 4 referencias. Lo que App más quería saber: **2 de las 18 tienen una parte que copia la cuenta de la app** (v727 b7_mama y k003). igual7112 también la copia, a propósito. Ninguna de las tres deja un hueco abierto.

| Grupo | Pruebas | De dónde sale el N que esperan |
|---|---|---|
| Leen la fecha (8) | qtest, cazatest, v761fecha, v761rev, v760b d1-03/04, v7602, v763/t11, cuotastest | La fecha de la pantalla, o el N y la fecha de la misma fuente propia (fechaquieta_ref, cazamodelo, `hint_cal`, `mes_k`). qtest compara la fecha con el reloj de la prueba. |
| Modelo propio menos 1 (4) | v725, v7106, v7111 a1, por_que_paso4 | Su propia simulación, menos 1 (la regla del spec). No usan la app. listatest (fuera de la lista) hace lo mismo con mesesref y lista6l. |
| Números a mano (3) | v727, v7703 t15, v759 e8-02 | Constantes. Pasan con la app nueva y fallan con el mutante «meses del plan». En t15 leí la pantalla (`mes_t15.py`): 14 con dic. 2027 y 12 con oct. 2027. |
| Copia la cuenta (1) | k003 | `_a_calendario` le aplica n − 1 + sh al texto de la v7.82 congelada. |
| Solo texto (2) | v765 p25g, v7109 p5 | Plantilla de texto; `camino_pct` acepta igual o 1 menos (la cifra exacta la cubre camino.py). |

Las tres que copian:
- **v727 b7_mama, paso 4:** usa el `simulate` de la página, menos 1. No ve un error como F1. No bloquea: meses.py cubre el paso 4 con su propio motor.
- **k003:** el sh=1 de k3_cubierto_tele_pagada está puesto a mano. Lo comprobé en pantalla (`mes_k003.py`): Deudas, paso 5 y Tu lista dicen 5 meses, con mar. 2027.
- **igual7112:** M3 y M5 escriben la fórmula aparte. Es una prueba de regresión contra la v7.112, no de si la cuenta está bien.

Números a mano que cambiaron: cuotastest 11→10, 10→9, 20→19, 16→15; v725 16→15, 42→41, 26→25 y «1 mes»→«este mes»; v727 11→10, 15→14, 6→5; t15 15→14, 13→12; v759 9→8. Comprobé la fecha de t15 (en pantalla), de v725 26→25 (₡3,000,000 al 24 % con ₡150,000 al mes son 25.8 meses: 26 pagos, N = 25) y de v759 9→8 (9 cuotas, la primera este mes). Los de cuotastest y v727 pasan con la app nueva; que su fecha cuadre es inferido.

## 5. Mutantes

Cada mutante cambia la app en un solo lugar. Una prueba que mira esa cuenta tiene que fallar.

| Mutante | Qué cambia | Pruebas que fallan |
|---|---|---|
| «Meses del plan» | `calN` sin el − 1: N = m + sh | Las 19 que miran meses: cazatest, cuotastest, qtest, v725, v727, v7106, v7111 a1, v7602, v761fecha, v761rev, v7703 t15, k003, v759, v760b, v763/t11, por_que_paso4, listatest, igual7112 y meses.py |
| F2b | «Solo el mínimo» con un solo corrimiento (`Q.sh`) para todas las deudas | meses.py (att_A, ES y EN); igual7112 (azar227) |
| F1 | El paso 4 desde los saldos de hoy (`R4={payoff:{[me.id]:p4}}`) | meses.py (p4_pagada_grande, ES y EN); igual7112 (8 estados). Pasan por_que_paso4 y v727: sus estados no tienen el pago del mes anotado (comprobado en por_que_paso4; en v727, inferido). |

## 6. La lista completa

**104 de 106 pasan; 2 rojas.** La lista es la de CLAUDE.md (91) más las 15 de v7.106 a v7.113 (`F.json`). Corrí todo con Chromium 1194.

Las 2 rojas:

- **v770test, caso t70-c01: la prueba sigue la regla de antes de 6bl.1.** Las líneas 182 y 242 de `v770/t70-c01.py` calculan la cajita del 16 con 6an.4: `q2' + mín(0, q1')`. Desde 6bl.1, del 16 al fin de mes, la cajita es «Lo que te queda».
  - Con la v7.112 pasa. Con la v7.113 falla en `quin` y `apagado`, en ES y EN, a 320 y 390.
  - La app dice «Esta quincena · del 16 al fin de mes ₡732,000 te queda». «Lo que te queda» es free − G = ₡740,000 − ₡8,000 = ₡732,000. La prueba espera q2' = ₡432,000.
  - **La app está bien. Hay que poner al día la prueba.** Ni v770test ni `v770/` cambiaron desde la v7.112. No la vi en mi revisión de 6bl.1 porque esa vez corrí 23 de 91.
- **tourtest: también roja con la v7.112.** Fallan las partes «chica», «girar» y «baja», acostado (932×430, 932×330, 844×300 y 667×280), en el paso debts1. Con la v7.112 fallan los mismos casos. tourtest no cambió desde la v7.112. **No lo trajo la v7.113.** No sé si en la corrida de App pasaba.

Lo que cambié para poder correr (no cambia lo que mide cada prueba):

- **WebKit no está en este contenedor.** tuitest, paso3test y v758test corrieron con `MOTOR=chromium`, y flechatest con una copia solo Chromium. Pasan. Sus casos pensados para WebKit no se probaron en WebKit.
- **k003 y k002** corrieron con la v7.82 congelada (`BASE_DIR`, de 6edf12b6). Sin ella fallan siempre. Con ella pasan: k003 16 de 16 casos, k002 7 de 7.
- **v7106test y v7109test** leen ramas viejas (`origin/proto/v7105` y `v7108`) que mi copia no tenía. Las agregué a mi copia y pasan.
- 13 corridas de la lista se frenaron porque ya corrían adelantadas. Repetí 11 para guardar su registro; las 11 pasan.

## 7. Lo que falta

1. **App:** poner al día t70-c01 con 6bl.1 (`v770/t70-c01.py`, líneas 182 y 242): del 16 al fin de mes, la cajita es «Lo que te queda». Tiene que fallar con la v7.112 y pasar con la v7.113. Después hay que correrla otra vez.
2. **App y Wil:** tourtest acostado. Ya fallaba con la v7.112. Según la regla de Wil, una roja no sube sin arreglo o sin su sí.
3. Opcional: que v727 b7_mama lea la fecha del paso 4, en vez de usar el `simulate` de la página. meses.py ya cubre ese hueco.
4. Opcional, de mi informe de pctDown: el caso 2e305 de 3e305 en pctdown.py. Todavía no está.

La subida la decide Wil.

## Archivos

En `/mnt/project-files/revision/v7113-ultima-vuelta-revision-2026-11-10-guiones/`:

- `run.py`: el corredor. Antes de usarlo, cambiar `K` por tu carpeta de trabajo.
- `F.json` y `F.jsonl`: la lista completa (106 corridas). `P`, `P2`, `G` y `R3` (`.json` y `.jsonl`): las que adelanté o repetí. `cuenta.py` arma el resultado final de cada una (`lista_final.json`).
- `Z2` y `Z3`: los mutantes y los controles de k003 y k002. `H` y `T`: v770test t70-c01 y tourtest con la v7.112 y la v7.113.
- `vigia.sh` y `vigia2.sh`: frenaban en F y en Z2 las corridas que ya corrían en otro lado. Por eso algunos registros `F_` terminan en `RC=-15`; vale el de `P2_` o `G_`.
- `mes_k003.py`, `mes_t15.py` y sus `.json`: los lectores de pantalla de k003 y t15.
- `flechatest_cr.py`: flechatest solo con Chromium.
- `registros/`: los registros de cada corrida.
- En los archivos, `<trabajo>` es mi carpeta de trabajo.

Llamadas: modelo claude-opus-5-5, esfuerzo xhigh, sin subagentes. Empecé después de las 08:54Z y terminé a las 12:06Z.

## Fuentes

- `app/index.html`, `docs/HOMECOMING-v7-SPEC.md` y las pruebas de bd2f476f; las apps de 9a2cc5a7, 86723f82 (v7.112) y 6edf12b6 (v7.82, la copia congelada de k003 y k002), sacadas con git. Son primarias.
- Mis corridas en Playwright con Chromium 1194. Son primarias.
- El mensaje de Wil de las 08:00:45Z y la nota de la coordinación en el hilo de App, para saber qué eligió.

## Cómo llegué aquí

- Lo que más pesé: leer cada prueba vieja para ver de dónde sale el N que espera, y comprobarlo con mutantes. Si un mutante no hace fallar ninguna prueba, hay un hueco.
- Corrí la lista completa, no una selección. Así salió v770test, que mi revisión de 6bl.1 no vio porque esa vez corrí 23 de 91.
- Para 8 pruebas cambié cómo se corren: Chromium en vez de WebKit, la v7.82 congelada y dos ramas viejas en mi copia. No cambié lo que miden. No sé si sus casos de WebKit pasan en WebKit.
- tourtest lo comparé con la v7.112 en mi contenedor. No sé si en la corrida de App pasaba.
- Las fechas de los números nuevos de cuotastest y v727 no las comprobé una por una (inferido). Pasan con la app nueva y fallan con el mutante «meses del plan».
- Corrí con mucha carga: hasta 7 pruebas a la vez en 4 CPU. La parte «girar» de tourtest mide cuadros de animación y puede depender de eso. Por eso la comparé con la v7.112 en las mismas condiciones.
