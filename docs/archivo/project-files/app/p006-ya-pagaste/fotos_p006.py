import asyncio, json, os, sys
from playwright.async_api import async_playwright

CHROME = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
URL = 'file:///tmp/claude-0/sp-p006/index.html'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/sp-p006/fotos2'
os.makedirs(OUT, exist_ok=True)
DIA = '2026-11-24T10:00:00-06:00'   # día de pago 24 (datos de ejemplo base)
UNO = '2026-12-01T10:00:00-06:00'

PREP = """()=>{loadDemo('base');S.demo=false;S.toured=true;S.nudge={k36:'2026-11-01',inst:'2026-11-20',bk:'2026-11-20'};save(true);render();return S.payday;}"""
PAY_ALL = """async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));
  for(let k=0;k<6;k++){const p=monthPayments().filter(x=>!x.paid);if(!p.length)break;const x=p[0];
    shPay(x.d.id,Math.round(x.amount));await w(300);payConfirm(x.d.id);await w(700);}
  try{closeSheet(true);}catch(e){}render();return monthPayments().every(x=>x.paid);}"""
READ_ROWS = """()=>monthPayments().map(x=>({id:x.d.id,n:x.d.name,due:x.d.due,amount:x.amount,paid:!!x.paid}))"""

# La tarjeta: una columna de cajitas; en cada una, el nombre y la fecha a la izquierda y el monto a la derecha (todos los montos en la misma columna)
CARD = """(a)=>{const rows=a.rows;S.theme=a.theme;applyTheme();render();
  document.querySelectorAll('#instCard,#bkCard,#k36Card,#ypCard,#ypSt').forEach(e=>e.remove());
  const st=document.createElement('style');st.id='ypSt';st.textContent='#ypCard .yp-list{display:grid;grid-template-columns:minmax(0,1fr);gap:10px;margin:14px 0 16px}#ypCard .yp-c{display:flex;flex-direction:row;align-items:center;justify-content:space-between;gap:12px;padding:12px 16px}#ypCard .yp-c .yp-l{min-width:0;display:flex;flex-direction:column}#ypCard .yp-c .yp-l .eyebrow{padding-right:0}#ypCard .yp-c .num{margin:0;flex:none;text-align:right}#ypCard .yp-c .sub{white-space:nowrap}@media (max-width:359px){#ypCard .yp-c{flex-direction:column;align-items:flex-start;gap:0}#ypCard .yp-c .yp-l{display:contents}#ypCard .yp-c .eyebrow{order:1}#ypCard .yp-c .num{order:2;text-align:left;margin:6px 0 0}#ypCard .yp-c .sub{order:3}}';document.head.appendChild(st);
  const cj=rows.map(r=>`<div class="cajita yp-c"><span class="yp-l"><span class="eyebrow">${esc(r.n)}</span><span class="sub">${t('date_dm',{day:ordDay(Math.min(r.due,31)),month:monthName(11)})}</span></span><span class="num">${money(r.amount)}</span></div>`).join('');
  const h=`<section class="card nudge" id="ypCard"><p class="nudge-q">${a.ttl}</p><div class="yp-list">${cj}</div><div class="btnrow"><button class="btn small">Sí</button><button class="btn soft small">Recordame</button></div></section>`;
  document.querySelector('#view .pila').insertAdjacentHTML('afterend',h);
  const c=document.getElementById('ypCard');const tb=document.querySelector('nav,.tabs,#tabs');const lim=(tb?tb.getBoundingClientRect().top:innerHeight)-30;
  window.scrollBy(0,Math.max(0,c.getBoundingClientRect().bottom-lim));
  const nums=[...c.querySelectorAll('.num')].map(e=>Math.round(e.getBoundingClientRect().right));
  const over=[...c.querySelectorAll('*')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflow!=='visible').length;
  const btns=[...c.querySelectorAll('button')].map(e=>{const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.right),Math.round(r.bottom)];});
  return {alto:Math.round(c.getBoundingClientRect().height),derechaMontos:nums,docAncho:document.documentElement.scrollWidth,vw:innerWidth,botones:btns,lim:Math.round(lim+30),desborde:over};}"""

