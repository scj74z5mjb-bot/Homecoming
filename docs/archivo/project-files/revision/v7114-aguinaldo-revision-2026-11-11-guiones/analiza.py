"""Lee la salida de dif6bn2.py y clasifica cada estado.
afectado = alguna deuda con fila del mes sin pagar y 0.005 < r < 1 (la v7.113 da 1 y la v7.114 da 0).
Reglas que se comprueban:
 R1 · wiNeed cambia SOLO en esas deudas (y en ninguna sin fila: H6).
 R2 · en un estado no afectado, todo lo leído es igual en las dos versiones (pantallas, aguinaldo, extra, ¿Y si…?).
 R3 · en un estado afectado, targetDebt, el orden, las filas y el texto de las 4 pestañas son iguales; solo pueden cambiar extraTarget,
      moreNobody, la sugerencia del aguinaldo, la deuda marcada en «Anotar un pago extra» y ¿Y si…? «Pongo un pago extra».
 R4 · en un estado afectado, la v7.114 no nombra (extraTarget, aguinaldo, extra marcada) una deuda «terminada» (fila del mes y r < 1).
 R5 · comprobación aparte (fracciones, sin la app): la deuda «terminada» de verdad termina con su fila: saldo de inicio del mes + interés al céntimo
      (saldo × tasa ÷ 1200) + póliza − la fila ≤ ₡1 (solo deudas sin pagos este mes, donde el saldo de inicio es el de hoy)."""
import json, sys, math
from fractions import Fraction as F
from collections import Counter
recs = [json.loads(l) for l in open(sys.argv[1])]
C = Counter(); ej = {}
def nota(k, rid, info=None):
    C[k] += 1
    ej.setdefault(k, []).append((rid, info)) if len(ej.get(k, [])) < 6 else None
