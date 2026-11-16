"""Revisión K038 · análisis de run*.jsonl (lo leído en pantalla en la v7.105 y en C2)."""
import json, re, sys, collections
from decimal import Decimal, ROUND_HALF_UP

AMT = re.compile(r'([−\-+])?\s*₡\s*([\d,]+)')


def amt(s):
    if s is None: return None
    m = AMT.search(s)
    if not m: return None
    v = int(m.group(2).replace(',', ''))
    return -v if m.group(1) in ('−', '-') else v


def rnd(x):  # Math.round (mitad hacia arriba)
    return int(Decimal(repr(x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP)) if x >= 0 else -int(Decimal(repr(-x)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def exact(st, hoy):
    ym = hoy[:7]
    pays = [p for p in st['payments'] if not p.get('extra') and p['date'].startswith(ym)]
    past = [p for p in pays if p['date'] <= hoy]
    fut = [p for p in pays if p['date'] > hoy]
    cs = lambda L: sum(Decimal(repr(p['total'])) for p in L)
    return {'pm': cs(past), 'pmall': cs(pays), 'fut': len(fut) > 0, 'cent': any(Decimal(repr(p['total'])) % 1 for p in pays),
            'per': collections.Counter({k: v for k, v in []})}


def debts_block(V):
    lab = V['lab']['debts']
    tm = V['tm']
    idx = [k for k, r in enumerate(tm) if r['lab'] == lab]
    return idx


def sin_deudas(V):
    """Texto de Tu plata sin las filas de «Tus deudas»."""
    lines = V['tabs']['savings'].split('\n')
    lab = V['lab']['debts']
    tm = V['tm']
    idx = [k for k, r in enumerate(tm) if r['lab'] == lab]
    if not idx: return V['tabs']['savings']
    nxt = tm[idx[-1] + 1]['lab'] if idx[-1] + 1 < len(tm) else None
    try:
        i = lines.index(lab)
    except ValueError:
        return V['tabs']['savings']
    j = i + 1
    while j < len(lines) and (nxt is None or lines[j] != nxt):
        if nxt is None and lines[j] in (V['tot'] or {}).get('lab', ''):
            break
        j += 1
    return '\n'.join(lines[:i] + lines[j:])


def checks(V, st, hoy):
    """Parejas que tienen que decir lo mismo dentro de una versión. Devuelve lista de (clave, info)."""
    bad = []
    L = V['lab']
    tmD = [r for r in V['tm'] if r['lab'] == L['debts']]
    M = V.get('month')
    if M:
        hero = M['hero'].split('\n')
        left = amt(M['big'])
        pl = [x for x in hero if x.startswith(L['pa'])]
        paid = amt(pl[0]) if pl else None
        rows = M['rows']
        pend = [r for r in rows if not r['done']]
        sp = sum(amt(r['amt']) for r in pend)
        if left != sp: bad.append(('hoja_porpagar_vs_filas', (left, sp)))
        for r in pend:
            if r['sm'] != L['toPay'] and amt(r['sm']) != amt(r['amt']): bad.append(('faltan_vs_fila', r))
            if amt(r['amt']) == 0: bad.append(('fila_pendiente_0', r))
        # Hoy y «Ya pagué»
        if pend:
            f = pend[0]
            if V['hoy']['big'] is not None and amt(V['hoy']['big']) != amt(f['amt']): bad.append(('hoy_vs_fila', (V['hoy']['big'], f)))
            if V['hoy']['pay'] and int(V['hoy']['pay']['a']) != amt(f['amt']): bad.append(('hoy_yapague_vs_fila', (V['hoy']['pay'], f)))
            if M['pay'] and int(M['pay']['a']) != amt([r for r in rows if r['id'] == M['pay']['id']][0]['amt']): bad.append(('hoja_yapague_vs_fila', M['pay']))
        if tmD and tmD[0]['act'] == 'month':
            T = sum(-amt(r['amt']) for r in tmD)
            if paid is not None and paid + left != T: bad.append(('hoja_suma_vs_T', (paid, left, T)))
            if len(tmD) == 2:
                if (tmD[0]['sm'], tmD[1]['sm']) != (L['paid'], L['toPay']): bad.append(('tm_etiquetas', tmD))
                if (-amt(tmD[0]['amt']), -amt(tmD[1]['amt'])) != (paid, left): bad.append(('K038_par', ((-amt(tmD[0]['amt']), -amt(tmD[1]['amt'])), (paid, left))))
            elif len(tmD) == 1:
                sm, a = tmD[0]['sm'], -amt(tmD[0]['amt'])
                if sm == L['done']:
                    if left != 0 or a != paid: bad.append(('tm_pagadas_vs_hoja', (a, paid, left)))
                elif sm == L['toPay']:
                    if a != left: bad.append(('tm_porpagar_una_fila_vs_hoja', (a, paid, left)))
                else:
                    m = re.findall(r'\d+', sm)
                    nd = sum(1 for r in rows if r['done'])
                    if len(m) >= 2 and (int(m[0]), int(m[1])) != (nd, len(rows)): bad.append(('tm_n_de_m', (sm, nd, len(rows))))
    # Tu mes suma
    if V['tot']:
        s = 0
        for r in V['tm']:
            a = amt(r['amt'])
            if a is None: continue
            s += a
        tot = amt(V['tot']['amt'])
        sh = V['tot']['lab'] != V['tm'][0]['lab'] and ('alcanza' in V['tot']['lab'] or 'Short' in V['tot']['lab'])
        tot = -tot if sh else tot
        if s != tot: bad.append(('tumes_suma', (s, tot)))
        if V['top'] and amt(V['top']['big']) != abs(tot): bad.append(('arriba_vs_total', (V['top'], V['tot'])))
        hc = [c for c in V['hoyCaj'] if c.split('\n')[0] in ('Hasta tu día de pago', 'Until payday')]
        if hc and amt(hc[0]) != abs(tot): bad.append(('hoy_queda_vs_total', (hc[0], V['tot'])))
        if V['day']:
            dv = amt(V['day']); pdx = V['sheets'].get('perday') or ''
            if dv is None or ('₡' + format(dv, ',')) not in pdx: bad.append(('pordia_cajita_vs_hoja', (V['day'], pdx[:160])))
    return bad


def main():
    fn = sys.argv[1]
    C = collections.Counter()
    ex = collections.defaultdict(list)
    dev = collections.Counter()
    moves = collections.Counter()
    margin_v7105_todo = collections.Counter()
    hist = collections.Counter()
    for line in open(fn, encoding='utf-8'):
        r = json.loads(line)
        if 'genErr' in r: C['genErr'] += 1; ex['genErr'].append(r); continue
        st = json.loads(r['st'])
        E = exact(st, r['hoy'])
        fam = r['fam'] + ('f' if E['fut'] else '')
        C['n'] += 1; C['n_' + fam] += 1
        if E['cent']: C['cent_' + fam] += 1
        if r['errs']: C['errs'] += 1; ex['errs'].append((r['i'], r['errs']))
        for v in ('base', 'c2'):
            V = r[v]
            if 'err' in V: C['err_' + v] += 1; ex['err_' + v].append((r['i'], V['err'])); continue
            for k, info in checks(V, st, r['hoy']):
                C[f'{v}:{k}:{fam}'] += 1
                if len(ex[f'{v}:{k}']) < 6: ex[f'{v}:{k}'].append({'i': r['i'], 'hoy': r['hoy'], 'fam': fam, 'info': info})
        B, X = r['base'], r['c2']
        if 'err' in B or 'err' in X: continue
        # qué se mueve
        for t in ('today', 'debts', 'progress'):
            if B['tabs'][t] != X['tabs'][t]: moves['tab_' + t] += 1; ex['mv_tab_' + t].append(r['i'])
        if sin_deudas(B) != sin_deudas(X): moves['tuplata_sin_deudas'] += 1; ex['mv_tuplata'].append(r['i'])
        for k in ('tot', 'top', 'day', 'quin', 'hoy', 'hoyCaj', 'month'):
            if B.get(k) != X.get(k): moves[k] += 1; ex['mv_' + k].append(r['i'])
        for k in set(B['sheets']) | set(X['sheets']):
            if B['sheets'].get(k) != X['sheets'].get(k): moves['sheet_' + k] += 1
        if B['hist'] != X['hist']: moves['hist'] += 1
        L = X['lab']
        bD = [x for x in B['tm'] if x['lab'] == L['debts']]
        xD = [x for x in X['tm'] if x['lab'] == L['debts']]
        if bD != xD:
            moves['tm_deudas'] += 1
            bk = [k for k, _ in checks(B, st, r['hoy'])]
            if 'K038_par' not in bk and 'tm_porpagar_una_fila_vs_hoja' not in bk:
                ex['tm_cambia_sin_desajuste'].append((r['i'], bD, xD))
            if len(bD) == 2 and len(xD) == 2:
                d = -amt(xD[0]['amt']) + amt(bD[0]['amt'])
                dev[(fam, 'pagado_c2_menos_v7105', d if abs(d) < 5 else 'grande')] += 1
            else:
                dev[(fam, 'forma', len(bD), len(xD))] += 1
                ex['forma'].append((r['i'], bD, xD))
        # margen: lo que dice Tu mes como «Pagado» o «Pagadas este mes» contra lo pagado redondeado una vez
        for v, D in (('base', bD), ('c2', xD)):
            if len(D) == 2:
                g = -amt(D[0]['amt']) - rnd(float(E['pm']))
                if E['cent'] and not E['fut']: dev[(v, 'partida_pagado_menos_redondeo_una_vez', g)] += 1
            elif len(D) == 1 and D[0]['sm'] == L['done'] and D[0]['act'] == 'month':
                g = -amt(D[0]['amt']) - rnd(float(E['pm']))
                if E['cent'] and not E['fut']: dev[(v, 'todo_pagado_menos_redondeo_una_vez', g)] += 1
        # historial de cada deuda (cada pago redondeado) contra su fila pagada en la hoja
        M = X.get('month')
        if M:
            ym = r['hoy'][:7]
            for row in M['rows']:
                if not row['done']: continue
                ps = [p for p in st['payments'] if p['debt'] == row['id'] and not p.get('extra') and p['date'].startswith(ym)]
                if not ps or any(p.get('to') or p.get('pre') for p in ps) or any(p.get('to') == row['id'] for p in st['payments'] if p['date'].startswith(ym)): continue
                h = sum(rnd(p['total']) for p in ps)
                if h != amt(row['amt']):
                    hist['fila_pagada_vs_historial'] += 1
                    if len(ex['hist']) < 6: ex['hist'].append((r['i'], row, [p['total'] for p in ps]))
                hist['filas_pagadas_vistas'] += 1
    print(json.dumps({'C': dict(sorted(C.items())), 'moves': dict(moves), 'dev': {str(k): v for k, v in sorted(dev.items(), key=str)}, 'hist': dict(hist)}, ensure_ascii=False, indent=1))
    json.dump({k: v[:8] for k, v in ex.items()}, open(fn + '.ex.json', 'w'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
