# Desbordes de la maqueta P (la medida de o-desbordes.py de la O, la misma función de medir, con las pantallas y hojas nuevas del PRO).
# Falla si: scroll horizontal; un elemento con el borde fuera de [0, ancho]; texto visible de menos de 14 px; botón, fila, campo o botón de .seg de menos de 44 px de alto
# (o de ancho, los botones); texto de una cajita fuera de su cajita; o si falta la pieza del PRO que el caso tiene que mostrar (así falla con la O cerrada: APP=O).
# Pantallas: Tu plata con el PRO (ejemplo del PRO, que no alcanza, pasándose de lo que queda, a 5 días del pago y con montos de 9 cifras); hojas: «Por semana» (S2a, las tres formas),
# «Lo gastado este mes», el ingreso con la quincena, «Lo básico» con la puerta (con el PRO y sin el PRO) y la oferta del PRO.
# 320, 360, 384, 390 y 414; día y noche; español e inglés. Uso: APP=P|O python3 p-desbordes.py [--romper] [--solo=nombre]
import sys, os, asyncio, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p_comun import *
APP = os.environ.get('APP', 'P')
_AQ = os.path.dirname(os.path.abspath(__file__))   # o-desbordes.py: al lado (en el scratchpad) o en la carpeta de la O del repo (maquetas/O/pub/guiones)
_OD = next((x for x in (os.path.join(_AQ, 'o-desbordes.py'), os.path.join(_AQ, '..', '..', '..', 'O', 'pub', 'guiones', 'o-desbordes.py')) if os.path.exists(x)), None)
_O = open(_OD, encoding='utf-8').read() if _OD else None
# la misma función de medir de o-desbordes.py (copiada tal cual; se compara con la de la O al arrancar)
JS = """(root)=>{const R=document.querySelector(root);const W=innerWidth,o={W,scrollW:document.documentElement.scrollWidth,hojaScroll:false,fuera:[],chica:[],bajos:[],angostos:[],cajaMal:[],cambiar:[],moneda:[]};if(!R){o.vacio=true;return o}
 if(root==='#sheet'){o.hojaScroll=R.scrollWidth>R.clientWidth+.5;}
 const sig=el=>(el.tagName.toLowerCase()+'.'+(el.className&&el.className.baseVal===undefined?String(el.className).trim().split(/\\s+/).join('.'):'')+(el.id?'#'+el.id:'')+' «'+((el.innerText||'').replace(/\\s+/g,' ').trim().slice(0,24))+'»');
 const vis=el=>{const r=el.getBoundingClientRect();return r.width&&r.height&&getComputedStyle(el).visibility!=='hidden'&&!el.closest('[hidden]')};
 for(const el of R.querySelectorAll('button,.btn,.door,.row-btn,.card,.lrow,.wz-row,.mini .num,.mini .eyebrow,.mini .sub,h1,h2,h3,p,input,select,label,details,summary,.chip,.seg')){
   if(el.closest('.dcar')||el.closest('.lsw-pay')||!vis(el))continue; if(el.closest('.stk-tira')){const fg=el.closest('figure');if(fg&&[...fg.parentElement.children].indexOf(fg)>2)continue;} const r=el.getBoundingClientRect();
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
_lit = lambda t: re.search(r'JS = """(.*?)"""', t, re.S).group(1)
if _O: assert _lit(open(os.path.abspath(__file__), encoding='utf-8').read()) == _lit(_O), 'la función de medir ya no es la de o-desbordes.py'
# datos de los casos (el mismo ejemplo del PRO del panel: tres gastos y quincena con ₡700,000 del 1 al 15)
G3 = "[{id:'a1',d:'2026-10-01',a:35000,g:'b'},{id:'a2',d:'2026-10-03',a:8000,g:'q'},{id:'a3',d:'2026-10-05',a:12000,g:'q'}]"
PREP = {
 'pro': f"loadDemo('base');S.pro={{g:{G3},q:{{on:true,a:700000}}}};",
 'justo': f"loadDemo('tight');S.pro={{g:{G3},q:{{on:true,a:300000}}}};",
 'pasado': "loadDemo('base');S.pro={g:[{id:'p1',d:'2026-10-05',a:46292,g:'q'}]};",
 'cinco': f"loadDemo('base');S.payday=10;S.pro={{g:{G3}}};",
 'grande': "loadDemo('base');S.salary=145000000;S.essentials=80000000;S.budget=52000000;S.fund.monthly=6000000;S.pro={g:[{id:'g1',d:'2026-10-05',a:2000000,g:'q'},{id:'g2',d:'2026-10-04',a:35000000,g:'b'}],q:{on:true,a:70000000}};",
 'cuatro': "loadDemo('base');S.pro={g:[{id:'c1',d:'2026-10-01',a:35000,g:'b'},{id:'c2',d:'2026-10-02',a:8000,g:'q'},{id:'c3',d:'2026-10-04',a:1250,g:'q'},{id:'c4',d:'2026-10-05',a:12000,g:'q'}],q:{on:true,a:700000}};",
}
CAS = []  # (nombre, clase en body, datos, js, raíz, pieza que tiene que estar)
def A(nom, cls, datos, js, raiz, pieza): CAS.append((nom, cls, datos, js, raiz, pieza))
A('plata-pro', 'pp-on', 'pro', "tab='savings';render()", '#view', '#ppWk')
A('plata-pro-justo', 'pp-on', 'justo', "tab='savings';render()", '#view', '#ppQuin')
A('plata-pro-pasado', 'pp-on', 'pasado', "tab='savings';render()", '#view', '#ppWk')
A('plata-pro-5dias', 'pp-on', 'cinco', "tab='savings';render()", '#view', '#ppWk')
A('plata-pro-grande', 'pp-on', 'grande', "tab='savings';render()", '#view', '#ppQuin')
A('hoja-s2a', 'pp-on', 'pro', "shS2a()", '#sheet', '.pp-s2a')
A('hoja-s2a-pasado', 'pp-on', 'pasado', "shS2a()", '#sheet', '.pp-s2a')
A('hoja-s2a-5dias', 'pp-on', 'cinco', "shS2a()", '#sheet', '.pp-s2a')
A('hoja-s2a-grande', 'pp-on', 'grande', "shS2a()", '#sheet', '.pp-s2a')
A('hoja-gastado', 'pp-on', 'cuatro', "shSpent()", '#sheet', '.pp-list')
A('hoja-ingreso-pro', 'pp-on', 'pro', "shSettings('sSal')", '#sheet', '#pQa')
A('hoja-basico-pro', 'pp-on', 'pro', "shEss()", '#sheet', '.pp-doors')
A('hoja-basico-sin', 'pp-door', 'pro', "shEss()", '#sheet', '.pp-doors')
A('hoja-oferta', 'pp-door', 'pro', "shOffer()", '#sheet', '.pp-price')
ANCHOS = (320, 360, 384, 390, 414)
async def main(b):
    romper = '--romper' in sys.argv; res = {}; errs = []; casos = 0
    CSS_R = '.mini .num{font-size:70px!important}.hint,.body,.lead{font-size:11px!important}.door{min-height:30px!important}#ppSpent .seg button{min-height:30px!important}.pp-pair .btn{min-width:20px!important;width:30px!important}'
    sel = [a[7:] for a in sys.argv[1:] if a.startswith('--solo=')]
    for W in ANCHOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                ctx, pg = await abrir(b, APP, W, 844, tema, lang=lang, pildora=False)
                if romper: await pg.add_style_tag(content=CSS_R)
                for nom, cls, datos, js, raiz, pieza in CAS:
                    if sel and not any(nom.startswith(s) for s in sel): continue
                    await pg.evaluate("closeSheet(true);setScr=null;document.body.classList.remove('pp-on','pp-door');document.body.classList.add('%s');%sS.lang='%s';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='savings';render()" % (cls, PREP[datos], lang, tema))
                    await pg.wait_for_timeout(250)
                    try: await pg.evaluate(js)
                    except Exception as e: res[f'{nom}|{W}|{tema}|{lang}'] = {'error': str(e)[:120]}; continue
                    await pg.wait_for_timeout(450 if raiz == '#sheet' else 700)
                    r = await pg.evaluate(JS, raiz); r['pieza'] = await pg.evaluate("(s)=>!!document.querySelector(s)", pieza)
                    res[f'{nom}|{W}|{tema}|{lang}'] = r; casos += 1
                errs += pg.errs; await ctx.close()
    def malo(v): return 'error' in v or v.get('vacio') or not v.get('pieza') or v.get('scrollW', 0) > v.get('W', 9999) or v.get('hojaScroll') or v.get('fuera') or v.get('chica') or v.get('bajos') or v.get('angostos') or v.get('cajaMal')
    malos = {k: v for k, v in res.items() if malo(v)}
    print('copia:', APP, '| romper:', romper, '| casos:', casos, '| errores de consola:', sorted(set(errs)) or 'ninguno', '| casos con alguna falla:', len(malos))
    por = {}
    for k, v in malos.items():
        nom = k.split('|')[0]
        for tipo_ in ('error', 'vacio', 'hojaScroll'):
            if v.get(tipo_): por.setdefault((nom, tipo_), set()).add(k)
        if not v.get('pieza'): por.setdefault((nom, 'falta la pieza del PRO'), set()).add(k)
        if v.get('scrollW', 0) > v.get('W', 9999): por.setdefault((nom, 'scroll'), set()).add(k)
        for tipo_ in ('fuera', 'chica', 'bajos', 'angostos', 'cajaMal'):
            for x in v.get(tipo_, []): por.setdefault((nom, tipo_, x.rsplit(' ', 1)[0]), set()).add(k)
    for kk in sorted(por, key=str)[:60]: print(' ', kk, len(por[kk]), 'casos, p.ej.', sorted(por[kk])[0])
    json.dump(res, open(os.environ.get('OUT') or f'{os.path.dirname(os.path.abspath(__file__))}/salida-p-desbordes{"-romper" if romper else ""}{"-" + APP if APP != "P" else ""}.json', 'w'), ensure_ascii=False, indent=1)
    print('OK' if not malos and not errs else 'FALLA')
    return not malos and not errs
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
