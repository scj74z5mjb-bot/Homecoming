"""Barrido de cajitas: abre cada pestaña y cada hoja de una versión de la app, saca captura a 440x956 (día y noche, ES)
y lista los textos con datos que no están en cajitas. Uso: python barrido.py <carpeta app> <etiqueta> [pro]
Las hojas se abren llamando a sus funciones (shX()) con el estado puesto a mano: es un barrido para mirar, no una prueba."""
import asyncio, functools, json, os, re, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

APPDIR, TAG = sys.argv[1], sys.argv[2]
PRO = len(sys.argv) > 3 and sys.argv[3] == 'pro'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fotos', TAG)
os.makedirs(OUT, exist_ok=True)
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
RELOJ = '2026-10-21T10:00:00-06:00'
KEY = 'homecoming.v7.proto'
SOLO = os.environ.get('SOLO')


class H(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=APPDIR))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{srv.server_address[1]}'
APP = BASE + '/index.html'

ANALIZA = r"""(rootSel)=>{
const root=document.querySelector(rootSel);if(!root)return null;
const vis=e=>{const r=e.getBoundingClientRect();const q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'&&+q.opacity!==0};
const n=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
const MES='(enero|febrero|marzo|abril|mayo|junio|julio|agosto|setiembre|septiembre|octubre|noviembre|diciembre|ene\\.|feb\\.|mar\\.|abr\\.|may\\.|jun\\.|jul\\.|ago\\.|sept\\.|set\\.|oct\\.|nov\\.|dic\\.|january|february|march|april|june|july|august|september|october|november|december|jan|feb|mar|apr|jun|jul|aug|sep|oct|nov|dec)';
const tok=s=>{const T=[];const re=new RegExp('([₡$€£]\\s?-?[\\d,]+(\\.\\d+)?)|(\\d+(\\.\\d+)?\\s?%)|(\\b\\d[\\d,]*\\s?h\\b)|(\\b'+MES+'\\b(\\s\\d{4})?)|(\\b\\d{1,2}\\b(?=\\s(de|of)\\s))|(\\b\\d[\\d,.]*\\b)','gi');let m;while(m=re.exec(s))T.push(m[0]);return T};
const out=[];const seen=new Set();
const BL='P,LI,SMALL,SPAN,DIV,STRONG,LABEL,H3,H4,A,BUTTON,SUMMARY,TD,TH,EM,B';
for(const e of root.querySelectorAll('*')){
  if(!BL.split(',').includes(e.tagName))continue;if(!vis(e))continue;
  if(e.closest('.cajita'))continue; if(e.closest('#tour,#tourLayer,nav,.tabs,header,#toast,svg,.stk-zoom,.card-art'))continue;
  // un bloque: tiene texto propio (nodo de texto directo no vacío)
  const own=[...e.childNodes].some(c=>c.nodeType===3&&n(c.textContent));if(!own)continue;
  // subir al bloque que lo contiene (p, li, .runway, .row-btn, div con display block)
  let b=e;while(b&&b!==root&&getComputedStyle(b).display.startsWith('inline'))b=b.parentElement;
  if(seen.has(b))continue;seen.add(b);
  const t=n(b.innerText);if(!t)continue;
  const T=tok(t);
  const cls=(b.className&&b.className.baseVal===undefined?b.className:'')||'';
  const r=b.getBoundingClientRect();
  out.push({t:t.slice(0,260),len:t.length,tok:T.length,toks:T.slice(0,8),tag:b.tagName,cls:String(cls).slice(0,60),id:b.id||'',y:Math.round(r.top+(root.id==='view'?scrollY:0))});
}
// cajitas con un mes solo de valor
const meses=[];for(const c of root.querySelectorAll('.cajita')){const nn=c.querySelector('.num');const eb=c.querySelector('.eyebrow');if(!nn)continue;const v=n(nn.textContent);
  if(new RegExp('^'+MES+'(\\s\\d{4})?$','i').test(v))meses.push({rotulo:eb?n(eb.textContent):'',valor:v,id:c.id||'',padre:c.parentElement.id||c.parentElement.className});}
const caj=[...root.querySelectorAll('.cajita')].filter(vis).map(c=>n(c.innerText).slice(0,80));
return {bloques:out,meses,cajitas:caj};}"""


