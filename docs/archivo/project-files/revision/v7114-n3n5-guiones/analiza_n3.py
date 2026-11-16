"""analiza_n3.py · compara la salida de barrido_n3.py con ref_n3.py (spec y verdad). python3 analiza_n3.py <nueva.jsonl> [<base.jsonl>] [--detalle CHEQUEO]
Imprime, por chequeo, cuántos estados fallan en la app nueva (y en la base, si se da), y ejemplos."""
import calendar, collections, json, re, sys
from ref_n3 import spec, verdad, ym_add, ending_spec, colones, r2


def leer(path):
    out = {}
    for l in open(path):
        x = json.loads(l)
        if 'id' in x:
            out[x['id']] = x
    return out


def mi(ym):
    return int(ym[:4]) * 12 + int(ym[5:7]) - 1


def avisos(evs, due):
    """Los avisos de Tele: [{uid, k0 (mes absoluto), meses, monto, rrule, ok_dia, ok_uid, desc}]"""
    A = []
    for ev in evs:
        g = lambda k: (re.search(r'\r\n' + k + r'[:;]([^\r\n]*)', ev) or [None, None])[1]
        uid = g('UID'); ds = g('DTSTART'); rr = g('RRULE'); de = g('DESCRIPTION') or ''
        y, m, dd = int(ds[:4]), int(ds[4:6]), int(ds[6:8])
        m0 = y * 12 + m - 1
        cnt = int(re.search(r'COUNT=(\d+)', rr).group(1)) if rr and 'COUNT=' in rr else None
        meses = [m0 + i for i in range(cnt)] if rr else [m0]
        dia_ok = dd == min(due, calendar.monthrange(y, m)[1])
        if rr:
            want = ('FREQ=MONTHLY;BYMONTHDAY=' + str(due)) if due <= 28 else 'FREQ=MONTHLY;BYMONTHDAY=' + ','.join(str(v) for v in (28, 29, 30, 31) if v <= due) + ';BYSETPOS=-1'
            dia_ok = dia_ok and rr.split(';COUNT=')[0] == want
            uid_ok = uid == 'homecoming-t@homecoming.app'
        else:
            uid_ok = uid == f'homecoming-t-{y}{m:02d}@homecoming.app'
        mm = re.search(r'₡([\d\\,]+)', de)
        A.append({'uid': uid, 'meses': meses, 'monto': int(mm.group(1).replace('\\', '').replace(',', '')) if mm else None, 'rrule': rr, 'cnt': cnt,
                  'dia_ok': dia_ok, 'uid_ok': uid_ok, 'desc': de, 'alarmas': ev.count('BEGIN:VALARM'), 'resumen': (g('SUMMARY') or '')})
    return A


def cheques(x):
    hoy = x['hoy']; M0 = hoy[:7]; b0 = mi(M0)
    y, m, d = map(int, hoy.split('-'))
    past = min(x['due'], calendar.monthrange(y, m)[1]) < d
    S = spec(x['c'], x['B'], x['p0'], x['p1'], x['all0'], x['bA'], past)
    V = verdad(x['c'], x['B'], x['p0'], x['p1'], x['all0'])
    V9 = verdad(x['c'], x['bA'], x['p0'], 0, x['all0'])
    a = x['app']
    if 'err' in a:
        return {'excepcion': False}, S, V
    C = {}
    C['faltan'] = a['faltan'] == S['N']
    C['termina'] = a['termina'] == ym_add(M0, S['fin'])
    C['linea_igual_termina'] = a['linea'] == a['termina']
    C['tu_lista_igual_termina'] = a['tl'] == a['termina']
    F = avisos(a['ics']['t'], x['due']); U = avisos(a['sub']['t'], x['due'])
    fm = sorted(k - b0 for e in F for k in e['meses'])
    um = sorted(k - b0 for e in U for k in e['meses'])
    C['archivo_meses'] = fm == S['avisos']
    mont = {}
    for e in F:
        for k in e['meses']:
            mont[k - b0] = e['monto']
    C['archivo_montos'] = mont == S['montos']
    C['suscripcion_meses'] = um == S['avisos']
    C['suscripcion_sin_monto'] = all('₡' not in e['desc'] and e['monto'] is None for e in U)
    C['suscripcion_avisos'] = len(U) == (0 if not S['avisos'] else 2 if S['sub_dos'] else 1)
    C['uid_unicos'] = len(set(a['ics']['uids'])) == len(a['ics']['uids']) and len(set(a['sub']['uids'])) == len(a['sub']['uids'])
    C['uid_y_dia'] = all(e['uid_ok'] and e['dia_ok'] and e['alarmas'] == 2 for e in F + U)
    C['archivo_en_orden'] = [e['meses'][0] for e in F] == sorted(e['meses'][0] for e in F)
    # 10 i: el adelanto acortó la compra (la verdad con el adelanto termina antes que la cuenta de la regla 9): ese día «termina en» no se mueve y el
    # calendario sí. Es la única diferencia permitida (6bs.1 punto 5). Entonces el calendario tiene que terminar donde termina la verdad.
    corto = V['meses'] and V9['meses'] and V['meses'][-1] < V9['meses'][-1]
    if fm:
        C['ultimo_aviso_igual_termina'] = ym_add(M0, fm[-1]) == a['termina'] or (corto and fm[-1] == V['meses'][-1])
    C['hoy_ultima_cuota'] = a['ending'] == ending_spec(x['B'], S) or (a['ending'] and not S['cerr0'] and a['fila'].get('amount', 0) >= x['B'] - .005)
    if a.get('shut') is not None:
        C['cerrado_con_la_tienda'] = a['shut'] == S['cerr0']
    # el spec contra la verdad (no es del código)
    C['spec_N_igual_verdad'] = S['N'] == V['N']
    C['spec_montos_igual_verdad'] = all(S['montos'].get(k) == V['montos'].get(k) for k in S['avisos'])
    C['app_N_igual_verdad'] = a['faltan'] == V['N']
    vm = {k: V['montos'][k] for k in V['meses'] if not (past and not S['cerr0'] and k == 0)}
    C['app_archivo_igual_verdad'] = mont == vm
    return C, S, V


