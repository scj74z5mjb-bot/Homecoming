# Fotos del borrador v7.67 «¿Ya pagaste?», versión 6 (21 oct). Maquetas sobre una COPIA del PRO (proto/v770 @ 8c7d826); la original no se toca.
# La tarjeta «¿Ya pagaste?» y la hoja «Pagos de noviembre» son de mano (no existen): se arman con las clases de la app (card nudge, cajitas, cajita()).
# Los montos salen de la app misma (monthPayments, y P1 versión 6 de ejemplos767.py). 5A y 1B-3 corren en copias que imitan M1 (como E8 de ejemplos767.py).
# Versión 6.1 (21 oct): 6B-1 con la banda «sale hasta que la contestés» (C4 de la revisión) y Y25b, el 24 de octubre (pedido de la directora: la cajita «Hasta el 30»).
# Uso: APP_DIR=/ruta/app EJ=/ruta/ejemplos767.py OUT=/carpeta CHROME=... python3 fotos.py
import os, sys, json, tempfile, shutil, io
from playwright.sync_api import sync_playwright
from PIL import Image
APP_DIR=os.environ['APP_DIR']; OUT=os.environ['OUT']; EJ=os.environ['EJ']; CHROME=os.environ.get('CHROME')
os.makedirs(OUT,exist_ok=True)
src_ej=open(EJ,encoding='utf-8').read()
g={}
exec(src_ej[src_ej.index('ADV="function ADV'):src_ej.index('def copias(tmp):')],g)   # ADV, PARCHE, COPIAS, HOJA_P, COPIAS_HOJA
i=src_ej.index('P1PAR_V6="""')+len('P1PAR_V6="""'); P1V6=src_ej[i:src_ej.index('"""',i)]
# copias: el PRO tal cual y el PRO que imita M1 con la hoja «Ya pagué» que recibe el mes (HM)
tmp=tempfile.mkdtemp()
def copia(nom,patch):
    d=f'{tmp}/{nom}'; shutil.copytree(APP_DIR,d); f=f'{d}/index.html'; s=open(f,encoding='utf-8').read(); s=patch(s); open(f,'w',encoding='utf-8').write(s); return 'file://'+f
def m1(s):
    for k in g['COPIAS']['m1']: a,b=g['PARCHE'][k]; assert s.count(a)==1; s=s.replace(a,b)
    s=s.replace('function monthBase(ds)',g['ADV']+'function monthBase(ds)',1).replace('function shPay(id,amount){','var HM=null;function shPay(id,amount){',1)
    for k in g['COPIAS_HOJA']['m1_hoja_todo']: a,b=g['HOJA_P'][k]; assert s.count(a)==1; s=s.replace(a,b)
    return s
U={'pro':copia('pro',lambda s:s),'m1':copia('m1',m1)}
CR='-06:00'
SETUP="""([debts,budget,method,payday,theme,lang])=>{S.lang=lang;S.cur='₡';S.name='Ana';S.onboarded=true;S.toured=true;S.planDone=true;S.demo=undefined;S.theme=theme;S.debts=debts.map(d=>({...d}));
  S.budget=budget;S.method=method;S.payday=payday;S.salary=650000;S.essentials=300000;S.fund={balance:0,monthly:0};S.yearly=[];S.payments=[];S.aguinaldo=0;
  S.nudge={inst:'2099-01-01',bk:'2099-01-01'};S.bkAt='2099-01-01';save(true);applyTheme();render(true);return true;}"""
PAY="""([name,amount])=>{const d=S.debts.find(x=>x.name===name),x=monthPayments().find(r=>r.d.id===d.id&&!r.paid);shPay(d.id,amount==null?x.amount:amount);payConfirm(d.id);return d.balance;}"""
ADEL="""([name,amount,ym])=>{const d=S.debts.find(x=>x.name===name),ins=debtType(d)==='loan'?insLeft(d,ym):0,pi=payInt(d,amount,ins,ym),i=pi.field,pr=amount-i-ins,k=Math.min(pr,d.balance);
  S.payments.push({id:uid(),debt:d.id,date:ym+'-01',total:amount,interest:cents(i+pr-k),ins});d.balance=cents(Math.max(0,d.balance-k));save(true);render(true);return d.balance;}"""