def estado_min():
    return {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 900000, 'hours': 173,
            'essentials': 400000, 'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'debts': [],
            'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': [], 'toured': True,
            'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}}


SETUP = r"""([demo,theme,mut,pro])=>{loadDemo(demo);S.theme=theme;S.name='Ana';S.nameAsked=true;S.toured=true;S.tips={today:true,debts:true,money:true,savings:true,progress:true};
 S.nudge={inst:'2026-10-20',bk:'2026-10-20'};S.bkAt='2026-10-20';
 if(pro&&typeof proS==='function'){const p=proS();p.on=true;p.q={on:true,a:700000};p.g=[
  {id:'g1',d:'2026-10-20',a:6450,k:'com',g:'b',m:'AUTOMERCADO',src:'pegado'},{id:'g2',d:'2026-10-19',a:2500,k:'gus',g:'q',m:'SODA LA ESQUINA',src:'pegado'},
  {id:'g3',d:'2026-10-18',a:35000,k:'',g:'',m:'',src:'mano'},{id:'g4',d:'2026-10-15',a:12000,k:'pas',g:'b',m:'',src:'mano'}];}
 (new Function('S',mut||''))(S);applyTheme();save(true);}"""


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME)
        res = []

        async def nueva(theme, W=440, H=956):
            ctx = await br.new_context(viewport={'width': W, 'height': H}, locale='es-CR', service_workers='block', timezone_id='America/Costa_Rica',
                                       reduced_motion='reduce', color_scheme=theme)
            pg = await ctx.new_page()
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.clock.install(time=RELOJ)
            await pg.goto(BASE + '/manifest.webmanifest')
            await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(estado_min())])
            await pg.goto(APP)
            await pg.wait_for_timeout(700)
            return ctx, pg, errs

        async def preparar(pg, demo, theme, mut=''):
            await pg.evaluate(SETUP, [demo, theme, mut, PRO])
            await pg.goto(APP)
            await pg.wait_for_timeout(700)
            sk = pg.locator('#tourSkip')
            if await sk.count() and await sk.first.is_visible():
                await sk.first.click(); await pg.wait_for_timeout(300)

        async def foto_tab(pg, nombre, tab, theme):
            await pg.evaluate("()=>{try{if(sheetOpen())closeSheet(true)}catch(e){}}")
            await pg.wait_for_timeout(200)
            if tab == 'settings':
                await pg.click('header [data-action=settings]')
            else:
                await pg.click(f'.tabs [data-tab={tab}]')
            await pg.wait_for_timeout(700)
            await pg.evaluate("()=>window.scrollTo(0,0)")
            await pg.wait_for_timeout(200)
            f = os.path.join(OUT, f'{nombre}_{theme}.png')
            await pg.evaluate("()=>{const s=document.createElement('style');s.id='barridoCss';s.textContent='#moreCue,#toast,.tabs{visibility:hidden!important}';document.head.appendChild(s)}")
            await pg.screenshot(path=f, full_page=True)
            await pg.evaluate("()=>{const s=document.getElementById('barridoCss');if(s)s.remove()}")
            a = await pg.evaluate(ANALIZA, '#view')
            if tab == 'settings':
                await pg.evaluate("()=>{try{const b=document.querySelector('[data-action=set-close]');if(b)b.click()}catch(e){}}")
                await pg.wait_for_timeout(400)
            return f, a

        async def foto_hoja(pg, nombre, js, theme, pre_tab='today'):
            await pg.evaluate("()=>{try{if(sheetOpen())closeSheet(true)}catch(e){}}")
            await pg.wait_for_timeout(300)
            await pg.click(f'.tabs [data-tab={pre_tab}]'); await pg.wait_for_timeout(400)
            try:
                await pg.evaluate("()=>{" + js + "}")
            except Exception as ex:
                return None, {'error': str(ex)[:200]}
            await pg.wait_for_timeout(800)
            if not await pg.evaluate("()=>document.getElementById('sheet').classList.contains('open')"):
                return None, {'error': 'no abrió'}
            f = os.path.join(OUT, f'{nombre}_{theme}.png')
            await pg.evaluate("()=>{const t=document.getElementById('toast');if(t)t.style.visibility='hidden'}")
            await pg.screenshot(path=f)
            files = [f]
            sc = await pg.evaluate("()=>{const s=document.getElementById('sheet');return [s.scrollHeight,s.clientHeight]}")
            k = 1
            while sc[0] > sc[1] + 4 and k < 4:
                await pg.evaluate(f"()=>{{const s=document.getElementById('sheet');s.scrollTop={k}*(s.clientHeight-120)}}")
                await pg.wait_for_timeout(300)
                f2 = os.path.join(OUT, f'{nombre}_{theme}_{k + 1}.png')
                await pg.screenshot(path=f2); files.append(f2)
                if await pg.evaluate("()=>{const s=document.getElementById('sheet');return s.scrollTop+s.clientHeight>=s.scrollHeight-2}"):
                    break
                k += 1
            a = await pg.evaluate(ANALIZA, '#sheetBody')
            await pg.evaluate("()=>{const s=document.getElementById('sheet');s.scrollTop=0}")
            return files, a

        TABS = [('hoy', 'today'), ('deudas', 'debts'), ('tuplata', 'savings'), ('progreso', 'progress'), ('ajustes', 'settings')]
        HOJAS = [
            ('h_mes', 'shMonth()'), ('h_total', 'shTotal()'), ('h_ahorro_log', 'shFundLog()'), ('h_pordia', 'shPerDay()'), ('h_mover', 'shMove()'),
            ('h_sigpaso', 'shSavNext()'), ('h_camino', 'shWay()'), ('h_historial', 'shPays()'), ('h_instalar', 'shInst()'), ('h_yapague', "shPay('d1')"),
            ('h_extra', 'shExtra()'), ('h_anual_ver', "shYearlyView('y1')"), ('h_anual_edit', "shYearly('y1')"), ('h_porque', 'shWhy()'),
            ('h_album', 'shAlbum()'), ('h_sticker', 'shStk(achievements().find(a=>a.got||a.done||a.ok)?.id||achievements()[0].id)'),
            ('h_deuda_edit', "shDebt('d1')"), ('h_pago_mes', 'shBudget()'),
            ('h_ysi_extra', "shWhatIf('extra')"), ('h_ysi_aumento', "shWhatIf('raise')"), ('h_ysi_sorpresa', "shWhatIf('surprise')"), ('h_ysi_trabajo', "shWhatIf('job')"),
            ('h_ahorro_agregue', "shFund('add')"), ('h_ahorro_use', "shFund('use')"), ('h_basico', 'shEss()'), ('h_ingreso', 'shIng(false)'),
            ('h_moneda', 'shCurrency()'), ('h_mas', 'shMore()'), ('h_deuda_d1', "shHist('d1')"), ('h_deuda_d3', "shHist('d3')"),
        ]
        if PRO:
            HOJAS += [('p_pro', 'shPro()'), ('p_semana', 'shWeek()'), ('p_gasto', "shGasto('g1')"), ('p_gasto_singrupo', "shGasto('g3')"),
                      ('p_quincena', 'shQuin()'), ('p_porsemana', 'shPxWeek()'), ('p_pegar', 'shPaste()'), ('p_mano', "shHand('')")]
        ESC = [
            ('base', 'base', '', TABS, HOJAS),
            ('sinahorromes', 'base', "S.fund.monthly=0;", [('tuplata', 'savings')], [('h_sigpaso', 'shSavNext()')]),
            ('metacumplida', 'base', "S.fund.balance=2500000;", [('tuplata', 'savings')], [('h_sigpaso', 'shSavNext()')]),
            ('anualpagado', 'base', "S.yearly[0].paid='2026-10-10';S.yearly.push({id:'y4',name:'Matrícula',amount:90000,month:1,once:true,paid:'2026-10-05'});S.yearly.push({id:'y5',name:'Dentista',amount:50000,month:10});",
             [('tuplata', 'savings')], [('h_anual_pagado', "shYearlyView('y1')"), ('h_anual_unavez', "shYearlyView('y4')"), ('h_anual_estemes', "shYearlyView('y5')")]),
            ('deudapagada', 'base', "S.debts[0].balance=0;S.payments.push({id:'px',debt:'dz',name:'Tarjeta vieja',date:'2026-09-01',total:50000,interest:5000,ins:0});",
             [('deudas', 'debts')], [('h_deuda_cero', "shHist('d1')"), ('h_deuda_quitada', "shHist('dz')")]),
            ('sinbasico', 'base', "S.essentials=0;", [('hoy', 'today'), ('tuplata', 'savings')], [('h_sigpaso', 'shSavNext()'), ('h_ysi_sorpresa', "shWhatIf('surprise')")]),
            ('cuotas', 'cuotas', '', [('deudas', 'debts'), ('hoy', 'today')], [('h_cuotas', 'shCuotas()'), ('h_deuda_cuota', "shHist('k2')"), ('h_yapague_cuota', "shPay('k2')"), ('h_mes', 'shMonth()')]),
            ('aguinaldo', 'base', "S.aguinaldo=725000;S.aguiYear=2026;", [('hoy', 'today'), ('tuplata', 'savings')], [('h_ingreso', 'shIng(false)')]),
            ('apretado', 'tight', '', [('hoy', 'today'), ('tuplata', 'savings'), ('progreso', 'progress')], [('h_sigpaso', 'shSavNext()'), ('h_ysi_extra', "shWhatIf('extra')")]),
        ]
        # Armá tu plan: pasos 1-5 (wizOpen y wiz.step)
        for theme in ('light', 'dark'):
            ctx, pg, errs = await nueva(theme)
            for nombre, demo, mut, tabs, hojas in ESC:
                if SOLO and nombre != SOLO:
                    continue
                await preparar(pg, demo, theme, mut)
                for tn, tab in tabs:
                    f, a = await foto_tab(pg, f'{nombre}__{tn}', tab, theme)
                    res.append({'esc': nombre, 'donde': tn, 'theme': theme, 'fotos': [f], 'a': a})
                for hn, js in hojas:
                    fs, a = await foto_hoja(pg, f'{nombre}__{hn}', js, theme, 'savings' if 'ysi' in hn else 'today')
                    res.append({'esc': nombre, 'donde': hn, 'theme': theme, 'fotos': fs, 'a': a})
            if not SOLO:
                await preparar(pg, 'base', theme, '')
                for st in range(1, 6):
                    await pg.evaluate("(n)=>{try{if(sheetOpen())closeSheet(true)}catch(e){};wizOpen();wiz.step=n;render()}", st)
                    await pg.wait_for_timeout(700)
                    f = os.path.join(OUT, f'wiz__paso{st}_{theme}.png')
                    await pg.evaluate("()=>{const s=document.createElement('style');s.id='barridoCss';s.textContent='#moreCue,#toast{visibility:hidden!important}';document.head.appendChild(s)}")
                    await pg.screenshot(path=f, full_page=True)
                    await pg.evaluate("()=>{const s=document.getElementById('barridoCss');if(s)s.remove()}")
                    a = await pg.evaluate(ANALIZA, 'body')
                    res.append({'esc': 'wiz', 'donde': f'paso{st}', 'theme': theme, 'fotos': [f], 'a': a})
                await pg.evaluate("()=>{wiz=null;render()}")
            res.append({'errores': errs, 'theme': theme})
            await ctx.close()
        await br.close()
        with open(os.path.join(OUT, f'analisis{"_" + SOLO if SOLO else ""}.json'), 'w', encoding='utf-8') as fh:
            json.dump(res, fh, ensure_ascii=False, indent=1)
        print('listo', len(res), 'errores:', [r['errores'] for r in res if 'errores' in r])


asyncio.run(main())
