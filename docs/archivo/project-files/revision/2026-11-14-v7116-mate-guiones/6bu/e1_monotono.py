"""E1 · 6bu.9 (a): ¿«termina en el mes 1» es monótono en X? ¿owedAll (atajo g + búsqueda binaria) da lo mismo que una búsqueda lineal?
Escenarios al azar con lo raro: pólizas en tarjetas (de archivo), póliza >= cuota (vieja), cuotas en su última cuota y con varias, int1 mayor,
saldos con céntimos, dos caminos, plata extra del mes (xc), deudas en 0. Por cada uno:
 - X = owedAll(f, hi, ds, i1) de la app (f = simulate(...).months===1, como wizOwed y budget-save)
 - lineal: el primer entero X0 en [0, hi] con f(X0) (barrido completo cerca del borde y muestreo al azar en todo el rango)
 - se cuenta cuántas veces el atajo g se confirma y cuántas usa la búsqueda.
Uso: APP=<carpeta> N=120 python e1_monotono.py
"""
import asyncio, json, os, random, sys
sys.path.insert(0, '<revisor>/v116/tree/pruebas/v7116')
import _c116 as C  # noqa
from playwright.async_api import async_playwright

APP = os.environ.get('APP', '<revisor>/v116/tree/app')
N = int(os.environ.get('N', '120'))

JS = r"""([kind,ds,i1,mt,hi])=>{
  const f=kind==='mes'?(X=>simulate(ds,X,mt,{int1:i1}).months===1):(X=>simulate(ds,X,mt).months===1);
  const X=owedAll(f,hi,ds,kind==='mes'?i1:undefined);
  // el atajo g, copiado de owedAll, para saber si se confirmó
  let g=0,gnull=false;for(let j=0;j<ds.length;j++){const d=ds[j];if(!(d.balance>.005))continue;const ty=debtType(d);if(ty==='cuotas'){if(d.balance>(d.min||0)+.005){gnull=true;break;}g+=cents(d.balance);continue;}
    g+=(ty==='loan'?(+d.ins||0):0)+cents(d.balance+Math.max(cents(d.balance*(+d.apr||0)/1200),kind==='mes'&&i1?(+i1[j]||0):0));}
  g=Math.ceil(cents(g)-1e-9);const gok=!gnull&&g>0&&g<=Math.ceil(hi)&&f(g)&&!f(g-1);
  // lineal: barrido completo en [X-300, X+300] y 400 puntos al azar en [0, hi]
  const H=Math.ceil(hi);let mono=true,bad=[];const chk=x=>{if(x<0||x>H)return;const v=f(x),exp=X!=null&&x>=X;if(v!==exp){mono=false;if(bad.length<5)bad.push([x,v]);}};
  if(X!=null){for(let x=X-300;x<=X+300;x++)chk(x);}
  for(let k=0;k<400;k++)chk(Math.floor(Math.random()*(H+1)));
  // primer entero lineal en una ventana alrededor (si X null, mirar que nada en el muestreo termine)
  return {X,g,gok,mono,bad,liveMins:ds.reduce((t,d,i)=>t+dueMin(d,kind==='mes'&&i1?i1[i]:0),0)};}"""


def debt(rng, j):
    ty = rng.choice(['card', 'card', 'loan', 'loan', 'cuotas', 'card_ins', 'loan_insbig', 'cero'])
    if ty == 'cuotas':
        c = rng.randint(3000, 60000) + rng.choice([0, .5, .37, .01])
        k = rng.choice([1, 1, 1, 2, 5])
        bal = round(c * k - rng.choice([0, 0, c * .3]), 2)
        return {'id': f'd{j}', 'name': f'Compra {j}', 'type': 'cuotas', 'balance': max(.01, bal), 'apr': 0, 'min': c, 'ins': 0, 'due': 5}
    bal = rng.choice([rng.randint(100, 3000), rng.randint(1000, 4000000)]) + rng.choice([0, .01, .5, .99, .37, .3])
    apr = rng.choice([0, 7, 10, 18, 24, 36, 36.48, 51.51, 12.5])
    mn = rng.choice([max(1000, round(bal * .05, 2)), rng.randint(5000, 80000) + .5, bal * 2])
    d = {'id': f'd{j}', 'name': f'Deuda {j}', 'type': 'card' if ty.startswith('card') else 'loan', 'balance': bal, 'apr': apr, 'min': round(mn, 2), 'ins': 0, 'due': 5}
    if ty == 'loan':
        d['ins'] = rng.choice([0, 1500, 2350.5]) if d['min'] > 2400 else 0
    if ty == 'card_ins':
        d['ins'] = rng.choice([1500, 999.99])     # póliza en una tarjeta (solo por archivo)
    if ty == 'loan_insbig':
        d['ins'] = d['min'] + rng.choice([0, 500])  # póliza >= cuota (dato viejo)
    if ty == 'cero':
        d['balance'] = rng.choice([0, .004])
    if rng.random() < .2:
        d['xc'] = rng.choice([500, 12345.67])
    return d


async def main():
    rng = random.Random(61160)
    out = {'N': N, 'casos': 0, 'X_null': 0, 'g_confirma': 0, 'busqueda': 0, 'no_monotono': [], 'ej_busqueda': []}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        ctx, pg, errs = await C.abrir(b, C.estado([C.deuda('a', 'T', 'card', 1000, 100, 5)]), carpeta=APP)
        for i in range(N):
            n = rng.randint(1, 5)
            ds = [debt(rng, j) for j in range(n)]
            i1 = [rng.choice([0, 0, 0, round(d['balance'] * d['apr'] / 1200 + rng.choice([1, 1234.56, .01]), 2)]) for d in ds]
            mt = rng.choice(['snowball', 'avalanche'])
            kind = rng.choice(['wiz', 'mes'])
            hi = sum(max(0, d['balance']) * 1.1 + d['ins'] + 50000 for d in ds) + rng.choice([0, .5])
            r = await pg.evaluate(JS, [kind, ds, i1, mt, hi])
            out['casos'] += 1
            if r['X'] is None:
                out['X_null'] += 1
            elif r['gok']:
                out['g_confirma'] += 1
            else:
                out['busqueda'] += 1
                if len(out['ej_busqueda']) < 6:
                    out['ej_busqueda'].append({'i': i, 'kind': kind, 'X': r['X'], 'g': r['g'], 'liveMins': r['liveMins'], 'ds': [{k: d[k] for k in ('type', 'balance', 'min', 'apr', 'ins')} for d in ds], 'i1': i1})
            if not r['mono']:
                out['no_monotono'].append({'i': i, 'kind': kind, 'X': r['X'], 'bad': r['bad'], 'ds': ds, 'i1': i1, 'mt': mt})
        out['errores'] = errs[:5]
        await ctx.close(); await b.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))


asyncio.run(main())
