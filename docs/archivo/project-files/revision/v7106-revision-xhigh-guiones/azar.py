import asyncio, json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import *

N = int(os.environ.get('N', '300'))
SEED = int(os.environ.get('SEED', '7106'))


async def main():
    rnd = random.Random(SEED)
    out = {'n': 0, 'null': 0, 'never': 0, 'num': 0, 'neg': 0, 'zero': 0, 'withF': 0, 'old': 0, 'mism': [], 'neg_cases': [], 'year_mism': [], 'rows_sum_bad': [], 'never_mism': [], 'mA_vs_planM': []}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx, pg, errs = await abrir(b)
        for k in range(N):
            st, acts = gen(rnd)
            R = await correr_estado(pg, st, acts)
            out['n'] += 1
            V = R['V']; Q = R['Q']
            exp = py_check(R)
            # año
            c, Tt, by = py_year(R, R['payments'])
            Y = R['Y']
            if Y['c'] != c or Y['T'] != Tt:
                out['year_mism'].append({'k': k, 'app': [Y['c'], Y['T']], 'py': [c, Tt]})
            if sum(r['v'] for r in Y['rows']) != Y['T']:
                out['rows_sum_bad'].append({'k': k, 'rows': Y['rows'], 'T': Y['T']})
            if V is None:
                out['null'] += 1
                if not exp.get('null'):
                    out['mism'].append({'k': k, 'why': 'app null, py no', 'exp': exp, 'Q': Q and {kk: Q[kk] for kk in ('q', 'm')}, 'P': R['P']})
                continue
            if Q and Q['q'] and Q['F']:
                out['withF'] += 1
            if Q and not Q['q']:
                out['old'] += 1
            if V.get('never'):
                out['never'] += 1
                if sorted(V['never']) != sorted(exp.get('never') or []):
                    out['never_mism'].append({'k': k, 'app': V['never'], 'py': exp})
                continue
            out['num'] += 1
            if 'A' not in exp:
                out['mism'].append({'k': k, 'why': 'py sin número', 'exp': exp, 'V': V}); continue
            bad = []
            if V['A'] != exp['A']: bad.append(('A', V['A'], exp['A']))
            if V['B'] != exp['B']: bad.append(('B', V['B'], exp['B']))
            if V['mB'] != exp['mB']: bad.append(('mB', V['mB'], exp['mB']))
            if V['mA'] != exp['planM']: bad.append(('mA', V['mA'], exp['planM']))
            if V['save'] != V['B'] - V['A']: bad.append(('save', V['save']))
            if bad:
                out['mism'].append({'k': k, 'bad': bad, 'D1': R['D1'], 'q': Q['q'], 'F': bool(Q['F']), 'acts': acts, 'st': st})
            if V['save'] < 0:
                out['neg'] += 1
                if len(out['neg_cases']) < 5:
                    out['neg_cases'].append({'k': k, 'V': V, 'st': st, 'acts': acts})
            if V['save'] == 0:
                out['zero'] += 1
        out['errs'] = errs[:10]
        await b.close()
    print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in out.items()}, ensure_ascii=False))
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'azar-{SEED}.json'), 'w') as f:
        json.dump(out, f, ensure_ascii=False, indent=1, default=str)

asyncio.run(main())
