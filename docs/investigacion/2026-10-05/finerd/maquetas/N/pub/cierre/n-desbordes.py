# Medida N1: desbordes, letra mínima de 14 px, botones de al menos 44 × 44 px y «Cambiar» sin pisar nada.
# Pantallas: Hoy (844 y 640), Deudas (carrusel y lista; incluye las dos tarjetas «Tu plan» y «Cuánto va a cada deuda»), Tu plata, Progreso; Ajustes en aj-1 y aj-2 y las pantallas de adentro (ejemplos, respaldo, archivos);
# «Sus datos» del gasto del año, yp-3 (tarjeta, préstamo, compra a cuotas; cerrado y abierto) y las demás hojas con cajitas, con las tres opciones de color; «Pagos de este mes» con fl-1 y fl-2 (y con un nombre largo).
# 320, 360, 384, 390 y 414; día y noche; español e inglés. Uso: python3 n-desbordes.py [--romper] [--rapido]
# Falla si: scroll horizontal del documento o de la hoja; un elemento con el borde fuera de [0, ancho]; texto visible de menos de 14 px; botón o campo de menos de 44 px de alto o de ancho (los chips de moneda
# se cuentan aparte: ya son pregunta); texto de una cajita fuera de su cajita; «Cambiar» de menos de 44 px o encima del texto de arriba o de las cajitas de abajo.
import sys, os, asyncio, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from n_comun import *
APP = os.environ.get('APP', 'N')
JS = """(root)=>{const R=document.querySelector(root);const W=innerWidth,o={W,scrollW:document.documentElement.scrollWidth,hojaScroll:false,fuera:[],chica:[],bajos:[],angostos:[],cajaMal:[],cambiar:[],moneda:[]};if(!R){o.vacio=true;return o}
 if(root==='#sheet'){o.hojaScroll=R.scrollWidth>R.clientWidth+.5;}
 const sig=el=>(el.tagName.toLowerCase()+'.'+(el.className&&el.className.baseVal===undefined?String(el.className).trim().split(/\\s+/).join('.'):'')+(el.id?'#'+el.id:'')+' «'+((el.innerText||'').replace(/\\s+/g,' ').trim().slice(0,24))+'»');
 const vis=el=>{const r=el.getBoundingClientRect();return r.width&&r.height&&getComputedStyle(el).visibility!=='hidden'&&!el.closest('[hidden]')};
 for(const el of R.querySelectorAll('button,.btn,.door,.row-btn,.card,.lrow,.wz-row,.mini .num,.mini .eyebrow,.mini .sub,h1,h2,h3,p,input,select,label,details,summary,.chip,.seg')){
   if(el.closest('.dcar')||el.closest('.lsw-pay')||!vis(el))continue; const r=el.getBoundingClientRect();
   if(r.right>W+.5||r.left<-.5)o.fuera.push(sig(el)+' '+Math.round(r.left)+'-'+Math.round(r.right));}
 const w=document.createTreeWalker(R,NodeFilter.SHOW_TEXT);let n;const vistos=new Set();
 while(n=w.nextNode()){if(!n.textContent.trim())continue;const el=n.parentElement;if(!el||vistos.has(el))continue;vistos.add(el);const cs=getComputedStyle(el);if(cs.display==='none'||cs.visibility==='hidden')continue;
   if(el.closest('.lsw-pay')||el.closest('svg')||el.closest('[aria-hidden=true]')&&!el.closest('.lico'))continue;const r=el.getBoundingClientRect();if(!r.width||!r.height)continue;const fs=parseFloat(cs.fontSize);if(fs<13.99)o.chica.push(sig(el)+' '+fs.toFixed(2)+'px');}
 for(const el of R.querySelectorAll('button:not(.lsw-pay),.btn,.door,.row-btn,.lrow,.dcar-card,.chip,.seg button,summary,input:not([type=checkbox]),select')){if(el.closest('.lsw-pay')||!vis(el))continue;const r=el.getBoundingClientRect();
   const mon=el.matches('.chip')&&el.closest('[aria-label]')&&['₡','$','€','£','MX$'].includes(el.textContent.trim());
   if(mon){if(r.width<43.5)o.moneda.push(el.textContent.trim()+' '+r.width.toFixed(1)+'×'+r.height.toFixed(1));if(r.height<43.5)o.bajos.push(sig(el)+' '+Math.round(r.height)+'px');continue;}
   if(r.height<43.5)o.bajos.push(sig(el)+' '+Math.round(r.height)+'px');
   if(el.matches('button:not(.name),.btn,.chip,summary')&&!el.matches('.door,.row-btn,.lrow,.dcar-card')&&r.width<43.5)o.angostos.push(sig(el)+' '+Math.round(r.width)+'px');}
 for(const c of R.querySelectorAll('.mini')){if(!vis(c))continue;const cr=c.getBoundingClientRect();
   for(const k of c.querySelectorAll('.eyebrow,.num,.sub')){const rg=document.createRange();rg.selectNodeContents(k);const tr=rg.getBoundingClientRect();
     if(tr.width&&(tr.right>cr.right-2+.5||tr.left<cr.left-.5||tr.bottom>cr.bottom+.5))o.cajaMal.push((c.id||'mini')+'.'+k.className+':'+Math.round(tr.right)+'>'+Math.round(cr.right));}}
 for(const row of R.querySelectorAll('.dvy')){const b=row.querySelector('.rc-edit'),r=b.getBoundingClientRect(),prev=row.previousElementSibling,next=row.nextElementSibling,out=[];
   if(r.height<43.5)out.push('alto '+r.height.toFixed(1));if(r.width<43.5)out.push('ancho '+r.width.toFixed(1));
   if(prev){const p=prev.getBoundingClientRect();if(r.top<p.bottom-.5)out.push('pisa lo de arriba '+(p.bottom-r.top).toFixed(1)+' px');}
   if(next){const p=next.getBoundingClientRect();if(r.bottom>p.top+.5)out.push('pisa las cajitas '+(r.bottom-p.top).toFixed(1)+' px');}
   o.cambiar.push({r:[Math.round(r.top),Math.round(r.bottom),Math.round(r.width*10)/10,Math.round(r.height*10)/10],mal:out,hasta:next?Math.round((next.getBoundingClientRect().top-r.bottom)*10)/10:null});}
 return o}"""
