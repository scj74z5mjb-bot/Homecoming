# Revisión 2 del borrador v7.65 (versión 2, 2665af8). Veredicto: no se le muestra todavía.
Arreglados: 1, 3, 6–13 y casi todo «Anotar». A medias: 2 (ver B), 4 (ver C), 5 (fotos y D).

## Arreglar antes
A. NOMBRE (l. 459) es falso: la v7.64 sigue pintando #nameCard en Hoy (index.html l. 1820: !S.name&&!S.nameAsked); sale con los datos de ejemplo. Q3 del spec v7.64 (l. 2404) lo deja pendiente. Wilmer (DECISIONES, fila NOMBRE, 14 oct 06:03Z): «me estorba ver el como te gustaría que te llame en hoy». Arreglo: quitarla de Hoy en la v7.65 (es su pedido; no hace falta pregunta) o decir en qué versión entra.
B. !live mal explicado (6n.4 a, R2, t65-p26): no es «fuera del mes en curso»; en monthParts() es live=S.debts.some(d=>d.balance>.005), «ninguna deuda con saldo» (6l R, R6 a). t65-p26 armaría el caso equivocado.
C. 65-P1 (l. 408) le dice a Wilmer que mathcheck.py y modelo_ind_u2.py cambian «en las dos»; l. 244 dice que mathcheck.py «no debería cambiar». Código: mathcheck.py l. 288–289 solo espera pay_int_est_*, que se quedan en #pHint; modelo_ind_u2.py sí cambia (espera pay_int_over en #pHint, y la Q vacía #pHint cuando sale pOver). Corregir l. 248 y sacar nombres de archivos de la pregunta.
D. P3, P4 y P5 marcan la recomendada sin decir por qué (P4 A dice solo «Como la maqueta»; P5: decir por qué A gana sobre una B concreta y barata).
E. Fotos: faltan las de las 5 preguntas y la nota de X29.

## Anotar
F. «Más intereses» se aprueba dos veces (P2 A y P3 ítem 4): dejarlo en una.
G. 65-Q15 se aparta de O1a («sin punto», 9 oct, para esta cajita): marca [aparte de O1a] y foto en la nota.
H. Paso 4 mezclado: 7 frases cortas conviven con 23 largas (_onb, _cuo, _cuo_onb). Nota con foto.
I. «1 meses»: T5 usa wi_months sin singular; month_one («1 mes») existe. Agregar el singular y un mutante.
J. Solo compras a cuotas: T5 no dice si «Menos intereses» se esconde con ₡0.
K. P1 B esconde también pay_int_done y pay_int_eq («la deuda no baja»): decirlo en P1.
L. t65-p27: fijar «a 440 en dos» puede fallar con la letra angosta; medir «una línea si cabe».
M. P5: tip05 («de julio a diciembre de 2026») también queda vieja en enero.
N. «Pagadas 3 de 3» sin ✓: quizá merece pregunta en vez de nota.
O. El B de P2 y P3 («decime cuál») pide más que una letra.
