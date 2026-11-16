# Mide contrastes de cada copia (hoy, a, b, c) con colores LEÍDOS de la página (getComputedStyle), fórmula WCAG en wcag.py.
# Uso: python3 medir.py   -> escribe ../medidas.json y imprime un resumen. Solo noche (y una pasada de día de control).
import asyncio,json,os,sys
from playwright.async_api import async_playwright
from wcag import cr,parse
HERE=os.path.dirname(os.path.abspath(__file__))
CHROME=os.environ.get('CHROME','/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
BOTONES_VISTAS=None
SHEETS=["shMonth()","shTotal()","shSettings()","shMore()","shDebt('d1')","shDebt('')","shPay('d1')","shExtra()","shEss()","shBudget()","shFund('add')","shYearly(S.yearly[0].id)","shYearlyView(S.yearly[0].id)","shHist('d1')","shSyncJoin()","shAlbum()","shPays()","shWay()","shSetField('name')","shSetField('sal')","shSetField('pay')"]
SCAN=r"""(redHex)=>{
 const P=s=>{const m=s.match(/rgba?\(([^)]+)\)/);if(!m)return null;const n=m[1].split(/[ ,\/]+/).filter(x=>x!=='').map(Number);return {r:n[0],g:n[1],b:n[2],a:n.length>3?n[3]:1}};
 const eff=el=>{const L=[];let img=false;for(let e=el;e;e=e.parentElement){const cs=getComputedStyle(e);if(cs.backgroundImage!=='none')img=true;const c=P(cs.backgroundColor);if(c&&c.a>0){L.push(c);if(c.a>=1)break}}
   let b={r:255,g:255,b:255};for(let i=L.length-1;i>=0;i--){const c=L[i];b={r:c.r*c.a+b.r*(1-c.a),g:c.g*c.a+b.g*(1-c.a),b:c.b*c.a+b.b*(1-c.a)}}return {rgb:`rgb(${Math.round(b.r)}, ${Math.round(b.g)}, ${Math.round(b.b)})`,img}};
 const h=redHex.replace('#','');const T={r:parseInt(h.slice(0,2),16),g:parseInt(h.slice(2,4),16),b:parseInt(h.slice(4,6),16)};
 const same=c=>c&&c.a>0&&c.r===T.r&&c.g===T.g&&c.b===T.b;
 const sel=e=>{let s=e.tagName.toLowerCase();if(e.id)s+='#'+e.id;if(e.className&&typeof e.className==='string')s+='.'+e.className.trim().split(/\s+/).join('.');const a=e.getAttribute('data-action');if(a)s+='[data-action='+a+']';return s};
 const out=[];
 for(const e of document.body.querySelectorAll('*')){const cs=getComputedStyle(e);const r=e.getBoundingClientRect();const vis=r.width>0&&r.height>0&&cs.visibility!=='hidden'&&cs.display!=='none';
   const props=[];
   if(same(P(cs.color)))props.push('color');
   if(same(P(cs.backgroundColor)))props.push('background');
   if(cs.borderTopStyle!=='none'&&parseFloat(cs.borderTopWidth)>0&&same(P(cs.borderTopColor)))props.push('border');
   if(!props.length)continue;
   const bg=eff(props.includes('background')?(e.parentElement||e):e);
   out.push({sel:sel(e),props,text:(e.textContent||'').trim().slice(0,40),visible:vis,color:cs.color,background:cs.backgroundColor,border:cs.borderTopColor,bw:cs.borderTopWidth,bgBehind:bg.rgb,bgImage:bg.img,fontSize:cs.fontSize,fontWeight:cs.fontWeight})}
 return out}"""
async def preparar(pg,tema):
    await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};S.theme='%s';save(true);applyTheme();render()"%tema)
async def recorrer(pg,tema,tokenhex):
    usos=[]
    vistas=[]
    for tab in ('today','debts','savings','progress'): vistas.append(('tab:'+tab,"closeSheet(true);tab='%s';render()"%tab))
    for sh in SHEETS: vistas.append(('hoja:'+sh,"closeSheet(true);"+sh))
    for st in range(6): vistas.append(('wiz:%d'%st,"closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<%d;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}"%st))
    for n,js in vistas:
        try: await pg.evaluate(js)
        except Exception as e: usos.append({'vista':n,'error':str(e)[:100]});continue
        await pg.wait_for_timeout(350)
        for u in await pg.evaluate(SCAN,tokenhex): u['vista']=n;usos.append(u)
    await pg.evaluate("wiz=null;closeSheet(true);tab='today';render()")
    return usos
