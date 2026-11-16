# Prueba del revisor · ¿Y si…? antes y después de 8cf3252 (fitPairs en el resultado) · 21 oct 2026. Solo lee la app.
# Uso: VIEJA_HTML=…/b8f651e/app/index.html NUEVA_HTML=…/8cf3252/app/index.html CHROME=… python3 -I wi_compara.py [ESTADOS [SEMILLA]]
# Mismos estados al azar que r70_cuenta.py (otra semilla). En cada estado abre ¿Y si…? en las cuatro opciones («Pongo un pago extra», «Me suben
# el salario», «Me cae plata» y «Pierdo el trabajo») con varios montos, y compara el texto entero del resultado, cuántas cajitas lleva y si va
# sin la caja de color, entre las dos versiones: tiene que ser idéntico (el cambio es solo de pantalla). Además cuenta, en cada versión, las
# filas de cajitas del resultado con los números a distinta altura (más de 1 px).
import os, sys, json
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
VIEJA, NUEVA = os.environ['VIEJA_HTML'], os.environ['NUEVA_HTML']
N = int(sys.argv[1]) if len(sys.argv) > 1 else 300; SEM = sys.argv[2] if len(sys.argv) > 2 else '6511'
src = open(os.path.join(AQ, 'r70_cuenta.py'), encoding='utf-8').read(); src = src[:src.index('def main')]
os.environ.setdefault('APP_HTML', NUEVA); sys.argv = [sys.argv[0], '0', SEM]
ns = {'__file__': os.path.join(AQ, 'r70_cuenta.py'), '__name__': 'r70_estados'}; exec(compile(src, 'r70_cuenta.py', 'exec'), ns)
estado, SETUP, CR = ns['estado'], ns['SETUP'], ns['CR']
from playwright.sync_api import sync_playwright

ENTRADAS = [('extra', None), ('extra', 0), ('extra', 1), ('extra', 25000), ('extra', 300000), ('extra', 2500000), ('extra', 999999999),
            ('raise', None), ('raise', 0), ('raise', 3), ('raise', 10), ('raise', 50), ('raise', 100),
            ('surprise', None), ('surprise', 0), ('surprise', 100000), ('surprise', 450000), ('surprise', 5000000), ('job', None)]
LEE = r"""([k,v])=>{closeSheet(true);shWhatIf(k);const inp=document.getElementById('wAmt');
  if(inp&&v!==null){inp.value=String(v);inp.dispatchEvent(new Event('input',{bubbles:true}));}
  const r=document.getElementById('wRes');if(!r)return null;const on=document.querySelector('#sheet .chip.on');
  const filas=[];r.querySelectorAll('.cajitas').forEach(g=>{const L=[...g.children].filter(x=>x.classList.contains('cajita'));const by={};
    L.forEach(x=>{const t=Math.round(x.getBoundingClientRect().top),n=x.querySelector('.num');(by[t]=by[t]||[]).push(n?Math.round(n.getBoundingClientRect().top*10)/10:null);});
    Object.values(by).forEach(a=>{if(a.length>1)filas.push(a);});});
  return {k:on?on.dataset.k:null,tx:r.textContent.replace(/\s+/g,' ').trim(),caj:r.querySelectorAll('.cajita').length,plain:r.classList.contains('wi-plain'),filas};}"""


def desparejas(filas):
    return sum(1 for a in filas if None not in a and max(a) - min(a) > 1)


def main():
    res = {'estados': 0, 'lecturas': 0, 'distintas': [], 'errores': {'vieja': [], 'nueva': []}, 'con_cajitas': 0,
           'filas_desparejas': {'vieja': 0, 'nueva': 0}, 'ej_desparejas': {'vieja': [], 'nueva': []}, 'opciones': {}}
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
        pags = {}
        for nom, app in (('vieja', VIEJA), ('nueva', NUEVA)):
            ctx = b.new_context(timezone_id='America/Costa_Rica', locale='es-CR', viewport={'width': 390, 'height': 900})
            pg = ctx.new_page(); errs = []
            pg.on('console', lambda m, e=errs: e.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda x, e=errs: e.append(str(x)))
            pg.clock.set_fixed_time('2026-10-20T10:00:00' + CR); pg.goto('file://' + os.path.abspath(app)); pg.wait_for_timeout(300)
            pags[nom] = (pg, errs)
        for i in range(N):
            st = estado(i)
            for nom, (pg, errs) in pags.items():
                pg.clock.set_fixed_time(f"{st['_hoy']}T{st['_hora']}:00{CR}"); pg.evaluate(SETUP, [st])
            for k, v in ENTRADAS:
                L = {}
                for nom, (pg, errs) in pags.items():
                    n0 = len(errs); L[nom] = pg.evaluate(LEE, [k, v])
                    if len(errs) > n0: res['errores'][nom].append({'i': i, 'k': k, 'v': v, 'e': errs[n0:][:2]})
                res['lecturas'] += 1
                a, c = L['vieja'], L['nueva']
                if a is None or c is None or any(a[x] != c[x] for x in ('k', 'tx', 'caj', 'plain')):
                    if len(res['distintas']) < 30:
                        res['distintas'].append({'i': i, 'k': k, 'v': v, 'vieja': a and {x: a[x] for x in ('k', 'tx', 'caj', 'plain')}, 'nueva': c and {x: c[x] for x in ('k', 'tx', 'caj', 'plain')}})
                    res.setdefault('n_distintas', 0); res['n_distintas'] += 1
                if c:
                    res['opciones'][c['k']] = res['opciones'].get(c['k'], 0) + 1
                    if c['caj']: res['con_cajitas'] += 1
                for nom, x in L.items():
                    if x:
                        d = desparejas(x['filas']); res['filas_desparejas'][nom] += d
                        if d and len(res['ej_desparejas'][nom]) < 6: res['ej_desparejas'][nom].append({'i': i, 'k': k, 'v': v, 'lang': st['lang'], 'filas': x['filas'], 'tx': x['tx'][:160]})
            res['estados'] += 1
        b.close()
    res.setdefault('n_distintas', 0)
    print(json.dumps(res, ensure_ascii=False, indent=1, default=str))


main()