# la tarjeta, de mano: un título y una cajita por fila (rótulo = la deuda, número = el monto, línea chica = el día); la fila con candado sin monto
CARD="""([title,rows,yes,no])=>{const H=`<section class="card nudge" id="ypCard"><p class="nudge-q">${title}</p><div class="cajitas" style="margin:12px 0 0">${rows.map(r=>cajita('','','',esc(r[0]),r[1]==null?'—':money(r[1]),r[2])).join('')}</div><div class="btnrow"><button class="btn small">${yes}</button><button class="btn soft small">${no}</button></div></section>`;
  nudgeHTML=function(){return H;};render(true);return true;}"""
TXT={'es':{'title':'¿Ya pagaste lo que vence hasta el {date}?','yes':'Sí','no':'Todavía no','lock':'Primero anotá {month}.','nov_h':'Pagos de noviembre'},
     'en':{'title':"Did you pay what's due by {date}?",'yes':'Yes','no':'Not yet','lock':'Log {month} first.','nov_h':'November payments'}}
MES={'es':['','enero','febrero','marzo','abril','mayo','junio','julio','agosto','setiembre','octubre','noviembre','diciembre'],'en':['','January','February','March','April','May','June','July','August','September','October','November','December']}
def fecha(lang,d,m): return f'{d} de {MES["es"][m]}' if lang=='es' else f'{MES["en"][m]} {d}'
def banda(pg,w,txt):
    html=f"<html><body style='margin:0;background:#304DB5;color:#fff;font:600 15px/1.35 -apple-system,Inter,Liberation Sans,sans-serif'><div id=b style='padding:10px 16px'>{txt}</div></body></html>"
    pg.set_content(html); return pg.locator('#b').screenshot()
def apilar(top,img,path):
    a=Image.open(io.BytesIO(top)); b=Image.open(io.BytesIO(img)); c=Image.new('RGB',(b.width,a.height+b.height),'white'); c.paste(a.resize((b.width,a.height)) if a.width!=b.width else a,(0,0)); c.paste(b,(0,a.height)); c.save(path)
