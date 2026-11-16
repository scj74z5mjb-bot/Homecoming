"""ref_vs_app.py · ref_k040.modelo (la referencia de la prueba) contra lo que midió b_casos.py en la app (b_casos.json), en los estados sin
deudas quitadas ni pagos de la bienvenida. Muestra dónde la referencia se separa: redondeo de Python (mitad a par) y pagos de este mes con fecha futura."""
import json, sys
sys.path.insert(0, '<revisor>/v116/tree/pruebas/v7116')
import ref_k040 as RK
ns = {}; exec(open('b_casos.py').read().split('async def main')[0], ns)
res = {(f['caso'], f['dia']): f for f in json.load(open('b_casos.json'))['casos']}
n = ig = 0
for nm, e, ds in ns['C']:
    if any(p['debt'] not in [d['id'] for d in e['debts']] or p.get('pre') for p in e['payments']):
        continue
    r = dict(inc=e['salary'], ess=e['essentials'], fund=e['fund']['monthly'], a=e['pro']['q']['a'], P=e['payday'], debts=e['debts'], pays=e['payments'], gastos=[])
    for d in ds:
        m = RK.modelo(r, d); a = res[(nm, d)]['app']; n += 1
        if (m['dA'], m['dB']) == tuple(a[:2]):
            ig += 1
        else:
            print('distinto:', nm, d, 'ref (debt,dA,dB)=', (m['debt'], m['dA'], m['dB']), 'app (dA,dB)=', a[:2], 'app debt=', res[(nm, d)]['debt'])
print('estados', n, 'iguales', ig)
print('Python round(50000.5) =', round(50000.5), '; Math.round de JS da 50001')
