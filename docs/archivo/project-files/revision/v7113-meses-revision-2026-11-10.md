# v7.113, 6bl.3 (meses de calendario) · Revisión xhigh, 10 nov 2026

**Pedido.** App, por la coordinación (04:24Z): revisar 6bl.3 en proto/v7113 (código en 90ccdb87, spec hasta 5082ffb0). La regla: N = m − 1 + sh, nunca menos de 0. Los textos del último mes son los que Wil aprobó como «E». Pantallas: Deudas, pasos 2, 4 y 5 de Armá tu plan, y «Tus intereses». También: igual7112.py, si existe meses.py, y si las 5 pruebas viejas se cambiaron según el spec. Solo leí y corrí copias.

Corrí sobre 102aaa2c, que tiene la misma app que 90ccdb87 (md5 b9bac6ef…). La rama ya va en 22e9583b: 5 commits más, solo de pruebas. La app no cambió.

## Respuesta corta

- **El código hace lo que dice 6bl.3** en Deudas, el paso 2, el paso 5, Tu lista y «Con tu plan» de «Tus intereses». En los 12 estados que leí, el N de esas pantallas es el mes de su fecha menos este mes. Los textos de 0 y 1 mes salen bien en español y en inglés.
- **Dos diferencias de 1 mes entre pantallas.** Según la regla de Wil (ninguna cifra distinta entre pantallas), no se sube con ellas sin arreglo o sin su sí:
  - **F1 · Paso 4, con el pago de este mes ya anotado.** Puede decir un mes menos que el paso 5 y Tu lista para la misma deuda.
  - **F2 · «Tus intereses», con un pago de este mes a una deuda ya borrada.** «Solo el mínimo» dice un mes menos que «Con tu plan», aunque es el mismo plan. Es raro.
- **pruebas/v7113/meses.py no existe**, tampoco en 22e9583b. Es la prueba independiente que pide el spec. igual7112 no la reemplaza: copia las fórmulas de la app, así que no puede ver F1 ni F2.
- **Las 5 pruebas viejas sí se cambiaron según el spec** (35336274 a 50ef32d3; el commit 7a08fcea no existe). Pasan con la v7.113 y fallan con la regla vieja. Los dos huecos de mi informe anterior (mc4 y mq5) quedan cerrados.
- **13 pruebas de la lista de CLAUDE.md siguen en rojo por 6bl.3**: esperan N = meses del plan. El spec pide ponerlas al día, cada una con un mutante que muera. No es un error de la app.

## 1. El código

- `calN(m, sh) = máx(0, m − 1 + sh)`. Lo usan Deudas, el paso 2 (`monthsLabel`), el paso 4 (`wizWhy`), el paso 5 (`calN(e5.m, e5.sh)`) y «Tus intereses» (`mA = calN(Q.m, Q.sh)`, `mB = calN(M)`).
- En el paso 2, N y la fecha salen de la misma cuenta. Cuadran siempre.
- Los textos `plan_end_now`, `plan_end_one`, `wz_in_now` y `wz_in_one`, y el «en» que pasa al número, son los del spec, en ES y EN.
- **«E».** El spec dice que es la A de la tarjeta («este mes» y «1 mes»). No vi la pregunta que define «E»: lo tomo del spec. La tarjeta mostraba «(nov. 2026)»; la app muestra «(noviembre de 2026)», el formato que el paso 2 ya usaba. No es texto nuevo.

## 2. Lo que leí en pantalla

Con mi propio lector (`mes_check.py` y `mes_borde.py`): 8 estados y 4 de borde, reloj fijo el 5 o el 20 nov 2026, con la v7.112 y la v7.113.

