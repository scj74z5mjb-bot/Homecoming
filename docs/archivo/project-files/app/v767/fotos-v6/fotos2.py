# Fotos que faltaban (segunda tanda) del borrador v7.67 «¿Ya pagaste?», versión 6 (21 oct). Maquetas sobre una COPIA del PRO (proto/v770 @ 8c7d826); la original no se toca.
# La tarjeta «¿Ya pagaste?» y la hoja «Pagos de noviembre» son de mano (no existen): se arman con las clases de la app (card nudge, cajitas, cajita()).
# Los montos salen de la app misma (monthPayments, y P1 versión 6 de ejemplos767.py). 5A y 1B-3 corren en copias que imitan M1 (como E8 de ejemplos767.py).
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
    for (w,h) in SIZES:
        for theme in ('light','dark'):
            lang='es'
            # 1C-2 · E2, octubre pagado, «Todavía no» o 1C: el 1 de noviembre Hoy pide el Préstamo (el PRO tal cual)
            ctx,pg,errs=nueva(U['pro'],w,h,theme,lang,E2,80000,30)
            pagar(pg,'2026-10-05','Préstamo'); pagar(pg,'2026-10-15','Visa'); dia(pg,'2026-11-01')
            foto(pg,'1C-2',w,theme,lang,'1C-2 · 1 nov, con la C: Hoy pide lo de noviembre. Pantalla del PRO tal cual.',errs)
            ctx.close()
            # 1A-3 · E2 en la copia que imita M1: «Sí» anotó las dos filas de noviembre el 30 de octubre; Hoy el 1 de noviembre
            ctx,pg,errs=nueva(U['m1'],w,h,theme,lang,E2,80000,30)
            pagar(pg,'2026-10-05','Préstamo'); pagar(pg,'2026-10-15','Visa'); dia(pg,'2026-10-30'); a=p1(pg)
            for n in ('Préstamo','Visa'): pg.evaluate(ADEL,[n,a[n],'2026-11'])
            dia(pg,'2026-11-01')
            foto(pg,'1A-3',w,theme,lang,'1A-3 · 1 nov, con la A: todo lo de noviembre ya anotado. Copia que imita la 5A.',errs)
            ctx.close()
            # 3A-1 · E7, 15 oct, te pagan el 15: la tarjeta solo con lo de noviembre
            ctx,pg,errs=nueva(U['pro'],w,h,theme,lang,E7,80000,15)
            pagar(pg,'2026-10-10','Préstamo'); dia(pg,'2026-10-15'); a=p1(pg)
            T=TXT[lang]; pg.evaluate(CARD,['¿Ya pagaste lo de noviembre?',[['Préstamo',a['Préstamo'],fecha(lang,10,11)],['Visa',a['Visa'],fecha(lang,20,11)]],T['yes'],T['no']]); pg.wait_for_timeout(250)
            foto(pg,'3A-1',w,theme,lang,'3A-1 · 15 oct, te pagan el 15, con la A. '+MAQ,errs,'#ypCard')
            ctx.close()
            # 4A-1 y 4C-1 · E3, 30 oct, la Visa de octubre sin anotar
            ctx,pg,errs=nueva(U['pro'],w,h,theme,lang,E3,80000,30)
            pagar(pg,'2026-10-05','Préstamo'); dia(pg,'2026-10-30')
            a=p1(pg,['Visa']); tarjeta(pg,lang,fecha(lang,29,11),[['Préstamo',a['Préstamo'],fecha(lang,5,11)],['Visa',a['Visa'],fecha(lang,15,11)]])
            foto(pg,'4A-1',w,theme,lang,'4A-1 · 30 oct, la Visa de octubre sin anotar, con la A. '+MAQ,errs,'#ypCard')
            a=p1(pg); tarjeta(pg,lang,fecha(lang,29,11),[['Préstamo',a['Préstamo'],fecha(lang,5,11)],['Visa',a['Visa'],fecha(lang,15,11)]])
            foto(pg,'4C-1',w,theme,lang,'4C-1 · 30 oct, la Visa de octubre sin anotar, con la C. '+MAQ,errs,'#ypCard')
            ctx.close()
            # 5B-1, 5B-1b, 5B-2 · E1 en el PRO tal cual: el pago de noviembre anotado el 30 de octubre con «Ya pagué» cuenta para octubre
            ctx,pg,errs=nueva(U['pro'],w,h,theme,lang,E1,55500,30)
            pagar(pg,'2026-10-15','Tarjeta BAC'); dia(pg,'2026-10-30')
            pg.evaluate("()=>{const d=S.debts[0];shPay(d.id,55500);payConfirm(d.id);return 1;}"); pg.wait_for_timeout(500); pg.evaluate('()=>{closeSheet(true);render(true);}')
            pg.evaluate("()=>{shMonth();return 1;}"); pg.wait_for_timeout(600)
            foto(pg,'5B-1',w,theme,lang,'5B-1 · 30 oct, con la B: el de noviembre cuenta para octubre. Pantalla del PRO tal cual.',errs)
            pg.evaluate("()=>{closeSheet(true);tab='debts';render(true);return 1;}"); pg.wait_for_timeout(500)
            foto(pg,'5B-1b',w,theme,lang,'5B-1b · El mismo día, en Deudas. Pantalla del PRO tal cual.',errs,'TERMINAS')
            pg.evaluate("()=>{tab='today';render(true);return 1;}"); dia(pg,'2026-11-01')
            foto(pg,'5B-2',w,theme,lang,'5B-2 · 1 nov, con la B: te pide otra vez la tarjeta. Pantalla del PRO tal cual.',errs)
            ctx.close()
            # 2B-1 y 2C-1 · la bienvenida (de mano: el campo no existe)
            for nom,val,err,txt in [('2B-1','0','','2B-1 · «Día de pago» en «0», sin error: guarda 1. Maqueta.'),('2C-1','45','Poné un día del 1 al 31.','2C-1 · Vacío se puede; «45» da el error. Maqueta.')]:
                ctx,pg,errs=nueva(U['pro'],w,h,theme,lang,E1,55500,30)
                pg.evaluate("""([val,err])=>{S.onboarded=false;onbStep=4;onbData.debt=900000;onbData.pay=55500;onbData.sal=650000;render(true);const i=document.getElementById('onbIn');if(!i)return 0;
                  const lab=document.querySelector('label[for=onbIn]');const two=document.createElement('div');two.className='two';
                  two.innerHTML=`<div><label>${lab.textContent}</label><input inputmode="decimal" value="650,000"></div><div><label>Día de pago</label><input id="onbDay" inputmode="numeric" value="${val}"></div>`;
                  lab.replaceWith(two);i.remove();document.getElementById('onbErr').textContent=err;return 1;}""",[val,err])
                pg.wait_for_timeout(500); foto(pg,nom,w,theme,lang,txt,errs); ctx.close()
    b.close()
shutil.rmtree(tmp)
json.dump(hechas,open(f'{OUT}/fotos2.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(hechas,ensure_ascii=False))
