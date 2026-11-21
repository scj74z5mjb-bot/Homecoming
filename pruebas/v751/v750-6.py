import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · V750-6 (rc-05 de la verificación de v7.50; a3 y a14 incompletos): lo que llega de afuera se normaliza.
# El mes de un gasto del año queda redondeado entre 1 y 12; el día de pago y el día de cada deuda, entre 1 y 31.
# Caminos: Restaurar un .json, el otro teléfono (okShared → applyShared, conectar con código y recibir un cambio)
# y lo que una versión vieja dejó guardado (v7.49 guardaba payday 15.5) al recargar.
# Con v7.50: «Marchamo undefined ₡210,000», «Se paga en undefined: faltan 5.5 meses.» y Hoy dice 15 con el calendario en 16.
# Control: los datos buenos (ejemplo y los 6 escenarios) quedan idénticos por los tres caminos; desde v7.114 (spec 6bp.1 regla 5) al abrir se les agrega `color` y nada más;
# con la I2 (spec 6bp.4 reglas 1, 4 y 5) ese `color` es un entero de 0 a 11 y, con 12 deudas o menos, ninguno se repite. Un color 11 entra igual por los tres caminos; un 12 se borra y se repone.
# Usa assert, reloj fijo (2026-09-30 10:00, Costa Rica). SOLO=archivo|otro|recargar|conectar|control corre uno.
import asyncio,json,tempfile,subprocess,random
from playwright.async_api import async_playwright
SOLO=_os.environ.get('SOLO')
RAIZ=_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..'))
RELOJ='2026-09-30T10:00:00-06:00'

# lo que se ve de la deuda d1, del gasto y.y1 y del día de pago, y si cuadra con el calendario
MIRAR=r"""()=>{closeSheet(true);const out={};const y=S.yearly.find(x=>x.id==='y1'),d=S.debts.find(x=>x.id==='d1');
  tab='savings';render();out.tuPlata_undefined=/undefined|NaN/.test($('view').innerText);
  shYrList();const row=document.querySelector('#sheet [data-action=yearly-view][data-id=y1]');out.fila=row?row.innerText.replace(/\s+/g,' ').trim():null;out.lista_undefined=/undefined|NaN/.test($('sheet').innerText);closeSheet(true); /* v7.82 · spec 6w.7: las filas, en su pantalla */
  shYearlyView('y1');const sh=$('sheet').innerText;out.hoja=(sh.match(/Se paga[^\n]*|faltan[^\n]*/)||[''])[0];out.hoja_undefined=/undefined|NaN/.test(sh);out.hoja_meses_con_decimales=/\d[.,]\d+ meses/.test(sh);closeSheet(true);
  const ics=remindersICS()||'';out.ics_pago=(ics.match(/DTSTART:(\d{8})T080000/)||[])[1];
  const m=ics.match(/UID:homecoming-d1@homecoming\.app\r?\nDTSTAMP:[^\r\n]*\r?\nDTSTART:(\d{4})(\d\d)(\d\d)T090000/);out.ics_d1=m?+m[3]:null;out.ics_d1_largo_mes=m?new Date(+m[1],+m[2],0).getDate():null;
  /* el calendario empieza en el próximo día de pago contando hoy; Hoy dice el siguiente. Si te pagan hoy, se compara con hoy */
  const pd=paydays(),ref=pd.last.toDateString()===today().toDateString()?pd.last:pd.next;
  out.hoy_pago=ref.getFullYear()+String(ref.getMonth()+1).padStart(2,'0')+String(ref.getDate()).padStart(2,'0');out.hoy_dice=pd.next.getDate();out.mes=y&&y.month;out.payday=S.payday;out.due=d&&d.due;out.esperado_mes=y&&monthName(y.month-1);
  try{const g=JSON.parse(localStorage.getItem(KEY));out.guardado={payday:g.payday,due:(g.debts.find(x=>x.id==='d1')||{}).due,mes:(g.yearly.find(x=>x.id==='y1')||{}).month};}catch(e){out.guardado='err '+e;}
  tab='today';render();return out;}"""