SHEET = """(a)=>{const rows=a.rows;S.theme=a.theme;applyTheme();render();
  const orig=window.monthPayments;const R=rows.map(r=>({d:S.debts.find(d=>d.id===r.id),amount:r.amount,paid:undefined,paidTotal:0,part:0,plan:r.amount}));R.done=new Set();R.covered=new Set();
  window.monthPayments=()=>R;try{shMonth();}finally{window.monthPayments=orig;}
  const tm=t('this_month');let h=0;document.querySelectorAll('#sheet *').forEach(e=>{if(e.children.length===0&&e.textContent.trim()===tm){e.textContent=a.ttl;h++;}});
  document.querySelectorAll('.mp-l small').forEach((s,i)=>{s.textContent=t('date_dm',{day:ordDay(Math.min(rows[i].due,31)),month:monthName(11)});});return h;}"""

MARK = """(a)=>{const st=document.createElement('style');st.id='mqSt';st.textContent='[id*=toast],[class*=toast]{display:none!important}';document.head.appendChild(st);
  if(a.l){const d=document.createElement('div');d.id='mqBadge';d.setAttribute('aria-hidden','true');d.style.cssText='position:fixed;top:60px;right:12px;z-index:99999;width:76px;height:76px;border-radius:50%;background:#304DB5;color:#fff;font:700 52px/76px Georgia,serif;text-align:center;box-shadow:0 2px 10px rgba(0,0,0,.3)';d.textContent=a.l;document.body.appendChild(d);}
  const b=document.createElement('div');b.id='mqBand';b.style.cssText='position:fixed;bottom:0;left:0;right:0;z-index:99998;background:#304DB5;color:#fff;font:700 13px/22px system-ui,sans-serif;text-align:center';b.textContent=a.b;document.body.appendChild(b);}"""
UNMARK = "document.querySelectorAll('#mqBadge,#mqBand,#mqSt').forEach(e=>e.remove())"

async def main():
    res = {}
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME)
        state = None; rows = None
        for W, H in ((440, 956), (320, 568)):
            ctx = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, locale='es-CR', timezone_id='America/Costa_Rica')
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            await pg.clock.set_fixed_time(DIA)
            await pg.goto(URL); await pg.wait_for_timeout(2500)
            await pg.evaluate(PREP); await pg.wait_for_timeout(500)
            res[f'pagado_{W}'] = await pg.evaluate(PAY_ALL)
            if rows is None:
                state = await pg.evaluate("JSON.stringify(S)")
                c2 = await br.new_context(locale='es-CR', timezone_id='America/Costa_Rica')
                await c2.add_init_script(f"try{{localStorage.setItem('homecoming.v7.proto',{json.dumps(state)});}}catch(e){{}}")
                p2 = await c2.new_page(); await p2.clock.set_fixed_time(UNO)
                await p2.goto(URL); await p2.wait_for_timeout(2500)
                rows = [r for r in await p2.evaluate(READ_ROWS) if not r['paid']]
                res['dic_1'] = rows; await c2.close()
            for L, ttl in (('Q', '¿Ya pagaste?'), ('U', '¿Ya pagaste lo que vence hasta el 23 de diciembre?')):
                res[f'tarjeta_{L}_{W}'] = await pg.evaluate(CARD, {'rows': rows, 'ttl': ttl, 'theme': 'light'})
                await pg.wait_for_timeout(400)
                await pg.evaluate(MARK, {'l': L if W == 440 else '', 'b': 'Maqueta · P006 · 24 nov · te pagan el 24'})
                name = f'p006-{L}-dia.png' if W == 440 else f'p006-{L}-320-dia-comprobacion.png'
                await pg.screenshot(path=f'{OUT}/{name}'); await pg.evaluate(UNMARK)
            if W == 440:
                for theme in ('light', 'dark'):
                    res['hoja_' + theme] = await pg.evaluate(SHEET, {'rows': rows, 'ttl': 'Pagos hasta el 23 de diciembre', 'theme': theme})
                    await pg.wait_for_timeout(900)
                    await pg.evaluate(MARK, {'l': '', 'b': 'Maqueta · P006 · después de «Sí»'})
                    await pg.screenshot(path=f'{OUT}/p006-si-hoja-440-{"dia" if theme=="light" else "noche"}.png')
                    await pg.evaluate(UNMARK + ";try{closeSheet(true)}catch(e){}"); await pg.wait_for_timeout(500)
            res[f'errores_{W}'] = errs
            await ctx.close()
        await br.close()
    print(json.dumps(res, ensure_ascii=False))

asyncio.run(main())
