"""Area 2 · el invariante de 6ad.2: prender o apagar el PRO no cambia «Lo que te queda», «Por día», Hoy, «Tu mes» ni la quincena.
Estados que las pruebas de la v7.87 no prueban: S.pro roto o viejo (falta, null, texto, arreglo, campos que faltan, montos negativos o de texto,
1e999 = Infinity en el JSON, llaves que sobran), grupos que suman más que el salario, PRO prendido y apagado varias veces, prender y recargar.
Por estado: (A) recarga con el estado crudo en localStorage, lee; abre las 4 pestañas y mira si cambió lo guardado; (B) pfToggle, lee; (C) pfToggle, lee;
(D) pfToggle, lee y recarga, lee. Todo tiene que dar igual. Además: sin NaN/undefined/Infinity/null en pantalla y sin errores de consola.
Uso: CHROME=... python3 pro_azar.py <carpeta-app>  (N=, SEED=) -> pro_azar.log / pro_azar.json"""
import asyncio, copy, datetime, json, os, random, re, sys
W=os.path.dirname(os.path.abspath(__file__))
P='<trabajo>/k29/wt/pruebas'
sys.path.insert(0, os.path.join(P,'v787'))
import _g787 as G   # noqa: E402  (trae _v780 y _comun; _comun sirve la carpeta de sys.argv[1])
from _v780 import hacer_nueva, leer, leer_hoy, diccionario, esperar, async_playwright, CHROME, BASE, APP, KEY_POR_DEFECTO, cerrar_recorrido  # noqa: E402
N=int(os.environ.get('N','70')); SEED=int(os.environ.get('SEED','30'))
INF='1.2345e+300'
def corromper(rng,e,i):
    """Devuelve (nombre, estado) con S.pro estropeado de una de muchas formas."""
    if not isinstance(e.get('pro'),dict): e['pro']={'on':rng.random()<.5,'g':[],'q':{'on':False,'a':0}}   # v2: siempre hay S.pro antes de estropearlo
    pro=e['pro']
    inc=e['salary']; ess=e['essentials']
    V=[
     ('sin_pro',lambda: e.pop('pro',None)),
     ('pro_null',lambda: e.__setitem__('pro',None)),
     ('pro_texto',lambda: e.__setitem__('pro','PRO')),
     ('pro_arreglo',lambda: e.__setitem__('pro',[pro])),
     ('pro_numero',lambda: e.__setitem__('pro',1)),
     ('pro_vacio',lambda: e.__setitem__('pro',{})),
     ('on_texto',lambda: pro.__setitem__('on','true')),
     ('on_1',lambda: pro.__setitem__('on',1)),
     ('g_texto',lambda: pro.__setitem__('g','x')),
     ('g_null',lambda: pro.__setitem__('g',None)),
     ('g_objeto',lambda: pro.__setitem__('g',{'a':1})),
     ('g_rotos',lambda: pro.__setitem__('g',(pro.get('g') or [])+[
         {'id':'n1','d':e['_hoy'],'a':-5000,'k':'otros','m':'','src':'mano'},
         {'id':'n2','d':e['_hoy'],'a':'5000','k':'otros','m':'','src':'mano'},
         {'id':'n3','d':e['_hoy'],'a':1.5,'k':'comida','m':'','src':'mano'},
         {'id':'n4','d':e['_hoy'],'a':0,'k':'otros','m':'','src':'mano'},
         {'id':'n5','d':'2026-13-45','a':7000,'k':'otros','m':'','src':'mano'},
         {'id':'n6','d':None,'a':7000,'k':'otros','m':'','src':'mano'},
         {'id':'n7','d':e['_hoy'],'a':7000,'k':'zzz','m':'','src':'mano'},
         {'id':'n8','d':e['_hoy'],'a':7000,'k':'otros','m':'','src':'otro'},
         {'d':e['_hoy'],'a':7000,'k':'otros','m':'','src':'mano'},
         {'id':'n10','d':e['_hoy'],'a':float(INF),'k':'otros','m':'','src':'mano'},
         {'id':'n11','d':e['_hoy'],'a':'NaN','k':'otros','m':'','src':'mano'},
         {'id':'n12','d':e['_hoy'],'a':7000,'k':'otros','m':12,'src':'mano'},
         None, 'x', 5])),
     ('g_viejos',lambda: pro.__setitem__('g',(pro.get('g') or [])+[{'id':'v1','d':e['_hoy'],'a':4000,'k':'com','g':'b','m':'','src':'mano'},{'id':'v2','d':e['_hoy'],'a':3000,'k':'','g':'q','m':'','src':'mano'},{'id':'v3','d':e['_hoy'],'a':2000,'k':'rec','g':'b','m':'','src':'pegado'}])),
     ('grp_negativo',lambda: pro.__setitem__('grp',[{'id':x,'n':'','a':(-1000 if j==0 else 0),'c':'verde'} for j,x in enumerate(G.IDS)])),
     ('grp_texto',lambda: pro.__setitem__('grp',[{'id':x,'n':'','a':str(ess//5),'c':'verde'} for x in G.IDS])),
     ('grp_4',lambda: pro.__setitem__('grp',[{'id':x,'n':'','a':ess//4,'c':'verde'} for x in G.IDS[:4]])),
     ('grp_dup',lambda: pro.__setitem__('grp',[{'id':'casa','n':'','a':ess//5,'c':'verde'} for x in G.IDS])),
     ('grp_inf',lambda: pro.__setitem__('grp',[{'id':x,'n':'','a':(float(INF) if j==0 else 0),'c':'verde'} for j,x in enumerate(G.IDS)])),
     ('grp_llaves',lambda: pro.__setitem__('grp',[{'id':x,'n':'','a':(ess-4*(ess//5) if j==0 else ess//5),'c':'verde','zzz':1,'emoji':'🍔'} for j,x in enumerate(G.IDS)])),
     ('grp_null',lambda: pro.__setitem__('grp',None)),
     ('grp_objeto',lambda: pro.__setitem__('grp',{'casa':1})),
     ('grp_mas_que_salario',lambda: (e.__setitem__('essentials',inc+500000), pro.__setitem__('grp',[{'id':x,'n':'','a':((inc+500000)-4*((inc+500000)//5) if j==0 else (inc+500000)//5),'c':'verde'} for j,x in enumerate(G.IDS)]))),
     ('grp_ess_decimal',lambda: (e.__setitem__('essentials',ess+0.4), pro.__setitem__('grp',[{'id':x,'n':'','a':(ess-4*(ess//5) if j==0 else ess//5),'c':'verde'} for j,x in enumerate(G.IDS)]))),
     ('q_null',lambda: pro.__setitem__('q',None)),
     ('q_texto',lambda: pro.__setitem__('q','x')),
     ('q_a_texto',lambda: pro.__setitem__('q',{'on':True,'a':str(inc//2)})),
     ('q_a_negativo',lambda: pro.__setitem__('q',{'on':True,'a':-5})),
     ('q_a_04',lambda: pro.__setitem__('q',{'on':True,'a':0.4})),
     ('q_a_inf',lambda: pro.__setitem__('q',{'on':True,'a':float(INF)})),
     ('q_a_igual_inc',lambda: pro.__setitem__('q',{'on':True,'a':inc})),
     ('q_a_inc_menos_04',lambda: pro.__setitem__('q',{'on':True,'a':inc-0.4})),
     ('q_on_texto',lambda: pro.__setitem__('q',{'on':'true','a':inc//2})),
     ('q_a_nan',lambda: pro.__setitem__('q',{'on':True,'a':'NaN'})),
     ('llaves_de_mas',lambda: pro.update({'zzz':1,'week':{'on':True},'grp2':[1,2],'__x':None})),
    ]
    nm,f=V[i%len(V)]
    if 'pro' in e and isinstance(e.get('pro'),dict): e['pro']=pro
    f()
    return nm,e
LEE_EXTRA="""()=>{const o={};try{o.left=leftNow();o.free=freeCash();const b=bgState();o.G=b.G;o.ok=b.ok;o.on=b.on;o.card=b.card;const q=proQuin();o.q=q?[q.q1p,q.q2p,q.move,q.short]:null;}catch(err){o.err=String(err)}
 const t=(document.getElementById('view')||{}).innerText||'';o.malos=(t.match(/NaN|undefined|Infinity|\\bnull\\b|\\[object/g)||[]);return o}"""
def clave(rd,hoy_rd,ex):
    q=rd.get('quin')
    return {'queda':(rd.get('queda') or {}).get('big'),'pordia':(rd.get('pordia') or {}).get('num'),'hoy':(hoy_rd or {}).get('num'),
            'mes_tot':((rd.get('mes') or {}).get('tot') or {}).get('monto'),'bgMore':((rd.get('mes') or {}).get('bgMore') or {}).get('monto'),
            'q1':q and q['q1'],'q2':q and q['q2'],'frase':q and q['fraseTexto'],'left':ex.get('left'),'G':ex.get('G'),'qp':ex.get('q')}
async def poner_raw(pg,raw):
    await pg.goto(BASE+'/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[KEY_POR_DEFECTO,raw])
    await pg.goto(APP); await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}"); await esperar(pg,400); await cerrar_recorrido(pg)
async def leer_todo(pg,D,lang):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){};tab='savings';render(true)}"); await esperar(pg,120)
    rd=await leer(pg,D,lang); ex=await pg.evaluate(LEE_EXTRA); hoy=await leer_hoy(pg)
    ex2=await pg.evaluate(LEE_EXTRA)
    return clave(rd,hoy,ex), ex['malos']+ex2['malos']+([ex['err']] if 'err' in ex else [])
async def toggle(pg):
    await pg.evaluate("()=>{pfToggle()}"); await esperar(pg,260)
    return await pg.evaluate("()=>{const s=document.getElementById('sheet');const o=!!s&&s.classList.contains('open');return o}")
LS="([k])=>localStorage.getItem(k)"
async def main():
    rng=random.Random(SEED)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); nueva=hacer_nueva(b)
        ctx,pg,errs=await nueva(est=G.est_base())
        D=await diccionario(pg)
        R={'estados':0,'pares':0,'distintos':0,'malos_en_pantalla':0,'errores_consola':0,'cambio_al_abrir':0,'cambio_al_prender':0,'casos':{},'ejemplos':[]}
        for i in range(N):
            e,reloj,hoy=G.estado_azar87(rng,i)
            if rng.random()<.3: e['payday']=rng.choice([29,30,31])
            if rng.random()<.25:
                hoy=rng.choice([datetime.date(2027,2,28),datetime.date(2028,2,29),datetime.date(2027,2,15),datetime.date(2027,2,16),datetime.date(2027,3,1),datetime.date(2026,10,31),datetime.date(2026,10,16)])
                reloj=f'{hoy.isoformat()}T10:00:00-06:00'
                # mover los gastos al período nuevo
                if isinstance(e.get('pro'),dict):
                    for x in e['pro'].get('g',[]): x['d']=(hoy-datetime.timedelta(days=rng.randint(0,40))).isoformat()
            e['_hoy']=hoy.isoformat()
            nm,e=corromper(rng,e,i+int(os.environ.get('DESDE','0'))) if i<N*float(os.environ.get('FRAC','0.75')) else ('valido',e)
            e.pop('_hoy',None)
            raw=json.dumps(e,ensure_ascii=False).replace(INF,'1e999')
            await pg.clock.set_fixed_time(reloj)
            errs.clear()
            await poner_raw(pg,raw)
            lang=e.get('lang','es')
            r0,m0=await leer_todo(pg,D,lang)
            ls0=await pg.evaluate(LS,[KEY_POR_DEFECTO])
            for tb in ('today','debts','savings','progress'):
                await pg.evaluate("(t)=>{tab=t;render(true)}",tb); await esperar(pg,120)
            ls1=await pg.evaluate(LS,[KEY_POR_DEFECTO])
            vals=[('A_cargado',r0,m0)]
            sh1=await toggle(pg); r1,m1=await leer_todo(pg,D,lang); vals.append(('B_toggle1',r1,m1))
            ls2=await pg.evaluate(LS,[KEY_POR_DEFECTO])
            sh2=await toggle(pg); r2,m2=await leer_todo(pg,D,lang); vals.append(('C_toggle2',r2,m2))
            sh3=await toggle(pg); r3,m3=await leer_todo(pg,D,lang); vals.append(('D_toggle3',r3,m3))
            await pg.reload(); await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}"); await esperar(pg,400); await cerrar_recorrido(pg)
            r4,m4=await leer_todo(pg,D,lang); vals.append(('E_recargado',r4,m4))
            R['estados']+=1; R['casos'][nm]=R['casos'].get(nm,0)+1
            dif=[]
            for et,r,_ in vals[1:]:
                R['pares']+=1
                d={k:(r0[k],r[k]) for k in r0 if r0[k]!=r[k]}
                if d: R['distintos']+=1; dif.append((et,d))
            malos=[(et,mm) for et,_,mm in vals if mm]
            if malos: R['malos_en_pantalla']+=1
            if errs: R['errores_consola']+=1
            abrir=None
            if ls0!=ls1:
                R['cambio_al_abrir']+=1
                a,bb=json.loads(ls0),json.loads(ls1); abrir=sorted(k for k in set(a)|set(bb) if a.get(k)!=bb.get(k))
            s1=json.loads(ls1); s2=json.loads(ls2)
            prender=sorted(k for k in set(s1)|set(s2) if s1.get(k)!=s2.get(k) and k!='pro')
            pd=None
            if isinstance(s1.get('pro'),dict) and isinstance(s2.get('pro'),dict):
                pd=sorted(k for k in set(s1['pro'])|set(s2['pro']) if s1['pro'].get(k)!=s2['pro'].get(k) and k!='on')
            elif s1.get('pro')!=s2.get('pro'): pd=['pro: '+json.dumps(s1.get('pro'))[:80]+' -> '+json.dumps(s2.get('pro'))[:120]]
            if prender or pd: R['cambio_al_prender']+=1
            linea={'i':i,'caso':nm,'reloj':reloj[:10],'payday':e.get('payday'),'on0':(e.get('pro') or {}).get('on') if isinstance(e.get('pro'),dict) else None,'r0':r0,'dif':dif,'malos':malos,'errs':errs[:3],'cambio_al_abrir':abrir,'al_prender_S':prender,'al_prender_pro':pd,'hojas':[sh1,sh2,sh3]}
            print(json.dumps(linea,ensure_ascii=False)[:900]); sys.stdout.flush()
            if (dif or malos or errs or abrir or prender or pd) and len(R['ejemplos'])<40: R['ejemplos'].append({**linea,'estado':raw[:3000]})
        await ctx.close(); await b.close()
    json.dump(R,open(os.path.join(W,'pro_azar.json'),'w'),ensure_ascii=False,indent=1)
    print('RESUMEN',json.dumps({k:v for k,v in R.items() if k!='ejemplos'},ensure_ascii=False))
if __name__=="__main__": asyncio.run(main())