# mes, payday y due raros, y lo que tiene que quedar
CASOS=[
  ('mes_13',   "d.yearly[0].month=13",   {'mes':12}),
  ('mes_0',    "d.yearly[0].month=0",    {'mes':1}),
  ('mes_2_5',  "d.yearly[0].month=2.5",  {'mes':3}),
  ('mes_neg',  "d.yearly[0].month=-4",   {'mes':1}),
  ('payday_15_5',"d.payday=15.5",        {'payday':16}),
  ('payday_0', "d.payday=0",             {'payday':1}),
  ('payday_99',"d.payday=99",            {'payday':31}),
  ('due_8_5',  "d.debts[0].due=8.5",     {'due':9}),
  ('due_0',    "d.debts[0].due=0",       {'due':1}),
  ('due_1e9',  "d.debts[0].due=1e9",     {'due':31}),
]

def revisar(k,r,esp):
  """Lo mismo para los cuatro caminos: el valor queda acotado y entero, en S y guardado, y todo lo que se ve cuadra."""
  for c,v in esp.items():
    assert r[c]==v,(k,c,r)
    assert r['guardado'][c]==v,(k,'guardado',c,r)
  assert isinstance(r['mes'],int) and 1<=r['mes']<=12,(k,r)
  assert isinstance(r['payday'],int) and 1<=r['payday']<=31,(k,r)
  assert isinstance(r['due'],int) and 1<=r['due']<=31,(k,r)
  assert not r['tuPlata_undefined'] and not r.get('lista_undefined') and not r['hoja_undefined'] and not r['hoja_meses_con_decimales'],(k,r)
  assert r['fila'] and r['esperado_mes'] and r['esperado_mes'] in r['fila'],(k,r)
  assert r['hoy_pago']==r['ics_pago'],(k,'Hoy y el calendario',r)
  if r['payday']<=28: assert r['hoy_dice']==r['payday'],(k,'Hoy dice otro día',r)
  assert r['ics_d1']==min(r['due'],r['ics_d1_largo_mes']),(k,'calendario de la deuda',r)

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,init=None):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,locale='es-CR',timezone_id='America/Costa_Rica')
      if init: await ctx.add_init_script(init)
      pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=RELOJ)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def ejemplo(pg):
      await pg.evaluate("loadDemo('base');delete S.demo;delete S.demoSig;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};save(true);render()"); await pg.wait_for_timeout(250)
    def quiero(k): return not SOLO or SOLO==k
    allerr=[]

    # 1) Restaurar un .json con el mes, el día de pago o el día de la deuda fuera de rango (restoreFromFile)
    if quiero('archivo'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      base=await pg.evaluate("JSON.stringify(S)")
      R['archivo']={}
      for k,js,esp in CASOS:
        await pg.evaluate("b=>{closeSheet(true);S=JSON.parse(b);save(true);render()}",base); await pg.wait_for_timeout(150)
        d=await pg.evaluate("(()=>{const d=JSON.parse(JSON.stringify(S));"+js+";return d;})()")
        f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False); json.dump(d,f); f.close()
        await pg.evaluate("shSettings()"); await pg.wait_for_timeout(300)
        await pg.set_input_files('#restoreFile',f.name); await pg.wait_for_timeout(400)
        assert await pg.is_visible('#confirmYes'),(k,'el archivo no se ofreció para restaurar')
        await pg.click('#confirmYes'); await pg.wait_for_timeout(450)
        _os.unlink(f.name)
        r=await pg.evaluate(MIRAR); R['archivo'][k]=r; revisar('archivo '+k,r,esp)
      allerr+=errs; await ctx.close()

    # 2) Del otro teléfono, directo: okShared lo acepta y applyShared lo aplica (lo mismo que hacen syncNow y syncJoin)
    if quiero('otro'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      base=await pg.evaluate("JSON.stringify(S)")
      R['otro']={}
      for k,js,esp in CASOS:
        await pg.evaluate("b=>{closeSheet(true);S=JSON.parse(b);save(true);render()}",base); await pg.wait_for_timeout(120)
        ok=await pg.evaluate("(()=>{const d=shared();"+js+";const ok=okShared(d);if(ok){applyShared(d);save(true);render();}return ok;})()")
        assert ok,(k,'okShared lo rechazó: se normaliza, no se rechaza (plan a3)')
        r=await pg.evaluate(MIRAR); R['otro'][k]=r; revisar('otro '+k,r,esp)
      allerr+=errs; await ctx.close()

    # 3) Lo que una versión vieja dejó guardado (v7.49 guardaba payday 15.5) y se recarga: load()
    if quiero('recargar'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      base=await pg.evaluate("JSON.stringify(S)")
      R['recargar']={}
      for k,js,esp in CASOS+[('los_tres',"d.payday=15.5;d.debts[0].due=8.5;d.yearly[0].month=13",{'payday':16,'due':9,'mes':12})]:
        await pg.evaluate("([b,js])=>{const d=JSON.parse(b);(new Function('d',js))(d);localStorage.setItem(KEY,JSON.stringify(d));}",[base,js])
        await pg.reload(); await pg.wait_for_timeout(450)
        r=await pg.evaluate(MIRAR)
        # load() no guarda: lo guardado sigue como estaba hasta el próximo cambio; lo que se ve y se usa ya está normalizado
        g=r.pop('guardado'); r['guardado']={kk:r[kk] for kk in ('mes','payday','due')}
        R['recargar'][k]=dict(r,guardado_antes=g); revisar('recargar '+k,r,esp)
        # y al volver a guardar queda normalizado
        r2=await pg.evaluate("save(true);(()=>{const g=JSON.parse(localStorage.getItem(KEY));return {payday:g.payday,due:g.debts[0].due,mes:g.yearly[0].month};})()")
        for c,v in esp.items(): assert r2[c]==v,(k,'guardado después de save',r2)
      allerr+=errs; await ctx.close()

    # 4) Respaldo real con servidor local. El teléfono A sube payday 15.5, due 8.5 y mes 13, como uno con v7.49;
    #    B se conecta con el código (syncJoin). Después «el teléfono viejo» sube cambios crudos directo a la bóveda
    #    y B los recibe (syncNow → merge3 → applyShared): un día de pago nuevo (30) tiene que ganar sobre el 16 que B
    #    normalizó (si la copia común quedara cruda, 15.5, merge3 lo vería como choque y ganaría el 16 de B),
    #    y un mes 2,5 o un día 0 se normalizan. Al final los dos quedan iguales y sin seguir subiendo versiones.
    if quiero('conectar'):
      port=random.randint(20000,59999); API=f'http://127.0.0.1:{port}'
      srv=subprocess.Popen(['node',RAIZ+'/servidor/local.mjs',str(port)],stdout=subprocess.PIPE,text=True)
      try:
        assert 'listo' in srv.stdout.readline()
        init=f"window.HC_RESPALDO=true;window.HC_API='{API}';"  # v7.62 · U1: respaldo encendido
        ca,A,ea=await nueva(init=init)
        code=await A.evaluate("""async ()=>{S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};
          S.payday=15.5;S.debts[0].due=8.5;S.yearly[0].month=13;save(true);
          SY={r:b32(rnd(20)),ver:null,base:null};syncSave();await syncNow();if(!SY||!SY.ver)return 'ERR '+syncMsg;
          const code=[...rnd(10)].map(x=>B32[x&31]).join(''),P=await pairKey(code);
          const q=await syncReq('PUT','/p/'+P.pid,await seal(P.key,{r:SY.r},P.pid));return q.s===201?code:'ERR pair '+q.s;}""")
        assert not code.startswith('ERR'),code
        subio=await A.evaluate("(()=>{const o=JSON.parse(SY.base);return {payday:o.payday,due:o.debts[0].due,mes:o.yearly[0].month};})()")
        assert subio=={'payday':15.5,'due':8.5,'mes':13},('A tenía que subir los valores crudos, como un teléfono con v7.49',subio)
        cb,B,eb=await nueva(init=init)
        await B.click('[data-action=sync-join]'); await B.wait_for_timeout(300)
        await B.fill('#syIn',code); await B.click('[data-action=sync-join-go]'); await B.wait_for_timeout(3500)
        assert await B.evaluate("!!SY&&S.onboarded===true"),('B no se conectó',await B.evaluate("(($('syErr')||{}).textContent)||''"))
        r=await B.evaluate(MIRAR); R['conectar_syncJoin']=r
        revisar('conectar syncJoin',r,{'payday':16,'due':9,'mes':12})
        # el teléfono viejo sube cambios crudos (sin pasar por la app nueva): PUT sellado con la clave del plan
        VIEJO="""async (cambio)=>{const K=await syncKeys(SY.r),g=await syncReq('GET','/v/'+K.vid,null,K.tok);const o=await unseal(K.key,g.d,K.vid);
          (new Function('o',cambio))(o);const p=await syncReq('PUT','/v/'+K.vid,Object.assign({base:g.d.ver},await seal(K.key,o,K.vid)),K.tok);return p.s;}"""
        assert await A.evaluate(VIEJO,"o.payday=30;o.yearly[0].month=2.5;")==200
        await B.evaluate("syncNow()"); await B.wait_for_timeout(1500)
        r=await B.evaluate(MIRAR); R['conectar_syncNow_30']=r
        revisar('conectar syncNow (día 30 del otro teléfono)',r,{'payday':30,'due':9,'mes':3})
        assert await A.evaluate(VIEJO,"o.payday=0;")==200
        await B.evaluate("syncNow()"); await B.wait_for_timeout(1500)
        r=await B.evaluate(MIRAR); R['conectar_syncNow_0']=r
        revisar('conectar syncNow (día 0 del otro teléfono)',r,{'payday':1,'due':9,'mes':3})
        # A se actualiza a esta versión (recarga) y los dos se sincronizan unas vueltas
        await A.reload(); await A.wait_for_timeout(600)
        vers=[]
        for _ in range(3):
          await A.evaluate("syncNow()"); await A.wait_for_timeout(700); await B.evaluate("syncNow()"); await B.wait_for_timeout(700)
          vers.append(await A.evaluate("SY.ver")); vers.append(await B.evaluate("SY.ver"))
        fa=await A.evaluate("SJ(shared())"); fb=await B.evaluate("SJ(shared())")
        R['conectar_final']={'versiones':vers,'iguales':fa==fb,'A':await A.evaluate("({payday:S.payday,due:S.debts[0].due,mes:S.yearly[0].month})"),
                             'msgA':await A.evaluate("syncMsg"),'msgB':await B.evaluate("syncMsg")}
        assert fa==fb,('los dos teléfonos no quedaron iguales',R['conectar_final'])
        assert len(set(vers[-4:]))==1,('siguen subiendo versiones',vers)
        assert R['conectar_final']['A']=={'payday':1,'due':9,'mes':3},R['conectar_final']
        assert R['conectar_final']['msgA']=='' and R['conectar_final']['msgB']=='',R['conectar_final']
        # el primer GET a una bóveda que todavía no existe da 404 y Chromium lo anota (igual que en synctest.py)
        allerr+=[e for e in ea+eb if 'Failed to load resource' not in e]; await ca.close(); await cb.close()
      finally:
        srv.terminate(); srv.wait()

    # 5) Control: datos buenos (el ejemplo y los 6 escenarios) quedan idénticos por los tres caminos
    if quiero('control'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      R['control']=await pg.evaluate("""()=>{const out={};const keep=JSON.stringify(S);const sc=x=>JSON.stringify(x,(k,v)=>k==='color'?undefined:v);
        for(const k of DEMOS){const G=demoData(k);G.onboarded=true;const g=JSON.stringify(G);
          localStorage.setItem(KEY,g);load();if(G.aguiYear==null)delete S.aguiYear;/* R2-08 (v7.51) le pone el año al aguinaldo al cargar: eso no es de normPlan */const l=sc(S)===sc(JSON.parse(g))&&S.debts.every(d=>Number.isInteger(d.color)&&d.color>=0&&d.color<=11)&&(S.debts.length>12||new Set(S.debts.map(d=>d.color)).size===S.debts.length);/* v7.114 · spec 6bp.1 regla 5 y 6bp.4 reglas 1 y 4: al abrir, cada ejemplo queda igual salvo el campo `color`, que tiene que ser un entero de 0 a 11, sin repetir mientras haya 12 deudas o menos */
          S=JSON.parse(g);const o=shared(),os=JSON.stringify(o);applyShared(JSON.parse(os));const a=JSON.stringify(shared())===os&&okShared(JSON.parse(os));
          S=Object.assign(sample(),JSON.parse(g));const f=JSON.stringify(S)===g;
          out[k]={load:l,applyShared:a,archivo:f};}
        S=JSON.parse(keep);save(true);render();return out;}""")
      for k,v in R['control'].items(): assert all(v.values()),(k,v)
      # v7.114 · I2 (spec 6bp.4 regla 5): por los tres caminos, un color 11 es un dato bueno y queda igual; un color 12 se borra y la regla 4 pone el primero libre (aquí el 1: la otra deuda usa el 0)
      R['control_color']=await pg.evaluate("""()=>{const out={};const keep=JSON.stringify(S);const G=demoData('base');G.onboarded=true;G.debts=G.debts.slice(0,2);G.debts[1].color=0;
        for(const c of [11,12]){G.debts[0].color=c;const g=JSON.stringify(G);
          localStorage.setItem(KEY,g);load();const l=S.debts[0].color;
          S=JSON.parse(g);S.debts[0].color=3;const o=JSON.parse(JSON.stringify(shared()));o.debts[0].color=c;const acepta=okShared(o);applyShared(o);save(true);const a=S.debts[0].color;
          const d=JSON.parse(g);normPlan(d);S=Object.assign(sample(),d);save(true);const f=S.debts[0].color;/* lo que hace restoreFromFile con el archivo (el camino entero, con el selector de archivos, está en v7114/color.py, caso archivos) */
          out[c]={load:l,otro:a,otro_acepta:acepta,archivo:f,la_otra:S.debts[1].color};}
        S=JSON.parse(keep);save(true);render();return out;}""")
      assert R['control_color']['11']=={'load':11,'otro':11,'otro_acepta':True,'archivo':11,'la_otra':0},R['control_color']
      assert R['control_color']['12']=={'load':1,'otro':1,'otro_acepta':True,'archivo':1,'la_otra':0},R['control_color']
      # restaurar de verdad un archivo bueno: entra igual, byte por byte
      # v7.116 · spec 6bx.5 c (116-Q32, 116-Q39) y 116-Q55 e: achWait es de este teléfono; no va en el archivo ni vuelve de él. El archivo lleva un
      # achWait bueno (un logro ganado que espera) y al restaurar S.achWait queda vacío o sin la clave (achWait_no_vuelve). Lo demás entra igual,
      # byte por byte, comparado sin achWait de los dos lados (control_archivo_igual). Con la v7.115, que se queda con lo que trae el archivo, falla
      base=await pg.evaluate("(()=>{const o=JSON.parse(JSON.stringify(S));const e=(o.earned||[]).filter(x=>typeof x==='string');o.achWait=e.length?[e[0]]:['pay1'];if(!e.length)o.earned=['pay1'];return JSON.stringify(o)})()")
      R['info_archivo_achWait']=json.loads(base).get('achWait')
      f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False); f.write(base); f.close()
      await pg.evaluate("shSettings()"); await pg.wait_for_timeout(300)
      await pg.set_input_files('#restoreFile',f.name); await pg.wait_for_timeout(400); await pg.click('#confirmYes'); await pg.wait_for_timeout(450); _os.unlink(f.name)
      R['control_archivo_igual']=await pg.evaluate("b=>{const sin=o=>{const x=Object.assign({},o);delete x.achWait;return JSON.stringify(x)};return sin(Object.assign(sample(),JSON.parse(b)))===sin(S)}",base)
      R['achWait_no_vuelve']=await pg.evaluate("(()=>{const w=S.achWait;const g=JSON.parse(localStorage.getItem(KEY)||'{}').achWait;return (w===undefined||(Array.isArray(w)&&!w.length))&&(g===undefined||(Array.isArray(g)&&!g.length))})()")
      R['info_achWait_despues']=await pg.evaluate("[S.achWait===undefined?'(sin clave)':S.achWait,JSON.parse(localStorage.getItem(KEY)||'{}').achWait]")
      assert R['control_archivo_igual'],R['info_archivo_achWait']
      assert R['achWait_no_vuelve'],R['info_achWait_despues']
      allerr+=errs; await ctx.close()

    R['errores']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))

asyncio.run(main())
