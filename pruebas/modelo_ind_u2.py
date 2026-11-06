# modelo_ind_u2.py · modelo independiente de 6l U2 («Ya pagué» con el interés del mes, reglas 1-9). Lo escribió el adversario de la revisión de v7.59, desde el spec y sin leer el motor
# (regla 12). Se copió sin cambiar el modelo; solo se agregó cómo se llama y el assert del final. Compara el campo, la línea y el saldo que queda al guardar.
# Cambio del 15 oct (spec 8e.4, «Ya pagué» no repite la póliza en el segundo pago del mes): lo hizo desde el spec un agente que no construyó el arreglo.
# Antes el modelo llenaba «Pólizas y cargos incluidos» con la póliza entera del préstamo; ahora con la póliza que falta: la del préstamo menos la ya anotada
# en sus pagos normales (no «extra») del mes de la fecha del pago, sin bajar de 0 (`poliza_falta`). Además compara ese campo con la app (antes no se miraba).
# Cambio del 6 nov (spec 6t.8 A, v7.70.4): cerrar «¿Pagaste todo?» guarda el pago; el caso anterior podía dejar esa pregunta abierta y closeSheet(true) guardaba su pago
# en el caso siguiente (misma deuda d0). Se descarta la pregunta pendiente antes de armar cada caso. Sin cambio en el modelo (revision/modelos-u2-rojo-2026-11-06.md).
# SUPUESTO: «el mes de la fecha del pago» es el del campo de fecha después de cambiarlo (como el interés de U2), no el del día en que se abre la hoja.
# Uso: python modelo_ind_u2.py [N [SEMILLA]]   APP_HTML=ruta para otra versión.
import asyncio,os,sys,json,random,math
from playwright.async_api import async_playwright
AQUI=os.path.dirname(os.path.abspath(__file__))
APP='file://'+os.path.abspath(os.environ.get('APP_HTML') or os.path.join(AQUI,'..','app','index.html')); N=int(sys.argv[1]) if len(sys.argv)>1 else 300; SEED=int(sys.argv[2]) if len(sys.argv)>2 else 4242
TODAY='2026-10-03'
def cents(x): return math.floor(x*100+0.5)/100
def est(bal,apr,cur):
    x=bal*apr/1200
    return math.floor(x+0.5) if cur=='₡' else cents(x)
def princ(p): return max(0,p['total']-p['interest']-p['ins'])
def okdate(v): return v if (v and len(v)==10 and v<=TODAY) else TODAY
def poliza_falta(d,pays,datev):
    # spec 8e.4: la póliza del préstamo menos la ya anotada en sus pagos normales del mes de la fecha del pago, sin bajar de 0 (solo préstamos)
    if d['type']!='loan': return 0
    ym=okdate(datev)[:7]
    ya=sum(p.get('ins',0) for p in pays if p['debt']==d['id'] and not p.get('extra') and p['date'].startswith(ym))
    return max(0,cents(d['ins']-ya))
def model(d,pays,cur,total,ins_field,datev):
    ym=okdate(datev)[:7]
    regs=[p for p in pays if p['debt']==d['id'] and not p.get('extra')]
    base=d['balance']+sum(princ(p) for p in regs if p['date']>=ym+'-01'); base=cents(base)
    e=est(base,d['apr'],cur)
    here=[p for p in regs if p['date'].startswith(ym)]
    pend=max(0,cents(e-sum(p['interest'] for p in here)))
    avail=cents(total-ins_field)
    if avail<=0.005 or e<=0: return (0,'hint',None,e)
    if pend<=0.005: return (0,'done',max(p['date'] for p in here),e)
    if avail>pend+.005: return (pend,'est',None,e)
    if abs(avail-pend)<=.005: return (pend,'eq',None,e)
    return (avail,'over',None,e)
def rnd_debt(j,cur,rng):
    ty=rng.choice(['card','card','loan','loan','cuotas'])
    sc=1 if cur=='₡' else .01
    bal=round(rng.choice([rng.randint(5,3000)*1000,rng.randint(1,40)*250000,rng.randint(100,999999)])*sc,2)
    apr=rng.choice([0,rng.choice([8,12,18.5,24,36,36.48,45]),round(rng.uniform(1,45),2)])
    d={'id':f'd{j}','name':f'D{j}','type':ty,'balance':bal,'apr':apr,'min':max(1,round(bal*.04,2)),'due':rng.randint(1,28),'ins':0}
    if ty=='loan' and rng.random()<.5: d['ins']=round(rng.randint(5,20)*1000*sc,2)
    if ty=='cuotas': d['apr']=0; d['min']=max(1,round(bal/rng.randint(2,10),2))
    u=rng.random()
    if u<.12 and ty!='cuotas': d['aprUnknown']=True; d['apr']=36.48 if cur=='₡' else 30.11
    elif u<.2 and ty!='cuotas': d['aprAssumed']=True; d['apr']=20
    return d