def resumen(path, etiqueta, detalle=None):
    X = leer(path)
    malos = collections.defaultdict(list)
    for x in X.values():
        C, S, V = cheques(x)
        for k, v in C.items():
            if not v:
                malos[k].append((x, S, V))
    print(f'== {etiqueta}: {len(X)} estados')
    for k in ['faltan', 'termina', 'linea_igual_termina', 'tu_lista_igual_termina', 'archivo_meses', 'archivo_montos', 'suscripcion_meses', 'suscripcion_sin_monto',
              'suscripcion_avisos', 'uid_unicos', 'uid_y_dia', 'archivo_en_orden', 'ultimo_aviso_igual_termina', 'hoy_ultima_cuota', 'cerrado_con_la_tienda',
              'spec_N_igual_verdad', 'spec_montos_igual_verdad', 'app_N_igual_verdad', 'app_archivo_igual_verdad', 'excepcion']:
        print(f'  {k:28s} {len(malos.get(k, []))}')
    if detalle:
        for x, S, V in malos.get(detalle, [])[:int(sys.argv[-1]) if sys.argv[-1].isdigit() else 8]:
            a = x['app']
            print('   ', x['id'], 'B', x['B'], 'bA', x['bA'], '| app faltan', a['faltan'], 'termina', a['termina'], 'linea', a['linea'], 'tl', a['tl'], 'ending', a['ending'],
                  'fila', a['fila'], 'shut', a.get('shut'))
            print('      spec N', S['N'], 'a', S['a'], 'F', S['F'], 'fin+', S['fin'], 'avisos', S['avisos'], 'montos', S['montos'], 'sub_dos', S['sub_dos'],
                  '| verdad', V['N'], V['montos'])
            F = avisos(a['ics']['t'], x['due']); U = avisos(a['sub']['t'], x['due'])
            print('      archivo', [(e['uid'][13:-15], e['meses'][0] - mi(x['hoy'][:7]), e['cnt'], e['monto']) for e in F],
                  'sub', [(e['uid'][13:-15], e['meses'][0] - mi(x['hoy'][:7]), e['cnt']) for e in U])
    return X, malos


if __name__ == '__main__':
    det = sys.argv[sys.argv.index('--detalle') + 1] if '--detalle' in sys.argv else None
    files = [a for a in sys.argv[1:] if a.endswith('.jsonl')]
    Xn, Mn = resumen(files[0], 'NUEVA ' + files[0], det)
    if len(files) > 1:
        Xb, Mb = resumen(files[1], 'BASE ' + files[1], det if '--detalle-base' in sys.argv else None)
        # estados que estaban bien y ahora están mal (por chequeo)
        for k in Mn:
            ids_n = {x['id'] for x, _, _ in Mn[k]}; ids_b = {x['id'] for x, _, _ in Mb.get(k, [])}
            peor = ids_n - ids_b
            if peor:
                print(f'  ! {k}: {len(peor)} estados bien en la base y mal en la nueva, p. ej. {sorted(peor)[:3]}')
        # 6bs.3 punto 6: sin mes a medias, sin N4, último entero igual a la cuota, sin 6bs.9: el archivo byte por byte igual (DTSTAMP aparte)
        dif = 0; n = 0; ej = []
        for i, x in Xn.items():
            C, S, V = cheques(x)
            if S['a'] or S['sub_dos'] or (x['p0'] >= S['c'] - .005 and not x['app']['fila']['paid']) or x['p1'] > 0:
                continue
            ult = r2(x['B'] - S['c'] * (S['N'] - 1))
            if colones(ult) != S['full']:
                continue
            n += 1
            st = lambda s: [re.sub(r'DTSTAMP:\S+', '', e) for e in s]
            if st(x['app']['ics']['t']) != st(Xb[i]['app']['ics']['t']) or st(x['app']['sub']['t']) != st(Xb[i]['app']['sub']['t']):
                dif += 1; ej.append(i)
        print(f'  6bs.3 punto 6 (byte por byte, sin adelanto ni mes a medias): {n} estados, {dif} distintos', ej[:4])
