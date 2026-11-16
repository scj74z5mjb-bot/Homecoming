"""(b) Qué se ve distinto por 6by: el mismo estado (armado con las hojas de la v7.116) en la v7.116 y en la v7.116 SIN la rama 6by (mut/m0_revert),
y también en la v7.115. Se leen las cuatro pestañas, ¿Y si…? con un monto, el paso 5 de Armá tu plan y números de funciones. Imprime las líneas distintas."""
import asyncio, json, os, sys, difflib
import h
from playwright.async_api import async_playwright

dd = h.deuda
GONE40 = [dict(id='g0', debt='q0', name='Quitada', date='2026-10-04', total=40000, interest=0, ins=0, extra=False)]
GONE200 = [dict(id='g0', debt='q0', name='Quitada', date='2026-10-04', total=200000, interest=0, ins=0, extra=False)]
CASOS = {
    'sie_todo': dict(ds=[dd('d0', 'Tarjeta Roja', 'card', 700000, 36, 18000), dd('d1', 'Banco Azul', 'card', 900000, 12, 20000)], pays=[], bud=50000, met='snowball',
                     pasos=[('pagar', 'd1', 20000, {}), ('pagar', 'd0', 18000, dict(era_todo=True))], ysi=100000),
    'caso14': dict(ds=[dd('d0', 'Tarjeta Roja', 'loan', 607000, 36, 18000, 1500), dd('d1', 'Banco Azul', 'card', 76000, 24, 5000)], pays=GONE200, bud=23000, met='snowball',
                   pasos=[('pagar', 'd1', 5000, {}), ('extra', 'd1', 5000), ('pagar', 'd0', 9000, {}), ('pagar', 'd0', 9000, {})], ysi=60000),
    't2_entero': dict(ds=[dd('d0', 'Banco Azul', 'card', 50000, 24, 5000), dd('n2', 'Tarjeta Roja', 'card', 616500, 36, 18000)], pays=[], bud=30000, met='snowball',
                      pasos=[('pagar', 'd0', 12000, {}), ('pagar', 'n2', 18000, {})], ysi=60000),
    'more0_AB': dict(ds=[dd('a', 'Tarjeta A', 'card', 600000, 36, 15000), dd('b', 'Tarjeta B', 'card', 601000, 24, 9000)], pays=GONE40, bud=60000, met='snowball',
                     pasos=[('pagar', 'a', 15000, {}), ('pagar', 'b', 9000, dict(interes=1000))], ysi=100000),
    'more0_AB_cap1000': dict(ds=[dd('a', 'Tarjeta A', 'card', 600000, 36, 15000), dd('b', 'Tarjeta B', 'card', 601000, 24, 9000)], pays=GONE40, bud=60000, met='snowball',
                     pasos=[('pagar', 'a', 15000, {}), ('pagar', 'b', 9000, dict(interes=8000))], ysi=100000),
}
APPS = {'v116': h.APP116, 'sin6by': os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mut', 'm0_revert'), 'v115': h.APP115}

FUN = """()=>{const P=plan(),e=planEndQ(S.debts,S.budget,S.method,P,monthPayments()),mv=minVsPlan(),td=targetDebt();
 return {m:e.m,sh:e.sh,int:e.R?Math.round(e.R.interest*100)/100:null,payoff:e.R?e.R.payoff:null,mv:mv,target:td?td.name:null,
   more:moreTo(S.debts,S.budget,S.method).map(i=>S.debts[i].name),filas:monthPayments().map(x=>[x.d.name,x.amount,!!x.paid,x.paidTotal]),
   parts:(()=>{const p=monthParts();return {debt:p.debt,paid:p.paid}})(),wiNeed:S.debts.map(d=>{try{return wiNeed(d,(()=>{const o={};monthPayments().forEach(x=>o[x.d.id]=x);return o})())}catch(e){return 'err'}})}}"""


async def armar(b, c):
    ctx, pg = await h.abrir(b, h.APP116, h.estado(c['ds'], c['pays'], c['bud'], c['met']), '2026-10-14')
    for p in c['pasos']:
        if p[0] == 'pagar':
            await h.pagar(pg, p[1], p[2], **p[3])
        else:
            await h.extra(pg, p[1], p[2])
    st = await h.guardado(pg)
    await ctx.close()
    return st


async def foto(b, carpeta, st, ysi):
    ctx, pg = await h.abrir(b, carpeta, st, '2026-10-14')
    out = {}
    out['fun'] = await pg.evaluate(FUN)
    for tab in ('today', 'debts', 'savings', 'progress'):
        await pg.evaluate("t=>{closeSheet(true);const b=document.querySelector('#nav [data-tab='+t+']');if(b)b.click()}", tab)
        await pg.wait_for_timeout(500)
        out['tab_' + tab] = await pg.evaluate("()=>document.getElementById('view').innerText")
    # ¿Y si…? con un monto
    await pg.evaluate("()=>{closeSheet(true);const b=document.querySelector('#nav [data-tab=debts]');if(b)b.click()}")
    await pg.wait_for_timeout(300)
    if await pg.query_selector('#planCard [data-action=whatif]'):
        await pg.click('#planCard [data-action=whatif]')
        await pg.wait_for_timeout(300)
        if await pg.query_selector('#wAmt'):
            await pg.fill('#wAmt', str(ysi))
            await pg.wait_for_timeout(300)
            out['ysi'] = await pg.evaluate("()=>{const e=document.querySelector('#wRes');return e?e.innerText:null}")
        await pg.evaluate("()=>closeSheet(true)")
    # «Tus intereses» de Progreso: la hoja de minVsPlan si existe
    # paso 5 de Armá tu plan
    try:
        await pg.evaluate("n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<n;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose][data-m='+S.method+']')||document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}", 5)
        await pg.wait_for_timeout(400)
        out['paso5'] = await pg.evaluate("()=>{const w=document.querySelector('.wiz');return w?w.innerText:null}")
    except Exception as ex:
        out['paso5'] = 'error ' + str(ex)[:100]
    out['errores'] = pg.errs
    await ctx.close()
    return out


def lineas(o):
    L = []
    for k, v in o.items():
        if k == 'fun':
            for kk, vv in v.items():
                L.append(f'fun.{kk}: {json.dumps(vv, ensure_ascii=False)}')
        elif isinstance(v, str):
            L += [f'{k}: {x}' for x in v.splitlines() if x.strip()]
        else:
            L.append(f'{k}: {v}')
    return L


async def main():
    solo = sys.argv[1].split(',') if len(sys.argv) > 1 else list(CASOS)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for k in solo:
            c = CASOS[k]
            st = await armar(b, c)
            json.dump(st, open(f'est_{k}.json', 'w'), ensure_ascii=False)
            F = {}
            for a, carpeta in APPS.items():
                F[a] = await foto(b, carpeta, st, c['ysi'])
            json.dump(F, open(f'foto_{k}.json', 'w'), ensure_ascii=False, indent=1)
            print(f'######## {k}: v116 contra sin6by (lo que cambia por 6by)')
            for l in difflib.unified_diff(lineas(F['sin6by']), lineas(F['v116']), lineterm='', n=0):
                if not l.startswith('@@'):
                    print('   ', l[:400])
            print(f'######## {k}: errores', {a: F[a]['errores'] for a in F})
        await b.close()

asyncio.run(main())
