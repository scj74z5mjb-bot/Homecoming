"""Base común de las pruebas de Revisión para 6bn.7 y 6bn.9: carga un estado en la app y lee la hoja del aguinaldo tal como se ve.
Reusa servir(), estado(), deuda(), pago(), gen() y fijos() de dif6bn2.py (sin correr su main)."""
import os, json
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dif6bn2.py')).read()
exec(_src.split('COLECTA = ')[0])

LEE = r"""()=>{const g=document.getElementById('ingSug');if(!g)return null;
 const rows=[...g.querySelectorAll('.ing-r')].map(r=>[r.querySelector('span').innerText.trim(),r.querySelector('strong').innerText.replace(/[  ]/g,' ').trim()]);
 const pk=g.querySelector('.ing-pick');
 return {rows,pick:pk?{label:(pk.querySelector('.ing-pl span')||pk.querySelector('.ing-pl')).innerText.trim(),monto:pk.querySelector('.ing-pl strong')?pk.querySelector('.ing-pl strong').innerText.replace(/[\u00a0\u202f]/g,' ').trim():null,btn:[...pk.querySelectorAll('button')].map(b=>[b.innerText.trim(),b.dataset.v,b.getAttribute('aria-pressed'),b.classList.contains('on')])}:null,
   abierta:sheetOpen()}}"""
COL = r"""()=>{const pl={};monthPayments().forEach(x=>{pl[x.d.id]=x;});const ap=aguiParts();const et=extraTarget(),td=targetDebt();
 return {debts:S.debts.map(d=>({id:d.id,name:d.name,bal:d.balance,live:liveName(d),need:wiNeed(d,pl)})),extraTarget:et?et.name:null,targetDebt:td?td.name:null,
   ap:ap?{A:ap.A,toFund:ap.toFund,toDebt:ap.toDebt,you:ap.you,tg:ap.tg?ap.tg.name:null,pick:!!ap.pick}:null,aguiSobra:S.aguiSobra===undefined?'(sin)':S.aguiSobra}}"""

def num(s):
    if s is None: return None
    t = ''.join(ch for ch in s if ch.isdigit() or ch in '.-')
    return int(t) if t and '.' not in t else (float(t) if t else None)

async def nueva(br, w=390, lang='es'):
    ctx = await br.new_context(viewport={'width': w, 'height': 844}, locale='es-CR' if lang == 'es' else 'en-US', service_workers='block',
                               timezone_id='America/Costa_Rica', reduced_motion='reduce')
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' else None)
    await pg.clock.install(time='2026-12-05T10:00:00-06:00')
    return pg, errs

async def cargar(pg, base, hoy, est):
    await pg.clock.set_system_time(hoy + 'T10:00:00-06:00')
    await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(120)
    sk = pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await pg.wait_for_timeout(150)

async def hoja(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(60)
    await pg.evaluate("()=>{shIng(false)}"); await pg.wait_for_timeout(150)
    return await pg.evaluate(LEE)

async def tocar(pg, v):
    """Toca de verdad el botón «Para vos» (you) o «A tu ahorro» (fund) de «Lo que sobra»."""
    await pg.click(f'#ingSug [data-action=agui-sobra][data-v={v}]'); await pg.wait_for_timeout(150)
    l = await pg.evaluate(LEE)
    l['guardado'] = await pg.evaluate("(k)=>{const o=JSON.parse(localStorage.getItem(k)||'{}');return o.aguiSobra===undefined?'(sin)':o.aguiSobra}", KEY)
    return l
