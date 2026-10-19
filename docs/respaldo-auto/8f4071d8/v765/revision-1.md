# Revisión independiente 1 del borrador v7.65 (19 oct). Veredicto: no se entrega todavía.

## No se le muestra a Wilmer así
1. 6n.5 a (l. 93) cambia el número de «Siguiente paso». Lo aprobado (p13, 8f 13 A; foto img/p13-440.jpg; maqueta O `O/index.html.patch` l. 922 `pxMiniO('goalMini','goal',t('px_next_eb'),money(Math.ceil(nxt[0])), …px_miss_when…)`): el monto grande se queda (₡2,400,000) y «faltan ₡600,000 / ago 2027» va debajo. t65-p27 tiene los anchos al revés: la tanda dice «a 320 px cabe en una línea; a 440, dos renglones» (debajo de 360 las cajitas van en columna y son más anchas). Con el número cambiado rompe v729test l. 119–124 ('₡520,000' in cj). Arreglo: dejar el monto grande, «faltan…» como línea de abajo; la prueba mide «una línea si cabe» con 320 una, 440 dos.
2. 6n.4 (l. 86–89) no sigue la maqueta O: ahí (l. 873–874) el estado va en lugar de la línea chica de abajo («Por apartar» reemplaza `mn_o_fund_s`). El borrador lo pone «a la derecha» (donde ya está el monto) y dice que `mn_o_fund_s` no cambia: cambios de diseño sin marca. En la maqueta «Al mes, en total» (6l R, R5) deja de verse con pagos del mes; lo miden rtest r07 y r20 (l. 595–603). Falso: «hoy debtsDone ya cuenta así» (l. 87): el código (l. 2018) es `mp.every(x=>x.paid) && suma de paidTotal ≥ S.budget`. Casos sin cubrir: n = m sin llegar a S.budget; solo pagos a medias («Por pagar» en la maqueta); deudas quitadas que entran como pagadas (goneRows, l. 1736); la rama !live; ahorro al mes 0. Arreglo: seguir la maqueta, marcar [aparte] lo de R5, meter los casos en R2 y en t65-p26.
3. 65-P4 sobra: las cajitas de ¿Y si…? ya están decididas para la v7.65 (6m.2 c y Q18; Wilmer, 12 oct, spec 17b l. 1267: «prefiero que diga lo que hace pero explicado sencillo en cajas»; LENGUAJE 18). La B va contra su pedido. Lo que falta decidir: «Más intereses» y qué cajita lleva cada rama (unas 40 claves wi_*, con ramas _more, none, short, job_zero, surprise_cover/part, all_exact). 6n.11 b y f no pueden dejar esa asignación al que construye. Incoherencia con 65-P3. Arreglo: 65-P4 = «aprobá "Más intereses" y esta tabla rama → cajita».
4. 65-P1 (l. 349–352): la recomendada A se apoya en p10-B, que dice arriba «Maqueta Q con el cambio a mano»; la pregunta 10 del 17 oct era solo de palabras; la Q real pone la frase dentro del desplegable (`Q/index.html.patch` l. 395, `${hint}` dentro de `yp-in`). Contradicción: 6n.10 f la pone «debajo del monto grande»; 65-P1 A, debajo de las cajitas; la Q, después de las cajitas (pOver). Con A, la línea de U2 sale de #pHint, y mathcheck.py l. 288–289 lee $('pHint').innerHTML esperando pay_int_est_*; modelo_ind_u2.py l. 80 también. El borrador dice «mathcheck.py sin cambios» (l. 205): va a R y a xhigh. Con A el aviso de interés calculado queda escondido. Arreglo: decir que la foto se armó a mano, dos ubicaciones con foto, nombrar mathcheck.py, explicar U2 regla 8 con palabras.

