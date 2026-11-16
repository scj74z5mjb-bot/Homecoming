"""Referencia aparte para 6bn.7 y 6bn.9, escrita desde el texto del spec (71b0bb94), con fracciones, sin el código de la app.
Lee la salida de dif6bn9.py. De la app solo toma: qué deuda nombra la sugerencia (extraTarget()||targetDebt(), C33, sin cambio en este diff)
y su «lo que falta» (wiNeed, el de 6bn.2, que ya revisé con el control de 1,032 estados). Todo lo demás sale del estado guardado.
 6bn.7: deuda = min(round(saldo), round(resto×7÷10), lo que falta); Para vos = resto − deuda; sin fila «A …» si deuda = 0.
 6bn.9: sobra = round(resto×7÷10) − deuda (solo con deuda); falta = round(max(0, 3×básico − ahorro)) − ahorro sugerido;
        sale «Lo que sobra» si sobra > 0 y falta > 0; con «A tu ahorro»: pasa = min(sobra, falta), ahorro + pasa, Para vos − pasa.
Desde 2cad764c (spec f0af570d): (a) ya no pide deuda (sin deudas, deuda = 0 y sobra todo el 70 %), el rótulo lleva el monto de sobra
y en inglés dice «The rest». Con SPEC=71b se usa la regla de 71b0bb94 (con deuda) y el rótulo sin monto.
Uso: [SPEC=71b] python3 ref9.py dif9.jsonl"""
import os
V71 = os.environ.get('SPEC') == '71b'
import json, sys, math
from fractions import Fraction as F
from collections import Counter
rnd = lambda x: math.floor(F(x) + F(1, 2))
C = Counter(); ej = {}
def nota(k, rid, info=None):
    C[k] += 1
    if len(ej.setdefault(k, [])) < 5: ej[k].append((rid, info))
def monto(s):
    if s is None or '.' in s.replace(',', ''): return ('raro', s)
    d = ''.join(ch for ch in s if ch.isdigit()); return int(d) if d else ('raro', s)