CLASES = ['caja-1', 'caja-2', 'caja-3', 'fl-1', 'fl-2', 'aj-2']
def tipo(t): return "(S.debts.find(d=>d.type==='%s')||S.debts[0]).id" % t
CAS = []  # (nombre, clases, js, raiz, preparar)
for nom, tab in (('hoy', 'today'), ('deudas', 'debts'), ('deudas-lista', 'debts'), ('plata', 'savings'), ('progreso', 'progress')):
    CAS.append((nom, '', f"closeSheet(true);setScr=null;dList={'true' if nom=='deudas-lista' else 'false'};tab='{tab}';render()", '#view', ''))
for aj in ('', 'aj-2'):
    n = 'aj2' if aj else 'aj1'
    CAS.append((f'ajustes-{n}', aj, "closeSheet(true);setScr=null;shSettings()", '#view', ''))
    CAS.append((f'ajustes-{n}-respaldo-on', aj, "closeSheet(true);setScr=null;SY={r:'ABCDEFGHJKMNPQRSTVWXYZ0123456789',at:Date.now()-3600000,v:1,h:'x'};shSettings()", '#view', 'SYOFF'))
    for k in (('demo',) if not aj else ('demo', 'sync', 'files')):
        CAS.append((f'ajustes-{n}-{k}', aj, f"closeSheet(true);setScr=null;shSettings();document.querySelector('[data-action=set-sub][data-k={k}]').click()", '#view', ''))