## Arreglar antes
5. Las preguntas no se entienden sin el borrador y no traen fotos («una foto por cosa»): 65-P5 manda a «la tabla T2»; 65-P6 a «(T10)» y su B no dice qué regla ni qué tarjeta; 65-P5 mete wz2_h [aparte] dentro de «Los apruebo todos».
6. Lista de pruebas por poner al día incompleta: invariantes.py l. 17 (i8, #pPrev, pay_bad); v729test.py l. 45 (dv_eb) y l. 119–124; rtest.py r07 y r20; mathcheck.py y modelo_ind_u2.py (#pHint, si gana la A de 65-P1).
7. Parte de t65-nuevos (l. 200) no puede fallar con la v7.64: wi_extra_how ya dice «(«Anotar un pago extra»)»; apr_note ya dice «cambiala en Deudas». Solo rem_hint y apr_note_sh pueden fallar.
8. Pruebas que fallan solo por falta del elemento: falta un mutante por regla (d.ins en vez de insLeft, pago a medias contado como pagado, deudas quitadas contadas, floor en vez de ceil, singular con 0). t65-p33 usa como control pay_preview de la pantalla (registro 12 oct: el control de «no cambia» sale del motor). «byte a byte» no se cumple con ids y fechas nuevas si no se fijan.
9. 6n.6 f (l. 112) falso para el ahorro: fund1–fund3 cuentan meses (prog:()=>[Math.min(1,fundMonths()),1,'m']); «faltan {amount}» es cuenta nueva (la maqueta: pxMissTxt, Math.ceil(pr[1]*e-S.fund.balance)). «y en la hoja del sticker» (6n.6 b) sin fuente (la maqueta solo cambia stkCardHTML). Nada de los stickers secretos (la maqueta no les pone línea).
10. wz2_counted (6n.9 f) no aparece en T1, T2 ni anexo, sin inglés. La maqueta: «al mes, ya está contado» / «a month, already counted». Es una cajita nueva en el paso 2 (diseño).
11. 6n.5 no dice qué pasa sin mes (sav_goal_nomo: ahorro al mes 0 o más de 50 años). La maqueta muestra solo px_miss.
12. Cambios a lo aprobado sin [aparte]: 65-P3 A («como hoy») se aparta de LENGUAJE 19 («los textos reducidos todos queda super»); 6n.7 d quita r_short_b de arriba (6l T6; L32 6b solo dice «tres puertas»).
13. 6n.10 no dice qué muestran las cajitas cuando intereses más pólizas pasan del pago (pr<0).

## Anotar
- l. 3 dice «No hay commit ni push», pero está en 84d6e50 y en origin.
- 6n.12 a: «Agrega» es tercera persona (el inglés dice «Adds a reminder…»), no falta de voseo segura.
- 6n.9 d llama a dh_left «Te queda…»; dice «Hoy todavía debés {balance}.». El saldo sigue en la hoja (dv_balance).
- 65-Q1 es la decisión PF6 de Wilmer: va como [aprobado: PF6].
- El inglés de T1 no está aprobado (L32: «falta su inglés» de mn_o_fund; la tanda: «aquí se aprueba el español»).
- 6n.7 b: en la maqueta «Bajar el ahorro al mes» abre Ajustes en el campo sFund (door('settings',…,' data-f="sFund"')), no «la hoja del ahorro».
- 65-P2 se podría resolver con «lo posterior manda» (X5): 8e 11 B (17 oct, «sept.» con punto) es posterior a O1a (9 oct, «sin punto»).
- NOMBRE en «No entra» sin versión destino (Wilmer, 13 oct, 11:27 p. m.).
- tip23: T024 dice también «si App ve un lugar sin comas, avisa»; falta el aviso a Tablero.
- t65-p31: buscar también U+00A0 y U+202F (nota de O10).
- Skills: la regla 11 pide decir cuáles se revisaron.
Fuentes extra del revisor: /tmp/claude-0/-home-user-Homecoming/8f4071d8-dc8b-59b7-85e0-6756f5ff21e9/scratchpad/rev765-O.patch, rev765-Q.patch, rev765-dict.json; fotos /mnt/project-files/app/tanda764/img/p13-440.jpg y p10-B.jpg.