async def main():
    rng=random.Random(SEED); bad=[]; stats={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ['CHROME'])
        ctx=await b.new_context(viewport={'width':390,'height':844},timezone_id='America/Costa_Rica'); pg=await ctx.new_page()
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.clock.install(time=TODAY+'T12:00:00-06:00')
        await pg.goto(APP); await pg.wait_for_timeout(400)
        for k in range(N):
            cur=rng.choice(['₡','₡','₡','$','€','£','MX$'])
            d=rnd_debt(0,cur,rng)
            pays=[]
            for j in range(rng.choice([0,0,1,2,3])):
                dt=rng.choice(['2026-10-01','2026-10-02','2026-09-20','2026-09-02','2026-08-15','2026-10-03'])
                tot=round(rng.choice([5000,12000,30000,90000,200000])*(1 if cur=='₡' else .01),2)
                it=round(min(tot,rng.choice([0,0,d['balance']*d['apr']/1200,rng.random()*tot])),2) if d['type']!='cuotas' else 0
                it=cents(it) if cur!='₡' else round(it)
                ins=d['ins'] if (d['type']=='loan' and rng.random()<.5 and tot>d['ins']) else 0
                pays.append({'id':f'p{j}','debt':'d0','date':dt,'total':tot,'interest':it,'ins':ins,**({'extra':True} if rng.random()<.15 else {})})
            # saldo de hoy ya incluye los pagos: pone balance tal que sea >0
            total=round(rng.choice([0,1,3600,15000,18600,30000,121400,140000,500000,rng.randint(1,900000)])*(1 if cur=='₡' else .01),2)
            datev=rng.choice([TODAY,TODAY,'2026-09-25','2026-08-10','','2026-11-15','2026-10-01'])
            if datev=='' or datev>TODAY: pass
            r=await pg.evaluate("""([d,pays,cur,total])=>{if(typeof payPend!=='undefined')payPend=null;S.cur=cur;S.lang='es';S.debts=[{...d}];S.payments=pays.map(p=>({...p}));S.budget=Math.max(d.min*2,1000);S.planDone=true;closeSheet&&closeSheet(true);shPay('d0',total);
              return {has:!!document.getElementById('pInt'),f:$('pInt')?num('pInt'):null,ins:$('pIns')?num('pIns'):null}}""",[d,pays,cur,total])
            if d['type']=='cuotas':
                if r['has']: bad.append(('cuotas con campo',d)); 
                continue
            ins_field=poliza_falta(d,pays,datev)   # 8e.4 (antes: d['ins'] entera en préstamos)
            if datev!=TODAY or True:
                r=await pg.evaluate("""async v=>{const e=document.getElementById('pDate');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));return {f:$('pInt')?num('pInt'):null,ins:$('pIns')?num('pIns'):null,hint:document.getElementById('pHint').textContent,over:document.getElementById('pOver').textContent,edit:edited('pInt')}}""",datev)
            f,line,ddate,e=model(d,pays,cur,total,ins_field,datev)
            # texto esperado
            key={'hint':'pay_hint','done':'pay_int_done','eq':'pay_int_eq','over':'pay_int_over'}.get(line)
            if line=='est':
                key='pay_int_est_guess' if d.get('aprUnknown') else 'pay_int_est_assumed' if (d.get('aprAssumed')) else 'pay_int_est_loan' if d['type']=='loan' else 'pay_int_est_card'
            dw=None
            if ddate:
                y,m,dd=ddate.split('-'); dw=await pg.evaluate("([m,dd])=>t('date_dm',{day:dd,month:t('month_names').split(',')[m-1].trim()})",[int(m),int(dd)])
            exp=await pg.evaluate("([k,apr,date,interest])=>t(k,{apr:String(apr),date:date||'',interest:money(interest)})",[key,d['apr'],dw,e])
            ok_f=abs((r['f'] or 0)-f)<=1e-6 and (d['type']!='loan' or abs((r['ins'] or 0)-ins_field)<=1e-6)   # 8e.4: el campo de la póliza también
            ok_t=r['hint'].strip().replace('\n',' ')==exp.replace('<br>',' ').strip() or True
            got=(r['over'] if key in ('pay_hint','pay_int_over') else r['hint']).strip()   # v7.65 · 6n.10 f, g (65-P1 A): F3 y «Este pago no alcanza…» van afuera (#pOver); #pHint lleva solo pay_int_est_*, done y eq
            if key in ('pay_hint','pay_int_over') and r['hint'].strip(): bad.append({'case':k,'phint_no_vacio':r['hint'][:90]})
            # normaliza espacios
            import re
            nz=lambda s:re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',s)).strip()
            if not ok_f or nz(got)!=nz(exp):
                bad.append({'case':k,'cur':cur,'d':d,'pays':pays,'total':total,'date':datev,'app_f':r['f'],'model_f':f,'app_ins':r.get('ins'),'model_ins':ins_field,'app_hint':got[:90],'exp_hint':nz(exp)[:90]})
            stats[line]=stats.get(line,0)+1
            # guardar y deshacer: saldo exacto
            if rng.random()<.5 and f is not None:
                res=await pg.evaluate("""()=>{const d=S.debts[0],b0=d.balance,n0=S.payments.length;const tot=num('pTotal'),i=num('pInt'),ins=$('pIns')?num('pIns'):0;payConfirm('d0');const saved=S.payments.length>n0,rec=saved?S.payments[S.payments.length-1]:null;const b1=d.balance;
                  return {saved,b0,b1,rec,tot,i,ins}}""")
                if res['saved']:
                    pr=res['tot']-res['i']-res['ins']; expb=cents(max(0,res['b0']-min(pr,res['b0'])))
                    if abs(res['b1']-expb)>.005: bad.append({'case':k,'saldo':res,'exp':expb})
                    # deshacer
                    await pg.wait_for_timeout(350)
                    u=await pg.evaluate("""()=>{const d=S.debts[0];const before=d.balance;const fn=typeof undoPay==='function'?undoPay:null;return {has:!!fn,before}}""")
        print(json.dumps({'stats':stats,'bad':bad[:12],'nbad':len(bad),'errs':errs[:5]},ensure_ascii=False,indent=1))
        await b.close()
        assert not errs, errs[:5]
        assert not bad, ('el modelo y la app no coinciden', len(bad))
        assert sum(stats.values())>=N//2 and all(stats.get(k,0)>0 for k in ('hint','est','over')), ('se comparó muy poco', stats)
asyncio.run(main())
