# La banda de F3 en reposo, a la mitad y pegada, con la frase de las horas. Saca recortes de la banda y mide dónde cae el texto.
# python3 banda-igual.py <salida> [today|savings] [lang es|en]
import sys, os, json
from playwright.sync_api import sync_playwright
SP='/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad'
CHROME=os.environ.get('CHROME','/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
out=sys.argv[1]; tab=sys.argv[2] if len(sys.argv)>2 else 'today'; lang=sys.argv[3] if len(sys.argv)>3 else 'es'
SIZES=[(int(a.split('x')[0]),int(a.split('x')[1])) for a in os.environ.get('SIZES','390x844,375x667,320x568').split(',')]
os.makedirs(out,exist_ok=True)
JS="""()=>{const b=document.querySelector('#view .f3-band');if(!b)return null;const r=b.getBoundingClientRect();
 const tx=b.querySelector('.f3-txt'),rg=document.createRange();rg.selectNodeContents(tx);const rr=[...rg.getClientRects()].filter(q=>q.width>0);
 const L=Math.min(...rr.map(q=>q.left)),R=Math.max(...rr.map(q=>q.right)),T=Math.min(...rr.map(q=>q.top)),B=Math.max(...rr.map(q=>q.bottom));
 return {visibleTop:Math.round(Math.max(r.top,0)),bottom:Math.round(r.bottom),visibleH:Math.round(r.bottom-Math.max(r.top,0)),p:b.style.getPropertyValue('--p')||'(css)',scrollY:Math.round(scrollY),
  texto:{izq:Math.round(L-r.left),der:Math.round(R-r.left),arriba:Math.round(T-r.top),abajo:Math.round(B-r.top),lineas:new Set(rr.map(q=>Math.round(q.top/4))).size},bandW:Math.round(r.width),bandH:Math.round(r.height)}}"""
res=[]; errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME)
    for (W,H) in SIZES:
        for tema in ('light','dark'):
            ctx=b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR',color_scheme=tema)
            pg=ctx.new_page()
            pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
            pg.clock.set_fixed_time('2026-10-05T15:00:00'); pg.goto('file://'+SP+'/maq-F3/app/index.html'); pg.wait_for_timeout(400)
            pg.evaluate("loadDemo('base');S.lang='%s';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='%s';render()"%(lang,tema,tab))
            pg.wait_for_timeout(1500)
            if tab=='today': pg.evaluate("S.name='';S.nameAsked=false;justPaid=true;render()"); pg.wait_for_timeout(1200)  # más contenido abajo para que la página baje
            pg.add_style_tag(content='#moreCue,#toast{display:none!important}')
            nm='dia' if tema=='light' else 'noche'
            y0=pg.evaluate("(()=>{const b=document.querySelector('#view .f3-band');return Math.round(b.getBoundingClientRect().top+scrollY)})()"); h=pg.evaluate("document.querySelector('#view .f3-band').offsetHeight")
            for estado,y in (('reposo',0),('mitad',y0+(h-64)//2),('pegada',y0+h)):
                pg.evaluate("window.scrollTo(0,%d)"%y); pg.wait_for_timeout(500)
                m=pg.evaluate(JS); m.update({'pantalla':f'{W}x{H}','tema':nm,'estado':estado,'lang':lang,'altoPagina':pg.evaluate('document.documentElement.scrollHeight')}); res.append(m)
                bb=pg.evaluate("(()=>{const r=document.querySelector('#view .f3-band').getBoundingClientRect();return [r.left,Math.max(r.top,0),r.width,r.bottom-Math.max(r.top,0)]})()")
                pg.screenshot(path=f'{out}/{tab}-{W}x{H}-{nm}-{estado}-{lang}.png',clip={'x':0,'y':max(0,bb[1]-4),'width':W,'height':bb[3]+8})
            ctx.close()
    b.close()
for m in res: print(json.dumps(m,ensure_ascii=False))
print('errores:',errs or 'ninguno')