| Estado | Deudas | Paso 5 | Paso 4 | Tu lista (la misma deuda) | Intereses: plan / mínimo |
|---|---|---|---|---|---|
| una_pagada | 20 (antes 21) | jul. 2028, 20 | — | jul. 2028, 1 año y 8 meses | 1 a 8 m / 1 a 8 m |
| dos_sin_pago | 16 (antes 17) | mar. 2028, 16 | — | mar. 2028, 1 año y 4 meses | 1 a 4 m / 3 a 2 m |
| p4_sin_pago (5 nov) | 18 | Tarjeta: dic. 2026 | en 1 mes (antes 2) | dic. 2026, en 1 mes | 1 a 6 m / 4 a 6 m |
| p4_pagada | 18 | Tarjeta: dic. 2026 | en 1 mes (antes 2) | dic. 2026, en 1 mes | 1 a 6 m / 4 a 6 m |
| **p4_pagada_grande** | 37 | Tarjeta: mayo de 2028 | **en 17 meses** (antes 18) | may. 2028, 1 año y 6 meses | 3 a 1 m / 4 a 6 m |
| **huerfano** | 20 (igual) | jul. 2028, 20 | — | jul. 2028, 1 año y 8 meses | **1 a 8 m / 1 a 7 m** (antes 1 a 8 m los dos) |
| n0 (ES y EN) | «este mes» | | | «este mes · nov. 2026» | «este mes» / «este mes» |
| n1 (con y sin pago) | «en 1 mes» | | | «en 1 mes · dic. 2026» | «en 1 mes» / «en 1 mes» |

Fuera de las dos filas en negrita, todo cuadra con las fechas.

## 3. F1 · El paso 4 con el pago de este mes ya anotado

- **El caso** (p4_pagada_grande, 20 nov 2026): Tarjeta de ₡241,500 con su mínimo de noviembre (₡10,000) ya anotado, Préstamo de ₡800,000, ₡45,000 al mes, la más pequeña primero.
- **Lo que dice cada pantalla:**
  - paso 4: «la ves en cero en 17 meses» (abril de 2028);
  - paso 5: «Tarjeta queda en cero en mayo de 2028»;
  - Tu lista: «en 1 año y 6 meses · may. 2028» (18).
- **La causa (del código):** el paso 4 simula desde los saldos de hoy (`simulate(wizAll())`) y cuenta el mes 1 como este mes. Con noviembre ya pagado, ese mes 1 paga noviembre otra vez. El paso 5 y Tu lista salen de la base del mes (`planEndQ`, F2).
- **No pasa siempre.** En p4_pagada (Tarjeta de ₡41,500) las tres pantallas dicen diciembre.
- **La v7.112 decía 18 ahí, pero por suerte.** Sin pago anotado decía un mes de más (p4_sin_pago: «2 meses», con la fecha en diciembre). La v7.113 arregla el caso común y deja este.
- **Arreglo posible (inferido, no lo probé):** que el paso 4 tome el mes de la misma cuenta que el paso 5 (`e5.R`, desde la base del mes). Sumar 1 cuando el mes está pagado no sirve: en p4_pagada daría enero en vez de diciembre (cuenta a mano).
- **El spec** dice para el paso 4 «el plan empieza este mes». Con el mes ya pagado, eso no es cierto. Hay que corregir esa frase. La regla que Wil aprobó (N = mes de la fecha − este mes) no cambia.
- **No medí cuánta gente lo vería.** Hace falta abrir Armá tu plan después de anotar el pago del mes, con la frase «la ves en cero» a la vista.

## 4. F2 · «Tus intereses» con un pago a una deuda borrada

- **El caso** (huerfano): Tarjeta de ₡289,000 con su pago de noviembre, y un pago de noviembre a una deuda que ya se borró. Es una sola deuda y el pago es el mínimo, así que el plan y «solo el mínimo» son el mismo.
- **La hoja dice:** «Hoy pagás lo mismo que con solo el mínimo», y después «Con tu plan terminás en 1 año y 8 meses» y «Solo el mínimo terminás en 1 año y 7 meses», los dos con ₡95,559. La v7.112 decía 1 año y 8 meses en los dos.
- **La causa (del código):** con ese pago, `planEndQ` va por el camino viejo, con `sh` = 1. `mA` usa `sh`; `mB = calN(M)` no.
- El spec dice «menos 1» para mB, sin corrimiento. El código lo sigue al pie de la letra. La cuenta solo queda mal en este camino.
- **Arreglo posible (inferido):** darle a mB el mismo `sh` que a mA cuando `planEndQ` va por el camino viejo.