SIZES=[(390,844),(440,956)]
E2=[{'id':'v1','name':'Visa','type':'card','balance':120000,'apr':40,'min':10000,'due':15,'ins':0},{'id':'p1','name':'Préstamo','type':'loan','balance':800000,'apr':24,'min':35000,'due':5,'ins':0}]
E3=[dict(E2[0],balance=60000),E2[1]]
E7=[dict(E2[0],due=20),dict(E2[1],due=10)]
E1=[{'id':'t1','name':'Tarjeta BAC','type':'card','balance':900000,'apr':36,'min':55500,'due':15,'ins':0}]
hechas=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME)
    def nueva(url,w,h,theme,lang,debts,budget,payday,f0='2026-10-01'):
        ctx=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,locale='es-CR' if lang=='es' else 'en-US',timezone_id='America/Costa_Rica',color_scheme='dark' if theme=='dark' else 'light')
        pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.clock.set_fixed_time(f0+'T10:00:00'+CR); pg.goto(url); pg.wait_for_timeout(300)
        pg.evaluate(SETUP,[debts,budget,'snowball',payday,theme,lang]); return ctx,pg,errs
    def dia(pg,f): pg.clock.set_fixed_time(f+'T10:00:00'+CR); pg.evaluate('()=>render(true)'); pg.wait_for_timeout(60)
    def pagar(pg,f,name,amount=None): dia(pg,f); pg.evaluate(PAY,[name,amount]); pg.wait_for_timeout(500); pg.evaluate('()=>{closeSheet(true);render(true);}'); pg.wait_for_timeout(100)
    def p1(pg,atras=()): return dict(pg.evaluate('()=>('+P1V6+')('+json.dumps(list(atras),ensure_ascii=False)+')'))
    def tarjeta(pg,lang,date,rows):
        T=TXT[lang]; pg.evaluate(CARD,[T['title'].format(date=date),rows,T['yes'],T['no']]); pg.wait_for_timeout(250)
    def foto(pg,nombre,w,theme,lang,txt,errs,scroll=None):
        pg.add_style_tag(content='#toast{display:none!important}')
        pg.evaluate('()=>{window.scrollTo(0,0);}')
        if scroll=='TERMINAS': pg.evaluate("()=>{const r=document.evaluate(\"//*[contains(text(),'Terminás')]\",document,null,9,null).singleNodeValue;if(r)r.scrollIntoView({block:'center'});}")
        elif scroll: pg.evaluate("s=>{const e=document.querySelector(s);if(!e)return;const r=e.getBoundingClientRect(),y=scrollY+r.bottom-innerHeight+110;if(y>0)window.scrollTo(0,y);}",scroll)
        pg.wait_for_timeout(700); img=pg.screenshot()
        bp=pg.context.new_page(); top=banda(bp,w,txt); bp.close()
        fn=f'{nombre}-{w}-{"noche" if theme=="dark" else "dia"}{"-en" if lang=="en" else ""}.png'; apilar(top,img,f'{OUT}/{fn}'); hechas.append([fn,errs[:]])
    MAQ='Maqueta: la tarjeta no existe todavía.'
    for (w,h) in SIZES+[(320,568)]:
        for theme in ('light','dark'):
            langs=['es'] if w!=320 else ['en']
            for lang in langs:
                if w!=320:
                    # 1B-1 · E2, 30 oct, día 30, octubre pagado
                    ctx,pg,errs=nueva(U['pro'],w,h,theme,lang,E2,80000,30)
                    pagar(pg,'2026-10-05','Préstamo'); pagar(pg,'2026-10-15','Visa'); dia(pg,'2026-10-30'); a=p1(pg)
                    tarjeta(pg,lang,fecha(lang,29,11),[['Préstamo',a['Préstamo'],fecha(lang,5,11)],['Visa',a['Visa'],fecha(lang,15,11)]])
                    foto(pg,'1B-1',w,theme,lang,'1B-1 · 30 oct, te pagan el 30, octubre pagado. '+MAQ,errs,'#ypCard')
                    # 1B-2 · después de «Sí»: «Pagos de noviembre» (la hoja de siempre con las filas de noviembre; de mano)
                    pg.evaluate("""([a,h])=>{const mp0=monthPayments;const rows=S.debts.map(d=>({d,amount:a[d.name],paid:undefined,paidTotal:0,part:0,target:false,clears:false,plan:a[d.name]})).sort((x,y)=>x.d.due-y.d.due);rows.done=new Set();rows.covered=new Set();
                      monthPayments=function(){return rows;};shMonth();mpPick('v1');const h3=document.querySelector('#sheet h3');if(h3)h3.textContent=h;monthPayments=mp0;return 1;}""",[a,TXT[lang]['nov_h']])
                    pg.wait_for_timeout(600); foto(pg,'1B-2',w,theme,lang,'1B-2 · Después de «Sí»: la hoja de siempre con lo de noviembre. Maqueta.',errs)
                    ctx.close()
                    # 1B-3 · la hoja «Ya pagué» de la Visa de noviembre (copia que imita M1, con el mes de la fila en las cuatro llamadas de shPay)
                    ctx,pg,errs=nueva(U['m1'],w,h,theme,lang,E2,80000,30)
                    pagar(pg,'2026-10-05','Préstamo'); pagar(pg,'2026-10-15','Visa'); dia(pg,'2026-10-30'); a=p1(pg)
                    pg.evaluate("v=>{HM='2026-11';shPay('v1',v);return 1;}",a['Visa']); pg.wait_for_timeout(600)
                    foto(pg,'1B-3',w,theme,lang,'1B-3 · «Ya pagué» de la Visa de noviembre, el 30 oct: los intereses son los de noviembre. Copia del PRO que imita la 5A.',errs)
                    ctx.close()
                    # 3B-1 · E7, 15 oct, te pagan el 15
                    ctx,pg,errs=nueva(U['pro'],w,h,theme,lang,E7,80000,15)
                    pagar(pg,'2026-10-10','Préstamo'); dia(pg,'2026-10-15'); a=p1(pg); vis=pg.evaluate("()=>monthPayments().find(x=>x.d.id==='v1'&&!x.paid).amount")
                    tarjeta(pg,lang,fecha(lang,14,11),[['Visa',vis,fecha(lang,20,10)],['Préstamo',a['Préstamo'],fecha(lang,10,11)]])
                    foto(pg,'3B-1',w,theme,lang,'3B-1 · 15 oct, te pagan el 15. '+MAQ,errs,'#ypCard')
                    ctx.close()
                # 4B-1 / 4D-1 / 4B-2 / 4D-2 (y 4B-3 a 320 en inglés) · E3, 30 oct, la Visa de octubre sin anotar
                ctx,pg,errs=nueva(U['pro'],w,h,theme,lang,E3,80000,30)
                pagar(pg,'2026-10-05','Préstamo'); dia(pg,'2026-10-30')
                if w!=320:
                    foto(pg,'4D-1',w,theme,lang,'4D-1 · 30 oct, la Visa de octubre sin anotar: con la D no hay tarjeta.',errs)
                a=p1(pg,['Visa']); T=TXT[lang]
                tarjeta(pg,lang,fecha(lang,29,11),[['Préstamo',a['Préstamo'],fecha(lang,5,11)],['Visa',None,T['lock'].format(month=MES[lang][10] if lang=='en' else 'octubre')]])
                if w==320: foto(pg,'4B-3',w,theme,lang,'4B-3 · 320 px, en inglés. '+MAQ,errs,'#ypCard')
                else: foto(pg,'4B-1',w,theme,lang,'4B-1 · 30 oct, la Visa de octubre sin anotar. '+MAQ,errs,'#ypCard')
                if w!=320:
                    pagar(pg,'2026-10-30','Visa'); a=p1(pg)
                    tarjeta(pg,lang,fecha(lang,29,11),[['Préstamo',a['Préstamo'],fecha(lang,5,11)],['Visa',a['Visa'],fecha(lang,15,11)]])
                    foto(pg,'4B-2',w,theme,lang,'4B-2 y 4D-2 · Después de anotar la Visa de octubre. '+MAQ,errs,'#ypCard')
                ctx.close()
                if w==320: continue
                # 5A-1 / 5A-2 · E1 en la copia que imita M1: el pago de noviembre anotado el 30 de octubre
                ctx,pg,errs=nueva(U['m1'],w,h,theme,lang,E1,55500,30)
                pagar(pg,'2026-10-15','Tarjeta BAC'); dia(pg,'2026-10-30'); pg.evaluate(ADEL,['Tarjeta BAC',55500,'2026-11']); pg.wait_for_timeout(300)
                pg.evaluate("()=>{shMonth();return 1;}"); pg.wait_for_timeout(600)
                foto(pg,'5A-1',w,theme,lang,'5A-1 · 30 oct, después de anotar el de noviembre. Copia que imita la A.',errs)
                pg.evaluate("()=>{closeSheet(true);tab='debts';render(true);return 1;}"); pg.wait_for_timeout(500)
                foto(pg,'5A-1b',w,theme,lang,'5A-1b · El mismo día, en Deudas. Copia que imita la A.',errs,'TERMINAS')
                pg.evaluate("()=>{tab='today';render(true);return 1;}"); dia(pg,'2026-11-01')
                foto(pg,'5A-2',w,theme,lang,'5A-2 · 1 nov. Copia que imita la A.',errs)
                ctx.close()
                # Y25 · Tu plata con el PRO prendido, 20 oct: con el 30 que guarda la bienvenida y con el 15 de verdad (la pantalla del PRO tal cual)
                for P in (30,15):
                    ctx,pg,errs=nueva(U['pro'],w,h,theme,lang,[dict(E1[0],min=50000)],50000,P)
                    dia(pg,'2026-10-20'); pg.evaluate("""()=>{S.salary=1000000;S.essentials=300000;S.pro={on:true,g:[{id:'g1',d:'2026-10-18',a:35000,k:'gus',g:'q',m:'',src:'mano'}],q:{on:false,a:0}};save(true);tab='savings';render(true);return 1;}""")
                    pg.wait_for_timeout(500)
                    foto(pg,f'Y25-dia{P}',w,theme,lang,f'Y25 · 20 oct, te pagan el 15 y la app tiene el {P}. Pantalla del PRO tal cual.',errs,'#mnWeek')
                    ctx.close()
                # Y25b (versión 6.1, pedido de la directora y C3 de la revisión del PRO) · lo mismo el 24 de octubre: con el 30, la cajita dice «Hasta el 30» con toda la plata
                for P in (30,15):
                    ctx,pg,errs=nueva(U['pro'],w,h,theme,lang,[dict(E1[0],min=50000)],50000,P)
                    dia(pg,'2026-10-24'); pg.evaluate("""()=>{S.salary=1000000;S.essentials=300000;S.pro={on:true,g:[{id:'g1',d:'2026-10-18',a:35000,k:'gus',g:'q',m:'',src:'mano'}],q:{on:false,a:0}};save(true);tab='savings';render(true);return 1;}""")
                    pg.wait_for_timeout(500)
                    foto(pg,f'Y25b-dia{P}',w,theme,lang,f'Y25 · 24 oct, te pagan el 15 y la app tiene el {P}. Pantalla del PRO tal cual.',errs,'#mnWeek')
                    ctx.close()
                # 6B-1 · la pregunta 6 en B: una vez, a quien tiene el 30 que puso la bienvenida (de mano)
                ctx,pg,errs=nueva(U['pro'],w,h,theme,lang,E2,80000,30)
                pagar(pg,'2026-10-05','Préstamo'); pagar(pg,'2026-10-15','Visa'); dia(pg,'2026-10-20')
                pg.evaluate("""()=>{const H=`<section class="card nudge" id="ypCard"><p class="nudge-q">¿Te pagan el 30?</p><div class="btnrow"><button class="btn small">Sí</button><button class="btn soft small">Cambiar</button></div></section>`;nudgeHTML=function(){return H;};render(true);return 1;}""")
                foto(pg,'6B-1',w,theme,lang,'6B-1 · A quien tiene el 30 de la bienvenida; sale hasta que la contestés. Maqueta.',errs,'#ypCard')
                ctx.close()
                # 2A-1 · la bienvenida, el ingreso con «Día de pago» en «0» y el error (de mano: el campo no existe)
    for (w,h,lang) in [(390,844,'es'),(440,956,'es'),(320,568,'en')]:
        for theme in ('light','dark'):
            ctx,pg,errs=nueva(U['pro'],w,h,theme,lang,E1,55500,30)
            pg.evaluate("""(L)=>{S.onboarded=false;onbStep=4;onbData.debt=900000;onbData.pay=55500;onbData.sal=650000;render(true);const i=document.getElementById('onbIn');if(!i)return 0;
              const lab=document.querySelector('label[for=onbIn]');const two=document.createElement('div');two.className='two';
              two.innerHTML=`<div><label>${lab.textContent}</label><input inputmode="decimal" value="650,000"></div><div><label>${L==='es'?'Día de pago':'Payday'}</label><input id="onbDay" inputmode="numeric" value="0"></div>`;
              lab.replaceWith(two);i.remove();document.getElementById('onbErr').textContent=L==='es'?'Poné un día del 1 al 31.':'Enter a day from 1 to 31.';return 1;}""",lang)
            pg.wait_for_timeout(500)
            foto(pg,'2A-1' if lang=='es' else '2A-2',w,theme,lang,('2A-1 · «Día de pago» en «0». Maqueta: el campo no existe todavía.' if lang=='es' else '2A-2 · 320 px, en inglés. Maqueta.'),errs)
            ctx.close()
    b.close()
shutil.rmtree(tmp)
json.dump(hechas,open(f'{OUT}/fotos.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(hechas,ensure_ascii=False))
