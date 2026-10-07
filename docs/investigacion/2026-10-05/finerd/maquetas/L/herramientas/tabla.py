# Genera la tabla de textos de NOTAS (pantalla | hoy | propuesto es | en | por qué) desde keysL.py y el diccionario de v7.57.
import re, sys
sys.path.insert(0, '.')
from keysL import K
SP = '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad'
L = open(SP + '/maq-v757/index.sinwebp.html', encoding='utf-8').read().split('\n')
i0 = next(i for i, l in enumerate(L) if l.startswith('const I18N={')); ies = next(i for i in range(i0, len(L)) if L[i].startswith('es:{')); ien = next(i for i in range(ies, len(L)) if L[i].startswith('en:{'))
es = '\n'.join(L[ies:ien])
def orig(k):
    m = re.search(r'(?<![\w])' + k + r':"((?:[^"\\]|\\.)*)"', es); return m.group(1) if m else None
def limpia(s): return re.sub(r'<[^>]+>', '', s).replace('|', '/').replace('\\"', '"')
R = [  # (pantalla, hoy (clave: o texto), clave px_, por qué)
 ('Bienvenida, opciones 1 y 3', 'ob_privacy', 'px_priv', 'Dice dónde quedan los datos (tu teléfono) y es una palabra más corta. Sigue diciendo que no hace falta cuenta.'),
 ('Bienvenida, opción 2', '(una frase)', 'px_b2_a_l', 'Cuatro cajitas con cifra en vez de dos frases: lo que te pedimos y lo que no. Las cuatro juntas dicen lo mismo que «No necesitás cuenta. Tus datos financieros se quedan con vos.»'),
 ('Bienvenida, opción 2', '', 'px_b2_a_n', ''), ('Bienvenida, opción 2', '', 'px_b2_b_l', ''), ('Bienvenida, opción 2', '', 'px_b2_b_n', 'El «2 minutos» es una estimación mía, no medida (ver preguntas).'),
 ('Bienvenida, opción 2', '', 'px_b2_c_l', ''), ('Bienvenida, opción 2', '', 'px_b2_c_n', ''), ('Bienvenida, opción 2', '', 'px_b2_d_l', ''), ('Bienvenida, opción 2', '', 'px_b2_d_n', ''),
 ('Bienvenida, opción 3', 'ob_h1', 'px_b3_h', 'La pregunta que la app responde, con las palabras de la bienvenida de hoy («horas de tu vida»). Reemplaza el lema; el lema «Tu ritmo. Tu plan.» no aparece en esta opción (ver preguntas).'),
 ('Bienvenida, opción 3', 'ob_lead', 'px_b3_b', 'Dice cuánto se pide antes de empezar, en 5 palabras (hoy son 18).'),
 ('Nombre', 'ob_name_q', 'px_ob_name_q', 'De 6 a 3 palabras.'),
 ('Nombre', 'ob_name_hint', 'px_ob_name_hint', 'Se quita sin reemplazo: «Saltar» y la etiqueta «Nombre o apodo» ya dicen que es opcional, y el saludo «Hola, …» dice para qué.'),
 ('Pregunta 1 · cuánto debés', 'ob_h1hint', 'px_ob_h1hint', 'De 16 a 7 palabras. «Después lo podés separar por deuda» se dice en la pantalla de las horas.'),
 ('Pregunta 2 · cuánto pagás', 'ob_q2', 'px_ob_q2', '«En total» sobra: la ayuda dice «todas juntas».'),
 ('Pregunta 2 · cuánto pagás', 'ob_h2hint', 'px_ob_h2hint', 'De 11 a 6 palabras.'),
 ('Pregunta 3 · cuánto te llega', 'ob_h3hint', 'px_ob_h3hint', 'De 15 a 6 palabras: la lista de fuentes sin repetir la pregunta.'),
 ('Pregunta 3 · cuánto te llega', 'ob_h3note', 'px_ob_h3note', 'De 14 a 10 palabras; misma regla (quincena y mes flojo).'),
 ('Tus horas', 'ob_reveal_body', '(cajitas)', 'Se quita la frase «{deuda}, a {hora} la hora de trabajo»: la dicen dos cajitas, «Debés en total» (clave que ya existía) y «Tu hora de trabajo» (px_rev_hour, abajo).'),
 ('Tus horas', '', 'px_rev_hour', 'Rótulo de la segunda cajita.'),
 ('Tus horas', 'ob_reveal_worth', 'px_ob_reveal_worth', 'De 19 a 14 palabras. Misma idea: el saldo es información, no tu valor. Es un texto tuyo: ver preguntas.'),
 ('Tus horas', 'ob_reveal_worth_name', 'px_ob_reveal_worth_name', 'Igual que la anterior, con el nombre.'),
 ('Tus horas', 'ob_reveal_hint', 'px_ob_reveal_hint', 'De 25 a 16 palabras. Se queda lo que decide: un solo total y una tasa supuesta de 20 % al año. Se quita «y en Ajustes, lo básico».'),
 ('Armá tu plan · intro', 'wz0_b', 'px_wz0_b', 'De 20 a 5 palabras; el título «Vamos paso a paso» ya dice lo demás.'),
 ('Armá tu plan · intro', 'wz0_need', 'px_wz0_need', 'De 11 a 6 palabras.'),
 ('Armá tu plan · intro', 'wz0_safe', 'px_wz0_safe', 'De 9 a 7 palabras. Se queda: que salir no cambia nada ayuda a decidir.'),
 ('Paso 1 · tus deudas', 'wz1_sub', 'px_wz1_sub', 'De 7 a 5 palabras.'),
 ('Paso 1 · tus deudas', 'wz_list_edit_h', 'px_wz_list_edit_h', 'De 5 a 4 palabras.'),
 ('Paso 1 · tus deudas', 'wz_type_h', 'px_wz_type_h', 'De 24 a 11 palabras: una idea por tipo. Las otras dos ayudas del tipo («Compra a cuotas», «Préstamo») ya eran cortas.'),
 ('Paso 1 · tus deudas', 'wz_bal_h', 'px_wz_bal_h', 'De 14 a 7 palabras.'),
 ('Paso 1 · tus deudas', 'wz_min_card_h', 'px_wz_min_card_h', 'De 9 a 6 palabras.'),
 ('Paso 1 · tus deudas', 'wz_min_loan_h', 'px_wz_min_loan_h', 'De 7 a 4 palabras.'),
 ('Paso 2 · tu pago al mes', 'wz2_fact', 'px_wz2_counted', 'La frase «Tus pagos suman ₡X al mes. Eso ya está contado.» pasa a una cajita (rótulo «Tus pagos», el monto y esta línea). Con una sola deuda el rótulo es «Tu mínimo» o «Tu cuota» (claves que ya existían).'),
 ('Paso 2 · tu pago al mes', 'wz2_h', 'px_wz2_h', 'Se quita «además de esos ₡X»: la cajita de arriba ya lo muestra.'),
 ('Paso 2 · tu pago al mes', 'wz2_b', 'px_wz2_b', 'De 25 a 16 palabras. Se queda «poné 0»: es lo que deja avanzar a quien no puede.'),
 ('Paso 2 · tu pago al mes', 'wz2_b_one', 'px_wz2_b_one', 'De 18 a 11 palabras.'),
 ('Paso 2 · tu pago al mes', 'wz2_b_nz', 'px_wz2_b_nz', 'De 15 a 10 palabras (cuando 0 no deja pasar).'),
 ('Paso 2 · tu pago al mes', 'wz2_b_one_nz', 'px_wz2_b_one_nz', 'De 9 a 5 palabras.'),
 ('Paso 3 · ahorro', 'wz3_b', 'px_wz3_b', 'De 30 a 17 palabras. Se quita «una semana de lo básico, después un mes» (queda «Empezá con poco»).'),
 ('Paso 3 · ahorro', 'wz3_free', '(cajita)', 'La frase «Te quedan ₡X al mes para todo lo demás.» pasa a una cajita con claves que ya existían: «Lo que te queda», el monto, «al mes». Se pierde «para todo lo demás» (el rótulo ya lo dice).'),
 ('Paso 4 · cómo pagar', 'wz4_why_aval', 'px_wz4_why_aval', 'De 21 a 17 palabras. Se queda la cifra que decide (lo que ahorrás).'),
 ('Paso 4 · cómo pagar', 'wz4_why_aval_tiny', 'px_wz4_why_aval_tiny', 'De 14 a 11 palabras.'),
 ('Paso 4 · cómo pagar', 'wz4_why_aval_costs', 'px_wz4_why_aval_costs', 'De 19 a 17 palabras.'),
 ('Paso 4 · cómo pagar', 'wz4_why_snow', 'px_wz4_why_snow', 'De 27 a 25 palabras: «Empezar por la más cara te ahorraría» pasa a «La más cara te ahorraría».'),
 ('Paso 4 · cómo pagar', 'wz4_why_snow_costs', 'px_wz4_why_snow_costs', 'De 18 a 16 palabras.'),
 ('Paso 4 · cómo pagar', 'wz4_why_snow_cheaper', 'px_wz4_why_snow_cheaper', 'De 18 a 15 palabras.'),
 ('Paso 4 · cómo pagar', 'wz4_why_equal', 'px_wz4_why_equal', 'De 16 a 15 palabras.'),
 ('Paso 4 · cómo pagar', 'wz4_why_first', 'px_wz4_why_first', 'De 11 a 10 palabras.'),
 ('Paso 5 · tu plan', 'wz5_change', 'px_wz5_change', 'De 9 a 6 palabras.'),
 ('¿Cuál me conviene?', 'why_aval_a', 'px_why_aval_a', 'De 11 a 8 palabras, y las dos líneas quedan paralelas («Primero la más cara» / «Primero la más pequeña»).'),
 ('¿Y si…?', 'sh_whatif_sub', 'px_sh_whatif_sub', 'De 8 a 3 palabras: el título «¿Y si…?» ya dice que es mirar.'),
 ('¿Y si…? pago extra', 'wi_extra_how', 'px_wi_extra_how', 'De 24 a 17 palabras.'),
 ('¿Y si…? pago extra', 'wi_extra_r', 'px_wi_goes', 'La frase larga con dos cifras («Terminás X antes y pagás Y menos de intereses») pasa a dos cajitas, y queda una línea: a qué deuda va.'),
 ('¿Y si…? pago extra', 'wi_extra_paid1', 'px_wi_paid1', 'Cuando alcanza para una deuda: una línea corta más las cajitas.'),
 ('¿Y si…? pago extra', 'wi_extra_paidn', 'px_wi_paidn', 'Igual, para varias.'),
 ('¿Y si…? pago extra', 'wi_extra_spill', 'px_wi_spill', 'Dónde va el resto.'),
 ('¿Y si…? pago extra', 'wi_extra_all', 'px_wi_all', 'Cuando alcanza para todas.'),
 ('¿Y si…? pago extra', 'wi_extra_all', 'px_wi_all_rest', 'Lo que sobra cuando alcanza para todas.'),
 ('¿Y si…? pago extra', 'wi_extra_gain_same', 'px_wi_same', 'Cuando el mes final no cambia, se dice una vez, en pequeño, debajo de las cajitas.'),
 ('¿Y si…? cajitas', '(frases con cifras)', 'px_wi_sooner', 'Rótulo de cajita: cuántos meses antes.'),
 ('¿Y si…? cajitas', '', 'px_wi_int', 'Rótulo: intereses que te ahorrás.'),
 ('¿Y si…? aumento', 'wi_raise_r', 'px_wi_more', 'La frase de 27 palabras pasa a cuatro cajitas: más al mes, va al plan, para vos, terminás antes.'),
 ('¿Y si…? aumento', '', 'px_wi_plan', ''), ('¿Y si…? aumento', '', 'px_wi_yours', ''),
 ('¿Y si…? gasto sorpresa', 'wi_surprise_cover', 'px_wi_cover_t', 'Cuando el ahorro lo cubre: una línea y dos cajitas («Te quedan», «Alcanzan para»).'),
 ('¿Y si…? gasto sorpresa', '', 'px_wi_left', ''), ('¿Y si…? gasto sorpresa', '', 'px_wi_lasts', ''), ('¿Y si…? gasto sorpresa', '', 'px_wi_of_ess', ''),
 ('¿Y si…? gasto sorpresa', 'wi_surprise_part', 'px_wi_cover', 'Cuando no alcanza: tres cajitas («Tu ahorro cubre», «Sale de tus pagos», «Terminás después»); se quita «Para eso está el ahorro».'),
 ('¿Y si…? gasto sorpresa', '', 'px_wi_rest', ''), ('¿Y si…? gasto sorpresa', '', 'px_wi_later', ''),
 ('¿Y si…? pierdo el trabajo', 'wi_job_r', 'px_wi_job_t', 'De 47 a 23 palabras; se queda lo que ayuda a decidir (hablar con el banco antes de fallar un pago). El tiempo que dura el ahorro pasa a una cajita.'),
 ('¿Y si…? pierdo el trabajo', '', 'px_wi_job_sub', ''),
]
usadas = set(r[2] for r in R)
faltan = [k for k in K if k not in usadas]
print('| Pantalla | Hoy (es) | Propuesto (es) | Propuesto (en) | Por qué |'); print('|---|---|---|---|---|')
def nw(x): return len(re.sub(r'<[^>]+>', '', x).split())
for pan, hoy, k, por in R:
    o_ = orig(hoy) if hoy else None
    if o_ is not None and k in K and 'palabras' not in por.replace('en 5 palabras (hoy son 18)', ''):
        por = (por + ' ' if por else '') + '(%d a %d palabras.)' % (nw(o_), nw(K[k][0]))
    if o_ is not None and k in K:
        por = re.sub(r'De \d+ a \d+ palabras', 'De %d a %d palabras' % (nw(o_), nw(K[k][0])), por)
        por = re.sub(r'en \d+ palabras \(hoy son \d+\)', 'en %d palabras (hoy son %d)' % (nw(K[k][0]), nw(o_)), por)
    h = limpia(orig(hoy) or hoy) if hoy else ''
    if hoy and hoy.startswith('('): h = hoy
    es_, en_ = (K[k] if k in K else ('(cajitas)', ''))
    print('| %s | %s | %s | %s | %s |' % (pan, h or '—', limpia(es_) if es_ != '' else '*(se quita)*', limpia(en_) if es_ != '' else '*(removed)*', por or ''))
print('\nSIN FILA:', faltan, file=sys.stderr)
