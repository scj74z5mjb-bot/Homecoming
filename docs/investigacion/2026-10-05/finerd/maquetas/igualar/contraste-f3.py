# Contraste del texto de la banda de F3 a medio encoger, calculado con los TOKENS (no con píxeles de captura).
# Qué se calcula: color del texto (token) contra el velo (token --hero) con la opacidad que el CSS le da en ese lugar, puesto sobre el peor color del arte
# (los tokens del arte: tinta, índigo, papel, celeste, y albaricoque/durazno de la paleta del arte). Las paradas del degradado y la opacidad se leen del CSS ya calculado por el navegador;
# la posición del texto sale del DOM. El peor caso del rectángulo del texto es su esquina de arriba a la derecha (donde el velo es más débil).
# python3 contraste-f3.py [antes|ahora]
import sys, os, re, json
from playwright.sync_api import sync_playwright
SP='/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad'
CHROME=os.environ.get('CHROME','/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
que=sys.argv[1] if len(sys.argv)>1 else 'ahora'
TAB=os.environ.get('TAB','today')  # TAB=savings mide la banda de Tu plata (la mesa)
APP=SP+('/igualar/orig-F3/app/index.html' if que=='antes' else '/maq-F3/app/index.html')
ARTE={'tinta #252B3A':(0x25,0x2B,0x3A),'índigo #304DB5':(0x30,0x4D,0xB5),'papel #F6F1E7':(0xF6,0xF1,0xE7),'celeste #DBE5F1':(0xDB,0xE5,0xF1),'albaricoque #F2A97E':(0xF2,0xA9,0x7E),'durazno #F8DCC8':(0xF8,0xDC,0xC8)}
def hexrgb(h):
    h=h.strip().lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=.03928 else (((v/255)+.055)/1.055)**2.4
    r,g,b=[f(v) for v in c]; return .2126*r+.7152*g+.0722*b
def ratio(a,b):
    la,lb=lum(a),lum(b); hi,lo=max(la,lb),min(la,lb); return (hi+.05)/(lo+.05)
def stops(css):
    inner=css[css.index('(')+1:css.rindex(')')]
    parts=[];d=0;cur=''
    for ch in inner:
        if ch=='(':d+=1
        if ch==')':d-=1
        if ch==',' and d==0: parts.append(cur.strip());cur=''
        else: cur+=ch
    parts.append(cur.strip())
    out=[]
    for k,s in enumerate(parts):
        if s.startswith('to '): continue
        m=re.search(r'/\s*([\d.]+)\)',s); a=float(m.group(1)) if m else (0.0 if 'rgba(0, 0, 0, 0)' in s else 1.0)
        pm=re.search(r'([\d.]+)%\s*$',s); out.append([float(pm.group(1))/100 if pm else None,a])
    out[0][0]=out[0][0] if out[0][0] is not None else 0.0
    if out[-1][0] is None: out[-1][0]=1.0
    return out
def alpha_at(st,f):
    if f<=st[0][0]: return st[0][1]
    for (f0,a0),(f1,a1) in zip(st,st[1:]):
        if f<=f1: return a0+(a1-a0)*((f-f0)/(f1-f0) if f1>f0 else 0)
    return st[-1][1]
JS="""()=>{const b=document.querySelector('#view .f3-band'),art=b.querySelector('.f3-art'),r=b.getBoundingClientRect(),H=b.offsetHeight,W=b.offsetWidth;
 const rects=(el)=>{const rg=document.createRange();rg.selectNodeContents(el);return [...rg.getClientRects()].filter(q=>q.width>1&&q.height>1).map(q=>[q.left-r.left,q.top-r.top,q.right-r.left,q.bottom-r.top])};
 const out={W,H,p:parseFloat(b.style.getPropertyValue('--p')||'0'),oa:parseFloat(getComputedStyle(art,'::after').opacity),ob:parseFloat(getComputedStyle(art,'::before').opacity),
  ga:getComputedStyle(art,'::after').backgroundImage,gb:getComputedStyle(art,'::before').backgroundImage,
  hero:getComputedStyle(b).getPropertyValue('--hero').trim(),text:getComputedStyle(document.body).getPropertyValue('--text').trim(),cta:getComputedStyle(document.body).getPropertyValue('--cta').trim(),piezas:[]};
 const eb=b.querySelector('.eyebrow');
 if(eb){out.piezas.push({que:'rótulo («'+eb.textContent.trim().slice(0,28)+'»)',color:getComputedStyle(eb).color,rects:rects(eb),grande:false})}
 const bg=b.querySelector('.big');if(bg)out.piezas.push({que:'cifra («'+bg.textContent.trim().slice(0,12)+'»)',color:getComputedStyle(bg).color,rects:rects(bg),grande:true});
 const hh=b.querySelector('.hh');
 if(hh){const tn=[...hh.childNodes].filter(n=>n.nodeType===3&&n.textContent.trim());
   tn.forEach(n=>{const rg=document.createRange();rg.selectNodeContents(n);out.piezas.push({que:'frase («'+n.textContent.trim().slice(0,28)+'»)',color:getComputedStyle(hh).color,rects:[...rg.getClientRects()].filter(q=>q.width>1).map(q=>[q.left-r.left,q.top-r.top,q.right-r.left,q.bottom-r.top]),grande:false})});
   const n=hh.querySelector('.hh-n');if(n)out.piezas.push({que:'cifra',color:getComputedStyle(n).color,rects:rects(n),grande:true});}
 return out}"""
def rgbstr(c):
    m=re.findall(r'[\d.]+',c); return tuple(round(float(x)) for x in m[:3])
res=[]; peor_global=99
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME)
    for (W,H) in [(390,844),(375,667),(320,568)]:
        for tema in ('light','dark'):
            for lang in ('es','en'):
                ctx=b.new_context(viewport={'width':W,'height':H},locale='es-CR',color_scheme=tema); pg=ctx.new_page()
                pg.clock.set_fixed_time('2026-10-05T15:00:00'); pg.goto('file://'+APP); pg.wait_for_timeout(400)
                pg.evaluate("loadDemo('base');S.lang='%s';S.name='';S.nameAsked=false;S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='%s';justPaid=%s;render()"%(lang,tema,TAB,'true' if TAB=='today' else 'false'))
                pg.wait_for_timeout(1500); pg.add_style_tag(content='#moreCue,#toast{display:none!important}')
                y0=pg.evaluate("(()=>{const b=document.querySelector('#view .f3-band');return Math.round(b.getBoundingClientRect().top+scrollY)})()"); h=pg.evaluate("document.querySelector('#view .f3-band').offsetHeight")
                for estado,y in [('p%.1f'%f,y0+round((h-64)*f)) for f in ((0.5,) if os.environ.get('SOLO_MITAD') else (0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0))]:
                    pg.evaluate("window.scrollTo(0,%d)"%y); pg.wait_for_timeout(500)
                    d=pg.evaluate(JS); hero=hexrgb(d['hero']) if d['hero'].startswith('#') else rgbstr(d['hero'])
                    sa,sb=stops(d['ga']),stops(d['gb'])
                    for pz in d['piezas']:
                        fg=rgbstr(pz['color']); worst=None; porarte={}
                        for (x0,y0_,x1,y1) in pz['rects']:
                            aa=alpha_at(sa,y0_/d['H']); ab=alpha_at(sb,x1/d['W'])
                            A=1-(1-d['oa']*aa)*(1-d['ob']*ab)
                            for nm,art in ARTE.items():
                                comp=tuple(A*hero[i]+(1-A)*art[i] for i in range(3)); rr=ratio(fg,comp)
                                porarte[nm]=min(porarte.get(nm,99),round(rr,2))
                                if worst is None or rr<worst[0]: worst=(rr,nm,A)
                        if worst:
                            res.append({'pantalla':f'{W}x{H}','tema':'dia' if tema=='light' else 'noche','lang':lang,'p':d['p'],'pieza':pz['que'],'grande':pz['grande'],'velo_en_el_texto':round(worst[2],2),'peor_arte':worst[1],'contraste':round(worst[0],2),'por_arte':porarte,'color_texto':'#%02X%02X%02X'%fg,'minimo':3.0 if pz['grande'] else 4.5,'cumple':worst[0]>=(3.0 if pz['grande'] else 4.5)})
                ctx.close()
    b.close()
for r in res: print(json.dumps(r,ensure_ascii=False))
sm=[r for r in res if not r['grande']]; 
print('PEOR (texto chico, todos los casos):',min(r['contraste'] for r in sm),'· del día:',min(r['contraste'] for r in sm if r['tema']=='dia'),'· casos que no cumplen:',[ (r['pantalla'],r['tema'],r['lang'],r['pieza'],r['contraste']) for r in res if not r['cumple']])
