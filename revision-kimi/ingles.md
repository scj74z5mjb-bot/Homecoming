# Revisión del inglés de 6v8

Solo se usó `fuentes/spec-v8.md`. No se cambia el español. Los arreglos concretos están en `ingles.json`.

## Arreglos propuestos en textos existentes

Todos los cambios de esta tabla son **PROPUESTA, sin aprobar**.

| Clave | Español | Inglés actual | Inglés propuesto | Motivo |
|---|---|---|---|---|
| `plan_poliza` | En {name}, la póliza ({ins}) es más que la cuota ({min}). La póliza viene dentro de la cuota. Revisá esos dos datos. | On {name}, the insurance ({ins}) is more than the installment ({min}). Insurance is included in the installment. Check those two amounts. | For {name}, insurance ({ins}) is more than the installment ({min}). It comes out of that installment. Check both amounts. | «For» es natural para una deuda; la segunda frase dice de dónde sale la póliza sin repetirla. |
| `rec_mn2_b` | Lo que te llega y lo que sale cada mes. El ✓ aparece solo cuando anotás el pago o lo que apartaste. | What comes in and what goes out each month. The ✓ appears only when you record the payment or what you set aside. | What comes in and goes out each month. The ✓ appears only when you log the payment or savings. | Más corto a 320 px y consistente con «Log». |
| `pp_now_t` | Ya está | Ready now | Available now | La función está disponible, no meramente preparada. El español es excepcionalmente corto; la equivalencia inglesa necesita dos palabras. |
| `pp_v_par` | Las cuentas en pareja: los dos ven y cambian el mismo plan. | Shared with your partner: you both see and change the same plan. | For couples: you both see and change the same plan. | Conserva explícitamente la idea de pareja y evita un objeto ambiguo para «shared». |
| `st_rate_t1` | No has puesto la tasa de una deuda | You have not entered one debt's rate | You haven't entered a rate for one debt | Más natural, claro y cercano. |
| `st_rate_tn` | No has puesto la tasa de tus deudas | You have not entered your debts' rates | You haven't entered rates for your debts | Evita la posesiva rígida «debts' rates». |
| `st_rate_bn` | Usan el máximo legal porque no sabías la tasa. Con la real, tu plan es más exacto. | They use the legal maximum because you did not know the rate. With the real one, your plan is more accurate. | They use the legal maximum because you did not know the rate. With your actual rates, your plan is more accurate. | El aviso cubre varias deudas: «actual rates» evita el singular ambiguo «real one». |

Estas propuestas de redacción no alteran condiciones, claves ni cifras.

## Tablas y textos revisados sin cambio propuesto

- **6al.4:** `h_down` y `h_months` dicen lo mismo en ambos idiomas, son breves y conservan variables.
- **6v8.11:** los siete acortamientos aprobados fueron revisados. `focus_list`, `f_salary`, `f_min_card`, `wz3_h` y `pa_q` son breves y coherentes. El extracto no incluye su español, por lo que no se propone una nueva equivalencia. «due the {day}» y «The last one» pueden sonar menos naturales, pero ya fueron aprobados y este extracto no basta para cambiarlos contra el español.
- **6v8.29:** `rec_an_b`, `rec_ann_b`, `rec_mn2p_b` y `rec_pro_b` mantienen sentido y terminología; solo `rec_mn2_b` tiene propuesta de brevedad.
- **6v8.30:** `pp_next_t` y `pp_next_ysi` son equivalentes y breves. Esa forma y línea fueron reemplazadas por 6v8.32, así que no corresponde reabrir su redacción.
- **6v8.32:** `pp_all_t`, `pp_v_resp`, `pp_v_tel` y `pp_v_ysi` son claros; se proponen solo `pp_now_t` y `pp_v_par`.
- **6v8.24:** los dos avisos de 100 años son equivalentes. Se propone únicamente la preposición y claridad de `plan_poliza`.
- **6v8.25:** «Insurance must be less than the installment» es consistente con «installment» y no necesita cambio.
- **6v8.35:** se proponen los tres textos de tasa por naturalidad y concordancia singular/plural.
- **6v8.36:** «spread over the whole month» transmite «repartido en todo el mes» y su longitud es razonable.
- **6v8.38:** «Amounts in colones. If you owe in dollars, convert it first.» es equivalente, claro y no promete conversión automática.
- **Textos inline de 6v8.1:** «Log», «What do you want to log?», «I paid a yearly expense», «Log an expense», «This month {amt}», «See the other {n}» y «It was due on {date}.» conservan sentido y términos.

