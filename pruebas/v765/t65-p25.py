"""t65-p25 · spec 6n.9 a, b, c, e y el anexo A (P25; LENGUAJE 19: «los textos reducidos todos queda super»): las claves del anexo A.

Entran las 59. wz2_h (n.º 44) entró con la A de 65-P4 (Wilmer, 20 oct): la pregunta corta, sin «{mins}» (la cajita del paso 2 la mide t65-p2wz).
Las 7 frases del paso 4 (6n.9 g) las mide t65-p25g; «Hoy todavía debés…» y «Tu deuda» (6n.9 d), t65-p25d.

Qué mide:
  - el diccionario: cada una de las 59 claves dice, en español y en inglés, lo del anexo A letra por letra (el «**…**» del spec es <strong>);
    st_ess_b (próximos pasos) no cambia (65-Q6); «¿Cuál me conviene?» (why_h) y ob_name_q no cambian (6n.9 b, c);
    ninguna clave empieza con «px_» y ninguna está vacía (6n.1 a, c); paridad 1:1;
  - en pantalla, en español y en inglés: la hoja de lo básico (Tu plata › «Lo básico») lleva ess_sheet_b como frase de arriba y ess_help y
    ess_help2 nuevos debajo; «Usé» lleva «Para eso está.»; «Ya pagué» tiene el rótulo «Total pagado» y la bajada nueva; los próximos pasos de Hoy
    siguen diciendo st_ess_b.
Control: el diccionario carga; las hojas abren.
Con la v7.64 falla: están los textos largos y no existe ess_sheet_b.
Mutante que tiene que agarrar: una clave vacía en vez de quitar la línea.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, EST, estado, deuda, a_pestana, diccionario, esperar, js, t, texto_hoja, cerrar_hoja, limpio  # noqa: E402

# ---------------------------------------------------------------- del spec, anexo A
ANEXO_ES = {
    'demo_base_b': 'La más pequeña es también la más cara.',
    'demo_cards_b': 'Una tarjeta al 36% y un préstamo sin intereses: primero la más cara.',
    'demo_cuotas_b': 'Una tarjeta al 36% y cuatro compras a cuotas sin intereses.',
    'demo_house_b': 'Con pólizas y un microcrédito al 51,5%.',
    'demo_small_b': 'Cinco deudas pequeñas: la más pequeña primero da victorias rápidas.',
    'demo_split_b': 'El orden cambia cuál cae primero. Miralo en «Revisar mi plan».',
    'demo_tight_b': 'Apenas alcanza para los pagos.',
    'set_demo_hint': 'Estás viendo datos de ejemplo. Elegí otro caso para ver cómo cambia el plan. Lo que cambiaste en el ejemplo se reemplaza.',
    'set_demo_hint_own': 'Cargar un ejemplo reemplaza tus datos: antes tocá «Descargar respaldo», más abajo. Con «Restaurar un respaldo» volvés a lo tuyo.',
    'dh_row': 'Bajó {principal} · intereses {cost}',
    'dh_row_ins': 'Bajó {principal} · intereses y pólizas {cost}',
    'dh_row_extra': 'Pago extra: todo a la deuda',
    'ess_help': 'Lo que ya está en Deudas, no lo sumés aquí.',
    'ess_help2': 'Lo de vez en cuando va en los gastos del año.',
    'ess_sheet_b': 'Casa, comida, pasajes, recibos, salud, estudio y cuido. Con eso sabemos cuánto te queda.',
    'extra_tip': 'Te sugiero {name}: terminás antes.',
    'f_total': 'Total pagado',
    'fl_empty': 'Nada anotado todavía.',
    'fl_start_sub': 'Antes de anotar',
    'ob_h1hint': 'Tarjetas, préstamos, todo junto. Aproximado sirve.',
    'ob_h2hint': 'Todas juntas, en un mes normal.',
    'ob_h3hint': 'Salario, pensión, alquileres o tu negocio.',
    'ob_h3note': 'Quincena: sumá las dos. Si cambia, poné un mes flojo.',
    'ob_q2': '¿Cuánto pagás al mes a tus deudas?',
    'ob_reveal_hint': 'Empezamos con un solo total y una tasa de 20% al año. Después lo separás en Deudas.',
    'ob_reveal_worth': 'Tu saldo es información, no tu valor. Cada pago trae horas de vuelta a casa.',
    'ob_reveal_worth_name': '{name}, tu saldo es información, no tu valor. Cada pago trae horas de vuelta a casa.',
    'pay_hint_cuo': 'Sin intereses: todo lo que pagás baja la deuda.',
    'pay_preview': 'Bajan <strong>{principal}</strong> de {name}: <strong>{hours} h</strong> a casa.',
    'prog_sub': 'Solo cuenta lo que baja tu saldo, sin intereses ni pólizas.',
    'sh_extra_sub': 'Pago extra que ya hiciste. Guardar para lo básico también vale.',
    'sh_pay_sub': 'Homecoming nunca mueve plata, solo anota.',
    'sh_whatif_sub': 'Nada se guarda.',
    'sh_fund_use_sub': 'Para eso está.',
    'sh_budget_freed': 'Incluye {freed} de {name}, que ya está en cero. Bajarlo alarga el plan.',
    'sh_budget_freed_many': 'Incluye {freed} de deudas que ya están en cero. Bajarlo alarga el plan.',
    'sh_budget_sub': 'Tus pagos suman {mins} al mes. ¿Cuánto más podés pagar?',
    'sh_budget_sub_one_card': 'Tu mínimo es {mins} al mes. ¿Cuánto más podés pagar?',
    'sh_budget_sub_one_loan': 'Tu cuota es {mins} al mes. ¿Cuánto más podés pagar?',
    'wz0_b': '4 pasos, unos 5 minutos.',
    'wz0_need': 'Tené a mano tu estado de cuenta.',
    'wz0_safe': 'Si salís antes, no se cambia nada.',
    'wz1_sub': 'Una por una. Redondeado sirve.',
    'wz2_b': 'Va a una sola deuda a la vez y terminás antes. Si ahora no podés, poné 0.',
    'wz2_b_nz': 'Va a una sola deuda a la vez y terminás antes.',
    'wz2_b_one': 'Así terminás antes. Si ahora no podés, poné\u00a00.',   # 6v8.96 (B091, Wil 29 nov 07:12:35Z)
    'wz2_b_one_nz': 'Así terminás antes.',   # 6v8.96
    'wz3_b': 'Plata guardada para un imprevisto, para que no se vuelva deuda nueva. Empezá con poco; cero también vale.',
    'wz_bal_h': 'Aparece como «saldo actual» o «saldo total».',
    'wz_cuo_note': '<strong>Anotala solo si no viene en el pago de tu tarjeta.</strong>',
    'wz_list_edit_h': 'Tocá una para editarla.',
    'wz_min_card_h': 'El mínimo que te piden este mes.',
    'wz_min_loan_h': 'Tu cuota de cada mes.',
    'wz_type_cuo_h': 'Pagás lo mismo cada mes hasta que se acaba. Con intereses, es Préstamo.',
    'wz_type_h': 'Tarjeta: pago mínimo. Préstamo: cuota fija. Compra a cuotas: sin intereses.',
    'yv_paid_once': 'Pagado ✓ el {date}. Ya no hay que apartar.',
    'yv_paid_year': 'Pagado ✓ el {date}. Volvés a apartar desde {month}.',
    'yv_start': 'Si empezás hoy de cero: {amount} al mes durante {n} meses, hasta {month}.',   # v7.66.1 · spec 6p.8
}
ANEXO_EN = {
    'demo_base_b': 'The smallest is also the most expensive.',
    'demo_cards_b': 'A card at 36% and an interest-free loan: most expensive first.',
    'demo_cuotas_b': 'A card at 36% and four interest-free installment purchases.',
    'demo_house_b': 'With insurance and a microloan at 51.5%.',
    'demo_small_b': 'Five small debts: smallest first gives quick wins.',
    'demo_split_b': 'The order changes which one falls first. See it in “Review my plan”.',
    'demo_tight_b': 'It barely covers the payments.',
    'set_demo_hint': 'You are looking at sample data. Pick another case to see how the plan changes. Whatever you changed in the sample is replaced.',
    'set_demo_hint_own': 'Loading a sample replaces your data: first tap “Download backup”, below. With “Restore a backup” you get yours back.',
    'dh_row': 'Lowered {principal} · interest {cost}',
    'dh_row_ins': 'Lowered {principal} · interest and insurance {cost}',
    'dh_row_extra': 'Extra payment: all to the debt',
    'ess_help': "Don't include anything that's already in Debts.",  # 6v8.101 (B030, Wil 29 nov «Más natural»)
    'ess_help2': 'Once-in-a-while costs go in your yearly costs.',
    'ess_sheet_b': 'Home, food, transport, bills, health, school and childcare. With that we know what you have left.',
    'extra_tip': 'I suggest {name}: you finish sooner.',
    'f_total': 'Total paid',
    'fl_empty': 'Nothing logged yet.',
    'fl_start_sub': 'Before logging',
    'ob_h1hint': 'Cards, loans, everything together. A rough number works.',
    'ob_h2hint': 'All together, in a normal month.',
    'ob_h3hint': 'Salary, pension, rent or your business.',
    'ob_h3note': 'Paid twice a month: add both. If it changes, use a slow month.',
    'ob_q2': 'How much do you pay toward your debts each month?',
    'ob_reveal_hint': 'We start with one total and a 20% yearly rate. You can split it later in Debts.',
    'ob_reveal_worth': 'Your balance is information, not your worth. Every payment brings hours back home.',
    'ob_reveal_worth_name': '{name}, your balance is information, not your worth. Every payment brings hours back home.',
    'pay_hint_cuo': 'No interest: everything you pay lowers the debt.',
    'pay_preview': '<strong>{principal}</strong> comes off {name}: <strong>{hours} h</strong> home.',
    'prog_sub': 'Only what lowers your balance counts, not interest or insurance.',
    'sh_extra_sub': 'Extra payment you already made. Keeping it for essentials is fine too.',
    'sh_pay_sub': 'Homecoming never moves money, it only records.',
    'sh_whatif_sub': 'Nothing is saved.',
    'sh_fund_use_sub': "That's what it's for.",  # 6v8.101 (B029)
    'sh_budget_freed': 'It includes {freed} from {name}, now at zero. Lowering it makes the plan longer.',
    'sh_budget_freed_many': 'It includes {freed} from debts now at zero. Lowering it makes the plan longer.',
    'sh_budget_sub': 'Your payments add up to {mins} a month. How much more can you pay?',
    'sh_budget_sub_one_card': 'Your minimum payment is {mins} a month. How much more can you pay?',
    'sh_budget_sub_one_loan': 'Your installment is {mins} a month. How much more can you pay?',
    'wz0_b': '4 steps, about 5 minutes.',
    'wz0_need': 'Keep your statement at hand.',
    'wz0_safe': 'If you leave early, nothing changes.',
    'wz1_sub': 'One at a time. Rounded is fine.',
    'wz2_b': "It goes to one debt at a time, so you finish sooner. If you can't right now, enter 0.",
    'wz2_b_nz': 'It goes to one debt at a time, so you finish sooner.',
    'wz2_b_one': "That way you finish sooner. If you can't right now, enter\u00a00.",   # 6v8.96
    'wz2_b_one_nz': 'That way you finish sooner.',   # 6v8.96
    'wz3_b': "Money for the unexpected, so it doesn't turn into new debt. Start small; zero is fine too.",  # 6v8.101 (B093)
    'wz_bal_h': 'It shows as “current balance” or “total balance”.',
    'wz_cuo_note': "<strong>Add it only if it's not in your card payment.</strong>",
    'wz_list_edit_h': 'Tap one to edit it.',
    'wz_min_card_h': 'The minimum they ask this month.',
    'wz_min_loan_h': 'Your installment each month.',
    'wz_type_cuo_h': "You pay the same each month until it ends. With interest, it's a Loan.",
    'wz_type_h': 'Card: minimum payment. Loan: fixed installment. Installment purchase: no interest.',
    'yv_paid_once': 'Paid ✓ on {date}. Nothing more to set aside.',
    'yv_paid_year': 'Paid ✓ on {date}. You start setting aside again from {month}.',
    'yv_start': 'If you start from zero today: {amount} a month for {n} months, until {month}.',   # v7.66.1 · spec 6p.8
}
ANEXO_ES['wz2_h'] = '¿Cuánto más podés pagar cada mes?'   # n.º 44, con la A de 65-P4 (20 oct)
ANEXO_EN['wz2_h'] = 'How much more can you pay each month?'
IGUALES = {'es': {'why_h': '¿Cuál me conviene?', 'ob_name_q': '¿Cómo te gustaría que te llame?'},
           'en': {'why_h': 'Which is best for me?', 'ob_name_q': 'What would you like me to call you?'}}


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva()
    d = await diccionario(pg)
    R['ok_control_diccionario'] = bool(d) and len(d['es']) > 500
    if d:
        for lang, A in (('es', ANEXO_ES), ('en', ANEXO_EN)):
            dist = {k: [v, d[lang].get(k)] for k, v in A.items() if d[lang].get(k) != v}
            R[f'info_{lang}_distintas'] = dist
            R[f'ok_{lang}_59_claves_como_el_anexo'] = not dist
            dist2 = {k: [v, d[lang].get(k)] for k, v in IGUALES[lang].items() if d[lang].get(k) != v}
            R[f'info_{lang}_iguales_distintas'] = dist2
            R[f'ok_{lang}_why_h_ob_name_q_iguales'] = not dist2
            # v7.70, spec 6q.5: «px_wk_eb» («Por semana» del PRO, P1 A) es la única «px_» que vuelve
            R[f'ok_{lang}_sin_px_'] = not [k for k in d[lang] if k.startswith('px_') and k != 'px_wk_eb']
            vacias = [k for k, v in d[lang].items() if isinstance(v, str) and not v.strip()]
            R[f'info_{lang}_vacias'] = vacias
            R[f'ok_{lang}_ninguna_vacia'] = not vacias
        R['ok_paridad_es_en'] = set(d['es']) == set(d['en'])
    R['errores_dic'] = errs; await ctx.close()
    for lang in ('es', 'en'):
        A = ANEXO_ES if lang == 'es' else ANEXO_EN
        # la hoja de lo básico, desde la fila de «Tu mes»
        ctx, pg, errs = await nueva(390, 844, est=EST(lang=lang))
        st_ess_b = await t(pg, 'st_ess_b')
        await a_pestana(pg, 'savings')
        await pg.click('#payOrder [data-action=ess]'); await esperar(pg, 650)
        h = await pg.evaluate("()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;const P=[...s.querySelectorAll('p')].map(p=>p.textContent.replace(/[\\u00a0\\u202f]/g,' ').trim()).filter(x=>x);return {P,campo:!!document.getElementById('eEss')}}")
        R[f'info_{lang}_hoja_basico'] = h
        R[f'ok_control_{lang}_hoja_basico_abre'] = bool(h) and h['campo']
        R[f'ok_{lang}_hoja_basico_textos'] = bool(h) and h['P'][:3] == [limpio(A['ess_sheet_b']), limpio(A['ess_help']), limpio(A['ess_help2'])]
        R[f'ok_{lang}_hoja_basico_sin_st_ess_b'] = bool(h) and st_ess_b not in h['P']
        await cerrar_hoja(pg)
        # «Usé»
        await a_pestana(pg, 'progress')   # v7.83 · spec 6z.1: «Agregué» y «Usé» están en la tarjeta del ahorro de Progreso
        await pg.click('#view [data-action=fund][data-k=use]'); await esperar(pg, 650)
        u = await pg.evaluate("()=>{const s=document.getElementById('sheet');const h=s&&s.querySelector('h3');const x=h&&h.nextElementSibling;return x?x.textContent.trim():null}")
        R[f'info_{lang}_use'] = u
        R[f'ok_{lang}_use_bajada'] = u == A['sh_fund_use_sub']
        await cerrar_hoja(pg)
        # «Ya pagué» desde Hoy
        await a_pestana(pg, 'today')
        await pg.click('#view [data-action=pay] >> nth=0'); await esperar(pg, 700)
        y = await pg.evaluate("()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;const l=s.querySelector('label[for=pTotal]');return {rotulo:l?l.textContent.trim():null,texto:s.innerText.replace(/[\\u00a0\\u202f]/g,' ')}}")
        R[f'info_{lang}_ya_pague'] = y and y['rotulo']
        R[f'ok_control_{lang}_ya_pague_abre'] = bool(y) and y['rotulo'] is not None
        R[f'ok_{lang}_ya_pague_total_pagado'] = bool(y) and y['rotulo'] == A['f_total']
        R[f'ok_{lang}_ya_pague_bajada'] = bool(y) and limpio(A['sh_pay_sub']) in y['texto']
        R[f'errores_{lang}'] = errs; await ctx.close()
        # los próximos pasos de Hoy siguen con st_ess_b (65-Q6): sin lo básico
        ctx, pg, errs = await nueva(390, 844, est=EST(lang=lang, essentials=0))
        await a_pestana(pg, 'today')
        v = await pg.evaluate("()=>document.getElementById('view').innerText.replace(/[\\u00a0\\u202f]/g,' ')")
        R[f'ok_{lang}_proximos_pasos_siguen_con_st_ess_b'] = limpio(st_ess_b) in v
        R[f'errores_{lang}_pasos'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p25', caso)
