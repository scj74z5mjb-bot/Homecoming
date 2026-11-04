"""v7.61 · paso 5 de Armá tu plan: montos largos (spec 8b, Wilmer 15 oct, tarjetas p25 A y p26 A).
Regla que se vigila, escrita aquí y no sacada de la pantalla:
  p25 A · «Lo de más» (en inglés «On top») va en un renglón; los dos montos de esa caja (los mínimos y lo de más) se hacen más chicos,
          iguales entre sí, solo cuando no caben (con 7 cifras hasta 14 px, con 8 hasta 12,5 px); la caja queda igual de alta.
  p26 A · los dos números de arriba («Al mes» y «Terminás») más chicos, iguales en las dos cajas, solo cuando el monto no entra en su caja
          sin tocar el margen de adentro (con ₡100,000,000 de 17 a 14,5 px; con 8 cifras a 16 o 16,5 px).
Qué comprueba, a 320, 360 y 390 px, en español e inglés, de día y de noche:
  c1  montos cortos (hasta 6 cifras): los mismos tamaños y alturas que la v7.60.2 (09080dc; se baja con git show y se mide aparte), siempre que en aquella cupieran;
  c2  «Lo de más» con 7 u 8 cifras: etiqueta y «Cambiar» en un renglón y sin pisarse, el monto dentro del borde de la caja, los dos montos con el mismo tamaño,
      tamaño de al menos 12,5 px, la caja del recibo con la misma altura que con un monto corto (tolerancia 1 px) y no más chico de lo necesario;
  c3  los dos números de arriba (8 y 9 cifras): un renglón, dentro del relleno de su caja (0,3 px de holgura por subpíxeles), el mismo tamaño,
      y no más chico de lo necesario (con medio px más ya no cabría); si a ese ancho caben con el tamaño normal, se quedan en el normal;
  c4  lo demás del paso 5: las dos cajas de arriba del mismo ancho y alto, sin desborde horizontal, sin errores de consola, sin hueco debajo del último renglón.
«No más chico de lo necesario» se mide con una cuenta propia de esta prueba (no la del código): se sube medio px, se mide otra vez y tiene que NO caber.
APP=ruta/al/index.html prueba otro index (con el de 09080dc, la v7.61 sin este cambio, tiene que fallar c2 y c3). OLD=ruta cambia el index de comparación de c1.
SOLO=nombre-de-escenario corre uno. Correr desde pruebas/, con la letra del contenedor y con FONTCONFIG_FILE=$PWD/letra-angosta.conf. Usa assert."""
import asyncio,os,subprocess,tempfile,json,shutil
from playwright.async_api import async_playwright
AQUI=os.path.dirname(os.path.abspath(__file__))
APP='file://'+os.path.abspath(os.environ.get('APP',os.path.join(AQUI,'..','app','index.html')))
VIEJO_REF='09080dc'
_tmp=tempfile.mkdtemp(prefix='v761monto-')
if os.environ.get('OLD'): OLD='file://'+os.path.abspath(os.environ['OLD'])
else:
    _p=os.path.join(_tmp,'index.html')
    open(_p,'wb').write(subprocess.check_output(['git','-C',AQUI,'show',VIEJO_REF+':app/index.html']))
    OLD='file://'+_p
BASE={'cur':'₡','onboarded':True,'name':'','nameAsked':True,'salary':900000,'hours':173,'essentials':400000,'payday':30,'method':'snowball','planDone':True,
 'fund':{'balance':0,'monthly':0},'yearly':[],'aguinaldo':0,'payments':[],'toured':True,'tips':{'today':True,'debts':True,'money':True,'pro':True,'progress':True,'progress2':True}}