## 5. Pruebas nuevas y puestas al día

Navegador: Chromium 1194. WebKit no está en este contenedor.

| Prueba | v7.112 | v7.113 |
|---|---|---|
| v7113/igual7112, completa (384 estados, semilla 7113) | — | verde, 0 diferencias fuera de lo permitido |
| v7113/igual7112 con 20 al azar | — | verde |
| v780test c10 (35336274) | — | verde |
| k063test k10 (d2c4a7d8) | — | verde |
| v763/p07 (5356a53b) | — | verde |
| v764/q20 (49c6ee29) | — | verde |
| v787/gratis (50ef32d3) | — | verde |
| v7113/camino, con c12 (9570f230) | roja | verde |
| v7113/quincena16, con ₡0 (b296ff08) | roja | verde |
| ttxttest t1f (22e9583b) | roja | verde |
| v7101test y v7102test (8c7de99c, a7b180ee; no están en la lista) | — | verde |

**Cómo se cambiaron las 5** (las leí contra 6bl.1 y 6bl.2):
- c10 y gratis: del 16 en adelante, la cajita es «Lo que te queda» (6bl.1). Ojo: el modelo de c10 recibe `monthParts` de la app; no es del todo independiente.
- k10 y q20: el camino hacia abajo en céntimos, con tope de 99 y 100 sin saldo (6bl.2).
- p07: un estado con 3 % pagado, para que la barra tenga parte llena (6bl.2; con menos de 1 % queda vacía, la A de Wil).

**Mutantes:**

| Mutante | Prueba | Resultado |
|---|---|---|
| m3_sinmax · sin el «nunca menos de 0» | igual7112 (20) | muere (1 estado) |
| m3_label · paso 2 con N = meses del plan | igual7112 (20) | muere (82) |
| m3_p4 · paso 4 sin `calN` | igual7112 (20) | muere (19) |
| m3_p5 · paso 5 sin `calN` | igual7112 (20) | muere (95) |
| m3_mB · mB sin `calN` | igual7112 (20) | muere (83) |
| m3_deudas · Deudas sin `calN` | igual7112 (20) | muere (88) |
| m3_same · «Hoy pagás lo mismo» pide mA > 1 en vez de > 0 | igual7112 (20) | **vive** |
| m1_rev_c10 · la cajita del 16 con 6an.4 | v780test c10 | muere (27) |
| m1_rev_g787 · lo mismo | v787/gratis | muere (4) |
| m2_rev_k10 · `wayPct` de la v7.112 | k063test k10 | muere (13) |
| m2_rev_q20 · lo mismo | v764/q20 | muere (5) |
| mc4 · sin `Math.round` al pasar a céntimos | camino (c12) | muere (22) |
| mq5 · «te falta» también con ₡0 | quincena16 | muere (15) |

- **m3_same** vive porque ningún estado de igual7112 tiene un plan que termina el mes que viene con el mismo plan que el mínimo. Mi estado n1 sí lo tiene. Es un hueco de la prueba, no un error de la app.
- **igual7112 no ve F1 ni F2.** Compara con la v7.112 corregida con las mismas fórmulas que usa la app (M3: p − 1; M5: mB = M − 1). Si la fórmula tiene el error, la prueba lo copia.

## 6. La lista de CLAUDE.md

Corrí 23 de las 91 pruebas de la lista: las que leen meses o fechas de fin. No corrí las otras 68.

**Verdes con la v7.113 (9):** mathcheck, invariantes, journey, onbtest, wiztest, v729test, v7702test, v782test e ysicuotas. ttxttest también, desde 22e9583b.

**Rojas por 6bl.3 (13)** (esperan N = meses del plan; nadie las ha puesto al día):

