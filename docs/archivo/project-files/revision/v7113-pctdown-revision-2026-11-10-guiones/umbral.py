"""Revisión 10 nov · ¿desde qué monto pctDown deja de dar el entero exacto hacia abajo? Por década del total (en colones), 3000 casos con
porcentaje exacto k/100 en céntimos y 3000 al azar en céntimos. Referencia: ref.py. Uso: python3 umbral.py <pd.js>"""
import json, random, subprocess, sys
sys.argv, pd = sys.argv[:1], sys.argv[1]
import importlib.util
spec = importlib.util.spec_from_file_location('r', 'ref.py')
src = open('ref.py').read().split('rng = random.Random')[0]; ns = {}; exec(src, ns); ref = ns['ref']
rng = random.Random(7); C = []
for e in range(6, 17):
    for _ in range(3000):
        Tc = rng.randint(10**(e+2), 10**(e+3) - 1); k = rng.randint(1, 99); Tc -= Tc % 100; Pc = Tc * k // 100
        C.append((e, 'exacto', Pc / 100, Tc / 100))
    for _ in range(3000):
        Tc = rng.randint(10**(e+2), 10**(e+3) - 1); Pc = rng.randint(0, Tc)
        C.append((e, 'azar', Pc / 100, Tc / 100))
prog = open(pd).read() + '\nconst C=JSON.parse(require("fs").readFileSync(0,"utf8"));console.log(JSON.stringify(C.map(c=>pctDown(c[2],c[3]))));'
A = json.loads(subprocess.run(['node', '-e', prog], input=json.dumps(C), capture_output=True, text=True, check=True).stdout)
out = {}
for (e, g, p, t), a in zip(C, A):
    r = ref(p, t); d = out.setdefault(f'10^{e}', {}).setdefault(g, [0, 0, 0]); d[0] += 1
    if a != r: d[1 if a < r else 2] += 1
for k, v in out.items(): print(k, {g: f'{x[1]} abajo, {x[2]} arriba, de {x[0]}' for g, x in v.items()})