HOJ_CAJAS = [('gasto-anio', 'shYearlyView(S.yearly[0].id)'), ('deuda-hist', 'shHist(S.debts[0].id)'), ('ahorro-entradas', 'shFundLog()'), ('camino', 'shWay()'), ('ysi-extra', "shWhatIf('extra')"), ('ysi-aumento', "shWhatIf('raise')"), ('ysi-gasto', "shWhatIf('surprise')")]
for cj in ('', 'caja-1', 'caja-2', 'caja-3'):
    sf = cj or 'celeste'
    for nom, js in HOJ_CAJAS: CAS.append((f'{nom}-{sf}', cj, f"closeSheet(true);setScr=null;{js}", '#sheet', ''))
    for ty in ('card', 'loan', 'cuotas'):
        pre = 'DEMO:cuotas' if ty == 'cuotas' else ''
        CAS.append((f'yp3-{ty}-{sf}', cj, f"closeSheet(true);setScr=null;shPay({tipo(ty)},140000)", '#sheet', pre))
        CAS.append((f'yp3-{ty}-abierto-{sf}', cj, f"closeSheet(true);setScr=null;shPay({tipo(ty)},140000);document.querySelector('.yp-more summary').click()", '#sheet', pre))
        # cierre de N (A1): al abrir, tarjeta y préstamo muestran «—»; el número aparece al enfocar intereses, así que se mide también con el número a la vista
        if ty != 'cuotas': CAS.append((f'yp3-{ty}-foco-{sf}', cj, f"closeSheet(true);setScr=null;shPay({tipo(ty)},140000);document.querySelector('.yp-more summary').click();document.getElementById('pInt').focus()", '#sheet', pre))
    CAS.append((f'yp3-hipoteca-foco-{sf}', cj, "closeSheet(true);setScr=null;shPay('h1',38500000);document.querySelector('.yp-more summary').click();document.getElementById('pInt').focus()", '#sheet', 'DEMO:house'))
    CAS.append((f'yp3-hipoteca-abrir-{sf}', cj, "closeSheet(true);setScr=null;shPay('h1',38500000)", '#sheet', 'DEMO:house'))
for fl in ('', 'fl-1', 'fl-2'):
    sf = fl or 'M'
    CAS.append((f'pagos-mes-{sf}', fl, "closeSheet(true);setScr=null;shMonth()", '#sheet', ''))
    CAS.append((f'pagos-mes-largo-{sf}', fl, "closeSheet(true);setScr=null;S.debts[0].name='Préstamo hipotecario de la cooperativa de empleados de la municipalidad';shMonth()", '#sheet', 'RESET'))
for nom, js in (('album', 'shAlbum()'), ('ahorro', 'shFund()'), ('dona', 'shTotal()'), ('deuda-editar', 'shDebt(S.debts[0].id)')):
    CAS.append((nom, '', f"closeSheet(true);setScr=null;{js}", '#sheet', ''))