| Prueba | Qué falla |
|---|---|
| cuotastest | espera «unos 11 meses», sale 10 |
| cazatest | 74 de 80 escenarios; el modelo da meses del plan |
| v725test | libera_plan_amount, split_sum_base, rev_libera_skips_cleared, rev_one_debt, rev2_plural |
| v727test | cuotas_mix_matches_deudas, b7_mama_0_cuotas (paso 4, Deudas, inglés), cuo_one_loan_at_0 |
| v758test p11 | «unos {n} meses» con n de fechaquieta_ref |
| v760b d1-01 a d1-04 y d2-01 | espera «unos 3 meses», sale 2 |
| v760test c-01 | espera «unos 9 meses», sale 8 |
| v760d x5-01 | Deudas con «Faltan de anotar» y compras a cuotas |
| v761fecha | 14 casos: espera «in 13 months», sale 12 |
| v761rev | 118 de 214 casos por idioma |
| v765test t65-p25g | las 7 frases cortas del paso 4 |
| v7602test | espera «en 25 meses» debajo de la fecha, sale 24 |
| v759test e8-02 | espera «Terminás todo en 9 meses» en el paso 5, sale 8 |

**Ya puestas al día en la rama:**
- ttxttest t1f (22e9583b): espera 12. La corrí: verde con la v7.113 y roja con la v7.112.
- El caché (76850464 y 9fc0eba1): v760b t3-01, v760test s-01 y v758test p19 esperan homecoming-v7.113, que es lo que dice `app/sw.js`. Lo comprobé con grep; no las volví a correr.

## 7. Lo que hace falta antes de subir

1. Arreglar F1 y F2, o que Wil diga que se aceptan.
2. Escribir meses.py, otro agente, desde el spec. Que tenga un estado con el pago del mes anotado en la deuda del paso 4, y uno con un pago a una deuda borrada. Así ve F1 y F2.
3. Poner al día las 13 rojas, cada una con un mutante que muera.
4. Un estado para m3_same: plan de 1 mes igual al mínimo.
5. Corregir en el spec la frase del paso 4 («el plan empieza este mes»).

La subida la decide Wil.

## Archivos

En `/mnt/project-files/revision/v7113-meses-revision-2026-11-10-guiones/`:

- `mes_check.py` y `mes_borde.py`: mi lector de pantallas. `mes_n.json`, `mes_v.json` y `borde_n.json`: lo que leyó.
- `run.py` y los trabajos con sus resultados: `ctl`, `muts`, `ig`, `n2`, `w2` y `w3` (`.json` y `.jsonl`).
- `registros/`: los registros de las pruebas en rojo, de igual7112 y de los mutantes.
- En los archivos, `<trabajo>` es mi carpeta de trabajo.
- En `muts.jsonl`, los m3_* con 0 s son intentos que fallaron porque la carpeta no era un repo git. Los resultados de los m3_* están en `ig.jsonl`.

Llamadas: modelo claude-opus-5-5, esfuerzo xhigh, sin subagentes. Empecé después de las 04:24Z y terminé a las 06:28Z.

## Fuentes

- `app/index.html`, `docs/HOMECOMING-v7-SPEC.md` (6bl.3) y `pruebas/` de 102aaa2c y 22e9583b; la app de 86723f82; los commits 35336274 a 22e9583b (git). Son primarias.
- Mis corridas en Playwright con Chromium. Son primarias.
- La nota de la coordinación, que solo usé para saber qué pedía App. El commit 7a08fcea que nombra no existe. App habla de «2 × 234 estados»; mi corrida completa, con los valores por defecto, tuvo 384 casos. No sé con qué valores corrió App.

## Cómo llegué aquí

- Lo que más pesé: leer cada pantalla en el mismo estado y comparar su N con la fecha que la app muestra para esa misma cosa. Eso es lo que dice la regla. Así salieron F1 y F2.
- La causa de F1 y F2 la saqué del código. Los arreglos que propongo son inferidos; no los probé.
- Duda: corrí 23 de 91 pruebas de la lista. Elegí las que leen meses con grep; puede faltar alguna que los lea de otra forma.
- Duda: no medí cuántos estados reales caen en F1. Solo sé que hace falta el pago del mes anotado y que el doble pago cruce un mes.
- Que «E» sea la A de la tarjeta lo tomo del spec, no de la pregunta.
