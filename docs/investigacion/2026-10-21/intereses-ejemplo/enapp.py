#!/usr/bin/env python3
"""Lee en la app real (Chromium) lo que muestran las hojas con el ejemplo de hoy y con la propuesta,
reproduce los pagos con payInt() de la propia app y exporta demoData() para check.py."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
SP = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
PROP = {'p1': 98024, 'p2': 89200, 'p3': 25569, 'p4': 97020, 'p6': 22136}

HOJA = """(id)=>{shHist(id);const s=document.getElementById('sheet');
  const caj=[...s.querySelectorAll('#dhCajitas > *')].map(x=>x.innerText.replace(/\\s+/g,' ').trim());
  const filas=[...s.querySelectorAll('#dhList .row-btn')].map(x=>x.innerText.replace(/\\s+/g,' ').trim());
  closeSheet(true);return {caj,filas};}"""
REPLAY = """()=>{ /* saldo de inicio = saldo de hoy + capital guardado; se anotan los pagos en orden con el campo que trae payInt */
  const S0=sample(),pays=[...S0.payments].sort((a,b)=>a.date.localeCompare(b.date)),out=[];
  S0.debts.forEach(d=>{d.balance=d.balance+pays.filter(p=>p.debt===d.id).reduce((a,p)=>a+principalOf(p),0);});
  const keep=S0.payments;S0.payments=[];S=S0;
  for(const p of pays){const d=S.debts.find(x=>x.id===p.debt),r=payInt(d,p.total,p.ins,p.date.slice(0,7));
    const rec={...p,interest:r.field};S.payments.push(rec);d.balance=cents(d.balance-principalOf(rec));out.push([p.id,p.interest,r.field,r.est]);}
  return {out,fin:S.debts.map(d=>[d.id,d.balance])};}"""

async def main():
    R = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for ver in ('app_hoy', 'app_prop'):
            for cuando in ('2026-10-21T14:09:00-06:00', '2026-09-27T20:30:00-06:00'):
                ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, locale='es-CR',
                                          timezone_id='America/Costa_Rica', color_scheme='dark')
                pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                await pg.clock.set_fixed_time(cuando)
                await pg.goto('file://' + os.path.join(SP, ver, 'index.html')); await pg.wait_for_timeout(400)
                await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='progress';render()")
                await pg.wait_for_timeout(300)
                k = f'{ver}@{cuando[:10]}'
                R[k] = dict(
                    sample_interest={q['id']: q['interest'] for q in await pg.evaluate('sample().payments')},
                    hojas={d: await pg.evaluate(HOJA, d) for d in ('d1', 'd2', 'd3')},
                    progreso=await pg.evaluate("({horas:hoursFloor(),capital:principalPaid(),inicio:startingDebt(),camino:wayPct(),logros:achievements().filter(a=>a.ok).map(a=>a.id),mins:mins(),recInt:recInt(S.debts)})"),
                    replay=await pg.evaluate(REPLAY))
                if ver == 'app_prop' and cuando.startswith('2026-10-21'):
                    await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;save();tab='debts';render();shHist('d1')"); await pg.wait_for_timeout(700)
                    await pg.screenshot(path=os.path.join(SP, 'prop-d1-390-noche.png'))
                if ver == 'app_hoy':
                    demos = {}
                    for dk in await pg.evaluate('DEMOS'):
                        D = await pg.evaluate(f"demoData('{dk}')"); D['_hoy'] = cuando[:10]; demos[dk] = D
                    json.dump(demos, open(os.path.join(SP, f'demos-{cuando[:10]}.json'), 'w'), ensure_ascii=False)
                R[k]['errores'] = errs
                await ctx.close()
        await b.close()
    json.dump(R, open(os.path.join(SP, 'enapp.json'), 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(R, ensure_ascii=False, indent=1))

asyncio.run(main())