JS_PASO5="closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<5;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}"
def deuda(bal,mn): return [{'id':'g1','onb':False,'name':'Popular','type':'loan','balance':bal,'apr':22,'min':mn,'due':20,'ins':0}]
# nombre: (saldo, mínimo, presupuesto al mes, grupo). Lo de más = presupuesto − mínimo. Saldo ≈ 25 veces el presupuesto para que el plan termine.
def sc(mn,bud,grp): return (bud*25,mn,bud,grp)
ESC={
 'corto-5':       (2000000,30000,150000,'corto'),
 'corto-6-tope':  (25000000,30000,999999,'corto'),     # arriba 6 cifras; lo de más ₡969,999
 'corto-6-mas':   (15000000,30000,700000,'corto'),     # lo de más ₡670,000
 'mas7':          sc(30000,1030000,'mas'),            # lo de más ₡1,000,000
 'mas7-ancho':    sc(30000,8918888,'mas'),            # ₡8,888,888
 'mas8':          sc(30000,10030000,'mas'),           # ₡10,000,000
 'mas8-ancho':    sc(30000,88918888,'mas'),           # ₡88,888,888
 'mins7-mas7':    sc(5000000,6000000,'mas'),          # mínimos ₡5,000,000 y lo de más ₡1,000,000
 'mins7-mas8':    sc(5000000,15000000,'mas'),         # mínimos ₡5,000,000 y lo de más ₡10,000,000
 'arriba8':       sc(300000,10000000,'arriba'),       # ₡10,000,000 arriba
 'arriba8-ancho': sc(300000,88888888,'arriba'),
 'arriba9':       sc(300000,100000000,'arriba'),      # el ejemplo del spec
 'arriba9-ancho': sc(300000,888888888,'arriba'),
}
# JS de la prueba: mide con rangos de texto (no con scrollWidth solo) y sabe probar «¿cabría con medio px más?» con su propia definición de «cabe»
JS_MEDIR="""()=>{
 const q=s=>document.querySelector(s),qa=s=>[...document.querySelectorAll(s)];
 const rc=e=>{const r=e.getBoundingClientRect();return{t:r.top,b:r.bottom,l:r.left,r:r.right,w:r.width,h:r.height}};
 const rects=e=>{const g=document.createRange();g.selectNodeContents(e);return [...g.getClientRects()].filter(r=>r.width>0)};
 const lineas=e=>new Set(rects(e).map(r=>Math.round(r.top))).size;
 const dcha=e=>{const rs=rects(e);return rs.length?Math.max(...rs.map(r=>r.right)):null};
 const fs=e=>parseFloat(getComputedStyle(e).fontSize);
 // borde de adentro de la caja (menos relleno y borde)
 const interior=e=>{const b=e.closest('.wz-card'),r=b.getBoundingClientRect(),c=getComputedStyle(b);return r.right-parseFloat(c.paddingRight)-parseFloat(c.borderRightWidth)};
 const wz=q('.wiz');if(!wz)return {step:wiz?wiz.step:null};
 const tops=qa('.wz-top .wz-card').map(c=>{const v=c.querySelector('.wz-v'),last=c.lastElementChild,cs=getComputedStyle(c);return {txt:v.textContent.trim(),fs:fs(v),ln:lineas(v),aire:interior(v)-dcha(v),w:rc(c).w,h:rc(c).h,t:rc(c).t,vt:rc(v).t,hueco:rc(c).b-parseFloat(cs.borderBottomWidth)-parseFloat(cs.paddingBottom)-rc(last).b,lns:[...c.children].map(lineas)}});
 const sum=q('#wSum'),card=sum&&sum.closest('.wz-card');
 const mn=sum&&q('#wSum .brk-row:not(.rc-row) strong'),row=sum&&qa('#wSum .rc-row').find(r=>r.querySelector('[data-action=wiz-more5]'));
 let mas=null;
 if(row){const lb=row.querySelector('span'),bt=row.querySelector('[data-action=wiz-more5]'),st=row.querySelector('strong');
  mas={lbl:lb.textContent.trim(),lblLn:lineas(lb),btnLn:lineas(bt),lblDcha:dcha(lb),btnIzq:rc(bt).l,btnDcha:rc(bt).r,stIzq:rc(st).l,txt:st.textContent.trim(),fs:fs(st),ln:lineas(st),aire:interior(st)-dcha(st),h:rc(row).h,desborda:row.scrollWidth-row.clientWidth};}
 const fila=mn?{txt:mn.textContent.trim(),fs:fs(mn),ln:lineas(mn),aire:interior(mn)-dcha(mn)}:null;
 // «¿cabe con este tamaño?», definición propia: arriba, cada monto en un renglón y dentro del relleno; abajo, con la etiqueta libre de partirse,
 // etiqueta, botón y monto en un renglón cada uno, sin pisarse y sin pasar el relleno de la caja
 const probar=(els,px,medir)=>{const ant=els.map(e=>e.style.fontSize),lb=row?row.querySelector('span'):null,wsAnt=lb?lb.style.whiteSpace:null;
  els.forEach(e=>e.style.fontSize=px+'px');if(lb)lb.style.whiteSpace='normal';let ok;try{ok=medir()}finally{els.forEach((e,i)=>e.style.fontSize=ant[i]);if(lb)lb.style.whiteSpace=wsAnt}return ok};
 const topEls=qa('.wz-top .wz-v');
 const cabeArriba=()=>topEls.every(e=>lineas(e)===1&&dcha(e)<=interior(e)+1e-6);
 const strongs=sum?qa('#wSum .brk-row strong'):[];
 const cabeFila=()=>{if(!row)return true;const lb=row.querySelector('span'),bt=row.querySelector('[data-action=wiz-more5]'),st=row.querySelector('strong');
   return lineas(lb)===1&&lineas(bt)===1&&lineas(st)===1&&row.scrollWidth<=row.clientWidth&&dcha(lb)<=rc(bt).l+.5&&rc(bt).r<=rc(st).l+.5&&strongs.every(e=>dcha(e)<=interior(e)+1e-6)};
 const f0=topEls.length?fs(topEls[0]):null,g0=strongs.length?fs(strongs[0]):null;
 return {step:wiz.step,vw:innerWidth,over:document.documentElement.scrollWidth>document.documentElement.clientWidth,
  tops,fila,mas,cardH:card?rc(card).h:null,
  fsArriba:f0,fsRecibo:strongs.map(fs),
  masQue:{arriba:f0===null?null:probar(topEls,f0+.5,cabeArriba),fila:g0===null?null:probar(strongs,g0+.5,cabeFila)}};
}"""
async def paso5(pg,app,lang,theme,esc):
    bal,mn,bud,_=esc
    errs=[]; h=lambda e:errs.append(str(e)); pg.on('pageerror',h)
    cm=lambda m:errs.append('console: '+m.text) if m.type=='error' else None; pg.on('console',cm)
    await pg.goto(app);await pg.wait_for_timeout(300)
    await pg.evaluate("(s)=>{S=s;save();applyTheme();tab='debts';render()}",{**BASE,'lang':lang,'theme':theme,'debts':deuda(bal,mn),'budget':bud})
    await pg.wait_for_timeout(200)
    await pg.evaluate(JS_PASO5);await pg.evaluate("document.fonts.ready.then(()=>0)");await pg.wait_for_timeout(500)
    r=await pg.evaluate(JS_MEDIR);r['errs']=errs
    pg.remove_listener('pageerror',h);pg.remove_listener('console',cm)
    return r