PROBE=r"""(redHex)=>{ /* mete un <span class=warn> y un .onb-err con texto dentro de cada contenedor real y mide su fondo */
 const res=[];const P=s=>{const m=s.match(/rgba?\(([^)]+)\)/);const n=m[1].split(/[ ,\/]+/).filter(x=>x!=='').map(Number);return {r:n[0],g:n[1],b:n[2],a:n.length>3?n[3]:1}};
 const eff=el=>{const L=[];for(let e=el;e;e=e.parentElement){const c=P(getComputedStyle(e).backgroundColor);if(c.a>0){L.push(c);if(c.a>=1)break}}let b={r:255,g:255,b:255};for(let i=L.length-1;i>=0;i--){const c=L[i];b={r:c.r*c.a+b.r*(1-c.a),g:c.g*c.a+b.g*(1-c.a),b:c.b*c.a+b.b*(1-c.a)}}return `rgb(${Math.round(b.r)}, ${Math.round(b.g)}, ${Math.round(b.b)})`};
 for(const [clase,q] of [['warn','.hero'],['warn','.card'],['warn','.focus-card'],['warn','#sheet'],['warn','#confirm'],['onb-err','.card'],['onb-err','#sheet'],['onb-err','.wiz']]){
   const c=document.querySelector(q);if(!c||!c.getBoundingClientRect().width)continue;
   const s=document.createElement('span');s.className=clase;s.textContent='x';c.appendChild(s);const cs=getComputedStyle(s);
   res.push({clase,contenedor:q,color:cs.color,bg:eff(s)});s.remove()}
 return res}"""
async def main():
    R={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for op in ('hoy','a','b','c'):
            url='file://'+os.path.abspath(os.path.join(HERE,'..','copias',op,'index.html'))
            for tema in ('dark','light'):
                ctx=await b.new_context(viewport={'width':440,'height':956},color_scheme=tema,device_scale_factor=1,locale='es-CR')
                pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
                await pg.goto(url);await pg.wait_for_timeout(300);await preparar(pg,tema)
                tok=(await pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--red')")).strip()
                # --- botón de la confirmación (camino: hoja de una deuda -> «Quitar» -> pregunta; es el mismo botón de las otras 3 confirmaciones rojas)
                await pg.evaluate("closeSheet(true);tab='debts';render();shDebt('d1')");await pg.wait_for_timeout(300)
                await pg.evaluate("document.querySelector('[data-action=debt-remove]').click()");await pg.wait_for_timeout(600)
                btn=await pg.evaluate("""()=>{const y=document.getElementById('confirmYes'),cs=getComputedStyle(y),f=document.getElementById('confirm');
                  return {danger:y.classList.contains('danger'),texto:y.textContent,color:cs.color,background:cs.backgroundColor,border:cs.borderTopColor,bw:cs.borderTopWidth,padding:cs.padding,height:y.getBoundingClientRect().height,
                          panel:getComputedStyle(f).backgroundColor,panelBorder:getComputedStyle(f).borderTopColor,
                          no:{color:getComputedStyle(document.getElementById('confirmNo')).color,background:getComputedStyle(document.getElementById('confirmNo')).backgroundColor,height:document.getElementById('confirmNo').getBoundingClientRect().height}}}""")
                await pg.evaluate("answer(false);closeSheet(true)");await pg.wait_for_timeout(300)
                usos=await recorrer(pg,tema,tok)
                probes=await pg.evaluate("closeSheet(true);tab='today';render();0") 
                pr=[]
                for q in ("tab='today';render()","tab='debts';render()","openSheet('<h3>x</h3>')","wizOpen()"):
                    await pg.evaluate("closeSheet(true);wiz=null;"+q);await pg.wait_for_timeout(300)
                    for x in await pg.evaluate(PROBE,tok): 
                        if x not in pr: pr.append(x)
                await pg.evaluate("wiz=null;closeSheet(true)")
                R[f'{op}|{tema}']={'token':tok,'boton':btn,'usos':usos,'probes':pr,'errores':errs}
                await ctx.close()
        await b.close()
    json.dump(R,open(os.path.join(HERE,'..','medidas.json'),'w'),indent=1,ensure_ascii=False)
    # --- resumen
    for k,v in R.items():
        bt=v['boton'];print(k,'token',v['token'],'| botón letra',bt['color'],'fondo',bt['background'],'borde',bt['border'],bt['bw'],'| panel',bt['panel'],'| errores',v['errores'])
if __name__=="__main__": asyncio.run(main())