## PRO gratis en la beta (P176)

**«Free during the beta» sirve.** Es breve, natural y equivale a «Gratis durante la beta». Ya aparece en `pp_off_price`: «US$4.99 a month or US$29.99 a year. Free during the beta.» Reutilizarlo evita dos traducciones para el mismo beneficio. No se propone «free trial», porque podría sugerir que luego empieza un cobro automático.

## Donación (P177) — **PROPUESTA, sin aprobar**

Las tres opciones son enlaces discretos. Ninguna muestra datos de pago en Ajustes: al tocar el enlace se abre una hoja o pantalla con el título y, cuando exista, la información aprobada. No incluyen datos de pago.

| Opción | Enlace ES | Título ES | Enlace EN | Título EN |
|---|---|---|---|---|
| 1 | Hecho con amor. Invitame un cafecito › | Apoyá Homecoming | Made with love. Buy me a cafecito › | Support Homecoming |
| 2 | ¿Te sirve Homecoming? Un cafecito › | Hecho con amor | Is Homecoming helping? Buy me a cafecito › | Made with love |
| 3 | Un cafecito para este proyecto › | Gracias por acompañar | A little coffee for this project › | Thanks for being here |

Todo lo anterior es **PROPUESTA, sin aprobar**. «Cafecito» en las opciones 1 y 2 conserva intencionalmente el tono pedido; la opción 3 usa inglés completo.

## Rótulos de Ajustes 6v8.40

El punto 5 afirma que todos ya tienen inglés. En el extracto se puede comprobar:

| Rótulo o grupo | Evidencia inglesa en el extracto | Resultado |
|---|---|---|
| Tus números | «Your numbers», fila 24 de 6v8.1 | Presente |
| Lo que te llega al mes | `f_salary`, «Money in each month» | Presente el concepto; falta confirmar que sea la etiqueta exacta de `sal` |
| Lo básico | «Essentials» en `rec_pro_b` | Presente el término |
| Ahorro | «emergency savings» / «emergencies» en `wz3_h` | Hay término relacionado, no una etiqueta independiente «Savings» |
| Preferencias | «Preferences», fila 24 | Presente |
| Ayuda | «Help», fila 24 | Presente |
| Descargar respaldo | «Download backup», fila 25 | Presente |
| Horas | No se cita una etiqueta «Hours» | No comprobado en este extracto |
| Día de pago | No aparece «payday» en el extracto | No comprobado |
| Cómo te llamo | No aparece una traducción del rótulo | No comprobado |
| Tus datos | No aparece «Your data» | No comprobado |
| Idioma, Tema, Moneda | No aparecen «Language», «Theme», «Currency» como rótulos | No comprobados |
| Atrás | No aparece «Back» como rótulo | No comprobado |
| Borrar todo y empezar de cero | No se cita su inglés | No comprobado |
| Datos de ejemplo | No aparece «Sample data» | No comprobado |
| Contanos | No se cita su inglés | No comprobado |
| Exportar, restaurar, calendario y las demás filas | No se citan sus rótulos ingleses completos | No comprobados |

Conclusión: el extracto **no permite confirmar** la afirmación «Sin texto nuevo» para todo el recorrido. Esto no prueba que falten en la app; prueba que faltan las citas necesarias para auditarla desde la fuente entregada.