def digitos(txt): return sum(c.isdigit() for c in txt)
def cabe_viejo(r):   # en el index viejo todo entraba: arriba y abajo en un renglón, dentro de la caja y sin desborde
    m=r['mas']
    return bool(all(t['ln']==1 and t['aire']>=-.3 for t in r['tops']) and m and m['lblLn']==1 and m['btnLn']==1 and m['ln']==1 and m['desborda']<=.5 and m['aire']>=-.3
            and r['fila']['aire']>=-.3 and not r['over'])
async def main():
    fallas=[];n=0;comparados=0;saltados=0;resumen={}
    sol=os.environ.get('SOLO'); nombres=[k for k in ESC if not sol or k==sol]
    assert nombres,('SOLO no existe',sol,list(ESC))
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ['CHROME'])
        for theme in ('light','dark'):
          for w in (390,360,320):
            for lang in ('es','en'):
              ctx=await b.new_context(viewport={'width':w,'height':1180},locale='es-CR',color_scheme=theme,service_workers='block',reduced_motion='reduce')
              pg=await ctx.new_page()
              # referencia: el monto corto de ESTE mismo index (tamaño normal y altura normal de la caja del recibo)
              base=await paso5(pg,APP,lang,theme,ESC['corto-5'])
              viejo={}
              for nombre in nombres:
                esc=ESC[nombre];grp=esc[3];r=await paso5(pg,APP,lang,theme,esc);n+=1;id_=f'{nombre}/{lang}/{theme}/{w}'
                fl=[];f=lambda c,m:fl.append(f'[{c}] {id_}: {m}')
                if r.get('step')!=5:
                    f('c4','no llegó al paso 5 (paso %s)'%r.get('step')); fallas+=fl; print(json.dumps({'id':id_,'fallas':fl},ensure_ascii=False)); continue
                normArr=base['fsArriba'];normRec=base['fsRecibo'][0]
                a,bb=r['tops']
                # ---- c4 · lo que no tiene que romperse
                if r['errs']: f('c4','errores de consola: %s'%r['errs'])
                if r['over']: f('c4','la página se desborda en horizontal')
                if abs(a['w']-bb['w'])>1.1: f('c4','las cajas de arriba de distinto ancho %s vs %s'%(a['w'],bb['w']))
                if abs(a['h']-bb['h'])>.6: f('c4','las cajas de arriba de distinto alto %s vs %s'%(a['h'],bb['h']))
                if abs(a['t']-bb['t'])>.6 or abs(a['vt']-bb['vt'])>.6: f('c4','las cajas de arriba no empiezan a la misma altura')
                if a['hueco']>1.0 or bb['hueco']>1.0: f('c4','hueco debajo del último renglón de arriba %s %s'%(a['hueco'],bb['hueco']))
                if a['lns']!=[1,1,1] or bb['lns']!=[1,1,1]: f('c4','renglones por caja de arriba %s %s'%(a['lns'],bb['lns']))
                # ---- c3 · los dos números de arriba
                if a['fs']!=bb['fs']: f('c3','«%s» y «%s» con distinto tamaño (%s y %s px)'%(a['txt'],bb['txt'],a['fs'],bb['fs']))
                for t in (a,bb):
                    if t['ln']!=1: f('c3','«%s» en %s renglones'%(t['txt'],t['ln']))
                    elif t['aire']<-.3: f('c3','«%s» pisa el relleno de su caja por %.1f px'%(t['txt'],-t['aire']))
                if a['fs']>normArr+1e-6: f('c3','arriba más grande que el normal (%s > %s)'%(a['fs'],normArr))
                if a['fs']<normArr-1e-6 and r['masQue']['arriba']: f('c3','arriba más chico de lo necesario: %s px y con %s px también cabría'%(a['fs'],a['fs']+.5))
                if grp=='corto' and (a['fs']!=normArr or bb['fs']!=normArr): f('c3','un monto corto cambió de tamaño: %s px'%a['fs'])
                # ---- c2 · lo de más y los mínimos
                m=r['mas'];fi=r['fila']
                if not (grp=='arriba' and digitos(m['txt'])>8):
                    if m['lblLn']!=1: f('c2','la etiqueta «%s» en %s renglones'%(m['lbl'],m['lblLn']))
                    if m['btnLn']!=1: f('c2','«Cambiar» en %s renglones'%m['btnLn'])
                    if m['ln']!=1 or fi['ln']!=1: f('c2','monto en más de un renglón (lo de más %s, mínimos %s)'%(m['ln'],fi['ln']))
                    if m['lblDcha']>m['btnIzq']+.5: f('c2','la etiqueta pisa a «Cambiar» por %.1f px'%(m['lblDcha']-m['btnIzq']))
                    if m['btnDcha']>m['stIzq']+.5: f('c2','«Cambiar» pisa al monto por %.1f px'%(m['btnDcha']-m['stIzq']))
                    if m['desborda']>.5: f('c2','la fila se desborda %s px'%m['desborda'])
                    if m['aire']<-.3: f('c2','«%s» pasa el borde de la caja por %.1f px'%(m['txt'],-m['aire']))
                    if fi['aire']<-.3: f('c2','«%s» (mínimos) pasa el borde de la caja por %.1f px'%(fi['txt'],-fi['aire']))
                    if m['fs']!=fi['fs']: f('c2','los dos montos de la caja con distinto tamaño: %s y %s px'%(fi['fs'],m['fs']))
                    if m['fs']<12.5-1e-6: f('c2','tamaño %s px, menos de 12,5'%m['fs'])
                    if m['fs']>normRec+1e-6: f('c2','más grande que el normal (%s > %s)'%(m['fs'],normRec))
                    if abs(r['cardH']-base['cardH'])>1.0: f('c2','la caja del recibo cambió de alto: %s px contra %s con monto corto'%(r['cardH'],base['cardH']))
                    if m['fs']<normRec-1e-6 and r['masQue']['fila']: f('c2','montos del recibo más chicos de lo necesario: %s px y con %s px también cabría'%(m['fs'],m['fs']+.5))
                    if grp=='corto' and (m['fs']!=normRec or fi['fs']!=normRec): f('c2','un monto corto cambió de tamaño: %s px'%m['fs'])
                # ---- c1 · montos cortos contra el index viejo
                if grp=='corto':
                    v=viejo.get(nombre)
                    if v is None:
                        pv=await ctx.new_page(); v=viejo[nombre]=await paso5(pv,OLD,lang,theme,esc); await pv.close()
                    if v.get('step')==5 and cabe_viejo(v):
                        comparados+=1
                        if [t['fs'] for t in r['tops']]!=[t['fs'] for t in v['tops']]: f('c1','tamaño de arriba %s contra %s de la v7.60.2'%([t['fs'] for t in r['tops']],[t['fs'] for t in v['tops']]))
                        if r['fsRecibo']!=v['fsRecibo']: f('c1','tamaño del recibo %s contra %s de la v7.60.2'%(r['fsRecibo'],v['fsRecibo']))
                        if abs(r['mas']['h']-v['mas']['h'])>.6 or abs(r['cardH']-v['cardH'])>.6: f('c1','alto de la fila/caja %s/%s contra %s/%s de la v7.60.2'%(r['mas']['h'],r['cardH'],v['mas']['h'],v['cardH']))
                        if abs(a['h']-v['tops'][0]['h'])>.6: f('c1','alto de las cajas de arriba %s contra %s'%(a['h'],v['tops'][0]['h']))
                    else: saltados+=1
                fallas+=fl
                for x in fl:
                    k=x[1:3]; resumen[k]=resumen.get(k,0)+1
                print(json.dumps({'id':id_,'arriba':[t['txt'] for t in r['tops']],'fsArriba':a['fs'],'aireArriba':[round(a['aire'],1),round(bb['aire'],1)],'lodemas':m['txt'],'mins':fi['txt'],
                  'fsRecibo':r['fsRecibo'],'lblLn':m['lblLn'],'aireMas':round(m['aire'],1),'desborda':m['desborda'],'cardH':r['cardH'],'normal':[normArr,normRec],'fallas':fl},ensure_ascii=False))
              await ctx.close()
        await b.close()
    shutil.rmtree(_tmp,ignore_errors=True)
    letra=os.environ.get('FONTCONFIG_FILE','(la del contenedor)')
    print('RESUMEN',json.dumps({'corridas':n,'fallas':len(fallas),'por_caso':resumen,'c1_comparados_con_la_v7.60.2':comparados,'c1_saltados_porque_en_la_vieja_no_cabia':saltados,'APP':APP.split('/')[-3:],'letra':letra},ensure_ascii=False))
    if not sol: assert comparados>0 and comparados>=saltados,('c1 casi no comparó nada',comparados,saltados)
    assert not fallas,'\n'.join(fallas[:40])+('\n… y %d más'%(len(fallas)-40) if len(fallas)>40 else '')
    print('OK v761monto',n,'corridas')
asyncio.run(main())