ES = {'fund': ('A tu ahorro', 'To your savings'), 'you': ('Para vos', 'For you')}
for l in open(sys.argv[1]):
    r = json.loads(l); rid = r['id']
    if 'excepcion' in r: nota('excepcion', rid, r['excepcion']); continue
    if r['err']: nota('errores_consola', rid, r['err'][:2])
    C['estados'] += 1
    est, col = r['est'], r['col']; ap = col['ap']
    en = est.get('lang') == 'en'; L = 1 if en else 0
    if ap is None:
        C['sin_sugerencia'] += 1
        if r['R'] is not None: nota('F_hoja_con_sugerencia_sin_aguiOk', rid)
        continue
    A = rnd(F(str(est['aguinaldo']))); ess = F(str(est.get('essentials') or 0)); fb = F(str((est.get('fund') or {}).get('balance') or 0))
    nf = max(F(0), 3 * ess - fb)
    toFund = rnd(min(nf, F(rnd(F(A) / 2)))); rest = A - toFund; t70 = rnd(F(rest) * F(7, 10))
    tgs = [d for d in col['debts'] if d['name'] == ap['tg']] if ap['tg'] else []
    if ap['tg'] and len(tgs) != 1: nota('nombre_repetido', rid); continue
    tg = tgs[0] if tgs else None
    deuda = min(rnd(F(str(tg['bal']))), t70, tg['need']) if tg else 0
    youR = rest - deuda
    sobra = (t70 - deuda if tg else 0) if V71 else t70 - deuda
    falta = rnd(nf) - toFund
    pick = sobra > 0 and falta > 0
    pasa = min(sobra, falta) if pick else 0
    fila = [('fund', toFund)] + ([('debt', deuda)] if tg and deuda > 0 else []) + [('you', youR)]
    filaT = [('fund', toFund + pasa)] + ([('debt', deuda)] if tg and deuda > 0 else []) + [('you', youR - pasa)]
    def comp(h, esp, modo):
        if h is None: nota(f'F_{modo}_sin_hoja', rid); return
        got = h['rows']
        if len(got) != len(esp): nota(f'F_{modo}_filas_distintas', rid, (got, esp)); return
        for (lab, v), (k, e) in zip(got, esp):
            if k == 'debt':
                ok_l = lab == ('To ' if en else 'A ') + tg['name']
            else:
                ok_l = lab == ES[k][L]
            if not ok_l: nota(f'F_{modo}_rotulo', rid, (lab, k))
            if monto(v) != e: nota(f'F_{modo}_monto_{k}', rid, (v, int(e), dict(A=A, toFund=toFund, rest=rest, t70=t70, deuda=deuda, sobra=sobra, falta=falta)))
        s = sum(monto(v) for _, v in got if isinstance(monto(v), int))
        if s != A: nota(f'F_{modo}_suma_no_es_A', rid, (s, A))
        if any(isinstance(monto(v), int) and monto(v) < 0 for _, v in got): nota(f'F_{modo}_negativo', rid)
    pre = est.get('aguiSobra') == 'fund' and pick   # el estado ya trae «A tu ahorro» elegido: la hoja abre con T
    comp(r['R'], filaT if pre else fila, 'R'); comp(r['T'], filaT, 'T')
    # «Lo que sobra»: cuándo sale, rótulo, botones, marcado
    pr, pt = r['R'].get('pick'), r['T'].get('pick')
    if bool(pr) != pick: nota('F_lo_que_sobra_sale_distinto', rid, (bool(pr), pick, sobra, falta))
    if pick and pr and pt:
        C['con_lo_que_sobra'] += 1
        if r['T_modo'] != 'tocado': nota('F_no_se_toco', rid)
        if pr['label'] != (("What's left" if V71 else 'The rest') if en else 'Lo que sobra'): nota('F_rotulo_lo_que_sobra', rid, pr['label'])
        if not V71:
            if monto(pr.get('monto')) != sobra: nota('F_monto_del_rotulo_no_es_sobra', rid, (pr.get('monto'), sobra))
            if monto(pt.get('monto')) != sobra: nota('F_monto_del_rotulo_cambia_al_tocar', rid, (pt.get('monto'), sobra))
            if sobra != pasa: nota('H_rotulo_dice_sobra_pero_se_mueve_menos', rid, (int(sobra), int(pasa)))
        if [b[1] for b in pr['btn']] != ['you', 'fund'] or [b[0] for b in pr['btn']] != [ES['you'][L], ES['fund'][L]]: nota('F_botones', rid, pr['btn'])
        if [b[2] for b in pr['btn']] != (['false', 'true'] if pre else ['true', 'false']) or [b[2] for b in pt['btn']] != ['false', 'true']: nota('F_marcado', rid, (pr['btn'], pt['btn']))
        if not r['T'].get('abierta'): nota('F_hoja_se_cerro', rid)
        if r['T'].get('guardado') != 'fund': nota('F_no_se_guardo', rid, r['T'].get('guardado'))
        if falta < sobra: C['tope_3_meses_manda'] += 1
        elif falta == sobra: C['tope_igual'] += 1
        else: C['sobra_manda'] += 1
        if pasa <= 1: C['lo_que_sobra_por_1'] += 1
        if (r['T']['rows'][0] and monto(r['T']['rows'][0][1])) > max(toFund, rnd(nf)): nota('F_ahorro_pasa_3_meses', rid)
    elif pt: nota('F_T_con_botones_sin_pick', rid)
    # tope: el ahorro de T nunca pasa de 3 meses (redondeado) ni Para vos baja del 30 %
    if tg and deuda == 0: C['deuda_nombrada_sin_fila'] += 1
    if tg and tg['need'] == 0: C['G2_plan_la_termina'] += 1
    if not col['debts']:
        C['sin_deudas'] += 1
        if pr and V71: nota('F_sin_deudas_con_lo_que_sobra', rid)
        if pr: C['sin_deudas_con_lo_que_sobra'] += 1
        if t70 > 0 and falta > 0: C['sin_deudas_que_saldria_con_H1'] += 1
    # vieja (c9643d7c) contra nueva sin elegir: solo cambia donde «restando» muerde
    v = r['vieja']
    if v:
        vd = {('debt' if i not in (0, len(v['rows']) - 1) else ('fund' if i == 0 else 'you')): monto(x) for i, (_, x) in enumerate(v['rows'])}
        viejo_d = min(rnd(F(str(tg['bal']))), t70) if tg else 0
        if viejo_d != vd.get('debt', 0): nota('F_vieja_no_es_C15', rid, (vd, viejo_d))
        muerde = tg is not None and tg['need'] < viejo_d
        if muerde:
            C['restando_muerde'] += 1
            if youR - vd['you'] != viejo_d - tg['need']: nota('F_muerde_pero_no_pasa_a_vos', rid)
            if tg['need'] == 0: C['restando_muerde_quita_la_fila'] += 1
        elif not pre and [x for _, x in v['rows']] != [x for _, x in r['R']['rows']]: nota('F_cambia_sin_que_muerda', rid, (v['rows'], r['R']['rows']))
for k in sorted(C): print(f'{k}: {C[k]}')
for k in sorted(ej):
    if k.startswith('F_') or k in ('excepcion', 'errores_consola', 'nombre_repetido'):
        print('##', k); [print('   ', x) for x in ej[k]]