for r in recs:
    a, b = r.get('v113', {}), r.get('v114', {})
    if 'excepcion' in a or 'excepcion' in b:
        nota('excepcion', r['id'], (a.get('excepcion'), b.get('excepcion'))); continue
    if r['v113_err'] or r['v114_err']:
        nota('errores_consola', r['id'], (r['v113_err'][:2], r['v114_err'][:2]))
    C['estados'] += 1
    da = {d['id']: d for d in a['debts']}; db = {d['id']: d for d in b['debts']}
    afect = []
    for i, d in db.items():
        x = d['x']; r113 = da[i]['need']; r114 = d['need']
        fin = x is not None and not x['paid'] and 0.005 < d['r'] < 1
        if r113 != r114:
            if fin and r113 == 1 and r114 == 0:
                afect.append(d['name'])
            else:
                nota('R1_falla_wiNeed_cambia_fuera_de_la_regla', r['id'], (d['name'], x, d['r'], r113, r114))
        if x is None and d['live']:
            C['deudas_vivas_sin_fila'] += 1
            if d['bal'] < 1: C['H6_centimos_sin_fila'] += 1; nota('H6_visto', r['id'], (d['name'], d['bal'], r113, r114))
        if fin and r113 == r114 == 0:
            C['terminada_ya_0_en_las_dos'] += 1
    fins_all = {d['name'] for d in b['debts'] if d['x'] is not None and not d['x']['paid'] and d['r'] < 1 and d['live']}
    for nm, k in (((b.get('agui') or {}).get('tg'), 'agui'), (b.get('extraMarcada'), 'extraMarcada')):
        if nm in fins_all:
            vis = '' if k != 'agui' else ('_hoja_la_muestra' if ('A ' + nm + ' ') in (b.get('hojaAgui') or '') else '_hoja_sin_fila')
            nota('G2_v114_' + k + '_nombra_una_que_el_plan_termina' + ('_moreNobody' if b.get('moreNobody') else '_HAY_OTRA') + vis, r['id'], (nm, b.get('targetDebt'), b.get('hojaAgui')))
            if k == 'agui' and (a.get('agui') or {}).get('tg') == nm: C['G2_igual_en_v113'] += 1
    camb = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k) and k != 'debts')
    tabs_c = [t for t in a.get('tabs', {}) if a['tabs'].get(t) != b['tabs'].get(t)]
    # R6 · C15 con fracciones, sin la app: «A tu ahorro» y «A {name}» de la v7.114
    ag = b.get('agui')
    if ag:
        est = r['est']; rnd = lambda x: math.floor(x + F(1, 2))
        A = rnd(F(str(est.get('aguinaldo', 0)))); ess = F(str(est.get('essentials', 0) or 0)); fb = F(str((est.get('fund') or {}).get('balance', 0) or 0))
        tf = rnd(min(max(F(0), 3 * ess - fb), F(rnd(F(A) / 2))))
        C['R6_medidas'] += 1
        if ag['toFund'] != tf: nota('R6_toFund_distinto_de_C15', r['id'], (float(3 * ess - fb), ag['toFund'], tf))
        tgs = [d for d in b['debts'] if d['name'] == ag.get('tg')]
        if len(tgs) == 1:
            td = min(rnd(F(str(tgs[0]['bal']))), rnd(F(A - ag['toFund']) * F(7, 10)))
            if ag['toDebt'] != td: nota('R6_toDebt_distinto_de_C15', r['id'], (ag['toDebt'], td))
    if not afect:
        C['no_afectados'] += 1
        if camb:
            a_ag = a.get('agui') or {}; rest13 = (a_ag.get('A') or 0) - (a_ag.get('toFund') or 0)
            if set(camb) <= {'agui', 'hojaAgui'} and not tabs_c and (F(rest13) * F(7, 10)).denominator == 2 and (b.get('agui') or {}).get('toDebt') == a_ag.get('toDebt') + 1:
                nota('R2_cambio_de_6bn1_empate_0_7', r['id'], (rest13, a_ag.get('toDebt'), b['agui']['toDebt']))
            else:
                nota('R2_falla_cambia_sin_estar_afectado', r['id'], camb + tabs_c)
    else:
        C['afectados'] += 1
        prohib = [k for k in camb if k not in ('extraTarget', 'moreNobody', 'agui', 'hojaAgui', 'extraMarcada', 'ysi', 'ysiChips')]
        if prohib: nota('R3_falla_cambia_algo_prohibido', r['id'], prohib)
        for k in camb: C['afectado_cambia_' + k] += 1
        fins = {d['name'] for d in b['debts'] if d['x'] is not None and not d['x']['paid'] and d['r'] < 1 and d['live']}
        for k, v in (('extraTarget', b.get('extraTarget')), ('agui', (b.get('agui') or {}).get('tg')), ('extraMarcada', b.get('extraMarcada'))):
            if v in fins:
                nota('R4_v114_nombra_terminada_' + k, r['id'], (v, b.get('moreNobody'), b.get('targetDebt')))
        # ¿Y si…? números: compara las cajitas de intereses y meses (lo que no es el nombre)
        for m in b.get('ysi', {}):
            ta, tb = a.get('ysi', {}).get(m), b['ysi'][m]
            if ta != tb:
                import re
                na = re.findall(r'(Terminás antes [^.]*?meses?|Menos intereses ₡[\d,]+|Más intereses ₡[\d,]+)', ta or '')
                nb = re.findall(r'(Terminás antes [^.]*?meses?|Menos intereses ₡[\d,]+|Más intereses ₡[\d,]+)', tb or '')
                if na != nb: nota('ysi_cifras_cambian', r['id'], (m, ta, tb))
                else: C['ysi_solo_texto_cambia'] += 1
        # R5 independiente
        est = r['est']; hoy = r['hoy'][:7]
        for d in est['debts']:
            if d['name'] in afect and not any(p['debt'] == d['id'] and not p.get('extra') and p['date'][:7] == hoy for p in est['payments']):
                x = db[d['id']]['x']
                resto = F(str(d['balance'])) + round(F(str(d['balance'])) * F(str(d['apr'])) / 1200, 2) + F(str(d.get('ins', 0))) - F(str(x['amount']))
                C['R5_medidas'] += 1
                if resto > 1: nota('R5_falla_no_termina', r['id'], (d['name'], float(resto)))
print(json.dumps(C, ensure_ascii=False, indent=1))
for k, v in ej.items():
    print('==', k); [print('  ', json.dumps(e, ensure_ascii=False)[:600]) for e in v]