ANCHOS = (320, 360, 384, 390, 414)
async def main(b):
    romper = '--romper' in sys.argv; res = {}; errs = []; casos = 0
    CSS_R = '.yp-amt input{font-size:70px!important}.mini .num{font-size:70px!important}.hint,.body,.lead{font-size:11px!important}.door{min-height:30px!important}#sheet .dvy .rc-edit{margin:-9px 0!important;min-height:26px!important}.set-scr .btn{min-width:20px!important;width:30px!important}'
    sel = [a for a in sys.argv[1:] if a.startswith('--solo=')]
    for W in ANCHOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                ctx, pg = await abrir(b, APP, W, 844, tema, lang=lang, pildora=False)
                if romper: await pg.add_style_tag(content=CSS_R)
                demo = None
                for nom, cls, js, raiz, prep in CAS:
                    if sel and not any(nom.startswith(s[7:]) for s in sel): continue
                    if prep.startswith('DEMO:'):
                        if demo != prep: await pg.evaluate("loadDemo('%s');S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};save()" % prep[5:]); demo = prep
                    elif demo:
                        await pg.evaluate("loadDemo('base');S.lang='%s';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();render()" % (lang, tema)); demo = None
                    await pg.evaluate("document.body.classList.remove(%s);%s" % (','.join(repr(c) for c in CLASES), ("document.body.classList.add(%r)" % cls) if cls else ''))
                    try: await pg.evaluate(js)
                    except Exception as e: res[f'{nom}|{W}|{tema}|{lang}'] = {'error': str(e)[:120]}; continue
                    await pg.wait_for_timeout(450 if raiz == '#sheet' else 650)
                    res[f'{nom}|{W}|{tema}|{lang}'] = await pg.evaluate(JS, raiz); casos += 1
                    if prep == 'SYOFF': await pg.evaluate("SY=null;render(true)")
                    if prep == 'RESET': await pg.evaluate("closeSheet(true);loadDemo('base');S.lang='%s';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();render()" % (lang, tema))
                await pg.evaluate("closeSheet(true);setScr=null;tab='today';render()")
                errs += pg.errs; await ctx.close()
                if not sel:
                    ctx2, pg2 = await abrir(b, APP, W, 640, tema, lang=lang, pildora=False)
                    if romper: await pg2.add_style_tag(content=CSS_R)
                    await ir(pg2, 'today', 700); res[f'hoy-baja|{W}|{tema}|{lang}'] = await pg2.evaluate(JS, '#view'); casos += 1; errs += pg2.errs; await ctx2.close()
    def malo(v): return 'error' in v or v.get('vacio') or v.get('scrollW', 0) > v.get('W', 9999) or v.get('hojaScroll') or v.get('fuera') or v.get('chica') or v.get('bajos') or v.get('angostos') or v.get('cajaMal') or any(c['mal'] for c in v.get('cambiar', []))
    malos = {k: v for k, v in res.items() if malo(v)}
    print('copia:', APP, '| casos:', casos, '| errores de consola:', sorted(set(errs)) or 'ninguno', '| casos con alguna falla:', len(malos))
    por = {}
    for k, v in malos.items():
        nom = k.split('|')[0]
        for tipo_ in ('error', 'vacio', 'hojaScroll'):
            if v.get(tipo_): por.setdefault((nom, tipo_), set()).add(k)
        if v.get('scrollW', 0) > v.get('W', 9999): por.setdefault((nom, 'scroll'), set()).add(k)
        for tipo_ in ('fuera', 'chica', 'bajos', 'angostos', 'cajaMal'):
            for x in v.get(tipo_, []): por.setdefault((nom, tipo_, x.rsplit(' ', 1)[0]), set()).add(k)
        for c in v.get('cambiar', []):
            for x in c['mal']: por.setdefault((nom, 'cambiar', x), set()).add(k)
    for kk in sorted(por, key=str)[:80]: print(' ', kk, len(por[kk]), 'casos, p.ej.', sorted(por[kk])[0])
    mon = sorted({m for v in res.values() for m in v.get('moneda', [])}); print('chips de moneda de menos de 44 px de ancho (aparte, ya son pregunta):', mon)
    cam = [c for v in res.values() for c in v.get('cambiar', [])]
    if cam: print('«Cambiar» del gasto del año: casos', len(cam), '| alto mínimo', min(c['r'][3] for c in cam), '| ancho mínimo', min(c['r'][2] for c in cam), '| espacio mínimo hasta las cajitas', min(c['hasta'] for c in cam if c['hasta'] is not None))
    json.dump(res, open(os.environ.get('OUT') or f'{os.path.dirname(os.path.abspath(__file__))}/salida-desbordes{"-romper" if romper else ""}.json', 'w'), ensure_ascii=False, indent=1)
asyncio.run(con_navegador(main))
