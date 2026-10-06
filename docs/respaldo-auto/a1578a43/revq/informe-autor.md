# Informe del autor (agente que construyó v7.55), copiado tal cual en lo esencial

Rama proto/l-cambiar en origin: 475c08b, 14 commits sobre a74c4c9, push después de cada uno. Las 33 pruebas pasan menos primerusotest.py (ya fallaba antes, en el mismo lugar: espera la bienvenida sin la pantalla del nombre).

Commits:
1. cdb642c qtest.py: casos q01–q10 escritos antes del cambio.
2. 48aa500 (22): «Lo que falta anotar» → «Faltan de anotar»; onbNames() reconoce el viejo y el viejo guardado pasa al nuevo. REST en iniciotest y LARGO en ntest.
3. 764bc6b (22): al terminar Armá tu plan, «Faltan de anotar» se queda si todavía falta plata (antes se quitaba siempre). Corregir un saldo dentro de Armá tu plan actualiza b0.
4. cdc4c73 (23): SW_DEDO=true al inicio del script. Cuando la deuda de bienvenida se va sola, se guarda S.onbGone (o0, m0, id). onbGone viaja en el respaldo (SH_KEYS) y okShared lo revisa. Al corregir un saldo en la hoja de una deuda, si o0 − pagado − Σb0 > 0 la deuda vuelve con el mismo id y su pago en proporción; aviso onb_back_toast. Quitarla a mano la borra para siempre. Con SW_DEDO=false no se guarda nada.
5. 241cbc7 (16a): Ajustes con una fila por dato (shSetField, setSave). Cada campo valida igual que antes y solo se guarda si cambió. Desde el recibo de Tu plata, «Lo que te llega» y «Ahorro» abren directo su hoja chica. Pruebas actualizadas: nametest, ntest, campostest, hoytest, cambiartest, seguridadtest, syncfix, v725, v729, v734, siete de v751.
6. 093ae57 (12.1): wizNeed()/wizOk() con el criterio del paso 4; frase + «Usar {need}» en pasos 2, 4 y 5. Paso 2: «Siguiente» con poco o vacío no avanza y el campo se sacude. Pasos 4 y 5: el botón guarda wiz.more/wiz.budget y muestra el plan ahí. Quitó wz2_never y wz_plan_bad.
7. Pruebas al día: 378d536 (ntest n03), cf39c65 (achtest), a02ff88 (campostest), 4d690b8 (v751 r6-01, r7-08, v750-9), 475c08b (v729, v734).
8. 5704574 (22): al terminar Armá tu plan, lo que pagás al mes es el total del paso 5 (antes se le sumaba el pago de «Faltan de anotar»).
9. 2663256 CLAUDE.md: qtest.py en la lista.
10. a03a952 caché homecoming-v7.55.

Qué fallaba antes (qtest contra a74c4c9): q01–q04 fallan (q05 control pasa); q06–q10 fallan; q11–q16 fallan; q17–q21 fallan. Con la nueva pasan los 21. q06: Tarjeta 300 000 sola; corregida a 30 000 → «Faltan de anotar» 70 000 (pago 14 000) + Tarjeta 30 000, total 100 000, aviso «Volvió «Faltan de anotar»: ₡70,000.». SW_DEDO=false (q07): solo Tarjeta 30 000. q08–q10: pagos anotados (vuelve con 60 000, pago 13 333), agregar o quitar no la trae, Borrar todo, restaurar archivo bueno y uno con onbGone roto, dos teléfonos con bóveda local.

Suite: v751 corrida sin APP (sus pruebas toman APP como dirección web). Pasan 32; v751 38/38 con R4-03. Valores false de v710, wiztest y onbtest iguales que en a74c4c9; invariantes y journey idénticos. botonestest y margenestest miden también las hojas chicas.

Frases nuevas: onb_back_toast «Volvió «Faltan de anotar»: {amt}.» / «“Still to write down” is back: {amt}.»; wz2_need «Con {need} al mes ya empieza a bajar.» / «With {need} a month it starts going down.»; wz2_use «Usar {need}» / «Use {need}». Quitadas: set_numbers, wz2_never, wz_plan_bad.

Dudas del autor: el paso 5 no muestra «Faltan de anotar» (q04: paso 5 ₡15,000, se guardan ₡19,000); {need} a mil en colones y a diez en otras monedas; botón «Usar» lleno; el error de dedo solo salta desde la hoja de la deuda; un teléfono viejo borraría onbGone al sincronizar; no comprobado en iPhone; sin revisión independiente.
